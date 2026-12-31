# Rezept: ein Zeitalter oder eine Welt im neuen Look bauen

Erprobt an der Wildnis (v123, 30.12.2026). Erzeugt wird mit Higgsfield (`seedream_5_5`, 1,5 Credits je Bild, auch beim Überarbeiten). Vorher Kosten und Guthaben nennen (Regel 10 in `CLAUDE.md`).

## Was zu einem Zeitalter gehört

- 15 Gebäude: `rathaus akad arena bank bib brunnen dojo farm festung halle kino oper radio schatz wunder`
- Stufen wie im alten Ordner des Zeitalters (`ls img/<zeit>`): Wildnis 1 bis 4 (`akad` und `wunder` ohne 2), Königreich und Maschinenzeit 1 bis 5, Neonstadt und Schattenreich 1, 3, 5. Welche Stufen das Dorf zeigt, steht in `ZEIT[..].st` in `dorf.js`.
- `bauplatz_1` und ein Licht für die Nacht (Wildnis: Fackel)
- Landschaft neu malen (Abschnitt „Landschaft neu malen“, ein Bild). Bühne und Bewohner sind noch überall im alten Look

## Ablauf

1. **Erst die Probe.** Vier Gebäude in der höchsten Stufe erzeugen, einpassen und ins echte Dorf setzen, Vorschau in Handygröße. Sind sie dort nicht auf einen Blick zu unterscheiden, den Text ändern, nicht in Menge erzeugen. Jede neue Welt gegen die bestehenden Zeitalter halten: Sie muss sich in Farbe und Umriss klar unterscheiden (Wolkeninsel gegen Götterreich, Wildnis gegen Urzeit).
2. **Höchste Stufe aller Gebäude** mit der Vorlage unten. Stilvorlage: das Rathaus des Königreichs in der höchsten Stufe (große Fassung aus `img/koenig/hd/`), einmal mit `media_upload` hochladen.
3. **Frühere Stufen** als `use_case: edit`, Vorlage ist die Auftragsnummer (`job_id`) der höchsten Stufe desselben Gebäudes. `medias[].value` nimmt die Auftragsnummer direkt, ein Upload ist nicht nötig.
4. Höchstens 6 Aufträge je Paket, zwischen den Paketen 30 bis 60 Sekunden. Die Listen als JSON in der Higgsfield-Sandbox ablegen und mit `requests: {"ref": "sandbox:~/<ordner>/<datei>.json#/requests"}` senden.
5. `jobs_wait` in Gruppen zu 12, dann `python3 -I hol.py <liste> <roh> <Sitzungsprotokoll.jsonl>`.
6. Freistellen: `python3 -I frei_haus.py <roh> <frei> ""` (rembg, Modell `isnet-general-use`, kostet keine Credits).
7. Einpassen: `python3 -I fit_alle.py <frei> <aus> 0.70`. Die Platte kommt mittig auf den Standplatz, je Gebäude gilt ein Maßstab für alle Stufen. Danach `python3 -I ordnung.py <aus>`: Higgsfield liefert die Stufen nicht immer in der bestellten Größe. Stimmt die Reihenfolge nicht, die Dateien tauschen (auch in `hd/`, `frei/`, `roh/` und in `masse.json`). Bei der Wildnis war das bei fünf Gebäuden nötig.
8. Lichter: `python3 -I fackeln.py <aus> <licht_frei.png> <fertig>` setzt ein Licht (Stufe 1 und 2) oder zwei (ab Stufe 3) an den Plattenrand und schreibt `feuer.json`. Dessen Inhalt kommt als `FEUER.<zeit>` nach `dorf.js`.
9. Übersicht aller Stufen ansehen (`blatt.py`), Fehlgriffe neu erzeugen.
10. Einbau: Bilder nach `img/<zeit>/` und `img/<zeit>/hd/`, den Zähler `?b=N` in `bildUrl` (`dorf.js`) erhöhen, `python3 tools/3d/blender/hoehen.py <repo>` misst `HOEHE` neu. Dann Vorschau, ganze Testreihe, Go.

## Maße

