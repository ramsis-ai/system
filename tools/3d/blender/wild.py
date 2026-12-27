# Zeitalter 1, Wildnis: alle Gebäude mit 4 Ausbaustufen.  python wild.py <name> <stufe> [Proben] [Breite] [t = transparent]
# python wild.py dorf 4 Proben Breite  rendert das ganze Dorf
import sys;from kit import *
import kit
S=lambda n:bl.rnd.seed(n)
U=bl.rnd.uniform
# ---------- Bauteile ----------
def platz(r=2.5,m=None,n=26):
    P=[(q*cos(i*2*pi/n),q*sin(i*2*pi/n)) for i in range(n) for q in[r+U(-.13,.13)]];q=Netz();q.prisma(P,-.02,.06,.97);q.ob(m or erde,.03)
    for i in range(34):a=U(0,6.28);d=r+U(-.12,.35);kristallstein(d*cos(a),d*sin(a),U(.05,.13))
def ton(o,c):o.data.color_attributes['col'].data.foreach_set('color',np.tile([c,c,c,1],len(o.data.vertices)).astype('f'));return o
def stamm(a,b,r=.1,par=None,m=None,enden=True):
    a,b=V(a),V(b);d=(b-a).normalized();o=ton(rohr([a,a.lerp(b,.5)+V((U(-.01,.01),0,U(-.01,.01))),b],lambda t:r*(1+.05*sin(t*9)),m or roh,9,par,None,3),U(.8,1.2))
    if enden:
        for p,q in((a,-d),(b,d)):drehk([(r*.86,0),(r*.8,.012)],spitze,9,0,par,Matrix.Translation(p)@q.to_track_quat('Z','Y').to_matrix().to_4x4())
    return o
def pfahl(x,y,h,w=.13,par=None,kip=.05,z=0):
    M=T(x,y,z,U(-kip,kip),U(-kip,kip),U(0,6));ton(drehk([(w*1.05,0),(w,h*.4),(w*.96,h)],roh,9,.01,par,M),U(.75,1.2));drehk([(w*.95,h),(.015,h+w*2.1)],spitze,9,.008,par,M)
def wickel(p,r,par=None,n=3,M=None):[torus(r,.03,seil,par,(M or Matrix.Identity(4))@T(p[0],p[1],p[2]+i*.055),18,6) for i in range(n)]
def stroh(par,x,y,z,r,h,lagen=5,m=None):# Strohdach aus vielen Bündeln
    N_=Netz();drehk([(r*.9,z),(.03,z+h*.96)],tief,16,0,par,T(x,y,0))
    for l in range(lagen):
        t0=l/lagen;t1=min(1,(l+1.55)/lagen);k=max(9,int(2*pi*r*(1-t0)/.13))
        for i in range(k):
            a=(i+U(-.3,.3))*2*pi/k;ra=r*(1-t0)*1.0+.05;rb=r*(1-t1)+.03;za=z+h*t0-U(0,.12);zb=z+h*t1;w=.085*U(.8,1.3)*(1 if t0<.7 else .7);d=V((cos(a),sin(a),0));s=V((-sin(a),cos(a),0));u=(d*(rb-ra)+V((0,0,zb-za))).normalized();nn=s.cross(u);nn=nn if nn.dot(d)>0 else -nn
            p0=V((x,y,0))+d*ra+V((0,0,za));p1=V((x,y,0))+d*rb+V((0,0,zb));v=[p0-s*w-nn*.02,p0+s*w-nn*.02,p0+s*w*.8+nn*.05,p0-s*w*.8+nn*.05,p1-s*w*.5-nn*.02,p1+s*w*.5-nn*.02,p1+s*w*.45+nn*.03,p1-s*w*.45+nn*.03]
            N_.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],grau(.22))
    o=N_.ob(m or stroh_,.012,1,True,par);drehk([(.13,z+h*.9),(.09,z+h*1.03),(.02,z+h*1.12)],seil,10,.01,par,T(x,y,0));return o
def blockhaus(par,x,y,w,d,h,r=.11,tuer=True,z=0):
    n=round(h/(2*r));Netz().box((x,y,z+h/2),(w-.05,d-.05,h)).ob(tief,0,1,True,par)
    for i in range(n):
        q=z+r+i*2*r;e=.17+U(0,.07)
        for s in(-1,1):
            if s<0 and tuer and q-z<.95:stamm((x-w/2-e,y-d/2,q),(x-.32,y-d/2,q),r,par);stamm((x+.32,y-d/2,q),(x+w/2+e,y-d/2,q),r,par)
            else:stamm((x-w/2-e,y+s*d/2,q),(x+w/2+e,y+s*d/2,q),r,par)
            stamm((x+s*w/2,y-d/2-e,q+r*.9),(x+s*w/2,y+d/2+e,q+r*.9),r,par)
    if tuer:
        for s in(-1,1):stamm((x+s*.34,y-d/2-.06,z),(x+s*.34,y-d/2-.06,z+1.08),.075,par)
        stamm((x-.5,y-d/2-.08,z+1.1),(x+.5,y-d/2-.08,z+1.1),.085,par);fahne((x-.0,y-d/2-.06,z+1.02),.52,.72,rot,par)
def satteldach(par,x,y,z,w,d,h,m=None,ho=True):# First entlang x
    ue=.3;L=math.hypot(d/2+ue,h);wi=math.atan2(h,d/2+ue);N_=Netz()
    for s in(-1,1):
        for l in range(5):
            k=int((w+.7)/.17)
            for i in range(k):
                px=x-(w+.6)/2+(i+.5)*(w+.6)/k;t=(l+.35)/5*L;N_.box((0,0,0),((w+.6)/k*.94,L/5*1.45+U(-.05,.09),.055),T(px,y+s*(d/2+ue-t*cos(wi)),z-.06+t*sin(wi)+.035*(l%2)+.03,-s*0+(wi if s<0 else -wi)*1.0+(.09 if s<0 else -.09)*-1,0,U(-.03,.03)),grau(.22),.008)
    N_.ob(m or stroh_,.012,1,True,par)
    for s in(-1,1):platte2d([(-d/2,0),(-d/2,ue*h/(d/2+ue)),(0,h*.97),(d/2,ue*h/(d/2+ue)),(d/2,0)],.08,roh,.01,par,T(x+s*(w/2),y,z-.05,0,0,pi/2))
    stamm((x-w/2-.42,y,z+h+.02),(x+w/2+.42,y,z+h+.02),.085,par)
    if ho:
        for s in(-1,1):
            for q in(-1,1):rohr([(x+s*(w/2+.32),y,z+h-.05),(x+s*(w/2+.36),y+q*.22,z+h+.25),(x+s*(w/2+.3),y+q*.3,z+h+.62)],lambda t:.075*(1-t)+.01,knochen,9,par)
def fackel(p,h=1.0,par=None,s=.7):rohr([p,(p[0],p[1],p[2]+h)],.05,roh,8,par,None,1);torus(.085,.03,seil,par,T(p[0],p[1],p[2]+h-.05),16,6);flamme((p[0],p[1],p[2]+h+.02),s,par)
def feuerstelle(x,y,s=1,par=None,licht_=22):
    [Netz().box((0,0,0),(.2*s,.16*s,.15*s),T(x+.33*s*cos(i*.9),y+.33*s*sin(i*.9),.1,U(0,1),U(0,1),i),grau(.2),.02).ob(stein2,.03,2,True,par) for i in range(7)];[rohr([(x+.28*s*cos(i*1.25),y+.28*s*sin(i*1.25),.1),(x-.04*cos(i*1.25),y-.04*sin(i*1.25),.4*s)],.05*s,roh,7,par,None,1) for i in range(5)];flamme((x,y,.2),s,par);punktlicht((x,y,.9),licht_,'#ff7a2a',.15,par)
def fels(L,m=None,par=None,q_=.07,h=.05):# Felsblöcke (x,y,b,h[,kippen])
    f=Feld();X=[];
    for i,(x,y,b,hh) in enumerate(L):f.b((x,y,hh/2),(b,b*.88,hh),(U(-.14,.14),U(-.14,.14),i*2.1),.05,.04,0,0);X+=[(x-b,y-b),(x+b,y+b)]
    lo=[min(p[0] for p in X)-.2,min(p[1] for p in X)-.2,0];hi=[max(p[0] for p in X)+.2,max(p[1] for p in X)+.2,max(l[3] for l in L)+.4]
    o=f.netz(lo,hi,h,m or fels_,glatt=False,par=par);q=o.modifiers.new('d','DECIMATE');q.ratio=q_;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=1;q.limit_method='ANGLE';return f
fels_=mat('#71758a',0,.7,.5,4,.8,'#c9d0e6',.8,'#1a1a26',.18)
def schaedel(M,par=None,hornl=1.0):
    f=Feld();f.e((0,0,.12),(.42,.36,.32),k=.1);f.k((0,-.1,.02),(0,-.62,-.2),.27,.17,.14);f.k((.16,-.15,.2),(.36,-.05,.22),.11,.12,.08);f.k((.28,-.05,-.08),(.2,-.4,-.2),.1,.07,.08);f.e((.2,-.3,.08),(.115,.14,.1),(0,0,-.4),.03,1);f.e((.06,-.76,-.12),(.045,.09,.06),k=.02,op=1);sk=leer(M,par);f.netz((-.7,-1.05,-.6),(.7,.6,.7),.025,knochen,par=sk)
    for k in(-1,1):
        rohr([(k*.3,.05,.28),(k*.75*hornl,.1,.42),(k*1.08*hornl,-.05,.78),(k*1.05*hornl,-.25,1.2)],lambda t:.13*(1-t)**.8+.01,knochen,14,sk,None,8);kugel((k*.2,-.27,.07),.055,auge_,sk)
        for i in range(4):rohr([(k*(.12+.015*i),-.68+i*.11,-.28+i*.02),(k*(.125+.015*i),-.69+i*.11,-.44+i*.03)],lambda t:.035*(1-t)+.004,knochen,7,sk,None,1)
