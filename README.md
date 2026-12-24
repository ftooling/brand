<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="marks/f-mark-on-light.svg" />
    <img src="marks/f-mark-on-dark.svg" width="72" alt="ftooling mark" />
  </picture>
</p>

<h1 align="center">ftooling/brand</h1>

<p align="center">Canonical brand system, product marks, RGBA icons, self-hosted fonts, design tokens, and social preview factory for <a href="https://ftooling.dev">ftooling</a> and its verticals.</p>

## Brand family

| Product | Playful wordmark | Accent | Status | Role |
| :--- | :--- | :--- | :--- | :--- |
| `ftooling` | `f*cktooling` | Obsidian & Bone White + Signal Red `#E5484D` | active | Parent organization: raw, high-contrast, local-first engineering foundation |
| `fcode` | `f*ckcode` | Signal Red `#E5484D` | shipped | Native Rust coding agent: surgical diffs, speed, compiler heat |
| `fsecurity` | `f*cksecurity` | Signal Amber `#F59E0B` | preview | Scope-bound security audit vertical: fail-closed Scope Guard, evidence ledger, SARIF |
| `fmath` | `f*ckmath` | Proof Cobalt `#3B82F6` | preview | Formal verification vertical: exact rationals, counterexamples, Lean 4 QED gate |
| `vertical-template` | `vertical-template` | Steel Slate `#64748B` | template | Reusable Rust Vertical Pack v2 template for fcode |
| `freverse` | `f*ckreverse` | Acid Lime `#84CC16` | preview | Static-first reverse engineering vertical: pure-Rust binary inspection, SQLite evidence ledger, locked MCP tools, static-only M0 |

`fcode` is the only cross-platform shipped product, with Linux, macOS, and Windows installers. `fsecurity`, `fmath`, and `freverse` publish Linux v0.1.0 preview release artifacts with `SHA256SUMS.txt`; other platforms build from source. `vertical-template` publishes a v0.1.0 source release with no binary assets. `freverse` v0.1.0 is static-only and fail-closed: artifacts are parsed as bytes and never executed, debugged, or emulated. Never invent platforms or assets.

## Contents

- `marks/`: canonical parent `f` marks (`f-mark*.svg`), the six-slug product mark families (`<slug>-mark*.svg`), 32-bit RGBA PNG exports, and multi-resolution `favicon.ico` sets for `fcode`, `fmath`, and `fsecurity`.
- `fonts/`: self-hosted Archivo variable and IBM Plex Mono woff2 files (latin and latin-ext) with SIL OFL licenses.
- `tokens/tokens.css`: Obsidian Dark (default) and Bone Light tokens, typography scale, spacing, radii, hairline, and product accent scopes for all six marks.
- `tokens/web-system.css`: shared web layout, grid mask, component, showcase, and motion variables for `ftooling.dev` and `ftooling.dev/fcode/` (`--ft-web-*`).
- `docs/WEB_SYSTEM.md`: unified web design contract (1px architectural grid, radii, button/link states, product showcase DOM contract, navbar/footer alignment).
- `tokens/colors.json`: machine-readable palette, product accents, typography, radii, and contrast notes.
- `tokens/brand-copy.json`: wordmark contract, product copy, statuses, mark paths, banned hype phrases, and the `social` card contract.
- `tokens/theme.css`: compatibility entry point that imports `tokens/tokens.css`.
- `social/`: generated Open Graph cards (`1200x630`), GitHub repository social previews (`1280x640`), announcement templates under `social/announcements/` (`1200x675` and `1080x1080`), and `social/manifest.json`.
- `scripts/generate-marks.py`: deterministic SVG generator for the product mark family (`--check` verifies drift).
- `scripts/render-rasters.sh`: renders product PNG and ICO exports from the canonical on-dark SVGs.
- `scripts/generate-social.mjs`: config-driven Playwright generator for every social and URL preview card.
- `scripts/verify-brand.py`: checks square SVGs, token and copy agreement, required assets, social contract and manifest, wordmark pairs, banned phrases, and zero em-dashes.
- `scripts/check-assets.sh`: CI gate that runs the generator check, contract checks, ImageMagick RGBA corner checks, and social card dimension, integrity, size, and contrast checks.

## Use the tokens

```css
@import url("https://raw.githubusercontent.com/ftooling/brand/main/tokens/tokens.css");
```

Or copy `tokens/tokens.css` into a site build. Dark is the default on `:root`; add `data-theme="light"` (or class `light`) for Bone Light. Product accent scopes use `data-product="ftooling" | "fcode" | "fsecurity" | "fmath" | "vertical-template" | "freverse"`. For web layouts import `tokens/web-system.css` and follow `docs/WEB_SYSTEM.md`.

