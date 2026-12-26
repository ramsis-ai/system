# Dritte Fassung der Tiere: Anatomie mit Muskeln, echtes Fell aus Haaren, Schuppenhaut, Studiolicht. Blickrichtung -y.
from figA import *
from studio import *
import os
FREI=bool(os.environ.get('FREI'))# FREI=1: freigestellt mit Schatten statt Studiohintergrund, für die App
def rahmen(P,richt,linse=70,rand=.06,lo=.5,hi=1.5):# kleinster Ausschnitt, der alle Punkte P zeigt (wie persp in szene): Ziel, Breite der längeren Seite, Verhältnis Höhe zu Breite
    d=nm(np.array(richt,float));x=nm(np.cross((0,0,1.),d));y=np.cross(d,x);P=np.asarray(P,float);z=(P.min(0)+P.max(0))/2;br=np.linalg.norm(P.max(0)-P.min(0))
    for _ in range(30):
        ab=br*linse/36;q=P-z;t=np.maximum(ab-q@d,.1);u=(q@x)/t*ab;v=(q@y)/t*ab;z=z+x*(u.max()+u.min())/2+y*(v.max()+v.min())/2;du,dv=u.max()-u.min(),v.max()-v.min();f=min(hi,max(lo,dv/du));br=(max(du,dv/f) if f<1 else max(dv,du*f))/(1-2*rand)*.7+br*.3
    return tuple(float(a) for a in z),float(br),float(f)
def nur(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def stoffe():
    m={};m['stahl']=buckel(mat('#6c707c',.95,.34,.2,9,.95,'#f4f6ff',.65,'#0a0806',.14),15,.10);m['dunkel']=buckel(mat('#2c2b33',.9,.4,.22,9,1.0,'#b8b8d0',.65,'#060506',.16),14,.12);m['rost']=buckel(mat('#5a3c2a',.75,.55,.4,10,.7,'#c09070',.75,'#140804',.22),22,.2);m['gold']=mat('#9a6c2c',.95,.34,.2,10,.75,'#ffdca0',.75,'#1c0e02',.14);m['led']=buckel(mat('#4a2c1c',0,.55,.4,10,.6,'#a87850',.75,'#0e0502',.18),45,.35,d=.01);m['ledd']=buckel(mat('#221613',0,.5,.4,10,.6,'#7a5a48',.75,'#050201',.16),45,.35,d=.01);m['bein']=buckel(mat('#b9a98a',0,.5,.35,9,.6,'#f0e4c8',.85,'#2a1a0c',.18),30,.15);m['horn']=buckel(mat('#2a2422',.05,.42,.35,8,.8,'#a89888',.7,'#060302',.16),26,.2);return m
def T_mit(F_,M,fn):# Formen in einem gedrehten Achsenkreuz; Spiegelung links/rechts gilt dort, nicht in der Welt
    a=len(F_.q);fn(F_);J=M.inverted();neu_=F_.q[a:];del F_.q[a:];S_=Matrix.Diagonal((-1,1,1,1))
    for q in neu_:
        I0=Matrix((q[4:8],q[8:12],q[12:16],(0,0,0,1)))
        for X_ in ((None,S_) if q[3]>0 else (None,)):
            I=(I0@X_ if X_ else I0)@J;F_.q.append([q[0],q[1],q[2],0.]+[I[i][j] for i in range(3) for j in range(4)]+q[16:])
class Tier:
    def __init__(s,lo,hi,h=.022,seed=5):S(seed);s.f=Feld();s.lo=np.array(lo,float);s.hi=np.array(hi,float);s.h=h;s.r=leer();s.m=stoffe();s.kopfM=Matrix.Identity(4);s.rg=np.random.default_rng(seed)
    def mit(s,M,fn):# Formen in eigenem Achsenkreuz bauen (z. B. gedrehter Kopf)
        T_mit(s.f,M,fn)
    def fest(s,glatt=0):s.g=s.f.gitter(tuple(s.lo),tuple(s.hi),s.h);s.g=gf(s.g,glatt) if glatt else s.g;s.gs=gf(s.g,2.6);s.X=np.stack(np.meshgrid(*[np.arange(n)*s.h+l for n,l in zip(s.g.shape,s.lo)],indexing='ij'),-1).astype('f');return s
    def an(s,P,g=None):return map_coordinates(s.g if g is None else g,((np.asarray(P,float)-s.lo)/s.h).reshape(-1,3).T,order=1,mode='nearest').reshape(np.shape(P)[:-1])
    def grad(s,P,g=None):e=s.h;return nm(np.stack([s.an(P+np.eye(3)[i]*e,g)-s.an(P-np.eye(3)[i]*e,g) for i in range(3)],-1))
    def netz(s,g,m,farbe=None):return Figur.netz(s,g,m,farbe)
    def feld(s,F):return F.gitter(tuple(s.lo),tuple(s.lo+(np.array(s.g.shape)-1+.25)*s.h),s.h)
    platte=lambda s,*a,**k:Figur.platte(s,*a,**k)
    auf=lambda s,*a,**k:Figur.auf(s,*a,**k)
    linie=lambda s,*a,**k:Figur.linie(s,*a,**k)
    glied=lambda s,*a,**k:Figur.glied(s,*a,**k)
    def lok(s,P,M=None):J=np.array((M or s.kopfM).inverted());return np.asarray(P)@J[:3,:3].T+J[:3,3]
    def welt(s,P,M=None):J=np.array(M or s.kopfM);return np.asarray(P,float)@J[:3,:3].T+J[:3,3]
    def punkte(s,n,dichte,seed=1,g=None):
        from skimage.measure import marching_cubes
        g=s.g if g is None else g;v,F,_,_=marching_cubes(g,0);v=v*s.h+s.lo;rg=np.random.default_rng(seed);a=v[F];A=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)*np.clip(dichte(a.mean(1)),0,1);i=rg.choice(len(F),n,p=A/A.sum());u=rg.random((n,2));u=np.where(u.sum(1,keepdims=True)>1,1-u,u);q=a[i];return q[:,0]+(q[:,1]-q[:,0])*u[:,:1]+(q[:,2]-q[:,0])*u[:,1:]
