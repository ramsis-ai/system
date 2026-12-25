# Menschlicher Körper mit echter Anatomie: MakeHuman-Grundnetz (CC0, Ordner mh, aus dem Paket anny) mit Formreglern, Skelett und Haltung.
# Einheit: 1 = 1 Dezimeter/2,2 -> Figur rund 4,2 hoch wie bisher; Blick nach -y, links = +x
import numpy as np,json,gzip,os
from math import pi
HM=os.path.dirname(os.path.abspath(__file__))+'/mh/'
SK=.235# Meter*10 -> Welt
def _lies():
    v=[];vt=[];F={};g=None
    for z in open(HM+'base.obj'):
        if z.startswith('v '):v.append([float(q) for q in z.split()[1:4]])
        elif z.startswith('vt '):vt.append([float(q) for q in z.split()[1:3]])
        elif z.startswith('g '):g=z[2:].strip();F.setdefault(g,[])
        elif z.startswith('f '):F[g].append([tuple(int(q or 0)-1 for q in e.split('/')[:2]) for e in z.split()[1:]])
    return np.array(v),np.array(vt),F
_V,_VT,_FA=_lies()
def ziel(name):
    I=[];D=[]
    for z in gzip.open(HM+'targets/'+name+'.target.gz','rt'):
        if z[0] in '#"' or not z.strip():continue
        a=z.split();I.append(int(a[0]));D.append([float(q) for q in a[1:4]])
    return np.array(I,int),np.array(D,float).reshape(-1,3)
