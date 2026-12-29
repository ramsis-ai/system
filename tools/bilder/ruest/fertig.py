# Schritt 3: Masken säubern, auf die zugeschnittene Figur umrechnen und die fünf Bilddateien je Rüstung schreiben (Figur, _t Rüstkammer, _s Shop, _u Umhang, _k Klinge).
# python fertig.py <Ordner> <Ziel img/held> [Namen ...]
import sys, json, os
import numpy as np
from PIL import Image, ImageFilter, ImageChops
from scipy import ndimage as ndi
D, Z = sys.argv[1], sys.argv[2]; P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'punkte.json'))); BB = json.load(open(D + '/bbox.json')); N = sys.argv[3:] or list(P)
def putz(m, A, klein=150, loch=120):
    m = ndi.binary_closing(m, structure=np.ones((3, 3)), iterations=2)
    lab, n = ndi.label(m); gr = ndi.sum(m, lab, range(1, n + 1)); m = np.isin(lab, [i + 1 for i, g in enumerate(gr) if g >= klein])
    inv = ~m; lab, n = ndi.label(inv); gr = ndi.sum(inv, lab, range(1, n + 1)); m = m | np.isin(lab, [i + 1 for i, g in enumerate(gr) if g < loch])
    return m & A
H = {}; SICHT = []
for n in N:
    roh = Image.open(f'{D}/r2_{n}_roh.png').size; f = Image.open(f'{D}/f_{n}.png').convert('RGBA'); h = 1000; w = round(f.width * h / f.height); fig = f.resize((w, h), Image.LANCZOS); A = np.array(fig.getchannel('A')) > 40
    M = np.load(f'{D}/m_{n}.npz'); bb = BB[n]
    if P[n].get('dazu'):  # durchscheinende Klinge, die das Freistellen verloren hat: die Fläche aus der Klingen-Maske wieder sichtbar machen
        mk = Image.fromarray((M['k'] * 255).astype('uint8')).resize(roh, Image.BILINEAR).crop(bb).filter(ImageFilter.GaussianBlur(1.5)); f2 = Image.open(f'{D}/r2_{n}_roh.png').convert('RGB').crop(bb).convert('RGBA'); f2.putalpha(ImageChops.lighter(f.getchannel('A'), mk)); f = f2; fig = f.resize((w, h), Image.LANCZOS); A = np.array(fig.getchannel('A')) > 40
    um = lambda m: np.array(Image.fromarray((m * 255).astype('uint8')).resize(roh, Image.BILINEAR).crop(bb).resize((w, h), Image.BILINEAR)) > 127  # vom Bild 748x1000 auf die Figur
    k = M['k'].copy(); k[:P[n]['schnitt'], :] = False; k = putz(um(k), A, 80, 60); u = putz(um(M['u'].any(axis=0)), A) & ~k
    def maske(m, name):
        a = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)).resize((w // 2, h // 2), Image.LANCZOS); o = Image.new('RGBA', (w // 2, h // 2), (255, 255, 255, 0)); o.putalpha(a); o.save(name, 'WEBP', quality=90, method=6)
    maske(u, f'{Z}/{n}2_u.webp'); maske(k, f'{Z}/{n}2_k.webp'); fig.save(f'{Z}/{n}2.webp', 'WEBP', quality=88, method=6)
    t = fig.copy(); t.thumbnail((200, 140), Image.LANCZOS); t.save(f'{Z}/{n}2_t.webp', 'WEBP', quality=86, method=6); fig.resize((round(w * .44), 440), Image.LANCZOS).save(f'{Z}/{n}2_s.webp', 'WEBP', quality=86, method=6)
    H[n + '2'] = round(w / h, 3); print(n, (w, h), 'Umhang', int(u.sum()), 'Klinge', int(k.sum()), [os.path.getsize(f'{Z}/{n}2{e}.webp') // 1024 for e in ('', '_t', '_s', '_u', '_k')], flush=True)
    bg = Image.new('RGBA', (w, h), (13, 19, 36, 255)); bg.alpha_composite(fig)
    for m, c in ((u, (40, 220, 90)), (k, (90, 190, 255))): bg.paste(Image.new('RGBA', (w, h), c + (255,)), (0, 0), Image.fromarray((m * 150).astype('uint8')))
    SICHT.append(bg.convert('RGB'))
print(json.dumps(H))
for i in range(0, len(SICHT), 3):
    T = Image.new('RGB', (3 * 760, 1000), (13, 19, 36))
    for j, s in enumerate(SICHT[i:i + 3]): T.paste(s, (j * 760 + (760 - s.width) // 2, 0))
    T.resize((T.width * 7 // 10, 700), Image.LANCZOS).save(f'{D}/kontrolle_{i // 3 + 1}.jpg', quality=86)
