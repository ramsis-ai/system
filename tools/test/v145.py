# v145 (Wunsch Ramsis 01.01.2027): Auswertung aus Essen, Gewicht, Training und Schlaf. Rechnung mit bekanntem Ergebnis, zu wenig Daten, kein klarer Unterschied, beide Layouts.
# python v145.py (nutzt zeitalter.py, erfundene Daten)
import datetime as dt,math
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip();H="2027-02-03";A=dt.date(2027,1,4) # Mittwoch, volle Wochen 4. bis 31. Januar
    tage=[(A+dt.timedelta(i)).isoformat() for i in range(28)];TR={d for i,d in enumerate(tage) if i%7 in (0,2,4)};nx=lambda d:(dt.date.fromisoformat(d)+dt.timedelta(1)).isoformat()
    def setze(n=28,klar=True,ziel=0):
        x=data();x["log"]=[{"id":"t%d"%i,"d":d,"a":"Sport gemacht" if i%2 else "Krafttraining","n":1,"note":""} for i,d in enumerate(sorted(TR))][:max(0,n//2)];x["sleep"]={"goal":{"hours":8,"wake":"","bed":""},"days":{}}
        # erfunden: 0,05 kg je Tag weniger, im Schnitt 2.100 kcal, also rund 2.485 kcal Verbrauch. Heute steht ein Ausreißer, der nicht zählen darf
        x["body"]={"weights":[{"d":d,"kg":round(75-.05*i+(.15 if i%2 else -.15),2)} for i,d in enumerate(tage[:n])]+[{"d":H,"kg":99}],"food":[{"d":d,"kcal":2100+(150 if i%2 else -150),"protein":(130 if d in TR and klar else 100)+(4 if i%3 else -8)} for i,d in enumerate(tage[:n]) if i!=5]+([{"d":tage[5],"kcal":300,"protein":5}] if n>5 else [])+[{"d":H,"kcal":9000,"protein":900}],
          "sleep":[{"d":nx(d),"min":(455 if d in TR and klar else 420)+(6 if i%3 else -12),"score":80} for i,d in enumerate(tage[:n])],"steps":[]}
        x["ess"]={"ziel":{"e":ziel} if ziel else {},"tage":{},"fav":[]};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(neu=True,hand=True,bild=""):
        g=seite(H+"T12:30:00",**(HAND if hand else dict(w=1440,h=900,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('koerper','ausw'))"%V)
        else:g.evaluate("document.querySelector('#auswertung').scrollIntoView()")
        g.wait_for_timeout(400);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");ok(not g.evaluate("/undefined|NaN|Infinity/.test(document.querySelector('#auswertung').textContent)"),"NaN")
        if bild:
            if hand:g.set_viewport_size({"width":390,"height":1750});g.evaluate("scrollTo(0,0)");g.wait_for_timeout(300)
            g.screenshot(path=O+bild)
        return g,g.inner_text("#auswertung")
    # 1) Genug Tage: Trend, Verbrauch, Eiweiß, Schlaf. Heute und der halbe Tag zählen nicht mit
    setze(ziel=120);g,t=auf(bild="v145_hand.png");print(t.replace("\n"," | "))
    ok(g.evaluate("document.documentElement.dataset.rmseite")=="koerper-ausw","Seite")
    for s in ["4.1. bis 31.1.","um 0,3 kg je Woche gesunken","Dein eigenes Ziel: 120 g","aus 12 Nächten","Gemessen von Garmin"]:ok(s in t,s)
    B=data()["body"];mi=lambda L:sum(L)/len(L);E1=[f["protein"] for f in B["food"] if f["d"] in TR];E2=[f["protein"] for f in B["food"] if f["d"] in tage and f["d"] not in TR and f["kcal"]>800];S1=[s["min"] for s in B["sleep"] if s["d"] in {nx(d) for d in TR}];S2=[s["min"] for s in B["sleep"] if s["d"] not in {nx(d) for d in TR}]
    ok(f"{round(mi(E1)-mi(E2))} g mehr Eiweiß" in t and f"{round(mi(S1)-mi(S2))} Minuten länger" in t,"Unterschiede",mi(E1)-mi(E2),mi(S1)-mi(S2))
    v=int(t.split("rund ")[1].split(" kcal")[0].replace(".",""));ok(abs(v-2485)<=75,"Verbrauch",v);ok("99,0" not in t and "9.000" not in t,"heute zählt nicht");g.context.close()
    g,t=auf(hand=False,bild="v145_laptop.png");g.context.close();g,t=auf(neu=False);ok("Minuten länger" in t,"altes Layout");g.context.close()
    # 2) Kein klarer Unterschied wird auch so gesagt
    setze(klar=False);g,t=auf();ok("ähnlich viel Eiweiß" in t and "ungefähr so lange" in t and "eigenes Ziel" not in t,t);g.context.close()
    # 3) Zu wenig Tage: zeigt, was fehlt, und keine Zahl zum Verbrauch
    setze(6);g,t=auf(bild="v145_leer.png");ok(t.count("fehlen noch Tage")==3 and "Verbrauch" not in t and "5 von 14" in t,t);g.context.close()
    setze(0);g,t=auf();ok(t.count("fehlen noch Tage")==3 and "0 von 14" in t,t)
    # 4) Rechnung direkt: Wochengrenze und Vergleich
    r=g.evaluate("""async v=>{const m=await import('./analyse.js?v='+v);return [m.zeitraum("2027-02-01"),m.zeitraum("2027-01-31"),m.vergleich([1,2,3,4],[1,2,3,4,5],1).ok,m.vergleich([100,200,100,200,100],[120,220,120,220,120],10).klar]}""",V)
    ok(r==[{"von":"2027-01-04","bis":"2027-01-31"},{"von":"2026-12-28","bis":"2027-01-24"},False,False],r);g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V145 OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
