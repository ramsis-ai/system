# Stellt Gebäudebilder frei (grauer Grund weg). python3 -I frei_haus.py <Quellordner> <Zielordner> <Vorsilbe>
import sys, os, glob
from rembg import remove, new_session
from PIL import Image
q, z, v = sys.argv[1:4]; s = new_session('isnet-general-use')
for p in sorted(glob.glob(os.path.join(q, v + '*.png'))):
    a = os.path.join(z, os.path.basename(p))
    if os.path.exists(a): continue
    i = Image.open(p).convert('RGB'); i.thumbnail((1440, 1440), Image.LANCZOS)
    remove(i, session=s, post_process_mask=True).save(a); print(os.path.basename(p), flush=True)
print('FERTIG', flush=True)
