# Greif und Begleiter in Ruhe-Bewegung (atmen, blinzeln, Kopf, Schweif, Flügel): python regung.py greif|kater|eule|welpe|drache <Bilder> <Proben> <Breite> [Einzelbild ...]
# Ausgabe gang_frei/<tier>_stand_000.png (endlos, freigestellt mit Schatten). Muster wie gang.py: Tier einmal bauen, Knochen verteilen, Punkte bewegen.
import sys,os,time;_a=list(sys.argv);import tiere3;from tiere3 import *
tier=_a[1];NF,PR,W=map(int,_a[2:5]);NUR=[int(x) for x in _a[5:]];os.makedirs('gang_frei',exist_ok=True);T2=2*pi;A=lambda *p:np.array(p,float)
kw=dict(greif=greif,kater=kater,eule=eule,welpe=welpe,drache=drache,glut=glutdrache,frost=frostdrache)[tier]();GR=('greif','glut','frost');DR=('glut','frost')
dg=bpy.context.evaluated_depsgraph_get();TEILE=[];alt=list(bpy.data.objects)
for o in alt:
    if o.type!='MESH':continue
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg);n=len(me.vertices)
    if not n:continue
    co=np.empty(n*3,'f');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co.ravel());lo,hi=co.min(0),co.max(0);g=me.attributes.new('gen','FLOAT_VECTOR','POINT');g.data.foreach_set('vector',((co-lo)/np.maximum(hi-lo,1e-6)).astype('f').ravel())
    M=np.array(o.matrix_world);w=co@M[:3,:3].T+M[:3,3];q=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(q);q.visible_diffuse=o.visible_diffuse;q.visible_glossy=o.visible_glossy;q.visible_shadow=o.visible_shadow;TEILE.append([q,w,me.materials[0] if me.materials else None,A(*o['auge']) if 'auge' in o else None])
for o in alt:bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if not m.node_tree:continue
    for nd in[x for x in m.node_tree.nodes if x.type=='TEX_COORD']:
        for aus,nm in(('Object','rest'),('Generated','gen')):
            L_=list(nd.outputs[aus].links)
            if L_:at=m.node_tree.nodes.new('ShaderNodeAttribute');at.attribute_name=nm;[m.node_tree.links.new(at.outputs['Vector'],l.to_socket) for l in L_]
