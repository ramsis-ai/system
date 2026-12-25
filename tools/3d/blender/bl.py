# Werkzeugkasten für die 3D-Entwürfe: Blender (bpy) + Cycles. Z ist oben, Kamera schaut aus (+x,-y,+z).
import bpy,math,random,ctypes,os,numpy as np
from mathutils import Vector as V,Matrix,Euler,Quaternion
HIER=os.path.dirname(os.path.abspath(__file__));pi=math.pi;sin,cos=math.sin,math.cos
rnd=random.Random(5)
def neu():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def lin(h):
    if not isinstance(h,str):return tuple(h)[:3]
    h=h.lstrip('#');return tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4)))
def mixc(a,b,t):a,b=lin(a),lin(b);return tuple(x+(y-x)*t for x,y in zip(a,b))
# ---------- Materialien ----------
def mat(c,me=0,ro=.6,bump=.0,bs=6,kante=.0,kc=None,dreck=.0,dc='#0a0c18',var=.12,coat=0,sub=0,verlauf=None,trans=0,ior=1.45,emi=None,es=0,aniso=0,sheen=0):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF']
    b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=ro
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.12
    if sub:b.inputs['Subsurface Weight'].default_value=sub;b.inputs['Subsurface Radius'].default_value=(.12,.05,.03)
    if trans:b.inputs['Transmission Weight'].default_value=trans;b.inputs['IOR'].default_value=ior
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if emi:b.inputs['Emission Color'].default_value=(*lin(emi),1);b.inputs['Emission Strength'].default_value=es
    def mix(typ,f,a,bb):
        q=N.new('ShaderNodeMix');q.data_type='RGBA';q.blend_type=typ;q.clamp_factor=True
        for i,v in((0,f),(6,a),(7,bb)):
            if hasattr(v,'node'):L.new(v,q.inputs[i])
            elif i==0:q.inputs[0].default_value=v
            else:q.inputs[i].default_value=(*lin(v),1)
        return q.outputs[2]
    def mr(v,a,bb,c0=0,d=1):
        q=N.new('ShaderNodeMapRange');L.new(v,q.inputs[0]);[setattr(q.inputs[i],'default_value',x) for i,x in((1,a),(2,bb),(3,c0),(4,d))];return q.outputs[0]
    at=N.new('ShaderNodeAttribute');at.attribute_name='col';tc=N.new('ShaderNodeTexCoord')
    ob=tc.outputs['Object'];no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=bs;no.inputs['Detail'].default_value=5;L.new(ob,no.inputs['Vector'])
    col=mix('MULTIPLY',1,c,at.outputs['Color'])
    if var:
        col=mix('MULTIPLY',1,col,mix('MIX',mr(no.outputs[0],.32,.68),(1-var*2,)*3,(1+var,)*3))
    geo=N.new('ShaderNodeNewGeometry')
    if verlauf:# (Farbe,z0,z1): unten einfärben
        sx=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sx.inputs[0]);col=mix('MIX',mr(sx.outputs[2],verlauf[1],verlauf[2],verlauf[3] if len(verlauf)>3 else .7,0),col,verlauf[0])
    if dreck:
        ao=N.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.22;ao.samples=4;col=mix('MIX',mr(ao.outputs['AO'],.25,.85,dreck,0),col,dc)
    if kante:col=mix('MIX',mr(geo.outputs['Pointiness'],.505,.58,0,kante),col,kc or '#ffffff')
    L.new(col,b.inputs['Base Color'])
    if bump:
        bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.05
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=bs*1.6;n2.inputs['Detail'].default_value=6;L.new(ob,n2.inputs['Vector']);L.new(n2.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
        if me<.5:L.new(mr(n2.outputs[0],.3,.7,ro-.12,ro+.12),b.inputs['Roughness'])
        else:L.new(mr(n2.outputs[0],.35,.65,ro*.75,ro*1.5),b.inputs['Roughness'])
    return m
def leucht(c,s=6,c2=None):
    m=bpy.data.materials.new('g');m.use_nodes=True;n=m.node_tree;n.nodes.clear();e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(c),1);e.inputs[1].default_value=s;o=n.nodes.new('ShaderNodeOutputMaterial')
    if c2:# innen heller
        lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.4;q=n.nodes.new('ShaderNodeMix');q.data_type='RGBA';n.links.new(lw.outputs['Facing'],q.inputs[0]);q.inputs[6].default_value=(*lin(c2),1);q.inputs[7].default_value=(*lin(c),1);n.links.new(q.outputs[2],e.inputs[0])
    n.links.new(e.outputs[0],o.inputs[0]);return m