def stosszaehne(par,b,h,y=0,r=.16):
    for k in(-1,1):rohr([(k*b,y,0),(k*b*1.35,y-.1,h*.45),(k*b*1.1,y-.15,h*.85),(k*b*.4,y-.1,h*1.05)],lambda t:r*(1-t)**.7+.012,knochen,14,par);[torus(r*.92-.0*i,.03,seil,par,T(k*(b+.06*i+.05),y,.22+.1*i,0,k*.2,0),18,6) for i in range(2)]
def maske(par,M,m1,m2,s=1,typ=0):# geschnitzte Holzmaske
    e=leer(M@T(s=s),par);P=[(-.36,.62),(0,.74),(.36,.62),(.46,.2),(.34,-.4),(.14,-.72),(-.14,-.72),(-.34,-.4),(-.46,.2)];platte2d([(x*1.13,z*1.1) for x,z in P],.12,roh,.03,e,T(0,.06,0));platte2d(P,.2,m1,.05,e,None,3)
    for k in(-1,1):
        platte2d([(k*.08,.2),(k*.34,.3),(k*.31,.1),(k*.12,.06)],.25,tief,.01,e);kugel((k*.2,-.12,.17),.045,auge_,e);platte2d([(k*.05,.32),(k*.4,.46),(k*.4,.38),(k*.07,.24)],.3,m2,.015,e);platte2d([(k*.2,-.1),(k*.36,-.02),(k*.32,-.16),(k*.18,-.2)],.24,m2,.01,e)
        for i in range(3):rohr([(k*(.1+.14*i),.02,.62-.05*i),(k*(.14+.24*i),.05,1.0-.1*i)],lambda t:.06*(1-t*.5),(rot,tuerk,ocker)[i],6,e,None,1)
    platte2d([(-.05,.25),(.05,.25),(.1,-.18),(-.1,-.18)],.34,m1,.03,e);platte2d([(-.22,-.3),(.22,-.3),(.16,-.52),(-.16,-.52)] if typ==0 else [(-.2,-.48),(.2,-.48),(.13,-.32),(-.13,-.32)],.25,tief,.01,e)
    for i in range(4):platte2d([(-.15+.1*i-.035,-.3 if typ==0 else -.34),(-.15+.1*i+.035,-.3 if typ==0 else -.34),(-.15+.1*i,-.41)],.29,knochen,.005,e)
def totem(x,y,h,par=None,rz=0):
    e=leer(T(x,y,0,0,0,rz),par);n=max(2,round(h/.7));C=[rot,tuerk,ocker,weissf]
    for i in range(n):
        z=i*.7;drehk([(.24,z),(.27,z+.1),(.27,z+.58),(.23,z+.68)],roh,12,.02,e);drehk([(.285,z+.05),(.285,z+.14)],C[i%4],12,.01,e)
        for k in(-1,1):kugel((k*.11,-.25,z+.45),.07,weissf,e);kugel((k*.11,-.3,z+.45),.04,auge_,e)
        platte2d([(-.2,z+.56),(.2,z+.56),(.16,z+.62),(-.16,z+.62)],.62,C[(i+1)%4],.02,e);rohr([(0,-.22,z+.33),(0,-.42,z+.28),(0,-.47,z+.18)],lambda t:.08*(1-t)+.012,C[(i+2)%4],9,e)
        Netz().box((0,-.26,z+.22),(.22,.05,.05)).ob(tief,.01,1,True,e)
    for k in(-1,1):platte2d([(k*.2,h-.35),(k*.85,h-.05),(k*.8,h-.28),(k*.62,h-.3),(k*.58,h-.45),(k*.4,h-.45),(k*.2,h-.6)],.09,C[1],.02,e)
    return e
def trommel(p,r,h,par=None,m=None):
    M=T(*p);drehk([(r*.86,0),(r*1.02,h*.5),(r*.95,h)],roh,20,.02,par,M);drehk([(r*.97,h*.96),(r*.97,h*1.02),(.001,h*1.04)],weissf,20,0,par,M);torus(r*.98,.035,seil,par,M@T(0,0,h*.93),28,6);torus(r*.92,.03,seil,par,M@T(0,0,h*.1),28,6)
    for i in range(10):a=i*2*pi/10;b=a+pi/10;rohr([V(p)+V((r*.98*cos(a),r*.98*sin(a),h*.9)),V(p)+V((r*1.05*cos(b),r*1.05*sin(b),h*.5)),V(p)+V((r*.93*cos(a),r*.93*sin(a),h*.12))],.014,m or rot,5,par,None,1)
def topf(x,y,s=1,m=None,z=.05,par=None):drehk([(.1*s,0),(.2*s,.14*s),(.17*s,.3*s),(.11*s,.36*s),(.14*s,.42*s),(.09*s,.42*s)],m or ocker,16,0,par,T(x,y,z));torus(.18*s,.016*s,tuerk,par,T(x,y,z+.22*s),20,6)
def zaun(P,par=None):
    for a,b in zip(P,P[1:]):
        for z in(.2,.4):stamm((*a,z),(*b,z),.035,par,None,False)
        stamm((*a,0),(*a,.56),.055,par,None,False)
    stamm((*P[-1],0),(*P[-1],.56),.055,par,None,False)
def muenzen(x,y,z,r,h,n,par=None,m=None):
    N_=Netz();k=14
    for i in range(n):
        u=math.sqrt(U(0,1));a=U(0,6.28);M=T(x+cos(a)*u*r,y+sin(a)*u*r,z+(1-u)*h+U(0,.05),U(-.6,.6),U(-.6,.6),0);q=.1;v=[(q*cos(j*2*pi/k),q*sin(j*2*pi/k),w) for w in(0,.03) for j in range(k)];N_.add(v,[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],grau(.1),M)
    drehk([(r*.95,z-.05),(r*.6,z+h*.4),(.02,z+h)],goldd,20,0,par,T(x,y,0));return N_.ob(m or gold,.006,1,True,par)
def busch(x,y,s,m=None,par=None):[ton(kugel((x+U(-.5,.5)*s,y+U(-.5,.5)*s,s*U(.25,.7)),s*U(.35,.55),m or gruen,par,n=10),U(.8,1.25)) for _ in range(6)]
G={}
geb=lambda f:G.setdefault(f.__name__,f)
# ---------- Gebäude ----------
@geb
def rathaus(st):
    S(1);platz(2.7);g=leer(T(rz=pi/4))
    # Häuptlingshalle, wächst in Breite und Höhe
    S(2);R=[1.15,1.3,1.4,1.4][st-1];H=[1.15,1.25,1.35,1.35][st-1];y0=[0,.35,.45,.45][st-1];n=int(2*pi*R/.24)
    drehk([(R-.08,0),(R-.08,H)],tief,24,0,g,T(0,y0,0))
    for i in range(n):
        a=i*2*pi/n
        if abs((a+pi/2+pi)%(2*pi)-pi)<.34/R and True:continue
        stamm((R*cos(a),y0+R*sin(a),0),(R*cos(a),y0+R*sin(a),H),.12,g,None,False)
    for z in(.35,H-.12):torus(R+.12,.04,seil,g,T(0,y0,z),50,6)
    stroh(g,0,y0,H-.12,R+.5,1.35 if st<3 else 1.0,6)
    for k in(-1,1):stamm((k*.4,y0-R-.03,0),(k*.4,y0-R-.03,1.15),.09,g)
    stamm((-.6,y0-R-.05,1.17),(.6,y0-R-.05,1.17),.1,g);fahne((0,y0-R-.02,1.08),.62,.72,rot,g)
    if st==1:feuerstelle(1.2,-1.2,.9,g);stamm((.3,-1.5,.1),(.75,-1.85,.1),.1,g);rohr([(0,y0,2.3),(0,y0,3.1)],.035,roh,7,g,None,1);kristall((0,y0,3.0),.16,.55,blau,g,(0,0,0),6,.45)
    if st>1:# Stoßzahntor, Seitenhütten
        S(3);e=leer(T(0,-1.75,0),g);stosszaehne(e,.85,2.1,0,.17)
        for k in(-1,1):S(4+k);drehk([(.52,0),(.52,.8)],tief,16,0,g,T(k*1.72,.2,0));[stamm((k*1.72+.56*cos(a),.2+.56*sin(a),0),(k*1.72+.56*cos(a),.2+.56*sin(a),.85),.1,g,None,False) for a in[i*2*pi/17 for i in range(17)]];stroh(g,k*1.72,.2,.75,.85,.85,4);Netz().box((k*1.72,-.42,.5),(.24,.12,.26)).ob(licht,.02,1,True,g)
        for k in(-1,1):fackel((k*1.35,-1.55,.02),.95,g,.75)
    if st==2:rohr([(0,y0,2.4),(0,y0,3.2)],.035,roh,7,g,None,1);kristall((0,y0,3.1),.2,.7,blau,g,(0,0,0),6,.45)
    if st>2:# Turm mit Kristall
        S(7);t=leer(T(0,y0,2.05),g);[stamm((x*.55,y*.55,-.3),(x*.42,y*.42,1.25),.085,t) for x in(-1,1) for y in(-1,1)];blockhaus(t,0,0,.95,.95,.72,.09,False,.0)
        for x,y in((0,-.55),(.55,0),(-.55,0)):Netz().box((x,y,.38),(.3 if y else .1,.1 if y else .3,.32)).ob(licht,.02,1,True,t)
        n_=Netz();[n_.box((-.6+.2*i,0,.86),(.18,1.35,.07),None,grau(.2),.01) for i in range(7)];n_.ob(roh,.012,1,True,t)
        [stamm((x*.52,y*.52,.85),(x*.52,y*.52,1.65),.055,t,None,False) for x in(-1,1) for y in(-1,1)]
        if st==3:stroh(t,0,0,1.55,.85,.8,4);kristall((0,0,2.35),.18,.7,blau,t,(0,0,0),6,.45)
        else:
            stroh(t,0,0,1.55,.95,.55,4);
            for k in range(4):a=k*pi/2+pi/4;rohr([(.2*cos(a),.2*sin(a),2.0),(.52*cos(a),.52*sin(a),2.35),(.42*cos(a),.42*sin(a),2.95)],lambda t_:.09*(1-t_)+.012,knochen,10,t)
            kristall((0,0,2.05),.34,1.25,blau,t,(0,0,0),6,.45);torus(.6,.035,gold,t,T(0,0,2.5,.15,.1,0),50,8);torus(.72,.018,blauf,t,T(0,0,2.5,-.2,.15,0),50,6)
    if st>3:
        S(9);totem(-2.05,-1.2,2.1,g,.25);totem(2.05,-1.2,2.1,g,-.25);schaedel(T(0,-1.95,2.25,-.05,0,0,.85),g,.8);torus(R+.16,.05,gold,g,T(0,y0,H-.02),60,8)
        for k in(-1,1):fahne((k*.62,y0-R-.42,1.62),.4,.8,tuerk,g)
    return 5.9 if st>2 else 5.9,1.75
