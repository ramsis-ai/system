# freigestellte Bilder und Böden als WebP
cd /home/claude/b3; /home/claude/bl/bin/python - <<'P'
import glob,os
from PIL import Image
Z='/home/claude/demo/img/'
for f in glob.glob('frei/*.png'):
    n=os.path.basename(f)[:-4]
    if n.startswith('dorf'):continue
    n={'fest_c_1':'festung_z1','fest_b_1':'festung_z2','fest_d_1':'festung_z3'}.get(n,n);Image.open(f).save(Z+n+'.webp',quality=84,method=6)
for a in('wild','koenig','maschine','neon'):Image.open(f'boden_{a}.png').convert('RGB').save(Z+f'boden_{a}.webp',quality=72,method=6)
P
ls /home/claude/demo/img | wc -l; du -sh /home/claude/demo/img
