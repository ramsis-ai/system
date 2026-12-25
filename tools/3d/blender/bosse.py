# Monatsbosse, je Lebensbereich einer (Entwürfe): python bosse.py koloss|schlund|stunde <Proben> <Breite> [t]   Ausgabe t_boss_<name>.png, Blickrichtung -y
import sys;from tiere4 import *
def koloss():# Körper: Eisenkoloss aus Fels, Ketten und Hantelscheiben
    S(81);fe=riss('#4a4642',1.0,.03,2.2,'#ff6a1a',ro=.75,bump=.8,bs=5,kante=.9,kc='#b8ab98',dreck=.9,dc='#0c0806',var=.2);st_=mat('#4e525e',.85,.36,.25,9,.9,'#e0e6f6',.75,'#07070b',.13);rost=mat('#6a4a34',.7,.5,.35,10,.7,'#e0b088',.7,'#120804',.2);gl=leucht('#ff7a1e',2.0,'#ffe090');au=leucht('#ffb030',2.4,'#fff0b0');r=leer()
    def fels_(c,R_,n=1,seed=0):# kantiger Felsblock
        rg=np.random.default_rng(seed);f=Feld();f.e((0,0,0),tuple(R_),k=0,mir=0);lo=tuple(-x*1.25 for x in R_);hi=tuple(x*1.25 for x in R_);h=max(R_)/22;g=f.gitter(lo,hi,h);X=np.stack(np.meshgrid(*[np.arange(g.shape[i])*h+lo[i] for i in range(3)],indexing='ij'),-1)
        for _ in range(16):d=rg.normal(0,1,3);d/=np.linalg.norm(d);o_=np.sqrt(((d*np.array(R_))**2).sum())*rg.uniform(.66,.9);g=np.maximum(g,X@d-o_)
        e=leer(T(*c),r);f.netz(lo,hi,h,fe,g,par=e);return e
    fels_((0,.0,3.0),(1.35,.95,1.05),seed=3);fels_((0,.05,1.95),(.95,.75,.6),seed=4);fels_((0,-.55,3.95),(.52,.5,.48),seed=5);fels_((0,-.72,3.68),(.42,.42,.24),seed=15)
    for k in(-1,1):
        nur(kugel((k*.19,-1.02,4.0),.085,au,r,(1.3,.6,.7),14));rohr([(k*.05,-1.02,4.08),(k*.2,-1.08,4.16),(k*.38,-.95,4.24)],lambda t:.08,fe,7,r)
        fels_((k*1.55,-.05,3.45),(.72,.68,.62),seed=6+k);fels_((k*1.95,-.35,2.45),(.42,.42,.62),seed=9+k);fels_((k*1.95,-.75,1.45),(.58,.6,.62),seed=12+k);fels_((k*.68,.0,1.25),(.5,.52,.55),seed=20+k);fels_((k*.78,-.2,.45),(.55,.72,.45),seed=23+k)
        # Hantelscheiben als Schulterschild und Fäuste
        M=T(k*1.75,-.05,3.85,.1,k*.75,0);drehk([(.16,-.09),(.62,-.1),(.72,-.06),(.72,.06),(.62,.1),(.5,.05),(.26,.05),(.16,.09)],st_,44,.012,r,M);torus(.72,.035,rost,r,M,44,7);kugeln([tuple(M@V((.61*cos(a),.61*sin(a),.11))) for a in ()] and [],.03,rost,r) if 0 else [kugel(tuple(M@V((.4*cos(a),.4*sin(a),.06))),.04,rost,r,n=9) for a in np.arange(8)*pi/4]
        for i in range(2):M=T(k*(1.55+.0*i),-.78,1.42,0,pi/2,0)@T(0,0,k*(.72+.17*i));drehk([(.1,-.07),(.55-.1*i,-.075),(.62-.1*i,-.04),(.62-.1*i,.04),(.55-.1*i,.075),(.1,.07)],st_,40,.012,r,M);torus(.62-.1*i,.03,rost if i else gl,r,M,40,6)
        for i in range(4):horn_((k*(1.75+.16*i),-1.28,1.6-.0*i),(k*(1.75+.17*i),-1.5,1.55),(k*(1.75+.18*i),-1.68,1.4),.09,r,st_)
        kette_(r,[(k*1.5,-.55,3.2),(k*1.9,-.95,2.7),(k*2.25,-.7,2.1),(k*2.3,-.6,1.4)],st_,.1,.028)
        [kristall((k*(.6+.4*i),.45,3.75-.12*i),.16-.02*i,.75-.12*i,gl if i==1 else fe,r,(-.5,k*(.2+.25*i),0),6,.5) for i in range(3)]
    kette_(r,[(-1.2,-.6,3.55),(-.5,-1.05,2.95),(.3,-1.0,2.6),(.95,-.7,2.15)],st_,.12,.034);M=T(-.05,-1.1,2.75,pi/2-.1,0,0);drehk([(.12,-.07),(.42,-.08),(.48,-.04),(.48,.04),(.42,.08),(.12,.07)],rost,40,.012,r,M);nur(kugel((-.05,-1.16,2.75),.13,gl,r,(1,.5,1),16))
    [nur(kugel((U(-2.4,2.4),U(-1.6,1.2),U(.2,5)),U(.014,.034),gl,r,n=7)) for _ in range(46)];S(9);[fels_((U(-2.6,2.6),U(-2.1,-1.2) if i%2 else U(.6,1.6),.1),(U(.12,.28),)*3,seed=40+i) for i in range(12)]
    return dict(ziel=(0,-.1,2.35),breite=6.6)
