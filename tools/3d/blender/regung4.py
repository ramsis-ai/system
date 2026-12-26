# Bewegte Tiere für die App, freigestellt und ohne Reiter: FREI=1 python regung4.py <tier> <Bilder> <Proben> <Breite> [Einzelbild ...] -> bewegt/<tier>_000.png
# Das Tier wird einmal gebaut. Danach bewegt ein einfaches Skelett alle Punkte samt Haaren. Der Ausschnitt passt sich dem ganzen Bewegungsablauf an.
# Jede Funktion mit @art liefert: T (Tier), licht (Farbe, Angaben für buehne), richt (Blick), KN (Knochen: Name, Anfang, Ende, Dicke), pose(tau, K, s, rot, ver).
# Freiwillig: zu(o, Mitte, min, max) -> Knochenname für ganze Bauteile, extra(o, P, Y, tau) -> Y, brust (Atmung), nebel, drehen (Bauteile mit eigener Achse).
import sys,os,time;_a=list(sys.argv);T0=time.time()
from tierkit import *
tier=_a[1];NF,PR,W=map(int,_a[2:5]);NUR=[int(x) for x in _a[5:]];os.makedirs('bewegt',exist_ok=True);T2=2*pi;A=lambda *p:np.array(p,float);ART={}
def art(f):ART[f.__name__]=f;return f
def rot(ax,w,c):R=np.eye(4);R[:3,:3]=np.array(Matrix.Rotation(w,3,V(ax) if not isinstance(ax,str) else ax));R[:3,3]=np.array(c)-R[:3,:3]@np.array(c);return R
def ver(x,y,z):R=np.eye(4);R[:3,3]=(x,y,z);return R
zuck=lambda tau,c,b=.04:math.exp(-(((tau-c+.5)%1-.5)/b)**2)
def kette_kn(n,P,r_):return [(f'{n}{i}',A(*P[i][:3]),A(*P[i+1][:3]),r_) for i in range(len(P)-1)]
def schweif(K,M,n,P,am,s,fq=1,heb=.5,verz=.10,wachs=.4):# Schweif: jeder Abschnitt etwas später und stärker
    for i in range(len(P)-1):q=am*(1+wachs*i);M=M@rot('Z',q*s(fq,verz*i),P[i][:3]);M=M@rot('X',q*heb*s(2*fq,verz*1.2*i+.1),P[i][:3]) if heb else M;K[f'{n}{i}']=M

@art
def echse():# Kriegsechse: atmet, nickt zweimal, stellt die Halskrause auf, Schwanz schlägt
    import echse3;T_=echse3.echse3(.024);M=np.array(T_.kopfM);J=np.linalg.inv(M);S=1.36
    SW=[A(0,2.2,1.48),A(-.05,3.1,1.18),A(.18,4.05,.80),A(.85,4.85,.50),A(1.75,5.15,.36),A(2.65,4.85,.46)];NK=A(0,-1.6,1.75);hd=A(.02,-2.60,2.22)
    KN=[('rumpf',A(0,1.7,1.55),A(0,.2,1.5),.62),('brust',A(0,.2,1.5),A(0,-1.25,1.65),.72),('hals',A(0,-1.75,1.85),A(0,-2.4,2.12),.42),('kopf',A(.05,-2.95,2.32),A(.97,-4.46,2.16),.52)]+[('fest',A(x,y,.06),A(x2,y2,.62),.36) for x,y,x2,y2 in((1.52,-2.2,1.46,-1.85),(-1.55,-1.2,-1.46,-.85),(1.50,1.2,1.40,1.55),(-1.5,2.3,-1.40,2.5))]+kette_kn('sw',SW,.30)
    def pose(tau,K,s):
        ni=zuck(tau,.56,.035)+zuck(tau,.66,.035);K['rumpf']=ver(0,0,.020*s(1,.05));K['brust']=ver(0,0,.034*s(1)-.03*ni)@rot('X',.012*s(1),(0,.2,1.5));H=K['brust']@rot('Z',.09*s(1,.30),NK)@rot('X',.05*s(1,.12)-.035*ni,NK);K['hals']=H;K['kopf']=H@rot('Z',.13*s(1,.38),hd)@rot('X',.05*s(1,.2)-.045*ni,hd)@rot('Y',.05*s(1,.05),hd);schweif(K,K['rumpf'],'sw',SW,.085,s,1,0,.11,.45)
    def extra(o,P,Y,tau):
        if not o['kr']:return Y
        auf=.62+.38*min(1,zuck(tau,.60,.13)*1.25);q=P@J[:3,:3].T+J[:3,3];m=np.array((0,.32,-.03));d=q-m;R=np.hypot(d[:,0],d[:,2]);w=np.clip((R-.24)/.9,0,1)[:,None];zu=(1-auf)*w;q2=m+d*np.array((1,1,1))*(1-zu*.42)+np.stack([0*R,R*(1-auf)*.55,0*R],1)*w;Q=q2@M[:3,:3].T+M[:3,3];return Q-P+Y if 0 else (Q@KM[:3,:3].T+KM[:3,3])
    KM=np.eye(4)
    def vor(K):KM[:]=K['kopf']
    return dict(T=T_,licht=('#b0c8a0',dict(k=1.75,gross=1.2,kalt='#90b0a8',warm='#fff0d0')),richt=(9,-10,3.4),KN=KN,pose=pose,extra=extra,vorher=vor,brust=(A(0,-.7,1.6),1.0,.022),kopfteil=True)
