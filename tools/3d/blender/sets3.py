# Skin-Sets auf demselben Körper: samurai, pirat, aegypten. python figprobe.py <name> <Proben> <Höhe>
from figA import *
def rahmen(f):
    k,X=f.m.kopf,f.X;O=np.array(k['spine02']);ax=nm(np.array(k['spine01'])-np.array(k['spine05']));vorn=nm(f.m.R['spine02']@np.array((0,-1,0)));vorn=nm(vorn-ax*(vorn@ax));seit=np.cross(ax,vorn);f.b=(O,ax,vorn,seit);return O,ax,vorn,seit,(X-O)@ax,(X-O)@seit,(X-O)@vorn
def koord(f):# Gitterpunkte in Kopfkoordinaten der Ruhelage
    A=f.m.M['head'];P=f.X.reshape(-1,3);lo=(P/MH.SK+np.array((0,0,f.m.z0))-A[:3,3])@A[:3,:3]-np.array((0,0,f.top-11.10));return [lo[:,i].reshape(f.X.shape[:3]) for i in range(3)]
kw_=lambda f,P:[tuple(p) for p in f.ruhe(np.array(P,float)+np.array((0,0,f.top-11.10)))]
achs=lambda p,z,x=None:(lambda M:M)(Matrix(np.vstack([np.stack([nm(np.cross(np.cross(z,x if x is not None else (0,0,1.)),z)) if x is not None else nm(np.cross((0,0,1.),z)+1e-6),nm(np.cross(z,nm(np.cross(np.cross(z,x if x is not None else (0,0,1.)),z)) if x is not None else nm(np.cross((0,0,1.),z)+1e-6))),nm(np.array(z,float)),p],1),[0,0,0,1]]).tolist()))
def lamellen(par,M,b,rh,n,mp,ms,mk,wei=0.,bogen=.0):# Lamellenfläche: hängt in -z, Breite in x, außen = -y ; Lack, Schnüre, Kante
    for i in range(n):
        bb=b*(1+wei*i);z=-rh*i;ny=11;xs=np.linspace(-bb,bb,ny);by=lambda x:bogen*(x/bb)**2;v=[]
        for x in xs:
            for y,zz in((0,.02),(-.030,.0),(-.034,-rh*1.02),(-.004,-rh*1.05)):v.append((x,by(x)+y-.010*(n-i)*0-.012*(i%1),z+zz))
        Netz().add(v,[(j*4+a,j*4+(a+1)%4,(j+1)*4+(a+1)%4,(j+1)*4+a) for j in range(ny-1) for a in range(4)]+[(3,2,1,0),((ny-1)*4,(ny-1)*4+1,(ny-1)*4+2,(ny-1)*4+3)]).ob(mp,.004,2,True,par,M);S_=Netz();m_=max(4,int(bb*2/.052))
        for x in np.linspace(-bb*.94,bb*.94,m_):S_.box((x,by(x)-.040,z-rh*.42),(.020,.012,rh*.72),M)
        S_.ob(ms,.003,1,True,par)
        if i==n-1 or i==0:rohr([tuple(M@V((x,by(x)-.036,z-rh*1.0 if i else z+.0))) for x in xs],.012,mk,6,par,None,2)
def strahl(f,C,D,d,g,weit=1.1,n=150):# von der Achse nach außen, wo das Feld g die Höhe d erreicht
    C,D=np.asarray(C,float),np.asarray(D,float);R=np.linspace(.02,weit,n);v=f.an((C[:,None]+D[:,None]*R[None,:,None]).reshape(-1,3),g).reshape(len(C),n);o=v>d;i=np.where(o.any(1),o.argmax(1),n-1);i=np.maximum(i,1);a=np.arange(len(C));q=np.clip((d-v[a,i-1])/(v[a,i]-v[a,i-1]+1e-9),0,1);return C+D*(R[i-1]+(R[i]-R[i-1])*q)[:,None],(R[i-1]+(R[i]-R[i-1])*q)
def reif(f,a,b,t0,t1,d,m,kante=None,g=None,n=72,x=None,winkel=None,kr=.009,dick=.045,weit=1.1,glatt=2.,form=None):# sauberes Band um Achse a-b zwischen t0 und t1, Höhe d
    g=f.gs if g is None else g;a,b=np.array(a,float),np.array(b,float);z=nm(b-a);x=nm(np.cross(np.cross(z,x if x is not None else (0,-1,.01)),z));y=np.cross(z,x);zu=winkel is None;A=np.linspace(-pi,pi,n,endpoint=False) if zu else np.linspace(*winkel,n);D=x*np.cos(A)[:,None]+y*np.sin(A)[:,None];L=[]
    for t in np.linspace(t0,t1,4):
        C=np.tile(a+(b-a)*t,(n,1))
        if form:C=C+form(A)[:,None]*z
        _,r=strahl(f,C,D,d,g,weit);r=gaussian_filter(r,glatt,mode='wrap' if zu else 'nearest');L.append(C+D*r[:,None])
    P=[L[0]-D*dick]+L+[L[-1]-D*dick];v=np.array(P).transpose(1,0,2).reshape(-1,3);q=len(P);m_=n if zu else n-1;F=[(i*q+j,((i+1)%n)*q+j,((i+1)%n)*q+(j+1)%q,i*q+(j+1)%q) for i in range(m_) for j in range(q)];Netz().add([tuple(p) for p in v],F).ob(m,.004,2,True,f.r)
    if kante:[rohr([tuple(p) for p in (np.vstack([K,K[:1]]) if zu else K)],kr,kante,7,f.r,None,1,not zu) for K in(L[0]+D*.002,L[-1]+D*.002)]
    return np.array(L),D
def kragen(f,kn,ax,vorn,r0,laenge,d,g=None,n=72,ds=.02,runter=.35):# Bahnen vom Hals aus über Schulter und Brust: [Winkel][Schritt]
    g=f.gs if g is None else g;y=np.cross(ax,vorn);A=np.linspace(-pi,pi,n,endpoint=False);D=vorn*np.cos(A)[:,None]+y*np.sin(A)[:,None];p,_=strahl(f,np.tile(kn,(n,1)),D,d,g);P=[p];di=nm(D-ax*runter);G=lambda p:nm(np.stack([f.an(p+np.eye(3)[i]*.02,g)-f.an(p-np.eye(3)[i]*.02,g) for i in range(3)],1))
    for _ in range(int(laenge/ds)):N=G(p);di=nm(di-N*(di*N).sum(1)[:,None]);q=f.auf(p+di*ds,d,g);di=nm(nm(q-p)*.8+di*.2);p=q;p=np.stack([gaussian_filter(p[:,i],.7,mode='wrap') for i in range(3)],1);P.append(p)
    P=np.array(P).transpose(1,0,2);return P,np.array([G(P[:,j]) for j in range(P.shape[1])]).transpose(1,0,2)
