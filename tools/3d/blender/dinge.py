# Gegenstände fürs Inventar und die Deko im Dorf, freigestellt. FREI=1 python dinge.py <name,name|alle> <Proben> <Breite> [dorf]   -> dinge/<name>.png, dinge/<name>_m.png (Maske zum Einfärben), dinge/dk_<name>.png (Blick wie im Dorf)
import sys,os,time;_a=list(sys.argv)
from tierkit import *
G={};DEKO=('laterne','beet','banner','kirschbaum','statue','mondlampen','lichterkette','feuerschale','kristalle','rosenbogen','runenstein','schneemann','wegweiser','drachenstatue','wasserfall','duftbrunnen','spieltisch')
def ding(f):G[f.__name__]=f;return f
U=lambda a,b:rnd.uniform(a,b)
def stf():# frische Materialien je Gegenstand
    m=stoffe();m['gold']=mat('#b07a28',.95,.26,.2,10,.8,'#ffe6a8',.6,'#2a1402',.12);m['holz']=buckel(mat('#6a4224',0,.6,.6,6,.7,'#b88a58',.75,'#140803',.22),22,.35,d=.015);m['stein']=buckel(mat('#7c8088',0,.8,.6,4,.7,'#c8ccd4',.8,'#1a1a20',.2),14,.35,d=.02);m['erde']=mat('#3a2414',0,.95,.6,8,.4,'#6a4a2c',.5,'#0a0502',.2);m['weiss']=mat('#eef0f6',0,.35,.1,8,.3,'#ffffff',.3,'#8088a0',.05,coat=.3);return m
def scheibe(m,r=1.05,h=.16):drehk([(1e-4,0),(r,0),(r*1.0,h*.6),(r*.95,h),(1e-4,h)],m,56,.02,None)
def gras(x0,r,n,h=.22,seed=3):
    rg=np.random.default_rng(seed);w=rg.uniform(0,6.28,n);q=r*np.sqrt(rg.random(n));P0=np.stack([x0[0]+q*np.cos(w),x0[1]+q*np.sin(w),np.full(n,x0[2])],1);d=nm(np.stack([rg.normal(0,.35,n),rg.normal(0,.35,n),np.ones(n)],1));t=np.linspace(0,1,5)[None,:,None];H=P0[:,None]+d[:,None]*t*(h*rg.uniform(.6,1.2,n))[:,None,None]+np.array((0,0,-.05))*t**2;o=straehnen(H,.009,fellmat(.5,.6),.1);a=o.data.attributes.new('farbe','FLOAT_COLOR','CURVE');c=np.array(LF('#2f6a24'))+(np.array(LF('#7ab04a'))-np.array(LF('#2f6a24')))*rg.random((n,1));a.data.foreach_set('color',np.c_[c,np.ones(n)].astype('f').ravel());return o

@ding
def umhang():# Umhang auf einer Büste, Stoff hell, Farbe kommt aus der Maske
    m=stf();st=gewebe(mat('#8a8d98',0,.62,.25,6,.45,'#f0f2ff',.5,'#20222c',.16,sheen=.5),150,.25);fu=gewebe(mat('#4a4c56',0,.7,.2,6,.3,'#9a9cac',.5,'#101218',.1,sheen=.3),150,.2);nz,nx=60,90;P=np.zeros((nz,nx,3));w=np.linspace(-2.72,2.72,nx)
    for i in range(nz):
        t=i/(nz-1);r_=.30+.42*np.clip(t*3.2,0,1)**.8+.42*t**1.5;f=(.055+.10*t)*np.clip(t*2.4,0,1)*np.sin(w*8.5+.6*np.sin(t*3)+.5);z=2.62-.18*np.clip(t*3,0,1)-2.45*t;R_=r_+f;P[i]=np.stack([np.sin(w)*R_*1.05,np.cos(w)*R_*.80*1.0,np.full(nx,z)],1);P[i,:,1]*=1.
    o=bahn(P,st);verdicken(o,.035,1,fu);o['maske']='U'
    for j in(0,-1):rohr([tuple(p) for p in P[4::3,j]],.022,m['gold'],7,None,None,2)
    rohr([tuple(p) for p in P[-1]],.024,m['gold'],7,None,None,1)
    # Pelzkragen und Schließe
    from figA import fell_
    rg=np.random.default_rng(4);n=16000;a=rg.uniform(-2.9,2.9,n);b=rg.uniform(0,2*pi,n);N=np.stack([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b)*.9,np.sin(b)],1);C=np.stack([np.sin(a)*.42,np.cos(a)*.34,2.62+.04*np.cos(a)],1);fell_(C+N*.10,nm(N),N*.6+np.array((0,0,-.5)),.20,'#3a2a1c','#b89a74',3,.0052,6,.5,.6);kf=Feld();[kf.k((sin(x)*.42,cos(x)*.34,2.62+.04*cos(x)),(sin(x+.2)*.42,cos(x+.2)*.34,2.62+.04*cos(x+.2)),.11,.11,.04,0,0) for x in np.arange(-2.9,2.75,.2)];kf.netz((-.7,-.6,2.3),(.7,.6,2.9),.03,mat('#2a1c10',0,.9))
    for k in(-1,1):torus(.085,.025,m['gold'],None,T(k*.17,-.40,2.52,pi/2,0,0),28,8);kristall((k*.17,-.39,2.52),.06,.05,leucht('#7fdcff',1.4,'#e0f8ff'),None,(pi/2,0,0),8,.4)
    rohr([(-.09,-.44,2.50),(0,-.47,2.46),(.09,-.44,2.50)],.018,m['gold'],7)
    drehk([(1e-4,0),(.44,0),(.42,.07),(.12,.12),(.05,.3),(.05,2.3),(.26,2.45),(.30,2.6),(.13,2.72),(.11,2.9),(1e-4,2.95)],m['holz'],40,.0)
@ding
def klinge():
    m=stf();e=leer(T(0,0,1.45,0,.62,0));bl=mat('#c8ced8',.95,.16,.05,9,.7,'#ffffff',.5,'#30343e',.06)
    platte2d([(-.17,-.35),(-.19,.9),(-.15,1.35),(0,1.85),(.15,1.35),(.19,.9),(.17,-.35)],.10,bl,.045,e,None,3,.86)['maske']='K';platte2d([(-.045,-.30),(-.05,1.10),(0,1.42),(.05,1.10),(.045,-.30)],.115,leucht('#bfeaff',1.5,'#ffffff'),.004,e)['maske']='K'
    platte2d([(-.62,-.30),(-.70,-.46),(-.42,-.52),(-.12,-.44),(0,-.60),(.12,-.44),(.42,-.52),(.70,-.46),(.62,-.30),(.2,-.33),(0,-.27),(-.2,-.33)],.20,m['gold'],.035,e,None,3);kristall((0,-.11,-.42),.10,.07,leucht('#7fdcff',2.,'#f0fcff'),e,(pi/2,0,0),8,.4)
    rohr([(0,0,-.50),(0,0,-1.18)],lambda t:.085+.015*sin(t*pi),m['led'],18,e,None,1);[torus(.092+.012*sin(q*pi),.014,m['gold'],e,T(0,0,-.55-.60*q,.25,0,0),24,6) for q in np.linspace(.05,.95,7)];kugel((0,0,-1.30),.15,m['gold'],e,n=26);kristall((0,-.12,-1.30),.07,.05,leucht('#7fdcff',1.6,'#f0fcff'),e,(pi/2,0,0),8,.4)
@ding
def dolche():# zwei gekreuzte Dolche
    m=stf();bl=mat('#c8ced8',.95,.16,.05,9,.7,'#ffffff',.5,'#30343e',.06)
    for k in(-1,1):
        e=leer(T(k*.10,-.14*k,1.0,0,k*.66,0));platte2d([(-.10,-.10),(-.17,.25),(-.10,.70),(.02,1.20),(.13,.72),(.12,.25),(.10,-.10)],.075,bl,.03,e,None,3,.85)['maske']='K';platte2d([(-.028,-.05),(-.045,.45),(.01,.86),(.045,.45),(.028,-.05)],.09,leucht('#e0c8ff',1.4,'#ffffff'),.004,e)['maske']='K'
        platte2d([(-.34,-.02),(-.40,.12),(-.24,-.02),(0,-.14),(.24,-.02),(.40,.12),(.34,-.06),(.10,-.24),(-.10,-.24)],.15,m['gold'],.028,e,None,3);rohr([(0,0,-.20),(0,0,-.72)],lambda t:.065+.012*sin(t*pi),m['led'],16,e,None,1);[torus(.070+.010*sin(q*pi),.012,m['gold'],e,T(0,0,-.24-.44*q,.25,0,0),20,6) for q in np.linspace(.1,.9,5)];kristall((0,0,-.86),.10,.11,leucht('#c084ff',1.6,'#f4e8ff'),e,(0,0,0),6,.4)
@ding
def aura():# Flamme in einem Ring
    m=stf();f1,f2,f3=leucht('#a8b0c0',.9,'#e8ecf4'),leucht('#d0d6e2',1.7,'#ffffff'),leucht('#ffffff',3.2,'#ffffff')
    def flamme_(x,y,z,h,r_,mm,k=1,dr=0):
        P=[(0,0,0),(.06*k,0,h*.25),(-.10*k,0,h*.55),(.12*k,0,h*.82),(.02*k,0,h)];o=rohr([(x+p[0],y+p[1],z+p[2]) for p in P],lambda t:r_*(sin(min(1,t*1.9+.22)*pi*.5)*(1-t)**.75*1.35+.004),mm,22,None,None,10);o['maske']='U';return nur(o)
    flamme_(0,0,.50,2.1,.50,f1);[flamme_(.46*k,.06,.52,1.25,.26,f1,k) for k in(-1,1)];flamme_(0,-.30,.52,1.45,.30,f2,-1);[flamme_(.30*k,-.26,.52,.80,.15,f2,-k) for k in(-1,1)];flamme_(0,-.52,.56,.80,.15,f3)
    drehk([(1e-4,.0),(.62,.0),(.70,.08),(.66,.18),(.92,.38),(1.0,.52),(.90,.56),(.76,.46),(1e-4,.44)],m['dunkel'],56,.0);torus(.96,.045,m['gold'],None,T(0,0,.54),64,9);torus(.68,.035,m['gold'],None,T(0,0,.10),50,8)
    [kristall((.99*cos(w),.99*sin(w),.40),.07,.07,m['gold'],None,(0,pi/2,w),6,.5) for w in np.arange(8)*pi/4+.2];punktlicht((0,-.5,1.0),30,'#ffffff',.3)