@geb
def bib(st):
    S(11);platz(2.4);
    if st==1:S(12);zelt_(-.3,.3,1.25,2.2,pi/4*.6);tafel(1.35,-.95,.95,pi/4);topf(.4,-1.6,1.1)
    else:
        S(13);blockhaus(None,-.15,.35,2.4,2.0,1.35);satteldach(None,-.15,.35,1.4,2.4,2.0,1.0)
        Netz().box((1.15,.35,.8),(.12,.55,.4)).ob(licht,.02,1);
        for y in(.02,.68):stamm((1.22,y,.5),(1.22,y,1.15),.04,None,None,False)
        S(14);tafel(1.55,-1.3,1.05,pi/4);topf(-1.55,-1.2,1.1)
    if st>2:# Regal mit Schriftrollen, weitere Tafeln
        S(15);e=leer(T(1.75,.6,0,0,0,pi/2))
        for z in(.15,.55,.95):Netz().box((0,0,z),(1.5,.4,.06)).ob(roh,.01,1,True,e)
        for x in(-.75,.75):stamm((x,0,0),(x,0,1.35),.06,e)
        N_=[(x,z) for z in(.27,.67,1.07) for x in np.arange(-.6,.65,.2)]
        for i,(x,z) in enumerate(N_):drehk([(.085,-.2),(.085,.2)],(weissf,leder,weissf)[i%3],12,.01,e,T(x,-.02,z,pi/2,0,0));torus(.088,.018,(rot,tuerk,ocker)[i%3],e,T(x,-.12,z,pi/2,0,0),16,6)
        tafel(-1.35,-1.75,.75,.5);tafel(2.05,-.75,.7,1.1)
    if st>3:# riesiges Buch aus Leder und Knochen
        S(17);b=leer(T(-.15,.2,2.95,.5,0,pi/4,1.15));[Netz().box((k*.5,0,-.03),(1.05,1.3,.09),T(ry=-k*.2)).ob(leder,.03,2,True,b) for k in(-1,1)]
        for k in(-1,1):
            for i in range(4):Netz().box((k*(.47-.01*i),0,.05+i*.05),(.92-.03*i,1.16,.045),T(ry=-k*(.2-.03*i))).ob(weissf,.012,1,True,b)
            for i in range(5):Netz().box((k*.47,.4-.2*i,.27),(.6 if i%2 else .45,.05,.02),T(ry=-k*.1)).ob(blauf,.004,1,True,b)
            rohr([(k*1.0,-.62,.2),(k*1.25,-.75,.45),(k*1.2,-.7,.8)],lambda t:.07*(1-t)+.01,knochen,8,b);rohr([(k*1.0,.62,.2),(k*1.25,.75,.45),(k*1.2,.7,.8)],lambda t:.07*(1-t)+.01,knochen,8,b)
        for k in(-1,1):stamm((-.15+k*.3,.35-k*.0,2.3),(-.15+k*.25,.3,2.95),.07)
        kristall((-.15+.3,-.1,3.35),.1,.36,blau);fackel((-1.0,-1.75,0),1.0);fackel((.75,-1.95,0),1.0)
    return 5.3,1.45
def tafel(x,y,s,rz):
    e=leer(T(x,y,0,-.12,0,rz,s));platte2d([(-.42,0),(-.46,.8),(-.3,1.1),(.1,1.2),(.4,1.0),(.45,.3),(.4,0)],.2,fels_,.05,e)
    for i in range(4):
        for j in range(3):
            q=(i*3+j)%4;x_,z_=-.24+.24*j,.28+.2*i;platte2d([[(-.07,0),(0,.1),(.07,0)],[(-.06,0),(-.06,.1),(.06,.1),(.06,0)],[(-.08,.02),(.08,.02),(.08,.06),(-.08,.06)],[(-.05,-.02),(0,.11),(.05,-.02),(0,.03)]][q],.23,blauf,.002,e,T(x_,0,z_))
def zelt_(x,y,r_,h,rz,tuer=True):
    g_=leer(T(x,y,.05,0,0,rz));k=13;v=[];f_=[]
    for i in range(k):a_=i*2*pi/k;q=r_*(1+.06*(i%2));v+=[(q*cos(a_),q*sin(a_),0),(q*.52*cos(a_),q*.52*sin(a_),h*.52-.05*(i%2)),(.07*cos(a_),.07*sin(a_),h)]
    for i in range(k):j=(i+1)%k;f_+=[(i*3,j*3,j*3+1,i*3+1),(i*3+1,j*3+1,j*3+2,i*3+2)]
    o=Netz().add(v,f_).ob(leder,0,2,False,g_);o.modifiers.new('s','SOLIDIFY').thickness=.05
    for i in range(6):a_=i*2*pi/6;rohr([(-.06*cos(a_),-.06*sin(a_),h*.85),(.3*cos(a_),.3*sin(a_),h*1.22)],.035,roh,6,g_,None,1)
    platte2d([(-.34*r_,0),(0,.95*r_),(.34*r_,0)],.08,tief,.01,g_,T(0,-r_*.9,0,-math.atan2(r_*.48,h*.52),0,0))
    for q,m in((.3,rot),(.5,tuerk),(.66,rot)):torus(r_*(1-q*.92)+.03,.032,m,g_,T(0,0,h*q),40,6)
@geb
def oper(st):
    S(21);platz(2.6);g=leer(T(rz=pi/4))
    n_=Netz();[n_.box((-1.35+.225*i,.35,.42),(.21,1.9,.09),None,grau(.2),.01) for i in range(13)];n_.ob(roh,.015,1,True,g);[stamm((-1.5,y,.22+0),(1.5,y,.22),.14,g) for y in(-.55,.3,1.2)]
    S(22);feuerstelle(0,-1.45,.85,g)
    if st==1:trommel((-.8,.5,.47),.32,.5,g);fackel((1.2,1.0,.4),1.2,g)
    if st>1:# Rückwand aus Häuten
        for k in(-1,1):stamm((k*1.55,1.25,0),(k*1.55,1.25,2.7),.13,g);wickel((k*1.55,1.25,2.3),.15,g)
        stamm((-1.95,1.25,2.55),(1.95,1.25,2.55),.11,g);v=[];nx,nz=26,12
        for j in range(nz+1):
            for i in range(nx+1):u=i/nx;t=j/nz;v.append((-1.42+2.84*u,1.2-.09*sin(u*34)*(.4+.6*t),2.5-1.98*t))
        o=Netz().add(v,[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(nz) for i in range(nx)]).ob(rot,0,1,True,g);o.modifiers.new('s','SOLIDIFY').thickness=.04;trommel((-1.0,.4,.47),.3,.45,g);trommel((1.05,.5,.47),.36,.6,g,tuerk)
        for k in(-1,1):fackel((k*1.6,-.55,.02),1.15,g,.8)
    if st>2:# Masken
        S(24);maske(g,T(-.72,1.02,1.62,.0,.06,0,1.0),ocker,rot,1,0);maske(g,T(.72,1.02,1.62,0,-.06,0,1.0),tuerk,weissf,1,1)
        for i,(r_,a0) in enumerate(((2.15,.55),(2.5,.6))):
            for k in(-1,1):a=-pi/2+k*.62;stamm((r_*cos(a-.27),r_*sin(a-.27),.16+.14*i),(r_*cos(a+.27),r_*sin(a+.27),.16+.14*i),.12,g)
    if st>3:
        S(26);maske(g,T(0,1.0,3.35,-.08,0,0,1.35),rot,ocker,1,0)
        for k in(-1,1):rohr([(k*1.55,1.25,2.6),(k*2.1,1.15,3.0),(k*2.25,1.0,3.7),(k*1.85,.85,4.2)],lambda t:.17*(1-t)**.7+.012,knochen,14,g);lampen([(k*1.9,1.12,2.42)[:2],(0,1.12)],2.42,licht,.06,.26,False,g)
        trommel((0,.75,.47),.42,.7,g,ocker)
        for k in(-1,1):torus(.2,.05,gold,g,T(k*1.55,1.25,2.75),24,8)
    return 5.7,1.6
def hantel(M,r,l,par=None,m=None,mm=None):
    e=leer(M,par);stamm((-l/2-.15,0,0),(l/2+.15,0,0),r*.16,e)
    for k in(-1,1):
        for i,(q,w,x) in enumerate(((1,.3,.5),(.78,.24,.5+.42))):drehk([(r*q,-w/2*r),(r*q*1.03,0),(r*q,w/2*r)],m or fels_,18,.05*r,e,T(k*(l*x*.62+l*.02),0,0,0,pi/2,0));torus(r*q*.62,r*.05,mm or rot,e,T(k*(l*x*.62+l*.02+w*r*.5),0,0,0,pi/2,0),30,6)
