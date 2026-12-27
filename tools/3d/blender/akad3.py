# Akademie der Wildnis, drei Entwürfe zur Auswahl (27.12.2026): a = Sternwarte der Ältesten, b = Baum des Wissens, c = Höhle der Zeichen
# python akad3.py a|b|c <stufe 1-4> [Proben] [Breite] [t]   schreibt ak_<x>_<stufe>.png
import sys;import wild;from wild import *
import kit
R2=2**.5
uv=lambda u,d:((u+d)/R2,(u-d)/R2)  # u = nach rechts im Bild, d = zur Kamera hin
tuerkl=leucht('#2affd6',2.1,'#9afff0');ockerl=leucht('#ffa62a',2.0,'#ffe08a');weissl=leucht('#cfe8ff',2.2);rotl=leucht('#ff5a3a',1.8,'#ffb090')
laub1=mat('#2f8f3a',0,.85,.4,5,.3,'#8fe07a',.5,'#062a10',.25);laub2=mat('#4fae3c',0,.85,.4,5,.3,'#b6f08a',.5,'#0a3010',.25)
def menhir(x,y,h,b=.42,d=.3,rz=None,par=None,m=None,kip=.06,tap=.72):
    return Netz().box((0,0,h/2),(b,d,h),None,grau(.12),.03,tap).ob(m or fels_,.07,2,True,par,T(x,y,0,U(-kip,kip),U(-kip,kip),U(0,3.1) if rz is None else rz))
def sternbild(e,P,L,y,s=1,m=None,ml=None):# Sterne (x,z,größe) und Linien auf einer Fläche bei y (lokal), leuchtend
    for x,z,g in P:kugel((x,y,z),.05*g*s,m or blau,e,n=10)
    for a,b in L:rohr([(P[a][0],y,P[a][1]),(P[b][0],y,P[b][1])],.013*s,ml or blauf,5,e,None,1)
