"""Generates the Phase 2 static pages that share the new design-system shell.
Run from the repo root:  python3 tools/build_pages.py"""
import json
HEAD='''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://www.youruklifetest.co.uk/{slug}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#F2EFE8">
<script>(function(){{try{{var k='yukhd.theme.v1',p=localStorage.getItem(k),e=document.documentElement,d=p==='dark'||(p!=='light'&&matchMedia('(prefers-color-scheme: dark)').matches);e.setAttribute('data-theme',d?'dark':'light');e.setAttribute('data-theme-pref',p==='dark'||p==='light'?p:'system');e.style.colorScheme=d?'dark':'light';var m=document.querySelector('meta[name="theme-color"]');if(m)m.setAttribute('content',d?'#0B1830':'#F2EFE8')}}catch(x){{}}}})()</script>
<link rel="preload" href="/fonts/Inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/PlayfairDisplay-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/yukhd.css">
{extra_head}</head>
<body>
'''
TOGGLE='''<div class="theme-toggle" role="group" aria-label="Appearance">
        <button type="button" data-theme-set="light" aria-pressed="false" aria-label="Light appearance" title="Light"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg></button>
        <button type="button" data-theme-set="system" aria-pressed="true" aria-label="Match my device" title="System"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 3v18"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg></button>
        <button type="button" data-theme-set="dark" aria-pressed="false" aria-label="Dark appearance" title="Dark"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg></button>
      </div>'''
HEADER='''<a class="skip-link" href="#main">Skip to main content</a>
<header class="nav">
  <div class="wrap nav-inner">
    <a class="brand" href="/"><span class="mark" aria-hidden="true">UK</span><span class="lockup"><span class="wordmark">Your UK Life Test</span><span class="descriptor">Study Centre</span></span></a>
    <nav class="nav-links" id="navlinks" aria-label="Main">
      <a href="/">Home</a><a href="/#study">Study Centre</a><a href="/#tests">Practice Tests</a><a href="/#people">Knowledge Bank</a><a href="/test-guide">Test Guide</a><a href="/faq">FAQ</a><a href="/#dashboard">My Progress</a>
    </nav>
    <div class="nav-tools">
      '''+TOGGLE+'''
      <button class="navtoggle" id="navtoggle" aria-label="Open menu" aria-expanded="false" aria-controls="navlinks">☰</button>
    </div>
  </div>
</header>
'''
def li(h,t): return f'<li><a href="{h}">{t}</a></li>'
FOOTER='''<footer class="foot on-deep">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="/"><span class="mark" aria-hidden="true">UK</span><span class="lockup"><span class="wordmark">Your UK Life Test</span><span class="descriptor">Study Centre</span></span></a>
        <p class="slogan">Learn Today. Belong Tomorrow.</p>
        <p style="font-size:.85rem;margin-top:.75rem;max-width:34ch">Free, independent Life in the UK Test preparation. No account. No paywall.</p>
      </div>
      <nav aria-label="Practise and revise"><h4>Practise</h4><ul>'''+''.join(li(*x) for x in [('/mock-test','Mock Test'),('/test-revision','Test Revision'),('/questions-and-answers','Questions &amp; Answers'),('/history-questions','History Questions'),('/government-questions','Government Questions')])+'''</ul></nav>
      <nav aria-label="Learn"><h4>Learn</h4><ul>'''+''.join(li(*x) for x in [('/study-guide','Study Guide'),('/test-guide','Test Guide'),('/what-the-test-covers','What the Test Covers'),('/faq','FAQ'),('/book','The Book')])+'''</ul></nav>
      <nav aria-label="Study notes by chapter"><h4>Study notes by chapter</h4><ul>'''+''.join(li(*x) for x in [('/study-values-and-principles','The Values and Principles of the UK'),('/study-what-is-the-uk','What is the UK?'),('/study-early-britain','Early Britain to the Stuarts'),('/study-empire-to-modern-britain','The Empire to Modern Britain'),('/study-modern-thriving-society','A Modern, Thriving Society'),('/study-government-and-democracy','Government and Democracy'),('/study-law-and-your-role','The Law and Your Role')])+'''</ul></nav>
    </div>
    <nav class="legal" aria-label="Legal and information">
      <a href="/privacy-policy">Privacy Policy</a><a href="/#cookies">Cookie Policy</a><a href="/terms">Terms and Conditions</a><a href="/editorial-policy">Editorial Policy</a><a href="/contact">About &amp; Contact</a>
    </nav>
    <p class="disclaim">Your UK Life Test is an independent revision resource produced by Risten Global Ltd. It is not affiliated with, endorsed by, or connected to the UK Home Office or any government body, and these practice questions are not the official Life in the UK Test.</p>
  </div>
</footer>
<script>document.getElementById('navtoggle').addEventListener('click',function(){var n=document.getElementById('navlinks'),o=n.classList.toggle('open');this.setAttribute('aria-expanded',o);this.textContent=o?'\\u2715':'\\u2630'})</script>
<script src="/assets/js/theme.js" defer></script>
</body>
</html>
'''
def page(slug,title,desc,body,robots='index,follow',extra_head=''):
    return HEAD.format(title=title,desc=desc,slug=slug,robots=robots,extra_head=extra_head)+HEADER+'<main id="main" tabindex="-1">\n'+body+'\n</main>\n'+FOOTER

