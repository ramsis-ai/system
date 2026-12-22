# Kriegsfestung: drei Entwürfe. python fest.py a|b|c|d|e [Proben] [Breite]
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

def holo(c,st=1.5,al=.35):# Hologramm: Kanten hell, Fläche durchscheinend
    m=leucht(c,st);n=m.node_tree;e=n.nodes['Emission'];o=n.nodes['Material Output'];t=n.nodes.new('ShaderNodeBsdfTransparent');x=n.nodes.new('ShaderNodeMixShader');lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.45;r=n.nodes.new('ShaderNodeMapRange');r.inputs[3].default_value=al;n.links.new(lw.outputs['Facing'],r.inputs[0]);n.links.new(r.outputs[0],x.inputs[0]);n.links.new(t.outputs[0],x.inputs[1]);n.links.new(e.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0]);return m
def auto(M,farbe,par=None,s=1.0):# fliegendes Auto, fährt nach +x
    e=leer(M@T(s=s),par);k=mat(farbe,.35,.22,0,5,.4,'#ffffff',.3,'#05060c',0,coat=.6)
    platte2d([(-.4,.02),(-.44,.1),(-.3,.15),(.02,.16),(.3,.11),(.46,.05),(.42,0),(-.36,-.02)],.36,k,.035,e,None,3);platte2d([(-.24,.14),(-.12,.26),(.06,.265),(.22,.13)],.27,glas,.04,e,None,3)
    for q in(-1,1):
        platte2d([(-.42,.08),(-.52,.27),(-.38,.27),(-.22,.12)],.035,k,.012,e,T(0,q*.17,0));Netz().box((-.43,q*.11,.09),(.03,.1,.035)).ob(rosa,.006,1,True,e);Netz().box((.42,q*.11,.05),(.05,.09,.03)).ob(leucht('#eafcff',2.6),.006,1,True,e)
        for x in(-.25,.24):drehk([(.1,-.05),(.115,0),(.1,.05)],dstahl,20,.01,e,T(x,q*.2,-.01));drehk([(1e-4,-.055),(.085,-.055)],blau,20,0,e,T(x,q*.2,-.01));torus(.1,.014,blauf,e,T(x,q*.2,-.045),24,6)
    return e
def fenster(cx,cy,ecken,ro,z0,z1,r0,r1,sp,ze,dichte=.75):# leuchtende Fenster auf Turmflächen
    N=[Netz(),Netz(),Netz(),Netz()]
    for i in range(ecken):
        w0=ro+(i+.5)*2*pi/ecken;ap=cos(pi/ecken)
        for j in range(ze):
            z=z0+(z1-z0)*(j+.5)/ze;r=r0+(r1-r0)*(j+.5)/ze;br=2*r*sin(pi/ecken)*.8
            for k_ in range(sp):
                c_=0 if rnd.random()<.45 else 1 if rnd.random()<.5 else 2
                if rnd.random()>dichte+.1:c_=3
                N[c_].box((r*ap,(k_-(sp-1)/2)*br/sp,z),(.05,br/sp*.62,(z1-z0)/ze*.55),T(cx,cy,0,0,0,w0))
    for n_,m in zip(N,(blauf,licht,rosa,moer)):n_.ob(m,.006,1)
