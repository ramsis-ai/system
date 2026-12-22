# Kriegsfestung: drei Entwürfe. python fest.py a|b|c [Proben] [Breite]
import sys;from bl import *
import bl
w=sys.argv[1];PR=int(sys.argv[2]) if len(sys.argv)>2 else 24;W=int(sys.argv[3]) if len(sys.argv)>3 else 540
neu()
gold=mat('#f7a81b',1,.24,.12,5,.5,'#ffe9a0',.55,'#5a2a00',.05);goldd=mat('#c9801a',1,.33,.2,6,.5,'#ffd77a',.5,'#3a1a00')
stein=mat('#59647f',0,.72,.55,5,.55,'#a9b7d6',.75,'#0b0e1c',.2,verlauf=('#2b3350',.1,1.6,.55));stein2=mat('#7d88a3',0,.7,.5,5,.5,'#c6d0e6',.7,'#141829',.18);fels=mat('#64729c',.0,.6,.45,5,1,'#d2deff',.85,'#0a0e22',.16);klinge=mat('#c9d8f4',.55,.2,0,9,.9,'#ffffff',.45,'#1a2440',0);moer=mat('#1c2033',0,.9,.3)
sockel=mat('#a79f92',0,.8,.5,4,.4,'#e6dfd0',.7,'#2a2420',.18);stahl=mat('#b4bfd4',.6,.34,.25,7,.6,'#ffffff',.6,'#0c0f1a');dstahl=mat('#3f4968',.6,.38,.25,6,.7,'#a8b8e0',.6,'#05060c');dach=mat('#2448b8',.1,.42,.25,8,.6,'#9ab8ff',.6,'#050a2a',.1);rot=mat('#c4182a',0,.55,.15,8,.35,'#ff7a6a',.6,'#2a0208',.1);rotm=mat('#bc142a',.35,.32,.2,6,.6,'#ff8f80',.6,'#1c0106')
holz=mat('#7a4520',0,.65,.5,9,.5,'#c98a4e',.7,'#170a02',.25);knochen=mat('#f1e2bf',0,.42,.2,6,.3,'#ffffff',.6,'#6a4418',.12,coat=.3);horn=mat('#2a2436',.2,.3,.3,7,.6,'#b7a6e0',.5,'#020106',coat=.4)
lava=leucht('#ff3a00',1.5,'#ff8410');feuer=flammmat();auge_=leucht('#ff6a04',1.6,'#ffc030');licht=leucht('#ffc860',1.9);blau=leucht('#1aa0ff',2.6,'#6fdcff');blauf=leucht('#1590ff',2.2);viol=leucht('#8a30ff',2.8,'#c98aff')
def boden(n,r,rot_=0,h=.16,m=None):
    P=ngon(n,r,rot_);q=Netz();q.prisma(P,-.02,h*.5,1,(.8,.8,.8));q.ob(sockel,.03);k=Netz()
    for i in range(n):mauer(k,P[i-1],P[i],h*.45,h*.8,.34,.4,.5,jit=.006)
    k.ob(sockel,.025);I=ngon(n,r-.3,rot_);Netz().prisma(I,0,h).ob(m or stein2,.02)
    for i in range(70):# Pflaster und lose Steine
        a=rnd.uniform(0,6.28);d=r+rnd.uniform(.03,.7)**1.3;s=rnd.uniform(.04,.13);kristallstein(d*cos(a),d*sin(a),s)
    return P
_st=Netz()
def kristallstein(x,y,s):_st.box((0,0,0),(s*1.5,s*1.1,s),T(x,y,s*.3,rnd.random(),rnd.random(),rnd.random()*3),grau(.2),s*.2)
def flamme(p,s=1,par=None,m=None):# Zungen, die sich nach oben verdrehen
    for i in range(9):
        a=i*2.4;q=0 if i==0 else .145;h=(.88 if i==0 else .3+.085*((i*5)%5))*s;w=(.135 if i==0 else .068)*s;b=rnd.uniform(-.5,.5)
        x0,y0=p[0]+cos(a)*q*s,p[1]+sin(a)*q*s;rohr([(x0,y0,p[2]-.04*s),(x0+.05*s*cos(a+1),y0+.05*s*sin(a+1),p[2]+h*.35),(x0-.06*s*cos(a+b),y0-.06*s*sin(a+b),p[2]+h*.7),(x0+.03*s*cos(a),y0+.03*s*sin(a),p[2]+h)],lambda t:w*((1-t)**.9*(.7+1.7*t))+.002,m or feuer,8,par)
def schale(p,s=1,par=None):
    drehk([(.05*s,-.3*s),(.06*s,-.12*s),(.2*s,0),(.23*s,.1*s),(.17*s,.1*s),(.12*s,.03*s)],goldd,20,.01,par,T(*p));flamme((p[0],p[1],p[2]+.08*s),s,par)
