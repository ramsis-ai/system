# Zeitalter 8, Lava: Schmiedeburg aus Basaltsäulen auf aufgeplatzter Kruste, glühendes Eisen, Licht von unten. python lava.py <name> <stufe 1|3|5> [Proben] [Breite] [t]
# Erkennungszeichen: Sockel aus gesprungenen Platten über Glut, sechseckige Basaltsäulen statt Wänden, eiserne Glutbänder. Stufe 1 Glut (Risse leuchten), 2 Schmiede (Essen brennen), 3 der Vulkan bricht aus
import sys;import geister,blut,schatten,koenig,wild;from geister import *
import kit
bas=mat('#474650',0,.66,.45,4,.8,'#cfd0dc',.8,'#0a080c',.2);bas2=mat('#32313b',0,.68,.45,4,.8,'#a4a4b4',.8,'#070609',.2);basd=mat('#26252d',0,.74,.5,4,.7,'#7c7a88',.8,'#040306',.2);asche=mat('#4a4342',0,.95,.7,5,.3,'#8a7e7a',.6,'#0c0808',.25);obsi=mat('#1d181c',.2,.14,.05,4,.9,'#b8a0a0',.4,'#000000',.08,coat=.8);geis=mat('#747884',.6,.38,.2,7,.85,'#eef2ff',.65,'#0a0a10',.08);geisd=mat('#3e4048',.6,.42,.2,7,.85,'#a8b0c0',.65,'#050508',.08);lgold=mat('#f4b43c',.35,.32,.06,6,.6,'#fff4c8',.4,'#6a2c04',.04,emi='#ffa828',es=.3);kupf8=mat('#b8623a',.7,.35,.25,7,.7,'#ffc098',.65,'#240a04',.12);leder8=mat('#6a2a1c',0,.7,.4,6,.4,'#d88a6a',.6,'#1c0604',.16);sinter=mat('#e8dccb',0,.6,.35,5,.4,'#ffffff',.6,'#6a4a3a',.12);tuerkis=mat('#18b8b8',.0,.05,.2,5,0,None,0,var=.08,coat=1,emi='#18d0c8',es=.55)
glut=leucht('#ff5a10',1.7,'#ffb040');glut1=leucht('#ff4a0c',1.15);gluth=leucht('#ffb050',1.7,'#fff0c0');lgfl=vflamm('#fff0a0','#ff7a14','#d81c04',1.5);heissm=vflamm('#fff0b0','#ff7a18','#7a1408',1.5);heissd=vflamm('#ffc060','#ff6218','#a8200a',1.15);goldf=leucht('#ff9c1c',1.6,'#ffdc78');dunkel8=mat('#120808',0,.95,0,5,0,None,0,var=0)
def lavamat(s=1.5,sc=2.4,hell=.5):# fließende Lava: helle Adern, dunkle Haut
    m=leucht('#ff5010',s);n=m.node_tree;N,K=n.nodes,n.links;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=6;no.inputs['Roughness'].default_value=.6;no.inputs['Distortion'].default_value=1.2;K.new(tc.outputs['Object'],no.inputs['Vector']);r=N.new('ShaderNodeValToRGB');K.new(no.outputs[0],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin('#5a0e04'),1);k[0].position=.3;k[1].color=(*lin('#ffd868'),1);k[1].position=.7
    for p,c in((.42,'#e03006'),(hell,'#ff6a10'),(.6,'#ff9a24')):q=k.new(p);q.color=(*lin(c),1)
    K.new(r.outputs[0],N['Emission'].inputs[0]);return m
lavam=lavamat();lavah=lavamat(1.7,3.2,.44)
def rissmat(c,sc=2.0,br=.05,s=2.2,**k):# Gestein mit leuchtenden Rissen
    m=mat(c,**k);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.5;L.new(tc.outputs['Object'],no.inputs['Vector']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[0].default_value=.16;L.new(tc.outputs['Object'],x.inputs[6]);L.new(no.outputs['Color'],x.inputs[7]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc;L.new(x.outputs[2],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(v.outputs['Distance'],r.inputs[0]);r.inputs[1].default_value=0;r.inputs[2].default_value=br;r.inputs[3].default_value=s;r.inputs[4].default_value=0;b.inputs['Emission Color'].default_value=(*lin('#ff6414'),1);L.new(r.outputs[0],b.inputs['Emission Strength']);return m
riss1=rissmat('#34323a',1.7,.035,1.6,ro=.8,bump=.6,bs=3,kante=.7,kc='#8c8a98',dreck=.7,dc='#0a0506',var=.2);riss2=rissmat('#34323a',1.9,.065,2.6,ro=.8,bump=.6,bs=3,kante=.7,kc='#8c8a98',dreck=.7,dc='#0a0506',var=.2);RM=(riss1,riss1,riss2)
def rauchm(c='#8c8288',s=.42,a=.5,p=2.2):m=nebelm(s,a);m.node_tree.nodes['Emission'].inputs[0].default_value=(*lin(c),1);[setattr(n.inputs[1],'default_value',p) for n in m.node_tree.nodes if n.type=='MATH' and n.operation=='POWER'];return m
rauch1=rauchm();rauch2=rauchm('#d8703a',.6,.5);dampf=rauchm('#d8e4e4',.8,.4)
def rauch(par,x,y,z,h,r,n=7,m=None,wind=.35):# Rauchfahne, nach oben breiter
    for i in range(n):t=(i+.5)/n;nur(kugel((x+wind*t*t*h*.6+U(-.12,.12)*r,y+U(-.1,.1)*r,z+h*t),r*(.45+.85*t)*U(.85,1.15),(m or (rauch2 if t<.35 else rauch1)),par,(1.1,1,.9),16))
def zellen(r,n,seed,fuge):# gesprungene Platten im Kreis
    from scipy.spatial import Voronoi
    rg=np.random.default_rng(seed);k=np.arange(n)+.6;d=r*np.sqrt(k/n)*.97;w=k*2.39996;p=np.c_[d*np.cos(w),d*np.sin(w)]+rg.normal(0,r*.045,(n,2));q=np.hypot(*p.T)[:,None];p=p[(q<r*.985)[:,0]];q=np.hypot(*p.T)[:,None];v=Voronoi(np.r_[p,p*(2*r-q)/np.maximum(q,.05)]);O=[]
    for i in range(len(p)):
        P=v.vertices[v.regions[v.point_region[i]]];c=P.mean(0);a=np.arctan2(*(P-c).T[::-1]);P=P[np.argsort(a)];m=np.hypot(*(P-c).T).mean();O.append(([tuple(c+(x-c)*max(.4,1-fuge/m)) for x in P],tuple(c)))
    return O
def hexs(par,L,m=None,bev=.018,ob=1.0,v=.18,z0=-.03):# Basaltsäulen (x,y,r,h[,z])
    N=Netz()
    for q in L:x,y,r,h=q[:4];z=q[4] if len(q)>4 else z0;N.prisma(ngon(6,r,U(0,1),x,y),z,h,ob*U(.93,1),grau(v),None,(x,y))
    return N.ob(m or bas,bev,2,True,par)
ZL=.62
def kruste(r=2.5,st=1,frei=.3):# aufgeplatzte Kruste über Glut, am Rand Basaltsäulen, vorn Stufen
    g=leer(VIERTEL);a=PH(st);drehk([(r*1.04,0),(r*1.0,.2),(r*.97,.42)],basd,40,0,g,deckel=False);drehk([(r*.985,[.44,.5,.55][a]),(1e-4,[.44,.5,.55][a])],(lavam,lavam,lavah)[a],44,0,g);N=Netz()
    for P,c in zellen(r*.98,46,int(r*100)+st,[.05,.08,.105][a]):N.prisma(P,.32,ZL+U(-.045,.03),.965,grau(.2),T(0,0,0),c)
    N.ob(bas2,.022,2,True,g);L=[]
    for i in range(58):
        w=i*2*pi/58+U(-.03,.03);v=abs(math.remainder(w+pi/2,2*pi))
        if v<frei:continue
        rr=r*U(1.0,1.09);L.append((rr*cos(w),rr*sin(w),U(.11,.18),U(.22,.6)+(U(.0,.35) if v>1.9 else 0)))
    for i in range(44):
        w=U(0,2*pi)
        if abs(math.remainder(w+pi/2,2*pi))>frei+.1:L.append((r*1.14*cos(w),r*1.14*sin(w),U(.08,.14),U(.08,.3)))
    hexs(g,L,bas);N=Netz();[N.prisma(ngon(6,.2,pi/6,x,y),-.03,h,.96,grau(.15),None,(x,y)) for x,y,h in[((i-(1 if j%2==0 else 1.5))*.355,-r-.02-.3*j,.52-.17*j+U(-.02,.02)) for j in range(3) for i in range(3+j%2)]];N.ob(bas,.022,2,True,g)
    for i in range(7 if a else 4):w=U(-2.9,-.25);kugeln([(r*U(1.12,1.26)*cos(w+U(-.1,.1)),r*U(1.12,1.26)*sin(w+U(-.1,.1)),.05,U(.025,.05)) for _ in range(4)],.04,glut,g,8)
    return leer(T(0,0,ZL+.02)@VIERTEL)
def flam8(par,p,s=.5):flamme(p,s,par,lgfl);kit.FEUER.pop() if kit.FEUER else 0;q=leer(T(*p),par);FL.append((0,0,.25*s,s,q))
def feuerk(par,x,y,h=.8,an=1,s=.42):# Feuerkorb auf Basaltsäule
    e=leer(T(x,y,0),par);hexs(e,[(0,0,.13,h*.8),(.13,.05,.09,h*.45),(-.1,.1,.08,h*.3)],bas);drehk([(.08,h*.78),(.17,h*.86),(.2,h),(.17,h),(.13,h*.9)],geis,14,.008,e);[rohr([(.19*cos(w),.19*sin(w),h*.95),(.23*cos(w),.23*sin(w),h+.1)],.018,geis,5,e,None,1) for w in np.arange(0,6.2,pi/3)];kugel((0,0,h-.02),.14,glut,e,(1,1,.5),10);flam8(e,(0,0,h),s) if an else 0
def vulkan(par,x,y,r,h,a,kr=.3,st_=(),puff=False,m=None,z=0):# Kegel mit Krater; st_: Winkel der Lavaströme
    e=leer(T(x,y,z),par);n=44;K=11;p1,p2=U(0,6),U(0,6);qf=lambda t:r*((1-t)**1.5*(1-kr)+kr);v=[]
    for j in range(K+1):
        t=j/K
        for i in range(n):w=i*2*pi/n;f=1+(.06*sin(6*w+p1)+.045*sin(11*w+p2))*(1-.4*t)+U(-.018,.018);v.append((qf(t)*f*cos(w),qf(t)*f*sin(w),h*t+(U(-.03,.05)*h*.5 if j==K else 0)))
    for t,q in((.95,.8),(.84,.66)):v+=[(qf(1)*q*cos(i*2*pi/n),qf(1)*q*sin(i*2*pi/n),h*t) for i in range(n)]
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K+2) for i in range(n)]).ob(m or RM[a],.0,1,False,e);drehk([(qf(1)*.74,h*.87),(1e-4,h*.87)],lavah,24,0,e)
    for w in st_:strom(e,[((qf(t)*1.0+.015)*cos(w+.12*sin(t*7+w)),(qf(t)*1.0+.015)*sin(w+.12*sin(t*7+w)),h*t+.02) for t in np.linspace(1,.0,9)],r*.075)
    if puff:ausbruch(e,0,0,h*.9,r*.55,kr*r)
    return e,qf(1)
