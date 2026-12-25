# Schattenjäger neu: Körper aus mensch.py, Rüstung und Stoff darüber. Gemeinsames Gerüst für beide Richtungen.
import sys,math;from kit import *;import mensch as MH;from scipy.spatial import cKDTree;from scipy.ndimage import gaussian_filter,map_coordinates
R_='macrodetails/'
A_REG={R_+'caucasian-male-young':1,R_+'universal-male-young-maxmuscle-averageweight':.75,R_+'universal-male-young-averagemuscle-averageweight':.25,R_+'proportions/male-young-maxmuscle-averageweight-idealproportions':.8,R_+'height/male-young-maxmuscle-averageweight-maxheight':.25,'chin/chin-width-incr':.35,'chin/chin-prominent-incr':.3,'eyebrows/eyebrows-trans-down':.35,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5,'cheek/l-cheek-inner-decr':.4,'cheek/r-cheek-inner-decr':.4,'torso/torso-vshape-incr':.4,'nose/nose-hump-incr':.25,'forehead/forehead-temple-decr':.2,'head/head-scale-depth-incr':.25,'head/head-scale-horiz-incr':.3,'head/head-scale-vert-incr':.3,'neck/neck-scale-horiz-incr':.4}
B_REG={R_+'caucasian-male-young':.45,R_+'asian-male-young':.55,R_+'universal-male-young-averagemuscle-minweight':.45,R_+'universal-male-young-maxmuscle-minweight':.55,R_+'proportions/male-young-averagemuscle-averageweight-idealproportions':1,R_+'height/male-young-averagemuscle-averageweight-maxheight':.35,'chin/chin-triangle':.8,'chin/chin-width-decr':.3,'eyes/l-eye-scale-incr':.55,'eyes/r-eye-scale-incr':.55,'eyes/l-eye-corner2-up':.5,'eyes/r-eye-corner2-up':.5,'nose/nose-scale-horiz-decr':.5,'nose/nose-scale-vert-decr':.2,'nose/nose-point-width-decr':.5,'mouth/mouth-scale-horiz-decr':.3,'cheek/l-cheek-volume-decr':.5,'cheek/r-cheek-volume-decr':.5,'eyebrows/eyebrows-angle-down':.4,'torso/torso-vshape-incr':.3,'neck/neck-scale-horiz-decr':.3}
C_REG={R_+'caucasian-male-young':.75,R_+'asian-male-young':.25,R_+'universal-male-young-averagemuscle-averageweight':.35,R_+'universal-male-young-maxmuscle-averageweight':.65,R_+'proportions/male-young-maxmuscle-averageweight-idealproportions':.9,R_+'height/male-young-maxmuscle-averageweight-maxheight':.35,'chin/chin-prominent-incr':.25,'chin/chin-triangle':.35,'chin/chin-width-incr':.1,'eyes/l-eye-scale-incr':.2,'eyes/r-eye-scale-incr':.2,'nose/nose-scale-horiz-decr':.25,'nose/nose-point-width-decr':.3,'nose/nose-hump-incr':.15,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5,'cheek/l-cheek-inner-decr':.6,'cheek/r-cheek-inner-decr':.6,'cheek/l-cheek-volume-decr':.4,'cheek/r-cheek-volume-decr':.4,'eyebrows/eyebrows-angle-down':.3,'eyebrows/eyebrows-trans-down':.35,'torso/torso-vshape-incr':.4,'head/head-scale-depth-incr':.2,'head/head-scale-horiz-incr':.15,'head/head-scale-vert-incr':.2}
def faust(s,c=(62,88,60),dm=(18,25)):
    q={f'finger{i}-{j}.{s}':('beuge',c[j-1]+(i-2)*3) for i in range(2,6) for j in(1,2,3)};q.update({f'finger1-{j}.{s}':('beuge',d) for j,d in zip((2,3),dm)});return q
