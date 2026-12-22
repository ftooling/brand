#!/usr/bin/env node
// SPDX-License-Identifier: AGPL-3.0-or-later
// Copyright (C) 2026 Furkan Köykıran

// Deterministic, config-driven social preview factory for ftooling and every
// vertical. Reads tokens/brand-copy.json, tokens/colors.json, canonical marks,
// and self-hosted fonts under fonts/. Renders PNG cards with Playwright Chromium.
//
// Usage:
//   node scripts/generate-social.mjs --all
//   node scripts/generate-social.mjs --product fcode --locale tr --variant og
//   node scripts/generate-social.mjs --product fcode --locale en --variant announce-16x9 --tag v1.1.0
//   node scripts/generate-social.mjs --product fmath --locale en --theme light --variant announce-square
//   node scripts/generate-social.mjs --check

import crypto from 'node:crypto'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..')
const COPY = JSON.parse(readText(path.join(ROOT, 'tokens', 'brand-copy.json')))
const COLORS = JSON.parse(readText(path.join(ROOT, 'tokens', 'colors.json')))
const SOCIAL = COPY.social

const VARIANTS = SOCIAL.variants
const PRODUCTS = COPY.products.map((item) => item.slug)
const LOCALES = ['en', 'tr']
const THEMES = ['dark', 'light']
const VARIANT_CLASS = {
  og: 'v-og',
  github: 'v-github',
  'announce-16x9': 'v-announce-16x9',
  'announce-square': 'v-announce-square',
}

const DEFAULT_SUITE = [
  ...PRODUCTS.flatMap((product) =>
    LOCALES.map((locale) => ({ product, locale, theme: 'dark', variant: 'og' })),
  ),
  ...PRODUCTS.map((product) => ({ product, locale: 'en', theme: 'dark', variant: 'github' })),
  {
    product: 'fcode',
    locale: 'en',
    theme: 'dark',
    variant: 'announce-16x9',
    tag: null,
    name: 'fcode-announce-16x9-en',
  },
  {
    product: 'fsecurity',
    locale: 'tr',
    theme: 'dark',
    variant: 'announce-square',
    tag: null,
    name: 'fsecurity-announce-square-tr',
  },
  {
    product: 'fmath',
    locale: 'en',
    theme: 'light',
    variant: 'announce-square',
    tag: null,
    name: 'fmath-announce-square-en-light',
  },
]

function readText(file) {
  return fs.readFileSync(file, 'utf8')
}

function fail(message) {
  console.error(`[social] ${message}`)
  process.exit(1)
}

function parseArgs(argv) {
  const args = {
    all: false,
    check: false,
    help: false,
    product: null,
    locale: null,
    theme: null,
    variant: null,
    tag: null,
    out: null,
    name: null,
  }
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i]
    if (token === '--all') args.all = true
    else if (token === '--check') args.check = true
    else if (token === '--help' || token === '-h') args.help = true
    else if (token.startsWith('--')) {
      const key = token.slice(2)
      if (!(key in args)) fail(`unknown option ${token}`)
      const value = argv[i + 1]
      if (value === undefined || value.startsWith('--')) fail(`missing value for ${token}`)
      args[key] = value
      i += 1
    } else {
      fail(`unexpected argument ${token}`)
    }
  }
  return args
}

function usage() {
  return `ftooling social preview factory

Usage:
  node scripts/generate-social.mjs --all
      Render the committed default suite: 8 OG cards, 4 GitHub cards, and
      3 announcement templates, plus social/manifest.json.

  node scripts/generate-social.mjs --product <slug> --locale <en|tr> --variant <variant> [options]
      Render one card. Products: ${PRODUCTS.join(', ')}
      Variants: ${Object.keys(VARIANTS).join(', ')}
      Options:
        --theme <dark|light>   Card surface (default: ${SOCIAL.defaults.theme})
        --tag <text>           Announcement tag such as v1.1.0. Replaces the
                               status label and names the file <product>-<tag>-<locale>.png
        --out <dir>            Output directory (default: variant dir from tokens)
        --name <basename>      Output basename without .png

  node scripts/generate-social.mjs --check
      Validate the social contract and report whether every default-suite file exists.
`
}