def strom(par,P,b=.1,m=None):# Lavazunge, unten breiter
    rohr(P,lambda t:b*(.65+.75*t),m or lavah,9,par,None,5);P=[V(p) for p in P];nur(kugeln([(*(P[i]+V((U(-b,b)*1.2,U(-b,b)*1.2,b*.8))),U(.012,.026)) for i in range(1,len(P))],.02,gluth,par,6))
def ausbruch(par,x,y,z,s,r):# Fontäne, Brocken, Rauch
    A_=[],[],[]
    for i in range(26):
        w=U(0,6.28);d=U(.2,1.2)*s;hh=U(1.0,2.0)*s*(1.15-.35*d/s);n=11
        for k in range(n):q=(k+U(-.2,.2))/(n-1)*U(.75,1.0);A_[0 if q<.3 else 1 if q<.65 else 2].append((x+(r*.2+d*q)*cos(w),y+(r*.2+d*q)*sin(w)*.8,z+hh*(1-(1-1.55*q)**2)*1.0,(.075*(1-q*.75)+.012)*s*U(.7,1.2)))
    [kugeln(L,.05,m,par,7) for L,m in zip(A_,(gluth,glut,glut1))]
    flam8(par,(x,y,z),s*1.9);B=[(x+U(-1.3,1.3)*s,y+U(-.6,.6)*s,z+U(.7,2.2)*s,U(.03,.07)*s) for _ in range(20)];kugeln(B[:13],.05,glut,par,7);kugeln(B[13:],.08,bas2,par,6);rauch(par,x,y,z+s*1.0,s*1.9,s*.75,8)
def esse(par,x,y,h,r=.26,a=1,z=0,fl=.7):# sechseckiger Schlot mit Glutbändern
    e=leer(T(x,y,z),par);N=Netz();N.prisma(ngon(6,r*1.25,.52),0,h*.16,.94,grau(.1));N.prisma(ngon(6,r,.52),h*.14,h,.72,grau(.1));N.prisma(ngon(6,r*.86,.52),h*.97,h+.12,1.05,grau(.1));N.ob(bas,.025,2,True,e)
    for t in(.36,.66):q=r*(1-.28*(t-.14)/.86)*1.05;Netz().prisma(ngon(6,q,.52),h*t-.045,h*t+.045).ob(geis,.012,2,True,e);Netz().prisma(ngon(6,q*1.015,.52),h*t-.014,h*t+.014).ob(glut if a else geisd,0,1,True,e)
    platte2d([(-.35*r,0),(-.25*r,h*.17),(.25*r,h*.17),(.35*r,0)],.06,glut if a else dunkel8,.005,e,T(0,-r*.86,h*.44));flam8(e,(0,0,h+.08),fl*(1 if a else .55));(rauch(e,0,0,h+.5*fl,.9*fl,.2,5) if a else 0);return e
def tor8(par,M,b=.8,h=1.05,a=1,gitter=True):# Trapeztor mit Glut dahinter
    e=leer(M,par);platte2d([(-b*.78,0),(-b*.6,h*1.2),(-b*.3,h*1.32),(b*.3,h*1.32),(b*.6,h*1.2),(b*.78,0)],.26,bas,.035,e);platte2d([(-b*.5,0),(-b*.36,h),(b*.36,h),(b*.5,0)],.3,heissm if a else dunkel8,.0,e);rohr([(-b*.53,-.15,0),(-b*.385,-.15,h*1.03),(b*.385,-.15,h*1.03),(b*.53,-.15,0)],.03,geis,6,e,None,1)
    if a==0:nur(platte2d([(-b*.46,0),(-b*.42,h*.3),(b*.42,h*.3),(b*.46,0)],.31,glut1,0,e))
    if gitter:[Netz().box((x*b,-.16,h*.5),(.035,.035,h*(1-.0*abs(x)))).ob(geisd,.006,1,True,e) for x in(-.24,0,.24)];[Netz().box((0,-.165,h*z),(b*(.92-.26*z),.03,.04)).ob(geisd,.006,1,True,e) for z in(.35,.72)]
def halle8(par,x,y,w,d,h,a,r=.15,z=0,m=None,band=True,dach=True,krone=.12):# Baukörper aus Basaltsäulen mit eisernem Glutband
    e=leer(T(x,y,z),par);Netz().box((0,0,h*.48),(w-.12,d-.12,h*.96)).ob(basd,0,1,True,e);L=[];s=r*1.72
    for p,q in(((-w/2,-d/2),(w/2,-d/2)),((w/2,-d/2),(w/2,d/2)),((w/2,d/2),(-w/2,d/2)),((-w/2,d/2),(-w/2,-d/2))):
        l=math.hypot(q[0]-p[0],q[1]-p[1]);k=max(1,round(l/s));L+=[(p[0]+(q[0]-p[0])*i/k,p[1]+(q[1]-p[1])*i/k,r*U(.95,1.12),h+U(-krone,krone)) for i in range(k)]
    hexs(e,L,m or bas)
    if band:
        for t in((.3,.72) if h>.9 else(.5,)):Netz().box((0,0,h*t),(w+r*1.9,d+r*1.9,.12)).ob(geis,.02,2,True,e);Netz().box((0,0,h*t),(w+r*1.96,d+r*1.96,.035)).ob(glut if a else geisd,0,1,True,e)
    if dach:Netz().box((0,0,h*.98),(w-r,d-r,.08)).ob(basd,.02,1,True,e)
    return e
def amboss(par,M,s=1,m=None):return platte2d([(x*s,z*s) for x,z in((-1.0,.98),(-.5,1.06),(.62,1.06),(.62,.76),(.32,.62),(.24,.36),(.48,.14),(.5,0),(-.45,0),(-.43,.14),(-.2,.36),(-.27,.62),(-.55,.76))],.62*s,m or geis,.05*s,par,M)
def hammer8(par,M,s=1,m=None):# Schmiedehammer, Kopf quer
    e=leer(M@T(s=s),par);rohr([(0,0,-1.0),(0,0,.12)],.055,totholz,8,e,None,1);[torus(.065,.02,lgold,e,T(0,0,z),14,5) for z in(-.95,-.6)];Netz().box((0,0,.2),(.78,.34,.36)).ob(m or geis,.05,2,True,e);[Netz().box((k*.41,0,.2),(.1,.4,.42)).ob(m or geisd,.04,2,True,e) for k in(-1,1)];Netz().box((0,-.175,.2),(.3,.02,.07)).ob(glut,0,1,True,e);return e
def tafel8(par,M,b=.5,h=.9,a=1):# Obsidiantafel mit glühender Schrift
    e=leer(M,par);platte2d([(-b*.5,0),(-b*.52,h*.8),(-b*.3,h),(b*.34,h*.95),(b*.52,h*.75),(b*.5,0)],.1,obsi,.02,e);N=Netz();[N.box(((-.04 if j%2 else .02)*b,-.056,h*(.72-.13*j)),(b*(.7-.2*(j%3==1)),.012,h*.04)) for j in range(5)];N.ob(glut if a else glut1,0,1,True,e);torus(b*.1,.012,glut if a else glut1,e,T(0,-.056,h*.86,pi/2,0,0),14,5)
