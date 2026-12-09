import json, numpy as np, wave
E = json.load(open('edl.json')); FPS = E['fps']
w = wave.open('src48.wav'); SR = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
out = np.zeros(int(E['frames'] / FPS * SR) + SR, np.float32)
X = int(0.004 * SR)  # 4 ms fades at every join
ramp = np.linspace(0, 1, X, dtype=np.float32)
for e in E['edl']:
    a = int(round(e['src'] * SR)); n = int(round(e['n'] / FPS * SR)); o = int(round(e['out'] / FPS * SR))
    seg = x[a:a + n].copy()
    seg[:X] *= ramp; seg[-X:] *= ramp[::-1]
    out[o:o + len(seg)] += seg
out = out[:int(E['frames'] / FPS * SR)]
ww = wave.open('voice_cut.wav', 'wb'); ww.setnchannels(1); ww.setsampwidth(2); ww.setframerate(SR)
ww.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); ww.close()
print('voice_cut.wav', len(out) / SR)
