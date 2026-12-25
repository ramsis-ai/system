# Neue Tiere in Ruhe-Bewegung (atmen, blinzeln, Kopf, Ohren, Schweif): python regung3.py fuchs|eule|wolf <Bilder> <Proben> <Breite> [Einzelbild ...] -> regung/<tier>_000.png
# Das Tier wird einmal gebaut, dann bewegt ein einfaches Skelett alle Punkte, auch jedes Haar.
import sys,os,time;_a=list(sys.argv);T0=time.time()
from tierkit import *;import begleiter3,wolf3;import feuer as FE
tier=_a[1];NF,PR,W=map(int,_a[2:5]);NUR=[int(x) for x in _a[5:]];os.makedirs('regung',exist_ok=True);T2=2*pi;A=lambda *p:np.array(p,float)
reit=set()
if tier=='wolf':
    T_=wolf3.wolf3(.024);vor=set(bpy.data.objects);reiter_auf((0,.28,2.66),.80);reit=set(bpy.data.objects)-vor;AK=('#7ab0ff',dict(k=1.7));SI=dict(ziel=(.05,-.45,2.40),br=6.3);RIC=(9,-10,2.6);GR=(.34,.20,.11);SITZ=A(0,.28,2.66)
    SW=[A(0,1.62,2.22),A(0,2.0,2.22),A(-.10,2.45,1.90),A(-.25,2.85,1.55),A(-.40,3.15,1.42)];NK=A(0,-1.75,2.5);OH=[A(.05+k*.30,-2.45+k*.1,3.30) for k in(-1,1)]
    KN=[('rumpf',A(0,1.25,2.05),A(0,.1,2.0),.55),('brust',A(0,.1,2.0),A(0,-1.1,2.0),.70),('hals',A(0,-1.4,2.35),A(.0,-2.1,2.75),.46),('kopf',A(.0,-2.35,3.0),A(.56,-3.70,2.90),.42),('kiefer',A(.12,-2.80,2.56),A(.48,-3.45,2.46),.13)]+[('fest',A(x,y,1.2),A(x,y2,.15),.24) for x,y,y2 in((.52,-1.30,-1.8),(-.52,-.55,-.7),(.47,.65,.9),(-.47,1.3,2.0))]+[(f'ohr{i}',OH[i],OH[i]+A(.12*(2*i-1),.05,.6),.15) for i in(0,1)]+[(f'sw{i}',SW[i],SW[i+1],.24) for i in range(4)]
