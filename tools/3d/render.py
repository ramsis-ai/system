import sys,time,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8199),functools.partial(Q,directory='/home/claude/d3'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"]);g=b.new_page(viewport={"width":1500,"height":1000});g.on("pageerror",lambda e:print("ERR",e));g.on("console",lambda m:print(m.text[:200]) if m.type=="error" else 0)
    t=time.time();g.goto("http://127.0.0.1:8199/scene.html?n="+sys.argv[1],wait_until="commit");g.wait_for_function("window.done",timeout=500000);print(time.time()-t);g.locator("#o").screenshot(path=sys.argv[2],timeout=120000);b.close()
