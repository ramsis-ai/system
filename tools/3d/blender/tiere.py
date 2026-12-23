# Reittiere in 3D: python tiere.py wolf|ross [Proben] [Breite] [t]   Blickrichtung des Tiers: -y
import sys,os;os.environ.setdefault('SCH','nacht');import schatten;from schatten import *
import kit
def fell(par,g,lo,h,laenge,m,n=2600,stop=None,seed=4,hell=.55,zug=(0,1,-.35)):# Fellbüschel: flache Keile auf der Oberfläche, Länge je nach Körperstelle
    from skimage.measure import marching_cubes
    v,f,nn,_=marching_cubes(g,0);v=v*h+np.array(lo);nn=nn/np.linalg.norm(nn,axis=1,keepdims=True);rg=np.random.default_rng(seed)
    e=np.clip(v.round(1).astype('f'),-9,9);mid=v+nn*.05;gi=np.clip(((mid-np.array(lo))/h).astype(int),0,np.array(g.shape)-1);nn=np.where((g[tuple(gi.T)]<0)[:,None],-nn,nn)
    L=np.array([laenge(*p) for p in v]);w=np.where(L>0,1/np.maximum(L,.1)**1.1,0);w=w/w.sum();idx=rg.choice(len(v),n,p=w);V_=[];F_=[];C=[];
    for q,i in enumerate(idx):
        p,nr,l=v[i],nn[i],L[i]*rg.uniform(.75,1.3);z=np.array(zug(*p) if callable(zug) else zug,float);z=z/np.linalg.norm(z);d=z-nr*(z@nr);d=d/(np.linalg.norm(d)+1e-6)+nr*rg.uniform(.25,.6)+rg.normal(0,.13,3);d/=np.linalg.norm(d);s=np.cross(d,nr);s/=np.linalg.norm(s)+1e-6;u=np.cross(s,d);b=l*.23+.02;p=p-nr*.03-d*l*.18;c=rg.uniform(.75,1.15);k=len(V_)
        V_+=[p-s*b,p+u*b*.55,p+s*b,p-u*b*.3,p+d*l*.55+u*b*.5-nr*0,p+d*l];C+=[(c*.7,)*3]*4+[(c,)*3,(c+hell,c+hell,c+hell*1.1)]
        F_+=[(k,k+1,k+4),(k+1,k+2,k+4),(k,k+4,k+5),(k+4,k+2,k+5),(k+2,k+3,k+5),(k+3,k,k+5)]
    N=Netz();N.v=[tuple(x) for x in V_];N.f=F_;N.c=C;N.n=len(V_);return N.ob(m,0,1,False,par)
def ruest(par,g,F,lo,hi,h,m,kante,d=.07,kd=.013):# Rüstung passt sich dem Körper an: Körper + d, geschnitten mit Form F; Leuchtrand
    s=F.gitter(lo,hi,h);F.netz(lo,hi,h,m,np.maximum(np.maximum(g-d,s),-(g+.06)),par=par);F.netz(lo,hi,h,kante,np.maximum(np.maximum(g-d-.015,np.abs(s)-kd),-(g+.06)),par=par)
