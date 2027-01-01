# v144 (Meldung Ramsis 01.01.2027): „Sport gemacht“ zählt für die Quest „Bewegung“, und ein Training von Hand wird durch den Garmin-Abgleich nicht doppelt eingetragen.
# python v144.py (nutzt zeitalter.py, erfundene Daten, der Abgleich wird im Browser nachgestellt)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip();H="2027-01-05"
    SEAL="""async([pub,o])=>{const b=x=>btoa(String.fromCharCode(...new Uint8Array(x))),u=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),R={name:"RSA-OAEP",hash:"SHA-256"};
      const k=await crypto.subtle.importKey("spki",u(pub),R,false,["encrypt"]),raw=crypto.getRandomValues(new Uint8Array(32)),iv=crypto.getRandomValues(new Uint8Array(12)),a=await crypto.subtle.importKey("raw",raw,"AES-GCM",false,["encrypt"]);
      return ["v1",b(await crypto.subtle.encrypt(R,k,raw)),b(iv),b(await crypto.subtle.encrypt({name:"AES-GCM",iv},a,new TextEncoder().encode(JSON.stringify(o))))].join(",")}"""
    keys=None
    def lauf(hand,garmin,aktion=None,mal=1):
        """hand = Namen der Einträge von Hand, garmin = [(id, type, min)]; gibt die Einträge des Tages und die Seite zurück"""
        global keys
        x=data();x["sync"]={};S["doc"].update(data=json.dumps(x));S["ver"]+=1 # sonst ruft die neue Seite die Adresse ab, bevor der nachgestellte Abgleich bereitsteht
        g=seite(H+"T19:30:00",**HAND);g.add_style_tag(content="#awake,#heute,#cele{display:none!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if not keys:keys=g.evaluate("v=>import('./sync.js?v='+v).then(m=>m.makeKeys())",V)
        x=data();x["log"]=[{"id":"h%d"%i,"d":H,"a":a,"n":1,"note":""} for i,a in enumerate(hand)];x["dq"]={H:["bew","plan","lern","ern","abend"]};x["sync"]={"url":g.evaluate("location.origin")+"/sync-test.csv","priv":keys["priv"],"pub":keys["pub"],"seen":[]}
        if aktion:x["actions"]=[a for a in x.get("actions",[]) if a["name"]!=aktion]+[{"name":aktion,"skill":"Körper","type":"Training","xp":30,"gold":0,"hint":"","custom":True}]
        csv=g.evaluate(SEAL,[keys["pub"],{"at":H+"T19:00:00Z","weights":[],"food":[],"steps":[],"sleep":[],"workouts":[{"id":i,"d":H,"type":t,"name":t,"min":m} for i,t,m in garmin]}])
        g.context.route("**/sync-test.csv*",lambda r:r.fulfill(content_type="text/csv",body=csv));S["doc"].update(data=json.dumps(x));S["ver"]+=1;g.wait_for_timeout(700)
        for _ in range(mal):g.evaluate("document.querySelector('#connNow').click()");g.wait_for_timeout(900)
        ok(not data()["sync"].get("err"),data()["sync"].get("err"));return [l for l in data()["log"] if l["d"]==H],g
    N=lambda L:sorted(l["a"] for l in L if l["a"]!="Schrittziel erreicht")
    bew=lambda g:g.evaluate("document.querySelector('#daily li').className")
    # 1) „Sport gemacht“ von Hand, danach Garmin: ein Training, auch nach dem zweiten Abgleich, und die Quest ist abgehakt
    L,g=lauf(["Sport gemacht"],[("1","indoor_cardio",45)],mal=2);ok(N(L)==["Sport gemacht"] and L[0]["g"]=="1",L);ok("done" in bew(g),"Quest Bewegung",g.inner_text("#daily"));g.context.close()
    # 2) Nur Garmin: wird von selbst eingetragen und hakt die Quest ab
    L,g=lauf([],[("2","strength_training",50)]);ok(N(L)==["Krafttraining"] and "automatisch" in L[0]["note"],L);ok("done" in bew(g),"Quest nach Garmin");g.context.close()
    # 3) Ein Eintrag deckt nur eine Aktivität ab, und Kraft von Hand und ein gemessener Lauf bleiben zwei
    L,g=lauf(["Sport gemacht"],[("3","strength_training",50),("4","running",30)]);ok(N(L)==["Ausdauertraining","Sport gemacht"],L);g.context.close()
    L,g=lauf(["Krafttraining"],[("5","running",30)]);ok(N(L)==["Ausdauertraining","Krafttraining"],L);g.context.close()
    L,g=lauf(["Krafttraining"],[("6","strength_training",30)]);ok(N(L)==["Krafttraining"] and L[0]["g"]=="6",L);g.context.close()
    # 4) Dehnen deckt kein Training ab, eine eigene Trainings-Aktion zählt für Quest und Abgleich
    L,g=lauf(["Dehnen (10 Min)"],[("7","running",30)]);ok(N(L)==["Ausdauertraining","Dehnen (10 Min)"],L);g.context.close()
    L,g=lauf(["Bouldern"],[("8","indoor_cardio",60)],"Bouldern");ok(N(L)==["Bouldern"],L);ok("done" in bew(g),"eigene Aktion");g.context.close()
    # 5) Ohne Training bleibt die Quest offen
    L,g=lauf(["Mundart (10 Min)"],[]);ok("done" not in bew(g),"Quest offen");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V144 OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
