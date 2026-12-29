# Zeitalter 3, Maschinenzeit: Backstein, Messing, Kupfer, Zahnräder, Dampf. python maschine.py <name> <stufe 1-5> [Proben] [Breite] [t]
import sys;import koenig;from koenig import *
import kit
ziegel=mat('#9c3f28',0,.8,.45,7,.35,'#e08a66',.7,'#200a06',.16);messing=mat('#dba03a',1,.28,.15,6,.5,'#ffe7a8',.55,'#3a1c02',.06);kupfer=mat('#c8683a',1,.32,.2,6,.5,'#ffc09a',.55,'#2a0c04',.1);patina=mat('#2f9c86',.25,.45,.3,7,.5,'#a8f0dc',.6,'#04201a',.14);beton=mat('#9a938a',0,.85,.5,4,.3,'#d8d0c4',.65,'#201c18',.14);eisen=mat('#3a4150',.75,.4,.3,7,.6,'#a0acc4',.6,'#05060c',.1);creme=mat('#ead9b4',0,.7,.2,5,.3,'#fff6e0',.5,'#4a3418',.08);dampf=mat('#f4f2ee',0,1,.2,3,var=.05,emi='#ffffff',es=.12);glut_=leucht('#ff6a1a',1.6,'#ffb040');gl_=mat('#bfe8ff',.0,.08,0,5,0,None,0,var=0,coat=1,emi='#ffd890',es=.35);holzr=mat('#7a3f22',0,.6,.35,9,.4,'#c98a5a',.6,'#1a0802',.18);gruenm=mat('#2d6b4a',.3,.45,.25,7,.5,'#90d0a8',.6,'#04140a',.1);rotk=mat('#b52a22',.35,.35,.2,7,.5,'#ff9a80',.6,'#200402',.1)
def werkhof(r=2.55,st=1):# Stahlplatten mit Nieten, Rand aus Eisen
    P=ngon(12,r,pi/12);n=Netz();n.prisma(P,-.02,.06);n.ob(eisen,.02);k=Netz()
    m=int(r/.62)+1
    for i in range(-m,m+1):
        for j in range(-m,m+1):
            x,y=i*.62,j*.62
            if math.hypot(abs(x)+.31,abs(y)+.31)<r-.08:k.box((0,0,.08),(.58,.58,.06),T(x,y,0),grau(.12))
    k.ob(beton,.02);leiste(P,.02,.16,.2,eisen,.03);leiste(P,.17,.035,.08,messing if st>3 else eisen,.01);kugeln([(r*.99*cos(a),r*.99*sin(a),.2,.035) for a in np.arange(0,6.28,2*pi/36)],.035,messing)
def bau(par,x,y,z,w,d,h,m=None,sockel_=True):# Backsteinkörper mit Lisenen und Messinggesims
    Netz().box((x,y,z+h/2),(w-.04,d-.04,h)).ob(moer,0,1,True,par);n=Netz();P=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)];[mauer(n,P[i-1],P[i],z,h,.12,.13,.28,.012,.16,.004) for i in range(4)];n.ob(m or ziegel,.008,1,True,par)
    [Netz().box((a,b,z+h/2),(.2,.2,h)).ob(creme,.02,2,True,par) for a,b in P]
    if sockel_:leiste(P,z,.16,.14,beton,.02,par)
    leiste(P,z+h-.12,.14,.18,creme,.02,par);leiste(P,z+h+.02,.05,.2,messing,.012,par)
def rad(par,M,r=.5,d=.14,m=None,z=12,speichen=5,nabe=None):# Zahnrad, Achse z der Matrix
    e=leer(M,par);n=Netz();v=[];k=z*4
    for i in range(k):a=(i+.5)*2*pi/k;q=r*(1.0 if i%4<2 else .82);v.append((q*cos(a),q*sin(a)))
    I=[(r*.62*cos((i+.5)*2*pi/k),r*.62*sin((i+.5)*2*pi/k)) for i in range(k)];V_=[(x,y,s) for s in(-d/2,d/2) for x,y in v]+[(x,y,s) for s in(-d/2,d/2) for x,y in I];F_=[]
    for i in range(k):j=(i+1)%k;F_+=[(i,j,k+j,k+i),(2*k+j,2*k+i,3*k+i,3*k+j),(k+i,k+j,3*k+j,3*k+i),(j,i,2*k+i,2*k+j)]
    n.add(V_,F_).ob(m or messing,.012,1,False,e);[Netz().box((0,0,0),(r*1.3,r*.15,d*.6),T(rz=i*pi/speichen)).ob(m or messing,.01,1,True,e) for i in range(speichen)];drehk([(r*.22,-d*.7),(r*.24,0),(r*.22,d*.7)],nabe or kupfer,18,.01,e);return e
def schlot(par,x,y,z,h,r=.2,rauch_=True,m=None):
    n=Netz();turm(n,x,y,z,h,r*1.25,r*.95,.11,.17,.08,.01);n.ob(m or ziegel,.006,1,True,par);drehk([(r*1.15,z),(r*.85,z+h)],moer,14,0,par,T(x,y,0));[drehk([(r*q,z+t*h),(r*q+.03,z+t*h+.03),(r*q,z+t*h+.09)],messing,20,0,par,T(x,y,0)) for t,q in((.3,1.18),(.68,1.06))];drehk([(r*.98,z+h-.06),(r*1.3,z+h+.03),(r*1.3,z+h+.14),(r*.8,z+h+.14),(r*.75,z+h)],eisen,20,.01,par,T(x,y,0));drehk([(1e-4,z+h+.09),(r*.8,z+h+.09)],glut_,16,0,par,T(x,y,0))
    if rauch_:[kugel((x+.09*i+.02,y+.06*i,z+h+.34+.27*i),.13+.055*i,dampf,par,(1,1,.85),10) for i in range(3)]
def rohrl(par,P,r=.06,m=None):# Rohrleitung mit Muffen
    rohr(P,r,m or kupfer,10,par,None,1)
    for i,p in enumerate(P):kugel(p,r*1.35,messing,par,n=12)
def rundf(par,M,r=.24,m=None):e=leer(M,par);torus(r*1.12,r*.2,messing,e,T(rx=pi/2),28,8);drehk([(r,-.02),(1e-4,.05)],m or licht,24,0,e,T(rx=pi/2));[Netz().box((0,-.04,0),(r*2,.03,.03),T(ry=a)).ob(eisen,0,1,True,e) for a in(0,pi/2)]
def bogenf(par,M,b=.34,h=.7,m=None):# Fabrikfenster mit Rundbogen und Sprossen
    e=leer(M,par);B=lambda b_,h_:[(-b_/2,0),(b_/2,0)]+[(b_/2*cos(t),h_-b_/2+b_/2*sin(t)) for t in np.linspace(0,pi,9)];platte2d([(x,z-.03) for x,z in B(b+.12,h+.09)],.1,creme,.012,e);platte2d(B(b,h),.13,m or licht,.003,e);[Netz().box((x,-.07,h*.46),(.022,.03,h*.9)).ob(eisen,0,1,True,e) for x in(-b/6,b/6)];[Netz().box((0,-.07,h*q),(b*.97,.03,.022)).ob(eisen,0,1,True,e) for q in(.25,.5,.75)]
def tor_(par,M,b=.8,h=1.0,m=None):
    e=leer(M,par);B=lambda b_,h_:[(-b_/2,0),(b_/2,0)]+[(b_/2*cos(t),h_-b_/2+b_/2*sin(t)) for t in np.linspace(0,pi,11)];platte2d(B(b+.26,h+.13),.18,messing,.025,e);platte2d(B(b,h),.24,m or rotk,.01,e);Netz().box((0,-.13,h*.46),(.03,.02,h*.86)).ob(eisen,0,1,True,e);[kugel((k*x,-.135,z),.026,messing,e,n=8) for k in(-1,1) for x in(b*.12,b*.38) for z in(h*.15,h*.4,h*.62)]
def lampe(x,y,h=1.15,par=None):# Gaslaterne
    e=leer(T(x,y,0),par);drehk([(.13,0),(.1,.1),(.04,.16),(.035,h)],eisen,10,.01,e);[drehk([(.045,z),(.06,z+.03),(.045,z+.06)],messing,10,0,e) for z in(.35,h-.12)];kugel((0,0,h+.13),.15,licht,e,n=18);drehk([(.16,h+.2),(.06,h+.32),(.02,h+.4)],messing,14,.005,e);drehk([(.09,h-.02),(.13,h+.03)],messing,14,0,e);FL.append((x,y,h+.13,.5,par))
