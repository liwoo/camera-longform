#!/bin/zsh
# Stage 3: transcribe the CUT voice (voice_cut.wav) -> vw.json [[start,end,word]] in OUTPUT seconds + vw_lines.txt (one sentence per line).
# This is the clock every graphic anchors to (build.py a()), and the source of the .srt. Re-run whenever segs.json changes.
# usage: transcribe_cut.sh ["vocab prompt"]
set -e
PROMPT=${1:-}; W=${WHISPER_DIR:-$HOME/.cache/whisper.cpp}
ffmpeg -loglevel error -y -i voice_cut.wav -ar 16000 -ac 1 voice16k.wav
$W/build/bin/whisper-cli -m $W/ggml-medium.en.bin -f voice16k.wav -ml 1 -sow -oj -of vwords -t 6 ${PROMPT:+--prompt "$PROMPT"} > whisper.log 2>&1
python3 - <<'PY'
import json
T = json.load(open('vwords.json'))['transcription']; W = []
for t in T:
    tx = t['text']
    if not tx.strip(): continue
    a, b = t['offsets']['from'] / 1000, t['offsets']['to'] / 1000
    if tx.startswith(' ') or not W: W.append([a, b, tx.strip()])
    else: W[-1][1] = b; W[-1][2] += tx
json.dump(W, open('vw.json', 'w'))
out = []; cur = []; t0 = None
for w in W:
    if t0 is None: t0 = w[0]
    cur.append(w[2])
    if w[2].endswith(('.', '?', '!')): out.append(f'{t0:8.2f} ' + ' '.join(cur)); cur = []; t0 = None
if cur: out.append(f'{t0:8.2f} ' + ' '.join(cur))
open('vw_lines.txt', 'w').write('\n'.join(out) + '\n')
print('vw.json', len(W), 'words; vw_lines.txt', len(out), 'lines')
PY
