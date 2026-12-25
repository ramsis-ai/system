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
def wyrm():# Studium: Tintenwyrm, steigt aus einem verfluchten Buch
    S(84);ti=mat('#10162e',.1,.14,.3,6,.75,'#7aa0ff',.4,'#000004',.12,coat=.9);sc=mat('#141c40',.15,.25,.3,8,.7,'#7a98f0',.5,'#02030a',.16,coat=.6);ba=mat('#2a3a7a',.1,.3,.25,8,.5,'#a8c0ff',.5,'#04081c',.12,coat=.4);pa=mat('#d8c8a0',0,.8,.35,9,.4,'#fff6da',.6,'#5a4020',.12);le_=mat('#4a1c1a',0,.55,.4,8,.6,'#c07a5a',.7,'#0a0202',.16);gd=mat('#a8742a',.85,.34,.2,9,.7,'#ffe0a0',.7,'#241002',.12);gl=leucht('#3a8cff',2.0,'#c8e4ff');au=leucht('#5ab4ff',2.6,'#f0faff');za=mat('#d8ccb0',0,.4,.3,8,.4,'#ffffff',.7,'#4a3418',.12);r=leer()
    # Buch: Deckel, gewölbte Seitenblöcke, Schrift, Schließen
    B=leer(T(0,-.1,.0,0,0,.12),r)
    for k in(-1,1):
        Netz().box((k*1.28,0,.14),(2.4,2.9,.14),T(0,0,0,0,-k*.05,0)).ob(le_,.04,3,True,B);n=18;v=[];
        for i in range(n+1):
            x=.04+2.22*i/n;z=.26+.42*sin(min(1,i/n*1.25)*pi*.5)*(1-.62*(i/n)**2.2);v+=[(k*x,-1.33,z),(k*x,1.33,z)]
        Netz().add(v+[(k*x_,y,.2) for x_ in(.04,2.26) for y in(-1.33,1.33)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]).ob(pa,0,1,True,B);Netz().add([(k*x_,-1.33,z_) for x_,z_ in[(.04,.2)]+[(.04+2.22*i/n,v[2*i][2]) for i in range(n+1)]+[(2.26,.2)]],[tuple(range(n+3))]).ob(pa,0,0,False,B)
        for j in range(9):y=-1.1+.27*j;[rohr([(k*(.35+.0*i+u),y,.27+.42*sin(min(1,(.35+u-.04)/2.22*1.25)*pi*.5)*(1-.62*((.35+u-.04)/2.22)**2.2)) for u in np.linspace(0,U(1.0,1.6),6)],.012,gl if (j*3+k)%7==0 else ti,4,B,None,1,.5) for i in(0,)]
        for y in(-1.45,1.45):Netz().box((k*2.38,y*.93,.16),(.34,.34,.24),T(0,0,0,0,-k*.05,0)).ob(gd,.03,2,True,B)
    # Tintenlache und Tentakel
    drehk([(1e-4,.72),(.55,.72),(.9,.66),(1.05,.5)],ti,40,.02,r,T(0,-.05,0,0,0,0,(1,.95,1)));[kugel((1.0*cos(a)*U(.8,1.2),.95*sin(a)*U(.8,1.15),.62),U(.1,.24),ti,r,(1.3,1.2,.45),14) for a in np.arange(14)*.45]
    for a,l,h_ in((.5,1.5,1.5),(2.5,1.6,1.2),(3.7,1.7,.9),(5.6,1.9,1.1),(4.6,1.3,.7)):c,s_=cos(a),sin(a);P_=[(c*.6,s_*.55,.5),(c*l*.75,s_*l*.7,.7+h_*.6),(c*l*1.1,s_*l,.6+h_),(c*l*1.35,s_*l*1.2,.4+h_*.75),(c*l*1.32,s_*l*1.3,.35+h_*1.05)];rohr(P_,lambda t:.2*(1-t)**.75+.012,ti,14,r,None,8);[kugel(tuple(V(P_[i]).lerp(V(P_[i+1]),u)+V((0,-.08,-.12*(1-(i+u)/4)))),.055*(1-(i+u)/4.6),ba,r,(1,.6,1),9) for i in range(4) for u in(.15,.5,.85)]
    # Wyrm: S-förmiger Leib mit Schuppen, Bauchringen, Rückensegeln
    HA=[(0,.15,.4,.62),(.55,.45,1.5,.6),(.35,.55,2.5,.54),(-.4,.35,3.15,.48),(-.55,-.15,3.85,.42),(-.15,-.65,4.45,.38)];f=Feld();f.kette(HA,.2,0);K=V((-.02,-1.0,4.62));f.e(tuple(K),(.5,.56,.42),k=.18,mir=0);f.k(tuple(K+V((0,-.35,-.02))),tuple(K+V((.08,-1.05,-.2))),.33,.2,.14,0,0);f.k(tuple(K+V((0,-.15,-.3))),tuple(K+V((.06,-.85,-.68))),.24,.12,.1,0,0)
    for k in(-1,1):f.b(tuple(K+V((k*.24,-.4,.26))),(.26,.55,.12),(.25,0,-k*.3),.03,.07,0,0);f.e(tuple(K+V((k*.33,-.5,.08))),(.13,.14,.09),(0,0,k*.4),.03,1,0)
    lo,hi=(-1.5,-2.5,.3),(1.6,1.5,5.4);h=.027;g=f.gitter(lo,hi,h);f.netz(lo,hi,h,ti,g,par=r);schuppen(r,g,lo,h,lambda x,y,z:0 if z<.9 or(y<-.75 and z<4.55) or y<-1.35 else .2 if z<3.2 else .15,sc,seed=5,hell=.4,zug=lambda x,y,z:(0,.35,-1))
    C=[];P6=[V(p[:3]) for p in HA]
    for i in range(5):
        a,b,c,e=P6[max(0,i-1)],P6[i],P6[i+1],P6[min(5,i+2)]
        for u in np.linspace(0,1,7)[:-1]:C.append((.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-e)*u*u+(3*b-a-3*c+e)*u**3),HA[i][3]+(HA[i+1][3]-HA[i][3])*u))
    for i in range(3,len(C)-1):
        p,R_=C[i];d=(C[i+1][0]-C[i-1][0]).normalized();vn=V((-.15,-1,.1));vn=(vn-d*vn.dot(d)).normalized();s_=d.cross(vn);rohr([tuple(p+(vn*cos(a)+s_*sin(a))*(R_*1.0)) for a in np.linspace(-.85,.85,9)],lambda t:.085*sin(pi*(t*.9+.05))**.5,ba,8,r,None,2)
        if i%2:q=p-vn*R_*.85;horn_(tuple(q),tuple(q-vn*.35+d*.12),tuple(q-vn*(.75-.012*i)-d*.1),.11,r,sc if i%4==1 else gl)
    for k in(-1,1):
        nur(kugel(tuple(K+V((k*.355,-.53,.09))),.085,au,r,(1,1.2,.8),16));kugel(tuple(K+V((k*.4,-.58,.09))),.045,schwarz,r,(.6,.5,1.5),10);horn_(tuple(K+V((k*.28,.1,.3))),tuple(K+V((k*.6,.5,.7))),tuple(K+V((k*.55,1.05,.95))),.13,r,za);horn_(tuple(K+V((k*.42,.1,.05))),tuple(K+V((k*.85,.35,.15))),tuple(K+V((k*1.0,.8,.45))),.09,r,za)
        for i in range(3):e_=K+V((k*.42,-.02+.05*i,-.1-.1*i));horn_(tuple(e_),tuple(e_+V((k*.35,.25,.05-.1*i))),tuple(e_+V((k*.6,.6,.1-.18*i))),.07,r,ba)
        [zahn(tuple(K+V((k*x+.05*(-y-.5),y,z))),tuple(K+V((k*x+.05*(-y-.5),y-.03,z-l))),q,za,r) for x,y,z,l,q in((.1,-1.08,-.3,.3,.05),(.17,-.9,-.26,.18,.04),(.21,-.7,-.22,.15,.035),(.24,-.52,-.2,.12,.03))];[zahn(tuple(K+V((k*x+.04,y,z))),tuple(K+V((k*x+.04,y-.02,z+l))),q,za,r) for x,y,z,l,q in((.07,-.86,-.62,.2,.035),(.12,-.68,-.55,.14,.03))]
    rohr([tuple(K+V((.03,-.5,-.38))),tuple(K+V((.06,-1.0,-.45))),tuple(K+V((.15,-1.35,-.3)))],lambda t:.09*(1-t)+.01,gl,9,r)
    # fliegende Seiten, Tintentropfen
    for i in range(16):
        a=U(0,2*pi);R_=U(1.5,2.6);z=U(1.2,5.0);e=leer(T(R_*cos(a),R_*sin(a)*.8,z,U(-.8,.8),U(-.8,.8),U(0,6)),r);w,l=.32,.42;v=[(x*w,y*l,.1*sin(x*2.5+y*2)) for x in np.linspace(-1,1,7) for y in np.linspace(-1,1,5)];Netz().add(v,[(q*5+p,q*5+p+1,q*5+p+6,q*5+p+5) for q in range(6) for p in range(4)]).ob(pa,0,1,True,e);[rohr([(x*w,y*l,.1*sin(x*2.5+y*2)+.012) for x in np.linspace(-.75,.75-.4*(j%3==0),6)],.01,ti,4,e,None,1) for j,y in enumerate(np.linspace(-.7,.7,5))]
    [kugel((U(-1.9,1.9),U(-1.6,1.2),U(.6,4.8)),U(.02,.07),ti,r,(1,1,1.3),10) for _ in range(34)];[nur(kugel((U(-2.4,2.4),U(-1.8,1.2),U(.3,5.4)),U(.012,.026),gl,r,n=7)) for _ in range(44)]
    return dict(ziel=(0,-.1,2.55),breite=6.6)
