"""Pause squeeze. segs.json = [[a,b], ...] the KEPT takes in raw-file seconds (retakes/false starts already dropped, word-snapped).
Inside each take every silence >= MINGAP is cut to LEAD+TAIL (~0.1 s), blips < 0.12 s dropped, joins frame-snapped.
-> edl.json {fps, src_fps, frames, edl:[{src,n,out,seg}]} + owords.json (raw words remapped to output time).
usage: python3 cut.py [SRC_FPS=24000/1001]"""
import json, sys, numpy as np
from fractions import Fraction
SEGS = [tuple(x) for x in json.load(open('segs.json'))]
db = np.load('rms10ms.npy')
THR, MINGAP, TAIL, LEAD = -50.0, 0.13, 0.065, 0.045   # dBFS speech gate, min pause to cut, kept tail/lead (tested on Osmo + DJI mic)
SRC_FPS = float(Fraction(sys.argv[1])) if len(sys.argv) > 1 else 24000 / 1001
FPS = 24
keep = []
for (a, b) in SEGS:
    i0, i1 = int(a * 100), int(b * 100)
    on = np.where(db[i0:i1] > THR)[0]
    if len(on) == 0: continue
    runs = []; s = p = on[0]
    for k in on[1:]:
        if (k - p) * 0.01 >= MINGAP: runs.append((s, p)); s = k
        p = k
    runs.append((s, p))
    for r0, r1 in [(i0 + r0, i0 + r1) for r0, r1 in runs]:
        x0 = max(a, r0 * 0.01 - LEAD); x1 = min(b, (r1 + 1) * 0.01 + TAIL)
        if keep and x0 - keep[-1][1] < 0.02 and keep[-1][2] == (a, b): keep[-1][1] = x1
        else: keep.append([x0, x1, (a, b)])
keep = [k for k in keep if k[1] - k[0] >= 0.12]
edl = []; out = 0
for x0, x1, seg in keep:
    fs = int(round(x0 * SRC_FPS)); n = max(1, int(round((x1 - x0) * FPS)))
    edl.append({'src': round(fs / SRC_FPS, 4), 'n': n, 'out': out, 'seg': list(seg)}); out += n
tot = out / FPS; src_tot = sum(b - a for a, b in SEGS)
print(f'intervals {len(edl)}  takes {src_tot:.1f}s -> {tot:.1f}s ({tot/60:.2f} min), squeezed {src_tot-tot:.1f}s')
json.dump({'fps': FPS, 'src_fps': SRC_FPS, 'frames': out, 'edl': edl}, open('edl.json', 'w'))
W = json.load(open('words.json')); ow = []
for e in edl:
    a = e['src']; b = a + e['n'] / FPS
    for w in W:
        mid = (w[0] + min(w[1], w[0] + 0.6)) / 2
        if a <= mid < b: ow.append([round(e['out'] / FPS + max(0, w[0] - a), 3), w[2]])
json.dump(ow, open('owords.json', 'w')); print(len(ow), 'words')
