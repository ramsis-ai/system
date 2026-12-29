# Vom Gebäude zur Rubrik (v110, Ramsis 28.12.2026): Der erste Tipp wählt, der zweite springt. Dazu der Knopf in jeder Karte. python rubrik.py (nutzt zeitalter.py aus /home/claude/t)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    for d in range(1,20):
        for a in ["Lernblock (30 Min)","Tagesplanung gemacht","Podcast gehört","Krafttraining","active365-Einheit","Budget-Check gemacht"]:eintrag(a,"2026-12-%02d"%d,1)
    weg="#cele,#awake,#heute{display:none!important}html{scroll-behavior:auto!important}"
    oben=lambda g,s:g.evaluate("s=>Math.round(document.querySelector(s).getBoundingClientRect().top)",s)
    sicht=lambda g,s:g.evaluate("s=>{const e=document.querySelector(s);if(!e)return false;const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}",s)
    gew=lambda g:g.evaluate("[...document.querySelectorAll('#village .b.sel')].map(x=>x.dataset.id).join()")
    ziel=lambda g:g.evaluate("[...document.querySelectorAll('.abtn.ziel')].map(x=>x.dataset.a).join()")
    hin=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(250)) # in einem Schritt: Die Karten werden zwischendurch neu gezeichnet
    def haus(g,id,tipp=True):
        hin(g,"#village");g.wait_for_timeout(500);bx=g.locator('#village .b[data-id="%s"] .bd'%id).bounding_box();x,y=bx["x"]+bx["width"]/2,bx["y"]+bx["height"]*.6
        (g.touchscreen.tap if tipp else g.mouse.click)(x,y);g.wait_for_timeout(1500);return x,y
    def nah(g,s,was):
        t=oben(g,s);assert -20<=t<=330,(was,s,t) # v115: unter der festen Leiste (64 px) statt am oberen Rand

    # ---------- Handy ----------
    g=seite("2026-12-23T12:00:00",**HAND);g.wait_for_timeout(1200);g.add_style_tag(content=weg)
    K=g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(c=>[c.dataset.id,[...c.querySelectorAll('.zrb')].map(b=>b.textContent.trim()).join('|')]))");print(K)
    assert all(K[k] for k in K),"jede Karte hat genau einen Knopf zur Rubrik";assert all("|" not in v for v in K.values())
    assert K["bib"]=="➜ Bibliothek" and K["halle"]=="➜ Krafttraining eintragen" and K["rathaus"]=="✏️ Eintragen" and "Kinoliste" in K["kino"] and "Bank" in K["bank"]
    # 1) Gebäude antippen: Es ist gewählt und die Karte kommt. Karte antippen: zur Rubrik
    haus(g,"bib");assert gew(g)=="bib" and sicht(g,"#bc-bib") and g.locator("#bc-bib.sel").count()==1,(gew(g),oben(g,"#bc-bib"))
    g.locator("#bc-bib .t b").tap();g.wait_for_timeout(1500);nah(g,"#lib","Karte Bibliothek, zweiter Tipp");g.screenshot(path=O+"rub_handy_bib.png")
    # 2) Name in der Liste: erster Tipp wählt (Gebäude leuchtet), zweiter springt zur Aktion in „Eintragen“
    hin(g,"#bc-halle");y0=g.evaluate("scrollY");g.locator("#bc-halle .t b").tap();g.wait_for_timeout(900)
    assert gew(g)=="halle" and abs(g.evaluate("scrollY")-y0)<40 and not ziel(g),"erster Tipp wählt nur"
    g.screenshot(path=O+"rub_handy_karte.png");g.locator("#bc-halle .t b").tap();g.wait_for_timeout(1500);assert ziel(g)=="Krafttraining" and sicht(g,".abtn.ziel"),ziel(g);g.screenshot(path=O+"rub_handy_halle.png")
    g.wait_for_timeout(2700);assert not ziel(g),"Markierung geht wieder weg"
    # 3) Knopf in der Karte: sofort, auch ohne dass die Karte gewählt ist
    for id,pr in (("radio","Podcast gehört"),("farm","Ernährungsgewohnheit gehalten"),("arena","Ausdauertraining"),("oper","Vortrag geübt + aufgenommen")):
        hin(g,'[data-rubrik="%s"]'%id);g.locator('[data-rubrik="%s"]'%id).tap();g.wait_for_timeout(1300);assert ziel(g)==pr and sicht(g,".abtn.ziel"),(id,ziel(g));g.wait_for_timeout(2700)
    for id,s in (("dojo","#dayplan"),("schatz","#inv"),("rathaus","#entry")):
        hin(g,'[data-rubrik="%s"]'%id);g.locator('[data-rubrik="%s"]'%id).tap();g.wait_for_timeout(1300);nah(g,s,id)
    # 4) Eingeklappter Bereich geht auf
    g.evaluate("document.querySelector('#entry h2').click()");g.wait_for_timeout(500);zu=g.evaluate("document.querySelector('#entry .cx')!==null||document.querySelector('#entry').classList.contains('cx')");print("eingeklappt",zu)
    if zu:
        hin(g,'[data-rubrik="rathaus"]');g.locator('[data-rubrik="rathaus"]').tap();g.wait_for_timeout(1300);assert not g.evaluate("document.querySelector('#entry .cx')!==null||document.querySelector('#entry').classList.contains('cx')"),"Bereich bleibt zu";nah(g,"#entry","eingeklappt")
    # 5) Bank und Brunnen: Fenster wie der Knopf, Kino: Kinoliste, Festung: Clash-Zentrale
    for id in ("bank","brunnen"):
        hin(g,"#bc-%s"%id);g.locator("#bc-%s .t b"%id).tap();g.wait_for_timeout(600);assert not g.locator("#dlg.on").count();g.locator("#bc-%s .t b"%id).tap();g.wait_for_timeout(900);assert g.locator("#dlg.on").count()==1,id;g.locator("#dlg [data-zu]").first.tap();g.wait_for_timeout(500)
    hin(g,"#bc-kino");g.locator("#bc-kino .t b").tap();g.wait_for_timeout(500);g.locator("#bc-kino .t b").tap();g.wait_for_timeout(1500);nah(g,"#libKino","Kino")
    if g.locator("#bc-festung").count():
        hin(g,"#bc-festung");g.locator("#bc-festung .t b").tap();g.wait_for_timeout(500);g.locator("#bc-festung .t b").tap();g.wait_for_timeout(1500);nah(g,"#cocsec","Festung")
    assert not errs,errs

    # ---------- Laptop ----------
    g=seite("2026-12-23T12:00:00");g.wait_for_timeout(1200);g.add_style_tag(content=weg)
    # 6) Zweiter Klick aufs selbe Gebäude springt, zwei schnelle Klicks bleiben Vergrößern
    x,y=haus(g,"dojo",False);assert gew(g)=="dojo";haus(g,"dojo",False);nah(g,"#dayplan","zweiter Klick aufs Dojo")
    hin(g,"#village");g.wait_for_timeout(400);bx=g.locator('#village .b[data-id="oper"] .bd').bounding_box();g.mouse.dblclick(bx["x"]+bx["width"]/2,bx["y"]+bx["height"]*.6);g.wait_for_timeout(1200)
    assert gew(g)=="oper" and not ziel(g) and g.locator("#village.zoomed").count()==1,"Doppelklick vergrößert und springt nicht"
    # 7) Tastatur: Enter auf dem gewählten Gebäude
    g.evaluate("document.querySelector('#village .b[data-id=\"oper\"]').focus()");g.wait_for_timeout(700);g.keyboard.press("Enter");g.wait_for_timeout(1300);assert ziel(g)=="Vortrag geübt + aufgenommen",ziel(g)
    # 8) Saison 2027: Akademie führt zum Studium
    g=seite("2027-01-05T12:00:00");g.wait_for_timeout(1200);g.add_style_tag(content=weg);t=g.locator("#bc-kino").inner_text();assert "Filme und Serien" in t and "Normaltempo" in t and "Wächst mit dem Rathaus" not in t,t # v111: das Kino zählt selbst
    assert g.locator("#bc-arena .zrb").inner_text()=="🏆 Liga öffnen";g.locator("#bc-arena .zrb").click();g.wait_for_timeout(700);assert g.locator("#ruhm.on").count()==1 and "Liga" in g.locator("#ruB").inner_text();g.locator("#ruX").click();g.wait_for_timeout(400) # v111: Arena = Liga und Bosskämpfe
    t=g.locator("#bc-arena").inner_text();assert "Liga und Bosskämpfe" in t,t;t=g.locator("#bc-halle").inner_text();assert "jeder andere Sport" in t,t
    assert g.locator('[data-rubrik="akad"]').inner_text()=="➜ Studium";hin(g,'[data-rubrik="akad"]');g.locator('[data-rubrik="akad"]').click();g.wait_for_timeout(1300);nah(g,"#studsec","Akademie")
    # 9) Vergrößertes Dorf (28.12.2026): Antippen wählt weiterhin das Gebäude, Ziehen verschiebt nur. Vorher ging der Klick ans Bild selbst, weil der Zeiger schon beim Antippen festgehalten wurde
    g=seite("2026-12-23T12:00:00");g.wait_for_timeout(1200);g.add_style_tag(content=weg);hin(g,"#village");g.wait_for_timeout(300)
    bx=g.locator("#village").bounding_box();g.mouse.dblclick(bx["x"]+bx["width"]/2,bx["y"]+bx["height"]/2);g.wait_for_timeout(900);assert g.locator("#village.zoomed").count()==1
    oben_=lambda:g.evaluate("window.scrollTo(0,document.querySelector('#village').getBoundingClientRect().top+scrollY-80)")
    sichtbar=lambda:g.evaluate("[...document.querySelectorAll('#village .b')].map(b=>{const r=b.querySelector('.bd').getBoundingClientRect(),s=document.querySelector('#village').getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height*.6;const frei=!b.closest('[data-bau]')&&!b.querySelector('[data-bau]')&&!document.querySelector('#village [data-bau^=\"'+b.dataset.id+':\"]')&&(e=>e&&e.closest('.b')===b)(document.elementFromPoint(x,y));return [b.dataset.id,x,y,frei&&x>s.x+40&&x<s.right-40&&y>s.y+40&&y<Math.min(s.bottom,innerHeight)-40&&y>100]}).filter(v=>v[3])")
    oben_();g.wait_for_timeout(300);z=[v for v in sichtbar() if v[0]!=gew(g)][0];g.mouse.click(z[1],z[2]);g.wait_for_timeout(1200);assert gew(g)==z[0],("vergrößert antippen",z[0],gew(g))
    oben_();g.wait_for_timeout(300);vb=g.get_attribute("#village","viewBox");y0=g.evaluate("scrollY");z=[v for v in sichtbar() if v[0]!=gew(g)][0];alt=gew(g)
    g.mouse.move(z[1],z[2]);g.mouse.down();g.mouse.move(z[1]-60,z[2]-30,steps=6);g.mouse.up();g.wait_for_timeout(900)
    assert g.get_attribute("#village","viewBox")!=vb and gew(g)==alt and abs(g.evaluate("scrollY")-y0)<40 and not ziel(g),("ziehen",vb,g.get_attribute("#village","viewBox"),alt,gew(g))
    # 10) Handy (28.12.2026): Mit der Akademie reicht der Start-Ausschnitt weiter nach rechts, sie ist ganz zu sehen. Ohne Akademie bleibt er, wie er war
    g=seite("2026-12-23T12:00:00",**HAND);g.wait_for_timeout(1000);vb=g.get_attribute("#village","viewBox");assert vb.startswith("116.0 104.0 968.0"),vb
    g=seite("2027-01-05T12:00:00",**HAND);g.wait_for_timeout(1000);vb=g.get_attribute("#village","viewBox");assert vb.startswith("116.0 104.0 1004.0"),vb
    r=g.evaluate("(()=>{const s=document.querySelector('#village').getBoundingClientRect(),b=document.querySelector('#village .b[data-id=\"akad\"] .bd').getBoundingClientRect();return Math.round(b.right-s.right)})()");assert r<=0,("Akademie ragt rechts aus dem Bild",r)
    assert not errs,errs;print("OK rubrik");b.close()
'''+"''')\n"
exec(src)