def schlund():# Finanzen: Goldschlund, eine Truhe, die frisst
    S(82);ho=mat('#3a2216',0,.62,.5,8,.7,'#b08058',.8,'#080302',.2);ei=mat('#4e525e',.85,.36,.25,9,.9,'#e0e6f6',.75,'#07070b',.13);gd=mat('#d89a24',.95,.24,.15,9,.7,'#fff0b0',.6,'#3a1c02',.1);fl_=mat('#7a1a24',0,.35,.4,7,.4,'#e06a60',.7,'#1a0206',.15,coat=.6,sub=.05);za=mat('#d8ccaa',0,.4,.3,8,.5,'#fffbe8',.7,'#4a3010',.14);au=leucht('#a0ff3a',2.4,'#f0ffc0');gl=leucht('#ffb020',1.9,'#fff0a0');r=leer()
    B,Tf,H_=1.5,1.05,1.15
    def bretter(n,w,h,d,M):[Netz().box((-w/2+w*(i+.5)/n,0,0),(w/n-.02,d,h),M@T(0,U(-.012,.012),U(-.02,.02))).ob(ho,.018,2,True,r) for i in range(n)]
    for y,rz in((-Tf,0),(Tf,0)):bretter(7,2*B,H_,.16,T(0,y,H_/2+.18))
    for x in(-B,B):bretter(5,2*Tf,H_,.16,T(x,0,H_/2+.18,0,0,pi/2))
    Netz().box((0,0,.2),(2*B,2*Tf,.14)).ob(ho,.02,2,True,r)
    K_=T(0,Tf,H_+.18,-.95,0,0)# Deckel klappt nach hinten
    n=9
    for i in range(n):a=pi*(i+.5)/n;Netz().box((0,-Tf-Tf*cos(a),.62*sin(a)+.05),(2*B-.04,.42,.13),K_@T()@Matrix.Translation(V((0,0,0)))@Matrix.Identity(4)).ob(ho,.02,2,True,r) if 0 else Netz().box((0,0,0),(2*B-.04,.47,.13),K_@T(0,-Tf-Tf*cos(a),.62*sin(a)+.06,(pi/2-a)*-1*.62,0,0)).ob(ho,.02,2,True,r)
    Netz().add([tuple(K_@V((x,-Tf-.98*Tf*cos(a),.6*sin(a)+.04))) for a in np.linspace(0,pi,17) for x in(-B+.05,B-.05)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(16)]).ob(fl_,0,1,True,r)
    for x in(-B+.02,-.55,.55,B-.02):rohr([tuple(K_@V((x,-Tf-1.07*Tf*cos(a),.7*sin(a)+.08))) for a in np.linspace(0,pi,15)],.085,ei,7,r,None,2,.5);[kugel(tuple(K_@V((x,-Tf-1.07*Tf*cos(a),.79*sin(a)+.1))),.045,gd,r,n=9) for a in np.linspace(.3,pi-.3,6)]
    for x in(-B,-.55,.55,B):Netz().box((x,-Tf-.09,H_/2+.18),(.17,.07,H_+.06)).ob(ei,.015,2,True,r);[kugel((x,-Tf-.14,z),.045,gd,r,n=9) for z in(.4,.75,1.1)]
    for x in(-B,B):Netz().box((x,-Tf,H_/2+.18),(.24,.24,H_+.1)).ob(ei,.03,2,True,r)
    # Zähne unten und oben
    for i in range(11):x=-B+.18+(2*B-.36)*i/10;l=U(.32,.6)*(1.25 if i in(1,9) else 1);horn_((x,-Tf+.02,H_+.12),(x+U(-.04,.04),-Tf-.12,H_+.12+l*.55),(x+U(-.05,.05),-Tf+.02,H_+.12+l),.12,r,za)
    for i in range(10):x=-B+.25+(2*B-.5)*i/9;l=U(.35,.7)*(1.3 if i in(1,8) else 1);p=K_@V((x,-2*Tf-.02,.06));q=K_@V((x,-2*Tf-.1,-l*.55+.05));s=K_@V((x,-2*Tf+.12,-l));horn_(tuple(p),tuple(q),tuple(s),.115,r,za)
    for s_ in(-1,1):
        for i in range(4):y=-Tf+.35+.42*i;l=U(.25,.42);horn_((s_*(B-.02),y,H_+.12),(s_*B,y-.05,H_+.12+l*.5),(s_*(B-.05),y-.02,H_+.12+l),.1,r,za)
    # Rachen, Zunge, Augen im Dunkeln
    f=Feld();f.e((0,.1,H_-.05),(B-.12,Tf-.1,.32),k=.1,mir=0);f.netz((-1.7,-1.3,.5),(1.7,1.4,1.7),.03,fl_,par=r)
    Z=[(0,.3,H_+.25),(.1,-.6,H_+.5),(.25,-1.35,H_+.28),(.5,-1.9,.75),(.95,-2.35,.32),(1.55,-2.5,.2)];rohr(Z,lambda t:.3*(1-t)**.55+.06,fl_,16,r,None,8,.5);[kugel(tuple(V(Z[i]).lerp(V(Z[i+1]),u)+V((U(-.12,.12),0,.13-.02*i))),.035,fl_,r,n=8) for i in range(4) for u in(.1,.3,.5,.7,.9)]
    for x,y,z,q in((-.55,.55,H_+.75,.2),(.45,.6,H_+.85,.24),(-.05,.75,H_+1.2,.13),(.95,.65,H_+.6,.11),(-1.0,.7,H_+.95,.12)):kugel((x,y,z),q*1.25,fl_,r,(1,.9,1),18);kugel((x,y-q*.35,z),q,au,r,n=18);kugel((x,y-q*1.15,z),q*.5,schwarz,r,(.35,.6,1.4),12)
    # Greifarme aus Ketten, Münzflut
    for s_ in(-1,1):P_=[(s_*B,.2,.9),(s_*2.2,-.1,1.55),(s_*2.5,-.75,1.2),(s_*2.3,-1.35,.75)];kette_(r,P_,ei,.1,.03);e=V(P_[-1]);[horn_(tuple(e),tuple(e+V((cos(a)*.22,-.18,sin(a)*.22))),tuple(e+V((cos(a)*.1,-.42,sin(a)*.1-.05))),.07,r,ei) for a in(.5,2.6,4.7)];kugel(tuple(e),.12,ei,r,n=14)
    for i in range(190):
        a=U(0,2*pi);R_=U(0,1)**.6;u=i<110;x,y,z=(R_*(B-.2)*cos(a),R_*(Tf-.2)*sin(a)-.1,H_+.18+.3*(1-R_)+U(0,.1)) if u else (1.9*R_*cos(a)*1.3,-1.35-.95*abs(sin(a))*R_,.05+.16*(1-R_)*U(0,1));drehk([(1e-4,-.018),(.105,-.018),(.105,.018),(.085,.018),(.08,.01),(1e-4,.01)],gd,16,.0,r,T(x,y,z,U(-.7,.7),U(-.7,.7),0))
    [kristall((U(-1,1),U(-.6,.4),H_+.4),.09,.2,m_,r,(U(-.5,.5),U(-.5,.5),0),6,.5) for m_ in(leucht('#ff3a5a',1.3,'#ffb0c0'),leucht('#3a9aff',1.3,'#c0e8ff'),leucht('#3aff9a',1.3,'#d0ffe8')) for _ in range(2)]
    torus(.2,.045,gd,r,T(0,-Tf-.2,.95,pi/2,0,0),22,8);platte2d([(-.2,-.24),(-.24,.18),(0,.27),(.24,.18),(.2,-.24)],.07,gd,.015,r,T(0,-Tf-.13,.95));[nur(kugel((U(-2.3,2.3),U(-2,1),U(.3,4)),U(.012,.026),gl,r,n=7)) for _ in range(40)]
    return dict(ziel=(.1,-.25,1.5),breite=6.3)
