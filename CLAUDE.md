# CLAUDE.md

Website „System Statusfenster“. Das Repo ist öffentlich. Die Seite ist statisch und hat keinen Build-Schritt: `index.html`, `style.css` und ES-Module. GitHub Pages veröffentlicht `main` von selbst: Jeder Push auf `main` ist sofort live. Die Daten liegen privat in Firebase, nicht im Repo. Was welche Datei tut, steht in `README.md`.

## Regeln

1. Live nur nach ausdrücklichem Ja des Nutzers. Ein mehrdeutiges „gern“ reicht nicht. Arbeit immer auf einem eigenen Zweig. Ausnahme (Nutzer, 30.12.2026): Werden nur vorhandene Bilder verbessert oder detaillierter und ändert sich sonst nichts Großes, darf die Version nach voll grüner Testreihe ohne Rückfrage live. Regeln, Punkte, Texte, Daten und Neues (auch neue Deko im Shop) warten immer auf sein Ja.
2. Keine persönlichen Daten ins Repo: keine Prüfungstermine, keine Geldbeträge, keine Ziele im Klartext. Solche Werte trägt der Nutzer in der App ein.
3. Termine, Beträge und Zahlen nie raten. Fehlt etwas, nachfragen oder als offen markieren.
4. Vor jedem Aufspielen die ganze Testreihe auf genau dem Stand, der live gehen soll.
5. Neue Kennungen (`id`, `class`, `data-…`) vorher im Code suchen. Zweimal gab es schon Zusammenstöße (`.tst`, `.rub`).
6. Antworten kurz und auf Deutsch, mit einem nächsten Schritt, der in unter fünf Minuten startbar ist. Keine Gedankenstriche.
7. Wird am System gebaut, statt es zu nutzen: ansprechen und die Idee für den Wochenrückblick notieren.
8. Ist etwas unklar, nicht raten: den Nutzer befragen, bis er sich verstanden fühlt. Bei mehreren Wegen eine einfache Regel vorschlagen und wählen lassen.
9. Kein Hinweis auf lange Chats und kein Angebot für einen neuen Chat oder eine Zusammenfassung. In Claude Code fasst das System den Verlauf selbst zusammen. Was bleiben soll, gehört in `README.md` oder in diese Datei.
10. Bilder, Videos und Musik erzeugt Higgsfield. Vorher die Kosten in Credits und das aktuelle Guthaben nennen. Vorlagen wie Screenshots aus Spielen kommen nie ins Repo.

## Higgsfield

- Verbunden über den Konnektor „Higgsfield MCP“. Vor jeder Erzeugung die Kosten (`estimate_image_cost`, `estimate_audio_cost`, `estimate_video_cost`) und das Guthaben (`balance`) nennen (Regel 10).
- Preise am 30.12.2026: ein Bild 1,5 Credits, neu wie überarbeitet (`seedream_5_5`), Ton von 2 Sekunden 1 Credit (`mirelo_text_to_sfx_2`), Musik von 60 Sekunden rund 9 Credits (`elevenlabs_music_v2_5`), Animation von 5 Sekunden aus einem Bild 35 Credits (`seedance_2_6`). Preise ändern sich, deshalb immer neu abfragen.
- Eigene Bilder als Vorlage: `media_upload`, dann die Datei mit `curl -X PUT` an die gelieferte Adresse, dann `media_confirm`. Dafür muss `upload.higgsfield.ai` in der Umgebung erlaubt sein. Ergebnisse liegen auf `d8j0ntlcm91z4.cloudfront.net`.
- Mehr als sechs Aufträge auf einmal wurden schon mit „Out of credits“ abgewiesen, obwohl Guthaben da war. Die abgewiesenen noch einmal senden.
- Töne kommen als WAV (48 kHz, mono). Vor dem Einbau Stille abschneiden, Lautstärke angleichen und als MP3 (mono, 96 kbit/s) nach `snd/` legen. Die App lädt sie über `ton.js`.
- Überarbeitete Bilder brauchen vor dem Einbau einen durchsichtigen Hintergrund und müssen zu den übrigen Bildern passen. Bewährt: das vorhandene Bild als Stilvorlage mitgeben, einen glatten grauen Hintergrund verlangen und hier mit `rembg` (Modell `isnet-general-use`) freistellen, das kostet keine Credits.

