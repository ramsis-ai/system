# Schattenwolf zum Reiten. python wolf3.py <Proben> <Breite> [ohne]
import sys;from tierkit import *
def wolf3(h=.022,dreh=.42):
    T_=Tier((-1.35,-4.1,-.05),(1.5,3.6,4.0),h,5);f,m=T_.f,T_.m
    # Rumpf: tiefer Brustkorb, hochgezogener Bauch, Schulterblätter, Kruppe
    f.e((0,-.80,1.98),(.56,.92,.80),k=.2,mir=0);f.k((0,-.3,1.95),(0,1.0,2.12),.50,.36,.3,0,0);f.e((0,1.22,2.08),(.43,.60,.50),k=.25,mir=0);f.k((0,-1.0,2.58),(0,-.2,2.52),.26,.24,.25,0,0);f.e((.40,-.92,2.05),(.20,.40,.62),(-.12,0,0),k=.12);f.e((.34,1.28,1.78),(.23,.46,.60),(.25,0,0),k=.14);f.k((0,-1.2,2.40),(0,-1.95,2.72),.52,.38,.3,0,0);f.k((0,-1.3,2.05),(0,-1.85,2.42),.36,.30,.25,0,0)
    B={'VL':[(.50,-1.05,1.75,.30),(.52,-1.30,1.15,.185),(.52,-1.72,.62,.125),(.52,-1.80,.24,.12)],'VR':[(-.50,-.80,1.75,.30),(-.52,-.55,1.15,.185),(-.52,-.62,.56,.125),(-.52,-.70,.20,.12)],'HL':[(.42,1.15,1.62,.36),(.47,.62,1.12,.21),(.47,1.10,.66,.115),(.47,.92,.20,.115)],'HR':[(-.42,1.35,1.62,.36),(-.47,1.20,1.10,.21),(-.47,1.95,.74,.115),(-.47,2.0,.22,.115)]};PF=[]
    for b in B.values():
        f.kette(b,.10,0);x,y,z,_=b[-1];PF.append((x,y-.14));f.e((x,y-.13,.13),(.20,.27,.13),k=.08,mir=0);[f.e((x+dx,y-.36+abs(dx)*.5,.095),(.072,.14,.085),k=.03,mir=0) for dx in(-.13,-.045,.045,.13)]
    f.e((.53,-1.34,1.42),(.12,.17,.30),(-.35,0,0),k=.08,mir=0);f.e((-.53,-.62,1.42),(.12,.17,.30),(.3,0,0),k=.08,mir=0)
    # Kopf in eigenem Achsenkreuz
    M=T_.kopfM=T(.05,-2.55,2.98,.12,0,dreh,1.12);yo=-.42
    def kopf(f):
        f.k((0,.55,-.12),(0,.0,.0),.40,.36,.2,0,0);f.e((0,-.02,.02),(.37,.42,.34),k=.12,mir=0);f.k((0,-.30,-.02),(0,-1.02,-.15),.225,.135,.12,0,0);f.b((0,-.62,.07),(.17,.72,.10),(.17,0,0),.04,.08,0,0);f.e((.25,-.12,-.12),(.17,.28,.19),k=.1);f.k((.09,-.40,.165),(.30,-.20,.21),.065,.075,.05);f.k((.115,-.42,-.17),(.095,-.98,-.225),.075,.06,.05);f.e((.095,-.88,-.12),(.065,.16,.08),k=.05);f.e((0,-1.10,-.07),(.10,.085,.075),k=.03,mir=0);f.e((.05,-1.17,-.075),(.027,.05,.024),k=.012,op=1);f.k((.0,-1.18,-.10),(.0,-1.12,-.2),.008,.008,.01,1,0)
        f.e((.215,-.37,.075),(.10,.09,.065),(.1,0,.5),.02,1);f.k((0,-.12,-.30),(0,-.80,yo-.10),.17,.085,.10,0,0);f.k((.13,-.10,-.28),(.10,-.62,yo-.02),.10,.05,.08);f.b((0,-.80,-.315),(.30,.95,.10),(.13,0,0),.02,.04,1,0)
        f.k((.24,.10,.26),(.37,.16,.74),.17,.02,.07);f.e((.31,-.01,.46),(.085,.09,.24),(.1,.25,.2),.03,1);f.k((.30,.0,-.2),(.52,.36,-.32),.20,.12,.15)
    T_.mit(M,kopf);SW=[(0,1.62,2.22,.20),(0,2.0,2.22,.17),(-.10,2.45,1.90,.15),(-.25,2.85,1.55,.12),(-.40,3.15,1.42,.05)];f.kette(SW,.1,0);T_.fest(.6);X=T_.X;r=T_.r;gl=leucht('#58c4ff',2.6,'#e0f8ff')
    haut_=mat('#16151b',0,.55,.3,12,.4,'#5a5668',.6,'#020203',.12,coat=.2);T_.netz(T_.g,haut_);l_=lambda P:T_.lok(P)
    # Felllänge nach Körperstelle
    def L(P):
        x,y,z=P.T;q=l_(P);a=np.full(len(P),.20);a=np.where((y<-.2),.26+.10*np.clip(-(y+.3),0,1),a);a=np.where((z>2.35)&(y>-1.9)&(y<1.4),.34,a);a=np.where((y<-1.15)&(z<2.35)&(z>1.5),.44,a);a=np.where((z<1.95)&(y>-.4)&(y<1.0),.24,a);a=np.where(z<1.35,.13,a);a=np.where(z<.55,.075,a);a=np.where(z<.18,.045,a);a=np.where((y>1.55)&(z>1.2),.40,a)
        hd=(q[:,1]<.45)&(np.linalg.norm(q*np.array((1,.7,1)),axis=1)<1.05);b=np.interp(q[:,1],[-1.05,-.6,-.35,0,.4],[.022,.045,.075,.16,.34]);b=np.where((q[:,2]>.32),.09,b);b=np.where((abs(q[:,0])>.26)&(q[:,1]>-.05)&(q[:,2]<.1),.40,b);a=np.where(hd,b,a);nas=(np.linalg.norm(q-np.array((0,-1.12,-.075)),axis=1)<.125);maul=(q[:,1]<-.15)&(abs(q[:,0])<.115)&(abs(q[:,2]+.32)<.10);au=np.linalg.norm(np.stack([abs(q[:,0])-.215,q[:,1]+.40,q[:,2]-.075],1),axis=1)<.105;return np.where(nas|maul|au,0,a)
    def R(P):
        x,y,z=P.T;q=l_(P);d=np.stack([.15*np.sign(x),np.full(len(P),1.),np.full(len(P),-.35)],1);d=np.where((z<1.6)[:,None],np.stack([.1*np.sign(x),np.full(len(P),.35),np.full(len(P),-1.)],1),d);d=np.where(((y<-1.1)&(z<2.4)&(z>1.4))[:,None],np.stack([.25*np.sign(x),np.full(len(P),.25),np.full(len(P),-1.)],1),d);d=np.where((z<.18)[:,None],np.array((0,-1,-.2)),d);hd=(q[:,1]<.45)&(np.linalg.norm(q*np.array((1,.7,1)),axis=1)<1.05);k=np.stack([np.sign(q[:,0])*np.clip(abs(q[:,0])*2,0,.8),np.full(len(P),1.),-.35*(q[:,2]<.1)+.15*(q[:,2]>=.1)],1);k=np.where((q[:,2]>.33)[:,None],np.stack([np.sign(q[:,0])*.3,np.full(len(P),.1),np.full(len(P),1.)],1),k);Rm=np.array(M.to_3x3());return np.where(hd[:,None],k@Rm.T,d)
    c0,c1,c2,c3=LF('#0c0d12'),LF('#23262f'),LF('#59606e'),LF('#aab2bd')
    def F(P,rg):
        x,y,z=P.T;q=l_(P);n=np.sin(x*4+y*3.1)*np.sin(z*3.7+y*1.3)*.5+.5;c=mischf(np.broadcast_to(c1,P.shape),c0,np.clip((z-1.9)*1.1,0,1)*.9+n*.25);c=mischf(c,c2,np.clip((1.75-z)*.8,0,1)*(z>.9)*.8+(rg.random(len(P))<.10)*.7);c=mischf(c,c0,(z<.9)*.75);mas=np.clip(1-np.abs(abs(q[:,0])-.2)/.14,0,1)*np.clip(1-abs(q[:,1]+.75)/.4,0,1)*(q[:,2]<-.08);kehl=(q[:,2]<-.25)&(q[:,1]<.5)&(q[:,1]>-1);c=mischf(c,c3,np.maximum(mas*.8,kehl*.55)*(abs(q[:,0])<.5));return c
    pelz(T_,120000,lambda P:L(P)*.62,R,lambda P,rg:F(P,rg)*.65,.0032,.35,18000,.32,.1,5,3);pelz(T_,100000,L,R,F,.0031,.70,6500,.42,.16,7,4)
    # Gesicht
    e=leer(M,r);na=mat('#0b0a0d',0,.28,.5,40,.3,'#5a5664',.4,'#000000',.05,coat=.6)
    nz=T_.feld((lambda F_:(T_mit(F_,M,lambda f:f.e((0,-1.12,-.075),(.13,.12,.10),k=0,mir=0)),F_)[1])(Feld()));T_.netz(np.maximum(T_.g-.006,nz),na)
    for k in(-1,1):auge3(T_,M,(k*.205,-.318,.070),.072*1.12,'#6ad0ff','#0c4a80',2.2,(k*.35,-1,-.05));rohr([(k*.105,-.440,.035),(k*.18,-.428,.090),(k*.30,-.335,.112)],.026,haut_,7,e,None,4,.7);rohr([(k*.115,-.435,.045),(k*.20,-.425,.028),(k*.29,-.34,.09)],.017,haut_,7,e,None,4,.7)
    fl_=mat('#5a1e24',0,.35,.3,14,.3,'#c06a70',.6,'#100204',.12,coat=.6);zu=mat('#8a3a44',0,.4,.4,22,.2,'#d89098',.5,'#2a080c',.1,coat=.5);rohr([(0,-.1,-.36),(0,-.5,yo-.0),(0,-.80,yo-.02)],lambda t:.085-.03*t,zu,10,e,None,5,.45);Netz().box((0,-.45,-.235),(.20,.95,.05),T(rx=.13)).ob(fl_,.02,2,True,e)
    Z=[((k*.085,-1.0,-.25),(k*.095,-1.03,-.47),.036) for k in(-1,1)]+[((k*.075,-.80,yo-.045),(k*.085,-.86,yo+.15),.030) for k in(-1,1)]+[((k*x,-1.07+.4*x*x,-.245),(k*x,-1.085+.4*x*x,-.305),.014) for k in(-1,1) for x in(.018,.05)]+[((k*(.10+.012*i),-.90+.095*i,-.262+.012*i),(k*(.105+.012*i),-.905+.095*i,-.33-.02*(i%2)+.01*i),.021) for k in(-1,1) for i in range(6)]+[((k*(.085+.012*i),-.72+.095*i,yo-.05+.022*i),(k*(.09+.012*i),-.73+.095*i,yo+.03+.018*(i%2)+.022*i),.019) for k in(-1,1) for i in range(5)];zaehne(e,Z,m['bein'])
    for x,y in PF:[horn_((x+dx,y-.33+abs(dx)*.5,.11),(x+dx*1.05,y-.44+abs(dx)*.5,.10),(x+dx*1.08,y-.50+abs(dx)*.5,.015),.034,r,m['horn']) for dx in(-.13,-.045,.045,.13)]
    # Geschirr: Sattel, Brustgurt, Stirnplatte, Stachelkragen
    g3=gf(T_.g,4)-.16;sa=np.abs(X[...,1]-.30);sb=np.maximum.reduce([sa-.62+.25*np.clip(2.2-X[...,2],0,1),1.55-X[...,2]]);T_.platte(sb,.10,m['led'],m['gold'],.012,g3,.05);sc=np.maximum.reduce([sa-.40,2.28-X[...,2]]);T_.platte(sc,.20,m['ledd'],m['gold'],.012,g3,.09)
    for y,q in((-.10,.20),(.72,.24)):T_.platte(np.maximum.reduce([np.abs(X[...,1]-y)-.05,2.5-X[...,2],np.abs(X[...,0])-.34]),.20+q,m['ledd'],m['stahl'],.01,g3,.30)
    T_.platte(np.maximum(np.abs(X[...,1]-.18+.12*(2.2-X[...,2]))-.045,X[...,2]-2.4),.05,m['ledd'],None,.01,g3,.04)
    n_=np.array((0,-.62,.78));u=(X-np.array((0,-1.45,2.42)))@n_;T_.platte(np.maximum(np.abs(u+.02)-.10,-9),.09,m['ledd'],m['stahl'],.012,g3,.05)
    for i in range(15):
        w=i/15*2*pi;d=np.array((sin(w),cos(w)*.78,cos(w)*.62));p=T_.auf([np.array((0,-1.45,2.42))+d*.9],.10,g3)[0];q=np.array((sin(w),cos(w)*.5,cos(w)*.7));q/=np.linalg.norm(q);horn_(tuple(p-q*.02),tuple(p+q*.12),tuple(p+q*.30+n_*.05),.055,r,m['stahl'])
    K=Feld();T_mit(K,M,lambda f:(f.b((0,-.30,.30),(.30,.95,.55),(.26,0,0),.05,0,0,0)));T_.platte(T_.feld(K),.055,m['stahl'],m['gold'],.011,gf(T_.g,2),.04);kristall((0,-.40,.20),.045,.09,gl,e,(.5,0,0),6,.45);[horn_((0,-.18+.17*i,.36+.03*i),(0,-.12+.17*i,.50+.03*i),(0,-.02+.17*i,.60+.04*i),.055,e,m['stahl']) for i in range(3)]
    for k in(-1,1):kette3(r,[tuple(M@V((k*.20,-.62,-.05))),(k*.62,-2.2,2.45),(k*.62,-1.2,2.55),(k*.30,-.25,2.95)],m['stahl'],.05,.014)
    T_.sitz=(0,.28,2.72);T_.sicht=dict(ziel=(0,-.55,1.95),br=7.2);return T_
if __name__=='__main__':
    import time;t0=time.time();PR,W=int(sys.argv[1]),int(sys.argv[2]);T_=wolf3(.026 if W<700 else .022);print('gebaut',round(time.time()-t0),flush=True);(reiter_auf((0,.28,2.66),.80) if 'ohne' not in sys.argv else 0);buehne('#7ab0ff',k=1.7);foto('wolf3.png',T_.sicht['ziel'] if 'ohne' in sys.argv else (0,-.35,2.75),T_.sicht['br'] if 'ohne' in sys.argv else 7.3,PR,W,grund=(.34,.20,.11));print(round(time.time()-t0),'s')
