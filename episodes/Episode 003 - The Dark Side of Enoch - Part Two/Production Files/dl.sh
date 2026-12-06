#!/bin/bash
# usage: dl.sh CODE SESSION GEN SIG FNAME-ENCODED  → public/ep003/img/CODE-slug.png
cd "$(dirname "$0")"
D=/home/user/bible-sword-truth/public/ep003/img
B=https://elevenlabsusercontent.com/database/workspace/5912974084434d93a191a526ca3755d1/content_generation
while read code sess gen q; do
  slug=$(python3 -c "import json;print({r['code']:r['slug'] for r in json.load(open('work/image-prompts.json'))}['$code'])")
  curl -sfL -o "$D/$code-$slug.png" "$B/$sess/$gen/content.png?$q" && echo "$code $(python3 -c "from PIL import Image;print(Image.open('$D/$code-$slug.png').size)" 2>/dev/null || identify -format '%wx%h' "$D/$code-$slug.png")" || echo "$code FAILED"
done