def fellmat(ro=.38,rr=.45):# Haarfarbe je Haar aus dem Attribut 'farbe'
    m=bpy.data.materials.new('fell');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;N.clear();b=N.new('ShaderNodeBsdfHairPrincipled');b.parametrization='COLOR';b.inputs['Roughness'].default_value=ro;b.inputs['Radial Roughness'].default_value=rr;a=N.new('ShaderNodeAttribute');a.attribute_name='farbe';L.new(a.outputs['Color'],b.inputs['Color']);o=N.new('ShaderNodeOutputMaterial');L.new(b.outputs[0],o.inputs[0]);return m
def pelz(T_,n,laenge,richtung,farbe,dick=.004,buesch=.6,ng=9000,anheben=.45,schwer=.12,k=6,seed=1,g=None,m=None,wirr=.12,spitz=.12,dichte=None):
    g=T_.g if g is None else g;rg=np.random.default_rng(seed+7);D=lambda P:np.clip(laenge(P)*40,0,1)*(dichte(P) if dichte else 1);P=T_.punkte(n,D,seed,g);L_=laenge(P)*rg.uniform(.75,1.2,n);N=T_.grad(P,g);d=np.asarray(richtung(P),float);d=np.broadcast_to(d,P.shape);d=nm(d-N*(d*N).sum(1,keepdims=True));G=rg.choice(n,min(ng,n),False);gi=cKDTree(P[G]).query(P)[1];wg=rg.normal(0,wirr*1.6,(len(G),3))[gi];d=nm(d+N*anheben+wg+rg.normal(0,wirr,(n,3)));Q=np.empty((n,k,3));Q[:,0]=P-N*.012;st=(L_/(k-1))[:,None]
    for i in range(1,k):
        d=nm(d+np.array((0,0,-schwer))*i/k);q=Q[:,i-1]+d*st;a=T_.an(q,g);nah=a<.012
        if nah.any():q[nah]+=T_.grad(q[nah],g)*(.014-a[nah])[:,None]
        Q[:,i]=q
    t=np.linspace(0,1,k)[None,:,None];Lg=Q[G][gi];z=buesch*t**1.1;Q=Q+(Lg-Q)*z*np.clip(1-np.linalg.norm(Q[:,:1]-Lg[:,:1],axis=2,keepdims=True)/.25,0,1);C=np.clip(farbe(P,rg),0,1);C=C*rg.uniform(.7,1.2,(n,1))*rg.uniform(.8,1.12,len(G))[gi][:,None];o=straehnen(Q,dick*rg.uniform(.7,1.25,n),m or fellmat(),spitz);c=o.data;a=c.attributes.new('farbe','FLOAT_COLOR','CURVE');a.data.foreach_set('color',np.c_[C,np.ones(n)].astype('f').ravel());return o
