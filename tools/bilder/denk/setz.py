# Setzt die neuen Denkmäler auf den vorhandenen Ring mit den 12 Etappensteinen (nur die Mitte ist neu). python3 -I setz.py <roh> <frei> <alt/hd> <aus>
import sys,os,glob,json
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
R,F,D,A=sys.argv[1:5]; G=2048; os.makedirs(A+'/hd',exist_ok=True)
CX,CY,RX,RY=479.5,648,183.5,94   # weiße Scheibe innen im Ring, gemessen in der großen Fassung (960)
lade=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(float)
# Ring mit n goldenen Steinen, Stein 1 hinten rechts, dann im Uhrzeigersinn
B0,B3,B12,R3=[lade(f'{D}/{n}.webp') for n in ('baum_0','baum_3','baum_12','redner_3')]
yy,xx=np.mgrid[0:960,0:960]; w=(np.degrees(np.arctan2((yy-655)/RY,(xx-CX)/RX))+90)%360; rad=np.hypot((xx-CX)/RX,(yy-650)/RY)
def ring(n):
    o=B0.copy()
    for k in range(1,n+1):
        q=R3 if k==1 else np.roll(R3[:,::-1],int(round(2*CX))-959,axis=1) if k==12 else B3 if k<4 else B12
        z=(w>=(k-1)*30)&(w<k*30)&(rad>1.03)&(rad<1.36)&(B0[...,3]>200)&(q[...,3]>200); o[z,:3]=q[z,:3]
    return Image.fromarray(o.astype('uint8'),'RGBA')
def ellipse(m):
    ys,xs=np.where(m); b=ys.max(); u=int(b-.30*m.shape[0]); br=[np.ptp(np.where(m[y])[0]) if m[y].any() else 0 for y in range(u,b+1)]; mx=0; ende=0
    for k in range(len(br)-1,-1,-1):
        if br[k]>mx: mx=br[k]
        elif br[k]<mx-max(14,.02*mx): ende=k; break
    z=[u+k for k in range(ende,len(br)) if br[k]>=mx-6]; yc=float(np.mean(z)); q=np.where(m[int(round(yc))])[0]; return q.min(),q.max(),yc,b
def ruecke(im,e,z=(420,980,1290,0)): # Platte jedes Bildes auf dieselbe Stelle und Größe
    f=(PL[1]-PL[0])/(e[1]-e[0]); return im.transform((G,G),Image.AFFINE,(1/f,0,e[0]-PL[0]/f,0,1/f,e[3]-PL[3]/f),Image.BICUBIC)
def bild(n):
    f=Image.open(f'{F}/{n}.png').convert('RGBA').resize((G,G),Image.LANCZOS); return f,ellipse(np.asarray(f)[...,3]>200)
P,PL=bild('platte'); pa=np.asarray(P).astype(float); PCX=(PL[0]+PL[1])/2; PY=PL[2]; yy2=np.mgrid[0:G,0:G][0]; RYP=(PL[1]-PL[0])/2*RY/RX; NUR=sys.argv[5] if len(sys.argv)>5 else ''
def ding(n): # Objekt ohne Platte: was sich von der leeren Platte unterscheidet, Schatten auf dem Rasen zählt nicht
    f,e=bild(n); f=ruecke(f,e); a=np.asarray(f).astype(float); d=np.abs(a[...,:3]-pa[...,:3]).max(2); gr=(a[...,1]>a[...,0]+6)&(a[...,1]>a[...,2]+25)
    rand=(np.ptp(a[...,:3],2)<26)&(np.ptp(pa[...,:3],2)<26)&(pa[...,3]>200)
    m=(a[...,3]>120)&(((pa[...,3]<120))|((d>34)&~gr&~rand)); m=nd.binary_opening(m,iterations=2); m=nd.binary_closing(m,iterations=6); m=nd.binary_fill_holes(m)
    # Dünne Bögen vom Plattenrand weg, Lücken am Rand im Objekt schließen, feine Teile (Fahne, Blätter) nur nah am Kern behalten
    st=nd.generate_binary_structure(2,2); hoch=pa[...,3]<120; D=lambda q,r:nd.distance_transform_edt(~q)<=r; E=lambda q,r:nd.distance_transform_edt(q)>r
    kern=D(E(m,9),9)&m; dg=nd.gaussian_filter(d,4); rq=np.hypot((np.mgrid[0:G,0:G][1]-PCX)/((PL[1]-PL[0])/2),(yy2-PY)/RYP); hell=(a[...,:3].min(2)>168)|(dg<16); kern&=~(hell&(rq>.8)&(rq<1.06)&(pa[...,3]>120)&(np.ptp(a[...,:3],2)<40)); kern=(E(D(kern,12),12)&~((rq>.8)&(rq<1.06)&(dg<16)))|kern; kern=D(E(kern,5),5)&kern; kern&=a[...,3]>120; fein=m&D(kern,16)&(hoch|D(kern,5)); oben=m&hoch; l,c=nd.label(oben|kern,st); ok=np.unique(l[kern]); m=kern|fein|(np.isin(l,ok[ok>0])&oben&(yy2<PY-RYP*.9))
    m=nd.binary_fill_holes(m); l,c=nd.label(m); g=nd.sum(m,l,range(1,c+1)); rr=np.hypot((np.mgrid[0:G,0:G][1]-PCX)/((PL[1]-PL[0])/2),(yy2-PY)/RYP); rm=nd.mean(rr,l,range(1,c+1)); im=nd.minimum(rr,l,range(1,c+1)); m=np.isin(l,[i+1 for i,x in enumerate(g) if x>2500 and not (im[i]>.6 and x<60000 and rm[i]>.75)]); al=np.minimum(nd.gaussian_filter(m.astype(float),1.5)*255,a[...,3]); o=a.copy(); o[...,3]=al
    ys,xs=np.where(al>120); return Image.fromarray(o.astype('uint8'),'RGBA'),PY-ys.min(),ys.max(),xs.max()-xs.min()
