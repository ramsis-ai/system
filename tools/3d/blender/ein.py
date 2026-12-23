# Bilder eines Zeitalters für die App: python ein.py koenig khd k | maschine mhd m   (Ziel: Repo-Ordner als 4. Angabe)
import sys,glob,os
from PIL import Image
zeit,qu,k,repo=sys.argv[1:5];Z=f'{repo}/img/{zeit}/';os.makedirs(Z+'hd',exist_ok=True)
for f in glob.glob(qu+'/*.png'):
    n=os.path.basename(f)[:-4];i=Image.open(f);i.save(Z+f'hd/{n}.webp',quality=80,method=5) if n!='bauplatz_1' else 0;i.resize((480,480),Image.LANCZOS).save(Z+n+'.webp',quality=84,method=5)
for a,b,q,rgb in((f'{k}gel.png','gelaende',78,1),(f'{k}gel_vorn.png','vorn',80,0),(f'buehne_{zeit}.png','buehne',74,1)):
    if os.path.exists(a):i=Image.open(a);(i.convert('RGB') if rgb else i).save(Z+b+'.webp',quality=q,method=5)
for i in range(4):Image.open(f'{k}leute_{i}.png').save(Z+f'leute_{i}.webp',quality=86);Image.open(f'{k}geher_{i}.png').save(Z+f'geher_{i}.webp',quality=88)
