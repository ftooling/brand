#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran
set -euo pipefail
export LC_ALL=C

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

python3 scripts/generate-marks.py --check
python3 scripts/verify-brand.py

fail() {
  echo "ASSET_FAIL: $*" >&2
  exit 1
}

check_raster() {
  local file="$1" line name dims w h channels corners
  while IFS= read -r line; do
    echo "  $line"
    name="${line%% *}"
    dims="$(awk '{print $2}' <<<"$line")"
    w="${dims%x*}"
    h="${dims#*x}"
    if [[ "$w" != "$h" ]]; then
      fail "non-square raster $name ($dims)"
    fi
    channels="$(awk '{print $3}' <<<"$line")"
    if [[ "$channels" != *srgba* ]]; then
      fail "raster is not 32-bit RGBA $name ($channels)"
    fi
    corners="$(grep -o 'TL=[^ ]* TR=[^ ]* BL=[^ ]* BR=[^ ]*' <<<"$line" || true)"
    if [[ "$corners" != "TL=srgba(0,0,0,0) TR=srgba(0,0,0,0) BL=srgba(0,0,0,0) BR=srgba(0,0,0,0)" ]]; then
      fail "non-transparent corner in $line"
    fi
  done < <(identify -format "%f[%p] %wx%h %[channels] TL=%[pixel:p{0,0}] TR=%[pixel:p{w-1,0}] BL=%[pixel:p{0,h-1}] BR=%[pixel:p{w-1,h-1}]\n" "$file")
}

shopt -s nullglob
pngs=(marks/*.png)
icos=(marks/*.ico)
if [[ ${#pngs[@]} -eq 0 || ${#icos[@]} -eq 0 ]]; then
  fail "no raster assets found"
fi

for file in "${pngs[@]}" "${icos[@]}"; do
  check_raster "$file"
done

# Social preview cards: exact dimensions, PNG integrity, file size sanity,
# non-blank luminance range, and obsidian or bone corner background.
check_social_png() {
  local file="$1" expected="$2" max_bytes="$3" min_bytes=12000
  local meta dims fmt size mean std minv maxv corner
  [[ -f "$file" ]] || fail "missing social card $file"
  meta="$(identify -format "%m %wx%h" "$file" 2>/dev/null)" || fail "unreadable PNG $file"
  fmt="${meta%% *}"
  dims="${meta#* }"
  [[ "$fmt" == "PNG" ]] || fail "not a PNG: $file ($fmt)"
  [[ "$dims" == "$expected" ]] || fail "wrong dimensions for $file: $dims != $expected"
  size="$(stat -c %s "$file")"
  [[ "$size" -ge "$min_bytes" ]] || fail "too small: $file ($size bytes < $min_bytes)"
  [[ "$size" -le "$max_bytes" ]] || fail "too large: $file ($size bytes > $max_bytes)"
  convert "$file" null: || fail "PNG decode failed: $file"
  read -r mean std minv maxv corner < <(
    identify -format "%[fx:mean] %[fx:standard_deviation] %[fx:minima] %[fx:maxima] %[pixel:p{0,0}]\n" "$file"
  )
  awk -v s="$std" -v lo="$minv" -v hi="$maxv" 'BEGIN { if (s < 0.08 || (hi - lo) < 0.5) exit 1 }' \
    || fail "low contrast or blank card: $file (std=$std min=$minv max=$maxv)"
  case "$corner" in
    "srgb(9,13,18)" | "srgba(9,13,18,1)" | "srgb(244,245,247)" | "srgba(244,245,247,1)") ;;
    *) fail "unexpected corner background for $file: $corner" ;;
  esac
  printf "  social %-58s %s %6s KB  std=%.2f\n" "$file" "$dims" "$((size / 1024))" "$std"
}

social_pngs=(social/*.png social/announcements/*.png)
if [[ ${#social_pngs[@]} -ne 21 ]]; then
  fail "expected 21 social cards, found ${#social_pngs[@]}"
fi

for slug in ftooling fcode fsecurity fmath vertical-template freverse; do
  for locale in en tr; do
    check_social_png "social/${slug}-og-${locale}.png" 1200x630 300000
  done
  check_social_png "social/${slug}-github-social.png" 1280x640 500000
done

check_social_png "social/announcements/fcode-announce-16x9-en.png" 1200x675 300000
check_social_png "social/announcements/fsecurity-announce-square-tr.png" 1080x1080 300000
check_social_png "social/announcements/fmath-announce-square-en-light.png" 1080x1080 300000

echo "BRAND_ASSETS_OK"
