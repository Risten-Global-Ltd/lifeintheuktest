"""One-off Phase 4 migration of static pages to the shared design-system shell.
Keeps every page's content, head metadata and JSON-LD; replaces inline CSS, header and footer."""
import glob,re,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
src=open('tools/build_pages.py',encoding='utf-8').read(); src=src[:src.find('def page(')]
ns={}; exec(src,ns)
HEADER,FOOTER=ns['HEADER'],ns['FOOTER']
THEME=re.search(r"<script>\(function\(\)\{\{try.*?</script>",ns['HEAD'],re.S).group(0).replace('{{','{').replace('}}','}')
HEADLINKS='<meta name="theme-color" content="#F2EFE8">\n'+THEME+'''
<link rel="preload" href="/fonts/Inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/PlayfairDisplay-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/yukhd.css">
<link rel="stylesheet" href="/assets/css/static.css">
'''
SKIP={'index.html','terms.html','design-system.html','homepage-direction.html','google7ff9b83761b3025d.html'}
n=0
for f in sorted(glob.glob('*.html')):
    if f in SKIP: continue
    s=open(f,encoding='utf-8').read()
    assert s.count('<style>')==1 and s.count('<header>')==1 and s.count('<footer>')==1,f
    s=re.sub(r'<style>.*?</style>',lambda m:HEADLINKS.rstrip('\n'),s,count=1,flags=re.S)
    s=re.sub(r'<header>.*?</header>',lambda m:HEADER.rstrip('\n'),s,count=1,flags=re.S)
    # title band
    if '<div class="hero">' in s: s=s.replace('<div class="hero">','<div class="page-hero">',1)
    else:  # editorial policy: lift h1 + first paragraph into a band
        m=re.search(r'<main><div class="wrap">\s*(<h1>.*?</h1>)\s*(<p>.*?</p>)',s,re.S)
        s=s.replace(m.group(0),'<div class="page-hero"><div class="wrap">'+m.group(1)+m.group(2)+'</div></div>\n\n<main><div class="wrap">',1)
    s=s.replace('<main>','<main id="main" tabindex="-1" class="static">',1)
    s=re.sub(r'<footer>.*?</footer>\s*</body>',lambda m:FOOTER.replace('</body>','').rstrip('\n')+'\n</body>',s,count=1,flags=re.S)
    s=s.replace('border:1px solid #D5DCEA','border:1px solid var(--border)').replace('background:#EEF1F7','background:var(--surface-2)').replace('color:#5573AB','color:var(--text-2)')
    assert '<html' in s and s.rstrip().endswith('</html>'),f
    open(f,'w',encoding='utf-8').write(s); n+=1
print(n,'pages migrated')
