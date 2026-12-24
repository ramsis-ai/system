# Zeitalter 7, Geisterheer: vergessene Bergfestung, grauer Stein und Rost, darüber das Verlorene aus Geisterlicht. python geister.py <name> <stufe 1|3|5> [Proben] [Breite] [t]
# Erkennungszeichen: Felsplateau mit fließendem Nebel, in den Berg gehauene Hallen, halb verfallen. Stufe 1 Grab (Ruine, eine Flamme), 2 Erwachen (Umrisse aus Licht), 3 Rückkehr (ganzes Gebäude aus Licht, Heer davor)
import sys;import blut;from blut import *
import kit
gst=mat('#7c8684',0,.78,.5,4,.55,'#d4deda',.8,'#0c1212',.2);gst2=mat('#5a6462',0,.78,.5,4,.55,'#a8b6b2',.8,'#080c0c',.2);gfels=mat('#525c5c',0,.85,.7,2.6,.8,'#a4b2b0',.85,'#070a0b',.24);gfelsd=mat('#3c4546',0,.88,.7,2.6,.7,'#80908e',.85,'#050708',.24);moos=mat('#4f6a4c',0,.95,.6,7,.2,'#90b080',.5,'#101810',.25);rost=mat('#7a4c34',.55,.62,.5,8,.6,'#c89068',.8,'#140804',.3);eiseng=mat('#5e6668',.7,.45,.3,7,.7,'#c0ccd0',.75,'#080a0c',.16);totholz=mat('#5c564e',0,.85,.6,7,.5,'#a8a090',.75,'#0c0a08',.2);bronze6=mat('#8a8a5a',.7,.4,.3,7,.6,'#d8e0a0',.7,'#0c1008',.14)
GC='#74f0b0'
gfl=vflamm('#f4fff4','#6affb4','#0c8a5c',1.5);gl=leucht('#4cffa4',1.5,'#d8ffe8');glh=leucht('#a4f4cc',1.05);dunkelh=mat('#0a1210',0,.95,0,5,0,None,0,var=0)
def geistm(c=GC,s=1.0,innen=.22,rand=.95,p=2.2,dkl=.6):# durchscheinendes Licht: Kanten hell, Flächen durchsichtig
    m=bpy.data.materials.new('gg');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');t=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N.new('ShaderNodeMath');q.operation='POWER';q.inputs[1].default_value=p;L.new(w.outputs['Facing'],q.inputs[0]);r=N.new('ShaderNodeMapRange');L.new(q.outputs[0],r.inputs[0]);r.inputs[3].default_value=innen;r.inputs[4].default_value=rand
    r2=N.new('ShaderNodeValToRGB');L.new(q.outputs[0],r2.inputs[0]);k=r2.color_ramp.elements;k[0].color=(*mixc(c,'#06402f',dkl),1);k[1].color=(*mixc(c,'#ffffff',.45),1);e.inputs[1].default_value=s;L.new(r2.outputs[0],e.inputs[0]);L.new(r.outputs[0],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
gvoll=geistm(s=.95,innen=.34);gumr=geistm(s=.7,innen=.07,rand=.55,p=3);gkoerper=geistm('#7ce8b8',.85,.8,1,1.9,.8);ghelm=geistm('#a8f0d0',.95,.9,1,1.4,.55)
def nebelm(s=.5,a=.3):# weiche Schwaden: in der Mitte dicht, am Rand weg
    m=bpy.data.materials.new('nb');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin('#bfe8d4'),1);e.inputs[1].default_value=s;t=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');w=N.new('ShaderNodeLayerWeight');w.inputs[0].default_value=.5;q=N.new('ShaderNodeMath');q.operation='SUBTRACT';q.inputs[0].default_value=1;L.new(w.outputs['Facing'],q.inputs[1]);p=N.new('ShaderNodeMath');p.operation='POWER';p.inputs[1].default_value=5;L.new(q.outputs[0],p.inputs[0]);k=N.new('ShaderNodeMath');k.operation='MULTIPLY';k.inputs[1].default_value=a;L.new(p.outputs[0],k.inputs[0]);L.new(k.outputs[0],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
