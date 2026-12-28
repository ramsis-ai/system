# 3D-Entwürfe mit Blender (ab 22.12.2026, abends)
Ersetzt die three.js-Entwürfe schrittweise: echte Lichtberechnung (Cycles), einzeln modellierte Steine, gemeißelte Formen.

Einrichten: `python3 -m venv bl && bl/bin/pip install bpy scikit-image scipy opencv-python-headless pillow`
und `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.c -o sdf.so -lm`

- `bl.py`: Werkzeugkasten (Materialien, Mauerwerk, Türme, Drehkörper, Kristalle, Entfernungsfelder für organische Formen, Wiese, Kamera, Rendern mit Leuchten).
- `fest.py a|b|c [Proben] [Breite]`: Kriegsfestung, drei Entwürfe. a = Drachenfestung, b = Kanonenbastion, c = Schwertzitadelle. Vorschau `24 720` ca. 1 Min, endgültig `72 1080` ca. 5 Min auf 2 Kernen.
- Zeitalter-Vorschlag: e = Wildnis (ab 1), c = Königreich (ab 5), b = Maschinenzeit (ab 10), d = Neonstadt mit fliegenden Autos (ab 15). Schattenreich (ab 20) folgt.
- `collage.py`: beschriftete 2x2-Übersicht.
- `text.py ein.png aus.png "Titel" "Unterzeile"`: Beschriftung.
- Kamera wie im Dorf: Blick aus (10,-10,9.3), Z oben, orthografisch. Für die App `szene(trans=True)` ohne `wiese()`.

## Zeitalter 1, Wildnis (22.12.2026)
- `kit.py`: gemeinsame Materialien und Bauteile. `wild.py <gebäude> <stufe 1-4> [Proben] [Breite] [t]`: alle 13 Gebäude, `t` = freigestellt mit Schatten. `wild.py dorf 4 56 1500`: ganzes Dorf. `fest_e.py`: Festung der Wildnis in Stufen.
- `nacht.sh`: rendert alle 52 Stufen, die drei späteren Festungen und das Dorf (ca. 40 Min, macht nach Abbruch weiter). `boden.py wild|koenig|maschine|neon`: Böden.
- Regel seit v93: Jedes Gebäude hat sein eigenes Zeitalter, 3 Level je Zeitalter (stand.js, dorf.js).
- `../vorfuehrung`: antippbare Vorführseite. `aufstieg.js` ist das Animationsmodul für die App (stufe = Level-Aufstieg, sprung = Zeitalter-Sprung). Bilder entstehen mit `bilder.sh`, `film.py` macht Standbilder zum Prüfen.

## In der App (ab v85)
- Bilder liegen in `img/<zeitalter>/`: `<gebäude>_<stufe>.webp`, `bauplatz_1`, `gelaende` (alles), `vorn` (nur was Gebäude verdeckt), `boden` (Hintergrund der Ausbau-Animation). Erzeugen: `nacht.sh`, `gelaende.sh`, `boden.py wild`, dann `app_bilder.py`.
- `wild.py punkte 1` schreibt `feuer.json` (Feuerstellen für das Flackern), Inhalt nach `dorf.js` (FEUER).
- Neues Zeitalter: Bilder ablegen, Zeile in `ZEIT` (dorf.js) ergänzen, FEUER ergänzen, Lichtfarbe in `LICHT` (aufstieg.js). Der Zeitalter-Sprung am Rathaus kommt dann von selbst.
- Nach neuen Bildern `python hoehen.py <repo>` laufen lassen (Oberkanten für Sterne und Pfeile).
- Tests: `tools/test/zeitalter.py`, `komplett.py` (bedient alle Knöpfe auf Laptop und Handy), `verlust.py`.

