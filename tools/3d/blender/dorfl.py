# Lava: Umgebung. python dorfl.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import lava;from lava import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
platte8=mat('#3c3a44',0,.78,.45,5,.4,'#8a8896',.8,'#08070a',.2);weg8=mat('#201d22',0,.9,.5,3,.2,'#6a6670',.5,'#050406',.2);lavas=lavamat(.88,.5,.57);vkm=rissmat('#3a3740',.8,.03,1.5,ro=.8,bump=.6,bs=2,kante=.7,kc='#8c8a98',dreck=.7,dc='#0a0506',var=.2)
def boden8(c='#3a353b',sc=.5,s=1.0,grenze=(.53,.68)):# Aschefeld, stellenweise mit glühenden Rissen
    m=rissmat(c,sc,.045,s,ro=.95,bump=.8,bs=1.4,kante=.4,kc='#6a646c',dreck=.5,dc='#0c090b',var=.22);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];i=b.inputs['Emission Strength'];q=i.links[0].from_socket;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.17;L.new(tc.outputs['Object'],no.inputs['Vector']);r=N.new('ShaderNodeMapRange');L.new(no.outputs[0],r.inputs[0]);r.inputs[1].default_value,r.inputs[2].default_value=grenze;x=N.new('ShaderNodeMath');x.operation='MULTIPLY';L.new(q,x.inputs[0]);L.new(r.outputs[0],x.inputs[1]);L.new(x.outputs[0],i)
    k=Netz();k.add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]);o=k.ob(m,0);o.visible_glossy=False
def auge(par,x,y,z,r,c=None):nur(kugel((x,y,z),r,c or gluth,par,(1,.55,1.1),12))
stein8=rissmat('#4a4852',3.2,.05,2.4,ro=.75,bump=.5,bs=4,kante=.8,kc='#b0b0c0',dreck=.6,dc='#0a0506',var=.12);haut8=mat('#e08a5c',0,.6,.1,5,.2,'#ffd0a8',.4,'#6a2410',.06);bart8=vflamm('#ffd860','#ff7a18','#c8240a',1.2);sal8=rissmat('#a02a14',5.5,.09,1.7,ro=.5,bump=.3,bs=6,kante=.6,kc='#ff9a60',dreck=.6,dc='#2a0604',var=.12);sal2=mat('#ffb45a',0,.6,.15,6,.2,'#ffe8b0',.4,'#a04010',.08,emi='#ff8a20',es=.35);kohle8=mat('#2a262c',0,.75,.6,6,.8,'#8a8490',.7,'#050406',.15);funk8=vflamm('#fff0a0','#ff9a20','#f04808',1.35);hose8=mat('#3a3f52',0,.8,.4,6,.4,'#8a92b0',.6,'#0a0b12',.12)
def schmied8(p,geht):# Glutbart, Lederschürze, Hammer
    d=.13 if geht else 0
    for k in(-1,1):rohr([(k*.13,0,.4),(k*.14,-k*d*.6,.2),(k*.14,-k*d,.08)],.095,hose8,10,p,None,3);kugel((k*.14,-k*d-.05,.07),.11,leder8,p,(.95,1.4,.68),14)
    drehk([(1e-4,.3),(.27,.33),(.34,.52),(.33,.74),(.25,.93),(.1,1.0),(1e-4,1.0)],hose8,26,0,p,T(s=(1,.86,1)));platte2d([(-.23,.28),(-.27,.55),(-.17,.88),(.17,.88),(.27,.55),(.23,.28)],.1,leder8,.03,p,T(0,-.27,0));Netz().box((0,-.31,.55),(.54,.09,.085)).ob(geisd,.02,2,True,p);Netz().box((0,-.355,.55),(.13,.04,.12)).ob(lgold,.015,2,True,p)
    kugel((0,-.02,1.14),.2,haut8,p,(1.05,1,1),22);kugel((0,-.23,1.13),.055,haut8,p,(1.1,1,1),12);drehk([(.215,1.17),(.21,1.24),(.13,1.35),(1e-4,1.38)],geis,22,.005,p,T(0,.01,.075));torus(.213,.024,lgold,p,T(0,.01,1.255),28,6);[kugel((k*.08,-.2,1.15),.034,obsi,p,(1,.6,1.2),10) for k in(-1,1)];[rohr([(k*.03,-.225,1.205),(k*.08,-.22,1.232),(k*.145,-.175,1.24)],.02,bart8,6,p) for k in(-1,1)]
    [nur(rohr([(x*.8,-.17,1.06),(x*1.25,-.3,.92),(x*.9,-.36,.74+abs(x)*.6)],lambda t:.085*(1-t)**.7+.008,bart8,9,p)) for x in(-.19,-.11,-.035,.04,.115,.19)];[nur(rohr([(k*.03,-.23,1.085),(k*.12,-.26,1.07),(k*.2,-.22,1.12)],lambda t:.035*(1-t)+.006,bart8,7,p)) for k in(-1,1)]
    h=[(.31,0,.84),(.45,-.1,.68),(.42,-.24,.84)] if not geht else [(.31,0,.84),(.44,-.12,.7),(.42,-.24,.86)];rohr(h,.085,haut8,10,p);kugel(h[-1],.095,leder8,p,n=14);rohr([(-.31,0,.84),(-.43,-.05-d,.64),(-.38,-.18-d,.5)],.085,haut8,10,p);kugel((-.38,-.18-d,.5),.095,leder8,p,n=14);[kugel((k*.3,0,.84),.13,hose8,p,n=14) for k in(-1,1)]
    hammer8(p,T(.5,-.2,1.22,-.3,.22,.15),.58);rohr([(-.38,-.22-d,.46),(-.36,-.5-d,.52),(-.35,-.72-d,.6)],.018,geis,6,p,None,1);rohr([(-.42,-.22-d,.48),(-.4,-.5-d,.54),(-.36,-.72-d,.61)],.018,geis,6,p,None,1);nur(Netz().box((0,0,0),(.1,.2,.08),T(-.355,-.76-d,.61,.2,0,0)).ob(heissm,.012,2,True,p))