@art
def drachenkind():# Drachenkind im Ei: atmet, dreht den Kopf, blinzelt, flattert kurz, winkt
    import begleiter3;T_,*_=begleiter3.drachenkind();NK=A(0,-.10,1.95)
    KN=[('rumpf',A(0,.15,1.0),A(0,-.02,1.70),.50),('hals',A(0,-.03,1.80),A(0,-.10,2.02),.30),('kopf',A(0,-.22,2.35),A(0,-.45,2.70),.62)]+[(f'arm{i}',A(k*.50,-.42,1.52),A(k*.58,-.90,1.36),.16) for i,k in((0,-1),(1,1))]
    def zu(o,c,lo,hi):
        if hi[2]<1.45 and hi[0]-lo[0]>1.4 or hi[2]<.35:return 'fest'
        if c[1]>.30 and abs(c[0])>.45 and c[2]>1.4 and lo[1]>-.0:return 'fl1' if c[0]>0 else 'fl0'
        if c[2]>2.05 and c[1]<.75:return 'kopf'
        if c[2]>2.6:return 'kopf'
    def pose(tau,K,s):
        b=s();fl=sum(zuck(tau,q,.030) for q in(.70,.77,.84));K['rumpf']=ver(0,0,.018*b+.05*fl)@rot('Y',.03*s(1,.1),(0,0,1.0));K['hals']=K['rumpf']@rot('Z',.10*s(1,.22),NK)@rot('Y',.06*s(1,.05),NK);K['kopf']=K['rumpf']@rot('Z',.24*s(1,.22),NK)@rot('Y',.15*s(1,.05),NK)@rot('X',.05*s(2,.2)-.05*fl,NK)
        for i,k in((0,-1),(1,1)):K[f'arm{i}']=K['rumpf']@rot('X',.14*s(1,.3+.2*i)-.25*fl,(k*.46,-.25,1.58));K[f'fl{i}']=K['rumpf']@rot('Y',-k*(.16*s(1,.30)+.55*fl),(k*.40,.38,1.72))@rot('Z',k*.10*s(1,.45),(k*.40,.38,1.72))
    return dict(T=T_,namen=['fl0','fl1'],licht=('#8ad0c0',dict(gross=.62,k=1.45,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd')),richt=(4.5,-10,2.4),KN=KN,pose=pose,zu=zu,brust=(A(0,-.1,1.35),.7,.035))

# ---------- Vierbeiner ----------
KLEIN=lambda c,k=1.35:(c,dict(gross=.62,k=k,z=(0,0,1.5),kalt='#a0b4e0',warm='#ffeedd'))
GROSS=lambda c,k=1.8,g=1.1:(c,dict(gross=g,k=k,kalt='#a0b4e0',warm='#ffeedd'))
def vier(T_,licht,richt,rumpf,brust,hals,kopf,kiefer,fuesse,SW,ohren,maul=.075,am=.11,atem=.022,q=1.0,kopfw=.10,heb=.5,**k):# gemeinsamer Ablauf: atmen, umsehen, Schweif, Ohrenzucken
    M=T_.kopfM;w=lambda p:np.array(M@V(p));NK=A(*hals[0]);hd=w((0,.15,-.05));KN=[('rumpf',A(*rumpf[0]),A(*rumpf[1]),rumpf[2]),('brust',A(*brust[0]),A(*brust[1]),brust[2]),('hals',A(*hals[0]),A(*hals[1]),hals[2]),('kopf',w(kopf[0]),w(kopf[1]),kopf[2])]
    if kiefer:KN.append(('kiefer',w(kiefer[0]),w(kiefer[1]),kiefer[2]));KP=w(kiefer[3])
    KN+=[('fest',A(x,y,z),A(x2,y2,z2),r_) for x,y,z,x2,y2,z2,r_ in fuesse]+kette_kn('sw',SW,k.get('swr',.24));OH=[w((s*ohren[0],ohren[1],ohren[2])) for s in(-1,1)] if ohren else []
    for i,o in enumerate(OH):KN.append((f'ohr{i}',o,w(((2*i-1)*ohren[3],ohren[4],ohren[5])),ohren[6]))
    B0=A(*brust[0])
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,atem*s(1,.05));K['brust']=ver(0,0,atem*1.35*s())@rot('X',.010*s(),B0);H=K['brust']@rot('X',.045*q*s(1,.12),NK)@rot('Z',.05*q*s(1,.30),NK);K['hals']=H;K['kopf']=H@rot('Z',kopfw*q*s(1,.36),hd)@rot('X',.035*q*s(2,.1),hd)@rot('Y',.05*q*s(1,.2),hd)
        if kiefer:K['kiefer']=K['kopf']@rot(tuple(np.array(M.to_3x3()@V((1,0,0)))),-maul*(.5+.5*s(1,.55))-k.get('bruell',0)*zuck(tau,.62,.07),KP)
        for i,o in enumerate(OH):K[f'ohr{i}']=K['kopf']@rot('X',-.38*sum(zuck(tau,z,.03) for z in((.22,.80),(.70,))[i]),o)
        schweif(K,K['rumpf'],'sw',SW,am,s,1,heb);k['mehr'](tau,K,s) if 'mehr' in k else 0
    return dict(T=T_,licht=licht,richt=richt,KN=KN,pose=pose,brust=(A(*brust[1])*.6+A(*brust[0])*.4,.95,k.get('blaeh',.028)),**{a:b for a,b in k.items() if a in('zu','extra','namen','nebel','vorher','dampf','zuhaar')})
R1=(9,-10,2.6);R2=(4.5,-10,2.4)
def hundeart(T_,akz,k_=1.35):
    fu=T_.fu;SW=[(0,.85,.45),(.42,1.35,.42),(.95,1.20,.62),(1.05,.75,1.0),(.92,.52,1.45)] if fu else [(0,.85,.5),(.30,1.25,.55),(.62,1.30,.85),(.72,1.15,1.2)];NK=A(0,-.24,1.85);M=T_.kopfM;w=lambda p:np.array(M@V(p));OH=[w((s*.28,.10,.36)) for s in(-1,1)]
    KN=[('rumpf',A(0,.42,.62),A(0,-.16,1.45),.50),('hals',A(0,-.2,1.55),A(0,-.3,1.85),.34),('kopf',w((0,.1,.0)),w((0,.05,.35)),.50),('kopf',w((0,-.25,-.05)),w((0,-.80,-.18)),.28)]+[('fest',A(k*.22,-.52,.1),A(k*.21,-.42,.95),.17) for k in(-1,1)]+[('fest',A(k*.46,-.35,.1),A(k*.4,.4,.3),.24) for k in(-1,1)]+[(f'ohr{i}',OH[i],w(((2*i-1)*.42,.10,.90 if fu else .68)),.20) for i in(0,1)]+kette_kn('sw',SW,.30 if fu else .24)
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,.012*s());K['hals']=K['rumpf']@rot('Z',.10*s(1,.22),NK)@rot('Y',.07*s(1,.05),NK);K['kopf']=K['rumpf']@rot('Z',.20*s(1,.22),NK)@rot('Y',.16*s(1,.05),NK)@rot('X',.04*s(2,.2),NK);schweif(K,K['rumpf'],'sw',SW,.13 if fu else .16,s,1 if fu else 2,.5 if fu else .2)
        for i in(0,1):K[f'ohr{i}']=K['kopf']@rot('X',-.38*sum(zuck(tau,z,.03) for z in((.22,.80),(.70,))[i]),OH[i])
    return dict(T=T_,licht=KLEIN(akz,k_),richt=R2,KN=KN,pose=pose,brust=(A(0,-.1,1.0),.75,.035))
@art
def fuchs():import begleiter3;T_,s_,akz,_=begleiter3.fuchs();T_.fu=1;return hundeart(T_,akz)
@art
def welpe():import begleiter3;T_,s_,akz,_=begleiter3.welpe();T_.fu=0;return hundeart(T_,akz,2.3)
def wolfsbau(T_,licht,g=1.0,**k):
    F=[(.52*g,-1.86,.10,.52*g,-1.50,.95,.26*g),(-.52*g,-.74,.10,-.52*g,-.58,.95,.26*g),(.47*g,.86,.10,.47*g,.90,.95,.26*g),(-.47*g,1.95,.10,-.47*g,1.70,.95,.26*g)]
    return vier(T_,licht,R1,((0,1.25,2.05),(0,.1,2.0),.55*g),((0,.1,2.0),(0,-1.1,2.0),.70*g),((0,-1.45,2.38),(0,-2.05,2.72),.46*g),((0,.1,0),(0,-1.05,-.05),.42),((0,-.15,-.42),(0,-.80,-.52),.13,(0,.0,-.28)),F,k.pop('SW',[(0,1.62,2.22),(0,2.0,2.22),(-.10,2.45,1.90),(-.25,2.85,1.55),(-.40,3.15,1.42)]),k.pop('ohren',(.27,.12,.34,.40,.18,.78,.15)),**k)
@art
def wolf():import wolf3;return wolfsbau(wolf3.wolf3(.024),GROSS('#7ab0ff'))
@art
def baer():import entwurf6;T_=entwurf6.baer()[0];return wolfsbau(T_,GROSS('#8ab8ff',1.9),1.45,SW=[(0,1.70,2.20),(0,1.95,2.15)],ohren=(.36,.10,.30,.37,.10,.52,.14),am=.02,atem=.030,bruell=.16,maul=.05)
def katzenbau(art_,licht):
    import katze3;T_=katze3.katze3(.023,art=art_);F=[(.55,-2.30,.10,.55,-1.95,.80,.28),(-.55,-.65,.10,-.55,-.50,.80,.28),(.50,.95,.10,.50,1.15,.75,.26),(-.50,2.2,.10,-.50,2.1,.85,.26)]
    return vier(T_,licht,R1,((0,1.3,1.98),(0,.1,1.9),.58),((0,.1,1.9),(0,-1.1,1.95),.76),((0,-1.5,2.28),(0,-2.05,2.56),.46),((0,.1,.02),(0,-.62,-.02),.50),((0,-.10,-.45),(0,-.48,-.62),.16,(0,.08,-.22)),F,[(0,1.72,2.12),(0,2.2,1.80),(.12,2.75,1.15),(.32,3.25,.85),(.55,3.62,1.10),(.58,3.70,1.45)],(.31,.14,.26,.36,.17,.42,.10),maul=.05,bruell=.16,am=.10,swr=.20)
@art
def tiger():return katzenbau('tiger',GROSS('#90b4ff',1.85))
@art
def panther():return katzenbau('panther',('#9a70ff',dict(gross=1.1,k=2.5,kalt='#90a0d0',warm='#ffecd8')))
def pferdebau(T_,licht):
    F=[(.36,-1.12,.06,.36,-1.02,1.05,.20),(.41,1.08,.06,.41,1.25,1.10,.22),(-.41,2.06,.06,-.41,1.95,1.12,.22)];SW=[A(0,1.72,2.80),A(.02,2.12,2.45),A(.05,2.36,1.85),A(.10,2.46,1.15)];M=T_.kopfM;w=lambda p:np.array(M@V(p));N0,N1=A(0,-1.15,2.8),A(0,-1.62,3.45);hd=w((0,.15,-.05));KV=A(-.42,-2.0,1.86);OH=[w((s*.12,.10,.22)) for s in(-1,1)]
    KN=[('rumpf',A(0,1.1,2.6),A(0,.1,2.4),.58),('brust',A(0,.1,2.4),A(0,-1.0,2.45),.62),('h0',A(0,-1.25,2.95),A(0,-1.6,3.42),.42),('hals',A(0,-1.66,3.5),A(0,-2.0,4.05),.34),('kopf',w((0,.05,-.02)),w((0,-1.1,-.05)),.34),('vr',A(-.42,-2.02,1.70),A(-.42,-1.86,.92),.24)]+[('fest',A(x,y,z),A(x2,y2,z2),r_) for x,y,z,x2,y2,z2,r_ in F]+kette_kn('sw',SW,.26)+[(f'ohr{i}',OH[i],w(((2*i-1)*.16,.14,.52)),.09) for i in(0,1)]
    def pose(tau,K,s):
        ni=zuck(tau,.60,.05)+.7*zuck(tau,.74,.045);K['rumpf']=ver(0,0,.018*s(1,.05));K['brust']=ver(0,0,.026*s());H=K['brust']@rot('X',.030*s(1,.12)-.05*ni,N0)@rot('Z',.04*s(1,.3),N0);K['h0']=H;H=H@rot('X',.035*s(1,.18)-.05*ni,N1)@rot('Z',.05*s(1,.34),N1);K['hals']=H;K['kopf']=H@rot('X',.04*s(1,.28)-.09*ni,hd)@rot('Z',.08*s(1,.38),hd);K['vr']=K['brust']@rot('X',.10+.16*s(1,.55)+.10*zuck(tau,.35,.06),KV)@ver(0,0,0);schweif(K,K['rumpf'],'sw',SW,.13,s,1,.35,.12,.35)
        for i,o in enumerate(OH):K[f'ohr{i}']=K['kopf']@rot('X',-.30*sum(zuck(tau,z,.03) for z in((.22,.86),(.40,))[i]),o)
    return dict(T=T_,licht=licht,richt=R1,KN=KN,pose=pose,brust=(A(0,-.6,2.4),.95,.022))
@art
def blutross():import entwurf5;return pferdebau(entwurf5.blutross()[0],('#ff5a50',dict(gross=1.1,k=2.1,kalt='#a0b4e0',warm='#ffeedd')))
@art
def ross():import pferd3;return pferdebau(pferd3.pferd3(.024),('#8a78ff',dict(gross=1.1,k=2.4,kalt='#a0b0e0',warm='#ffe4cc')))

# ---------- Drachen ----------
def drachenbau(T_,licht,richt,SW,NK,hd,KP,koerper,fluegel,am=.075,**k):
    KN=koerper+kette_kn('sw',SW,.28)
    for i,s_ in((0,-1),(1,1)):S0,E,H,FI=[[(s_*p[0],*p[1:]) for p in q] if hasattr(q[0],'__len__') else (s_*q[0],*q[1:]) for q in fluegel];KN+=[(f'fa{i}',A(*S0),A(*E),.22),(f'fb{i}',A(*E),A(*H),.24)]+[(f'fc{i}',A(*H)*.94+A(*p)*.06,A(*p),.44) for p in FI]
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,.03*s(1,.05));K['brust']=ver(0,0,.045*s());H=K['brust']@rot('X',.075*s(1,.12),NK)@rot('Z',.08*s(1,.30),NK);K['hals']=H;K['kopf']=H@rot('Z',.15*s(1,.38),hd)@rot('X',.06*s(1,.25),hd);K['kiefer']=K['kopf']@rot('X',k.get('mz',-1)*.10*(.5+.5*s(1,.3)),KP);schweif(K,K['rumpf'],'sw',SW,am,s,1,.5)
        for i,s_ in((0,-1),(1,1)):S0,E,H_=[(s_*q[0],*q[1:]) for q in fluegel[:3]];K[f'fa{i}']=K['brust']@rot('Y',-s_*.15*s(1,.10),S0);K[f'fb{i}']=K[f'fa{i}']@rot('Y',-s_*.13*s(1,.20),E);K[f'fc{i}']=K[f'fb{i}']@rot('Y',-s_*.17*s(1,.31),H_)
    return dict(T=T_,licht=licht,richt=richt,KN=KN,pose=pose,brust=(A(0,-.7,2.3),1.1,k.get('blaeh',.020)),blinzeln=False,**{a:b for a,b in k.items() if a=='nebel'})
