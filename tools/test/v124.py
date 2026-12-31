# v124 (Ramsis 30.12.2026): Die Wildnis komplett. Fünf Deko-Stücke der Wildnis im Shop, die neue Frisur in allen elf Figurenbildern, News-Update baut das Radio aus.
# python v124.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    WARE=[("d_trommel","Kriegstrommeln",50,"trommeln"),("d_fell","Fellgestell",50,"fellgestell"),("d_totem","Totempfahl",80,"totem"),("d_kreis","Steinkreis",120,"steinkreis"),("d_tor","Stoßzahn-Tor",200,"tor")]
    HZ="?b="+open("/home/claude/system/begleiter.js",encoding="utf-8").read().split("`img/held/${n}.webp?b=")[1].split("`")[0]  # Bildzähler der Figur, darf steigen
    def start(x):
        x["inv"]={"essenz":1000,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{}}
    setz(start)

    # 1) Shop: alle fünf Stücke mit eigenem Bild und vereinbartem Preis. Jeder Kauf zieht genau den Preis ab und legt das Stück ins Inventar
    print("Schritt 1",flush=True)
    g=seite("2027-01-08T10:00:00");g.wait_for_timeout(1500);weg(g)
    for w,name,preis,bild in WARE:
        k=g.locator("[data-buy='%s']"%w);ok(k.count()==1,"fehlt im Shop",w);ok(name in k.text_content() and k.locator(".pr").text_content().startswith("%d "%preis),k.text_content());ok(("img/dinge/%s.webp"%bild) in k.inner_html(),"eigenes Bild",k.inner_html()[:200])
        vor=data()["inv"]["essenz"];mitte(g,"[data-buy='%s']"%w)
        if w=="d_trommel":g.screenshot(path=O+"v124_shop.png")
        k.click();g.wait_for_timeout(500)
        if g.locator("#dlg.on [data-ja]").count():g.locator("#dlg.on [data-ja]").first.click()
        g.wait_for_timeout(700);inv=data()["inv"];ok(vor-inv["essenz"]==preis,"Preis",w,vor,inv["essenz"]);ok("Deko: "+name in inv["deko"],inv["deko"])
    ok(len(data()["inv"]["deko"])==5,"jedes Stück genau einmal",data()["inv"]["deko"]);ok(breit(g),"nichts ragt über den Rand")

    # 2) Dorf: Jedes gekaufte Stück steht mit seinem Bild da, alles lädt
    print("Schritt 2",flush=True);g.context.close()
    for nm,kw in (("handy",dict(HAND)),("laptop",dict(w=1300,h=900,dpr=2))):
        g=seite("2027-01-08T10:00:00",**kw);g.wait_for_timeout(2200);weg(g)
        for w,name,preis,bild in WARE:
            e=g.locator("#village [data-dk='Deko: %s'] image"%name);ok(e.count()==1 and e.get_attribute("href")=="img/dinge/dk_%s.webp?b=1"%bild,name,e.count());ok(g.evaluate(LADE,"img/dinge/dk_%s.webp?b=1"%bild)==[320,320],bild);ok(g.evaluate(LADE,"img/dinge/%s.webp?b=1"%bild)==[240,240],bild)
        mitte(g,"#village");g.locator("#village").screenshot(path=O+"v124_dorf_%s.png"%nm)
        if nm=="handy":
            # 3) Figur: elf Bilder mit neuer Frisur, Maße wie bisher, die Masken für Klinge und Umhang passen weiter (halbe Größe)
            print("Schritt 3",flush=True);MASS={"wild":[732,1000],"wild2":[672,1000],"wild_adler":[950,1100],"wild_baer":[976,1100],"wild_dampfross":[1022,1100],"wild_echse":[1100,994],"wild_eisdrache":[1100,928],"wild_feuerdrache":[1100,846],"wild_flug":[1040,1100],"wild_ross":[992,1100],"wild_wolf":[1100,1096]}
            for n,m in MASS.items():
                ok(g.evaluate(LADE,("img/held/%s.webp"+HZ)%n)==m,n)
                for z in "ku":l=g.evaluate(LADE,("img/held/%s_%s.webp"+HZ)%(n,z));ok(abs(l[0]*2-m[0])<=2 and abs(l[1]*2-m[1])<=2,n,z,l)
            ok(g.locator("img[src*='img/held/wild.webp"+HZ+"']").count()>=1,"Charakterfenster zeigt das neue Bild");mitte(g,"img[src*='img/held/wild.webp']");g.wait_for_timeout(700);g.screenshot(path=O+"v124_figur.png")
            # 4) News-Update baut das Radio aus, der Text sagt es
            print("Schritt 4",flush=True);T=g.evaluate("(document.querySelector('#bcards .bc[data-id=radio]')||{}).textContent||''");print(T);ok("News" in T,"Radio nennt News",T);ok(breit(g),"Rand")
        g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V124 OK")
'''+"''')\n"
exec(src)
