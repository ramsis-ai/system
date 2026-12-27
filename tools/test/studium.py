# v108: Studium-Bereich mit Türmen, Tabelle einfügen, Block je Thema, abschließen. Erfundene Fächer und Termine. python studium.py (nutzt zeitalter.py)
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:g.add_style_tag(content="#cele,#awake,#heute{display:none!important}");ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    tu=lambda g,s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(500));breit=lambda g:g.evaluate("document.documentElement.scrollWidth<=innerWidth")
    TAB="""Art | Titel | Datum | Blöcke | Status
Prüfung | Fach Eins | 28.01.2027 | 45 | Blöcke grob | Themen: Kapitel A 6; Kapitel B 7; Übungsfragen 2; Arbeitsblätter 8; Probeklausuren 12; Schwachstellen und Formeln 10
Prüfung | Fach Zwei (mit Unterlagen) | 05.02.2027 | 51 | | Themen: Prio 1 sehr gut 16; Prio 2 gut 17; Basics 4; Begriffe 1; Formelblatt und Index 5; Alte Prüfungen 8
Abgabe | Projektarbeit | 12.01.2027 | 22 | eigene Frist 07.01.2027; Gruppe
Vortrag | Kurzvortrag | 14.01.2027 | 3 | Gruppe
Abgabe | Reflexion | 21.01.2027 | 5 | ohne KI; Blöcke grob
Deadline | Auslandsplan | Anfang März | offen | offen
Abgabe | Konzeptpapier | 09.07.2027 | offen | sicher (Datum)
Quatsch"""
    g=seite("2026-12-28T09:00:00",**HAND);g.wait_for_timeout(1500);weg(g);g.evaluate("document.getElementById('studsec').scrollIntoView()");ok("Tabelle einfügen" in g.inner_text("#studBody"));g.locator("#studsec").screenshot(path=O+"v108_st_leer.png")
    tu(g,"#studBody [data-st=ein]");g.fill("#tmEt",TAB);g.screenshot(path=O+"v108_st_ein.png");tu(g,"#tmE .main");g.wait_for_timeout(900);d=data();T=d["studium"]["t"];print(len(T),[t["n"] for t in T],g.inner_text("#toast"));ok(len(T)==7 and "1 nicht lesbar" in g.inner_text("#toast"))
    ok(len([p for p in d["termine"]["pruef"] if p["id"].startswith("st_")])==2,d["termine"]);ok(g.locator("#studBody .stt").count()==6,g.locator("#studBody .stt").count());print(g.inner_text("#studInfo"),"|",g.inner_text("#studBody .stl").replace("\n"," "))
    # Block im Thema eintragen
    n=len(d["log"]);g.locator("#studBody .stt:has-text('Fach Eins') .tsw:has-text('Kapitel A') .tp").click();g.wait_for_timeout(800);d=data();r=d["log"][-1];print(r);ok(len(d["log"])==n+1 and r["a"]=="Lernblock (30 Min)" and r["tu"] and r["th"] and "Kapitel A" in r["note"]);ok("1/6" in g.inner_text("#studBody .stt:has-text('Fach Eins') .tsw:has-text('Kapitel A')"))
    for i in range(3):g.locator("#studBody .stt:has-text('Fach Eins') .tsw:has-text('Kapitel A') .tp").click();g.wait_for_timeout(500)
    for i in range(7):g.locator("#studBody .stt:has-text('Projektarbeit') [data-st^=plus]").click();g.wait_for_timeout(450)
    g.locator("#studBody .stt:has-text('Kurzvortrag') [data-st^=probe]").click();g.wait_for_timeout(600);ok(data()["log"][-1]["a"]=="Vortrag geübt + aufgenommen")
    g.wait_for_timeout(6500);g.evaluate("document.getElementById('studsec').scrollIntoView()");g.wait_for_timeout(400);g.locator("#studsec").screenshot(path=O+"v108_st_hand.png");g.locator("#studBody .stt:has-text('Fach Eins')").screenshot(path=O+"v108_st_turm1.png");g.locator("#studBody .stt:has-text('Projektarbeit')").screenshot(path=O+"v108_st_turm2.png");ok(breit(g),"zu breit");ok(not g.evaluate("/undefined|NaN|\\[object/.test(document.querySelector('#studsec').innerHTML)"),"NaN")
    # Fenster: ändern, Block für gestern, abschließen
    g.locator("#studBody .stt:has-text('Reflexion') [data-st^=turm]").click();g.wait_for_timeout(500);g.screenshot(path=O+"v108_st_turm.png");g.fill("#tmB","6");g.fill("#tmT","Gliederung 2\nSchreiben 4");tu(g,"#tmF .main");g.wait_for_timeout(800);t=[x for x in data()["studium"]["t"] if x["n"]=="Reflexion"][0];ok(t["bl"]==6 and len(t["th"])==2 and t["ki"]==1,t);ok(not (data().get("tb") or {}).get("2026-12-28",{}).get("s"),"Turm speichern darf keinen Stolz-Moment anlegen (gleiche Formular-Kennung wie früher)")
    g.locator("#studBody .stt:has-text('Kurzvortrag') [data-st^=turm]").click();g.wait_for_timeout(500);tu(g,"#dlg [data-st^=fertig]");g.wait_for_timeout(900);d=data();ok(d["log"][-1]["a"]=="Vortrag / Referat gehalten" and [x for x in d["studium"]["t"] if x["n"]=="Kurzvortrag"][0]["done"]=="2026-12-28");ok(g.locator("#studBody .stz .stt").count()==1)
    tu(g,"#studBody [data-st='tab:FS27']");ok(g.locator("#studBody .stg .stt").count()==1 and "Konzeptpapier" in g.inner_text("#studBody .stg"));g.evaluate("navigator.clipboard.writeText=t=>{window.kop=t;return Promise.resolve()}");tu(g,"#studBody [data-st=kop]");k=g.evaluate("window.kop");print(k[:400]);ok("STUDIUM-STAND" in k and "Fach Eins" in k)
    # Events: die Prüfungen aus den Türmen stehen oben
    T=g.inner_text("#evList .prz");print(T.replace("\n"," / "));ok("28.01." in T and "05.02." in T);g.context.close()
    g=seite("2026-12-28T09:00:00",w=1300,h=900,dpr=1);g.wait_for_timeout(1500);weg(g);g.evaluate("document.getElementById('studsec').scrollIntoView()");g.wait_for_timeout(400);g.locator("#studsec").screenshot(path=O+"v108_st_laptop.png");g.context.close()
    print("errs",errs);assert not errs;b.close();print("STUDIUM OK")
'''+"''')\n"
exec(src)