nebm=nebelm()
def nur(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def nebel(par,x,y,z,r,n=5):# Nebelschwade aus Ellipsoiden
    for _ in range(n):nur(kugel((x+U(-.6,.6)*r,y+U(-.6,.6)*r,z+U(-.03,.08)),r*U(.45,.8),nebm,par,(1.35,1.1,.32),20))
def berg(par,x,y,r,h,m=None,n=13,k=7,sp=.12,schief=(0,0),ausl=.85):# Felszacke mit Bruchkanten
    e=leer(T(x,y,0,0,0,U(0,6)),par);w0=[1+U(-.16,.16) for _ in range(n)];v=[]
    for j in range(k+1):
        t=j/k;q=r*((1-t)**ausl*(1-sp)+sp)*(1+.07*(-1)**j)
        for i in range(n):a=(i+.35*(j%2))*2*pi/n;f=q*w0[i]*(1+U(-.09,.09));v.append((f*cos(a)+schief[0]*t,f*sin(a)+schief[1]*t,h*t+(U(-.06,.06)*h/k*4 if 0<j else -.02)))
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k) for i in range(n)]+[tuple(k*n+i for i in range(n))]).ob(m or gfels,.018,1,False,e);return e
def truemmer(par,L,m=None):N=Netz();[N.box((0,0,0),(s*U(1,1.6),s,s*U(.7,1)),T(x,y,s*.32,U(-.4,.4),U(-.4,.4),U(0,3)),grau(.2),s*.12) for x,y,s in L];N.ob(m or gst,.02,1,True,par)
ZG=.62
def plateau(r=2.5,st=1):# Felsplateau mit gehauener Treppe, Nebel fließt über den Rand
    g=leer(VIERTEL);n=26;w0=[1+U(-.055,.055) for _ in range(n)];v=[];R_=[(1.10,0),(1.05,.14),(1.08,.3),(.98,.44),(1.0,ZG)]
    for j,(q,z) in enumerate(R_):
        for i in range(n):a=(i+.4*(j%2))*2*pi/n;f=r*q*w0[i]*(1+U(-.025,.025));v.append((f*cos(a),f*sin(a),z if j in(0,4) else z+U(-.04,.04)))
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)]+[tuple(4*n+i for i in range(n))]).ob(gfels,.03,1,False,g);N=Netz()
    for q in range(1,int(r/.4)):# alte Platten, einige fehlen
        d=q*.42-.2;c=max(4,int(2*pi*d/.5));o=U(0,1)
        for i in range(c):
            if U(0,1)<.16:continue
            a=(i+o)*2*pi/c;N.box((0,0,ZG+.015),(.385,2*pi*d/c*.92,.06+U(0,.03)),T(d*cos(a),d*sin(a),0,U(-.03,.03),U(-.03,.03),a+U(-.05,.05)),grau(.2),.018)
    N.ob(gst2,.018,1,True,g);[ton(kugel((r*U(.3,.92)*cos(a),r*U(.3,.92)*sin(a),ZG),U(.12,.24),moos,g,(1,1,.22),9),U(.7,1.1)) for a in[U(0,6.28) for _ in range(9)]]
    for i in range(4):Netz().box((0,-r*1.0-.32+.17*i,.07+.155*i),(.95-.03*i,.36,.16),T(0,0,0,0,U(-.02,.02),0),(1,1,1),.015).ob(gst,.025,2,True,g)
    [(berg(g,s*.68,-r*1.03,.24,.62,gfelsd,7,3,.4)) for s in(-1,1)]
    S(77);k=[9,13,17][PH(st)]
    for i in range(k):a=-pi/2+(i/(k-1)-.5)*4.6;q=r*U(1.0,1.12);nebel(g,q*cos(a),q*sin(a),U(.1,.5),U(.42,.62),4)
    truemmer(g,[(r*q*cos(a),r*q*sin(a),U(.07,.16)) for q,a in[(U(1.12,1.25),U(-3.0,-.1)) for _ in range(12)]],gfels)
    return leer(T(0,0,ZG+.04)@VIERTEL)
def flam6(par,p,s=.5):flamme(p,s,par,gfl);kit.FEUER.pop() if kit.FEUER else 0;q=leer(T(*p),par);FL.append((0,0,.25*s,s,q))
def laterng(par,x,y,h=1.0,an=1):# Eisenlaterne am schiefen Pfahl
    e=leer(T(x,y,0,U(-.07,.07),U(-.07,.07),0),par);rohr([(0,0,0),(0,0,h)],.035,rost,7,e,None,1);rohr([(0,0,h),(.03,-.1,h+.08),(.03,-.24,h+.02)],.024,rost,6,e);Netz().box((.03,-.24,h-.16),(.19,.19,.03)).ob(rost,.008,1,True,e);[Netz().box((.03+a*.08,-.24+b*.08,h-.03),(.02,.02,.24)).ob(rost,0,1,True,e) for a in(-1,1) for b in(-1,1)];Netz().prisma(ngon(4,.17,pi/4,.03,-.24),h+.07,h+.17,.25,(1,1,1),None,(.03,-.24)).ob(rost,.008,1,True,e);flam6(e,(.03,-.24,h-.15),.24) if an else 0
