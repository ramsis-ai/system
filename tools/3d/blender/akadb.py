# Akademie = Baum des Wissens in jedem Zeitalter (Entwurf 27.12.2026, Wahl Ramsis: Baum, der Hut mit Quaste bleibt das Wahrzeichen)
# python akadb.py <zeit> <stufe> [Proben] [Breite] [t]   zeit: koenig maschine neon schatten blut geist lava eis   (Wildnis: akad3.py b). Schreibt ak_<zeit>_<stufe>.png
# Ein gemeinsamer Bauplan (wbaum): Stamm, Wurzeln, Äste mit Krone, Plattform mit Leiter, zweite Plattform mit Hängebrücke, Ausguck mit dem Hut als Dach, Laternen.
# Je Zeitalter wechseln Sockel, Materialien, Art der Krone, Laternen und ein paar eigene Zutaten (STIL).
import sys,importlib
Z=sys.argv[1];MOD={'koenig':'koenig','maschine':'maschine','neon':'neon','schatten':'schatten','blut':'blut','geist':'geister','lava':'lava','eis':'eis'}[Z]
_a=sys.argv;sys.argv=['x','d'];M=importlib.import_module(MOD);sys.argv=_a;globals().update({k:v for k,v in vars(M).items() if not k.startswith('__')})
import kit,wild
PHA=lambda st:0 if st<3 else 1 if st<5 else 2
def X(n,ers):# Material nach Namen, mit Ersatz, falls es in diesem Zeitalter anders heißt
    v=globals().get(n)
    if v is None:print('FEHLT',n);return ers
    return v
def hut2(M_,par,s,mk,mb,ms,mq):
    e=leer(M_,par);drehk([(.2*s,0),(.23*s,.15*s),(.17*s,.2*s)],mk,14,.01,e);Netz().box((0,0,.23*s),(.66*s,.66*s,.055*s),T(rz=pi/4)).ob(mb,.015,1,True,e)
    rohr([(0,0,.27*s),(.2*s,-.2*s,.28*s),(.3*s,-.3*s,.2*s),(.31*s,-.31*s,.02*s)],.02*s,ms,6,e,None,4,True);drehk([(.0,0),(.055*s,.04*s),(.03*s,.15*s)],mq,8,0,e,T(.31*s,-.31*s,-.12*s));return e
def kugellaub(m1,m2,deko=None,fl=(.75,.9)):
    def f(g,p,s,n):
        for i in range(n):
            q=V(p)+V((U(-.6,.6)*s,U(-.6,.6)*s,U(-.3,.4)*s));r=s*U(.42,.62);ton(kugel(q,r,m1 if i%2 else m2,g,(1,1,U(*fl)),10),U(.8,1.2))
            if deko:deko(g,q,r,i)
    return f
def lat(g,p,l,ml,mr,farbe,e=5):
    rohr([p,(p[0],p[1],p[2]-l)],.012,mr,5,g,None,1);z=p[2]-l;drehk([(.03,z),(.085,z-.03),(.085,z-.05)],mr,8,.005,g,T(p[0],p[1],0));kugel((p[0],p[1],z-.13),.075,ml,g,(1,1,1.15),10);drehk([(.07,z-.21),(.07,z-.23),(.02,z-.26)],mr,8,.005,g,T(p[0],p[1],0));punktlicht((p[0],p[1],z-.13),e,farbe,.1,g)
def deck(g,x,y,z,r,n,mb,mp,ms,luecke=None):
    N_=Netz()
    for i in range(n):a=i*2*pi/n;N_.box((r*.6,0,0),(r*.86,2*pi*r*.62/n,.06),T(x,y,z,0,0,a),grau(.2),.01)
    N_.ob(mb,.012,1,True,g);drehk([(r*.2,z-.03),(r*.2,z+.035)],mb,10,0,g,T(x,y,0));Q=[]
    for i in range(n):
        a=(i+.5)*2*pi/n
        if luecke and any(abs((a-l+pi)%(2*pi)-pi)<.42 for l in luecke):
            if len(Q)>1:rohr(Q,.017,ms,5,g,None,1)
            Q=[];continue
        p=(x+r*.98*cos(a),y+r*.98*sin(a));stamm((*p,z),(*p,z+.42),.03,g,mp,False);Q.append((*p,z+.38))
    if len(Q)>1:rohr(Q,.017,ms,5,g,None,1)
