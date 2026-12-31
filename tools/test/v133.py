# v133 (Ramsis 31.12.2026): Seite „Rückblick“ im neuen Layout: Stand je Zeitraum, Fenster, Nachlesen, Suche, Abschließen, Laptop.
# python v133.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    import json
    weg=lambda g:(g.add_style_tag(content="#awake,#heute,#cele{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    geh=lambda g,r,s="":(g.evaluate("([r,s])=>"+M+".then(m=>m.geh(r,s))",[r,s]),g.wait_for_timeout(350))
    tipp=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(450))
    wo=lambda g:g.evaluate("document.documentElement.dataset.rmseite||''")
    zeile=lambda g,zu:g.evaluate("z=>{const b=[...document.querySelectorAll('#rmRb .rm-rr')].find(e=>(e.dataset.alltag||'').startsWith(z));return b?[b.dataset.alltag,(b.querySelector('em')||{textContent:''}).textContent,b.querySelector('small').textContent]:null}",zu)
    def auf(g):
        r=g.evaluate("(()=>{const d=document.querySelector('#dlg');return d.classList.contains('on')?d.textContent.replace(/\\s+/g,' ').slice(0,90):''})()");g.evaluate("document.querySelector('#dlg').classList.remove('on')");g.wait_for_timeout(150);return r
    def rb(x): x["rb"]={"2026-12-21":{"at":"2026-12-27"},"M2026-11":{"at":"2026-12-01"},"S2026-11":{"at":"2026-12-02"}};x["plans"]={}
    setz(rb);vor=json.dumps(data()["rb"],sort_keys=True)
    # 1) Handy, Mittwoch 06.01.: letzte Woche, Dezember und System-Check sind offen, Fertiges steht zum Nachlesen da
    g=seite("2027-01-06T19:00:00",**HAND);weg(g)
    ok(g.evaluate("getComputedStyle(document.querySelector('#rmRb')).display")=="none","im alten Layout unsichtbar")
    tipp(g,"#layNeu");ok(g.evaluate("getComputedStyle(document.querySelector('#rmRb')).display")=="none","im Dorf unsichtbar")
    geh(g,"heute");ok("Rückblick" in g.inner_text("#rmTabs"),g.inner_text("#rmTabs"));tipp(g,"#rmTabs [data-rmgeh='heute:rueck']");ok(wo(g)=="heute-rueck",wo(g))
    w,m,c,t=[zeile(g,z) for z in("woche:2026-12-28","monat:2026-12","check:2026-12","abend:")];print(w,m,c,t)
    ok(w and w[1]=="Offen" and "28.12." in w[2] and "03.01." in w[2],w);ok(m and m[1]=="Offen" and "Dez 2026" in m[2],m);ok(c and c[1]=="Offen",c);ok(t and t[1]=="Offen",t)
    ok(g.evaluate("document.querySelectorAll('.rm-ra .rm-rr').length")==3,"drei abgeschlossene");ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"kein Überstand")
    R=g.evaluate("[...document.querySelectorAll('#rmTabs button')].map(b=>[b.textContent,Math.round(b.getBoundingClientRect().right),b.offsetHeight])");ok(len(R)==4 and all(r[1]<=390-8 and r[2]>=36 for r in R),"alle vier Reiter ganz sichtbar",R)
    ok(g.evaluate("[...document.querySelectorAll('#rmRb .rm-rr')].every(b=>b.offsetHeight>=44)"),"groß genug zum Tippen")
    g.add_style_tag(content="#toast{visibility:hidden!important}");g.screenshot(path=O+"v133_handy.png");print("Schritt 1")
    # 2) Jeder Knopf öffnet sein Fenster, Nachlesen öffnet den richtigen Zeitraum, das Ansehen ändert keine Daten
    for z,s in(("abend:","Tagesabschluss"),("woche:2026-12-28","28.12. bis 03.01."),("monat:2026-12","Dez 2026"),("check:2026-12","System-Check"),("tb:","Tagebuch"),("stolz:","Stolz"),("woche:2026-12-21","21.12. bis 27.12."),("monat:2026-11","Nov 2026"),("check:2026-11","System-Check")):
        tipp(g,"#rmRb [data-alltag='%s']"%z);a=auf(g);ok(s in a,z,a)
    tipp(g,"#rmRb [data-ruhm=du]");ok(g.evaluate("document.querySelector('#ruhm').getClientRects().length>0"),"Ruhmeshalle");g.keyboard.press("Escape");g.wait_for_timeout(300)
    ok(json.dumps(data()["rb"],sort_keys=True)==vor,"Ansehen ändert nichts");print("Schritt 2")
    # 3) Die Suche führt hierher
    for q in("wochenrück","monatsrück","tagesabschluss","system-check","tagebuch"):
        geh(g,"menu");g.fill("#rmSuch",q);g.wait_for_timeout(250);F=g.evaluate("[...document.querySelectorAll('#rmFund [data-rmgeh]')].map(e=>e.dataset.rmgeh)");ok("heute:rueck" in F,q,F)
    g.context.close();print("Schritt 3")
    # 4) Abschließen macht aus Offen Erledigt, ohne neu zu laden
    g=seite("2027-01-06T19:00:00",**HAND);weg(g);tipp(g,"#layNeu");geh(g,"heute","rueck");tipp(g,"#rmRb [data-alltag='woche:2026-12-28']");g.fill("#rb_a","Erfundene Notiz");g.evaluate("[...document.querySelectorAll('#dlg button[type=submit]')].find(b=>/abschließen/.test(b.textContent)).click()");g.wait_for_timeout(900);g.evaluate("document.querySelector('#dlg').classList.remove('on')")
    w=zeile(g,"woche:2026-12-28");ok("Erledigt" in w[1],w);ok(g.evaluate("document.querySelectorAll('.rm-ra .rm-rr').length")==4,"steht bei den abgeschlossenen");g.context.close();print("Schritt 4")
    # 5) Später im Monat läuft der Monat noch, ab Freitag geht es um die laufende Woche. Laptop: Taste 4, zwei Spalten
    g=seite("2027-01-15T12:00:00",w=1440,h=900,dpr=1);weg(g)
    if not g.evaluate("document.documentElement.classList.contains('neu')"): tipp(g,"#layNeu")
    g.keyboard.press("h");g.wait_for_timeout(350);g.keyboard.press("4");g.wait_for_timeout(450);ok(wo(g)=="heute-rueck",wo(g))
    w,m,t=zeile(g,"woche:"),zeile(g,"monat:"),zeile(g,"abend:");ok(w[0]=="woche:2027-01-11" and m[0]=="monat:2027-01" and "Läuft" in m[1] and "Läuft" in t[1],w,m,t)
    B=g.evaluate("[...document.querySelectorAll('#rmRb>.panel')].map(p=>{const r=p.getBoundingClientRect();return [r.left,r.top,r.width]})");ok(abs(B[0][1]-B[1][1])<3 and B[1][0]>B[0][0]+300 and B[2][2]>B[0][2]*1.7,"zwei Spalten, darunter breit",B)
    g.screenshot(path=O+"v133_laptop.png");g.context.close();print("Schritt 5")
    print("errs",errs);ok(not errs,errs);b.close();print("V133 OK")
'''+"''')\n"
exec(src)
