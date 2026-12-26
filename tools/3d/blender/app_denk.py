# Denkmäler für die App: python app_denk.py <repo>   (st/dhd/<art>_<n>.png -> img/denk/<art>_<n>.webp 480 px, hd/ 960 px)
import sys,glob,os
from PIL import Image
Z=sys.argv[1]+'/img/denk/';os.makedirs(Z+'hd',exist_ok=True)
for f in sorted(glob.glob((sys.argv[2] if len(sys.argv)>2 else 'st/dhd')+'/*.png')):n=os.path.basename(f)[:-4];i=Image.open(f);i.save(Z+f'hd/{n}.webp',quality=80,method=5);i.resize((480,480),Image.LANCZOS).save(Z+n+'.webp',quality=84,method=5)
print(len(os.listdir(Z))-1,'Bilder')