# ---------------- Terms ----------------
terms_body='''<div class="page"><div class="narrow">
  <p class="chapter-row"><span class="num">Legal</span></p>
  <h1 style="font-size:var(--fs-3xl)" class="mt1">Terms and Conditions</h1>
  <p class="muted mt2"><strong>Effective:</strong> 26 December 2026 &nbsp;·&nbsp; <strong>Last updated:</strong> 26 December 2026</p>
  <div class="note" style="text-align:left">
    <p><strong>Who runs this site.</strong> Your UK Life Test (Study Centre) is operated by Risten Global Ltd, a company registered in the United Kingdom. It is an independent educational resource. It is not affiliated with, endorsed by or connected to the UK Home Office or any government body, and it is not the official Life in the UK Test or an examination provider.</p>
  </div>
  <div class="prose mt4">
    <p><strong>1. Independent resource.</strong> This is an independent revision tool produced by Risten Global Ltd. It is not affiliated with, endorsed by or connected to the UK Home Office or any government body, and it is not the official Life in the UK Test.</p>
    <p class="mt2"><strong>2. No guarantee.</strong> Questions and explanations are original educational content written for revision. They are not official government wording and may not match the content or difficulty of the real examination. We cannot guarantee that using this site will result in passing the official test.</p>
    <p class="mt2"><strong>3. Accuracy.</strong> We aim for accuracy but you should always check current official guidance for anything that affects a real application.</p>
    <p class="mt2"><strong>4. Acceptable use.</strong> Please don’t scrape, republish or resell the question content.</p>
    <p class="mt2"><strong>5. Changes.</strong> These terms may be updated from time to time.</p>
  </div>
  <h2 style="font-size:var(--fs-xl)" class="mt6">Related information</h2>
  <ul class="mt2" style="padding-left:1.2rem;line-height:1.9">
    <li><a href="/privacy-policy">Privacy Policy</a></li><li><a href="/#cookies">Cookie Policy</a></li><li><a href="/editorial-policy">Editorial Policy</a></li><li><a href="/contact">About &amp; Contact</a></li>
  </ul>
</div></div>'''
open('terms.html','w',encoding='utf-8').write(page('terms','Terms and Conditions | Your UK Life Test','The terms for using Your UK Life Test, an independent, free Life in the UK Test revision resource operated by Risten Global Ltd.',terms_body))

