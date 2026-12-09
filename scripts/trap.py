"""Synthesize a dark trap beat for the cold open (royalty-free, made here).
140 BPM, F minor: saturated 808s with glides, layered clap, hi-hats with rolls, an FM bell motif and a low pad.
Drums drop out for the last beat before the rewind card so the riser + tape stop own that moment.
usage: python3 trap.py <duration_s> <dropout_at_s> -> audio/trap.wav (mono 48 kHz)"""
import sys, wave, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from sfxlib import SR, _band
DUR, DROP = float(sys.argv[1]), float(sys.argv[2])
rng = np.random.default_rng(140)
BPM = 140; ST = 60 / BPM / 4            # one 16th
N = int(DUR * SR); out = {k: np.zeros(N + 3 * SR) for k in ('kick', 'clap', 'hat', 'bell', 'pad')}
tt = lambda d: np.arange(int(d * SR)) / SR
def add(bus, sig, at, g=1.0):
    i = int(at * SR)
    if i >= len(out[bus]) or at >= DUR: return
    s = sig[: len(out[bus]) - i]; out[bus][i:i + len(s)] += g * s
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
# --- instruments ---
def k808(f, d=0.9, glide_to=None):
    t = tt(d); fr = f * (1 + 2.2 * np.exp(-t / 0.018))             # punchy pitch drop into the note
    if glide_to: fr = fr * (glide_to / f) ** np.clip((t - d * 0.45) / (d * 0.25), 0, 1)
    ph = 2 * np.pi * np.cumsum(fr) / SR
    s = np.sin(ph) * np.exp(-t / (d * 0.55)); s[: 96] *= np.linspace(0, 1, 96)
    s = np.tanh(2.6 * s) / np.tanh(2.6)                              # saturation: harmonics so phones hear it
    click = _band(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t / 0.004) * 0.35
    return s + click
def clap():
    t = tt(0.45); n = rng.standard_normal(len(t)); env = np.zeros(len(t))
    for o in (0, 0.011, 0.022): env += np.exp(-np.clip(t - o, 0, None) / 0.008) * (t >= o)
    env += 0.35 * np.exp(-t / 0.16)                                   # room tail
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05) * 0.5
    return _band(n * env, 900, 7500) + body
def hat(open_=False, vel=1.0):
    t = tt(0.32 if open_ else 0.06); n = _band(rng.standard_normal(len(t)), 7000, 16000)
    return n * np.exp(-t / (0.11 if open_ else 0.014)) * vel
def bell(f, d=1.6):
    t = tt(d); idx = 2.2 * np.exp(-t / 0.25)
    s = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t / 0.55)
    return s * np.minimum(1, t / 0.003)
def pad(fs, d):
    t = tt(d); s = sum(((t * f * (1 + dt)) % 1 * 2 - 1) for f in fs for dt in (-0.004, 0.004))
    s = _band(s, 120, 1400) / (2 * len(fs))
    return s * np.minimum(1, t / 0.4) * np.minimum(1, (d - t) / 0.4)
# --- arrangement: 4-bar loop  Fm | Db | Ab | Eb ---
ROOT = [29, 25, 32, 27]                 # F1 Db1 Ab1 Eb1
CHORD = [[53, 56, 60], [49, 53, 56], [56, 60, 63], [51, 55, 58]]
MOTIF = [(0, 72), (3, 68), (6, 65), (8, 67), (10, 68), (14, 63)]  # 16th step, midi (C5 Ab4 F4 G4 Ab4 Eb4)
KICK = [[0, 7, 10], [0, 3, 10, 13], [0, 7, 10, 11], [0, 6, 10, 14]]
bars = int(np.ceil(DUR / (16 * ST)))
for b in range(bars):
    t0 = b * 16 * ST; r = ROOT[b % 4]
    add('pad', pad([hz(m) for m in CHORD[b % 4]], 16 * ST + 0.3), t0, 1.0)
    for j, (st, m) in enumerate(MOTIF):
        if b % 2 == 1 and j >= 4: m += 2 if m == 65 else 0                # small answer phrase on odd bars
        add('bell', bell(hz(m)), t0 + st * ST, 0.55 if j else 0.7)
    for st in KICK[b % 4]:
        glide = hz(r + 12) if (b % 4 == 3 and st == 14) else None
        add('kick', k808(hz(r), 0.95 if st == 0 else 0.6, glide), t0 + st * ST, 1.0 if st == 0 else 0.8)
    add('clap', clap(), t0 + 8 * ST)
    if b % 2 == 1: add('clap', clap(), t0 + 15 * ST, 0.45)               # ghost clap
    s = 0
    while s < 16:
        roll = (b % 2 == 1 and s >= 12) or (b % 4 == 2 and 6 <= s < 8)
        if roll:                                                          # 32nds, then a triplet ratchet
            for q in range(2): add('hat', hat(vel=0.55 + 0.3 * q), t0 + (s + q / 2) * ST)
            if s == 14:
                for q in range(3): add('hat', hat(vel=0.5 + 0.2 * q), t0 + (s + 1 + q / 3) * ST)
                s += 2; continue
        else:
            add('hat', hat(open_=(s == 14 and b % 4 == 1), vel=1.0 if s % 4 == 0 else 0.7), t0 + s * ST)
        s += 2 if not roll else 1
# drums out for the last beat before the card (riser takes it), music keeps ringing into the tape stop
for k in ('kick', 'clap', 'hat'):
    i = int((DROP - 4 * ST) * SR); out[k][i:] *= np.exp(-np.arange(len(out[k]) - i) / (0.03 * SR))
# simple room on bells (feedback delays)
def room(x, taps=((0.031, 0.5), (0.047, 0.42), (0.071, 0.35), (0.113, 0.28)), fb=0.45):
    y = x.copy()
    for d, g in taps:
        n = int(d * SR); z = np.zeros_like(x)
        z[n:] = x[:-n] * g
        for _ in range(4): z[n:] += z[:-n] * fb * 0.5
        y += z
    return y
out['bell'] = room(out['bell'])
mix = 0.85 * out['kick'] + 0.55 * out['clap'] + 0.32 * out['hat'] + 0.18 * out['bell'] + 0.22 * out['pad']
mix = mix[:N]; mix /= np.abs(mix).max() + 1e-9; mix *= 0.9
with wave.open('audio/trap.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print('trap', DUR, 'bars', bars)
