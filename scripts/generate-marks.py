#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran

"""Deterministic SVG generator for the ftooling product mark family.

The fcode geometry (f silhouette, signature slot, full-bleed squircle plate)
is preserved from the canonical fcode marks. fmath and fsecurity reuse the
same silhouette, plate geometry, and signature slot with their own geometric
signature and accent color.

Usage:
  python3 scripts/generate-marks.py           # write SVGs
  python3 scripts/generate-marks.py --check   # fail if checked-in SVGs drift
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKS = ROOT / "marks"

# Canonical fcode f silhouette. Do not edit without updating fcode brand assets.
F_PATH = (
    "M 230 64 L 380 64 L 350 136 L 244 136 C 233 136 226 143 226 154 "
    "L 226 212 L 306 212 L 284 280 L 226 280 L 226 448 L 146 448 "
    "L 146 280 L 92 280 L 92 212 L 146 212 L 146 146 C 146 99 181 64 230 64 Z"
)
PLATE_RADIUS = "92.16"
PLATE_DARK = "#0B0E14"
PLATE_LIGHT = "#F4F5F7"
PLATE_LIGHT_HAIRLINE = "#CBD3DC"
F_DARK = "#F4F5F7"
F_LIGHT = "#12151C"

PRODUCTS = {
    "fcode": {
        "title": "fcode product mark",
        "signature": '<rect x="316" y="212" width="96" height="68" rx="12" fill="{accent}"/>',
        "accent_dark": "#E5484D",
        "accent_light": "#E5484D",
    },
    "fmath": {
        "title": "fmath product mark",
        "signature": '<path d="M 326 212 L 412 212 L 392 280 L 306 280 Z" fill="{accent}"/>',
        "accent_dark": "#3B82F6",
        "accent_light": "#3B82F6",
    },
    "fsecurity": {
        "title": "fsecurity product mark",
        "signature": '<path d="M 364 204 L 418 282 L 310 282 Z" fill="{accent}"/>',
        "accent_dark": "#F59E0B",
        "accent_light": "#B45309",
    },
    "vertical-template": {
        "title": "vertical-template pack mark",
        "signature": (
            '<rect x="312" y="208" width="100" height="24" rx="4" fill="{accent}"/>'
            '<rect x="312" y="242" width="68" height="24" rx="4" fill="{accent}"/>'
        ),
        "accent_dark": "#94A3B8",
        "accent_light": "#475569",
    },
    "freverse": {
        "title": "freverse product mark",
        "signature": '<path d="M 318 212 L 370 212 L 418 244 L 370 276 L 318 276 L 366 244 Z" fill="{accent}"/>',
        "accent_dark": "#A3E635",
        "accent_light": "#4D7C0F",
    },
}


def transparent_mark(slug: str, title: str, f_fill: str, signature: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-labelledby="{slug}-mark-title">\n'
        f'  <title id="{slug}-mark-title">{title}</title>\n'
        f'  <g id="{slug}-mark" shape-rendering="geometricPrecision">\n'
        f'    <path d="{F_PATH}" fill="{f_fill}"/>\n'
        f"    {signature}\n"
        "  </g>\n"
        "</svg>\n"
    )


def on_dark_mark(slug: str, title: str, signature: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-labelledby="{slug}-mark-title">\n'
        f'  <title id="{slug}-mark-title">{title}</title>\n'
        f'  <rect width="512" height="512" rx="{PLATE_RADIUS}" fill="{PLATE_DARK}"/>\n'
        f'  <g id="{slug}-mark" shape-rendering="geometricPrecision">\n'
        f'    <path d="{F_PATH}" fill="{F_DARK}"/>\n'
        f"    {signature}\n"
        "  </g>\n"
        "</svg>\n"
    )


def on_light_mark(slug: str, title: str, signature: str) -> str:
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512" '
        f'role="img" aria-labelledby="{slug}-mark-title">\n'
        f'  <title id="{slug}-mark-title">{title}</title>\n'
        f'  <rect width="512" height="512" rx="{PLATE_RADIUS}" fill="{PLATE_LIGHT}"/>\n'
        '  <rect x="2" y="2" width="508" height="508" rx="90.16" fill="none" '
        f'stroke="{PLATE_LIGHT_HAIRLINE}" stroke-width="4"/>\n'
        f'  <g id="{slug}-mark" shape-rendering="geometricPrecision">\n'
        f'    <path d="{F_PATH}" fill="{F_LIGHT}"/>\n'
        f"    {signature}\n"
        "  </g>\n"
        "</svg>\n"
    )


def build() -> dict[Path, str]:
    files: dict[Path, str] = {}
    for slug, product in PRODUCTS.items():
        title = product["title"]
        sig_dark = product["signature"].format(accent=product["accent_dark"])
        sig_light = product["signature"].format(accent=product["accent_light"])
        files[MARKS / f"{slug}-mark.svg"] = transparent_mark(slug, title, F_DARK, sig_dark)
        files[MARKS / f"{slug}-mark-light.svg"] = transparent_mark(
            slug, title, F_LIGHT, sig_light
        )
        files[MARKS / f"{slug}-mark-on-dark.svg"] = on_dark_mark(slug, title, sig_dark)
        files[MARKS / f"{slug}-mark-on-light.svg"] = on_light_mark(slug, title, sig_light)
    return files


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify checked-in SVGs match generator output without writing",
    )
    args = parser.parse_args()

    files = build()
    if args.check:
        drifted = []
        for path, expected in files.items():
            actual = path.read_text(encoding="utf-8") if path.exists() else None
            if actual != expected:
                drifted.append(path.relative_to(ROOT))
        if drifted:
            for item in drifted:
                print(f"MARK_DRIFT: {item}", file=sys.stderr)
            return 1
        print(f"MARK_SVGS_OK ({len(files)} files)")
        return 0

    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
