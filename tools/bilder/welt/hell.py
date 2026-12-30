# Hebt zu dunkle Gebäude auf eine gemeinsame Helligkeit (Median der deckenden Stellen), hellere bleiben unberührt. python3 -I hell.py <frei> [Zielwert, Vorgabe 104]
import glob,os,sys,numpy as np
from PIL import Image
P=sorted(glob.glob(sys.argv[1]+'/*.png')); W={}
def lage(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(float); m=a[...,3]>200; y=a[...,:3]@[.3,.59,.11]; return a,m,float(np.median(y[m]))
for p in P: W[os.path.basename(p)[:-4]]=lage(p)[2]
print({k:round(v) for k,v in W.items()})
ziel=float(sys.argv[2]) if len(sys.argv)>2 else 104
for p in P:
    n=os.path.basename(p)[:-4]; a,m,h=lage(p)
    if h>=ziel-4: continue
    g=max(.68,np.log(ziel/255)/np.log(h/255)); c=255*(a[...,:3]/255)**g; y=(c@[.3,.59,.11])[...,None]; c=y+(c-y)*1.08; a[...,:3]=c.clip(0,255); Image.fromarray(a.astype('uint8'),'RGBA').save(p); print(n,round(h),round(g,2))
