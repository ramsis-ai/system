# v142 (Wunsch Ramsis 01.01.2027): Essen in der App. Foto prüfen, von Hand eintragen, gestern nochmal, gespeicherte Mahlzeit, bearbeiten, löschen, rückgängig, Abgleich mit dem Sync, altes Layout.
# python v142.py (nutzt zeitalter.py, erfundene Daten). Die Fotoerkennung wird im Test ersetzt, es geht nichts nach draußen.
import struct,zlib
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]
KI='''export const bereit=true;export async function erkenne(u){window.__bild=u;await new Promise(r=>setTimeout(r,500));if(window.__kiFehler)throw new Error("x");return [{n:"Hähnchenbrust",g:150,k:248,e:46,c:0,f:5,x:0.3},{n:"Reis, gekocht",g:180,k:234,e:5,c:51,f:0.5},{n:"Brokkoli",g:120,k:41,e:3,c:5,f:0.5,b:3.6}]}'''
a='g=c.new_page();g.on("pageerror"';assert src.count(a)==1
src=src.replace(a,'g=c.new_page();g.route("**/essen.js*",lambda r:r.fulfill(content_type="text/javascript",body=open("/home/claude/system/essen.js",encoding="utf-8").read().replace("export const AN = false","export const AN = true")));KIAN and g.route("**/essen-ki.js*",lambda r:r.fulfill(content_type="text/javascript",body=KI));g.on("pageerror"')
def png(w,h): # erfundenes Bild, groß genug zum Verkleinern
    z=b"".join(b"\0"+bytes(v for x in range(w) for v in ((196,140,84) if (x-.4*w)**2+(y-.42*h)**2<(.15*h)**2 else (246,240,222) if (x-.58*w)**2+(y-.4*h)**2<(.17*h)**2 else (74,140,62) if (x-.5*w)**2+(y-.66*h)**2<(.14*h)**2 else (236,236,236) if (x-w//2)**2+(y-h//2)**2<(.42*h)**2 else (120,84,58))) for y in range(h))
    c=lambda t,d:struct.pack(">I",len(d))+t+d+struct.pack(">I",zlib.crc32(t+d));return b"\x89PNG\r\n\x1a\n"+c(b"IHDR",struct.pack(">IIBBBBB",w,h,8,2,0,0,0))+c(b"IDAT",zlib.compress(z,1))+c(b"IEND",b"")
KIAN=True;BILD=png(1600,1200)
src+=r'''
    ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    V=open('/home/claude/system/version.txt').read().strip();M="import('./raum.js?v=%s')"%V
    H="2027-01-06"
    I=lambda id,m,n,k,**w:dict(id=id,m=m,n=n,k=k,**w)
    x=data();x["ess"]={"ziel":{},"fav":[],"tage":{"2026-09-01":[I("alt","f","Uralt",100)],"2027-01-04":[I("v1","f","Haferflocken mit Milch",380,g=300,e=15,c=60,f=8)],"2027-01-05":[I("g1","f","Haferflocken mit Milch",380,g=300,e=15,c=60,f=8),I("g2","f","Banane",105,g=120,e=1.3,c=27,f=.4),I("g3","a","Linsensuppe",420,g=400,e=24,c=55,f=9,b=14)]}}
    x["body"]={"food":[{"d":"2027-01-05","kcal":905,"protein":40,"app":1},{"d":"2027-01-03","kcal":2000,"protein":120}],"weights":[],"steps":[],"sleep":[]};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    def auf(neu,hand=True):
        g=seite(H+"T12:30:00",**(HAND if hand else dict(w=1440,h=820,dpr=1)));g.add_style_tag(content="#awake,#heute,#cele{display:none!important}html{scroll-behavior:auto!important}");g.evaluate("document.querySelector('#dlg').classList.remove('on')")
        if neu:g.evaluate("document.querySelector('#layNeu').click()");g.wait_for_timeout(500);g.evaluate(M+".then(m=>m.geh('koerper','essen'))")
        else:g.evaluate("document.querySelector('#essen').scrollIntoView()")
        g.wait_for_timeout(400);return g
    heute=lambda:data()["ess"]["tage"].get(H,[])
    food=lambda d=H:[f for f in data()["body"]["food"] if f["d"]==d]
    tx=lambda g:g.inner_text("#essB")
    g=auf(True);P=lambda s:(g.locator(s).first.tap(),g.wait_for_timeout(350));W=lambda:g.wait_for_timeout(900)
    zu=lambda:g.evaluate("document.querySelector('#toast').classList.remove('on','act')") # die Meldung liegt sonst über den Knöpfen
    ok(g.evaluate("document.documentElement.dataset.rmseite")=="koerper-essen","Seite");ok("Ziele eintragen" in tx(g) and " von " not in g.inner_text(".ess-sum"),"ohne Ziel kein erfundener Wert")
    # 1) Gestern nochmal mit einem Tipp, rückgängig, noch einmal
    P('[data-ess="gestern:f"]');W();ok([i["n"] for i in heute()]==["Haferflocken mit Milch","Banane"] and food()[0]["kcal"]==485 and food()[0]["app"]==1,heute(),food())
    ok("2026-09-01" not in data()["ess"]["tage"],"älter als 90 Tage aufgeräumt");ok(len({i["id"] for L in data()["ess"]["tage"].values() for i in L})==6,"eigene Kennungen")
    P("#undoBtn");W();ok(not heute() and not food(),"rückgängig",heute(),food());P('[data-ess="gestern:f"]');W();zu()
    # 2) Ziele: nur was eingetragen ist
    P('[data-ess="ziel"]');g.fill('[data-ziel="k"]',"2000");g.fill('[data-ziel="e"]',"120");P("#essF [type=submit]");W();ok(data()["ess"]["ziel"]=={"k":2000,"e":120},data()["ess"]["ziel"]);ok("noch 1.515 kcal" in tx(g),tx(g)[:200]);zu();g.screenshot(path=O+"v142_tag.png")
    # 3) Foto: erkannt, Menge ändern rechnet mit, Teil entfernen, als Mahlzeit speichern
    g.locator("#essFoto").set_input_files({"name":"e.png","mimeType":"image/png","buffer":BILD});g.wait_for_timeout(250);ok("schaue" in tx(g),"Warten sichtbar",tx(g)[:120]);g.wait_for_selector('[data-ein="2:n"]');g.wait_for_timeout(200)
    m=g.evaluate("new Promise(r=>{const i=new Image();i.onload=()=>r([i.width,i.height,window.__bild.slice(0,22)]);i.src=window.__bild})");ok(m==[1024,768,"data:image/jpeg;base64"],"verkleinert",m);zu();g.set_viewport_size({"width":390,"height":1560});g.evaluate("scrollTo(0,0)");g.wait_for_timeout(300);g.screenshot(path=O+"v142_foto.png");g.set_viewport_size({"width":390,"height":844});g.wait_for_timeout(200)
    g.fill('[data-ein="1:g"]',"90");ok(g.input_value('[data-ein="1:k"]')=="117" and g.input_value('[data-ein="1:c"]')=="25,5",g.input_value('[data-ein="1:k"]'));g.fill('[data-ein="1:g"]',"");g.fill('[data-ein="1:g"]',"180");ok(g.input_value('[data-ein="1:k"]')=="234","zurück auf den alten Wert")
    P('[data-ess="raus:2"]');P('[data-ess="mal:0:0.5"]');ok(g.input_value('[data-ein="0:k"]')=="124" and g.input_value('[data-ein="0:g"]')=="75","halbe Portion");P("#essMerk");g.fill("#essMN","Reis mit Huhn");P("#essF [type=submit]");W()
    L=heute();ok(len(L)==4 and L[2]["m"]=="m" and L[2]["k"]==124 and L[3]["k"]==234,L);ok(food()[0]["kcal"]==485+358,food());ok(data()["ess"]["fav"][0]["n"]=="Reis mit Huhn" and len(data()["ess"]["fav"][0]["L"])==2,"gespeichert");ok("data:image" not in json.dumps(data()["ess"]),"Foto bleibt nicht in den Daten");zu()
    # 4) Gespeicherte Mahlzeit und „Zuletzt und oft“, Suche ohne Akzente
    P('[data-ess="neu:a"]');ok("⭐ Reis mit Huhn" in tx(g) and "Linsensuppe" in tx(g),tx(g));g.screenshot(path=O+"v142_neu.png");g.fill("#essQ","huhn");g.wait_for_timeout(150);ok("Linsensuppe" not in tx(g) and "⭐ Reis mit Huhn" in tx(g),"Suche");P('.ess-fav .ess-i');W();ok(len([i for i in heute() if i["m"]=="a"])==2,heute());zu()
    P('[data-ess="neu:s"]');P('[data-ess="oft:banane"]');W();ok(heute()[-1]["n"]=="Banane" and heute()[-1]["m"]=="s",heute()[-1]);zu()
    # 5) Bearbeiten und löschen, Name mit Sonderzeichen bleibt harmlos
    P('.ess-mz:nth-of-type(1) .ess-i');g.fill('[data-ein="0:n"]',"<img src=x onerror=alert(1)>");g.fill('[data-ein="0:k"]',"400,4");P("#essF [type=submit]");W();ok(heute()[0]["k"]==400 and g.locator("#essB img").count()==0,heute()[0]);zu()
    n=len(heute());P('.ess-mz:nth-of-type(1) .ess-i');P('[data-ess="weg"]');W();ok(len(heute())==n-1 and food()[0]["kcal"]==sum(i["k"] for i in heute()),food());zu()
    # 6) Von Hand, leer geht nicht, falsche Zahl wird 0
    P('[data-ess="neu"]');P('[data-ess="leer"]');P("#essF [type=submit]");ok(g.locator("#essF").count()==1 and len(heute())==n-1,"leer wird nicht gebucht");g.fill('[data-ein="0:n"]',"Kaffee");g.fill('[data-ein="0:k"]',"abc");P("#essF [type=submit]");W();ok(heute()[-1]["n"]=="Kaffee" and heute()[-1]["k"]==0 and heute()[-1]["m"]=="m",heute()[-1]);zu()
    # 7) Erkennung scheitert: kein Absturz, Hand bleibt möglich. Zurück während des Wartens verwirft das Ergebnis
    g.evaluate("window.__kiFehler=1");g.locator("#essFoto").set_input_files({"name":"e.png","mimeType":"image/png","buffer":BILD});g.wait_for_timeout(1500);ok("nicht geklappt" in tx(g) and g.locator('[data-ein="0:n"]').count()==1,tx(g)[:200]);P('[data-ess="heim"]')
    g.evaluate("window.__kiFehler=0");g.locator("#essFoto").set_input_files({"name":"e.png","mimeType":"image/png","buffer":BILD});g.wait_for_timeout(250);P('[data-ess="heim"]');g.wait_for_timeout(900);ok(g.locator("#essF").count()==0,"verworfen")
    # 7b) Aus Claude: einfügen über die Zwischenablage, prüfen, eintragen
    BL="Hier dein Block:\n```\nHähnchenbrust | 150 g | 248 kcal | Eiweiß 46 | Kohlenhydrate 0 | Fett 5 | Ballaststoffe 0 | Zucker 0 | Gesättigt 1 | Salz 0,3\n<b>Öl</b> | 10 g | 88 kcal | Eiweiß 0 | Kohlenhydrate 0 | Fett 10 | Ballaststoffe 0 | Zucker 0 | Gesättigt 1,4 | Salz 0\n```\nAm unsichersten ist das Öl."
    klemme=lambda t:g.evaluate("t=>{Object.defineProperty(navigator,'clipboard',{configurable:true,value:{readText:async()=>{if(t===null)throw new Error('x');return t},writeText:async x=>{window.__kop=x}}})}",t)
    n=len(heute());klemme("Milch kaufen");P('[data-ess="claude"]');ok("Aus Claude einfügen" in tx(g),tx(g)[:200]);P('[data-ess="vorlage"]');ok("| 150 g | 248 kcal |" in g.evaluate("window.__kop"),"Vorlage kopiert");zu()
    P('[data-ess="hol"]');ok("kein Textblock" in tx(g) and "Milch kaufen" not in tx(g),tx(g)[:300]);klemme(None);P('[data-ess="hol"]');ok("nicht erlaubt" in tx(g) and g.evaluate("document.activeElement.id")=="essTxt",tx(g)[:300])
    klemme(BL);P('[data-ess="hol"]');ok(g.locator(".ess-p").count()==2 and g.input_value('[data-ein="0:k"]')=="248" and g.input_value('[data-ein="0:x"]')=="0,3" and g.input_value('[data-ein="1:s"]')=="1,4" and "Werte prüfen" in tx(g),tx(g)[:300]);ok(len(heute())==n,"erst nach dem Prüfen gebucht")
    g.evaluate("scrollTo(0,0)");g.screenshot(path=O+"v142_pruef.png");P("#essF [type=submit]");W();ok(len(heute())==n+2 and heute()[-2]["e"]==46 and heute()[-1]["n"]=="<b>Öl</b>" and g.locator("#essB .ess-i b b").count()==0,heute()[-2:]);zu()
    P('[data-ess="claude"]');g.fill("#essTxt","nur Text");P("#essF [type=submit]");ok("kein Textblock" in tx(g) and g.input_value("#essTxt")=="nur Text","Eingabe bleibt stehen");g.fill("#essTxt",BL);P("#essF [type=submit]");ok(g.locator(".ess-p").count()==2,"über das Feld");P('[data-ess="heim"]');ok(len(heute())==n+2,"Zurück bucht nichts")
    # 7c) Der Leser allein: Tabelle mit Kopfzeile, Tausenderpunkt, Spanne, Summe und Vorlage zählen nicht
    lies=lambda t:g.evaluate("t=>import('./essen-text.js?v=%s').then(m=>m.lies(t))"%V,t)
    ok(lies("| Komponente | Menge | ca. kcal | Eiweiß |\n|---|:---:|---|---|\n| **Spätzle** | ca. 1.200 g | 1.850 | 52,5 g |\n| Soße | 100-200 g | 90 | 2 |\n| Gesamt | 1.350 g | 1.940 | 54 |")==[{"n":"Spätzle","g":1200,"k":1850,"e":52.5},{"n":"Soße","g":150,"k":90,"e":2}],lies("x"))
    ok(lies(g.evaluate("import('./essen-text.js?v=%s').then(m=>m.VORLAGE)"%V))==[] and lies("")==[] and lies("a | b")==[],"Vorlage selbst ist kein Essen")
    ok(lies("1. Ei | 60 g | 93 kcal | Protein 7.5 | KH 0,4 | Fett 6,7 | davon gesättigte Fettsäuren 2 | Salz 0,2")==[{"n":"Ei","g":60,"k":93,"e":7.5,"c":.4,"f":6.7,"s":2,"x":.2}],lies("1. Ei | 60 g | 93 kcal | Protein 7.5"))
    # 8) Vortag ansehen, dann heute. Kein Blättern in die Zukunft
    ok(g.locator('[data-ess="tag:1"]').is_disabled(),"Zukunft");P('[data-ess="tag:-1"]');ok("Gestern" in tx(g) and "Linsensuppe" in tx(g),tx(g)[:200]);P('[data-ess="tag:1"]');ok("Heute" in tx(g),"heute")
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");ok(not __import__("re").search("undefined|NaN|null",tx(g)),"kaputter Text");g.context.close()
    # 9) Laptop und altes Layout
    KIAN=False # ab hier wie in echt: ohne Erkennungsdienst
    for neu,hand in((True,False),(False,True)):
        g=auf(neu,hand);ok(g.locator("#essB .ess-mz:visible").count()==4,neu,hand);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit",neu);g.screenshot(path=O+"v142_%s.png"%("laptop" if neu else "alt"));g.context.close()
    # 10) Ohne eingerichteten Dienst: kein Foto-Knopf, der Weg über Claude steht vorn. Ein Tag aus der App geht dem Sync vor
    g=auf(True);ok(g.locator("#essFoto").count()==0 and g.locator('[data-ess="claude"].main').count()==1,tx(g)[:200]);g.screenshot(path=O+"v142_start.png");g.locator('[data-ess="neu"]').first.tap();g.wait_for_timeout(300);g.screenshot(path=O+"v142_neu2.png");g.locator('[data-ess="claude"]').first.tap();g.wait_for_timeout(300);ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");g.screenshot(path=O+"v142_claude.png");g.context.close()
    # 11) Bases testen: einmal am Tag, nochmal tippen nimmt zurück, keine XP, kein Clash-Tag
    x=data();x["coc"]={**x.get("coc",{}),"accts":[{"id":"a1","name":"Testdorf","main":True,"mods":{"rank":1},"builders":[]}],"test":{"2025-01-01":1,"2027-01-03":1,"2027-01-05":1}};S["doc"].update(data=json.dumps(x));S["ver"]+=1
    g=auf(True);xp=lambda:g.evaluate("document.querySelector('#rmkopf, header').innerText");g.evaluate(M+".then(m=>m.geh('clash','clash'))");g.wait_for_timeout(500);vor=xp();K=lambda:g.inner_text(".cueb")
    ok("heute noch offen" in K() and "2 von 7 Tagen" in K(),K());g.locator("[data-coctest]").scroll_into_view_if_needed();g.locator("[data-coctest]").tap();W();c=data()["coc"];ok(c["test"]=={"2027-01-03":1,"2027-01-05":1,H:1} and H not in c.get("tage",{}),c.get("test"),c.get("tage"));ok("heute geübt" in K() and "3 von 7 Tagen" in K() and xp()==vor,K());zu();g.evaluate("scrollTo(0,0)");g.wait_for_timeout(300);g.screenshot(path=O+"v142_bases.png")
    ok(g.evaluate("document.documentElement.scrollWidth<=innerWidth"),"zu breit");g.locator("[data-coctest]").tap();W();ok(H not in data()["coc"]["test"] and "2 von 7 Tagen" in K(),"zurückgenommen");P("#undoBtn");W();ok(data()["coc"]["test"].get(H)==1,"rückgängig");g.context.close()
    print("errs",errs);assert not errs;b.close()
print("V142 OK")
'''
# e2e.py steckt den Ablauf in exec(pre+"""…"""), deshalb hier ans Ende der Zeichenkette
exec(src+"''')\n" if src.count("'''")%2 else src)
