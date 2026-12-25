# Zweite Runde Tiere, düsterer und kantiger (Ketten, Knochen, gebrauchtes Metall): python tiere4.py spinne|knochen|tiger|phoenix <Proben> <Breite> [t]   Ausgabe t_<name>.png, Blickrichtung -y
import sys;from tiere3 import *
def kette_(par,P,m,gl=.05,d=.014):# Kettenglieder entlang einer Linie
    P=[V(p) for p in P];C=[]
    for i in range(len(P)-1):
        a,b,c,e=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for u in np.linspace(0,1,24)[:-1]:C.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-e)*u*u+(3*b-a-3*c+e)*u**3))
    C.append(P[-1]);l=0;zi=0;k=0
    for i in range(len(C)-1):
        d_=(C[i+1]-C[i]);
        if l>=zi:
            M=Matrix.Translation(C[i])@d_.to_track_quat('X','Z').to_matrix().to_4x4()@T(0,0,0,pi/2*(k%2),0,0);torus(gl,d,m,par,M@T(s=(1.35,.82,1)),14,6);zi+=gl*1.75;k+=1
        l+=d_.length
def platte(par,g,lo,hi,h,c,r,m,kante,d,rot=(0,0,0),kd=.016):a=Feld();a.b(c,r,rot,.05,0,0,0);ruest(par,g,a,lo,hi,h,m,kante,d,kd)
def spinne():# Kampfspinne: Obsidianpanzer, violette Adern, Knochenmaske, Sattel, Ketten
    S(41);ch=riss('#1a1622',1.15,.03,1.9,'#9a3cff',ro=.32,bump=.45,bs=7,kante=.8,kc='#8a80a8',dreck=.7,dc='#040208',var=.14,coat=.35);be=mat('#15121b',.25,.3,.45,11,.75,'#6a6288',.65,'#040208',.14,coat=.3);bn=mat('#b8ab90',0,.6,.35,8,.5,'#efe6cc',.8,'#2a1e10',.16);st_=mat('#5a5e6c',.8,.38,.2,9,.85,'#dfe4f4',.7,'#08080c',.12);rost=mat('#6a4a34',.7,.5,.35,10,.7,'#e0b088',.7,'#120804',.2);gl=leucht('#a03cff',2.0,'#dcb0ff');au=leucht('#b030ff',1.7,'#e0a0ff');tuch=mat('#5a1420',0,.82,.45,9,.35,'#c8605a',.65,'#0e0204',.16);fe=mat('#2c2438',0,.8,.3,7,.35,'#7a6a9a',.6,'#050308',.15,sheen=.3);haut=mat('#4a3f5c',0,.6,.3,8,.3,'#8a7aa8',.6,'#0a0610',.14)
    f=Feld();f.e((0,1.55,2.35),(1.02,1.28,.92),(.25,0,0),k=.1,mir=0);f.e((0,2.55,2.75),(.45,.45,.4),k=.4,mir=0);f.k((0,.6,1.95),(0,.25,1.85),.26,.3,.15,0,0);f.e((0,-.4,1.85),(.72,.85,.5),(-.08,0,0),k=.15,mir=0);f.e((0,-1.2,1.95),(.46,.42,.4),k=.18,mir=0);f.k((.2,-1.45,1.8),(.25,-1.75,1.35),.2,.17,.1)
    lo,hi=(-1.35,-2.0,.9),(1.35,3.2,3.6);h=.024;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,ch,g,par=r)
    fell(r,g,lo,h,lambda x,y,z:.16 if y>.5 and z<2.5 else .1 if y>.5 else(.13 if z<1.75 and y>-1.3 else 0),fe,1500,zug=lambda x,y,z:(.2*np.sign(x),1,-.3),hell=.35)
    # Knochenmaske mit acht Augen, Kieferklauen
    a=Feld();a.b((0,-1.5,2.12),(.95,.62,.6),(-.25,0,0),.08,0,0,0);ruest(r,g,a,lo,hi,h,bn,rost,.07,.018)
    for k in(-1,1):
        for x,y,z,q in((.13,-1.62,2.05,.095),(.32,-1.5,2.08,.075),(.14,-1.52,2.27,.06),(.3,-1.36,2.3,.05)):kugel((k*x,y,z),q*1.35,schwarz,r,(1,.7,1),16);kugel((k*x,y-.035,z),q,au,r,(1,.9,1),16)
        horn_((k*.25,-1.78,1.38),(k*.34,-1.98,1.0),(k*.1,-1.98,.72),.13,r,bn);horn_((k*.34,-1.3,2.4),(k*.5,-1.5,2.7),(k*.42,-1.95,2.86),.09,r,bn);rohr([(k*.4,-1.35,1.75),(k*.62,-1.75,1.85),(k*.55,-2.1,1.45),(k*.5,-2.2,1.15)],lambda t:.09*(1-t)+.03,be,9,r)
        [zahn((k*(.1+.12*i),-1.66+.06*i,1.62),(k*(.1+.12*i),-1.7+.06*i,1.42-.03*i),.035,bn,r) for i in range(3)]
    # Beine: Hüfte, Knie, Schiene, Klinge
    for k in(-1,1):
        for i,(y0,kx,ky,mx,my,fx,fy,kz) in enumerate(((-.95,1.25,-1.75,1.85,-2.5,2.0,-3.1,3.0),(-.6,1.65,-.95,2.5,-1.35,3.05,-1.65,3.25),(-.2,1.65,.35,2.55,.75,3.15,.95,3.3),(.1,1.3,1.35,2.0,2.35,2.35,3.05,3.15))):
            j=U(-.12,.12);H_,K_,M_,F_=V((k*.55,y0,1.75)),V((k*kx,ky+j,kz)),V((k*mx,my+j,1.55)),V((k*fx,fy+j,.02));rohr([tuple(H_),tuple(H_.lerp(K_,.5)+V((k*.05,0,.12))),tuple(K_)],lambda t:.13+.045*(2*t-1)**2+.045*sin(pi*t),be,12,r);rohr([tuple(K_),tuple(K_.lerp(M_,.5)+V((k*.1,0,.06))),tuple(M_)],lambda t:.1+.04*(1-t)**3+.035*sin(pi*t),be,12,r);rohr([tuple(M_),tuple(M_.lerp(F_,.5)+V((k*.06,0,.0))),tuple(F_)],lambda t:.105*(1-t)**.8+.012,be,10,r)
            for p,q,b_ in((H_,.27,ch),(K_,.19,st_),(M_,.135,st_)):kugel(tuple(p),q,b_,r,n=20)
            # Schienen und Dornen
            D_=(M_-K_).normalized();c=K_.lerp(M_,.45);Q=D_.to_track_quat('Z','X').to_matrix().to_4x4();drehk([(.19,-.42),(.215,-.38),(.2,.0),(.185,.36),(.16,.4)],st_,12,.01,r,Matrix.Translation(c)@Q,False,False,False);[torus(.21-.02*u,.022,rost if u else gl,r,Matrix.Translation(K_.lerp(M_,.17+.55*u))@Q,18,6) for u in(0,1)]
            au_=V((k,(-.6,-.2,.2,.6)[i],1.0)).normalized();horn_(tuple(K_),tuple(K_+au_*.25),tuple(K_+au_*.5+V((0,0,.12))),.11,r,bn);[horn_(tuple(H_.lerp(K_,u)+V((0,0,.16))),tuple(H_.lerp(K_,u)+V((k*.02,0,.3))),tuple(H_.lerp(K_,u)+V((k*.1,0,.42))),.05,r,bn) for u in(.4,.65)];[horn_(tuple(M_.lerp(F_,u)),tuple(M_.lerp(F_,u)+V((k*.12,0,.02))),tuple(M_.lerp(F_,u)+V((k*.22,0,.1))),.035,r,bn) for u in(.15,.35,.55)]
            dor=(F_-M_).normalized()
    # Hinterleib: Panzerplatten mit Glutrand, Dornenkamm
    for i,(y,z,l) in enumerate(((.95,2.9,.36),(1.35,3.1,.4),(1.8,3.15,.4),(2.25,3.05,.36))):platte(r,g,lo,hi,h,(0,y,z),(1.5-.12*i,l,.95),st_ if i%2 else be,gl if i%2 else rost,.08+.03*(3-i),(.12*i-.1,0,0))
    for i,(y,z,s_) in enumerate(((1.15,3.3,.4),(1.6,3.42,.5),(2.05,3.35,.42),(2.45,3.15,.32))):[horn_((q*.42,y,z-.12-abs(q)*.12),(q*.5,y+.12,z+.16*s_*2),(q*.52,y+.45*s_*1.6,z+s_),.1*s_*2,r,bn) for q in(-1,0,1)]
    kristall((0,1.9,3.3),.0001,.0001,gl,r)
    # Sattel, Decke, Ketten, Laternen
    a=Feld();a.b((0,-.15,2.3),(1.7,.95,1.0),r=.1,k=0,mir=0);ruest(r,g,a,lo,hi,h,tuch,rost,.13);a=Feld();a.b((0,-.12,2.5),(.85,.75,.7),r=.1,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,rost,.24);[rohr([(-.36,y,2.46),(0,y+q*.1,2.62+.1*(q>0)),(.36,y,2.46)],.07,leder,9,r) for y,q in((-.45,-1),(.25,1))]
    for k in(-1,1):kette_(r,[(k*.3,-1.4,2.32),(k*.5,-1.1,2.05),(k*.45,-.7,2.3),(k*.3,-.45,2.55)],st_,.055,.015);kette_(r,[(k*.8,.1,2.05),(k*.95,.5,1.7),(k*.95,.95,2.0)],rost,.06,.017);e=leer(T(k*.95,.12,1.72),r);drehk([(.1,-.2),(.13,-.18),(.11,.06),(.02,.14)],rost,8,.01,e,flach=True);kugel((0,0,-.07),.085,gl,e,n=12)
    [nur(kugel((U(-1.6,1.6),U(-2,2.4),U(.3,3.8)),U(.012,.026),gl,r,n=7)) for _ in range(34)]
    return dict(ziel=(0,.0,1.75),breite=8.3)
