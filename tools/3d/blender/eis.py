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
        for j in range(m_+1):t=j/m_;v.append((x+.16*t*u,yy+.1*t,z0+h*t*(.75+.25*st)));c.append((t,(.8 if h>1.5 else .4)*f*(min(1,t*9))*(1-t)**1.25*(.3+.55*st),0))
    N=Netz();N.v=v;N.f=[(i*(m_+1)+j,(i+1)*(m_+1)+j,(i+1)*(m_+1)+j+1,i*(m_+1)+j+1) for i in range(n) for j in range(m_)];N.c=c;N.n=len(v);o=N.ob(nordl,0,1,True,par);o.visible_shadow=False;return o
zufall=lambda L:L[int(U(0,len(L)-.001))]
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
# ---- die übrigen zehn Gebäude (25.12.)
gruen=LV.gruen;blatt=LV.blatt;gold9=mat('#f2b83c',.7,.28,.08,6,.6,'#fff2c0',.45,'#5a3004',.05,emi='#ffb030',es=.1);perg9=LV.perg7;fell9=mat('#8a6248',0,.95,.5,9,.4,'#e0c0a0',.6,'#2a160a',.2,sheen=.5);fellw=mat('#e6e0d8',0,.95,.5,9,.4,'#ffffff',.6,'#9a8a7c',.12,sheen=.5);leder9=LV.leder8;rot9=mat('#c0283a',0,.6,.2,6,.3,'#ff9a90',.5,'#2a0408',.1);bild9=vflamm('#8affc8','#3a8ad8','#1a1e5a',1.2)
def buch9(par,M,s):return hier(schatten,lambda:schatten.buch5(par,M,s),samt=stoff9,dgold=silb,bein=perg9,vio=eisgl,mag=eisgl)
def hantel9(par,M,r,l):return hier(schatten,lambda:schatten.hantel5(par,M,r,l),obs=silbd,obsd=eisd_,vio=eisgl,mag=eisgl,dgold=silb,bein=eish)
def maske9(par,M,s,m,froh):return hier(blut,lambda:blut.maske6(par,M,s,m,gold9,froh),rotg=eisgl,rubin=eisgl,rosem=silb,dachr=silb,dachs_=silbd,nachts=dunk9)
def rolle9(par,M,s):return hier(blut,lambda:blut.rolle6(par,M,s),eisen6=silbd,bgold=silb,rotg=eisgl,kerzl=warmg,bunt=eisgl,rubin=eisgl)
def horn9(par,M,s):return hier(schatten,lambda:schatten.trichter5(par,M,s),obsd=silbd,dgold=gold9,bein=silb,portm=dunk9,vio=eisgl)
def pokal9(par,M):return hier(schatten,lambda:schatten.pokal5(par,M),obsd=silbd,obs=silb,dgold=gold9,vio=eisgl)
def truhe9(par,M,s):return hier(wild,lambda:LV.kiste(leer(M,par),s),roh=holz9,gold=gold9,goldd=silb,kristr=eisgl,blau=blau)
MZ9=lambda *q:hier(wild,lambda:wild.muenzen(*q),gold=gold9,goldd=LV.kupf8)
def feuer9(par,x,y,s=.6):# Lagerfeuer im Steinkreis
    e=leer(T(x,y,0,0,0,U(0,6),s),par);[kugel((.34*cos(w),.34*sin(w),.05),.12,fels9,e,(1,1,.8),9) for w in np.arange(0,6.2,.78)];[rohr([(.26*cos(w),.26*sin(w),.04),(-.05*cos(w),-.05*sin(w),.34)],.05,holz9,6,e,None,1) for w in np.arange(.3,6.2,1.25)];[flz(e,(.12*cos(w)*q,.12*sin(w)*q,.1),(.05*cos(w),.05*sin(w),.75-.25*q),.13,wfl,.15) for q in(0,1) for w in((0,) if q==0 else np.arange(0,6.2,1.25))];FL.append((0,0,.4,.5,e))
def flz(par,p,q,r,m,w=.1):p,q=V(p),V(q);return rohr([tuple(p),tuple(p.lerp(q,.35)+V((U(-w,w)*r,U(-w,w)*r,0))),tuple(p.lerp(q,.7)+V((U(-w,w)*r,0,0))),tuple(q)],lambda t:r*max(.02,(min(1,t*5+.45))*(1-t)**.8),m,8,par)
def block(par,M,b=.5,h=.5,t=.34,m=None,inn=None):# Eisblock, darin eingefrorenes Ding
    e=leer(M,par);Netz().box((0,0,h/2),(b,t,h),None,(1,1,1),0,.94).ob(m or eis,.04,2,True,e);kugel((0,0,h),b*.5,schn,e,(1,t/b*1.05,.28),14)
    if inn:Netz().box((0,-t*.5,h*.47),(b*.52,.03,h*.62)).ob(inn,.012,2,True,e);Netz().box((0,-t*.52,h*.47),(b*.3,.03,h*.04)).ob(gold9,0,1,True,e);[Netz().box((0,-t*.52,h*z),(b*.52,.03,.02)).ob(gold9,0,1,True,e) for z in(.26,.68)]
    return e
def blockhaus(par,x,y,w,d,h,a,dh):# Blockhaus mit dickem Schneedach, Giebel nach vorn
    e=leer(T(x,y,0),par);n=round(h/.17);r=h/n/2
    for i in range(n):
        z=r+2*r*i;[rohr([(-w/2-.14,k*d/2,z),(w/2+.14,k*d/2,z)],r*1.03,holz9,9,e,None,1) for k in(-1,1)];[rohr([(k*w/2,-d/2-.14,z+r*.0),(k*w/2,d/2+.14,z)],r*1.0,holz9,9,e,None,1) for k in(-1,1)]
    Netz().box((0,0,h/2),(w-.05,d-.05,h)).ob(dunk9,0,1,True,e);schneedach(e,0,0,h,w,d,dh,holz9,.26);return e
