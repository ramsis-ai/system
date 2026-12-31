# v126 (Ramsis 30.12.2026): Nur verbesserte Bilder. Neue Frisur in allen elf Königreich-Bildern, Panzerbär und Weise Eule neu und in einzelnen Teilen bewegt, sieben neue Reitbilder mit dem Bären.
# python v126.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split()
    BG=open("/home/claude/system/begleiter.js",encoding="utf-8").read()
    HZ="?b="+BG.split("`img/held/${n}.webp?b=")[1].split("`")[0];TZ="?b="+BG.split("`img/tiere/${n}.webp?b=")[1].split("`")[0]
    def start(x):
        x["inv"]={"essenz":40,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei","p_echse"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{},"a":{h:"koenig" for h in HAEUSER}};x["coc"]={"accts":[]}
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining","Budget-Check gemacht","Podcast gehört","Ernährungsgewohnheit gehalten","active365-Einheit gemacht","Cardistry geübt (30 Min)","Seiten gelesen (10 Seiten)"][i%12],"n":1+(i%12==7)*2} for i in range(2600)]
        x["ui"].update(geb={"k":2027,"u":8,"s":{h:26 for h in HAEUSER if h not in ("festung","kino")},"uw":0})
    def koenig(ruest,mount,pet):
        def f(x):
            x["inv"].update(pets=["p_eule3","p_ei","m_baer","m_pferd"],skins=["Rüstung: Löwengarde"]);x["equip"].update(ruest=ruest,mount=mount,pet=pet)
        return f
    setz(start);setz(koenig("1","","p_eule3"))

    # 1) Alle Dateien: Maße wie bisher, die Masken für Klinge und Umhang passen (halbe Größe)
    print("Schritt 1",flush=True)
    g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g)
    MASS={"koenig":[742,1000],"koenig2":[731,1000],"koenig_adler":[960,1100],"koenig_dampfross":[942,1100],"koenig_echse":[1100,1038],"koenig_eisdrache":[1100,1044],"koenig_feuerdrache":[1100,1018],"koenig_flug":[948,1100],"koenig_ross":[956,1100],"koenig_wolf":[1028,1100],**{z+"_baer":None for z in "wild koenig masch neon schatten blut geist".split()}}
    for n,m in MASS.items():
        a_=g.evaluate(LADE,"img/held/"+n+".webp"+HZ);ok((m is None and a_[1]>=1000) or a_==m,n,a_)
        for z in "ku":l=g.evaluate(LADE,"img/held/"+n+"_"+z+".webp"+HZ);ok(abs(l[0]*2-a_[0])<=2 and abs(l[1]*2-a_[1])<=2,n,z,l,a_)

    # 2) Panzerbär und Eule: alle Fassungen laden, die bewegten haben genug Bilder, das Standbild passt dazu
    print("Schritt 2",flush=True)
    for t_,m in (("baer",[820,720]),("eule",[660,800])):
        ok(g.evaluate(LADE,"img/tiere/"+t_+".webp"+TZ)==m,t_)
        for s_ in ("","_s2","_s3"):
            a_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_i.webp"+TZ);c_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_s.webp"+TZ);ok(a_==c_ and max(a_)==360,t_,s_,a_,c_)
            ok(g.evaluate("u=>fetch(u).then(r=>r.arrayBuffer()).then(b=>{const s=new TextDecoder('latin1').decode(b);return s.split('ANMF').length-1})","img/tiere/"+t_+s_+"_i.webp"+TZ)>=30,"bewegt",t_,s_)

    # 3) Charakterfenster: Ritterplatte mit Eule, dann auf dem Bären, dann die Löwengarde. Überall der neue Bildzähler
    print("Schritt 3",flush=True);g.context.close()
    SZ="?b="+open("/home/claude/system/app.js",encoding="utf-8").read().split("${RK[RKAUF + a]}_s.webp?b=")[1].split('"')[0]  # die Shop-Bilder der zweiten Rüstungen zählen für sich
    QU="s=>[...document.querySelectorAll(s)].map(i=>i.getAttribute('src'))"
    for nm,r_,m_,bild in (("ritter","1","","koenig"),("baer","1","m_baer","koenig_baer"),("loewe","11","","koenig2")):
        setz(koenig(r_,m_,"p_eule3"))
        for ge,kw in (("handy",dict(HAND)),("laptop",dict(w=1300,h=900,dpr=2))):
            g=seite("2027-07-05T10:10:00",**kw);g.wait_for_timeout(2200);weg(g);q="img[src='img/held/"+bild+".webp"+HZ+"']";ok(g.locator(q).count()>=1,nm,ge,g.evaluate(QU,"img[src*='img/held/']"))
            ok(g.evaluate("([a,z])=>{const h=document.querySelector(a),r=h.getBoundingClientRect();return [...document.querySelectorAll('img[src^=\"img/tiere/eule\"]')].some(i=>{const e=i.getBoundingClientRect();return i.getAttribute('src').endsWith(z)&&i.naturalWidth>0&&e.width>50&&Math.abs(e.top+e.height/2-r.top-r.height/2)<r.height&&Math.abs(e.left+e.width/2-r.left-r.width/2)<r.width})}",[q,TZ]),"die Eule steht neben dem Helden",nm,ge);alt=[u for u in g.evaluate(QU,"img[src*='img/tiere/'],img[src*='img/held/']") if not u.endswith(SZ if "_s.webp" in u and "/held/" in u else HZ if "/held/" in u else TZ)];ok(not alt,"überall der neue Bildzähler",alt)
            mitte(g,q);g.wait_for_timeout(600);g.screenshot(path=O+"v126_%s_%s.png"%(nm,ge));ok(breit(g),"Rand");g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V126 OK")
'''+"''')\n"
exec(src)