def soldat(par,x,y,s=.8,rz=0,art=0,m=None):# Geisterkrieger mit altem Helm: 0 Speer, 1 Banner, 2 Trommel
    m=m or gkoerper;e=leer(T(x,y,.04,0,0,rz,s),par);O=[drehk([(.05,.02),(.2,.14),(.24,.36),(.2,.6),(.24,.82),(.1,.94)],m,18,0,e),kugel((0,0,1.06),.15,m,e,(1,1,1.1),16),drehk([(.2,1.04),(.19,1.14),(.12,1.27),(.015,1.36)],ghelm if m is gkoerper else m,16,0,e)];[O.append(kugel((k*.058,-.135,1.05),.042,nachts,e,(1,.5,1.25),10)) for k in(-1,1)];O+=[rohr([(0,.14,1.2),(0,.06,1.42),(0,-.08,1.44)],.03,m,6,e),drehk([(.17,-.04),(.12,.07),(.02,.12)],m,12,0,e,T(-.25,0,.84,0,-.4,0)),drehk([(.17,-.04),(.12,.07),(.02,.12)],m,12,0,e,T(.25,0,.84,0,.4,0))]
    O+=[drehk([(.2,-.015),(.2,.015),(.08,.04),(1e-4,.06)],m,20,0,e,T(-.24,-.16,.58,pi/2,0,0)),torus(.2,.014,glh,e,T(-.24,-.17,.58,pi/2,0,0),24,5)]
    if art!=2:O+=[rohr([(.3,-.1,0),(.3,-.1,1.55)],.018,glh,6,e,None,1),platte2d([(-.045,1.5),(0,1.76),(.045,1.5),(0,1.45)],.02,glh,0,e,T(.3,-.1,0))]
    if art==1:O.append(gfahne(e,.3,-.1,1.5,.5,.62))
    [nur(o) for o in O];return e
def gfahne(par,x,y,z,l,h,m=None):# wehendes Banner aus Licht
    v=[];nx,nz=10,6
    for j in range(nz+1):
        for i in range(nx+1):t=i/nx;v.append((x+t*l,y-.06*sin(t*6+j*.4)*t,z-h*j/nz*(1-.12*t)-(.12*abs(i/nx-.5)*0)-.05*sin(t*4)*t+(.0 if j<nz or i<nx else .12)))
    return nur(Netz().add(v,[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(nz) for i in range(nx)]).ob(m or gvoll,0,1,True,par))
def waffen(par,L):# alte Schilde, Schwerter, Speere im Boden
    for i,(x,y) in enumerate(L):
        e=leer(T(x,y,0,U(-.35,.35),U(-.35,.35),U(0,3)),par)
        if i%3==0:drehk([(.17,-.02),(.17,.01),(.06,.04),(1e-4,.05)],rost,18,.006,e,T(0,0,.13,1.2,0,0));torus(.17,.016,eiseng,e,T(0,0,.13,1.2,0,0),20,5)
        elif i%3==1:platte2d([(-.03,0),(-.035,.42),(.035,.42),(.03,0)],.02,eiseng,.005,e);platte2d([(-.11,.42),(.11,.42),(.11,.46),(-.11,.46)],.04,rost,.008,e);rohr([(0,0,.46),(0,0,.6)],.02,totholz,6,e,None,1)
        else:rohr([(0,0,0),(0,0,.85)],.016,totholz,6,e,None,1);platte2d([(-.04,.82),(0,1.02),(.04,.82)],.02,eiseng,.004,e)
def bruch(seed,h,lo=.35,hi=.75):p=[U(0,6.28) for _ in range(3)];return lambda s:h*(lo+(hi-lo)*(.5+.27*sin(s*2.3+p[0])+.23*sin(s*5.1+p[1])))
def rturm(par,x,y,r,h,st,lo=.4,hi=.8,hut=1.0,z=0,ze=True):# runder Turm: unten Stein, oben je nach Stufe Licht
    b=bruch(0,h,lo,hi);a=PH(st);n=Netz();turm(n,x,y,z,h,r*1.08,r,.2,.3,.15,oeffn=lambda w,zz:zz-z>b(w));n.ob(gst,.018,2,True,par);drehk([(r*.95,z),(r*.9,z+h*lo*.8)],dunkelh,18,0,par,T(x,y,0))
    for w in(-pi/2,-pi/2-1.0,-pi/2+1.0):Netz().box((0,0,0),(r*.24,.05,h*.13),T(x+r*1.07*cos(w),y+r*1.07*sin(w),z+h*lo*.55,0,0,w+pi/2)).ob(gl if a else dunkelh,.01,1,True,par)
    if a:m=gvoll if a>1 else gumr;nur(drehk([(r*1.01,z+h*lo*.9),(r*1.0,z+h),(r*1.2,z+h+.08),(r*1.2,z+h+.24)],m,24,0,par,T(x,y,0),deckel=False));nur(torus(r*1.2,.02,glh,par,T(x,y,z+h+.24),32,5));nur(drehk([(r*1.12,z+h+.22),(r*.55,z+h+.24+hut*.5),(.01,z+h+.24+hut)],m,20,0,par,T(x,y,0)));[nur(rohr([(x+r*1.12*cos(w),y+r*1.12*sin(w),z+h+.24),(x+r*.55*cos(w),y+r*.55*sin(w),z+h+.25+hut*.5),(x,y,z+h+.25+hut)],.013,glh,5,par,None,1)) for w in np.arange(-pi,.2,pi/4)]
    return z+h
