# Reittiere in Bewegung: python gang.py wolf|ross stand|lauf <Bilder> <Proben> <Breite> [Einzelbild ...]   Bilder nach gang/<tier>_<art>_000.png (endlos)
# Das Tier wird einmal gebaut (tiere.py), dann bewegt ein einfaches Skelett alle Punkte: Beine mit festem Fußweg (inverse Kinematik), Rücken beugt sich, Schweif und Flammen schwingen nach.
import sys,os,time;_a=sys.argv;import tiere;from tiere import *;import bl
tier,art=_a[1:3];NF,PR,W=map(int,_a[3:6]);FREI='frei' in _a;NUR=[int(x) for x in _a[6:] if x!='frei'];ZIEL='gang_frei' if FREI else 'gang';os.makedirs(ZIEL,exist_ok=True)# frei: freigestellt mit Schatten, ohne Boden
kw=dict(wolf=wolf,ross=ross)[tier]();T2=2*pi
# ---------- Netze einfrieren, Muster an der Ruhelage festmachen (sonst schwimmt die Oberfläche) ----------
dg=bpy.context.evaluated_depsgraph_get();TEILE=[];alt=list(bpy.data.objects)
for o in alt:
    if o.type!='MESH':continue
    ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=dg);n=len(me.vertices)
    if not n:continue
    co=np.empty(n*3,'f');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co.ravel());lo,hi=co.min(0),co.max(0);g=me.attributes.new('gen','FLOAT_VECTOR','POINT');g.data.foreach_set('vector',((co-lo)/np.maximum(hi-lo,1e-6)).astype('f').ravel())
    M=np.array(o.matrix_world);w=co@M[:3,:3].T+M[:3,3];q=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(q);q.visible_diffuse=o.visible_diffuse;q.visible_glossy=o.visible_glossy;TEILE.append([q,w,me.materials[0] if me.materials else None])
for o in alt:bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if not m.node_tree:continue
    for nd in[x for x in m.node_tree.nodes if x.type=='TEX_COORD']:
        for aus,nm in(('Object','rest'),('Generated','gen')):
            L_=list(nd.outputs[aus].links)
            if L_:
                at=m.node_tree.nodes.new('ShaderNodeAttribute');at.attribute_name=nm;[m.node_tree.links.new(at.outputs['Vector'],l.to_socket) for l in L_]
# ---------- Skelett: Knochen = (Name, Anfang, Ende, Dicke) ----------
A=lambda *p:np.array(p,float)
if tier=='wolf':
    HU,MI,BR,NK,HD,NS=A(0,1.25,1.85),A(0,.25,1.92),A(0,-.85,1.88),A(0,-1.15,2.3),A(0,-1.95,2.85),A(0,-3.05,2.72);SW=[A(0,1.6,1.95),A(0,1.98,2.12),A(.1,2.35,1.95),A(.18,2.72,1.72),A(.2,3.15,1.85)];OH=[(A(k*.3,-1.95,3.15),A(k*.38,-1.93,3.95)) for k in(-1,1)]
    BEIN=[[(.52,-1.0,1.55),(.53,-1.35,1.0),(.52,-1.55,.42),(.52,-1.68,.2)],[(-.52,-.8,1.55),(-.52,-.45,1.02),(-.52,-.2,.5),(-.52,-.32,.2)],[(.42,1.15,1.55),(.46,.72,1.05),(.46,1.05,.62),(.46,.75,.2)],[(-.42,1.25,1.55),(-.46,1.1,1.05),(-.46,1.72,.68),(-.46,1.62,.2)]];ZEH=(0,-.32,-.08)
    DB=[.3,.2,.16,.2];DK=dict(rumpf=.55,brust=.72,hals=.45,kopf=.36);WEG=[(-1.0,.78),(1.2,.85)];HUB=(.62,.55);DU=.3;PH_=[.5,.41,.0,.1];FX,NICK,HOEHE=.2,.12,.17;BODEN=.2;KNICK=(1,-1);TH=((-.45,.75),(.35,-.55));FALT=(1.15,-1.05)
