# v119 (Ramsis 29.12.2026): Punkte 8, 9 und 11 der Ideenliste. Kundschafter und Leibwache haben eigene Bilder, das Umland ist frei wählbar, die Figur jubelt nach der vollen Tagesquest und verneigt sich nach einem Bosssieg. python v119.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    def feierzu(g):# alle Feier-Fenster schließen, danach ist die Geste gesetzt
        for _ in range(12):
            if not g.evaluate("document.querySelector('#cele').classList.contains('on')"): break
            g.evaluate("document.querySelector('#cele').click()");g.wait_for_timeout(120)
    boss=lambda m,hp:{"id":"b"+m,"month":m,"name":"Der Eisenkoloss","ic":"🗿","type":"Lernblock","act":"Lernblock (30 Min)","hp":hp,"xp":25,"kind":"log","area":"koerper"}
    hieb=lambda x,n:x["log"].extend({"id":"h%d_%d"%(len(x["log"]),i),"d":"2027-02-0%d"%(i+2),"a":"Lernblock (30 Min)","n":1} for i in range(n))

    # 1) Kundschafter: ein eigenes Bild, die Leiste zeigt drei kleine Bilder
    def feb(x):x["ibosses"]=[boss("2027-02",10)];x["log"]=[e for e in x["log"] if e["d"]<"2027-02"];hieb(x,1)
    setz(feb);g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);mitte(g,"#iboss")
    ok(g.locator(".ibarena.vor .ibbote").count()==1 and g.locator(".ibarena .ibimg").count()==1,"ein Kundschafter")
    ok(g.evaluate("(()=>{const i=document.querySelector('.ibarena .ibbote');return i.getAttribute('src').startsWith('img/boss/koloss_v.webp')&&i.complete&&i.naturalWidth>0})()"),"Bild geladen")
    ok("Der Kundschafter" in g.inner_text("#ibBody"));ok(g.locator(".ibst.ibsf .ibsb").count()==3,"drei kleine Bilder")
    ok(g.evaluate("[...document.querySelectorAll('.ibst .ibsb')].map(i=>i.getAttribute('src').split('/').pop().split('?')[0]).join()")=="koloss_vk.webp,koloss_vk.webp,koloss_k.webp")
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"nichts ragt über");g.screenshot(path=O+"v119_kundschafter.png")
    alle=g.evaluate("Promise.all(['koloss','wyrm','maske','stunde','schlund','gaukler','flakon','kern','waechter'].flatMap(k=>['_v','_vk'].map(e=>fetch('img/boss/'+k+e+'.webp').then(r=>r.status))))")
    ok(alle==[200]*18,alle);g.context.close()

    # 2) Leibwache: zwei Bilder, das zweite gespiegelt
    setz(lambda x:hieb(x,2));g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);mitte(g,"#iboss")
    ok("Die Leibwache" in g.inner_text("#ibBody"),g.inner_text("#ibBody")[:200]);ok(g.locator(".ibarena.vor.v2 .ibbote").count()==2 and g.locator(".ibarena .ibbote.ibduo").count()==1,"Leibwache zu zweit")
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"));g.screenshot(path=O+"v119_leibwache.png");g.context.close()

    # 3) Boss: wieder das Boss-Bild, kein Vorbote mehr
    setz(lambda x:hieb(x,3));g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g)
    ok(g.locator(".ibarena.vor").count()==0 and g.locator(".ibarena .ibbote").count()==0 and g.locator(".ibarena .ibimg").count()==1,"Boss selbst");g.context.close()

    # 4) Umland wählen: zur Wahl steht, was das Umland schon erreicht hat. Das neueste folgt weiter dem Dorf
    def land(x):x["ui"]["geb"]={"k":2027,"u":2,"s":dict((x["ui"].get("geb") or {}).get("s") or {})}
    setz(land);g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);mitte(g,"#umlW")
    ok(g.locator("#umlW button").count()==3,g.inner_text("#umlW"));ok(g.inner_text("#umlW button.an")=="Maschinenzeit" and "Umland: Maschinenzeit" in g.inner_text("#baseInfo"),g.inner_text("#baseInfo"))
    tu(g,'#umlW [data-uml="0"]');ok(data()["ui"]["geb"]["uw"]==0 and data()["ui"]["geb"]["u"]==2,data()["ui"]["geb"])
    ok(g.inner_text("#umlW button.an")=="Wildnis" and "Umland: Wildnis" in g.inner_text("#baseInfo") and "Fest gewählt" in g.inner_text("#umlW"),g.inner_text("#umlW"))
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"));mitte(g,"#umlW");g.screenshot(path=O+"v119_umland.png")
    g.context.close();g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok(g.inner_text("#umlW button.an")=="Wildnis","Wahl bleibt nach dem Neuladen")
    tu(g,'#umlW [data-uml="2"]');ok(data()["ui"]["geb"]["uw"]==-1 and g.inner_text("#umlW button.an")=="Maschinenzeit" and "zieht weiter" in g.inner_text("#umlW"),data()["ui"]["geb"]);g.context.close()
    def eins(x):x["ui"]["geb"]={"k":2027,"u":0,"s":{}}
    setz(eins);g=seite("2027-02-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok(g.evaluate("document.querySelector('#umlW').hidden"),"ohne Auswahl keine Leiste");g.context.close()

    # 5) Verbeugung nach dem Bosssieg, Jubel nach der vollen Tagesquest
    def kampf(x):x["ibosses"]=[boss("2027-01",5)];x["log"]=[e for e in x["log"] if e["d"]<"2027-01"]+[{"id":"j%d"%i,"d":"2027-01-%02d"%(i+5),"a":"Lernblock (30 Min)","n":1} for i in range(4)]+[{"id":"tp","d":"2027-01-20","a":"Tagesplanung gemacht","n":1}]
    setz(kampf);g=seite("2027-01-20T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g)
    if g.locator("#chrBox .held3d").count():
        mitte(g,"#chrBox");ok(g.locator("#chrBox .held3d.knie").count()==0);tu(g,"[data-ibhit]");feierzu(g)
        ok(g.locator("#chrBox .held3d.knie").count()==1,"Verbeugung nach dem Bosssieg");g.screenshot(path=O+"v119_knie.png");g.wait_for_timeout(3200);ok(g.locator("#chrBox .held3d.knie").count()==0,"Geste endet von selbst")
        for _ in range(7):
            if not g.locator("#daily li:not(.done)").count(): break
            g.evaluate("document.querySelector('#daily li:not(.done)').click()");g.wait_for_timeout(700);g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        ok("Quest abgeschlossen" in g.inner_text("#dqNote"),g.inner_text("#dqNote"));mitte(g,"#chrBox");feierzu(g)
        ok(g.locator("#chrBox .held3d.jubel").count()==1 and g.locator("#chrBox .held3d.knie").count()==0,"Jubel nach der vollen Tagesquest");g.screenshot(path=O+"v119_jubel.png")
    else: print("ohne 3D-Figur, Gesten nicht geprüft")
    g.context.close()

    print("errs",errs);ok(not errs,errs);print("V119 OK");b.close()
'''+"''')\n"
exec(src)
