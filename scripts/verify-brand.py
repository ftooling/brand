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
- the social contract, self-hosted fonts, manifest, and committed cards exist
"""

from __future__ import annotations

import hashlib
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
    "fmath": ("fmath", "f*ckmath", "Proof Cobalt", "#3b82f6", "preview"),
    "fsecurity": ("fsecurity", "f*cksecurity", "Signal Amber", "#f59e0b", "preview"),
    "vertical-template": ("vertical-template", "vertical-template", "Steel Slate", "#64748b", "template"),
    "freverse": ("freverse", "f*ckreverse", "Acid Lime", "#84cc16", "blueprint"),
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
        mark_keys = ["mark_on_dark", "mark_on_light"]
        if slug in {"fcode", "fmath", "fsecurity"}:
            mark_keys.append("favicon")
        for key in mark_keys:
            if not (ROOT / item[key]).is_file():
                fail(f"ASSET_MISSING: {item[key]}")

    for key in ("banned_phrases", "attributes"):
        if not copy["voice"].get(key):
            fail(f"VOICE_MISSING: {key}")

    copy_text = json.dumps(copy, ensure_ascii=False).lower()
    for phrase in BANNED_TR_PHRASES:
        if phrase in copy_text:
            fail(f"BANNED_TR_PHRASE: brand-copy.json ({phrase})")


REQUIRED_FONTS = (
    "archivo-latin-wght-normal.woff2",
    "archivo-latin-ext-wght-normal.woff2",
    "ibm-plex-mono-latin-500-normal.woff2",
    "ibm-plex-mono-latin-ext-500-normal.woff2",
    "ibm-plex-mono-latin-600-normal.woff2",
    "ibm-plex-mono-latin-ext-600-normal.woff2",
    "LICENSE-Archivo.txt",
    "LICENSE-IBMPlexMono.txt",
)

EXPECTED_VARIANTS = {
    "og": (1200, 630),
    "github": (1280, 640),
    "announce-16x9": (1200, 675),
    "announce-square": (1080, 1080),
}

ANNOUNCEMENT_SAMPLES = (
    "social/announcements/fcode-announce-16x9-en.png",
    "social/announcements/fsecurity-announce-square-tr.png",
    "social/announcements/fmath-announce-square-en-light.png",
)


def expected_social_files(copy: dict) -> list[str]:
    slugs = [item["slug"] for item in copy["products"]]
    files: list[str] = []
    for slug in slugs:
        for lang in ("en", "tr"):
            files.append(f"social/{slug}-og-{lang}.png")
        files.append(f"social/{slug}-github-social.png")
    files.extend(ANNOUNCEMENT_SAMPLES)
    return files


def check_social(copy: dict) -> None:
    social = copy.get("social")
    if not isinstance(social, dict):
        fail("SOCIAL_CONTRACT_MISSING")
        return
    if social.get("schema_version") != 1:
        fail("SOCIAL_SCHEMA_VERSION_INVALID")

    for font in REQUIRED_FONTS:
        if not (ROOT / "fonts" / font).is_file():
            fail(f"SOCIAL_FONT_MISSING: fonts/{font}")

    labels = social.get("labels", {})
    status_labels = labels.get("status", {})
    expected_status_labels = {
        "active": {"en": "PARENT ORG", "tr": "ÇATI KURULUŞ"},
        "shipped": {"en": "SHIPPED", "tr": "YAYINDA"},
        "preview": {"en": "PREVIEW RELEASE", "tr": "ÖNİZLEME SÜRÜMÜ"},
        "template": {"en": "TEMPLATE", "tr": "ŞABLON"},
        "blueprint": {"en": "BLUEPRINT", "tr": "TASLAK"},
    }
    for status, expected in expected_status_labels.items():
        for lang, value in expected.items():
            if status_labels.get(status, {}).get(lang) != value:
                fail(f"SOCIAL_STATUS_LABEL_INVALID: {status} {lang}")
    announce_labels = labels.get("announce", {})
    for key in ("status", "release"):
        for lang in ("en", "tr"):
            if not announce_labels.get(key, {}).get(lang):
                fail(f"SOCIAL_ANNOUNCE_LABEL_MISSING: {key} {lang}")

    variants = social.get("variants", {})
    for variant, (width, height) in EXPECTED_VARIANTS.items():
        spec = variants.get(variant, {})
        if spec.get("width") != width or spec.get("height") != height:
            fail(f"SOCIAL_VARIANT_SIZE_INVALID: {variant}")
        if not spec.get("dir"):
            fail(f"SOCIAL_VARIANT_DIR_MISSING: {variant}")

    limits = social.get("limits", {})
    if limits.get("max_bytes") != 300000 or limits.get("github_max_bytes") != 500000:
        fail("SOCIAL_LIMITS_DRIFT")
    if not limits.get("min_bytes"):
        fail("SOCIAL_LIMITS_MISSING: min_bytes")

    social_products = social.get("products", {})
    slugs = [item["slug"] for item in copy["products"]]
    if set(social_products) != set(slugs):
        fail(f"SOCIAL_PRODUCT_SET_MISMATCH: {sorted(social_products)}")

    for slug in slugs:
        item = social_products.get(slug, {})
        for field in ("domain", "repo"):
            if not isinstance(item.get(field), str) or not item.get(field):
                fail(f"SOCIAL_FIELD_MISSING: {slug} {field}")
        for field in ("eyebrow", "sub", "alt"):
            for lang in ("en", "tr"):
                value = item.get(field, {}).get(lang)
                if not isinstance(value, str) or not value.strip():
                    fail(f"SOCIAL_COPY_MISSING: {slug} {field} {lang}")
        for lang in ("en", "tr"):
            alt = (item.get("alt", {}) or {}).get(lang, "")
            status = {p["slug"]: p["status"] for p in copy["products"]}.get(slug, "")
            if status in {"preview", "template", "blueprint"}:
                stamp = status_labels[status][lang]
                if stamp.lower() not in alt.lower():
                    fail(f"SOCIAL_ALT_STATUS_MISSING: {slug} {lang} ({stamp})")
            headline = item.get("headline", {}).get(lang)
            if not isinstance(headline, list) or len(headline) != 2 or not all(
                isinstance(line, str) and line.strip() for line in headline
            ):
                fail(f"SOCIAL_HEADLINE_INVALID: {slug} {lang}")
            facts = item.get("facts", {}).get(lang)
            if (
                not isinstance(facts, list)
                or len(facts) not in (2, 3)
                or not all(isinstance(fact, str) and fact.strip() for fact in facts)
            ):
                fail(f"SOCIAL_FACTS_INVALID: {slug} {lang}")

    social_text = json.dumps(social, ensure_ascii=False)
    if "\u2014" in social_text:
        fail("EM_DASH: social contract")
    lower_social = social_text.lower()
    for phrase in copy["voice"]["banned_phrases"]:
        if phrase.lower() in lower_social:
            fail(f"BANNED_PHRASE: social ({phrase})")
    for typo in ("f*ck", "f*cc"):
        if typo in lower_social:
            fail(f"SOCIAL_FORMAL_NAME_VIOLATION: {typo}")

    for rel in expected_social_files(copy):
        if not (ROOT / rel).is_file():
            fail(f"SOCIAL_ASSET_MISSING: {rel}")

    manifest_path = ROOT / "social" / "manifest.json"
    if not manifest_path.is_file():
        fail("SOCIAL_MANIFEST_MISSING")
    else:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        entries = manifest.get("entries")
        if manifest.get("schema_version") != 1 or not isinstance(entries, list):
            fail("SOCIAL_MANIFEST_INVALID")
        else:
            listed = {entry.get("file"): entry for entry in entries}
            expected = set(expected_social_files(copy))
            if set(listed) != expected:
                fail("SOCIAL_MANIFEST_FILE_SET_DRIFT")
            for rel, entry in sorted(listed.items()):
                path = ROOT / rel
                if not path.is_file():
                    fail(f"SOCIAL_MANIFEST_MISSING_FILE: {rel}")
                    continue
                variant = entry.get("variant")
                if variant not in EXPECTED_VARIANTS:
                    fail(f"SOCIAL_MANIFEST_VARIANT_INVALID: {rel}")
                    continue
                width, height = EXPECTED_VARIANTS[variant]
                if entry.get("width") != width or entry.get("height") != height:
                    fail(f"SOCIAL_MANIFEST_DIMENSIONS_INVALID: {rel}")
                if entry.get("product") not in slugs:
                    fail(f"SOCIAL_MANIFEST_PRODUCT_INVALID: {rel}")
                if entry.get("locale") not in ("en", "tr") or entry.get("theme") not in ("dark", "light"):
                    fail(f"SOCIAL_MANIFEST_LOCALE_OR_THEME_INVALID: {rel}")
                if not entry.get("alt"):
                    fail(f"SOCIAL_MANIFEST_ALT_MISSING: {rel}")
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
                if entry.get("sha256") != digest:
                    fail(f"SOCIAL_MANIFEST_HASH_DRIFT: {rel}")
                if entry.get("bytes") != path.stat().st_size:
                    fail(f"SOCIAL_MANIFEST_BYTES_DRIFT: {rel}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for needle in ("generate-social.mjs", "--variant", "social/manifest.json"):
        if needle not in readme:
            fail(f"SOCIAL_README_MISSING: {needle}")
    guidelines = (ROOT / "GUIDELINES.md").read_text(encoding="utf-8")
    for needle in ("generate-social.mjs", "1200x630", "1280x640", "BLUEPRINT", "TASLAK"):
        if needle not in guidelines:
            fail(f"SOCIAL_GUIDELINES_MISSING: {needle}")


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
    check_social(copy)
    check_forbidden_typos()

    if errors:
        for item in errors:
            print(item, file=sys.stderr)
        return 1
    print("BRAND_CONTRACTS_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
