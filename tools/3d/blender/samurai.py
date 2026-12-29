# Welt zum Samurai-Set (Entwurf): Burgstadt mit Steinsockel, weißem Putz, dunklem Holz, grauen Ziegeln, Zinnoberrot, Kirschblüte.
# python samurai.py <name[,name]|alle> <stufe[,stufe]> [Proben] [Breite] [t]   15 Gebäude und bauplatz, in der App die Stufen 1, 3 und 5. Umgebung: dorfj.py, Endqualität: jhd.sh
import sys;import koenig;from koenig import *
import kit
kalk=mat('#fbf6ea',0,.8,.15,5,.2,'#ffffff',.22,'#6a5a44',.05);ziegelj=mat('#2e2c30',.08,.45,.3,9,.6,'#b4b0ac',.55,'#020203',.1);ziegelh=mat('#c2beb4',.1,.5,.2,7,.5,'#ffffff',.5,'#1a1814',.08);schwarz=mat('#1b1b20',.1,.5,.3,8,.5,'#7c7c8a',.5,'#000000',.1)
dunkel=mat('#3a2416',0,.62,.5,10,.5,'#8a5c38',.7,'#0c0602',.2);zinnober=mat('#d2301e',.05,.42,.2,8,.5,'#ff9a78',.6,'#2a0602',.1);papier=leucht('#ffd98a',1.7,'#fff2c8')
kies=mat('#d9d2c0',0,.95,.6,14,.15,'#ffffff',.5,'#6a6250',.2);bruch=mat('#7c8496',0,.74,.6,4,.7,'#cfd8ee',.8,'#12141e',.2);bluete=mat('#ff9cc4',0,.7,.3,8,.3,'#ffe4f0',.45,'#6a1238',.12);kiefer=mat('#2f6b3c',0,.8,.4,9,.3,'#8fd09a',.5,'#06180a',.18)
weissb=mat('#f6f0e2',0,.7,.2,8,.2,'#ffffff',.4,'#5a4020',.08)
# ---------- Bauteile ----------
def hofj(r=2.55,st=1):# Kiesplatz mit Randsteinen und Trittplatten, ab Stufe 4 mit Goldkante
    Netz().prisma(ngon(48,r),-.02,.06).ob(kies,.02);[torus(q,.012,weissb,None,T(0,0,.062),72,4) for q in np.arange(.5,r-.2,.34)];q=Netz();z=int(2*pi*r/.42)
    for j in range(z):a=(j+U(-.2,.2))*2*pi/z;q.box((0,0,.07),(.26+U(-.04,.06),2*pi*r/z*U(.8,.97),.16+U(0,.05)),T(r*cos(a),r*sin(a),0,0,0,a),grau(.14),.02)
    q.ob(bruch,.035)
    if st>3:torus(r-.2,.026,gold,None,T(0,0,.1),90,8)
def tritt(par,L):# flache Trittsteine
    k=Netz();[k.prisma(ngon(7,U(.16,.21),U(0,3),x,y),.06,.1,.9,grau(.12)) for x,y in L];k.ob(bruch,.025,2,True,par)
def sockelj(par,x,y,z,w,d,h,aus=.34,rh=.2):# Steinsockel aus Bruchstein, unten ausladend wie ein Fächer
    Netz().prisma([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],z,z+h,1).ob(moer,0,1,True,par);n=Netz();R=max(2,round(h/rh));H=h/R
    for r in range(R):
        t=(r+.5)/R;e=aus*(1-t)**1.8;a,b=w/2+e,d/2+e;nei=aus*1.8*(1-t)**.8/h
        for (px,py),(dx,dy),L in (((-a,-b),(1,0),2*a),((a,-b),(0,1),2*b),((a,b),(-1,0),2*a),((-a,b),(0,-1),2*b)):
            s=0;rz=math.atan2(dy,dx)
            while s<L-.02:
                l=U(.26,.46);l=min(l,L-s) if L-s-l>.14 else L-s;M=T(x+px+dx*(s+l/2),y+py+dy*(s+l/2),z+(r+.5)*H,0,0,rz)@T(0,.09,0,-math.atan(nei)*.8);n.box((0,0,0),(l-.02,.24,H-.018),M,grau(.2),.014);s+=l
    n.ob(bruch,.03,2,True,par);return z+h
def dachj(par,x,y,z,a,b,a2,b2,h,m=None,hub=.26,rip=True,gold_=False,ns=8,p=1.3):# Walmdach mit geschwungener Traufe: Traufe (a,b) bis oben (a2,b2), Ecken hochgezogen
    e=leer(T(x,y,z),par);m_=8;v=[];S_=[]
    for q in range(4):
        for i in range(ns):S_.append((q,-1+2*i/ns))
    k=len(S_)
    for j in range(m_+1):
        t=j/m_;f=(1-t)**p;rx=a2+(a-a2)*f;ry=b2+(b-b2)*f;zz=h*t
        for q,s in S_:
            px,py=((s*rx,-ry),(rx,s*ry),(-s*rx,ry),(-rx,-s*ry))[q];v.append((px,py,zz+hub*(1-t)**3*abs(s)**4))
    F=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(m_) for i in range(k)]+[tuple(range(k-1,-1,-1)),tuple(m_*k+i for i in range(k))]
    o=Netz().add(v,F).ob(m or ziegelj,0,1,True,e);o.data.set_sharp_from_angle(angle=.5)
    if rip:
        for i in range(k):
            ecke=S_[i][1]==-1;L=[V(v[j*k+i])+V((0,0,.018)) for j in range(m_+1)]
            if ecke:rohr(L,.05,gold if gold_ else ziegelh,6,e,None,1)
            else:rohr(L,.024,m or ziegelj,5,e,None,1)
        # Zwischenreihen für das Ziegelbild
        for i in range(k):
            if S_[i][1]==-1+2*(ns-1)/ns:continue
            L=[(V(v[j*k+i])+V(v[j*k+(i+1)%k]))/2+V((0,0,.014)) for j in range(m_+1)];rohr(L,.02,m or ziegelj,5,e,None,1)
    P=[V(v[i]) for i in range(k)];rohr(P+[P[0]],.04,ziegelh,6,e,None,1);rohr([p+V((0,0,-.07)) for p in P]+[P[0]+V((0,0,-.07))],.035,weissb,6,e,None,1)
    for q in range(4):# Ecksparren mit Goldspitze
        c=V(v[q*ns]);d_=V((c.x,c.y,0)).normalized();rohr([c+V((0,0,.02)),c+d_*.12+V((0,0,.07)),c+d_*.2+V((0,0,.2))],lambda t:.05*(1-t)+.012,gold,7,e)
    return e
def satteldach(par,x,y,z,w,d,h,ueb=.3,gold_=False,rz=0):# Satteldach mit durchhängender Fläche, First entlang y, Giebel schaut nach -y
    e=leer(T(x,y,z,0,0,rz),par);a=w/2+ueb;L=d/2+ueb*.6;U_=np.linspace(-1,1,17);zf=lambda u:h*(1-abs(u))**1.3+.1*abs(u)**4;v=[(a*u,yy,zf(u)) for yy in(-L,L) for u in U_];n=len(U_)
    o=Netz().add(v,[(i,i+1,n+i+1,n+i) for i in range(n-1)]).ob(ziegelj,0,1,True,e);o.modifiers.new('s','SOLIDIFY').thickness=.07
    for yy in np.arange(-L+.05,L,.115):[rohr([(s*a*u,yy,zf(u)+.035) for u in np.linspace(.04,1,7)],.022,ziegelj,5,e,None,1) for s in(-1,1)]
    for s in(-1,1):rohr([(s*a,-L,zf(1)+.03),(s*a,L,zf(1)+.03)],.04,ziegelh,6,e,None,1);[rohr([(s*a*u,yy,zf(u)+.03) for u in np.linspace(0,1,7)],.045,ziegelh if not gold_ else gold,6,e,None,1) for yy in(-L,L)]
    Netz().box((0,0,h+.05),(.14,2*L+.06,.13)).ob(ziegelj,.03,2,True,e);rohr([(0,-L-.03,h+.13),(0,L+.03,h+.13)],.045,ziegelh,8,e,None,1);[Netz().box((0,k*(L+.02),h+.08),(.22,.07,.24)).ob(gold if gold_ else ziegelh,.02,2,True,e) for k in(-1,1)]
    P=[(-w/2,0),(w/2,0)]+[(w/2*q,zf(w/2*q/a)-.03) for q in np.linspace(1,-1,13)];platte2d(P,d,kalk,.008,e);return e
def holztor(par,x,y,s=1,gold_=False):# überdachtes Holztor, Durchgang entlang y
    q=leer(T(x,y,0,0,0,0,s),par);[Netz().box((a,0,.8),(.16,.16,1.6)).ob(dunkel,.015,2,True,q) for a in(-.75,.75)];[Netz().box((a,0,.09),(.24,.24,.18)).ob(bruch,.02,2,True,q) for a in(-.75,.75)];Netz().box((0,0,1.52),(1.9,.12,.14)).ob(dunkel,.015,2,True,q);Netz().box((0,0,1.25),(1.5,.08,.09)).ob(zinnober,.01,1,True,q)
    satteldach(q,0,0,1.6,.62,1.75,.4,.22,gold_,pi/2);[Netz().box((a,0,.55),(.05,.05,.9)).ob(dunkel,.006,1,True,q) for a in(-1.05,1.05)];[Netz().box((k*.9,0,z_),(.3,.04,.04)).ob(dunkel,.004,1,True,q) for k in(-1,1) for z_ in(.4,.8)]
def first(par,x,y,z,l,shachi=False,s=1):# Firstbalken mit Endziegeln, auf Wunsch goldene Shachi
    e=leer(T(x,y,z),par);Netz().box((0,0,.06),(l,.13,.13)).ob(ziegelj,.03,2,True,e);rohr([(-l/2,0,.14),(l/2,0,.14)],.045,ziegelh,8,e,None,1)
    for k in(-1,1):
        Netz().box((k*l/2,0,.1),(.07,.2,.22)).ob(ziegelh,.02,2,True,e)
        if shachi:q=leer(T(k*(l/2-.02),0,.2,0,0,0,s),e);rohr([(0,0,0),(k*.03,0,.16),(-k*.06,0,.34),(-k*.2,0,.46),(-k*.3,0,.6)],lambda t:.085*(1-t)**.8+.02,gold,10,q);platte2d([(-k*.24,.52),(-k*.44,.74),(-k*.3,.66),(-k*.34,.84),(-k*.2,.62)],.03,gold,.008,q);platte2d([(k*.02,.2),(k*.16,.36),(k*.04,.36)],.025,gold,.006,q);kugel((k*.05,0,.02),.05,gold,q,n=10)
    return e
def giebel(par,x,y,z,b,h,t=.5,gold_=False):# Dreiecksgiebel auf der Dachfläche, schaut nach -y
    e=leer(T(x,y,z),par);platte2d([(-b/2,0),(b/2,0),(0,h)],.05,kalk,.008,e);v=[(-b/2-.12,-.06,-.05),(0,-.06,h+.07),(b/2+.12,-.06,-.05),(-b/2-.12,t,-.05),(0,t,h+.07),(b/2+.12,t,-.05)];o=Netz().add(v,[(0,1,4,3),(1,2,5,4)]).ob(ziegelj,0,1,False,e);o.modifiers.new('s','SOLIDIFY').thickness=.05
    [rohr([v[0],v[1]] if k<0 else [v[1],v[2]],.04,ziegelh,6,e,None,1) for k in(-1,1)];rohr([v[1],v[4]],.04,ziegelh,6,e,None,1);kugel((0,-.08,h-.08),.06,gold if gold_ else dunkel,e,n=10);Netz().box((0,-.035,h*.3),(b*.2,.03,h*.24)).ob(dunkel,.006,1,True,e)
def fensterj(par,M,b=.34,h=.3,stab=4):# Gitterfenster mit Papierlicht, schaut nach -y
    e=leer(M,par);Netz().box((0,-.02,h/2),(b+.07,.05,h+.07)).ob(dunkel,.01,1,True,e);Netz().box((0,-.035,h/2),(b,.04,h)).ob(papier,.004,1,True,e);[Netz().box((x,-.06,h/2),(.022,.02,h)).ob(dunkel,0,1,True,e) for x in np.linspace(-b/2,b/2,stab+2)[1:-1]];FL.append((M.translation.x,M.translation.y,M.translation.z+h/2,.3,par))