def samurai(h=.022):
    S(41);HA={'spine05':(4,0,16),'spine04':(5,0,6),'spine03':(4,0,5),'spine02':(4,0,5),'neck01':(-2,0,-14),'head':(-2,0,-24),'upperleg01.L':(-26,-12,26),'lowerleg01.L':(30,0,0),'upperleg01.R':(6,14,-26),'lowerleg01.R':(16,0,0),'foot.L':('welt',(0,0,30)),'foot.R':('welt',(0,0,-46)),'upperarm01.R':(-34,-26,14),'lowerarm01.R':(-40,10,20),'upperarm01.L':(16,34,8),'lowerarm01.L':(-44,16,-14),**faust('R',(66,92,62)),**faust('L',(66,92,62))}
    HA=MH.fuss_boden(C_REG,HA,'L');zi=(-.30,-.62,.95);HA=MH.griff_richten(C_REG,HA,'R',zi);HA=MH.griff_richten(C_REG,HA,'L',(.25,-.9,.10))
    f=koerper(C_REG,HA,'#bf8f74','#955248',h);kopf_b_haar(f,'c');k,X,r=f.m.kopf,f.X,f.r;Z=X[...,2];O,ax,vorn,seit,u,w,t=rahmen(f);gs,gg=f.gs,f.gg;f.akz='#ff8a8a';f.licht=1.5
    la=buckel(mat('#15131a',.15,.20,.12,7,.9,'#8a86a0',.55,'#020203',.14,coat=.8),9,.05);ro=buckel(mat('#5a0e12',.1,.22,.12,7,.9,'#e06a5a',.55,'#0c0102',.16,coat=.8),9,.05);sn=gewebe(mat('#8a1218',0,.7,.3,12,.3,'#ff8a80',.5,'#1a0204',.14,sheen=.3),220,.4);sd=gewebe(mat('#1a2a4a',0,.75,.3,12,.3,'#8aa0d8',.5,'#02040a',.14),220,.4);go=mat('#a87a2c',.95,.28,.18,10,.75,'#ffe4a8',.75,'#1c0e02',.12);st=gewebe(mat('#1a1a24',0,.9,.3,8,.35,'#6a6a84',.6,'#030306',.18),150,.35);led=buckel(mat('#1c1412',0,.55,.4,10,.6,'#6a564c',.7,'#040201',.16),55,.3,d=.008);bl=mat('#b8bcc8',.97,.14,.05,8,.5,'#ffffff',.5,'#181a22',.06);gl=leucht('#ff3a4a',2.4,'#ffd0d0');f.gl=gl;lei_=gewebe(mat('#c8beac',0,.85,.3,9,.3,'#fff8e8',.5,'#3a3020',.12),170,.3);ro_=gewebe(mat('#6a1218',0,.8,.3,9,.3,'#ff8a7a',.5,'#140203',.14,sheen=.2),170,.3)
    fa=falten(X,[((.35,.1,1),.25,.3,0),((-.4,.25,1),.36,.35,.4),((1,.3,.35),.5,.3,.2)],.030);kop=(X-np.array(k['neck01']))@ax-.0+.5*np.clip((X-np.array(k['neck01']))@vorn,0,.3);hand=lambda s:(lambda wr,el:np.where(np.linalg.norm(X-(wr+nm(wr-el)*.35),axis=-1)<.55,(X-wr)@nm(wr-el),-1))(np.array(k['wrist.'+s]),np.array(k['lowerarm01.'+s]))
    fa=fa*np.clip((k['spine05'][2]+.25-Z)*4,.25,1)
    # Hakama-Hose (weit), Ärmel
    dk=np.minimum.reduce([np.linalg.norm(X-np.array(k['lowerleg01.'+s]),axis=-1) for s in'LR']);weit=.045+.10*np.clip((k['spine05'][2]-.1-Z)*1.6,0,1)*np.clip((Z-k['lowerleg01.L'][2]+.35)*3,0,1);f.netz(np.maximum.reduce([gf(gg,1.5)-weit-fa*1.3,kop,hand('L'),hand('R'),-(Z-.40)]),st)
    # Do (Brustpanzer) aus Lamellenreihen, unten Schürzen
    gb=gf(f.g,4.5);arml=np.minimum.reduce([np.linalg.norm(X-(np.array(k['upperarm01.'+s])+np.array((0,0,-.04))),axis=-1) for s in'LR']);aus=np.maximum(.27-arml,np.abs(w)-.75)
    for i in range(8):z0=-.58+.135*i;f.platte(np.maximum.reduce([z0-u,u-z0-.128,aus,u-.52+.42*np.clip(.30-np.abs(w),0,.3)*(t>0)]),.10+.008*(i%2),la if i<5 else ro,go if i in(0,7) else None,.010,gb,.05,.012)
    f.platte(np.maximum.reduce([.44-u,u-.60+.10*np.clip(.22-np.abs(w),0,.22)*4*.5,np.abs(w)-.36,-t]),.10,la,go,.010,gb,.05,.012)
    gk_=np.maximum(gb,(X-np.array(k['neck01']))@ax+.02)
    for o in(-1,1):C0=O+seit*o*.35+ax*.10;L_,D_=reif(f,C0-seit*.075,C0+seit*.075,0,1,.115,la,go,gk_,60,vorn,(-.35,-pi+.35),.010,.05,1.2,3);[f.linie([O+seit*o*(.35+q)+ax*.50+vorn*.5,O+seit*o*(.35+q)+ax*.40+vorn*.5],.17,.014,sn,1.,gb) for q in(-.04,0,.04)]
    kn=np.array(k['neck01'])
    for r_,lw,mm,hh in((.0,.040,lei_,.055),(.055,.046,ro_,.062)):
        for o in(-1,1):Pk=[kn-vorn*(.30+r_)+ax*.05,kn+seit*o*(.26+r_)-vorn*.12+ax*.02,kn+seit*o*(.25+r_)+vorn*.14-ax*.10,O+seit*o*(.12+r_*.8)+ax*.60+vorn*.5,O-seit*o*.05+ax*(.44-r_)+vorn*.5];f.linie(kurve_(Pk,16),hh+(.006 if o>0 else 0),lw,mm,.45)
    P=[];ph=np.linspace(-1.5,1.5,30)
    for i in range(6):
        z0=-.50+.135*i;Q=f.auf([O+ax*(z0+.055)+(vorn*cos(p)+seit*sin(p))*.55 for p in ph],.125,gb);q2=f.auf([O+ax*(z0-.045)+(vorn*cos(p)+seit*sin(p))*.55 for p in ph],.125,gb);[rohr([tuple(a),tuple(b)],.013,sn,5,r,None,1,True,.5) for a,b in zip(Q,q2)]
    p=f.auf([O+ax*.18+vorn*.7],.125,gb)[0];e=leer(achs(p,vorn),r);torus(.13,.020,go,e,T(0,0,.01),40,8);drehk([(1e-4,.03),(.115,.02),(.12,-.02)],ro,40,.0,e);[platte2d([(0,-.02),(-.045,.05),(0,.095),(.045,.05)],.02,go,.004,e,T(0,0,.03,-pi/2,0,0)@T(0,0,0,0,a,0)) for a in np.arange(5)*2*pi/5]
    # Schürzen (Kusazuri)
    bz=np.array(k['spine05']);uz=-.60
    for a in(-.55,.55,-1.65,1.65,-2.65,2.65):
        d=vorn*cos(a)+seit*sin(a);p=f.auf([O+ax*uz+d*.42],.13,gs)[0];d=nm(d*np.array((1,1,0)));au=nm(d+np.array((0,0,.35 if abs(a)<1 else .20)));z_=nm(np.array((0,0,1.))-au*au[2]);x_=np.cross(-au,z_);M=Matrix(np.vstack([np.stack([x_,-au,z_,p],1),[0,0,0,1]]).tolist());lamellen(r,M,.20,.125,5,la,sn,go,.05,-.0+.05)
    # Obi, Schwertscheiden
    f.platte(np.maximum(np.abs(u+.62)-.075,np.abs(w)-.8),.15,sd,go,.010,gs,.06);p=f.auf([O+ax*-.62+seit*.5+vorn*.1],.22,gs)[0]
    for j,(L_,q) in enumerate(((1.9,0),(1.25,.09))):d=nm(np.array(-vorn*.92-ax*.32+seit*.20));e=leer(Matrix.Translation(V(tuple(p+np.array((0,0,q))-d*.45)))@V(tuple(d)).to_track_quat('Z','X').to_matrix().to_4x4(),r);rohr([(0,0,0),(.03,0,L_*.5),(.12,0,L_)],.040,la if j==0 else ro,14,e,None,8,True,.65);[torus(.043,.010,go,e,T(.03*(z/L_)**2*4*.25+.0,0,z,s=(1,.7,1)),18,7) for z in(.03,.30,.55)]
    # Sode: Schulterplatten
    for s,o in(('L',1),('R',-1)):
        sh,el=np.array(k['upperarm01.'+s]),np.array(k['lowerarm01.'+s]);d=nm(el-sh);au=nm(np.array((o*1.,-.35,.35))-d*(np.array((o*1.,-.35,.35))@d));z_=nm(-d-au*(-d@au));x_=np.cross(-au,z_);p=sh+au*.215+z_*.19;M=Matrix(np.vstack([np.stack([x_,-au,z_,p],1),[0,0,0,1]]).tolist());lamellen(r,M,.27,.115,6,la,sn if s=='L' else sn,go,.02,.07);Netz().box((0,-.01,.05),(.56,.06,.09),M).ob(ro,.014,2,True,r);rohr([tuple(M@V((x,-.02,.10))) for x in(-.27,0,.27)],.014,go,7,r)
        wr=np.array(k['wrist.'+s]);f.platte(f.glied(el,wr,.10,.95,.42),.045,led,None,.008,gs);[f.platte(np.maximum(f.feld(f.glied(el,wr,.18,.90,.42)),np.abs((X-(el+wr)/2)@nm(np.cross(wr-el,au))-q)-.030),.066,la,go,.008,gs,.04) for q in(-.10,0,.10)];handschuh(f,s,led,None,go);kugel(tuple(el+nm(nm(el-sh)-nm(wr-el))*.09),.12,la,r,n=24)
        # Haidate, Suneate
        hu,kn,an=[np.array(k[b_+'.'+s]) for b_ in('upperleg01','lowerleg01','foot')];vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));vo=nm(f.m.R['upperleg01.'+s]@np.array((0,-1,0)));d=nm(kn-hu);z_=-d;x_=nm(np.cross(-vo,z_));vo=np.cross(z_,x_)*-1 if 0 else vo;p=hu+(kn-hu)*.42+vo*.36;M=Matrix(np.vstack([np.stack([x_,-vo,z_,p],1),[0,0,0,1]]).tolist());lamellen(r,M,.19,.10,4,ro,sd,go,.0,.07)
        hint=-((X-(kn+an)/2)@vr+.03);f.platte(np.maximum(f.feld(f.glied(kn,an,.10,.90,.7)),hint),.10,la,go,.010,gf(f.g,3),.045);[f.platte(np.maximum.reduce([f.feld(f.glied(kn,an,.14,.86,.7)),hint,np.abs((X-kn)@nm(np.cross(an-kn,vr))-q)-.012]),.118,go,None,.008,gf(f.g,3),.03) for q in(-.09,.09)];schuh(f,s,led,mat('#0c0a0a',0,.8,.2),go,.0,.62);[f.platte(f.feld(f.glied(kn,an,t0,t0+.05,.7)),.125,sn,None,.01,gf(f.g,3),.03) for t0 in(.22,.72)]
    # Kabuto: Helm mit Rippen, Nackenschutz, Mondsichel
    lx,ly,lz=koord(f);an_=np.arctan2(lx,-(ly+.60));dh=np.sqrt((lx/1.0)**2+((ly+.55)/1.30)**2+((lz-10.10)/1.24)**2)-1;rip=.012*np.clip(np.cos(an_*16),0,1)**4;st0=10.42-.18*np.clip(np.abs(lx),0,1)+.0*ly;ra=np.where(ly<-.6,10.50-.10*np.abs(lx),10.30-.35*np.clip(ly+.6,0,2));f.netz(np.maximum(np.abs(dh*.24-rip)-.018,(ra-lz)*MH.SK),la);f.netz(np.maximum(np.abs(dh*.24-.01)-.030,np.abs(lz-ra)*MH.SK-.016),go);f.netz(np.maximum(np.sqrt(lx**2+(ly+.55)**2)*MH.SK-.055,np.abs((lz-11.36)*MH.SK)-.03),go)
    v=[];n=40
    for i,a in enumerate(np.linspace(-2.2,2.2,n)):
        for j in range(9):q=j/8;R_=1.02+.62*q;v.append((sin(a)*R_*.98,-.55+cos(a)*R_*1.18*1.0+.05,10.28-.30*cos(a)*0-1.05*q-.10*(1-abs(a)/2.2)+.06*(j%2)))
    P=f.ruhe(np.array(v)+np.array((0,0,f.top-11.10)));o=Netz().add([tuple(p) for p in P],[(i*9+j,i*9+j+1,(i+1)*9+j+1,(i+1)*9+j) for i in range(n-1) for j in range(8)]).ob(la,0,2,True,r);q=o.modifiers.new('d','SOLIDIFY');q.thickness=.022;P=P.reshape(n,9,3);[rohr([tuple(p) for p in P[:,j]],.013,sn if j<8 else go,6,r,None,2) for j in(2,4,6,8)];[rohr([tuple(p) for p in P[i]],.013,go,6,r,None,2) for i in(0,-1)]
    # Schirm und Sichel
    v=[];n=24
    for a in np.linspace(-1.15,1.15,n):
        for q in(0,.5,1):v.append((sin(a)*(1.0+.10*q),-.60-cos(a)*(1.28+.42*q),10.50-.10*abs(sin(a))-.20*q))
    P=f.ruhe(np.array(v)+np.array((0,0,f.top-11.10)));o=Netz().add([tuple(p) for p in P],[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(n-1) for j in range(2)]).ob(ro,0,2,True,r);q=o.modifiers.new('d','SOLIDIFY');q.thickness=.022;rohr([tuple(p) for p in P.reshape(n,3,3)[:,2]],.014,go,7,r,None,2)
    S_=[];m_=30;c0=(0,-2.06,11.20)
    for i in range(m_):a=-2.35+4.7*i/(m_-1);q=1-(abs(a)/2.35)**2;S_.append((a,.30*q+.02))
    v=[];
    for a,b in S_:
        for R_ in(1.05,1.05-b*1.0):
            for y in(0,.09):v.append((sin(a)*R_,c0[1]+y+.12*(1-cos(a)),c0[2]+.42-cos(a)*R_*.95))
    P=f.ruhe(np.array(v)+np.array((0,0,f.top-11.10)));Netz().add([tuple(p) for p in P],[q for i in range(m_-1) for q in((i*4,i*4+2,i*4+6,i*4+4),(i*4+1,i*4+5,i*4+7,i*4+3),(i*4,i*4+4,i*4+5,i*4+1),(i*4+2,i*4+3,i*4+7,i*4+6))]).ob(go,.006,2,True,r);torus(.05,.012,go,r,Matrix.Translation(V(kw_(f,[(0,-1.98,10.85)])[0])),18,7)
    [rohr(kw_(f,[(o*.86,-.75,10.2),(o*.80,-.95,9.4),(o*.45,-1.30,8.72),(0,-1.40,8.62)]),.014,sn,7,r) for o in(-1,1)]
    # Katana
    c,a,_=f.m.griff('R');cl,al,_=f.m.griff('L');e=leer(Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4(),r);L=2.15;v=[];n=26
    for i in range(n+1):q=i/n;z=.16+L*q;cx=.16*q*q;b_=.050*(1-.18*q)*(1 if q<.95 else (1-q)/.05);v+=[(cx-b_,0,z+.0),(cx+b_*.15,-.014*(b_/.05),z),(cx+b_*.62,0,z),(cx+b_*.15,.014*(b_/.05),z)]
    Netz().add(v,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)]).ob(bl,0,2,False,e);drehk([(1e-4,.10),(.105,.105),(.11,.125),(.105,.145),(1e-4,.15)],go,28,.004,e);rohr([(0,0,.10),(0,0,-.42)],.036,sn,12,e,None,1,True,1.);[platte2d([(0,-.028),(-.022,0),(0,.028),(.022,0)],.082,go,.003,e,T(0,0,z)) for z in np.arange(-.36,.09,.075)];drehk([(1e-4,-.46),(.042,-.45),(.044,-.40)],go,16,.004,e);nur(rohr([(.0+.16*q*q-.052*(1-.18*q),0,.16+L*q) for q in np.linspace(0,.94,20)],.004,gl,5,e,None,2));f.flamme=[]
    # Rückenbanner
    p=np.array(k['spine01'])-vorn*.42;to=p+np.array((.10,.25,2.75));rohr([tuple(p-np.array((0,0,.9))),tuple(p),tuple(to)],.026,la,10,r,None,3);rohr([tuple(to+np.array((-.03,0,-.03))),tuple(to+np.array((.78,.14,-.03)))],.020,la,9,r,None,1);nz,nx=34,14;q=np.linspace(0,1,nx);P=np.array([[tuple(to+np.array((.02+.74*x,.14*x+.05*sin(i*.35+x*3)*(i/nz)+.10*(i/nz)**2,-.05-1.75*i/(nz-1)))) for x in q] for i in range(nz)]);o=bahn(P,gewebe(mat('#7a1016',0,.8,.3,6,.3,'#ff8a7a',.5,'#140203',.16,sheen=.2),140,.3));verdicken(o,.014);c=P[11:17,5:9].reshape(-1,3).mean(0)+np.array((-.02,-.035,0));e=leer(Matrix.Translation(V(tuple(c)))@T(0,0,0,0,0,.18),r);torus(.21,.024,go,e,T(0,0,0,pi/2,0,0),44,6);platte2d([(.13*cos(a),.13*sin(a)) for a in np.linspace(.9,5.4,18)]+[(.055+.085*cos(a),.085*sin(a)) for a in np.linspace(5.0,1.3,14)],.012,go,.002,e);return f