def knochen():# Knochendrache: Seelenfeuer im Brustkorb, zerrissene Flughaut, Ketten
    S(52);bn=mat('#968a72',0,.62,.5,8,.6,'#e4dac0',.9,'#1a1008',.22);bd=mat('#655a48',0,.7,.5,8,.6,'#cfc2a2',.8,'#120a04',.2);ho=mat('#26222c',.2,.4,.4,8,.8,'#8a84a0',.65,'#040306',.14);st_=mat('#5a5e6c',.8,.38,.2,9,.85,'#dfe4f4',.7,'#08080c',.12);rost=mat('#6a4a34',.7,.5,.35,10,.7,'#e0b088',.7,'#120804',.2);gl=leucht('#34e0c0',1.9,'#d0fff2');au=leucht('#4affd8',3.4,'#f0fffa');haut=mat('#4a3a48',0,.75,.5,4,.5,'#a08898',.8,'#0a0408',.25,emi='#1a8a78',es=.22);tuch=mat('#3c1826',0,.85,.45,9,.35,'#a05a6a',.65,'#0a0206',.16);fl=[vflamm('#f0fffa','#4affd0','#0a8a90',1.7),vflamm('#c8fff0','#24d8c0','#0a5a80',1.5)];r=leer()
    def bein_(a,b,ra,m=bn):# Röhrenknochen mit Gelenkköpfen
        a,b=V(a),V(b);d=(b-a);q=d.orthogonal().normalized()*ra*.7;rohr([tuple(a),tuple(a.lerp(b,.3)),tuple(a.lerp(b,.7)),tuple(b)],lambda t:ra*(.62+.5*(2*t-1)**4),m,12,r)
        for p in(a,b):[kugel(tuple(p+s*q),ra*1.12,m,r,n=16) for s in(-1,1)]
    def bahn(P,n):
        P=[V(p) for p in P];out=[]
        for j in range(n):
            u=j/(n-1)*(len(P)-1);i=min(len(P)-2,int(u));u-=i;a,b,c,e=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)];out.append(.5*((2*b)+(c-a)*u+(2*a-5*b+4*c-e)*u*u+(3*b-a-3*c+e)*u**3))
        return out
    def wirbel(P,rad,dorn,m=bn):# Wirbelkörper mit Dornfortsatz und Querfortsätzen
        for i,p in enumerate(P):
            d=(P[min(i+1,len(P)-1)]-P[max(0,i-1)]).normalized();t=i/(len(P)-1);R_=rad(t);s=d.cross(V((0,0,1))).normalized();u=s.cross(d).normalized();M=Matrix(((s.x,d.x,u.x,p.x),(s.y,d.y,u.y,p.y),(s.z,d.z,u.z,p.z),(0,0,0,1)));drehk([(R_*.95,-R_*.62),(R_*1.1,-R_*.5),(R_*.8,0),(R_*1.1,R_*.5),(R_*.95,R_*.62)],m,14,.0,r,M@T(0,0,0,pi/2,0,0));l=dorn(t);horn_(tuple(p+u*R_*.6),tuple(p+u*(R_+l*.5)-d*l*.12),tuple(p+u*(R_+l)-d*l*.5),R_*.55,r,m if i%3 else bd);[horn_(tuple(p+q*s*R_*.6),tuple(p+q*s*(R_+l*.25)),tuple(p+q*s*(R_+l*.45)-d*l*.2),R_*.4,r,m) for q in(-1,1)]
    HA=[(0,-.75,2.9),(0,-1.3,3.15),(0,-1.75,3.75),(0,-2.0,4.35),(0,-2.35,4.72)];RU=[(0,1.55,2.35),(0,.9,2.62),(0,.1,2.85),(0,-.75,2.9)];SW=[(0,1.55,2.35),(0,2.3,1.95),(.15,3.05,1.35),(.6,3.75,.85),(1.25,4.15,.75),(1.85,4.05,1.0)]
    wirbel(bahn(HA,13)[1:],lambda t:.19-.05*t,lambda t:.42-.12*t);R_=bahn(RU,12);wirbel(R_,lambda t:.21,lambda t:.5-.1*t);wirbel(bahn(SW,24)[1:],lambda t:.2*(1-t)**.8+.035,lambda t:.42*(1-t)+.08)
    # Schwanzspitze: Klinge
    e=V((1.85,4.05,1.0));[horn_(tuple(e+V((0,0,0))),tuple(e+V((.2,-.1+q*.2,.2))),tuple(e+V((.42,-.25+q*.5,.55))),.09,r,ho) for q in(-1,0,1)]
    # Brustkorb
    RP=bahn(RU,16)
    for i in range(5,15):
        p=RP[i];w=.62+.34*sin(pi*min(1,(i-3)/12));tief=1.25+.25*sin(pi*(i-4)/11);[rohr([(k*.12,p.y,p.z),(k*w*.8,p.y-.02,p.z-.1),(k*w*1.12,p.y-.12,p.z-tief*.45),(k*w*.85,p.y-.24,p.z-tief*.85),(k*.16 if i>8 else k*w*.6,p.y-.34,p.z-tief)],lambda t:.068*(1-.35*t),bn if i%4 else bd,9,r) for k in(-1,1)]
    rohr([(0,-1.05,1.55),(0,-.6,1.38),(0,.05,1.32)],lambda t:.13-.05*t,bn,10,r)
    # Becken, Schultern, Beine
    for k in(-1,1):
        rohr([(k*.1,1.5,2.4),(k*.5,1.25,2.45),(k*.62,1.65,2.1),(k*.3,2.0,1.85)],lambda t:.17-.05*t,bn,12,r);platte2d([(-.28,-.35),(-.1,.42),(.2,.45),(.3,-.1),(.05,-.45)],.09,bn,.03,r,T(k*.68,-.55,2.5,0,k*.15,pi/2))
        VO=((k*.72,-.72,2.15),(k*.95,-.95 if k>0 else -.35,1.28),(k*.88,-1.2 if k>0 else -.6,.42),(k*.88,-1.38 if k>0 else -.78,.16));HI=((k*.6,1.45,2.05),(k*.92,.85 if k>0 else 1.15,1.35),(k*.85,1.5 if k>0 else 1.85,.72),(k*.85,1.25 if k>0 else 1.6,.17))
        for Q,a_ in((VO,.115),(HI,.13)):
            bein_(Q[0],Q[1],a_);bein_(Q[1],Q[2],a_*.8);bein_(Q[2],Q[3],a_*.68);x,y,z=Q[3]
            for dx in(-.2,0,.2):rohr([(x,y,.17),(x+dx*.7,y-.25,.2),(x+dx*1.15,y-.45,.1)],lambda t:.075-.02*t,bn,8,r);horn_((x+dx*1.15,y-.45,.1),(x+dx*1.25,y-.6,.14),(x+dx*1.3,y-.76,.02),.06,r,ho)
            horn_((x,y+.05,.17),(x,y+.2,.16),(x,y+.32,.03),.05,r,ho)
    # Schädel
    k_=Feld();k_.e((0,-2.55,4.86),(.36,.42,.28),k=.12,mir=0);k_.k((0,-2.75,4.84),(0,-3.5,4.62),.25,.15,.12,0,0);k_.b((.17,-2.85,5.0),(.2,.62,.12),(.22,0,-.22),.03,.07);k_.e((.27,-2.5,4.72),(.14,.2,.14),k=.08);k_.e((.29,-2.78,4.86),(.15,.15,.1),(0,0,.3),k=.03,op=1);k_.e((.07,-3.55,4.7),(.05,.12,.06),k=.02,op=1);k_.e((.3,-2.42,4.98),(.09,.13,.07),k=.03,op=1);k_.e((0,-3.0,4.52),(.13,.6,.09),k=.04,op=1,mir=0);lo,hi=(-.75,-3.8,4.2),(.75,-1.95,5.4);k_.netz(lo,hi,.013,bn,par=r)
    u_=Feld();u_.k((.24,-2.5,4.5),(.13,-3.0,4.14),.1,.09,.05);u_.k((.13,-3.0,4.14),(.03,-3.4,4.06),.09,.09,.05);u_.netz((-.6,-3.7,3.8),(.6,-2.2,4.8),.014,bn,par=r)
    for k in(-1,1):
        nur(kugel((k*.25,-2.8,4.85),.075,au,r,n=16));[flz(r,(k*.27,-2.78,4.88),(k*(.4+.1*i),-2.45+.1*i,5.0+.14*i),.035,fl[i%2],.2) for i in range(3)];horn_((k*.24,-2.35,5.0),(k*.55,-1.95,5.3),(k*.5,-1.25,5.55),.14,r,ho);horn_((k*.33,-2.3,4.82),(k*.66,-2.05,4.85),(k*.82,-1.6,5.1),.09,r,ho);horn_((k*.3,-2.35,4.62),(k*.5,-2.1,4.5),(k*.62,-1.85,4.55),.06,r,ho)
        [zahn((k*(.07+.045*i),-3.42+.15*i,4.52+.012*i),(k*(.07+.047*i),-3.46+.15*i,4.52-l),.03,bn,r) for i,l in enumerate((.2,.13,.17,.11,.12))];[zahn((k*(.06+.035*i),-3.33+.13*i,4.13+.02*i),(k*(.06+.036*i),-3.36+.13*i,4.13+l),.026,bn,r) for i,l in enumerate((.17,.1,.13,.09))]
    # Schwingen: Knochen und zerfetzte Haut
    for k in(-1,1):
        q=lambda x,y,z:(k*x,y,z);A0,E,W_=q(.5,-.45,2.95),q(1.5,.25,3.75),q(1.85,-.5,5.05);F=[q(2.2,.45,6.95),q(3.35,1.7,6.0),q(3.6,2.6,4.35),q(2.7,2.6,2.75)];bein_(A0,E,.13);bein_(E,W_,.1);[(rohr([W_,tuple(V(W_).lerp(V(p),.33)+V((k*.05,.05,.22))),tuple(V(W_).lerp(V(p),.66)+V((k*.05,.03,.16))),p],lambda t:.07*(1-t)+.018,bn,9,r),[kugel(tuple(V(W_).lerp(V(p),u)+V((k*.05,.04,.2))),.085-.03*u,bn,r,n=12) for u in(.33,.66)]) for p in F];horn_(W_,q(1.8,-.85,5.3),q(1.65,-.95,5.7),.09,r,ho)
        # Hautfetzen: Fächer mit unregelmäßigem Saum
        X=[V(p) for p in F]+[V(q(.65,1.2,2.5))]
        for i in range(4):
            a,b=X[i],X[i+1];n,m_=16,9;v=[];ph=U(0,9)
            for u in range(n+1):
                s=u/n;e_=a.lerp(b,s).lerp(V(W_),.3*sin(pi*s));tm=1-.38*abs(sin(s*11+ph))**1.6-.22*abs(sin(s*23+ph*2))
                for w in range(m_+1):t=w/m_*(tm if 0<u<n else 1);p=V(W_).lerp(e_,t);v.append(tuple(p+V((k*.2*sin(pi*t)*sin(pi*s),.08*sin(pi*s)*t,.12*sin(pi*t)))))
            Netz().add(v,[(u*(m_+1)+w,u*(m_+1)+w+1,(u+1)*(m_+1)+w+1,(u+1)*(m_+1)+w) for u in range(n) for w in range(m_) if not(rnd.random()<.035 and w>3)]).ob(haut,0,1,True,r)
    # Seelenfeuer im Brustkorb und in der Kehle
    nur(kugel((0,-.45,2.1),.27,gl,r,n=20));[flz(r,(U(-.15,.15),-.45+U(-.35,.45),1.9),(U(-.35,.35),-.3+U(-.5,.9),2.5+U(0,.55)),U(.08,.14),fl[i%2],.2) for i in range(16)];[flz(r,(U(-.05,.05),-3.05,4.35),(U(-.2,.2),-3.7-U(0,.5),4.2+U(-.2,.45)),U(.05,.09),fl[i%2],.2) for i in range(9)]
    # Sattel, Ketten, Stirnplatte
    f=Feld();f.k((0,-.35,2.95),(0,.75,2.7),.42,.42,.1,0,0);lo,hi=(-.8,-.9,2.1),(.8,1.4,3.6);h=.022;g=f.gitter(lo,hi,h);a=Feld();a.b((0,.15,3.1),(1.5,.95,.75),(.2,0,0),.1,0,0,0);ruest(r,g,a,lo,hi,h,tuch,rost,.05);a=Feld();a.b((0,.15,3.25),(.85,.75,.55),(.2,0,0),.1,0,0,0);ruest(r,g,a,lo,hi,h,leder,rost,.14)
    for k in(-1,1):kette_(r,[(k*.2,-3.1,4.3),(k*.5,-2.6,3.6),(k*.6,-1.6,2.9),(k*.45,-.4,3.15)],st_,.075,.02);kette_(r,[(k*.6,.6,2.8),(k*1.0,.9,2.0),(k*.8,1.3,2.2)],rost,.075,.02)
    torus(.3,.05,st_,r,Matrix.Translation(V((0,-1.62,3.55)))@T(0,0,0,.45,0,0),30,8);[horn_((.3*cos(a_),-1.62+.3*sin(a_)*.9,3.55+.3*sin(a_)*.43),(.42*cos(a_),-1.62+.42*sin(a_)*.9,3.6+.42*sin(a_)*.43),(.55*cos(a_),-1.62+.55*sin(a_)*.9,3.68+.55*sin(a_)*.43),.05,r,st_) for a_ in np.arange(8)*pi/4]
    [nur(kugel((U(-2,2),U(-3,3),U(.3,6)),U(.014,.03),gl,r,n=7)) for _ in range(40)]
    return dict(ziel=(.05,.45,3.1),breite=9.8)
