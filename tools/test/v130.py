# v130 (Ramsis 30.12.2026): Denkmäler im neuen Look. Alle 39 Bilder in beiden Größen, im Dorf und in der Ruhmeshalle, die zwölf Etappensteine bleiben.
# python v130.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on');document.querySelectorAll('#cele.on').forEach(e=>e.click())"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    ART=("gipfel","baum","redner");JETZT="2027-03-10T10:00:00"
    ziel=lambda j,ic,t,ar,nn:{"id":"g%d"%j,"ic":ic,"title":t,"area":ar,"acts":["Krafttraining"],"target":1,"wk":{},"ms":[{"t":"E%d"%i,"d":"2027-02-01" if i<nn else ""} for i in range(12)]}
    def stand(N):
        def f(x):
            x["inv"]={"essenz":50,"seelen":0,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={}
            x["yg"]={"2027":{"from":"2026-12-21","goals":[ziel(0,"💪","Fit","koerper",N[0]),ziel(1,"📈","Vermögen","finanz",N[1]),ziel(2,"🎤","Auftreten","auftritt",N[2])]}}
            x["ui"]["denk"]={"2027":{"g%d"%j:N[j] for j in range(3)}}
        return f

    # 1) Alle Bilder laden in der richtigen Größe, haben einen durchsichtigen Rand und jede Stufe sieht anders aus als die davor
    print("Schritt 1",flush=True);setz(stand((0,0,0)));g=seite(JETZT,reduced_motion="reduce");g.wait_for_timeout(1200);weg(g)
    SEH="""async u=>{const i=new Image();i.src=u;await i.decode();const w=i.naturalWidth,c=document.createElement('canvas');c.width=c.height=120;const x=c.getContext('2d');x.drawImage(i,0,0,120,120);const d=x.getImageData(0,0,120,120).data;let voll=0,h=0,rand=0;for(let k=0;k<120*120;k++){const a=d[k*4+3];if(a>128)voll++;h=(h*31+d[k*4]+d[k*4+1]*3+d[k*4+2]*7+a)>>>0;if((k<120||k%120===0||k%120===119)&&a>10)rand++}return [w,i.naturalHeight,voll,h,rand]}"""
    for a in ART:
        for hd,gr in (("",480),("hd/",960)):
            V=[g.evaluate(SEH,"img/denk/%s%s_%d.webp?b=2"%(hd,a,n)) for n in range(13)]
            ok(all(v[0]==gr and v[1]==gr for v in V),a,hd,[v[:2] for v in V]);ok(len({v[3] for v in V})==13,"gleiche Bilder",a,hd);ok(all(v[4]==0 for v in V),"Rand nicht frei",a,hd,[v[4] for v in V]);ok(V[12][2]>V[0][2] and all(v[2]>=V[0][2]*.97 for v in V),"Ring fehlt",a,[v[2] for v in V])
    g.context.close()

    # 2) Im Dorf steht je Ziel das Denkmal der erreichten Etappe, auf Handy und Laptop
    print("Schritt 2",flush=True)
    for nm,N,kw in (("a",(1,4,3),dict(HAND)),("b",(6,9,8),dict(HAND)),("c",(12,12,12),dict(w=1300,h=900,dpr=2))):
        setz(stand(N));g=seite(JETZT,reduced_motion="reduce",**kw);g.wait_for_timeout(2200);weg(g)
        H=g.evaluate("[...document.querySelectorAll('#village .dkm image')].map(i=>i.getAttribute('href')||i.href.baseVal)");H=[h for h in H if "img/denk/" in h];print(nm,H,flush=True)
        ok(sorted(H)==sorted("img/denk/%s_%d.webp?b=2"%(ART[j],N[j]) for j in range(3)),H);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
        g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(500);g.locator("#village").screenshot(path=O+"v130_dorf_%s.png"%nm);g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V130 OK")
'''+"''')\n"
exec(src)
