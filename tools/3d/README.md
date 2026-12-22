3D-Muster (22.12.2026) im Stil des Clash-Guides „Die Rückkehr des Häuptlings“.
`muster.html` baut die Szene mit three.js 0.170 (npm i three@0.170) und mittelt viele Lichtproben für weiche Schatten.
`alle.html?s=pets|mounts|geb1|geb2|held` enthält alle Gebäude (Kino-Stil), Tiere, Rüstungen und Deko. `render.py <Proben> <Szene ...>` rendert sie im Hochformat (Pfade anpassen, 64 Proben).
Plan: Gebäude je Epoche als transparente Bilder rendern und im Dorf statt der Vektorzeichnungen einsetzen.
Tests in `../test`: laufen mit nachgebautem Firebase und Testdaten (Pfade /home/claude/system und /home/claude/t).
