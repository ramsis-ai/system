# Bewegte Tiere für die App: python app_tiere.py <tier> <repo> [ms je Bild]   (bewegt/<tier>_*.png -> img/tiere/<tier>.webp groß, <tier>_i.webp Icon 360 px, <tier>_s.webp Standbild)
import sys,glob,os,numpy as np,cv2
from PIL import Image
t,repo=sys.argv[1:3];ms=int(sys.argv[3]) if len(sys.argv)>3 else 90;Z=repo+'/img/tiere/';os.makedirs(Z,exist_ok=True);F=sorted(glob.glob(f'bewegt/{t}_[0-9][0-9][0-9].png'))
def sauber(f):# leichter Schleier am Boden weg: dunkle, halb durchsichtige Punkte sind Schatten
    a=cv2.imread(f,-1).astype(np.float32);d=np.clip(1-a[...,:3].max(2)/46,0,1);A=a[...,3]/255;a[...,3]=255*(A*(1-d)+d*np.clip((A-.17)/.83,0,1)*.92);a[a[...,3]<3]=0;return a
B=[sauber(f) for f in F]
def gr(a,lang):# verkleinern mit vormultiplizierter Deckkraft
    h,w=a.shape[:2];k=lang/max(h,w)
    if k>=1:b=a
    else:p=a.copy();p[...,:3]*=p[...,3:]/255;p=cv2.resize(p,(round(w*k),round(h*k)),interpolation=cv2.INTER_AREA);p[...,:3]/=np.maximum(p[...,3:]/255,1e-3);b=p
    return Image.fromarray(cv2.cvtColor(np.clip(b,0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA))
def film(aus,lang,q):I=[gr(b,lang) for b in B];I[0].save(aus,save_all=True,append_images=I[1:],duration=ms,loop=0,quality=q,alpha_quality=84 if t.split('_s')[0] in('dampfross','krabbe','geist','eisdrache','ross','knochen','knochenkatze','blutross','welpe','phoenix','feuerdrache') else 72,method=4,minimize_size=False,kmin=9,kmax=36);return os.path.getsize(aus)//1024
g=max(B[0].shape[:2]);print(t,len(F),'Bilder','groß',film(Z+t+'.webp',min(g,820),72) if g>500 else '-','KB, Icon',film(Z+t+'_i.webp',360,74),'KB');gr(B[0],360).save(Z+t+'_s.webp',quality=82,method=6)