# ---------- Netze ----------
class Netz:
    def __init__(s):s.v=[];s.f=[];s.c=[];s.n=0
    def add(s,v,f,c=(1,1,1),M=None):
        if M is not None:v=[M@V(p) for p in v]
        s.v+=[tuple(p) for p in v];s.f+=[tuple(i+s.n for i in q) for q in f];s.c+=[c]*len(v);s.n+=len(v);return s
    def box(s,c,d,M=None,col=(1,1,1),jit=0,tap=1):
        h=[x/2 for x in d];v=[]
        for z in(-1,1):
            for x,y in((-1,-1),(1,-1),(1,1),(-1,1)):
                t=tap if z>0 else 1;v.append(V((c[0]+x*h[0]*t+rnd.uniform(-jit,jit),c[1]+y*h[1]*t+rnd.uniform(-jit,jit),c[2]+z*h[2]+rnd.uniform(-jit,jit))))
        return s.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],col,M)
    def prisma(s,poly,z0,z1,tap=1,col=(1,1,1),M=None,ctr=(0,0)):
        n=len(poly);v=[(x,y,z0) for x,y in poly]+[(ctr[0]+(x-ctr[0])*tap,ctr[1]+(y-ctr[1])*tap,z1) for x,y in poly];return s.add(v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],col,M)
    def ob(s,m,bev=.03,seg=2,glatt=True,par=None,M=None,sub=0):
        me=bpy.data.meshes.new('n');me.from_pydata(s.v,[],s.f);me.update();a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array([(*c,1) for c in s.c],'f').ravel());return fertig(me,m,bev,seg,glatt,par,M,sub)
def fertig(me,m,bev=0,seg=2,glatt=True,par=None,M=None,sub=0):
    o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o);me.materials.append(m)
    if glatt:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='ANGLE';q.angle_limit=.5;q.harden_normals=True;q.use_clamp_overlap=True
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    if par:o.parent=par
    if M is not None:o.matrix_local=M
    return o
def leer(M=None,par=None):
    o=bpy.data.objects.new('e',None);bpy.context.scene.collection.objects.link(o);o.parent=par
    if M is not None:o.matrix_local=M
    return o
def T(x=0,y=0,z=0,rx=0,ry=0,rz=0,s=1):
    S=Matrix.Diagonal((*(s if hasattr(s,'__len__') else (s,s,s)),1));return Matrix.Translation((x,y,z))@Euler((rx,ry,rz)).to_matrix().to_4x4()@S
