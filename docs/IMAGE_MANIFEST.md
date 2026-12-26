# Image asset manifest — Phase 2

Status: **draft for owner review**. Every location on the platform that carries a photograph is listed here with its slot ID, aspect ratio, delivery size and generation prompt. Placeholders use the `.media.is-placeholder` frame, which reserves the aspect ratio so nothing shifts when art arrives.

## Shared treatment (applies to every image)

- **Look:** Premium British editorial photography, shot on a full-frame camera with a 35mm or 50mm prime, natural light, shallow-to-medium depth of field, true-to-life skin tones and textures, calm and confident mood. Colour grade: warm neutral highlights, deep midnight-navy shadows, subtle heritage-gold accents (brass, gilt, warm lamp light). Real, believable British settings. No text, no logos, no watermarks, no captions, no signage that can be read.
- **Negative prompt:** Avoid: cartoon or illustration look, plastic skin, over-saturated colour, HDR glow, collage or split-screen layouts, large or multiple Union flags (one small, naturally placed flag at most, and only where stated), malformed hands or fingers, extra limbs, distorted architecture, garbled text, stock-photo clichés (thumbs up, handshake, pointing at laptop), identifiable real people or celebrities.
- **Delivery:** WebP at 640, 960 and 1600 px wide (hero 2400), quality ≈ 76; optional AVIF later. Always declare `width`/`height` and the slot aspect ratio. Hero image: `fetchpriority="high"`, never lazy; all others `loading="lazy"`.
- **Frame:** radius `1.25rem` (`--radius-lg`), no borders, no drop shadow on photos. Caption gradient only when a caption exists. The same photograph is used in light and dark; do not filter it.
- **Accessibility:** every image needs meaningful `alt` text written for the learning context (decorative images use `alt=""`). Never place text inside an image.
- **Provenance:** record tool, date, prompt and terms in `IMAGE_LICENCE_REGISTER.md` for every asset. Real-person likeness, children and recognisable brands are out of scope.
- **Flag rule:** no more than one small, naturally placed Union flag per image, only where the slot says so.

## Core slots

| ID | Location | Subject | Aspect | Size | Status |
|---|---|---|---|---|---|
| HERO-01 | Homepage hero (and OG fallback crop) | Houses of Parliament and Elizabeth Tower from the Thames at golden hour | 16:9 | 2400×1350 | SUPPLIED |
| PW-01 | Pathway: Study Centre | Heritage study desk: leather books, brass armillary sphere, open illustrated book, view of Westminster through a window | 4:3 | 1200×900 | SUPPLIED (crop from STY-01) |
| PW-02 | Pathway: Practice Tests | Learner at a home desk with notebook and laptop, navy knitwear, warm lamp | 4:3 | 1200×900 | SUPPLIED (crop from HOME-01) |
| PW-03 | Pathway: Knowledge Bank | Museum or archive: portrait gallery corridor, brass plaques, soft light | 4:3 | 1200×900 | TO COMMISSION |
| PW-04 | Pathway: Timed Mock Examinations | Analogue desk clock, pen and paper exam booklet, calm exam hall | 4:3 | 1200×900 | TO COMMISSION |
| PW-05 | Pathway: Topic-Based Revision | Hand-drawn style map, index cards, pencil on a library table | 4:3 | 1200×900 | TO COMMISSION |
| PW-06 | Pathway: My Progress | Tablet showing abstract progress rings on a desk, tea cup, morning light | 4:3 | 1200×900 | TO COMMISSION |
| PW-07 | Pathway: Test Guide | Printed guidebook and passport-style navy folder on a desk | 4:3 | 1200×900 | TO COMMISSION |
| BK-01 | Book showcase (Jeremy Grant guide) | The real book cover photographed as a premium product still | 4:5 | 1200×1500 | OWNER SUPPLY (use real cover artwork) |
| COM-01 | Study community / journey section | Four diverse adults studying together in a library | 16:9 | 2400×1350 | SUPPLIED |
| CLOSE-01 | Homepage closing section | Quiet British high street or green at dawn: hopeful, welcoming, unhurried | 21:9 | 2400×1030 | TO COMMISSION |
| TG-01 | Test Guide page header | Test centre reception, calm and professional | 16:9 | 1920×1080 | TO COMMISSION |
| AB-01 | About & Contact header | Small team at work, editorial portrait style, authentic and warm | 16:9 | 1920×1080 | TO COMMISSION |
| OG-01 | Social sharing image (Open Graph) | Brand-led image with room for the wordmark | 1.91:1 | 1200×630 | TO COMMISSION |

## Subject library slots (4:3, 1200×900)

