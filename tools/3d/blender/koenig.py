# Zeitalter 2, Königreich: alle Gebäude mit 5 Ausbaustufen. python koenig.py <name> <stufe 1-5> [Proben] [Breite] [t = freigestellt]
# Vorne = -y in der um 45 Grad gedrehten Gruppe. Jedes Gebäude behält sein Wahrzeichen aus der Wildnis.
import sys;import wild;from wild import *
import kit
putz=mat('#f0e2c4',0,.8,.25,5,.3,'#fffaf0',.55,'#5a4630',.08);quad=mat('#aeb6cc',0,.7,.5,5,.55,'#eef2ff',.7,'#1a2038',.14);quadd=mat('#7580a0',0,.72,.5,5,.5,'#c4cee8',.75,'#10152a',.16)
blau_=mat('#1c44b8',.05,.42,.25,8,.55,'#9ab8ff',.6,'#050a2a',.1);rotd=mat('#a81c30',.05,.45,.25,8,.5,'#ff9a90',.6,'#2a0208',.1);marmor=mat('#f4f1ea',0,.35,.15,3,.3,'#ffffff',.5,'#5a5a70',.05,coat=.4);eiche=mat('#6a3f20',0,.6,.4,9,.5,'#b98450',.7,'#160a02',.2);purpur=mat('#6a2fb0',0,.5,.2,8,.4,'#c9a0ff',.6,'#12021e',.1)
VIERTEL=T(rz=pi/4)
# ---------- Bauteile ----------
def hof(r=2.55,st=1,rot_=pi/8):# gepflasterter Platz, ab Stufe 4 mit Goldkante
    n=Netz();n.prisma(ngon(40,r),-.02,.05);n.ob(moer,.02);k=Netz()
    for i in range(int(r/.27)+1):
        R=.14+i*.27
        if R>r-.1:break
        z=max(5,int(2*pi*R/.4));o=U(0,1)
        for j in range(z):a=(j+o)*2*pi/z;w=2*pi*R/z;k.box((0,0,.05),(.25,w*.93,.07+U(0,.02)),T(R*cos(a),R*sin(a),0,0,0,a),grau(.13),.01)
    k.ob(sockel,.022);q=Netz();z=int(2*pi*r/.5)
    for j in range(z):a=j*2*pi/z;q.box((0,0,.07),(.24,2*pi*r/z*.95,.18),T(r*cos(a),r*sin(a),0,0,0,a),grau(.1))
    q.ob(quad,.03)
    if st>3:torus(r-.17,.028,gold,None,T(0,0,.13),90,8)
def quader(par,x,y,z,w,d,h,m=None,fuge=True):# Mauerkörper mit Eckquadern, Sockel und Gesims
    Netz().box((x,y,z+h/2),(w,d,h)).ob(m or putz,.02,2,True,par);Netz().box((x,y,z+.09),(w+.14,d+.14,.18)).ob(quadd,.03,2,True,par);Netz().box((x,y,z+h-.04),(w+.16,d+.16,.1)).ob(quad,.03,2,True,par)
    if fuge:
        k=Netz();n=max(2,round(h/.24))
        for i in range(n):
            for sx in(-1,1):
                for sy in(-1,1):a,b=(.3,.2) if i%2 else (.2,.3);k.box((x+sx*(w/2-a/2+.03),y+sy*(d/2-b/2+.03),z+(i+.5)*h/n),(a,b,h/n-.02),None,grau(.1))
        k.ob(quad,.02,2,True,par)
def dachs(par,x,y,z,w,d,h,m=None,laengs=True,first=True,gieb=None):# Satteldach mit Ziegelreihen, First entlang x (laengs) oder y
    e=leer(T(x,y,z,0,0,0 if laengs else pi/2),par);b,t=(w,d) if laengs else (d,w);ue=.16;L=math.hypot(t/2+ue,h);wi=math.atan2(h,t/2+ue);n=Netz();R=max(4,round(L/.24));K=max(4,round((b+.36)/.2))
    for s in(-1,1):
        for r in range(R):
            for i in range(K):
                q=(r+.5)/R*L;px=-(b+.36)/2+(i+.5+(.25 if r%2 else -.25))*(b+.36)/K;n.box((0,0,0),((b+.36)/K*.96,L/R*1.25,.05),T(px,s*(t/2+ue-q*cos(wi)),q*sin(wi)+.03,-s*(wi-.05),0,0),grau(.13),.004)
    n.ob(m or blau_,.012,1,True,e);[platte2d([(-t/2,-.02),(0,h*.97),(t/2,-.02)],.1,gieb or putz,.01,e,T(k*(b/2-.05),0,0,0,0,pi/2)) for k in(-1,1)]
    if first:rohr([(-b/2-.2,0,h+.05),(b/2+.2,0,h+.05)],.055,gold,8,e,None,1);[kugel((k*(b/2+.22),0,h+.07),.09,gold,e,n=16) for k in(-1,1)]
    return e
def kegel(par,x,y,z,r,h,m=None,n=16,knopf=True,fahn=None):# Kegeldach mit Schindelringen
    e=leer(T(x,y,z),par);N_=Netz();L=max(4,round(h/.2))
    for l in range(L):
        t0=l/L;t1=min(1,(l+1.35)/L);f=lambda t:r*((1-t)**1.12)*(1+.1*(1-t)**6)+.015;k=max(8,int(2*pi*f(t0)/.17))
        for i in range(k):
            a0=(i+(l%2)*.5+.03)*2*pi/k;a1=(i+(l%2)*.5+.97)*2*pi/k;ra,rb=f(t0)+.04,f(t1)+.01;za,zb=h*t0,h*t1;v=[(ra*cos(a0),ra*sin(a0),za),(ra*cos(a1),ra*sin(a1),za),(rb*cos(a1),rb*sin(a1),zb),(rb*cos(a0),rb*sin(a0),zb)];v+=[((ra-.06)*cos(a0),(ra-.06)*sin(a0),za),((ra-.06)*cos(a1),(ra-.06)*sin(a1),za),((rb-.02)*cos(a1),(rb-.02)*sin(a1),zb-.03),((rb-.02)*cos(a0),(rb-.02)*sin(a0),zb-.03)];N_.add(v,[(0,1,2,3),(7,6,5,4),(1,0,4,5),(2,1,5,6),(3,2,6,7),(0,3,7,4)],grau(.13))
    N_.ob(m or blau_,.008,1,True,e);drehk([(r*.97,-.02),(.02,h*.97)],moer,20,0,e);torus(r*1.07,.035,gold,e,T(0,0,.0),40,8)
    if knopf:drehk([(.06,h-.08),(.09,h),(.03,h+.08),(.035,h+.3),(.005,h+.36)],gold,14,.005,e);kugel((0,0,h+.13),.085,gold,e,n=16)
    if fahn:rohr([(0,0,h+.2),(0,0,h+.85)],.022,gold,6,e,None,1);wimpel(e,(0,0,h+.82),.6,.3,fahn)
    return e
def wimpel(par,p,l,h,m):# wehende Fahne, Richtung Bildschirm rechts
    v=[];nx=10
    for j in(0,1):
        for i in range(nx+1):t=i/nx;v.append((t*l,-.07*sin(t*5)*t,-j*h*(1-.25*t)-.03*sin(t*4)))
    o=Netz().add(v,[(i,nx+1+i,nx+2+i,i+1) for i in range(nx)]).ob(m,0,2,True,par,T(*p));o.modifiers.new('s','SOLIDIFY').thickness=.022
def fenster(par,M,b=.3,h=.62,m=None,kreuz=True):# Spitzbogenfenster, schaut nach -y
    e=leer(M,par);B=lambda b_,h_:[(-b_/2,0),(-b_/2,h_*.62),(-b_*.3,h_*.85),(0,h_),(b_*.3,h_*.85),(b_/2,h_*.62),(b_/2,0)];platte2d([(x,z-.05) for x,z in B(b+.13,h+.13)],.09,quad,.015,e);platte2d(B(b,h),.12,m or licht,.004,e)
    if kreuz:Netz().box((0,-.065,h*.45),(.03,.03,h*.86)).ob(tief,.004,1,True,e);Netz().box((0,-.065,h*.45),(b*.95,.03,.03)).ob(tief,.004,1,True,e)
def tuer(par,M,b=.62,h=1.0,m=None):
    e=leer(M,par);B=lambda b_,h_:[(-b_/2,0),(-b_/2,h_*.6),(-b_*.36,h_*.86),(0,h_),(b_*.36,h_*.86),(b_/2,h_*.6),(b_/2,0)];platte2d(B(b+.28,h+.17),.2,quad,.03,e);platte2d(B(b+.1,h+.07),.24,gold,.015,e);platte2d(B(b,h),.27,m or eiche,.01,e);Netz().box((0,-.14,h*.45),(.025,.02,h*.85)).ob(tief,0,1,True,e)
    for z in(.28,.62):[Netz().box((k*b*.25,-.145,h*z),(b*.42,.02,.05)).ob(goldd,.005,1,True,e) for k in(-1,1)]
    [kugel((k*.07,-.17,h*.45),.035,gold,e,n=10) for k in(-1,1)]