def fahne(p,l,h,m,par=None,rz=0,welle=.07,spitz=True):# hängendes Banner, Oberkante bei p
    n=Netz();nx,nz=8,12;v=[];
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx-.5;t=j/nz;z=-t*h-(max(0,.5-abs(u)*1.0)*.5*l*t if spitz else 0);v.append((u*l*(1-.06*t),-welle*sin(u*7+t*3)*t-.02,z))
    n.add(v,[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(nz) for i in range(nx)]);o=n.ob(m,0,2,True,par,T(*p,0,0,rz));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.025
    rohr([(-l*.62,0,.02),(l*.62,0,.02)],.028,gold,8,par,T(*p,0,0,rz),1);[kugel(V(T(*p,0,0,rz)@V((k*l*.64,0,.02))),.05,gold,par) for k in(-1,1)];return o
def schwerter(par,M,s=1):# gekreuzte Klingen als Wappen
    for k in(-1,1):
        e=leer(M@T(0,-.02*k,0,0,k*.72,0,s),par);platte2d([(-.07,-.1),(-.075,.75),(0,.95),(.075,.75),(.07,-.1)],.05,stahl,.022,e);platte2d([(-.2,-.17),(-.22,-.08),(.22,-.08),(.2,-.17)],.09,gold,.02,e);rohr([(0,0,-.16),(0,0,-.4)],.035,rot,8,e,None,1);kugel((0,0,-.44),.06,gold,e)
