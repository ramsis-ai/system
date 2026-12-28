# Eiszeit: Umgebung. python dorfe.py leute|geher <Proben> <Breite> [Nummern] | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import eis;from eis import *
import kit
from tiere import fell
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
platt9=mat('#7288a8',0,.85,.4,4,.4,'#b0c4de',.7,'#2a3a58',.14);weg9=mat('#8ea8ca',0,.95,.4,3,.1,'#ffffff',.3,'#5a78a4',.1);schnb=mat('#c3d5ec',0,.9,.4,3,.12,'#ffffff',.4,'#7a9cc8',.06)
LICHTU=dict(sonne=2.3,himmel=.48,hc=('#7a9fd8','#c4d2ec'),rand=.9,schein=.5,bel=-.05)# Dämmerung, damit der Schnee nicht blendet
def boden9():
    m=mat('#9db9dc',0,.95,.9,.35,.12,'#e8f2ff',.35,'#5f84b8',.14);k=Netz();k.add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]);o=k.ob(m,0);o.visible_glossy=False
def aug(p,x,y,z,r):kugel((x,y,z),r,dunk9,p,(1,.6,1.15),12);nur(kugel((x-.3*r,y-.5*r,z+.4*r),r*.33,leucht('#ffffff',1.5),p,n=7))
mant9=mat('#1f6f86',0,.85,.4,8,.3,'#7ad0e0',.6,'#04181f',.12,sheen=.3);haut9=mat('#e2a47c',0,.6,.1,6,.2,'#ffdcc0',.4,'#7a3a20',.05);baerw=mat('#dfe6ee',0,.9,.5,7,.2,'#ffffff',.5,'#8a9ab4',.1,sheen=.4);peng=mat('#1c2740',0,.6,.25,6,.3,'#7a90c0',.6,'#04060c',.1);schnab=mat('#f0901e',0,.5,.15,6,.3,'#ffd080',.5,'#6a2c04',.08);yetb=mat('#4a86b8',0,.7,.25,6,.2,'#a8dcff',.5,'#0c2a4a',.08)
def schal(p,z,r,m,y=0):torus(r,r*.3,m,p,T(0,y,z),24,8);rohr([(r*.7,y-r*.9,z),(r*.95,y-r*1.35,z-r*.8),(r*.8,y-r*1.4,z-r*1.7)],lambda t:r*.27,m,8,p,None,4,.45)
def fischer9(p,geht):# Eisfischerin mit Angel und Fang
    d=.13 if geht else 0
    for k in(-1,1):rohr([(k*.13,0,.42),(k*.14,-k*d*.6,.22),(k*.14,-k*d,.1)],.1,holz9,10,p,None,3);kugel((k*.14,-k*d-.05,.08),.12,leder9,p,(.95,1.4,.7),14);torus(.115,.045,fellw,p,T(k*.14,-k*d*.8,.22),16,7)
    drehk([(1e-4,.26),(.34,.27),(.33,.5),(.28,.75),(.2,.96),(1e-4,1.0)],mant9,26,0,p,T(s=(1,.88,1)));torus(.33,.06,fellw,p,T(0,0,.29,0,0,0,(1,.88,1)),26,8);Netz().box((0,-.29,.6),(.06,.05,.62)).ob(fellw,.02,2,True,p);torus(.305,.035,leder9,p,T(0,0,.55,0,0,0,(1,.9,1)),26,6);kugel((0,-.29,.55),.05,silb,p,(1,.6,1),12)
    kugel((0,.05,1.2),.24,mant9,p,(1.02,.95,1.08),22);torus(.2,.065,fellw,p,T(0,-.12,1.19,pi/2,0,0),24,9);kugel((0,-.115,1.19),.178,haut9,p,(1,.85,1),24);[aug(p,k*.065,-.262,1.215,.028) for k in(-1,1)];kugel((0,-.275,1.17),.026,haut9,p,n=8);rohr([(-.05,-.258,1.115),(0,-.268,1.1),(.05,-.258,1.115)],.009,stoff9,5,p);[kugel((k*.11,-.225,1.155),.03,rot9,p,(1,.4,.7),8) for k in(-1,1)];schal(p,.985,.17,stoff9)
    for k,h in((1,[(.25,0,.84),(.42,-.1,.7),(.4,-.26,.86)]),(-1,[(-.25,0,.84),(-.4,-.04-d,.62),(-.36,-.18-d,.5)])):rohr(h,.085,mant9,10,p);kugel(h[-1],.09,stoff9,p,n=14);torus(.075,.035,fellw,p,Matrix.Translation(V(h[-1])+V((0,.04,-.05 if k>0 else .06))),14,6)
    rohr([(.4,-.3,.62),(.42,-.1,1.4),(.36,.2,2.0),(.26,.42,2.25)],lambda t:.024*(1-t*.7),holz9,7,p);rohr([(.26,.42,2.25),(.25,.44,1.75)],.006,schn,4,p,None,1)
    e=leer(T(-.36,-.2-d,.33),p);[(kugel((x,0,-.06),.07,silb,e,(.55,.9,1.9),12),platte2d([(0,0),(-.06,-.1),(.06,-.1)],.02,silbd,.004,e,T(x,0,-.17))) for x in(-.05,.07)]
