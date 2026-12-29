# Zeitalter 4, Neonstadt: Nachtblau, weiße Paneele, Glas, Neonkanten, Hologramme, fliegende Autos. python neon.py <name> <stufe 1-5> [Proben] [Breite] [t]
import sys;import maschine,koenig,wild;from maschine import *
import kit
_a=sys.argv;sys.argv=['x','d'];import fest;sys.argv=_a;fest._st=kit._st;holo=fest.holo;auto=fest.auto
weiss=mat('#dfe6f8',.2,.3,.04,8,.4,'#ffffff',.55,'#1a2240',.04,coat=.3);nacht=mat('#22306e',.45,.28,.05,6,.7,'#8fa8ff',.6,'#03040c',.08);violett=mat('#4a2a96',.4,.3,.05,6,.7,'#c0a0ff',.6,'#08020c',.08);petrol=mat('#0f6f86',.4,.3,.05,6,.7,'#90f0ff',.6,'#020a0c',.08);chrom=mat('#cfd8ee',1,.16,.03,6,.5,'#ffffff',.4,'#10142a',.03);fliese=mat('#3a4577',.3,.38,.06,5,.5,'#90a4e8',.6,'#04050e',.12);glasn=mat('#1a3f8c',.3,.06,0,5,0,None,0,var=0,coat=1,emi='#2a70ff',es=.12);schwarz=mat('#0c1026',.3,.3,0,5,.5,'#5a6ab0',.4,'#000000',.04)
gold=mat('#ffb52a',.75,.3,.08,5,.5,'#fff0b0',.35,'#7a3c00',.05,emi='#ff9a10',es=.16);goldd=mat('#e8982a',.75,.35,.1,6,.5,'#ffe09a',.35,'#5a2a00',emi='#ff8a10',es=.12);cyan=leucht('#12c4ff',2.1);pink=leucht('#ff1f9c',2.0);lila=leucht('#9a3cff',2.3);gruenn=leucht('#22ff8a',1.6);gelbn=leucht('#ffb51a',1.7);weissn=leucht('#eaf6ff',1.7);fugen=leucht('#1c62d8',.75)
hc_=holo('#28b4ff',1.7,.3);hp_=holo('#ff3cc0',1.7,.35);strahlm=holo('#28b4ff',.9,.06);strahlp=holo('#ff3cc0',.9,.07)
NC=[cyan,pink,lila,gelbn]
def hier(mod,f,**k):# Bauteil mit ausgetauschten Materialien eines älteren Zeitalters
    alt={n:getattr(mod,n) for n in k};[setattr(mod,n,v) for n,v in k.items()]
    try:return f()
    finally:[setattr(mod,n,v) for n,v in alt.items()]
def platz4(r=2.55,st=1,a=cyan,b=pink):# Sechseckfliesen mit leuchtenden Fugen
    P=ngon(6,r*1.04,pi/4);Netz().prisma(P,-.02,.13).ob(nacht,.04);leiste(ngon(6,r*1.02,pi/4),.03,.05,.09,a,.01);I=ngon(6,r*.8,pi/4);Netz().add([(x,y,.135) for x,y in I],[tuple(range(6))]).ob(fugen,0);n=Netz();q=.33
    for i in range(-9,10):
        for j in range(-9,10):
            x,y=q*1.732*(i+j/2),q*1.5*j;w=pi/4;x,y=x*cos(w)-y*sin(w),x*sin(w)+y*cos(w)
            if max(x*cos(pi/4+pi/6+k*pi/3)+y*sin(pi/4+pi/6+k*pi/3) for k in range(6))<r*.95*.866-.2:n.prisma(ngon(6,q*.955,pi/4+pi/6,x,y),.08,.17,1,grau(.14))
    n.ob(fliese,.015,1);leiste(ngon(6,r*.985,pi/4),.13,.07,.12,weiss,.02)
    if st>2:leiste(ngon(6,r*.985,pi/4),.2,.025,.04,b,.005)
    if st>3:[kugel((r*cos(pi/4+k*pi/3),r*sin(pi/4+k*pi/3),.27),.1,a if k%2 else b,None,n=14) for k in range(6)]
def fen4(par,L,dichte=.8):# L: Fenster (Matrix, Breite, Höhe) in vier Leuchtfarben sammeln
    N=[Netz() for _ in range(4)]
    for M,b,h in L:k=3 if rnd.random()>dichte else 0 if rnd.random()<.5 else 1 if rnd.random()<.65 else 2;N[k].box((0,0,0),(b,.04,h),M)
    [n.ob(m,.004,1,True,par) for n,m in zip(N,(cyanf,warm,pinkf,schwarz)) if n.n]
cyanf=leucht('#35bdf5',1.25);warm=leucht('#ffcf7a',1.35);pinkf=leucht('#ff5abf',1.25)
def tur(par,cx,cy,n,r,z0,h,ta=.9,m=None,nc=None,sp=3,ze=None,rot_=None,kopf=True,streif=False):# Hochhaus: n Ecken, Fensterraster, Neonkanten
    m=m or nacht;nc=nc or cyan;ro=(-pi/2+pi/n) if rot_ is None else rot_;P=ngon(n,r,ro,cx,cy);Netz().prisma(P,z0,z0+h,ta,(1,1,1),None,(cx,cy)).ob(m,.04,2,True,par);ze=ze or max(2,int(h/.24));L=[]
    for i in range(n):
        w0=ro+(i+.5)*2*pi/n;nx,ny=cos(w0),sin(w0)
        if ny>.4:continue
        for j in range(ze):
            t=(j+.5)/ze;R=r*(1+(ta-1)*t)*cos(pi/n);br=2*R*math.tan(pi/n)*.8
            for k in range(sp):u=(k-(sp-1)/2)*br/sp;L.append((T(cx+nx*R-ny*u,cy+ny*R+nx*u,z0+.08+(h-.16)*t,0,0,w0+pi/2),br/sp*.68,(h-.16)/ze*.58))
        if streif:a=ro+i*2*pi/n
    fen4(par,L)
    for i in range(n):# Neon an den Kanten
        a=ro+i*2*pi/n
        if sin(a)<.5 and (n<8 or i%2==0):rohr([(cx+r*1.005*cos(a),cy+r*1.005*sin(a),z0),(cx+r*ta*1.005*cos(a),cy+r*ta*1.005*sin(a),z0+h)],.02,nc,6,par,None,1)
    if kopf:leiste(ngon(n,r*ta+.04,ro,cx,cy),z0+h-.04,.1,.12,weiss,.02,par);leiste(ngon(n,r*ta+.06,ro,cx,cy),z0+h-.09,.035,.06,nc,.005,par)
def kasten(par,x,y,z,w,d,h,m=None,nc=None,nx=6,nz=2,frei=0):# Flachbau mit Neonband; frei = Breite der Mitte ohne Fenster
    m=m or nacht;nc=nc or cyan;Netz().box((x,y,z+h/2),(w,d,h)).ob(m,.07,3,True,par);P=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)];leiste(P,z+h-.1,.1,.1,weiss,.025,par);leiste(P,z+h-.16,.035,.05,nc,.005,par);leiste(P,z,.1,.12,schwarz,.02,par);L=[]
    for i in range(nx):
        for j in range(nz):
            u=(i+.5)/nx*w*.9-w*.45
            if abs(u)<frei/2:continue
            L.append((T(x+u,y-d/2,z+.12+(h-.32)*(j+.5)/nz),w*.9/nx*.7,(h-.32)/nz*.68))
    fen4(par,L,.88)
def nt(par,M,b=.7,h=.95,nc=None):# Schleusentor mit Kraftfeld
    e=leer(M,par);nc=nc or cyan;B=lambda s,o:[(-b*s/2,0),(-b*s/2-.06,h*.55),(-b*s*.3,h+o),(b*s*.3,h+o),(b*s/2+.06,h*.55),(b*s/2,0)];platte2d(B(1.4,.17),.24,weiss,.04,e);platte2d(B(1.16,.08),.28,pink if nc is not pink else cyan,.01,e);platte2d(B(1.08,.04),.3,schwarz,.01,e);platte2d(B(.92,-.03),.32,mat('#0a3a78',.2,.15,0,var=0,emi='#1a90ff',es=.55),.01,e);Netz().box((0,-.17,h*.45),(.025,.02,h*.85)).ob(weissn,0,1,True,e);Netz().box((0,-.4,.02),(b*1.2,.6,.06)).ob(weiss,.02,2,True,e)