def mansarde(par,x,y,z,w,d,h,m=None):# Blechdach mit Knick und Messinggrat
    e=leer(T(x,y,z),par);n=Netz();R=[(1.06,0),(.84,.62),(.42,1.0)];v=[(sx*w/2*q,sy*d/2*q,t*h) for q,t in R for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))];n.add(v,[(i*4+j,i*4+(j+1)%4,i*4+4+(j+1)%4,i*4+4+j) for i in range(2) for j in range(4)]+[(8,9,10,11),(3,2,1,0)]).ob(m or patina,.02,1,False,e);[rohr([v[j],v[4+j],v[8+j]],.035,messing,6,e,None,1) for j in range(4)];[rohr([v[i*4+j],v[i*4+(j+1)%4]],.03,messing,6,e,None,1) for i in(0,1,2) for j in range(4)]
    for s in(-1,1):# Falze
        for i in range(1,int(w/.3)):q=-1+2*i/int(w/.3);rohr([(q*w/2*1.05,s*d/2*1.05,.02),(q*w/2*.85,s*d/2*.85,.62*h)],.014,m or patina,5,e,None,1)
def kuppel(par,x,y,z,r,m=None,h=.75):drehk([(r*cos(t),r*h*sin(t)) for t in np.linspace(0,pi/2-.02,10)],m or patina,36,0,par,T(x,y,z));[rohr([(r*1.01*cos(t)*cos(a),r*1.01*cos(t)*sin(a),r*h*1.01*sin(t)) for t in np.linspace(0,pi/2,9)],.022,messing,6,par,T(x,y,z),1) for a in np.arange(0,6.28,pi/4)];torus(r*1.02,.05,messing,par,T(x,y,z),40,8)
def saege(par,x,y,z,w,d,n_=3,h=.42):# Sheddach
    t=w/n_
    for i in range(n_):x0=x-w/2+i*t;Netz().add([(x0,y-d/2,z),(x0+t,y-d/2,z),(x0+t*.12,y-d/2,z+h),(x0,y+d/2,z),(x0+t,y+d/2,z),(x0+t*.12,y+d/2,z+h)],[(0,1,2),(5,4,3),(1,4,5,2),(0,2,5,3),(0,3,4,1)]).ob(patina,.012,1,False,par);Netz().box((x0+t*.045,y,z+h*.5),(.04,d*.86,h*.62),T(ry=0)).ob(licht,0,1,True,par);rohr([(x0+t*.12,y-d/2,z+h),(x0+t*.12,y+d/2,z+h)],.028,messing,6,par,None,1)
def kessel(par,x,y,z,r,l,rz=0):# liegender Dampfkessel
    e=leer(T(x,y,z,0,0,rz),par);drehk([(1e-4,-l/2-r*.35),(r*.7,-l/2-r*.2),(r,-l/2),(r,l/2),(r*.7,l/2+r*.2),(1e-4,l/2+r*.35)],kupfer,28,0,e,T(rx=0,ry=pi/2));[torus(r*1.02,.035,messing,e,T(q*l,0,0,0,pi/2,0),30,8) for q in(-.42,0,.42)];[Netz().box((q*l,0,-r*.9),(.12,r*1.5,.3)).ob(eisen,.02,2,True,e) for q in(-.36,.36)];kugel((0,0,r*1.05),r*.3,messing,e,n=14);return e
def kante5(par,z,r,x=0,y=0):torus(r,.03,messing,par,T(x,y,z,.14,.1,0),64,8);torus(r*1.08,.016,glut_,par,T(x,y,z,-.12,.12,0),64,6)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Uhrturm-Rathaus, Wahrzeichen: Kristall als Energiekern
    S(1);werkhof(2.75,st);g=leer(VIERTEL);h=[1.3,1.45,1.6,1.7,1.8][st-1];S(2);bau(g,0,.5,.06,2.4,1.8,h);tor_(g,T(0,-.42,.08),.78,1.05);[bogenf(g,T(k*.8,-.42,.4),.36,.78) for k in(-1,1)];[bogenf(g,T(1.2,y,.4,0,0,pi/2),.36,.78) for y in(.15,.85)];mansarde(g,0,.5,h+.12,2.4,1.8,.6);z=h+.72;S(3)
    def kern(z,s):# Kristall im Glaskolben
        drehk([(.42*s,0),(.36*s,.12*s),(.3*s,.16*s)],messing,24,.01,g,T(0,.5,z));kristall((0,.5,z+.14*s),.2*s,.85*s,blau,g,(0,0,0),6,.45);[rohr([(.36*s*cos(a),.5+.36*s*sin(a),z+.1*s),(.5*s*cos(a),.5+.5*s*sin(a),z+.55*s),(.3*s*cos(a),.5+.3*s*sin(a),z+1.05*s),(0,.5,z+1.15*s)],.03*s,messing,7,g) for a in[pi/4+i*pi/2 for i in range(4)]];drehk([(.1*s,1.1*s),(.12*s,1.18*s),(.02,1.32*s)],messing,14,0,g,T(0,.5,z))
    if st==1:kern(z,.75)
    else:
        H=[0,.95,1.25,1.5,1.7][st-1];bau(g,0,.5,z-.12,1.15,1.05,H,None,False);uhr(g,T(0,-.06,z+H*.5),.36 if st>2 else .3);uhr(g,T(.6,.5,z+H*.5,0,0,pi/2),.36 if st>2 else .3);kuppel(g,0,.5,z+H-.03,.6,None,.45);kern(z+H+.2,[0,.8,.95,1.15,1.35][st-1])
        [schlot(g,k*.95,1.15,h+.5,[0,.75,1.05,1.3,1.5][st-1],.15) for k in((-1,1) if st>2 else (1,))]
    if st>2:S(5);[bau(g,k*1.65,.1,.06,.75,1.0,1.05) or mansarde(g,k*1.65,.1,1.17,.75,1.0,.4,kupfer) or rundf(g,T(k*1.65,-.42,.72),.2) for k in(-1,1)];rad(g,T(-.8,-.5,h-.02,pi/2,0,0),.3,.09)
    if st>3:S(6);[lampe(k*1.0,-1.75,1.15,g) for k in(-1,1)];[rohrl(g,[(k*2.05,.35,.1),(k*2.05,.35,1.5),(k*1.25,.6,1.9)],.07) for k in(-1,1)];rad(g,T(.86,-.5,h+.0,pi/2,0,.2),.36,.09,kupfer);[stand(g,k*1.55,-1.3,1.6,rot) for k in(-1,1)]
    if st>4:S(7);kante5(g,z+2.75,1.1,0,.5);[schlot(g,k*1.65,.45,1.4,1.5,.14) for k in(-1,1)];rad(g,T(0,-.1,z+.05,pi/2,0,0),.0001) if 0 else None;[tesla(g,k*2.05,-.75,1.5) for k in(-1,1)]
def uhr(par,M,r):e=leer(M,par);drehk([(r*1.18,-.05),(r*1.18,.04),(r,.07)],messing,32,.01,e,T(rx=pi/2));drehk([(r,.076),(1e-4,.08)],licht,32,0,e,T(rx=pi/2));[Netz().box((0,-.085,r*.82),(.03,.02,r*.16),T(ry=i*pi/6)).ob(eisen,0,1,True,e) for i in range(12)];Netz().box((0,-.1,r*.3),(.045,.02,r*.62),T(ry=-.9)).ob(eisen,0,1,True,e);Netz().box((0,-.1,r*.38),(.03,.02,r*.8),T(ry=.6)).ob(eisen,0,1,True,e);kugel((0,-.1,0),.04,messing,e,n=10)
def tesla(par,x,y,h):e=leer(T(x,y,0),par);drehk([(.2,0),(.16,.12),(.08,.2),(.07,h)],eisen,14,.01,e);[torus(.12,.028,kupfer,e,T(0,0,z),18,6) for z in np.arange(.3,h-.1,.085)];kugel((0,0,h+.12),.17,messing,e,n=18);[rohr([(0,0,h+.2),(.2*cos(a),.2*sin(a),h+.36),(.16*cos(a+.7),.16*sin(a+.7),h+.5),(.34*cos(a+.3),.34*sin(a+.3),h+.62)],.014,blauf,5,e,None,1) for a in(0,2.1,4.2)]
def buch3(par,M,s=1):# Buch aus Messing und Papier
    b=leer(M@T(s=s),par)
    for k in(-1,1):
        Netz().box((k*.5,0,-.04),(1.08,1.36,.08),T(ry=-k*.2)).ob(messing,.02,2,True,b);Netz().box((k*.5,0,.0),(1.02,1.28,.06),T(ry=-k*.2)).ob(holzr,.02,2,True,b)
        for i in range(4):Netz().box((k*(.47-.01*i),0,.07+i*.05),(.9-.03*i,1.14,.045),T(ry=-k*(.2-.03*i))).ob(weissf,.012,1,True,b)
        [Netz().box((k*.47,.4-.2*i,.29),(.6 if i%2 else .45,.05,.02),T(ry=-k*.1)).ob(glut_,.004,1,True,b) for i in range(5)]