LF=lambda h_:np.array(lin(h_))
mischf=lambda a,b,t:a*(1-np.clip(t,0,1)[:,None])+b*np.clip(t,0,1)[:,None]
def auge3(T_,M,p,r_,iris,rand,es,gaze=(0,-1,0),schlitz=False,ir=.80):# Auge mit Lidern sitzt im Achsenkreuz M
    c=M@V(p);G=(M.to_3x3()@V(gaze)).normalized();o=kugel(tuple(c),r_,augenmat(iris,rand,tuple(G),es,.965 if not schlitz else .99,ir),T_.r,n=32);return c
def zaehne(par,L_,m):# (Fuß, Spitze, Dicke)
    [horn_(tuple(a),tuple(V(a).lerp(V(b),.55)+V((0,-.015,0))),tuple(b),q,par,m) for a,b,q in L_]
def kette3(par,P,m,gl=.055,d=.016):import tiere4;tiere4.kette_(par,P,m,gl,d)
def buehne(akz='#5a90ff',warm='#ffe2c0',z=(0,0,1.8),k=1.0,kalt='#7aa0ff',gross=1.0):
    g=gross;flaeche((6.5*g,-7*g,7.5*g),z,4*g,5*g,1500*k*g*g,warm);flaeche((-4*g,-7.5*g,3*g),z,2*g,5*g,420*k*g*g,kalt);flaeche((-6*g,3.5*g,5*g),z,1.4*g,6*g,1100*k*g*g,akz);flaeche((4*g,6.5*g,5.5*g),z,1.4*g,6*g,1100*k*g*g,akz);flaeche((3*g,-8*g,-.2),z,6*g,1.2*g,150*k*g*g,'#8090b0')
    o=Netz().add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]).ob(mat('#17171d',0,.92,.6,2.2,.3,'#5a6488',.3),0);o.is_shadow_catcher=FREI;return o
