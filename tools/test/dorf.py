# 3D-Dorf: Bilder, Ausbau antippen, Speichern, neue Saison, Vorschau. python dorf.py (nutzt e2e.py aus /home/claude/t)
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);D0["log"]=[{"id":"Q%d"%i,"d":"2026-12-%02d"%(1+i%20),"a":["Lernblock (30 Min)","Krafttraining","Mundart (10 Min)"][i%3],"n":2} for i in range(150)]
D0["inv"]={"essenz":100,"deko":["Deko: Laterne","Deko: Kirschbaum"]};D0["coc"]["accts"][0]["mods"].update(ck=1);D0["coc"]["warAt"]=now-3600000
D0["kinoNew"]=[{"title":"Testfilm","start":"2026-12-24"},{"title":"B","start":"2026-12-24"}]
S={"doc":{"data":json.dumps(D0)''')
exec(pre+'''
    def seite(zeit,w,h,dpr=1.5,**k):
        c=b.new_context(viewport={"width":w,"height":h},locale="de-DE",timezone_id="Europe/Zurich",device_scale_factor=dpr,service_workers="block",**k);c.expose_function("st",st)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        c.add_init_script("(()=>{const D=Date,o=D.parse('%s')-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}})()"%zeit)
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("dialog",lambda d:d.accept());g.on("response",lambda r:r.status>=400 and "/hd/" not in r.url and errs.append(r.url));g.goto("http://127.0.0.1:8123/index.html");g.wait_for_timeout(2500);return g
    O="/home/claude/t/"
    g=seite("2026-12-23T11:00:00+01:00",1300,1000);g.locator("#village").screenshot(path=O+"d_tag.png");print(g.inner_text("#baseInfo"),"| Blasen",g.locator("#village .bau3").count(),"| Karten",g.locator("#bcards .bc").count())
    v0=S["ver"];g.evaluate("document.querySelector('#village g[data-id=rathaus]').dispatchEvent(new MouseEvent('click',{bubbles:true}))")
    g.wait_for_selector("#bau:not([hidden])");g.wait_for_timeout(1300);g.screenshot(path=O+"d_bau1.png");g.wait_for_selector("#bau:not(.lauf)",timeout=30000);g.wait_for_timeout(300);g.screenshot(path=O+"d_bau2.png")
    g.wait_for_timeout(600);print("gespeichert",data()["ui"]["dorf"],"Schreibvorgänge",S["ver"]-v0);assert data()["ui"]["dorf"]["st"]["rathaus"]==2
    print("weiter:",g.inner_text("#bauM"));g.click("#bauM");g.wait_for_selector("#bau.lauf");g.wait_for_selector("#bau:not(.lauf)",timeout=30000);g.click("#bauX");g.wait_for_timeout(700);assert data()["ui"]["dorf"]["st"]["rathaus"]==3
    # Antippen ohne offenen Ausbau öffnet weiter die Karte bzw. Clash-Zentrale
    g.evaluate("document.querySelector('#village .b[data-id=bank]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_timeout(200);assert g.locator("#bc-bank.sel").count()==1
    x=g.evaluate("(()=>{const a=document.querySelector('#v3a').firstChild;return new Promise(r=>setTimeout(()=>r(a===document.querySelector('#v3a').firstChild),1500))})()");print("Dorf bleibt stehen",x)
    d=data();d["ui"]["dorf"]={"k":0,"a":0,"st":{i:4 for i in("rathaus bib oper halle arena dojo schatz farm brunnen bank radio kino festung".split())}};S["doc"]["data"]=json.dumps(d);S["ver"]+=1
    n=seite("2026-12-23T22:00:00+01:00",1300,1000);n.locator("#village").screenshot(path=O+"d_nacht.png")
    m=seite("2026-12-23T12:00:00+01:00",390,844,3,has_touch=True,is_mobile=True);m.evaluate("document.querySelector('#base').scrollIntoView()");m.wait_for_timeout(500);m.screenshot(path=O+"d_handy.png")
    m.evaluate("document.querySelector('#pvBtn').click()");m.wait_for_timeout(1200);m.evaluate("document.querySelectorAll('.on').forEach(e=>e.id&&/aw|sys/i.test(e.id)&&e.classList.remove('on'))");m.evaluate("document.querySelector('#base').scrollIntoView()");m.wait_for_timeout(300);print("Vorschau:",m.inner_text("#baseInfo"),m.evaluate("[...document.querySelectorAll('#village .bd image')].map(i=>i.getAttribute('href').split('/').pop().split('.')[0]).join(' ')"))
    j=seite("2027-01-01T10:00:00+01:00",390,844,2);j.wait_for_timeout(500);print("1.1.:",j.inner_text("#baseInfo"),j.evaluate("[...document.querySelectorAll('#village .bd image')].map(i=>i.getAttribute('href').split('/').pop().split('.')[0]).join(' ')"));assert all(s.endswith("_1") for s in j.evaluate("[...document.querySelectorAll('#village .bd image')].map(i=>i.getAttribute('href').split('/').pop().split('.')[0])"))
    print("errs",errs);assert not errs;b.close();print("DORF OK")
''')
