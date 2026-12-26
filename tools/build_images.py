"""Build responsive WebP/AVIF derivatives from design/masters (never modifies masters).
Metadata is not carried over (Pillow drops EXIF/XMP/PNG text chunks on save). No upscaling."""
import os,json,sys
from PIL import Image
M='design/masters/'; O='images/'
WIDTHS=[480,768,1200]
LIVE=['knowledge-bank','timed-mock-examinations','topic-based-revision','my-progress',
      'chapter-01-uk-values','chapter-03-early-britain','chapter-04-modern-britain',
      'chapter-05-british-society','chapter-06-government-democracy',
      'community-library','learner-home-study']
HELD=['chapter-02-united-kingdom','chapter-07-law-and-responsibilities','test-guide']  # flagged: not published
out={}
for n in LIVE:
    src=Image.open(f'{M}{n}.png').convert('RGB')
    for w in WIDTHS:
        if w>src.width: continue
        h=round(src.height*w/src.width); im=src.resize((w,h),Image.LANCZOS)
        for ext,kw in (('webp',dict(quality=82,method=6)),('avif',dict(quality=57,speed=6))):
            p=f'{O}{n}-{w}.{ext}'; im.save(p,**kw); out[p]=os.path.getsize(p)
    out[f'MASTER {n}']=os.path.getsize(f'{M}{n}.png')
json.dump(out,open('/tmp/img_sizes.json','w'),indent=1)
for k,v in out.items():
    if not k.startswith('MASTER') and k.endswith('-1200.webp') or k.endswith('-1200.avif') or k.endswith('-480.webp'): print(k,round(v/1024),'KB')