def ngon(n,r,rot=0,cx=0,cy=0):return[(cx+r*cos(rot+i*2*pi/n),cy+r*sin(rot+i*2*pi/n)) for i in range(n)]
def drehk(prof,m,n=48,bev=0,par=None,M=None,glatt=True,flach=False,deckel=True):# Drehkörper aus (r,z)
    v=[];f=[];k=len(prof)
    for i in range(n):
        a=i*2*pi/n
        for r,z in prof:v.append((r*cos(a),r*sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for q in range(k-1):f.append((i*k+q,j*k+q,j*k+q+1,i*k+q+1))
    if deckel and prof[0][0]>1e-4:f.append(tuple(i*k for i in range(n-1,-1,-1)))
    if deckel and prof[-1][0]>1e-4:f.append(tuple(i*k+k-1 for i in range(n)))
    q=Netz().add(v,f).ob(m,bev,2,glatt and not flach,par,M)
    w=q.modifiers.new('w','WELD');w.merge_threshold=1e-4
    if bev:q.modifiers.move(1,0)
    if glatt and not bev and not flach:q.data.set_sharp_from_angle(angle=.6)
    return q
def rohr(P,r,m,n=12,par=None,M=None,fein=6,kappe=True,flach=1):# Rohr entlang Punkten, r = Zahl oder Funktion(t) ; Catmull-Rom
    P=[V(p) for p in P];Q=[]
    if fein>1 and len(P)>2:
        E=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]
        for i in range(1,len(E)-2):
            for k in range(fein):
                t=k/fein;a,b,c,d=E[i-1:i+3];Q.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
        Q.append(P[-1])
    else:Q=P
    v=[];f=[];N=len(Q);up=V((0,0,1)) if abs((Q[1]-Q[0]).normalized().z)<.9 else V((0,1,0))
    for i,p in enumerate(Q):
        d=(Q[min(i+1,N-1)]-Q[max(i-1,0)]).normalized();x=up.cross(d).normalized();up=d.cross(x).normalized();R=r(i/(N-1)) if callable(r) else r
        for k in range(n):a=k*2*pi/n;v.append(p+(x*cos(a)+up*sin(a)*flach)*R)
    for i in range(N-1):
        for k in range(n):j=(k+1)%n;f.append((i*n+k,i*n+j,(i+1)*n+j,(i+1)*n+k))
    if kappe:f+= [tuple(range(n-1,-1,-1)),tuple((N-1)*n+k for k in range(n))]
    return Netz().add(v,f).ob(m,0,2,True,par,M)
def kugel(p,r,m,par=None,s=(1,1,1),n=24):
    k=n//2;return drehk([(max(1e-5,r*sin(pi*i/k)),-r*cos(pi*i/k)) for i in range(k+1)],m,n,0,par,T(*p)@Matrix.Diagonal((*s,1)))
def torus(R,r,m,par=None,M=None,n=64,k=12):
    v=[((R+r*cos(b))*cos(a),(R+r*cos(b))*sin(a),r*sin(b)) for a in(i*2*pi/n for i in range(n)) for b in(j*2*pi/k for j in range(k))]
    return Netz().add(v,[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)]).ob(m,0,2,True,par,M)
def kristall(p,r,h,m,par=None,rot=(0,0,0),n=6,oben=.35,bev=.012):
    v=[(0,0,0)]+[(r*cos(i*2*pi/n),r*sin(i*2*pi/n),h*oben) for i in range(n)]+[(0,0,h)];f=[(0,1+(i+1)%n,1+i) for i in range(n)]+[(1+i,1+(i+1)%n,n+1) for i in range(n)];o=Netz().add(v,f).ob(m,bev,1,False,par,T(*p,*rot));o.visible_diffuse=o.visible_glossy=('Emission' not in m.node_tree.nodes);return o
def platte2d(P,d,m,bev=.02,par=None,M=None,seg=2,tap=1):# Umriss (x,z) mit Tiefe d in y
    n=Netz();k=len(P);cx=sum(p[0] for p in P)/k;cz=sum(p[1] for p in P)/k
    v=[(cx+(x-cx)*tap,-d/2,cz+(z-cz)*tap) for x,z in P]+[(x,d/2,z) for x,z in P];ar=sum(P[i][0]*P[(i+1)%k][1]-P[(i+1)%k][0]*P[i][1] for i in range(k));F=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[((i+1)%k,i,k+i,k+(i+1)%k) for i in range(k)]
    if ar<0:F=[f[::-1] for f in F]
    n.add(v,F);return n.ob(m,bev,seg,True,par,M)
# ---------- Mauerwerk aus einzelnen Steinen ----------
def grau(v=.16):g=1+rnd.uniform(-v,v);w=rnd.uniform(-.04,.04);return(g*(1+w),g,g*(1-w))
def mauer(n,a,b,z0,h,d,rh=.24,bl=.42,luecke=.018,v=.16,jit=.012,oeffn=None,steil=0):# Steine von a nach b (xy), außen = rechts der Laufrichtung; n Netz
    a,b=V((*a,0)),V((*b,0));L=(b-a).length;x=(b-a)/L;out=V((x.y,-x.x,0));R=max(1,round(h/rh));H=h/R
    for r in range(R):
        s=-(bl*.5 if r%2 else 0)
        while s<L-.01:
            w=bl*rnd.uniform(.8,1.25);s0,s1=max(s,0),min(s+w,L);s+=w
            if L-s<bl*.35:s1=L;s=L
            if s1-s0<.07:continue
            zc=z0+(r+.5)*H;m=(s0+s1)/2
            if oeffn and oeffn(m,zc):continue
            p=a+x*m-out*(d/2+steil*(zc-z0)-rnd.uniform(0,.025));M=Matrix((x,-out,V((0,0,1)))).transposed().to_4x4();M.translation=p+V((0,0,zc));n.box((0,0,0),(s1-s0-luecke,d,H-luecke),M,grau(v),jit)