def kohlen(par,x,y,r,n=14,z=.0):kugeln([(x+r*U(-.8,.8),y+r*U(-.8,.8),z+.04,U(.04,.09)) for _ in range(n)],.06,basd,par,6);kugeln([(x+r*U(-.7,.7),y+r*U(-.7,.7),z+.06,U(.03,.06)) for _ in range(n//2)],.05,glut,par,7)
def barren(par,x,y,rz=0,n=3,m=None):
    e=leer(T(x,y,0,0,0,rz),par);N=Netz()
    for j in range(n):[N.box((.17*(i-(n-j-1)/2),0,.06+.1*j),(.15,.32,.09),None,(1,1,1),0,.8) for i in range(n-j)]
    N.ob(m or lgold,.012,2,True,e)
def baum8(par,x,y,s=1,laub=True):# verkohlter Baum mit Glutblättern
    e=leer(T(x,y,0,0,0,U(0,6),s),par);rohr([(0,0,-.03),(.07,0,.35),(-.05,.03,.75),(.05,0,1.15),(.0,.02,1.5)],lambda t:.11*(1-t)+.012,riss2 if laub else basd,8,e);B=[]
    for j in range(7):
        z=.45+.14*j;w=j*2.4;l=.55-.05*j;p=V((l*cos(w),l*sin(w),z+.4));rohr([(0,0,z),(p.x*.5,p.y*.5,z+.1),tuple(p)],lambda t:.04*(1-t)+.006,basd,5,e);B+=[(p.x+U(-.17,.17),p.y+U(-.17,.17),p.z+U(-.12,.16),U(.022,.05)) for _ in range(7)]
    kugeln(B,.03,glut,e,6) if laub else 0
def buch8(par,M,s):return hier(schatten,lambda:schatten.buch5(par,M,s),samt=leder8,dgold=lgold,bein=perg7,vio=glut,mag=gluth)
def hantel8(par,M,r,l):return hier(schatten,lambda:schatten.hantel5(par,M,r,l),obs=heissd,obsd=geisd,vio=glut,mag=gluth,dgold=geis,bein=heissm)
def maske8(par,M,s,m,froh):return hier(blut,lambda:maske6(par,M,s,m,lgold,froh),rotg=glut,rubin=glut,rosem=kupf8,dachr=kupf8,dachs_=geisd,nachts=dunkel8)
def rolle8(par,M,s):return hier(blut,lambda:rolle6(par,M,s),eisen6=geisd,bgold=lgold,rotg=glut,kerzl=gluth,bunt=glut,rubin=glut)
def horn8(par,M,s):return hier(schatten,lambda:schatten.trichter5(par,M,s),obsd=geisd,dgold=lgold,bein=kupf8,portm=heissm,vio=glut)
def pokal8(par,M):return hier(schatten,lambda:schatten.pokal5(par,M),obsd=basd,obs=bas,dgold=lgold,vio=glut)
def truhe8(par,M,s):return hier(wild,lambda:kiste(leer(M,par),s),roh=leder8,gold=lgold,goldd=geis,kristr=glut,blau=blau)
MZ8=lambda *q:hier(wild,lambda:wild.muenzen(*q),gold=lgold,goldd=kupf8)
G={};FL.clear()
geb=lambda f:G.setdefault(f.__name__,f)
def ringe8(par,p,L,m=None):[torus(q,.022,m or glut,par,T(*p,.22,.12*(-1)**i,0),44,6) for i,q in enumerate(L)]
@geb
def rathaus(st):# Halle des Vulkans, Wahrzeichen: Kristall über dem Krater
    S(1);g=kruste(2.6,st);a=PH(st);S(2);H=[1.55,2.15,2.5][a];e,rk=vulkan(g,0,.95,[1.55,1.68,1.75][a],H,a,.28,[(-pi/2-.75,),(-pi/2-.72,-pi/2+.7),(-pi/2-.95,-pi/2-.55,-pi/2+.6,-pi/2+1.0)][a])
    S(3);halle8(g,0,-.42,1.95,.75,[.95,1.15,1.3][a],a,.14);tor8(g,T(0,-.88,0),.72,.86,a);hh=[.95,1.15,1.3][a]
    platte2d([(-1.1,0),(-.8,.34),(-.25,.3),(0,.62),(.25,.3),(.8,.34),(1.1,0)],.3,geis,.03,g,T(0,-.62,hh-.03));platte2d([(-.16,.1),(0,.44),(.16,.1),(0,.0)],.34,glut,0,g,T(0,-.62,hh-.0));[hammer8(g,T(k*.02,-.86,hh+.14,0,k*.8,0),.5) for k in(-1,1)] if a else 0
    S(4);[esse(g,k*1.42,-.25,[.95,1.45,1.8][a],.27,a,0,[.45,.7,.85][a]) for k in(-1,1)]
    # Kristall, gehalten von eisernen Krallen
    s=[1.15,1.45,1.7][a];zk=H+[.12,.2,.28][a];hier(schatten,lambda:schatten.krallen(g,0,.95,H-.16,rk*1.35,.75*s,5,geis,-pi/2+pi/5));kristall((0,.95,zk),.21*s,.9*s,blau,g,(0,0,0),6,.45);ringe8(g,(0,.95,zk+.42*s),[q*s for q in(.5,.63)[:a]])
    if a>1:# Ausbruch zu beiden Seiten des Kristalls
        S(5);[ausbruch(g,k*1.15,1.25,H*.62,.62,.2) for k in(-1,1)];[hexs(g,[(k*1.15+.2*cos(w),1.25+.2*sin(w),.13,H*.62+U(-.08,.05)) for w in np.arange(0,6.2,pi/3)],bas) for k in(-1,1)]
    elif a:rauch(g,.1,.9,H+.1,1.4,.3,6)
    S(6);[feuerk(g,k*.75,-1.6,.62,a>0 or k<0) for k in(-1,1)];kohlen(g,-1.5,-1.15,.2);barren(g,1.55,-1.15,.4,3,geis if a<1 else heissm)
    if a:strom(g,[(-1.05,-.6,.05),(-1.2,-1.1,.02),(-1.0,-1.6,.0),(-1.25,-2.15,-.02)],.075)
@geb
def bib(st):# Turm der Glutschrift, Wahrzeichen: Buch
    S(11);g=kruste(2.5,st);a=PH(st);S(12);L=[[(1.05,.95)],[(1.12,1.0),(.86,.85)],[(1.15,1.0),(.9,.85),(.66,.72)]][a];z=0;y0=.45
    hexs(g,[(1.55*cos(w)*U(.9,1.05),y0+1.35*sin(w),U(.16,.22),U(.4,1.1)+.25*a) for w in np.linspace(.05,pi-.05,11)],bas2)
    for i,(r,h) in enumerate(L):
        N=Netz();N.prisma(ngon(6,r,0,0,y0),z,z+h,.93,(1,1,1),None,(0,y0));N.ob(basd,.03,2,True,g);hexs(g,[(r*.98*cos(w),y0+r*.98*sin(w),.14,z+h+.14,z-.03) for w in np.arange(0,6.2,pi/3)],bas)
        Netz().prisma(ngon(6,r*1.03,0,0,y0),z+h-.09,z+h+.03).ob(geis,.02,2,True,g);Netz().prisma(ngon(6,r*1.045,0,0,y0),z+h-.05,z+h-.015).ob(glut if a else geisd,0,1,True,g)
        for j,w in enumerate((-pi/2,-pi/2-pi/3,-pi/2+pi/3)):
            q=r*.866*.985+.04
            if i==0 and j==0:tor8(g,T(q*cos(w),y0+q*sin(w)-.02,z),.5,.62,a,False)
            else:tafel8(g,T(q*cos(w),y0+q*sin(w),z+.1,-.03,0,w+pi/2),r*.62,h*.72,a)
        z+=h+.02
    s=[.82,.98,1.12][a];zb=z+[.45,.6,.72][a];hexs(g,[(0,y0,.3,z+.12,z-.05)],bas2);kugel((0,y0,z+.14),.2,glut,g,(1,1,.5),12);flam8(g,(0,y0+.1,z+.14),[.4,.7,.9][a]);buch8(g,T(0,y0-.12,zb+.12,.7,0,0),s);ringe8(g,(0,y0-.12,zb+.1),[q*s for q in(1.05,1.22)[:a]])
    S(13);[tafel8(g,T(x,y,-.03,-.08,U(-.08,.08),rz),.48,q,a) for x,y,rz,q in((-1.45,-.55,.45,.85),(1.5,-.5,-.45,1.0),(-1.05,-1.35,.3,.6))];[feuerk(g,k*.78,-1.35 if k>0 else -1.75,.6,a>0 or k<0) for k in(-1,1)];kohlen(g,1.35,-1.35,.22)
    if a:
        for i,(x,y,zz) in enumerate(((-1.5,-.2,1.75),(1.5,-.25,2.0),(-1.35,.2,2.85),(1.3,.1,3.1))[:2*a]):tafel8(g,T(x,y,zz,-.1,.12*(-1)**i,-.3*x),.42,.68,a)# schwebende Tafeln
        [strom(g,[(k*.52,y0-.72,1.0),(k*.6,y0-1.08,.6),(k*.68,y0-1.2,.1),(k*.95,-1.5,.0),(k*1.3,-2.0,-.05)],.07) for k in((-1,) if a<2 else(-1,1))]
    if a>1:S(15);ausbruch(g,-1.45,1.2,1.15,.6,.2);ausbruch(g,1.5,1.15,1.0,.5,.2);hexs(g,[(k*1.48+.2*cos(w),1.18+.2*sin(w),.14,1.12-.1*(k>0)+U(-.08,.05)) for k in(-1,1) for w in np.arange(0,6.2,pi/3)],bas)
@geb
def oper(st):# Lavaorgel aus Basaltpfeifen, Wahrzeichen: Masken
    S(21);g=kruste(2.6,st);a=PH(st);S(22);H=[1.5,2.0,2.4][a];y0=.75;P=[]
    for i in range(13):
        q=(i-6)/6;w=pi/2-q*1.35;x,y=1.75*sin(q*1.35),y0-.55+1.25*cos(q*1.35);h=H*(.62+.38*abs(q)**1.3)*(1 if i%2 else .93);P.append((x,y,h));Netz().prisma(ngon(6,.17,U(0,1),x,y),-.03,h,.94,grau(.15),None,(x,y)).ob(bas if i%2 else bas2,.02,2,True,g);Netz().prisma(ngon(6,.182,0,x,y),h*.72,h*.72+.08).ob(geis,.01,1,True,g)
        l=(y-(-1.2));platte2d([(-.05,0),(-.065,.2),(0,.27),(.065,.2),(.05,0)],.05,glut if a else glut1,0,g,T(x*.93,y-.16,h*.42,0,0,-q*1.1));kugel((x,y,h),.1,glut,g,(1,1,.4),10)
        if a and(i%2==0 or a>1):flam8(g,(x,y,h),(.45 if a<2 else .7)*(1+.3*abs(q)))
        elif i in(0,12):flam8(g,(x,y,h),.35)
    S(23);[Netz().prisma([(x*q,.45+y*q) for x,y in[(1.3*cos(t),1.3*sin(t)) for t in np.linspace(-pi,0,18)]]+[(1.3*q,.9),(-1.3*q,.9)],z0,z).ob(m,.025,2,True,g) for q,z0,z,m in((1.0,0,.16,bas2),(.82,.14,.32,bas))];[torus(1.18,.03,glut,g,T(0,.45,.17),50,6)] if a else 0
    s=[.86,1.05,1.2][a];zm=[1.35,1.75,2.1][a]
    # Bogen aus Eisen trägt die Masken
    zc=[.75,1.05,1.3][a];B=[(1.12*cos(t),.35,zc+.62*sin(t)) for t in np.linspace(pi,0,16)];rohr([(-1.12,.35,.1)]+B+[(1.12,.35,.1)],.09,geis,9,g,None,1);rohr([(x*.93,y-.05,z*.985) for x,y,z in B],.03,glut if a else geisd,7,g,None,1)
    zz=zc+.62+.42*s;maske8(g,T(-.42*s,.22,zz+.06,-.05,.16,0),s*.9,fahl,1);maske8(g,T(.44*s,.1,zz-.08,-.05,-.16,0),s*.9,geisd,0);ringe8(g,(0,.35,zz),[q*s for q in(1.1,1.26)[:a]])
    # Vorhang aus Lava, Sänger-Feuer auf der Bühne
    if a:[rohr([(x,.42,zc+.5-abs(x)*.25),(x+.02,.4,zc*.6),(x,.38,.32)],lambda t:.07+.03*sin(t*9+x*5),lavah,8,g) for x in(np.linspace(-.95,.95,9 if a>1 else 5))]
    [flam8(g,(x,-.15+abs(x)*.25,.32),.42) for x in((-.55,0,.55) if a else(0,))];S(24);[feuerk(g,k*1.25,-1.2,.7,a>0 or k>0) for k in(-1,1)];kohlen(g,1.6,-.75,.2);hexs(g,[(U(-1.9,-1.4),U(-.9,-.4),U(.1,.16),U(.12,.35)) for _ in range(5)],bas2)
    if a>1:S(25);ausbruch(g,0,1.55,1.45,.8,.3);vulkan(g,0,1.6,1.2,1.55,2,.3,());[strom(g,[(k*1.5,.2,.3),(k*1.6,-.3,.05),(k*1.45,-1.0,.02),(k*1.75,-1.7,-.03)],.08) for k in(-1,1)]
@geb
def halle(st):# Schmiede der Kraft, Wahrzeichen: glühende Hantel auf dem Amboss
    S(31);g=kruste(2.55,st);a=PH(st);S(32);h=[1.0,1.3,1.5][a];halle8(g,0,1.15,2.5,.9,h,a,.16);[esse(g,k*1.45,1.2,h+[.45,.85,1.15][a],.3,a,0,[.45,.75,.95][a]) for k in(-1,1)[:1 if a==0 else 2]];tor8(g,T(-.62,.62,0),.62,.8,a);tor8(g,T(.62,.62,0),.62,.8,a)
    S(33);hexs(g,[(.46*cos(w)*q,-.28+.36*sin(w)*q,.2,.26+U(-.03,.03)) for q in(.55,1.25) for w in np.arange(.2,6.4,pi/3)],bas2);s=[.92,1.08,1.2][a];amboss(g,T(-.05*s,-.28,.24),s)
    r=[.42,.52,.6][a];zh=.24+1.06*s+r*.94;hantel8(g,T(0,-.3,zh,0,-.04,-.1),r,r*2.75);S(34);kugeln([(U(-.9,.9),-.3+U(-.6,.4),zh+U(-.5,.9),U(.012,.03)) for _ in range(16+16*a)],.02,gluth,g,6)
    # Hämmer: lehnen, hängen am Kran, schlagen
    if a==0:hammer8(g,T(1.1,-.6,.85,-.2,.25,.2),.8)
    else:
        for k in((1,) if a<2 else(-1,1)):
            hammer8(g,T(k*1.22,-.28,zh+.68,0,-k*.9,0),.95);hexs(g,[(k*1.92,-.28,.17,zh+.06),(k*1.78,-.02,.15,zh*.75),(k*2.05,-.05,.14,zh*.6),(k*1.72,-.5,.12,zh*.4),(k*2.05,-.48,.12,zh*.5)],bas);kugel((k*1.92,-.28,zh+.1),.12,geis,g,n=12)
    S(35);e=leer(T(-1.45,-.75,0,0,0,.5),g);Netz().box((0,0,.17),(.72,.38,.34)).ob(totholz,.03,2,True,e);Netz().box((0,0,.32),(.6,.27,.06)).ob(tuerkis,0,1,True,e);[Netz().box((x,0,.17),(.05,.42,.38)).ob(geis,.01,1,True,e) for x in(-.25,.25)];nur(kugel((0,0,.55),.2,dampf,e,(1.2,1,1),12)) if a else 0
    [hantel8(g,T(x,y,.17,0,0,q),.17,.6) for x,y,q in((1.25,-1.15,-.5),(-.75,-1.35,.3))];[feuerk(g,k*.55,-1.75,.55,a>0 or k<0) for k in(-1,1)];barren(g,1.7,-.45,.3,3,heissm if a else geis)
    if a:strom(g,[(-1.2,.5,.1),(-1.0,.1,.03),(-.95,-.5,.02),(-1.1,-1.2,.0),(-.95,-1.95,-.05)],.08)
    if a>1:S(36);vulkan(g,0,2.0,1.2,1.9,2,.28,(-pi/2-.2,-pi/2+.45),True)
@geb
def arena(st):# Kampfinsel im Lavasee, an Ketten, Wahrzeichen: Pokal
    S(41);g=kruste(2.85,st);a=PH(st);S(42);y0=.05;auf=lambda w:abs(math.remainder(w+pi/2,2*pi));drehk([(1.95,.06),(1e-4,.07)],[lavam,lavam,lavah][a],50,0,g,T(0,y0,0));L=[]
    for j,(r,z) in enumerate(((2.0,.22),(2.24,.5),(2.48,.82))[:2 if a==0 else 3]):
        k=int(2*pi*r/.3)
        for i in range(k):
            w=(i+.5*j)*2*pi/k
            if auf(w)<.42:continue
            v=auf(w)/pi;L.append((r*cos(w),y0+r*sin(w),.165,z*(.55+.75*v**1.6)+U(-.04,.06)))
    hexs(g,L,bas);S(43)
    # Insel mit Runenring, Steg aus Platten
    N=Netz()
    for P,c in zellen(1.18,17,9,.04):N.prisma([(x,y+y0) for x,y in P],.05,.3+U(-.015,.015),.97,grau(.16),None,(c[0],c[1]+y0))
    N.ob(bas2,.02,2,True,g);torus(1.0,.02,glut,g,T(0,y0,.315),50,5);hexs(g,[(U(-.05,.05)+x,-1.35-.28*i,.17,.22+.02*i) for i in range(4) for x in(-.16,.16)],bas2)
    # vier Pylone mit Ketten
    hp=[1.05,1.5,1.8][a]
    for i,w in enumerate((pi/4,3*pi/4,-pi/4+.12,-3*pi/4-.12)):
        x,y=2.05*cos(w),y0+2.05*sin(w);q=hp*(1 if i<2 else .78);esse(g,x,y,q,.24,a,0,[.4,.6,.75][a]);schatten.kette(g,(x*.9,y0+(y-y0)*.9,q*.7),(.98*cos(w),y0+.98*sin(w),.34),geis)
    # Pokal in der Mitte
    s=[.72,.9,1.05][a];hexs(g,[(0,y0+.15,.42,.5),(.32,y0+.3,.2,.42),(-.34,y0+.25,.2,.4),(.2,y0-.18,.2,.4),(-.2,y0-.2,.18,.36)],bas);pokal8(g,T(0,y0+.12,.5,0,0,0,s));flam8(g,(0,y0+.12,.5+1.62*s),[.5,.75,.95][a]);ringe8(g,(0,y0+.12,.5+1.25*s),[q*s for q in(.95,1.12)[:a]])
    S(44);[feuerk(g,k*.75,-2.1,.6,a>0 or k<0) for k in(-1,1)]
    if a:kugeln([(1.55*cos(w),y0+1.55*sin(w),U(.1,.16),U(.05,.1)) for w in np.arange(0,6.2,.6)],.07,gluth,g,8)
    if a>1:# Fontänen im See, Vulkan dahinter
        for w in(.15,pi-.15,pi/2-.55,pi/2+.55):x,y=1.6*cos(w),y0+1.6*sin(w);[rohr([(x,y,.05),(x+.12*cos(q),y+.12*sin(q),.75+U(-.15,.2)),(x+.32*cos(q),y+.32*sin(q),.2)],lambda t:.045*(1-t*.6),lavah if i%2 else lgfl,6,g) for i,q in enumerate(np.arange(0,6.2,1.05))]
        S(45);vulkan(g,0,2.55,1.35,1.9,2,.28,(-pi/2-.3,-pi/2+.35),True)
@geb
def dojo(st):# Feuertempel, Dächer aus Eisen mit Glutgrat, Wahrzeichen: Yin und Yang
    S(51);g=kruste(2.45,st);a=PH(st);S(52);f=leer(T(0,.45,0),g);hexs(f,[(x*1.32,y*1.18,.2,.3+U(-.04,.05)) for x,y in[(cos(w)/max(abs(cos(w)),abs(sin(w))),sin(w)/max(abs(cos(w)),abs(sin(w)))) for w in np.linspace(0,2*pi,27)[:-1]] if not(y<-.9 and abs(x)<.4)],bas);Netz().box((0,0,.13),(2.6,2.3,.26)).ob(bas2,.04,2,True,f);[Netz().box((0,-1.24-.2*i,.17-.09*i),(.85,.24,.14)).ob(bas,.02,2,True,f) for i in range(2)]
    dm=mat('#5a2c26',.35,.38,.25,9,.7,'#f09a70',.6,'#120404',.12)
    def stock(z,w,h,tu):
        Netz().box((0,0,z+h/2),(w*1.6,w*1.5,h)).ob(basd,.03,2,True,f);hexs(f,[(x*w*.86,y*w*.8,.095,z+h,z) for x,y in((-1,-1),(-.4,-1),(.4,-1),(1,-1),(1,0),(1,1),(-1,1),(-1,0))],bas)
        if tu:platte2d([(-w*.3,0),(-w*.24,h*.84),(w*.24,h*.84),(w*.3,0)],.1,heissm if a else glut1,0,f,T(0,-w*.77,z));[Netz().box((x*w*.5,-w*.84,z+h*.42),(.03,.03,h*.82)).ob(geisd,0,1,True,f) for x in(-.6,-.2,.2,.6)]
        else:[platte2d([(-w*.13,0),(-w*.1,h*.6),(w*.1,h*.6),(w*.13,0)],.08,glut,0,f,T(x*w*.6,-w*.77,z+h*.15)) for x in(-1,0,1)]
    LL=[[(.26,.98,.78)],[(.26,1.04,.82),(1.68,.72,.55)],[(.26,1.08,.86),(1.76,.8,.56),(2.72,.55,.46)]][a]
    for i,(z,w,h) in enumerate(LL):stock(z,w,h,i==0);dh=[.72,.55,.5][i];hier(koenig,lambda:pagode(z+h,w*1.32,dh,f,dm),gold=glut if a else geis);z=z+h+dh
    s=[.88,1.0,1.12][a];zy=z+.14+.45*s;hier(schatten,lambda:schatten.krallen(f,0,0,z-.12,.5*s,.95*s,2,geis,0));hier(koenig,lambda:yinyang(f,T(0,-.02,zy),s),gold=lgold,weissf=fahl,tief=dunkel8);[torus(q*s,.024,glut,f,T(0,-.02,zy,pi/2,0,0),46,6) for q in(.55,.67)[:a]]
    S(53);[feuerk(g,k*.85,-1.55,.65,a>0 or k<0) for k in(-1,1)];q=leer(T(1.7,-.6,0,0,0,-.2),g);hexs(q,[(x,0,.09,1.2) for x in(-.44,.44)],bas);rohr([(-.6,0,1.2),(.6,0,1.2)],.06,geis,8,q,None,1);drehk([(.32,-.03),(.34,0),(.32,.03)],lgold,28,.01,q,T(0,0,.7,pi/2,0,0));torus(.36,.02,glut if a else geisd,q,T(0,0,.7,pi/2,0,0),34,6);baum8(g,-1.8,-.3,.85,a>0)
    if a:strom(g,[(-1.35,.9,.2),(-1.75,.4,.05),(-1.35,-.5,.02),(-1.5,-1.3,.0),(-1.3,-2.0,-.05)],.075)
    if a>1:S(54);[ausbruch(g,k*1.6,1.1,1.1,.62,.2) for k in(-1,1)];hexs(g,[(k*1.6+.22*cos(w),1.1+.22*sin(w),.14,1.12+U(-.08,.05)) for k in(-1,1) for w in np.arange(0,6.2,pi/3)],bas)
@geb
def schatz(st):# Goldschmelze, Wahrzeichen: Truhe auf dem Tresor
    S(61);g=kruste(2.55,st);a=PH(st);S(62);h=[.95,1.2,1.35][a];halle8(g,.25,.55,1.9,1.35,h,a,.16);tor8(g,T(.25,-.2,0),.78,.78,a);e=leer(T(.25,-.42,.42),g);drehk([(.27,-.05),(.29,0),(.27,.05)],lgold,30,.015,e,T(0,0,0,pi/2,0,0));[rohr([(0,-.08,0),(.24*cos(w),-.08,.24*sin(w))],.028,geis,6,e,None,1) for w in np.arange(0,6.2,pi/3)];kugel((0,-.09,0),.07,glut,e,n=10)
    s=[1.05,1.3,1.5][a];hexs(g,[(.25+.75*cos(w)*q,.55+.5*sin(w)*q,.24,h+.2+U(-.03,.04),h-.1) for q in(0,.95) for w in np.arange(0,6.2,pi/4)],bas2);truhe8(g,T(.25,.5,h+.18),s)
    # Tiegel kippt, flüssiges Gold läuft in die Form
    S(63);t=[.8,1.0,1.15][a];kip=[.25,.75,.95][a];xt,yt=-1.6,-.35;[rohr([(xt+.05,yt+k*.5,0),(xt,yt+k*.42,t+.12)],.07,geis,8,g,None,1) for k in(-1,1)];rohr([(xt,yt-.55,t+.1),(xt,yt+.55,t+.1)],.05,geisd,8,g,None,1);q=leer(T(xt,yt,t,0,kip,0),g);drehk([(.12,-.42),(.3,-.36),(.38,-.1),(.39,.18),(.45,.23),(.38,.26),(.33,.12),(1e-4,.08)],geis,26,.012,q);[torus(R_,.03,glut if a else geisd,q,T(0,0,z_),26,6) for R_,z_ in((.375,-.12),(.4,.1))];drehk([(.35,.17),(1e-4,.17)],goldf,24,0,q)
    p=T(xt,yt,t,0,kip,0)@V((.42,0,.24));bx,by=-.88,yt
    if a:rohr([(p.x-.08,by,p.z+.03),(p.x+.08,by-.02,p.z-.02),(bx-.02,by-.04,p.z*.62),(bx,by-.05,p.z*.3),(bx,by-.05,.1)],lambda t_:.09-.02*t_,goldf,9,g)
    drehk([(.34,0),(.38,.18),(.3,.2),(.28,.1)],bas,20,.015,g,T(bx,by,0));drehk([(.29,.14),(1e-4,.14)],goldf if a else kupf8,24,0,g,T(bx,by,0))
    if a:strom(g,[(bx+.1,by-.28,.1),(bx+.3,by-.55,.03),(bx+.8,by-.62,.02),(.35,-1.25,.02)],.055,goldf)
    S(64);barren(g,1.35,-.75,-.3,3+(a>0));barren(g,.95,-1.45,.2,2+(a>0));MZ8(1.75,-.25,0,.28,.2+.06*a,50,g);[feuerk(g,k*.6-.1,-1.85,.55,a>0 or k<0) for k in(-1,1)];esse(g,1.65,.95,h+[.3,.7,.95][a],.26,a,0,[.45,.7,.85][a])
    ringe8(g,(.25,.5,h+.18+.42*s),[q_*s for q_ in(.92,1.06)[:a]])
    if a>1:S(65);vulkan(g,-.55,1.85,1.35,2.1,2,.27,(-pi/2-.5,-pi/2+.1),True);gm8=[(.25+(1.0+.2*(i%3))*cos(i*.8),.45+.5*sin(i*.8),h+.8+.17*i,.075) for i in range(12)];gmuenzen(g,gm8,lgold)
def lilie(par,x,y,s,m=None):# Feuerlilie
    e=leer(T(x,y,0,U(-.1,.1),U(-.1,.1),U(0,3),s),par);rohr([(0,0,0),(.03,0,.25),(0,0,.45)],.018,blatt,5,e);[ton(platte2d([(0,0),(.05,.12),(0,.32),(-.05,.12)],.012,blatt,0,e,T(0,0,.02,-.9,0,w)),U(.9,1.4)) for w in(.4,2.5,4.4)];[platte2d([(0,0),(.055,.1),(0,.26),(-.055,.1)],.012,m or lgfl,0,e,T(0,0,.43,-.75,0,w)) for w in np.arange(0,6.2,2*pi/5)];kugel((0,0,.5),.03,gluth,e,n=7)
@geb
def farm(st):# Garten auf Vulkanerde mit Glashaus, Wahrzeichen: Apfel
    S(71);g=kruste(2.55,st);a=PH(st);S(72);y0=.6;R=[.95,1.15,1.28][a];hh=[.8,.95,1.05][a];hexs(g,[(R*1.06*cos(w),y0+R*1.06*sin(w),.15,.38+U(-.05,.06)) for w in np.linspace(0,2*pi,27)[:-1] if abs(math.remainder(w+pi/2,2*pi))>.3],bas);drehk([(R*.98,.0),(R*.98,.2),(1e-4,.24)],mat('#3a2a22',0,.95,.8,7,.3,'#7a5a48',.6,'#0c0604',.25),36,0,g,T(0,y0,0))
    [ton(kugel((R*.62*cos(w)*q,y0+R*.62*sin(w)*q,.42+U(-.05,.12)),U(.17,.27)*R,gruen,g,(1,1,.9),11),U(.9,1.4)) for q in(.35,1.0) for w in np.arange(.3,6.4,pi/3.5)];rohr([(0,y0,.2),(.04,y0,.6),(0,y0,.95)],lambda t:.09*(1-.5*t),totholz,8,g);[ton(kugel((U(-.4,.4)*R,y0+U(-.3,.3)*R,.5+hh*.6+U(-.12,.2)),U(.2,.3)*R,gruen,g,n=11),U(1.0,1.5)) for _ in range(5)];kugeln([(U(-.6,.6)*R,y0-.45*R+U(-.2,.1),U(.45,1.0),.05) for _ in range(9)],.05,glut,g,8)
    glasm=geistm('#ffc890',.5,.04,.42,3,.2);nur(drehk([(R*cos(t),.34+hh*sin(t)) for t in np.linspace(0,pi/2*.97,10)],glasm,40,0,g,T(0,y0,0),deckel=False))
    for w in np.arange(0,6.2,pi/5):rohr([(R*cos(t)*cos(w),y0+R*cos(t)*sin(w),.34+hh*sin(t)) for t in np.linspace(0,pi/2*.9,8)],.026,geis,6,g,None,1)
    [torus(R*cos(t),.026,glut if(a and i==0) else geis,g,T(0,y0,.34+hh*sin(t)),46,6) for i,t in enumerate((.02,.75))];tor8(g,T(0,y0-R*.98,0),.5,.62,a,False)
    s=[.72,.9,1.08][a];za=.34+hh;hexs(g,[(0,y0,.24,za+.12,za-.12)],bas2);hier(koenig,lambda:koenig.apfel(g,T(0,y0,za+.08,0,.1,0,s),mat('#d81c28',0,.22,.08,4,.4,'#ff9a80',.4,'#2c0408',.1,coat=.7,emi='#ff2818',es=.16)),eiche=totholz,gruen=gruen);ringe8(g,(0,y0,za+.08+.48*s),[q*s for q in(.8,.97)[:a]])
    # Beete auf Asche mit Feuerlilien und Glutkürbissen
    S(73)
    for x,y,l,b,rz,art in((-1.35,-.75,1.05,.5,.25,0),(1.35,-.75,1.05,.5,-.25,1),(-.98,-1.5,.85,.42,.2,1),(1.0,-1.5,.85,.42,-.2,0)):
        e=leer(T(x,y,0,0,0,rz),g);hexs(e,[(u,v,.09,.2+U(-.03,.03)) for u,v in[(l*(t-.5),q*b/2) for t in np.linspace(0,1,7) for q in(-1,1)]+[(q*l/2,0) for q in(-1,1)]],bas2);Netz().box((0,0,.07),(l-.1,b-.1,.12)).ob(asche,.02,1,True,e)
        for i in range(4):
            X=l*(-.36+.24*i)
            if art==0:lilie(e,X,U(-.05,.05),[.55,.8,1.0][a])
            else:q=[.09,.13,.15][a];kugel((X,0,.13+q*.7),q,lava if a else kupf8,e,(1,1,.8),12);[torus(q*.96,.012,basd,e,T(X,0,.13+q*.7,pi/2,0,w,(1,.8,1)),16,4) for w in(0,1,2)];rohr([(X,0,.13+q*1.3),(X+.03,0,.13+q*1.9)],.014,blatt,5,e,None,1)
    [feuerk(g,k*.4,-1.95,.5,a>0 or k<0) for k in(-1,1)];baum8(g,-1.95,.35,.8,a>0)
    if a:esse(g,1.7,.95,[0,1.1,1.4][a],.25,a,0,.7);[nur(kugel((1.45-.1*i,.6,.6+.28*i),.16+.04*i,dampf,g,n=12)) for i in range(4)]
    if a>1:S(75);vulkan(g,-.5,1.9,1.2,1.75,2,.27,(-pi/2-.55,-pi/2+.0),True)
def becken(par,x,y,r,z,seed,aus=(),m=None):# Sinterbecken mit gewelltem Rand, Wasser läuft über
    S(seed);n=34;p1,p2=U(0,6),U(0,6);rf=lambda w:r*(1+.07*sin(3*w+p1)+.05*sin(5*w+p2));e=leer(T(x,y,0),par);v=[]
    PR_=[(1.12,0),(1.08,z*.5),(1.03,z-.05),(1.0,z+.05),(.92,z+.05),(.88,z-.06)]
    for q,zz in PR_:v+=[(rf(i*2*pi/n)*q*cos(i*2*pi/n),rf(i*2*pi/n)*q*sin(i*2*pi/n),zz) for i in range(n)]
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(5) for i in range(n)]).ob(sinter,0,1,True,e);Netz().add([(rf(i*2*pi/n)*.93*cos(i*2*pi/n),rf(i*2*pi/n)*.93*sin(i*2*pi/n),z) for i in range(n)],[tuple(range(n))]).ob(tuerkis,0,0,False,e)
    for w in aus:c,s_=cos(w),sin(w);R=rf(w);rohr([(R*.92*c,R*.92*s_,z+.02),(R*1.06*c,R*1.06*s_,z+.03),(R*1.13*c,R*1.13*s_,z*.6),(R*1.18*c,R*1.18*s_,.03)],lambda t:.075*(1-.1*t),tuerkis,8,e)
@geb
def brunnen(st):# heiße Quelle: Sinterterrassen und Geysir, Wahrzeichen: Herz
    S(81);g=kruste(2.45,st);a=PH(st);becken(g,0,.75,[.95,1.08,1.15][a],[.5,.68,.8][a],82,(-pi/2-.5,-pi/2+.45,-pi/2));becken(g,-.95,-.2,.72,[.3,.4,.46][a],83,(-pi/2-.3,-.5));becken(g,.95,-.3,.68,[.24,.32,.36][a],84,(-pi/2+.4,-2.4));becken(g,-.15,-1.0,.72,.17,85,(-pi/2,))
    z=[.5,.68,.8][a];S(86);hexs(g,[(.24*cos(w)*q,.95+.2*sin(w)*q,.16,z+[.4,.6,.7][a]*(1.1-.45*q)+U(-.04,.04)) for q in(0,1) for w in np.arange(0,6.2,pi/3)],bas);zs=z+[.42,.62,.75][a];s=[.78,.95,1.1][a];zh=zs+[.3,.55,.75][a]+.66*s
    q=leer(T(0,.9,zh,0,[.08,0,0][a],0,s),g);K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];platte2d([(x*1.2,z_*1.2-.01) for x,z_ in K],.16,lgold,.03,q,T(0,.12,0));wild.herz(q,T());ringe8(g,(0,.9,zh),[w*s for w in(1.0,1.18)[:a]])
    k=[5,11,17][a];hg=[.5,.95,1.3][a]# Geysir
    for i in range(k):w=i*2.4;d=U(.3,.75)*(.6+.35*a);rohr([(.05*cos(w),.95+.05*sin(w),zs-.05),(d*.45*cos(w),.95+d*.4*sin(w),zs+hg*U(.6,1.0)),(d*cos(w),.95+d*.8*sin(w),zs+hg*U(.1,.35)),(d*1.15*cos(w),.95+d*.95*sin(w),z+.02)],lambda t:.04*(1-.45*t),tuerkis if i%3 else sinter,7,g)
    S(87);[nur(kugel((U(-.8,.8),.95+U(-.3,.4),z+U(.2,1.6+a*.6)),U(.2,.38),dampf,g,(1.2,1,.8),12)) for _ in range(4+4*a)];[nur(kugel((x+U(-.4,.4),y+U(-.2,.2),.55+U(0,.3)),U(.16,.28),dampf,g,(1.3,1,.6),10)) for x,y in((-.95,-.2),(.95,-.3),(-.15,-1.0)) for _ in range(2)]
    S(88);hexs(g,[(1.75*cos(w)*U(.95,1.06),.55+1.45*sin(w),U(.16,.22),U(.5,.95)+.3*a) for w in np.linspace(.0,pi,12)],bas2);[feuerk(g,k_*1.15,-1.45,.6,a>0 or k_<0) for k_ in(-1,1)];lilie(g,-1.75,-.75,.9);lilie(g,1.72,-.85,.9);lilie(g,1.5,-1.1,.7)
    if a:[esse(g,k_*1.55,1.05,[0,1.3,1.6][a],.24,a,0,.7) for k_ in(-1,1)];[strom(g,[(k_*1.75,.6,.5),(k_*1.85,.1,.1),(k_*1.8,-.6,.02),(k_*1.65,-1.5,-.04)],.07) for k_ in((1,) if a<2 else(-1,1))]
    if a>1:S(89);vulkan(g,0,2.05,1.2,1.8,2,.28,(-pi/2-.6,-pi/2+.6),True)
