"""Transcript lookups.  tx.py raw A B          -> raw words between raw seconds A..B (words.json)
                    tx.py out A:B [C:D..]   -> cut-audio words (vw.json) with output time / raw source time"""
import json, sys
mode = sys.argv[1]
if mode == 'raw':
    W = json.load(open('words.json')); a, b = float(sys.argv[2]), float(sys.argv[3])
    print(' '.join(f"{w[2]}@{w[0]:.2f}" for w in W if a <= w[0] < b))
else:
    E = json.load(open('edl.json')); V = json.load(open('vw.json')); F = E['fps']
    def o2s(t):
        for e in E['edl']:
            a = e['out'] / F; b = a + e['n'] / F
            if a <= t < b: return e['src'] + (t - a)
        return float('nan')
    for r in sys.argv[2:]:
        a, b = map(float, r.split(':')); print('==', r)
        print(' '.join(f"{w[2]}@{w[0]:.2f}/{o2s(w[0]):.2f}" for w in V if a <= w[0] < b))