@art
def knochen():# Knochendrache mit Seelennebel im Brustkorb
    import knochen3;T_=knochen3.knochen3();F=[('fest',A(x,y,1.45),A(x,y2,.2),.30) for x,y,y2 in((1.22,-.45,-1.45),(-1.22,.05,-.72),(1.05,1.05,1.8),(-1.05,1.55,2.6))]
    KO=[('rumpf',A(0,1.5,2.45),A(0,.2,2.6),.60),('brust',A(0,.2,2.6),A(0,-1.2,2.4),.75),('hals',A(0,-1.55,2.85),A(.10,-3.0,3.6),.34),('kopf',A(.36,-4.1,3.35),A(1.15,-5.25,3.2),.46),('kopf',A(.36,-4.1,3.5),A(.0,-3.0,4.3),.40),('kiefer',A(.45,-4.35,2.85),A(1.05,-5.15,2.62),.16)]+F
    return drachenbau(T_,('#7ae0c8',dict(gross=1.4,k=1.6,z=(0,0,2.4),kalt='#8ab0d0',warm='#ffe8d0')),R1,[(0,1.75,2.40),(0,2.6,2.02),(.18,3.5,1.42),(.70,4.4,.90),(1.5,4.95,.62),(2.4,4.95,.82)],A(0,-1.45,2.78),A(.27,-3.6,3.45),(.36,-4.0,3.05),KO,((.62,-.45,2.95),(1.45,.55,4.05),(2.15,-.45,5.55),[(3.8,.4,7.6),(5.2,1.2,6.5),(5.0,2.3,5.0),(3.8,3.1,3.8)]),blaeh=0.,nebel=lambda f,z,b,tau,K:geisternebel(f,z,b,R1,70,T_.quellen,FE.SEELE,dichte=5,st=1.3*(1+.28*sin(T2*tau))))
def drache_(a):
    import drache3;T_=drache3.drache3(a,.030);FEU=a=='feuer';M=T_.kopfM;w=lambda p:np.array(M@V(p));SW=[(0,2.1,2.28),(0,3.0,1.80),(.22,3.95,1.22),(.75,4.75,.80),(1.55,5.15,.62),(2.25,5.0,.85)]
    F=[('fest',A(x,y,.10),A(x,y2,.95),.30) for x,y,y2 in((.98,-1.5,-1.05),(-.98,-.72,-.45),(.84,1.35,1.35),(-.84,2.25,2.1))];h=[A(0,-1.55,2.95),A(0,-2.15,3.35),A(.05,-2.85,3.68)] if FEU else [A(0,-1.5,2.95),A(0,-1.95,3.45),A(0,-2.25,4.15)]
    KO=[('rumpf',A(0,1.6,2.4),A(0,.2,2.4),.62),('brust',A(0,.2,2.4),A(0,-1.1,2.35),.85),('hals',h[0],h[1],.46),('hals',h[1],h[2],.40),('kopf',w((0,.35,0)),w((0,-1.2,-.05)),.42),('kiefer',w((0,-.10,-.42)),w((0,-1.05,-.62)),.15)]+F
    FL=((.50,-.35,3.05),(1.30,.45,3.75),(1.95,-.35,5.05),[(2.75,.85,7.6),(4.35,1.75,6.45),(4.65,2.95,4.55),(3.35,3.45,2.85)])
    return drachenbau(T_,('#ff8a50' if FEU else '#7ac0ff',dict(gross=1.35,k=1.6,z=(0,0,2.4),kalt='#8ab0d8',warm='#ffe8d0')),R1,SW,A(0,-1.45,2.78),w((0,.45,-.05)),tuple(w((0,.05,-.25))),KO,FL,mz=1)
