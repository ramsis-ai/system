# v106: Schalter für Reittier und Begleiter im Charakterfenster. python schalter.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900));setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    def a(x):x["inv"].update({"pets":["m_echse","p_ei"]});x["equip"]={"umhang":"","waffe":"","aura":"","pet":"p_ei","mount":"m_echse","ruest":"0"}
    setz(a);g=seite("2027-01-05T10:00:00",**HAND);g.wait_for_timeout(2500);g.add_style_tag(content="#awake,#heute,#cele,#dlg{display:none!important}");B=lambda n:(g.evaluate("document.querySelector('#chrBox').scrollIntoView()"),g.wait_for_timeout(500),g.screenshot(path=O+n))
    ok(g.locator(".held3d.reitet .pet3").count()==1);B("c_1.png");tu(g,"[data-zeig='zmount:n']");ok(g.locator(".held3d.mittier").count()==1 and g.locator(".held3d.reitet").count()==0);B("c_2.png");tu(g,"[data-zeig='zpet:0']");ok(g.locator(".pet3").count()==0);B("c_3.png");tu(g,"[data-zeig='zmount:0']");ok(g.locator(".h3-tier").count()==0);B("c_4.png");ok(data()["equip"]["zmount"]=="0" and data()["equip"]["zpet"]=="0");tu(g,"[data-zeig='zmount:']");ok(g.locator(".held3d.reitet").count()==1);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    print("errs",errs);assert not errs;b.close();print("CHAR OK")
'''+"''')\n"
exec(src)