def rmauer(par,a,b,h,st,d=.24,lo=.45,hi=.9,f=None,z=0):# Mauerstück mit Bruchkante, oben Licht
    f=f or bruch(0,h,lo,hi);n=Netz();mauer(n,a,b,z,h,d,.2,.34,.016,.18,.012,lambda s,zz:zz-z>f(s));n.ob(gst,.018,2,True,par);A_,B_=V((*a,0)),V((*b,0));L=(B_-A_).length;q=PH(st)
    if q:
        m=gvoll if q>1 else gumr;x=(B_-A_)/L;aus=V((x.y,-x.x,0));N=Netz();rz=math.atan2(x.y,x.x);k=max(2,int(L/.34));[N.box((0,0,0),(L/k*.94,d*.8,max(.05,h-f((i+.5)*L/k)+.06)),T(*(A_+x*((i+.5)*L/k)-aus*d*.5)[:2],z+(h+f((i+.5)*L/k)-.06)/2,0,0,rz)) for i in range(k)];nur(N.ob(m,0,1,False,par));nur(rohr([A_-aus*d*.1+V((0,0,z+h)),B_-aus*d*.1+V((0,0,z+h))],.014,glh,5,par,None,1))
def rsaeule(par,x,y,h,st,ab=1.0,r=.13):# Säule, abgebrochen bei ab*h
    a=PH(st);Netz().box((x,y,.07),(r*2.9,r*2.9,.14)).ob(gst,.02,2,True,par);k=max(1,int(h*ab/.3))
    for i in range(k):drehk([(r*1.03,0),(r*.99,.02),(r*.97,.27),(r*1.01,.29)],(gst,gst2)[i%2],14,.012,par,T(x+U(-.015,.015),y+U(-.015,.015),.14+.3*i,U(-.02,.02),U(-.02,.02),U(0,1)))
    if ab<1 and a:m=gvoll if a>1 else gumr;nur(drehk([(r,.14+.3*k),(r*.95,h-.1),(r*1.5,h),(r*1.5,h+.1)],m,16,0,par,T(x,y,0)));nur(torus(r*1.5,.013,glh,par,T(x,y,h+.1),20,5))
    elif ab>=1:Netz().box((x,y,h+.03),(r*3,r*3,.14)).ob(gst,.02,2,True,par)