@ding
def laterne():
    m=stf();scheibe(m['stein'],.60,.18);gl=leucht('#ffb040',5.5,'#fff4cc');rohr([(0,0,.1),(.03,0,1.2),(-.02,0,2.3)],lambda t:.085-.015*t,m['holz'],14,None,None,6);rohr([(0,0,2.18),(.25,-.05,2.40),(.52,-.10,2.34),(.60,-.12,2.16)],.045,m['holz'],10,None,None,7);rohr([(0,0,1.85),(.18,-.03,2.05),(.34,-.06,2.34)],.032,m['holz'],9,None,None,5);kugel((0,0,2.34),.11,m['gold'],n=20)
    L_=T(.60,-.12,1.72);torus(.05,.013,m['stahl'],None,T(.60,-.12,2.13,pi/2,0,0),18,6);drehk([(.02,-.34),(.24,-.30),(.27,-.24),(.27,-.20)],m['dunkel'],8,.008,None,L_,flach=True);drehk([(.27,.20),(.29,.24),(.12,.38),(.04,.44),(.015,.45)],m['dunkel'],8,.008,None,L_,flach=True);[rohr([tuple(L_@V((.245*cos(a),.245*sin(a),-.24))),tuple(L_@V((.245*cos(a),.245*sin(a),.22)))],.016,m['gold'],7,None,None,1) for a in np.arange(8)*pi/4+pi/8];nur(kugel(tuple(L_@V((0,0,-.03))),.115,gl,None,(1,1,1.5),18));drehk([(.20,-.22),(.20,.20)],mat('#fff0c8',0,.05,0,5,0,None,0,var=0,trans=.9,ior=1.1),16,0,None,L_)
    punktlicht((.60,-.45,1.72),26,'#ffb050',.12);gras((0,0,.05),.72,900,.16)
@ding
def beet():
    m=stf();S(12);drehk([(1e-4,0),(1.12,0),(1.12,.16),(1e-4,.22)],m['erde'],40,.0);[Netz().box((0,0,0),(.34*q,.24,.24*q),T(1.16*cos(w),1.16*sin(w),.10,0,0,w+pi/2)).ob(m['stein'],.06,3) for w in np.arange(0,6.2,.36) for q in[U(.85,1.15)]];gras((0,0,.18),1.0,4200,.24);rg=np.random.default_rng(7)
    F=[('#ff5a7a','#ffd84a'),('#ffd23f','#c86a14'),('#ffffff','#ffc83a'),('#a070ff','#ffe08a'),('#ff8a3a','#6a2408')]
    for i in range(24):
        w=rg.uniform(0,6.28);q=.92*math.sqrt(rg.random());x,y=q*cos(w),q*sin(w);h=rg.uniform(.34,.66)+.18*(1-q);c,k=F[i%5];rohr([(x,y,.15),(x+rg.uniform(-.05,.05),y,.15+h*.5),(x+rg.uniform(-.06,.06),y-.03,.15+h)],.016,mat('#3f7a2a',0,.7),6);e=leer(T(x,y-.03,.15+h,.55+rg.uniform(-.3,.3),rg.uniform(-.3,.3),0));pm=mat(c,0,.5,.15,8,.3,'#ffffff',.3,'#400010',.08,sub=.12);n=6 if i%2 else 8
        for j in range(n):a=j*2*pi/n;kugel((.115*cos(a),.115*sin(a),.0),.085,pm,e,(1.15,.8,.32),10)
        kugel((0,0,.03),.062,mat(k,0,.6,.5,30,.3,'#ffffff',.4),e,(1,1,.7),12)
@ding
def banner():
    m=stf();scheibe(m['stein'],.55,.16);rohr([(0,0,.1),(0,0,2.9)],.055,m['holz'],14,None,None,1);kugel((0,0,2.98),.10,m['gold'],n=20);kristall((0,0,3.08),.07,.24,m['gold'],None,(0,0,0),6,.35);rohr([(-.62,-.06,2.66),(.62,-.06,2.66)],.040,m['holz'],12,None,None,1);[kugel((k*.64,-.06,2.66),.065,m['gold'],n=16) for k in(-1,1)]
    st=gewebe(mat('#1f4fae',0,.8,.3,6,.35,'#7aa8ff',.5,'#050c24',.16,sheen=.3),140,.3);nz,nx=40,26;P=np.zeros((nz,nx,3));u=np.linspace(-1,1,nx)
    for i in range(nz):t=i/(nz-1);sp=np.where(t>.82,(t-.82)/.18*(1-np.abs(u))*0,0);P[i]=np.stack([u*.52,-.12-.05*np.sin(t*5+u*1.6)-.05*t*np.sin(u*5+t*3),np.full(nx,2.62-1.72*t)-.30*(1-np.abs(u))*np.clip((t-.72)/.28,0,1)],1)
    verdicken(bahn(P,st),.03);[rohr([tuple(p) for p in L_],.020,m['gold'],7,None,None,2) for L_ in(P[:,0],P[:,-1],P[-1])]
    e=leer(T(0,-.24,1.90,0,0,0));platte2d([(.40*sin(w)*(1 if i%2==0 else .42),.40*cos(w)*(1 if i%2==0 else .42)) for i,w in enumerate(np.arange(10)*pi/5)],.05,m['gold'],.012,e);torus(.46,.022,m['gold'],e,T(0,.0,0,pi/2,0,0),48,7);gras((0,0,.05),.66,700,.16)
@ding
def kirschbaum():
    m=stf();S(21);gm=mat('#4f8a34',0,.9,.5,6,.4,'#a0d070',.5,'#0c2008',.2);drehk([(1e-4,0),(1.0,0),(.95,.10),(1e-4,.16)],gm,44,.0);gras((0,0,.12),.92,3200,.15);ri=buckel(mat('#4a2c20',0,.8,.8,5,.8,'#9a7058',.8,'#0c0402',.24),16,.5,d=.03)
    rohr([(0,0,.0),(.07,0,.5),(-.06,.02,1.0),(.02,0,1.5)],lambda t:.21*(1-t)**.8+.09,ri,16,None,None,8);AE=[(-.75,-.1,2.05),(.72,-.15,2.12),(.1,.55,2.25),(-.25,-.55,2.35),(.35,-.40,2.65),(-.35,.15,2.75),(.0,.0,2.95)];[rohr([(0,0,1.25),(x*.45,y*.45,1.55+.1*(z-2)),(x,y,z)],lambda t:.085*(1-t)+.025,ri,9,None,None,6) for x,y,z in AE]
    B=[mat(c,0,.6,.2,8,.3,'#ffffff',.3,'#a03058',.08,sub=.15) for c in('#ff9cc0','#ffc0d6','#ff7eac')]
    for i,(x,y,z) in enumerate(AE):
        for j in range(3):
            N=Netz();q=.42-.03*j
            for _ in range(95):a,b=U(0,6.28),U(-1.1,1.5);r_=q*U(.72,1.12);N.box((0,0,0),(.13,.11,.02),T(x+r_*cos(a)*cos(b)*1.15,y+r_*sin(a)*cos(b)*1.1,z+.05+r_*sin(b)*.82,U(-1,1),U(-1,1),U(0,3)),(U(.85,1.15),)*3,.02,.4)
            N.ob(B[(i+j)%3],.012,1,True)
        kugel((x,y,z+.05),.30,B[2],None,(1.1,1.05,.8),14)
    N=Netz();[N.box((0,0,0),(.09,.07,.012),T(U(-.95,.95),U(-.85,.6),.17+U(0,.03),U(-.2,.2),U(-.2,.2),U(0,3))) for _ in range(46)];N.ob(B[1],.008,1,True)
