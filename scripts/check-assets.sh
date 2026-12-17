#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root"

for svg in marks/*.svg; do
  grep -q 'viewBox="0 0 512 512"' "$svg"
done

while IFS= read -r line; do
  echo "  $line"
  if ! grep -q 'TL=srgba(0,0,0,0) TR=srgba(0,0,0,0) BL=srgba(0,0,0,0) BR=srgba(0,0,0,0)' <<<"$line"; then
    echo "ASSET_FAIL: non-transparent corner in $line" >&2
    exit 1
  fi
done < <(identify -format "%f[%p] %wx%h %[channels] TL=%[pixel:p{0,0}] TR=%[pixel:p{w-1,0}] BL=%[pixel:p{0,h-1}] BR=%[pixel:p{w-1,h-1}]\n" marks/f-mark-512.png marks/favicon-32x32.png marks/favicon-16x16.png marks/apple-touch-icon.png marks/favicon.ico)

echo "BRAND_ASSETS_OK"