def maske():# Auftreten: Lampenfieber, ein Maskenfürst aus Theatervorhang und Scheinwerfern
    S(85);sa=mat('#6a0c1a',0,.75,.35,5,.4,'#ff6a6a',.75,'#0c0004',.14,sheen=.8);sd=mat('#2a0610',0,.85,.3,5,.3,'#8a3040',.7,'#040002',.14,sheen=.4);po=mat('#d8d0c4',0,.28,.3,6,.5,'#ffffff',.85,'#3a2a24',.1,coat=.6);pd=mat('#7a7068',0,.35,.35,6,.6,'#d8d0c4',.85,'#1a120e',.14,coat=.4);gd=mat('#b8802a',.9,.28,.2,8,.7,'#ffe8a0',.65,'#2a1202',.1);ei=mat('#22222a',.7,.35,.2,9,.7,'#9098b0',.6,'#040406',.12);li=leucht('#ffd070',2.4,'#fff6d8');ro=leucht('#ff2a3a',2.2,'#ffb0a8');r=leer()
    def maske_(M,s,m,art,au=ro):# Theatermaske: Schale mit Augen- und Mundöffnung
        e=leer(M@T(s=s),r);f=Feld();f.e((0,0,0),(.62,.34,.8),k=.02,mir=0);f.e((0,.16,-.02),(.6,.36,.76),k=.03,op=1,mir=0);f.b((0,.6,0),(3,.9,3),(0,0,0),.02,.02,1,0);f.k((0,-.28,.2),(0,-.44,-.1),.05,.09,.08,0,0);f.k((.12,-.3,.36),(.42,-.22,.42 if art=='wut' else .5),.05,.03,.06)
        f.e((.25,-.25,.17),(.16,.3,.085),(0,.35 if art=='wut' else -.25,0),k=.02,op=1)
        if art=='wut':f.kette([(-.3,-.28,-.44,.05),(-.15,-.3,-.36,.085),(0,-.32,-.33,.09),(.15,-.3,-.36,.085),(.3,-.28,-.44,.05)],.03,1)
        elif art=='froh':f.kette([(-.34,-.24,-.24,.045),(-.18,-.3,-.4,.085),(0,-.3,-.46,.1),(.18,-.3,-.4,.085),(.34,-.24,-.24,.045)],.03,1)
        else:f.kette([(-.26,-.26,-.5,.045),(-.12,-.3,-.4,.07),(0,-.3,-.37,.075),(.12,-.3,-.4,.07),(.26,-.26,-.5,.045)],.03,1)
        f.netz((-.8,-.6,-.95),(.8,.5,.95),.014,m,par=e);[nur(kugel((k*.25,-.13,.17),.075,au,e,(1.2,.7,.8),14)) for k in(-1,1)];kugel((0,.1,-.05),.5,schwarz,e,(1.05,.35,1.35),20);return e
    # Vorhangleib in schweren Falten
    n,m_=420,64
    for R0,R1,z0,z1,m,off,am,luecke in((.42,1.9,4.1,.04,sa,0,.13,.62),(.36,1.5,4.0,.02,sd,1.3,.12,0)):
        v=[];
        for i in range(m_+1):
            t=i/m_
            for j in range(n):a=2*pi*j/n;w=1+am*(.35+.65*t)*sin(a*17+off+.6*sin(t*5+a*2));R_=(R0+(R1-R0)*t**1.25)*w;v.append((R_*cos(a),R_*sin(a)*.8+.2*t*t,z0+(z1-z0)*t))
        Netz().add(v,[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m_) for j in range(n) if not(luecke and i/m_>.3 and abs(2*pi*(j+.5)/n-1.5*pi)<luecke*(i/m_-.3)**.8)]).ob(m,0,1,True,r)
        if luecke:rohr([v[m_*n+j] for j in range(n) if abs(2*pi*j/n-1.5*pi)>luecke*.75] ,.045,gd,6,r,None,1) if 0 else [kugel(v[m_*n+j],.05,gd,r,n=8) for j in range(0,n,8) if abs(2*pi*j/n-1.5*pi)>luecke*.72]
    # Bühnenrahmen als Schultern, Seile, Quasten
    for k in(-1,1):
        P_=[(k*.3,.0,3.95),(k*1.0,.05,4.15),(k*1.65,-.1,3.75),(k*1.95,-.3,3.1)];rohr(P_,lambda t:.42-.22*t,sa,18,r,None,8,.8);[rohr([tuple(V(P_[i]).lerp(V(P_[i+1]),u)+V((0,-.3+.05*i,.12))),tuple(V(P_[i]).lerp(V(P_[i+1]),u)+V((0,-.42,-.35))),tuple(V(P_[i]).lerp(V(P_[i+1]),u)+V((0,-.3,-.75)))],lambda t:.07*(1-t*.5),sa if i%2 else sd,8,r) for i in range(3) for u in(.1,.4,.7)]
        M=T(k*1.0,-.1,4.32,0,k*.25,0);drehk([(.1,-.12),(.42,-.1),(.5,0),(.4,.12),(.2,.2),(1e-4,.24)],gd,30,.012,r,M);[horn_(tuple(M@V((.42*cos(a),.42*sin(a),.03))),tuple(M@V((.62*cos(a),.62*sin(a),.12))),tuple(M@V((.74*cos(a),.74*sin(a),.36))),.07,r,gd) for a in np.arange(7)*2*pi/7]
        # Hände aus Handschuh und Fäden mit kleinen Masken
        H_=V((k*2.0,-.55,2.85));kugel(tuple(H_),.19,po,r,(1,.8,1.1),16);[rohr([tuple(H_+V(((i-1.5)*.08,-.05,-.08))),tuple(H_+V(((i-1.5)*.15,-.25,-.12-.0*i))),tuple(H_+V(((i-1.5)*.19,-.36,-.38)))],lambda t:.05*(1-t*.55),po,8,r) for i in range(4)];rohr([tuple(H_+V((-k*.12,-.05,0))),tuple(H_+V((-k*.28,-.2,.02))),tuple(H_+V((-k*.32,-.3,-.12)))],lambda t:.055*(1-t*.5),po,8,r)
        for i,(dx,z,ar) in enumerate(((-.3,1.75,'froh'),(.12,1.15,'trau'),(.42,1.85,'wut'))):p=V((H_.x+k*dx,-.95-.08*i,z));rohr([tuple(H_+V(((i-1)*.17*k,-.36,-.36))),tuple(p+V((0,.03,.32)))],.009,li,5,r,None,1);maske_(T(*p,0,k*.12*(i-1),k*.2),.36,(po,pd,gd)[i],ar)
    # Hauptmaske, geborsten, Krone aus Scheinwerfern
    M=T(0,-.55,4.95,-.06,0,0);e=maske_(M,1.32,po,'wut');[rohr([(x0,-.35,z0),(x0+dx*.5,-.36,z0-.12),(x0+dx,-.3,z0-.3)],.012,ro,5,e,None,2) for x0,dx,z0 in((-.38,-.08,.6),(-.33,.1,.42),(.2,.12,-.02))];torus(.64,.07,gd,e,T(0,.1,0,pi/2,0,0,(1,1.28,1)),44,8)
    for i in range(7):
        a=pi*(.12+.76*i/6);p=M@V((.98*cos(a),.12,1.15*sin(a)+.12));d=(p-V((0,-.3,4.6))).normalized();ax=(V((0,-1,-.15))+d*.35).normalized();Q=Matrix.Translation(p)@ax.to_track_quat('Z','Y').to_matrix().to_4x4();rohr([tuple(M@V((.62*cos(a),.12,.8*sin(a)))),tuple(p)],.035,ei,7,r,None,1);drehk([(1e-4,-.2),(.11,-.19),(.13,-.02),(.17,.16),(.15,.16),(.12,.02),(1e-4,.02)],ei,20,.006,r,Q);nur(kugel(tuple(Q@V((0,0,.08))),.1,li,r,n=14))
    # Lichtkegel, Rosen, Scherben, Bodenbretter
    strahl=vflamm('#fff2c0','#ffcf70','#ff9a30',.35)
    for i in range(22):a=U(0,2*pi);R_=U(1.9,2.6);kristall((R_*cos(a),R_*sin(a)*.7-.2,.0),U(.04,.09),U(.12,.35),po if i%3 else ro,r,(U(-.6,.6),U(-.6,.6),0),4,.6)
    for i in range(12):x=U(-1.7,1.7);y=U(-2.1,-1.55);[kugel((x+.05*cos(b),y+.05*sin(b),.09+.02*c),.055,sa,r,(1,1,.8),8) for c,b in enumerate(np.arange(5)*1.3)];rohr([(x,y,.06),(x+U(-.3,.3),y+U(-.15,.15),.03)],.012,mat('#1f4a22',0,.7),5,r)
    [nur(kugel((U(-2.5,2.5),U(-1.8,1.2),U(.2,6)),U(.012,.026),li if i%2 else ro,r,n=7)) for i in range(50)]
    return dict(ziel=(0,-.2,3.05),breite=7.0)
