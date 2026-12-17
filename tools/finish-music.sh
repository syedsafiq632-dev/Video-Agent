#!/bin/bash
# Gabung video + muzik sahaja (tanpa suara), dengan fade masuk/keluar.
# Usage: tools/finish-music.sh <project_dir> [music_file]
set -e; P=$1; M=${2:-$P/audio/music.mp3}
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/video.mp4")
ffmpeg -v error -y -i "$P/video.mp4" -i "$M" \
  -af "afade=t=in:d=1,afade=t=out:st=$(echo "$D - 2" | bc):d=2,loudnorm=I=-14:TP=-1.5:LRA=11" \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$P/final.mp4"
echo "OK: $P/final.mp4"
