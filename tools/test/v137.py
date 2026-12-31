# v137 (Ramsis 31.12.2026): Fünf Deko-Stücke der Neonstadt im Shop und im Dorf, dazu die neue Frisur in allen elf Bildern der Neonstadt.
# python v137.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    BG=open("/home/claude/system/begleiter.js",encoding="utf-8").read();HZ="?b="+BG.split("`img/held/${n}.webp?b=")[1].split("`")[0]  # Bildzähler der Figur, darf steigen
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    WARE=[("d_palme","Neonpalme",50,"palme"),("d_automat","Spielautomat",50,"automat"),("d_robohund","Roboterhund",80,"robohund"),("d_holowal","Hologramm-Wal",120,"holowal"),("d_taxi","Schwebetaxi",200,"taxi")]
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split();NAMEN=[h+"_"+str(s) for h in HAEUSER for s in (1,3,5)]
    def start(x):
        x["inv"]={"essenz":1000,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{},"a":{h:"neon" for h in HAEUSER}}
    setz(start)

    # 1) Shop: alle fünf Stücke mit eigenem Bild und vereinbartem Preis. Jeder Kauf zieht genau den Preis ab und legt das Stück ins Inventar
    print("Schritt 1",flush=True)
    g=seite("2027-01-08T10:00:00");g.wait_for_timeout(1500);weg(g)
    for w,name,preis,bild in WARE:
        k=g.locator("[data-buy='%s']"%w);ok(k.count()==1,"fehlt im Shop",w);ok(name in k.text_content() and k.locator(".pr").text_content().startswith("%d "%preis),k.text_content());ok(("img/dinge/%s.webp"%bild) in k.inner_html(),"eigenes Bild",k.inner_html()[:200])
        vor=data()["inv"]["essenz"];mitte(g,"[data-buy='%s']"%w)
        if w=="d_palme":g.mouse.click(8,8);g.wait_for_timeout(1200);mitte(g,"[data-buy='%s']"%w);g.screenshot(path=O+"v137_shop.png")
        k.click();g.wait_for_timeout(500)
        if g.locator("#dlg.on [data-ja]").count():g.locator("#dlg.on [data-ja]").first.click()
        g.wait_for_timeout(700);inv=data()["inv"];ok(vor-inv["essenz"]==preis,"Preis",w,vor,inv["essenz"]);ok("Deko: "+name in inv["deko"],inv["deko"])
    ok(len(data()["inv"]["deko"])==5,"jedes Stück genau einmal",data()["inv"]["deko"]);ok(breit(g),"nichts ragt über den Rand")

    # 2) Dorf: Jedes gekaufte Stück steht mit seinem Bild da, alles lädt
    print("Schritt 2",flush=True);g.context.close()
    def ausbau(x):  # ausgebautes Dorf im Aussehen der Neonstadt
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining","Budget-Check gemacht","Podcast gehört","Ernährungsgewohnheit gehalten","active365-Einheit gemacht","Cardistry geübt (30 Min)","Seiten gelesen (10 Seiten)"][i%12],"n":1+(i%12==7)*2} for i in range(2600)]
        x["ui"].update(geb={"k":2027,"u":8,"s":{h:36 for h in HAEUSER},"uw":0})
    setz(ausbau)
    for nm,kw in (("handy",dict(HAND)),("laptop",dict(w=1300,h=900,dpr=2))):
        g=seite("2027-07-05T10:10:00",**kw);g.wait_for_timeout(2200);weg(g)
        for w,name,preis,bild in WARE:
            e=g.locator("#village [data-dk='Deko: %s'] image"%name);ok(e.count()==1 and e.get_attribute("href")=="img/dinge/dk_%s.webp?b=1"%bild,name,e.count());ok(g.evaluate(LADE,"img/dinge/dk_%s.webp?b=1"%bild)==[320,320],bild);ok(g.evaluate(LADE,"img/dinge/%s.webp?b=1"%bild)==[240,240],bild)
        # Die ersten acht Plätze liegen auf freien Feldern: Kein Gebäude steht auf demselben Feld
        BJ=open("/home/claude/system/base.js",encoding="utf-8").read();SP=json.loads(BJ.split("const DEKO_SPOTS = ")[1].split(";")[0]);import re as RE;FE=RE.findall(r"ij: ?[[]([0-9]),([0-9])[]]",BJ+open("/home/claude/system/stand.js",encoding="utf-8").read())
        ok(len(FE)>=14 and all((str(round(i)),str(round(j))) not in FE for i,j in SP[:8]) and len(set(map(tuple,SP)))==len(SP),"Deko-Plätze frei",SP[:8],FE)
        mitte(g,"#village");g.locator("#village").screenshot(path=O+"v137_dorf_%s.png"%nm)
        g.context.close()
    # 3) Deko aus drei Zeitaltern nebeneinander: jedes Stück behält sein eigenes Bild
    print("Schritt 3",flush=True);N3=(("Neonpalme","palme"),("Dampflok","lok"),("Roboterhund","robohund"),("Ritterstatue","ritter"),("Schwebetaxi","taxi"),("Laterne","laterne"));setz(lambda x:x["inv"].update(deko=["Deko: "+n for n,_ in N3]))
    g=seite("2027-07-05T10:10:00");g.wait_for_timeout(2200);weg(g)
    for name,bild in N3:
        e=g.locator("#village [data-dk='Deko: %s'] image"%name);ok(e.count()==1 and e.get_attribute("href")=="img/dinge/dk_%s.webp?b=1"%bild,name,e.count())
    g.context.close()
    # 4) Die Figur mit neuer Frisur: Maße wie bisher, Masken passen, beide Rüstungen und ein Reitbild im Charakterfenster
    print("Schritt 4",flush=True)
    setz(lambda x:x["inv"].update(pets=["p_ei","m_baer","m_pferd"],skins=["Rüstung: Neonläufer"]))
    g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g)
    MASS={"neon":[722,1000],"neon2":[759,1000],"neon_adler":[1042,1100],"neon_baer":[948,1100],"neon_dampfross":[1094,1100],"neon_echse":[1100,1072],"neon_eisdrache":[1100,1078],"neon_feuerdrache":[1100,1054],"neon_flug":[1100,978],"neon_ross":[922,1100],"neon_wolf":[1060,1100]}
    for n,m in MASS.items():
        a_=g.evaluate(LADE,"img/held/"+n+".webp"+HZ);ok(a_==m,n,a_)
        for z in "ku":l=g.evaluate(LADE,"img/held/"+n+"_"+z+".webp"+HZ);ok(abs(l[0]*2-a_[0])<=2 and abs(l[1]*2-a_[1])<=2,n,z,l,a_)
    for n,m in (("neon_t",[101,140]),("neon2_t",[106,140]),("neon2_s",[334,440])):ok(g.evaluate(LADE,"img/held/"+n+".webp"+HZ)==m,n)
    g.context.close()
    for nm,r_,m_,bild in (("anzug","3","","neon"),("baer","3","m_baer","neon_baer"),("laeufer","13","","neon2")):
        setz(lambda x:x["equip"].update(ruest=r_,mount=m_,pet="p_ei"))
        for ge,kw in (("handy",dict(HAND)),("laptop",dict(w=1300,h=900,dpr=2))):
            g=seite("2027-07-05T10:10:00",**kw);g.wait_for_timeout(2200);weg(g);q="img[src='img/held/"+bild+".webp"+HZ+"']";ok(g.locator(q).count()>=1,nm,ge,g.evaluate("[...document.querySelectorAll('img[src*=\"img/held/\"]')].map(i=>i.getAttribute('src'))"))
            mitte(g,q);g.wait_for_timeout(600);g.screenshot(path=O+"v137_%s_%s.png"%(nm,ge));ok(breit(g),"Rand");g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V137 OK")
'''+"''')\n"
exec(src)
