# Monatsboss in 3D: Auswahl, Kampf, Treffer, Sieg, je Bereich das passende Bild. python boss.py
src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    x=data();x["ibosses"]=[];S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    g=seite("2026-12-25T11:00:00",**HAND);g.evaluate("document.querySelector('#iboss').scrollIntoView()");g.wait_for_timeout(700);g.screenshot(path=O+"b_wahl.png");g.evaluate("document.querySelector('.iball').open=true");g.wait_for_timeout(500);n=g.evaluate("[...document.querySelectorAll('.ibgrid .ibimg')].map(e=>e.getAttribute('src'))");print(sorted(set(n)));assert n;g.locator(".iball").screenshot(path=O+"b_alle.png")
    g.evaluate("document.querySelector('.ibsug [data-go]').click()");g.wait_for_timeout(700);assert g.locator(".ibarena .ibimg").count()==1;g.evaluate("document.querySelector('#iboss').scrollIntoView()");g.wait_for_timeout(400);g.screenshot(path=O+"b_kampf.png")
    if g.locator("[data-ibhit]").count():
        for k in range(8):
            if not g.locator("[data-ibhit]").count():break
            g.evaluate("document.querySelector('[data-ibhit]').click()");g.wait_for_timeout(300 if k==0 else 450)
            if k==0:g.evaluate("document.querySelector('#iboss').scrollIntoView()");g.screenshot(path=O+"b_treffer.png")
        g.evaluate("document.querySelector('#cele').click()");g.wait_for_timeout(500);print("tot",g.locator(".ibarena.dead").count());assert g.locator(".ibarena.dead").count();g.evaluate("document.querySelector('#iboss').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path=O+"b_tot.png")
    assert g.evaluate("document.documentElement.scrollWidth<=innerWidth+1");g.context.close()
    y=data();B=[("koerper","Der Träge Riese"),("studium","A"),("auftritt","B"),("diszi","C"),("finanz","D"),("frei","E")]
    for a,nm in B:
        y["ibosses"]=[{"id":"q"+a,"month":"2026-12","name":"Test "+a,"ic":"⚔️","type":"x","act":"Lernblock (30 Min)","hp":5,"xp":10,"kind":"log","area":a}];S["doc"]["data"]=json.dumps(y);S["ver"]+=1;g=seite("2026-12-25T11:00:00");w=g.evaluate("document.querySelector('.ibarena .ibimg').naturalWidth");assert w==720,(a,w)
        if a=="koerper":g.locator("#iboss").screenshot(path=O+"b_laptop.png")
        g.context.close()
    print("errs",errs);assert not errs;b.close();print("BOSS OK")
'''+"\n''')\n"
exec(src)