## Ein neues Zeitalter bauen (Ablauf seit 23.12.2026)
1. Einrichten: `python3 -m venv bl && bl/bin/pip install bpy scikit-image scipy opencv-python-headless pillow`, alles aus diesem Ordner in einen Arbeitsordner kopieren, `sdf.c` zu `sdf.so` übersetzen (gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.c -o sdf.so -lm).
2. Gebäude: neue Datei nach dem Vorbild `maschine.py` (13 Gebäude plus `bauplatz`, Stufen 1 bis 5, Wahrzeichen bleibt). Vorschau: `python maschine.py alle 5 5 300`, dann `alle 1,2,3,4 4 250`. Zu hohe Gebäude über `sk` in `setze()` verkleinern (Bildrand oben prüfen).
3. Umgebung: nach dem Vorbild `dorfm.py` (`leute`, `geher`, `buehne`, `gelaende 0|1`, `dorf <Stufe>`). Raster 6,7 Baueinheiten, Gebäude im Dorf auf 88 %.
4. Rendern: Schlange wie `mhd.sh` (etwa 60 s je Gebäudebild bei 960 px, ein Zeitalter dauert rund 80 bis 90 Minuten). Programme werden beendet, sobald der Chat ruht.
5. In die App: `python ein.py <zeit> <ordner> <kürzel> <repo>`, Lichtpunkte mit `python maschine.py punkte`, Eintrag in `dorf.js` (ZEIT, FEUER), Lampen in `aufstieg.js` (Buehne.LAMPEN), Stimmung in `umgebung()`.
6. Tafeln für Ramsis: `tafel.py`. Test: `tools/test/zeitalter.py`.
`wild67.py` ist die Wildnis mit dem neuen Abstand (ersetzt `wild.py dorf`).

## Zeitalter 4 und 5 (Neonstadt seit v94, Schattenreich seit v95 in der App)
- `neon.py` (Neonstadt) und `schatten.py` (Schattenreich, schwebende Inseln): je 13 Gebäude plus `bauplatz`, Stufen 1 bis 5. Aufruf wie `maschine.py`. Bilder heißen `n_<gebäude>_<stufe>.png` und `s_<gebäude>_<stufe>.png`.
- `dorfn.py` und `dorfs.py`: Bewohner, Bühne, Gelände, ganzes Dorf (Aufruf wie `dorfm.py`). `fest.py`: Festung d hat jetzt 5 Stufen (`d(st)`).
- `tafel4.py neon|schatten dorf|geb|stufen|leute`: beschriftete Tafeln fürs Handy.
- Endqualität: `nhd.sh` rendert die Neonstadt in Endqualität (nichts anderes nebenher laufen lassen), `shd.sh` das Schattenreich. Danach `ein.py neon nhd n <repo>` bzw. `ein.py schatten shd s <repo>`.
- Lichtpunkte: `python neon.py punkte` und `python schatten.py punkte`.
- Schattenreich: Farbrichtung über die Umgebungsvariable `SCH`: `nacht` (Mitternacht, gewählt am 23.12., Standard), `blut` (Blutmond), `geist` (Geisterlicht). Blut und Geist sind Farbvorlagen für spätere eigene Szenerien oder Zeitalter.
- `tiere.py wolf|ross [Proben] [Breite] [t]`: Reittiere mit Fell (`fell`) und Rüstung, die sich dem Körper anpasst (`ruest`).
- `prestige.py`, `prestige2.py`: Entwurf der Meistersterne. Schein, Rand und Kreis liegen nur über den fertigen Bildern, es braucht keine neuen 3D-Bilder.
- `misch.py`: Vorschau eines Dorfs, in dem jedes Gebäude sein eigenes Zeitalter hat (Konzept 23.12., 3 Level je Zeitalter, Bilder der Stufen 1, 3 und 5).

## Zeitalter 6, Blutmond (Zweig `blutmond`, wartet auf Freigabe)
- `blut.py`: alle 13 Gebäude und `bauplatz`, Stufen 1, 3 und 5. Merkmale: `teich` (Vierpass-Becken als Sockel), `lanz`, `rosette`, `tor6` (Spitzbögen, Rosenfenster), `mond6` (Mondphase = Stufe), Rosen und Dornen (`ranke`, `busch6`).
- `dorfb.py`: Bewohner, Bühne, Gelände, ganzes Dorf (Aufruf wie `dorfs.py`).
- Endqualität: `sh bhd.sh "rathaus dojo"` (rund 90 s je Bild). Die fertigen Bilder liegen als WebP in `bhd/`.
- `punkte6.py blut bfeuer.json`: Lichtpunkte nur für die Stufen 1, 3 und 5 (viel schneller als `punkte`).
- `abz6.py`: Abzeichen „Mond mit Dornen“. `tafel6.py`: beschriftete Tafeln.
- `denkmal.py gipfel|baum|stimme 3,7,12`: Skizze der Denkmäler für die Jahresziele, 12 Bauabschnitte.

