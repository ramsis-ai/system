# Zeitalter 9, Eiszeit (Stilprobe): gefrorener See, Schnee, Silber, warme Fenster. python eis.py <name> <stufe 1|3|5> [Proben] [Breite] [t]
# Erkennungszeichen: Sockel ist ein zugefrorener See mit Schneewehen und Eiszapfen am Rand, warmes Licht nur aus Fenstern und Laternen. Stufe 1 Schneehütte, 2 Eishalle, 3 Eispalast unter Nordlicht
import sys;import geister,blut,schatten,koenig,wild;import lava as LV;from geister import *
import kit
schn=mat('#eef4fb',0,.85,.35,3,.15,'#ffffff',.55,'#8fb0dc',.05,sheen=.2);eis=mat('#78bdec',.05,.14,.12,3.5,.7,'#ffffff',.3,'#1f64ac',.12,coat=.7,emi='#3a9ae8',es=.1);eisd_=mat('#4a8fca',.05,.16,.12,3.5,.7,'#dff4ff',.4,'#0c3a78',.14,coat=.7,emi='#2a7ad0',es=.08);eish=mat('#c8ecff',.0,.12,.1,4,.6,'#ffffff',.25,'#4a90d0',.08,coat=.7,emi='#8ad4ff',es=.14);silb=mat('#c4ccd8',.85,.26,.12,7,.7,'#ffffff',.5,'#2a3850',.08);silbd=mat('#7a879c',.8,.34,.15,7,.7,'#eaf2ff',.55,'#101828',.1);holz9=mat('#6a4630',0,.75,.4,7,.5,'#c89a70',.65,'#180a04',.16);fels9=mat('#5a6a80',0,.75,.6,3,.7,'#c8d8ec',.75,'#0c1424',.2);warm=vflamm('#fff0b8','#ffb84a','#f07a1c',1.35);warmg=leucht('#ffb23c',1.6,'#ffe9a8');dunk9=mat('#16233a',0,.9,0,5,0,None,0,var=0);eisgl=leucht('#7ad8ff',1.35,'#e8fcff');wfl=vflamm('#fff4c0','#ffb03a','#ff7a18',1.5);stoff9=mat('#b02a34',0,.8,.4,8,.3,'#ff9a90',.5,'#2a0408',.1);tanne=mat('#1f5a4a',0,.8,.4,6,.4,'#7ac0a0',.6,'#04140e',.16)
def seemat():# Eisfläche: dunkles Blau, helle Sprünge
    m=LV.rissmat('#4a94cc',1.5,.022,.55,ro=.07,bump=.05,bs=3,kante=.3,kc='#ffffff',dreck=.0,dc='#0c3a70',var=.1,coat=.9);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*lin('#dff6ff'),1);return m