def shoji(par,M,b=1.0,h=.72,fl=4):# Schiebetüren aus Papier
    e=leer(M,par);Netz().box((0,-.03,h/2),(b,.04,h)).ob(papier,.004,1,True,e);[Netz().box((x,-.055,h/2),(.03,.02,h)).ob(dunkel,0,1,True,e) for x in np.linspace(-b/2,b/2,fl+1)];[Netz().box((0,-.055,h*q),(b,.02,.022)).ob(dunkel,0,1,True,e) for q in(.02,.3,.58,.98)];[Netz().box((x,-.052,h*.62),(.012,.015,h*.7)).ob(dunkel,0,1,True,e) for x in np.linspace(-b/2,b/2,fl*3+1)]
def koerper(par,x,y,z,w,d,h,holz_=.34,fe=2,tuer_=False):# Stockwerk: weißer Putz über dunkler Holzverschalung, Balken an den Ecken
    Netz().box((x,y,z+h/2),(w,d,h)).ob(kalk,.012,1,True,par)
    if holz_:
        hh=h*holz_;Netz().box((x,y,z+hh/2),(w+.04,d+.04,hh)).ob(dunkel,.012,1,True,par);k=Netz();[k.box((x+q,y-d/2-.025,z+hh/2),(.02,.02,hh)) for q in np.arange(-w/2+.1,w/2,.13)];[k.box((x+w/2+.025,y+q,z+hh/2),(.02,.02,hh)) for q in np.arange(-d/2+.1,d/2,.13)];k.ob(dunkel,0,1,True,par)
    [Netz().box((x+a*w/2,y+b*d/2,z+h/2),(.09,.09,h)).ob(dunkel,.01,1,True,par) for a in(-1,1) for b in(-1,1)];Netz().box((x,y,z+h-.04),(w+.06,d+.06,.07)).ob(dunkel,.01,1,True,par)
    zf=z+(h*holz_ if holz_ else 0)+(h*(1-holz_)-.3)*.22
    if tuer_:Netz().box((x,y-d/2-.03,z+h*.42),(.62,.07,h*.84)).ob(dunkel,.02,2,True,par);Netz().box((x,y-d/2-.07,z+h*.42),(.5,.03,h*.72)).ob(eiche,.01,1,True,par);[kugel((x+a,y-d/2-.09,z+h*q),.026,gold,par,n=8) for a in(-.17,.17) for q in(.2,.42,.64)];Netz().box((x,y-d/2-.09,z+h*.42),(.02,.02,h*.72)).ob(dunkel,0,1,True,par)
    [fensterj(par,T(x+q*w/2,y-d/2,zf),min(.34,w*.2),.28) for q in ((-.55,.55) if fe==2 else (-.6,0,.6) if fe==3 else (0,) if fe==1 else ()) if not(tuer_ and q==0)]
    [fensterj(par,T(x+w/2,y+q*d/2,zf,0,0,pi/2),min(.34,d*.22),.28) for q in ((-.45,.45) if fe>1 else (0,))]
def sakura(par,x,y,s=1,blatt=12):# Kirschbaum mit Blütenwolken und gefallenen Blüten
    e=leer(T(x,y,0,0,0,U(0,6),s),par);rohr([(0,0,0),(.06,.02,.4),(-.05,0,.75),(.04,.03,1.05)],lambda t:.1*(1-t)+.04,dunkel,9,e);[rohr([(0,0,.7),(a*.3,b*.25,1.05),(a*.5,b*.4,1.3)],lambda t:.045*(1-t)+.015,dunkel,7,e) for a,b in((1,.4),(-1,.3),(.2,-1))]
    [ton(kugel((U(-.6,.6),U(-.55,.55),1.3+U(-.12,.4)),U(.26,.4),bluete,e,(1.1,1.1,.78),12),U(.85,1.2)) for _ in range(blatt)];k=Netz();[k.prisma(ngon(5,.035,U(0,3),U(-.9,.9),U(-.9,.9)),.062/s,.07/s) for _ in range(22)];k.ob(bluete,0,1,True,e)
def matsu(par,x,y,s=1):# Kiefer mit flachen Nadelkissen
    e=leer(T(x,y,0,0,0,U(0,6),s),par);rohr([(0,0,0),(.14,0,.4),(-.04,.05,.8),(.16,0,1.15),(.05,0,1.45)],lambda t:.09*(1-t)+.03,dunkel,9,e);[ton(kugel((a,b,z),r,kiefer,e,(1.35,1.2,.42),12),U(.9,1.2)) for a,b,z,r in((.42,0,.62,.3),(-.32,.1,.95,.3),(.4,-.1,1.25,.3),(.02,.05,1.58,.34),(-.2,-.25,1.3,.22))]
def torlat(par,x,y,s=1):# Steinlaterne
    e=leer(T(x,y,0,0,0,0,s),par);drehk([(.19,0),(.16,.1),(.07,.17),(.06,.5),(.18,.58)],bruch,6,.012,e,T(rz=pi/6),True,True);Netz().box((0,0,.72),(.22,.22,.24)).ob(papier,.02,1,True,e);[Netz().box((a*.11,b*.11,.72),(.035,.035,.26)).ob(bruch,.006,1,True,e) for a in(-1,1) for b in(-1,1)];drehk([(.33,.84),(.13,1.0),(.035,1.12)],bruch,6,.02,e,T(rz=pi/6),True,True);kugel((0,0,1.15),.05,bruch,e,n=8);FL.append((x,y,.72*s,.45,par))
def nobori(par,x,y,h=2.0,m=None,rz=0):# hohes schmales Banner am Mast
    e=leer(T(x,y,0,0,0,rz),par);drehk([(.09,0),(.07,.06),(.028,.1),(.024,h)],dunkel,8,.004,e);rohr([(0,0,h-.06),(.36,0,h-.06)],.018,dunkel,6,e,None,1);v=[];nz=10
    for j in range(nz+1):t=j/nz;[v.append((.03+u*.32,-.04*sin(t*5+u*2)*t,h-.08-t*h*.62)) for u in(0,.5,1)]
    o=Netz().add(v,[(j*3+i,(j+1)*3+i,(j+1)*3+i+1,j*3+i+1) for j in range(nz) for i in range(2)]).ob(m or zinnober,0,2,True,e);o.modifiers.new('s','SOLIDIFY').thickness=.018;drehk([(.085,-.012),(.085,.012)],weissb,16,0,e,T(.19,-.035,h-.42,pi/2,0,0));kugel((0,0,h+.03),.045,gold,e,n=10)
def torii(par,x,y,s=1,gold_=False):# rotes Tor, Durchgang entlang y
    q=leer(T(x,y,0,0,0,0,s),par);[drehk([(.12,0),(.095,1.75)],zinnober,14,.008,q,T(a,0,0)) for a in(-.78,.78)];[drehk([(.17,0),(.16,.18)],bruch if not gold_ else dunkel,14,.02,q,T(a,0,0)) for a in(-.78,.78)]
    rohr([(-1.22,0,2.04),(-.6,0,1.9),(.6,0,1.9),(1.22,0,2.04)],.1,zinnober,10,q);rohr([(-1.28,0,2.18),(-.6,0,2.02),(.6,0,2.02),(1.28,0,2.18)],.07,gold if gold_ else dunkel,10,q);rohr([(-.95,0,1.55),(.95,0,1.55)],.065,zinnober,8,q,None,1);Netz().box((0,0,1.73),(.16,.07,.3)).ob(dunkel if not gold_ else gold,.01,1,True,q)
def gelaender(par,P,z,h=.24,m=None,zu=False):# Geländer mit Pfosten entlang Punkten (xy)
    k=len(P)
    for i in range(k if zu else k-1):
        a,b=V((*P[i],z)),V((*P[(i+1)%k],z));n=max(1,round((b-a).length/.3));[Netz().box((0,0,h/2),(.045,.045,h)).ob(m or zinnober,.006,1,True,par,T(*a.lerp(b,j/n))) for j in range(n+1)];[rohr([a+V((0,0,q)),b+V((0,0,q))],.02,m or zinnober,6,par,None,1) for q in(h*.5,h)]
def kernj(par,x,y,z,s,gold_=True):# Kristall auf goldener Lotosschale
    drehk([(.1*s,0),(.3*s,.08*s),(.34*s,.2*s),(.24*s,.2*s),(.2*s,.12*s)],gold,10,.01,par,T(x,y,z));kristall((x,y,z+.14*s),.2*s,.9*s,blau,par,(0,0,0),6,.42);[kristall((x+.2*s*cos(a),y+.2*s*sin(a),z+.14*s),.08*s,.4*s,blau,par,(.35*sin(a),-.35*cos(a),0),5,.4) for a in(.6,2.7,4.8)]
def stiege(par,x,y,z,b=.7,n=4,t=.17):# Steintreppe nach -y hinunter
    k=Netz();[k.box((x,y-t*(i+.5),z*(n-i)/n/2),(b,t+.02,z*(n-i)/n),None,grau(.1)) for i in range(n)];k.ob(bruch,.018,2,True,par)
# ---------- weitere Bauteile (ab 29.12.) ----------
indigo=mat('#27365e',0,.7,.25,8,.35,'#8fa6e0',.5,'#04060e',.1);lehm=mat('#c9a56e',0,.9,.5,10,.3,'#f0d8a8',.55,'#3a2408',.15);bamb=mat('#7fa84a',0,.45,.15,6,.4,'#d8f09a',.5,'#16240a',.1);goldw=mat('#e8b23a',1,.3,.12,7,.5,'#fff0b0',.45,'#4a2600',.06);hinoki=mat('#dcb680',0,.6,.35,10,.4,'#ffe6b8',.5,'#4a2c0c',.12);tatami=mat('#b9c184',0,.85,.4,14,.25,'#eef2c0',.5,'#2a3008',.12)
def tuermchen(par,x,y,z0,w,d,h,hd=.4,gold_=False,fe=1,sock=0):# kleiner Wehrturm (Yagura): Sockel, Stockwerk, Walmdach mit First. Gibt die Höhe der Spitze zurück
    z=sockelj(par,x,y,z0,w+.14,d+.14,sock,.18) if sock else z0;koerper(par,x,y,z,w,d,h,0,fe);dachj(par,x,y,z+h-.03,w/2+.2,d/2+.2,w*.26,.05,hd,None,.16,True,gold_);first(par,x,y,z+h+hd-.07,w*.52+.1);return z+h+hd
def reetdach(par,x,y,z,w,d,h,ueb=.25,rz=0):# steiles Strohdach, First entlang y, Giebel schaut nach -y
    e=leer(T(x,y,z,0,0,rz),par);a=w/2+ueb;L=d+ueb*1.3;platte2d([(-a,0),(-a*.52,h*.6),(0,h),(a*.52,h*.6),(a,0)],L,stroh_,.05,e);rohr([(0,-L/2-.04,h+.03),(0,L/2+.04,h+.03)],.075,dunkel,8,e,None,1);[Netz().box((0,0,0),(.62,.05,.05),T(0,yy,h+.05,0,s*.75,0)).ob(dunkel,.01,1,True,e) for yy in np.linspace(-L/2+.12,L/2-.12,4) for s in(-1,1)];[rohr([(s*a*q,yy,(h*(1-q)*1.25 if q>.52 else h*(1-.4*q/.52))+.03) for q in(.08,.52,1)],.03,seil,6,e,None,1) for yy in(-L/2+.03,L/2-.03) for s in(-1,1)];return e
def noren(par,M,b,h=.3,m=None,n=3):# geteilter Stoffvorhang mit hellem Kreis, hängt nach -y
    e=leer(M,par);rohr([(-b/2-.04,-.03,h),(b/2+.04,-.03,h)],.018,dunkel,6,e,None,1);w=b/n
    for i in range(n):x=-b/2+w*(i+.5);Netz().box((x,-.03,h/2),(w-.025,.018,h)).ob(m or indigo,.004,1,True,e);drehk([(min(w,h)*.26,-.004),(min(w,h)*.26,.004)],weissb,14,0,e,T(x,-.042,h*.52,pi/2,0,0))
def ballen(par,x,y,z,rz=0,s=1):# Reisballen
    e=leer(T(x,y,z,0,0,rz,s),par);drehk([(.1,-.2),(.15,-.17),(.16,0),(.15,.17),(.1,.2)],stroh_,12,.01,e,T(0,0,.16,pi/2,0,0));[torus(.158,.012,seil,e,T(0,q,.16,pi/2,0,0),14,5) for q in(-.1,0,.1)]