@geb
def bib(st):# Druckerei und Sternwarte, Wahrzeichen: Buch
    S(11);werkhof(2.45,st);g=leer(VIERTEL);h=[1.2,1.35,1.5,1.6,1.7][st-1];S(12);bau(g,0,.4,.06,2.3,1.6,h);tor_(g,T(0,-.42,.08),.62,.95,holzr);[bogenf(g,T(k*.74,-.42,.38),.4,.82) for k in(-1,1)];[bogenf(g,T(1.15,y,.38,0,0,pi/2),.36,.8) for y in(.1,.75)];S(13)
    if st<3:mansarde(g,0,.4,h+.12,2.3,1.6,.5,kupfer);drehk([(.3,0),(.2,.3)],messing,16,.01,g,T(0,.4,h+.6));buch3(g,T(0,.4,h+1.35,.55,0,0),[.8,.95][st-1])
    else:
        drehk([(.95,0),(.95,.45+.1*st),(1.0,.5+.1*st)],ziegel,36,.01,g,T(0,.4,h+.05));[rundf(g,T(.95*cos(a),.4+.95*sin(a),h+.42,0,0,a+pi/2),.17) for a in(-pi/2,-pi/2+.8,-pi/2-.8,0)];z=h+.55+.1*st;kuppel(g,0,.4,z,.98,None,.72);drehk([(.2,0),(.2,.12),(.12,.2)],messing,18,.01,g,T(0,.4,z+.68));buch3(g,T(0,.4,z+1.35,.55,0,0),[.85,.98,1.12][st-3])
        t=leer(T(.62,-.1,z+.3,-.7,0,.6),g);drehk([(.13,0),(.13,.5),(.17,.52),(.17,1.0),(.2,1.04),(.2,1.12)],messing,20,.01,t);drehk([(1e-4,1.1),(.17,1.1)],blauf,20,0,t)
    if st>1:S(14);p=leer(T(-1.55,-1.05,0,0,0,.3),g);Netz().box((0,0,.3),(.75,.5,.5)).ob(eisen,.03,2,True,p);[drehk([(.13,-.3),(.13,.3)],(kupfer,messing)[i],18,.01,p,T(0,-.1+.22*i,.68,0,pi/2,0)) for i in(0,1)];Netz().box((.0,-.42,.52),(.5,.4,.02)).ob(weissf,0,1,True,p);rad(p,T(.42,0,.55,0,pi/2,0),.24,.07);tafel_(g,1.6,-1.1,1)
    if st>3:S(15);schlot(g,-.95,1.0,h,1.35,.16);schlot(g,.95,1.0,h,1.1,.16);[lampe(k*.72,-1.6,1.1,g) for k in(-1,1)];rohrl(g,[(-1.35,.6,.1),(-1.35,.6,1.1),(-1.1,.6,1.3)],.06)
    if st>4:S(16);kante5(g,h+2.5,1.25,0,.4);[bau(g,k*1.5,.75,.06,.6,.8,1.0) or kuppel(g,k*1.5,.75,1.1,.4,kupfer,.8) for k in(-1,1)];rad(g,T(-.55,-.52,h+.18,pi/2,0,0),.3,.08);rad(g,T(-.12,-.52,h+.32,pi/2,0,.2),.22,.08,kupfer)
def maske3(par,M,s=1,m=None,froh=0):e=leer(M@T(s=s),par);maske(e,Matrix.Identity(4),m or creme,kupfer,1,froh);torus(.62,.05,eisen,e,T(0,.05,0,pi/2,0,0,(.85,1.2,1)),36,8);[kugel((.55*cos(a),-.02,.74*sin(a)),.035,kupfer,e,n=8) for a in np.arange(0,6.28,.63)]
@geb
def oper(st):# Varieté mit Glühbirnen, Wahrzeichen: Masken
    S(21);werkhof(2.6,st);g=leer(VIERTEL);h=[1.5,1.65,1.8,1.95,2.1][st-1];b=[2.2,2.5,2.7,2.8,2.8][st-1];S(22);bau(g,0,.75,.06,b,1.35,h);k_=Netz();[k_.box((0,-.25-.1*i,.2-.06*i),(1.7+.3*i,.7,.12)) for i in range(3)];k_.ob(beton,.02,2,True,g);vorhang(g,0,.0,.3,1.25,h-.45,rot)
    B=[(-.75,0),(-.75,h-.5)]+[(.75*cos(t),h-.5+.45*sin(t)) for t in np.linspace(pi,0,13)]+[(.75,h-.5),(.75,0)];rohr([(x,-.0,.28+z) for x,z in B],.085,messing,10,g,None,1);kugeln([(x*1.02,-.1,.28+z,.05) for x,z in B[2:-2]]+[(s*.76,-.1,.35+.2*i,.05) for s in(-1,1) for i in range(int((h-.6)/.2))],.05,licht,g);[bogenf(g,T(s*(b/2-.32),.06,.5),.3,.8) for s in(-1,1)]
    z=h+.12;platte2d([(-b/2-.05,0),(-b/2-.05,.25),(-b*.28,.45),(0,.75),(b*.28,.45),(b/2+.05,.25),(b/2+.05,0)],.28,creme,.03,g,T(0,.12,z));rohr([(x,-.04,z+q) for x,q in((-b/2-.05,.25),(-b*.28,.45),(0,.75),(b*.28,.45),(b/2+.05,.25))],.05,messing,8,g,None,1);mansarde(g,0,.85,z,b*.98,1.2,.55,kupfer);S(23);s=[.75,.85,.9,1.05,1.25][st-1];maske3(g,T(0,.05,z+.85+.55*s,-.05,0,0),s)
    if st>1:[maske3(g,T(q*(b/2-.25),.0,z+.72,-.05,-q*.1,0),.5,(kupfer,patina)[q>0],q>0) for q in(-1,1)]
    if st>2:S(24);lampen([(-b/2,-.0),(b/2,-.0)],z+.06,licht,.055,.2,False,g);[lampe(q*1.55,-1.5,1.15,g) for q in(-1,1)];gr=leer(T(-1.75,-.55,0),g);Netz().box((0,0,.3),(.5,.5,.5)).ob(holzr,.03,2,True,gr);trichter(gr,T(.05,0,.55),.55)
    if st>3:S(25);[drehk([(.42,.06),(.42,h+.6),(.48,h+.66)],ziegel,28,.01,g,T(q*(b/2+.2),.9,0)) and kuppel(g,q*(b/2+.2),.9,h+.68,.48,None,.95) for q in(-1,1)];[rundf(g,T(q*(b/2+.2),.47,h*.75),.17) for q in(-1,1)];rad(g,T(-.62,-.06,z+.3,pi/2,0,0),.24,.07,kupfer);rad(g,T(.62,-.06,z+.3,pi/2,0,0),.24,.07,kupfer)
    if st>4:S(26);kante5(g,z+2.2,1.0,0,.05);[scheinw(g,q*2.0,-.9,q) for q in(-1,1)];[schlot(g,q*.9,1.3,h+.4,1.0,.13) for q in(-1,1)]