function variantDir(variant) {
  return path.join(ROOT, VARIANTS[variant].dir)
}

function slugifyTag(tag) {
  return String(tag)
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9.]+/g, '-')
    .replace(/^-+|-+$/g, '')
}

function defaultName(spec) {
  const { product, locale, theme, variant, tag } = spec
  if (variant === 'og') return `${product}-og-${locale}${theme === 'light' ? '-light' : ''}`
  if (variant === 'github') {
    const localePart = locale === 'en' ? '' : `-${locale}`
    return `${product}-github-social${localePart}${theme === 'light' ? '-light' : ''}`
  }
  const tagPart = tag ? `-${slugifyTag(tag)}` : ''
  const base = variant === 'announce-16x9' ? 'announce-16x9' : 'announce-square'
  return `${product}${tagPart}-${base}-${locale}${theme === 'light' ? '-light' : ''}`
}

function validateSpec(spec) {
  if (!PRODUCTS.includes(spec.product)) fail(`unknown product ${spec.product}`)
  if (!LOCALES.includes(spec.locale)) fail(`unknown locale ${spec.locale}`)
  if (!THEMES.includes(spec.theme)) fail(`unknown theme ${spec.theme}`)
  if (!VARIANTS[spec.variant]) fail(`unknown variant ${spec.variant}`)
  const social = SOCIAL.products[spec.product]
  for (const field of ['eyebrow', 'sub', 'alt']) {
    if (!social[field] || !social[field][spec.locale]) {
      fail(`social.products.${spec.product}.${field}.${spec.locale} is missing`)
    }
  }
  const headline = social.headline && social.headline[spec.locale]
  if (!Array.isArray(headline) || headline.length !== 2 || headline.some((line) => !line)) {
    fail(`social.products.${spec.product}.headline.${spec.locale} must have two lines`)
  }
  const facts = social.facts && social.facts[spec.locale]
  if (!Array.isArray(facts) || facts.length < 2 || facts.length > 3) {
    fail(`social.products.${spec.product}.facts.${spec.locale} must have 2 or 3 items`)
  }
}

function productStatus(product) {
  return COPY.products.find((item) => item.slug === product).status
}

function markSvg(product, theme) {
  const item = COPY.products.find((entry) => entry.slug === product)
  const rel = theme === 'dark' ? item.mark_on_dark : item.mark_on_light
  return readText(path.join(ROOT, rel))
}

function fontData(name) {
  return fs.readFileSync(path.join(ROOT, 'fonts', name)).toString('base64')
}

const FONT_FACES = [
  {
    family: 'Archivo',
    weight: '100 900',
    file: 'archivo-latin-ext-wght-normal.woff2',
    range:
      'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF',
  },
  {
    family: 'Archivo',
    weight: '100 900',
    file: 'archivo-latin-wght-normal.woff2',
    range:
      'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
  },
  {
    family: 'IBM Plex Mono',
    weight: '500',
    file: 'ibm-plex-mono-latin-ext-500-normal.woff2',
    range:
      'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF',
  },
  {
    family: 'IBM Plex Mono',
    weight: '500',
    file: 'ibm-plex-mono-latin-500-normal.woff2',
    range:
      'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
  },
  {
    family: 'IBM Plex Mono',
    weight: '600',
    file: 'ibm-plex-mono-latin-ext-600-normal.woff2',
    range:
      'U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C4, U+2113, U+2C60-2C7F, U+A720-A7FF',
  },
  {
    family: 'IBM Plex Mono',
    weight: '600',
    file: 'ibm-plex-mono-latin-600-normal.woff2',
    range:
      'U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD',
  },
]

let fontCssCache = null
function fontCss() {
  if (fontCssCache) return fontCssCache
  fontCssCache = FONT_FACES.map((face) => {
    const data = fontData(face.file)
    return `@font-face{font-family:'${face.family}';font-style:normal;font-weight:${face.weight};font-display:block;src:url(data:font/woff2;base64,${data}) format('woff2');unicode-range:${face.range};}`
  }).join('\n')
  return fontCssCache
}

function escapeHtml(value) {
  return String(value)
    .replaceAll('&', '&amp;')
    .replaceAll('<', '&lt;')
    .replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;')
}