def turm(n,cx,cy,z0,h,r0,r1,rh=.24,bl=.36,d=.2,luecke=.02,v=.16,oeffn=None):# runder Turm aus Ringsteinen
    R=max(1,round(h/rh));H=h/R
    for r in range(R):
        ra=r0+(r1-r0)*r/R;rb=r0+(r1-r0)*(r+1)/R;k=max(6,round(2*pi*ra/bl));o=rnd.random()
        for i in range(k):
            a0=(i+o)*2*pi/k;a1=(i+1+o)*2*pi/k;g=luecke/ra/2;a0+=g;a1-=g;e=rnd.uniform(0,.03)
            if oeffn and oeffn((a0+a1)/2,z0+(r+.5)*H):continue
            v0=[]
            for z,q in((z0+r*H+luecke/2,ra),(z0+(r+1)*H-luecke/2,rb)):
                am=(a0+a1)/2
                v0+=[(cx+(q+e)*cos(a)*1,cy+(q+e)*sin(a),z) for a in(a0,am,a1)]+[(cx+(q-d)*cos(a),cy+(q-d)*sin(a),z) for a in(a1,am,a0)]
            n.add(v0,[(5,4,3,2,1,0),(6,7,8,9,10,11)]+[(i2,(i2+1)%6,6+(i2+1)%6,6+i2) for i2 in range(6)],grau(v))
def zinnen(n,P,z,b=.24,h=.26,d=.2,ab=.44,zu=True):# Zinnen entlang Polygon
    k=len(P)
    for i in range(k if zu else k-1):
        a,c=V((*P[i],0)),V((*P[(i+1)%k],0));L=(c-a).length;m=max(2,round(L/ab));w=math.atan2(c.y-a.y,c.x-a.x)
        for j in range(m if zu else m+1):
            p=a.lerp(c,j/m);n.box((0,0,h/2),(b,d,h),T(p.x,p.y,z,0,0,w if j else w),grau(.1),.008,.9)
def leiste(P,z,h,w,m,bev=.02,par=None,zu=True):# umlaufende Leiste auf Polygon (nach außen versetzt w)
    n=Netz();k=len(P);cx=sum(p[0] for p in P)/k;cy=sum(p[1] for p in P)/k;I=[];O=[]
    for i in range(k):
        a,b,c=V(P[i-1]),V(P[i]),V(P[(i+1)%k]);n1=V((b.y-a.y,a.x-b.x)).normalized();n2=V((c.y-b.y,b.x-c.x)).normalized();q=(n1+n2);q=q/max(.3,q.length_squared)*2;O.append(b+q*w/2);I.append(b-q*w/2)
    v=[(p.x,p.y,z) for p in O]+[(p.x,p.y,z+h) for p in O]+[(p.x,p.y,z+h) for p in I]+[(p.x,p.y,z) for p in I];f=[(a*k+i,a*k+(i+1)%k,((a+1)%4)*k+(i+1)%k,((a+1)%4)*k+i) for a in range(4) for i in range(k)];return n.add(v,f).ob(m,bev,2,True,par)
def lampen(P,z,m,r=.05,ab=.22,zu=True,par=None):
    k=len(P);L=[]
    for i in range(k if zu else k-1):
        a,b=V((*P[i],z)),V((*P[(i+1)%k],z));n=max(1,round((b-a).length/ab));L+=[a.lerp(b,j/n) for j in range(n)]
    return kugeln(L,r,m,par)
def kugeln(L,r,m,par=None,n=12):
    N=Netz();k=n//2;v0=[(sin(pi*i/k)*cos(2*pi*j/n),sin(pi*i/k)*sin(2*pi*j/n),-cos(pi*i/k)) for i in range(k+1) for j in range(n)];f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k) for j in range(n)]
    for p in L:
        q=p[3] if len(p)>3 else r;N.add([(p[0]+x*q,p[1]+y*q,p[2]+z*q) for x,y,z in v0],f)
    return N.ob(m,0,1,True,par)
