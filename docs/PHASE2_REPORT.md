# Phase 2 report — design system and visual foundation

Branch: `redesign/premium-study-centre` (from `main` @ `259b278`). Production is untouched. Nothing here is deployed.

## 1. Implementation summary
- **Fonts:** Playfair Display, Inter, Lora self-hosted as variable WOFF2 (latin + latin-ext, weights limited), OFL licences in `/fonts`, two preloads, metric-matched fallbacks. Google Fonts removed from the app shell.
- **Tokens and themes:** one stylesheet, `assets/css/yukhd.css`, with semantic tokens. Light, Dark and System, stored locally, applied before first paint (no flash), no-JS fallback via `prefers-color-scheme`.
- **Brand:** header now reads *Your UK Life Test* with the *Study Centre* descriptor. YourUKHelpDesk is gone from the header. Slogan appears in the footer.
- **Shell:** new header, appearance switch, skip link, footer (Practise / Learn / Study notes / Topic lessons, plus a legal row). Every previous footer link is kept.
- **Terms page:** new indexable `/terms`, built from the existing five clauses verbatim plus operator and effective/updated dates. Terms link added to the footer of all 30 static pages and the app.
- **Application views re-skinned** with no logic changes: test runner, answers, results, progress, lessons (Lora for lesson text), modals, consent bar.
- **Image system:** four supplied images optimised (WebP 640/960/1600), `.media` frames with reserved aspect ratios, manifest of 33 slots with prompts, licence register.
- **Reference pages (noindex):** `/design-system` and `/homepage-direction`.
- **Also:** CLS fix (`#app` reserves the viewport), `.assetsignore` so `docs/` and `tools/` are never served.

## 2. Previews
`phase2-previews.zip`: 60 images = 10 screens × desktop 1440 / tablet 834 / mobile 390 × light / dark. Two contact sheets summarise them.

## 3. Light and dark
Both themes are covered by every preview and by the contrast and axe checks below.

## 4. Design system documentation
`docs/DESIGN_SYSTEM.md` and the live `/design-system` page.

## 5. Image requirements and prompts
`docs/IMAGE_MANIFEST.md` (slots, sizes, shared treatment, prompts, priorities, review notes on your four images) and `docs/IMAGE_LICENCE_REGISTER.md`.

## 6. Accessibility assessment
- **axe-core, WCAG 2.2 A/AA:** 0 violations on 10 screens × 2 themes (20 runs). One real issue was found and fixed (brand link name did not contain its visible text).
- **Contrast:** all 64 token pairs meet target (4.5:1 text, 3:1 UI), after two fixes: control borders were 1.6:1 and gold meter fills 2.2:1. Samples:

| Theme | Pair | Ratio | Target |
|---|---|---|---|
| light | text on bg | 16.36 | 4.5 |
| light | t2 on surface | 6.29 | 4.5 |
| light | ink_a on bg | 5.4 | 4.5 |
| light | ink_a on surface | 5.83 | 4.5 |
| light | on_accent on accent | 6.05 | 4.5 |
| light | on_ink on ink | 17.68 | 4.5 |
| light | succ_i on succ_w | 4.67 | 4.5 |
| light | err_i on err_w | 4.8 | 4.5 |
| light | ink_a on track | 4.69 | 3.0 |
| light | bstrong on surface | 3.51 | 3.0 |
| light | on_deep2 on deep | 9.52 | 4.5 |
| light | dacc on deep | 9.28 | 4.5 |
| dark | text on bg | 15.39 | 4.5 |
| dark | t2 on surface | 8.44 | 4.5 |
| dark | ink_a on bg | 9.28 | 4.5 |
| dark | ink_a on surface | 8.22 | 4.5 |
| dark | on_accent on accent | 7.84 | 4.5 |
| dark | on_ink on ink | 15.39 | 4.5 |
| dark | succ_i on succ_w | 5.18 | 4.5 |
| dark | err_i on err_w | 4.75 | 4.5 |
| dark | ink_a on track | 5.8 | 3.0 |
| dark | bstrong on surface | 4.23 | 3.0 |
| dark | on_deep2 on deep | 9.9 | 4.5 |
| dark | dacc on deep | 9.64 | 4.5 |

