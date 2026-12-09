#!/bin/bash
# usage: lines "CODE FULL_CONTENT_URL" on stdin → public/ep004/img/CODE-slug.png
cd "$(dirname "$0")"
D=/home/user/bible-sword-truth/public/ep004/img
while read code url; do
  [ -z "$code" ] && continue
  slug=$(python3 -c "import json;print({r['code']:r['slug'] for r in json.load(open('work/image-prompts.json'))}['$code'])")
  curl -sfL -o "$D/$code-$slug.png" "$url" && echo "$code $(python3 -c "import struct;f=open('$D/$code-$slug.png','rb').read(24);print(*struct.unpack('>II',f[16:24]))")" || echo "$code FAILED"
done