| ID | Card | Subject | Status |
|---|---|---|---|
| SUB-C1 | Chapter 1: Values and Principles | Community meeting or town-hall debate, respectful and diverse | TO COMMISSION |
| SUB-C2 | Chapter 2: What is the UK? | The four nations: a sweeping British landscape, no flags | TO COMMISSION |
| SUB-C3 | Chapter 3: Early Britain to the Stuarts | Roman wall and medieval abbey ruins in morning mist | TO COMMISSION |
| SUB-C4 | Chapter 4: Empire to Modern Britain | Victorian railway viaduct and industrial brick architecture | TO COMMISSION |
| SUB-C5 | Chapter 5: A Modern, Thriving Society | Everyday modern Britain: a lively farmers' market with diverse shoppers | TO COMMISSION |
| SUB-C6 | Chapter 6: Government and Democracy | Westminster Hall interior or a polling station with ballot box | TO COMMISSION |
| SUB-C7 | Chapter 7: The Law and Your Role | Courthouse exterior and scales detail | TO COMMISSION |
| SUB-T1 | Topic: Inventions & Innovations | Workshop with brass instruments, a steam engine model and blueprints | TO COMMISSION |
| SUB-T2 | Topic: The Four Nations | Aerial view of a coastal castle on a headland, green hills behind | TO COMMISSION |
| SUB-T3 | Topic: Writers, Artists & Musicians | Library desk with a quill, sheet music and a theatre in the background | TO COMMISSION |
| SUB-T4 | Topic: Sport & Olympics | Wimbledon-style grass court at dawn, empty, with a single racket | TO COMMISSION |
| SUB-T5 | Topic: Newcomers, Empire & Commonwealth | A harbour quayside with an ocean liner silhouette at dusk, respectful and documentary in tone | TO COMMISSION |
| SUB-T6 | Topic: Wars & Battles | Poppy field beside a stone memorial at sunrise | TO COMMISSION |
| SUB-T7 | Topic: Traditions, Faith & Festivals | Village green with a church, bunting-free, soft Christmas-market lights | TO COMMISSION |
| SUB-T8 | Topic: The Monarchy, Parliament & Voting | Palace gates and gilded railings in soft light, no people | TO COMMISSION |
| SUB-T9 | Topic: Law, Courts, Police & Your Rights | A quiet courtroom interior with oak panelling and empty benches | TO COMMISSION |
| SUB-T10 | Topic: Public Services, Work & Everyday Life | A bright hospital corridor with a nurse seen from behind | TO COMMISSION |

## Generation prompts

Prepend the **Look** paragraph above and append the **Negative prompt** to every prompt below.

### HERO-01 — Homepage hero (and OG fallback crop)

*16:9, 2400×1350.* Wide view of the Palace of Westminster and Elizabeth Tower across the River Thames at golden hour, warm light on the stonework, calm reflective water, Westminster Bridge arches at the right edge, a few autumn leaves framing the top left. Leave the upper-left sky and lower-left water quiet for headline overlay.

### PW-01 — Pathway: Study Centre

*4:3, 1200×900.* Close, composed still life on a mahogany desk: stacked leather-bound books with gilt tooling, a brass armillary sphere, an open antique illustrated book and a brass magnifying glass, a tall sash window behind showing a soft-focus view of Westminster.

### PW-02 — Pathway: Practice Tests

*4:3, 1200×900.* A woman in her thirties studying at a bright home desk, writing in a notebook with a laptop open, navy sweater, brass desk lamp and a houseplant, window light from the right, relaxed concentrated expression.

### PW-03 — Pathway: Knowledge Bank

*4:3, 1200×900.* A quiet British national-portrait-style gallery corridor with framed historical portraits out of focus, polished oak floor, warm gallery spotlights, a single visitor seen from behind in the middle distance. No readable plaques.

### PW-04 — Pathway: Timed Mock Examinations

*4:3, 1200×900.* Detail of a quiet examination hall: a brass-cased analogue desk clock and a pencil resting on a blank paper answer sheet on an oak desk, rows of desks softly out of focus behind, tall windows, even daylight. No readable text on the paper.

### PW-05 — Pathway: Topic-Based Revision

*4:3, 1200×900.* Overhead three-quarter view of a library table with an antique map of the British Isles, neat blank index cards, a sharpened pencil and a brass paperweight, soft window light. No readable text on cards.

### PW-06 — Pathway: My Progress

*4:3, 1200×900.* A tablet on a tidy desk displaying only abstract, text-free progress rings and bars in navy and gold, beside a navy-and-gold ceramic cup, morning window light, shallow depth of field.

### PW-07 — Pathway: Test Guide

*4:3, 1200×900.* A navy-covered guidebook with blank gilt-edged cover and a plain navy document folder on an oak desk, a pair of reading glasses, soft side light, subtle brass details. No text on covers.

### BK-01 — Book showcase (Jeremy Grant guide)

*4:5, 1200×1500.* Product still of the printed paperback standing on a dark oak surface, soft window light from the left, a brass bookend and an out-of-focus library behind. Replace the cover face with the real artwork in post; do not let AI render cover text.

### COM-01 — Study community / journey section

*16:9, 2400×1350.* Diverse group of adults studying together at a library table, laptops and notebooks, navy chairs and brass lamps, tall windows, warm collaborative mood.

### CLOSE-01 — Homepage closing section

*21:9, 2400×1030.* Cinematic wide view of a historic English market-town high street at early morning, soft gold light, a few people unhurriedly walking, a church tower in the distance. Leave the lower third calm for text.

### TG-01 — Test Guide page header