def gaukler():# Freizeit: Kartengaukler aus Spielkarten und Würfeln
    S(86);ka=mat('#e6dcc4',0,.45,.2,8,.35,'#ffffff',.6,'#6a5434',.08,coat=.3);ru=mat('#2a1450',0,.4,.25,8,.5,'#a080ff',.6,'#06020e',.1,coat=.3);rt=mat('#b01c2c',0,.55,.25,8,.35,'#ff9a90',.5,'#1a0204',.1);sw=mat('#14121c',0,.55,.25,8,.35,'#8a84a8',.5,'#000000',.1);li_=mat('#4a1c8a',0,.7,.35,8,.35,'#c0a0ff',.6,'#0a0218',.12,sheen=.5);gd=mat('#c08a2c',.9,.26,.2,9,.7,'#ffe8a0',.6,'#2a1404',.1);po=mat('#d8d0c4',0,.3,.25,7,.4,'#ffffff',.8,'#3a2a24',.08,coat=.5);gl=leucht('#b45cff',2.1,'#f0dcff');au=leucht('#7aff5a',2.6,'#f0ffe0');r=leer()
    form=dict(H=[(0,-.42),(-.3,-.1),(-.38,.14),(-.26,.32),(-.1,.32),(0,.18),(.1,.32),(.26,.32),(.38,.14),(.3,-.1)],K=[(0,-.42),(-.3,0),(0,.42),(.3,0)],P=[(0,.42),(-.33,.02),(-.3,-.18),(-.12,-.2),(-.03,-.1),(-.12,-.4),(.12,-.4),(.03,-.1),(.12,-.2),(.3,-.18),(.33,.02)])
    def karte(M,s=1,art='H',rueck=False,m=None):e=leer(M@T(s=s),r);platte2d([(-.36,-.5),(-.36,.5),(.36,.5),(.36,-.5)],.03,m or(ru if rueck else ka),.02,e);P_=form[art];F_=rt if art in'HK' else sw;(platte2d([(x*.55,z*.55) for x,z in P_],.036,F_,.002,e),[platte2d([(x*.16+q*.26,z*.16*q+q*.38) for x,z in P_],.036,F_,0,e) for q in(-1,1)]) if not rueck else (torus(.17,.018,gd,e,T(0,-.018,0,pi/2,0,0),24,5),platte2d([(x*.35,z*.35) for x,z in form['K']],.04,gl,.002,e));return e
    def wuerfel(M,s,m=po,pm=None):
        e=leer(M@T(s=s),r);Netz().box((0,0,0),(1,1,1)).ob(m,.12,4,True,e);pm=pm or gl;A=dict(f=[(0,0)],r=[(-.25,-.25),(0,0),(.25,.25)],t=[(-.25,-.25),(.25,.25),(-.25,.25),(.25,-.25),(0,0)]);[kugel((x,-.5,z),.09,pm,e,(1,.3,1),12) for x,z in A['r']];[kugel((.5,x,z),.09,pm,e,(.3,1,1),12) for x,z in A['t']];[kugel((-.5,x,z),.09,pm,e,(.3,1,1),12) for x,z in A['t'][:4]];[kugel((x,y,.5),.09,pm,e,(1,1,.3),12) for x,y in A['f']];return e
    AR='HPKHKP'
    # Leib: Wirbel aus Karten
    for i in range(64):t=i/63;a=t*4.2*2*pi;R_=.35+1.25*(1-t)**1.3+.12*sin(t*20);z=.35+2.55*t;karte(T(R_*cos(a),R_*sin(a)*.85,z,-.25+.5*(1-t),U(-.15,.15),a+pi/2+U(-.2,.2)),.72-.2*t,AR[i%6],i%3==1)
    drehk([(.9,.5),(.45,1.6),(.32,2.6),(.38,3.0)],sw,30,0,r);[kugel((U(-.4,.4),U(-.4,.4),U(.6,2.6)),.1,gl,r,n=10) for _ in range(6)]
    # Rumpf, Kragen aus Karten, Schellen
    f=Feld();f.e((0,0,3.1),(.52,.36,.55),k=.1,mir=0);f.k((.3,0,3.42),(.62,0,3.35),.2,.17,.1);f.netz((-1,-.7,2.3),(1,.7,4),.02,li_,par=r,farbe=lambda v:np.where((v[:,0]>0)[:,None],np.array([[1,1,1]]),np.array([[2.2,.5,.35]])));[(karte(T(.62*cos(a),.5*sin(a)-.02,3.66,-.95 if sin(a)<0 else .95,0,a+pi/2 if sin(a)<0 else a+pi/2),.5,AR[i%6]) if 0 else platte2d([(-.17,0),(0,.62),(.17,0)],.03,(li_,rt)[i%2],.01,r,T(.3*cos(a),.24*sin(a),3.62,0,0,a+pi/2)@T(0,0,0,1.15,0,0)),kugel((.88*cos(a),.76*sin(a),3.86-.0*i),.065,gd,r,n=12)) for i,a in enumerate(np.arange(10)*2*pi/10)]
    # Kopf: Grinsemaske, Narrenkappe mit drei Zipfeln
    K=V((0,-.1,4.2));f=Feld();f.e((0,0,0),(.42,.4,.52),k=.05,mir=0);f.k((0,-.35,.02),(0,-.62,-.14),.06,.05,.08,0,0);f.k((0,-.3,-.4),(0,-.5,-.62),.12,.05,.1,0,0);f.e((.17,-.37,.1),(.12,.14,.06),(0,-.35,0),k=.02,op=1);f.kette([(-.36,-.22,.02,.02),(-.24,-.37,-.18,.05),(0,-.43,-.27,.065),(.24,-.37,-.18,.05),(.36,-.22,.02,.02)],.02,1);e=leer(T(*K,-.05,.1,0),r);f.netz((-.7,-.9,-.9),(.7,.6,.7),.014,po,par=e);kugel((0,.03,-.05),.36,schwarz,e,(1,.95,1.2),20)
    [nur(kugel((k*.17,-.33,.1),.06,au,e,(1.1,.7,.7),12)) for k in(-1,1)];[platte2d([(-.03,-.05),(0,.05),(.03,-.05)],.03,ka,.004,e,T(x,-.41+.35*x*x*2.2,-.19-.07*(1-abs(x)*4)+(.035 if q else -.035)-.0,0,0 if not q else pi,x*1.3)) for x in np.linspace(-.24,.24,8) for q in(0,1)];[platte2d([(x*.12,z*.2) for x,z in form['K']],.02,rt if k<0 else sw,0,e,T(k*.18,-.375,.2,.2,0,k*.35)) for k in(-1,1)]
    for k,m,P_ in((-1,rt,[(-.15,.0,.35),(-.6,.0,.85),(-1.15,-.05,.85),(-1.45,-.15,.35)]),(1,li_,[(.15,.0,.35),(.6,.0,.85),(1.15,-.05,.85),(1.45,-.15,.35)]),(0,sw,[(0,.1,.35),(0,.2,1.0),(.1,.65,1.3),(.15,1.05,1.0)])):rohr(P_,lambda t:.36*(1-t)**.7+.035,m,16,e,None,8);p=V(P_[-1])+V((0,0,-.1));kugel(tuple(p),.12,gd,e,n=16);torus(.12,.02,ei_:=gd,e,T(*p),18,5)
    torus(.42,.075,gd,e,T(0,0,.3,0,0,0,(1,.97,1)),36,8)
    # Arme, Fächer, schwebende Würfel
    for k in(-1,1):
        P_=[(k*.62,0,3.35),(k*1.15,-.15,2.95),(k*1.55,-.75,3.2)] if k>0 else [(-.62,0,3.35),(-1.2,-.05,3.05),(-1.6,-.5,3.6)];rohr(P_,lambda t:.17-.05*t,(rt if k<0 else li_),14,r);H_=V(P_[-1]);torus(.15,.05,gd,r,Matrix.Translation(H_)@(V(P_[2])-V(P_[1])).to_track_quat('Z','X').to_matrix().to_4x4(),20,7);kugel(tuple(H_+V((k*.05,-.1,.08))),.13,po,r,n=14)
        if k>0:[karte(T(*(H_+V((.05,-.2-.012*i,.12))),0,-.75+.3*i,.1)@T(0,0,.55),.78,AR[(i*2)%6]) for i in range(6)];[rohr([tuple(H_+V((.0+.03*i,-.12,.05))),tuple(H_+V((.02+.04*i,-.3,.1))),tuple(H_+V((.02+.05*i,-.3,.24)))],.032,po,7,r) for i in range(4)]
        else:[rohr([tuple(H_+V((-.05,-.1,.12))),tuple(H_+V((-.05+(i-1.5)*.1,-.16,.32))),tuple(H_+V((-.05+(i-1.5)*.17,-.2,.46)))],lambda t:.04*(1-t*.5),po,7,r) for i in range(4)];wuerfel(T(*(H_+V((-.05,-.2,1.0))),.5,.6,.3),.55);nur(torus(.55,.018,gl,r,T(*(H_+V((-.05,-.2,1.0))),.5,.3,0),40,6))
    [wuerfel(T(x,y,z,U(0,1.5),U(0,1.5),U(0,1.5)),s_,m,p_) for x,y,z,s_,m,p_ in((1.9,.2,4.7,.4,rt,ka),(-1.9,-.7,1.2,.42,sw,gl),(1.75,-1.0,.95,.5,po,sw),(-1.0,-1.6,.22,.4,rt,ka),(2.1,.4,2.3,.3,li_,gd))];[karte(T(U(1.25,2.5)*(-1)**i,U(-1.2,.9),U(.8,5.3),U(-1,1),U(-1,1),U(0,6)),U(.36,.5),AR[i%6],i%4==0) for i in range(17)];[karte(T(U(-2.1,2.1),U(-1.9,-.9),.03,pi/2+U(-.06,.06),0,U(0,6)),.5,AR[i%6],i%3==0) for i in range(10)]
    [nur(kugel((U(-2.4,2.4),U(-1.8,1.2),U(.3,5.6)),U(.012,.026),gl,r,n=7)) for _ in range(50)]
    return dict(ziel=(.05,-.15,2.85),breite=6.8)