def a():
    P=boden(8,2.75,pi/8);g=leer(T(0,-.0,.14,0,0,.6))
    # Bergfried hinter dem Kopf
    n=Netz();turm(n,0,1.15,.05,4.0,1.32,1.12,.27,.42);n.ob(stein,.03);drehk([(1.2,0),(1.0,4.0)],moer,32,0,g,T(0,1.15,.05));n2=Netz();R=ngon(12,1.32,0,0,1.15);n2.prisma(R,4.0,4.2);n2.prisma(ngon(12,1.22,0,0,1.15),3.85,4.0,1.08);zinnen(n2,ngon(12,1.2,0,0,1.15),4.2,.3,.32,.26,.5);bpy.context.scene.collection.objects[-2].parent=g;n2.ob(stein2,.03,2,True,g);leiste(R,4.06,.1,.12,gold,.02,g);lampen(ngon(12,1.4,0,0,1.15),4.02,licht,.05,.3,True,g)
    # Kopf
    f=Feld();f.e((0,.55,2.5),(1.12,1.2,.92),k=.2);f.k((0,.1,2.35),(0,-1.55,2.0),.78,.5,.35);f.b((0,-1.0,2.0),(1.1,1.9,.5),(.18,0,0),.15,.25);f.k((.3,-1.72,2.18),(.26,-1.95,2.12),.24,.17,.12)
    f.k((.22,-1.25,2.62),(.98,.05,3.12),.17,.27,.12);f.k((.98,.05,3.1),(1.25,.75,3.25),.27,.2,.15);f.k((.95,-.15,2.05),(1.12,.85,1.75),.33,.42,.2);f.k((.5,-1.6,1.86),(.95,-.1,1.9),.16,.24,.1);f.k((0,-1.6,2.5),(0,.2,3.35),.12,.24,.18)
    f.e((.74,-.62,2.56),(.24,.36,.17),(0,.1,-.55),.05,1);f.e((.29,-2.12,2.2),(.09,.12,.07),(0,0,.4),.04,1);f.b((0,-.75,1.25),(1.35,2.9,1.0),(.12,0,0),.2,.12,1)
    f.k((.92,.45,1.15),(.86,-.7,.55),.36,.3,.2);f.k((.86,-.7,.55),(.5,-1.95,.5),.3,.22,.15);f.k((.5,-1.95,.5),(0,-2.12,.55),.22,.22,.12);f.b((0,-.8,.14),(1.6,2.4,.3),(0,0,0),.08,.1);f.k((1.0,.55,1.7),(.95,.4,1.05),.36,.32,.15)
    for i,(y,z,r) in enumerate([(.1,1.05,.17),(-.5,.72,.15),(-1.1,.5,.13)]):f.k((1.1,y,z),(1.55-i*.08,y+.28,z-.02),r,.02,.1)
    o=f.netz((-1.9,-2.5,-.05),(1.9,2,3.8),.035,fels,par=g,glatt=False);q=o.modifiers.new('d','DECIMATE');q.ratio=.055;q=o.modifiers.new('b','BEVEL');q.width=.018;q.segments=1;q.angle_limit=.35;q.limit_method='ANGLE'
    # Augen, Maul, Zähne
    for k in(-1,1):
        kugel((k*.74,-.58,2.54),.235,auge_,g,(.8,1.3,.7));kugel((k*.755,-.86,2.6),.13,moer,g,(.25,.35,1))
        for i,(x,y,l) in enumerate([(.2,-2.0,.3),(.44,-1.78,.62),(.6,-1.38,.36),(.7,-1.02,.42),(.78,-.66,.34),(.86,-.3,.3)]):rohr([(k*x,y,1.78+i*.03),(k*x*1.02,y-.05,1.78-l*.55),(k*x*.97,y-.02,1.78-l)],lambda t:.115*(l/.45)**.5*(1-t*.93),knochen,10,g)
        for i,(x,y,l) in enumerate([(.24,-2.08,.3),(.52,-1.86,.5),(.66,-1.4,.34),(.76,-.98,.36),(.84,-.55,.32)]):rohr([(k*x,y,.6+i*.02),(k*x*1.03,y-.04,.62+l*.55),(k*x*.98,y,.62+l)],lambda t:.1*(1-t*.93),knochen,10,g)
        # Hörner mit Goldringen
        H=[(k*.8,.25,3.0),(k*1.4,.3,3.2),(k*1.98,.1,3.65),(k*2.2,-.15,4.35),(k*1.98,-.25,5.05)];rohr(H,lambda t:(.36*(1-t)**.75+.012)*(1+.045*sin(t*62)),knochen,18,g,None,16)
        for t0 in(.12,.42):
            c=[V(p) for p in H];i=int(t0*4);p=c[i].lerp(c[i+1],t0*4-i);d=(c[i+1]-c[i]).normalized();torus(.34*(1-t0)**.8+.02,.055,gold,g,Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4())
        for i,(p,q2) in enumerate([((1.0,.15,3.15),(1.45,.2,3.45)),((1.15,.75,2.3),(1.75,1.05,2.5)),((1.12,.8,1.85),(1.65,1.2,1.85))]):rohr([(k*p[0],p[1],p[2]),(k*q2[0],q2[1],q2[2])],lambda t:.16*(1-t)+.01,horn,8,g,None,1)
        # Flügelmauern
        spi=[(k*3.35,2.2,5.6),(k*3.75,2.0,4.15),(k*3.3,1.8,2.7)];rohr([(k*1.0,1.6,2.0),(k*1.8,1.95,3.4),(k*2.35,2.1,4.6)],lambda t:.24-.08*t,horn,10,g);kn=(k*2.35,2.1,4.6)
        for s in spi:m=V(kn).lerp(V(s),.5)+V((k*.12,0,.16));rohr([kn,m,s],lambda t:.12*(1-t)+.012,horn,8,g)
        kugel(kn,.2,gold,g);rohr([kn,(k*2.25,1.95,5.1)],lambda t:.09*(1-t)+.01,knochen,8,g,None,1);L=[spi[0],spi[1],spi[2],(k*1.05,1.45,1.6)]
        for A,B in zip(L,L[1:]):
            v=[];N_=9
            for i in range(N_+1):
                for j in range(N_+1):
                    u,t=i/N_,j/N_;m=V(A).lerp(V(B),t);l=u*(1-.24*sin(t*pi));p=V(kn).lerp(m,l);p.y+=.18*sin(t*pi)*u;p.z+=.16*sin(l*pi)*(1-t)*.6;v.append(p)
            x=Netz().add(v,[(i*(N_+1)+j,(i+1)*(N_+1)+j,(i+1)*(N_+1)+j+1,i*(N_+1)+j+1) for i in range(N_) for j in range(N_)]).ob(rot,0,2,True,g);x.modifiers.new('s','SOLIDIFY').thickness=.03
    # Glut im Maul, Tor
    Netz().box((0,-.45,.4),(1.05,2.6,.05)).ob(lava,.01,2,True,g);kugel((0,.35,1.15),.75,lava,g,(1,.35,.85));punktlicht((0,-1.0,1.2),90,'#ff6a1a',.2,g);kristall((0,-.0,.0),.01,.01,lava,g);
    for i in range(7):Netz().box((-.6+i*.2,-.05,1.1),(.06,.06,1.7)).ob(dstahl,.012,2,True,g)
    for z in(.7,1.15,1.6):Netz().box((0,-.05,z),(1.4,.07,.06)).ob(dstahl,.012,2,True,g)
    # Stirnwappen, Feuer auf dem Turm
    kristall((0,-.62,3.0),.17,.42,lava,g,(-.6,0,0),6,.4);torus(.2,.04,gold,g,T(0,-.6,3.06,-.6,0,0),24);
    drehk([(.35,4.2),(.3,4.45),(.62,4.75),(.68,4.95),(.55,4.95),(.4,4.8)],goldd,24,.02,g,T(0,1.15,0));flamme((0,1.15,4.85),2.7,g)
    for i in range(5):rohr([(0,.35-i*.02+i*.0,3.35),(0,.5,3.75)],lambda t:.14*(1-t)+.01,horn,6,g,None,1) if i==0 else 0
    for k in(-1,1):
        x,y=k*1.75,-1.62;n=Netz();n.box((x,y,.35),(.5,.5,.7),None,(1,1,1),0,.8);n.ob(stein2,.04,2,True,g);Netz().box((x,y,.73),(.5,.5,.08)).ob(gold,.02,2,True,g);schale((x,y,1.05),1.25,g)
    # Ringmauer hinten mit zwei Ecktürmen
    n=Netz();n2=Netz();A=[pi/2+q for q in(-1.62,-1.08,-.54,0,.54,1.08,1.62)];A=[q+.6 for q in A];Q=[(2.4*cos(t),2.4*sin(t)) for t in A]
    for p,q in zip(Q[1:],Q):mauer(n,q,p,.16,1.15,.3,.27,.42)
    zinnen(n2,Q,1.36,.26,.28,.3,.42,False);n.ob(stein,.03);n2.ob(stein2,.03);k=Netz()
    for p,q in zip(Q,Q[1:]):m=V(p).lerp(V(q),.5)*.965;k.box((0,0,.72),((V(p)-V(q)).length,.2,1.1),T(m.x,m.y,0,0,0,math.atan2(q[1]-p[1],q[0]-p[0])))
    k.ob(moer,0)
    for x,y in(Q[0],Q[-1]):
        n=Netz();turm(n,x,y,.14,1.9,.5,.42,.26,.34);n.ob(stein,.03);drehk([(.4,.1),(.34,2.05)],moer,20,0,None,T(x,y));n=Netz();n.prisma(ngon(8,.56,0,x,y),2.0,2.16);zinnen(n,ngon(8,.48,0,x,y),2.16,.2,.22,.18,.36);n.ob(stein2,.025);leiste(ngon(8,.56,0,x,y),2.03,.08,.08,gold,.02);schale((x,y,2.5),1.3)
    for x,y in(Q[0],Q[-1]):e=leer(T(x,y,0,0,0,pi/4));fahne((0,-.56,1.95),.46,.85,rot,e);schwerter(e,T(0,-.62,1.55),.36)
    for k in(-1,1):# Goldplatten auf Nase und Braue
        for i in range(3):kristall((k*.0,-1.62+i*.36,2.48+i*.2),.13-.0*i,.2+.05*i,gold,g,(.5,0,0),4,.35) if k>0 else 0
    return dict(ziel=(0,0,2.5),breite=8.4)
