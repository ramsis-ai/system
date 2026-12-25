# Dritte Fassung der Tiere: Anatomie mit Muskeln, echtes Fell aus Haaren, Schuppenhaut, Studiolicht. Blickrichtung -y.
from figA import *
from studio import *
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
def auge3(T_,M,p,r_,iris,rand,es,gaze=(0,-1,0),schlitz=False):# Auge mit Lidern sitzt im Achsenkreuz M
    c=M@V(p);G=(M.to_3x3()@V(gaze)).normalized();o=kugel(tuple(c),r_,augenmat(iris,rand,tuple(G),es,.965 if not schlitz else .985,.80),T_.r,n=32);return c
def zaehne(par,L_,m):# (Fuß, Spitze, Dicke)
    [horn_(tuple(a),tuple(V(a).lerp(V(b),.55)+V((0,-.015,0))),tuple(b),q,par,m) for a,b,q in L_]
def kette3(par,P,m,gl=.055,d=.016):import tiere4;tiere4.kette_(par,P,m,gl,d)
def buehne(akz='#5a90ff',warm='#ffe2c0',z=(0,0,1.8),k=1.0,kalt='#7aa0ff',gross=1.0):
    g=gross;flaeche((6.5*g,-7*g,7.5*g),z,4*g,5*g,1500*k*g*g,warm);flaeche((-4*g,-7.5*g,3*g),z,2*g,5*g,420*k*g*g,kalt);flaeche((-6*g,3.5*g,5*g),z,1.4*g,6*g,1100*k*g*g,akz);flaeche((4*g,6.5*g,5.5*g),z,1.4*g,6*g,1100*k*g*g,akz);flaeche((3*g,-8*g,-.2),z,6*g,1.2*g,150*k*g*g,'#8090b0')
    Netz().add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]).ob(mat('#17171d',0,.92,.6,2.2,.3,'#5a6488',.3),0)
def foto(aus,ziel,br,PR=16,W=900,H=None,richt=(9,-10,2.6),linse=70,grund=(.36,.24,.12),bel=0,schein=.45):# Bild mit Studiohintergrund
    import cv2
    H=H or W;ab=br*linse/36;szene(ziel,br,W,H,PR,aus=aus,richt=richt,persp=(linse,ab),himmel=.12,sonne=.12,sr=(.3,-1,1.0),hc=('#2a3458','#5a5a70'),rand=.15,schein=schein,tiefe=aus+'.npy',bel=bel)
    g=cv2.imread(aus);T=np.load(aus+'.npy');yy,xx=np.mgrid[0:H,0:W];x=g.astype(np.float32)/255;r=np.hypot((xx-W*.5)/(W*.62),(yy-H*.42)/(H*.55));gr=np.clip(1-r,0,1)[...,None]**1.4*np.array(grund,np.float32);A=np.where(T>900,1,np.clip((T-(ab+br*.55))/(br*1.6),0,1)).astype(np.float32);A=cv2.GaussianBlur(A,(0,0),.8)[...,None];cv2.imwrite(aus,np.clip((1-(1-x)*(1-gr*A))*255,0,255).astype(np.uint8))