def zinnen_(g,x,y,z,r,m,luecke=None,n=20):
    N_=Netz()
    for i in range(n):
        w=(i+.5)*2*pi/n
        if luecke and any(abs((w-l+pi)%(2*pi)-pi)<.36 for l in luecke):continue
        h=.3 if i%2 else .15;N_.box((0,0,0),(.14,2*pi*r/n*.96,h),T(x+r*.95*cos(w),y+r*.95*sin(w),z+h/2,0,0,w),grau(.12),.008)
    N_.ob(m,.015,1,True,g)
def steinern(g,a,C,x0,y0,r0,z1,x2,y2,z2,bw,lw,E,L):# Königreich: Balkon mit Zinnen, steinerne Treppe, Turm und Bogenbrücke statt Holz und Seil
    m=C['stein'];m2=C.get('stein2',m);R=1.08
    drehk([(R*.3,z1-.12),(R*.9,z1-.12),(R,z1-.03),(R,z1+.05),(R*.3,z1+.05)],m2,28,.015,g,T(x0,y0,0));zinnen_(g,x0,y0,z1+.05,R,m,[lw,bw])
    for i in range(8):w=i*pi/4+.2;stamm((x0+r0*.85*cos(w),y0+r0*.85*sin(w),z1-.75),(x0+.92*cos(w),y0+.92*sin(w),z1-.1),.06,g,m,False)
    n=9;N_=Netz();ys=y0-R-.27 # Treppe vorn, von rechts hinauf zur Lücke im Geländer
    for i in range(n):h=(i+1)*z1/n;N_.box((x0+1.55-(i+.5)*1.5/n,ys,h/2),(1.5/n+.012,.5,h),None,grau(.1),.006)
    N_.box((x0-.12,ys,z1/2),(.3,.5,z1),None,grau(.1),.006);N_.ob(m,.012,1,True,g);[kugel((x0+1.62,ys+k*.2,.2),.09,C['hut'][2],g,n=10) for k in(-1,1)]
    n=Netz();turm(n,x2,y2,0,z2,.5,.47,.2,.3,.16);n.ob(m,.018,2,True,g);drehk([(.45,z2-.06),(.66,z2-.06),(.68,z2+.04),(.2,z2+.04)],m2,24,.012,g,T(x2,y2,0));zinnen_(g,x2,y2,z2+.04,.68,m,[bw+pi],14)
    [Netz().box((0,0,0),(.03,.16,.34)).ob(C['licht'],.004,1,True,g,T(x2+.5*cos(w),y2+.5*sin(w),z2*.55,0,0,w)) for w in(-pi/2,-.35)] # schmale Fenster im Turm
    p0=V((x0+R*cos(bw),y0+R*sin(bw),z1+.03));p1=V((x2-.68*cos(bw),y2-.68*sin(bw),z2+.02));d=(p1-p0);q=V((-d.y,d.x,0)).normalized()*.22;N_=Netz();k_=9
    kurve=lambda t,h=0:p0.lerp(p1,t)+V((0,0,.1*4*t*(1-t)+h))
    for i in range(k_):
        p=kurve((i+.5)/k_);M_=T(p.x,p.y,p.z,0,-math.atan2(d.z,d.xy.length),math.atan2(d.y,d.x));N_.box((0,0,0),(d.length/k_*1.02,.5,.07),M_,grau(.1),.006)
        for s_ in(-1,1):N_.box((0,s_*.23,.12),(d.length/k_*(.98 if i%2 else .6),.07,.2 if i%2 else .14),M_,grau(.12),.006)
    N_.ob(m,.012,1,True,g);rohr([kurve(0,-.55),kurve(.5,-.12),kurve(1,-.6)],.09,m2,8,g,None,6)
    [L((p[0],p[1],p[2]-.3),.4+.1*i) for i,p in enumerate(E[:3])];[L((x0+1.0*cos(w),y0+1.0*sin(w),z1-.12),.3) for w in(lw-.75,lw+.9)]
