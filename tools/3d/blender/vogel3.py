# Sturmadler zum Reiten. python vogel3.py <Proben> <Breite> [ohne] [kopf]
import sys;from tierkit import *
def vogel3(h=.024,dreh=.60):
    T_=Tier((-1.3,-3.6,-.05),(1.3,2.2,5.6),h,31);f,m=T_.f,T_.m
    f.k((0,-.95,2.95),(0,.85,2.55),.80,.50,.3,0,0);f.e((0,-1.15,2.80),(.66,.55,.80),k=.2,mir=0);f.k((0,-1.25,3.35),(0,-1.65,4.20),.56,.38,.3,0,0);f.k((0,.8,2.55),(0,1.35,2.45),.36,.16,.2,0,0);f.e((.50,-.70,3.18),(.24,.50,.34),k=.15)
    BE={1:[(.42,-.10,2.15,.40),(.52,.02,1.62,.27),(.55,.22,1.20,.13),(.55,-.18,.26,.10)],-1:[(-.42,.10,2.15,.40),(-.52,.45,1.62,.27),(-.55,.80,1.22,.13),(-.55,.42,.26,.10)]};ZE=[]
    for s,b in BE.items():
        f.kette(b[:2],.15,0);f.k(b[1][:3],b[2][:3],.27,.13,.1,0,0);f.k(b[2][:3],b[3][:3],.105,.10,.06,0,0);f.e(b[2][:3],(.14,.14,.14),k=.05,mir=0);x,y,z,_=b[3]
        for dx,dy,l in((-.30,-.46,1),(0,-.62,1.1),(.30,-.46,1),(.02,.42,.9)):f.k((x,y,.22),(x+dx*.5,y+dy*.5,.20),.10,.088,.05,0,0);f.k((x+dx*.5,y+dy*.5,.20),(x+dx,y+dy,.10),.085,.062,.03,0,0);[f.e((x+dx*q,y+dy*q,.17),(.092,.092,.085),k=.03,mir=0) for q in(.45,.8)];ZE.append(((x+dx,y+dy,.11),(dx,dy,0),.40*l))
    M=T_.kopfM=T(.03,-1.98,4.62,.10,0,dreh,1.32)
    def kopf(f):
        f.k((0,.30,-.22),(0,.02,.0),.30,.29,.2,0,0);f.e((0,0,.02),(.285,.36,.275),k=.12,mir=0);f.k((0,-.24,.0),(0,-.46,.01),.185,.150,.08,0,0);f.k((0,-.46,.01),(0,-.70,-.07),.150,.095,.06,0,0);f.k((0,-.70,-.07),(0,-.80,-.30),.092,.016,.05,0,0);f.k((0,-.20,-.17),(0,-.58,-.225),.12,.05,.08,0,0);f.b((0,-.52,-.150),(.36,.60,.045),(.10,0,0),.01,.02,1,0);f.k((.085,-.34,.165),(.245,-.06,.175),.055,.07,.05);f.e((.195,-.215,.055),(.075,.085,.07),(0,0,.35),.02,1);f.e((.075,-.40,.10),(.02,.045,.02),(0,0,.2),.012,1)
    T_.mit(M,kopf);T_.fest(.4);X=T_.X;r=T_.r;l_=lambda P:T_.lok(P);kn=buckel(mat('#1c1814',.05,.3,.3,10,.6,'#8a7a68',.6,'#020100',.12,coat=.4),30,.12)
    dk=federmat('#2a1a10','#4a3220','#7a5a3c','#4a3626');mi=federmat('#3a2416','#6a4a2c','#a8845a','#5a4430');he=federmat('#cfc4ae','#f0e8da','#ffffff','#d8ccb4');sw=federmat('#15100d','#241a14','#4a3a2c',ro=.35)
    ho=lambda P:P[:,2]>3.78+.10*np.sin(P[:,0]*9)+.25*(P[:,1]+1.7)
    hornh=buckel(mat('#7a5a22',0,.38,.4,7,.7,'#d8b468',.7,'#1c0e04',.22,coat=.3),30,.18);sch=schuppenhaut('#8a6020','#1c0e04',17,.6,.018,.0,var=.3);T_.netz(T_.g,sch,lambda v:np.where((v[:,2]<1.45)[:,None],1.0,np.where(ho(v)[:,None],np.array((1.6,2.2,5.)),.12))*np.ones((len(v),3)))
    # Schnabel als eigene Schicht
    K=Feld();T_mit(K,M,lambda f:(f.k((0,-.30,.0),(0,-.95,-.12),.30,.34,k=0,mir=0) if 0 else f.b((0,-.70,-.08),(.6,.72,.7),(0,0,0),.02,0,0,0)));T_.netz(np.maximum(T_.g-.006,T_.feld(K)),hornh)
    zug=lambda P:np.where((P[:,1]<-.9)[:,None]&(P[:,2]>2.6)[:,None],np.array((0,.45,-1.)),np.where((P[:,2]<2.35)[:,None],np.array((0,.35,-1.)),np.array((0,1.,-.35))))
    def g1(P):x,y,z=P.T;a=np.where(z>1.45,np.where(z<2.1,.26,.36),0);return np.where(ho(P),0,a)
    gefieder(T_,lambda P:g1(P)*(P[:,1]>-.95),zug,dk,.62,.10,3);gefieder(T_,lambda P:g1(P)*(P[:,1]<=-.95),zug,mi,.60,.10,4)
    def gk(P):q=l_(P);a=np.interp(q[:,1],[-.38,-.2,.1,.5],[.09,.15,.26,.42]);a=np.where((q[:,1]<-.36)|(np.linalg.norm(np.stack([np.abs(q[:,0])-.195,q[:,1]+.215,q[:,2]-.055],1),axis=1)<.09),0,a);return np.where(ho(P),a,0)
    Rm=np.array(M.to_3x3());gefieder(T_,gk,lambda P:np.where((l_(P)[:,1]<.25)[:,None],np.array((0,1.,-.15))@Rm.T,np.array((0,.35,-1.))),he,.46,.12,6,spitz=.8,form=.4,ueber=.34)
    e=leer(M,r);lid=mat('#1a120a',0,.45,.2,12)
    for k in(-1,1):auge3(T_,M,(k*.178,-.200,.052),.074*1.32,'#f0a818','#5a2c02',.5,(k*.75,-1,-.05),ir=.52);rohr([(k*.105,-.315,.070),(k*.205,-.265,.118),(k*.262,-.120,.110)],.026,lid,7,e,None,4,.75);rohr([(k*.120,-.300,.045),(k*.215,-.245,.000),(k*.265,-.130,.050)],.014,lid,7,e,None,4,.75)
    [kralle3(T_,p,d,l,.068,kn) for p,d,l in ZE]
    # Schwingen
    for k in(-1,1):
        q=lambda x,y,z:np.array((k*x,y,z),float);A,E,W_,H=q(.55,-.75,3.25),q(1.50,.05,3.70),q(2.05,-.75,4.85),q(2.45,-.62,5.75);w=Feld();w.k(tuple(A),tuple(E),.24,.15,.1,0,0);w.k(tuple(E),tuple(W_),.15,.11,.08,0,0);w.k(tuple(W_),tuple(H),.11,.05,.06,0,0);TW=Tier(np.minimum.reduce([A,E,W_,H])-.3,np.maximum.reduce([A,E,W_,H])+.3,.03,3);TW.r=r;TW.f=w;TW.fest(0);TW.netz(TW.g,mat('#1c120a',0,.8));gefieder(TW,lambda P:np.where(np.linalg.norm(P-W_,axis=1)<.5,.17,.27),lambda P:np.tile(q(.15,1.0,-.45),(len(P),1)),mi,.60,.12,70)
        rg=np.random.default_rng(9+k);nP=11;t=np.linspace(0,1,nP)[:,None];P=W_*(1-t)+H*t;D0,D1=nm(q(.62,1.0,-.10)),nm(q(.50,.22,1.0));D=nm(D0*(1-t)+D1*t);n_=nm(np.cross(D0,D1))*k*1.0;n_=n_ if n_@q(-1,-1,.6)>0 else -n_;L_=np.interp(t[:,0],[0,.55,.85,1],[2.35,3.0,2.95,2.5]);NN=np.tile(n_,(nP,1));off=np.linspace(0,.05,nP)[:,None]*n_;federn3(r,P+off,D+rg.normal(0,.015,(nP,3)),NN,L_,.185,sw,-.07,.10,.62,14,9,5+k)
        nS=13;t=np.linspace(0,1,nS)[:,None];P=E*(1-t)+W_*t;S0=nm(q(.10,1.0,-.62));D=nm(S0*(1-t)+D0*t);NS=np.array([nm(np.cross(d,W_-E)) for d in D]);NS=np.where((NS@q(-1,-1,.6)>0)[:,None],NS,-NS);federn3(r,P-.02*NS,D+rg.normal(0,.02,(nS,3)),NS,np.interp(t[:,0],[0,1],[1.85,2.3]),.20,sw,-.05,.10,.70,12,7,15+k)
        nT=8;t=np.linspace(0,1,nT)[:,None];P=A*(1-t)+E*t+np.array((0,.05,0));D=nm(nm(q(.05,1.0,-.45))*(1-t)+S0*t);NT=np.array([nm(np.cross(d,E-A)) for d in D]);NT=np.where((NT@q(.2,-.3,1)>0)[:,None],NT,-NT);federn3(r,P,D,NT,np.interp(t[:,0],[0,1],[1.35,1.8]),.21,dk,-.03,.1,.70,10,7,25+k)
        # Decken beidseitig, mehrere Reihen
        Kt=[A,E,W_,H];sg=lambda u:Kt[min(2,int(u*3))]*(1-(u*3-min(2,int(u*3))))+Kt[min(2,int(u*3))+1]*(u*3-min(2,int(u*3)))
        def ri(u):return nm(np.interp(u,[0,.33,.66,1],[0,1,2,3])*0+ (nm(q(.05,1.0,-.45))*(max(0,1-u*3))+S0*(max(0,1-abs(u*3-1)))+D0*(max(0,1-abs(u*3-2)))+D1*(max(0,1-abs(u*3-3)))))
        for z_,(n,l,b,hb,mt) in enumerate(((44,1.12,.125,.05,dk),(50,.72,.105,.085,mi),(56,.44,.085,.115,dk),(60,.26,.065,.14,mi))):
            U_=np.linspace(.02,.99,n);P=np.array([sg(u) for u in U_]);D=np.array([ri(u) for u in U_]);ax=np.array([nm(sg(min(1,u+.02))-sg(max(0,u-.02))) for u in U_]);NF=nm(np.cross(D,ax));NF=np.where((NF@q(-1,-1,.6)>0)[:,None],NF,-NF)
            for se in(1,-1):federn3(r,P+NF*se*hb-D*.06,D+NF*se*.02+rg.normal(0,.03,(n,3)),NF*se,l*rg.uniform(.9,1.1,n),b,mt,.05,.2,.6,8,5,35+z_*2+se)
    # Schwanzfächer
    n=13;w=np.linspace(-.62,.62,n);P=np.stack([.16*np.sin(w),np.full(n,1.25),np.full(n,2.45)-.02*np.abs(w)],1);D=np.stack([np.sin(w)*.85,np.cos(w),np.full(n,-.12)],1);federn3(r,P+np.array((0,0,.012))*np.arange(n)[:,None]*(1),D,np.tile(np.array((0,.1,1.)),(n,1)),2.0,.21,sw,.05,.08,.75,12,7,60);federn3(r,P+np.array((0,-.1,.07)),D,np.tile(np.array((0,.1,1.)),(n,1)),.95,.16,mi,.05,.1,.6,9,7,61)
    # Geschirr
    g3=gf(T_.g,4)-.13;sa=np.abs(X[...,1]-.02);T_.platte(np.maximum.reduce([sa-.52,2.55-X[...,2]]),.08,m['led'],m['gold'],.013,g3,.05);T_.platte(np.maximum(sa-.36,3.05-X[...,2]),.17,m['ledd'],m['gold'],.013,g3,.09)
    for y,q_ in((-.34,.16),(.38,.22)):T_.platte(np.maximum.reduce([np.abs(X[...,1]-y)-.05,3.1-X[...,2],np.abs(X[...,0])-.34]),.17+q_,m['ledd'],m['gold'],.011,g3,.30)
    n_=nm(np.array((0,-.55,.80)));u=(X-np.array((0,-1.42,3.62)))@n_;T_.platte(np.abs(u)-.10,.03,m['stahl'],m['gold'],.013,g3,.045);br_=np.maximum.reduce([X[...,1]+.85,np.abs(X[...,2]-2.85-.25*np.abs(X[...,0]))-.30,np.abs(X[...,0])-.62]);T_.platte(br_,.03,m['stahl'],m['gold'],.013,g3,.045);K=Feld();T_mit(K,M,lambda f:(f.b((0,-.10,.30),(.24,.70,.34),(.02,0,0),.05,0,0,0)));T_.platte(T_.feld(K),.05,m['stahl'],m['gold'],.011,gf(T_.g,2),.04)
    for s,b in BE.items():T_.platte(T_.glied(b[2][:3],b[3][:3],.22,.72,.5),.03,m['stahl'],m['gold'],.012,None,.03)
    for k in(-1,1):rohr([tuple(M@V((k*.17,-.42,-.06))),(k*.55,-1.75,3.75),(k*.60,-1.1,3.55),(k*.14,-.40,3.98)],.022,m['ledd'],7,r,None,8,.5)
    T_.sitz=(0,-.02,3.50);return T_
if __name__=='__main__':
    import time;t0=time.time();PR,W=int(sys.argv[1]),int(sys.argv[2]);T_=vogel3(.03 if W<800 else .022);print('Tier',round(time.time()-t0),flush=True)
    if 'ohne' not in sys.argv:reiter_auf(T_.sitz,.80)
    zi,br=((.25,.1,3.65),10.2) if 'kopf' not in sys.argv else ((.1,-2.1,4.5),3.0)
    buehne('#8ac0ff',k=1.7,gross=1.2,z=(0,0,2.8),kalt='#a0b8e0',warm='#ffe8cc');foto('sturmadler.png',zi,br,PR,W,richt=(9,-10,2.2),grund=(.38,.30,.20));print(round(time.time()-t0),'s')