def stell(o,sx,sy,fuss,schatten=True): # Objekt skaliert um den Fußpunkt auf die leere Platte
    T=P.copy(); 
    q=o.transform((G,G),Image.AFFINE,(1/sx,0,PCX-PCX/sx,0,1/sy,fuss-fuss/sy),Image.BICUBIC)
    s=np.asarray(q.getchannel('A')).astype(float); flach=nd.zoom(s,(.5,1),order=1); k=Image.new('L',(G,G),0); k.paste(Image.fromarray(flach.astype('uint8')),(90,int(fuss-fuss*.5)-10)); k=k.point(lambda v:int(v*.42)).filter(ImageFilter.GaussianBlur(14))
    pm=np.minimum(np.asarray(k),pa[...,3]*.42); sch=Image.new('RGBA',(G,G),(10,24,10,0)); sch.putalpha(Image.fromarray(pm.astype('uint8'))); T.alpha_composite(sch); T.alpha_composite(q); return T
def fertig(art,n,T):
    f=2*(RX-5)/(PL[1]-PL[0]); w=round(G*f); t=T.resize((w,w),Image.LANCZOS); K=Image.new('RGBA',(960,960),(0,0,0,0)); K.alpha_composite(ring(n)); x=round(CX-PCX*f); y=round(CY+RY-3-PL[3]*f)
    s=Image.new('L',(960,960),0); ImageDraw.Draw(s).ellipse([CX-RX+2,CY-RY+4,CX+RX+4,CY+RY+5],fill=120); e=Image.new('RGBA',(960,960),(10,12,20,0)); e.putalpha(s.filter(ImageFilter.GaussianBlur(4))); K.alpha_composite(e)
    L=Image.new('RGBA',(960,960),(0,0,0,0)); L.paste(t,(x,y)); K.alpha_composite(L); K.save(f'{A}/hd/{art}_{n}.webp',quality=90,method=4); K.resize((480,480),Image.LANCZOS).save(f'{A}/{art}_{n}.webp',quality=90,method=4)
    al=np.asarray(L)[...,3]; ys,_=np.where(al>60); return ys.min()
def roh(n): f,e=bild(n); return ruecke(f,e)
aus={}
if NUR in ('','baum'):
    # Baum: 1 bis 6 aus den jungen Bäumen, 7 bis 11 aus dem großen, gleichmäßig höher
    O={k:ding(f'baum_{k}') for k in (1,3,5,11)}; h1,h11=O[1][1],O[11][1]; print('Baum Höhen',{k:round(v[1]) for k,v in O.items()})
    for n in range(1,12):
        k=1 if n<3 else 3 if n<5 else 5 if n<7 else 11; o,h,fu,_=O[k]; z=(h1+(h11-h1)*((n-1)/10)**.8)/h*(.88 if k==3 else 1); aus['baum',n]=fertig('baum',n,stell(o,z,z,min(fu,PY+60)))
    aus['baum',12]=fertig('baum',12,roh('baum_12'))
