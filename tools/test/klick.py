import sys
R=sys.argv[1];src=open('/home/claude/t/zeitalter.py').read();i=src.index('    # 1) heute');src=src[:i]+r'''
    for nm,kw in(("handy",HAND),("laptop",{})):
        g=seite("2026-12-25T01:10:00",**kw);print(nm,json.dumps(data()["ui"].get("geb")));g.evaluate("document.querySelector('#base').scrollIntoView()");g.wait_for_timeout(700);g.screenshot(path=O+"kl_"+nm+".png")
        print(g.evaluate("[...document.querySelectorAll('#village .g3')].map(e=>[e.dataset.id,e.getAttribute('class'),e.dataset.bau||'',e.querySelector('image')?.getAttribute('href')].join(' '))"))
        for id in("rathaus","bib","oper","radio","kino","festung","bank"):
            r=g.evaluate("""async id=>{const e=document.querySelector(`#village .g3[data-id=${id}]`);if(!e)return 'FEHLT';document.querySelector('#base').scrollIntoView();await new Promise(z=>setTimeout(z,300));const y0=scrollY;const b=e.getBoundingClientRect(),x=b.x+b.width/2,y=b.y+b.height*.55;const h=document.elementFromPoint(x,y);(h||e).dispatchEvent(new MouseEvent('click',{bubbles:true,clientX:x,clientY:y}));await new Promise(z=>setTimeout(z,1500));const c=document.getElementById('bc-'+id);return [id,h&&(h.closest('.g3')||{}).dataset?.id,'scroll',Math.round(y0),Math.round(scrollY),c?Math.round(c.getBoundingClientRect().top):null,innerHeight]}""",id);print(r)
        g.context.close()
    print('errs',errs);b.close()
'''+"\n''')\n"
exec(src.replace('/home/claude/system',R))
