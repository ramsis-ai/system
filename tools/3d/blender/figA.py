from haar import *;from schatten import horn_,vflamm;import bl
U=bl.rnd.uniform;S=bl.rnd.seed
def nur(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def zaehne(par,L_,m):[horn_(tuple(a),tuple(V(a).lerp(V(b),.55)+V((0,-.015,0))),tuple(b),q,par,m) for a,b,q in L_]
def hornr(P,r_,m,par,ring=14,tiefe=.07,n=14,spitz=.02):return rohr(P,lambda t:(r_*(1-t)**.75+spitz)*(1+tiefe*(1-t)*abs(sin(t*pi*ring))),m,n,par,None,10)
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
def schuppenhaut(c,rand,gross=9,ro=.42,tief=.035,glanz=.15,metall=0,var=.35,glut=None):# Reptilienhaut: Zellen mit gewölbten Schuppen, dunklen Fugen und Farbe je Schuppe; Grundfarbe aus 'col'
    m=bpy.data.materials.new('schuppe');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=ro;b.inputs['Metallic'].default_value=metall;b.inputs['Coat Weight'].default_value=glanz;b.inputs['Coat Roughness'].default_value=.25;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.6;L.new(tc.outputs['Object'],no.inputs['Vector']);wx=N.new('ShaderNodeMix');wx.data_type='RGBA';wx.inputs[0].default_value=.05;L.new(tc.outputs['Object'],wx.inputs[6]);L.new(no.outputs['Color'],wx.inputs[7])
    def ma(op,a,bb):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,v in enumerate((a,bb)):
            if hasattr(v,'node'):L.new(v,q.inputs[i])
            else:q.inputs[i].default_value=v
        return q.outputs[0]
    def mr(v,a,bb,c0,d):q=N.new('ShaderNodeMapRange');q.interpolation_type='SMOOTHSTEP';L.new(v,q.inputs[0]);[setattr(q.inputs[i],'default_value',x) for i,x in((1,a),(2,bb),(3,c0),(4,d))];return q.outputs[0]
    def vo(sk,f):q=N.new('ShaderNodeTexVoronoi');q.feature=f;q.inputs['Scale'].default_value=sk;q.inputs['Randomness'].default_value=.72;L.new(wx.outputs[2],q.inputs['Vector']);return q
    e1,f1,e2=vo(gross,'DISTANCE_TO_EDGE'),vo(gross,'F1'),vo(gross*3.3,'DISTANCE_TO_EDGE');h1=mr(e1.outputs['Distance'],0,.22,0,1);dom=mr(f1.outputs['Distance'],0,.75,1,0);h2=mr(e2.outputs['Distance'],0,.2,0,1);hh=ma('ADD',ma('ADD',ma('MULTIPLY',h1,.75),ma('MULTIPLY',dom,.45)),ma('MULTIPLY',h2,.10));bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=tief;L.new(hh,bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    at=N.new('ShaderNodeAttribute');at.attribute_name='col';hs=N.new('ShaderNodeSeparateColor');L.new(f1.outputs['Color'],hs.inputs[0]);he=mr(hs.outputs[0],0,1,1-var,1+var)
    def mix(t,f,a,c_):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=t
        for i,v in((0,f),(6,a),(7,c_)):
            if hasattr(v,'node'):L.new(v,q.inputs[i])
            elif i==0:q.inputs[0].default_value=v
            else:q.inputs[i].default_value=(*lin(v),1)
        return q.outputs[2]
    vm=N.new('ShaderNodeCombineColor');[L.new(he,vm.inputs[i]) for i in range(3)];col=mix('MULTIPLY',1,mix('MULTIPLY',1,at.outputs['Color'],c),vm.outputs[0]);col=mix('MIX',mr(e1.outputs['Distance'],0,.10,.85,0),col,rand);ao=N.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.35;ao.samples=4;col=mix('MULTIPLY',.8,col,ao.outputs['Color']);ge=N.new('ShaderNodeNewGeometry');col=mix('MIX',mr(ge.outputs['Pointiness'],.505,.57,0,.45),col,'#cfc4bc');L.new(col,b.inputs['Base Color'])
    if glut:# Glut in den Fugen, gesteuert über Alpha von 'col'
        b.inputs['Emission Color'].default_value=(*lin(glut),1);L.new(ma('MULTIPLY',mr(e1.outputs['Distance'],0,.09,5,0),at.outputs['Alpha']),b.inputs['Emission Strength'])
    return m
def flughaut(c,c2,adern=5,durch=.5,rau=.55):# Flughaut: durchscheinend, mit Adern
    m=bpy.data.materials.new('haut');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rau;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.4;no.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],no.inputs['Vector']);wx=N.new('ShaderNodeMix');wx.data_type='RGBA';wx.inputs[0].default_value=.22;L.new(tc.outputs['Object'],wx.inputs[6]);L.new(no.outputs['Color'],wx.inputs[7]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=adern;L.new(wx.outputs[2],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(v.outputs['Distance'],r.inputs[0]);[setattr(r.inputs[i],'default_value',x) for i,x in((1,0),(2,.022),(3,.55),(4,0))];at=N.new('ShaderNodeAttribute');at.attribute_name='col'
    def mix(t,f,a,c_):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=t
        for i,x in((0,f),(6,a),(7,c_)):
            if hasattr(x,'node'):L.new(x,q.inputs[i])
            elif i==0:q.inputs[0].default_value=x
            else:q.inputs[i].default_value=(*lin(x),1)
        return q.outputs[2]
    col=mix('MIX',no.outputs[0],c,c2);col=mix('MIX',r.outputs[0],col,mixc(c2,'#000000',.55));col=mix('MULTIPLY',1,col,at.outputs['Color']);L.new(col,b.inputs['Base Color']);t=N.new('ShaderNodeBsdfTranslucent');L.new(col,t.inputs[0]);ms=N.new('ShaderNodeMixShader');ms.inputs[0].default_value=durch;L.new(b.outputs[0],ms.inputs[1]);L.new(t.outputs[0],ms.inputs[2]);o=[x for x in N if x.type=='OUTPUT_MATERIAL'][0];L.new(ms.outputs[0],o.inputs[0]);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.03;hh=N.new('ShaderNodeMath');hh.operation='ADD';L.new(r.outputs[0],hh.inputs[0]);L.new(no.outputs[0],hh.inputs[1]);L.new(hh.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);L.new(bp.outputs[0],t.inputs['Normal']);return m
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
def zusatz_a(f,art,O,ax,vorn,seit,gb,gs,g):# Waffenrock, Waffen und Schmuck für Königreich, Lava, Drachenritter
    k,X,r=f.m.kopf,f.X,f.r;s_=f.stoffe;bz=k['spine05'][2];kn=np.array(k['neck01'])
    # Waffenrock vorn und hinten
    st=gewebe(mat({'koenig':'#1c3a7a','lava':'#2a0e0a','drache':'#2a1014','wild':'#4a3018','masch':'#3a2216','neon':'#10111a','schatten':'#0e0a16'}[art],0,.86,.35,6,.4,{'koenig':'#7a9ae0','lava':'#a04a2c','drache':'#a05048','wild':'#a8804c','masch':'#9a6a44','neon':'#5a60a0','schatten':'#5a4a8a'}[art],.6,'#040408',.18),130,.3);c0=np.array(k['spine05'])
    for sg in(1,-1):
        nz,nx=30,18;P=np.zeros((nz,nx,3));b0=.30;top=f.auf([c0+np.array((0,0,.02))+(vorn*sg*.6)+seit*x*b0 for x in np.linspace(-1,1,nx)],.15,gs)
        for i in range(nz):q=i/(nz-1);P[i]=top+np.array((0,0,-1.32))*q+(vorn*sg)*(.10*q)+seit*np.linspace(-1,1,nx)[:,None]*.06*q
        P[-1,:,2]-=.16*(1-np.abs(np.linspace(-1,1,nx)));o=bahn(P,st);kol=f.netz(gs-.10,st);kol.hide_render=True;tuchwurf(o,range(nx),[kol],24,.45,(30 if sg>0 else 3,(-5,-4,2),(1,.5,.1),2),16,1.2,dichte=.03);bpy.data.objects.remove(kol);v=np.array([p.co[:] for p in o.data.vertices]).reshape(nz,nx,3);verdicken(o,.022);[rohr([tuple(p) for p in L_],.012,s_['gold'],6,r,None,2) for L_ in(v[:,0],v[:,-1],v[-1])]
        if sg>0 and art=='koenig':# Wappen: Krone
            m_=v[9:16,nx//2];c=m_.mean(0)+vorn*.03;e=leer(Matrix.Translation(V(tuple(c)))@Matrix(np.vstack([np.stack([seit*-1 if 0 else np.cross(vorn*-1,(0,0,1)),-vorn,np.array((0,0,1.)),(0,0,0)],1),[0,0,0,1]]).tolist()),r);platte2d([(-.13,-.08),(-.16,.10),(-.08,.02),(0,.15),(.08,.02),(.16,.10),(.13,-.08)],.014,s_['gold'],.004,e)
    e=lambda p,z:leer(Matrix.Translation(V(tuple(p)))@V(tuple(z)).to_track_quat('Z','X').to_matrix().to_4x4(),r);p=f.auf([O+ax*.10+vorn*.7],.13,gb)[0]
    if art=='koenig':
        q=e(p,vorn);torus(.15,.022,s_['gold'],q,T(0,0,.0),40,9);[platte2d([(-.05,-.10),(-.065,.05),(0,.15),(.065,.05),(.05,-.10)],.03,s_['gold'],.008,q,T(.0,0,.0,pi/2,0,a)@T(0,0,.03)) for a in (0,)] if 0 else 0;kristall((0,0,-.02),.075,.08,s_['gl'],q,(0,0,0),6,.4);[horn_((.13*cos(a),.13*sin(a),0),(.19*cos(a),.19*sin(a),.01),(.25*cos(a),.25*sin(a),.0),.03,q,s_['gold']) for a in np.arange(8)*pi/4]
    if art=='lava':
        q=e(p,vorn);nur(kugel((0,0,-.02),.115,s_['gl'],q,(1,1,.55),24));rg=np.random.default_rng(12)
        for i in range(11):w_=i*2*pi/11+rg.uniform(-.16,.16);l=rg.uniform(.10,.17) if i%2 else rg.uniform(.22,.34);hornr([(.115*cos(w_),.115*sin(w_),-.05),((.13+l*.45)*cos(w_),(.13+l*.45)*sin(w_),.050),((.13+l)*cos(w_+.12),(.13+l)*sin(w_+.12),.015)],.058-.018*(i%2),s_['dunkel'],q,2,.06,6,.004)
        for w_ in np.arange(4)*pi/2+.5:hornr([(.15*cos(w_),.15*sin(w_),-.02),(.12*cos(w_),.12*sin(w_),.085),(.045*cos(w_),.045*sin(w_),.085)],.026,s_['gold'],q,1,0,7,.004)
        punktlicht(tuple(p+vorn*.35),10,'#ff6a1c',.12)
        for s,o in(('L',1),('R',-1)):
            sh=np.array(k['upperarm01.'+s])
            for i,(x,y,z,l) in enumerate(((.10,-.05,.26,.62),(.26,-.12,.16,.46),(.20,.12,.18,.50),(-.04,.04,.30,.40))):p0=sh+np.array((o*x,y,z));hornr([tuple(p0-np.array((o*.05,0,.08))),tuple(p0+np.array((o*l*.30,y*.4,l*.42))),tuple(p0+np.array((o*l*.36,y*.7,l*1.0)))],.085-.01*i,s_['dunkel'],r,6,.06,10,.008)
            for i in range(3):w=np.array(k['lowerarm01.'+s])*(1-.25*i-.15)+np.array(k['wrist.'+s])*(.25*i+.15);d=nm(np.array(k['lowerarm01.'+s])-np.array(k['wrist.'+s]));a=nm(np.array((o,.3,.25)));q_=f.auf([w+a*.4],.05,gs)[0];hornr([tuple(q_-a*.03),tuple(q_+a*.09+d*.05),tuple(q_+a*.14+d*.24)],.045,s_['dunkel'],r,3,.03,9,.005)
        # Hörnerkrone
        for o in(-1,1):
            for i,(x,y,z,dx,dy,dz) in enumerate(((.62,-.62,10.72,.55,-.05,.85),(.40,-1.05,10.88,.18,-.22,.62),(.74,-.25,10.50,.75,.25,.45))):
                P=f.ruhe(np.array([(o*x*.92,y,z-.10),(o*(x+dx*.35),y+dy*.4,z+dz*.35),(o*(x+dx*.62),y+dy*.8,z+dz)])-np.array((0,0,11.10-f.top)));hornr([tuple(p_) for p_ in P],.040-.006*i,s_['dunkel'],r,6,.06,10,.004)
        P=f.ruhe(np.array([(.80*sin(a),-.60-1.10*cos(a),10.42+.10*cos(a)) for a in np.linspace(-pi,pi,40)])-np.array((0,0,11.10-f.top)));rohr([tuple(p_) for p_ in P],.030,s_['stahl'],9,r,None,2,True,.6)
        c,a,n_=f.m.griff('R');L=(c[2]-.02)/max(.3,a[2]) if 0 else 2.35;q=V(tuple(-a)).to_track_quat('Z','X').to_matrix().to_4x4();M=Matrix.Translation(V(tuple(c+a*.10)))@q;hm=leer(M,r);hs=mat('#1c1210',0,.7,.5,9,.6,'#6a4a3c',.7,'#040101',.2);LH=(c[2]+a[2]*.10-.42)/max(.3,a[2]);rohr([(0,0,-.55),(0,0,LH)],.040,hs,12,hm,None,1);[torus(.048,.012,s_['gold'],hm,T(0,0,z),18,7) for z in(-.52,-.1,.2,.5,LH-.45)]
        for z_,s0 in((0,1),):F=Feld();F.b((0,0,0),(1.02,.50,.56),(0,0,0),.06,0,0,0);F.b((0,0,0),(.52,.58,.64),(0,0,0),.05,.04,0,0);F.h((1,.35,.25),.47,.03);F.h((-1,-.3,.3),.47,.03);F.h((1,-.4,-.3),.48,.03);F.h((-1,.4,-.3),.48,.03);F.netz((-.65,-.45,-.45),(.65,.45,.45),.018,s_['stahl'],None,None,hm,T(0,0,LH+.06))
        [nur(torus(.30,.020,s_['gl'],hm,T(x,0,LH+.06,0,pi/2,0),4,8)) for x in(-.27,.27)];punktlicht(tuple(M@V((0,-.5,LH))),12,'#ff6a1c',.15)
    if art=='drache':
        # Drachenkopf auf der linken Schulter, Flügeldorn rechts
        sh=np.array(k['upperarm01.L']);F=Feld();F.e((0,.10,.02),(.24,.26,.21),k=.08,mir=0);F.k((0,-.10,.0),(0,-.46,-.05),.175,.10,.08,0,0);F.k((.08,-.24,.14),(.21,.02,.18),.045,.065,.05);F.e((.145,-.14,.055),(.07,.07,.05),(0,0,.35),k=.02,op=1);F.e((.05,-.52,.0),(.022,.04,.022),k=.015,op=1);F.k((0,.0,-.16),(0,-.38,-.20),.10,.055,.06,0,0);F.b((0,-.34,-.115),(.36,.44,.030),(.12,0,0),.005,.015,1,0);M=Matrix.Translation(V(tuple(sh+np.array((.14,-.02,.22)))))@Euler((.25,.15,.75)).to_matrix().to_4x4();F.netz((-.36,-.72,-.36),(.36,.45,.40),.0135,s_['gold'],None,None,r,M);e2=leer(M,r)
        for o in(-1,1):nur(kugel((o*.14,-.135,.055),.036,s_['gl'],e2,n=14));hornr([(o*.13,.12,.15),(o*.26,.36,.30),(o*.28,.62,.26)],.062,s_['dunkel'],e2,9);zaehne(e2,[((o*(.045+.02*i),-.47+.085*i,-.095),(o*(.045+.022*i),-.48+.085*i,-.165),.016) for i in range(5)],mat('#d8c8a0',0,.4))
        sh=np.array(k['upperarm01.R']);[hornr([tuple(sh+np.array((-.05-.12*i,-.08+.10*i,.28-.05*i))),tuple(sh+np.array((-.22-.14*i,-.05+.16*i,.52-.08*i))),tuple(sh+np.array((-.30-.18*i,.05+.24*i,.86-.16*i)))],.075-.012*i,s_['dunkel'],r,7,.06,11,.006) for i in range(3)]
        # offener Drachenhelm
        q=lambda P:f.ruhe(np.array(P,float)+np.array((0,0,f.top-11.10)));M_=f.m.M['head'];ru=f.m.ruhe
        P_=f.X.reshape(-1,3);A=M_;lo=(P_/MH.SK+np.array((0,0,f.m.z0))-A[:3,3])@A[:3,:3];lo=lo-np.array((0,0,f.top-11.10));lx,ly,lz=[lo[:,i].reshape(X.shape[:3]) for i in range(3)];offen_=np.minimum(np.minimum(.52-np.abs(lx),10.42-.25*np.abs(lx)-lz),-.75-ly);dh=np.sqrt((lx/.98)**2+((ly+.60)/1.28)**2+((lz-10.05)/1.22)**2)-1;H_=np.maximum.reduce([np.abs(dh*.24)-.018,offen_*MH.SK,(9.15-lz)*MH.SK,(-(ly+1.05)-(lz-9.3)*2.0)*MH.SK*0-1]);f.netz(H_,s_['stahl']);f.netz(np.maximum(np.maximum(np.abs(dh*.24)-.034,np.abs(offen_*MH.SK)-.016),(9.15-lz)*MH.SK),s_['gold']);f.netz(np.maximum.reduce([np.abs(dh*.24-.02)-.035,np.abs(lx)*MH.SK-.022,(-.2-(lz-10.35))*MH.SK]),s_['gold'])
        for o in(-1,1):hornr([tuple(p_) for p_ in q([(o*.80,-.55,10.55),(o*1.35,-.20,10.95),(o*1.55,.45,11.35),(o*1.35,.95,12.0)])],.055,s_['dunkel'],r,16);hornr([tuple(p_) for p_ in q([(o*.92,-.35,10.05),(o*1.30,.10,10.05),(o*1.40,.60,10.25)])],.034,s_['dunkel'],r,9);hornr([tuple(p_) for p_ in q([(o*.40,-1.62,10.55),(o*.46,-1.85,10.85),(o*.42,-1.80,11.20)])],.022,s_['gold'],r,3)
        c,a,n_=f.m.griff('R');q=V(tuple(-a)).to_track_quat('Z','X').to_matrix().to_4x4();M=Matrix.Translation(V(tuple(c)))@q@T(0,0,0,pi,0,0);hm=leer(M,r);U_=(c[2]-.03)/max(.3,a[2]);hs=mat('#1c1014',0,.55,.4,9,.6,'#7a4a4c',.7,'#040102',.2);rohr([(0,0,-U_),(0,0,1.25)],.036,hs,12,hm,None,1);[torus(.042,.011,s_['gold'],hm,T(0,0,z),18,7) for z in(-U_+.12,-.35,.35,0.7,0.95,1.15)]
        platte2d([(-.05,1.15),(-.17,1.35),(-.13,1.65),(-.085,1.95),(0,2.45),(.085,1.95),(.13,1.65),(.17,1.35),(.05,1.15)],.045,mat('#a8acb8',.95,.2,.1,9,.7,'#ffffff',.6,'#101018',.08),.02,hm);platte2d([(-.028,1.30),(-.03,1.90),(0,2.20),(.03,1.90),(.028,1.30)],.055,s_['gl'],.002,hm);[platte2d([(o*.05,1.18),(o*.20,1.10),(o*.42,1.26),(o*.52,1.62),(o*.36,1.42),(o*.16,1.32)] if o>0 else [(o*.05,1.18),(o*.16,1.32),(o*.36,1.42),(o*.52,1.62),(o*.42,1.26),(o*.20,1.10)],.04,s_['gold'],.012,hm) for o in(-1,1)]
        o=bahn(np.array([[tuple(np.array(M@V((.045,-.0,1.05-.42*j/9)))+np.array((.62*i/14,.05*sin(i*.8)+.02*i/14,-.10*(i/14)**2+.03*sin(i*.7+j*.3)))) for i in range(15)] for j in range(10)]),gewebe(mat('#6a1418',0,.85,.3,6,.3,'#d06058',.6,'#0c0203',.16),140,.3));verdicken(o,.014)
def fell_(P,N,D,l,c0,c1,seed=1,dick=.0040,k=7,steh=.45,buesch=.55,fall=.35):# kurzer Pelz auf beliebigen Punkten: Wurzel, Normale, Richtung, Länge
    from tierkit import fellmat
    rg=np.random.default_rng(seed);n=len(P);d=nm(nm(D)+N*steh+rg.normal(0,.16,(n,3)));l=(np.broadcast_to(l,n)*rg.uniform(.7,1.2,n))[:,None,None];t=np.linspace(0,1,k)[None,:,None];H=P[:,None]+d[:,None]*l*t+np.array((0,0,-fall))*t**2*l;gi=cKDTree(P[:max(1,n//14)]).query(P)[1];H=H+(H[gi]-H)*buesch*t;C=np.array(lin(c0))+(np.array(lin(c1))-np.array(lin(c0)))*np.clip(rg.normal(.4,.3,(n,1)),0,1);o=straehnen(H,dick*rg.uniform(.7,1.2,n),fellmat(),.15);a=o.data.attributes.new('farbe','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[C,np.ones(n)].astype('f').ravel());return o
def wild_zusatz(f,O,ax,vorn,seit,gb,gs,g):# Rüstung der Wildnis: Fell, Leder, Holz, Knochen
    from tierkit import knochenmat,federmat,federn3
    k,X,r=f.m.kopf,f.X,f.r;s_=f.stoffe;bn=knochenmat('#6e5f44','#c8b68e');rg=np.random.default_rng(21);f.akz='#ffb060';f.licht=1.35;f.flamme=[]
    # Umhang aus Fell: außen dicht, am Saum lange Haare
    dg=bpy.context.evaluated_depsgraph_get();me=f.mantel.evaluated_get(dg).to_mesh();n=len(me.vertices);V_=np.empty(n*3,'f');me.vertices.foreach_get('co',V_);V_=V_.reshape(-1,3).astype(float);me.calc_loop_triangles();T_=np.empty(len(me.loop_triangles)*3,'i');me.loop_triangles.foreach_get('vertices',T_);T_=T_.reshape(-1,3);a=V_[T_];nn=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]);A=np.linalg.norm(nn,axis=1);nn=nn/(A[:,None]+1e-9);j=rg.choice(len(T_),46000,p=A/A.sum());u=rg.random((46000,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);P=a[j,0]+(a[j,1]-a[j,0])*u[:,:1]+(a[j,2]-a[j,0])*u[:,1:];N=nn[j];fell_(P,N,np.tile((.10,.10,-1.),(len(P),1)),.17,'#3a2412','#8a6238',3,.0042,steh=.35)
    # Pelzkragen, breit über beide Schultern
    n0=np.array(k['neck01']);w_=np.linspace(-2.35,2.35,70);bog=np.stack([n0+np.array((.68*sin(x),.0+.46*cos(x),.13-.20*abs(sin(x))**2-.46*max(0,-cos(x)))) for x in w_]);n=30000;j=rg.integers(0,69,n);u=rg.random((n,1));c=bog[j]*(1-u)+bog[j+1]*u;ta=nm(bog[j+1]-bog[j]);q=nm(np.cross(ta,rg.normal(size=(n,3))));q[:,2]=np.abs(q[:,2])*.7+q[:,2]*.3;q=nm(q);aw=nm((c-n0)*np.array((1,1,0)));fell_(c+q*.13,q,aw*.9+np.array((0,0,-.45)),.38,'#4a3018','#b08a58',4,.0046,8,.55,.6)
    kf=Feld();rk=.025+.095*np.clip((2.1-np.abs(w_))*1.6,0,1);[kf.k(tuple(p),tuple(q),a_,b_,.05,0,0) for p,q,a_,b_ in zip(bog,bog[1:],rk,rk[1:])];kf.netz(tuple(bog.min(0)-.2),tuple(bog.max(0)+.2),.02,mat('#2a1a0c',0,.9),par=r)
    # Rippenknochen auf dem Lederpanzer, Zahnkette
    for i in range(4):
        for o in(-1,1):P=f.auf([O+ax*(.16-.155*i+.10*q-.05*q*q)+seit*o*(.05+(.40-.035*i)*q)+vorn*.6 for q in np.linspace(0,1,7)],.150,gb);rohr([tuple(p) for p in P],lambda t:.040*(1-t*.75)+.004,bn,10,r,None,5,True,.7)
    P=f.auf([O+ax*z+vorn*.6 for z in np.linspace(.26,-.42,9)],.150,gb);[kugel(tuple(p),.050,bn,r,(1.1,.7,.85),16) for p in P]
    al=np.linspace(-1,1,15);P=f.auf([O+ax*(.60-.26*(1-x*x))+seit*.33*x+vorn*.6 for x in al],.165,gb);rohr([tuple(p) for p in P],.012,s_['ledd'],7,r,None,3);[hornr([tuple(p),tuple(p-ax*.06+vorn*.03),tuple(p-ax*(.13+.05*(1-abs(x))))],.026,bn,r,1,0,9,.004) for x,p in zip(al,P)]
    # Tierschädel auf der linken Schulter, Holzdornen rechts
    sh=np.array(k['upperarm01.L']);F=Feld();F.e((0,.08,.02),(.21,.24,.17),k=.08,mir=0);F.k((0,-.10,-.01),(0,-.50,-.10),.145,.085,.08,0,0);F.k((.07,-.18,.12),(.19,.0,.13),.040,.055,.05);F.k((.15,-.05,-.08),(.17,.12,-.06),.05,.06,.05);F.e((.125,-.13,.03),(.065,.085,.06),(0,0,.3),k=.02,op=1);F.e((.045,-.53,-.05),(.026,.07,.03),k=.015,op=1);F.e((0,-.2,-.17),(.08,.30,.07),k=.04,op=1,mir=0);M=Matrix.Translation(V(tuple(sh+np.array((.12,-.12,.44)))))@Euler((.30,.10,.70)).to_matrix().to_4x4()@Matrix.Scale(1.15,4);F.netz((-.34,-.72,-.32),(.34,.45,.36),.012,bn,None,None,r,M);e2=leer(M,r);ho=buckel(mat('#2a2018',.05,.45,.5,8,.8,'#a08a68',.8,'#060301',.2),26,.3)
    [hornr([(o*.15,.10,.13),(o*.42,.16,.24),(o*.60,.02,.42),(o*.56,-.20,.62)],.075,ho,e2,16) for o in(-1,1)];zaehne(e2,[((o*(.050+.018*i),-.50+.07*i,-.15),(o*(.052+.019*i),-.51+.07*i,-.22),.018) for i in range(5) for o in(-1,1)],bn)
    sh=np.array(k['upperarm01.R']);[hornr([tuple(sh+np.array((-.04-.12*i,-.10+.10*i,.27-.05*i))),tuple(sh+np.array((-.18-.13*i,-.08+.15*i,.46-.07*i))),tuple(sh+np.array((-.24-.17*i,-.02+.22*i,.70-.14*i)))],.062-.008*i,bn,r,3,.03,10,.006) for i in range(3)]
    # Unterarme: Riemen und Knochen; Schienbeine: Fellstulpen mit Riemen
    for s in'LR':
        el,wr=np.array(k['lowerarm01.'+s]),np.array(k['wrist.'+s]);[reif(f,el,wr,t0,t0+.07,.098,s_['ledd'],None,gs,weit=.4) for t0 in(.20,.45,.70)]
        kn_,an=np.array(k['lowerleg01.'+s]),np.array(k['foot.'+s]);n=15000;t=rg.uniform(.30,.97,n);w=rg.uniform(-pi,pi,n);z=nm(an-kn_);x=nm(np.cross(np.cross(z,(0,-1,.01)),z));y=np.cross(z,x);D=x*np.cos(w)[:,None]+y*np.sin(w)[:,None];P,_=strahl(f,kn_+(an-kn_)*t[:,None],D,.085,gs,.5);fell_(P,D,np.tile(z,(n,1)),.20,'#4a3018','#a8804c',6,.0044,7,.42,.6,.2);[reif(f,kn_,an,t0,t0+.05,.165,s_['ledd'],None,gs,weit=.6,form=lambda A,o=o:o*.09*np.cos(A)) for t0,o in((.40,1),(.52,-1),(.66,1),(.78,-1))]
    # Stirnband mit Federn, Kriegsbemalung
    P=f.ruhe(np.array([(.83*sin(a),-.60-1.13*cos(a),10.36+.08*cos(a)) for a in np.linspace(-pi,pi,40)])-np.array((0,0,11.10-f.top)));rohr([tuple(p_) for p_ in P],.036,s_['stahl'],9,r,None,2,True,.5);B=f.ruhe(np.array([(.88,-.55,10.42),(.90,-.42,10.42),(.88,-.30,10.40)])-np.array((0,0,11.10-f.top)));federn3(r,B,np.array([(.55,.50,.95),(.75,.75,.55),(.65,.95,.15)]),np.tile((.4,-.8,.3),(3,1)),np.array((.80,.72,.62)),.075,federmat('#2a1a10','#8a3a1c','#f0e4c8'),.25,.2,.6,14,9,7)
    rt=mat('#7a1c0c',0,.8,var=.1)
    for o in(-1,1):
        for dz in(.0,.13):e_=f.ae*np.array((o,1,1));P_=f.haut(np.array([(e_[0]-o*.10,0,e_[2]-.36-dz),(e_[0]+o*.10,0,e_[2]-.32-dz),(e_[0]+o*.30,0,e_[2]-.22-dz)]));rohr([tuple(p_) for p_ in f.ruhe(P_+np.array((0,-.006,0)))],lambda t:.016*(1-.5*t),rt,7,r,None,6,True,.35)
    # Steinaxt
    c,a,n_=f.m.griff('R');M=Matrix.Translation(V(tuple(c)))@V(tuple(a)).to_track_quat('Z','X').to_matrix().to_4x4();hm=leer(M,r);U_=(c[2]-.03)/max(.3,a[2]);hz=buckel(mat('#4a2e16',0,.75,.9,5,.7,'#a07a48',.8,'#0e0602',.24),12,.6,d=.025);rohr([(0,0,-U_),(.02,0,-.6),(-.015,0,.1),(.02,0,.7),(0,0,1.18)],lambda t:.046+.010*sin(t*21)+.012*t,hz,13,hm,None,8);st=buckel(mat('#34383e',0,.72,1.2,4,.8,'#8a929c',.7,'#08080a',.26),7,1.0,d=.05)
    platte2d([(-.10,.70),(-.30,.60),(-.62,.42),(-.74,.72),(-.72,1.02),(-.58,1.26),(-.30,1.08),(-.10,1.02)],.15,st,.055,hm,None,3);platte2d([(.10,.74),(.30,.72),(.52,.86),(.30,1.00),(.10,.99)],.15,st,.05,hm,None,3)
    [rohr([(-.13,-.10,.72+.045*i),(.0,-.115,.735+.045*i),(.13,-.10,.72+.045*i),(.13,.10,.73+.045*i),(-.13,.10,.73+.045*i),(-.13,-.10,.72+.045*i)],.020,s_['gold'],7,hm,None,4) for i in range(7)];[rohr([(-.14,-.10,.70 if i else 1.02),(.14,-.12,1.02 if i else .70)],.022,s_['gold'],7,hm,None,1) for i in(0,1)]
    p=np.array(M@V((.06,-.02,.62)));federn3(r,np.array([p,p+np.array((.03,0,-.03)),p+np.array((.0,0,-.08))]),np.array([(.25,-.1,-1.),(.45,.0,-1.),(.05,-.1,-1.)]),np.tile((.2,-1.,0),(3,1)),np.array((.46,.42,.36)),.055,federmat('#e0d4b8','#8a3a1c','#2a1a10'),.1,.2,.6,12,7,9);[torus(.056,.014,s_['gold'],hm,T(0,0,z),18,7) for z in(-.30,-.26,-.22,.26,.30,.34)]
def zahnrad_(par,M,R0,z,d,mm,mk,loch=5):# Zahnrad, Achse z der Matrix
    P=[]
    for i in range(z):
        for u,q in((-.30,1),(-.17,1.13),(.17,1.13),(.30,1)):a=(i+u)*2*pi/z;P.append((R0*q*cos(a),R0*q*sin(a)))
    Netz().prisma(P,-d/2,d/2).ob(mm,.006,2,True,par,M);drehk([(R0*.62,-d*.62),(R0*.86,-d*.62),(R0*.86,d*.62),(R0*.62,d*.62)],mk,40,.005,par,M,True,False,False);drehk([(1e-4,-d*.9),(R0*.24,-d*.9),(R0*.24,d*.95),(1e-4,d*.95)],mk,24,.005,par,M);kugeln([tuple(M@V((R0*.44*cos(a),R0*.44*sin(a),d*.6))) for a in np.arange(loch)*2*pi/loch],R0*.075,mk,par)
def masch_zusatz(f,O,ax,vorn,seit,gb,gs,g):# Rüstung der Maschinenzeit: Messing, Kessel mit Schloten, Zahnräder, Dampfhammer
    k,X,r=f.m.kopf,f.X,f.r;s_=f.stoffe;ms,ei,ku,gl=s_['stahl'],s_['dunkel'],s_['gold'],s_['gl'];f.akz='#ffb070';f.licht=1.3;f.flamme=[];st=mat('#a8acb8',.95,.18,.08,9,.6,'#ffffff',.6,'#14141a',.08);Q_=lambda p,z:Matrix.Translation(V(tuple(p)))@V(tuple(z)).to_track_quat('Z','X').to_matrix().to_4x4();niete=lambda P,q,mm:kugeln([tuple(p) for p in P],q,mm,r,9)
    # Ofen in der Brust mit Gitter
    p=f.auf([O+ax*.12+vorn*.7],.125,gb)[0];M=Q_(p,vorn);drehk([(.155,-.05),(.235,-.05),(.235,.045),(.20,.065),(.155,.05)],ei,48,.006,r,M,True,False,False);nur(drehk([(1e-4,0),(.16,0),(.16,.012),(1e-4,.016)],gl,40,0,r,M));[rohr([tuple(M@V((x,-.155*math.sqrt(max(0,1-(x/.16)**2)),.045))),tuple(M@V((x,.155*math.sqrt(max(0,1-(x/.16)**2)),.045)))],.013,ei,8,r,None,1) for x in(-.10,-.05,0,.05,.10)];niete([M@V((.217*cos(a),.217*sin(a),.056)) for a in np.arange(12)*pi/6],.015,ms);punktlicht(tuple(p+vorn*.35),9,'#ff8a2a',.12)
    # Manometer rechts und links am Rumpf
    for w_,u_ in((.27,-.22),(-.27,-.26)):
        p=f.auf([O+ax*u_+seit*w_+vorn*.6],.125,gb)[0];M=Q_(p,nm(vorn+seit*w_*.7));drehk([(1e-4,.0),(.075,.0),(.085,.03),(.098,.035),(.10,-.01),(.09,-.05)],ku,32,.004,r,M);drehk([(1e-4,.012),(.076,.012),(1e-4,.014)],mat('#e8dcc0',0,.5),30,0,r,M);rohr([tuple(M@V((0,0,.022))),tuple(M@V((.035*(1 if w_>0 else -1),.05,.022)))],.006,mat('#8a1010',0,.4),6,r,None,1)
    # Kessel auf dem Rücken, Schlote über den Schultern, Leitungen zur Brust
    c=O-vorn*.72+ax*.18;M=Q_(c,seit);drehk([(1e-4,-.62),(.20,-.60),(.31,-.50),(.33,-.42),(.33,.42),(.31,.50),(.20,.60),(1e-4,.62)],ku,56,.0,r,M);[drehk([(.332,z-.03),(.352,z-.028),(.352,z+.028),(.332,z+.03)],ei,56,.004,r,M,True,False,False) for z in(-.40,-.13,.13,.40)];f.dampf=[]
    for o,h_ in((-1,1.55),(1,1.25)):
        a=c+seit*o*.40+ax*.22;z=nm(np.array((0,0,1.))*.95+seit*o*.16-vorn*.10);M=Q_(a,z);drehk([(.115,0),(.115,h_*.72),(.135,h_*.74),(.135,h_*.79),(.115,h_*.81),(.12,h_*.88),(.185,h_),(.155,h_),(.10,h_*.9),(.10,h_*.6)],ei,36,.004,r,M,True,False,False);[torus(.122,.016,ms,r,M@T(0,0,h_*q),34,8) for q in(.18,.45,.77)];torus(.172,.018,ku,r,M@T(0,0,h_),36,8);[horn_(tuple(M@V((.17*cos(w),.17*sin(w),h_))),tuple(M@V((.20*cos(w),.20*sin(w),h_+.05))),tuple(M@V((.20*cos(w),.20*sin(w),h_+.13))),.024,r,ms) for w in np.arange(9)*2*pi/9];e_=np.array(M@V((0,0,h_+.05)));f.dampf.append((*e_,.13 if o<0 else .11,.42));nur(drehk([(1e-4,h_*.93),(.12,h_*.93),(1e-4,h_*.931)],gl,24,0,r,M))
    for o in(-1,1):
        P=[c+seit*o*.22+ax*.30,O+seit*o*.24+ax*.86-vorn*.30,O+seit*o*.25+ax*.80+vorn*.02,O+seit*o*.27+ax*.55+vorn*.42,O+seit*o*.25+ax*.34+vorn*.56,O+seit*o*.18+ax*.22+vorn*.6];P[3:]=[tuple(q) for q in f.auf(P[3:],.17,gb)];rohr([tuple(q) for q in P],.034,ku,12,r,None,8);[torus(.043,.012,ms,r,Q_(kurve3(P,q),kurve3(P,q+.02)-kurve3(P,q-.02)),18,7) for q in(.45,.62,.80,.95)]
    # Schultern: großes Zahnrad links, kleines rechts
    for s,o,R0,z in(('L',1,.27,16),('R',-1,.19,12)):
        sh,el=np.array(k['upperarm01.'+s]),np.array(k['lowerarm01.'+s]);n_=nm(np.array((o*.62,-.72,.30)));c_=sh+np.array((o*.10,0,.02))+n_*.33;zahnrad_(r,Q_(c_,n_),R0,z,.06,ms,ei);zahnrad_(r,Q_(c_+n_*.01-nm(np.array((0,0,1.))-n_*n_[2])*R0*1.62,n_),R0*.52,9,.055,ku,ei,4)
    # Kolben an den Unterarmen, Ventile
    for s in'LR':
        el,wr=np.array(k['lowerarm01.'+s]),np.array(k['wrist.'+s]);z=nm(wr-el);x=nm(np.cross(np.cross(z,(0,-1,.2)),z));y=np.cross(z,x)
        for w in(-.7,.0,.7):q=x*cos(w)+y*sin(w);a,b=el+(wr-el)*.16+q*.185,el+(wr-el)*.60+q*.175;rohr([tuple(a),tuple(b)],.028,ku,12,r,None,1);rohr([tuple(b),tuple(el+(wr-el)*.92+q*.15)],.014,st,9,r,None,1);[torus(.031,.009,ms,r,Q_(a+(b-a)*t_,z),16,6) for t_ in(.05,.95)]
        reif(f,el,wr,.12,.22,.125,ei,ku,gs,weit=.4);reif(f,el,wr,.84,.94,.105,ei,ku,gs,weit=.4)
    # Schutzbrille auf der Stirn
    B=lambda P:f.ruhe(np.array(P,float)-np.array((0,0,11.10-f.top)));rohr([tuple(p_) for p_ in B([(.90*sin(a),-.60-1.18*cos(a),10.52+.10*cos(a)) for a in np.linspace(-pi,pi,44)])],.040,s_['led'],9,r,None,2,True,.45)
    for o in(-1,1):p=B([(o*.40,-1.80,10.66)])[0];z=f.kdir([(o*.24,-1.,.18)])[0];M=Q_(p,z);drehk([(.060,-.05),(.090,-.05),(.098,.02),(.090,.05),(.072,.05),(.068,.0)],ms,32,.004,r,M,True,False,False);drehk([(1e-4,.026),(.074,.020),(1e-4,.018)],mat('#1c4a4a',.2,.06,.0,5,0,None,0,var=.05,coat=1),28,0,r,M);niete([M@V((.083*cos(a),.083*sin(a),.052)) for a in np.arange(8)*pi/4],.008,ei)
    p=B([(-.09,-1.86,10.66),(.09,-1.86,10.66)]);rohr([tuple(q) for q in p],.018,ei,8,r,None,1)
    # Dampfhammer
    c,a,n_=f.m.griff('R');M=Q_(c,a);hm=leer(M,r);U_=(c[2]-.03)/max(.3,a[2]);rohr([(0,0,-U_),(0,0,.85)],.040,ei,14,hm,None,1);[torus(.046,.013,ms,hm,T(0,0,z),20,7) for z in(-U_+.06,-1.6,-1.0,-.28,.26,.55)];rohr([(.07,0,-1.2),(.075,0,-.3),(.085,0,.2),(.07,0,.70)],.017,ku,8,hm,None,5);X9=T(0,0,.98,0,pi/2,0);drehk([(1e-4,-.44),(.19,-.44),(.235,-.40),(.235,-.24),(.17,-.20),(.17,.16),(.21,.20),(.21,.34),(.10,.38),(.05,.62),(1e-4,.70)],ms,40,.008,hm,X9);[drehk([(.172,z-.022),(.19,z-.02),(.19,z+.02),(.172,z+.022)],ei,40,.004,hm,X9@T(0,0,0),True,False,False) for z in(-.12,.02,.12)];kugeln([tuple(X9@V((.24*cos(w),.24*sin(w),-.32))) for w in np.arange(12)*pi/6],.016,ku,hm)
    zahnrad_(hm,T(0,-.20,.98,pi/2,0,0),.17,12,.05,ku,ei);nur(torus(.176,.012,gl,hm,X9@T(0,0,-.05),36,7));drehk([(1e-4,-.445),(.15,-.445),(1e-4,-.452)],ei,30,0,hm,X9);punktlicht(tuple(M@V((-.2,-.4,1.0))),5,'#ff8a2a',.1)
def koord_(f):A=f.m.M['head'];P=f.X.reshape(-1,3);lo=(P/MH.SK+np.array((0,0,f.m.z0))-A[:3,3])@A[:3,:3]-np.array((0,0,f.top-11.10));return [lo[:,i].reshape(f.X.shape[:3]) for i in range(3)]
def neon_zusatz(f,O,ax,vorn,seit,gb,gs,g):# Rüstung der Neonstadt: Keramik, Leuchtkanten, Visier, Energieklinge
    k,X,r=f.m.kopf,f.X,f.r;s_=f.stoffe;sw,we,pk,cy=s_['stahl'],s_['dunkel'],s_['gold'],s_['gl'];f.akz='#ff5ac0';f.licht=1.15;f.flamme=[];Q_=lambda p,z:Matrix.Translation(V(tuple(p)))@V(tuple(z)).to_track_quat('Z','X').to_matrix().to_4x4()
    # Brust: weiße Keramikplatten, Sechseck-Kern, Leuchtlinien
    u,w,t=(X-O)@ax,(X-O)@seit,(X-O)@vorn
    for o in(-1,1):f.platte(np.maximum.reduce([np.abs(w*o-.27)-.17+.25*np.clip(-u-.05,0,1),np.abs(u-.16+.35*(w*o-.27))-.20,-t]),.150,we,None,.010,gb,.05,.012);f.platte(np.maximum.reduce([np.abs(w*o-.24+.12*u)-.11,np.abs(u+.24)-.075,-t]),.142,we,None,.008,gb,.04,.012)
    p=f.auf([O+ax*.10+vorn*.7],.135,gb)[0];M=Q_(p,vorn);H=lambda R_:[(R_*cos(a),R_*sin(a)) for a in np.arange(6)*pi/3];Netz().prisma(H(.135),-.04,.05).ob(sw,.012,2,True,r,M);nur(Netz().prisma(H(.092),.0,.058).ob(cy,.006,1,False,r,M));[nur(rohr([tuple(M@V((R_*cos(a),R_*sin(a),.045))) for a in np.arange(7)*pi/3],.008,pk,6,r,None,1)) for R_ in(.165,)];punktlicht(tuple(p+vorn*.4),7,'#1ee6ff',.1)
    L_=lambda P,l,q,m,g_=gb:nur(rohr([tuple(x) for x in f.auf([O+ax*a+seit*b+vorn*.6 for a,b in P],l,g_)],q,m,7,r,None,5))
    for o in(-1,1):L_([(.10,o*.17),(.02,o*.26),(-.12,o*.30),(-.40,o*.24)],.165,.011,cy);L_([(.44,o*.12),(.40,o*.30),(.22,o*.44)],.170,.010,pk)
    # Umhang: Leuchtsaum
    dg=bpy.context.evaluated_depsgraph_get();o_=f.mantel;v=np.array([p_.co[:] for p_ in o_.data.vertices]);nz,nx=44,40;v=v[:nz*nx].reshape(nz,nx,3) if len(v)>=nz*nx else None
    if v is not None:[nur(rohr([tuple(p_) for p_ in P],.018,m,7,r,None,2)) for P,m in((v[-1],pk),(v[:,0],pk),(v[:,-1],pk),(v[-6],cy))]
    # Schultern: kantige Platten mit Leuchtstreifen
    for s,o in(('L',1),('R',-1)):
        sh=np.array(k['upperarm01.'+s]);z=nm(np.array((o*.80,-.20,.62)));x=nm(np.cross((0,1.,0),z));y=np.cross(z,x)
        for j in range(3):M=Matrix(np.vstack([np.stack([x,y,z,sh+z*(.215+.045*j)+np.array((o*(.02-.03*j),-.03,-.01+.075*j))],1),[0,0,0,1]]).tolist());a,b=.33-.055*j,.36-.055*j;Netz().prisma([(-a,-b*.6),(-a*.6,-b),(a*.6,-b),(a,-b*.5),(a,b*.5),(a*.6,b),(-a*.6,b),(-a,b*.6)],-.022,.026).ob((sw,we,sw)[j],.014,2,True,r,M);nur(rohr([tuple(M@V((a*q,-b*w_,.030))) for q,w_ in((-1,.6),(-.6,1),(.6,1),(1,.5))],.010,(pk,cy,pk)[j],6,r,None,1))
    # Unterarm rechts: Bedienfeld aus Licht, Leuchtringe
    for s in'LR':
        el,wr=np.array(k['lowerarm01.'+s]),np.array(k['wrist.'+s]);[reif(f,el,wr,a,b,.10,m,None,gs,weit=.4) for a,b,m in((.10,.44,sw),(.50,.90,we))];reif(f,el,wr,.455,.485,.105,cy,None,gs,weit=.4)
        kn_,an=np.array(k['lowerleg01.'+s]),np.array(k['foot.'+s])
    # Visier
    lx,ly,lz=koord_(f);ey=f.ae[2]-(f.top-11.10);dh=np.sqrt((lx/.93)**2+((ly+.60)/1.26)**2)-1;f.netz(np.maximum.reduce([np.abs(dh*.24-.012)-.013,(np.abs(lz-ey-.02)-.17+.07*np.abs(lx))*MH.SK,(ly+.55)*MH.SK]),mat('#0a2a38',.3,.05,0,5,0,None,0,var=0,coat=1,emi='#18d8ff',es=.9));f.netz(np.maximum.reduce([np.abs(dh*.24-.012)-.020,(np.abs(np.abs(lz-ey-.02)-.19+.07*np.abs(lx))-.025)*MH.SK,(ly+.45)*MH.SK]),sw);B=lambda P:f.ruhe(np.array(P,float)-np.array((0,0,11.10-f.top)));nur(rohr([tuple(q) for q in B([(.95*sin(a),-.60-1.29*cos(a),ey+.02) for a in np.linspace(-1.0,1.0,16)])],.007,cy,6,r,None,2))
    for o in(-1,1):p=B([(o*.98,-.40,ey)])[0];z=f.kdir([(o*1.,0,0)])[0];M=Q_(p,z);drehk([(1e-4,.05),(.075,.05),(.09,.03),(.09,-.03)],we,28,.004,r,M);nur(torus(.055,.008,pk,r,M@T(0,0,.052),26,6));rohr([tuple(M@V((0,.05,.02))),tuple(M@V((0,.20,.03))),tuple(M@V((0,.34,.0)))],.010,sw,7,r,None,4)
    # Energieklinge, Spitze am Boden
    c,a,n_=f.m.griff('R');M=Q_(c,-a);hm=leer(M,r);L=(c[2]-.03)/max(.3,a[2]);rohr([(0,0,-.40),(0,0,.22)],.042,sw,12,hm,None,1);[nur(torus(.044,.008,cy,hm,T(0,0,z),20,6)) for z in(-.36,-.22,.18)];Netz().prisma([(-.12,-.05),(.12,-.05),(.16,.05),(-.16,.05)],.22,.34).ob(we,.012,2,True,hm);platte2d([(-.050,.34),(-.058,L*.55),(-.052,L-.36),(.040,L),(.052,L-.26),(.052,.34)],.030,sw,.010,hm);nur(rohr([(.058,0,.36),(.062,0,L*.55),(.060,0,L-.27),(.045,0,L-.02)],.026,pk,9,hm,None,3,True,.7));nur(rohr([(-.055,0,.36),(-.063,0,L*.55),(-.057,0,L-.36),(.036,0,L-.01)],.008,cy,7,hm,None,3));[Netz().box((0,s*.017,L*.30+.35*i),(.030,.008,.16)).ob(cy,0,1,False,hm) for i in range(4) for s in(-1,1)];[punktlicht(tuple(M@V((.1,-.35,z))),4,'#ff2a9a',.1) for z in(.8,1.6)]
def schatten_zusatz(f,O,ax,vorn,seit,gb,gs,g):# Rüstung des Schattenreichs: schwarze Platten, Kristalle, Dornenkrone, Sense
    k,X,r=f.m.kopf,f.X,f.r;s_=f.stoffe;ei,si,gl=s_['dunkel'],s_['gold'],s_['gl'];f.akz='#8a4aff';f.licht=1.45;f.flamme=[];rg=np.random.default_rng(17);kr=mat('#3a1080',.0,.06,.05,5,.6,'#d0a8ff',.5,'#0a0020',.1,coat=1,trans=.45,ior=1.5,emi='#6a1cff',es=.9);Q_=lambda p,z:Matrix.Translation(V(tuple(p)))@V(tuple(z)).to_track_quat('Z','X').to_matrix().to_4x4()
    def kris(p,z,q,h):o=Netz().add([(0,0,-.05)]+[(q*cos(i*pi/3),q*sin(i*pi/3),0) for i in range(6)]+[(q*.86*cos(i*pi/3+.1),q*.86*sin(i*pi/3+.1),h*.62) for i in range(6)]+[(q*.1,0,h)],[(0,1+(i+1)%6,1+i) for i in range(6)]+[(1+i,1+(i+1)%6,7+(i+1)%6,7+i) for i in range(6)]+[(7+i,7+(i+1)%6,13) for i in range(6)]).ob(kr,.006,1,False,r,Q_(p,z));return o
    # Kristallkern in Dornenfassung
    p=f.auf([O+ax*.12+vorn*.7],.125,gb)[0];M=Q_(p,vorn);e=leer(M,r);kris(p-vorn*.05,vorn,.10,.20);[hornr([(.13*cos(w),.13*sin(w),-.03),(.20*cos(w),.20*sin(w),.07),(.10*cos(w+.25),.10*sin(w+.25),.15)],.038,si,e,2,0,8,.004) for w in np.arange(6)*pi/3];[hornr([(.17*cos(w),.17*sin(w),.0),(.30*cos(w),.30*sin(w),.03),(.42*cos(w+.10),.42*sin(w+.10),-.01)],.040,ei,e,2,0,8,.004) for w in np.arange(6)*pi/3+pi/6];punktlicht(tuple(p+vorn*.4),9,'#8a2cff',.12)
    # Schultern: Kristallbüschel und lange Dornen
    for s,o in(('L',1),('R',-1)):
        sh=np.array(k['upperarm01.'+s])
        for i in range(9):w=rg.uniform(-1.3,1.3);q=np.array((o*rg.uniform(.10,.30),-.16*cos(w)*rg.uniform(.4,1.2),.24+rg.uniform(-.05,.06)));z=nm(np.array((o*(.35+.5*abs(q[0])),q[1]*1.8+rg.uniform(-.2,.2),1.)));kris(sh+q,z,rg.uniform(.045,.085),rg.uniform(.22,.62) if i else .80)
        for i in range(3):p0=sh+np.array((o*(.26+.05*i),.02+.08*i,.16-.12*i));hornr([tuple(p0-np.array((o*.06,0,.03))),tuple(p0+np.array((o*.26,.05,.14-.05*i))),tuple(p0+np.array((o*(.44-.05*i),.10,.46-.16*i)))],.062-.010*i,ei,r,5,.05,10,.005)
        el,wr=np.array(k['lowerarm01.'+s]),np.array(k['wrist.'+s]);d=nm(el-wr)
        for i in range(3):w=el*(1-.24*i-.16)+wr*(.24*i+.16);a=nm(np.array((o,.25,.2)));q_=f.auf([w+a*.4],.06,gs)[0];hornr([tuple(q_-a*.03),tuple(q_+a*.10+d*.06),tuple(q_+a*.15+d*.28)],.044,ei,r,2,.03,9,.004)
        kn=np.array(k['lowerleg01.'+s]);vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));kris(kn+vr*.20,nm(vr+np.array((0,0,.5))),.055,.26)
    # Dornenkrone mit Kristall
    B=lambda P:f.ruhe(np.array(P,float)-np.array((0,0,11.10-f.top)));rohr([tuple(p_) for p_ in B([(.84*sin(a),-.60-1.14*cos(a),10.42+.10*cos(a)) for a in np.linspace(-pi,pi,44)])],.030,si,9,r,None,2,True,.6)
    for a in np.linspace(-1.5,1.5,9):h=.85-.38*abs(a)/1.5+.18*(abs(a)<.1);q=B([(.84*sin(a),-.60-1.14*cos(a),10.36+.10*cos(a)),(.98*sin(a),-.60-1.30*cos(a),10.62+.10*cos(a)+h*.3),(.94*sin(a),-.55-1.20*cos(a),10.42+h)]);hornr([tuple(x) for x in q],.034,ei,r,2,.03,9,.004)
    q=B([(0,-1.84,10.52)])[0];kris(q,f.kdir([(0,-.6,1.)])[0],.030,.12)
    # Sense: Stiel am Boden, Kristallblatt oben
    c,a,n_=f.m.griff('R');M=Q_(c,a);hm=leer(M,r);U_=(c[2]-.03)/max(.3,a[2]);rohr([(0,0,-U_),(.03,0,-1.1),(-.02,0,.1),(.03,0,1.0),(.0,0,1.55)],lambda t:.036+.008*sin(t*40)*(t>.1),ei,12,hm,None,9);[torus(.046,.011,si,hm,T(0,0,z),18,7) for z in(-.34,.30,1.30)]
    n=26;v=[];Pk=[]
    for i in range(n+1):q=i/n;x=-(.02+1.30*q);z=1.50+.34*sin(q*pi*.62)-.95*q**2.2;d=np.array((-(1.30),.34*pi*.62*cos(q*pi*.62)-.95*2.2*q**1.2));d=d/np.linalg.norm(d);nn=np.array((d[1],-d[0]));nn=nn if nn[1]<0 else -nn;b=.46*(1-q)**.75*(.55+.45*min(1,q*6))+.004;v+=[(x-nn[0]*.035,0,z-nn[1]*.035),(x+nn[0]*b*.35,-.022*(1-q)-.003,z+nn[1]*b*.35),(x+nn[0]*b,0,z+nn[1]*b),(x+nn[0]*b*.35,.022*(1-q)+.003,z+nn[1]*b*.35)];Pk.append((x+nn[0]*b,0,z+nn[1]*b))
    Netz().add(v,[(i*4+j,i*4+(j+1)%4,(i+1)*4+(j+1)%4,(i+1)*4+j) for i in range(n) for j in range(4)]).ob(mat('#1a1426',.9,.2,.2,8,.6,'#b8a0f0',.6,'#030106',.1),0,1,False,hm);nur(rohr(Pk,.009,gl,6,hm,None,2));kris(M@V((0,0,1.50)),np.array(M.to_3x3()@V((.35,0,1.))),.075,.34);[hornr([(.03,0,1.42),(.16+.05*i,0,1.52-.10*i),(.26+.03*i,0,1.68-.20*i)],.040,ei,hm,2,.03,9,.004) for i in range(2)];hornr([(0,0,-U_+.02),(0,0,-U_-.0),(0,0,-U_-.02)],.03,si,hm,1)
    f.flamme=[(np.array(M@V(Pk[3])),np.array(M@V(Pk[12]))),(np.array(M@V(Pk[12])),np.array(M@V(Pk[22])))]
def kurve3(P,t):
    P=[np.array(p,float) for p in P];x=min(max(t,0),1)*(len(P)-1);i=min(len(P)-2,int(x));q=x-i;E=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];a,b,c,d=E[i:i+4];return .5*((2*b)+(c-a)*q+(2*a-5*b+4*c-d)*q*q+(3*b-a-3*c+d)*q**3)
def figur_a(h=.022,art='a'):
    LA,DR,CC,WI,MS,NE,SC=art=='lava',art=='drache',art!='a',art=='wild',art=='masch',art=='neon',art=='schatten';A_REG=globals()['C_REG' if CC else 'A_REG'];S(3);HA={'spine05':(0,-3,3),'spine04':(1,3,3),'spine03':(2,3,4),'spine02':(2,2,4),'clavicle.R':(0,3,0),'neck01':(4,-3,-8),'head':(3,-2,-20),'upperleg01.L':(-5,-10,14),'lowerleg01.L':(6,0,0),'upperleg01.R':(1,3,-7),'lowerleg01.R':(1,0,0),'foot.L':('welt',(0,0,22)),'foot.R':('welt',(0,0,-12)),'upperarm01.L':(8,33,10),'lowerarm01.L':(-22,14,0),'upperarm01.R':(-16,-14,-6),'lowerarm01.R':(-32,8,14),**faust('R'),**locker('L')}
    HA=MH.fuss_boden(A_REG,HA,'L');HA=MH.griff_richten(A_REG,HA,'R',(-.12,-.10,1))
    f=koerper(A_REG,HA,'#a97a60','#8a4a40',h);(kopf_b_haar(f,'c') if CC else kopf_a_haar(f));k,X,r=f.m.kopf,f.X,f.r;f.art=art;Kp=lambda n:V(k[n])
    stahl_=buckel(mat('#5c6068',.95,.33,.16,8,.9,'#e8ecf4',.62,'#0a0a0e',.12),13,.10);dunkel=buckel(mat('#2c2e35',.9,.38,.2,8,.9,'#a8b0c4',.6,'#050508',.14),13,.12);gold_=mat('#9a6c2c',.95,.32,.2,10,.75,'#ffdca0',.7,'#1c0e02',.12);led=buckel(mat('#4a2c1c',0,.55,.4,10,.55,'#a87850',.7,'#0e0502',.18),55,.35,d=.008);ledd=buckel(mat('#241713',0,.55,.4,10,.55,'#7a5a48',.7,'#050201',.16),55,.35,d=.008);stoff=gewebe(mat('#2a2628',0,.9,.3,8,.3,'#6a6468',.6,'#050405',.16,sheen=.2));kett=mat('#5a5e68',.9,.4,.3,30,.5,'#d8dce8',.7,'#050506',.2);man=gewebe(mat('#4a1216',0,.88,.3,5,.3,'#8a3a36',.6,'#0c0203',.2,sheen=.25),120,.3);gl=leucht('#4a9cff',2.2,'#c8e8ff');f.gl=gl;f.flamme=[]
    if LA:import tiere3;stahl_=buckel(tiere3.riss('#2a2524',2.6,.020,4.2,'#ff5a10',ro=.7,bump=.8,bs=6,kante=.9,kc='#8a7a72',dreck=.8,dc='#050202',var=.22),15,.35,d=.02);dunkel=buckel(mat('#141112',.3,.62,.7,7,.9,'#6a5c58',.8,'#030101',.22),18,.35,d=.015);gold_=mat('#6a2c14',.9,.42,.4,10,.8,'#e08a50',.75,'#100302',.2);led=buckel(mat('#1c1210',0,.6,.4,10,.6,'#6a4a3c',.75,'#050101',.18),45,.35,d=.01);ledd=led;stoff=gewebe(mat('#171214',0,.9,.3,8,.3,'#5a4a4a',.6,'#030102',.16));kett=mat('#2a2628',.8,.5,.3,30,.5,'#8a8080',.7,'#030203',.2);man=gewebe(mat('#1c0c0a',0,.9,.4,5,.4,'#6a2c1c',.6,'#050101',.24),110,.35);gl=leucht('#ff6a14',4.0,'#ffe090')
    if DR:stahl_=schuppenhaut('#6a1a1c','#0c0204',17,.34,.016,.35,metall=.55,var=.35);n_=stahl_.node_tree;[n_.links.remove(l) for l in list(n_.links) if l.to_node.type=='MIX' and l.from_node.type=='ATTRIBUTE'] if 0 else 0;dunkel=buckel(mat('#23202a',.9,.34,.2,8,1.0,'#b0a8c0',.65,'#050306',.14),14,.12);gold_=mat('#a8762c',.95,.32,.2,10,.75,'#ffe0a0',.75,'#1c0e02',.12);man=flughaut('#5a1a1c','#1c080a',4.5,.25,.5);gl=leucht('#ff8a2a',3.0,'#fff0c0')
    if WI:stahl_=buckel(mat('#5a3a20',0,.60,.5,7,.75,'#b58a56',.7,'#140903',.22),34,.40,d=.012);dunkel=buckel(mat('#33200f',0,.78,1.0,5,.8,'#8a6640',.85,'#0a0502',.26),9,.7,d=.03);gold_=mat('#6e5530',0,.75,.7,16,.5,'#c0a474',.85,'#1a0e04',.2);led=buckel(mat('#40260f',0,.6,.5,10,.6,'#a07a48',.7,'#0c0502',.2),45,.4,d=.01);ledd=buckel(mat('#2a190c',0,.6,.5,10,.6,'#7a5a38',.7,'#080301',.2),45,.4,d=.01);stoff=gewebe(mat('#4a3d28',0,.92,.4,8,.35,'#a08a60',.6,'#0c0804',.2),110,.45);kett=mat('#3a2814',0,.8,.5,12,.5,'#8a6a40',.7,'#0a0502',.2);man=buckel(mat('#3a2616',0,.85,.5,6,.4,'#8a6440',.7,'#0c0502',.24),40,.3,d=.01);gl=leucht('#ffb040',2.2,'#fff0c0')
    if MS:stahl_=buckel(mat('#8a5c24',.95,.30,.25,8,.85,'#ffdf9a',.75,'#1a0c02',.18),13,.10);dunkel=buckel(mat('#26262b',.9,.38,.3,8,.9,'#a0a4b0',.7,'#040405',.16),13,.12);gold_=mat('#a8542a',.95,.28,.2,10,.7,'#ffc090',.7,'#1c0802',.16);led=buckel(mat('#4a2a16',0,.5,.4,10,.6,'#b07a4c',.7,'#0c0502',.18),50,.35,d=.008);ledd=buckel(mat('#22150e',0,.5,.4,10,.6,'#7a5238',.7,'#060201',.18),50,.35,d=.008);stoff=gewebe(mat('#1f2630',0,.88,.3,8,.35,'#6a7688',.6,'#040508',.16),150,.35);kett=mat('#3a2417',0,.6,.4,12,.5,'#94684a',.7,'#0a0402',.18);gl=leucht('#ff7a1c',3.2,'#ffe8a0')
    if NE:stahl_=mat('#14161f',.35,.16,.04,8,.35,'#8a90b0',.4,'#020204',.05,coat=1.);dunkel=mat('#b8bcc8',.1,.22,.04,8,.3,'#ffffff',.4,'#5a6070',.05,coat=.9);gold_=leucht('#ff2a9a',1.55,'#ff9ad0');led=mat('#101118',0,.35,.2,14,.3,'#5a6080',.5,'#020203',.08,coat=.4);ledd=led;stoff=mat('#12131b',0,.55,.15,20,.3,'#4a5070',.5,'#020203',.08);kett=mat('#1a1c28',.2,.4,.3,30,.4,'#6a7090',.6,'#020203',.1);man=mat('#0e0f18',.1,.22,.1,5,.3,'#5a60a0',.4,'#010102',.08,coat=.9);gl=leucht('#1ee6ff',3.2,'#d8fcff')
    if SC:import tiere3;stahl_=buckel(tiere3.riss('#0d0b14',2.4,.016,3.6,'#7a28ff',ro=.35,bump=.5,bs=7,kante=.9,kc='#6a5a9a',dreck=.7,dc='#010003',var=.12,coat=.3),14,.15,d=.012);dunkel=buckel(mat('#0e0c14',.85,.30,.3,8,.9,'#6a6090',.7,'#010002',.1),12,.12);gold_=mat('#3a3448',.95,.24,.2,10,.8,'#c8b8f0',.7,'#06040a',.12);led=buckel(mat('#120e18',0,.5,.35,10,.6,'#5a4a7a',.7,'#020104',.14),50,.3,d=.008);ledd=led;stoff=gewebe(mat('#0c0a12',0,.88,.3,8,.3,'#4a4064',.6,'#010002',.12),150,.35);kett=mat('#1a1624',.8,.4,.3,30,.6,'#8a7ab0',.7,'#020104',.16);man=gewebe(mat('#0c0812',0,.85,.35,5,.35,'#4a3470',.6,'#010002',.16,sheen=.3),110,.3);gl=leucht('#8a2cff',3.4,'#ecd8ff')
    f.stoffe=dict(stahl=stahl_,dunkel=dunkel,gold=gold_,led=led,ledd=ledd,gl=gl,man=man)
    Z=X[...,2];g,gs,gg=f.g,f.gs,f.gg;bx=f.box;tail=(Kp('spine04')+Kp('spine05'))/2;hz=k['spine05'][2];bz=k['spine02'][2];hals=k['neck01'][2];br=(Kp('spine01')+Kp('spine02'))/2
    # Gewand (Hose, Ärmel) mit Falten, Kettenhemd darunter
    fa=falten(X,[((.35,.1,1),.23,.3,0),((-.4,.25,1),.31,.35,.4),((1,.3,.35),.42,.3,.2)],.02);hand=np.minimum.reduce([np.linalg.norm(X-k['wrist.'+s],axis=-1) for s in'LR']);kopfab=Z-(hals-.02)+.55*np.clip(-(X[...,1]-k['neck01'][1]),0,.3);G=np.maximum(gg-.035-fa,kopfab);
    for s in'LR':w,e=np.array(k['wrist.'+s]),np.array(k['lowerarm01.'+s]);d=nm(w-e);G=np.maximum(G,np.where(np.linalg.norm(X-(w+d*.35),axis=-1)<.55,(X-(w-d*.05))@d,-1))
    G=np.maximum(G,-(Z-.35));f.netz(G,stoff)
    # Kettenhemd: Rumpf, Oberarme, Schoß
    arm=lambda s,t1:f.feld(f.glied(k['upperarm01.'+s],k['lowerarm01.'+s],-.3,t1,.75))
    rumpf=f.feld(bx(tuple((V(k['spine05'])+V(k['neck01']))/2+V((0,0,-.1))),(1.35,1.2,hals-hz+.35)));rumpf=np.maximum(rumpf,kopfab)
    KH=np.minimum.reduce([rumpf,arm('L',.72),arm('R',.72)]);cm=ketten(kett) if not(WI or MS) else gewebe(kett,60,.6) if WI else buckel(kett,18,.5,d=.02);f.netz(np.maximum(gf(np.maximum(gg-.065-fa*.4,-1),.6),KH),cm)
    # Kürass: Brust und Rücken mit Grat, Taille abgesetzt
    ax=np.array(k['spine01'])-np.array(k['spine05']);ax/=np.linalg.norm(ax);vorn=nm(f.m.R['spine02']@np.array((0,-1,0)));seit=np.cross(ax,vorn);O=np.array(k['spine02']);u=(X-O)@ax;w=(X-O)@seit;t=(X-O)@vorn
    gb=gf(g,5.);grat=.055*np.exp(-(w/.09)**2)*np.clip(t*3,0,1);bg=np.sqrt((np.maximum(abs(w)-.30,0))**2+(np.maximum(u-.33,0))**2)
    lo_=k['spine05'][2]+.42;schn=np.maximum.reduce([-(u+.52+.10*np.cos(np.clip(w/.55,-1,1)*pi/2)*np.clip(t*4,-1,1)),u-.60+.35*np.clip(.28-abs(w),0,.28)*np.clip(t*5,0,1)*1.6]);arml=np.minimum.reduce([np.linalg.norm(X-(np.array(k['upperarm01.'+s])+np.array((0,0,-.05))),axis=-1) for s in'LR']);sg_=lambda p,q:(lambda t_:np.linalg.norm(X-(p+(q-p)*t_[...,None]),axis=-1))(np.clip(((X-p)@(q-p))/((q-p)@(q-p)),0,1));da_=np.minimum.reduce([sg_(np.array(k[p_+'.'+s]),np.array(k[q_+'.'+s])) for s in'LR' for p_,q_ in(('upperarm01','lowerarm01'),('lowerarm01','wrist'))]);dr_=np.abs(w)-.40;schn=np.maximum(schn,np.minimum(.27-da_,dr_));schn=np.maximum(schn,.30-arml);schn=gf(np.maximum(schn,abs(w)-.75).astype('f'),2.2);kue=np.maximum(gb-.115-grat,schn);f.netz(np.maximum(kue,-(gb-.02)),stahl_);f.netz(np.maximum(np.maximum(gb-.135-grat,np.abs(schn+(.02 if not NE else .012))-(.022 if not NE else .0095)),-(gb-.05)),gold_)
    lin_=lambda P,l,w_,m:rohr([tuple(p) for p in f.auf([O+ax*a+seit*b+vorn*.5 for a,b in P],l,gb)],w_,m,7,r,None,4,.6)
    for s_ in(-1,1) if not WI else ():lin_([(-.44,s_*.05),(-.18,s_*.13),(.05,s_*.36),(.18,s_*.5)],.125,.011,gold_);lin_([(-.44,s_*.16),(-.26,s_*.24),(-.1,s_*.42)],.122,.008,gold_)
    # Bauchreifen und Gürtel
    for i in range(3):z=-.56-.095*i;f.platte(np.maximum(abs(u-z)-.062,abs(w)-.8),.1-.008*i,dunkel if i%2 else stahl_,None,g=gb,dick=.05)
    bz_=k['spine05'][2]+.05;gu=np.maximum(np.abs(Z-bz_-.05*np.sin(X[...,0]*1.2))-.07,abs(X[...,0]-k['spine05'][0])-.7);f.platte(gu,.13,led,gold_,.008,gs,.05,.008);gu2=np.maximum(np.abs(Z-bz_+.13+.32*(X[...,0]-k['spine05'][0]))-.045,abs(X[...,0]-k['spine05'][0])-.7);f.platte(gu2,.15,ledd,None,.008,gs,.05)
    P=f.auf([(k['spine05'][0],-1.2,bz_)],.16,gs)[0];e=leer(T(*P),r);torus(.085,.02,gold_,e,T(0,0,0,pi/2,0,0,(1,.8,1)),26,8);rohr([(-.0,-.01,0),(.1,-.02,0)],.012,gold_,6,e,None,1)
    # Schoßplatten und Stoffbahn
    t1_,t2_=[buckel(mat(*c_,.6,.58,.5,9,.32,*k_,.12),13,.14) for c_,k_ in {'a':((('#4c5058',),('#c8ccd4',.6,'#0a0a0e')),(('#2c2e35',),('#a8b0c4',.6,'#050508'))),'koenig':((('#454a56',),('#c8d0e0',.6,'#0a0a0e')),(('#1c3a7a',),('#8aa8f0',.6,'#050510'))),'lava':((('#1c1716',),('#8a5a44',.7,'#040202')),(('#2c1a14',),('#c0683a',.7,'#060202'))),'neon':((('#14161f',),('#8a90b0',.5,'#020204')),(('#a8acb8',),('#ffffff',.4,'#5a6070'))),'schatten':((('#0f0c16',),('#6a5a9a',.7,'#010002')),(('#1c1628',),('#8a78b8',.7,'#020104'))),'masch':((('#6a461c',),('#e8b870',.7,'#140a02')),(('#2a2a30',),('#9a9eac',.6,'#050506'))),'wild':((('#4a2e18',),('#a87c4c',.7,'#0c0502')),(('#2e1c0e',),('#7a5a34',.8,'#080301'))),'drache':((('#3a1216',),('#c07a50',.7,'#080203')),(('#24202a',),('#9a90a8',.6,'#050306')))}[art]]
    for j,(wi,b,l) in enumerate((((-.75,.2,.62),(.75,.2,.62),(1.65,.2,.58),(-1.65,.2,.58)) if not CC else ((-.62,.135,.50),(.62,.135,.50),(-1.12,.135,.56),(1.12,.135,.56),(1.65,.14,.54),(-1.65,.14,.54)))):
        for i in range(4):
            c=np.array((k['spine05'][0]+.5*sin(wi),k['spine05'][1]-.02-.44*cos(wi),bz_-.05));s_='L' if wi>0 else 'R';kn=np.array(k['lowerleg01.'+s_]);hu=np.array(k['upperleg01.'+s_]);dr=nm(kn-hu);nn=np.array((sin(wi),-cos(wi),.12));nn=nm(nn-dr*(nn@dr));p=c+dr*(.02+l*.24*i)+nn*(.05+.018*(4-i)+.03*i);M=Matrix(np.vstack([np.stack([np.cross(-dr,nn)*-1,-nn,-dr,p],1),[0,0,0,1]]).tolist());q=b*(1+.05*i);platte2d([(-q,.05),(-q*1.02,-l*.22),(-q*.5,-l*.3),(0,-l*.33),(q*.5,-l*.3),(q*1.02,-l*.22),(q,.05)],.028,t1_ if i%2==0 else t2_,.01,r,M);[kugel(tuple(p+np.cross(-dr,nn)*x*q*.8+nn*.02+dr*.0),.014,gold_,r,n=8) for x in(-1,1)]
    # Beine: Oberschenkelplatte, Kniekachel, Beinschiene, Stiefel
    for s in'LR':
        hu,kn,an=k['upperleg01.'+s],k['lowerleg01.'+s],k['foot.'+s];vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));vo=nm(f.m.R['upperleg01.'+s]@np.array((0,-1,0)))
        hint=lambda q,c:-((X-np.array(c))@q+.06)
        for a,b,d,m_ in((.45,.68,.075,dunkel),(.62,.9,.085,stahl_)):f.platte(np.maximum(f.feld(f.glied(hu,kn,a,b,.8)),hint(vo,(np.array(hu)+np.array(kn))/2)),d,m_,gold_ if m_ is stahl_ else None,.009,gs)
        sch_=np.maximum(f.feld(f.glied(kn,an,.13,.93,.8)),hint(vr,(np.array(kn)+np.array(an))/2)-.0);li=np.cross(nm(np.array(an)-np.array(kn)),vr);q=(X-np.array(kn))@li;tt=(X-np.array(kn))@vr;gr=.05*np.exp(-(q/.05)**2)*np.clip(tt*4,0,1);G_=gf(g,3.5)-gr;f.platte(sch_,.075,stahl_,gold_,.01,G_);[f.platte(np.maximum(f.feld(f.glied(kn,an,t0,t0+.055,.8)),0-9),.055,led,None,.01,gs,.04) for t0 in(.3,.62)]
        MK=Matrix(np.vstack([np.stack([li,-vr,nm(-(np.array(an)-np.array(kn))),np.array(kn)+vr*.17],1),[0,0,0,1]]).tolist());e=leer(MK,r);kugel((0,.03,0),.17,stahl_,e,(.95,.62,1.05),30);torus(.15,.013,gold_,e,T(0,.02,0,pi/2,0,0,(1,1.1,1)),32,7);platte2d([(-.03,-.16),(-.045,0),(0,.17),(.045,0),(.03,-.16)],.05,gold_,.012,e,T(0,-.07,0));[platte2d([(0,-.11),(o*.13,-.15),(o*.21,0),(o*.13,.15),(0,.11)],.03,dunkel,.012,e,T(o*.1,.1,0,0,0,-o*.9)) for o in(-1,1)]
        schuh(f,s,ledd,mat('#120d0b',0,.8,.2),gold_,schaft=.42);
        zz=np.array(f.m.ende['toe2-3.'+s]);a_=np.array(an);d_=nm((zz-a_)*np.array((1,1,0)));F=np.linalg.norm(X-(a_+d_*.42+np.array((0,0,-a_[2]+.02)))-0,axis=-1)
        for i in range(5):c=a_+d_*(.12+.13*i);c[2]=.13;F=Feld();fe=a_-d_*.12;zt=np.array(k['toe2-1.'+s]);F.k((fe[0],fe[1],.16),(zt[0],zt[1],.13),.155,.165,.1,0,0);F.k((zt[0],zt[1],.13),tuple(zz+d_*.02+np.array((0,0,.12-zz[2]))),.165,.115,.1,0,0);gF=f.feld(F) if i==0 else gF;f.netz(np.maximum.reduce([gF-.045+.007*i,(np.abs((X-c)@d_)-.085 if i<4 else -((X-c)@d_)-.085),-(gF+.015),.075-Z,Z-.36]),stahl_ if i%2==0 else dunkel)
    # Arme: Unterarmröhre, Ellbogen, Handschuhe
    for s in'LR':
        sh,el,wr=k['upperarm01.'+s],k['lowerarm01.'+s],k['wrist.'+s];f.platte(f.glied(el,wr,.16,.94,.46),.05,stahl_,gold_,.01,gs);f.platte(f.glied(el,wr,.22,.5,.46),.068,dunkel,None,.01,gs);[f.platte(f.glied(el,wr,t0,t0+.06,.46),.082,led,None,.01,gs,.05) for t0 in(.3,.72)]
        b=nm(nm(np.array(el)-np.array(sh))-nm(np.array(wr)-np.array(el)));kugel(tuple(np.array(el)+b*.05),.155,stahl_,r,n=28);p=np.array(el)+b*.15;kristall(tuple(p),.0001,.0001,gl,r);torus(.12,.012,gold_,r,Matrix.Translation(V(np.array(el)+b*.1))@V(b).to_track_quat('Z','X').to_matrix().to_4x4(),26,7);handschuh(f,s,ledd,stahl_,gold_)
    # Schultern: große Lamellen
    for s,o in(('L',1),('R',-1)):
        sh,el=np.array(k['upperarm01.'+s]),np.array(k['lowerarm01.'+s]);d=nm(el-sh);auss=nm(np.array((o,-.1,.55))-d*0);c=sh+np.array((o*.03,0,.05));z_=nm(auss*.75-d*.35);M=Matrix.Translation(V(c))@V(tuple(z_)).to_track_quat('Z','X').to_matrix().to_4x4();e=leer(M,r)
        for i in range(5):
            R0=.33-.012*i;M_=Matrix.Translation(V((0,0,0)))@Matrix.Rotation(0,4,'X');v_=d*(.11*i)-z_*(.02*i*i*.5);e_=leer(Matrix.Translation(V(c+d*(.105*i)+auss*(.02-.008*i)))@(V(tuple(nm(z_*(1-.16*i)+np.array((o,0,0))*.16*i)))).to_track_quat('Z','X').to_matrix().to_4x4(),r);n=9;prof=[(R0*sin(a),R0*.92*cos(a)) for a in np.linspace(1.42,(.0 if i==0 else .72),n)];prof=[(max(1e-5,x),z) for x,z in prof];inn=[(max(1e-5,x-.02),z-.02) for x,z in prof[::-1]];o_=drehk(prof if i==0 else prof+inn[:],stahl_ if i%2==0 else dunkel,44,0,e_,T(s=(1.0,1.12,1)),deckel=False);torus(prof[0][0]*1.005,.014,gold_ if i in(0,4) else stahl_,e_,T(0,0,prof[0][1],s=(1.0,1.12,1)),44,8);[kugel((prof[1][0]*1.01*cos(a),prof[1][0]*1.13*sin(a),prof[1][1]+.01),.013,gold_,e_,n=8) for a in np.arange(0,6.28,.52)]
    # Kragen, Fell, Mantel
    kr=np.maximum(np.abs(Z-hals+.09+.62*np.clip(-(X[...,1]-k['neck01'][1]),-.12,.3))-.06,np.linalg.norm(X[...,:2]-k['neck01'][:2],axis=-1)-.42);f.platte(kr,.05,dunkel,gold_,.01,gs,.03)
    f.mantel=mantel_a(f,man) if not MS else None;
    # Fellkragen über den Schultern
    if CC:zusatz_a(f,art,O,ax,vorn,seit,gb,gs,g)
    if WI:wild_zusatz(f,O,ax,vorn,seit,gb,gs,g)
    if MS:masch_zusatz(f,O,ax,vorn,seit,gb,gs,g)
    if NE:neon_zusatz(f,O,ax,vorn,seit,gb,gs,g)
    if SC:schatten_zusatz(f,O,ax,vorn,seit,gb,gs,g)
    if art in('lava','drache','masch','neon','schatten'):return f
    fm=haarmat('#4a3a2e',.4,.5);fh=haarmat('#8a7460',.4,.5);rg=np.random.default_rng(4);a_,b_,n0=np.array(k['upperarm01.R']),np.array(k['upperarm01.L']),np.array(k['neck01']);w_=np.linspace(-1.95,1.95,60);bog=np.stack([n0+np.array((.62*sin(x)*1.0,.02+.40*cos(x)*1.0,-.02-.16*abs(sin(x))**2-.30*max(0,-cos(x)))) for x in w_]);kf=Feld();[kf.k(tuple(p),tuple(q),.12,.12,.05,0,0) for p,q in zip(bog,bog[1:])];kf.netz(tuple(bog.min(0)-.2),tuple(bog.max(0)+.2),.03,mat('#2a2018',0,.9),par=r)
    n=15000;j=rg.integers(0,59,n);u=rg.random((n,1));c=bog[j]*(1-u)+bog[j+1]*u;ta=nm(bog[j+1]-bog[j]);q=nm(np.cross(ta,rg.normal(size=(n,3))));q[:,2]=np.abs(q[:,2])*.6+q[:,2]*.4;q=nm(q);p0=c+q*.11;aw=nm((c-n0)*np.array((1,1,.0)));d0=nm(q*.6+aw*.55+np.array((0,0,-.35))+rg.normal(0,.16,(n,3)));l=rg.uniform(.13,.27,(n,1));t=np.linspace(0,1,7)[None,:,None];H=p0[:,None]+d0[:,None]*l[:,None]*t+np.array((0,0,-.13))*(t**2)*l[:,None]*2.2;gi=cKDTree(p0[:700]).query(p0)[1];H+=(H[gi]-H)*(.55*t);straehnen(H[::2],.0042,fm,.2);straehnen(H[1::2],.0042,fh,.2)
    if WI:return f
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
    if s=='R' and globals().get('OHNE_HP'):return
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
    PI=art=='pirat';c_=art in('c','pirat');B_REG=globals()['C_REG' if c_ else 'B_REG'];S(4);HA={'spine05':(2,2,14),'spine04':(5,0,6),'spine03':(6,-2,6),'spine02':(6,-3,6),'neck01':(-6,3,-12),'head':(-7,4,-16),'upperleg01.L':(-16,-14,20),'lowerleg01.L':(18,0,0),'upperleg01.R':(12,12,-14),'lowerleg01.R':(10,0,0),'foot.L':('welt',(0,0,28)),'foot.R':('welt',(0,0,-34)),'upperarm01.L':(18,30,8),'lowerarm01.L':(-28,10,0),'upperarm01.R':(-26,-22,-10),'lowerarm01.R':(-34,14,20),**faust('R',(66,92,62)),**faust('L',(66,92,62))}
    if ritt:
        w_=ritt.get('breit',44);HA={'spine05':(6,0,4),'spine04':(4,0,3),'spine03':(2,0,3),'spine02':(0,0,3),'neck01':(-4,0,8),'head':(-6,0,16),'upperleg01.L':(-62,0,w_),'lowerleg01.L':(78,0,0),'upperleg01.R':(-62,0,-w_),'lowerleg01.R':(78,0,0),'foot.L':('welt',(0,0,w_*.55)),'foot.R':('welt',(0,0,-w_*.55)),'upperarm01.L':(-22,24,-8),'lowerarm01.L':(-48,0,-34),'upperarm01.R':(-40,-8,-24),'lowerarm01.R':(-34,14,20),**faust('R',(66,92,62)),**faust('L',(66,92,62))}
        if ritt.get('lenker'):# Hände an einem Lenker, Beine nach vorn
            HA.update({'spine05':(10,0,0),'spine04':(6,0,0),'spine03':(4,0,0),'spine02':(2,0,0),'neck01':(-8,0,12),'head':(-10,0,22),'upperarm01.L':(-52,22,0),'lowerarm01.L':(-26,0,-6),'upperarm01.R':(-52,-22,0),'lowerarm01.R':(-26,0,6),'upperleg01.L':(-78,0,w_),'lowerleg01.L':(58,0,0),'upperleg01.R':(-78,0,-w_),'lowerleg01.R':(58,0,0)});HA=MH.griff_richten(B_REG,HA,'R',(1,.15,.1));HA=MH.griff_richten(B_REG,HA,'L',(-1,.15,.1))
        else:HA=MH.griff_richten(B_REG,HA,'R',(-.45,-.55,.75));HA=MH.griff_richten(B_REG,HA,'L',(-.8,-.1,.35))
    else:HA=MH.fuss_boden(B_REG,HA,'L');HA=MH.griff_richten(B_REG,HA,'R',(.35,-.75,.45));HA=MH.griff_richten(B_REG,HA,'L',(.75,.35,-.35))
    f=koerper(B_REG,HA,'#e2b493' if not c_ else '#bf8f74','#b87462' if not c_ else '#955248',h);kopf_b_haar(f,'c' if c_ else art);k,X,r=f.m.kopf,f.X,f.r;Z=X[...,2];g,gs,gg=f.g,f.gs,f.gg
    stahl_=buckel(mat('#8a90a0',.95,.25,.1,8,.8,'#ffffff',.6,'#0a0a10',.08),15,.06);dunkel=mat('#17151f',.7,.3,.15,8,.85,'#7a78a0',.6,'#030206',.12,coat=.3);led=mat('#15131a',0,.42,.25,16,.5,'#6a6680',.6,'#020203',.1,coat=.15);anzug=mat('#1c1b24',0,.6,.12,20,.3,'#5a5870',.5,'#030306',.08);mant=gewebe(mat('#1b1a26',0,.62,.12,6,.5,'#5c5880',.55,'#010103',.1,sheen=.2),150,.18);futter=mat('#4a1c8a',0,.55,.12,6,.3,'#a070ff',.5,'#10042a',.1,sheen=.3);gl=leucht('#8a2cff',3.0,'#e8ccff');f.gl=gl;import tiere3;schat=tiere3.riss('#120c1e',2.6,.028,3.2,'#8a30ff',ro=.3,bump=.3,bs=8,kante=.8,kc='#7a6ab0',dreck=.6,dc='#020106',var=.1,coat=.4)
    if c_:stahl_=buckel(mat('#6c707c',.95,.3,.14,9,.95,'#f4f6ff',.65,'#08080c',.12),15,.08);dunkel=buckel(mat('#2a2933',.9,.34,.18,9,1.0,'#b8b8d4',.6,'#050508',.14),14,.1);led=buckel(mat('#2c211e',0,.48,.35,12,.7,'#8a6a5a',.7,'#070302',.16,coat=.1),60,.3,d=.007);anzug=gewebe(mat('#2a2a33',0,.85,.2,14,.3,'#6a6878',.5,'#050508',.12),170,.3);mant=buckel(mat('#23222b',0,.46,.3,7,.8,'#8a889c',.6,'#040407',.16,coat=.12),48,.28,d=.008);futter=gewebe(mat('#3c1a66',0,.6,.12,6,.3,'#a070ff',.5,'#0c031e',.14,sheen=.3),150,.2)
    if PI:mant=buckel(mat('#4a1a16',0,.6,.35,7,.7,'#a86a50',.65,'#0a0302',.2),48,.25,d=.008);futter=gewebe(mat('#8a6a34',0,.75,.3,6,.4,'#e0c080',.5,'#1c1004',.16),140,.25);stahl_=mat('#a07830',.95,.3,.2,10,.75,'#ffe0a0',.75,'#1c0e02',.14);anzug=gewebe(mat('#2c2a30',0,.88,.3,12,.4,'#7a7684',.6,'#060508',.16),150,.3)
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
    for i,(dz,ks,b) in enumerate(((0,.0,.05),(-.15,.35,.035),(-.13,-.3,.035))):reif(f,(k['spine05'][0],k['spine05'][1],bz+dz-b),(k['spine05'][0],k['spine05'][1],bz+dz+b),0,1,.088+.013*i,led,stahl_ if i==0 else None,gs,90,(0,-1,0),None,.008,.03,.9,3,lambda A,ks=ks:ks*.42*np.sin(A))
    P=strahl(f,[(k['spine05'][0],k['spine05'][1],bz)],[(0,-1.,0)],.105,gs,.9)[0][0];e=leer(T(*P),r);platte2d([(-.08,-.06),(-.1,0),(-.08,.06),(.08,.06),(.1,0),(.08,-.06)],.03,stahl_,.01,e)
    # Mantel oben: Rumpf und Ärmel, vorn offen
    offen=.16+.18*np.clip(u+.1,0,1)+.05*np.clip(-u-.2,0,1);man=np.maximum.reduce([gf(gg,2.4)-.068-fa*1.1,kopfab+.05,np.where(t>.0,offen-np.abs(w),-1),-(u+.60),hand('L',.14),np.where(np.linalg.norm(X-np.array(k['lowerarm01.R']),axis=-1)<9,-1,-1)])
    rarm=f.feld(f.glied(k['lowerarm01.R'],k['wrist.R'],-.1,1.6,1.0));man=np.maximum(man,-rarm) if not PI else man;f.netz(np.maximum(man,-(gf(gg,2.4)-(.008 if PI else .038)-fa*1.1)),mant)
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
    for i in range(7):q=i/6;K_[i]=np.array([kn+(-vorn*cos(p)*(.27+.10*q)+seit*sin(p)*(.29+.13*q))+ax*(q*(.40-.10*abs(p)/2.45)+.02) for p in ph]) if not PI else np.array([kn+(-vorn*cos(p)*(.27+.20*q)+seit*sin(p)*(.29+.26*q))+ax*(.16*sin(q*pi*.75)+.02) for p in ph])
    o=bahn(K_,mant);verdicken(o,.03,1,futter);rohr([tuple(p) for p in K_[-1]],.013,stahl_,6,r,None,2);[rohr([tuple(p) for p in K_[:,j]],.013,stahl_,6,r,None,2) for j in(0,-1)]
    f.basis=(O,ax,vorn,seit,gs,gg,g);f.stoffe=dict(stahl=stahl_,dunkel=dunkel,led=led,mant=mant,futter=futter,gl=gl)
    # rechter Arm: Schattenpanzer
    if PI:import sets3;sets3.pirat_extra(f);return f
    sh,el,wr=[np.array(k[b+'.R']) for b in('upperarm01','lowerarm01','wrist')];(reif(f,el,wr,.05,.97,.058,schat,None,gs,weit=.4),[reif(f,el,wr,.07+.23*i,.27+.23*i,.092-.008*i,dunkel,stahl_,gs,weit=.42,form=lambda A:.035*np.cos(A)) for i in range(4)]) if not PI else None
    for i in range(4):q=el+(wr-el)*(.18+.2*i);au=nm(np.array((-1,.25,.35)));p=f.auf([q+au*.4],.06,gs)[0];hornr([tuple(p-au*.03),tuple(p+au*.10+nm(el-wr)*.06),tuple(p+au*.17+nm(el-wr)*.30)],.042,stahl_,r,3,.02,9,.004)
    d=nm(el-sh)
    for i in range(3):
        R0=.27-.018*i;z_=nm(np.array((-.75+.2*i,0,.65-.25*i)));e_=leer(Matrix.Translation(V(sh+d*(.12*i)+np.array((-.03,0,.03))))@V(tuple(z_)).to_track_quat('Z','X').to_matrix().to_4x4(),r);prof=[(max(1e-5,R0*sin(a)),R0*.9*cos(a)) for a in np.linspace(1.35,0 if i==0 else .75,9)];drehk(prof,schat if i%2==0 else dunkel,40,0,e_,T(s=(1,1.12,1)),deckel=False);torus(prof[0][0],.011,stahl_,e_,T(0,0,prof[0][1],s=(1,1.12,1)),40,7)
    # Beine
    for s in'LR':
        hu,kn_,an=k['upperleg01.'+s],k['lowerleg01.'+s],k['foot.'+s];vr=nm(f.m.R['lowerleg01.'+s]@np.array((0,-1,0)));schuh(f,s,led,mat('#0a090c',0,.8,.2),stahl_,.0,.80);[f.platte(f.feld(f.glied(kn_,an,t0,t0+.05,.7)),.075,dunkel,None,.01,gs,.04) for t0 in(.32,.52,.72)];[kugel(tuple(f.auf([np.array(kn_)*(1-t0-.025)+np.array(an)*(t0+.025)+vr*.5],.08,gs)[0]),.03,stahl_,r,n=12) for t0 in(.32,.52,.72)]
        MK=Matrix(np.vstack([np.stack([np.cross(nm(np.array(an)-np.array(kn_)),vr),-vr,nm(-(np.array(an)-np.array(kn_))),np.array(kn_)+vr*.13],1),[0,0,0,1]]).tolist());e=leer(MK,r);platte2d([(-.1,-.16),(-.13,.02),(-.07,.16),(0,.22),(.07,.16),(.13,.02),(.1,-.16),(0,-.24)],.05,dunkel,.02,e);platte2d([(-.05,-.1),(-.06,.02),(0,.13),(.06,.02),(.05,-.1),(0,-.15)],.06,stahl_,.012,e,T(0,-.01,0))
    f.platte(f.glied(k['upperleg01.R'],k['lowerleg01.R'],.42,.5,.7),.05,led,None,.01,gs,.03)
    handschuh(f,'L',led,None,stahl_);handschuh(f,'R',schat,dunkel if not c_ else None,stahl_)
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

koenig=lambda h=.022:figur_a(h,'koenig')
lava=lambda h=.022:figur_a(h,'lava')
wildnis=lambda h=.022:figur_a(h,'wild')
maschine_=lambda h=.022:figur_a(h,'masch')
neon_=lambda h=.022:figur_a(h,'neon')
schatten_=lambda h=.022:figur_a(h,'schatten')
drachenritter=lambda h=.022:figur_a(h,'drache')