def foto(aus,ziel,br,PR=16,W=900,H=None,richt=(9,-10,2.6),linse=70,grund=(.36,.24,.12),bel=0,schein=.45):# Bild mit Studiohintergrund
    import cv2,os
    _i=os.environ.get('ICON')
    if _i:_v=[float(x) for x in _i.split(',')];ziel,br=tuple(_v[:3]),_v[3]
    H=H or W;ab=br*linse/36
    if FREI:szene(ziel,br,W,H,PR,aus=aus,richt=richt,persp=(linse,ab),himmel=.12,sonne=.12,sr=(.3,-1,1.0),hc=('#2a3458','#5a5a70'),rand=.15,schein=schein,tiefe=aus+'.npy' if os.environ.get('TIEFE') else None,bel=bel,trans=True);return
    szene(ziel,br,W,H,PR,aus=aus,richt=richt,persp=(linse,ab),himmel=.12,sonne=.12,sr=(.3,-1,1.0),hc=('#2a3458','#5a5a70'),rand=.15,schein=schein,tiefe=aus+'.npy',bel=bel)
    g=cv2.imread(aus);T=np.load(aus+'.npy');yy,xx=np.mgrid[0:H,0:W];x=g.astype(np.float32)/255;r=np.hypot((xx-W*.5)/(W*.62),(yy-H*.42)/(H*.55));gr=np.clip(1-r,0,1)[...,None]**1.4*np.array(grund,np.float32);A=np.where(T>900,1,np.clip((T-(ab+br*.55))/(br*1.6),0,1)).astype(np.float32);A=cv2.GaussianBlur(A,(0,0),.8)[...,None];cv2.imwrite(aus,np.clip((1-(1-x)*(1-gr*A))*255,0,255).astype(np.uint8))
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
def fluegelhaut(par,W_,R_,m,bauch,ein=.22,n=26,m_=22,riss=.0,falten_=.05,seed=3,loch=0):# Haut zwischen Fingern: Bögen am Saum, Falten zu den Knochen, ausgefranst
    rg=np.random.default_rng(seed);v=[];fc=[];C=[];W_=np.array(W_,float);R=[np.array(p,float) for p in R_]
    for i in range(len(R)-1):
        a,b=R[i],R[i+1];o=len(v);nrm=nm(np.cross(a-W_,b-W_));nrm=nrm if nrm@np.array(bauch)>0 else -nrm;L_=np.linalg.norm(a-b);ph=rg.uniform(0,6,4)
        for u in range(n+1):
            s=u/n;e=a+(b-a)*s;e=e+(W_-e)*ein*sin(pi*s);fr=riss*(abs(sin(s*9+ph[0]))**3*.6+abs(sin(s*23+ph[1]))**2*.4)*sin(pi*s)**.5
            for w in range(m_+1):t=w/m_*(1-fr);p=W_+(e-W_)*t;d=np.linalg.norm(np.array(bauch))*sin(pi*s)*sin(pi*min(1,t*.92))*.9+falten_*t*sin(s*pi*7+ph[2]+t*2)*sin(pi*s)+falten_*.6*t*t*sin(s*pi*13+ph[3]);v.append(p+nrm*d);k=.55+.45*min(1,4*s*(1-s)+.1)*(.6+.4*t);C.append((k,k,k,1))
        fc+=[(o+u*(m_+1)+w,o+u*(m_+1)+w+1,o+(u+1)*(m_+1)+w+1,o+(u+1)*(m_+1)+w) for u in range(n) for w in range(m_) if not(loch and w>m_*.35 and rg.random()<loch*w/m_)]
    me=bpy.data.meshes.new('fh');me.from_pydata([tuple(p) for p in v],[],fc);me.update();me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',np.array(C,'f').ravel());return fertig(me,m,0,2,True,par,None,1)
def hornr(P,r_,m,par,ring=14,tiefe=.07,n=14,spitz=.02):# geripptes Horn entlang Punkten
    return rohr(P,lambda t:(r_*(1-t)**.75+spitz)*(1+tiefe*(1-t)*abs(sin(t*pi*ring))),m,n,par,None,10)