def trichter(par,M,s=1,m=None):e=leer(M@T(s=s),par);rohr([(0,.1,0),(0,.3,.35),(0,.2,.7),(0,-.05,.9)],.06,messing,10,e);drehk([(.06,0),(.09,.15),(.2,.38),(.42,.56),(.6,.62),(.58,.65),(.38,.58),(.16,.4)],m or messing,30,0,e,T(0,-.03,.9,1.15,0,0));drehk([(.15,.38),(1e-4,.36)],tief,18,0,e,T(0,-.03,.9,1.15,0,0))
def scheinw(par,x,y,q):e=leer(T(x,y,0),par);[rohr([(0,0,.75),(.25*cos(a),.25*sin(a),0)],.03,eisen,6,e,None,1) for a in(0,2.1,4.2)];d=leer(T(0,0,.85,.75,0,q*.3),e);drehk([(.1,-.2),(.24,-.1),(.26,.18)],eisen,20,.01,d);drehk([(1e-4,.17),(.23,.17)],licht,20,0,d);torus(.26,.03,messing,d,T(0,0,.18),24,6)
def hantel3(par,M,r,l):
    e=leer(M,par);rohr([(-l/2-.1,0,0),(l/2+.1,0,0)],r*.14,stahl,12,e,None,1)
    for k in(-1,1):rad(e,T(k*l*.33,0,0,0,pi/2,0),r,r*.3,eisen,14,3,messing);drehk([(r*.7,-r*.12),(r*.74,0),(r*.7,r*.12)],kupfer,28,.02*r,e,T(k*(l*.33+r*.32),0,0,0,pi/2,0));torus(r*.5,r*.06,messing,e,T(k*(l*.33+r*.45),0,0,0,pi/2,0),30,6)
@geb
def halle(st):# Kraftwerk, Wahrzeichen: Hantel aus Zahnrädern
    S(31);werkhof(2.5,st);g=leer(VIERTEL);h=[1.05,1.2,1.35,1.5,1.6][st-1];b=[2.0,2.3,2.6,2.7,2.7][st-1];S(32);bau(g,0,.5,.06,b,1.6,h);saege(g,0,.5,h+.12,b*.98,1.62,3 if st<3 else 4);tor_(g,T(-.35,-.32,.08),1.0,h*.8,eisen);bogenf(g,T(.75 if b<2.5 else .85,-.32,.4),.42,h*.6);[bogenf(g,T(b/2,y,.35,0,0,pi/2),.4,h*.62) for y in(.15,.85)];S(33);s=[.5,.6,.7,.82,.95][st-1];[rohr([(x,.5,h+.2),(x,.5,h+.55+s)],.06,messing,8,g,None,1) for x in(-.3,.3)];hantel3(g,T(0,.5,h+.62+s,0,0,-.75),s,s*2.5)
    hantel3(g,T(1.0,-1.35,.34,0,0,-.5),.3,.95)
    if st>1:S(34);kessel(g,-1.35,-1.15,.5,.32,.8,.35);schlot(g,-b/2+.15,1.05,h,1.0+.15*st,.16)
    if st>2:S(35);k=leer(T(1.75,.0,0),g);Netz().box((0,0,.12),(.6,.6,.24)).ob(beton,.02,2,True,k);[drehk([(.05,.2),(.05,1.5)],stahl,10,0,k,T(x,0,0)) for x in(-.22,.22)];Netz().box((0,0,1.5),(.62,.3,.16)).ob(eisen,.03,2,True,k);Netz().box((0,0,.85),(.55,.34,.3)).ob(rotk,.04,2,True,k);drehk([(.09,1.0),(.09,1.7)],messing,14,.01,k);rad(k,T(0,-.25,1.5,pi/2,0,0),.2,.06)
    if st>3:S(36);schlot(g,b/2-.15,1.05,h,1.75,.18);[lampe(x,-1.75,1.1,g) for x in(-.9,.25)];rad(g,T(-1.05,-.42,h+.02,pi/2,0,0),.34,.09);rad(g,T(-.52,-.42,h+.2,pi/2,0,.2),.24,.09,kupfer)
    if st>4:S(37);kante5(g,h+1.55,1.35,0,.5);[tesla(g,q*2.0,-.8 if q<0 else -.95,1.35) for q in(-1,1)];schlot(g,0,1.2,h+.2,1.9,.15)
def pokal3(par,M,m2):p=leer(M,par);[drehk([(q,z),(q*.95,z+.16)],eisen,24,.03,p) for q,z in((.66,.12),(.48,.28))];rad(p,T(0,0,.5),.5,.1,messing,16);drehk([(.24,.54),(.1,.64),(.08,.84),(.2,.96),(.46,1.17),(.53,1.57),(.56,1.74),(.48,1.74),(.42,1.47),(.1,1.17)],messing,36,.01,p);[torus(q,.025,kupfer,p,T(0,0,z),36,6) for q,z in((.5,1.35),(.545,1.6))];[rohr([V((cos(pi/4),sin(pi/4),0))*(k*x)+V((0,0,z)) for x,z in((.48,1.62),(.85,1.67),(.82,1.27),(.42,1.17))],.05,kupfer,10,p) for k in(-1,1)];return p
@geb
def arena(st):# Stahlarena, Wahrzeichen: Pokal
    S(41);werkhof(2.8,st);cam=-pi/4;n=Netz();n.prisma(ngon(36,1.5),.1,.15);n.ob(sand,.02);torus(1.5,.06,eisen,None,T(0,0,.16),60,8);torus(1.02,.022,weissf,None,T(0,0,.155),60,6);S(42)
    for r,z in[(1.85,.32),(2.1,.6),(2.35,.9),(2.58,1.2)][:min(4,st)]:
        for i in range(18):a=cam+.62+(i+.5)*(2*pi-1.24)/18;Netz().box((0,0,z),(.26,2*pi*r/18*.8,.07),T(r*cos(a),r*sin(a),.08,0,0,a)).ob((holzr,rotk)[int(z*10)%2],.015,1,True);[rohr([(r*cos(a+q),r*sin(a+q),.1),(r*cos(a+q),r*sin(a+q),z+.05)],.025,eisen,6,None,None,1) for q in(-.12,.12)]
    if st>1:# Tor aus Fachwerk
        e=leer(T(rz=cam+pi/2)@T(0,-1.95,0));[Netz().box((k*.72,0,.7),(.28,.36,1.4)).ob(ziegel,.02,2,True,e) for k in(-1,1)];Netz().box((0,0,1.42),(1.9,.4,.2)).ob(eisen,.03,2,True,e);rohr([(.85*cos(t),-.05,1.5+.42*sin(t)) for t in np.linspace(0,pi,13)],.05,messing,8,e,None,1);rad(e,T(0,-.08,1.62,pi/2,0,0),.27,.09)
    if st>2:# Trägerkranz
        S(44);H=[0,0,1.55,1.85,2.05][st-1];k=14
        for i in range(k+1):
            a=cam+.75+i*(2*pi-1.5)/k;p=lambda q,z:(2.76*cos(q),2.76*sin(q),z);rohr([p(a,.1),p(a,H)],.055,eisen,8,None,None,1)
            if i<k:b=a+(2*pi-1.5)/k;[rohr([p(a,z),p(b,z)],.045,eisen if z<H else messing,8,None,None,1) for z in(H*.52,H)];rohr([p(a,.15),p(b,H*.5)],.028,kupfer,6,None,None,1);rohr([p(b,.15),p(a,H*.5)],.028,kupfer,6,None,None,1);kugel(p((a+b)/2,H+.02),.07,licht,n=12) if st>3 else 0
            if st>3 and i%4==1:rohr([p(a,H),p(a,H+.75)],.03,messing,6,None,None,1);e=leer(T(*p(a,H+.73),0,0,pi/4));wimpel(e,(0,0,0),.55,.32,(rot,blau_)[i%8==1])
    S(46);s=[.68,.78,.9,1.02,1.18][st-1];p=pokal3(None,T(s=s),0);kristall((0,0,1.45),.24,[.5,.6,.75,.95,1.1][st-1],glut_ if st<5 else blau,p,(0,0,0),6,.45)
    if st>4:S(47);kante5(None,2.75,.95);[flut(2.75*cos(cam+q),2.75*sin(cam+q),3.1,cam+q) for q in(1.3,-1.3,2.5,-2.5)];[lampe(2.35*cos(cam+q),2.35*sin(cam+q),1.0) for q in(-.45,.45)]
def flut(x,y,h,a):# Flutlichtmast
    e=leer(T(x,y,0,0,0,a+pi/2));[rohr([(k*.12,q*.12,0),(k*.06,q*.06,h)],.028,eisen,6,e,None,1) for k in(-1,1) for q in(-1,1)];[rohr([(-.11,-.11,z),(.11,.11,z+.25)],.018,eisen,5,e,None,1) for z in np.arange(.2,h-.3,.5)];d=leer(T(0,-.05,h+.1,-.35+pi,0,0),e);Netz().box((0,0,0),(.75,.12,.42)).ob(eisen,.02,2,True,d);[drehk([(.085,.0),(1e-4,.02)],licht,14,0,d,T(x_,.07,z_,-pi/2,0,0)) for x_ in(-.24,0,.24) for z_ in(-.1,.1)]