def golem8(p,geht):# Basaltgolem mit Glut im Inneren
    d=.12 if geht else 0;B=lambda c,s,rx=0,ry=0,rz=0,m=stein8:Netz().box((0,0,0),s,T(*c,rx,ry,rz),(1,1,1),0,.82).ob(m,min(s)*.2,3,True,p)
    [(B((k*.19,-k*d,.17),(.27,.3,.34)),B((k*.19,-k*d-.05,.06),(.31,.4,.13))) for k in(-1,1)];nur(kugel((0,0,.42),.2,glut,p,(1.2,1,.6),14));B((0,0,.72),(.78,.52,.55),0,pi);B((0,.03,1.0),(.62,.42,.18));nur(kugel((0,-.26,.74),.13,gluth,p,(1,.4,1.1),16));torus(.15,.035,geis,p,T(0,-.27,.74,pi/2,0,0),24,8)
    B((0,-.12,1.18),(.34,.32,.28),0,pi,.0);[auge(p,k*.08,-.29,1.19,.042) for k in(-1,1)];B((0,-.27,1.27),(.32,.08,.07));nur(platte2d([(-.08,1.075),(-.05,1.1),(0,1.08),(.05,1.1),(.08,1.075),(0,1.05)],.03,glut,0,p,T(0,-.285,0)))
    for k in(-1,1):
        y=k*d*1.3;B((k*.52,.0,.95),(.34,.36,.32),0,k*.3);nur(kugel((k*.56,y*.4-.02,.74),.095,glut,p,n=12));B((k*.6,y-.06,.56),(.25,.27,.32),.1,k*.1);B((k*.61,y-.12,.32),(.33,.35,.27),0,pi)
    hexs(p,[(x,y,r,h,.95) for x,y,r,h in((-.42,.12,.085,1.32),(-.56,.06,.07,1.22),(.45,.12,.09,1.36),(.58,.05,.065,1.2),(.02,.2,.09,1.3))],bas);nur(kugeln([(U(-.5,.5),U(-.2,.2),U(1.35,1.7),U(.012,.028)) for _ in range(9)],.02,glut,p,6))