## Zeitalter und Welten bauen

- Rezept, Texte und Werkzeug: `tools/bilder/welt/rezept.md`. Erprobt an der Wildnis (v123). Reihenfolge danach: Königreich, Maschinenzeit, Neonstadt, Schattenreich, später die neuen Welten aus der Wunschliste in `README.md`.
- Neu bauen, nicht überarbeiten. Ein Zeitalter erst komplett fertig machen (Gebäude in allen Stufen, Bauplatz, Nachtlicht, dann Deko und Figur), bevor das nächste beginnt.
- Neues immer gegen die bestehenden Zeitalter prüfen: erst vier Gebäude ins echte Dorf setzen und in Handygröße ansehen, dann in Menge erzeugen. Jede Welt muss sich in Farbe und Umriss klar von den anderen unterscheiden.
- Als Vorlage nimmt `medias[].value` auch die Auftragsnummer (`job_id`) einer früheren Erzeugung, ein Upload ist dann nicht nötig.
- Budget (vereinbart am 31.12.2026, vorher 410): Serien laufen höchstens, bis das Guthaben auf 100 Credits gefallen ist. Dann anhalten und Bescheid geben. Nach jedem Zeitalter eine Liste geben: was dazugehört und was es gekostet hat.

## Tests

- Gebraucht werden Node 22 und Python mit Playwright (Chromium). Zugänge braucht es nicht, Firebase wird im Test ersetzt.
- Fehlt das Python-Paket, der Browser ist aber schon da: `pip install playwright==<Version des vorhandenen Node-Playwright>`, kein `playwright install`.
- Ganze Reihe: `sh tools/test/alle.sh`, 72 Läufe, drei nebeneinander, rund 25 Minuten (`N=1` davor: alle nacheinander, rund 65 Minuten). Ergebnis und Dauer in `ergebnis.txt` im Arbeitsordner, jeder Lauf muss mit 0 enden. Ein gescheiterter Lauf wird am Ende einmal allein wiederholt, beide Ergebnisse bleiben stehen: nachsehen, warum er zuerst scheiterte. Das Protokoll je Lauf steht in `log_<name>.txt`.
- Nie zwei Testreihen gleichzeitig. `alle.sh` gibt jedem Lauf einen eigenen Ordner und einen eigenen Port ab 8201. Von Hand gestartete Tests nutzen alle Port 8123, davon also immer nur einen.
- Während der Tests nichts rendern und nichts Rechenintensives nebenher, sonst laufen einzelne Tests in die Zeitgrenze.
- Feste Pfade: In den Testdateien stehen `/home/claude/system` und `/home/claude/t`. `alle.sh` findet das Repo selbst und schreibt die Pfade beim Kopieren in den Arbeitsordner um (Vorgabe: Ordner `t` neben dem Repo, anders mit `T=/pfad sh tools/test/alle.sh`). Einzelne Tests deshalb aus dem Arbeitsordner starten, nicht aus `tools/test`.
- Syntax prüfen: Datei als `.mjs` kopieren und `node --check` darauf. Vorsicht mit Kommentaren mitten in einer langen Zeile, das hat zweimal den Rest der Zeile auskommentiert.

## Aufspielen

1. Nur nach ausdrücklichem Ja (Ausnahme in Regel 1) und nach der ganzen Testreihe auf genau diesem Stand (Regel 4). Vor dem Ja sieht der Nutzer Vorschaubilder für Handy und Laptop, erzeugt mit erfundenen Daten.
2. Version erhöhen heißt: `VERSION` in `app.js`, `version.txt` und alle `?v=NNN` in den Imports und in `index.html`.
3. Der Zweig baut auf `main` auf, dann nach `main` schieben.
4. Veröffentlichung prüfen: `gh api repos/ramsis-ai/system/deployments`, dann `…/deployments/<id>/statuses`.
5. Den Nutzer bitten, die Versionsnummer in der App zu bestätigen. Sie steht ganz unten in der App.
6. Danach eine kurze Liste „Neu in vNNN“ geben: was neu ist und wo es in der App steht. Sind mehrere Versionen an einem Tag gekommen, am Ende des Tages eine Übersicht über alle.
