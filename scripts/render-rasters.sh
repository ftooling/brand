#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran
#
# Re-render product PNG and ICO exports from the canonical on-dark SVGs.
# Requires ImageMagick (convert, identify).
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root/marks"

tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

render_png() {
  local svg="$1" size="$2" out="$3" inner
  # Match the parent mark's 32px/512 optical inset (7/8 scale) so small
  # raster sizes keep fully transparent corners after antialiasing.
  inner=$(( size * 7 / 8 ))
  convert -background none -density 384 "$svg" \
    -resize "${inner}x${inner}" \
    -gravity center -background none -extent "${size}x${size}" \
    -strip "PNG32:$out"
}

for slug in fcode fmath fsecurity; do
  svg="${slug}-mark-on-dark.svg"

  render_png "$svg" 512 "${slug}-mark-512.png"
  render_png "$svg" 180 "${slug}-apple-touch-icon.png"
  render_png "$svg" 32 "${slug}-favicon-32x32.png"
  render_png "$svg" 16 "${slug}-favicon-16x16.png"

  for size in 16 24 32 48 64 128 256; do
    render_png "$svg" "$size" "$tmp/${slug}-${size}.png"
  done
  convert \
    "$tmp/${slug}-16.png" \
    "$tmp/${slug}-24.png" \
    "$tmp/${slug}-32.png" \
    "$tmp/${slug}-48.png" \
    "$tmp/${slug}-64.png" \
    "$tmp/${slug}-128.png" \
    "$tmp/${slug}-256.png" \
    "${slug}-favicon.ico"

  echo "rendered ${slug} rasters"
done
