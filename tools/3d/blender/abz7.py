# Abzeichen-Entwurf Zeitalter 7 neben den fünf vorhandenen. python abz7.py <repo> <aus.png>
import sys,re,math
from playwright.sync_api import sync_playwright
import http.server,threading,functools
R,aus=sys.argv[1:3]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8177),functools.partial(Q,directory=R));threading.Thread(target=srv.serve_forever,daemon=True).start()
P=lambda n,r1,r2,o=0:' '.join(f'{math.sin(o+i*math.pi/n)*(r2 if i%2 else r1):.1f},{-math.cos(o+i*math.pi/n)*(r2 if i%2 else r1):.1f}' for i in range(2*n))
MOND=f'''<path d="M-3,-17 Q-13,-26 -3,-37 Q-3,-30 3,-28 Q6,-32 4,-36 Q15,-27 6,-17 Z" fill="#5affac" stroke="#0a4a34" stroke-width="2" stroke-linejoin="round"/><path d="M-20,20 V-1 Q-20,-20 0,-20 Q20,-20 20,-1 V20 L11,24 V9 H4 V24 H-4 V9 H-11 V24 Z" fill="#5d6a6b" stroke="#12201e" stroke-width="3" stroke-linejoin="round"/><path d="M-15.5,-2 Q-15,-15.5 0,-15.5 Q15,-15.5 15.5,-2 Z" fill="#8fa3a0"/><path d="M-20,-1 H20" stroke="#7affc0" stroke-width="2.4"/>'''
open('abz7.svg.txt','w').write(MOND)
H=f'''<body style="margin:0;background:#22344a"><link rel=stylesheet href="/style.css"><svg id=s width=1080 height=230 viewBox="0 0 1080 230"></svg><script type=module>
import {{abzeichen}} from "/dorf.js";let h="";for(let a=0;a<5;a++)h+=abzeichen(a,a*3+3,110+a*172,112,2.7);h+=`<g transform="translate(${{110+5*172}} 112) scale(2.7)">{MOND}<text y="7.5" text-anchor="middle" class="pz">21</text></g>`;document.querySelector('#s').innerHTML=h;document.title='ok'</script>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=230));g.route('**/x.html',lambda r:r.fulfill(content_type='text/html',body=H));g.goto('http://127.0.0.1:8177/x.html');g.wait_for_timeout(900);g.screenshot(path=aus);b.close()
