src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    g=seite("2026-12-23T11:00:00",**HAND);g.wait_for_timeout(1200);g.add_style_tag(content="#cele,#awake,#heute{display:none!important}")
    for i,(z,m,p,ex) in enumerate(((0,"m_echse","p_ei",{}),(1,"m_baer","p_eule3",{}),(2,"m_dampf","p_krabbe",{}),(3,"m_bike","p_drohne",{}),(4,"m_panther","p_welpe",{}),(5,"m_blutross","p_fleder",{}),(6,"m_knochen","p_knochen",{}),(7,"m_skorpion","p_phoenix",{}),(8,"m_tiger","p_yeti",{}),(1,"","",{"umhang":"Umhang: Purpurnacht","waffe":"Waffe: Kristallklinge","aura":"Aura: Höllenfeuer"}))):
        g.evaluate("""async([z,m,p,ex])=>{const v=document.querySelector('script[src*=app]').src.split('v=')[1],B=await import('/begleiter.js?v='+v);const b=document.querySelector('#chrBox');b.classList.add('d3');b.innerHTML=B.heldSzene(z,{umhang:'',waffe:'',aura:'',mount:m,pet:p,...ex});b.scrollIntoView();}""",[z,m,p,ex]);g.wait_for_timeout(1500);g.locator("#chrBox").screenshot(path=O+"p_%d.png"%i)
    print("errs",errs);b.close()
'''+"''')\n"
exec(src)