def salam8(p,geht):# Lavasalamander mit Flammenkamm
    S_=[(0,-.62,.36),(0,-.4,.34),(.05,-.1,.32),(.02,.2,.3),(-.1,.5,.25),(-.02,.8,.2),(.2,1.0,.22),(.36,.98,.34)];r=lambda t:max(.02,.07+.17*sin(min(1,t*1.75)*pi*.72)-.12*max(0,t-.42)/.58*1.35);rohr(S_,r,sal8,18,p,None,6);rohr([(x,y-.02,z-.075) for x,y,z in S_[:5]],lambda t:.14-.05*t,sal2,12,p,None,5)
    kugel((0,-.74,.42),.24,sal8,p,(1.12,1.15,.78),24);kugel((0,-.82,.355),.2,sal2,p,(1.08,1.1,.6),20)
    for k in(-1,1):kugel((k*.155,-.78,.56),.088,sal8,p,n=16);auge(p,k*.175,-.835,.575,.064,gluth);kugel((k*.182,-.875,.575),.026,obsi,p,(.55,.6,1.5),10);kugel((k*.06,-1.0,.44),.018,obsi,p,n=8)
    rohr([(-.17,-.9,.37),(-.08,-1.0,.35),(.08,-1.0,.35),(.17,-.9,.37)],.012,obsi,6,p)
    for k,y,f in((-1,-.32,1),(1,-.32,-1),(-1,.28,-1),(1,.28,1)):
        d=(.13*f if geht else 0);rohr([(k*.14,y,.3),(k*.34,y-.02-d*.5,.32),(k*.4,y-.06-d,.07)],lambda t:.085-.03*t,sal8,10,p);[rohr([(k*.4,y-.06-d,.06),(k*(.4+.1*q_),y-.18-d,.035)],lambda t:.03-.008*t,sal2,7,p,None,1) for q_ in(-.7,.3,1.2)]
    for i in range(9):t=i/8;q=V(S_[0]).lerp(V(S_[4]),t);flam8(p,(q.x+(.05*sin(t*5)),q.y+.02,q.z+r(t*.55)*.8),.2+.2*sin(pi*(t*.8+.15)))
    flam8(p,(.36,.98,.36),.5)
def wicht8(p,geht):# Funkenwicht: kleine lebende Flamme mit Kohlemaske
    z=.1 if geht else 0;d=.1 if geht else 0
    for k in(-1,1):rohr([(k*.1,0,.3+z),(k*.12,-k*d,.1+z*.3)],.045,kohle8,8,p,None,1);kugel((k*.12,-k*d-.04,.055+z*.3),.075,kohle8,p,(.95,1.35,.7),12)
    nur(drehk([(1e-4,.2),(.2,.24),(.29,.4),(.3,.56),(.22,.76),(.1,.9),(1e-4,.95)],funk8,26,0,p,T(0,0,z)));Netz().prisma([(.27*cos(w)*(1+.05*(-1)**i),.27*sin(w)*(1+.05*(-1)**i)) for i,w in enumerate(np.linspace(0,2*pi,15)[:-1])],.2+z,.4+z,1.18).ob(kohle8,.03,2,False,p)
    kugel((0,-.13,.6+z),.215,kohle8,p,(1.05,.75,.85),20);[(auge(p,k*.088,-.275,.63+z,.062),kugel((k*.085,-.312,.625+z),.024,obsi,p,(.8,.6,1.3),10)) for k in(-1,1)];nur(rohr([(-.07,-.275,.515+z),(0,-.29,.49+z),(.07,-.275,.515+z)],.013,glut,6,p))
    for x,y,s,h in((0,.02,.62,.78),(-.13,.04,.4,.7),(.14,.04,.42,.7),(0,.14,.42,.66)):flam8(p,(x,y,h+z),s)
    rohr([(.27,0,.52+z),(.4,-.08,.6+z),(.42,-.16,.78+z)],.042,kohle8,8,p);kugel((.42,-.16,.8+z),.062,kohle8,p,n=12);flam8(p,(.42,-.16,.84+z),.34);rohr([(-.27,0,.5+z),(-.4,-.06-d,.42+z),(-.42,-.16-d,.38+z)],.042,kohle8,8,p);kugel((-.42,-.17-d,.38+z),.062,kohle8,p,n=12);nur(kugeln([(U(-.45,.45),U(-.2,.3),U(.7,1.6)+z,U(.012,.025)) for _ in range(12)],.02,gluth,p,6))
