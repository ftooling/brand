# ftooling Web System Contract

Status: v1.3 (2026-12-25)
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
| Hero layout | Top-aligned, spacious single-axis hero (`align-items: start`, no towering multi-widget side box). Primary CTAs and single copyable install command bar stay above `y=720px` on `1440x900` and `1280x720` in both EN and TR. |
| Surfaces section | Starts immediately below the hero with compact head spacing (`padding-top: clamp(1.25rem, 2.5vw, 2rem)`, head margin `1.15rem`) so the 4-card preview tops enter the `1440x900` fold. |
| Turkish uppercase hygiene (`lang="tr"`) | Never apply CSS `text-transform: uppercase` to English brand, product, OS, or technical identifiers (`fsecurity`, `Linux`, `macOS`, `Windows`, `Tauri`, `Ratatui`, `Signal Red`, `Vertical Pack`) on Turkish pages; write explicit ASCII casing or scope `lang="en"` so browsers never produce Turkish dotted `İ`. |
| Section numbering | Strictly monotonic (`01`, `02`, `03`, `04`, `05`, `06`, `07`) on both `/` and `/fcode/`. |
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
- Animate only color, background-color, border-color, opacity, and the small 1.015 hover-media scale. No parallax, no scroll-jacking, no infinite loops. User-activated hover or focus previews (section 11) are the single exception: they cycle only while active, have no autoplay, and pause and reset immediately on leave or blur.
- Under `prefers-reduced-motion: reduce`: `scroll-behavior: auto`, transitions `none`, showcase replay reveals all steps instantly, hover surface cards keep stills and never play video, wordmark swaps without fade (functionality stays).
- Ambient grid/glow effects never animate.

## 9. Content and truth rules

- Every number, version, command output, and capability comes from a repository file, release metadata, benchmark JSON, or a verified local run. No invented metrics or screenshots.
- Status honesty: `fcode` is shipped with cross-platform installers. `fsecurity`, `fmath`, and `freverse` publish Linux v0.1.0 preview release artifacts with `SHA256SUMS.txt`; other platforms build from source. `vertical-template` publishes a v0.1.0 source release with no binary assets. `freverse` v0.1.0 is static-only and fail-closed: artifacts are parsed as bytes and never executed, debugged, or emulated, and dynamic requests fail closed. Copy must match the shipped assets and platforms and keep release links honest.
- Voice: direct, technical, evidence-first, dry humor. No banned hype phrases, no em dashes (U+2014), no emoji, no purple/violet/indigo gradients.

## 10. Cross-site locale contract

Shared state on `https://ftooling.dev`:
- `localStorage["ftooling-locale"]` stores `"en"` or `"tr"`. This exact key is shared by the portal, the bilingual blog, and the `/fcode/` docs.
- Every portal and blog page syncs the key from the URL on load: any `/tr` or `/tr/*` path writes `"tr"`; `/`, `/blog`, and `/blog/*` paths write `"en"`. Toggling EN/TR writes the target locale immediately before navigation.
- Explicit URLs are never redirected away: `/tr/` stays Turkish, `/blog/` and `/tr/blog/` stay on their exact URL, and crawlers or bookmarks receive the URL they requested. Only the bare root `/` may honor a stored `"tr"` value and replace to `/tr/`.
- Locale switcher pairs: `/` <-> `/tr/`; `/blog/` <-> `/tr/blog/`; `/blog/<slug>` <-> `/tr/blog/<slug>`; `/fcode/` <-> `/fcode/tr/` (docs owned by the fcode repository).

Link rules:
- Every anchor from ftooling.dev to fcode docs uses the active locale and `target="_self"` (same-tab full navigation, bypassing the VitePress SPA router): EN pages link to `https://ftooling.dev/fcode/...`, TR pages link to `https://ftooling.dev/fcode/tr/...` (for example `/fcode/tr/benchmarks`, `/fcode/tr/standards`, `/fcode/tr/security`).
- GitHub, release notes, and other off-site destinations keep `target="_blank"` with `rel="noopener noreferrer"` and a screen-reader external label.
- Blog posts follow the same rule: EN posts link to `/fcode/`, TR posts link to `/fcode/tr/`, always `target="_self"`.
- Structured data URLs stay canonical on the English docs URL; locale carryover applies to anchors.

## 11. Hover surface cards

Reference implementation: `ftooling.github.io/.vitepress/theme/SurfaceCards.vue` and `SurfaceCard.vue` (`[data-surfaces]`, `[data-surface-card="desktop|terminal|swarm|verticals"]`).

