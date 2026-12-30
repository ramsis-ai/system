# v132: Hintergrund für den Fleißpfad von unten nach oben (neues Layout).
# img/pfad.webp besteht aus 9 Landschaften, oben der Start. Hier wird die Reihenfolge umgedreht, jede Landschaft bleibt aufrecht.
# An den Nähten wird über 50 Pixel weich überblendet. Aufruf: python tools/layout/pfad.py
import os
import numpy as np
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
p = np.asarray(Image.open(os.path.join(R, "img", "pfad.webp")).convert("RGB")).astype(float)
H, n, U, out = p.shape[0], 9, 50, None
for k in range(n - 1, -1, -1):
    z = p[max(0, k * H // n - U // 2):min(H, (k + 1) * H // n + U // 2)]
    if out is None:
        out = z
        continue
    w = np.linspace(0, 1, U)[:, None, None]
    out = np.concatenate([out[:-U], out[-U:] * (1 - w) + z[:U] * w, z[U:]])
Image.fromarray(out.astype("uint8")).resize((800, H), Image.LANCZOS).save(os.path.join(R, "img", "pfad_hoch.webp"), quality=82)
print("img/pfad_hoch.webp", out.shape)