def pirat_extra(f):
    k,X,r=f.m.kopf,f.X,f.r;O,ax,vorn,seit,gs,gg,g=f.basis;Z=X[...,2];s_=f.stoffe;go=s_['stahl'];u,w,t=(X-O)@ax,(X-O)@seit,(X-O)@vorn;f.akz='#7ad0d0';f.licht=1.5;f.flamme=[];led=s_['led'];hemd=gewebe(mat('#b8ac94',0,.9,.3,9,.3,'#fff8e8',.5,'#3a3020',.12),150,.3);rt=gewebe(mat('#8a2a1c',0,.82,.3,8,.4,'#e88a6a',.6,'#180502',.16),140,.3);st=mat('#a8acb8',.96,.18,.08,8,.7,'#ffffff',.6,'#14161e',.08);hz=mat('#4a2814',0,.5,.5,6,.6,'#b07a48',.6,'#0c0401',.2);ei=buckel(mat('#3a3a42',.95,.35,.2,8,.9,'#c8c8d8',.7,'#060608',.12),14,.1);spitz=mat('#e8dcc0',0,.8,.2);filz=buckel(mat('#1c1816',0,.85,.5,8,.4,'#6a5e54',.6,'#040302',.16),60,.4,d=.008)
    # Hemd mit Rüschen
    fa=falten(X,[((.2,.1,1),.20,.3,0),((1,.2,.2),.16,.3,.4)],.020);kop=(X-np.array(k['neck01']))@ax+.02+.5*np.clip((X-np.array(k['neck01']))@vorn,0,.3);f.netz(np.maximum.reduce([gf(gg,1.6)-.050-fa,kop-.04,np.abs(w)-.20-.16*np.clip(u-.1,0,1),-t,-(u+.55)]),hemd)
    for i in range(5):# Jabot: gefaltete Tuchlagen
        q=f.auf([O+ax*(.44-.125*i)+vorn*.6],.085,gs)[0];br=.150-.012*i;nx,nz=73,12;xs=np.linspace(-1,1,nx);Q=np.zeros((nz,nx,3))
        for j in range(nz):y=j/(nz-1);fw=np.sin(xs*9.5+i*1.9)+.25*np.sin(xs*17+i);Q[j]=q+seit*(xs*br*(.55+.62*y**.8)+.010*np.cos(xs*9.5+i*1.9)*y)[:,None]+vorn*((.004+.024*y)*fw+.050*y**.7+.015-.05*xs**2)[:,None]-ax*(.175*y+.010*fw*y-.035*y*xs**2)[:,None]
        verdicken(bahn(Q,hemd),.008);rohr([tuple(p) for p in Q[-1]],.006,spitz,5,r,None,1)
    kugel(tuple(f.auf([O+ax*.46+vorn*.6],.12,gs)[0]),.045,s_['stahl'],r,n=20);nur(kugel(tuple(f.auf([O+ax*.46+vorn*.6],.150,gs)[0]),.028,leucht('#38e0c0',2.2),r,n=14))
    # Schärpe, Gürtel, Pistolen
    fs=falten(X,[((.12,.0,1),.075,.25,.2)],.022);f.platte(np.maximum(np.abs(u+.56+.10*w)-.115,np.abs(w)-.8),.10,rt,None,.01,gs-fs,.07);f.platte(np.maximum(np.abs(u+.52-.05*w)-.042,np.abs(w)-.8),.155,led,go,.008,gs,.04);p=f.auf([O-ax*.52+vorn*.6],.17,gs)[0];e=leer(Matrix.Translation(V(tuple(p)))@V(tuple(vorn)).to_track_quat('Z','X').to_matrix().to_4x4(),r);torus(.085,.018,go,e,T(0,0,0,s=(1,.8,1)),26,8)
    q0=f.auf([O-ax*.60-seit*.36+vorn*.2],.13,gs)[0];o=bahn(np.array([[tuple(q0+np.array((-.03+.13*x*(1-.2*j/20),-.05*sin(j*.3)-.03+.02*sin(x*6+j*.4),-.95*j/20))) for x in np.linspace(-1,1,12)] for j in range(21)]),rt);verdicken(o,.018)
    n_=nm(ax*.80+seit*.62);C0=O+ax*.02;reif(f,C0-n_*.045,C0+n_*.045,0,1,.135,led,go,gs,90,vorn,None,.009,.03,3.)
    def pistole(M):
        e=leer(M,r);rohr([(0,0,-.05),(0,0,.42)],.030,ei,14,e,None,1);torus(.032,.009,go,e,T(0,0,.41),18,7);torus(.032,.008,go,e,T(0,0,.20),18,7);rohr([(0,.03,.22),(0,.035,-.05),(0,.06,-.16),(0,.16,-.30)],lambda t:.036+.012*t,hz,12,e,None,6);kugel((0,.175,-.325),.052,go,e,n=16);torus(.045,.007,go,e,T(0,.085,-.05,0,pi/2,0),18,6);hornr([(0,-.03,-.03),(0,-.075,-.07),(0,-.06,-.12)],.018,ei,e,1,0,8,.006)
    for j,(a,b_) in enumerate(((.10,.10),(-.10,-.02))):q=f.auf([O+ax*(-.10-.16*j)+vorn*.6+n_*0+seit*(.17-.20*j)*1],.15,gs)[0];z=nm(-ax*.55-seit*.62*1+vorn*.02);x=nm(np.cross(vorn,z));pistole(Matrix(np.vstack([np.stack([vorn*1.,-x if 0 else x,z,q-z*.10],1),[0,0,0,1]]).tolist())@T(0,0,0,0,0,0))
    # Ärmelaufschläge
    for s in'LR':el,wr=np.array(k['lowerarm01.'+s]),np.array(k['wrist.'+s]);reif(f,el,wr,.56,.92,.140,s_['futter'],go,gf(gs,2),weit=.42,kr=.011,form=lambda A:.03*np.cos(A));f.platte(f.glied(el,wr,.88,1.02,.42),.085,hemd,None,.01,gs-falten(X,[((1,.3,.1),.06,.2,0),((.1,1,.2),.07,.2,.3)],.02),.05);handschuh(f,s,led,None,go);[kugel(tuple(f.auf([wr*.75+el*.25+nm(np.cross(wr-el,(0,0,1)))*q],.15,gs)[0]),.022,go,r,n=12) for q in(-.3,.3)]
    for s in'LR':
        kn_,an=np.array(k['lowerleg01.'+s]),np.array(k['foot.'+s]);schuh(f,s,led,mat('#0c0806',0,.8,.2),go,.0,.80);f.platte(f.feld(f.glied(kn_,an,.10,.32,.8)),.105,led,go,.010,gf(gs,2),.05);[f.platte(f.feld(f.glied(kn_,an,t0,t0+.05,.7)),.062,hz,None,.01,gs,.03) for t0 in(.88,)]
    # Knöpfe am Mantel
    for sg in(-1,1):
        for u_ in np.linspace(-.40,.22,6):kugel(tuple(f.auf([O+ax*u_+seit*sg*(.23+.18*max(0,u_+.1))+vorn*.6],.10,gs)[0]),.024,go,r,n=12)
    # Kopftuch, Dreispitz mit Feder, Ohrring
    import sets3 as Q
    lx,ly,lz=koord(f);dh=np.sqrt((lx/.93)**2+((ly+.60)/1.24)**2+((lz-10.10)/1.14)**2)-1;ra=10.48-.10*np.abs(lx)-.20*np.clip(ly+.6,-1,2);f.netz(np.maximum(np.abs(dh*.24-.006*np.sin(lz*22+lx*3))-.014,(ra-.16-lz)*MH.SK),rt)
    dk=np.sqrt((lx/1.0)**2+((ly+.58)/1.27)**2+((lz-10.42)/1.12)**2)-1;f.netz(np.maximum(np.abs(dk*.24)-.020,(10.62-.06*np.abs(ly+.6)-lz)*MH.SK),filz);v=[];n=72
    for i in range(n+1):
        a=2*pi*i/n;hoch=.5+.5*cos(3*(a-pi));hoch=1-abs(sin(1.5*(a)))**1.4 if 0 else (.5+.5*cos(3*a+pi))
        for q in np.linspace(0,1,7):
            R_=1.0+(1.05-.42*hoch)*q;zz=10.66+(.08*q+(1.02*hoch+.10)*q**1.6);v.append((sin(a)*R_*.98,-.58-cos(a)*R_*1.18,zz))
    P=f.ruhe(np.array(v)+np.array((0,0,f.top-11.10)));o=Netz().add([tuple(p) for p in P],[(i*7+j,i*7+j+1,(i+1)*7+j+1,(i+1)*7+j) for i in range(n) for j in range(6)]).ob(filz,0,2,True,r);q=o.modifiers.new('d','SOLIDIFY');q.thickness=.022;P=P.reshape(n+1,7,3);rohr([tuple(p) for p in P[:,-1]],.017,go,7,r,None,2)
    t_=open('/dev/null');from tierkit import federmat,federn3
    B=f.ruhe(np.array([(.95,-.35,11.05),(1.0,-.25,11.05),(.92,-.15,11.0)])+np.array((0,0,f.top-11.10)));federn3(r,B,np.array([(.55,.75,.62),(.45,.95,.40),(.65,.60,.85)]),np.tile((.3,-.6,.8),(3,1)),np.array((.95,.80,.75)),.10,federmat('#7a1a14','#c8482a','#f0a070'),.45,.2,.55,14,9,5)
    c=kw_(f,[(0,-1.95,11.45)])[0];e=leer(Matrix.Translation(V(c)),r);sk=Feld();sk.e((0,0,.02),(.085,.07,.090),k=.03,mir=0);sk.k((0,-.02,-.05),(0,-.04,-.10),.052,.036,.03,0,0);sk.e((.033,-.065,.012),(.024,.03,.026),k=.01,op=1);sk.netz((-.15,-.15,-.17),(.15,.15,.15),.0075,go,par=e);[rohr([(-o*.13,-.01,-.12),(o*.13,-.01,.0-.02)],.014,go,7,e,None,1) for o in(-1,1)]
    p=kw_(f,[(.90,-.55,9.55)])[0];torus(.045,.009,go,r,Matrix.Translation(V(p))@T(0,0,0,0,pi/2,0),20,7)
    # Säbel rechts, Pistole links
    c,a,n__=f.m.griff('R');e=leer(Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4(),r);L=1.65;v=[];n=24
    for i in range(n+1):q=i/n;z=.10+L*q;cx=.30*q**1.8-.02;b_=(.055+.022*sin(q*pi))*(1 if q<.9 else math.sqrt(max(0,(1-q)/.1)));v+=[(cx-b_,0,z+.10*q*q),(cx,-.015,z),(cx+b_*.7,0,z-.03*q),(cx,.015,z)]
    Netz().add(v,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)]).ob(st,0,2,False,e);rohr([(0,0,.10),(0,0,-.20)],.034,hz,12,e,None,1);drehk([(1e-4,.05),(.12,.07),(.15,.11),(.14,.12),(.10,.085),(1e-4,.08)],go,30,.0,e);rohr([(-.12,0,.08),(-.20,0,-.02),(-.14,0,-.18),(0,0,-.24)],lambda t:.020+.012*sin(t*pi),go,10,e,None,8,True,.55);kugel((0,0,-.235),.045,go,e,n=16)
    c,a,n__=f.m.griff('L');z=nm(np.cross(a,n__))*1.;z=z if z@np.array((.6,-1,0))>0 else -z;pistole(Matrix(np.vstack([np.stack([nm(np.cross(-a,z)),-a if 0 else -a,z,c+a*.02+z*.10],1),[0,0,0,1]]).tolist()))