@geb
def halle(st):
    S(31);platz(2.5);g=leer(T(rz=pi/4*.0))
    S(32);e=leer(T(.95,-1.25,0,0,0,pi/4));[stamm((k*.42,0,0),(k*.42,0,.62),.07,e) for k in(-1,1)];[rohr([(k*.42,0,.55),(k*.42,q*.13,.8)],.045,roh,7,e,None,1) for k in(-1,1) for q in(-1,1)];hantel(T(0,0,.76),.34,1.7,e)
    for i,(x,y,s) in enumerate(((-1.1,-1.55,.32),(-.55,-1.85,.24),(-1.6,-1.1,.2))):Netz().box((0,0,0),(s*1.8,s*1.6,s*1.6),T(x,y,s*.8,0,0,i),(1,1,1),s*.2).ob(fels_,.07)
    if st==1:S(33);[stamm((x,1.0,0),(x,1.0,1.9),.1) for x in(-.9,.7)];stamm((-1.1,1.0,1.8),(.9,1.0,1.8),.09);feuerstelle(-.2,.1,.8)
    if st>1:# Pavillon
        S(34);n_=Netz();[n_.box((-1.35+.225*i,.55,.2),(.21,2.1,.08),None,grau(.2),.01) for i in range(13)];n_.ob(roh,.012,1);[stamm((x,y,0),(x,y,1.75),.12) for x in(-1.35,1.35) for y in(-.4,1.5)];[stamm((-1.7,y,1.75),(1.7,y,1.75),.1) for y in(-.4,1.5)];[stamm((x,-.75,1.72),(x,1.85,1.72),.1) for x in(-1.35,1.35)];satteldach(None,0,.55,1.85,2.7,2.1,.95,None,st>2)
        [wickel((x,-.4,1.45),.14) for x in(-1.35,1.35)]
    if st>2:# Sandsäcke, Übungspuppe
        S(36)
        for x in(-.7,0,.7):rohr([(x,-.4,1.72),(x,-.4,1.35)],.02,seil,6,None,None,1);drehk([(.06,.55),(.2,.62),(.23,.95),(.2,1.28),(.06,1.38)],leder,14,.01,None,T(x,-.4,0));torus(.225,.025,rot,None,T(x,-.4,.95),20,6)
        p=leer(T(2.0,.35,0,0,0,pi/3));stamm((0,0,0),(0,0,1.35),.09,p);stamm((-.5,0,1.0),(.5,0,1.0),.07,p);kugel((0,0,1.5),.2,seil,p,(1,1,1.15));drehk([(.12,.55),(.24,.75),(.26,1.05),(.14,1.2)],stroh_,12,.01,p);torus(.255,.03,rot,p,T(0,0,.9),20,6);fackel((-2.0,.1,0),1.15)
    if st>3:
        S(38);[rohr([(x,.55,2.75),(x,.55,3.35)],.09,roh,9,None,None,1) for x in(-.4,.4)];hantel(T(0,.55,3.45,0,0,.12),.72,2.5,None,None,gold);fahne((1.62,-.55,1.62),.45,.9,rot,None,0);fahne((-1.05,-.55,1.62),.45,.9,rot,None,0);fackel((2.05,-.75,0),1.15)
    return 5.5,1.45
@geb
def arena(st):
    S(41);platz(2.75);n_=Netz();n_.prisma(ngon(36,1.55),.05,.1);n_.ob(sand,.02);cam=-pi/4
    torus(1.0,.02,weissf,None,T(0,0,.1),60,6)
    S(42);R=1.62;k=12;Q=[(R*cos(i*2*pi/k),R*sin(i*2*pi/k)) for i in range(k)]
    if st<3:
        for x,y in Q:pfahl(x,y,.62,.09)
        for z in(.3,.5):rohr([(x*1.0,y*1.0,z+(-.05 if i%2 else 0)) for i,(x,y) in enumerate(Q+[Q[0]])],.03,seil,7,None,None,4)
    if st<3:fahne((Q[3][0],Q[3][1]-.05,1.6),.5,.7,rot,None,pi/4);stamm((Q[3][0],Q[3][1],0),(Q[3][0],Q[3][1],1.65),.06)
    if st==1:topf(-1.95,-1.3,1.2);[stamm((2.0*cos(a-.2),2.0*sin(a-.2),.14),(2.0*cos(a+.2),2.0*sin(a+.2),.14),.13) for a in(.4,1.5,2.6)]
    if st>1:# Ränge im Halbkreis
        S(43)
        for r,(ra,z) in enumerate(((1.95,.3),(2.2,.6),(2.45,.9))[:2 if st==2 else 3]):
            for i in range(9):
                a=cam+pi+(i-4)*.52
                if st>2 and i in(0,8) and r==2:continue
                stamm((ra*cos(a-.25),ra*sin(a-.25),z),(ra*cos(a+.25),ra*sin(a+.25),z),.13);[stamm((ra*cos(a+q),ra*sin(a+q),0),(ra*cos(a+q),ra*sin(a+q),z),.08,None,None,False) for q in(-.18,.18)]
    if st>2:# Palisade, Tor
        S(44)
        for i in range(52):
            a=cam+(i+.5)*2*pi/52;u=abs((a-cam+pi)%(2*pi)-pi)
            if u>1.55:pfahl(2.68*cos(a),2.68*sin(a),1.35+U(-.12,.12)+(.35 if i%6==0 else 0),.13)
            elif u>.42:pfahl(1.68*cos(a),1.68*sin(a),.55+U(-.05,.05),.1)
        e=leer(T(0,0,0,0,0,cam+pi/2)@T(0,-1.85,0));stosszaehne(e,.72,1.95,0,.16)
        for a in(cam+pi-.95,cam+pi+.95):q=leer(T(2.62*cos(a),2.62*sin(a),0,0,0,pi/4));stamm((0,0,0),(0,0,2.6),.08,q);fahne((0,-.12,2.55),.62,1.15,rot if a<cam+pi else tuerk,q)
    if st>3:# Pokal aus Gold
        S(46);[drehk([(q,z),(q*.93,z+.16)],fels_,10,.03) for q,z in((.62,.1),(.46,.26))];drehk([(.24,.42),(.1,.52),(.08,.72),(.2,.84),(.46,1.05),(.53,1.45),(.56,1.62),(.48,1.62),(.42,1.35),(.1,1.05)],gold,32,.01)
        for k_ in(-1,1):c=V((cos(pi/4),sin(pi/4),0))*k_;rohr([c*.48+V((0,0,1.5)),c*.85+V((0,0,1.55)),c*.82+V((0,0,1.15)),c*.42+V((0,0,1.05))],.05,gold,10)
        flamme((0,0,1.5),1.5);[fackel((2.05*cos(cam+q),2.05*sin(cam+q),0),1.2,None,.8) for q in(-.55,.55)];schaedel(T(2.0*cos(cam),2.0*sin(cam),2.0,-.05,0,cam+pi/2,.72),None,.8)
    return 6.0,1.05
@geb
def dojo(st):
    S(51);platz(2.4);cam=-pi/4;e=leer(T(rz=pi/4))
    # Zen-Kreis aus Steinen
    n_=Netz();n_.prisma(ngon(30,.62,0,0,-1.45),.05,.1);n_.ob(sand,.01,1,True,e);[torus(q,.018,weissf,e,T(0,-1.45,.1),40,6) for q in(.2,.36,.52)];
    for i,(s,z) in enumerate(((.17,.17),(.13,.37),(.09,.52))):kugel((0.05*(i%2),-1.45,z),s,fels_,e,(1.25,1.1,.75),14)
    S(52)
    if st==1:
        n_=Netz();[n_.box((-.85+.19*i,.35,.16),(.18,1.5,.08),None,grau(.15),.01) for i in range(10)];n_.ob(spitze,.012,1,True,e);[stamm((x,y,0),(x,y,1.35),.08,e) for x in(-.9,.9) for y in(-.4,1.05)];o=Netz();o.box((0,.32,1.45),(2.3,1.9,.07),T(.08,0,0));o.ob(stroh_,.03,2,True,e);trommel((1.5,-.7,.05),.26,.45,e)
    def dachk(z,w,h,par):# geschwungenes Dach
        v=[];n=4;m=8;k=16
        for j in range(m+1):
            t=j/m;r=w*(1-t)**1.35+.12*(1-t)+.1*t;zz=z+h*(t**.8)
            for i in range(k):
                a=i*2*pi/k;ec=abs(cos(2*a));q=max(abs(cos(a)),abs(sin(a)));f=1/q;v.append((r*cos(a)*f,r*sin(a)*f,zz+.28*(1-t)**3*(1-ec)**2))
        o=Netz().add(v,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(m) for i in range(k)]+[tuple(range(k-1,-1,-1)),tuple(m*k+i for i in range(k))]).ob(rot,.0,1,False,par)
        for x in(-1,1):
            for y in(-1,1):rohr([(x*w*1.05,y*w*1.05,z+.24),(x*w*.62,y*w*.62,z+.12+h*.3),(x*w*.12,y*w*.12,z+h*.93)],.05,ocker,8,par);rohr([(x*w*1.0,y*w*1.0,z+.26),(x*w*1.18,y*w*1.18,z+.36),(x*w*1.2,y*w*1.2,z+.62)],lambda t:.06*(1-t)+.01,knochen,8,par)
        P=[(x*w*1.1,y*w*1.1) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))]
        for a,b in zip(P,P[1:]+P[:1]):rohr([(*a,z+.27),((a[0]+b[0])/2,(a[1]+b[1])/2,z-.03),(*b,z+.27)],.045,ocker,8,par)
    if st>1:
        S(53);f=leer(T(0,.45,0),e);Netz().box((0,0,.2),(2.5,2.3,.3)).ob(fels_,.05,2,True,f);blockhaus(f,0,0,1.75,1.55,1.15,.1,True,.35);dachk(1.5,1.35,1.0,f);n_=Netz();[n_.box((0,-1.25-.2*i,.2-.1*i),(.9,.22,.13)) for i in range(2)];n_.ob(fels_,.03,2,True,f)
        if st==2:kugel((0,0,2.55),.13,ocker,f)
    if st>2:S(54);f=leer(T(0,.45,0),e);blockhaus(f,0,0,1.0,.95,.62,.09,False,2.15);[Netz().box((x,y,2.5),(.3 if y else .1,.1 if y else .3,.3)).ob(licht,.02,1,True,f) for x,y in((0,-.56),(.6,0),(-.6,0))];dachk(2.82,.85,.8,f);kugel((0,0,3.68),.13,ocker,f)
    if st>2:# Gong
        q=leer(T(1.65,-.95,0,0,0,-.25),e);[stamm((x,0,0),(x,0,1.35),.08,q) for x in(-.5,.5)];stamm((-.7,0,1.35),(.7,0,1.35),.08,q);drehk([(.36,-.03),(.38,0),(.36,.03)],gold,30,.01,q,T(0,0,.82,pi/2,0,0));kugel((0,-.02,.82),.11,goldd,q,(1,.5,1));[rohr([(x,0,1.3),(x,0,1.1)],.015,seil,5,q,None,1) for x in(-.2,.2)]
    if st>3:# Tor und Laternen, zweites Zeichen auf dem Dach
        S(56);q=leer(T(0,-2.15,0),e);[drehk([(.12,0),(.1,1.75)],rot,14,.01,q,T(x,0,0)) for x in(-.8,.8)];[drehk([(.16,0),(.15,.18)],fels_,14,.02,q,T(x,0,0)) for x in(-.8,.8)];rohr([(-1.2,0,1.98),(-.6,0,1.84),(.6,0,1.84),(1.2,0,1.98)],.11,rot,10,q);rohr([(-1.25,0,2.12),(-.6,0,1.96),(.6,0,1.96),(1.25,0,2.12)],.075,tief,10,q);stamm((-.95,0,1.5),(.95,0,1.5),.07,q,rot,False)
        for x in(-1.15,1.15):rohr([(x,0,1.9),(x,0,1.6)],.012,tief,5,q,None,1);kugel((x,0,1.43),.17,leucht('#ff4a20',1.5,'#ffb040'),q,(1,1,1.15));[drehk([(.09,z),(.09,z+.05)],ocker,12,.01,q,T(x,0,0)) for z in(1.22,1.6)]
        f=leer(T(0,.45,0),e);rohr([(0,0,3.6),(0,0,4.0)],.04,ocker,8,f,None,1);M=T(0,-.0,4.35,pi/2,0,0);torus(.42,.06,gold,f,M,48,10);drehk([(.39,-.03),(.39,.03)],weissf,40,0,f,M)
        P=[(.39*sin(t),.39*cos(t)) for t in np.linspace(0,pi,20)]+[(.195*sin(t)*-1*1,-.195-.195*cos(t)*1) for t in np.linspace(0,pi,12)][1:]+[(.195*sin(t),.195-.195*cos(t)) for t in np.linspace(0,pi,12)][1:-1]
        platte2d(P,.09,tief,0,f,T(0,0,4.35));kugel((0,-.0,4.545),.06,weissf,f,(1,.9,1));kugel((0,0,4.155),.06,tief,f,(1,.9,1))
    return 5.7,1.75