def zahn(p,q,r,m=None,par=None):rohr([p,V(p).lerp(V(q),.55)+V((0,-.02,0)),q],lambda t:r*(1-t)**.8+.004,m or bein,8,par,None,4)
def wolf():# Riesenwolf: Nachtfell, Runenrüstung, Eiskristalle
    S(5);fe=mat('#34508c',0,.75,.3,7,.3,'#b0d0ff',.7,'#04060e',.18,sheen=.3);dunk=mat('#1c2338',0,.7,.3,7,.3,'#6a80b0',.6,'#020308',.15);st_=mat('#66729a',.75,.3,.12,6,.8,'#c8d8ff',.65,'#04050c',.08);glut=leucht('#1fb4ff',2.0,'#7adcff');eisk=leucht('#5cc8ff',1.5,'#d0f2ff');auge=leucht('#39d0ff',3.2,'#e8fbff')
    f=Feld();f.e((0,-.8,1.85),(.66,.88,.82),k=.3);f.k((0,-.4,1.75),(0,1.05,1.72),.6,.4,.3);f.e((0,1.2,1.72),(.5,.6,.56),k=.3);f.k((0,-1.1,2.2),(0,-1.85,2.72),.56,.4,.3)
    f.e((0,-2.08,2.92),(.46,.47,.41),k=.15);f.k((0,-2.35,2.8),(0,-3.0,2.64),.26,.165,.15);f.b((0,-2.62,2.88),(.22,.55,.16),(.2,0,0),.06,.1);f.k((0,-2.1,2.52),(0,-2.8,2.29),.19,.105,.08);f.k((.3,-2.0,2.7),(.52,-1.62,2.5),.22,.14,.15);f.k((.1,-2.46,3.08),(.4,-2.12,3.2),.085,.09,.07);f.e((.22,-2.43,2.94),(.11,.1,.065),(0,0,.5),.03,1);f.e((0,-3.12,2.71),(.1,.08,.075),k=.05)
    VB={1:[(.52,-1.0,1.55,.34),(.53,-1.35,1.0,.21),(.52,-1.55,.42,.15),(.52,-1.68,.2,.15)],-1:[(-.52,-.8,1.55,.34),(-.52,-.45,1.02,.21),(-.52,-.2,.5,.15),(-.52,-.32,.2,.15)]}
    HB={1:[(.42,1.15,1.55,.4),(.46,.72,1.05,.25),(.46,1.05,.62,.15),(.46,.75,.2,.14)],-1:[(-.42,1.25,1.55,.4),(-.46,1.1,1.05,.25),(-.46,1.72,.68,.15),(-.46,1.62,.2,.14)]}
    PF=[]
    for B in(VB,HB):
        for k_,P_ in B.items():f.kette(P_,.12,0);x,y,z,_=P_[-1];PF.append((x,y-.16));f.e((x,y-.16,.14),(.22,.3,.15),k=.1,mir=0);[f.e((x+dx,y-.4+abs(dx)*.4,.1),(.075,.13,.09),k=.05,mir=0) for dx in(-.13,0,.13)]
    lo,hi=(-1.15,-3.4,-.05),(1.15,2.1,3.35);h=.022;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,fe,g,par=r)
    def L(x,y,z):# Felllängen
        if y<-2.3 or z<.35:return 0
        if y<-1.95:return .17 if z>2.8 else .3
        if y<-1.6 and z>2.95:return .22
        if y<-1.35:return .42
        if y<-.6:return .4 if z>1.5 else .14
        if z<1.15:return .1+.1*(y>.6)
        return .28 if z>2.0 else .2
    fell(r,g,lo,h,L,fe,6200,zug=lambda x,y,z:(.25*np.sign(x),.35,-1) if z<1.5 else (.3*np.sign(x),1,-.5) if y<-1.2 else (0,1,-.35))
    # Schweif
    P_=[(0,1.6,1.95),(0,1.98,2.12),(.1,2.35,1.95),(.18,2.72,1.72),(.2,3.1,1.85)];rohr(P_,lambda t:.16+.2*sin(t*pi)*(1-t*.4),fe,12,r);sf=Feld();sf.kette([(*p,q) for p,q in zip(P_,(.16,.27,.31,.24,.05))],.1,0);lo2,hi2=(-.6,1.3,1.1),(.8,3.5,2.7);fell(r,sf.gitter(lo2,hi2,.05),lo2,.05,lambda x,y,z:.42,fe,650,seed=9,zug=(.05,1,-.1))
    # Gesicht
    for k_ in(-1,1):
        kugel((k_*.225,-2.475,2.95),.08,auge,r,(1.25,.7,.72),16);e=leer(T(k_*.3,-1.95,3.18,.12,k_*.3,-k_*.15),r);Netz().add([(-.27,-.12,-.12),(.27,-.12,-.12),(.23,.2,-.12),(-.23,.2,-.12),(0,.06,.86)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]).ob(fe,.04,3,True,e);Netz().add([(-.16,-.14,-.02),(.16,-.14,-.02),(0,-.01,.6)],[(0,1,2)]).ob(glut,0,1,False,e);[zahn((k_*x,y,z0),(k_*x*.98,y-.02,z1),q,None,r) for x,y,z0,z1,q in((.13,-2.97,2.52,2.22,.055),(.19,-2.62,2.56,2.4,.04),(.21,-2.46,2.57,2.43,.035),(.09,-2.82,2.33,2.54,.04))]
        rohr([(k_*.26,-2.5,2.82),(k_*.4,-2.25,2.78),(k_*.5,-1.95,2.86)],lambda t:.024*(1-t*.6),glut,6,r)
    kugel((0,-3.15,2.77),.11,schwarz,r,(1.1,.75,.75),16);Netz().box((0,-2.45,2.44),(.24,.55,.06),T()).ob(blutr,.02,2,True,r)
    for x,y in PF:[zahn((x+dx,y-.36+abs(dx)*.4,.1),(x+dx*1.15,y-.56+abs(dx)*.4,.02),.045,schwarz,r) for dx in(-.13,0,.13)]
    # Rüstung
    [(ruest(r,g,(lambda a:(a.e((.7,y,z),(.5,.56,q),(0,-.3,0),0),a)[1])(Feld()),lo,hi,h,st_,glut,d_)) for y,z,q,d_ in((-.82,1.72,.3,.13),(-.82,1.98,.3,.19),(-.82,2.26,.32,.25))]
    a=Feld();a.b((0,.42,2.35),(1.5,.95,1.25),r=.12,k=0,mir=0);ruest(r,g,a,lo,hi,h,samt,glut,.18);a=Feld();a.b((0,.4,2.6),(.7,.62,.9),r=.1,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,dgold,.28)
    for q in(VB,HB):
        for k_,P_ in q.items():p,s_=V(P_[2][:3]),V(P_[3][:3]);a=Feld();c=p.lerp(s_,.25);a.b(tuple(c),(.7,.7,.34),r=.05,k=0,mir=0);ruest(r,g,a,lo,hi,h,st_,glut,.075,.018)
    a=Feld();a.b((0,-2.4,3.22),(.26,.9,.7),(.25,0,0),.05,0,0,0);ruest(r,g,a,lo,hi,h,st_,glut,.055,.015)
    for i,(y,z,s_,w) in enumerate(((-1.72,3.1,.62,-.25),(-1.4,2.92,.85,-.1),(-1.02,2.75,1.05,.05),(-.6,2.62,.85,.15),(.98,2.2,.5,.2),(1.28,2.2,.6,.35),(1.55,2.1,.42,.5))):[kristall((q*.17,y,z-.22),.11*s_+.03,s_,glut if q==0 else eisk,r,(-w-.35,q*.35,0),6,.45) for q in((0,) if i>3 else(-1,0,1))]
    kristall((0,-2.75,2.98),.07,.3,glut,r,(.35,0,0),6,.45);return dict(ziel=(0,-.05,1.75),breite=5.9)
