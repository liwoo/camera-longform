"""Timeline DSL for camera long-forms. A video's build.py does `from build_lib import *`, lists its scenes, then calls finalize().
All times are OUTPUT seconds (after the pause squeeze). Anchor every beat to a spoken word with a(word, near) so graphics land on the
word, not on a guess. Writes remotion/src/lf3.json (the engine's timeline) and sfx.json (sound cues for mix.py)."""
import json, re
V = json.load(open('vw.json')); E = json.load(open('edl.json'))
FPS = E['fps']; TOTAL = E['frames'] / FPS
S, SIDES, POPS, MOM = [], [], [], []

def a(word, near, win=6):
    """time of the spoken `word` closest to `near` (output s). Raises if it isn't said within +-win s: fix the anchor, never guess."""
    w0 = re.sub(r'[^a-z0-9%$.]', '', word.lower())
    best = None
    for w in V:
        tx = re.sub(r'[^a-z0-9%$.]', '', w[2].lower()).rstrip('.')
        if tx.startswith(w0.rstrip('.')) and abs(w[0] - near) <= win:
            if best is None or abs(w[0] - near) < abs(best - near): best = w[0]
    if best is None: raise SystemExit(f'anchor not found: {word} @ {near}')
    return round(best, 3)

def sc(kind, f, to, **k):
    """a full-frame graphic scene; the camera shrinks to the circle inset (fullc for 'card'). kinds: evidence diagram code chart ledger
    trace alert contents card sting cta (see references/scenes.md)"""
    d = dict(kind=kind, **k); d['from'] = f; d['to'] = to; S.append(d); return d
def side(f, to, lines, kicker=None, top=None):
    """split screen: camera slides left, a paper panel on the right with lines {at,text,size,big} or handwritten chips {at,chip,tone}"""
    SIDES.append(dict({'from': f, 'to': to, 'lines': lines, 'kicker': kicker}, **({'top': top} if top else {})))
def pop(at, to, text, x=1450, y=760, **k):
    """handwritten aside written straight onto the footage while the speaker is full-frame (rot, size, dark=highlighter loop)"""
    POPS.append(dict(at=at, to=to, text=text, x=x, y=y, **k))
def mom(at, text, ok=False, **k):
    """a 1.8 s tick (ok) / cross note above the camera circle. Sound: reject for a cross; for a tick ching ONLY when money/a transaction
    succeeds, otherwise pass sfx='chime' (e.g. 'locked', 'flagged early')"""
    MOM.append(dict(at=at, text=text, ok=ok, **k))
def ev(img, f, to, source, hl=(), claim=None, **k):
    """evidence: shots/<img>.png full width, slow pull-out from the highlighted line, highlighter wipes at hl=[(target_index, t)]"""
    return sc('evidence', f, to, img=img, source=source, hl=[{'i': i, 'at': t} for i, t in hl], claim=claim, **k)
def pull(fx, fy, z0=1.35, d=3.5, at=None):
    """slow zoom-out from (fx,fy) at scale z0 to 1 over d s: the A2UI 'detail -> whole page' move"""
    return {'fx': fx, 'fy': fy, 'z0': z0, 'd': d, **({'at': at} if at else {})}

