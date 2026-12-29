# Zeitalter 7, Geisterheer: vergessene Bergfestung, grauer Stein und Rost, darüber das Verlorene aus Geisterlicht. python geister.py <name> <stufe 1|3|5> [Proben] [Breite] [t]
# Erkennungszeichen: Felsplateau mit fließendem Nebel, in den Berg gehauene Hallen, halb verfallen. Stufe 1 Grab (Ruine, eine Flamme), 2 Erwachen (Umrisse aus Licht), 3 Rückkehr (ganzes Gebäude aus Licht, Heer davor)
import sys;import blut,schatten,koenig,wild;from blut import *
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
# ---------- Bauteile der übrigen Gebäude ----------
altgold=mat('#e2b052',.6,.34,.12,6,.6,'#fff2c0',.45,'#3a2408',.05,emi='#ffb040',es=.12);perg7=mat('#b9ab8a',0,.75,.3,6,.4,'#f4ecd2',.6,'#2a2416',.12);fahl=mat('#cfd6cc',0,.5,.2,6,.4,'#ffffff',.6,'#1a2420',.1);dkl7=mat('#39474a',.2,.5,.2,6,.6,'#8aa6a4',.6,'#05080a',.1);patina7=mat('#3f7a68',.4,.5,.3,7,.6,'#a8e0c8',.7,'#06140f',.2)
gm=lambda a:gvoll if a>1 else gumr
glf=leucht('#5cf0a4',.95)
def kl(par,P,r=.014):return nur(rohr(P,r,glh,5,par,None,1))# Lichtkante
def alsgeist(f,m=None,licht_=False):# beliebiges Bauteil aus Licht statt aus Stein
    vor=set(bpy.data.objects);e=f()
    for o in set(bpy.data.objects)-vor:
        if o.type=='MESH':o.data.materials.clear();o.data.materials.append(m or gvoll);nur(o)
    return e
def lkasten(par,c,d,m,rz=0):# Lichtquader mit hellen Kanten
    e=leer(T(*c,0,0,rz),par);nur(Netz().box((0,0,0),d).ob(m,0,1,False,e));x,y,z=(q/2 for q in d);[kl(e,[(-x,-y,s*z),(x,-y,s*z),(x,y,s*z),(-x,y,s*z),(-x,-y,s*z)],.011) for s in(-1,1)];[kl(e,[(a*x,b*y,-z),(a*x,b*y,z)],.011) for a in(-1,1) for b in(-1,1)];return e
def schrift(par,p,rot_=(0,0,0),s=.5,offen=1,m=None):# Schriftrolle, offen mit leuchtenden Zeilen
    e=leer(T(*p,*rot_,s),par);q=m or perg7;O=[]
    if not offen:O=[rohr([(-.32,0,0),(.32,0,0)],.09,q,12,e,None,1),rohr([(-.4,0,0),(.4,0,0)],.03,totholz if m is None else m,6,e,None,1),torus(.093,.018,rost if m is None else glh,e,T(ry=pi/2),14,5)]
    else:
        v=[(x,-.05*sin(j*pi/6),.42-.84*j/6) for j in range(7) for x in(-.3,.3)];O=[Netz().add(v,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(6)]).ob(q,0,1,True,e)]+[rohr([(-.33,-.02,z),(.33,-.02,z)],.065,q,10,e,None,1) for z in(-.44,.44)];[nur(Netz().box((-.02+.03*(j%2),-.075,.27-.13*j),(.42-.1*(j%3==1),.015,.035)).ob(gl,0,1,True,e)) for j in range(5)]
    if m is not None:[nur(o) for o in O]
    return e
def buch7(par,M,s):return hier(schatten,lambda:schatten.buch5(par,M,s),samt=dkl7,dgold=altgold,bein=perg7,vio=gl,mag=gl)
def hantel7(par,M,r,l):return hier(schatten,lambda:schatten.hantel5(par,M,r,l),obs=eiseng,obsd=gst2,vio=gl,mag=gl,dgold=altgold,bein=fahl)
def maske7(par,M,s,m,froh):return hier(blut,lambda:maske6(par,M,s,m,altgold,froh),rotg=gl,rubin=gl,rosem=patina7,dachr=patina7,dachs_=dkl7,nachts=dunkelh)
def rolle7(par,M,s):return hier(blut,lambda:rolle6(par,M,s),eisen6=eiseng,bgold=altgold,rotg=gl,kerzl=glf,bunt=gl,rubin=gl)
def horn7(par,M,s):return hier(schatten,lambda:schatten.trichter5(par,M,s),obsd=altgold,dgold=bronze6,bein=fahl,portm=gl,vio=gl)
def truhe7(par,M,s):return hier(wild,lambda:kiste(leer(M,par),s),roh=totholz,gold=altgold,goldd=altgold,kristr=gl,blau=blau)
MZ7=lambda *q:hier(wild,lambda:wild.muenzen(*q),gold=altgold,goldd=bronze6)
def gmuenzen(par,L,m=None):# schwebende Münzen
    N=Netz();k=14
    for x,y,z,r in L:M=T(x,y,z,U(.6,2.2),U(-.8,.8),U(0,3));v=[(r*cos(j*2*pi/k),r*sin(j*2*pi/k),w) for w in(-.012,.012) for j in range(k)];N.add(v,[tuple(range(k-1,-1,-1)),tuple(range(k,2*k))]+[(j,(j+1)%k,k+(j+1)%k,k+j) for j in range(k)],(1,1,1),M)
    return nur(N.ob(m or glh,0,1,False,par))
def saenger(par,x,y,s=.8,rz=0,m=None):# Chorgeist in Kutte, singt
    m=m or gkoerper;e=leer(T(x,y,.04,0,0,rz,s),par);O=[drehk([(.3,.0),(.26,.12),(.2,.5),(.21,.78),(.1,.92)],m,18,0,e),kugel((0,-.01,1.04),.16,m,e,(1,1,1.12),16),drehk([(.21,.88),(.235,1.04),(.2,1.2),(.07,1.33),(.01,1.42)],ghelm if m is gkoerper else m,16,0,e,T(0,.05,0,-.06,0,0)),kugel((0,-.15,.97),.05,nachts,e,(.8,.5,1.3),10)]+[kugel((k*.06,-.155,1.09),.028,nachts,e,(1.2,.5,.7),8) for k in(-1,1)]
    for k in(-1,1):O+=[rohr([(k*.18,-.02,.76),(k*.3,-.12,.7),(k*.26,-.26,.84)],lambda t:.07+.035*t,m,8,e),kugel((k*.26,-.28,.87),.045,glh,e,n=8)]
    [nur(o) for o in O];return e
def bogenr(par,x,y,b,h,st,rz=0,ganz=1.0,d=.3):# Rundbogen aus Keilsteinen, rechts abgebrochen, Rest aus Licht. ganz = Anteil in Stein
    e=leer(T(x,y,0,0,0,rz),par);a=PH(st);hs=h-b/2;n=Netz();w=.24;K=max(2,int(hs/.26));mr=1 if ganz>.9 else ganz*.9+.1
    for s,q in((-1,1.0),(1,mr)):
        for i in range(K):
            z=hs*(i+.5)/K
            if z<hs*q:n.box((s*(b/2+w/2),0,z),(w,d,hs/K-.015),None,grau(.14),.01)
        if q<1 and a:lkasten(e,(s*(b/2+w/2),0,hs*(1+q)/2),(w*.92,d*.9,hs*(1-q)),gm(a))
    k=11
    for i in range(k):
        t=pi-(i+.5)*pi/k;r=b/2+w/2;M=T(r*cos(t),0,hs+r*sin(t),0,-t,0)
        if (i+.5)/k<ganz*.8 or ganz>.99:n.box((0,0,0),(w,d,r*pi/k*.94),M,grau(.14),.008)
        elif a:nur(Netz().box((0,0,0),(w*.92,d*.88,r*pi/k*.92),M).ob(gm(a),0,1,False,e))
    n.ob(gst,.02,2,True,e)
    if a and ganz<.99:[kl(e,[(q*cos(t),-d*.46,hs+q*sin(t)) for t in np.linspace(pi*(1-ganz*.8),0,14)],.013) for q in(b/2,b/2+w)]
    return e