@art
def eisdrache():return drache_('eis')
@art
def feuerdrache():return drache_('feuer')
@art
def adler():# Sturmadler: Flügel heben sich, Kopf dreht ruckartig
    import vogel3;T_=vogel3.vogel3(.026);M=T_.kopfM;w=lambda p:np.array(M@V(p));NK=A(0,-1.45,3.5);KN=[('rumpf',A(0,.7,2.6),A(0,-.9,2.95),.74),('hals',A(0,-1.35,3.45),A(0,-1.62,4.1),.46),('kopf',w((0,.1,0)),w((0,-.7,-.08)),.40)]+[('fest',A(x,y,.08),A(x,y2,1.5),.30) for x,y,y2 in((.55,-.2,.1),(-.55,.42,.6))]
    def zu(o,c,lo,hi):
        if abs(c[0])>.75 and c[2]>2.4:return 'fl1' if c[0]>0 else 'fl0'
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,.03*s());dr=.16*(zuck(tau,.25,.10)-zuck(tau,.70,.12));K['hals']=K['rumpf']@rot('X',.04*s(1,.1),NK);K['kopf']=K['hals']@rot('Z',dr*1.6,NK)@rot('Y',dr*.8,NK)
        for i,k in((0,-1),(1,1)):K[f'fl{i}']=K['rumpf']@rot('Y',-k*(.10+.13*s(1,.2)),(k*.55,-.6,3.2))@rot('Z',k*.05*s(1,.35),(k*.55,-.6,3.2))
    return dict(T=T_,namen=['fl0','fl1'],licht=GROSS('#90c0ff',1.7,1.25),richt=R1,KN=KN,pose=pose,zu=zu,zuhaar=True,brust=(A(0,-.6,2.8),1.,.02),blinzeln=False)

# ---------- Begleiter ----------
@art
def eule():
    import begleiter3;T_,s_,akz,_=begleiter3.eule();NK=A(0,-.02,2.1);KN=[('fest',A(-1,0,.1),A(1,0,.1),.5),('fest',A(-.35,-.55,.62),A(.35,-.55,.62),.20),('rumpf',A(0,.05,1.0),A(0,.05,1.75),.66),('kopf',A(0,-.05,2.35),A(0,-.05,2.8),.60)]
    def pose(tau,K,s):g=lambda x:.5+.5*math.tanh(3.2*sin(T2*x))/math.tanh(3.2);d=g(tau)-.5;K['rumpf']=ver(0,0,.014*s());K['kopf']=K['rumpf']@rot('Z',.80*d,NK)@rot('Y',.34*(zuck(tau,.62,.09)-.6*zuck(tau,.12,.08)),NK)@ver(0,0,.02*s(2,.3))
    return dict(T=T_,licht=KLEIN(akz),richt=R2,KN=KN,pose=pose,brust=(A(0,0,1.5),.8,.030))
@art
def geist():# Laternengeist: schwebt, Saum weht, Laterne pendelt
    import begleiter4;T_,s_,akz,_=begleiter4.geist();NK=A(0,0,2.1);KN=[('rumpf',A(0,.1,1.35),A(0,.05,2.0),.55),('kopf',A(0,0,2.4),A(0,.05,2.9),.55),('saum',A(0,.15,1.05),A(0,.18,.60),.62),('arm0',A(-.55,-.15,1.88),A(-.90,-.55,1.68),.22),('arm1',A(.55,-.15,1.88),A(.90,-.55,1.70),.22),('lampe',A(.98,-.72,1.50),A(.98,-.72,.90),.30)]
    def pose(tau,K,s):fl=ver(.03*s(1,.25),0,.10*s());K['rumpf']=fl@rot('Y',.05*s(1,.1),(0,0,1.8));K['kopf']=K['rumpf']@rot('Z',.20*s(1,.2),NK)@rot('Y',.10*s(1,.35),NK);K['saum']=fl@rot('Y',.10*s(1,.30),(0,.1,1.5))@rot('X',.06*s(1,.05),(0,.1,1.5));K['arm0']=K['rumpf']@rot('Y',.16*s(1,.40),(-.45,0,1.95));K['arm1']=K['rumpf']@rot('Y',-.10*s(1,.15),(.45,0,1.95));K['lampe']=K['arm1']@rot('Y',.24*s(1,.40),(.98,-.72,1.62))@rot('X',.10*s(1,.15),(.98,-.72,1.62))
    def extra(o,P,Y,tau):t_=np.clip(1.75-P[:,2],0,1.2)*(P[:,0]<.72);Y=Y.copy();Y[:,0]+=t_*.060*np.sin(T2*tau-P[:,2]*3.2+P[:,1]*1.5);Y[:,1]+=t_*.045*np.sin(T2*tau*2-P[:,2]*4.0+P[:,0]*2.);return Y
    return dict(T=T_,licht=KLEIN(akz,1.35),richt=R2,KN=KN,pose=pose,extra=extra,nebel=lambda f,z,b,tau,K:geisternebel(f,z,b,R2,70,[(q[0]+.03*sin(T2*(tau-.25)),q[1],q[2]+.10*sin(T2*tau),*q[3:]) for q in T_.nebel],FE.EIS,h=.034,n=75,dichte=3.2,st=.8,funken=.3,auf=-1.2))
@art
def knochenkatze():
    import begleiter4;T_,s_,akz,_=begleiter4.knochenkatze();SW=kurve([(0,.62,.40),(.25,.98,.20),(.72,1.02,.14),(1.02,.62,.16),(1.05,.12,.24),(.96,-.12,.52)],6);NK=A(0,-.10,1.85);KN=[('rumpf',A(0,.62,.50),A(0,.02,1.50),.42),('hals',A(0,-.05,1.65),A(0,-.14,1.92),.20),('kopf',A(0,-.3,2.2),A(0,-.35,2.6),.45)]+[('fest',A(k*.24,-.46,.08),A(k*.32,-.05,.75),.13) for k in(-1,1)]+[('fest',A(k*.36,-.15,.06),A(k*.36,.42,.12),.15) for k in(-1,1)]+kette_kn('sw',[tuple(p) for p in SW],.16)
    def zu(o,c,lo,hi):
        if c[2]>2.02 and c[1]<.35:return 'kopf'
    def pose(tau,K,s):
        ra=zuck(tau,.66,.012)-zuck(tau,.69,.012)+zuck(tau,.72,.012);K['rumpf']=ver(0,0,.010*s());K['hals']=K['rumpf']@rot('Z',.10*s(1,.2),NK)@rot('Y',.08*s(1,.05),NK);K['kopf']=K['rumpf']@rot('Z',.22*s(1,.2)+.10*ra,NK)@rot('Y',.20*s(1,.05),NK)@rot('X',.05*s(2,.2),NK);M=K['rumpf']
        for i in range(len(SW)-1):M=M@rot('Z',(.03+.05*i)*s(1,.09*i),SW[i]);K[f'sw{i}']=M@ver(0,0,.04*max(0,i-2)*(1+s(1,.3)))
    return dict(T=T_,licht=KLEIN(akz,1.4),richt=R2,KN=KN,pose=pose,zu=zu,nebel=lambda f,z,b,tau,K:geisternebel(f,z,b,R2,70,T_.nebel,FE.SEELE,h=.036,n=70,dichte=3.2,st=.8*(1+.2*sin(T2*tau)),funken=.3))
