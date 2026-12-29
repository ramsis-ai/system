# v115 (Ramsis 29.12.2026): Leiste ganz oben, Liga aussetzen, Monatsboss in der Arena. python v115.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    felder=lambda g:g.evaluate("[...document.querySelectorAll('#hbar .hbf')].map(b=>[b.dataset.hziel,b.querySelector('small').textContent,b.querySelector('b').textContent,b.className])")
    oben=lambda g,s:g.evaluate("s=>Math.round(document.querySelector(s).getBoundingClientRect().top)",s)
    ZEIT="2027-01-20T18:00:00";HEUTE="2027-01-20";auf=lambda **k:seite(ZEIT,reduced_motion="reduce",**k)
    def grund(x):
        import datetime as dt
        d=dt.date(2027,1,1);k=0;x["evClaim"]={}
        while d<dt.date(2027,1,20):
            for h in ("Krafttraining","Tagesplanung gemacht","Lernblock (30 Min)"): k+=1;x["log"].append({"id":"g%d"%k,"d":d.isoformat(),"a":h,"n":1})
            d+=dt.timedelta(1)
    setz(grund)

    # 1) Leiste: drei Felder mit dem Stand von heute, fest am oberen Rand, Antippen springt zum Bereich
    g=auf(**HAND);weg(g);F=felder(g);print("Leiste:",F)
    ok([f[0] for f in F]==["dayplan","quests","woop"] and [f[1] for f in F]==["Tagesplan","Tägliche Quest","Session"],F)
    ok(F[0][2]=="offen" and F[2][2]=="keine" and F[1][2].endswith(" von 5"),F);n=g.inner_text("#dqNote");ok(n.startswith(F[1][2].replace("✓ ","")) or "abgeschlossen" in n,F[1],n)
    g.evaluate("scrollTo(0,2500)");g.wait_for_timeout(300);ok(oben(g,"#hbar")==0,"Leiste klebt nicht oben",oben(g,"#hbar"));g.screenshot(path=O+"v115_leiste_handy.png")
    h=g.evaluate("document.querySelector('#hbar').offsetHeight");print("Höhe der Leiste:",h);ok(30<=h<=64,h)
    for z,s in (("woop","#woop"),("dayplan","#dayplan .panel"),("quests","#quests .panel")):
        tu(g,'#hbar [data-hziel="%s"]'%z);y=oben(g,s);ok(0<=y-h<=40,"Sprung",z,y,h)
    g.context.close()
    # Mit Plan, laufender Session und eingeklapptem Bereich
    def mit(x):
        x["tasks"]+=[{"id":"p1","t":"Frosch","due":HEUTE,"done":""},{"id":"p2","t":"Zwei","due":HEUTE,"done":HEUTE}];x["plans"]={HEUTE:{"ids":["p1","p2"],"step":"","time":""}}
        x["woop"]=[{"id":"w1","d":HEUTE,"t":"17:30","ts":0,"k":"lern","w":"Kapitel 3","o":"","ob":"Handy","p":"weglegen","res":""}];x.setdefault("ui",{}).setdefault("col",{})["woop"]=True
    setz(mit);g=auf(**HAND);weg(g);F=felder(g);print("Leiste mit Plan und Session:",F)
    ok(F[0][2]=="1 von 2" and "teil" in F[0][3] and F[2][2]=="läuft" and "teil" in F[2][3],F);ok(data()["ui"]["col"].get("woop"))
    tu(g,'#hbar [data-hziel="woop"]');g.wait_for_timeout(1500);ok(not data()["ui"].get("col",{}).get("woop"),"eingeklappter Bereich geht auf",data()["ui"].get("col"));ok(0<=oben(g,"#woop")-h<=40,oben(g,"#woop"))
    g.context.close()
    def fertig(x): x["woop"][0]["res"]="kam nicht";x["plans"][HEUTE]["closed"]=True
    setz(fertig);g=auf();weg(g);F=felder(g);print("Leiste am Abend (Laptop):",F);ok(F[0][2]=="✓ fertig" and "ok" in F[0][3] and F[2][2]=="✓ 1 heute" and "ok" in F[2][3],F);g.screenshot(path=O+"v115_leiste_laptop.png",clip={"x":0,"y":0,"width":1300,"height":420})

    # 2) Liga: laufende Woche aussetzen und wieder mitspielen
    tu(g,"#fleissK [data-ruhm=liga]")
    if g.locator("#ruB [data-alltag='liga:hol']").count(): tu(g,"#ruB [data-alltag='liga:hol']");g.wait_for_timeout(900)  # offene Belohnungen zuerst, sonst zeigt die Karte „Belohnung wartet“
    T=g.inner_text("#ruB");ok("Diese Woche aussetzen" in T and g.locator("#ruB .lgaus").count()==1 and g.locator("#ruB .lgs .paus").count()==0,T[:400])
    tu(g,"#ruB [data-alltag='liga:aus']");g.wait_for_timeout(1200);T=g.inner_text("#ruB");print("Liga ausgesetzt:",data()["ui"].get("ligaAus"),"|",g.inner_text("#ruB .lgaus").replace("\n"," | ")[:160])
    ok(data()["ui"].get("ligaAus")=={"2027-01-18":1},data()["ui"].get("ligaAus"));ok("Du setzt diese Woche aus" in T and "Doch mitspielen" in T and g.locator("#ruB .lgs .paus").count()==1 and g.locator("#ruB .lgs .paus.hier").count()==1,T[:500])
    ok(not g.evaluate("/undefined|NaN|\\[object/.test(document.querySelector('#ruB').innerHTML)"));g.screenshot(path=O+"v115_liga_aus.png");ok("diese Woche ausgesetzt" in g.inner_text("#fleissK"),g.inner_text("#fleissK"))
    tu(g,"#ruB [data-alltag='liga:an']");g.wait_for_timeout(1200);ok(not data()["ui"].get("ligaAus"),data()["ui"].get("ligaAus"));ok(g.locator("#ruB .lgs .paus").count()==0 and "Diese Woche aussetzen" in g.inner_text("#ruB"))
    g.context.close()
    # In der Probe-Saison vor dem 04.01. gibt es nichts auszusetzen
    g=seite("2026-12-29T13:00:00");weg(g);tu(g,"#fleissK [data-ruhm=liga]");ok(g.locator("#ruB .lgaus").count()==0 and "Probe-Saison" in g.inner_text("#ruB"));g.context.close()

    # 3) Monatsboss besiegt: 4 Punkte in der Arena am Tag des Sieges. Alte Zählweise (jede Einheit ein Treffer) und neue (v: 2, Haupttat 3 Schaden)
    def boss(hp,v=None):
        def f(x):
            x["log"]=[r for r in x["log"] if not r["id"].startswith("pf")]+[{"id":"pf%d"%i,"d":"2027-01-1%d"%i,"a":"Parfüm getestet","n":1} for i in range(3)]
            x["ibosses"]=[{"id":"b1","month":"2027-01","name":"Der Parfumeur","ic":"🧪","type":"Parfum","act":"Parfüm getestet","hp":hp,"xp":15,"kind":"log","area":"frei",**({"v":v} if v else {})}]
        return f
    A={}
    for name,hp,v in (("alt, besiegt",3,None),("alt, lebt",9,None),("neu, besiegt",9,2),("neu, lebt",60,2)):
        setz(boss(hp,v));g=auf();weg(g);A[name]=karte(g)["arena"];print("Arena,",name+":",A[name]);g.context.close()
    ok(A["alt, besiegt"]!=A["alt, lebt"] and A["neu, besiegt"]!=A["neu, lebt"] and A["alt, lebt"]==A["neu, lebt"] and A["alt, besiegt"]==A["neu, besiegt"],A)
    print("errs",errs);assert not errs;b.close();print("V115 OK")
'''+"''')\n"
exec(src)