def wellen(par,M,R,r=.016):[nur(torus(q,r,glh,par,M@T(0,0,z),44,5)) for q,z in R]
@geb
def bib(st):# Archiv der Schwüre, halbrund und offen, Wahrzeichen: Buch
    S(11);g=plateau(2.5,st);a=PH(st);S(12);y0=.62;R=1.22;h=[1.45,1.6,1.7][a];[berg(g,x,y,r,hh,m) for x,y,r,hh,m in((-1.35,1.45,.85,1.7+.2*a,gfels),(1.4,1.4,.8,1.45+.2*a,gfelsd),(.1,2.0,.95,1.9+.35*a,gfels))]
    S(13);f=bruch(3,h,[.62,.72,.78][a],1.02);auf=lambda w:abs(math.remainder(w+pi/2,2*pi));n=Netz();turm(n,0,y0,0,h,R*1.04,R,.2,.3,.17,oeffn=lambda w,z:auf(w)<.92 or z>f(w));n.ob(gst,.018,2,True,g)
    for j,z in enumerate((.16,.48,.8,1.12)):# Regale im Rund, voll mit Rollen
        A=[(R*.8*cos(w),y0+R*.8*sin(w),z) for w in np.linspace(-pi/2+1.0,3*pi/2-1.0,22)];q=[22,17,14,9][j] if a==0 else 22
        rohr(A[:q],.032,totholz,6,g,None,1)
        for i,w in enumerate(np.linspace(-pi/2+1.08,3*pi/2-1.08,20)):
            if i>=q-2 or (i*7+j*3)%[4,7,9][a]==0:continue
            x,y=R*.78*cos(w),y0+R*.78*sin(w);[rohr([(x*.94+dx*sin(w),y0+(y-y0)*.94-dx*cos(w),z+dz),(x*1.05+dx*sin(w),y0+(y-y0)*1.05-dx*cos(w),z+dz)],.045,(perg7,fahl,perg7)[(i+j)%3],8,g,None,1) for dx,dz in((-.05,.08),(.05,.08),(0,.165))[:2+(i%3>0)]]
    [rsaeule(g,k*R*.86,y0-R*.72,h+.1,st,[.5,.9][k<0] if a<2 else 1.0 if k<0 else .7,.12) for k in(-1,1)];S(14)
    e=leer(T(0,.05,0),g);[Netz().prisma(ngon(8,q,pi/8),z0,z1).ob(m,.02,2,True,e) for q,z0,z1,m in((.62,0,.1,gst2),(.48,.1,.2,gst))];drehk([(.2,.2),(.13,.3),(.11,.62),(.2,.74)],gst2,12,.012,e)# Lesepult mit offenem Schwur
    Netz().box((0,0,0),(.62,.46,.06),T(0,-.04,.8,.45,0,0)).ob(totholz,.012,1,True,e);schrift(e,(0,-.1,.86),(-1.05,0,0),.52)
    zb=[1.95,2.5,3.0][a];s=[.72,.86,1.0][a];m=gm(a)
    if a==0:# Buch ruht auf der hohen Rückwand
        Netz().box((0,y0+R*.95,h+.1),(.9,.42,.2)).ob(gst2,.025,2,True,g);buch7(g,T(0,y0+R*.8,zb-.02,.7,0,0),s)
    else:# Kuppel aus Licht
        H=[0,.8,1.05][a];pr=[(R*1.05*cos(t),h+H*sin(t)) for t in np.linspace(0,pi/2*.86,9)];nur(drehk(pr,m,40,0,g,T(0,y0,0),deckel=False));[kl(g,[(q*cos(w),y0+q*sin(w),z) for q,z in pr],.014) for w in np.arange(0,6.2,pi/5)];wellen(g,T(0,y0,0),[(R*1.05,h),(pr[4][0],pr[4][1]),(pr[-1][0],pr[-1][1])]);kl(g,[(R*1.05*cos(w),y0+R*1.05*sin(w),0+h*0) for w in np.linspace(-pi/2-.9,-pi/2+.9,3)][:0] or [(0,y0,pr[-1][1]),(0,y0,pr[-1][1]+.12)],.012)
        buch7(g,T(0,y0-.1,zb+.34,.75,0,0),s);wellen(g,T(0,y0-.1,zb+.3,.15,.1,0),[(.95*s,0),(1.12*s,.05)][:a])
        S(16);[schrift(g,p,q,.5,1,(gvoll if i%2 else None)) for i,(p,q) in enumerate((((-1.5,-.55,1.25),(.1,.1,.35)),((1.55,-.6,1.5),(-.1,-.15,-.35)),((-1.25,-.3,2.25),(.1,-.2,.3)),((1.3,-.2,2.55),(0,.2,-.3)),((-.62,-.85,1.55),(.1,.25,.1)),((.7,-.75,2.0),(0,-.2,-.1)))[:3 if a<2 else 6])]
    S(17);[laterng(g,k*1.0,-1.25,.95,a>0 or k<0) for k in(-1,1)];[schrift(g,(U(-1.6,1.6),U(-1.5,-.7),.07),(0,0,U(0,3)),.45,0) for _ in range(5)];truemmer(g,[(U(.7,1.7),U(-1.1,-.2),U(.08,.16)) for _ in range(6)])
    if a==0:baumtot(g,-1.8,-.1,.75)
    if a>1:[saenger(g,x,y,.78,rz) for x,y,rz in((-.55,-1.2,.35),(.55,-1.2,-.35))];[soldat(g,x,y,.78,rz) for x,y,rz in((-1.5,-1.05,.3),(1.55,-1.0,-.3))]
@geb
def oper(st):# Halle der Klagelieder mit Geisterchor, Wahrzeichen: Masken
    S(21);g=plateau(2.6,st);a=PH(st);S(22);H=[2.0,2.35,2.6][a];[berg(g,x,y,r,h,m,sp=.14) for x,y,r,h,m in((-1.55,1.3,.95,H*.72,gfelsd),(1.6,1.25,.95,H*.62,gfels),(0,1.75,1.5,H*.95,gfels))]
    S(23);N=Netz()# Basaltpfeifen wie eine Orgel im Fels
    for i in range(11):q=i-5;hh=H*(.92-.055*abs(q)*(1 if a else 1.15))+U(-.07,.07);N.prisma(ngon(6,.135,U(0,1),q*.235,1.0+.03*abs(q)),0,hh,.94,grau(.18),None,(q*.235,1.0+.03*abs(q)))
    N.ob(gst2,.018,1,True,g)
    if a:[kl(g,[(q*.235,.86+.03*abs(q),.5),(q*.235,.86+.03*abs(q),H*(.8-.05*abs(q)))],.02) for q in range(-5,6,2 if a<2 else 1)]
    S(24);[Netz().prisma([(x*q,.95+y*q) for x,y in[(1.45*cos(t),1.45*sin(t)) for t in np.linspace(-pi,0,22)]],0,z).ob(m,.02,2,True,g) for q,z,m in((1.06,.12,gst2),(.93,.27,gst),(.72,.42,gst2),(.5,.57,gst))]
    for k in(-1,1):rturm(g,k*1.52,.1,.33,[1.35,1.7,1.9][a],st,[.55,.8][k<0],[.8,1.0][k<0],[0,.7,.9][a])
    if a:# Bogen aus Licht mit Vorhang
        zc=[0,1.5,1.7][a];P=[(1.52*cos(t),.1,zc+.95*sin(t)) for t in np.linspace(pi,0,24)];[kl(g,[(x*q,y,zc+(z-zc)*q) for x,y,z in P],.02) for q in(.8,1.0)]
        if a>1:nur(platte2d([(x*.985,z) for x,_,z in P]+[(x*.8,zc+(z-zc)*.8) for x,_,z in P[::-1]],.14,gvoll,0,g,T(0,.1,0)));[nur(o) for o in[fahne((k*1.05,.02,zc+.42),.5,1.3,gvoll,g) for k in ()]];[gfahne(g,k*1.15-(.36 if k<0 else 0),.05,zc+.45,.36,1.35) for k in(-1,1)]
    s=[.86,1.05,1.22][a];zm=[2.2,2.95,3.4][a];ym=[.75,.45,.3][a];S(25)
    if a==0:Netz().box((0,1.0,1.68),(1.5,.5,.2)).ob(gst,.03,2,True,g)
    maske7(g,T(-.42*s,ym,zm+.07,-.05,.16,0),s*.9,fahl,1);maske7(g,T(.44*s,ym-.14,zm-.07,-.05,-.16,0),s*.9,dkl7,0);[wellen(g,T(0,ym+.1,zm,pi/2,0,0),[(q*s,0)]) for q in(1.08,1.24)[:a]]
    S(26);[laterng(g,k*1.15,-1.2,.95,a>0 or k>0) for k in(-1,1)];truemmer(g,[(U(.6,1.8),U(-1.3,-.4),U(.08,.17)) for _ in range(8)])
    C=[(-.95,.12,.4),(-.48,-.12,.2),(0,-.2,0),(.48,-.12,-.2),(.95,.12,-.4)];C2=[(-.62,.42,.25),(-.2,.3,.1),(.2,.3,-.1),(.62,.42,-.25)]
    if a==0:baumtot(g,-1.85,-.45,.7);flam6(g,(0,.35,.6),.5);waffen(g,[(-1.3,-1.1),(1.7,-.75)]);return
    L=C if a<2 else C+C2;[saenger(g,x,y,.8,rz,None if a>1 else gumr).__setattr__('location',V((x,y,.3 if i<5 else .58))) for i,(x,y,rz) in enumerate(L)]
    for i,(x,y,z,q) in enumerate(((-.75,-.55,1.55,.2),(.8,-.5,1.8,.17),(-1.15,-.4,2.4,.15),(1.2,-.3,2.65,.18),(.1,-.7,1.95,.14))[:2 if a<2 else 5]):e=leer(T(x,y,z,0,.15*(-1)**i,0,q*4.2),g);nur(kugel((0,0,0),.1,glh,e,(1.25,.6,.9),10));nur(rohr([(.1,0,.02),(.1,0,.48),(.26,0,.36)],.02,glh,5,e,None,1))# Töne
    if a>1:soldat(g,-.72,-1.45,.78,.2,2);soldat(g,.72,-1.45,.78,-.2,2);soldat(g,0,-1.62,.78,0,1)
