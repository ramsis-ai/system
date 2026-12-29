# v120 (Ramsis 29.12.2026): Punkt 7 der Ideenliste. Die Samurai-Rüstung ist das vierte Teil des Samurai-Sets: Der Monatsboss gibt sie, die Rüstkammer und das Inventar legen sie an, Umhang und Klinge lassen sich färben. python v120.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    def feierzu(g):
        for _ in range(12):
            if not g.evaluate("document.querySelector('#cele').classList.contains('on')"): break
            g.evaluate("document.querySelector('#cele').click()");g.wait_for_timeout(120)
    SAM="Rüstung: Samurai";TEILE=["Umhang: Samurai-Haori","Waffe: Katana","Aura: Kirschblüten"];bild=lambda g:g.evaluate("document.querySelector('#chrBox .h3-k img').getAttribute('src')")
    def start(x):
        x["inv"]={"essenz":50,"seelen":0,"titles":[],"skins":list(TEILE),"deko":[],"rewards":[],"pets":["e_boss"],"extras":[]};x["evClaim"]={}
        x["equip"]={**x.get("equip",{}),"ruest":"9","umhang":"","waffe":"","aura":"","mount":"","pet":""}
        x["ibosses"]=[{"id":"bj","month":"2027-01","name":"Der Eisenkoloss","ic":"🗿","type":"Lernblock","act":"Lernblock (30 Min)","hp":5,"xp":25,"kind":"log","area":"koerper"}]
        x["log"]=[e for e in x["log"] if e["d"]<"2027-01"]+[{"id":"j%d"%i,"d":"2027-01-%02d"%(i+5),"a":"Lernblock (30 Min)","n":1} for i in range(4)]
    setz(start)

    # 1) Ohne die Rüstung im Inventar trägt sie niemand, auch wenn sie in der Ausrüstung steht. Die Rüstkammer zeigt sie gesperrt, das Inventar nennt den Weg
    g=seite("2027-01-20T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok(g.locator("#chrBox .held3d").count()==1,"3D-Figur")
    ok("samurai" not in bild(g) and g.inner_text("#chrInfo")!="Samurai-Rüstung",bild(g));ok(g.locator('.rkammer [data-ruest="9"][disabled]').count()==1 and "vom Boss" in g.inner_text('.rkammer [data-ruest="9"]'),"gesperrt")
    tu(g,'#invTabs [data-fach="ruest"]');T=g.inner_text("#invGrid");ok("Samurai-Set, Teil 4 von 4: vom Monatsboss" in T and "Teil 3 von 4" not in T,T[:400]);ok("viertes Teil des Sets" in g.inner_text("#invNote"))
    alle=g.evaluate("Promise.all(['','_u','_k','_t'].map(e=>fetch('img/held/samurai'+e+'.webp').then(r=>r.status)))");ok(alle==[200]*4,alle)

    # 2) Der vierte besiegte Monatsboss gibt die Rüstung
    ok("Rüstung: Samurai" in g.inner_text("#ibBody"),g.inner_text("#ibBody")[:300]);tu(g,"[data-ibhit]");feierzu(g);tu(g,"[data-ibhol]");feierzu(g);d=data();ok(d["inv"]["skins"]==TEILE+[SAM],d["inv"]["skins"]);ok(d["equip"].get("ruest","")=="",d["equip"])

    # 3) Anlegen in der Rüstkammer: Bild, Name und Licht wechseln
    ok(g.locator('.rkammer [data-ruest="9"]:not([disabled])').count()==1,"frei");tu(g,'.rkammer [data-ruest="9"]');ok(data()["equip"]["ruest"]=="9");ok(bild(g).startswith("img/held/samurai.webp") and g.inner_text("#chrInfo")=="Samurai-Rüstung",bild(g),g.inner_text("#chrInfo"))
    g.wait_for_timeout(600);ok(g.evaluate("(i=>i.complete&&i.naturalWidth>0)(document.querySelector('#chrBox .h3-k img'))"),"Bild geladen");ok(g.locator('.rkammer [data-ruest="9"].jetzt').count()==1)
    ok(g.evaluate("getComputedStyle(document.querySelector('#chrBox')).getPropertyValue('--zl').trim()")=="#e0b03a")

    # 4) Umhang und Klinge färben auch diese Rüstung, das Inventar legt sie an und ab
    ok(g.locator("#chrBox .h3-f").count()==0);tu(g,'#invGrid [data-skin="Umhang: Samurai-Haori"]');ok(g.locator("#chrBox .h3-f").count()==2);tu(g,'#invGrid [data-skin="Waffe: Katana"]');ok(g.locator("#chrBox .h3-f").count()==4)
    ok(g.evaluate("[...document.querySelectorAll('#chrBox .h3-f')].every(i=>i.style.maskImage.includes('samurai_')||i.style.webkitMaskImage.includes('samurai_'))"),"Masken der Samurai-Rüstung")
    ok(g.locator('#invGrid [data-skin="'+SAM+'"].eq').count()==1,"im Inventar als angelegt");g.evaluate("document.querySelector('#chrBox').scrollIntoView({block:'center'})");g.wait_for_timeout(500);g.screenshot(path=O+"v120_held.png")
    tu(g,'#invGrid [data-skin="'+SAM+'"]');ok(data()["equip"]["ruest"]=="" and "samurai" not in bild(g));tu(g,'#invGrid [data-skin="'+SAM+'"]');ok(data()["equip"]["ruest"]=="9" and "samurai" in bild(g))
    g.evaluate("document.querySelector('#invTabs').scrollIntoView({block:'start'})");g.wait_for_timeout(400);g.screenshot(path=O+"v120_inv.png");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"nichts ragt über")

    # 5) Mit Reittier: Es gibt noch kein Bild im Sattel, also steht die Figur und nichts bricht
    def reit(x):x["inv"]["pets"]=x["inv"]["pets"]+["m_echse"];x["equip"]["mount"]="m_echse"
    setz(reit);g.context.close();g=seite("2027-01-20T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("samurai.webp" in bild(g) and g.locator("#chrBox .held3d.reitet").count()==0,bild(g))

    # 6) Nach dem Ablegen im Inventar bleibt die Wahl leer und die Rüstung des Zeitalters kommt zurück
    def ohne(x):x["inv"]["skins"]=list(TEILE)
    setz(ohne);g.context.close();g=seite("2027-01-20T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("samurai" not in bild(g) and g.locator('.rkammer [data-ruest="9"][disabled]').count()==1,bild(g));g.context.close()

    print("errs",errs);ok(not errs,errs);print("V120 OK");b.close()
'''+"''')\n"
exec(src)
