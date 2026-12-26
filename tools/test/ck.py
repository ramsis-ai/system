import re
src=open('/home/claude/t/e2e.py').read()
pre=src[:src.index('    fr=mk(True)')]
pre=pre.replace('S={"doc":{"data":json.dumps(mk(False))','D0=mk(True);D0["coc"]["accts"][0]["mods"].update(ck=1,cwl=1);D0["coc"]["warAnchor"]="2026-12-22"\nS={"doc":{"data":json.dumps(D0)')
t='''
    def at(iso):
        for o in b.contexts: o.close()
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich");c.expose_function("st",st);c.add_init_script("try{localStorage.setItem('sys_abend',new Date().toLocaleDateString('sv-SE'))}catch(e){}")
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.clock.install(time=iso);g.goto("http://127.0.0.1:8123/index.html");g.clock.run_for(3000);g.wait_for_timeout(700);g.clock.run_for(1000);g.wait_for_timeout(300);return g
    def tx(g): return g.locator("#cocBody").text_content()
    def setw(g,k,v):
        g.evaluate("k=>document.querySelector(`[data-cocwar=${k}]`).click()",k);g.evaluate("v=>{document.querySelector('#cocWarT').value=v;document.querySelector('[data-cocwarok]').click()}",v)
        f="warAt" if k=="ck" else "cwlAt";n=0
        while n<60:
            g.clock.run_for(200);g.wait_for_timeout(80);n+=1
            q=json.loads(S["doc"]["data"])["coc"].get(f,0)
            if n>=8 and q and datetime.datetime.fromtimestamp(q/1000,datetime.timezone(datetime.timedelta(hours=1))).strftime("%Y-%m-%dT%H:%M")==v: break
        print("gespeichert nach",n,g.inner_text("#sync"),g.inner_text("#toast")[:60]);assert n<60
    Z="+01:00"
    g=at("2026-12-22T09:20:00"+Z);assert "um wie viel Uhr" in tx(g);assert not g.locator("[data-cocwar=cwl]").count()
    def rel(g,k,m,v):
        g.evaluate("k=>document.querySelector(`[data-cocwar=${k}]`).click()",k)
        if m: g.locator("#cocWarM").select_option(m)
        g.locator("#cocWarIn").fill(v);o=g.input_value("#cocWarT");return o
    for v in ["8h 52m","8h und 52m","8:52","8 Std 52 Min"]:
        o=rel(g,"ck","s",v);print(v,o);assert o in("2026-12-22T18:12","2026-12-22T18:13");g.evaluate("document.querySelector('[data-cocx]').click()")
    o=rel(g,"ck","e","5h 10m");print("endet",o);assert o.startswith("2026-12-21T14:3");g.locator("#cocWarM").select_option("s");g.locator("#cocWarIn").fill("8h 52m");g.locator("#cocWarT").scroll_into_view_if_needed();g.screenshot(path="/home/claude/t/4.png")
    g.locator("#cocWarIn").fill("bald");g.evaluate("document.querySelector('[data-cocwarok]').click()");assert "8h 52m" in g.inner_text("#toast")
    g.locator("#cocWarIn").fill("8h 52m");g.evaluate("document.querySelector('[data-cocwarok]').click()");g.clock.run_for(500);assert "in 8h 5" in tx(g),tx(g)[:400]
    setw(g,"ck","2026-12-22T20:00");x=tx(g);print(re.search("🛡️[^.]*[.][^.]*[.][^.]*[.][^)]*",x)[0]);assert "Clankrieg 0/2" not in x and "Kampftag ab" in x
    g=at("2026-12-22T21:00:00"+Z);assert "Clankrieg 0/2" in tx(g);g.evaluate("[...document.querySelectorAll('[data-cocc]')].find(b=>b.dataset.cocc.includes('|ck:')).click()")
    for _ in range(6): g.clock.run_for(200);g.wait_for_timeout(80)
    g=at("2026-12-23T10:00:00"+Z);x=tx(g);print(re.findall("Kampftag läuft[^)]*",x),re.findall("Clankrieg ..2",x));assert "Clankrieg 1/2" in x and ("noch 9h 59m" in x or "noch 10h" in x)
    setw(g,"ck","2026-12-23T00:30");assert "Clankrieg 1/2" in tx(g);setw(g,"ck","2026-12-22T20:00");assert "Clankrieg 1/2" in tx(g)
    g.evaluate("document.querySelector('[data-cocwar=ck]').click()");g.locator("#cocWarT").scroll_into_view_if_needed();g.screenshot(path="/home/claude/t/3.png")
    g=at("2026-12-23T20:01:00"+Z);assert "Kampftag ab" in tx(g)
    g=at("2026-12-24T20:01:00"+Z);assert "Clankrieg 0/2" in tx(g)
    g=at("2027-01-01T21:00:00"+Z);x=tx(g);assert "CWL noch nicht gestartet" in x and "Clankrieg 0/2" in x,x[:900]
    setw(g,"cwl","2027-01-03T10:00");x=tx(g);assert "CWL ab" in x and "Clankrieg 0/2" in x
    g=at("2027-01-05T09:00:00"+Z);x=tx(g);print(x[-1500:]);assert "CWL Kampftag 2 von 7" in x and "Clankrieg 0/2" not in x and not g.locator("[data-cocwar=ck]").count()
    g=at("2027-01-10T11:00:00"+Z);x=tx(g);assert "CWL vorbei" in x and "Clankrieg 0/2" not in x and "noch nicht gestartet" not in x
    setw(g,"ck","2027-01-10T10:30");assert "Clankrieg 0/2" in tx(g)
    print("errs",errs);assert not errs;b.close();print("CK OK")
'''
exec(pre+t)
