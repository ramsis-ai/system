# Trägt vorhandene Bilder in begleiter.js ein: python app_liste.py <repo>
import sys,os,re,json
from PIL import Image
R=sys.argv[1];Z=R+'/img/tiere/';F=sorted(os.listdir(Z)) if os.path.isdir(Z) else [];I=[f[:-7] for f in F if f.endswith('_i.webp')];G=[f[:-5] for f in F if not re.search(r'_[is]\.webp$',f)]
H={};D=R+'/img/held/'
for f in sorted(os.listdir(D)) if os.path.isdir(D) else []:
    if re.search(r'_[ukt]\.webp$',f):continue
    i=Image.open(D+f);H[f[:-5]]=round(i.width/i.height,3)
X=sorted(f[:-5] for f in os.listdir(R+'/img/dinge') if not f.endswith('_m.webp')) if os.path.isdir(R+'/img/dinge') else []
p=R+'/begleiter.js';t=open(p).read();t=re.sub(r'export const DA = .*;','export const DA = '+json.dumps(dict(g=G,i=I))+';',t);t=re.sub(r'export const HELD = \{.*?\};','export const HELD = '+json.dumps(H)+';',t);open(p,'w').write(t)
p=R+'/app.js';t=open(p).read();t=re.sub(r'DINGDA = new Set\(\[.*?\]\)','DINGDA = new Set('+json.dumps(X)+')',t);open(p,'w').write(t);print('groß',G,'\nIcons',I,'\nHeld',H,'\nDinge',X)