- **Brief palette note:** Heritage Gold #B39349 as *text* on ivory or white is 2.7–2.9:1, so gold text uses `--accent-ink` (#7A6224 light, #D6B96C dark). #B39349 stays as fill, rule and icon colour (6.1:1 under navy text on gold buttons).
- **Not yet tested:** screen readers (NVDA/VoiceOver) and real-device keyboard passes. Automated tools catch roughly a third of issues; a manual pass is recommended before Phase 4 ships.

## 7. Performance assessment
Same method as the Phase 1 baseline (4× CPU, slow-4G emulation, local uncompressed server).
| Metric | Phase 1 | Now | Target |
|---|---|---|---|
| CLS | 0.80 | **0.00** | ≤ 0.1 |
| LCP | 2.97 s | 3.37 s | ≤ 2.5 s |
| HTML (gzip) | 159 KB | 156 KB | — |
LCP is not like-for-like: in Phase 1 fonts were blocked in the sandbox, so no font bytes were fetched. Now the stylesheet (26 KB) and two fonts (70 KB) are real requests. The dominant cost is unchanged: the home content is drawn by a 518 KB inline script. Phase 3 will pre-render the hero in static HTML and inline critical CSS, which is the proper LCP fix. Production (Brotli, CDN, HTTP/2) will be faster than this emulation. INP was not separately measured (no heavy interactions found). Please re-measure on the live site with PageSpeed Insights once a preview exists.

## 8. Regression results
- Baseline suite: **59/59** checks on app and new pages. The one previous miss, Google's verification file, is not a page and is excluded as before.
- All five content fingerprints and every per-lesson hash are **identical** to Phase 1: 904 questions, 30 mocks, 10 units, 17 lessons, unchanged.
- Retake / Retry suite: 31/31 on `main` before the push. Page scripts pass `node --check`.
- No page errors in any preview run.

## 9. Risks, dependencies and items needing your decision
1. **Sitemap bug on production (mine).** Commit `7a6e7e1` dropped 21 core URLs. Fix is ready as local commit `c1e04cd`. Say "Push hotfix".
2. **Production serves repo files it shouldn't.** The ignore file in the repo is named `assetsignore` (no dot), so Cloudflare ignores it; `README.md` and `wrangler.jsonc` are probably publicly reachable. The branch adds a correct `.assetsignore`; the same one-file fix can be hotfixed to `main` if you wish.
3. **Terms dates.** I used 26 December 2026 for both Effective and Last updated, because I don't know when the current terms first took effect. Please confirm or give the real effective date. No legal wording was changed.
4. **Theme preference storage.** The privacy/cookie text doesn't mention the `yukhd.theme.v1` appearance preference (a local, functional setting). Adding a sentence is a legal-text change, so it needs your approval.
5. **Cookie Policy** exists only as an in-app view (`/#cookies`). A standalone indexable page, reusing the existing text, is recommended for Phase 4.
6. **Images:** 28 of 33 slots are still placeholders or old AI collages. The eight `img-*.jpg` chapter images conflict with the brief and stay until you supply replacements. Your four supplied images need a provenance entry and a full-size quality check (see manifest notes).
7. **Static pages** (30) still use their own CSS and Google Fonts (a third-party request). They get the shared shell in Phase 4. Until then they look different from the app, and the new footer Terms link is the only change on them.
8. **Branch visibility:** I pushed the branch to GitHub at its base commit before any redesign work, so Cloudflare may create a preview build for it. The redesign commits are local until you say "Push". Please check that production only deploys from `main`.
9. The old footer tagline ("Everything they forgot to tell you about UK life.") was replaced by the slogan and a one-line description. Say if you want it back.

## 10. Readiness for Phase 3
Ready, subject to your decisions on items 3, 6 and 9. Phase 3 would build the homepage on this foundation: pre-rendered hero (LCP), the seven pathways, subject library, journey, book showcase and closing section, using your supplied images and placeholders, with desktop and mobile previews. It needs: image decisions for P1 slots, the book showcase artwork, and a go-ahead. I will not start Phase 3 until you explicitly approve it.