function themeVars(theme, product) {
  const palette = COLORS.palette[theme]
  const token = COLORS.products[product]
  const isDark = theme === 'dark'
  const accent = token.accent
  const accentInk = isDark ? token.accent_ink_dark : token.accent_ink_light
  const accentSoft = isDark ? token.accent_soft_dark : token.accent_soft_light
  return [
    `--bg:${palette.bg}`,
    `--bg-alt:${palette.bg_alt}`,
    `--plate:${palette.plate}`,
    `--ink:${palette.text_primary}`,
    `--ink-2:${palette.text_secondary}`,
    `--ink-3:${palette.text_tertiary}`,
    `--border:${palette.border}`,
    `--border-strong:${palette.border_strong}`,
    `--grid:${palette.grid_line}`,
    `--accent:${accent}`,
    `--accent-ink:${accentInk}`,
    `--accent-soft:${accentSoft}`,
    `--accent-contrast:${palette.accent_contrast}`,
  ].join(';')
}

function topRight(spec) {
  const { product, locale, variant, tag } = spec
  const status = productStatus(product)
  const statusLabel = SOCIAL.labels.status[status][locale]
  const isAnnounce = variant === 'announce-16x9' || variant === 'announce-square'
  if (isAnnounce) {
    const isRelease = Boolean(tag)
    const label = isRelease
      ? SOCIAL.labels.announce.release[locale]
      : SOCIAL.labels.announce.status[locale]
    const value = isRelease ? tag : statusLabel
    const kind = status === 'blueprint' ? ' blueprint' : ''
    return `<div class="tagbox${kind}"><span class="tag-label">${escapeHtml(label)}</span><span class="tag-value">${escapeHtml(value)}</span></div>`
  }
  return `<span class="stamp ${status}"><span>${escapeHtml(statusLabel)}</span></span>`
}

