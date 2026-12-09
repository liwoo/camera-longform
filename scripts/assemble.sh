#!/bin/zsh
# Join hook + main chunks WITHOUT losing frames, splice the audio, mux, verify.
# The mp4 concat demuxer drops ~1 frame per join on Remotion h264 -> remux every piece to MPEG-TS and use the concat protocol.
# usage (from the project dir): assemble.sh out/<slug>-longform-vN.mp4     needs out/chunks/Hook-c0.mp4 (optional) + out/chunks/LF3-c*.mp4
set -e
OUT=$1; T=$(mktemp -d)
cd out/chunks; parts=()
[[ -s Hook-c0.mp4 ]] && parts+=(Hook-c0)
for n in $(ls LF3-c*.mp4 | sed -E "s/LF3-c([0-9]+)\.mp4/\1/" | sort -n); do parts+=(LF3-c$n); done   # numeric order: c7600 before c15200
cat=""; total=0
for p in $parts; do
  ffmpeg -loglevel error -y -i $p.mp4 -map 0:v -c copy -bsf:v h264_mp4toannexb -f mpegts $T/$p.ts
  n=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $T/$p.ts | grep -m1 .); total=$((total+n))
  echo "$p $n frames"; cat="$cat|$T/$p.ts"
done
cd ../..
ffmpeg -loglevel error -y -i "concat:${cat#|}" -c copy -r 24 $T/video.mp4
got=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $T/video.mp4 | grep -m1 .)
echo "joined $got frames (sum of parts $total)"; [[ $got == $total ]] || { echo "FRAME LOSS AT JOIN"; exit 1; }
ffmpeg -loglevel error -y -i remotion/public/audio/mix.wav -ar 48000 -ac 2 $T/main.wav
if [[ -s out/chunks/Hook-c0.mp4 ]]; then
  HF=$(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 out/chunks/Hook-c0.mp4 | grep -m1 .)
  HD=$(python3 -c "print($HF/24)")
  ffmpeg -loglevel error -y -i remotion/public/audio/hook_mix.wav -af "apad,atrim=0:$HD" -ar 48000 -ac 2 $T/hook.wav
  ffmpeg -loglevel error -y -i $T/hook.wav -i $T/main.wav -filter_complex "[0:a][1:a]concat=n=2:v=0:a=1[a]" -map "[a]" $T/audio.wav
else cp $T/main.wav $T/audio.wav; fi
ffmpeg -loglevel error -y -i $T/video.mp4 -i $T/audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $OUT
echo "video frames: $(ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $OUT | grep -m1 .)"
ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 $OUT
ffmpeg -i $OUT -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
rm -rf $T; ls -la $OUT