# ---------------- Design system showcase ----------------
sw=[('Surfaces',[('--bg','Page'),('--surface','Card'),('--surface-2','Raised / band'),('--surface-3','Pressed / answered')]),
('Text and lines',[('--text','Text'),('--text-2','Secondary text'),('--text-3','Tertiary (large/UI only)'),('--border','Border'),('--border-strong','Control border')]),
('Accent and ink',[('--accent','Heritage gold (fill)'),('--accent-ink','Gold text'),('--accent-wash','Gold wash'),('--ink','Ink (selected)'),('--on-ink','On ink')]),
('Semantic',[('--success','Success fill'),('--success-ink','Success text'),('--success-wash','Success wash'),('--error','Error fill'),('--error-ink','Error text'),('--error-wash','Error wash')]),
('Always-deep surfaces',[('--deep','Hero / footer'),('--deep-2','Deep raised'),('--on-deep','On deep'),('--on-deep-2','On deep, secondary'),('--deep-accent','Gold on deep')])]
swh=''.join(f'<h3 class="mt4" style="font-size:.8rem;letter-spacing:.1em;text-transform:uppercase;color:var(--text-2)">{g}</h3><div class="grid mt2" style="grid-template-columns:repeat(auto-fill,minmax(150px,1fr))">'+''.join(f'<div><div style="height:56px;border-radius:var(--radius-sm);background:var({v});border:1px solid var(--border-strong)"></div><p style="font-size:.78rem;font-weight:600;margin-top:.35rem">{n}</p><p class="muted" style="font-size:.72rem"><code>{v}</code></p></div>' for v,n in items)+'</div>' for g,items in sw)
ds_body=f'''<div class="page"><div class="wrap">
<p class="num chapter-row"><span class="num">Design system · Phase 2 · not for indexing</span></p>
<h1 style="font-size:var(--fs-3xl)" class="mt1">Your UK Life Test design system</h1>
<p class="muted mt2" style="max-width:62ch">Tokens, type, components and states, rendered with the live stylesheet. Use the switch in the header to compare Light, Dark and System.</p>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Colour tokens</h2>{swh}

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Typography</h2>
<div class="card mt3">
  <p class="muted">Playfair Display — headlines and hero statements</p>
  <p style="font-family:var(--font-display);font-weight:700;font-size:var(--fs-hero);line-height:1.1">Your Future in Britain</p>
  <p style="font-family:var(--font-display);font-weight:600;font-size:var(--fs-2xl)" class="mt2">Section heading in Playfair 600</p>
  <hr style="border:none;border-top:1px solid var(--border);margin:1.25rem 0">
  <p class="muted">Inter — interface, navigation, questions, forms</p>
  <p style="font-weight:600;font-size:1.15rem" class="mt1">Which of the following is one of the fundamental principles of British life?</p>
  <p class="mt1">Body 16/1.6 — The test has 24 questions, lasts 45 minutes and needs 18 correct answers (75%).</p>
  <hr style="border:none;border-top:1px solid var(--border);margin:1.25rem 0">
  <p class="muted">Lora — selected long-form editorial and lessons (<code>.prose</code>)</p>
  <p class="prose mt1">The Act of Union of 1707 joined England and Scotland into the Kingdom of Great Britain under Queen Anne, who reigned from 1702 to 1714.</p>
</div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Buttons</h2>
<div class="row mt3" style="justify-content:flex-start">
  <button class="btn btn-primary">Start Free Mock Test</button><button class="btn btn-secondary">Secondary</button><button class="btn btn-outline">Outline</button><button class="btn btn-primary btn-sm">Small</button><button class="btn btn-primary" disabled>Disabled</button>
</div>
<div class="hero mt3" style="border-radius:var(--radius-lg);padding:2rem 1rem"><div class="row"><button class="btn btn-primary">On deep: primary</button><button class="btn btn-outline-light">On deep: outline</button></div></div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Answer states</h2>
<div class="answers mt3" style="max-width:640px">
  <button class="ans"><span class="letter">A</span><span class="txt">Default</span></button>
  <button class="ans sel"><span class="letter">B</span><span class="txt">Selected</span></button>
  <button class="ans correct" disabled><span class="letter">C</span><span class="txt">Correct answer</span><span class="badge-ico ok">✓ Correct</span></button>
  <button class="ans wrong" disabled><span class="letter">D</span><span class="txt">Your incorrect answer</span><span class="badge-ico no">✕ Incorrect</span></button>
</div>
<div class="row mt3" style="justify-content:flex-start"><span class="timer">⏱ 44:12</span><span class="timer warn">⏱ 04:58</span><span class="timer crit">⏱ 00:41</span><span class="verdict pass">✓ Passed</span><span class="verdict fail">Keep practising</span></div>
<div class="qgrid mt3" style="max-width:300px"><button class="answered">1</button><button class="flagged">2</button><button class="current">3</button><button>4</button><button>5</button><button>6</button></div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Cards, callouts, progress</h2>
<div class="grid grid-3 mt3">
  <div class="card clickable"><div class="icon">◈</div><h3>Study Centre</h3><p>Full written lessons on each topic, with key terms and memory aids.</p></div>
  <div class="card"><p class="chapter-row"><span class="num">Chapter 3</span><span class="count">42 questions</span></p><h3 style="margin-top:.4rem">Early Britain to the Stuarts</h3><div class="bar"><i style="width:68%"></i></div></div>
  <div class="note" style="margin:0;text-align:left"><strong>Remember it like this.</strong> 34 breaks, 03 joins, 07 unites.</div>
</div>
<div class="explain mt3"><p class="meta">Your answer: <strong>B</strong> · Correct answer: <strong>C</strong></p><p class="why">Explanation text sits on a raised surface and stays above 4.5:1 in both appearances.</p></div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Form controls</h2>
<div class="grid grid-2 mt3" style="max-width:720px">
  <div class="field"><label for="f1">Email address</label><input class="input" id="f1" type="email" placeholder="you@example.com"><span class="hint">We never share it.</span></div>
  <div class="field invalid"><label for="f2">Message</label><input class="input" id="f2" aria-invalid="true" value="Too short"><span class="errmsg">Please add a little more detail.</span></div>
</div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Table</h2>
<div style="overflow-x:auto" class="mt3"><table class="tbl"><tr><th>Tempting answer</th><th>The truth</th></tr><tr><td>The Union was 1603</td><td>1603 joined the crowns; the Act of Union was 1707</td></tr><tr><td>Anne reigned to 1707</td><td>Anne reigned 1702–1714</td></tr></table></div>

<h2 class="mt6" style="font-size:var(--fs-2xl);text-align:left">Image frames</h2>
<p class="muted mt2">Each frame reserves its aspect ratio, so images can never shift the layout. Placeholders show the manifest slot ID.</p>
<div class="grid grid-3 mt3">
  <div class="media media--card is-placeholder" data-slot="PW-01 · 4:3 card"></div>
  <div class="media media--tall is-placeholder" data-slot="BK-01 · 4:5 portrait"></div>
  <figure class="media media--card"><img src="/images/community-library-640.webp" alt="Learners studying together in a library" width="640" height="360" loading="lazy"><figcaption>Supplied asset · COM-01</figcaption></figure>
</div>
</div></div>'''
open('design-system.html','w',encoding='utf-8').write(page('design-system','Design system | Your UK Life Test','Internal design-system reference.',ds_body,robots='noindex,nofollow'))