function buildHtml(spec) {
  const { product, locale, theme, variant } = spec
  const social = SOCIAL.products[product]
  const status = productStatus(product)
  const variantSpec = VARIANTS[variant]
  const width = variantSpec.width
  const height = variantSpec.height
  const [line1, line2] = social.headline[locale]
  const mark = markSvg(product, theme)
  const parent =
    product === 'ftooling' ? '' : '<span class="parent">ftooling</span>'
  const facts = social.facts[locale]
    .map((fact) => `<li>${escapeHtml(fact)}</li>`)
    .join('')
  const lang = locale === 'tr' ? 'tr' : 'en'

  return `<!doctype html>
<html lang="${lang}">
<head>
<meta charset="utf-8" />
<style>
${fontCss()}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{background:${COLORS.palette[theme].bg};}
body{font-family:'Archivo',sans-serif;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}
.card{
  position:relative;
  width:${width}px;
  height:${height}px;
  overflow:hidden;
  display:flex;
  flex-direction:column;
  background:var(--bg);
  color:var(--ink);
  ${themeVars(theme, product)};
}
.grid{
  position:absolute;
  inset:0;
  background-image:
    linear-gradient(to right,var(--grid) 1px,transparent 1px),
    linear-gradient(to bottom,var(--grid) 1px,transparent 1px);
  background-size:var(--grid-size) var(--grid-size);
  background-position:-1px -1px;
  pointer-events:none;
}
.top,.body,.bottom{position:relative;z-index:1;}
.top{display:flex;align-items:center;justify-content:space-between;gap:24px;}
.lockup{display:flex;align-items:center;gap:var(--lockup-gap);min-width:0;}
.mark{display:block;flex:none;}
.mark svg{display:block;width:var(--mark-size);height:var(--mark-size);}
.card.active .mark{margin-left:calc(var(--mark-size) * -0.07143);margin-right:calc(var(--mark-size) * -0.07143);}
.card.active .mark svg{width:calc(var(--mark-size) * 1.142857);height:calc(var(--mark-size) * 1.142857);}
.wordmark{font-size:var(--wordmark-size);font-weight:800;letter-spacing:-0.04em;line-height:1;color:var(--ink);}
.parent{
  font-family:'IBM Plex Mono',monospace;
  font-weight:500;
  font-size:var(--parent-size);
  letter-spacing:0.09em;
  text-transform:uppercase;
  color:var(--ink-3);
  line-height:1.1;
  padding-left:var(--lockup-gap);
  border-left:1px solid var(--border-strong);
  white-space:nowrap;
}
.stamp{
  display:inline-flex;
  align-items:center;
  gap:10px;
  font-family:'IBM Plex Mono',monospace;
  font-weight:600;
  font-size:var(--stamp-size);
  letter-spacing:0.12em;
  text-transform:uppercase;
  line-height:1;
  padding:var(--stamp-pad-y) var(--stamp-pad-x);
  border:1px solid var(--border-strong);
  border-radius:4px;
  color:var(--ink-2);
  white-space:nowrap;
  flex:none;
}
.stamp::before{
  content:"";
  width:var(--stamp-dot);
  height:var(--stamp-dot);
  border-radius:2px;
  background:var(--accent);
  flex:none;
}
.stamp.shipped{color:var(--ink);}
.stamp.blueprint{
  border:2px solid var(--accent-ink);
  color:var(--accent-ink);
  letter-spacing:0.14em;
  padding:calc(var(--stamp-pad-y) - 1px) calc(var(--stamp-pad-x) - 1px);
}
.stamp.blueprint::before{background:var(--accent-ink);}
.tagbox{
  display:flex;
  flex-direction:column;
  align-items:flex-end;
  gap:8px;
  padding:var(--tag-pad-y) var(--tag-pad-x);
  border:1px solid var(--border-strong);
  border-radius:4px;
  line-height:1;
  text-align:right;
  flex:none;
}
.tagbox .tag-label{
  font-family:'IBM Plex Mono',monospace;
  font-weight:500;
  font-size:var(--tag-label-size);
  letter-spacing:0.16em;
  text-transform:uppercase;
  color:var(--ink-3);
}
.tagbox .tag-value{
  font-family:'IBM Plex Mono',monospace;
  font-weight:600;
  font-size:var(--tag-value-size);
  letter-spacing:0.04em;
  color:var(--ink);
  white-space:nowrap;
}
.tagbox.blueprint{border:2px solid var(--accent-ink);}
.tagbox.blueprint .tag-value{color:var(--accent-ink);}
.body{flex:1;display:flex;flex-direction:column;justify-content:center;min-height:0;}
.kicker{
  display:flex;
  align-items:center;
  gap:12px;
  font-family:'IBM Plex Mono',monospace;
  font-weight:600;
  font-size:var(--kicker-size);
  letter-spacing:0.14em;
  text-transform:uppercase;
  line-height:1.2;
  color:var(--accent-ink);
  margin-bottom:var(--kicker-gap);
}
.kicker::before{
  content:"";
  width:var(--kicker-dot);
  height:var(--kicker-dot);
  border-radius:2px;
  background:var(--accent-ink);
  flex:none;
}
.headline{
  font-size:var(--headline-size);
  font-weight:800;
  line-height:0.97;
  letter-spacing:-0.038em;
  color:var(--ink);
}
.headline .line{display:block;white-space:nowrap;}
.headline .line-2{color:var(--accent-ink);}
.headline .line-inner{display:inline-block;}
.sub{
  margin-top:var(--sub-gap);
  font-size:var(--sub-size);
  font-weight:500;
  line-height:1.44;
  letter-spacing:-0.005em;
  color:var(--ink-2);
  max-width:var(--sub-max);
  text-wrap:balance;
}
.bottom{
  display:flex;
  align-items:center;
  justify-content:space-between;
  gap:24px;
  padding-top:var(--bottom-pad);
  border-top:1px solid var(--border);
}
.facts{
  display:flex;
  align-items:center;
  list-style:none;
  min-width:0;
  gap:0;
}
.facts li{
  font-family:'IBM Plex Mono',monospace;
  font-weight:500;
  font-size:var(--facts-size);
  letter-spacing:0.01em;
  line-height:1.2;
  color:var(--ink-2);
  padding:0 var(--facts-pad);
  border-left:1px solid var(--border-strong);
  white-space:nowrap;
}
.facts li:first-child{padding-left:0;border-left:0;}
.facts li:last-child{padding-right:0;}
.domain{
  font-family:'IBM Plex Mono',monospace;
  font-weight:600;
  font-size:var(--domain-size);
  letter-spacing:0.01em;
  line-height:1.2;
  color:var(--accent-ink);
  white-space:nowrap;
  flex:none;
}
.v-og{
  padding:50px 68px 44px;
  --grid-size:64px;
  --mark-size:54px;
  --lockup-gap:16px;
  --wordmark-size:42px;
  --parent-size:14px;
  --stamp-size:18px;
  --stamp-pad-y:10px;
  --stamp-pad-x:17px;
  --stamp-dot:8px;
  --kicker-size:15px;
  --kicker-dot:10px;
  --kicker-gap:22px;
  --headline-size:84px;
  --sub-gap:24px;
  --sub-size:22px;
  --sub-max:780px;
  --bottom-pad:20px;
  --facts-size:15px;
  --facts-pad:18px;
  --domain-size:17px;
}
.v-github{
  padding:56px 80px 50px;
  --grid-size:64px;
  --mark-size:58px;
  --lockup-gap:17px;
  --wordmark-size:44px;
  --parent-size:14px;
  --stamp-size:18px;
  --stamp-pad-y:10px;
  --stamp-pad-x:17px;
  --stamp-dot:8px;
  --kicker-size:15px;
  --kicker-dot:10px;
  --kicker-gap:24px;
  --headline-size:86px;
  --sub-gap:24px;
  --sub-size:23px;
  --sub-max:820px;
  --bottom-pad:22px;
  --facts-size:15px;
  --facts-pad:18px;
  --domain-size:17px;
}
.v-announce-16x9{
  padding:54px 68px 50px;
  --grid-size:64px;
  --mark-size:58px;
  --lockup-gap:17px;
  --wordmark-size:45px;
  --parent-size:14px;
  --stamp-size:17px;
  --stamp-pad-y:10px;
  --stamp-pad-x:16px;
  --stamp-dot:8px;
  --tag-pad-y:12px;
  --tag-pad-x:18px;
  --tag-label-size:11px;
  --tag-value-size:23px;
  --kicker-size:16px;
  --kicker-dot:10px;
  --kicker-gap:24px;
  --headline-size:88px;
  --sub-gap:26px;
  --sub-size:23px;
  --sub-max:800px;
  --bottom-pad:22px;
  --facts-size:16px;
  --facts-pad:18px;
  --domain-size:18px;
}
.v-announce-square{
  padding:72px 80px 68px;
  --grid-size:72px;
  --mark-size:82px;
  --lockup-gap:22px;
  --wordmark-size:58px;
  --parent-size:17px;
  --stamp-size:22px;
  --stamp-pad-y:13px;
  --stamp-pad-x:20px;
  --stamp-dot:10px;
  --tag-pad-y:15px;
  --tag-pad-x:22px;
  --tag-label-size:13px;
  --tag-value-size:29px;
  --kicker-size:17px;
  --kicker-dot:12px;
  --kicker-gap:30px;
  --headline-size:108px;
  --sub-gap:36px;
  --sub-size:28px;
  --sub-max:800px;
  --bottom-pad:28px;
  --facts-size:17px;
  --facts-pad:22px;
  --domain-size:21px;
}
</style>
</head>
<body>
  <div class="card ${VARIANT_CLASS[variant]} ${status}">
    <div class="grid" aria-hidden="true"></div>
    <header class="top">
      <div class="lockup">
        <span class="mark">${mark}</span>
        <span class="wordmark">${escapeHtml(product)}</span>
        ${parent}
      </div>
      ${topRight(spec)}
    </header>
    <div class="body">
      <p class="kicker">${escapeHtml(social.eyebrow[locale])}</p>
      <h1 class="headline">
        <span class="line line-1"><span class="line-inner">${escapeHtml(line1)}</span></span>
        <span class="line line-2"><span class="line-inner">${escapeHtml(line2)}</span></span>
      </h1>
      <p class="sub">${escapeHtml(social.sub[locale])}</p>
    </div>
    <footer class="bottom">
      <ul class="facts">${facts}</ul>
      <span class="domain">${escapeHtml(social.domain)}</span>
    </footer>
  </div>
</body>
</html>`
}