else:
    HU,MI,BR,NK,HD,NS=A(0,1.2,2.5),A(0,.15,2.5),A(0,-1.05,2.45),A(0,-1.25,2.95),A(0,-1.92,4.0),A(0,-2.75,3.42);SW=[A(0,1.7,2.85),A(0,2.1,2.85),A(0,2.6,2.65),A(0,3.1,2.4),A(0,3.8,2.2)];OH=[(A(k*.13,-1.93,4.2),A(k*.2,-1.9,4.62)) for k in(-1,1)]
    BEIN=[[(.35,-1.1,2.0),(.36,-1.78,1.62),(.36,-1.38,1.02),(.36,-1.3,.86)],[(-.35,-1.0,2.0),(-.35,-1.03,1.25),(-.35,-1.02,.5),(-.35,-1.06,.34)],[(.36,1.2,2.1),(.38,.95,1.6),(.38,1.4,1.12),(.38,1.24,.42)],[(-.36,1.2,2.1),(-.38,1.3,1.6),(-.38,1.85,1.18),(-.38,1.92,.42)]];ZEH=(0,-.08,-.3)
    DB=[.28,.17,.13,.2];DK=dict(rumpf=.6,brust=.68,hals=.42,kopf=.3);WEG=[(-1.15,1.0),(1.35,1.05)];HUB=(.78,.62);DU=.27;PH_=[.5,.41,.0,.1];FX,NICK,HOEHE=.1,.11,.2;BODEN=.36;KNICK=(-1,-1);TH=((-.35,.7),(.3,-.5));FALT=(1.5,-1.0)
BEIN=[[A(*p) for p in b] for b in BEIN];STR=2*WEG[0][1]/DU# Strecke je Schleife
KN=[('rumpf',HU,MI,DK['rumpf']),('brust',MI,BR,DK['brust']),('hals',NK,HD,DK['hals']),('kopf',HD,NS,DK['kopf']),('ohr0',*OH[0],.15),('ohr1',*OH[1],.15)]+[(f'sw{i}',SW[i],SW[i+1],.26) for i in range(4)]
for j,b in enumerate(BEIN):KN+=[(f'b{j}{i}',b[i],b[i+1],DB[i]) for i in range(3)]+[(f'b{j}3',b[3],b[3]+A(*ZEH),DB[3])]
def abst(P,a,b):d=b-a;t=np.clip(((P-a)@d)/(d@d),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)
flamm={m for m in bpy.data.materials if m.name.startswith('g') and m.node_tree and any(n.type=='VALTORGB' for n in m.node_tree.nodes)}
rg=np.random.default_rng(3)
for t in TEILE:
    P=t[1];w=np.stack([(r/(abst(P,a,b)+.03))**7 for _,a,b,r in KN],1);t.append((w/w.sum(1,keepdims=True)).astype('f'));t.append(np.c_[P,np.ones(len(P))])
    fl=t[2] in flamm and len(P)%8==0 and len(P)>=24;k=len(P)//8;t.append((np.repeat(np.arange(k)/(k-1),8),np.linalg.norm(P[-8:].mean(0)-P[:8].mean(0)),rg.uniform(0,T2)) if fl else None)
def rot(ax,w,c):# Drehung um Punkt c
    R=np.eye(4);R[:3,:3]=np.array(Matrix.Rotation(w,3,ax));R[:3,3]=c-R[:3,:3]@c;return R
def ver(x,y,z):R=np.eye(4);R[:3,3]=(x,y,z);return R
def ausr(a,b,a2,b2):# Knochen a-b auf a2-b2 legen
    q=V(b-a).normalized().rotation_difference(V(b2-a2).normalized()).to_matrix();R=np.eye(4);R[:3,:3]=np.array(q);R[:3,3]=a2-R[:3,:3]@a;return R