# ---------- a) Sternwarte der Ältesten: Steinkreis, in der Mitte ein hoher Monolith, in dem Sternbilder leuchten ----------
def akad_a(st):
    S(151);platz(2.5);H=(1.7,2.4,3.0,3.7)[st-1];B=(.7,.85,.95,1.05)[st-1];D_=.5
    mx,my=uv(-.15,-.45);e=leer(T(mx,my,0,0,0,pi/4))
    Netz().box((0,0,H/2),(B,D_,H),None,grau(.08),.03,.7).ob(stein,.09,2,True,e);Netz().box((0,0,.12),(B*1.5,D_*1.9,.24),None,grau(.1),.03,.9).ob(fels_,.06,2,True,e)
    vorn=lambda z:-(D_/2)*(1-.3*z/H)-.03
    # das große Sternbild: Stufe für Stufe kommen Sterne dazu
    P=[(-.22,.55,1.1),(.05,.95,1.5),(-.12,1.4,1.0),(.2,1.75,1.3),(-.05,2.15,1.0),(.16,2.55,1.6),(-.2,2.85,1.0),(.02,3.25,1.9)];L=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(5,7),(1,3)]
    k=[p for p in P if p[1]<H-.3];
    for i,(x,z,g) in enumerate(k):kugel((x*B,vorn(z),z),.062*g,blau,e,n=10)
    for a,b in L:
        if a<len(k) and b<len(k):rohr([(k[a][0]*B,vorn(k[a][1]),k[a][1]),(k[b][0]*B,vorn(k[b][1]),k[b][1])],.014,blauf,5,e,None,1)
    # Steinkreis
    n=(4,7,10,12)[st-1];S(152)
    for i in range(n):
        a=pi*.25+(i+.5)*2*pi/n;x,y=2.02*cos(a),2.02*sin(a);u,d=(x+y)/R2,(x-y)/R2
        if d>1.45 or abs(u)<.55 and d<0:continue # nach vorn offen, damit man hineinsieht, hinter dem Monolithen frei
        h=U(.85,1.45)*(.8+.07*st);menhir(x,y,h,U(.36,.5),U(.26,.34),a+pi/2)
        if st>3:kristall((x,y,h-.02),.07,.26,blau if i%2 else viol)
    if st>2:# Trilithe: zwei Tore aus drei Steinen
        for q,(u,d) in enumerate(((-1.75,-.75),(1.55,-.95))[:st-2]):
            x,y=uv(u,d);t=leer(T(x,y,0,0,0,pi/4+(.5 if q==0 else -.45)))
            for s in(-1,1):Netz().box((s*.42,0,.85),(.36,.34,1.7),None,grau(.1),.03,.85).ob(fels_,.07,2,True,t)
            Netz().box((0,0,1.83),(1.35,.4,.3),None,grau(.1),.03,.95).ob(stein2,.07,2,True,t)
            if st>3:sternbild(t,[(-.4,1.83,1),(-.1,1.88,1.3),(.2,1.8,1),(.45,1.86,1.2)],[(0,1),(1,2),(2,3)],-.24,1,viol,viol)
    # Lehrplatz: Sitzsteine im Halbkreis, Feuer, Sternkarte aus Leder
    S(153)
    for u,d in((-1.1,.95),(-.45,1.3),(.3,1.35),(1.0,1.05))[:st+1]:x,y=uv(u,d);Netz().box((0,0,.13),(.42,.34,.26),None,grau(.15),.04,.8).ob(stein2,.07,2,True,None,T(x,y,0,0,0,U(0,3)))
    if st>1:x,y=uv(-.05,.55);feuerstelle(x,y,.6,None,16)
    if st>2:# Sternkarte: Leder im Holzreif auf einem Dreibein
        x,y=uv(1.25,.35);k_=leer(T(x,y,0,0,0,pi/4-.5));[stamm((s*.5,q*.2,0),(s*.12,0,1.0),.045,k_,None,False) for s,q in((-1,1),(1,1),(0,-1.6))]
        r_=leer(T(0,-.05,1.38,pi/2-.25,0,0),k_);torus(.5,.045,roh,r_,None,28,8);drehk([(.47,-.012),(.47,.012)],leder,24,0,r_)
        for i,(a,q,g) in enumerate(((.3,.3,1.4),(1.2,.22,1),(2.2,.33,1.1),(3.3,.15,1.5),(4.1,.36,1),(5.2,.28,1.2),(0,0,1.7))):kugel((q*cos(a),q*sin(a),.03),.035*g,ockerl if i%3 else tuerkl,r_,n=8)
    if st>3:# Sehstein: Ring aus Stein, durch den man den Aufgang der Sterne anpeilt
        x,y=uv(-1.45,.45);q=leer(T(x,y,0,0,0,pi/4+.9));Netz().box((0,0,.2),(.7,.4,.4),None,grau(.1),.03,.85).ob(fels_,.06,2,True,q);torus(.42,.13,stein2,q,T(0,0,.92,pi/2,0,0),20,8)
        kristall((mx,my,H+.5),.11,.42,blau);punktlicht((mx+.5,my-.5,H*.6),40,'#3aa8ff',.2);fackel((uv(1.9,.75)[0],uv(1.9,.75)[1],0),1.0);fackel((uv(-2.0,1.0)[0],uv(-2.0,1.0)[1],0),1.0)
    # Wahrzeichen: der Hut mit Quaste, oben auf dem Monolithen
    hut(T(mx,my,H+.02,0,0,.3),None,(.9,1.1,1.3,1.55)[st-1])
    return 5.3,1.45
# ---------- b) Baum des Wissens: alter Riesenbaum mit Plattformen, Hängebrücke und Laternen ----------
def laub(p,s,n=7):
    for i in range(n):q=V(p)+V((U(-.6,.6)*s,U(-.6,.6)*s,U(-.3,.4)*s));ton(kugel(q,s*U(.42,.62),laub1 if i%2 else laub2,None,(1,1,U(.75,.9)),10),U(.8,1.2))
def laterne_b(p,l=.45):
    rohr([p,(p[0],p[1],p[2]-l)],.012,seil,5,None,None,1);z=p[2]-l;drehk([(.03,z),(.085,z-.03),(.085,z-.05)],roh,8,.005,None,T(p[0],p[1],0));kugel((p[0],p[1],z-.13),.075,licht,None,(1,1,1.15),10);drehk([(.07,z-.21),(.07,z-.23),(.02,z-.26)],roh,8,.005,None,T(p[0],p[1],0));punktlicht((p[0],p[1],z-.13),5,'#ffb040',.1)