def bambus(par,x,y,h=1.4,n=5,r=.16):# Bambusgruppe
    e=leer(T(x,y,0),par)
    for i in range(n):a=U(0,6.28);q=U(0,r);hh=h*U(.7,1.05);px,py=q*cos(a),q*sin(a);nx,ny=U(-.1,.1),U(-.1,.1);rohr([(px,py,0),(px+nx*.4,py+ny*.4,hh*.5),(px+nx,py+ny,hh)],.03,bamb,6,e);[torus(.032,.007,kiefer,e,T(px+nx*.4*t*2 if t<.5 else px+nx*(.4+1.2*(t-.5)),py+ny*.4*t*2 if t<.5 else py+ny*(.4+1.2*(t-.5)),hh*t),8,4) for t in(.25,.5,.75)];[ton(kugel((px+nx+U(-.1,.1),py+ny+U(-.1,.1),hh+U(-.12,.05)),U(.1,.16),bamb,e,(1.3,1.3,.5),8),U(.8,1.15)) for _ in range(3)]
def reisfeld(par,x,y,w,d,rz=0):# Reisfeld: Wasser im Erdwall mit grünen Halmen
    e=leer(T(x,y,0,0,0,rz),par);Netz().box((0,0,.075),(w+.16,d+.16,.07)).ob(erde,.03,2,True,e);Netz().box((0,0,.1),(w,d,.03)).ob(wasser,.004,1,True,e);k=Netz();[k.box((px+U(-.02,.02),py+U(-.02,.02),.17),(.03,.03,.13+U(0,.05))) for px in np.arange(-w/2+.1,w/2-.05,.14) for py in np.arange(-d/2+.1,d/2-.05,.14)];k.ob(bamb,.008,1,True,e)
def pokalj(par,M):# Pokal auf Steinstufen
    p=leer(M,par);[drehk([(q,z),(q*.95,z+.16)],bruch,24,.03,p) for q,z in((.66,.12),(.48,.28))];torus(.5,.03,gold,p,T(0,0,.42),40,8);drehk([(.24,.44),(.1,.54),(.08,.74),(.2,.86),(.46,1.07),(.53,1.47),(.56,1.64),(.48,1.64),(.42,1.37),(.1,1.07)],gold,36,.01,p)
    for k_ in(-1,1):c=V((cos(pi/4),sin(pi/4),0))*k_;rohr([c*.48+V((0,0,1.52)),c*.85+V((0,0,1.57)),c*.82+V((0,0,1.17)),c*.42+V((0,0,1.07))],.05,gold,10,p)
    return p
def hornj(par,M,s=1):# Signalhorn, Trichter zeigt nach -y
    e=leer(M@T(s=s),par);drehk([(.05,-.55),(.06,-.2),(.1,.1),(.2,.4),(.4,.62),(.62,.74),(.6,.76),(.36,.66),(.17,.42),(.02,.1)],gold,30,.005,e,T(rx=pi/2));torus(.62,.035,goldd,e,T(0,-.75,0,pi/2,0,0),40,8);drehk([(.2,.0),(.001,.02)],schwarz,24,0,e,T(0,-.42,0,pi/2,0,0));rohr([(0,.55,0),(0,.75,0),(0,.8,-.25)],.055,goldd,8,e);[torus(q,.028,zinnober,e,T(0,y,0,pi/2,0,0),24,6) for q,y in((.085,.0),(.17,-.33))]
def rollej(par,M,s,edel=False):# Filmrolle, schaut nach -y
    r_=leer(M@T(0,0,0,pi/2,0,0,s),par);drehk([(.72,-.09),(.75,0),(.72,.09)],stahl,40,.02,r_);[torus(.72,.055,gold,r_,T(0,0,q),50,8) for q in(-.09,.09)];[drehk([(.17,-.12),(.17,.12)],schwarz,18,0,r_,T(.4*cos(a),.4*sin(a),0)) for a in np.arange(0,6.2,2*pi/5)];[torus(.18,.03,gold,r_,T(.4*cos(a),.4*sin(a),.1),20,6) for a in np.arange(0,6.2,2*pi/5)];kugel((0,0,.1),.1,kristr if edel else gold,r_);return r_
def katana(par,M,s=1):# Schwert, steckt mit der Spitze nach unten, Griff oben
    e=leer(M@T(s=s),par);c=lambda z:.14*(z/1.75)**2;Z=np.linspace(0,1.75,9);platte2d([(c(z)-.02-.07*min(1,z/.3),z) for z in Z]+[(c(z)+.02+.07*min(1,z/.3),z) for z in Z[::-1]],.035,klinge,.008,e);rohr([(c(z)-.075,-.0,z) for z in Z[2:]],.012,stahl,5,e,None,1)
    x=c(1.75);Netz().box((x,0,1.79),(.2,.07,.09)).ob(gold,.012,1,True,e);drehk([(.27,-.025),(.29,0),(.27,.025)],gold,8,.008,e,T(x,0,1.86,0,0,pi/8),True,True);G_=[(x+.012*i,0,1.9+.085*i) for i in range(8)];rohr(G_,.058,schwarz,8,e,None,1);[torus(.062,.014,zinnober if i%2 else gold,e,T(*G_[i],0,.14,0),12,5) for i in range(1,7)];kugel(G_[-1],.07,gold,e,(1,1,.8),10)
def doktorhut(par,M,s=1,m=None):# Doktorhut mit Quaste
    e=leer(M@T(s=s),par);drehk([(.3,0),(.3,.2),(.26,.24)],m or schwarz,20,.01,e);torus(.3,.022,zinnober,e,T(0,0,.03),24,6);Netz().box((0,0,.27),(.9,.9,.05),T(rz=pi/4)).ob(m or schwarz,.01,1,True,e);kugel((0,0,.31),.05,gold,e,n=10);rohr([(0,0,.3),(.28,-.28,.3),(.46,-.46,.26),(.5,-.5,.02)],.018,gold,6,e);drehk([(.02,.02),(.05,-.02),(.05,-.16),(.02,-.18)],gold,10,.004,e,T(.5,-.5,0))
def bruecke(par,M,l=1.6,b=.36,hb=.3):# rote Bogenbrücke entlang x
    q=leer(M,par);B=[(x,.1+hb*(1-(x/(l/2))**2)) for x in np.linspace(-l/2,l/2,9)];platte2d(B+[(x,z_-.06) for x,z_ in B[::-1]],b,zinnober,.01,q);[rohr([(x,k*(b/2-.01),z_+.02) for x,z_ in B],.018,zinnober,6,q) or rohr([(x,k*(b/2-.01),z_+.16) for x,z_ in B],.02,zinnober,6,q) for k in(-1,1)];[Netz().box((x,k*(b/2-.01),z_+.08),(.035,.035,.18)).ob(zinnober,.004,1,True,q) for k in(-1,1) for x,z_ in B[::2]]
def dobei(par,a,b,z,h=.34,dk=.12):# weiße Lehmmauer mit Ziegelkappe und Schießscharten von a nach b (xy), dk = Dicke
    L=math.hypot(b[0]-a[0],b[1]-a[1]);e=leer(T((a[0]+b[0])/2,(a[1]+b[1])/2,z,0,0,math.atan2(b[1]-a[1],b[0]-a[0])),par);Netz().box((0,0,h/2),(L,dk,h)).ob(kalk,.01,1,True,e);Netz().box((0,0,h+.02),(L+.04,dk+.14,.05)).ob(ziegelj,.015,1,True,e);rohr([(-L/2,0,h+.06),(L/2,0,h+.06)],.035,ziegelh,6,e,None,1);k=Netz();[k.box((x,0,h*.52),(.05,dk+.02,.12)) for x in np.arange(-L/2+.25,L/2-.1,.4)];k.ob(schwarz,0,1,True,e)
def taiko(par,x,y,rz=0,s=1):# Trommel im Gestell
    q=leer(T(x,y,0,0,0,rz,s),par);[Netz().box((a,0,.26),(.07,.5,.52)).ob(dunkel,.01,1,True,q) for a in(-.3,.3)];drehk([(.3,-.24),(.36,-.1),(.36,.1),(.3,.24)],zinnober,24,.008,q,T(0,0,.72,0,pi/2,0));[drehk([(.3,-.012),(.3,.012)],weissb,24,0,q,T(k*.245,0,.72,0,pi/2,0)) for k in(-1,1)];[torus(.33,.02,gold,q,T(k*.18,0,.72,0,pi/2,0),28,6) for k in(-1,1)]
def buehnej(par,x,y,W,D,hb=.3):# Holzbühne auf Pfosten mit Dielen
    Netz().box((x,y,hb-.05),(W+.3,D+.3,.1)).ob(dunkel,.015,2,True,par);k=Netz();[k.box((x+a,y+b,hb/2-.05),(.1,.1,hb-.1)) for a in np.linspace(-W/2,W/2,4) for b in(-D/2,D/2)];k.ob(dunkel,.01,1,True,par);Netz().box((x,y,hb+.005),(W+.22,D+.22,.03)).ob(hinoki,.006,1,True,par);k=Netz();[k.box((x+a,y,hb+.021),(.012,D+.2,.004)) for a in np.arange(-W/2-.05,W/2+.08,.15)];k.ob(dunkel,0,1,True,par)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Burgturm (Tenshu), Wahrzeichen: Kristall
    S(1);hofj(2.75,st);g=leer(VIERTEL);S(2)
    hs=[.5,.6,.7,.8,.85][st-1];W=[2.1,2.4,2.6,2.8,2.95][st-1];D=W*.8;y0=.35;z=sockelj(g,0,y0,.05,W+.3,D+.3,hs,.3+.03*st);stiege(g,0,y0-D/2-.15-.3-.03*st,z,.75,4 if st<4 else 5,.15)
    TI=[[(1.0,.7,.0)],[(1.0,.66,.36),(.72,.56,0)],[(1.0,.66,.36),(.76,.54,.33),(.54,.52,0)],[(1.0,.64,.34),(.8,.52,.32),(.62,.5,.3),(.45,.5,0)],[(1.0,.62,.33),(.83,.5,.31),(.67,.48,.29),(.53,.46,.27),(.4,.47,0)]][st-1]
    S(3)
    for i,(f,h,hr) in enumerate(TI):
        w,d=W*f,D*f;oben=i==len(TI)-1;koerper(g,0,y0,z,w,d,h,.36 if i==0 else 0,3 if (i==0 and st>2) else 2 if w>1.1 else 1,i==0)
        if oben and st>2:b_=w/2+.1;c_=d/2+.1;gelaender(g,[(-b_,y0-c_),(b_,y0-c_),(b_,y0+c_),(-b_,y0+c_)],z+.02,.16,None,True)
        z+=h
        if not oben:
            f2=TI[i+1][0];dachj(g,0,y0,z-.03,w/2+.23,d/2+.23,W*f2/2-.02,D*f2/2-.02,hr,None,.18,True,st>4)
            if st>2 and i==0:giebel(g,0,y0-d/2-.12,z+.02,.8,.42,.5,st>4)
            if st>3 and i==1:[giebel(leer(T(0,y0,0,0,0,k*pi/2),g),0,-w/2-.1,z+.02,.6,.34,.4,st>4) for k in(1,)]
            if st>4 and i==2:giebel(g,0,y0-d/2-.1,z+.02,.5,.3,.36,True)
            z+=hr
        else:
            hd=[.62,.6,.56,.54,.54][st-1];dachj(g,0,y0,z-.03,w/2+.26,d/2+.26,w*.3,.05,hd,None,.22,True,st>3);giebel(g,0,y0-d/2+.04,z+hd*.3,w*.55,hd*.62,d*.4,st>3);first(g,0,y0,z+hd-.05,w*.6+.12,st>2,[0,0,.8,.95,1.05][st-1]);z+=hd
    S(4);kernj(g,0,y0,z+.12,[.7,.8,.9,.95,1.0][st-1])
    if st>1:S(5);[torlat(g,k*.85,-1.85) for k in(-1,1)];tritt(g,[(0,-1.75),(.08,-2.1),(-.05,-2.42)])
    if st>2:S(6);x1=W/2+.55;z1=sockelj(g,x1,y0+.1,.05,1.0,1.1,hs*.72,.22);koerper(g,x1,y0+.1,z1,.86,.96,.5,0,1);dachj(g,x1,y0+.1,z1+.47,.43+.2,.48+.2,.22,.05,.4,None,.16);first(g,x1,y0+.1,z1+.83,.5);sakura(g,-2.0,-.75,.95)
    if st>3:S(7);[nobori(g,k*1.55,-1.45,2.0,zinnober if k<0 else weissb,k*.15) for k in(-1,1)];matsu(g,2.05,-1.0,.85)
    if st>4:S(8);torus(.62,.028,gold,g,T(0,y0,z+.6,.16,.1,0),60,8);sakura(g,-1.6,1.7,1.05);[nobori(g,k*2.15,-.55,2.3,zinnober,k*.1) for k in(-1,1)]
