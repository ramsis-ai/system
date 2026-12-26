# Skizze: Denkmäler für die drei Jahresziele, 12 Bauabschnitte (einer je geschaffter Monats-Etappe). python denkmal.py gipfel|baum|stimme|alle <Abschnitte, z. B. 3,7,12> [Proben] [Breite] [t]
import sys;import blut;from blut import *
G={}
geb=lambda f:G.setdefault(f.__name__,f)
gran=marm('#d8d2c8','#8a7c70',.35,1.4,me=0,ro=.42,bump=.1,bs=5,kante=.5,kc='#ffffff',dreck=.6,dc='#2c2620',var=.1,coat=.15);gfels=mat('#8d8a88',0,.75,.55,3.5,.7,'#e2dcd4',.8,'#1c1a1a',.2);schnee=mat('#f6faff',0,.6,.25,5,.2,'#ffffff',.35,'#8aa0c0',.05,sub=.1);grau6=mat('#6d6a6c',0,.8,.3,5,.4,'#b0aaa8',.6,'#151314',.12);an=leucht('#ffb830',1.6,'#fff0a0');gras6=mat('#5f9a44',0,.85,.5,6,.4,'#a8d878',.5,'#12240c',.2);goldl=[mat(c,.5,.4,.2,6,.5,k,.5,'#4a2400',.1,emi='#ffa020',es=.12) for c,k in(('#ffc034','#fff2b0'),('#f0a01c','#ffe08a'),('#ffd65c','#fffad0'))]
def sockel6(n):# runder Sockel, 12 Monatssteine: leuchtend = geschafft
    g=leer(VIERTEL);[Netz().prisma(ngon(48,r),z0,z1).ob(m,.02,2,True,g) for r,z0,z1,m in((2.15,-.02,.12,gran),(1.95,.1,.24,grau6),(1.45,.22,.4,gran))];torus(1.45,.03,bgold,g,T(0,0,.4),70,7)
    for i in range(12):# Beginn links hinten, einmal im Uhrzeigersinn um den Sockel, wie eine Uhr
        w=pi/2-(i+.5)*pi/6;e=leer(T(1.71*cos(w),1.71*sin(w),.24,0,0,w+pi/2),g);Netz().box((0,0,.06),(.5,.3,.12)).ob(bgold if i<n else grau6,.02,2,True,e);Netz().box((0,0,.125),(.38,.2,.03)).ob(an if i<n else dmarm,.01,1,True,e)
    return leer(T(0,0,.4)@VIERTEL)
def leer0(art):# Stufe 0 (Stand am 01.01.): leerer Sockel, nur ein flaches Zeichen im Stein zeigt, wofür er da ist
    g=sockel6(0);drehk([(1e-4,0),(.92,0),(.90,.045),(1e-4,.05)],dmarm,56,.008,g,None,False);torus(.92,.026,bgold,g,T(0,0,.045),60,7);e=leer(T(0,0,.075,-pi/2+.0,0,0),g)
    if art=='herz':platte2d([(0,.40),(.13,.55),(.32,.58),(.50,.47),(.55,.25),(.46,.0),(.25,-.25),(0,-.52),(-.25,-.25),(-.46,.0),(-.55,.25),(-.50,.47),(-.32,.58),(-.13,.55)],.05,bgold,.012,e)
    elif art=='muenze':torus(.56,.045,bgold,e,T(0,0,0,pi/2,0,0),50,8);rohr([(.08+.33*cos(t),0,.33*sin(t)) for t in np.linspace(.8,2*pi-.8,16)],.055,bgold,8,e,None,2);[platte2d([(-.42,z-.04),(.12,z-.04),(.12,z+.04),(-.42,z+.04)],.05,bgold,.010,e) for z in(.09,-.09)]
    else:# Mikrofon
        platte2d([(.24*cos(w),.24+(.30 if sin(w)>0 else .30)*sin(w)) for w in np.linspace(0,2*pi,28)[:-1]],.05,bgold,.012,e);rohr([(.38*cos(w),0,.20+.38*sin(w)) for w in np.linspace(pi,2*pi,18)],.035,bgold,8,e,None,2);rohr([(0,0,-.18),(0,0,-.46)],.035,bgold,8,e,None,1);rohr([(-.24,0,-.48),(.24,0,-.48)],.035,bgold,8,e,None,1)
