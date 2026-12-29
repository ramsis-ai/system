# v105: Charakter in 3D, Inventar mit Fächern, Shop nach Zeitaltern, Seelensteine, Joker-Woche, Denkmäler, wiederkehrende Aufgaben, „Heute dran“. python inv.py
src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    G=lambda i,t,a,ar,cond,ms:{"id":i,"ic":a,"title":t,"area":ar,"why":"Test","acts":cond[0][0],"target":cond[0][1],"and":[{"acts":c,"target":n} for c,n in cond[1:]],"ms":[{"t":f"Etappe {k+1}","d":ms if k<(3 if ms else 0) else ""} for k in range(12)],"wk":{}}
    def ziele(ms=""):return {"2027":{"from":"2026-12-21","goals":[G("g1","Fit und gesund","💪","koerper",[(["Krafttraining","Ausdauertraining"],3),(["__food"],6),(["Schrittziel erreicht"],5)],ms),G("g2","Vermögen","📈","finanz",[(["Budget-Check"],1)],""),G("g3","Auftreten","🎤","auftritt",[(["Vortrag"],1)],"")]}}
    def setz(f):
        x=data();f(x);S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    def heuteZu(g):g.evaluate("document.querySelector('#heute').classList.remove('on')")
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
    # 1) Heute im Prolog: nur die zwei Tiere der Wildnis, alte Tiere weg, vorhandenes altes Tier bleibt
    def a(x):x["yg"]=ziele();x["inv"].update({"seelen":4,"essenz":180,"pets":["p_katze"],"skins":["Umhang: Purpurnacht","Waffe: Kristallklinge","Aura: Eisblau"],"rewards":[{"id":"r1","name":"Filmabend mit Snacks","d":"2026-12-20","used":False}]});x["loot"]=[{"id":"a","name":"+5 € Gold","rarity":"epic","kind":"gold","amount":5},{"id":"b","name":"Essenz ×30","rarity":"common","kind":"essenz","amount":30}];x["lootV"]=2;x["tasks"]+=[{"id":"w1","t":"Wäsche waschen","due":"2026-12-25","sched":"2026-12-25","rep":"1d","frog":False,"moved":0,"done":""},{"id":"w2","t":"Müll rausbringen","due":"2026-12-26","frog":True,"moved":0,"done":""},{"id":"w3","t":"Pflanzen gießen","due":"2026-12-26","sched":"2026-12-26","rep":"1d","frog":False,"moved":0,"done":""}]
    setz(a);g=seite("2026-12-26T10:00:00",**HAND);g.wait_for_timeout(1500);assert g.locator("#heute.on").count()==1;g.screenshot(path=O+"i_heute.png")
    # Wiederkehrende von gestern abhaken: die von heute bleibt stehen
    g.locator("#heute details summary").click();g.evaluate("document.querySelector('#heute [data-hd=w1]').click()");g.wait_for_timeout(1300);T=[t for t in data()["tasks"] if t["t"]=="Wäsche waschen"];assert [t["due"] for t in T if not t["done"]]==["2026-12-26"],T
    assert "Wäsche waschen" in g.inner_text("#heB");g.evaluate("document.querySelector('#heute [data-hd=w3]').click()");g.wait_for_timeout(1300);T=[t for t in data()["tasks"] if t["t"]=="Pflanzen gießen"];assert [t["due"] for t in T if not t["done"]]==["2026-12-27"],T
    heuteZu(g);assert [x["kind"] for x in data()["loot"]]==["essenz","echt","echt"] and data()["lootV"]==4 and data()["loot"][1]["name"].startswith("Marvel-Abend"),data()["loot"]  # Gold fliegt heraus (Stand 3), Serien und Filme kommen als Gewinne dazu (Stand 4)
    sh=g.evaluate("[...document.querySelectorAll('#shop .tk:not(.zu) b')].map(e=>e.textContent)");print("Shop",sh);assert sh==["Kriegsechse","Drachenkind","Wolfsjäger"];assert "Schattenkater" not in g.inner_text("#shop") and "Greif" not in g.inner_text("#shop")
    g.evaluate("document.querySelector('#hq').scrollIntoView()");g.wait_for_timeout(900);g.screenshot(path=O+"i_held_handy.png");assert breit(g)
    # kaufen: Begleiter geht (6), Reittier noch nicht (12)
    TV=lambda i:(g.evaluate("i=>document.querySelector('#shop [data-tier='+i+']').click()",i),g.wait_for_timeout(400))
    TV("m_echse");assert g.locator("#tierV [data-tv=kauf]").is_disabled();g.screenshot(path=O+"i_vorschau0.png");g.evaluate("document.querySelector('#tierV [data-tv=zu]').click()");TV("p_ei");g.screenshot(path=O+"i_vorschau.png");g.evaluate("document.querySelector('#tierV [data-tv=kauf]').click()");g.wait_for_timeout(1000);d=data();assert d["inv"]["seelen"]==1 and d["equip"]["pet"]=="p_ei" and "p_ei" in d["inv"]["pets"]
    setz(lambda x:x["inv"].update(seelen=20));g.wait_for_timeout(500);TV("m_echse");g.evaluate("document.querySelector('#tierV [data-tv=kauf]').click()");g.wait_for_timeout(1000);d=data();assert d["equip"]["mount"]=="m_echse" and g.locator("#chrBox .held3d.reitet,#chrBox .held3d.mittier").count()==1
    g.evaluate("document.querySelector('#chrBox').scrollIntoView({block:'start'})");g.wait_for_timeout(700);g.screenshot(path=O+"i_reiten.png")
    for k in ("pets","mounts","ruest","deko","gewinne"):
        g.evaluate(f"document.querySelector('#invTabs [data-fach={k}]').click();document.querySelector('#invTabs').scrollIntoView()");g.wait_for_timeout(500);g.screenshot(path=O+f"i_fach_{k}.png");assert breit(g),k
    g.evaluate("document.querySelector('#invTabs [data-fach=ruest]').click();[...document.querySelectorAll('#invGrid [data-skin]')].forEach(b=>0)");
    for n in ("Umhang: Purpurnacht","Waffe: Kristallklinge","Aura: Eisblau"):g.evaluate("n=>[...document.querySelectorAll('#invGrid [data-skin]')].find(b=>b.dataset.skin===n).click()",n);g.wait_for_timeout(600)
    d=data();assert d["equip"]["umhang"] and d["equip"]["waffe"] and d["equip"]["aura"];g.evaluate("document.querySelector('#chrBox').scrollIntoView({block:'start'})");g.wait_for_timeout(600);g.screenshot(path=O+"i_farben.png")
    g.evaluate("document.querySelector('#shop').scrollIntoView()");g.wait_for_timeout(700);g.screenshot(path=O+"i_shop.png");g.evaluate("document.querySelector('#village').scrollIntoView()");g.wait_for_timeout(600);g.screenshot(path=O+"i_dorf_handy.png");g.context.close()
    # 2) Laptop
    g=seite("2026-12-26T10:00:00");g.wait_for_timeout(1500);heuteZu(g);g.locator("#village").screenshot(path=O+"i_dorf.png");assert g.locator("#village .dkm image").count()==3;g.locator("#hq").screenshot(path=O+"i_hq.png")
    g.evaluate("document.querySelector('#village .dkm.g3').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_timeout(300);g.context.close()
    # 3) Februar 2027: Joker-Woche, Seelensteine, Etappen, Ausbau des Denkmals
    def f(x):
        x["yg"]=ziele("2027-01-31");x["body"]={"weights":[],"steps":[],"food":[{"d":"2027-01-%02d"%i,"kcal":2000} for i in range(4,31) if i%7!=3]}
        for w in range(4):
            for k in range(3 if w!=1 else 2):x["log"].append({"id":f"K{w}{k}","d":"2027-01-%02d"%(4+7*w+k),"a":"Krafttraining","n":1})
            for k in range(5 if w!=2 else 1):x["log"].append({"id":f"S{w}{k}","d":"2027-01-%02d"%(4+7*w+k),"a":"Schrittziel erreicht","n":1})
        x["log"].append({"id":"V1","d":"2027-01-12","a":"Vortrag geübt + aufgenommen","n":1});x["inv"]["seelen"]=0
    setz(f);g=seite("2027-02-02T11:00:00");g.wait_for_timeout(2500);heuteZu(g);d=data();z=g.evaluate("[...document.querySelectorAll('#ygBody .ygc')].map(e=>[...e.querySelectorAll('.yggrid .ygw')].slice(0,5).map(q=>q.className.replace('ygw','').trim()))");print("Wochen",z)
    assert "jk" in z[0][1] and "miss" in z[0][2] and "on" in z[0][0];print("Seelen",d["inv"]["seelen"],d["ui"]["seelen"]);assert d["inv"]["seelen"]==3+9+1+3 and d["ui"]["seelen"]["2027:paar:0"]==3,d["inv"]["seelen"]
    g.evaluate("document.querySelectorAll('#cele.on').forEach(e=>e.click())");g.wait_for_timeout(600);b_=[x for x in pf(g).split() if x.startswith("denk")];print("Pfeile",b_);assert b_==["denk-g1:0:1"]
    g.locator("#ygsec").screenshot(path=O+"i_ziele.png")
    for n in range(3):
        g.evaluate("(()=>{const e=document.querySelector('#village .bub [data-bau^=denk],#village [data-bau^=denk]');e.dispatchEvent(new MouseEvent('click',{bubbles:true}))})()");g.wait_for_selector("#bau:not([hidden])",timeout=20000)
        for q in range(4):g.wait_for_timeout(700);g.screenshot(path=O+f"i_bau{n}{q}.jpg",type="jpeg",quality=80)
        g.wait_for_selector("#bau:not(.lauf)",timeout=60000);g.evaluate("document.querySelector('#bauX').click()");g.wait_for_timeout(500)
    assert data()["ui"]["denk"]=={"2027":{"g1":3}};g.locator("#village").screenshot(path=O+"i_dorf_feb.png")
    # Rathaus auf Stufe 4: Königreich im Shop, nächstes Zeitalter als Umriss; doppeltes Laden schreibt nichts doppelt gut
    eintrag("Lernblock (30 Min)","2027-01-20",60);g.wait_for_timeout(500);n0=data()["inv"]["seelen"];g.context.close();g=seite("2027-02-02T12:00:00");g.wait_for_timeout(1500);heuteZu(g);assert data()["inv"]["seelen"]==n0;print(g.inner_text("#shop")[:400]);g.locator("#shop").screenshot(path=O+"i_shop2.png");assert not g.evaluate("/undefined|NaN/.test(document.querySelector('#hq').textContent+document.querySelector('#ygsec').textContent)")
    g.evaluate("document.querySelector('[data-chronik]').click()");g.wait_for_timeout(900);g.screenshot(path=O+"i_chronik.png");g.context.close()
    print("errs",errs);assert not errs;b.close();print("INV OK")
'''+"\n''')\n"
exec(src)