const FIT_SCRIPT = `(() => {
  const headline = document.querySelector('.headline');
  const inners = [...document.querySelectorAll('.headline .line-inner')];
  const maxWidth = headline.clientWidth;
  const baseSize = parseFloat(getComputedStyle(headline).fontSize);
  const widest = Math.max(...inners.map((el) => el.getBoundingClientRect().width));
  if (widest > maxWidth && widest > 0) {
    headline.style.fontSize = (baseSize * (maxWidth / widest) * 0.992).toFixed(2) + 'px';
  }

  const bottom = document.querySelector('.bottom');
  const facts = document.querySelector('.facts');
  const domain = document.querySelector('.domain');
  const factItems = [...facts.querySelectorAll('li')];
  const contentWidth = () =>
    factItems.reduce((sum, item) => sum + item.getBoundingClientRect().width, 0);
  for (let pass = 0; pass < 4; pass += 1) {
    const available = bottom.clientWidth - domain.getBoundingClientRect().width - 24;
    const currentWidth = contentWidth();
    if (currentWidth <= available || currentWidth <= 0) break;
    const overhead = factItems.reduce((sum, item) => {
      const style = getComputedStyle(item);
      return (
        sum +
        parseFloat(style.paddingLeft) +
        parseFloat(style.paddingRight) +
        parseFloat(style.borderLeftWidth)
      );
    }, 0);
    const textWidth = currentWidth - overhead;
    const current = parseFloat(getComputedStyle(factItems[0]).fontSize);
    if (textWidth <= 0 || available <= overhead) break;
    const next = Math.max(10, current * ((available - overhead) / textWidth) * 0.985);
    facts.style.fontSize = next.toFixed(2) + 'px';
    for (const item of factItems) item.style.fontSize = 'inherit';
  }
  const factsRight = Math.max(...factItems.map((item) => item.getBoundingClientRect().right));
  const domainLeft = domain.getBoundingClientRect().left;
  if (domainLeft - factsRight < 8) {
    throw new Error('Social card footer overflow: facts collide with domain');
  }
  return true;
})()`

