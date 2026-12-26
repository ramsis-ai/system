# Ansicht in Tablet-Größe (820 x 1180): python tablet_bild.py  (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    def a(x):x["inv"].update({"pets":["m_echse","p_ei"]});x["equip"]={"umhang":"","waffe":"","aura":"","pet":"p_ei","mount":"m_echse","ruest":"0"}
    setz(a);g=seite("2027-01-05T10:00:00",w=820,h=1180,dpr=1.25,is_mobile=True,has_touch=True);g.wait_for_timeout(2500);g.add_style_tag(content="#awake,#heute,#cele,#dlg{display:none!important}");g.wait_for_timeout(400)
    H=g.evaluate("document.documentElement.scrollHeight");print("Höhe",H,"Breite",g.evaluate("document.documentElement.scrollWidth"))
    for i,y in enumerate(range(0,min(H,1180*9),1180)):
        g.evaluate("y=>window.scrollTo(0,y)",y);g.wait_for_timeout(500);g.screenshot(path=O+"tab_%d.png"%i)
    print("errs",errs);b.close();print("TAB OK")
'''+"''')\n"
exec(src)
