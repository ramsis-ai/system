# v140 (Ramsis 31.12.2026): Wildnis, Königreich, Maschinenzeit, Neonstadt und Schattenreich ganz im neuen Look (Rüstung, Reitbilder, Reittiere, Begleiter, Bewohner, Platz), fünf Deko-Stücke fürs Schattenreich, die Stufe steht nur am angetippten Gebäude.
# python v140.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    BG=open("/home/claude/system/begleiter.js",encoding="utf-8").read();HZ="?b="+BG.split("`img/held/${n}.webp?b=")[1].split("`")[0]  # Bildzähler der Figur, darf steigen
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    WARE=[("d_sfeuer","Schattenfeuer",50,"schattenfeuer"),("d_splitter","Obsidiansplitter",50,"splitter"),("d_nachtbaum","Nachtbaum",80,"nachtbaum"),("d_klingenw","Klingenwächter",120,"klingenwaechter"),("d_portal","Schattenportal",200,"portal")]
    TZ="?b="+BG.split("`img/tiere/${n}.webp?b=")[1].split("`")[0];BZ="?b="+open("/home/claude/system/dorf.js",encoding="utf-8").read().split("}/${name}.webp?b=")[1].split("`")[0]
    ANTEIL="""async u=>{const i=new Image();i.src=u;await i.decode();const c=document.createElement('canvas');c.width=i.naturalWidth;c.height=i.naturalHeight;const x=c.getContext('2d');x.drawImage(i,0,0);const d=x.getImageData(0,0,c.width,c.height).data;let n=0,u2=0;for(let k=3;k<d.length;k+=4)if(d[k]>60){n++;u2=k}return [n/(d.length/4),Math.floor(u2/4/c.width)/c.height,d[3]+d[c.width*4-1]]}"""
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split();NAMEN=[h+"_"+str(s) for h in HAEUSER for s in (1,3,5)]
    def start(x):
        x["inv"]={"essenz":1000,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{},"a":{h:"schatten" for h in HAEUSER}}
    setz(start)

    # 1) Shop: alle fünf Stücke mit eigenem Bild und vereinbartem Preis. Jeder Kauf zieht genau den Preis ab und legt das Stück ins Inventar
    print("Schritt 1",flush=True)
    g=seite("2027-01-08T10:00:00");g.wait_for_timeout(1500);weg(g)
    for w,name,preis,bild in WARE:
        k=g.locator("[data-buy='%s']"%w);ok(k.count()==1,"fehlt im Shop",w);ok(name in k.text_content() and k.locator(".pr").text_content().startswith("%d "%preis),k.text_content());ok(("img/dinge/%s.webp"%bild) in k.inner_html(),"eigenes Bild",k.inner_html()[:200])
        vor=data()["inv"]["essenz"];mitte(g,"[data-buy='%s']"%w)
        if w=="d_sfeuer":g.mouse.click(8,8);g.wait_for_timeout(1200);mitte(g,"[data-buy='%s']"%w);g.screenshot(path=O+"v140_shop.png")
        k.click();g.wait_for_timeout(500)
        if g.locator("#dlg.on [data-ja]").count():g.locator("#dlg.on [data-ja]").first.click()
        g.wait_for_timeout(700);inv=data()["inv"];ok(vor-inv["essenz"]==preis,"Preis",w,vor,inv["essenz"]);ok("Deko: "+name in inv["deko"],inv["deko"])
    ok(len(data()["inv"]["deko"])==5,"jedes Stück genau einmal",data()["inv"]["deko"]);ok(breit(g),"nichts ragt über den Rand")

    # 2) Dorf: Jedes gekaufte Stück steht mit seinem Bild da, alles lädt
    print("Schritt 2",flush=True);g.context.close()
    def ausbau(x):  # ausgebautes Dorf im Aussehen des Schattenreichs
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
        mitte(g,"#village");g.locator("#village").screenshot(path=O+"v140_dorf_%s.png"%nm)
        g.context.close()

    # 3) Stufe nur am angetippten Gebäude: erst steht nirgends eine Zahl, nach dem Tippen genau eine, beim nächsten Gebäude wandert sie mit
    print("Schritt 3",flush=True)
    zahl=lambda g:g.evaluate("[...document.querySelectorAll('#village .plate')].filter(e=>e.querySelector('.pz')).map(e=>e.textContent.trim())")
    tipp=lambda g,h:(g.evaluate("h=>document.querySelector('#village .g3[data-id='+h+']').dispatchEvent(new MouseEvent('click',{bubbles:true}))",h),g.wait_for_timeout(700))
    g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2200);weg(g);ok(zahl(g)==[],"ohne Tippen keine Zahl",zahl(g))
    steht=lambda h:g.evaluate("h=>+(document.querySelector('#village .g3[data-id='+h+']').getAttribute('aria-label').match(/Stufe ([0-9]+)/)||[0,0])[1]",h)  # die Stufe, die im Dorf schon gebaut ist (die Karte darunter kann weiter sein), sie wird auch vorgelesen
    for h in ("rathaus","bib"):
        tipp(g,h);q=zahl(g);ok(len(q)==1 and steht(h)>=1,h,q,steht(h));ok(q[0].endswith(str(steht(h))) or str(steht(h)+1) in q[0],h,q,steht(h))
    mitte(g,"#village");g.locator("#village").screenshot(path=O+"v140_zahl.png");g.context.close()

    # 4) Figur: 48 Bilder in fünf Zeitaltern, Masken halb so groß, Klinge überall gefunden, Umhang wo es einen gibt
    print("Schritt 4",flush=True);g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(1500);weg(g)
    TI="ross wolf feuerdrache eisdrache dampfross flug baer echse adler".split();FI=[r+e for r in ("wild","koenig","masch","neon") for e in [""]+["_"+x for x in TI]]+["schatten","schatten2"]+["schatten_"+x for x in "adler panther dampfross flug baer echse wolf".split()]
    HL=json.loads(BG.split("export const HELD = ")[1].split(";")[0])
    for n in FI:
        a_=g.evaluate(LADE,"img/held/"+n+".webp"+HZ);ok(max(a_)==(1100 if "_" in n else 1000),n,a_);ok(abs(HL[n]-a_[0]/a_[1])<.004,"Seitenverhältnis in HELD",n,HL[n],a_)
        for z in "ku":
            l=g.evaluate(LADE,"img/held/"+n+"_"+z+".webp"+HZ);ok(abs(l[0]*2-a_[0])<=2 and abs(l[1]*2-a_[1])<=2,n,z,l,a_);q=g.evaluate(ANTEIL,"img/held/"+n+"_"+z+".webp"+HZ)[0]
            ok(q<.32,"Maske nicht zu groß",n,z,q);ok(z=="u" and (n.startswith("masch") or n=="wild_adler") or q>.002,"Maske nicht leer",n,z,q)
    for n in ("wild_t","koenig_t","masch_t","neon_t","schatten_t","schatten2_t"):l=g.evaluate(LADE,"img/held/"+n+".webp"+HZ);ok(l[1]==140 and 70<l[0]<=200,n,l)
    ok(g.evaluate(LADE,"img/held/schatten2_s.webp"+HZ)[1]==440)

    # 5) Tiere in drei Stufen, Bewohner mit den Füßen auf dem Boden, Platz
    print("Schritt 5",flush=True)
    for t_ in "ross wolf adler panther feuerdrache eisdrache dampfross flug krabbe welpe drohne fuchs geist koloss".split():
        for s_ in ("","_s2","_s3"):
            a_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_i.webp"+TZ);c_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_s.webp"+TZ);ok(a_==c_ and max(a_)==360 and min(a_)>200,t_,s_,a_,c_);ok(g.evaluate(ANTEIL,"img/tiere/"+t_+s_+"_s.webp"+TZ)[2]==0,"Ecken durchsichtig",t_,s_)
    for z_ in ("wild","koenig","maschine","neon","schatten"):
        ok(g.evaluate(LADE,"img/"+z_+"/buehne.webp"+BZ)==[2200,2200],z_)
        for i in range(4):
            for art,gr in (("leute",300),("geher",160)):
                n="img/%s/%s_%d.webp%s"%(z_,art,i,BZ);ok(g.evaluate(LADE,n)==[gr,gr],n);q=g.evaluate(ANTEIL,n);ok(.08<q[0]<.5 and .86<q[1]<.905 and q[2]==0,"Füße auf dem Boden",n,q)
    g.context.close()

    # 6) Im Charakterfenster und beim Ausbau sieht man die neuen Bilder
    print("Schritt 6",flush=True)
    for r_,m_,bild in (("0","e_wolf","wild_wolf"),("3","","neon"),("4","m_panther","schatten_panther")):
        setz(lambda x:(x["inv"].update(pets=["p_ei","e_fuchs"]+([m_] if m_ else []),skins=[]),x["equip"].update(ruest=r_,mount=m_,pet="e_fuchs")))
        g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2200);weg(g);q="img[src='img/held/"+bild+".webp"+HZ+"']";ok(g.locator(q).count()>=1,bild,g.evaluate("[...document.querySelectorAll('img[src*=\"img/held/\"]')].map(i=>i.getAttribute('src'))"))
        mitte(g,q);g.wait_for_timeout(600);g.screenshot(path=O+"v140_figur_%s.png"%bild);ok(breit(g),"Rand");g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V140 OK")
'''+"''')\n"
exec(src)