see9=seemat()
def nordm(c=('#4affa0','#4ad8ff','#a05cff'),s=1.25):# Nordlicht: unten hell, oben auslaufend, mit senkrechten Strahlen
    m=bpy.data.materials.new('gn');m.use_nodes=True;n=m.node_tree;N,L=n.nodes,n.links;N.clear();o=N.new('ShaderNodeOutputMaterial');e=N.new('ShaderNodeEmission');e.inputs[1].default_value=s;t=N.new('ShaderNodeBsdfTransparent');x=N.new('ShaderNodeMixShader');u=N.new('ShaderNodeAttribute');u.attribute_name='col';sx=N.new('ShaderNodeSeparateColor');L.new(u.outputs['Color'],sx.inputs[0])
    r=N.new('ShaderNodeValToRGB');k=r.color_ramp.elements;k[0].color=(*lin(c[0]),1);k[0].position=.05;k[1].color=(*lin(c[2]),1);k[1].position=.85;q=k.new(.4);q.color=(*lin(c[1]),1);L.new(sx.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);L.new(sx.outputs[1],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
nordl=nordm()
def nordlicht(par,z,b=2.6,h=1.3,ph=0,y=.9):
    n=90;m_=8;v=[];c=[]
    for i in range(n+1):
        u=-1+2*i/n;x=u*b;yy=y+.42*sin(u*4.2+ph);z0=z+.3*sin(u*2.4+ph)+.18*(1-u*u);st=.62+.38*sin(i*1.9+2*sin(i*.37+ph));f=(1-abs(u)**3)
        for j in range(m_+1):t=j/m_;v.append((x+.16*t*u,yy+.1*t,z0+h*t*(.75+.25*st)));c.append((t,f*(min(1,t*9))*(1-t)**1.25*(.3+.55*st),0))
    N=Netz();N.v=v;N.f=[(i*(m_+1)+j,(i+1)*(m_+1)+j,(i+1)*(m_+1)+j+1,i*(m_+1)+j+1) for i in range(n) for j in range(m_)];N.c=c;N.n=len(v);o=N.ob(nordl,0,1,True,par);o.visible_shadow=False;return o
G={};FL.clear()
geb=lambda f:G.setdefault(f.__name__,f)
ZE_=.62
def haufen(par,L,m=None,h=.05,z=0,k=.12):# Schneewehen aus weichen Hügeln (x,y,r,h)
    f=Feld()
    for x,y,r,hh in L:f.e((x,y,z),(r,r*U(.8,1.1),hh),(0,0,U(0,3)),k,0,0)
    lo=(min(q[0]-q[2] for q in L)-.25,min(q[1]-q[2]*1.1 for q in L)-.25,.0);hi=(max(q[0]+q[2] for q in L)+.25,max(q[1]+q[2]*1.1 for q in L)+.25,z+max(q[3] for q in L)+.2);return f.netz(lo,hi,h,m or schn,par=par)
def zapfen(par,L,m=None):# hängende Eiszapfen (x,y,z,Länge,r)
    N=Netz()
    for x,y,z,l,r in L:
        k=7;v=[(x+r*q*cos(i*2*pi/k),y+r*q*sin(i*2*pi/k),z-l*t) for t,q in((0,1),(.35,.62),(.7,.3)) for i in range(k)]+[(x,y,z-l)];N.add(v,[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i)[::-1] for j in(0,1) for i in range(k)]+[(2*k+i,3*k,2*k+(i+1)%k) for i in range(k)]+[tuple(range(k))],grau(.1))
    return N.ob(m or eish,.0,1,True,par)
def eisk(par,L,m=None):[kristall((x,y,z),r,h,m or (eis,eish,eisd_)[i%3],par,(U(-.18,.18)+ry_*0,0+rx_,U(0,1)),6,.55) for i,(x,y,z,r,h,rx_,ry_) in enumerate(L)]
def see(r=2.5,st=1,frei=.3):# zugefrorener See
    g=leer(VIERTEL);a=PH(st);n=40;w0=[1+U(-.03,.03) for _ in range(n)];Netz().prisma([(r*w0[i]*cos(i*2*pi/n),r*w0[i]*sin(i*2*pi/n)) for i in range(n)],.0,.42,1.0).ob(eisd_,.04,2,True,g);Netz().prisma([(r*.985*w0[i]*cos(i*2*pi/n),r*.985*w0[i]*sin(i*2*pi/n)) for i in range(n)],.4,ZE_-.02).ob(see9,.03,2,True,g)
    L=[]
    for i in range(34):
        w=i*2*pi/34+U(-.05,.05)
        if abs(math.remainder(w+pi/2,2*pi))<frei+.05:continue
        q=r*U(.97,1.06);L.append((q*cos(w),q*sin(w),U(.26,.42),U(.24,.4)+(.12 if sin(w)>.2 else 0)))
    haufen(g,L,h=.045,z=.42,k=.22);haufen(g,[(r*1.16*cos(w),r*1.16*sin(w),U(.22,.36),U(.12,.26)) for w in np.arange(0,6.28,.19) if abs(math.remainder(w+pi/2,2*pi))>frei],h=.045,k=.2)
    zapfen(g,[(r*1.03*w0[i%n]*cos(w),r*1.03*w0[i%n]*sin(w),.5,U(.2,.44),U(.03,.055)) for i,w in enumerate(np.arange(-pi+.1,-.1,.07)) if abs(math.remainder(w+pi/2,2*pi))>frei+.05])
    for j in range(3):Netz().prisma([(x,y) for x,y in((-.62,-r+.12-.28*j),(-.68,-r-.2-.28*j),(.68,-r-.2-.28*j),(.62,-r+.12-.28*j))],-.02,.56-.17*j).ob((eish,schn,eish)[j],.05,3,True,g)
    if a:eisk(g,[(r*1.02*cos(w),r*1.02*sin(w),.1,U(.1,.16),U(.6,1.1),0,0) for w in((.35,.6,2.55,2.8,3.05) if a>1 else(.45,2.7))])
    return leer(T(0,0,ZE_)@VIERTEL)