def deck(x,y,z,r,n=14,par=None,luecke=None):# runde Plattform aus Bohlen, Geländer aus Pfosten und Seil
    N_=Netz()
    for i in range(n):a=i*2*pi/n;N_.box((r*.6,0,0),(r*.86,2*pi*r*.62/n,.06),T(x,y,z,0,0,a),grau(.2),.01)
    N_.ob(roh,.012,1,True,par);drehk([(r*.2,z-.03),(r*.2,z+.035)],roh,10,0,par,T(x,y,0));Q=[]
    for i in range(n):
        a=(i+.5)*2*pi/n
        if luecke and any(abs((a-l+pi)%(2*pi)-pi)<.42 for l in luecke):
            if Q:rohr(Q,.017,seil,5,par,None,1);Q=[]
            continue
        p=(x+r*.98*cos(a),y+r*.98*sin(a));stamm((*p,z),(*p,z+.42),.03,par,None,False);Q.append((*p,z+.38))
    if len(Q)>1:rohr(Q,.017,seil,5,par,None,1)
def akad_b(st):
    S(161);platz(2.6);x0,y0=uv(-.9,-.3);H=(2.3,3.0,3.5,3.9)[st-1];r0=(.36,.46,.54,.6)[st-1]
    ton(rohr([(x0,y0,-.05),(x0+.07,y0+.04,H*.35),(x0-.06,y0+.07,H*.7),(x0+.02,y0,H)],lambda t:r0*(1-.5*t)*(1+.05*sin(t*15)),roh,12),.82)
    for i in range(8):a=i*.8+U(-.15,.15);l=r0*U(2.1,2.9);rohr([(x0+r0*.45*cos(a),y0+r0*.45*sin(a),.6),(x0+l*.55*cos(a),y0+l*.55*sin(a),.2),(x0+l*cos(a+.3),y0+l*sin(a+.3),-.03)],lambda t:r0*.45*(1-t)+.03,roh,8)
    # Äste mit Laub, die Krone lässt die Plattformen frei
    S(162);A=[(.6,1.5,.78),(1.9,1.35,.9),(3.0,1.45,.7),(4.1,1.25,.86),(5.2,1.5,.74),(2.5,1.0,.98),(.1,1.05,.96)][:3+st];E=[]
    for a,l,t in A:
        z=H*t;p=(x0+l*cos(a),y0+l*sin(a),z+.55*l);rohr([(x0,y0,z-.15),(x0+l*.5*cos(a),y0+l*.5*sin(a),z+.12*l),p],lambda q:r0*.38*(1-q)+.04,roh,8);laub(p,.62+.07*st,5+st);E.append(p)
    laub((x0,y0,H+.25),.8+.1*st,7+2*st)
    # am Fuß: Lehrtafeln und Sitzstämme
    S(163);x,y=uv(.55,1.35);wild.tafel(x,y,.9,pi/4);[stamm((uv(u,d)[0]-.3,uv(u,d)[1],.14),(uv(u,d)[0]+.3,uv(u,d)[1],.14),.14) for u,d in((-.6,1.7),(-1.5,1.2))[:st]]
    z1=1.45
    if st>1:# erste Plattform rund um den Stamm, mit Leiter
        bw=math.atan2(*(uv(1.72,.3)[1]-y0,uv(1.72,.3)[0]-x0));lw=math.atan2(-1,1);deck(x0,y0,z1,1.08,16,None,[lw]+([bw] if st>2 else []))
        for i in range(6):a=i*pi/3+.3;stamm((x0+r0*.9*cos(a),y0+r0*.9*sin(a),z1-.7),(x0+.9*cos(a),y0+.9*sin(a),z1-.04),.045,None,None,False)
        lx,ly=x0+1.06*cos(lw),y0+1.06*sin(lw);fx,fy=x0+1.8*cos(lw),y0+1.8*sin(lw);s_=V((-sin(lw),cos(lw),0))*.2
        for k in(-1,1):stamm(V((fx,fy,0))+k*s_,V((lx,ly,z1+.3))+k*s_,.035,None,None,False)
        for i in range(1,7):t=i/7.2;p=V((fx,fy,0)).lerp(V((lx,ly,z1+.3)),t);stamm(p-s_*1.15,p+s_*1.15,.025,None,None,False)
        a=2.3;wild.tafel(x0+.75*cos(a),y0+.75*sin(a),.55,pi/4);laterne_b((E[0][0],E[0][1],E[0][2]-.35),.5)
    if st>2:# zweite Plattform auf einem alten Stamm, Hängebrücke dazwischen
        x2,y2=uv(1.72,.3);z2=1.75;ton(drehk([(.26,0),(.2,z2*.5),(.17,z2)],roh,10,.015,None,T(x2,y2)),.8);wickel((x2,y2,z2-.35),.19)
        deck(x2,y2,z2,.62,10,None,[bw+pi]);[stamm((x2+.15*cos(a),y2+.15*sin(a),z2-.5),(x2+.6*cos(a),y2+.6*sin(a),z2-.04),.035,None,None,False) for a in(0,2.1,4.2)]
        a=V((x0+1.08*cos(bw),y0+1.08*sin(bw),z1+.03));b=V((x2-.62*cos(bw),y2-.62*sin(bw),z2+.03));d=(b-a);q=V((-d.y,d.x,0)).normalized()*.2;N_=Netz();n_=9
        kurve=lambda t,h=0:a.lerp(b,t)+V((0,0,-.22*4*t*(1-t)+h))
        for i in range(n_):p=kurve((i+.5)/n_);N_.box((0,0,0),(d.length/n_*.8,.46,.04),T(p.x,p.y,p.z,0,-math.atan2(d.z,d.xy.length),math.atan2(d.y,d.x)),grau(.2),.008)
        N_.ob(roh,.01,1)
        for k in(-1,1):rohr([kurve(t,.4)+k*q*1.1 for t in np.linspace(0,1,7)],.016,seil,5,None,None,2);rohr([kurve(t,-.02)+k*q for t in np.linspace(0,1,7)],.014,seil,5,None,None,2);[rohr([kurve(t,.4)+k*q*1.1,kurve(t,0)+k*q],.008,seil,4,None,None,1) for t in np.linspace(.12,.88,6)]
        [laterne_b((p[0],p[1],p[2]-.3),.4+.1*i) for i,p in enumerate(E[1:3])];laterne_b(tuple(kurve(.5,-.03)-q),.3);[laterne_b((x0+1.0*cos(w),y0+1.0*sin(w),z1-.03),.32) for w in(lw-.75,lw+.9)]
        if st<4:pfahl(x2+.3,y2+.3,.55,.05,None,.02,z2);hut(T(x2+.3,y2+.3,z2+.57,0,0,.3),None,.85)
    if st>3:# Ausguck mit dem Hut als Dach, Laternen, leuchtende Früchte des Wissens
        [stamm((x2+.42*cos(a),y2+.42*sin(a),z2),(x2+.36*cos(a),y2+.36*sin(a),z2+.95),.04,None,None,False) for a in(pi/4+i*pi/2 for i in range(4))]
        hut(T(x2,y2,z2+.93,0,0,pi/4),None,2.15);kristall((x2,y2,z2+1.5),.09,.34,blau);[laterne_b((p[0],p[1],p[2]-.3),.45) for p in E[3:6]]
        S(164);[kristall((x0+U(-1.2,1.2),y0+U(-1.2,1.2),H+U(-.3,.9)),.07,.24,blau) for _ in range(7)];fackel((uv(1.9,1.3)[0],uv(1.9,1.3)[1],0),1.0);punktlicht((x0+.6,y0-.6,z1+.9),14,'#ffb040',.2)
    # das Wilde: bemalte Bänder am Stamm, Trommel, Felle, Totem, Schädel, Stoßzähne (damit sich die Wildnis klar vom Königreich abhebt)
    S(166);rs=lambda z:r0*(1-.5*z/H)+.02;[torus(rs(z),.04,m_,None,T(x0+.03,y0+.02,z),24,8) for z,m_ in((.85,rot),(.97,tuerk),(1.09,ocker))[:st]]
    if st>1:
        tx,ty=uv(1.3,1.75);trommel((tx,ty,0),.27,.4);fz=uv(-.9,1.5)
        for k in(-1,1):# Felle am Geländer
            w=lw+k*1.25;platte2d([(-.24,0),(-.3,-.28),(-.17,-.52),(0,-.6),(.17,-.52),(.3,-.28),(.24,0)],.03,leder if k<0 else weissf,.01,None,T(x0+1.12*cos(w),y0+1.12*sin(w),z1+.36,0,0,w+pi/2))
    if st>2:
        tx,ty=uv(-2.1,.45);totem(tx,ty,1.4,None,pi/4);schaedel(T(x2+.2,y2-.2,z2-.62,0,0,pi/4,.42),None,.9)
        for i in range(5):a=i*1.26;platte2d([(-.035,0),(-.05,.22),(0,.34),(.05,.22),(.035,0)],.012,(rot,tuerk,ocker)[i%3],.004,None,T(x2+.5*cos(a),y2+.5*sin(a),z2+.42,0,.5,a)) # Federn am Ausguck
    if st>3:
        for k in(-1,1):p=V((*uv(-.9+k*.52,1.62),0));rohr([p,p+V((k*.16*-.7,k*.16*-.7,.75))+V((-.05*k,.05*k,0)),p+V((-k*.33,-k*.33,1.45))],lambda t:.13*(1-t)+.02,knochen,10) # Stoßzähne als Tor vor der Leiter
        feuerstelle(*uv(.15,2.0),.55,None,14)
    return 5.3,1.45