def fahne9(par,x,y,h,m=None):
    e=leer(T(x,y,0),par);rohr([(0,0,0),(0,0,h)],.035,silb,7,e,None,1);kugel((0,0,h),.07,silb,e,n=10);v=[];n=10
    for i in range(n+1):
        t=i/n
        for z in(0,1):v.append((.04+.62*t,.08*sin(t*7),h-.08-.42*z*(1-.0*t)-.05*t+(.12*t if z else -.1*t)))
    o=Netz().add(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]).ob(m or stoff9,0,1,True,e);md=o.modifiers.new('d','SOLIDIFY');md.thickness=.02
def schlitten(par,x,y,rz,s=1):e=leer(T(x,y,0,0,0,rz,s),par);[rohr([(k*.2,-.55,.05),(k*.2,.35,.05),(k*.2,.52,.16),(k*.2,.5,.26)],.028,silbd,7,e) for k in(-1,1)];[Netz().box((x_,0,.17),(.11,.9,.04)).ob(holz9,.01,1,True,e) for x_ in(-.17,0,.17)];[Netz().box((0,y_,.11),(.42,.06,.08)).ob(holz9,.01,1,True,e) for y_ in(-.35,.25)];return e
@geb
def bib(st):# Eisarchiv: Bücher in Eis bewahrt. Wahrzeichen: Buch
    S(11);g=see(2.5,st);a=PH(st);S(12);y0=.45
    if a==0:iglu(g,0,y0,1.2,a);zb=1.25;[block(g,T(x,y,0,0,0,rz),.5,.62,.36,None,m) for x,y,rz,m in((-1.45,-.35,.5,stoff9),(1.5,-.3,-.5,LV.obsi),(1.15,-1.2,-.2,holz9))]
    else:
        LL=[None,[(1.15,1.05),(.85,.9)],[(1.18,1.05),(.95,.92),(.72,.8)]][a];z=0
        for i,(r,h) in enumerate(LL):
            N=Netz();N.prisma(ngon(8,r,.39,0,y0),z,z+h,.95,grau(.08),None,(0,y0));N.ob(eisd_ if i%2 else eis,.03,2,True,g);[rohr([(r*cos(w),y0+r*sin(w),z),(r*.955*cos(w),y0+r*.955*sin(w),z+h)],.05,silb,7,g,None,1) for w in np.arange(.39,6.6,pi/4)];drehk([(r*.93,z+h-.05),(r*1.1,z+h),(r*1.12,z+h+.09),(r*.9,z+h+.15),(1e-4,z+h+.16)],schn,32,0,g,T(0,y0,0));zapfen(g,[(r*1.06*cos(w),y0+r*1.06*sin(w),z+h,U(.12,.28),.03) for w in np.arange(0,6.28,.24)])
            for j,w in enumerate((-pi/2,-pi/2-pi/4,-pi/2+pi/4)):
                q=r*.924
                if i==0 and j==0:tor9(g,T(q*cos(w),y0+q*sin(w)-.02,0),.55,.72,a)
                else:
                    e=leer(T(q*cos(w),y0+q*sin(w),z+.12,0,0,w+pi/2),g);b=r*.56;hh=h*.64;Netz().box((0,-.02,hh/2),(b,.08,hh)).ob(warm,0,1,True,e);[Netz().box((0,-.08,zz),(b*1.08,.1,.035)).ob(holz9,.006,1,True,e) for zz in(0,hh/2,hh)];[Netz().box((x,-.08,hh/2),(.035,.1,hh)).ob(holz9,.006,1,True,e) for x in(-b*.54,b*.54)]
                    for zz in(0,hh/2):
                        x=-b*.47
                        while x<b*.42:bw=U(.04,.075);bh=hh*U(.3,.42);Netz().box((x+bw/2,-.1,zz+.02+bh/2),(bw*.9,.08,bh)).ob(zufall([stoff9,rot9,holz9,LV.obsi,dunk9,silbd]),.004,1,True,e);x+=bw
            z+=h+.02
        zb=z+.12;[block(g,T(x,y,0,0,0,rz),.5,.62,.36,None,m) for x,y,rz,m in((-1.55,-.55,.5,stoff9),(1.6,-.5,-.5,LV.obsi))];[(block(g,T(x,y,zz,.08,.1*(-1)**i,-.3*x),.42,.5,.26,eish,m)) for i,(x,y,zz,m) in enumerate(((-1.5,.0,1.5,rot9),(1.5,-.05,1.75,holz9),(-1.35,.3,2.55,LV.obsi),(1.32,.25,2.8,stoff9))[:2*a])]
    s=[.82,.98,1.12][a];hier(schatten,lambda:schatten.krallen(g,0,y0-.1,zb-.05,.5*s,.42*s,4,silb,pi/4));buch9(g,T(0,y0-.12,zb+.46*s,.7,0,0),s);ringe9(g,(0,y0-.12,zb+.5*s),[q*s for q in(1.05,1.22)[:a]])
    S(13);[laterne9(g,k*.8,-1.55,.78,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.85,.7,.95);tanne9(g,1.85,.9,.8);haufen(g,[(U(-1.8,1.8),U(-1.4,-.9),U(.14,.24),U(.06,.12)) for _ in range(5)])
    if a>1:nordlicht(g,3.0,2.6,1.7,.8,1.7);nordlicht(g,3.6,2.1,1.2,2.6,2.0)
@geb
def halle(st):# Blockhaus der Kraft. Wahrzeichen: Hantel auf dem Eisblock
    S(31);g=see(2.55,st);a=PH(st);S(32);w,d,h,dh=[(1.9,1.0,.8,.75),(2.1,1.05,.95,.9),(2.2,1.1,1.1,1.0)][a];blockhaus(g,0,.95,w,d,h,a,dh);[tor9(g,T(k*.5,.95-d/2-.08,0),.56,.7,a) for k in(-1,1)];drehk([(.17,-.03),(.18,.03),(1e-4,.05)],warmg,22,0,g,T(0,.95-d/2-.2,h+dh*.42,pi/2,0,0));torus(.19,.03,holz9,g,T(0,.95-d/2-.24,h+dh*.42,pi/2,0,0),24,6)
    if a:[spitzturm(g,k*(w/2+.45),1.05,.32,[0,1.35,1.75][a],a,hut=[0,1.2,1.6][a]) for k in(-1,1)]
    s=[.9,1.05,1.18][a];S(33);Netz().prisma([(x*s,-.42+y*s) for x,y in((-.85,-.3),(-.7,.34),(.72,.36),(.88,-.28),(.4,-.42),(-.45,-.42))],0,.42*s,.93).ob(eisd_,.05,2,True,g);haufen(g,[(k*.62*s+U(-.05,.05),-.42+U(-.1,.15),.26,.16) for k in(-1,1)]+[(0,-.2,.3,.1)],h=.04,z=.4*s)
    r=[.42,.52,.6][a];zh=.46*s+r;hantel9(g,T(0,-.45,zh,0,-.04,-.1),r,r*2.75);ringe9(g,(0,-.45,zh),[r*q for q in(1.75,2.0)[:a]])
    S(34);[hantel9(g,T(x,y,.17,0,0,q),.17,.6) for x,y,q in((1.3,-1.2,-.5),(-.8,-1.5,.3))];[block(g,T(-1.5+.28*i,-.55-.05*i,.0 if i<2 else .42,0,0,.3),.5,.42,.4) for i in(0,1)];block(g,T(-1.38,-.58,.46,0,0,.55),.46,.38,.36,eish);[laterne9(g,k*.7,-1.85,.7,1 if a or k<0 else 0) for k in(-1,1)];feuer9(g,1.6,-.45,.75);tanne9(g,-1.95,.35,.8)
    if a>1:nordlicht(g,2.9,2.6,1.7,1.4,1.7);nordlicht(g,3.5,2.1,1.2,3.4,2.0)
@geb
def farm(st):# Wintergarten: warmes Gewächshaus unter Schnee. Wahrzeichen: Apfel
    S(71);g=see(2.55,st);a=PH(st);S(72);y0=.6;R=[.95,1.15,1.28][a];hh=[.8,.95,1.05][a];N=Netz()
    for i in range(2):
        k=round(2*pi*R/.34)
        for j in range(k):
            w=(j+.5*i)*2*pi/k
            if abs(math.remainder(w+pi/2,2*pi))>.26:N.box((0,0,0),(.2,2*pi*R/k*.94,.19),T(R*1.04*cos(w),y0+R*1.04*sin(w),.1+.2*i,0,0,w),grau(.1),.012)
    N.ob(eis,.025,2,True,g);drehk([(R*.98,.0),(R*.98,.2),(1e-4,.24)],mat('#4a3222',0,.95,.8,7,.3,'#8a6248',.6,'#140a04',.2),36,0,g,T(0,y0,0));nur(kugel((0,y0+.1,.3),R*.55,warm,g,(1,1,.5),14))
    [LV.ton(kugel((R*.62*cos(w)*q,y0+R*.62*sin(w)*q,.42+U(-.05,.12)),U(.17,.27)*R,gruen,g,(1,1,.9),11),U(1.0,1.6)) for q in(.35,1.0) for w in np.arange(.3,6.4,pi/3.5)];rohr([(0,y0,.2),(.04,y0,.6),(0,y0,.95)],lambda t:.09*(1-.5*t),holz9,8,g);[LV.ton(kugel((U(-.4,.4)*R,y0+U(-.3,.3)*R,.5+hh*.6+U(-.12,.2)),U(.2,.3)*R,gruen,g,n=11),U(1.1,1.7)) for _ in range(5)];kugeln([(U(-.6,.6)*R,y0-.45*R+U(-.2,.1),U(.45,1.0),.055) for _ in range(10)],.05,rot9,g,8)
    nur(drehk([(R*cos(t),.34+hh*sin(t)) for t in np.linspace(0,pi/2*.97,10)],geistm('#ffe8b0',.5,.05,.4,3,.2),40,0,g,T(0,y0,0),deckel=False))
    for w in np.arange(0,6.2,pi/5):rohr([(R*cos(t)*cos(w),y0+R*cos(t)*sin(w),.34+hh*sin(t)) for t in np.linspace(0,pi/2*.9,8)],.028,silb,6,g,None,1)
    [torus(R*cos(t),.028,silb,g,T(0,y0,.34+hh*sin(t)),46,6) for t in(.02,.75)];drehk([(R*cos(t)*1.03,.36+hh*sin(t)*1.04) for t in np.linspace(1.02,pi/2-.01,9)],schn,40,0,g,T(0,y0,0));zapfen(g,[(R*.54*cos(w),y0+R*.54*sin(w),.38+hh*.86,U(.1,.24),.028) for w in np.arange(0,6.28,.3)]);tor9(g,T(0,y0-R*1.02,0),.5,.62,1)
    s=[.72,.9,1.08][a];za=.36+hh;hier(koenig,lambda:koenig.apfel(g,T(0,y0,za+.06,0,.1,0,s),mat('#d81c28',0,.22,.08,4,.4,'#ff9a80',.4,'#2c0408',.1,coat=.7,emi='#ff2818',es=.12)),eiche=holz9,gruen=gruen);kugel((0,y0,za+.05+.84*s),.26*s,schn,g,(1.1,1.1,.3),14);ringe9(g,(0,y0,za+.06+.48*s),[q*s for q in(.8,.97)[:a]])
    S(73)
    for x,y,l,b,rz,art in((-1.4,-.8,1.0,.5,.25,0),(1.4,-.8,1.0,.5,-.25,1),(-1.0,-1.5,.8,.42,.2,1),(1.05,-1.5,.8,.42,-.2,0)):# Beete mit Tannenreisig, Kohl und Winterbeeren
        e=leer(T(x,y,0,0,0,rz),g);[Netz().box((0,k*b/2,.1),(l,.06,.2)).ob(holz9,.012,1,True,e) for k in(-1,1)];[Netz().box((k*l/2,0,.1),(.06,b,.2)).ob(holz9,.012,1,True,e) for k in(-1,1)];haufen(e,[(l*(-.33+.22*i),U(-.06,.06),.17,.07) for i in range(4)],h=.035,z=.12)
        for i in range(4):
            X=l*(-.36+.24*i);q=[.09,.11,.13][a]
            if art==0:[LV.ton(kugel((X+.05*cos(w)*q_,.05*sin(w)*q_,.24+.03*q_),q*(1-.15*q_),gruen,e,(1,1,.7),9),1.7-.3*q_) for q_ in(0,1) for w in((0,) if q_==0 else(0,2,4))]
            else:rohr([(X,0,.12),(X+.03,0,.3),(X,0,.46)],.018,holz9,5,e);kugeln([(X+U(-.1,.1),U(-.1,.1),U(.26,.5),.036) for _ in range(6)],.036,rot9,e,7)
    [laterne9(g,k*.42,-1.95,.6,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.95,.35,.85);tanne9(g,1.9,.7,1.0)
    if a:eisk(g,[(k*1.6+U(-.1,.1),1.25+U(-.15,.15),0,U(.12,.18),U(.8,1.3),k*.15,0) for k in(-1,1) for _ in range(2)])
    if a>1:nordlicht(g,2.6,2.6,1.7,2.0,1.7);nordlicht(g,3.2,2.1,1.2,.3,2.0)
@geb
def oper(st):# Eismuschel mit Zapfenvorhang. Wahrzeichen: Masken
    S(21);g=see(2.6,st);a=PH(st);S(22);R=[1.25,1.45,1.6][a];y0=.65;H=[1.0,1.2,1.38][a];N=Netz();n=11
    for j in range(3):Netz().prisma([(x*(1.5-.2*j),y0-.15+y*(1.25-.17*j)) for x,y in[(cos(t),sin(t)) for t in np.linspace(-pi,0,20)]]+[((1.5-.2*j),y0+.9),(-(1.5-.2*j),y0+.9)],.0 if j==0 else .13*j-.03,.13*(j+1)).ob((eisd_,schn,eis)[j],.03,3,True,g)
    zb=.39
    for i in range(n):# Rippen der Muschel
        w=pi*i/(n-1);c,s_=cos(w),sin(w);P=[(0,y0+.72,zb),(c*R*.55,y0+.66,zb+s_*H*.6),(c*R*.95,y0+.3,zb+s_*H*1.02),(c*R*1.06,y0-.08,zb+s_*H*1.16)];rohr(P,lambda t:.07+.12*t,eis if i%2 else eish,9,g);kugel(P[-1],.2,schn,g,(1,1,.8),12)
    M_=20;v=[];[v.append((cos(pi*i/M_)*R*q*1.0,y0+.78-(.72*q*q),zb+sin(pi*i/M_)*H*q*1.06)) for q in np.linspace(.02,1,9) for i in range(M_+1)];Netz().add(v,[(j*(M_+1)+i,(j+1)*(M_+1)+i,(j+1)*(M_+1)+i+1,j*(M_+1)+i+1) for j in range(8) for i in range(M_)]).ob(eisd_,0,1,True,g);[nur(kugel((cos(w)*R*.86,y0+.2,zb+sin(w)*H*.88),.055,warmg,g,n=10)) for w in np.linspace(.12,pi-.12,[9,11,13][a])];FL.append((0,y0+.2,zb+.5,.5,g))
    zapfen(g,[(cos(w)*R*1.03,y0-.12,zb+sin(w)*H*1.12-.06,U(.18,.42)*(.5+.7*sin(w)),.04) for w in np.linspace(.25,pi-.25,[17,25,31][a])])
    s=[.86,1.05,1.2][a];zz=zb+H*1.16+.5*s;maske9(g,T(-.42*s,y0-.2,zz+.06,-.05,.16,0),s*.9,schn,1);maske9(g,T(.44*s,y0-.32,zz-.08,-.05,-.16,0),s*.9,silbd,0);ringe9(g,(0,y0-.05,zz),[q*s for q in(1.1,1.26)[:a]])
    S(23)# Sänger: Schneefiguren
    for x in((-.55,0,.55) if a else(0,)):e=leer(T(x,-.1+abs(x)*.35,zb,0,0,-x*.3,.62),g);[kugel((0,0,z),r,schn,e,n=16) for r,z in((.3,.24),(.22,.62),(.16,.93))];[kugel((k*.055,-.14,.97),.022,dunk9,e,n=7) for k in(-1,1)];rohr([(0,-.15,.93),(0,-.32,.91)],lambda t:.035*(1-t)+.005,warmg,7,e,None,1);torus(.17,.05,(stoff9,gold9,blau)[round(x/.55)+1],e,T(0,0,.79),20,8);kugel((0,-.15,.87),.035,dunk9,e,n=8)
    [laterne9(g,k*1.15,-1.35,.9,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.95,.2,.75);tanne9(g,1.95,.2,.75);[Netz().box((x,-1.35-.0*x,.12),(.5,.2,.1)).ob(holz9,.02,2,True,g) for x in(-.35,.35)] if 0 else haufen(g,[(k*1.5+U(-.1,.1),-.95,.24,.13) for k in(-1,1)])
    if a:[spitzturm(g,k*(R+.38),y0+.35,.27,[0,1.5,1.9][a],a,hut=1.7) for k in(-1,1)]
    if a>1:nordlicht(g,2.9,2.7,1.8,.4,1.7);nordlicht(g,3.6,2.2,1.3,2.4,2.0)
@geb
def arena(st):# Eisbahn mit Schneerängen. Wahrzeichen: Pokal
    S(41);g=see(2.85,st);a=PH(st);S(42);y0=.05;auf=lambda w:abs(math.remainder(w+pi/2,2*pi));N=Netz();M=Netz()
    for j,(r,z) in enumerate(((1.95,.24),(2.2,.48),(2.45,.74))[:2 if a==0 else 3]):
        k=round(2*pi*r/.4)
        for i in range(k):
            w=(i+.5*j)*2*pi/k
            if auf(w)<.4:continue
            hh=z*(.7+.55*(auf(w)/pi)**1.6);N.box((0,0,hh/2),(.27,2*pi*r/k*.95,hh),T(r*cos(w),y0+r*sin(w),0,0,0,w),grau(.1),.01);M.box((0,0,hh+.03),(.29,2*pi*r/k*.97,.09),T(r*cos(w),y0+r*sin(w),0,0,0,w),grau(.03),.01)
    N.ob(eis,.03,2,True,g);M.ob(schn,.035,3,True,g);torus(1.62,.02,rot9,g,T(0,y0,.012),60,4);torus(.62,.018,blau,g,T(0,y0,.012),40,4);drehk([(1.78,.0),(1.78,.012),(1e-4,.012)],see9,60,0,g,T(0,y0,0))
    s=[.72,.9,1.05][a];Netz().prisma(ngon(8,.42,.39,0,y0+.12),0,.4,.9).ob(eisd_,.04,2,True,g);haufen(g,[(.34*cos(w),y0+.12+.34*sin(w),.16,.12) for w in np.arange(0,6.2,.8)],h=.04);pokal9(g,T(0,y0+.12,.4,0,0,0,s));eisk(g,[(U(-.09,.09)*s,y0+.12+U(-.07,.07)*s,.4+1.28*s,.08*s,.5*s,U(-.4,.4),0) for _ in range(5)]);ringe9(g,(0,y0+.12,.4+1.25*s),[q*s for q in(.95,1.12)[:a]])
    S(43);hp=[1.2,1.6,1.9][a]
    for i,w in enumerate((pi/4,3*pi/4,-pi/4+.12,-3*pi/4-.12)):
        x,y=2.1*cos(w),y0+2.1*sin(w);q=hp*(1 if i<2 else .8);spitzturm(g,x,y,.24,q*.8,a,hut=[.8,1.2,1.6][a],fen=False) if a else fahne9(g,x,y,q+.5,(stoff9,blau)[i%2])
    [fahne9(g,k*1.05,y0+2.12,1.75+.25*a,(stoff9,blau)[k>0]) for k in(-1,1)] if a else 0
    for x,y,m in((.85,-.55,rot9),(1.12,-.2,blau),(-.95,-.6,blau),(-.7,-.95,rot9)):e=leer(T(x,y0+y,0,0,0,U(0,3)),g);drehk([(.12,.0),(.17,.05),(.17,.1),(.1,.15),(1e-4,.16)],fels9,20,.01,e);drehk([(.1,.15),(.06,.185),(1e-4,.19)],m,16,0,e);rohr([(0,0,.18),(0,0,.25),(.1,0,.25)],.022,m,7,e)# Eisstöcke
    [laterne9(g,k*.8,-2.15,.8,1 if a or k<0 else 0) for k in(-1,1)]
    if a>1:nordlicht(g,2.7,3.0,1.9,1.1,2.0);nordlicht(g,3.4,2.4,1.3,2.9,2.3)
@geb
def schatz(st):# Gletschergrotte. Wahrzeichen: Truhe im Eis
    S(61);g=see(2.55,st);a=PH(st);S(62);h=[1.25,1.5,1.75][a];f=Feld();y0=.55
    for x,y,z,rx,ry,rz in((0,.35,.35,1.35,.95,h*.8),(-.75,.25,.3,.75,.7,h*.72),(.8,.3,.3,.75,.7,h*.62),(-.2,.75,.4,.9,.6,h*1.0)):f.e((x,y0+y-.3,z),(rx,ry,rz),(0,0,U(-.3,.3)),.2,0,0)
    f.e((0,y0-.75,.25),(.66,.75,.78),(0,0,0),.1,1,0);lo,hi=(-1.9,-.9,-.1),(1.9,2.2,h+1.1);gl_=f.netz(lo,hi,.055,eis,par=g);gm=gl_.data;co=np.empty(len(gm.vertices)*3,'f');gm.vertices.foreach_get('co',co);co=co.reshape(-1,3);PZ=np.random.default_rng(5).uniform((-1.9,-.6,0),(1.9,2.2,h+1.1),(90,3));NZ=np.random.default_rng(6).normal(size=(90,3));NZ/=np.linalg.norm(NZ,axis=1,keepdims=True);DD=((co[:,None]-PZ)**2).sum(2);ii=DD.argmin(1);tief=(co[:,1]<y0-.35)&(abs(co[:,0])<.62)&(co[:,2]<1.05);vs=((co-PZ[ii])*NZ[ii]).sum(1)*.55;co-=NZ[ii]*(vs*(~tief))[:,None];gm.vertices.foreach_set('co',co.ravel());gm.update();nur(kugel((0,y0-.1,.45),.5,warm,g,(1.05,.3,1.05),18))
    Z=[(U(-1.4,1.4),U(-.1,.9)) for _ in range(9)];haufen(g,[(x,y0+y*.7,U(.3,.5),U(.14,.24)) for x,y in Z],z=h*.82,k=.2);haufen(g,[(k*1.15+U(-.2,.2),y0-.55+U(-.2,.2),U(.26,.4),U(.16,.3)) for k in(-1,1) for _ in range(3)])
    zapfen(g,[(x,y0-.52-.12*(1-x*x*2),1.02-.75*x*x+U(-.02,.05),U(.16,.38),.04) for x in np.linspace(-.52,.52,[9,12,15][a])]);[Netz().box((x,y0-.5,.45),(.04,.04,.9)).ob(silb,.008,1,True,g) for x in(-.36,-.12,.12,.36)] if 0 else 0
    MZ9(0,y0-.45,0,.42,.3,60,g);S(63);eisk(g,[(-1.3,y0+.1,0,.24,1.2+.4*a,-.25,0),(1.35,y0+.15,0,.22,1.05+.4*a,.28,0),(-1.6,y0-.35,0,.15,.7,-.35,0),(1.65,y0-.3,0,.15,.75,.35,0),(-.95,y0+.8,h*.4,.2,1.0+.3*a,-.2,0),(.95,y0+.8,h*.3,.2,1.0+.3*a,.2,0)])
    s=[1.0,1.2,1.4][a];zt=h+.12;Netz().prisma(ngon(7,.72*s,.2,0,y0+.1),zt-.45,zt+.06,.92).ob(eisd_,.05,2,True,g);truhe9(g,T(0,y0+.05,zt+.06),s);eisk(g,[(k*.72*s,y0+.15,zt-.1,.11,.7*s,k*.25,0) for k in(-1,1)]);ringe9(g,(0,y0+.05,zt+.06+.42*s),[q*s for q in(.95,1.1)[:a]])
    S(64);[laterne9(g,k*.85,-1.4,.78,1 if a or k<0 else 0) for k in(-1,1)];MZ9(1.45,-.95,0,.26,.16+.05*a,40,g);e=schlitten(g,-1.35,-1.05,.7,1.0);MZ9(0,-.05,.19,.17,.16,34,e);LV.barren(g,.75,-1.75,.3,2+(a>0),gold9);tanne9(g,-2.0,.35,.75)
    if a:tanne9(g,2.0,.6,.95)
    if a>1:nordlicht(g,3.1,2.7,1.7,2.2,1.8);nordlicht(g,3.7,2.1,1.2,.6,2.1)
@geb
def brunnen(st):# gefrorener Springbrunnen. Wahrzeichen: Herz
    S(81);g=see(2.45,st);a=PH(st);y0=.5;L=[[(1.1,.34),(.6,.8)],[(1.25,.36),(.78,.88),(.42,1.3)],[(1.35,.38),(.92,.95),(.55,1.45)]][a];z0=0
    for i,(r,z) in enumerate(L):
        drehk([(r*.32 if i else r*.98,z0),(r*.24 if i else r,z-.2),(r*.9,z-.1),(r*1.05,z),(r*1.05,z+.08),(r*.94,z+.09),(r*.9,z+.0),(1e-4,z-.02)],silb if i else eis,40,.015,g,T(0,y0,0));drehk([(r*.92,z+.03),(1e-4,z+.05)],see9,36,0,g,T(0,y0,0));haufen(g,[(r*1.0*cos(w),y0+r*1.0*sin(w),U(.1,.17),U(.06,.12)) for w in np.arange(0,6.2,.34/r)],h=.04,z=z+.06)
        S(82+i);zapfen(g,[(r*1.04*cos(w),y0+r*1.04*sin(w),z+.04,U(.2,.62)*(.6 if i==0 else 1),U(.035,.06)) for w in np.arange(0,6.28,.13/r)]);z0=z
    zs=L[-1][1]+.05;s=[.78,.95,1.1][a];zh=zs+[.3,.42,.55][a]+.66*s;S(86)
    for i in range([7,12,16][a]):w=i*2.4;d=U(.5,.95)*(.55+.25*a);rohr([(.05*cos(w),y0+.05*sin(w),zs),(d*.4*cos(w),y0+d*.36*sin(w),zs+[.4,.6,.8][a]*U(.7,1)),(d*cos(w),y0+d*.85*sin(w),zs+U(-.1,.1)),(d*1.12*cos(w),y0+d*sin(w),zs-U(.4,.7))],lambda t:.045*(1-.6*t)+.006,eish,7,g)
    q=leer(T(0,y0-.05,zh,0,[.08,0,0][a],0,s),g);K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];platte2d([(x*1.2,z_*1.2-.01) for x,z_ in K],.16,silb,.03,q,T(0,.12,0));wild.herz(q,T());ringe9(g,(0,y0-.05,zh),[w*s for w in(1.0,1.18)[:a]])
    S(88);[laterne9(g,k*1.05,-1.45,.78,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,-1.75,.75,.95);tanne9(g,1.8,.6,.8);[(Netz().box((0,0,.2),(.7,.24,.08),T(k*1.5,-.75,0,0,0,k*.5)).ob(holz9,.02,2,True,g),haufen(g,[(k*1.5,-.75,.22,.06)],h=.035,z=.25)) for k in(-1,1)]
    if a:eisk(g,[(k*1.6+U(-.12,.12),1.45+U(-.15,.15),0,U(.13,.2),U(.9,1.5),k*.15,0) for k in(-1,1) for _ in range(3)])
    if a>1:nordlicht(g,2.9,2.6,1.7,1.7,1.7);nordlicht(g,3.5,2.1,1.2,3.2,2.0)
@geb
def bank(st):# Münzhaus aus Eis mit Silbersäulen. Wahrzeichen: Goldmünze
    S(91);g=see(2.55,st);a=PH(st);S(92);w,d,h=[(1.9,1.3,.95),(2.1,1.4,1.15),(2.3,1.45,1.35)][a];y0=.55;[Netz().box((0,y0-.12-.0*j,.07+.12*j),(w+.75-.25*j,d+.75-.25*j,.14)).ob((eisd_,schn)[j],.03,3,True,g) for j in(0,1)];z=.25;N=Netz();eismauer(N,w,d,h,z,y=y0+.1);N.ob(eis,.025,2,True,g);Netz().box((0,y0+.1,z+h/2),(w-.1,d-.1,h)).ob(eisd_,0,1,True,g)
    for x in np.linspace(-w/2,w/2,[4,4,6][a]):rohr([(x,y0-d/2-.12,z),(x,y0-d/2-.12,z+h)],lambda t:.1-.02*t,silb,12,g,None,1);[drehk([(.15,zz),(.15,zz+.07),(1e-4,zz+.07)],silb,14,.01,g,T(x,y0-d/2-.12,0)) for zz in(z,z+h-.07)]
    tor9(g,T(0,y0-d/2+.02,z),.6,.78,1);Netz().box((0,y0,z+h+.07),(w+.4,d+.5,.16)).ob(silb,.02,2,True,g);dh=[.5,.6,.7][a];platte2d([(-w/2-.2,0),(0,dh),(w/2+.2,0)],d+.42,eis,.02,g,T(0,y0,z+h+.15));schneedach(g,0,y0,z+h+.17,w+.25,d+.3,dh,eis,.16)
    s=[.62,.76,.9][a];zm=z+h+dh+.32+s;hier(schatten,lambda:schatten.krallen(g,0,y0-.1,zm-s*1.12,.4*s,.5*s,2,silb,0));m_=leer(T(0,y0-.12,zm,0,[.08,0,0][a],0,s),g);wild.muenze(m_,Matrix.Identity(4),gold9,LV.kupf8);[torus(q*s,.03,eisgl,g,T(0,y0-.12,zm,pi/2,0,0),50,6) for q in(1.08,1.24)[:max(1,a)]]
    S(93);[laterne9(g,k*.85,-1.4,.8,1 if a or k<0 else 0) for k in(-1,1)];MZ9(-1.55,-.85,0,.28,.18,44,g);LV.barren(g,1.6,-.85,.3,3,gold9);LV.barren(g,-.55,-1.8,.4,2,silb);tanne9(g,2.0,.1,.8)
    if a:[spitzturm(g,k*(w/2+.4),y0+.55,.3,[0,1.6,2.0][a],a,hut=1.6) for k in(-1,1)]
    if a>1:nordlicht(g,3.1,2.7,1.8,.9,1.8);nordlicht(g,3.8,2.2,1.3,2.7,2.1)
@geb
def radio(st):# Signalturm aus Eis. Wahrzeichen: Horn
    S(101);g=see(2.4,st);a=PH(st);S(102);y0=.45;H=[1.35,1.95,2.35][a];r=[.72,.78,.84][a];rf=lambda t:r*(1-.42*t);N=Netz();n=round(H/.24)
    for i in range(n):
        z=(i+.5)*H/n;R=rf(z/H);k=round(2*pi*R/.36)
        for j in range(k):w=(j+.5*(i%2))*2*pi/k;N.box((0,0,0),(.2,2*pi*R/k*.95,H/n*.95),T(R*cos(w),y0+R*sin(w),z,0,0,w),grau(.12),.012)
    N.ob(eis,.03,2,True,g);drehk([(rf(0)*.95,0),(rf(1)*.95,H),(1e-4,H)],eisd_,30,0,g,T(0,y0,0))
    m_=[20,32,42][a];[Netz().box((0,0,0),(.36,.2,.07),T((rf(t)+.2)*cos(w),y0+(rf(t)+.2)*sin(w),H*t+.05,0,0,w)).ob(schn,.02,2,True,g) for t,w in[(i/m_*.9,-pi/2-.6+i/m_*2*pi*[1.0,1.5,1.8][a]) for i in range(m_)]]
    tor9(g,T(0,y0-r*.95,0),.52,.7,1);[platte2d([(-.07,0),(-.07,.16),(0,.25),(.07,.16),(.07,0)],.06,warmg,0,g,T(rf(t)*1.12*cos(w),y0+rf(t)*1.12*sin(w),H*t,0,0,w+pi/2)) for t,w in((.55,-pi/2),(.68,-pi/2+.75),(.68,-pi/2-.75))]
    drehk([(rf(1)*.9,H-.05),(rf(1)*1.5,H),(rf(1)*1.52,H+.1),(rf(1)*1.2,H+.18),(1e-4,H+.2)],schn,30,0,g,T(0,y0,0));zapfen(g,[(rf(1)*1.45*cos(w),y0+rf(1)*1.45*sin(w),H+.02,U(.15,.38),.035) for w in np.arange(0,6.28,.24)])
    s=[.85,1.0,1.15][a];q=horn9(g,T(0,y0-.05,H+.15,0,0,-.75),s);e2,kk=q if isinstance(q,tuple) else(None,None)
    if kk is not None:[torus(R_,.026,eisgl,e2,kk@T(0,0,z_),46,6) for R_,z_ in[(.72+.17*i,.72+.17*i) for i in range(1,[2,3,4][a])]]
    S(104);iglu(g,-1.4,.35,.62,a,rz=.6);[laterne9(g,k*.75,-1.45,.8,1 if a or k<0 else 0) for k in(-1,1)];tanne9(g,1.55,1.05,1.0);tanne9(g,1.8,.45,.7);feuer9(g,1.3,-.55,.7);eisk(g,[(-1.75,-.6,0,.12,.6,-.2,0),(-1.6,-.75,0,.08,.4,.2,0)]);schlitten(g,-.95,-.95,-.6,.8)
    if a:spitzturm(g,-.95,1.35,.27,[0,1.5,1.9][a],a,hut=1.7)
    if a>1:nordlicht(g,2.9,2.6,1.7,2.6,1.7);nordlicht(g,3.5,2.1,1.2,1.0,2.0)
@geb
def kino(st):# Freilichtkino im Schnee, Film unterm Nordlicht. Wahrzeichen: Filmrolle
    S(111);g=see(2.6,st);a=PH(st);S(112);b=[2.0,2.3,2.5][a];h=[1.2,1.45,1.6][a];y0=.95;z0=.3;B=b/2;Netz().box((0,y0+.12,(h+z0)/2+.05),(b+.5,.3,h+z0+.1)).ob(eis,.04,2,True,g);[rohr([(k*(B+.12),y0-.06,0),(k*(B+.12),y0-.06,z0+h+.12)],.1,silb,10,g,None,1) for k in(-1,1)];rohr([(-B-.12,y0-.06,z0+h+.1),(B+.12,y0-.06,z0+h+.1)],.09,silb,10,g,None,1);Netz().box((0,y0-.04,z0-.08),(b+.3,.3,.16)).ob(eish,.03,2,True,g)
    haufen(g,[(x,y0+.1,U(.24,.34),U(.12,.2)) for x in np.linspace(-B-.2,B+.2,9)],h=.045,z=z0+h+.18,k=.2);zapfen(g,[(x,y0-.17,z0+h+.06,U(.1,.32),.032) for x in np.linspace(-B,B,[13,17,21][a])])
    platte2d([(-B,0),(-B,h),(B,h),(B,0)],.04,bild9,0,g,T(0,y0-.06,z0));yb=y0-.1;sc=lambda L,d=0,m=None:platte2d(L,.02,m or dunk9,0,g,T(0,yb-d,z0));sc([(-B,0),(-B,h*.34),(-B*.7,h*.52),(-B*.45,h*.34),(-B*.15,h*.6),(B*.15,h*.36),(B*.5,h*.5),(B*.8,h*.32),(B,h*.4),(B,0)],0,mat('#2a5a96',0,.9,0,5,0,None,0,var=0,emi='#2a6ac0',es=.35));sc([(-B,0),(-B,h*.14),(-B*.3,h*.2),(B*.3,h*.13),(B,h*.2),(B,0)],.015,mat('#dcecff',0,.9,0,5,0,None,0,var=0,emi='#a8d0ff',es=.3))
    u=h*.6;sc([(x*u+B*.12,z*u+h*.15) for x,z in((-.62,0),(-.6,.3),(-.55,.5),(-.72,.56),(-.86,.5),(-.9,.58),(-.72,.74),(-.6,.78),(-.42,.74),(-.1,.8),(.25,.76),(.48,.62),(.56,.4),(.56,0),(.4,0),(.36,.28),(.0,.3),(-.3,.28),(-.36,0))],.03)# Eisbär
    if a:u=h*.34;sc([(x*u-B*.62,z*u+h*.16) for x,z in((-.4,0),(-.36,.4),(-.26,.6),(-.2,.86),(-.06,.98),(.08,.86),(.08,.62),(.2,.4),(.42,.5),(.44,.44),(.24,.2),(.22,0))],.03)
    s=[.52,.64,.76][a];zr=z0+h+.24+.88*s;rolle9(g,T(0,y0-.02,zr,pi/2,0,0),s);[torus(q*s,.024,eisgl,g,T(0,y0-.02,zr,pi/2,0,0),50,6) for q in(1.08,1.24)[:a]]
    S(113)
    for j in range([1,2,2][a]):
        for x in((-.85,0,.85) if j==0 else(-.45,.45)):yy=-.25-.52*j;Netz().box((0,0,.13),(.66,.32,.26),T(x,yy,0,0,0,U(-.06,.06))).ob(eis,.04,2,True,g);kugel((x,yy,.27),.33,(fell9,fellw,stoff9)[(int(x*3)+j)%3],g,(1,.52,.2),14)
    pr=leer(T(0,-1.5,0),g);Netz().prisma(ngon(6,.2),0,.42,.85).ob(eisd_,.03,2,True,pr);Netz().box((0,0,.56),(.3,.42,.28)).ob(silbd,.03,2,True,pr);rohr([(0,.2,.58),(0,.36,.6)],.08,silb,12,pr,None,1);kugel((0,.37,.6),.065,warmg,pr,n=10);[torus(.12,.025,silb,pr,T(0,y,.8,0,pi/2,0),20,6) for y in(-.12,.13)];[laterne9(g,k*1.45,-.95,.8,1 if a or k<0 else 0) for k in(-1,1)];feuer9(g,-1.05,-1.6,.6);tanne9(g,-2.05,.35,.8)
    if a:[spitzturm(g,k*(B+.42),y0+.3,.28,[0,1.7,2.1][a],a,hut=1.6) for k in(-1,1)]
    if a>1:nordlicht(g,3.0,2.7,1.8,1.9,1.8);nordlicht(g,3.7,2.2,1.3,.2,2.1)
@geb
def bauplatz(st):
    S(131);g=see(2.35,1);S(132);N=Netz();[N.box((0,0,0),(.42,.34,.26),T(-.75+.45*i+U(-.02,.02),.55+U(-.04,.04),.13+.27*j,0,0,U(-.08,.08)),grau(.1),.01) for j in range(3) for i in range(4-j)];N.ob(eis,.03,2,True,g);e=leer(T(.95,-.35,0,0,0,-.4),g);[rohr([(k*.28,-.7,.06),(k*.28,.45,.06),(k*.28,.68,.2)],.035,holz9,7,e) for k in(-1,1)];[Netz().box((0,-.5+.3*i,.16),(.64,.16,.05)).ob(holz9,.01,1,True,e) for i in range(4)];Netz().box((0,-.1,.34),(.42,.46,.3)).ob(eish,.03,2,True,e);tanne9(g,-1.55,.1,.9);tanne9(g,-1.2,.85,.7);haufen(g,[(-.4,-.8,.42,.24),(.2,-.95,.3,.16),(1.4,.7,.5,.34)]);rohr([(-.4,-.8,.15),(-.2,-.85,.85)],.03,holz9,7,g,None,1);platte2d([(-.12,-.16),(-.14,.1),(.14,.1),(.12,-.16),(0,-.24)],.04,silbd,.01,g,T(-.42,-.8,.32,0,-.27+pi,0));laterne9(g,-.95,-1.45,.72)
SK={}
def eislicht():pass
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);g=see(2.55,st);a=PH(st);S(122);wk.kammer(g,a,wk.pal(gross=0.93,wandart='stein',wand=eis,wand2=eisd_,rahmen=silb,rand=silb,dach=schn,fenster=warmg,tuer=holz9,holz=holz9,stoff=stoff9,licht=warmg,kugel=mat('#6ad0ff',0,.05,0,5,0,None,0,var=0,coat=1,emi='#5ac8ff',es=1.0),auge=eisgl,ring=eisgl,z0=0))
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
