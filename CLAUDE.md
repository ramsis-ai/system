# CLAUDE.md

Website „System Statusfenster“. Das Repo ist öffentlich. Die Seite ist statisch und hat keinen Build-Schritt: `index.html`, `style.css` und ES-Module. Die Daten liegen privat in Firebase, nicht im Repo. Was welche Datei tut, steht in `README.md`.

## Regeln

- Live (Zweig `main`) nur nach ausdrücklichem Ja. Gearbeitet wird auf einem eigenen Zweig.
- Keine persönlichen Daten ins Repo: keine Termine, keine Beträge, keine Ziele im Klartext.
- Termine, Beträge und Zahlen nie raten. Fehlt etwas, nachfragen.
- Antworten kurz und auf Deutsch, ohne Gedankenstriche, am Ende ein nächster Schritt, der in unter 5 Minuten startbar ist.

## Tests

- Gebraucht werden Node und Python mit `playwright`, in derselben Version wie der vorhandene Chromium. Die Tests laufen ohne Netz, Firebase wird nachgestellt.
- Ganze Reihe, 42 Läufe: `sh tools/test/alle.sh`. Den Ort des Repos findet das Skript selbst, der Arbeitsordner liegt neben dem Repo (anders mit `T=/pfad sh tools/test/alle.sh`).
- Ergebnis: `ergebnis.txt` im Arbeitsordner, je Lauf eine Zeile `name -> 0 …`, am Ende `FERTIG`. Alles außer `-> 0` ist ein Fehler, das Protokoll dazu steht in `log_<name>.txt`.
- In den Testdateien stehen die festen Pfade `/home/claude/system` und `/home/claude/t`. `alle.sh` schreibt sie beim Kopieren in den Arbeitsordner um. Einzelne Tests deshalb aus dem Arbeitsordner starten, nicht aus `tools/test`.
- Während des Laufs nichts Rechenintensives nebenher, sonst laufen einzelne Tests in die Zeitgrenze.
