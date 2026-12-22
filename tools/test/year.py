import sys,re
DIR=sys.argv[1];STRICT=len(sys.argv)<3
src=open('/home/claude/t/e2e.py').read().replace("'/home/claude/system'","'%s'"%DIR)
pre=src[:src.index('    fr=mk(True)')]
pre=pre.replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True)
D0["log"]=[{"id":"L%d"%i,"d":"2026-%s"%(["11-20","12-05","12-12","12-19","12-24","12-25"][i%6]),"a":["Lernblock (30 Min)","Krafttraining","Mundart (10 Min)","Tagesplanung gemacht","Dehnen (10 Min)"][i%5],"n":2,"note":"n%d"%i} for i in range(90)]
D0["dq"]={d:["bew","plan"] for d in("2026-12-24","2026-12-25","2026-12-26")}
D0["log"]+=[{"id":"W%d%d"%(i,j),"d":d,"a":a,"n":1} for i,d in enumerate(("2026-12-24","2026-12-25")) for j,a in enumerate(("Dehnen (10 Min)","Tagesplanung gemacht"))]
D0["spend"]=[{"id":"s1","d":"2026-12-10","what":"x","amt":400,"cat":"Sonstiges"}]
D0["yg"]={"2027":{"from":"2026-12-21","goals":[{"id":"g1","ic":"x","title":"Lernen","area":"studium","acts":["Lernblock"],"target":1,"wk":{},"ms":[{"t":"E%d"%i,"d":""} for i in range(12)]}]}}
D0["coc"]["accts"][0]["mods"].update(ck=1,cwl=1);D0["coc"]["warAt"]=1798743600000
S={"doc":{"data":json.dumps(D0)''')
t='''
    def at(iso,slow=0):
        for o in b.contexts: o.close()
        c=b.new_context(viewport={"width":390,"height":844},locale="de-DE",timezone_id="Europe/Zurich");c.expose_function("st",st)
        c.route("**/*",lambda r:(r.fulfill(content_type="text/javascript",body=APP if "app.js" in r.request.url else AUTH if "auth" in r.request.url else FS) if "gstatic.com/firebasejs" in r.request.url else r.continue_() if "127.0.0.1" in r.request.url else r.abort()))
        g=c.new_page();g.on("pageerror",lambda e:errs.append(str(e)));g.clock.install(time=iso+"+01:00");g.add_init_script("window.__asleep=%d"%slow);g.goto("http://127.0.0.1:8123/index.html");g.wait_for_timeout(300);
        if not slow: run(g,15)
        return g
    def run(g,n=8):
        for _ in range(n): g.clock.run_for(200);g.wait_for_timeout(70)
    def chk(n,c,x=""):
        print("OK  " if c else "FEHLER",n,x);bad.append(n) if not c else 0
    bad=[];awake=lambda g:g.evaluate("document.querySelector('#awake').classList.contains('on')")
    ev=lambda g:re.sub(r"\\\\s+"," ",g.text_content("#evList"))
    g=at("2026-12-31T23:58:30");chk("31.12.: noch Prolog",g.text_content("#sName")=="Prolog" and not awake(g));chk("31.12.: Events",("Jahreswende" in ev(g)) and "Monatsfinale" in ev(g))
    lv=g.text_content("#lvl");g.clock.run_for(180000);run(g);chk("Mitternacht bei offener App: Erwachen erscheint",awake(g),g.text_content("#sName"))
    chk("Kein Bestaetigen ohne Relikt",g.is_disabled("#awOk"))
    g=at("2027-01-01T09:00:00",1);g.clock.run_for(2000);g.wait_for_timeout(300);chk("Vor dem Laden der Daten: kein Erwachen-Fenster",not awake(g))
    g.evaluate("window.__asleep=0");run(g,15);chk("Nach dem Laden: Erwachen mit richtigem Prolog-Level",awake(g) and "Level 1<" not in g.inner_html("#awBody"),g.locator("#awBody p").nth(1).text_content())
    chk("Gesamtlevel bleibt",g.text_content("#lvl")==lv,lv+" / "+g.text_content("#lvl"));chk("Saison-Level 1","Saison-Level 1" in g.text_content("#sLv"),g.text_content("#sLv"))
    g.screenshot(path="/home/claude/t/y1.png")
    g.evaluate("document.querySelector('[data-relic=joker]').click();document.querySelector('#awOk').click()");run(g,12)
    chk("Relikt gespeichert",len(data().get("relics",[]))==1)
    chk("01.01.: Belohnungen aus dem alten Jahr abholbar",all(x in ev(g) for x in["Winterfest","Jahreswende","Monatsfinale"]),ev(g)[:200])
    b0=len(data().get("evClaim",{}))
    for _ in range(4): g.evaluate("document.querySelector('[data-evclaim]')?.click()");run(g,8)
    print("  abgeholt:",list(data().get("evClaim",{})))
    g=at("2027-01-02T10:00:00",1);g.clock.run_for(2000);g.wait_for_timeout(300)
    if awake(g): g.evaluate("document.querySelector('[data-relic=gelehrt]')?.click()")
    g.evaluate("window.__asleep=0");run(g,15);
    if awake(g): g.evaluate("document.querySelector('#awOk').click()");run(g,12)
    chk("Neues Geraet am 02.01.: kein zweites Relikt",len(data()["relics"])==1,data()["relics"]);
    chk("Januar: Gold","Übertrag" in g.text_content("body"),re.sub(r"\\\\s+"," ",g.text_content("#goldBox") if g.locator("#goldBox").count() else "")[:200])
    x=g.text_content("#cocBody");chk("02.01.: CWL-Hinweis, Clankrieg laeuft weiter","CWL noch nicht gestartet" in x and ("Kampftag" in x))
    g=at("2027-01-05T18:00:00")
    if awake(g): g.evaluate("document.querySelector('#awOk').click()")
    d=data();g.evaluate("a=>{}",0)
    print("  Bosse:",g.locator("#iboss,#ib,#ibBox").first.text_content()[:120] if g.locator("#iboss,#ib,#ibBox").count() else "?")
    print("  Jahresziele:",re.sub(r"\\\\s+"," ",g.locator("[id^=yg]").first.text_content())[:260])
    g=at("2027-02-01T09:00:00");print("  1.2. Events:",ev(g)[:200])
    print("errs",errs);chk("keine Skriptfehler",not errs);b.close();print("FEHLER GESAMT:",bad)
    assert not (STRICT and bad)
'''
exec(pre+t)
