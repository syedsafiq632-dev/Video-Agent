#!/bin/bash
# Gabung video + suara. Usage: tools/finish.sh <project_dir>
set -e; P=$1
ffmpeg -v error -y -i "$P/video.mp4" -i "$P/vo/vo.wav" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$P/final.mp4"
echo "OK: $P/final.mp4"
