# v123 (Ramsis 30.12.2026): Die Wildnis im neuen Look. Alle 15 Gebäude in allen Stufen neu, dazu Bauplatz, Fackeln als Nachtlichter und neue Höhen.
# Außerdem: Knopf „Nach oben“ am Seitenende und eine Überschrift über der Rüstkammer. python v123.py (nutzt zeitalter.py, erfundene Daten)
# Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter. Eine eigene Variable st hat hier einmal die Testdaten abgehängt, alle Stufen standen dann auf 1.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    mitte=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView({block:'center'})",s),g.wait_for_timeout(500))
    haus=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#village .g3[data-id]')].map(e=>[e.dataset.id,[...e.querySelectorAll('.bd image:not(.hof)')].map(i=>i.getAttribute('href')).join(' ')]))")
    lichter=lambda g:g.evaluate("document.querySelectorAll('#village circle.flick').length")
    breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    HAEUSER="rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder".split();STUFEN=lambda h:[1,3,4] if h in ("akad","wunder") else [1,2,3,4]
    NAMEN=[h+"_"+str(s) for h in HAEUSER for s in STUFEN(h)]
    NR=open("/home/claude/system/version.txt").read().strip()
    BZ="?b="+open("/home/claude/system/dorf.js",encoding="utf-8").read().split("}/${name}.webp?b=")[1].split("`")[0]  # Bildzähler der Gebäude, darf steigen
    BAU="img/wild/bauplatz_1.webp"+BZ;stufen=lambda g:g.evaluate("Object.fromEntries([...document.querySelectorAll('#bcards .bc')].map(e=>[e.dataset.id,+((e.querySelector('.s').textContent.match(/Stufe (\\d+)/)||[0,0])[1])]).filter(x=>x[1]))")
    def start(x):
        x["inv"]={"essenz":40,"seelen":7,"titles":["Der Sammler"],"skins":["Umhang: Purpurnacht"],"deko":["Deko: Laterne"],"rewards":[],"pets":["p_ei"],"extras":[]};x["evClaim"]={};x["buys"]=[]
        x["equip"]={**x.get("equip",{}),"ruest":"","umhang":"Umhang: Purpurnacht","pet":"p_ei"};x["dorf"]={"s":{},"k":{},"w":{}};x["coc"]={"accts":[]}
        x["log"]=[e for e in x["log"] if e["d"]<"2027"]+[{"id":"a%d"%i,"d":"2027-%02d-%02d"%(1+i%6,1+i%28),"a":["Lernblock (30 Min)","Krafttraining","Tagesplanung gemacht","Vortrag geübt + aufgenommen","Lernblock (30 Min)","Ausdauertraining"][i%6],"n":1} for i in range(1400)]
    setz(start)

    # 1) Die Version steht unten, der Knopf „Nach oben“ bringt die Seite an den Anfang
    print("Schritt 1",flush=True)
    g=seite("2027-07-05T10:00:00");g.wait_for_timeout(1500);weg(g);ok(g.inner_text("#ver")=="Version "+NR,g.inner_text("#ver"));ok(g.locator("#nachOben").count()==1 and "Nach oben" in g.inner_text("#nachOben"),"Knopf")
    ok(g.evaluate("(a=>a.compareDocumentPosition(document.querySelector('#nachOben'))&4)(document.querySelector('#ver'))")==4,"der Knopf steht unter der Version")
    g.evaluate("scrollTo(0,document.documentElement.scrollHeight)");g.wait_for_timeout(500);tief=g.evaluate("scrollY");ok(tief>2000,"die Seite ist lang",tief);g.locator("#nachOben").click();g.wait_for_timeout(2500);ok(g.evaluate("scrollY")==0,g.evaluate("scrollY"))
    g.emulate_media(reduced_motion="reduce");g.evaluate("scrollTo(0,document.documentElement.scrollHeight)");g.wait_for_timeout(300);g.locator("#nachOben").click();g.wait_for_timeout(300);ok(g.evaluate("scrollY")==0,"ohne Bewegung sofort oben");g.emulate_media(reduced_motion="no-preference")

    # 2) Alle Bilder der Wildnis sind da, in beiden Größen, der Bauplatz auch. Jedes hat einen durchsichtigen Rand und steht auf dem Standplatz
    print("Schritt 2",flush=True)
    M=g.evaluate("""async N=>{const L=u=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=u});const aus={};
      for(const n of N){const a=await L('img/wild/'+n+'.webp?b=4'),b=n.startsWith('bauplatz')?null:await L('img/wild/hd/'+n+'.webp?b=4');if(!a){aus[n]=null;continue}
        const c=document.createElement('canvas');c.width=c.height=480;const x=c.getContext('2d');x.drawImage(a,0,0);const d=x.getImageData(0,0,480,480).data,al=(u,v)=>d[(v*480+u)*4+3];
        let l=480,r=0,t=480,u=0;for(let v=0;v<480;v+=2)for(let w=0;w<480;w+=2)if(al(w,v)>190){if(w<l)l=w;if(w>r)r=w;if(v<t)t=v;if(v>u)u=v}
        aus[n]={w:a.naturalWidth,h:a.naturalHeight,hd:b?b.naturalWidth:0,ecke:al(3,3)+al(476,3)+al(3,476)+al(476,476),l,r,t,u}}
      return aus}""",NAMEN+["bauplatz_1"])
    ok(all(M[n] for n in M),[n for n in M if not M[n]]);ok(all(mm["w"]==480 and mm["h"]==480 and mm["ecke"]==0 for mm in M.values()),"Kachel 480 mit durchsichtigen Ecken");ok(all(M[n]["hd"]==960 for n in NAMEN),"große Fassung 960")
    for n in NAMEN:
        mm=M[n];fest=n.startswith("festung");mitte_x=(mm["l"]+mm["r"])/2;ok(abs(mitte_x-240)<46,"steht mittig",n,mitte_x);ok(mm["t"]>=2,"oben nichts abgeschnitten",n,mm["t"]);ok((430 if fest else 395)<mm["u"]<(462 if fest else 446),"Unterkante der Platte unter dem Standplatz, nicht am Kachelrand",n,mm["u"])
    ok(M["rathaus_1"]["t"]>M["rathaus_4"]["t"] and M["dojo_1"]["t"]>M["dojo_4"]["t"] and M["halle_1"]["t"]>M["halle_4"]["t"],"spätere Stufen sind höher")

    # 3) Nachtlichter: Jedes Gebäudebild der Wildnis hat Fackeln, eine auf Stufe 1 und 2, zwei ab Stufe 3. Die Höhen sind neu gemessen. Die anderen Zeitalter bleiben, wie sie sind
    print("Schritt 3",flush=True)
    F=g.evaluate("import('/dorf.js').then(m=>({f:m.FEUER.wild,h:Object.fromEntries(%s.map(n=>[n,m.hoeheVon(0,n)])),k:m.hoeheVon(1,'rathaus_5'),url:m.bildUrl(0,'rathaus_1'),kf:Object.keys(m.FEUER.koenig||{}).length}))"%json.dumps(NAMEN))
    ok(sorted(F["f"])==sorted(NAMEN),"Lichter für genau die 58 Bilder",set(NAMEN)^set(F["f"]));ok(F["url"]=="img/wild/rathaus_1.webp"+BZ,F["url"]);ok(F["kf"]>0 and F["k"]>0,"Königreich hat Lichter und Höhen",F["kf"],F["k"])
    for n in NAMEN:
        LI=F["f"][n];stufe=int(n[-1]);ok(len(LI)==(1 if stufe<3 else 2),n,LI);ok(all(len(q)==3 and 25<abs(q[0])<95 and -45<q[1]<5 and .5<=q[2]<=1 for q in LI),"Fackel am Rand der Platte",n,LI);ok(40<=F["h"][n]<=160,"Höhe",n,F["h"][n])
    ok(F["h"]["rathaus_4"]>F["h"]["rathaus_1"] and F["h"]["radio_4"]>F["h"]["brunnen_1"],F["h"])

    # 4) Ausgebaut im Juli, alle Gebäude im Aussehen der Wildnis: höchste Stufe, zwei Fackeln je Gebäude
    print("Schritt 4",flush=True)
    g.context.close();ST={h:26 for h in HAEUSER if h not in ("festung","kino")}
    setz(lambda x:(x["ui"].update(geb={"k":2027,"u":8,"s":dict(ST),"uw":0}),x["dorf"].update(a={h:"wild" for h in HAEUSER})))
    g=seite("2027-07-05T10:10:00",**HAND);g.wait_for_timeout(2500);weg(g);H=haus(g);print("ausgebaut",H);print("Stufen",stufen(g));W=[h for h,v in H.items() if v and v!=BAU];ok(len(W)>=10,H);ok(all(H[h].startswith("img/wild/"+h+"_") for h in W),H)
    ok(sum(1 for h in W if H[h].startswith("img/wild/%s_4."%h))>=6,"die ausgebauten Gebäude stehen auf der höchsten Stufe",H);ok(lichter(g)>=len(W)+6,"zwei Fackeln ab Stufe 3",lichter(g),len(W))
    mitte(g,"#village");g.wait_for_timeout(700);g.locator("#village").screenshot(path=O+"v123_dorf_ausgebaut.png")

    # 5) Rüstkammer: Mit zwei Rüstungen steht die Überschrift direkt über der Reihe, mit nur einer gibt es weder Reihe noch Überschrift
    print("Schritt 5",flush=True)
    ok(g.locator(".rkammer").count()==1 and g.locator(".rktitel").count()==1,"Rüstkammer mit Überschrift",g.locator(".rkammer").count(),g.locator(".rktitel").count())
    ok(g.inner_text(".rktitel").startswith("Rüstkammer") and "anzulegen" in g.inner_text(".rktitel"),g.inner_text(".rktitel"));ok(g.evaluate("document.querySelector('.rktitel').nextElementSibling.className")=="rkammer","direkt darüber")
    ok(g.evaluate("(e=>e.getBoundingClientRect().height>10&&getComputedStyle(e).display!=='none')(document.querySelector('.rktitel'))"),"sichtbar");ok(breit(g),"nichts ragt über den Rand");mitte(g,".rktitel");g.wait_for_timeout(500);g.screenshot(path=O+"v123_ruestkammer.png");g.context.close()

    # 6) Saisonstart im Januar: Das Dorf steht in der Wildnis auf Stufe 1, jedes Gebäude zeigt sein neues Bild, alles lädt
    print("Schritt 6",flush=True)
    setz(lambda x:(x.update(log=[e for e in x["log"] if e["d"]<"2027"]),x["ui"].pop("geb",None),x["dorf"].update(a={})))
    for nm,kw,zt in (("handy",dict(HAND),"2027-01-04T10:00:00"),("laptop",dict(w=1300,h=900,dpr=1.5),"2027-01-04T10:00:00"),("nacht",dict(HAND),"2027-01-04T23:30:00")):
        g=seite(zt,**kw);g.wait_for_timeout(2200);weg(g);H=haus(g);print(nm,H);ok(len(H)>=10,H);ok(all((v.startswith("img/wild/"+h+"_") or v==BAU) and v.endswith(".webp"+BZ) for h,v in H.items() if v),H);ok(sum(1 for v in H.values() if v and v!=BAU)>=9,"die meisten Gebäude stehen schon",H)
        ok(g.evaluate("Promise.all([...document.querySelectorAll('#village image')].map(i=>fetch(i.getAttribute('href')).then(r=>r.status)))").count(200)>=len(H),"Bilder laden");ok(breit(g),"nichts ragt über den Rand")
        zahl=lichter(g);stehen=sum(1 for v in H.values() if v and v!=BAU);ok(zahl>=stehen,"jedes stehende Gebäude hat mindestens ein Licht",zahl,stehen)
        ok(g.locator(".rkammer").count()==g.locator(".rktitel").count(),"Überschrift nur zusammen mit der Reihe");mitte(g,"#village");g.wait_for_timeout(700);g.locator("#village").screenshot(path=O+"v123_dorf_%s.png"%nm);g.context.close()

    print("errs",errs);ok(not errs,errs);print("V123 OK");b.close()
'''+"''')\n"
exec(src)
