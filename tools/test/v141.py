# v141 (Ramsis 01.01.2027): Jedes Gebäude führt auf jedem Weg in seinen Bereich: Tipp im Dorf, zweiter Tipp, Name in der Liste, Knopf der Karte. Handy und Laptop, neues und altes Layout, echte Tipps und Klicks.
# python v141.py [Fall] (nutzt zeitalter.py, erfundene Daten). Fälle: handneu lapneu handalt lapalt, ohne Angabe die beiden neuen, die alten prüft v141a.py
import sys
FALL=sys.argv[1:] or ["handneu","lapneu"]
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"))
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    wo=lambda g:g.evaluate("document.documentElement.dataset.rmseite||''")
    da=lambda g,s:g.evaluate("s=>[...document.querySelectorAll(s)].some(e=>e.getClientRects().length>0)",s)
    sicht=lambda g,s:g.evaluate("s=>[...document.querySelectorAll(s)].some(e=>{const r=e.getBoundingClientRect();return r.height>0&&r.top<innerHeight-60&&r.bottom>60})",s)
    def still(g,ms=1500): # warten, bis die Seite nicht mehr rollt
        y=-1
        for _ in range(ms//150):
            g.wait_for_timeout(150);z=g.evaluate("scrollY+':'+(document.documentElement.dataset.rmseite||'')")
            if z==y:return
            y=z
    # Ziel je Gebäude: [Seite im neuen Layout, sichtbarer Bereich, Anfang der hervorgehobenen Aktion]. Fenster stehen in beiden Layouts gleich
    Z={"rathaus":("ein-akt","#entry",""),"bib":("samm-bib","#lib",""),"akad":("ziele-stud","#studsec",""),"wunder":("samm-kammer","#regal",""),"dojo":("heute-plan","#dayplan",""),"schatz":("geld-gold","#inv>.panel",""),
       "radio":("ein-akt","#entry","Podcast"),"oper":("ein-akt","#entry","Vortrag"),"halle":("ein-akt","#entry","Krafttraining"),"farm":("ein-akt","#entry","Ernährung"),"arena":("arena-liga","#ruhm.on #ruB",""),
       "brunnen":("koerper-daten","#brunsec,#dlg.on",""),"bank":("geld-gold","#banksec,#dlg.on",""),"kino":("samm-bib","#libKino",""),"festung":("clash-clash","#cocsec","")}
    def pruef(g,id,wie,neu):
        s,el,akt=Z[id];still(g)
        if s and neu:ok(wo(g) in s.split(),id,wie,"falsche Seite",wo(g))
        if not (neu and id=="arena"):ok(sicht(g,el),id,wie,"Bereich nicht im Bild",el,wo(g))
        if id in("bank","brunnen"):ok(da(g,"#dlg.on")!=neu,id,wie,"neu: Seite, alt: Fenster");(ok(g.evaluate("s=>{const r=document.querySelector(s).getBoundingClientRect();return r.top<innerHeight*.6&&r.bottom>120}","#banksec" if id=="bank" else "#brunsec"),id,wie,"Bereich nicht vorn im Bild") if neu else None)
        if akt:ok(g.evaluate("[...document.querySelectorAll('.abtn.ziel')].map(x=>x.dataset.a).join()").startswith(akt) and sicht(g,".abtn.ziel"),id,wie,"Aktion nicht hervorgehoben")
        if id=="wunder":ok(not sicht(g,"#entry"),id,wie,"landet bei Eintragen")
    def heim(g,neu):
        g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.keyboard.press("Escape");g.evaluate("for(const q of ['#ruhm.on #ruX','#regal.on:not(.hier) #regX'])document.querySelector(q)?.click();document.querySelectorAll('.abtn.ziel').forEach(x=>x.classList.remove('ziel'))")
        if neu:g.evaluate(M+".then(m=>m.geh('dorf'))")
        g.wait_for_timeout(150)
    offen=lambda g,neu:(neu and wo(g)!="dorf-dorf") or da(g,"#dlg.on") or da(g,"#ruhm.on") or da(g,"#regal") or g.locator(".abtn.ziel").count()>0
    def lauf(fall):
        hand,neu=fall.startswith("hand"),fall.endswith("neu");g=seite("2027-01-06T19:00:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));weg(g)
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(700)
        druck=lambda x,y:(g.touchscreen.tap if hand else g.mouse.click)(x,y)
        IDS=g.evaluate("[...document.querySelectorAll('#bcards .bc')].map(c=>c.dataset.id)");ok(sorted(IDS)==sorted(Z),"alle 15 Gebäude",IDS)
        def haus(id): # Mitte des Hauses, an der wirklich dieses Haus getroffen wird (Nachbarn und Blasen können einen Teil verdecken)
            g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(120)
            p=g.evaluate("""id=>{const q={kino:'.kinob',festung:'.cocb'}[id],W=q?[...document.querySelectorAll('#village '+q)]:[...document.querySelectorAll('#village .b[data-id='+id+']')];
              for(const w of W){const r=(w.querySelector('.bd')||w).getBoundingClientRect();for(const fy of [.6,.5,.7,.4,.8,.3])for(const fx of [.5,.35,.65,.25,.75]){const x=r.x+r.width*fx,y=r.y+r.height*fy,e=document.elementFromPoint(x,y);if(e&&w.contains(e)&&!e.closest('[data-bau]'))return [x,y]}}return null}""",id)
            ok(p,id,"im Dorf nicht zu treffen");druck(*p);g.wait_for_timeout(350)
        for id in IDS:
            # 1) Im Dorf antippen. Öffnet der erste Tipp noch nichts, steht die Karte im Bild, der zweite führt hin
            heim(g,neu);haus(id);still(g)
            if not offen(g,neu) and id not in("kino","festung"):
                ok(sicht(g,"#bc-"+id+".sel"),id,"Karte nicht im Bild");g.wait_for_timeout(400);haus(id)
            pruef(g,id,"Dorf",neu)
            # 2) Zurück und noch einmal: Das Haus ist jetzt schon gewählt
            heim(g,neu);haus(id)
            if not offen(g,neu) and id not in("kino","festung"):still(g);g.wait_for_timeout(400);haus(id)
            pruef(g,id,"Dorf, schon gewählt",neu)
            # 3) Der Name in der Liste
            heim(g,neu)
            if neu and hand:g.evaluate("(b=>b&&b.click())([...document.querySelectorAll('.rm-jz button')].find(b=>b.textContent.includes('Alle')&&b.getAttribute('aria-expanded')!=='true'))");g.wait_for_timeout(150)
            for k in range(2):
                if k and offen(g,neu):break
                n="#bc-"+id+" .t b";ok(da(g,n),id,"nicht in der Liste");g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",n);g.wait_for_timeout(120);r=g.locator(n).first.bounding_box();druck(r["x"]+r["width"]/2,r["y"]+r["height"]/2);still(g);g.wait_for_timeout(250)
            pruef(g,id,"Liste",neu)
            # 4) Der erste Knopf der Karte
            heim(g,neu)
            if neu and hand:g.evaluate("(b=>b&&b.click())([...document.querySelectorAll('.rm-jz button')].find(b=>b.textContent.includes('Alle')&&b.getAttribute('aria-expanded')!=='true'))");g.wait_for_timeout(150)
            n="#bc-"+id+" .zrb"
            if not da(g,n):g.evaluate("s=>document.querySelector(s).click()","#bc-"+id+" .t b");g.wait_for_timeout(250)
            if not offen(g,neu):g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",n);g.wait_for_timeout(120);r=g.locator(n).first.bounding_box();druck(r["x"]+r["width"]/2,r["y"]+r["height"]/2)
            pruef(g,id,"Knopf",neu);print("  ",fall,id,"ok",flush=True)
        if neu: # Zeile „Dabei seit“ im Rückblick: Tag des ersten Eintrags, heute zählt mit
            g.evaluate(M+".then(m=>m.geh('heute','rueck'))");g.wait_for_timeout(300);import datetime as DT;E_=[e["d"] for e in data()["log"] if e["d"]<="2027-01-06"];d0=min(E_);z=g.inner_text("#rmRb .rm-seit");print("  ",z)
            ok("Dabei seit "+".".join(reversed(d0.split("-"))) in z and "Tag %d "%((DT.date(2027,1,6)-DT.date.fromisoformat(d0)).days+1) in z and str(len(E_)) in z.replace("’","").replace("'",""),z,d0,len(E_));g.screenshot(path=O+"v141_rueck_"+fall+".png")
        # Das Hobby trägt man weiter über den zweiten Knopf der Wunderkammer ein
        heim(g,neu);g.evaluate("document.querySelector('#bc-wunder [data-rubrik=wunder]').click()");still(g);g.wait_for_timeout(300);ok(g.evaluate("document.querySelector('.abtn.ziel')?.dataset.a||''").startswith("Cardistry"),"Knopf Hobby eintragen")
        # Sammlungsdatei vom Dorf aus einlesen, so wie am Handy: Haus antippen, Knopf, Datei wählen
        if neu:
            heim(g,neu);haus("wunder");still(g);ok(wo(g)=="samm-kammer");n="#regB [data-rdatei]";ok(da(g,n),"Dateiknopf");g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",n);g.wait_for_timeout(200);r=g.locator(n).first.bounding_box()
            F1=O+"v141_"+fall+".json";open(F1,"w").write(json.dumps({"art":"sammlung","par":[{"id":"x%d"%i,"n":"Duft Nummer %d"%i,"b":"Haus "+"ABC"[i%3],"img":1+i*3} for i in range(9)],"spi":[{"id":"y%d"%i,"n":"Spiel %d"%i,"img":70+i*2} for i in range(5)]}))
            g.evaluate("window.__f=0;document.querySelector('#regF').addEventListener('click',()=>window.__f++)")
            for k in range(3): # Der Testbrowser schluckt das Auswahlfenster ab und zu, obwohl der Klick beim Dateifeld ankommt
                try:
                    with g.expect_file_chooser(timeout=3000) as f:druck(r["x"]+r["width"]/2,r["y"]+r["height"]/2)
                    break
                except Exception:ok(g.evaluate("window.__f")==k+1 and k<2,"Klick erreicht die Dateiauswahl nicht",k)
            f.value.set_files(F1);g.wait_for_timeout(900);ok(g.locator("#regB .regk img").count()==9 and len(data()["samm"]["par"])==9 and len(data()["samm"]["spi"])==5,"eingelesen und gespeichert");g.screenshot(path=O+"v141_kammer_"+fall+".png")
            setz=(data());setz["samm"]={};S["doc"].update(data=json.dumps(setz));S["ver"]+=1
        g.context.close()
    for f in FALL:lauf(f)
    print("errs",errs);ok(not errs,errs);b.close();print("V141 OK")
'''+"''')\n"
exec(src)