- Geometry: full-width 4-up grid immediately below the hero on desktop, 2-up at `max-width: 1040px`, 1-up at `max-width: 640px`; `8px` radius card, `1px` border, `16 / 10` media box, no shadows, no blur. All 4 card headers and footers stay single-line so preview frames align to the exact same top `y` coordinate and captions never truncate with ellipses.
- Rest state: first real capture frame (WebP, 720x450 or 540x338 crop, <= 60KB each) or the Obsidian Dark + Signal Red TUI still; `data-surface-active="false"`, `data-surface-frame="0"`; calm border.
- Hover or keyboard focus (`@mouseenter`, `@focusin` on the card; the preview control is a real `<button class="surface-media">`): sets `data-surface-active="true"`, activates the accent dot, and either cycles real capture frames every 1700ms with a 260ms opacity crossfade and 1.015 scale, or starts the self-hosted TUI capture video.
- Video contract: `<video muted loop playsinline preload="metadata" aria-hidden="true">` with populated `<source src>` (WebM VP9 first, MP4 H.264 fallback), no audio track. Live QA asserts non-empty `<source src>`, `readyState >= 2`, `currentTime > 0` during hover, and clean pause/reset to 0 on leave or blur.
- Leave: hide the active frame, reset to frame 0, pause/reset video, `data-surface-active="false"`.
- Touch: tapping the preview button activates; no autoplay on load.
- Reduced motion and Save-Data: no frame cycling, no video playback, first still remains; active state still tracks interaction with zero transition.
- Accessibility: preview button has an aria-label ("Preview the Desktop surface" / "{{name}} yüzeyini önizle"), focus-visible draws a 2px inset outline, all frames have descriptive alt text, inactive stacked images are `aria-hidden="true"`, caption text updates to the active frame label, no layout shift (images carry width/height).
- Content: real captures only (`v1.0.6` desktop/swarm/verticals and `v1.0.7-rc.2` Obsidian Dark + Signal Red TUI). No fake UI, no stock art, no pan/zoom of a fictional interface, no UI-mechanics meta copy. Every card links to the locale-correct fcode docs with `target="_self"`.
- Budget: total hover-card media <= 350KB; every image/video must pass `scripts/media-gate.mjs` (non-blank, variance `std >= 0.025`, `colors >= 16`, animation frame delta, Signal Red check on `tui-welcome.png`).

## 12. Ecosystem logo strip

Reference implementation: `ftooling.github.io/.vitepress/theme/EcosystemStrip.vue` and `LogoMark.vue` (`[data-ecosystem]`, `[data-logo]`).

- Honest framing: label "Built on & works with" (TR: "Üzerine kurulu ve birlikte çalıştığı"), micro-label EN "Built on open standards and native Rust. Connects to 330+ model providers." and TR "Açık standartlar ve yerel Rust üzerine kurulu. 330+ model sağlayıcısına bağlanır." Never "Trusted by", "Sponsored by", "Partners", or implied endorsement.
- Groups: Core & standards: Rust, SQLite, Tauri, Ratatui, MCP, ACP, Lean 4, Z3, OpenTelemetry. Infrastructure & code signing: GitHub, GitHub Actions, Cloudflare, SignPath Foundation. Supported providers: OpenAI, Anthropic, Google Gemini / Vertex AI, Ollama (17 inline monochrome SVG marks). Providers note: "Selectable via /connect; no provider is enabled by default." SignPath note: "SignPath Foundation approved fcode for free open source code signing. Test signing is verified; production Authenticode activates once the HSM release certificate is issued."
- Mark rendering: inline monochrome SVG in `currentColor` (`svg.logo-mark`, 16px in strip), no `<img>`, no external requests, no runtime CDN. Official paths from Simple Icons (CC0) for Rust, SQLite, Tauri, Ratatui, MCP, GitHub, Cloudflare, Anthropic, Google Gemini, Ollama; OpenAI mark from Wikimedia Commons; ACP mark from agentclientprotocol.com; SignPath mark from signpath.org; Lean 4 and Z3 marks drawn in-house as geometric symbols. Labels always accompany marks so identification is textual, not mark-only.
- Color: rest `--ft-text-3` with `1px` `--ft-border` chips; hover (fine pointer only) moves chip to `--ft-text-1`, border `--ft-border-strong`, background `--ft-bg-soft`, and the mark to `--ft-accent-ink` with 150ms transitions. Works in Obsidian Dark and Bone Light through tokens only.
- Accessibility: each item is a list entry with visible name text; SVGs are `aria-hidden="true"`; no focusable fake links; zero contrast regressions.
- Tone: restrained single-band section inside the surfaces container, hairline separators, no marquee, no infinite animation.

## 13. Verification checklist for Wave 2 (`fcode/website`)

1. Import `tokens/web-system.css` or copy both token files verbatim; keep `--ft-web-*` names.
2. Force VitePress navbar height `64px`, container width `1200px`, hairline bottom border, accent hover underline, and `30px` mark lockup.
3. Match VitePress footer to section 7 and override default card radii/shadows.
4. Ensure docs code blocks use `--ft-code-bg`, `--ft-code-border`, radius `6px`, and hairline borders, with horizontal scroll inside the block.
5. Keep body/mono type scale from `tokens.css`; self-host fonts under `/fcode/fonts/` with the same `@font-face` weights.
6. If embedding a showcase or product panel, implement the DOM, accessibility, reduced-motion, and geometry contract in section 6 exactly.
7. Run overflow, contrast, reduced-motion, and zero-third-party checks at 1280x720, 1440x900, 1920x1080, and 390x844 in dark and light themes.

