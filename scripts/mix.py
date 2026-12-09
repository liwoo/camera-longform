"""Main mix (the approved v3.1 sound): bass-warm voice up front, NO music except a faint bed under the first ~12 s, subtle designed SFX
from sfx.json (written by build.py). -> remotion/public/audio/mix.wav at -14 LUFS.
usage: python3 mix.py [OPENING_MUSIC.mp3]   (a calm track you're licensed to use; the drift build used a lo-fi bed)"""
import json, os, sys, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score
from sfxlib import SR, highlighter, ching, rejected, whoosh, click, tick, place, _band, _norm
rng = np.random.default_rng(11)
DUR = json.load(open('remotion/src/lf3.json'))['total']; X = json.load(open('sfx.json'))
N = int(DUR * SR)
T = lambda d: np.arange(int(d * SR)) / SR

def soft_whoosh(d=0.45):
    return _band(whoosh(d), 250, 6000) * 0.8
def big_whoosh():
    w = whoosh(0.9); t = T(0.9); sub = 0.25 * np.sin(2 * np.pi * (70 - 30 * t / 0.9) * t) * np.sin(np.pi * t / 0.9)
    return w + sub[:len(w)]
def chime():  # soft two-note glass bell: "this is the bit to remember"
    t = T(1.4)
    def bell(t0, f0, a):
        tt = np.clip(t - t0, 0, None); on = t >= t0
        return a * on * sum(g * np.sin(2 * np.pi * f0 * r * tt) * np.exp(-tt / d) for r, g, d in [(1, 1, .7), (2.0, .25, .4), (3.01, .12, .25)])
    return _norm(bell(0, 1046.5, .6) + bell(0.11, 1568, .5), 0.28)
def sparkle():
    t = T(1.2); out = np.zeros(len(t))
    for i, f in enumerate([2093, 2637, 3136, 4186]):
        tt = np.clip(t - 0.07 * i, 0, None); out += (t >= 0.07 * i) * np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.25)
    return _norm(out, 0.22)
def boing():  # cartoon spring, short and soft
    t = T(0.5); f = 180 + 120 * np.exp(-t / 0.15) + 35 * np.sin(2 * np.pi * 16 * t) * np.exp(-t / 0.2)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16) * np.clip(t / 0.005, 0, 1)
    return _norm(x, 0.3)
def bwomp():  # sad trombone in two notes
    out = np.zeros(int(0.9 * SR))
    for st, f0, d in [(0, 311, 0.28), (0.3, 277, 0.55)]:
        t = T(d); f = f0 * (1 + 0.012 * np.sin(2 * np.pi * 6 * t))
        ph = np.cumsum(f) / SR; x = sum(np.sin(2 * np.pi * k * ph) / k ** 1.3 for k in range(1, 7))
        x *= np.clip(t / 0.02, 0, 1) * np.clip((d - t) / 0.08, 0, 1)
        i = int(st * SR); out[i:i + len(x)] += x
    return _norm(_band(out, 100, 3000), 0.3)
def alarm():  # soft two-tone monitoring alert, twice
    out = np.zeros(int(0.9 * SR))
    for k, (st, f) in enumerate([(0, 988), (0.16, 740), (0.42, 988), (0.58, 740)]):
        t = T(0.13); x = np.sin(2 * np.pi * f * t) * np.clip(t / 0.005, 0, 1) * np.clip((0.13 - t) / 0.02, 0, 1)
        i = int(st * SR); out[i:i + len(x)] += x
    return _norm(out, 0.22)
def rimshot():
    t = T(0.7)
    kick = np.sin(2 * np.pi * (55 + 90 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.12)
    snare = _band(rng.standard_normal(len(t)), 1500, 8000) * np.exp(-t / 0.08)
    cym = _band(rng.standard_normal(len(t)), 6000, 14000) * np.exp(-np.clip(t - 0.22, 0, None) / 0.3) * (t >= 0.22)
    out = 0.6 * kick + 0.5 * snare
    i = 0; out2 = out.copy(); s2 = int(0.12 * SR); out2[s2:] += 0.6 * kick[:len(t) - s2] * 0.8 + 0.45 * snare[:len(t) - s2]
    return _norm(out2 + 0.3 * cym, 0.32)
def pop():
    t = T(0.1); f = 420 + 700 * np.exp(-t / 0.018)
    return _norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.025), 0.18)
