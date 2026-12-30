# v125 (Ramsis 30.12.2026): Das Königreich im neuen Look (15 Gebäude in den drei gezeigten Stufen, Bauplatz, Laternen für die Nacht), Kriegsechse und Drachenkind neu, mit Bewegung.
# python v125.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    LADE="async u=>{const i=new Image();i.src=u;await i.decode();return [i.naturalWidth,i.naturalHeight]}"
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split();NAMEN=[h+"_"+str(s) for h in HAEUSER for s in (1,3,5)]
    BZ="?b="+open("/home/claude/system/dorf.js",encoding="utf-8").read().split("}/${name}.webp?b=")[1].split("`")[0];BG=open("/home/claude/system/begleiter.js",encoding="utf-8").read()
    HZ="?b="+BG.split("`img/held/${n}.webp?b=")[1].split("`")[0];TZ="?b="+BG.split("`img/tiere/${n}.webp?b=")[1].split("`")[0]
    haus=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#village .g3[data-id]')].map(e=>[e.dataset.id,[...e.querySelectorAll('.bd image:not(.hof)')].map(i=>i.getAttribute('href')).join(' ')]))")
    lichter=lambda g:g.evaluate("document.querySelectorAll('#village circle.flick').length")
    def start(x):
        x["inv"]={"essenz":40,"seelen":7,"titles":[],"skins":[],"deko":[],"rewards":[],"pets":["p_ei","p_echse"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{},"a":{h:"koenig" for h in HAEUSER}};x["coc"]={"accts":[]}
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining","Budget-Check gemacht","Podcast gehört","Ernährungsgewohnheit gehalten","active365-Einheit gemacht","Cardistry geübt (30 Min)","Seiten gelesen (10 Seiten)"][i%12],"n":1+(i%12==7)*2} for i in range(2600)]
        x["ui"].update(geb={"k":2027,"u":8,"s":{h:26 for h in HAEUSER if h not in ("festung","kino")},"uw":0})
    setz(start)

    # 1) Alle Bilder des Königreichs sind da, klein und groß, durchsichtig am Rand, mit der Platte auf dem Standplatz
    print("Schritt 1",flush=True)
    g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g)
    M=g.evaluate("""async([N,z])=>{const L=u=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=u});const aus={};
      for(const n of N){const a=await L('img/koenig/'+n+'.webp'+z),b=n.startsWith('bauplatz')?null:await L('img/koenig/hd/'+n+'.webp'+z);if(!a){aus[n]=null;continue}
        const c=document.createElement('canvas');c.width=c.height=480;const x=c.getContext('2d');x.drawImage(a,0,0);const d=x.getImageData(0,0,480,480).data,al=(u,v)=>d[(v*480+u)*4+3];
        let l=480,r=0,t=480,u=0;for(let v=0;v<480;v+=2)for(let w=0;w<480;w+=2)if(al(w,v)>190){if(w<l)l=w;if(w>r)r=w;if(v<t)t=v;if(v>u)u=v}
        aus[n]={w:a.naturalWidth,h:a.naturalHeight,hd:b?b.naturalWidth:0,ecke:al(3,3)+al(476,3)+al(3,476)+al(476,476),l,r,t,u}}
      return aus}""",[NAMEN+["bauplatz_1"],BZ])
    ok(all(M[n] for n in M),[n for n in M if not M[n]]);ok(all(mm["w"]==480 and mm["h"]==480 and mm["ecke"]==0 for mm in M.values()),"Kachel 480 mit durchsichtigen Ecken");ok(all(M[n]["hd"]==960 for n in NAMEN),"große Fassung 960")
    for n in NAMEN:
        mm=M[n];fest=n.startswith("festung");mx=(mm["l"]+mm["r"])/2;ok(abs(mx-240)<46,"steht mittig",n,mx);ok(mm["t"]>=2,"oben nichts abgeschnitten",n,mm["t"]);ok((430 if fest else 395)<mm["u"]<(462 if fest else 446),"Unterkante auf dem Standplatz",n,mm["u"]);ok(mm["r"]-mm["l"]>220,"Platte vollständig",n,mm)
    ok(all(M[h+"_1"]["t"]>=M[h+"_5"]["t"]-8 for h in HAEUSER),"spätere Stufen sind nicht kleiner",{h:(M[h+"_1"]["t"],M[h+"_5"]["t"]) for h in HAEUSER})

    # 2) Laternen: eine auf Stufe 1, zwei ab Stufe 3, Höhen neu gemessen
    print("Schritt 2",flush=True)
    F=g.evaluate("import('/dorf.js').then(m=>({f:m.FEUER.koenig,h:Object.fromEntries(%s.map(n=>[n,m.hoeheVon(1,n)]))}))"%json.dumps(NAMEN));ok(set(NAMEN)<=set(F["f"]),set(NAMEN)-set(F["f"]))
    for n in NAMEN:
        LI=F["f"][n];ok(len(LI)==(1 if n.endswith("1") else 2),n,LI);ok(all(len(q)==3 and 25<abs(q[0])<95 and -45<q[1]<5 for q in LI),"Laterne am Rand der Platte",n,LI);ok(40<=F["h"][n]<=165,"Höhe",n,F["h"][n])

    # 3) Das ausgebaute Dorf im Aussehen des Königreichs, Handy, Laptop und Nacht
    print("Schritt 3",flush=True);g.context.close()
    for nm,kw,zt in (("handy",dict(HAND),"2027-07-05T10:10:00"),("laptop",dict(w=1300,h=900,dpr=2),"2027-07-05T10:10:00"),("nacht",dict(HAND),"2027-07-05T23:40:00")):
        g=seite(zt,**kw);g.wait_for_timeout(2500);weg(g);H=haus(g);W=[h for h,v in H.items() if v and "/koenig/" in v and "bauplatz" not in v];print(nm,H);ok(len(W)>=8,H);ok(all(H[h].startswith("img/koenig/"+h+"_") and H[h].endswith(BZ) for h in W),H);ok(lichter(g)>=len(W),"Lichter",lichter(g),len(W));ok(breit(g),"Rand")
        mitte(g,"#village");g.wait_for_timeout(700);g.locator("#village").screenshot(path=O+"v125_dorf_%s.png"%nm)
        if nm=="handy":
            # 4) Tiere: alle Fassungen laden, die bewegten haben 36 Bilder, die Reitbilder behalten ihre Maße und die Masken passen
            print("Schritt 4",flush=True)
            for t_,m in (("echse",[820,520]),("drachenkind",[718,760])):
                ok(g.evaluate(LADE,"img/tiere/"+t_+".webp"+TZ)==m,t_)
                for s_ in ("","_s2","_s3"):
                    a_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_i.webp"+TZ);c_=g.evaluate(LADE,"img/tiere/"+t_+s_+"_s.webp"+TZ);ok(a_==c_ and max(a_)==360,t_,s_,a_,c_)
                    ok(g.evaluate("u=>fetch(u).then(r=>r.arrayBuffer()).then(b=>{const s=new TextDecoder('latin1').decode(b);return s.split('ANMF').length-1})","img/tiere/"+t_+s_+"_i.webp"+TZ)>=30,"bewegt",t_,s_)
            for n,m in {"wild":[1100,814],"koenig":None,"masch":None,"neon":None,"schatten":None,"blut":None,"geist":None}.items():
                a_=g.evaluate(LADE,"img/held/"+n+"_echse.webp"+HZ);ok((m is None or a_==m) and a_[0]>=1000,n,a_)
                for z in "ku":l=g.evaluate(LADE,"img/held/"+n+"_echse_"+z+".webp"+HZ);ok(abs(l[0]*2-a_[0])<=2 and abs(l[1]*2-a_[1])<=2,n,z,l,a_)
            ok(g.locator("img[src*='img/tiere/drachenkind'][src*='"+TZ+"']").count()>=1,"Drachenkind ist zu sehen");alt=g.evaluate("z=>[...document.querySelectorAll('img[src*=\"img/tiere/\"]')].map(i=>i.getAttribute('src')).filter(u=>!u.endsWith(z))",TZ);ok(not alt,"überall der neue Bildzähler der Tiere",alt)
        g.context.close()
    print("errs",errs);ok(not errs,errs);b.close();print("V125 OK")
'''+"''')\n"
exec(src)