def neon(par,P,m,r=.026):return rohr(P,r,m,7,par,None,1)
def bogen4(par,M,b,h,m,r=.035,n=16):e=leer(M,par);return neon(e,[(-b/2,0,0)]+[(b/2*cos(t),0,h-b/2+b/2*sin(t)) for t in np.linspace(pi,0,n)]+[(b/2,0,0)],m,r)
def tafel4(par,M,w,h,art=0,nc=None):# Leuchtreklame: 0 Balken, 1 Kurve, 2 Ringe, 3 Pfeile
    e=leer(M,par);nc=nc or pink;Netz().box((0,0,0),(w+.1,.09,h+.1)).ob(schwarz,.025,2,True,e);neon(e,[(-w/2-.03,-.05,-h/2-.03),(w/2+.03,-.05,-h/2-.03),(w/2+.03,-.05,h/2+.03),(-w/2-.03,-.05,h/2+.03),(-w/2-.03,-.05,-h/2-.03)],nc,.018);m2=cyan if nc is not cyan else pink
    if art==0:[Netz().box((-w*.38+w*.19*i,-.055,-h*.4+h*q/2),(w*.12,.02,h*q)).ob((m2,nc,gelbn)[i%3],.004,1,True,e) for i,q in enumerate((.35,.6,.45,.8,.7))]
    if art==1:neon(e,[(-w*.42,-.06,-h*.3),(-w*.2,-.06,-h*.02),(-w*.05,-.06,-h*.15),(w*.15,-.06,h*.18),(w*.4,-.06,h*.34)],gruenn,.024);platte2d([(w*.44,h*.42),(w*.22,h*.36),(w*.38,h*.18)],.03,gruenn,0,e,T(0,-.06,0))
    if art==2:[torus(h*q,.018,(m2,nc)[i%2],e,T(0,-.06,0,pi/2,0,0),28,6) for i,q in enumerate((.38,.25,.11))]
    if art==3:[platte2d([(x-h*.15,h*.3),(x+h*.05,h*.3),(x+h*.25,0),(x+h*.05,-h*.3),(x-h*.15,-h*.3),(x+h*.05,0)],.03,(m2,nc)[i%2],0,e,T(0,-.06,0)) for i,x in enumerate(np.linspace(-w*.35,w*.3,max(2,int(w/h*2))))]
    return e
def spur(par,M,l=1.0,m=None,n=6):rohr([M@V((-.5-t*l/n,.0,.1-t*.015)) for t in range(n)],lambda t:.045*(1-t)+.004,m or pink,6,par)
FARB=['#ff3a55','#28dcea','#ffd030','#ffffff','#a45cff','#ff8a28','#36e07c']
def flug(par,p,rz=0,i=0,s=1.0,m=None):M=T(*p,0,-.1,rz)@T(s=s);auto(M,FARB[i%7],par);spur(par,M,1.0,m)
def pad4(par,x,y,z,r=.55,i=0,mast=True,rz=-.6,wagen=True):# Landeplatz auf Mast
    drehk([(r*.45,z-.3),(r,z-.06),(r*1.04,z),(1e-4,z)],nacht,8,.02,par,T(x,y,0));torus(r*.86,.022,pink,par,T(x,y,z+.01),40,6);torus(r*.45,.014,cyan,par,T(x,y,z+.01),30,6)
    if mast:drehk([(.13,.1),(.08,.3),(.08,z-.2)],chrom,12,.01,par,T(x,y,0))
    if wagen:auto(T(x,y,z+.1,0,0,rz),FARB[i%7],par,r*1.65)
def lat4(x,y,h=1.2,par=None,m=None):# Neonlaterne: gebogener Mast mit Leuchtstab
    e=leer(T(x,y,0),par);m=m or cyan;s=1 if x<0 else -1;drehk([(.12,0),(.1,.08),(.04,.13)],nacht,10,.01,e);rohr([(0,0,.1),(0,0,h*.8),(s*.05,0,h),(s*.24,0,h+.06)],.032,weiss,8,e);rohr([(s*.05,0,h-.045),(s*.27,0,h+.01)],.032,m,8,e,None,1);torus(.05,.016,m,e,T(0,0,.35),14,6);FL.append((x+s*.16,y,h,.5,par))
def baum4(par,x,y,s=1,i=0):# Leuchtbaum
    e=leer(T(x,y,0,s=s),par);rohr([(0,0,0),(.04,0,.4),(0,0,.8)],lambda t:.08*(1-t)+.035,nacht,8,e);m=LB[i%3];[ton(kugel((dx,dy,z),r,m,e,(1,1,.85),12),U(.85,1.2)) for dx,dy,z,r in((0,0,1.2,.42),(.32,.05,.95,.3),(-.3,.08,1.0,.32),(.03,-.3,.92,.3))];kugeln([(.5*cos(a)*sin(b),-.1+.45*sin(a)*sin(b),1.05+.42*cos(b)) for a,b in[(U(-3,0),U(.5,1.9)) for _ in range(9)]],.035,(cyan,pink,gelbn)[i%3],e)
LB=[mat('#17a08c',0,.6,.3,6,.4,'#a0fff0',.5,'#021a18',.2,emi='#0ad0b0',es=.12),mat('#8a3cc8',0,.6,.3,6,.4,'#f0b0ff',.5,'#10021a',.2,emi='#a040ff',es=.12),mat('#d8428c',0,.6,.3,6,.4,'#ffc0e0',.5,'#1a020c',.2,emi='#ff3a90',es=.1)]
def drohne(par,p,m=None):e=leer(T(*p),par);kugel((0,0,0),.11,weiss,e,(1.2,1,.7),16);kugel((0,-.09,0),.045,m or pink,e,n=10);[(rohr([(0,0,.02),(x*.2,y*.2,.06)],.015,schwarz,5,e,None,1),torus(.085,.013,cyan,e,T(x*.2,y*.2,.07),18,5)) for x in(-1,1) for y in(-1,1)]
def bahn5(par,z,r,x=0,y=0,i=0,nur=False):# z wird je Gebäude so gewählt, dass das Wahrzeichen frei bleibt
    # Luftstraße um das Gebäude, Zeichen der höchsten Stufe
    e=leer(T(x,y,z,.12,.08,0),par);[torus(r+q,.016,m,e,None,110,6) for q,m in((-.17,cyan),(.17,cyan))];torus(r,.17,holo('#1f7dff',.4,.05),e,Matrix.Diagonal((1,1,.05,1)),110,8)
    if not nur:
        for k,a in enumerate((-2.2,-.75,.9)):auto(T(r*cos(a),r*sin(a),.08,0,0,a+pi/2),FARB[(i+k)%7],e,.72);rohr([(r*cos(a-.2-t*.08),r*sin(a-.2-t*.08),.12) for t in range(7)],lambda t:.035*(1-t)+.004,pink,6,e)
def strahl(par,x,y,z,r0,r1,h,m=None):drehk([(r0,z),(r1,z+h)],m or strahlm,40,0,par,T(x,y,0),True,False,False)
def sockelp(par,x,y,z,r=.42,m=None):drehk([(r*1.35,z-.02),(r*1.25,z+.1),(r*.9,z+.16),(r*.95,z+.22),(r*.7,z+.22)],weiss,30,.015,par,T(x,y,0));torus(r*1.25,.024,m or cyan,par,T(x,y,z+.08),36,6);drehk([(1e-4,z+.2),(r*.7,z+.2)],m or cyan,24,0,par,T(x,y,0))
muenzen4=lambda *a:hier(wild,lambda:wild.muenzen(*a),gold=gold,goldd=goldd)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Regierungsturm, Wahrzeichen: schwebender Kristall
    S(1);platz4(2.75,st);g=leer(VIERTEL);h=[1.0,1.1,1.2,1.25,1.3][st-1];S(2);w=[2.3,2.5,2.6,2.6,2.6][st-1];kasten(g,0,.45,.12,w,1.7,h,nacht,cyan,8,2,1.15);nt(g,T(0,-.42,.12),.72,h*.78);[neon(g,[(k*.62,-.43,.2),(k*.62,-.43,h+.05)],pink,.03) for k in(-1,1)];S(3);z=.12+h
    H=[.55,1.05,1.45,1.75,1.95][st-1];tur(g,0,.5,6,.82,z,H,.82,weiss,pink,3,None,0);[platte2d([(k*.78,0),(k*1.12,0),(k*1.0,H*.8),(k*.62,H+.42),(k*.66,H*.5)],.2,nacht,.03,g,T(0,.5,z)) for k in(-1,1)];[neon(g,[(k*1.13,.38,z+.02),(k*1.01,.38,z+H*.8),(k*.63,.38,z+H+.43)],cyan,.028) for k in(-1,1)];z+=H;s=[.75,.85,.95,1.1,1.3][st-1]
    sockelp(g,0,.5,z,.38);strahl(g,0,.5,z+.2,.26,.5*s,.75*s);kristall((0,.5,z+.36),.27*s,1.0*s,blau,g,(0,0,0),6,.45);[torus(q*s,.02,m,g,T(0,.5,z+.36+.45*s,a_,b_,0),44,6) for q,m,a_,b_ in((.46,pink,.35,.15),(.56,cyan,-.3,.2))[:1 if st<3 else 2]]
    if st>1:S(4);[tur(g,k*(w/2-.3),1.0,4,.36,.12+h,[0,.6,.8,1.1,1.3][st-1],.85,nacht if k<0 else violett,cyan,2) for k in((-1,1) if st>2 else(1,))]
    if st>2:S(5);[tafel4(g,T(k*.92,-.45,.12+h+.18,-.12,0,0),.6,.34,(0,1)[k>0],pink) for k in(-1,1)];[lat4(k*1.05,-1.7,1.15,g) for k in(-1,1)]
    if st>3:S(6);pad4(g,-1.95,-.35,.95,.5,0);tur(g,1.95,.3,6,.34,.12,1.5,.85,violett,pink,2);[baum4(g,k*1.6,-1.25,.62,i) for i,k in enumerate((-1,1))];flug(g,(1.75,-.75,2.35),2.8,1,.95)
    if st>4:S(7);bahn5(g,z-.95,1.7,0,.5)
