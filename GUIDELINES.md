# ftooling Brand & Design System

Shared marks, tokens, typography, voice, and the web system contract for `ftooling` and every vertical (`fcode`, `fsecurity`, `fmath`, `vertical-template`, `freverse`). The portal at `https://ftooling.dev`, the docs at `https://ftooling.dev/fcode/`, and product repositories consume this system. See [docs/WEB_SYSTEM.md](docs/WEB_SYSTEM.md) for the shared web layout and showcase contract.

## Brand family

| Product | Playful wordmark | Primary accent | Meaning and role | Status |
| :--- | :--- | :--- | :--- | :--- |
| `ftooling` | `f*cktooling` | Obsidian & Bone White + Signal Red `#E5484D` | Parent organization: raw, high-contrast, local-first engineering foundation | active |
| `fcode` | `f*ckcode` | Signal Red `#E5484D` | Native Rust coding agent: surgical diffs, speed, compiler heat | shipped |
| `fsecurity` | `f*cksecurity` | Signal Amber `#F59E0B` | Scope-bound security audit vertical: fail-closed Scope Guard, evidence ledger, SARIF. Deliberately avoids Matrix-green cliches | preview |
| `fmath` | `f*ckmath` | Proof Cobalt `#3B82F6` | Formal verification vertical: exact rationals, counterexamples, Lean 4 QED gate | preview |
| `vertical-template` | `vertical-template` | Steel Slate `#64748B` | Reusable Rust Vertical Pack v2 template for fcode | template |
| `freverse` | `f*ckreverse` | Acid Lime `#84CC16` | Static-first reverse engineering vertical: pure-Rust binary inspection, SQLite evidence ledger, locked MCP tools, static-only M0 boundary | preview |

Honesty rule: `fcode` is the only cross-platform shipped product, with Linux, macOS, and Windows installers. `fsecurity` (v0.1.0), `fmath` (v0.1.0), and `freverse` (v0.1.0) publish Linux preview release artifacts with `SHA256SUMS.txt`; other platforms build from source. `vertical-template` (v0.1.0) publishes a source release with no binary assets. `freverse` v0.1.0 is static-only and fail-closed: analyzed artifacts are parsed as bytes and never executed, debugged, or emulated. Copy and interfaces must keep these boundaries explicit and never invent platforms or assets.

## Marks

### Parent mark
- `marks/f-mark-on-dark.svg` and `marks/f-mark-on-light.svg`: canonical parent `f` glyph on an inset squircle plate (`x=32`, `448x448`, `rx=112`). Preserved unchanged for the org profile and shared chrome.
- `marks/f-mark.svg` and `marks/f-mark-light.svg`: transparent parent glyph for dark and light surfaces.

### Product marks
- `fcode-mark*.svg`, `fsecurity-mark*.svg`, `fmath-mark*.svg`, `vertical-template-mark*.svg`, `freverse-mark*.svg`. Raster exports and `favicon.ico` sets are committed for the three product marks (`fcode`, `fmath`, `fsecurity`).
- Geometry: the canonical `fcode` silhouette (`M 230 64 ... Z`) and full-bleed squircle plate (`512x512`, `rx=92.16`) are shared across all product marks. The fcode glyph path and rounded bar (`x=316 y=212 w=96 h=68 rx=12`) are preserved exactly.
- Signature slot: `x 306..418`, `y 204..282` to the right of the crossbar.
  - `fcode`: rounded bar, Signal Red `#E5484D`.
  - `fmath`: slanted proof slash parallelogram, Proof Cobalt `#3B82F6`.
  - `fsecurity`: audit wedge triangle, Signal Amber `#F59E0B` on dark and `#B45309` on light for graphics contrast.
  - `vertical-template`: stacked template bars, Steel Slate `#94A3B8` on dark and `#475569` on light.
  - `freverse`: reverse chevron block, Acid Lime `#A3E635` on dark and `#4D7C0F` on light.
- Variants per product: `-mark.svg` (Bone glyph on transparent for dark surfaces), `-mark-light.svg` (Obsidian glyph on transparent for light surfaces), `-mark-on-dark.svg` (plate `#0B0E14`), `-mark-on-light.svg` (plate `#F4F5F7` with a 4px inner hairline `#CBD3DC`).
- Every mark is square: `viewBox="0 0 512 512"` and `width="512" height="512"`. Never stretch, rotate, recolor, or crop a mark.

### Raster and ICO rules
- All raster exports and `.ico` layers (`16`, `24`, `32`, `48`, `64`, `128`, `256`) must preserve 32-bit RGBA (`srgba`) with transparent outer corners (`alpha = 0`).
- Never place drop shadows, opaque rectangular mattes, or background fills behind squircle corners.
- Rasters are rendered from the on-dark plate SVG so icons stay legible on any browser chrome.

