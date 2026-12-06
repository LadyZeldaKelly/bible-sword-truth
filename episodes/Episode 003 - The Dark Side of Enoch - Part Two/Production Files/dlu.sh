#!/bin/bash
# usage: lines "CODE FULL_CONTENT_URL" on stdin → public/ep003/img/CODE-slug.png
cd "$(dirname "$0")"
D=/home/user/bible-sword-truth/public/ep003/img
while read code url; do
  slug=$(python3 -c "import json;print({r['code']:r['slug'] for r in json.load(open('work/image-prompts.json'))}['$code'])")
  curl -sfL -o "$D/$code-$slug.png" "$url" && echo "$code $(identify -format '%wx%h' "$D/$code-$slug.png")" || echo "$code FAILED"
done
