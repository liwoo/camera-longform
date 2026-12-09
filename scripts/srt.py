"""Subtitles + chapter times for the FINAL file (hook + main).
Captions come from vw.json (cut-audio words), max ~42 chars / 3.2 s, broken at sentence ends; whisper mishearings fixed by FIX
(extend per video: product names it keeps getting wrong). With remotion/src/hook.json present, the hook clips are captioned from their
source words and everything after is shifted by the hook length (frames/24).
usage: python3 srt.py out/<slug>-longform-vN.srt ['{"spam":"span"}']  -> also prints chapter lines from lf3.json sections"""
import json, os, sys
FIX = {'Claw,': 'Claude,', 'Agenic': 'agentic', 'spam': 'span'}
if len(sys.argv) > 2: FIX.update(json.loads(sys.argv[2]))
V = json.load(open('vw.json')); L = json.load(open('remotion/src/lf3.json'))
H = json.load(open('remotion/src/hook.json')) if os.path.exists('remotion/src/hook.json') else None
OFF = (round(H['total'] * 24) / 24) if H else 0.0
fix = lambda w: FIX.get(w, w)
def group(words, shift):
    caps = []; cur = []
    for a, b, w in words:
        w = fix(w)
        if cur and (len(' '.join(x[2] for x in cur) + ' ' + w) > 42 or b - cur[0][0] > 3.2): caps.append(cur); cur = []
        cur.append((a, b, w))
        if w.endswith(('.', '?', '!')): caps.append(cur); cur = []
    if cur: caps.append(cur)
    return [(c[0][0] + shift, c[-1][1] + shift, ' '.join(x[2] for x in c)) for c in caps if c[0][2]]
caps = []
if H:
    for c in H['clips']:
        a, b = c['src'], c['src'] + c['frames'] / 24
        caps += group([w for w in V if w[0] >= a - 0.02 and w[1] <= b + 0.05], c['at'] - a)  # whole words only: edge words belong to the neighbours
    caps.append((H['cardAt'], H['total'] - 0.05, H.get('rewindLabel') or f"{int(H.get('mainTotal', L['total']) // 60)} minutes earlier…"))
caps += group(V, OFF)
ts = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round(t % 1 * 1000)) % 1000:03d}"
out = []
for i, (a, b, tx) in enumerate(caps):
    nb = caps[i + 1][0] if i + 1 < len(caps) else b
    out.append(f"{i + 1}\n{ts(a)} --> {ts(min(b + 0.25, nb))}\n{tx}\n")
open(sys.argv[1], 'w').write('\n'.join(out)); print(sys.argv[1], len(caps), 'captions; hook offset', round(OFF, 3))
print('\nchapters (rename to viewer-facing titles; YouTube needs 0:00 first and >= 10 s each):')
mmss = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
if H: print('0:00 Cold open')
for s in L['sections']: print(f"{mmss(s['from'] + OFF)} {s['label'].title()}")
