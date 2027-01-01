# v143, zweiter Teil (Wunsch Ramsis 01.01.2027): Bücher in der Bibliothek. Warrior Cats steht in der Liste, Wissensbücher sind Vorschläge und kommen nur per Tipp auf die eigene Liste.
# python v143b.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip()
    x=data();x["tasks"]=[{"id":"alt","t":"Ohne Ende","due":"2027-01-05","sched":"2027-01-05","rep":"1d","done":""}];S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(tag,neu=True,hand=True):
        g=seite(tag+"T12:30:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('auf','auf'))"%V)
        g.wait_for_timeout(400);return g
    T=lambda n,offen=True:[t for t in data()["tasks"] if t["t"]==n and (not offen or not t["done"])]
    W=lambda g:g.wait_for_timeout(900)
    tippe=lambda g,id,k:(g.evaluate("([i,k])=>document.querySelector(`#taskList [data-t=\"${k}\"][data-id=\"${i}\"]`).click()",[id,k]),g.wait_for_timeout(300))
    zu=lambda g:g.evaluate("document.querySelector('#toast').classList.remove('on','act')")
    # Bibliothek, Bücher: Warrior Cats steht in der Liste und öffnet die Reihe, Wissensbücher kommen nur per Tipp auf die eigene Liste
    def bib(neu=True,hand=True):
        g=auf("2027-01-07",neu,hand)
        if neu:g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('samm','bib'))"%V);g.wait_for_timeout(400)
        else:g.evaluate("document.querySelector('#lib').scrollIntoView()")
        g.evaluate("document.querySelector('#libTabs [data-lc=\"buch\"]').click()");g.wait_for_timeout(300);return g
    g=bib();LL=lambda:g.inner_text("#libList");n0=len([x for x in data().get("lib",[]) if x["cat"]=="buch"]);ok("Warrior Cats" in LL() and "1.1 In die Wildnis" in LL() and "Wissensbücher" in LL(),LL()[:300]);ok(g.inner_text("#libTabs [data-lc=buch] small")==str(n0+1),"Zahl im Reiter");g.locator("#libTabs").scroll_into_view_if_needed();g.screenshot(path=O+"v143_buch.png")
    g.click('#libList [data-ro="warriorcats"]');g.wait_for_timeout(700);ok("Staffel 1" in g.inner_text("#reihen"),"Reihe offen");g.evaluate("document.querySelector('#reihen .rh [data-rd]').click()");W(g);ok("1.2 Feuer und Eis" in LL() and "Dabei" in LL(),LL()[:200])
    ok(g.locator("#reihen .rchips").count()==0,"keine doppelten Knöpfe");g.click('#reihen [data-ro="warriorcats"]');g.wait_for_timeout(300);ok(g.inner_text("#reihen")=="","Schließen");zu(g);g.click('#libList [data-ro="wissen"]');g.wait_for_timeout(700);ok(g.locator("#reihen .wbz").count()==16,"16 Vorschläge");ok(len([x for x in data().get("lib",[]) if x["cat"]=="buch"])==n0,"nichts von selbst");g.screenshot(path=O+"v143_wissen.png");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit")
    g.evaluate("document.querySelector('[data-wneu=\"Sofies Welt\"]').click()");W(g);x=[x for x in data()["lib"] if x["title"]=="Sofies Welt"];ok(len(x)==1 and x[0]["status"]=="plan" and x[0]["note"]=="Jostein Gaarder",x);ok("Sofies Welt" in LL() and g.locator('[data-wneu="Sofies Welt"]').count()==0 and "✓ Möchte" in g.inner_text("#reihen"),"auf der Liste")
    g.fill("#libQ","geographie");g.wait_for_timeout(400);ok("Die Macht der Geographie" in LL() and "Warrior" not in LL(),LL());g.fill("#libQ","feuer und eis");g.wait_for_timeout(400);ok("Warrior Cats" in LL(),LL());g.fill("#libQ","");g.wait_for_timeout(300)
    g.evaluate("document.querySelector('#libSt [data-ls=\"fertig\"]').click()");g.wait_for_timeout(300);ok("Warrior" not in LL() and "Wissensbücher" not in LL(),LL());g.evaluate("document.querySelector('#libSt [data-ls=\"\"]').click()");g.evaluate("document.querySelector('#libTabs [data-lc=\"film\"]').click()");g.wait_for_timeout(300);ok("Wissensbücher" not in g.inner_text("#lib"),"nur bei Büchern");g.context.close()
    g=bib(True,False);g.click('#libList [data-ro="wissen"]');g.wait_for_timeout(700);g.screenshot(path=O+"v143_buch_laptop.png");g.context.close()
    g=bib(False,True);ok("Warrior Cats" in g.inner_text("#libList") and g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"altes Layout");g.context.close()
    # Fahne am Haus: Die Karte erklärt sie (beste Sternfarbe aus abgeschlossenen Jahren), ohne alte Sterne gibt es weder Fahne noch Zeile
    x=data();x.setdefault("ui",{})["chronik"]={"2026":{"xp":900,"mb":5,"g":{"rathaus":[3,8,4],"bib":[2,2,1]}}};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    g=auf("2027-01-20",False,False);K=lambda i:g.evaluate("i=>document.querySelector('#bc-'+i).innerText",i);ok("Fahne im Dorf: Silber" in K("rathaus") and "Fahne im Dorf: Bronze" in K("bib") and "Fahne" not in K("halle"),K("rathaus"));ok(g.locator("#base path.flag").count()>=2,"Fahnen im Dorf");g.locator("#bc-rathaus").scroll_into_view_if_needed();g.locator("#bc-rathaus").screenshot(path=O+"v143_fahne.png");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V143b OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
