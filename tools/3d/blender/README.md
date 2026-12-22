# 3D-Entwürfe mit Blender (ab 22.12.2026, abends)
Ersetzt die three.js-Entwürfe schrittweise: echte Lichtberechnung (Cycles), einzeln modellierte Steine, gemeißelte Formen.

Einrichten: `python3 -m venv bl && bl/bin/pip install bpy scikit-image scipy opencv-python-headless pillow`
und `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC sdf.c -o sdf.so -lm`

- `bl.py`: Werkzeugkasten (Materialien, Mauerwerk, Türme, Drehkörper, Kristalle, Entfernungsfelder für organische Formen, Wiese, Kamera, Rendern mit Leuchten).
- `fest.py a|b|c [Proben] [Breite]`: Kriegsfestung, drei Entwürfe. a = Drachenfestung, b = Kanonenbastion, c = Schwertzitadelle. Vorschau `24 720` ca. 1 Min, endgültig `72 1080` ca. 5 Min auf 2 Kernen.
- Zeitalter-Vorschlag: e = Wildnis (ab 1), c = Königreich (ab 5), b = Maschinenzeit (ab 10), d = Neonstadt mit fliegenden Autos (ab 15). Schattenreich (ab 20) folgt.
- `collage.py`: beschriftete 2x2-Übersicht.
- `text.py ein.png aus.png "Titel" "Unterzeile"`: Beschriftung.
- Kamera wie im Dorf: Blick aus (10,-10,9.3), Z oben, orthografisch. Für die App `szene(trans=True)` ohne `wiese()`.