- Kachel 480 x 480 (groß 960 x 960), durchsichtiger Hintergrund.
- Standplatz bei 50 % der Breite und 71,93 % der Höhe, Festung 75,34 % (aus `bild` in `dorf.js`).
- Die Platte ist 0,70 Kachelbreiten breit. Hohe Gebäude werden kleiner, damit oben nichts abgeschnitten wird (Funkturm 0,60).

## Text für die höchste Stufe

> Isometric 3D game building asset for a mobile game, must be instantly recognisable at tiny thumbnail size. Same three-quarter camera angle from above, same stylized hand-crafted look as the reference image, but do not copy its castle architecture. **[Stil der Welt in einem Satz: Materialien, was nicht vorkommen darf]**. The building: **[Gebäude in einem Satz]**. COMPOSITION: one single big chunky building with a bold simple silhouette that covers almost the whole round base plate; the base plate is a low disc of **[Boden der Welt]** with only a narrow visible rim; no fence around the plate, no scattered small huts, at most two small props. COLOUR: saturated, cheerful colours with strong contrast, **[Grundfarbe der Welt]**, and one dominant signature colour: **[Erkennungsfarbe]**. EMBLEM: **[ein riesiges Symbol]**, oversized, about a third of the building's size, clearly readable. Rich materials, soft ambient occlusion, clear contact shadows, warm key light from the upper left. Centered, fully visible with margin, plain flat mid-grey background, no text, no people.

`use_case: places`, `aspect_ratio: 1:1`, Stilvorlage als `image_references`.

Was nicht funktioniert hat: kleine Hütten mit Zaun, Nebenhütten und Lagerfeuern. In Handygröße waren die 15 Gebäude dann nicht zu unterscheiden.

## Text für frühere Stufen

> Keep the exact same camera angle, the same round base plate at exactly the same size and position in the frame, the same lighting, the same stylized 3D art style and the same plain flat mid-grey background as the reference image. Replace the building by an EARLIER, SMALLER construction stage of the same **[Gebäude]** in the same **[Stil]**. **[Stufe]** The emblem stays big and clearly readable. Same signature colour (**[Farbe]**) and the same emblem: **[Symbol]**. Saturated cheerful colours. No fence, no extra huts, no text, no people.

- Stufe 1 von 4: `STAGE 1 of 4, the humble beginning: a tiny, very simple one-room version, only about one third as wide and one third as tall as in the reference, most of the plate is bare ground. The emblem is almost as big as the little building itself.`
- Stufe 2 von 4: `STAGE 2 of 4: a modest version, about half the size of the reference, simple shapes, few decorations.`
- Stufe 3 von 4: `STAGE 3 of 4: almost finished, about three quarters of the size of the reference, most parts present but fewer decorations and no upper storey or extra towers yet. The emblem is nearly full size.`

Bauplatz: dieselbe Vorlage, Gebäude und Symbol entfernen, stattdessen Pfosten, ein niedriges Gerüst, Stapel Baumaterial. Licht: ein einzelnes Teil (Fackel, Laterne) groß im Bild, ohne Platte, grauer Grund.

## Wildnis: Farbe und Symbol je Gebäude

| Gebäude | Erkennungsfarbe | Symbol |
|---|---|---|
| rathaus | Türkisgrün | Stierschädel mit Stoßzähnen, Kristall auf der Spitze |
| akad | Königsblau | Schriftrolle mit Feder |
| arena | rote Wimpel | goldener Pokal |
| bank | Smaragdgrün | Goldmünze |
| bib | Cyan-Runen | Steinbuch |
| brunnen | türkises Wasser | Holzfisch |
| dojo | rotes Dach | Sonnenuhr |
| farm | Apfelrot und Grün | roter Apfel |
| festung | dunkelrote Banner | Schädel mit gekreuzten Schwertern |
| halle | Orange | Steinhantel |
| kino | Violett | Filmrolle, Leinwand mit Höhlenmalerei |
| oper | Rot und Grün | drei Masken |
| radio | gelbe Wimpel | zwei Hörner als Lautsprecher |
| schatz | Purpur | offene Schatztruhe |
| wunder | Blattgrün, Magenta-Kristalle | Baumhaus mit Fernrohr |

