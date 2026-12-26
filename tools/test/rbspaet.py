# v107: Rückblick nachholen und später ändern. python rbspaet.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:g.add_style_tag(content="#cele,#awake,#heute{display:none!important}");ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(450));wr=lambda:[l for l in data()["log"] if l["a"].startswith("Wochenrückblick")]
    auf=lambda g,k:(g.evaluate("k=>{const b=document.createElement('button');b.dataset.alltag=k;document.body.append(b);b.click();b.remove()}",k),g.wait_for_timeout(500))
    # 1) Montag: Rückblick der letzten Woche wie gewohnt
    g=seite("2026-12-28T09:00:00",**HAND);g.wait_for_timeout(1500);weg(g);auf(g,"woche:");ok("21.12. bis 27.12." in g.inner_text("#dlgB"));ok("Rückblick abschließen" in g.inner_text("#rbF .main"))
    g.fill("#rb_a","Erste Fassung");tu(g,"#rbF .main");g.wait_for_timeout(900);ok(data()["rb"]["2026-12-21"]["a"]=="Erste Fassung");ok(len(wr())==1,wr());at1=data()["rb"]["2026-12-21"]["at"];g.context.close()
    # 2) Elf Tage später, ein Freitag: die laufende Woche steht vorn, mit dem Pfeil geht es zurück
    g=seite("2027-01-08T10:00:00",**HAND);g.wait_for_timeout(1500);weg(g);auf(g,"woche:");T=g.inner_text("#dlgB");ok("04.01. bis 10.01." in T and "läuft noch" in T,T[:200])
    tu(g,"#dlg [data-do=rbz][aria-label=davor]");T=g.inner_text("#dlgB");ok("28.12. bis 03.01." in T and "Noch offen" in T and "nachholen" in T,T[:300]);ok("Rückblick abschließen" in g.inner_text("#rbF .main"))
    g.screenshot(path=O+"rb_offen.png");g.fill("#rb_b","Nachgeholt");tu(g,"#rbF .main");g.wait_for_timeout(900);d=data();ok(d["rb"]["2026-12-28"]["b"]=="Nachgeholt");ok(len(wr())==2,"nachgeholter Rückblick zählt");ok("Woche ab 28.12." in wr()[-1]["note"],wr()[-1])
    # 3) Die laufende Woche bekommt ihren eigenen Eintrag, obwohl heute schon einer nachgeholt wurde
    auf(g,"woche:");g.fill("#rb_a","Laufende Woche");tu(g,"#rbF .main");g.wait_for_timeout(900);ok(len(wr())==3,"jede Woche zählt einzeln: %d"%len(wr()));ok(wr()[-1]["note"]=="in der App",wr()[-1])
    # 4) Den ersten Rückblick später ändern: Text bleibt stehen, Knopf heißt Speichern, kein neuer Eintrag
    auf(g,"woche:");tu(g,"#dlg [data-do=rbz][aria-label=davor]");tu(g,"#dlg [data-do=rbz][aria-label=davor]");T=g.inner_text("#dlgB");ok("21.12. bis 27.12." in T and "Gespeichert am 28.12." in T and "jederzeit ändern" in T,T[:300])
    ok(g.input_value("#rb_a")=="Erste Fassung");ok(g.inner_text("#rbF .main").strip()=="Speichern");g.screenshot(path=O+"rb_aendern.png");g.fill("#rb_a","Zweite Fassung");g.fill("#rb_c","Neu dazu");tu(g,"#rbF .main");g.wait_for_timeout(900)
    d=data();ok(d["rb"]["2026-12-21"]["a"]=="Zweite Fassung" and d["rb"]["2026-12-21"]["c"]=="Neu dazu");ok(d["rb"]["2026-12-21"]["at"]!=at1);ok(len(wr())==3,"Ändern trägt nichts doppelt ein")
    # 5) Monatsrückblick: genauso änderbar
    auf(g,"monat:");T=g.inner_text("#dlgB");ok("Dez 2026" in T,T[:120]);g.fill("#rb_a","Monat eins");tu(g,"#rbF .main");g.wait_for_timeout(900);auf(g,"monat:");ok(g.input_value("#rb_a")=="Monat eins" and "Gespeichert am" in g.inner_text("#dlgB"));g.fill("#rb_a","Monat zwei");tu(g,"#rbF .main");g.wait_for_timeout(900);ok(data()["rb"]["M2026-12"]["a"]=="Monat zwei");ok(len(wr())==3)
    # 6) Älter als vier Wochen: schreiben geht, XP gibt es dafür nicht mehr. Genau vier Wochen zurück zählt noch
    g.context.close();g=seite("2027-02-19T10:00:00",**HAND);g.wait_for_timeout(1500);weg(g);auf(g,"woche:")
    for i in range(5):tu(g,"#dlg [data-do=rbz][aria-label=davor]")
    T=g.inner_text("#dlgB");ok("11.01. bis 17.01." in T and "Noch offen" in T,T[:200]);n=len(wr());g.fill("#rb_c","Sehr spät");tu(g,"#rbF .main");g.wait_for_timeout(900);ok(data()["rb"]["2027-01-11"]["c"]=="Sehr spät");ok(len(wr())==n,"alte Woche gibt keine XP: %d %d"%(len(wr()),n))
    auf(g,"woche:")
    for i in range(4):tu(g,"#dlg [data-do=rbz][aria-label=davor]")
    ok("18.01. bis 24.01." in g.inner_text("#dlgB"));g.fill("#rb_c","Vier Wochen her");tu(g,"#rbF .main");g.wait_for_timeout(900);ok(len(wr())==n+1,"vier Wochen zurück zählt noch")
    print("errs",errs);assert not errs;b.close();print("RBSPAET OK")
'''+"''')\n"
exec(src)