def flz(par,p,q,w,m,br=.3):# Flammenzunge von p nach q
    p,q=V(p),V(q);d=q-p;s=V((U(-br,br),U(-br,br)*.4,U(-br,br)))*d.length;rohr([p,p+d*.35+s*.5,p+d*.7-s*.45,q],lambda t:w*((1-t)**.85*(.65+1.5*t))+.003,m,8,par)
def ross():# Schattenross: Obsidianfell, Mähne und Schweif aus Seelenfeuer
    S(6);fe=mat('#2a2740',.12,.38,.15,6,.35,'#8f86c8',.6,'#020106',.1,coat=.35);st_=mat('#5a5288',.8,.28,.1,6,.85,'#c8b8ff',.65,'#040208',.08);glut=leucht('#8a3cff',2.2,'#c090ff');auge=leucht('#c060ff',3.4,'#ffffff');huf=mat('#0f0d18',.4,.25,.1,6,.6,'#8a80b8',.4,'#000000',.05)
    fl=[vflamm('#ffffff','#b45cff','#5a18e0',1.7),vflamm('#f0d8ff','#8a34ff','#3a0ab8',1.6),vflamm('#e8f4ff','#7a8cff','#4a1ce0',1.6)]
    f=Feld();f.k((0,-.75,2.42),(0,.95,2.42),.6,.53,.3);f.e((0,-1.05,2.42),(.52,.55,.66),k=.3);f.e((0,1.15,2.56),(.53,.66,.58),k=.3)
    f.k((0,-1.1,2.85),(0,-1.55,3.4),.46,.33,.3);f.k((0,-1.55,3.4),(0,-1.88,3.95),.33,.25,.2);f.k((0,-1.95,4.02),(0,-2.68,3.5),.26,.165,.12);f.e((0,-2.12,3.78),(.2,.32,.27),(.5,0,0),.12);f.e((0,-2.76,3.42),(.165,.2,.19),(.6,0,0),.1);f.k((.07,-2.1,4.14),(.17,-2.3,4.02),.07,.07,.06);f.e((.2,-2.27,3.98),(.05,.1,.07),(.5,0,.2),.03,1);f.e((.11,-2.92,3.44),(.045,.05,.05),k=.03,op=1);f.k((0,-2.35,3.45),(0,-2.68,3.27),.12,.09,.08)
    f.e((.36,-1.0,2.15),(.24,.36,.48),k=.2);f.e((.36,1.2,2.25),(.27,.46,.52),k=.2)
    B=[[(.35,-1.1,2.0,.27),(.36,-1.78,1.72,.17),(.36,-1.8,1.5,.13),(.36,-1.38,1.02,.095),(.36,-1.3,.86,.11)],[(-.35,-1.0,2.0,.27),(-.35,-1.02,1.35,.16),(-.35,-1.04,1.15,.14),(-.35,-1.02,.5,.095),(-.35,-1.06,.34,.12)],[(.36,1.2,2.1,.4),(.38,.95,1.6,.24),(.38,1.4,1.12,.135),(.38,1.28,.5,.1),(.38,1.2,.34,.12)],[(-.36,1.2,2.1,.4),(-.38,1.3,1.6,.24),(-.38,1.85,1.18,.135),(-.38,1.95,.5,.1),(-.38,1.88,.34,.12)]];[f.kette(b,.1,0) for b in B]
    lo,hi=(-1.0,-3.1,.15),(1.0,2.2,4.35);h=.021;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,fe,g,par=r)
    for i,b in enumerate(B):# Hufe mit Flammen
        x,y,z,_=b[-1];e=leer(T(x,y,z,-.9 if i==0 else -.1),r);drehk([(.2,-.33),(.17,-.1),(.12,.02)],huf,18,.015,e);torus(.165,.026,glut,e,T(0,0,-.09),24,6);n=9
        for j in range(n):a=j*2*pi/n;flz(r,(x+.12*cos(a),y+.12*sin(a),z+.02),(x+.26*cos(a),y+.2*sin(a)+.3+U(0,.2),z+.25+U(0,.3)),.055,fl[j%3],.15)
    for k_ in(-1,1):
        kugel((k_*.205,-2.29,3.99),.062,auge,r,(.7,1.3,.8),14);flz(r,(k_*.22,-2.24,4.0),(k_*.36,-1.75,4.2),.04,fl[0],.12);e=leer(T(k_*.13,-1.93,4.2,-.1,k_*.18,k_*.2),r);platte2d([(-.08,-.05),(-.07,.2),(0,.42),(.07,.2),(.08,-.05)],.09,fe,.02,e);platte2d([(-.04,.02),(0,.32),(.04,.02)],.105,glut,.005,e)
    # Mähne: Flammen vom Kamm nach hinten
    K=[(0,-1.98,4.25),(0,-1.72,4.18),(0,-1.45,3.85),(0,-1.2,3.5),(0,-.95,3.2),(0,-.7,3.0)]
    for i in range(62):
        t=i/61*4.999;j=int(t);p=V(K[j]).lerp(V(K[j+1]),t-j)+V((U(-.1,.1),U(-.05,.05),-.06));l=U(.75,1.45)*(1.15-.07*t);sx=U(-1,1);flz(r,p,p+V((sx*.42,.72*l,.42*l*U(.1,1.2))),U(.085,.15),fl[i%3])
    for i in range(9):flz(r,(U(-.07,.07),-2.08,4.2),(U(-.2,.2),-2.3-U(0,.2),4.4-U(.0,.5)),.05,fl[i%3],.2)
    for i in range(46):# Schweif
        a=U(0,1);p=(U(-.1,.1),1.72+.06*a,2.85+U(-.1,.08));flz(r,p,(U(-.45,.45),2.7+1.2*a+U(-.1,.2),2.5+U(-1.0,.65)*(.6+a)),U(.1,.18),fl[i%3],.22)
    # Rüstung: Stirnplatte, Halslamellen, Brust, Sattel
    a=Feld();a.b((0,-2.42,4.12),(.26,1.05,.62),(.62,0,0),.05,0,0,0);ruest(r,g,a,lo,hi,h,st_,glut,.05,.014);rohr([(0,-2.3,4.2),(0,-2.55,4.6),(0,-2.62,5.05)],lambda t:.075*(1-t)+.004,eis,8,r,None,6);torus(.085,.025,dgold,r,T(0,-2.31,4.24,.4,0,0),20,6)
    for i,(y,z) in enumerate(((-1.5,3.1),(-1.68,3.42),(-1.84,3.72))):a=Feld();a.b((0,y-.12,z),(1.2,.5,.2),(.55,0,0),.04,0,0,0);ruest(r,g,a,lo,hi,h,st_,glut,.06+.01*(2-i),.014)
    a=Feld();a.e((0,-1.5,2.5),(.62,.5,.62),k=0,mir=0);ruest(r,g,a,lo,hi,h,st_,glut,.1);kristall((0,-1.78,2.42),.12,.44,glut,r,(0,0,0),6,.45)
    a=Feld();a.b((0,.2,2.6),(1.6,1.25,1.7),r=.14,k=0,mir=0);ruest(r,g,a,lo,hi,h,samt,glut,.07);a=Feld();a.b((0,.15,3.0),(.8,.8,.8),r=.12,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,dgold,.17);a=Feld();a.e((.42,1.25,2.75),(.34,.42,.4),(0,-.2,0),0);ruest(r,g,a,lo,hi,h,st_,glut,.1)
    [horn_((k_*.45,1.2,2.95),(k_*.7,1.35,3.1),(k_*.72,1.6,3.4),.07,r) for k_ in(-1,1)];[horn_((k_*.42,-1.0,2.95),(k_*.72,-.95,3.15),(k_*.78,-.7,3.45),.075,r) for k_ in(-1,1)]
    for b in B[1:]:p,q=V(b[2][:3]),V(b[3][:3]);a=Feld();a.b(tuple(p.lerp(q,.45)),(.5,.5,.42),r=.04,k=0,mir=0);ruest(r,g,a,lo,hi,h,st_,glut,.05,.014)
    return dict(ziel=(0,.25,2.45),breite=6.6)
if __name__=='__main__':
    import time;t0=time.time();w=sys.argv[1];PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=dict(wolf=wolf,ross=ross)[w]();o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde if tr else mat('#3a4a7a',0,.8,.4,5),0);o.is_shadow_catcher=tr
    szene(W=W,H=W,proben=PR,aus=f't_{w}.png',richt=(10,-8.5,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.7,**kw);print(w,round(time.time()-t0),'s')
