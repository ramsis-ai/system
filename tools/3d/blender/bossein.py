# Boss-Bilder für die App: python bossein.py <repo> [Ordner]
import sys,os
from PIL import Image
Z=sys.argv[1]+'/img/boss/';os.makedirs(Z,exist_ok=True);o=sys.argv[2] if len(sys.argv)>2 else 'helden'
for n in('koloss','wyrm','maske','stunde','schlund','gaukler','flakon','kern','waechter'):
    f=next((p for p in(f'{o}/t_boss_{n}.png',f't_boss_{n}.png') if os.path.exists(p)));i=Image.open(f).convert('RGBA');i.resize((720,720),Image.LANCZOS).save(Z+n+'.webp',quality=84,method=6);b=i.getchannel('A').point(lambda v:255 if v>90 else 0).getbbox();c=[(b[0]+b[2])/2,(b[1]+b[3])/2];s=max(b[2]-b[0],b[3]-b[1])/2;i.crop((int(c[0]-s),int(c[1]-s),int(c[0]+s),int(c[1]+s))).resize((160,160),Image.LANCZOS).save(Z+n+'_k.webp',quality=82,method=6);print(n,f)
