#!/usr/bin/env bash
# usage: tools/dl_list.sh <dest_dir> < list   (lines: name|url)
d="$1"; mkdir -p "$d"
while IFS='|' read -r n u; do [ -z "$n" ] && continue; curl -sS -o "$d/$n.png" "$u" </dev/null; done
file "$d"/*.png | grep -vc "PNG image" || true