@geb
def gipfel(n):# Fit und gesund: ein Berg, der jeden Monat höher wird, oben das Herz
    if not n:return leer0('herz')
    S(200);g=sockel6(n);h=.265;top=0
    for i in range(n):
        S(210+i);r=1.32*(1-i/12)**.82+.14;k=13;P=[(r*(1+U(-.09,.09))*cos(j*2*pi/k+i),r*(1+U(-.09,.09))*sin(j*2*pi/k+i)) for j in range(k)];Netz().prisma(P,i*h-.03,(i+1)*h,.86).ob(schnee if i>8 else gfels,.035,2,False,g)
        w=-pi/2+1.2*math.sin(i*1.35);q=r*.93;nxt=1.32*(1-(i+1)/12)**.82+.14;[Netz().box((0,0,0),(.2,.09,.05),T((nxt+.05+.04*j)*cos(w),(nxt+.05+.04*j)*sin(w),(i+1)*h-.04*j+.03,0,0,w+pi/2)).ob(bgold,.01,1,True,g) for j in range(3)] if i<11 else 0
        if i in(1,2,4,5):[(drehk([(.13,0),(.09,.13),(.1,.13),(.06,.25),(.065,.25),(.001,.4)],gras6,9,.004,g,T(q*.93*cos(w+s),q*.93*sin(w+s),(i+1)*h-.02)),) for s in(-.75,.7)]
        top=(i+1)*h
    if n<12:e=leer(T(0,-.05,top,s=.62),g);maennchen(e)
    else:kristr_=T(0,0,top+.5,0,0,0,.72);wild.herz(g,kristr_);torus(.66,.026,bgold,g,T(0,0,top+.5,pi/2,0,0),50,7);[kugel((.66*cos(w),0,top+.5+.66*sin(w)),.05,an,g,n=10) for w in np.arange(0,6.2,pi/6)];maennchen(leer(T(-.42,-.3,top-.2,s=.55),g))
def maennchen(e):# goldener Kletterer mit Fahne
    [rohr([(k*.07,0,0),(k*.06,0,.3)],.055,bgold,8,e,None,1) for k in(-1,1)];drehk([(.1,.28),(.15,.5),(.13,.62),(.05,.66)],bgold,14,.01,e);kugel((0,0,.78),.11,bgold,e,n=14);rohr([(-.13,0,.58),(-.25,-.05,.42)],.045,bgold,7,e,None,1);rohr([(.13,0,.58),(.26,-.05,.78)],.045,bgold,7,e,None,1);rohr([(.27,-.05,.1),(.27,-.05,1.35)],.02,porz,6,e,None,1);platte2d([(.28,1.33),(.72,1.2),(.28,1.02)],.03,dachr,.006,e,T(0,-.05,0))
@geb
def baum(n):# Vermögen aufbauen: ein Goldbaum, jeder Monat bringt einen Ast mit einer Münze
    if not n:return leer0('muenze')
    S(300);g=sockel6(n);Netz().prisma(ngon(28,1.1),0,.14,.92).ob(gras6,.03,2,True,g);H=.55+.23*n;rm=.1+.02*n;pfad=[(0,0,-.05),(.06*n/12,0,H*.3),(-.08*n/12,.03,H*.62),(0,0,H)];rohr(pfad,lambda t:rm*(1.25*(1-t)**1.1+.22),ast,12,g);[rohr([(0,0,.3),(.3*cos(w),.3*sin(w),.17),(.4*cos(w+.2)+.35*n/12*cos(w),.4*sin(w+.2)+.35*n/12*sin(w),.1)],lambda t:rm*.6*(1-t)+.02,ast,7,g) for w in np.arange(.2,6.3,1.26)]
    W=[-1.2,-2.1,-.3,-2.9,.6,2.3,-1.6,-.8,-2.5,.1,3.2,1.5];LZ=[.5,.52,.6,.62,.66,.68,.78,.8,.84,.88,.9,.99]
    for i in range(n):
        S(310+i);z=max(.45,H*LZ[i]*(1 if n==12 else min(1,.98)));L=(1.15-.62*(LZ[i]-.5)*1.5)*(.55+.45*n/12);w=W[i];x,y=L*cos(w),L*sin(w);zz=z+.28+.1*(i%3);rohr([(0,0,z-.2),(x*.5,y*.5,z+.1),(x,y,zz)],lambda t:.075*(1-t)+.022,ast,7,g)
        N=Netz()
        for _ in range(42):a,b=U(0,6.28),U(-.7,1.5);q=.36*U(.7,1.12);N.box((0,0,0),(.16,.11,.025),T(x+q*cos(a)*cos(b),y+q*sin(a)*cos(b),zz+.1+q*sin(b)*.72,U(-.8,.8),U(-.8,.8),U(0,3)),(U(.8,1.25),)*3,.015,.5)
        N.ob(goldl[i%3],.006,1,True,g);kugel((x,y,zz+.1),.27,goldl[(i+1)%3],g,(1,1,.75),10)
        if sin(w)<.75:rohr([(x*1.02,y*1.02-.12,zz-.1),(x*1.02,y*1.02-.14,zz-.32)],.01,bgold,5,g,None,1);m=leer(T(x*1.02,y*1.02-.15,zz-.46,s=.17),g);wild.muenze(m,Matrix.Identity(4),bgold,porz)
    if n==12:m=leer(T(0,-.05,H+.78,s=.5),g);wild.muenze(m,Matrix.Identity(4),bgold,porz);torus(.58,.03,an,g,T(0,-.05,H+.78,pi/2,0,0),50,7)
    hier(wild,lambda:wild.muenzen(.62,-.75,.12,.2+.014*n,.05+.02*n,10+6*n,g),gold=bgold,goldd=bgold)