def rot(ax,w):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(w)*K+(1-np.cos(w))*K@K
def eul(x=0,y=0,z=0):return rot((0,0,1),np.radians(z))@rot((0,1,0),np.radians(y))@rot((1,0,0),np.radians(x))
class Mensch:
    def __init__(s,regler,haltung):# regler: {Zielname: Stärke}, haltung: {Knochen: (x,y,z) Grad um Weltachsen der Ruhelage}
        v=_V.copy()
        for n,w in regler.items():I,D=ziel(n);v[I]+=D*w
        v=np.stack([v[:,0],-v[:,2],v[:,1]],1);s.ruhe=v;s.F=_FA;R=json.load(open(HM+'rig.default.json'));W=json.load(open(HM+'weights.default.json'))['weights']
        def p(q):
            t=q['strategy']
            if t=='CUBE':return v[np.unique([e[0] for f in _FA[q['cube_name']] for e in f])].mean(0)
            if t=='VERTEX':return v[q['vertex_index']]
            return v[q['vertex_indices']].mean(0)
        s.kopf0={b:p(r['head']) for b,r in R.items()};s.schwanz0={b:p(r['tail']) for b,r in R.items()};M={};ord_=[]
        def hol(b):
            if b in M:return M[b]
            e=R[b]['parent'];P=hol(e) if e else np.eye(4);h=s.kopf0[b];A=np.eye(4)
            if b in haltung:
                q=haltung[b]
                if hasattr(q,'shape'):Q=q
                elif q[0]=='welt':Q=np.linalg.inv(P[:3,:3])@eul(*q[1])*(q[2] if len(q)>2 else np.cbrt(np.linalg.det(P[:3,:3])))# feste Ausrichtung im Raum, wahlweise mit Größe
                elif q[0]=='gross':Q=eul(*q[1])*q[2]# Drehung und Größe ab diesem Gelenk
                elif q[0]=='beuge':# Finger beugen
                    sd=b[-1];hd=s.kopf0['wrist.'+sd];a,c=s.kopf0['finger2-1.'+sd]-hd,s.kopf0['finger5-1.'+sd]-hd;n=np.cross(a,c)*(1 if sd=='L' else -1);n/=np.linalg.norm(n);s.hf=getattr(s,'hf',{});s.hf[sd]=n;d=s.schwanz0[b]-h;Q=rot(np.cross(d,n),np.radians(q[1]))
                else:Q=eul(*q)
                A[:3,:3]=Q;A[:3,3]=h-Q@h
            M[b]=P@A;ord_.append(b);return M[b]
        [hol(b) for b in R];s.M=M;n=len(v);acc=np.zeros((n,3,4));sw=np.zeros(n);s.gew=W
        for b,L in W.items():
            if b not in M or not L:continue
            I=np.array([int(a) for a,_ in L]);w=np.array([c for _,c in L]);np.add.at(acc,I,w[:,None,None]*M[b][None,:3]);np.add.at(sw,I,w)
        frei=sw<1e-6;acc[frei]=np.eye(4)[:3];sw[frei]=1;acc/=sw[:,None,None];x=np.einsum('nij,nj->ni',acc[:,:,:3],v)+acc[:,:,3];s.frei=frei;s.acc=acc
        k=np.unique([e[0] for f in _FA['body'] for e in f]);s.koerper=k;s.z0=x[k,2].min();s.f=lambda q:(np.asarray(q)-np.array((0,0,s.z0)))*SK*1.0;s.v=s.f(x)
        s.kopf={b:s.f((M[b]@np.append(h,1))[:3]) for b,h in s.kopf0.items()};s.ende={b:s.f((M[b]@np.append(h,1))[:3]) for b,h in s.schwanz0.items()}
        s.R={b:M[b][:3,:3] for b in M}
    def teil(s,grp='body',maske=None):# Punkte, Flächen (neu nummeriert), Textur je Ecke
        F=[f for g in (grp if isinstance(grp,(list,tuple)) else [grp]) for f in s.F[g]]
        if maske is not None:F=[f for f in F if all(maske[e[0]] for e in f)]
        I=np.unique([e[0] for f in F for e in f]);nr=-np.ones(len(s.v),int);nr[I]=np.arange(len(I));return s.v[I],[[nr[e[0]] for e in f] for f in F],np.array([_VT[e[1]] for f in F for e in f]),I
    def gewicht(s,*namen):
        w=np.zeros(len(s.v))
        for n in namen:
            for a,c in s.gew[n]:w[int(a)]+=c
        return w

    def griff(s,sd):# Mitte und Achse der Faust (Achse vom kleinen Finger zum Zeigefinger), Handfläche
        K=np.array([s.kopf[f'finger{i}-1.{sd}'] for i in(2,3,4,5)]);T_=np.array([s.kopf[f'finger{i}-3.{sd}'] for i in(2,3,4,5)]);a=K[0]-K[3];return (K.mean(0)*.5+T_.mean(0)*.5),a/np.linalg.norm(a),s.R['wrist.'+sd]@s.hf[sd]
def griff_richten(reg,ha,sd,ziel):# dreht das Handgelenk, bis die Faustachse in Richtung ziel zeigt
    h=Mensch(reg,ha);_,a,_=h.griff(sd);z=np.array(ziel,float);z/=np.linalg.norm(z);c=np.cross(a,z);w=np.arctan2(np.linalg.norm(c),a@z);b='wrist.'+sd;Rw=h.R[b];Rp=h.R['lowerarm02.'+sd];return dict(ha,**{b:Rp.T@(rot(c,w)@Rw)})
def fuss_boden(reg,ha,sd,teil=('upperleg01.','lowerleg01.')):# beugt das Bein, bis beide Sohlen auf dem Boden stehen
    a=dict(ha);an='LR'['RL'.index(sd)]
    def f(t):
        q=dict(a);q[teil[0]+sd]=eul(*a[teil[0]+sd])@eul(-t);q[teil[1]+sd]=eul(*a[teil[1]+sd])@eul(1.9*t);h=Mensch(reg,q);return h.ende['foot.'+sd][2]-h.ende['foot.'+an][2],q
    lo,hi=-8,40
    for _ in range(9):m=(lo+hi)/2;lo,hi=(m,hi) if f(m)[0]<0 else (lo,m)
    return f(hi)[1]
