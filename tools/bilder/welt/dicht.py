# Schließt Löcher im freigestellten Bild: Stellen, die sich klar vom grauen Grund abheben und zwischen deckenden Teilen liegen, werden wieder deckend. python3 dicht.py <roh> <frei>
import sys,glob,os
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
R,F=sys.argv[1:3]
for p in sorted(glob.glob(F+'/*.png')):
    f=Image.open(p).convert('RGBA'); r=np.asarray(Image.open(os.path.join(R,os.path.basename(p))).convert('RGB').resize(f.size,Image.LANCZOS)).astype(float); a=np.asarray(f.getchannel('A')).astype(float)
    m=a>120; sat=r.max(2)-r.min(2); hell=r.mean(2)
    k=26; pad=np.pad(m,k); zu=nd.binary_closing(pad,structure=nd.generate_binary_structure(2,1),iterations=k)[k:-k,k:-k]
    # Loch im Bild (eingeschlossen) oder Bucht: nur Farbiges zurückholen, grauer Grund und Schatten bleiben weg
    loch=nd.binary_fill_holes(m)&~m; l,c=nd.label(loch)
    gut=np.zeros_like(m)
    if c:
        s=nd.mean(sat,l,range(1,c+1)); y=nd.center_of_mass(loch,l,range(1,c+1)); ys=np.where(m)[0]; u=ys.min()+.6*(ys.max()-ys.min())
        gut=np.isin(l,[i+1 for i in range(c) if s[i]>22 or y[i][0]>u])
    bucht=nd.binary_opening((zu&~m)&(sat>30),iterations=2)
    neu=nd.binary_closing(gut|bucht,iterations=3)&~m
    if neu.sum()<30: continue
    v=np.asarray(Image.fromarray((neu*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float); o=np.maximum(a,np.where(neu,255,v*(nd.binary_dilation(neu,iterations=2)))); q=np.asarray(f).copy(); w=o>a; q[w,:3]=r[w].astype('uint8'); q[...,3]=o.astype('uint8'); Image.fromarray(q,'RGBA').save(p); print(os.path.basename(p),int(neu.sum()))