z0=.62
FL_={'kater':[(.1,1.0,.35),(.75,1.15,.22),(1.12,.55,.2),(1.08,-.1,.22),(.95,-.5,.42),(.95,-.55,1.1)],'welpe':[(-.1,.95,.5),(-.5,1.25,.75),(-.95,1.15,1.2),(-1.1,.95,1.95)],'drache':[(0,.75,.35),(-.45,1.3,.25),(-1.05,1.2,.2),(-1.35,.6,.22),(-1.3,.0,.7)],'greif':[(0,1.65,2.0),(0,2.05,2.05),(.1,2.45,1.75),(.15,2.85,1.6),(.12,3.15,1.95),(.05,3.2,2.6)],'eule':[],**{q:[(0,1.45,1.8),(0,2.15,1.35),(.2,2.9,.9),(.65,3.55,.6),(1.5,4.2,.75)] for q in DR}}[tier];SW=[A(*p) for p in FL_]
KN=dict(kater=[('rumpf',(0,.42,.55),(0,-.05,1.5),.62),('kopf',(0,-.32,2.15),(0,-.36,2.75),.72),('fest',(.23,-.7,.08),(.23,-.5,.9),.2),('fest',(-.23,-.7,.08),(-.23,-.5,.9),.2),('fest',(.56,-.4,.08),(.5,.4,.3),.24),('fest',(-.56,-.4,.08),(-.5,.4,.3),.24)],
 welpe=[('rumpf',(0,.42,.6),(0,-.1,1.5),.6),('kopf',(0,-.35,2.15),(0,-.5,2.75),.72),('kopf',(0,-.7,2.1),(0,-1.4,2.12),.35),('fest',(.27,-.7,.08),(.27,-.5,.95),.22),('fest',(-.27,-.7,.08),(-.27,-.5,.95),.22),('fest',(.58,-.35,.08),(.5,.4,.3),.24),('fest',(-.58,-.35,.08),(-.5,.4,.3),.24)],
 eule=[('rumpf',(0,.05,z0+.5),(0,.05,z0+1.35),.72),('kopf',(0,-.05,z0+2.0),(0,-.02,z0+2.8),.8),('fest',(-1,0,.1),(1,0,.1),.5),('fest',(-.35,-.5,z0),(.35,-.5,z0),.16)]+[(f'fl{int(k>0)}',(k*.85,-.3,z0+1.5),(k*.82,.45,z0+.4),.22) for k in(-1,1)],
 drache=[('rumpf',(0,.32,.7),(0,-.05,1.5),.62),('kopf',(0,-.33,2.35),(0,-.4,2.85),.72),('kopf',(0,-.8,2.33),(0,-1.9,2.4),.36),('fest',(.52,-.6,.1),(.48,.2,.3),.26),('fest',(-.52,-.6,.1),(-.48,.2,.3),.26)]+[(f'arm{int(k>0)}',(k*.36,-.28,1.48),(k*.46,-.85,1.15),.14) for k in(-1,1)]+[q for k in(-1,1) for q in((f'fa{int(k>0)}',(k*.42,.4,1.85),(k*.85,.75,2.45),.14),(f'fb{int(k>0)}',(k*.85,.75,2.45),(k*1.15,.62,3.1),.22),(f'fb{int(k>0)}',(k*1.2,.8,3.0),(k*1.7,1.05,2.8),.5))],
 greif=[('rumpf',(0,1.25,1.85),(0,.2,1.9),.55),('brust',(0,.2,1.9),(0,-.9,1.95),.6),('kopf',(0,-1.3,2.85),(0,-1.75,3.35),.42),('kopf',(0,-1.75,3.35),(0,-2.6,3.1),.25)]+[('fest',(k*.46,y,.05),(k*.45,y2,1.3),.2) for k,y,y2 in((1,-1.55,-1.1),(-1,-.45,-.65),(1,.7,1.0),(-1,1.5,1.2))]+[q for k in(-1,1) for q in((f'fa{int(k>0)}',(k*.42,-.55,2.4),(k*.95,-.05,3.25),.2),(f'fa{int(k>0)}',(k*.55,.3,2.6),(k*1.0,.9,3.1),.35),(f'fb{int(k>0)}',(k*.95,-.05,3.25),(k*1.3,-.62,4.25),.22),(f'fb{int(k>0)}',(k*1.1,.5,3.7),(k*1.35,.8,4.4),.5),(f'fc{int(k>0)}',(k*1.3,-.62,4.25),(k*1.5,.6,6.2),.4))],**{z:[('rumpf',(0,1.1,1.9),(0,.1,1.95),.72),('brust',(0,.1,1.95),(0,-.95,2.05),.78),('hals',(0,-1.35,2.75),(0,-1.75,3.45),.4),('kopf',(0,-1.9,3.85),(0,-2.3,4.4),.45),('kopf',(0,-2.3,4.25),(0,-3.8,3.9),.4),('kopf',(.3,-1.7,4.7),(.4,-1.0,5.1),.2),('kopf',(-.3,-1.7,4.7),(-.4,-1.0,5.1),.2)]+[('fest',(k*.7,y,.05),(k*.68,y2,1.25),.27) for k,y,y2 in((1,-1.6,-1.2),(-1,-.6,-.7),(1,.65,.7),(-1,1.45,1.1))]+[q for k in(-1,1) for q in((f'fa{int(k>0)}',(k*.55,-.4,2.6),(k*1.35,.1,3.45),.24),(f'fa{int(k>0)}',(k*.75,.9,2.55),(k*1.25,1.2,3.0),.3),(f'fb{int(k>0)}',(k*1.35,.1,3.45),(k*1.75,-.55,4.75),.24),(f'fb{int(k>0)}',(k*1.5,.8,3.7),(k*2.3,2.0,3.6),.55),(f'fc{int(k>0)}',(k*1.8,-.4,4.85),(k*2.0,.3,6.6),.4),(f'fc{int(k>0)}',(k*1.9,0,4.9),(k*3.1,1.8,5.3),.6))] for z in DR})[tier]