def baumtot(par,x,y,s=1):# kahler Baum
    e=leer(T(x,y,0,0,0,U(0,6),s),par);rohr([(0,0,-.03),(.07,0,.35),(-.05,.03,.75),(.05,0,1.15),(.0,.02,1.5)],lambda t:.1*(1-t)+.012,totholz,7,e)
    for j in range(7):z=.45+.14*j;w=j*2.4;l=.55-.05*j;p=V((l*cos(w),l*sin(w),z+.4));rohr([(0,0,z),(p.x*.5,p.y*.5,z+.1),tuple(p)],lambda t:.04*(1-t)+.006,totholz,5,e);[rohr([tuple(V((0,0,z)).lerp(p,.55)),tuple(p+V((U(-.2,.2),U(-.2,.2),U(.0,.2))))],lambda t:.015*(1-t)+.004,totholz,4,e,None,1) for _ in range(2)]
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Thronhalle im Fels, Wahrzeichen: Kristall über dem Thron
    S(1);g=plateau(2.6,st);a=PH(st);S(2);H=[1.6,2.0,2.3][a];[berg(g,x,y,r,h,m,sp=.1,schief=s) for x,y,r,h,m,s in((0,1.35,1.55,H+.65,gfels,(0,.1)),(-1.2,1.15,.95,H*.86,gfelsd,(-.1,.1)),(1.25,1.1,.9,H*.98,gfels,(.1,.1)),(-1.75,.6,.5,H*.42,gfels,(0,0)),(1.8,.55,.5,H*.5,gfelsd,(0,0)))];S(3)
    # Nische im Fels mit Thron
    b=1.15;h=1.35;platte2d([(x*1.25,z*1.09) for x,z in spb(b,h+.2,9)],.5,gst,.04,g,T(0,.42,.2));platte2d(spb(b,h+.2,9),.56,dunkelh,0,g,T(0,.42,.2));[Netz().box((0,-.12+.17*i,.07+.1*i),(1.9-.28*i,1.0-.2*i,.13),None,(1,1,1),.012).ob((gst,gst2)[i%2],.02,2,True,g) for i in range(3)]
    t=leer(T(0,.13,.34),g);Netz().box((0,0,.2),(.5,.42,.1)).ob(gst,.03,2,True,t);Netz().box((0,.02,.08),(.42,.36,.2)).ob(gst2,.03,2,True,t);platte2d([(-.27,0),(-.31,.7),(-.17,.88),(-.1,.8),(0,1.02),(.1,.8),(.17,.88),(.31,.7),(.27,0)],.12,gst,.03,t,T(0,.2,.1));[Netz().box((k*.25,-.02,.33),(.09,.38,.09)).ob(gst2,.02,2,True,t) for k in(-1,1)];platte2d([(-.13,.42),(0,.68),(.13,.42),(0,.34)],.04,gl,0,t,T(0,.13,.06))
    kr=leer(T(0,-.02,1.62+.0),g) if 0 else leer(T(0,.08,1.52),g);k_=glh if a else gvoll;nur(torus(.2,.032,k_,kr,None,30,7));[nur(Netz().prisma(ngon(4,.045),0,.22 if i%2 else .14,.1).ob(k_,0,1,False,kr,T(.2*cos(w),.2*sin(w),0))) for i,w in enumerate(np.arange(0,6.2,pi/4))]# Geisterkrone
    # Säulen und Giebel
    X=[-1.28,-.82,.82,1.28];ab=[[.3,.95,.5,.2],[.4,1,.6,.35],[.4,1,.6,.35]][a];hs=1.5;[rsaeule(g,x,-.42,hs,st,q) for x,q in zip(X,ab)];zg=hs+.1
    if a:
        m=gvoll if a>1 else gumr;nur(Netz().box((0,-.35,zg+.09),(3.0,.5,.18)).ob(m,0,1,False,g));P=[(-1.55,0),(0,.8),(1.55,0)];nur(platte2d(P,.4,m,0,g,T(0,-.35,zg+.18)));[nur(rohr([(x,-.35+q*.22,zg+.18+z) for x,z in P+[P[0]]],.018,glh,6,g,None,1)) for q in(-1,1)];nur(platte2d([(x*.2,z*.2) for x,z in((-1.2,1.4),(-1.0,-.6),(0,-1.6),(1.0,-.6),(1.2,1.4),(0,1.8))],.05,glh,0,g,T(0,-.6,zg+.45)))
    zk=[H+.75,H+.78,H+.85][a];S(5);s=[1.1,1.4,1.65][a];kristall((0,.3 if a else .6,zk-.1),.2*s,.85*s,blau,g,(0,0,0),6,.45);[nur(torus(q*s,.014,glh,g,T(0,.3 if a else .6,zk+.28*s,.25,.12*(-1)**i,0),40,5)) for i,q in enumerate((.42,.55)[:a])]
    [laterng(g,k*1.0,-1.35,.85,a>0 or k<0) for k in(-1,1)];waffen(g,[(-1.55,-1.1),(1.6,-1.0),(-1.9,-.45),(1.95,-.4),(.55,-1.75),(-.62,-1.7)][:4+a]);truemmer(g,[(U(-1.7,1.7),U(-1.6,-.7),U(.08,.17)) for _ in range(8)])
    if a==0:baumtot(g,-1.75,-.1,.7);return
    [berg(g,k*1.05,.75,.3,H*1.0,gfelsd,8,5) for k in(-1,1)]
    if a>1:[soldat(g,x,y,.82,rz,art) for x,y,rz,art in((-.62,-1.5,.1,0),(.62,-1.5,-.1,0),(-1.35,-1.45,.2,1),(1.35,-1.45,-.2,0),(-.3,-1.95,.05,0),(.3,-1.95,-.05,0))];[gfahne(g,k*1.05-(.5 if k<0 else 0),.35,H*1.0+.55,.5,.7) and nur(rohr([(k*1.05,.4,H*.9),(k*1.05,.4,H*1.0+.7)],.018,glh,6,g,None,1)) for k in(-1,1)]
    else:[soldat(g,x,-1.55,.78,0,0,gumr) for x in(-.55,.55)]
