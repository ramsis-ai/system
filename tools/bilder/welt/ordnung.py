# Prüft, ob jede Stufe eines Gebäudes mehr Fläche zeigt als die davor. python3 -I ordnung.py <Ordner mit eingepassten Bildern>
# Higgsfield liefert die Stufen nicht immer in der bestellten Größe. Stimmt die Reihenfolge nicht, die Dateien von Hand umbenennen (auch in hd/ und in masse.json) und die Übersicht ansehen.
import sys, os, glob, re
import numpy as np
from PIL import Image
G = {}
for p in sorted(glob.glob(sys.argv[1] + '/*_[1-5].webp')):
    g, s = re.match(r'(.+)_(\d)\.webp', os.path.basename(p)).groups(); G.setdefault(g, {})[int(s)] = int((np.array(Image.open(p).getchannel('A')) > 200).sum())
for g, m in G.items():
    st = sorted(m); o = sorted(st, key=lambda s: m[s]); print(g, [m[s] // 100 for s in st], '' if o == st else 'Reihenfolge nach Größe: %s' % o)
