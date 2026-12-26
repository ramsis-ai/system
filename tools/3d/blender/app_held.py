# Schattenjäger für die App: python app_held.py <repo> [name,name]   (held/<name>.png samt _m.png -> img/held/<name>.webp, _u und _k = Masken, _t = klein)
import sys,glob,os,numpy as np,cv2,json
from PIL import Image
repo=sys.argv[1];Z=repo+'/img/held/';os.makedirs(Z,exist_ok=True);AR={}
for f in sorted(glob.glob('held/*.png')):
    n=os.path.basename(f)[:-4]
    if n.endswith('_m') or(len(sys.argv)>2 and n not in sys.argv[2].split(',')):continue
    a=cv2.imread(f,-1).astype(np.float32);m=cv2.imread(f[:-4]+'_m.png',-1).astype(np.float32);k=n.replace('_stand','')
    d=np.clip(1-a[...,:3].max(2)/46,0,1);A=a[...,3]/255;a[...,3]=255*(A*(1-d)+d*np.clip((A-.17)/.83,0,1)*.92);a[a[...,3]<3]=0
    g=Image.fromarray(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA));AR[k]=round(g.width/g.height,3);g.save(Z+k+'.webp',quality=86,method=6);t=g.copy();t.thumbnail((140,140),Image.LANCZOS)
    if '_stand' in n:t.save(Z+k+'_t.webp',quality=82,method=6)
    for c,s in((2,'u'),(1,'k')):
        x=np.clip(m[...,c]*(m[...,3]/255 if m.shape[2]==4 else 1),0,255).astype(np.uint8);x=cv2.GaussianBlur(x,(0,0),.7);o=np.zeros((*x.shape,4),np.uint8);o[...,:3]=255;o[...,3]=x;Image.fromarray(o).resize((g.width//2,g.height//2),Image.LANCZOS).save(Z+f'{k}_{s}.webp',quality=60,method=6)
print(json.dumps(AR),sum(os.path.getsize(Z+f) for f in os.listdir(Z))//1024,'KB')
