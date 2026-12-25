# Glutdrache und Frostdrache (große Reittiere): python tiere3.py glut|frost <Proben> <Breite> [t]   Blickrichtung -y, Ausgabe t_<name>.png
import sys;from tiere2 import *
def membran(par,k,W_,R_,m,bauch=.16,ein=.26,n=10,m_=7):# Flughaut zwischen Fingerspitzen R_ (letzter Punkt = Körper), Hinterkante geschwungen
    v=[];fc=[]
    for i in range(len(R_)-1):
        a_,b_=V(R_[i]),V(R_[i+1]);o=len(v)
        for u in range(n+1):
            for w in range(m_+1):s=u/n;t=w/m_;e_=a_.lerp(b_,s).lerp(V(W_),ein*sin(pi*s));p=V(W_).lerp(e_,t);v.append(tuple(p+V((k*bauch*sin(pi*t)*sin(pi*s),.5*bauch*sin(pi*s)*t,bauch*.7*sin(pi*t)))))
        fc+=[(o+u*(m_+1)+w,o+u*(m_+1)+w+1,o+(u+1)*(m_+1)+w+1,o+(u+1)*(m_+1)+w) for u in range(n) for w in range(m_)]
    return Netz().add(v,fc).ob(m,0,1,True,par)
def riss(c,sc,br,s,glut,**k):# Haut mit leuchtenden Rissen
    m=mat(c,**k);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.5;L.new(tc.outputs['Object'],no.inputs['Vector']);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[0].default_value=.16;L.new(tc.outputs['Object'],x.inputs[6]);L.new(no.outputs['Color'],x.inputs[7]);v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=sc;L.new(x.outputs[2],v.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(v.outputs['Distance'],r.inputs[0]);r.inputs[1].default_value=0;r.inputs[2].default_value=br;r.inputs[3].default_value=s;r.inputs[4].default_value=0;b.inputs['Emission Color'].default_value=(*lin(glut),1);L.new(r.outputs[0],b.inputs['Emission Strength']);return m
def schuppen(par,g,lo,h,gr,m,seed=4,hell=.4,zug=None):# Schuppen: flache Rauten mit Grat, dachziegelartig nach hinten
    from skimage.measure import marching_cubes
    from scipy.spatial import cKDTree
    v,f,nn,_=marching_cubes(g,0);v=v*h+np.array(lo);nn=nn/np.linalg.norm(nn,axis=1,keepdims=True);rg=np.random.default_rng(seed);mid=v+nn*.05;gi=np.clip(((mid-np.array(lo))/h).astype(int),0,np.array(g.shape)-1);nn=np.where((g[tuple(gi.T)]<0)[:,None],-nn,nn);L=np.array([gr(*p) for p in v]);idx=rg.permutation(np.nonzero(L>0)[0]);P=v[idx];S_=L[idx];K_=cKDTree(P);weg=np.zeros(len(P),bool);nimm=[]
    for i in range(len(P)):
        if weg[i]:continue
        nimm.append(i);weg[K_.query_ball_point(P[i],S_[i]*.56)]=True
    V_=[];F_=[];C=[]
    for i in nimm:
        p,n,s=P[i],nn[idx[i]],S_[i]*rg.uniform(.92,1.08);z=np.array(zug(*p),float);d=z-n*(z@n);d/=np.linalg.norm(d)+1e-6;q=np.cross(d,n);c=rg.uniform(.75,1.15);k=len(V_);V_+=[p-d*.55*s-n*.03,p-q*.52*s-n*.015+n*.03*s,p+q*.52*s-n*.015+n*.03*s,p+d*.8*s+n*.16*s,p+n*.17*s];C+=[(c*.6,)*3,(c*.72,)*3,(c*.72,)*3,(c+hell,c+hell,c+hell*1.1),(c*1.05,)*3];F_+=[(k,k+4,k+1),(k+1,k+4,k+3),(k+3,k+4,k+2),(k+2,k+4,k)]
    N=Netz();N.v=[tuple(x) for x in V_];N.f=F_;N.c=C;N.n=len(V_);return N.ob(m,0,1,False,par)
def grossdrache(art,atem=True):
    G_=art=='glut';S(12 if G_ else 13)
    if G_:ha=riss('#3a2026',1.5,.035,2.6,'#ff5a10',ro=.55,bump=.5,bs=6,kante=.8,kc='#e08a6a',dreck=.7,dc='#0a0304',var=.15);sc=mat('#361a22',.2,.42,.3,7,.7,'#e8805a',.6,'#120305',.18);ba=vflamm('#ffe08a','#ff8a1c','#e03a06',1.25);me_=mat('#8a1c10',0,.55,.3,3,.4,'#ff7a3a',.5,'#2a0402',.15,emi='#ff3a08',es=.35);kn=mat('#2a171c',.1,.45,.3,6,.7,'#c07a6a',.6,'#080204',.12);ho=mat('#2a2228',.3,.3,.2,6,.8,'#c8a8a0',.5,'#050203',.08);gl=leucht('#ff6a14',2.0,'#ffc860');auge=leucht('#ffb020',3.0,'#fff4c0');st_=mat('#5a5058',.75,.32,.15,6,.85,'#ffd8c0',.65,'#0a0406',.1);tuch=mat('#7a1420',0,.7,.35,8,.3,'#ff7a6a',.5,'#1a0204',.1);kr=gl;fl=[vflamm('#fff4c0','#ff9a20','#f03a06',1.7),vflamm('#ffe08a','#ff6a10','#c81c04',1.6)]
    else:ha=riss('#3a6a9a',1.7,.022,1.3,'#8fe8ff',ro=.4,bump=.4,bs=6,kante=.8,kc='#e0f6ff',dreck=.6,dc='#06142a',var=.15,coat=.35);sc=mat('#5a94c4',.15,.35,.25,7,.7,'#f0fbff',.6,'#0a2040',.16,coat=.3);ba=mat('#dff2ff',0,.35,.2,6,.5,'#ffffff',.5,'#4a80b0',.08,emi='#8adcff',es=.3);me_=mat('#7cc4f0',0,.35,.3,3,.4,'#ffffff',.4,'#1a4a80',.12,emi='#5ac8ff',es=.35);kn=mat('#2c5580',.1,.4,.3,6,.7,'#c0e8ff',.6,'#04101f',.12);ho=mat('#c4ecff',.1,.15,.1,6,.6,'#ffffff',.4,'#2a6aa0',.06,emi='#7adcff',es=.3,coat=.6);gl=leucht('#5cd4ff',1.8,'#e0fbff');auge=leucht('#7af0ff',3.0,'#ffffff');st_=mat('#7a8cb0',.75,.28,.12,6,.85,'#f0f8ff',.65,'#060a14',.08);tuch=mat('#26407c',0,.7,.35,8,.3,'#8ac0ff',.5,'#040a1c',.1);kr=leucht('#7adcff',1.35,'#e8fcff');fl=[vflamm('#ffffff','#9af0ff','#3a9aff',1.5),vflamm('#e8fcff','#6ad8ff','#2a70f0',1.4)]
    f=Feld();f.k((0,-.6,2.0),(0,1.0,1.85),.78,.6,.3);f.e((0,-.85,1.95),(.8,.75,.86),k=.3);f.e((0,1.1,1.9),(.66,.7,.66),k=.3);HA=[(0,-1.15,2.45,.5),(0,-1.62,3.05,.37),(0,-1.82,3.65,.3),(0,-2.05,4.1,.28)];f.kette(HA,.15,0)
    f.e((0,-2.25,4.28),(.4,.46,.33),k=.15);f.k((0,-2.5,4.22),(0,-3.15,4.06),.27,.18,.14);f.b((0,-2.95,4.2),(.3,.7,.12),(.18,0,0),.05,.08);f.b((.22,-2.42,4.46),(.24,.5,.1),(.3,0,-.3),.03,.07);f.k((0,-2.35,4.0),(0,-2.98,3.68),.2,.11,.1);f.e((.26,-2.5,4.33),(.1,.12,.07),(0,0,.4),.03,1);f.k((.25,-2.2,4.05),(.45,-1.85,3.95),.17,.1,.12);f.e((.08,-3.2,4.17),(.05,.07,.05),k=.03,op=1)
    B=[[(.6,-.95,1.9,.42),(.72,-1.3,1.15,.25),(.7,-1.25,.6,.17),(.7,-1.45,.24,.17)],[(-.6,-.8,1.9,.42),(-.72,-.65,1.15,.25),(-.7,-.35,.6,.17),(-.7,-.5,.24,.17)],[(.55,1.0,1.85,.5),(.68,.5,1.25,.33),(.68,1.05,.72,.19),(.68,.75,.24,.17)],[(-.55,1.1,1.85,.5),(-.68,1.0,1.2,.33),(-.68,1.7,.76,.19),(-.68,1.5,.24,.17)]];ZE=[]
    for b in B:f.kette(b,.12,0);x,y,z,_=b[-1];f.e((x,y-.12,.16),(.26,.32,.16),k=.1,mir=0);[(f.k((x+dx*.6,y-.25,.16),(x+dx,y-.5+abs(dx)*.4,.1),.1,.08,.05,mir=0),ZE.append((x+dx,y-.55+abs(dx)*.4))) for dx in(-.2,0,.2)]
    SW=[(0,1.45,1.8,.5),(0,2.15,1.35,.38),(.2,2.9,.9,.27),(.65,3.55,.6,.18),(1.25,3.95,.62,.1)];f.kette(SW,.15,0)
    lo,hi=(-1.35,-3.5,-.05),(1.55,4.3,4.9);h=.026;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,ha,g,par=r)
    # Schuppen als flache Keile
    schuppen(r,g,lo,h,lambda x,y,z:0 if y<-2.25 or z<.35 or(abs(x)<.36 and((y<-.9 and z<2.6+(-y-1.2)*1.6) or z<1.5)) else(.1 if y<-1.9 or z<.8 else .15 if y>2.4 or y<-1.3 or z<1.3 else .2),sc,seed=6,hell=.4,zug=lambda x,y,z:(.15*np.sign(x),.55,-1) if y<-1.2 else (.1*np.sign(x),1,-.35))
    # Bauchplatten
    P_=[V(p[:3]) for p in HA[::-1]]+[V((0,-1.1,1.7)),V((0,-.6,1.2)),V((0,.2,1.2)),V((0,.9,1.25))];schl=Feld();schl.kette([(0,p[1]-.32,p[2]-.1,.27) for p in HA[::-1]]+[(0,-1.45,1.85,.42),(0,-.95,1.25,.42),(0,.1,1.05,.42),(0,.9,1.1,.38)],.1,0);sg=schl.gitter(lo,hi,h);n=17
    X_,Y_,Z_=np.meshgrid(*[np.arange(g.shape[i])*h+lo[i] for i in range(3)],indexing='ij');bog=np.where(Z_>1.5,Z_+.25*Y_,1.5-.0*Z_-(Y_+1.3)*.9);streif=np.abs(np.mod(bog,.2)-.1)-.082;f.netz(lo,hi,h,ba,np.maximum(np.maximum(g-.035,sg),np.maximum(streif,-(g+.06))),par=r);del X_,Y_,Z_,bog
    for k in(-1,1):
        kugel((k*.29,-2.53,4.33),.085,auge,r,(1,1.3,.8),18);kugel((k*.335,-2.56,4.33),.055,schwarz,r,(.6,.4,1.3),12)
        horn_((k*.24,-2.05,4.5),(k*.5,-1.5,4.95),(k*.42,-.85,5.15),.17,r,ho);horn_((k*.36,-2.0,4.3),(k*.72,-1.65,4.35),(k*.85,-1.25,4.6),.11,r,ho);horn_((k*.33,-2.15,4.0),(k*.6,-1.9,3.8),(k*.72,-1.6,3.85),.08,r,ho);[zahn((k*x,y,z0),(k*x*1.02,y-.03,z0-l),q,ho,r) for x,y,z0,l,q in((.15,-3.1,3.99,.24,.045),(.19,-2.9,4.0,.15,.035),(.21,-2.72,4.0,.13,.03))];[zahn((k*x,y,z0),(k*x,y-.03,z0+l),q,ho,r) for x,y,z0,l,q in((.07,-2.98,3.75,.15,.03),(.12,-2.8,3.82,.11,.025))]
        # Schwingen
        q=lambda x,y,z:(k*x,y,z);A0,E,W_=q(.5,-.45,2.55),q(1.35,.1,3.45),q(1.75,-.55,4.75);F=[q(2.0,.3,6.6),q(3.0,1.5,5.85),q(3.25,2.35,4.35),q(2.5,2.4,2.95)];rohr([A0,E],lambda t:.2-.06*t,kn,12,r);rohr([E,q(1.62,-.3,4.2),W_],lambda t:.14-.04*t,kn,12,r);[rohr([W_,tuple(V(W_).lerp(V(p),.5)+V((k*.08,.05,.2))),p],lambda t:.085*(1-t)+.015,kn,9,r) for p in F];horn_(W_,q(1.72,-.85,5.0),q(1.6,-.95,5.35),.09,r,ho);horn_(E,q(1.55,.35,3.4),q(1.75,.6,3.5),.09,r,ho);membran(r,k,W_,F+[q(.62,1.2,2.35),q(.55,.0,2.6)],me_,.24,.22)
        [kristall((k*(.55+.12*i),-.75+.12*i,2.6-.02*i),.11-.015*i,.62-.1*i,kr if i%2==0 else ho,r,(-.5-.1*i,k*(.55+.18*i),0),6,.45) for i in range(4)]
    # Rückenkamm
    K=[(0,-2.0,4.52),(0,-1.62,4.0),(0,-1.42,3.55),(0,-1.2,3.15),(0,-.85,2.85)];[horn_((0,y,z),(0,y+.18,z+.16),(0,y+.42,z+.2),.09,r,ho) for _,y,z in K];Q=[(1.0,2.55,.6),(1.35,2.42,.68),(1.75,2.1,.62),(2.15,1.75,.55),(2.55,1.45,.45),(2.95,1.15,.36),(3.35,.92,.28)];[kristall((max(0,(y-2.3)*.3),y,z-.12),.1*l+.04,l,(kr,ho)[i%2],r,(-.55,0,0),6,.5) for i,(y,z,l) in enumerate(Q)]
    e=(1.22,3.92,.62);[kristall((e[0]+dx,e[1]+dy,e[2]-.05),.09,l,(kr,ho)[j%2],r,(-.9+dz,.7+dx*3,0),6,.5) for j,(dx,dy,dz,l) in enumerate(((0,0,0,.75),(-.12,.05,.5,.5),(.05,-.12,-.4,.5)))]
    [zahn((x,y+.06,.12),(x,y-.16,.02),.062,ho,r) for x,y in ZE]
    # Rüstung: Brust, Stirn, Sattel
    a=Feld();a.b((0,.15,2.6),(1.9,.95,1.5),r=.14,k=0,mir=0);ruest(r,g,a,lo,hi,h,tuch,dgold,.22,.02);a=Feld();a.b((0,.12,2.85),(.85,.72,.9),r=.12,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,dgold,.32,.02);a=Feld();a.b((0,-2.62,4.5),(.3,.75,.6),(.3,0,0),.05,0,0,0);ruest(r,g,a,lo,hi,h,st_,gl,.06,.016)
    [(ruest(r,g,(lambda a:(a.b((0,y,z),(1.5,.5,.24),(.6,0,0),.05,0,0,0),a)[1])(Feld()),lo,hi,h,st_,gl,.08+.02*i,.016)) for i,(y,z) in enumerate(((-1.55,2.75),(-1.72,3.1)))]
    for b in B:p,q_=V(b[2][:3]),V(b[3][:3]);a=Feld();a.b(tuple(p.lerp(q_,.2)),(.7,.7,.34),r=.05,k=0,mir=0);ruest(r,g,a,lo,hi,h,st_,gl,.06,.016)
    # Atem
    if atem:[flz(r,(U(-.06,.06),-3.0,3.86),(U(-.3,.3),-3.45-U(0,.75),3.75+U(-.25,.6)),U(.07,.13),fl[i%2],.2) for i in range(14)];nur(kugel((0,-2.75,3.9),.1,gl,r,(1.1,1.6,.5),12))
    return dict(ziel=(.1,.5,2.75),breite=9.4)
glutdrache=lambda:grossdrache('glut')
frostdrache=lambda:grossdrache('frost')
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=grossdrache(w);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#3a4a7a',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_{w}.png',richt=(10,-8.5,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
