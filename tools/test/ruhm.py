# Ruhmeshalle: Rechnung von „Du gegen dich“ an mehreren Tagen, Ansicht auf Handy und Laptop, speichert nichts. python ruhm.py (nutzt zeitalter.py aus /home/claude/t)
src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute')
exec(src[:i]+r'''
    x=json.loads(S["doc"]["data"]);x["ibosses"]=[{"id":"b1","month":"2026-11","name":"Der Netzwerker","ic":"🤝","type":"Vortrag","act":"Vortrag geübt + aufgenommen","hp":3,"xp":30,"kind":"log"},{"id":"b2","month":"2026-12","name":"Der <Koloss>","ic":"🗿","type":"Training","act":"Krafttraining","hp":400,"xp":30,"kind":"log"}]
    x["evClaim"]={"comeback2026-11-20":{"d":"2026-11-28","box":1},"momentum2026-12-01":{"d":"2026-12-04","essenz":50},"momentum2026-12-09":{"d":"2026-12-12","essenz":50}}
    x["yg"]={"2027":{"from":"2026-12-21","goals":[{"id":"g1","ic":"💪","title":"Fit","area":"koerper","acts":["Krafttraining"],"target":3,"wk":{},"ms":[{"t":"E%d"%i,"d":"2027-01-05" if i==0 else ""} for i in range(12)]}]}}
    S["doc"]["data"]=json.dumps(x);S["ver"]+=1;START=json.dumps(S["doc"])
    # Rechnung direkt im Modul prüfen, mit bekannten Zahlen
    U=lambda g,heute,log,spend=():g.evaluate("""async([t,log,spend])=>{const E=await import('/engine.js?v='+document.querySelector('script[src*=app]').src.split('v=')[1]),R=await import('/ruhm.js?v='+document.querySelector('script[src*=app]').src.split('v=')[1]);
      const X=E.compute(E.normalize({log:log.map((l,i)=>({id:'i'+i,d:l[0],a:l[1],n:l[2]||1})),spend:spend.map((d,i)=>({id:'s'+i,d,what:'x',amt:3,cat:'Sonstiges'}))}),t).extra;const o=z=>Object.fromEntries(z.map(r=>[r.id,[r.jetzt,r.alt,r.u,r.fehlt,r.zuvor]]));const w=R.woche(X),m=R.monat(X);return {t:X.today,w:o(w.z),wn:w.wochen,tage:w.tage,m:o(m.z),mda:m.da,kurz:m.kurz,ab:m.ab,b:R.bestwerte(X)}}""",[heute,log,list(spend)])
    g=seite("2026-12-23T11:00:00")
    K="Krafttraining";L_="Lernblock (30 Min)"
    # Mittwoch 23.12.: je Vorwoche nur Mo bis Mi, Do bis So zählt nicht
    r=U(g,"2026-12-23",[["2026-12-21",K],["2026-12-23",K],["2026-12-14",K],["2026-12-17",K,5],["2026-12-07",K],["2026-11-30",K],["2026-11-23",K],["2026-11-16",K,9],["2026-12-22",L_],["2026-12-15",L_,4],["2026-12-09",L_,4]],["2026-12-21","2026-12-14"])
    print(r["t"],r["w"]);assert r["t"]=="2026-12-23" and r["wn"]==4 and r["tage"]==3 and r["w"]["train"]==[2,1,"ueber",0,1] and r["w"]["lern"]==[1,2,"unter",1,4],r["w"]
    assert r["w"]["kons"]==[1,1.75,"unter",1,1],r["w"]["kons"] # Mo und Di, heute zählt noch nicht
    assert r["m"]["train"]==[9,10,"unter",1,None] and r["ab"]=="2026-11-02",(r["m"],r["ab"])
    # Montag: kein Vergleich für ausgabenfreie Tage; erste Woche: kein Schnitt; zweiter Monat fehlt
    r=U(g,"2026-12-21",[["2026-12-21",K]]);assert r["tage"]==1 and "kons" not in r["w"]
    r=U(g,"2026-11-04",[["2026-11-03",K]]);assert r["wn"]==0 and r["w"]=={} and not r["mda"] and r["m"]=={}
    r=U(g,"2026-11-11",[["2026-11-03",K]]);assert r["wn"]==1 and r["w"]["train"][:3]==[0,1,"unter"]
    # Monatsende: 31.03. gegen den ganzen Februar, 01.01. gegen den 01.12.
    r=U(g,"2027-03-31",[["2027-02-28",K],["2027-03-31",K]]);assert r["kurz"]==28 and r["m"]["train"][:3]==[1,1,"gleich"] and r["m"]["kons"][:2]==[30,28],r["m"]
    r=U(g,"2027-01-01",[["2026-12-01",K,2],["2026-12-02",K,7]]);assert r["m"]["train"][:2]==[0,2] and "kons" not in r["m"],r["m"]
    r=U(g,"2026-12-23",[]);assert all(v[2]=="" for k,v in r["w"].items() if k!="kons") and [x["art"] for x in r["b"]]==["serie"],r["b"]
    # Bestwerte: erster Rekord bleibt bei Gleichstand, laufende Woche kann Rekord sein
    r=U(g,"2026-12-23",[["2026-12-01",K,2],["2026-12-08",K,2],["2026-12-22",K,3]]);B={x["n"]:x for x in r["b"]};assert B["Meiste Trainings"]["d"]=="2026-12-21" and B["Meiste Trainings"]["v"]==3 and B["Bester Tag"]["d"]=="2026-12-22",B
    # Ansicht: öffnen, umschalten, schließen, nichts gespeichert
    g.wait_for_timeout(1200);v=S["ver"];vor=S["doc"]["data"];tx=lambda q:q.inner_text("#ruB")
    def ok(q,n):
        t=tx(q);assert not __import__("re").search("undefined|NaN|Invalid|null",t),t;assert q.evaluate("(()=>{const b=document.querySelector('#ruhm');return b.scrollWidth<=b.clientWidth+1&&[...document.querySelectorAll('#ruB *')].every(e=>e.getBoundingClientRect().right<=innerWidth+1)})()"),"zu breit "+n;q.screenshot(path=O+"ru_"+n+".png");return t
    g.click("#bcards [data-ruhm]");t=ok(g,"laptop");assert "deinem Schnitt" in t and "Deine Bestwerte" in t;g.keyboard.press("Escape");assert not g.locator("#ruhm.on").count()
    m=seite("2026-12-23T12:00:00",**HAND);m.locator("#bcards [data-ruhm]").scroll_into_view_if_needed();m.screenshot(path=O+"ru_karte.png");m.tap("#bcards [data-ruhm]");m.wait_for_timeout(200);print(ok(m,"woche"))
    m.tap("[data-ruhmz=monat]");t=ok(m,"monat");assert "gleichen Tagen im November" in t and "02.11.2026" in t;m.evaluate("document.querySelector('#ruhm').scrollTop=9999");m.wait_for_timeout(150);m.screenshot(path=O+"ru_best.png");m.evaluate("document.querySelector('#ruhm').scrollTop=0")
    m.tap("#ruB [data-ruhm=siege]");t=ok(m,"siege");print(t);assert "Der Netzwerker" in t and "Der <Koloss>" in t and "Kampf läuft" in t and "Momentum" in t and "2×" in t and "1/12" in t
    m.tap("#ruX");assert not m.locator("#ruhm.on").count();m.wait_for_timeout(500);assert S["doc"]["data"]==vor and S["ver"]==v,"Ansicht hat gespeichert";m.context.close();g.context.close()
    # leeres Konto und Jahreswechsel
    y=json.loads(vor);y["log"]=[];y["tasks"]=[];y["ibosses"]=[];y["evClaim"]={};y["yg"]={};S["doc"]={"data":json.dumps(y)};S["ver"]+=1;m=seite("2026-12-23T12:00:00",**HAND);m.tap("#bcards [data-ruhm]");print(ok(m,"leer")[:300]);m.tap("#ruB [data-ruhm=siege]");assert "Noch kein Monatsboss" in ok(m,"leer2");m.context.close()
    S["doc"]=json.loads(START);S["ver"]+=1
    for z in("2027-01-01T09:00:00","2027-01-12T18:00:00"):
        m=seite(z,**HAND);m.wait_for_timeout(500);m.evaluate("document.querySelector('#bcards [data-ruhm]').click()");ok(m,"j1");m.tap("[data-ruhmz=monat]");assert "Dezember" in ok(m,"j2");m.tap("#ruB [data-ruhm=siege]");assert "Prolog 2026" in ok(m,"j3");m.context.close()
    print("errs",errs);assert not errs;b.close();print("RUHM OK")
'''+"''')\n")
