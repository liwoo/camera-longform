#!/bin/zsh
# Render the main composition in ~7.6k-frame chunks (a compositor crash then costs one chunk, not 20 min), with a stall watchdog:
# no frame progress for 300 s -> kill -> the loop retries the chunk once. Finished chunks are kept, so re-running resumes.
# usage (from the project dir, in the BACKGROUND): render_long.sh [COMP=LF3] [STEP=7600]   -> out/chunks/<COMP>-c<start>.mp4
COMP=${1:-LF3}; STEP=${2:-7600}
cd remotion; mkdir -p ../out/chunks
TOTAL=$(node -e "const d=require('./src/lf3.json');console.log(Math.round(d.total*24))")
[[ $COMP == Hook ]] && TOTAL=$(node -e "const d=require('./src/hook.json');console.log(Math.round(d.total*24))")
watchdog() { local log=$1 last="" since=$(date +%s) cur
  while sleep 15; do
    cur=$(grep -o 'Rendered [0-9]*\|Encoded [0-9]*' $log 2>/dev/null | tail -1)
    if [[ "$cur" != "$last" ]]; then last=$cur; since=$(date +%s)
    elif (( $(date +%s) - since > 300 )); then echo "$(date +%T) stall at $cur -> kill"; pkill -f "remotion render src/index.ts $COMP"; since=$(date +%s); fi
  done }
for ((s=0; s<TOTAL; s+=STEP)); do
  e=$(( s+STEP-1 < TOTAL-1 ? s+STEP-1 : TOTAL-1 )); f=../out/chunks/$COMP-c$s.mp4; log=../out/chunks/$COMP-c$s.log
  for try in 1 2; do
    [[ -s $f ]] && break
    echo "$(date +%T) chunk $s-$e try $try"
    watchdog $log & WD=$!
    npx remotion render src/index.ts $COMP $f --codec h264 --crf 20 --concurrency 4 --frames=$s-$e \
      --offthreadvideo-cache-size-in-bytes=1500000000 > $log 2>&1 || rm -f $f
    kill $WD 2>/dev/null
  done
  [[ -s $f ]] || { echo "FAILED chunk $s (see $log)"; exit 1; }
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $f | grep -m1 .)
  echo "chunk $s: $n frames (expected $((e-s+1)))"
done
echo "DONE $COMP $TOTAL frames"
