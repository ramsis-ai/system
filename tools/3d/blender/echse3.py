# Kriegsechse mit Halskrause zum Reiten. python echse3.py <Proben> <Breite> [ohne] [kopf]
import sys;from tierkit import *
def echse3(h=.026,dreh=.55):
    T_=Tier((-1.9,-4.4,-.05),(3.2,5.8,3.4),h,71);f,m=T_.f,T_.m
    f.e((0,-1.0,1.62),(.74,1.0,.62),k=.2,mir=0);f.k((0,-.4,1.55),(0,1.4,1.52),.68,.58,.3,0,0);f.e((0,.4,1.38),(.72,1.2,.42),k=.2,mir=0);f.e((0,1.65,1.55),(.55,.62,.50),k=.25,mir=0);f.k((0,-1.6,1.75),(0,-2.45,2.12),.52,.44,.3,0,0);f.e((.58,-1.18,1.62),(.30,.42,.36),k=.15);f.e((.55,1.55,1.55),(.34,.48,.40),k=.15)
    B={'VL':[(.66,-1.25,1.55,.33),(1.36,-1.30,1.42,.24),(1.46,-1.85,.66,.165),(1.50,-2.02,.22,.16)],'VR':[(-.66,-1.10,1.55,.33),(-1.36,-.70,1.40,.24),(-1.46,-.85,.62,.165),(-1.50,-.95,.20,.16)],'HL':[(.55,1.50,1.52,.42),(1.38,1.00,1.45,.29),(1.40,1.55,.66,.18),(1.46,1.36,.21,.165)],'HR':[(-.55,1.70,1.52,.42),(-1.38,1.85,1.42,.29),(-1.40,2.5,.66,.18),(-1.46,2.42,.21,.165)]};ZE=[]
    for n_,b in B.items():
        f.kette(b,.10,0);x,y,z,_=b[-1];s=1 if x>0 else -1;q=V(b[1][:3]).lerp(V(b[2][:3]),.30);f.e(tuple(q+V((s*.02,.06,0))),(.17,.20,.30),k=.1,mir=0);q=V(b[0][:3]).lerp(V(b[1][:3]),.5);f.e(tuple(q+V((0,.02,.06))),(.32,.24,.24),k=.1,mir=0)
        for dx,dy,l in((-.26,-.42,.8),(-.08,-.60,1),(.12,-.64,1.05),(.32,-.50,1),(.46,-.16,.8)):dx*=s;f.k((x,y-.02,.18),(x+dx*.55,y+dy*.55,.17),.105,.082,.05,0,0);f.k((x+dx*.55,y+dy*.55,.17),(x+dx,y+dy,.09),.08,.055,.03,0,0);ZE.append(((x+dx,y+dy,.10),(dx,dy,0),.24*l))
    SW=[(0,2.2,1.48,.46),(-.05,3.1,1.18,.36),(.18,4.05,.80,.26),(.85,4.85,.50,.175),(1.75,5.15,.36,.105),(2.65,4.85,.46,.035)];f.kette(SW,.2,0)
    M=T_.kopfM=T(.05,-2.95,2.32,-.06,0,dreh,1.36);kz=-.42
    def kopf(f):
        f.k((0,.42,-.06),(0,.05,.0),.34,.33,.2,0,0);f.e((0,.02,.03),(.38,.44,.25),k=.12,mir=0);f.k((0,-.22,.01),(0,-.98,-.06),.250,.135,.12,0,0);f.b((0,-.62,.03),(.26,.95,.12),(.09,0,0),.05,.12,0,0);f.k((.12,-.52,.15),(.33,.0,.20),.055,.085,.06);f.e((.30,.02,-.12),(.17,.30,.20),k=.1);f.k((.16,-.42,-.12),(.10,-.98,-.13),.075,.05,.05);f.e((.09,-1.02,.02),(.06,.08,.05),k=.04);f.e((.105,-1.08,.035),(.024,.035,.022),k=.012,op=1);f.e((.255,-.27,.085),(.09,.09,.065),(.1,0,.4),.02,1)
        f.k((0,.05,-.24),(0,-.92,kz-.02),.18,.075,.10,0,0);f.k((.24,.08,-.18),(.10,-.82,kz+.01),.11,.045,.08);f.b((0,-.80,-.265),(.36,1.10,.10),(.13,0,0),.02,.03,1,0);f.k((0,.25,-.3),(0,-.35,-.42),.16,.07,.12,0,0)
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
    e=leer(M,r);lid=buckel(mat('#20281a',0,.45,.4,20,.6,'#a8a870',.6,'#050702',.15),40,.3)
    for k in(-1,1):
        auge3(T_,M,(k*.240,-.250,.080),.072*1.36,'#ffb01c','#7a2a02',.8,(k*.8,-1,-.02),True,ir=.48);rohr([(k*.165,-.385,.070),(k*.265,-.345,.142),(k*.350,-.175,.140)],.030,lid,8,e,None,4,.7);rohr([(k*.175,-.375,.045),(k*.272,-.330,.018),(k*.350,-.175,.045)],.020,lid,8,e,None,4,.7);[hornr([(k*(.20+.07*i),-.36+.20*i,.19+.012*i),(k*(.23+.09*i),-.27+.20*i,.29+.03*i),(k*(.25+.11*i),-.12+.20*i,.34+.05*i)],.045,kn,e,3) for i in range(3)]
        zaehne(e,[((k*(.075+.018*i),-.99+.11*i,-.185+.008*i),(k*(.08+.02*i),-1.0+.11*i,-.185-(.11,.15,.09,.13,.08,.10,.07)[i]+.008*i),.021) for i in range(7)]+[((k*(.065+.02*i),-.88+.11*i,kz+.035+.028*i),(k*(.07+.021*i),-.89+.11*i,kz+(.14,.11,.15,.10,.12,.08)[i]+.028*i),.019) for i in range(6)],m['bein'])
    Netz().box((0,-.52,-.245),(.28,.95,.04),T(rx=.12)).ob(mat('#5a1c24',0,.35,.3,14,coat=.6),.02,2,True,e);zu=mat('#5a2a4a',0,.35,.2,20,coat=.6);rohr([(0,-.3,-.30),(0,-.95,-.34),(0,-1.25,-.42),(0,-1.42,-.38)],.032,zu,8,e,None,5,.5);[rohr([(0,-1.40,-.385),(k*.05,-1.55,-.34),(k*.12,-1.68,-.38)],lambda t:.02*(1-t)+.004,zu,7,e) for k in(-1,1)]
    # Halskrause
    fh=flughaut('#7a3018','#2a0f08',7.5,.40,.5);nr=15;W0=np.linspace(-2.45,2.45,nr);v=[];nu=nr*10-9;nv=16;U_=np.linspace(-2.45,2.45,nu)
    for i,w in enumerate(U_):
        zick=abs(cos((i/10)*pi));L_=1.02*(1-.10*abs(w)/2.45)*(.86+.14*zick**.6);fa=.055*cos(i/10*2*pi)
        for j in range(nv):t=j/(nv-1);R_=.30+L_*t;v.append((sin(w)*R_,.34+.30*t+.22*t*t+fa*t,-.03+cos(w)*R_*.92))
    fc=[(i*nv+j,i*nv+j+1,(i+1)*nv+j+1,(i+1)*nv+j) for i in range(nu-1) for j in range(nv-1)];me=bpy.data.meshes.new('kr');me.from_pydata(v,[],fc);me.update();C=np.ones((nu*nv,4),'f');t=np.tile(np.linspace(0,1,nv),nu);C[:,:3]=(.55+.75*np.clip(np.sin(t*9),0,1)+.35*(t>.88))[:,None]*np.array((1,.95,.9));me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel());fertig(me,fh,0,2,True,e,None,1)
    for w in W0:P=[(sin(w)*(.26+1.0*t*(1-.10*abs(w)/2.45)),.33+.30*t+.22*t*t+.05*t,-.03+cos(w)*(.26+1.0*t*(1-.10*abs(w)/2.45))*.92) for t in(0,.35,.7,1.08)];hornr(P,.036,kn,e,2,.03,8,.008)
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