def laterne9(par,x,y,h=.95,an=1):# Eislaterne auf Holzpfahl
    e=leer(T(x,y,0),par);rohr([(0,0,0),(0,0,h)],.045,holz9,8,e,None,1);kugel((0,0,.02),.15,schn,e,(1,1,.5),12);Netz().box((0,0,h+.14),(.2,.2,.26)).ob(warmg if an else dunk9,.02,2,True,e);[rohr([(a_*.11,b_*.11,h),(a_*.11,b_*.11,h+.28)],.02,silbd,5,e,None,1) for a_ in(-1,1) for b_ in(-1,1)];drehk([(.2,h+.27),(.17,h+.34),(.06,h+.42),(1e-4,h+.43)],schn,14,.0,e);(FL.append((0,0,h+.14,.42,e)) if an else 0)
def iglu(par,x,y,r,a,tief=.55,rz=0):# Kuppel aus Schneeblöcken mit Eingang
    e=leer(T(x,y,0,0,0,rz),par);N=Netz();n=6
    for i in range(n):
        p0,p1=i*(pi/2)/n,(i+1)*(pi/2)/n;pm=(p0+p1)/2;k=max(5,round(2*pi*r*cos(pm)/.42));o=.5*(i%2)
        for j in range(k):
            w=(j+o)*2*pi/k
            if i<2 and abs(math.remainder(w+pi/2,2*pi))<.36:continue
            N.box((0,0,0),(r*(p1-p0)*.93,2*pi*r*cos(pm)/k*.94,.2),T(r*cos(pm)*cos(w),r*cos(pm)*sin(w),r*sin(pm),0,0,0)@Matrix.Rotation(w,4,'Z')@Matrix.Rotation(pi/2-pm,4,'Y')@T(0,0,0,0,0,0),grau(.07),.02,.94)
    N.ob(schn,.035,3,True,e);drehk([(r*.97*cos(q),r*.97*sin(q)) for q in np.linspace(0,pi/2-.01,12)],eis,36,0,e)
    b=r*.36;M=Netz()
    for j in range(3):
        for i in range(7):w=pi*i/6;M.box((0,0,0),(.2,.2,b*.56),T(b*cos(w)*1.02,-r*.86-.19*j,.06+b*1.15*sin(w))@Matrix.Rotation(pi/2-w,4,'Y'),grau(.07),.01)
    M.ob(schn,.03,3,True,e);platte2d([(b*.86*cos(w),max(0,b*1.02*sin(w)+.04)) for w in np.linspace(0,pi,12)],.05,warm if a>=0 else dunk9,0,e,T(0,-r*.86-.16,0));[platte2d([(.09*cos(q),.12*sin(q)) for q in np.linspace(0,2*pi,13)[:-1]],.06,warmg,.0,e,Matrix.Rotation(k*.78,4,'Z')@T(0,-r*.86,r*.62,-.6,0,0)) for k in(-1,1)];return e
def eismauer(N,w,d,h,z0=0,b=.42,hh=.24,x=0,y=0,tuer=0):# Blockwände rundum
    for i in range(max(1,round(h/hh))):
        for (p,q) in(((-w/2,-d/2),(w/2,-d/2)),((w/2,-d/2),(w/2,d/2)),((w/2,d/2),(-w/2,d/2)),((-w/2,d/2),(-w/2,-d/2))):
            l=math.hypot(q[0]-p[0],q[1]-p[1]);k=max(1,round(l/b));rz=math.atan2(q[1]-p[1],q[0]-p[0]);o=.5*(i%2)
            for j in range(k):t=(j+.5+(.25 if i%2 else -.25)*(k>1)*.6)/k;N.box((0,0,0),(l/k*.96,.2,hh*.95),T(x+p[0]+(q[0]-p[0])*t,y+p[1]+(q[1]-p[1])*t,z0+(i+.5)*hh,0,0,rz),grau(.12),.012)