@geb
def bank(st):# Stufenpyramide, flüssiges Gold läuft die Treppe hinab, Wahrzeichen: Goldmünze
    S(91);g=kruste(2.55,st);a=PH(st);S(92);LL=[[(2.5,.42),(1.9,.4)],[(2.7,.42),(2.15,.4),(1.6,.4)],[(2.8,.42),(2.3,.4),(1.8,.4),(1.3,.4)]][a];z=0;y0=.55
    for i,(w,h) in enumerate(LL):
        Netz().box((0,y0,z+h/2),(w-.2,w*.8-.2,h)).ob(basd,.02,1,True,g);L=[]
        for p,q in(((-w/2,-w*.4),(w/2,-w*.4)),((w/2,-w*.4),(w/2,w*.4)),((-w/2,w*.4),(-w/2,-w*.4))):
            l=math.hypot(q[0]-p[0],q[1]-p[1]);k=round(l/.27);L+=[(p[0]+(q[0]-p[0])*j/k,y0+p[1]+(q[1]-p[1])*j/k,.155,z+h+U(-.035,.035),z-.03) for j in range(k)]
        hexs(g,[c for c in L if not(abs(c[0])<.36 and c[1]<y0-w*.3)],(bas,bas2)[i%2]);Netz().box((0,y0,z+h*.97),(w-.15,w*.8-.15,.06)).ob(bas2,.01,1,True,g);z+=h
        if a and i<len(LL)-1:[flam8(g,(k*(w/2-.12),y0-w*.4+.05,z),.32) for k in(-1,1)]
    # Treppe mit Goldrinne
    n=len(LL)*4;yv=y0-LL[0][0]*.4-.38;yb=y0-LL[-1][0]*.4+.1
    for i in range(n):t=(i+.5)/n;Netz().box((0,yv+(yb-yv)*t,z*t*.5),(.86,(yb-yv)/n*1.25,z*t+.06)).ob((bas,bas2)[i%2],.012,2,True,g)
    [Netz().box((k*.5,(yv+yb)/2+.03,z*.5+.02),(.14,math.hypot(yb-yv,z),.2),T(0,0,0)).ob(geis,.02,2,True,leer(T(0,(yv+yb)/2,z*.5,math.atan2(z,yb-yv))@T(0,-(yv+yb)/2,-z*.5),g)) for k in(-1,1)]
    if a:rohr([(0,yb+.05,z+.08),(0,yb-.05,z+.05),(0,(yv+yb)/2,z*.5+.13),(0,yv+.02,.12),(0,yv-.3,.04),(.15,yv-.75,.02)],lambda t:.11+.03*sin(t*14),goldf,9,g)
    else:rohr([(0,yv-.05,.05),(0,yv-.4,.03),(.1,yv-.7,.02)],.07,glut,8,g)
    s=[.62,.76,.9][a];zm=z+.12+s;hexs(g,[(k*.42,y0-.02,.15,z+.32,z-.05) for k in(-1,1)]+[(0,y0+.1,.22,z+.16,z-.05)],bas);m_=leer(T(0,y0-.12,zm,0,[.08,0,0][a],0,s),g);wild.muenze(m_,Matrix.Identity(4),lgold,kupf8);[torus(q*s,.03,glut,g,T(0,y0-.12,zm,pi/2,0,0),50,6) for q in(1.08,1.24)[:max(1,a)]]
    S(93);[feuerk(g,k*1.05,-1.5,.65,a>0 or k<0) for k in(-1,1)];MZ8(-1.45,-.95,0,.26,.16,40,g);barren(g,1.55,-.95,.3,3);barren(g,-1.7,-.45,.5,2);kohlen(g,.65,-1.8,.18,8)
    if a>1:S(94);[ausbruch(g,k*1.6,1.35,1.2,.62,.2) for k in(-1,1)];hexs(g,[(k*1.6+.22*cos(w),1.35+.22*sin(w),.14,1.22+U(-.08,.05)) for k in(-1,1) for w in np.arange(0,6.2,pi/3)],bas)
