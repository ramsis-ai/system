# System Statusfenster

Privates Fortschrittssystem von Ramsis. Code öffentlich, Daten privat in Firebase (Google-Login, nur eigene Nutzer-ID).

- `index.html`, `style.css`: Oberfläche
- `app.js`: Login, Speichern (Firestore `users/{uid}`), Eintragen, Aufgaben
- `engine.js`: Rechnet Level, XP, Gold, Streaks, Wochen wie das Sheet „Fortschritt“
- `base.js`: Basis (Dorf), `dorf.js`: Zeitalter, Bilder und Abzeichen, `stand.js`: Level der Gebäude, Meistersterne, Umland, Chronik (reine Rechnung)
- `merge.js`: Stände zusammenführen (mehrere Geräte) und mit Sicherungen vergleichen
- `tiere.js`: Zeichnungen für Haustiere und Reittiere
- Akademie (v110): eigenes Gebäude für Studium und Karriere ab der Saison 2027, in jedem Zeitalter der „Baum des Wissens“ (`img/<zeit>/akad_<stufe>.webp`). Sie steht auf dem Feld des Radios, weil im Raster kein Feld frei ist (`ab`/`bis` in `BUILD`, `gibt`, `nachfolger`, `imJahr` in `stand.js`). Zählt Lernblock, Probefragen, Vorlesung, Prüfung, Abgabe, Schritt Auslandssemester (`AKAD`), die Bibliothek ab 2027 den Rest von „Geist“. Test `tools/test/v110.mjs`
- `studium.js`: Studium mit Türmen (Tabelle einlesen, Stand, Tempo) und Text-Eintrag: „Fach, Thema, 90 Min“ wird zu Ziegeln am passenden Turm, bei Unklarheit fragt die App. Oben reine Rechnung (Tests `tools/test/v108.mjs`, `v109.mjs`), unten die Oberfläche (`tools/test/studium.py`)