@geb
def dojo(st):# Wachtempel mit grünen Laternen, Wahrzeichen: Yin und Yang
    S(51);g=plateau(2.45,st);a=PH(st);S(52);ro=-pi/2+pi/8;[berg(g,x,y,r,h,m) for x,y,r,h,m in((-1.35,1.3,.75,1.5+.25*a,gfels),(1.4,1.25,.7,1.2+.25*a,gfelsd),(.2,1.85,.7,1.5+.4*a,gfels))]
    Netz().prisma(ngon(8,1.38,ro,0,.35),0,.2,.96,(1,1,1),None,(0,.35)).ob(gst2,.03,2,True,g);r=1.02;h=.95;f=bruch(0,h,.55,1.1)
    for i in range(8):
        w=ro+i*pi/4;A_=(r*cos(w),.35+r*sin(w));B_=(r*cos(w+pi/4),.35+r*sin(w+pi/4));m=w+pi/8
        if abs(math.remainder(m+pi/2,2*pi))<.1:continue
        n=Netz();mauer(n,A_,B_,.2,h,.2,.19,.3,.016,.18,.012,lambda s,zz:zz-.2>f(s+i));n.ob(gst,.016,2,True,g)
    [rohr([(r*1.05*cos(ro+i*pi/4),.35+r*1.05*sin(ro+i*pi/4),.2),(r*1.05*cos(ro+i*pi/4),.35+r*1.05*sin(ro+i*pi/4),.2+h*(1 if i in(6,7,0,1) or i%2 else .6))],.07,totholz,8,g,None,1) for i in range(8)]
    # rundes Tor mit Geisterlicht
    e=leer(T(0,.35-r*.93,.2),g);drehk([(.5,-.1),(.5,.1),(.38,.12),(.38,-.1)],gst,30,.02,e,T(0,0,.46,pi/2,0,0),deckel=False);drehk([(.38,.02),(1e-4,.02)],[dunkelh,gumr,gl][a] if a!=1 else gfl,30,0,e,T(0,0,.46,pi/2,0,0));[Netz().box((x*.38,-.06,.46),(.025,.03,2*.38*math.sqrt(1-x*x))).ob(totholz,0,1,True,e) for x in(-.5,0,.5)]
    # unteres Dach: alte Ziegel, halb eingestürzt, der Rest aus Licht
    z=.2+h-.02;rd=1.62;hd=.66
    def dachstueck(z,rd,hd,m,wahl,kante,hell=False):
        J=7;v=[];K=5
        for i in range(8):
            if not wahl(i):continue
            N=Netz();v=[]
            for j in range(J+1):
                t=j/J;q=rd*((1-t)**1.5*.9+.1);zz=z+hd*t**.75
                for k in range(K+1):u=k/K;w0,w1=ro+i*pi/4,ro+(i+1)*pi/4;ec=abs(1-2*u)**2.2;px=cos(w0)*(1-u)+cos(w1)*u;py=sin(w0)*(1-u)+sin(w1)*u;fk=1+.1*ec*(1-t)**3;v.append((q*px*fk,.35+q*py*fk,zz+.24*rd*ec*(1-t)**3.2))
            o=N.add(v,[(j*(K+1)+k,j*(K+1)+k+1,(j+1)*(K+1)+k+1,(j+1)*(K+1)+k) for j in range(J) for k in range(K)]).ob(m,0,1,True,g)
            if hell:nur(o)
            else:o.modifiers.new('s','SOLIDIFY').thickness=.07;[rohr([V(v[j*(K+1)+k])+V((0,0,.03)) for j in range(J+1)],.02,m,5,g,None,1) for k in range(1,K)]
            for k in(0,K):q_=rohr([V(v[j*(K+1)+k])+V((0,0,.02)) for j in range(J+1)],.03 if not hell else .014,kante,6,g,None,1);nur(q_) if hell else 0
            q_=rohr([V(v[k]) for k in range(K+1)],.026 if not hell else .013,kante,6,g,None,1);nur(q_) if hell else 0
    ganz=[{6,7,2,3,4},{5,6,7,2,3,4,0},{4,5,6,7,2,3,0}][a];ziegel=mat('#4c5a5a',.1,.6,.35,8,.6,'#9ab0ac',.75,'#060a0a',.16);dachstueck(z,rd,hd,ziegel,lambda i:i in ganz,rost)
    if a:dachstueck(z,rd,hd,gvoll if a>1 else gumr,lambda i:i not in ganz,glh,True)
    zt=z+hd;gm=gvoll if a>1 else gumr
    if a:# obere Geschosse aus Licht
        for zz,r2,h2,rd2,hd2 in((zt-.05,.68,.55,1.2,.52),(zt+1.0,.46,.45,.86,.55))[:a]:
            nur(Netz().prisma(ngon(8,r2,ro,0,.35),zz,zz+h2).ob(gm,0,1,False,g));[nur(rohr([(r2*cos(ro+i*pi/4),.35+r2*sin(ro+i*pi/4),zz),(r2*cos(ro+i*pi/4),.35+r2*sin(ro+i*pi/4),zz+h2)],.016,glh,5,g,None,1)) for i in range(8)];[nur(Netz().box((0,0,0),(r2*.4,.03,h2*.5),T(r2*.93*cos(ro+pi/8+i*pi/4),.35+r2*.93*sin(ro+pi/8+i*pi/4),zz+h2*.5,0,0,ro+pi/8+i*pi/4+pi/2)).ob(glh,0,1,True,g)) for i in(5,6,7)] if a>1 else 0;dachstueck(zz+h2-.02,rd2,hd2,gm,lambda i:True,glh,True);zt=zz+h2+hd2
    s=[.85,1.0,1.12][a];S(56);zy=zt+.14+.45*s
    hier(koenig,lambda:yinyang(g,T(0,.2,zy,0,[.16,0,0][a],0),s),gold=bronze6 if a<2 else bronze6,weissf=porz,tief=dunkelh);[nur(torus(q*s,.016,glh,g,T(0,.2,zy,pi/2,0,0),44,5)) for q in(.56,.66)[:a]];rohr([(0,.3,zt-.12),(0,.26,zt+.2)],.05,rost,7,g,None,1)
    [laterng(g,x,y,.95,a>0 or i==0) for i,(x,y) in enumerate(((-.8,-1.25),(.85,-1.25),(-1.65,-.5),(1.7,-.45))[:2+2*(a>0)])];truemmer(g,[(U(.6,1.5),U(-1.3,-.4),U(.08,.16)) for _ in range(7)]);waffen(g,[(-1.3,-1.45),(1.35,-1.5),(-1.95,-.05)]);baumtot(g,-1.75,.25,.85)
    if a>1:[soldat(g,x,y,.78,rz,art) for x,y,rz,art in((-.42,-1.55,.1,0),(.42,-1.55,-.1,0),(1.35,-.95,-.3,2),(-1.3,-.95,.3,1))]