Die Symbole bleiben in jeder Welt dieselben Gegenstände (Apfel, Münze, Hantel, Buch), nur im Material der Welt. So findet man jedes Gebäude in jedem Zeitalter wieder.

## Was die Wildnis gekostet hat

60 verwendete Bilder (58 Gebäude, Bauplatz, Fackel) zu 1,5 Credits sind 90 Credits. Dazu 15 Bilder der ersten, verworfenen Probe: 22,5 Credits. Zusammen 112,5 Credits.

## Lehren aus dem Königreich

- Erst in `ZEIT[a].st` (`dorf.js`) nachsehen, welche Stufen das Dorf zeigt. Ab dem Königreich sind das nur 1, 3 und 5. Die Stufen 2 und 4 nicht erzeugen.
- Der allgemeine Text für frühere Stufen ergab fast gleiche Bilder. Besser je Gebäude aufzählen, was noch fehlt (Türme, Anbau, Kuppel, Stockwerk).
- Ist die Stufe 3 kleiner als die Stufe 1, die beiden Bilder tauschen (`ordnung.py` meldet das).
- Eine helle Steinplatte kann beim Freistellen verloren gehen (Arena, Stufe 1). Dann die Ellipse der Platte aus dem Originalbild wieder in die Deckkraft einsetzen.
- Laternen sind höher als Fackeln: `fackeln.py` bekommt als vierten Wert die Höhe der Flamme (Königreich 0.34).

- Deko: Blaue Stoffe und dunkle Öffnungen (Zelteingang) werden beim Freistellen löchrig. Danach die blauen und goldenen Stellen und die Öffnung aus dem Originalbild wieder deckend machen und auf Grün und auf Dunkelblau ansehen.

## Was das Königreich gekostet hat

47 verwendete Bilder (45 Gebäude, Bauplatz, Laterne) zu 1,5 Credits sind 70,5 Credits. Dazu 9 nicht gebrauchte Bilder früherer Stufen: 13,5 Credits. Zusammen 84 Credits.

Frisur (11 Bilder), Panzerbär und Eule (3 Bilder, ein Fehlversuch) und 7 Reitbilder: 21 Bilder, 31,5 Credits. Deko (5 Bilder): 7,5 Credits. Königreich insgesamt: 123 Credits.

## Lehren aus der Maschinenzeit

- Eine graue Platte auf grauem Grund verschwindet beim Freistellen teilweise. Reihenfolge deshalb: `frei_haus.py`, `dicht.py` (Löcher in Mauern), `platte.py` (runde Platte wieder einsetzen), `hell.py` (zu dunkle Gebäude aufhellen), dann `fit_alle.py`.
- `fit_alle.py` braucht für 45 Bilder rund acht Minuten. Schneller geht es, wenn jedes Gebäude einen eigenen Ordner bekommt und vier Läufe nebeneinander arbeiten. Danach die `masse.json` zusammenführen.
- Bei frühen Stufen ins Bild schauen, ob das Symbol noch da ist und nicht größer ist als in der höchsten Stufe.
- Glutlampe: Höhe der Flamme für `fackeln.py` 0.28.
- Dächer und Symbole: rathaus Blau mit Zahnrad und Kristall, farm grünes Glas mit Apfel, kino Violett mit Filmrolle, halle Orange mit Hantel, akad Dunkelblau mit Baum, arena Sandring mit Pokal, bank Grün mit Münze, bib Türkis mit Buch, brunnen Kupferbecken mit Herz, dojo Weinrot mit Uhr, festung Schwarz mit Schwertern, oper goldene Kuppel mit Masken, radio Gelb mit Hörnern, schatz Purpur mit Truhe, wunder rosa Ballon mit Karten und Fernrohr.

## Was die Maschinenzeit gekostet hat

Gebäude 49 Bilder (45 verwendet, drei ersetzte, ein verworfenes Rathaus): 73,5 Credits. Bauplatz und Lampe 3 Credits, Frisur (11 Bilder) 16,5 Credits, Deko (5 Bilder) 7,5 Credits. Zusammen 100,5 Credits.

## Lehren aus der Neonstadt

