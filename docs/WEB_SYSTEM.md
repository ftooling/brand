# ftooling Web System Contract

Status: v1.1 (2026-12-24)
Consumers: `ftooling/ftooling.github.io` (`https://ftooling.dev`) and `ftooling/fcode` docs (`https://ftooling.dev/fcode/`).

This contract is the single source of truth for web layout, component geometry, motion, and the interactive product showcase. Tokens live in `tokens/tokens.css` (color, type, spacing, radii, product accent scopes) and `tokens/web-system.css` (web layout and component variables).

## 1. Token import

```css
@import url("https://raw.githubusercontent.com/ftooling/brand/main/tokens/web-system.css");
```

`web-system.css` imports `tokens.css` and exposes `--ft-web-*` variables. Do not hardcode palette hexes in either site. Product accents come from `data-product` scopes: `ftooling`, `fcode`, `fsecurity`, `fmath`, `vertical-template`, `freverse`.

Canonical palette:
- Surfaces: Obsidian Dark `#090D12` (default) and Bone Light `#F4F5F7`.
- Accents: Signal Red `#E5484D` (ftooling, fcode), Signal Amber `#F59E0B` (fsecurity), Proof Cobalt `#3B82F6` (fmath), Steel Slate `#64748B` (vertical-template), Acid Lime `#84CC16` (freverse).
- Type: Archivo variable (display and body), IBM Plex Mono (labels, commands, data), self-hosted woff2 only.

## 2. Page geometry

| Rule | Value |
| :--- | :--- |
| Container | `max-width: calc(1200px + 2 * var(--ft-gutter))`, centered, `padding-inline: clamp(1rem, 3vw, 2rem)` |
| Sticky header | `64px` height, `1px` bottom border, background `--ft-bg`, `z-index: 50` |
| Section padding | `clamp(3.75rem, 7vw, 6.5rem)` block; adjacent sections separated by a `1px` top border |
| Hero grid | `minmax(0, 1.12fr) minmax(0, 0.88fr)`, gap `clamp(2rem, 5vw, 4.5rem)`, padding block `clamp(3.5rem, 7vw, 6.5rem)` top and `clamp(3.25rem, 6vw, 5.5rem)` bottom |
| Short desktop viewports (`min-width: 961px` and `max-height: 860px`) | Hero padding `2rem 2.25rem`, title `clamp(2.5rem, 4.7vw, 4rem)`, lead `1.0625rem / 1.55`, actions and lead margins `1.25rem` |
| Tablet breakpoint | `max-width: 960px` collapses to one column, hides inline nav, shows 44px menu button |
| Mobile breakpoint | `max-width: 560px` stacks actions and uses one-column grids; zero horizontal document overflow at 390px |

## 3. 1px architectural grid

- Grid cell: `72px` (`--ft-web-grid-size`), offset `-1px`, lines `1px` in `var(--ft-grid-line)`.
- Draw lines with `linear-gradient(to right, var(--ft-grid-line) 1px, transparent 1px)` and the vertical twin only.
- Mask with `mask-image: radial-gradient(...)` (`--ft-web-grid-mask`) and `-webkit-mask-image` for breadth. No colored gradient fill, no conic or repeating gradient, no blur.
- Ambient Signal Red depth is a flat `var(--ft-accent-soft)` wash masked radially at low opacity (0.3 to 0.4) inside the hero only. It is depth, not a glow: no blur filter, no box-shadow bloom.
- Grid lines never sit behind body copy without the mask; text contrast stays at 4.5:1 or higher.

## 4. Radii, borders, elevation

| Element | Radius | Border | Elevation |
| :--- | :--- | :--- | :--- |
| Chips, swatches, release tags | `2px` | `1px` | none |
| Buttons, inputs, icon buttons, copy controls | `4px` | `1px` | none |
| Terminal and showcase panel | `6px` | `1px` | none |
| Cards and surfaces | `8px` max | `1px` | none |

- No heavy shadows, no glassmorphism, no `backdrop-filter`, no blur, no glow borders.
- Status stamps are mono uppercase, `4px` radius, `1px` border; shipped/preview/template use an accent dot, blueprint uses a `2px` accent border.
- Focus ring: `outline: 2px solid var(--ft-focus); outline-offset: 2px` for controls and `3px` for links/buttons.

## 5. Buttons and links

