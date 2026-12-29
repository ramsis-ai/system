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
    ok(wb(g)==["wild/wunder_1"],"vor dem Ausbau bleibt das alte Bild",wb(g));P=pf(g);print("Pfeile:",[p for p in P.split() if p.startswith("wunder")]);ok(any(p.startswith("wunder:1:") for p in P.split()),P)

    # 4) Sprung zum Eintragen: Die Rubrik der Wunderkammer führt zu „Cardistry geübt“
    g.evaluate("document.dispatchEvent(new CustomEvent('rubrik',{detail:'wunder'}))");g.wait_for_timeout(1200)
    r=g.evaluate("(()=>{const k=[...document.querySelectorAll('#entry .abtn')].find(x=>(x.dataset.a||'').startsWith('Cardistry geübt'));if(!k)return null;const b=k.getBoundingClientRect();return [Math.round(b.top),innerHeight]})()");print("Sprung zum Eintragen:",r);ok(r and 0<r[0]<r[1],r)
    g.context.close()

    # 5) Nach dem Ausbau zeigt das Dorf das Bild der erreichten Stufe (Level 4 ist die erste Stufe im Königreich), auf Handy und Laptop
    def zeigt(x): x["ui"]["dorf"]["st"]["wunder"]=9
    setz(zeigt)
    for name,k in (("laptop",{}),("handy",HAND)):
        g=auf(**k);weg(g);ok(wb(g)==["koenig/wunder_1"],wb(g));karteOk(g);g.evaluate("document.querySelector('#bc-wunder').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"v116_karte_%s.png"%name)
        g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"v116_dorf_%s.png"%name);g.context.close()

    print("errs",errs);assert not errs;b.close();print("V116 OK")
'''+"''')\n"
exec(src)
