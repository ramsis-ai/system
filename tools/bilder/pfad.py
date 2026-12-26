# Landschaft für den Fleißpfad: aus jedem Zeitalter ein Streifen der Baubühne, der Weg in der Mitte herausgeschnitten, weich überblendet. python pfad.py <repo>
import sys, numpy as np
from PIL import Image
B=sys.argv[1]+'/img/';Z=['wild','koenig','maschine','neon','schatten','blut','geist','lava','eis'];N={'geist':815,'lava':905,'eis':905}
W=800;SH=236;BL=70;H=SH*9;out=np.zeros((H,W,3),np.float32);w=np.zeros((H,1,1),np.float32)
for k,z in enumerate(Z):
    i=Image.open(f'{B}{z}/buehne.webp').convert('RGB');n=N.get(z,960);m=90;y0=1330;hh=int((SH+BL)*(2*n-m)/W);y0=min(y0,2200-hh)
    L=np.asarray(i.crop((0,y0,n,y0+hh)),np.float32);R=np.asarray(i.crop((2200-n,y0,2200,y0+hh)),np.float32)
    S=np.zeros((hh,2*n-m,3),np.float32);a=np.linspace(0,1,m)[None,:,None];S[:,:n-m]=L[:,:n-m];S[:,n:]=R[:,m:];S[:,n-m:n]=L[:,n-m:]*(1-a)+R[:,:m]*a
    s=np.asarray(Image.fromarray(S.astype('uint8')).resize((W,SH+BL),Image.LANCZOS),np.float32);y=k*SH-BL//2
    g=np.ones((SH+BL,1,1),np.float32);r=np.linspace(0,1,BL)[:,None,None];r=r*r*(3-2*r);g[:BL]=r;g[-BL:]=1-r
    a0=max(0,-y);a1=min(SH+BL,H-y);out[y+a0:y+a1]+=s[a0:a1]*g[a0:a1];w[y+a0:y+a1]+=g[a0:a1]
Image.fromarray((out/np.maximum(w,1e-3)).clip(0,255).astype('uint8')).save(B+'pfad.webp',quality=72,method=6)