if NUR in ('','gipfel'):
    # Berg: das ganze Bild samt eigener Platte, nur die Mitte wird sanft höher oder flacher gezogen. So entsteht am Plattenrand keine Naht
    O={k:roh(f'gipfel_{k}') for k in (1,3,5,7,9,11)}; H={k:PY-np.where(np.asarray(v)[...,3]>120)[0].min() for k,v in O.items()}; print('Berg Höhen',{k:round(v) for k,v in H.items()}); R0=(PL[1]-PL[0])/2; YY,XX=np.mgrid[0:G,0:G].astype(float)
    def zieh(im,z):
        s=np.clip((.88-np.abs(XX-PCX)/R0)/.4,0,1); s=s*s*(3-2*s); q=1+(z-1)*s; ys=np.where(YY<PY,PY-(PY-YY)/q,YY); a=np.asarray(im).astype(float); a[...,:3]*=a[...,3:]/255
        o=np.stack([nd.map_coordinates(a[...,c],[ys,XX],order=1) for c in range(4)],2); o[...,:3]=np.where(o[...,3:]>0,o[...,:3]*255/np.maximum(o[...,3:],1e-6),0); return Image.fromarray(o.clip(0,255).astype('uint8'),'RGBA')
    def klein(z): # Stufe 1: nur die Felsen in der Mitte, auf der leeren Platte, alles am Plattenrand bleibt weg
        o,h,fu,_=ding('gipfel_1'); a=np.asarray(o).copy(); a[...,3]=np.where(np.abs(XX-PCX)<.62*R0,a[...,3],0); return stell(Image.fromarray(a,'RGBA'),.6,.6,fu)
    h1,h11=min(H[1],H[11]*.42),H[11]
    for n in range(1,12):
        k=n if n%2 else min((n-1,n+1),key=lambda j:abs(H[j]-(h1+(h11-h1)*(n-1)/10))); z=(h1+(h11-h1)*(n-1)/10)/H[k]; print(n,k,round(z,2)); aus['gipfel',n]=fertig('gipfel',n,klein(z) if n==1 else O[k] if abs(z-1)<.01 else zieh(O[k],z))
    aus['gipfel',12]=fertig('gipfel',12,roh('gipfel_12'))
if NUR in ('','redner'):
    # Bühne: 1 bis 9 wie erzeugt, 10 und 11 das Mikrofon ohne Schallwellen auf Stufe 9
    for n in range(1,10): aus['redner',n]=fertig('redner',n,roh(f'redner_{n}'))
    r9,r12=roh('redner_9'),roh('redner_12'); a=np.asarray(r12).copy(); oben=np.where(np.asarray(r9)[...,3]>120)[0].min(); mx=np.zeros((G,G),bool); mx[:oben+50,int(PCX-150):int(PCX+150)]=1
    c=a[...,:3].astype(int); m=mx&(a[...,3]>150)&((c[...,0]-c[...,2]>45)|(c.max(2)<120)); m=nd.binary_opening(m,iterations=2); l,cc=nd.label(nd.binary_closing(m,iterations=8)); g=nd.sum(np.ones_like(l),l,range(1,cc+1)); m=nd.binary_fill_holes(l==1+int(np.argmax(g))); a[...,3]=(nd.gaussian_filter(m.astype(float),1.2)*255).clip(0,255); mic=Image.fromarray(a,'RGBA'); fu=np.where(m)[0].max()
    for n,z in ((10,.72),(11,1)): T=r9.copy(); T.alpha_composite(mic.transform((G,G),Image.AFFINE,(1/z,0,PCX-PCX/z,0,1/z,fu-fu/z),Image.BICUBIC)); aus['redner',n]=fertig('redner',n,T)
    aus['redner',12]=fertig('redner',12,r12)
for a_ in ((NUR,) if NUR else ('baum','gipfel','redner')):
    for q in ('','hd/'): Image.open(f'{D}/{a_}_0.webp' if q else f'{D}/../{a_}_0.webp').save(f'{A}/{q}{a_}_0.webp',quality=92)
    print(a_,[int(aus[a_,n]) for n in range(1,13)])
if NUR: sys.exit()
W=190; B=Image.new('RGB',(13*W,3*W+60),(110,170,80))
for r,a_ in enumerate(('baum','gipfel','redner')):
    for n in range(13): i=Image.open(f'{A}/{a_}_{n}.webp').convert('RGBA').crop((60,20,420,440)).resize((W,round(W*420/360)),Image.LANCZOS); B.paste(i,(n*W,r*(W+18)),i)
B.save(A+'/sicht.jpg',quality=90)
