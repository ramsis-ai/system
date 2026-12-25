# Volumenfeuer für die 3D-Entwürfe: rechnet Flammen als Strömung (feuer.c) und legt sie mit Tiefe, Rauch und Funken ins fertige Bild.
# gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC feuer.c -o libfeuer.so -lm
import ctypes,os,numpy as np,cv2
from ctypes import c_float as F_,c_int as I_,c_void_p as P_
L=ctypes.CDLL(os.path.dirname(os.path.abspath(__file__))+'/libfeuer.so');L.neu.restype=P_;L.feld.restype=P_
a_=lambda x:np.ascontiguousarray(x,np.float32)
pt=lambda x:x.ctypes.data_as(P_)
def tafel(P):# Farbtafel aus (Hitze,(r,g,b)) in linearem Licht
    x=[p[0] for p in P];return a_(np.stack([np.interp(np.linspace(0,1,64),x,[p[1][i] for p in P]) for i in range(3)],1))
FEUER=tafel([(0,(.03,.002,.0)),(.1,(.16,.01,.001)),(.2,(.6,.045,.003)),(.32,(1.35,.17,.006)),(.46,(2.2,.5,.02)),(.62,(3.0,1.15,.09)),(.8,(3.8,2.2,.45)),(1,(4.6,3.6,1.6))])
SEELE=tafel([(0,(.002,.03,.03)),(.12,(.004,.12,.1)),(.24,(.012,.42,.33)),(.38,(.05,1.0,.75)),(.55,(.2,1.8,1.4)),(.75,(.8,2.6,2.2)),(1,(2.2,3.4,3.1))])
EIS=tafel([(0,(.005,.02,.05)),(.12,(.012,.07,.2)),(.24,(.05,.28,.75)),(.38,(.2,.8,1.6)),(.55,(.7,1.7,2.5)),(.75,(1.7,2.6,3.1)),(1,(3,3.4,3.6))])
VIOLETT=tafel([(0,(.02,.003,.05)),(.12,(.07,.01,.2)),(.24,(.3,.04,.8)),(.38,(.8,.14,1.8)),(.55,(1.6,.5,2.8)),(.75,(2.4,1.3,3.3)),(1,(3.3,2.8,3.7))])
class Feuer:
    def __init__(s,lo,hi,h,auftrieb=5,wirbel=9,kuehl2=1.1,kuehl1=.35,rauch=.8,rauchweg=.35,unruhe=9,druck=3,seed=1):
        s.lo,s.h=np.array(lo,float),h;s.n=[int((b-a)/h)+1 for a,b in zip(lo,hi)];s.s=P_(L.neu(*s.n,F_(h),*[F_(x) for x in lo]));s.P=a_([auftrieb,wirbel,kuehl2,kuehl1,rauch,rauchweg,unruhe,druck]);s.f=np.zeros((0,7),np.float32);s.rg=np.random.default_rng(seed);s.t=0
    def lauf(s,quellen,schritte,dt=.02,it=18,funken=0,leben=1.1,fall=1.2):
        for _ in range(schritte):
            q=a_(quellen(s.t) if callable(quellen) else quellen).reshape(-1,9)
            if funken and s.rg.random()<funken:
                k=q[s.rg.integers(len(q))];s.f=np.concatenate([s.f,a_([[*(k[:3]+s.rg.normal(0,k[3]*.4,3)),*(k[4:7]*s.rg.uniform(.7,1.25)+s.rg.normal(0,.7,3)),leben*s.rg.uniform(.4,1.3)]])])
            L.schritt(s.s,F_(dt),pt(q),len(q),pt(s.P),it);s.t+=dt
            if len(s.f):s.f=a_(s.f[s.f[:,6]>0]);L.funken(s.s,pt(s.f),len(s.f),F_(dt),F_(fall))
    def bild(s,kam,W,H,px,tiefe,farbe=FEUER,dichte=7,rdichte=3.2,rfarbe=(.10,.085,.08),um=.55,schein=.9):
        o=np.zeros((H,W,4),np.float32);K=a_(np.append(np.concatenate(kam[:4]),kam[4] if len(kam)>4 else 0));L.bild(s.s,pt(K),W,H,F_(px),pt(a_(tiefe)),pt(farbe),pt(a_([dichte,rdichte,*rfarbe,um,schein])),pt(o));return o
    def funkenbild(s,kam,W,H,px,tiefe,farbe=(3.2,1.3,.25),dt=.022,dick=2):# Leuchtspuren
        o=np.zeros((H,W,3),np.float32);O,R,U,D=[np.array(k,float) for k in kam[:4]];pe=len(kam)>4 and kam[4];k=W/1080
        for f in s.f:
            p=f[:3];q=p-f[3:6]*dt;z=(p-O)@D;A=[((v-O)@R/w_/px+W/2,H/2-(v-O)@U/w_/px) for v,w_ in((p,(p-O)@D if pe else 1),(q,(q-O)@D if pe else 1))];x,y=map(int,A[0])
            if not(0<=x<W and 0<=y<H) or tiefe[y,x]<z:continue
            e=np.clip(f[6]*2.2,.15,1);cv2.line(o,*[tuple(int(c*16) for c in v) for v in A],tuple(float(c*e) for c in farbe),max(1,round(dick*k)),cv2.LINE_AA,4)
        return cv2.GaussianBlur(o,(0,0),.6*k+.35)
    def __del__(s):L.weg(s.s)
def kamera(ziel,richt,abst=40):# wie szene() in bl.py
    d=np.array(richt,float);d/=np.linalg.norm(d);z=np.array(ziel,float);r=np.cross((0,0,1),d);r/=np.linalg.norm(r);u=np.cross(d,r);return z+d*abst,r,u,-d
def kamera_p(ziel,richt,linse,abst,W,H):# perspektivisch wie persp=(Linse, Abstand) in szene(); Rückgabe Kamera und px
    o,r,u,d=kamera(ziel,richt,abst);return (o,r,u,d,1.),36/linse/max(W,H)
def mischen(grund,feuer,funken=None,schein=.55):# grund: BGRA oder BGR 8 Bit, feuer: RGBA linear vormultipliziert -> BGRA
    H,W=grund.shape[:2];k=W/1080;g=grund.astype(np.float32)/255;A=g[...,3:] if g.shape[2]==4 else np.ones((H,W,1),np.float32);c=g[...,:3]
    li=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)*A;f=feuer[...,2::-1].copy();fa=feuer[...,3:]
    if funken is not None:f=f+funken[...,::-1]
    kl=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);gl=sum(cv2.GaussianBlur(kl,(0,0),r*k/4)*q for r,q in((8,.16),(26,.13),(80,.12)));gl=cv2.resize(gl,(W,H))*schein
    x=li*(1-fa)+f+gl;a=1-(1-A)*(1-fa);hell=(f+gl).max(2,keepdims=True)
    t=lambda x:1-np.exp(-x*1.25)# weiche Lichter
    fx=t(f+gl);aus=1-(1-np.clip(li*(1-fa),0,1))*(1-fx);A2=np.clip(np.maximum(a,1-(1-a)*(1-fx.max(2,keepdims=True))),0,1);aus=np.clip(aus/np.maximum(A2,1e-3),0,1);aus=np.where(aus<=.0031308,aus*12.92,1.055*aus**(1/2.4)-.055)
    return (np.dstack([aus,A2])*255+.5).astype(np.uint8)