def baer9(p,geht):# Eisbär mit Schal
    d=.13 if geht else 0;f=Feld();f.k((0,-.35,.66),(0,.45,.62),.36,.38,.2);f.e((0,-.72,.84),(.26,.27,.25),k=.15,mir=0);f.k((0,-.86,.8),(0,-1.08,.75),.14,.1,.08);f.e((.17,-.62,1.05),(.08,.05,.08),k=.04)
    for k,y,s in((1,-.4,1),(-1,-.4,-1),(1,.5,-1),(-1,.5,1)):f.k((k*.2,y,.55),(k*.22,y-d*s,.14),.17,.13,.1,0,0);f.e((k*.22,y-.06-d*s,.08),(.14,.18,.08),k=.06,mir=0)
    lo,hi=(-.8,-1.4,-.05),(.8,1.1,1.35);f.netz(lo,hi,.03,baerw,par=p);kugel((0,.86,.72),.09,baerw,p,n=12);kugel((0,-1.17,.8),.055,dunk9,p,(1.25,.8,.8),12);[aug(p,k*.105,-.93,.92,.034) for k in(-1,1)];rohr([(-.07,-1.12,.69),(0,-1.17,.7),(.07,-1.12,.69)],.01,dunk9,5,p);[rohr([(k*.22+x,y-.22-d*s,.1),(k*.22+x,y-.27-d*s,.05)],lambda t:.016*(1-t)+.004,dunk9,5,p,None,1) for k,y,s in((1,-.4,1),(-1,-.4,-1),(1,.5,-1),(-1,.5,1)) for x in(-.06,0,.06)]
    e=leer(T(0,-.52,.76,.75,0,0),p);torus(.27,.085,stoff9,e,None,28,9);rohr([(.2,-.24,-.04),(.3,-.32,-.2),(.28,-.28,-.44)],.07,stoff9,8,p,T(0,-.52,.76),4,.4)
def pinguin9(p,geht):# Kaiserpinguin
    e=leer(T(0,0,0,0,.12 if geht else 0,0,.95),p);drehk([(1e-4,.08),(.24,.12),(.35,.32),(.36,.55),(.28,.82),(.19,.98),(1e-4,1.02)],peng,28,0,e);kugel((0,-.115,.49),.32,schn,e,(.96,.9,1.3),40);kugel((0,-.02,1.08),.235,peng,e,(1,1,.98),22);[kugel((k*.13,-.11,1.06),.12,gold9,e,(.7,.95,1.1),14) for k in(-1,1)];kugel((0,-.09,1.02),.15,schn,e,(1,.95,.7),14)
    [aug(e,k*.09,-.215,1.14,.036) for k in(-1,1)];rohr([(0,-.2,1.08),(0,-.33,1.065),(0,-.4,1.03)],lambda t:.055*(1-t)**.8+.006,schnab,9,e);schal(e,.885,.215,stoff9)
    for k in(-1,1):w=.5 if geht else .32;platte2d([(-.07,0),(-.1,-.24),(-.04,-.48),(.05,-.44),(.08,-.2),(.07,0)],.06,peng,.02,e,T(k*.31,0,.84,0,-k*w,pi/2));kugel((k*.13,-.12-(k*.09 if geht else 0),.04+(.07 if geht and k>0 else 0)),.12,schnab,p,(1,1.45,.38),12)