@geb
def schatz(st):
    S(61);platz(2.45);e=leer(T(rz=pi/4))
    S(62);h=[1.1,1.6,2.0,2.1][st-1];L=[(-1.0,.55,1.1,h),(1.0,.6,1.15,h*.95),(0,1.05,1.6,h*1.2),(-1.45,-.1,.75,h*.6),(1.5,-.05,.8,h*.55),(-.45,.85,1.0,h*1.3),(.6,1.2,1.0,h*1.05)];fels(L,None,e)
    platte2d([(-.62,0),(-.7,.6),(-.45,1.02),(0,1.15),(.45,1.02),(.7,.6),(.62,0)],1.0,tief,.02,e,T(0,.35,.03,0,0,0,(1,1,min(1,h/1.35))))
    S(63);muenzen(0,-.55,.08,[.5,.75,.85,.9][st-1],[.25,.42,.5,.55][st-1],[60,130,190,230][st-1],e)
    if st==1:fackel((-1.1,-.9,0),1.0,e);fackel((1.1,-.9,0),1.0,e)
    if st>1:
        S(64);[stamm((k*.8,-.2,0),(k*.8,-.2,1.5),.13,e) for k in(-1,1)];stamm((-1.1,-.22,1.5),(1.1,-.22,1.5),.14,e);[wickel((k*.8,-.2,1.2),.15,e) for k in(-1,1)];fackel((-1.35,-1.0,0),1.1,e,.8);fackel((1.35,-1.0,0),1.1,e,.8)
        for i,(x,y,m) in enumerate(((-.5,-1.15,kristr),(.55,-1.1,blau),(.1,-1.35,viol))):kristall((x,y,.1),.1,.32,m,e,(.3,.2*i,0),6,.4)
    if st>2:
        S(65);schaedel(T(0,-.42,1.75,-.05,0,0,.8),e,.85);k=leer(T(-1.5,-1.3,0,0,0,.4),e);kiste(k,.8);k=leer(T(1.65,-1.35,0,0,0,-.4),e);kiste(k,.65)
        for i,(x,y,z,h_) in enumerate(((-1.5,.2,1.0,.6),(1.5,.3,1.0,.7),(-1.1,.9,2.0,.5))):kristall((x,y,z),.14,h_,(viol,blau,viol)[i],e,(U(-.3,.3),U(-.3,.3),0),6,.45)
    if st>3:# große Truhe auf dem Fels
        S(67);k=leer(T(0,.8,2.55,0,0,0),e);kiste(k,1.75);torus(1.35,.03,gold,e,T(0,.8,2.7,.12,0,0),60,8);[kristall((1.35*cos(a),.8+1.35*sin(a),2.6+.12*sin(a)),.1,.34,(kristr,blau,viol)[i%3],e,(0,0,0),6,.5) for i,a in enumerate(np.linspace(0,2*pi,9)[:-1])]
    return 5.5,1.45
def kiste(k,s):
    e=leer(T(s=s),k);Netz().box((0,0,.28),(1.0,.62,.5)).ob(roh,.03,2,True,e);[Netz().box((x,0,.28),(.09,.68,.56)).ob(gold,.015,2,True,e) for x in(-.44,0,.44)];Netz().box((0,0,.52),(1.06,.68,.07)).ob(gold,.015,2,True,e)
    d=leer(T(0,.32,.56,-.95,0,0),e);n=10;P=[(.31*cos(i*pi/n),.31*sin(i*pi/n)) for i in range(n+1)];v=[(x,-.31+y,z) for x in(-.5,.5) for y,z in P];Netz().add(v,[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2)),(0,n,2*n+1,n+1)]+[(i,i+1,n+2+i,n+1+i) for i in range(n)]).ob(roh,.02,2,True,d)
    [rohr([(x,-.31+.335*cos(t),.335*sin(t)) for t in np.linspace(0,pi,9)],.045,gold,6,d,None,1) for x in(-.44,0,.44)];muenzen(0,0,.5,.4,.22,60,e);kristall((.2,-.05,.66),.09,.25,kristr,e,(.2,.2,0));kristall((-.2,.02,.66),.08,.24,blau,e,(-.2,.1,0));Netz().box((0,-.35,.46),(.16,.06,.2)).ob(goldd,.02,2,True,e)
def kuerbis(x,y,s,par=None,m=None):
    for i in range(8):a=i*2*pi/8;ton(kugel((x+.13*s*cos(a),y+.13*s*sin(a),.17*s+.03),.17*s,m or ocker,par,(1,1,1.05),12),1+.1*(i%2))
    rohr([(x,y,.3*s),(x+.03*s,y,.42*s),(x+.09*s,y,.46*s)],.03*s,gruen,6,par)
@geb
def farm(st):
    S(71);platz(2.6)
    # Beete
    def beet(x,y,l,art,k):
        S(700+k);Netz().box((x,y,.1),(l,.34,.14),None,(.8,.75,.7),.02).ob(erde,.05)
        for i in range(int(l/.24)):
            px=x-l/2+.14+i*.24
            if art=='mais':rohr([(px,y,.1),(px+U(-.03,.03),y,.75)],.02,gruen,5,None,None,1);[rohr([(px,y,.3+.15*j),(px+.16*(-1)**j,y+U(-.05,.05),.45+.15*j),(px+.24*(-1)**j,y,.35+.15*j)],lambda t:.03*(1-t)+.005,gruen,5,None,None,3,True,.4) for j in range(3)];kugel((px+.05,y-.04,.55),.06,ocker,None,(.8,.8,1.8),10)
            elif art=='kohl':ton(kugel((px,y,.22),.12,gruen,None,(1,1,.8),10),U(1,1.5));[kugel((px+.09*cos(a),y+.09*sin(a),.19),.07,gruen,None,(1,1,.6),8) for a in(0,1.57,3.14,4.7)]
            else:drehk([(.02,-.02),(.055,.12),(.03,.18)],ocker,8,0,None,T(px,y,.1));[rohr([(px,y,.26),(px+.07*cos(a),y+.07*sin(a),.45)],lambda t:.022*(1-t)+.004,gruen,5,None,None,1) for a in(0,2,4)]
    beet(.75,-1.55,1.8,'moehre',1);beet(.75,-1.05,1.8,'kohl',2)
    if st<3:beet(.9,-.5,1.7,'mais',3)
    S(72);zaun([(-.35,-1.95),(.6,-2.05),(1.9,-1.75),(2.3,-.9),(2.35,0)])
    if st==1:zelt_(-1.0,.7,.95,1.7,.7);kuerbis(-1.3,-.9,1)
    if st>1:S(73);blockhaus(None,-1.0,.75,1.65,1.45,1.0);satteldach(None,-1.0,.75,1.05,1.65,1.45,.85,None,False);[kuerbis(x,y,s) for x,y,s in((-1.6,-.75,1.1),(-1.1,-1.15,.8),(-1.9,-1.2,.7))];S(74);[drehk([(.3,-.35),(.3,.35)],stroh_,18,.03,None,T(x,y,z,pi/2,0,.4)) for x,y,z in((1.7,1.35,.33),(1.15,1.6,.33),(1.45,1.45,.82))]
    if st>2:# Windmühle
        S(75);q=leer(T(1.2,.35,0,0,0,pi/4));drehk([(.62,0),(.5,1.3),(.42,2.3)],tief,14,0,q);[stamm((.64*cos(a),.64*sin(a),0),(.43*cos(a),.43*sin(a),2.35),.085,q,None,False) for a in[i*2*pi/20 for i in range(20)]];[torus(r_,.035,seil,q,T(0,0,z),30,6) for r_,z in((.72,.45),(.58,1.4),(.5,2.2))];stroh(q,0,0,2.25,.75,.85,4);f=leer(T(0,-.72,2.35,0,.35,0),q);stamm((0,.5,0),(0,-.1,0),.08,f);kugel((0,-.12,0),.11,knochen,f)
        for i in range(4):h=leer(T(0,-.08,0,0,i*pi/2,0),f);stamm((0,0,0),(0,0,1.25),.045,h,None,False);platte2d([(.03,.25),(.42,.32),(.36,1.2),(.03,1.15)],.03,(weissf,rot)[i%2],.01,h);[rohr([(0,-.02,z),(.4,-.02,z+.04)],.018,roh,5,h,None,1) for z in(.4,.75,1.1)]
        topf(-.1,-.25,1.1);topf(.2,-.05,.8,tuerk)
    if st>3:# Riesenapfel als Zeichen, Vogelscheuche
        S(77);a=leer(T(-1.0,.75,2.1,0,.1,0));drehk([(.02,.06),(.22,0),(.46,.18),(.55,.48),(.5,.78),(.3,.95),(.12,.92),(.02,.84)],rot,28,0,a);rohr([(0,0,.85),(.04,0,1.08),(.12,0,1.22)],.04,roh,8,a);platte2d([(.08,1.08),(.3,1.3),(.62,1.25),(.45,1.05),(.25,1.0)],.05,gruen,.02,a);torus(.62,.045,gold,a,T(0,0,.03),40,8)
        p=leer(T(1.75,-1.35,0,0,0,pi/4));stamm((0,0,0),(0,0,1.2),.05,p);stamm((-.5,0,.9),(.5,0,.9),.045,p);drehk([(.24,.45),(.15,.98)],tuerk,10,.01,p);kugel((0,0,1.18),.17,ocker,p);stroh(p,0,0,1.25,.32,.32,3);[kugel((k*.06,-.15,1.2),.025,tief,p) for k in(-1,1)];fackel((-.2,-1.5,0),.95)
    return 5.5,1.35
