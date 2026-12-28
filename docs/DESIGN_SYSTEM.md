# Your UK Life Test — Design System (Phase 2)

Single source of truth: `assets/css/yukhd.css` (tokens, base, components, app views). Live reference: `/design-system` (noindex). Appearance script: `assets/js/theme.js`.

## 1. Brand hierarchy
| Level | Name | Use |
|---|---|---|
| Primary educational brand | **Your UK Life Test** | Header wordmark, titles, footer lockup |
| Descriptor | **Study Centre** | Small caps line under the wordmark |
| Social identity | @yourukhelpdesk | Social links only; never in the header |
| Corporate owner | Risten Global Ltd | Footer disclaimer, legal pages, structured data |
| Official site | https://www.youruklifetest.co.uk | Canonical URLs |
Slogan **Learn Today. Belong Tomorrow.**: footer (all pages), homepage hero or signature and closing section (Phase 3), selected completion screens (Phase 4). Not in the header.

## 2. Typography
| Role | Family | Weights | Where |
|---|---|---|---|
| Display | Playfair Display | 500–800 | h1, h2, hero, scores, wordmark |
| Interface | Inter | 400–700 | nav, body, questions, answers, buttons, forms |
| Editorial | Lora | 400–700 | `.prose` only: lessons and long-form reading |
Self-hosted variable WOFF2 in `/fonts` (latin + latin-ext, `unicode-range` so extended glyphs such as ŵ load only when needed), axis limited to the weights above. Licences (SIL OFL 1.1) are in `/fonts/LICENSE-*.txt`. Preloaded: Inter latin (34 KB) and Playfair latin (36 KB). Lora loads only when `.prose` text is on screen. Metric-matched fallbacks (`Inter Fallback`, `Playfair Fallback`, `Lora Fallback`) prevent reflow on swap.
Scale: `--fs-xs .75` · `sm .875` · `md 1` · `lg 1.125` · `xl 1.35` · `2xl clamp(1.5,…,1.9)` · `3xl clamp(1.9,…,2.75)` · `hero clamp(2.25,…,4)` rem. Body line-height 1.6; prose 1.75.

## 3. Colour tokens (semantic, themed)
Brand constants: Midnight Navy `#0B1830`, Heritage Gold `#B39349`, Ivory `#F2EFE8`, Slate `#536176`, Border `#E2E7EE`, Success `#16865C`, Error `#C94040`.
| Token | Light | Dark | Purpose |
|---|---|---|---|
| `--bg` | #F2EFE8 | #0B1830 | page |
| `--surface` / `-2` / `-3` | #FFF / #F2EFE6 / #E9E5D8 | #13233F / #1A2D4D / #223A5F | cards, raised, pressed |
| `--text` / `-2` / `-3` | #0B1830 / #536176 / #6A7688 | #F3EFE4 / #B4BFD0 / #93A1B8 | text (`-3` large/UI only) |
| `--border` / `--control-border` | #E2E7EE / #7D8A9C | #2A3C5C / #6F86AA | decorative lines / control edges (≥3:1) |
| `--accent` | #B39349 | #C9A95B | gold fills, rules, icons |
| `--accent-ink` | #7A6224 | #D6B96C | gold as text and meters |
| `--ink` / `--on-ink` | #0B1830 / #FFF | #F3EFE4 / #0B1830 | selected state, secondary button |
| `--success` / `-ink` / `-wash` | #16865C / #0F7A52 / #E4F3EC | #3DBE8B / same / 14% tint | correct |
| `--error` / `-ink` / `-wash` | #C94040 / #B93A3A / #FBE9E7 | #F07A74 / same / 14% tint | incorrect |
| `--deep`, `--on-deep*`, `--deep-accent` | always dark (#0B1830 / #091428 in dark) | | hero, footer, consent |
Rule: the brand gold #B39349 is a fill and decoration colour. Gold used as **text on light** is always `--accent-ink` (the brand hex is 2.7:1 on ivory and fails AA).

## 4. Themes
`html[data-theme="light|dark"]` is set by an inline snippet in `<head>` before first paint (no flash). `data-theme-pref` stores the choice. Preferences: Light, Dark, System (default, follows the OS and updates live). Stored in `localStorage` key `yukhd.theme.v1` only; no account, no cookie. Without JavaScript, `prefers-color-scheme` applies. Dark is a designed palette (raised surfaces, soft-ivory text, desaturated semantic colours), not an inversion.

## 5. Layout, spacing, breakpoints
`--wrap` 1100 px, `--wrap-narrow` 760 px, `--header-h` 64 px. Spacing `--s-1…--s-9` (.25–6 rem). Radius `--radius-sm .5` · `--radius .75` · `--radius-lg 1.25` · pill. Breakpoints: 380 (hides logo mark), 520, 620, 860, 1000 (header collapses to menu). Mobile-first; touch targets ≥44 px (buttons, nav, tool toggles; 36 px for `.btn-sm`). `#app` reserves a full viewport so the footer never jumps into view while content renders.

## 6. Components (all in `yukhd.css`)
Header + brand lockup, appearance switch, skip link, buttons (primary, secondary, outline, outline-light, sm, lg), hero (deep), eyebrow, stat strip, card (+clickable), icon chip, pill, callout (`.note`), explanation panel, progress bar, image frame (`.media` with aspect classes and placeholder), form field (input, select, textarea, hint, error), prose (Lora), table, modal, consent bar, ad slot, footer (grid, legal row, slogan, disclaimer), test runner (timer states, question card, answers, navigator, legend), results (score, verdict, breakdown).
States never rely on colour alone: answers carry ✓ / ✕ labels, flagged questions carry a flag, timers carry text, selected answers carry a filled letter badge.

## 7. Navigation architecture
Header: Home · Study Centre · Practice Tests · Knowledge Bank · Test Guide · FAQ · My Progress, plus the appearance switch. Footer: Practise · Learn · Study notes by chapter · Topic lessons, then a persistent legal row on every page: Privacy Policy · Cookie Policy · Terms and Conditions · Editorial Policy · About & Contact, with the independent-provider disclaimer beneath.

## 8. Accessibility standards
WCAG 2.2 AA. Skip link; one `<main>`; visible 2 px focus ring in both themes (gold-ink on light, bright gold on dark/deep surfaces); reduced-motion honoured; text contrast ≥4.5:1 and non-text ≥3:1 for all token pairs (see `PHASE2_REPORT.md`); labels on all controls; no information by colour alone.

## 9. Not yet done (later phases)
Homepage layout (Phase 3). Migration of the 32 static pages to the shared stylesheet, the shared header/footer, and Lora in lesson pages (Phase 4). Image replacement (see `IMAGE_MANIFEST.md`).