def tiger():# Panzertiger: Säbelzähne, geschmiedete Platten, Streifen, Ketten
    S(63);fe=mat('#b8622a',0,.75,.3,7,.3,'#f0b070',.6,'#241004',.16,sheen=.3);ws=mat('#d8c8a8',0,.75,.3,7,.3,'#ffffff',.6,'#4a3820',.14,sheen=.3);sw=mat('#16120f',0,.7,.3,7,.3,'#5a4a3a',.6,'#000000',.12,sheen=.2);st_=mat('#4e525e',.8,.36,.22,9,.9,'#e0e6f6',.75,'#07070b',.13);gd=mat('#a8742a',.85,.34,.2,9,.7,'#ffe0a0',.7,'#241002',.12);bn=mat('#d8ccb0',0,.45,.25,8,.4,'#ffffff',.6,'#4a3418',.1);gl=leucht('#ff7a1a',1.8,'#ffd890');au=leucht('#ff9a10',1.35,'#ffc040');tuch=mat('#6a141c',0,.82,.45,9,.35,'#d8604a',.65,'#100204',.16)
    f=Feld();f.e((0,-.85,1.85),(.68,.85,.8),k=.3);f.k((0,-.4,1.8),(0,1.05,1.72),.62,.5,.3);f.e((0,1.2,1.72),(.56,.62,.62),k=.3);f.k((0,-1.1,2.05),(0,-1.75,2.35),.56,.44,.3);f.e((0,-2.0,2.55),(.5,.46,.44),k=.15);f.e((0,-2.4,2.38),(.27,.28,.22),k=.14,mir=0);f.e((.15,-2.55,2.32),(.17,.17,.15),k=.05);f.k((0,-2.2,2.15),(0,-2.55,1.98),.2,.13,.08,0,0);f.k((.34,-1.9,2.4),(.5,-1.6,2.2),.24,.18,.15);f.e((.23,-2.4,2.68),(.12,.1,.07),(0,0,.45),.03,1);f.k((0,-2.2,2.82),(0,-2.62,2.5),.14,.1,.1,0,0);f.e((.33,-1.8,2.98),(.17,.1,.18),(.2,0,.3),k=.06);f.e((.35,-1.87,3.0),(.1,.07,.11),(.2,0,.3),k=.03,op=1)
    VB={1:[(.55,-1.0,1.5,.38),(.56,-1.3,.95,.26),(.55,-1.42,.42,.19),(.55,-1.55,.2,.18)],-1:[(-.55,-.8,1.5,.38),(-.56,-.5,.98,.26),(-.55,-.25,.48,.19),(-.55,-.36,.2,.18)]};HB={1:[(.46,1.15,1.55,.44),(.5,.72,1.02,.3),(.5,1.02,.6,.19),(.5,.75,.2,.17)],-1:[(-.46,1.25,1.55,.44),(-.5,1.1,1.02,.3),(-.5,1.65,.66,.19),(-.5,1.55,.2,.17)]};PF=[]
    for B in(VB,HB):
        for k_,P_ in B.items():f.kette(P_,.12,0);x,y,z,_=P_[-1];PF.append((x,y-.16));f.e((x,y-.16,.15),(.26,.32,.16),k=.1,mir=0);[f.e((x+dx,y-.42+abs(dx)*.4,.11),(.09,.14,.1),k=.05,mir=0) for dx in(-.15,0,.15)]
    lo,hi=(-1.2,-3.0,-.05),(1.2,2.1,3.35);h=.022;g=f.gitter(lo,hi,h);r=leer()
    bauch=lambda x,y,z:(z<1.35 and abs(x)<.45 and y>-1.6 and y<1.3) or (y<-1.0 and z<2.1+(-y-2.0)*.25 and abs(x)<.45+.0*y) or (y<-2.35 and z<2.42)
    streif=lambda x,y,z:(sin(y*8.2+1.6*sin(z*2.6+abs(x)*2)+(z*2.2 if z<1.2 else 0))>.52 and not bauch(x,y,z) and not(y<-2.3 and z<2.55)) or (abs(x)>.0 and y<-1.7 and z>2.72 and sin(abs(x)*22)>.35 and abs(x)<.3)
    f.netz(lo,hi,h,fe,g,par=r,farbe=lambda v:np.array([[1.1,1.65,3.2] if bauch(*p) else [.12,.18,.32] if streif(*p) else [1,1,1] for p in v],np.float32))
    L=lambda x,y,z:0 if y<-2.28 or z<.35 else .1 if y<-1.75 and z>2.25 else(.3 if y<-1.35 and z<2.35 else .1 if z<1.2 else .17)
    zg=lambda x,y,z:(.35*np.sign(x),.55,-.8) if y<-1.2 else (.05*np.sign(x),1,-.5) if z>1.2 else (.1*np.sign(x),.35,-1)
    fell(r,g,lo,h,lambda *p:L(*p)*(not bauch(*p))*(not streif(*p)),fe,5200,zug=zg);fell(r,g,lo,h,lambda *p:L(*p)*bauch(*p),ws,1900,seed=7,zug=zg,hell=.3);fell(r,g,lo,h,lambda *p:L(*p)*streif(*p),sw,3600,seed=8,zug=zg,hell=.18)
    P_=[(0,1.65,1.95),(0,2.05,1.75),(.1,2.5,1.2),(.25,2.95,.95),(.4,3.35,1.25),(.45,3.4,1.65)];rohr(P_,lambda t:(.15-.03*t)*min(1,(1.0-t)*9)**.5+.004,fe,12,r);[rohr([tuple(p) for p in(V(P_[i]).lerp(V(P_[i+1]),u),V(P_[i]).lerp(V(P_[i+1]),u+.28))],.152-.006*i,sw,12,r,None,2) for i in range(1,5) for u in((.1,.6) if i<4 else (.1,))]
    # Gesicht
    kugel((0,-2.68,2.45),.1,mat('#6a2a24',0,.35,var=.05,coat=.5),r,(1.15,.7,.7),16)
    for k in(-1,1):
        kugel((k*.225,-2.42,2.655),.078,au,r,(1.15,.8,.8),18);kugel((k*.235,-2.48,2.655),.03,schwarz,r,(.6,.6,1.7),12);horn_((k*.17,-2.6,2.26),(k*.19,-2.72,1.95),(k*.17,-2.58,1.55),.075,r,bn);zahn((k*.1,-2.5,2.02),(k*.1,-2.55,2.2),.035,bn,r)
        [rohr([(k*.24,-2.58,2.32+.05*i),(k*.55,-2.62,2.36+.09*i),(k*.8,-2.5,2.3+.14*i)],lambda t:.009*(1-t)+.002,ws,5,r) for i in range(3)];fell_o=leer(T(k*.33,-1.8,2.98),r)
    for x,y in PF:[horn_((x+dx,y-.46+abs(dx)*.4,.14),(x+dx*1.1,y-.6+abs(dx)*.4,.12),(x+dx*1.12,y-.68+abs(dx)*.4,.02),.045,r,bn) for dx in(-.15,0,.15)]
    # Rüstung: Schulterlamellen, Stirnplatte mit Horn, Beinschienen, Decke, Ketten
    [ruest(r,g,(lambda a:(a.e((.78,y,z),(.55,.56,q),(0,-.3,0),0),a)[1])(Feld()),lo,hi,h,st_ if i%2==0 else sw,gd,d_,.02) for i,(y,z,q,d_) in enumerate(((-.85,1.6,.3,.1),(-.85,1.85,.3,.16),(-.85,2.1,.3,.22),(-.82,2.34,.3,.28)))]
    a=Feld();a.b((0,-2.12,2.95),(.44,.95,.62),(.45,0,0),.05,0,0,0);ruest(r,g,a,lo,hi,h,st_,gd,.06,.02);a=Feld();a.b((0,-1.35,2.55),(1.5,.3,1.2),(.5,0,0),.05,0,0,0);ruest(r,g,a,lo,hi,h,st_,gd,.12,.02);a=Feld();a.b((0,.4,2.3),(1.6,1.1,1.3),r=.12,k=0,mir=0);ruest(r,g,a,lo,hi,h,tuch,gd,.17,.022);a=Feld();a.b((0,.38,2.55),(.75,.7,.9),r=.1,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,gd,.28,.02);a=Feld();a.e((.62,1.25,1.95),(.4,.5,.34),(0,-.2,0),0);ruest(r,g,a,lo,hi,h,st_,gd,.1,.02)
    for q in(VB,HB):
        for k_,P2 in q.items():p,s_=V(P2[1][:3]),V(P2[2][:3]);a=Feld();a.b(tuple(p.lerp(s_,.65)),(.8,.8,.42),r=.05,k=0,mir=0);ruest(r,g,a,lo,hi,h,st_,gd,.06,.02);a=Feld();a.b(tuple(p.lerp(s_,.1)),(.8,.8,.2),r=.05,k=0,mir=0);ruest(r,g,a,lo,hi,h,sw,gd,.09,.02)
    horn_((0,-2.35,2.98),(0,-2.62,3.2),(0,-2.66,3.55),.1,r,st_);kristall((0,-2.52,2.86),.05,.16,gl,r,(.6,0,0),6,.45)
    for i,(y,z,l) in enumerate(((-1.5,2.95,.34),(-1.18,2.92,.44),(-.8,2.86,.5),(-.4,2.72,.4),(1.1,2.42,.34),(1.4,2.32,.28))):[horn_((q*.2,y,z-.14),(q*.24,y+.05,z+l*.5),(q*.27,y+.25,z+l),.09,r,st_ if i%2 else bn) for q in((-1,1) if i<4 else (0,))]
    [horn_((k*(.98),-.85+q*.28,2.28),(k*1.2,-.85+q*.34,2.42),(k*1.32,-.85+q*.42,2.7),.075,r,st_) for k in(-1,1) for q in(-1,0,1)]
    for k in(-1,1):kette_(r,[(k*.3,-2.35,2.12),(k*.62,-1.9,1.75),(k*.78,-1.2,1.85),(k*.5,-.1,2.55)],st_,.06,.016);kette_(r,[(k*.86,.0,1.95),(k*1.0,.5,1.55),(k*.9,1.0,1.95)],gd,.065,.018);e=leer(T(k*.9,.42,1.45),r);[platte2d([(-.13,.55),(-.13,.05),(0,-.1),(.13,.05),(.13,.55)],.03,tuch,.008,e,T(0,q*.32,0,0,0,pi/2)) for q in(-1,0,1)];[kugel((k*.02,q*.32,-.1),.045,gd,e,n=9) for q in(-1,0,1)]
    [nur(kugel((U(-1.4,1.4),U(-2.6,2.2),U(.2,3.4)),U(.01,.022),gl,r,n=7)) for _ in range(22)]
    return dict(ziel=(0,.1,1.65),breite=6.0)