def schneedach(par,x,y,z,w,d,h,m=None,uber=.22,zapf=True):# steiles Satteldach, First nach vorn, dicke Schneedecke, Zapfen an der Traufe
    e=leer(T(x,y,z),par);W=w/2+uber;P_=[(-W,-.12),(-W*.52,h*.52),(0,h*1.02),(W*.52,h*.52),(W,-.12)];rohr_=[(-W-.02,-.1),(-W*.97,.06),(-W*.5,h*.58+.1),(0,h*1.05+.16),(W*.5,h*.58+.1),(W*.97,.06),(W+.02,-.1),(W*.52,h*.5),(0,h*1.0),(-W*.52,h*.5)]
    platte2d([(-w/2,-.1),(0,h*.96),(w/2,-.1)],d*.94,m or eis,.02,e);platte2d(rohr_,d+uber*1.4,schn,.055,e,None,3);zapfen(e,[(k*W*U(.93,1.0),U(-.5,.5)*(d+uber),-.1,U(.14,.34),U(.025,.045)) for k in(-1,1) for _ in range(9)]) if zapf else 0;return e
def spitzturm(par,x,y,r,h,a,z=0,k=8,hut=1.6,fen=True):# Eisturm mit Schneekragen und Nadelspitze
    e=leer(T(x,y,z),par);N=Netz();N.prisma(ngon(k,r*1.12,.39),0,.24,.96,grau(.08));N.prisma(ngon(k,r,.39),.2,h,.86,grau(.08));N.ob(eis,.03,2,True,e);[torus(r*(1-.14*t)*1.02,.035,silb,e,T(0,0,h*t),k*4,6) for t in(.42,)];drehk([(r*.86,h-.05),(r*1.18,h+.02),(r*1.2,h+.12),(r*.95,h+.2),(1e-4,h+.22)],schn,24,0,e);zapfen(e,[(r*1.1*cos(w),r*1.1*sin(w),h+.02,U(.14,.3),.032) for w in np.arange(0,6.28,.42)])
    kristall((0,0,h+.1),r*.86,r*hut*2.1,eish,e,(0,0,0),k,.12);[platte2d([(-.07,0),(-.07,.2),(0,.3),(.07,.2),(.07,0)],.05,warmg,0,e,T(rz=q)@T(0,-r*.97+(.0 if i else -.02),h*(.52 if i==0 else .52))) for i,q in enumerate((0,-.785,.785))] if fen else 0;return e
def tanne9(par,x,y,s=1):
    e=leer(T(x,y,0,0,0,U(0,3),s),par);rohr([(0,0,0),(0,0,.4)],.07,holz9,7,e,None,1)
    for i in range(4):r=.46-.1*i;z=.26+.3*i;drehk([(r,z),(r*.55,z+.24),(1e-4,z+.46)],tanne,9,.01,e,None,False);drehk([(r*.86,z+.075),(r*.62,z+.24),(1e-4,z+.5)],schn,9,.02,e,T(0,0,.02),True)