# ---------------- Homepage direction ----------------
def img(n,alt,cls='media media--hero',eager=False):
    return f'<figure class="{cls}"><img src="/images/{n}-1600.webp" srcset="/images/{n}-640.webp 640w, /images/{n}-960.webp 960w, /images/{n}-1600.webp 1600w" sizes="(max-width:1100px) 100vw, 1100px" alt="{alt}" width="1600" height="900" {"fetchpriority=high" if eager else "loading=lazy"} decoding="async"></figure>'
paths=[('PW-01','Study Centre','Full written lessons on every topic.','/#study'),('PW-02','Practice Tests','30 mock tests and quick practice sessions.','/#tests'),('PW-03','Knowledge Bank','People, places and events that keep coming up.','/#people'),('PW-04','Timed Mock Examinations','24 questions, 45 minutes, 18 to pass.','/mock-test'),('PW-05','Topic-Based Revision','Ten topic lessons with targeted questions.','/study-guide'),('PW-06','My Progress','See your weak areas, saved on your device only.','/#dashboard'),('PW-07','Test Guide','How the real test works, step by step.','/test-guide')]
pw=''.join(f'<a class="card clickable" href="{h}" style="text-decoration:none;padding:0;overflow:hidden"><div class="media media--card is-placeholder" data-slot="{i} · 4:3" style="border-radius:0"></div><div style="padding:1.1rem 1.25rem 1.3rem"><h3 style="margin:0">{t}</h3><p>{d}</p></div></a>' for i,t,d,h in paths)
hd_body=f'''<section class="hero" style="padding:4rem 0 3rem">
<div class="wrap" style="display:grid;gap:2.5rem;align-items:center;text-align:left" >
  <div style="max-width:720px"><span class="eyebrow">Free · Independent · No account</span>
  <h1 style="margin-left:0;max-width:14ch">Your Future in Britain Starts Here.</h1>
  <p class="lede" style="margin-left:0">Premium preparation for the Life in the UK Test: a Study Centre, 904 practice questions and realistic timed mock examinations. Free at the point of learning.</p>
  <div class="hero-cta" style="justify-content:flex-start"><a class="btn btn-primary btn-lg" href="/#tests">Start Free Mock Test</a><a class="btn btn-outline-light btn-lg" href="/#study">Explore the Study Centre</a></div></div>
  {img('hero-parliament','The Houses of Parliament and Elizabeth Tower beside the River Thames at sunset','media media--hero',True)}
</div></section>
<section class="section"><div class="wrap"><p class="num center" style="font-size:.7rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--accent-ink)">The official test at a glance</p>
<dl class="stats" style="border:none;max-width:860px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));color:var(--text)"><div><dd style="color:var(--accent-ink)">24</dd><dt style="color:var(--text-2)">questions</dt></div><div><dd style="color:var(--accent-ink)">45</dd><dt style="color:var(--text-2)">minutes</dt></div><div><dd style="color:var(--accent-ink)">75%</dd><dt style="color:var(--text-2)">pass mark</dt></div><div><dd style="color:var(--accent-ink)">18</dd><dt style="color:var(--text-2)">correct answers</dt></div></dl>
<p class="muted center mt2" style="max-width:62ch;margin-inline:auto">These are the official test requirements. Our practice questions, lessons and mock exams are an independent resource, not the official test.</p></div></section>
<section class="section band"><div class="wrap"><h2>Seven ways to prepare</h2><div class="grid grid-3 mt4">{pw}</div></div></section>
<section class="section"><div class="wrap"><h2>Learn → Practise → Test → Review → Improve</h2>
<div class="grid mt4" style="grid-template-columns:repeat(auto-fit,minmax(170px,1fr))">'''+''.join(f'<div class="card" style="text-align:center"><p style="font-family:var(--font-display);font-size:2rem;color:var(--accent-ink);font-weight:700">{n}</p><h3 style="margin:0">{t}</h3><p>{d}</p></div>' for n,t,d in [(1,'Learn','Read the lesson'),(2,'Practise','Topic questions'),(3,'Test','Timed mock exam'),(4,'Review','Every answer explained'),(5,'Improve','Retry what you missed')])+f'''</div></div></section>
<section class="section band"><div class="wrap" style="display:grid;gap:2rem;align-items:center;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
  <div class="media media--tall is-placeholder" data-slot="BK-01 · 4:5 · book showcase" style="max-width:340px"></div>
  <div><p class="num" style="font-size:.7rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--accent-ink)">The companion guide</p><h2 style="text-align:left;font-size:var(--fs-2xl)" class="mt1">Life in the UK Test Guide by Jeremy Grant</h2><p class="prose mt2">A strategic study system for passing with confidence, with practice questions and two mock examinations.</p><a class="btn btn-secondary mt3" href="/book">Find out more</a></div></div></section>
<section class="section"><div class="wrap" style="display:grid;gap:2rem;align-items:center;grid-template-columns:repeat(auto-fit,minmax(280px,1fr))">
  {img('community-library','Learners studying together in a library','media media--hero')}
  <div><h2 style="text-align:left;font-size:var(--fs-2xl)">Study at your own pace, together or alone</h2><p class="prose mt2">Everything works without an account. Your progress and weak areas are saved on your device only, and nothing is sent to a server.</p></div></div></section>
<section class="hero" style="padding:4rem 0"><div class="wrap"><h2 style="font-size:var(--fs-3xl);color:var(--on-deep);max-width:20ch;margin:0 auto">Your Future in Britain Deserves Proper Preparation.</h2><p class="slogan" style="font-family:var(--font-display);color:var(--deep-accent);font-size:1.3rem;margin-top:1rem">Learn Today. Belong Tomorrow.</p><div class="hero-cta"><a class="btn btn-primary btn-lg" href="/#tests">Start Free Mock Test</a></div></div></section>'''
open('homepage-direction.html','w',encoding='utf-8').write(page('homepage-direction','Homepage direction | Your UK Life Test','Internal Phase 2 homepage visual direction preview.',hd_body,robots='noindex,nofollow'))
print('built')
