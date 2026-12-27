# v108: Liga als Monatssaison mit Spieltagen (Probe, Januar, März). python liga.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    rein=lambda g,s:ok(not g.evaluate("s=>/undefined|NaN|\\[object/.test(document.querySelector(s).innerHTML)",s),"undefined in "+s);setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    Q=["bew","plan","lern","ern","abend"];A=["Krafttraining","Tagesplanung gemacht","Lernblock (30 Min)","Ernährungsgewohnheit gehalten","Abendroutine (Zähne, Zwischenräume, Gesicht)"]
    def a(x):
        import datetime as dt
        x["dq"]={};d=dt.date(2027,1,1);k=0;x["evClaim"]={}
        while d<=dt.date(2027,3,17):
            s=d.isoformat();x["dq"][s]=Q;n=5 if d.toordinal()%3 else 3 if d.toordinal()%2 else 1
            if d<dt.date(2027,3,17):
                for h in A[:n]:k+=1;x["log"].append({"id":f"q{k}","d":s,"a":h,"n":1+(d.month==3 and h.startswith("Lern"))})
            d+=dt.timedelta(1)
    setz(a)
    for name,zeit in (("probe","2026-12-27T13:00:00"),("jan","2027-01-20T18:00:00"),("maerz","2027-03-17T18:00:00")):
        g=seite(zeit,**HAND);g.wait_for_timeout(2500);weg(g);T=g.inner_text("#fleissK");print(name,"Karte:",T.replace("\n"," | ")[:200]);tu(g,"#fleissK [data-ruhm=liga]");rein(g,"#ruB");T=g.inner_text("#ruB");print(T.replace("\n"," | ")[:1500]);print()
        g.screenshot(path=O+"v108_liga_%s.png"%name);g.evaluate("document.querySelector('#ruhm').scrollTop=520");g.wait_for_timeout(300);g.screenshot(path=O+"v108_liga_%s2.png"%name)
        if name=="maerz":
            ok(g.locator(".lgs span").count()==5 and g.locator(".lgs .hier").count()==1,"Spieltage");tu(g,"#ruB .lgd summary");ok(g.locator(".lgd .lgtab li").count()>=7);g.locator(".lgd").screenshot(path=O+"v108_liga_spieltag.png")
            if g.locator("#ruB [data-alltag='liga:hol']").count():
                e=data()["inv"]["essenz"];tu(g,"#ruB [data-alltag='liga:hol']");g.wait_for_timeout(900);d=data();print("Liga-Lohn",[(k,c["l"]) for k,c in d["evClaim"].items() if k.startswith("liga:")]);ok(g.locator("#ruB [data-alltag='liga:hol']").count()==0,"nur einmal")
        g.context.close()
    print("errs",errs);assert not errs;b.close();print("LIGA OK")
'''+"''')\n"
exec(src)
