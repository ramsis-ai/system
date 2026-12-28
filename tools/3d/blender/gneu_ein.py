# Gelände mit neuem Viertel (v110) in die App: freie Denkmal-Plätze einblenden, Umland wie bisher dämpfen (Blut, Lava, Eis), als webp speichern.
# python3 gneu_ein.py <repo> [zeit ...]   Quellen: gneu/<k>gel.png, gneu/<k>gel_vorn.png, frei_<zeit>_<0|1>.png
import sys,os,numpy as np,cv2
from PIL import Image,ImageDraw
R=sys.argv[1];K=dict(maschine='m',neon='n',schatten='s',blut='b',geist='g',lava='l',eis='e');PL=[(327.5,538.1),(463.75,606.2),(600,674.4)]
DA=dict(eis=(.92,.86,.16),lava=(.88,.80,.16),blut=(.84,.86,.16));D_=6.7;L=2.06*D_;L2=3.06*D_;YB=1.06*D_
def daempf(i,satt,hell_,ab):# wie daempfen.py, aber das neue Viertel gehört zum Dorf
    H,W=i.shape[:2];k=W/41.7;yy,xx=np.mgrid[0:H,0:W].astype('f');u=(xx-W/2)/k;v=-(yy-H/2)/k+1.606*.866;x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2
    s1=np.maximum(np.abs(x),np.abs(y))-14.35;cx,cy,hx,hy=(L+L2)/2,(YB-L)/2,(L2-L)/2+.55,(YB+L)/2+.55;s2=np.maximum(np.abs(x-cx)-hx,np.abs(y-cy)-hy)
    d=np.clip(np.minimum(s1,s2)/1.69,0,1)[...,None];d=d*d*(3-2*d);c=i[...,:3];l=c@np.array([.299,.587,.114],'f');hell=np.clip((l-90)/110,0,1)[...,None]
    n=(l[...,None]+(c-l[...,None])*satt)*(hell_-ab*hell);i[...,:3]=c+(n-c)*d;return i
for z in (sys.argv[2:] or K):
    k_=K[z]
    for v,n,q,src in((0,'gelaende',78,f'gneu/{k_}gel.png'),(1,'vorn',80,f'gneu/{k_}gel_vorn.png')):
        a=np.asarray(Image.open(src).convert('RGBA')).astype(np.float32);b=np.asarray(Image.open(f'frei_{z}_{v}.png').convert('RGBA').resize((a.shape[1],a.shape[0]),Image.LANCZOS)).astype(np.float32);k=a.shape[1]/1200
        M=Image.new('L',(a.shape[1],a.shape[0]),0);d=ImageDraw.Draw(M)
        for x,y in PL:d.polygon([((x+p)*k,(y+q_)*k) for p,q_ in((-112,4),(-104,-118),(0,-150),(112,-118),(140,-6),(8,60))],fill=255)
        m=cv2.GaussianBlur(np.asarray(M).astype(np.float32)/255,(0,0),7*k)[...,None];aa,ba=a[...,3:]/255,b[...,3:]/255;A=aa*(1-m)+ba*m;C=(a[...,:3]*aa*(1-m)+b[...,:3]*ba*m)/np.maximum(A,1e-3);o=np.dstack([C,A*255])
        if z in DA and os.environ.get('DAEMPF','1')=='1':o=daempf(o,*DA[z])
        o=Image.fromarray(np.clip(o,0,255).astype(np.uint8));(o.convert('RGB') if n=='gelaende' else o).save(f'{R}/img/{z}/{n}.webp',quality=q,method=5)
    print(z,'ok')