@geb
def dojo(st):# Schwerthalle, Wahrzeichen: Yin und Yang
    S(51);hofj(2.45,st);e=leer(VIERTEL);S(52);f=leer(T(0,.45,0),e)
    W=[2.0,2.3,2.55,2.75,2.9][st-1];D=W*.7;hb=.26
    # Veranda auf Pfosten
    Netz().box((0,0,hb-.04),(W+.6,D+.6,.08)).ob(dunkel,.015,2,True,f);k=Netz();[k.box((x,y,hb/2-.04),(.09,.09,hb-.06)) for x in np.linspace(-W/2-.2,W/2+.2,6) for y in(-D/2-.2,D/2+.2)];[k.box((x,y,hb/2-.04),(.09,.09,hb-.06)) for x in(-W/2-.2,W/2+.2) for y in np.linspace(-D/2-.2,D/2+.2,4)[1:-1]];k.ob(dunkel,.01,1,True,f);k=Netz();[k.box((x,0,hb+.003),(.012,D+.58,.006)) for x in np.arange(-W/2-.2,W/2+.25,.16)];k.ob(mat('#24140a',0,.7),0,1,True,f)
    stiege(f,0,-D/2-.3,hb,.9,2,.16)
    h=[.78,.84,.9,.92,.95][st-1];Netz().box((0,0,hb+h/2),(W,D,h)).ob(kalk,.012,1,True,f)
    [Netz().box((x,y,hb+h/2),(.1,.1,h)).ob(dunkel,.01,1,True,f) for x in np.linspace(-W/2,W/2,5) for y in(-D/2,D/2)];[Netz().box((x,0,hb+h/2),(.1,.1,h)).ob(dunkel,.01,1,True,f) for x in(-W/2,W/2)];Netz().box((0,0,hb+h-.05),(W+.08,D+.08,.1)).ob(dunkel,.01,1,True,f);Netz().box((0,0,hb+.05),(W+.06,D+.06,.1)).ob(dunkel,.01,1,True,f)
    shoji(f,T(0,-D/2,hb+.1),W*.46,h*.7,4);[shoji(f,T(k*W*.37,-D/2,hb+.3),W*.2,h*.42,2) for k in(-1,1)];[shoji(f,T(W/2,k*D*.24,hb+.3,0,0,pi/2),D*.3,h*.42,2) for k in(-1,1)]
    z=hb+h;S(53)
    if st<3:
        hd=[.7,.78][st-1];dachj(f,0,0,z-.03,W/2+.42,D/2+.42,W*.3,.05,hd,None,.28,True,False,9);giebel(f,0,-D/2-.02,z+hd*.34,W*.42,hd*.56,D*.4);first(f,0,0,z+hd-.05,W*.6+.12);z+=hd
    else:
        f2=[0,0,.52,.56,.6][st-1];hr=.46;dachj(f,0,0,z-.03,W/2+.42,D/2+.42,W*f2/2-.02,D*f2/2-.02,hr,None,.28,True,st>4,9);z+=hr;h2=[0,0,.56,.58,.62][st-1];koerper(f,0,0,z,W*f2,D*f2,h2,0,3 if st>3 else 2);z+=h2
        hd=[0,0,.6,.62,.66][st-1];w2=W*f2;dachj(f,0,0,z-.03,w2/2+.3,D*f2/2+.3,w2*.3,.05,hd,None,.24,True,st>3);giebel(f,0,-D*f2/2+.02,z+hd*.32,w2*.5,hd*.58,D*f2*.4,st>3);first(f,0,0,z+hd-.05,w2*.6+.12,st>4,.8);z+=hd
    s=[.72,.85,.9,.95,1.1][st-1];rohr([(0,0,z-.08),(0,0,z+.18)],.05,gold,8,f,None,1);yinyang(f,T(0,0,z+.1+.45*s),s)
    if st>1:# Schwertständer
        S(54);q=leer(T(-1.75,-1.2,0,0,0,.5),e);[Netz().box((x,0,.3),(.06,.3,.6)).ob(dunkel,.01,1,True,q) for x in(-.4,.4)];[Netz().box((0,0,z_),(.8,.05,.05)).ob(dunkel,.006,1,True,q) for z_ in(.08,)]
        for i,z_ in enumerate((.25,.4,.55)):rohr([(-.52,-.02,z_+.03),(-.2,-.02,z_-.01),(.25,-.02,z_),(.56,-.02,z_+.07)],.022,[zinnober,dunkel,mat('#1a1a22',.3,.3)][i],7,q);Netz().box((-.26,-.02,z_),(.03,.09,.09)).ob(gold,.008,1,True,q)
    if st>2:S(55);holztor(e,0,-2.0,.82 if st<5 else .9,st>4);[torlat(e,k*1.3,-1.95,.9) for k in(-1,1)]
    if st>3:# Strohpuppen und Trommel
        S(56);[drehk([(.05,0),(.05,.55),(.13,.58),(.14,1.0),(.05,1.03),(.05,1.15)],stroh_,12,.008,e,T(x,y,0)) or [torus(.142,.014,seil,e,T(x,y,q),14,5) for q in(.68,.8,.92)] for x,y in((1.75,-1.15),(2.05,-.55))]
        q=leer(T(1.9,.75,0,0,0,-.5),e);[Netz().box((x,0,.26),(.07,.5,.52)).ob(dunkel,.01,1,True,q) for x in(-.3,.3)];drehk([(.3,-.24),(.36,-.1),(.36,.1),(.3,.24)],zinnober,24,.008,q,T(0,0,.72,0,pi/2,0));[drehk([(.3,-.012),(.3,.012)],weissb,24,0,q,T(k*.245,0,.72,0,pi/2,0)) for k in(-1,1)];[torus(.33,.02,gold,q,T(k*.18,0,.72,0,pi/2,0),28,6) for k in(-1,1)]
        [nobori(e,k*2.05,1.15,2.0,zinnober if k>0 else weissb,k*.15) for k in(-1,1)]
    if st>4:S(57);torus(.95,.03,gold,f,T(0,0,z+.62,.15,.1,0),60,8);sakura(e,-1.95,.35,1.0);matsu(e,-1.55,-1.5,.7)
@geb
def bib(st):# Schriftenspeicher (Kura) am Teich, Wahrzeichen: aufgeschlagenes Buch
    S(11);hofj(2.45,st);g=leer(VIERTEL);S(12);y0=.4
    def regal(par,M,b,h):# Regal mit Schriftrollen
        e=leer(M,par);Netz().box((0,0,h/2),(b,.12,h)).ob(dunkel,.01,1,True,e);n=max(2,int(h/.17))
        for j in range(n):
            zz=(j+.5)*h/n;m=max(2,int(b/.11))
            for i in range(m):drehk([(.04,-.05),(.04,.05)],[weissb,ocker,zinnober,tuerk][(i+j*3)%4],8,0,e,T(-b/2+.07+i*(b-.14)/(m-1),-.07,zz,pi/2,0,0))
    def kura(x,y,w,d,h,hd,tor=True,gold_=False,mond=True):# weißer Speicher mit schwarzem Rautenband
        Netz().box((x,y,.11),(w+.34,d+.34,.14)).ob(bruch,.03,2,True,g);z=.18;Netz().box((x,y,z+h/2),(w,d,h)).ob(kalk,.015,2,True,g);hb=min(.4,h*.42);Netz().box((x,y,z+hb/2),(w+.03,d+.03,hb)).ob(schwarz,.01,1,True,g);k=Netz()
        for q in np.arange(-w/2+.1,w/2-.04,.19):[k.box((0,0,0),(hb*1.25,.014,.024),T(x+q,y-d/2-.02,z+hb/2,0,s*pi/4,0)) for s in(-1,1)]
        for q in np.arange(-d/2+.1,d/2-.04,.19):[k.box((0,0,0),(.014,hb*1.25,.024),T(x+w/2+.02,y+q,z+hb/2,s*pi/4,0,0)) for s in(-1,1)]
        k.ob(weissb,0,1,True,g);[Netz().box((x,y,z+q),(w+.05,d+.05,.05)).ob(schwarz,.01,1,True,g) for q in(hb,h-.03)]
        if tor:Netz().box((x,y-d/2-.03,z+.4),(.56,.08,.8)).ob(schwarz,.02,2,True,g);Netz().box((x,y-d/2-.07,z+.39),(.42,.03,.7)).ob(papier,.004,1,True,g);[Netz().box((x+k_*.36,y-d/2-.1,z+.4),(.26,.07,.78),T()).ob(kalk,.02,2,True,g) for k_ in(-1,1)];[Netz().box((x+k_*.36,y-d/2-.14,z+q),(.27,.02,.04)).ob(schwarz,0,1,True,g) for k_ in(-1,1) for q in(.18,.62)];FL.append((x,y-d/2,z+.4,.4,g))
        [fensterj(g,T(x+w/2,y+q*d/2,z+hb+(h-hb)*.25,0,0,pi/2),.26,.26,3) for q in((-.4,.4) if d>1.3 else (0,))]
        e=satteldach(g,x,y,z+h-.02,w,d,hd,.26,gold_)
        if mond:drehk([(.17,-.03),(.17,.03)],papier,24,0,e,T(0,-d/2-.02,hd*.36,pi/2,0,0));torus(.18,.03,schwarz,e,T(0,-d/2-.03,hd*.36,pi/2,0,0),24,6);[Netz().box((x_,-d/2-.055,hd*.36),(.018,.02,.34)).ob(schwarz,0,1,True,e) for x_ in(-.06,.06)]
        return z+h+hd
    def buch(z,s,x=0):
        b=leer(T(x,y0,z,.55,0,0,s),g);[Netz().box((k*.5,0,-.03),(1.05,1.3,.09),T(ry=-k*.2)).ob(zinnober,.03,2,True,b) for k in(-1,1)];[Netz().box((k*.5,0,-.05),(1.1,1.36,.05),T(ry=-k*.2)).ob(gold,.02,2,True,b) for k in(-1,1)]
        for k in(-1,1):
            for i in range(4):Netz().box((k*(.47-.01*i),0,.05+i*.05),(.92-.03*i,1.16,.045),T(ry=-k*(.2-.03*i))).ob(weissf,.012,1,True,b)
            for i in range(5):Netz().box((k*.47,.4-.2*i,.27),(.6 if i%2 else .45,.05,.02),T(ry=-k*.1)).ob(schwarz,.004,1,True,b)
    w,d,h,hd=[(1.5,1.7,.95,.7),(1.65,1.85,1.1,.78),(1.75,1.95,1.55,.82),(1.85,2.0,1.75,.86),(1.9,2.05,1.95,.9)][st-1];x0=-.25 if st>2 else 0;S(13)
    z=kura(x0,y0,w,d,h,hd,True,st>3)
    if st>2:Netz().box((x0,y0,.18+h*.56),(w+.06,d+.06,.06)).ob(schwarz,.01,1,True,g);[fensterj(g,T(x0+q,y0-d/2,.18+h*.66),.3,.26,3) for q in(-.4,.4)]
    regal(g,T(x0+w/2+.32 if st<3 else -1.75,y0-d/2-.1 if st<3 else .2,.06,0,0,0 if st<3 else .5),.56,.62 if st<3 else .8)
    drehk([(.1,z-.06),(.13,z+.04),(.05,z+.14),(.04,z+.3)],gold,12,.008,g,T(x0,y0,0));buch(z+.72,[.7,.8,.85,.92,.98][st-1],x0)
    if st>1:# Teich mit Seerosen
        S(14);px,py=-1.45,-1.3;Netz().prisma([(px+.62*(1+.18*sin(a*3))*cos(a),py+.5*(1+.15*cos(a*2))*sin(a)) for a in np.linspace(0,2*pi,28)[:-1]],.05,.085).ob(wasser,.01,2,True,g);q=Netz();[q.box((0,0,.1),(.16+U(0,.08),.13,.1+U(0,.05)),T(px+.7*(1+.18*sin(a*3))*cos(a),py+.58*(1+.15*cos(a*2))*sin(a),0,0,0,a+U(-.3,.3)),grau(.15),.02) for a in np.arange(0,6.28,.3)];q.ob(bruch,.03,2,True,g);[drehk([(.07,.088),(.07,.095)],kiefer,10,0,g,T(px+x,py+y,0)) for x,y in((.15,.1),(-.2,-.1),(.3,-.15))];kugel((px+.15,py+.1,.11),.03,bluete,g,n=8)
    if st>2:S(15);kura(1.35,y0+.25,1.0,1.3,.8,.55,False,st>3,False);[torlat(g,k*.8+x0,-1.95,.85) for k in(-1,1)];tritt(g,[(x0,-1.55),(x0+.1,-1.9),(x0-.04,-2.25)]);sakura(g,1.85,-1.15,.9)
    if st>3:# rote Bogenbrücke über den Teich, Banner
        S(16);q=leer(T(-1.45,-1.3,0,0,0,.6),g);B=[(x,.1+.3*(1-(x/.8)**2)) for x in np.linspace(-.8,.8,9)];platte2d(B+[(x,z_-.06) for x,z_ in B[::-1]],.36,zinnober,.01,q);[rohr([(x,k*.17,z_+.02) for x,z_ in B],.018,zinnober,6,q) or rohr([(x,k*.17,z_+.16) for x,z_ in B],.02,zinnober,6,q) for k in(-1,1)];[Netz().box((x,k*.17,z_+.08),(.035,.035,.18)).ob(zinnober,.004,1,True,q) for k in(-1,1) for x,z_ in B[::2]]
        matsu(g,2.0,.95,.8);[nobori(g,k*1.9,1.5,1.9,weissb if k<0 else zinnober,k*.12) for k in(-1,1)]
    if st>4:S(17);torus(.8,.028,gold,g,T(x0,y0,z+.84,.5,.1,0),60,8);[Netz().box((0,0,0),(.3,.1,.1),T(x0+1.0*cos(a),y0+1.0*sin(a),z+.8+.14*sin(a*2),.4,.3*cos(a),a)).ob([weissb,zinnober,ocker][i%3],.04,3,True,g) for i,a in enumerate(np.linspace(0,2*pi,7)[:-1])];sakura(g,-1.95,1.05,1.0)
