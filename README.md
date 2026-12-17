<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="marks/f-mark-on-light.svg" />
    <img src="marks/f-mark-on-dark.svg" width="72" alt="ftooling mark" />
  </picture>
</p>

<h1 align="center">ftooling/brand</h1>

<p align="center">Canonical parent brand marks, RGBA icons, and design tokens for <a href="https://ftooling.dev">ftooling</a>.</p>

## Contents

- `marks/` — canonical plain `f` parent SVG marks (`f-mark.svg`, `f-mark-light.svg`, `f-mark-on-dark.svg`, `f-mark-on-light.svg`), 32-bit RGBA PNG exports, and multi-resolution `favicon.ico`.
- `tokens/` — Obsidian Dark and Paper Light CSS and JSON design tokens (`colors.json`, `theme.css`).
- `GUIDELINES.md` — geometry, contrast, and transparent-corner invariants.
- `scripts/check-assets.sh` — CI gate verifying SVG syntax and transparent RGBA corners (`alpha = 0`).

## License

AGPL-3.0-or-later. Copyright (C) 2026 Furkan Köykıran.
