# Begleiter, neue Fassung. python begleiter3.py <eule|drachenkind|fuchs|welpe> <Proben> <Breite>   Ausgabe b_<name>.png
import sys;from tierkit import *
def lidauge(T_,M,p,r_,iris,rand,es,gaze,lid,oben=.62,unten=.75,pup=.955,ir=.74,vor=(0,-1,0),sch=False):# Kulleraugen: Kugel plus Ober- und Unterlid als Kugelschalen
    c=M@V(p);G=(M.to_3x3()@V(gaze)).normalized();kugel(tuple(c),r_,augenmat(iris,rand,tuple(G),es,pup if not sch else .985,ir),T_.r,n=40);q=(M.to_3x3()@V(vor)).normalized()
    for s,w in((1,oben),(-1,unten)):
        R_=r_*1.075;B=q.to_track_quat('X','Z').to_matrix().to_4x4();n=28;v=[];nz=9
        for i in range(n+1):
            a=-1.35+2.7*i/n
            for j in range(nz+1):b=s*(w+(1.55-w)*j/nz)*1.0;v.append((R_*cos(a)*cos(b),R_*sin(a)*cos(b),R_*sin(b)))
        o=Netz().add(v,[(i*(nz+1)+j,i*(nz+1)+j+1,(i+1)*(nz+1)+j+1,(i+1)*(nz+1)+j) for i in range(n) for j in range(nz)]).ob(lid,0,2,True,T_.r,Matrix.Translation(c)@B);d=o.modifiers.new('d','SOLIDIFY');d.thickness=r_*.07;d.offset=0;y_=B.to_3x3()@V((0,1,0));o['lid']=[*c,*y_,float(s),float(w)]
    gz_=nur(kugel(tuple(c+(G+V((-.28,0,.38))).normalized()*r_*.99),r_*.13,leucht('#ffffff',2.2),T_.r,n=12));gz_['glanz']=[*c];return c
def buch(r,x,y,z,b,t,h,w,farbe,gold):
    e=leer(T(x,y,z,0,0,w),r);ld=buckel(mat(farbe,0,.45,.4,8,.12,'#a08060',.7,'#050201',.18),45,.3,d=.008);[Netz().box((0,0,q),(b,t,.045)).ob(ld,.014,2,True,e) for q in(.022,h-.022)];Netz().box((.03,0,h/2),(b-.12,t-.10,h-.09)).ob(mat('#cbb890',0,.9,.5,60,.2,None,.7,'#5a4020',.1),.01,1,True,e);rohr([(-b/2+.01,-t/2,h/2),(-b/2+.01,t/2,h/2)],h/2,ld,16,e,None,1,True,1.0);[torus(h/2+.006,.012,gold,e,T(-b/2+.01,y_,h/2,pi/2,0,0),24,6) for y_ in(-t*.32,-t*.12,t*.12,t*.32)];[platte2d([(-.10,-.10),(-.10,.10),(.10,.10)] if s>0 else [(-.10,.10),(.10,.10),(.10,-.10)],.012,gold,.004,e,T(s*(b/2-.09) if s>0 else 0,q*(t/2-.09),h+.002,-pi/2 if q<0 else pi/2,0,0)) for s in(1,) for q in(-1,1)];return e