def buch4(par,M,s=1):# Datenbuch: leuchtende Seiten
    b=leer(M@T(s=s),par)
    for k in(-1,1):
        Netz().box((k*.5,0,-.04),(1.1,1.38,.09),T(ry=-k*.2)).ob(violett,.02,2,True,b);neon(b,[T(ry=-k*.2)@V(p) for p in((k*.02,-.7,-.04),(k*1.05,-.7,-.04),(k*1.05,.7,-.04),(k*.02,.7,-.04))],pink,.026)
        for i in range(3):Netz().box((k*(.47-.01*i),0,.05+i*.05),(.92-.03*i,1.18,.045),T(ry=-k*(.2-.03*i))).ob(weiss,.012,1,True,b)
        [Netz().box((k*.47,.42-.2*i,.215),(.6 if i%2 else .42,.06,.02),T(ry=-k*.13)).ob(cyan if (i+k)%3 else pink,.004,1,True,b) for i in range(5)]
@geb
def bib(st):# Datenbibliothek: gestapelte Speicherringe, Wahrzeichen: Buch
    S(11);platz4(2.45,st,cyan,lila);g=leer(VIERTEL);n=[1,2,3,4,4][st-1];R=[.95,1.05,1.1,1.12,1.18][st-1];S(12);drehk([(R*1.12,.12),(R*1.12,.3),(R,.36),(R,.95),(R*1.05,1.0)],nacht,48,.02,g,T(0,.45,0));L=[(T(R*cos(a),.45+R*sin(a),.66,0,0,a+pi/2),.17,.42) for a in np.arange(-pi-.1,.2,.235) if abs(a+pi/2)>.34];fen4(g,L,.9);torus(R*1.1,.028,cyan,g,T(0,.45,.33),60,6);nt(g,T(0,.45-R+.04,.12),.56,.76)
    z=1.0
    for i in range(n):# Speicherringe, dazwischen Lichtsäule
        r=R*(1.1-.1*i);drehk([(r*.55,z),(r*.55,z+.2)],cyan if i%2 else lila,40,0,g,T(0,.45,0));drehk([(r*.7,z+.2),(r*1.02,z+.2),(r*1.08,z+.3),(r*1.02,z+.42),(r*.7,z+.42)],weiss if i%2 else nacht,48,.02,g,T(0,.45,0));torus(r*1.085,.022,pink if i%2 else cyan,g,T(0,.45,z+.31),60,6);kugeln([(r*1.06*cos(a),.45+r*1.06*sin(a),z+.39,.026) for a in np.arange(-pi,0.1,.2)],.026,gelbn,g);z+=.46
    sockelp(g,0,.45,z,.4,lila);s=[.72,.82,.9,.98,1.12][st-1];strahl(g,0,.45,z+.2,.28,.75*s,.6);buch4(g,T(0,.45,z+.75+.2*s,.6,0,0),s)
    if st>1:# Lesekabinen
        S(14);[(drehk([(.3,.1),(.36,.2),(.36,.55),(.2,.8),(1e-4,.86)],glasn,24,.0,g,T(x,y,0)),torus(.36,.025,m,g,T(x,y,.24),30,6)) for x,y,m in((-1.55,-.9,pink),(1.55,-.9,cyan))[:st-1]]
    if st>2:S(15);[tafel4(g,T(k*1.62,.5,1.05,0,0,k*.35),.42,.75,2,lila) for k in(-1,1)];[rohr([(k*1.62,.55,.1),(k*1.62,.55,.7)],.04,chrom,8,g,None,1) for k in(-1,1)];[lat4(k*.75,-1.6,1.1,g,lila) for k in(-1,1)]
    if st>3:S(16);[drohne(g,p,m) for p,m in(((-1.25,-.6,1.9),pink),((1.3,-.5,2.3),cyan))];[tur(g,k*1.25,1.35,6,.3,.12,1.9,.85,(violett,petrol)[k>0],cyan,2) for k in(-1,1)]
    if st>4:S(17);bahn5(g,z-1.0,1.72,0,.45,2)
def maske4(par,M,s=1,m=None,nc=None,froh=0):
    e=leer(M@T(s=s),par);hier(wild,lambda:maske(e,Matrix.Identity(4),m or weiss,nc or pink,1,froh),roh=schwarz,rot=pink,tuerk=cyan,ocker=lila,tief=schwarz,auge_=cyan if froh==0 else gelbn,knochen=weissn);P=[(-.36,.62),(0,.74),(.36,.62),(.46,.2),(.34,-.4),(.14,-.72),(-.14,-.72),(-.34,-.4),(-.46,.2)];neon(e,[(x*1.16,0,z*1.12) for x,z in P+P[:1]],cyan if froh==0 else pink,.032)
@geb
def oper(st):# Klangmuschel mit Lichtbögen, Wahrzeichen: Masken
    S(21);platz4(2.6,st,pink,cyan);g=leer(VIERTEL);b=[1.05,1.2,1.3,1.38,1.42][st-1];S(22);k_=Netz();[k_.prisma([(x*(1+.12*i),y*(1+.12*i)-.1*i) for x,y in ngon(24,b*.95,0)],.1,.36-.09*i,1) for i in range(3)];k_.ob(weiss,.02,2,True,g,T(0,.25,0));vorhang(g,0,.55,.36,b*1.35,b*1.15,mat('#d81a6a',0,.5,.2,8,.4,'#ff9ac8',.6,'#2a0212',.1))
    n=[2,3,4,5,5][st-1]
    for i in range(n):# ineinander geschobene Schalen
        r=b*(1.0+.13*i);y=.5+.24*i;h=r*1.42;Pn=[(r*cos(t),h*sin(t)**.85) for t in np.linspace(0,pi,22)];Pi=[(x*.86,z*.88) for x,z in Pn];v=[(x,y_,z+.2) for P_,y_ in((Pi,y-.18),(Pn,y-.1),(Pn,y+.2),(Pi,y+.2)) for x,z in P_];m=22;Netz().add(v,[(q*m+j,q*m+j+1,((q+1)%4)*m+j+1,((q+1)%4)*m+j) for q in range(4) for j in range(m-1)]+[tuple(q*m for q in range(4)),tuple(q*m+m-1 for q in(3,2,1,0))]).ob((weiss,violett,weiss,nacht,weiss)[i],.015,2,True,g);neon(g,[(x*1.0,y-.13,z+.2) for x,z in Pn],(pink,cyan,lila,pink,cyan)[i],.034)
    kugeln([(q*b*.72,-.12-b*.35,.38,.05) for q in np.linspace(-1,1,9)],.05,gelbn,g);S(23);s=[.75,.82,.9,1.0,1.15][st-1];z=.2+b*(1+.13*(n-1))*1.42;yy=.35+.24*(n-1)*.5;maske4(g,T(0,yy,z+.42*s,-.05,0,0),s)
    if st>1:[maske4(g,T(q*(b+.42),-.05,1.0+.12*st,-.05,-q*.12,0),.5,violett if q<0 else petrol,gelbn if q<0 else pink,q>0) for q in(-1,1)];[(drehk([(.2,.1),(.12,.25),(.08,.3),(.08,.75)],chrom,14,.01,g,T(q*(b+.42),.05,0))) for q in(-1,1)]
    if st>2:S(24);[scheinw(g,q*1.7,-1.05,q) for q in(-1,1)];[strahl(leer(T(q*1.7,-1.05,.9,.45,q*.25,0),g),0,0,.15,.2,.42,1.5,strahlp if q<0 else strahlm) for q in(-1,1)]
    if st>3:S(25);[tur(g,q*(b+.55),1.15,6,.34,.12,1.9,.85,violett,pink,2) for q in(-1,1)];[lat4(q*.8,-1.85,1.05,g,pink) for q in(-1,1)];flug(g,(-1.9,-.3,2.75),.35,2,.9)
    if st>4:S(26);bahn5(g,z-1.25,2.05,0,yy+.1,1)
