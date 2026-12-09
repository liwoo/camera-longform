"""Cold-open hook: 4-6 of the strongest promise/payoff lines from the END of the video, replayed with their graphics, a "coming up" tag,
a big headline on the first (face) clip, whooshes between clips, then a riser + REWIND card ("N minutes earlier...") with rewind chirps,
over a synthesized trap beat ~7 dB under the voice that tape-stops into the card.
hook_picks.json: {"clips": [[a, b], ...]  OUTPUT seconds of the main edit (rough is fine: edges snap to silence),
                  "headline": ["Drift", "^^will^^", "happen."]   words on the first clip (^^x^^ = highlighter underline),
                  "rewindLabel": optional, default "<N> minutes earlier..."}
-> remotion/src/hook.json + audio/hook_mix.wav (copied to remotion/public/audio/). Needs audio/voice2.wav from mix.py.
usage: python3 hook_build.py"""
import json, os, sys, subprocess, numpy as np, wave, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import score
from sfxlib import SR, whoosh, click, place, _band, _norm
rng = np.random.default_rng(3)
# voice level per 10 ms on the cut voice
w = wave.open('voice_cut.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
h = 480; n = len(x) // h; db = 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9)
def snap(a, b):
    i = int(a * 100)
    for _ in range(15):
        if db[i - 1] < -45: break
        i -= 1
    j = int(b * 100)
    for _ in range(25):
        if db[j] < -45: break
        j += 1
    return max(0, i / 100 - 0.03), j / 100 + 0.05
PK = json.load(open('hook_picks.json')); RAW = [tuple(x) for x in PK['clips']]
FPS = 24; GAP = 0.1
clips = []; t = 0.0
for a, b in RAW:
    a, b = snap(a, b); nf = int(round((b - a) * FPS))
    clips.append(dict(src=round(a, 4), at=round(t, 4), frames=nf)); t += nf / FPS + GAP
clips[0].update(face=True, headline=PK['headline'])
t = round(t * FPS) / FPS
CARD = 2.2
MAIN = json.load(open('remotion/src/lf3.json'))['total']
H = dict(clips=clips, cardAt=t, card=CARD, total=t + CARD, mainTotal=MAIN, **({'rewindLabel': PK['rewindLabel']} if PK.get('rewindLabel') else {}))
json.dump(H, open('remotion/src/hook.json', 'w'), indent=1)
print(H['total'], [(c['src'], c['frames'] / FPS) for c in clips])
# ---- audio ----
DUR = H['total']; N = int(DUR * SR)
vw = wave.open('audio/voice2.wav'); ch = vw.getnchannels(); V = np.frombuffer(vw.readframes(vw.getnframes()), np.int16).astype(np.float32).reshape(-1, ch).mean(1) / 32768
voice = np.zeros(N + SR, np.float32); F = int(0.012 * SR); ramp = np.linspace(0, 1, F)
for c in clips:
    s = V[int(c['src'] * SR): int(c['src'] * SR) + int(c['frames'] / FPS * SR)].copy(); s[:F] *= ramp; s[-F:] *= ramp[::-1]
    o = int(c['at'] * SR); voice[o:o + len(s)] += s
voice = voice[:N]
sfx = np.zeros(N + 2 * SR, np.float32)
for c in clips[1:]: place(sfx, _band(whoosh(0.35), 300, 7000), c['at'] - 0.2, 0.45)
# riser into the card, then a rewind (reversed, accelerating chirps) on it
tr = np.arange(int(1.2 * SR)) / SR; rs = _band(rng.standard_normal(len(tr)), 500, 9000) * (tr / 1.2) ** 2.5
place(sfx, _norm(rs, 0.2), H['cardAt'] - 0.9, 0.4)
tw = np.arange(int(1.1 * SR)) / SR; rw = np.zeros(len(tw)); k = 0.0
while k < 1.05:
    d = 0.02; tt = np.arange(int(d * SR)) / SR; f = 3000 - 1800 * (k / 1.1)
    s = np.sin(2 * np.pi * f * tt) * np.hanning(len(tt)); i = int(k * SR); rw[i:i + len(s)] += s
    k += 0.09 * (1 - k / 1.3) + 0.015
place(sfx, _norm(_band(rw, 400, 6000) + 0.5 * whoosh(1.1)[::-1][:len(rw)], 0.3), H['cardAt'] + 0.05, 0.7)
sfx = sfx[:N]
# music: upbeat, under the voice, tape-stops into the card
subprocess.run([sys.executable, os.path.join(HERE, 'trap.py'), str(DUR + 1), str(H['cardAt'])], check=True)  # synthesized trap beat
mus_raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'audio/trap.wav', '-t', str(DUR + 1), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout
m = np.frombuffer(mus_raw, np.float32).copy()
ca = int(H['cardAt'] * SR); stop = int(0.7 * SR)
# tape stop: resample the next 0.7 s with a slowing playhead
pos = np.cumsum(np.linspace(1, 0.05, stop)); seg = np.interp(pos, np.arange(len(m) - ca), m[ca:]) * np.linspace(1, 0, stop)
mus = np.concatenate([m[:ca], seg, np.zeros(N)])[:N]
mus *= np.clip(np.arange(N) / (0.05 * SR), 0, 1)
# level: ~8 dB under the voice while the speaker talks, a bit up in the tiny gaps
# loudness match on the >150 Hz band (the 808's sub would otherwise fool a plain RMS), music ~7 dB under the voice before ducking
vrms = np.sqrt((_band(voice, 150, 12000) ** 2).mean()); mrms = np.sqrt((_band(mus[:ca], 150, 12000) ** 2).mean())
mus *= (vrms / mrms) * 10 ** (-7 / 20)
env = np.convolve(np.abs(voice), np.ones(2400) / 2400, mode='same'); duck = 1 - 0.3 * np.clip(env / (env.max() * 0.25), 0, 1)
mix = voice + mus * duck + sfx
st = np.repeat(mix[:, None], 2, 1)
score._write('audio/hook_premix.wav', st)
g = -14.0 - score.lufs('audio/hook_premix.wav')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', 'audio/hook_premix.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.89:level=false', '-ar', '48000', 'audio/hook_mix.wav'], check=True)
print('hook LUFS', score.lufs('audio/hook_mix.wav'))
os.makedirs('remotion/public/audio', exist_ok=True); shutil.copy('audio/hook_mix.wav', 'remotion/public/audio/hook_mix.wav')
