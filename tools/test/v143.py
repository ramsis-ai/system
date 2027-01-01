# v143 (Wunsch Ramsis 01.01.2027): Wiederkehrende Aufgaben mit Enddatum, zum Beispiel für die CWL-Woche. Anlegen, abhaken bis zum Ende, auslassen, nachträglich ändern, falsches Datum, ohne Ende wie bisher.
# python v143.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip()
    x=data();x["tasks"]=[{"id":"alt","t":"Ohne Ende","due":"2027-01-05","sched":"2027-01-05","rep":"1d","done":""}];S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(tag,neu=True,hand=True):
        g=seite(tag+"T12:30:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('auf','auf'))"%V)
        g.wait_for_timeout(400);return g
    T=lambda n,offen=True:[t for t in data()["tasks"] if t["t"]==n and (not offen or not t["done"])]
    W=lambda g:g.wait_for_timeout(900)
    tippe=lambda g,id,k:(g.evaluate("([i,k])=>document.querySelector(`#taskList [data-t=\"${k}\"][data-id=\"${i}\"]`).click()",[id,k]),g.wait_for_timeout(300))
    zu=lambda g:g.evaluate("document.querySelector('#toast').classList.remove('on','act')")
    # 1) Anlegen: Enddatum erscheint nur bei einer Wiederholung, ein falsches Datum legt nichts an und lässt alles stehen
    g=auf("2027-01-05");B=g.locator("#tRepBox [data-rbis]");ok(not B.is_visible(),"einmalig ohne Enddatum");g.fill("#tText","Bases verteilen");g.select_option("#tRepBox [data-rp]","1d");ok(B.is_visible(),"Enddatum sichtbar")
    B.fill("2027-01-04");g.evaluate("document.querySelector('#taskForm').requestSubmit()");W(g);ok(not T("Bases verteilen") and "Vergangenheit" in g.inner_text("#toast") and g.input_value("#tText")=="Bases verteilen",g.inner_text("#toast"))
    g.fill("#tDue","2027-01-08");B.fill("2027-01-07");g.evaluate("document.querySelector('#taskForm').requestSubmit()");W(g);ok(not T("Bases verteilen") and "vor dem ersten Termin" in g.inner_text("#toast"),g.inner_text("#toast"));g.fill("#tDue","")
    B.fill("2027-01-07");zu(g);g.locator("#taskForm").scroll_into_view_if_needed();g.evaluate("scrollBy(0,-120)");g.wait_for_timeout(200);g.screenshot(path=O+"v143_neu.png");g.evaluate("document.querySelector('#taskForm').requestSubmit()");W(g)
    t=T("Bases verteilen");ok(len(t)==1 and t[0]["due"]=="2027-01-05" and t[0]["repBis"]=="2027-01-07",t);ok("täglich bis 07.01." in g.inner_text("#taskList"),g.inner_text("#taskList")[:400]);ok(not B.is_visible() and B.input_value()=="","Formular leer")
    g.fill("#tText","Spenden");g.select_option("#tRepBox [data-rp]","1d");B.fill("2027-01-07");g.evaluate("document.querySelector('#taskForm').requestSubmit()");W(g);zu(g);g.locator("#taskList").scroll_into_view_if_needed();g.evaluate("scrollBy(0,-160)");g.wait_for_timeout(200);g.screenshot(path=O+"v143_liste.png");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit")
    # 2) Abhaken: nächster Tag, am letzten Tag ist Schluss, rückgängig bringt die Serie zurück
    tippe(g,T("Bases verteilen")[0]["id"],"done");W(g);t=T("Bases verteilen");ok(len(t)==1 and t[0]["due"]=="2027-01-06" and t[0]["repBis"]=="2027-01-07",t);tippe(g,T("Ohne Ende")[0]["id"],"done");W(g);t=T("Ohne Ende");ok(len(t)==1 and t[0]["due"]=="2027-01-06" and "repBis" not in t[0],t);g.context.close()
    g=auf("2027-01-07");tippe(g,T("Bases verteilen")[0]["id"],"done");W(g);t=T("Bases verteilen");ok(len(t)==1 and t[0]["due"]=="2027-01-07",t) # gestern nachgeholt, heute bleibt stehen
    tippe(g,t[0]["id"],"done");W(g);ok(not T("Bases verteilen") and "Serie ist zu Ende" in g.inner_text("#toast"),g.inner_text("#toast"));ok(len(T("Bases verteilen",False))==3 and not any(t.get("rep") or t.get("repBis") for t in T("Bases verteilen",False)),T("Bases verteilen",False))
    g.evaluate("document.querySelector('#undoBtn').click()");W(g);t=T("Bases verteilen");ok(len(t)==1 and t[0]["repBis"]=="2027-01-07",t)
    # 3) Nachträglich: Ende verlängern, falsches Ende lässt die Auswahl offen, Ende entfernen, letzten Termin auslassen
    i=t[0]["id"];R='#taskList .tui [data-rbis]';tippe(g,i,"rep");ok(g.input_value(R)=="2027-01-07",g.input_value(R));g.fill(R,"2027-01-06");tippe(g,i,"setrep");ok(g.locator(R).count()==1 and T("Bases verteilen")[0]["repBis"]=="2027-01-07","falsches Ende")
    g.fill(R,"2027-01-10");zu(g);g.locator(R).scroll_into_view_if_needed();g.screenshot(path=O+"v143_aendern.png");tippe(g,i,"setrep");W(g);ok(T("Bases verteilen")[0]["repBis"]=="2027-01-10",T("Bases verteilen"));tippe(g,i,"rep");g.fill(R,"");tippe(g,i,"setrep");W(g);t=T("Bases verteilen")[0];ok("repBis" not in t and t["rep"]=="1d",t)
    tippe(g,i,"rep");g.fill(R,"2027-01-09");tippe(g,i,"setrep");W(g);tippe(g,i,"rep");g.select_option("#taskList .tui [data-rp]","");ok(not g.locator(R).is_visible(),"einmalig blendet aus");tippe(g,i,"setrep");W(g);t=T("Bases verteilen")[0];ok(t["rep"]=="" and "repBis" not in t,t)
    i=T("Spenden")[0]["id"];tippe(g,i,"del");tippe(g,i,"skip");W(g);t=T("Spenden");ok(len(t)==1 and t[0]["due"]=="2027-01-07",t);tippe(g,t[0]["id"],"del");tippe(g,t[0]["id"],"skip");W(g);ok(not T("Spenden") and "Serie ist zu Ende" in g.inner_text("#toast"),g.inner_text("#toast"))
    # 4) Wochentage: Mo, Mi, Fr bis Mittwoch
    g.fill("#tText","Training");g.select_option("#tRepBox [data-rp]","custom");g.select_option("#tRepBox [data-ru]","w");[g.evaluate("d=>document.querySelector(`#tRepBox [data-rday=\"${d}\"]`).click()",d) for d in "135"];g.fill("#tRepBox [data-rbis]","2027-01-13");g.evaluate("document.querySelector('#taskForm').requestSubmit()");W(g)
    L=[]
    while T("Training") and len(L)<9:t=T("Training")[0];L.append(t["due"]);tippe(g,t["id"],"done");W(g)
    ok(L==["2027-01-08","2027-01-11","2027-01-13"],L);ok(not __import__("re").search("undefined|NaN|null",g.inner_text("#taskList")),"kaputter Text");g.context.close()
    # 5) Laptop neu und Handy alt
    for neu,hand in((True,False),(False,True)):
        g=auf("2027-01-07",neu,hand);g.select_option("#tRepBox [data-rp]","1d");ok(g.locator("#tRepBox [data-rbis]").count()==1 and g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit",neu);g.screenshot(path=O+"v143_%s.png"%("laptop" if neu else "alt"));g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V143 OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