def schilde(T_,groesse,zug,m,seed=4,heb=.10,kiel=.16,g=None,hell=.25):# gekielte Rückenschilde, dachziegelartig
    P=T_.punkte(26000,lambda p:(groesse(p)>0)*1.,seed,g);L_=groesse(P);k=L_>0;P,L_=P[k],L_[k];K_=cKDTree(P);weg=np.zeros(len(P),bool);I=[]
    for i in range(len(P)):
        if weg[i]:continue
        I.append(i);weg[K_.query_ball_point(P[i],L_[i]*.62)]=True
    P,L_=P[I],L_[I];rg=np.random.default_rng(seed);N=T_.grad(P,g);d=np.asarray(zug(P),float);d=np.broadcast_to(d,P.shape);d=nm(d-N*(d*N).sum(1,keepdims=True));q=np.cross(d,N);U_=[(-.55,0),(-.38,.42),(.05,.55),(.5,.34),(.78,0),(.5,-.34),(.05,-.55),(-.38,-.42)];A=[(-.32,0),(-.18,.22),(.05,.28),(.30,.17),(.55,0),(.30,-.17),(.05,-.28),(-.18,-.22)];V_=[];C=[]
    for (u,w),z in [(x,0) for x in U_]+[(x,1) for x in A]:
        ht=(heb*max(0,u+.35)+(.10 if z else -.03)+(kiel*(1-abs(w)*3)*(u+.5) if z and abs(w)<.05 else 0));V_.append(P+d*(u*L_)[:,None]+q*(w*L_)[:,None]+N*(ht*L_)[:,None]);C.append(np.full(len(P),.62 if not z else 1.0+hell*(u>.4)))
    V_=np.stack(V_,1);h_=rg.uniform(.75,1.2,len(P));C=np.stack(C,1)*h_[:,None];n=len(P);F=[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[tuple(range(8,16))];o=(np.arange(n)*16)
    me=bpy.data.meshes.new('sch');me.from_pydata(V_.reshape(-1,3).tolist(),[],[tuple(int(j+x) for j in f) for x in o for f in F]);me.update();c=np.ones((n*16,4),'f');c[:,:3]=C.reshape(-1,1);me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',c.ravel());return fertig(me,m,0,1,False,T_.r)
def kralle3(T_,p,d,l,r_,m):p,d=np.array(p,float),nm(np.array(d,float));hornr([tuple(p-d*l*.25),tuple(p+d*l*.35+np.array((0,0,l*.20))),tuple(p+d*l*.8+np.array((0,0,l*.05))),tuple(p+d*l*1.02+np.array((0,0,-l*.32)))],r_,m,T_.r,3,.03,10,.006)
def knochenmat(c='#80725c',hell='#d6c8a6',dreck='#140c05',gruen='#2e3a26'):# alter Knochen: Risse, Schmutz in Vertiefungen, Moosflecken
    m=buckel(mat(c,0,.62,.6,5,.75,hell,.95,dreck,.24),17,.25,d=.02);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];alt=b.inputs['Base Color'].links[0].from_socket;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.7;no.inputs['Detail'].default_value=8;L.new(tc.outputs['Object'],no.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(no.outputs[0],r.inputs[0]);[setattr(r.inputs[i],'default_value',x) for i,x in((1,.52),(2,.72),(3,0),(4,.6))];q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(r.outputs[0],q.inputs[0]);L.new(alt,q.inputs[6]);q.inputs[7].default_value=(*lin(gruen),1);wx=N.new('ShaderNodeMix');wx.data_type='RGBA';wx.inputs[0].default_value=.35;L.new(tc.outputs['Object'],wx.inputs[6]);L.new(no.outputs['Color'],wx.inputs[7]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=2.4;L.new(wx.outputs[2],v.inputs['Vector']);r2=N.new('ShaderNodeMapRange');L.new(v.outputs['Distance'],r2.inputs[0]);[setattr(r2.inputs[i],'default_value',x) for i,x in((1,0),(2,.012),(3,.85),(4,0))];q2=N.new('ShaderNodeMix');q2.data_type='RGBA';L.new(r2.outputs[0],q2.inputs[0]);L.new(q.outputs[2],q2.inputs[6]);q2.inputs[7].default_value=(.012,.008,.004,1);L.new(q2.outputs[2],b.inputs['Base Color']);return m
def knochen_(par,a,b,r0,m,h=.022,dick=1.0,schlank=.62):# Röhrenknochen mit Gelenkrollen, leicht gebogen
    a,b=V(a),V(b);d=b-a;L=d.length;M=Matrix.Translation(a)@d.to_track_quat('Z','X').to_matrix().to_4x4();f=Feld();u=r0*schlank;f.k((0,0,0),(r0*.18,0,L*.5),r0*.9,u,r0*.9,0,0);f.k((r0*.18,0,L*.5),(0,0,L),u,r0*.85,r0*.9,0,0)
    for s in(-1,1):f.e((s*r0*.62,0,0),(r0*.72,r0*.95,r0*.75),k=r0*.6,mir=0);f.e((s*r0*.58,0,L),(r0*.66,r0*.9,r0*.72),k=r0*.6,mir=0)
    f.e((0,-r0*1.0,L),(r0*.35,r0*.4,r0*.5),k=r0*.4,mir=0,op=1);q=r0*1.7;o=f.netz((-q,-q,-q),(q,q,L+q),h,m,None,None,par,M);return o
def wirbel3(m,h=.045):# ein Wirbel als Vorlage (Länge 1 entlang y), wird kopiert
    f=Feld();f.k((0,-.50,0),(0,-.1,0),.40,.27,.2,0,0);f.k((0,.1,0),(0,.50,0),.27,.42,.2,0,0);f.k((0,-.1,.32),(0,.18,1.05),.16,.13,.12,0,0);f.k((0,.18,1.05),(0,.46,1.55),.13,.07,.08,0,0);f.k((0,.35,.55),(0,.40,1.2),.08,.06,.12,0,0);f.k((.2,-.05,.12),(.82,.16,.26),.16,.10,.12);f.e((.88,.18,.28),(.13,.15,.11),k=.08);f.k((.16,-.38,.30),(.24,-.68,.42),.11,.08,.08);f.k((.14,.36,.30),(.22,.60,.36),.11,.08,.08);f.e((0,0,.22),(.11,.9,.09),k=.04,op=1,mir=0);o=f.netz((-1.15,-.95,-.55),(1.15,.95,1.75),h,m);me=o.data;bpy.data.objects.remove(o);return me
def kopie(me,M,par):o=bpy.data.objects.new('k',me);bpy.context.scene.collection.objects.link(o);o.parent=par;o.matrix_local=M;return o
def kurve(P,n):# glatte Punktfolge durch Stützpunkte, gleichmäßig
    P=[V(p) for p in P];E=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]];Q=[]
    for i in range(1,len(E)-2):
        a,b,c,d=E[i-1:i+3];Q+=[.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.linspace(0,1,20)[:-1]]
    Q=np.array(Q+[P[-1]]);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];return np.stack([np.interp(np.linspace(0,s[-1],n),s,Q[:,i]) for i in range(3)],1)