@art
def phoenix():
    import begleiter4;T_,s_,akz,_=begleiter4.phoenix();NK=A(0,-.16,2.12);KN=[('rumpf',A(0,.10,1.2),A(0,-.05,1.85),.58),('hals',A(0,-.12,2.0),A(0,-.18,2.2),.36),('kopf',A(0,-.24,2.45),A(0,-.26,2.65),.44),('fest',A(-.3,0,.72),A(.3,0,.72),.20)]
    def zu(o,c,lo,hi):
        if hi[2]<1.35 and hi[0]-lo[0]>1.2 and c[1]<.6 or hi[2]<.98 and lo[1]<.4 or(abs(c[0])>.9 and c[2]<1.0 and hi[2]<1.35):return 'fest'
        if c[1]>.95 and c[2]<1.4:return 'schw'
        if abs(c[0])>.42 and c[2]>1.45 and(lo[0]>.1 or hi[0]<-.1):return 'fl1' if c[0]>0 else 'fl0'
        if c[2]>2.6 and abs(c[0])<.4:return 'kopf'
    def pose(tau,K,s):
        fl=zuck(tau,.56,.030)+zuck(tau,.64,.030)+zuck(tau,.72,.030);K['rumpf']=ver(0,0,.018*s()+.06*fl)@rot('X',.03*s(1,.1),(0,0,1.0));K['hals']=K['rumpf']@rot('Z',.12*s(1,.2),NK);K['kopf']=K['rumpf']@rot('Z',.30*s(1,.2),NK)@rot('Y',.18*s(1,.05),NK)@rot('X',.05*s(2,.1),NK);K['schw']=K['rumpf']@rot('X',.05*s(1,.25)+.08*fl,(0,.8,1.12))@rot('Z',.06*s(1,.4),(0,.8,1.12))
        for i,k in((0,-1),(1,1)):K[f'fl{i}']=K['rumpf']@rot('Y',-k*(-.10+.14*s(1,.3)-.50*fl),(k*.42,-.08,1.72))@rot('Z',k*.08*s(1,.45),(k*.42,-.08,1.72))
    return dict(T=T_,namen=['fl0','fl1','schw'],licht=KLEIN(akz),richt=R2,KN=KN,pose=pose,zu=zu,zuhaar=True,brust=(A(0,-.1,1.45),.75,.030))
@art
def koloss():# Boss-Figur auf dem Sockel: schwerer Atem, Arme, glühender Kern
    import begleiter4;T_,s_,akz,_=begleiter4.koloss();NK=A(0,-.30,2.2);KN=[('rumpf',A(0,0,1.1),A(0,0,1.9),.6),('kopf',A(0,-.36,2.3),A(0,-.36,2.6),.36)]
    def zu(o,c,lo,hi):
        if c[2]<.60 or hi[2]<.80 or c[2]<.76 and abs(c[0])<.5:return 'fest'
        if c[2]>2.12 and abs(c[0])<.62 and c[1]<.12:return 'kopf'
        if abs(c[0])>.62:return 'arm1' if c[0]>0 else 'arm0'
        return 'rumpf'
    def pose(tau,K,s):
        st=zuck(tau,.62,.06);K['rumpf']=ver(0,0,.030*s())@rot('Z',.05*s(1,.2),(0,0,1));K['kopf']=K['rumpf']@rot('Z',.20*s(1,.32),NK)@rot('X',.06*s(1,.1)-.10*st,NK)
        for i,k in((0,-1),(1,1)):K[f'arm{i}']=K['rumpf']@rot('X',.09*s(1,.15+.35*i)+.10*st,(k*.70,0,2.0))@rot('Y',-k*.06*(1+s(1,.05)),(k*.70,0,2.0))
    return dict(T=T_,namen=['arm0','arm1'],licht=KLEIN(akz,1.4),richt=R2,KN=KN,pose=pose,zu=zu)
@art
def fledermaus():# flattert auf der Stelle
    import entwurf5;T_,*_=entwurf5.fledermaus();NK=A(0,-.05,2.05);KN=[('rumpf',A(0,.03,1.25),A(0,0,1.90),.44),('kopf',A(0,-.10,2.35),A(0,-.12,2.65),.44)]
    for i,k in((0,-1),(1,1)):S0,E,W_=A(k*.42,.05,1.96),A(k*.90,.16,1.80),A(k*1.35,.02,2.62);KN+=[(f'fa{i}',S0,E,.20),(f'fa{i}',E,W_,.22)]+[(f'fb{i}',W_*.94+A(k*x,y,z)*.06,A(k*x,y,z),.30) for x,y,z in((1.95,.05,3.25),(2.45,.12,2.10),(1.95,.10,1.12))]+[(f'fa{i}',A(k*.95,.12,1.6),A(k*1.05,.10,.85),.22)]
    def pose(tau,K,s):
        f=2;K['rumpf']=ver(.03*s(1,.2),0,.09*s(f,.55)+.05*s())@rot('X',.06*s(1,.1),(0,0,1.7));K['kopf']=K['rumpf']@rot('Z',.18*s(1,.2),NK)@rot('Y',.12*s(1,.05),NK)
        for i,k in((0,-1),(1,1)):K[f'fa{i}']=K['rumpf']@rot('Y',-k*.38*s(f,.05),(k*.38,.02,1.98));K[f'fb{i}']=K[f'fa{i}']@rot('Y',-k*.34*s(f,.17),(k*1.33,.02,2.55))
    return dict(T=T_,licht=KLEIN('#ff5a50',1.6),richt=R2,KN=KN,pose=pose,brust=(A(0,0,1.6),.5,.02))
@art
def yeti():# wirft den Schneeball hoch und fängt ihn
    import entwurf6;T_,*_=entwurf6.yeti();NK=A(0,-.06,1.75);KN=[('fest',A(-.45,.2,.10),A(.45,.2,.10),.50),('rumpf',A(0,.05,.75),A(0,.05,1.50),.70),('kopf',A(0,-.10,2.0),A(0,-.12,2.6),.62)]+[('fest',A(k*.34,-.42,.20),A(k*.46,-.95,.22),.26) for k in(-1,1)]+[('arme',A(k*.80,-.50,1.06),A(k*.36,-.84,1.10),.22) for k in(-1,1)]
    def zu(o,c,lo,hi):
        if hi[2]<.62:return 'fest'
        if np.linalg.norm(c-A(0,-1.02,1.16))<.10 and hi[0]-lo[0]>.4:return 'ball'
        if c[1]<-.75 and .9<c[2]<1.4:return 'arme'
    def pose(tau,K,s):
        t=(tau-.50)/.34;h=4*t*(1-t) if 0<t<1 else 0;ge=zuck(tau,.48,.045)+.7*zuck(tau,.87,.045);wu=zuck(tau,.55,.05);K['rumpf']=ver(0,0,.016*s()-.03*ge);bl=-.22*h;K['kopf']=K['rumpf']@rot('X',.02*s(2,.1)+bl,NK)@rot('Y',.12*s(1,.05)*(1-h),NK)@rot('Z',.10*s(1,.2)*(1-h),NK);dz=-.10*ge+.13*wu;K['arme']=K['rumpf']@ver(0,0,dz);K['ball']=ver(0,0,max(.78*h,dz) if 0<t<1 else dz)@rot('X',1.2*t if 0<t<1 else 0,(0,-1.02,1.16))
    return dict(T=T_,namen=['ball'],licht=KLEIN('#8ad0ff',1.4),richt=(4.5,-10,2.8),KN=KN,pose=pose,zu=zu,brust=(A(0,-.1,1.1),.8,.030))