@geb
def festung(st):# Bergtor mit Heer davor, Wahrzeichen: Schwert im Gipfel
    S(121);g=plateau(3.05,st);a=PH(st);H=[1.9,2.3,2.6][a];S(122);[berg(g,x,y,r,h,m,sp=q) for x,y,r,h,m,q in((0,1.35,1.75,H,gfels,.26),(-1.5,1.15,1.15,H*.72,gfelsd,.12),(1.55,1.1,1.15,H*.84,gfels,.12),(-2.25,.35,.6,H*.4,gfels,.12),(2.3,.35,.62,H*.46,gfelsd,.12),(.85,1.9,.9,H*.98,gfelsd,.1),(-.85,1.95,.9,H*.88,gfels,.1))];S(123)
    # Tor zwischen zwei Türmen
    hm=1.35;[rmauer(g,p,q,hm,st,.3) for p,q in(((-1.95,-.3),(-1.12,-.55)),((1.12,-.55),(1.95,-.3)))];[rturm(g,k*.92,-.45,.46,[1.5,1.75,1.9][a],st,.55 if k<0 else .7,.98,[0,.8,1.0][a]) for k in(-1,1)];[rturm(g,k*2.1,-.1,.36,[.9,1.2,1.4][a],st,.5,.9,[0,.7,.85][a]) for k in(-1,1)]
    platte2d([(x*1.3,z*1.12) for x,z in spb(1.02,1.35,9)],.4,gst,.04,g,T(0,-.36,0));platte2d(spb(1.02,1.35,9),.46,dunkelh,0,g,T(0,-.36,0));[nur(o) for o in[platte2d(spb(.98,1.3,9),.47,[dunkelh,gumr,gvoll][a],0,g,T(0,-.37,0))]] if a else 0;[Netz().box((x,-.62,.62),(.045,.045,1.25-abs(x)*.5)).ob(rost,.008,1,True,g) for x in(-.36,-.18,0,.18,.36)];[Netz().box((0,-.625,z),(.9,.04,.045)).ob(rost,.008,1,True,g) for z in(.3,.62,.92)]
    platte2d([(x*.26,z*.26) for x,z in((-1.2,1.4),(-1.0,-.6),(0,-1.6),(1.0,-.6),(1.2,1.4),(0,1.8))],.08,bronze6,.02,g,T(0,-.62,1.72))
    if a:m=gvoll if a>1 else gumr;nur(Netz().box((0,-.42,1.86),(1.1,.5,.24)).ob(m,0,1,False,g));[nur(Netz().box((x,-.62,2.06),(.16,.1,.18)).ob(m,0,1,False,g)) for x in(-.44,-.15,.15,.44)]
    # das Schwert steckt im Gipfel
    s=[.82,1.0,1.18][a];S(125);q=leer(T(0,.85,H-.35,0,[.1,.05,0][a],0,s),g);kl=mat('#8c9a9c',.75,.42,.4,7,.8,'#e4f0f0',.7,'#0a0e0e',.2);platte2d([(-.14,-.2),(-.32,.3),(-.29,1.0),(-.22,1.08),(-.29,1.18),(-.28,2.0),(.28,2.0),(.29,.75),(.23,.66),(.32,.55),(.32,.3),(.14,-.2)],.12,kl,.03,q);platte2d([(-.035,.1),(-.045,1.9),(.045,1.9),(.035,.1)],.16,gl if a else dunkelh,.004,q)
    platte2d([(-.86,2.3),(-.6,1.98),(-.26,1.92),(.26,1.92),(.6,1.98),(.86,2.3),(.6,2.18),(.24,2.16),(-.24,2.16),(-.6,2.18)],.22,bronze6,.03,q);kugel((0,-.12,2.05),.13,gl,q,n=16);rohr([(0,0,2.1),(0,0,2.68)],.07,totholz,9,q,None,1);[torus(.075,.018,bronze6,q,T(0,0,z),16,6) for z in(2.24,2.4,2.56)];kugel((0,0,2.76),.12,bronze6,q,n=14)
    if a:nur(platte2d([(-.2,-.1),(-.46,.3),(-.42,2.05),(.42,2.05),(.46,.3),(.2,-.1)],.2,gvoll if a>1 else gumr,0,q));[nur(torus(q_,.02,glh,q,T(0,0,z,.2,.1,0),44,5)) for q_,z in((.62,.7),(.72,1.25))[:a]]
    S(126);[laterng(g,k*.62,-1.35,1.0,a>0 or k<0) for k in(-1,1)];waffen(g,[(-1.4,-1.5),(1.45,-1.45),(-2.0,-1.0),(2.1,-.95),(-.9,-2.1),(.95,-2.1),(-1.75,-1.75),(1.8,-1.7)][:8 if a<2 else 4]);truemmer(g,[(U(-2.2,2.2),U(-1.9,-.8),U(.09,.2)) for _ in range(11)])
    if a==1:[soldat(g,x,y,.8,0,0,gumr) for x,y in((-.95,-1.55),(-.4,-1.6),(.4,-1.6),(.95,-1.55))]
    if a>1:[soldat(g,x+.12*(j%2),y,.78,0,1 if (i,j) in((0,0),(6,0)) else 0) for j,y in enumerate((-1.3,-1.75,-2.2)) for i,x in enumerate((-1.75,-1.25,-.78,0 if j==9 else -.36,.36,.78,1.25,1.75)[:]) if not(j==2 and abs(x)>1.3) and not(abs(x)<.4 and j==0)]
