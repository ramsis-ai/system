# Schritt 2: Umhang und Klinge mit Segment Anything abgrenzen, Punkte im Bild 748x1000 (g_<n>.png). python sam.py <Ordner> [Namen ...]
import sys, json
import numpy as np
from rembg import remove, new_session
from PIL import Image
D = sys.argv[1]; P = json.load(open(sys.argv[0].replace('sam.py', 'punkte.json'))); N = sys.argv[2:] or list(P)
ses = new_session("sam")
def sam(im, pos, neg):
    m = remove(im, session=ses, only_mask=True, sam_prompt=[{"type": "point", "data": list(p), "label": 1} for p in pos] + [{"type": "point", "data": list(p), "label": 0} for p in neg])
    return np.array(m.convert('L')) > 127
for n in N:
    im = Image.open(f'{D}/g_{n}.png').convert('RGB'); U = [sam(im, r['pos'], r['neg']) for r in P[n]['u']]; k = sam(im, P[n]['k']['pos'], P[n]['k']['neg'])
    np.savez_compressed(f'{D}/m_{n}.npz', u=np.stack(U), k=k); print(n, [int(x.sum()) for x in U], int(k.sum()), flush=True)