@geb
def radio(st):# Signalvulkan mit Rauchringen, Wahrzeichen: Horn
    S(101);g=kruste(2.4,st);a=PH(st);S(102);y0=.45;H=[1.45,2.0,2.35][a];r=[1.3,1.4,1.45][a];e,rk=vulkan(g,0,y0,r,H,a,.24,[(-2.6,),(-2.7,-.35),(-2.75,-2.1,-.3)][a]);qf=lambda t:r*((1-t)**1.5*.76+.24)
    n=[22,30,36][a]# Wendeltreppe aus Säulen
    hexs(g,[(((qf(t)+.13)*cos(w)),y0+(qf(t)+.13)*sin(w),.12,H*t+.1,max(-.03,H*t-.35)) for t,w in[(i/n*.86,-pi/2-.5+i/n*2*pi*1.15) for i in range(n)]],bas)
    tor8(g,T(0,y0-r*.93,0),.5,.62,a,False);s=[.85,1.0,1.15][a];drehk([(rk*1.2,H-.06),(rk*1.25,H+.06),(rk*.95,H+.1),(rk*.85,H)],geis,24,.015,g,T(0,y0,0));q=horn8(g,T(0,y0-.05,H+.02,0,0,-.75),s)
    e2,kk=q if isinstance(q,tuple) else(None,None)
    if kk is not None and a:[torus(R_,.024,glut,e2,kk@T(0,0,z_),46,6) for R_,z_ in[(.72+.17*i,.72+.17*i) for i in range(1,[2,3,4][a])]]
    # Rauchringe steigen auf
    S(103);xr=-.95;hexs(g,[(xr+.2*cos(w),1.25+.2*sin(w),.14,1.0+.2*a+U(-.06,.06)) for w in np.arange(0,6.2,pi/3)],bas2);flam8(g,(xr,1.25,1.0+.2*a),[.4,.7,.95][a])
    for i in range([1,2,3][a]):z_=1.9+.2*a+.72*i;R_=.24+.1*i;[nur(kugel((xr-.06*i+R_*cos(w),1.1+R_*sin(w),z_),.125+.02*i,rauch1,g,n=10)) for w in np.arange(0,6.2,2*pi/14)]
    S(104);esse(g,1.5,.75,[.8,1.2,1.5][a],.25,a,0,[.4,.65,.8][a]);[feuerk(g,k*.8,-1.5,.65,a>0 or k<0) for k in(-1,1)];hexs(g,[(U(1.1,1.9),U(-.9,-.2),U(.11,.18),U(.15,.5)) for _ in range(6)],bas2);baum8(g,-1.75,-.45,.8,a>0);kohlen(g,1.2,-1.35,.2)
    if a>1:S(105);ausbruch(g,1.05,1.6,1.35,.7,.25);hexs(g,[(1.05+.26*cos(w),1.6+.26*sin(w),.16,1.38+U(-.08,.05)) for w in np.arange(0,6.2,pi/3)],bas)
