3D-Muster (22.12.2026) im Stil des Clash-Guides „Die Rückkehr des Häuptlings“.
`muster.html` baut die Szene mit three.js 0.170 (npm i three@0.170) und mittelt viele Lichtproben für weiche Schatten.
`alle.html?s=pets|mounts|geb1|geb2|held` enthält alle Gebäude (Kino-Stil), Tiere, Rüstungen und Deko. `render.py <Proben> <Szene ...>` rendert sie im Hochformat (Pfade anpassen, 64 Proben).
Plan: Gebäude je Epoche als transparente Bilder rendern und im Dorf statt der Vektorzeichnungen einsetzen.
Tests in `../test`: laufen mit nachgebautem Firebase und Testdaten (Pfade /home/claude/system und /home/claude/t).

## Neu 22.12. abends
- sf.js / tiere3.js / sf.html: Tiere, Drachen (glut, frost), Ruestungen j0-j4, Deko d0-d4. Rendern: `WH=1080,1080 python3 rs.py 40 glut frost`
- alle.html: Gebaeude, neu1-3, stufenA/stufenB. Rendern: `python3 ra.py 48 stufenA`
- inv.py: Inventar-Probe aus den gerenderten Bildern. Pfade erwarten /home/claude/d3 mit three in node_modules.

## Ab 22.12. spätabends: Blender
Neue Entwürfe liegen in `blender/` (README dort). Zuerst drei Entwürfe der Kriegsfestung.
