# v121 (Ramsis 29.12.2026): Die Sammlung bleibt, Aussehen frei wählbar. Jedes Zeitalter, das ein Gebäude einmal erreicht hat, bleibt für dieses Gebäude wählbar (Dorf gestalten),
# die Samurai-Welt kommt mit der Samurai-Rüstung, für Gebäude und als Umland. Ab 2028 beginnen nur die Stufen neu. python v121.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    SAM="Rüstung: Samurai";ZEITEN=["wild","koenig","maschine","neon","schatten","blut","geist","lava","eis"];zeit=lambda l:min(8,(max(1,l)-1)//3)
    stufen=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(e=>[e.dataset.id,+((e.querySelector('.s').textContent.match(/Stufe (\\d+)/)||[0,0])[1])]).filter(x=>x[1]))")
    haus=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#village .g3[data-id]')].map(e=>[e.dataset.id,[...e.querySelectorAll('.bd image:not(.hof)')].map(i=>i.getAttribute('href').replace('img/','').split('.')[0]).join(' ')]))")
    wahl=lambda g,h:g.evaluate("h=>[...document.querySelectorAll('select[data-look=\"'+h+'\"] option')].map(o=>o.value)",h)
    def waehle(g,h,v):  # v140: Das ganze Dorf umzustellen speichert zweimal kurz nacheinander. Erst weiter, wenn „Gespeichert“ dasteht, sonst liest der Test unter Last den halben Stand
        g.select_option('select[data-look="%s"]'%h,v);g.wait_for_timeout(900);g.wait_for_function("document.querySelector('#sync').textContent.includes('Gespeichert')",timeout=20000);g.wait_for_timeout(200)
    geladen=lambda g:g.evaluate("Promise.all([...document.querySelectorAll('#village image')].map(i=>fetch(i.getAttribute('href')).then(r=>r.status)))")
    def start(x):
        x["inv"]={"essenz":40,"seelen":7,"titles":["Der Sammler"],"skins":["Umhang: Purpurnacht"],"deko":["Deko: Laterne"],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[{"id":"p_ei","d":"2027-01-03","p":4,"cur":"seelen"}]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"Umhang: Purpurnacht","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{}};x["coc"]={"accts":[]}
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining"][i%6],"n":1} for i in range(1400)]
    setz(start)

    # 1) Juli 2027: Alles ist sichtbar ausgebaut. Ohne Wahl zeigt jedes Gebäude das Zeitalter seiner Stufe
    g=seite("2027-07-05T10:00:00");g.wait_for_timeout(1500);weg(g);L=stufen(g);print("Stufen:",L);ok(L["rathaus"]>=7 and L["dojo"]>=4 and L["dojo"]<L["rathaus"] and L["bib"]<=3,L)
    setz(lambda x:x["ui"].update(geb={"k":2027,"u":zeit(L["rathaus"]),"s":dict(L)}));g.context.close();g=seite("2027-07-05T10:05:00");g.wait_for_timeout(1500);weg(g);H=haus(g);print("Dorf:",H)
    ok(all(H[h].startswith(ZEITEN[zeit(L[h])]+"/"+h+"_") for h in L if h in H),H);ok("a" not in data()["dorf"] or data()["dorf"]["a"]=={},data()["dorf"])

    # 2) Dorf gestalten: je Gebäude stehen genau die erreichten Zeitalter zur Wahl, die Samurai-Welt noch nicht
    tu(g,"#bcards [data-alltag='dorf:']");T=g.inner_text("#dlgB");ok("Aussehen der Gebäude" in T and "bleibt wählbar" in T,T[-600:])
    ok(wahl(g,"rathaus")==[""]+ZEITEN[:zeit(L["rathaus"])+1],wahl(g,"rathaus"));ok(wahl(g,"dojo")==[""]+ZEITEN[:zeit(L["dojo"])+1],wahl(g,"dojo"));ok(wahl(g,"bib")==[],"ein Gebäude mit nur einem Aussehen hat keine Auswahl",wahl(g,"bib"));ok("samurai" not in wahl(g,"*"),wahl(g,"*"))
    waehle(g,"rathaus","wild");d=data();ok(d["dorf"]["a"]=={"rathaus":"wild"},d["dorf"]);ok(g.locator("#dlg.on").count()==1 and g.evaluate("document.querySelector('select[data-look=rathaus]').value")=="wild","Fenster bleibt offen")
    ok("1 von" in g.inner_text("#dlgB"),"Zähler");g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(600);H=haus(g);ok(H["rathaus"]=="wild/rathaus_4" and H["dojo"].startswith(ZEITEN[zeit(L["dojo"])]+"/") and H["bib"].startswith("wild/"),H)
    ok(ZEITEN[zeit(L["rathaus"])].capitalize()[:4] not in g.evaluate("document.querySelector('#village .g3[data-id=rathaus]').getAttribute('aria-label')") or zeit(L["rathaus"])==0)
    ok("Wildnis" in g.evaluate("document.querySelector('#village .g3[data-id=rathaus]').getAttribute('aria-label')"));ok("Stufe %d"%L["rathaus"] in g.inner_text("#bc-rathaus"),"die Stufe bleibt")

    # 3) Ganzes Dorf: Königreich. Wer das Königreich erreicht hat, zeigt es mit dem größten Ausbau, die anderen bleiben, wie sie sind
    tu(g,"#bcards [data-alltag='dorf:']");waehle(g,"*","koenig");d=data();da=[h for h in L if zeit(L[h])>=1];print("Königreich:",d["dorf"]["a"])
    ok(all(d["dorf"]["a"].get(h)=="koenig" for h in da) and d["dorf"]["a"]["rathaus"]=="koenig" and d["dorf"]["a"]["dojo"]=="koenig" and "bib" not in d["dorf"]["a"],d["dorf"]["a"])
    g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(600);H=haus(g);ok(H["rathaus"]=="koenig/rathaus_5" and H["dojo"]=="koenig/dojo_5" and H["bib"].startswith("wild/bib_"),H)
    ok(all(s==200 for s in geladen(g)),"alle Bilder da")

    # 4) Samurai-Welt: erst mit der Rüstung im Inventar. Dann für jedes Gebäude und als Umland
    setz(lambda x:x["inv"]["skins"].append(SAM));g.context.close();g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g)
    tu(g,"#bcards [data-alltag='dorf:']");ok(wahl(g,"rathaus")[-1]=="samurai" and "samurai" in wahl(g,"*") and wahl(g,"bib")[-1]=="samurai",wahl(g,"rathaus"));ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"Handy: nichts ragt heraus")
    g.locator('select[data-look="*"]').scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path=O+"v121_wahl_handy.png")
    waehle(g,"*","samurai");d=data();print("Samurai:",d["dorf"]["a"],d["ui"]["geb"].get("uw"));ok(all(v=="samurai" for v in d["dorf"]["a"].values()) and len(d["dorf"]["a"])>=len(L),d["dorf"]["a"]);ok(d["ui"]["geb"]["uw"]=="samurai",d["ui"]["geb"])
    g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(900);H=haus(g);ok(all(v.startswith("samurai/"+k+"_") or v=="samurai/bauplatz_1" for k,v in H.items() if v),H)
    nr=lambda l:[1,3,5][min(2,(l-1)//9)];ok(H["rathaus"]=="samurai/rathaus_%d"%nr(L["rathaus"]) and H["bib"]=="samurai/bib_%d"%nr(L["bib"]),(H["rathaus"],H["bib"],L))
    ok("Umland: Samurai" in g.inner_text("#baseInfo") and g.inner_text("#umlW button.an")=="Samurai" and "Fest gewählt" in g.inner_text("#umlW"),g.inner_text("#baseInfo"),g.inner_text("#umlW"))
    ok(g.evaluate("[...document.querySelectorAll('#village > g > image')].map(i=>i.getAttribute('href')).join(' ')").count("img/samurai/")==2,"Gelände und Vordergrund");ok(all(s==200 for s in geladen(g)),"alle Bilder da")
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"));mitte(g,"#village");g.screenshot(path=O+"v121_samurai_handy.png")
    g.context.close();g=seite("2027-07-05T10:12:00");g.wait_for_timeout(2500);weg(g);ok(haus(g)["rathaus"].startswith("samurai/") and "Umland: Samurai" in g.inner_text("#baseInfo"),"bleibt nach dem Neuladen");mitte(g,"#village");g.screenshot(path=O+"v121_samurai.png")
    # Umland zurück auf das neueste, die Gebäude bleiben
    tu(g,'#umlW [data-uml="%d"]'%zeit(L["rathaus"]));d=data();ok(d["ui"]["geb"]["uw"]==-1 and "Umland: Samurai" not in g.inner_text("#baseInfo") and haus(g)["rathaus"].startswith("samurai/"),d["ui"]["geb"])
    tu(g,'#umlW [data-uml="9"]');ok(data()["ui"]["geb"]["uw"]=="samurai" and "Umland: Samurai" in g.inner_text("#baseInfo"))
    # Ausbau läuft auch mit einer Welt als Umland: die Bühne lädt ihre Bilder
    ok(g.evaluate("Promise.all(['buehne','leute_0','leute_3','bauplatz_1','hd/rathaus_5'].map(n=>fetch('img/samurai/'+n+'.webp').then(r=>r.status)))")==[200]*5)
    setz(lambda x:x["ui"]["geb"]["s"].update(dojo=L["dojo"]-1));g.context.close();g=seite("2027-07-05T10:13:00");g.wait_for_timeout(2500);weg(g);ok("dojo:%d:%d"%(L["dojo"]-1,L["dojo"]) in pf(g),pf(g))
    g.evaluate("document.querySelector('#village [data-bau^=\"dojo:\"]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_selector("#bau:not([hidden])",timeout=20000);g.wait_for_timeout(2500);g.screenshot(path=O+"v121_bau.png")
    g.wait_for_selector("#bau:not(.lauf)",timeout=60000);g.evaluate("document.querySelector('#bauX').click()");g.wait_for_timeout(600);d=data();ok(d["ui"]["geb"]["s"]["dojo"]==L["dojo"] and d["ui"]["geb"]["uw"]=="samurai" and haus(g)["dojo"].startswith("samurai/") and not errs,d["ui"]["geb"],errs)

    # 5) Ohne die Rüstung im Inventar gilt wieder die Stufe, die Wahl bleibt gespeichert
    setz(lambda x:x["inv"]["skins"].remove(SAM));g.context.close();g=seite("2027-07-05T10:15:00");g.wait_for_timeout(1500);weg(g);H=haus(g)
    ok(H["rathaus"].startswith(ZEITEN[zeit(L["rathaus"])]+"/") and "Umland: Samurai" not in g.inner_text("#baseInfo") and data()["dorf"]["a"]["rathaus"]=="samurai",H["rathaus"],g.inner_text("#baseInfo"))
    setz(lambda x:x["inv"]["skins"].append(SAM));g.context.close();g=seite("2027-07-05T10:16:00");g.wait_for_timeout(1500);weg(g);ok(haus(g)["rathaus"].startswith("samurai/"))
    # alles wie die Stufe
    tu(g,"#bcards [data-alltag='dorf:']");waehle(g,"*","-");d=data();ok(all(v=="" for v in d["dorf"]["a"].values()) and d["ui"]["geb"]["uw"]==-1,d["dorf"]["a"],d["ui"]["geb"])
    g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(600);H=haus(g);ok(H["rathaus"].startswith(ZEITEN[zeit(L["rathaus"])]+"/"),H)
    tu(g,"#bcards [data-alltag='dorf:']");waehle(g,"bib","samurai");g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.context.close()

    # 6) Januar 2028: Die Sammlung bleibt, die Stufen beginnen neu. Alles aus 2027 bleibt wählbar, auch als Umland
    g=seite("2028-01-05T10:00:00");g.wait_for_timeout(1500);weg(g);d=data();N=stufen(g);print("2028:",N,list(d["ui"]["truhe"]),d["inv"]["pets"],d["inv"]["skins"])
    ok("2027" not in d["ui"]["truhe"] and d["inv"]["pets"]==["p_ei"] and SAM in d["inv"]["skins"] and "Umhang: Purpurnacht" in d["inv"]["skins"] and d["inv"]["seelen"]==7 and d["inv"]["essenz"]>=40 and d["equip"]["umhang"]=="Umhang: Purpurnacht" and d["equip"]["pet"]=="p_ei",(d["inv"],d["equip"]))
    ok(N["rathaus"]==1 and N["bib"]==1,N);H=haus(g);ok(H["rathaus"]=="wild/rathaus_1" and H["bib"]=="samurai/bib_%d"%nr(L["bib"]),H)
    C=d["ui"]["chronik"]["2027"]["g"];print("Chronik 2027:",C["rathaus"],C["bib"]);tu(g,"#bcards [data-alltag='dorf:']")
    ok(wahl(g,"rathaus")==[""]+ZEITEN[:zeit(C["rathaus"][0])+1]+["samurai"],wahl(g,"rathaus"),C["rathaus"]);waehle(g,"rathaus",ZEITEN[zeit(C["rathaus"][0])])
    g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(600);H=haus(g);st=[1,3,5] if zeit(C["rathaus"][0])>1 else None
    ok(H["rathaus"].startswith(ZEITEN[zeit(C["rathaus"][0])]+"/rathaus_"),H["rathaus"]);ok("Stufe 1" in g.inner_text("#bc-rathaus"),"die Stufe zählt neu")
    ok(g.locator("#umlW button").count()>=3 and "Samurai" in g.inner_text("#umlW") and not g.evaluate("document.querySelector('#umlW').hidden"),g.inner_text("#umlW"))
    tu(g,'#umlW [data-uml="1"]');ok(data()["ui"]["geb"]["uw"]==1 and "Umland: Königreich" in g.inner_text("#baseInfo"),data()["ui"]["geb"],g.inner_text("#baseInfo"))
    ok(all(s==200 for s in geladen(g)),"alle Bilder da");mitte(g,"#village");g.screenshot(path=O+"v121_2028.png")
    # Rüstkammer: die Rüstungen aus 2027 bleiben wählbar
    R=g.evaluate("[...document.querySelectorAll('.rkammer [data-ruest]')].map(b=>[b.dataset.ruest,b.disabled])");frei=[r[0] for r in R if not r[1] and r[0]!=""];print("Rüstkammer 2028:",R)
    ok(str(zeit(C["rathaus"][0])) in frei and "9" in frei and str(min(8,zeit(C["rathaus"][0])+1)) not in frei or zeit(C["rathaus"][0])==8,R)

    print("errs",errs);ok(not errs,errs);print("V121 OK");b.close()
'''+"''')\n"
exec(src)