def hantel4(par,M,r,l):
    e=leer(M,par);rohr([(-l/2-.08,0,0),(l/2+.08,0,0)],r*.15,chrom,14,e,None,1);[torus(r*.17,r*.035,cyan,e,T(q*l,0,0,0,pi/2,0),20,6) for q in(-.12,0,.12)]
    for k in(-1,1):
        for x,q,m,nc in((.3,1.0,nacht,pink),(.3+.36*r/l*1.0,.78,weiss,cyan)):drehk([(r*q*.82,-r*.15),(r*q,-r*.1),(r*q,r*.1),(r*q*.82,r*.15)],m,36,.02*r,e,T(k*l*x,0,0,0,pi/2,0));torus(r*q*1.0,r*.05,nc,e,T(k*l*x,0,0,0,pi/2,0),44,6)
        torus(r*.45,r*.05,pink,e,T(k*(l*.3+.5*r),0,0,0,pi/2,0),30,6)
@geb
def halle(st):# Schwerkraft-Studio unter Glas, Wahrzeichen: schwebende Hantel
    S(31);platz4(2.5,st,cyan,pink);g=leer(VIERTEL);w=[2.0,2.3,2.5,2.6,2.65][st-1];h=[.75,.85,.95,1.0,1.05][st-1];S(32);kasten(g,0,.5,.12,w,1.6,h,nacht,pink,7,1,.95);nt(g,T(0,-.3,.12),.72,h*.82,pink);z=.12+h
    n=[3,4,5,5,6][st-1];r=.72;v=[(x,.5+r*cos(t),z+r*.75*sin(t)) for x in(-w/2+.12,w/2-.12) for t in np.linspace(0,pi,15)];Netz().add(v,[(i,i+1,16+i,15+i) for i in range(14)]+[tuple(range(14,-1,-1)),tuple(range(15,30))]).ob(glasn,0,1,True,g)
    [neon(g,[(x,.5-(r+.02)*cos(t),z+(r+.02)*.75*sin(t)) for t in np.linspace(0,pi,13)],(cyan,pink)[i%2],.028) for i,x in enumerate(np.linspace(-w/2+.12,w/2-.12,n))];s=[.45,.55,.62,.72,.84][st-1];zz=z+.62+s*1.25
    sockelp(g,0,.5,z+.5,.34,pink);strahl(g,0,.5,z+.7,.24,.55*s+.2,zz-z-.75,strahlp);hantel4(g,T(0,.5,zz,0,-.1,-.5),s,s*2.9);hantel4(g,T(1.15,-1.35,.42,0,0,-.4),.27,.95)
    if st>1:S(34);[(drehk([(.34,.14),(.34,.2),(.3,.24),(1e-4,.24)],weiss,30,.01,g,T(-1.35,-1.1,0)),torus(.36,.025,cyan,g,T(-1.35,-1.1,.2),36,6),strahl(g,-1.35,-1.1,.24,.3,.3,.95),torus(.3,.02,pink,g,T(-1.35,-1.1,1.2),36,6))];p=leer(T(-1.35,-1.1,.62),g);kugel((0,0,.32),.1,gelbn,p,n=14);rohr([(0,0,.2),(0,0,-.02)],.07,weiss,10,p,None,1);[rohr([(0,0,.18),(k*.2,0,.3)],.03,weiss,8,p,None,1) or rohr([(0,0,0),(k*.1,0,-.2)],.035,weiss,8,p,None,1) for k in(-1,1)]
    if st>2:S(35);[tur(g,k*(w/2+.12),1.1,6,.32,.12,1.25+.15*st,.88,(violett,petrol)[k>0],(pink,cyan)[k>0],2) for k in(-1,1)];tafel4(g,T(-.0,-.42,z+.14,-.15,0,0),1.1,.28,3,pink)
    if st>3:S(36);[lat4(x,-1.8,1.1,g) for x in(-.7,.45)];pad4(g,1.95,-.3,.9,.46,5);drohne(g,(-1.55,-.35,2.0))
    if st>4:S(37);bahn5(g,zz-1.15,1.8,0,.5,4)
def pokal4(par,M,m2=None):p=leer(M,par);drehk([(.66,0),(.62,.16),(.5,.2),(.46,.36),(.3,.42)],nacht,36,.02,p);[torus(q,.03,m,p,T(0,0,z),44,6) for q,z,m in((.66,.08,cyan),(.5,.27,pink))];drehk([(.24,.42),(.1,.6),(.08,.84),(.2,.96),(.46,1.17),(.53,1.57),(.56,1.74),(.48,1.74),(.42,1.47),(.1,1.17)],gold,40,.01,p);[torus(q,.026,cyan,p,T(0,0,z),40,6) for q,z in((.5,1.36),(.56,1.74))];[rohr([V((cos(pi/4),sin(pi/4),0))*(k*x)+V((0,0,z)) for x,z in((.48,1.62),(.85,1.67),(.82,1.27),(.42,1.17))],.055,gold,10,p) for k in(-1,1)];return p
@geb
def arena(st):# Schwebe-Stadion mit Lichtring, Wahrzeichen: Pokal
    S(41);platz4(2.8,st,pink,cyan);cam=-pi/4;Netz().prisma(ngon(40,1.5),.14,.2).ob(schwarz,.02);[torus(q,.022,m,None,T(0,0,.21),70,6) for q,m in((1.5,pink),(1.0,cyan),(.62,cyan))];[neon(None,[(.62*cos(a),.62*sin(a),.21),(1.5*cos(a),1.5*sin(a),.21)],cyan,.012) for a in np.arange(cam+pi/8,cam+6.2,pi/4)];S(42)
    for q,(r,z) in enumerate([(1.8,.42),(2.06,.72),(2.32,1.04),(2.56,1.36)][:min(4,st)]):# Ränge
        a0,a1=cam+.68,cam+2*pi-.68;m=40;v=[(R*cos(a),R*sin(a),Z) for a in np.linspace(a0,a1,m) for R,Z in((r-.14,z-.16),(r-.14,z),(r+.14,z),(r+.14,z-.16))];Netz().add(v,[(i*4+k,i*4+(k+1)%4,(i+1)*4+(k+1)%4,(i+1)*4+k) for i in range(m-1) for k in range(4)]+[(3,2,1,0),tuple((m-1)*4+k for k in range(4))]).ob((nacht,violett)[q%2],.02,2);neon(None,[((r-.15)*cos(a),(r-.15)*sin(a),z+.01) for a in np.linspace(a0,a1,m)],(cyan,pink)[q%2],.022);kugeln([((r+U(-.05,.08))*cos(a),(r+U(-.05,.08))*sin(a),z+.07,.06) for a in np.arange(a0+.08,a1,.2) if U(0,1)<.8],.06,(weiss,gelbn)[q%2] if q%2==0 else warm)
        [rohr([(r*cos(a),r*sin(a),.1),(r*cos(a),r*sin(a),z-.1)],.045,chrom,8,None,None,1) for a in np.linspace(a0+.1,a1-.1,9)]
    if st>1:e=leer(T(rz=cam+pi/2)@T(0,-2.05,0));[platte2d([(k*.62,0),(k*.95,0),(k*1.05,.8),(k*.72,1.45),(k*.56,1.3),(k*.74,.8)],.3,weiss,.03,e) for k in(-1,1)];neon(e,[(-.62,-.17,.1),(-.76,-.17,.8),(-.54,-.17,1.34),(.54,-.17,1.34),(.76,-.17,.8),(.62,-.17,.1)],cyan,.035);tafel4(e,T(0,-.03,1.42),1.0,.24,3,pink)
    if st>2:# Dachring auf Stelzen
        S(44);H=[0,0,1.85,2.1,2.25][st-1];k=9
        for i in range(k):a=cam+.85+i*(2*pi-1.7)/(k-1);platte2d([(-.12,0),(.12,0),(.22,H*.55),(.0,H+.12),(-.2,H+.12),(.02,H*.5)],.13,weiss,.025,leer(T(2.62*cos(a),2.62*sin(a),.1,0,0,a)));neon(None,[(2.88*cos(a),2.88*sin(a),.1+H*.55),(2.66*cos(a),2.66*sin(a),.1+H+.1)],pink,.02)
        a0,a1=cam+.85,cam+2*pi-.85;m=50;v=[(R*cos(a),R*sin(a),H+.18+Z) for a in np.linspace(a0,a1,m) for R,Z in((2.3,0),(2.3,.08),(2.68,.0),(2.68,-.08))];Netz().add(v,[(i*4+q,i*4+(q+1)%4,(i+1)*4+(q+1)%4,(i+1)*4+q) for i in range(m-1) for q in range(4)]+[(3,2,1,0),tuple((m-1)*4+q for q in range(4))]).ob(nacht,.01);[neon(None,[(R*cos(a),R*sin(a),H+.18+Z) for a in np.linspace(a0,a1,m)],c_,.028) for R,Z,c_ in((2.3,.06,cyan),(2.69,-.03,pink))]
    S(46);s=[.66,.74,.85,.95,1.08][st-1];z0=.34+.06*st;strahl(None,0,0,.22,.5,.66*s,z0);p=pokal4(None,T(0,0,z0,s=s));kristall((0,0,1.45),.24,[.5,.6,.75,.9,1.05][st-1],kristp if st<5 else blau,p,(0,0,0),6,.45)
    if st>3:S(47);[(lambda e:(rohr([(0,0,0),(0,0,2.9)],.05,chrom,8,e,None,1),tafel4(e,T(0,-.05,3.0,-.3,0,0),.75,.42,2,cyan)))(leer(T(2.75*cos(cam+q),2.75*sin(cam+q),0,0,0,cam+q+pi/2 if 0 else cam+pi/2))) for q in(1.9,-1.9)];[lat4(x,-2.0,1.0,leer(VIERTEL)) for x in(-1.2,1.2)]
    if st>4:S(48);bahn5(leer(VIERTEL),3.25,1.55,0,0,3)