def wbaum(g,a,C):# a = Ausbau 0, 1, 2 (Stufe 1, 3, 5). Lokal: x nach rechts im Bild, -y zur Kamera
    ms,mb,mp,mr=C['stamm'],C['bohle'],C['pfosten'],C['seil'];x0,y0=-.85,.3;H=(2.5,3.3,3.9)[a];r0=(.4,.5,.6)[a];S(161)
    ton(rohr([(x0,y0,-.05),(x0+.07,y0+.04,H*.35),(x0-.06,y0+.07,H*.7),(x0+.02,y0,H)],lambda t:r0*(1-.5*t)*(1+.05*sin(t*15)),ms,12,g),.85)
    for i in range(8):w=i*.8+U(-.15,.15);l=r0*U(2.0,2.7);rohr([(x0+r0*.45*cos(w),y0+r0*.45*sin(w),.6),(x0+l*.55*cos(w),y0+l*.55*sin(w),.2),(x0+l*cos(w+.3),y0+l*sin(w+.3),-.03)],lambda t:r0*.45*(1-t)+.03,ms,8,g)
    S(162);A=[(-.2,1.5,.78),(1.1,1.35,.9),(2.2,1.45,.7),(3.3,1.25,.86),(4.4,1.5,.74),(1.7,1.0,.98),(-.7,1.05,.96)][:3+2*a];E=[]
    for w,l,t in A:
        z=H*t;p=(x0+l*cos(w),y0+l*sin(w),z+.55*l);rohr([(x0,y0,z-.15),(x0+l*.5*cos(w),y0+l*.5*sin(w),z+.12*l),p],lambda q:r0*.38*(1-q)+.04,ms,8,g);C['laub'](g,p,.62+.13*a,5+2*a);E.append(p)
    C['laub'](g,(x0,y0,H+.25),.8+.18*a,7+4*a)
    z1=1.45;x2,y2,z2=1.72,-.3,1.75;bw=math.atan2(y2-y0,x2-x0);lw=-pi/2;L=lambda p,l=.45:lat(g,p,l,C['licht'],mp,C['farbe'])
    if a==0:stamm((.9,-1.0,0),(.9,-1.0,1.1),.06,g,mp,False);hut2(T(.9,-1.0,1.1,0,0,.3),g,.95,*C['hut']);L((E[0][0],E[0][1],E[0][2]-.3),.5)
    if a>0 and C.get('stein'):steinern(g,a,C,x0,y0,r0,z1,x2,y2,z2,bw,lw,E,L)
    elif a>0:# Plattform rund um den Stamm, Leiter, zweite Plattform mit Hängebrücke
        deck(g,x0,y0,z1,1.08,16,mb,mp,mr,[lw,bw])
        for i in range(6):w=i*pi/3+.3;stamm((x0+r0*.9*cos(w),y0+r0*.9*sin(w),z1-.7),(x0+.9*cos(w),y0+.9*sin(w),z1-.04),.045,g,mp,False)
        lx,ly=x0+1.06*cos(lw),y0+1.06*sin(lw);fx,fy=x0+1.8*cos(lw),y0+1.8*sin(lw);s_=V((-sin(lw),cos(lw),0))*.2
        for k in(-1,1):stamm(V((fx,fy,0))+k*s_,V((lx,ly,z1+.3))+k*s_,.035,g,mp,False)
        for i in range(1,7):t=i/7.2;p=V((fx,fy,0)).lerp(V((lx,ly,z1+.3)),t);stamm(p-s_*1.15,p+s_*1.15,.025,g,mp,False)
        ton(drehk([(.26,0),(.2,z2*.5),(.17,z2)],C.get('mast',ms),10,.015,g,T(x2,y2)),.8);deck(g,x2,y2,z2,.62,10,mb,mp,mr,[bw+pi]);[stamm((x2+.15*cos(w),y2+.15*sin(w),z2-.5),(x2+.6*cos(w),y2+.6*sin(w),z2-.04),.035,g,mp,False) for w in(0,2.1,4.2)]
        p0=V((x0+1.08*cos(bw),y0+1.08*sin(bw),z1+.03));p1=V((x2-.62*cos(bw),y2-.62*sin(bw),z2+.03));d=(p1-p0);q=V((-d.y,d.x,0)).normalized()*.2;N_=Netz();n_=9
        kurve=lambda t,h=0:p0.lerp(p1,t)+V((0,0,-.22*4*t*(1-t)+h))
        for i in range(n_):p=kurve((i+.5)/n_);N_.box((0,0,0),(d.length/n_*.8,.46,.04),T(p.x,p.y,p.z,0,-math.atan2(d.z,d.xy.length),math.atan2(d.y,d.x)),grau(.2),.008)
        N_.ob(mb,.01,1,True,g)
        for k in(-1,1):rohr([kurve(t,.4)+k*q*1.1 for t in np.linspace(0,1,7)],.016,mr,5,g,None,2);rohr([kurve(t,-.02)+k*q for t in np.linspace(0,1,7)],.014,mr,5,g,None,2);[rohr([kurve(t,.4)+k*q*1.1,kurve(t,0)+k*q],.008,mr,4,g,None,1) for t in np.linspace(.12,.88,6)]
        [L((p[0],p[1],p[2]-.3),.4+.1*i) for i,p in enumerate(E[:3])];L(tuple(kurve(.5,-.03)-q),.3);[L((x0+1.0*cos(w),y0+1.0*sin(w),z1-.03),.32) for w in(lw-.75,lw+.9)]
    if a==1:stamm((x2+.3,y2+.3,z2),(x2+.3,y2+.3,z2+.55),.045,g,mp,False);hut2(T(x2+.3,y2+.3,z2+.55,0,0,.3),g,.9,*C['hut'])
    if a==2:# Ausguck mit dem Hut als Dach
        [stamm((x2+.42*cos(w),y2+.42*sin(w),z2),(x2+.36*cos(w),y2+.36*sin(w),z2+.95),.04,g,mp,False) for w in(pi/4+i*pi/2 for i in range(4))];hut2(T(x2,y2,z2+.93,0,0,0),g,2.15,*C['hut']);[L((p[0],p[1],p[2]-.3),.45) for p in E[3:6]]
    if C.get('extra'):S(165);C['extra'](g,a,dict(x0=x0,y0=y0,H=H,r0=r0,z1=z1,x2=x2,y2=y2,z2=z2,E=E))