let playwrightPromise = null
async function loadPlaywright() {
  if (playwrightPromise) return playwrightPromise
  playwrightPromise = (async () => {
    const candidates = [
      process.env.FTOOLING_PLAYWRIGHT_MODULE,
      'playwright',
      pathToFileURL(path.join(ROOT, '..', 'ftooling.github.io', 'node_modules', 'playwright', 'index.mjs')).href,
    ].filter(Boolean)
    let lastError = null
    for (const candidate of candidates) {
      try {
        return await import(candidate)
      } catch (error) {
        lastError = error
      }
    }
    throw new Error(
      `Playwright could not be loaded. Run "pnpm install" in the brand repo first. ${lastError}`,
    )
  })()
  return playwrightPromise
}

async function renderSpec(browser, spec) {
  validateSpec(spec)
  const variantSpec = VARIANTS[spec.variant]
  const dir = spec.out ? path.resolve(ROOT, spec.out) : variantDir(spec.variant)
  fs.mkdirSync(dir, { recursive: true })
  const basename = spec.name || spec.nameFromSuite || defaultName(spec)
  const file = path.join(dir, `${basename}.png`)
  const html = buildHtml(spec)
  const page = await browser.newPage({
    viewport: { width: variantSpec.width, height: variantSpec.height },
    deviceScaleFactor: 1,
  })
  await page.setContent(html, { waitUntil: 'load' })
  await page.evaluate(() => document.fonts.ready)
  await page.evaluate(FIT_SCRIPT)
  await page.evaluate(() => document.fonts.ready)
  await page.screenshot({
    path: file,
    type: 'png',
    omitBackground: false,
    clip: { x: 0, y: 0, width: variantSpec.width, height: variantSpec.height },
  })
  await page.close()
  const bytes = fs.statSync(file).size
  const sha256 = crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex')
  const rel = path.relative(ROOT, file).split(path.sep).join('/')
  return {
    file: rel,
    product: spec.product,
    locale: spec.locale,
    theme: spec.theme,
    variant: spec.variant,
    tag: spec.tag || null,
    width: variantSpec.width,
    height: variantSpec.height,
    bytes,
    sha256,
    alt: SOCIAL.products[spec.product].alt[spec.locale],
  }
}

