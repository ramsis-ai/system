# v146 (Wunsch Ramsis 01.01.2027): Die Seite „Essen“ ist ausgeblendet, die Werte aus MyFitnessPal gehen vor.
# python v146.py (nutzt zeitalter.py, erfundene Daten, der Abgleich wird im Browser nachgestellt)
q=open('/home/claude/t/v144.py').read();SEAL_=q[q.index('    SEAL='):q.index('    keys=None')]
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip();H="2027-01-06";G="2027-01-05"
'''+SEAL_+r'''
    x=data();x["sync"]={};x["ess"]={"ziel":{"k":2000},"fav":[],"tage":{G:[{"id":"t1","m":"f","n":"Testbrot","k":250}]}};x["body"]={"food":[{"d":G,"kcal":250,"protein":8,"app":1},{"d":"2027-01-04","kcal":300,"app":1}],"weights":[],"steps":[],"sleep":[]};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(neu,hand=True):
        g=seite(H+"T12:30:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}");g.evaluate("localStorage.setItem('sys_start',JSON.stringify({k:['koerper:essen','ziele:jahr']}))");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(600)
        return g
    # 1) Neues Layout: kein Reiter, auch ein alter Weg dorthin landet auf einer vorhandenen Seite
    for hand in (True,False):
        g=auf(True,hand);ok(not g.locator("#essen").is_visible(),"sichtbar im Dorf");ok(g.locator('[data-rmgeh="koerper:essen"]').count()==0,"Kachel")
        g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('koerper','essen'))"%V);g.wait_for_timeout(500);t=g.inner_text("#rmTabs");ok("Essen" not in t and "Körperdaten" in t and "Auswertung" in t,t);ok(g.locator("#body").is_visible() and not g.locator("#essen").is_visible(),"Körperdaten zuerst");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit")
        g.screenshot(path=O+"v146_%s.png"%("hand" if hand else "laptop"));g.context.close()
    # 2) Altes Layout: Bereich fehlt. Abgleich: MyFitnessPal geht vor, Tage ohne neue Werte bleiben, nichts wird gelöscht
    g=auf(False);ok(not g.locator("#essen").is_visible() and g.locator("#body").is_visible(),"altes Layout")
    k=g.evaluate("v=>import('./sync.js?v='+v).then(m=>m.makeKeys())",V);csv=g.evaluate(SEAL,[k["pub"],{"at":H+"T10:00:00Z","weights":[],"food":[{"d":G,"kcal":2150,"protein":120}],"steps":[],"sleep":[],"workouts":[]}])
    g.context.route("**/sync-test.csv*",lambda r:r.fulfill(content_type="text/csv",body=csv));x=data();x["sync"]={"url":g.evaluate("location.origin")+"/sync-test.csv","priv":k["priv"],"pub":k["pub"],"seen":[]};S["doc"].update(data=json.dumps(x));S["ver"]+=1;g.wait_for_timeout(700);g.evaluate("document.querySelector('#connNow').click()");g.wait_for_timeout(1000)
    d=data();F={f["d"]:f for f in d["body"]["food"]};ok(not d["sync"].get("err"),d["sync"].get("err"));ok(F[G]["kcal"]==2150 and not F[G].get("app") and F["2027-01-04"]["kcal"]==300,F);ok(d["ess"]["tage"][G][0]["n"]=="Testbrot","Einträge bleiben");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V146 OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
