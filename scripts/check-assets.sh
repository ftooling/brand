#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

python3 scripts/generate-marks.py --check
python3 scripts/verify-brand.py

check_raster() {
  local file="$1" line name dims w h channels corners
  while IFS= read -r line; do
    echo "  $line"
    name="${line%% *}"
    dims="$(awk '{print $2}' <<<"$line")"
    w="${dims%x*}"
    h="${dims#*x}"
    if [[ "$w" != "$h" ]]; then
      echo "ASSET_FAIL: non-square raster $name ($dims)" >&2
      exit 1
    fi
    channels="$(awk '{print $3}' <<<"$line")"
    if [[ "$channels" != *srgba* ]]; then
      echo "ASSET_FAIL: raster is not 32-bit RGBA $name ($channels)" >&2
      exit 1
    fi
    corners="$(grep -o 'TL=[^ ]* TR=[^ ]* BL=[^ ]* BR=[^ ]*' <<<"$line" || true)"
    if [[ "$corners" != "TL=srgba(0,0,0,0) TR=srgba(0,0,0,0) BL=srgba(0,0,0,0) BR=srgba(0,0,0,0)" ]]; then
      echo "ASSET_FAIL: non-transparent corner in $line" >&2
      exit 1
    fi
  done < <(identify -format "%f[%p] %wx%h %[channels] TL=%[pixel:p{0,0}] TR=%[pixel:p{w-1,0}] BL=%[pixel:p{0,h-1}] BR=%[pixel:p{w-1,h-1}]\n" "$file")
}

shopt -s nullglob
pngs=(marks/*.png)
icos=(marks/*.ico)
if [[ ${#pngs[@]} -eq 0 || ${#icos[@]} -eq 0 ]]; then
  echo "ASSET_FAIL: no raster assets found" >&2
  exit 1
fi

for file in "${pngs[@]}" "${icos[@]}"; do
  check_raster "$file"
done

echo "BRAND_ASSETS_OK"
