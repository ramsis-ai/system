# Charakterfenster in 3D: Stufen, Färbung, Rückfall ohne Bild, Reiten zeigt die Zeichnung. python held.py
src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    for nm,kw in(("handy",HAND),("laptop",{})):
        g=seite("2026-12-25T11:00:00",**kw);assert g.locator("#chrBox .held3d img").count()==1;g.evaluate("document.querySelector('#hq').scrollIntoView()");g.wait_for_timeout(900);g.screenshot(path=O+"hd_"+nm+".png")
        assert g.evaluate("document.querySelector('#chrBox .held3d img').naturalWidth")>0;assert g.evaluate("document.documentElement.scrollWidth<=innerWidth+1")
        if nm=="handy":
            n=g.evaluate("""async()=>{const m=await import('/char.js?v=105');const W=document.createElement('div');W.id='probe';W.style='position:fixed;inset:0;z-index:99999;background:#050b18;display:grid;grid-template-columns:repeat(3,1fr);gap:4px;overflow:auto';const F=[[2,{}],[6,{umhang:'Umhang: Purpurnacht'}],[6,{umhang:'Umhang: Königsrot',waffe:'Waffe: Kristallklinge'}],[16,{umhang:'Charakter-Skin: Schattenmantel',aura:'Aura: Eisblau'}],[16,{umhang:'Umhang: Purpurnacht',aura:'Aura: Höllenfeuer',waffe:'Waffe: Schattendolche'}],[12,{umhang:'Umhang: Test'}]];W.innerHTML=F.map(([l,e])=>'<div>'+m.heldBild(l,e)+'</div>').join('');document.body.append(W);await new Promise(z=>setTimeout(z,1500));return W.querySelectorAll('.held3d').length}""");assert n==6;g.screenshot(path=O+"hd_farben.png");g.evaluate("document.getElementById('probe').remove()")
            g.evaluate("document.querySelector('#chrBox .held3d img').src='/img/held/fehlt.webp'");g.wait_for_timeout(600);assert g.locator("#chrBox svg").count()>=1;errs[:]=[e for e in errs if "fehlt" not in str(e)]
        g.context.close()
    x=data();x["equip"]={"mount":"m_wolf"};x.setdefault("inv",{}).setdefault("pets",[]).append("m_wolf");S["doc"]["data"]=json.dumps(x);S["ver"]+=1;g=seite("2026-12-25T11:00:00");assert not g.locator("#chrBox .held3d").count() and g.locator("#chrBox .riding").count();g.context.close()
    print("errs",errs);assert not errs;b.close();print("HELD OK")
'''+"\n''')\n"
exec(src)