# ---------- Stile ----------
def stil():
    gr1=mat('#2f8f3a',0,.85,.4,5,.3,'#8fe07a',.5,'#062a10',.25);gr2=mat('#4fae3c',0,.85,.4,5,.3,'#b6f08a',.5,'#0a3010',.25)
    if Z=='koenig':# gepflegte Eiche des Königs: Mauerring, Balkon mit Zinnen, Treppe, Turm und Bogenbrücke aus Stein, Blüten und goldene Äpfel, blaue Banner
        bl_=mat('#ffe4ee',0,.7,.2,5,.2,'#ffffff',.4,'#c06a8a',.1);k1=mat('#2c8a46',0,.85,.4,5,.3,'#8fe0a0',.5,'#052a14',.2);k2=mat('#3fa052',0,.85,.4,5,.3,'#a8f0b0',.5,'#083018',.2)
        def dk(g,q,r,i):
            [kugel(q+V((U(-.75,.75)*r,-r*U(.55,.95),U(-.5,.8)*r)),U(.05,.085),bl_,g,n=6) for _ in range(4)]
            if i%3==0:kugel(q+V((U(-.5,.5)*r,-r*.85,U(-.5,.3)*r)),.075,gold,g,n=8)
        def ex(g,a,I):
            n=Netz();turm(n,I['x0'],I['y0'],0,.5+.12*a,I['r0']*2.0,I['r0']*1.9,.2,.3,.16,oeffn=lambda w,z:abs(math.remainder(w+pi/2,2*pi))<.5);n.ob(quad,.018,2,True,g)
            if a>0:[fahne((I['x0']+1.12*cos(w),I['y0']+1.12*sin(w),I['z1']-.1),.42,.72,dach,g,w+pi/2) for w in(-2.5,-.75)];laterne(1.25,-1.75,1.1,g);laterne(-2.05,-.75,1.1,g)
            if a>1:fahne((I['x2'],I['y2']-.72,I['z2']-.12),.4,.62,X('purpur',rot),g,0);kristall((I['x2'],I['y2'],I['z2']+1.5),.09,.34,blau,g);[Netz().box((0,0,0),(.5,.16,.3),T(I['x0']+2.0*cos(w),I['y0']+2.0*sin(w),.15,0,0,w+pi/2)).ob(k1,.06,2,True,g) for w in(2.0,2.5,3.0,3.5)]
        return dict(stamm=X('eiche',holz),stein=quad,stein2=X('quadd',stein2),bohle=X('eiche',holz),pfosten=gold,seil=gold,licht=licht,farbe='#ffc060',hut=(X('purpur',rot),dach,gold,gold),extra=ex,laub=kugellaub(k1,k2,dk,(.82,.95)))
    if Z=='maschine':# Baum aus Kupferrohren, Herbstlaub, Zahnräder, Dampf
        h1=mat('#d9701e',0,.8,.4,5,.3,'#ffc07a',.5,'#3a1204',.25);h2=mat('#b8431a',0,.8,.4,5,.3,'#ff9a6a',.5,'#2a0a04',.25)
        def rad(g,M_,R):e=leer(M_,g);torus(R,R*.16,messing,e,None,24,8);drehk([(R*.28,-R*.1),(R*.28,R*.1)],kupfer,12,.01,e);[Netz().box((0,0,0),(R*2,R*.14,R*.12),T(rz=k*pi/3)).ob(messing,.01,1,True,e) for k in range(3)];[Netz().box((R*1.12,0,0),(R*.22,R*.26,R*.2),T(rz=0)).ob(messing,.01,1,True,leer(T(rz=k*pi/5),e)) for k in range(10)]
        def ex(g,a,I):
            for k,z in enumerate(np.linspace(.5,I['H']*.8,3+a)):torus(I['r0']*(1.02-.5*z/I['H']*.9)+.02,.035,messing,g,T(I['x0'],I['y0'],z),28,8)
            rohr([(I['x0']+(I['r0']+.08)*cos(w),I['y0']+(I['r0']+.08)*sin(w),.1+w*.22) for w in np.linspace(-2.2,-2.2+2.2*pi,14)],.05,kupfer,8,g,None,3)
            rad(g,T(I['x0'],I['y0']-I['r0']*.78,.95,pi/2,0,0),.3)
            if a>0:rad(g,T(I['x0']+.42,I['y0']-I['r0']*.7,1.05,pi/2,0,0),.17);lampe(1.5,-1.6,1.15,g);lampe(-2.0,-.8,1.15,g)
            if a>1:rad(g,T(I['x2'],I['y2']-.66,I['z2']-.25,pi/2,0,0),.24);drehk([(.09,0),(.07,.7),(.1,.74)],kupfer,10,.01,g,T(I['x2']+.35,I['y2']+.3,I['z2']));[kugel((I['x2']+.35+U(-.1,.1),I['y2']+.3,I['z2']+.95+.22*i),.12+.05*i,X('dampf',weissf),g,n=10) for i in range(3)]
        return dict(stamm=kupfer,mast=X('ziegel',rot),bohle=X('eisen',stahl),pfosten=messing,seil=messing,licht=X('gl_',licht),farbe='#ffb050',hut=(kupfer,messing,X('eisen',stahl),X('rotk',rot)),extra=ex,
            laub=kugellaub(h1,h2,lambda g,q,r,i:kugel(q+V((U(-.5,.5)*r,-r*.85,U(-.4,.3)*r)),.06,messing,g,n=8) if i%4==0 else 0))
    if Z=='neon':# Datenbaum: dunkler Stamm mit Neonringen, Krone aus Lichtkristallen
        def lb(g,p,s,n):
            k=3 if n<9 else 5;F=(cyan,pink,lila)
            for i in range(k):
                r=s*(1.0-.18*i)*(1.0 if n<9 else 1.25);z=p[2]-.2*s+i*.3*s;w=U(0,1)
                drehk([(r,0),(r,.035),(r*.3,.06)],X('nacht',stein) if i%2 else X('petrol',stein),6,.004,g,T(p[0],p[1],z,0,0,w));torus(r*1.01,.02,F[i%3],g,T(p[0],p[1],z+.018,0,0,w),6,6)
            drehk([(.03,-.2*s),(.03,(k-1)*.3*s-.2*s)],cyan,6,0,g,T(p[0],p[1],p[2]))
            for i in range(n//2+1):q=V(p)+V((U(-1,1)*s,U(-1,1)*s,U(-.1,1.3)*s));Netz().box((0,0,0),(.08,.08,.08),T(q.x,q.y,q.z,U(0,3),U(0,3),U(0,3))).ob(F[i%3],0,1,True,g)
        def ex(g,a,I):
            for z in np.linspace(.45,I['H']*.85,3+a):torus(I['r0']*(1.02-.45*z/I['H'])+.02,.022,cyan if int(z*10)%2 else pink,g,T(I['x0'],I['y0'],z),32,6)
            if a>0:torus(1.1,.02,cyan,g,T(I['x0'],I['y0'],I['z1']-.05),48,6);torus(.64,.02,pink,g,T(I['x2'],I['y2'],I['z2']-.05),40,6);lat4(1.5,-1.6,1.2,g);lat4(-2.0,-.8,1.2,g)
            if a>1:torus(.78,.025,cyan,g,T(I['x2'],I['y2'],I['z2']+1.47,0,0,pi/4),4,6)
        return dict(stamm=nacht,bohle=X('weiss',weissf),pfosten=X('chrom',stahl),seil=cyan,licht=cyan,farbe='#40e0ff',hut=(nacht,X('weiss',weissf),cyan,pink),extra=ex,laub=lb)
    if Z=='schatten':# toter Obsidianbaum, die Krone brennt als violettes Seelenfeuer
        def lb(g,p,s,n):
            for i in range(max(2,n//2)):q=V(p)+V((U(-.55,.55)*s,U(-.55,.55)*s,U(-.3,.2)*s));flamme(tuple(q),s*U(.7,1.1),g,vio if i%2 else mag);kristall(q+V((U(-.2,.2),U(-.2,.2),-.1)),.06,.3,vio,g,(U(-.6,.6),U(-.6,.6),0))
        def ex(g,a,I):
            for w in np.linspace(0,2*pi,6,endpoint=False):horn_((I['x0']+I['r0']*1.3*cos(w),I['y0']+I['r0']*1.3*sin(w),.0),(I['x0']+I['r0']*1.9*cos(w),I['y0']+I['r0']*1.9*sin(w),.5),(I['x0']+I['r0']*1.5*cos(w),I['y0']+I['r0']*1.5*sin(w),1.0),.08,g)
            if a>0:lat5(1.5,-1.6,1.15,g);lat5(-2.0,-.8,1.15,g)
        return dict(stamm=obs,bohle=obsd,pfosten=X('bein',knochen),seil=X('dgold',gold),licht=vio,farbe='#a060ff',hut=(obs,obsd,X('dgold',gold),vio),extra=ex,laub=lb)
    if Z=='blut':# Rosenbaum des Fürstenhauses: dunkles Holz, blutrotes Laub, offene Rosen, Gold
        b1=mat('#1c0a10',0,.85,.4,5,.3,'#5a2030',.5,'#050103',.2);b2=mat('#2a0c14',0,.85,.4,5,.3,'#6a2838',.5,'#070104',.2)
        def ex(g,a,I):
            if a>0:[fahne((I['x0']+1.1*cos(w),I['y0']+1.1*sin(w),I['z1']-.02),.42,.7,X('dachr',rot),g,w+pi/2) for w in(-2.3,-.35)]
            mond6(g,I['x0']+.15,I['y0']+.9,I['H']+(.2,.5,.75)[a],(.42,.5,.58)[a],(1,3,5)[a])
            if a>0:[ranke(g,[(I['x0']+1.08*cos(w),I['y0']+1.08*sin(w),I['z1']),(I['x0']+1.2*cos(w+.2),I['y0']+1.2*sin(w+.2),I['z1']*.5),(I['x0']+1.15*cos(w+.5),I['y0']+1.15*sin(w+.5),.05)],.03,1) for w in(-2.9,-.9)]
            if a>1:kristall((I['x2'],I['y2'],I['z2']+1.5),.09,.34,X('rotg',rot),g);ranke(g,[(I['x2']+.6,I['y2']-.3,I['z2']),(I['x2']+.72,I['y2']-.4,I['z2']*.5),(I['x2']+.6,I['y2']-.6,.05)],.03,1)
        return dict(stamm=X('ast',holz),bohle=X('eiche6',holz),pfosten=X('bgold',gold),seil=X('bgold',gold),licht=X('kerze',licht),farbe='#ff7050',hut=(X('dachr',rot),X('dmarm',stein),X('bgold',gold),X('rubin',rot)),extra=ex,
            laub=kugellaub(b1,b2,lambda g,q,r,i:rose(g,tuple(q+V((U(-.35,.35)*r,-r*.72,r*.62))),.24,1,None,.95) if i%2==0 else 0))
    if Z=='geist':# toter Baum auf dem Plateau, die verlorene Krone kehrt als Geisterlicht zurück
        def lb(g,p,s,n):
            for i in range(n+3):
                q=V(p)+V((U(-.85,.85)*s,U(-.85,.85)*s,U(-.2,.9)*s));m_=V(p).lerp(q,.5)+V((U(-.15,.15),U(-.15,.15),.12*s));rohr([p,m_,q],lambda t:.03*(1-t)+.008,gl,5,g,None,3)
                for k in range(3):e_=q+V((U(-.3,.3)*s,U(-.3,.3)*s,U(-.1,.35)*s));rohr([q,e_],.008,gl,4,g,None,1);kugel(e_,U(.03,.06),X('glh',gl),g,n=6)
        def ex(g,a,I):
            if a>0:laterng(g,1.5,-1.6,1.0,1);laterng(g,-2.0,-.8,1.0,1)
        return dict(stamm=X('totholz',holz),bohle=X('totholz',holz),pfosten=X('rost',stahl),seil=X('rost',stahl),licht=gl,farbe='#5cffac',hut=(X('gst',stein),X('gst2',stein2),X('bronze6',gold),gl),extra=ex,laub=lb)
    if Z=='lava':# verkohlter Baum aus Basalt, Glut in den Rissen, Krone aus Asche und Funken
        k1=mat('#2a2426',0,.9,.5,5,.3,'#6a5a5a',.5,'#080406',.2);k2=mat('#3a2a26',0,.9,.5,5,.3,'#7a5a4a',.5,'#0a0404',.2)
        def ex(g,a,I):
            for k in range(5):w=k*1.3;rohr([(I['x0']+(I['r0']*(1-.5*t)+.012)*cos(w+t*1.2),I['y0']+(I['r0']*(1-.5*t)+.012)*sin(w+t*1.2),.2+t*I['H']*.8) for t in np.linspace(0,.9,8)],.022,glut,5,g,None,3)
            punktlicht((I['x0']+.4,I['y0']-.8,1.0),25,'#ff6a20',.2,g)
        return dict(stamm=X('basd',bas),bohle=X('bas2',bas),pfosten=X('geisd',stahl),seil=X('kupf8',gold),licht=glut,farbe='#ff7a2a',hut=(X('basd',bas),X('bas2',bas),X('geis',stahl),glut),extra=ex,
            laub=kugellaub(k1,k2,lambda g,q,r,i:[kugel(q+V((U(-.7,.7)*r,-r*U(.6,.95),U(-.6,.6)*r)),U(.035,.07),glut,g,n=6) for _ in range(3)]))
    if Z=='eis':# Frostbaum: Schnee auf den Ästen, Eiskristalle, Zapfen, warme Laternen
        def ex(g,a,I):
            if a>0:zapfen(g,[(I['x0']+1.05*cos(w),I['y0']+1.05*sin(w),I['z1']-.03,U(.2,.45),.035) for w in np.linspace(-2.6,.3,9)]+[(I['x2']+.6*cos(w),I['y2']+.6*sin(w),I['z2']-.03,U(.18,.4),.03) for w in np.linspace(-3.0,.2,6)]);laterne9(g,1.5,-1.6,.95,1);laterne9(g,-2.0,-.8,.95,1)
            if a>1:Netz().box((0,0,.03),(1.3,1.3,.1),T(I['x2'],I['y2'],I['z2']+1.47,0,0,pi/4)).ob(schn,.04,2,True,g)
        return dict(stamm=holz9,bohle=holz9,pfosten=holz9,seil=X('silb',stahl),licht=X('warmg',licht),farbe='#ffb040',hut=(X('fell9',leder),X('silb',stahl),X('gold9',gold),X('rot9',rot)),extra=ex,
            laub=kugellaub(schn,X('eish',schn),lambda g,q,r,i:kristall(tuple(q+V((U(-.5,.5)*r,U(-.5,.5)*r,-r*.9))),.05,.3,X('eisgl',blau),g,(pi,0,0)) if i%2==0 else 0,(.6,.75)))
BASIS={'koenig':lambda st:(hof(2.45,st),leer(VIERTEL))[1],'maschine':lambda st:(werkhof(2.45,st),leer(VIERTEL))[1],'neon':lambda st:(platz4(2.45,st,cyan,lila),leer(VIERTEL))[1],'schatten':lambda st:insel(2.45,st,vio,mag),'blut':lambda st:teich(2.5,st),'geist':lambda st:plateau(2.5,st),'lava':lambda st:kruste(2.5,st),'eis':lambda st:see(2.5,st)}
def akad(st):
    S(160);g=BASIS[Z](st);a=PHA(st);wbaum(leer(T(0,0,0,0,0,0,(.92,.88,.84)[a]),g),a,stil());return 5.3,1.45
if __name__=='__main__':
    import time;t0_=time.time();st=int(sys.argv[2]);PR=sys.argv[3] if len(sys.argv)>3 else '12';W=sys.argv[4] if len(sys.argv)>4 else '420';tr='t' in sys.argv[5:];import os
    if Z in('koenig','maschine'):
        setze(akad,st);o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde if tr else gruen,0);o.is_shadow_catcher=tr
        szene((0,0,1.95),7.7,int(W),int(W),int(PR),aus=f'ak_{Z}_{st}.png',richt=RI,trans=tr)
    else:
        P={'neon':('n','LICHTW',lambda:mat('#2b3a6a',0,.8,.4,5)),'schatten':('s','LICHTS',lambda:mat(Q['feld'],0,.8,.4,5)),'blut':('b','LICHTB',lambda:mat('#3a3440',0,.8,.4,5)),'geist':('g','LICHTG',lambda:mat('#39443e',0,.9,.4,5)),'lava':('l','LICHTL',lambda:mat('#3a3840',0,.9,.4,5)),'eis':('e','LICHTE',lambda:mat('#dfe8f4',0,.9,.4,5))}[Z]
        M.G['akad']=akad;sys.argv=['x','akad',str(st),PR,W]+(['t'] if tr else []);haupt(M.G,M.setze,M.FL,P[0],'x.json',globals()[P[1]],P[2]())
        if os.path.exists(f'{P[0]}_akad_{st}.png'):os.replace(f'{P[0]}_akad_{st}.png',f'ak_{Z}_{st}.png')
    print(Z,st,round(time.time()-t0_),'s')
