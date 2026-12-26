# v106: Bewohner, Schmuck, Gebäude-Skins, Tiere wohnen am Gebäude, Vollmond-Event. python dorfextras.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:g.add_style_tag(content="#awake,#heute,#cele{display:none!important}");ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).dispatchEvent(new MouseEvent('click',{bubbles:true}))",s),g.wait_for_timeout(500));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth");setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    auf=lambda g,k:(g.evaluate("k=>{const b=document.createElement('button');b.dataset.alltag=k;document.body.append(b);b.click();b.remove()}",k),g.wait_for_timeout(500));rein=lambda g,s:ok(not g.evaluate("s=>/undefined|NaN|\\[object/.test(document.querySelector(s).innerHTML)",s),"undefined in "+s)
    # 1) Dezember: Winterfest bringt den Schneemann (auch wenn schon abgeholt), Vorschau auf den Vollmond
    def a(x):x["evClaim"]={"winter2026":{"d":"2026-12-25","box":1,"essenz":100}};x["inv"].update({"pets":["p_eule3","m_baer","p_yeti"],"extras":["s:mondlampen","k:gold","k:frost"]});x["equip"]={**x.get("equip",{}),"pet":"","mount":"m_baer"};x["tb"]={"2026-12-22":{"m":4,"s":["Früh aufgestanden"]}}
    setz(a);g=seite("2026-12-27T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("s:schneemann" in data()["inv"]["extras"],data()["inv"]);T=g.inner_text("#evList");ok("Nächster Vollmond: 22.01." in T and "21.01. bis 23.01." in T,T)
    tu(g,"#bcards [data-alltag='dorf:']");g.screenshot(path=O+"d_fenster.png");T=g.inner_text("#dlgB");rein(g,"#dlgB");ok("2 von 12" in T and "Tilda" in T and "Schneemann" in T and "Mondlampen" in T,T);ok(breit(g))
    def stell(k,h):tu(g,f"#dlg [data-v='{k}']");tu(g,f"#dlg [data-do=dxort][data-v='{k}:{h}']");g.wait_for_timeout(700)
    stell("s:schneemann","rathaus");stell("s:mondlampen","bib");stell("k:gold","rathaus");tu(g,"#dlg [data-v='k:frost']");g.screenshot(path=O+"d_wohin.png");tu(g,"#dlg [data-do=dxort][data-v='k:frost:halle']");g.wait_for_timeout(900);d=data()["dorf"];ok(d["s"]=={"rathaus":"schneemann","bib":"mondlampen"} and d["k"]=={"rathaus":"gold","halle":"frost"},d)
    # Schmuck zieht um: steht nur an einem Gebäude
    stell("s:schneemann","farm");d=data()["dorf"]["s"];ok(d["farm"]=="schneemann" and not d["rathaus"],d);g.select_option("#dlg [data-heim=m_baer]","arena");g.wait_for_timeout(1200);ok(data()["dorf"]["w"]=={"m_baer":"arena"});g.evaluate("document.querySelector('#dlgB').scrollTop=99999");g.screenshot(path=O+"d_fenster2.png");tu(g,"#dlg [data-zu]")
    ok(g.locator("#village [data-dtier]").count()==3,"3 Tiere im Dorf");ok(g.locator("#village [filter='url(#hs-gold)']").count()==1);g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(800);tu(g,"#village .wk[data-bew=tilda] ellipse");T=g.inner_text("#bewK");print("Tilda:",T.replace("\n"," | "));ok("Tilda" in T);g.screenshot(path=O+"d_dorf.png");tu(g,"#village .wk[data-bew=''] ellipse");ok("Reisender" in g.inner_text("#bewK"));tu(g,"#village [data-dtier=p_eule3] rect");ok("Weise Eule" in g.inner_text("#tvB"));g.context.close()
    g=seite("2026-12-27T10:00:00");g.wait_for_timeout(2500);weg(g);g.locator("#village").screenshot(path=O+"d_dorf_gross.png");g.context.close()
    # 2) Vollmond im Januar
    def m(x):
        x["inv"]["seelen"]=0;x["dq"]={**x.get("dq",{}),**{"2027-01-%02d"%t:["bew","plan","lern","ern","abend"] for t in (21,22,23)}};k=0
        for t in (21,22):
            for h in ("Krafttraining","Tagesplanung gemacht","Lernblock (30 Min)","Ernährungsgewohnheit gehalten"):k+=1;x["log"].append({"id":f"m{k}","d":"2027-01-%02d"%t,"a":h,"n":1})
    setz(m);g=seite("2027-01-22T19:00:00",**HAND);g.wait_for_timeout(3000);weg(g);g.evaluate("document.querySelector('#dlg').classList.remove('on')");T=g.inner_text("#evList .mond");print("Mond:",T.replace("\n"," | ")[:420]);rein(g,"#evList");ok("Mondlicht 1" in T or "Mondlicht" in T);g.evaluate("document.querySelector('#evList').scrollIntoView()");g.wait_for_timeout(500);g.screenshot(path=O+"d_mond.png");ok(breit(g))
    auf(g,"mond:");g.screenshot(path=O+"d_mond2.png");rein(g,"#dlgB");ok("Laternengeist" in g.inner_text("#dlgB") and "Bewohner: Runa" in g.inner_text("#dlgB"),g.inner_text("#dlgB"));tu(g,"#dlg [data-zu]")
    vor=data();tu(g,"#evList [data-alltag='mond:hol']");g.wait_for_timeout(1500);d=data();C=[k for k in d["evClaim"] if k.startswith("mond:")];print("abgeholt",C,d["inv"]["extras"]);ok(C and d["inv"]["essenz"]>vor["inv"]["essenz"] and "s:kristalle" in d["inv"]["extras"],C,d["inv"]);n=len(C)
    # doppelt abholen geht nicht, alle Stufen am letzten Tag
    ok(g.locator("#evList [data-alltag='mond:hol']").count()==0,"nichts mehr abzuholen");g.context.close()
    def v(x):
        for i,h in enumerate(("Krafttraining","Ausdauertraining","Tagesplanung gemacht","Lernblock (30 Min)","Ernährungsgewohnheit gehalten","Abendroutine (Zähne, Zwischenräume, Gesicht)","Vortrag geübt + aufgenommen","Position in Diskussion vertreten","Vortrag geübt + aufgenommen")):x["log"].append({"id":f"v{i}","d":"2027-01-23","a":h,"n":1})
        for i in range(4):x["log"].append({"id":f"w{i}","d":"2027-01-22","a":"Vortrag geübt + aufgenommen","n":1})
    setz(v);g=seite("2027-01-25T09:00:00",**HAND);g.wait_for_timeout(3000);weg(g);g.evaluate("document.querySelector('#dlg').classList.remove('on')");T=g.inner_text("#evList .mond");print("Nachher:",T.replace("\n"," | ")[:300]);ok("beendet" in T);tu(g,"#evList [data-alltag='mond:hol']");g.wait_for_timeout(1500);d=data();print(sorted(k for k in d["evClaim"] if k.startswith("mond:")),d["inv"]["pets"],d["inv"]["extras"],d["inv"]["seelen"]);ok("e_geist" in d["inv"]["pets"] and "b:runa" in d["inv"]["extras"]);ok("Nächster Vollmond: 21.02." in g.inner_text("#evList"),g.inner_text("#evList")[:200]);g.context.close()
    print("errs",errs);assert not errs;b.close();print("DORFEXTRAS OK")
'''+"''')\n"
exec(src)