def turmk(par,x,y,r,h,dh=1.2,m=None,fahn=None,fe=2,z=0,zinne=False,st_=None):# runder Turm mit Kegeldach
    n=Netz();turm(n,x,y,z,h,r*1.06,r,.24,.32,.14);n.ob(st_ or quad,.02,2,True,par);drehk([(r*.93,z),(r*.88,z+h)],moer,18,0,par,T(x,y,0));drehk([(r*1.0,z+h-.1),(r*1.22,z+h+.05),(r*1.22,z+h+.14),(r*.9,z+h+.14)],quad,26,.015,par,T(x,y,0))
    for i in range(fe):a=-pi/2+(0 if fe==1 else (i-(fe-1)/2)*.95);fenster(par,T(x+r*1.0*cos(a),y+r*1.0*sin(a),z+h*.55,0,0,a+pi/2),r*.42,min(.6,h*.3),None,False)
    if zinne:n=Netz();zinnen(n,ngon(12,r*1.1,0,x,y),z+h+.12,.17,.2,.13,.33);n.ob(quad,.02,2,True,par)
    else:kegel(par,x,y,z+h+.13,r*1.32,dh,m,16,True,fahn)
def saeule(par,x,y,z,h,r=.11,m=None):
    e=leer(T(x,y,z),par);drehk([(r*1.5,0),(r*1.5,.07),(r*1.2,.12),(r,.17),(r*.9,h-.18),(r*1.15,h-.12),(r*1.5,h-.06),(r*1.5,h)],m or marmor,18,.008,e);[torus(r*1.12,.02,gold,e,T(0,0,q),18,6) for q in(.15,h-.16)]
def laterne(x,y,h=1.15,par=None):
    e=leer(T(x,y,0),par);drehk([(.14,0),(.12,.08),(.045,.16),(.04,h)],dstahl,10,.01,e);Netz().box((0,0,h+.14),(.19,.19,.26)).ob(licht,.02,1,True,e);[Netz().box((a*.1,b*.1,h+.14),(.03,.03,.3)).ob(gold,.005,1,True,e) for a in(-1,1) for b in(-1,1)];drehk([(.19,h+.28),(.05,h+.42),(.02,h+.5)],gold,4,.01,e,T(rz=pi/4),True,True);FL.append((x,y,h+.14,.5,par))
FL=[]
def stufen(par,y,b,n=3,z=.3):
    k=Netz();[k.box((0,y-.2*i,z*(n-i)/n/2),(b+.2*i,.24,z*(n-i)/n)) for i in range(n)];k.ob(quad,.02,2,True,par)
def hecke(par,L,h=.32,m=None):
    for a,b in zip(L,L[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1]);n=max(1,int(d/.17))
        for i in range(n+1):t=i/n;ton(kugel((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,h*.55),h*.55,m or gruen,par,(1,1,1.1),10),U(.85,1.2))
def kugelbaum(x,y,h=.95,par=None):
    drehk([(.2,0),(.24,.24),(.19,.24)],marmor,16,.01,par,T(x,y));rohr([(x,y,.2),(x,y,h)],.035,roh,7,par,None,1);ton(kugel((x,y,h+.1),.24,gruen,par,n=14),1.1);[kugel((x+.2*cos(a),y+.2*sin(a),h+.1+.1*sin(a*3)),.035,rosa if 0 else gold,par,n=8) for a in(0,1.3,2.6,3.9,5.2)]
def stand(par,x,y,h,m,rz=0,b=.42,l=.95):# Standarte
    e=leer(T(x,y,0,0,0,rz),par);drehk([(.12,0),(.1,.08),(.035,.14),(.03,h)],eiche,10,.005,e);fahne((0,-.06,h-.05),b,l,m,e);kugel((0,0,h+.05),.07,gold,e,n=12)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Königsburg, Wahrzeichen: Kristall
    S(1);hof(2.75,st);g=leer(VIERTEL);h=[1.35,1.5,1.7,1.85,2.0][st-1];S(2)
    quader(g,0,.5,0,2.3,1.8,h);tuer(g,T(0,-.42,.12),.72,1.12);stufen(g,-.62,1.1,2,.16)
    for k in(-1,1):fenster(g,T(k*.78,-.41,h*.42),.28,.62)
    for y in(.15,.95):fenster(g,T(1.16,y,h*.42,0,0,pi/2),.28,.62);fenster(g,T(-1.16,y,h*.42,0,0,-pi/2),.28,.62)
    if st==1:dachs(g,0,.5,h,2.3,1.8,1.0);drehk([(.2,0),(.14,.3)],gold,14,.01,g,T(0,.5,h+.95));kristall((0,.5,h+1.2),.2,.7,blau,g,(0,0,0),6,.45)
    else:
        n=Netz();zinnen(n,[(-1.15,-.4),(1.15,-.4),(1.15,1.4),(-1.15,1.4)],h,.2,.24,.17,.38);n.ob(quad,.02,2,True,g);S(3)
        H=[0,1.0,1.35,1.6,1.75][st-1];quader(g,0,.55,h-.02,1.25,1.15,H);[fenster(g,T(x,-.03,h+H*.35),.26,.58) for x in(-.3,.3)];fenster(g,T(.64,.55,h+H*.35,0,0,pi/2),.26,.58);z=h+H-.02
        if st<4:dachs(g,0,.55,z,1.25,1.15,.75);drehk([(.17,0),(.12,.26)],gold,14,.01,g,T(0,.55,z+.72));kristall((0,.55,z+.92),.2,.75,blau,g,(0,0,0),6,.45)
        else:
            n=Netz();zinnen(n,[(-.66,-.06),(.66,-.06),(.66,1.16),(-.66,1.16)],z,.17,.2,.14,.33);n.ob(quad,.02,2,True,g)
            for a in range(4):b=a*pi/2+pi/4;rohr([(.4*cos(b),.55+.4*sin(b),z),(.62*cos(b),.55+.62*sin(b),z+.45),(.42*cos(b),.55+.42*sin(b),z+1.0)],lambda t:.09*(1-t)+.02,gold,10,g)
            q=[.34,.44][st-4];kristall((0,.55,z+.12),q,[1.3,1.65][st-4],blau,g,(0,0,0),6,.45);torus(.62,.035,gold,g,T(0,.55,z+.72,.15,.1,0),50,8);torus(.76,.02,blauf,g,T(0,.55,z+.72,-.2,.15,0),50,6)
    if st>1:S(5);[turmk(g,k*1.32,-.42,.34,[0,1.75,2.1,2.35,2.5][st-1],1.0,None,rot if st>2 else None,1) for k in(-1,1)]
    if st>2:S(6);[turmk(g,k*1.32,1.4,.34,[0,0,2.5,2.9,3.2][st-1],1.1,None,None,1) for k in(-1,1)];[stand(g,k*.62,-1.35,1.75,blau_ if k<0 else rot) for k in(-1,1)]
    if st>3:# Vorburg
        S(7);[laterne(k*1.35,-1.75,1.1,g) for k in(-1,1)];n=Netz();[mauer(n,(k*1.95 if k<0 else 1.0,-1.35),(k*1.0 if k<0 else 1.95,-1.35),.05,.55,.22,.2,.34) for k in(-1,1)];n.ob(quad,.02,2,True,g);[turmk(g,k*2.05,-1.1,.24,1.05,.7,rotd,None,1) for k in(-1,1)];[leiste([(-1.16,-.41),(1.16,-.41),(1.16,1.41),(-1.16,1.41)],h-.2,.07,.12,gold,.02,g)]
    if st>4:
        S(8);[turmk(g,k*1.95,.55,.3,3.0,1.1,rotd,rot,1) for k in(-1,1)];fahne((0,-.52,h+.05),.9,.62,rot,g);torus(1.35,.03,gold,g,T(0,.55,h+3.0,.12,-.08,0),70,8)
        for i in range(6):a=i*pi/3+.3;kristall((1.35*cos(a),.55+1.35*sin(a),h+2.85+.1*sin(a)),.09,.34,blau,g,(0,0,0),6,.5)
