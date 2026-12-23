# Standbilder der Ausbau-Animation: python anim.py <ausgabe-prefix> <gebäude> <stufe> [sprung]
import sys,threading,http.server,functools
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8124),functools.partial(Q,directory='/home/claude/system'));threading.Thread(target=srv.serve_forever,daemon=True).start()
pre,geb,st=sys.argv[1],sys.argv[2],int(sys.argv[3])
G={"laptop":(1440,900,1),"ipad":(1180,820,2),"ipadhoch":(820,1180,2),"handy":(390,844,3)}
nur=sys.argv[4].split(",") if len(sys.argv)>4 else list(G)
ZT=[float(x) for x in sys.argv[5].split(",")] if len(sys.argv)>5 else [.2,.8,1.2,1.75,2.0,2.4,3.2]
with sync_playwright() as p:
    b=p.chromium.launch()
    for n in nur:
        w,h,d=G[n];c=b.new_context(viewport={"width":w,"height":h},device_scale_factor=d);g=c.new_page();g.on("pageerror",lambda e:print("ERR",e));g.on("console",lambda m:m.type=="error" and print("C",m.text))
        g.route("**/leer.html",lambda r:r.fulfill(content_type="text/html",body="<body style='margin:0;background:#4f8f2c;overflow:hidden'><canvas style='position:fixed;inset:0;width:100%;height:100%'></canvas><script src='aufstieg.js'></script>"))
        g.goto("http://127.0.0.1:8124/leer.html")
        g.evaluate("""async([geb,st])=>{const L=u=>new Promise(o=>{const i=new Image;i.onload=()=>o(i);i.onerror=()=>o(null);i.src=u});const raf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;
          const B=window.B=new Buehne(document.querySelector('canvas'));B.aus=true;B.geb=geb;B.umwelt={wild:await L('img/wild/buehne.webp')};B.leute.wild=await Promise.all([0,1,2,3].map(i=>L(`img/wild/leute_${i}.webp`)));const H=async n=>await L(`img/wild/hd/${n}.webp`)||await L(`img/wild/${n}.webp`),F=(await import('/dorf.js')).FEUER.wild;B.feuer=F[geb+'_'+st]||[];B.beimLanden=()=>{B.feuer=F[geb+'_'+(st+1)]||[]};B.zeige(await H(geb+'_'+st),'wild');B.mass();window.N=await H(geb+'_'+(st+1));
          for(let i=0;i<70;i++)B.schritt(1/60);window.fertig=0;B.stufe(N).then(()=>fertig=1);window.T=0}""",[geb,st])
        for z in ZT:
            ms=g.evaluate("(z)=>{const t0=performance.now();let k=0;while(T<z){B.schritt(1/60);T+=1/60;k++}return k?(performance.now()-t0)/k:0}",z)
            g.screenshot(path=f"{pre}_{n}_{z}.jpg",type="jpeg",quality=80);print(n,z,"ms/Bild %.1f"%ms)
        c.close()
    b.close()
