# Macht aus einem freigestellten Tierbild ein bewegtes Tier (36 Bilder, nahtlose Schleife): Atmen, Wippen, weiches Biegen einzelner Teile, Blinzeln.
# python3 -I bewegen.py <frei.png> <Teile.json> <Zielordner> <name>   schreibt <name>.webp (groß, bewegt), <name>_i.webp (Icon, bewegt), <name>_s.webp (Standbild), dazu mit "kreis" die Stufen 2 und 3 (_s2_i, _s2_s, _s3_i, _s3_s) mit Magiekreis und Kristallen
# Teile.json, alle Angaben in Anteilen des zugeschnittenen Bilds:
# {"groesse":[820,431], "icon":360, "atmen":0.012, "teile":[{"dreh":[x,y], "mitte":[x,y], "radius":r, "grad":4, "phase":0.2, "mal":1}], "augen":[[x,y,breite,hoehe,"#oben","#unten"]]}
import sys, json
import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFilter
from scipy import ndimage as nd
Q, J, Z, N = sys.argv[1:5]; C = json.load(open(J)); ANZ = 36; DAUER = 83
def lade(b, h):   # Tier auf die Kachel setzen, Füße unten, Luft oben und seitlich für die Bewegung
    i = Image.open(Q).convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 30)).getbbox()); f = min(b * .94 / i.width, h * .93 / i.height)
    i = i.resize((round(i.width * f), round(i.height * f)), Image.LANCZOS); return i, ((b - i.width) // 2, h - i.height - round(h * .02))
def bilder(b, h):
    i, (ox, oy) = lade(b, h); w0, h0 = i.size; T = Image.new('RGBA', (b, h), (0, 0, 0, 0)); T.paste(i, (ox, oy)); a = np.asarray(T).astype(float); al = a[..., 3:] / 255; P = np.dstack([a[..., :3] * al, a[..., 3:]])
    y, x = np.mgrid[0:h, 0:b].astype(float); u = (x - ox) / w0; v = (y - oy) / h0; R = w0 / h0; aus = []
    for k in range(ANZ):
        t = 2 * np.pi * k / ANZ; sx, sy = x.copy(), y.copy(); hoch = np.clip(1 - v, 0, 1)
        sy += C.get('atmen', .012) * h0 * np.sin(t) * hoch   # Atmen: oben mehr, die Füße stehen fest
        sx += C.get('wippen', .004) * w0 * np.sin(t + .8) * hoch ** 2
        for p in C.get('teile', []):
            (dx, dy), (mx, my) = p['dreh'], p['mitte']; d = np.hypot((u - mx) * R, v - my) / p['radius']; g = np.clip(1 - d, 0, 1); g = g * g * (3 - 2 * g)
            w = np.radians(p['grad']) * np.sin(p.get('mal', 1) * t + 2 * np.pi * p.get('phase', 0)) * g; rx, ry = (u - dx) * w0, (v - dy) * h0
            sx += rx * (np.cos(w) - 1) + ry * np.sin(w); sy += -rx * np.sin(w) + ry * (np.cos(w) - 1)
        o = np.dstack([nd.map_coordinates(P[..., c], [sy, sx], order=1, mode='constant') for c in range(4)]); oa = o[..., 3:] / 255
        aus.append(Image.fromarray(np.dstack([o[..., :3] / np.maximum(oa, 1e-3), o[..., 3:]]).clip(0, 255).round().astype('uint8'), 'RGBA'))
        if k in (25, 26, 27, 28):
            for (ax, ay, aw, ah, c1, c2) in C.get('augen', []):   # Blinzeln: ein Lid mit weichem Verlauf in Hautfarbe, das mit dem Atmen mitgeht
                zu = 1 if k in (26, 27) else .55; cx = ox + ax * w0; cy = oy + ay * h0 - C.get('atmen', .012) * h0 * np.sin(t) * (1 - ay); W, H = aw * w0, ah * h0; q = aus[-1]; u1 = cy - H / 2 + H * zu
                A1, A2 = (np.array(ImageColor.getrgb(c), float) for c in (c1, c2)); g = np.clip((y - (cy - H / 2)) / max(1, u1 - cy + H / 2), 0, 1)[..., None]; lid = Image.fromarray((A1 * (1 - g) + A2 * g).astype('uint8'), 'RGB').convert('RGBA')
                M = Image.new('L', (b * 3, h * 3), 0); ImageDraw.Draw(M).ellipse([3 * (cx - W / 2), 3 * (cy - H / 2), 3 * (cx + W / 2), 3 * u1], fill=255); q.paste(lid, (0, 0), M.resize((b, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7)))
                L = Image.new('RGBA', (b * 3, h * 3), (0, 0, 0, 0)); ImageDraw.Draw(L).arc([3 * (cx - W / 2), 3 * (cy - H / 2), 3 * (cx + W / 2), 3 * u1], 25, 155, fill='#14302bdd', width=max(3, round(H * .2))); q.alpha_composite(L.resize((b, h), Image.LANCZOS))
    return aus
b, h = C['groesse']; F = bilder(b, h); F[0].save(f'{Z}/{N}.webp', save_all=True, append_images=F[1:], duration=DAUER, loop=0, quality=72, method=4)
f = C.get('icon', 360) / max(b, h); ib, ih = round(b * f), round(h * f); K = [i.resize((ib, ih), Image.LANCZOS) for i in F]
K[0].save(f'{Z}/{N}_i.webp', save_all=True, append_images=K[1:], duration=DAUER, loop=0, quality=72, method=4); K[0].save(f'{Z}/{N}_s.webp', quality=88, method=6)
print(N, F[0].size, K[0].size, len(F), 'Bilder')

# Stufen 2 und 3: der Magiekreis liegt unter dem Tier, Kristalle schweben davor und dahinter. Alles dreht sich um genau eine Teilung, damit die Schleife nahtlos bleibt
def stufe(s):
    k = C['kreis']; bw, bh = k['groesse']; sk = 3; f1, f2 = k['farben']; cx, cy, rx, ry = (v * m for v, m in zip(k['ellipse'], (bw, bh, bw, bh))); aus = []; m = k['tier']; tb = round(bw * m); th = round(tb * h / b); T = [i.resize((tb, th), Image.LANCZOS) for i in F]
    zw = f2 if s == 3 else f1; pt = lambda w, q: (sk * (cx + rx * q * np.cos(w)), sk * (cy + ry * q * np.sin(w))); nk = 4 if s == 2 else 7
    for n in range(ANZ):
        t = 2 * np.pi * n / ANZ; dr = 2 * np.pi / 7 * n / ANZ; U = Image.new('RGBA', (bw * sk, bh * sk), (0, 0, 0, 0)); d = ImageDraw.Draw(U); ell = lambda q, c, w: d.ellipse([sk * (cx - rx * q), sk * (cy - ry * q), sk * (cx + rx * q), sk * (cy + ry * q)], outline=c, width=w)
        if s == 3:
            P = [pt(dr + 2 * np.pi * i / 7, .84) for i in range(7)]
            for i in range(7): d.line([P[i], P[(i + 3) % 7]], fill=f1, width=4)
        ell(.84, zw, 5); ell(1, f1, 9)
        for i in range(7):
            w = dr + 2 * np.pi * i / 7; d.polygon([pt(w - .07, .92), pt(w, .99), pt(w + .07, .92), pt(w, .85)], fill=zw)
        g = U.filter(ImageFilter.GaussianBlur(sk * 3)); K = Image.new('RGBA', U.size, (0, 0, 0, 0)); K.alpha_composite(g); K.alpha_composite(U); V = Image.new('RGBA', U.size, (0, 0, 0, 0))
        for i in range(nk):
            w = 2 * np.pi * i / nk + .5; x = cx + rx * .93 * np.cos(w); y = cy + ry * .75 * np.sin(w) - bh * (k['hoehe'] * (.55 + .45 * ((i * 3) % 4) / 3)) + bh * .018 * np.sin(t + i * 1.7); r = bw * .021 * (1 + .25 * np.sin(w)); Z2 = V if np.sin(w) > 0 else K; e = ImageDraw.Draw(Z2)
            x, y, r = x * sk, y * sk, r * sk; hell, mitte, dunkel = k['kristall']; e.polygon([(x, y - 1.7 * r), (x - r, y), (x, y + 1.5 * r)], fill=mitte); e.polygon([(x, y - 1.7 * r), (x + r, y), (x, y + 1.5 * r)], fill=dunkel); e.polygon([(x, y - 1.7 * r), (x - r, y), (x, y + .3 * r)], fill=hell)
        o = K.resize((bw, bh), Image.LANCZOS); o.alpha_composite(T[n], (round(cx - tb * k['fuss'][0]), round(cy - th * k['fuss'][1]))); o.alpha_composite(V.resize((bw, bh), Image.LANCZOS)); aus.append(o)
    aus[0].save(f'{Z}/{N}_s{s}_i.webp', save_all=True, append_images=aus[1:], duration=DAUER, loop=0, quality=62, method=4); aus[0].save(f'{Z}/{N}_s{s}_s.webp', quality=88, method=6); print(N, 'Stufe', s, aus[0].size)
if 'kreis' in C: stufe(2); stufe(3)