def figur(i,par,geht=0):(schmied8,golem8,salam8,wicht8)[i](par,geht)
def leeren():[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def pfad8(A,B,w,z=0.,haupt=False):# Sechseckplatten, am Hauptweg Glutränder
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,z+.004),(L,w*2.35,.02),T(m.x,m.y,0,0,0,rz)).ob(weg8,0);N=Netz();r=w*.56;dx=r*1.5;k=int(L/dx)
    for i in range(k+1):
        for j in((-1,0,1) if i%2==0 else(-.5,.5)):
            y=j*r*1.76
            if abs(y)>w*1.25 or U(0,1)<.05:continue
            p=A+d*(i*L/max(1,k))+s*y;N.prisma(ngon(6,r*U(.9,.96),rz,p.x,p.y),z,z+.055+U(0,.035),.95,grau(.2),None,(p.x,p.y))
    N.ob(platte8,.014,1,True)
    if haupt:[rohr([tuple(A+s*(j*w*1.2)+V((0,0,z+.05))),tuple(B+s*(j*w*1.2)+V((0,0,z+.05)))],.035,glut,6,None,None,1) for j in(-1,1)]
def wall8(p,q,h,gl=True):# Säulenmauer mit Glutband
    l=math.hypot(q[0]-p[0],q[1]-p[1]);k=max(2,round(l/.4));w=math.atan2(q[1]-p[1],q[0]-p[0]);m=((p[0]+q[0])/2,(p[1]+q[1])/2);n=(-sin(w),cos(w));hexs(None,[(p[0]+(q[0]-p[0])*i/k+U(-.03,.03),p[1]+(q[1]-p[1])*i/k+U(-.03,.03),.25,h+(.2 if i%2 else -.08)+U(-.05,.05)) for i in range(k+1)],bas,.02);hexs(None,[(p[0]+(q[0]-p[0])*i/k+j*.33*n[0]+U(-.05,.05),p[1]+(q[1]-p[1])*i/k+j*.33*n[1]+U(-.05,.05),U(.13,.2),h*U(.12,.45)) for j in(-1,1) for i in range(k+1)],bas2,.018)
    Netz().box((0,0,0),(l,.56,.15),T(*m,h*.62,0,0,w)).ob(geis,.02,2,True);Netz().box((0,0,0),(l,.6,.05),T(*m,h*.62,0,0,w)).ob(glut if gl else geisd,0,1,True)
def turm8(x,y,h,r=.5,fl=.9):esse(None,x,y,h,r,1,0,fl);hexs(None,[(x+r*1.45*cos(w),y+r*1.45*sin(w),U(.14,.2),U(.2,.7)) for w in np.arange(0,6.2,.7)],bas2)
def gruppe8(x,y,s,hoch=2.0,n=15,m=None):hexs(None,[(x+q*cos(w)*s,y+q*sin(w)*s,U(.2,.3)*s,max(.15,(hoch*(1-q*.62)+U(-.25,.3))*s)) for q,w in[(.36*math.sqrt(k),k*2.39996) for k in range(n)]],m or (bas if U(0,1)<.6 else bas2),.025)
def tuempel(x,y,r,n=20,inseln=0):# Lavatümpel mit Steinrand
    f=lambda w:r*(1+.13*sin(3*w+x)+.08*sin(5*w+y));Q=[(x+f(w)*cos(w),y+f(w)*sin(w)) for w in np.arange(n*2)*pi/n];Netz().add([(p,q,.045) for p,q in Q],[tuple(range(len(Q)))]).ob(lavah,0,0,False);hexs(None,[(p+U(-.06,.06),q+U(-.06,.06),U(.13,.24),U(.1,.34)) for p,q in Q],bas,.02);[hexs(None,[(x+U(-.5,.5)*r,y+U(-.5,.5)*r,U(.14,.24),U(.12,.4))],bas2,.02) for _ in range(inseln)]
