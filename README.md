# System Statusfenster

Privates Fortschrittssystem von Ramsis. Code öffentlich, Daten privat in Firebase (Google-Login, nur eigene Nutzer-ID).

- `index.html`, `style.css`: Oberfläche
- `app.js`: Login, Speichern (Firestore `users/{uid}`), Eintragen, Aufgaben
- `engine.js`: Rechnet Level, XP, Gold, Streaks, Wochen wie das Sheet „Fortschritt“
- `base.js`: Basis (Dorf), `dorf.js`: Zeitalter, Bilder und Abzeichen, `stand.js`: Level der Gebäude, Meistersterne, Umland, Chronik (reine Rechnung)
- `merge.js`: Stände zusammenführen (mehrere Geräte) und mit Sicherungen vergleichen
- `tiere.js`: Zeichnungen für Haustiere und Reittiere