## 14. Hero, 4-card hover showcase, 40/60 command explorer, and ecosystem strip (v1.3)

### Hero and install bar
- Both `ftooling.dev` (`/`, `/tr/`) and `ftooling.dev/fcode/` (`/fcode/`, `/fcode/tr/`) use a single top-aligned hero column (`align-items: start`, no right-column God Card). No dead vertical void above the eyebrow.
- Hero contents in order: mono eyebrow (truthful release status), bold Archivo H1, concise 1-2 line lead, primary and ghost CTAs, single copyable install command bar (`.hero-install`) with OS tabs `macOS / Linux` | `Windows` and copy feedback, then stable and prerelease release badges (`v1.0.6` stable, `v1.0.7-rc.2` prerelease when referenced).
- Fold contract: primary CTA bottom is above `y=460px` at `1440x900` and above `y=720px` at `1280x720`; install bar bottom is above `y=720px` on both desktop viewports in EN and TR.

### Dedicated 4-card hover surface showcase
- Located immediately below the hero (Band 1). Desktop is a 4-column equal-width grid, tablet 2x2, mobile 1x4.
- Every card has a fixed single-line header row (`.surface-top`, minimum height `46px`, nowrap short meta labels) so all four preview frames share the same top `y` coordinate (tolerance `<= 2px`).
- Media frame uses `aspect-ratio: 16 / 10`, a crisp resting poster image, and no caption ellipsis (`text-overflow: clip`, wrapping allowed, zero clipped text).
- Hover/focus video markup: `<video muted loop playsinline preload="metadata">` with real non-empty WebM and MP4 `<source src>` elements; metadata loads on demand, hover/focus calls `load()` when needed and plays with zero error, leaving pauses and resets to `0`. Under `prefers-reduced-motion: reduce` and Save-Data the still remains and video stays paused.
- Remove UI-mechanic meta copy such as "The capture plays only after you point at it." No orphan thumbnail grids.
- TUI media visuals are synced across both sites from the shared v1.0.7-rc.2 capture set (`tui-welcome.{png,gif,webp,webm,mp4}`).

### Dedicated balanced 40/60 tabbed command explorer
- Lives in its own section separate from the hero (Band 2), never inside the hero grid.
- Two-column layout: 40% selector/context rail (`showcase-rail`: tablist, active product name/status/role/summary, replay and copy controls, links) and 60% terminal panel (`showcase-panel`: terminal bar, steps, terminal footer, source note).
- Tabs: `fcode`, `fsecurity`, `fmath`, `freverse`; roving tabindex with ArrowLeft, ArrowRight, Home, and End. Single terminal surface, per-step copy, active-command-set copy, expanded Replay control, and truthful status badge (`Stable · v1.0.6`, `Preview · v0.1.0`). No thumbnail grid.

### Monochrome ecosystem strip
- Separate full-width section with 1px architectural hairline framing. Group titles align with numbered-section kicker styling.
- Real monochrome inline SVG marks in `currentColor` inside hairline tiles (no pill clouds, no gradients): Core & standards: Rust, SQLite, Tauri, Ratatui, MCP, ACP, Lean 4, Z3, OpenTelemetry. Infrastructure & code signing: GitHub, GitHub Actions, Cloudflare, SignPath Foundation. Supported providers: OpenAI, Anthropic, Google Gemini / Vertex AI, Ollama.
- TR label: "Altyapı ve uyumlu standartlar". No fake customer or sponsor claims.

### Turkish uppercase hygiene rule
- Never apply locale-sensitive CSS `text-transform: uppercase` to ASCII brand, OS, protocol, or technical identifiers on Turkish pages. Under `html[lang^="tr"]`, force `text-transform: none` on `.mono-label`, `.kicker`, `.terminal-meta`, `.status-stamp`, `.showcase-tab`, `.hero-install-tab`, `.hero-copy-btn`, `.status-pill`, table headers (`th`, `.facts-table thead th`), and related mono control labels; author copy displays proper casing (`macOS / Linux / Windows`, `Tauri v2`, `Ratatui TUI`, `Signal Red`, `fsecurity`, `Vertical Pack v2`) explicitly instead of relying on locale-sensitive uppercasing. Rendered pages must contain zero dotted `İ` in ASCII tokens (`FSECURİTY`, `LİNUX`, `WİNDOWS`, `TAURİ`, `RATATUİ`, `SİGNAL`, `VERTİCAL`).

### Turkish release badge and section numbering hygiene
- Turkish status labels use `Kararlı sürüm` (not `Yayında`) and captions use natural product copy.
- Portal numbered sections run monotonically `01`..`07` (01 Architecture, 02 Products, 03 Operating rules, 04 Evidence, 05 Name and brand, 06 At a glance, 07 FAQ). fcode home sections run monotonically `01`..`07` (01 Surfaces, 02 Architecture, 03 Shipped, 04 Install, 05 Benchmarks, 06 Vertical Packs, 07 Open Standards); About the name is unnumbered.
- Benchmark tables normalize install size and RSS to MiB, mark unmeasured shim package sizes as `N/A` with a matching footnote, and highlight the `fcode` row with a Signal Red left rule.