kristp=leucht('#ff2a9c',1.7,'#ff9ad8')
def pagode4(z,w,h,par,m,nc):hier(koenig,lambda:pagode(z,w,h,par,m),gold=nc)
@geb
def dojo(st):# Cyber-Tempel, Wahrzeichen: Yin und Yang
    S(51);platz4(2.45,st,lila,pink);e=leer(VIERTEL);[torus(q,.022,(cyan,pink,cyan)[i],e,T(0,-1.5,.18),44,6) for i,q in enumerate((.6,.42,.22)[:min(3,st)])];strahl(e,0,-1.5,.18,.2,.26,.5);[kugel((0,-1.5,.34+.2*i),q,weiss,e,(1.2,1.1,.7),16) for i,q in enumerate((.14,.11,.08))];S(52);f=leer(T(0,.45,0),e);Netz().box((0,0,.22),(2.6,2.3,.28)).ob(schwarz,.05,2,True,f);leiste([(-1.3,-1.15),(1.3,-1.15),(1.3,1.15),(-1.3,1.15)],.3,.04,.04,cyan,.005,f);Netz().box((0,-1.3,.17),(.9,.35,.14)).ob(weiss,.02,2,True,f)
    def stock(z,w,h,tu):
        Netz().box((0,0,z+h/2),(w*1.7,w*1.6,h)).ob(nacht,.03,2,True,f);[neon(f,[(x*w*.88,-w*.83,z),(x*w*.88,-w*.83,z+h)],pink if abs(x)==1 else cyan,.035) for x in(-1,-.42,.42,1)];Netz().box((0,0,z+h*.93),(w*1.86,w*1.76,.1)).ob(weiss,.02,2,True,f)
        if tu:Netz().box((0,-w*.81,z+h*.42),(w*.66,.06,h*.8)).ob(warm,.01,1,True,f);[Netz().box((x*w*.66,-w*.845,z+h*.42),(.03,.03,h*.8)).ob(schwarz,0,1,True,f) for x in np.linspace(-.5,.5,5)];Netz().box((0,-w*.845,z+h*.5),(w*.66,.03,.03)).ob(schwarz,0,1,True,f)
        else:fen4(f,[(T(x*w*.24,-w*.81,z+h*.45),w*.17,h*.5) for x in range(-3,4) if abs(x)!=2],1)
    L=[[(.35,.85,.85)],[(.35,1.05,1.0)],[(.35,1.08,1.0),(2.0,.72,.62)],[(.35,1.1,1.0),(2.0,.78,.64),(3.1,.5,.5)],[(.35,1.15,1.05),(2.05,.84,.66),(3.17,.56,.52)]][st-1]
    for i,(z,w,h) in enumerate(L):stock(z,w,h,i==0);dh=[.85,.62,.55][i];pagode4(z+h,w*1.32,dh,f,(violett,petrol,violett)[i],(cyan,pink,cyan)[i]);z=z+h+dh
    s=[.8,.95,1.0,1.02,1.2][st-1];sockelp(f,0,0,z-.12,.2);strahl(f,0,0,z+.05,.13,.3*s,.3);hier(koenig,lambda:yinyang(f,T(0,-.02,z+.3+.45*s),s),gold=gold);torus(.54*s,.028,pink,f,T(0,-.02,z+.3+.45*s,pi/2,0,0),50,6);torus(.62*s,.018,cyan,f,T(0,-.02,z+.3+.45*s,pi/2,0,0),50,6)
    if st>1:q=leer(T(1.7,-.95,0,0,0,-.15),e);[platte2d([(x-.06,0),(x+.06,0),(x+.03,1.4),(x-.03,1.4)],.1,weiss,.01,q) for x in(-.5,.5)];neon(q,[(-.7,0,1.45),(.7,0,1.45)],pink,.04);drehk([(.34,-.02),(.36,0),(.34,.02)],gold,30,.01,q,T(0,0,.85,pi/2,0,0));torus(.38,.024,cyan,q,T(0,0,.85,pi/2,0,0),36,6)
    if st>2:[lat4(k*1.0,-1.95,.9,e,pink) for k in(-1,1)];tafel4(e,T(-1.72,-.75,.95,0,0,.2),.34,.95,2,pink);rohr([(-1.72,-.7,.1),(-1.72,-.7,.5)],.04,chrom,8,e,None,1)
    if st>3:[baum4(e,k*1.8,.85,.8,i+1) for i,k in enumerate((-1,1))];flug(e,(1.75,-.6,2.6),2.75,5,.9)
    if st>4:bahn5(f,z-.75,1.55,0,0,1);q=leer(T(0,-2.2,0),e);[neon(q,[(x,0,.05),(x,0,1.85)],pink,.06) for x in(-.8,.8)];neon(q,[(-1.2,0,2.02),(-.6,0,1.9),(.6,0,1.9),(1.2,0,2.02)],cyan,.06);neon(q,[(-.95,0,1.6),(.95,0,1.6)],pink,.04)
def kiste4(k,s):# Truhe mit Lichtkanten
    hier(wild,lambda:kiste(k,s),roh=violett,goldd=goldd,gold=gold);e=leer(T(s=s),k);neon(e,[(-.53,-.345,.05),(.53,-.345,.05),(.53,-.345,.5),(-.53,-.345,.5),(-.53,-.345,.05)],cyan,.024);torus(.11,.024,pink,e,T(0,-.39,.45,pi/2,0,0),22,6)
@geb
def schatz(st):# Hochsicherheitstresor, Wahrzeichen: Truhe
    S(61);platz4(2.5,st,cyan,gelbn);g=leer(VIERTEL);R=[1.1,1.2,1.32,1.4,1.45][st-1];h=[1.15,1.3,1.4,1.5,1.55][st-1];S(62);P=ngon(8,R,pi/8,0,.4);Netz().prisma(P,.12,.12+h,.86,(1,1,1),None,(0,.4)).ob(nacht,.06,2,True,g);leiste(P,.12,.14,.14,weiss,.02,g);leiste(ngon(8,R*.88,pi/8,0,.4),h,.12,.14,weiss,.025,g);leiste(ngon(8,R*.9,pi/8,0,.4),h-.06,.035,.06,gelbn,.005,g)
    for i in range(8):a=pi/8+i*pi/4;neon(g,[(R*cos(a),.4+R*sin(a),.2),(R*.87*cos(a),.4+R*.87*sin(a),h)],cyan,.03) if sin(a)<.5 else 0
    for a in(-pi/4,-3*pi/4):e=leer(T(R*.87*cos(a),.4+R*.87*sin(a),.12+h*.5,-.1,0,a+pi/2),g);Netz().box((0,-.02,0),(R*.5,.1,h*.5)).ob(violett,.03,2,True,e);[Netz().box((0,-.08,z),(R*.38,.03,.05)).ob(m,.005,1,True,e) for z,m in((-.16,pink),(0,cyan),(.16,pink))]
    t=leer(T(0,.4-R*.9,.12+h*.47,-.08,0,0),g);r=.5+.03*st;drehk([(r*1.15,-.1),(r*1.15,.06),(r,.1),(r*.86,.16),(r*.8,.2)],chrom,44,.015,t,T(rx=pi/2));torus(r*1.08,.03,cyan,t,T(0,-.1,0,pi/2,0,0),50,6);torus(r*.55,.03,pink,t,T(0,-.21,0,pi/2,0,0),40,6);[Netz().box((0,0,r*.68),(.1,.12,.2),T(0,-.18,0,0,i*pi/4,0)).ob(gold,.02,2,True,t) for i in range(8)];kugel((0,-.2,0),.13,gelbn,t,(1,.6,1),16)
    S(63);muenzen4(1.05,-1.35,.16,.35+.05*st,.2+.05*st,40+30*st,g);muenzen4(-1.05,-1.4,.16,.25+.05*st,.14+.05*st,25+20*st,g) if st>1 else 0;s=[1.0,1.12,1.25,1.4,1.52][st-1];z=.12+h;sockelp(g,0,.4,z-.02,.55,gelbn);strahl(g,0,.4,z+.18,.38,.6*s,.4);kiste4(leer(T(0,.4,z+.42),g),s)
    if st>1:S(64);[(drehk([(.16,.1),(.13,.3),(.05,.36)],nacht,12,.01,g,T(k*1.75,-.6,0)),kugel((k*1.75,-.6,.52),.15,pink,g,n=16),torus(.22,.018,cyan,g,T(k*1.75,-.6,.52),26,6)) for k in(-1,1)]
    if st>2:S(65);[neon(g,[(k*1.75,-.6,.85+.0),(k*1.75,-.6,.62)],cyan,.015) for k in(-1,1)];[tur(g,k*1.55,1.05,6,.34,.12,1.2+.2*st,.86,(petrol,violett)[k>0],cyan,2) for k in(-1,1)]
    if st>3:S(66);[lat4(k*.62,-1.85,1.0,g,gelbn) for k in(-1,1)];[drohne(g,p,m) for p,m in(((-1.35,-.5,2.15),pink),((1.45,-.4,2.5),pink))];kp=leer(T(0,.4,z+.1),g);[neon(kp,[(1.2*cos(t)*cos(a_),1.2*cos(t)*sin(a_),1.0*sin(t)**.8) for t in np.linspace(0,.95,8)],(cyan,pink)[i%2],.03) for i,a_ in enumerate(np.arange(pi/4,6.4,pi/2))];[kugel((1.2*cos(.95)*cos(a_),1.2*cos(.95)*sin(a_),.86),.08,gelbn,kp,n=12) for a_ in np.arange(pi/4,6.4,pi/2)]
    if st>4:S(67);bahn5(g,z-.3,1.85,0,.4,0)