@geb
def brunnen(st):
    S(81);platz(2.35);e=leer(T(rz=pi/4));R=1.45
    n=22
    for i in range(n):a=i*2*pi/n;s=U(.85,1.15);ton(Netz().box((0,0,0),(.42*s,.36,.44*s),T(R*cos(a),R*sin(a),.2,U(-.1,.1),U(-.1,.1),a+pi/2),(1,1,1),.05,.85).ob(fels_,.07,2,True,e),U(.85,1.15))
    drehk([(R-.05,.1),(R-.05,.3)],wasser,48,0,e);[torus(q,.02,weissf,e,T(0,-.35,.31),50,6) for q in(.35,.62)]
    if st==1:busch(-1.75,.5,.4,None,e);topf(1.75,-.5,1.2,None,.05,e);fels([(0,.35,.6,.75),(.3,.55,.5,.55)],None,e)
    if st>1:# Quellfels mit Wasserfall
        S(82);h=[0,1.7,2.0,2.2][st-1];fels([(0,.75,1.15,h),(-.65,.7,.85,h*.72),(.7,.75,.85,h*.66),(-1.05,.35,.6,h*.38),(1.1,.4,.6,h*.42),(0,.35,.7,h*.55)],None,e);v=[];N1=14
        for j in range(N1+1):
            t=j/N1;z=h*1.0*(1-t)+.3*t;y=.38-.62*t**.5-.0
            for i in range(9):u=i/8-.5;v.append((u*(.5+.35*t),y-.12*cos(u*3),z+.02*sin(i*3)))
        o=Netz().add(v,[(j*9+i,(j+1)*9+i,(j+1)*9+i+1,j*9+i+1) for j in range(N1) for i in range(8)]).ob(wasser,0,1,True,e);o.modifiers.new('s','SOLIDIFY').thickness=.06
        for i in range(5):u=(i-2)*.13;rohr([(u*.8,.22,h*.97),(u*1.1,-.12,h*.5),(u*1.5,-.33,.33)],.016,weissf,5,e)
        kugeln([(U(-.5,.5),-.4+U(-.14,.14),.34,U(.05,.11)) for _ in range(22)],.06,weissf,e)
    if st>2:
        S(83);[busch(x,y,s,None,e) for x,y,s in((-1.35,1.1,.5),(1.4,1.05,.45),(-1.9,-.2,.3))];BL_=[mat(c,0,.6,var=0) for c in('#ff5f9a','#ffd84a')];[kugeln([(x+U(-.35,.35),y+U(-.3,.3),z+U(0,.25),.05) for _ in range(9)],.05,BL_[i%2],e) for i,(x,y,z) in enumerate(((-1.35,.85,.5),(1.4,.8,.5),(-1.9,-.35,.25),(1.75,-.7,.1)))]
        for k in(-1,1):stamm((k*1.65,-.75,0),(k*1.65,-.75,1.25),.08,e);torus(.13,.03,gold,e,T(k*1.65,-.75,1.18),20,6);kugel((k*1.65,-.75,1.42),.15,blau,e)
        topf(1.95,.1,1.2,None,.05,e)
    if st>=2:
        s=[0,.55,.8,1.35][st-1];z=[0,1.95,2.35,2.75][st-1];herz(e,T(0,.6,z,0,0,0,s))
        if st>3:torus(.95,.035,gold,e,T(0,.6,z+.1,.18,.1,0),60,8);[rohr([(k*.35,.7,2.0),(k*.95,.65,2.3),(k*1.15,.55,3.0),(k*.85,.5,3.6)],lambda t:.13*(1-t)**.7+.012,knochen,12,e) for k in(-1,1)];[kristall((1.5*cos(a),1.5*sin(a),.42),.1,.38,blau,e) for a in(-2.6,-.55)]
    return 5.1,1.3
def herz(par,M):
    e=leer(M,par);v=[];K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];k=len(K);v=[(x,0,z) for x,z in K]+[(x*.55,-.24,z*.6+.03) for x,z in K]+[(x*.55,.24,z*.6+.03) for x,z in K];F=[tuple(range(k,2*k)),tuple(range(3*k-1,2*k-1,-1))]
    for i in range(k):j=(i+1)%k;F+=[(i,j,k+j,k+i),(j,i,2*k+i,2*k+j)]
    Netz().add(v,F).ob(mat('#ff1238',.1,.18,0,5,.6,'#ff9aa8',0,var=0,coat=1,emi='#ff0a2a',es=.7),.012,1,False,e);[Netz().box((0,y,.03),d).ob(weissf,.02,2,True,e) for y in(-.24,) for d in((.34,.08,.11),(.11,.08,.34))]
def muenze(par,M,m=None,z_=None):
    e=leer(M,par);drehk([(.9,-.1),(.95,-.07),(.95,.07),(.9,.1)],m or fels_,32,.02,e,T(rx=pi/2));torus(.76,.045,z_ or ocker,e,T(0,-.1,0,pi/2,0,0),48,8);q=z_ or ocker;rohr([(.06+.36*cos(t),-.12,.36*sin(t)) for t in np.linspace(.85,2*pi-.85,14)],.06,q,8,e,None,2);[Netz().box((-.17,-.12,z),(.52,.08,.085)).ob(q,.02,2,True,e) for z in(.09,-.09)]
@geb
def bank(st):
    S(91);platz(2.45);e=leer(T(rz=pi/4))
    if st==1:muenze(e,T(-.2,.4,1.0,-.08,0,.1,1.05));[Netz().box((x,.4,.12),(.4,.5,.25)).ob(fels_,.05,2,True,e) for x in(-.75,.4)];topf(1.2,-.4,1.3,None,.05,e);topf(.85,-.75,.9,tuerk,.05,e);fackel((-1.5,-.4,0),1.0,e)
    if st>1:
        S(92);[Netz().box((x,y,.2),(.7,.66,.42),T(rz=0),(1,1,1),.03).ob(fels_,.06,2,True,e) for x in(-1.05,-.35,.35,1.05) for y in(-.35,.35,1.05)];blockhaus(e,0,.35,1.9,1.45,1.15,.115,False,.4);satteldach(e,0,.35,1.6,1.9,1.45,.8,None,st>2)
        muenze(e,T(0,-.52,.98,0,0,0,.62));[stamm((k*.72,-.55,0),(k*.72,-.55,1.62),.12,e) for k in(-1,1)];[wickel((k*.72,-.55,1.3),.14,e) for k in(-1,1)];fackel((-1.6,-.9,0),1.05,e);fackel((1.6,-.9,0),1.05,e)
    if st>2:# Waage, gestapelte Steinmünzen
        S(93);q=leer(T(1.75,.2,0),e);stamm((0,0,0),(0,0,1.75),.07,q);rohr([(-.55,0,1.6),(0,0,1.78),(.55,0,1.66)],.04,ocker,8,q)
        for k,z in((-1,.95),(1,1.02)):[rohr([(k*.55,0,1.62),(k*.55+dx,dy,z)],.01,seil,4,q,None,1) for dx,dy in((.2,0),(-.1,.17),(-.1,-.17))];drehk([(.05,-.08),(.24,0),(.22,.02)],gold,18,0,q,T(k*.55,0,z));muenzen(k*.55,0,z+.02,.14,.1,14,q)
        for i in range(4):drehk([(.36,0),(.38,.05),(.36,.1)],(fels_,ocker)[i%2],22,.02,e,T(-1.75+.03*(i%2),.35,.08+.11*i))
        for i in range(2):drehk([(.32,0),(.34,.05),(.32,.1)],fels_,22,.02,e,T(-1.45,-.25,.08+.11*i))
    if st>3:
        S(94);muenze(e,T(0,.35,3.35,0,0,0,1.15),gold,goldd);[rohr([(k*.35,.35,2.35),(k*1.0,.35,2.55),(k*1.35,.3,3.2),(k*1.1,.25,3.9)],lambda t:.13*(1-t)**.7+.012,knochen,12,e) for k in(-1,1)];[torus(.15,.045,gold,e,T(k*.72,-.55,1.62),20,8) for k in(-1,1)];lampen([(-1.15,-.62),(1.15,-.62)],1.66,licht,.055,.24,False,e);muenzen(.0,-1.35,.08,.42,.22,60,e)
    return 5.4,1.65