@ding
def statue():# Jäger-Statue
    m=stf();s_=buckel(mat('#8a9098',0,.7,.5,4,.8,'#dfe4ec',.85,'#20242c',.2),16,.25,d=.015);[Netz().box((0,0,z),(a,a,h)).ob(m['stein'],.04,3) for a,h,z in((1.3,.18,.09),(1.05,.40,.38),(1.15,.12,.64))];e=leer(T(0,0,.70,s=1.05))
    for k in(-1,1):rohr([(k*.13,0,.0),(k*.12,-.02,.42),(k*.10,0,.80)],lambda t:.10-.0*t,s_,14,e,None,5);kugel((k*.13,-.07,.05),.10,s_,e,(1,1.6,.7),16)
    drehk([(.17,.72),(.24,.95),(.29,1.22),(.24,1.42),(.10,1.50)],s_,28,.0,e,T(0,0,0)@Matrix.Diagonal((1.15,.8,1,1)));kugel((0,-.01,1.66),.155,s_,e,(1,1.05,1.15),24);[kugel((k*.31,0,1.38),.13,s_,e,(1,1,.85),16) for k in(-1,1)]
    drehk([(.21,1.50),(.25,1.62),(.22,1.80),(.10,1.92),(1e-4,1.95)],s_,24,.0,e,T(0,.05,0));nz,nx=20,20;P=np.zeros((nz,nx,3));u=np.linspace(-1,1,nx)
    for i in range(nz):t=i/(nz-1);P[i]=np.stack([u*(.30+.20*t),.20+.16*t+.05*np.sin(u*9)*t,np.full(nx,1.44-1.35*t)],1)
    verdicken(bahn(P,s_),.05);bpy.context.scene.collection.objects[-1].parent=e
    rohr([(-.33,0,1.36),(-.40,-.16,1.10),(-.16,-.34,1.02)],.075,s_,12,e,None,5);rohr([(.33,0,1.36),(.40,-.16,1.10),(.16,-.34,1.02)],.075,s_,12,e,None,5);kl=leucht('#7fdcff',2.4,'#f0fcff');platte2d([(-.07,.05),(-.075,.78),(0,1.0),(.075,.78),(.07,.05)],.05,kl,.012,e,T(0,-.36,1.02,pi,0,0));platte2d([(-.24,-.04),(-.24,.04),(.24,.04),(.24,-.04)],.07,m['gold'],.012,e,T(0,-.36,1.02));rohr([(0,-.36,1.04),(0,-.36,1.26)],.035,m['gold'],10,e,None,1);punktlicht((0,-.8,1.2),14,'#7fdcff',.2);gras((0,0,.0),.95,900,.16)
@ding
def obsidian():
    m=stf();S(5);ob_=mat('#140c20',.1,.10,.3,4,.8,'#8a6ac8',.6,'#000000',.1,coat=1.);gl=leucht('#8a2cff',2.4,'#e8ccff');drehk([(1e-4,0),(1.0,0),(.9,.22),(1e-4,.3)],m['stein'],9,.05,flach=True)
    for x,y,h,r_,rx,ry in((0,0,2.1,.34,0,0),(-.48,-.12,1.35,.25,0,-.30),(.50,-.10,1.5,.27,0,.30),(.12,-.50,.95,.21,.35,.06),(-.20,.42,1.4,.24,-.25,-.1),(.72,-.40,.65,.15,.3,.45),(-.74,-.42,.6,.15,.3,-.45)):kristall((x,y,.15),r_,h,ob_,None,(rx,ry,x*2),6,.35,.02)
    [kristall((x,y,.18),.08,h,gl,None,(rx,ry,0),6,.4) for x,y,h,rx,ry in((-.24,-.50,.55,.3,-.25),(.40,-.55,.45,.35,.3),(.0,-.72,.35,.45,0))];punktlicht((0,-.7,.7),26,'#8a2cff',.2)
@ding
def film():# Popcorn und Klappe
    m=stf();S(8);ro,we=mat('#c8202c',0,.45,.1,8,.3,'#ff8a8a',.3,'#300004',.06),m['weiss'];n=16
    for i in range(n):a0,a1=i*2*pi/n,(i+1)*2*pi/n;Netz().add([(.46*cos(a0),.46*sin(a0),0),(.46*cos(a1),.46*sin(a1),0),(.66*cos(a1),.66*sin(a1),1.25),(.66*cos(a0),.66*sin(a0),1.25)],[(0,1,2,3)]).ob(ro if i%2 else we,0,1,False,None,T(-.42,.1,0)).modifiers.new('d','SOLIDIFY').thickness=.03
    pm=[mat(c,0,.7,.4,14,.4,'#ffffff',.5,'#b87a1c',.12,sub=.1) for c in('#fff2cc','#ffe08a','#fffaf0')]
    for i in range(120):w=U(0,6.28);q=.60*math.sqrt(U(0,1));z=1.22+.42*(1-(q/.62)**2)+U(-.05,.06);x,y=-.42+q*cos(w),.1+q*sin(w);[kugel((x+U(-.06,.06),y+U(-.06,.06),z+U(-.05,.05)),U(.055,.085),pm[i%3],None,(1,1,1),8) for _ in range(3)]
    sw=mat('#15161c',0,.4,.2,10,.4,'#6a6c78',.5,'#000000',.08);e=leer(T(.62,-.52,.52,-.16,0,-.28));Netz().box((0,0,0),(1.05,.09,.78)).ob(sw,.02,2,True,e);[Netz().box((-.42+.28*i,-.055,.30),(.12,.02,.13),T(0,0,0)).ob(we,.004,1,True,e) for i in range(4)];h=leer(T(-.52,0,.42,0,-.32,0),e);Netz().box((.52,0,.07),(1.05,.09,.13)).ob(sw,.015,2,True,h);[platte2d([(-.05,-.06),(.03,.06),(.13,.06),(.05,-.06)],.105,we,.002,h,T(.12+.25*i,0,.07)) for i in range(4)];platte2d([(.13*cos(w),.13*sin(w)) for w in(pi/2-pi/2,pi/2+pi/6,pi*7/6+pi/12)],.03,m['gold'],.01,e,T(0,-.06,-.12))
@ding
def spiel():# Controller
    m=stf();f=Feld();f.b((0,0,0),(1.5,.42,.72),(0,0,0),.20,.05,0,0);f.k((.62,-.05,-.10),(.86,-.18,-.78),.36,.25,.2);f.e((.60,0,.10),(.42,.27,.36),k=.15);ko=mat('#20222c',0,.38,.08,10,.4,'#8a90b0',.4,'#000000',.06,coat=.35);e=leer(T(0,0,1.15,-.42,.10,.18));f.netz((-1.5,-.7,-1.3),(1.5,.7,.8),.028,ko,None,None,e);cy=leucht('#30c8ff',3.,'#e0faff')
    for k in(-1,1):drehk([(1e-4,.0),(.15,.0),(.17,.05),(.19,.10),(.16,.13),(1e-4,.10)],mat('#0c0d12',0,.6,.3,20,.3,'#4a4c58',.5),30,.008,e,T(k*.42,-.24,-.20,pi/2,0,0));torus(.21,.02,cy,e,T(k*.42,-.245,-.20,pi/2,0,0),36,7);rohr([(k*.42,-.02,.40),(k*.68,-.02,.42),(k*.90,.0,.32)],.085,mat('#0c0d12',0,.5),12,e,None,5)
    [kugel((.66+.13*cos(a),-.30,.16+.13*sin(a)),.062,leucht(c,1.8,'#ffffff'),e,(1,.6,1),16) for a,c in zip(np.arange(4)*pi/2,('#ff4a5a','#ffd23f','#3f8aff','#4ae08a'))];[Netz().box((-.66,-.30,.16),d).ob(mat('#0c0d12',0,.5),.02,2,True,e) for d in((.30,.07,.10),(.10,.07,.30))];Netz().box((0,-.235,.14),(.34,.05,.16)).ob(cy,.03,2,True,e)
@ding
def geschenk():
    m=stf();ro=mat('#a81830',0,.4,.15,8,.3,'#ff8a9a',.4,'#200006',.08,coat=.2);go=mat('#d89a2c',.6,.3,.1,8,.4,'#fff0b0',.4,'#4a2400',.06);Netz().box((0,0,.55),(1.3,1.3,1.1)).ob(ro,.04,3);Netz().box((0,0,1.18),(1.44,1.44,.24)).ob(ro,.05,3);[Netz().box((0,0,z),d).ob(go,.02,2) for z,d in((.55,(1.34,.26,1.12)),(.55,(.26,1.34,1.12)),(1.18,(1.48,.27,.26)),(1.18,(.27,1.48,.26)))]
    for k in(-1,1):rohr([(0,0,1.30),(k*.28,-.05,1.62),(k*.62,-.08,1.66),(k*.66,-.10,1.42),(k*.30,-.05,1.32),(0,0,1.30)],.10,go,12,None,None,8,True,.35);rohr([(0,-.05,1.32),(k*.24,-.40,1.34),(k*.40,-.72,1.20)],.075,go,10,None,None,7,True,.3)
    kugel((0,-.02,1.36),.14,go,None,(1,1,.8),18)
@ding
def joker():# Spielkarte mit Narrenkappe
    m=stf();e=leer(T(0,0,1.45,-.10,.16,.28));we=m['weiss'];Netz().box((0,0,0),(1.5,.06,2.2)).ob(we,.03,3,True,e);[rohr([(-.62,-.045,-.97),(-.62,-.045,.97),(.62,-.045,.97),(.62,-.045,-.97),(-.62,-.045,-.97)],.018,m['gold'],6,e,None,1)]
    A_,B_=mat('#8a2ad0',0,.45,.1,8,.3,'#e0b0ff',.4),mat('#e0a020',0,.45,.1,8,.3,'#fff0b0',.4);[rohr(P,lambda t:.21*(1-t)**.7+.05,c,14,e,None,8,True,.6) for P,c in(([(0,-.08,.05),(-.22,-.10,.50),(-.52,-.12,.46),(-.52,-.12,.16)],A_),([(0,-.08,.05),(.22,-.10,.50),(.52,-.12,.46),(.52,-.12,.16)],B_),([(0,-.10,.05),(.04,-.13,.45),(-.02,-.14,.80)],A_))];[kugel(p,.08,m['gold'],e,n=16) for p in((-.52,-.13,.10),(.52,-.13,.10),(-.02,-.15,.84))]
    kugel((0,-.09,-.20),.27,mat('#f2d2b0',0,.5,sub=.1),e,(1,.5,1.1),26);[kugel((k*.09,-.22,-.16),.028,mat('#15101c',0,.3),e,n=10) for k in(-1,1)];rohr([(-.12,-.215,-.29),(0,-.23,-.35),(.12,-.215,-.29)],.016,mat('#a02030',0,.4),7,e);[platte2d([(0,-.12),(.09,0),(0,.12),(-.09,0)],.02,c,.004,e,T(x,-.04,z)) for x,z,c in((-.52,.80,A_),(.52,-.80,B_))];rohr([(-.28,-.06,-.52),(0,-.10,-.62),(.28,-.06,-.52)],.09,B_,10,e,None,6,True,.5)