an=lambda M,p:M[:3,:3]@p+M[:3,3]
def weich(u):return u*u*(3-2*u)
def fuss(phi,h):# Fußweg: Standphase gleichmäßig nach hinten, Schwung im Bogen nach vorn. gibt y-Versatz, Höhe, Mittelfuß-Winkel, Zehenwinkel
    A_=WEG[h][1];t0,t1=TH[h]
    if phi<DU:u=phi/DU;return -A_+2*A_*u,0,t0+(t1-t0)*weich(u),.0 if u<.7 else (u-.7)*1.6
    u=(phi-DU)/(1-DU);y=A_*cos(pi*weich(u)**.9)*(1+.12*sin(pi*u));return y,HUB[h]*sin(pi*u**.85)**1.15,t1+(t0-t1)*weich(u)+FALT[h]*sin(pi*u)**1.2*(1 if h==0 else .6),.5*(1-u)**2+.7*sin(pi*u)*(1-u)
def pose(tau):
    s=sin;K={}
    if art=='lauf':
        bob=HOEHE*cos(T2*(tau-.86));nick=-NICK*cos(T2*(tau-.2));flex=FX*cos(T2*(tau-.88))+.03;hals=.28+.12*cos(T2*(tau-.1)) if tier=='wolf' else .3+.14*cos(T2*(tau-.12));kopf=-.12;gier=0;schw=[(-.1+.12*cos(T2*(tau-.1-.13*i)),.07*s(T2*(tau-.12*i))) for i in range(4)];roll=0;ohr=[(-.55,0),(-.55,0)];surge=.05*s(T2*tau)
    else:
        a=T2*tau;bob=.018*s(a);nick=.006*s(a+1);flex=.012*s(a);hals=.04*s(a-.5)+.05*s(2*a+1)*.5;kopf=.05*s(a+.7);gier=.16*s(a)+.05*s(2*a);schw=[(.05*s(a-.5*i),.17*s(a*2-.75*i)) for i in range(4)];roll=.012*s(a);surge=0
        zuck=lambda c,b=.045:math.exp(-((tau-c)/b)**2);ohr=[(-.45*zuck(.3)-.3*zuck(.42),.0),(-.4*zuck(.74),.0)]
    W0=ver(0,surge,bob)@rot('X',nick,MI)@rot('Y',roll,MI);K['rumpf']=W0@rot('X',-flex,MI);K['brust']=W0@rot('X',flex,MI)
    K['hals']=K['brust']@rot('X',hals*.62-flex*.8-nick,NK)@rot('Z',gier*.5,NK);K['kopf']=K['hals']@rot('X',kopf-hals*.45,HD)@rot('Z',gier,HD)
    for i in(0,1):K[f'ohr{i}']=K['kopf']@rot('X',ohr[i][0],OH[i][0])
    M=K['rumpf']
    for i in range(4):M=M@rot('X',schw[i][0],SW[i])@rot('Z',schw[i][1],SW[i]);K[f'sw{i}']=M
    for j,b in enumerate(BEIN):
        h=0 if j<2 else 1;p0=an(K['brust' if h==0 else 'rumpf'],b[0]);l=[np.linalg.norm(b[i+1]-b[i]) for i in range(3)];r3=b[2]-b[3];w0=math.atan2(-r3[1],r3[2])
        if art=='lauf':dy,dz,th,zh=fuss((tau-PH_[j])%1,h);f=A(b[3][0]*.8,WEG[h][0]+dy,BODEN+dz);w=th if h==0 else th*-1 if 0 else -th;c=f+l[2]*A(0,-sin(w),cos(w));vz=KNICK[h]
        else:
            f=b[3].copy();w=w0;zh=0
            if tier=='ross' and j==0:q=max(0,s(T2*tau*2))**2;f=f+A(0,-.16*q,.12*q);zh=-.25*q# scharrt mit dem erhobenen Huf
            c=f+l[2]*A(0,-sin(w),cos(w));c[0]=b[2][0];q0=np.cross(b[1]-b[0],b[2]-b[0])[0];vz=1 if q0<0 else -1
        d=c-p0;L=np.linalg.norm(d);mx=(l[0]+l[1])*.992
        if L>mx:c=p0+d*mx/L;f=c-(l[2]*A(0,-sin(w),cos(w)));d=c-p0;L=mx
        e=d/L;q=(l[0]**2-l[1]**2+L*L)/(2*L);hh=math.sqrt(max(0,l[0]**2-q*q));quer=np.cross(A(1,0,0),e);quer/=np.linalg.norm(quer);quer=quer if quer[1]*vz>0 else -quer;k=p0+e*q+quer*hh
        if art!='lauf' and not(tier=='ross' and j==0):k=k
        K[f'b{j}0']=ausr(b[0],b[1],p0,k);K[f'b{j}1']=ausr(b[1],b[2],k,c);K[f'b{j}2']=ausr(b[2],b[3],c,f);zw=(w-w0) if art!='lauf' else 0;K[f'b{j}3']=ver(*(f-b[3]))@rot('X',zh,b[3])
    return np.stack([K[n] for n,*_ in KN])