def yeti9(p,geht):# freundlicher Yeti mit Schneeball
    d=.13 if geht else 0;f=Feld();f.e((0,.02,.78),(.42,.34,.46),k=.1,mir=0);f.e((0,-.05,1.24),(.29,.26,.27),k=.15,mir=0);[f.k((k*.2,0,.45),(k*.22,-k*d,.14),.18,.15,.1,0,0) for k in(-1,1)];f.k((.36,0,1.02),(.56,-.1,.7),.15,.13,.1,0,0);f.k((.56,-.1,.7),(.5,-.32,.78),.12,.12,.08,0,0);f.k((-.36,0,1.02),(-.58,-.02-d,.66),.15,.13,.1,0,0);f.k((-.58,-.02-d,.66),(-.58,-.12-d,.4),.13,.13,.08,0,0)
    lo,hi=(-.95,-.75,-.02),(.95,.65,1.75);h=.03;g=f.gitter(lo,hi,h);f.netz(lo,hi,h,baerw,g,par=p);fell(p,g,lo,h,lambda x,y,z:0 if z<.12 or(y<-.17 and 1.08<z<1.36 and abs(x)<.2) else(.2 if z<1.05 else .15),baerw,1700,hell=.3,zug=lambda x,y,z:(.3*np.sign(x),.1,-1) if z<1.25 else (.7*np.sign(x),.5,.3))
    kugel((0,-.2,1.22),.17,yetb,p,(1.12,.6,.95),18);[aug(p,k*.075,-.305,1.26,.036) for k in(-1,1)];kugel((0,-.315,1.2),.035,yetb,p,(1.3,.8,.8),9);rohr([(-.08,-.295,1.145),(0,-.315,1.12),(.08,-.295,1.145)],.013,dunk9,5,p);[rohr([(k*.05,-.31,1.13),(k*.05,-.315,1.165)],lambda t:.018*(1-t)+.003,schn,5,p,None,1) for k in(-1,1)];[rohr([(k*.17,-.03,1.42),(k*.29,-.02,1.52),(k*.3,-.04,1.66)],lambda t:.055*(1-t)+.008,holz9,8,p) for k in(-1,1)]
    kugel((.5,-.42,.88),.15,schn,p,n=16);[kugel((k*.22,-k*d-.14,.07),.13,yetb,p,(1,1.2,.55),12) for k in(-1,1)];[kugel(q,.1,yetb,p,n=12) for q in((.5,-.36,.76),(-.58,-.16-d,.34))]
def figur(i,par,geht=0):(fischer9,baer9,pinguin9,yeti9)[i](par,geht)
def leeren():[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def pfad9(A,B,w,z=0.,haupt=False):# Schieferplatten im festgetretenen Schnee, ruhig und nah an der Bodenfarbe
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,z+.004),(L,w*2.35,.02),T(m.x,m.y,0,0,0,rz)).ob(weg9,0);N=Netz();k=max(1,round(L/.62))
    for i in range(k):
        for j in range(3):
            if U(0,1)<.06:continue
            p=A+d*((i+.5+.3*(j%2)-.15)*L/k)+s*((j-1)*w*.72);r=w*.4;q=[(p.x+r*U(.85,1.1)*cos(t+.4)*(.62/w/.8 if 0 else 1),p.y+r*U(.85,1.1)*sin(t+.4)) for t in np.arange(6)*pi/3];N.prisma(q,z,z+.045+U(0,.02),.95,grau(.12),None,(p.x,p.y))
    N.ob(platt9,.014,1,True)
    if haupt:[rohr([tuple(A+s*(j*w*1.2)+V((0,0,z+.05))),tuple(B+s*(j*w*1.2)+V((0,0,z+.05)))],.05,holz9,7,None,None,1) for j in(-1,1)]