@geb
def oper(st):# Nō-Bühne mit Steg, Wahrzeichen: Masken
    S(21);hofj(2.6,st);g=leer(VIERTEL);S(22);W=[1.7,1.8,1.95,2.05,2.15][st-1];D=W*.86;y0=.55;hb=.3;h=[1.2,1.25,1.32,1.38,1.42][st-1];x0=.25 if st>2 else 0
    buehnej(g,x0,y0,W,D,hb);stiege(g,x0,y0-D/2-.15,hb,.6,2,.15)
    [Netz().box((x0+a*W/2,y0+b*D/2,hb+h/2),(.13,.13,h)).ob(dunkel,.012,1,True,g) for a in(-1,1) for b in(-1,1)];[Netz().box((x0,y0+b*D/2,hb+h-.06),(W+.16,.1,.12)).ob(dunkel,.01,1,True,g) for b in(-1,1)];[Netz().box((x0+a*W/2,y0,hb+h-.06),(.1,D+.16,.12)).ob(dunkel,.01,1,True,g) for a in(-1,1)]
    # Rückwand mit gemalter Kiefer
    yb=y0+D/2-.02;Netz().box((x0,yb,hb+h/2),(W-.1,.06,h-.1)).ob(hinoki,.008,1,True,g);rohr([(x0-.15,yb-.05,hb+.05),(x0+.06,yb-.05,hb+h*.38),(x0-.1,yb-.05,hb+h*.66)],lambda t:.06*(1-t)+.025,dunkel,7,g);[kugel((x0+a,yb-.06,hb+h*b),r,kiefer,g,(1.5,.18,.5),10) for a,b,r in((.28,.42,.2),(-.38,.56,.22),(.2,.7,.22),(-.16,.82,.2),(.5,.6,.14))]
    z=hb+h;hd=[.6,.62,.66,.68,.72][st-1];S(23);dachj(g,x0,y0,z-.03,W/2+.4,D/2+.4,W*.28,.05,hd,None,.26,True,st>4,9);giebel(g,x0,y0-D/2+.02,z+hd*.34,W*.44,hd*.56,D*.4,st>3);first(g,x0,y0,z+hd-.05,W*.56+.12,st>4,.8);z+=hd
    s=[.8,.85,.92,1.0,1.1][st-1];rohr([(x0,y0,z-.1),(x0,y0,z+.2)],.05,gold,8,g,None,1);maske(g,T(x0,y0,z+.12+.55*s,-.05,0,0,s),weissf,gold,1,0)
    if st>1:S(24);[maske(g,T(x0+k_*(W/2+.12),y0-D/2-.28,hb+h+.3,-.05,-k_*.1,0,[0,.5,.56,.6,.64][st-1]),(ocker,tuerk)[k_>0],(zinnober,weissf)[k_>0],1,k_>0) for k_ in(-1,1)]
    if st>2:# Steg (Hashigakari) mit Vorhanghaus und drei Kiefern
        S(25);xa,xe=x0-W/2-.12,-2.12;ys=y0+D/2-.32;L=xa-xe;Netz().box(((xa+xe)/2,ys,hb-.04),(L,.46,.08)).ob(dunkel,.012,1,True,g);Netz().box(((xa+xe)/2,ys,hb+.005),(L,.4,.03)).ob(hinoki,.006,1,True,g);k=Netz();[k.box((x,ys+b,hb/2-.05),(.08,.08,hb-.1)) for x in np.linspace(xe+.1,xa-.1,3) for b in(-.2,.2)];k.ob(dunkel,.01,1,True,g);[gelaender(g,[(xe+.05,ys+b),(xa,ys+b)],hb+.02,.2,dunkel) for b in(-.2,.2)]
        [Netz().box((xe+.02,ys+b,hb+.5),(.09,.09,1.0)).ob(dunkel,.01,1,True,g) for b in(-.24,.24)];[Netz().box((xe,ys-.19+.095*i,hb+.42),(.025,.092,.78)).ob([kiefer,weissb,zinnober,ocker,indigo][i],.004,1,True,g) for i in range(5)];dachj(g,xe+.02,ys,hb+1.0,.34,.46,.08,.12,.3,None,.14,True,st>4,6)
        [matsu(g,x,ys-.52,.36) for x in np.linspace(xe+.3,xa-.25,3)]
    if st>3:S(26);[torlat(g,x0+k*1.0,-1.75,.9) for k in(-1,1)];lampen([(x0-W/2-.3,y0-D/2-.36),(x0+W/2+.3,y0-D/2-.36)],hb+h-.14,papier,.05,.24,False,g)
    if st>4:S(27);torus(.72*s,.028,gold,g,T(x0,y0,z+.12+.55*s,pi/2-.25,0,0),60,8);[nobori(g,x0+k*1.5,-1.2,2.0,zinnober if k>0 else weissb,k*.12) for k in(-1,1)];sakura(g,1.9,.9,.95)
@geb
def halle(st):# Krafthalle mit Ringplatz, Wahrzeichen: Hantel
    S(31);hofj(2.5,st);g=leer(VIERTEL);S(32);W=[1.8,1.95,2.1,2.25,2.4][st-1];D=1.4;y0=.75;h=[.8,.84,.88,.92,.96][st-1]
    if st==1:# offener Unterstand auf vier Pfosten
        [Netz().box((a*W/2,y0+b*D/2,.1),(.24,.24,.14)).ob(bruch,.02,2,True,g) for a in(-1,1) for b in(-1,1)];[Netz().box((a*W/2,y0+b*D/2,.16+h/2),(.13,.13,h)).ob(dunkel,.012,1,True,g) for a in(-1,1) for b in(-1,1)];Netz().box((0,y0,.16+h),(W+.16,D+.16,.1)).ob(dunkel,.012,1,True,g);z=.2+h
    else:z=sockelj(g,0,y0,.05,W+.2,D+.2,.2,.14,.2);stiege(g,0,y0-D/2-.1-.14,z,.7,2,.14);koerper(g,0,y0,z,W,D,h,.34,2,True);z+=h
    hd=[.6,.64,.68,.7,.74][st-1];S(33);dachj(g,0,y0,z-.03,W/2+.36,D/2+.36,W*.3,.05,hd,None,.26,True,st>4,9);giebel(g,0,y0-D/2+.02,z+hd*.34,W*.4,hd*.56,D*.4,st>3);first(g,0,y0,z+hd-.05,W*.6+.12,st>4,.8);z+=hd
    r=[.46,.55,.66,.8,.94][st-1];l=[1.45,1.6,1.8,2.0,2.2][st-1];[rohr([(x,y0,z-.1),(x,y0,z+.2+r*.3)],.06,gold,8,g,None,1) for x in(-.35,.35)];hantel2(T(0,y0,z+.2+r*.9,0,0,-.75),r,l,g)
    # Ringplatz aus Lehm mit Strohseil
    S(34);q=leer(T(.5,-1.2,0,0,0,0,[.8,.9,1,1,1.05][st-1]),g);drehk([(.82,.05),(.76,.2),(0,.2)],lehm,32,.02,q);torus(.58,.04,seil,q,T(0,0,.205),44,6);[Netz().box((k*.12,0,.204),(.04,.24,.012)).ob(weissb,.002,1,True,q) for k in(-1,1)]
    [kugel((x,y,r_*.8),r_,bruch,g,(1,1,.8),8) for x,y,r_ in((-1.5,-1.05,.2),(-1.15,-1.35,.15))];torus(.2,.02,seil,g,T(-1.5,-1.05,.17),16,5)
    if st>1:hantel2(T(-1.55,-.35,.3,0,0,-.5),.26,.85,g)
    if st>2:S(35);p=leer(T(-1.85,.35,0,0,0,0,.9),g);puppe(p);torlat(g,1.75,-.55,.9);[drehk([(.07,0),(.07,.95)],stroh_,10,.008,g,T(x,y,0)) or [torus(.075,.012,seil,g,T(x,y,q),10,4) for q in(.3,.6,.9)] for x,y in((1.9,.3),)]
    if st>3:S(36);tuermchen(g,W/2+.42,y0+.15,.05,.66,.7,.5,.36,st>4,1,.22);[nobori(g,k*2.0,1.2,2.0,zinnober if k>0 else weissb,k*.15) for k in(-1,1)]
    if st>4:S(37);torus(r*1.25,.03,gold,g,T(0,y0,z+.2+r*.9,.3,.1,0),60,8);tuermchen(g,-W/2-.42,y0+.15,.05,.66,.7,.5,.36,True,1,.22);sakura(g,2.0,-.2,.8)