def eule():
    T_=Tier((-1.15,-1.15,.45),(1.15,1.15,3.5),.018,101);f,m=T_.f,T_.m;z0=.62;f.e((0,.05,z0+.90),(.66,.60,.88),(.10,0,0),k=.2,mir=0);f.e((0,-.08,z0+1.80),(.68,.58,.52),k=.22,mir=0);f.e((.30,-.62,z0+1.83),(.27,.15,.29),k=.10,op=1);f.e((0,-.60,z0+1.70),(.07,.13,.22),k=.12,mir=0);T_.fest(.6);r=T_.r;Zk=z0+1.42
    c0,c1=federmat('#4a3420','#6a4c2e','#b89468','#3a281a'),federmat('#8a7354','#d8c8a4','#f0e4c8','#6a5438');hf=federmat('#c8b48c','#e8dcc0','#fff8e8','#a08a64');dk=federmat('#33231a','#4a3422','#8a6a48','#241812')
    T_.netz(T_.g,mat('#5a4630',0,.9,.3,10,.2,None,.5,'#1a1008',.15));ge=lambda P:np.hypot(np.abs(P[:,0])-.30,(P[:,2]-z0-1.83)*.94)<.29
    vorn=lambda P:(P[:,1]<-.12)&(np.abs(P[:,0])<.50)
    zug=lambda P:np.where((P[:,2]>Zk+.1)[:,None],np.stack([np.sign(P[:,0])*.35,np.full(len(P),1.),np.full(len(P),-.25)],1),np.stack([.1*np.sign(P[:,0]),np.full(len(P),.15),np.full(len(P),-1.)],1))
    ok=lambda P:~((P[:,1]<-.35)&(np.hypot(np.abs(P[:,0])-.30,(P[:,2]-z0-1.83)*.94)<.24))&(P[:,2]>z0+.12)
    gefieder(T_,lambda P:ok(P)*np.where(P[:,2]>Zk+.15,.17,.26)*(~vorn(P)|(P[:,2]>Zk+.05)),zug,c0,.62,.10,3);gefieder(T_,lambda P:ok(P)*vorn(P)*(P[:,2]<=Zk+.05)*.24,zug,c1,.66,.12,4)
    st_=lambda P:vorn(P)&ok(P)&(P[:,2]>z0+1.98);ke=lambda P:vorn(P)&(P[:,2]>Zk-.42)&(P[:,2]<z0+1.72)&(np.hypot(np.abs(P[:,0])-.30,(P[:,2]-z0-1.83)*.94)>.20)
    gefieder(T_,lambda P:st_(P)*.15,lambda P:np.stack([np.sign(P[:,0])*.35,np.full(len(P),.2),np.full(len(P),1.)],1),c0,.60,.42,31,ueber=.36);gefieder(T_,lambda P:ke(P)*.17,lambda P:np.stack([np.sign(P[:,0])*.25,np.zeros(len(P)),np.full(len(P),-1.)],1),hf,.66,.55,32,ueber=.36)
    lid=mat('#5a4228',0,.7,.3,20)
    for k in(-1,1):
        c=np.array((k*.30,-.575,z0+1.83));rg=np.random.default_rng(5+k)
        for R0,n,l,mt,yo in((.17,40,.20,hf,.0),(.20,34,.14,c1,-.02)):
            w=np.arange(n)*2*pi/n;d=np.stack([np.cos(w),np.full(n,-.10-.12*(R0>.18)),np.sin(w)],1);nah=(np.cos(w)*k<-.5);federn3(r,c+np.stack([np.cos(w)*R0,np.full(n,yo),np.sin(w)*R0],1),d,np.tile((0,-1.,0),(n,1)),l*np.where(nah,.72,1)*rg.uniform(.9,1.1,n),.030,mt,-.12,.2,.55,seed=6+k)
        lidauge(T_,Matrix.Identity(4),tuple(c+np.array((0,-.0,0))),.185,'#f09a14','#5a2402',.35,(k*-.02+.12,-1,-.02),lid,.62,.95,.90,.66,(k*.18,-1,0));P=np.array([(k*(.16+.06*i),-.60+.05*i,z0+2.10+.035*i) for i in range(6)]);federn3(r,P,np.array([(k*(.55+.10*i),-.05+.1*i,1.0-.13*i) for i in range(6)]),np.tile((0,-1.,.1),(6,1)),np.array((.26,.40,.48,.42,.32,.22)),.05,dk,-.10,.2,.5,seed=9)
        # angelegte Flügel
        for lage,(n,l0,l1,b,mt,o_) in enumerate(((9,.95,1.25,.12,dk,.02),(10,.62,.80,.105,c0,.055),(11,.38,.48,.09,c1,.085),(12,.24,.30,.075,c0,.11))):
            t=np.linspace(0,1,n);wi=-1.05+1.75*t;P=np.stack([k*(.70+o_)*np.cos(wi*.95),.02+(.62+o_)*np.sin(wi*.95),z0+1.30-.16*t+.03*lage],1);D=np.stack([k*(-.10+.10*(1-t)),.30+.10*t,np.full(n,-1.)],1);federn3(r,P,D,np.stack([k*np.cos(wi),np.sin(wi),np.full(n,.12)],1),l0+(l1-l0)*t,b,mt,.08,.2,.62,seed=20+lage)
        [hornr([(k*.22+dx,-.40,z0+.12),(k*.22+dx*1.3,-.60,z0+.10),(k*.22+dx*1.45,-.70,z0-.02)],.045,m['horn'],r,3,.03,9,.006) for dx in(-.10,0,.10)]
        torus(.215,.016,m['gold'],r,T(k*.30,-.80,z0+1.83,pi/2,0,0),44,9) if k>0 else 0
    rohr([(.51,-.80,z0+1.80),(.66,-.55,z0+1.45),(.70,-.20,z0+1.0),(.60,-.10,z0+.75)],.010,m['gold'],7,r)
    f2=Feld();f2.k((0,-.60,z0+1.78),(0,-.76,z0+1.62),.085,.055,.05,0,0);f2.k((0,-.76,z0+1.62),(0,-.74,z0+1.46),.055,.012,.04,0,0);f2.netz((-.2,-.95,z0+1.3),(.2,-.4,z0+2.0),.012,buckel(mat('#4a3a24',0,.35,.3,12,.6,'#c0a070',.6,'#0c0602',.15,coat=.3),30,.1),par=r)
    P=np.array([(x,.52,z0+.42) for x in np.linspace(-.24,.24,6)]);federn3(r,P,np.array([(x*1.2,.55,-1.) for x in np.linspace(-.24,.24,6)]),np.tile((0,1.,.4),(6,1)),.62,.10,dk,.05,.1,.7,seed=40)
    buch(r,.04,.05,0,1.85,1.35,.30,.12,'#5a141a',m['gold']);buch(r,-.05,.02,.30,1.60,1.20,.32,-.22,'#12384a',m['gold']);return T_,dict(ziel=(0,-.05,1.55),br=4.0),'#8ab0ff',(.20,.24,.30)
