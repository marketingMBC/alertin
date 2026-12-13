#!/bin/zsh
# Codifica la secuencia PNG de una toma a MP4 1920×1080 30 fps y copia sus anclas a la composición.
set -e
T=$1; D=${0:A:h}; O=$D/../composicion/assets/video
mkdir -p $O
ffmpeg -y -loglevel error -framerate 30 -start_number 0 -i $D/out/$T/f_%04d.png -vf "scale=1920:1080:flags=lanczos,format=yuv420p" \
  -c:v libx264 -preset slow -crf 15 -g 15 -movflags +faststart $O/$T.mp4
cp $D/out/$T/f-anclas.json $O/$T-anclas.json
ffprobe -v error -show_entries format=duration -of csv=p=0 $O/$T.mp4
