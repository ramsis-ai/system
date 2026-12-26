# v106: Etappen im Fleißpfad (4 Mini-Aufgaben, dann ein Boss-Level). python etappe.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth");setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    A=["Krafttraining","Tagesplanung gemacht","Lernblock (30 Min)","Ernährungsgewohnheit gehalten","Abendroutine (Zähne, Zwischenräume, Gesicht)"]
    def a(x):
        x["dq"]={f"2027-01-{d:02d}":["bew","plan","lern","ern","abend"] for d in range(1,21)};x["evClaim"]={};x["inv"].update({"seelen":0})
        x["log"]+=[{"id":f"q{d}{i}","d":f"2027-01-{d:02d}","a":h,"n":1} for d in (10,11,12) for i,h in enumerate(A[:3])]
    setz(a);g=seite("2027-01-12T18:00:00",**HAND);g.wait_for_timeout(2500);weg(g);tu(g,"#fleissK [data-ruhm=pfad]");ok(g.locator(".etl span").count()==5 and g.locator(".etl .jetzt").count()==1);T0=g.inner_text(".etc b");tu(g,"[data-alltag='etp:neu']");T1=g.inner_text(".etc b");ok(T0!=T1,T0,T1);print("Level 1:",T0,"|",T1);g.evaluate("document.querySelector('.etp').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"e_level.png")
    n0=len(data()["log"]);tu(g,"[data-alltag='etp:ok']");d=data();ok(d["evClaim"]["lv:2027:1"]["t"]==T1 and len(d["log"])==n0+1 and d["log"][-1]["a"]=="Mini-Challenge" and d["log"][-1]["note"]==T1,d["evClaim"]);ok("Level 2" in g.inner_text(".etc"));tu(g,"[data-alltag='etp:ok']");ok("Für heute reicht es" in g.inner_text(".etp") and g.locator("[data-alltag='etp:ok']").count()==0,g.inner_text(".etp"));ok(breit(g));g.context.close()
    # Boss-Level: 4 Level an früheren Tagen, Stärke 9 aus den letzten 3 Tagen
    def b4(x):x["evClaim"]={f"lv:2027:{i}":{"d":f"2027-01-{9+i//3:02d}","t":"x"} for i in range(1,5)}
    setz(b4);g=seite("2027-01-12T18:00:00",**HAND);g.wait_for_timeout(2500);weg(g);tu(g,"#fleissK [data-ruhm=pfad]");T=g.inner_text(".etp");ok("Boss-Level 5" in T and "Deine Stärke: 9" in T and "6 Leben" in T and g.locator(".etl .hat").count()==4,T);g.evaluate("document.querySelector('.etp').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path=O+"e_boss.png");s0=data()["inv"]["seelen"];tu(g,"[data-alltag='etp:kampf']");g.wait_for_timeout(700);g.screenshot(path=O+"e_kampf1.png");g.wait_for_timeout(3600);g.screenshot(path=O+"e_kampf2.png");d=data();ok(d["evClaim"]["lv:2027:5"]["l"]["seelen"]==1 and d["inv"]["seelen"]==s0+1,d["evClaim"]["lv:2027:5"]);ok("Besiegt" in g.inner_text("#dlgB"));tu(g,"#dlgB [data-zu]");ok("Etappe 2" in g.inner_text(".etp") and "Level 6" in g.inner_text(".etp"));ok(breit(g));g.context.close()
    # zu schwach: eine Woche später ohne Einträge
    setz(b4);g=seite("2027-01-19T18:00:00",**HAND);g.wait_for_timeout(2500);weg(g);tu(g,"#fleissK [data-ruhm=pfad]");T=g.inner_text(".etp");ok("Dir fehlen noch 6 Treffer" in T and g.locator("[data-alltag='etp:kampf']").count()==0,T);g.context.close()
    # Dezember: Probe
    g=seite("2026-12-27T10:00:00");g.wait_for_timeout(2500);weg(g);tu(g,"#fleissK [data-ruhm=pfad]");ok("Probe" in g.inner_text(".etp"));g.context.close()
    print("errs",errs);assert not errs;b.close();print("ETAPPE OK")
'''+"''')\n"
exec(src)