@geb
def dojo(st):# Uhrwerk-Tempel, Wahrzeichen: Yin und Yang im Zahnrad
    S(51);werkhof(2.45,st);e=leer(VIERTEL);n=Netz();n.prisma(ngon(30,.6,0,0,-1.5),.07,.14);n.ob(sand,.01,1,True,e);rad(e,T(0,-1.5,.13),.62,.06,kupfer,18,3) if st>3 else torus(.6,.04,kupfer,e,T(0,-1.5,.14),40,6);[kugel((.05*(i%2),-1.5,z),s,beton,e,(1.25,1.1,.75),14) for i,(s,z) in enumerate(((.17,.23),(.13,.43),(.09,.58)))];S(52);f=leer(T(0,.45,0),e);Netz().box((0,0,.2),(2.6,2.3,.3)).ob(beton,.04,2,True,f);k=Netz();[k.box((0,-1.2-.18*i,.2-.1*i),(.9,.22,.13)) for i in range(2)];k.ob(eisen,.02,2,True,f)
    def stock(z,w,h,tu):
        Netz().box((0,0,z+h/2),(w*1.7,w*1.6,h)).ob(creme,.02,2,True,f);[rohr([(x*w*.88,y*w*.83,z),(x*w*.88,y*w*.83,z+h)],.07,eisen,10,f,None,1) for x in(-1,-.4,.4,1) for y in(-1,1)];Netz().box((0,0,z+h*.93),(w*1.86,w*1.76,.1)).ob(messing,.02,2,True,f)
        if tu:Netz().box((0,-w*.81,z+h*.42),(w*.62,.06,h*.8)).ob(licht,.01,1,True,f);[Netz().box((x*w*.62,-w*.845,z+h*.42),(.03,.03,h*.8)).ob(holzr,0,1,True,f) for x in np.linspace(-.5,.5,5)]
        else:[rundf(f,T(x*w*.55,-w*.82,z+h*.48),h*.27) for x in(-1,0,1)]
        [rundf(f,T(w*.86,y*w*.4,z+h*.48,0,0,pi/2),h*.27) for y in(-1,1)]
    L=[[(.35,.85,.85)],[(.35,1.05,1.0)],[(.35,1.08,1.0),(2.0,.72,.62)],[(.35,1.1,1.0),(2.0,.78,.64),(3.1,.5,.5)],[(.35,1.15,1.05),(2.05,.84,.66),(3.17,.56,.52)]][st-1]
    for i,(z,w,h) in enumerate(L):stock(z,w,h,i==0);dh=[.85,.62,.55][i];pagode(z+h,w*1.32,dh,f,patina if i%2==0 else kupfer);z=z+h+dh
    s=[.8,.95,1.0,1.05,1.25][st-1];rohr([(0,0,z-.1),(0,0,z+.2)],.05,messing,8,f,None,1);rad(f,T(0,.04,z+.15+.52*s,pi/2,0,0),.62*s,.1,messing,16,2);yinyang(f,T(0,-.06,z+.15+.52*s),s*.95)
    if st>1:q=leer(T(1.65,-.95,0,0,0,-.2),e);[rohr([(x,0,0),(x,0,1.35)],.06,eisen,8,q,None,1) for x in(-.5,.5)];rohr([(-.65,0,1.38),(.65,0,1.38)],.06,messing,8,q,None,1);drehk([(.36,-.03),(.38,0),(.36,.03)],kupfer,30,.01,q,T(0,0,.82,pi/2,0,0));kugel((0,-.02,.82),.11,messing,q,(1,.5,1))
    if st>2:[lampe(k_*1.0,-2.0,.8,e) for k_ in(-1,1)];rohrl(e,[(-1.35,1.3,.1),(-1.35,1.3,1.2),(-1.05,1.0,1.35)],.07)
    if st>3:[kessel(e,-1.75,-.55,.42,.26,.6,1.3)];[stand(e,k_*1.95,.95,2.0,rot if k_<0 else patina) for k_ in(-1,1)]
    if st>4:kante5(f,z+.75,1.0);q=leer(T(0,-2.25,0),e);[drehk([(.12,0),(.1,1.8)],kupfer,14,.01,q,T(x,0,0)) for x in(-.8,.8)];rohr([(-1.25,0,2.05),(-.6,0,1.89),(.6,0,1.89),(1.25,0,2.05)],.1,eisen,10,q);rohr([(-1.3,0,2.18),(-.6,0,2.0),(.6,0,2.0),(1.3,0,2.18)],.06,messing,10,q);rad(q,T(0,0,1.62,pi/2,0,0),.24,.08)
def kiste3(k,s):kiste(k,s);e=leer(T(s=s),k);rad(e,T(0,-.38,.42,pi/2,0,0),.17,.05,kupfer,10,3);[torus(.1,.03,messing,e,T(x*.53,0,.3,0,pi/2,0),16,6) for x in(-1,1)]
@geb
def schatz(st):# Tresorwerk, Wahrzeichen: Truhe
    S(61);werkhof(2.5,st);g=leer(VIERTEL);h=[1.2,1.35,1.5,1.65,1.75][st-1];w=[1.9,2.1,2.3,2.4,2.4][st-1];S(62);n=Netz();n.box((0,.45,h/2+.06),(w,1.7,h));n.ob(eisen,.06,2,True,g);P=[(-w/2,-.4),(w/2,-.4),(w/2,1.3),(-w/2,1.3)];[leiste(P,z,.12,.1,messing,.02,g) for z in(.1,h-.1)];[kugeln([(x,-.42,z,.04) for x in np.arange(-w/2+.15,w/2,.22)],.04,kupfer,g) for z in(.35,h-.25)]
    t=leer(T(0,-.5,.78),g);rad(t,T(0,.02,0,pi/2,0,0),.68,.1,messing,20,1);drehk([(.5,-.12),(.5,.16),(.42,.19)],stahl,36,.02,t,T(rx=pi/2));torus(.24,.035,messing,t,T(0,-.24,0,pi/2,0,0),30,8);[rohr([(0,-.24,0),(.3*cos(a),-.24,.3*sin(a))],.026,kupfer,6,t,None,1) for a in[i*pi/3 for i in range(6)]];kugel((0,-.25,0),.08,glut_ if st>2 else kupfer,t,n=14)
    S(63);muenzen(1.0,-1.3,.08,.35+.05*st,.2+.05*st,40+30*st,g);muenzen(-1.05,-1.35,.08,.25+.05*st,.14+.05*st,25+20*st,g) if st>1 else 0;s=[1.1,1.25,1.4,1.55,1.7][st-1];z=h+.1
    if st>2:Netz().box((0,.45,h+.25),(1.75,1.35,.35)).ob(ziegel,.03,2,True,g);leiste([(-.88,-.22),(.88,-.22),(.88,1.12),(-.88,1.12)],h+.4,.07,.1,messing,.015,g);z=h+.46;[rad(g,T(q*1.0,-.32,h+.2,pi/2,0,0),.27,.08,kupfer) for q in(-1,1)]
    kiste3(leer(T(0,.45,z),g),s)
    if st>1:rohrl(g,[(-w/2-.12,.2,.1),(-w/2-.12,.2,h*.7),(-w/2+.05,.2,h*.7)],.06);rohrl(g,[(w/2+.12,.6,.1),(w/2+.12,.6,h*.8),(w/2-.05,.6,h*.8)],.06)
    if st>3:# Laufkran
        S(64);H=h+1.9;[rohr([(q*1.55,.45,0),(q*1.55,.45,H)],.07,eisen,8,g,None,1) for q in(-1,1)];rohr([(-1.7,.45,H),(1.7,.45,H)],.08,messing,8,g,None,1);Netz().box((.5,.45,H-.08),(.3,.3,.2)).ob(rotk,.03,2,True,g);rohr([(.5,.45,H-.1),(.5,.45,H-.45)],.02,stahl,5,g,None,1);torus(.09,.03,stahl,g,T(.5,.45,H-.52,pi/2,0,0),16,6);[lampe(q*.85,-1.8,1.05,g) for q in(-1,1)]
    if st>4:S(65);[schlot(g,q*(w/2-.1),1.1,h,1.7,.15) for q in(-1,1)];kante5(g,z+.55,1.35,0,.45);[tesla(g,q*2.0,-.7,1.3) for q in(-1,1)]
