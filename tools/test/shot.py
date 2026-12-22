import sys
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')].replace("/home/claude/system",sys.argv[1]).replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);D0["log"]=[{"id":"Q%d"%i,"d":"2026-12-%02d"%(1+i%20),"a":["Lernblock (30 Min)","Krafttraining","Mundart (10 Min)"][i%3],"n":2} for i in range(150)]
D0["inv"]={"essenz":100,"seelen":30,"pets":["p_katze","p_eule","p_wolf","p_drache","m_pferd","m_wolf","m_greif"],"deko":["Deko: Laterne","Deko: Kirschbaum"]};D0["coc"]["accts"][0]["mods"].update(ck=1);D0["coc"]["warAt"]=now-3600000
D0["kinoNew"]=[{"title":"Testfilm","start":"2026-12-24"},{"title":"B","start":"2026-12-24"}]
S={"doc":{"data":json.dumps(D0)''')
exec(pre+'''
    for i,(p_,m_) in enumerate([("","")]+[(a,c) for a,c in [("p_katze","m_pferd"),("p_eule","m_wolf"),("p_wolf","m_greif"),("p_drache","")]]):
        d=data();d["equip"]={"pet":p_,"mount":m_};S["doc"]["data"]=json.dumps(d);S["ver"]+=1
        g=dev() if i==0 else g
        g.wait_for_timeout(900);g.evaluate("document.querySelector('#chrBox').scrollIntoView({block:'center'})");g.wait_for_timeout(200);g.locator("#chrBox").screenshot(path="/home/claude/t/c%d.png"%i)
    c=b.new_context(viewport={"width":1300,"height":1000},locale="de-DE",timezone_id="Europe/Zurich",device_scale_factor=1.5);c.expose_function("st",st)
    c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
    for h,n in (("11:00","day"),("22:00","night")):
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.clock.install(time="2026-12-22T%s:00+01:00"%h);g.goto("http://127.0.0.1:8123/index.html");g.clock.run_for(2500);g.wait_for_timeout(900);g.locator("#village").screenshot(path="/home/claude/t/v_%s.png"%n)
    g.locator("#shop").screenshot(path="/home/claude/t/shop.png")
    print(errs);b.close()
''')
