# ftooling Brand & Design System

Shared marks, tokens, typography, and voice for `ftooling` and every vertical (`fcode`, `fmath`, `fsecurity`). The portal at `https://ftooling.dev` and product repositories consume this system.

## Brand family

| Product | Playful wordmark | Primary accent | Meaning and role | Status |
| :--- | :--- | :--- | :--- | :--- |
| `ftooling` | `f*cktooling` | Obsidian & Bone White + Signal Red `#E5484D` | Parent organization: raw, high-contrast, local-first engineering foundation | active |
| `fcode` | `f*ckcode` | Signal Red `#E5484D` | Native Rust coding agent: surgical diffs, speed, compiler heat | shipped |
| `fmath` | `f*ckmath` | Proof Cobalt `#3B82F6` | Formal verification tool: Lean 4 proof states, QED clarity, analytical precision | blueprint |
| `fsecurity` | `f*cksecurity` | Signal Amber `#F59E0B` | Security audit tool: focused audit passes, scope guard, precision recon. Deliberately avoids Matrix-green cliches | blueprint |

Honesty rule: only `fcode` is shipped. `fmath` and `fsecurity` are blueprint milestones without public binaries or repositories. Copy and interfaces must mark them as blueprint or in design.

## Marks

### Parent mark
- `marks/f-mark-on-dark.svg` and `marks/f-mark-on-light.svg`: canonical parent `f` glyph on an inset squircle plate (`x=32`, `448x448`, `rx=112`). Preserved unchanged for the org profile and shared chrome.
- `marks/f-mark.svg` and `marks/f-mark-light.svg`: transparent parent glyph for dark and light surfaces.

### Product marks
- `fcode-mark*.svg`, `fmath-mark*.svg`, `fsecurity-mark*.svg` plus RGBA raster exports and `favicon.ico` sets.
- Geometry: the canonical `fcode` silhouette (`M 230 64 ... Z`) and full-bleed squircle plate (`512x512`, `rx=92.16`) are shared across all three product marks. The fcode glyph path and rounded bar (`x=316 y=212 w=96 h=68 rx=12`) are preserved exactly.
- Signature slot: `x 306..418`, `y 204..282` to the right of the crossbar.
  - `fcode`: rounded bar, Signal Red `#E5484D`.
  - `fmath`: slanted proof slash parallelogram, Proof Cobalt `#3B82F6`.
  - `fsecurity`: audit wedge triangle, Signal Amber `#F59E0B` on dark and `#B45309` on light for graphics contrast.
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

- Formal names: `ftooling`, `fcode`, `fmath`, `fsecurity`. Playful reveal: `f*cktooling`, `f*ckcode`, `f*ckmath`, `f*cksecurity`.
- Stack both faces in one fixed-width grid cell. Hover, focus-visible, and click swap opacity only; layout shift must stay `0px`.
- Respect `prefers-reduced-motion` by removing the transition while keeping both faces readable and the toggle functional.
- Only the pairs listed in `tokens/brand-copy.json` are valid. The playful prefix is always `f*ck` followed by the formal tail, never a doubled `c` after the asterisk.
- Binaries, package IDs, URLs, installers, DNS records, and search metadata always use the formal spelling.
- Header and footer `ftooling` wordmarks link to the active locale home (`/` or `/tr/`) and smooth-scroll to top when already there. The `fcode` wordmark links to `https://ftooling.dev/fcode/`. Blueprint wordmarks are honest in-place toggles without fabricated repository links.

## Anti-AI-slop ban list

Forbidden on ftooling surfaces:
- Purple, pink, or cyan SaaS gradients, gradient text, glowing mesh blobs.
- Glassmorphism, neon glow borders, floating 3D robot art, stock illustrations.
- Emoji bullet lists or emoji icons. Use open vector icons (Lucide, ISC) or canonical brand marks.
- Hype phrases from `tokens/brand-copy.json` (`revolutionary`, `supercharge`, `unleash`, `unlock`, `empower`, `leverage`, `next-gen`, `ai magic`, `game-changer`, `world-class`, `seamless`, `cutting-edge`).
- Three identical feature cards in a row, colored side-border strips, nested cards, centered template heroes with all-caps eyebrows on every section.
- Fabricated benchmarks, stars, customer logos, or shipped claims for blueprint products.
- Em-dash characters (U+2014) in code, copy, commits, or metadata.

## Verification

Run locally before committing:

```bash
python3 scripts/generate-marks.py --check
python3 scripts/verify-brand.py
bash scripts/check-assets.sh
```

CI runs `scripts/check-assets.sh` on every push and pull request. It fails on SVG drift, square aspect violations, non-RGBA or opaque-corner rasters, token or copy contract mismatches, missing product assets, invalid wordmark pairs, and em-dashes.