@ding
def kiste():# Lootbox: offene Truhe
    m=stf();ho=m['holz'];go=m['gold'];gl=leucht('#ffc83a',4.,'#fff8d0');Netz().box((0,0,.45),(1.9,1.2,.9)).ob(ho,.03,3);[Netz().box((x,0,.45),(.16,1.26,.94)).ob(go,.02,2) for x in(-.82,0,.82)];[Netz().box((0,y,z),(1.96,.08,.10)).ob(go,.015,2) for y in(-.60,.60) for z in(.08,.86)];d=leer(T(0,.60,.92,-.95,0,0));n=12
    for x0,x1,mm,R_ in((-.95,.95,ho,.60),(-.90,-.74,go,.635),(-.08,.08,go,.635),(.74,.90,go,.635)):P=[(-R_*cos(w)-.60,R_*sin(w)) for w in np.linspace(0,pi,n+1)];Netz().add([(x,p,q) for x in(x0,x1) for p,q in P],[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))]).ob(mm,.015,2,True,d)
    nur(Netz().box((0,-.02,.88),(1.72,1.02,.06)).ob(gl,.01));rg=np.random.default_rng(3);[drehk([(1e-4,0),(.13,0),(.13,.035),(1e-4,.035)],go,20,.008,None,T(rg.uniform(-.75,.75),rg.uniform(-.42,.38),.92+rg.uniform(0,.12),rg.uniform(-.5,.5),rg.uniform(-.5,.5),0)) for _ in range(46)];[kristall((x,y,.98),.11,.26,leucht(c,1.4,'#ffffff'),None,(rx,.3,0),6,.4) for x,y,c,rx in((-.45,-.2,'#7fdcff',.3),(.35,-.1,'#c084ff',-.2),(.0,.2,'#ff5a8a',.1))]
    platte2d([(-.16,-.20),(-.18,.10),(0,.20),(.18,.10),(.16,-.20)],.10,go,.02,None,T(0,-.66,.70));kugel((0,-.72,.70),.05,m['dunkel'],n=12);punktlicht((0,-.3,1.5),30,'#ffc84a',.3)
@ding
def krone():
    m=stf();go=m['gold'];n=96;sp=8;v=[];f=[]
    for i in range(n):w=i*2*pi/n;zz=(.55+.62*abs(cos(w*sp/2))**2.2);[v.append((r_*cos(w)*1.0,r_*sin(w)*.92,z)) for r_,z in((.86,0),(.98,zz))]
    Netz().add(v,[(2*i,2*((i+1)%n),2*((i+1)%n)+1,2*i+1) for i in range(n)]).ob(go,0,2,True,None,T(0,0,.55)).modifiers.new('d','SOLIDIFY').thickness=.07
    [torus(R_,.055,go,None,T(0,0,z)@Matrix.Diagonal((1,.92,1,1)),72,9) for R_,z in((.87,.58),(.90,.86))];[(kugel((.99*cos(w),.91*sin(w),1.80),.085,go,n=16),kristall((.93*cos(w+pi/sp),.86*sin(w+pi/sp),.72),.085,.07,leucht(c,1.3,'#ffffff'),None,(0,pi/2,w+pi/sp),8,.4)) for w,c in zip(np.arange(sp)*2*pi/sp,('#ff3a5a','#3f9aff')*4)];kf=Feld();kf.e((0,0,.95),(.74,.68,.55),k=.1,mir=0);kf.netz((-1,-1,.3),(1,1,1.7),.04,mat('#7a1430',0,.8,.3,6,.4,'#e06a8a',.5,'#1a0008',.14,sheen=.5))
@ding
def essenz():# Essenz: schwebende Sternkristalle
    m=stf();cm=mat('#3fa9ff',.0,.08,.2,6,.7,'#ffffff',.2,'#0a3a80',.1,coat=1.,emi='#3fa9ff',es=.9)
    def stern_(M,s):
        e=leer(M);[kristall((0,0,0),.16*s,.95*s,cm,e,(0,w,0),4,.86,.01) for w in(0,pi/2,pi,3*pi/2)];[kristall((0,0,0),.09*s,.45*s,cm,e,(0,w,0),4,.8,.01) for w in np.arange(4)*pi/2+pi/4];nur(kugel((0,0,0),.15*s,leucht('#e0f8ff',4.),e,n=18))
    stern_(T(0,0,1.35,.0,.12,0),1.15);stern_(T(.86,-.2,2.10,0,-.15,0),.42);stern_(T(-.80,-.2,.60,0,.2,0),.48);torus(.52,.022,m['gold'],None,T(0,0,1.35,pi/2-.35,.25,0),60,7);punktlicht((0,-.7,1.35),16,'#7fdcff',.2)
@ding
def seele():# Seelenstein
    m=stf();vm=mat('#8a2cff',.0,.06,.2,5,.8,'#f0d8ff',.2,'#24044a',.1,coat=1.,emi='#8a30ff',es=.8);P=[(1e-4,.35),(.62,1.30),(.66,1.46),(.42,1.86),(1e-4,1.92)];drehk(P,vm,8,.018,flach=True);nur(kugel((0,-.2,1.35),.18,leucht('#f0d0ff',3.5),n=16))
    for w in np.arange(4)*pi/2+pi/4:rohr([(.20*cos(w),.20*sin(w),.16),(.55*cos(w),.55*sin(w),.62),(.76*cos(w),.76*sin(w),1.25),(.66*cos(w),.66*sin(w),1.62)],lambda t:.055*(1-.5*t),m['gold'],10,None,None,8)
    drehk([(1e-4,0),(.42,0),(.44,.06),(.30,.14),(.16,.20),(1e-4,.22)],m['gold'],40,.01);torus(.70,.032,m['gold'],None,T(0,0,1.36),60,8);punktlicht((0,-1.0,1.4),16,'#a050ff',.2)
@ding
def brettspiel():
    m=stf();S(4);br=m['holz'];Netz().box((0,0,.08),(2.0,2.0,.16)).ob(br,.03,3);F=[mat(c,0,.6,.3,8,.3,'#ffffff',.3,'#101010',.1) for c in('#4f8a3a','#d8a83a','#3a7ab8','#a8a8b0','#b85a34')]
    for i in range(7):q=0 if i==0 else .56;w=i*pi/3;Netz().prisma(ngon(6,.30,pi/6,q*cos(w),q*sin(w)),.15,.24,.96).ob(F[i%5],.015,2)
    def meeple(x,y,c,s=1,r_=0):platte2d([(-.30,0),(-.10,0),(0,.14),(.10,0),(.30,0),(.20,.30),(.36,.40),(.32,.52),(.13,.52),(.13,.66),(.08,.76),(-.08,.76),(-.13,.66),(-.13,.52),(-.32,.52),(-.36,.40),(-.20,.30)],.18,c,.035,None,T(x,y,.24,0,0,r_,s),3)
    meeple(-.38,-.55,mat('#c8202c',0,.4,.1,8,.3,'#ff9a9a',.3,coat=.3),1.15,.2);meeple(.45,.15,mat('#1f5fd0',0,.4,.1,8,.3,'#9ac0ff',.3,coat=.3),1.05,-.15);e=leer(T(.52,-.68,.48,.30,.2,.6));Netz().box((0,0,0),(.46,.46,.46)).ob(m['weiss'],.06,4,True,e);[kugel(p,.045,mat('#101018',0,.4),e,(.4 if abs(p[0])>.2 else 1,.4 if abs(p[1])>.2 else 1,.4 if abs(p[2])>.2 else 1),10) for p in((0,-.232,0),(-.12,-.232,.12),(.12,-.232,-.12),(.232,-.10,.10),(.232,.10,-.10),(0,0,.232),(-.12,-.12,.232),(.12,.12,.232),(-.12,.12,.232),(.12,-.12,.232))]
@ding
def karten():# Kartenfächer
    m=stf();we=m['weiss'];rt,sw=mat('#c01828',0,.4),mat('#14141c',0,.4)
    for i in range(5):
        w=-.62+.31*i;e=leer(T(0,-.02*i,.35,-.12,w,0));Netz().box((0,0,1.25),(1.0,.030,1.45)).ob(we,.018,3,True,e);c=rt if i%2 else sw;P=[(0,-.20),(.20,.04),(.17,.16),(.08,.19),(0,.11),(-.08,.19),(-.17,.16),(-.20,.04)] if i%2 else [(0,.24),(.18,.0),(.12,-.12),(.03,-.06),(.07,-.22),(-.07,-.22),(-.03,-.06),(-.12,-.12),(-.18,.0)];platte2d(P,.02,c,.004,e,T(0,-.018,1.25));platte2d([(p*.42,q*.42) for p,q in P],.02,c,.002,e,T(-.36,-.018,1.80));rohr([(-.44,-.02,.58),(-.44,-.02,1.92),(.44,-.02,1.92),(.44,-.02,.58),(-.44,-.02,.58)],.007,m['gold'],5,e,None,1)
@ding
def parfum():
    m=stf();gls=mat('#ffd8a0',0,.03,0,5,0,None,0,var=0,trans=.92,ior=1.35);fl=mat('#d07a2a',0,.05,0,5,0,None,0,var=0,trans=.6,ior=1.33,coat=1.);Netz().box((0,0,.72),(1.25,.62,1.35)).ob(gls,.12,5);Netz().box((0,0,.60),(1.06,.44,1.02)).ob(fl,.08,4);drehk([(.15,1.38),(.15,1.54),(.24,1.56),(.24,1.66)],m['gold'],32,.01);Netz().box((0,0,1.92),(.52,.46,.50)).ob(mat('#15121a',.1,.12,.1,6,.5,'#8a80a0',.4,'#000000',.05,coat=1.),.05,4);torus(.18,.03,m['gold'],None,T(0,0,1.68),36,8);Netz().box((0,-.325,.66),(.72,.02,.50)).ob(m['gold'],.01,2);Netz().box((0,-.338,.66),(.62,.02,.40)).ob(mat('#1c1408',0,.4),.006,1);rohr([(-.2,-.352,.66),(-.08,-.352,.74),(.08,-.352,.58),(.2,-.352,.66)],.012,m['gold'],6)
