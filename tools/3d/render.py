import sys,time,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
s=http.server.ThreadingHTTPServer(('127.0.0.1',8199),functools.partial(Q,directory='/home/claude/d3'));threading.Thread(target=s.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
    for a in sys.argv[2:]:
        g=b.new_page(viewport={"width":1080,"height":1350});g.on("pageerror",lambda e:print(a,"ERR",e));t=time.time();g.goto(f"http://127.0.0.1:8199/alle.html?s={a}&n={sys.argv[1]}",wait_until="commit");g.wait_for_function("window.done",timeout=120000 if int(sys.argv[1])<10 else 500000);print(a,round(time.time()-t));g.locator("#o").screenshot(path=a+".png",timeout=120000);g.close()
    b.close()