pirat=lambda h=.022:figur_b(h,'pirat')
def aegypten(h=.022):
    S(61);HA={'spine05':(0,-3,3),'spine04':(-2,3,3),'spine03':(-2,3,4),'spine02':(-2,2,4),'neck01':(4,-3,-8),'head':(4,-2,-18),'upperleg01.L':(-8,-12,16),'lowerleg01.L':(8,0,0),'upperleg01.R':(1,4,-8),'lowerleg01.R':(1,0,0),'foot.L':('welt',(0,0,24)),'foot.R':('welt',(0,0,-14)),'upperarm01.L':(4,30,12),'lowerarm01.L':(-30,14,0),'upperarm01.R':(-22,-6,-12),'lowerarm01.R':(-46,6,10),**faust('R',(62,88,60)),**faust('L',(66,92,62))}
    HA=MH.fuss_boden(C_REG,HA,'L');HA=MH.griff_richten(C_REG,HA,'R',(-.05,-.05,1));HA=MH.griff_richten(C_REG,HA,'L',(.35,-.8,.45))
    f=koerper(C_REG,HA,'#a06c4a','#7a4034',h);kopf_b_haar(f,'c');k,X,r=f.m.kopf,f.X,f.r;Z=X[...,2];O,ax,vorn,seit,u,w,t=rahmen(f);gs,gg,g=f.gs,f.gg,f.g;f.akz='#ffb060';f.licht=1.25;f.flamme=[]
    go=buckel(mat('#b8862c',.97,.24,.15,9,.75,'#fff0b8',.7,'#241202',.14),14,.06);gd=mat('#7a5418',.95,.34,.2,9,.75,'#e8c070',.7,'#140902',.16);bl=mat('#0e2a6a',.1,.18,.08,9,.5,'#6a90ff',.5,'#01030c',.10,coat=.8);tk=mat('#0e6a66',.1,.18,.08,9,.5,'#6af0e0',.5,'#010c0b',.10,coat=.8);ro=mat('#7a1a14',.1,.2,.08,9,.5,'#ff8a70',.5,'#0c0201',.10,coat=.8);lei=gewebe(mat('#d0c4a8',0,.85,.25,8,.3,'#ffffff',.5,'#5a4a30',.10,sheen=.1),170,.3);gl=leucht('#38d8ff',2.8,'#e0fcff');st=mat('#c8a050',.95,.16,.06,8,.6,'#fff4c8',.5,'#241404',.08);f.gl=gl;led=buckel(mat('#4a2c18',0,.55,.4,10,.6,'#b08050',.7,'#0e0502',.16),50,.3,d=.008)
    # Halskragen aus Perlenreihen
    kn=np.array(k['neck01'])-ax*.06;KP,KN=kragen(f,kn,ax,vorn,.2,.62,.030);na=len(KP);bei=lambda a,l:(lambda i,q,j,p:((KP[i%na,j]*(1-q)+KP[(i+1)%na,j]*q)*(1-p)+(KP[i%na,min(j+1,KP.shape[1]-1)]*(1-q)+KP[(i+1)%na,min(j+1,KP.shape[1]-1)]*q)*p,nm(KN[i%na,j]*(1-q)+KN[(i+1)%na,j]*q)))(int(a*na),a*na-int(a*na),min(int(l/.02),KP.shape[1]-1),l/.02-int(l/.02))
    v=[tuple(KP[i,j]-KN[i,j]*.010) for i in range(na) for j in range(1,27)];Netz().add(v,[(i*26+j,i*26+j+1,((i+1)%na)*26+j+1,((i+1)%na)*26+j) for i in range(na) for j in range(25)]).ob(gd,0,2,True,r).modifiers.new('d','SOLIDIFY').thickness=.02
    for l in(.02,.14,.26,.38,.50):rohr([tuple(bei(a,l)[0]+bei(a,l)[1]*.012) for a in np.r_[np.arange(96)/96,0]],.014,go,8,r,None,1,False)
    for z,(l0,l1,nb,FA) in enumerate(((.035,.125,40,(bl,tk)),(.155,.245,54,(ro,go,bl,go)),(.275,.365,66,(tk,bl)),(.395,.485,78,(bl,go,ro,go)))):
        NN={}
        for i in range(nb):
            a=i/nb;p,nn=bei(a,(l0+l1)/2);p0,p1=bei(a,l0)[0],bei(a,l1)[0];q0,q1=bei((i-.5)/nb%1,(l0+l1)/2)[0],bei((i+.5)/nb%1,(l0+l1)/2)[0];zz=nm(p1-p0);xx=nm(np.cross(zz,nn));yy=np.cross(zz,xx);j=i%len(FA);NN.setdefault(j,Netz()).box((0,0,0),(min(np.linalg.norm(q1-q0)*.80,.09),.040,np.linalg.norm(p1-p0)*.96),Matrix(np.vstack([np.stack([xx,yy,zz,p+nn*.012],1),[0,0,0,1]]).tolist()))
        [N_.ob(FA[j],.013,3,True,r) for j,N_ in NN.items()]
    for i in range(86):a=i/86;p,nn=bei(a,.515);z_=nm(bei(a,.50)[0]-bei(a,.56)[0]);drehk([(1e-4,-.075),(.017,-.060),(.021,-.035),(.009,.01),(1e-4,.015)],(tk,go,bl,go)[i%4],9,0,r,Matrix.Translation(V(tuple(p+nn*.012)))@V(tuple(z_)).to_track_quat('Z','X').to_matrix().to_4x4())
    # Skarabäus auf der Brust mit Flügeln
    p=f.auf([O+ax*.02+vorn*.6],.045,gs)[0];e=leer(achs(p,vorn)@T(0,0,0,0,0,0),r);xw=1;K=Feld();K.e((0,0,.02),(.085,.115,.05),k=.02,mir=0);K.e((0,.115,.02),(.065,.045,.035),k=.02,mir=0);K.k((0,-.10,.075),(0,.06,.075),.006,.006,.012,1,0);K.netz((-.2,-.2,-.06),(.2,.24,.12),.008,bl,par=e);kugel((0,.205,.02),.052,ro,e,(1,1,.6),20);torus(.056,.010,go,e,T(0,.205,.02),24,7)
    for o in(-1,1):
        for j,(mm,l0,l1,b_) in enumerate(((go,.18,.40,.030),(tk,.13,.28,.026),(bl,.08,.17,.022))):
            for i in range(8):a=.05+.17*i;l=l0+(l1-l0)*(1-abs(i-3)/5);platte2d([(-b_*.6,0),(-b_,l*.7),(0,l),(b_,l*.7),(b_*.6,0)],.012,mm,.003,e,T(o*(.07+.012*i),.05-.022*i,.012+.010*j,-pi/2,0,0)@T(0,0,0,0,o*(pi/2+a-.45),0))
    # Goldharnisch: Gurte, Bauchreifen, Gürtel
    for s in(-1,1):f.platte(np.maximum.reduce([np.abs(w*s-.20-.35*np.clip(u-.05,-1,1))-.032,np.abs(u)-.55]),.032,go,None,.007,gs,.03)
    [reif(f,O-ax*(.34+.105*i)-ax*.040,O-ax*(.34+.105*i)+ax*.040,0,1,.034+.004*i,(go,bl,go)[i],gd,gs,90,vorn) for i in range(3)];reif(f,O-ax*.72,O-ax*.56,0,1,.085,go,bl,gs,90,vorn,None,.012);p=f.auf([O-ax*.64+vorn*.6],.10,gs)[0];e=leer(achs(p,vorn),r);drehk([(1e-4,.05),(.08,.045),(.105,.01),(.105,-.02)],go,32,.004,e);kristall((0,0,.02),.055,.07,gl,e,(0,0,0),6,.4)
    # Schurz aus gefälteltem Leinen
    c0=O-ax*.66;nx,nz=150,34;ph=np.linspace(-2.95,2.95,nx);top=f.auf([c0+(vorn*cos(a)+seit*sin(a))*.36 for a in ph],.07,gs);au=nm((top-c0)*np.array((1,1,0)));P=np.zeros((nz,nx,3))
    for i in range(nz):q=i/(nz-1);P[i]=top+au*(.05*q+.24*q**1.2)*(1+.12*np.sin(ph*3+1))[:,None]+au*(.014+.016*q)*np.sin(ph*34)[:,None]+np.array((.10,.03,0))*q*q+np.array((0,0,-1.12))*q*(1-.14*np.clip(np.cos(ph),0,1))[:,None]
    o=bahn(P,lei);kol=f.netz(gs-.03,lei);kol.hide_render=True;bpy.data.objects.remove(kol);v=P;verdicken(o,.012);[rohr([tuple(p_) for p_ in v[j]],.011,go if j==-1 else bl,6,r,None,1) for j in(-1,-3)]
    # Goldene Schürzenbahn vorn mit Email
    nz_=9;top=f.auf([c0+vorn*.4],.12,gs)[0]
    for i in range(nz_):b_=.115+.008*i;q=top+np.array((0,0,-.02-.125*i))+nm(vorn*np.array((1,1,0)))*(.03+.028*i);M=Matrix(np.vstack([np.stack([nm(np.cross((0,0,1.),-nm(vorn*np.array((1,1,0)))))*-1,-nm(vorn*np.array((1,1,0))+np.array((0,0,.18))),np.array((0,0,1.)),q],1),[0,0,0,1]]).tolist());Netz().box((0,0,-.055),(b_*2,.022,.112),M).ob(go,.006,2,True,r);S_=Netz();[S_.box((x,-.014,-.055),(b_*2/7*.72,.010,.075),M) for x in np.linspace(-b_*.80,b_*.80,6)];S_.ob((bl,tk,ro)[i%3],.004,1,True,r)
    # Arm- und Beinschmuck
    for s in'LR':
        sh,el,wr=[np.array(k[b_+'.'+s]) for b_ in('upperarm01','lowerarm01','wrist')];reif(f,sh,el,.42,.62,.030,go,gd,g);reif(f,sh,el,.485,.555,.042,tk,None,g);reif(f,el,wr,.36,.93,.030,go,gd,g);[reif(f,el,wr,t0,t0+.06,.042,mm,None,g) for t0,mm in((.42,bl),(.56,tk),(.70,bl),(.83,ro))]
        kn_,an=np.array(k['lowerleg01.'+s]),np.array(k['foot.'+s]);vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));gk=gf(g,1.5);reif(f,kn_,an,.06,.90,.042,go,gd,gk,72,vr,(-1.9,1.9));[reif(f,kn_,an,t0,t0+.055,.056,mm,None,gk,72,vr,(-1.86,1.86)) for t0,mm in((.18,bl),(.32,tk),(.60,bl),(.74,ro))];[reif(f,kn_,an,t0,t0+.05,.026,led,None,g,72,vr) for t0 in(.45,.82)]
        # Sandalen
        zz=np.array(f.m.ende['toe2-3.'+s]);d=nm((zz-an)*np.array((1,1,0)));q=np.cross((0,0,1),d);fs=(X-an)@d;fq=(X-an)@q;f.netz(np.maximum.reduce([np.hypot(np.maximum(np.abs(fs-.20)-.24,0),fq)-.155,Z-.045,-Z+.0]),led);[f.platte(np.maximum(np.abs(fs-x)-.030,Z-.40),.012,led,go,.007,gg,.03) for x in(.02,.24,.42)]
    # Nemes-Kopftuch mit Streifen und Uräus
    lx,ly,lz=koord(f);dh=np.sqrt((lx/1.02)**2+((ly+.55)/1.30)**2+((lz-10.10)/1.20)**2)-1;ra=np.where(ly<-.7,10.58-.05*np.abs(lx),10.58-1.4*np.clip(ly+.7,0,1.2));f.netz(np.maximum(np.abs(dh*.24)-.020,(ra-lz)*MH.SK),go);v=[];nx,nz=46,44
    for i in range(nz):
        q=i/(nz-1)
        for j in range(nx):
            a=(j/(nx-1)*2-1)*2.35;s_=1 if a>0 else -1;b_=abs(a);br=1.03+.62*sin(min(1,q*1.5)*pi/2)*(.35+.65*min(1,b_/1.2));z=10.62-2.55*q*(1 if b_>1.5 else .82+.18*b_/1.5)-.0;x=sin(a)*br*1.02;y=-.52+cos(a)*(1.30+.12*sin(q*pi))*1.0;y=y+(-.42*max(0,b_-1.45))*q*1.3;v.append((x,y,z))
    P=f.ruhe(np.array(v)+np.array((0,0,f.top-11.10))).reshape(nz,nx,3)
    # Streifen: abwechselnd Gold und Lapis
    for j0,mm in((0,go),(1,bl)):F_=[];[F_.append((i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j)) for i in range(nz-1) for j in range(nx-1) if (i//2)%2==j0];o=Netz().add([tuple(p_) for p_ in P.reshape(-1,3)],F_).ob(mm,0,2,True,r);q=o.modifiers.new('d','SOLIDIFY');q.thickness=.026 if j0==0 else .018
    [rohr([tuple(p_) for p_ in P[:,j]],.014,go,7,r,None,2) for j in(0,-1)];rohr(kw_(f,[(1.0*sin(a),-.60-1.30*cos(a),10.60-.05*abs(sin(a))) for a in np.linspace(-1.9,1.9,34)]),.034,go,9,r,None,2,True,.55)
    K_=kw_(f,[(0,-1.93,10.55),(0,-2.10,10.85),(0,-1.98,11.10),(0,-2.12,11.42),(0,-2.32,11.60),(0,-2.50,11.55)]);rohr(K_,lambda t:.020+.034*np.exp(-((t-.60)/.18)**2)+.008*(t>.85),go,14,r,None,10);kugel(tuple(V(K_[-1])+V((0,.02,.0))),.036,go,r,(1,1.5,.8),16);[nur(kugel(tuple(V(K_[-1])+V((o*.024,-.015,.016))),.010,gl,r,n=10)) for o in(-1,1)]
    # Kajal um die Augen
    kj=mat('#050608',0,.5,var=0)
    for o in(-1,1):e_=f.ae*np.array((o,1,1));P_=np.array([(e_[0]-o*.16,0,e_[2]-.03),(e_[0],0,e_[2]-.105),(e_[0]+o*.17,0,e_[2]-.045),(e_[0]+o*.34,0,e_[2]-.03)]);P_=f.haut(P_);rohr([tuple(p_) for p_ in f.ruhe(P_+np.array((0,-.012,0)))],lambda t:.0065*(1-.4*t),kj,6,r,None,6,True,.6)
    # Umhang als Falkenschwinge
    from tierkit import federmat,federn3
    F1,F2,F3=federmat('#0e2a6a','#16409a','#d8a83a','#e8c060',.35),federmat('#0e5a58','#1a8a84','#e8c060','#f0d890',.35),federmat('#a87420','#e0b04a','#fff0b8','#7a5418',.35)
    for s,o in(('L',1),('R',-1)):
        sh=np.array(k['upperarm01.'+s]);ru=np.array(k['spine01'])-vorn*.34+ax*.10
        for j,(n,l,b_,mt) in enumerate(((13,2.35,.095,F1),(14,1.55,.080,F3),(15,.95,.066,F2),(16,.50,.052,F3))):
            q=np.linspace(0,1,n)[:,None];A=ru+np.array((o*.03,0,.05));B=sh+np.array((o*.10,.20,.22));P_=A*(1-q)+B*q+np.array((0,1,0))*(.05+.02*(4-j)*0-.022*j)-vorn*.02;D=np.concatenate([o*(.04+.42*q**1.2),.18+.06*q,-1.0*np.ones_like(q)],1);federn3(r,P_,D,np.tile((0,1.,.15),(n,1)),l*(1-.20*q[:,0]),b_,mt,.05,.15,.72,12,7,70+j)
    # Stab mit Ankh, Sichelschwert
    c,a,_=f.m.griff('R');M=Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4();U_=(c[2]-.02)/max(.5,a[2]);e=leer(M,r);rohr([(0,0,-U_),(0,0,0.75)],.032,bl,12,e,None,1);[torus(.036,.011,go,e,T(0,0,z),18,7) for z in np.r_[np.linspace(-U_+.05,0.73,14)]];rohr([(0,0,0.90),(-.13,0,1.07),(-.17,0,1.27),(0,0,1.45),(.17,0,1.27),(.13,0,1.07),(0,0,0.90)],.034,go,10,e,None,8);rohr([(-.24,0,0.87),(.24,0,0.87)],.036,go,10,e,None,1);rohr([(0,0,0.70),(0,0,0.91)],.036,go,10,e,None,1);nur(kugel((0,0,0.90),.075,gl,e,n=20));punktlicht(tuple(M@V((0,-.2,0.90))),2.5,'#38d8ff',.08)
    c,a,_=f.m.griff('L');e=leer(Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4(),r);Pk=kurve_([(0,.10),(0,.45),(.05,.62),(.24,.80),(.34,1.05),(.26,1.35),(.06,1.52)],40);v=[];n=len(Pk)
    for i,(x,z) in enumerate(Pk):q=i/(n-1);d=nm(np.array(Pk[min(n-1,i+1)])-np.array(Pk[max(0,i-1)]));nn=np.array((d[1],-d[0]));b_=(.028 if q<.36 else .028+.055*sin((q-.36)/.64*pi)**.7)*(1 if q<.97 else .4);v+=[(x-nn[0]*b_*.5,0,z-nn[1]*b_*.5),(x,-.016,z),(x+nn[0]*b_*1.3,0,z+nn[1]*b_*1.3),(x,.016,z)]
    Netz().add(v,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n-1) for j in range(4)]).ob(st,0,2,False,e);rohr([(0,0,.10),(0,0,-.20)],.034,bl,12,e,None,1);[torus(.037,.010,go,e,T(0,0,z),18,7) for z in(-.18,-.09,0,.09)];kugel((0,0,-.23),.045,go,e,n=16);return f
def kurve_(P,n):
    P=np.array(P,float);t=np.linspace(0,len(P)-1,n);o=[]
    E=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]])
    for x in t:i=min(len(P)-2,int(x));q=x-i;a,b,c,d=E[i:i+4];o.append(tuple(.5*((2*b)+(c-a)*q+(2*a-5*b+4*c-d)*q*q+(3*b-a-3*c+d)*q**3)))
    return o