@art
def skorpion():# Schwanz lauert und sticht, Scheren schnappen
    import entwurf6;T_,*_=entwurf6.skorpion();SW=[(0,2.1,1.58),(0,2.35,1.62),(0,2.95,2.10),(0,3.0,2.85),(0,2.72,3.55),(0,2.12,4.12),(0,1.35,4.42),(0,.62,4.45),(0,-.10,4.30),(0,-.48,3.70)]
    KN=[('rumpf',A(0,-1.25,1.45),A(0,1.9,1.55),.80)]+kette_kn('sw',SW,.40)
    for i,k in((0,-1),(1,1)):KN+=[(f'za{i}',A(k*.75,-1.42,1.45),A(k*1.35,-1.95,1.62),.26),(f'sc{i}',A(k*1.28,-2.25,1.58),A(k*1.18,-2.95,1.52),.36),(f'sc{i}',A(k*1.46,-3.15,1.53),A(k*1.56,-3.50,1.57),.20),(f'sc{i}',A(k*1.56,-3.50,1.57),A(k*1.24,-4.02,1.62),.16),(f'fi{i}',A(k*.92,-3.20,1.48),A(k*.80,-3.44,1.46),.13),(f'fi{i}',A(k*.80,-3.44,1.46),A(k*.98,-3.86,1.48),.11)]
    for y,o in((-.95,-1.25),(-.45,-.35),(.10,.60),(.60,1.55)):KN+=[('fest',A(k*2.42,y+o*1.12,.06),A(k*2.15,y+o*.9,1.0),.20) for k in(-1,1)]
    def pose(tau,K,s):
        st=zuck(tau,.60,.045);aus=zuck(tau,.48,.07);K['rumpf']=ver(0,0,.035*s()-.05*st);M=K['rumpf']
        for i in range(len(SW)-1):M=M@rot('X',(.020*s(1,.06*i)-.035*aus+.075*st*(1 if i<6 else .6)),SW[i])@rot('Z',.030*s(1,.2+.05*i),SW[i]);K[f'sw{i}']=M
        for i,k in((0,-1),(1,1)):K[f'za{i}']=K['rumpf']@rot('Z',k*.10*s(1,.15+.4*i),(k*.62,-1.35,1.42))@rot('X',.05*s(1,.3),(k*.62,-1.35,1.42));K[f'sc{i}']=K[f'za{i}']@rot('Z',-k*.12*s(1,.3+.4*i),(k*1.35,-1.95,1.62))@rot('X',.08*s(1,.1+.5*i),(k*1.35,-1.95,1.62));K[f'fi{i}']=K[f'sc{i}']@rot('Z',-k*(.16+.16*s(2,.2+.3*i)),(k*1.02,-3.05,1.48))
    return dict(T=T_,licht=('#ff9a50',dict(gross=1.2,k=1.9,kalt='#a0b4e0',warm='#ffeedd')),richt=(9,-10,3.2),KN=KN,pose=pose,brust=(A(0,.4,1.5),1.2,.012))

# ---------- Maschinen: Teile drehen sich als Ganzes (Kennung 'kn' an den Bauteilen) ----------
def achse(o):M=np.array(o.matrix_world);return M[:3,3].copy(),nm(M[:3,2])
def teile(vor):return {o['kn']:achse(o) for o in bpy.data.objects if 'kn' in o and o.type=='EMPTY'}
@art
def krabbe():
    import entwurf6;T_,*_=entwurf6.krabbe();bpy.context.view_layer.update();TE_=teile(0);BM=np.array(T_.B.matrix_world);w=lambda *p:BM[:3,:3]@A(*p)+BM[:3,3];KN=[('rumpf',w(-.8,0,.1),w(.8,0,.1),.80),('rumpf',w(0,.3,.5),w(0,.3,1.2),.5)]
    for i,k in((0,-1),(1,1)):KN+=[(f'sc{i}',w(k*1.36,-1.0,.30),w(k*1.36,-1.3,.32),.22)]
    for y,o in((-.12,-.18),(.22,.10),(.52,.42)):KN+=[('fest',w(k*1.92,y+o*1.05,-.84),w(k*1.78,y+o*.9,-.10),.18) for k in(-1,1)]
    def pose(tau,K,s):
        st=abs(sin(T2*2*tau));K['rumpf']=ver(.03*s(1,.1),0,.030*s(2,.1))@rot('Y',.04*s(1,.05),(0,0,.9))
        for n,(c,z) in TE_.items():
            if n[:2]=='zr':K[n]=K['rumpf']@rot(tuple(z),T2*tau*(1 if n[2] in'02' else -1)/(1 if n[2]!='1' else 1),c)
            if n[:2]=='au':k=2*int(n[2])-1;K[n]=K['rumpf']@rot('Z',.28*s(1,.2+.12*int(n[2])),c-z*.1)@rot('X',.12*s(2,.1),c)
        for i,k in((0,-1),(1,1)):c=w(k*1.0,-.5,.05);K[f'sc{i}']=K['rumpf']@rot('X',-.10*s(1,.1+.5*i)-.12*zuck(tau,.55+.2*i,.05),c)@rot('Z',k*.08*s(1,.3),c)
    return dict(T=T_,namen=list(TE_),licht=KLEIN('#ffb060',1.45),richt=(4.5,-10,2.8),KN=KN,pose=pose,blinzeln=False,dampf=[(tuple(w(0,.28,1.36)),.13),(tuple(w(.42,.34,1.26)),.07)])
@art
def flug():
    import entwurf5;T_,*_=entwurf5.flug();bpy.context.view_layer.update();TE_=teile(0);KN=[('rumpf',A(0,-1,1.5),A(0,1,1.5),1.)]
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,.14+.09*s())@rot('X',.030*s(1,.2),(0,0,1.5))@rot('Y',.045*s(1,.4),(0,0,1.5))
        for n,(c,z) in TE_.items():K[n]=K['rumpf']@rot(tuple(z),T2*tau*(1 if n[-1]=='0' else -1),c)
    return dict(T=T_,namen=list(TE_),licht=GROSS('#ff5ad0',1.9,1.0),richt=R1,KN=KN,pose=pose,zu=lambda o,c,lo,hi:'rumpf',blinzeln=False)
@art
def drohne():
    import entwurf5;T_,*_=entwurf5.drohne();bpy.context.view_layer.update();TE_=teile(0);KN=[('rumpf',A(0,0,1.5),A(0,0,2.),1.)];C=A(0,0,1.75)
    def pose(tau,K,s):
        dr=zuck(tau,.62,.10);K['rumpf']=ver(.05*s(1,.2),0,.09*s())@rot('Z',.22*s(1,.15),C)@rot('Y',.10*s(1,.3)+.22*dr,C)@rot('X',.05*s(2,.1),C)
        for n,(c,z) in TE_.items():K[n]=K['rumpf']@rot(tuple(z),T2*tau*(3 if n[-1]=='0' else -3),c)
    return dict(T=T_,namen=list(TE_),licht=KLEIN('#ff5ad0',1.5),richt=R2,KN=KN,pose=pose,zu=lambda o,c,lo,hi:'rumpf')
@art
def dampfross():
    import gefaehrt3;T_=gefaehrt3.gefaehrt3();bpy.context.view_layer.update();TE_=teile(0);KN=[('rumpf',A(0,-1,1.8),A(0,1.5,1.8),1.)]
    def zu(o,c,lo,hi):
        if hi[2]<2.55 and lo[2]<.45:return 'fest'
        if(np.hypot(c[1]-1.45,c[2]-1.22)<1.2 and abs(abs(c[0])-1.22)<.22 and hi[0]-lo[0]<.6)or(np.hypot(c[1]+2.25,c[2]-1.02)<1.05 and abs(c[0])<.30 and hi[1]<-1.2 and hi[2]<2.1):return 'fest'
        return 'rumpf'
    def pose(tau,K,s):
        K['rumpf']=ver(0,0,.014*s(9)+.010*s(2))@rot('X',.006*s(3),(0,1.4,1.2))
        for n,(c,z) in TE_.items():K[n]=K['rumpf']@rot(tuple(z),T2*tau*(1 if n[-1]!='1' else -1),c)
    return dict(T=T_,namen=list(TE_),licht=('#ffb060',dict(gross=1.15,k=1.8,z=(0,0,2.),kalt='#a0b4e0',warm='#ffeedd')),richt=R1,KN=KN,pose=pose,zu=zu,blinzeln=False,dampf=[((0,1.75,4.45),.26),((1.07,2.50,3.40),.10),((-1.07,2.50,3.40),.10)])
