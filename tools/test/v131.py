# v131 (Ramsis 30.12.2026): Regale der Wunderkammer. Parfüm und Brettspiele zum Stöbern, Vorstellung mit Duftpyramide, Einlesen aus einer Datei.
# python v131.py (nutzt zeitalter.py, erfundene Daten). Vorsicht mit Namen: zeitalter.py braucht st, S, b, errs, O und seite weiter.
src=open('/home/claude/t/zeitalter.py').read();src=src[:src.index('    # 1) heute')]+r'''
    weg=lambda g:(g.add_style_tag(content="#awake,#heute{display:none!important}"),g.evaluate("document.querySelector('#dlg').classList.remove('on')"));ok=lambda c,*a:None if c else (_ for _ in ()).throw(AssertionError(a))
    setz=lambda f:(lambda x:(f(x),S["doc"].update(data=json.dumps(x)),S.update(ver=S["ver"]+1)))(data())
    anz=lambda g:g.locator("#regB .regk").count();fachN=lambda g:[int(x) for x in g.locator("#regFa small").all_inner_texts()]
    engN="document.querySelector('#regW').scrollWidth<=document.querySelector('#regW').clientWidth&&document.querySelector('#regSk').scrollWidth<=document.querySelector('#regSk').clientWidth"
    N1=["Zitrone","Bergamotte","Rosa Pfeffer"];N2=["Rose","Iris"];N3=["Zeder","Moschus","Vanille","Amber"]
    PA=[{"id":"x%d"%i,"n":"Duft Nummer %d"%i,"b":"Haus "+"ABCDEFGH"[i%8],"img":1+i*3,"y":"2020","ko":N1,"he":N2,"ba":N3,"fa":"holzig-frisch"} for i in range(22)];PA[0].update(n="Testduft mit einem wirklich langen Namen (Eau de Parfum Intense)",r=[9,8,7]);PA[1].pop("img");[PA[2].pop(k) for k in("ko","he","ba")];PA[2]["no"]=["Mandarine"];[PA[3].pop(k) for k in("ko","he","ba")]
    SP=[{"id":"y%d"%i,"n":"Spiel %d"%i,"img":70+i*2,"typ":"Grundspiel","k":"Ein erfundener Satz über Spiel %d."%i,"sp":"2-4","da":"30-45"} for i in range(20)];SP[1].update(typ="Erweiterung",zu="Spiel 0");SP[2].pop("img");SP[2].pop("k")
    F1=O+"v131_sammlung.json";open(F1,"w").write(json.dumps({"art":"sammlung","par":PA,"spi":SP}));F2=O+"v131_falsch.json";open(F2,"w").write(json.dumps({"log":[]}))

    # 1) Vor 2027 gibt es das Haus noch nicht: Einstieg über die Wunschliste. Leeres Regal, falsche Datei, richtige Datei, Rückgängig, zweites Einlesen
    print("Schritt 1",flush=True);g=seite("2026-12-30T18:00:00",**HAND);weg(g);ok(g.locator("#village [data-id=wunder]").count()==0,"Haus erst 2027");ok("docs.google.com/spreadsheets/d/1x2" not in g.content(),"alter Link ist weg")
    g.locator("[data-regal=par]").click();g.wait_for_timeout(500);ok(g.locator("#regal.on").count()==1);n0=fachN(g);ok(n0[0]==0 and n0[1]>20 and n0[2]>80 and anz(g)==n0[1],"leer: zeigt gleich die Wunschliste",n0)
    ok(g.locator("#regB svg").count()==anz(g),"Wünsche ohne Bild sind gezeichnet");g.screenshot(path=O+"v131_wunsch.png")
    g.locator("[data-rfach=hab]").click();ok("noch nichts" in g.inner_text("#regB"));vor=data()
    g.set_input_files("#regF",F2);g.wait_for_timeout(500);ok("keine Sammlungs-Datei" in g.inner_text("#toast"),g.inner_text("#toast"));ok(data()["log"]==vor["log"] and not data().get("samm",{}).get("par"),"falsche Datei ändert nichts")
    g.set_input_files("#regF",F1);g.wait_for_timeout(900);d=data();ok(len(d["samm"]["par"])==22 and len(d["samm"]["spi"])==20 and anz(g)==22,anz(g),g.inner_text("#toast"));ok({k:d[k] for k in("log","tasks","spend","lib","wish")}=={k:vor[k] for k in("log","tasks","spend","lib","wish")},"alles andere bleibt unverändert")
    g.locator("#undoBtn").click();g.wait_for_timeout(700);ok(not data()["samm"]["par"] and anz(g)==0,"Rückgängig");g.set_input_files("#regF",F1);g.wait_for_timeout(700);g.set_input_files("#regF",F1);g.wait_for_timeout(500);ok("schon im Regal" in g.inner_text("#toast") and len(data()["samm"]["par"])==22,"kein Doppel")
    g.wait_for_timeout(2500);ok(g.evaluate(engN),"nichts ragt über den Rand");g.screenshot(path=O+"v131_regal_handy.png")

    # 2) Vorstellung: Pyramide mit drei Stufen, blättern, wischen, schließen. Suche nach Duftnote
    print("Schritt 2",flush=True);k=g.locator("#regB .regk",has_text="Testduft");k.click();g.wait_for_timeout(1900);T=g.inner_text("#regSk");ok(all(x in T for x in("Kopf","Herz","Basis","Bergamotte","Iris","Moschus","Öffnet mit Zitrone und Bergamotte","9","holzig-frisch")),T);ok(g.locator("#regSk .regst").count()==3)
    ok(g.evaluate("(()=>{const i=document.querySelector('.regv img');return i.complete&&i.naturalWidth===640})()"),"großes Bild");br=g.evaluate("[...document.querySelectorAll('.regst')].map(x=>x.offsetWidth)");ok(br==sorted(br) and br[0]<br[2],"Pyramide wird nach unten breiter",br);ok(g.evaluate(engN));g.screenshot(path=O+"v131_duft_handy.png")
    w0=g.inner_text("#regWeg");g.locator("#regR").click();g.wait_for_timeout(500);ok(g.inner_text("#regWeg")!=w0);g.locator("#regL").click();g.wait_for_timeout(500);ok(g.inner_text("#regWeg")==w0);g.keyboard.press("Escape");g.wait_for_timeout(300);ok(g.locator("#regS").is_hidden() and g.locator("#regal.on").count()==1,"Escape schließt erst das Stück")
    g.fill("#regQ","mandarine");g.wait_for_timeout(300);ok(anz(g)==1,"Suche nach Duftnote",anz(g));g.fill("#regQ","gibtesnicht");g.wait_for_timeout(200);ok("Nichts gefunden" in g.inner_text("#regB"));g.fill("#regQ","");g.wait_for_timeout(200);ok(anz(g)==22)
    # Spiele: Kurztext, Personen, Dauer und was sonst dazu im Regal steht
    g.locator("[data-rart=spi]").click();g.wait_for_timeout(2500);ok(anz(g)==20);g.screenshot(path=O+"v131_spiele_handy.png");g.locator("#regB .regk").first.click();g.wait_for_timeout(1500);T=g.inner_text("#regSk");ok(all(x in T for x in("Spiel 0","2 bis 4 Personen","30 bis 45 Minuten","erfundener Satz","Spiel 1")),T);g.screenshot(path=O+"v131_spiel_handy.png");g.locator("[data-rzu=y1]").click();g.wait_for_timeout(600);ok(g.inner_text("#regH")=="Spiel 1" and "Gehört zu Spiel 0".upper() in g.inner_text(".regm").upper())
    # Neues Stück, doppelt geht nicht, wieder herausnehmen
    g.keyboard.press("Escape");g.locator("[data-rneu]").click();g.fill("#regN [name=n]","Mein <b>Spiel</b>");g.locator("#regN button").click();g.wait_for_timeout(600);ok(len(data()["samm"]["spi"])==21 and g.locator("#regB b b").count()==0,"Text bleibt Text")
    g.locator("[data-rneu]").click();g.fill("#regN [name=n]","mein <b>spiel</b>");g.locator("#regN button").click();g.wait_for_timeout(400);ok(len(data()["samm"]["spi"])==21,"kein Doppel");g.locator("[data-rneu]").click()
    g.locator("#regB .regk",has_text="Mein").click();g.wait_for_timeout(900);g.locator("[data-rweg]").click();g.wait_for_timeout(600);ok(len(data()["samm"]["spi"])==20 and anz(g)==20)
    # Vom Wunsch zur Wunschliste
    g.locator("[data-rfach=will]").click();g.wait_for_timeout(300);nm=g.locator("#regB .regn b").first.inner_text();g.locator("#regB .regk").first.click();g.wait_for_timeout(900);g.locator("[data-rwunsch]").click();g.wait_for_timeout(1200);ok(g.locator("#regal.on").count()==0 and nm in g.inner_text("#wishList"),nm);ok(g.evaluate("getComputedStyle(document.documentElement).overflow")!="hidden","Seite scrollt wieder");g.context.close()

    # 3) Kauf wandert nach „Habe ich“, Getestetes verlässt „Möchte ich testen“, Besitz aus der Bibliothek zählt mit
    print("Schritt 3",flush=True);WJ=open("/home/claude/system/wunsch.js",encoding="utf-8").read();L=lambda n:json.loads(WJ.split("export const "+n+" = ")[1].split(";\n")[0]);p1,m1=L("PARFUM")[0]["id"],L("PROBEN")[0]["id"]
    def drei(x): x["wish"]["bought"][p1]="2026-12-30";x["wish"]["st"][m1]="up";x["lib"].append({"id":"lb1","cat":"parfum","title":"Bibliotheksduft","status":"fertig","house":"Haus Z","own":"Besitz","notes":"Salz, Feige","rating":8})
    setz(drei);g=seite("2027-02-05T10:00:00",w=1300,h=900);g.wait_for_timeout(1500);weg(g)
    # 4) Ab 2027 öffnet ein Tipp aufs Haus den Raum, der Knopf in der Karte auch. Der alte Weg zum Eintragen bleibt
    g.evaluate("document.querySelector('#village').scrollIntoView({block:'center'})");g.wait_for_timeout(500);g.evaluate("document.querySelector('#village .b[data-id=wunder]').dispatchEvent(new MouseEvent('click',{bubbles:true}))");g.wait_for_timeout(600);ok(g.locator("#regal.on").count()==1,"Tipp aufs Haus");f=fachN(g);ok(f==[24,n0[1]-1,n0[2]-1],f,n0)
    g.wait_for_timeout(2500);ok(g.evaluate(engN));g.screenshot(path=O+"v131_regal_laptop.png");g.locator("#regB .regk",has_text="Testduft").click();g.wait_for_timeout(1900);g.screenshot(path=O+"v131_duft_laptop.png");g.keyboard.press("ArrowRight");g.wait_for_timeout(500);ok("Testduft" not in g.inner_text("#regH"));g.keyboard.press("Escape");g.keyboard.press("Escape");g.wait_for_timeout(300);ok(g.locator("#regal.on").count()==0)
    ok(g.locator("#bc-wunder [data-rubrik=wunder]").count()==1);g.evaluate("document.querySelector('#bc-wunder [data-regal]').click()");g.wait_for_timeout(400);ok(g.locator("#regal.on").count()==1);g.locator("#regX").click();g.context.close()

    # 5) Alle Bilder sind da, haben die richtige Größe und einen freien Rand
    print("Schritt 5",flush=True);import glob as GL;from PIL import Image as IM;B1=sorted(GL.glob("/home/claude/system/img/samml/*.webp"));B2=sorted(GL.glob("/home/claude/system/img/samml/g/*.webp"));ok(len(B1)==len(B2)==133,len(B1),len(B2))
    for q,gr in((B1,280),(B2,640)):
        for p in q: i=IM.open(p);ok(i.size==(gr,gr) and i.mode=="RGBA",p);a=i.getchannel("A");ok(a.getpixel((0,0))==0 and a.getpixel((gr-1,0))==0 and .06<sum(1 for v in a.resize((40,40)).getdata() if v>128)/1600<.95,p)
    print("errs",errs);ok(not errs,errs);b.close();print("V131 OK")
'''+"''')\n"
exec(src)
