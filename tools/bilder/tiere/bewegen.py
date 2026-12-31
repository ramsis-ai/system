# Macht aus einem freigestellten Tierbild ein bewegtes Tier (48 Bilder, 4 Sekunden, nahtlose Schleife). Das Bild wird in Teile zerlegt wie eine Gliederpuppe:
# Jeder Teil (Kopf, Schwanz, Flügel) ist starr und dreht sich an seinem Gelenk, der Rumpf und die Beine stehen still. So zieht sich nichts in die Länge (Rückmeldung Ramsis 30.12.2026).
# python3 -I bewegen.py <frei.png> <Teile.json> <Zielordner> <name>   schreibt <name>.webp (groß, bewegt), <name>_i.webp (Icon, bewegt), <name>_s.webp (Standbild), dazu mit "kreis" die Stufen 2 und 3 (_s2_i, _s2_s, _s3_i, _s3_s) mit Magiekreis und Kristallen
# Teile.json, alle Orte in Prozent des zugeschnittenen Bilds. Je Teil: "umriss" (Vieleck, rastet an den Bildkanten ein), "augen" (für das Blinzeln) und "dreh": Liste von Drehungen vom Rumpf zur Spitze
# "kante": Farbe der Lidkante beim Blinzeln
#   {"um":[x,y], "ab":[x0,y0,x1,y1], "grad":3, "mal":1, "phase":0.2, "art":"halten"}   "ab": am ersten Punkt noch fest, ab dem zweiten voll beweglich. Ohne "ab" dreht der ganze Teil
import sys, json
import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFilter
from scipy import ndimage as nd
Q, J, Z, N = sys.argv[1:5]; C = json.load(open(J)); ANZ = 48; DAUER = 83; GI, GS, GA = C.get('guete', [72, 62, 100])   # guete: Bildqualität der bewegten Icons (Stufe 1, Stufen 2 und 3, Durchsichtigkeit). 50 bei der Durchsichtigkeit halbiert die Datei ohne sichtbaren Unterschied
def lade(b, h):   # Tier auf die Kachel setzen, Füße unten, Luft oben und seitlich für die Bewegung
    i = Image.open(Q).convert('RGBA'); i = i.crop(i.getchannel('A').point(lambda v: 255 * (v > 30)).getbbox()); f = min(b * .92 / i.width, h * .91 / i.height)
    i = i.resize((round(i.width * f), round(i.height * f)), Image.LANCZOS); return i, ((b - i.width) // 2, h - i.height - round(h * .02))
def takt(d, t):   # halten: hinschauen, kurz bleiben, zurück. schwingen: gleichmäßig
    s = np.sin(d.get('mal', 1) * t + 2 * np.pi * d.get('phase', 0)); return np.tanh(2 * s) / np.tanh(2) if d.get('art') == 'halten' else s
def lid(q, zu, ox, oy, w0, h0, augen, haut=None):   # Blinzeln: ein Lid mit weichem Verlauf in Hautfarbe, mit "haut" aus einem Stück echter Schuppen (Prozent)
    voll = q.copy()
    b, h = q.size; y = np.mgrid[0:h, 0:b][0]
    for (ax, ay, aw, ah, c1, c2) in augen:
        cx, cy, W, H = ox + ax * w0, oy + ay * h0, aw * w0, ah * h0; u1 = cy - H / 2 + H * zu; A1, A2 = (np.array(ImageColor.getrgb(c), float) for c in (c1, c2)); g = np.clip((y - (cy - H / 2)) / max(1, u1 - cy + H / 2), 0, 1)[..., None]
        V = A1 * (1 - g) + A2 * g
        if haut:
            s = np.asarray(voll.convert('RGB').crop((round(ox + haut[0] * w0 / 100), round(oy + haut[1] * h0 / 100), round(ox + haut[2] * w0 / 100), round(oy + haut[3] * h0 / 100))).resize((round(W) + 2, round(H) + 2), Image.BICUBIC)).astype(float); X0, Y0 = round(cx - W / 2) - 1, round(cy - H / 2) - 1
            yy, xx = np.mgrid[0:s.shape[0], 0:s.shape[1]]; rand = np.hypot((xx / s.shape[1] - .5) * 2, (yy / s.shape[0] - .42) * 2)[..., None]; V = V.copy() + np.zeros((h, b, 3)); V[Y0:Y0 + s.shape[0], X0:X0 + s.shape[1]] = s * np.clip(1.08 - .38 * rand ** 2, .55, 1.08)
        L = Image.fromarray(V.clip(0, 255).astype('uint8'), 'RGB').convert('RGBA'); M = Image.new('L', (b * 3, h * 3), 0); ImageDraw.Draw(M).ellipse([3 * (cx - W / 2), 3 * (cy - H / 2), 3 * (cx + W / 2), 3 * u1], fill=255); q.paste(L, (0, 0), M.resize((b, h), Image.LANCZOS).filter(ImageFilter.GaussianBlur(.7)))
        L = Image.new('RGBA', (b * 3, h * 3), (0, 0, 0, 0)); ImageDraw.Draw(L).arc([3 * (cx - W / 2), 3 * (cy - H / 2), 3 * (cx + W / 2), 3 * u1], 25, 155, fill=C.get('kante', '#14302b') + 'dd', width=max(3, round(H * .2))); q.alpha_composite(L.resize((b, h), Image.LANCZOS))
    return q
vor = lambda i: (lambda a: np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3:]]))(np.asarray(i).astype(float))
def bilder(b, h):
    i, (ox, oy) = lade(b, h); w0, h0 = i.size; T = Image.new('RGBA', (b, h), (0, 0, 0, 0)); T.paste(i, (ox, oy)); a = np.asarray(T).astype(float); y, x = np.mgrid[0:h, 0:b].astype(float); u = (x - ox) / w0 * 100; v = (y - oy) / h0 * 100
    grau = np.dstack([a[..., :3] * a[..., 3:] / 255 + 128 * (1 - a[..., 3:] / 255)]); kante = sum(nd.gaussian_gradient_magnitude(grau[..., c], 1) for c in range(3)); T_ = []; MA = []; loch = np.zeros((h, b), bool)
    for p in C['teile']:
        M = Image.new('L', (b, h), 0); ImageDraw.Draw(M).polygon([(ox + px * w0 / 100, oy + py * h0 / 100) for px, py in p['umriss']], fill=255); m = np.asarray(M) > 0; r = p.get('rast', max(2, round(b * .008)))
        mk = np.zeros((h, b), int); mk[nd.binary_erosion(m, iterations=r)] = 1; mk[~nd.binary_dilation(m, iterations=r)] = 2; m = nd.watershed_ift(np.clip(kante * 4, 0, 65000).astype('uint16'), mk.astype('int32')) == 1; m |= nd.binary_dilation(m, iterations=6) & (a[..., 3] < 235) & (nd.distance_transform_edt(~m) < 7); MA.append(m)   # der weiche Rand zum Durchsichtigen gehört zum Teil, sonst bleibt ein Schatten stehen
    rest = (a[..., 3] > 8) & ~np.any(MA, axis=0); L, n = nd.label(rest); gr = nd.sum(rest, L, range(1, n + 1))   # lose Inseln (abgeschnittene Spitzen) gehören zum nächsten Teil
    for q in range(n):
        if gr[q] < .01 * w0 * h0: I = L == q + 1; j = int(np.argmin([nd.distance_transform_edt(~m)[I].min() for m in MA])); MA[j] = MA[j] | I
    for p, m in zip(C['teile'], MA):
        G = []
        for d in p['dreh']:
            if 'ab' in d: x0, y0, x1, y1 = d['ab']; R = h0 / w0; dx, dy = x1 - x0, (y1 - y0) * R; q = np.clip(((u - x0) * dx + (v - y0) * R * dy) / (dx * dx + dy * dy), 0, 1); G.append(q * q * (3 - 2 * q))
            else: G.append(np.ones((h, b)))
        weich = np.clip(nd.gaussian_filter(nd.binary_dilation(m, iterations=1).astype(float), .8), 0, 1); T_.append((p, m, G, weich)); loch |= nd.binary_dilation(m, iterations=1) & (G[0] > .12)
    ab, ix = nd.distance_transform_edt(loch, return_indices=True); R0 = vor(T); F0 = R0[ix[0], ix[1]]; F0 = np.dstack([nd.gaussian_filter(F0[..., c], 1.2) for c in range(4)]); F0[ab > b * .035] = 0; R0 = np.where(loch[..., None], F0, R0); aus = []
    for k in range(ANZ):
        t = 2 * np.pi * k / ANZ; sx, sy = x.copy(), y.copy()
        for (mx, my, rx, ry, st) in C.get('atem', []):   # Atmen: nur Brust oder Bauch weiten sich ein wenig, am Rand des Felds steht alles still
            du, dv = (u - mx) / rx, (v - my) / ry; g = np.clip(1 - du * du - dv * dv, 0, 1) ** 2 * st * np.sin(t); sx -= g * du * rx / 100 * w0; sy -= g * dv * ry / 100 * h0
        O = np.dstack([nd.map_coordinates(R0[..., c], [sy, sx], order=1) for c in range(4)])
        for p, m, G, weich in T_:
            zu = C.get('zu', {26: .55, 27: 1, 28: 1, 29: .55}).get(k, 0); B = vor(lid(T.copy(), zu, ox, oy, w0, h0, p['augen'], p.get('haut')) if zu and p.get('augen') else T) * weich[..., None]; sx, sy = x.copy(), y.copy()
            for d, g0 in zip(p['dreh'], G):
                px, py = ox + d['um'][0] * w0 / 100, oy + d['um'][1] * h0 / 100; g = nd.map_coordinates(g0, [sy, sx], order=1, mode='nearest'); w = -np.radians(d['grad']) * takt(d, t) * g; rx, ry = sx - px, sy - py; sx = px + rx * np.cos(w) - ry * np.sin(w); sy = py + rx * np.sin(w) + ry * np.cos(w) - d.get('heben', 0) / 100 * h0 * np.sin(t) * g
            E = np.dstack([nd.map_coordinates(B[..., c], [sy, sx], order=1) for c in range(4)]); O = E + O * (1 - E[..., 3:] / 255)
        oa = O[..., 3:] / 255; aus.append(Image.fromarray(np.dstack([O[..., :3] / np.maximum(oa, 1e-3), O[..., 3:]]).clip(0, 255).round().astype('uint8'), 'RGBA'))
    return aus
b, h = C['groesse']; F = bilder(b, h); F[0].save(f'{Z}/{N}.webp', save_all=True, append_images=F[1:], duration=DAUER, loop=0, quality=72, method=4)
f = C.get('icon', 360) / max(b, h); ib, ih = round(b * f), round(h * f); K = [i.resize((ib, ih), Image.LANCZOS) for i in F]
K[0].save(f'{Z}/{N}_i.webp', save_all=True, append_images=K[1:], duration=DAUER, loop=0, quality=GI, alpha_quality=GA, method=4); K[0].save(f'{Z}/{N}_s.webp', quality=88, method=6)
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
    aus[0].save(f'{Z}/{N}_s{s}_i.webp', save_all=True, append_images=aus[1:], duration=DAUER, loop=0, quality=GS, alpha_quality=GA, method=4); aus[0].save(f'{Z}/{N}_s{s}_s.webp', quality=88, method=6); print(N, 'Stufe', s, aus[0].size)
if 'kreis' in C: stufe(2); stufe(3)
