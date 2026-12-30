# v132: Farbwelten der Räume im neuen Layout.
# Schritt 1 (einmalig, python farben.py ersetze): Die häufigen Blautöne in style.css werden zu Variablen (--b0 …), mit den alten Werten als Vorgabe in :root. Am alten Layout ändert das nichts.
# Schritt 2 (python farben.py): Schreibt je Raum die gleichen Töne in einer anderen Farbe nach raum.css, zwischen die Marken FARBEN-ANFANG und FARBEN-ENDE.
import re, sys, colorsys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
CSS, RAUM = os.path.join(R, "style.css"), os.path.join(R, "raum.css")
# Raum: (Farbton in Grad, Sättigung mal, Helligkeit mal)
WELT = {"dorf": (140, .85, 1), "heute": (22, .8, 1), "ein": (168, .85, 1), "auf": (215, 1, 1), "menu": (252, .7, 1), "ziele": (42, .8, 1), "arena": (354, .85, 1),
        "held": (276, .85, 1), "samm": (322, .75, 1), "geld": (88, .7, 1), "koerper": (192, .9, 1), "clash": (30, .5, 1), "system": (215, .22, 1)}
BASIS = 215  # der Blauton des alten Layouts
hsl = lambda h: colorsys.rgb_to_hls(*(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
def blau(h):
    hh, l, s = hsl(h); return 195 <= hh * 360 <= 240 and s > .22
def ersetze():
    t = open(CSS, encoding="utf-8").read()
    if "--b0:" in t: sys.exit("schon ersetzt")
    alle = re.findall(r"#[0-9a-fA-F]{6}(?![0-9a-fA-F])", t); zahl = {}
    for c in alle: zahl[c.lower()] = zahl.get(c.lower(), 0) + 1
    L = sorted((c for c, n in zahl.items() if n >= 3 and blau(c)), key=lambda c: -zahl[c])
    for i, c in enumerate(L): t = re.sub(re.escape(c) + r"(?![0-9a-fA-F])", "var(--b%d)" % i, t, flags=re.I)
    t = ":root{" + ";".join("--b%d:%s" % (i, c) for i, c in enumerate(L)) + "}\n" + t
    open(CSS, "w", encoding="utf-8").write(t); print(len(L), "Farben ersetzt,", sum(zahl[c] for c in L), "Stellen")
def welten():
    t = open(CSS, encoding="utf-8").read(); L = re.findall(r"--b(\d+):(#[0-9a-f]{6})", t.split("\n", 1)[0])
    fest = {"--bg": "#04070e", "--dim": "#8aa6c4"}
    out = []
    for raum, (ziel, sm, lm) in WELT.items():
        def dreh(c):
            h, l, s = hsl(c); r, g, b = colorsys.hls_to_rgb(((h * 360 - BASIS + ziel) % 360) / 360, min(1, l * lm), min(1, s * sm)); return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))
        out.append('html.neu[data-raum="%s"]{' % raum + ";".join(["--b%s:%s" % (i, dreh(c)) for i, c in L] + ["%s:%s" % (k, dreh(v)) for k, v in fest.items()]) + "}")
    r = open(RAUM, encoding="utf-8").read(); a, e = "/* FARBEN-ANFANG */", "/* FARBEN-ENDE */"
    r = r[:r.index(a) + len(a)] + "\n" + "\n".join(out) + "\n" + r[r.index(e):]; open(RAUM, "w", encoding="utf-8").write(r); print(len(L), "Töne mal", len(WELT), "Räume")
if __name__ == "__main__": ersetze() if sys.argv[1:] == ["ersetze"] else welten()