def glasspl(x,y,s):[platte2d([(-.13*q,0),(-.1*q,.8*q),(.03*q,1.25*q),(.14*q,.6*q),(.12*q,0)],.14*q,obsi,.012,None,T(x+U(-.5,.5)*s,y+U(-.5,.5)*s,-.05,U(-.35,.35),U(-.45,.45),U(0,3),s)) for q in(1.5,1.1,.8,.7)]
def schlot8(x,y,s):vulkan(None,x,y,1.15*s,1.25*s,2,.34,(U(-2.6,-1.6),U(-1.2,-.3)));rauch(None,x,y,1.3*s,1.7*s,.35*s,6)
def feld8(x,y,i):# Umland-Element
    k=i%9
    if k in(0,4,7):baum8(None,x,y,U(1.5,2.2),k==0)
    elif k in(1,5):gruppe8(x,y,U(.95,1.3),U(1.5,2.3))
    elif k==2:schlot8(x,y,U(.9,1.3))
    elif k==3:tuempel(x,y,U(.7,1.0));baum8(None,x+1.0,y+.5,1.2)
    elif k==6:glasspl(x,y,U(1.1,1.6));gruppe8(x+.7,y+.4,.6,1.2,8)
    else:gruppe8(x,y,U(.7,.9),1.2,10);glasspl(x-.8,y-.4,.9)
def ring8(L,a0,a1,welle=.35,seiten=None,frei=None):# Lavagraben um das Dorf, Rand aus Säulen
    n=64;Q=[]
    for j in range(4):
        for i in range(n):t=-1+2*i/n;Q.append([(t,-1),(1,t),(-t,1),(-1,-t)][j])
    f=lambda R,ph:[(x*R+welle*sin(5*x*3+7*y+ph)*(abs(x)>abs(y))*(1 if x>0 else -1),y*R+welle*sin(5*y*3+6*x+ph)*(abs(y)>=abs(x))*(1 if y>0 else -1)) for x,y in Q];I,A_=f(L+a0,0),f(L+a1,2);k=len(Q);zu=[bool(frei) and Q[i][0]==1 and frei[0]<I[i][1]<frei[1] for i in range(k)];Netz().add([(*p,.03) for p in I+A_],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k) if not(zu[i] and zu[(i+1)%k])]) # frei=(y0,y1): Lücke an der Ostseite für das neue Viertel (v110).ob(lavas,0,0,False)
    H_=[(p[0]+U(-.12,.12),p[1]+U(-.12,.12),U(.18,.32),U(.1,.42)) for R in(I,A_) for p in R];hexs(None,[h for n_,h in enumerate(H_) if not zu[n_%k]],bas2,.02);H_=[(p[0]*(1+u)+q[0]*0,p[1]*(1+u),U(.16,.3),U(.06,.24)) for p in A_ for q in((0,0),) for u in(U(.01,.04),)];hexs(None,[h for n_,h in enumerate(H_) if not zu[n_]],bas,.02);S(77)
    for _ in range(46):
        i=int(U(0,k-1));t=U(.3,.7);x,y=[I[i][q]*(1-t)+A_[i][q]*t for q in(0,1)]
        if min(abs(x),abs(y))>1.8 and not zu[i]:hexs(None,[(x+U(-.3,.3),y+U(-.3,.3),U(.16,.3),U(.08,.26)) for _ in range(3)],bas2,.02)
def bruecke8(A,B,w=1.15):
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,.13),(L,w*2,.2),T(m.x,m.y,0,0,0,rz)).ob(bas,.03,2,True)
    for j in(-1,1):
        k=max(2,round(L/1.1));Q=[A+d*(L*i/k)+s*(j*w*.98) for i in range(k+1)];hexs(None,[(q.x,q.y,.15,.62) for q in Q],bas,.02);[rohr([tuple(p+V((0,0,.55))),tuple((p+q)/2+V((0,0,.4))),tuple(q+V((0,0,.55)))],.035,geis,6) for p,q in zip(Q,Q[1:])]