@geb
def bib(st):# Universitätsbibliothek, Wahrzeichen: aufgeschlagenes Buch
    S(11);hof(2.45,st);g=leer(VIERTEL);h=[1.15,1.3,1.45,1.55,1.6][st-1];S(12)
    quader(g,0,.35,0,2.3,1.6,h);tuer(g,T(0,-.47,.05),.6,.98);[fenster(g,T(k*.76,-.46,.38),.32,.72,blauf if 0 else licht) for k in(-1,1)];[fenster(g,T(1.16,y,.38,0,0,pi/2),.28,.7) for y in(.05,.65)]
    dachs(g,0,.35,h,2.3,1.6,.95 if st<3 else .85)
    def buch(z,s,y=.35):
        b=leer(T(0,y,z,.55,0,0,s),g);[Netz().box((k*.5,0,-.03),(1.05,1.3,.09),T(ry=-k*.2)).ob(rotd,.03,2,True,b) for k in(-1,1)];[Netz().box((k*.5,0,-.05),(1.1,1.36,.05),T(ry=-k*.2)).ob(gold,.02,2,True,b) for k in(-1,1)]
        for k in(-1,1):
            for i in range(4):Netz().box((k*(.47-.01*i),0,.05+i*.05),(.92-.03*i,1.16,.045),T(ry=-k*(.2-.03*i))).ob(weissf,.012,1,True,b)
            for i in range(5):Netz().box((k*.47,.4-.2*i,.27),(.6 if i%2 else .45,.05,.02),T(ry=-k*.1)).ob(blauf,.004,1,True,b)
    z0=h+.95 if st<3 else h+.85;S(13)
    if st<3:drehk([(.22,0),(.14,.35)],gold,14,.01,g,T(0,.35,z0-.1));buch(z0+.62,[.75,.95][st-1])
    if st>1:[Netz().box((k*1.2,y,h*.4),(.22,.26,h*.8)).ob(quad,.03,2,True,g) for k in(-1,1) for y in(-.35,.35,1.05)];tafel_(g,1.6,-1.15);kugelbaum(-1.55,-1.2,.9,g)
    if st>2:# Kuppelturm
        S(14);H=[.7,.95,1.15][st-3];P=ngon(8,.78,pi/8,0,.35);n=Netz();n.prisma(P,h+.35,h+.75+H);n.ob(putz,.02,2,True,g);leiste(P,h+.7+H,.12,.14,quad,.02,g);leiste(P,h+.62,.07,.1,gold,.02,g)
        for i in range(8):a=i*pi/4;fenster(g,T(.73*cos(a),.35+.73*sin(a),h+.78,0,0,a+pi/2),.3,H*.78,licht,False)
        z=h+.82+H;drehk([(.84,z),(.8,z+.2),(.62,z+.48),(.34,z+.68),(.1,z+.76)],blau_,32,.01,g,T(0,.35,0));[rohr([(.85*cos(a),.35+.85*sin(a),z),(.81*cos(a),.35+.81*sin(a),z+.21),(.63*cos(a),.35+.63*sin(a),z+.49),(.1*cos(a),.35+.1*sin(a),z+.77)],.028,gold,6,g) for a in[i*pi/4+pi/8 for i in range(8)]];drehk([(.2,z+.7),(.24,z+.8),(.12,z+.9),(.1,z+1.0)],gold,16,.01,g,T(0,.35,0));buch(z+1.32,[.8,.95,1.12][st-3])
    if st>3:S(15);[turmk(g,k*1.45,-.35,.3,[1.9,2.3][st-4],.95,None,blau_ if st>4 else None,1) for k in(-1,1)];[laterne(k*.75,-1.55,1.1,g) for k in(-1,1)]
    if st>4:S(16);[turmk(g,k*1.45,1.15,.3,2.6,1.0,rotd,None,1) for k in(-1,1)];[Netz().box((0,0,0),(.34,.44,.1),T(1.05*cos(a),.35+1.05*sin(a),h+2.75+.14*sin(a*2),.4,.3*cos(a),a)).ob([rotd,blau_,purpur][i%3],.02,2,True,g) for i,a in enumerate(np.linspace(0,2*pi,7)[:-1])];[stand(g,k*2.0,-1.05,1.7,rot,k*.2) for k in(-1,1)]
def tafel_(par,x,y,s=1):# Globus auf Ständer
    e=leer(T(x,y,0,0,0,0,s),par);drehk([(.24,0),(.2,.08),(.05,.16),(.045,.5)],gold,16,.01,e);kugel((0,0,.8),.27,mat('#2a7fd0',0,.35,0,5,0,None,0,coat=.5),e);[ton(kugel((.17*cos(a),-.17+.05*i,.8+.12*sin(a*2)),.11,gruen,e,(1.1,.6,.8),10),1.2) for i,a in enumerate((-.4,1.2,3.0))];torus(.33,.025,gold,e,T(0,0,.8,pi/2,.35,0),40,8)
@geb
def oper(st):# Opernhaus, Wahrzeichen: Masken
    S(21);hof(2.6,st);g=leer(VIERTEL);S(22)
    if st==1:# Marmorbühne mit Vorhang
        k=Netz();[k.box((0,.35,.09+.12*i),(3.0-.2*i,2.0-.2*i,.14)) for i in range(3)];k.ob(quad,.02,2,True,g);[saeule(g,x,1.0,.38,1.7) for x in(-1.2,1.2)];Netz().box((0,1.0,2.18),(3.0,.4,.22)).ob(marmor,.03,2,True,g);vorhang(g,0,1.02,.4,2.25,1.62);maske(g,T(0,.85,2.75,-.05,0,0,.85),weissf,gold,1,0);laterne(1.55,-1.2,1.0,g);laterne(-1.55,-1.2,1.0,g);return
    h=[0,1.5,1.7,1.85,2.0][st-1];quader(g,0,.75,.2,2.7,1.4,h);k=Netz();[k.box((0,.35-.0*i,.05+.1*i),(3.3-.2*i,2.7-.2*i,.12)) for i in range(3)];k.ob(quad,.02,2,True,g);stufen(g,-1.1,1.7,2,.2)
    [saeule(g,x,-.55,.3,h-.05,.12) for x in(-1.2,-.42,.42,1.2)];Netz().box((0,-.2,h+.3),(2.9,1.0,.2)).ob(marmor,.03,2,True,g);Netz().box((0,-.68,h+.3),(2.95,.08,.08)).ob(gold,.02,2,True,g)
    platte2d([(-1.45,0),(0,.72),(1.45,0)],.24,marmor,.03,g,T(0,-.55,h+.4));platte2d([(-1.5,.0),(0,.8),(1.5,0),(1.36,0),(0,.68),(-1.36,0)],.32,gold,.02,g,T(0,-.55,h+.4));dachs(g,0,.45,h+.36,2.7,1.95,.72,None,False,False)
    vorhang(g,0,.02,.32,.95,h-.35);[fenster(g,T(k_*.86,.03,.75),.26,.7) for k_ in(-1,1)];S(23)
    maske(g,T(0,-.78,h+.72,0,0,0,.5 if st<4 else .55),weissf,gold,1,0)
    [maske(g,T(k_*.62,-.25,h+1.55,-.05,k_*-.08,k_*.0,[0,.62,.72,.6,.62][st-1]),(ocker,tuerk)[k_>0],(rot,weissf)[k_>0],1,k_>0) for k_ in(-1,1)] if st in(2,3) else 0
    if st>2:[laterne(k_*1.5,-1.55,1.15,g) for k_ in(-1,1)];[stand(g,k_*2.0,-.55,1.9,rot) for k_ in(-1,1)]
    if st>3:# Kuppel
        z=h+.9;S(24);P=ngon(24,.95,0,0,.85);n=Netz();n.prisma(P,z-.45,z+.4);n.ob(putz,.02,2,True,g);[saeule(g,.98*cos(a),.85+.98*sin(a),z-.15,.62,.06) for a in[i*2*pi/14 for i in range(14)]];torus(1.0,.07,marmor,g,T(0,.85,z+.45),50,8);drehk([(1.0,z+.45),(.95,z+.72),(.72,z+1.05),(.4,z+1.27),(.12,z+1.35)],blau_,36,.01,g,T(0,.85,0));[rohr([(1.01*cos(a),.85+1.01*sin(a),z+.46),(.96*cos(a),.85+.96*sin(a),z+.73),(.73*cos(a),.85+.73*sin(a),z+1.06),(.12*cos(a),.85+.12*sin(a),z+1.36)],.03,gold,6,g) for a in[i*pi/5 for i in range(10)]]
        maske(g,T(0,.55,z+1.95,-.05,0,0,[.9,1.1][st-4]),weissf,gold,1,0);[maske(g,T(k_*1.0,-.3,h+1.35,-.05,-k_*.1,0,.62),(ocker,tuerk)[k_>0],(rot,weissf)[k_>0],1,k_>0) for k_ in(-1,1)]
    if st>4:S(25);[turmk(g,k_*1.55,.95,.32,2.9,1.0,rotd,rot,1) for k_ in(-1,1)];lampen([(-1.45,-.72),(1.45,-.72)],h+.2,licht,.05,.22,False,g);[kugelbaum(k_*1.9,-1.35,.9,g) for k_ in(-1,1)]
def vorhang(par,x,y,z,b,h,m=None):
    v=[];nx,nz=30,10
    for j in range(nz+1):
        for i in range(nx+1):u=i/nx;t=j/nz;off=.42*t**1.6*(1 if u<.5 else -1)*(1-abs(u-.5)*2);v.append((x-b/2+b*(u-off*.55),y-.05*sin(u*44)*(.4+.6*t),z+h*(1-t)))
    o=Netz().add(v,[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(nz) for i in range(nx)]).ob(m or rot,0,1,True,par);o.modifiers.new('s','SOLIDIFY').thickness=.04;Netz().box((x,y+.1,z+h/2),(b,.05,h)).ob(licht if 0 else tief,0,1,True,par);rohr([(x-b/2,y-.05,z+h),(x+b/2,y-.05,z+h)],.045,gold,8,par,None,1)
def hantel2(M,r,l,par=None):
    e=leer(M,par);rohr([(-l/2-.15,0,0),(l/2+.15,0,0)],r*.13,stahl,10,e,None,1)
    for k in(-1,1):
        for q,w,x in((1,.3,.5),(.78,.24,.92)):drehk([(r*q*.96,-w/2*r),(r*q,-w*.3*r),(r*q,w*.3*r),(r*q*.96,w/2*r)],dstahl,28,.03*r,e,T(k*(l*x*.62+l*.02),0,0,0,pi/2,0));[torus(r*q*z,r*.06,gold,e,T(k*(l*x*.62+l*.02)+s*w*r*.5,0,0,0,pi/2,0),36,6) for z in(.9,.45) for s in(-1,1)]