def flakon():# Der Parfumeur: lebender Flakon, aus dem Duftschwaden mit Händen steigen
    S(87);gs=mat('#e4d4ff',0,.04,trans=.95,ior=1.12,var=0);fl_=mat('#7a1a8a',0,.2,.1,5,0,None,0,var=.1,emi='#a02ac0',es=.55,coat=.5);gd=mat('#b8822c',.9,.26,.25,9,.75,'#ffe8a0',.7,'#2a1404',.12);dk=mat('#1c1420',.4,.35,.3,9,.7,'#8a70a0',.6,'#040206',.14,coat=.3);gl=leucht('#d04aff',2.0,'#ffd8ff');au=leucht('#ffe04a',2.6,'#ffffff');ro=mat('#8a1840',0,.6,.35,7,.4,'#ff8ab0',.6,'#14020a',.12,sheen=.5);du=[vflamm('#ffe0ff','#c84aff','#4a1a9a',1.15),vflamm('#f8d0ff','#8a3ae8','#2a1070',1.05)];r=leer()
    # Glaskörper mit Schliff, Flüssigkeit, Goldfuß
    P_=[(.55,.35),(1.25,.45),(1.55,.95),(1.5,1.7),(1.15,2.35),(.5,2.75),(.42,3.0)];drehk(P_,gs,8,.05,r,T(rz=pi/8),False,True,False);drehk([(1e-4,.42),(1.1,.5),(1.38,.98),(1.34,1.62),(1.2,1.9),(1e-4,1.86)],fl_,8,.04,r,T(rz=pi/8),False,True)
    for i in range(8):a=i*pi/4+pi/8;rohr([(p*1.035*cos(a),p*1.035*sin(a),z) for p,z in P_],.05,gd,7,r,None,2);kugel((1.6*cos(a),1.6*sin(a),1.3),.09,gl if i%2 else gd,r,n=12)
    drehk([(1.0,.0),(1.35,.05),(1.4,.2),(1.0,.32),(.7,.45),(.55,.42)],gd,48,.02,r);[horn_((1.25*cos(a),1.25*sin(a),.18),(1.6*cos(a),1.6*sin(a),.2),(1.85*cos(a),1.85*sin(a),.02),.16,r,gd) for a in np.arange(6)*pi/3+pi/6]
    # Gesicht aus Gold auf dem Glas
    y=-1.52
    for k in(-1,1):rohr([(k*.16,y,1.72),(k*.42,y+.02,1.86),(k*.72,y+.2,2.02)],lambda t:.085*(1-t*.5),gd,8,r);kugel((k*.42,y+.03,1.52),.2,schwarz,r,(1.25,.45,.8),18);nur(kugel((k*.4,y-.05,1.52),.105,au,r,(1.1,.5,1),14));kugel((k*.4,y-.11,1.52),.04,schwarz,r,(.5,.5,1.7),9);torus(.24,.035,gd,r,T(k*.42,y+.02,1.52,pi/2,0,0,(1.2,.85,1)),26,6)
    f=Feld();f.kette([(-.62,.05,.12,.035),(-.32,-.02,-.08,.09),(0,-.04,-.14,.11),(.32,-.02,-.08,.09),(.62,.05,.12,.035)],.03,0);f.netz((-.9,-.3,-.4),(.9,.3,.4),.014,schwarz,par=leer(T(0,y+.02,1.0),r));[zahn((x,y-.07,1.02-.1*(1-abs(x)*1.6)),(x*1.02,y-.1,.86-.1*(1-abs(x)*1.6)),.05,gd,r) for x in np.linspace(-.45,.45,7)]
    # Kragen, Zerstäuber, Pumpball, Federkrause
    drehk([(.44,2.85),(.62,2.9),(.66,3.05),(.5,3.12),(.36,3.3),(.34,3.62),(.5,3.7),(.5,3.86),(.2,3.95),(1e-4,3.96)],gd,40,.012,r);[platte2d([(-.16,0),(-.2,.35),(0,.72),(.2,.35),(.16,0)],.03,(ro,dk)[i%2],.01,r,T(.5*cos(a),.5*sin(a),2.98,0,0,a+pi/2)@T(0,0,0,1.05,0,0)) for i,a in enumerate(np.arange(12)*pi/6)]
    rohr([(.3,-.05,3.75),(.8,-.1,3.95),(1.35,-.25,3.75),(1.8,-.5,3.2)],.06,dk,9,r);kugel((2.0,-.65,2.9),.36,ro,r,(1,1,1.15),24);torus(.3,.03,gd,r,T(2.0,-.65,2.9),26,6);[rohr([(2.0+.05*i,-.65,2.55),(2.0+.09*i,-.66,2.3),(2.0+.1*i,-.62,2.05)],.02,gd,5,r) for i in range(-3,4)];rohr([(-.3,-.08,3.78),(-.75,-.35,3.86)],lambda t:.09-.03*t,gd,10,r)
    # Duftschwaden: Schweife mit Händen und Totenkopfwölkchen
    def schwade(P,b,i):
        rohr(P,lambda t:b*(.35+.9*sin(pi*min(1,t*1.05))**.8),du[i%2],12,r,None,7)
    for j,(P,b) in enumerate((([(-.75,-.35,3.86),(-1.5,-.7,4.3),(-2.1,-.5,3.7),(-2.2,-.9,2.9),(-1.95,-1.4,2.4)],.2),([(-.75,-.35,3.9),(-1.1,-.4,4.7),(-.4,-.3,5.2),(.5,-.1,4.9),(1.0,-.3,5.4)],.17),([(1.5,.2,.5),(2.2,-.2,.9),(2.3,-.8,1.5),(1.9,-1.3,1.7)],.16),([(-1.3,.4,.4),(-2.1,.0,.7),(-2.4,-.6,.5),(-2.0,-1.2,.4)],.15))):
        schwade(P,b,j);e=V(P[-1]);d=(e-V(P[-2])).normalized()
        if j!=1:q=d.orthogonal().normalized();[rohr([tuple(e),tuple(e+d*.2+q*(i-1.5)*.16),tuple(e+d*.45+q*(i-1.5)*.24+V((0,-.06,-.1)))],lambda t:.055*(1-t)+.012,du[j%2],8,r) for i in range(4)]
    [nur(kugel((U(-.9,.9),U(-.9,.5),U(.7,1.75)),U(.03,.08),gl,r,n=9)) for _ in range(18)];[kugel((U(-2.3,2.3),U(-1.5,1),U(2.3,5.2)),U(.03,.08),gs if i%2 else gl,r,n=12) for i in range(26)]
    for x,y_,s_ in((-1.75,-1.75,.42),(1.85,-1.9,.5),(-2.4,.2,.36)):M=T(x,y_,0,0,0,U(0,1),s_);drehk([(.45,0),(.6,.1),(.6,.75),(.25,1.0),(.2,1.2)],gs,6,.03,r,M,False,True,False);drehk([(1e-4,.06),(.52,.12),(.52,.5),(1e-4,.52)],(fl_,ro,fl_)[int(x>0)],6,.02,r,M,False,True);drehk([(.24,1.18),(.28,1.22),(.28,1.5),(1e-4,1.6)],gd,20,.01,r,M)
    return dict(ziel=(0,-.15,2.55),breite=6.4)
