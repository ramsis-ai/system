# Schlafzeiten von Hand eintragen, korrigieren, Garmin-Vorrang, Rückgängig. python schlaf.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    x=data();x["sleep"]={"goal":{"hours":8,"wake":"08:00","bed":"23:30"},"days":{}};x["body"]={"sleep":[{"d":"2026-12-22","min":400,"start":"00:30","end":"07:30","score":70}],"weights":[],"food":[]};S["doc"]["data"]=json.dumps(x)
    nacht=lambda d:[(l["d"],l["a"],l["note"]) for l in data()["log"] if l["a"] in("Schlafziel erreicht","Pünktlich aufgestanden","Pünktlich ins Bett")]
    for nm,k in(("laptop",{}),("handy",HAND)):
        S["doc"]["data"]=json.dumps(x);S["ver"]+=1
        g=seite("2026-12-24T11:55:00",**k);tip=lambda i:g.evaluate("i=>document.querySelector(i).click()",i)
        def ein(bett,auf,tag=None):
            tip("#slTimes")
            if tag:g.fill("#slFD",tag)
            g.fill("#slFB",bett);g.fill("#slFW",auf)
        ein("23:15","07:45");assert "8 h 30 im Bett" in g.inner_text("#slFH"),g.inner_text("#slFH");g.locator("#sleep").screenshot(path=O+"sl_%s1.png"%nm);tip("#slFS");g.wait_for_timeout(900)
        d=data()["sleep"]["days"];assert d["2026-12-23"]["bed"]=="23:15" and d["2026-12-24"]["wake"]=="07:45",d;assert len(nacht(0))==3,nacht(0);assert "8 h 30" in g.inner_text("#slBody");g.locator("#sleep").screenshot(path=O+"sl_%s2.png"%nm)
        # Korrektur nach unten: Vorbelegung da, automatische Einträge weg, danach Rückgängig
        tip("#slTimes");assert g.input_value("#slFB")=="23:15" and g.input_value("#slFW")=="07:45";g.fill("#slFB","02:30");g.fill("#slFW","08:40");tip("#slFS");g.wait_for_timeout(900);assert nacht(0)==[],nacht(0)
        tip("#undoBtn");g.wait_for_timeout(900);assert len(nacht(0))==3 and data()["sleep"]["days"]["2026-12-24"]["wake"]=="07:45"
        # sehr spät ins Bett, unmögliche Zeiten, leer, Nacht mit Garmin
        ein("05:30","13:30","2026-12-23");assert "8 h 00 im Bett" in g.inner_text("#slFH");tip("#slFS");g.wait_for_timeout(700);assert ("2026-12-23","Schlafziel erreicht","8 h 00 (im Bett, nachgetragen)") in nacht(0),nacht(0)
        v=S["ver"];ein("12:30","12:00","2026-12-21");tip("#slFS");g.wait_for_timeout(400);assert S["ver"]==v and "passt nicht" in g.inner_text("#slFH");g.fill("#slFB","");g.fill("#slFW","");tip("#slFS");g.wait_for_timeout(300);assert S["ver"]==v;tip("#slFX")
        ein("22:00","08:00","2026-12-22");assert "Garmin 6 h 40" in g.inner_text("#slFH");tip("#slFS");g.wait_for_timeout(700);assert not [q for q in nacht(0) if q[0]=="2026-12-22" and q[1]=="Schlafziel erreicht"]
        # Änderung von einem anderen Gerät darf das Tippen nicht löschen
        ein("23:00","07:00");g.focus("#slFW");eintrag("Mundart","2026-12-24");g.wait_for_timeout(600);assert g.input_value("#slFB")=="23:00";tip("#slFX")
        # der bisherige Knopf geht weiter
        g.context.close()
    print("errs",errs);assert not errs;b.close();print("SCHLAF OK")
\'\'\')
'''.replace("\\'\\'\\'","'''")
exec(src)
