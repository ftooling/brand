# ftooling Brand & Design System

Parent brand assets, color tokens, and visual guidelines shared across `ftooling` repositories and sites (`https://ftooling.dev`).

## Marks

- **Parent mark (`marks/f-mark*.svg`):** clean solid `f` glyph on transparent or squircle backing (`#0B0E14` / `#F4F5F7`) for `ftooling`, organization profiles, and shared documentation chrome.
- **Product marks:** individual tools derive from the same silhouette with a distinct geometric signature (for example, [`fcode`](https://github.com/ftooling/fcode) pairs the dark silhouette with a Signal Crimson `#FF4D4D` notch).

## Raster & ICO rules

- All exported raster marks and `.ico` layers (`16`, `24`, `32`, `48`, `64`, `128`, `256`) MUST preserve 32-bit RGBA (`TrueColorAlpha srgba`) with transparent outer corners (`alpha = 0`).
- Never place drop shadows or opaque rectangular matte corners behind squircle icons.

## Color & surface tokens

Defined cleanly in `tokens/colors.json` and `tokens/theme.css` across **Obsidian Dark** (`#090d12`) and **Paper Light** (`#f4f7fa`), with cyan `#58c4dc` / `#0f7f96` primary interactive accents and `#FF4D4D` / `#c02f3a` signal accents.