def kern():# Der KI-Architekt: schwebender Rechenkern mit Auge, Ringen und Bausteinen
    S(88);ei=mat('#2a2e3c',.8,.32,.25,9,.85,'#a8b8e0',.65,'#04050a',.13);we=mat('#a8acb8',.5,.3,.2,8,.7,'#ffffff',.75,'#1a1c26',.1,coat=.3);kp=mat('#a8602c',.9,.3,.25,9,.75,'#ffd0a0',.65,'#200a02',.12);gl=leucht('#28d8ff',2.0,'#d8faff');gl2=leucht('#ff5a3a',2.0,'#ffd0b8');sw=mat('#0a0c14',.3,.2,var=.05,coat=.6);r=leer();Z=V((0,0,3.0))
    # Kugel aus Panzersegmenten
    f=Feld();f.e((0,0,0),(1.12,)*3,k=0,mir=0);lo,hi=(-1.5,)*3,(1.5,)*3;h=.03;g=f.gitter(lo,hi,h);e=leer(Matrix.Translation(Z),r);kugel((0,0,0),1.08,sw,e,n=40)
    X=np.stack(np.meshgrid(*[np.arange(g.shape[i])*h+lo[i] for i in range(3)],indexing='ij'),-1).astype('f');w=np.arctan2(X[...,0],-X[...,1]);R_=np.linalg.norm(X,axis=-1);th=np.arccos(np.clip(X[...,2]/np.maximum(R_,1e-3),-1,1));vorn=np.arccos(np.clip(-X[...,1]/np.maximum(R_,1e-3),-1,1))
    for i in range(8):
        for j in range(4):
            a=(i+.5*(j%2))*pi/4-pi;dw=np.abs((w-a+pi)%(2*pi)-pi);t0=.32+j*.62;s_=np.maximum(dw-.36,np.abs(th-t0-.31)-.275)*1.1;s_=np.maximum(s_,(.56-vorn)*1.1);d_=.05+.07*((i*3+j*5)%4)/3;F_=np.maximum(np.maximum(R_-1.12-d_,s_),1.0-R_)
            if F_.min()<-.02:Feld().netz(lo,hi,h,(ei,we,ei,kp)[(i+j*3)%4],F_,par=e)
    torus(.98,.028,gl,e,T(0,0,0,pi/2,0,0),60,6)
    # Auge
    drehk([(.72,-.05),(.74,.12),(.62,.2),(.5,.12),(.46,-.05)],ei,50,.012,e,T(0,-1.0,0,pi/2,0,0));drehk([(1e-4,-.02),(.47,-.02),(.47,.03),(1e-4,.1)],sw,40,0,e,T(0,-1.02,0,pi/2,0,0));nur(kugel((0,-1.06,0),.24,gl2,e,(1,.45,1),24));torus(.33,.03,gl2,e,T(0,-1.1,0,pi/2,0,0),40,6);kugel((0,-1.17,0),.09,schwarz,e,(1,.4,1),14);[rohr([(.36*cos(a),-1.1,.36*sin(a)),(.44*cos(a),-1.1,.44*sin(a))],.014,gl2,5,e,None,1) for a in np.arange(12)*pi/6];[platte2d([(-.75,0),(-.5,.32),(0,.45),(.5,.32),(.75,0),(.5,.12),(0,.2),(-.5,.12)],.1,we,.02,e,T(0,-1.2,.34*s_,.35*s_,0 if s_>0 else pi,0)) for s_ in(1,-1)]
    # Ringe mit Runenplättchen
    for R0,rx,ry,m,n in((1.75,.45,.25,ei,26),(2.15,-.3,-.5,kp,32)):
        M=Matrix.Translation(Z)@T(0,0,0,rx,ry,0);drehk([(R0-.07,-.09),(R0+.05,-.11),(R0+.09,0),(R0+.05,.11),(R0-.07,.09),(R0-.07,-.09)],m,90,.0,r,M,True,False,False);[Netz().box((R0+.07,0,0),(.05,.2 if i%3 else .32,.09),M@T(0,0,0,0,0,i*2*pi/n)).ob(gl if i%3==0 else ei,.01,1,True,r) for i in range(n)]
    # Kabeltentakel mit Greifern und Bauteilen
    for i,(a,x,y,z,x2,y2,z2) in enumerate(((3.6,-1.5,-.5,1.7,-1.75,-1.25,1.05),(5.8,1.5,-.4,1.7,1.85,-1.15,1.2),(4.3,-.7,-.4,1.3,-.55,-1.15,.55),(5.1,.7,-.35,1.3,.75,-1.05,.5),(2.6,-1.9,.2,2.2,-2.45,-.3,1.9),(.6,1.9,.2,2.3,2.45,-.2,2.2))):
        p0=Z+V((.75*cos(a),.75*sin(a)*.6,-.85));P_=[tuple(p0),(x*.75,y*.4,1.65),(x,y,z*.72),(x2,y2,z2)];[rohr([tuple(V(p)+V((.06*cos(q),.06*sin(q),0))) for p in P_],.045,(ei,kp,sw)[j],7,r) for j,q in enumerate((0,2.1,4.2))];e_=V(P_[-1]);[torus(.1,.03,we,r,Matrix.Translation(V(P_[2]).lerp(e_,u))@(e_-V(P_[2])).to_track_quat('Z','X').to_matrix().to_4x4(),16,6) for u in(.1,.45,.8)];kugel(tuple(e_),.14,ei,r,n=16);d=(e_-V(P_[2])).normalized();q=d.orthogonal().normalized();q2=d.cross(q);[horn_(tuple(e_),tuple(e_+d*.2+(q*cos(b)+q2*sin(b))*.2),tuple(e_+d*.42+(q*cos(b)+q2*sin(b))*.06),.055,r,we) for b in(0,2.1,4.2)];kugel(tuple(e_+d*.1),.07,gl,r,n=10)
    # Architektur: Türme aus Bausteinen, die zusammengesetzt werden
    for i in range(46):
        a=U(0,2*pi);R0=U(.3,2.3);x,y=R0*cos(a),R0*sin(a)*.75-.2;hh=U(.15,.75)*(1.4-R0*.4);b=U(.22,.38);Netz().box((x,y,hh/2),(b,b,hh)).ob((ei,we,ei,kp)[i%4],.02,2,True,r);(nur(Netz().box((x,y,hh+.012),(b*.55,b*.55,.02)).ob(gl if i%3 else gl2,0,1,False,r)) if i%2 else 0)
    for i in range(26):s_=U(.07,.2);Netz().box((0,0,0),(s_,s_,s_),T(U(-2.6,2.6),U(-1.4,1.1),U(.9,5.2),U(0,1),U(0,1),U(0,1))).ob((we,ei,gl,kp)[i%4],.012,2,True,r)
    [rohr([(x,y,.7),(x,y,U(1.4,2.2))],.008,gl,4,r,None,1) for x,y in((-1.2,-.6),(1.1,-.7),(.1,-1.2),(-.3,.5))];[nur(kugel((U(-2.5,2.5),U(-1.6,1.2),U(.3,5.3)),U(.012,.024),gl,r,n=7)) for _ in range(46)]
    return dict(ziel=(0,-.1,2.55),breite=6.6)