## Social and URL preview factory

One contract drives every card: `tokens/brand-copy.json` (`social` block) plus `tokens/colors.json`, canonical marks, and `fonts/`. Layout, fitting, contrast, and naming live in `scripts/generate-social.mjs`. Adding a future product needs product tokens and `social.products.<slug>` copy only; no layout changes.

Requirements: Node 22+ and Playwright Chromium. Fonts are vendored, so rendering needs no network access.

```bash
pnpm install
pnpm exec playwright install chromium   # once per machine if the browser is missing
pnpm social:all                         # regenerate the committed suite and manifest
pnpm social:check                       # validate contract, committed files, and manifest
```

Single-card CLI:

```bash
node scripts/generate-social.mjs --product fcode --locale tr --variant og
node scripts/generate-social.mjs --product fcode --locale en --theme light --variant announce-16x9 --tag v1.1.0
node scripts/generate-social.mjs --product fmath --locale en --variant announce-square
node scripts/generate-social.mjs --help
```

| Option | Values | Meaning |
| :--- | :--- | :--- |
| `--all` | flag | Default suite: 12 OG cards, 6 GitHub cards, 3 announcement samples, and `social/manifest.json` |
| `--product` | `ftooling`, `fcode`, `fsecurity`, `fmath`, `vertical-template`, `freverse`, or any future slug in tokens | Product contract |
| `--locale` | `en`, `tr` | Copy locale and Turkish diacritics |
| `--theme` | `dark` (default), `light` | Obsidian Dark or Bone Light surface and on-light marks |
| `--variant` | `og`, `github`, `announce-16x9`, `announce-square` | Canvas size and layout |
| `--tag` | text such as `v1.1.0` | Announcement release tag; replaces the status label and names the file `<product>-<tag>-<locale>.png` |
| `--out` | directory | Override output directory (defaults to the variant directory in tokens) |
| `--name` | basename | Override output basename without `.png` |
| `--check` | flag | Fail if the contract, committed cards, or manifest are out of sync |

Committed suite (all under 300 KB, PNG, opaque surface):

| File | Size | Purpose |
| :--- | :--- | :--- |
| `social/<slug>-og-en.png`, `social/<slug>-og-tr.png` | `1200x630` | Open Graph and URL previews for all six slugs in EN and TR |
| `social/<slug>-github-social.png` | `1280x640` | GitHub repository Settings -> Social preview for each slug |
| `social/announcements/fcode-announce-16x9-en.png` | `1200x675` | 16:9 announcement template sample |
| `social/announcements/fsecurity-announce-square-tr.png` | `1080x1080` | Square announcement template sample with `ÖNİZLEME SÜRÜMÜ` stamp |
| `social/announcements/fmath-announce-square-en-light.png` | `1080x1080` | Square announcement template sample in Bone Light with `PREVIEW RELEASE` stamp |
| `social/manifest.json` | JSON | Deterministic index of product, locale, theme, variant, dimensions, bytes, sha256, and alt text |

Preview products (`fsecurity`, `fmath`, `freverse`) and the template (`vertical-template`) are stamped `PREVIEW RELEASE` / `TEMPLATE` in English and `ÖNİZLEME SÜRÜMÜ` / `ŞABLON` in Turkish; the blueprint labels remain reserved for future pre-release blueprints. Alt text for every card is available at `social.products.<slug>.alt[locale]`. Do not commit version-specific release cards that go stale; render them with `--tag` on release day. See [GUIDELINES.md](GUIDELINES.md) and [docs/WEB_SYSTEM.md](docs/WEB_SYSTEM.md).

## Regenerate assets

```bash
python3 scripts/generate-marks.py
bash scripts/render-rasters.sh
pnpm social:all
bash scripts/check-assets.sh
```

## Wordmark

Formal wordmarks are `ftooling`, `fcode`, `fsecurity`, `fmath`, `vertical-template`, and `freverse`. Hovering, focusing, or clicking the wordmark reveals the playful `f*ck` spelling with zero layout shift (no playful variant for `vertical-template`). Header and footer `ftooling` wordmarks link to the active locale home (`/` or `/tr/`) and smooth-scroll to top when already there. The `fcode` wordmark links to `https://ftooling.dev/fcode/`; public product wordmarks (`fsecurity`, `fmath`, `vertical-template`, `freverse`) link to their repositories. Only the pairs listed in `tokens/brand-copy.json` are valid. Binaries, package IDs, URLs, installers, DNS, social cards, and search metadata stay on the formal spelling.

See [GUIDELINES.md](GUIDELINES.md) for geometry, contrast, typography, social preview rules, and anti-slop rules.

## License

AGPL-3.0-or-later. Copyright (C) 2026 Furkan Köykıran.
