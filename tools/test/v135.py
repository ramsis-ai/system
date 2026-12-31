# v135 (Ramsis 31.12.2026): Seite Held geteilt in Charakter und Werte, fünf Reiter passen aufs Handy, nichts geht verloren.
# python v135.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}#toast{visibility:hidden!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"))
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    geh=lambda g,r,s="":(g.evaluate("([r,s])=>"+M+".then(m=>m.geh(r,s))",[r,s]),g.wait_for_timeout(400))
    neu=lambda g:(g.evaluate("document.documentElement.classList.contains('neu')||document.querySelector('#layNeu').click()"),g.wait_for_timeout(450))
    da=lambda g,s:g.evaluate("s=>[...document.querySelectorAll(s)].some(e=>e.getClientRects().length>0)",s)
    hoch=lambda g:g.evaluate("Math.round(document.documentElement.scrollHeight/innerHeight*10)/10")
    CHAR=["#chrBox","#chrName","#gear","#boxBtn"];WERTE=["#sigil","#who","#skills","#stats","#season"]
    # 1) Handy: Charakter und Werte zeigen je ihren Teil, zusammen alles von früher
    g=seite("2027-01-06T19:00:00",**HAND);weg(g);alt=[s for s in CHAR+WERTE if da(g,s)];ok(len(alt)==9,"im alten Layout alles da",alt);neu(g)
    geh(g,"held","char");ok(all(da(g,s) for s in CHAR) and not any(da(g,s) for s in WERTE+["#invGrid","#shop"]),"Charakter",[(s,da(g,s)) for s in CHAR+WERTE]);h1=hoch(g);g.screenshot(path=O+"v135_char.png",full_page=True)
    geh(g,"held","werte");ok(all(da(g,s) for s in WERTE) and not any(da(g,s) for s in CHAR+["#invGrid","#shop"]),"Werte",[(s,da(g,s)) for s in CHAR+WERTE]);h2=hoch(g);g.screenshot(path=O+"v135_werte.png",full_page=True);print("Bildschirme hoch: Charakter",h1,"Werte",h2)
    for s,z in(("inv","#invGrid"),("shop","#shop"),("erfolg","#achTot"),("titel","#titles"),("buch","#rmBuch")): geh(g,"held",s);ok(da(g,z) and not da(g,"#skills") and not da(g,"#chrBox"),s)
    # 2) Alle Reiter ganz sichtbar und groß genug, bei Held und Arena, auch auf 375 Pixel
    for w in(390,375):
        g.set_viewport_size({"width":w,"height":844})
        for r in("held","arena"):
            geh(g,r);R=g.evaluate("[...document.querySelectorAll('#rmTabs button')].map(b=>{const q=b.getBoundingClientRect();return [b.textContent,Math.round(q.left),Math.round(q.right),b.offsetHeight]})");print(w,r,R);ok(len(R)==(7 if r=="held" else 5) and all(x[1]>=0 and x[2]<=w-4 and x[3]>=36 for x in R),"Reiter abgeschnitten",R);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"Überstand",r)
    # 3) Suche führt zu den Werten
    for q in("fertigkeit","prestige","rang"):
        geh(g,"menu");g.fill("#rmSuch",q);g.wait_for_timeout(250);F=g.evaluate("[...document.querySelectorAll('#rmFund [data-rmgeh]')].map(e=>e.dataset.rmgeh)");ok("held:werte" in F,q,F)
    g.context.close();print("Schritt 3")
    # 4) Laptop: Taste c, dann 3 (seit v140 steht der Titel davor)
    g=seite("2027-01-06T19:00:00",w=1440,h=900,dpr=1);weg(g);neu(g);g.keyboard.press("c");g.wait_for_timeout(400);g.screenshot(path=O+"v135_charL.png",full_page=True);g.keyboard.press("3");g.wait_for_timeout(450);ok(g.evaluate("document.documentElement.dataset.rmseite")=="held-werte" and all(da(g,s) for s in WERTE),"Laptop Werte");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"));g.screenshot(path=O+"v135_werteL.png",full_page=True);g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V135 OK")
\'\'\')
'''.replace("\\'\\'\\'","'"*3)
exec(src)