def dampfwolken(f,ziel,br,richt,linse,quellen,tau,farbe=(214,220,228)):# weiche Wolken aus den Schloten, nahtlose Schleife
    import cv2,feuer as FE
    a=cv2.imread(f,-1).astype(np.float32)/255;H,W_=a.shape[:2];kam,px=FE.kamera_p(ziel,richt,linse,br*linse/36,max(W_,H),max(W_,H));d=nm(np.array(richt,float));x=nm(np.cross((0,0,1.),d));y=np.cross(d,x);ab=br*linse/36;m=max(W_,H);yy,xx=np.mgrid[0:H,0:W_].astype(np.float32);rg=np.random.default_rng(8);D_=np.zeros((H,W_),np.float32)
    for j,(q,r0) in enumerate(quellen):
        n=9
        for i in range(n):
            u=(tau+i/n+j*.13)%1;p=np.array(q)+np.array((.25*u*r0*4,.75*u**1.4*r0*4,(1.9*u**.8)*r0*4.2))-np.array(ziel);t=ab-p@d;cx,cy=W_/2+(p@x)/t*ab/br*m,H/2-(p@y)/t*ab/br*m;R=(r0*(.55+2.0*u))/t*ab/br*m;st=min(1,u*7)*(1-u)**1.35*.75
            for v in range(5):ox,oy=rg.normal(0,.55,2);wi=T2*u*.35*(1 if v%2 else -1);ox,oy=ox*math.cos(wi)-oy*math.sin(wi),ox*math.sin(wi)+oy*math.cos(wi);R2_=R*(.55+.12*v);e=np.exp(-(((xx-cx-ox*R)**2+(yy-cy-oy*R)**2)/(R2_*R2_))*1.6)*st*.42;D_=1-(1-D_)*(1-e)
    L=np.clip(D_,0,1)[...,None];s_=np.clip(D_-np.roll(np.roll(D_,-int(m*.012),1),-int(m*.012),0),-1,1)[...,None]*1.6;C=np.clip(np.array(farbe[::-1],np.float32)/255*(.80+s_),0,1);A_=a[...,3:];A2=1-(1-A_)*(1-L);rgb=(C*L+a[...,:3]*A_*(1-L))/np.maximum(A2,1e-3);cv2.imwrite(f,(np.dstack([rgb,A2])*255+.5).astype(np.uint8))

# ---------- Ablauf ----------
D=ART[tier]();T_=D['T'];KN=D['KN'];NAM=list(dict.fromkeys([n for n,*_ in KN]+D.get('namen',[])+['fest']));bpy.context.view_layer.update()
def abst(P,a,b):d=b-a;t=np.clip(((P-a)@d)/max(d@d,1e-9),0,1);return np.linalg.norm(P-a-t[:,None]*d,axis=1)
def gew(P):
    W_=np.zeros((len(P),len(NAM)),'f')
    for n,a,b,r_ in KN:i=NAM.index(n);W_[:,i]=np.maximum(W_[:,i],(r_/(abst(P,a,b)+.03))**7)
    return W_/W_.sum(1,keepdims=True)
kopfM=np.array(getattr(T_,'kopfM',Matrix.Identity(4)));echt=not np.allclose(kopfM,np.eye(4))
def am_kopf(o):
    p=o.parent
    while p:
        if echt and np.allclose(np.array(p.matrix_world),kopfM,atol=1e-4):return True
        p=p.parent
    return False
def ahne(o):# Knochenname, der am Bauteil oder einem übergeordneten Punkt hängt
    while o:
        if 'kn' in o:return o['kn']
        o=o.parent
dg=bpy.context.evaluated_depsgraph_get();TE=[];alt=[o for o in bpy.data.objects if o.type in('MESH','CURVES')];eins=lambda n:np.eye(len(NAM),dtype='f')[[NAM.index(n)]]
def einsn(n):
    if n not in NAM:NAM.append(n);raise SystemExit('Knochen fehlt in KN oder namen: '+n)
    return eins(n)
LAMPEN=[(o,np.array(o.matrix_world)[:3,3]) for o in bpy.data.objects if o.type=='LIGHT']
for o in alt:
    zus=dict(lid=A(*o['lid']) if 'lid' in o else None,glanz=A(*o['glanz']) if 'glanz' in o else None,blink='blink' in o);M=np.array(o.matrix_world);fk=ahne(o) or ('kopf' if am_kopf(o) else None)
    if o.type=='CURVES':
        c=o.data;n=len(c.points);co=np.empty(n*3,'f');c.attributes['position'].data.foreach_get('vector',co);w=co.reshape(-1,3)@M[:3,:3].T+M[:3,3];o.parent=None;o.matrix_world=Matrix.Identity(4)
        if not np.allclose(M[:3,:3],np.eye(3)):s_=np.linalg.norm(M[:3,0]);a=c.attributes['radius'];r=np.empty(n,'f');a.data.foreach_get('value',r);a.data.foreach_set('value',r*s_)
        q=o
    else:
        ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev,preserve_all_data_layers=True,depsgraph=dg);n=len(me.vertices)
        if not n:continue
        co=np.empty(n*3,'f');me.vertices.foreach_get('co',co);co=co.reshape(-1,3);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',co.ravel());lo,hi=co.min(0),co.max(0);g=me.attributes.new('gen','FLOAT_VECTOR','POINT');g.data.foreach_set('vector',((co-lo)/np.maximum(hi-lo,1e-6)).astype('f').ravel());w=co@M[:3,:3].T+M[:3,3];q=bpy.data.objects.new('t',me);bpy.context.scene.collection.objects.link(q);q.visible_diffuse=o.visible_diffuse;q.visible_glossy=o.visible_glossy;q.visible_shadow=o.visible_shadow;q.hide_render=o.hide_render
    q['kr']=1 if 'kr' in o else 0;c_=(w.min(0)+w.max(0))/2
    if zus['lid'] is not None or zus['glanz'] is not None:fk=fk or 'kopf'
    if fk=='kopf' and 'kiefer' in NAM and o.type=='MESH' and not (zus['lid'] is not None or zus['glanz'] is not None):n_=lambda k:min(abst(c_[None],a,b)[0]/r_ for m_,a,b,r_ in KN if m_==k);fk='kiefer' if n_('kiefer')<n_('kopf') else 'kopf'
    if not fk and 'zu' in D and (o.type=='MESH' or D.get('zuhaar')):fk=D['zu'](o,c_,w.min(0),w.max(0))
    W_=einsn(fk) if fk else gew(w);TE.append((q,w.astype(float),W_,zus))
for o in alt:
    if o.type=='MESH':bpy.data.objects.remove(o)
for m in bpy.data.materials:# Muster bleiben am Tier haften
    if not m.node_tree:continue
    for nd in[x for x in m.node_tree.nodes if x.type=='TEX_COORD']:
        for aus,nm_ in(('Object','rest'),('Generated','gen')):
            L_=list(nd.outputs[aus].links)
            if L_:at=m.node_tree.nodes.new('ShaderNodeAttribute');at.attribute_name=nm_;[m.node_tree.links.new(at.outputs['Vector'],l.to_socket) for l in L_]
BR=D.get('brust')
def lage(tau):
    K={n:np.eye(4) for n in NAM};s=lambda f=1,ph=0:sin(T2*(f*tau-ph));D['pose'](tau,K,s);D['vorher'](K) if 'vorher' in D else 0;return K
