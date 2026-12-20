#!/bin/bash
# Post ke Threads (Meta Threads API). Token disuntik oleh proxy untuk graph.threads.net.
# Usage:
#   tools/threads-post.sh "teks"                       # post teks
#   tools/threads-post.sh "teks" image <url_awam>      # post gambar (JPEG/PNG)
#   tools/threads-post.sh "teks" video <url_awam>      # post video (MP4)
# Media mesti ada URL awam (Threads ambil sendiri dari URL).
set -e
TXT=$1; TYPE=${2:-text}; URL=$3
API=https://graph.threads.net/v1.0
AUTH=(-H "Authorization: Bearer proxy-injected")
[ ${#TXT} -le 500 ] || { echo "Teks melebihi 500 aksara (${#TXT})"; exit 1; }
args=(--form-string "text=$TXT")
[ -n "$TOPIC_TAG" ] && args+=(--form-string "topic_tag=$TOPIC_TAG")   # tag topik (pilihan, tanpa #)
case $TYPE in
  text)  args+=(--form-string "media_type=TEXT") ;;
  image) args+=(--form-string "media_type=IMAGE" --form-string "image_url=$URL") ;;
  video) args+=(--form-string "media_type=VIDEO" --form-string "video_url=$URL") ;;
  *) echo "Jenis tak dikenali: $TYPE"; exit 1 ;;
esac
r=$(curl -sS --max-time 60 "${AUTH[@]}" -X POST "$API/me/threads" "${args[@]}")
id=$(echo "$r" | python3 -c 'import json,sys;print(json.load(sys.stdin).get("id",""))')
[ -n "$id" ] || { echo "Gagal cipta post: $r"; exit 1; }
# Tunggu media siap diproses (video ambil masa)
for i in $(seq 1 60); do
  s=$(curl -sS "${AUTH[@]}" "$API/$id?fields=status,error_message" | python3 -c 'import json,sys;d=json.load(sys.stdin);print(d.get("status","FINISHED"),d.get("error_message",""))')
  case $s in FINISHED*) break;; ERROR*) echo "Media gagal: $s"; exit 1;; esac
  sleep 5
done
r=$(curl -sS --max-time 60 "${AUTH[@]}" -X POST "$API/me/threads_publish" --form-string "creation_id=$id")
pid=$(echo "$r" | python3 -c 'import json,sys;print(json.load(sys.stdin).get("id",""))')
[ -n "$pid" ] || { echo "Gagal publish: $r"; exit 1; }
link=$(curl -sS "${AUTH[@]}" "$API/$pid?fields=permalink" | python3 -c 'import json,sys;print(json.load(sys.stdin).get("permalink",""))')
echo "OK: $pid $link"