def wall9(p,q,h):# Mauer aus Eisblöcken mit Schneekrone
    l=math.hypot(q[0]-p[0],q[1]-p[1]);w=math.atan2(q[1]-p[1],q[0]-p[0]);e=leer(T((p[0]+q[0])/2,(p[1]+q[1])/2,0,0,0,w));N=Netz();n=max(2,round(h/.4));k=max(2,round(l/.72))
    for i in range(n):
        for j in range(k):N.box((0,0,0),(l/k*.97,.52,h/n*.97),T(-l/2+(j+.5+(.2 if i%2 else -.2))*l/k,0,(i+.5)*h/n),grau(.12),.014)
    N.ob(eis,.035,2,True,e);M=Netz();[M.box((-l/2+(j+.5)*l/k,0,h+.16),(l/k*.6,.5,.34)) for j in range(k) if j%2==0];M.ob(eis,.035,2,True,e);[kugel((-l/2+(j+.5)*l/k,0,h+.35),.22,schn,e,(1.1,1.3,.42),10) for j in range(k) if j%2==0];Netz().box((0,0,h+.03),(l,.62,.11)).ob(schn,.045,2,True,e);zapfen(e,[(U(-.5,.5)*l,s_*.31,h+.0,U(.14,.42),.035) for s_ in(-1,1) for _ in range(int(l*3))])
    for s_ in(-1,1):[kugel((-l/2+(j+U(.2,.8))*l/k,s_*.34,.0),U(.2,.34),schn,e,(1.4,1,.6),9) for j in range(k)]
def turm9(x,y,h,r=.46,hut=1.4):spitzturm(None,x,y,r,h,2,hut=hut)
def tannen(x,y,s,n=3):[tanne9(None,x+U(-.9,.9)*s*(i>0),y+U(-.9,.9)*s*(i>0),s*U(.8,1.2)*(1 if i==0 else .72)) for i in range(n)]
def spitzen(x,y,s,n=7):[kristall((x+U(-.5,.5)*s,y+U(-.5,.5)*s,-.08),U(.14,.26)*s,U(.7,1.9)*s,(eis,eish,eisd_)[i%3],None,(U(-.3,.3),U(-.3,.3),U(0,1)),6,.55) for i in range(n)]
def fels(x,y,s):
    for i in range(3):p,q=x+U(-.5,.5)*s,y+U(-.4,.4)*s;r=U(.35,.6)*s;Netz().prisma([(p+r*U(.8,1.15)*cos(w),q+r*U(.8,1.15)*sin(w)) for w in np.arange(7)*2*pi/7],-.05,r*1.5,.62,grau(.15),None,(p,q)).ob(fels9,.05,2,False);kugel((p,q,r*1.48),r*.68,schn,None,(1,1,.42),12)
def teich(x,y,r):# kleiner gefrorener Teich
    f=lambda w:r*(1+.13*sin(3*w+x)+.08*sin(5*w+y));Q=[(x+f(w)*cos(w),y+f(w)*sin(w)) for w in np.arange(36)*pi/18];Netz().add([(p,q,.03) for p,q in Q],[tuple(range(36))]).ob(see9,0,0,False);[kugel((p*1.0+U(-.06,.06),q+U(-.06,.06),.0),U(.16,.28),schn,None,(1.2,1.2,.6),9) for p,q in Q]
def berg9(x,y,r,h,seed=0,n=30,m_=13):# schroffer Berg mit Schnee oben
    rg=np.random.default_rng(seed);v=[];c=[];gr=rg.uniform(.7,1.25,n);ph=rg.uniform(0,6,4)
    for j in range(m_+1):
        t=j/m_
        for i in range(n):
            w=i*2*pi/n;gt=1+.2*sin(5*w+ph[0])*(1-t)+.13*sin(9*w+ph[1]+t*4);R=r*(1-t)**1.12*gt;z=h*t**1.05*(1+.06*sin(7*w+ph[2]+t*9))+rg.uniform(-.05,.05)*h*(0<j<m_);v.append((x+R*cos(w)+rg.uniform(-.04,.04)*r*(1-t),y+R*sin(w)+rg.uniform(-.04,.04)*r*(1-t),max(-.02,z)));s=t*1.25+.32*sin(6*w+ph[3]+3*t)+.16*(gr[i]-1);c.append((1,1,1) if s>.52 else (.24*gr[i],.32*gr[i],.47*gr[i]))
    N=Netz();N.v=v;N.f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m_) for i in range(n)];N.c=c;N.n=len(v);N.ob(schn,0,1,False)
