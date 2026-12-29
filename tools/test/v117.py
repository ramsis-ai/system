# v117 (Ramsis 29.12.2026): Ablauf im Tagesplan und Töne. Freie Zeilen zum Abhaken unter den drei Prioritäten, ohne XP und ohne dass Aufgaben entstehen. python v117.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    plan=lambda d="2027-01-20":data()["plans"].get(d)
    hb=lambda g:g.inner_text('#hbar [data-hziel="dayplan"]').replace("\n"," ")
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    HEUTE="2027-01-20"
    def leer(x): x["plans"]={};x["evClaim"]={}
    setz(leer);N0=len(data()["tasks"])

    # 1) Ohne Frosch und ohne Ablauf wird nichts gespeichert
    g=seite(HEUTE+"T10:00:00",reduced_motion="reduce");weg(g);ok(g.locator("#dpAb").count()==1 and g.locator("#dpAbV").count()==0);tu(g,"#dpGo");ok(plan() is None,plan())

    # 2) Nur ein Ablauf: Leerzeilen und Doppeltes fallen weg, es entsteht keine Aufgabe, die Planung zählt einmal
    g.fill("#dpAb","Lernen\n\n  Telefonat  \nLernen\nPacken");tu(g,"#dpGo");P=plan();print("Plan:",P)
    ok(P and P["ids"]==[] and [a["t"] for a in P["ab"]]==["Lernen","Telefonat","Packen"] and all(a["ok"]=="" and a["id"] for a in P["ab"]),P)
    ok(len(data()["tasks"])==N0,"aus dem Ablauf wird keine Aufgabe");ok(sum(1 for r in data()["log"] if r["a"]=="Tagesplanung gemacht" and r["d"]==HEUTE)==1)
    T=g.inner_text("#dpBody");print("Ansicht:",T.replace("\n"," / ")[:300]);ok("ABLAUF" in T.upper() and "Telefonat" in T and "0 von 3 erledigt" in T and "gibt es nicht mehr" not in T,T);ok(g.locator("#dpBody [data-ab]").count()==3);ok("0 von 3" in hb(g),hb(g))

    # 3) Abhaken: ohne XP und ohne Logeintrag, lässt sich zurücknehmen
    L1=len(data()["log"]);i1=P["ab"][1]["id"];hak='#dpBody [data-ab="%s"]'%i1;tu(g,hak);P=plan();ok(P["ab"][1]["ok"] and not P["ab"][0]["ok"],P);ok(len(data()["log"])==L1,"Haken gibt keinen Eintrag")
    ok("1 von 3" in hb(g) and "1 von 3 erledigt" in g.inner_text("#dpBody"),hb(g));ok(g.locator("#dpBody li.done").count()==1)
    tu(g,hak);ok(plan()["ab"][1]["ok"]=="",plan());tu(g,hak);ok(plan()["ab"][1]["ok"])

    # 4) Plan ändern: Haken bleiben an gleichen Zeilen, ein Frosch kommt dazu, höchstens 12 Zeilen mit je 80 Zeichen
    tu(g,"#dpEditB");ok(g.input_value("#dpAb")=="Lernen\nTelefonat\nPacken",g.input_value("#dpAb"))
    g.fill("#dpAb","Telefonat\nLernen\n"+"y"*120+"\n"+"\n".join("Punkt %d"%i for i in range(14)));g.fill("#dpN0","Frosch-Aufgabe");tu(g,"#dpGo");P=plan()
    ok(len(P["ab"])==12 and P["ab"][0]["t"]=="Telefonat" and P["ab"][0]["ok"] and P["ab"][0]["id"]==i1 and P["ab"][1]["ok"]=="" and P["ab"][2]["t"]=="y"*80 and P["ab"][11]["t"]=="Punkt 8",P)
    ok(len(P["ids"])==1 and len(data()["tasks"])==N0+1,P);T=g.inner_text("#dpBody");ok("Frosch-Aufgabe" in T and "1 von 13 erledigt" in T,T);ok("1 von 13" in hb(g),hb(g));ok(breit(g));g.context.close()

    # 5) Am Abend am Handy: der Abschluss nennt das Offene, der Plan für morgen holt es mit einem Tipp, ohne Haken und mit eigenen Kennungen
    def zwei(x): x["plans"]={HEUTE:{"ids":[],"ab":[{"id":"a1","t":"Lernen","ok":"2027-01-20T09:00:00.000Z"},{"id":"a2","t":"Telefonat","ok":""},{"id":"a3","t":"Packen","ok":""}],"step":"","time":"","at":"2027-01-20T08:00:00.000Z"}}
    setz(zwei);g=seite(HEUTE+"T18:00:00",reduced_motion="reduce",**HAND);weg(g);T=g.inner_text("#dpBody");ok("1 von 3 erledigt" in T,T);ok(breit(g))
    g.evaluate("document.querySelector('#dayplan').scrollIntoView()");g.wait_for_timeout(400);g.screenshot(path=O+"v117_plan_handy.png")
    tu(g,"#dpClose");T=g.inner_text("#dlgB");ok("Offen im Ablauf: Telefonat · Packen" in T,T);g.evaluate("document.querySelector('#dlg').classList.remove('on')")
    tu(g,"#dpTomB");ok(g.locator("#dpAbV").count()==1 and "(2)" in g.inner_text("#dpAbV") and "heute" in g.inner_text("#dpAbV"),g.inner_text("#dpBody"))
    g.fill("#dpAb","Einkaufen");tu(g,"#dpAbV");ok(g.input_value("#dpAb")=="Einkaufen\nTelefonat\nPacken" and g.locator("#dpAbV").count()==0,g.input_value("#dpAb"))
    g.evaluate("document.querySelector('#dpAb').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"v117_morgen_handy.png");ok(breit(g))
    tu(g,"#dpGo");M=plan("2027-01-21");ok(M and [a["t"] for a in M["ab"]]==["Einkaufen","Telefonat","Packen"] and all(a["ok"]=="" for a in M["ab"]) and {a["id"] for a in M["ab"]}.isdisjoint({"a1","a2","a3"}),M)
    ok(plan()["ab"][1]["ok"]=="" and plan()["ab"][0]["ok"],plan());g.context.close()

    # 6) Am nächsten Morgen ohne Plan lässt sich das Offene von gestern holen. Ein abgeschlossener Tag zeigt Offenes als offen und hat keine Knöpfe mehr
    def zu(x): zwei(x);x["plans"][HEUTE]["closed"]=True
    setz(zu);g=seite("2027-01-21T08:00:00",reduced_motion="reduce");weg(g);ok("gestern" in g.inner_text("#dpAbV") and "(2)" in g.inner_text("#dpAbV"),g.inner_text("#dpBody"));g.context.close()
    g=seite(HEUTE+"T21:00:00",reduced_motion="reduce");weg(g);T=g.inner_text("#dpBody");ok("Tag abgeschlossen" in T and "1 von 3 erledigt" in T and T.count("offen")>=2 and g.locator("#dpBody [data-ab]").count()==0,T);g.context.close()

    # 7) Alte Pläne ohne Ablauf sehen aus wie bisher
    def alt(x): x["plans"]={HEUTE:{"ids":["t0"],"step":"","time":"","at":"2027-01-20T08:00:00.000Z"}}
    setz(alt);g=seite(HEUTE+"T10:00:00",reduced_motion="reduce");weg(g);T=g.inner_text("#dpBody");ok("ABLAUF" not in T.upper() and "1 von 1 erledigt" in T,T);ok("1 von 1" in hb(g),hb(g));g.context.close()

    # 8) Töne (erzeugt mit Higgsfield): Vorgabe aus, der Schalter im Kopf gilt für dieses Gerät. Einschalten, Haken und Tagesabschluss spielen den passenden Ton, Zurücknehmen keinen.
    #    Fehlt eine Datei in snd/, landet sie über die Antwort 404 in errs
    sp=lambda g:g.evaluate("import('./ton.js?v='+document.querySelector('script[src^=\"app.js\"]').getAttribute('src').split('v=')[1]).then(m=>[...m.gespielt])")
    setz(zwei);g=seite(HEUTE+"T18:00:00",reduced_motion="reduce");weg(g)
    ok(g.inner_text("#tonBtn")=="🔕 Ton aus" and g.get_attribute("#tonBtn","aria-pressed")=="false");tu(g,'#dpBody [data-ab="a2"]');ok(sp(g)==[] and plan()["ab"][1]["ok"],sp(g))
    tu(g,"#tonBtn");g.wait_for_timeout(1500);ok(g.inner_text("#tonBtn")=="🔔 Ton an" and g.get_attribute("#tonBtn","aria-pressed")=="true" and g.evaluate("localStorage.getItem('sys_ton')")=="1")
    G=g.evaluate("import('./ton.js?v='+document.querySelector('script[src^=\"app.js\"]').getAttribute('src').split('v=')[1]).then(m=>m.geladen().sort())");print("geladen:",G);ok(len(G)==9,G);ok(sp(g)==["eintrag"],sp(g))
    tu(g,'#dpBody [data-ab="a3"]');ok(sp(g)==["eintrag","haken"],sp(g));tu(g,'#dpBody [data-ab="a3"]');ok(sp(g)==["eintrag","haken"],sp(g))
    tu(g,"#dpClose");tu(g,"#dpEnd");g.wait_for_timeout(600);T=sp(g);print("gespielt:",T);ok(T[2]=="abend" and (len(T)==3 or T[3]!="eintrag"),T)
    g.reload();g.wait_for_timeout(2600);ok(g.inner_text("#tonBtn")=="🔔 Ton an");tu(g,"#tonBtn");ok(g.evaluate("localStorage.getItem('sys_ton')")=="0" and g.inner_text("#tonBtn")=="🔕 Ton aus");g.context.close()
    print("errs",errs);assert not errs;b.close();print("V117 OK")
'''+"''')\n"
exec(src)