# ---------- Entfernungsfelder ----------
_l=ctypes.CDLL(HIER+'/sdf.so')
class Feld:
    def __init__(s):s.q=[]
    def _a(s,t,op,k,mir,M,p):
        I=(M.inverted() if M is not None else Matrix.Identity(4));s.q.append([t,op,k,1. if mir else 0.]+[I[i][j] for i in range(3) for j in range(4)]+(list(p)+[0]*8)[:8]);return s
    def k(s,a,b,ra,rb,k=.12,op=0,mir=1,M=None):return s._a(0,op,k,mir,M,[*a,*b,ra,rb])
    def kette(s,P,k=.12,mir=1,op=0):
        for a,b in zip(P,P[1:]):s.k(a[:3],b[:3],a[3],b[3],k,op,mir)
        return s
    def e(s,c,r,rot=(0,0,0),k=.12,op=0,mir=1):return s._a(1,op,k,mir,T(*c,*rot),r)
    def b(s,c,d,rot=(0,0,0),r=.03,k=.05,op=0,mir=1):return s._a(2,op,k,mir,T(*c,*rot),[*(x/2 for x in d),r])
    def h(s,n,d,k=.02,mir=0,op=2):n=V(n).normalized();return s._a(3,op,k,mir,None,[*n,d])
    def arr(s):return np.array(s.q,np.float32)
    def gitter(s,lo,hi,h):
        A=s.arr();d=[int((b-a)/h)+1 for a,b in zip(lo,hi)];o=np.empty(d,np.float32);_l.grid(A.ctypes.data_as(ctypes.c_void_p),len(A),(ctypes.c_float*3)(*lo),ctypes.c_float(h),*d,o.ctypes.data_as(ctypes.c_void_p));return o
    def an(s,P):
        P=np.ascontiguousarray(P,np.float32);A=s.arr();o=np.empty(len(P),np.float32);_l.at(A.ctypes.data_as(ctypes.c_void_p),len(A),P.ctypes.data_as(ctypes.c_void_p),len(P),o.ctypes.data_as(ctypes.c_void_p));return o
    def netz(s,lo,hi,h,m,g=None,farbe=None,par=None,M=None,glatt=True):
        from skimage.measure import marching_cubes
        g=s.gitter(lo,hi,h) if g is None else g;v,f,_,_=marching_cubes(g,0,allow_degenerate=False);v=v*h+np.array(lo);return ausnetz(v,f,m,farbe,par,M,glatt)
def ausnetz(v,f,m,farbe=None,par=None,M=None,glatt=True):
    me=bpy.data.meshes.new('s');me.from_pydata(v.tolist() if len(v)<9 else v,[],f);me.update();c=np.ones((len(v),4),'f')
    if farbe is not None:c[:,:3]=farbe(v)
    a=me.color_attributes.new('col','FLOAT_COLOR','POINT');a.data.foreach_set('color',c.ravel());return fertig(me,m,0,2,glatt,par,M)