def b():
    P=boden(6,2.95,-pi/4+pi/6);g=leer();ro=-pi/4+pi/6
    H0,H1=.14,1.75;A=ngon(6,2.35,ro);B=ngon(6,2.0,ro);k=Netz();k.prisma(A,H0,H1,2.0/2.35);k.ob(dstahl,.03)
    sf=[-pi/4+i*pi/3 for i in range(6)]
    for i,wi in enumerate(sf):# Seiten: gerahmte Panzerplatten
        M=T(0,0,0,0,0,wi+pi/2)@T(0,-2.03,H0)@T(0,0,0,-.186,0,0)
        e=leer(M);br=2.2
        if i==0:continue
        for u in(-.52,.52):
            platte2d([(u-.45,.12),(u-.45,1.2),(u-.3,1.42),(u+.3,1.42),(u+.45,1.2),(u+.45,.12)],.16,rotm,.035,e);platte2d([(u-.3,.3),(u-.3,1.05),(u-.2,1.2),(u+.2,1.2),(u+.3,1.05),(u+.3,.3)],.24,stahl if i%2 else dstahl,.03,e)
            for x,z in((-.38,.2),(.38,.2),(-.38,1.1),(.38,1.1)):kugel((u+x,-.09,z),.04,gold,e)
        for z in(.02,1.5):Netz().box((0,-.03,z+.03),(2.25-.1*z,.22,.13)).ob(gold,.025,2,True,e)
        if i in(1,5):# Geschützpforten
            for u in(-.52,.52):
                torus(.21,.05,gold,e,T(u,-.13,.72,pi/2,0,0),28);drehk([(.17,0),(.15,.35),(.14,.6),(.19,.63),(.19,.76),(.11,.76),(.1,.5)],stahl,24,.012,e,T(u,-.05,.72,pi/2,0,0));kugel((u,-.62,.72),.095,blau,e,(1,.4,1));torus(.155,.022,blauf,e,T(u,-.33,.72,pi/2,0,0),24)
    for i,(x,y) in enumerate(A):# Eckpfeiler
        a_=ro+i*pi/3;n=Netz();p=ngon(6,.36,a_,x*.97,y*.97);n.prisma(p,.1,1.95,.86,(1,1,1),None,(x*.97,y*.97));n.ob(stahl,.04);leiste(ngon(6,.35,a_,x*.97,y*.97),.35,.1,.08,gold);leiste(ngon(6,.32,a_,x*.97,y*.97),1.5,.1,.08,gold);n=Netz();n.prisma(ngon(6,.4,a_,x*.97,y*.97),1.93,2.07);n.ob(gold,.03);kristall((x*.97,y*.97,2.05),.17,.6,blau,None,(0,0,a_),6,.4)
        for u in(-.0,):M=T(x*.97,y*.97,0,0,0,a_+pi/2);e=leer(M);Netz().box((0,-.33,.95),(.12,.05,.75)).ob(blauf,.01,1,True,e)
    # Deck, Lichterkette, Zahnkranz
    n=Netz();n.prisma(ngon(6,2.12,ro),H1,H1+.14);n.ob(dstahl,.03);leiste(ngon(6,2.12,ro),H1+.02,.1,.12,gold);lampen(ngon(6,2.22,ro),H1-.06,licht,.055,.26)
    n=Netz();n.prisma(ngon(48,1.5),1.88,2.12)
    for i in range(24):a_=i*pi/12;n.box((1.58,0,2.0),(.24,.2,.22),T(rz=a_),(1,1,1),0,1)
    n.ob(goldd,.02);drehk([(1.42,2.1),(1.42,2.18)],blauf,48,0);drehk([(1.36,2.1),(1.36,2.3)],dstahl,48,.03)
    # Drehturm
    t=leer(T(0,0,0,0,0,.2));
    drehk([(1.38,2.24),(1.5,2.36),(1.5,2.75),(1.3,3.15),(.8,3.42),(.55,3.45)],rotm,12,.05,t,T(rz=pi/12),True);leiste(ngon(12,1.5,pi/12),2.4,.12,.1,gold,.02,t);leiste(ngon(12,1.44,pi/12),2.76,.09,.12,gold,.02,t)
    for i in range(12):# Rippen
        a_=i*pi/6+pi/12;rohr([(1.47*cos(a_),1.47*sin(a_),2.8),(1.32*cos(a_),1.32*sin(a_),3.17),(.82*cos(a_),.82*sin(a_),3.44)],.045,gold,6,t,None,1)
    for i in(2,3,4,5,6):a_=i*pi/6-pi/12*0;Netz().box((1.44,0,2.6),(.1,.36,.16),T(rz=a_)).ob(blauf,.01,1,True,t)
    # Geschützblock und Doppelrohr nach -y
    e=leer(T(0,-.5,3.0,-.5,0,0),t);Netz().box((0,-.35,0),(1.9,1.0,.95),None,(1,1,1),0,.86).ob(stahl,.09,3,True,e);Netz().box((0,-.62,.0),(1.98,.16,1.02)).ob(gold,.03,2,True,e);Netz().box((0,-.4,.52),(1.1,.7,.14)).ob(rotm,.04,2,True,e)
    for k_ in(-1,1):
        q=leer(T(k_*.48,-.7,0,pi/2,0,0),e);drehk([(.42,0),(.42,.4),(.33,.5),(.31,1.1),(.29,2.0),(.4,2.08),(.42,2.5),(.36,2.6),(.25,2.6),(.24,2.2)],stahl,32,.02,q);[drehk([(r,z),(r+.035,z+.02),(r+.035,z+h),(r,z+h+.02)],gold,32,0,q,deckel=False) for r,z,h in((.4,.12,.12),(.31,.62,.07),(.38,2.12,.07),(.4,2.4,.07))];[torus(.325-.01*i,.032,blauf,q,T(0,0,.85+i*.2),36) for i in range(6)];drehk([(1e-4,2.4),(.245,2.4)],blau,24,0,q);kugel((0,0,2.4),.15,leucht('#bff0ff',3),q)
        for i in range(4):Netz().box((.4,0,2.3),(.12,.12,.16),T(rz=i*pi/2+pi/4)).ob(dstahl,.02,2,True,q)
    kugel((0,-.72,.32),.17,blau,e);torus(.19,.05,gold,e,T(0,-.72,.32,pi/2,0,0),24)
    platte2d([(-.95,-.3),(-1.3,.05),(-1.25,.85),(-.8,1.15),(-.75,.2)],.14,rotm,.04,e,T(0,-.55,-.05));platte2d([(.95,-.3),(1.3,.05),(1.25,.85),(.8,1.15),(.75,.2)],.14,rotm,.04,e,T(0,-.55,-.05))
    # Wappen auf dem Dach: gekreuzte Klingen
    drehk([(.5,3.42),(.42,3.6),(.3,3.66)],gold,24,.02,t);s_=leer(T(0,.35,3.95,0,0,.265),t)
    schwerter(t,T(0,.32,4.4,0,0,.585),1.75);platte2d([(-.42,.42),(0,.52),(.42,.42),(.4,-.1),(0,-.55),(-.4,-.1)],.16,gold,.03,t,T(0,.24,4.45,0,0,.585,1.35));platte2d([(-.33,.34),(0,.42),(.33,.34),(.31,-.08),(0,-.43),(-.31,-.08)],.24,rot,.03,t,T(0,.24,4.45,0,0,.585,1.35));kristall((.1,.09,4.22),.15,.5,blau,t,(0,0,0),6,.5)
    # Schornsteine hinten
    for x,y,h in((-.75,.85,4.5),(.85,.75,4.1)):drehk([(.26,2.9),(.2,h-.2),(.27,h-.12),(.27,h),(.18,h),(.16,h-.3)],dstahl,20,.02,t,T(x,y));torus(.23,.03,gold,t,T(x,y,h-.45),24);drehk([(1e-4,h-.06),(.17,h-.06)],lava,20,0,t,T(x,y))
    # Tor
    e=leer(T(0,0,0,0,0,sf[0]+pi/2)@T(0,-2.1,H0));bo=[(-.62,0),(-.62,.85)]+[(.62*cos(q),.85+.5*sin(q)) for q in(pi*.85,pi*.7,pi*.5,pi*.3,pi*.15)]+[(.62,.85),(.62,0)]
    platte2d([(x*1.3,z*1.13) for x,z in bo],.5,gold,.05,e);platte2d(bo,.6,dstahl,.03,e);
    for k_ in(-1,1):platte2d([(k_*.04,.05),(k_*.54,.05),(k_*.54,.85),(k_*.4,1.12),(k_*.04,1.25)],.66,rotm,.03,e);[kugel((k_*x,-.33,z),.035,gold,e) for x in(.12,.46) for z in(.15,.5,.85)]
    Netz().box((0,-.33,.62),(.03,.03,1.15)).ob(blau,.005,1,True,e);torus(.2,.04,gold,e,T(0,-.35,.62,pi/2,0,0),28);kugel((0,-.34,.62),.13,blau,e,(1,.4,1));n=Netz();[n.box((0,-.45-.2*i,.1-.07*i),(1.5+.12*i,.24,.14)) for i in range(2)];n.ob(sockel,.03,2,True,e)
    for k_ in(-1,1):schale((k_*1.02,-.35,.95),1.1,e);drehk([(.13,0),(.08,.1),(.07,.65)],goldd,16,.01,e,T(k_*1.02,-.35));Netz().box((k_*.98,.0,.72),(.3,.36,1.45),None,(1,1,1),0,.9).ob(stahl,.04,2,True,e)
    L=[(0,0,0),(.3,0,0),(.6,0,0),(.15,.26,0),(.45,.26,0),(.15,.09,.25),(.45,.09,.25),(.3,.17,.49)];kugeln([(1.0+x*.95,-2.95-y*.9+.15,.16+z) for x,y,z in L],.15,dstahl,None,20)
    return dict(ziel=(-.1,.1,2.35),breite=7.0)
