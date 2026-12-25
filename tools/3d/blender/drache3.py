# Feuer- und Eisdrache zum Reiten. python drache3.py feuer|eis <Proben> <Breite> [ohne]
import sys;from tierkit import *
def drache3(art='feuer',h=.028,dreh=.62):
    FE=art=='feuer';T_=Tier((-1.9,-6.0,-.05),(2.9,5.7,4.9 if FE else 6.4),h,12 if FE else 13);f,m=T_.f,T_.m;f_=f
    f.e((0,-.95,2.35),(.74,1.02,.95),k=.2,mir=0);f.k((0,-.4,2.35),(0,1.3,2.42),.66,.45,.3,0,0);f.e((0,1.62,2.38),(.52,.70,.58),k=.25,mir=0);f.k((0,-1.6,2.0),(0,-.5,1.55),.34,.28,.3,0,0);f.e((.60,-1.0,2.40),(.27,.50,.72),(-.15,0,0),k=.14);f.e((.45,-.35,3.02),(.26,.50,.30),k=.18);f.e((.52,1.58,1.95),(.30,.62,.78),(.25,0,0),k=.15);f.k((.30,-1.75,2.35),(.45,-.9,2.0),.16,.22,.12)
    HA=[(0,-1.45,2.75,.52),(0,-2.15,3.35,.40),(.05,-2.85,3.68,.325),(.16,-3.45,3.62,.29),(.28,-3.85,3.42,.28)] if FE else [(0,-1.40,2.75,.54),(0,-1.95,3.45,.42),(0,-2.25,4.15,.345),(.04,-2.55,4.72,.30),(.12,-2.95,4.95,.29)];f.kette(HA,.18,0);f.k((0,-1.7,3.05) if FE else (0,-1.5,3.2),(.05,-2.85,3.85) if FE else (0,-2.15,4.6),.20,.12,.15,0,0)
    B={'VL':[(.74,-1.05,2.05,.36),(1.02,-.55,1.38,.24),(.98,-1.28,.70,.165),(.98,-1.42,.24,.17)],'VR':[(-.74,-.90,2.05,.36),(-1.02,-.20,1.42,.24),(-.98,-.55,.72,.165),(-.98,-.62,.22,.17)],'HL':[(.58,1.45,1.95,.46),(.90,.85,1.28,.28),(.84,1.62,.74,.16),(.84,1.45,.22,.17)],'HR':[(-.58,1.65,1.95,.46),(-.90,1.45,1.22,.28),(-.84,2.35,.80,.16),(-.84,2.35,.24,.17)]};ZE=[]
    for n_,b in B.items():
        f.kette(b,.10,0);x,y,z,_=b[-1];s_=1 if x>0 else -1
        for i,(dx,dy,l) in enumerate(((-.34,-.55,.9),(-.08,-.72,1),(.20,-.62,1),(.40,-.22,.8))):dx*=s_;f.k((x,y-.04,.20),(x+dx*.55,y+dy*.55,.21),.125,.10,.05,0,0);f.k((x+dx*.55,y+dy*.55,.21),(x+dx,y+dy,.09),.09,.07,.03,0,0);f.e((x+dx*.55,y+dy*.55,.23),(.10,.11,.09),k=.03,mir=0);ZE.append(((x+dx,y+dy,.10),(dx,dy,0),.24*l))
        f.k((x,y,.2),(x+s_*.05,y+.30,.12),.10,.06,.05,0,0);ZE.append(((x+s_*.05,y+.30,.12),(s_*.05,1,0),.2))
        a,c=V(b[0][:3]),V(b[1][:3]);q=a.lerp(c,.55);f.e(tuple(q+V((s_*.08,.0,.0))),(.20,.27,.40),k=.12,mir=0);a,c=V(b[1][:3]),V(b[2][:3]);q=a.lerp(c,.3);f.e(tuple(q+V((s_*.03,.05,0))),(.15,.20,.30),k=.1,mir=0)
    SW=[(0,2.1,2.28,.44),(0,3.0,1.80,.32),(.22,3.95,1.22,.22),(.75,4.75,.80,.145),(1.55,5.15,.62,.085),(2.25,5.0,.85,.035)];f.kette(SW,.2,0)
    M=T_.kopfM=T(.36,-4.12,3.36,.16,0,dreh,1.12) if FE else T(.18,-3.26,4.93,.26,0,dreh+.05,1.12);kz=-.50
    def kopf(f):
        f.k((0,.42,-.02),(0,.05,.0),.30,.30,.2,0,0);f.e((0,.02,.02),(.33,.42,.27),k=.12,mir=0);f.k((0,-.25,.0),(0,-1.22,-.10),.255,.150,.12,0,0);f.b((0,-.70,.09),(.20,1.0,.12),(.10,0,0),.05,.10,0,0);f.e((.105,-1.22,.03),(.085,.12,.075),k=.05);f.k((.13,-.50,.20),(.34,.02,.27),.065,.10,.07);f.k((.25,-.42,-.09),(.33,.16,-.10),.09,.14,.08);f.k((.14,-.45,-.155),(.115,-1.15,-.20),.08,.065,.05);f.e((.245,-.33,.095),(.10,.10,.07),(.1,0,.45),.02,1);f.e((.115,-1.33,.055),(.03,.05,.028),(0,0,.4),.015,1);f.k((0,-1.0,.13),(0,-1.18,.10),.05,.05,.05,0,0)
        f.k((0,.02,-.26),(0,-1.08,kz-.09),.18,.09,.10,0,0);f.k((.21,.10,-.20),(.105,-.95,kz-.04),.11,.05,.08);f.k((0,.15,-.2),(0,.45,-.12),.24,.24,.2,0,0);f.b((0,-.95,-.335),(.36,1.20,.13),(.16,0,0),.02,.03,1,0)
    T_.mit(M,kopf);T_.fest(.5);X=T_.X;r=T_.r;kn=m['horn'] if FE else buckel(mat('#5f7f98',.05,.35,.3,8,.8,'#e8f8ff',.7,'#0a1a28',.14,coat=.3),26,.2);gl=leucht('#ff7a1a',2.6,'#ffe0a0') if FE else leucht('#58c8ff',2.6,'#e8fbff')
    ha=schuppenhaut('#ffffff','#0a0404' if FE else '#0a1c2c',8.5,.40 if FE else .30,.035,.2 if FE else .5,var=.32,glut='#ff4a08' if FE else None)
    c_r,c_s,c_b=(LF('#241a1a'),LF('#6a1e18'),LF('#8a5a3c')) if FE else (LF('#3a5a74'),LF('#7ea6bf'),LF('#d8ecf4'))
    def farbe(v):
        x,y,z=v.T;N=T_.grad(v);ob=np.clip(N[:,2]*.9+.25,0,1);ra=np.sin(y*2.1+np.sin(z*2+x)*1.2)*.5+.5;c=mischf(np.broadcast_to(c_s,v.shape),c_r,np.clip(ob*.85+ra*.35,0,1));u=np.clip(-N[:,2]*1.3-.05,0,1)*(z>1.0)+np.clip(-N[:,1]*1.2-.35,0,1)*(z>1.2)*(np.abs(x)<.6)*(y<-1);return mischf(c,c_b,np.clip(u,0,1)*.9)
    o=T_.netz(T_.g,ha,farbe)
    if FE:# Glut an Brust und Kehle
        me=o.data;v=np.empty(len(me.vertices)*3,'f');me.vertices.foreach_get('co',v);v=v.reshape(-1,3);a=me.color_attributes['col'];c=np.empty(len(v)*4,'f');a.data.foreach_get('color',c);c=c.reshape(-1,4);br=np.exp(-((v[:,0]/.55)**2+((v[:,1]+1.55)/.55)**2+((v[:,2]-2.05)/.75)**2))+.8*np.exp(-((v[:,0]-.0)/.35)**2-((v[:,1]+2.5)/.8)**2-((v[:,2]-2.95)/.4)**2);c[:,3]=np.clip(br*.8-.18,0,.6);a.data.foreach_set('color',c.ravel())
    # Rückenschilde
    sm=mat('#1a1212' if FE else '#5c7f98',.05,.42,.35,9,.8,'#7a5a50' if FE else '#eefaff',.6,'#050202' if FE else '#0a1c2c',.2,coat=.15 if FE else .5);lk=lambda P:T_.lok(P)
    def gr(P):
        x,y,z=P.T;N=T_.grad(P);q=lk(P);k=np.linalg.norm(q,axis=1)<1.5;mx=np.interp(y,[-3.6,-2.8,-1.5,3,4,5.2],[.16,.05,0,0,.25,1.3]);seit=np.abs(x-mx);a=np.where((seit<.34)&(N[:,2]>.55)&(z>1.0),np.interp(seit,[0,.34],[.21,.12]),0);a=np.where(y>2.4,a*np.interp(y,[2.4,5],[.9,.5]),a);return np.where(k&(q[:,1]<.25),0,a)*(np.abs(x)>.0)
    zg=lambda P:np.where((P[:,1]<-1.6)[:,None],np.stack([0*P[:,0],np.full(len(P),.8),np.full(len(P),-.6)],1),np.where((P[:,1]>3.6)[:,None],np.array((.7,.6,-.1)),np.array((0,1,-.25))));schilde(T_,gr,zg,sm,7,heb=.05,kiel=.12)
    # Bauchplatten
    pf=np.array([p[:3] for p in HA[::-1]]+[(0,-1.2,2.0),(0,-.5,1.6),(0,.3,1.6),(0,1.0,1.75),(0,1.6,1.75)]);Q=[];[Q.extend([pf[i]+(pf[i+1]-pf[i])*t for t in np.linspace(0,1,24)[:-1]]) for i in range(len(pf)-1)];Q=np.array(Q);sL=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];nah=(np.abs(T_.g)<.14)&(X[...,2]>1.0)&(np.abs(X[...,0])<1.0)&(X[...,1]<2.2);P=X[nah];d_,ii=cKDTree(Q).query(P);tg=nm(np.gradient(Q,axis=0))[ii];off=P-Q[ii];unt=np.stack([0*tg[:,0],-tg[:,2]*0,0*tg[:,0]],1);dn=np.cross(tg,np.array((1.,0,0)));dn=np.where((dn[:,2]>0)[:,None],-dn,dn);dn=np.where((P[:,1]<-1.5)[:,None]&(dn[:,1]>0)[:,None],-dn,dn);wi=(nm(off)*nm(dn)).sum(1);s_=np.mod(sL[ii]+.10*(1-wi)*0,.17)/.17;ho=.055*np.clip(1-s_,0,1)**.7*np.clip(s_*9,0,1);G=np.full(T_.g.shape,1.,'f');G[nah]=np.maximum(T_.g[nah]-ho-.004,.80-wi);bm=buckel(mat('#7a4a30' if FE else '#d4e8f0',0,.42,.3,7,.7,'#f0c8a0' if FE else '#ffffff',.65,'#1c0804' if FE else '#3a6078',.16,coat=.2),30,.12);T_.netz(np.maximum(G,-(T_.g+.05)),bm)
    # Kopf: Augen, Zähne, Hörner
    e=leer(M,r);lid_=buckel(mat('#2a1412' if FE else '#4a7088',0,.45,.4,20,.6,'#9a6a58' if FE else '#e0f4ff',.6,'#050201',.15,coat=.2),40,.3)
    for k in(-1,1):
        auge3(T_,M,(k*.232,-.296,.088),.074*1.12,'#ffb01c' if FE else '#8ce8ff','#6a1a02' if FE else '#0a4a70',1.8,(k*.65,-1,-.08),True,.50);rohr([(k*.150,-.440,.085),(k*.255,-.420,.150),(k*.345,-.250,.165)],.034,lid_,8,e,None,4,.7);rohr([(k*.165,-.430,.060),(k*.262,-.405,.028),(k*.345,-.250,.055)],.024,lid_,8,e,None,4,.7)
        H1=[(k*.20,.10,.20),(k*.36,.50,.42),(k*.46,1.02,.46),(k*.40,1.48,.74)];(hornr(H1,.115,kn,e,16) if FE else [hornr([(k*(.10+.10*j),.16-.05*j,.24-.08*j),(k*(.16+.17*j),.50-.03*j,.44-.13*j),(k*(.20+.24*j),.98-.16*j,.62-.24*j)],.075-.008*j,kn,e,12) for j in range(4)]);H2=[(k*.31,.12,.05),(k*.52,.42,.12),(k*.60,.80,.02)];(hornr(H2,.075,kn,e,10) if FE else 0);H3=[(k*.32,.10,-.16),(k*.50,.34,-.22),(k*.54,.62,-.38)];hornr(H3,.06,kn,e,8);[hornr([(k*(.09+.04*i),-.95+.25*i,kz-.06+.07*i),(k*(.12+.05*i),-.88+.25*i,kz-.16+.07*i),(k*(.13+.05*i),-.76+.25*i,kz-.25+.07*i)],.034,kn,e,3) for i in range(4)];[hornr([(k*(.15+.05*i),-.44+.16*i,.255+.02*i),(k*(.17+.055*i),-.40+.16*i,.33+.03*i),(k*(.18+.06*i),-.30+.16*i,.38+.045*i)],.034,kn,e,3) for i in range(3)]
        Z=[((k*(.095+.0*i),-1.22+.0*i,-.24),(k*.10,-1.27,-.46),.036),((k*.045,-1.30,-.235),(k*.045,-1.33,-.34),.022)]+[((k*(.115+.016*i),-1.08+.115*i,-.245+.012*i),(k*(.12+.017*i),-1.10+.115*i,-.245-(.17,.11,.15,.09,.12,.08,.07)[i]+.012*i),.027) for i in range(7)]+[((k*.075,-1.10,kz-.06),(k*.08,-1.14,kz+.13),.032)]+[((k*(.085+.017*i),-.96+.115*i,kz-.05+.045*i),(k*(.09+.018*i),-.98+.115*i,kz+(.09,.06,.10,.06,.08,.05)[i]+.045*i),.024) for i in range(6)];zaehne(e,Z,m['bein'])
    hornr([(0,-1.12,.13),(0,-1.10,.27),(0,-.98,.40)],.055,kn,e,4);rohr([(0,-.05,-.40),(0,-.55,kz-.02),(0,-.95,kz+.03),(0,-1.18,kz+.0)],lambda t:.095*(1-t)**.4+.012,mat('#7a2a34' if FE else '#4a5a8a',0,.35,.4,20,.2,'#e098a0',.5,'#1c0408',.1,coat=.6),12,e,None,6,.4);Netz().box((0,-.60,-.30),(.26,1.15,.05),T(rx=.16)).ob(mat('#4a1218' if FE else '#26305a',0,.35,.3,14,coat=.6),.02,2,True,e)
    if FE:nur(kugel((0,-.10,-.36),.10,leucht('#ff6a14',5,'#ffe0a0'),e,(1.2,1.4,.6),14));punktlicht(tuple(M@V((0,-.35,-.33))),16,'#ff6a1c',.08);punktlicht(tuple(M@V((0,-1.5,-.45))),22,'#ff6a1c',.15)
    [kralle3(T_,p,d,l,.058,kn) for p,d,l in ZE]
    # Rückenkamm
    RK=[(HA[i][0],HA[i][1],HA[i][2]+HA[i][3]) for i in range(4,0,-1)]
    if FE:
        for i,t in enumerate(np.linspace(0,1,13)):p=np.array(RK[0])*0;j=min(2,int(t*3));u=t*3-j;p=np.array(RK[j])*(1-u)+np.array(RK[j+1])*u;l=.24+.20*t;q=T_.auf([p+np.array((0,0,.05))],-.04)[0];hornr([tuple(q),tuple(q+np.array((0,.10,l*.6))),tuple(q+np.array((0,.34,l)))],.07+.02*t,kn,r,3)
    else:
        for i,t in enumerate(np.linspace(0,1,12)):j=min(2,int(t*3));u=t*3-j;p=np.array(RK[j])*(1-u)+np.array(RK[j+1])*u;q=T_.auf([p+np.array((0,0,.05))],-.05)[0];eis_kristalle(r,q,(0,.35,1),.34+.22*t,5,i)
    for i,t in enumerate(np.linspace(0,1,17)):
        p=[(0,1.35,2.95),(0,2.2,2.72),(0,3.0,2.13),(.22,3.95,1.45),(.75,4.75,.96),(1.45,5.12,.72)];j=min(4,int(t*5));u=t*5-j;q=T_.auf([np.array(p[j])*(1-u)+np.array(p[j+1])*u],-.03)[0];l=.46*(1-t)+.10;ri=nm(np.array(p[j+1])-np.array(p[j]))
        if FE:hornr([tuple(q),tuple(q+np.array((0,0,l*.6))+ri*.08),tuple(q+np.array((0,0,l*.85))+ri*l*.9)],.075*(1-t)+.03,kn,r,3)
        else:eis_kristalle(r,q,tuple(np.array((0,0,1))+ri*.5),l*1.15,4,40+i)
    # Schwanzspitze
    e_=np.array((2.22,5.0,.86));[hornr([tuple(e_-np.array((.1,0,.02))),tuple(e_+np.array((.16,-.06+.18*q,.16))),tuple(e_+np.array((.42,-.20+.42*q,.34+.1*abs(q))))],.06,kn,r,4) for q in(-1,0,1)]
    # Schwingen
    fh=flughaut('#6e2a1e','#2e100e',5.5,.45) if FE else flughaut('#6a9cb8','#2a4e6c',5.5,.35,.35)
    for k in(-1,1):
        q=lambda x,y,z:(k*x,y,z);A0,E,W_=q(.50,-.35,3.05),q(1.30,.45,3.75),q(1.95,-.35,5.05);F=[q(2.75,.85,7.6),q(4.35,1.75,6.45),q(4.65,2.95,4.55),q(3.35,3.45,2.85)]
        w=Feld();w.k(A0,E,.24,.15,.1,0,0);w.e(tuple(V(A0).lerp(V(E),.42)+V((0,-.03,.06))),(.16,.22,.17),k=.12,mir=0);w.k(E,W_,.14,.10,.06,0,0);w.e(tuple(V(E).lerp(V(W_),.3)),(.13,.13,.22),k=.1,mir=0);w.e(E,(.17,.17,.17),k=.05,mir=0);w.e(W_,(.14,.14,.14),k=.05,mir=0)
        for p in F:mi=V(W_).lerp(V(p),.42)+V((k*.10,.06,.22));w.k(W_,tuple(mi),.085,.058,.05,0,0);w.k(tuple(mi),p,.056,.016,.03,0,0);w.e(tuple(mi),(.075,.075,.075),k=.03,mir=0)
        lo=np.minimum.reduce([A0,E,W_]+F)-.35;hi=np.maximum.reduce([A0,E,W_]+F)+.35;w.netz(tuple(lo),tuple(hi),.03,ha,None,(lambda v:np.broadcast_to(c_r*1.6,v.shape)),r);o_=bpy.context.scene.collection.objects[-1];a_=o_.data.color_attributes['col'];c_=np.empty(len(o_.data.vertices)*4,'f');a_.data.foreach_get('color',c_);c_[3::4]=0;a_.data.foreach_set('color',c_)
        fluegelhaut(r,W_,F+[q(.60,1.75,2.75)],fh,(k*.16,.10,.14),.20,riss=.10,falten_=.045,seed=5+k);v2=[A0,q(.62,.6,2.95),q(.60,1.75,2.75)];fluegelhaut(r,E,[W_,q(1.9,1.4,4.0),q(.60,1.75,2.75),q(.55,.3,3.0)][2:],fh,(0,0,.05),.05,10,8)
        hornr([W_,tuple(V(W_)+V((-k*.05,-.28,.18))),tuple(V(W_)+V((-k*.12,-.42,.52)))],.085,kn,r,6);hornr([E,tuple(V(E)+V((k*.16,.20,-.02))),tuple(V(E)+V((k*.34,.34,.10)))],.08,kn,r,5)
    # Rüstzeug
    g3=gf(T_.g,4)-.10;sa=np.abs(X[...,1]-.42);T_.platte(np.maximum.reduce([sa-.62+.25*np.clip(2.5-X[...,2],0,1),1.75-X[...,2],np.abs(X[...,0])-1.05]),.08,m['led'],m['gold'],.013,g3,.05);T_.platte(np.maximum.reduce([sa-.40,2.62-X[...,2],np.abs(X[...,0])-.62]),.20,m['ledd'],m['gold'],.013,g3,.09)
    for y,q_ in((.03,.22),(.84,.27)):T_.platte(np.maximum.reduce([np.abs(X[...,1]-y)-.05,2.75-X[...,2],np.abs(X[...,0])-.36]),.20+q_,m['ledd'],m['stahl'],.011,g3,.32)
    K=Feld();T_mit(K,M,lambda f:(f.b((0,-.42,.32),(.34,1.25,.62),(.14,0,0),.05,0,0,0)));T_.platte(T_.feld(K),.052,m['stahl'],m['gold'],.012,gf(T_.g,1.8),.04);K=Feld();T_mit(K,M,lambda f:(f.b((0,-.40,.40),(.05,1.15,.62),(.14,0,0),.02,0,0,0)));T_.platte(T_.feld(K),.085,m['gold'],None,.01,gf(T_.g,1.8),.05)
    for i,(y,z,q) in enumerate(((-1.72,2.98,.10),(-2.05,3.25,.10)) if FE else ((-1.62,3.02,.10),(-1.84,3.32,.10))):n_=nm(np.array((0,-.7,.62)));u=(X-np.array((0,y,z)))@n_;T_.platte(np.maximum(np.abs(u)-.13,2.2-X[...,2]+.6*(X[...,1]+2.2)*0),.09+.02*i,m['stahl'] if i%2==0 else m['dunkel'],m['gold'],.012,gf(T_.g,3)-.02,.04)
    for k in(-1,1):kette3(r,[tuple(M@V((k*.24,-.72,-.12))),*([(k*.62+.12,-3.0,3.05),(k*.72,-1.9,2.75)] if FE else [(k*.46+.04,-2.75,4.15),(k*.66,-1.95,3.15)]),(k*.42,-.35,3.25)],m['stahl'],.065,.018);[T_.platte(np.maximum(T_.feld(T_.glied(b[1][:3],b[2][:3],.30,.86,.75)),-9),.05,m['stahl'],m['gold'],.012,None,.04) for n_,b in B.items() if n_[0]=='V' and (b[0][0]>0)==(k>0)]
    if not FE:# Eis: Kristalle an Schultern, Schwanzkeule, Eiszapfen an Kinn und Schwingen
        for k in(-1,1):
            for i,(x,y,z) in enumerate(((.95,-1.05,2.75),(.98,-.70,2.45),(.98,-1.35,2.35),(.90,1.45,2.35),(.92,1.8,2.0))):q=T_.auf([(k*x,y,z)],-.05)[0];eis_kristalle(r,q,(k*.9,.25,.75),.62-.05*i,6,100+i+(k>0)*9)
            for i in range(5):p=V(M@V((k*(.10+.03*i),-.98+.17*i,kz-.10+.05*i)));eis_kristalle(r,tuple(p),(0,.05,-1),.30-.03*i,2,140+i)
        eis_kristalle(r,(2.2,5.0,.85),(.6,-.3,.8),.95,16,160);[nur(kugel((U(-2.4,3.2),U(-4,4),U(.2,6)),U(.010,.024),leucht('#c8f0ff',1.6),r,n=6)) for _ in range(46)]
    T_.sitz=(0,.42,2.98);return T_
