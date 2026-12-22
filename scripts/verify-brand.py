#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Furkan Köykıran

"""Contract checks for the ftooling brand repo.

Verifies:
- no em-dash (U+2014) in any text file
- square SVG marks (512 x 512 viewBox and dimensions)
- colors.json, brand-copy.json, and tokens.css agree on palette and accents
- every product has its four SVG variants plus RGBA raster exports
- wordmark pairs and shipped/blueprint statuses match the brand contract
"""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "test-results", "playwright-report"}

EXPECTED_PRODUCTS = {
    "ftooling": ("ftooling", "f*cktooling", "Signal Red", "#e5484d", "active"),
    "fcode": ("fcode", "f*ckcode", "Signal Red", "#e5484d", "shipped"),
    "fmath": ("fmath", "f*ckmath", "Proof Cobalt", "#3b82f6", "blueprint"),
    "fsecurity": ("fsecurity", "f*cksecurity", "Signal Amber", "#f59e0b", "blueprint"),
}

BANNED_TR_PHRASES = (
    "atölye",
    "başsız",
    "çapalı",
    "derleyici harı",
    "yüksek gerilim denetim",
    "sevk edilir",
    "yığının tamamı",
    "hover’da yaramaz",
    "hover'da yaramaz",
    "kabuk",
    "tasarım belirteçleri",
    "alt bilgi gezinmesi",
    "kanıt eğik çizgisi",
    "denetim kaması",
)

CSS_VAR_MAP = {
    "bg": "--ft-bg",
    "bg_alt": "--ft-bg-alt",
    "bg_soft": "--ft-bg-soft",
    "border": "--ft-border",
    "border_strong": "--ft-border-strong",
    "text_primary": "--ft-text-1",
    "text_secondary": "--ft-text-2",
    "text_tertiary": "--ft-text-3",
    "accent": "--ft-accent",
    "accent_ink": "--ft-accent-ink",
    "accent_contrast": "--ft-accent-contrast",
    "plate": "--ft-plate",
    "mark_foreground": "--ft-mark-fg",
    "grid_line": "--ft-grid-line",
    "selection": "--ft-selection",
}

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def check_em_dashes() -> None:
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for number, line in enumerate(text.splitlines(), start=1):
            if "\u2014" in line:
                fail(f"EM_DASH: {path.relative_to(ROOT)}:{number}")


def css_block(css: str, start_marker: str, end_marker: str) -> str:
    start = css.index(start_marker)
    end = css.index(end_marker, start)
    return css[start:end]


def check_tokens(colors: dict, copy: dict) -> None:
    css = (ROOT / "tokens" / "tokens.css").read_text(encoding="utf-8")
    dark_block = css_block(css, ":root,", ".light,")
    light_block = css_block(css, ".light,", "/* Product accent scopes")

    for mode, block in (("dark", dark_block), ("light", light_block)):
        for key, var in CSS_VAR_MAP.items():
            value = colors["palette"][mode][key]
            match = re.search(rf"{re.escape(var)}:\s*([^;]+);", block)
            if not match:
                fail(f"TOKEN_MISSING: {mode} {var}")
            elif match.group(1).strip().lower() != value.lower():
                fail(
                    f"TOKEN_DRIFT: {mode} {var} css={match.group(1).strip()} "
                    f"json={value}"
                )

    for font_key in ("Archivo", "IBM Plex Mono"):
        if font_key not in css:
            fail(f"FONT_MISSING: {font_key} not referenced in tokens.css")

    for field in ("schema_version", "brand", "palette", "products", "typography"):
        if field not in colors:
            fail(f"COLORS_FIELD_MISSING: {field}")

    org = copy["organization"]
    if org["name"] != "ftooling" or org["playful"] != "f*cktooling":
        fail("ORG_WORDMARK_INVALID")

    wordmark = copy["wordmark"]
    for typo in ("f*ccode", "f*ccotooling", "f*ccmath", "f*ccsecurity"):
        if typo not in wordmark["forbidden"]:
            fail(f"WORDMARK_FORBIDDEN_MISSING: {typo}")

    products = {item["slug"]: item for item in copy["products"]}
    if set(products) != set(EXPECTED_PRODUCTS):
        fail(f"PRODUCT_SET_MISMATCH: {sorted(products)}")
        return

    for slug, (formal, playful, accent_name, accent_hex, status) in EXPECTED_PRODUCTS.items():
        item = products[slug]
        if item["formal"] != formal or item["playful"] != playful:
            fail(f"WORDMARK_PAIR_INVALID: {slug}")
        if item["accent"] != accent_name or item["accent_hex"].lower() != accent_hex:
            fail(f"ACCENT_INVALID: {slug}")
        if item["status"] != status:
            fail(f"STATUS_INVALID: {slug} expected={status}")
        token = colors["products"][slug]
        if token["accent"].lower() != accent_hex or token["accent_name"] != accent_name:
            fail(f"PRODUCT_TOKEN_DRIFT: {slug}")
        for lang in ("en", "tr"):
            if not item["meaning"].get(lang):
                fail(f"MEANING_MISSING: {slug} {lang}")
        for key in ("mark_on_dark", "mark_on_light", "favicon"):
            if not (ROOT / item[key]).is_file():
                fail(f"ASSET_MISSING: {item[key]}")

    for key in ("banned_phrases", "attributes"):
        if not copy["voice"].get(key):
            fail(f"VOICE_MISSING: {key}")

    copy_text = json.dumps(copy, ensure_ascii=False).lower()
    for phrase in BANNED_TR_PHRASES:
        if phrase in copy_text:
            fail(f"BANNED_TR_PHRASE: brand-copy.json ({phrase})")