@geb
def arena(st):# Turnierplatz, Wahrzeichen: Pokal
    S(41);hofj(2.8,st);cam=-pi/4;Netz().prisma(ngon(40,1.55),.06,.12).ob(sand,.02);torus(1.05,.02,weissb,None,T(0,0,.125),60,6);S(42)
    A=[cam+.55+i*(2*pi-1.1)/13 for i in range(14)];[drehk([(.06,.1),(.05,.62)],dunkel,8,.006,None,T(1.64*cos(a),1.64*sin(a),0)) for a in A];[rohr([(1.64*cos(a),1.64*sin(a),.52),(1.62*cos((a+b)/2),1.62*sin((a+b)/2),.43),(1.64*cos(b),1.64*sin(b),.52)],.02,zinnober,6) for a,b in zip(A,A[1:])]
    R=[(1.98,.3),(2.22,.55),(2.46,.8)][:[1,2,2,3,3][st-1]]
    for r,z in R:# Tribüne aus Holz
        n=Netz();k=24
        for i in range(k):a=cam+.72+(i+.5)*(2*pi-1.44)/k;n.box((0,0,z/2),(.24,2*pi*r/k*.86,z),T(r*cos(a),r*sin(a),.06,0,0,a),grau(.08))
        n.ob(eiche,.02)
    # Lagervorhang (Jinmaku) hinter den Rängen
    S(43);rr=R[-1][0]+.2;zt=R[-1][1]+.06;k=[11,13,13,15,15][st-1];B=[cam+.8+i*(2*pi-1.6)/k for i in range(k+1)]
    for a,b in zip(B,B[1:]):
        m_=(a+b)/2;l=2*rr*sin((b-a)/2);M=T(rr*cos(m_),rr*sin(m_),zt,0,0,m_);Netz().box((0,0,.3),(.03,l,.56),M).ob(weissb,.004,1,True);[Netz().box((0,0,q),(.036,l,.06),M).ob(schwarz,0,1,True) for q in(.05,.55)];drehk([(.13,-.02),(.13,.02)],zinnober,16,0,None,T((rr-.02)*cos(m_),(rr-.02)*sin(m_),zt+.3,0,pi/2,m_))
    [drehk([(.05,0),(.04,zt+.72)],dunkel,8,.006,None,T(rr*cos(a),rr*sin(a),0)) for a in B];[kugel((rr*cos(a),rr*sin(a),zt+.74),.05,gold,None,n=8) for a in B]
    if st>2:S(44);e=leer(T(rz=cam+pi/2)@T(0,-2.3,0));holztor(e,0,0,.8,st>4);[torlat(None,2.35*cos(cam+q),2.35*sin(cam+q),.85) for q in(-.42,.42)] if st<5 else 0
    S(46);s=[.62,.72,.85,1.0,1.18][st-1];p=pokalj(None,T(0,0,0,0,0,0,s))
    if st<4:kugel((0,0,1.62),.3,gold,p,(1,1,.5))
    else:kristall((0,0,1.35),.26,1.05,kristr,p,(0,0,0),6,.45);torus(.7,.028,gold,p,T(0,0,1.95,.18,.1,0),50,8)
    if st>3:[nobori(None,2.5*cos(cam+q),2.5*sin(cam+q),2.2,zinnober if q>0 else weissb,pi/4) for q in(2.2,-2.2)]
    if st>4:S(47);[tuermchen(leer(T(2.28*cos(cam+q),2.28*sin(cam+q),0,0,0,pi/4)),0,0,.05,.6,.6,.62,.36,True,1,.3) for q in(-.52,.52)];[taiko(None,1.15*cos(cam+q),1.15*sin(cam+q),pi/4,.7) for q in(2.5,-2.5)]
@geb
def schatz(st):# Goldener Pavillon, Wahrzeichen: Truhe
    S(61);hofj(2.5,st);g=leer(VIERTEL);S(62);W=[1.7,1.8,1.95,2.05,2.15][st-1];D=W*.82;y0=.5;zs=sockelj(g,0,y0,.05,W+.56,D+.56,[.3,.33,.36,.4,.44][st-1],.2);stiege(g,0,y0-D/2-.28-.2,zs,.7,3,.15)
    b_=W/2+.22;c_=D/2+.22;gelaender(g,[(-.42,y0-c_),(-b_,y0-c_),(-b_,y0+c_),(b_,y0+c_),(b_,y0-c_),(.42,y0-c_)],zs,.2);z=zs
    n=[1,1,2,2,3][st-1];F=[1,.72,.5];S(63)
    for i in range(n):
        w,d=W*F[i],D*F[i];hh=[.74,.58,.5][i];oben=i==n-1
        if i==0:
            koerper(g,0,y0,z,w,d,hh,.3,2);t=leer(T(0,y0-d/2-.06,z+hh*.45),g);drehk([(.28,-.08),(.28,.06),(.23,.08)],gold,30,.012,t,T(rx=pi/2));drehk([(.23,-.07),(.23,.1),(.19,.12)],schwarz,30,.012,t,T(rx=pi/2));torus(.11,.02,gold,t,T(0,-.14,0,pi/2,0,0),24,6);[rohr([(0,-.14,0),(.15*cos(a),-.14,.15*sin(a))],.014,gold,6,t,None,1) for a in[j*pi/3 for j in range(6)]];kugel((0,-.15,0),.04,kristr if st>2 else gold,t,n=12)
        else:
            Netz().box((0,y0,z+hh/2),(w,d,hh)).ob(goldw,.012,1,True,g);[Netz().box((a*w/2,y0+b*d/2,z+hh/2),(.08,.08,hh)).ob(dunkel,.01,1,True,g) for a in(-1,1) for b in(-1,1)];Netz().box((0,y0,z+hh-.04),(w+.05,d+.05,.06)).ob(dunkel,.01,1,True,g);[fensterj(g,T(q*w/2,y0-d/2,z+hh*.3),min(.3,w*.2),.24,3) for q in((-.5,.5) if w>1.2 else (0,))];bb=w/2+.12;cc=d/2+.12;gelaender(g,[(-bb,y0-cc),(bb,y0-cc),(bb,y0+cc),(-bb,y0+cc)],z+.02,.14,None,True)
        z+=hh
        if not oben:hr=.3;dachj(g,0,y0,z-.03,w/2+.3,d/2+.3,W*F[i+1]/2-.02,D*F[i+1]/2-.02,hr,None,.2,True,st>4);z+=hr
        else:hd=[.5,.52,.5,.5,.48][st-1];dachj(g,0,y0,z-.03,w/2+.32,d/2+.32,.2,.14,hd,None,.24,True,st>3);z+=hd
    s=[1.0,1.08,1.15,1.25,1.4][st-1];Netz().box((0,y0,z-.03),(s*.8,s*.52,.1)).ob(gold,.02,2,True,g);kiste(leer(T(0,y0,z+.02),g),s)
    S(64);muenzen(1.45,-1.25,.08,.3+.04*st,.18+.04*st,40+25*st,g);muenzen(-1.4,-1.35,.08,.22+.04*st,.12+.04*st,25+18*st,g) if st>1 else 0
    if st>2:S(65);kiste(leer(T(-1.85,-.45,.06,0,0,.35),g),.6);[torlat(g,k*.75,-1.95,.85) for k in(-1,1)]
    if st>3:S(66);matsu(g,2.0,.2,.8)
    if st>4:S(67);torus(1.0,.03,gold,g,T(0,y0,z+.5*s,.12,0,0),60,8);[kristall((1.0*cos(a),y0+1.0*sin(a),z+.42*s+.1*sin(a)),.08,.3,(kristr,blau,viol)[i%3],g,(0,0,0),6,.5) for i,a in enumerate(np.linspace(0,2*pi,9)[:-1])];[nobori(g,k*2.05,.95,2.0,zinnober,k*.12) for k in(-1,1)]
@geb
def farm(st):# Reishof mit Wasserrad, Wahrzeichen: Apfel
    S(71);hofj(2.6,st);g=leer(VIERTEL);S(72);reisfeld(g,.35,-1.7,1.9,.56);reisfeld(g,.6,-1.02,1.6,.56) if st>1 else 0;reisfeld(g,-1.55,-.85,.75,.95) if st>3 else 0
    h=[.6,.64,.68,.72,.76][st-1];w,d=[(1.5,1.3),(1.6,1.35),(1.7,1.4),(1.8,1.45),(1.9,1.5)][st-1];x0,y1=-.85,.8;S(73)
    Netz().box((x0,y1,.1),(w+.24,d+.24,.12)).ob(bruch,.03,2,True,g);koerper(g,x0,y1,.16,w,d,h,.4,1,True);hd=[.85,.9,.95,1.0,1.05][st-1];reetdach(g,x0,y1,.16+h-.04,w,d,hd)
    s=[.55,.65,.78,.9,1.05][st-1];drehk([(.24,0),(.16,.16)],gold,14,.01,g,T(x0,y1,.16+h+hd-.04));apfel(g,T(x0,y1,.16+h+hd+.08,0,.08,0,s))
    # Vogelscheuche
    q=leer(T(1.95,-.3,0,0,0,-.3),g);rohr([(0,0,0),(0,0,.95)],.03,dunkel,6,q,None,1);rohr([(-.35,0,.72),(.35,0,.72)],.025,dunkel,6,q,None,1);drehk([(.1,.5),(.16,.62),(.14,.84)],indigo,10,.01,q);kugel((0,0,.98),.11,stroh_,q,n=10);drehk([(.27,1.04),(.02,1.2)],stroh_,14,.005,q)
    if st>2:# Mühle mit Wasserrad
        S(75);xm,ym=1.3,1.0;hm=[0,0,.7,.76,.82][st-1];Netz().box((xm,ym,.1),(1.1,1.0,.12)).ob(bruch,.03,2,True,g);koerper(g,xm,ym,.16,.95,.85,hm,.4,1);satteldach(g,xm,ym,.16+hm-.02,.95,.85,.5,.22)
        r=.6;q=leer(T(xm-.05,ym-.66,.2+r),g);[torus(r,.035,dunkel,q,T(0,k*.1,0,pi/2,0,0),32,6) for k in(-1,1)];[rohr([(0,0,0),(r*cos(a),0,r*sin(a))],.025,dunkel,6,q,None,1) for a in np.arange(0,6.28,pi/4)];[Netz().box((0,0,0),(.07,.26,.2),T(r*cos(a),0,r*sin(a),0,-a,0)).ob(eiche,.006,1,True,q) for a in np.arange(0,6.28,pi/6)];rohr([(0,.25,0),(0,-.16,0)],.06,dunkel,8,q,None,1);kugel((0,-.17,0),.07,gold,q,n=10)
        Netz().box((xm-.05,ym-.66,.09),(1.6,.42,.03)).ob(wasser,.004,1,True,g);Netz().box((xm-.05,ym-.66,.075),(1.72,.54,.05)).ob(bruch,.02,2,True,g)
    else:S(74);[ballen(g,x,y,z,.3) for x,y,z in((1.4,1.0,.06),(1.75,1.0,.06),(1.58,1.0,.34))]
    if st>3:S(76);[ballen(g,x,y,z,1.2) for x,y,z in((-2.0,-.05,.06),(-2.0,.32,.06),(-2.0,.13,.34))];bambus(g,-1.9,1.5,1.3,4)
    if st>4:S(77);torus(.72*s,.03,gold,g,T(x0,y1,.16+h+hd+.08+.5*s,.15,.1,0),50,8);apfelbaum(g,.35,1.75);torlat(g,-.3,-1.1,.8)
@geb
def brunnen(st):# Heilquelle im Fels, Wahrzeichen: Herz
    S(81);hofj(2.35,st);e=leer(VIERTEL);R=[1.05,1.15,1.25,1.32,1.4][st-1];S(82);rf=lambda a:1+.07*sin(a*3)+.05*cos(a*2)
    Netz().prisma([(R*rf(a)*cos(a),R*rf(a)*sin(a)) for a in np.linspace(0,2*pi,40)[:-1]],.06,.2).ob(wasser,.01,2,True,e);q=Netz();[q.box((0,0,.15),(.3+U(0,.14),.26+U(0,.1),.22+U(0,.16)),T((R+.1)*rf(a)*cos(a),(R+.1)*rf(a)*sin(a),0,U(-.12,.12),U(-.12,.12),a+U(-.3,.3)),grau(.15),.03) for a in np.arange(0,6.28,.22)];q.ob(bruch,.05,2,True,e);[torus(q_,.016,weissf,e,T(.1,-.1,.203),40,5) for q_ in(R*.4,R*.62)]
    # Felsinsel mit dem Herz
    [ton(kugel((x,y,z),r,bruch,e,(1,1,.75),7),U(.8,1.15)) for x,y,z,r in((0,0,.3,.42),(.28,.1,.2,.3),(-.25,.12,.24,.3),(.05,-.28,.18,.26))];z=.6
    if st>2:# Brunnenhaus auf vier Pfosten
        S(83);hp=[0,0,1.25,1.3,1.4][st-1];[Netz().box((a*.6,b*.6,.2+hp/2),(.1,.1,hp)).ob(dunkel,.01,1,True,e) for a in(-1,1) for b in(-1,1)];[Netz().box((0,b*.6,.2+hp-.05),(1.36,.08,.1)).ob(dunkel,.01,1,True,e) for b in(-1,1)];[Netz().box((a*.6,0,.2+hp-.05),(.08,1.36,.1)).ob(dunkel,.01,1,True,e) for a in(-1,1)];hd=.5;dachj(e,0,0,.2+hp-.03,.95,.95,.12,.12,hd,None,.24,True,st>3);z=.2+hp+hd-.04
    s=[.62,.8,.85,1.05,1.3][st-1];drehk([(.12,z-.06),(.08,z+.18),(.17,z+.27)],gold,16,.01,e);herz2(e,T(0,0,z+.27+.6*s,0,0,0,s))
    # Bambusrohr, aus dem das Wasser läuft
    S(84);x1=-R*.78;rohr([(x1,.25,.1),(x1,.25,.95)],.045,bamb,8,e,None,1);rohr([(x1-.12,.25,.86),(x1+.5,.2,.7)],.035,bamb,8,e,None,1);rohr([(x1+.5,.2,.69),(x1+.56,.19,.5),(x1+.58,.18,.2)],lambda t:.022+.012*t,wasser2,6,e)
    if st>1:bambus(e,-1.65,.75,1.5,5);bambus(e,1.7,.85,1.3,4)
    if st>2:[torlat(e,k*1.15,-1.7,.85) for k in(-1,1)]
    if st>3:S(85);bruecke(e,T(0,-R*.6,.1,0,0,pi/2),R*1.25,.34,.22);sakura(e,1.75,-.55,.85)
    if st>4:# obere Quelle auf dem Fels mit Wasserfall
        S(86);[ton(kugel((1.25+x,.95+y,z_),r,bruch,e,(1,1,.8),7),U(.8,1.15)) for x,y,z_,r in((0,0,.35,.5),(.3,-.25,.22,.34),(-.35,-.1,.25,.34),(.1,.3,.3,.4))];drehk([(.26,.76),(.3,.82),(.0,.82)],wasser,14,.004,e,T(1.25,.95,0));rohr([(1.1,.75,.82),(1.0,.62,.6),(.95,.52,.22)],lambda t:.05+.03*t,wasser2,7,e)
        torus(.78*s,.028,gold,e,T(0,0,z+.27+.6*s,.2,.1,0),60,8);matsu(e,-1.8,-.7,.7)
