# v118 (Ramsis 29.12.2026): Punkte 3, 4 und 5 der Ideenliste. Volle Paare im Sammelbuch geben 3 Seelensteine, 12 von 12 Etappen geben den Umhang des Denkmals (bleibt über den Jahreswechsel), das Denkmal steht als Bild in der Ruhmeshalle. python v118.py (nutzt zeitalter.py, erfundene Daten)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900))
    def feiern(g):# alle Feier-Fenster der Reihe nach lesen und schließen
        L=[]
        for _ in range(15):
            if not g.evaluate("document.querySelector('#cele').classList.contains('on')"): break
            L.append(g.evaluate("document.querySelector('#celeT').textContent+' | '+document.querySelector('#celeS').textContent"));g.evaluate("document.querySelector('#cele').click()");g.wait_for_timeout(400)
        return L
    paar=lambda D,j="2027":sorted(k for k in D["ui"].get("seelen",{}) if k.startswith(j+":paar:"))
    HEUTE="2027-03-10";GS="Umhang: Gipfelsturm"
    ziel=lambda j,ic,t,ar,nn:{"id":"g%d"%j,"ic":ic,"title":t,"area":ar,"acts":["Krafttraining"],"target":1,"wk":{},"ms":[{"t":"E%d"%i,"d":"2027-02-01" if i<nn else ""} for i in range(12)]}
    def start(x):
        x["inv"]={"essenz":50,"seelen":0,"titles":[],"skins":["Umhang: Moosgrün"],"deko":[],"rewards":[],"pets":["m_echse"],"extras":[]};x["evClaim"]={}
        x["yg"]={"2027":{"from":"2026-12-21","goals":[ziel(0,"💪","Fit","koerper",11),ziel(1,"📈","Vermögen","finanz",3),ziel(2,"🎤","Auftreten","auftritt",0)]}}
        x["ui"]={**x.get("ui",{}),"seelen":{"2027:g%d:m%d"%(j,i):3 for j,n in ((0,11),(1,3)) for i in range(n)}}
    setz(start)

    # 1) Ein Tier allein ist kein Paar. Das Sammelbuch erklärt die Regel
    g=seite(HEUTE+"T10:00:00",reduced_motion="reduce");weg(g);feiern(g);D=data();s0=D["inv"]["seelen"];ok(paar(D)==[],paar(D));ok("dku" not in D["ui"] and D["inv"]["skins"]==["Umhang: Moosgrün"],D["inv"]["skins"])
    tu(g,'#invTabs [data-fach="pets"]');N=g.inner_text("#invNote");print("Sammelbuch:",N[-130:]);ok("Jedes volle Paar gibt 3 ◆" in N and "Bisher 0 von " in N,N)

    # 2) Begleiter und Reittier desselben Zeitalters: einmal 3 Seelensteine, beim Neuladen nichts doppelt
    setz(lambda x:x["inv"]["pets"].append("p_ei"));g=seite(HEUTE+"T10:05:00",reduced_motion="reduce");weg(g);D=data();ok(paar(D)==["2027:paar:0"] and D["ui"]["seelen"]["2027:paar:0"]==3 and D["inv"]["seelen"]==s0+3,(paar(D),D["inv"]["seelen"],s0))
    tu(g,'#invTabs [data-fach="pets"]');ok("Bisher 1 von " in g.inner_text("#invNote"),g.inner_text("#invNote"))
    g=seite(HEUTE+"T10:10:00",reduced_motion="reduce");weg(g);D=data();ok(D["inv"]["seelen"]==s0+3 and paar(D)==["2027:paar:0"],D["inv"]["seelen"])
    # ein Tier aus einem anderen Zeitalter macht kein zweites Paar
    setz(lambda x:x["inv"]["pets"].append("m_baer"));g=seite(HEUTE+"T10:12:00",reduced_motion="reduce");weg(g);feiern(g);D=data();ok(paar(D)==["2027:paar:0"] and D["inv"]["seelen"]==s0+3,(paar(D),D["inv"]["seelen"]))

    # 3) 11 von 12 Etappen: noch kein Umhang, aber der Hinweis steht da. Unter Rüstung warten alle drei
    T=g.inner_text("#ygsec");ok("12 von 12 geben den Umhang Gipfelsturm" in T and "12 von 12 geben den Umhang Goldlaub" in T and "verdient" not in T,T[-600:])
    tu(g,'#invTabs [data-fach="ruest"]');R=g.inner_text("#invGrid");print("Rüstung:",R.replace("\n"," / ")[:260]);ok(all(n in R for n in ("Gipfelsturm","Goldlaub","Rampenlicht")) and "Berg: 12 von 12 Etappen" in R and g.locator('#invGrid [data-skin="%s"]'%GS).count()==0,R)

    # 4) Die zwölfte Etappe abhaken: Umhang im Inventar, Feier, Hinweis wechselt, nichts doppelt
    tu(g,'[data-ygms="g0:11"]');tu(g,'[data-ygmsdone="g0:11"]');g.wait_for_timeout(900);F=feiern(g);print("Feier:",F);D=data()
    ok(GS in D["inv"]["skins"] and D["inv"]["skins"].count(GS)==1 and list(D["ui"]["dku"])==["2027:gipfel"] and D["ui"]["dku"]["2027:gipfel"]==HEUTE,(D["inv"]["skins"],D["ui"].get("dku")))
    ok(any("Neuer Umhang: Gipfelsturm" in f and "Berg vollendet" in f and "bleibt für immer" in f for f in F),F)
    g=seite(HEUTE+"T10:20:00",reduced_motion="reduce");weg(g);feiern(g);D=data();ok(D["inv"]["skins"].count(GS)==1 and list(D["ui"]["dku"])==["2027:gipfel"],D["inv"]["skins"])
    T=g.inner_text("#ygsec");ok("Umhang Gipfelsturm verdient" in T and "12 von 12 geben den Umhang Goldlaub" in T,T[-600:])
    tu(g,'#invTabs [data-fach="ruest"]');ok(g.locator('#invGrid [data-skin="%s"]'%GS).count()==1 and g.locator('#invGrid [data-skin="%s"].divine'%GS).count()==1 and "Berg: 12 von 12" not in g.inner_text("#invGrid"),g.inner_text("#invGrid"))
    g.locator("#invGrid").scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path=O+"v118_ruestung.png")
    # eine Etappe wieder öffnen nimmt nichts weg
    tu(g,'[data-ygms="g0:11"]');tu(g,'[data-ygmsdone="g0:11"]');feiern(g);D=data();ok(GS in D["inv"]["skins"] and D["yg"]["2027"]["goals"][0]["ms"][11]["d"]=="",D["yg"]["2027"]["goals"][0]["ms"][11])
    tu(g,'[data-ygmsdone="g0:11"]');feiern(g);ok(data()["inv"]["skins"].count(GS)==1)

    # 5) Ruhmeshalle, Siege: das Denkmal als Bild bei den Etappen
    tu(g,"#fleissK [data-ruhm=pfad]");tu(g,'#ruB [data-ruhm="siege"]');B=g.evaluate("[...document.querySelectorAll('#ruB .rudk')].map(i=>[i.getAttribute('src'),i.complete&&i.naturalWidth>0,i.closest('div').textContent])");print("Ruhmeshalle:",B)
    ok(len(B)==3 and all(x[1] for x in B),B);ok(any("img/denk/gipfel_" in x[0] and "Berg · 2027" in x[2] and "Fit" in x[2] for x in B) and any("img/denk/baum_" in x[0] and "Goldbaum · 2027" in x[2] for x in B) and any("img/denk/redner_0" in x[0] for x in B),B)
    g.locator("#ruB .rudk").first.scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path=O+"v118_ruhm.png");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    # Wächter-Sammlung (Punkt 6): alle neun Bosstypen, ohne Sieg nur Umrisse
    W=g.evaluate("[...document.querySelectorAll('#ruB .ruwr figure')].map(f=>[f.querySelector('img').getAttribute('src'),f.querySelector('img').complete&&f.querySelector('img').naturalWidth>0,f.classList.contains('zu'),f.textContent])");print("Wächter:",[w[3] for w in W][:3]);ok(len(W)==9 and all(w[1] and w[2] and "???" in w[3] for w in W),W);ok("Wächter-Sammlung 0 von 9" in g.inner_text("#ruB").replace("\n"," "),g.inner_text("#ruB")[:200])
    g=seite(HEUTE+"T10:30:00",reduced_motion="reduce",**HAND);weg(g);feiern(g);tu(g,"#fleissK [data-ruhm=pfad]");tu(g,'#ruB [data-ruhm="siege"]');ok(g.locator("#ruB .rudk").count()==3 and g.evaluate("document.documentElement.scrollWidth<=innerWidth"));g.locator("#ruB .rudk").first.scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path=O+"v118_ruhm_handy.png")

    # 5b) Ein besiegter Monatsboss steht in Farbe und mit Namen in der Sammlung, die anderen bleiben Umrisse
    def bossweg(x):
        x["ibosses"]=[{"id":"b1","month":"2026-11","name":"Der Kartenmagier","ic":"🃏","type":"Vortrag","act":"Vortrag geübt + aufgenommen","hp":3,"xp":30,"kind":"log"}]
    setz(bossweg);g=seite(HEUTE+"T10:40:00",reduced_motion="reduce");weg(g);feiern(g);tu(g,"#fleissK [data-ruhm=pfad]");tu(g,'#ruB [data-ruhm="siege"]')
    W=g.evaluate("[...document.querySelectorAll('#ruB .ruwr figure')].map(f=>[f.querySelector('img').getAttribute('src'),f.classList.contains('zu'),f.textContent,f.title])");print("Wächter nach Sieg:",[w for w in W if not w[1]]);ok(len(W)==9,W)
    ok(sum(1 for w in W if not w[1])==1 and any((not w[1]) and "gaukler" in w[0] and "Kartengaukler" in w[2] and "1× besiegt" in w[2] and "November 2026" in w[3] for w in W) and sum(1 for w in W if "???" in w[2])==8,W,g.inner_text("#ruB")[:400])
    ok("Wächter-Sammlung 1 von 9" in g.inner_text("#ruB").replace("\n"," "));g.locator("#ruB .ruwr").scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path=O+"v118_waechter.png")
    g=seite(HEUTE+"T10:45:00",reduced_motion="reduce",**HAND);weg(g);feiern(g);tu(g,"#fleissK [data-ruhm=pfad]");tu(g,'#ruB [data-ruhm="siege"]');ok(g.locator("#ruB .ruwr figure").count()==9 and g.evaluate("document.documentElement.scrollWidth<=innerWidth"));g.locator("#ruB .ruwr").scroll_into_view_if_needed();g.wait_for_timeout(400);g.screenshot(path=O+"v118_waechter_handy.png")

    # 6) Jahreswechsel: Vor dem Packen zählt kein Paar für das neue Jahr. Der Umhang bleibt, auch angelegt, alles andere wandert ins Archiv
    setz(lambda x:x["equip"].update(umhang=GS));g=seite("2028-01-02T10:00:00",aw=False,reduced_motion="reduce");D=data()
    ok("2027" not in D["ui"]["truhe"] and paar(D,"2028")==[] and "p_ei" in D["inv"]["pets"],(list(D["ui"]["truhe"]),paar(D,"2028")))
    ok(g.evaluate("document.querySelector('#awake').classList.contains('on')"),"Erwachen-Fenster fehlt");g.evaluate("document.querySelector('[data-relic]')?.click();document.querySelector('#awOk').click()");g.wait_for_timeout(1800);D=data();T=D["ui"]["truhe"]["2027"]
    ok(D["inv"]["skins"]==[GS] and D["equip"]["umhang"]==GS and T["skins"]==["Umhang: Moosgrün"] and T["equip"]["umhang"]=="" and D["inv"]["pets"]==[] and "p_ei" in T["pets"] and "m_echse" in T["pets"],(D["inv"],D["equip"],T))
    ok(paar(D,"2028")==[] and D["inv"]["seelen"]==0 and T["seelen"]>=s0+3,(paar(D,"2028"),D["inv"]["seelen"],T["seelen"]))
    g=seite("2028-01-02T10:10:00",reduced_motion="reduce");weg(g);feiern(g);D=data();ok(D["inv"]["skins"]==[GS] and D["equip"]["umhang"]==GS and paar(D,"2028")==[] and list(D["ui"]["dku"])==["2027:gipfel"],(D["inv"]["skins"],D["equip"],D["ui"]["dku"]))
    # im neuen Jahr neu gekauft: das Paar zählt wieder
    setz(lambda x:x["inv"].update(pets=["p_ei","m_echse"]));g=seite("2028-01-03T10:00:00",reduced_motion="reduce");weg(g);D=data();ok(paar(D,"2028")==["2028:paar:0"] and D["inv"]["seelen"]==3,(paar(D,"2028"),D["inv"]["seelen"]))

    print("errs",errs);ok(not errs,errs);print("V118 OK");b.close()
'''+"''')\n"
exec(src)