- Stil: `Cheerful neon future city style: smooth rounded glossy white and pale silver panels combined with big dark blue tinted glass windows, thick bright glowing neon tubes along the edges, small holographic accents, no castle parts, no stone, no brick, no gothic shapes, no overall purple tint`. Platte: `a low disc of dark blue glossy tiles with a thin glowing cyan light ring at the edge`.
- Die Umgebung der Neonstadt ist violett und dunkel. Weiße Häuser heben sich davon ab, violette nicht.
- Für Stufe 1 je Gebäude ein eigenes kleines Ding beschreiben (Pflanzring, Bücherkiosk, Leinwand auf Füßen). Dann sind die Stufen klar verschieden.
- `platte.py` braucht die höchste Stufe im selben Ordner, sonst macht es nichts. Meldet es „Ellipse der höchsten Stufe“, das Ergebnis ansehen: Steht die Platte in Stufe 1 anders im Bild, kommt ein grauer Halbmond dazu. Dann die Fassung davor nehmen.
- Ist die Platte in Stufe 1 schmaler als in Stufe 5 (`masse.json`), das freigestellte Bild vor dem Einpassen vergrößern.
- Zeigt die Platte mehr von oben (Brunnen), mit 0.67 statt 0.70 einpassen, sonst ragt sie unten heraus.
- Freistellen und Einpassen je Gebäude in einem eigenen Ordner, vier nebeneinander: zusammen rund zwei Minuten.
- Lichtkugel: Höhe des Lichts für `fackeln.py` 0.24.

## Was die Neonstadt gekostet hat

50 Bilder: 45 Gebäude, Bauplatz, Lichtkugel und 3 ersetzte (Kino 1, Festung 1, Brunnen 3). Zu 1,5 Credits sind das 75 Credits. Dazu Deko (5 Bilder) 7,5 Credits und Frisur (11 Bilder) 16,5 Credits. Zusammen 99 Credits.

## Lehren aus dem Schattenreich

- Erst die Stimmung klären, dann in Menge erzeugen. Die erste Fassung (violetter Mondstein, Pilze, Mondsicheln) wirkte nach Hexen und Zauberei. Sie ist fertig und für das Zeitalter Magie (2029) vorgesehen. Vor dem zweiten Anlauf gab es drei Richtungen als je ein Rathaus auf einem Blatt, das kostete 4,5 Credits und hat sofort entschieden.
- Stil: schwarzer, kantiger Obsidian, Klingen und Zacken, dünne violett leuchtende Risse, violettblaue Flammen. Ausdrücklich verbieten: Pilze, Monde, Spitzhüte, Sterne, Pastellfarben, Schädel. Die Erkennungsfarbe sitzt auf Dach und Symbol, sonst verschwimmen die schwarzen Häuser.
- Der Boden darf nicht schwarz sein, sonst verschwinden die Häuser: nebliges Schiefergrau.
- Stufe 1 aus dem leeren Bauplatz erzeugen, nicht aus dem fertigen Haus. Auch Stufe 3 wird so klarer verschieden (Farm, Halle).
- Bilder aus dem Bauplatz haben alle dieselbe Platte an derselben Stelle. Deshalb nicht `platte.py` nehmen (es setzte einen grauen Halbmond darunter), sondern die Maske der Platte einmal vom saubersten Bild holen und überall einsetzen.
- Auch die Stufe 1 muss ein Haus sein und mindestens 60 hoch (`HOEHE`). Die erste Wunderkammer war nur ein Schrank mit 51, das hat `v116.mjs` gemeldet.
- Die Platte der Stufe 1 ist größer als die der Stufe 5. Vor `fit_alle.py` alle Stufen eines Gebäudes auf dieselbe Plattenbreite bringen, sonst wirkt das fertige Haus zu klein.
- Graue Reste rund um schwebende Kristalle, Flammen und Rauch auf Ocker ansehen und entfernen. Lichtkugel: Höhe des Lichts für `fackeln.py` 0.13.

## Was das Schattenreich gekostet hat

53 Bilder: 45 Gebäude, Bauplatz, Lichtkugel, Landschaft und 5 ersetzte (Farm 3, Halle 1 und 3, Rathaus 1, Wunderkammer 1). Zu 1,5 Credits sind das 79,5 Credits. Dazu die beiden anderen Richtungen der Auswahl 3 Credits. Zusammen 82,5 Credits, ohne die Magie-Fassung. Figur mit neuer Frisur und Deko fehlen noch. Die drei Landschaften für Wildnis, Königreich und Maschinenzeit kosteten zusammen 4,5 Credits.

