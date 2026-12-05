#!/bin/sh
# Make a WebP copy of every PNG and JPG picture in the game's landing/assets (the site loads the WebP copies;
# the PNG and JPG files stay for the share preview and for older pages). Run it after new pictures are added,
# then commit the .webp files in the game repo. Needs cwebp (brew install webp).
set -e
GAME="${GAME_DIR:-$(cd "$(dirname "$0")/../.." && pwd)/Sheep Farm}"
SRC="$GAME/landing/assets"
[ -d "$SRC" ] || { echo "Not found: $SRC (set GAME_DIR to the game folder)"; exit 1; }
n=0
for f in "$SRC"/*.png "$SRC"/*.jpg; do
  [ -e "$f" ] || continue
  out="${f%.*}.webp"
  [ "$out" -nt "$f" ] && continue
  case "$f" in
    *.jpg) cwebp -quiet -q 80 -m 6 "$f" -o "$out" ;;
    *)     cwebp -quiet -q 88 -alpha_q 100 -m 6 "$f" -o "$out" ;;
  esac
  n=$((n + 1))
done
echo "Made $n WebP pictures in $SRC"