| Element | Contract |
| :--- | :--- |
| Primary button | Background `--ft-accent`, border `--ft-accent`, color `--ft-accent-contrast`, padding `0.8rem 1.15rem`, radius `4px`, font `0.95rem / 600`. Hover swaps to `--ft-accent-ink`. In light theme use `--ft-accent-ink` fill with `#FFFFFF` text and `#A8232A` hover. |
| Ghost button | Transparent fill, `1px` border `--ft-border-strong`, color `--ft-text-1`. Hover fills `--ft-bg-alt` and border `--ft-text-1`. |
| Text link | Inline-flex, weight `600` (strong) or `500`, hover `--ft-accent-ink`, trailing 13-16px arrow icon, external links open in a new tab with `rel="noopener noreferrer"` and a screen-reader external label. |
| Nav link | `0.9rem / 500`, color `--ft-text-2`, `1px` transparent bottom border, hover text `--ft-text-1` and bottom border `--ft-accent`. |
| Icon button | `44x44px`, transparent border, radius `4px`; hover border `--ft-border` and background `--ft-bg-alt`. |
| Copy button | Radius `4px`, mono label, icon + text; copied state uses accent ink for 2 seconds and announces via `role="status"`. |

## 6. Interactive product showcase component

The showcase replaces a static hero terminal. It is a real product surface, not a fake animation. Reference implementation: `ftooling.github.io/.vitepress/theme/ProductShowcase.vue`.

### DOM and accessibility contract

```html
<figure class="showcase" data-showcase data-product="fcode|fsecurity|fmath|freverse">
  <div class="showcase-tabs" role="tablist" aria-label="Product showcase">
    <button role="tab" id="showcase-tab-fcode" aria-controls="showcase-panel-fcode"
            aria-selected="true" tabindex="0" data-showcase-tab="fcode">fcode</button>
  </div>
  <div role="tabpanel" id="showcase-panel-fcode" aria-labelledby="showcase-tab-fcode"
       data-showcase-panel="fcode" tabindex="0"> ... </div>
</figure>
```

- Roving tabindex: exactly one tab has `tabindex="0"`; ArrowLeft, ArrowRight, Home, End move focus and select.
- Each tab sets `data-product` on the showcase root so the accent switches through tokens. Panel body uses `--ft-product-ink` for prompts, active step borders, and highlights.
- Terminal panel uses `--ft-code-bg`, `--ft-code-border`, mono `0.8125rem / 1.75`, `min-height` reserved so step changes do not jump layout; body scrolls horizontally inside the panel on narrow screens, never the document.
- Steps: `.showcase-step` items with `data-step-index`; active/latest step has a `2px` left border in `--ft-product` (not a gradient strip). Commands are real copyable strings with leading `$` prompt; outputs are literal verified tool output or documented engine facts.
- Replay control: `.showcase-replay` runs one explicit timer (`--ft-web-showcase-replay-ms` default 900ms) after user activation only. No autoplay on load.
- Copy control: `.showcase-copy` copies the active command or full step command set; state text changes to Copied/Kopyalandı and announces with `aria-live="polite"`.
- Screenshots: real product captures only, `1px` border, `6px` radius, descriptive `alt`, explicit width/height or aspect ratio. Never compose fake UI mockups for the showcase.
- Reduced motion: `@media (prefers-reduced-motion: reduce)` sets all showcase transitions to `none`, replay reveals every step immediately with no timer, and smooth scrolling is disabled.
- Content: only ship tabs with real commands and outputs. Current tabs: `fcode` (CLI/TUI/Desktop + v1.0.6 features), `fsecurity` (`/sec-audit` + `/hack` Scope Guard and ledger), `fmath` (`/math` + `/prove` exact arithmetic and proof ledger), and `freverse` (`/reverse` + `/decompile` static binary inspection, evidence ledger, and static-only fail-closed boundary). Each includes copyable commands. fcode includes real desktop/TUI screenshots.
- Weight budget: Vue component plus CSS under 12KB uncompressed, zero extra runtime dependencies, no canvas/WebGL/3D.

### Visual contract

| Part | Value |
| :--- | :--- |
| Frame | `1px` border `--ft-code-border`, radius `6px`, background `--ft-code-bg`, corner ticks `11px` with `2px` accent edges |
| Tab bar | Hairline-separated row of mono uppercase `0.72rem` labels, bottom border `1px`; active tab uses accent dot + `--ft-product-ink` + `2px` bottom border in `--ft-product` |
| Terminal bar | `0.65rem 0.95rem` padding, background `--ft-bg-alt`, hairline bottom border, title + uppercase meta |
| Terminal body | `1.3rem 1.1rem 1.45rem` padding, mono `0.8125rem / 1.75` |
| Step | Command line with `$`, then output lines indented `1.05rem`; comment lines use `--ft-text-3` |
| Actions | Copy and Replay buttons `32px` height, radius `4px`, border `--ft-code-border`, mono `0.7rem` |