@geb
def halle(st):# Ritterhalle, Wahrzeichen: Hantel
    S(31);hof(2.5,st);g=leer(VIERTEL);h=[1.1,1.3,1.5,1.6,1.7][st-1];S(32)
    if st==1:[saeule(g,x,y,.05,1.45,.12,quad) for x in(-1.15,1.15) for y in(-.3,1.2)];Netz().box((0,.45,1.55),(2.6,1.8,.14)).ob(eiche,.03,2,True,g);dachs(g,0,.45,1.6,2.5,1.7,.75,rotd);hantel2(T(0,.45,2.8,0,0,-.75),.46,1.45,g)
    else:
        quader(g,0,.5,0,2.6,1.6,h,None);[platte2d([(-.42,0),(-.42,h*.55),(0,h*.78),(.42,h*.55),(.42,0)],.3,tief,.01,g,T(x,-.22,.05)) for x in(-.75,.35)];[platte2d([(-.5,0),(-.5,h*.58),(0,h*.86),(.5,h*.58),(.5,0)],.24,quad,.03,g,T(x,-.22,.0)) for x in(-.75,.35)];fenster(g,T(1.31,.5,.4,0,0,pi/2),.32,.7);fenster(g,T(1.02,-.31,.45),.22,.6);dachs(g,0,.5,h,2.6,1.6,.9,rotd);[rohr([(x,.5,h+.85),(x,.5,h+1.2)],.07,gold,8,g,None,1) for x in(-.4,.4)];hantel2(T(0,.5,h+1.4+[0,.12,.2,.32,.42][st-1],0,0,-.75),[0,.55,.66,.8,.94][st-1],[0,1.6,1.8,2.0,2.2][st-1],g);schwerter(g,T(-.2,-.38,h*.92),.55)
    S(33);hantel2(T(.95,-1.35,.32,0,0,-.5),.3,1.0,g);[Netz().box((x,-1.35,.1),(.12,.4,.14)).ob(eiche,.02,2,True,g) for x in(.6,1.3)]
    p=leer(T(-1.5,-1.1,0),g);puppe(p)
    if st>2:S(34);turmk(g,-1.5,.0,.36,2.1+.25*(st-3),1.0,rotd,rot,1);[drehk([(.05,.5),(.17,.58),(.2,.9),(.17,1.2),(.05,1.28)],rotd,14,.01,g,T(x,-.75,0)) for x in(-.75,.35)];[rohr([(x,-.75,1.25),(x,-.75,1.5)],.015,dstahl,5,g,None,1) for x in(-.75,.35)];Netz().box((-.2,-.75,1.52),(1.7,.09,.09)).ob(eiche,.01,2,True,g);[rohr([(x,-.75,0),(x,-.75,1.5)],.05,eiche,7,g,None,1) for x in(-1.0,.6)]
    if st>3:S(35);turmk(g,1.5,.0,.36,2.35+.25*(st-4),1.0,rotd,rot,1);w=leer(T(1.75,-.75,0),g);[Netz().box((0,0,z),(.9,.12,.07)).ob(eiche,.01,2,True,w) for z in(.35,.85)];[schw(w,(-.3+.2*i,-.1,.1)) for i in range(4)];[laterne(x,-1.85,1.05,g) for x in(-.55,.3)]
    if st>4:S(36);[turmk(g,k*1.6,1.35,.3,2.5,.9,None,blau_,1) for k in(-1,1)];leiste([(-1.31,-.31),(1.31,-.31),(1.31,1.31),(-1.31,1.31)],h-.22,.08,.12,gold,.02,g);[stand(g,k*2.05,-1.45,1.6,rot) for k in(-1,1)]
def schw(par,p,s=.75):e=leer(T(*p,-.12,0,0,s),par);platte2d([(-.07,1.1),(-.07,.3),(0,.12),(.07,.3),(.07,1.1)],.04,klinge,.01,e);platte2d([(-.2,1.1),(-.2,1.17),(.2,1.17),(.2,1.1)],.08,gold,.02,e);rohr([(0,0,1.15),(0,0,1.4)],.03,rot,6,e,None,1);kugel((0,0,1.43),.05,gold,e,n=10)
def puppe(p):rohr([(0,0,0),(0,0,1.3)],.06,eiche,8,p,None,1);rohr([(-.45,0,.95),(.45,0,.95)],.05,eiche,8,p,None,1);drehk([(.13,.5),(.25,.7),(.27,1.0),(.15,1.15)],stahl,16,.02,p);drehk([(.16,1.18),(.18,1.32),(.12,1.48),(.02,1.55)],stahl,16,.02,p);Netz().box((0,-.16,1.33),(.22,.06,.05)).ob(tief,.005,1,True,p);rohr([(0,.02,1.5),(0,.2,1.7),(0,.34,1.55)],lambda t:.07*(1-t)+.02,rot,8,p);platte2d([(-.2,.35),(-.2,0),(0,-.2),(.2,0),(.2,.35)],.07,blau_,.02,p,T(.42,-.12,.9));platte2d([(-.05,.3),(.05,.3),(.05,-.12),(-.05,-.12)],.1,gold,.005,p,T(.42,-.12,.9))
@geb
def arena(st):# Kolosseum, Wahrzeichen: Pokal
    S(41);hof(2.8,st);cam=-pi/4;n=Netz();n.prisma(ngon(40,1.5),.08,.13);n.ob(sand,.02);torus(1.02,.022,weissf,None,T(0,0,.135),60,6);S(42)
    n=Netz();turm(n,0,0,.1,.42,1.66,1.62,.2,.34,.2,oeffn=lambda a,z:abs((a-cam+pi)%(2*pi)-pi)<.3);n.ob(quad,.02)
    R=[(1.85,.35),(2.08,.62),(2.32,.9),(2.55,1.18)][:min(4,st+1)] if st>1 else [(1.88,.35)]
    for r,z in R:# Ränge
        n=Netz();k=26
        for i in range(k):
            a=cam+.62+(i+.5)*(2*pi-1.24)/k;n.box((0,0,z/2),(.27,2*pi*r/k*.8,z),T(r*cos(a),r*sin(a),.08,0,0,a),grau(.08))
        n.ob(marmor if r<2 else quad,.02)
    if st>2:# Arkaden
        S(44);H=[0,0,1.2,1.75,1.95][st-1];n=Netz();ro=2.72;k=20
        for i in range(k+1):
            a=cam+.75+i*(2*pi-1.5)/k;saeule(None,ro*cos(a),ro*sin(a),.08,H,.085,marmor)
            if i<k:
                b=a+(pi*2-1.5)/k/2;rr=ro*.99;fenster(None,T(rr*cos(b),rr*sin(b),.25,0,0,b+pi/2),.36,H*.72,licht if st>3 else tief,False);Netz().box((0,0,.1+H/2),(.12,2*pi*ro/k*.92*(2*pi-1.5)/(2*pi),H),T((ro-.12)*cos(b),(ro-.12)*sin(b),0,0,0,b),grau(.06)).ob(putz,.01);Netz().box((0,0,H+.16),(.34,2*pi*ro/k*.86,.16),T(ro*cos(b),ro*sin(b),0,0,0,b)).ob(quad,.02)
                if st>3 and i%2==0:Netz().box((0,0,H+.32),(.2,.26,.2),T(ro*cos(b),ro*sin(b),0,0,0,b)).ob(quad,.03)
                if st>3 and i%5==2:rohr([(ro*cos(b),ro*sin(b),H+.2),(ro*cos(b),ro*sin(b),H+1.1)],.03,gold,6,None,None,1);e=leer(T(ro*cos(b),ro*sin(b),H+1.08,0,0,pi/4));wimpel(e,(0,0,0),.6,.34,(rot,blau_)[i%2])
    if st>1:# Torbogen vorn
        e=leer(T(rz=cam+pi/2)@T(0,-1.95,0));[Netz().box((k*.62,0,.6),(.32,.42,1.2)).ob(quad,.03,2,True,e) for k in(-1,1)];platte2d([(-.8,0),(-.8,.45),(.8,.45),(.8,0),(.46,0),(.3,.18),(0,.26),(-.3,.18),(-.46,0)],.44,marmor,.03,e,T(0,0,1.15));leiste([(-.8,-.22),(.8,-.22),(.8,.22),(-.8,.22)],1.55,.08,.08,gold,.02,e);[turmk(e,k*.98,.1,.24,1.25+.18*st,.7,blau_,None,1) for k in(-1,1)] if st>3 else 0
    S(46);s=[.62,.72,.85,1.0,1.18][st-1];p=leer(T(0,0,0,0,0,0,s));[drehk([(q,z),(q*.95,z+.16)],marmor,24,.03,p) for q,z in((.66,.12),(.48,.28))];torus(.5,.03,gold,p,T(0,0,.42),40,8);drehk([(.24,.44),(.1,.54),(.08,.74),(.2,.86),(.46,1.07),(.53,1.47),(.56,1.64),(.48,1.64),(.42,1.37),(.1,1.07)],gold,36,.01,p)
    for k_ in(-1,1):c=V((cos(pi/4),sin(pi/4),0))*k_;rohr([c*.48+V((0,0,1.52)),c*.85+V((0,0,1.57)),c*.82+V((0,0,1.17)),c*.42+V((0,0,1.07))],.05,gold,10,p)
    if st<4:kugel((0,0,1.62),.3,gold,p,(1,1,.5))
    else:kristall((0,0,1.35),.26,1.05,blau if st==4 else kristr,p,(0,0,0),6,.45);torus(.7,.028,gold,p,T(0,0,1.95,.18,.1,0),50,8)
    if st>4:S(47);[turmk(None,2.72*cos(cam+q),2.72*sin(cam+q),.33,2.7,1.0,rotd,rot,1) for q in(1.35,-1.35,2.5,-2.5)];[laterne(2.3*cos(cam+q),2.3*sin(cam+q),1.0) for q in(-.5,.5)]
def yinyang(par,M,s=1):
    f=leer(M@T(s=s),par);torus(.42,.06,gold,f,T(rx=pi/2),48,10);drehk([(.39,-.03),(.39,.03)],weissf,40,0,f,T(rx=pi/2));P=[(.39*sin(t),.39*cos(t)) for t in np.linspace(0,pi,20)]+[(-.195*sin(t),-.195-.195*cos(t)) for t in np.linspace(0,pi,12)][1:]+[(.195*sin(t),.195-.195*cos(t)) for t in np.linspace(0,pi,12)][1:-1];platte2d(P,.09,tief,0,f);kugel((0,0,.195),.06,weissf,f,(1,.9,1));kugel((0,0,-.195),.06,tief,f,(1,.9,1))
