# System Statusfenster

Privates Fortschrittssystem von Ramsis. Code öffentlich, Daten privat in Firebase (Google-Login, nur eigene Nutzer-ID).

- `index.html`, `style.css`: Oberfläche
- `app.js`: Login, Speichern (Firestore `users/{uid}`), Eintragen, Aufgaben
- `engine.js`: Rechnet Level, XP, Gold, Streaks, Wochen wie das Sheet „Fortschritt“
- `base.js`: Basis (Dorf), `dorf.js`: Zeitalter, Bilder und Abzeichen, `stand.js`: Level der Gebäude, Meistersterne, Umland, Chronik (reine Rechnung)
- `merge.js`: Stände zusammenführen (mehrere Geräte) und mit Sicherungen vergleichen
- `tiere.js`: Zeichnungen für Haustiere und Reittiere
- `studium.js`: Studium mit Türmen (Tabelle einlesen, Stand, Tempo) und Text-Eintrag: „Fach, Thema, 90 Min“ wird zu Ziegeln am passenden Turm, bei Unklarheit fragt die App. Oben reine Rechnung (Tests `tools/test/v108.mjs`, `v109.mjs`), unten die Oberfläche (`tools/test/studium.py`)