@geb
def farm(st):# Gewächshaus und Wasserturm, Wahrzeichen: Apfel
    S(71);werkhof(2.6,st);g=leer(VIERTEL)
    def beet3(x,y,l,art):
        Netz().box((x,y,.16),(l,.36,.24)).ob(kupfer,.03,2,True,g);Netz().box((x,y,.27),(l-.08,.28,.04)).ob(erde,.01,1,True,g)
        for i in range(int(l/.22)):px=x-l/2+.13+i*.22;(ton(kugel((px,y,.36),.115,gruen,g,(1,1,.8),10),U(1,1.4)) if art else [rohr([(px+U(-.05,.05),y+U(-.1,.1),.28),(px+U(-.06,.06),y+U(-.12,.12),.7)],.014,stroh_,4,g,None,1) for _ in range(4)] and kugeln([(px+U(-.08,.08),y+U(-.1,.1),.7+U(-.05,.05),.045) for _ in range(5)],.04,ocker,g))
    S(72);beet3(.45,-1.8,1.7,1);beet3(.45,-1.3,2.0,0) if st>1 else 0;w,d,h=[(1.6,1.3,.85),(1.8,1.4,.95),(2.0,1.5,1.05),(2.1,1.6,1.1),(2.1,1.6,1.15)][st-1];S(73);x0=-.85;bau(g,x0,.5,.06,w,d,.4);y0,y1=.5-d/2,.5+d/2;X=np.linspace(x0-w/2+.05,x0+w/2-.05,6)
    glasd=mat('#bfeadf',.0,.06,0,5,0,None,0,var=0,coat=1,trans=.55,emi='#d8ffd0',es=.16);Netz().box((x0,.5,.5+h/2),(w-.12,d-.12,h)).ob(glasd,0,1,True,g);r_=d/2-.03;v=[(x,.5+r_*cos(t),.5+h+r_*.8*sin(t)) for x in(x0-w/2+.06,x0+w/2-.06) for t in np.linspace(0,pi,13)];Netz().add(v,[(i,i+1,14+i,13+i) for i in range(12)]+[tuple(range(12,-1,-1)),tuple(range(13,26))]).ob(glasd,0,1,True,g)
    [rohr([(x,y0+.03,.5)]+[(x,.5-(r_+.02)*cos(t),.5+h+(r_+.02)*.8*sin(t)) for t in np.linspace(0,pi,11)]+[(x,y1-.03,.5)],.03,messing,6,g,None,1) for x in X];[rohr([(X[0],.5-(r_+.02)*cos(t),.5+h+(r_+.02)*.8*sin(t)),(X[-1],.5-(r_+.02)*cos(t),.5+h+(r_+.02)*.8*sin(t))],.028,messing,6,g,None,1) for t in(0,pi/4,pi/2,pi*.75)];[busch(x,U(.3,.7),.4,None,g) for x in X[1:-1]];zt=.5+h+r_*.8;s=[.6,.7,.8,.92,1.08][st-1];drehk([(.24,0),(.16,.14)],messing,14,.01,g,T(x0,.5,zt));apfel(g,T(x0,.5,zt+.08,0,.08,0,s));torus(.4*s,.035,kupfer,g,T(x0,.5,zt+.12),24,6)
    if st>2:# Wasserturm
        S(75);q=leer(T(1.3,.75,0),g);H=[0,0,1.6,1.9,2.1][st-1];[rohr([(a*.5,b*.5,.05),(a*.38,b*.38,H)],.055,eisen,8,q,None,1) for a in(-1,1) for b in(-1,1)];[rohr([(-.46,-.46,z),(.42,-.42,z+.6)],.025,kupfer,5,q,None,1) for z in(.2,.9)];[rohr([(.46,-.46,z),(.42,.42,z+.6)],.025,kupfer,5,q,None,1) for z in(.2,.9)];drehk([(.55,H),(.62,H+.1),(.62,H+.85),(.55,H+.95)],holzr,24,.01,q);[torus(.63,.025,messing,q,T(0,0,H+z),32,6) for z in(.15,.5,.82)];kegel(q,0,0,H+.92,.66,.5,patina);rohrl(q,[(0,0,H),(0,-.0,.3)],.05)
    if st>1:S(76);z=leer(T(1.85,-.35,0,0,0,.3),g);Netz().box((0,0,.42),(.34,.75,.26)).ob(gruenm,.04,2,True,z);Netz().box((0,.25,.7),(.32,.3,.35)).ob(gruenm,.03,2,True,z);[rad(z,T(k*.26,.25,.3,0,pi/2,0),.3,.12,rotk,12,3) for k in(-1,1)];[rad(z,T(k*.22,-.28,.18,0,pi/2,0),.18,.1,rotk,10,3) for k in(-1,1)];rohr([(0,-.2,.5),(0,-.2,.95)],.045,eisen,8,z,None,1)
    if st>3:S(77);[kuerbis(x,y,s_,g) for x,y,s_ in((-1.75,-.75,1.0),(-1.35,-1.05,.8))];lampe(-.75,-1.65,1.05,g);apfelbaum(g,.35,1.6)
    if st>4:S(78);kante5(g,zt+.55,.95,x0,.5);schlot(g,-1.95,1.05,0,2.0,.15);rohrl(g,[(1.3,.1,.3),(.4,.1,.3),(.4,.3,.6)],.06)
@geb
def brunnen(st):# Pumpwerk, Wahrzeichen: Herz
    S(81);werkhof(2.35,st);e=leer(VIERTEL);R=[1.2,1.3,1.4,1.45,1.5][st-1];S(82);drehk([(R+.12,.08),(R+.12,.5),(R+.02,.55),(R-.1,.5),(R-.1,.2)],kupfer,48,.01,e);[torus(R+.12,.035,messing,e,T(0,0,z),60,8) for z in(.16,.5)];kugeln([((R+.13)*cos(a),(R+.13)*sin(a),.33,.04) for a in np.arange(0,6.28,.26)],.04,messing,e);drehk([(1e-4,.42),(R-.1,.42)],wasser,48,0,e);[torus(q,.018,weissf,e,T(0,0,.43),50,6) for q in(R*.45,R*.7)];drehk([(.42,.2),(.34,.6),(.2,.72),(.17,1.15),(.3,1.25)],eisen,24,.01,e);[torus(.19,.03,messing,e,T(0,0,z),20,6) for z in(.85,1.05)]
    def strahl(z,r,k):[rohr([(r*cos(a),r*sin(a),z),((r+.14)*cos(a),(r+.14)*sin(a),z+.1),((r+.32)*cos(a),(r+.32)*sin(a),z-.12),((r+.42)*cos(a),(r+.42)*sin(a),.44)],.04,wasser2,7,e) for a in[i*2*pi/k+.3 for i in range(k)]];kugeln([((r+.42)*cos(a)+U(-.06,.06),(r+.42)*sin(a)+U(-.06,.06),.46,.055) for a in[i*2*pi/k+.3 for i in range(k)] for _ in range(3)],.05,weissf,e);[rohrl(e,[(.15*cos(a),.15*sin(a),z-.12),(r*cos(a),r*sin(a),z)],.045) for a in[i*2*pi/k+.3 for i in range(k)]]
    strahl(1.05,.45,[4,5,6,6,8][st-1]);s=[.65,.8,.9,1.08,1.3][st-1];z=1.25;drehk([(.12,0),(.1,.2),(.22,.28)],messing,16,.01,e,T(0,0,z));herz2(e,T(0,0,z+.3+.6*s,0,0,0,s));[rohrl(e,[(k*.18*s,.12,z+.3+1.1*s),(k*.3*s,.15,z+.35+1.4*s),(k*.62*s,.15,z+.35+1.35*s)],.05*s) for k in(-1,1)]
    if st>1:S(83);[rad(e,T(k*1.72,-.55,.55,pi/2,0,0),.42,.1,(messing,kupfer)[k>0]) or Netz().box((k*1.72,-.4,.3),(.3,.2,.6)).ob(eisen,.03,2,True,e) for k in(-1,1)]
    if st>2:S(84);kessel(e,0,1.75,.55,.36,1.5);schlot(e,1.35,1.6,0,1.9,.14);rohrl(e,[(-.9,1.75,.55),(-1.5,1.4,.55),(-1.5,.5,.4)],.07);man(e,-.6,1.38,.95)
    if st>3:S(85);[(rohr([(k*1.9,.5,0),(k*1.9,.5,2.2),(k*1.2,.6,2.75),(0,.62,2.95)],.07,eisen,8,e)) for k in(-1,1)];lampen([(-1.1,.55),(1.1,.55)],2.72,licht,.06,.3,False,e);[lampe(k*1.2,-1.75,1.05,e) for k in(-1,1)]
    if st>4:S(86);kante5(e,z+.5+.6*s,1.15);schlot(e,-1.35,1.6,0,2.2,.14);[tesla(e,k*2.0,.0,1.3) for k in(-1,1)]