def drachenkind():
    T_=Tier((-1.5,-1.7,-.05),(1.5,1.4,3.4),.018,102);f,m=T_.f,T_.m;f.k((0,.15,1.05),(0,-.02,1.75),.56,.36,.3,0,0);f.k((0,-.02,1.75),(0,-.12,2.1),.34,.30,.2,0,0);f.k((.42,-.18,1.62),(.58,-.62,1.42),.14,.10,.1);f.e((.58,-.70,1.40),(.11,.12,.09),k=.05);[f.k((.58+dx,-.72,1.42),(.58+dx*1.4,-.86,1.36),.045,.032,.03) for dx in(-.07,0,.07)]
    M=T_.kopfM=T(0,-.22,2.52,.05,0,.20,1.0)
    def kopf(f):f.e((0,0,.02),(.60,.56,.50),k=.1,mir=0);f.e((0,-.44,-.16),(.40,.36,.24),k=.16,mir=0);f.e((.15,-.72,-.03),(.10,.09,.07),k=.07);f.e((.15,-.80,.0),(.03,.05,.03),k=.015,op=1);f.e((.31,-.42,.14),(.17,.14,.19),k=.05,op=1);f.k((.16,-.44,.36),(.46,-.24,.38),.065,.085,.09);f.b((0,-.62,-.245),(.9,.6,.018),(.10,0,0),.008,.018,1,0);f.e((.42,-.28,-.12),(.17,.20,.17),k=.12)
    T_.mit(M,kopf);T_.fest(.6);X=T_.X;r=T_.r;l_=lambda P:T_.lok(P);c0,c1,c2=LF('#16403c'),LF('#2f7a66'),LF('#d8b878')
    def farbe(v):N=T_.grad(v);q=l_(v);x,y,z=v.T;c=mischf(np.broadcast_to(c1,v.shape),c0,np.clip(N[:,2]*.8+.5*np.sin(z*8+np.abs(x)*5)-.1,0,1)*.9);b=(np.abs(x-.0)<.30-.10*np.clip(z-1.6,0,1))&(N[:,1]<-.35)&(z<2.1);u=(q[:,2]<-.24)&(q[:,1]<.2)&(np.linalg.norm(q,axis=1)<1);return mischf(c,c2,np.clip(b*1.+u*1.,0,1)*.95)
    T_.netz(T_.g,schuppenhaut('#ffffff','#06120e',15,.42,.014,.25,var=.28),farbe);kn=m['bein'];e=leer(M,r);lid=schuppenhaut('#2f7a66','#06120e',22,.45,.008,.2)
    lidm=mat('#24564a',0,.5,.4,24,.3,'#5aa890',.5,'#06120e',.15)
    for k in(-1,1):
        lidauge(T_,M,(k*.295,-.375,.13),.185,'#ffb422','#7a2c04',.55,(k*.10+.06,-1,.02),lidm,.72,.95,.90,.62,(k*.35,-1,.05));hornr([(k*.26,.18,.40),(k*.36,.42,.64),(k*.34,.66,.72)],.085,kn,e,7);hornr([(k*.46,.12,.20),(k*.62,.30,.28),(k*.68,.46,.24)],.05,kn,e,4);v=[(k*.52,.02,.02),(k*.92,.10,.30),(k*.98,.22,.08),(k*.82,.22,-.10),(k*.84,.26,-.28),(k*.54,.12,-.18)]
        fluegelhaut(r,M@V((k*.50,.04,-.04)),[M@V(p) for p in v[1:4]]+[M@V(v[4])],flughaut('#c8642c','#6a2410',7,.4),(k*.03,-.04,.02),.18,12,8,falten_=.012)
        for p in v[1:5]:hornr([tuple(V(v[0])),tuple(V(v[0]).lerp(V(p),.5)),tuple(p)],.026,lidm,e,1,.0,8,.005)
        zaehne(e,[((k*.17,-.735,-.235),(k*.18,-.745,-.325),.024),((k*.30,-.60,-.225),(k*.31,-.61,-.29),.018)],kn);[hornr([(k*.58+dx*1.4*k,-.86,1.36),(k*.58+dx*1.5*k,-.93,1.36),(k*.58+dx*1.5*k,-.97,1.31)],.022,kn,r,1,.0,8,.004) for dx in(-.07,0,.07)]
        q=lambda x,y,z:(k*x,y,z);W_=q(.95,.45,2.35);F=[q(1.02,.75,2.95),q(1.48,.85,2.62),q(1.50,.80,2.10),q(1.10,.62,1.70)];hornr([q(.35,.35,1.65),q(.70,.52,2.0),W_],.075,lidm,r,1,.0,10,.045);[hornr([W_,tuple(V(W_).lerp(V(p),.5)+V((0,.03,.05))),p],.040,lidm,r,1,.0,8,.008) for p in F];fluegelhaut(r,W_,F+[q(.38,.48,1.45)],flughaut('#c8642c','#6a2410',5,.45),(k*.04,.06,.04),.20,16,12,falten_=.02);hornr([W_,q(.93,.32,2.48),q(.90,.26,2.60)],.04,kn,r,2)
    [hornr([(0,.14+.20*i,.52-.10*i*i*.6),(0,.24+.20*i,.68-.10*i*i*.6),(0,.38+.2*i,.70-.12*i*i*.6)],.055,lidm if 0 else kn,e,2) for i in range(3)]
    # Ei: aufgebrochene Schale mit Sprenkeln, Schalenstück auf dem Kopf
    em=buckel(mat('#c8bca4',0,.45,.3,7,.4,'#fff8e8',.5,'#4a3a28',.14,coat=.15),60,.12,d=.006);n=em.node_tree;N_,L=n.nodes,n.links;b=N_['Principled BSDF'];alt=b.inputs['Base Color'].links[0].from_socket;tc=N_.new('ShaderNodeTexCoord');vo=N_.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=5.5;L.new(tc.outputs['Object'],vo.inputs['Vector']);mr=N_.new('ShaderNodeMapRange');L.new(vo.outputs['Distance'],mr.inputs[0]);[setattr(mr.inputs[i],'default_value',x) for i,x in((1,.20),(2,.27),(3,.85),(4,0))];mx=N_.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mr.outputs[0],mx.inputs[0]);L.new(alt,mx.inputs[6]);mx.inputs[7].default_value=(*lin('#3a5a50'),1);L.new(mx.outputs[2],b.inputs['Base Color'])
    def schale(M_,Rx,Rz,z0_,z1_,za,seed,zahl=11):# Eischale mit gezacktem Rand
        rg=np.random.default_rng(seed);nu=132;nv=26;kz=rg.uniform(.2,1,zahl*2+1);kz[::2]*=.25;v=[]
        for i in range(nu):
            w=i*2*pi/nu;u=i/nu*zahl*2;j=int(u);o=kz[j]*(1-(u-j))+kz[(j+1)%(zahl*2)]*(u-j)
            for j in range(nv+1):b_=z0_+(z1_+za*o-z0_)*j/nv;v.append((Rx*cos(b_)*cos(w),Rx*cos(b_)*sin(w),Rz*sin(b_)))
        o=Netz().add(v,[(i*(nv+1)+j,((i+1)%nu)*(nv+1)+j,((i+1)%nu)*(nv+1)+j+1,i*(nv+1)+j+1) for i in range(nu) for j in range(nv)]).ob(em,0,2,True,r,M_);d=o.modifiers.new('d','SOLIDIFY');d.thickness=.045;d.offset=-1;return o
    schale(T(0,.05,.98),.92,1.02,-1.45,.05,.32,3);schale(M@T(.10,.02,.36,.10,.24,.4),.47,.40,1.50,.42,-.42,5,9)
    for x,y,w,s_ in((1.05,-.85,.4,.30),(-1.05,-.95,1.8,.24),(1.25,.1,2.9,.2)):platte2d([(-.5*s_/.3*.3,-.1),(-.12,.16),(.05,.10),(.16,.14),(.14,-.12),(0,-.17)],.03,em,.008,r,T(x,y,.05,pi/2-.25,0,w,s_/.24))
    return T_,dict(ziel=(0,-.05,1.58),br=4.4),'#8ad0c0',(.24,.28,.18)