def d():# Zeitalter 4: Neonstadt
    global glas,rosa;glas=mat('#0b1a3a',.4,.06,0,5,0,None,0,coat=1);rosa=leucht('#ff1fa8',2.0,'#ff7ad0');weiss=mat('#e3e9f7',.25,.3,.04,8,.4,'#ffffff',.55,'#1a2240',.04,coat=.3);nacht=mat('#1d2750',.5,.28,.05,6,.7,'#7f9cff',.6,'#03040c',.08)
    ro=-pi/4+pi/6;cam=-pi/4;Pg=ngon(6,3.0,ro);Netz().prisma(Pg,-.02,.14).ob(nacht,.04);leiste(ngon(6,2.94,ro),.1,.06,.06,blauf,.01);Netz().prisma(ngon(6,2.75,ro),.1,.19).ob(dstahl,.02)
    for i in range(6):# Leuchtlinien im Boden
        a_=ro+i*pi/3;rohr([(2.1*cos(a_),2.1*sin(a_),.2),(2.8*cos(a_),2.8*sin(a_),.2)],.022,rosa,6,None,None,1)
    Netz().prisma(ngon(6,2.3,ro),.14,1.25,.9).ob(weiss,.05);leiste(ngon(6,2.24,ro),.52,.13,.07,blauf,.01);leiste(ngon(6,2.3,ro),.18,.14,.12,nacht,.02);leiste(ngon(6,2.13,ro),1.17,.12,.12,gold,.02)
    for i in range(6):
        w0=cam+i*pi/3
        if i:
            for u in(-.62,0,.62):platte2d([(u-.24,.75),(u-.24,1.0),(u-.14,1.08),(u+.24,1.08),(u+.24,.83),(u+.14,.75)],.1,nacht,.015,leer(T(0,0,0,0,0,w0+pi/2)@T(0,-1.87,0,-.17,0,0)))
        x,y=2.12*cos(ro+i*pi/3),2.12*sin(ro+i*pi/3);e=leer(T(x,y,.12,0,0,ro+i*pi/3));platte2d([(-.28,0),(.3,0),(.42,.7),(.3,1.9),(.12,2.25),(.02,1.6),(-.2,1.1)],.24,weiss,.04,e);platte2d([(.33,.15),(.445,.7),(.33,1.85),(.16,2.2),(.24,1.75),(.33,.72)],.29,rosa if i%2 else blauf,.01,e);Netz().box((.0,0,.55),(.42,.3,.08)).ob(gold,.015,2,True,e)
    # Tor mit Kraftfeld
    e=leer(T(0,0,.14,0,0,cam+pi/2)@T(0,-2.02,0));platte2d([(-.78,0),(-.88,.55),(-.5,1.22),(.5,1.22),(.88,.55),(.78,0)],.42,nacht,.05,e);platte2d([(-.6,0),(-.68,.52),(-.38,1.02),(.38,1.02),(.68,.52),(.6,0)],.5,gold,.03,e);platte2d([(-.52,.02),(-.59,.5),(-.33,.94),(.33,.94),(.59,.5),(.52,.02)],.54,blauf,.01,e);schwerter(e,T(0,-.31,.52),.52);Netz().box((0,-.4,.0),(1.2,.6,.09)).ob(weiss,.02,2,True,e)
    # Haupttürme
    def tu(cx,cy,n_,r,z0,h,ta,m,sp,ze,rot_):
        Netz().prisma(ngon(n_,r,rot_,cx,cy),z0,z0+h,ta,(1,1,1),None,(cx,cy)).ob(m,.05);fenster(cx,cy,n_,rot_,z0+.15,z0+h-.15,r,r*ta,sp,ze);leiste(ngon(n_,r*ta+.03,rot_,cx,cy),z0+h-.05,.1,.1,gold,.02)
    tu(0,.0,6,1.42,1.2,1.75,.84,nacht,5,6,ro);tu(0,0,6,.92,2.95,1.35,.8,glas,4,5,ro);Netz().prisma(ngon(6,1.3,ro),2.92,3.04).ob(weiss,.03);leiste(ngon(6,1.33,ro),2.95,.06,.05,rosa,.008)
    for x,y,h,r in((-1.25,.75,2.6,.42),(.75,1.25,2.0,.42),(-.75,1.5,1.5,.4)):tu(x,y,4,r,1.1,h,.86,weiss if x<-1 else nacht,3,int(h*4),pi/8);rohr([(x,y,1.1+h),(x,y,1.75+h)],.022,stahl,6,None,None,1);kugel((x,y,1.78+h),.055,rosa)
    # Sender und Hologramm-Schwert
    drehk([(.7,4.3),(.62,4.42),(.35,4.5),(.42,4.66),(.3,4.7)],weiss,32,.02);torus(.42,.04,blauf,None,T(0,0,4.66),40);drehk([(1e-4,4.71),(.3,4.71)],blau,24,0);ho=holo('#28b4ff',1.9,.3);hr=holo('#ff3cc0',1.9,.4);drehk([(.28,4.72),(.85,5.35)],holo('#28b4ff',.9,.06),40,0,None,None,True,False,False)
    q=leer(T(0,0,5.0,0,0,cam+pi/2+.2));platte2d([(-.24,.55),(-.27,1.75),(0,2.3),(.27,1.75),(.24,.55)],.12,ho,.02,q);platte2d([(-.06,.6),(-.06,1.8),(0,1.95),(.06,1.8),(.06,.6)],.17,blau,.01,q);platte2d([(-.8,.62),(-.55,.42),(.55,.42),(.8,.62),(.5,.56),(-.5,.56)],.16,hr,.02,q);platte2d([(-.06,.02),(-.06,.42),(.06,.42),(.06,.02)],.12,hr,.01,q);kugel((0,0,-.02),.1,hr,q)
    for z,R_ in((5.35,.88),(6.35,.62)):torus(R_,.016,rosa if z>6 else blauf,None,T(0,0,z,.1,.12,0),60,6)
    # Landeplatz mit Auto
    lx,ly=2.55,.62;drehk([(.35,.9),(.72,1.35),(.78,1.42),(.78,1.5),(.0001,1.5)],nacht,6,.03,None,T(lx,ly,0));torus(.62,.028,rosa,None,T(lx,ly,1.51),6*8,6);rohr([(1.6,.3,.9),(2.3,.55,1.15)],.12,stahl,8,None,None,1);rohr([(lx,ly,.15),(lx,ly,1.0)],.09,stahl,8,None,None,1);auto(T(lx,ly,1.6,0,0,-.95),'#ffb01f',None,1.15)
    # Schienengeschütze
    for x,y,a_ in((-.35,-2.0,-1.75),(-1.75,-1.35,-2.3)):
        e=leer(T(x*.95,y*.95,1.3,0,0,a_));drehk([(.3,0),(.26,.14),(.16,.2)],nacht,20,.02,e);w=leer(T(0,0,.28,0,-.3,0),e);Netz().box((.05,0,0),(.42,.34,.24)).ob(weiss,.05,3,True,w)
        for q in(-1,1):Netz().box((.62,q*.09,.0),(.95,.07,.14)).ob(stahl,.015,2,True,w)
        Netz().box((.62,0,0),(.9,.07,.05)).ob(rosa,.01,1,True,w)
    # Fahrspur in der Luft mit Autos und Lichtspuren
    sp=leer(T(0,0,3.35,.1,.06,0));Rb=2.75
    for r_,m in((Rb-.3,blauf),(Rb+.3,blauf)):torus(r_,.018,m,sp,None,140,6)
    torus(Rb,.3,holo('#1f7dff',.35,.05),sp,Matrix.Diagonal((1,1,.04,1)),140,8)
    for i,(a_,c_) in enumerate([(-2.75,'#e8213c'),(-1.55,'#18b7c9'),(-.55,'#f3f6ff'),(.55,'#8a3cf0'),(2.0,'#ff7a18')]):
        auto(T(Rb*cos(a_),Rb*sin(a_),.12,0,0,a_+pi/2),c_,sp,1.2);rohr([(Rb*cos(a_-.17-t*.09),Rb*sin(a_-.17-t*.09),.16) for t in range(7)],lambda t:.045*(1-t)+.004,rosa,6,sp)
    for p,q,c_ in(((-1.9,-3.0,1.1),-.35,'#ffd21f'),((3.3,-.9,.75),1.9,'#19c26b')):
        M=T(*p,0,-.12,q);auto(M,c_,None,1.3);rohr([M@V((-.62-t*.22,.0,.1-t*.02)) for t in range(6)],lambda t:.05*(1-t)+.004,rosa,6)
    return dict(ziel=(0,0,3.05),breite=8.5,sonne=3.0,himmel=.5,hc=('#6f7dff','#ffb7d8'),sr=(-.75,-.6,.9),rand=2.2)
