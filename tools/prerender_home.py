"""Injects the static, crawlable home hero + exam strip into index.html so the
first paint (and LCP) does not wait for the app script. Re-run after any change to
homeHero(), examStrip(), Q or SETS:   python3 tools/prerender_home.py"""
import re,threading,http.server,socketserver,functools,os
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
class S(socketserver.TCPServer): allow_reuse_address=True
srv=S(('127.0.0.1',8095),functools.partial(H,directory=ROOT)); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(); pg.goto('http://127.0.0.1:8095/index.html'); pg.wait_for_timeout(600)
    html=pg.evaluate("homeHero()+examStrip()"); b.close()
html=re.sub(r'\s*onclick="[^"]*"','',html)   # static copy: plain links work without JS
f=os.path.join(ROOT,'index.html'); s=open(f,encoding='utf-8').read()
new='<!--prerender:start--><div class="prerender">'+html+'</div><!--prerender:end-->'
s2=re.sub(r'<!--prerender:start-->.*?<!--prerender:end-->',lambda m:new,s,flags=re.S)
open(f,'w',encoding='utf-8').write(s2); print('prerendered',len(html),'chars')