def net_bed(d):  # server room: low air + fan hum + sparse relay ticks and tiny status blips
    t = T(d); n = len(t)
    air = _band(np.cumsum(rng.standard_normal(n)) * 0.02, 60, 500); air = air / (np.abs(air).max() + 1e-9) * 0.5
    hum = 0.25 * np.sin(2 * np.pi * 100 * t) + 0.12 * np.sin(2 * np.pi * 200 * t + 1)
    bed = air + hum * (0.8 + 0.2 * np.sin(2 * np.pi * 0.3 * t))
    k = 0.0
    while k < d - 0.1:
        k += rng.uniform(0.25, 0.9); i = int(k * SR)
        if rng.random() < 0.6:
            tt = T(0.012); s = _band(rng.standard_normal(len(tt)), 2500, 7000) * np.exp(-tt / 0.002) * 0.9
        else:
            tt = T(0.035); s = np.sin(2 * np.pi * rng.choice([1760, 2349, 2637]) * tt) * np.exp(-tt / 0.012) * 0.35
        if i + len(s) < n: bed[i:i + len(s)] += s
    fade = np.minimum(1, np.minimum(t / 0.6, (d - t) / 0.6))
    return _norm(bed * fade, 0.09)
def data_burst(d):  # bits moving: quick quiet chirps
    t = T(d); out = np.zeros(len(t)); k = 0.0
    while k < d - 0.02:
        tt = T(rng.uniform(0.008, 0.02)); f = rng.uniform(1800, 4200)
        s = np.sin(2 * np.pi * f * tt) * np.hanning(len(tt)); i = int(k * SR)
        if i + len(s) < len(out): out[i:i + len(s)] += s * rng.uniform(0.4, 1)
        k += rng.uniform(0.025, 0.06)
    fade = np.minimum(1, np.minimum(t / 0.08, (d - t) / 0.12))
    return _norm(out * fade, 0.1)

out = np.zeros(N + 2 * SR, np.float32)
G = {'click': (lambda: click(), 0.22), 'tick': (tick, 0.25), 'highlight': (lambda: highlighter(0.5), 0.35), 'ching': (ching, 0.2), 'reject': (rejected, 0.12),
     'whoosh': (soft_whoosh, 0.35), 'whoosh_big': (big_whoosh, 0.25), 'pop': (pop, 0.5), 'chime': (chime, 0.16), 'boing': (boing, 0.28), 'bwomp': (bwomp, 0.22),
     'alarm': (alarm, 0.2), 'sparkle': (sparkle, 0.4), 'rimshot': (rimshot, 0.4)}
for k, (f, g) in G.items():
    for t in X.get(k, []): place(out, f(), t - (0.05 if k == 'ching' else 0), g)
for a, b in X['net']: place(out, net_bed(b - a), a, 0.5)
for a, b in X['data']: place(out, data_burst(max(0.25, b - a)), a, 0.3)
os.makedirs('audio', exist_ok=True)
score._write('audio/sfx2.wav', np.repeat(out[:N, None], 2, 1))
# voice: warmth/bass + presence, gentle compression
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'voice_cut.wav', '-af',
    'highpass=f=60,equalizer=f=110:t=q:w=0.9:g=4.5,equalizer=f=250:t=q:w=1.2:g=1.5,equalizer=f=3200:t=q:w=1.5:g=1.5,'
    f'acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=2,apad=whole_dur={DUR}', '-ar', '48000', '-ac', '2', 'audio/voice2.wav'], check=True)
# music: only under the opening, very low, out by ~12 s
if len(sys.argv) > 1:   # faint opening bed, ~-43 LUFS before ducking, gone by ~12.5 s
    score.render_score(sys.argv[1], 13, score.spans_from_audio('voice_cut.wav'), 'audio/open_score.wav', base_lufs=-43)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'audio/open_score.wav', '-af', f'afade=t=in:d=0.3,afade=t=out:st=9.5:d=3,apad=whole_dur={DUR}', '-ar', '48000', '-ac', '2', 'audio/open_score_pad.wav'], check=True)
else:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'anullsrc=r=48000:cl=stereo', '-t', str(DUR), 'audio/open_score_pad.wav'], check=True)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'audio/voice2.wav', '-i', 'audio/sfx2.wav', '-i', 'audio/open_score_pad.wav', '-filter_complex',
    '[0:a][1:a][2:a]amix=inputs=3:normalize=0:duration=first[o]', '-map', '[o]', '-ar', '48000', '-ac', '2', 'audio/premix.wav'], check=True)
os.makedirs('remotion/public/audio', exist_ok=True)
g = -14.0 - score.lufs('audio/premix.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'audio/premix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:level=false', '-ar', '48000', 'remotion/public/audio/mix.wav'], check=True)
print('mix LUFS', score.lufs('remotion/public/audio/mix.wav'))