@geb
def farm(st):# Vertikale Farm im Glasturm, Wahrzeichen: Apfel
    S(71);platz4(2.6,st,gruenn,cyan);g=leer(VIERTEL);n=[2,3,4,5,5][st-1];r=[.78,.84,.9,.94,1.0][st-1];x0=-.55 if st>1 else 0;S(72);z=.12;gr=[mat(c,0,.7,.4,6,.5,'#d0ff90',.5,'#042008',.2) for c in('#4fb83a','#2f9a4a','#8acc34')]
    drehk([(r*.3,z),(r*.3,z+.62*n+.2)],chrom,20,0,g,T(x0,.5,0))
    for i in range(n):# Terrassen mit Pflanzen und Pflanzlicht
        q=r*(1.12-.06*i);drehk([(q*.6,z),(q,z+.03),(q*1.06,z+.12),(q*1.02,z+.2),(q*.6,z+.2)],weiss,40,.015,g,T(x0,.5,0));torus(q*1.06,.022,(gruenn,pink)[i%2],g,T(x0,.5,z+.13),56,6);k=17
        for j in range(k):a=-pi-.15+j*(pi+.3)/(k-1);ton(kugel((x0+q*.86*cos(a),.5+q*.86*sin(a),z+.27),.12+U(0,.045),gr[(i+(j//3))%3],g,(1,1,.95),9),U(.9,1.3))
        kugeln([(x0+q*.97*cos(a),.5+q*.97*sin(a),z+.28+U(-.03,.06),.042) for a in np.arange(-pi,0,.3)],.04,(rot,gelbn,pink)[i%3],g);torus(q*.8,.02,pinkf,g,T(x0,.5,z+.57),44,6);z+=.62
    drehk([(r*.6,z),(r*.8,z+.04),(r*.84,z+.12),(r*.5,z+.16)],nacht,40,.015,g,T(x0,.5,0));torus(r*.84,.025,gruenn,g,T(x0,.5,z+.09),50,6);s=[.62,.7,.76,.86,1.0][st-1];strahl(g,x0,.5,z+.16,.24,.42*s,.36);apfel(g,T(x0,.5,z+.38,0,.08,0,s));torus(.72*s,.022,pink,g,T(x0,.5,z+.4+.45*s,.25,.12,0),44,6)
    def beet4(x,y,l):
        Netz().box((x,y,.24),(l,.38,.22)).ob(weiss,.04,2,True,g);Netz().box((x,y-.195,.24),(l*.9,.02,.04)).ob(gruenn,.004,1,True,g);[ton(kugel((x-l/2+.16+i*.24,y,.42),.13,gr[i%3],g,(1,1,.85),10),U(1,1.4)) for i in range(int((l-.1)/.24))];neon(g,[(x-l/2,y,.3),(x-l/2,y,.75),(x+l/2,y,.75),(x+l/2,y,.3)],pinkf,.022)
    S(73);beet4(.5,-1.75,1.5);beet4(1.35,-1.05,1.3) if st>1 else 0
    if st>1:# Ernteroboter
        q=leer(T(-1.4,-1.25,.12,0,0,.3),g);Netz().box((0,0,.28),(.5,.4,.3)).ob(gelbm,.06,3,True,q);[drehk([(.1,-.06),(.12,0),(.1,.06)],schwarz,16,.01,q,T(a*.2,b*.2,.1,pi/2,0,0)) for a in(-1,1) for b in(-1,1)];kugel((0,-.2,.32),.07,cyan,q,(1.6,.5,1),12);rohr([(.12,0,.42),(.2,-.05,.75),(.42,-.15,.62)],.035,chrom,8,q);kugel((.42,-.15,.56),.07,rot,q,n=12)
    if st>2:S(75);r2=.52;H=1.5+.2*(st-3);drehk([(r2,.12),(r2,H),(r2*.7,H+.25),(1e-4,H+.34)],glasn,32,0,g,T(1.35,.75,0));[torus(r2*1.02,.024,m,g,T(1.35,.75,z_),40,6) for z_,m in((.16,cyan),(H*.5,cyan),(H,pink))];[busch(1.35,.75,.42,gr[i],leer(T(0,0,.3+.55*i),g)) for i in range(2)]
    if st>3:S(77);[lat4(x,-1.1 if x<0 else -1.75,1.05,g,gruenn) for x in(-.55,1.65)];[drohne(g,p,gruenn) for p in((.55,-.6,1.75),(1.3,-.2,2.7))];tur(g,-1.95,.75,6,.3,.12,1.6,.86,petrol,gruenn,2)
    if st>4:S(78);bahn5(g,z-1.1,1.6,x0*.6,.5,6)
gelbm=mat('#ffb51f',.1,.35,.05,8,.4,'#fff0b0',.5,'#3a1c02',.05,coat=.4)
@geb
def brunnen(st):# Schwebendes Wasser, Wahrzeichen: Herz
    S(81);platz4(2.35,st,cyan,pink);e=leer(VIERTEL);R=[1.2,1.3,1.4,1.45,1.5][st-1];S(82);drehk([(R+.2,.1),(R+.24,.35),(R+.12,.48),(R-.06,.46),(R-.08,.2)],weiss,56,.02,e);torus(R+.235,.03,cyan,e,T(0,0,.33),70,6);drehk([(1e-4,.38),(R-.05,.38)],wasser,56,0,e);[torus(q,.02,cyanf,e,T(0,0,.39),56,6) for q in(R*.4,R*.62,R*.84)];drehk([(.5,.3),(.4,.55),(.22,.62),(.16,1.0),(.3,1.1),(.34,1.18)],nacht,32,.015,e);[torus(q,.022,pink,e,T(0,0,z),30,6) for q,z in((.41,.55),(.33,1.13))]
    n=[4,6,6,8,8][st-1]
    for i in range(n):# Wasserbögen und Tropfen
        a=(i+.5)*2*pi/n;r1=R*.82;rohr([(r1*cos(a),r1*sin(a),.4),(r1*.95*cos(a),r1*.95*sin(a),.95),(r1*.6*cos(a),r1*.6*sin(a),1.32),(.28*cos(a),.28*sin(a),1.12)],.042,wasser2,8,e)
    s=[.7,.82,.92,1.08,1.28][st-1];z=1.18;strahl(e,0,0,z,.26,.55*s,.5);herz2(e,T(0,0,z+.4+.62*s,0,0,0,s));zh=z+.4+.6*s
    if st>1:[(torus(q*s,.05,wasser2,e,T(0,0,zh+dz,a_,b_,0),60,8)) for q,dz,a_,b_ in((.9,-.05,.3,.15),(1.12,.0,-.25,.2))[:1 if st<3 else 2]]
    if st>2:S(84);[(drehk([(.24,.1),(.18,.22),(.1,.28)],nacht,16,.01,e,T(k*1.75,-.65,0)),kugel((k*1.75,-.65,.62),.24,wasser2,e,n=24),torus(.32,.018,pink,e,T(k*1.75,-.65,.62,.4,0,0),32,6)) for k in(-1,1)]
    if st>3:S(85);[platte2d([(k*1.62,0),(k*1.95,0),(k*2.0,1.3),(k*1.55,2.4),(k*1.45,2.35),(k*1.72,1.3)],.22,weiss,.03,e,T(0,.85,.1)) for k in(-1,1)];[neon(e,[(k*1.96,.73,.15),(k*2.01,.73,1.4),(k*1.56,.73,2.5)],cyan,.03) for k in(-1,1)];[lat4(k*1.0,-1.75,1.05,e) for k in(-1,1)];[baum4(e,k*1.0,1.75,.8,i) for i,k in enumerate((-1,1))]
    if st>4:S(86);bahn5(e,zh-1.15,2.0,0,0,2)
def muenze4(par,M):e=leer(M,par);muenze(e,Matrix.Identity(4),gold,gelbn);torus(1.05,.034,cyan,e,T(rx=pi/2),60,6);torus(1.15,.018,pink,e,T(rx=pi/2),60,6)
@geb
def bank(st):# Börsenturm, Wahrzeichen: Goldmünze
    S(91);platz4(2.5,st,gelbn,cyan);g=leer(VIERTEL);w=[2.0,2.2,2.4,2.5,2.5][st-1];h=[.9,1.0,1.05,1.1,1.15][st-1];S(92);kasten(g,0,.5,.12,w,1.5,h,weiss,gelbn,8,2,1.0);nt(g,T(0,-.25,.12),.66,h*.78);z=.12+h
    H=[.3,.7,1.05,1.35,1.5][st-1]
    for k,q in((-1,.86),(0,1.0),(1,.86)):# drei Säulentürme wie Münzstapel
        if k and st<2:continue
        hh=H*(q if k==0 else .62);r=.52 if k==0 else .36;x=k*.88;drehk([(r*.92,z),(r*.92,z+hh)],schwarz,36,0,g,T(x,.55,0));c=int(hh/.2)
        for i in range(c):y=z+hh*(i+.5)/c;drehk([(r*.96,y-.055),(r,y-.035),(r,y+.035),(r*.96,y+.055)],gold,40,.005,g,T(x,.55,0))
        torus(r*1.0,.024,cyan if k==0 else pink,g,T(x,.55,z+hh+.01),40,6)
    z+=H;s=[.7,.78,.84,.94,1.1][st-1];sockelp(g,0,.55,z,.34,gelbn);strahl(g,0,.55,z+.2,.24,.5*s,.45);muenze4(g,T(0,.5,z+.36+1.02*s,0,0,0,s*.92));S(93);muenzen4(1.45,-1.35,.16,.3+.03*st,.2+.04*st,40+20*st,g)
    if st>1:tafel4(g,T(-1.5,-1.0,.72,0,0,.25),.8,.55,1,cyan);rohr([(-1.5,-.95,.1),(-1.5,-.95,.45)],.05,chrom,8,g,None,1)
    if st>2:S(94);tafel4(g,T(0,-.33,.12+h+.16,-.15,0,0),1.5,.24,3,gelbn);[drehk([(.11,.17),(.11,.26),(.09,.28)],gold,18,.005,g,T(.45+.0*i,-1.75,.0+.1*i)) for i in range(4)];[drehk([(.11,.17),(.11,.26),(.09,.28)],gold,18,.005,g,T(.75,-1.7,.1*i)) for i in range(2)]
    if st>3:S(95);[tur(g,k*1.85,.7,6,.32,.12,1.75,.86,(violett,petrol)[k>0],(pink,cyan)[k>0],2) for k in(-1,1)];[lat4(k*.8,-1.55,1.05,g,gelbn) if k<0 else lat4(1.95,-.7,1.05,g,gelbn) for k in(-1,1)];flug(g,(-1.8,-.35,2.45),.35,2,.9)
    if st>4:S(96);bahn5(g,z-.3,1.7,0,.5,0)
def trichter4(par,M,s=1):# Megafon mit Schallringen
    e=leer(M@T(s=s),par);rohr([(0,.1,0),(0,.3,.35),(0,.2,.7),(0,-.05,.9)],.07,chrom,10,e);k=T(0,-.03,.9,1.15,0,0);drehk([(.08,0),(.1,.12),(.2,.38),(.42,.56),(.6,.62),(.58,.66),(.38,.58),(.16,.4)],violett,36,0,e,k);torus(.6,.035,pink,e,k@T(0,0,.64),50,6);torus(.42,.018,cyan,e,k@T(0,0,.585),44,6);drehk([(.15,.38),(1e-4,.36)],cyan,20,0,e,k);return e,k
@geb
def radio(st):# Sendeturm, Wahrzeichen: Horn
    S(101);platz4(2.35,st,pink,cyan);g=leer(VIERTEL);H=[1.7,2.15,2.55,2.9,3.15][st-1];S(102);drehk([(1.0,.12),(1.05,.25),(.95,.7),(.6,.95),(.3,1.02)],nacht,44,.02,g,T(0,.45,0));fen4(g,[(T(.99*cos(a),.45+.99*sin(a),.5,-.1,0,a+pi/2),.19,.24) for a in np.arange(-pi,.1,.27) if abs(a+pi/2)>.32],.95);torus(1.05,.03,pink,g,T(0,.45,.26),60,6);nt(g,T(0,-.48,.12),.46,.6)
    for k in range(3):a=-pi/2+pi/3+k*2*pi/3;rohr([(.72*cos(a),.45+.72*sin(a),.85),(.3*cos(a),.45+.3*sin(a),1.5),(.2*cos(a),.45+.2*sin(a),H)],lambda t:.1-.03*t,weiss,10,g)
    drehk([(.13,.9),(.11,H)],cyan,20,0,g,T(0,.45,0))
    for i,z in enumerate(np.arange(1.25,H-.1,.38)):torus(.42-.05*min(i,4),.03,(pink,cyan)[i%2],g,T(0,.45,z),40,6)
    drehk([(.25,H-.05),(.62,H+.08),(.68,H+.18),(.6,H+.3),(.3,H+.34)],weiss,40,.015,g,T(0,.45,0));torus(.685,.026,cyan,g,T(0,.45,H+.18),50,6);fen4(g,[(T(.64*cos(a),.45+.64*sin(a),H+.25,.4,0,a+pi/2),.12,.06) for a in np.arange(-pi,.1,.24)],1);s=[.85,.95,1.02,1.15,1.28][st-1];e,k=trichter4(g,T(0,.5,H+.28),s)
    if st>1:[torus(.42+.2*i,.024,(pink,cyan,lila)[i],e,k@T(0,0,.84+.2*i),50,6) for i in range(min(3,st-1))]
    if st>1:S(103);q=leer(T(1.5,-.75,0,0,0,-.3),g);drehk([(.2,.1),(.1,.25),(.06,.6)],nacht,14,.01,q);d=leer(T(0,0,.75,.95,0,0),q);drehk([(.03,0),(.25,.05),(.42,.18),(.4,.2),(.24,.08),(1e-4,.04)],weiss,32,0,d);torus(.42,.02,cyan,d,T(0,0,.19),40,6);rohr([(0,0,.05),(0,0,.4)],.016,chrom,6,d,None,1);kugel((0,0,.42),.05,pink,d,n=10)
    if st>2:S(104);tafel4(g,T(-1.5,-.85,.7,0,0,.25),.72,.5,0,pink);rohr([(-1.5,-.8,.1),(-1.5,-.8,.45)],.05,chrom,8,g,None,1);rohr([(.3,.75,H+.3),(.3,.75,H+1.75)],.028,chrom,7,g,None,1);kugel((.3,.75,H+1.8),.08,pink,g,n=12)
    if st>3:S(105);[lat4(k_*.72,-1.6,1.05,g,pink) for k_ in(-1,1)];[(rohr([(k_*1.55,1.0,.1),(k_*1.55,1.0,2.1)],lambda t:.09-.05*t,weiss,8,g,None,1),kugel((k_*1.55,1.0,2.15),.1,cyan,g,n=14),[torus(.16-.03*i,.018,pink,g,T(k_*1.55,1.0,1.1+.35*i),24,6) for i in range(3)]) for k_ in(-1,1)];drohne(g,(-1.2,-.3,2.2))
    if st>4:S(106);bahn5(g,H*.72,1.6,0,.45,4)
@geb
def kino(st):# Autokino für Flugautos, Wahrzeichen: Filmrolle
    S(111);platz4(2.6,st,lila,pink);g=leer(VIERTEL);b=[1.05,1.22,1.36,1.48,1.54][st-1];h=[1.25,1.45,1.62,1.75,1.85][st-1];y=1.0;zc=.55+h/2;S(112);Netz().box((0,y+.35,.12+h*.45),(b*1.5,.6,h*.9)).ob(nacht,.06,2,True,g);[platte2d([(k*b*.5,0),(k*b*.95,0),(k*b*.72,.6),(k*b*.5,.6)],.3,weiss,.03,g,T(0,y+.1,.1)) for k in(-1,1)]
    def flae(b_,z0,z1,off,m,dick=.0,n=24):# gewölbte Leinwand
        v=[(x,y-.1-off+.0-.28*(x/b)**2,z) for x in np.linspace(-b_,b_,n) for z in(z0,z1)];return Netz().add(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n-1)]).ob(m,0,1,True,g)
    Yk=lambda x,o=0:y-.1-o-.28*(x/b)**2;o_=flae(b+.12,zc-h/2-.1,zc+h/2+.1,-.03,schwarz);o_.modifiers.new('s','SOLIDIFY').thickness=.12;him=leucht('#2a1a8a',1.0);him.node_tree.nodes['Emission'];n_=him.node_tree;tc=n_.nodes.new('ShaderNodeTexCoord');sx=n_.nodes.new('ShaderNodeSeparateXYZ');n_.links.new(tc.outputs['Generated'],sx.inputs[0]);cr=n_.nodes.new('ShaderNodeValToRGB');n_.links.new(sx.outputs[2],cr.inputs[0]);k=cr.color_ramp.elements;k[0].color=(*lin('#ff5a9a'),1);k[0].position=.25;k[1].color=(*lin('#2a1c9c'),1);k[1].position=.95;q=k.new(.55);q.color=(*lin('#8a2ad0'),1);n_.links.new(cr.outputs[0],n_.nodes['Emission'].inputs[0]);flae(b,zc-h/2,zc+h/2,.04,him)
    R_=h*.27;D=[(R_*cos(t),R_*sin(t)) for t in np.linspace(0,2*pi,30)][:-1];sz=zc-.02;platte2d(D,.02,gelbn,0,g,T(0,Yk(0,.07),sz));[Netz().box((0,Yk(0,.09),sz-R_*(.15+.24*i)),(R_*2.1,.02,.03+.014*i)).ob(him,0,1,True,g) for i in range(4)]
    S(7);HP=[];[Netz().box((x,Yk(x,.1),zc-h/2+.02+hh/2),(b*.13,.02,hh)).ob(schwarz,0,1,True,g) for x,hh in[(b*(-.9+.15*i),h*(.14+.05*((i*5)%4)*(.4+abs(i-6)/7))) for i in range(13)]];kugeln([(U(-b*.9,b*.9),Yk(0,.07)-.28*.4,zc+U(h*.2,h*.46),.018) for _ in range(16)],.018,weissn,g)
    for z_,m in((zc-h/2-.1,pink),(zc+h/2+.1,cyan)):neon(g,[(x,Yk(x,.1),z_) for x in np.linspace(-b-.12,b+.12,20)],m,.04)
    [neon(g,[(k*(b+.12),Yk(b+.12,.1),zc-h/2-.1),(k*(b+.12),Yk(b+.12,.1),zc+h/2+.1)],lila,.04) for k in(-1,1)];S(113)
    for j in range([1,1,2,2,2][st-1]):# Zuschauer in schwebenden Autos
        for i,x in enumerate((-.95,0,.95) if j==0 else(-.5,.5)):M=T(x,-.62-.85*j,.38,0,0,pi/2);auto(M,FARB[(i+3*j)%7],g,.88);torus(.3,.016,cyan,g,T(x,-.62-.85*j,.19,s=(.8,1.3,1)),30,6)
    z=zc+h/2+.1;s=[.6,.68,.76,.86,1.0][st-1];sockelp(g,0,y+.1,z,.3,pink);r_=leer(T(0,y+.05,z+.3+.86*s,pi/2,0,0,s),g);drehk([(.8,-.09),(.86,-.07),(.86,.07),(.8,.09)],chrom,48,.015,r_);[torus(.87,.036,m,r_,T(0,0,q),60,6) for m,q in((pink,.05),(cyan,-.05))];[drehk([(.2,-.12),(.2,.12)],schwarz,22,0,r_,T(.5*cos(a),.5*sin(a),0)) for a in np.arange(0,6.2,2*pi/5)];[torus(.2,.03,cyan,r_,T(.5*cos(a),.5*sin(a),.12),24,6) for a in np.arange(0,6.2,2*pi/5)];kugel((0,0,.1),.12,gelbn,r_)
    if st>1:S(114);[tafel4(g,T(k*(b+.52),.35,1.0,0,0,k*.25),.4,.85,3 if k<0 else 0,pink) for k in(-1,1)];[rohr([(k*(b+.52),.42,.1),(k*(b+.52),.42,.55)],.05,chrom,8,g,None,1) for k in(-1,1)]
    if st>2:[lat4(k*1.9,-.75,1.05,g,lila) for k in(-1,1)]
    if st>3:S(115);[tur(g,k*(b+.45),y+.45,6,.34,.12,2.1,.86,violett,pink,2) for k in(-1,1)];drohne(g,(-1.5,-.4,2.5))
    if st>4:S(116);bahn5(g,z+.12,1.75,0,y+.05,5)
@geb
def festung(st):fest.d(st)
@geb
def bauplatz(st):
    S(131);platz4(2.35,1);e=leer(VIERTEL);Q=[(-1.5,-1.3),(1.5,-1.3),(1.5,1.4),(-1.5,1.4)];[(drehk([(.1,.1),(.06,.2),(.05,.75)],weiss,10,.01,e,T(x,y,0)),kugel((x,y,.8),.08,gelbn,e,n=12)) for x,y in Q];[neon(e,[(*a,z),(*b,z)],m,.018) for a,b in zip(Q,Q[1:]+Q[:1]) for z,m in((.35,pink),(.6,cyan))]
    gt=holo('#28b4ff',1.3,.1);[neon(e,p,cyan,.018) for p in([(-.9,-.3,.2),(-.9,-.3,1.7),(.5,-.3,1.7),(.5,-.3,.2)],[(-.9,.9,.2),(-.9,.9,1.7),(.5,.9,1.7),(.5,.9,.2)],[(-.9,-.3,1.7),(-.9,.9,1.7)],[(.5,-.3,1.7),(.5,.9,1.7)],[(-.9,-.3,.95),(.5,-.3,.95)])];Netz().box((-.2,.3,.95),(1.36,1.16,1.46)).ob(gt,0,1,True,e);Netz().box((-.2,.3,.38),(1.4,1.2,.42)).ob(nacht,.04,2,True,e);[Netz().box((x,y_,z),(.42,.3,.2)).ob(m,.03,2,True,e) for x,y_,z,m in((1.0,-.8,.27,weiss),(1.05,-.4,.27,violett),(1.0,-.62,.47,weiss))]
    p=(-.3,-.1,2.35);drohne(leer(T(*p,0,0,0,2.0),e),(0,0,0));[neon(e,[(p[0]+x*.25,p[1],p[2]-.1),(p[0]+x*.3,p[1],1.98)],weissn,.01) for x in(-1,1)];Netz().box((p[0],p[1],1.9),(.8,.35,.16)).ob(weiss,.03,2,True,e);r=leer(T(1.0,.55,.12),e);drehk([(.24,0),(.2,.2),(.1,.26)],gelbm,18,.01,r);rohr([(0,0,.2),(.05,0,1.0),(-.35,-.1,1.35),(-.62,-.15,1.05)],.06,gelbm,10,r,None,1);kugel((-.62,-.15,1.0),.09,weissn,r,n=12)
SK={('dojo',5):.95,('radio',5):.96,('bank',5):.97,('dojo',4):.98}
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);platz4(2.5,st,lila,pink);g=leer(VIERTEL);S(122);wk.kammer(g,wk.ph(st),wk.pal(wand=nacht,wand2=schwarz,rahmen=pink,rand=cyan,dach=violett,fenster=cyanf,tuer=schwarz,holz=schwarz,stoff=violett,licht=weissn,kugel=mat('#12c4ff',0,.05,0,5,0,None,0,var=0,coat=1,emi='#12c4ff',es=1.1),auge=cyan,ring=cyan,z0=.135))
def setze(f,st,M=None):
    sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st);kit._st.ob(fels_,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
LICHTW=dict(sonne=3.0,himmel=.5,hc=('#7f8dff','#ffc4dc'),rand=2.0)
def haupt(G,setze,FL,prae,fj,kw,bod):
    if sys.argv[1]=='punkte':# Laternen als Lichtpunkte fürs Dorf
        import json;out={}
        for n in G:
            for q in(1,2,3,4,5):
                if n=='bauplatz':continue
                [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];FL.clear();setze(G[n],q);bpy.context.view_layer.update();L=[]
                for x,y,z,s_,par in FL:v=(par.matrix_world if par else Matrix.Identity(4))@V((x,y,z));L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),s_])
                if L:out[f'{n}_{q}']=L
        json.dump(out,open(fj,'w'),separators=(',',':'));print(len(out));sys.exit()
    import time;t0_=time.time();nm=sys.argv[1];PR=int(sys.argv[3]) if len(sys.argv)>3 else 16;W=int(sys.argv[4]) if len(sys.argv)>4 else 400;tr='t' in sys.argv[5:]
    ST=[int(x) for x in sys.argv[2].split(',')];NM=list(G) if nm=='alle' else nm.split(',')
    for nm in NM:
        for st in ST:
            if nm=='bauplatz' and st>1 and len(ST)>1:continue
            [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
            try:setze(G[nm],st)
            except Exception as ex:import traceback;traceback.print_exc();print('FEHLER',nm,st);continue
            o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde if tr else bod,0);o.is_shadow_catcher=tr
            gr=nm=='festung';szene((0,0,2.75 if gr else 1.95),9.4 if gr else 7.7,W,W,PR,aus=f'{prae}_{nm}_{st}.png',richt=RI,trans=tr,**kw);print(nm,st,round(time.time()-t0_),'s',flush=True)
if __name__=='__main__':haupt(G,setze,FL,'n','nfeuer.json',LICHTW,mat('#2b3a6a',0,.8,.4,5))