def pagode(z,w,h,par,m=None):# geschwungenes Dach mit Goldrippen
    v=[];m_=9;k=32
    for j in range(m_+1):
        t=j/m_;r=w*(1-t)**1.35+.1;zz=z+h*(t**.8)
        for i in range(k):a=i*2*pi/k;f=1/max(abs(cos(a)),abs(sin(a)));ec=abs(sin(2*a));v.append((r*cos(a)*f,r*sin(a)*f,zz+.3*(1-t)**3*ec**4))
    o=Netz().add(v,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(m_) for i in range(k)]+[tuple(range(k-1,-1,-1)),tuple(m_*k+i for i in range(k))]).ob(m or blau_,0,1,True,par);o.data.set_sharp_from_angle(angle=.5)
    for i in range(k):
        if i%2:continue
        L=[V(v[j*k+i])+V((0,0,.02)) for j in range(m_+1)];rohr(L,.05 if i%8==4 else .022,gold if i%8==4 else m or blau_,6,par,None,1)
    for x in(-1,1):
        for y in(-1,1):rohr([(x*(w+.08),y*(w+.08),z+.28),(x*(w+.24),y*(w+.24),z+.38),(x*(w+.27),y*(w+.27),z+.62)],lambda t:.06*(1-t)+.012,gold,8,par)
    P=[v[i] for i in range(k)];rohr([(*p[:2],p[2]) for p in P]+[P[0]],.035,gold,6,par,None,1)
@geb
def dojo(st):# Tempel, Wahrzeichen: Yin und Yang
    S(51);hof(2.45,st);e=leer(VIERTEL);n=Netz();n.prisma(ngon(30,.6,0,0,-1.5),.07,.13);n.ob(sand,.01,1,True,e);[torus(q,.018,weissf,e,T(0,-1.5,.13),40,6) for q in(.2,.36,.5)];[kugel((.05*(i%2),-1.5,z),s,quadd,e,(1.25,1.1,.75),14) for i,(s,z) in enumerate(((.17,.2),(.13,.4),(.09,.55)))];S(52)
    f=leer(T(0,.45,0),e);k=Netz();[k.box((0,0,.1+.14*i),(2.7-.25*i,2.4-.25*i,.16)) for i in range(2)];k.ob(quad,.03,2,True,f);k=Netz();[k.box((0,-1.2-.18*i,.2-.1*i),(.9,.22,.13)) for i in range(2)];k.ob(quad,.02,2,True,f)
    def stock(z,w,h,tu=True):
        Netz().box((0,0,z+h/2),(w*1.7,w*1.6,h)).ob(putz,.02,2,True,f);[drehk([(.075,0),(.07,h)],rotd,12,.01,f,T(x*w*.88,y*w*.83,z)) for x in(-1,-.4,.4,1) for y in(-1,1)];[drehk([(.075,0),(.07,h)],rotd,12,.01,f,T(x*w*.88,0,z)) for x in(-1,1)];Netz().box((0,0,z+h*.93),(w*1.86,w*1.76,.1)).ob(rotd,.02,2,True,f)
        if tu:Netz().box((0,-w*.81,z+h*.42),(w*.62,.06,h*.8)).ob(licht,.01,1,True,f);[Netz().box((x*w*.62,-w*.845,z+h*.42),(.03,.03,h*.8)).ob(eiche,0,1,True,f) for x in np.linspace(-.5,.5,5)];Netz().box((0,-w*.845,z+h*.5),(w*.62,.03,.03)).ob(eiche,0,1,True,f)
        else:[Netz().box((x*w*.62,-w*.81,z+h*.45),(w*.36,.06,h*.5)).ob(licht,.01,1,True,f) for x in(-1,0,1)]
        [Netz().box((w*.86,y*w*.4,z+h*.45),(.06,w*.4,h*.5)).ob(licht,.01,1,True,f) for y in(-1,1)]
    L=[[(.32,.85,.85)],[(.32,1.05,1.0)],[(.32,1.08,1.0),(1.95,.72,.6)],[(.32,1.1,1.0),(1.95,.78,.62),(3.05,.5,.5)],[(.32,1.15,1.05),(2.0,.84,.65),(3.12,.56,.52)]][st-1];z=0
    for i,(z,w,h) in enumerate(L):stock(z,w,h,i==0);dh=[.85,.62,.55][i];pagode(z+h,w*1.32,dh,f);z=z+h+dh
    s=[.75,.95,1.0,1.0,1.25][st-1];rohr([(0,0,z-.1),(0,0,z+.2)],.05,gold,8,f,None,1);yinyang(f,T(0,0,z+.12+.45*s),s)
    if st>1:# Gong
        S(54);q=leer(T(1.7,-.95,0,0,0,-.2),e);[drehk([(.08,0),(.07,1.35)],rotd,12,.01,q,T(x,0,0)) for x in(-.5,.5)];rohr([(-.75,0,1.42),(-.3,0,1.35),(.3,0,1.35),(.75,0,1.42)],.07,rotd,8,q);drehk([(.36,-.03),(.38,0),(.36,.03)],gold,30,.01,q,T(0,0,.82,pi/2,0,0));kugel((0,-.02,.82),.11,goldd,q,(1,.5,1))
    if st>2:[steinlat(e,k_*1.0,-2.0) for k_ in(-1,1)]
    if st>3:S(56);[bonsai(e,x,y) for x,y in((-1.75,-.95),(-1.95,.2))];[stand(e,k_*1.95,.95,2.0,rot if k_<0 else purpur) for k_ in(-1,1)]
    if st>4:# Tor
        S(57);q=leer(T(0,-2.25,0),e);[drehk([(.13,0),(.1,1.8)],rotd,14,.01,q,T(x,0,0)) for x in(-.8,.8)];[drehk([(.17,0),(.16,.2)],quadd,14,.02,q,T(x,0,0)) for x in(-.8,.8)];rohr([(-1.25,0,2.05),(-.6,0,1.89),(.6,0,1.89),(1.25,0,2.05)],.11,rotd,10,q);rohr([(-1.3,0,2.2),(-.6,0,2.02),(.6,0,2.02),(1.3,0,2.2)],.075,gold,10,q);rohr([(-.95,0,1.52),(.95,0,1.52)],.07,rotd,8,q,None,1);torus(1.0,.03,gold,f,T(0,0,z+.7,.15,.1,0),60,8)
def steinlat(par,x,y):e=leer(T(x,y,0),par);drehk([(.17,0),(.15,.1),(.07,.16),(.06,.5),(.17,.58)],quad,12,.01,e);Netz().box((0,0,.72),(.22,.22,.24)).ob(licht,.02,1,True,e);drehk([(.3,.84),(.12,1.0),(.03,1.12)],quadd,6,.02,e,T(rz=pi/6),True,True);FL.append((x,y,.72,.45,par))
def bonsai(par,x,y):
    e=leer(T(x,y,0),par);Netz().box((0,0,.1),(.55,.4,.2)).ob(rotd,.03,2,True,e);rohr([(0,0,.2),(.1,0,.45),(-.06,0,.7),(.08,0,.95)],lambda t:.08*(1-t)+.025,roh,8,e);[ton(kugel((a,0,z),r,mat('#ff9ac0',0,.7,.3,8,.3,'#ffe0ee',.4,'#5a1030',.15) if 0 else gruen,e,(1.3,1.1,.6),12),1.1) for a,z,r in((-.2,.72,.2),(.26,.85,.2),(.04,1.1,.26))]
@geb
def schatz(st):# Schatzhaus, Wahrzeichen: Truhe
    S(61);hof(2.5,st);g=leer(VIERTEL);h=[1.3,1.45,1.6,1.75,1.85][st-1];S(62);w=[1.9,2.1,2.3,2.4,2.5][st-1]
    n=Netz();P=[(-w/2,-.4),(w/2,-.4),(w/2,1.3),(-w/2,1.3)];[mauer(n,P[i-1],P[i],.05,h,.3,.26,.46) for i in range(4)];n.ob(quadd,.025,2,True,g);Netz().box((0,.45,h/2),(w-.25,1.45,h)).ob(moer,0,1,True,g);Netz().box((0,.45,h+.08),(w+.2,1.9,.16)).ob(quad,.03,2,True,g);leiste([(x*1.04,.45+(y-.45)*1.06) for x,y in P],h-.02,.08,.08,gold,.02,g)
    # Tresortür
    t=leer(T(0,-.5,.72),g);drehk([(.62,-.14),(.62,.1),(.5,.12)],gold,36,.02,t,T(rx=pi/2));drehk([(.5,-.12),(.5,.16),(.42,.19)],stahl,36,.02,t,T(rx=pi/2));[drehk([(.035,-.02),(.035,.03)],goldd,8,.01,t,T(.53*cos(a),-.12,.53*sin(a),pi/2,0,0)) for a in[i*pi/6 for i in range(12)]];torus(.24,.035,gold,t,T(0,-.24,0,pi/2,0,0),30,8);[rohr([(0,-.24,0),(.3*cos(a),-.24,.3*sin(a))],.026,gold,6,t,None,1) for a in[i*pi/3 for i in range(6)]];kugel((0,-.25,0),.07,kristr if st>2 else gold,t,n=14)
    S(63);muenzen(1.0,-1.25,.08,.35+.05*st,.2+.05*st,40+30*st,g);muenzen(-1.05,-1.3,.08,.25+.05*st,.14+.05*st,25+20*st,g) if st>1 else 0
    s=[1.1,1.3,1.4,1.55,1.8][st-1]
    if st<3:kiste(leer(T(0,.45,h+.16),g),s)
    else:
        n=Netz();P2=[(-.8,-.2),(.8,-.2),(.8,1.1),(-.8,1.1)];z2=[.45,.6,.75][st-3];[mauer(n,P2[i-1],P2[i],h+.16,z2,.25,.24,.4) for i in range(4)];n.ob(quad,.02,2,True,g);Netz().box((0,.45,h+.16+z2/2),(1.4,1.1,z2)).ob(moer,0,1,True,g);Netz().box((0,.45,h+.2+z2),(1.75,1.45,.12)).ob(marmor,.03,2,True,g);kiste(leer(T(0,.45,h+.26+z2),g),s);n=Netz();zinnen(n,[(-w/2,-.42),(w/2,-.42),(w/2,1.32),(-w/2,1.32)],h+.16,.2,.24,.17,.4);n.ob(quad,.02,2,True,g);kiste(leer(T(-1.65,-1.15,.06,0,0,.35),g),.62)
        torus(1.15,.03,gold,g,T(0,.45,h+.55+z2,.12,0,0),60,8);[kristall((1.15*cos(a),.45+1.15*sin(a),h+.45+z2+.12*sin(a)),.09,.32,(kristr,blau,viol)[i%3],g,(0,0,0),6,.5) for i,a in enumerate(np.linspace(0,2*pi,9)[:-1])]
    if st>3:S(64);[turmk(g,k*(w/2+.12),-.4,.32,h+.75,.9,purpur,None,1) for k in(-1,1)];[laterne(k*.85,-1.75,1.05,g) for k in(-1,1)]
    if st>4:S(65);[turmk(g,k*(w/2+.12),1.25,.32,h+1.35,1.0,purpur,purpur,1) for k in(-1,1)];[stand(g,k*2.0,-1.0,1.7,purpur) for k in(-1,1)]