## Denkmäler

- Der Ring mit den Etappensteinen kommt aus den vorhandenen Bildern, Higgsfield liefert nur die Mitte. `tools/bilder/denk/setz.py` legt sie auf den Ring.
- Erzeugt wurden nicht alle Stufen: Zwischenstufen entstehen aus der Nachbarstufe, gleichmäßig höher gezogen. Beim Berg immer das ganze Bild samt eigener Platte ziehen, nie den Berg ausschneiden und auf eine fremde Platte setzen. Das gab helle Streifen im Gras.
- Kosten: 25 Bilder, 37,5 Credits.

## Landschaft neu malen (v138, erprobt an der Neonstadt)

Ein Bild je Zeitalter, 1,5 Credits. `gelaende.webp` mit `vorn.webp` darüber auf 2000 × 1500 legen (oben und unten je ein Streifen Rand), als Vorlage hochladen und mit `use_case: edit`, 4:3, verlangen: gleicher Aufbau, jede Straße, jedes Feld, Mauer und Tore an derselben Stelle, leere Felder bleiben leer, nur der Look neu. Danach auf 2000 × 1500 rechnen, den Rand abschneiden (Zeilen 33 bis 1466), Helligkeit weich an das alte Bild angleichen und beide Bilder übereinanderlegen, um das Raster zu prüfen. `vorn.webp` bekommt die neuen Farben mit der alten Maske. In v139 genauso für Wildnis, Königreich, Maschinenzeit und Schattenreich gemacht: Der Versatz lag bei höchstens 2 Bildpunkten. Higgsfield malt gern eine helle Ecke oben links und wird zu braun, deshalb die Helligkeit über die Fläche ausgleichen, etwas aufhellen und beim Königreich Grün anheben. Das soll jedes weitere Zeitalter bekommen.

## Ränge (v138)

Je Rang ein Stern (1:1) und ein flacher Ring (4:3) mit einer einfachen Schablone als Vorlage, damit alle Ringe dieselbe Lage haben. Freistellen mit `rembg`, bei Silber danach Löcher füllen. Sterne brauchen einen dunklen Rand, sonst gehen Silber und Göttlich vor hellen Häusern unter.

## Figur, Tiere, Bewohner und Platz (v140)

- Rüstung: ein Bild mit der stehenden Figur (1,5 Credits). Danach Reitbilder, je zwei Reittiere auf einem Blatt, mit der stehenden Figur und den Tieren als Vorlage. Auf jedem Blatt Waffe und Hände zählen: Beim Königreich auf dem Schwebe-Bike schwebte ein zweites Schwert.
- Zeitalter teilen sich die Tiere: Zuerst alle Tiere einmal neu, dann erst die Reitbilder, sonst sieht das Tier mit und ohne Reiter verschieden aus.
- Freistellen mit `isnet-general-use` und dazu alles, was sich klar vom grauen Grund abhebt, sonst fehlen Klingen, Umhangzipfel und Schwanzspitzen. Umhang und Klinge trennt Segment Anything mit Punkten aus einem Raster.
- Tiere bewegen: `tools/bilder/tiere/bewegen.py` mit einer Teileliste je Tier. Kopf, Schwanz und Flügel drehen sich höchstens um 2 bis 7 Grad, Beine stehen still, Schwebendes hebt sich im Ganzen.
- Bewohner: vier Leute zweimal, stehend und jubelnd oder gehend, auf einem Blatt je Zeitalter. unterer Rand der Schuhe bei 88,5 Prozent der Bildhöhe, die Mitte zwischen den Füßen steht dann auf dem Punkt (85,6 Prozent).
- Platz (`buehne`): das alte Bild als Vorlage, „gleicher Aufbau, runder Platz an derselben Stelle“. Danach passen die Lichtpunkte in `Buehne.LAMPEN` ohne Änderung.
- Kosten: zusammen 66 Credits für fünf Zeitalter, davon Neonstadt 12 und Deko fürs Schattenreich 1,5.
