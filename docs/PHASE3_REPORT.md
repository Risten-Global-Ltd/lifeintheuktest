# Phase 3 report — homepage

Branch `redesign/premium-study-centre`. Local only; nothing pushed or deployed.

## Built (existing features preserved, content re-ordered)
1. Hero: "Your Future in Britain Starts Here.", CTAs "Start Free Mock Test" / "Explore the Study Centre", supplied Parliament image, slogan signature. Pre-rendered in static HTML (crawlable, works without JavaScript).
2. Official exam strip: 24 questions, 45 minutes, 75%, 18 correct, with the independent-resource distinction.
3. Daily-question banner and Question of the Day card (kept), ad slot kept above the fold-safe position, never near questions.
4. Seven pathways: Study Centre, Practice Tests, Knowledge Bank, Timed Mock Examinations (starts a random full mock), Topic-Based Revision, My Progress, Test Guide. Two use your supplied images; five use designed placeholders.
5. Subject library: seven chapters with question counts, "Read the lesson" and "Practise", plus the ten topic lessons.
6. Journey: Learn, Practise, Test, Review, Improve.
7. "Before you book" (existing three cards kept) with natural SEO copy: Life in the UK Test 2027, ILR test preparation, citizenship.
8. Book showcase: both of Jeremy Grant's books with the real covers and the existing Amazon link.
9. Today's practice (daily habit, Person You Should Know), inventions callout: kept.
10. Closing statement "Your Future in Britain Deserves Proper Preparation." with slogan and CTA; independent-resource notice kept.
11. Title, meta description, Open Graph site name and JSON-LD updated to the Your UK Life Test brand and "Life in the UK Test 2027".

## Removed or replaced
The old hero wording, the old study-toolkit collage image and the old four-nations collage image were taken off the homepage (files still in the repo, still used on lesson pages). The "A learning platform, not just a quiz" six-card block is replaced by the seven pathways; its copy is reused as the section intro.

## Results
- LCP 3.37 s → **1.59 s** and CLS **0.00** (same throttled method; target 2.5 s / 0.1).
- Baseline 59/60 (only Google's verification file), all content fingerprints identical, retake suite 31/31, axe 0 violations (10 screens × 2 themes), static hero identical to the rendered hero, no flash on other routes.
- Home page weight: hero image 72 KB at 960 px, pathway images 31 to 55 KB.

## Open items
- Five pathway images and seven chapter images are placeholders (slots PW-03…07, SUB-C1…7). Supply art per `IMAGE_MANIFEST.md`.
- Book showcase uses existing covers, not a lifestyle shot (BK-01 optional).
- Regenerate the static hero after any change to it: `python3 tools/prerender_home.py`.
- Phase 4 (platform-wide) awaits your approval.