def apfel(par,M,m=None):a=leer(M,par);drehk([(.02,.06),(.22,0),(.46,.18),(.55,.48),(.5,.78),(.3,.95),(.12,.92),(.02,.84)],m or mat('#d8182c',.0,.2,.05,4,0,None,.3,'#3a0006',.08,coat=.8),30,0,a);rohr([(0,0,.85),(.04,0,1.08),(.12,0,1.22)],.04,eiche,8,a);platte2d([(.08,1.08),(.3,1.3),(.62,1.25),(.45,1.05),(.25,1.0)],.05,gruen,.02,a)
@geb
def farm(st):# Gutshof mit Windmühle, Wahrzeichen: Apfel
    S(71);hof(2.6,st);g=leer(VIERTEL)
    def beet(x,y,l,art):
        Netz().box((x,y,.12),(l,.36,.16)).ob(erde,.03,2,True,g);leiste([(x-l/2,y-.18),(x+l/2,y-.18),(x+l/2,y+.18),(x-l/2,y+.18)],.04,.16,.07,quad,.015,g)
        for i in range(int(l/.22)):
            px=x-l/2+.13+i*.22
            if art=='wein':rohr([(px,y,.15),(px+U(-.03,.03),y,.72)],.02,eiche,5,g,None,1);[ton(kugel((px+U(-.07,.07),y+U(-.07,.07),z),.1,gruen,g,n=8),U(.9,1.3)) for z in(.42,.58,.72)];kugeln([(px+U(-.05,.05),y-.11,.4+.05*j,.04) for j in range(4)],.04,purpur,g)
            elif art=='kohl':ton(kugel((px,y,.25),.115,gruen,g,(1,1,.8),10),U(1,1.4));[kugel((px+.09*cos(a),y+.09*sin(a),.22),.07,gruen,g,(1,1,.6),8) for a in(0,1.57,3.14,4.7)]
            else:[rohr([(px+U(-.05,.05),y+U(-.1,.1),.15),(px+U(-.06,.06),y+U(-.12,.12),.62)],.014,stroh_,4,g,None,1) for _ in range(4)];kugeln([(px+U(-.08,.08),y+U(-.12,.12),.62+U(-.05,.05),.045) for _ in range(5)],.04,ocker,g)
    S(72);beet(.35,-1.75,1.9,'kohl');beet(.35,-1.2,2.1,'korn') if st>1 else 0
    if st>2:beet(1.55,-.55,1.2,'wein')
    h=[.95,1.05,1.15,1.25,1.3][st-1];S(73);quader(g,-.95,.6,0,1.7,1.5,h);tuer(g,T(-.95,-.17,.05),.62,.82,rotd);[fenster(g,T(-.95+k*.6,-.16,.45),.2,.42) for k in(-1,1)];fenster(g,T(-.09,.6,.4,0,0,pi/2),.28,.5);dachs(g,-.95,.6,h,1.7,1.5,.9,rotd);s=[.55,.65,.78,.9,1.05][st-1];drehk([(.24,0),(.16,.16)],gold,14,.01,g,T(-.95,.6,h+.88));apfel(g,T(-.95,.6,h+1.0,0,.08,0,s))
    if st>2:# Windmühle aus Stein
        S(75);H=[0,0,2.1,2.35,2.6][st-1];q=leer(T(1.2,.75,0),g);n=Netz();turm(n,0,0,.05,H,.66,.48,.24,.32,.16);n.ob(quad,.02,2,True,q);drehk([(.58,0),(.42,H)],moer,18,0,q);tuer(q,T(0,-.62,.05),.4,.68);fenster(q,T(0,-.53,H*.55),.2,.4);kegel(q,0,0,H+.05,.66,.85,None,16,True);f=leer(T(0,-.72,H+.05,0,.35,0),q);rohr([(0,.6,0),(0,-.12,0)],.08,eiche,8,f,None,1);kugel((0,-.14,0),.13,gold,f)
        for i in range(4):k_=leer(T(0,-.08,0,0,i*pi/2,0),f);rohr([(0,0,0),(0,0,1.45)],.04,eiche,7,k_,None,1);platte2d([(.04,.3),(.46,.36),(.4,1.42),(.04,1.36)],.03,(weissf,rot)[i%2],.01,k_);[rohr([(0,-.02,z),(.43,-.02,z+.04)],.018,eiche,5,k_,None,1) for z in(.5,.85,1.2)]
    else:S(74);[drehk([(.3,-.35),(.3,.35)],stroh_,18,.03,g,T(x,y,z,pi/2,0,.4)) for x,y,z in((1.45,1.1,.35),(.95,1.3,.35),(1.2,1.2,.85))]
    if st>3:S(76);[kuerbis(x,y,s_,g) for x,y,s_ in((-1.75,-.75,1.1),(-1.3,-1.05,.85),(-2.0,-1.15,.75))];b=leer(T(-1.95,.15,0),g);[drehk([(.2,0),(.25,.25),(.2,.5)],eiche,16,.02,b,T(x,y,z)) for x,y,z in((0,0,0),(.0,.5,0))];apfelbaum(g,.15,1.55)
    if st>4:S(77);turmk(g,-1.75,1.35,.34,2.2,1.0,rotd,rot,1);laterne(-.65,-1.6,1.05,g);torus(.75,.03,gold,g,T(-.95,.6,h+1.35,.15,.1,0),50,8);hecke(g,[(2.25,-1.6),(2.45,-.4)],.4)
def apfelbaum(par,x,y):rohr([(x,y,0),(x+.05,y,.5),(x,y,.95)],lambda t:.12*(1-t)+.05,roh,9,par);[ton(kugel((x+U(-.4,.4),y+U(-.3,.3),1.3+U(-.2,.35)),U(.3,.42),gruen,par,n=12),U(.9,1.25)) for _ in range(7)];kugeln([(x+.62*cos(a),y-.3+.2*sin(a),1.3+.4*sin(a*1.7),.075) for a in np.arange(0,6,.55)],.07,rot,par)
@geb
def brunnen(st):# Heilquelle, Wahrzeichen: Herz
    S(81);hof(2.35,st);e=leer(VIERTEL);R=[1.25,1.35,1.45,1.5,1.55][st-1];S(82)
    P=ngon(8,R,pi/8);n=Netz();[mauer(n,P[i-1],P[i],.05,.42,.24,.2,.34) for i in range(8)];n.ob(quad,.02,2,True,e);leiste(P,.46,.1,.3,marmor,.03,e);leiste(P,.52,.05,.12,gold,.015,e) if st>2 else 0;Netz().prisma(ngon(8,R-.14,pi/8),.1,.36).ob(wasser,0,1,True,e);[torus(q,.018,weissf,e,T(0,0,.37),50,6) for q in(R*.5,R*.72)]
    drehk([(.34,.1),(.3,.4),(.16,.55),(.13,1.0),(.22,1.12)],marmor,24,.015,e)
    def schale_(z,r):drehk([(.12,z),(r*.7,z+.1),(r,z+.24),(r*1.03,z+.3),(r*.9,z+.27)],marmor,36,.01,e);torus(r*1.02,.03,gold,e,T(0,0,z+.3),50,8);drehk([(r*.93,z+.24),(r*.93,z+.27)],wasser,36,0,e)
    def strahl(z,r,k,zu):[rohr([(r*cos(a),r*sin(a),z),((r+.12)*cos(a),(r+.12)*sin(a),z-.02),((r+.2)*cos(a),(r+.2)*sin(a),(z+zu)/2),((r+.24)*cos(a),(r+.24)*sin(a),zu)],.035,wasser2,7,e) for a in[i*2*pi/k+.2 for i in range(k)]];kugeln([((r+.24)*cos(a)+U(-.05,.05),(r+.24)*sin(a)+U(-.05,.05),zu,.05) for a in[i*2*pi/k+.2 for i in range(k)] for _ in range(2)],.05,weissf,e)
    schale_(1.0,.72);strahl(1.3,.7,10,.38);z=1.28
    if st>2:drehk([(.12,1.2),(.09,1.75),(.15,1.85)],marmor,20,.01,e);schale_(1.75,.44);strahl(2.05,.42,8,1.28);z=2.03
    s=[.62,.8,.85,1.05,1.3][st-1];drehk([(.1,z-.05),(.07,z+.2),(.16,z+.28)],gold,16,.01,e);herz2(e,T(0,0,z+.28+.6*s,0,0,0,s))
    if st>1:S(83);[(kugelbaum(x,y,.85,e)) for x,y in((-1.75,-.6),(1.75,-.6))]
    if st>3:# Arkade dahinter
        S(84);L=[(1.95*cos(a),1.95*sin(a)) for a in np.linspace(.25,pi-.25,7)];[saeule(e,x,y,.08,1.75,.1) for x,y in L]
        for (x0,y0),(x1,y1) in zip(L,L[1:]):Netz().box((0,0,0),(math.hypot(x1-x0,y1-y0)*1.12,.26,.18),T((x0+x1)/2,(y0+y1)/2,1.92,0,0,math.atan2(y1-y0,x1-x0))).ob(marmor,.02,2,True,e);rohr([(x0,y0,2.06),(x1,y1,2.06)],.04,gold,6,e,None,1)
        [ton(kugel((x+U(-.15,.15),y-.05,2.05-.1*j+U(-.1,.1)),.11,gruen,e,n=8),U(.9,1.3)) for x,y in L for j in range(4)];[kugel((x+U(-.2,.2),y-.14,2.0+U(-.25,.15)),.055,rotd,e,n=8) for x,y in L for _ in range(3)]
        torus(.95,.03,gold,e,T(0,0,z+1.0,.18,.1,0),60,8)
    if st>4:S(85);[laterne(k*1.35,-1.65,1.05,e) for k in(-1,1)];[turmk(e,k*2.05,.35,.26,1.9,.85,blau_,rot,1) for k in(-1,1)];[kristall((1.62*cos(a),1.62*sin(a),.5),.1,.4,blau,e) for a in(-2.75,-.39)]