locker=lambda s:faust(s,(22,32,20),(6,10))
def haut(ton,lippe,rot_='#b0483a'):
    m=mat(ton,0,.42,.05,42,0,None,0,var=.05,sub=.12);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];b.inputs['Subsurface Radius'].default_value=(.06,.02,.01);alt=b.inputs['Base Color'].links[0].from_socket;uv=N.new('ShaderNodeUVMap')
    def tex(f):t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(MH.HM+'textures/'+f+'.jpg');t.image.colorspace_settings.name='Non-Color';L.new(uv.outputs[0],t.inputs[0]);return t.outputs[0]
    def mx(f,a,c,k):
        g=N.new('ShaderNodeMath');g.operation='MULTIPLY';L.new(f,g.inputs[0]);g.inputs[1].default_value=k;q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(g.outputs[0],q.inputs[0]);L.new(a,q.inputs[6]);q.inputs[7].default_value=(*lin(c),1);return q.outputs[2]
    c=mx(tex('mpfb_lips'),alt,lippe,.75);c=mx(tex('mpfb_eyelids'),c,rot_,.18);c=mx(tex('mpfb_ears'),c,rot_,.2);L.new(c,b.inputs['Base Color'])
    # Poren
    v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=95;tc=N.new('ShaderNodeTexCoord');L.new(tc.outputs['Object'],v.inputs['Vector']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.006;L.new(v.outputs['Distance'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);return m
def augenmat(iris,rand,gaze,es=0,pup=.984,ir=.875):# Auge: Pupille, Iris, Weiß nach Winkel zur Blickrichtung
    m=bpy.data.materials.new('auge');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=1;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeVectorMath');no.operation='NORMALIZE';L.new(tc.outputs['Object'],no.inputs[0]);d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L.new(no.outputs[0],d.inputs[0]);d.inputs[1].default_value=tuple(gaze);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='LINEAR';mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=min(.85,ir-.03);mr.inputs[2].default_value=1;L.new(d.outputs['Value'],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);u0=min(.85,ir-.03);k=lambda x:(x-u0)/(1-u0)
    E=r.color_ramp.elements;E[0].position=0;E[0].color=(*lin('#c9bdb4'),1);E[1].position=1;E[1].color=(.002,.002,.003,1)
    for p,c in((max(.01,k(ir)-.05),'#cfc4bc'),(k(ir)+.04,rand),(k(ir)+.2,iris),(k(pup)-.06,mixc(iris,rand,.4)),(k(pup)+.01,'#010102')):e=E.new(max(.001,min(.999,p)));e.color=(*lin(c),1)
    L.new(r.outputs[0],b.inputs['Base Color'])
    if es:
        q=N.new('ShaderNodeValToRGB');L.new(mr.outputs[0],q.inputs[0]);F=q.color_ramp.elements;F[0].position=k(ir)+.02;F[0].color=(0,0,0,1);F[1].position=k(ir)+.18;F[1].color=(1,1,1,1);e=F.new(k(pup)-.03);e.color=(1,1,1,1);e=F.new(k(pup)+.03);e.color=(.05,.05,.05,1);b.inputs['Emission Color'].default_value=(*lin(iris),1);g=N.new('ShaderNodeMath');g.operation='MULTIPLY';L.new(q.outputs[0],g.inputs[0]);g.inputs[1].default_value=es;L.new(g.outputs[0],b.inputs['Emission Strength'])
    return m
def haarmat(c,ro=.32,rr=.35,mel=None):
    m=bpy.data.materials.new('haar');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;N.clear();b=N.new('ShaderNodeBsdfHairPrincipled');b.parametrization='COLOR';b.inputs['Color'].default_value=(*lin(c),1);b.inputs['Roughness'].default_value=ro;b.inputs['Radial Roughness'].default_value=rr
    for k in('Random Roughness','Random Color'):
        if k in b.inputs:b.inputs[k].default_value=.3
    o=N.new('ShaderNodeOutputMaterial');L.new(b.outputs[0],o.inputs[0]);return m
def straehnen(P,r0,m,spitz=.15):# Haare: P (Anzahl, Punkte, 3)
    n,k=P.shape[:2];c=bpy.data.hair_curves.new('h');c.add_curves([k]*n);c.attributes['position'].data.foreach_set('vector',np.ascontiguousarray(P,np.float32).ravel());a=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT');t=np.linspace(0,1,k);r=(r0 if np.ndim(r0) else np.full(n,r0))[:,None]*(1-(1-spitz)*t**2.2)[None];a.data.foreach_set('value',np.ascontiguousarray(r,np.float32).ravel());o=bpy.data.objects.new('h',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m);return o
nm=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
class Figur:
    def __init__(s,reg,ha,hm,h=.02,fertigk=None):
        s.reg=reg;s.m=M_=MH.Mensch(reg,ha);v,f,uv,I=M_.teil('body');s.I=I;me=bpy.data.meshes.new('koerper');me.from_pydata(v.tolist(),[],f);me.update();me.uv_layers.new().data.foreach_set('uv',uv.astype('f').ravel());me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',np.ones(len(v)*4,'f'));s.koerper=fertig(me,hm,0,2,True,None,None,2)
        dg=bpy.context.evaluated_depsgraph_get();e=s.koerper.evaluated_get(dg).to_mesh();n=len(e.vertices);P=np.empty(n*3,'f');N=np.empty(n*3,'f');e.vertices.foreach_get('co',P);e.vertices.foreach_get('normal',N);s.P,s.N=P.reshape(-1,3).astype(float),N.reshape(-1,3).astype(float);s.K=cKDTree(s.P)
        s.h=h;s.lo=np.floor(s.P.min(0)/h)*h-.32;s.hi=s.P.max(0)+.32;g=[np.arange(int((b-a)/h)+1)*h+a for a,b in zip(s.lo,s.hi)];s.X=np.stack(np.meshgrid(*g,indexing='ij'),-1);s.g=s.gitt();s.gs=gaussian_filter(s.g,3.2);s.gg=gaussian_filter(s.g,1.4);s.r=leer()
    def gitt(s):# erst grob, genau nur nahe der Haut
        X=s.X;q=4;C=X[::q,::q,::q];K0=cKDTree(s.P[::9]);d,i=K0.query(C.reshape(-1,3),workers=-1);sg=np.sign(((C.reshape(-1,3)-s.P[::9][i])*s.N[::9][i]).sum(1));c=(d*sg).reshape(C.shape[:3]).astype(np.float32);I=[np.arange(n)/q for n in X.shape[:3]];from scipy.ndimage import map_coordinates as mc
        g=mc(c,np.stack(np.meshgrid(*I,indexing='ij')),order=1,mode='nearest');nah=np.abs(g)<.2;g[nah]=s.ab(X[nah]);return g
    def ab(s,X):# Abstand mit Vorzeichen zur Haut
        d,i=s.K.query(X,k=4,workers=-1);w=1/(d+1e-3)**2;w/=w.sum(1,keepdims=True);p=((X[:,None]-s.P[i])*s.N[i]).sum(-1);q=(p*w).sum(1);return np.where(d[:,0]>.09,np.sign(q)*d[:,0],q).astype(np.float32)
    def an(s,X,g=None):return map_coordinates(s.g if g is None else g,((np.asarray(X,float).reshape(-1,3)-s.lo)/s.h).T,order=1,mode='nearest')
    def auf(s,P,l,g=None):# Punkte auf Höhe l über die Haut legen
        P=np.array(P,float).reshape(-1,3);e=s.h
        for _ in range(8):d=s.an(P,g);G=nm(np.stack([s.an(P+np.eye(3)[i]*e,g)-s.an(P-np.eye(3)[i]*e,g) for i in range(3)],1));P=P-G*(d-l)[:,None]
        return P
    def feld(s,F):return F.gitter(tuple(s.lo),tuple(s.lo+(np.array(s.g.shape)-1+.25)*s.h),s.h)
    def netz(s,g,m,farbe=None):
        if g.min()>=0:import traceback;print('leer',[x.lineno for x in traceback.extract_stack()[-4:]],flush=True);return None
        w=g<.03;q=[np.nonzero(w.any(axis=ax))[0] for ax in((1,2),(0,2),(0,1))]
        if not len(q[0]):return None
        a=np.maximum(np.array([x[0] for x in q])-2,0);b=np.minimum(np.array([x[-1] for x in q])+3,g.shape);return Feld().netz(tuple(s.lo+a*s.h),None,s.h,m,np.pad(g[a[0]:b[0],a[1]:b[1],a[2]:b[2]],0),farbe,par=s.r)
    def platte(s,F,d,m,kk=None,kd=.013,g=None,dick=.06,kh=.014):# Platte: Haut + d, im Ausschnitt F (Feld oder Gitter), Kante kk
        G=s.gs if g is None else g;f=F if isinstance(F,np.ndarray) else s.feld(F);s.netz(np.maximum(np.maximum(G-d,f),-(G-d+dick)),m)
        if kk:s.netz(np.maximum(np.maximum(G-d-kh,np.abs(f+kd)-kd),-(G-d+dick*.6)),kk)
        return f
    def box(s,c,d,rot_=(0,0,0),r=.04):F=Feld();F.b(c,d,rot_,r,0,0,0);return F
    def glied(s,a,b,t0,t1,w=.6,r=.03):# Quader um einen Gliedabschnitt
        a,b=V(a),V(b);p,q=a.lerp(b,t0),a.lerp(b,t1);F=Feld();F._a(2,0,0,False,Matrix.Translation((p+q)/2)@(b-a).to_track_quat('Z','Y').to_matrix().to_4x4(),[w/2,w/2,(q-p).length/2,r]);return F
    def linie(s,P,l,w,m,fl=.6,g=None,fein=3):return rohr([tuple(p) for p in s.auf(P,l,s.gs if g is None else g)],w,m,7,s.r,None,fein,fl)
    def ruhe(s,p):# Punkt der Ruhelage am Kopf -> Welt
        A=s.m.M['head'];return s.m.f((A[:3,:3]@np.asarray(p,float).reshape(-1,3).T).T+A[:3,3])
    def kdir(s,d):return (s.m.M['head'][:3,:3]@np.asarray(d,float).reshape(-1,3).T).T
    def augen(s,iris,rand,es=0,gaze=(0,-1,0)):
        for sd in'LR':
            I=np.unique([e[0] for f in s.m.F[f'helper-{sd.lower()}-eye'] for e in f]);p=s.m.v[I];c=(p.min(0)+p.max(0))/2;c=s.m.kopf['eye.'+sd] if 0 else c;r=np.linalg.norm(p-c,axis=1).max()*.985;G=nm(s.kdir(gaze))[0];kugel(tuple(c),r,augenmat(iris,rand,G,es),s.r,n=40);s.auge=getattr(s,'auge',{});s.auge[sd]=(c,r)
    def wurzeln(s,maske,n,seed=1):# Haarwurzeln auf der Haut, maske(Ruhepunkte)->Dichte 0..1 ; Rückgabe Ruhepunkte und -normalen
        ru=s.m.ruhe;rg=np.random.default_rng(seed);F=[[e[0] for e in f] for f in s.m.F['body']];F=np.array([f for f in F if len(f)==4]);c=ru[F].mean(1);F=F[(c[:,2]>s.ae[2]-1.9)&(abs(c[:,0])<1.3)];a=ru[F];A=np.linalg.norm(np.cross(a[:,2]-a[:,0],a[:,3]-a[:,1]),axis=1)*np.clip(maske(a.mean(1))+.15,0,1);i=rg.choice(len(F),n*3,p=A/A.sum());u,v=rg.random((2,n*3,1));q=a[i];p=(q[:,0]*(1-u)+q[:,1]*u)*(1-v)+(q[:,3]*(1-u)+q[:,2]*u)*v;N=nm(np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]));k=rg.random(n*3)<maske(p);return p[k][:n],N[k][:n]