@geb
def stimme(n):# Sicher präsentieren: ein Mikrofon, das Stein für Stein wächst, am Ende trägt die Stimme weit
    S(400);g=sockel6(n);z=0
    for i in range(min(n,3)):Netz().prisma(ngon(8,1.15-.2*i,pi/8),z,z+.16).ob((dmarm,gran,rmarm)[i],.025,2,True,g);z+=.16
    for i in range(3,min(n,8)):# Säulentrommeln, unten breit
        r=.34-.03*(i-3);drehk([(r*1.0,0),(r*.97,.04),(r*.95,.29),(r,.33)],(gran,dmarm)[i%2],30,.012,g,T(0,0,z));torus(r*1.02,.022,bgold,g,T(0,0,z+.33),36,6);z+=.33
    if n>8:drehk([(.2,0),(.3,.12),(.42,.26),(.45,.34)],bgold,34,.012,g,T(0,0,z));z+=.34
    if n>9:# Korb aus Gitter
        kugel((0,0,z+.42),.45,dunkelg,g,(1,1,1.12),30)
        for i in range(12):w=i*pi/12;rohr([(.47*cos(w)*cos(t),.47*sin(w)*cos(t),z+.42+.53*sin(t)) for t in np.linspace(0,2*pi,29)],.016,bgold,5,g,None,1)
        [torus(.47*cos(t),.016,bgold,g,T(0,0,z+.42+.53*sin(t)),44,5) for t in(-.95,-.55,.55,.95)];torus(.49,.055,bgold,g,T(0,0,z+.42),50,9)
    if n>10:# Lorbeerkranz
        for k in(-1,1):
            P=[(k*(.72*cos(t)),-.12,z+.35+.85*sin(t)) for t in np.linspace(-1.25,.95,9)];rohr(P,.022,bgold,6,g,None,3);[platte2d([(0,0),(.09,.1),(.0,.27),(-.09,.1)],.03,goldl[i%3],.01,g,T(x,y,zz,0,k*(.9-i*.09)+q*.55,0)) for i,(x,y,zz) in enumerate(P) for q in(-1,1)]
    if n>11:[rohr([(k*(.95+.27*j)*cos(t)*1.0,.1,z+.45+(.95+.27*j)*sin(t)) for t in np.linspace(-.62,.62,18)],.04-.008*j,an,8,g,None,2) for k in(-1,1) for j in range(3)];kristall((0,0,z+.98),.1,.36,an,g,(0,0,0),6,.45)
    elif 2<n<9:e=leer(T(0,0,z,s=.55),g);maennchen(e) if 0 else kugel((0,0,z+.02),.12,bgold,g,(1,1,.5),14)