@geb
def bank(st):# Handelshaus mit Wechselstube, Wahrzeichen: Goldmünze
    S(91);hofj(2.5,st);g=leer(VIERTEL);S(92);W=[1.9,2.0,2.15,2.25,2.35][st-1];D=1.4;y0=.65;h=[.84,.86,.9,.92,.95][st-1];z=sockelj(g,0,y0,.05,W+.24,D+.24,.22,.14,.22);stiege(g,0,y0-D/2-.12-.14,z,.9,2,.14)
    koerper(g,0,y0,z,W,D,h,.3,0);bo=W*.56;Netz().box((0,y0-D/2-.01,z+h*.42),(bo,.06,h*.8)).ob(mat('#170f0a',0,.9,0,5,0,None,0,var=0),.004,1,True,g);[Netz().box((k*bo/2,y0-D/2-.03,z+h*.42),(.08,.1,h*.84)).ob(dunkel,.01,1,True,g) for k in(-1,1)];Netz().box((0,y0-D/2-.03,z+h*.84),(bo+.16,.1,.08)).ob(dunkel,.01,1,True,g)
    Netz().box((0,y0-D/2-.1,z+.16),(bo-.12,.22,.3)).ob(eiche,.012,1,True,g);[drehk([(.05,0),(.05,.012)],gold,12,0,g,T(x,y0-D/2-.12+U(-.04,.04),z+.31+.012*j,0,0,0,(1.3,.8,1))) for x in(-.3,-.05,.24) for j in range(int(U(2,5)))];noren(g,T(0,y0-D/2-.07,z+h*.84-.34),bo,.32,indigo,4);FL.append((0,y0-D/2,z+h*.4,.5,g))
    [fensterj(g,T(k*(W/2-.2),y0-D/2,z+h*.42),.24,.3,3) for k in(-1,1)]
    z+=h;S(93)
    if st>2:f2=[0,0,.56,.6,.62][st-1];hr=.36;dachj(g,0,y0,z-.03,W/2+.34,D/2+.34,W*f2/2-.02,D*f2/2-.02,hr,None,.22,True,st>4,9);z+=hr;h2=[0,0,.5,.54,.58][st-1];koerper(g,0,y0,z,W*f2,D*f2,h2,0,2);z+=h2;w2,d2=W*f2,D*f2
    else:w2,d2=W,D
    hd=[.6,.62,.56,.58,.6][st-1];dachj(g,0,y0,z-.03,w2/2+.34,d2/2+.34,w2*.3,.05,hd,None,.24,True,st>3,9);giebel(g,0,y0-d2/2+.02,z+hd*.32,w2*.46,hd*.58,d2*.4,st>3);first(g,0,y0,z+hd-.05,w2*.6+.12,st>4,.8);muenze(g,T(0,y0-d2/2-.12,z+hd*.56,0,0,0,.15),gold,goldd);z+=hd
    s=[.62,.72,.8,.9,1.08][st-1];drehk([(.3,z-.12),(.2,z),(.13,z+.12)],gold,20,.01,g,T(0,y0,0));muenze(g,T(0,y0,z+.08+.95*s,0,0,0,s),gold,goldd)
    if st>1:S(94);[ballen(g,x,y_,z_,.2) for x,y_,z_ in((1.5,-1.0,.06),(1.85,-1.0,.06),(1.68,-1.0,.34),(1.6,-1.42,.06))];kiste(leer(T(-1.6,-1.2,.06,0,0,.3),g),.58);muenzen(-1.15,-1.6,.08,.24,.16,40,g)
    if st>2:# Waage
        q=leer(T(-1.9,-.3,0),g);drehk([(.16,0),(.13,.08),(.05,.14),(.04,1.5)],gold,12,.005,q);rohr([(-.42,0,1.4),(0,0,1.54),(.42,0,1.45)],.035,gold,8,q)
        for k_,zz in((-1,.9),(1,.97)):[rohr([(k_*.42,0,1.4 if k_<0 else 1.45),(k_*.42+dx,dy,zz)],.009,stahl,4,q,None,1) for dx,dy in((.17,0),(-.08,.15),(-.08,-.15))];drehk([(.05,-.08),(.2,0),(.19,.02)],gold,18,0,q,T(k_*.42,0,zz))
    if st>3:S(95);tuermchen(g,W/2+.4,y0+.2,.05,.62,.7,.5,.36,st>4,1,.22);[torlat(g,k*1.0,-1.9,.85) for k in(-1,1)]
    if st>4:S(96);torus(1.25,.03,gold,g,T(0,y0,z+.08+.95*s,.14,.1,0),70,8);[drehk([(.12,-.02),(.12,.02)],gold,18,.005,g,T(1.25*cos(a),y0+1.25*sin(a),z+.08+.95*s+.16*sin(a),pi/2,0,.3)) for a in np.linspace(0,2*pi,8)[:-1]];matsu(g,-2.0,.8,.8)
@geb
def radio(st):# Wachturm mit Signalhorn, Wahrzeichen: Horn
    S(101);hofj(2.35,st);g=leer(VIERTEL);H=[1.5,1.8,2.15,2.4,2.65][st-1];S(102);y0=.45;z0=sockelj(g,0,y0,.05,1.6,1.6,.24,.16,.24)
    a0,a1=.66,.46;L=[(-1,-1),(1,-1),(1,1),(-1,1)];[rohr([(a0*x,y0+a0*y,z0),(a1*x,y0+a1*y,H)],.065,dunkel,8,g,None,1) for x,y in L];ZZ=list(np.arange(z0+.5,H-.25,.55));af=lambda zz:a0+(a1-a0)*(zz-z0)/(H-z0)
    for zz in ZZ:a=af(zz);[rohr([(a*L[i][0],y0+a*L[i][1],zz),(a*L[(i+1)%4][0],y0+a*L[(i+1)%4][1],zz)],.04,dunkel,6,g,None,1) for i in range(4)]
    for u,o in zip([z0]+ZZ,ZZ+[H]):a,b=af(u),af(o);[rohr([(a*L[i][0],y0+a*L[i][1],u),(b*L[(i+1)%4][0],y0+b*L[(i+1)%4][1],o)],.025,eiche,6,g,None,1) for i in range(4)]
    # Leiter und Plattform
    [rohr([(k*.13,y0-a0-.35,.06),(k*.13,y0-a1-.12,H)],.022,eiche,6,g,None,1) for k in(-1,1)];[rohr([(-.13,y0-a0-.35+(a0+.23-a1)*t,.06+(H-.06)*t),(.13,y0-a0-.35+(a0+.23-a1)*t,.06+(H-.06)*t)],.018,eiche,5,g,None,1) for t in np.linspace(.08,.94,int(H/.2))]
    Netz().box((0,y0,H+.04),(1.36,1.36,.08)).ob(dunkel,.012,1,True,g);gelaender(g,[(-.2,y0-.64),(-.64,y0-.64),(-.64,y0+.64),(.64,y0+.64),(.64,y0-.64),(.2,y0-.64)],H+.08,.22);[Netz().box((a*.5,y0+b*.5,H+.08+.48),(.08,.08,.96)).ob(dunkel,.01,1,True,g) for a in(-1,1) for b in(-1,1)]
    S(103);s=[.6,.68,.76,.84,.95][st-1];hornj(g,T(0,y0-.05,H+.56,.12,0,0),s);dachj(g,0,y0,H+1.0,.84,.84,.1,.1,.5,None,.22,True,st>3);kugel((0,y0,H+1.52),.07,gold,g,n=10)
    if st>1:S(104);taiko(g,1.45,-1.05,-.5,.85)
    if st>2:[hornj(g,T(k*.52,y0-.25,z0+(H-z0)*.6,.1,0,k*.75),.42) for k in(-1,1)];[nobori(g,k*1.6,.2,1.9,zinnober if k<0 else weissb,k*.12) for k in(-1,1)];torlat(g,-1.4,-1.2,.85)
    if st>3:S(105);[torus(q,.03,papier,g,T(0,y0-.9-.28*i,H+.6+.04*i,pi/2,0,0),50,6) for i,q in enumerate((.5,.72,.95))]
    if st>4:S(106);tuermchen(g,-1.6,1.0,.05,.6,.6,.5,.34,True,1,.2);kristall((0,y0,H+1.56),.1,.42,blau,g);matsu(g,1.75,.95,.75)
@geb
def kino(st):# Schattenspielbühne, Wahrzeichen: Filmrolle
    S(111);hofj(2.6,st);g=leer(VIERTEL);b=[.95,1.08,1.2,1.32,1.42][st-1];h=[1.15,1.3,1.5,1.62,1.75][st-1];S(112);y=1.0
    Netz().box((0,y+.15,.12),(b*2+.9,.9,.2)).ob(bruch,.03,2,True,g);[Netz().box((k*(b+.14),y,.2+(h+.5)/2),(.17,.17,h+.5)).ob(dunkel,.012,1,True,g) for k in(-1,1)];Netz().box((0,y,h+.66),(b*2+.62,.2,.14)).ob(dunkel,.012,1,True,g);Netz().box((0,y,.3),(b*2+.3,.14,.2)).ob(dunkel,.012,1,True,g)
    lw=leucht('#ffe2a8',1.25,'#fff4d8');z0=.4;Netz().box((0,y+.02,z0+(h+.2)/2),(b*2+.12,.04,h+.2)).ob(lw,.004,1,True,g);FL.append((0,y,z0+h*.5,.8,g))
    # Schattenbilder: Burg, Sonne, Reiter mit Lanze
    sw=mat('#141016',0,.9,0,5,0,None,0,var=0);k=h*.62;platte2d([(x*k,q*k) for x,q in((-.5,0),(-.5,.25),(-.6,.25),(-.34,.4),(-.34,.58),(-.46,.58),(-.2,.74),(-.2,.88),(-.3,.88),(0,1.1),(.3,.88),(.2,.88),(.2,.74),(.46,.58),(.34,.58),(.34,.4),(.6,.25),(.5,.25),(.5,0))],.02,sw,.002,g,T(-b*.48,y-.02,z0+.02));drehk([(.2,-.01),(.2,.01)],zinnober,28,0,g,T(b*.42,y-.02,z0+h*.82,pi/2,0,0))
    fig=lambda P,w=.035:rohr([(x,y-.03,z0+z_) for x,z_ in P],w,sw,6,g,None,3);fig([(b*.2,.42),(b*.4,.47),(b*.62,.42),(b*.74,.58)],.075);[fig([(b*x,.4),(b*(x+d_),.08)],.028) for x,d_ in((.22,-.06),(.3,.04),(.55,-.03),(.62,.07))];fig([(b*.42,.5),(b*.42,.78)],.06);kugel((b*.42,y-.03,z0+.88),.07,sw,g,(1,.4,1),12);fig([(b*.26,.95),(b*.8,.5)],.015);Netz().box((0,y-.03,z0+.03),(b*2+.1,.02,.06)).ob(sw,0,1,True,g)
    S(113);zt=h+.73;dachj(g,0,y,zt-.03,b+.62,.6,b*.62,.05,.44,None,.24,True,st>3,11);first(g,0,y,zt+.39,b*1.24+.12,st>4,.8);zt+=.44
    s=[.5,.6,.7,.82,.96][st-1];rohr([(0,y,zt-.08),(0,y,zt+.14)],.05,gold,8,g,None,1);rollej(g,T(0,y,zt+.1+.76*s),s,st>3)
    # Sitzkissen auf Matten
    n=[1,2,2,3,3][st-1];Netz().box((0,-.1-.25*n,.085),(2.3,.5*n+.16,.06)).ob(tatami,.01,1,True,g);[Netz().box((x,.05-.5*i-.25,.15),(.3,.3,.07)).ob(zinnober if (j+i)%2 else indigo,.03,2,True,g) for i in range(n) for j,x in enumerate((-.86,-.43,0,.43,.86))]
    if st>1:[vorhang(g,k*(b-.14),y-.14,z0,.4,h+.14,zinnober) for k in(-1,1)]
    if st>2:S(114);lampen([(-b-.3,y-.14),(b+.3,y-.14)],h+.52,papier,.055,.24,False,g);[torlat(g,k*1.9,-.75,.9) for k in(-1,1)]
    if st>3:[nobori(g,k*(b+.75),y-.1,2.1,zinnober if k>0 else weissb,k*.1) for k in(-1,1)]
    if st>4:S(115);torus(1.05*s,.03,gold,g,T(0,y,zt+.1+.76*s,pi/2-.2,0,0),60,8);sakura(g,-2.05,.2,.85);matsu(g,2.05,.25,.7)
