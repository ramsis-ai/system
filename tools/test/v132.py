# v132 (Ramsis 30.12.2026): Neues Layout als Entwurf, je Gerät zuschaltbar. Räume statt einer langen Seite, Leiste, Menü mit allem, Fleißpfad von unten nach oben, Liga mit Podest.
# python v132.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    # Jeder Bereich mit Überschrift bekommt einen Schlüssel: Abschnitt und Nummer der Überschrift darin
    KEY="[...document.querySelectorAll('body>.band h2')].filter(e=>e.getClientRects().length).map(e=>{const b=e.closest('.band');return (b.id||b.tagName)+'/'+[...b.querySelectorAll('h2')].indexOf(e)})"
    GER="[...document.querySelectorAll('.rm-nur,#rmKopf,#rmDock')].filter(e=>e.getClientRects().length).map(e=>e.id)"
    ENG="document.documentElement.scrollWidth<=innerWidth";NEU="document.documentElement.classList.contains('neu')"
    wo=lambda g:g.evaluate("document.documentElement.dataset.rmseite||''");zur=lambda g:g.evaluate("(()=>{const z=document.querySelector('#rmZur');return z.hidden?'':z.textContent.trim()})()")
    geh=lambda g,r,s="":(g.evaluate("([r,s])=>"+M+".then(m=>m.geh(r,s))",[r,s]),g.wait_for_timeout(350))
    dock=lambda g,r:(g.evaluate("r=>document.querySelector(`#rmDock [data-rmr=${r}]`).click()",r),g.wait_for_timeout(450))
    tipp=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(450))
    kern=lambda:{k:data().get(k) for k in("log","tasks","spend","inv","plans","yg","lib","wish")}
    def fuell(x):
        x["tasks"]+=[{"id":"o%d"%i,"t":t,"due":d,"done":"","frog":i==0} for i,(t,d) in enumerate([("Folien gliedern","2027-01-08"),("Zimmer aufräumen","2027-01-06"),("Karten mischen üben","")])]
        x["plans"]={"2027-01-06":{"ids":["o1","o0"],"step":"Datei öffnen","time":"19:00","at":""}}
    setz(fuell)

    # 1) Ohne den Schalter bleibt alles wie in v131: kein Gerüst, der Fleißpfad läuft von oben nach unten, kein Podest
    print("Schritt 1",flush=True);g=seite("2027-01-06T19:00:00",**HAND);weg(g);ok(not g.evaluate(NEU) and g.evaluate(GER)==[],"altes Layout ist die Vorgabe",g.evaluate(GER))
    ZU="!!document.querySelector('#wishsec.cx,#wishsec .cx')";tipp(g,"#wishsec h2");ok(g.evaluate(ZU),"alt: Titel antippen klappt den Bereich ein")
    alt=g.evaluate(KEY);ok(len(alt)>=25 and "taskp/0" in alt and "ygsec/0" in alt,alt);hochAlt=g.evaluate("document.documentElement.scrollHeight");ok(hochAlt>20000,hochAlt)
    g.evaluate("document.querySelector('[data-ruhm]').click()");g.wait_for_timeout(600);tipp(g,"#ruhm [data-ruhm=pfad]");ok(g.locator("#ruhm .pfk").count()==1 and g.locator(".pfk.hoch,.pfroll").count()==0,"alter Pfad")
    y=g.evaluate("[...document.querySelectorAll('#ruhm .pk')].map(e=>e.offsetTop)");ok(y==sorted(y) and len(y)==12,"alt: Stufe 1 steht oben",y)
    tipp(g,"#ruhm [data-ruhm=liga]");ok(g.locator("#ruhm .lgtab").count()>=1 and g.locator(".rmpod").count()==0,"alte Liga ohne Podest");g.keyboard.press("Escape");g.wait_for_timeout(300);vor=kern()

    # 2) Schalter an: Dorf als Start, Leiste mit fünf Zielen, gilt für das Gerät und übersteht ein Neuladen. Die Daten bleiben unberührt
    print("Schritt 2",flush=True);tipp(g,"#layNeu");g.wait_for_timeout(600);ok(g.evaluate(NEU) and g.evaluate("localStorage.getItem('sys_lay')")=="neu" and wo(g)=="dorf-dorf",wo(g))
    ok(g.evaluate("[...document.querySelectorAll('#rmDock [data-rmr]')].filter(e=>e.getClientRects().length).map(e=>e.dataset.rmr).join(' ')")=="dorf heute ein auf menu","Leiste")
    ok(g.evaluate("[...document.querySelectorAll('#rmDock [data-rmr]')].every(b=>b.querySelector('.rm-i svg'))&&new Set([...document.querySelectorAll('#rmDock [data-rmr] .rm-i')].map(e=>e.innerHTML)).size")==13,"jeder Raum hat ein eigenes Zeichen");ok(set(g.evaluate(KEY))<={"base/0"} and g.locator("#village").is_visible(),"im Dorf steht nur das Dorf",g.evaluate(KEY))
    ok(g.evaluate(ENG) and g.evaluate("document.documentElement.scrollHeight")<1400,"Dorf: kurz und ohne Überbreite");ok(kern()==vor,"Umschalten schreibt nichts in die Daten")
    T=g.inner_text("#rmJetzt");ok("Jetzt dran" in T.replace("JETZT DRAN","Jetzt dran") and "Tägliche Quest" in T and all(x in T for x in("Jahresziele","Liga","Fleißpfad","Held")),T);g.screenshot(path=O+"v132_dorf_handy.png")
    g.reload();g.wait_for_timeout(2600);weg(g);ok(g.evaluate(NEU) and wo(g)=="dorf-dorf","bleibt nach dem Neuladen");tipp(g,"#rmJetzt .rm-j");ok(wo(g)=="heute-plan" and zur(g)=="‹ Dorf" or wo(g)=="heute-plan",wo(g),zur(g))

    # 3) Nichts geht verloren: Jede Überschrift der alten Seite steht in einem Raum. Kein Raum ragt über den Rand, kein Raum ist länger als ein Fünftel der alten Seite
    print("Schritt 3",flush=True);orte=g.evaluate(M+".then(m=>Object.entries(m.plan()).flatMap(([r,R])=>R.S.map(s=>r+':'+s.id+(s.tu?':tu':''))))");da=set();lang={}
    for o in orte:
        r,s,*tu=o.split(":")
        if tu: continue
        geh(g,r,s);ok(wo(g)==r+"-"+s,o,wo(g));da|=set(g.evaluate(KEY));lang[o]=g.evaluate("document.documentElement.scrollHeight");ok(g.evaluate(ENG),"ragt über den Rand",o)
        ok(not g.evaluate("/undefined|NaN/.test(document.querySelector('#rmKopf').textContent+document.querySelector('#rmBanner').textContent+document.querySelector('#rmTabs').textContent)"),o)
    geh(g,"geld","wunsch");ok(g.evaluate("!document.querySelector('.cx')") and g.locator("#wishsec").is_visible() and g.evaluate("document.querySelector('#wishsec').offsetHeight")>200,"im neuen Layout ist nichts eingeklappt")
    ok(set(alt)-da<={"base/0"},"fehlt im neuen Layout",sorted(set(alt)-da));ok(max(lang.values())<hochAlt/5,lang);print("alt",hochAlt,"neu längster Raum",max(lang.values()),"Räume",len(lang))
    # Das Menü listet jeden Raum und jede Seite auf, die Suche findet Bereiche über Stichworte
    dock(g,"menu");L=g.evaluate("[...document.querySelectorAll('#rmMenu .rm-kacheln [data-rmgeh]')].map(e=>e.dataset.rmgeh)");raeume={o.split(":")[0] for o in orte}-{"menu"}
    ok(raeume<=set(L) and all(":".join(o.split(":")[:2]) in L for o in orte if sum(1 for p in orte if p.split(":")[0]==o.split(":")[0])>1),"Menü vollständig",L);ok(g.evaluate(ENG));g.screenshot(path=O+"v132_menu_handy.png")
    g.fill("#rmSuch","gewicht");g.wait_for_timeout(250);F=g.evaluate("[...document.querySelectorAll('#rmFund [data-rmgeh]')].map(e=>e.dataset.rmgeh)");ok(F and all(x.startswith(("koerper","ein:koerper")) for x in F),"Suche Gewicht",F)
    g.fill("#rmSuch","gibtesnicht");g.wait_for_timeout(250);ok("Nichts gefunden" in g.inner_text("#rmFund"));g.fill("#rmSuch","backup");g.wait_for_timeout(250);tipp(g,"#rmFund [data-rmgeh]");ok(wo(g)=="system-sys" and zur(g)=="‹ Menü",wo(g),zur(g))
    ok("Version "+V in g.inner_text("footer.band") and g.locator("#expBtn").is_visible() and g.locator("[data-rmlay='0']").is_visible(),"System: Backup, Version und der Weg zurück")

    # 4) Wege: Leiste, Menü, Reiter, Zurück, Verlauf des Browsers, Sprünge aus der App
    print("Schritt 4",flush=True);dock(g,"auf");ok(wo(g)=="auf-auf" and zur(g)=="" and g.locator("#taskp").is_visible() and not g.locator("#dayplan").is_visible(),"Aufgaben, am Handy ohne den Tagesplan daneben")
    dock(g,"menu");tipp(g,"#rmMenu [data-rmgeh=arena]");ok(wo(g)=="arena-kampf" and zur(g)=="‹ Menü" and g.locator("#iboss").is_visible(),wo(g),zur(g))
    ok(g.evaluate("document.querySelector('#rmDock [data-rmr=menu]').classList.contains('on')"),"am Handy leuchtet das Menü, wenn der Raum von dort kommt")
    tipp(g,"#rmTabs [data-rmgeh='arena:liga']");ok(wo(g)=="arena-liga" and g.locator("#rmLiga .rmpod .rmpp").count()==3 and g.locator("#rmLiga .lgtab").count()>=1,"Liga mit Podest und Tabelle")
    ok(g.evaluate("(()=>{const p=n=>document.querySelector('.rmpp.p'+n+' .rmps').getBoundingClientRect();return p(1).top<p(2).top&&p(2).top<p(3).top&&p(2).left<p(1).left&&p(1).left<p(3).left})()"),"Platz 1 steht in der Mitte am höchsten")
    ok(g.evaluate("[...document.querySelectorAll('.rmpf img')].every(i=>i.complete&&i.naturalWidth>0)"),"Figuren auf dem Podest");g.screenshot(path=O+"v132_liga_handy.png")
    tipp(g,"#rmTabs [data-rmgeh='arena:pfad']");g.wait_for_timeout(500);ok(wo(g)=="arena-pfad" and g.locator("#rmPfad .pfk.hoch").count()==1)
    y=g.evaluate("[...document.querySelectorAll('#rmPfad .pk')].map(e=>e.offsetTop)");ok(len(y)==12 and y==sorted(y,reverse=True),"neu: Stufe 1 steht unten, das Ziel oben",y)
    P=g.evaluate("(()=>{const r=document.querySelector('#rmPfad .pfroll'),i=document.querySelector('#rmPfad .pfi'),s=document.querySelector('#rmPfad .pfs:not(.pfz)'),z=document.querySelector('#rmPfad .pfz');return [r.scrollTop,r.clientHeight,i.offsetTop,s.offsetTop,z.offsetTop,r.scrollHeight]})()")
    ok(P[3]>P[4]+800 and P[0]<P[2]<P[0]+P[1] and P[5]>P[1],"Start unten, Ziel oben, das Fenster zeigt die Figur",P);g.screenshot(path=O+"v132_pfad_handy.png")
    tipp(g,"#rmZur");g.wait_for_timeout(400);ok(wo(g)=="menu-menu","Zurück führt ins Menü",wo(g));dock(g,"dorf");dock(g,"heute");g.go_back();g.wait_for_timeout(500);ok(wo(g)=="dorf-dorf","Zurück im Browser",wo(g));g.go_forward();g.wait_for_timeout(500);ok(wo(g)=="heute-plan",wo(g))
    # Sprung: Die App will zu einem Bereich, der gerade nicht zu sehen ist. Dann wechselt erst der Raum
    dock(g,"dorf");g.evaluate("document.querySelector('#hbar').children[1].click()");g.wait_for_timeout(700);ok(wo(g)=="heute-plan" and zur(g)=="‹ Dorf","Leiste oben springt in den Raum",wo(g),zur(g))
    dock(g,"dorf");g.locator("#village [data-id=dojo]").first.click(force=True);g.wait_for_timeout(600);ok(wo(g)=="dorf-dorf" and g.evaluate("[...document.querySelectorAll('#bcards .bc')].filter(e=>e.getClientRects().length).map(e=>e.dataset.id).join()")=="dojo","erster Tipp: nur die Karte des Gebäudes")
    g.locator("#village [data-id=dojo]").first.click(force=True);g.wait_for_timeout(800);ok(wo(g).startswith("heute-") and zur(g)=="‹ Dorf","zweiter Tipp öffnet den Bereich",wo(g))
    dock(g,"dorf");tipp(g,"[data-rmalle]");ok(g.evaluate("[...document.querySelectorAll('#bcards .bc')].filter(e=>e.getClientRects().length).length")>8 and g.locator("#zeitL").is_visible(),"Alle Gebäude");tipp(g,"[data-rmalle]")
    # Eintragen: Gruppen zum Antippen, zuerst die Aktionen der letzten 30 Tage. Die Ansicht blendet nur aus
    dock(g,"ein");VIS="[...document.querySelectorAll('#agroups .abtn')].filter(e=>e.getClientRects().length).length";n=g.evaluate(VIS);alle=g.locator("#agroups .abtn").count()
    ok(wo(g)=="ein-akt" and g.evaluate("document.documentElement.dataset.rmgrp")=="oft" and 4<=n<=8 and alle>40,"Oft genutzt",n,alle);ok(g.evaluate("document.documentElement.scrollHeight")<1500,"Eintragen ist kurz");g.screenshot(path=O+"v132_eintragen_handy.png")
    tipp(g,"#rmGrp [data-rmgrp=alle]");ok(g.evaluate(VIS)==alle,"Alle");tipp(g,"#rmGrp [data-rmgrp=g2]");ok(g.evaluate(VIS)==g.locator("#agroups .agrp:nth-child(2) .abtn").count() and g.evaluate(ENG),"nur eine Gruppe");tipp(g,"#rmGrp [data-rmgrp=oft]");ok(g.evaluate(VIS)==n)
    dock(g,"heute");ok("rmgrp" not in g.evaluate("Object.keys(document.documentElement.dataset)"),"Eingrenzung gilt nur beim Eintragen")
    # Fenster bleiben Fenster: Ruhmeshalle und Wunderkammer öffnen sich über ihre Reiter
    dock(g,"menu");tipp(g,"#rmMenu [data-rmgeh='arena:ruhm']");g.wait_for_timeout(500);ok(g.locator("#ruhm.on").count()==1,"Ruhmeshalle");tipp(g,"#ruhm [data-ruhm=pfad]");g.wait_for_timeout(300)
    P=g.evaluate("(()=>{const r=document.querySelector('#ruhm .pfroll'),i=document.querySelector('#ruhm .pfi');return [r.scrollTop,r.clientHeight,i.offsetTop]})()");ok(P[0]<P[2]<P[0]+P[1],"auch in der Ruhmeshalle beginnt das Fenster bei der Figur",P);g.keyboard.press("Escape");g.wait_for_timeout(300)
    tipp(g,"#rmMenu [data-rmgeh='samm:kammer']");g.wait_for_timeout(600);ok(g.locator("#regal.on").count()==1,"Wunderkammer");g.keyboard.press("Escape");g.wait_for_timeout(300)

    # 5) Laptop: Leiste links mit allen Räumen, Bereiche nebeneinander, Tasten
    print("Schritt 5",flush=True);g2=seite("2027-01-06T19:00:00",w=1440,h=900,dpr=1);weg(g2);ok(not g2.evaluate(NEU),"anderes Gerät: Vorgabe alt");tipp(g2,"#layNeu");g2.wait_for_timeout(600)
    B=g2.evaluate("(()=>{const r=document.querySelector('#rmDock').getBoundingClientRect();return [r.left,r.width,r.height]})()");ok(B[0]==0 and B[1]<300 and B[2]>800,"Leiste links",B)
    ok(g2.evaluate("[...document.querySelectorAll('#rmDock [data-rmr]')].filter(e=>e.getClientRects().length).length")==13,"am Laptop stehen alle Räume in der Leiste")
    R=g2.evaluate("['#base','#rmJetzt','#events'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.width)]})");ok(R[0][0]<R[1][0] and abs(R[0][1]-R[1][1])<30 and R[2][0]==R[1][0] and R[2][1]>R[1][1],"Dorf links, Jetzt dran und Events rechts",R);g2.screenshot(path=O+"v132_dorf_laptop.png")
    g2.keyboard.press("h");g2.wait_for_timeout(400);ok(wo(g2)=="heute-plan");R=g2.evaluate("['#dayplan','#quests>.panel'].map(s=>{const r=document.querySelector(s).getBoundingClientRect();return [Math.round(r.left),Math.round(r.top)]})");ok(R[0][0]<R[1][0] and abs(R[0][1]-R[1][1])<120,"Tagesplan und Quest nebeneinander",R)
    g2.keyboard.press("2");g2.wait_for_timeout(400);ok(wo(g2)=="heute-woche");g2.keyboard.press("a");g2.wait_for_timeout(400);ok(wo(g2)=="auf-auf" and zur(g2)=="" and g2.locator("#dayplan").is_visible(),"Laptop: Tagesplan neben den Aufgaben");g2.locator("#taskp input").first.focus();g2.keyboard.type("dm");g2.wait_for_timeout(300);ok(wo(g2)=="auf-auf","Tippen in ein Feld wechselt keinen Raum")
    g2.locator("#taskp input").first.fill("");g2.evaluate("document.activeElement.blur()");g2.keyboard.press("m");g2.wait_for_timeout(400);ok(wo(g2)=="menu-menu" and g2.evaluate(ENG));g2.screenshot(path=O+"v132_menu_laptop.png")
    for r,k in(("ziele","z"),("arena","k"),("held","c"),("samm","s"),("geld","g"),("koerper","b"),("clash","x"),("system","y")):
        g2.keyboard.press(k);g2.wait_for_timeout(350);ok(wo(g2).startswith(r+"-") and g2.evaluate(ENG) and zur(g2)=="","Laptop: Taste",k,wo(g2),zur(g2))
    tipp(g2,"#rmDock [data-rmr=menu]");tipp(g2,"#rmMenu [data-rmgeh='ziele:fahr']");ok(wo(g2)=="ziele-fahr" and zur(g2)=="‹ Menü","aus dem Menü führt Zurück ins Menü",zur(g2))
    g2.context.close()

    # 6) Zurück zum alten Layout: alles wie vorher, auch nach dem Neuladen. Daten unverändert
    print("Schritt 6",flush=True);geh(g,"system");tipp(g,"[data-rmlay='0']");g.wait_for_timeout(600);ok(not g.evaluate(NEU) and g.evaluate("localStorage.getItem('sys_lay')") is None and g.evaluate(GER)==[],"wieder alt")
    ok(g.evaluate(KEY)==alt,"dieselben Bereiche in derselben Reihenfolge");ok(g.evaluate(ZU),"der eingeklappte Bereich ist wieder eingeklappt");ok(abs(g.evaluate("document.documentElement.scrollHeight")-hochAlt)<400,"dieselbe Länge",g.evaluate("document.documentElement.scrollHeight"),hochAlt)
    ok(g.evaluate("!document.querySelector('.rm-an,.rm-teil,.rm-aus')&&!document.documentElement.dataset.raum"),"keine Reste");g.reload();g.wait_for_timeout(2600);weg(g);ok(not g.evaluate(NEU) and g.evaluate(KEY)==alt);ok(kern()==vor,"Daten unverändert");tipp(g,"#wishsec h2");ok(not g.evaluate(ZU),"alt: Titel antippen klappt wieder aus")

    # 7) Zuletzt, weil es die Daten ändert: Im neuen Layout wird wirklich eingetragen
    print("Schritt 7",flush=True);tipp(g,"#layNeu");g.wait_for_timeout(500);dock(g,"ein");zahl=lambda a:sum(e.get("n",1) for e in data()["log"] if e["a"]==a and e["d"]=="2027-01-06")
    a=g.evaluate("[...document.querySelectorAll('#agroups .abtn')].find(e=>e.getClientRects().length).dataset.a");n0=zahl(a);g.locator("#agroups .abtn[data-a='%s']"%a).click();g.wait_for_timeout(1200);ok(zahl(a)==n0+1,"Eintrag im neuen Layout",a,n0,zahl(a))
    print("errs",errs);ok(not errs,errs);b.close();print("V132 OK")
'''+"''')\n"
exec(src)