@geb
def redner(n):# Auftreten, zweite Fassung: der Redner steht von Anfang an da, Bühne und Publikum wachsen (4 Zuhörer je Monat)
    if not n:return leer0('mikro')
    S(500);g=sockel6(n);h=.12+.022*n;by=.42
    drehk([(1e-4,0),(.46+.012*n,0),(.44+.012*n,h*.5),(.40+.012*n,h*.55),(.38+.012*n,h),(1e-4,h)],gran,44,.012,g,T(0,by,0));torus(.40+.012*n,.018,bgold,g,T(0,by,h),44,7)
    f=leer(T(0,by-.02,h,s=.80+.012*n),g);[rohr([(k*.07,0,0),(k*.06,0,.3)],.055,bgold,8,f,None,1) for k in(-1,1)];drehk([(.1,.28),(.15,.5),(.13,.62),(.05,.66)],bgold,14,.01,f);kugel((0,0,.78),.11,bgold,f,n=14)
    offen=min(1,n/8);rohr([(-.13,0,.58),(-.28,-.06,.50+.06*offen),(-.38-.05*offen,-.10,.50+.34*offen)],.045,bgold,7,f);rohr([(.13,0,.58),(.28,-.06,.50+.06*offen),(.38+.05*offen,-.10,.50+.34*offen)],.045,bgold,7,f)
    rohr([(0,-.30,0),(0,-.30,.60)],.016,dunkelg,7,f,None,1);kugel((0,-.29,.65),.055,bgold,f,(1,1,1.2),12)
    platz=[(r,w) for r,k in((.62,8),(.88,11),(1.14,14),(1.34,15)) for w in np.linspace(-.02-pi+.12,-.10,k)];ord_=sorted(range(len(platz)),key=lambda i:(platz[i][0]*1.0+abs(platz[i][1]+pi/2)*.16))
    for z_,(r0,r1) in enumerate(((.52,.75),(.75,1.01),(1.01,1.24),(1.24,1.44))):
        if n>=1+2*z_:
            W=np.linspace(-pi+.02,-.02,40);P=[(r1*cos(w),r1*sin(w)) for w in W]+[(r0*cos(w),r0*sin(w)) for w in W[::-1]];Netz().prisma(P,0,.05+.085*z_).ob((gran,grau6)[z_%2],.008,1,False,g)
    for j,i in enumerate(ord_[:4*n]):
        r,w=platz[i];z_=[.62,.88,1.14,1.34].index(r);zz=.05+.085*z_ if n>=1+2*z_ else 0;e=leer(T(r*cos(w)*1.02,r*sin(w)*1.02,zz,0,0,w-pi/2,.30),g);m_=(porz,dmarm,rmarm)[(i*7)%3];drehk([(.16,0),(.20,.12),(.17,.36),(.06,.46)],m_,12,0,e);kugel((0,0,.60),.145,bgold if j>=44 else m_,e,n=12)
    if n>=5:
        L=[(-1.05,.62),(1.05,.62),(-.72,1.0),(.72,1.0),(-.28,1.2),(.28,1.2)][:min(6,(n-4)*2)]
        for x,y in L:drehk([(.11,0),(.11,.05),(.075,.08),(.068,1.15),(.10,1.20),(.12,1.27),(1e-4,1.27)],gran,20,.006,g,T(x,y,0));torus(.075,.012,bgold,g,T(x,y,1.13),20,6)
    if n>=8:rohr([(-1.05,.62,1.32),(-.72,1.0,1.32),(-.28,1.2,1.32),(.28,1.2,1.32),(.72,1.0,1.32),(1.05,.62,1.32)],.065,gran,8,g,None,5,.8);rohr([(-1.05,.62,1.39),(-.72,1.0,1.39),(-.28,1.2,1.39),(.28,1.2,1.39),(.72,1.0,1.39),(1.05,.62,1.39)],.022,bgold,7,g,None,5)
    if n>=9:[platte2d([(-.13,0),(.13,0),(.13,-.62),(0,-.76),(-.13,-.62)],.02,dachr,.006,g,T(x,y-.05,1.24)) for x,y in((-.50,1.09),(.0,1.19),(.50,1.09))][:n-8]
    if n>=10:
        z=1.42;drehk([(.10,0),(.12,.05),(.05,.10),(.045,.30),(.10,.36)],bgold,20,.006,g,T(0,1.2,z));K=leer(T(0,1.2,z+.62,s=.62),g);kugel((0,0,0),.45,dunkelg,K,(1,1,1.12),26);[rohr([(.47*cos(w)*cos(t),.47*sin(w)*cos(t),.53*sin(t)) for t in np.linspace(0,2*pi,25)],.018,bgold,5,K,None,1) for w in(i*pi/10 for i in range(10))];torus(.49,.055,bgold,K,T(),44,8)
        if n>=11:
            for k in(-1,1):P=[(k*(.72*cos(t)),-.05,-.07+.85*sin(t)) for t in np.linspace(-1.25,.95,9)];rohr(P,.024,bgold,6,K,None,3);[platte2d([(0,0),(.09,.1),(.0,.27),(-.09,.1)],.03,goldl[i%3],.01,K,T(x,y,zz,0,k*(.9-i*.09)+q*.55,0)) for i,(x,y,zz) in enumerate(P) for q in(-1,1)]
        if n>=12:[rohr([(k*(.95+.27*j)*cos(t),.1,(.95+.27*j)*sin(t)) for t in np.linspace(-.62,.62,18)],.045-.008*j,an,8,K,None,2) for k in(-1,1) for j in range(3)]
def setze(f,n,M=None):kit._st.__init__();f(n)
if __name__=='__main__':haupt(G,setze,FL,'d','dfeuer.json',dict(sonne=3.6,himmel=.5,rand=1.4,schein=.7),mat('#69a344',0,.95,.35,2.2,var=.13))
