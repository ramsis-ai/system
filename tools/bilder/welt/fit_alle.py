# Passt alle freigestellten Gebäude eines Zeitalters in die Kacheln des Dorfs ein. python3 -I fit_alle.py <Ordner frei> <Zielordner> [Anteil der Platte, Vorgabe 0.70]
# Die Platte kommt mittig auf den Standplatz (50 % / 71,93 % der Kachel, Festung 75,34 %). Je Gebäude gilt ein Maßstab für alle Stufen, damit die Platte nicht springt.
# Schreibt <Ziel>/<name>.webp (480) und <Ziel>/hd/<name>.webp (960) und <Ziel>/masse.json (Platte je Bild in Kachel-Anteilen, für Lichter).
import sys, os, glob, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
Q, Z = sys.argv[1], sys.argv[2]; K = float(sys.argv[3]) if len(sys.argv) > 3 else .70
os.makedirs(Z + '/hd', exist_ok=True)
def mass(p):
    i = Image.open(p).convert('RGBA'); m = np.array(i.getchannel('A')) > 60
    ys, xs = np.where(m); t, b = ys.min(), ys.max(); u = t + int(.55 * (b - t))
    br = {y: (len(m[y]) - 1 - np.argmax(m[y][::-1])) - np.argmax(m[y]) for y in range(u, b + 1) if m[y].any()}
    mx = 0; ende = u
    for y in range(b, u - 1, -1):   # von unten nach oben wird die Platte breiter bis zu ihrer Mitte
        w = br.get(y, 0)
        if w > mx: mx = w
        elif w < mx - max(14, .02 * mx): ende = y; break
    rows = [y for y in range(ende, b + 1) if br.get(y, 0) >= mx - 6]; yc = float(np.mean(rows)); y0 = int(round(yc))
    l = int(np.argmax(m[y0])); r = len(m[y0]) - 1 - int(np.argmax(m[y0][::-1]))
    return dict(i=i, t=t, b=b, yc=yc, cx=(l + r) / 2, wp=r - l)
M = {os.path.basename(p)[:-4]: mass(p) for p in sorted(glob.glob(Q + '/*.png')) if os.path.basename(p)[:-4] != 'fackel'}
AY = lambda n: .7534 if n.startswith('festung') else .7193
F = {}
for n, d in M.items():   # größter Maßstab, bei dem das Bild oben nicht anstößt (bezogen auf Kachel 1)
    g = n.split('_')[0]; F[g] = min(F.get(g, 9), K / d['wp'], (AY(n) - .008) / (d['yc'] - d['t']))
aus = {}
for n, d in M.items():
    f1 = F[n.split('_')[0]]
    for T, ziel in ((480, Z + '/' + n + '.webp'), (960, Z + '/hd/' + n + '.webp')):
        if T == 960 and n.startswith('bauplatz'): continue
        f = f1 * T; g = Image.new('RGBA', (T, T), (0, 0, 0, 0)); s = Image.new('L', (T, T), 0); dr = ImageDraw.Draw(s); pw = d['wp'] * f; ph = (d['b'] - d['yc']) * f
        dr.ellipse([T / 2 + .05 * T - pw * .54, AY(n) * T + .02 * T - ph, T / 2 + .05 * T + pw * .54, AY(n) * T + .02 * T + ph * 1.12], fill=120)
        g.putalpha(s.filter(ImageFilter.GaussianBlur(T / 60)))
        k = d['i'].resize((max(1, round(d['i'].width * f)), max(1, round(d['i'].height * f))), Image.LANCZOS)
        e = Image.new('RGBA', (T, T), (0, 0, 0, 0)); e.paste(k, (round(T / 2 - d['cx'] * f), round(AY(n) * T - d['yc'] * f))); g.alpha_composite(e); g.save(ziel, quality=90, method=6)
    aus[n] = dict(platte=round(d['wp'] * f1, 4), halb=round((d['b'] - d['yc']) * f1, 4), oben=round(AY(n) - (d['yc'] - d['t']) * f1, 4), f=round(f1, 6))
json.dump(aus, open(Z + '/masse.json', 'w'), indent=0); print(len(aus), 'Bilder;', {g: round(v * [d['wp'] for n, d in M.items() if n.split('_')[0] == g][0], 2) for g, v in F.items()})