## Surface and color tokens

Canonical tokens live in `tokens/tokens.css` and `tokens/colors.json`. Obsidian Dark is the default on `:root`; Bone Light activates with `data-theme="light"` or class `light`. Bone Light is the name of the light surface theme; Bone White `#F4F5F7` is its base tone and the foreground color of the mark on dark plates.

### Obsidian Dark
| Role | Value | Contrast on `#090D12` |
| :--- | :--- | :--- |
| Background | `#090D12` | base |
| Surface | `#0E141B` | base |
| Raised | `#131B24` | base |
| Plate | `#0B0E14` | base |
| Hairline border | `#1E2935` | structural |
| Strong border | `#2C3A4A` | structural |
| Ink | `#F4F5F7` | 17.9:1 |
| Ink secondary | `#A3B0BE` | 8.8:1 |
| Ink tertiary | `#7C8A99` | 5.5:1 |
| Signal Red base | `#E5484D` | 5.0:1 |
| Signal Red ink | `#FF6B70` | 7.0:1 |

### Bone Light
| Role | Value | Contrast on `#F4F5F7` |
| :--- | :--- | :--- |
| Background | `#F4F5F7` | base |
| Surface | `#FFFFFF` | base |
| Raised | `#ECEEF1` | base |
| Hairline border | `#D5DBE2` | structural |
| Strong border | `#B6C0CB` | structural |
| Ink | `#12151C` | 16.7:1 |
| Ink secondary | `#3F4A56` | 8.3:1 |
| Ink tertiary | `#56616D` | 5.8:1 |

### Product accents
| Product | Name | Base | Ink on dark | Ink on light | Soft on dark |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `ftooling`, `fcode` | Signal Red | `#E5484D` | `#FF6B70` | `#C42B33` | `rgba(229, 72, 77, 0.14)` |
| `fmath` | Proof Cobalt | `#3B82F6` | `#6BA3FF` | `#1D5FD0` | `rgba(59, 130, 246, 0.16)` |
| `fsecurity` | Signal Amber | `#F59E0B` | `#FBB43B` | `#B45309` | `rgba(245, 158, 11, 0.16)` |
| `vertical-template` | Steel Slate | `#64748B` | `#94A3B8` | `#475569` | `rgba(100, 116, 139, 0.18)` |
| `freverse` | Acid Lime | `#84CC16` | `#A3E635` | `#4D7C0F` | `rgba(132, 204, 22, 0.16)` |

Rules:
- Use one surgical accent per section. Neutral surfaces and type carry the layout; accent marks state, links, and one primary action.
- For text on light surfaces always use the light ink variant (`#C42B33`, `#1D5FD0`, `#B45309`), never the raw base for amber.
- White text on `#E5484D` is only 3.9:1. Use near-black `#0B0E14` text on Signal Red fills in dark mode (4.9:1) and white text on `#C42B33` in light mode (5.6:1).

## Typography

- Display and body: **Archivo** variable (`400` to `800`), latin and latin-ext for Turkish diacritics.
- Mono labels, code, commands, and data: **IBM Plex Mono** (`400`, `500`, `600`), latin and latin-ext.
- Both families are self-hosted woff2 in consuming sites; no third-party font CDNs.
- Display scale: `clamp(2.75rem, 6.4vw, 5.5rem)`, weight 800, tracking `-0.04em`, line-height `0.98`.
- Section headings: `clamp(1.75rem, 3.3vw, 2.9rem)`, weight 700, tracking `-0.025em`.
- Body: `1.0625rem`, line-height `1.65`.
- Mono meta: `0.75rem` to `0.8125rem`, tracking `0.06em`, uppercase only for real labels.

## Hairline grid and geometry

- Container `1200px`, gutter `clamp(1rem, 3vw, 2rem)`, sticky header `64px`.
- Structure comes from `1px` hairlines (`--ft-border` on dark, `--ft-border` on light), aligned columns, and whitespace. Do not wrap every block in a card.
- Radii: `2px` chips, `4px` controls, `8px` surfaces, pill only for status or small toggles. Squircle plates belong to marks only.
- No heavy shadows, no glow, no blur glass.

## Wordmark contract

