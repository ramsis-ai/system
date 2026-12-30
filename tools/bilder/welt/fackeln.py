# Setzt Lichtquellen (z. B. Fackeln) an den Rand der Platte und schreibt die Lichtpunkte für FEUER in dorf.js.
# python3 -I fackeln.py <Ordner mit eingepassten Bildern und masse.json> <Lichtquelle freigestellt.png> <Zielordner> [Höhe der Flamme, Vorgabe 0.14]
# Stufe 1 und 2: ein Licht rechts, ab Stufe 3: zwei. Die Flamme sitzt bei 14 % der Höhe der Lichtquelle (Fackel), bei der Laterne des Königreichs bei 34 %.
import sys, os, json, glob
from PIL import Image, ImageDraw, ImageFilter
A, L, Z = sys.argv[1:4]; FL = float(sys.argv[4]) if len(sys.argv) > 4 else .14; os.makedirs(Z + '/hd', exist_ok=True)
M = json.load(open(A + '/masse.json')); F0 = Image.open(L).convert('RGBA'); H = .15; E = 28.76; KL = .88; FEUER = {}
for n, d in sorted(M.items()):
    g, st = n.split('_'); st = int(st); fest = g == 'festung'; AY = .7534 if fest else .7193
    seiten = [] if g == 'bauplatz' else [1] if st < 3 else [-1, 1]
    P = [(.5 + s * .40 * d['platte'], AY + .022) for s in seiten]
    for T, q, z in ((480, A + '/' + n + '.webp', Z + '/' + n + '.webp'), (960, A + '/hd/' + n + '.webp', Z + '/hd/' + n + '.webp')):
        if not os.path.exists(q): continue
        i = Image.open(q).convert('RGBA'); h = round(H * T); f = F0.resize((max(1, round(F0.width * h / F0.height)), h), Image.LANCZOS)
        for u, v in P:
            s = Image.new('L', (T, T), 0); ImageDraw.Draw(s).ellipse([u * T - f.width * .6, v * T - f.width * .22, u * T + f.width * .9, v * T + f.width * .3], fill=110)
            e = Image.new('RGBA', (T, T), (0, 0, 0, 0)); e.putalpha(s.filter(ImageFilter.GaussianBlur(T / 160))); i.alpha_composite(e)
            i.alpha_composite(f, (round(u * T - f.width / 2), round(v * T - h * .97)))
        i.save(z, quality=90, method=4)
    if P:
        s_k = (9.4 * .92 if fest else 7.7) * E * KL; ff = (.92 if fest else 1) * KL; gr = .7
        FEUER[n] = [[round((u - .5) * s_k / ff, 1), round(((v - H * (.97 - FL) - AY) * s_k + 6 * gr) / ff, 1), gr] for u, v in P]
json.dump(FEUER, open(Z + '/feuer.json', 'w'), separators=(',', ':')); json.dump(M, open(Z + '/masse.json', 'w'), indent=0)
print(len(FEUER), 'Bilder mit Licht;', FEUER.get('wunder_4'), FEUER.get('festung_4'))