*16:9, 1920×1080.* A calm, modern UK test-centre reception area with a plain desk, neutral signage-free walls, a waiting chair, natural light. No logos or readable signs.

### AB-01 — About & Contact header

*16:9, 1920×1080.* Two or three colleagues reviewing printed pages at a large oak table in a bright office, candid mid-conversation, navy and brass details. No screens facing the camera.

### OG-01 — Social sharing image (Open Graph)

*1.91:1, 1200×630.* Parliament silhouette at dusk in navy tones with a subtle gold horizon glow, large clear space on the left for the wordmark added in post.

### SUB-C1 — Chapter 1: Values and Principles

*4:3, 1200×900.* A diverse group at a village-hall community meeting, one person speaking, others listening, warm wooden hall, notice boards blurred.

### SUB-C2 — Chapter 2: What is the UK?

*4:3, 1200×900.* A sweeping landscape of green hills meeting a coastline with a distant castle on a headland at soft sunrise, no people, no flags.

### SUB-C3 — Chapter 3: Early Britain to the Stuarts

*4:3, 1200×900.* Hadrian's Wall style Roman stone wall crossing misty green hills at dawn with a ruined medieval abbey arch in the foreground.

### SUB-C4 — Chapter 4: Empire to Modern Britain

*4:3, 1200×900.* A grand brick Victorian railway viaduct over a river valley in golden afternoon light, a steam-era train in the distance, no modern vehicles.

### SUB-C5 — Chapter 5: A Modern, Thriving Society

*4:3, 1200×900.* A bright, busy outdoor market in a British town, diverse shoppers and stallholders, fresh produce, natural daylight, candid.

### SUB-C6 — Chapter 6: Government and Democracy

*4:3, 1200×900.* A polling station in a school hall with a simple ballot box and booths, soft light, no identifiable people, no party colours.

### SUB-C7 — Chapter 7: The Law and Your Role

*4:3, 1200×900.* The stone exterior of a classic British crown court building in even light with a small bronze scales detail in sharp focus, no people.

### SUB-T1 — Topic: Inventions & Innovations

*4:3, 1200×900.* Workshop with brass instruments, a steam engine model and blueprints. Natural light, no readable text, no people unless stated.

### SUB-T2 — Topic: The Four Nations

*4:3, 1200×900.* Aerial view of a coastal castle on a headland, green hills behind. Natural light, no readable text, no people unless stated.

### SUB-T3 — Topic: Writers, Artists & Musicians

*4:3, 1200×900.* Library desk with a quill, sheet music and a theatre in the background. Natural light, no readable text, no people unless stated.

### SUB-T4 — Topic: Sport & Olympics

*4:3, 1200×900.* Wimbledon-style grass court at dawn, empty, with a single racket. Natural light, no readable text, no people unless stated.

### SUB-T5 — Topic: Newcomers, Empire & Commonwealth

*4:3, 1200×900.* A harbour quayside with an ocean liner silhouette at dusk, respectful and documentary in tone. Natural light, no readable text, no people unless stated.

### SUB-T6 — Topic: Wars & Battles

*4:3, 1200×900.* Poppy field beside a stone memorial at sunrise. Natural light, no readable text, no people unless stated.

### SUB-T7 — Topic: Traditions, Faith & Festivals

*4:3, 1200×900.* Village green with a church, bunting-free, soft Christmas-market lights. Natural light, no readable text, no people unless stated.

### SUB-T8 — Topic: The Monarchy, Parliament & Voting

*4:3, 1200×900.* Palace gates and gilded railings in soft light, no people. Natural light, no readable text, no people unless stated.

### SUB-T9 — Topic: Law, Courts, Police & Your Rights

*4:3, 1200×900.* A quiet courtroom interior with oak panelling and empty benches. Natural light, no readable text, no people unless stated.

### SUB-T10 — Topic: Public Services, Work & Everyday Life

*4:3, 1200×900.* A bright hospital corridor with a nurse seen from behind. Natural light, no readable text, no people unless stated.

## Priority

1. **P1 (needed for the homepage in Phase 3):** HERO-01, PW-01…PW-07, BK-01, COM-01, CLOSE-01, OG-01 — 4 of 12 already supplied.
2. **P2 (platform-wide, Phase 4):** SUB-C1…C7 replace the eight existing AI-generated chapter images.
3. **P3:** SUB-T1…T10, TG-01, AB-01.

Until P2 arrives the existing chapter images (`img-*.jpg`) stay in place; they conflict with the brief and are flagged for replacement.

## Review notes on the four supplied images

- HERO-01 (Parliament): strong. Check the small flag is acceptable; crop keeps headline space top-left.
- STY-01 (desk): one cropped Union flag at the right edge and a globe cut off. Crop to 4:3 around the books and open book for PW-01.
- COM-01 (library): good diversity and tone. Inspect hands and the laptop screen at full size before approving.
- HOME-01 (learner): the open book shows a small Union-flag illustration; it is acceptable but is the only flag use here, so avoid a second flag nearby.
- All four look AI-generated at full size in places (very smooth surfaces). Please confirm they meet your "photorealistic" bar before production use.