@geb
def festung(st):# Burgwall mit Ecktürmen, Wahrzeichen: Schwert im Fels
    S(131);hofj(2.75,st);g=leer(VIERTEL);S(132);W=[2.5,2.65,2.8,2.9,3.0][st-1];hs=[.4,.48,.56,.64,.72][st-1];y0=.15;z=sockelj(g,0,y0,.05,W,W,hs,.3);Netz().box((0,y0,z+.01),(W-.16,W-.16,.04)).ob(kies,.01,1,True,g);stiege(g,0,y0-W/2-.3,z,.8,4,.16)
    a=W/2-.1
    if st>1:# weiße Mauer ringsum, vorn mit Tor
        S(133);dobei(g,(-a,y0+a),(a,y0+a),z);dobei(g,(-a,y0-a),(-a,y0+a),z);dobei(g,(a,y0+a),(a,y0-a),z);[dobei(g,(k*a,y0-a),(k*.55,y0-a),z) if k<0 else dobei(g,(k*.55,y0-a),(k*a,y0-a),z) for k in(-1,1)];holztor(leer(T(0,0,z),g),0,y0-a,.5,st>4)
    else:k=Netz();[k.box((x,y0+b*a,z+.2),(.07,.07,.44),None,grau(.1)) for x in np.arange(-a,a+.01,.2) for b in(-1,1) if not(b<0 and abs(x)<.45)];[k.box((b*a,y0+y,z+.2),(.07,.07,.44),None,grau(.1)) for y in np.arange(-a+.2,a-.19,.2) for b in(-1,1)];k.ob(dunkel,.01,1,True,g)
    if st>2:S(134);[tuermchen(g,k*(a-.22),y0-a+.22,z,.62,.62,.5,.36,st>4,1) for k in(-1,1)]
    if st>3:[tuermchen(g,k*(a-.22),y0+a-.22,z,.62,.62,.62,.38,st>4,1) for k in(-1,1)]
    # Fels mit Seil, darin das Schwert
    S(135);[ton(kugel((x,y0+y,z+z_),r,bruch,g,(1,1,.8),7),U(.8,1.15)) for x,y,z_,r in((0,0,.3,.72),(.45,.15,.18,.45),(-.45,-.12,.2,.48),(.08,-.45,.15,.42))];torus(.66,.045,seil,g,T(0,y0,z+.45,.08,0,0),28,6);[Netz().box((.66*cos(w),y0+.66*sin(w)-.02,z+.3),(.1,.014,.22)).ob(weissb,.002,1,True,g) for w in(-2.3,-1.57,-.85)]
    s=[1.3,1.5,1.7,1.85,2.0][st-1];katana(g,T(-.02,y0,z+.62,0,.1,0),s)
    if st>2:[nobori(g,k*(a-.75),y0+a-.5,1.9+.1*st,zinnober if k<0 else weissb,k*.12) for k in(-1,1)]
    if st>4:S(136);[torus(q,.026,papier,g,T(0,y0,z+.62+zz*s,.3,.15*k,0),50,6) for q,zz,k in((.8,.9,1),(.6,1.35,-1))];kristall((0,y0,z+.62+2.62*s),.1,.4,blau,g);[torlat(g,k*.95,y0-W/2-.75,.8) for k in(-1,1)]
@geb
def bauplatz(st):# abgesteckter Bauplatz mit Bambusgerüst
    S(141);hofj(2.35,1);e=leer(VIERTEL);Q=[(-1.6,-1.4),(1.6,-1.4),(1.6,1.4),(-1.6,1.4)];[drehk([(.07,0),(.055,.6)],dunkel,8,.006,e,T(x,y,0)) for x,y in Q];[rohr([(*a,.5),((a[0]+b[0])/2,(a[1]+b[1])/2,.38),(*b,.5)],.022,zinnober,6,e) for a,b in zip(Q,Q[1:]+Q[:1])]
    sockelj(e,-.45,.5,.05,1.5,1.2,.36,.2,.18)
    P=[(x,y) for x in(-1.35,.45) for y in(-.25,1.25)];[rohr([(x,y,0),(x,y,1.95)],.035,bamb,6,e,None,1) for x,y in P];[rohr([(-1.45,y,zz),(.55,y,zz)],.03,bamb,6,e,None,1) for y in(-.25,1.25) for zz in(.95,1.7)];[rohr([(x,-.35,zz),(x,1.35,zz)],.03,bamb,6,e,None,1) for x in(-1.35,.45) for zz in(1.0,1.75)];Netz().box((-.45,.5,1.79),(1.7,.5,.04)).ob(hinoki,.01,1,True,e);[torus(.045,.012,seil,e,T(x,y,zz),8,4) for x,y in P for zz in(.97,1.72)]
    [Netz().box((1.1,-.75+.13*i,.11+.1*(i//3)),(.95,.11,.1),None,grau(.08)).ob(hinoki,.012,1,True,e) for i in range(5)];k=Netz();[k.box((1.15+.01*j,.45,.09+.045*j),(.5,.34,.04),None,grau(.1)) for j in range(6)];k.ob(ziegelj,.008,1,True,e);[Netz().box((x,y,.17),(.34,.3,.24),T(rz=.3*i),grau(.12),.02).ob(bruch,.04,2,True,e) for i,(x,y) in enumerate(((-.3,-.9),(.15,-1.0),(-.1,-.95)))]
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);hofj(2.5,st);g=leer(VIERTEL);S(122);wk.kammer(g,wk.ph(st),wk.pal(wand=kalk,wand2=dunkel,rahmen=dunkel,rand=gold,dach=ziegelj,dachart='kegel',fenster=papier,tuer=dunkel,holz=dunkel,stoff=zinnober,licht=papier,z0=.1))
@geb
def akad(st):# Baum des Wissens: alte Kirsche, Wahrzeichen: Doktorhut
    S(151);hofj(2.5,st);e=leer(VIERTEL);S(152);a=[0,0,1,1,2][st-1];x0=-.6 if a else -.35;y0=.4
    if a:zt=sockelj(e,x0,y0,.05,1.5,1.5,[0,.48,.6][a],.24);stiege(e,x0,y0-.75-.24,zt,.6,4,.15);gelaender(e,[(x0-.3,y0-.82),(x0-.82,y0-.82),(x0-.82,y0+.82),(x0+.82,y0+.82),(x0+.82,y0-.82),(x0+.3,y0-.82)],zt,.18)
    else:zt=.06
    s=[.78,1.0,1.18][a];t=leer(T(x0,y0,zt,0,0,0,s),e);rohr([(0,0,-.1),(.08,0,.5),(-.06,.02,1.0),(.05,0,1.45)],lambda q:.27*(1-q)+.13,dunkel,10,t);[rohr([(0,0,.14),(.4*cos(w),.4*sin(w),.03),(.6*cos(w),.6*sin(w),-.08)],lambda q:.1*(1-q)+.03,dunkel,7,t) for w in np.arange(.3,6.28,1.05)]
    [rohr([(0,0,1.2),(.45*cos(w),.45*sin(w),1.6),(.8*cos(w),.8*sin(w),1.85+U(-.1,.2))],lambda q:.1*(1-q)+.03,dunkel,7,t) for w in np.arange(0,6.28,1.26)];torus(.25,.03,seil,t,T(0,0,.72),20,6);[Netz().box((.26*cos(w),.26*sin(w)-.01,.6),(.07,.012,.17)).ob(weissb,.002,1,True,t) for w in(-2.3,-1.57,-.85)]
    S(153)
    for _ in range([12,20,28][a]):r=U(0,1)**.6;w=U(0,6.28);ton(kugel((r*1.0*cos(w),r*.85*sin(w),1.75+(1-r)*.62+U(-.1,.12)),U(.3,.44),bluete,t,(1.1,1.1,.8),12),U(.85,1.2))
    k=Netz();[k.prisma(ngon(5,.04,U(0,3),x0+U(-1.3,1.3),y0+U(-1.4,.9)),zt*0+.064,.072) for _ in range(26)];k.ob(bluete,0,1,True,e)
    # Papierlaternen an den Ästen
    for i in range([1,2,3][a]):w=[-.9,-2.2,.3][i];px,py=.82*cos(w),.82*sin(w);rohr([(px,py,1.75),(px,py,1.42)],.008,schwarz,4,t,None,1);drehk([(.03,1.42),(.07,1.38),(.07,1.26),(.03,1.22)],papier,10,.004,t,T(px,py,0));FL.append((x0+px*s,y0+py*s,zt+1.32*s,.35,e))
    if not a:# Lehrpult mit Hut
        S(154);p=leer(T(1.05,-.8,0),e);rohr([(0,0,.05),(0,0,.62)],.04,dunkel,7,p,None,1);Netz().box((0,0,.66),(.5,.36,.05),T(rx=.3)).ob(hinoki,.01,1,True,p);doktorhut(p,T(0,0,.72,.3,0,.4),.42)
    else:# Gelehrtenturm mit dem Hut als Dach, Brücke zur Terrasse
        S(155);xt,yt=1.3,.5;zh=tuermchen(e,xt,yt,.05,.7,.7,[0,.6,.72][a],.34,a>1,1,[0,.48,.6][a]);doktorhut(e,T(xt,yt,zh-.02,0,0,.4),[0,.82,1.0][a]);bruecke(e,T((x0+.82+xt-.42)/2,y0+.05,zt-.08),xt-.42-x0-.82+.1,.3,.1)
        [torlat(e,x,-1.85,.85) for x in(x0-.55,x0+.55)]
    if a>1:S(156);[nobori(e,k*2.0,1.2,2.0,zinnober if k>0 else weissb,k*.12) for k in(-1,1)];torus(.62,.028,gold,e,T(xt,yt,zh+.2,.2,.1,0),50,8);bambus(e,2.05,-.6,1.2,4)
def setze(f,st,M=None):
    sk={('rathaus',5):.88,('rathaus',4):.94,('bib',5):.92}.get((f.__name__,st),1.3 if f.__name__=='festung' else None)# die Festung hat das größere Bild (9,4 Baueinheiten) und füllt es wie in den anderen Zeitaltern
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st);kit._st.ob(fels_,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
if __name__=='__main__':
    import time;t0_=time.time();nm=sys.argv[1];PR=int(sys.argv[3]) if len(sys.argv)>3 else 16;W=int(sys.argv[4]) if len(sys.argv)>4 else 400;tr='t' in sys.argv[5:]
    ST=[int(x) for x in sys.argv[2].split(',')];NM=list(G) if nm=='alle' else nm.split(',')
    for nm in NM:
        for st in ST:
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
            try:setze(G[nm],st)
            except Exception as ex:import traceback;traceback.print_exc();print('FEHLER',nm,st);continue
            o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde if tr else gruen,0);o.is_shadow_catcher=tr
            szene((0,0,2.75) if nm=='festung' else (0,0,1.95),9.4 if nm=='festung' else 7.7,W,W,PR,aus=f'j_{nm}_{st}.png',richt=RI,trans=tr)# die Festung hat in der App ein größeres Bild (9,4 Baueinheiten);print(nm,st,round(time.time()-t0_),'s',flush=True)
