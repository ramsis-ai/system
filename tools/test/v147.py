# v147 (Ja Ramsis 02.01.2027): Zielgewicht als Feld unter Körperdaten, nicht mehr im Code. python v147.py (nutzt zeitalter.py, erfundene Daten)
import re
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    ok(not __import__("re").search(r"Ziel \d+ ?kg",open('/home/claude/system/app.js',encoding="utf-8").read()),"kein Zielgewicht im Code")
    V=open('/home/claude/system/version.txt').read().strip();H="2027-01-06"
    x=data();x["sync"]={};x["body"]={"food":[],"weights":[{"d":"2027-01-0%d"%i,"kg":64.0} for i in range(1,7)],"steps":[],"sleep":[]};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(hand=True,neu=True):
        g=seite(H+"T12:30:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate("import('./raum.js?v=%s').then(m=>m.geh('koerper','daten'))"%V);g.wait_for_timeout(400)
        return g
    g=auf();K=lambda:g.inner_text("#bodyView .zgk");T=lambda s:(g.evaluate("s=>document.querySelector(s).click()",s),g.wait_for_timeout(250));W=lambda:g.wait_for_timeout(800);B=lambda:data()["body"].get("zielKg")
    def setz(v):T('[data-zg=auf]');g.fill("#zgI",v);T("#zgF [type=submit]");W()
    # 1) Ohne Wert wird gefragt, nichts vorgegeben
    ok("Zielgewicht" in K() and "Eintragen" in K() and "Woche" not in K(),K());g.screenshot(path=O+"v147_leer.png")
    # 2) Eintragen mit Komma, Abstand, ändern, falscher Wert, entfernen, rückgängig
    setz("61,5");ok(B()==61.5 and "Ziel 61,5 kg" in K() and "2,5 kg" in K() and "etwa 5 Wochen" in K(),K(),B());g.evaluate("document.querySelector('#toast').classList.remove('on','act')");g.screenshot(path=O+"v147_ziel.png")
    setz("7");ok(B()==61.5 and g.locator("#zgF").count()==1,"falscher Wert bleibt draußen");T("[data-zg=zu]");ok("Ziel 61,5 kg" in K(),"Abbrechen")
    setz("64");ok("Du bist da" in K(),K());setz("70");ok("unter deinem Ziel" in K() and "6 kg" in K(),K())
    # Neu zeichnen unterbricht das Tippen nicht, und der Abgleich lässt das Ziel stehen
    T('[data-zg=auf]');g.fill("#zgI","62");S["ver"]+=1;W();ok(g.locator("#zgI").count()==1 and g.input_value("#zgI")=="62","Tippen");T("#zgF [type=submit]");W();ok(B()==62,B())
    setz("");ok(B() is None and "Eintragen" in K(),K());T("#undoBtn");W();ok(B()==62 and "Ziel 62 kg" in K(),"rückgängig",B());ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");g.context.close()
    g=auf(False);ok("Ziel 62 kg" in K(),K());ok(g.evaluate("[...document.querySelectorAll('#brunBody .bru .cbk')].every(c=>{const r=e=>{const x=document.createRange();x.selectNodeContents(e);return x.getBoundingClientRect()},a=r(c.children[0]),b=r(c.children[1]);return b.left>=a.right-1||b.top>=a.bottom-3})"),"Brunnen: Text liegt übereinander");g.screenshot(path=O+"v147_laptop.png");g.context.close();g=auf(True,False);ok("Ziel 62 kg" in K(),"altes Layout");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V147 OK")
'''
exec(src+"''')\n" if src.count("'''")%2 else src)