def setzen(tau):
    Ms=pose(tau)
    for o,P,m,w,P1,fl in TEILE:
        X=np.einsum('vb,bij,vj->vi',w,Ms[:,:3,:],P1,optimize=True)
        if art=='stand':# Atmen
            q=w[:,1]+.5*w[:,0];z0=MI[2]-.05;X[:,0]+=P[:,0]*q*.03*sin(T2*tau);X[:,2]+=(P[:,2]-z0)*q*.022*sin(T2*tau)
        if fl:
            t,l,ph=fl;a=t**1.4*l*(.16 if art=='stand' else .13);X[:,0]+=a*np.sin(T2*2*tau-5*t+ph);X[:,2]+=a*.8*np.sin(T2*2*tau-4.2*t+ph*1.7+1);X[:,1]+=a*.5*np.sin(T2*3*tau-5*t+ph*.6)
            if art=='lauf':X[:,1]+=t**1.2*l*.5;X[:,2]-=t**1.3*l*.12
        o.data.vertices.foreach_set('co',X.astype('f').ravel());o.data.update()
# ---------- Boden: glatt, im Lauf ziehen Steine und Halme vorbei ----------
if __name__=='__main__':
    t0=time.time();bodm=mat('#33405e' if tier=='wolf' else '#3a3456',0,.85,0,4,0,None,.5,'#0a0e1c',0);Netz().add([(-30,-30,0),(30,-30,0),(30,30,0),(-30,30,0)],[(0,1,2,3)]).ob(bodm,0).is_shadow_catcher=FREI;zieh=[]
    if art=='lauf' and not FREI:
        S(9);N=Netz();N2=Netz()
        for _ in range(26):
            x=U(-3.4,3.0);y=U(0,STR);s_=U(.05,.16)
            if abs(x)<.75:x+=1.6*(1 if x>0 else -1)
            for k in range(-3,3):N.box((0,0,0),(s_*1.5,s_*1.2,s_),T(x,y+k*STR,s_*.3,.2,.3,x*7),(1,1,1),0,.8)
        for _ in range(70):
            x=U(-3.6,3.4);y=U(0,STR);q=U(.1,.24)
            for k in range(-3,3):N2.add([(x-.03,y+k*STR,0),(x+.03,y+k*STR,0),(x+.05,y+k*STR+.1,q)],[(0,1,2)])
        zieh=[N.ob(mat('#56628a',0,.8,.2,5,.5,'#a8b8e0',.5,'#0a0e1c'),.01,1),N2.ob(leucht('#4a6ab0' if tier=='wolf' else '#6a4ab8',.7),0)]
    richt=(10,-3.6,2.7) if art=='lauf' else (10,-8.5,4.2);kw=dict(kw);dy,q={('wolf','lauf'):(.4,1.2),('ross','lauf'):(.75,1.3),('wolf','stand'):(.3,1.14),('ross','stand'):(.3,1.12)}[tier,art];kw['ziel']=(0,kw['ziel'][1]+dy,kw['ziel'][2]-.05);kw['breite']*=q
    for i in(NUR or range(NF)):
        f=f'{ZIEL}/{tier}_{art}_{i:03d}.png'
        if os.path.exists(f) and not NUR:continue
        tau=i/NF;setzen(tau)
        for o in zieh:o.location.y=STR*tau
        szene(W=W,H=W,proben=PR,aus=f,trans=FREI,richt=richt,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.7,**kw);[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type in('CAMERA','LIGHT')];print(f,round(time.time()-t0),'s',flush=True)