elif tier=='fuchs':
    T_,SI,ak,GR=begleiter3.fuchs();AK=(ak,dict(gross=.62,k=1.25,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd'));RIC=(4.5,-10,2.4);SITZ=None
    SW=[A(0,.85,.45),A(.42,1.35,.42),A(.95,1.20,.62),A(1.05,.75,1.0),A(.92,.52,1.45)];NK=A(0,-.24,1.85);OH=[A(k*.30-.05,-.32,2.55) for k in(-1,1)]
    KN=[('rumpf',A(0,.42,.62),A(0,-.16,1.45),.50),('hals',A(0,-.2,1.55),A(0,-.3,1.85),.34),('kopf',A(0,-.36,2.15),A(0,-.36,2.55),.50),('kopf',A(0,-.6,2.1),A(.15,-1.15,2.0),.28)]+[('fest',A(k*.22,-.52,.1),A(k*.21,-.42,.95),.17) for k in(-1,1)]+[('fest',A(k*.46,-.35,.1),A(k*.4,.4,.3),.24) for k in(-1,1)]+[(f'ohr{i}',OH[i],OH[i]+A(.10*(2*i-1),.05,.6),.20) for i in(0,1)]+[(f'sw{i}',SW[i],SW[i+1],.30) for i in range(4)]
elif tier=='knochen':
    import knochen3;T_=knochen3.knochen3();vor=set(bpy.data.objects);reiter_auf((0,.22,3.12),.80);reit=set(bpy.data.objects)-vor;AK=('#7ae0c8',dict(gross=1.4,k=1.5,z=(0,0,2.4),kalt='#8ab0d0',warm='#ffe8d0'));SI=dict(ziel=(.45,.15,3.45),br=12.6);RIC=(9,-10,2.6);GR=(.22,.26,.10);SITZ=A(0,.22,3.12)
    SW=[A(0,1.75,2.40),A(0,2.6,2.02),A(.18,3.5,1.42),A(.70,4.4,.90),A(1.5,4.95,.62),A(2.4,4.95,.82)];NK=A(0,-1.45,2.78);OH=[]
    KN=[('rumpf',A(0,1.5,2.45),A(0,.2,2.6),.60),('brust',A(0,.2,2.6),A(0,-1.2,2.4),.75),('hals',A(0,-1.55,2.85),A(.10,-3.0,3.6),.34),('kopf',A(.36,-4.1,3.35),A(1.15,-5.25,3.2),.46),('kopf',A(.36,-4.1,3.5),A(.0,-3.0,4.3),.40),('kiefer',A(.45,-4.35,2.85),A(1.05,-5.15,2.62),.16)]+[('fest',A(x,y,1.45),A(x,y2,.2),.30) for x,y,y2 in((1.22,-.45,-1.45),(-1.22,.05,-.72),(1.05,1.05,1.8),(-1.05,1.55,2.6))]+[(f'sw{i}',SW[i],SW[i+1],.26) for i in range(5)]
    for i,k in((0,-1),(1,1)):KN+=[(f'fa{i}',A(k*.70,-.40,3.05),A(k*1.45,.55,4.05),.20),(f'fb{i}',A(k*1.45,.55,4.05),A(k*2.15,-.45,5.55),.22)]+[(f'fc{i}',A(k*2.3,-.3,5.8),A(k*p[0],*p[1:]),.42) for p in((3.8,.4,7.6),(5.2,1.2,6.5),(5.0,2.3,5.0),(3.8,3.1,3.8))]
elif tier=='eisdrache':
    import drache3;T_=drache3.drache3('eis',.028);vor=set(bpy.data.objects);reiter_auf((0,.44,2.98),.80);reit=set(bpy.data.objects)-vor;AK=('#7ac0ff',dict(gross=1.35,k=1.5,z=(0,0,2.4),kalt='#8aa0e0'));SI=dict(ziel=(.45,.0,3.45),br=11.6);RIC=(9,-10,3.0);GR=(.40,.26,.13);SITZ=A(0,.44,2.98)
    SW=[A(0,2.1,2.28),A(0,3.0,1.80),A(.22,3.95,1.22),A(.75,4.75,.80),A(1.55,5.15,.62),A(2.25,5.0,.85)];NK=A(0,-1.45,2.9);OH=[]
    KN=[('rumpf',A(0,1.6,2.35),A(0,.2,2.35),.62),('brust',A(0,.2,2.35),A(0,-1.1,2.3),.80),('hals',A(0,-1.55,3.0),A(0,-2.15,4.1),.44),('kopf',A(.18,-3.0,4.95),A(.95,-4.25,4.75),.44),('kopf',A(.18,-3.1,5.2),A(-.1,-2.4,5.9),.36),('kiefer',A(.32,-3.5,4.45),A(.85,-4.15,4.30),.14)]+[('fest',A(x,y,1.35),A(x,y2,.2),.32) for x,y,y2 in((1.0,-.6,-1.42),(-1.0,-.25,-.62),(.87,.9,1.45),(-.87,1.5,2.35))]+[(f'sw{i}',SW[i],SW[i+1],.32) for i in range(5)]
    for i,k in((0,-1),(1,1)):KN+=[(f'fa{i}',A(k*.62,-.28,3.15),A(k*1.30,.45,3.75),.22),(f'fb{i}',A(k*1.30,.45,3.75),A(k*1.95,-.35,5.05),.24)]+[(f'fc{i}',A(k*2.05,-.2,5.3),A(k*p[0],*p[1:]),.44) for p in((2.75,.85,7.6),(4.35,1.75,6.45),(4.65,2.95,4.55),(3.35,3.45,2.85))]
elif tier=='geist':
    import begleiter4;T_,SI,ak,GR=begleiter4.geist();SI=dict(ziel=(.10,0,1.80),br=4.4);AK=(ak,dict(gross=.62,k=1.3,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd'));RIC=(4.5,-10,2.4);SITZ=None;SW=[];NK=A(0,0,2.1);OH=[]
    KN=[('rumpf',A(0,.1,1.35),A(0,.05,2.0),.55),('kopf',A(0,0,2.4),A(0,.05,2.9),.55),('saum',A(0,.15,1.05),A(0,.18,.60),.62),('arm0',A(-.55,-.15,1.88),A(-.90,-.55,1.68),.22),('arm1',A(.55,-.15,1.88),A(.90,-.55,1.70),.22),('lampe',A(.98,-.72,1.50),A(.98,-.72,.90),.30)]
else:
    T_,SI,ak,GR=begleiter3.eule();AK=(ak,dict(gross=.62,k=1.25,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd'));RIC=(4.5,-10,2.4);SITZ=None;SW=[];NK=A(0,-.02,2.2);OH=[]
    KN=[('fest',A(-1,0,.1),A(1,0,.1),.5),('fest',A(-.35,-.55,.62),A(.35,-.55,.62),.20),('rumpf',A(0,.05,1.0),A(0,.05,1.75),.66),('kopf',A(0,-.05,2.35),A(0,-.05,2.8),.60)]
dg=bpy.context.evaluated_depsgraph_get();TE=[];alt=[o for o in bpy.data.objects if o.type in('MESH','CURVES')]
def abst(P,a,b):d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)
def gew(P):w=np.stack([(r_/(abst(P,a,b)+.03))**(7 if n!='kopf' else 9) for n,a,b,r_ in KN],1);return (w/w.sum(1,keepdims=True)).astype('f')
ik=[n for n,*_ in KN].index('kopf');wS=gew(SITZ[None]) if SITZ is not None else None
for o in alt:
    zus=dict(lid=A(*o['lid']) if 'lid' in o else None,glanz=A(*o['glanz']) if 'glanz' in o else None,blink='blink' in o);M=np.array(o.matrix_world)
    if o.type=='CURVES':
        c=o.data;n=len(c.points);co=np.empty(n*3,'f');c.attributes['position'].data.foreach_get('vector',co);w=co.reshape(-1,3)@M[:3,:3].T+M[:3,3];o.parent=None;o.matrix_world=Matrix.Identity(4)
        if not np.allclose(M[:3,:3],np.eye(3)):s_=np.linalg.norm(M[:3,0]);a=c.attributes['radius'];r=np.empty(n,'f');a.data.foreach_get('value',r);a.data.foreach_set('value',r*s_)
        q=o
    else:
        ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=dg);n=len(me.vertices)
        if not n:continue
        co=np.empty(n*3,'f');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co.ravel());lo,hi=co.min(0),co.max(0);g=me.attributes.new('gen','FLOAT_VECTOR','POINT');g.data.foreach_set('vector',((co-lo)/np.maximum(hi-lo,1e-6)).astype('f').ravel());w=co@M[:3,:3].T+M[:3,3];q=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(q);q.visible_diffuse=o.visible_diffuse;q.visible_glossy=o.visible_glossy;q.visible_shadow=o.visible_shadow
    W_=np.repeat(wS,len(w),0) if o in reit else gew(w)
    if zus['lid'] is not None or zus['glanz'] is not None:W_[:]=0;W_[:,ik]=1
    TE.append((q,w.astype(float),W_,zus,o in reit))
for o in alt:
    if o.type=='MESH':bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if not m.node_tree:continue
    for nd in[x for x in m.node_tree.nodes if x.type=='TEX_COORD']:
        for aus,nm_ in(('Object','rest'),('Generated','gen')):
            L_=list(nd.outputs[aus].links)
            if L_:at=m.node_tree.nodes.new('ShaderNodeAttribute');at.attribute_name=nm_;[m.node_tree.links.new(at.outputs['Vector'],l.to_socket) for l in L_]
def rot(ax,w,c):R=np.eye(4);R[:3,:3]=np.array(Matrix.Rotation(w,3,ax));R[:3,3]=np.array(c)-R[:3,:3]@np.array(c);return R
def ver(x,y,z):R=np.eye(4);R[:3,3]=(x,y,z);return R
zuck=lambda tau,c,b=.04:math.exp(-(((tau-c+.5)%1-.5)/b)**2)
def pose(tau):
    s=lambda f=1,ph=0:sin(T2*(f*tau-ph));K={'fest':np.eye(4)};b=s()
    if tier=='wolf':
        K['rumpf']=ver(0,0,.022*s(1,.05));K['brust']=ver(0,0,.030*b)@rot('X',.010*b,(0,.1,2.0));H=K['brust']@rot('X',.045*s(1,.12),NK)@rot('Z',.05*s(1,.30),NK);K['hals']=H;hd=A(.05,-2.40,2.95);K['kopf']=H@rot('Z',.10*s(1,.36),hd)@rot('X',.035*s(2,.1),hd)@rot('Y',.05*s(1,.2),hd);K['kiefer']=K['kopf']@rot('X',-.075*(.5+.5*s(2,.0)),(.1,-2.72,2.66))
        am,fq=.11,1
    elif tier=='eisdrache':
        K['rumpf']=ver(0,0,.03*s(1,.05));K['brust']=ver(0,0,.045*b);H=K['brust']@rot('X',.07*s(1,.12),NK)@rot('Z',.08*s(1,.30),NK);K['hals']=H;hd=A(.10,-2.75,4.85);K['kopf']=H@rot('Z',.15*s(1,.38),hd)@rot('X',.06*s(1,.25),hd);K['kiefer']=K['kopf']@rot('X',.07*(.5+.5*s(1,.3)),(.22,-3.2,4.75));am,fq=.075,1
        for i,k in((0,-1),(1,1)):K[f'fa{i}']=K['brust']@rot('Y',-k*.13*s(1,.10),(k*.50,-.35,3.05));K[f'fb{i}']=K[f'fa{i}']@rot('Y',-k*.12*s(1,.20),(k*1.30,.45,3.75));K[f'fc{i}']=K[f'fb{i}']@rot('Y',-k*.17*s(1,.31),(k*1.95,-.35,5.05))
    elif tier=='geist':
        fl=ver(.03*s(1,.25),0,.10*b);K['rumpf']=fl@rot('Y',.05*s(1,.1),(0,0,1.8));K['kopf']=K['rumpf']@rot('Z',.20*s(1,.2),NK)@rot('Y',.10*s(1,.35),NK);K['saum']=fl@rot('Y',.10*s(1,.30),(0,.1,1.5))@rot('X',.06*s(1,.05),(0,.1,1.5));K['arm0']=K['rumpf']@rot('Y',.16*s(1,.40),(-.45,0,1.95));K['arm1']=K['rumpf']@rot('Y',-.10*s(1,.15),(.45,0,1.95));K['lampe']=K['arm1']@rot('Y',.24*s(1,.40),(.98,-.72,1.62))@rot('X',.10*s(1,.15),(.98,-.72,1.62));am=0
    elif tier=='knochen':
        K['rumpf']=ver(0,0,.03*s(1,.05));K['brust']=ver(0,0,.045*b);H=K['brust']@rot('X',.08*s(1,.12),NK)@rot('Z',.08*s(1,.30),NK);K['hals']=H;hd=A(.27,-3.6,3.45);K['kopf']=H@rot('Z',.16*s(1,.38),hd)@rot('X',.05*s(1,.25),hd);K['kiefer']=K['kopf']@rot('X',-.10*(.5+.5*s(1,.3)),(.36,-4.0,3.05));am,fq=.075,1
        for i,k in((0,-1),(1,1)):K[f'fa{i}']=K['brust']@rot('Y',-k*.15*s(1,.10),(k*.62,-.45,2.95));K[f'fb{i}']=K[f'fa{i}']@rot('Y',-k*.13*s(1,.20),(k*1.45,.55,4.05));K[f'fc{i}']=K[f'fb{i}']@rot('Y',-k*.17*s(1,.31),(k*2.15,-.45,5.55))
    elif tier=='fuchs':
        K['rumpf']=ver(0,0,.012*b);K['hals']=K['rumpf']@rot('Z',.10*s(1,.22),NK)@rot('Y',.07*s(1,.05),NK);K['kopf']=K['rumpf']@rot('Z',.20*s(1,.22),NK)@rot('Y',.16*s(1,.05),NK)@rot('X',.04*s(2,.2),NK);am,fq=.13,1
    else:K['rumpf']=ver(0,0,.012*b);K['kopf']=K['rumpf']@rot('Z',.42*s(1,.1),NK)@rot('Y',.16*s(2,.15),NK)@ver(0,0,.02*s(2,.3));am=0
    for i,o_ in enumerate(OH):K[f'ohr{i}']=K['kopf']@rot('X',-.38*sum(zuck(tau,q,.03) for q in ((.28,.36),(.74,))[i]),o_)
    M=K['rumpf']
    for i in range(len(SW)-1):q=am*(1+.4*i);M=M@rot('Z',q*s(fq,.10*i),SW[i])@rot('X',q*.5*s(2*fq,.12*i+.1),SW[i]);K[f'sw{i}']=M
    return np.stack([K[n] for n,*_ in KN])
BR=dict(wolf=(A(0,-.75,1.95),.95,.028),fuchs=(A(0,-.1,1.0),.75,.035),eule=(A(0,0,1.5),.8,.030),knochen=(A(0,-.3,2.0),.01,0.),eisdrache=(A(0,-.7,2.3),1.1,.020),geist=(A(0,0,1.8),.01,0.))[tier]
def setzen(tau):
    Ms=pose(tau);zu=max(zuck(tau,.52,.020),zuck(tau,.61,.016) if tier!='eule' else 0)
    for q,P,w,z,re in TE:
        X=P
        if z['lid'] is not None and zu>.02:c,ax,s_,w0=z['lid'][:3],z['lid'][3:6],z['lid'][6],z['lid'][7];wi=zu*(w0+.22 if s_>0 else w0-.24)*s_;R=np.array(Matrix.Rotation(wi,3,V(tuple(ax))));X=(P-c)@R.T+c
        if z['glanz'] is not None:X=P if zu<.35 else P.mean(0)+(P-P.mean(0))*.01
        if z['blink'] and zu>.02:c_=P.mean(0);X=P.copy();X[:,2]=c_[2]+(P[:,2]-c_[2])*(1-.92*zu)
        Y=np.einsum('vb,bij->vij',w,Ms[:,:3,:],optimize=True) if len(w)<50000 else None
        if Y is not None:Y=np.einsum('vij,vj->vi',Y[:,:,:3],X)+Y[:,:,3]
        else:
            Y=np.zeros_like(X)
            for b_ in range(w.shape[1]):
                j=w[:,b_]>.002
                if j.any():Y[j]+=w[j,b_][:,None]*(X[j]@Ms[b_,:3,:3].T+Ms[b_,:3,3])
        if not re:d=P-BR[0];r=np.linalg.norm(d,axis=1);f=np.exp(-(r/BR[1])**2)*(w[:,0]+(w[:,1] if tier!='eule' else w[:,2]));Y+=d*(f*BR[2]*sin(T2*tau))[:,None]
        else:Y[:,1]+=np.clip(P[:,2]-SITZ[2],0,2)*.010*sin(T2*(tau-.15))
        if tier=='geist':t_=np.clip(1.75-P[:,2],0,1.2);Y[:,0]+=t_*.060*np.sin(T2*tau*1-P[:,2]*3.2+P[:,1]*1.5);Y[:,1]+=t_*.045*np.sin(T2*tau*2-P[:,2]*4.0+P[:,0]*2.)
        if q.type=='CURVES':q.data.attributes['position'].data.foreach_set('vector',Y.astype('f').ravel());q.data.update_tag()
        else:q.data.vertices.foreach_set('co',Y.astype('f').ravel());q.data.update()
print('gebaut',round(time.time()-T0),len(TE),flush=True);buehne(AK[0],**AK[1])
for i in(NUR or range(NF)):
    f=f'regung/{tier}_{i:03d}.png'
    if os.path.exists(f) and not NUR:continue
    setzen(i/NF);vor=set(bpy.data.objects);foto(f,SI['ziel'],SI['br'],PR,W,richt=RIC,grund=GR);(geisternebel(f,SI['ziel'],SI['br'],RIC,70,T_.quellen,FE.SEELE,dichte=5,st=1.3*(1+.28*sin(T2*i/NF))) if tier=='knochen' else geisternebel(f,SI['ziel'],SI['br'],RIC,70,[(q[0]+.03*sin(T2*(i/NF-.25)),q[1],q[2]+.10*sin(T2*i/NF),*q[3:]) for q in T_.nebel],FE.EIS,h=.034,n=75,dichte=3.2,st=.8,funken=.3,auf=-1.2) if tier=='geist' else 0);[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in vor];os.remove(f+'.npy') if os.path.exists(f+'.npy') else 0;print(f,round(time.time()-T0),'s',flush=True)
