# v108: Brunnen und Bank als eigene Bereiche auf der Seite, Prüfungszeile oben bei Events, neue Bereiche in gespeicherter Reihenfolge. python bereiche.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:g.add_style_tag(content="#cele,#awake,#heute{display:none!important}");ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(450));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    x=data();x["body"]={"food":[],"weights":[],"sleep":[],"steps":[{"d":"2026-12-%02d"%d,"steps":8200 if d%2 else 5000,"goal":8000} for d in range(14,29)]}
    x["spend"]=[{"id":"p1","d":"2026-12-22","what":"x","amt":24.9,"cat":"Brettspiele"},{"id":"p2","d":"2026-12-10","what":"y","amt":12,"cat":"Energy & Getränke"},{"id":"p3","d":"2026-11-10","what":"y","amt":80,"cat":"Kleidung"},{"id":"p4","d":"2026-12-12","what":"Einkauf","amt":64,"cat":"Essen (Einkauf)"}]
    x["bank"]={"kurs":.9,"fix":[{"id":"f1","n":"Zimmer","amt":700,"cur":"CHF","r":"m","g":"Wohnen","ende":""},{"id":"f2","n":"Bus","amt":60,"cur":"CHF","r":"m","g":"Mobilität","ende":""},{"id":"f3","n":"Filme","amt":10,"cur":"EUR","r":"m","g":"Abos","ende":""}],"ein":[{"id":"e1","n":"Stipendium","amt":1500,"cur":"EUR","r":"m","ende":""}],"bud":{"Essen (Einkauf)":300,"Haushalt & Drogerie":50}}
    x["css"]={"stand":[{"id":"s1","d":"2026-12-26","p":212}],"e":[{"id":"c1","d":"2026-12-28","k":"t","min":95,"was":"Krafttraining"}],"nach":{}}
    x["log"].append({"id":"ae1","d":"2026-12-28","a":"active365-Einheit","n":1})
    x["termine"]={"pruef":[{"id":"p1","d":"2027-01-28","n":"Fach A"},{"id":"p2","d":"2027-02-05","n":"Fach B"}],"ab":""}
    S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    for name,kw in (("hand",HAND),("laptop",dict(w=1300,h=900,dpr=1))):
        g=seite("2026-12-29T09:00:00",**kw);g.wait_for_timeout(1500);weg(g)
        ok(g.locator("#brunBody .cst").count()==1 and g.locator("#bankBody .bfl").count()==1,"Bereiche fehlen")
        for s in ("brunsec","banksec","events"):
            g.evaluate("s=>document.getElementById(s).scrollIntoView()",s);g.wait_for_timeout(400);g.locator("#"+s).screenshot(path=O+"v108_%s_%s.png"%(s,name))
        ok(breit(g),"zu breit "+name);print(name,g.inner_text("#brunInfo"),"|",g.inner_text("#bankInfo"),"|",g.inner_text("#evList .prz").replace("\n"," / "))
        ok(not g.evaluate("/undefined|NaN/.test(document.querySelector('#brunsec').textContent+document.querySelector('#banksec').textContent)"),"NaN")
        if name=="hand":
            # im Bereich eintragen: kein Fenster geht auf, die Seite zeichnet sich neu
            n=len(data()["css"]["e"]);tu(g,"#brunBody [data-do=cssplus][data-v='a:10']");g.wait_for_timeout(700);ok(len(data()["css"]["e"])==n+1 and not g.evaluate("document.querySelector('#dlg').classList.contains('on')"),"Fenster offen");ok("10" in g.inner_text("#brunBody .bru:nth-child(2)"),g.inner_text("#brunBody .bru:nth-child(2)"))
            g.fill("#cssPs","230");tu(g,"#cssFs button");g.wait_for_timeout(700);ok(data()["css"]["stand"][-1]["p"]==230 and "230" in g.inner_text("#brunBody .csr"),"Punktestand")
            # Hilfsfenster aus dem Bereich: nach dem Speichern zu, Bereich aktuell
            tu(g,"#bankBody [data-do=bfix][data-v='']");ok(g.locator("#dlg.on #bfF").count()==1);g.fill("#bfN","Handy");g.fill("#bfA","19,90");tu(g,"#bfF .main");g.wait_for_timeout(800);ok(not g.evaluate("document.querySelector('#dlg').classList.contains('on')") and "Handy" in g.inner_text("#bankBody"),"Fixkosten aus dem Bereich")
            # Fenster als Abkürzung bleibt
            g.evaluate("k=>{const b=document.createElement('button');b.dataset.alltag=k;document.body.append(b);b.click();b.remove()}","bank:");g.wait_for_timeout(400);ok(g.locator("#dlg.on .bfl").count()==1,"Bank-Fenster");tu(g,"#dlg [data-do=bfix][data-v='']");g.fill("#bfN","Strom");g.fill("#bfA","30");tu(g,"#bfF .main");g.wait_for_timeout(800);ok(g.locator("#dlg.on .bfl").count()==1 and "Strom" in g.inner_text("#dlgB") and "Strom" in g.inner_text("#bankBody"),"Fenster bleibt offen")
            tu(g,"#dlg [data-zu]")
            # Reihenfolge: gespeicherte Ordnung ohne die neuen Bereiche
            # Zeitalter in der Legende antippen: nur die Gebäude dieses Zeitalters, nochmal antippen: wieder alle
            n=g.locator("#bcards .bc").count();k=g.locator("#zeitL button:not(:disabled)").first;T=k.inner_text();k.click();g.wait_for_timeout(400);m=g.locator("#bcards .bc").count();print("Filter",T.replace("\n"," "),m,"von",n);ok(g.locator("#bcards .zfil").count()==1 and 0<m<=n and str(m)+" Gebäude" in T.replace("1 Gebäude","1 Gebäude"),"Filter "+T);g.evaluate("document.querySelector('#zeitL').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=O+"v108_zeitfilter.png")
            g.locator("#zeitL button.an").click();g.wait_for_timeout(400);ok(g.locator("#bcards .bc").count()==n and g.locator("#bcards .zfil").count()==0,"alle wieder da")
            print("Reihenfolge",g.evaluate("[...document.querySelectorAll('section.band')].map(s=>s.id).join(' ')"))
        g.context.close()
    def alt(x):x["ui"]={**x.get("ui",{}),"order":["inv","dayplan","quests","body","base","hq","events"]}
    x=data();alt(x);S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    g=seite("2026-12-29T09:00:00",**HAND);g.wait_for_timeout(1500);r=g.evaluate("[...document.querySelectorAll('section.band')].map(s=>s.id).join(' ')");print("alte Ordnung:",r);L=r.split();ok(L[L.index("inv")+1]=="banksec" and L[L.index("body")+1]=="brunsec",r);g.context.close()
    print("errs",errs);assert not errs;b.close();print("BEREICHE OK")
'''+"''')\n"
exec(src)