def tor9(par,M,b=.8,h=1.05,a=1):e=leer(M,par);bo=lambda q,hh:[(-q,0),(-q,hh*.62),(-q*.7,hh*.88),(0,hh),(q*.7,hh*.88),(q,hh*.62),(q,0)];platte2d(bo(b*.66,h*1.18),.24,silb,.035,e);platte2d(bo(b*.5,h),.29,warm if a else dunk9,0,e);[Netz().box((x*b,-.155,h*.42),(.035,.03,h*.84)).ob(silbd,.006,1,True,e) for x in(-.25,0,.25)];[Netz().box((0,-.16,h*z),(b*.94,.03,.04)).ob(silbd,.006,1,True,e) for z in(.3,.58)]
def ringe9(g,p,L):[torus(q,.02,eisgl,g,T(*p,.22,.12*(-1)**i,0),44,6) for i,q in enumerate(L)]
@geb
def rathaus(st):# Schneehütte, Eishalle, Palast. Wahrzeichen: Kristall
    S(1);g=see(2.6,st);a=PH(st);S(2)
    if a==0:e=iglu(g,0,.35,1.35,a);zk=1.42;yk=.35;haufen(g,[(-1.3,.9,.4,.35),(1.35,.8,.45,.3),(1.2,-.3,.25,.18)])
    else:
        w,d,h=[0,2.0,2.2][a],1.35,[0,1.1,1.35][a];N=Netz();eismauer(N,w,d,h,0,y=.35);N.ob(eis,.03,2,True,g);Netz().box((0,.35,h*.5),(w-.1,d-.1,h)).ob(eisd_,0,1,True,g);schneedach(g,0,.35,h,w,d,[0,.85,1.0][a]);tor9(g,T(0,-.38,0),.8,.95,a);[platte2d([(-.12,0),(-.12,.3),(0,.44),(.12,.3),(.12,0)],.08,warmg,0,g,T(k*.68*w/2.0,-.42,.38)) for k in(-1,1)];zk=h+[0,.85,1.0][a]+.22;yk=.0;drehk([(.16,.02),(.17,.05),(.03,.1)],warmg,20,0,g,T(0,-.42,h+.28,pi/2,0,0));torus(.18,.03,silb,g,T(0,-.44,h+.28,pi/2,0,0),26,6)
        [spitzturm(g,k*(w/2+.18),-.05,.34,[0,1.6,2.0][a],a) for k in(-1,1)]
        if a>1:S(4);[spitzturm(g,k*.78,1.15,.36,2.75,a,hut=1.9) for k in(-1,1)];spitzturm(g,0,1.35,.46,3.0,a,hut=1.2);yk=1.35;zk=3.3
    s=[1.1,1.4,1.65][a];hier(schatten,lambda:schatten.krallen(g,0,yk,zk-.12,.3*s,.62*s,4,silb,pi/4));kristall((0,yk,zk),.21*s,.92*s,blau,g,(0,0,0),6,.45);ringe9(g,(0,yk,zk+.43*s),[q*s for q in(.5,.63)[:a]])
    S(6);[laterne9(g,k*.85,-1.55,.8,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.85,.45,.95);tanne9(g,1.9,.75,.8) if a<2 else 0;haufen(g,[(U(-1.9,1.9),U(-1.3,-.6),U(.14,.26),U(.06,.12)) for _ in range(5)]);eisk(g,[(1.65,-.95,0,.12,.55,.15,0),(1.82,-.85,0,.08,.35,.3,0),(1.5,-.85,0,.08,.32,-.2,0)])
    if a>1:nordlicht(g,3.0,2.7,1.7,0,1.7);nordlicht(g,3.5,2.2,1.3,2.2,2.0)
@geb
def dojo(st):# Tempel am Eissee: Dächer unter Schnee, warme Papierfenster. Wahrzeichen: Yin und Yang
    S(51);g=see(2.45,st);a=PH(st);S(52);f=leer(T(0,.45,0),g);Netz().box((0,0,.13),(2.7,2.35,.26)).ob(fels9,.05,2,True,f);Netz().box((0,0,.27),(2.6,2.25,.06)).ob(schn,.04,3,True,f);[Netz().box((0,-1.24-.2*i,.17-.09*i),(.85,.24,.14)).ob(eish,.03,2,True,f) for i in range(2)];dm=mat('#2f6a9a',.1,.4,.25,9,.7,'#c0e8ff',.6,'#04182e',.12)
    def stock(z,w,h,tu):
        Netz().box((0,0,z+h/2),(w*1.6,w*1.5,h)).ob(eis,.03,2,True,f);[rohr([(x*w*.84,y*w*.79,z),(x*w*.84,y*w*.79,z+h)],.065,holz9,8,f,None,1) for x in(-1,-.42,.42,1) for y in(-1,1)];b=.42 if tu else .36
        for x in((-1,1) if tu else(-1,0,1)):platte2d([(-w*.22,0),(-w*.22,h*.6),(w*.22,h*.6),(w*.22,0)],.08,warm,0,f,T(x*w*.62,-w*.77,z+h*.18));[Netz().box((x*w*.62+q*w*.15,-w*.8,z+h*.48),(.025,.025,h*.6)).ob(holz9,0,1,True,f) for q in(-1,0,1)]
        if tu:platte2d([(-w*.3,0),(-w*.3,h*.84),(w*.3,h*.84),(w*.3,0)],.1,warm,0,f,T(0,-w*.77,z));[Netz().box((x*w*.3,-w*.84,z+h*.42),(.03,.03,h*.84)).ob(holz9,0,1,True,f) for x in(-1,-.33,.33,1)];Netz().box((0,-w*.84,z+h*.5),(w*.6,.03,.04)).ob(holz9,0,1,True,f)
    LL=[[(.26,.98,.78)],[(.26,1.04,.82),(1.68,.72,.55)],[(.26,1.08,.86),(1.76,.8,.56),(2.72,.55,.46)]][a]
    for i,(z,w,h) in enumerate(LL):
        stock(z,w,h,i==0);dh=[.72,.55,.5][i];W=w*1.32;hier(koenig,lambda:pagode(z+h,W,dh,f,dm),gold=silb);hier(koenig,lambda:pagode(z+h+.075,W*.9,dh*.96,f,schn),gold=schn);zapfen(f,[(W*cos(q)/max(abs(cos(q)),abs(sin(q)))*.96,W*sin(q)/max(abs(cos(q)),abs(sin(q)))*.96,z+h+.04+.16*abs(sin(2*q)),U(.12,.3),.03) for q in np.arange(0,6.28,.2)]);z=z+h+dh
    s=[.88,1.0,1.12][a];zy=z+.14+.45*s;hier(schatten,lambda:schatten.krallen(f,0,0,z-.12,.5*s,.95*s,2,silb,0));hier(koenig,lambda:yinyang(f,T(0,-.02,zy),s),gold=silb,weissf=schn,tief=dunk9);[torus(q*s,.022,eisgl,f,T(0,-.02,zy,pi/2,0,0),46,6) for q in(.55,.67)[:a]]
    S(53);[laterne9(g,k*.85,-1.55,.72,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.85,-.1,.8);tanne9(g,1.75,.5,1.0);haufen(g,[(1.55,-.85,.32,.2),(-1.5,-1.05,.26,.14),(1.9,-.5,.2,.14)]);kugel((1.5,-.85,.36),.2,schn,g,n=16);kugel((1.5,-.87,.64),.14,schn,g,n=14);[kugel((1.5+k*.05,-1.0,.68),.018,dunk9,g,n=6) for k in(-1,1)];rohr([(1.5,-1.0,.63),(1.5,-1.16,.61)],lambda t:.03*(1-t)+.004,warmg,6,g,None,1)
    if a>1:eisk(g,[(k*1.7+U(-.15,.15),1.2+U(-.2,.2),0,U(.12,.2),U(.9,1.7),k*.12,0) for k in(-1,1) for _ in range(3)]);nordlicht(g,2.7,2.6,1.7,1,1.6);nordlicht(g,3.3,2.1,1.2,3.0,1.9)
@geb
def festung(st):# Eisfestung, das Schwert steckt im gefrorenen Block
    S(121);g=see(3.05,st,.22);a=PH(st);S(122);hm=[.95,1.2,1.4][a]
    def wall(p,q,h):
        l=math.hypot(q[0]-p[0],q[1]-p[1]);w=math.atan2(q[1]-p[1],q[0]-p[0]);e=leer(T((p[0]+q[0])/2,(p[1]+q[1])/2,0,0,0,w),g);N=Netz();n=round(h/.26);k=max(2,round(l/.44))
        for i in range(n):
            for j in range(k):N.box((0,0,0),(l/k*.96,.4,.25),T(-l/2+(j+.5+(.2 if i%2 else -.2))*l/k,0,(i+.5)*h/n),grau(.12),.014)
        N.ob(eis,.03,2,True,e);[(Netz().box((-l/2+(j+.5)*l/k,0,h+.13),(l/k*.62,.42,.28)).ob(eis,.03,2,True,e),kugel((-l/2+(j+.5)*l/k,0,h+.29),.17,schn,e,(l/k*2.1,1.35,.5),14)) for j in range(k) if j%2==0];Netz().box((0,0,h+.03),(l,.5,.1)).ob(schn,.04,3,True,e);zapfen(e,[(U(-.5,.5)*l,-.25,h+.0,U(.12,.36),.03) for _ in range(int(l*7))])
    wall((-2.05,-.35),(-.75,-.85),hm);wall((.75,-.85),(2.05,-.35),hm);wall((-2.05,-.35),(-2.2,.9),hm*.9);wall((2.2,.9),(2.05,-.35),hm*.9);[spitzturm(g,k*.88,-.88,.38,[1.35,1.75,2.05][a],a,hut=[.9,1.2,1.5][a]) for k in(-1,1)];[spitzturm(g,k*2.1,-.35,.34,[1.15,1.5,1.8][a],a,hut=[.8,1.1,1.4][a]) for k in(-1,1)];Netz().box((0,-.85,.62),(1.3,.46,1.24)).ob(eis,.04,2,True,g);tor9(g,T(0,-1.1,0),.86,1.0,1 if a else 1);Netz().box((0,-.85,1.28),(1.36,.56,.12)).ob(schn,.05,3,True,g);wild.schaedel(T(0,-1.18,1.42,0,0,0,.36),g)
    s=[.92,1.1,1.28][a];H=[1.2,1.55,1.8][a];S(125);q=leer(T(0,.95,H-.15,0,[.1,.05,0][a],0,s),g);kl8=mat('#d0dcec',.85,.2,.1,7,.7,'#ffffff',.4,'#2a3a58',.06);platte2d([(-.2,-1.1),(-.32,.3),(-.3,1.0),(-.29,2.0),(.29,2.0),(.3,1.0),(.32,.3),(.2,-1.1)],.12,kl8,.03,q);platte2d([(-.05,-.6),(-.05,1.9),(.05,1.9),(.05,-.6)],.16,eisgl,.004,q);platte2d([(-.86,2.3),(-.6,1.98),(-.26,1.92),(.26,1.92),(.6,1.98),(.86,2.3),(.6,2.18),(.24,2.16),(-.24,2.16),(-.6,2.18)],.22,silb,.03,q);kugel((0,-.12,2.05),.13,eisgl,q,n=16);rohr([(0,0,2.1),(0,0,2.68)],.07,stoff9,9,q,None,1);[torus(.075,.018,silb,q,T(0,0,z),16,6) for z in(2.24,2.4,2.56)];kugel((0,0,2.76),.12,silb,q,n=14);[torus(q_,.024,eisgl,q,T(0,0,z,.2,.1,0),44,6) for q_,z in((.62,.95),(.74,1.4))[:a]]
    S(124);kristall((0,.95,-.1),.92*s,2.0*s,eisd_,g,(0,0,.3),7,.4);eisk(g,[(U(.55,1.0)*s*cos(w),.95+U(.45,.8)*s*sin(w),0,U(.18,.32)*s,U(.8,1.6)*s,.25*cos(w),0) for w in np.arange(0,6.2,.62)]);haufen(g,[(-.9,.6,.45,.4),(.95,.7,.5,.35),(0,1.8,.7,.4),(.2,.1,.35,.25)])
    S(126);[laterne9(g,k*.62,-1.8,.8,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.7,-1.35,.7);haufen(g,[(1.6,-1.5,.34,.2),(1.95,-1.2,.25,.16)])
    if a>1:nordlicht(g,3.2,3.1,1.9,.5,1.9);nordlicht(g,3.9,2.4,1.4,2.8,2.2)
@geb
def bauplatz(st):
    S(131);g=see(2.35,1);S(132);N=Netz();[N.box((0,0,0),(.42,.34,.26),T(-.75+.45*i+U(-.02,.02),.55+U(-.04,.04),.13+.27*j,0,0,U(-.08,.08)),grau(.1),.01) for j in range(3) for i in range(4-j)];N.ob(eis,.03,2,True,g);e=leer(T(.95,-.35,0,0,0,-.4),g);[rohr([(k*.28,-.7,.06),(k*.28,.45,.06),(k*.28,.68,.2)],.035,holz9,7,e) for k in(-1,1)];[Netz().box((0,-.5+.3*i,.16),(.64,.16,.05)).ob(holz9,.01,1,True,e) for i in range(4)];Netz().box((0,-.1,.34),(.42,.46,.3)).ob(eish,.03,2,True,e);tanne9(g,-1.55,.1,.9);tanne9(g,-1.2,.85,.7);haufen(g,[(-.4,-.8,.42,.24),(.2,-.95,.3,.16),(1.4,.7,.5,.34)]);rohr([(-.4,-.8,.15),(-.2,-.85,.85)],.03,holz9,7,g,None,1);platte2d([(-.12,-.16),(-.14,.1),(.14,.1),(.12,-.16),(0,-.24)],.04,silbd,.01,g,T(-.42,-.8,.32,0,-.27+pi,0));laterne9(g,-.95,-1.45,.72)
SK={}
def eislicht():pass
def setze(f,st,M=None):
    sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st)
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
LICHTE=dict(sonne=2.8,himmel=.52,hc=('#9cc4f4','#dfeaf8'),rand=1.2,schein=.55,bel=.0)
if __name__=='__main__':haupt(G,setze,FL,'e','efeuer.json',LICHTE,mat('#dfe8f4',0,.9,.4,5))
