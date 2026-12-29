# v116 (Ramsis 29.12.2026): Wunderkammer, das Haus für die Hobbys, im neuen Viertel auf Feld (4,2). python v116.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    ZEIT="2027-01-20T18:00:00";auf=lambda **k:seite(ZEIT,reduced_motion="reduce",**k)
    wb=lambda g:[p for p in bilder(g).split() if "wunder" in p]
    def grund(x):
        import datetime as dt
        d=dt.date(2027,1,1);k=0;x["evClaim"]={}
        while d<dt.date(2027,1,20):
            for h in ("Tagesplanung gemacht","Lernblock (30 Min)","Lernblock (30 Min)","Lernblock (30 Min)","Krafttraining"): k+=1;x["log"].append({"id":"g%d"%k,"d":d.isoformat(),"a":h,"n":1})
            d+=dt.timedelta(1)
    setz(grund)

    # 1) Im Prolog 2026 gibt es die Wunderkammer nicht: keine Karte, kein Bild im Dorf
    g=seite("2026-12-30T18:00:00");weg(g);ok(g.locator("#bc-wunder").count()==0 and not wb(g),wb(g));g.context.close()

    # 2) Saison 2027: Karte und Bild stehen, ohne Einträge auf Stufe 1. Das Bild sitzt auf dem Feld (4,2), also bei x = 872,5 der Dorfkarte
    g=auf();weg(g);K=karte(g);print("Karte leer:",K.get("wunder"),"|",g.inner_text("#bc-wunder .h"));ok("wunder" in K and K["wunder"].startswith("Stufe 1 | Hobbys"),K);ok("Wunderkammer" in g.inner_text("#bc-wunder"))
    ok(wb(g)==["wild/wunder_1"],wb(g));karteOk(g)
    pos=g.evaluate("(()=>{const i=[...document.querySelectorAll('#village .bd image')].find(x=>/wunder_/.test(x.getAttribute('href')));return [+i.getAttribute('x')+ +i.getAttribute('width')/2,+i.getAttribute('y')+ +i.getAttribute('height')/2]})()");print("Bildmitte:",pos)
    ok(abs(pos[0]-872.5)<1 and 560<pos[1]<680,pos)
    geladen=g.evaluate("Promise.all([...document.querySelectorAll('#village .bd image')].filter(x=>/wunder_/.test(x.getAttribute('href'))).map(x=>fetch(x.getAttribute('href')).then(r=>r.ok&&r.headers.get('content-type'))))");ok(geladen==["image/webp"],geladen)
    g.context.close()

    # 3) Hobbys eintragen: Jede Einheit bringt 15 XP, ein Level kostet 15 XP. Drei Einheiten heben die Wunderkammer um drei Stufen, kein anderes Gebäude außer dem Rathaus ändert sich
    g=auf();weg(g);vor=karte(g);g.context.close()
    eintrag("Cardistry geübt (30 Min)","2027-01-19",2);eintrag("Brettspiel gespielt","2027-01-20",1)
    g=auf();weg(g);K=karte(g);print("nach 3 Einheiten:",K["wunder"],"|",g.inner_text("#bc-wunder .h"));ok(K["wunder"].startswith("Stufe 4 | Hobbys"),K["wunder"])
    anders=[k for k in K if K[k]!=vor.get(k) and k not in("wunder","rathaus")];ok(not anders,anders,[(K[k],vor.get(k)) for k in anders])
    ok(wb(g)==["wild/wunder_1"],"vor dem Ausbau bleibt das alte Bild",wb(g));print("Pfeile:",pf(g)) # zuerst wird das Rathaus ausgebaut, die anderen Gebäude folgen danach

    # 4) Sprung zum Eintragen: Die Rubrik der Wunderkammer führt zu „Cardistry geübt“
    g.evaluate("document.dispatchEvent(new CustomEvent('rubrik',{detail:'wunder'}))");g.wait_for_timeout(1200)
    r=g.evaluate("(()=>{const k=[...document.querySelectorAll('#entry .abtn')].find(x=>(x.dataset.a||'').startsWith('Cardistry geübt'));if(!k)return null;const b=k.getBoundingClientRect();return [Math.round(b.top),innerHeight]})()");print("Sprung zum Eintragen:",r);ok(r and 0<r[0]<r[1],r)
    g.context.close()

    # 5) Nach dem Ausbau zeigt das Dorf das Bild der erreichten Stufe (Level 4 ist die erste Stufe im Königreich), auf Handy und Laptop
    def zeigt(x): x["ui"]["geb"]={"k":2027,"u":0,"s":{"wunder":4}} # gezeigte Stufe je Gebäude (dorfStand in app.js)
    setz(zeigt)
    for name,k in (("laptop",{}),("handy",HAND)):
        g=auf(**k);weg(g);ok(wb(g)==["koenig/wunder_1"],wb(g));karteOk(g);g.evaluate("document.querySelector('#bc-wunder').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"v116_karte_%s.png"%name)
        g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"v116_dorf_%s.png"%name);g.context.close()

    # 6) Verdientes verfällt nicht (Ramsis 29.12.2026): Vollmond, Prüfungsphase, Monatsfinale und Monatsboss aus dem Januar sind am 12. Februar noch abholbar (am 20. läuft schon der nächste Vollmond, der laufende geht vor).
    #    Vorher: Vollmond und kleine Events 7 Tage, große Events 14 Tage, Monatsboss nur im laufenden Monat
    def januar(x):
        x["evClaim"]={};x["termine"]={"pruef":[{"id":"p1","n":"Fach A","d":"2027-01-12"}],"ab":""};x["spend"]=[]
        x["log"]+=[{"id":"m%d%d"%(d,j),"d":"2027-01-%02d"%d,"a":"Krafttraining","n":1} for d in (21,22,23) for j in range(2)]
        x["log"]+=[{"id":"pf%d"%i,"d":"2027-01-1%d"%i,"a":"Parfüm getestet","n":1} for i in range(3)]
        x["ibosses"]=[{"id":"b1","month":"2027-01","name":"Der Parfumeur","ic":"🧪","type":"Parfum","act":"Parfüm getestet","hp":3,"xp":15,"kind":"log","area":"frei"}]
    setz(januar);SPAET="2027-02-12T10:00:00";tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(1100))
    g=seite(SPAET,reduced_motion="reduce");weg(g);E=g.inner_text("#evList");B=g.inner_text("#ibBody");print("Events am 12.02.:",E.replace("\n"," / ")[:900]);print("Boss:",B.replace("\n"," / ")[:200])
    ok(g.locator("#evList .mond").count()==1 and "beendet" in g.inner_text("#evList .mond") and g.locator("#evList .mond [data-alltag='mond:hol']").count()==1,"Vollmond vom Januar fehlt")
    ok(g.locator("#evList .saik").count()==1 and "beendet" in g.inner_text("#evList .saik") and g.locator("#evList .saik [data-alltag='sai:hol']").count()==1,"Prüfungsphase vom Januar fehlt")
    ok(g.locator("#evList [data-evclaim='finale2027-01']").count()==1,"Monatsfinale vom Januar fehlt");K=g.evaluate("[...document.querySelectorAll('#evList [data-evclaim]')].map(b=>b.dataset.evclaim)");print("kleine Events:",K);ok(K==["finale2026-12","finale2027-01"],"nur Verdientes steht in der Liste, das älteste zuerst",K);T=g.inner_text("#evList");ok("beendet am 31.12." in T and "beendet am 31.01." in T,"alte Events zeigen ihr Enddatum",T)
    ok(g.locator("#ibBody .ibalt").count()==1 and "Januar 2027" in g.inner_text("#ibBody .ibalt") and "Parfumeur" in g.inner_text("#ibBody .ibalt"),"Beute des Januar-Bosses fehlt",B)
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");g.evaluate("document.querySelector('#ibBody').scrollIntoView({block:'center'})");g.wait_for_timeout(300);g.screenshot(path=O+"v116_beute.png")
    for s in ("#evList .mond [data-alltag='mond:hol']","#evList .saik [data-alltag='sai:hol']","#evList [data-evclaim='finale2026-12']","#evList [data-evclaim='finale2027-01']","#ibBody [data-ibhol='2027-01']"):
        tu(g,s);weg(g)
    C=data()["evClaim"];print("abgeholt:",sorted(C));ok(any(k.startswith("mond:2027-01-22:") for k in C) and "sai:pruef:2027-1:1" in C and "finale2026-12" in C and "finale2027-01" in C and "ib:2027-01:b" in C,sorted(C))
    ok(all(c.get("d")=="2027-02-12" for c in C.values()),C);g.context.close()
    # Danach ist nichts mehr offen, und es bleibt nach dem Neuladen so
    g=seite(SPAET,reduced_motion="reduce");weg(g);ok(g.locator("#evList .mond").count()==0 and g.locator("#evList .saik").count()==0 and g.locator("#evList [data-evclaim]").count()==0 and g.locator("#ibBody .ibalt").count()==0,g.inner_text("#evList"));g.context.close()
    # Wer nichts verdient hat, sieht nichts Altes
    def nix(x): x["evClaim"]={};x["log"]=[r for r in x["log"] if r["d"]<"2027-01-01"];x["ibosses"]=[];x["termine"]={"pruef":[],"ab":""};x["spend"]=[{"id":"sp%d"%i,"d":"2027-01-%02d"%(29+i),"what":"x","amt":5,"cat":"Sonstiges"} for i in range(3)]+[{"id":"sq%d"%i,"d":"2026-12-%02d"%(29+i),"what":"x","amt":5,"cat":"Sonstiges"} for i in range(3)]
    setz(nix);g=seite(SPAET,reduced_motion="reduce");weg(g);ok(g.locator("#evList .mond").count()==0 and g.locator("#evList .saik").count()==0 and g.locator("#evList [data-evclaim]").count()==0 and g.locator("#ibBody .ibalt").count()==0,g.inner_text("#evList"));g.context.close()
    print("errs",errs);assert not errs;b.close();print("V116 OK")
'''+"''')\n"
exec(src)