def gschwert(par,M,s=1,m=None):# Klinge aus Licht, ficht allein
    e=leer(M@T(s=s),par);m=m or gvoll;O=[platte2d([(-.05,.22),(-.055,.95),(0,1.14),(.055,.95),(.05,.22)],.03,glh,0,e),platte2d([(-.19,.16),(-.19,.22),(.19,.22),(.19,.16)],.06,m,0,e),rohr([(0,0,-.08),(0,0,.17)],.03,m,7,e,None,1),kugel((0,0,-.11),.045,glh,e,n=8)];[nur(o) for o in O];return e
def schwung(par,M,r,a0,a1,b=.3,m=None):# Lichtbogen hinter der Klinge
    k=16;v=[(q*cos(t),0,q*sin(t)) for t in np.linspace(a0,a1,k) for q in(r*(1-b*(t-a0)/(a1-a0)),r)];nur(Netz().add([M@V(p) for p in v],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(k-1)]).ob(m or gvoll,0,1,True,par))
def puppe7(par,x,y,rz=0):e=leer(T(x,y,0,U(-.08,.08),U(-.1,.1),rz),par);rohr([(0,0,0),(0,0,1.0)],.05,totholz,8,e,None,1);rohr([(-.34,0,.7),(.34,0,.7)],.042,totholz,8,e,None,1);drehk([(.12,.32),(.19,.5),(.2,.74),(.1,.86)],rost,14,.012,e);drehk([(.13,.9),(.14,1.02),(.09,1.14),(.01,1.18)],eiseng,14,.008,e);[torus(.19,.018,eiseng,e,T(0,0,z),16,5) for z in(.46,.7)]
def staender7(par,x,y,rz):# Waffenständer
    e=leer(T(x,y,0,0,0,rz),par);[rohr([(k*.5,0,0),(k*.5,0,.72)],.045,totholz,7,e,None,1) for k in(-1,1)];[rohr([(-.55,0,z),(.55,0,z)],.035,totholz,7,e,None,1) for z in(.28,.62)]
    for i in range(4):q=leer(T(-.36+.24*i,-.07,.02,-.1,.05*(-1)**i,0),e);(platte2d([(-.04,.05),(-.045,.72),(.045,.72),(.04,.05)],.025,eiseng,.005,q),platte2d([(-.13,.72),(-.13,.77),(.13,.77),(.13,.72)],.05,rost,.008,q),rohr([(0,0,.76),(0,0,.95)],.022,totholz,6,q,None,1)) if i%2 else (rohr([(0,0,0),(0,0,1.15)],.02,totholz,6,q,None,1),platte2d([(-.06,1.1),(0,1.38),(.06,1.1),(0,1.04)],.03,eiseng,.006,q))
@geb
def halle(st):# Waffenhof, in dem Schwerter allein üben, Wahrzeichen: Hantel
    S(31);g=plateau(2.55,st);a=PH(st);S(32);w=2.0;h=[1.15,1.35,1.5][a];y1=1.05;[berg(g,x,y,r,hh,m) for x,y,r,hh,m in((-1.5,1.65,.8,1.35+.2*a,gfels),(1.55,1.6,.75,1.2+.25*a,gfelsd),(0,2.05,.8,1.2+.3*a,gfels))]
    S(33);[rmauer(g,p,q,h,st,.26,lo,hi) for p,q,lo,hi in(((-w*.78,y1-1.05),(-w*.78+.0,y1),.35,.7),((-w*.78,y1-.0),(-.52,y1+.12),.6,1.0),((.52,y1+.12),(w*.78,y1),.5,.9),((w*.78,y1),(w*.78,y1-1.05),.3,.65))][:0];[rmauer(g,p,q,h,st,.26,lo,hi) for p,q,lo,hi in(((-1.6,.05),(-1.42,.95),.35,.75),((-1.42,.95),(-.5,1.12),.65,1.0),((.5,1.12),(1.42,.95),.55,.95),((1.42,.95),(1.6,.05),.35,.7))]
    # Tor aus zwei Pfeilern trägt die Hantel
    hp=[1.3,1.65,1.85][a];s=[.52,.66,.78][a]
    for k in(-1,1):n=Netz();[n.box((k*.72,.95,hp*(i+.5)/6),(.44-.012*i,.44-.012*i,hp/6-.015),T(rz=0),grau(.14),.012) for i in range(6)];n.ob(gst,.025,2,True,g);platte2d([(-.3,0),(-.34,.28),(-.17,.13),(.17,.13),(.34,.28),(.3,0)],.5,gst2,.025,g,T(k*.72,.95,hp-.02))
    Netz().box((0,.98,hp-.18),(1.1,.34,.24)).ob(gst2,.025,2,True,g);platte2d(spb(.92,hp-.32,9),.2,[dunkelh,gumr,gvoll][a],0,g,T(0,1.05,0))
    zz=hp+.12+s*.78;hantel7(g,T(0,.92,zz,0,-.05,-.12),s,s*2.6);[wellen(g,T(0,.92,zz,.25,.1*(-1)**i,0),[(q*s,0)]) for i,q in enumerate((2.05,2.3)[:a])]
    S(34);staender7(g,-1.25,-.28,.55);puppe7(g,1.15,-.55,-.3);hantel7(g,T(1.35,-1.25,.24,0,0,-.6),.22,.8);[laterng(g,k*.75,-1.55,.9,a>0 or k<0) for k in(-1,1)];truemmer(g,[(U(-1.7,1.7),U(-1.5,-.2),U(.07,.15)) for _ in range(8)]);waffen(g,[(-1.75,-.85),(1.8,-.3),(-1.45,-1.2)])
    if a==0:gschwert(g,T(-.1,-.35,.42,.1,.5,0),.75);baumtot(g,-1.95,.2,.7);return
    m=gm(a)
    if a:# Pultdach aus Licht über den Seiten
        for k in(-1,1):P=[(k*1.72,-.05,h),(k*1.5,1.05,h),(k*.95,1.1,h+.42),(k*1.0,-.0,h+.42)];nur(Netz().add([V(p) for p in P],[(0,1,2,3)]).ob(m,0,1,False,g));kl(g,P+[P[0]],.015);[kl(g,[V(P[0]).lerp(V(P[1]),t),V(P[3]).lerp(V(P[2]),t)],.01) for t in(.33,.66)];rsaeule(g,k*1.02,-.02,h+.36,st,.3,.09)
    for i,(x,y,z,r1,r2,q) in enumerate(((-.5,-.35,.72,.75,-.8,1.0),(.45,-.8,.7,-.55,.75,.95),(-.1,-.0,1.5,1.0,-1.1,.8))[:2 if a<2 else 3]):# Klingenpaare
        gschwert(g,T(x-.2*q,y,z-.35,0,r1,0),q);gschwert(g,T(x+.42*q,y-.06,z-.35,0,r2,0),q);schwung(g,T(x+.1*q,y+.04,z-.1),.85*q,.25,1.5) if a>1 or i==0 else 0
        S(36+i);kugeln([(x+.1+U(-.2,.2),y-.12,z+.22+U(-.18,.18),U(.012,.028)) for _ in range(12)],.02,glh,g,6)
    if a>1:[soldat(g,x,y,.8,rz,art) for x,y,rz,art in((-1.25,-1.1,.6,0),(1.0,-1.55,-.5,0),(-.45,-1.75,.1,1),(1.75,-.8,-.7,0))]