def check_svg(path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    if "\u2014" in raw:
        fail(f"EM_DASH: {path.relative_to(ROOT)}")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        fail(f"SVG_PARSE_FAIL: {path.relative_to(ROOT)}: {exc}")
        return
    if root.attrib.get("viewBox") != "0 0 512 512":
        fail(f"SVG_VIEWBOX_INVALID: {path.relative_to(ROOT)}")
    if root.attrib.get("width") != "512" or root.attrib.get("height") != "512":
        fail(f"SVG_NOT_SQUARE: {path.relative_to(ROOT)}")
    if root.attrib.get("role") != "img":
        fail(f"SVG_ROLE_MISSING: {path.relative_to(ROOT)}")


def check_marks() -> None:
    svgs = sorted((ROOT / "marks").glob("*.svg"))
    if not svgs:
        fail("NO_SVG_MARKS")
    for svg in svgs:
        check_svg(svg)

    required_suffixes = [
        "mark.svg",
        "mark-light.svg",
        "mark-on-dark.svg",
        "mark-on-light.svg",
        "mark-512.png",
        "apple-touch-icon.png",
        "favicon-32x32.png",
        "favicon-16x16.png",
        "favicon.ico",
    ]
    for slug in ("fcode", "fmath", "fsecurity"):
        for suffix in required_suffixes:
            asset = ROOT / "marks" / f"{slug}-{suffix}"
            if not asset.is_file():
                fail(f"PRODUCT_ASSET_MISSING: {asset.relative_to(ROOT)}")
    for suffix in (
        "f-mark.svg",
        "f-mark-light.svg",
        "f-mark-on-dark.svg",
        "f-mark-on-light.svg",
        "f-mark-512.png",
        "apple-touch-icon.png",
        "favicon-32x32.png",
        "favicon-16x16.png",
        "favicon.ico",
    ):
        if not (ROOT / "marks" / suffix).is_file():
            fail(f"PARENT_ASSET_MISSING: marks/{suffix}")


def check_forbidden_typos() -> None:
    needles = ("f*ccode", "f*ccotooling", "f*ccmath", "f*ccsecurity")
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.name in {"verify-brand.py", "brand-copy.json", "GUIDELINES.md"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for needle in needles:
            if needle in text:
                fail(f"WORDMARK_TYPO: {needle} in {path.relative_to(ROOT)}")


def main() -> int:
    colors = json.loads((ROOT / "tokens" / "colors.json").read_text(encoding="utf-8"))
    copy = json.loads((ROOT / "tokens" / "brand-copy.json").read_text(encoding="utf-8"))

    check_em_dashes()
    check_tokens(colors, copy)
    check_marks()
    check_forbidden_typos()

    if errors:
        for item in errors:
            print(item, file=sys.stderr)
        return 1
    print("BRAND_CONTRACTS_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