- Formal names: `ftooling`, `fcode`, `fsecurity`, `fmath`, `vertical-template`, `freverse`. Playful reveal: `f*cktooling`, `f*ckcode`, `f*cksecurity`, `f*ckmath`, `f*ckreverse`. `vertical-template` has no playful variant.
- Stack both faces in one fixed-width grid cell. Hover, focus-visible, and click swap opacity only; layout shift must stay `0px`.
- Respect `prefers-reduced-motion` by removing the transition while keeping both faces readable and the toggle functional.
- Only the pairs listed in `tokens/brand-copy.json` are valid. The playful prefix is always `f*ck` followed by the formal tail, never a doubled `c` after the asterisk.
- Binaries, package IDs, URLs, installers, DNS records, and search metadata always use the formal spelling.
- Header and footer `ftooling` wordmarks link to the active locale home (`/` or `/tr/`) and smooth-scroll to top when already there. The `fcode` wordmark links to `https://ftooling.dev/fcode/`. Public product wordmarks (`fsecurity`, `fmath`, `vertical-template`, `freverse`) link to their GitHub repositories. A blueprint wordmark, if one is ever added back, stays an honest in-place toggle without fabricated repository links.

## Social and URL preview cards

`social/` is generated by `scripts/generate-social.mjs` from `tokens/brand-copy.json` (`social` block), `tokens/colors.json`, canonical marks, and the self-hosted fonts in `fonts/`. Do not hand-edit PNGs; change tokens or layout code and regenerate.

### Formats and safe zones
- Open Graph and URL previews: `1200x630` PNG (`social/<slug>-og-<locale>.png`), target under 300 KB, hard ceiling 300 KB in `check-assets.sh`. Covers X `summary_large_image`, LinkedIn, Slack, Discord, Telegram, WhatsApp, and iMessage.
- GitHub repository social preview: `1280x640` PNG (`social/<slug>-github-social.png`), hard ceiling 500 KB (GitHub allows up to 1 MB). Upload manually in each repository's Settings, Social preview section.
- Announcement and release cards: `1200x675` (`announce-16x9`) and `1080x1080` (`announce-square`) under `social/announcements/`, rendered on demand with `--tag <version>`.
- Safe zone: content stays inside 68 px side margins on 1200 px cards, 80 px sides and 56 px top/bottom on 1280x640 GitHub cards, and 80 px sides on 1080 px squares. Keep all load-bearing text out of the outer 5 percent and corners. At 320 px thumbnail width, the mark, wordmark, two-line headline, status stamp or tag box, and domain must remain readable; the kicker, subline, and footer facts are supporting metadata at that scale.
- PNG only, opaque RGB surface (no transparency, no WebP or AVIF for unfurl bots), flat Obsidian Dark `#090D12` or Bone Light `#F4F5F7`, 1px hairline grid only.

### Structure
- Top row: canonical square mark, formal product wordmark, parent `ftooling` tag on product cards, and a status stamp: `PARENT ORG` / `SHIPPED` / `PREVIEW RELEASE` / `TEMPLATE` / `BLUEPRINT` (TR: `ÇATI KURULUŞ` / `YAYINDA` / `ÖNİZLEME SÜRÜMÜ` / `ŞABLON` / `TASLAK`). Blueprint stays defined as a reserved stamp with a 2px accent border for any future pre-release blueprint product.
- Body: accent kicker in IBM Plex Mono, two-line Archivo 800 headline with the second line in the product accent ink, and a single-sentence subline. Headline size auto-fits the content width without wrapping.
- Footer: hairline divider with 2 or 3 mono facts and the formal domain (`ftooling.dev`, `ftooling.dev/fcode`).
- Announcement variants replace the status chip with a tag box: `STATUS` + status label by default, or `RELEASE` + `--tag` value (for example `v1.0.6`).

### Copy, theme, and honesty rules
- All copy lives in `social.products.<slug>` in `tokens/brand-copy.json` (eyebrow, `headline` pair, `sub`, `facts`, `alt`, `domain`, `repo`) for both `en` and `tr`. Adding a product needs tokens and copy only; no layout edits.
- Formal spelling only in cards and alt text. Never use the playful `f*ck` spelling in social metadata or exported images.
- `fsecurity`, `fmath`, and `freverse` cards carry the `PREVIEW RELEASE` / `ÖNİZLEME SÜRÜMÜ` stamp and name the v0.1.0 Linux release artifacts with `SHA256SUMS.txt`. `vertical-template` carries the `TEMPLATE` / `ŞABLON` stamp and says it is a source release with no binaries. `freverse` states its static-only, fail-closed M0 boundary and points at `github.com/ftooling/freverse`. Never add fake versions, fake assets, or unlisted platforms.
- Turkish glyphs (ı, İ, ş, ğ, ç, ö, ü) must come from the self-hosted Archivo and IBM Plex Mono latin-ext faces. Verify contrast on both themes with the values in `tokens/colors.json`.
- No gradients beyond the 1px hairline grid, no blobs, glow, shadows, glass, emoji, stock art, fake metrics, or hype phrases from the ban list.
- Do not commit version-specific release cards that go stale; `--tag` renders are release-day artifacts for the announcement folder or release posts. Update / bump the filename when card copy changes so scrapers re-fetch.
- Consume `social.products.<slug>.alt[locale]` for `og:image:alt` and `twitter:image:alt`. Sites publish `/og-image.png` (EN alias), `/og-image-en.png`, and `/og-image-tr.png` with absolute HTTPS URLs, `og:image:type=image/png`, `og:image:width=1200`, `og:image:height=630`, `og:image:secure_url`, `og:locale`, and `og:locale:alternate`.

