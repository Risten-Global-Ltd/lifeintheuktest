# Visual asset integration report

Branch: `redesign/premium-study-centre`. Not merged, not pushed, not deployed.

## 1. Asset manifest

| Section | Master (design/masters) | Status | Notes |
|---|---|---|---|
| Study Centre | community-library | Live (card) | previously supplied |
| Practice Tests | learner-home-study | Live (card) | previously supplied |
| Knowledge Bank | knowledge-bank | Live (card) | |
| Timed Mock Examinations | timed-mock-examinations | Live (card) | |
| Topic-Based Revision | topic-based-revision | Live (card) | similar subject to Practice Tests |
| My Progress | my-progress | Live (card) | illustrative 78% screen, see concerns |
| Test Guide | test-guide | **HELD** | fake book cover and on-screen text |
| Ch 1 Values and Principles | chapter-01-uk-values | Live | |
| Ch 2 What is the UK? | chapter-02-united-kingdom | **HELD** | Isle of Man drawn as part of the UK |
| Ch 3 Early Britain | chapter-03-early-britain | Live | composite, illustrative |
| Ch 4 Empire to Modern Britain | chapter-04-modern-britain | Live | composite, illustrative |
| Ch 5 Modern Society | chapter-05-british-society | Live | |
| Ch 6 Government and Democracy | chapter-06-government-democracy | Live | |
| Ch 7 Law and Your Role | chapter-07-law-and-responsibilities | **HELD** | judge's gavel |

Hero (hero-parliament) is unchanged. study-heritage-desk and the earlier master are kept but no longer used on the homepage cards, to avoid repeating the Knowledge Bank scene.

## 2. Integrated paths
`/images/{name}-{480,768,1200}.{webp,avif}` for each live image, served by `<picture>` (AVIF first, WebP fallback). Built by `tools/build_images.py`. Masters are in `design/masters/` (excluded from the deployed site by `.assetsignore`). Metadata is not carried into derivatives. Nothing is upscaled (masters are 1672 px wide, so no 1920 px size).

## 3. Sizes
| Image | Master PNG | 480 px WebP / AVIF (KB) | 768 px | 1200 px |
|---|---|---|---|---|
| `knowledge-bank` | 2,026 KB | 22 / 11 | 42 / 22 | 75 / 43 |
| `timed-mock-examinations` | 2,972 KB | 15 / 8 | 30 / 17 | 56 / 33 |
| `topic-based-revision` | 3,460 KB | 21 / 11 | 39 / 23 | 69 / 43 |
| `my-progress` | 1,999 KB | 15 / 8 | 29 / 17 | 54 / 33 |
| `chapter-01-uk-values` | 3,307 KB | 20 / 12 | 39 / 25 | 73 / 48 |
| `chapter-03-early-britain` | 3,455 KB | 24 / 14 | 49 / 29 | 89 / 57 |
| `chapter-04-modern-britain` | 3,547 KB | 26 / 15 | 59 / 34 | 115 / 69 |
| `chapter-05-british-society` | 3,930 KB | 33 / 18 | 61 / 34 | 105 / 64 |
| `chapter-06-government-democracy` | 3,310 KB | 23 / 13 | 47 / 27 | 83 / 50 |
| `community-library` | 3,723 KB | 26 / 14 | 49 / 28 | 89 / 54 |
| `learner-home-study` | 3,232 KB | 16 / 9 | 30 / 18 | 56 / 36 |

## 4. Card layout
Desktop 16:9, four columns from 1100 px; tablet two columns; mobile single column with image height 160–210 px (16:9, capped), tighter padding and gaps. Held slots show a compact 84 px strip on mobile. Card images use empty alt text because each card's heading and text carry the meaning. One visible note states the images are AI-generated editorial illustrations.

## 5. Heading
"The seven chapters of the syllabus" is now "Explore the Seven Study Chapters".