## Zeitalter 7, Geisterheer (live seit v101)
- `geister.py`: alle 13 Gebäude und `bauplatz`, Stufen 1, 3 und 5 (Grab, Erwachen, Rückkehr). Merkmale: `plateau` (Fels mit Nebel), `berg`, Ruinen aus Einzelsteinen mit Bruchkante (`rturm`, `rmauer`, `bogenr`), das Fehlende aus Licht (`gumr` Umriss, `gvoll` ganz, `kl` Lichtkante), `soldat`, `saenger`. `alsgeist` macht aus jedem Bauteil eines aus Licht.
- `dorfg.py`: Bewohner, Bühne, Gelände mit dem Heer hinter den Mauern (`heer` kopiert Krieger platzsparend), ganzes Dorf (Aufruf wie `dorfb.py`).
- Endqualität: `sh ghd.sh "rathaus dojo"` (rund 80 s je Bild), fertige Bilder in `ghd/`. Gelände `gelaende 0 18 2000` rund 4 Min, Bühne `buehne 18 2200` rund 8 Min.
- `dorfbild7.py <repo> geist 5 aus.jpg`: ganzes Dorf aus den fertigen App-Bildern, ohne neues Rendern. `tafel7.py`: beschriftete Tafeln. `abz7.py`: Abzeichen „Helm mit Geisterflamme“.
- Läuft mit bpy 5.3.1 (pip) unter Python 3.13.
- In der App: `marsch()` in `aufstieg.js` lässt beim Ausbau einen Zug des Heers hinter dem Gebäude vorbeiziehen.

## Zeitalter 8, Lava (Zweig `lava`, v103, wartet auf Freigabe)
- `lava.py`: alle 13 Gebäude und `bauplatz`, Stufen 1, 3 und 5 (Glut, Schmiede, Ausbruch). Merkmale: `kruste` (gesprungene Platten über Lava, am Rand sechseckige Basaltsäulen), `halle8` (Wände aus Säulen mit eisernem Glutband), `vulkan`, `strom`, `ausbruch`, `esse`.
- `dorfl.py`: Bewohner (Schmied, Basaltgolem, Lavasalamander, Funkenwicht), Bühne, Gelände (Lavagraben mit Brücken, drei Vulkane, Drachennest, Freiluftschmiede), ganzes Dorf. Aufruf wie `dorfg.py`.
- Endqualität: `sh lhd.sh "rathaus dojo"` (rund 95 s je Bild), Ziel `lhd/`. Einbau: `ein.py lava lhd l <repo>`, `punkte6.py lava lfeuer.json`, `abz8.py`, `einbau8.py`, `hoehen.py`.

## Zeitalter 9, Eiszeit (Stilprobe)
- `eis.py`: Rathaus, Dojo, Festung (Stufen 1, 3, 5) und `bauplatz`; `sh ehd.sh "rathaus dojo"`. Merkmale: gefrorener See mit Schneewehen, Eiszapfen, warme Fenster, Nordlicht in Stufe 5.

## Tiere und Schattenjäger (24.12.2026, noch nicht in der App)
- Fertige Bilder und Bewegungen (animiertes WebP, freigestellt): `entwuerfe/`.
- `tiere2.py greif|kater|eule|welpe|drache`, `tiere3.py glut|frost`: Greif, Begleiter und zwei große Drachen. `regung.py <tier> <Bilder> <Proben> <Breite>`: endlose Ruhe-Bewegung, freigestellt nach `gang_frei/`.
- `held.py 1,2,3,4,5 <Proben> <Breite> t`: Schattenjäger mit den fünf Rüstungen der App (Leder, Eisen, Gold, Kristall, Schatten), jede mit eigener Form. Haltung steht in `POSE`.
- `reiter.py wolf|ross|greif|glut|frost <Rüstung> <Proben> <Breite> t`: derselbe Charakter im Sattel (`RITT`).

