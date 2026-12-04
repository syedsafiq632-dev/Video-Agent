#!/bin/bash
# Jana voiceover BM dengan ElevenLabs dan susun ikut masa.
# Usage: tools/voiceover.sh <project_dir> <duration_seconds> [voice_id]
# SKIP_TTS=1 -> guna semula vo/l<i>.mp3 sedia ada (susun semula masa sahaja)
# vo.txt format per baris:  start_saat|atempo|teks
# API key disuntik oleh proxy environment (host api.elevenlabs.io) - header placeholder sahaja.
set -e
P=$1; DUR=$2; V=${3:-nPczCjzI2devNBz1zQrb}   # default: Brian (premade, boleh guna pelan percuma)
mkdir -p "$P/vo"; i=0; inputs=(); filt=""; labels=""
while IFS='|' read -r st tempo txt; do
  [ -z "$txt" ] && continue
  if [ -n "$SKIP_TTS" ] && [ -s "$P/vo/l$i.mp3" ]; then code=200; else
  body=$(python3 -c 'import json,sys;print(json.dumps({"text":sys.argv[1],"model_id":"eleven_multilingual_v2","voice_settings":{"stability":0.5,"similarity_boost":0.8,"style":0.25}}))' "$txt")
  code=$(curl -sS --max-time 90 -o "$P/vo/l$i.mp3" -w "%{http_code}" -X POST \
    "https://api.elevenlabs.io/v1/text-to-speech/$V?output_format=mp3_44100_128" \
    -H "xi-api-key: proxy-injected" -H "Content-Type: application/json" -d "$body"); fi
  [ "$code" = 200 ] || { echo "TTS gagal ($code):"; cat "$P/vo/l$i.mp3"; exit 1; }
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/vo/l$i.mp3")
  echo "baris $i: ${d}s (mula $st, tempo $tempo)"
  inputs+=(-i "$P/vo/l$i.mp3")
  ms=$(python3 -c "print(int(float('$st')*1000))")
  filt+="[$i]atempo=$tempo,adelay=$ms:all=1[a$i];"; labels+="[a$i]"; i=$((i+1))
done < "$P/vo.txt"
ffmpeg -v error -y "${inputs[@]}" -filter_complex "${filt}${labels}amix=inputs=$i:normalize=0,apad=whole_dur=$DUR,loudnorm=I=-15:TP=-1.5,atrim=0:$DUR[out]" -map "[out]" -ar 44100 "$P/vo/vo.wav"
echo "OK: $P/vo/vo.wav"