def geisternebel(aus,ziel,br,richt,linse,quellen,farbe,h=.05,n=60,dichte=3,st=.9,box=None,funken=.25,auf=2.2,rfarbe=(.03,.05,.05),rauch=.5,rd=1.2,leer_=None):# leuchtender Nebel mit Tiefe ins fertige Bild
    import cv2;import feuer as FE
    g=cv2.imread(aus,-1 if FREI else 1);T=np.load(aus+'.npy');H,W=T.shape;ab=br*linse/36;kam,px=FE.kamera_p(ziel,richt,linse,ab,W,H);Q=np.array(quellen,float);lo,hi=box or (Q[:,:3].min(0)-1.0,Q[:,:3].max(0)+np.array((1.0,1.0,1.9)));f=FE.Feuer(lo,hi,h,auftrieb=auf,wirbel=7,kuehl2=.5,kuehl1=.55,rauch=rauch,rauchweg=.7 if rauch<1 else .18,unruhe=14,druck=.5);f.lauf(lambda t:[(*q[:3],q[3],.4*np.sin(t*5+i),.4*np.cos(t*4+i*2),.5,q[4],1.5) for i,q in enumerate(Q)],n,funken=funken,it=12,dt=.02,leben=1.6,fall=-.8);o=f.bild(kam,W,H,px,T,farbe=farbe,dichte=dichte,rdichte=rd,rfarbe=rfarbe);fu=f.funkenbild(kam,W,H,px,T,farbe=tuple(float(x) for x in farbe[40]),dick=1.6);cv2.imwrite(aus,FE.mischen(g,o*np.array((st,st,st,1),np.float32),fu*.7,.6)[...,:4 if FREI else 3])
def maehne(T_,P0,D0,L_,n=12,schwer=.5,wind=(0,.3,0),ng=260,buesch=.75,dick=.0036,farbe=None,spitze=None,seed=3,wirr=.10,welle=.25,g=None,m=None):# lange Haare mit Schwerkraft, Wind und Anstoßen am Körper
    rg=np.random.default_rng(seed);N=len(P0);G=rg.choice(N,min(ng,N),False);gi=cKDTree(P0[G]).query(P0)[1];wg=rg.normal(0,wirr*2,(len(G),3))[gi];lg=rg.uniform(.75,1.15,len(G))[gi];L_=L_*lg*rg.uniform(.85,1.1,N);d=nm(D0+wg+rg.normal(0,wirr,(N,3)));ph=rg.uniform(0,6.28,(len(G),3))[gi];Q=np.empty((N,n,3));Q[:,0]=P0;st=(L_/(n-1))[:,None];wi=np.array(wind,float)
    for i in range(1,n):
        t=i/(n-1);w=np.sin(ph+t*np.array((7.,6.,8.)))*welle;d=nm(d+np.array((0,0,-schwer))*.45+wi*.32*(.4+t)+w*.30);q=Q[:,i-1]+d*st
        if T_ is not None:
            a=T_.an(q,g);b=a<.02
            if b.any():q[b]+=T_.grad(q[b],g)*(.022-a[b])[:,None]
        Q[:,i]=q
    t=np.linspace(0,1,n)[None,:,None];Lg=Q[G][gi];Q=Q+(Lg-Q)*buesch*t**.8*.9;o=straehnen(Q,dick*rg.uniform(.7,1.2,N),m or fellmat(.28,.35),.15);c0=np.array(farbe if farbe is not None else LF('#0a090c'));c1=np.array(spitze if spitze is not None else c0);C=(c0+(c1-c0)*np.clip(t*1.5-.5,0,1)**1.2)*rg.uniform(.6,1.4,(N,1,1));C=np.dstack([np.broadcast_to(C,(N,n,3)),np.ones((N,n,1))]);a=o.data.attributes.new('farbe','FLOAT_COLOR','POINT');a.data.foreach_set('color',C.astype('f').ravel());return o