def c():
    P=boden(12,2.85,pi/12);cam=-pi/4
    # Ringmauer mit Tor zur Kamera
    tor=lambda a_,z:abs((a_-cam+pi)%(2*pi)-pi)<.2 and z<1.0
    n=Netz();turm(n,0,0,.14,1.15,2.45,2.36,.27,.42,.26,oeffn=tor);n.ob(stein,.03);k=Netz();N_=60
    for i in range(N_):
        a_=cam+(i+.5)*2*pi/N_
        if abs((a_-cam+pi)%(2*pi)-pi)>.2:k.box((2.28,0,.7),(.2,.26,1.1),T(rz=a_))
    k.ob(moer,0);n=Netz();R=ngon(24,2.44,cam+pi/24);zinnen(n,R,1.3,.26,.27,.26,.42);n.ob(stein2,.03);leiste(R,1.14,.09,.1,gold);lampen(ngon(24,2.52,cam),1.1,licht,.05,.32)
    # Felskern mit Rissen, Bergfriedring
    f=Feld();f.k((0,0,.0),(0,0,1.2),1.6,.75,.2,0,0)
    for i in range(20):a_=i*2.4;r=.45+1.05*((i*7)%20)/20;h=2.75-r*1.25+rnd.uniform(-.3,.45);f.b((r*cos(a_),r*sin(a_),h/2),(.5,.42,h),(sin(a_)*.2+rnd.uniform(-.1,.1),-cos(a_)*.2+rnd.uniform(-.1,.1),a_),.02,.02,0,0)
    o=f.netz((-2.2,-2.2,.0),(2.2,2.2,3.4),.04,fels,glatt=False);q=o.modifiers.new('d','DECIMATE');q.ratio=.05;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=1;q.limit_method='ANGLE';q.angle_limit=.4
    # Risse: Wege auf der Oberfläche
    def auf(p):
        p=V(p)
        for _ in range(12):
            d=f.an([p])[0];e_=.01;G=f.an([p+V((e_,0,0)),p-V((e_,0,0)),p+V((0,e_,0)),p-V((0,e_,0)),p+V((0,0,e_)),p-V((0,0,e_))]);nn=V((G[0]-G[1],G[2]-G[3],G[4]-G[5]));nn=nn.normalized() if nn.length>1e-6 else V((0,0,1));p=p-nn*d*.8
        return p
    def riss(a_,r,w,n_,ast=1):
        L=[]
        for j in range(n_):a_+=rnd.uniform(-.24,.24)*(.5/max(.5,r)+.4);r+=rnd.uniform(.07,.17);L.append(auf((r*cos(a_),r*sin(a_),2.9-r*1.3)));(riss(a_,r,w*.6,5,0) if ast and j in(3,6) else 0)
        rohr(L,lambda t:w*(1-t)+.006,blau,5,None,None,1)
    for i in range(7):riss(cam+(i-3)*.62,.42,.04,10)
    # Riesenschwert, Klinge zur Kamera
    s=leer(T(0,0,1.95,-.05,.07,cam+pi/2+.25,(1.18,1.1,1.0)));kl=[(-.52,-.3),(-.52,2.35),(-.36,2.75),(.36,2.75),(.52,2.35),(.52,-.3)]
    v=[];Z=[(-.4,.5),(1.4,.5),(2.35,.53),(2.75,.4)]
    for z,b_ in Z:v+=[(-b_,0,z),(-b_*.55,-.2,z),(b_*.55,-.2,z),(b_,0,z),(b_*.55,.2,z),(-b_*.55,.2,z)]
    Netz().add(v,[tuple(range(5,-1,-1)),tuple(range(18,24))]+[(i*6+j,i*6+(j+1)%6,i*6+6+(j+1)%6,i*6+6+j) for i in range(3) for j in range(6)]).ob(klinge,.015,2,True,s)
    for y in(-.2,.2):Netz().box((0,y,1.25),(.13,.05,2.6)).ob(blauf,.01,1,True,s)
    for i in range(6):# Runen
        z=.35+i*.36
        for u in(-1,1):platte2d([(u*.13,z),(u*.13,z+.05),(u*.33,z+.16),(u*.33,z+.09)] if i%2 else [(u*.14,z+.12),(u*.3,z),(u*.3,z+.05),(u*.14,z+.18)],.42,blauf,.004,s)
    # Parier: Schwingen
    for k_ in(-1,1):
        rohr([(0,0,2.95),(k_*.6,0,2.98),(k_*1.15,0,3.2),(k_*1.5,0,3.62)],lambda t:.24*(1-t)**.6+.02,gold,12,s,None,8,True,.8)
        for i in range(4):x=.42+i*.27;platte2d([(k_*x,2.95+i*.05),(k_*(x+.2),2.9+i*.07),(k_*(x+.42),2.45+i*.16),(k_*(x+.16),2.62+i*.12)],.14,goldd if i%2 else gold,.025,s)
    Netz().box((0,0,2.95),(.62,.5,.55),None,(1,1,1),0,.8).ob(gold,.07,3,True,s)
    for y in(-1,1):kugel((0,y*.25,2.97),.19,blau,s,(1,.6,1.2));torus(.21,.045,goldd,s,T(0,y*.27,2.97,pi/2,0,0),28)
    rohr([(0,0,3.2),(0,0,4.15)],lambda t:.13+.012*sin(t*60),dach,16,s,None,24);[torus(.15,.035,gold,s,T(0,0,z),24) for z in(3.28,3.72,4.12)];kristall((0,0,4.12),.2,.62,blau,s,(0,0,0),6,.45);[rohr([(.13*cos(i*pi/2),.13*sin(i*pi/2),4.1),(.27*cos(i*pi/2),.27*sin(i*pi/2),4.35),(.12*cos(i*pi/2),.12*sin(i*pi/2),4.62)],lambda t:.045*(1-t*.6),gold,8,s) for i in range(4)]
    # schwebende Runensteine und Energiering
    e=leer(T(0,0,3.05,.16,-.1,0));torus(1.28,.028,blauf,e,None,90);torus(1.42,.014,blauf,e,T(0,0,.05,.05,.04,0),90)
    for i in range(9):
        a_=cam+i*2*pi/9+.35;q=leer(T(1.34*cos(a_),1.28*sin(a_),.12*sin(i*2.1),0,0,a_+pi/2),e);Netz().box((0,0,0),(.36,.2,.52),T(0,0,0,0,rnd.uniform(-.2,.2),0),(1.2,1.2,1.2),.03,.8).ob(stein2,.03,2,True,q);platte2d([(0,-.1),(-.06,0),(0,.1),(.06,0)],.2,blauf,.004,q)
    # Torhaus
    e=leer(T(0,0,.14,0,0,cam+pi/2)@T(0,-2.45,0));n=Netz()
    for k_ in(-1,1):turm(n,k_*.72,0,0,1.75,.4,.35,.25,.3,.16);drehk([(.33,0),(.28,1.8)],moer,16,0,e,T(k_*.72,0))
    n.ob(stein,.028,2,True,e)
    for k_ in(-1,1):n=Netz();n.prisma(ngon(8,.47,pi/8,k_*.72,0),1.72,1.86);n.ob(stein2,.02,2,True,e);leiste(ngon(8,.47,pi/8,k_*.72,0),1.75,.07,.07,gold,.015,e);drehk([(.43,1.86),(.3,2.12),(.06,2.55),(1e-4,2.62)],dach,8,.02,e,T(k_*.72,0,0,0,0,pi/8),True,True);kugel((k_*.72,0,2.62),.08,gold,e);Netz().box((k_*.72,-.37,1.15),(.13,.08,.32)).ob(licht,.01,1,True,e)
    bo=[(-.4,0),(-.4,.6),(-.28,.86),(0,1.0),(.28,.86),(.4,.6),(.4,0)];platte2d([(-.55,0),(-.55,.7),(-.36,1.02),(0,1.2),(.36,1.02),(.55,.7),(.55,0)],.5,gold,.03,e);platte2d(bo,.54,moer,.01,e);n=Netz();[n.box((-.32+.16*i,-.29,.45),(.05,.05,.95 if 0<i<4 else .8)) for i in range(5)];[n.box((0,-.29,z),(.78,.05,.05)) for z in(.2,.45,.7)];n.ob(dstahl,.01,2,True,e);kugel((0,.05,.35),.3,blau,e,(1,.3,1.1)) if 0 else None
    Netz().box((0,0,1.35),(.9,.5,.3)).ob(stein2,.03,2,True,e);schwerter(e,T(0,-.32,1.5),.8);n=Netz();[n.box((0,-.38-.17*i,.02-.05*i),(1.0+.14*i,.22,.12)) for i in range(2)];n.ob(sockel,.03,2,True,e)
    # vier Wachttürme mit eingesteckten Klingen
    for d_ in(1.15,-1.15,2.15,-2.15):
        a_=cam+d_;x,y=2.42*cos(a_),2.42*sin(a_);n=Netz();turm(n,x,y,.1,1.6,.46,.4,.26,.32,.16);n.ob(stein,.028);drehk([(.4,.1),(.34,1.7)],moer,16,0,None,T(x,y));n=Netz();n.prisma(ngon(8,.54,a_,x,y),1.68,1.84);zinnen(n,ngon(8,.46,a_,x,y),1.84,.18,.2,.16,.35);n.ob(stein2,.02);leiste(ngon(8,.54,a_,x,y),1.71,.08,.08,gold)
        q=leer(T(x,y,1.8,rnd.uniform(-.06,.06),0,cam+pi/2));platte2d([(-.13,-.1),(-.13,1.0),(.13,1.0),(.13,-.1)],.07,klinge,.03,q);Netz().box((0,0,.5),(.04,.1,.9)).ob(blauf,.005,1,True,q);platte2d([(-.42,1.12),(-.3,.98),(.3,.98),(.42,1.12),(.3,1.1),(-.3,1.1)],.12,gold,.02,q);rohr([(0,0,1.08),(0,0,1.42)],.05,dach,8,q,None,1);kugel((0,0,1.46),.08,gold,q)
    return dict(ziel=(0,0,2.95),breite=7.4)
E={'a':a,'b':b,'c':c}
if __name__=='__main__':
    kw=E[w]();_st.ob(sockel,.02);wiese(12,2.75);import time;t=time.time();szene(W=W,H=W*5//4,proben=PR,aus=f'f_{w}.png',**kw);print(round(time.time()-t),'s')