## Reittiere in Bewegung (24.12.2026)
- `gang.py wolf|ross stand|lauf <Bilder> <Proben> <Breite>`: baut das Tier einmal (tiere.py) und bewegt es mit einem Skelett. Endlosschleife, Lauf 16 Bilder, Stand 36. Rund 8 s je Bild bei 480 px.
- Mit `frei` am Ende: freigestellt mit Schatten nach `gang_frei/`.
- `gangfilm.py aus.mp4`: setzt beide Tiere zu einem Video zusammen.

## Nacht 25.12.2026: v104 bis v106
- **Zeitalter 9 Eiszeit (v104):** `eis.py` (Gebäude), `dorfe.py` (Bewohner, Umland, Bühne), `ehd.sh`/`nachher7.sh` (Endqualität), `abz9.py`, `einbau9.py`, danach `ein.py eis ehd e <repo>`, `daempfen.py <repo> eis`, `hoehen.py <repo>`.
- **Schattenjäger (v105):** `held2.py` (zweite Fassung mit Gesicht, Haarsträhnen, Händen, Lamellen; `feder|haut` = Schwingen), `heldapp.py` (Hochformat plus Masken für Umhang und Klinge), `heldein.py <repo>` (nach img/held).
- **Monatsbosse (v106):** `bosse.py` (koloss, schlund, stunde, wyrm, maske, gaukler, flakon, kern, waechter), `bossein.py <repo>` (nach img/boss). Zuordnung in app.js: BOSSTYP nach Thema, sonst BOSSBILD nach Bereich.
- **Entwürfe, nicht in der App:** `tiere4.py` (spinne, knochen, tiger, phoenix), `reiter2.py` (Schattenjäger im Sattel).
- Tests: `tools/test/held.py`, `boss.py`, `klick.py`, `hoch.py 8`.

## Proben 25.12.2026, Zweig `tiere2` (nichts davon in der App)
Neuer Stil: echter Körperbau, Fell und Haare als Strähnen, Federn, Schuppen, Studiolicht. Fertige Bilder in `entwuerfe/proben/`.
- **Körper:** `mensch.py` (Netz, Regler und Skelett in numpy; Grundnetz MakeHuman, CC0, in `mh/`), `figur.py` (Haut, Augen, Kleidung als Platten über der Haut), `haar.py`.
- **Schattenjäger und Rüstungen:** `figA.py` (Ritter, Anime, Mischung, Rüstungen `wildnis`, `koenig`, `maschine_`, `neon_`, `schatten_`, `blut_zusatz`, `geist_zusatz`, `lava`, `eis_zusatz`, `drachenritter`, `reiter_auf` für den Sattel), `sets3.py` (`samurai`, `pirat`, `aegypten`; `reif` und `kragen` legen saubere Bänder um Glied oder Hals).
  `python figprobe.py c|a|b|wild|koenig|masch|neon|schatten|blut|geist|lava|eis|drache|samurai|pirat|aegypten <Proben> <Höhe> "(Ziel)" <Breite>`, danach `fignach.py <name> .026` für Hintergrund und Schattenflammen.
