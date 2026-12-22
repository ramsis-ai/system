# Standbilder der Animation: python film.py breite höhe
import sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8130),functools.partial(Q,directory='/home/claude/demo'));threading.Thread(target=s.serve_forever,daemon=True).start()
W,H=int(sys.argv[1]),int(sys.argv[2])
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={"width":W,"height":H});E=[];g.on("pageerror",lambda e:E.append(str(e)));g.on("console",lambda m:m.type=="error" and E.append(m.text[:120]))
    g.goto("http://127.0.0.1:8130/index.html");g.wait_for_timeout(1500);g.screenshot(path="f0.png")
    g.evaluate("()=>{B.frame=()=>{};window.gehe=(t,d=1/40)=>{for(let i=0;i<t/d;i++)B.schritt(d)}}")
    n=1
    def klick():
        g.locator("#hoch").click();g.wait_for_function("B.akt",timeout=8000)
    klick()
    for t in(.3,.35,.3,.35,.35):g.evaluate("t=>gehe(t)",t);g.wait_for_timeout(60);g.screenshot(path=f"f{n}.png");n+=1
    g.evaluate("gehe(3)");g.wait_for_timeout(200)
    g.locator("[data-g=festung]").click();g.wait_for_timeout(300)
    for _ in range(3):klick();g.evaluate("gehe(4)");g.wait_for_timeout(200)
    g.screenshot(path="f6.png");klick();n=7
    for t in(1.2,.75,.45,.7,.5,.45,.5):g.evaluate("t=>gehe(t)",t);g.wait_for_timeout(250 if n>=11 else 60);g.screenshot(path=f"f{n}.png");n+=1
    g.evaluate("gehe(4)");g.wait_for_timeout(3600);klick();g.evaluate("gehe(8)");g.wait_for_timeout(3700);g.screenshot(path="f14.png");klick();g.evaluate("gehe(4.6)");g.wait_for_timeout(500);g.evaluate("gehe(.6)");g.screenshot(path="f15.png");print(g.inner_text("#name"),g.inner_text("#epoche"),E);b.close()
from PIL import Image
k=[Image.open(f"f{i}.png") for i in range(16)];w=300;h=w*H//W;c=Image.new("RGB",(8*w,2*h))
for i,x in enumerate(k):c.paste(x.convert("RGB").resize((w,h)),(i%8*w,i//8*h))
c.save("film.png")