def waechter():# Der Wächter der Welten: leere Rüstung vor einem Tor mit Sternenlicht
    S(89);ru=mat('#2c2a3c',.6,.32,.25,9,.85,'#9a94d0',.65,'#040308',.14);ru2=mat('#4a4668',.55,.32,.25,9,.8,'#c0b8f0',.65,'#0a0814',.12);gd=mat('#a8762a',.9,.28,.25,9,.75,'#ffe0a0',.7,'#241002',.12);st_=mat('#5a5658',0,.85,.7,6,.7,'#c0b8b0',.8,'#0e0a0c',.18);gl=leucht('#7a5aff',2.0,'#e4dcff');gl2=leucht('#ff9a3a',1.9,'#fff0c8');nb=[vflamm('#f4ecff','#8a5aff','#2a1a9a',1.2),vflamm('#ffe8d0','#ff8a5a','#8a2a7a',1.1)];r=leer()
    # Tor: Steinring mit Runen, Sternennebel
    M=T(0,1.0,2.9,pi/2,0,0);n=22
    for i in range(n):a=i*2*pi/n;Netz().box((0,0,0),(.62,.66,.5+U(-.04,.04)),M@T(0,0,0,0,0,a)@T(2.35+U(-.04,.04),0,0,U(-.05,.05),U(-.05,.05),0)).ob(st_,.05,3,True,r);(nur(Netz().box((0,0,0),(.2,.07,.03),M@T(0,0,0,0,0,a)@T(2.35,0,.27)).ob(gl if i%2 else gl2,.0,1,False,r)))
    m=bpy.data.materials.new('nebel');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');tc=N.new('ShaderNodeTexCoord');wv=N.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=1.1;wv.inputs['Detail'].default_value=8;wv.inputs['Distortion'].default_value=2.2;cr=N.new('ShaderNodeValToRGB');el=cr.color_ramp.elements;el[0].position=.32;el[0].color=(*lin('#05031a'),1);el[1].position=.8;el[1].color=(*lin('#ffd0a0'),1);[setattr(el.new(p),'color',(*lin(c),1)) for p,c in((.45,'#2a1a8a'),(.56,'#7a3ad8'),(.67,'#e85a9a'))];L.new(tc.outputs['Object'],wv.inputs['Vector']);L.new(wv.outputs['Fac'],cr.inputs[0]);L.new(cr.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.25;L.new(e.outputs[0],o.inputs[0]);drehk([(1e-4,0),(2.15,0)],m,60,0,r,M@T(0,0,-.05))
    [nur(kugel(tuple(M@V((R_*cos(a),R_*sin(a),.06))),U(.012,.04),leucht('#ffffff',2.5),r,n=8)) for R_,a in((2.0*math.sqrt(U(0,1)),U(0,6.3)) for _ in range(70))];[torus(R_,.02,gl,r,M@T(0,0,.12),70,5) for R_ in(1.5,2.02)]
    # Rüstung ohne Leib: Helm, Brust, Schultern, Handschuhe, Beinröcke
    def schale(F,lo,hi,h,m,wand=.05,kant=None):g=F.gitter(lo,hi,h);F.netz(lo,hi,h,m,g,par=r);return g
    f=Feld();f.e((0,-.25,3.25),(.78,.5,.62),k=.15,mir=0);f.k((0,-.25,2.95),(0,-.25,2.45),.48,.36,.2,0,0);lo,hi=(-1.1,-1.1,2.0),(1.1,.6,4.2);g=schale(f,lo,hi,.022,ru)
    for z,d in((2.5,.05),(2.7,.07),(2.9,.09)):a=Feld();a.b((0,-.3,z),(2,1.6,.17),(0,0,0),.04,0,0,0);ruest(r,g,a,lo,hi,.022,ru2,gd,d,.016)
    a=Feld();a.b((0,-.6,3.35),(1.35,1.0,.75),(0,0,0),.1,0,0,0);ruest(r,g,a,lo,hi,.022,ru,gd,.07,.018);kristall((0,-.86,3.3),.16,.4,gl,r,(0,0,0),6,.5);torus(.3,.03,gd,r,T(0,-.84,3.48,pi/2,0,0),32,6);[rohr([(.3*cos(a),-.84,3.48+.3*sin(a)),(.62*cos(a),-.74,3.48+.5*sin(a))],lambda t:.022*(1-t)+.006,gl2,5,r) for a in np.arange(8)*pi/4+.2]
    f=Feld();f.e((0,-.35,4.35),(.42,.46,.52),k=.06,mir=0);f.b((0,-.75,4.3),(.62,.3,.16),(0,0,0),.03,.03,1,0);f.b((0,-.8,4.05),(.12,.3,.45),(0,0,0),.03,.03,1,0);f.netz((-.7,-1.1,3.6),(.7,.4,5.1),.016,ru2,par=r);kugel((0,-.35,4.25),.38,schwarz,r,(1,1,1.1),20);[nur(kugel((k*.17,-.72,4.3),.075,gl,r,(1.3,.6,.7),12)) for k in(-1,1)]
    platte2d([(-.05,-.1),(-.1,.5),(0,.95),(.1,.5),(.05,-.1)],.5,gd,.02,r,T(0,-.3,4.75,.15,0,pi/2) if 0 else T(0,-.55,4.7,-.3));[horn_((k*.36,-.4,4.55),(k*.95,-.45,4.75),(k*1.0,-.55,5.45),.12,r,gd) for k in(-1,1)];[horn_((k*.38,-.38,4.35),(k*.75,-.35,4.4),(k*.9,-.4,4.75),.08,r,gd) for k in(-1,1)]
    for k in(-1,1):
        for i in range(4):R_=.62-.07*i;drehk([(R_,-.1),(R_*1.05,-.03),(R_*.92,.1),(R_*.6,.2),(1e-4,.24)],(ru,ru2)[i%2],30,.012,r,T(k*(1.2-.05*i),-.25,3.45+.16*i,0,k*(.55-.12*i),0));torus(R_*1.05,.025,gd,r,T(k*(1.2-.05*i),-.25,3.42+.16*i,0,k*(.55-.12*i),0),34,6)
        [horn_((k*(1.35+.15*i),-.25,3.9-.16*i),(k*(1.7+.2*i),-.25,4.2-.12*i),(k*(1.75+.25*i),-.3,4.65-.2*i),.09,r,gd) for i in range(3)]
        # schwebende Unterarme aus Nebel gehalten
        A,B=V((k*1.75,-.55,2.7)),V((k*1.75,-1.2,2.1));Q=(B-A).to_track_quat('Z','X').to_matrix().to_4x4();drehk([(.34,-.45),(.38,-.38),(.3,.0),(.24,.35),(.27,.42)],ru2,26,.014,r,Matrix.Translation(A.lerp(B,.4))@Q,True,False,False);[torus(q,.03,gd,r,Matrix.Translation(A.lerp(B,u))@Q,26,6) for q,u in((.38,-.02),(.27,.86))];kugel(tuple(B),.24,ru,r,(1,1,.9),18);[rohr([tuple(B+V(((i-1.5)*.12,-.12,.05))),tuple(B+V(((i-1.5)*.13,-.28,-.02))),tuple(B+V(((i-1.5)*.12,-.2,-.18)))],.065,ru2,8,r) for i in range(4)];[flz(r,(k*U(1.2,1.6),-.4,3.1),(k*U(1.6,1.9),-.6,2.6+U(-.1,.1)),U(.1,.16),nb[i%2],.2) for i in range(6)]
    # Rock aus Platten, darunter Nebel statt Beine
    for j,(z,R_,l,n_) in enumerate(((2.25,.52,.85,9),(2.0,.66,1.15,11))):
        for i in range(n_):a=i*2*pi/n_+.2*j;platte2d([(-.17-.05*j,0),(-.22-.05*j,-l*.75),(0,-l),(.22+.05*j,-l*.75),(.17+.05*j,0)],.05,(ru,ru2)[(i+j)%2],.014,r,T(R_*cos(a),-.25+R_*sin(a)*.85,z,0,0,a+pi/2)@T(0,0,0,-.32,0,0));kugel((R_*1.12*cos(a),-.25+R_*.95*sin(a),z-.1),.04,gd,r,n=8)
    torus(.55,.09,gd,r,T(0,-.25,2.25,0,0,0,(1,.85,1)),40,8);[flz(r,(U(-.6,.6),-.25+U(-.5,.4),1.5+U(-.4,.2)),(U(-1.0,1.0),-.3+U(-.7,.5),.15+U(0,.45)),U(.16,.28),nb[i%2],.25) for i in range(30)]
    # Schild mit Galaxie, Zweihänder
    M=T(1.95,-1.55,1.75,0,.12,.25);platte2d([(-.75,.95),(-.85,.2),(-.55,-.75),(0,-1.25),(.55,-.75),(.85,.2),(.75,.95),(.3,.8),(0,1.05),(-.3,.8)],.14,ru2,.03,r,M);platte2d([(-.62,.78),(-.7,.18),(-.45,-.64),(0,-1.06),(.45,-.64),(.7,.18),(.62,.78),(.26,.66),(0,.86),(-.26,.66)],.17,m,.01,r,M);[nur(kugel(tuple(M@V((R_*cos(a)*.6,-.1,R_*sin(a)*.6))),.03*(1.2-R_*.6),gl2 if i%3 else leucht('#ffffff',2),r,n=8)) for i,(R_,a) in enumerate((t,t*7+b) for b in(0,2.1,4.2) for t in np.linspace(.1,1,11))]
    S_=V((-1.75,-1.25,2.1));e=leer(T(*S_,.12,-.12,.1),r);rohr([(0,0,-.55),(0,0,.45)],.07,ru,10,e,None,1);kugel((0,0,-.62),.13,gl2,e,n=14);platte2d([(-.62,.62),(-.5,.42),(0,.38),(.5,.42),(.62,.62),(.4,.6),(0,.56),(-.4,.6)],.16,gd,.02,e);platte2d([(-.2,.55),(-.24,2.4),(-.12,2.9),(0,3.25),(.12,2.9),(.24,2.4),(.2,.55)],.09,mat('#8a94b8',.9,.22,.15,9,.85,'#ffffff',.6,'#10101e',.1),.025,e);platte2d([(-.045,.6),(-.045,2.5),(0,2.8),(.045,2.5),(.045,.6)],.1,gl,.004,e)
    [nur(kugel((U(-2.8,2.8),U(-1.8,.8),U(.2,5.6)),U(.012,.028),gl if i%2 else gl2,r,n=7)) for i in range(60)];[Netz().box((0,0,0),(U(.12,.3),U(.12,.3),U(.1,.2)),T(U(-2.9,2.9),U(-.6,1.2),U(.1,5.8),U(0,2),U(0,2),0)).ob(st_,.03,2,True,r) for _ in range(20)]
    return dict(ziel=(0,-.1,2.85),breite=7.0)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=globals()[w]();print('Modell',round(time.time()-t0),flush=True);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3350',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_boss_{w}.png',richt=(4.5,-10,2.6),trans=tr,sonne=3.4,himmel=.5,hc=('#8fa8e8','#ffe8d0'),rand=3.6,sr=(-.5,-1,1.1),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