bild8=vflamm('#ffe090','#ff7a1a','#6a1008',1.15)
@geb
def kino(st):# Feuerwand mit Schattenbild zwischen Basaltpylonen, Wahrzeichen: Filmrolle
    S(111);g=kruste(2.6,st);a=PH(st);S(112);b=[2.0,2.3,2.5][a];h=[1.2,1.45,1.6][a];y0=.95;z0=.32;B=b/2
    hexs(g,[(k*(B+.12+.24*i),y0+.12*j+.1,.18,(h+z0)*(1.12-.22*i)+U(-.06,.06)) for k in(-1,1) for i in range(3) for j in(0,1)],bas);hexs(g,[(-B+b*i/8,y0+.38,.2,h+z0+.12+U(-.06,.1)) for i in range(9)],bas2);Netz().box((0,y0+.12,z0+h+.1),(b+.75,.42,.2)).ob(geis,.03,2,True,g);Netz().box((0,y0+.12,z0+h+.1),(b+.78,.45,.05)).ob(glut if a else geisd,0,1,True,g);Netz().box((0,y0,z0-.12),(b+.4,.36,.22)).ob(bas,.03,2,True,g)
    platte2d([(-B,0),(-B,h),(B,h),(B,0)],.04,bild8 if a else mat('#4a2a22',0,.8,.3,5,0,None,.3,'#100604',.1,emi='#ff4a10',es=.25),0,g,T(0,y0-.02,z0));yb=y0-.07;dm=dunkel8;sc=lambda L,d=0,m=None:platte2d(L,.02,m or dm,0,g,T(0,yb-d,z0))
    sc([(-B,0),(-B,h*.3),(-B*.75,h*.42),(-B*.55,h*.3),(-B*.3,h*.55),(-B*.18,h*.72),(-B*.02,h*.72),(B*.12,h*.52),(B*.4,h*.3),(B*.7,h*.38),(B,h*.24),(B,0)],0,mat('#6a1a0c',0,.9,0,5,0,None,0,var=0,emi='#c02808',es=.6 if a else .1));sc([(-B,0),(-B,h*.14),(-B*.4,h*.2),(B*.2,h*.12),(B,h*.18),(B,0)],.015)
    # Drache und Ritter als Schattenriss
    sc([(x*h*.62+B*.38,z*h*.62+h*.42) for x,z in((-.95,.22),(-.72,.36),(-.55,.3),(-.4,.38),(-.25,.95),(.0,.62),(.12,1.0),(.3,.62),(.62,.85),(.55,.4),(.85,.18),(1.15,.3),(1.0,.05),(.6,.08),(.3,.0),(.2,-.22),(.08,-.02),(-.15,.0),(-.25,-.2),(-.32,.05),(-.5,.12),(-.7,.1))],.03)
    if a:sc([(x*h*.5-B*.62,z*h*.5+h*.13) for x,z in((-.12,0),(-.14,.45),(-.2,.75),(-.08,.8),(-.1,1.0),(.02,1.12),(.12,1.0),(.08,.8),(.2,.78),(.52,1.12),(.56,1.07),(.26,.62),(.14,.45),(.14,0))],.03);nur(kugeln([(U(-B,B)*.9,yb-.04,z0+h*U(.55,.95),U(.012,.025)) for _ in range(18)],.02,gluth,g,6))
    if a:# Lavafall links und rechts
        for k in((-1,1) if a>1 else(-1,)):rohr([(k*(B+.22),y0+.05,h+z0+.15),(k*(B+.22),y0-.16,h+z0),(k*(B+.22),y0-.2,.5),(k*(B+.28),y0-.3,.06),(k*(B+.35),y0-1.0,.02),(k*(B+.1),y0-1.9,.0)],lambda t:.1+.03*sin(t*20),lavah,9,g)
    s=[.52,.64,.76][a];zr=z0+h+.2+.88*s;hexs(g,[(k*.3,y0+.1,.14,z0+h+.42,z0+h+.1) for k in(-1,1)],bas);rolle8(g,T(0,y0-.02,zr,pi/2,0,0),s);[torus(q*s,.024,glut,g,T(0,y0-.02,zr,pi/2,0,0),50,6) for q in(1.08,1.24)[:a]]
    S(113)
    for j in range([1,2,2][a]):
        for x in((-.85,0,.85) if j==0 else(-.45,.45)):yy=-.3-.52*j;Netz().box((0,0,.24),(.68,.26,.1),T(x,yy,0,0,0,U(-.06,.06))).ob(bas,.025,2,True,g);hexs(g,[(x+q*.22,yy,.11,.2) for q in(-1,1)],bas2)
    pr=leer(T(0,-1.5,0),g);hexs(pr,[(0,0,.2,.45),(.2,.08,.12,.3),(-.2,.06,.12,.26)],bas2);drehk([(.12,.44),(.27,.56),(.3,.68),(.24,.68),(.18,.58)],geis,18,.01,pr);kugel((0,0,.62),.2,gluth,pr,(1,1,.4),12);flam8(pr,(0,0,.64),[.4,.6,.8][a]);[feuerk(g,k*1.5,-.95,.7,a>0 or k<0,.45) for k in(-1,1)];kohlen(g,-1.0,-1.6,.18,8);hexs(g,[(U(1.0,1.6),U(-1.7,-1.4),U(.1,.15),U(.1,.3)) for _ in range(4)],bas2)
    if a>1:S(114);[ausbruch(g,k*1.75,1.35,1.35,.58,.2) for k in(-1,1)];hexs(g,[(k*1.75+.22*cos(w),1.35+.22*sin(w),.14,1.36+U(-.08,.05)) for k in(-1,1) for w in np.arange(0,6.2,pi/3)],bas)