## 7. Navbar and footer alignment (portal and `/fcode/` docs)

Both sites must share these measurements so navigating between `/` and `/fcode/` does not shift chrome:

- Header: sticky, `64px` (`--ft-header-h`), `1px` border-bottom `--ft-border`, container `1200px` + `clamp(1rem, 3vw, 2rem)` gutters.
- Brand lockup: `30px` mark + `1.06rem` Archivo `800` wordmark, `0.6rem` gap. Subpath docs use the same `30px` mark and wordmark scale in the VitePress nav bar; the VitePress bar is forced to `height: 64px`, `border-bottom: 1px solid var(--ft-border)`, matching horizontal padding, and no shadow.
- Primary nav: inline links `0.9rem / 500`, gap `1.45rem`, transparent `1px` bottom border, accent hover. Docs nav may add a docs section menu only if total height and baseline stay identical; "ftooling.dev" link returns to `/`.
- Controls: language switch mono `0.72rem / 600` with active `1px` accent underline; icon buttons `44x44px`. Docs theme toggle and social icon align to the same `44px` targets.
- Mobile: at `max-width: 960px` inline nav and GitHub link hide; a `44px` menu button toggles a hairline-bordered panel under the header; body scroll locks while open; Escape closes.
- Footer: `1px` top border, background `--ft-bg-alt`, padding-top `clamp(3rem, 5vw, 4.25rem)` and bottom `1.5rem`. Top grid `minmax(0, 1.1fr) minmax(0, 1.9fr)`, gap `clamp(2rem, 5vw, 4rem)`, padding-bottom `2.5rem`, hairline divider. Link columns: 3 equal columns with `0.55rem` vertical gap. Bottom legal row: mono `0.7rem`, `0.03em` tracking, `--ft-text-3`, space-between, wraps on mobile. Docs VitePress footer must use the same background, top border, container width, and mono legal row.
- No extra VitePress default card shadows or 12px radii in docs content: docs cards, custom blocks, and code containers override to radius `6px` (code/panels) or `8px` (surfaces) with `1px` borders.

## 8. Motion and reduced motion

- Default duration `160ms`, easing `cubic-bezier(0.2, 0, 0, 1)`.
- Animate only color, background-color, border-color, and opacity. No parallax, no scroll-jacking, no infinite loops.
- Under `prefers-reduced-motion: reduce`: `scroll-behavior: auto`, transitions `none`, showcase replay reveals all steps instantly, wordmark swaps without fade (functionality stays).
- Ambient grid/glow effects never animate.

## 9. Content and truth rules

- Every number, version, command output, and capability comes from a repository file, release metadata, benchmark JSON, or a verified local run. No invented metrics or screenshots.
- Status honesty: `fcode` is shipped with cross-platform installers. `fsecurity`, `fmath`, and `freverse` publish Linux v0.1.0 preview release artifacts with `SHA256SUMS.txt`; other platforms build from source. `vertical-template` publishes a v0.1.0 source release with no binary assets. `freverse` v0.1.0 is static-only and fail-closed: artifacts are parsed as bytes and never executed, debugged, or emulated, and dynamic requests fail closed. Copy must match the shipped assets and platforms and keep release links honest.
- Voice: direct, technical, evidence-first, dry humor. No banned hype phrases, no em dashes (U+2014), no emoji, no purple/violet/indigo gradients.

## 10. Verification checklist for Wave 2 (`fcode/website`)

1. Import `tokens/web-system.css` or copy both token files verbatim; keep `--ft-web-*` names.
2. Force VitePress navbar height `64px`, container width `1200px`, hairline bottom border, accent hover underline, and `30px` mark lockup.
3. Match VitePress footer to section 7 and override default card radii/shadows.
4. Ensure docs code blocks use `--ft-code-bg`, `--ft-code-border`, radius `6px`, and hairline borders, with horizontal scroll inside the block.
5. Keep body/mono type scale from `tokens.css`; self-host fonts under `/fcode/fonts/` with the same `@font-face` weights.
6. If embedding a showcase or product panel, implement the DOM, accessibility, reduced-motion, and geometry contract in section 6 exactly.
7. Run overflow, contrast, reduced-motion, and zero-third-party checks at 1280x720, 1440x900, 1920x1080, and 390x844 in dark and light themes.
