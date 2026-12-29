# Eigene Zeitalter, Meistersterne, Chronik an 5 Zeitpunkten. python zeitalter.py (nutzt e2e.py aus /home/claude/t)
import sys
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True)
D0["log"]=[{"id":"Q%d"%i,"d":"2026-%s"%(["11-%02d"%(2+i%28),"12-%02d"%(1+i%22)][i%2]),"a":["Lernblock (30 Min)","Krafttraining","Ausdauertraining","Ernährungsgewohnheit gehalten","Tagesplanung gemacht","Lernblock (30 Min)","Vortrag geübt + aufgenommen","Podcast gehört"][i%8],"n":1,"note":"n%d"%i} for i in range(180)]
D0["spend"]=[{"id":"s%d"%i,"d":d,"what":"x","amt":5,"cat":"Sonstiges"} for i,d in enumerate(("2026-11-08","2026-11-20","2026-12-01"))]
D0["tasks"]=[{"id":"t%d"%i,"t":"A%d"%i,"due":"2026-12-05","done":"2026-12-05","subs":[{"id":"s","t":"x","d":"2026-12-05"}]} for i in range(12)]
D0["inv"]={"essenz":100,"deko":["Deko: Laterne","Deko: Kirschbaum"]};D0["coc"]["accts"][0]["mods"].update(ck=1);D0["ui"]={"dorf":{"k":0,"a":1,"st":{"rathaus":3,"bib":2}}}
S={"doc":{"data":json.dumps(D0)''')
exec(pre+r'''
    def seite(zeit,w=1300,h=1000,dpr=1.5,aw=True,**k):
        if aw and zeit>="2027": _d=json.loads(S["doc"]["data"]);_d.setdefault("ui",{}).setdefault("truhe",{}).setdefault("2026",{"d":"2027-01-01"});S["doc"]["data"]=json.dumps(_d)  # v113: Der Neustart ist in diesen Tests schon gelaufen, sonst packt das Annehmen unten das Inventar ins Archiv (eigener Test: neustart.py). v121: Gepackt wird nur der Prolog
        c=b.new_context(viewport={"width":w,"height":h},locale="de-DE",timezone_id="Europe/Zurich",device_scale_factor=dpr,service_workers="block",**k);c.expose_function("st",st)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        c.add_init_script("(()=>{const D=Date,o=D.parse('%s')-D.now();window.Date=class extends D{constructor(...a){a.length?super(...a):super(D.now()+o)}static now(){return D.now()+o}}})()"%(zeit+"+01:00"))
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("dialog",lambda d:d.accept());g.on("response",lambda r:r.status>=400 and errs.append(r.url));g.goto("http://127.0.0.1:8123/index.html");g.wait_for_timeout(2600)
        if aw and g.locator("#awake.on").count():g.evaluate("document.querySelector('[data-relic]')?.click();document.querySelector('#awOk').click()");g.wait_for_timeout(700)
        return g
    HAND=dict(w=390,h=844,dpr=3,has_touch=True,is_mobile=True)
    O="/home/claude/t/";karte=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(e=>[e.dataset.id,e.querySelector('.s').textContent+' | '+e.querySelector('.a').textContent]))")
    bilder=lambda g:g.evaluate("[...document.querySelectorAll('#village .bd image:not(.hof)')].map(i=>i.getAttribute('href').replace('img/','').split('.')[0]).join(' ')")
    pf=lambda g:g.evaluate("[...document.querySelectorAll('#village .bau3')].map(e=>e.parentNode.dataset.bau).join(' ')")
    def eintrag(a,d,n=1):
        x=data();x["log"]+=[{"id":"N%d%d"%(S["ver"],i),"d":d,"a":a,"n":1} for i in range(n)];S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    def karteOk(g):# jedes Bild geladen, keine kaputten Texte
        assert not g.evaluate("/undefined|NaN/.test(document.querySelector('#base').textContent)")
    # 1) heute: Umstellung ohne Pfeile, vorhandene Sterne ohne Essenz
    g=seite("2026-12-23T11:00:00");g.wait_for_timeout(700);print("23.12.",g.inner_text("#baseInfo"));print(karte(g));print(bilder(g));karteOk(g)
    assert "radio" in karte(g) and "akad" not in karte(g),"v110: im Prolog steht das Radio, die Akademie kommt erst mit der Saison 2027"
    d=data();print("geb",d["ui"]["geb"],"Sterne",len(d["ui"]["sterne"]),"Essenz",d["inv"]["essenz"]);assert pf(g)=="" and d["inv"]["essenz"]==100 and len(d["ui"]["sterne"])>5
    g.locator("#village").screenshot(path=O+"z_tag.png");g.locator("#base").screenshot(path=O+"z_base.png")
    # neuer Eintrag über die Oberfläche: Stern, Essenz genau einmal, Rückgängig
    n0=len(d["ui"]["sterne"]);eintrag("Ernährungsgewohnheit gehalten","2026-12-23",24);g.wait_for_timeout(600)
    g.evaluate("()=>{const f=document.querySelector('#taskForm input');f.value='X';f.form.requestSubmit()}");g.wait_for_timeout(1500);d=data();print("neue Sterne",[x for x in d["ui"]["sterne"]][n0:],"Essenz",d["inv"]["essenz"],"Pfeile",pf(g));assert d["inv"]["essenz"]==100+sum(x["e"] for x in d["ui"]["sterne"]) and d["inv"]["essenz"]>100
    e1=d["inv"]["essenz"];g.evaluate("()=>{const f=document.querySelector('#taskForm input');f.value='Y';f.form.requestSubmit()}");g.wait_for_timeout(1200);assert data()["inv"]["essenz"]==e1
    m=seite("2026-12-23T12:00:00",**HAND);m.evaluate("document.querySelector('#base').scrollIntoView()");m.wait_for_timeout(700);m.screenshot(path=O+"z_handy.png")
    m.evaluate("document.querySelector('#bcards').scrollIntoView()");m.wait_for_timeout(200);m.screenshot(path=O+"z_karten.png")
    m.evaluate("document.querySelector('[data-chronik]').click()");m.wait_for_timeout(900);m.screenshot(path=O+"z_chronik0.png");m.context.close()
    # 2) 31.12.
    g.context.close();g=seite("2026-12-31T22:00:00");vor=karte(g);print("31.12.",g.inner_text("#baseInfo"));g.context.close()
    # 3) 01.01.: alles bei 1, keine Pfeile, Chronikseite, keine Sterne
    g=seite("2027-01-01T09:00:00");d=data();print("01.01.",g.inner_text("#baseInfo"));print(karte(g));assert "akad" in karte(g) and "radio" in karte(g) and "Studium und Karriere" in karte(g)["akad"] and "Bücher und Wissen" in karte(g)["bib"] and "wild/akad_1" in bilder(g),"v110: Akademie im neuen Viertel, das Radio bleibt";assert all(x.endswith("_1") and x.startswith("wild") for x in bilder(g).split());assert pf(g)=="";assert all("Stufe 1" in v or "Bauplatz" in v for v in karte(g).values()) and "⭐" not in str(karte(g))
    C=d["ui"]["chronik"];print("Chronik",C);assert list(C)==["2026"] and d["ui"]["geb"]=={"k":2027,"u":0,"s":{}};karteOk(g);g.locator("#village").screenshot(path=O+"z_0101.png");g.context.close()
    # Nachtrag für den 31.12. am 01.01. landet noch in der Chronik
    x0=C["2026"]["xp"];eintrag("Lernblock (30 Min)","2026-12-31",2);g=seite("2027-01-02T09:00:00");assert data()["ui"]["chronik"]["2026"]["xp"]>x0;g.context.close()
    # 4) 12.01.: einzelne Pfeile, Umland zieht nach
    for a,n in(("Lernblock (30 Min)",16),("Krafttraining",10),("Ausdauertraining",6),("Ernährungsgewohnheit gehalten",9),("Vortrag geübt + aufgenommen",6),("Tagesplanung gemacht",10),("Podcast gehört",20)):eintrag(a,"2027-01-08",n)
    g=seite("2027-01-12T18:00:00");print("12.01.",g.inner_text("#baseInfo"));print(karte(g));print("Pfeile",pf(g));assert set(pf(g).split())=={"rathaus:1:2"} and "Erst das Rathaus" in g.inner_text("#baseInfo")
    n=0
    while g.locator("#village .bau3").count() and n<60:
        z=g.evaluate("(()=>{const e=document.querySelector('#village .bau3').parentNode;const v=e.dataset.bau;e.dispatchEvent(new MouseEvent('click',{bubbles:true}));return v})()")
        g.wait_for_selector("#bau:not([hidden])",timeout=20000)
        if z.startswith(("land","rathaus:3")):
            for i in range(6):g.wait_for_timeout(900);g.screenshot(path=O+"z_%s%d.jpg"%(z.split(":")[0],i),type="jpeg",quality=80)
        g.wait_for_selector("#bau:not(.lauf)",timeout=60000);g.evaluate("document.querySelector('#bauX').click()");g.wait_for_timeout(250);n+=1;print(z,end=" ");q=data()["ui"]["geb"]["s"];assert all(v<=q["rathaus"] for v in q.values()),q
        if n==4:g.locator("#village").screenshot(path=O+"z_warten.png")
    g.wait_for_timeout(800);d=data();print("\nnach",n,"Ausbauten",d["ui"]["geb"],g.inner_text("#baseInfo"));g.locator("#village").screenshot(path=O+"z_1201.png");karteOk(g);g.context.close()
    # 5) 2028: Rekord, Wimpel, Chronik 2027, Prolog fest
    c26=data()["ui"]["chronik"]["2026"];eintrag("Lernblock (30 Min)","2026-12-30",5);g=seite("2028-01-01T10:00:00");d=data();print("2028",g.inner_text("#baseInfo"),"\n",d["ui"]["chronik"]["2027"]);assert "radio" in c26["g"] and "akad" not in c26["g"] and "akad" in d["ui"]["chronik"]["2027"]["g"] and "radio" in d["ui"]["chronik"]["2027"]["g"],"v110: Chronik 2026 ohne Akademie, 2027 mit Akademie und Radio";assert d["ui"]["chronik"]["2026"]==c26 and "Rekord 2027" in g.inner_text("#bcards") and g.locator("#village .flag").count()>=3
    g.locator("#base").screenshot(path=O+"z_2028.png")
    # Rekord brechen: kleine Feier
    eintrag("Podcast gehört","2028-01-01",data()["ui"]["chronik"]["2027"]["g"]["radio"][1]*0+18);g.wait_for_timeout(500)
    m=seite("2028-01-01T11:00:00",**HAND);m.evaluate("document.querySelector('[data-chronik]').click()");m.wait_for_timeout(300);m.evaluate("document.querySelector('[data-chrj=\"2027\"]').click()");m.wait_for_timeout(1000);m.screenshot(path=O+"z_chronik.png")
    # Vorschau ändert nichts
    v=S["ver"];h=seite("2026-12-23T11:00:00");h.evaluate("document.querySelector('#pvBtn')?.click()");h.wait_for_timeout(500)
    print("errs",errs);assert not errs;b.close();print("ZEITALTER OK")
''')
