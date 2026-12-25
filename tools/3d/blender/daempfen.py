# Umland außerhalb der Mauern etwas dunkler und ruhiger, damit die Gebäude im Mittelpunkt stehen. python daempfen.py <repo> lava|blut
import sys,os,numpy as np
from PIL import Image
Z=sys.argv[2];R=sys.argv[1]+f'/img/{Z}/';pr,satt,hell_,ab=dict(eis=('e',.92,.86,.16),lava=('l',.88,.80,.16),blut=('b',.84,.86,.16))[Z]
def arb(f,ziel,q):
    i=np.asarray(Image.open(f).convert('RGBA')).astype('f');H,W=i.shape[:2];k=W/41.7;yy,xx=np.mgrid[0:H,0:W].astype('f');u=(xx-W/2)/k;v=-(yy-H/2)/k+1.606*.866
    m=np.abs(u)/19.9+np.abs(v)/9.95;d=np.clip((m-1.02)/.12,0,1)[...,None];d=d*d*(3-2*d);c=i[...,:3];l=c@np.array([.299,.587,.114],'f');hell=np.clip((l-90)/110,0,1)[...,None]
    n=(l[...,None]+(c-l[...,None])*satt)*(hell_-ab*hell);i[...,:3]=c+(n-c)*d;o=Image.fromarray(np.clip(i,0,255).astype('uint8'));(o.convert('RGB') if ziel=='gelaende' else o).save(R+ziel+'.webp',quality=q,method=5)
if os.path.exists(pr+'gel.png'):arb(pr+'gel.png','gelaende',78)
if os.path.exists(pr+'gel_vorn.png'):arb(pr+'gel_vorn.png','vorn',80)
elif Z=='blut':arb(R+'vorn.webp','vorn',82)# Vorlage aus der App, nur einmal anwenden
