<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="marks/f-mark-on-light.svg" />
    <img src="marks/f-mark-on-dark.svg" width="72" alt="ftooling mark" />
  </picture>
</p>

<h1 align="center">ftooling/brand</h1>

<p align="center">Canonical brand system, product marks, RGBA icons, and design tokens for <a href="https://ftooling.dev">ftooling</a> and its verticals.</p>

## Brand family

| Product | Playful wordmark | Accent | Status | Role |
| :--- | :--- | :--- | :--- | :--- |
| `ftooling` | `f*cktooling` | Obsidian & Bone White + Signal Red `#E5484D` | active | Parent organization: raw, high-contrast, local-first engineering foundation |
| `fcode` | `f*ckcode` | Signal Red `#E5484D` | shipped | Native Rust coding agent: surgical diffs, speed, compiler heat |
| `fmath` | `f*ckmath` | Proof Cobalt `#3B82F6` | blueprint | Formal verification tool: Lean 4 proof states, QED clarity, analytical precision |
| `fsecurity` | `f*cksecurity` | Signal Amber `#F59E0B` | blueprint | Security audit tool: focused audit passes, scope guard, precision recon |

`fcode` is the only shipped product. `fmath` and `fsecurity` are public blueprint milestones on the same planned native substrate. Never present them as available binaries.

## Contents

- `marks/`: canonical parent `f` marks (`f-mark*.svg`), the three product mark families (`<slug>-mark*.svg`), 32-bit RGBA PNG exports, and multi-resolution `favicon.ico` sets.
- `tokens/tokens.css`: Obsidian Dark (default) and Bone Light tokens, typography scale, spacing, radii, hairline, and product accent scopes.
- `tokens/colors.json`: machine-readable palette, product accents, typography, radii, and contrast notes.
- `tokens/brand-copy.json`: wordmark contract, product copy, statuses, mark paths, and banned hype phrases.
- `tokens/theme.css`: compatibility entry point that imports `tokens/tokens.css`.
- `scripts/generate-marks.py`: deterministic SVG generator for the product mark family (`--check` verifies drift).
- `scripts/render-rasters.sh`: renders product PNG and ICO exports from the canonical on-dark SVGs.
- `scripts/verify-brand.py`: checks square SVGs, token and copy agreement, required assets, wordmark pairs, and zero em-dashes.
- `scripts/check-assets.sh`: CI gate that runs the generator check, contract checks, and ImageMagick RGBA corner checks.

## Use the tokens

```css
@import url("https://raw.githubusercontent.com/ftooling/brand/main/tokens/tokens.css");
```

Or copy `tokens/tokens.css` into a site build. Dark is the default on `:root`; add `data-theme="light"` (or class `light`) for Bone Light. Product accent scopes use `data-product="ftooling" | "fcode" | "fmath" | "fsecurity"`.

## Regenerate assets

```bash
python3 scripts/generate-marks.py
bash scripts/render-rasters.sh
bash scripts/check-assets.sh
```

## Wordmark

Formal wordmarks are `ftooling`, `fcode`, `fmath`, and `fsecurity`. Hovering, focusing, or clicking the wordmark reveals the playful `f*ck` spelling with zero layout shift. Header and footer `ftooling` wordmarks link to the active locale home (`/` or `/tr/`) and smooth-scroll to top when already there. The `fcode` wordmark links to `https://ftooling.dev/fcode/`; blueprint wordmarks stay in-place toggles with no fabricated links. Only the pairs listed in `tokens/brand-copy.json` are valid. Binaries, package IDs, URLs, installers, and DNS stay on the formal spelling.

See [GUIDELINES.md](GUIDELINES.md) for geometry, contrast, typography, and anti-slop rules.

## License

AGPL-3.0-or-later. Copyright (C) 2026 Furkan Köykıran.