@ding
def essen():# dampfende Schüssel
    m=stf();S(6);sc=mat('#1f4a7a',0,.25,.15,7,.4,'#a8d0ff',.4,'#04101e',.08,coat=.6);drehk([(1e-4,.10),(.34,.10),(.36,0),(.42,0),(.42,.12),(.80,.42),(1.05,.82),(1.08,.92),(1.02,.93),(.98,.84),(.74,.52),(1e-4,.40)],sc,64,.0);torus(1.05,.03,m['gold'],None,T(0,0,.93),72,8);br=mat('#c8641c',0,.25,.3,8,.3,'#ffb85a',.4,'#401004',.14,coat=.5);drehk([(1e-4,.80),(.98,.80)],br,48,0);nu=mat('#ffe0a0',0,.4,.1,8,.2,'#ffffff',.3,'#a06a1c',.08,sub=.1)
    for i in range(26):w=U(0,6.28);q=U(.1,.6);rohr([(q*cos(w),q*sin(w),.82),(q*cos(w+.6)*1.1,q*sin(w+.6)*1.1,.90+U(0,.06)),(q*cos(w+1.3),q*sin(w+1.3),.86+U(0,.08)),(q*cos(w+2.),q*sin(w+2.),.82)],.035,nu,8,None,None,6)
    for k,x in((1,.36),(-1,-.12)):kugel((x,-.42,.92),.24,mat('#fff8ea',0,.35,sub=.1),None,(1,1,.55),22);kugel((x+.01,-.44,1.00),.13,mat('#ff9a1c',0,.2,coat=.6),None,(1,1,.55),18)
    [kugel((U(-.7,.7),U(-.3,.6),.92),.045,mat('#3f9a3a',0,.6),None,(1,1,.5),8) for _ in range(26)];[rohr([(.30+.10*k,.2,.85),(1.05+.12*k,.62,1.72)],lambda t:.035-.012*(1-t),m['holz'],9,None,None,1) for k in(0,1)]
@ding
def schlaf():# Mond auf Kissen
    m=stf();ks=gewebe(mat('#3a4a9a',0,.8,.2,6,.3,'#a8b8ff',.5,'#080c24',.12,sheen=.4),150,.2);f=Feld();f.b((0,0,.38),(1.7,1.15,.26),(0,0,0),.12,.35,0,0);f.netz((-1.4,-1.1,-.1),(1.4,1.1,1.0),.03,ks);[rohr([(sx*.82,sy*.55,.38),(sx*.97,sy*.66,.33)],.06,m['gold'],9,None,None,1) for sx in(-1,1) for sy in(-1,1)];mo=mat('#ffd75a',.1,.35,.2,6,.3,'#fff8d0',.4,'#a06a10',.08,emi='#ffc83a',es=.35);A1=[(.82*cos(w),.82*sin(w)) for w in np.linspace(-2.15,2.15,34)];A2=[(-.35+.693*cos(w),.693*sin(w)) for w in np.linspace(1.69,-1.69,30)];platte2d([(-p,q) for p,q in A1]+[(-p,q) for p,q in A2],.34,mo,.07,None,T(-.05,-.05,1.36,0,.25,0),4);st=leucht('#fff0b0',2.2);[platte2d([(r_*(1 if i%2==0 else .42)*sin(i*pi/5),r_*(1 if i%2==0 else .42)*cos(i*pi/5)) for i in range(10)],.06,st,.012,None,T(x,-.2,z,0,.2,0)) for x,z,r_ in((.42,1.62,.19),(.80,1.95,.12),(.72,1.22,.10))]
# ---------- Schmuck für Gebäude (Belohnung aus Events und von Bossen) ----------
def flamme(p,h,r,seed=1):# Flamme aus geschwungenen Zungen, innen heller
    rg=np.random.default_rng(seed);A_,B_=leucht('#ff5a10',3.2,'#ffb040'),leucht('#ffc040',5.0,'#fff6d0')
    for i in range(11):
        w=i*2.4;q=r*(.15+.75*rg.random());x,y=p[0]+q*cos(w),p[1]+q*sin(w);l=h*(1-.55*q/r)*rg.uniform(.75,1.1);dx,dy=rg.uniform(-.10,.10,2);nur(rohr([(x,y,p[2]),(x+dx*.6,y+dy,p[2]+l*.35),(x*.75+p[0]*.25-dx,y,p[2]+l*.72),(x*.5+p[0]*.5,y*.5+p[1]*.5,p[2]+l)],lambda t,r=r:max(.004,r*.30*(sin(pi*min(1,t*.85+.18))**.8)*(1-t)**.35),B_ if i<4 else A_,10,None,None,8))
@ding
def mondlampen():# zwei Bögen mit leuchtendem Halbmond
    m=stf();gl=leucht('#ffe6a0',1.7);[scheibe_(m['stein'],k*.95,.0,.34,.16) for k in(-1,1)]
    for k in(-1,1):
        rohr([(k*.95,0,.1),(k*1.02,0,1.1),(k*.92,0,1.85),(k*.62,-.04,2.18),(k*.42,-.06,2.06)],lambda t:.062-.026*t,m['holz'],12,None,None,8);kugel((k*.42,-.06,2.02),.045,m['gold'],n=14);rohr([(k*.42,-.06,2.0),(k*.42,-.06,1.86)],.010,m['gold'],6,None,None,1)
        A_=np.linspace(.75,2*pi-.75,24)+(0 if k<0 else pi);nur(rohr([(k*.42+.21*cos(a),-.06,1.58+.21*sin(a)) for a in A_],lambda t:.010+.088*sin(pi*t)**1.3,gl,14,None,None,2));punktlicht((k*.42,-.55,1.5),14,'#8ab8ff',.2)
        for j,(x,z) in enumerate(((.16,1.18),(-.10,1.02),(.05,.86))):rohr([(k*(.34+x*.5),-.06,z+.12),(k*(.34+x*.5),-.06,z+.02)],.005,m['gold'],5,None,None,1);nur(platte2d([(.052*sin(w)*(1 if i%2==0 else .42),.052*cos(w)*(1 if i%2==0 else .42)) for i,w in enumerate(np.arange(10)*pi/5)],.02,leucht('#ffe08a',2.6),.003,None,T(k*(.34+x*.5),-.06,z)))
    gras((0,0,.0),1.15,900,.12)
