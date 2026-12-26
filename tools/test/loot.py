src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    x=data();x["yg"]={"2027":{"from":"2026-12-21","goals":[{"id":"g1","ic":"💪","title":"Fit und gesund","area":"koerper","acts":["Krafttraining"],"target":3,"and":[{"acts":["Dehnen (10 Min)"],"target":2},{"acts":["Lernblock (30 Min)"],"target":1}],"wk":{},"ms":[{"t":"Etappe %d"%i,"d":"2027-01-30" if i==0 else ""} for i in range(12)]}]}};x["boxes"]=[]
    x["log"]+=[{"id":"z%d%d"%(w,i),"d":d,"a":a,"n":1} for w,(tage,joker) in enumerate((("04 05 06 07",0),("11 12 13 14",1),("18 19 20 21",0),("25 26 27 28",0))) for i,t in enumerate(tage.split()) for d in ["2027-01-"+t] for a in (["Krafttraining","Dehnen (10 Min)"]+([] if joker else ["Lernblock (30 Min)"]))]
    S["doc"]["data"]=json.dumps(x);S["ver"]+=1
    g=seite("2027-02-03T10:00:00",**HAND);g.wait_for_timeout(1200);g.evaluate("['#heute','#awake','#cele'].forEach(i=>document.querySelector(i)&&document.querySelector(i).classList.remove('on'))")
    g.add_style_tag(content="#cele,#awake,#heute{display:none!important}");g.evaluate("document.querySelector('#ygsec').scrollIntoView()");g.wait_for_timeout(900);g.evaluate("['#heute','#awake','#cele'].forEach(i=>document.querySelector(i)&&document.querySelector(i).classList.remove('on'))");g.wait_for_timeout(300);g.screenshot(path=O+"l_ziele.png")
    g.evaluate("document.querySelector('#boxBtn').click()");g.wait_for_timeout(600);g.evaluate("document.querySelector('#chest').click()");g.wait_for_timeout(6500);g.screenshot(path=O+"l_karten.png");print("errs",errs);b.close()
'''+"''')\n"
exec(src)