- **Tiere:** `tierkit.py` (Klasse `Tier`, Fell, Gefieder, Schuppen, Flughaut, Knochen). Reittiere: `wolf3`, `drache3 feuer|eis`, `knochen3`, `katze3 [panther]`, `pferd3`, `vogel3`, `echse3`, `gefaehrt3`, `gegner3`, Aufruf `<Proben> <Breite>`. Begleiter: `begleiter3.py eule|drachenkind|fuchs|welpe`, `begleiter4.py knochenkatze|geist|phoenix|koloss`.
- **Szenerie:** `szenerie3.py <Proben> <Breite>` (Ägypten, nur das Umland), danach `szenerie3.py dorf <zeitalter> aus.jpg` (setzt ein vorhandenes Dorf hinein).
- **Ägypten als Zeitalter (Stilprobe):** `aegypt.py <gebäude> 5 <Proben> <Breite> t`, alle 13 Gebäude, bisher nur Stufe 5 (`aehd.sh` rendert sie in Endqualität). `szenerie3.py <Proben> <Breite> mauer` rechnet eigene Mauern, Tore, Wege, Teich und Palmengarten, danach `szenerie3.py dorf aegypt aus.jpg` für das ganze Dorf. Unterschied: Die Szenerie tauscht nur das Umland, das Zeitalter hat eigene Gebäude.
- **Feuer:** `feuer.c` (eigene Strömungsrechnung mit Rauch), `feuer.py`. Übersetzen: `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC feuer.c -o libfeuer.so -lm`. Das Drachenfeuer ist auf 2027 verschoben (Strahl saß neben dem Maul), Nebel und Funken nutzen die Rechnung schon.
- Dauer auf 2 Kernen: Figur rund 3 Min, Begleiter 2 bis 4 Min, Reittier 5 bis 12 Min je Bild in Endqualität.
- **Bewegung:** `regung3.py fuchs|eule|geist|wolf|knochen|eisdrache <Bilder> <Proben> <Breite>` bewegt alle Punkte samt Haaren mit einem einfachen Skelett (rund 25 s je Bild), danach `regfilm.py <tier>` für die endlose Schleife als WebP (Fuchs: 480 px, 3 s, rund 850 KB). **Auflösung:** 480 bis 600 px wirkten verpixelt, deshalb ab jetzt rund 1000 px und mehr Proben (`schleifen.sh`). Neue Sitzung: `sh einrichten.sh <Arbeitsordner>`, die Bilderseite liegt dann unter `seite/`. `kachel.py aus.png 110` zeigt alle Proben klein wie im Inventar.

## Tiere je Zeitalter, Entwürfe 25.12.2026 (nichts davon in der App)
- `entwurf5.py <schneeeule|rabe|blutross|flug|drohne|uhrwerk|fledermaus> <Proben> <Breite>` -> `e_<name>.png`, je rund 15 bis 25 s bei 420 px. Bilder in `entwuerfe/proben/e_*.jpg`, Zuordnung in `entwuerfe/Tiere-je-Zeitalter.jpg`.
- Icons ohne Reiter: `ohne` als letztes Wort bei wolf3, katze3, pferd3, vogel3, knochen3, gefaehrt3, echse3, drache3. Anderer Ausschnitt über die Umgebungsvariable `ICON=x,y,z,breite` (in `foto`, tierkit.py).
- `gegner3.py` (Oger) braucht die Dateien in `mh/targets`, die im Repo fehlen.
- Zweite Runde: `entwurf6.py <skorpion|baer|krabbe|yeti> <Proben> <Breite>`. Rabe, Uhrwerk-Vogel und Schnee-Eule sind Reserve (zu viele Vögel).
- Denkmäler: `denkmal.py redner 1,4,8,12 14 380 t` ist die neue Fassung für „Auftreten“ (Redner, 4 Zuhörer je Etappe), Vergleich in `entwuerfe/Denkmaeler.jpg`.

