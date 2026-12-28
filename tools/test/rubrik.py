# Vom Gebäude zur Rubrik (v110, Ramsis 28.12.2026): Der erste Tipp wählt, der zweite springt. Dazu der Knopf in jeder Karte. python rubrik.py (nutzt zeitalter.py aus /home/claude/t)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    for d in range(1,20):
        for a in ["Lernblock (30 Min)","Tagesplanung gemacht","Podcast gehört","Krafttraining","active365-Einheit","Budget-Check gemacht"]:eintrag(a,"2026-12-%02d"%d,1)
    weg="#cele,#awake,#heute{display:none!important}html{scroll-behavior:auto!important}"
    oben=lambda g,s:g.evaluate("s=>Math.round(document.querySelector(s).getBoundingClientRect().top)",s)
    sicht=lambda g,s:g.evaluate("s=>{const e=document.querySelector(s);if(!e)return false;const r=e.getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight}",s)
    gew=lambda g:g.evaluate("[...document.querySelectorAll('#village .b.sel')].map(x=>x.dataset.id).join()")
    ziel=lambda g:g.evaluate("[...document.querySelectorAll('.abtn.ziel')].map(x=>x.dataset.a).join()")
    def haus(g,id,tipp=True):
        g.locator("#village").scroll_into_view_if_needed();g.wait_for_timeout(500);bx=g.locator('#village .b[data-id="%s"] .bd'%id).bounding_box();x,y=bx["x"]+bx["width"]/2,bx["y"]+bx["height"]*.6
        (g.touchscreen.tap if tipp else g.mouse.click)(x,y);g.wait_for_timeout(1500);return x,y
    def nah(g,s,was):
        t=oben(g,s);assert -20<=t<=260,(was,s,t)

    # ---------- Handy ----------
    g=seite("2026-12-23T12:00:00",**HAND);g.wait_for_timeout(1200);g.add_style_tag(content=weg)
    K=g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(c=>[c.dataset.id,[...c.querySelectorAll('.zrb')].map(b=>b.textContent.trim()).join('|')]))");print(K)
    assert all(K[k] for k in K),"jede Karte hat genau einen Knopf zur Rubrik";assert all("|" not in v for v in K.values())
    assert K["bib"]=="➜ Bibliothek" and K["halle"]=="➜ Krafttraining eintragen" and K["rathaus"]=="✏️ Eintragen" and "Kinoliste" in K["kino"] and "Bank" in K["bank"]
    # 1) Gebäude antippen: Es ist gewählt und die Karte kommt. Karte antippen: zur Rubrik
    haus(g,"bib");assert gew(g)=="bib" and sicht(g,"#bc-bib") and g.locator("#bc-bib.sel").count()==1,(gew(g),oben(g,"#bc-bib"))
    g.locator("#bc-bib .t b").tap();g.wait_for_timeout(1500);nah(g,"#lib","Karte Bibliothek, zweiter Tipp");g.screenshot(path=O+"rub_handy_bib.png")
    # 2) Name in der Liste: erster Tipp wählt (Gebäude leuchtet), zweiter springt zur Aktion in „Eintragen“
    g.locator("#bc-halle").scroll_into_view_if_needed();y0=g.evaluate("scrollY");g.locator("#bc-halle .t b").tap();g.wait_for_timeout(900)
    assert gew(g)=="halle" and abs(g.evaluate("scrollY")-y0)<40 and not ziel(g),"erster Tipp wählt nur"
    g.screenshot(path=O+"rub_handy_karte.png");g.locator("#bc-halle .t b").tap();g.wait_for_timeout(1500);assert ziel(g)=="Krafttraining" and sicht(g,".abtn.ziel"),ziel(g);g.screenshot(path=O+"rub_handy_halle.png")
    g.wait_for_timeout(2700);assert not ziel(g),"Markierung geht wieder weg"
    # 3) Knopf in der Karte: sofort, auch ohne dass die Karte gewählt ist
    for id,pr in (("radio","Podcast gehört"),("farm","Ernährungsgewohnheit gehalten"),("arena","Ausdauertraining"),("oper","Vortrag geübt + aufgenommen")):
        g.locator('[data-rubrik="%s"]'%id).scroll_into_view_if_needed();g.locator('[data-rubrik="%s"]'%id).tap();g.wait_for_timeout(1300);assert ziel(g)==pr and sicht(g,".abtn.ziel"),(id,ziel(g));g.wait_for_timeout(2700)
    for id,s in (("dojo","#dayplan"),("schatz","#inv"),("rathaus","#entry")):
        g.locator('[data-rubrik="%s"]'%id).scroll_into_view_if_needed();g.locator('[data-rubrik="%s"]'%id).tap();g.wait_for_timeout(1300);nah(g,s,id)
    # 4) Eingeklappter Bereich geht auf
    g.evaluate("document.querySelector('#entry h2').click()");g.wait_for_timeout(500);zu=g.evaluate("document.querySelector('#entry .cx')!==null||document.querySelector('#entry').classList.contains('cx')");print("eingeklappt",zu)
    if zu:
        g.locator('[data-rubrik="rathaus"]').scroll_into_view_if_needed();g.locator('[data-rubrik="rathaus"]').tap();g.wait_for_timeout(1300);assert not g.evaluate("document.querySelector('#entry .cx')!==null||document.querySelector('#entry').classList.contains('cx')"),"Bereich bleibt zu";nah(g,"#entry","eingeklappt")
    # 5) Bank und Brunnen: Fenster wie der Knopf, Kino: Kinoliste, Festung: Clash-Zentrale
    for id in ("bank","brunnen"):
        g.locator("#bc-%s"%id).scroll_into_view_if_needed();g.locator("#bc-%s .t b"%id).tap();g.wait_for_timeout(600);assert not g.locator("#dlg.on").count();g.locator("#bc-%s .t b"%id).tap();g.wait_for_timeout(900);assert g.locator("#dlg.on").count()==1,id;g.locator("#dlg [data-zu]").first.tap();g.wait_for_timeout(500)
    g.locator("#bc-kino").scroll_into_view_if_needed();g.locator("#bc-kino .t b").tap();g.wait_for_timeout(500);g.locator("#bc-kino .t b").tap();g.wait_for_timeout(1500);nah(g,"#libKino","Kino")
    if g.locator("#bc-festung").count():
        g.locator("#bc-festung").scroll_into_view_if_needed();g.locator("#bc-festung .t b").tap();g.wait_for_timeout(500);g.locator("#bc-festung .t b").tap();g.wait_for_timeout(1500);nah(g,"#cocsec","Festung")
    assert not errs,errs

    # ---------- Laptop ----------
    g=seite("2026-12-23T12:00:00");g.wait_for_timeout(1200);g.add_style_tag(content=weg)
    # 6) Zweiter Klick aufs selbe Gebäude springt, zwei schnelle Klicks bleiben Vergrößern
    x,y=haus(g,"dojo",False);assert gew(g)=="dojo";haus(g,"dojo",False);nah(g,"#dayplan","zweiter Klick aufs Dojo")
    g.locator("#village").scroll_into_view_if_needed();g.wait_for_timeout(400);bx=g.locator('#village .b[data-id="oper"] .bd').bounding_box();g.mouse.dblclick(bx["x"]+bx["width"]/2,bx["y"]+bx["height"]*.6);g.wait_for_timeout(1200)
    assert gew(g)=="oper" and not ziel(g) and g.locator("#village.zoomed").count()==1,"Doppelklick vergrößert und springt nicht"
    # 7) Tastatur: Enter auf dem gewählten Gebäude
    g.evaluate("document.querySelector('#village .b[data-id=\"oper\"]').focus()");g.wait_for_timeout(700);g.keyboard.press("Enter");g.wait_for_timeout(1300);assert ziel(g)=="Vortrag geübt + aufgenommen",ziel(g)
    # 8) Saison 2027: Akademie führt zum Studium
    g=seite("2027-01-05T12:00:00");g.wait_for_timeout(1200);g.add_style_tag(content=weg);assert g.locator('[data-rubrik="akad"]').inner_text()=="➜ Studium";g.locator('[data-rubrik="akad"]').scroll_into_view_if_needed();g.locator('[data-rubrik="akad"]').click();g.wait_for_timeout(1300);nah(g,"#studsec","Akademie")
    assert not errs,errs;print("OK rubrik");b.close()
'''+"''')\n"
exec(src)