wasser2=mat('#8fdcff',0,.05,0,5,0,None,0,var=0,coat=1,emi='#4fc0ff',es=.55)
herz2=lambda p,M:wild.herz(p,M)
@geb
def bank(st):# Königliche Münze, Wahrzeichen: Goldmünze
    S(91);hof(2.5,st);g=leer(VIERTEL);h=[1.25,1.4,1.55,1.7,1.8][st-1];S(92);k=Netz();[k.box((0,.4,.06+.12*i),(2.9-.22*i,2.35-.22*i,.14)) for i in range(2)];k.ob(quad,.02,2,True,g);stufen(g,-.85,1.2,2,.22)
    quader(g,0,.6,.24,2.1,1.35,h);tuer(g,T(0,-.1,.26),.6,.95);n_=2 if st==1 else 4;[saeule(g,x,-.42,.24,h,.13) for x in((-.85,.85) if n_==2 else (-1.05,-.45,.45,1.05))];Netz().box((0,-.1,h+.32),(2.5,1.0,.18)).ob(marmor,.03,2,True,g);platte2d([(-1.25,0),(0,.62),(1.25,0)],.2,marmor,.02,g,T(0,-.42,h+.4));platte2d([(-1.3,0),(0,.7),(1.3,0),(1.16,0),(0,.58),(-1.16,0)],.28,gold,.02,g,T(0,-.42,h+.4));dachs(g,0,.5,h+.36,2.1,1.75,.64,None,False,False)
    muenze(g,T(0,-.58,h+.64,0,0,0,.24),gold,goldd);s=[.62,.75,.85,.95,1.15][st-1];z=h+1.05
    if st>2:S(93);P=ngon(8,.62,pi/8,0,.55);z3=[.3,.5,.6][st-3];n=Netz();n.prisma(P,h+.5,h+1.1+z3);n.ob(putz,.02,2,True,g);leiste(P,h+1.02+z3,.12,.14,marmor,.02,g);leiste(P,h+1.14+z3,.05,.1,gold,.02,g);[fenster(g,T(.58*cos(a),.55+.58*sin(a),h+.98,0,0,a+pi/2),.22,.36+z3*.3,licht,False) for a in[i*pi/4 for i in range(8)]] if st>3 else 0;z=h+1.2+z3
    drehk([(.34,z-.12),(.22,z),(.14,z+.12)],gold,20,.01,g,T(0,.55,0));muenze(g,T(0,.55,z+.08+.9*s,0,0,0,s),gold,goldd)
    if st>1:S(94);muenzen(1.45,-1.35,.08,.38,.3,70,g);kiste(leer(T(-1.5,-1.3,.06,0,0,.3),g),.62)
    if st>2:# Waage
        q=leer(T(1.85,-.35,0),g);drehk([(.16,0),(.13,.08),(.05,.14),(.04,1.6)],gold,12,.005,q);rohr([(-.42,0,1.5),(0,0,1.64),(.42,0,1.55)],.035,gold,8,q)
        for k_,zz in((-1,.95),(1,1.02)):[rohr([(k_*.42,0,1.5),(k_*.42+dx,dy,zz)],.009,stahl,4,q,None,1) for dx,dy in((.17,0),(-.08,.15),(-.08,-.15))];drehk([(.05,-.08),(.2,0),(.19,.02)],gold,18,0,q,T(k_*.42,0,zz))
    if st>3:S(95);[turmk(g,k_*1.35,1.1,.32,h+1.0,.95,None,blau_,1) for k_ in(-1,1)];[laterne(k_*.95,-1.75,1.05,g) for k_ in(-1,1)]
    if st>4:S(96);[turmk(g,k_*1.55,-.05,.27,h+.5,.8,rotd,None,1) for k_ in(-1,1)];torus(1.45,.03,gold,g,T(0,.55,z+1.1,.14,.1,0),70,8);[drehk([(.13,-.02),(.13,.02)],gold,18,.005,g,T(1.45*cos(a),.55+1.45*sin(a),z+1.1+.18*sin(a),pi/2,0,.3)) for a in np.linspace(0,2*pi,8)[:-1]]
@geb
def radio(st):# Signalturm, Wahrzeichen: Horn
    S(101);hof(2.35,st);g=leer(VIERTEL);H=[1.5,2.0,2.4,2.75,3.0][st-1];S(102)
    def horn2(M,s=1,m=None):e=leer(M@T(s=s),g);drehk([(.05,-.55),(.06,-.2),(.1,.1),(.2,.4),(.4,.62),(.62,.74),(.6,.76),(.36,.66),(.17,.42),(.02,.1)],m or gold,30,.005,e,T(rx=pi/2));torus(.62,.035,goldd,e,T(0,-.75,0,pi/2,0,0),40,8);drehk([(.2,.0),(.001,.02)],tief,24,0,e,T(0,-.42,0,pi/2,0,0));rohr([(0,.55,0),(0,.75,0),(0,.8,-.25)],.055,goldd,8,e);[torus(q,.028,rot,e,T(0,y,0,pi/2,0,0),24,6) for q,y in((.085,.0),(.17,-.33))]
    quader(g,0,.45,0,1.75,1.5,.75);tuer(g,T(0,-.33,.04),.52,.66);[fenster(g,T(k*.6,-.31,.28),.18,.34) for k in(-1,1)];n=Netz();zinnen(n,[(-.87,-.3),(.87,-.3),(.87,1.2),(-.87,1.2)],.75,.18,.2,.15,.35);n.ob(quad,.02,2,True,g)
    n=Netz();turm(n,0,.45,.7,H-.7,.62,.5,.24,.32,.16);n.ob(quad,.02,2,True,g);drehk([(.55,.7),(.44,H)],moer,18,0,g,T(0,.45,0));[fenster(g,T(0,-.1,z),.22,.45) for z in np.arange(1.05,H-.6,.75)];drehk([(.5,H-.15),(.8,H+.02),(.82,H+.14),(.5,H+.14)],quad,28,.015,g,T(0,.45,0));torus(.83,.03,gold,g,T(0,.45,H+.08),40,8)
    [saeule(g,.62*cos(a),.45+.62*sin(a),H+.14,1.0,.085) for a in[i*pi/3+pi/6 for i in range(6)]];s=[.6,.7,.78,.85,.95][st-1];horn2(T(0,.35,H+.62,.12,0,0),s);kegel(g,0,.45,H+1.1,.92,.85,rotd,16,True,rot if st>1 else None)
    if st>1:S(103);b=leer(T(1.35,-1.15,0),g);trommel((0,0,.05),.32,.5,b);trommel((-2.7,-.1,.05),.26,.42,b,blau_)
    if st>2:S(104);[horn2(T(k*.62,.35,H*.62,.1,0,k*.75),.5) for k in(-1,1)];[stand(g,k*1.35,-.6,1.7,rot if k<0 else blau_) for k in(-1,1)]
    if st>3:S(105);[torus(q,.03,blauf,g,T(0,-.75-.28*i,H+.7+.04*i,pi/2,0,0),50,6) for i,q in enumerate((.5,.72,.95))];[turmk(g,k*1.35,.9,.3,1.7,.85,None,None,1) for k in(-1,1)];[laterne(k*.7,-1.65,1.05,g) for k in(-1,1)]
    if st>4:S(106);[(rohr([(k*.5,.45,H-.6),(k*1.0,.6,2.2),(k*1.35,.9,2.0)],.07,quad,8,g)) for k in(-1,1)];[horn2(T(k*1.35,.6,2.95,.1,0,k*.5),.5) for k in(-1,1)];kristall((0,.45,H+2.3),.13,.5,blau,g);[turmk(g,k*1.95,-.2,.24,1.15,.7,rotd,None,1) for k in(-1,1)]
