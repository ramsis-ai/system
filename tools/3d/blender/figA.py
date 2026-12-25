from haar import *;from schatten import horn_,vflamm;import bl
U=bl.rnd.uniform;S=bl.rnd.seed
def koerper(reg,ha,ton,lippe,h=.024):f=Figur(reg,ha,haut(ton,lippe),h);schaedel(f);haut_(f);return f
def kopf_a(ha=None,h=.03):
    f=koerper(A_REG,ha or {'head':(2,0,-8)},'#a97a60','#8a4a40',h);kopf_a_haar(f);return f
def kopf_a_haar(f):
    f.augen('#5a9ad8','#12284a',.3,(-.06,-1,.0));hm=haarmat('#1b1310',.3,.4);hg=haarmat('#3a2a22',.32,.4)
    K=[(0,33),(20,33),(38,30),(52,20),(66,8),(80,-2),(95,-12),(125,-30),(180,-40)]
    def dichte(p):az,el,_=winkel(f,p);return np.clip((el-linie_(az,K))/5,0,1)
    kopfhaut(f,dichte,(.10,.08,.08));p,N=f.wurzeln(dichte,14000,3)
    def flow(q):u=(q-f.ck)/f.rk;x=u[:,0];return np.stack([x*.35+.05,np.full(len(q),1.0),.1-1.3*np.clip(.75-u[:,2],0,1.2)],1)
    az,el,_=winkel(f,p);L=np.interp(abs(az),[0,60,100,180],[1.05,.95,.7,.75])*np.interp(el,[-30,10,60],[.5,.8,1.05]);H=wachsen(f,p,N,flow,L,14,.55,.14,.75,190,.01,4,.6,.05);straehnen(H,.0036,hm);straehnen(H[::7]+.003,.0034,hg)
    # Bart: kurz, dichter am Kinn
    mu=f.m.kopf0['jaw'];li=f.m.ruhe[f.m.koerper];Mz=f.ae[2]-.62# Mundhöhe geschätzt
    f.mz=mz=mund(f)
    def bart(p):
        x=abs(p[:,0]);z=p[:,2];ob=np.interp(x,[0,.16,.3,.45,.62,.8],[mz-.13,mz-.1,mz-.02,mz+.12,mz+.42,mz+.75]);unt=np.interp(x,[0,.3,.7],[mz-.62,mz-.6,mz-.3]);a=np.clip((ob-z)/.05,0,1)*np.clip((z-unt)/.08,0,1)*(p[:,1]<np.interp(z,[mz-.5,mz+.7],[-.45,-.25]));s_=(abs(z-(mz+.155-.22*np.maximum(0,x-.12)))<.055)&(x<.3)&(x>.012);u=np.clip(1-np.hypot(x/.05,(z-mz+.13)/.05),0,1);return np.maximum(np.maximum(a,s_*.9),u)
    p,N=f.wurzeln(bart,14000,5);z=p[:,2];L=.085+.10*np.clip((mz-.12-z)/.25,0,1);B=wachsen(f,p,N,lambda q:np.stack([q[:,0]*.35,np.full(len(q),-.12),np.full(len(q),-1.)],1),L,6,.3,.1,.35,260,.012,6,.55,-.2);straehnen(B,.0026,hm,.25)
    braue(f,hm,[(.1,.2),(.22,.235),(.38,.285),(.5,.27),(.6,.2)],230,.0022,.11);wimpern(f,hm)
def kopfhaut(f,dichte,c):
    r=f.m.ruhe[f.I];m=(r[:,2]>f.ae[2]-1.2)&(abs(r[:,0])<1.1);d=np.zeros(len(r));d[m]=dichte(r[m]);C=np.ones((len(r),4),'f');C[:,:3]=1-d[:,None]*(1-np.array(c));f.koerper.data.color_attributes['col'].data.foreach_set('color',C.ravel())
def mund(f):# Mundspalte: zwischen den Lippen, über die UV-Maske
    import cv2
    im=cv2.imread(MH.HM+'textures/mpfb_lips.jpg',0);V_=MH._VT;pt={}
    for F in f.m.F['body']:
        for a,b in F:pt[a]=b
    z=[f.m.ruhe[a,2] for a,b in pt.items() if im[int((1-V_[b,1])*(im.shape[0]-1))%im.shape[0],int(V_[b,0]*(im.shape[1]-1))%im.shape[1]]>128];return (min(z)+max(z))/2
def wimpern(f,m,l=.11,dick=.0022):
    out=[]
    for sd in'LR':
        for t,q in(('2',1),):
            F=[x for x in f.m.F.get(f'helper-{sd.lower()}-eyelashes-{t}',[])]
            I=np.unique([e[0] for x in F for e in x]);
            if not len(I):continue
            for x in F:
                c=f.m.v[[e[0] for e in x]]
                e_,r=f.auge[sd];d=np.linalg.norm(c-e_,axis=1);i=np.argsort(d);a,b=c[i[:2]],c[i[2:]]
                if np.linalg.norm(a[0]-b[0])>np.linalg.norm(a[0]-b[1]):b=b[::-1]
                for u in np.linspace(.2,.8,3):p,r_=a[0]*(1-u)+a[1]*u,b[0]*(1-u)+b[1]*u;s_=np.linspace(0,.55,5)[:,None];out.append(p+(r_-p)*s_+np.array((0,-.004,.022*q))*s_**1.5)
    if out:straehnen(np.array(out),dick,m,.2)
# ---------- Richtung (a): erwachsen, realistisch ----------
from scipy.ndimage import gaussian_filter as gf
def falten(X,P,amp):# Faltenwurf als Feld: Summe gerichteter Wellen (Richtung, Wellenlänge, Verzerrung)
    o=np.zeros(X.shape[:-1],'f');
    for d,l,z,ph in P:d=nm(np.array(d,float));q=X@d/l+ph+z*np.sin(X[...,0]*3.1+X[...,2]*2.3+ph)+z*.7*np.sin(X[...,1]*4.7-X[...,2]*3.7);o+=(1-np.abs(np.sin(q*pi)))**2-.33
    return o*amp
