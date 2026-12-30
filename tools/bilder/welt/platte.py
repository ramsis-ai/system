# Setzt die runde Platte wieder ein, wenn sie beim Freistellen Löcher bekommen hat (graue Platte auf grauem Grund). python3 -I platte.py <roh> <frei> [höchste Stufe, Vorgabe 5]
# Die Ellipse misst es am Bild selbst. Ist der Rand dort zu weit weg, kommt sie aus dem Bild der höchsten Stufe: Higgsfield lässt die Platte in allen Stufen fast gleich groß und an derselben Stelle.
import sys, os, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R, F = sys.argv[1:3]; ST = sys.argv[3] if len(sys.argv) > 3 else '5'
def ellipse(p):
    m = np.array(Image.open(p).convert('RGBA').getchannel('A')) > 60; ys, xs = np.where(m); b = ys.max(); u = int(ys.min() + .55 * (b - ys.min()))
    br = [(np.ptp(np.where(m[y])[0]) if m[y].any() else 0) for y in range(u, b + 1)]; mx = 0; ende = 0
    for k in range(len(br) - 1, -1, -1):
        if br[k] > mx: mx = br[k]
        elif br[k] < mx - max(14, .02 * mx): ende = k; break
    z = [u + k for k in range(ende, len(br)) if br[k] >= mx - 6]; yc = float(np.mean(z)); q = np.where(m[int(round(yc))])[0]; return q.min(), q.max(), yc, b
for p5 in sorted(glob.glob(f'{F}/*_{ST}.png')):
    E5 = ellipse(p5); g = os.path.basename(p5)[:-4].rsplit('_', 1)[0]
    for p in sorted(glob.glob(f'{F}/{g}_*.png')):
        if p == p5: continue
        l, r, yc, b = ellipse(p)
        if abs((r - l) - (E5[1] - E5[0])) > .12 * (E5[1] - E5[0]) or b - yc < .8 * (E5[3] - E5[2]): l, r, yc, b = E5; print('  Ellipse der höchsten Stufe für', os.path.basename(p))
        f = Image.open(p).convert('RGBA'); M = Image.new('L', f.size, 0); ImageDraw.Draw(M).ellipse([l + 2, 2 * yc - b + 2, r - 2, b - 2], fill=255)
        a = np.asarray(f.getchannel('A')); n = np.maximum(a, np.asarray(M.filter(ImageFilter.GaussianBlur(1.2)))); neu = int(((n > 200) & (a < 60)).sum())
        if neu < 400: continue
        o = Image.open(os.path.join(R, os.path.basename(p))).convert('RGB').resize(f.size, Image.LANCZOS); q = np.asarray(f).copy(); w = n > a; q[w, :3] = np.asarray(o)[w]; q[..., 3] = n; Image.fromarray(q, 'RGBA').save(p); print(os.path.basename(p), neu)