@geb
def radio(st):
    S(101);platz(2.35);e=leer(T(rz=pi/4))
    trommel((-.65,-.85,.05),.5,.75,e);[rohr([(-.65+k*.1,-.95,.86),(-.65+k*.55,-1.1,1.15)],.03,spitze,6,e,None,1) for k in(-1,1)]
    def horn_(M,s,m=knochen):
        h=leer(M@T(s=s),e);rohr([(0,.95,-.5),(0,.62,-.42),(0,.25,-.18),(0,0,.12),(0,-.32,.3),(0,-.62,.36)],lambda t:.05+.33*t**2.2,m,20,h,None,8,False);torus(.375,.045,gold,h,T(0,-.62,.36,pi/2,0,0),32,8);drehk([(.33,0),(.001,.05)],tief,24,0,h,T(0,-.52,.35,-pi/2,0,0));[torus(q,.03,(rot,tuerk)[i%2],h,T(0,y,z,-.8,0,0),20,6) for i,(q,y,z) in enumerate(((.12,.27,-.19),(.17,.02,.1)))]
    if st==1:S(102);feuerstelle(.8,-.6,.85,e);horn_(T(.2,.8,.85),.9);[stamm((.2+k*.3,.8,0),(.2-k*.1,.8,.85),.06,e) for k in(-1,1)]
    if st>1:# Signalturm
        S(103);H=2.1;[stamm((x*.75,.35+y*.75,0),(x*.5,.35+y*.5,H),.1,e) for x in(-1,1) for y in(-1,1)];[stamm((x0*.7,.35+y0*.7,.35),(x1*.55,.35+y1*.55,1.6),.055,e) for (x0,y0),(x1,y1) in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,-1),(-1,-1)))];n_=Netz();[n_.box((-.68+.195*i,.35,H+.04),(.18,1.55,.08),None,grau(.2),.01) for i in range(8)];n_.ob(roh,.012,1,True,e)
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((-1,-1),(-1,1))):stamm((a[0]*.68,.35+a[1]*.68,H+.45),(b[0]*.68,.35+b[1]*.68,H+.45),.045,e)
        [stamm((x*.68,.35+y*.68,H),(x*.68,.35+y*.68,H+1.25),.06,e,None,False) for x in(-1,1) for y in(-1,1)];stroh(e,0,.35,H+1.15,1.12,.85,4);horn_(T(0,-.05,H+.62),.85);feuerstelle(1.25,-1.05,.75,e)
        [rohr([(.95,-.35+.0*z,z),(.95-.0,-.36,z)],.01,roh,4,e,None,1) for z in(.3,)]
    if st>2:
        S(104);[rohr([(0,.35,2.1+1.9),(0,.35,5.0)],.045,roh,8,e,None,1)];[rohr([(-w,.35,z),(0,.35,z+.07),(w,.35,z)],lambda t:.05,knochen,8,e) for w,z in((.55,4.25),(.42,4.5),(.28,4.75))];trommel((-1.65,-.35,.05),.36,.55,e,tuerk);trommel((.35,-1.5,.05),.3,.42,e,ocker)
        for i in range(3):[ton(kugel((1.25+.1*i+U(-.1,.1),-1.05+U(-.1,.1),1.45+i*.55),.16+.07*i,weissf,e,(1,1,.75),12),1) for _ in range(3)]
    if st>3:
        S(105);horn_(T(.72,.2,2.72,0,0,pi/2*.9),.7);kristall((0,.35,4.92),.18,.6,blau,e);[torus(q,.03,blauf,e,T(0,-.95-.22*i,2.98,pi/2,0,0),44,6) for i,q in enumerate((.42,.6,.78))];fahne((0,-.42,2.12),1.1,.75,rot,e);totem(1.75,.35,1.4,e,.1)
    return 5.9,1.95
@geb
def kino(st):
    S(111);platz(2.55);e=leer(T(rz=pi/4))
    # Leinwand aus Haut mit Höhlenmalerei
    b,h=[(1.15,1.4),(1.35,1.55),(1.45,1.65),(1.55,1.75)][st-1]
    for k in(-1,1):stamm((k*b*1.05,.95,0),(k*b*1.05,.95,h+.95),.12,e);wickel((k*b*1.05,.95,h+.55),.14,e)
    [stamm((-b*1.25,.95,z),(b*1.25,.95,z),.1,e) for z in(.5,h+.75)]
    P=[(-b*.93,.66),(-b*.5,.72),(0,.66),(b*.5,.72),(b*.93,.66),(b*.88,.6+h*.5),(b*.93,h+.6),(b*.4,h+.54),(0,h+.6),(-b*.5,h+.54),(-b*.93,h+.6),(-b*.88,.6+h*.5)];lw=mat('#ffe2a8',0,.8,.2,4,0,None,.3,'#7a4a10',.12,emi='#ffb84a',es=.38);platte2d(P,.05,lw,.01,e,T(0,.93,0));[rohr([(k*b*.92,.9,z),(k*b*1.05,.9,z+.05)],.018,seil,5,e,None,1) for k in(-1,1) for z in np.linspace(.75,h+.5,6)]
    def fig(x,z,s,art,m):
        q=leer(T(x,.89,z,0,0,0,s),e);R_=lambda P_,w=.035:rohr([(a,0,c) for a,c in P_],w,m,6,q,None,3)
        if art==0:R_([(-.35,.2),(-.1,.27),(.2,.25),(.38,.33)],.09);[R_([(a,.2),(a+d,0)],.03) for a,d in((-.3,-.05),(-.2,.05),(.15,-.04),(.25,.06))];kugel((.45,0,.36),.08,m,q,(1.2,.5,.8),10);R_([(.44,.42),(.4,.6),(.52,.66)],.02);R_([(.48,.42),(.58,.58),(.7,.58)],.02)
        else:R_([(0,.42),(0,.2)],.045);kugel((0,0,.5),.07,m,q,(1,.5,1),10);R_([(0,.2),(-.1,0)],.03);R_([(0,.2),(.12,.02)],.03);R_([(0,.36),(.2,.42)],.025);R_([(0,.36),(-.15,.28)],.025);R_([(.2,.12),(.2,.62)],.014)
    fig(-b*.38,.95,1.35,0,rot);fig(b*.5,.95,1.1,1,tief);fig(b*.15,1.0,1.0,1,tief)
    if st>1:fig(b*.35,.55+h*.62,.8,0,ocker);kugel((-b*.55,.89,.4+h*.95),.14,rot,e,(1,.4,1));[rohr([(-b*.55+.19*cos(a),.89,.4+h*.95+.19*sin(a)),(-b*.55+.3*cos(a),.89,.4+h*.95+.3*sin(a))],.018,rot,5,e,None,1) for a in np.arange(0,6.2,.785)]
    S(112);feuerstelle(0,-.05,.6,e,30)
    for i in range([1,2,3,3][st-1]):stamm((-1.05-.0*i,-.85-.5*i,.2),(1.05,-.85-.5*i,.2),.15,e);[Netz().box((x,-.85-.5*i,.08),(.16,.3,.16)).ob(roh,.02,1,True,e) for x in(-.75,.75)]
    if st>1:[fackel((k*1.65,-.2,0),1.15,e,.8) for k in(-1,1)]
    if st>2:# Dach über der Leinwand, Töpfe mit Knabberzeug
        S(113);satteldach(e,0,.98,h+.95,b*2.3,.55,.5,None,True);topf(1.6,-1.15,1.25,rot,.05,e);kugeln([(1.6+U(-.14,.14),-1.15+U(-.14,.14),.58+U(0,.1),.06) for _ in range(16)],.06,weissf,e);topf(-1.6,-1.2,1.0,tuerk,.05,e);trommel((-1.75,-.75,.05),.28,.4,e)
    if st>3:# Holzrad als Filmrolle, Lichterkette
        S(114);r_=leer(T(0,.95,h+2.0,pi/2,0,0),e);drehk([(.72,-.09),(.75,0),(.72,.09)],roh,36,.02,r_);torus(.72,.06,gold,r_,T(0,0,.09),50,8);[drehk([(.17,-.12),(.17,.12)],tief,18,0,r_,T(.4*cos(a),.4*sin(a),0)) for a in np.arange(0,6.2,2*pi/5)];[torus(.18,.03,ocker,r_,T(.4*cos(a),.4*sin(a),.1),20,6) for a in np.arange(0,6.2,2*pi/5)];kugel((0,0,.1),.1,gold,r_);lampen([(-b*1.25,.78),(b*1.25,.78)],h+.72,licht,.065,.25,False,e);fahne((-b*1.32,.85,h+.6),.4,1.0,rot,e);fahne((b*1.32,.85,h+.6),.4,1.0,rot,e)
    return 5.8,1.7
@geb
def festung(st):
    import fest_e;fest_e.bau(st);return 6.4,1.6
def hut(M,par=None,s=1):# Wahrzeichen der Akademie: Hut mit Quaste (bleibt in jedem Zeitalter)
    e=leer(M,par);drehk([(.2*s,0),(.23*s,.15*s),(.17*s,.2*s)],leder,14,.01,e)
    Netz().box((0,0,.23*s),(.66*s,.66*s,.055*s),T(rz=pi/4)).ob(fels_,.015,1,True,e)
    rohr([(0,0,.27*s),(.2*s,-.2*s,.28*s),(.3*s,-.3*s,.2*s),(.31*s,-.31*s,.02*s)],.02*s,seil,6,e,None,4,True)
    drehk([(.0,0),(.055*s,.04*s),(.03*s,.15*s)],rot,8,0,e,T(.31*s,-.31*s,-.12*s))
@geb
def akad(st):# Akademie (v109): Lehrplatz der Ältesten. 1 = Unterstand mit Lehrtafel, 2 = Lehrhaus, 3 = Tafeln und Schriftrollen, 4 = hoher Lehrpfahl mit dem Hut
    S(141);platz(2.4)
    sitz=lambda x,y,a,l=.62:stamm((x-l/2*cos(a),y-l/2*sin(a),.15),(x+l/2*cos(a),y+l/2*sin(a),.15),.15)
    if st==1:
        S(142);zelt_(-.6,.6,1.1,1.95,pi/4*.6);tafel(1.15,-.35,1.0,pi/4);[sitz(x,y,a) for x,y,a in((.1,-1.5,.2),(.95,-1.75,.0),(1.75,-1.45,-.5))]
        pfahl(-1.6,-1.2,1.25,.1);hut(T(-1.6,-1.2,1.27,0,0,.3),None,.8)
    else:
        S(143);blockhaus(None,-.4,.5,2.5,1.9,1.3);satteldach(None,-.4,.5,1.35,2.5,1.9,1.0)
        S(144);tafel(1.5,-.5,1.1,pi/4);[sitz(x,y,a) for x,y,a in((-.2,-1.55,.25),(.6,-1.85,.1),(1.45,-1.8,-.15),(2.05,-1.3,-.7))]
        if st<4:pfahl(-1.75,-1.15,1.5,.11);hut(T(-1.75,-1.15,1.52,0,0,.3),None,.9)
    if st>2:
        S(145);tafel(-1.55,-1.75,.8,.5);totem(1.95,.75,1.7,None,pi/4);topf(1.0,.45,1.0)
        for i,(x,y,a) in enumerate(((.55,-.55,.3),(.7,-.75,.9),(.45,-.9,-.2))):drehk([(.06,-.2),(.06,.2)],(weissf,leder,weissf)[i],10,.01,None,T(x,y,.1,pi/2,0,a))
    if st>3:
        S(146);drehk([(.2,0),(.15,3.6)],roh,10,.02,None,T(-1.7,-1.1));wickel((-1.7,-1.1,1.2),.19);wickel((-1.7,-1.1,2.6),.17);hut(T(-1.7,-1.1,3.6,0,0,.3),None,1.7);kristall((-1.7,-1.1,4.2),.09,.34,blau)
        feuerstelle(.9,-1.05,.7);fackel((2.2,.0,0),1.0);fackel((-.9,-2.0,0),1.0)
    return 5.3,1.45