def stunde():# Disziplin: Der Aufschieber, ein Schemen mit Stundenglas im Leib
    S(83);tu=mat('#1c1a26',0,.9,.5,7,.3,'#5a5478',.7,'#020204',.18);tu2=mat('#3a2440',0,.88,.5,7,.35,'#8a6a9a',.7,'#060208',.16);bn=mat('#968a72',0,.62,.5,8,.6,'#e4dac0',.9,'#1a1008',.22);me_=mat('#a8742a',.85,.34,.25,9,.7,'#ffe0a0',.7,'#241002',.14);gl=leucht('#40c8ff',1.9,'#e0f8ff');sa=mat('#e8b850',0,.5,.2,8,.3,'#fff4c0',.4,'#6a3a08',.1,emi='#ffb030',es=.6);gs=mat('#e8f8ff',0,.03,trans=.97,ior=1.08,var=0);fl=[vflamm('#f0fbff','#4ac8ff','#1a50c0',1.6),vflamm('#c8f0ff','#2a90f0','#1a2a90',1.4)];r=leer()
    # Gewand: zerfetzte Bahnen
    def bahn(R0,R1,z0,z1,m,n=120,m_=26,off=0,amp=.1,zf=.5):
        v=[]
        for i in range(m_+1):
            t=i/m_
            for j in range(n):
                a=2*pi*j/n;w=1+amp*t*(sin(a*9+off)+.6*sin(a*17+off*2));R_=(R0+(R1-R0)*t**1.4)*w;z=z0+(z1-z0)*t+(zf*max(0,t-.7)/.3*abs(sin(a*7.5+off))**1.3);v.append((R_*cos(a)*1.05,R_*sin(a)*.9+.35*t*t,z))
        N=Netz().add(v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m_) for j in range(n) if not(z1<3 and (.05 if z1<1 else .2)*m_<i<m_*(.72 if z1<1 else 1.1) and 1.5*pi-(.95 if z1<1 else 1.05)<2*pi*(j+.5)/n<1.5*pi+(.95 if z1<1 else 1.05))]);return N.ob(m,0,1,True,r)
    bahn(.62,1.75,3.6,.35,tu,off=.5);bahn(.7,1.45,3.7,1.2,tu2,off=2.1,zf=.9,amp=.14);bahn(.55,1.15,4.35,3.25,tu,off=4.0,zf=.35,amp=.07)
    # Stundenglas im offenen Leib
    e=leer(T(0,-.5,2.05,s=1.12),r);nur(kugel((0,.15,1.95),.3,leucht('#1a4a80',.8),r,(1.6,.3,2.4),16));drehk([(.42,-.72),(.45,-.5),(.34,-.22),(.07,0),(.34,.22),(.45,.5),(.42,.72)],gs,40,0,e,None,True,False,False);drehk([(1e-4,-.68),(.4,-.68),(.4,-.5),(.2,-.28),(1e-4,-.2)],sa,30,0,e);drehk([(1e-4,.06),(.07,.05),(.26,.2),(.24,.27),(1e-4,.18)],sa,30,0,e);rohr([(0,0,.05),(0,0,-.25)],.016,sa,6,e)
    for z in(-.78,.78):drehk([(1e-4,-.06),(.55,-.06),(.58,0),(.55,.06),(1e-4,.06)],me_,36,.01,e,T(0,0,z));torus(.5,.03,gl,e,T(0,0,z*.92),36,6)
    [rohr([(.5*cos(a),.5*sin(a),-.75),(.56*cos(a),.56*sin(a),0),(.5*cos(a),.5*sin(a),.75)],lambda t:.04+.015*sin(pi*t),me_,8,e) for a in np.arange(5)*2*pi/5+.3]
    # Kapuze und Zifferblatt-Gesicht
    f=Feld();f.e((0,-.05,4.75),(.62,.66,.72),k=.1,mir=0);f.k((0,.2,5.1),(0,.75,5.45),.3,.06,.25,0,0);f.e((0,-.5,4.7),(.46,.55,.55),k=.08,op=1,mir=0);f.netz((-.9,-.9,3.8),(.9,1.1,5.8),.022,tu,par=r);M=T(0,-.22,4.7,pi/2-.08,0,0);drehk([(1e-4,-.05),(.44,-.05),(.44,.03),(1e-4,.03)],bn,40,.01,r,M);torus(.44,.05,me_,r,M@T(0,0,.03),44,8)
    for i in range(12):a=i*pi/6;platte2d([(-.012 if i%3 else -.022,.3),(-.012 if i%3 else -.022,.39),(.012 if i%3 else .022,.39),(.012 if i%3 else .022,.3)],.03,schwarz,0,r,T(0,-.28,4.7,-.08)@T(0,0,0,0,a,0))
    for k in(-1,1):kugel((k*.15,-.27,4.78),.075,schwarz,r,(1.15,.5,.9),14);nur(kugel((k*.15,-.32,4.78),.042,gl,r,n=12))
    rohr([(0,-.32,4.7),(.03,-.33,4.42)],.014,me_,6,r);rohr([(0,-.33,4.7),(-.26,-.34,4.6)],.012,me_,6,r);[zahn((x,-.29,4.52),(x*1.02,-.3,4.42),.02,schwarz,r) for x in(-.12,-.06,.06,.12)]
    # Arme: lange Knochenhände, Uhrzeiger-Sense, Pendel
    for k,P_ in((1,[(.5,-.05,3.95),(1.15,-.2,3.55),(1.55,-.85,3.35),(1.75,-1.25,3.45)]),(-1,[(-.5,-.05,3.95),(-1.2,.0,3.45),(-1.5,-.6,2.95),(-1.6,-1.1,2.85)])):
        f=Feld();f.kette([(*P_[0],.3),(*P_[1],.26),(*P_[2],.36)],.12,0);lo=tuple(min(p[i] for p in P_)-.5 for i in range(3));hi=tuple(max(p[i] for p in P_)+.5 for i in range(3));g=f.gitter(lo,hi,.024);d=(V(P_[3])-V(P_[2])).normalized();X=np.stack(np.meshgrid(*[np.arange(g.shape[i])*.024+lo[i] for i in range(3)],indexing='ij'),-1);g=np.maximum(g,(X-np.array(P_[2]))@np.array(d)-.05);f.netz(lo,hi,.024,tu,g,par=r);[horn_(tuple(V(P_[2])+V((cos(a)*.3,.05,sin(a)*.3-.05))),tuple(V(P_[2])+V((cos(a)*.34,.1,sin(a)*.32-.35))),tuple(V(P_[2])+V((cos(a)*.3,.2,sin(a)*.3-.75-U(0,.3)))),.1,r,tu) for a in np.arange(7)*.9]
        rohr(P_[2:],.07,bn,9,r);h_=V(P_[3]);[rohr([tuple(h_),tuple(h_+V((k*.02+(i-1.5)*.05,-.2,.06 if k<0 else .1))),tuple(h_+V(((i-1.5)*.08,-.34,-.08 if k<0 else -.05)))],lambda t:.032*(1-t*.6),bn,7,r) for i in range(4)]
    h_=V((1.75,-1.4,3.45));rohr([tuple(h_+V((.25,.1,-3.1))),tuple(h_),tuple(h_+V((-.12,-.05,2.55)))],.05,me_,10,r);platte2d([(0,0),(.35,.3),(.95,.36),(1.7,-.05),(2.05,-.6),(1.45,-.1),(.9,.08),(.4,.02),(.05,-.2)],.05,mat('#8a94a8',.9,.24,.15,9,.85,'#ffffff',.6,'#10141e',.1),.018,r,T(h_.x-.12,h_.y-.05,h_.z+2.42,0,.05,.25)@T(s=(-1,1,1)));kugel(tuple(h_+V((-.12,-.05,2.5))),.13,gl,r,n=14)
    kette_(r,[(-1.6,-1.3,2.75),(-1.6,-1.35,2.1),(-1.5,-1.35,1.5)],me_,.07,.02);M=T(-1.5,-1.35,1.18,pi/2,0,0);drehk([(1e-4,-.07),(.26,-.06),(.3,0),(.26,.06),(1e-4,.07)],me_,34,.01,r,M);torus(.2,.02,gl,r,M@T(0,0,.06),28,6)
    # schwebende Uhren, Nebel, Sand
    for x,y,z,s_ in((-1.9,.4,4.6,.32),(1.9,.6,1.9,.26),(-2.0,.3,1.3,.22),(1.3,.7,5.3,.2)):M=T(x,y,z,pi/2+U(-.3,.3),U(-.4,.4),0);drehk([(1e-4,-.05),(s_,-.05),(s_,.03),(1e-4,.03)],bn,30,.008,r,M);torus(s_,s_*.12,me_,r,M,34,7);[rohr([(0,0,.05),(s_*.6*cos(a),s_*.6*sin(a),.05)],.012,schwarz,5,r,M,1) for a in(U(0,6),U(0,6))]
    [flz(r,(U(-1.4,1.4),U(-.8,1.1),.05),(U(-1.6,1.6),U(-.8,1.3),.9+U(0,.8)),U(.07,.12),fl[i%2],.2) for i in range(34)];[nur(kugel((U(-2.2,2.2),U(-1.6,1.2),U(.2,5.6)),U(.012,.03),gl if i%3 else sa,r,n=7)) for i in range(60)]
    return dict(ziel=(0,-.1,3.1),breite=7.2)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=globals()[w]();print('Modell',round(time.time()-t0),flush=True);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3350',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_boss_{w}.png',richt=(4.5,-10,2.6),trans=tr,sonne=3.4,himmel=.5,hc=('#8fa8e8','#ffe8d0'),rand=3.6,sr=(-.5,-1,1.1),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