OH=dict(kater=(.42,-.3,2.82,.62),welpe=(.4,-.32,2.78,.72)).get(tier);KN+=[(f'ohr{int(k>0)}',(k*OH[0],OH[1],OH[2]+.12),(k*(OH[0]+.1),OH[1],OH[2]+OH[3]),.24) for k in(-1,1)] if OH else [];KN+=[(f'sw{i}',tuple(SW[i]),tuple(SW[i+1]),.24) for i in range(len(SW)-1)];KN=[(n,A(*a),A(*b),r_) for n,a,b,r_ in KN]
def abst(P,a,b):d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)
flamm={m for m in bpy.data.materials if m.name.startswith('g') and m.node_tree and any(n.type=='VALTORGB' for n in m.node_tree.nodes)};rg=np.random.default_rng(3);ik=[n for n,*_ in KN].index('kopf')
for t in TEILE:
    P=t[1];w=np.stack([(r_/(abst(P,a,b)+.03))**(7 if n!='kopf' else 9) for n,a,b,r_ in KN],1);w=w/w.sum(1,keepdims=True)
    if t[3] is not None:w[:]=0;w[:,ik]=1
    fl=t[2] in flamm and len(P)%8==0 and len(P)>=24;k=len(P)//8;t+=[w.astype('f'),np.c_[P,np.ones(len(P))],(np.repeat(np.arange(k)/(k-1),8),np.linalg.norm(P[-8:].mean(0)-P[:8].mean(0)),rg.uniform(0,T2)) if fl else None]
def rot(ax,w,c):R=np.eye(4);R[:3,:3]=np.array(Matrix.Rotation(w,3,ax));R[:3,3]=np.array(c)-R[:3,:3]@np.array(c);return R
def ver(x,y,z):R=np.eye(4);R[:3,3]=(x,y,z);return R
zuck=lambda tau,c,b=.04:math.exp(-((tau-c)/b)**2)
def pose(tau):
    s=lambda f=1,ph=0:sin(T2*(f*tau-ph));K={'fest':np.eye(4)};b=.02*s();NK=dict(kater=(0,-.2,1.9),welpe=(0,-.25,1.9),eule=(0,0,z0+1.75),drache=(0,-.25,2.1),greif=(0,-1.0,2.3),glut=(0,-1.0,2.4),frost=(0,-1.0,2.4))[tier]
    K['rumpf']=ver(0,0,b*(.5 if tier in GR else 1));K['brust']=ver(0,0,b*.6);ba=K['brust'] if tier in GR else K['rumpf']
    kz,ky,kx=dict(kater=(.2*s(1,.1),.1*s(1,.3),.04*s(2)),welpe=(.12*s(1,.2),.2*s(1),.05*s(2,.2)),eule=(.42*s(1),.12*s(2,.1),.03*s(2)),drache=(.14*s(1,.1),.12*s(1,.35),.06*s(2,.1)),greif=(.2*s(1),.05*s(1,.2),.08*s(2,.1)),glut=(.2*s(1),.04*s(1,.2),.07*s(2,.1)),frost=(.2*s(1),.04*s(1,.2),.07*s(2,.1)))[tier]
    K['kopf']=ba@rot('X',kx,NK)@rot('Y',ky,NK)@rot('Z',kz,NK)
    K['hals']=ba@rot('X',kx*.5,NK)@rot('Z',kz*.5,NK)
    if OH:
        for i,c in((0,(.3,.38)),(1,(.72,))):K[f'ohr{i}']=K['kopf']@rot('X',-.4*sum(zuck(tau,q) for q in c),(OH[0]*(2*i-1),OH[1],OH[2]))
    M=ba if tier not in GR else K['rumpf'];f,ax,am=dict(kater=(1,'Z',.05),welpe=(4,'Y',.17),drache=(1,'Z',.06),greif=(1,'X',.09),eule=(1,'Z',0),glut=(1,'Z',.07),frost=(1,'Z',.07))[tier]
    if tier=='kater':M=np.eye(4)
    for i in range(len(SW)-1):
        q=am*(1+.35*i);M=M@rot(ax,q*s(f,.1*i),SW[i])@(rot('Z',q*s(f*1 if f>1 else 2,.08*i),SW[i]) if tier in('greif','welpe') else rot('X',.05*(i>2)*s(2,.1),SW[i]) if tier=='kater' else np.eye(4));K[f'sw{i}']=M
    for i in(0,1):
        k=2*i-1
        if tier=='eule':z_=max(0,s(1,.05))**6;K[f'fl{i}']=ba@rot('Y',-k*(.05+.28*z_*(1+.5*s(6))),(k*.7,0,z0+1.75))
        if tier=='drache':
            q=lambda ph:s(2,ph);K[f'arm{i}']=ba@rot('X',.1*s(2,.2*i),(k*.36,-.25,1.5));K[f'fa{i}']=ba@rot('Y',k*(.05+.2*q(0)),(k*.35,.4,1.8))@rot('Z',k*.1*q(.1),(k*.35,.4,1.8));K[f'fb{i}']=K[f'fa{i}']@rot('Y',k*.2*q(.12),(k*.85,.75,2.45))
        if tier in GR:
            A1,E1,W1=((.42,-.5,2.4),(.95,-.05,3.25),(1.3,-.62,4.25)) if tier=='greif' else ((.5,-.45,2.55),(1.35,.1,3.45),(1.75,-.55,4.75))
            q=lambda ph:s(1,ph);K[f'fa{i}']=ba@rot('Y',k*(.04+.13*q(0)),(k*A1[0],*A1[1:]));K[f'fb{i}']=K[f'fa{i}']@rot('Y',k*.12*q(.09),(k*E1[0],*E1[1:]));K[f'fc{i}']=K[f'fb{i}']@rot('Y',k*.13*q(.18),(k*W1[0],*W1[1:]))
    return np.stack([K[n] for n,*_ in KN])
