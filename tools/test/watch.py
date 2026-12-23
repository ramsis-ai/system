# Watchliste: Sterne, Obergrenzen, Nachrücken, Reihe, Kino, Vorschlag, Handy und Laptop. python watch.py
src=open('/home/claude/t/e2e.py').read();pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);D0["lib"]=[{"id":"s1","cat":"serie","title":"Dark","status":"dabei","season":1,"ep":3},{"id":"a1","cat":"anime","title":"Frieren","status":"plan","prog":0}]+[{"id":"f%d"%i,"cat":"film","title":"Film mit einem wirklich langen Titel %d"%i,"status":"plan"} for i in range(9)]+[{"id":"k1","cat":"film","title":"Avengers: Doomsday","status":"plan","kino":datetime.date.today().isoformat()}]
S={"doc":{"data":json.dumps(D0)''')
exec(pre+'''
    g=dev();g.evaluate("document.querySelector('#lib').scrollIntoView()");W=lambda:data()["watch"]
    print(g.inner_text("#libWatch")[:300]);assert "Avengers" in g.inner_text("#libWatch")
    def star(cat,id): g.evaluate("([c,i])=>{document.querySelector(`#libTabs [data-lc=${c}]`).click();document.querySelector(`#libList [data-wstar=${i}]`).click()}",[cat,id]);g.wait_for_timeout(350)
    star("serie","s1");star("anime","a1")
    for i in range(8): star("film","f%d"%i)
    w=W();print(w);assert [x["id"] for x in w["now"]]==["s1"] and len(w["next"])==7
    g.evaluate("document.querySelector('#libTabs [data-lc=watch]').click()")
    g.evaluate("document.querySelector('#libWatch [data-wstar=f6],#libWatch [data-wstar=f5]').click()");g.wait_for_timeout(350);g.evaluate("document.querySelector('#libWatch .wrs [data-wstar=\\\\'r:marvel\\\\']').click()");g.wait_for_timeout(350);assert W()["next"][-1]["id"]=="r:marvel"
    for q in("[data-wup=f0]","[data-wnow=f0]","[data-wnow=a1]"): g.evaluate("q=>document.querySelector('#libWatch '+q).click()",q);g.wait_for_timeout(350)
    w=W();print(w);assert [x["id"] for x in w["now"]]==["s1","f0","a1"] and len(w["next"])==5
    g.click("#libWatch [data-wmin='150']");g.wait_for_timeout(100);a=g.inner_text(".wtp b");g.click("#libWatch .wtp [data-wmin]");assert g.inner_text(".wtp b")!=a
    g.wait_for_timeout(400);g.locator("#lib").screenshot(path="/home/claude/t/w_handy.png")
    n=len(data()["log"]);g.click("#libWatch [data-wplus=s1]");g.wait_for_timeout(400);assert [x for x in data()["lib"] if x["id"]=="s1"][0]["ep"]==4
    g.click("#libWatch [data-wdone=f0]");g.wait_for_timeout(400);g.select_option("#libWatch [data-wrate=f0]","8");g.wait_for_timeout(600);w=W();print(w,g.inner_text("#toast"));assert [x["id"] for x in w["now"]]==["s1","a1","f1"],w
    g.click("#undoBtn");g.wait_for_timeout(600);print("nach Rückgängig",[x["id"] for x in W()["now"]]);assert "f0" in [x["id"] for x in W()["now"]]
    g.fill("#libQ","frie");g.wait_for_timeout(200);assert "Frieren" in g.inner_text("#libWatch");g.fill("#libQ","")
    # zweites Gerät gleichzeitig
    B=dev();B.evaluate("window.__asleep=1");g.click("#libWatch [data-wstar=f4]");g.wait_for_timeout(500);B.click("#libWatch [data-wstar=f3]");B.wait_for_timeout(700);B.evaluate("window.__asleep=0");B.wait_for_timeout(500);ids=[x["id"] for x in W()["next"]];print(ids);assert "f3" not in ids and "f4" not in ids
    g.set_viewport_size({"width":1280,"height":900});g.wait_for_timeout(300);g.locator("#lib").screenshot(path="/home/claude/t/w_laptop.png")
    assert g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    print("errs",errs);assert not errs;b.close();print("WATCH OK")
''')