# ---------- c) Höhle der Zeichen: Felsdach mit leuchtenden Malereien, Stufen hinauf ----------
def akad_c(st):
    S(171);platz(2.5);g=(.62,.78,.9,1.0)[st-1];cx,cy=uv(0,-.75);M0=T(cx,cy,0,0,0,pi/4);f=Feld()
    f.e((cx,cy,1.15*g),(2.15*g,1.05*g,2.65*g),(0,0,pi/4),.2,0,0)
    for u,d,z,r in((-1.5,-.7,.5,(.95,.8,1.2)),(1.45,-.6,.6,(1.0,.8,1.45)),(.5,-1.0,2.6,(1.0,.7,.95)),(-.8,-.9,2.0,(.9,.7,1.0))):x,y=uv(u*g,d*g-.0);f.e((x,y,z*g),tuple(q*g for q in r),(U(-.2,.2),U(-.2,.2),pi/4),.3,0,0)
    hx,hy=uv(0,-.75+.95*g);RH=(1.5*g,.9*g,1.95*g);HZ=1.2*g;f.e((hx,hy,HZ),RH,(0,0,pi/4),.12,1,0)
    lo=[cx-2.9*g,cy-2.9*g,0];hi=[cx+2.9*g,cy+2.9*g,4.2*g];o=f.netz(lo,hi,.06,fels_,glatt=False);q=o.modifiers.new('d','DECIMATE');q.ratio=.1;q=o.modifiers.new('b','BEVEL');q.width=.02;q.segments=1;q.limit_method='ANGLE'
    # Punkt auf der Rückwand der Nische: a = waagrecht, b = senkrecht, jeweils -1 bis 1
    def wand(a,b,ein=.95):
        sx,sz=a*.8,b*.8;sy=math.sqrt(max(.02,1-sx*sx-sz*sz));p=V((RH[0]*sx,RH[1]*sy,RH[2]*sz))*ein;return T(hx,hy,HZ,0,0,pi/4)@p
    linie=lambda P,m,r=.022:rohr([wand(a,b) for a,b in P],r,m,5,None,None,3)
    punkt=lambda a,b,m,r=.045:kugel(wand(a,b),r,m,None,(1,1,1),8)
    # Boden der Nische und Stufen
    S(172);e=leer(M0);Netz().prisma([(-1.25*g,-1.6*g+.75),(1.25*g,-1.6*g+.75),(1.4*g,-.2*g),(-1.4*g,-.2*g)],0,.42*g,.96,grau(.08)).ob(stein2,.05,2,True,e)
    for i in range(1+min(st,3)-1):Netz().box((0,-1.6*g+.75-.2-.3*i,.14*g*(2.2-i)-.02),(1.5*g-.3*i,.34,.28*g*(1.1-.33*i)+.04),None,grau(.1),.02).ob(fels_,.05,2,True,e)
    # Malereien: Spirale, Hirsch, Hände, Sterne. Mit jeder Stufe kommen Zeichen dazu
    linie([(.42+.3*t*cos(6.5*t*pi/2)/1.0,.05+.3*t*sin(6.5*t*pi/2)) for t in np.linspace(.08,1,22)],tuerkl,.024)
    for a,b in((-.62,-.35),(-.5,-.42)):[punkt(a+.045*cos(i*1.26),b+.07*sin(i*1.26)+.03,ockerl,.03) for i in range(5)];punkt(a,b-.02,ockerl,.05)
    if st>1:# Hirsch
        linie([(-.55,.1),(-.35,.16),(-.15,.12),(-.05,.2),(.02,.32)],weissl);linie([(-.5,.1),(-.52,-.1)],weissl);linie([(-.2,.12),(-.18,-.1)],weissl);linie([(-.4,.14),(-.42,-.08)],weissl);linie([(-.1,.15),(-.06,-.08)],weissl)
        linie([(.02,.32),(.1,.3)],weissl);linie([(.0,.33),(-.04,.5),(.02,.62)],weissl,.018);linie([(-.03,.45),(-.12,.52)],weissl,.016);linie([(.03,.33),(.12,.48),(.1,.62)],weissl,.018);linie([(.1,.45),(.2,.5)],weissl,.016)
    if st>2:
        for a,b,r in((-.75,.5,.05),(-.55,.68,.035),(-.3,.6,.04),(.55,.62,.05),(.72,.42,.035),(.3,.72,.03),(-.05,.8,.04)):punkt(a,b,blau,r)
        linie([(-.75,.5),(-.55,.68),(-.3,.6)],blauf,.012);linie([(.3,.72),(.55,.62),(.72,.42)],blauf,.012)
        linie([(.75,-.25+.0),(.83,-.05),(.75,.12)],rotl);linie([(.66,-.25),(.75,-.25),(.84,-.25)],rotl) # Speerträger
        for s in(-1,1):x,y=uv(s*1.75*g,.55);rohr([(x,y,0),(x-s*.12,y+.1,.9*g),(x-s*.5,y+.25,1.75*g)],lambda t:.14*(1-t)+.02,knochen,10)
    # Lehrplatz davor: Feuer, Farbtöpfe, Sitzsteine
    S(173);x,y=uv(.1,1.15);feuerstelle(x,y,.6,None,26);[topf(*uv(u,d),.75,m) for u,d,m in((1.25,.95,tuerk),(1.5,.7,ocker),(1.05,.65,rot))[:st]]
    for u,d in((-1.2,1.3),(-.5,1.7),(.75,1.75))[:st]:x,y=uv(u,d);Netz().box((0,0,.13),(.42,.34,.26),None,grau(.15),.04,.8).ob(stein2,.07,2,True,None,T(x,y,0,0,0,U(0,3)))
    if st>3:# Kristalle wachsen aus dem Fels, Fackeln, das Zeichen des Hutes leuchtet über allem
        S(174);[kristall((cx+uv(u,d)[0],cy+uv(u,d)[1],z),.1,.4,blau if i%2 else viol,None,(U(-.3,.3),U(-.3,.3),0)) for i,(u,d,z) in enumerate(((-1.5,.0,2.0),(1.5,.05,2.3),(.6,-.2,3.75),(-.7,-.1,3.25),(-1.95,.3,1.2)))]
        [fackel((uv(u,d)[0],uv(u,d)[1],0),1.05) for u,d in((-1.9,1.0),(1.95,1.0))];punktlicht(tuple(wand(0,.1,.55)),30,'#40e0ff',.25)
    # Wahrzeichen: der Hut mit Quaste auf dem Fels
    tz=float(f.an([(cx+uv(.25*g,-.55*g)[0],cy+uv(.25*g,-.55*g)[1],z) for z in np.arange(4.4*g,.5,-.05)]).tolist().index(next(v for v in f.an([(cx+uv(.25*g,-.55*g)[0],cy+uv(.25*g,-.55*g)[1],z) for z in np.arange(4.4*g,.5,-.05)]).tolist() if v<0)))*-.05+4.4*g
    hx_,hy_=cx+uv(.25*g,-.55*g)[0],cy+uv(.25*g,-.55*g)[1];pfahl(hx_,hy_,.7,.07,None,.02,tz-.1);hut(T(hx_,hy_,tz+.6,0,0,.3),None,(.8,1.0,1.2,1.45)[st-1])
    return 5.3,1.45
E={'a':akad_a,'b':akad_b,'c':akad_c}
if __name__=='__main__':
    import time;t0_=time.time();nm=sys.argv[1];st=int(sys.argv[2]);PR=int(sys.argv[3]) if len(sys.argv)>3 else 12;W=int(sys.argv[4]) if len(sys.argv)>4 else 420;tr='t' in sys.argv[5:]
    setze(E[nm],st)
    if tr:o=Netz().add([(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)]).ob(erde,0);o.is_shadow_catcher=True
    else:wiese(9,2.6)
    szene((0,0,1.95),7.7,W,W,PR,aus=f'ak_{nm}_{st}.png',richt=RI,trans=tr);print(nm,st,round(time.time()-t0_),'s')
