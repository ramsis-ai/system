# Zeitalter-Plan 2027 bis 2029

Stand 31.12.2026. Dieser Plan ersetzt alle früheren Reihenfolgen und Wunschlisten. Noch nicht eingebaut: Live läuft die Reihe 2027 mit neun Zeitaltern (bis Eiszeit).

| Nr. | Stufen | ab XP der Saison | 2027 Klassik | 2028 Zeitreise | 2029 Fantasie |
|---|---|---|---|---|---|
| 1 | 1 bis 3 | 0 | Wildnis | Urzeit | Schatzhöhle |
| 2 | 4 bis 6 | 600 | Königreich | Ägypten | Unterwasserstadt |
| 3 | 7 bis 9 | 2.100 | Maschinenzeit | Antike | Dschungel |
| 4 | 10 bis 12 | 4.500 | Neonstadt | Wikinger | Pilzwald |
| 5 | 13 bis 15 | 7.800 | Schattenreich | Wüstennächte | Schach |
| 6 | 16 bis 18 | 12.000 | Blutmond | Samurai | Zaubertheater |
| 7 | 19 bis 21 | 17.100 | Geisterheer | Piraten | Musikbühne |
| 8 | 22 bis 24 | 23.100 | Lava | Wilder Westen | Magie |
| 9 | 25 bis 27 | 30.000 | Eiszeit | Jahrmarkt | Drachen |
| 10 | 28 bis 30 | 37.800 | Weltenbaum | Sturmburg | Weltraum |
| 11 | 31 bis 33 | 46.500 | Himmelsreich | Spielhalle | Lebkuchen |
| 12 | 34 bis 36 | 56.100 | Zeitreich | Feuerwerk | Schwarzgold |

## Regeln (Entscheidungen Ramsis, 31.12.2026)

- Jedes Jahr hat eine eigene Reihe mit zwölf Zeitaltern zu je drei Stufen. Richtwert im Normalfall: ein Zeitalter im Monat, im Jahresschnitt. Die ersten gehen schneller, die späten dauern länger.
- Am 01.01. beginnt alles bei 0 mit dem ersten Zeitalter der neuen Reihe. Erreichte Zeitalter bleiben als Aussehen wählbar, so entsteht eine Sammlung.
- Die XP je Stufe bleiben, wie sie sind (`townXp` in stand.js).
- Jedes neue Zeitalter kommt komplett: 15 Gebäude in drei Stufen, Bauplatz, Landschaft, Nachtlichter, Deko, Figur mit Rüstungen, ein Begleiter, ein Reittier.
- Schattenreich, Blutmond, Geisterheer, Lava und Eiszeit werden wie Wildnis bis Neonstadt mit Higgsfield neu entworfen, samt Tieren.
- Abschluss 2027 ist das Zeitreich, ein Marmorpalast mit Portal: Von dort startet 2028 die Zeitreise. Schwarzgold ist der Abschluss von 2029. Samurai wird ein richtiges Zeitalter (2028), das Aussehen bleibt auch über die Samurai-Rüstung wählbar.

## Noch offen

- Kristallreich bleibt als Idee für 2030, der Entwurf liegt vor.
- Nachholregel, vorgeschlagen: Jedes geschaffte Zeitalter im neuen Jahr schaltet das nächste verpasste aus dem Vorjahr frei.
- Dschungel und Pilzwald in 2029 sind bestätigt (31.12.2026), Weltenbaum und Himmelsreich sind dafür nach 2027 gerückt.
- Ideen für 2030: Traumwelt, Spielzeugland, Kürbisfest, Ödland, Kristallreich.

## Stil je Zeitalter (31.12.2026)

- Schattenreich: schwarzer Obsidian, Klingen, violettblaues Feuer. Keine Totenköpfe. Gebaut in v139.
- Blutmond: finstere Gotik in Blutrot, Kathedrale, Spitzbögen, Ketten, roter Mond.
- Geisterheer: Unterwelt mit Totenköpfen, Knochen und Krallen.
- Magie (2029): violetter Mondstein, Pilze, Mondsicheln. Alle 15 Gebäude in drei Stufen, Bauplatz, Licht und Landschaft sind schon erzeugt.
- Jedes überarbeitete Zeitalter bekommt auch eine neu gemalte Landschaft.

## Reihenfolge beim Bauen

1. 2027: Schattenreich (fertig in v139), Blutmond, Geisterheer, Lava, Eiszeit im neuen Look, jeweils bevor es erreicht wird.
2. Bis Ende August 2027: Weltenbaum, Himmelsreich und der Abschluss. Sie hängen hinten an, es muss nichts umgerechnet werden.
3. Bis Ende 2027: die Reihe 2028. Von der Sturmburg gibt es vier Gebäude als Entwurf.
4. Technik vor dem 01.01.2028: Reihe je Saison (`ZEIT` in dorf.js gilt heute für alle Jahre), Zeitalter überall als Kennung statt als Nummer speichern (`ui.geb.u`, `ui.geb.uw`, `equip.ruest`, `z` der Tiere), die Chronik nach der Reihe ihres Jahres lesen, eigener Test.