def feld9(x,y,i):
    k=i%9
    if k in(0,2,4,7,8):tannen(x,y,U(1.5,2.1),1+k%3)
    elif k==1:spitzen(x,y,U(.9,1.3))
    elif k==3:teich(x,y,U(.8,1.15));tannen(x+1.2,y+.7,1.3,1)
    elif k==5:fels(x,y,U(1.1,1.6));tannen(x-.9,y+.8,1.2,1)
    else:kugel((x,y,-.1),1.0,schnb,None,(1.3,1.1,.5),20);tannen(x,y+.2,1.5,2)
def ring9(L,a0,a1,welle=.3,frei=None):# gefrorener Fluss rund um das Dorf
    n=64;Q=[]
    for j in range(4):
        for i in range(n):t=-1+2*i/n;Q.append([(t,-1),(1,t),(-t,1),(-1,-t)][j])
    f=lambda R,ph:[(x*R+welle*sin(5*x*3+7*y+ph)*(abs(x)>abs(y))*(1 if x>0 else -1),y*R+welle*sin(5*y*3+6*x+ph)*(abs(y)>=abs(x))*(1 if y>0 else -1)) for x,y in Q];I,A_=f(L+a0,0),f(L+a1,2);k=len(Q);zu=[bool(frei) and Q[i][0]==1 and frei[0]<I[i][1]<frei[1] for i in range(k)];Netz().add([(*p,.02) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k) if not(zu[i] and zu[(i+1)%k])]) # frei=(y0,y1): Lücke an der Ostseite für das neue Viertel (v110).ob(see9,0,0,False)
    for R in(I,A_):[kugel((p[0]+U(-.1,.1),p[1]+U(-.1,.1),-.02),U(.26,.42),schnb,None,(1.25,1.25,U(.5,.75)),9) for i,p in enumerate(R) if not zu[i]]
    S(77)
    for _ in range(26):
        i=int(U(0,k-1));t=U(.3,.7);x,y=[I[i][q]*(1-t)+A_[i][q]*t for q in(0,1)]
        if min(abs(x),abs(y))>2.2 and not zu[i]:[spitzen(x,y,.42,3),kugel((x,y,0),.3,schnb,None,(1.3,1.2,.45),9)][int(U(0,1.99))] if 0 else (spitzen(x,y,.45,3) if U(0,1)<.4 else kugel((x,y,0),.34,schnb,None,(1.3,1.2,.42),9))
def bruecke9(A,B,w=1.15):# Holzbrücke mit Laternen
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);N=Netz();k=round(L/.3);[N.box((0,0,0),(L/k*.9,w*2,.09),T(*(A+d*((i+.5)*L/k))[:2],.16+.16*sin(pi*(i+.5)/k),0,0,rz),grau(.15)) for i in range(k)];N.ob(holz9,.015,1,True)
    for j in(-1,1):
        Q=[A+d*(L*i/4)+s*(j*w*.95)+V((0,0,.16*sin(pi*i/4))) for i in range(5)];[(rohr([(q.x,q.y,0),(q.x,q.y,q.z+.72)],.065,holz9,7,None,None,1),kugel((q.x,q.y,q.z+.76),.11,schn,None,(1,1,.7),9)) for q in Q];rohr([(q.x,q.y,q.z+.6) for q in Q],.04,holz9,6)