@geb
def festung(st):# Vulkanfestung, das Schwert steckt frisch geschmiedet im Krater
    S(121);g=kruste(3.05,st,.22);a=PH(st);S(122);H=[1.75,2.2,2.5][a];e,rk=vulkan(g,0,1.0,[1.6,1.7,1.78][a],H,a,.29,[(-2.4,),(-2.45,-.7),(-2.6,-2.15,-1.0,-.5)][a]);S(123);hm=[1.0,1.15,1.25][a]
    def wall(p,q,h):
        l=math.hypot(q[0]-p[0],q[1]-p[1]);k=round(l/.29);hexs(g,[(p[0]+(q[0]-p[0])*i/k,p[1]+(q[1]-p[1])*i/k,.18,h+(.16 if i%2 else -.06)+U(-.03,.03)) for i in range(k+1)],bas);m=((p[0]+q[0])/2,(p[1]+q[1])/2);w=math.atan2(q[1]-p[1],q[0]-p[0]);Netz().box((0,0,0),(l,.42,.12),T(*m,h*.55,0,0,w)).ob(geis,.02,2,True,g);Netz().box((0,0,0),(l,.45,.035),T(*m,h*.55,0,0,w)).ob(glut if a else geisd,0,1,True,g)
    wall((-2.05,-.35),(-.95,-.75),hm);wall((.95,-.75),(2.05,-.35),hm);wall((-2.05,-.35),(-2.25,.7),hm*.9);wall((2.25,.7),(2.05,-.35),hm*.9)
    [esse(g,k*.98,-.8,[1.45,1.8,2.05][a],.36,a,0,[.55,.8,.95][a]) for k in(-1,1)];[esse(g,k*2.15,-.35,[1.15,1.45,1.7][a],.3,a,0,[.4,.65,.8][a]) for k in(-1,1)];halle8(g,0,-.62,1.35,.5,1.3,a,.14,krone=.05);tor8(g,T(0,-.98,0),.86,1.0,a);platte2d([(-.75,0),(-.55,.3),(-.18,.26),(0,.52),(.18,.26),(.55,.3),(.75,0)],.3,geis,.03,g,T(0,-.7,1.32));wild.schaedel(T(0,-1.05,1.6,0,0,0,.36),g)
    # Schwert: Griff kalt, Klinge glüht zum Krater hin
    s=[.92,1.1,1.28][a];S(125);q=leer(T(0,1.0,H-.3,0,[.1,.05,0][a],0,s),g);kl8=mat('#a8a0a0',.8,.3,.2,7,.8,'#ffffff',.5,'#1a1010',.08);platte2d([(-.2,-.2),(-.32,.3),(-.3,1.0),(-.29,2.0),(.29,2.0),(.3,1.0),(.32,.3),(.2,-.2)],.12,kl8,.03,q);platte2d([(-.205,-.2),(-.33,.3),(-.31,.95),(-.12,.75),(0,1.1),(.12,.8),(.31,1.0),(.33,.3),(.205,-.2)],.135,heissm,0,q);platte2d([(-.04,.1),(-.05,1.9),(.05,1.9),(.04,.1)],.16,glut if a else glut1,.004,q)
    platte2d([(-.86,2.3),(-.6,1.98),(-.26,1.92),(.26,1.92),(.6,1.98),(.86,2.3),(.6,2.18),(.24,2.16),(-.24,2.16),(-.6,2.18)],.22,lgold,.03,q);kugel((0,-.12,2.05),.13,glut,q,n=16);rohr([(0,0,2.1),(0,0,2.68)],.07,leder8,9,q,None,1);[torus(.075,.018,lgold,q,T(0,0,z),16,6) for z in(2.24,2.4,2.56)];kugel((0,0,2.76),.12,lgold,q,n=14);[torus(q_,.026,glut,q,T(0,0,z,.2,.1,0),44,6) for q_,z in((.62,.85),(.74,1.35))[:a]]
    S(126);[feuerk(g,k*.65,-1.75,.75,a>0 or k<0) for k in(-1,1)];kohlen(g,-1.6,-1.6,.25);barren(g,1.6,-1.55,.4,3,geis if a<1 else heissm);hexs(g,[(U(-2.3,2.3),U(-2.2,-1.7),U(.1,.16),U(.08,.3)) for _ in range(7)],bas2);[strom(g,[(k*1.45,-.3,.3),(k*1.45,-1.0,.05),(k*1.25,-1.6,.02),(k*1.5,-2.4,-.04)],.085) for k in((-1,1)[:a])]
    if a>1:[ausbruch(g,k*1.35,1.5,H*.6,.75,.25) for k in(-1,1)];hexs(g,[(k*1.35+.26*cos(w),1.5+.26*sin(w),.17,H*.61+U(-.08,.05)) for k in(-1,1) for w in np.arange(0,6.2,pi/3)],bas)
