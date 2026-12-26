# v107: Serien und Filme sind Gewinne, keine Bosse. python gewinn.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));weg=lambda g:g.add_style_tag(content="#cele,#awake,#heute,#dlg{display:none!important}");setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    # 1) Ohne Profil: die eingebaute Liste zeigt weder Multiversum-Wächter noch Mentalist, ein Hinweis erklärt es
    def d1(x):x["ibosses"]=[];x["profile"]=[];x["sync"]=dict(x.get("sync") or {},plan=None)
    setz(d1);g=seite("2027-02-01T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);T=g.inner_text("#ibBody");ok("Multiversum" not in T and "Der Mentalist" not in T,T[:300]);ok("Gewinn aus der Lootbox" in T and "Marvel" in T,T[:400]);n=g.locator("#ibBody .ibc").count();ok(n==6,"sechs Bosse bleiben: %d"%n)
    ok(any(l["name"].startswith("Marvel-Abend") for l in data()["loot"]) and any(l["name"].startswith("Mentalist-Abend") for l in data()["loot"]),"Gewinne fehlen in der Lootbox");g.evaluate("document.querySelector('#ibBody').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=O+"g_boss.png");g.context.close()
    # 2) Mit Profil aus dem Sheet (erfundene Zeilen) und einer Empfehlung für einen Serien-Boss: beides wird ausgeblendet, die anderen bleiben wählbar
    def d2(x):
        x["profile"]=[{"bereich":"Freizeit","thema":"Marvel","prio":"2","status":"aktiv","boss":"Der Multiversum-Wächter","ic":"🛡️","act":"Marvel-Film oder -Folge geschaut","xp":"10","type":"Marvel","skill":"Geist","note":""},{"bereich":"Freizeit","thema":"Mentalist","prio":"3","status":"aktiv","boss":"Der Mentalist","ic":"🎩","act":"Mentalist-Folge geschaut","xp":"10","type":"Mentalist","skill":"Geist","note":""},{"bereich":"Freizeit","thema":"Parfum","prio":"2","status":"aktiv","boss":"Der Parfumeur","ic":"🧪","act":"Parfum-Session (riechen, lernen, vergleichen)","xp":"15","type":"Parfum","skill":"Geist","note":""},{"bereich":"Auftreten","thema":"Energizer","prio":"1","status":"aktiv","boss":"Der Netzwerker","ic":"🤝","act":"Energizer-Moment (bewusst Energie gegeben)","xp":"20","type":"Energizer","skill":"Auftreten","note":""}]
        x["sync"]=dict(x.get("sync") or {},plan={"month":"2027-02","boss":{"name":"Der Mentalist","ic":"🎩","type":"Mentalist","act":"Mentalist-Folge geschaut","skill":"Geist","xp":10,"hp":4,"kind":"log"},"why":["Test"]})
    setz(d2);g=seite("2027-02-01T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);T=g.inner_text("#ibBody");ok("EMPFEHLUNG" not in T and "Der Mentalist" not in T and "Multiversum" not in T,T[:300]);ok(g.locator("#ibBody .ibc").count()==2,"zwei Bosse aus dem Profil");ok("Marvel und Mentalist" in T,T[:400])
    g.evaluate("document.querySelector('#ibBody [data-ib][data-go]').click()");g.wait_for_timeout(900);B=[x for x in data()["ibosses"] if x["month"]=="2027-02"];ok(len(B)==1 and B[0]["type"] in("Parfum","Energizer"),B)
    # 3) Ein schon laufender Serien-Boss wird zu Ende gekämpft
    def d3(x):x["ibosses"]=[{"month":"2027-02","name":"Der Mentalist","ic":"🎩","type":"Mentalist","act":"Mentalist-Folge geschaut","skill":"Geist","xp":10,"hp":4,"kind":"log"}]
    g.context.close();setz(d3);g=seite("2027-02-03T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);ok("Der Mentalist" in g.inner_text("#ibBody"),"laufender Boss bleibt")
    print("errs",errs);assert not errs;b.close();print("GEWINN OK")
'''+"''')\n"
exec(src)
