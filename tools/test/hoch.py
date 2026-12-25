# Spätes Dorf: hohe Level, Sprung ins neueste Zeitalter, Umland, Sterne bis Diamant. python hoch.py <Zeitalter-Index> (nutzt zeitalter.py)
import sys
Z=int(sys.argv[1]);src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    g=seite("2026-12-23T11:00:00");x=data();print(karte(g));k=x["ui"]["geb"];neu=k["u"];
    for n in k["s"]:k["s"][n]=min(k["s"][n],Z_*3 if n in("rathaus","oper") else 99)
    k["u"]=Z_-1;S["doc"]["data"]=json.dumps(x);S["ver"]+=1;g.wait_for_timeout(1500);print(g.inner_text("#baseInfo"),"|",pf(g));g.locator("#village").screenshot(path=O+"h_vor.png")
    for z in("rathaus:%d:%d"%(Z_*3,Z_*3+1),"land:%d:%d"%(Z_-1,Z_)):
        g.evaluate("z=>document.querySelector(`#village [data-bau='${z}']`).dispatchEvent(new MouseEvent('click',{bubbles:true}))",z);g.wait_for_selector("#bau.lauf",timeout=20000)
        for i in range(7):g.wait_for_timeout(700);g.screenshot(path=O+"h_%s%d.jpg"%(z.split(":")[0],i),type="jpeg",quality=80)
        g.wait_for_selector("#bau:not(.lauf)",timeout=90000);g.wait_for_timeout(400);g.screenshot(path=O+"h_%s7.jpg"%z.split(":")[0],type="jpeg",quality=80);g.evaluate("document.querySelector('#bauX').click()");g.wait_for_timeout(500)
    x=data();print(x["ui"]["geb"]);assert x["ui"]["geb"]["u"]==Z_;g.locator("#base").screenshot(path=O+"h_base.png");karteOk(g);g.context.close()
    g=seite("2026-12-23T22:00:00");g.locator("#village").screenshot(path=O+"h_nacht.png");g.context.close()
    m=seite("2026-12-23T12:00:00",**HAND);m.evaluate("document.querySelector('#base').scrollIntoView()");m.wait_for_timeout(700);m.screenshot(path=O+"h_handy.png")
    print("errs",errs);assert not errs;b.close();print("HOCH OK")
'''.replace("Z_",str(Z))+"''')\n"
src=src.replace('"n":1,"note":"n%d"%i} for i in range(180)]','"n":%d,"note":"n%%d"%%i} for i in range(180)]'%{3:3,4:4,7:18,8:20}.get(Z,2*Z-4))
exec(src)
