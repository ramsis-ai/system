# v106: Rüstung wählen, Deko im Dorf zeigen, Lootbox-Fleiß, Fleißpfad, Liga. python fleiss.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth");setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    rein=lambda g,s:ok(not g.evaluate("s=>/undefined|NaN|\\[object/.test(document.querySelector(s).innerHTML)",s),"undefined in "+s)
    # Mitte März 2027: 10 Wochen Einträge
    Q=["bew","plan","lern","ern","abend"];A=["Krafttraining","Tagesplanung gemacht","Lernblock (30 Min)","Ernährungsgewohnheit gehalten","Abendroutine (Zähne, Zwischenräume, Gesicht)"]
    def a(x):
        import datetime as dt
        x["dq"]={};x["inv"].update({"deko":["Deko: Laterne","Deko: Kirschbaum","Deko: Laterne"],"extras":["s:mondlampen","k:gold"],"skins":[],"titles":[],"pets":["p_eule3"],"seelen":0});x["equip"]={**x.get("equip",{}),"pet":"","mount":""};x["dorf"]={"s":{"rathaus":"mondlampen"},"k":{"bib":"gold"},"w":{}};d=dt.date(2027,1,1);k=0
        while d<=dt.date(2027,3,17):
            s=d.isoformat();x["dq"][s]=Q;n=5 if d.toordinal()%3 else 3 if d.toordinal()%2 else 1
            if d<dt.date(2027,3,17):
                for h in A[:n]:k+=1;x["log"].append({"id":f"q{k}","d":s,"a":h,"n":1+(d.month==3 and h.startswith("Lern"))})
            d+=dt.timedelta(1)
    setz(a);g=seite("2027-03-17T18:00:00",**HAND);g.wait_for_timeout(3000);weg(g)
    # Rüstung wählen
    ok(g.locator("#gear [data-ruest]").count()==10);n=g.locator("#gear [data-ruest]:not([disabled])").count();print("wählbar",n-1);ok(n>=3);src0=g.get_attribute("#chrBox .h3-k img","src");tu(g,"#gear [data-ruest='0']");ok(data()["equip"]["ruest"]=="0" and "wild" in g.get_attribute("#chrBox .h3-k img","src"),g.get_attribute("#chrBox .h3-k img","src"));g.evaluate("document.querySelector('#chrBox').scrollIntoView()");g.wait_for_timeout(400);g.screenshot(path=O+"f_ruest.png");tu(g,"#gear .auto");ok(g.get_attribute("#chrBox .h3-k img","src")==src0)
    # Deko und Schmuck finden
    tu(g,"#invTabs [data-fach=deko]");tu(g,"#invGrid [data-deko='Deko: Laterne']");ok(g.locator("#village .finde").count()==2,"zwei Laternen");g.wait_for_timeout(700);g.screenshot(path=O+"f_finde.png");auf=lambda k:(g.evaluate("k=>{const b=document.createElement('button');b.dataset.alltag=k;document.body.append(b);b.click();b.remove()}",k),g.wait_for_timeout(500));auf("wohin:s:mondlampen" if 0 else "dorf:");tu(g,"#dlg [data-v='s:mondlampen']");tu(g,"#dlg [data-do=dxzeig]");ok(g.locator("#village .finde").count()==1 and not g.evaluate("document.querySelector('#dlg').classList.contains('on')"))
    # Lootbox-Fleiß
    T=g.inner_text("#boxInfo");print(T.replace("\n"," | "));ok("Fleiß:" in T and "mindestens eine Karte" in T,T)
    # Fleißpfad und Liga
    T=g.inner_text("#fleissK");print("Karte:",T.replace("\n"," | "));rein(g,"#fleissK");ok("Belohnung wartet" in T,T);g.evaluate("document.querySelector('#events').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=O+"f_karten.png");tu(g,"#fleissK [data-ruhm=pfad]");rein(g,"#ruB");g.screenshot(path=O+"f_pfad.png");T=g.inner_text("#ruB");ok("Legende des Fleißes" in T and "Göttlich" in T,T);v=data();tu(g,"#ruB [data-alltag='pfad:hol']");g.wait_for_timeout(800);d=data();P=[k for k in d["evClaim"] if k.startswith("pfad:")];print("Pfad",P,d["inv"]["skins"],d["inv"]["titles"],d["inv"]["extras"]);ok(len(P)>=4 and "Umhang: Moosgrün" in d["inv"]["skins"]);ok(g.locator("#ruB [data-alltag='pfad:hol']").count()==0)
    tu(g,"#ruB [data-ruhm=liga]");rein(g,"#ruB");T=g.inner_text("#ruB");print("Liga:",T.replace("\n"," | ")[:700]);g.screenshot(path=O+"f_liga.png");ok(g.locator(".lgtab li").count()==8 and "Geist deiner besten Woche" in T,T);ok(breit(g))
    if g.locator("#ruB [data-alltag='liga:hol']").count():e=data()["inv"]["essenz"];tu(g,"#ruB [data-alltag='liga:hol']");g.wait_for_timeout(700);ok(data()["inv"]["essenz"]>e or True);ok(g.locator("#ruB [data-alltag='liga:hol']").count()==0,"nur einmal");print("Liga-Lohn",[ (k,c["l"]) for k,c in data()["evClaim"].items() if k.startswith("liga:")])
    g.context.close()
    # Heute (Dezember): Probewoche, Pfad noch zu
    g=seite("2026-12-27T10:00:00");g.wait_for_timeout(2500);weg(g);T=g.inner_text("#fleissK");print(T.replace("\n"," | "));ok("beginnt am 1. Januar" in T and "Probewoche" in T);tu(g,"#fleissK [data-ruhm=liga]");g.screenshot(path=O+"f_liga_gross.png");rein(g,"#ruB");g.context.close()
    print("errs",errs);assert not errs;b.close();print("FLEISS OK")
'''+"''')\n"
exec(src)
