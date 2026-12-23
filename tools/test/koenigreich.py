# Königreich in der App: Sprung am Rathaus, Dorf Tag/Nacht, Ausbau, Handy. python kr.py
src=open('/home/claude/tk/e2e.py').read();pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);D0["log"]=[{"id":"Q%d"%i,"d":"2026-12-%02d"%(1+i%20),"a":["Lernblock (30 Min)","Krafttraining","Mundart (10 Min)"][i%3],"n":2} for i in range(150)]
D0["inv"]={"essenz":5,"deko":["Deko: Laterne","Deko: Kirschbaum"],"pets":["p_wolf"]};D0["equip"]={"pet":"p_wolf"}
G="rathaus bib oper halle arena dojo schatz farm brunnen bank radio kino festung".split();D0["ui"]={"dorf":{"k":0,"a":0,"st":{i:4 for i in G}}}
S={"doc":{"data":json.dumps(D0)''')
exec(pre+'''
    def seite(zeit,w,h,dpr=1.5,**k):
        c=b.new_context(viewport={"width":w,"height":h},locale="de-DE",timezone_id="Europe/Zurich",device_scale_factor=dpr,service_workers="block",**k);c.expose_function("st",st)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        c.add_init_script("(()=>{const D=Date,o=D.parse('%s')-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}})()"%zeit)
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("response",lambda r:r.status>=400 and errs.append(r.url));g.goto("http://127.0.0.1:8125/index.html");g.wait_for_timeout(2500);return g
    O="/home/claude/tk/"
    g=seite("2026-12-23T11:00:00+01:00",1300,1000);g.locator("#village").screenshot(path=O+"w_tag.png");print(g.inner_text("#baseInfo"))
    print(g.evaluate("[...document.querySelectorAll(\\"#village [data-bau]\\")].map(e=>e.dataset.bau).join()"),g.locator("#village image").count())
    g.evaluate("document.querySelector('#village [data-bau^=\\\\'zeit:\\\\']').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_selector("#bau.lauf");
    for i in range(7):g.wait_for_timeout(1000);g.screenshot(path=O+"s%d.jpg"%i,type="jpeg",quality=80)
    g.wait_for_selector("#bau:not(.lauf)",timeout=90000);g.wait_for_timeout(700);g.screenshot(path=O+"s7.jpg",type="jpeg",quality=80);d=data();print(d["ui"]["dorf"]);assert d["ui"]["dorf"]["a"]==1
    print("weiter:",g.inner_text("#bauM"));g.click("#bauM");g.wait_for_selector("#bau.lauf");g.wait_for_selector("#bau:not(.lauf)",timeout=90000);g.screenshot(path=O+"s8.jpg",type="jpeg",quality=80);g.click("#bauX");g.wait_for_timeout(900);g.locator("#village").screenshot(path=O+"k_tag1.png");print(g.inner_text("#baseInfo"),data()["ui"]["dorf"])
    for n,st_ in((3,3),(5,5)):
        d=data();d["ui"]["dorf"]={"k":0,"a":1,"st":{i:st_ for i in G}};S["doc"]["data"]=json.dumps(d);S["ver"]+=1;g.wait_for_timeout(1500);g.locator("#village").screenshot(path=O+"k_tag%d.png"%n)
    m=seite("2026-12-23T22:00:00+01:00",390,844,3,has_touch=True,is_mobile=True);m.evaluate("document.querySelector('#base').scrollIntoView()");m.wait_for_timeout(700);m.screenshot(path=O+"k_handy.png")
    print("errs",errs);assert not errs;b.close();print("KOENIGREICH OK")
''')
