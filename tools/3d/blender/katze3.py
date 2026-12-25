# Säbelzahntiger zum Reiten. python katze3.py <Proben> <Breite> [ohne] [kopf]
import sys;from tierkit import *
def katze3(h=.022,dreh=.55,art='tiger'):
    PA=art=='panther';T_=Tier((-1.35,-4.3,-.05),(1.5,3.9,3.9),h,63);f,m=T_.f,T_.m
    f.e((0,-.90,1.92),(.60,.92,.78),k=.2,mir=0);f.k((0,-.4,1.88),(0,1.15,1.95),.54,.43,.3,0,0);f.e((0,1.32,1.98),(.47,.62,.54),k=.25,mir=0);f.k((0,-1.0,2.52),(0,-.35,2.42),.26,.22,.25,0,0);f.e((.44,-1.0,2.0),(.24,.44,.66),(-.12,0,0),k=.12);f.e((.38,1.35,1.72),(.27,.52,.64),(.22,0,0),k=.14);f.k((0,-1.3,2.25),(0,-2.0,2.62),.54,.42,.3,0,0);f.e((0,.35,1.50),(.36,.9,.22),k=.25,mir=0)
    B={'VL':[(.54,-1.15,1.72,.34),(.56,-1.55,1.18,.24),(.55,-2.05,.70,.185),(.55,-2.22,.28,.17)],'VR':[(-.54,-.85,1.72,.34),(-.56,-.55,1.14,.24),(-.55,-.50,.58,.18),(-.55,-.58,.22,.17)],'HL':[(.44,1.30,1.55,.42),(.50,.78,1.05,.27),(.50,1.22,.60,.155),(.50,1.02,.20,.155)],'HR':[(-.44,1.50,1.55,.42),(-.50,1.52,1.02,.27),(-.50,2.25,.72,.155),(-.50,2.28,.24,.155)]};PF=[]
    for b in B.values():
        f.kette(b,.10,0);x,y,z,_=b[-1];PF.append((x,y-.16));f.e((x,y-.16,.15),(.25,.30,.155),k=.08,mir=0);[f.e((x+dx,y-.42+abs(dx)*.5,.11),(.085,.13,.10),k=.03,mir=0) for dx in(-.17,-.058,.058,.17)]
    f.e((.57,-1.62,1.42),(.16,.20,.32),(-.4,0,0),k=.08,mir=0);f.e((-.57,-.60,1.42),(.16,.20,.32),(.15,0,0),k=.08,mir=0)
    M=T_.kopfM=T(.10,-2.68,2.58,.06,0,dreh,(1.20,1.36,1.18))
    def kopf(f):
        f.k((0,.50,-.10),(0,.05,.0),.40,.36,.2,0,0);f.e((0,0,.03),(.39,.42,.35),k=.12,mir=0);f.k((0,-.22,.09),(0,-.60,.005),.165,.115,.1,0,0);f.e((.115,-.52,-.11),(.155,.20,.145),k=.06);f.e((.29,-.10,-.12),(.17,.27,.25),k=.1);f.k((.075,-.43,.165),(.30,-.24,.215),.055,.068,.06);f.k((.0,-.30,.22),(.0,.1,.33),.07,.10,.1,0,0);[f.k((.035,-.50-.05*i,.085-.012*i),(.10,-.47-.05*i,.055-.012*i),.018,.012,.02) for i in range(3)];f.b((0,-.695,.018),(.155,.07,.055),(-.25,0,0),.022,.03,0,0);f.e((0,-.705,-.03),(.045,.045,.045),k=.04,mir=0);f.e((.045,-.745,-.012),(.022,.04,.018),k=.01,op=1);f.k((0,-.74,-.03),(0,-.70,-.17),.007,.007,.01,1,0);f.e((.180,-.39,.090),(.095,.08,.062),(.1,0,.38),.02,1)
        f.k((0,.0,-.30),(0,-.44,-.60),.20,.12,.10,0,0);f.k((.16,.02,-.26),(.10,-.38,-.56),.12,.075,.08);f.e((0,-.50,-.62),(.11,.09,.08),k=.05,mir=0);f.b((0,-.42,-.36),(.33,.72,.16),(.50,0,0),.03,.04,1,0);f.e((.335,.16,.30),(.125,.07,.135),(-.55,.45,-.35),.05);f.e((.345,.105,.315),(.085,.055,.095),(-.55,.45,-.35),.02,1)
    T_.mit(M,kopf);SW=[(0,1.72,2.12,.17),(0,2.2,1.80,.14),(.12,2.75,1.15,.125),(.32,3.25,.85,.12),(.55,3.62,1.10,.11),(.58,3.70,1.45,.06)];f.kette(SW,.1,0);T_.fest(.6);X=T_.X;r=T_.r;gl=leucht('#6ac8ff',2.4,'#e0f8ff') if not PA else leucht('#9a4aff',2.6,'#ecd8ff');me_=m['gold'] if PA else m['rost'];P1,P2=m['dunkel'],m['stahl'];l_=lambda P:T_.lok(P);kn_=lambda q:(q[:,1]<.42)&(np.linalg.norm(q,axis=1)<.98)
    or_,ws,sw,du=(LF('#8e8a84'),LF('#d8d4cc'),LF('#070607'),LF('#5c5854')) if not PA else (LF('#101015'),LF('#17171d'),LF('#040406'),LF('#0a0a0e'))
    def muster(P):
        x,y,z=P.T;q=l_(P);hd=kn_(q);N=T_.grad(P);wx=np.sin(z*3.1+y*1.7)*.8+np.sin(x*5+z*1.3)*.35;st=np.sin(y*7.6+wx+np.abs(x)*1.2);b=st>np.interp(z,[1.2,1.7,2.3,2.7],[.82,.55,.35,.45]);be=np.sin(z*14+np.sin(y*4)*1.2+np.abs(x)*2)>.55;b=np.where(z<1.35,be&(z>.32),b);b=np.where(y>1.75,np.sin(np.linalg.norm(P-np.array((0,1.7,2.1)),axis=1)*10)>.35,b);b=b&~((y<-1.7)&(z<2.2))
        ax=np.abs(q[:,0]);hb=((q[:,2]>.10)&(np.sin(ax*25+q[:,1]*7)>.25)&(ax>.045)&(q[:,1]>-.42))|((ax>.22)&(np.sin(q[:,1]*15+q[:,2]*13)>.35)&(q[:,2]<.26)&(q[:,1]>-.36));b=np.where(hd,hb,b);he=np.where(hd,(q[:,2]<-.06)|((np.abs(ax-.18)<.09)&(q[:,2]>.10)&(q[:,2]<.24)&(q[:,1]<-.2))|((ax>.30)&(q[:,2]<.05)),((N[:,2]<-.35)&(z>.9))|((y<-1.3)&(z<2.0)&(np.abs(x)<.42))|(z<.24));return b,he
    def F(P,rg):b,he=muster(P);x,y,z=P.T;c=mischf(np.broadcast_to(or_,P.shape),du,np.clip((z-1.9)*.8,0,.55));c=np.where(he[:,None],ws,c);return np.where(b[:,None],sw,c)
    T_.netz(T_.g,mat('#ffffff',0,.7,.2,12,.0,None,.4,'#0a0402',.05),lambda v:F(v,None)*.45)
    def L(P):
        x,y,z=P.T;q=l_(P);a=np.full(len(P),.115);a=np.where((z<1.45)&(y>-.9)&(y<1.2),.17,a);a=np.where((y<-1.2)&(z<2.3)&(z>1.4),.21,a);a=np.where(z<1.2,.085,a);a=np.where(z<.4,.055,a);a=np.where(y>1.9,.11,a);hd=kn_(q);b=np.interp(q[:,1],[-.7,-.45,-.2,.1,.4],[.018,.035,.055,.10,.18]);b=np.where((np.abs(q[:,0])>.28)&(q[:,2]<.06)&(q[:,1]>-.22),.30,b);b=np.where((q[:,2]<-.55),.12,b);a=np.where(hd,b,a);nas=np.linalg.norm(q-np.array((0,-.71,.0)),axis=1)<.085;maul=(q[:,1]<-.05)&(np.abs(q[:,0])<.17)&(np.abs(q[:,2]+.34-.0*q[:,1])<.15)&(q[:,1]>-.75);au=np.linalg.norm(np.stack([np.abs(q[:,0])-.180,q[:,1]+.40,q[:,2]-.090],1),axis=1)<.088;return np.where(nas|maul|au,0,a)
    def R(P):
        x,y,z=P.T;q=l_(P);d=np.tile(np.array((0,1.,-.3)),(len(P),1));d=np.where((z<1.5)[:,None],np.stack([.1*np.sign(x),np.full(len(P),.3),np.full(len(P),-1.)],1),d);d=np.where(((y<-1.2)&(z<2.3)&(z>1.4))[:,None],np.array((0,.2,-1.)),d);d=np.where((z<.2)[:,None],np.array((0,-1,-.2)),d);k=np.stack([np.sign(q[:,0])*np.clip(np.abs(q[:,0])*2.2,0,1),np.full(len(P),.8),np.where(q[:,2]<.05,-.7,.25)],1);Rm=np.array(M.to_3x3());return np.where(kn_(q)[:,None],k@Rm.T,d)
    pelz(T_,190000,L,R,F,.0030,.30,26000,.30,.10,5,3,wirr=.09);pelz(T_,60000,lambda P:np.where(L(P)>.125,L(P)*1.15,0),R,F,.0028,.55,7000,.35,.14,6,4)
    e=leer(M,r);na=mat('#1a1112',0,.30,.5,40,.3,'#5a4448',.4,'#200804',.05,coat=.5);K=Feld();T_mit(K,M,lambda f:f.e((0,-.71,.0),(.10,.07,.062),k=0,mir=0));T_.netz(np.maximum(T_.g-.005,T_.feld(K)),na);lid=mat('#0b0808',0,.5,.2,12)
    for k in(-1,1):
        auge3(T_,M,(k*.168,-.352,.080),.058*1.22,'#8ad4ff' if not PA else '#a050ff','#0c3a60' if not PA else '#2a0a5a',.9 if not PA else 3.0,(k*.25,-1,-.04),True,ir=.62);rohr([(k*.080,-.445,.050),(k*.160,-.445,.122),(k*.275,-.340,.152)],.026,lid,7,e,None,4,.7);rohr([(k*.090,-.435,.062),(k*.170,-.440,.046),(k*.262,-.350,.118)],.014,lid,7,e,None,4,.7)
        P=[];rg=T_.rg
        for i in range(16):y0,z0=-.60+.05*(i%4),-.07-.035*(i//4);a=np.array((k*(.19+.012*(i%4)),y0,z0));d=np.array((k*(1.0),-.20+.12*(i%4),.10-.14*(i//4)+rg.normal(0,.05)));l=rg.uniform(.35,.55);t=np.linspace(0,1,8)[:,None];P.append(T_.welt(a+d*l*t+np.array((0,.06,-.10))*t**2*l))
        straehnen(np.array(P),.0036,haarmat('#e8e0d0' if not PA else '#3a3a44'),.1)
    fl_=mat('#4a141a',0,.35,.3,14,.3,'#d08088',.6,'#1c0406',.12,coat=.6);K=Feld();T_mit(K,M,lambda f:f.b((0,-.36,-.36),(.34,.80,.24),(.50,0,0),.03,0,0,0));T_.netz(np.maximum(T_.g-.004,T_.feld(K)),fl_);rohr([(0,-.02,-.36),(0,-.26,-.47),(0,-.44,-.50),(0,-.53,-.53)],lambda t:.105-.03*t,mat('#7a3038',0,.4,.4,26,.2,'#e8a0a8',.5,'#2a080c',.1,coat=.5),12,e,None,6,.4)
    Z=[];zl=1. if not PA else .5
    for k in(-1,1):hornr([(k*.105,-.60,-.18),(k*.118,-.64,-.18-.24*zl),(k*.125,-.63,-.18-.48*zl),(k*.125,-.56,-.18-.72*zl)],.050,m['bein'],e,6,.02,12,.004);Z+=[((k*.085,-.49,-.53),(k*.095,-.55,-.34),.030)]+[((k*x,-.665+.6*x*x,-.215),(k*x,-.675,-.27),.013) for x in(.018,.05)]+[((k*(.135+.012*i),-.46+.10*i,-.225-.0*i),(k*(.14+.012*i),-.46+.10*i,-.31-.02*(i==1)),.028) for i in range(3)]+[((k*(.115+.015*i),-.40+.10*i,-.515+.055*i),(k*(.12+.015*i),-.41+.10*i,-.44+.055*i),.024) for i in range(3)]
    zaehne(e,Z,m['bein'])
    for x,y in PF:[horn_((x+dx,y-.40+abs(dx)*.5,.12),(x+dx*1.05,y-.51+abs(dx)*.5,.12),(x+dx*1.08,y-.58+abs(dx)*.5,.02),.030,r,m['horn']) for dx in(-.17,-.058,.058,.17)]
    # Rüstung: Schulterplatten in Lamellen, Halsreif, Sattel
    g3=gf(T_.g,3.5)-.045;sa=np.abs(X[...,1]-.28)
    for i,(z0,d_) in enumerate(((1.62,.05),(1.92,.085),(2.22,.12))):
        for s in(-1,1):K=np.sqrt(((X[...,1]+.98)/.58)**2+((X[...,2]-z0)/.30)**2)-1;K=np.maximum(K*.4,-(X[...,0]*s-.22));T_.platte(K,d_,P1 if i%2==0 else P2,me_,.013,g3,.045)
    for s in(-1,1):K=np.sqrt(((X[...,1]-1.42)/.50)**2+((X[...,2]-1.92)/.34)**2)-1;T_.platte(np.maximum(K*.4,-(X[...,0]*s-.2)),.055,P1,me_,.013,g3,.045)
    T_.platte(np.maximum.reduce([sa-.60+.25*np.clip(2.1-X[...,2],0,1),1.42-X[...,2]]),.06,gewebe(mat('#3a1216' if not PA else '#1c0d2c',0,.9,.5,7,.5,'#7a4442' if not PA else '#6a4a90',.75,'#0a0203',.24),130,.4),m['gold'],.013,g3,.05);T_.platte(np.maximum(sa-.40,2.16-X[...,2]),.15,m['ledd'],m['gold'],.013,g3,.09)
    for y,q in((-.12,.15),(.68,.20)):T_.platte(np.maximum.reduce([np.abs(X[...,1]-y)-.05,2.3-X[...,2],np.abs(X[...,0])-.34]),.17+q,m['ledd'],m['gold'],.011,g3,.30)
    n_=np.array((0,-.70,.60));n_=nm(n_);u=(X-np.array((0,-1.62,2.42)))@n_;T_.platte(np.abs(u)-.13,.075,P1,me_,.013,g3,.045);T_.platte(np.abs(u-.02)-.03,.105,m['dunkel'],None,.01,g3,.05)
    for i in range(12):w=(i+.5)/12*2*pi;d=np.array((sin(w),cos(w)*.7,cos(w)*.72));p=T_.auf([np.array((0,-1.62,2.42))+d*.9],.08,g3)[0];q=nm(np.array((sin(w),cos(w)*.45,cos(w)*.8)));horn_(tuple(p-q*.02),tuple(p+q*.08),tuple(p+q*.17+n_*.03),.05,r,m['gold'])
    K=Feld();T_mit(K,M,lambda f:(f.b((0,-.16,.36),(.30,.62,.5),(.35,0,0),.05,0,0,0)));T_.platte(T_.feld(K),.045,P1,me_,.011,gf(T_.g,2),.04);kristall((0,-.32,.27),.04,.08,gl,e,(.5,0,0),6,.45)
    for n__,b in B.items():T_.platte(T_.glied(b[1][:3],b[2][:3],.35,.95,.7) if n__[0]=='V' else T_.glied(b[2][:3],b[3][:3],-.05,.6,.6),.045,P1,me_,.012,g3,.04)
    for k in(-1,1):kette3(r,[(k*.60,-1.45,2.05),(k*.80,-.9,1.55),(k*.70,-.15,1.80)],m['gold'],.05,.014)
    T_.sitz=(0,.26,2.48);return T_
if __name__=='__main__':
    import time;t0=time.time();PR,W=int(sys.argv[1]),int(sys.argv[2]);art='panther' if 'panther' in sys.argv else 'tiger';T_=katze3(.026 if W<800 else .02,art=art);print('Tier',round(time.time()-t0),flush=True)
    if 'ohne' not in sys.argv:reiter_auf(T_.sitz,.80)
    zi,br=((.05,-.25,2.55),7.2) if 'kopf' not in sys.argv else ((.1,-2.7,2.5),2.9)
    buehne('#90b4ff' if art=='tiger' else '#9a70ff',k=1.7 if art=='tiger' else 2.3,kalt='#90a0d0',warm='#ffecd8');foto(art+'.png',zi,br,PR,W,grund=(.16,.20,.27) if art=='tiger' else (.34,.14,.24));print(round(time.time()-t0),'s')