def tuchwurf(o,pin,koll,bilder=45,masse=.35,wind=None,steif=12,biege=.6,druck=0,qual=7,schrumpf=0,dichte=.03):# Stoff mit Schwerkraft fallen lassen: pin = Punktnummern fest
    s=bpy.context.scene
    for k in koll:
        if not any(x.type=='COLLISION' for x in k.modifiers):q=k.modifiers.new('k','COLLISION');k.collision.thickness_outer=dichte;k.collision.cloth_friction=8
    vg=o.vertex_groups.new(name='pin');[vg.add([int(i)],float(w),'REPLACE') for i,w in (pin.items() if isinstance(pin,dict) else ((i,1) for i in pin))]
    c=o.modifiers.new('c','CLOTH');e=c.settings;e.quality=qual;e.mass=masse;e.vertex_group_mass='pin';e.tension_stiffness=e.compression_stiffness=steif;e.shear_stiffness=steif*.5;e.bending_stiffness=biege;e.air_damping=1.2;e.shrink_min=schrumpf;c.collision_settings.distance_min=dichte*.7;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.02;c.collision_settings.collision_quality=3
    if wind:bpy.ops.object.effector_add(type='WIND',location=wind[1]);w=bpy.context.object;w.rotation_euler=V(wind[2]).to_track_quat('Z','Y').to_euler();w.field.strength=wind[0];w.field.noise=wind[3] if len(wind)>3 else 1
    s.frame_start=1;s.frame_end=bilder;c.point_cache.frame_start=1;c.point_cache.frame_end=bilder
    for f in range(1,bilder+1):s.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    if wind:bpy.data.objects.remove(w)
    return o
def bahn(P,m,dicke=.022,sub=1):# Stoffbahn aus Punktgitter P (Zeilen, Spalten, 3)
    a,b=P.shape[:2];me=bpy.data.meshes.new('b');me.from_pydata(P.reshape(-1,3).tolist(),[],[(i*b+j,i*b+j+1,(i+1)*b+j+1,(i+1)*b+j) for i in range(a-1) for j in range(b-1)]);me.update();me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',np.ones(a*b*4,'f'));return fertig(me,m,0,2,True)
def verdicken(o,d=.025,sub=1,m2=None):
    q=o.modifiers.new('d','SOLIDIFY');q.thickness=d;q.offset=0
    if m2:o.data.materials.append(m2);q.material_offset=1;q.use_rim=True
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub
    return o