def pokal7(par,M):return hier(schatten,lambda:schatten.pokal5(par,M),obsd=gst2,obs=gst,dgold=altgold,vio=gl)
@geb
def arena(st):# versunkener Kampfplatz, Schemen kämpfen, Wahrzeichen: Pokal
    S(41);g=plateau(2.85,st);a=PH(st);S(42);y0=.05;drehk([(1.3,.05),(1e-4,.052)],mat('#56645f',0,.9,.6,4,.3,'#80a098',.3,'#0a1010',.2),48,0,g,T(0,y0,0));[nur(torus(q,.018,gl if a else gumr,g,T(0,y0,.075),54,5)) for q in(1.18,.62)];auf=lambda w:abs(math.remainder(w+pi/2,2*pi))
    if a:hier(schatten,lambda:runen(g,T(0,y0,.08),.9,gl,18,.02))
    for q,(r,z) in enumerate(((1.45,.26),(1.78,.52),(2.1,.8),(2.42,1.08))[:[3,3,4][a]]):# Ränge, versunken und gebrochen
        k=16+3*q;N=Netz();L=Netz();o=U(0,1)
        for i in range(k):
            w=(i+o)*2*pi/k;v=auf(w)
            if v<.55+.1*q:continue
            tief_=(sin(w*2+q)+sin(w*5+1.3*q)*.6)>.75;hh=z*(U(.35,.6) if tief_ else 1) if v<2.0 or tief_ else z;M=T(r*cos(w),y0+r*sin(w),0,U(-.02,.02),U(-.02,.02),w);b=2*pi*r/k*.95
            N.box((0,0,hh/2),(.31,b,hh),M,grau(.16),.01)
            if tief_ and a:L.box((0,0,(hh+z)/2),(.29,b*.95,z-hh),M)
        N.ob((gst,gst2)[q%2],.022,2,True,g);nur(L.ob(gm(a),0,1,False,g)) if a and L.v else 0
    # Säulenkranz hinten, Podest mit Pokal
    S(43);H=[1.7,2.0,2.2][a];W=[pi/2+t for t in(-1.25,-.85,-.45,.45,.85,1.25)];[rsaeule(g,2.12*cos(w),y0+2.12*sin(w),H,st,([.45,.8,1,.7,.55,.85],[.6,.8,1,.7,.55,1],[.6,.8,1,1,.55,1])[a][i],.12) for i,w in enumerate(W)]
    if a:[kl(g,[(q*cos(w),y0+q*sin(w),H+.14+dz) for w in np.linspace(W[i0],W[i1],14)],.02) for q in(1.98,2.26) for dz in((0,.2) if a>1 else(0,)) for i0,i1 in((0,2),(3,5))];[nur(Netz().add([(q*cos(w),y0+q*sin(w),H+.14+dz) for w in np.linspace(W[i0],W[i1],14) for q,dz in((1.98,0),(1.98,.2))],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(13)]).ob(gm(a),0,1,False,g)) for i0,i1 in((0,2),(3,5))]
    berg(g,0,1.95,.72,[1.15,1.35,1.5][a],gfels,11,5,.5);zp=[1.12,1.32,1.47][a];Netz().prisma(ngon(8,.5,pi/8,0,1.95),zp-.12,zp+.06).ob(gst2,.025,2,True,g);s=[.68,.84,1.0][a];pokal7(g,T(0,1.9,zp+.05,0,[.12,0,0][a],0,s));flam6(g,(0,1.9,zp+.05+1.62*s),[.45,.6,.75][a]);[wellen(g,T(0,1.9,zp+1.3*s,.2,.1*(-1)**i,0),[(q*s,0)]) for i,q in enumerate((1.12,1.3)[:a])]
    S(44);[laterng(g,k*.95,-1.75,.95,a>0 or k<0) for k in(-1,1)];waffen(g,[(-.5,.35),(.65,.4),(-.8,-.55),(.2,-.75),(.9,-.4)][:5 if a==0 else 3]);truemmer(g,[(U(-1.0,1.0),U(-.9,.7),U(.06,.13)) for _ in range(6 if a==0 else 3)])
    if a==0:baumtot(g,-2.35,-.7,.7);return
    m=None if a>1 else gumr;e1=soldat(g,-.42,-.12,.95,1.1,0,m);e2=soldat(g,.42,-.2,.95,-1.1,0,m);gschwert(g,T(-.12,-.3,.62,0,.75,0),.7);gschwert(g,T(.2,-.36,.6,0,-.7,0),.7);schwung(g,T(0,-.3,.75),.75,.5,2.4,.35,gm(a))
    if a>1:
        for i,w in enumerate((-.1,.45,1.0,2.15,2.7,3.25)):soldat(g,1.78*cos(w),y0+1.78*sin(w),.72,w+pi/2+pi+0*i if 0 else math.atan2(0,1)+(w-pi/2)*.5,1 if i in(1,4) else 0).location.z=.52
        soldat(g,-.45,-2.1,.78,.1,2);soldat(g,.45,-2.1,.78,-.1,2)
def megalith(par,x,y,z,b,d,h,rz=0,m=None,kip=0):# grob behauener Stein
    v=[];n=9;w0=[1+U(-.1,.1) for _ in range(n)]
    for j,(q,t) in enumerate(((1.0,0),(1.03,.3),(.98,.7),(.86,.94),(.55,1.0))):
        for i in range(n):f=2*pi*i/n;cx=abs(cos(f))**.55*(1 if cos(f)>=0 else -1);cy=abs(sin(f))**.55*(1 if sin(f)>=0 else -1);v.append((b/2*cx*q*w0[i],d/2*cy*q*w0[i],h*t+U(-.02,.02)*(0<j)))
    return Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(4) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(4*n+i for i in range(n))]).ob(m or gst,.025,2,False,par,T(x,y,z,kip,0,rz))
