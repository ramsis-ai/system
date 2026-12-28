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
    print("errs",errs);assert not errs;b.close();print("NEUSTART OK")
'''
exec(pre+t)