@geb
def bauplatz(st):
    S(131);g=kruste(2.35,1);S(132);hexs(g,[(U(-1.4,.2),U(.2,1.0),U(.15,.22),U(.2,.9)) for _ in range(12)],bas);amboss(g,T(.85,-.1,0,0,0,-.3),.6);hammer8(g,T(.95,-.15,1.05,0,1.2,-.3),.55);barren(g,-.95,-.75,.3,3,geis);kohlen(g,.2,-.8,.35,18);flam8(g,(.2,-.8,.1),.6);feuerk(g,-.95,-1.5,.6);baum8(g,-1.55,.2,.8,False)
SK={}
def lavalicht():
    def sun(dv,e,c,w):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c);l.angle=w;o=bpy.data.objects.new('s',l);o.visible_glossy=False;bpy.context.scene.collection.objects.link(o);o.rotation_euler=(-V(dv)).to_track_quat('-Z','Y').to_euler()
    sun((-1.0,1.0,.35),2.3,'#ff7a30',.2);sun((1,-.1,.2),1.0,'#ff6a20',.3)
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);g=kruste(2.55,st);a=PH(st);S(122);wk.kammer(g,a,wk.pal(gross=0.93,wandart='stein',wand=bas,wand2=basd,rahmen=lgold,rand=lgold,dach=obsi,fenster=gluth,tuer=geisd,holz=geisd,stoff=leder8,licht=glut,kugel=mat('#ff7a18',0,.05,0,5,0,None,0,var=0,coat=1,emi='#ff6a10',es=1.2),auge=glut,ring=glut,wf=sinter,z0=0))
def setze(f,st,M=None):
    allein=M is None;sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st)
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
    if allein:lavalicht()
LICHTL=dict(sonne=2.9,himmel=.62,hc=('#9aa4bc','#a89a98'),rand=0,schein=.75,bel=.25)
if __name__=='__main__':haupt(G,setze,FL,'l','lfeuer.json',LICHTL,mat('#3a3840',0,.9,.4,5))