@geb
def schatz(st):# Königsgrab: Hügel mit Steinportal, Münzen schweben, Wahrzeichen: Truhe
    S(61);g=plateau(2.55,st);a=PH(st);S(62);y0=.62;R=1.55;H=[1.15,1.35,1.5][a];gras=mat('#43594a',0,.95,.7,5,.35,'#8fb08a',.7,'#0a140e',.28);n=40;K=9;v=[]# Grabhügel
    for j in range(K+1):
        t=j/K*pi/2;q=R*cos(t)**.8;z=H*sin(t)**.9
        for i in range(n):w=i*2*pi/n;f=1+.035*sin(3*w+1)+.025*sin(7*w+j);v.append((q*f*cos(w),y0+q*f*sin(w),z+(.03*sin(5*w+2*j) if 0<j<K else 0)))
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(K) for i in range(n)]).ob(gras,0,1,True,g)
    for i in range(19):# Kranz aus Randsteinen
        w=i*2*pi/19
        if abs(math.remainder(w+pi/2,2*pi))>.5:megalith(g,(R+.08)*cos(w),y0+(R+.08)*sin(w),-.05,.44,.26,U(.34,.62)*(1.1 if a else .9),w+pi/2,(gst,gst2)[i%2],-U(0,.12))
    S(63);yv=y0-R*.93;hp=[.95,1.05,1.12][a];[megalith(g,k*.5,yv,-.03,.36,.62,hp,0,gst,0) for k in(-1,1)];megalith(g,0,yv-.02,hp-.04,1.62,.72,.32,.04,gst2);[megalith(g,k*.98,yv+.2,-.03,.34,.42,hp*.72,k*.3,gst2,-.05) for k in(-1,1)];Netz().box((0,yv+.12,hp*.48),(.72,.3,hp*.96)).ob(dunkelh,0,1,True,g)
    tuerl=megalith(g,[-.1,-.4,-.62][a],yv-.38,-.02,.64,.14,hp*.86,[.05,.15,.4][a],gst2,-.08);(nur(Netz().box((0,yv-.04,hp*.46),(.66,.02,hp*.9)).ob(gl if a>1 else gumr,0,1,True,g)) if a else 0);wellen(g,T(0,yv-.39,hp+.14,pi/2,0,0),[(.1,0)]) if a else torus(.1,.014,dunkelh,g,T(0,yv-.39,hp+.14,pi/2,0,0),20,5)
    S(64);s=[.95,1.2,1.4][a];zt=H-.03;yt=y0+.0;megalith(g,0,yt,zt-.06,1.5*s**.5,1.05,.24,0,gst);truhe7(g,T(0,yt-.05,zt+.17),s);mz=lambda *q:MZ7(*q);mz(1.05,-1.1,0,.28+.06*a,.15+.07*a,45+40*a,g);mz(-.95,-1.2,0,.18,.1,24,g) if a else 0
    S(65);[megalith(g,k*1.55,-.45,-.03,.3,.26,[.95,1.15,1.3][a]*(1 if k<0 else .7),k*.2,gst,0) for k in(-1,1)];[laterng(g,k*.78,-1.45,.85,a>0 or k>0) for k in(-1,1)];waffen(g,[(-1.6,-1.0),(1.7,-.95),(-.35,-1.75)])
    if a==0:baumtot(g,-1.7,1.0,.95);[kugel((U(-1.2,1.2),y0-U(.2,1.0),H*.62),.08,moos,g,n=8) for _ in range(0)];return
    m=gm(a);r=[0,.72,.86][a];zb=zt+.16;hs=[0,1.3,1.6][a]# Baldachin des Königs
    for sx in(-1,1):
        for sy in(-1,1):nur(drehk([(.09,0),(.06,.06),(.055,hs-.08),(.1,hs)],m,12,0,g,T(sx*r,yt+sy*.42,zb)));kl(g,[(sx*r,yt+sy*.42,zb),(sx*r,yt+sy*.42,zb+hs)],.01)
    C=[(-r-.1,yt-.52,zb+hs),(r+.1,yt-.52,zb+hs),(r+.1,yt+.52,zb+hs),(-r-.1,yt+.52,zb+hs)];sp=(0,yt,zb+hs+[0,.55,.7][a]);nur(Netz().add(C+[sp],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]).ob(m,0,1,False,g));kl(g,C+[C[0]],.016);[kl(g,[c,sp],.014) for c in C];kr=leer(T(0,yt,sp[2]+.02,0,0,0,1.15),g);wellen(kr,T(),[(.2,0)],.03);[nur(Netz().prisma(ngon(4,.045),0,.22 if i%2 else .14,.1).ob(glh,0,1,False,kr,T(.2*cos(w),.2*sin(w),0))) for i,w in enumerate(np.arange(0,6.2,pi/4))]
    k=[0,16,34][a];gmuenzen(g,[((.75+.95*t)*cos(t*9),yt-.25+(.55+.5*t)*sin(t*9),zt+.35+(1-t)*1.9,.075) for t in np.linspace(0,1,k)],altgold);gmuenzen(g,[(U(-1.4,1.4),U(-1.4,-.6),U(.6,1.9),.06) for _ in range(k//2)])
    if a>1:[soldat(g,x,y,.85,rz,art) for x,y,rz,art in((-.68,-1.5,.1,0),(.55,-1.7,-.1,0),(-1.35,-1.35,.3,1),(1.6,-1.25,-.3,0))]
def gpflanze(par,x,y,s,art,m):# Pflanze aus Licht: 0 Ähre, 1 Kohl, 2 Ranke
    e=leer(T(x,y,.1,0,0,U(0,3),s),par)
    if art==0:[(kl(e,[(dx,0,0),(dx*1.6,.02,.3),(dx*2.6,0,.5)],.012),nur(kugel((dx*2.7,0,.56),.045,glh,e,(.8,.8,2),8))) for dx in(-.07,0,.07)]
    elif art==1:nur(kugel((0,0,.12),.13,m,e,(1,1,.85),12));[nur(platte2d([(0,0),(.1,.12),(.06,.26),(-.06,.26),(-.1,.12)],.012,m,0,e,T(.12*cos(w),.12*sin(w),.0,-.5,0,w+pi/2))) for w in np.arange(0,6.2,pi/3)];kl(e,[(.13*cos(w),.13*sin(w),.12) for w in np.linspace(0,2*pi,12)],.009)
    else:kl(e,[(.09*cos(t*7),.09*sin(t*7),.65*t) for t in np.linspace(0,1,14)],.014);[nur(kugel((.12*cos(t*7),.12*sin(t*7),.65*t),.045,glh,e,n=8)) for t in(.3,.55,.8,1.0)]
def beet7(par,x,y,l,b,rz,a,art):# Steinbeet: verdorrt, später mit Lichtpflanzen
    e=leer(T(x,y,0,0,0,rz),par);n=Netz()
    for p,q in(((-l/2,-b/2),(l/2,-b/2)),((l/2,-b/2),(l/2,b/2)),((l/2,b/2),(-l/2,b/2)),((-l/2,b/2),(-l/2,-b/2))):mauer(n,p,q,0,.17,.1,.17,.24)
    n.ob(gst,.016,2,True,e);Netz().box((0,0,.06),(l-.1,b-.1,.1)).ob(mat('#2e2a26',0,.95,.8,6,.2,'#5c544a',.6,'#080605',.25),.02,1,True,e);k=int(l/.23)
    for i in range(k):
        X=-l/2+l*(i+.5)/k;rohr([(X+U(-.05,.05),0,.08),(X+U(-.05,.05),U(-.05,.05),.25),(X+U(-.14,.14),U(-.1,.0),.32)],lambda t:.016*(1-t)+.004,totholz,5,e)
        if a and (a>1 or i%2):gpflanze(e,X,U(-.04,.04),.85 if a>1 else .7,art,gm(a))
@geb
def farm(st):# verdorrter Garten, die Pflanzen sind aus Licht, Wahrzeichen: Apfel im alten Baum
    S(71);g=plateau(2.55,st);a=PH(st);S(72);[berg(g,x,y,r,h,m) for x,y,r,h,m in((-1.6,1.5,.7,1.0+.2*a,gfelsd),(1.65,1.45,.7,1.15+.2*a,gfels))];y0=.55;H=[1.75,2.0,2.2][a]
    S(73);rohr([(-.05,y0,-.05),(.12,y0-.03,.45),(-.1,y0,1.0),(.06,y0,H)],lambda t:.3*(1-t)**.8+.1,totholz,12,g)# alter Baum
    for i in range(7):w=i*.9+.2;rohr([(0,y0,.22),(.36*cos(w),y0+.36*sin(w),.1),(.72*cos(w+.2),y0+.72*sin(w+.2),.0)],lambda t:.13*(1-t)+.02,totholz,7,g)
    A=[]
    for i in range(9):w=i*2.4+.5;z=.85+.11*i;l=1.25-.05*i;p=V((l*cos(w),y0+l*.75*sin(w),z+.75+.1*a));A.append(p);rohr([(0,y0,z),(p.x*.45,y0+(p.y-y0)*.45,z+.22),tuple(p)],lambda t:.09*(1-t)+.014,totholz,7,g);[rohr([V((p.x*.45,y0+(p.y-y0)*.45,z+.22)).lerp(p,.4),p+V((U(-.35,.35),U(-.3,.3),U(.05,.35)))],lambda t:.03*(1-t)+.005,totholz,5,g,None,3) for _ in range(3)]
    if a:# Krone aus Licht
        S(74);C=[(p.x*.95,y0+(p.y-y0)*.9,p.z+.12,U(.4,.55)) for p in A]+[(0,y0,H+.35,.62)]
        for x,y,z,r in C if a>1 else C[::2]+[C[-1]]:nur(kugel((x,y,z),r,gm(a),g,(1.15,1.0,.72),18))
        nur(kugeln([(x+r*1.1*cos(w)*cos(b),y+r*sin(w)*cos(b),z+r*.72*sin(b),U(.02,.04)) for x,y,z,r in C for w,b in[(U(0,6.3),U(-.3,1.3)) for _ in range(9 if a>1 else 4)]],.03,glh,g,6));nur(kugeln([(x+r*.7*cos(w),y-r*.8,z-r*.45,.075) for x,y,z,r in C[:-1] for w in(U(1.5,4.5),)],.075,glf,g,10))
    s=[.72,.9,1.08][a];za=[H+.12,H+.92,H+1.08][a];hier(koenig,lambda:koenig.apfel(g,T(0,y0-.1,za,0,.1,0,s),mat('#b8202c',0,.25,.08,4,.4,'#ff9080',.4,'#1c0408',.12,coat=.6,emi='#ff2030',es=.18)),eiche=totholz,gruen=patina7);[wellen(g,T(0,y0-.1,za+.48*s,.25,.12*(-1)**i,0),[(q*s,0)]) for i,q in enumerate((.82,1.0)[:a])]
    S(75);[beet7(g,x,y,l,b,rz,a,art) for x,y,l,b,rz,art in((-1.05,-.72,1.15,.42,.12,1),(1.05,-.72,1.15,.42,-.12,0),(-.98,-1.38,.9,.36,.2,0),(1.0,-1.38,.9,.36,-.2,2))];S(76);rmauer(g,(-2.0,.1),(-1.45,.85),.8,st,.22,.4,.9);rmauer(g,(1.45,.85),(2.0,.1),.8,st,.22,.3,.8);[laterng(g,k*.36,-1.72,.85,a>0 or k<0) for k in(-1,1)];drehk([(.2,0),(.26,.2),(.25,.36),(.21,.36),(.2,.1),(1e-4,.1)],totholz,14,.01,g,T(1.75,-.35,0,.5,0,.4));truemmer(g,[(U(-1.9,1.9),U(-.5,.1),U(.06,.12)) for _ in range(6)])
    if a>1:[saenger(g,x,y,.8,rz) for x,y,rz in((-.3,-1.0,.5),(.35,-.5,-.6))];soldat(g,-1.85,-.65,.78,.4,0);soldat(g,1.85,-1.0,.78,-.4,1)
@geb
def brunnen(st):# trockener Brunnen, Wasser aus Licht, Wahrzeichen: Herz
    S(81);g=plateau(2.45,st);a=PH(st);S(82);y0=.3;R=[1.15,1.22,1.28][a];e=leer(T(0,y0,0),g);f=bruch(5,.55,.62,1.05);auf=lambda w:abs(math.remainder(w+pi/2+.5,2*pi));n=Netz();turm(n,0,0,0,.52,R*1.03,R,.18,.3,.2,oeffn=lambda w,z:a==0 and auf(w)<.4 and z>.2);n.ob(gst,.02,2,True,e);drehk([(R*1.2,0),(R*1.2,.09),(R*.9,.09)],gst2,40,.02,e);drehk([(R*.84,.12),(1e-4,.12)],mat('#55605a',0,.95,.8,5,.2,'#8a9a94',.3,'#141a18',.25),36,0,e)
    N=Netz();[N.box((0,0,0),(.27,2*pi*R/18*.93,.1),T(R*.95*cos(w),R*.95*sin(w),.56,U(-.03,.03),U(-.03,.03),w),grau(.14),.008) for i,w in enumerate(np.arange(18)*2*pi/18) if not(a==0 and auf(w)<.5) and i!=11];N.ob(gst2,.02,2,True,e)
    zs=[1.35,1.7,1.95][a];S(83)# gesprungene Säule mit Schalen
    rsaeule(e,0,0,zs,1,1.0,.17);r1=[.55,.66,.74][a];zz=.95;drehk([(.16,zz-.22),(r1*.6,zz-.16),(r1,zz),(r1,zz+.07),(r1*.9,zz+.07),(r1*.75,zz-.02),(1e-4,zz-.04)],gst,26,.012,e)
    s=[.66,.84,1.0][a];zh=zs+.22+.68*s;q=leer(T(0,-.05,zh,0,[.1,0,0][a],0,s),e);K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];platte2d([(x*1.2,z*1.2-.01) for x,z in K],.16,altgold,.03,q,T(0,.12,0));wild.herz(q,T());[wellen(e,T(0,0,zh,.3,.12*(-1)**i,0),[(w*s,0)]) for i,w in enumerate((.98,1.16)[:a])]
    S(84);[bogenr(g,x,y,.62,h,st,rz,gz,.24) for x,y,h,rz,gz in((-1.28,1.35,1.35,.45,.55),(0,1.72,1.5,0,1.0),(1.28,1.35,1.35,-.45,.35))];[laterng(g,k*1.05,-1.4,.9,a>0 or k<0) for k in(-1,1)];waffen(g,[(-1.75,-.4),(1.8,-.45),(1.45,-1.05)]);truemmer(g,[(U(-1.5,.1),U(-1.6,-1.1),U(.07,.16)) for _ in range(6)])
    if a==0:nur(kugel((.2,-.5,.16),.09,glh,e,(1.6,1.2,.25),10));flam6(e,(-.35,-.55,.14),.42);baumtot(g,-1.85,.45,.75);rohr([(1.3,-.9,.06),(1.55,-.95,.4)],.02,totholz,6,g,None,1);return
    m=gm(a);nur(drehk([(R*.84,[0,.3,.46][a]),(1e-4,[0,.3,.46][a])],gvoll if a>1 else gumr,44,0,e));wellen(e,T(0,0,[0,.31,.47][a]),[(R*.8,0),(R*.5,0),(R*.28,0)][:1+a],.012);nur(drehk([(r1*.88,zz+.05),(1e-4,zz+.05)],glf,30,0,e))
    k=[0,8,14][a]
    for i in range(k):# Strahlen aus Licht
        w=i*2*pi/k+.2;c,d=cos(w),sin(w);nur(rohr([(r1*.95*c,r1*.95*d,zz+.07),(r1*1.12*c,r1*1.12*d,zz+.02),(r1*1.22*c,r1*1.22*d,zz-.3),(r1*1.26*c,r1*1.26*d,[0,.32,.48][a])],lambda t:.034*(1-.4*t),(glh,gl)[i%2],7,e))
    if a>1:
        for i in range(9):w=i*2*pi/9;c,d=cos(w),sin(w);nur(rohr([(.12*c,.12*d,zs+.02),(.3*c,.3*d,zs+.32),(.52*c,.52*d,zs+.1),(.6*c,.6*d,zz+.1)],lambda t:.024*(1-.4*t),glh,6,e))
        for w in(-2.35,-1.57,-.8):c,d=cos(w),sin(w);nur(rohr([(R*.95*c,R*.95*d,.62),(R*1.13*c,R*1.13*d,.55),(R*1.17*c,R*1.17*d,.05)],lambda t:.07*(1-.2*t),gvoll,8,e));nur(kugel((R*1.3*c,R*1.3*d,.05),.2,glf,e,(1.4,1.1,.12),14))
        [saenger(g,x,y,.8,rz) for x,y,rz in((-1.55,-.95,.7),(1.55,-.8,-.7))];soldat(g,-.5,-1.75,.78,.1,0);soldat(g,.5,-1.75,.78,-.1,0)
    S(86);nur(kugeln([(U(-R,R)*.8,U(-R,R)*.8,U(.7,zs+.8),U(.015,.035)) for _ in range(18*a)],.02,glh,e,6))
def waage7(par,M,b,st):# große Waage: eine Hälfte alt, eine aus Licht
    a=PH(st);e=leer(M,par);ti=[.3,.12,0][a];d=leer(T(0,0,0,0,ti,0),e);L=[(-b,0,-.06),(-b*.5,0,.07),(0,0,.12),(b*.5,0,.07),(b,0,-.06)];rohr(L[:3],lambda t:.045+.05*t,eiseng,10,d)
    rohr(L[2:4] if a==0 else L[2:],lambda t:.095-.05*t,eiseng,10,d,None,1 if a==0 else 6) if a!=1 else (rohr(L[2:4],.075,eiseng,10,d,None,1),nur(rohr(L[3:],.055,glh,8,d,None,1)));drehk([(.17,-.13),(.2,0),(.17,.13)],altgold,24,.02,d,T(0,0,.1,pi/2,0,0))
    for k in(-1,1):
        p=T(0,0,0,0,ti,0)@V((k*b,0,-.06));li=k>0
        if li and a==0:continue
        h=.72;q=leer(T(*p),e);m=eiseng
        def bau7():
            [rohr([(0,0,0),(.33*cos(w),.33*sin(w),-h)],.013,rost,5,q,None,1) for w in(pi/2,pi/2+2.1,pi/2+4.2)];drehk([(1e-4,-h-.13),(.2,-h-.1),(.36,-h),(.38,-h+.03),(.34,-h+.02),(1e-4,-h-.06)],altgold if a>1 or not li else m,28,.0,q);torus(.375,.02,bronze6,q,T(0,0,-h+.02),28,6)
        alsgeist(bau7,gvoll) if li and a==1 else bau7()
        if not li:hier(wild,lambda:wild.muenzen(0,0,-h-.03,.26,.18,40,q),gold=altgold,goldd=bronze6)
        else:[schrift(q,(U(-.12,.12),U(-.1,.1),-h+.05+.1*i),(0,0,U(-.6,.6)),.55,0,None if a>1 else gvoll) for i in range(4)]
    if a==0:# abgestürzte Schale
        drehk([(1e-4,-.13),(.2,-.1),(.36,0),(.38,.03),(.34,.02),(1e-4,-.06)],bronze6,28,0,par,T(1.25,-.95,.2,.5,.3,0));rohr([(.75,-1.15,.06),(1.05,-1.1,.09),(1.3,-1.3,.06)],.016,rost,5,par)
@geb
def bank(st):# Kammer der alten Schulden mit Waage, Wahrzeichen: Goldmünze
    S(91);g=plateau(2.55,st);a=PH(st);S(92);H=[1.75,2.05,2.3][a];[berg(g,x,y,r,h,m,sp=.35) for x,y,r,h,m in((0,2.0,1.45,H*1.06,gfels),(-1.6,1.4,.8,H*.6,gfelsd),(1.65,1.35,.8,H*.7,gfelsd))];S(93)
    # Schauwand: Tresortor im Fels, alte Säulen
    n=Netz();mauer(n,(-1.35,.42),(1.35,.42),0,1.38,.3,.23,.42,oeffn=lambda s,z:abs(s-1.35)<.5 and z<1.18);n.ob(gst,.02,2,True,g);[rsaeule(g,x,.2,1.35,st,q,.12) for x,q in zip((-1.15,-.72,.72,1.15),([.8,1,.6,.3],[1,1,.6,.4],[1,1,.6,.4])[a])];Netz().box((0,.5,.6),(1.0,.1,1.2)).ob(dunkelh,0,1,True,g)
    t=leer(T(-.5,.3,.62,0,0,[0,-.75,-1.5][a]) if a else T(-.5,.3,.62),g);drehk([(.52,-.08),(.55,0),(.52,.08)],eiseng,40,.02,t,T(.5,0,0,pi/2,0,0));[torus(q,.03,rost,t,T(.5,-.09,0,pi/2,0,0),36,6) for q in(.45,.22)];[rohr([(.5+.08*cos(w),-.12,.08*sin(w)),(.5+.4*cos(w),-.12,.4*sin(w))],.025,rost,6,t,None,1) for w in np.arange(0,6.2,pi/3)];kugel((.5,-.12,0),.08,altgold,t,n=12)
    if a:nur(Netz().box((0,.43,.58),(.98,.02,1.14)).ob(gl if a>1 else gumr,0,1,True,g));MZ7(.12,.12,0,.32,.2,60,g)
    [Netz().box((0,.3,1.44),(2.9,.6,.15)).ob(gst2,.03,2,True,g)]
    if a:m=gm(a);P=[(-1.5,0),(0,.62),(1.5,0)];nur(platte2d(P,.4,m,0,g,T(0,.28,1.52)));[kl(g,[(x,.28+q*.2,1.52+z) for x,z in P+[P[0]]],.017) for q in(-1,1)]
    # Waage auf dem Giebel, darüber die Münze
    yb=-.12;zw=[2.15,2.7,3.05][a];rohr([(0,yb+.35,1.45),(0,yb+.3,1.8),(0,yb,zw+.08)],lambda t:.12-.04*t,eiseng,12,g);waage7(g,T(0,yb-.02,zw),[1.15,1.28,1.38][a],st);s=[.5,.62,.74][a];z=zw+.2+s;m_=leer(T(0,yb-.04,z,0,[.1,0,0][a],0,s),g);wild.muenze(m_,Matrix.Identity(4),altgold,dkl7);wellen(g,T(0,yb,z,pi/2,0,0),[(s*1.12,0),(s*1.28,0)][:a])
    S(95);MZ7(-1.05,-1.0,0,.26,.14,40,g);[laterng(g,k*.6,-1.35,.9,a>0 or k<0) for k in(-1,1)];[schrift(g,(U(-1.6,1.7),U(-1.6,-.7),.07),(0,0,U(0,3)),.45,0) for _ in range(4)];truemmer(g,[(U(-1.8,1.8),U(-1.3,-.2),U(.07,.15)) for _ in range(6)])
    if a==0:baumtot(g,-1.9,-.25,.75);return
    gmuenzen(g,[(U(-1.5,1.5),U(-1.0,-.4),U(.7,2.0),.065) for _ in range(9*a)],altgold)
    if a>1:[saenger(g,x,y,.8,rz) for x,y,rz in((-1.5,-.55,.4),(1.5,-.6,-.4))];[soldat(g,x,y,.82,rz) for x,y,rz in((-.45,-1.65,.1),(.45,-1.65,-.1))]
@geb
def radio(st):# Signalturm mit Geisterhorn, Wahrzeichen: Horn
    S(101);g=plateau(2.4,st);a=PH(st);S(102);y0=.4;[berg(g,x,y,r,h,m,sp=q) for x,y,r,h,m,q in((0,y0+.25,1.3,.85,gfels,.55),(-1.35,.95,.7,1.1,gfelsd,.12),(1.4,.9,.65,.85+.15*a,gfels,.12),(.5,1.6,.7,1.3,gfelsd,.12))];z0=.66;h=[1.15,1.6,1.9][a];r=.62
    S(103);f=bruch(9,h,[.6,.55,.55][a],[1.0,.8,.8][a]);n=Netz();turm(n,0,y0,z0,h,r*1.1,r,.2,.3,.16,oeffn=lambda w,z:z-z0>f(w));n.ob(gst,.018,2,True,g);drehk([(r*.96,z0),(r*.9,z0+h*.5)],dunkelh,18,0,g,T(0,y0,0));bogenr(g,0,y0-r*1.06,.36,.62,1,0,1.0,.16).location.z=z0;platte2d(spb(.36,.56,7),.1,dunkelh if a==0 else gl,0,g,T(0,y0-r*1.04,z0))
    for i in range(7):Netz().box((0,0,0),(.62-.02*i,.24,.14),T(.0+.0*i,y0-r-.18-.17*(6-i),.07+.095*i)).ob((gst,gst2)[i%2],.02,2,True,g)# Aufgang
    [Netz().box((0,0,0),(.09,.06,.3),T(r*1.04*cos(w),y0+r*1.04*sin(w),z0+h*q,0,0,w+pi/2)).ob(gl if a else dunkelh,.008,1,True,g) for w,q in((-pi/2,.52),(-pi/2-.85,.36),(-pi/2+.85,.44))]
    zt=z0+h;m=gm(a)
    if a:
        nur(drehk([(r*1.0,z0+h*.55),(r,zt),(r*1.3,zt+.1),(r*1.3,zt+.3)],m,30,0,g,T(0,y0,0),deckel=False));wellen(g,T(0,y0,0),[(r*1.01,zt),(r*1.3,zt+.1),(r*1.3,zt+.3)]);[kl(g,[(r*cos(w),y0+r*sin(w),z0+h*.6),(r*cos(w),y0+r*sin(w),zt),(r*1.3*cos(w),y0+r*1.3*sin(w),zt+.1),(r*1.3*cos(w),y0+r*1.3*sin(w),zt+.3)],.012) for w in np.arange(0,6.2,pi/5)]
        if a>1:[lkasten(g,(r*1.27*cos(w),y0+r*1.27*sin(w),zt+.4),(.16,.12,.2),m,w) for w in np.arange(0,6.2,pi/5)]
        zt+=.12
    else:zt=z0+h*.72;Netz().prisma(ngon(9,r*.98,.2,0,y0),zt-.1,zt+.04).ob(totholz,.02,2,True,g)
    drehk([(.34,zt-.03),(.4,zt+.1),(.3,zt+.16)],gst2,16,.02,g,T(0,y0,0));s=[.86,1.02,1.18][a];e,k_=horn7(g,T(0,y0,zt+.1,0,0,-.75),s);S(104);wellen(e,k_,[(.72+.17*i,.72+.17*i) for i in range(1,[2,3,4][a])] if a else [],.02)
    [flam6(g,(x,y,z),q) for x,y,z,q in((-1.38,.92,1.0,.5),(1.42,.88,.78+.15*a,.5))[:1+(a>0)]];S(105);[laterng(g,k*.72,-1.3,.9,a>0 or k<0) for k in(-1,1)];waffen(g,[(-1.55,-.55),(1.6,-.6),(-1.2,-1.2)]);truemmer(g,[(U(.6,1.6),U(-1.2,-.4),U(.08,.17)) for _ in range(8)])
    if a==0:baumtot(g,1.75,-.05,.8);return
    for i,(x,y,z,q) in enumerate(((-1.15,-.2,1.9,.9),(1.2,-.3,2.4,.8),(1.35,-.1,1.55,.65),(-1.3,-.1,2.7,.6))[:2 if a<2 else 4]):e_=leer(T(x,y,z,0,.2*(-1)**i,0,q),g);nur(platte2d([(0,.05),(.2,.24),(.52,.2),(.34,.05),(.16,-.02),(0,-.14),(-.16,-.02),(-.34,.05),(-.52,.2),(-.2,.24)],.03,m,0,e_));kl(e_,[(-.52,-.02,.2),(-.2,-.02,.24),(0,-.02,.05),(.2,-.02,.24),(.52,-.02,.2)],.012)# Geistraben
    if a>1:[soldat(g,x,y,.8,rz,art) for x,y,rz,art in((-1.35,-.75,.3,2),(1.35,-.75,-.3,2),(-.42,-1.65,.1,0),(.42,-1.65,-.1,1))]
def schattensoldat(par,x,z,s,m,art=0,tiefe=0):# Heerfigur im Lichtbild, flach
    P=[(-.1,0),(-.13,.4),(-.17,.62),(-.08,.7),(-.1,.86),(0,1.0),(.1,.86),(.08,.7),(.17,.62),(.13,.4),(.1,0)];o=[platte2d([(x+u*s,z+v*s) for u,v in P],.02,m,0,par,T(0,tiefe,0)),platte2d([(x+(.24+u)*s,z+v*s) for u,v in((-.012,0),(-.012,1.3),(-.05,1.3),(0,1.5),(.05,1.3),(.012,1.3),(.012,0))],.02,m,0,par,T(0,tiefe,0))]
    if art:o.append(platte2d([(x+(.25+u)*s,z+v*s) for u,v in((0,1.28),(.42,1.22),(.34,1.05),(.44,.86),(0,.84))],.02,m,0,par,T(0,tiefe,0)))
    [nur(q) for q in o]
bildm=vflamm('#c8ffe0','#3cc888','#0c4a3c',.95);bildd=vflamm('#4a8a74','#2a5a4c','#12302a',.6)
@geb
def kino(st):# Felswand, an der alte Schlachten als Lichtbild laufen, Wahrzeichen: Filmrolle
    S(111);g=plateau(2.6,st);a=PH(st);S(112);b=[2.0,2.3,2.5][a];h=[1.2,1.45,1.6][a];y0=1.0;z0=.34
    v=[];n=15# glatt gehauene Wand mit zerklüftetem Rand
    P=[(-b/2-.5,0),(-b/2-.42,.7),(-b/2-.5,1.1),(-b/2-.28,h+.4),(-b/2+.2,h+.62),(-.55,h+.58),(-.25,h+.82),(.3,h+.84),(.62,h+.56),(b/2-.2,h+.66),(b/2+.26,h+.36),(b/2+.48,1.05),(b/2+.4,.6),(b/2+.52,0)];platte2d(P,.55,gfels,.05,g,T(0,y0+.3,0),1);S(113);[berg(g,x,y,r,hh,m) for x,y,r,hh,m in((-b/2-.35,y0+.35,.6,h*.95,gfelsd),(b/2+.4,y0+.3,.6,h*1.1,gfels),(-.7,y0+.95,.9,h*1.25,gfelsd),(.9,y0+.9,.9,h*1.15,gfels))]
    yw=y0-.0;[Netz().box((0,yw,z),(b+.2,.12,.1)).ob(gst,.02,2,True,g) for z in(z0-.05,)];[Netz().box((k*(b/2+.06),yw,z0+h*.5+(0 if k<0 else -h*.1)),(.13,.12,h*(1 if k<0 else .8))).ob(gst,.02,2,True,g) for k in(-1,1)];nur(platte2d([(-b/2,0),(-b/2,h),(b/2,h),(b/2,0)],.04,[mat('#4c5856',0,.8,.4,5,0,None,.4,'#080c0c',.15),bildd,bildm][a],0,g,T(0,yw,z0)))
    yb=yw-.05;S(114);dm=mat('#1c2624',0,.9,0,5,0,None,0,var=0) if a==0 else nachts;sc=lambda L,m,d=0:nur(platte2d(L,.02,m,0,g,T(0,yb-d,z0)));B=b/2
    sc([(-B,0),(-B,h*.34),(-B*.7,h*.5),(-B*.45,h*.36),(-B*.1,h*.62),(B*.2,h*.38),(B*.55,h*.55),(B,h*.3),(B,0)],mat('#2a3835',0,.9,0,5,0,None,0,var=0) if a==0 else leucht('#1c7a58',.8 if a>1 else .5));sc([(-B,0),(-B,h*.12),(-B*.3,h*.17),(B*.3,h*.1),(B,h*.16),(B,0)],dm,.012)
    if a:nur(drehk([(h*.13,0),(1e-4,.01)],glh,30,0,g,T(B*.62,yb-.01,z0+h*.78,pi/2,0,0)))
    k=[5,8,11][a]
    for i in range(k):
        x=-B*.9+b*.9*(i+.35)/k
        if a>1 and x>B*.3:continue
        schattensoldat(g,x,z0+h*.1,h*(.46+.05*(i%3)),dm,i%4==1,yb-.022)
    if a>1:nur(platte2d([(B*.42,h*.12),(B*.46,h*.5),(B*.4,h*.66),(B*.52,h*.6),(B*.58,h*.74),(B*.64,h*.62),(B*.72,h*.42),(B*.9,h*.36),(B*.94,h*.12),(B*.88,h*.3),(B*.62,h*.3),(B*.6,h*.12),(B*.56,h*.3),(B*.5,h*.12)],.02,dm,0,g,T(0,yb-.03,z0)))# Schlachtross
    S(115);[drehk([(.17,-.05),(.2,.0),(.05,.06)],bronze6,16,.01,g,T(k_*(B+.06),yw-.08,z0+h*.98,pi/2,0,0)) for k_ in(-1,)]
    s=[.52,.64,.76][a];zr=h+[.8,.86,.86][a]+.9*s;yr=y0+.02;rolle7(g,T(0,yr,zr,pi/2,0,[.0,0,0][a]),s);[torus(.0+q*s,.016,glh,g,T(0,yr,zr,pi/2,0,0),44,5) for q in(1.06,1.2)[:a]]
    for j in range([1,2,2][a]):# Steinbänke
        for x in((-.85,0,.85) if j==0 else(-.45,.45)):yy=-.28-.52*j;Netz().box((0,0,.25),(.68,.26,.09),T(x,yy,0,U(-.04,.04),U(-.05,.05),U(-.06,.06))).ob(gst,.025,2,True,g);[Netz().box((x+q*.23,yy,.11),(.13,.2,.22)).ob(gst2,.02,2,True,g) for q in(-1,1)]
    pr=leer(T(0,-1.45,0),g);drehk([(.24,0),(.18,.08),(.1,.16),(.09,.5),(.26,.66),(.28,.72),(.2,.72)],gst2,16,.015,pr);flam6(pr,(0,0,.7),[.4,.55,.7][a])# Feuerschale wirft das Bild
    if a:C=[(-B*.96,yb-.06,z0+.03),(B*.96,yb-.06,z0+.03),(B*.96,yb-.06,z0+h*.97),(-B*.96,yb-.06,z0+h*.97)];st7=geistm('#8cf8c0',.7,.07,.12,1.5,.9);nur(Netz().add([(0,-1.45,.95)]+C,[(0,1,2),(0,2,3),(0,3,4),(0,4,1)]).ob(st7,0,1,False,g));0
    S(116);[laterng(g,k*1.5,-.75,.9,a>0 or k<0) for k in(-1,1)];waffen(g,[(-1.8,-.2),(1.85,-.25),(-1.15,-1.3),(1.2,-1.25)]);truemmer(g,[(U(-1.8,1.8),U(-1.2,.3),U(.06,.14)) for _ in range(6)])
    if a==0:baumtot(g,1.95,.3,.75);return
    if a>1:[soldat(g,x,y,.8,rz,art) for x,y,rz,art in((-1.42,.35,.25,0),(1.42,.3,-.25,1),(-1.0,-1.55,.2,0),(1.05,-1.5,-.2,0))];[soldat(g,x,-.24,.72,pi) for x in ()]
@geb
def bauplatz(st):
    S(131);g=plateau(2.35,1);S(132);rmauer(g,(-1.2,.5),(.2,.7),.8,1,.24,.3,.8);rsaeule(g,1.0,.2,1.4,1,.35);truemmer(g,[(U(-1.2,1.3),U(-.9,.5),U(.12,.24)) for _ in range(9)]);waffen(g,[(-.9,-.9),(1.2,-.8),(.3,-1.2)]);baumtot(g,-1.5,-.1,.8);flam6(g,(0,-.35,.12),.6);laterng(g,-.95,-1.35,.9)
SK={('radio',5):.93,('radio',3):.97,('oper',5):.97}
def geisterlicht():
    def sun(dv,e,c,w):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c);l.angle=w;o=bpy.data.objects.new('s',l);o.visible_glossy=False;bpy.context.scene.collection.objects.link(o);o.rotation_euler=(-V(dv)).to_track_quat('-Z','Y').to_euler()
    sun((-1.0,1.0,.4),2.0,'#7affc0',.2);sun((1,.2,.5),1.0,'#8ad8d0',.3)
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);g=plateau(2.55,st);a=PH(st);S(122);wk.kammer(g,a,wk.pal(gross=0.94,wandart='stein',wand=gst,wand2=gst2,rahmen=bronze6,rand=altgold,dach=patina7,fenster=dunkelh if a==0 else gl,tuer=totholz,holz=totholz,stoff=dkl7,licht=glf,kugel=mat('#5cf0a4',0,.05,0,5,0,None,0,var=0,coat=1,emi='#5cf0a4',es=0.9),auge=glf,ring=glf,wf=fahl,z0=0))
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
