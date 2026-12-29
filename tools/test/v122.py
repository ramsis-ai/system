# v122 (Ramsis 29.12.2026): eine zweite Rüstung je Zeitalter aus dem Shop, für Seelensteine wie die Tiere. Karte in der Reihe des Zeitalters, große Vorschau mit Kauf,
# Rüstkammer und Inventar legen sie an, Umhang und Klinge lassen sich färben, die Sammlung bleibt über den Jahreswechsel. python v122.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    bild=lambda g:g.evaluate("document.querySelector('#chrBox .h3-k img').getAttribute('src')")
    karte=lambda g,i:g.evaluate("i=>{const e=document.querySelector('#shop [data-rshop=\"'+i+'\"]');return e?{t:e.innerText,zu:e.disabled,k:e.className,um:e.querySelector('img').className,src:e.querySelector('img').getAttribute('src')}:null}",i)
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    K=["wild","koenig","masch","neon","schatten","blut","geist","lava","eis"];N=["Wolfsjäger","Löwengarde","Luftkapitän","Neonläufer","Mondschatten","Blutritter","Seelenwächter","Vulkanschmied","Nordlichtwächter"];WOLF="Rüstung: Wolfsjäger"
    def start(x):
        x["inv"]={"essenz":50,"seelen":0,"titles":[],"skins":["Umhang: Purpurnacht"],"deko":[],"rewards":[],"pets":[],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","waffe":"","aura":"","mount":"","pet":""}
        x["log"]=[e for e in x["log"] if e["d"]<"2027-01"]+[{"id":"j%d"%i,"d":"2027-01-%02d"%(i+5),"a":"Lernblock (30 Min)","n":1} for i in range(4)]
    setz(start)

    # 1) Januar 2027, Wildnis: Im Shop steht die Rüstung neben den beiden Tieren, vom nächsten Zeitalter nur der Umriss. Alle Bilder sind da
    print("Schritt 1",flush=True)
    g=seite("2027-01-20T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok(g.locator("#chrBox .held3d").count()==1 and "img/held/wild.webp" in bild(g),bild(g))
    k=karte(g,"r_wild2");print("Karte:",k);ok(k and "Wolfsjäger" in k["t"] and "6 ◆" in k["t"] and "noch 6" in k["t"] and not k["zu"] and k["src"].startswith("img/held/wild2_s.webp"),k)
    k=karte(g,"r_koenig2");ok(k and k["zu"] and "???" in k["t"] and "Löwengarde" not in k["t"] and "ab Rathaus 4" in k["t"] and "umriss" in k["um"] and " zu" in k["k"],k);ok(karte(g,"r_masch2") is None,"nur das nächste Zeitalter")
    ok(g.evaluate("[...document.querySelectorAll('#shop .tkr')].map(e=>[e.classList.contains('tkr3'),e.children.length].join())")==["true,3","true,3"],"je Reihe drei Karten")
    alle=g.evaluate("Promise.all(%s.flatMap(k=>['','_u','_k','_t','_s'].map(e=>fetch('img/held/'+k+'2'+e+'.webp').then(r=>r.status))))"%json.dumps(K));ok(alle==[200]*45,alle)
    ok(g.locator('.rkammer [data-ruest="10"]').count()==0 and g.locator('.rkammer [data-ruest="9"][disabled]').count()==1,"Rüstkammer: nicht gekaufte fehlen")
    tu(g,'#invTabs [data-fach="ruest"]');T=g.inner_text("#invGrid");W=g.inner_text('#invGrid [data-zeig="r_wild2"]');ok("Wolfsjäger" in W and "im Shop, 6 ◆" in W and "Löwengarde" not in T and "ab Rathaus 4" in T and "ab Rathaus 25" in T,T[:600]);ok("eine zweite je Zeitalter gibt es im Shop" in g.inner_text("#invNote"))
    tu(g,'#invGrid [data-zeig="r_wild2"]');ok(g.locator('#shop [data-rshop="r_wild2"].ziel').count()==1,"das Inventar führt zur Karte im Shop");ok(breit(g),"nichts ragt über");mitte(g,'#shop [data-rshop="r_wild2"]');g.wait_for_timeout(1400);g.screenshot(path=O+"v122_shop_handy.png")

    # 2) Die Vorschau: Mit zu wenig Seelensteinen bleibt der Knopf gesperrt
    print("Schritt 2",flush=True)
    tu(g,'#shop [data-rshop="r_wild2"]');ok(g.locator("#tierV.on").count()==1 and g.inner_text("#tvN")=="Wolfsjäger" and "Rüstung · Wildnis" in g.inner_text("#tvB .tva"),g.inner_text("#tvB")[:200])
    ok(g.locator('#tvB [data-rv="kauf"][disabled]').count()==1 and "Es fehlen noch 6" in g.inner_text("#tvB") and g.get_attribute("#tvB .tvbild img","src").startswith("img/held/wild2.webp"),g.inner_text("#tvB"))
    g.wait_for_timeout(700);ok(g.evaluate("(i=>i.complete&&i.naturalWidth>0)(document.querySelector('#tvB .tvbild img'))"),"Bild geladen");tu(g,'#tvB [data-rv="zu"]');ok(g.locator("#tierV.on").count()==0 and data()["inv"]["seelen"]==0);g.context.close()

    # 3) Mit 7 Seelensteinen: kaufen, die Rüstung ist gleich angelegt
    print("Schritt 3",flush=True)
    setz(lambda x:x["inv"].update(seelen=7));g=seite("2027-01-20T10:05:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("6 ◆" in karte(g,"r_wild2")["t"] and "noch" not in karte(g,"r_wild2")["t"],karte(g,"r_wild2"))
    tu(g,'#shop [data-rshop="r_wild2"]');ok("Danach bleiben 1" in g.inner_text("#tvB") and g.locator('#tvB [data-rv="kauf"]:not([disabled])').count()==1,g.inner_text("#tvB"));g.screenshot(path=O+"v122_vorschau.png");tu(g,'#tvB [data-rv="kauf"]')
    d=data();ok(d["inv"]["skins"]==["Umhang: Purpurnacht",WOLF] and d["inv"]["seelen"]==1 and d["equip"]["ruest"]=="10" and d["buys"][-1]["id"]=="r_wild2" and d["buys"][-1]["p"]==6,(d["inv"],d["equip"],d["buys"]))
    ok(bild(g).startswith("img/held/wild2.webp") and g.inner_text("#chrInfo")=="Wolfsjäger",bild(g),g.inner_text("#chrInfo"));g.wait_for_timeout(600);ok(g.evaluate("(i=>i.complete&&i.naturalWidth>0)(document.querySelector('#chrBox .h3-k img'))"),"Bild geladen")
    ok(g.locator('.rkammer [data-ruest="10"].jetzt').count()==1 and "Wolfsjäger" in g.inner_text('.rkammer [data-ruest="10"]'),"Rüstkammer");ok("✓ hast du" in karte(g,"r_wild2")["t"] and " own" in karte(g,"r_wild2")["k"],karte(g,"r_wild2"))
    ok(g.evaluate("getComputedStyle(document.querySelector('#chrBox')).getPropertyValue('--zl').trim()")=="#ffb648","Licht der Wildnis")

    # 4) Umhang färben, anlegen und ablegen in Inventar, Rüstkammer und Vorschau
    print("Schritt 4",flush=True)
    tu(g,'#invTabs [data-fach="ruest"]');ok(g.locator('#invGrid [data-skin="'+WOLF+'"].eq').count()==1 and g.locator('#invGrid [data-zeig="r_wild2"]').count()==0,"im Inventar als angelegt")
    ok(g.locator("#chrBox .h3-f").count()==0);tu(g,'#invGrid [data-skin="Umhang: Purpurnacht"]');ok(g.locator("#chrBox .h3-f").count()==2 and g.evaluate("[...document.querySelectorAll('#chrBox .h3-f')].every(i=>(i.style.maskImage+i.style.webkitMaskImage).includes('wild2_u'))"),"Maske des Umhangs")
    mitte(g,'#chrBox');g.screenshot(path=O+"v122_held.png")
    tu(g,'#invGrid [data-skin="'+WOLF+'"]');ok(data()["equip"]["ruest"]=="" and "img/held/wild.webp" in bild(g),bild(g));tu(g,'#invGrid [data-skin="'+WOLF+'"]');ok(data()["equip"]["ruest"]=="10" and "wild2.webp" in bild(g),bild(g))
    tu(g,'.rkammer [data-ruest="0"]');ok(data()["equip"]["ruest"]=="0" and "img/held/wild.webp" in bild(g),bild(g));tu(g,'.rkammer [data-ruest="10"]');ok(data()["equip"]["ruest"]=="10" and "wild2.webp" in bild(g),bild(g))
    tu(g,'#shop [data-rshop="r_wild2"]');ok(g.inner_text('#tvB [data-rv="an"]')=="Ablegen" and g.locator('#tvB [data-rv="kauf"]').count()==0,g.inner_text("#tvB"));tu(g,'#tvB [data-rv="an"]');ok(data()["equip"]["ruest"]=="" and g.locator("#tierV.on").count()==0)
    tu(g,'#shop [data-rshop="r_wild2"]');ok(g.inner_text('#tvB [data-rv="an"]')=="Anlegen");tu(g,'#tvB [data-rv="an"]');ok(data()["equip"]["ruest"]=="10" and "wild2.webp" in bild(g),bild(g));ok(breit(g),"nichts ragt über");g.context.close()

    # 5) Mit Reittier: Im Sattel gibt es die Rüstung nicht, die Figur steht und nichts bricht. Ohne die Rüstung im Inventar trägt sie niemand
    print("Schritt 5",flush=True)
    def reit(x):x["inv"]["pets"]=["m_echse"];x["equip"]["mount"]="m_echse"
    setz(reit);g=seite("2027-01-20T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("wild2.webp" in bild(g) and g.locator("#chrBox .held3d.reitet").count()==0,bild(g));g.context.close()
    def ohne(x):x["inv"]["skins"]=["Umhang: Purpurnacht"];x["inv"]["pets"]=[];x["equip"]["mount"]=""
    setz(ohne);g=seite("2027-01-20T10:12:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("img/held/wild.webp" in bild(g) and g.inner_text("#chrInfo")!="Wolfsjäger" and g.locator('.rkammer [data-ruest="10"]').count()==0,bild(g));g.context.close()

    # 6) Juli 2027, alle Zeitalter erreicht: neun Rüstungen im Shop, Preis wie das Reittier (12, Wildnis 6)
    print("Schritt 6",flush=True)
    def viel(x):
        x["inv"]["skins"]=["Umhang: Purpurnacht",WOLF];x["inv"]["seelen"]=30;x["equip"]["ruest"]="10";x["coc"]={"accts":[]}
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining"][i%6],"n":1} for i in range(1400)]
    setz(viel);stufen=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(e=>[e.dataset.id,+((e.querySelector('.s').textContent.match(/Stufe (\\d+)/)||[0,0])[1])]).filter(x=>x[1]))")
    g=seite("2027-07-05T10:00:00");g.wait_for_timeout(1500);weg(g);L=stufen(g);ok(L["rathaus"]>=25,L);setz(lambda x:x["ui"].update(geb={"k":2027,"u":8,"s":dict(L)}));g.context.close()
    for nm,kw in (("handy",HAND),("laptop",{})):
        g=seite("2027-07-05T10:05:00",**kw);g.wait_for_timeout(2500);weg(g);C=[karte(g,"r_%s2"%k) for k in K];ok(all(c and not c["zu"] for c in C),C)
        ok([n for n,c in zip(N,C) if n in c["t"]]==N and "✓ hast du" in C[0]["t"] and all("12 ◆" in c["t"] for c in C[1:]),[c["t"] for c in C])
        ok(g.evaluate("[...document.querySelectorAll('#shop .tkr')].every(e=>e.classList.contains('tkr3')&&e.children.length===3)") and g.locator("#shop .tk.rkt").count()==9,"neun Reihen mit je drei Karten")
        ok(g.evaluate("[...document.querySelectorAll('#shop .tk.rkt img')].every(i=>!i.classList.contains('umriss'))"));ok(breit(g),nm+": nichts ragt über");ok("img/held/wild2.webp" in bild(g),bild(g))
        mitte(g,'#shop [data-rshop="r_eis2"]');g.wait_for_timeout(1500);ok(g.evaluate("[...document.querySelectorAll('#shop .tk.rkt img')].slice(-3).every(i=>i.complete&&i.naturalWidth>0)"),"Bilder geladen");g.screenshot(path=O+"v122_shop_alle_%s.png"%nm)
        tu(g,'#invTabs [data-fach="ruest"]');T=g.inner_text("#invGrid");ok(all(n in T for n in N) and "???" not in T and "im Shop, 12 ◆" in T,T[:500])
        if nm=="laptop":
            tu(g,'#shop [data-rshop="r_eis2"]');ok(g.inner_text("#tvN")=="Nordlichtwächter" and "Rüstung · Eiszeit" in g.inner_text("#tvB .tva") and "Danach bleiben 18" in g.inner_text("#tvB"),g.inner_text("#tvB"));tu(g,'#tvB [data-rv="kauf"]')
            d=data();ok(d["inv"]["seelen"]==18 and d["equip"]["ruest"]=="18" and "eis2.webp" in bild(g) and g.inner_text("#chrInfo")=="Nordlichtwächter",(d["inv"]["seelen"],d["equip"],bild(g)))
            ok(g.locator('.rkammer [data-ruest="18"].jetzt').count()==1 and g.locator('.rkammer [data-ruest="10"]:not([disabled])').count()==1 and g.locator('.rkammer [data-ruest="11"]').count()==0,"Rüstkammer");g.add_style_tag(content="#cele{display:none!important}");mitte(g,'#chrBox');g.wait_for_timeout(600);g.screenshot(path=O+"v122_held_laptop.png")
            ok(g.evaluate("getComputedStyle(document.querySelector('#chrBox')).getPropertyValue('--zl').trim()")==g.evaluate("getComputedStyle(document.querySelector('#shop [data-rshop=\"r_eis2\"]')).getPropertyValue('--zl').trim()"),"Licht der Eiszeit")
        g.context.close()

    # 7) Januar 2028: Die Sammlung bleibt, die gekaufte Rüstung auch. Der Shop zeigt weiter alle erreichten Zeitalter
    print("Schritt 7",flush=True)
    g=seite("2028-01-03T10:00:00");g.wait_for_timeout(2500);weg(g);d=data();ok(WOLF in d["inv"]["skins"] and "Rüstung: Nordlichtwächter" in d["inv"]["skins"] and d["equip"]["ruest"]=="18" and "eis2.webp" in bild(g),(d["inv"]["skins"],d["equip"],bild(g)))
    ok(g.locator("#shop .tk.rkt").count()==9 and g.locator("#shop .tk.rkt.own").count()==2 and g.locator('.rkammer [data-ruest="18"].jetzt').count()==1,"2028");g.context.close()

    print("errs",errs);ok(not errs,errs);print("V122 OK");b.close()
'''+"''')\n"
exec(src)
