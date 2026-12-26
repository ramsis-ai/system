# v106: verständlicher Monatsboss (neue Regeln, Nägelkauen leichter) und Vorschau der Belohnungen. python boss2.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth");setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data());zu=lambda g:g.evaluate("document.querySelector('#dlg').classList.remove('on')");hin=lambda g,s:(g.evaluate("s=>document.querySelector(s).scrollIntoView()",s),g.wait_for_timeout(500))
    W=[]
    def a(x):x["ibosses"]=[];x["evClaim"]={};x["inv"].update({"skins":[],"pets":[],"extras":[],"seelen":0});x["profile"]=[]
    setz(a);g=seite("2027-01-03T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);hin(g,"#iboss");T=g.inner_text("#ibBody");ok("nicht mit Knöpfen" in T and "jeder aktive Tag" in T,T);g.screenshot(path=O+"b_wahl.png")
    tu(g,"#ibBody .ibs [data-go]");d=data();B=d["ibosses"][-1];print("Boss",B["name"],B["hp"],B.get("v"));ok(B.get("v")==2 or B["kind"]=="gewicht",B)
    def par(x):x["ibosses"]=[{"id":"b1","month":"2027-01","name":"Der Parfumeur","ic":"🧪","type":"Parfum","act":"Parfum-Session (riechen, lernen, vergleichen)","hp":24,"xp":15,"kind":"log","v":2,"area":"frei"}];x["actions"]=[y for y in x["actions"] if y["type"]!="Parfum"]+[{"name":"Parfum-Session (riechen, lernen, vergleichen)","skill":"Geist","type":"Parfum","xp":15,"gold":0,"hint":"","custom":True}]
    setz(par);g.context.close();g=seite("2027-01-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);T=g.inner_text("#ibBody");ok("24 / 24 Leben" in T and "So triffst du ihn" in T and "Das bekommst du" in T and "Boss-Figur" in T and "Samurai-Haori" in T,T);tu(g,"[data-ibact]");T=g.inner_text("#ibBody");ok("21 / 24 Leben" in T and "bisher 1-mal" in T and "Deine Treffer (1)" in T,T);hin(g,"#iboss");g.screenshot(path=O+"b_kampf.png");hin(g,"#ibBody .ibh");g.screenshot(path=O+"b_kampf2.png");ok(breit(g))
    n=g.locator("#ibBody [data-lohn]").count();ok(n>=4,n)
    for i in range(1,n+1):tu(g,f"#ibBody .ibbeute .lkz:nth-child({i}) [data-lohn]");g.wait_for_timeout(700);ok(not g.evaluate("/undefined|NaN/.test(document.querySelector('#dlgB').innerHTML)"));g.screenshot(path=O+f"b_v{i}.png");ok(breit(g));zu(g)
    g.context.close()
    def nag(x):
        x["ibosses"]=[{"id":"b2","month":"2027-01","name":"Der Nägelgeist","ic":"✋","type":"Naegelfrei","act":"Tag ohne Nägelkauen","hp":30,"xp":15,"kind":"log","v":2,"area":"diszi"}];x["log"]+=[{"id":f"k{i}","d":"2027-01-%02d"%(5+i//4),"a":"Kau-Impuls abgefangen","n":1} for i in range(8)]+[{"id":"t1","d":"2027-01-06","a":"Tag ohne Nägelkauen","n":1}]
    setz(nag);g=seite("2027-01-10T10:00:00",**HAND);g.wait_for_timeout(2500);weg(g);T=g.inner_text("#ibBody");ok("21 / 30 Leben" in T and "Tagesabschnitt ohne Kauen" in T and g.locator("[data-ibact]").count()==3,T);tu(g,".ibr li:nth-child(2) [data-ibact]");ok("20 / 30 Leben" in g.inner_text("#ibBody"));hin(g,"#ibBody .ibh");g.screenshot(path=O+"b_nagel.png");g.context.close()
    # Alle Arten der Vorschau
    g=seite("2027-01-10T10:00:00",**HAND);g.on("console",lambda m:W.append(m.text) if m.type=="warning" else None);g.wait_for_timeout(2500);weg(g)
    for i,l in enumerate([{"tier":"e_geist"},{"skin":"Umhang: Mondsilber"},{"skin":"Aura: Sternenstaub"},{"extra":"s:mondlampen"},{"extra":"k:kirsche"},{"extra":"b:runa"},{"box":1},{"essenz":60},{"seelen":3},{"titel":"Der Beharrliche"},{"tier":"e_adler"},{"skin":"Waffe: Mondklinge","titel":"Test"}]):
        g.evaluate("l=>{const b=document.createElement('button');b.dataset.lohn=JSON.stringify(l);document.body.append(b);b.click();b.remove()}",l);g.wait_for_timeout(900);ok(g.locator("#dlgB .lv").count()==1,l,g.inner_text("#dlgB")[:200],W[-3:]);ok(not g.evaluate("/undefined|NaN/.test(document.querySelector('#dlgB').innerHTML)"),l);g.screenshot(path=O+f"l_{i:02d}.png")
    g.context.close();print("errs",errs);assert not errs;b.close();print("BOSS2 OK")
'''+"''')\n"
exec(src)
