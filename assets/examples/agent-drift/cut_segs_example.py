# Build the edit decision list: takes (word-snapped) -> pauses squeezed -> frame-snapped intervals.
import json, numpy as np
SEGS = [
 (11.10, 24.9), (94.45, 135.6), (158.9, 207.95), (216.45, 237.6),
 (335.7, 370.5), (410.4, 539.2), (553.25, 562.6), (568.45, 692.3),
 (693.6, 711.1), (715.9, 731.3), (737.0, 749.1), (750.35, 765.6), (766.85, 770.98), (776.4, 817.4),
 (823.5, 830.1), (846.4, 860.4), (861.55, 886.95), (887.3, 890.95), (898.55, 946.6), (957.25, 963.7),
 (968.6, 981.3), (986.25, 1044.95), (1070.2, 1113.7),
 (1121.8, 1124.7), (1156.8, 1172.0), (1178.7, 1189.6), (1194.38, 1201.9), (1202.05, 1234.2), (1240.35, 1249.55),
 (1262.4, 1265.95), (1267.55, 1284.3), (1288.05, 1299.6), (1305.1, 1308.6), (1312.65, 1319.85), (1322.4, 1323.95),
 (1347.75, 1351.4), (1359.1, 1391.0), (1407.9, 1494.15), (1494.2, 1506.4), (1507.6, 1513.95),
 (1517.85, 1524.7), (1527.0, 1548.5), (1552.3, 1557.6), (1566.85, 1588.45), (1612.8, 1650.2),
]
db = np.load('rms10ms.npy')
THR, MINGAP, TAIL, LEAD = -50.0, 0.13, 0.065, 0.045
SRC_FPS, FPS = 24000/1001, 24
def speech(a, b):
    i0, i1 = int(a*100), int(b*100)
    m = db[i0:i1] > THR
    # close tiny holes (<60ms) so consonant dips don't split words
    idx = np.where(m)[0]
    return i0, m
keep = []
for (a, b) in SEGS:
    i0, m = speech(a, b)
    on = np.where(m)[0]
    if len(on) == 0: continue
    # runs of speech separated by silent gaps >= MINGAP
    runs = []; s = on[0]; p = on[0]
    for k in on[1:]:
        if (k - p) * 0.01 >= MINGAP: runs.append((s, p)); s = k
        p = k
    runs.append((s, p))
    runs = [(i0 + r0, i0 + r1) for r0, r1 in runs if (r1 - r0) >= 3 or True]
    for r0, r1 in runs:
        x0 = max(a, r0*0.01 - LEAD); x1 = min(b, (r1+1)*0.01 + TAIL)
        if keep and x0 - keep[-1][1] < 0.02 and keep[-1][2] == (a, b): keep[-1][1] = x1
        else: keep.append([x0, x1, (a, b)])
# drop isolated blips < 0.12s (clicks, breaths)
keep = [k for k in keep if k[1] - k[0] >= 0.12]
# frame-snap
edl = []; out = 0
for x0, x1, seg in keep:
    fs = int(round(x0 * SRC_FPS)); n = max(1, int(round((x1 - x0) * FPS)))
    a = fs / SRC_FPS
    edl.append({'src': round(a, 4), 'n': n, 'out': out, 'seg': list(seg)})
    out += n
tot = out / FPS
src_tot = sum(b - a for a, b in SEGS)
print(f'intervals {len(edl)}  takes {src_tot:.1f}s -> {tot:.1f}s ({tot/60:.2f} min), squeezed {src_tot-tot:.1f}s')
json.dump({'fps': FPS, 'src_fps': SRC_FPS, 'frames': out, 'edl': edl}, open('edl.json', 'w'))
# remap words to output time
W = json.load(open('words.json')); ow = []
for e in edl:
    a = e['src']; b = a + e['n'] / FPS
    for w in W:
        mid = (w[0] + min(w[1], w[0] + 0.6)) / 2
        if a <= mid < b: ow.append([round(e['out']/FPS + max(0, w[0]-a), 3), w[2]])
json.dump(ow, open('owords.json', 'w'))
print(len(ow), 'words')