function suiteSpec() {
  return DEFAULT_SUITE.map((item) => ({
    product: item.product,
    locale: item.locale,
    theme: item.theme,
    variant: item.variant,
    tag: item.tag || null,
    name: item.name || null,
  }))
}

function writeManifest(entries) {
  const sorted = [...entries].sort((a, b) => a.file.localeCompare(b.file))
  const manifest = {
    schema_version: 1,
    generator: 'scripts/generate-social.mjs',
    contract: ['tokens/brand-copy.json', 'tokens/colors.json'],
    entries: sorted,
  }
  const file = path.join(ROOT, 'social', 'manifest.json')
  fs.mkdirSync(path.dirname(file), { recursive: true })
  fs.writeFileSync(file, `${JSON.stringify(manifest, null, 2)}\n`)
  return file
}

function checkSuite() {
  const problems = []
  const entries = []
  for (const spec of suiteSpec()) {
    try {
      validateSpec(spec)
    } catch (error) {
      problems.push(String(error))
      continue
    }
    const dir = variantDir(spec.variant)
    const file = path.join(dir, `${spec.name || defaultName(spec)}.png`)
    const rel = path.relative(ROOT, file).split(path.sep).join('/')
    if (!fs.existsSync(file) || fs.statSync(file).size === 0) problems.push(`missing ${rel}`)
    entries.push({ spec, rel })
  }
  const manifestFile = path.join(ROOT, 'social', 'manifest.json')
  if (!fs.existsSync(manifestFile)) {
    problems.push('missing social/manifest.json')
  } else {
    const manifest = JSON.parse(readText(manifestFile))
    const listed = new Set((manifest.entries || []).map((entry) => entry.file))
    for (const { rel } of entries) {
      if (!listed.has(rel)) problems.push(`manifest missing ${rel}`)
    }
    for (const rel of listed) {
      if (!fs.existsSync(path.join(ROOT, rel))) problems.push(`manifest lists missing file ${rel}`)
    }
  }
  if (problems.length) {
    for (const problem of problems) console.error(`[social] ${problem}`)
    process.exit(1)
  }
  console.log(`SOCIAL_CONTRACT_OK (${entries.length} default cards)`)
}

async function main() {
  const args = parseArgs(process.argv.slice(2))
  if (args.help) {
    console.log(usage())
    return
  }
  if (args.check) {
    if (args.all || args.product || args.locale || args.variant || args.theme || args.tag || args.out || args.name) {
      fail('--check does not combine with render options')
    }
    checkSuite()
    return
  }

  if (args.all) {
    if (args.product || args.locale || args.variant || args.theme || args.tag || args.out || args.name) {
      fail('--all does not combine with single-card options')
    }
    const { chromium } = await loadPlaywright()
    const browser = await chromium.launch()
    try {
      const entries = []
      for (const spec of suiteSpec()) {
        const entry = await renderSpec(browser, spec)
        entries.push(entry)
        console.log(`[social] ${entry.file} ${entry.width}x${entry.height} ${Math.round(entry.bytes / 1024)} KB`)
      }
      const manifest = writeManifest(entries)
      console.log(`[social] wrote ${path.relative(ROOT, manifest)} (${entries.length} entries)`)
    } finally {
      await browser.close()
    }
    return
  }

  const spec = {
    product: args.product || SOCIAL.defaults.product || 'ftooling',
    locale: args.locale || SOCIAL.defaults.locale,
    theme: args.theme || SOCIAL.defaults.theme,
    variant: args.variant || 'og',
    tag: args.tag || null,
    out: args.out || null,
    name: args.name || null,
  }
  if (!args.product && !args.locale && !args.variant && !args.theme && !args.tag && !args.out && !args.name) {
    console.error(usage())
    fail('nothing to render: pass --all or at least one option')
  }
  validateSpec(spec)
  const { chromium } = await loadPlaywright()
  const browser = await chromium.launch()
  try {
    const entry = await renderSpec(browser, spec)
    console.log(`[social] ${entry.file} ${entry.width}x${entry.height} ${Math.round(entry.bytes / 1024)} KB`)
  } finally {
    await browser.close()
  }
}

main().catch((error) => {
  console.error(error)
  process.exit(1)
})
