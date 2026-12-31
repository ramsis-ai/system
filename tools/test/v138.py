# v138 (Ramsis 31.12.2026): Meistersterne und Bodenringe als bewegte Bilder, fünf Ränge von Bronze bis Göttlich, dazu die neue Landschaft der Neonstadt.
# python v138.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    BG=open("/home/claude/system/begleiter.js",encoding="utf-8").read();HZ="?b="+BG.split("`img/held/${n}.webp?b=")[1].split("`")[0]  # Bildzähler der Figur, darf steigen
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    WARE=[("d_palme","Neonpalme",50,"palme"),("d_automat","Spielautomat",50,"automat"),("d_robohund","Roboterhund",80,"robohund"),("d_holowal","Hologramm-Wal",120,"holowal"),("d_taxi","Schwebetaxi",200,"taxi")]
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split();NAMEN=[h+"_"+str(s) for h in HAEUSER for s in (1,3,5)]
    def start(x):
        x["inv"]={"essenz":1000,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{},"a":{h:"neon" for h in HAEUSER}}
    setz(start)

    # 1) Dorf: Jedes gekaufte Stück steht mit seinem Bild da, alles lädt
    print("Dorf",flush=True)
    def ausbau(x):  # ausgebautes Dorf im Aussehen der Neonstadt
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining","Budget-Check gemacht","Podcast gehört","Ernährungsgewohnheit gehalten","active365-Einheit gemacht","Cardistry geübt (30 Min)","Seiten gelesen (10 Seiten)"][i%12],"n":1+(i%12==7)*2} for i in range(2600)]
        x["ui"].update(geb={"k":2027,"u":8,"s":{h:36 for h in HAEUSER},"uw":0})

    setz(ausbau)
    import re as _re
    VN=_re.search(r"VERSION\s*=\s*[\"']?(\d+)",open("/home/claude/system/app.js",encoding="utf-8").read()).group(1)
    ALLE="rathaus bib akad wunder oper halle arena dojo schatz farm brunnen bank radio".split();ZAHL=[13,1,4,15,7,3,10,6,12,9,14,2,5]
    BAU="async v=>{const B=await import('./base.js?v='+v.V);const m=document.createElement('div');m.id='probe';m.style.cssText='position:fixed;inset:0;z-index:99999;background:#0c0e1a;overflow:auto';const G={};v.A.forEach((x,i)=>G[x]=[12,36,v.Z[i]]);G.kino=[12,12,0];G.festung=[12,12,0];m.innerHTML=B.jahresDorf({g:G,mb:27});document.body.append(m);B.malHoefe(m)}"
    ZAEHL="()=>{const m=document.querySelector('#probe'),z=s=>m.querySelectorAll(s).length,h=[...m.querySelectorAll('image[href*=\"img/rang/\"]')].map(x=>x.getAttribute('href'));return {stern:z('.rg-s'),lauf:z('.rg-l'),funk:z('.rg-f'),hof:z('image.hof'),h}}"
    for art,mass in (("handy",HAND),("laptop",{})):
        g=seite("2027-07-05T10:10:00",**mass);g.wait_for_timeout(1500);weg(g)
        # im echten Dorf stehen neue Sterne und Ringe, die Hausbilder bleiben die ersten Bilder ohne .hof
        e=g.evaluate("()=>({s:document.querySelectorAll('#village .rg-s').length,l:document.querySelectorAll('#village .rg-l').length,b:[...document.querySelectorAll('#village .g3[data-id] .bd image:not(.hof)')].every(i=>!i.getAttribute('href').includes('/rang/'))})")
        ok(e["s"]>0 and e["l"]>0 and e["b"],e);ok(breit(g),"breiter als der Schirm")
        # 2) alle Ränge zugleich: Zahl der Sterne, Ring ab dem 1., Schein ab dem 2., Funken ab dem 3. Stern
        g.evaluate(BAU,dict(V=VN,A=ALLE,Z=ZAHL));g.wait_for_timeout(900);r=g.evaluate(ZAEHL)
        ok(r["stern"]==sum((n-1)%3+1 for n in ZAHL),r["stern"]);ok(r["lauf"]==2*len(ZAHL),r["lauf"])
        ok(r["funk"]==4*sum(n%3==0 for n in ZAHL),r["funk"]);ok(r["hof"]==sum((n-1)%3>0 for n in ZAHL),r["hof"])
        for f in range(5):
            for teil in (f"stern_{f}",f"ring_{f}h",f"ring_{f}v"):
                u=next((x for x in r["h"] if teil+".webp" in x),None);ok(u,teil);ok(min(g.evaluate(LADE,u))>=192,u)
        # 3) Bewegung: Sterne und Lichtpunkte laufen wirklich
        w=g.evaluate("()=>{const n=new Set(document.getAnimations().filter(a=>a.playState==='running').map(a=>a.animationName));return ['rgdreh','rgflug','rglh','rglv','rgfunke','rghof'].filter(x=>!n.has(x))}");ok(not w,w)
        g.locator("#probe svg").screenshot(path=O+f"v138_raenge_{art}.png");g.context.close();print("Raenge",art)
    # 4) wer Bewegung abgestellt hat: alles steht, Sterne sind sichtbar, Funken nicht
    g=seite("2027-07-05T10:10:00",reduced_motion="reduce",**HAND);g.wait_for_timeout(1200);weg(g);g.evaluate(BAU,dict(V=VN,A=ALLE,Z=ZAHL));g.wait_for_timeout(500)
    e=g.evaluate("()=>({n:document.getAnimations().filter(a=>/^rg/.test(a.animationName||'')).length,o:getComputedStyle(document.querySelector('#probe .rg-f')).opacity,s:getComputedStyle(document.querySelector('#probe .rg-s')).opacity,b:document.querySelector('#probe .rg-s').getBoundingClientRect().width})")
    ok(e["n"]==0 and e["o"]=="0" and e["s"]=="1" and e["b"]>5,e);g.context.close();print("ohne Bewegung")
    print("errs",errs);ok(not errs,errs);b.close();print("V138 OK")
'''+"''')\n"
exec(src)
