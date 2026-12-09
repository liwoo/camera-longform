#!/bin/zsh
# Stage 1: raw footage -> src48.wav (cut source), rms10ms.npy (speech gate), raw word transcript (words.json + raw_readable.txt).
# usage (from the project dir): prep.sh RAW.MP4 ["vocab prompt: product names, acronyms"]   ~8-12 min for 30 min of footage (whisper runs in background)
set -e
RAW=$1; PROMPT=${2:-}; H=${0:A:h}; W=${WHISPER_DIR:-$HOME/.cache/whisper.cpp}
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height,r_frame_rate,color_transfer -of compact=p=0 "$RAW"
ffmpeg -loglevel error -y -i "$RAW" -vn -ac 1 -ar 48000 -c:a pcm_s16le src48.wav
python3 - <<'PY'
import wave, numpy as np
w = wave.open('src48.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
h = 480; n = len(x) // h
np.save('rms10ms.npy', 20 * np.log10(np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)) + 1e-9))
print('rms10ms.npy', n, 'hops')
PY
if [[ ! -s transcript_words.json ]]; then
  ffmpeg -loglevel error -y -i src48.wav -ar 16000 -ac 1 raw16k.wav
  $W/build/bin/whisper-cli -m $W/ggml-medium.en.bin -f raw16k.wav -ml 1 -sow -oj -of transcript_words -t 6 ${PROMPT:+--prompt "$PROMPT"} > whisper_raw.log 2>&1
fi
python3 $H/words.py
python3 - <<'PY'
import json
W = json.load(open('words.json')); out = []; cur = []; t0 = None
for w in W:
    if t0 is None: t0 = w[0]
    cur.append(w[2])
    if w[2].endswith(('.', '?', '!')) or w[0] - t0 > 12: out.append(f'{t0:8.2f} ' + ' '.join(cur)); cur = []; t0 = None
if cur: out.append(f'{t0:8.2f} ' + ' '.join(cur))
open('raw_readable.txt', 'w').write('\n'.join(out) + '\n'); print('raw_readable.txt', len(out), 'lines')
PY
