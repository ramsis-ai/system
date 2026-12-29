# Neustart am ersten Erwachen und Rang-Namen (v113, Ramsis 28.12.2026). python neustart.py (nutzt e2e.py aus /home/claude/t)
# Mit dem Annehmen am 01.01.2027 wandert das Inventar aus dem Prolog ins Archiv (D.ui.truhe), nichts wird gelöscht. Erfundene Daten.
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')]
t='''
    Z="+01:00"
    INV={"essenz":430,"seelen":12,"titles":["Der Sammler"],"skins":["Umhang: Purpurnacht","Aura: Eisblau"],"deko":["Deko: Laterne","Deko: Laterne","Deko: Banner"],"rewards":[{"id":"r1","name":"Filmabend","d":"2026-12-20","used":False},{"id":"r2","name":"Gaming","d":"2026-12-10","used":True}],"pets":["p_ei","m_echse"],"extras":["s:mondlampen"]}
    KAUF=[{"id":"p_ei","d":"2026-12-01","p":4,"cur":"seelen"},{"id":"joker","d":"2026-12-05","p":150,"cur":"essenz"},{"id":"box","d":"2026-12-06","p":300,"cur":"essenz"},{"id":"s_purpur","d":"2026-12-07","p":3,"cur":"seelen"}]
    def neu(aend=None):
        D=mk(True);D["inv"]=json.loads(json.dumps(INV));D["buys"]=json.loads(json.dumps(KAUF));D["activeTitle"]="Der Sammler"
        D["equip"]={**D.get("equip",{}),"umhang":"Umhang: Purpurnacht","pet":"p_ei","mount":"m_echse"};D["dorf"]={"s":{"bib":"mondlampen"},"k":{},"w":{"m_echse":"arena"}}
        if aend: aend(D)
        S["doc"]={"data":json.dumps(D)};S["ver"]+=1
    def at(iso,gesehen=False):
        for o in b.contexts: o.close()
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich");c.expose_function("st",st)
        c.add_init_script("try{localStorage.setItem('sys_abend',new Date().toLocaleDateString('sv-SE'));%s}catch(e){}"%("localStorage.setItem('sys_awake_2027','1')" if gesehen else ""))
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.on("dialog",lambda d:d.accept());g.clock.install(time=iso+Z);g.goto("http://127.0.0.1:8123/index.html");g.clock.run_for(3000);g.wait_for_timeout(700);g.clock.run_for(1000);g.wait_for_timeout(300);return g
    doc=lambda:json.loads(S["doc"]["data"])
    truhe=lambda:(doc().get("ui",{}).get("truhe") or {}).get("2026")
    wach=lambda g:g.evaluate("document.querySelector('#awake').classList.contains('on')")
    koerper=lambda g:g.locator("#awBody").text_content()
    def annehmen(g,relikt=None,bis=None):
        assert wach(g),"Erwachen-Fenster fehlt"
        if relikt: g.evaluate("r=>document.querySelector('[data-relic=\\"'+r+'\\"]').click()",relikt)
        g.evaluate("document.querySelector('#awOk').click()");n=0
        while n<50:
            g.clock.run_for(200);g.wait_for_timeout(80);n+=1
            if n>=8 and (bis is None or bis()): return
        raise AssertionError("nicht gespeichert: truhe=%s inv=%s"%(json.dumps(truhe()),json.dumps(doc()["inv"])))
    voll=lambda I:I["pets"]==INV["pets"] and I["skins"]==INV["skins"] and I["titles"]==INV["titles"] and I["extras"]==INV["extras"] and sorted(I["deko"])==sorted(INV["deko"])
    leer=lambda I:not I["pets"] and not I["skins"] and not I["titles"] and not I["extras"] and not I["deko"] and I["essenz"]==0 and I["seelen"]==0

    # 1) Prolog: Rang als Name statt Buchstabe, Ziffer im Wappen. Das Inventar bleibt, auch nach der Vorschau des Erwachens
    neu();g=at("2026-12-31T12:00:00");lv=int(g.locator("#lvl").text_content().split()[-1]);ri=min(5,lv//10)
    NAME=["Anwärter","Lehrling","Geselle","Meister","Großmeister","Legende"][ri];ZIF=["I","II","III","IV","V","VI"][ri]
    tt=g.locator("#title").text_content();print("Kopf:",tt,"| Wappen:",g.locator("#rank").text_content(),g.locator("#rangName").text_content(),"| Level",lv)
    assert tt=="Der Sammler · "+NAME and "Rang" not in tt and g.locator("#rank").text_content()==ZIF and g.locator("#rangName").text_content()==NAME.upper().replace("ß","SS"),tt
    assert not wach(g) and voll(doc()["inv"]) and truhe() is None
    g.evaluate("document.querySelector('#pvBtn').click()");g.clock.run_for(600);g.wait_for_timeout(200);assert wach(g) and "Neustart:" in koerper(g) and "Vorschau" in koerper(g),koerper(g)[-300:]
    annehmen(g,"joker");assert voll(doc()["inv"]) and truhe() is None and not any(r.get("year")==2027 for r in doc().get("relics",[])),"Die Vorschau darf nichts verschieben"

    # 2) 01.01.2027: Erst das Annehmen packt die Truhe. Offene Belohnungen, Joker- und Box-Käufe bleiben
    neu();g=at("2027-01-01T09:00:00");assert wach(g) and "Neustart:" in koerper(g),koerper(g)[-300:]
    assert voll(doc()["inv"]) and truhe() is None,"vor dem Annehmen bleibt alles liegen"
    annehmen(g,"joker",lambda:truhe() is not None);D=doc();T=truhe();I=D["inv"];print("Truhe:",json.dumps(T,ensure_ascii=False)[:420])
    assert leer(I),I
    assert [r["id"] for r in I["rewards"]]==["r1","r2"] and I["rewards"][0]["used"] is False,I["rewards"]
    assert sorted(x["id"] for x in D["buys"])==["box","joker"],D["buys"]
    assert all(D["equip"].get(k,"")=="" for k in ("umhang","waffe","aura","pet","mount","bskin")),D["equip"]
    assert D["dorf"]["s"]=={} and D["dorf"]["w"]=={} and T["dorf"]["s"]=={"bib":"mondlampen"} and T["dorf"]["w"]=={"m_echse":"arena"},(D["dorf"],T.get("dorf"))
    assert D["activeTitle"]=="" and any(r["year"]==2027 and r["id"]=="joker" for r in D["relics"]),(D["activeTitle"],D.get("relics"))
    assert T["d"]=="2027-01-01" and T["essenz"]>=430 and T["seelen"]>=12 and T["pets"]==INV["pets"] and T["skins"]==INV["skins"] and T["titles"]==INV["titles"] and T["extras"]==INV["extras"] and sorted(T["deko"])==sorted(INV["deko"]),T
    assert sorted(x["id"] for x in T["buys"])==["p_ei","s_purpur"] and T["equip"]["pet"]=="p_ei" and T["equip"]["umhang"]=="Umhang: Purpurnacht" and T["title"]=="Der Sammler",T
    assert g.locator("#title").text_content() in ("Anwärter","Lehrling","Geselle","Meister","Großmeister","Legende"),g.locator("#title").text_content()

    # 3) Die Chronik zeigt die Sammlung auf der Seite des Prologs
    g.evaluate("document.querySelector('[data-chronik]').click()");g.clock.run_for(600);g.wait_for_timeout(200)
    g.evaluate("document.querySelector('[data-chrj=\\"2026\\"]').click()");g.clock.run_for(600);g.wait_for_timeout(200);c=g.locator("#chrB").text_content();print("Chronik:",c[c.index("Sammlung"):][:330] if "Sammlung" in c else c[-200:])
    for w in ("Sammlung aus dem Prolog","Drachenkind","Kriegsechse","Purpurnacht","Eisblau","Mondlampen","Laterne ×2","Banner","Der Sammler","01.01.2027"): assert w in c,w
    assert g.locator("#chrB .truhe").count()==1
    g.evaluate("document.querySelector('[data-chrj=\\"2027\\"]').click()");g.clock.run_for(600);g.wait_for_timeout(200);assert g.locator("#chrB .truhe").count()==0,"Sammlung nur auf der Seite des Prologs"

    # 4) Neues Gerät am 02.01.: kein zweites Packen. Was 2027 neu verdient wurde, bleibt im Inventar
    D=doc();D["inv"]["pets"]=["p_ei"];D["inv"]["essenz"]=40;D["buys"].append({"id":"p_ei","d":"2027-01-01","p":4,"cur":"seelen"});S["doc"]={"data":json.dumps(D)};S["ver"]+=1;vorher=json.dumps(truhe(),sort_keys=True)
    g=at("2027-01-02T09:00:00");assert wach(g) and "Neustart:" not in koerper(g) and "Gewähltes Relikt" in koerper(g),koerper(g)[-300:]
    annehmen(g);D=doc();assert D["inv"]["pets"]==["p_ei"] and D["inv"]["essenz"]>=40 and json.dumps(truhe(),sort_keys=True)==vorher and len(D["relics"])==1,(D["inv"],D["relics"])

    # 5) Relikt schon auf einem Gerät mit alter Version gewählt: Das Fenster kommt noch einmal und packt beim Annehmen
    neu(lambda D:D.update(relics=[{"id":"gelehrt","year":2027,"from":"2027-01-01"}]));g=at("2027-01-03T09:00:00",gesehen=True)
    assert wach(g) and "Neustart:" in koerper(g) and "Gewähltes Relikt" in koerper(g),koerper(g)[-300:]
    annehmen(g,None,lambda:truhe() is not None);D=doc();assert leer(D["inv"]) and truhe()["pets"]==INV["pets"] and len(D["relics"])==1 and truhe()["d"]=="2027-01-03",(D["inv"],D["relics"])
    g=at("2027-01-04T09:00:00",gesehen=True);assert not wach(g),"danach kommt das Fenster nicht wieder"

    # 6) Ohne Netz wird nicht gepackt (das Gerät könnte einen alten Stand haben): Das Relikt ist gewählt, das Inventar bleibt liegen. Mit Netz kommt das Fenster wieder und packt
    neu();g=at("2027-01-01T09:00:00");assert wach(g);g.context.set_offline(True);g.wait_for_timeout(200);assert g.evaluate("navigator.onLine")is False
    annehmen(g,"haendler");D=doc();assert voll(D["inv"]) and truhe() is None and any(r["year"]==2027 for r in D.get("relics",[])) and not wach(g),(D["inv"],D.get("relics"))
    g.clock.run_for(61000);g.wait_for_timeout(300);assert not wach(g),"ohne Netz kommt das Fenster nicht wieder"
    g=at("2027-01-01T10:00:00",gesehen=True);assert wach(g) and "Mit dem Annehmen wandert" in koerper(g) and "Gewähltes Relikt" in koerper(g),koerper(g)[-300:]  # nächstes Öffnen, wieder mit Netz
    annehmen(g,None,lambda:truhe() is not None);D=doc();assert leer(D["inv"]) and truhe()["pets"]==INV["pets"] and len(D["relics"])==1,(D["inv"],D["relics"])

    # 7) v121 (Ramsis 29.12.2026): Die Sammlung bleibt. Am 01.01.2028 wird nichts mehr gepackt: Das Inventar der Saison 2027 bleibt liegen, das Archiv des Prologs bleibt unberührt
    truheJ=lambda j:(doc().get("ui",{}).get("truhe") or {}).get(j)
    def spaeter(D):
        D["ui"]={**D.get("ui",{}),"truhe":{"2026":{"d":"2027-01-01","essenz":77,"seelen":1,"titles":[],"skins":[],"deko":[],"pets":["p_eule"],"extras":[],"buys":[],"equip":{},"title":""}}};D["relics"]=[{"id":"joker","year":2027,"from":"2027-01-01"}]
    neu(spaeter);alt=json.dumps(truheJ("2026"),sort_keys=True);g=at("2028-01-01T09:00:00",gesehen=True)
    assert wach(g) and "Deine Sammlung bleibt" in koerper(g) and "wandert dein Inventar" not in koerper(g) and "beginnen neu bei 1" in koerper(g),koerper(g)[-500:]
    assert "Saison 2027 abgeschlossen" in koerper(g) and "Prolog abgeschlossen" not in koerper(g) and "Prestige-Stern 2" in koerper(g) and "Der Erwachte" not in koerper(g),koerper(g)[:300]
    annehmen(g,"gelehrt",lambda:len(doc().get("relics",[]))==2);D=doc();print("2028 Inventar bleibt:",D["inv"]["pets"],D["inv"]["essenz"],list(D["ui"]["truhe"]))
    assert voll(D["inv"]) and D["inv"]["essenz"]>=430 and D["inv"]["seelen"]>=12 and truheJ("2027") is None and D["activeTitle"]=="Der Sammler" and D["equip"]["pet"]=="p_ei" and D["dorf"]["s"]=={"bib":"mondlampen"},(D["inv"],D["equip"],D["dorf"])
    assert json.dumps(truheJ("2026"),sort_keys=True)==alt and sorted(r["year"] for r in D["relics"])==[2027,2028],(truheJ("2026"),D["relics"])
    g=at("2028-01-02T09:00:00",gesehen=True);assert wach(g) and "Gewähltes Relikt" in koerper(g) and "Deine Sammlung bleibt" in koerper(g),koerper(g)[-300:]  # neues Gerät: Das Fenster kommt noch einmal, gepackt wird trotzdem nichts
    annehmen(g);D=doc();assert voll(D["inv"]) and truheJ("2027") is None and len(D["relics"])==2,(D["inv"],list(D["ui"]["truhe"]))
    g.evaluate("document.querySelector('[data-chronik]').click()");g.clock.run_for(600);g.wait_for_timeout(200)
    g.evaluate("document.querySelector('[data-chrj=\\"2027\\"]').click()");g.clock.run_for(600);g.wait_for_timeout(200);c=g.locator("#chrB").text_content()
    assert "Sammlung der Saison 2027" not in c and "begann leer" not in c and "Sammlung aus dem Prolog" not in c,c[-500:]
    g.evaluate("document.querySelector('[data-chrj=\\"2026\\"]').click()");g.clock.run_for(600);g.wait_for_timeout(200);c=g.locator("#chrB").text_content();assert "Sammlung aus dem Prolog" in c and "Sammlung der Saison" not in c,c[-400:]

    # 8) v114: Ein Event gehört zu dem Jahr, in dem es endet. Das Monatsfinale vom Dezember (bis 31.12.) wird erst am 02.01. abgeholt: Die Essenz wandert ins Archiv.
    #    Die Jahreswende endet am 01.01. und zählt zur neuen Saison: Titel und Lichterkette liegen im neuen Inventar
    neu(lambda D:D["log"].append({"id":"jz1","d":"2026-12-30","a":"Jahresziele festgelegt","n":1}));g=at("2027-01-01T09:00:00");annehmen(g,"joker",lambda:truhe() is not None);vor=truhe()["essenz"];assert leer(doc()["inv"])
    g=at("2027-01-02T09:00:00",gesehen=True);assert not wach(g);e0=doc()["inv"]["essenz"]
    def hol(i):
        assert g.locator('[data-evclaim="%s"]'%i).count()==1,(i,g.locator("#evList").text_content()[:500])
        g.evaluate("i=>document.querySelector('[data-evclaim=\\"'+i+'\\"]').click()",i);n=0
        while n<50 and i not in doc().get("evClaim",{}): g.clock.run_for(200);g.wait_for_timeout(80);n+=1
        assert i in doc().get("evClaim",{}),i
    hol("finale2026-12");D=doc();print("Monatsfinale:",D["evClaim"]["finale2026-12"],"| Archiv",truhe()["essenz"],"| Inventar",D["inv"]["essenz"])
    assert D["inv"]["essenz"]==e0 and truhe()["essenz"]==vor+150,(D["inv"]["essenz"],e0,truhe()["essenz"],vor)
    assert "liegt im Archiv" in g.locator("#cele").text_content(),g.locator("#cele").text_content()[:300]
    hol("wende2026");D=doc();assert "Visionär" in D["inv"]["titles"] and "s:lichterkette" in D["inv"]["extras"] and "Visionär" not in truhe()["titles"] and "s:lichterkette" not in truhe()["extras"],(D["inv"],truhe())

    # 9) v114: Die fünf Level-Titel sind gestrichen. Ein noch gewählter fällt weg, der Rang steht allein im Kopf
    neu(lambda D:D.update(activeTitle="Novize"));g=at("2026-12-31T12:00:00");n=0
    while n<40 and doc().get("activeTitle"): g.clock.run_for(300);g.wait_for_timeout(80);n+=1
    tt=g.locator("#title").text_content();assert doc().get("activeTitle")=="" and tt in ("Anwärter","Lehrling","Geselle","Meister","Großmeister","Legende"),(doc().get("activeTitle"),tt)
    L=g.evaluate("[...document.querySelectorAll('#titles [data-title]')].map(b=>b.dataset.title)");assert not any(x in L for x in ("Novize","Abenteurer","Meister","Legende")),L

    # 10) v115: Ein großes Event zählt in das Jahr, in dem es endet. Die Prüfungsphase läuft über den Jahreswechsel: Was davon schon abgeholt ist, bleibt in der neuen Saison
    def pruef(D):
        D["termine"]={"pruef":[{"id":"p1","n":"Fach A","d":"2027-01-08"},{"id":"p2","n":"Fach B","d":"2027-01-20"}],"ab":""}
        D["evClaim"]={**D.get("evClaim",{}),"sai:pruef:2027-1:1":{"d":"2026-12-27","l":{"essenz":60}},"sai:pruef:2027-1:2":{"d":"2026-12-30","l":{"skin":"Umhang: Gelehrtenrobe"}}}
        D["inv"]["skins"].append("Umhang: Gelehrtenrobe");D["equip"]["umhang"]="Umhang: Gelehrtenrobe"
    neu(pruef);g=at("2027-01-01T09:00:00");assert wach(g) and "laufenden Prüfungsphase" in koerper(g),koerper(g)[-500:]
    annehmen(g,"joker",lambda:truhe() is not None);D=doc();T=truhe();I=D["inv"];print("Mitgenommen:",T.get("mit"),"| Inventar",I["essenz"],I["skins"],"| Archiv",T["essenz"],T["skins"])
    assert I["essenz"]==60 and I["seelen"]==0 and I["skins"]==["Umhang: Gelehrtenrobe"] and D["equip"]["umhang"]=="Umhang: Gelehrtenrobe" and not I["pets"] and not I["titles"] and not I["extras"],(I,D["equip"])
    assert T["essenz"]>=370 and T["skins"]==["Umhang: Purpurnacht","Aura: Eisblau"] and T["mit"]=={"essenz":60,"seelen":0,"dinge":["Umhang: Gelehrtenrobe"]} and D["equip"]["pet"]=="",T
    g.evaluate("document.querySelector('[data-chronik]').click()");g.clock.run_for(600);g.wait_for_timeout(200)
    g.evaluate("document.querySelector('[data-chrj=\\"2026\\"]').click()");g.clock.run_for(600);g.wait_for_timeout(200);c=g.locator("#chrB").text_content()
    assert "mitgenommen" in c and "60 Essenz" in c and "Gelehrtenrobe" in c and "Purpurnacht" in c,c[-600:]
    # Ohne laufende Prüfungsphase steht der Satz nicht im Fenster
    neu();g=at("2027-01-01T09:00:00");assert wach(g) and "Prüfungsphase" not in koerper(g),koerper(g)[-400:]
    print("errs",errs);assert not errs;b.close();print("NEUSTART OK")
'''
exec(pre+t)
