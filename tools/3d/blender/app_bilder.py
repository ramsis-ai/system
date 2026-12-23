# Fertige Bilder für die App: python app_bilder.py (aus /home/claude/b3 nach img/wild)
import glob,os
from PIL import Image
Z='/home/claude/system/img/wild/'
for f in glob.glob('frei/*_[1-4].png'):
    n=os.path.basename(f)[:-4]
    if not n.startswith(('fest_','dorf')):Image.open(f).save(Z+n+'.webp',quality=84,method=5)
Image.open('gelaende.png').convert('RGB').save(Z+'gelaende.webp',quality=78,method=5)
Image.open('gelaende_vorn.png').save(Z+'vorn.webp',quality=80,method=5)
Image.open('boden_wild.png').convert('RGB').save(Z+'boden.webp',quality=72,method=5)
