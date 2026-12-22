# Kriegsfestung der Wildnis in 4 Stufen
from kit import *
from bl import _l
def bau(st):
    cam=-pi/4
    n=Netz();P=[(q*cos(i*2*pi/26),q*sin(i*2*pi/26)) for i in range(26) for q in[2.85+rnd.uniform(-.12,.15)]];n.prisma(P,-.02,.07,.97);n.ob(erde,.03)
    for i in range(70):a_=rnd.uniform(0,6.28);r_=2.85+rnd.uniform(-.1,.5);kristallstein(r_*cos(a_),r_*sin(a_),rnd.uniform(.05,.16))
    # Palisade
    N_=44
    for i in range(N_):
        a_=cam+(i+.5)*2*pi/N_;u=abs((a_-cam+pi)%(2*pi)-pi)
        if u<.36:continue
        r_=2.45+rnd.uniform(-.04,.04);h=(.75 if st==1 else 1.05 if st==2 else 1.25)+rnd.uniform(-.15,.2)+(.25 if i%7==0 else 0);x,y=r_*cos(a_),r_*sin(a_);w=.165;M=T(x,y,0,rnd.uniform(-.05,.05),rnd.uniform(-.05,.05),rnd.random()*6);c_=rnd.uniform(.75,1.2);o=drehk([(w*1.05,0),(w,.5),(w*.97,h)],roh,9,.012,None,M);o.data.color_attributes['col'].data.foreach_set('color',np.tile([c_,c_,c_,1],len(o.data.vertices)).astype('f'));drehk([(w*.96,h),(.02,h+.36)],spitze,9,.01,None,M)
    for z in((.35,) if st==1 else (.42,.85)):
        for r_ in(2.62,):rohr([(r_*cos(cam+t),r_*sin(cam+t),z+.03*sin(t*9)) for t in np.linspace(.4,2*pi-.4,40)],.055,seil,8,None,None,2)
    if st<2:return kern(st,cam)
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
    for k in(-1,1):rohr([(k*.72,-.45,0),(k*.72,-.5,1.0)],.05,roh,8,e_,None,1);torus(.09,.03,seil,e_,T(k*.72,-.5,.95),16,6);flamme((k*.72,-.5,1.02),.75,e_)
    kern(st,cam)
def kern(st,cam):
    # Fels mit Steinschwert (Wahrzeichen)
    f=Feld();[f.b((r_*cos(a_),r_*sin(a_)+.35,h/2),(.75,.65,h),(sin(a_)*.25,-cos(a_)*.25,a_),.04,.03,0,0) for i in range(9) for a_ in[i*2.4] for r_ in[.25+.62*((i*4)%9)/9] for h in[1.55-r_*.95+rnd.uniform(-.15,.2)]];o=f.netz((-1.8,-1.5,0),(1.8,2.2,2.4),.05,fels,glatt=False);q=o.modifiers.new('d','DECIMATE');q.ratio=.07;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=1;q.limit_method='ANGLE'
    feu=mat('#8b93a6',0,.6,.35,4,1,'#eef4ff',.8,'#141828',.2);s_=leer(T(0,.35,1.0,-.06,.1,cam+pi/2+.22,(.62,.78,.92,1)[st-1]));K=[(-.42,0),(-.5,.5),(-.4,.9),(-.52,1.4),(-.42,2.0),(-.34,2.3),(.36,2.3),(.4,1.9),(.52,1.5),(.42,1.0),(.5,.55),(.42,0)];v=[(x,0,z) for x,z in K]+[(x*.55+rnd.uniform(-.05,.05),-.16,z) for x,z in K]+[(x*.55,.16,z) for x,z in K];k=len(K);F=[tuple(range(k,2*k)),tuple(range(3*k-1,2*k-1,-1))]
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
    zelt(-1.45,-.85,.68,1.35,.45)
    if st>1:zelt(1.0,1.5,.62,1.25,1.0)
    fx,fy=1.42,-1.42;[kristallstein(fx+.34*cos(i),fy+.34*sin(i),.12) for i in range(7)];[rohr([(fx+.3*cos(i*1.25),fy+.3*sin(i*1.25),.1),(fx-.04*cos(i*1.25),fy-.04*sin(i*1.25),.38)],.05,roh,7,None,None,1) for i in range(5)];flamme((fx,fy,.2),.9);punktlicht((fx,fy,.8),25,'#ff7a2a')
    if st<3:return
    # Wachturm
    wt=leer(T(-1.35,1.35,0,0,0,.3));[rohr([(x*.5,y*.5,0),(x*.32,y*.32,2.7)],.07,roh,8,wt,None,1) for x in(-1,1) for y in(-1,1)];[rohr([(x0*.46,y0*.46,.5),(x1*.4,y1*.4,1.6)],.04,roh,6,wt,None,1) for (x0,y0),(x1,y1) in(((-1,-1),(1,-1)),((1,-1),(1,1)))];n=Netz();[n.box((-.45+.18*i,0,2.72),(.16,1.05,.08),None,grau(.2),.01) for i in range(6)];n.ob(roh,.015,2,True,wt);[rohr([(x*.45,y*.45,2.75),(x*.45,y*.45,3.55)],.045,roh,8,wt,None,1) for x in(-1,1) for y in(-1,1)];[rohr([(a*.5,b*.5,3.05),(c_*.5,d_*.5,3.05)],.035,roh,6,wt,None,1) for a,b,c_,d_ in((-1,-1,1,-1),(1,-1,1,1))];o=drehk([(.82,3.45),(.42,3.85),(.05,4.35)],leder,7,0,wt,None,False,True,False);o.modifiers.new('s','SOLIDIFY').thickness=.05;rohr([(0,0,4.2),(0,0,4.95)],.03,roh,6,wt,None,1);fahne((.26,0,4.9),.5,.42,rot,wt)
    if st>3:
        for a_ in(cam-1.0,cam+1.0,cam+2.3):x,y=2.45*cos(a_),2.45*sin(a_);rohr([(x,y,0),(x,y,2.6)],.07,roh,8,None,None,1);e=leer(T(x,y,0,0,0,pi/4));fahne((0,-.1,2.55),.55,1.0,rot,e);kugel((0,0,2.72),.1,gold,e)
        torus(1.0,.035,gold,s_,T(0,0,2.36),50,8);torus(1.15,.02,leucht('#ff5a08',1.6),s_,T(0,0,2.36,.15,.1,0),50,6)
