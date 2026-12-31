# v134 (31.12.2026): Fenster „Erwachen“ am Handy: scrollt, „Annehmen“ ist mit echtem Wischen und Tippen erreichbar, auch wenn die App über Mitternacht offen bleibt.
# python v134.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')].replace("D.now()+o","D.now()+o+(window.__vor||0)").replace('g=c.new_page();g.on("pageerror"','c.add_init_script("{const s=window.setInterval;window.setInterval=(f,t,...a)=>s(f,t===60000?700:t,...a)}");g=c.new_page();g.on("pageerror"')+r'''
    import json
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    def frisch(): S["doc"]={"data":json.dumps(D0)};S["ver"]+=1
    knopf=lambda g:g.evaluate("(()=>{const k=document.querySelector('#awOk').getBoundingClientRect(),t=document.elementFromPoint(k.left+k.width/2,k.top+k.height/2);return [Math.round(k.top),Math.round(k.bottom),innerHeight,!!t&&t.id==='awOk']})()")
    def wisch(g,h,n=4):
        cdp=g.context.new_cdp_session(g)
        for _ in range(n):
            cdp.send("Input.dispatchTouchEvent",dict(type="touchStart",touchPoints=[dict(x=195,y=h*.8)]))
            for k in range(1,11): cdp.send("Input.dispatchTouchEvent",dict(type="touchMove",touchPoints=[dict(x=195,y=h*.8-k*h*.06)]));g.wait_for_timeout(16)
            cdp.send("Input.dispatchTouchEvent",dict(type="touchEnd",touchPoints=[]));g.wait_for_timeout(200)
    def gespeichert(g):
        for _ in range(40):
            D=data()
            if D.get("relics") and "2026" in (D["ui"].get("truhe") or {}): return D
            g.wait_for_timeout(100)
        raise AssertionError("Annehmen hat nicht gespeichert")
    # 1) Drei Bildschirmhöhen, beide Layouts: Relikt antippen, wischen, Annehmen antippen
    for h,neu in((844,False),(667,True),(560,False)):
        frisch();g=seite("2027-01-01T09:00:00",aw=False,**{**HAND,"h":h});ok(g.locator("#awake.on").count()==1,"Erwachen fehlt",h)
        if neu: g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(400)
        ok(g.evaluate("(()=>{const e=document.querySelector('#awT').getBoundingClientRect();return e.top>=0})()"),"Überschrift oben abgeschnitten",h)
        g.locator("[data-relic=joker]").tap(timeout=4000);wisch(g,h);k=knopf(g);print(h,"neu" if neu else "alt",k);ok(k[3] and k[1]<=k[2],"Annehmen nach dem Wischen nicht erreichbar",h,k)
        if h==667: g.screenshot(path=O+"v134_unten.png")
        x=g.evaluate("(()=>{const k=document.querySelector('#awOk').getBoundingClientRect();return [k.left+k.width/2,k.top+k.height/2]})()");g.touchscreen.tap(*x);D=gespeichert(g);ok(D["relics"][0]["id"]=="joker" and not g.locator("#awake.on").count(),D["relics"]);g.context.close()
    print("Schritt 1")
    # 2) App bleibt über Mitternacht offen: Das Fenster kommt von selbst und ist bedienbar
    frisch();g=seite("2026-12-31T23:58:00",aw=False,**HAND);ok(not g.locator("#awake.on").count(),"zu früh");g.evaluate("document.querySelector('#heute').classList.remove('on');window.__vor=5*60000")
    g.wait_for_selector("#awake.on",timeout=8000);g.wait_for_timeout(1000);g.screenshot(path=O+"v134_oben.png");g.locator("[data-relic=gelehrt]").tap(timeout=4000);wisch(g,844);ok(knopf(g)[3],knopf(g));g.locator("#awOk").tap(timeout=4000);ok(gespeichert(g)["relics"][0]["id"]=="gelehrt");g.context.close();print("Schritt 2")
    # 3) Laptop unverändert: alles auf einen Blick, Relikte nebeneinander
    frisch();g=seite("2027-01-01T09:00:00",w=1440,h=900,dpr=1,aw=False);ok(knopf(g)[3],knopf(g));R=g.evaluate("[...document.querySelectorAll('#awake .relic')].map(e=>Math.round(e.getBoundingClientRect().top))");ok(len(set(R))==1,R);g.context.close();print("Schritt 3")
    print("errs",errs);ok(not errs,errs);b.close();print("V134 OK")
\'\'\')
'''.replace("\\'\\'\\'","'"*3)
exec(src)