def buckel(m,skala,st,typ='VORONOI',d=.02):# zusätzliche Struktur über das Material (Hammerschlag, Leder, Gewebe)
    n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');t=N.new('ShaderNodeTex'+typ.capitalize());t.inputs['Scale'].default_value=skala;L.new(tc.outputs['Object'],t.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=d;L.new(t.outputs[0],bp.inputs['Height'])
    if b.inputs['Normal'].is_linked:L.new(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal'])
    L.new(bp.outputs[0],b.inputs['Normal']);return m
def gewebe(m,skala=160,st=.35):# Webstruktur
    n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');A=[]
    for ax in('X','Z'):w=N.new('ShaderNodeTexWave');w.bands_direction=ax;w.inputs['Scale'].default_value=skala/6;w.inputs['Distortion'].default_value=.8;L.new(tc.outputs['Object'],w.inputs[0]);A.append(w.outputs[1])
    q=N.new('ShaderNodeMath');q.operation='MULTIPLY';L.new(A[0],q.inputs[0]);L.new(A[1],q.inputs[1]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=.008;L.new(q.outputs[0],bp.inputs['Height'])
    if b.inputs['Normal'].is_linked:L.new(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal'])
    L.new(bp.outputs[0],b.inputs['Normal']);return m
def schuh(f,sd,m,ms,mk,d=.045,schaft=.55):# Stiefel mit Sohle, Zehenkappe, Schaft
    a,e=V(f.m.kopf['foot.'+sd]),V(f.m.ende['foot.'+sd]);z=V(f.m.kopf['toe2-1.'+sd]) if 'toe2-1.'+sd in f.m.kopf else e;zz=V(f.m.ende['toe2-3.'+sd]);k=V(f.m.kopf['lowerleg01.'+sd]);r=(zz-a);r.z=0;r=r.normalized();F=Feld();fe=a-r*.12
    q_=d-.045;F.k((fe.x,fe.y,.16),(z.x,z.y,.13),.155+q_,.165+q_,.1,0,0);F.k((z.x,z.y,.13),tuple(zz+r*.02+V((0,0,.12-zz.z))),.165+q_,.115+q_*.7,.1,0,0);F.k((a.x-r.x*.02,a.y-r.y*.02,.2),tuple(a.lerp(k,schaft)),.16+q_,.185+q_,.12,0,0);g=f.feld(F);bein=np.minimum(f.gs-d,1);G=np.maximum(g,-(f.X[...,2]-.045));ob=a.lerp(k,schaft).z;G=np.where(f.X[...,2]>ob-.0,np.maximum(G,f.X[...,2]-ob),G);G=G-falten(f.X,[((.2,.1,1),.16,.25,sum(a))],.012)*np.clip((f.X[...,2]-.15)*4,0,1)*np.clip((ob-.1-f.X[...,2])*5,0,1);f.netz(G,m)
    s_=np.maximum(np.maximum(g-.03,f.X[...,2]-.055),-f.X[...,2]);f.netz(s_,ms);return g
def schwertA(M,L,st_,go,le,gl):# Zweihänder: Klinge zeigt nach +z, Griff bei 0
    e=leer(M);P=[(-.105,.42),(-.092,L*.55),(-.075,L-.32),(0,L),(.075,L-.32),(.092,L*.55),(.105,.42)];v=[];n=len(P)
    kl=Netz();mi=[(0,.42),(0,L*.55),(0,L-.32),(0,L)];v=[(x,0,z) for x,z in P]+[(0,s_*.026,z) for s_ in(-1,1) for _,z in mi[:3]];F=[]
    for s_,o in((-1,7),(1,10)):
        l=[(0,1,o+1,o),(1,2,o+2,o+1),(2,3,o+2),(3,4,o+2),(4,5,o+1,o+2),(5,6,o,o+1)];F+=[q if s_<0 else q[::-1] for q in l]
    kl.add(v,F);kl.ob(st_,.006,2,False,e);[Netz().box((0,s_*.022,L*.36+.2),(.03,.012,L*.6)).ob(gl,.004,1,False,e) for s_ in(-1,1)]
    platte2d([(-.42,.33),(-.4,.4),(-.12,.43),(0,.47),(.12,.43),(.4,.4),(.42,.33),(.13,.31),(0,.24),(-.13,.31)],.09,go,.016,e);[kugel((x*.42,0,.365),.055,go,e,n=16) for x in(-1,1)];kristall((0,-.05,.35),.03,.05,gl,e)
    rohr([(0,0,.3),(0,0,-.42)],lambda t:.043+.008*sin(t*pi),le,14,e,None,1);[torus(.049,.008,go,e,T(0,0,.22-.045*i,.25,0,0),18,6) for i in range(14)];drehk([(1e-4,-.6),(.05,-.585),(.075,-.52),(.055,-.45),(.045,-.41)],go,20,.006,e);return e
def figur_a(h=.022):
    S(3);HA={'spine05':(0,-3,3),'spine04':(1,3,3),'spine03':(2,3,4),'spine02':(2,2,4),'clavicle.R':(0,3,0),'neck01':(4,-3,-8),'head':(3,-2,-20),'upperleg01.L':(-5,-10,14),'lowerleg01.L':(6,0,0),'upperleg01.R':(1,3,-7),'lowerleg01.R':(1,0,0),'foot.L':('welt',(0,0,22)),'foot.R':('welt',(0,0,-12)),'upperarm01.L':(8,33,10),'lowerarm01.L':(-22,14,0),'upperarm01.R':(-16,-14,-6),'lowerarm01.R':(-32,8,14),**faust('R'),**locker('L')}
    HA=MH.fuss_boden(A_REG,HA,'L');HA=MH.griff_richten(A_REG,HA,'R',(-.12,-.10,1))
    f=koerper(A_REG,HA,'#a97a60','#8a4a40',h);kopf_a_haar(f);k,X,r=f.m.kopf,f.X,f.r;Kp=lambda n:V(k[n])
    stahl_=buckel(mat('#5c6068',.95,.33,.16,8,.9,'#e8ecf4',.62,'#0a0a0e',.12),13,.10);dunkel=buckel(mat('#2c2e35',.9,.38,.2,8,.9,'#a8b0c4',.6,'#050508',.14),13,.12);gold_=mat('#9a6c2c',.95,.32,.2,10,.75,'#ffdca0',.7,'#1c0e02',.12);led=buckel(mat('#4a2c1c',0,.55,.4,10,.55,'#a87850',.7,'#0e0502',.18),55,.35,d=.008);ledd=buckel(mat('#241713',0,.55,.4,10,.55,'#7a5a48',.7,'#050201',.16),55,.35,d=.008);stoff=gewebe(mat('#2a2628',0,.9,.3,8,.3,'#6a6468',.6,'#050405',.16,sheen=.2));kett=mat('#5a5e68',.9,.4,.3,30,.5,'#d8dce8',.7,'#050506',.2);man=gewebe(mat('#4a1216',0,.88,.3,5,.3,'#8a3a36',.6,'#0c0203',.2,sheen=.25),120,.3);gl=leucht('#4a9cff',2.2,'#c8e8ff');f.gl=gl;f.flamme=[]
    Z=X[...,2];g,gs,gg=f.g,f.gs,f.gg;bx=f.box;tail=(Kp('spine04')+Kp('spine05'))/2;hz=k['spine05'][2];bz=k['spine02'][2];hals=k['neck01'][2];br=(Kp('spine01')+Kp('spine02'))/2
    # Gewand (Hose, Ärmel) mit Falten, Kettenhemd darunter
    fa=falten(X,[((.35,.1,1),.23,.3,0),((-.4,.25,1),.31,.35,.4),((1,.3,.35),.42,.3,.2)],.02);hand=np.minimum.reduce([np.linalg.norm(X-k['wrist.'+s],axis=-1) for s in'LR']);kopfab=Z-(hals-.02)+.55*np.clip(-(X[...,1]-k['neck01'][1]),0,.3);G=np.maximum(gg-.035-fa,kopfab);
    for s in'LR':w,e=np.array(k['wrist.'+s]),np.array(k['lowerarm01.'+s]);d=nm(w-e);G=np.maximum(G,np.where(np.linalg.norm(X-(w+d*.35),axis=-1)<.55,(X-(w-d*.05))@d,-1))
    G=np.maximum(G,-(Z-.35));f.netz(G,stoff)
    # Kettenhemd: Rumpf, Oberarme, Schoß
    arm=lambda s,t1:f.feld(f.glied(k['upperarm01.'+s],k['lowerarm01.'+s],-.3,t1,.75))
    rumpf=f.feld(bx(tuple((V(k['spine05'])+V(k['neck01']))/2+V((0,0,-.1))),(1.35,1.2,hals-hz+.35)));rumpf=np.maximum(rumpf,kopfab)
    KH=np.minimum.reduce([rumpf,arm('L',.72),arm('R',.72)]);cm=ketten(kett);f.netz(np.maximum(gf(np.maximum(gg-.065-fa*.4,-1),.6),KH),cm)
    # Kürass: Brust und Rücken mit Grat, Taille abgesetzt
    ax=np.array(k['spine01'])-np.array(k['spine05']);ax/=np.linalg.norm(ax);vorn=nm(f.m.R['spine02']@np.array((0,-1,0)));seit=np.cross(ax,vorn);O=np.array(k['spine02']);u=(X-O)@ax;w=(X-O)@seit;t=(X-O)@vorn
    gb=gf(g,5.);grat=.055*np.exp(-(w/.09)**2)*np.clip(t*3,0,1);bg=np.sqrt((np.maximum(abs(w)-.30,0))**2+(np.maximum(u-.33,0))**2)
    lo_=k['spine05'][2]+.42;schn=np.maximum.reduce([-(u+.52+.10*np.cos(np.clip(w/.55,-1,1)*pi/2)*np.clip(t*4,-1,1)),u-.60+.35*np.clip(.28-abs(w),0,.28)*np.clip(t*5,0,1)*1.6]);arml=np.minimum.reduce([np.linalg.norm(X-(np.array(k['upperarm01.'+s])+np.array((0,0,-.05))),axis=-1) for s in'LR']);schn=np.maximum(schn,.30-arml);schn=np.maximum(schn,abs(w)-.75);kue=np.maximum(gb-.115-grat,schn);f.netz(np.maximum(kue,-(gb-.02)),stahl_);f.netz(np.maximum(np.maximum(gb-.135-grat,np.abs(schn+.02)-.022),-(gb-.05)),gold_)
    lin_=lambda P,l,w_,m:rohr([tuple(p) for p in f.auf([O+ax*a+seit*b+vorn*.5 for a,b in P],l,gb)],w_,m,7,r,None,4,.6)
    for s_ in(-1,1):lin_([(-.44,s_*.05),(-.18,s_*.13),(.05,s_*.36),(.18,s_*.5)],.125,.011,gold_);lin_([(-.44,s_*.16),(-.26,s_*.24),(-.1,s_*.42)],.122,.008,gold_)
    # Bauchreifen und Gürtel
    for i in range(3):z=-.56-.095*i;f.platte(np.maximum(abs(u-z)-.062,abs(w)-.8),.1-.008*i,dunkel if i%2 else stahl_,None,g=gb,dick=.05)
    bz_=k['spine05'][2]+.05;gu=np.maximum(np.abs(Z-bz_-.05*np.sin(X[...,0]*1.2))-.07,abs(X[...,0]-k['spine05'][0])-.7);f.platte(gu,.13,led,gold_,.008,gs,.05,.008);gu2=np.maximum(np.abs(Z-bz_+.13+.32*(X[...,0]-k['spine05'][0]))-.045,abs(X[...,0]-k['spine05'][0])-.7);f.platte(gu2,.15,ledd,None,.008,gs,.05)
    P=f.auf([(k['spine05'][0],-1.2,bz_)],.16,gs)[0];e=leer(T(*P),r);torus(.085,.02,gold_,e,T(0,0,0,pi/2,0,0,(1,.8,1)),26,8);rohr([(-.0,-.01,0),(.1,-.02,0)],.012,gold_,6,e,None,1)
    # Schoßplatten und Stoffbahn
    for j,(wi,b,l) in enumerate(((-.75,.2,.62),(.75,.2,.62),(1.65,.2,.58),(-1.65,.2,.58))):
        for i in range(4):
            c=np.array((k['spine05'][0]+.5*sin(wi),k['spine05'][1]-.02-.44*cos(wi),bz_-.05));s_='L' if wi>0 else 'R';kn=np.array(k['lowerleg01.'+s_]);hu=np.array(k['upperleg01.'+s_]);dr=nm(kn-hu);nn=np.array((sin(wi),-cos(wi),.12));nn=nm(nn-dr*(nn@dr));p=c+dr*(.02+l*.24*i)+nn*(.05+.018*(4-i)+.03*i);M=Matrix(np.vstack([np.stack([np.cross(-dr,nn)*-1,-nn,-dr,p],1),[0,0,0,1]]).tolist());q=b*(1+.05*i);platte2d([(-q,.05),(-q*1.02,-l*.22),(-q*.5,-l*.3),(0,-l*.33),(q*.5,-l*.3),(q*1.02,-l*.22),(q,.05)],.028,stahl_ if i%2==0 else dunkel,.01,r,M);[kugel(tuple(p+np.cross(-dr,nn)*x*q*.8+nn*.02+dr*.0),.014,gold_,r,n=8) for x in(-1,1)]
    # Beine: Oberschenkelplatte, Kniekachel, Beinschiene, Stiefel
    for s in'LR':
        hu,kn,an=k['upperleg01.'+s],k['lowerleg01.'+s],k['foot.'+s];vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));vo=nm(f.m.R['upperleg01.'+s]@np.array((0,-1,0)))
        hint=lambda q,c:-((X-np.array(c))@q+.06)
        for a,b,d,m_ in((.45,.68,.075,dunkel),(.62,.9,.085,stahl_)):f.platte(np.maximum(f.feld(f.glied(hu,kn,a,b,.8)),hint(vo,(np.array(hu)+np.array(kn))/2)),d,m_,gold_ if m_ is stahl_ else None,.009,gs)
        sch_=np.maximum(f.feld(f.glied(kn,an,.13,.93,.8)),hint(vr,(np.array(kn)+np.array(an))/2)-.0);li=np.cross(nm(np.array(an)-np.array(kn)),vr);q=(X-np.array(kn))@li;tt=(X-np.array(kn))@vr;gr=.05*np.exp(-(q/.05)**2)*np.clip(tt*4,0,1);G_=gf(g,3.5)-gr;f.platte(sch_,.075,stahl_,gold_,.01,G_);[f.platte(np.maximum(f.feld(f.glied(kn,an,t0,t0+.055,.8)),0-9),.055,led,None,.01,gs,.04) for t0 in(.3,.62)]
        MK=Matrix(np.vstack([np.stack([li,-vr,nm(-(np.array(an)-np.array(kn))),np.array(kn)+vr*.17],1),[0,0,0,1]]).tolist());e=leer(MK,r);kugel((0,.03,0),.17,stahl_,e,(.95,.62,1.05),30);torus(.15,.013,gold_,e,T(0,.02,0,pi/2,0,0,(1,1.1,1)),32,7);platte2d([(-.03,-.16),(-.045,0),(0,.17),(.045,0),(.03,-.16)],.05,gold_,.012,e,T(0,-.07,0));[platte2d([(0,-.11),(o*.13,-.15),(o*.21,0),(o*.13,.15),(0,.11)],.03,dunkel,.012,e,T(o*.1,.1,0,0,0,-o*.9)) for o in(-1,1)]
        schuh(f,s,ledd,mat('#120d0b',0,.8,.2),gold_,schaft=.42);
        zz=np.array(f.m.ende['toe2-3.'+s]);a_=np.array(an);d_=nm((zz-a_)*np.array((1,1,0)));F=np.linalg.norm(X-(a_+d_*.42+np.array((0,0,-a_[2]+.02)))-0,axis=-1)
        for i in range(4):c=a_+d_*(.12+.13*i);c[2]=.13;F=Feld();fe=a_-d_*.12;zt=np.array(k['toe2-1.'+s]);F.k((fe[0],fe[1],.16),(zt[0],zt[1],.13),.155,.165,.1,0,0);F.k((zt[0],zt[1],.13),tuple(zz+d_*.02+np.array((0,0,.12-zz[2]))),.165,.115,.1,0,0);gF=f.feld(F) if i==0 else gF;f.netz(np.maximum.reduce([gF-.045+.007*i,np.abs((X-c)@d_)-.085,-(gF+.015),.075-Z,Z-.36]),stahl_ if i%2==0 else dunkel)
    # Arme: Unterarmröhre, Ellbogen, Handschuhe
    for s in'LR':
        sh,el,wr=k['upperarm01.'+s],k['lowerarm01.'+s],k['wrist.'+s];f.platte(f.glied(el,wr,.16,.94,.7),.05,stahl_,gold_,.01,gs);f.platte(f.glied(el,wr,.22,.5,.7),.068,dunkel,None,.01,gs);[f.platte(f.glied(el,wr,t0,t0+.06,.7),.082,led,None,.01,gs,.05) for t0 in(.3,.72)]
        b=nm(nm(np.array(el)-np.array(sh))-nm(np.array(wr)-np.array(el)));kugel(tuple(np.array(el)+b*.05),.155,stahl_,r,n=28);p=np.array(el)+b*.15;kristall(tuple(p),.0001,.0001,gl,r);torus(.12,.012,gold_,r,Matrix.Translation(V(np.array(el)+b*.1))@V(b).to_track_quat('Z','X').to_matrix().to_4x4(),26,7);handschuh(f,s,ledd,stahl_,gold_)
    # Schultern: große Lamellen
    for s,o in(('L',1),('R',-1)):
        sh,el=np.array(k['upperarm01.'+s]),np.array(k['lowerarm01.'+s]);d=nm(el-sh);auss=nm(np.array((o,-.1,.55))-d*0);c=sh+np.array((o*.03,0,.05));z_=nm(auss*.75-d*.35);M=Matrix.Translation(V(c))@V(tuple(z_)).to_track_quat('Z','X').to_matrix().to_4x4();e=leer(M,r)
        for i in range(5):
            R0=.33-.012*i;M_=Matrix.Translation(V((0,0,0)))@Matrix.Rotation(0,4,'X');v_=d*(.11*i)-z_*(.02*i*i*.5);e_=leer(Matrix.Translation(V(c+d*(.105*i)+auss*(.02-.008*i)))@(V(tuple(nm(z_*(1-.16*i)+np.array((o,0,0))*.16*i)))).to_track_quat('Z','X').to_matrix().to_4x4(),r);n=9;prof=[(R0*sin(a),R0*.92*cos(a)) for a in np.linspace(1.42,(.0 if i==0 else .72),n)];prof=[(max(1e-5,x),z) for x,z in prof];inn=[(max(1e-5,x-.02),z-.02) for x,z in prof[::-1]];o_=drehk(prof if i==0 else prof+inn[:],stahl_ if i%2==0 else dunkel,44,0,e_,T(s=(1.0,1.12,1)),deckel=False);torus(prof[0][0]*1.005,.014,gold_ if i in(0,4) else stahl_,e_,T(0,0,prof[0][1],s=(1.0,1.12,1)),44,8);[kugel((prof[1][0]*1.01*cos(a),prof[1][0]*1.13*sin(a),prof[1][1]+.01),.013,gold_,e_,n=8) for a in np.arange(0,6.28,.52)]
    # Kragen, Fell, Mantel
    kr=np.maximum(np.abs(Z-hals+.09+.62*np.clip(-(X[...,1]-k['neck01'][1]),-.12,.3))-.06,np.linalg.norm(X[...,:2]-k['neck01'][:2],axis=-1)-.42);f.platte(kr,.05,dunkel,gold_,.01,gs,.03)
    f.mantel=mantel_a(f,man);
    # Fellkragen über den Schultern
    fm=haarmat('#4a3a2e',.4,.5);fh=haarmat('#8a7460',.4,.5);rg=np.random.default_rng(4);a_,b_,n0=np.array(k['upperarm01.R']),np.array(k['upperarm01.L']),np.array(k['neck01']);w_=np.linspace(-1.95,1.95,60);bog=np.stack([n0+np.array((.62*sin(x)*1.0,.02+.40*cos(x)*1.0,-.02-.16*abs(sin(x))**2-.30*max(0,-cos(x)))) for x in w_]);kf=Feld();[kf.k(tuple(p),tuple(q),.12,.12,.05,0,0) for p,q in zip(bog,bog[1:])];kf.netz(tuple(bog.min(0)-.2),tuple(bog.max(0)+.2),.03,mat('#2a2018',0,.9),par=r)
    n=15000;j=rg.integers(0,59,n);u=rg.random((n,1));c=bog[j]*(1-u)+bog[j+1]*u;ta=nm(bog[j+1]-bog[j]);q=nm(np.cross(ta,rg.normal(size=(n,3))));q[:,2]=np.abs(q[:,2])*.6+q[:,2]*.4;q=nm(q);p0=c+q*.11;aw=nm((c-n0)*np.array((1,1,.0)));d0=nm(q*.6+aw*.55+np.array((0,0,-.35))+rg.normal(0,.16,(n,3)));l=rg.uniform(.13,.27,(n,1));t=np.linspace(0,1,7)[None,:,None];H=p0[:,None]+d0[:,None]*l[:,None]*t+np.array((0,0,-.13))*(t**2)*l[:,None]*2.2;gi=cKDTree(p0[:700]).query(p0)[1];H+=(H[gi]-H)*(.55*t);straehnen(H[::2],.0042,fm,.2);straehnen(H[1::2],.0042,fh,.2)
    # Schwert
    c,a,n_=f.m.griff('R');ab=-a;q=V(tuple(ab)).to_track_quat('Z','X').to_matrix().to_4x4();L=(c[2]-.02)/max(.3,-ab[2]);f.schwert=schwertA(Matrix.Translation(V(c+a*.10))@q,L+.10,mat('#8a909c',1,.2,.08,9,.5,'#ffffff',.6,'#101218',.06),gold_,ledd,gl);f.flamme=[(c-a*.45,c-a*L*.93)];return f
def ketten(m):# Kettengeflecht über Bump
    return buckel(buckel(m,62,1.0,d=.02),31,.5,d=.012)
def handschuh(f,s,le,st_,go):# Lederhandschuh aus dem Körpernetz, Platten auf Handrücken und Fingern
    w=f.m.gewicht(*[b for b in f.m.gew if b.endswith('.'+s) and(b.startswith('finger') or b.startswith('metacarpal') or b.startswith('wrist'))]);v,F,_,I=f.m.teil('body',w>.35);me=bpy.data.meshes.new('hs');me.from_pydata(v.tolist(),[],F);me.update();me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',np.ones(len(v)*4,'f'));n=np.empty(len(v)*3,'f');me.vertices.foreach_get('normal',n);me.vertices.foreach_set('co',(v+n.reshape(-1,3)*.016).astype('f').ravel());fertig(me,le,0,2,True,None,None,2)
    k,e_=f.m.kopf,f.m.ende;hf=f.m.R['wrist.'+s]@f.m.hf[s];rk=-hf
    if st_ is None:return
    W_=np.array(k['wrist.'+s]);K=[np.array(k[f'finger{i}-1.{s}']) for i in range(2,6)];mi=np.mean(K,0);d=nm(mi-W_);q=nm(K[0]-K[3]);l=np.linalg.norm(mi-W_)
    M=lambda p,z,y:Matrix(np.vstack([np.stack([np.cross(-y,z)*-1 if 0 else np.cross(-y,z),-y,z,p],1),[0,0,0,1]]).tolist())
    platte2d([(-.13,.02),(-.15,l*.55),(-.14,l*.98),(.14,l*.98),(.15,l*.55),(.13,.02)],.03,st_,.012,f.r,M(W_+rk*.075,d,rk));platte2d([(-.14,-.08),(-.15,.03),(.15,.03),(.14,-.08)],.035,go,.01,f.r,M(W_+rk*.085,d,rk))
    for i in range(2,6):
        for j in(1,2,3):
            a=np.array(k[f'finger{i}-{j}.{s}']);b=np.array(e_[f'finger{i}-{j}.{s}']);z=nm(b-a);y=nm(np.cross(q,z)*(1 if np.cross(q,z)@(rk+z*0)>0 or j>1 else -1));y=y if j==1 or y@yo>-.2 else -y;yo=y;L=np.linalg.norm(b-a);platte2d([(-.032,.02),(-.036,L*.5),(-.03,L*.92),(.03,L*.92),(.036,L*.5),(.032,.02)],.014,st_,.006,f.r,M((a+y*.043),z,y))
        kugel(tuple(np.array(k[f'finger{i}-1.{s}'])+rk*.05),.036,go,f.r,n=12)
def mantel_a(f,m):# Umhang: an den Schultern fest, fällt und weht nach hinten rechts
    k=f.m.kopf;a,b=np.array(k['upperarm01.R']),np.array(k['upperarm01.L']);h_=np.array(k['neck01']);nz=44;nx=40;P=np.zeros((nz,nx,3));q=np.linspace(-1,1,nx);mi=(a+b)/2;ac=(b-a)/2
    top=mi+ac*(q*1.12)[:,None]+np.array((0,1,0))*(.42-.30*q**2+0)[:,None]+np.array((0,0,1))*(.36-.02*np.abs(q)**2)[:,None]
    for i in range(nz):t=i/(nz-1);P[i]=top+np.array((0,1,0))*(.10+.55*t)*t+np.array((.35*t*t,0,0))+np.array((0,0,-1))*t*3.0+ac*(q*1.25*t)[:,None]+np.array((0,1,0))*(.13*np.sin(q*15+1.5)*min(1,t*3))[:,None]
    P[...,2]=np.maximum(P[...,2],.06);o=bahn(P,m);kol=f.netz(np.maximum(f.gs-.16,f.X[...,2]-9),m);kol.hide_render=True;tuchwurf(o,range(nx),[kol],34,.4,(260,(-6,-3,2),(1,.45,.1),2),14,.8,dichte=.03);bpy.data.objects.remove(kol);verdicken(o,.03);return o

# ---------- Richtung (b): Anime ----------
def kopf_b(ha=None,h=.03):f=koerper(B_REG,ha or {'head':(4,0,-8)},'#e2b493','#b87462',h);kopf_b_haar(f);return f
def kopf_b_haar(f,art='b'):
    c_=art=='c';f.augen('#8a34ff' if not c_ else '#7a48d8','#1a0640',1.7 if not c_ else .55,(-.1,-1,.02));hm=haarmat('#08080d' if not c_ else '#0d0b0c',.22 if not c_ else .28,.3);hv=haarmat('#241a48' if not c_ else '#2a2224',.22,.3)
    K=[(0,30),(25,29),(45,24),(60,14),(78,0),(95,-12),(125,-34),(180,-46)]
    def dichte(p):az,el,_=winkel(f,p);return np.clip((el-linie_(az,K))/4,0,1)
    kopfhaut(f,dichte,(.05,.05,.07));p,N=f.wurzeln(dichte,15000,3);az,el,u=winkel(f,p);rg=np.random.default_rng(12);vor=(el<62)&(abs(az)<75)
    def flow(q):
        a,e,u=winkel(f,q);v=np.clip((75-abs(a))/30,0,1)*np.clip((80-e)/25,0,1);x=u[:,0]
        return np.stack([x*(1.0-.35*v)+.42*v*np.tanh((q[:,0]+.28)*7),-1.0*v+(1-v)*(.75-.5*u[:,1]),-1.15*v+(1-v)*(.45-1.25*np.clip(.7-u[:,2],0,1.4))],1)
    L=np.where(vor,.80,.86)*np.interp(el,[-40,0,45,90],[.55,.85,1.0,1.1]);H=wachsen(f,p,N,flow,L*(rg.uniform(.65,1.3,len(L)) if c_ else 1),14,.22 if not c_ else .34,.05 if not c_ else .10,.985 if not c_ else .78,62 if not c_ else 420,.0 if not c_ else .02,8,1.25 if not c_ else 1.1,.05,1.3,.40);H=H+0;straehnen(H,.0052 if not c_ else .0034,hm,.1);i=np.arange(len(H))%11==0;straehnen(H[i],.0056 if not c_ else .0036,hv,.1)
    f.mz=mund(f);braue(f,hm,[(.12,.17),(.24,.235),(.4,.33),(.56,.36),(.66,.33)],200,.0024,.11);wimpern(f,hm,dick=.0034 if not c_ else .0024)
    if c_:stoppeln(f,hm,f.mz)
def stoppeln(f,m,mz,n=9000):# Dreitagebart
    def bart(p):
        x=abs(p[:,0]);z=p[:,2];ob=np.interp(x,[0,.16,.3,.45,.62,.8],[mz-.13,mz-.1,mz-.02,mz+.08,mz+.35,mz+.7]);unt=np.interp(x,[0,.3,.7],[mz-.62,mz-.6,mz-.3]);a=np.clip((ob-z)/.12,0,1)*np.clip((z-unt)/.12,0,1)*(p[:,1]<np.interp(z,[mz-.5,mz+.7],[-.45,-.25]));s_=np.clip(1-abs(z-(mz+.165-.2*np.maximum(0,x-.12)))/.075,0,1)*(x<.34);return np.maximum(a*.85,s_*.8)
    p,N=f.wurzeln(bart,n,5);B=wachsen(f,p,N,lambda q:np.stack([q[:,0]*.35,np.full(len(q),-.12),np.full(len(q),-1.)],1),np.full(len(p),.048),4,.3,.0,.05,260,.004,6,.8,-.2);straehnen(B,.0019,m,.3)
def dolch(M,L,st_,go,le,gl,par=None):
    e=leer(M,par);P=[(-.05,.1),(-.075,L*.35),(-.06,L*.7),(.055,L),(.07,L*.62),(.055,L*.3),(.05,.1)];platte2d(P,.035,st_,.014,e);platte2d([(.03,.14),(.048,L*.3),(.058,L*.6),(.05,L*.94),(.078,L*.6),(.066,L*.3),(.058,.14)],.012,gl,.002,e);platte2d([(-.15,.13),(-.1,.06),(0,.03),(.1,.06),(.15,.13),(.06,.10),(-.06,.10)],.06,go,.012,e);rohr([(0,0,.06),(0,0,-.2)],lambda t:.03+.006*sin(t*pi),le,12,e,None,1);kugel((0,0,-.22),.042,go,e,n=14);return e
def figur_b(h=.022,art='b',ritt=None):
    c_=art=='c';B_REG=globals()['C_REG' if c_ else 'B_REG'];S(4);HA={'spine05':(2,2,14),'spine04':(5,0,6),'spine03':(6,-2,6),'spine02':(6,-3,6),'neck01':(-6,3,-12),'head':(-7,4,-16),'upperleg01.L':(-16,-14,20),'lowerleg01.L':(18,0,0),'upperleg01.R':(12,12,-14),'lowerleg01.R':(10,0,0),'foot.L':('welt',(0,0,28)),'foot.R':('welt',(0,0,-34)),'upperarm01.L':(18,30,8),'lowerarm01.L':(-28,10,0),'upperarm01.R':(-26,-22,-10),'lowerarm01.R':(-34,14,20),**faust('R',(66,92,62)),**faust('L',(66,92,62))}
    if ritt:
        w_=ritt.get('breit',44);HA={'spine05':(6,0,4),'spine04':(4,0,3),'spine03':(2,0,3),'spine02':(0,0,3),'neck01':(-4,0,8),'head':(-6,0,16),'upperleg01.L':(-62,0,w_),'lowerleg01.L':(78,0,0),'upperleg01.R':(-62,0,-w_),'lowerleg01.R':(78,0,0),'foot.L':('welt',(0,0,w_*.55)),'foot.R':('welt',(0,0,-w_*.55)),'upperarm01.L':(-22,24,-8),'lowerarm01.L':(-48,0,-34),'upperarm01.R':(-40,-8,-24),'lowerarm01.R':(-34,14,20),**faust('R',(66,92,62)),**faust('L',(66,92,62))}
        if ritt.get('lenker'):# Hände an einem Lenker, Beine nach vorn
            HA.update({'spine05':(10,0,0),'spine04':(6,0,0),'spine03':(4,0,0),'spine02':(2,0,0),'neck01':(-8,0,12),'head':(-10,0,22),'upperarm01.L':(-52,22,0),'lowerarm01.L':(-26,0,-6),'upperarm01.R':(-52,-22,0),'lowerarm01.R':(-26,0,6),'upperleg01.L':(-78,0,w_),'lowerleg01.L':(58,0,0),'upperleg01.R':(-78,0,-w_),'lowerleg01.R':(58,0,0)});HA=MH.griff_richten(B_REG,HA,'R',(1,.15,.1));HA=MH.griff_richten(B_REG,HA,'L',(-1,.15,.1))
        else:HA=MH.griff_richten(B_REG,HA,'R',(-.45,-.55,.75));HA=MH.griff_richten(B_REG,HA,'L',(-.8,-.1,.35))
    else:HA=MH.fuss_boden(B_REG,HA,'L');HA=MH.griff_richten(B_REG,HA,'R',(.35,-.75,.45));HA=MH.griff_richten(B_REG,HA,'L',(.75,.35,-.35))
    f=koerper(B_REG,HA,'#e2b493' if not c_ else '#bf8f74','#b87462' if not c_ else '#955248',h);kopf_b_haar(f,art);k,X,r=f.m.kopf,f.X,f.r;Z=X[...,2];g,gs,gg=f.g,f.gs,f.gg
    stahl_=buckel(mat('#8a90a0',.95,.25,.1,8,.8,'#ffffff',.6,'#0a0a10',.08),15,.06);dunkel=mat('#17151f',.7,.3,.15,8,.85,'#7a78a0',.6,'#030206',.12,coat=.3);led=mat('#15131a',0,.42,.25,16,.5,'#6a6680',.6,'#020203',.1,coat=.15);anzug=mat('#1c1b24',0,.6,.12,20,.3,'#5a5870',.5,'#030306',.08);mant=gewebe(mat('#1b1a26',0,.62,.12,6,.5,'#5c5880',.55,'#010103',.1,sheen=.2),150,.18);futter=mat('#4a1c8a',0,.55,.12,6,.3,'#a070ff',.5,'#10042a',.1,sheen=.3);gl=leucht('#8a2cff',3.0,'#e8ccff');f.gl=gl;import tiere3;schat=tiere3.riss('#120c1e',2.6,.028,3.2,'#8a30ff',ro=.3,bump=.3,bs=8,kante=.8,kc='#7a6ab0',dreck=.6,dc='#020106',var=.1,coat=.4)
    if c_:stahl_=buckel(mat('#6c707c',.95,.3,.14,9,.95,'#f4f6ff',.65,'#08080c',.12),15,.08);dunkel=buckel(mat('#2a2933',.9,.34,.18,9,1.0,'#b8b8d4',.6,'#050508',.14),14,.1);led=buckel(mat('#2c211e',0,.48,.35,12,.7,'#8a6a5a',.7,'#070302',.16,coat=.1),60,.3,d=.007);anzug=gewebe(mat('#2a2a33',0,.85,.2,14,.3,'#6a6878',.5,'#050508',.12),170,.3);mant=buckel(mat('#23222b',0,.46,.3,7,.8,'#8a889c',.6,'#040407',.16,coat=.12),48,.28,d=.008);futter=gewebe(mat('#3c1a66',0,.6,.12,6,.3,'#a070ff',.5,'#0c031e',.14,sheen=.3),150,.2)
    hals=k['neck01'][2];O=np.array(k['spine02']);ax=nm(np.array(k['spine01'])-np.array(k['spine05']));vorn=nm(f.m.R['spine02']@np.array((0,-1,0)));vorn=nm(vorn-ax*(vorn@ax));seit=np.cross(ax,vorn);u=(X-O)@ax;w=(X-O)@seit;t=(X-O)@vorn;kopfab=(X-np.array(k['neck01']))@ax-.02+.5*np.clip((X-np.array(k['neck01']))@vorn,0,.3)
    hand=lambda s,b,v_=.05:(lambda wr,el:np.where(np.linalg.norm(X-(wr+nm(wr-el)*.35),axis=-1)<.55,(X-(wr-nm(wr-el)*b))@nm(wr-el),-1))(np.array(k['wrist.'+s]),np.array(k['lowerarm01.'+s]))
    fa=falten(X,[((.35,.1,1),.23,.3,0),((-.4,.25,1),.33,.35,.4),((1,.3,.35),.46,.3,.2)],.016)
    # Anzug und Hose
    G=np.maximum.reduce([gg-.028-fa*np.clip((k['spine05'][2]-.1-Z)*5,.15,1),kopfab-.06,hand('L',.05),hand('R',.05),-(Z-.35)]);f.netz(G,anzug)
    # Brustpanzer aus Lederstreifen, Gurte
    for i,(z0,z1) in enumerate(((-.62,-.46),(-.44,-.28),(-.26,-.10))):f.platte(np.maximum.reduce([np.maximum(z0-u,u-z1),np.abs(w)-.36,-t]),.05,led,None,.01,gs,.03)
    f.platte(np.maximum.reduce([-.06-u,u-.34-.12*np.abs(w),np.abs(w)-.44,-t,.32-np.minimum.reduce([np.linalg.norm(X-np.array(k['upperarm01.'+s]),axis=-1) for s in'LR'])]),.055,dunkel,stahl_,.008,gf(g,2.6),.035)
    P=f.auf([O+ax*.12+vorn*.6],.075,gs)[0];e=leer(Matrix.Translation(V(P))@V(tuple(vorn)).to_track_quat('Z','X').to_matrix().to_4x4(),r);kristall((0,0,-.03),.06,.09,gl,e,(0,0,0),6,.4);torus(.075,.014,stahl_,e,T(0,0,0),24,7)
    bz=k['spine05'][2]+.08
    for i,(dz,ks,b) in enumerate(((0,.0,.05),(-.15,.35,.035),(-.13,-.3,.035))):f.platte(np.maximum(np.abs(Z-bz-dz-ks*(X[...,0]-k['spine05'][0]))-b,np.abs(X[...,0]-k['spine05'][0])-.62),.075+.012*i,led,stahl_ if i==0 else None,.006,gs,.03)
    P=f.auf([np.array((k['spine05'][0],k['spine05'][1]-1,bz))],.1,gs)[0];e=leer(T(*P),r);platte2d([(-.08,-.06),(-.1,0),(-.08,.06),(.08,.06),(.1,0),(.08,-.06)],.03,stahl_,.01,e)
    # Mantel oben: Rumpf und Ärmel, vorn offen
    offen=.16+.18*np.clip(u+.1,0,1)+.05*np.clip(-u-.2,0,1);man=np.maximum.reduce([gf(gg,1.2)-.075-fa*1.25,kopfab+.05,np.where(t>.0,offen-np.abs(w),-1),-(u+.60),hand('L',.14),np.where(np.linalg.norm(X-np.array(k['lowerarm01.R']),axis=-1)<9,-1,-1)])
    rarm=f.feld(f.glied(k['lowerarm01.R'],k['wrist.R'],-.1,1.6,1.0));man=np.maximum(man,-rarm);f.netz(np.maximum(man,-(gf(gg,1.2)-.045-fa*1.25)),mant)
    # Mantelsaum vorn
    for s_ in(-1,1):
        L_=[]
        for u_ in np.linspace(-.58,.42,12):L_.append(O+ax*u_+seit*s_*(.165+.18*max(0,u_+.1)+.05*max(0,-u_-.2))+vorn*.6)
        f.linie(L_,.092,.013,stahl_,.7,gs,2)
    # Mantelschöße
    nx,nz=54,40;c=O-ax*.55;ph=np.linspace(2.62,-2.62,nx);top=np.array([c+seit*sin(p)*.42*-1-vorn*cos(p)*.34*1 for p in ph]);top=f.auf(top,.085,gs);P=np.zeros((nz,nx,3));aus_=nm((top-c)*np.array((1,1,0)));
    for i in range(nz):q=i/(nz-1);P[i]=top+aus_*(.1*q+.62*q*q)[...] if 0 else top+aus_*(.12*q+.55*q**1.4)*(1+.10*np.sin(ph*9)[:,None])+np.array((0,0,-1))*2.05*q+np.array((.25,.35,0))*q*q
    o=bahn(P,mant);kg=gs-.05
    if ritt:# Tierrücken als Auflage
        yb=X[...,1];kg=np.minimum(kg,np.sqrt((X[...,0]/1.0)**2+((X[...,2]-(k['spine05'][2]-1.02))/.72)**2)-1+0*yb);kg=np.maximum(kg,yb-(f.hi[1]-.1))
    kol=f.netz(kg,mant);kol.hide_render=True;tuchwurf(o,range(nx),[kol],30,.3,(620,(-6,-4,2.4),(1,.55,.30),3) if not ritt else (300,(-2,-6,2.4),(.3,1,.12),3),12,.5,dichte=.025);bpy.data.objects.remove(kol);v=np.array([p.co[:] for p in o.data.vertices]).reshape(nz,nx,3);verdicken(o,.022,1,futter)
    for L_ in(v[:,0],v[:,-1],v[-1]):rohr([tuple(p) for p in L_[::2]]+[tuple(L_[-1])],.012,stahl_,6,r,None,2)
    # Kragen
    n=34;ph=np.linspace(-2.45,2.45,n);kn=np.array(k['neck01'])-ax*.06;K_=np.zeros((7,n,3))
    for i in range(7):q=i/6;K_[i]=np.array([kn+(-vorn*cos(p)*(.27+.10*q)+seit*sin(p)*(.29+.13*q))+ax*(q*(.40-.10*abs(p)/2.45)+.02) for p in ph])
    o=bahn(K_,mant);verdicken(o,.03,1,futter);rohr([tuple(p) for p in K_[-1]],.013,stahl_,6,r,None,2);[rohr([tuple(p) for p in K_[:,j]],.013,stahl_,6,r,None,2) for j in(0,-1)]
    # rechter Arm: Schattenpanzer
    sh,el,wr=[np.array(k[b+'.R']) for b in('upperarm01','lowerarm01','wrist')];f.platte(f.glied(el,wr,.05,.97,.7),.06,schat,stahl_,.008,gs)
    for i in range(4):q=el+(wr-el)*(.18+.2*i);au=nm(np.array((-1,.25,.35)));p=f.auf([q+au*.4],.06,gs)[0];horn_(tuple(p),tuple(p+au*.12+nm(el-wr)*.06),tuple(p+au*.2+nm(el-wr)*.24),.05,r,dunkel)
    d=nm(el-sh)
    for i in range(3):
        R0=.27-.018*i;z_=nm(np.array((-.75+.2*i,0,.65-.25*i)));e_=leer(Matrix.Translation(V(sh+d*(.12*i)+np.array((-.03,0,.03))))@V(tuple(z_)).to_track_quat('Z','X').to_matrix().to_4x4(),r);prof=[(max(1e-5,R0*sin(a)),R0*.9*cos(a)) for a in np.linspace(1.35,0 if i==0 else .75,9)];drehk(prof,schat if i%2==0 else dunkel,40,0,e_,T(s=(1,1.12,1)),deckel=False);torus(prof[0][0],.011,stahl_,e_,T(0,0,prof[0][1],s=(1,1.12,1)),40,7)
    # Beine
    for s in'LR':
        hu,kn_,an=k['upperleg01.'+s],k['lowerleg01.'+s],k['foot.'+s];vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));schuh(f,s,led,mat('#0a090c',0,.8,.2),stahl_,.0,.80);[f.platte(f.feld(f.glied(kn_,an,t0,t0+.05,.7)),.075,dunkel,None,.01,gs,.04) for t0 in(.32,.52,.72)];[kugel(tuple(f.auf([np.array(kn_)*(1-t0-.025)+np.array(an)*(t0+.025)+vr*.5],.08,gs)[0]),.03,stahl_,r,n=12) for t0 in(.32,.52,.72)]
        MK=Matrix(np.vstack([np.stack([np.cross(nm(np.array(an)-np.array(kn_)),vr),-vr,nm(-(np.array(an)-np.array(kn_))),np.array(kn_)+vr*.13],1),[0,0,0,1]]).tolist());e=leer(MK,r);platte2d([(-.1,-.16),(-.13,.02),(-.07,.16),(0,.22),(.07,.16),(.13,.02),(.1,-.16),(0,-.24)],.05,dunkel,.02,e);platte2d([(-.05,-.1),(-.06,.02),(0,.13),(.06,.02),(.05,-.1),(0,-.15)],.06,stahl_,.012,e,T(0,-.01,0))
    f.platte(f.glied(k['upperleg01.R'],k['lowerleg01.R'],.42,.5,.7),.05,led,None,.01,gs,.03)
    handschuh(f,'L',led,None,stahl_);handschuh(f,'R',schat,dunkel,stahl_)
    # Dolche
    f.flamme=[]
    kl_=mat('#1a1430',.8,.18,.08,8,.8,'#c8a8ff',.6,'#040208',.06)
    for s,L in(('R',1.0 if not ritt else 1.35),('L',1.0))[:(0 if ritt.get('lenker') else 1) if ritt else 2]:
        c,a,_=f.m.griff(s);M=Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4();dolch(M,L,kl_,stahl_,led,gl,r);f.flamme.append((c+a*.18,c+a*L*.97))
    return f

figur_c=lambda h=.022:figur_b(h,'c')
def reiter_auf(sitz,skal=.74,h=.026,breit=44,dreh=0,art='c',**kw):# Schattenjäger auf ein Reittier setzen: sitz = Punkt auf dem Sattel
    vor=set(bpy.data.objects);f=figur_b(h,art,dict(breit=breit,**kw));p=np.array(f.m.kopf['spine05'])+np.array((0,.02,-.36));M=Matrix.Translation(V(sitz))@Matrix.Rotation(dreh,4,'Z')@Matrix.Scale(skal,4)@Matrix.Translation(V(-p))
    for o in [o for o in bpy.data.objects if o not in vor and o.parent is None]:o.matrix_world=M@o.matrix_world
    f.sitzM=M;f.flamme=[(np.array(M@V(a)),np.array(M@V(b))) for a,b in f.flamme];return f