@geb
def kino(st):# Lichtspielhaus, Wahrzeichen: Filmrolle
    S(111);hof(2.6,st);g=leer(VIERTEL);b=[.95,1.15,1.32,1.45,1.5][st-1];h=[1.25,1.55,1.8,1.95,2.0][st-1];S(112);y=.95
    quader(g,0,y+.3,0,b*2+.7,.7,h+.55);[saeule(g,k*(b+.18),y-.22,.05,h+.45,.13) for k in(-1,1)];platte2d([(-b-.08,.42),(-b-.08,h+.36),(b+.08,h+.36),(b+.08,.42)],.1,gold,.02,g,T(0,y-.1,0));lw=mat('#dff0ff',0,.6,0,4,0,None,.2,'#304060',.04,emi='#9fd0ff',es=.6);platte2d([(-b,.5),(-b,h+.28),(b,h+.28),(b,.5)],.14,lw,.005,g,T(0,y-.1,0))
    def fig(P,m,w=.035):rohr([(x,y-.18,z) for x,z in P],w,m,6,g,None,3)
    # Szene auf der Leinwand: Burg, Mond, Ritter auf Pferd
    kugel((b*.6,y-.15,h*.98),.17,licht,g,(1,.25,1));platte2d([(-.55,0),(-.55,.55),(-.42,.55),(-.42,.42),(-.28,.42),(-.28,.8),(-.14,1.0),(0,.8),(0,.42),(.16,.42),(.16,.6),(.3,.6),(.3,0)],.05,blau_,.005,g,T(-b*.4,y-.16,.56));fig([(b*.12,.86),(b*.3,.92),(b*.5,.86),(b*.62,1.02)],tief,.075);[fig([(b*x,.84),(b*(x+d),.6)],tief,.03) for x,d in((.14,-.06),(.22,.04),(.45,-.03),(.52,.07))];fig([(b*.33,.95),(b*.33,1.2)],rot,.06);kugel((b*.33,y-.18,1.3),.075,stahl,g,(1,.6,1),12);fig([(b*.2,1.1),(b*.75,1.32)],gold,.018)
    vh=[(k*(b-.12)) for k in(-1,1)]
    if st>1:[vorhang(g,x,y-.24,.45,.42,h-.1) for x in vh]
    S(113)
    for i in range([1,2,3,3,3][st-1]):[Netz().box((x,-.45-.5*i,.24),(.34,.34,.1)).ob(rot,.04,2,True,g) or Netz().box((x,-.27-.5*i,.42),(.34,.09,.36)).ob(rot,.04,2,True,g) or Netz().box((x,-.45-.5*i,.12),(.26,.26,.2)).ob(eiche,.01,1,True,g) for x in(-.85,-.42,0,.42,.85)]
    z=h+.55;platte2d([(-b-.45,0),(-b-.25,.3),(-.5,.42),(0,.6),(.5,.42),(b+.25,.3),(b+.45,0)],.8,blau_,.03,g,T(0,y+.28,z));platte2d([(-b-.5,-.03),(-b-.28,.34),(-.5,.47),(0,.66),(.5,.47),(b+.28,.34),(b+.5,-.03),(b+.36,-.03),(b+.2,.24),(.5,.36),(0,.53),(-.5,.36),(-b-.2,.24),(-b-.36,-.03)],.9,gold,.015,g,T(0,y+.28,z))
    s=[.5,.6,.7,.85,1.0][st-1];r_=leer(T(0,y+.1,z+.5+.75*s,pi/2,0,0,s),g);drehk([(.72,-.09),(.75,0),(.72,.09)],stahl,40,.02,r_);[torus(.72,.055,gold,r_,T(0,0,q),50,8) for q in(-.09,.09)];[drehk([(.17,-.12),(.17,.12)],tief,18,0,r_,T(.4*cos(a),.4*sin(a),0)) for a in np.arange(0,6.2,2*pi/5)];[torus(.18,.03,gold,r_,T(.4*cos(a),.4*sin(a),.1),20,6) for a in np.arange(0,6.2,2*pi/5)];kugel((0,0,.1),.1,kristr if st>3 else gold,r_)
    if st>2:lampen([(-b-.4,y-.12),(b+.4,y-.12)],z-.08,licht,.055,.22,False,g);[laterne(k*1.75,-.9,1.15,g) for k in(-1,1)]
    if st>3:S(114);[turmk(g,k*(b+.55),y+.2,.32,h+1.0,1.0,rotd,rot,1) for k in(-1,1)];w=leer(T(1.75,-1.75,0,0,0,-.4),g);Netz().box((0,0,.38),(.55,.38,.36)).ob(rotd,.02,2,True,w);[torus(.14,.03,gold,w,T(x,-.22,.15,pi/2,0,0),18,6) for x in(-.17,.17)];kugeln([(U(-.2,.2),U(-.12,.12),.62+U(0,.08),.06) for _ in range(16)],.06,weissf,w)
    if st>4:S(115);torus(1.1*s,.03,gold,g,T(0,y+.1,z+.5+.75*s,pi/2-.2,0,0),60,8);[turmk(g,k*2.05,.0,.25,1.5,.8,blau_,None,1) for k in(-1,1)];[rohr([(k*(b+.1),y-.2,z+.1),(k*1.9,-.6,z+1.5)],lambda t:.03+.18*t,mat('#fff2b0',0,1,0,emi='#ffe9a0',es=.5),10,g,None,1) for k in()]
@geb
def festung(st):# Schwertzitadelle, Wahrzeichen: Schwert
    a_=sys.argv;sys.argv=['x','c'];import fest;sys.argv=a_;fest.c_stufe(st)
@geb
def bauplatz(st):# eingezäunter Bauplatz mit Holzkran und Quadern
    S(131);hof(2.35,1);e=leer(VIERTEL);Q=[(-1.6,-1.4),(1.6,-1.4),(1.6,1.4),(-1.6,1.4)];[drehk([(.09,0),(.07,.6)],quad,10,.01,e,T(x,y,0)) for x,y in Q];[rohr([(*a,.5),((a[0]+b[0])/2,(a[1]+b[1])/2,.38),(*b,.5)],.025,rot,6,e) for a,b in zip(Q,Q[1:]+Q[:1])]
    n=Netz();[mauer(n,(-1.1,y),(.2,y),.05,h,.26,.24,.4) for y,h in((.9,.75),(-.35,.35))];mauer(n,(-1.1,.9),(-1.1,-.35),.05,.55,.26,.24,.4);n.ob(quad,.02,2,True,e)
    rohr([(.85,.6,0),(.85,.6,2.0)],.08,eiche,8,e,None,1);rohr([(.1,.35,2.05),(1.35,.78,1.85)],.06,eiche,8,e,None,1);rohr([(.85,.6,1.3),(.4,.45,1.95)],.045,eiche,7,e,None,1);rohr([(.15,.37,2.0),(.15,.37,1.25)],.018,seil,5,e,None,1);Netz().box((.15,.37,1.05),(.42,.36,.34)).ob(quad,.04,2,True,e);[Netz().box((0,0,0),(.4,.34,.28),T(x,y,z,0,0,i*.3)).ob(quad,.04,2,True,e) for i,(x,y,z) in enumerate(((.95,-.75,.18),(1.35,-.65,.18),(1.13,-.7,.47)))]
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel
    import wk;S(121);hof(2.5,st);g=leer(VIERTEL);S(122);wk.kammer(g,wk.ph(st),wk.pal(wandart='stein',wand=quad,wand2=quadd,dach=purpur,dachart='zwiebel',rand=gold,holz=eiche,tuer=eiche,licht=licht,z0=.12))
def setze(f,st,M=None):
    sk={('rathaus',5):.9,('oper',5):.92,('bank',5):.94,('bib',5):.94,('schatz',5):.96,('radio',5):.93}.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st);kit._st.ob(fels_,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
if __name__=='__main__' and sys.argv[1]=='punkte':# Laternen aller Gebäude als Lichtpunkte fürs Dorf
    import json;out={}
    for n in G:
        for q in(1,2,3,4,5):
            if n=='bauplatz':continue
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];FL.clear();setze(G[n],q);bpy.context.view_layer.update();L=[]
            for x,y,z,s_,par in FL:v=(par.matrix_world if par else Matrix.Identity(4))@V((x,y,z));L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),s_])
            if L:out[f'{n}_{q}']=L
    json.dump(out,open('kfeuer.json','w'),separators=(',',':'));print(len(out));sys.exit()
if __name__=='__main__':
    import time;t0_=time.time();nm=sys.argv[1];PR=int(sys.argv[3]) if len(sys.argv)>3 else 16;W=int(sys.argv[4]) if len(sys.argv)>4 else 400;tr='t' in sys.argv[5:]
    ST=[int(x) for x in sys.argv[2].split(',')];NM=list(G) if nm=='alle' else nm.split(',')
    for nm in NM:
        for st in ST:
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
            try:setze(G[nm],st)
            except Exception as ex:import traceback;traceback.print_exc();print('FEHLER',nm,st);continue
            if tr:o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde,0);o.is_shadow_catcher=True
            else:Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(gruen,0)
            gr=nm=='festung';szene((0,0,2.75 if gr else 1.95),9.4 if gr else 7.7,W,W,PR,aus=f'k_{nm}_{st}.png',richt=RI,trans=tr);print(nm,st,round(time.time()-t0_),'s',flush=True)
