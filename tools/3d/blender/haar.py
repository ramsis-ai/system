# Haare, Bart, Brauen, Wimpern als echte Strähnen (Ruhelage des Kopfes, danach mitgedreht)
from figur import *
CK=np.array((0,-.28,7.62));RK=np.array((.78,.98,.9))# Schädelmitte und Halbachsen, wird je Figur nachgemessen
def schaedel(s):
    r=s.m.ruhe[s.m.koerper];s.ae=e=s.m.kopf0['eye.L'];r=r[(abs(r[:,0])<1.15)&(r[:,2]>e[2]-1.4)];s.top=top=r[:,2].max();q=r[(r[:,2]>e[2]+.15)&(r[:,2]<e[2]+.5)];s.ck=np.array((0,(q[:,1].min()+q[:,1].max())/2,top-1.02));s.rk=np.array((abs(q[:,0]).max(),(q[:,1].max()-q[:,1].min())/2,1.02));return s
def linie_(az,P):return np.interp(abs(az),[p[0] for p in P],[p[1] for p in P])
def winkel(s,p):u=(p-s.ck)/s.rk;u=u/np.linalg.norm(u,axis=1,keepdims=True);return np.degrees(np.arctan2(u[:,0],-u[:,1])),np.degrees(np.arcsin(np.clip(u[:,2],-1,1))),u
def raus(s,p,m=.03):# nicht in den Schädel wachsen
    q=(p-s.ck)/(s.rk+m);l=np.linalg.norm(q,axis=-1,keepdims=True);return np.where((l<1)&(p[...,2:]>s.ck[2]-.75),s.ck+q/np.maximum(l,1e-3)*(s.rk+m),p)
def wachsen(s,p,N,flow,L,n=12,schwer=.0,welle=.0,buesch=.6,ng=220,kraus=.0,seed=2,aufst=.55,dick=.03,wf=2.2,zug=.45):
    # flow(p)->Kämmrichtung; Büschel ziehen zur Leitsträhne; schwer = Schwerkraft, aufst = Abstehen an der Wurzel
    rg=np.random.default_rng(seed);k=len(p);G=rg.choice(k,min(ng,k),False);gi=cKDTree(p[G]).query(p)[1];P=np.empty((k,n,3));P[:,0]=p-N*.01;L=L*rg.uniform(.82,1.12,k)*(1+.18*rg.normal(size=len(G)))[gi];st=(L/(n-1))[:,None];d=nm(N*aufst+flow(p));ph=rg.uniform(0,6.28,(len(G),3))[gi];gd=rg.normal(0,.22,(len(G),3))[gi];d=nm(d+gd*.6);ei=rg.normal(0,1,(k,3))
    for i in range(1,n):
        t=i/(n-1);q=P[:,i-1];d=nm(d*(.74-.3*t)+nm(flow(q))*zug*(1-schwer*t)+np.array((0,0,-1))*schwer*(.1+.75*t)+ei*.02);w=np.stack([np.sin(ph[:,0]+t*wf*3),np.sin(ph[:,1]+t*wf*2.4),np.sin(ph[:,2]+t*wf*2)*.5],1)*welle;P[:,i]=raus(s,q+nm(d+w)*st,dick*(.4+1.4*min(1,t*2)))
    t=np.linspace(0,1,n)[None,:,None];Lg=P[G][gi];off=P-Lg;z=buesch*np.clip(t*1.6,0,1)**.8;P=Lg+off*(1-z*.88);P+=ei[:,None]*kraus*t
    A=s.m.M['head'];return s.m.f(P@A[:3,:3].T+A[:3,3])
def braue(s,m,form,n=170,dick=.0042,l=.12,seed=3):# form: Liste (x, Höhe über Auge)
    rg=np.random.default_rng(seed);out=[]
    for k in(-1,1):
        e=s.ae*np.array((k,1,1));t=rg.random(n);x=np.interp(t,[0,1],[form[0][0],form[-1][0]]);z=np.interp(x,[f[0] for f in form],[f[1] for f in form]);br=.055*np.sin(np.pi*np.clip(t*.8+.18,0,1));z=z+rg.uniform(-1,1,n)*br;p=np.stack([k*x,np.full(n,e[1]-.25),e[2]+z],1);p=s.haut(p);d=nm(np.stack([k*np.ones(n)*.9,np.zeros(n)+.12,.55-1.25*t+rg.normal(0,.15,n)],1));u=np.linspace(0,1,5)[None,:,None];q=p[:,None]+d[:,None]*u*l*(1.15-.5*t)[:,None,None]+np.array((0,-.028,0))*np.sin(u*2.6);out.append(q)
    P=np.concatenate(out);A=s.m.M['head'];return straehnen(s.m.f(P@A[:3,:3].T+A[:3,3]),dick,m,.3)
def haut_(s):# nächster Hautpunkt vorn (Ruhelage)
    r=s.m.ruhe[s.m.koerper];s._k=r[(r[:,2]>s.ae[2]-1.6)&(abs(r[:,0])<1.1)];T_=cKDTree(s._k[:,[0,2]][s._k[:,1]<-.7]);V_=s._k[s._k[:,1]<-.7]
    def f(p):d,i=T_.query(p[:,[0,2]],k=4);w=1/(d+1e-3)**2;w/=w.sum(1,keepdims=True);y=(V_[i][:,:,1]*w).sum(1);return np.stack([p[:,0],y,p[:,2]],1)
    s.haut=f
