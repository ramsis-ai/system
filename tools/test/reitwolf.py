# v106: Reiten auf einem Event-Reittier (Schattenwolf). python reitwolf.py (nutzt zeitalter.py) · 28.12.2026: Der Charakter wird vor der Bildprüfung in Sicht geholt, seine Bilder laden erst dann (die Karten der Gebäude sind seit dem Knopf zur Rubrik höher)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a));tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(900));setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    def a(x):x["inv"].update({"pets":["e_wolf","p_ei"]});x["equip"]={"umhang":"","waffe":"","aura":"","pet":"p_ei","mount":"e_wolf","ruest":"0"}
    setz(a);g=seite("2027-02-15T10:00:00",**HAND);g.wait_for_timeout(2500);g.add_style_tag(content="#awake,#heute,#cele,#dlg{display:none!important}");B=lambda n:(g.evaluate("document.querySelector('#chrBox').scrollIntoView()"),g.wait_for_timeout(500),g.screenshot(path=O+n))
    ok(g.locator(".held3d.reitet").count()==1,"reitet nicht");src_=g.evaluate("[...document.querySelectorAll('#chrBox img')].map(i=>i.getAttribute('src')).join(' ')");ok("wild_wolf" in src_,src_);g.locator("#chrBox").scroll_into_view_if_needed();g.wait_for_timeout(700);ok(g.evaluate("[...document.querySelectorAll('#chrBox img')].every(i=>i.complete&&i.naturalWidth>0)"),"Bild fehlt");B("c_wolf.png")
    tu(g,"[data-zeig='zmount:n']");ok(g.locator(".held3d.mittier").count()==1 and g.locator(".held3d.reitet").count()==0);B("c_wolf2.png")
    print("errs",errs);assert not errs;b.close();print("WOLF OK")
'''+"''')\n"
exec(src)
