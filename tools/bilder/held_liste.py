# Trägt alle Bilder aus img/held in die Liste HELD von begleiter.js ein: python3 tools/bilder/held_liste.py   (nach app_held.py aufrufen)
import glob,os,re,json
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))));H={}
for f in sorted(glob.glob(R+'/img/held/*.webp')):
    n=os.path.basename(f)[:-5]
    if n.endswith(('_k','_u','_t','_s')):continue
    w,h=Image.open(f).size;H[n]=round(w/h,3)
p=R+'/begleiter.js';t=open(p).read();neu,z=re.subn(r'export const HELD = \{[^}]*\};','export const HELD = '+json.dumps(H,sort_keys=True)+';',t);assert z==1
open(p,'w').write(neu);print(len(H),'Bilder',[k for k in H if k not in t])