def federmat(c,spitze,saum,schaft='#b8a88c',ro=.45,schimmer=None):# Feder: Kiel, feine Äste, heller Saum, Einrisse; Lage auf der Feder steckt im Attribut 'fuv' (quer, längs, Zufall)
    m=bpy.data.materials.new('feder');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=ro;b.inputs['Sheen Weight'].default_value=.25
    if schimmer:b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Tint'].default_value=(*lin(schimmer),1);b.inputs['Coat Roughness'].default_value=.3
    a=N.new('ShaderNodeAttribute');a.attribute_name='fuv';s=N.new('ShaderNodeSeparateColor');L.new(a.outputs['Color'],s.inputs[0]);u,v,z=s.outputs
    def ma(op,x,y=0,c_=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,w in enumerate((x,y,c_)):
            if w is None:continue
            if hasattr(w,'node'):L.new(w,q.inputs[i])
            else:q.inputs[i].default_value=w
        return q.outputs[0]
    def mr(x,p,q_,c0,d):q=N.new('ShaderNodeMapRange');L.new(x,q.inputs[0]);[setattr(q.inputs[i],'default_value',w) for i,w in((1,p),(2,q_),(3,c0),(4,d))];return q.outputs[0]
    def mix(f,x,y,t='MIX'):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=t
        for i,w in((0,f),(6,x),(7,y)):
            if hasattr(w,'node'):L.new(w,q.inputs[i])
            elif i==0:q.inputs[0].default_value=w
            else:q.inputs[i].default_value=(*lin(w),1)
        return q.outputs[2]
    q=ma('ABSOLUTE',ma('SUBTRACT',ma('MULTIPLY',u,2),1));ast=ma('SINE',ma('MULTIPLY',ma('SUBTRACT',v,ma('MULTIPLY',q,.16)),260.));col=mix(mr(v,.35,1,0,1),c,spitze);col=mix(ma('MULTIPLY',mr(q,.72,1,0,1),.7),col,saum);h=mr(z,0,1,.62,1.3);hc=N.new('ShaderNodeCombineColor');[L.new(h,hc.inputs[i]) for i in range(3)];col=mix(1,col,hc.outputs[0],'MULTIPLY');col=mix(mr(ast,-1,1,.35,0),col,'#000000');col=mix(mr(q,.03,.075,.9,0),col,schaft);wz=mr(v,0,.3,.55,0);col=mix(wz,col,'#000000');L.new(col,b.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.006;L.new(ma('ADD',ast,ma('MULTIPLY',mr(q,0,.08,1,0),6)),bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    no=N.new('ShaderNodeTexNoise');no.noise_dimensions='2D';cx=N.new('ShaderNodeCombineXYZ');L.new(ma('ADD',ma('MULTIPLY',ma('SUBTRACT',v,ma('MULTIPLY',q,.16)),16),ma('MULTIPLY',z,97)),cx.inputs[0]);L.new(ma('MULTIPLY',z,31),cx.inputs[1]);L.new(cx.outputs[0],no.inputs['Vector']);no.inputs['Detail'].default_value=1;no.inputs['Scale'].default_value=1.0;ri=ma('LESS_THAN',ma('ADD',no.outputs[0],mr(q,.2,1,.32,.0)),.315);tr=N.new('ShaderNodeBsdfTransparent');ms=N.new('ShaderNodeMixShader');L.new(ri,ms.inputs[0]);L.new(b.outputs[0],ms.inputs[1]);L.new(tr.outputs[0],ms.inputs[2]);o=[x for x in N if x.type=='OUTPUT_MATERIAL'][0];L.new(ms.outputs[0],o.inputs[0]);return m
def federn3(par,P,D,N_,L_,W_,m,biege=.12,woelb=.18,form=.55,nl=9,nw=7,seed=1,spitz=0.):# Federn: Wurzel P, Richtung D, Oberseite N_, Länge, Breite
    P,D,N_=[np.asarray(x,float) for x in(P,D,N_)];k=len(P);rg=np.random.default_rng(seed);L_=np.broadcast_to(np.asarray(L_,float),k);W_=np.broadcast_to(np.asarray(W_,float),k);D=nm(D);N_=nm(N_-D*(N_*D).sum(1,keepdims=True));Q=np.cross(D,N_);t=np.linspace(0,1,nl);u=np.linspace(-1,1,nw);w=np.clip(t/.18,0,1)**.7*np.clip((1-t)/(1-form),0,1)**(.5 if not spitz else spitz);w=np.maximum(w,.05*(t<.9));B=np.broadcast_to(np.asarray(biege,float),k);T,U=np.meshgrid(t,u,indexing='ij');Wm=(w[:,None]*u[None]);X=P[:,None,None]+D[:,None,None]*(L_[:,None,None]*T)[...,None]+Q[:,None,None]*(W_[:,None,None]*Wm)[...,None]-N_[:,None,None]*(B[:,None,None]*L_[:,None,None]*T**2+woelb*W_[:,None,None]*Wm**2/np.maximum(w[:,None],.05)-0)[...,None]
    n=nl*nw;F=np.array([(i*nw+j,i*nw+j+1,(i+1)*nw+j+1,(i+1)*nw+j) for i in range(nl-1) for j in range(nw-1)]);FF=(np.arange(k)[:,None,None]*n+F[None]).reshape(-1,4);me=bpy.data.meshes.new('fd');me.vertices.add(k*n);me.vertices.foreach_set('co',X.astype('f').ravel());me.loops.add(FF.size);me.loops.foreach_set('vertex_index',FF.ravel().astype('i'));me.polygons.add(len(FF));me.polygons.foreach_set('loop_start',np.arange(0,FF.size,4).astype('i'));me.update(calc_edges=True);me.validate();z=rg.random(k);C=np.stack([np.broadcast_to((U+1)/2,(k,nl,nw)),np.broadcast_to(T,(k,nl,nw)),np.broadcast_to(z[:,None,None],(k,nl,nw)),np.ones((k,nl,nw))],-1);me.color_attributes.new('fuv','FLOAT_COLOR','POINT').data.foreach_set('color',C.astype('f').ravel());return fertig(me,m,0,1,True,par)
def gefieder(T_,groesse,zug,m,breit=.42,heb=.10,seed=2,g=None,ueber=.42,**k):# Körpergefieder, dachziegelartig
    P=T_.punkte(40000,lambda p:(groesse(p)>0)*1.,seed,g);L_=groesse(P);q=L_>0;P,L_=P[q],L_[q];K_=cKDTree(P);weg=np.zeros(len(P),bool);I=[]
    for i in range(len(P)):
        if weg[i]:continue
        I.append(i);weg[K_.query_ball_point(P[i],L_[i]*ueber*.62)]=True
    P,L_=P[I],L_[I];rg=np.random.default_rng(seed);N=T_.grad(P,g);d=np.asarray(zug(P),float);d=np.broadcast_to(d,P.shape);d=nm(d-N*(d*N).sum(1,keepdims=True)+rg.normal(0,.07,P.shape));d=nm(d+N*heb);return federn3(T_.r,P-N*.012,d,N,L_*rg.uniform(.85,1.12,len(P)),L_*breit*.5,m,.10,.25,nl=6,nw=5,seed=seed,**k)
