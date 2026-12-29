# CLAUDE.md

Website „System Statusfenster“. Das Repo ist öffentlich. Die Seite ist statisch und hat keinen Build-Schritt: `index.html`, `style.css` und ES-Module. GitHub Pages veröffentlicht `main` von selbst: Jeder Push auf `main` ist sofort live. Die Daten liegen privat in Firebase, nicht im Repo. Was welche Datei tut, steht in `README.md`.

## Regeln

1. Live nur nach ausdrücklichem Ja des Nutzers. Ein mehrdeutiges „gern“ reicht nicht. Arbeit immer auf einem eigenen Zweig.
2. Keine persönlichen Daten ins Repo: keine Prüfungstermine, keine Geldbeträge, keine Ziele im Klartext. Solche Werte trägt der Nutzer in der App ein.
3. Termine, Beträge und Zahlen nie raten. Fehlt etwas, nachfragen oder als offen markieren.
4. Vor jedem Aufspielen die ganze Testreihe auf genau dem Stand, der live gehen soll.
5. Neue Kennungen (`id`, `class`, `data-…`) vorher im Code suchen. Zweimal gab es schon Zusammenstöße (`.tst`, `.rub`).
6. Antworten kurz und auf Deutsch, mit einem nächsten Schritt, der in unter fünf Minuten startbar ist. Keine Gedankenstriche.
7. Wird am System gebaut, statt es zu nutzen: ansprechen und die Idee für den Wochenrückblick notieren.
8. Ist etwas unklar, nicht raten: den Nutzer befragen, bis er sich verstanden fühlt. Bei mehreren Wegen eine einfache Regel vorschlagen und wählen lassen.
9. Kein Hinweis auf lange Chats und kein Angebot für einen neuen Chat oder eine Zusammenfassung. In Claude Code fasst das System den Verlauf selbst zusammen. Was bleiben soll, gehört in `README.md` oder in diese Datei.
10. Bilder, Videos und Musik erzeugt Higgsfield. Vorher die Kosten in Credits und das aktuelle Guthaben nennen. Vorlagen wie Screenshots aus Spielen kommen nie ins Repo.

## Tests

- Gebraucht werden Node 22 und Python mit Playwright (Chromium). Zugänge braucht es nicht, Firebase wird im Test ersetzt.
- Fehlt das Python-Paket, der Browser ist aber schon da: `pip install playwright==<Version des vorhandenen Node-Playwright>`, kein `playwright install`.
- Ganze Reihe: `sh tools/test/alle.sh`, 52 Läufe, rund 55 Minuten. Ergebnis in `ergebnis.txt` im Arbeitsordner, jeder Lauf muss mit 0 enden. Das Protokoll je Lauf steht in `log_<name>.txt`.
- Nie zwei Läufe gleichzeitig: Die Tests starten einen eigenen Server auf Port 8123.
- Während der Tests nichts rendern und nichts Rechenintensives nebenher, sonst laufen einzelne Tests in die Zeitgrenze.
- Feste Pfade: In den Testdateien stehen `/home/claude/system` und `/home/claude/t`. `alle.sh` findet das Repo selbst und schreibt die Pfade beim Kopieren in den Arbeitsordner um (Vorgabe: Ordner `t` neben dem Repo, anders mit `T=/pfad sh tools/test/alle.sh`). Einzelne Tests deshalb aus dem Arbeitsordner starten, nicht aus `tools/test`.
- Syntax prüfen: Datei als `.mjs` kopieren und `node --check` darauf. Vorsicht mit Kommentaren mitten in einer langen Zeile, das hat zweimal den Rest der Zeile auskommentiert.

## Aufspielen

1. Nur nach ausdrücklichem Ja (Regel 1) und nach der ganzen Testreihe auf genau diesem Stand (Regel 4). Vor dem Ja sieht der Nutzer Vorschaubilder für Handy und Laptop, erzeugt mit erfundenen Daten.
2. Version erhöhen heißt: `VERSION` in `app.js`, `version.txt` und alle `?v=NNN` in den Imports und in `index.html`.
3. Der Zweig baut auf `main` auf, dann nach `main` schieben.
4. Veröffentlichung prüfen: `gh api repos/ramsis-ai/system/deployments`, dann `…/deployments/<id>/statuses`.
5. Den Nutzer bitten, die Versionsnummer in der App zu bestätigen. Sie steht ganz unten in der App.