if a in('leute','geher'):
    for i in range(4):
        if len(sys.argv)>4 and str(i) not in sys.argv[4]:continue
        leeren();FL.clear();g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+(.75 if i==2 else .5*g_ if i!=2 else 0))),g_);lavalicht();W=int(sys.argv[3]) if len(sys.argv)>3 else 160 if g_ else 300;szene((0,0,.92 if i!=2 else .72),2.3 if i!=2 else 2.5,W,W,int(sys.argv[2]) if len(sys.argv)>2 else 32,aus=f'l{a}_{i}.png',richt=RI,trans=True,rand=0,schein=.45,sonne=2.9,himmel=.7,hc=LICHTL['hc'],bel=.3)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;boden8();drehk([(r*1.16,.0),(r*1.1,.03),(1e-4,.03)],lavah,60);N=Netz()
    for q,c in zellen(r*1.02,70,5,.07):N.prisma(q,.0,.11+U(-.02,.03),.97,grau(.2),None,c)
    N.ob(platte8,.02,2,True);hexs(None,[(r*1.16*cos(w)+U(-.06,.06),r*1.16*sin(w)+U(-.06,.06),U(.15,.25),U(.12,.42)) for w in np.linspace(0,2*pi,84)[:-1] if min(abs(math.remainder(w-pi/4+k*pi/2,2*pi)) for k in range(4))>.2],bas,.02);S(3)
    pfad8(P(0,-4.3),P(0,-24),.95,0,True);pfad8(P(-3,3),P(-7,7),.6);pfad8(P(3,3),P(7,7),.6);pfad8(P(0,4.2),P(0,9.6),.7)
    for nm,st,u,t in(('farm',3,-7.4,5.8),('schatz',3,7.2,6.0),('rathaus',5,0,12.6),('radio',3,-8.4,13.4),('bib',3,8.3,13.4),('halle',3,-11.0,-1.6),('brunnen',3,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[esse(None,*P(u,t),1.7,.34,1,0,.7) for u,t in((-4.3,2.4),(4.3,2.4),(-4.5,-2.6),(4.5,-2.6))]
    figur(0,leer(T(*P(-5.3,-.4),0,0,0,pi/4+.4,1.4)));figur(1,leer(T(*P(5.4,-.5),0,0,0,pi/4-.4,1.5)));figur(3,leer(T(*P(-3.0,-5.2),0,0,0,pi/4+.5,1.3)));figur(2,leer(T(*P(3.3,-5.6),0,0,0,pi/4-.7,1.35)))
    for k_ in(-1,1):# Lavaströme neben dem Weg
        n=30;Q=[(k_*(3.9+.5*sin(t*.55+k_)),t) for t in np.linspace(-7.6,-27,n)];wd=lambda i:(.75+.2*sin(i*.9))*min(1,.25+i*.3);Netz().add([(*P(u-wd(i),t),.03) for i,(u,t) in enumerate(Q)]+[(*P(u+wd(i),t),.03) for i,(u,t) in enumerate(Q)],[(i,i+1,n+i+1,n+i) for i in range(n-1)]).ob(lavas,0,0,False);hexs(None,[(*P(u+j*(wd(i)+.1)+U(-.1,.1),t+U(-.2,.2)),U(.17,.3),U(.1,.4)) for i,(u,t) in enumerate(Q) for j in(-1,1)],bas,.02)
        [esse(None,*P(k_*1.95,t),1.25,.24,1,0,.5) for t in(-7.5,-11.5,-15.5,-19.5)]
    for p,q in(((-22,17.5),(-1.9,17.5)),((1.9,17.5),(22,17.5))):S(int(7+p[0])%50);wall8(P(*p),P(*q),1.9)
    [turm8(*P(u,17.5),3.0,.55) for u in(-9.5,-1.9,1.9,9.5)]
    S(212);B_=[(0,25),(-3,25),(3,25),(0,28),(-10,24.5),(10.5,24.5)]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18 or(abs(u)<6.3 and t<0):continue
        if t>19.4 or (abs(u)>5.6 and t<-6.2-abs(u)*.1):
            if any((u-p)**2+((t-q_)*.8)**2<2.0**2 for p,q_ in B_):continue
            B_.append((u,t))
    for i,(u,t) in enumerate(B_[6:]):S(500+i);feld8(*P(u,t),i)
    S(60);vulkan(None,*P(0,25.5),5.0,4.6,2,.26,(pi/4-pi/2-.7,pi/4-pi/2,pi/4-pi/2+.6),True,vkm);vulkan(None,*P(-10,25),3.0,3.0,2,.3,(-1.2,-.3),True,vkm);vulkan(None,*P(10.5,25),3.1,3.2,2,.3,(-1.4,-.6),True,vkm)
    lavalicht();szene((0,0,0),22,W,W,PR,aus='buehne_lava.png',richt=RI,**LICHTL)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4]);VK=((0,24.6,4.6,3.7,.3),(-13.2,20.6,3.3,3.6,.3),(13.6,20.4,3.4,3.9,.28))
    S(211);B_=[]
    for _ in range(6000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y))
        if b<L+5.9 or min(abs(x),abs(y))<1.9 and b<L+7.5:continue
        t=(y-x)*q2;u_=(x+y)*q2
        if any(math.hypot(u_-p,(t-q)*.8)<r+1.1 for p,q,r,_,_ in VK):continue
        if any((x-p)**2+(y-q)**2<2.1**2 for p,q,_s in B_):continue
        B_.append((x,y,1))
        if len(B_)>150:break
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # die Felder weichen dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war
    for i,q in enumerate(B_):
        if not q:continue
        x,y,s=q
        if vorn and max(x,-y)<=L:continue
        S(400+i);feld8(x,y,i)
    ecke=[(x,y) for x,y in((L,L),(L,-L),(-L,-L),(-L,L))]
    if not vorn:
        boden8();S(70);ring8(L,1.5,4.9,frei=(-L-.3,YB+.3))
        for u,t,r,h,kr in VK:S(int(80+u));vulkan(None,*P(u,t),r,h,2,kr,(pi/4-pi/2-.75,pi/4-pi/2+.05,pi/4-pi/2+.7),True,vkm)
    for (i,j) in((2,3),(3,3)):# Freiluftschmiede und Drachennest
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_
        if vorn:continue
        e=leer(T(x,y,0,0,0,pi/4))
        if i==2:
            N=Netz();[N.prisma(q,.0,.08+U(-.01,.02),.97,grau(.2),None,c) for q,c in zellen(2.15,34,3,.06)];N.ob(platte8,.02,2,True,e);drehk([(2.2,.03),(1e-4,.03)],lavam,40,0,e);amboss(e,T(0,.1,.1),1.05);nur(platte2d([(-.8,0),(-.6,.12),(.75,.08),(.75,-.08),(-.6,-.12)],.07,heissm,.01,e,T(0,.05,1.27,pi/2,0,.1)));esse(e,-1.3,1.15,1.9,.38,1,0,.8);esse(e,1.3,1.15,1.5,.3,1,0,.65);kohlen(e,1.35,-.7,.35,18);barren(e,-1.4,-.7,.4,4);barren(e,-1.0,-1.35,-.2,3,geis);figur(0,leer(T(.1,-1.15,.1,0,0,pi-.25),e));figur(3,leer(T(1.45,-.1,.1,0,0,-.9),e))
        else:
            hexs(e,[(q*cos(w)+U(-.05,.05),q*sin(w)+U(-.05,.05),U(.17,.25),U(.25,.75) if q>1.8 else U(.15,.4)) for q in(1.95,1.62) for w in np.arange(0,6.2,.21/q*1.9) if abs(math.remainder(w+pi/2,2*pi))>.3],bas,.02);drehk([(1.6,.1),(1e-4,.06)],lavam,30,0,e);kohlen(e,0,0,1.15,46,.08);ei=[rissmat(c,3.0,.07,2.0,ro=.35,bump=.3,bs=5,kante=.6,kc='#ffffff',dreck=.4,dc='#0a0506',var=.1) for c in('#8a2018','#c88a28','#2a4a6a')]
            for (p,q,s,rx,ry),m in zip(((-.55,-.05,.95,.0,-.25),(.5,-.2,.85,.1,.28),(.0,.6,1.1,-.1,.05)),ei):drehk([(1e-4,-.45),(.26,-.38),(.41,-.12),(.42,.08),(.32,.4),(.16,.63),(1e-4,.7)],m,28,0,e,T(p,q,.52*s,rx,ry,0,s))
            figur(2,leer(T(-.2,-1.55,.12,0,0,1.2,.95),e));[feuerk(e,k*1.95*.7,1.95*.72,1.1) for k in(-1,1)]
    S(320);x,y=-.5*D_,-1.5*D_
    if not vorn:# Lavasee mit Säuleninseln
        tuempel(x,y,2.1,26,5);gruppe8(x-.7,y+.7,.62,1.9,9);figur(2,leer(T(x+.55,y-.35,.02,0,0,pi/4-.9,.95)));S(9);kugeln([(x+U(-1.6,1.6),y+U(-1.6,1.6),U(.3,1.5),U(.02,.045)) for _ in range(20)],.03,glut)
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=1.0 if fr else 1.6;pt=lambda t,l=L:(s_*l,t) if ax else (t,s_*l);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.25),(1.25,L))):S(230+int(p*3)+7*ax+13*s_);wall8(pt(p),pt(q),h)
        for t in((YB,) if ost else (-1.3,1.3)):S(240+int(t*3)+7*ax+13*s_);turm8(*pt(t),1.7 if fr else 2.3,.42,.7)
        S(260+ax+s_);ost or (bruecke8(pt(0,L+1.0),pt(0,L+5.6)),pfad8(pt(0,L+1.1),pt(0,L+5.5),.42,.235,False))
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wall8((L2,p),(L2,q),1.0) for p,q in((-L,-1.25),(1.25,YB))];[turm8(L2,t,1.7,.42,.7) for t in(-1.3,1.3)]
    S(232);wall8((L,-L),(L2,-L),1.0);turm8(L2,-L,2.1,.5)
    if not vorn:S(233);wall8((L,YB),(L2,YB),1.6);turm8(L2,YB,2.7,.5)
    for x,y in ecke[:3]:
        if vorn and max(x,-y)<L-.1:continue
        S(int(250+x+3*y));turm8(x,y,2.1 if max(x,-y)>L-.1 else 2.7,.5)
    if not vorn:
        S(255);turm8(*ecke[3],2.7,.5);S(200);pfad8((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.35*D_ if k_==0 else 1.98*D_;pfad8((k_*D_,-e_),(k_*D_,e_),.42,.004 if k_ else .2*0+.006,k_==0);pfad8((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        S(231)
        for _ in range(26):
            x,y=U(-L+1,L-1),U(-L+1,L-1)
            if min(abs(x-k*D_) for k in(-1,0,1))<.9 or min(abs(y-k*D_) for k in(-1,0,1))<.9:continue
            [lambda:gruppe8(x,y,.4,.8,7),lambda:glasspl(x,y,.4),lambda:kohlen(None,x,y,.4,14),lambda:baum8(None,x,y,.7)][int(U(0,3.99))]()
        kugeln([(U(-L-6,L+6),U(-L-6,L+6),U(.2,2.6),U(.02,.05)) for _ in range(150)],.03,glut,None,6);N=Netz();[N.box((0,0,0),(U(.1,.3),U(.1,.24),U(.08,.2)),T(U(-26,26),U(-26,26),.04,U(-.4,.4),U(-.4,.4),U(0,3)),grau(.25),.02) for _ in range(700)];N.ob(bas2,.015,1,True)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();lavalicht();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'ldorf_{st}.png' if dorf else 'lgel_vorn.png' if vorn else 'lgel.png',richt=RI,trans=vorn,**LICHTL)
print('fertig',a)
