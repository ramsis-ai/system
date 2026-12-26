src=open('/home/claude/t/ck.py').read()
src=src.split("t='''")[0]; H=3600e3
exec(src.split("pre=pre.replace")[0].replace("src=open","src0=open").replace("src[:src.index","src0[:src0.index") if False else "")
s0=open('/home/claude/t/e2e.py').read();pre=s0[:s0.index('    fr=mk(True)')]
T0=1797930000000
pre=pre.replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);T0=%d;H=3600000
B=D0["coc"]["accts"][0]["builders"];B[0]["end"]=T0+48*H;B[1]["end"]=T0+5*H;B[2]=dict(end=T0-H,what="alt");B[6]=dict(end=T0+100*H,what="Lab",dur=6000);D0["coc"]["accts"][0]["builders"]=[dict(b) for b in B]
S={"doc":{"data":json.dumps(D0)'''%T0)
exec(pre+'''
    c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich");c.expose_function("st",st);c.add_init_script("try{localStorage.setItem('sys_abend',new Date().toLocaleDateString('sv-SE'))}catch(e){}")
    c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
    g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.clock.install(time=datetime.datetime.fromtimestamp(T0/1000));g.goto("http://127.0.0.1:8123/index.html")
    def run(n=12):
        for _ in range(n): g.clock.run_for(100);g.wait_for_timeout(60)
    run()
    ends=lambda:[ (x["end"]-T0)/H if x["end"] else 0 for x in data()["coc"]["accts"][0]["builders"]]
    def tr(ty): g.evaluate("t=>{document.querySelector('[data-coctr]').click();document.querySelector(`[data-coctrok$=':${t}']`).click()}",ty);run()
    near=lambda a,b:abs(a-b)<.05
    print(ends()); tr("bau");e=ends();print(e);assert near(e[0],39) and near(e[1],.5) and near(e[2],-1) and near(e[6],100)
    g.evaluate("document.querySelector('[data-coctr]').click()");g.locator(".cbed").scroll_into_view_if_needed();g.screenshot(path="/home/claude/t/t1.png");g.evaluate("document.querySelector('[data-cocx]').click()")
    tr("bau");e=ends();print("zweiter",e);assert near(e[0],30) and near(e[1],.5)
    tr("lab");e=ends();print("labor",e);assert near(e[6],77)
    # neues Upgrade waehrend Trank: 30h Arbeit, noch 2h Trank -> 12h
    g.evaluate("document.querySelectorAll('.cb.free')[0].click()");g.fill("#cocDur","30h");g.evaluate("document.querySelector('[data-cocstart]').click()");run();e=ends();print("neu",e);assert any(near(x,12) for x in e)
    tr("pet");assert "läuft gerade nichts" in g.inner_text("#toast");print(g.inner_text(".bst"))
    # Helfer: 77h Labor, noch 1h Forschungstrank(24x) + Assistent Level 12 -> 76h Arbeit... 
    def lv(ty,v): g.evaluate("()=>{if(!document.querySelector('[data-hlv]'))document.querySelector('[data-coctr]').click()}");g.fill(f"[data-hlv$=':{ty}']",str(v));g.keyboard.press("Tab");run()
    lv("bau",8);lv("lab",12);n0=g.evaluate("Date.now()");e0=ends()
    g.locator(".hlp").first.scroll_into_view_if_needed();g.screenshot(path="/home/claude/t/t2.png")
    g.locator("[data-cochelp$=':6']").click();run();e=ends();print("lab+12",e0[6],e[6]);assert near(e0[6]-e[6],12)
    g.evaluate("document.querySelector('[data-coctr]').click()");g.locator("[data-cochelp$=':0']").click();run();e=ends();print("bau+8",e0[0],e[0]);assert near(e0[0]-e[0],8)
    # Trank danach: Gehilfe bleibt additiv, wieder 9h weniger
    tr("bau");f=ends();print("trank danach",f[0]);assert near(e[0]-f[0],9);print(g.inner_text(".bst"))
    g.clock.fast_forward(24*H);run();print(g.inner_text(".bst"));assert "bereit" in g.inner_text(".bst") and ends()==f
    print(errs);assert not errs;print("TRANK OK");b.close()
''')