@geb
def bauplatz(st):
    S(131);platz(2.3);e=leer(T(rz=pi/4))
    Q=[(-1.5,-1.3),(1.5,-1.3),(1.5,1.3),(-1.5,1.3)];[pfahl(x,y,.62,.07,e) for x,y in Q];[rohr([(*a,.5),((a[0]+b[0])/2,(a[1]+b[1])/2,.36),(*b,.5)],.022,seil,6,e) for a,b in zip(Q,Q[1:]+Q[:1])]
    for i,(x,z) in enumerate(((-.3,.16),(0,.16),(.3,.16),(-.15,.42),(.15,.42))):stamm((x-.75,-.35,z),(x-.75,.95,z),.15,e)
    [stamm((k*.55+.75,.75,0),(.75,.6,1.9),.075,e) for k in(-1,1)];stamm((.75,1.3,0),(.75,.55,1.95),.075,e);rohr([(.75,.6,1.85),(.75,.6,1.05)],.02,seil,5,e,None,1);Netz().box((.75,.6,.82),(.5,.42,.42)).ob(fels_,.06,2,True,e)
    for i,(x,y,z) in enumerate(((.55,-.6,.17),(.98,-.55,.17),(.76,-.58,.48))):Netz().box((0,0,0),(.4,.36,.3),T(x,y,z,0,0,i*.3)).ob(fels_,.05,2,True,e)
    stamm((-.1,-.95,0),(-.1,-.95,.85),.05,e);platte2d([(-.42,.0),(-.38,.42),(.4,.45),(.36,.02)],.07,spitze,.02,e,T(-.1,-1.02,.62,0,.04,0));q=leer(T(-.1,-1.08,.83,0,.75,0,.62),e);rohr([(0,0,-.28),(0,0,.2)],.035,roh,6,q,None,1);Netz().box((0,0,.2),(.26,.08,.14)).ob(stein2,.02,2,True,q)
    return 0,0
def setze(f,st,M=None):
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();r=f(st);kit._st.ob(fels_,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
    return r
RI=(10,-10,8.165)
if __name__=='__main__':
    import time;t0_=time.time();nm=sys.argv[1];st=int(sys.argv[2]);PR=int(sys.argv[3]) if len(sys.argv)>3 else 16;W=int(sys.argv[4]) if len(sys.argv)>4 else 400;tr='t' in sys.argv[5:]
    if nm=='punkte':# Feuerstellen aller Gebäude in Bildschirm-Koordinaten des Dorfs (1 Baueinheit = 28.76 px)
        import json;out={}
        for n in G:
            for q in(1,2,3,4):
                bpy.ops.object.select_all(action='SELECT') if 0 else [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];kit.FEUER.clear();setze(G[n],q);bpy.context.view_layer.update();L=[]
                for p,s_,par in kit.FEUER:
                    v=(par.matrix_world if par else Matrix.Identity(4))@V(p);L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),round(s_,2)])
                out[f'{n}_{q}']=L
        json.dump(out,open('feuer.json','w'));print(sum(map(len,out.values())),'Feuer');sys.exit()
    if nm!='dorf':
        kw={}
        if nm.startswith('fest_'):
            import fest;kw=fest.E[nm[5:]]();kit._st.ob(sockel,.02);kw={k:v for k,v in kw.items() if k not in('ziel','breite')}
        else:setze(G[nm],st)
        if tr:o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde,0);o.is_shadow_catcher=True
        else:wiese(9,2.6)
        gr=nm.startswith('fest');szene((0,0,2.75 if gr else 1.95),9.4 if gr else 7.7,W,W,PR,aus=f'w_{nm}_{st}.png',richt=RI,trans=tr,**kw)
    else:# Gelände ohne Gebäude: st 0 = alles, 1 = nur was vor den Gebäuden steht (freigestellt)
        D_=5.9;vorn=st==1;K=28.76
        nadel=mat('#1f7048',0,.8,.4,6,0,None,.5,'#04180c',.2);nadel2=mat('#2f8a3e',0,.8,.4,6,0,None,.5,'#04180c',.2)
        def tanne(x,y,s,m):
            stamm((x,y,0),(x,y,.6*s),.12*s,None,None,False)
            for l in range(4):q=1-l*.21;z=(.45+l*.52)*s;n_=11;v=[(0,0,z+1.1*s*q)]+[((.95*q if i%2 else .72*q)*s*cos(i*pi/n_),(.95*q if i%2 else .72*q)*s*sin(i*pi/n_),z-(.12*s if i%2 else 0)) for i in range(2*n_)];ton(Netz().add(v,[(0,1+i,1+(i+1)%(2*n_)) for i in range(2*n_)]).ob(m,0,1,False,None,T(x,y,0,0,0,l)),.75+.17*l)
        L=2.08*D_
        # Bäume: Waldrand rundum, zur Kamera hin lockerer; auf den drei freien Plätzen kleine Haine
        S(210);B_=[]
        for _ in range(4000):
            u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2 # u rechts, v nach unten
            a=max(abs(x),abs(y));fr=max(x,-y)>L
            if a<L+1.1 or min(abs(x),abs(y))<1.25 and a<L+7:continue
            if fr and a<L+2.2 and U(0,1)<.6:continue
            if any((x-p)**2+(y-q)**2<(1.35 if not fr else 2.1)**2 for p,q,_s in B_):continue
            B_.append((x,y,U(.95,1.6)))
            if len(B_)>300:break
        print(len(B_),'Bäume')
        for i,(x,y,s) in enumerate(B_):
            f=max(x,-y)>L
            if f or not vorn:tanne(x,y,s*(.85 if f else 1),nadel if i%3 else nadel2)
            else:pass
        for (i,j) in((2,3),(3,3)):
            S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_;[tanne(x+dx+U(-.3,.3),y+dy+U(-.3,.3),U(.75,1.2),nadel2 if k%2 else nadel) for k,(dx,dy) in enumerate(((-1.5,1.4),(.2,1.5),(1.5,.9),(-1.2,-.4),(.9,-.8)))];busch(x-.2,y-1.6,.55);fels([(x+1.7,y-1.7,.7,.55)])
        S(320);x,y=-.5*D_,-1.5*D_;drehk([(2.0,.02),(2.0,.05)],wasser,40,0,None,T(x,y));[Netz().box((0,0,0),(.42*s,.34,.3*s),T(x+2.05*cos(a),y+2.05*sin(a),.08,0,0,a+pi/2)).ob(fels_,.07) for a in np.arange(0,6.2,.24) for s in[U(.7,1.2)]];[rohr([(x+1.55*cos(a),y+1.55*sin(a),0),(x+1.6*cos(a)+U(-.1,.1),y+1.6*sin(a),U(.5,.9))],lambda t:.03*(1-t)+.01,gruen,5) for a in np.arange(1.2,3.4,.13)];tanne(x-1.9,y+2.3,1.0,nadel);busch(x+2.2,y+1.6,.5)
        S(220)
        for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
            fr=(ax==1 and s_>0)or(ax==0 and s_<0)
            if vorn and not fr:continue
            for t in np.arange(-L,L+.01,.31):
                if abs(t)<.8:continue
                pfahl(*((s_*L,t) if ax else (t,s_*L)),(.95 if fr else 1.25)+U(-.1,.12),.155)
            for z in(.35,.7):
                for a,b in((-L,-.8),(.8,L)):P=[(s_*(L+.16),t,z) if ax else (t,s_*(L+.16),z) for t in np.linspace(a,b,18)];rohr(P,.04,seil,7,None,None,1)
            for k in(-.95,.95):# Tor
                x,y=(s_*L,k) if ax else (k,s_*L);drehk([(.24,0),(.2,2.1)],roh,10,.02,None,T(x,y));wickel((x,y,1.6),.23);wickel((x,y,.5),.24);kugel((x,y,2.2),.2,knochen)
                if fr:flamme((x,y,2.3),.8)
        if not vorn:
            S(200);weg=mat('#b98d55',0,.95,.5,2,.1,None,.3,'#4a2c10',.2)
            for k in(-1,0,1):
                for q in(0,1):
                    e_=3.4*D_ if k==0 else 2.0*D_;P=[(k*D_+U(-.1,.1),t) if q else (t,k*D_+U(-.1,.1)) for t in np.linspace(-e_,e_,40)];n_=Netz()
                    for a,b in zip(P,P[1:]):w_=.45+U(-.06,.06);n_.add([(a[0]-w_*q,a[1]-w_*(1-q),.012+.004*q),(a[0]+w_*q,a[1]+w_*(1-q),.012+.004*q),(b[0]+w_*q,b[1]+w_*(1-q),.012+.004*q),(b[0]-w_*q,b[1]-w_*(1-q),.012+.004*q)],[(0,1,2,3) if q else (3,2,1,0)])
                    n_.ob(weg,0)
            wiese(30,.1,halme=30000)
        kit._st.ob(fels_,.02) if kit._st.n else 0
        szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus='gelaende_vorn.png' if vorn else 'gelaende.png',richt=RI,trans=vorn)
    print(nm,st,round(time.time()-t0_),'s')
