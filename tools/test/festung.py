# Kriegsfestung (v112, Ramsis 28.12.2026): Clash-Tag beim Abhaken, Karte mit eigener Stufe ab Saison 2027. python festung.py (nutzt e2e.py aus /home/claude/t)
# Ein Tag zählt, wenn eine Aufgabe abgehakt wird und bei den Accounts mit Stern nichts offen ist, das heute abläuft. Erfundene Daten.
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')]
t='''
    Z="+01:00";ms=lambda iso:int(datetime.datetime.fromisoformat(iso+Z).timestamp()*1000)
    def neu(aend=None,stern=True,haupt=None,fleiss=True):
        D=mk(True)
        if fleiss: D["log"]+=[{"id":"J%d%d"%(i,j),"d":"2027-01-0%d"%i,"a":a,"n":10} for i in range(1,5) for j,a in enumerate(("Lernblock (30 Min)","Tagesplanung gemacht"))]  # genug XP, damit das Rathaus im Januar über Stufe 1 liegt
        a=D["coc"]["accts"][0];a["main"]=stern;a["mods"]={"rank":1};a["rankN"]=24;a.update(haupt or {})
        D["coc"]["accts"].append({"id":"a2","name":"Neben","mods":{"rank":1},"rankN":1,"rankDay":True,"builders":[]})
        if aend: aend(D)
        S["doc"]={"data":json.dumps(D)};S["ver"]+=1
    def at(iso):
        for o in b.contexts: o.close()
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich");c.expose_function("st",st);c.add_init_script("try{localStorage.setItem('sys_abend',new Date().toLocaleDateString('sv-SE'))}catch(e){}")
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("dialog",lambda d:d.accept());g.clock.install(time=iso+Z);g.goto("http://127.0.0.1:8123/index.html");g.clock.run_for(3000);g.wait_for_timeout(700);g.clock.run_for(1000);g.wait_for_timeout(300);return g
    coc=lambda:json.loads(S["doc"]["data"])["coc"]
    tage=lambda:sorted((coc().get("tage") or {}).keys())
    def tick(g,sel,zahl,soll):
        """Hakt ab und wartet, bis Zähler und Vermerk so gespeichert sind: zahl = (Account, Anfang des Schlüssels, Wert), soll = Liste der Clash-Tage"""
        assert g.locator(sel).count()==1,sel
        g.evaluate("s=>document.querySelector(s).click()",sel);n=0
        def da():
            d=coc().get("done",{}).get(zahl[0],{});return sum(v for k,v in d.items() if k.startswith(zahl[1]))==zahl[2] and tage()==soll
        while n<60:
            g.clock.run_for(200);g.wait_for_timeout(80);n+=1
            if n>=6 and da(): return
        raise AssertionError("nicht wie erwartet: %s done=%s tage=%s soll=%s"%(sel,json.dumps(coc().get("done")),tage(),soll))
    karte=lambda g:g.locator("#bc-festung").text_content()
    LW='[data-cocc^="a1|rk:"]';LT='[data-cocc^="a1|rkd:"]';NT='[data-cocc^="a2|rkd:"]';KR='[data-cocc^="a1|ck:"]'
    DI="2027-01-05";SO="2027-01-10"

    # 1) Prolog: Die Festung wächst mit dem Rathaus, die Karte zeigt keine eigenen Punkte
    neu(fleiss=False);g=at("2026-12-28T10:00:00");assert "Clash-Tag" not in g.locator("#cocInfo").text_content() and "Ab Saison 2027 wächst die Kriegsfestung" in g.locator("#cocBody").text_content();k=karte(g);print("Prolog:",k[:120]);assert "Wächst mit dem Rathaus" in k and "Normaltempo" not in k

    # 2) Saison 2027, Dienstag: Liga pro Woche läuft heute nicht ab. Abhaken reicht, der Neben-Account ohne Stern hält nichts auf
    neu();g=at(DI+"T10:00:00");k=karte(g);print("Start 2027:",k[:220]);assert "Stufe 1" in k and "5 Tage pro Woche" in k and "noch 2,5 Tage bis Level 2" in k and "Wächst mit dem Rathaus" not in k
    assert g.locator(NT).count()==1 and tage()==[]
    tick(g,LW,("a1","rk:",1),[DI]);k=karte(g);print("nach dem Abhaken:",k[:220]);assert "noch 1,5 Tage bis Level 2" in k
    tick(g,LW,("a1","rk:",2),[DI])

    # 3) Liga pro Tag läuft heute ab: erst wenn alles gemacht ist, zählt der Tag. Zurück auf 0 nimmt den Vermerk wieder weg
    neu(haupt={"rankN":2,"rankDay":True});g=at(DI+"T10:00:00")
    info=lambda g:g.locator("#cocInfo").text_content()
    assert "läuft noch etwas ab" in info(g),info(g)
    tick(g,LT,("a1","rkd:",1),[]);assert "läuft noch etwas ab" in info(g),info(g)
    tick(g,LT,("a1","rkd:",2),[DI]);assert "Clash-Tag ✓" in info(g) and "läuft noch" not in info(g),info(g)
    tick(g,LT,("a1","rkd:",0),[]);assert "Clash-Tag ✓" not in info(g),info(g)

    # 4) Sonntag: Die Wochenaufgabe läuft heute ab
    neu(haupt={"rankN":2});g=at(SO+"T10:00:00")
    tick(g,LW,("a1","rk:",1),[]);tick(g,LW,("a1","rk:",2),[SO])

    # 5) Kampftag endet heute: Die Kriegsangriffe gehören dazu. Endet er erst morgen, halten sie den Tag nicht auf
    def krieg(start): return lambda D:(D["coc"]["accts"][0]["mods"].update(ck=1),D["coc"].update(warAt=ms(start),warAnchor=start[:10]))
    neu(krieg("2027-01-04T20:00:00"));g=at(DI+"T10:00:00");assert g.locator(KR).count()==1,g.locator("#cocBody").text_content()[:400]
    tick(g,LW,("a1","rk:",1),[]);tick(g,KR,("a1","ck:",1),[]);tick(g,KR,("a1","ck:",2),[DI])
    neu(krieg("2027-01-05T08:00:00"));g=at(DI+"T10:00:00");assert g.locator(KR).count()==1
    tick(g,LW,("a1","rk:",1),[DI])

    # 6) Kein Account mit Stern: Dann entscheiden alle, hier hält die Tages-Liga des zweiten Accounts den Tag auf
    # Ohne XP im Januar steht das Rathaus auf Stufe 1, die Festung wartet dort und sagt das auch
    neu(stern=False,fleiss=False);g=at(DI+"T10:00:00");k=karte(g);assert "Stufe 1" in k and "Steht auf der Stufe des Rathauses" in k,k
    tick(g,LW,("a1","rk:",1),[]);tick(g,NT,("a2","rkd:",1),[DI])

    # 7) Der Vermerk bleibt über den Tag hinaus stehen, ein neuer Tag kommt dazu
    neu(lambda D:D["coc"].update(tage={DI:1}));g=at("2027-01-06T10:00:00")
    tick(g,LW,("a1","rk:",1),[DI,"2027-01-06"]);k=karte(g);print("zwei Clash-Tage:",k[:220]);assert "noch 0,5 Tage bis Level 2" in k
    print("errs",errs);assert not errs;b.close();print("FESTUNG OK")
'''
exec(pre+t)