def phoenix():# Aschphönix (Begleiter): schwebt über einem Nest aus Glut, Federn gehen in Flammen über
    S(74);dk=mat('#5a1a14',0,.7,.35,8,.35,'#ff9a50',.55,'#140302',.16,sheen=.3);ro=mat('#c03a12',0,.65,.3,8,.35,'#ffc060',.5,'#2a0602',.15,emi='#ff4a08',es=.14,sheen=.3);go=mat('#f09a1e',0,.55,.25,8,.4,'#fff0a0',.45,'#5a1a02',.12,emi='#ff8a10',es=.3);sb=mat('#3a2a26',.2,.35,.3,8,.6,'#c0a090',.5,'#080202',.08);au=leucht('#ffb820',1.3,'#ffe080');gl=leucht('#ff8a1e',2.0,'#ffe090');ast=mat('#4a3626',0,.85,.6,8,.5,'#b08a60',.8,'#0c0502',.2);fl=[vflamm('#fff8c8','#ffb030','#f04a08',1.6),vflamm('#ffe89a','#ff7a18','#c82404',1.5)];r=leer()
    f=Feld();f.e((0,-.05,2.2),(.42,.5,.6),(.35,0,0),k=.1,mir=0);f.k((0,-.25,2.55),(0,-.5,3.15),.3,.2,.2,0,0);f.e((0,-.62,3.35),(.26,.3,.25),k=.12,mir=0);lo,hi=(-.8,-1.2,1.3),(.8,.8,3.8);h=.02;g=f.gitter(lo,hi,h);f.netz(lo,hi,h,ro,g,par=r)
    fell(r,g,lo,h,lambda x,y,z:.2 if z<3.05 else .1 if y>-.8 else 0,ro,2600,zug=lambda x,y,z:(.15*np.sign(x),.55,-1),hell=.5);fell(r,g,lo,h,lambda x,y,z:.2 if y<-.2 and z<2.9 and abs(x)<.28 else 0,go,520,seed=3,zug=(0,.1,-1),hell=.35)
    rohr([(0,-.86,3.36),(0,-1.08,3.36),(0,-1.24,3.22),(0,-1.23,3.06)],lambda t:.13*(1-t)**.65+.008,sb,12,r);rohr([(0,-.84,3.25),(0,-1.02,3.2),(0,-1.12,3.14)],lambda t:.085*(1-t)**.7+.006,sb,10,r)
    for k in(-1,1):kugel((k*.185,-.8,3.42),.062,au,r,n=16);kugel((k*.205,-.84,3.42),.034,schwarz,r,n=12);rohr([(k*.1,-.92,3.5),(k*.2,-.84,3.52),(k*.26,-.68,3.5)],lambda t:.03*(1-t)+.006,dk,7,r)
    federn(r,[((U(-.1,.1),-.6+.08*i,3.55),(U(-.35,.35),1.0,1.1-.16*i),(0,-1,.6),.62+.12*(i%3),.06,-.25,1.1) for i in range(8)],go,.7);[flz(r,(U(-.1,.1),-.45,3.6),(U(-.35,.35),.05+U(0,.5),4.0+U(0,.45)),U(.05,.08),fl[i%2],.2) for i in range(7)]
    for k in(-1,1):
        Q=[V((k*.32,-.1,2.55)),V((k*.95,.15,3.0)),V((k*1.55,-.15,3.75)),V((k*1.9,.0,4.35))];n_=V((k*.35,-1,.15)).normalized();rohr([tuple(q) for q in Q],lambda t:.12*(1-t)+.035,ro,10,r);A_=lambda t:Q[min(2,int(t*3))].lerp(Q[min(2,int(t*3))+1],t*3-min(2,int(t*3)));ri=lambda t:V((k*(.12+1.15*t**1.3),.35,-1.05+1.75*t**1.8))
        lay=lambda n,l0,l1,w,t0,t1,off,hell:[(tuple(A_(t0+(t1-t0)*i/(n-1))+n_*off),tuple(ri(t0+(t1-t0)*i/(n-1))+V((U(-.04,.04),0,U(-.04,.04)))),tuple(n_),(l0+(l1-l0)*(i/(n-1))**1.1)*U(.93,1.07),w,.1,hell*U(.9,1.08)) for i in range(n)]
        federn(r,lay(17,.9,1.75,.12,.08,1.0,-.03,1),dk,.75);federn(r,lay(16,.68,1.2,.105,.08,.98,.03,1),ro,.7);federn(r,lay(17,.42,.7,.09,.05,.97,.075,1),go,.65);fell(r,(lambda w_:w_.gitter((min(q.x for q in Q)-.3,-.5,2.2),(max(q.x for q in Q)+.3,.6,4.7),.035))((lambda w_:(w_.kette([(*q,.13-.028*i) for i,q in enumerate(Q)],.1,0),w_)[1])(Feld())),(min(q.x for q in Q)-.3,-.5,2.2),.035,lambda x,y,z:.17,go,380,seed=5,zug=(k*.4,.3,-1))
        for i in range(15):t=.15+.85*i/14;p=A_(t)+ri(t).normalized()*((.9+.85*t)*.84);d=ri(t).normalized();flz(r,tuple(p),tuple(p+d*U(.2,.45)+V((U(-.08,.08),U(-.05,.1),U(.05,.3)))),U(.05,.085),fl[i%2],.2)
    # Schweif
    for i in range(7):
        x=(i-3)*.16;P_=[(x*.4,.25,1.75),(x*1.2,.65,1.25),(x*2.4,.95,.95),(x*3.4+.1*sin(i*2),1.35,1.0)];rohr(P_,lambda t:.035*(1-t)+.008,dk,7,r);B_=[V(P_[1]).lerp(V(P_[2]),u) for u in(.1,.4,.7)]+[V(P_[2]).lerp(V(P_[3]),u) for u in(.0,.25,.5,.75,.95)];federn(r,[(tuple(q),(s*.8,.55,-.1+.35*j/8),(0,-.6,1),.27,.045,.1,1) for j,q in enumerate(B_) for s in(-1,1)],(ro,go)[i%2],.6);[flz(r,P_[3],(P_[3][0]+U(-.15,.15),P_[3][1]+U(.1,.35),P_[3][2]+U(.15,.5)),U(.05,.08),fl[j%2],.2) for j in range(3)]
    for k in(-1,1):rohr([(k*.16,.0,1.75),(k*.2,-.12,1.45),(k*.2,-.05,1.25)],lambda t:.075-.03*t,go,8,r);kralle(r,k*.2,-.05,1.24,.17,go,sb,b=1.16)
    # Nest aus Ästen, Glut und Asche
    for i in range(70):a_=U(0,2*pi);R_=U(.62,.98);z=U(.08,.42);l=U(.35,.6);b_=a_+pi/2+U(-.35,.35);rohr([(R_*cos(a_)-l*cos(b_)*.5,R_*sin(a_)-l*sin(b_)*.5,z+U(-.06,.06)),(R_*1.06*cos(a_),R_*1.06*sin(a_),z+.02),(R_*cos(a_)+l*cos(b_)*.5,R_*sin(a_)+l*sin(b_)*.5,z+U(-.08,.12))],lambda t:.035*(1-.5*abs(2*t-1)),ast,6,r)
    drehk([(1e-4,.3),(.5,.24),(.75,.12)],gl,24,0,r);[kristall((U(-.5,.5),U(-.5,.5),.14),U(.06,.12),U(.12,.24),(gl,sb,sb)[i%3],r,(U(-.5,.5),U(-.5,.5),U(0,3)),5,.6) for i in range(26)];[flz(r,(U(-.5,.5),U(-.5,.5),.3),(U(-.55,.55),U(-.5,.5),.65+U(0,.45)),U(.06,.12),fl[i%2],.2) for i in range(16)]
    drehk([(1e-4,.62),(.13,.6),(.2,.42),(.17,.24),(1e-4,.2)],mat('#e8a040',0,.3,.2,6,.3,'#fff0c0',.4,'#6a2a08',.1,emi='#ff8a20',es=.35,coat=.4),20,0,r,T(.36,-.42,.05,.25,.3,0));[nur(kugel((U(-1.9,1.9),U(-1,1.4),U(.4,4.6)),U(.01,.024),gl,r,n=7)) for _ in range(46)]
    return dict(ziel=(-.05,.0,2.5),breite=7.0)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=globals()[w]();print('Modell',round(time.time()-t0),flush=True);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#3a4a7a',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_{w}.png',richt=(10,-8.5,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
