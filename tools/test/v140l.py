# v140, Layout (Wünsche Ramsis 31.12.2026): Übersicht der Gebäude am Laptop, Startseite zum Selberbauen, Titel und Sammelbuch als Reiter beim Helden, Ruhmeshalle und Wunderkammer als Seiten statt Fenster, Studium nur noch bei den Zielen.
# python v140l.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    geh=lambda g,r,s="":(g.evaluate("([r,s])=>"+M+".then(m=>m.geh(r,s))",[r,s]),g.wait_for_timeout(450))
    tipp=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(500))
    wo=lambda g:g.evaluate("document.documentElement.dataset.rmseite||''");ENG="document.documentElement.scrollWidth<=innerWidth"
    da=lambda g,s:g.evaluate("s=>[...document.querySelectorAll(s)].some(e=>e.getClientRects().length>0)",s)
    neu=lambda g:(weg(g),tipp(g,"#layNeu"),g.wait_for_timeout(600));LAP=dict(w=1440,h=820,dpr=1)
    setz(lambda x:x["inv"].update(pets=["p_ei","m_echse","p_eule3"]));kern=lambda:{k:data().get(k) for k in("log","tasks","spend","inv","plans","yg","lib","wish","samm","ui")}

    # 1) Laptop: Jedes Gebäude steht in der Übersicht neben dem Dorf. Klick im Dorf zeigt seine Karte im sichtbaren Bereich, ohne dass die Seite springt. Der Pfeil führt hin
    print("Schritt 1",flush=True);g=seite("2027-01-06T19:00:00",**LAP);weg(g);ok(g.evaluate("document.querySelector('#bcards').parentElement.id")=="base" and da(g,"#bc-bib .h"),"altes Layout: Karten wie bisher unter dem Dorf");neu(g);vor=kern()
    ok(g.evaluate("document.querySelector('#bcards').parentElement.id")=="rmGeb","Übersicht neben dem Dorf");N=g.evaluate("[...document.querySelectorAll('#bcards .bc')].filter(e=>e.getClientRects().length).map(e=>e.dataset.id)");ok(len(N)==15 and not da(g,"#bcards .bc:not(.sel) .h"),"alle 15 Gebäude, kurz",N)
    G=g.evaluate("[...document.querySelectorAll('#village .b[data-id]')].map(e=>e.dataset.id)");ok(len(G)==13,G)
    for h in G:
        if h=="wunder":continue
        g.evaluate("scrollTo(0,0)");g.evaluate("h=>document.querySelector('#village .b[data-id='+h+']').dispatchEvent(new MouseEvent('click',{bubbles:true}))",h);g.wait_for_timeout(700)
        R=g.evaluate("(()=>{const s=[...document.querySelectorAll('#bcards .bc.sel')],r=s[0].getBoundingClientRect(),v=document.querySelector('#village').getBoundingClientRect();return [s.length,s[0].dataset.id,r.top,r.bottom,innerHeight,scrollY,r.left>=v.right]})()")
        ok(R[0]==1 and R[1]==h and R[2]>=50 and R[3]<=R[4] and R[5]==0 and R[6] and wo(g)=="dorf-dorf","Karte sichtbar neben dem Dorf",h,R)
    x,y=g.evaluate("(()=>{scrollTo(0,0);const r=document.querySelector('#village .b[data-id=halle] image').getBoundingClientRect();return [r.x+r.width/2,r.y+r.height/2]})()");g.mouse.click(x,y);g.wait_for_timeout(700);ok(g.evaluate("document.querySelector('#bcards .bc.sel').dataset.id")=="halle","echter Mausklick aufs Gebäude")
    g.screenshot(path=O+"v140l_dorf_laptop.png")
    for h,z in(("akad","ziele-stud"),("bib","samm-bib"),("dojo","heute-"),("schatz","ein-geld geld-gold"),("rathaus","ein-akt"),("radio","ein-akt"),("oper","ein-akt"),("halle","ein-akt"),("arena","arena-liga"),("farm","ein-akt"),("festung","clash-"),("wunder","samm-kammer ein-akt"),("bank","Fenster"),("brunnen","Fenster"),("kino","samm-bib Fenster")):
        geh(g,"dorf");g.locator("#bc-"+h+" .zrb").first.click();g.wait_for_timeout(700);w="Fenster" if da(g,"#dlg,#kinoV,#kino") else wo(g);print("  ",h,w);ok(any(w.startswith(q) for q in z.split()),"Pfeil führt hin",h,w)
        g.keyboard.press("Escape");g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(200)
    geh(g,"dorf");g.locator("#bc-farm .t").click();g.wait_for_timeout(500);ok(g.evaluate("document.querySelector('#bcards .bc.sel').dataset.id")=="farm" and "Farm" in g.evaluate("[...document.querySelectorAll('#village .plate')].filter(e=>e.querySelector('.pz')).map(e=>e.textContent).join()"),"Klick in der Übersicht markiert das Haus im Dorf")
    # Wird das Fenster schmal, ziehen die Karten zurück unter das Dorf
    g.set_viewport_size({"width":800,"height":820});g.wait_for_timeout(500);ok(g.evaluate("document.querySelector('#bcards').parentElement.id")=="base" and g.evaluate(ENG),"schmal");g.set_viewport_size({"width":1440,"height":820});g.wait_for_timeout(500);ok(g.evaluate("document.querySelector('#bcards').parentElement.id")=="rmGeb","wieder breit")

    # 2) Ruhmeshalle: normale Seite, zwei Ansichten, Zeitraum. Jeder Weg dorthin führt auf die Seite, nie in ein Fenster
    print("Schritt 2",flush=True);geh(g,"dorf");tipp(g,"#bc-rathaus [data-ruhm=du]");ok(wo(g)=="arena-ruhm" and not da(g,"#ruhm") and "Deine Bestwerte" in g.inner_text("#rmRuhm"),wo(g));tipp(g,"#rmRuhm [data-ruhmz=monat]");ok(g.locator("#rmRuhm [data-ruhmz=monat][aria-pressed=true]").count()==1 and not da(g,"#ruhm"))
    tipp(g,"#rmRuhm [data-ruhm=siege]");ok("Wächter-Sammlung" in g.inner_text("#rmRuhm") and wo(g)=="arena-ruhm" and g.evaluate(ENG));g.screenshot(path=O+"v140l_ruhm_laptop.png");geh(g,"heute","rueck");tipp(g,"#rmRb [data-ruhm=du]");ok(wo(g)=="arena-ruhm" and "Deine Bestwerte" in g.inner_text("#rmRuhm"),wo(g))
    # Studium steht nur noch bei den Zielen
    P=g.evaluate(M+".then(m=>Object.entries(m.plan()).flatMap(([r,R])=>R.S.filter(s=>s.E.some(e=>e[0]=='#studsec')).map(s=>r+':'+s.id)))");ok(P==["ziele:stud"],P)

    # 3) Held: Titel und Sammelbuch als Reiter. Im Inventar steht, was man hat, im Sammelbuch auch, was fehlt
    print("Schritt 3",flush=True);geh(g,"held","titel");ok(da(g,"#titles [data-title]") and not da(g,"#chrBox"));geh(g,"held","inv");ok(da(g,"#invGrid [data-pet=p_ei]") and not da(g,"#invGrid .it.zu") and "unten im Shop" not in g.inner_text("#hq"),"Inventar nur Eigenes");tipp(g,"#invGrid [data-rmgeh]");ok(wo(g)=="held-buch",wo(g))
    T=g.inner_text("#rmBuch");ok(all(w in T for w in("Begleiter 2 von","Reittiere 1 von","Volle Paare 1 von","Rüstung, Umhänge und mehr","Deko fürs Dorf")),T[:400]);ok(g.locator("#rmBuch [data-pet]").count()==3 and g.locator("#rmBuch .it.zu").count()>30 and g.locator("#rmBuch .sbp .voll").count()==1 and not __import__("re").search("undefined|NaN|null",T),T[-300:])
    tipp(g,"#rmBuch [data-pet=p_eule3]");ok(da(g,"#tierV"),"Tier öffnet seine Vorstellung");g.keyboard.press("Escape");g.wait_for_timeout(300);tipp(g,"#rmBuch [data-zeig^=u_],#rmBuch [data-zeig]");ok(wo(g)=="held-shop" or da(g,"#tierV"),"aus dem Sammelbuch in den Shop",wo(g));g.keyboard.press("Escape")

    # 4) Wunderkammer als Seite: leer mit Knopf zum Einlesen, danach das Regal. Ein Stück öffnet sich darüber, Escape schließt nur das Stück
    print("Schritt 4",flush=True);geh(g,"dorf");g.evaluate("document.querySelector('#village .b[data-id=wunder]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_timeout(700);ok(wo(g)=="samm-kammer" and da(g,"#rmKam #regal") and not g.evaluate("document.documentElement.classList.contains('regzu')"),"Tipp aufs Haus",wo(g))
    ok("noch nichts" in g.inner_text("#regB") and da(g,"#regB [data-rdatei]") and g.locator("#regFa .on").inner_text().startswith("Habe ich"),"leer: sagt, was zu tun ist")
    F1=O+"v140l_sammlung.json";open(F1,"w").write(json.dumps({"art":"sammlung","par":[{"id":"x%d"%i,"n":"Duft Nummer %d"%i,"b":"Haus "+"ABC"[i%3],"img":1+i*3} for i in range(12)],"spi":[{"id":"y%d"%i,"n":"Spiel %d"%i,"img":70+i*2} for i in range(6)]}))
    g.set_input_files("#regF",F1);g.wait_for_timeout(1000);ok(g.locator("#regB .regk img").count()==12,"zwölf Düfte mit Bild");g.wait_for_timeout(1200);g.screenshot(path=O+"v140l_kammer_laptop.png")
    g.keyboard.press("Escape");g.wait_for_timeout(200);ok(da(g,"#rmKam #regal") and wo(g)=="samm-kammer","Escape schließt die Seite nicht");g.locator("#regB .regk").nth(1).click();g.wait_for_timeout(900);R=g.evaluate("(()=>{const r=document.querySelector('#regS').getBoundingClientRect();return [r.left,r.top,r.width,innerWidth,r.height,innerHeight]})()");ok(R[0]==0 and R[1]==0 and abs(R[2]-R[3])<=16 and R[4]==R[5],"das Stück liegt über allem",R)
    n=g.inner_text("#regH");g.keyboard.press("ArrowRight");g.wait_for_timeout(500);ok(g.inner_text("#regH")!=n);g.keyboard.press("d");g.wait_for_timeout(200);ok(wo(g)=="samm-kammer","Tasten für Räume ruhen, solange ein Stück offen ist");g.keyboard.press("Escape");g.wait_for_timeout(300);ok(not da(g,"#regS") and da(g,"#regal"))
    tipp(g,"[data-rart=spi]");ok(g.locator("#regB .regk").count()==6);tipp(g,"[data-rart=par]");tipp(g,"[data-rfach=will]");n=g.locator("#regB .regn b").first.inner_text();g.locator("#regB .regk").first.click();g.wait_for_timeout(700);tipp(g,"[data-rwunsch]");g.wait_for_timeout(600);ok(wo(g)=="samm-wunsch" and n in g.inner_text("#wishList"),"zur Wunschliste",wo(g),n)
    geh(g,"dorf");ok(not da(g,"#regal"));g.keyboard.press("s");g.wait_for_timeout(300);g.keyboard.press("3");g.wait_for_timeout(500);ok(wo(g)=="samm-kammer" and g.locator("#regB .regk").count()==12,"wieder da, mit dem Regal")
    # Zurück im alten Layout ist es wieder ein Fenster
    geh(g,"system");tipp(g,"[data-rmlay='0']");ok(not da(g,"#regal") and g.evaluate("document.querySelector('#regal').parentElement===document.body&&document.querySelector('#bcards').parentElement.id=='base'"),"altes Layout räumt auf");tipp(g,"[data-regal=par]");ok(g.locator("#regal.on:not(.hier)").count()==1);g.keyboard.press("Escape");g.wait_for_timeout(300);ok(not da(g,"#regal"))
    tipp(g,"#bcards [data-ruhm=du]");ok(da(g,"#ruhm"),"alt: Ruhmeshalle als Fenster");g.keyboard.press("Escape");tipp(g,"#invTabs [data-fach=pets]");ok(g.locator("#invGrid .it.zu").count()>5 and "Sammelbuch" in g.inner_text("#invGrid"),"alt: Sammelbuch im Inventar");g.context.close()

    # 5) Startseite bearbeiten am Handy: Kacheln dazu, weg, verschieben, Leiste unten, Felder zum Tag. Gilt nach dem Neuladen, ändert keine Daten
    print("Schritt 5",flush=True);g=seite("2027-01-06T19:00:00",**HAND);neu(g);vor=kern();K=lambda:g.evaluate("[...document.querySelectorAll('.rm-sw [data-rmgeh]')].map(e=>e.dataset.rmgeh)");D5=lambda:g.evaluate("[...document.querySelectorAll('#rmDock .rm-d5 [data-rmr]')].filter(e=>e.getClientRects().length).map(e=>e.dataset.rmr)")
    ok(K()==["ziele:jahr","arena:liga","arena:pfad","held:char"] and D5()==["dorf","heute","ein","auf","menu"],K(),D5());tipp(g,".rm-be");ok(wo(g)=="system-start" and g.evaluate(ENG),wo(g));man=lambda x:tipp(g,"#rmAnp [data-rman='%s']"%x)
    man("k:dazu:held:buch");man("k:hoch:held:buch");man("k:weg:arena:liga");man("k:runter:ziele:jahr");ok(g.evaluate("document.activeElement.dataset.rman")=="k:runter:ziele:jahr","der Knopf behält den Fokus")
    ok(g.locator("#rmAnp [data-rman^='l:dazu']:not([disabled])").count()==0,"Leiste voll");man("l:weg:auf");man("l:dazu:arena");ok(D5()==["dorf","heute","ein","arena","menu"],D5());man("h:um:woop");g.screenshot(path=O+"v140l_start_handy.png",full_page=True)
    KLEIN=g.evaluate("[...document.querySelectorAll('#rmAnp button')].filter(b=>b.getClientRects().length&&b.offsetHeight<40).map(b=>b.textContent)");ok(not [k for k in KLEIN if k not in("Fertig","Zurück zur Vorgabe")],"Knöpfe groß genug",KLEIN)
    SOLL=["arena:pfad","ziele:jahr","held:buch","held:char"];tipp(g,"#rmAnp [data-rmgeh=dorf]");ok(wo(g)=="dorf-dorf" and K()==SOLL,K());ok(g.evaluate("[...document.querySelectorAll('#hbar .hbf')].filter(e=>e.getClientRects().length).length")==2,"zwei Felder zum Tag");g.screenshot(path=O+"v140l_dorf_handy.png")
    tipp(g,"#rmDock [data-rmr=arena]");ok(wo(g)=="arena-kampf" and g.locator("#rmZur").is_hidden() and g.evaluate("document.querySelector('#rmDock [data-rmr=arena]').classList.contains('on')"),"Arena aus der Leiste, ohne Zurück");tipp(g,"#rmDock [data-rmr=menu]");tipp(g,"#rmMenu [data-rmgeh=auf]");ok(wo(g)=="auf-auf" and "Menü" in g.inner_text("#rmZur"),"Aufgaben jetzt über das Menü")
    g.reload();g.wait_for_timeout(2600);weg(g);ok(K()==SOLL and D5()[3]=="arena","gemerkt",K(),D5());ok(kern()==vor,"Daten unverändert")
    geh(g,"system","start")
    for z in("held:shop","held:titel","samm:kammer","samm:bib"):man("k:dazu:"+z)
    ok(g.locator("#rmAnp [data-rman^='k:dazu']:not([disabled])").count()==0,"höchstens acht");geh(g,"dorf");ok(len(K())==8 and g.evaluate(ENG) and g.evaluate("[...document.querySelectorAll('.rm-sw button')].every(b=>b.scrollWidth<=b.clientWidth+1)"),"acht Kacheln passen");g.screenshot(path=O+"v140l_dorf8_handy.png");geh(g,"heute");ok(g.evaluate("[...document.querySelectorAll('#hbar .hbf')].filter(e=>e.getClientRects().length).length")==3,"Heute zeigt weiter alle drei")
    geh(g,"system","start");man("alles:vorgabe:");ok(g.evaluate("localStorage.getItem('sys_start')") is None and D5()[3]=="auf","Vorgabe")
    # Kaputte oder veraltete Einträge stören nicht
    g.evaluate("localStorage.setItem('sys_start','{\"k\":[\"gibts:nicht\",\"held:shop\",\"held:shop\"],\"l\":\"x\",\"h\":[7]}')");g.reload();g.wait_for_timeout(2600);weg(g);ok(K()==["held:shop"] and len(D5())==5,K(),D5());g.evaluate("localStorage.setItem('sys_start','kaputt')");g.reload();g.wait_for_timeout(2600);weg(g);ok(len(K())==4)
    # Handy: Reiter des Helden stehen alle da, Seiten ragen nicht über den Rand
    for r,s in(("held","buch"),("held","titel"),("arena","ruhm"),("samm","kammer"),("system","start")):
        geh(g,r,s);ok(wo(g)==r+"-"+s and g.evaluate(ENG) and g.evaluate("[...document.querySelectorAll('#rmTabs button')].every(b=>{const q=b.getBoundingClientRect();return q.left>=0&&q.right<=innerWidth})"),r,s)
    print("errs",errs);ok(not errs,errs);b.close();print("V140L OK")
'''+"''')\n"
exec(src)