def scheibe_(m,x,y,r,h):drehk([(1e-4,0),(r,0),(r,h*.6),(r*.92,h),(1e-4,h)],m,32,.02,None,T(x,y,0))
@ding
def lichterkette():# drei Pfosten, zwei Bögen mit warmen Lampen und Wimpeln
    m=stf();X=(-1.5,0,1.5);H=(1.75,2.15,1.75);[(scheibe_(m['stein'],x,0,.24,.13),rohr([(x,0,.05),(x+.02,0,h*.5),(x,0,h)],lambda t:.060-.012*t,m['holz'],12,None,None,5),kugel((x,0,h+.05),.085,m['gold'],n=18)) for x,h in zip(X,H)];F=('#ffb040','#ff7a5a','#7fdcff','#ffd84a','#b98aff')
    for s in(0,1):
        a,b=np.array((X[s],-.04,H[s]-.04)),np.array((X[s+1],-.04,H[s+1]-.04));Q=[a+(b-a)*t-np.array((0,0,.42*4*t*(1-t))) for t in np.linspace(0,1,13)];rohr([tuple(q) for q in Q],.013,m['dunkel'],6,None,None,2)
        for i,q in enumerate(Q[1:-1]):
            if i%2==0:c=F[(i//2+s*2)%5];drehk([(.028,-.02),(.028,-.06)],m['dunkel'],10,0,None,T(*q));nur(kugel((q[0],q[1],q[2]-.12),.062,leucht(c,1.9),None,(1,1,1.25),14))
            else:platte2d([(-.10,0),(.10,0),(0,-.24)],.012,gewebe(mat(F[(i//2+s)%5],0,.8,.2,8,.2,'#ffffff',.2,'#201010',.1),120,.2),.002,None,T(*q))
    [punktlicht((x,-.5,1.5),12,'#ffb050',.2) for x in(-.75,.75)];gras((0,0,.0),1.3,700,.12)
@ding
def feuerschale():
    m=stf();S(4);[Netz().box((0,0,0),(.34,.30,.24),T(.62*cos(w),.62*sin(w),.12,0,0,w)).ob(m['stein'],.05,3) for w in np.arange(0,6.2,.52)];drehk([(1e-4,.10),(.52,.10),(.50,.20),(1e-4,.24)],m['stein'],28,.01)
    for w in np.arange(3)*2*pi/3+.5:rohr([(.50*cos(w),.50*sin(w),.18),(.30*cos(w),.30*sin(w),.62),(.44*cos(w),.44*sin(w),1.02)],.045,m['dunkel'],10,None,None,6);kugel((.50*cos(w),.50*sin(w),.18),.075,m['gold'],n=14)
    drehk([(1e-4,.72),(.30,.76),(.56,.96),(.68,1.18),(.72,1.20),(.72,1.25),(.66,1.24),(.50,1.02),(1e-4,.90)],m['rost'] if 'rost' in m else m['gold'],44,.004);torus(.70,.035,m['gold'],None,T(0,0,1.23),48,8);[kristall((.71*cos(w),.71*sin(w),1.20),.045,.20,m['gold'],None,(0,0,0),6,.35) for w in np.arange(8)*pi/4]
    [rohr([(-.4*cos(a),-.4*sin(a),1.12),(.4*cos(a),.4*sin(a),1.20)],.07,mat('#20120c',0,.95,.7,8,.4,'#5a2a14',.6,'#080302',.3),9,None,None,3) for a in(0,1.1,2.2)];flamme((0,0,1.14),1.35,.50,3);punktlicht((0,-.9,1.6),46,'#ff8030',.3);punktlicht((0,0,2.0),18,'#ffb050',.3)
@ding
def kristalle():
    m=stf();S(9);cr=mat('#2aa8e8',.0,.06,.2,5,.6,'#e8ffff',.2,'#083050',.08,coat=1.,emi='#28a8ff',es=.9);cr2=mat('#8a6aff',.0,.06,.2,5,.6,'#f0e8ff',.2,'#180a50',.08,coat=1.,emi='#7a4aff',es=.9)
    [Netz().box((0,0,0),(U(.28,.5),U(.26,.42),U(.2,.34)),T(.72*cos(w)+U(-.08,.08),.60*sin(w)+U(-.06,.06),.10,U(-.2,.2),U(-.2,.2),w)).ob(m['stein'],.05,2) for w in np.arange(0,6.2,.62)];gras((0,0,.0),1.1,1400,.16)
    for i,(x,y,h,r_,rx,ry) in enumerate(((0,.05,1.95,.24,0,.02),(-.42,0,1.35,.19,.05,-.32),(.44,-.05,1.50,.20,.05,.30),(.12,-.42,.95,.15,.40,.08),(-.24,-.44,.80,.13,.42,-.22),(.70,-.30,.72,.12,.30,.55),(-.78,-.18,.66,.11,.2,-.60),(.24,.36,1.1,.16,-.25,.15))):kristall((x,y,.08),r_,h,cr2 if i%3==2 else cr,None,(rx,ry,x*3),6,.62,.014)
    punktlicht((0,-.9,.9),22,'#4ab8ff',.25)
@ding
def rosenbogen():
    m=stf();S(6);[scheibe_(m['stein'],k*.86,0,.26,.13) for k in(-1,1)];B_=lambda t,y:(.86*cos(pi*t)*-1,y,1.12+.98*sin(pi*t));W_=mat('#e8e2d4',0,.6,.4,6,.5,'#ffffff',.5,'#6a5a48',.1)
    for y in(-.13,.13):[rohr([(k*.86,y,.08),(k*.86,y,1.12)],.036,W_,10,None,None,1) for k in(-1,1)];rohr([B_(t,y) for t in np.linspace(0,1,15)],.036,W_,10,None,None,2)
    [rohr([(k*.86,-.13,z),(k*.86,.13,z)],.022,W_,8,None,None,1) for k in(-1,1) for z in np.arange(.3,1.1,.26)];[rohr([B_(t,-.13),B_(t,.13)],.022,W_,8,None,None,1) for t in np.linspace(.05,.95,10)]
    Q=[(k*.86,0,z) for k in(-1,1) for z in np.linspace(.15,1.05,8)]+[B_(t,0) for t in np.linspace(.03,.97,22)];lb=[mat(c,0,.6,.3,8,.4,'#b0e070',.5,'#0a2008',.15,sub=.1) for c in('#3f8a30','#58a83c')];N=[Netz(),Netz()]
    for q in Q:
        for j in range(17):a,b=U(0,6.28),U(-1.4,1.4);r_=U(.10,.21);N[j%2].box((0,0,0),(.12,.075,.012),T(q[0]+r_*cos(a)*cos(b),q[1]+r_*sin(a)*cos(b)*1.1,q[2]+r_*sin(b),U(-1.2,1.2),U(-1.2,1.2),U(0,6)),(U(.85,1.15),)*3,.02,.4)
    [n.ob(l,.008,1,True) for n,l in zip(N,lb)];ro_=[mat(c,0,.5,.2,8,.4,'#ffffff',.35,'#50000c',.1,sub=.12) for c in('#ff4a6a','#ffb0c8','#ffffff')]
    for i,q in enumerate(Q):
        if i%2:continue
        a=U(-2.6,-.5);c_=(q[0]+.20*cos(a)*.7,q[1]+.24*sin(a),q[2]+U(-.05,.08));e=leer(T(*c_,1.25,0,U(-.5,.5)));M_=ro_[(i//2)%3]
        for k_,(n_,r_,s_) in enumerate(((7,.082,.070),(5,.045,.058))):[kugel((r_*cos(w),r_*sin(w),.018*k_),s_,M_,e,(1.1,.75,.42),10) for w in np.arange(n_)*2*pi/n_+k_*.4]
        kugel((0,0,.045),.036,M_,e,(1,1,.9),10)
    gras((0,0,.0),1.1,1100,.16)
@ding
def runenstein():
    m=stf();S(8);st=buckel(mat('#5a626e',0,.85,.8,3,.9,'#aab4c2',.85,'#101418',.26),9,.6,d=.03);platte2d([(-.46,0),(-.52,.8),(-.44,1.55),(-.20,2.12),(.10,2.26),(.36,1.95),(.50,1.2),(.48,.0)],.42,st,.09,None,T(0,0,.0,.02,0,0),4);gl=leucht('#38f0c0',2.6,'#e8fff8')
    R_=[[(-.10,0),(-.10,.26)],[(-.10,.26),(.10,.13)],[(.10,.13),(-.10,.02)]],[[(0,0),(0,.28)],[(-.11,.18),(0,.28)],[(.11,.18),(0,.28)]],[[(-.10,0),(.10,.26)],[(.10,0),(-.10,.26)]],[[(-.10,0),(-.10,.26)],[(.10,0),(.10,.26)],[(-.10,.16),(.10,.08)]]
    for i,z in enumerate((1.62,1.22,.82,.42)):[nur(rohr([(a[0],-.225,z+a[1]),(b[0],-.225,z+b[1])],.020,gl,7,None,None,1)) for a,b in R_[i]]
    nur(torus(.155,.016,gl,None,T(-.02,-.222,2.0,pi/2,0,0),32,6));[Netz().box((0,0,0),(U(.24,.4),U(.2,.34),U(.14,.26)),T(x,y,.07,U(-.2,.2),U(-.2,.2),U(0,3))).ob(m['stein'],.05,2) for x,y in((-.70,-.20),(.66,-.28),(-.46,-.48),(.30,-.55),(.80,.10),(-.82,.18))];moos=mat('#4f7a2c',0,.95,.9,9,.4,'#90b850',.4,'#142408',.2);[kugel((x,-.17,z),r_,moos,None,(1.3,.35,.7),12) for x,z,r_ in((-.36,.12,.16),(.34,.10,.18),(.30,1.98,.10),(-.30,1.80,.08))];gras((0,0,.0),1.05,2200,.20);punktlicht((0,-1.0,1.1),18,'#38f0c0',.25)
@ding
def schneemann():
    m=stf();S(3);sn=buckel(mat('#f0f5ff',0,.55,.4,5,.3,'#ffffff',.2,'#b8c8e8',.05,sub=.25),12,.25,d=.02);drehk([(1e-4,.0),(1.1,.0),(.95,.07),(.5,.13),(1e-4,.16)],sn,44,.0);kugel((0,0,.52),.52,sn,None,(1.06,1,.92),40);kugel((0,-.02,1.20),.37,sn,None,(1.04,1,.94),36);kugel((0,-.04,1.70),.265,sn,None,(1,1,.98),32);ko=mat('#101218',.1,.35,.4,6,.5,'#5a6070',.4,'#000000',.1)
    [kugel((.10*k,-.275,1.77),.034,ko,None,n=12) for k in(-1,1)];[kugel((.115*sin(a),-.265-.02*cos(a),1.665-.05*cos(a)),.017,ko,None,n=10) for a in np.linspace(-1.1,1.1,6)];[kugel((0,y,z),.040,ko,None,n=12) for y,z in((-.385,1.30),(-.39,1.14),(-.51,.72))];rohr([(0,-.27,1.715),(.015,-.42,1.70),(.02,-.56,1.695)],lambda t:.046*(1-t)+.006,mat('#ff7a1a',0,.6,.5,14,.4,'#ffc080',.4,'#5a1c00',.12),12,None,None,4)
    rs=gewebe(mat('#c02030',0,.85,.3,8,.4,'#ff8080',.5,'#30040a',.14,sheen=.3),90,.4);torus(.225,.062,rs,None,T(0,-.02,1.475),40,12);platte2d([(-.07,0),(.07,0),(.08,-.46),(-.06,-.46)],.05,rs,.015,None,T(.14,-.345,1.46,.12,.12,0));[rohr([(.14+.02+x,-.40,1.02),(.145+.03+x,-.405,.93)],.012,rs,6,None,None,1) for x in(-.05,-.015,.02,.055)]
    H_=mat('#181c26',.0,.5,.3,6,.6,'#6a7488',.5,'#000000',.1);e=leer(T(.02,.0,1.90,-.10,.14,0));drehk([(1e-4,0),(.36,0),(.37,.02),(.36,.045),(1e-4,.045)],H_,40,.004,e);drehk([(.215,.03),(.205,.40),(1e-4,.41)],H_,36,.012,e);drehk([(.219,.05),(.216,.13)],rs,36,0,e);kristall((.21,-.06,.09),.03,.14,mat('#2f9a40',0,.5),e,(.2,.5,0),6,.4)
    ho=m['holz'];[(rohr([(k*.33,-.02,1.26),(k*.66,-.10,1.46),(k*.88,-.12,1.62)],lambda t:.030-.012*t,ho,8,None,None,4),rohr([(k*.74,-.10,1.50),(k*.90,-.16,1.48)],.012,ho,6,None,None,2),rohr([(k*.80,-.11,1.55),(k*.80,-.13,1.74)],.012,ho,6,None,None,2)) for k in(-1,1)]
@ding
def wegweiser():
    m=stf();S(2);scheibe_(m['stein'],0,0,.34,.15);rohr([(0,0,.08),(.03,0,1.2),(0,0,2.35)],lambda t:.085-.02*t,m['holz'],14,None,None,6);kugel((0,0,2.42),.10,m['gold'],n=18);F=('#3a78c8','#c84838','#3f9a50')
    for i,(z,k,w,l) in enumerate(((2.02,1,.14,1.0),(1.62,-1,-.10,.92),(1.22,1,-.16,.86))):
        e=leer(T(0,-.10,z,0,0,w));bm=buckel(mat('#a87848',0,.7,.6,5,.8,'#e0b888',.8,'#301808',.2),18,.35,d=.012);platte2d([(-.22*k,-.13),(l*k*.82,-.13),(l*k,0),(l*k*.82,.13),(-.22*k,.13)],.065,bm,.014,e);platte2d([(-.14*k,-.045),(l*k*.60,-.045),(l*k*.60,.045),(-.14*k,.045)],.02,mat(F[i],0,.6,.2,6,.4,'#ffffff',.4,'#101010',.1),.006,e,T(0,-.040,0));[kugel((x*k,-.045,0),.018,m['stahl'],e,n=8) for x in(-.18,l*.74)]
    rohr([(0,-.04,.95),(.20,-.06,.92),(.24,-.06,.78)],.016,m['dunkel'],7,None,None,4);drehk([(.02,.12),(.10,.10),(.11,-.08),(.02,-.11)],m['dunkel'],8,.006,None,T(.24,-.06,.64),flach=True);nur(kugel((.24,-.06,.64),.062,leucht('#ffb040',4.5,'#fff4cc'),None,(1,1,1.3),12));punktlicht((.24,-.4,.64),8,'#ffb050',.1);gras((0,0,.0),.8,1300,.18)

def zu_stein(vorher,st,M):# alles, was seit „vorher“ gebaut wurde, wird Stein und bekommt einen neuen Platz
    neu_=[o for o in bpy.data.objects if o not in vorher];e=leer(M)
    for o in list(neu_):
        if o.type=='LIGHT' or o.type=='CURVES':bpy.data.objects.remove(o);continue
        if o.type=='MESH':o.data.materials.clear();o.data.materials.append(st);[setattr(md,'material_offset',0) for md in o.modifiers if md.type=='SOLIDIFY']
        if not o.parent:o.parent=e
@ding
def drachenstatue():# Eisdrache in Stein auf einem Sockel
    m=stf();S(7);st=buckel(mat('#b4bcc8',0,.7,.5,3,.8,'#f4f8ff',.9,'#4a5260',.18),14,.35,d=.02);[drehk([(1e-4,z),(r,z),(r,z+h*.8),(r*.95,z+h),(1e-4,z+h)],m['stein'],8,.03,None,T(0,0,0,0,0,pi/8),flach=True) for r,h,z in((1.22,.20,0),(1.02,.34,.20),(1.12,.12,.54))];torus(1.03,.022,m['gold'],None,T(0,0,.37),64,6);vor=set(bpy.data.objects)
    import drache3;drache3.drache3('eis');zu_stein(vor,st,T(.05,.35,.66,0,0,.10,.37));punktlicht((-.9,-1.6,1.4),16,'#8ac0ff',.3)
    [nur(kristall((cos(w)*1.02,sin(w)*1.02,.60),.05,.20,leucht('#5ad0ff',1.8),None,(0,0,w),6,.4)) for w in np.arange(8)*pi/4];gras((0,0,.0),1.42,1500,.16)
@ding
def wasserfall():# Felsen mit Wasserlauf und kleinem Teich
    m=stf();S(11);fe=buckel(mat('#6e737c',0,.85,.8,3,.9,'#c0c6d0',.85,'#15181e',.26),8,.6,d=.04);wa=mat('#2a9ad8',.0,.05,.5,9,.0,None,0,'#052a48',.10,trans=.25,ior=1.33,coat=1.,emi='#1a80c8',es=.25);sch=mat('#f4fcff',0,.4,.8,18,.0,None,0,var=.05,sub=.2,emi='#bfe8ff',es=.35)
    B_=[(-.55,.42,.42,.62,.55,.84),(.55,.46,.40,.60,.52,.80),(0,.62,.72,.70,.50,1.44),(-.30,.55,1.32,.48,.44,.52),(.34,.58,1.24,.46,.42,.46),(.02,.66,1.66,.40,.36,.34),(-.88,.10,.22,.42,.40,.44),(.90,.12,.20,.42,.38,.40)]
    for x,y,z,a,b,c in B_:Netz().box((0,0,0),(a,b,c),T(x,y,z,U(-.10,.10),U(-.10,.10),U(-.4,.4))).ob(fe,.10,4)
    [Netz().box((0,0,0),(U(.24,.36),U(.20,.30),U(.18,.28)),T(.98*cos(w),-.32+.66*sin(w),.10,U(-.2,.2),U(-.2,.2),w)).ob(fe,.06,3) for w in np.arange(-3.0,.15,.36)]
    drehk([(1e-4,.10),(.92,.10),(.94,.13),(1e-4,.145)],wa,48,0,None,T(0,-.30,0)@Matrix.Diagonal((1,.68,1,1)));nz,nx=44,12;u=np.linspace(-1,1,nx);P=np.zeros((nz,nx,3))
    for i in range(nz):
        t=i/(nz-1);y=.40-.30*t if t<.12 else .364-.10*min(1,(t-.12)*3)-.16*max(0,t-.45);z=1.62-.02*t*8 if t<.12 else 1.60-1.46*((t-.12)/.88)**1.15;P[i]=np.stack([u*(.17+.09*t)+.02*np.sin(t*9),y-.03*np.cos(u*6+t*20)*.5-.02*np.sin(t*40+u*3)*.4,np.full(nx,z)],1)
    verdicken(bahn(P,wa),.03);[nur(rohr([(x*(1+.45*t_)+.018*sin(t_*11+x*40),.33-.26*t_-.03,1.58-1.42*t_**1.15) for t_ in np.linspace(a_,b_,8)],lambda t:.004+.017*sin(pi*t)**.7,sch,6,None,None,3)) for x,a_,b_ in((-.15,.06,.5),(-.13,.55,.98),(-.07,.2,.9),(.02,.04,.42),(.0,.5,.97),(.08,.15,.7),(.15,.05,.36),(.16,.42,.95),(.11,.76,.99))]
    for i in range(34):a=U(0,6.28);r_=U(0,.30);kugel((r_*cos(a)*1.15,-.06+r_*sin(a)*.55,.15+U(0,.07)),U(.03,.08),sch,n=10)
    [nur(torus(r_,.008,sch,None,T(0,-.20,.150)@Matrix.Diagonal((1,.55,1,1)),48,5)) for r_ in(.44,.60,.76)]
    lb=mat('#3a8a34',0,.6,.3,6,.4,'#a8e080',.4,'#08200a',.14);[(kugel((x,y,.155),r_,lb,None,(1,1,.10),18),0) for x,y,r_ in((-.52,-.52,.12),(-.34,-.64,.09),(.56,-.50,.11))];bl_=mat('#ffb0d0',0,.5,.2,8,.4,'#ffffff',.3,'#a02050',.08,sub=.15);[kugel((-.52+.05*cos(w),-.52+.05*sin(w),.20),.042,bl_,None,(1,.6,1.2),10) for w in np.arange(6)*pi/3]
    for x,y,z,n_ in((-.55,.18,.86,240),(.58,.22,.80,240),(0,.50,1.84,160)):gras((x,y,z-.05),.24,n_,.20)
    gras((0,-.1,.0),1.35,2600,.18);punktlicht((0,-1.0,.7),12,'#8adcff',.3)
@ding
def duftbrunnen():# Parfum-Flakon als Brunnen
    m=stf();S(13);[Netz().box((0,0,0),(.36,.26,.30),T(1.02*cos(w),1.02*sin(w),.15,0,0,w+pi/2)).ob(m['stein'],.05,3) for w in np.arange(0,6.2,.349)];drehk([(1e-4,.0),(1.0,.0),(1.0,.10),(1e-4,.10)],m['stein'],40,0);wa=mat('#c890e8',.0,.04,.5,8,0,None,0,'#5a2080',.08,trans=.25,ior=1.33,coat=1.,emi='#a060d8',es=.30);drehk([(1e-4,.20),(.90,.20),(.90,.22),(1e-4,.235)],wa,48,0);torus(1.03,.030,m['gold'],None,T(0,0,.31),64,7)
    drehk([(.22,.10),(.18,.42),(.42,.56),(.46,.62),(1e-4,.62)],m['gold'],36,.01);gls=mat('#e8c0ff',0,.03,0,5,0,None,0,var=0,trans=.88,ior=1.35);fl=mat('#a848d8',0,.05,0,5,0,None,0,var=0,trans=.45,ior=1.33,coat=1.,emi='#8a30c8',es=.35);Netz().box((0,0,1.08),(.92,.44,.84)).ob(gls,.12,5);Netz().box((0,0,1.00),(.76,.30,.62)).ob(fl,.08,4);drehk([(.12,1.48),(.12,1.60),(.19,1.62),(.19,1.70)],m['gold'],32,.01);kugel((0,0,1.86),.19,m['gold'],None,(1,1,.95),28);torus(.14,.022,m['gold'],None,T(0,0,1.70),36,8);Netz().box((0,-.235,1.04),(.50,.02,.34)).ob(m['gold'],.01,2);Netz().box((0,-.247,1.04),(.42,.02,.26)).ob(mat('#1c1408',0,.4),.006,1);platte2d([(.075*sin(w)*(1 if i%2==0 else .42),.075*cos(w)*(1 if i%2==0 else .42)) for i,w in enumerate(np.arange(10)*pi/5)],.02,m['gold'],.003,None,T(0,-.262,1.04))
    tr=mat('#e8d0ff',.0,.05,.0,5,0,None,0,var=0,trans=.35,ior=1.33,coat=1.,emi='#d0a0ff',es=.55)
    for w in np.arange(8)*pi/4+pi/8:rohr([(.17*cos(w),.17*sin(w),1.92),(.38*cos(w),.38*sin(w),2.16),(.62*cos(w),.62*sin(w),1.62),(.72*cos(w),.72*sin(w),.26)],lambda t:.022-.006*t,tr,7,None,None,7);[kugel(((.72+U(-.07,.07))*cos(w+U(-.1,.1)),(.72+U(-.07,.07))*sin(w+U(-.1,.1)),.25+U(0,.08)),U(.018,.034),tr,n=8) for _ in range(5)]
    F=[mat(c,0,.5,.2,8,.4,'#ffffff',.3,'#500020',.08,sub=.12) for c in('#ff8ab8','#ffffff','#c890ff')];[(kugel((q*cos(a),q*sin(a),.245),.050,F[i%3],None,(1.2,.8,.25),8)) for i,(q,a) in enumerate((U(.3,.85),U(0,6.28)) for _ in range(26))];punktlicht((0,-1.1,1.0),20,'#d08aff',.25);gras((0,0,.0),1.36,1400,.16)
@ding
def spieltisch():# runder Tisch mit Brettspiel und zwei Hockern
    m=stf();S(5);br=m['holz'];kr=lambda x,y,r,z,h,ma:drehk([(1e-4,z),(r,z),(r*1.02,z+h*.5),(r,z+h),(1e-4,z+h)],ma,40,.012,None,T(x,y,0));kr(0,.05,.92,.86,.10,br);torus(.92,.026,m['gold'],None,T(0,.05,.91),64,7);drehk([(.42,0),(.40,.08),(.14,.18),(.11,.60),(.22,.86)],br,28,.01,None,T(0,.05,0));[rohr([(0,.05,.16),(.36*cos(w),.05+.36*sin(w),.10),(.52*cos(w),.05+.52*sin(w),.02)],.055,br,9,None,None,4) for w in np.arange(4)*pi/2+.6]
    for x,y,c in((-1.10,-.45,'#c84838'),(1.05,-.55,'#3a78c8')):kr(x,y,.27,.46,.07,br);kr(x,y,.25,.53,.08,gewebe(mat(c,0,.85,.3,8,.4,'#ffffff',.3,'#100808',.12,sheen=.3),80,.3));[rohr([(x+.17*cos(w),y+.17*sin(w),.47),(x+.24*cos(w),y+.24*sin(w),.0)],.035,br,8,None,None,1) for w in np.arange(3)*2*pi/3+.4]
    z0=.96;Netz().box((0,.10,z0+.02),(.98,.86,.04)).ob(mat('#2a5a88',0,.7,.3,6,.3,'#8ac0f0',.3,'#08182a',.1),.01,2);F=[mat(c,0,.6,.3,8,.3,'#ffffff',.3,'#101010',.1) for c in('#4f8a3a','#d8a83a','#8a8a94','#b85a34','#7ab04a')];k=0
    for q,rr in((0,1),(1,6),(2,12)):
        for i in range(rr):
            w=i*2*pi/rr+(pi/6 if q==1 else 0);r_=0 if q==0 else .245*(1 if q==1 else (2 if i%2==0 else 1.732)) if q else 0;w=w if q!=2 else i*pi/6+pi/6
            if q==2 and abs(r_*cos(w))>.44:continue
            Netz().prisma(ngon(6,.136,pi/6+pi/6,r_*cos(w),.10+r_*sin(w)*.86),z0+.04,z0+.075,.97).ob(F[k%5],.006,2);k+=1
    def mp(x,y,c,s,r_=0):platte2d([(-.30,0),(-.10,0),(0,.14),(.10,0),(.30,0),(.20,.30),(.36,.40),(.32,.52),(.13,.52),(.13,.66),(.08,.76),(-.08,.76),(-.13,.66),(-.13,.52),(-.32,.52),(-.36,.40),(-.20,.30)],.18,c,.035,None,T(x,y,z0+.07,0,0,r_,s),3)
    lk=lambda c:mat(c,0,.4,.1,8,.3,'#ffffff',.3,coat=.3);[mp(x,y,lk(c),.27,r_) for x,y,c,r_ in((-.20,-.02,'#d8202c',.3),(.22,.14,'#1f6fe0',-.2),(.02,.32,'#f0b020',.1),(-.32,.26,'#30a040',.2))];e=leer(T(.62,-.28,z0+.09,.2,.1,.6,.34));Netz().box((0,0,0),(.46,.46,.46)).ob(m['weiss'],.06,4,True,e);[kugel(p,.05,mat('#101018',0,.4),e,(.4 if abs(p[0])>.2 else 1,.4 if abs(p[1])>.2 else 1,.4 if abs(p[2])>.2 else 1),10) for p in((0,-.232,0),(-.12,-.232,.12),(.12,-.232,-.12),(0,0,.232),(-.12,-.12,.232),(.12,.12,.232))]
    for j in range(6):e=leer(T(-.60+.055*j,-.42+.012*j*j*.3,z0+.02+.004*j,0,0,.5-.20*j));Netz().box((0,.0,0),(.17,.26,.008)).ob(m['weiss'] if j%2 else mat('#8a2030',0,.5,.1,8,.3,'#fff0c0',.3),.004,1,True,e)
    for x,y in((.66,.36),):drehk([(.07,z0),(.075,z0+.17),(.066,z0+.17),(.06,z0+.02),(1e-4,z0+.02)],mat('#d8d0c0',0,.4,.2,8,.4,'#ffffff',.4,coat=.4),24,.004,None,T(x,y,0));kugel((x,y,z0+.14),.058,mat('#4a2810',0,.2,coat=1.),None,(1,1,.2),16)
    rohr([(.55,.72,0),(.57,.74,1.2),(.50,.70,1.95),(.18,.50,2.10),(.04,.38,1.96)],lambda t:.045-.012*t,m['dunkel'],10,None,None,7);drehk([(.03,.0),(.22,-.16),(.20,-.17),(.02,-.03)],m['gold'],28,.003,None,T(.02,.36,1.96));nur(kugel((.02,.36,1.83),.075,leucht('#ffc060',4.5,'#fff4d0'),n=16));punktlicht((.02,.20,1.70),34,'#ffc070',.12);gras((0,0,.0),1.35,1500,.15)

if __name__=='__main__':
    os.makedirs('dinge',exist_ok=True);NM=list(G) if _a[1]=='alle' else _a[1].split(',');PR,W=int(_a[2]),int(_a[3])
    for nm_ in NM:
        for dorf in((0,1) if 'dorf' in _a and nm_ in DEKO else (0,)):
            t0=time.time();[bpy.data.objects.remove(o) for o in list(bpy.data.objects)];S(1);G[nm_]();bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();P=[]
            for o in bpy.data.objects:
                if o.type not in('MESH','CURVES'):continue
                M=np.array(o.matrix_world)
                if o.type=='CURVES':n=len(o.data.points);c=np.empty(n*3,'f');o.data.attributes['position'].data.foreach_get('vector',c)
                else:me=o.evaluated_get(dg).to_mesh();n=len(me.vertices);c=np.empty(n*3,'f');me.vertices.foreach_get('co',c)
                if n:P.append(c.reshape(-1,3)[::max(1,n//200)]@M[:3,:3].T+M[:3,3])
            P=np.vstack(P)
            if dorf:
                o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(mat('#5f8a44',0,.95),0);o.is_shadow_catcher=True;szene((0,0,1.35),4.2,W,W,PR,aus=f'dinge/dk_{nm_}.png',richt=(10,-10,9.3),trans=True,schein=.7,sonne=3.6,himmel=.5,rand=1.4);print('dorf',nm_,round(time.time()-t0),flush=True);continue
            Z,B,_=rahmen(P,(3.4,-10,3.6),70,.07,1,1);bod=buehne('#8ab0ff',gross=.62,k=1.5,z=(0,0,1.3),kalt='#a0b4e0',warm='#ffeedd');foto(f'dinge/{nm_}.png',Z,B,PR,W,richt=(3.4,-10,3.6))
            if any('maske' in o for o in bpy.data.objects):
                def em(c):q=bpy.data.materials.new('em');q.use_nodes=True;N=q.node_tree.nodes;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*c,1);q.node_tree.links.new(e.outputs[0],o.inputs[0]);return q
                hell,dun=em((1,1,1)),em((0,0,0));bpy.data.objects.remove(bod)
                for o in list(bpy.data.objects):
                    if o.type in('MESH','CURVES'):o.data.materials.clear();o.data.materials.append(hell if 'maske' in o else dun);[setattr(md,'material_offset',0) for md in o.modifiers if md.type=='SOLIDIFY']
                s=bpy.context.scene;s.cycles.samples=16;s.cycles.use_denoising=False;v=s.view_settings;v.view_transform='Standard';v.exposure=0;s.render.film_transparent=True;s.render.filepath=os.path.abspath(f'dinge/{nm_}_m.png');s.world.use_nodes=False;s.world.color=(0,0,0);bpy.ops.render.render(write_still=True)
            print(nm_,round(time.time()-t0),'s',flush=True)
