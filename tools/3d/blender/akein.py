# Akademie-Bilder in die App legen: python akein.py <repo>   (Quelle akhd/<zeit>/akad_<stufe>.png, 960 px freigestellt)
import sys,glob,os
from PIL import Image
repo=sys.argv[1];n=0
for f in sorted(glob.glob('akhd/*/akad_*.png')):
    z=f.split('/')[1];st=os.path.basename(f)[:-4];Z=f'{repo}/img/{z}/';os.makedirs(Z+'hd',exist_ok=True);i=Image.open(f)
    assert i.size==(960,960) and i.mode=='RGBA',(f,i.size,i.mode)
    i.save(Z+f'hd/{st}.webp',quality=80,method=5);i.resize((480,480),Image.LANCZOS).save(Z+st+'.webp',quality=84,method=5);n+=1
print(n,'Bilder')