if a in('leute','geher'):
    for i in range(4):
        if len(sys.argv)>4 and str(i) not in sys.argv[4]:continue
        leeren();FL.clear();g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+(.75 if i==1 else .5*g_))),g_);W=int(sys.argv[3]) if len(sys.argv)>3 else 160 if g_ else 300;szene((0,0,(1.05,.66,.62,.86)[i]),(2.6,2.6,1.75,2.2)[i],W,W,int(sys.argv[2]) if len(sys.argv)>2 else 32,aus=f'e{a}_{i}.png',richt=RI,trans=True,rand=0,schein=.45,sonne=2.8,himmel=.6,hc=LICHTU['hc'],bel=.15)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;boden9();drehk([(r*1.1,.0),(r*1.08,.1),(r*1.0,.1),(r*.99,.07),(1e-4,.07)],eisd_,70);drehk([(r*.99,.02),(r*.99,.1),(1e-4,.1)],see9,70,0,None,None,False);torus(r*1.04,.06,silb,None,T(0,0,.12),90,8);torus(r*.62,.03,silb,None,T(0,0,.105),70,5)
    [kugel((r*1.2*cos(w),r*1.2*sin(w),0),U(.26,.4),schnb,None,(1.3,1.2,.6),10) for w in np.linspace(0,2*pi,64)[:-1] if min(abs(math.remainder(w-pi/4+k*pi/2,2*pi)) for k in range(4))>.24];S(3)
    pfad9(P(0,-4.2),P(0,-24),.95,0,True);pfad9(P(-3,3),P(-7,7),.6);pfad9(P(3,3),P(7,7),.6);pfad9(P(0,4.2),P(0,9.6),.7)
    for nm,st,u,t in(('farm',3,-7.4,5.8),('schatz',3,7.2,6.0),('rathaus',5,0,12.6),('radio',3,-8.4,13.4),('bib',3,8.3,13.4),('halle',3,-11.0,-1.6),('brunnen',3,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[laterne9(leer(T(*P(u,t),0,0,0,pi/4,1.7)),0,0,1.05) for u,t in((-4.3,2.4),(4.3,2.4),(-4.5,-2.6),(4.5,-2.6))]
    figur(0,leer(T(*P(-5.4,-.4),0,0,0,pi/4+.4,1.4)));figur(3,leer(T(*P(5.5,-.5),0,0,0,pi/4-.4,1.5)));figur(2,leer(T(*P(-3.0,-5.3),0,0,0,pi/4+.5,1.25)));figur(2,leer(T(*P(-4.1,-4.7),0,0,0,pi/4+.7,.95)));figur(1,leer(T(*P(3.6,-5.8),0,0,0,pi/4-.7,1.35)))
    [laterne9(leer(T(*P(k_*1.75,t),0,0,0,pi/4,1.3)),0,0,.95) for k_ in(-1,1) for t in(-7.5,-11.5,-15.5,-19.5)]
    for p,q in(((-22,17.5),(-1.9,17.5)),((1.9,17.5),(22,17.5))):S(int(7+p[0])%50);wall9(P(*p),P(*q),1.9)
    [turm9(*P(u,17.5),2.6,.55) for u in(-9.5,-1.9,1.9,9.5)];S(212);B_=[(0,25),(-3,25),(3,25),(0,28),(-10,24.5),(10.5,24.5)]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<2.6 and t<18 or(abs(u)<5.0 and t<0 and t>-9):continue
        if t>19.4 or (abs(u)>4.6 and t<-6.2-abs(u)*.1):
            if any((u-p)**2+((t-q_)*.8)**2<2.0**2 for p,q_ in B_):continue
            B_.append((u,t))
    for i,(u,t) in enumerate(B_[6:]):S(500+i);feld9(*P(u,t),i)
    berg9(*P(0,26),5.0,5.2,1);berg9(*P(-9,26),4.0,4.0,2);berg9(*P(9.5,26),4.2,4.4,3);szene((0,0,0),22,W,W,PR,aus='buehne_eis.png',richt=RI,**LICHTU)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4]);VK=((0,25.2,5.0,4.6,11),(-6.5,24.0,3.3,3.0,12),(6.8,24.2,3.5,3.3,13),(-13.6,20.6,3.7,4.3,14),(14.2,20.2,3.8,4.6,15),(-19,16.2,3.0,3.4,16),(19.3,16,3.0,3.3,17))
    S(211);B_=[]
    for _ in range(7000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y))
        if b<L+5.6 or min(abs(x),abs(y))<1.9 and b<L+7.5:continue
        t=(y-x)*q2;u_=(x+y)*q2
        if any(math.hypot(u_-p,(t-q)*.8)<r+.9 for p,q,r,_,_ in VK):continue
        if any((x-p)**2+(y-q)**2<2.0**2 for p,q in B_):continue
        B_.append((x,y))
        if len(B_)>165:break
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # die Felder weichen dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war
    for i,q in enumerate(B_):
        if not q:continue
        x,y=q
        if vorn and max(x,-y)<=L:continue
        S(400+i);feld9(x,y,i)
    ecke=[(x,y) for x,y in((L,L),(L,-L),(-L,-L),(-L,L))]
    if not vorn:
        boden9();S(70);ring9(L,1.5,4.6,frei=(-L-.3,YB+.3));[berg9(*P(u,t),r,h,s) for u,t,r,h,s in VK]
        S(302);x,y=.5*D_,-1.5*D_;e=leer(T(x,y,0,0,0,pi/4));drehk([(1.9,.0),(1.85,.05),(1e-4,.05)],see9,40,0,e);[kugel((1.95*cos(w),1.95*sin(w),0),U(.2,.32),schn,e,(1.2,1.2,.6),10) for w in np.arange(0,6.2,.22)];drehk([(.42,.06),(1e-4,.06)],dunk9,24,0,e,T(.35,-.5,0));torus(.45,.07,eish,e,T(.35,-.5,.07),26,7);figur(0,leer(T(-.35,-.55,.05,0,0,pi/2+.2),e));feuer9(e,-1.05,-.9,.8);schlitten(e,1.15,.35,.6,1.2);N=Netz();N.add([(-.9,-.6,0),(.9,-.6,0),(.9,.6,0),(-.9,.6,0),(0,-.55,1.25),(0,.55,1.25)],[(0,4,5,3),(1,2,5,4),(2,3,5),(0,1,4)]);N.ob(stoff9,.02,2,False,e,T(-.5,.85,.04,0,0,.2));platte2d([(-.3,0),(0,.95),(.3,0)],.04,warm,0,e,T(-.38,.27,.05,-.03,0,.2));figur(2,leer(T(.95,-1.05,.05,0,0,-.8,.8),e))# Eisfischerlager
        S(303);x,y=1.5*D_,-1.5*D_;e=leer(T(x,y,0,0,0,pi/4));f=Feld();f.e((0,.75,0),(1.35,1.0,1.35),(0,0,0),.2,0,0);f.k((0,.6,1.1),(0,-1.2,.05),.55,.6,.3,0,0);f.netz((-1.7,-2.0,0),(1.7,2.0,1.9),.06,schn,par=e);platte2d([(-.26,0),(-.3,2.1),(.3,2.1),(.26,0)],.05,see9,0,e,T(0,-1.45,.52,-1.02,0,0)) if 0 else 0;rohr([(0,.55,1.62),(0,.0,1.36),(0,-.75,.86),(0,-1.5,.62),(0,-1.9,.5)],.02,eish,6,e) if 0 else 0
        for q,(X,Y,Z,rz,sk) in enumerate(((0,.75,1.33,.0,.95),(.1,-1.75,.0,.4,.9),(-1.35,-.9,0,.7,.85),(1.3,-.95,0,-.7,.85),(1.6,.2,0,-1.0,.7),(-1.65,.1,0,1.0,.7),(-.75,-1.6,0,.2,.6))):figur(2,leer(T(X,Y,Z,0,0,rz,sk),e))# Pinguinhügel
        [fahne9(e,k*.9,.95,1.9,(stoff9,blau)[k>0]) for k in(-1,1)]
        S(320);x,y=-.5*D_,-1.5*D_;Netz().add([(x+2.1*(1+.08*sin(3*w))*cos(w),y+2.1*(1+.08*sin(3*w))*sin(w),.03) for w in np.arange(40)*pi/20],[tuple(range(40))]).ob(mat('#1f6aa8',0,.08,.05,3,0,None,0,var=.05,coat=.9),0,0,False);[kugel((x+2.15*(1+.08*sin(3*w))*cos(w),y+2.15*(1+.08*sin(3*w))*sin(w),0),U(.24,.38),schn,None,(1.2,1.2,.65),10) for w in np.arange(0,6.2,.16)]
        for X,Y,r in((.35,-.35,.95),(-1.05,.55,.5),(.75,1.15,.42),(-.7,-1.1,.38),(1.4,.45,.3)):Netz().prisma([(x+X+r*U(.85,1.1)*cos(w),y+Y+r*U(.85,1.1)*sin(w)) for w in np.arange(8)*pi/4],-.02,.16,.93).ob(eish,.03,2,True);Netz().prisma([(x+X+r*.86*cos(w),y+Y+r*.86*sin(w)) for w in np.arange(9)*2*pi/9],.14,.2,.93).ob(schn,.03,2,True)
        figur(1,leer(T(x+.35,y-.3,.2,0,0,pi/4-.6,.95)));figur(2,leer(T(x-1.05,y+.55,.2,0,0,pi/4+.5,.65)))
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.95 if fr else 1.5;pt=lambda t,l=L:(s_*l,t) if ax else (t,s_*l);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.25),(1.25,L))):S(230+int(p*3)+7*ax+13*s_);wall9(pt(p),pt(q),h)
        for t in((YB,) if ost else (-1.3,1.3)):S(240+int(t*3)+7*ax+13*s_);turm9(*pt(t),1.35 if fr else 1.9,.42,1.0)
        S(260+ax+s_);ost or bruecke9(pt(0,L+1.0),pt(0,L+5.2))
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wall9((L2,p),(L2,q),.95) for p,q in((-L,-1.25),(1.25,YB))];[turm9(L2,t,1.35,.42,1.0) for t in(-1.3,1.3)]
    S(232);wall9((L,-L),(L2,-L),.95);turm9(L2,-L,1.6,.5,1.1)
    if not vorn:S(233);wall9((L,YB),(L2,YB),1.5);turm9(L2,YB,2.1,.5,1.1)
    for x,y in ecke[:3]:
        if vorn and max(x,-y)<L-.1:continue
        S(int(250+x+3*y));turm9(x,y,1.6 if max(x,-y)>L-.1 else 2.1,.5,1.1)
    if not vorn:
        S(255);turm9(*ecke[3],2.1,.5,1.1);S(200);pfad9((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False);pfad9((2.12*D_,0),(L2+1.0,0),.42,.006,True) # Weg, wo die alte Mauer stand, und der Hauptweg durchs Viertel
        for k_ in(-1,0,1):e_=2.12*D_ if k_==0 else 1.98*D_;pfad9((k_*D_,-e_),(k_*D_,e_),.42,.006 if k_==0 else .004,k_==0);pfad9((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):pt=lambda t:(s_*t,0) if ax else (0,s_*t);pfad9(pt(L+5.3),pt(3.35*D_),.42,0,True)
        S(231)
        for _ in range(34):
            x,y=U(-L+1,L-1),U(-L+1,L-1)
            if min(abs(x-k*D_) for k in(-1,0,1))<.95 or min(abs(y-k*D_) for k in(-1,0,1))<.95:continue
            [lambda:tanne9(None,x,y,.8),lambda:kugel((x,y,0),.45,schnb,None,(1.3,1.1,.4),12),lambda:fels(x,y,.45),lambda:spitzen(x,y,.4,3)][int(U(0,3.99))]()
        for k in range(120):x,y=U(-26,26),U(-26,26);kugel((x,y,-.05),U(.5,1.3),schnb,None,(1.4,1.1,.2),12) if max(abs(x),abs(y))>L+5 else 0
        nl=leer(T(rz=pi/4));nl.location=(*P(0,20.6),0);nordlicht(nl,2.6,9.5,2.6,.4,.0);nordlicht(nl,3.2,7.0,2.0,2.6,.8)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'edorf_{st}.png' if dorf else 'egel_vorn.png' if vorn else 'egel.png',richt=RI,trans=vorn,**LICHTU)
print('fertig',a)