def man(par,x,y,z,r=.17):e=leer(T(x,y,z),par);rohr([(0,.15,-.35),(0,.05,0)],.03,messing,6,e,None,1);drehk([(r,-.04),(r,.04)],messing,24,.01,e,T(rx=pi/2));drehk([(1e-4,.05),(r*.85,.05)],weissf,24,0,e,T(rx=pi/2));Netz().box((0,-.065,r*.3),(.02,.02,r*.7),T(ry=.7)).ob(rotk,0,1,True,e)
@geb
def bank(st):# Prägewerk, Wahrzeichen: Goldmünze
    S(91);werkhof(2.5,st);g=leer(VIERTEL);h=[1.3,1.45,1.6,1.75,1.85][st-1];w=[2.0,2.2,2.3,2.4,2.4][st-1];S(92);bau(g,0,.55,.06,w,1.45,h);tor_(g,T(0,-.2,.08),.7,1.0,eisen);[bogenf(g,T(k*(w/2-.36),-.2,.42),.34,h*.55) for k in(-1,1)];[bogenf(g,T(w/2,y,.42,0,0,pi/2),.34,h*.55) for y in(.25,.85)];mansarde(g,0,.55,h+.12,w,1.45,.55,patina);z=h+.65;s=[.7,.8,.88,1.0,1.18][st-1]
    if st>2:drehk([(.62,0),(.62,.3+.08*st),(.68,.36+.08*st)],ziegel,28,.01,g,T(0,.55,z-.1));[rundf(g,T(.62*cos(a),.55+.62*sin(a),z+.2,0,0,a+pi/2),.14) for a in(-pi/2,-pi/2+.9,-pi/2-.9)];kuppel(g,0,.55,z+.22+.08*st,.68,kupfer,.35);z+=.45+.08*st
    drehk([(.3,-.05),(.2,.08),(.13,.2)],messing,20,.01,g,T(0,.55,z));rad(g,T(0,.6,z+.14+.95*s,pi/2,0,0),1.1*s,.1,kupfer,22,1);muenze(g,T(0,.5,z+.14+.95*s,0,0,0,s*.95),gold,goldd)
    S(93);muenzen(1.45,-1.35,.08,.3+.03*st,.2+.04*st,40+20*st,g)
    if st>1:p=leer(T(-1.5,-1.1,0,0,0,.2),g);Netz().box((0,0,.15),(.8,.6,.3)).ob(eisen,.03,2,True,p);[rohr([(x,0,.3),(x,0,1.3)],.05,stahl,8,p,None,1) for x in(-.3,.3)];Netz().box((0,0,1.35),(.85,.4,.18)).ob(eisen,.03,2,True,p);drehk([(.16,.62),(.16,.8),(.08,.85),(.08,1.55)],messing,18,.01,p);drehk([(.2,.3),(.2,.36)],gold,20,.005,p);rad(p,T(0,-.24,1.36,pi/2,0,0),.2,.06,kupfer)
    if st>2:# Förderband mit Münzen
        b=leer(T(.55,-1.75,0),g);Netz().box((0,0,.3),(1.5,.3,.08)).ob(eisen,.02,2,True,b);[drehk([(.07,-.17),(.07,.17)],messing,12,.005,b,T(x,0,.24,pi/2,0,0)) for x in(-.7,-.25,.25,.7)];[drehk([(.12,0),(.12,.04)],gold,16,.005,b,T(-.55+.28*i,0,.34)) for i in range(5)]
    if st>3:S(95);[schlot(g,k*(w/2-.15),1.05,h+.2,1.35,.16) for k in(-1,1)];[lampe(k*.8,-1.35,1.05,g) if k<0 else lampe(1.75,-.75,1.05,g) for k in(-1,1)];rad(g,T(-.75,-.3,h+.02,pi/2,0,0),.3,.08)
    if st>4:S(96);kante5(g,z+1.25,1.4,0,.5);[tesla(g,k*2.0,.0,1.4) for k in(-1,1)]
@geb
def radio(st):# Funkturm mit Grammophon-Trichter, Wahrzeichen: Horn
    S(101);werkhof(2.35,st);g=leer(VIERTEL);H=[1.7,2.2,2.7,3.1,3.4][st-1];S(102);bau(g,0,.45,.06,1.7,1.4,.8);tor_(g,T(0,-.26,.08),.5,.68,holzr);[rundf(g,T(k*.55,-.27,.5),.17) for k in(-1,1)];Netz().box((0,.45,.95),(1.8,1.5,.1)).ob(eisen,.02,2,True,g);a0=.62;f=lambda z:a0*(1-(z-.95)/(H-.95)*.6)
    [rohr([(x*a0,.45+y*a0,.95),(x*f(H),.45+y*f(H),H)],.05,eisen,8,g,None,1) for x in(-1,1) for y in(-1,1)];Z=np.linspace(.95,H,max(3,int((H-.95)/.55)+1))
    for z0,z1 in zip(Z,Z[1:]):
        for (ax,ay),(bx,by) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):p=lambda x,y,z:(x*f(z),.45+y*f(z),z);rohr([p(ax,ay,z0),p(bx,by,z1)],.024,kupfer,5,g,None,1);rohr([p(bx,by,z0),p(ax,ay,z1)],.024,kupfer,5,g,None,1);rohr([p(ax,ay,z1),p(bx,by,z1)],.034,messing,6,g,None,1)
    Netz().box((0,.45,H+.05),(.85,.85,.1)).ob(eisen,.02,2,True,g);s=[.9,1.0,1.1,1.25,1.4][st-1];Netz().box((0,.5,H+.25),(.5*s,.45*s,.35*s)).ob(holzr,.03,2,True,g);trichter(g,T(0,.55,H+.3),s)
    if st>1:S(103);rohr([(0,.75,H+.1),(0,.75,H+1.75)],.035,eisen,7,g,None,1);[torus(q,.022,messing,g,T(0,.75,H+z),24,6) for q,z in((.22,1.3),(.15,1.5),(.09,1.68))];kugel((0,.75,H+1.8),.08,rot,g,n=12);kessel(g,1.45,-.85,.42,.26,.6,-.3)
    if st>2:S(104);[trichter(g,T(k*.55,.2,H*.5,0,0,k*.7),.6,kupfer) for k in(-1,1)];r=leer(T(-1.45,-.95,0,0,0,.2),g);Netz().box((0,0,.35),(.7,.35,.7)).ob(holzr,.05,2,True,r);rundf(r,T(0,-.18,.42),.18);[kugel((x,-.2,.14),.045,messing,r,n=10) for x in(-.18,0,.18)]
    if st>3:S(105);[torus(q,.03,glut_,g,T(0,-.55-.28*i,H+1.25-.12*i,pi/2-.35,0,0),50,6) for i,q in enumerate((.5,.72,.95))];[lampe(k*.7,-1.6,1.05,g) for k in(-1,1)];[(lambda e:([rohr([(x*.18,y*.18,0),(x*.07,y*.07,1.9)],.028,eisen,6,e,None,1) for x in(-1,1) for y in(-1,1)],kugel((0,0,1.95),.09,rot,e,n=12)))(leer(T(k*1.6,1.0,0),g)) for k in(-1,1)];[rohr([(k*1.6,1.0,1.9),(k*.85,.8,H*.62),(0,.6,H)],.012,stahl,4,g) for k in(-1,1)]
    if st>4:S(106);kante5(g,H+1.1,1.15,0,.3);[tesla(g,k*1.85,-.1,1.3) for k in(-1,1)]
