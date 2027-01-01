# v145 (Wahl Ramsis 01.01.2027): Combos. Jede einmal am Tag, höchstens 30 XP, ab 04.01.2027, 1 Arena-Punkt bei drei verschiedenen in einer Woche.
# python v145b.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip();H="2027-01-12"
    AUF,PL,LB,PF,AB,HF,KR,DE="Pünktlich aufgestanden","Tagesplanung gemacht","Lernblock (30 Min)","Probefragen / Karteikarten","Abendroutine (Zähne, Zwischenräume, Gesicht)","Handyfrei vor dem Schlafen (30 Min)","Krafttraining","Dehnen (10 Min)"
    def setze(log,auf=()):
        x=data();x["log"]=[{"id":"k%d"%i,"d":d,"a":a,"n":1,"note":""} for i,(d,a) in enumerate(log)];x["tasks"]=[{"id":"a%d"%i,"t":"Erfunden %d"%i,"due":"","frog":f,"moved":0,"done":d} for i,(d,f) in enumerate(auf)];x["dq"]={};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(hand=True,neu=True,bild=""):
        g=seite(H+"T20:30:00",**(HAND if hand else dict(w=1440,h=900,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('heute','plan'))"%V);g.wait_for_timeout(500)
        g.evaluate("document.querySelector('#quests').scrollIntoView()");g.wait_for_timeout(300);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit")
        if bild: # hohes Fenster, damit keine Leiste und kein Abendfenster über der Karte liegt
            vp=g.viewport_size;g.set_viewport_size({"width":vp["width"],"height":2600 if hand else 1500});g.evaluate("document.querySelector('#dlg').classList.remove('on');scrollTo(0,0)");g.wait_for_timeout(400);g.locator("#quests>.panel").first.screenshot(path=O+bild);g.set_viewport_size(vp);g.wait_for_timeout(200)
        return g
    def rechne(g,log,auf=[],heute=H):
        return g.evaluate("""async([v,log,auf,h])=>{const E=await import('./engine.js?v='+v),T=await import('./stand.js?v='+v);const D=E.normalize({log:log.map(([d,a],i)=>({id:'x'+i,d,a,n:1})),tasks:auf.map(([d,f],i)=>({id:'t'+i,t:'x',due:'',frog:f,moved:0,done:d}))});const r=E.compute(D,h).extra;return Object.fromEntries(r.days.filter(x=>x.kt.da.length).map(x=>[x.d,[x.kt.da,x.kxp,x.kt.arena,x.kt.teil]]))}""",[V,log,auf,heute])
    setze([(H,AUF),(H,PL),(H,LB),(H,PF),(H,KR),("2027-01-11",KR),("2027-01-11",DE)],[(H,True),(H,False)]);g=auf(bild="v145_kombo.png");t=g.inner_text("#kbo");print(t.replace("\n"," | "))
    ok("20 von 30 XP heute" in t and "2 von 3 Aufgaben" in t and "3 von 3 verschiedenen" in t and "Weitere Combos (2)" in t,t)
    # 1) Regeln: Deckel 30, gleicher Tag nur einmal, Frosch nötig, sieben volle Tage Pause, erster Eintrag zählt nicht als „wieder“
    R=rechne(g,[(H,KR),(H,KR),(H,DE),(H,AUF),(H,PL),(H,LB),(H,PF),(H,AB),(H,HF)]);ok(R[H][0]==["koerper","start","lernen","abend"] and R[H][1]==30 and R[H][3]=={"Körper":15,"Disziplin":10,"Geist":5} and R[H][2]==1,R)
    ok(rechne(g,[],[(H,False)]*3)=={},"ohne Frosch");ok(rechne(g,[],[(H,False),(H,False),(H,True)])[H][:2]==[["drei"],10],"mit Frosch")
    ok(rechne(g,[("2027-01-05",LB),(H,LB)])=={},"6 Tage Pause reichen nicht");ok(rechne(g,[("2027-01-04",LB),(H,LB)])[H][:2]==[["wieder"],10],"7 Tage Pause");ok(rechne(g,[(H,LB)])=={},"erster Eintrag")
    ok(rechne(g,[("2026-12-28","Wochenrückblick (Bosskampf)"),("2027-01-11","Wochenrückblick (Bosskampf)")])=={},"Wochenrückblick zählt nicht")
    # 2) Vor dem 04.01. bleibt alles, wie es war, Arena-Punkt nur einmal je Woche
    R=rechne(g,[("2027-01-03",KR),("2027-01-03",DE),("2027-01-03",AUF),("2027-01-03",PL)]);ok(R["2027-01-03"][:3]==[["koerper"],15,0],R)
    R=rechne(g,[("2027-01-05",AUF),("2027-01-05",PL),("2027-01-06",LB),("2027-01-06",PF),("2027-01-07",KR),("2027-01-07",DE),("2027-01-08",AB),("2027-01-08",HF)]);ok([R[d][2] for d in sorted(R)]==[0,0,1,0],R)
    a=g.evaluate("""async([v,L])=>{const E=await import('./engine.js?v='+v),T=await import('./stand.js?v='+v);const f=log=>T.gebaeude(E.compute(E.normalize({log:log.map(([d,a],i)=>({id:'x'+i,d,a,n:1}))}),'2027-01-12').extra,'2027-01-01').find(b=>b.id==='arena');return [f(L),f(L.slice(0,4))]}""",[V,[("2027-01-05",AUF),("2027-01-05",PL),("2027-01-06",LB),("2027-01-06",PF),("2027-01-07",KR),("2027-01-07",DE)]]);ok(json.dumps(a[0])!=json.dumps(a[1]) and "drei verschiedene Combos" in a[0]["how"],"Arena",a)
    # 3) In der App: eintragen schließt die Combo, löschen öffnet sie wieder
    xp=lambda:g.inner_text("#xpTot");g.evaluate("[...document.querySelectorAll('#agroups .abtn')].find(b=>b.dataset.a.startsWith('Dehnen')).click()");g.wait_for_timeout(900);ok("30 von 30 XP heute" in g.inner_text("#kbo"),g.inner_text("#kbo"));g.evaluate("document.querySelector('#undoBtn').click()");g.wait_for_timeout(900);ok("20 von 30 XP heute" in g.inner_text("#kbo"),"zurückgenommen");g.context.close()
    g=auf(hand=False,bild="v145_kombo_l.png");g.context.close();g=auf(neu=False);ok(g.locator("#kbo li").count()>=4,"altes Layout");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V145B OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
