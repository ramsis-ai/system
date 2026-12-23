# Tiefe der Bewohner: vor einem Gebäude sichtbar, dahinter verdeckt. python tiefe.py
src=open('/home/claude/t/e2e.py').read();pre=src[:src.index('    fr=mk(True)')].replace('S={"doc":{"data":json.dumps(mk(False))','''D0=mk(True);D0["inv"]={"essenz":5,"pets":["p_wolf"],"deko":["Deko: Blumenbeet","Deko: Laterne","Deko: Blumenbeet","Deko: Kirschbaum"]};D0["equip"]={"pet":"p_wolf"};D0["ui"]={"dorf":{"k":0,"a":0,"st":{i:4 for i in("rathaus bib oper halle arena dojo schatz farm brunnen bank radio kino festung".split())}}}
S={"doc":{"data":json.dumps(D0)''')
exec(pre+'''
    g=dev();g.set_viewport_size({"width":1300,"height":1000});g.evaluate("document.querySelector('#base').scrollIntoView()");g.wait_for_timeout(1200)
    P="""()=>{const k=[...document.querySelector('#v3a').children],y=e=>e.dataset.y!==undefined?+e.dataset.y:+e.getAttribute('transform').match(/ ([-\\\\d.]+)\\\\)/)[1];let f=0,w=0;k.forEach((e,i)=>{if(!e.matches('.wk'))return;w++;k.forEach((o,j)=>{if(o.matches('.wk'))return;if(j<i&&y(o)>y(e)+2||j>i&&y(o)<y(e)-2)f++})});return [k.length,w,f]}"""
    X=[]
    for i in range(12):
        r=g.evaluate(P);assert r[1]==9 and r[2]==0,r;X.append(g.evaluate("document.querySelector('.wk').getAttribute('transform')"));g.wait_for_timeout(700)
    print(r,X[0],X[-1]);assert len(set(X))>8
    for i in range(3):g.locator("#village").screenshot(path="/home/claude/t/tf%d.png"%i);g.wait_for_timeout(4000)
    print("errs",errs);assert not errs;b.close();print("TIEFE OK")
''')