def hund(art):# Fuchs und Schattenwelpe teilen sich den Bau
    FU=art=='fuchs';T_=Tier((-1.5,-1.75,-.05),(1.5,1.9,3.5),.018,103);f,m=T_.f,T_.m
    f.k((0,.42,.62),(0,-.16,1.40),.50,.36,.3,0,0);f.e((.36,.40,.42),(.27,.50,.40),k=.14);f.k((.20,-.34,1.20),(.22,-.52,.20),.175,.115,.12);f.e((.22,-.62,.11),(.15,.21,.115),k=.06);f.e((.46,-.16,.10),(.14,.30,.105),k=.07);f.e((0,-.22,1.12),(.32,.26,.40),k=.15,mir=0);f.k((0,-.14,1.45),(0,-.26,1.85),.32,.30,.2,0,0)
    M=T_.kopfM=T(0,-.36,2.18,.06,.10 if FU else -.14,.24,1.0 if FU else 1.06);hs=.86 if FU else 1.
    def kopf(f):
        f.e((0,0,.0),(.50,.46,.42),k=.12,mir=0);f.e((.30,-.10,-.14),(.22,.26,.20),k=.12);f.k((0,-.34,-.13),(0,-.78 if FU else -.70,-.20),.20 if FU else .235,.085 if FU else .13,.14,0,0);f.k((0,-.28,-.25),(0,-.64,-.30),.14,.06,.07,0,0);f.e((.235,-.37,.06),(.13,.10,.12),k=.04,op=1);f.k((.12,-.42,.20),(.32,-.30,.24),.05,.06,.07)
        if FU:f.k((.27,.10,.30),(.40,.12,.92),.19,.02,.09);f.e((.335,-.03,.56),(.10,.09,.28),(.05,.20,.15),.02,1)
        else:f.k((.29,.10,.28),(.47,.08,.70),.18,.03,.09);f.e((.375,-.02,.46),(.095,.09,.20),(.05,.35,.15),.02,1)
    T_.mit(M,kopf);SW=[(0,.85,.45,.18),(.42,1.35,.42,.30),(.95,1.20,.62,.36),(1.05,.75,1.0,.32),(.92,.52,1.45,.10)] if FU else [(0,.85,.5,.16),(.30,1.25,.55,.21),(.62,1.30,.85,.22),(.72,1.15,1.2,.07)];f.kette(SW,.12,0);T_.fest(.6);X=T_.X;r=T_.r;l_=lambda P:T_.lok(P);hd=lambda q:(q[:,1]<.34)&(np.linalg.norm(q*np.array((1,.8,1)),axis=1)<.95)
    if FU:a0,a1,a2,a3=LF('#a8521c'),LF('#6a2c10'),LF('#efe6d6'),LF('#15100e')
    else:a0,a1,a2,a3=LF('#16151d'),LF('#07070a'),LF('#3a3948'),LF('#050507')
    sp=np.array(SW[-1][:3]);sm=np.array(SW[-2][:3])
    def farbe(P,rg):
        x,y,z=P.T;q=l_(P);h=hd(q);N=T_.grad(P);c=mischf(np.broadcast_to(a0,P.shape),a1,np.clip((N[:,2]*.6+.2),0,1)*.7);br=(N[:,1]<-.15)&(np.abs(x)<.34)&(z>.55)&(z<1.95);kh=h&((q[:,2]<-.20)|((np.abs(q[:,0])>.24)&(q[:,1]<-.02)&(q[:,2]<.03)));c=np.where((br|kh)[:,None],a2,c);so=((z<.62)&(y<-.05)&(np.abs(x)<.45)&(y<-.25))|((z<.22)&(y<.1));c=np.where((so&(z<.55))[:,None],a3,c);oh=h&(q[:,2]>.50);c=mischf(c,a3,oh*np.clip((q[:,2]-.5)*4,0,1));ds=np.linalg.norm(P-sp,axis=1);return np.where((ds<.46)[:,None],a2 if FU else a2*1.3,c)
    T_.netz(T_.g,mat('#ffffff',0,.8,.2,10,0,None,.4,'#000000',.05),lambda v:farbe(v,None)*.4)
    def L(P):
        x,y,z=P.T;q=l_(P);h=hd(q);a=np.full(len(P),.20);a=np.where((z<.75)&(y<-.2),.075,a);a=np.where((np.abs(x)<.40)&(y<0)&(z>.75)&(z<1.9),.30,a);ts=np.minimum(np.linalg.norm(P-sm,axis=1),np.linalg.norm(P-np.array(SW[-3][:3]),axis=1));a=np.where((ts<.52)|(np.linalg.norm(P-sp,axis=1)<.35),.38 if FU else .32,a);b=np.interp(q[:,1],[-.8,-.5,-.3,0,.3],[.022,.04,.07,.13,.20]);b=np.where((np.abs(q[:,0])>.34)&(q[:,2]<.05)&(q[:,1]>-.25),.26,b);b=np.where(q[:,2]>.36,.07,b);a=np.where(h,b,a);au=np.linalg.norm(np.stack([np.abs(q[:,0])-.235,q[:,1]+.37,q[:,2]-.06],1),axis=1)<.125;na=np.linalg.norm(q-np.array((0,-.86 if FU else -.80,-.17)),axis=1)<.085;return np.where(au|na,0,a)
    def R(P):
        x,y,z=P.T;q=l_(P);d=np.stack([.2*np.sign(x),np.full(len(P),.25),np.full(len(P),-1.)],1);S_=kurve([p[:3] for p in SW],60);i=cKDTree(S_).query(P);tg=nm(np.gradient(S_,axis=0))[i[1]];d=np.where((i[0]<.45)[:,None],tg,d);k=np.stack([np.sign(q[:,0])*np.clip(np.abs(q[:,0])*2.4,0,1),np.full(len(P),.75),np.where(q[:,2]<.05,-.55,.3)],1);k=np.where((q[:,2]>.38)[:,None],np.array((0,.15,1.)),k);return np.where(hd(q)[:,None],k@np.array(M.to_3x3()).T,d)
    pelz(T_,120000,lambda P:L(P)*.65,R,lambda P,rg:farbe(P,rg)*.7,.0026,.35,16000,.30,.10,5,3);pelz(T_,110000,L,R,farbe,.0025,.66,7500,.40,.14,7,4)
    e=leer(M,r);lid=mat('#7a3a14' if FU else '#08080b',0,.5,.2,20);[lidauge(T_,M,(k*.222,-.330,.055),.128 if FU else .138,'#d88a1c' if FU else '#a050ff','#5a2804' if FU else '#2a0a5a',.35 if FU else 2.2,(k*.12+.05,-1,.0),lid,.62 if FU else .70,.90,.90,.60,(k*.35,-1,.02)) for k in(-1,1)];kugel((0,-.86 if FU else -.80,-.165),.075 if FU else .09,mat('#0b090a',0,.25,.4,40,coat=.7),e,(1.15,.8,.85),24);rohr([(0,-.80 if FU else -.74,-.22),(0,-.78 if FU else -.72,-.29)],.008,mat('#050404',0,.5),6,e,None,1)
    P=[];rg=T_.rg
    for k in(-1,1):
        for i in range(9):a=np.array((k*.10,-.66,-.20-.02*(i//3)));d=np.array((k*1.,-.15+.15*(i%3),.06-.12*(i//3)));l=rg.uniform(.32,.5);t=np.linspace(0,1,7)[:,None];P.append(T_.welt(a+d*l*t+np.array((0,.05,-.08))*t**2*l))
    straehnen(np.array(P),.0024,haarmat('#e8e0d0' if FU else '#3a3a48'),.1)
    for k in(-1,1):[hornr([(k*.22+dx,-.76,.09),(k*.22+dx,-.84,.08),(k*.22+dx,-.88,.03)],.020,m['horn'],r,1,0,7,.003) for dx in(-.075,0,.075)]
    if FU:# Halstuch mit Anhänger
        tu=gewebe(mat('#1c3a4a',0,.85,.4,8,.5,'#6aa0b8',.6,'#040a0e',.18),150,.35);g3=gf(T_.g,3);n_=nm(np.array((0,-.45,1.)));u=(X-np.array((0,-.20,1.62)))@n_;T_.platte(np.maximum(np.abs(u)-.085-.02*np.sin(X[...,0]*17),np.linalg.norm(X[...,:2]-np.array((0,-.2)),axis=-1)-.62),.13,tu,m['gold'],.010,g3,.06);nq,nx=16,19;Q=[(x*(.46*(1-q)**.8+.02),-1.0,1.62-.62*q+.10*x*x*(1-q)) for q in np.linspace(0,1,nq) for x in np.linspace(-1,1,nx)];Q=T_.auf(Q,.165,g3).reshape(nq,nx,3);xx,qq=np.meshgrid(np.linspace(-1,1,nx),np.linspace(0,1,nq));Q[...,1]-=.030*np.sin(xx*7+qq*2)*(1-qq*.5)+.02*np.sin(qq*9)*(1-np.abs(xx));p=Q[4,nx//2];o=bahn(Q,tu);rohr([tuple(q) for q in np.vstack([Q[:,0],Q[::-1,-1]])],.011,m['gold'],7,r,None,2);verdicken(o,.018);torus(.075,.014,m['gold'],r,T(p[0],p[1]-.045,p[2],pi/2,0,0),28,8);kristall((p[0],p[1]-.03,p[2]),.05,.10,leucht('#58c4ff',2.0,'#e0f8ff'),r,(pi/2+.2,0,0),6,.4)
        return T_,dict(ziel=(.10,.0,1.55),br=4.3),'#ffb890',(.22,.24,.30)
    ha=m['ledd'];g3=gf(T_.g,3);n_=nm(np.array((0,-.45,1.)));u=(X-np.array((0,-.20,1.60)))@n_;T_.platte(np.maximum(np.abs(u)-.055,np.linalg.norm(X[...,:2]-np.array((0,-.2)),axis=-1)-.62),.13,ha,m['stahl'],.010,g3,.05)
    for i in range(11):w=(i-5)*.42;d=np.array((sin(w),-cos(w),-.35*cos(w)));p=T_.auf([np.array((0,-.2,1.6))+d*.7],.15,g3)[0];hornr([tuple(p-d*.02),tuple(p+d*.05),tuple(p+d*.11)],.032,m['stahl'],r,1,0,9,.004)
    T_.nebel=[(.0,.35,1.15,.16,.60),(.72,1.15,1.15,.10,.60),(-.30,.1,1.45,.10,.55),(.30,.1,1.5,.10,.55),(0,.1,2.6,.10,.5)];return T_,dict(ziel=(.05,.0,1.62),br=4.3),'#9a6aff',(.36,.16,.26)
fuchs=lambda:hund('fuchs')
welpe=lambda:hund('welpe')
if __name__=='__main__':
    import time;t0=time.time();w,PR,W=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);T_,s_,akz,gr=globals()[w]();print(w,round(time.time()-t0),flush=True);buehne(akz,gross=.62,k=1.25 if w!='welpe' else 2.0,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd');foto(f'b_{w}.png',s_['ziel'],s_['br'],PR,W,richt=(4.5,-10,2.4),grund=gr)
    if hasattr(T_,'nebel'):import feuer as FE;geisternebel(f'b_{w}.png',s_['ziel'],s_['br'],(4.5,-10,2.4),70,T_.nebel,FE.VIOLETT,h=.035,n=70,dichte=2.6,st=.75,funken=.2,auf=2.0)
    print(round(time.time()-t0),'s')