def finalize(acts, sections, cover, jokes=None, chimes=(), plain_max=3.0):
    """camera track + validation + lf3.json + sfx.json.
    acts: chapter names for the act cards; sections: [{'from','to','label'}] (top-right running label);
    cover: frame-0 cover {until, kicker, lines, question, img, caption}; jokes: {'boing':[t..], 'alarm':[..], 'bwomp':[..], 'rimshot':[..], 'sparkle':[..]};
    chimes: key-point times (soft two-note bell)."""
    S.sort(key=lambda s: s['from'])
    segs = [(s['from'], s['to'], 'fullc' if s['kind'] == 'card' else 'circle') for s in S] + [(s['from'], s['to'], 'side') for s in SIDES]
    segs.sort()
    track = []; t = 0.0
    for f, to, m in segs:
        if f > t + 0.01: track.append([round(t, 3), 'full'])
        track.append([round(f, 3), m]); t = max(t, to)
    if t < TOTAL - 0.01: track.append([round(t, 3), 'full'])
    tr2 = []
    for x in track:
        if not tr2 or tr2[-1][1] != x[1]: tr2.append(x)
    for s in S:  # visuals stay under the camera while it grows back
        nxt = [x for x in tr2 if abs(x[0] - s['to']) < 0.01]
        if nxt and nxt[0][1] in ('full', 'side') and s['kind'] != 'card': s['to'] = round(s['to'] + 0.5, 3)
    bad = []  # the 3-second rule: plain face (full frame, no pop) never longer than plain_max
    for i, (f, m) in enumerate(tr2):
        if m != 'full': continue
        to = tr2[i + 1][0] if i + 1 < len(tr2) else TOTAL; k = f
        while k < to:
            if any(p['at'] <= k + 0.05 < p['to'] for p in POPS): k += 0.1; continue
            st = k
            while k < to and not any(p['at'] <= k + 0.05 < p['to'] for p in POPS): k += 0.1
            if k - st > plain_max: bad.append((round(st, 1), round(k, 1)))
    overlap = [(a1[0], a2[0]) for a1, a2 in zip(segs, segs[1:]) if a2[0] < a1[1] - 0.01]
    full_time = sum((tr2[i + 1][0] if i + 1 < len(tr2) else TOTAL) - f for i, (f, m) in enumerate(tr2) if m == 'full')
    print('scenes', len(S), 'sides', len(SIDES), 'pops', len(POPS), 'moments', len(MOM))
    print(f'full-face total {full_time:.1f}s of {TOTAL:.1f}s')
    print('PLAIN-FACE GAPS >%.0fs (must be empty):' % plain_max, bad)
    print('OVERLAPS (must be empty):', overlap[:8])
    cuts = [round(e['out'] / FPS, 3) for e in E['edl']]
    punch = [0] + [(i % 2) for i in range(1, len(cuts) + 1)]  # alternate 1.0 / punched-in framing at each jump cut
    D = dict(total=TOTAL, acts=acts, scenes=S, sides=SIDES, pops=POPS, moments=MOM, camTrack=tr2, cuts=cuts, punch=punch, sections=sections, cover=cover)
    json.dump(D, open('remotion/src/lf3.json', 'w'), indent=0)
    X = {k: [] for k in ('highlight', 'click', 'tick', 'ching', 'reject', 'whoosh', 'whoosh_big', 'pop', 'chime', 'boing', 'bwomp', 'alarm', 'sparkle', 'rimshot', 'net', 'data')}
    for s in S:
        for h in (s.get('hl', []) if s['kind'] == 'evidence' else []): X['highlight'].append(h['at'])
        for n in s.get('nodes', []): X['click'].append(n['at'])
        for p in s.get('packets', []): X['data'].append([p['s'], p['e']])
        for r in (s.get('rows', []) if s['kind'] == 'trace' else []): X['data'].append([r['at'], r['at'] + 0.5])
        for c in s.get('counters', []): X['data'].append([c['at'], c['at'] + c['dur']])
        for p in s.get('panes', []):
            for ln in p['lines']:
                if ln['text']: X['tick'].append(ln['at'])
        if s['kind'] in ('diagram', 'trace'): X['net'].append([s['from'], s['to']])
        if s['kind'] == 'card': X['whoosh_big'].append(s['from'] - 0.15)
        elif s['from'] > 0.5: X['whoosh'].append(s['from'] - 0.12)
        if s['kind'] == 'trace' and s.get('lockAt'): X['click'].append(s['lockAt'])
        if s['kind'] == 'alert': X['chime'].append(s['cardAt'])
    for m in MOM: X[m.get('sfx') or ('ching' if m['ok'] else 'reject')].append(m['at'])
    for p in POPS: X['pop'].append(p['at'])
    for sd in SIDES: X['whoosh'].append(sd['from'] - 0.1); X['whoosh'].append(sd['to'] - 0.25)
    for k, v in (jokes or {}).items(): X[k] += list(v)
    X['chime'] += list(chimes)
    for k in ('whoosh', 'chime'):
        o = []
        for t in sorted(X[k]):
            if not o or t - o[-1] > 0.5: o.append(t)
        X[k] = o
    json.dump(X, open('sfx.json', 'w'))
    print({k: len(v) for k, v in X.items()})
    if bad or overlap: print('\n!! fix the plain-face gaps / overlaps above before rendering (add a pop, side or scene)')
    return D
