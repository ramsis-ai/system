# Kriegsechse mit Halskrause zum Reiten. python echse3.py <Proben> <Breite> [ohne] [kopf]
import sys;from tierkit import *
def echse3(h=.026,dreh=.55):
    T_=Tier((-1.9,-4.95,-.05),(3.2,5.8,3.4),h,71);f,m=T_.f,T_.m
    f.e((0,-1.0,1.62),(.74,1.0,.62),k=.2,mir=0);f.k((0,-.4,1.55),(0,1.4,1.52),.68,.58,.3,0,0);f.e((0,.4,1.38),(.72,1.2,.42),k=.2,mir=0);f.e((0,1.65,1.55),(.55,.62,.50),k=.25,mir=0);f.k((0,-1.6,1.75),(0,-2.45,2.12),.52,.44,.3,0,0);f.e((.58,-1.18,1.62),(.30,.42,.36),k=.15);f.e((.55,1.55,1.55),(.34,.48,.40),k=.15)
    B={'VL':[(.66,-1.25,1.55,.33),(1.36,-1.30,1.42,.24),(1.46,-1.85,.66,.165),(1.50,-2.02,.22,.16)],'VR':[(-.66,-1.10,1.55,.33),(-1.36,-.70,1.40,.24),(-1.46,-.85,.62,.165),(-1.50,-.95,.20,.16)],'HL':[(.55,1.50,1.52,.42),(1.38,1.00,1.45,.29),(1.40,1.55,.66,.18),(1.46,1.36,.21,.165)],'HR':[(-.55,1.70,1.52,.42),(-1.38,1.85,1.42,.29),(-1.40,2.5,.66,.18),(-1.46,2.42,.21,.165)]};ZE=[]
    for n_,b in B.items():
        f.kette(b,.10,0);x,y,z,_=b[-1];s=1 if x>0 else -1;q=V(b[1][:3]).lerp(V(b[2][:3]),.30);f.e(tuple(q+V((s*.02,.06,0))),(.17,.20,.30),k=.1,mir=0);q=V(b[0][:3]).lerp(V(b[1][:3]),.5);f.e(tuple(q+V((0,.02,.06))),(.32,.24,.24),k=.1,mir=0)
        for dx,dy,l in((-.26,-.42,.8),(-.08,-.60,1),(.12,-.64,1.05),(.32,-.50,1),(.46,-.16,.8)):dx*=s;f.k((x,y-.02,.18),(x+dx*.55,y+dy*.55,.17),.105,.082,.05,0,0);f.k((x+dx*.55,y+dy*.55,.17),(x+dx,y+dy,.09),.08,.055,.03,0,0);ZE.append(((x+dx,y+dy,.10),(dx,dy,0),.24*l))
    SW=[(0,2.2,1.48,.46),(-.05,3.1,1.18,.36),(.18,4.05,.80,.26),(.85,4.85,.50,.175),(1.75,5.15,.36,.105),(2.65,4.85,.46,.035)];f.kette(SW,.2,0)
    M=T_.kopfM=T(.05,-2.95,2.32,-.06,0,dreh,1.36);kz=-.42
    def kopf(f):# langer, flacher Räuberkopf: tiefe Augen, starke Brauen, geschlossenes Maul mit Reißzähnen
        f.k((0,.42,-.06),(0,.05,.0),.33,.31,.2,0,0);f.e((0,.02,.02),(.35,.46,.23),k=.12,mir=0);f.k((0,-.20,-.01),(0,-1.30,-.11),.225,.100,.12,0,0);f.b((0,-.74,.035),(.13,1.10,.10),(.09,0,0),.04,.10,0,0)
        f.k((.10,-.66,.085),(.31,-.18,.200),.040,.085,.06);f.k((.31,-.18,.200),(.30,.22,.14),.085,.09,.08);f.e((.27,.08,-.10),(.17,.32,.19),k=.1);f.k((.17,-.36,-.13),(.070,-1.28,-.175),.070,.042,.05)
        f.e((.075,-1.30,-.045),(.055,.08,.050),k=.04);f.e((.092,-1.35,-.030),(.020,.034,.018),(0,0,.4),k=.010,op=1);f.e((.255,-.325,.075),(.085,.105,.055),(.1,0,.42),.02,1);f.k((.13,-.52,.02),(.09,-1.05,-.03),.020,.014,.03,1)
        f.k((0,.05,-.26),(0,-1.16,-.275),.17,.070,.10,0,0);f.k((.23,.08,-.20),(.085,-1.10,-.275),.10,.040,.08);f.b((0,-.95,-.222),(.44,1.35,.020),(.045,0,0),.006,.016,1,0);f.k((0,.25,-.3),(0,-.35,-.40),.16,.07,.12,0,0);f.k((0,-1.02,-.30),(0,-1.12,-.40),.030,.012,.04,0,0)
    T_.mit(M,kopf);T_.fest(.5);X=T_.X;r=T_.r;kn=m['horn'];l_=lambda P:T_.lok(P);gl=leucht('#ffb030',2.2,'#fff0c0')
    ha=schuppenhaut('#ffffff','#0a0a04',11,.46,.026,.12,var=.34);c0,c1,c2,c3=LF('#161d17'),LF('#34412a'),LF('#8c7a50'),LF('#8a3c1a')
    def farbe(v):
        x,y,z=v.T;N=T_.grad(v);nz=np.sin(x*5.1+y*3.7)*np.sin(y*4.3-z*5+1)+np.sin(x*3.1-z*4.4+y*1.9)*.6;ba=np.sin(y*3.6+np.sin(x*4+z*3)*.5);c=mischf(np.broadcast_to(c1,v.shape),c0,np.clip(ba*1.6,0,1)*.85);c=mischf(c,c2,np.clip(-N[:,2]*1.5-.1,0,1));q=l_(v);ko=np.linalg.norm(q,axis=1)<1.2;return mischf(c,c3,np.clip((nz-.95)*6,0,1)*(N[:,2]>-.1)*.9+ko*np.clip((np.abs(q[:,2]+.09)<.05)*(q[:,1]<-.2),0,1)*.8)
    T_.netz(T_.g,ha,farbe)
    # Rückenschilde in Reihen
    sm=mat('#26331f',.0,.5,.4,9,.8,'#a8a878',.7,'#070a04',.22);RK=kurve([(0,-2.5,2.55),(0,-1.6,2.25),(0,0,2.2),(0,1.6,2.05),(0,2.4,1.9),(-.03,3.2,1.5),(.18,4.05,1.05),(.85,4.85,.67),(1.75,5.15,.46)],40)
    for i in range(1,39):
        p=RK[i];d=nm(RK[min(39,i+1)]-RK[i-1]);q_=nm(np.cross(d,(0,0,1)));br=np.interp(i,[0,8,22,38],[.22,.40,.38,.07]);l=np.interp(i,[0,6,20,38],[.13,.22,.20,.07])
        if 11<i<21:continue
        for j in(-1,-.38,.38,1):w=T_.auf([p+q_*br*j+np.array((0,0,.05))],-.03)[0];n=T_.grad(w[None])[0];hornr([tuple(w),tuple(w+n*l*.6+d*l*.35),tuple(w+n*l*(1.25 if abs(j)<.5 else .9)+d*l*1.2)],l*.42,sm if (i+int(j*3))%3 else kn,r,2,.03,8,.006)
    e=leer(M,r);lid=buckel(mat('#161c14',0,.45,.4,20,.35,'#5a6048',.6,'#050702',.15),40,.3)
    for k in(-1,1):
        auge3(T_,M,(k*.232,-.300,.070),.066*1.36,'#ffa010','#5a1602',1.0,(k*.75,-1,-.04),True,ir=.52);rohr([(k*.150,-.440,.055),(k*.245,-.400,.118),(k*.325,-.235,.128)],.030,lid,8,e,None,4,.65);rohr([(k*.155,-.432,.040),(k*.250,-.392,.022),(k*.325,-.235,.052)],.018,lid,8,e,None,4,.65)
        # Hörner nach hinten, Dornenreihe über den Brauen und am Kiefer
        hornr([(k*.20,.08,.17),(k*.34,.46,.34),(k*.44,.92,.40),(k*.42,1.30,.60)],.090,kn,e,14);hornr([(k*.30,.20,.02),(k*.48,.46,.05),(k*.58,.78,.00)],.052,kn,e,8)
        [hornr([(k*(.150+.050*i),-.55+.17*i,.150+.030*i),(k*(.165+.060*i),-.49+.17*i,.215+.034*i),(k*(.170+.066*i),-.40+.17*i,.250+.040*i)],.030,kn,e,2) for i in range(4)];[hornr([(k*(.30-.045*i),.10-.24*i,-.28-.004*i),(k*(.36-.050*i),.16-.24*i,-.34),(k*(.38-.050*i),.27-.24*i,-.38)],.030,kn,e,2) for i in range(4)]
        # Zähne: außen über der Lippe, zwei lange vorn
        zaehne(e,[((k*.070,-1.235,-.195),(k*.078,-1.255,-.375),.026),((k*.098,-1.10,-.195),(k*.106,-1.11,-.285),.017)]+[((k*(.118+.022*i),-.95+.135*i,-.200+.004*i),(k*(.127+.023*i),-.955+.135*i,-.262-.02*(i%2)),.016) for i in range(4)]+[((k*.086,-1.165,-.262),(k*.094,-1.175,-.135),.018),((k*.115,-1.00,-.262),(k*.123,-1.005,-.170),.014)],m['bein'])
    [hornr([(0,-1.12+.19*i,.030+.030*i),(0,-1.07+.19*i,.125+.032*i-.012*i*i),(0,-.97+.19*i,.170+.034*i-.012*i*i)],.040-.004*i,kn,e,3) for i in range(4)]
    # Halskrause
    fh=flughaut('#6a2414','#1c0a06',7.5,.35,.5);nr=15;W0=np.linspace(-2.45,2.45,nr);v=[];nu=nr*10-9;nv=16;U_=np.linspace(-2.45,2.45,nu)
    for i,w in enumerate(U_):
        zick=abs(cos((i/10)*pi));L_=.84*(1-.14*abs(w)/2.45)*(.74+.26*zick**2.2);fa=.055*cos(i/10*2*pi)
        for j in range(nv):t=j/(nv-1);R_=.30+L_*t;v.append((sin(w)*R_,.34+.30*t+.22*t*t+fa*t,-.03+cos(w)*R_*.92))
    fc=[(i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)];me=bpy.data.meshes.new('kr');me.from_pydata(v,[],fc);me.update();C=np.ones((nu*nv,4),'f');t=np.tile(np.linspace(0,1,nv),nu);C[:,:3]=mischf(np.broadcast_to(np.array((.30,.55,.42)),(nu*nv,3)),np.array((1.35,.85,.55)),np.clip(t*1.5-.35,0,1)+.35*np.clip(np.sin(t*11),0,1));me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel());fertig(me,fh,0,2,True,e,None,1)['kr']=1
    for w in W0:P=[(sin(w)*(.26+.86*t*(1-.14*abs(w)/2.45)),.33+.30*t+.22*t*t+.05*t,-.03+cos(w)*(.26+.86*t*(1-.14*abs(w)/2.45))*.92) for t in(0,.35,.7,1.08)];hornr(P,.036,kn,e,2,.03,8,.008)['kr']=1
    [kralle3(T_,p,d,l,.055,kn) for p,d,l in ZE]
    # Geschirr aus Leder, Knochen, Federn und Holz
    g3=gf(T_.g,4)-.10;sa=np.abs(X[...,1]-.32);T_.platte(np.maximum.reduce([sa-.66+.05*np.sin(X[...,2]*14),1.25+.06*np.sin(X[...,1]*13)-X[...,2],np.abs(X[...,0])-1.05]),.08,m['led'],None,.013,g3,.05);fm=mat('#6a5238',0,.9,.3,9);T_.platte(np.maximum.reduce([sa-.46,1.80-X[...,2],np.abs(X[...,0])-.70]),.15,m['ledd'],m['bein'],.014,g3,.07)
    n=26000;P=T_.punkte(n,lambda p:((np.abs(p[:,1]-.32)<.42)&(p[:,2]>1.95)&(np.abs(p[:,0])<.55))*1.,8);P=T_.auf(P,.10);maehne(None,P,np.stack([np.sign(P[:,0])*.35,np.full(n,.55),np.full(n,.8)],1),np.full(n,.20),6,.45,(0,.1,0),2600,.6,.0032,LF('#4a3420'),LF('#a88a60'),9,.16,.1)
    for y,q in((-.14,.20),(.80,.26)):rohr([(-.42,y,2.22+q*.2),(0,y-.03,2.42+q),(.42,y,2.22+q*.2)],.075,m['bein'],12,r,None,8)
    for y in(-.42,1.02):T_.platte(np.maximum(np.abs(X[...,1]-y)-.05,np.abs(X[...,0])-1.1),.06,m['ledd'],None,.01,g3,.045)
    n_=nm(np.array((0,-.92,.38)));u=(X-np.array((0,-1.95,1.95)))@n_;T_.platte(np.maximum(np.abs(u)-.09,1.15-X[...,2]),.05,m['led'],None,.01,g3,.05)
    for i in range(13):w=(i-6)*.42;d=np.array((sin(w),-.1,-cos(w)));p=T_.auf([np.array((0,-1.95,1.95))+d*.9],.08,g3)[0];hornr([tuple(p-d*.02),tuple(p+d*.10+np.array((0,-.04,-.05))),tuple(p+d*.16+np.array((0,-.05,-.24 if abs(w)<1.6 else .02)))],.042,m['bein'],r,2,.03,9,.008)
    rot_=federmat('#8a2414','#c8541c','#e8a060');bu=federmat('#1c4a4a','#2a8a80','#a0e0d0')
    for k in(-1,1):
        P=np.array([(k*.80,.82+.05*i,1.62-.02*i) for i in range(5)]);P=T_.auf(P,.10,g3);federn3(r,P,np.array([(k*.35,.35+.10*i,-1) for i in range(5)]),np.tile((k*1.,0,.2),(5,1)),np.array((.62,.72,.66,.55,.45)),.07,rot_,.1,.1,.7,seed=5);federn3(r,P+np.array((k*.02,.02,.02)),np.array([(k*.45,.25+.10*i,-1) for i in range(5)]),np.tile((k*1.,0,.2),(5,1)),.40,.05,bu,.1,.1,.7,seed=6)
        rohr([tuple(M@V((k*.19,-.62,-.14))),(k*.62+.05,-2.35,2.28),(k*.72,-1.3,2.25),(k*.14,-.10,2.85)],.022,m['ledd'],7,r,None,8,.5)
        for n__ in('V','H'):b=B[n__+('L' if k>0 else 'R')];[T_.platte(T_.glied(b[1][:3],b[2][:3],t0,t0+.09,.6),.035,m['ledd'],None,.01,None,.04) for t0 in(.55,.70)]
    T_.sitz=(0,.30,2.38);return T_
if __name__=='__main__':
    import time;t0=time.time();PR,W=int(sys.argv[1]),int(sys.argv[2]);T_=echse3(.03 if W<800 else .023);print('Tier',round(time.time()-t0),flush=True)
    if 'ohne' not in sys.argv:reiter_auf(T_.sitz,.80,breit=54)
    zi,br=((.35,.0,2.25),9.8) if 'kopf' not in sys.argv else ((.1,-2.9,2.3),3.8)
    buehne('#b0c8a0',k=1.7,gross=1.2,kalt='#90b0a8',warm='#fff0d0');foto('kriegsechse.png',zi,br,PR,W,richt=(9,-10,3.2),grund=(.16,.22,.20));print(round(time.time()-t0),'s')
