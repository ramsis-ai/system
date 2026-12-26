# Dorf in jedem Zeitalter mit Denkmälern ansehen: python dorfz.py <index,index…>
import sys
ZS=[int(z) for z in sys.argv[1].split(",")];src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    for Zz in ZS:
        g=seite("2026-12-23T11:00:00");x=data();k=x["ui"]["geb"];k["u"]=Zz
        x["yg"]={"2027":{"from":"2026-12-21","goals":[{"id":"g%d"%j,"ic":ic,"title":t,"area":ar,"acts":["Lernblock"],"target":1,"wk":{},"ms":[{"t":"E%d"%i,"d":"2026-12-22" if i<nn else ""} for i in range(12)]} for j,(ic,t,ar,nn) in enumerate((("💪","Fit","koerper",6),("📈","Vermögen","finanz",9),("🎤","Auftreten","netz",12)))]}}
        x["ui"]["denk"]={"2027":{"g0":6,"g1":9,"g2":12}};x.setdefault("inv",{})["deko"]=["Deko: Laterne","Deko: Kirschbaum","Deko: Blumenbeet","Deko: Banner","Deko: Jäger-Statue"]
        S["doc"]["data"]=json.dumps(x);S["ver"]+=1;g.wait_for_timeout(1800)
        g.evaluate("document.querySelector('#heute')&&document.querySelector('#heute').classList.remove('on')");g.locator("#village").screenshot(path=O+"z_%d.png"%Zz);print(Zz,g.locator("#village .dkm image").count());g.context.close()
    print("errs",errs);b.close()
'''+"''')\n"
exec(src)
