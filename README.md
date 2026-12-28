# System Statusfenster

Privates Fortschrittssystem von Ramsis. Code öffentlich, Daten privat in Firebase (Google-Login, nur eigene Nutzer-ID).

- `index.html`, `style.css`: Oberfläche
- `app.js`: Login, Speichern (Firestore `users/{uid}`), Eintragen, Aufgaben
- `engine.js`: Rechnet Level, XP, Gold, Streaks, Wochen wie das Sheet „Fortschritt“
- `base.js`: Basis (Dorf), `dorf.js`: Zeitalter, Bilder und Abzeichen, `stand.js`: Level der Gebäude, Meistersterne, Umland, Chronik (reine Rechnung). Zweiter Tipp auf ein Gebäude oder seine Karte springt zur Rubrik (`RUBRIK` in base.js, Ziele in `RUBZIEL` in app.js, Test `tools/test/rubrik.py`). Der Zeiger wird im Dorf erst beim Ziehen festgehalten (`fang` in base.js): Am Handy ist das Dorf von Anfang an vergrößert, vorher ging dort jeder Tipp ans Bild statt ans Gebäude. Mit der Akademie ist der Handy-Ausschnitt etwas breiter (1004 statt 968)
- `merge.js`: Stände zusammenführen (mehrere Geräte) und mit Sicherungen vergleichen
- `tiere.js`: Zeichnungen für Haustiere und Reittiere
- Akademie (v110): eigenes Gebäude für Studium und Karriere ab der Saison 2027, in jedem Zeitalter der „Baum des Wissens“ (`img/<zeit>/akad_<stufe>.webp`). Im alten Raster war kein Feld frei, deshalb gibt es ein neues Viertel vor dem Osttor mit den Feldern (4,1) bis (4,3), die Akademie steht auf (4,1). Das Gelände-Bild muss das Viertel zeigen: `WEIT` in `dorf.js` nennt das letzte Zeitalter, für das es so ein Bild gibt, weiter zieht das Umland nicht. Seit 28.12.2026 haben alle neun Zeitalter das Viertel (`WEIT = 8`), die drei Denkmal-Plätze bleiben im Gelände frei (`ab`/`bis` in `BUILD`, `gibt`, `imJahr` in `stand.js`). Zählt Lernblock, Probefragen, Vorlesung, Prüfung, Abgabe, Schritt Auslandssemester (`AKAD`), die Bibliothek ab 2027 den Rest von „Geist“. Test `tools/test/v110.mjs`
- `studium.js`: Studium mit Türmen (Tabelle einlesen, Stand, Tempo) und Text-Eintrag: „Fach, Thema, 90 Min“ wird zu Ziegeln am passenden Turm, bei Unklarheit fragt die App. Oben reine Rechnung (Tests `tools/test/v108.mjs`, `v109.mjs`), unten die Oberfläche (`tools/test/studium.py`)
