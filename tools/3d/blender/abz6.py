# Abzeichen-Entwurf Zeitalter 6 neben den fünf vorhandenen. python abz6.py <repo> <aus.png>
import sys,re,math
from playwright.sync_api import sync_playwright
import http.server,threading,functools
R,aus=sys.argv[1:3]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8177),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
P=lambda n,r1,r2,o=0:' '.join(f'{math.sin(o+i*math.pi/n)*(r2 if i%2 else r1):.1f},{-math.cos(o+i*math.pi/n)*(r2 if i%2 else r1):.1f}' for i in range(2*n))
D=lambda w:(lambda p:f'M{p(w-.27,19)} Q{p(w-.02,22)} {p(w+.30,28.5)} Q{p(w+.24,21)} {p(w+.24,19)} Z')(lambda a,r:f'{math.sin(a)*r:.1f},{-math.cos(a)*r:.1f}')
MOND=f'''<path d="{' '.join(D(i*math.pi*2/7) for i in range(7))}" fill="#2c1a20" stroke="#e8b04a" stroke-width="2" stroke-linejoin="round"/><circle r="19.5" fill="#2c1a20" stroke="#e8b04a" stroke-width="2.4"/><circle r="15.5" fill="#6e0a18"/><path d="M4,-15 A15.5,15.5 0 1 0 15,4 A13,13 0 0 1 4,-15 Z" fill="#ee2a30"/><circle cx="-8" cy="4" r="2.4" fill="#ff7a5a"/><circle cx="-3" cy="11" r="1.7" fill="#b8101e"/>'''
open('abz6.svg.txt','w').write(MOND)
H=f'''<body style="margin:0;background:#22344a"><link rel=stylesheet href="/style.css"><svg id=s width=1080 height=230 viewBox="0 0 1080 230"></svg><script type=module>
import {{abzeichen}} from "/dorf.js";let h="";for(let a=0;a<5;a++)h+=abzeichen(a,a*3+3,110+a*172,112,2.7);h+=`<g transform="translate(${{110+5*172}} 112) scale(2.7)">{MOND}<text y="7.5" text-anchor="middle" class="pz">18</text></g>`;document.querySelector('#s').innerHTML=h;document.title='ok'</script>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=230));g.route('**/x.html',lambda r:r.fulfill(content_type='text/html',body=H));g.goto('http://127.0.0.1:8177/x.html');g.wait_for_timeout(900);g.screenshot(path=aus);b.close()