def e():# Zeitalter 1: Wildnis
    global holz;leder=mat('#b5834f',0,.8,.5,5,.35,'#f0cf9c',.6,'#2a1405',.22);roh=mat('#8a5a30',0,.75,.7,7,.6,'#dba66a',.8,'#1a0c04',.25);spitze=mat('#e2bd86',0,.7,.4,9,.3,'#fff0cf',.4,'#5a3410',.15);seil=mat('#c9a86a',0,.9,.5,20,.2,'#fff0c0',.6,'#3a2408',.1);erde=mat('#8a6440',0,.95,.6,3,.2,'#c49a6a',.5,'#2a1808',.22);cam=-pi/4
    n=Netz();P=[(q*cos(i*2*pi/26),q*sin(i*2*pi/26)) for i in range(26) for q in[2.85+rnd.uniform(-.12,.15)]];n.prisma(P,-.02,.07,.97);n.ob(erde,.03)
    for i in range(70):a_=rnd.uniform(0,6.28);r_=2.85+rnd.uniform(-.1,.5);kristallstein(r_*cos(a_),r_*sin(a_),rnd.uniform(.05,.16))
    # Palisade
    N_=44
    for i in range(N_):
        a_=cam+(i+.5)*2*pi/N_;u=abs((a_-cam+pi)%(2*pi)-pi)
        if u<.36:continue
        r_=2.45+rnd.uniform(-.04,.04);h=1.25+rnd.uniform(-.15,.2)+(.25 if i%7==0 else 0);x,y=r_*cos(a_),r_*sin(a_);w=.165;M=T(x,y,0,rnd.uniform(-.05,.05),rnd.uniform(-.05,.05),rnd.random()*6);c_=rnd.uniform(.75,1.2);o=drehk([(w*1.05,0),(w,.5),(w*.97,h)],roh,9,.012,None,M);o.data.color_attributes['col'].data.foreach_set('color',np.tile([c_,c_,c_,1],len(o.data.vertices)).astype('f'));drehk([(w*.96,h),(.02,h+.36)],spitze,9,.01,None,M)
    for z in(.42,.95):
        for r_ in(2.62,):rohr([(r_*cos(cam+t),r_*sin(cam+t),z+.03*sin(t*9)) for t in np.linspace(.4,2*pi-.4,40)],.055,seil,8,None,None,2)
    # Tor aus Stoßzähnen mit Tierschädel
    e_=leer(T(0,0,0,0,0,cam+pi/2)@T(0,-2.5,0))
    for k in(-1,1):
        drehk([(.23,0),(.2,1.9),(.17,2.0)],roh,10,.02,e_,T(k*.98,.05,0));[torus(.215,.045,seil,e_,T(k*.98,.05,z),20,8) for z in(.35,1.2,1.3,1.75)];rohr([(k*.95,-.1,1.0),(k*1.35,-.35,1.7),(k*1.15,-.45,2.5),(k*.55,-.35,2.95)],lambda t:.17*(1-t)**.7+.012,knochen,14,e_)
        fahne((k*1.62,.1,1.55),.42,.85,rot,e_,k*.35);[drehk([(.05,0),(.045,1.7)],roh,8,0,e_,T(k*1.62,.18,0))]
    rohr([(-1.25,.05,1.9),(0,.05,1.98),(1.25,.05,1.9)],.13,roh,10,e_)
    f=Feld();f.e((0,0,.12),(.42,.36,.32),k=.1);f.k((0,-.1,.02),(0,-.62,-.2),.27,.17,.14);f.k((.16,-.15,.2),(.36,-.05,.22),.11,.12,.08);f.k((.28,-.05,-.08),(.2,-.4,-.2),.1,.07,.08);f.e((.2,-.3,.08),(.115,.14,.1),(0,0,-.4),.03,1);f.e((.06,-.76,-.12),(.045,.09,.06),k=.02,op=1);sk=leer(T(0,-.12,2.12,-.12,0,0,1.25),e_);f.netz((-.7,-1.05,-.6),(.7,.6,.7),.022,knochen,par=sk)
    for k in(-1,1):
        rohr([(k*.3,.05,.28),(k*.75,.1,.42),(k*1.08,-.05,.78),(k*1.05,-.25,1.2)],lambda t:.13*(1-t)**.8+.01,knochen,14,sk,None,8);kugel((k*.2,-.27,.07),.055,auge_,sk)
        for i in range(4):kegel_=rohr([(k*(.12+.015*i),-.68+i*.11,-.28+i*.02),(k*(.125+.015*i),-.69+i*.11,-.44+i*.03)],lambda t:.035*(1-t)+.004,knochen,7,sk,None,1)
    # Fels mit Steinschwert (Wahrzeichen)
    f=Feld();[f.b((r_*cos(a_),r_*sin(a_)+.35,h/2),(.75,.65,h),(sin(a_)*.25,-cos(a_)*.25,a_),.04,.03,0,0) for i in range(9) for a_ in[i*2.4] for r_ in[.25+.62*((i*4)%9)/9] for h in[1.55-r_*.95+rnd.uniform(-.15,.2)]];o=f.netz((-1.8,-1.5,0),(1.8,2.2,2.4),.05,fels,glatt=False);q=o.modifiers.new('d','DECIMATE');q.ratio=.07;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=1;q.limit_method='ANGLE'
    feu=mat('#8b93a6',0,.6,.35,4,1,'#eef4ff',.8,'#141828',.2);s_=leer(T(0,.35,1.0,-.06,.1,cam+pi/2+.22));K=[(-.42,0),(-.5,.5),(-.4,.9),(-.52,1.4),(-.42,2.0),(-.34,2.3),(.36,2.3),(.4,1.9),(.52,1.5),(.42,1.0),(.5,.55),(.42,0)];v=[(x,0,z) for x,z in K]+[(x*.55+rnd.uniform(-.05,.05),-.16,z) for x,z in K]+[(x*.55,.16,z) for x,z in K];k=len(K);F=[tuple(range(k,2*k)),tuple(range(3*k-1,2*k-1,-1))]
    for i in range(k):j=(i+1)%k;F+=[(i,j,k+j,k+i),(j,i,2*k+i,2*k+j)]
    Netz().add(v,[f_[::-1] for f_ in F]).ob(feu,.02,1,False,s_)
    for z,w_ in((.7,.1),(1.35,.12),(1.75,.1)):platte2d([(-w_,z),(0,z+.16),(w_,z),(0,z-.16)],.35,lava,.008,s_)
    rohr([(-.95,0,2.48),(-.4,0,2.36),(.4,0,2.36),(.95,0,2.48)],lambda t:.15,roh,9,s_);[rohr([(k_*.9,0,2.47),(k_*1.2,0,2.6),(k_*1.32,0,2.95)],lambda t:.12*(1-t)+.01,knochen,10,s_) for k_ in(-1,1)];rohr([(0,0,2.3),(0,0,3.35)],.1,leder,10,s_,None,1);[torus(.115,.035,seil,s_,T(0,0,2.55+i*.11),20,8) for i in range(7)]
    for a_ in(-.6,.6):rohr([(-.22,-.17,2.36-a_*.4),(.22,-.17,2.36+a_*.4)],.05,seil,8,s_,None,1)
    kugel((0,0,3.42),.16,knochen,s_)
    # Zelte
    def zelt(x,y,r_,h,rz):
        g_=leer(T(x,y,.05,0,0,rz));k=11;v=[];f_=[]
        for i in range(k):a_=i*2*pi/k;q=r_*(1+.06*(i%2));v+=[(q*cos(a_),q*sin(a_),0),(q*.52*cos(a_),q*.52*sin(a_),h*.52-.05*(i%2)),(.07*cos(a_),.07*sin(a_),h)]
        for i in range(k):
            j=(i+1)%k;f_+=[(i*3,j*3,j*3+1,i*3+1),(i*3+1,j*3+1,j*3+2,i*3+2)]
        o=Netz().add(v,f_).ob(leder,0,2,False,g_);o.modifiers.new('s','SOLIDIFY').thickness=.04
        for i in range(5):a_=i*2*pi/5;rohr([(.2*cos(a_+pi)*.3,.2*sin(a_+pi)*.3,h*.85),(.28*cos(a_),.28*sin(a_),h*1.28)],.03,roh,6,g_,None,1)
        platte2d([(-.24,0),(0,.75),(.24,0)],.06,moer,.01,g_,T(0,-r_*.86,0,-math.atan2(r_*.48,h*.52),0,0));torus(r_*.55,.03,rot,g_,T(0,0,h*.5),30,6)
    zelt(-1.45,-.85,.68,1.35,.45);zelt(1.0,1.5,.62,1.25,1.0)
    # Wachturm
    wt=leer(T(-1.35,1.35,0,0,0,.3));[rohr([(x*.5,y*.5,0),(x*.32,y*.32,2.7)],.07,roh,8,wt,None,1) for x in(-1,1) for y in(-1,1)];[rohr([(x0*.46,y0*.46,.5),(x1*.4,y1*.4,1.6)],.04,roh,6,wt,None,1) for (x0,y0),(x1,y1) in(((-1,-1),(1,-1)),((1,-1),(1,1)))];n=Netz();[n.box((-.45+.18*i,0,2.72),(.16,1.05,.08),None,grau(.2),.01) for i in range(6)];n.ob(roh,.015,2,True,wt);[rohr([(x*.45,y*.45,2.75),(x*.45,y*.45,3.55)],.045,roh,8,wt,None,1) for x in(-1,1) for y in(-1,1)];[rohr([(a*.5,b*.5,3.05),(c_*.5,d_*.5,3.05)],.035,roh,6,wt,None,1) for a,b,c_,d_ in((-1,-1,1,-1),(1,-1,1,1))];o=drehk([(.82,3.45),(.42,3.85),(.05,4.35)],leder,7,0,wt,None,False,True,False);o.modifiers.new('s','SOLIDIFY').thickness=.05;rohr([(0,0,4.2),(0,0,4.95)],.03,roh,6,wt,None,1);fahne((.26,0,4.9),.5,.42,rot,wt)
    # Lagerfeuer, Fackeln
    fx,fy=1.42,-1.42;[kristallstein(fx+.34*cos(i),fy+.34*sin(i),.12) for i in range(7)];[rohr([(fx+.3*cos(i*1.25),fy+.3*sin(i*1.25),.1),(fx-.04*cos(i*1.25),fy-.04*sin(i*1.25),.38)],.05,roh,7,None,None,1) for i in range(5)];flamme((fx,fy,.2),.9);punktlicht((fx,fy,.8),25,'#ff7a2a')
    for k in(-1,1):rohr([(k*.72,-.45,0),(k*.72,-.5,1.0)],.05,roh,8,e_,None,1);torus(.09,.03,seil,e_,T(k*.72,-.5,.95),16,6);flamme((k*.72,-.5,1.02),.75,e_)
    return dict(ziel=(0,0,2.1),breite=7.6)
E={'a':a,'b':b,'c':c,'d':d,'e':e}

if __name__=='__main__':
    kw=E[w]();_st.ob(sockel,.02);wiese(12,2.75);import time;t=time.time();szene(W=W,H=W*5//4,proben=PR,aus=f'f_{w}.png',**kw);print(round(time.time()-t),'s')