@geb
def bauplatz(st):
    S(131);g=plateau(2.35,1);S(132);rmauer(g,(-1.2,.5),(.2,.7),.8,1,.24,.3,.8);rsaeule(g,1.0,.2,1.4,1,.35);truemmer(g,[(U(-1.2,1.3),U(-.9,.5),U(.12,.24)) for _ in range(9)]);waffen(g,[(-.9,-.9),(1.2,-.8),(.3,-1.2)]);baumtot(g,-1.5,-.1,.8);flam6(g,(0,-.35,.12),.6);laterng(g,-.95,-1.35,.9)
SK={}
def geisterlicht():
    def sun(dv,e,c,w):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c);l.angle=w;o=bpy.data.objects.new('s',l);o.visible_glossy=False;bpy.context.scene.collection.objects.link(o);o.rotation_euler=(-V(dv)).to_track_quat('-Z','Y').to_euler()
    sun((-1.0,1.0,.4),2.0,'#7affc0',.2);sun((1,.2,.5),1.0,'#8ad8d0',.3)
def setze(f,st,M=None):
    allein=M is None;sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st)
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
    if allein:geisterlicht()
LICHTG=dict(sonne=2.5,himmel=.55,hc=('#7a949a','#9aaaa4'),rand=0,schein=.8,bel=.25)
if __name__=='__main__':haupt(G,setze,FL,'g','gfeuer.json',LICHTG,mat('#39443e',0,.9,.4,5))