def punkte(tau,nur=None):
    K=lage(tau);Ms=np.stack([K[n] for n in NAM]);zu=max(zuck(tau,.30,.020),zuck(tau,.39,.016)) if D.get('blinzeln',True) else 0;aus=[]
    for q,P,w,z in TE:
        X=P if nur is None else P[::max(1,len(P)//nur)];w_=w if len(w)==1 or nur is None else w[::max(1,len(P)//nur)];X0=X
        if nur is None:
            if z['lid'] is not None and zu>.02:c,ax,s_,w0=z['lid'][:3],z['lid'][3:6],z['lid'][6],z['lid'][7];wi=zu*(w0+.22 if s_>0 else w0-.24)*s_;R=np.array(Matrix.Rotation(wi,3,V(tuple(ax))));X=(P-c)@R.T+c
            if z['glanz'] is not None:X=P if zu<.35 else P.mean(0)+(P-P.mean(0))*.01
            if z['blink'] and zu>.02:c_=P.mean(0);X=P.copy();X[:,2]=c_[2]+(P[:,2]-c_[2])*(1-.92*zu)
        if len(w_)==1:M=Ms[int(w_[0].argmax())];Y=X@M[:3,:3].T+M[:3,3]
        else:
            Y=np.zeros_like(X)
            for b_ in range(w_.shape[1]):
                j=w_[:,b_]>.002
                if j.any():Y[j]+=w_[j,b_][:,None]*(X[j]@Ms[b_,:3,:3].T+Ms[b_,:3,3])
            Y/=np.where(w_>.002,w_,0).sum(1)[:,None];Y=np.asarray(Y)
            if BR:d=X-BR[0];f=np.exp(-(np.linalg.norm(d,axis=1)/BR[1])**2)*(1-w_[:,NAM.index('fest')]);Y+=d*(f*BR[2]*sin(T2*tau))[:,None]
        if 'extra' in D:Y=D['extra'](q,X0 if z['lid'] is None else X,Y,tau)
        aus.append(Y)
    return aus,K
def setzen(tau):
    Q,K=punkte(tau)
    for (q,*_),Y in zip(TE,Q):
        if q.type=='CURVES':q.data.attributes['position'].data.foreach_set('vector',Y.astype('f').ravel());q.data.update_tag()
        else:q.data.vertices.foreach_set('co',Y.astype('f').ravel());q.data.update()
    return K
RAND=np.vstack([np.vstack(punkte(t,4000)[0]) for t in np.arange(0,1,1/8)]);RAND=RAND[RAND[:,2]>-.2];RAND=np.vstack([RAND]+[np.array([q])+np.array((0,r0*2,r0*6.5)) for q,r0 in D.get('dampf',[])])
# ---------- Stufen (STUFE=2|3): Runenkreis, schwebende Kristalle, goldenes Metall, bei Stufe 3 dazu Stern im Kreis, mehr Kristalle und Funken ----------
AKZ=dict(drachenkind='#28d8b0',echse='#58d838',baer='#38b8ff',eule='#a878ff')
def kraeftig(c):import colorsys as cs;h,s,v=cs.rgb_to_hsv(*(int(c[i:i+2],16)/255 for i in(1,3,5)));return '#%02x%02x%02x'%tuple(round(q*255) for q in cs.hsv_to_rgb(h,.78,1))
ST=int(os.environ.get('STUFE','1'));AUS=tier+(f'_s{ST}' if ST>1 else '');ZUS=[]
if ST>1:
    hh=RAND[:,2].max();U_=RAND[RAND[:,2]<hh*.45];cx,cy=(np.percentile(U_[:,0],2)+np.percentile(U_[:,0],98))/2,(np.percentile(U_[:,1],2)+np.percentile(U_[:,1],98))/2;R_=max(.55*hh,min(1.15*hh,1.06*np.percentile(np.hypot(U_[:,0]-cx,U_[:,1]-cy),96)));akz=AKZ.get(tier) or kraeftig(D['licht'][0]);go=mat('#c8902c',.95,.20,.15,9,.8,'#fff0b8',.6,'#3a1c02',.10);lg=leucht(akz,1.9 if ST>2 else 1.5);lg2=leucht('#ffb020',1.9)
    alt_=[T_.m[k] for k in('stahl','rost')+(('dunkel',) if ST>2 else ()) if hasattr(T_,'m') and k in T_.m]
    for q,*_ in TE:
        for i,s_ in enumerate(q.data.materials):
            if s_ in alt_:q.data.materials[i]=go
    vorh=set(bpy.data.objects);w0=leer(T(cx,cy,.03));nur(torus(R_,.030*hh/2.4+.012,lg,w0,None,120,8));nur(torus(R_*.86,.012*hh/2.4+.006,lg2 if ST>2 else lg,w0,None,110,6))
    N_=8 if ST==2 else 7;rn=leer(None,w0)
    for i in range(N_):
        w=i*2*pi/N_;[nur(platte2d(q_,.02,lg2 if ST>2 else lg,.004,rn,T(R_*.93*cos(w),R_*.93*sin(w),.02,pi/2,0,0)@Matrix.Rotation(w+pi/2,4,'Y'))) for q_ in([(-.055*R_,0),(0,.085*R_/1.4),(.055*R_,0),(0,-.085*R_/1.4)],)]
        if ST>2:w2=(i+3)%N_*2*pi/N_;nur(rohr([(R_*.86*cos(w),R_*.86*sin(w),.012),(R_*.86*cos(w2),R_*.86*sin(w2),.012)],.010*hh/2.4+.005,lg,6,rn,None,1))
    bpy.context.view_layer.update()
    ZUS.append((rn,lambda tau,K:Matrix.Translation((cx,cy,.03))@Matrix.Rotation(2*pi*tau/N_,4,'Z')))
    NK_=4 if ST==2 else 7;gk=hh*(.050 if ST==2 else .056);KR=mat(akz,0,.06,.1,6,.6,'#ffffff',.2,'#101018',.05,coat=1.,emi=akz,es=.55 if ST==2 else .8)
    for i in range(NK_):
        o=leer();nur(kristall((0,0,0),gk,gk*3.0,KR,o,(0,0,.3),6,.35,.006));hz=hh*(.34+.16*(i%2)+(.18*((i*3)%7)/7 if ST>2 else 0));ZUS.append((o,lambda tau,K,i=i,hz=hz:T(cx+R_*1.0*cos(2*pi*(tau/NK_+i/NK_)),cy+R_*1.0*sin(2*pi*(tau/NK_+i/NK_)),hz+.05*hh*sin(2*pi*(tau+i/NK_)),.18*sin(2*pi*(tau+i*.3)),.15,2*pi*tau)))
    if ST>2:
        for i in range(16):
            o=leer();nur(kugel((0,0,0),hh*(.008+.007*(i%3)/2),lg2 if i%2 else lg,o,n=8));wq,rq,ph=i*2.4,R_*(.55+.45*((i*5)%8)/8),(i*7%16)/16;ZUS.append((o,lambda tau,K,wq=wq,rq=rq,ph=ph:T(cx+rq*cos(wq+.6*((tau+ph)%1)),cy+rq*sin(wq+.6*((tau+ph)%1)),hh*.95*((tau+ph)%1),0,0,0,max(.02,sin(pi*((tau+ph)%1))))))
    w=np.linspace(0,2*pi,24);RAND=np.vstack([RAND,np.stack([cx+R_*1.06*np.cos(w),cy+R_*1.06*np.sin(w),0*w+hh*.02],1),np.stack([cx+R_*1.04*np.cos(w),cy+R_*1.04*np.sin(w),0*w+hh*(.62 if ST==2 else .78)],1)])
def saum(f):# zarter Grundschleier weg, Schatten läuft zum Rand hin aus
    import cv2
    a=cv2.imread(f,-1).astype(np.float32);H,W_=a.shape[:2];y,x=np.mgrid[0:H,0:W_];rd=np.minimum(np.minimum(x,W_-1-x),np.minimum(y,H-1-y))/(.10*W_);g=float(np.median(np.concatenate([a[:,:3,3].ravel(),a[:,-3:,3].ravel(),a[-3:,:,3].ravel()])))+3
    al=np.clip((a[...,3]-g)*255/(255-g),0,255);dunkel=a[...,:3].max(2)<60;a[...,3]=np.where(dunkel|(al<60),al*np.clip(rd,0,1),al);cv2.imwrite(f,a.astype(np.uint8))
def zusatz(tau,K):
    for o,f_ in ZUS:o.matrix_world=f_(tau,K)
ZIEL,BREITE,VH=rahmen(RAND,D["richt"],70,float(os.environ.get("LUFT",.07)),**(dict(lo=1,hi=1) if 'nebel' in D else {}));BW,BH=(W,round(W*VH/2)*2) if VH<1 else (round(W/VH/2)*2,W);print('gebaut',round(time.time()-T0),'Teile',len(TE),'Ausschnitt',[round(x,2) for x in ZIEL],round(BREITE,2),BW,BH,flush=True)
if __name__=='__main__':
    buehne(D['licht'][0],**D['licht'][1])
    if 'nebel' in D:os.environ['TIEFE']='1';import feuer as FE
    for i in(NUR or range(NF)):
        f=f'bewegt/{AUS}_{i:03d}.png'
        if os.path.exists(f) and not NUR:continue
        tau=i/NF;K=setzen(tau);zusatz(tau,K);vor=set(bpy.data.objects);foto(f+'.t.png',ZIEL,BREITE,PR,BW,BH,richt=D['richt'],grund=(.2,.2,.2));D['nebel'](f+'.t.png',ZIEL,BREITE,tau,K) if 'nebel' in D else 0;dampfwolken(f+'.t.png',ZIEL,BREITE,D['richt'],70,D['dampf'],tau) if 'dampf' in D else 0
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o not in vor];os.remove(f+'.t.png.npy') if os.path.exists(f+'.t.png.npy') else 0;saum(f+'.t.png') if ST>1 else 0;os.replace(f+'.t.png',f);print(f,round(time.time()-T0),'s',flush=True)