BZ=dict(kater=(1.0,.9),welpe=(1.0,.95),eule=(.85,1.65),drache=(1.0,.9),greif=(.4,1.9),glut=(.4,1.9),frost=(.4,1.9))[tier]
def setzen(tau):
    Ms=pose(tau);lid=1-.93*max(zuck(tau,.55,.022),zuck(tau,.62,.018) if tier!='eule' else 0)
    for o,P,m,au,w,P1,fl in TEILE:
        X_=P1
        if au is not None and lid<.99:X_=P1.copy();X_[:,2]=au[2]+(P[:,2]-au[2])*lid
        X=np.einsum('vb,bij,vj->vi',w,Ms[:,:3,:],X_,optimize=True);q=w[:,0]*np.clip((P[:,2]-.25)/.6,0,1)
        X[:,0]+=P[:,0]*q*.035*sin(T2*tau);X[:,1]+=(P[:,1]-BZ[0]*.1)*q*.03*sin(T2*tau)
        if fl:t,l,ph=fl;a=t**1.4*l*.17;X[:,0]+=a*np.sin(T2*2*tau-5*t+ph);X[:,1]+=a*.7*np.sin(T2*2*tau-4.2*t+ph*1.7+1);X[:,2]+=a*.5*np.sin(T2*3*tau-5*t+ph*.6)
        o.data.vertices.foreach_set('co',X.astype('f').ravel());o.data.update()
if __name__=='__main__':
    t0=time.time();Netz().add([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)]).ob(erde,0).is_shadow_catcher=True
    for i in(NUR or range(NF)):
        f=f'gang_frei/{tier}_stand_{i:03d}.png'
        if os.path.exists(f) and not NUR:continue
        setzen(i/NF);szene(W=W,H=W,proben=PR,aus=f,trans=True,richt=(10,-8.5,4.2) if tier in GR else (6,-10,4.2),sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0) if tier in GR else (-.6,-1,1.1),schein=.6,**kw);[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in('CAMERA','LIGHT')];print(f,round(time.time()-t0),'s',flush=True)