### Generator CLI

```bash
pnpm install                                        # Playwright 1.66.0, fonts are vendored
pnpm exec playwright install chromium               # once per machine if missing
pnpm social:all                                     # regenerate the committed suite and manifest
pnpm social:check                                   # validate contract, files, and manifest

node scripts/generate-social.mjs --product fcode --locale tr --variant og
node scripts/generate-social.mjs --product fcode --locale en --theme light --variant announce-16x9 --tag v1.1.0
node scripts/generate-social.mjs --product fmath --locale en --variant announce-square
node scripts/generate-social.mjs --product freverse --locale en --variant github
```

| Option | Values | Meaning |
| :--- | :--- | :--- |
| `--all` | flag | Default suite: 12 OG cards, 6 GitHub cards, 3 announcement samples, `social/manifest.json` |
| `--product` | `ftooling`, `fcode`, `fsecurity`, `fmath`, `vertical-template`, `freverse`, or any future slug in tokens | Product contract |
| `--locale` | `en`, `tr` | Copy locale and Turkish diacritics |
| `--theme` | `dark` (default), `light` | Obsidian Dark or Bone Light surface and on-light marks |
| `--variant` | `og`, `github`, `announce-16x9`, `announce-square` | Canvas size and layout |
| `--tag` | text such as `v1.1.0` | Announcement release tag; replaces the status label and names the file `<product>-<tag>-<locale>.png` |
| `--out` | directory | Override output directory (defaults to the variant directory in tokens) |
| `--name` | basename | Override output basename without `.png` |
| `--check` | flag | Fail if the contract, committed cards, or manifest are out of sync |

## Anti-AI-slop ban list

Forbidden on ftooling surfaces:
- Purple, pink, or cyan SaaS gradients, gradient text, glowing mesh blobs.
- Glassmorphism, neon glow borders, floating 3D robot art, stock illustrations.
- Emoji bullet lists or emoji icons. Use open vector icons (Lucide, ISC) or canonical brand marks.
- Hype phrases from `tokens/brand-copy.json` (`revolutionary`, `supercharge`, `unleash`, `unlock`, `empower`, `leverage`, `next-gen`, `ai magic`, `game-changer`, `world-class`, `seamless`, `cutting-edge`).
- Three identical feature cards in a row, colored side-border strips, nested cards, centered template heroes with all-caps eyebrows on every section.
- Fabricated benchmarks, stars, customer logos, release assets, or platform support that a repository does not ship.

## Web system contract

- `docs/WEB_SYSTEM.md` defines the shared 1200px container, 64px sticky header, 1px architectural grid (72px cells, radial mask only), 2/4/6/8px radii, button/link states, navbar/footer alignment, motion rules, and the interactive product showcase DOM contract.
- `tokens/web-system.css` exports the `--ft-web-*` layout, radius, grid mask, showcase, and motion variables and imports `tokens.css`. Both `ftooling.dev` and `ftooling.dev/fcode/` must consume it so navigation between the portal and docs keeps identical chrome geometry.
- Em-dash characters (U+2014) in code, copy, commits, or metadata.

## Verification

Run locally before committing:

```bash
python3 scripts/generate-marks.py --check
python3 scripts/verify-brand.py
bash scripts/check-assets.sh
```

CI runs `scripts/check-assets.sh` on every push and pull request. It fails on SVG drift, square aspect violations, non-RGBA or opaque-corner rasters, token or copy contract mismatches, missing product assets, invalid wordmark pairs, and em-dashes. For `social/`, it also enforces exact dimensions (`1200x630`, `1280x640`, `1200x675`, `1080x1080`), PNG decode, file size ceilings (300 KB OG and announcement, 500 KB GitHub), standard-deviation and luminance range (non-blank, high contrast), Obsidian or Bone corner background, manifest hashes, expected file set, and zero banned phrases or playful spellings in the social contract.