def eis_kristalle(par,p,richt,l,n,seed):
    rg=np.random.default_rng(seed);z=V(tuple(richt)).normalized();global _eis
    try:_eis.name
    except Exception:_eis=mat('#a8dcf4',0,.07,.12,5,.6,'#ffffff',.5,'#3a80b0',.06,coat=.6,trans=.45,ior=1.31)
    for i in range(n):
        d=(z+V(tuple(rg.normal(0,.30,3)))).normalized() if i else z;L=l*(1 if i==0 else rg.uniform(.35,.7));M=Matrix.Translation(V(tuple(p))+V(tuple(rg.normal(0,.05*l/.4,3)))*(i>0))@d.to_track_quat('Z','X').to_matrix().to_4x4();r_=L*.15;v=[(0,0,-.05)]+[(r_*cos(a)*rg.uniform(.8,1.1),r_*sin(a),L*.0) for a in np.arange(6)*pi/3]+[(r_*.8*cos(a),r_*.8*sin(a),L*rg.uniform(.55,.72)) for a in np.arange(6)*pi/3]+[(0,0,L)];Netz().add(v,[(0,1+(j+1)%6,1+j) for j in range(6)]+[(1+j,1+(j+1)%6,7+(j+1)%6,7+j) for j in range(6)]+[(7+j,7+(j+1)%6,13) for j in range(6)],(1,1,1),M).ob(_eis,.006,1,False,par)
if __name__=='__main__':
    import time;t0=time.time();art,PR,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T_=drache3(art,.034 if W<800 else .025);print('Tier',round(time.time()-t0),flush=True)
    if 'ohne' not in sys.argv:reiter_auf((0,.44,2.98),.80)
    print('gebaut',round(time.time()-t0),flush=True);buehne('#8aa8ff' if art=='feuer' else '#7ac0ff',gross=1.35,k=1.5,z=(0,0,2.4),kalt='#8aa0e0');foto(f'drache_{art}.png',*(((.45,.0,3.25 if art=='feuer' else 3.45),11.6) if 'kopf' not in sys.argv else ((.3,-3.6,3.5),4.2)),PR,W,richt=(9,-10,3.0),grund=(.16,.17,.34) if art=='feuer' else (.40,.26,.13));print(round(time.time()-t0),'s')
