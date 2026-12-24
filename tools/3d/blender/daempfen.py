# Umland außerhalb der Mauern etwas dunkler und ruhiger, damit die Gebäude im Mittelpunkt stehen. python daempfen.py <repo>
import sys,cv2,numpy as np
from PIL import Image
R=sys.argv[1]+'/img/lava/'
def arb(f,ziel,q):
    i=np.asarray(Image.open(f).convert('RGBA')).astype('f');H,W=i.shape[:2];k=W/41.7;yy,xx=np.mgrid[0:H,0:W].astype('f');u=(xx-W/2)/k;v=-(yy-H/2)/k+1.606*.866
    m=np.abs(u)/19.9+np.abs(v)/9.95;d=np.clip((m-1.02)/.12,0,1)[...,None];d=d*d*(3-2*d);c=i[...,:3];l=c@np.array([.299,.587,.114],'f');hell=np.clip((l-90)/110,0,1)[...,None]
    n=(l[...,None]+(c-l[...,None])*.88)*(.80-.16*hell);i[...,:3]=c+(n-c)*d;o=Image.fromarray(np.clip(i,0,255).astype('uint8'));(o.convert('RGB') if ziel=='gelaende' else o).save(R+ziel+'.webp',quality=q,method=5)
arb('lgel.png','gelaende',78);arb('lgel_vorn.png','vorn',80)