# ---------- Szene ----------
def wiese(r=11,frei=2.6,seed=3,farbe='#69a344',halme=9000,halm='#4f8f26',blueten=('#ffd84a','#ffffff','#ff8fb0')):
    rg=np.random.default_rng(seed);m=mat(farbe,0,.95,.35,2.2,var=.13);n=Netz();n.add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]);o=n.ob(m,0);o.visible_glossy=False
    gm=leucht(halm,.62)
    P=np.concatenate([c+rg.normal(0,.13,(9,2)) for c in rg.uniform(-r,r,(halme//9,2))]);P=P[np.hypot(P[:,0],P[:,1])>frei];N=len(P);a=pi/4+rg.uniform(-.5,.5,N);h=rg.uniform(.07,.17,N);d=np.c_[np.cos(a),np.sin(a),a*0]*.022;q=np.c_[P,a*0];l=np.c_[rg.uniform(-.07,.07,(N,2)),h]
    v=np.stack([q-d,q+d,q+l],1).reshape(-1,3);me=bpy.data.meshes.new('g');me.from_pydata(v,[],np.arange(3*N).reshape(-1,3));c=np.repeat(rg.uniform(.8,1.25,N),3);C=np.stack([c*np.tile([.8,.8,1.15],N)]*3+[c*0+1],1).astype('f');me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel());o=fertig(me,gm,0,1,False);o.visible_glossy=False;o.visible_shadow=False
    BL=[mat(q,0,.6,var=0) for q in blueten]
    for i in range(40):
        x,y=rg.uniform(-7,7,2)
        if math.hypot(x,y)<frei+.4:continue
        kugeln([(x+rg.uniform(-.16,.16),y+rg.uniform(-.16,.16),.1,rg.uniform(.025,.04)) for _ in range(5)],.03,BL[i%3])
def flammmat():
    m=leucht('#ff5a08',1.35);n=m.node_tree;e=n.nodes['Emission'];tc=n.nodes.new('ShaderNodeTexCoord');s=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['Generated'],s.inputs[0]);r=n.nodes.new('ShaderNodeValToRGB');n.links.new(s.outputs[2],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin('#ffd84a'),1);k[0].position=.1;k[1].color=(*lin('#e81c02'),1);k[1].position=.95;q=k.new(.5);q.color=(*lin('#ff7a0a'),1);lw=n.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;x=n.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';n.links.new(lw.outputs['Facing'],x.inputs[0]);n.links.new(r.outputs[0],x.inputs[6]);x.inputs[7].default_value=(1,.22,.03,1);n.links.new(x.outputs[2],e.inputs[0]);return m
def punktlicht(p,e,c,r=.15,par=None):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=lin(c);l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);bpy.context.scene.collection.objects.link(o);o.location=p;o.parent=par;return o
def szene(ziel=(0,0,2),breite=7.4,W=1080,H=1350,proben=96,himmel=.5,sonne=3.7,sr=(-.55,-.75,1.15),aus='x.png',richt=(10,-10,9.3),persp=None,rand=1.6,trans=False,bel=0,hc=('#9cc4ff','#fff3dc'),schein=1.0,fertigmach=None,tiefe=None):
    s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=proben;c.use_adaptive_sampling=True;c.adaptive_threshold=.02;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=6;c.transparent_max_bounces=12;c.sample_clamp_indirect=4;c.caustics_reflective=c.caustics_refractive=False;c.blur_glossy=.5
    s.render.resolution_x,s.render.resolution_y=W,H;s.render.film_transparent=trans;s.render.use_persistent_data=False;s.render.threads_mode='AUTO'
    cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);s.collection.objects.link(co);s.camera=co;z=V(ziel);d=V(richt).normalized();co.location=z+d*(persp[1] if persp else 40);co.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler();cd.clip_end=200
    if persp:cd.lens=persp[0]
    else:cd.type='ORTHO';cd.ortho_scale=breite*max(1,H/W)
    def sun(dv,e,col,a):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(col);l.angle=a;o=bpy.data.objects.new('s',l);s.collection.objects.link(o);o.rotation_euler=(-V(dv)).to_track_quat('-Z','Y').to_euler()
    sun(sr,sonne,'#fff0d4',.06)
    if rand:sun((-.5,1.3,.8),rand,'#a8c8ff',.2)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree;bg=n.nodes['Background'];bg.inputs[1].default_value=himmel;tc=n.nodes.new('ShaderNodeTexCoord');sx=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['Generated'],sx.inputs[0]);cr=n.nodes.new('ShaderNodeValToRGB');n.links.new(sx.outputs[2],cr.inputs[0]);cr.color_ramp.elements[0].color=(*lin(hc[1]),1);cr.color_ramp.elements[1].color=(*lin(hc[0]),1);n.links.new(cr.outputs[0],bg.inputs[0])
    v=s.view_settings;v.view_transform='Khronos PBR Neutral';v.exposure=bel;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if trans else 'RGB';s.render.filepath='/tmp/r.png'
    if tiefe:# Tiefenbild (Abstand entlang der Blickrichtung) für Feuer und Nebel
        m=bpy.data.materials.new('T');m.use_nodes=True;N,L=m.node_tree.nodes,m.node_tree.links;N.clear();g=N.new('ShaderNodeNewGeometry');q=N.new('ShaderNodeVectorMath');q.operation='SUBTRACT';L.new(g.outputs['Position'],q.inputs[0]);q.inputs[1].default_value=co.location;p=N.new('ShaderNodeVectorMath');p.operation='DOT_PRODUCT';L.new(q.outputs[0],p.inputs[0]);p.inputs[1].default_value=-d;e=N.new('ShaderNodeEmission');L.new(p.outputs['Value'],e.inputs[1]);o_=N.new('ShaderNodeOutputMaterial');L.new(e.outputs[0],o_.inputs[0]);vl=s.view_layers[0];vl.material_override=m;alt=(c.samples,c.use_denoising,c.use_adaptive_sampling,c.pixel_filter_type,c.filter_width,s.render.film_transparent);c.samples=1;c.use_denoising=False;c.use_adaptive_sampling=False;c.pixel_filter_type='BOX';c.filter_width=.01;s.render.film_transparent=True
        aus_=[x for x in s.objects if x.is_shadow_catcher];[setattr(x,'is_shadow_catcher',False) for x in aus_];i=s.render.image_settings;i.file_format='OPEN_EXR';i.color_depth='32';i.color_mode='RGBA';s.render.filepath=aus+'.exr';bpy.ops.render.render(write_still=True);b=bpy.data.images.load(aus+'.exr' if aus[0]=='/' else os.path.join(os.getcwd(),aus+'.exr'));b.colorspace_settings.name='Non-Color';A=np.empty(W*H*4,np.float32);b.pixels.foreach_get(A);A=A.reshape(H,W,4)[::-1];np.save(tiefe,np.where(A[...,3]>.5,A[...,0],1e3).astype(np.float32));os.remove(aus+'.exr')
        [setattr(x,'is_shadow_catcher',True) for x in aus_];vl.material_override=None;c.samples,c.use_denoising,c.use_adaptive_sampling,c.pixel_filter_type,c.filter_width,s.render.film_transparent=alt;i.file_format='PNG';i.color_depth='8';i.color_mode='RGBA' if trans else 'RGB'
    bpy.ops.render.render();im=bpy.data.images['Render Result'];im.save_render(aus+'.a.png');v.view_transform='Standard';v.exposure=bel-2.6;im.save_render(aus+'.b.png')
    import cv2
    a=cv2.imread(aus+'.a.png',-1);b=cv2.imread(aus+'.b.png',-1)
    g=b[...,:3].astype('f');k=W/1080;o=a[...,:3].astype('f')
    kl=cv2.resize(np.clip(g-105,0,255)*2.4,(W//4,H//4),interpolation=cv2.INTER_AREA)
    gl=sum(cv2.GaussianBlur(kl,(0,0),r*k/4)*q for r,q in((6,.5),(20,.55),(60,.6)))*schein;gl=cv2.resize(gl,(W,H));o0=o.copy();o=255-(255-o)*(1-np.clip(gl,0,255)/255);x=np.clip(o/255,0,1);x=x+(x*x*(3-2*x)-x)*.35;lu=x@np.array([.114,.587,.299]);o=(lu[...,None]+(x-lu[...,None])*1.08)*255;o=np.clip(o,0,255).astype('uint8')
    if trans:
        A=np.clip((a[...,3:].astype('f')/255-.05)/.93,0,1);yy,xx=np.mgrid[0:H,0:W];e_=np.minimum(np.minimum(xx/W,1-xx/W),np.minimum(yy/H,1-yy/H));A=A*np.clip(e_/.05,0,1)[...,None];G_=np.clip(gl,0,255);l=G_.max(2,keepdims=True)/255;P=(255-(255-o0*A)*(1-G_/255));A2=1-(1-A)*(1-l);o=np.clip(P/np.maximum(A2,1e-3),0,255);x=o/255;x=x+(x*x*(3-2*x)-x)*.35*A;lu=x@np.array([.114,.587,.299]);o=np.clip((lu[...,None]+(x-lu[...,None])*1.08)*255,0,255);o=np.dstack([o,A2*255]).astype('uint8')
    cv2.imwrite(aus,o);os.remove(aus+'.a.png');os.remove(aus+'.b.png')