@geb
def kino(st):# Lichtspielpalast, Wahrzeichen: Filmrolle
    S(111);werkhof(2.6,st);g=leer(VIERTEL);b=[1.0,1.18,1.32,1.45,1.5][st-1];h=[1.3,1.55,1.75,1.9,2.0][st-1];y=.95;S(112);bau(g,0,y+.3,.06,b*2+.7,.75,h+.45);Netz().box((0,y-.12,.46+h/2),(b*2+.24,.1,h*.94+.12)).ob(messing,.03,2,True,g);lw=mat('#f4ead0',0,.6,0,4,0,None,.2,'#5a4a30',.05,emi='#ffe8b0',es=.55);Netz().box((0,y-.17,.46+h/2),(b*2,.1,h*.94-.1)).ob(lw,0,1,True,g)
    fg=lambda P,m,w=.035:rohr([(x,y-.25,z) for x,z in P],w,m,6,g,None,1);zc=.46+h/2# Stummfilm-Szene: Zug und Mond mit Rakete
    kugel((b*.5,y-.23,zc+h*.2),.26*h/2+.08,creme,g,(1,.2,1));fg([(b*.42,zc+h*.2),(b*.3,zc+h*.32)],eisen,.05);Netz().box((-b*.42,y-.24,zc-h*.22),(b*.62,.06,.2)).ob(eisen,.02,2,True,g);Netz().box((-b*.62,y-.24,zc-h*.08),(b*.2,.06,.24)).ob(eisen,.02,2,True,g);fg([(-b*.2,zc-h*.2),(-b*.2,zc-h*.02)],eisen,.05);[torus(.07,.022,eisen,g,T(-b*x,y-.26,zc-h*.33,pi/2,0,0),16,5) for x in(.62,.45,.28,.16)];[kugel((-b*.2+.09*i,y-.22,zc+h*.06+.07*i),.05+.018*i,dampf,g,(1,.3,1),10) for i in range(4)];fg([(-b*.95,zc-h*.38),(b*.95,zc-h*.38)],eisen,.02)
    if st>1:[vorhang(g,q*(b-.12),y-.3,.45,.4,h-.05,rot) for q in(-1,1)]
    S(113)
    for i in range([1,2,3,3,3][st-1]):[Netz().box((x,-.45-.5*i,.26),(.34,.34,.1)).ob(rotk,.04,2,True,g) or Netz().box((x,-.27-.5*i,.44),(.34,.09,.36)).ob(rotk,.04,2,True,g) or Netz().box((x,-.45-.5*i,.14),(.26,.26,.18)).ob(eisen,.01,1,True,g) for x in(-.85,-.42,0,.42,.85)]
    z=h+.55;platte2d([(-b-.45,0),(-b-.45,.22),(-b*.55,.3),(-b*.35,.62),(b*.35,.62),(b*.55,.3),(b+.45,.22),(b+.45,0)],.5,rotk,.03,g,T(0,y+.15,z));rohr([(x,y-.12,z+q) for x,q in((-b-.45,0),(-b-.45,.22),(-b*.55,.3),(-b*.35,.62),(b*.35,.62),(b*.55,.3),(b+.45,.22),(b+.45,0))],.04,messing,8,g,None,1);kugeln([(x,y-.16,z+.1,.055) for x in np.arange(-b-.3,b+.35,.2)],.05,licht,g)
    s=[.6,.7,.78,.9,1.05][st-1];r_=leer(T(0,y+.1,z+.6+.75*s,pi/2,0,0,s),g);rad(r_,T(0,0,0),.86,.14,messing,24,1);drehk([(.7,-.11),(.72,0),(.7,.11)],stahl,40,.02,r_);[drehk([(.17,-.14),(.17,.14)],tief,18,0,r_,T(.4*cos(a),.4*sin(a),0)) for a in np.arange(0,6.2,2*pi/5)];[torus(.18,.03,kupfer,r_,T(.4*cos(a),.4*sin(a),.12),20,6) for a in np.arange(0,6.2,2*pi/5)];kugel((0,0,.12),.1,glut_ if st>2 else messing,r_)
    if st>2:# Projektor
        p=leer(T(1.75,-1.6,0,0,0,-.55),g);[rohr([(0,0,.75),(.28*cos(a),.28*sin(a),0)],.03,eisen,6,p,None,1) for a in(0,2.1,4.2)];Netz().box((0,0,.9),(.26,.5,.32)).ob(eisen,.03,2,True,p);drehk([(.08,0),(.08,.18),(.11,.2)],messing,16,.005,p,T(0,.25,.9,-pi/2,0,0));[torus(.17,.03,messing,p,T(0,q,1.22,0,pi/2,0),22,6) for q in(-.18,.18)];[lampe(q*1.85,-.7,1.15,g) for q in(-1,1)]
    if st>3:S(114);[drehk([(.36,.06),(.36,h+.9),(.42,h+.96)],ziegel,26,.01,g,T(q*(b+.6),y+.25,0)) and kuppel(g,q*(b+.6),y+.25,h+.98,.42,None,1.0) for q in(-1,1)];[rundf(g,T(q*(b+.6),y-.12,h*.7),.15) for q in(-1,1)]
    if st>4:S(115);kante5(g,z+.6+.75*s,1.25,0,y+.1);[scheinw(g,q*2.1,-.0,q) for q in(-1,1)]
@geb
def festung(st):
    a_=sys.argv;sys.argv=['x','b'];import fest;sys.argv=a_;fest.b_stufe(st)
@geb
def bauplatz(st):
    S(131);werkhof(2.35,1);e=leer(VIERTEL);Q=[(-1.6,-1.4),(1.6,-1.4),(1.6,1.4),(-1.6,1.4)];[rohr([(x,y,0),(x,y,.6)],.05,eisen,8,e,None,1) for x,y in Q];[rohr([(*a,z),(*b,z)],.022,(rotk,weissf)[z>.4],6,e,None,1) for a,b in zip(Q,Q[1:]+Q[:1]) for z in(.3,.52)];n=Netz();[mauer(n,p,q,.05,h_,.2,.13,.28) for p,q,h_ in(((-1.1,.9),(.3,.9),.8),((-1.1,-.3),(-1.1,.9),.55))];n.ob(ziegel,.01,1,True,e)
    k=leer(T(.9,.5,0),e);[rohr([(x*.18,y*.18,0),(x*.12,y*.12,2.2)],.035,eisen,6,k,None,1) for x in(-1,1) for y in(-1,1)];[rohr([(-.17,-.17,z),(.15,-.15,z+.4)],.02,kupfer,5,k,None,1) for z in np.arange(.1,1.8,.45)];rohr([(-1.5,-.3,2.3),(.6,.12,2.3)],.06,messing,8,k,None,1);Netz().box((.45,.1,2.2),(.3,.3,.25)).ob(beton,.02,2,True,k);rohr([(-1.2,-.24,2.3),(-1.2,-.24,1.4)],.015,stahl,5,k,None,1);Netz().box((-1.2,-.24,1.3),(.7,.08,.1)).ob(eisen,.02,2,True,k);rad(k,T(0,-.2,2.05,pi/2,0,0),.2,.06);[Netz().box((x,y,z),(.5,.24,.12)).ob(ziegel,.01,1,True,e) for x,y,z in((.7,-.85,.14),(.75,-.55,.14),(.72,-.7,.27))]
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);werkhof(2.5,st);g=leer(VIERTEL);S(122);wk.kammer(g,wk.ph(st),wk.pal(wand=ziegel,wand2=beton,rahmen=messing,rand=messing,dach=patina,fenster=gl_,tuer=holzr,holz=holzr,stoff=rotk,licht=glut_,z0=.08))
def setze(f,st,M=None):
    sk={('rathaus',5):.89,('bank',5):.85,('bank',4):.95,('oper',5):.95,('radio',5):.95,('radio',4):.97,('kino',5):.96,('dojo',5):.97}.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st);kit._st.ob(fels_,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
if __name__=='__main__' and sys.argv[1]=='punkte':# Laternen aller Gebäude als Lichtpunkte fürs Dorf
    import json;out={}
    for n in G:
        for q in(1,2,3,4,5):
            if n=='bauplatz':continue
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];FL.clear();setze(G[n],q);bpy.context.view_layer.update();L=[]
            for x,y,z,s_,par in FL:v=(par.matrix_world if par else Matrix.Identity(4))@V((x,y,z));L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),s_])
            if L:out[f'{n}_{q}']=L
    json.dump(out,open('mfeuer.json','w'),separators=(',',':'));print(len(out));sys.exit()
if __name__=='__main__':
    import time;t0_=time.time();nm=sys.argv[1];PR=int(sys.argv[3]) if len(sys.argv)>3 else 16;W=int(sys.argv[4]) if len(sys.argv)>4 else 400;tr='t' in sys.argv[5:]
    ST=[int(x) for x in sys.argv[2].split(',')];NM=list(G) if nm=='alle' else nm.split(',')
    for nm in NM:
        for st in ST:
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
            try:setze(G[nm],st)
            except Exception as ex:import traceback;traceback.print_exc();print('FEHLER',nm,st);continue
            o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde if tr else gruen,0);o.is_shadow_catcher=tr
            gr=nm=='festung';szene((0,0,2.75 if gr else 1.95),9.4 if gr else 7.7,W,W,PR,aus=f'm_{nm}_{st}.png',richt=RI,trans=tr);print(nm,st,round(time.time()-t0_),'s',flush=True)