## Für die App gerendert (Nacht auf den 26.12.2026)
Alles freigestellt mit `FREI=1`: durchsichtiger Hintergrund, der Boden fängt nur Schatten. Arbeitsordner wie oben, zwei Kerne ohne Grafikkarte.
- `regung4.py <tier> <Bilder> <Proben> <Breite> [Einzelbilder]`: bewegte Tiere ohne Reiter, Ergebnis `bewegt/<tier>_NNN.png`. Icons 36 Bilder, 14 Proben, 420 px; groß 36 Bilder, 16 Proben, 1000 px. Tiere: echse drachenkind baer eule dampfross krabbe flug drohne panther welpe blutross fledermaus knochen knochenkatze skorpion phoenix tiger yeti, für Events wolf ross adler feuerdrache eisdrache fuchs geist koloss.
- `app_tiere.py <tier> <repo>`: macht daraus `img/tiere/<tier>.webp` (groß), `_i.webp` (Icon 360 px), `_s.webp` (Standbild).
- `held4.py <rüstung> <stand|echse> <Proben> <lange Seite>`: Schattenjäger mit Masken für Umhang (rot) und Klinge (grün). Rüstungen: wild koenig masch neon schatten blut geist lava eis. Danach `app_held.py <repo>`.
- `denkmal.py`, `dhd.sh`: Denkmäler gipfel, baum, redner in Stufe 0 bis 12, danach `app_denk.py <repo>`.
- `dinge.py <namen|alle> <Proben> <Breite> [dorf]`: Gegenstände fürs Inventar, `_m` ist die Farbmaske, `dk_` die Ansicht fürs Dorf. Danach `app_dinge.py <repo>`.
- `denkplatz.py <zeit> <0|1> <Proben> <Breite>`: räumt die drei Plätze vorn im Dorf frei, danach `denkplatz.py ein <repo> <repo mit den alten Bildern>`.
- `app_liste.py <repo>`: trägt ein, welche Bilder da sind (DA, HELD, DINGDA).

## Rendern über Nacht (27.12.2026)
- `laeufer.sh` arbeitet `jobs/*.sh` der Reihe nach ab, `laeufer2.sh` dasselbe mit `jobs2/` (je ein Kern: `taskset -c 1` und `taskset -c 0`, `nice -n 19`). Ein Auftrag ist eine Zeile, zum Beispiel `for s in 2 3; do FREI=1 STUFE=$s bl/bin/python regung4.py wolf 36 12 400; done` oder `bl/bin/python held4.py wild wolf 32 1100`. Abgebrochene Aufträge setzen fort, fertige Bilder werden übersprungen.
- `runde.sh` startet gestoppte Läufer neu, exportiert Fertiges in die App (`export_neu.sh`: Tier-Stufen mit 36 Bildern und Reitbilder), trägt die Listen in begleiter.js ein, committet und pusht auf den Zweig `alltag`. Vor jedem Aufruf muss der Arbeitsordner der App sauber sein, sonst landet Halbfertiges im Commit.
- `halb.sh stop|weiter` hält nur den Läufer auf Kern 0 an. So lief die ganze Testreihe ohne Befund, während der zweite Läufer weiterrechnete.
- `held4.py` kennt jetzt auch die Event-Reittiere wolf, adler, ross, feuerdrache und eisdrache. Stand: 26 Tiere in Stufe 1 bis 3, 54 Reitbilder (Wildnis bis Blutmond).

## Akademie der Wildnis, drei Entwürfe (27.12.2026, Auswahl offen)
- `akad3.py a|b|c <Stufe 1-4> [Proben] [Breite] [t]`: a = Sternwarte der Ältesten, b = Baum des Wissens, c = Höhle der Zeichen. Schreibt `ak_<x>_<Stufe>.png`. Vorschau `10 520` rund 7 s, `40 760` rund 50 s.
- Der erste Entwurf (`akad` in `wild.py`, Lehrhaus) wurde abgelehnt („noch etwas langweilig“). Tafel für Ramsis: `entwuerfe/akademie_wildnis_abc.jpg`.
- `uv(u, d)` rechnet Bildrichtung in Bodenkoordinaten um (u = nach rechts, d = zur Kamera). Was zur Kamera zeigen soll, bekommt `rz=pi/4` und steht lokal bei -y.
- **Gewählt am 27.12., 22:51: b, der Baum des Wissens. Der Hut mit Quaste bleibt das Wahrzeichen.**
- `akadb.py <zeit> <Stufe> [Proben] [Breite] [t]`: derselbe Baum in jedem späteren Zeitalter (koenig, maschine, neon, schatten, blut, geist, lava, eis), Stufen 1, 3, 5. Ein Bauplan (`wbaum`), je Zeitalter Sockel, Materialien, Krone, Laternen und eigene Zutaten (`stil`). Schreibt `ak_<zeit>_<Stufe>.png`. Vorschau `8 420` rund 5 s, `32 600` rund 27 s. Tafel: `entwuerfe/akademie_baum_zeitalter.jpg`.
- Nachgeschärft in der Nacht auf den 28.12. (Wunsch Ramsis): Königreich aus Stein (`steinern`: Balkon mit Zinnen, Treppe, Turm, Bogenbrücke, Blüten), Wildnis wilder (Totem, Schädel, Stoßzähne, Trommel, bemalte Bänder), Neonstadt mit Krone aus Sechseck-Platten, Blutmond mit dunklem Laub, großen Rosen, Ranken und dem Mond der Stufe.
- Endqualität: `sh akhd.sh` rendert alle 27 Bilder freigestellt nach `akhd/<zeit>/akad_<Stufe>.png` (960 px, 14 Proben, rund 45 s je Bild, macht nach Abbruch weiter). In die App: `python akein.py <repo>`, danach `python hoehen.py <repo>` (kennt `akad`). Lichtpunkte fürs Flackern gibt es für die Akademie noch nicht.

## Neues Viertel vor dem Osttor (v110, 28.12.2026)
- Ramsis will das Radio behalten und das Dorf erweitern. Ins Bild passen ohne kleinere Gebäude genau drei neue Felder: (4,1), (4,2), (4,3), also x = 2,5 Raster, y = +0,5 / -0,5 / -1,5 Raster. Die Akademie steht auf (4,1).
- Im Gelände: `L2=3.06*D_` (neue Außenwand im Osten, Tor bei y=0), `YB=1.06*D_` (Rückwand des Viertels). Die alte Ostwand bleibt nur oberhalb von YB, an ihrer Stelle läuft ein Weg bei x=2 Raster. Der Wald wird erst nach dem Würfeln ausgedünnt, damit die übrigen Bäume stehen bleiben. Neue Wände bekommen eigene Startwerte (`S(231)` bis `S(233)`), damit `gelaende` und `vorn` gleich sind.
- Seit 28.12.2026 fertig für alle neun Zeitalter. Maschinenzeit bis Eiszeit: `sh gq.sh 0` und `sh gq.sh 1` (Gelände, Vordergrund, danach die freien Denkmal-Plätze über `denkplatz.py`), dann `python3 gneu_ein.py <repo>`. Das blendet die Denkmal-Plätze ein und dämpft das Umland wie bisher (Blut, Lava, Eis), wobei das Viertel zum Dorf zählt. Vorschau klein: `sh vq.sh 0 dorfm:m`.
- Wichtig: Ohne den Schritt `denkplatz.py` stehen Teich und Haine auf den drei Denkmal-Plätzen und verdecken die Denkmäler (so passiert am 28.12. bei Wildnis und Königreich, behoben).
- In Lava und Eiszeit weicht der Graben an der Ostseite (`ring8`, `ring9` mit `frei=`), die Ostbrücke entfällt. Die Änderungen stehen in `viertel_patch.py` und `viertel_patch2.py` (einmalig benutzt).
- Lichtpunkte der Akademie: `bl/bin/python akfeuer.py <zeit>` schreibt `akfeuer_<zeit>.json` für `FEUER` in `dorf.js`.
- Lootbox-Entwürfe (noch nicht entschieden): `FREI=1 bl/bin/python truhen.py truhe_r,wuerfel_r,fell_r 14 420`.
- Fertig: Wildnis (`wild67.py dorf 0|1 32 2000`) und Königreich (`dorfk.py gelaende 0|1 24 2000`). Bilder nach `img/<zeit>/gelaende.webp` (RGB, Qualität 78) und `vorn.webp` (RGBA, Qualität 80), dann `WEIT` in `dorf.js` erhöhen.
- **Offen:** Maschinenzeit bis Eiszeit (`dorfm.py`, `dorfn.py`, `dorfs.py`, `dorfb.py`, `dorfg.py`, `dorfl.py`, `dorfe.py`) nach demselben Muster. Bis dahin zieht das Umland nicht über `WEIT` hinaus, sobald die Akademie steht.

