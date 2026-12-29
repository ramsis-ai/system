# Zeitalter 6, Blutmond: Fürstenhaus aus schwarzem Marmor, Buntglas, Rosen und Dornen, Gold. python blut.py <name> <stufe 1|3|5> [Proben] [Breite] [t]
# Erkennungszeichen: Vierpass-Teich als Sockel, Spitzbögen und Rosenfenster, Mondphase zeigt die Stufe (1 Sichel, 3 großer Halbmond, 5 Vollmond)
import sys;import schatten;from schatten import *
import kit
def marm(c,ader='#c89078',st=.55,sc=1.3,br=.016,**k):# Marmor mit feinen Adern
    m=mat(c,**k);n=m.node_tree;N,L=n.nodes,n.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sc;no.inputs['Detail'].default_value=5;no.inputs['Distortion'].default_value=1.6;L.new(tc.outputs['Object'],no.inputs['Vector'])
    a=N.new('ShaderNodeMath');a.operation='SUBTRACT';a.inputs[1].default_value=.5;L.new(no.outputs[0],a.inputs[0]);q=N.new('ShaderNodeMath');q.operation='ABSOLUTE';L.new(a.outputs[0],q.inputs[0]);r=N.new('ShaderNodeMapRange');L.new(q.outputs[0],r.inputs[0]);r.inputs[1].default_value=0;r.inputs[2].default_value=br;r.inputs[3].default_value=st;r.inputs[4].default_value=0
    x=N.new('ShaderNodeMix');x.data_type='RGBA';L.new(r.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);x.inputs[7].default_value=(*lin(ader),1);L.new(x.outputs[2],b.inputs['Base Color']);return m
smarm=marm('#2f2a31',me=.0,ro=.24,bump=.04,bs=5,kante=.7,kc='#b8acb0',dreck=.6,dc='#070406',var=.1,coat=.6);dmarm=marm('#19151a','#a07868',.4,me=.1,ro=.22,bump=.04,bs=5,kante=.75,kc='#8c8084',dreck=.5,dc='#040204',var=.08,coat=.7);hmarm=marm('#a89c9a','#3a2228',.5,1.6,me=0,ro=.35,bump=.08,bs=5,kante=.5,kc='#ffffff',dreck=.7,dc='#120c18',var=.14,coat=.3);rmarm=marm('#5a1c26','#e0a088',.45,1.5,me=0,ro=.3,bump=.06,bs=5,kante=.5,kc='#d88880',dreck=.6,dc='#140306',var=.1,coat=.5)
bgold=mat('#e8b04a',1,.24,.08,6,.5,'#fff0b8',.5,'#4a1c00',.05,emi='#ff9a20',es=.13);dachr=mat('#780a22',.15,.34,.2,9,.6,'#f0607a',.6,'#1c0106',.12,coat=.5);dachs_=mat('#2c2630',.2,.34,.2,9,.6,'#a8989c',.6,'#050305',.1,coat=.4)
goldh=mat('#ffc860',.6,.3,.06,6,.6,'#fff6d0',.5,'#7a3a00',.05,emi='#ffa830',es=.38);blatt=mat('#274a2c',0,.6,.3,8,.4,'#90c080',.5,'#06140a',.2);ast=mat('#3b2a28',0,.65,.5,7,.6,'#a07868',.7,'#0a0404',.15);rosem=mat('#d8142e',0,.5,.12,8,.3,'#ff8a8a',.65,'#3a0008',.08,sheen=.4,emi='#ff1028',es=.06);rosed=mat('#8c0a1c',0,.55,.12,8,.3,'#e05058',.6,'#200004',.1);ahorn=[mat(c,0,.6,.35,6,.4,k,.55,'#200204',.2) for c,k in(('#c42418','#ff9060'),('#9c1220','#ff6a60'),('#e0501c','#ffc070'))]
teichm=mat('#4c0814',.2,.04,.3,2.6,0,None,0,var=.12,coat=1,emi='#c01028',es=.13);stahlb=mat('#e8e4ea',.25,.24,.06,8,.7,'#ffffff',.4,'#2a2026',.04,coat=.5,emi='#ffffff',es=.12);papier=leucht('#ff1c10',1.15,'#ff5a30');kerze=leucht('#ffc070',2.0);rotg=leucht('#ff1e2c',1.9,'#ff8a70');dunkelg=mat('#2a0a12',.1,.08,0,5,0,None,0,var=0,coat=1);fledm=mat('#1a0e16',0,.6,.1,8,.3,'#7a4a5c',.3,'#000000',.05)
def buntm(L=('#7a0414','#e0142a','#ff5a4a','#ffb45a'),s=1.45,sc=7):# Buntglas: Zellen in Rot, Rosa, Bernstein, dunkle Bleiruten
    m=leucht('#ff2030',s);n=m.node_tree;N,K=n.nodes,n.links;tc=N.new('ShaderNodeTexCoord');v=N.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=sc;K.new(tc.outputs['Object'],v.inputs['Vector']);sp=N.new('ShaderNodeSeparateColor');K.new(v.outputs['Color'],sp.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT';K.new(sp.outputs[0],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin(L[0]),1);k[0].position=0;k[1].color=(*lin(L[3]),1);k[1].position=.86
    for p,c in((.18,L[1]),(.6,L[2])):q=k.new(p);q.color=(*lin(c),1)
    K.new(r.outputs[0],N['Emission'].inputs[0]);return m
bunt=buntm()
def mondm():# Oberfläche des Blutmonds: Krater und Meere
    m=leucht('#ff4020',1.25);n=m.node_tree;N,K=n.nodes,n.links;tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=2.1;no.inputs['Detail'].default_value=7;no.inputs['Roughness'].default_value=.62;K.new(tc.outputs['Object'],no.inputs['Vector']);r=N.new('ShaderNodeValToRGB');K.new(no.outputs[0],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin('#8a0814'),1);k[0].position=.36;k[1].color=(*lin('#ffb070'),1);k[1].position=.7
    q=k.new(.5);q.color=(*lin('#ee2a20'),1);lw=N.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.3;x=N.new('ShaderNodeMix');x.data_type='RGBA';K.new(lw.outputs['Facing'],x.inputs[0]);K.new(r.outputs[0],x.inputs[6]);x.inputs[7].default_value=(*lin('#c00c1c'),1);K.new(x.outputs[2],N['Emission'].inputs[0]);return m
mondf=mondm()
PH=lambda st:0 if st<3 else 1 if st<5 else 2
# ---------- Bauteile ----------
def vpass(r,n=72,d=.45,k=.55):# Vierpass, Bögen nach vorn, hinten und zu den Seiten
    D,R=r*d,r*k;P=[]
    for i in range(n):a=i*2*pi/n;f=(a+pi/4)%(pi/2)-pi/4;q=D*cos(f)+math.sqrt(max(0,R*R-(D*sin(f))**2));P.append((q*cos(a),q*sin(a)))
    return P
def rose(par,p,s=.12,auf=1,m=None,rx=0,rz=0):# offene Rose oder Knospe
    e=leer(T(*p,rx,0,rz+U(0,1),s),par);m=m or rosem
    if not auf:kugel((0,0,.35),.42,rosed,e,(1,1,1.5),12);[kugel((.32*cos(a),.32*sin(a),.1),.2,blatt,e,(.8,.8,1.7),6) for a in(0,2.1,4.2)];return e
    for r,z,q,k,t in((.62,.12,.5,6,1.05),(.38,.3,.42,5,.65),(.16,.46,.32,3,.3)):
        for i in range(k):a=i*2*pi/k+r*3;w=leer(T(r*cos(a),r*sin(a),z,0,0,a),e);kugel((0,0,0),q,m,leer(T(0,0,0,0,t,0),w),(.95,1.05,.3),12)
    kugel((0,0,.62),.2,rosed,e,(1,1,.9),10);return e
def blattn(par,p,s):ton(platte2d([(-.5*s,0),(-.2*s,.26*s),(.15*s,.24*s),(.55*s,0),(.15*s,-.24*s),(-.2*s,-.26*s)],.16*s,blatt,.05*s,par,T(*p,U(-.5,.3),U(0,6.28),U(-.5,.5))),U(.75,1.3))# gezacktes Rosenblatt
def dorn(par,p,d,l=.12,r=.03):d=V(d).normalized();a=V(p);rohr([a,a+d*l*.5+V((0,0,.02)),a+d*l+V((0,0,l*.35))],lambda t:r*(1-t)+.003,ast,6,par,None,2)
def ranke(par,P,r=.045,auf=1,bl=3,rs=.12,do=1.0,la=True):# Dornenranke mit Blättern und Rosen entlang einer Kurve
    rohr(P,lambda t:r*(1.15-.6*t),ast,8,par,None,8);P=[V(p) for p in P];n=len(P)-1;K=int(n*4*do)
    def at(t):t=min(max(t,0),.9999)*n;i=int(t);return P[i].lerp(P[i+1],t-i)
    for i in range(K):t=(i+.5)/K;p=at(t);d=V((U(-1,1),U(-1.3,.2),U(-.2,1)));dorn(par,p,d,r*U(2.2,3.6),r*.6)
    if la:
        for i in range(int(K*1.5)):p=at(U(.05,1));a=U(0,6.28);blattn(par,(p.x+r*2.0*cos(a),p.y-r*1.5,p.z+r*2*sin(a)),r*3.4)
    for i in range(bl):t=(i+.7)/(bl+.2);p=at(t);rose(par,(p.x,p.y-r*1.8,p.z+r*.6),rs*U(.85,1.15),auf,None,.9)
def busch6(par,x,y,s=1,auf=1,n=4):# Rosenbusch
    for i in range(6):a=i*1.05;ton(kugel((x+.17*s*cos(a),y+.14*s*sin(a),.13*s+.05*(i%2)*s),.16*s,blatt,par,(1,1,.85),8),U(.65,1.0));[blattn(par,(x+.3*s*cos(b),y+.24*s*sin(b)-.04,(.1+U(0,.22))*s),.13*s) for b in(a+.2,a+.7)]
    for i in range(n):a=-pi/2+U(-1.5,1.5);rose(par,(x+.24*s*cos(a),y+.2*s*sin(a),(.2+.12*(i%3)/2)*s),.095*s,auf,None,.55)
def bluete(par,x,y,z,n,r):# lose Rosenblätter
    N=Netz()
    for _ in range(n):a,d=U(0,6.28),r*math.sqrt(U(0,1));N.box((0,0,0),(.075,.055,.012),T(x+d*cos(a),y+d*sin(a),z+U(0,.012),U(-.4,.4),U(-.4,.4),U(0,3)),(U(.8,1.2),)*3,.008,.7)
    N.ob(rosem,.006,1,True,par)
def spb(b,h,n=7):# Spitzbogen-Umriss
    s=max(h-b*.866,h*.3);H=h-s;R=[(b/2-b*(1-cos(t))*1.0,s+H*sin(t)/sin(pi/3)) for t in np.linspace(0,pi/3,n)];return [(-b/2,0)]+[(-x,z) for x,z in R]+[(x,z) for x,z in R[::-1][1:]]+[(b/2,0)]
def lanz(par,M,b=.22,h=.6,an=1,m=None,sp=True):# Lanzettfenster mit Goldmaßwerk
    e=leer(M,par);platte2d([(x*1.32,z*1.09-.03) for x,z in spb(b,h)],.08,dmarm,.015,e);platte2d(spb(b,h),.1,(m or bunt) if an else dunkelg,0,e);rohr([(x,-.055,z) for x,z in spb(b*1.03,h*1.01)],.014 if b<.2 else .018,bgold,6,e,None,1);Netz().box((0,-.055,.01),(b*1.45,.09,.045)).ob(bgold,.008,1,True,e)
    if sp and b>.17:rohr([(0,-.055,0),(0,-.055,h*.6)],.01,bgold,5,e,None,1);torus(b*.2,.01,bgold,e,T(0,-.055,h*.72,pi/2,0,0),16,5)
def rosette(par,M,r,an=1,n=8):# Rosenfenster
    e=leer(M,par);drehk([(r*1.22,-.05),(r*1.22,.06),(r,.09),(r,-.05)],dmarm,40,.012,e,T(rx=pi/2),deckel=False);drehk([(r,.07),(1e-4,.07)],bunt if an else dunkelg,40,0,e,T(rx=pi/2));[torus(q,w,bgold,e,T(0,-.09,0,pi/2,0,0),44,7) for q,w in((r*1.12,r*.06),(r*.99,r*.035),(r*.34,r*.04))]
    for i in range(n):a=i*2*pi/n;rohr([(r*.34*cos(a),-.085,r*.34*sin(a)),(r*.97*cos(a),-.085,r*.97*sin(a))],r*.028,bgold,5,e,None,1);a+=pi/n;torus(r*.19,r*.028,bgold,e,T(r*.73*cos(a),-.085,r*.73*sin(a),pi/2,0,0),18,5)
    rose(e,(0,-.09,0),r*.27,1,None,pi/2)
def fiale(par,x,y,z,h,r=.07):# Zierspitze mit Krabben
    Netz().prisma(ngon(4,r*1.3,pi/4),0,h*.42).ob(dmarm,.012,1,True,par,T(x,y,z));Netz().prisma(ngon(4,r*1.75,pi/4),h*.4,h*.47).ob(bgold,.006,1,True,par,T(x,y,z));Netz().prisma(ngon(4,r*1.3,pi/4),h*.47,h,.05).ob(dmarm,.006,1,False,par,T(x,y,z));kugeln([(x+r*1.15*(1-t)*c,y+r*1.15*(1-t)*s,z+h*(.47+.53*t),r*.24) for t in(.22,.48,.74) for c,s in((1,-1),(-1,-1))]+[(x,y,z+h,r*.42)],r*.24,bgold,par,8)
def nadel6(par,x,y,z,r,h,m=None,n=8,fin=1):# schlanker Helm mit Goldrippen und Krabben
    m=m or dachr;ro=-pi/2+pi/n;pr=[(1.3,0),(1.04,.09),(.74,.3),(.42,.6),(.17,.86),(.03,1)];v=[(x+r*q*cos(ro+i*2*pi/n),y+r*q*sin(ro+i*2*pi/n),z+h*t) for q,t in pr for i in range(n)];k=len(pr)
    Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(k-1) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple((k-1)*n+i for i in range(n))]).ob(m,.008,1,False,par);K=[]
    for i in range(n):
        if sin(ro+i*2*pi/n)>.5:continue
        L=[V(v[j*n+i]) for j in range(k)];rohr(L,lambda t:.024*(1-.55*t)*min(1.2,r*2.6),bgold,6,par,None,1);K+=[(*L[j].lerp(L[j+1],q),.042*min(1.2,r*2.6)*(1-.12*j)) for j in range(k-2) for q in((.35,.8) if r>.3 else(.6,))]
    kugeln(K,.03,bgold,par,8);rohr([v[i] for i in range(n)]+[v[0]],.028*min(1.2,r*2.6),bgold,6,par,None,1)
    if fin:kugel((x,y,z+h+.02),.06*min(1.3,r*3),bgold,par,n=12);sichel(par,T(x,y,z+h+.08+.1*r*3,0,0,0),.1*min(1.4,r*3),bgold,.03)
    return z+h
def sichel(par,M,r,m=None,d=.08,q=.62,rand=False,of=.42):# Mondsichel, offen nach oben
    c=q*r;w=1.02;A=[(r*cos(t),r+r*sin(t)) for t in np.linspace(-pi-w*.38,w*.38,26)];z1=A[-1][1];x1=A[-1][0];zc=r+of*r;ri=math.hypot(x1,z1-zc);a=math.atan2(z1-zc,x1);B=[(ri*cos(t),zc+ri*sin(t)) for t in np.linspace(a,-pi-a,24)][1:-1];o=platte2d(A+B,d,m or rotg,.006,par,M)
    if rand:rohr([M@V((x,-d*.5,z)) for x,z in A],r*.035,bgold,7,par,None,1)
    return o
def halter(par,x,y,z,r,h):[rohr([(x+k*r*.25,y,z-h),(x+k*r*1.12,y,z-h*.45),(x+k*r*1.05,y,z+r*.55)],lambda t:.05*(1-t)+.012,bgold,8,par) for k in(-1,1)]
def mond6(par,x,y,z,r,st,yk=0):# Mond nach Stufe: Sichel, dicke Sichel, Vollmond. z = Mitte
    if PH(st)==0:sichel(par,T(x,y,z-r),r,mondf,.1,rand=True,of=.5)
    elif PH(st)==1:sichel(par,T(x,y,z-r),r,mondf,.14,rand=True,of=.72)
    else:kugel((x,y,z),r,mondf,par,(1,.2,1),n=56);torus(r*1.13,.026,bgold,par,T(x,y,z,pi/2,0,0),70,7);kugeln([(x+r*1.13*cos(a),y,z+r*1.13*sin(a),.05 if i%3 else .075) for i,a in enumerate(np.arange(0,6.28,pi/9))],.05,bgold,par,10)
def fleder(par,p,s=.3,rz=0,k=0):# Fledermaus
    e=leer(T(*p,-.25,.0,rz,s),par);f=.35+.25*k
    for q in(-1,1):platte2d([(0,.12),(q*.35,.22+f*.5),(q*.8,.3+f),(q*1.15,.05+f*.6),(q*.88,.06+f*.3),(q*.72,-.12+f*.3),(q*.5,.0),(q*.32,-.16),(0,-.1)],.05,fledm,.01,e)
    kugel((0,-.03,.03),.14,fledm,e,(.8,.8,1.2),10);[Netz().prisma(ngon(4,.05),0,.12,.1).ob(fledm,0,1,False,e,T(q*.07,-.03,.15)) for q in(-1,1)];kugeln([(q*.045,-.13,.1,.022) for q in(-1,1)],.022,rotg,e,6)
def kandel(par,x,y,h=1.1,an=1):# Kandelaber mit drei Kerzen
    e=leer(T(x,y,0),par);drehk([(.16,0),(.13,.05),(.05,.11),(.032,.2),(.03,h*.55),(.055,h*.6),(.03,h*.65),(.028,h*.85)],bgold,14,.006,e);L=[(-.2,h*.9),(0,h*1.04),(.2,h*.9)]
    for u,z in L:
        rohr([(0,0,h*.6),(u*.8,0,h*.62),(u,0,z)],.02,bgold,6,e);drehk([(.02,0),(.07,.03),(.06,.05)],bgold,12,0,e,T(u,0,z));rohr([(u,0,z+.03),(u,0,z+.16)],.03,hmarm,8,e,None,1);flamme((u,0,z+.18),.2,e,kfl);kit.FEUER.pop() if kit.FEUER else 0
    FL.append((x,y,h,.45,par))
kfl=vflamm('#fff0b0','#ff8a30','#e02010',1.7)
def ahornb(par,x,y,s=1,i=0):# Blutahorn
    e=leer(T(x,y,0,0,0,i*2.1,s),par);rohr([(0,0,-.03),(.06,.02,.35),(-.05,0,.7),(.04,0,1.05)],lambda t:.1*(1-t)+.03,ast,8,e);R=[(.0,.0,1.35,.36),(.36,.05,1.12,.28),(-.36,.02,1.18,.3),(.08,-.3,1.08,.28),(-.02,.32,1.2,.3),(.2,-.12,1.56,.24),(-.2,-.1,1.52,.24)]
    [rohr([(0,0,.5),(dx*.6,dy*.6,z-.25),(dx,dy,z)],.03,ast,6,e) for dx,dy,z,_ in R[1:5]]
    for j,(dx,dy,z,r) in enumerate(R):
        N=Netz();c=ahorn[(i+j)%3]
        for _ in range(26):a,b=U(0,6.28),U(-.6,1.5);q=r*U(.82,1.12);N.box((0,0,0),(.17,.13,.03),T(dx+q*cos(a)*cos(b),dy+q*sin(a)*cos(b),z+q*sin(b)*.8,U(-.8,.8),U(-.8,.8),U(0,3)),(U(.75,1.3),)*3,.02,.55)
        N.ob(c,.008,1,True,e);ton(kugel((dx,dy,z),r*.86,c,e,(1,1,.82),9),U(.7,.95))
def tor6(par,M,b=.62,h=1.05,an=1):# Portal mit gestaffelten Spitzbögen
    e=leer(M,par);[platte2d([(x*q,z*(1+(q-1)*.55)) for x,z in spb(b,h,9)],.16+.07*i,m,.018,e) for i,(q,m) in enumerate(((1.62,dmarm),(1.4,smarm),(1.2,rmarm)))];rohr([(x*1.42,-.13,z*1.23) for x,z in spb(b,h,9)],.022,bgold,7,e,None,1);rohr([(x*1.06,-.2,z*1.03) for x,z in spb(b,h,9)],.024,bgold,7,e,None,1);platte2d(spb(b,h,9),.39,eiche6,.004,e);Netz().box((0,-.205,h*.4),(.02,.02,h*.8)).ob(bgold,0,1,True,e)
    [Netz().box((k*b*.25,-.205,h*z),(b*.4,.02,.035)).ob(bgold,.004,1,True,e) for k in(-1,1) for z in(.18,.5)];[torus(.045,.013,bgold,e,T(k*.09,-.225,h*.34,pi/2,0,0),16,6) for k in(-1,1)];platte2d([(x*.8,z*.8+h*.7) for x,z in spb(b*.62,h*.3)],.4,rotg if an else dunkelg,.003,e)
eiche6=mat('#4a1c16',0,.45,.4,9,.5,'#a05a40',.6,'#0c0202',.15,coat=.4)
def strebe(par,x,y,z,h,b=.15,t=.18,fi=.45):Netz().box((x,y,z+h/2),(b,t,h),None,(1,1,1),0,.82).ob(dmarm,.018,2,True,par);Netz().box((x,y-.01,z+h*.55),(b*1.06,t*1.04,.035)).ob(bgold,.006,1,True,par);fiale(par,x,y,z+h-.03,fi,b*.42)
def giebeld(par,x,y,z,w,d,h,m=None,laengs=False,kr=True):# steiles Dach; laengs = First entlang x, sonst Giebel nach vorn
    m=m or dachr;e=leer(T(x,y,z,0,0,pi/2 if laengs else 0),par);b,t=(d,w) if laengs else (w,d);P=[(-b/2-.1,-.04),(-b*.24,h*.56),(0,h),(b*.24,h*.56),(b/2+.1,-.04)];platte2d(P,t+.12,m,.015,e)
    for s in(-1,1):# Schindelreihen und Ortgang
        for j in range(5):
            q=(j+.5)/5;i=0 if q<.5 else 1;u=(q-.5*i)*2;a,b_=P[i],P[i+1];xx=a[0]+(b_[0]-a[0])*u;zz=a[1]+(b_[1]-a[1])*u;[rohr([(k*xx,-t/2-.05,zz+.008),(k*xx,t/2+.05,zz+.008)],.013,m,5,e,None,1) for k in(-1,1)] if s>0 else 0
        yy=s*(t/2+.06);rohr([(px,yy,pz) for px,pz in P],.032,bgold,7,e,None,1);kugeln([(k*(a[0]+(b_[0]-a[0])*u),yy,a[1]+(b_[1]-a[1])*u+.03,.045) for k in(-1,1) for a,b_ in((P[0],P[1]),(P[1],P[2])) for u in(.25,.7)],.045,bgold,e,8) if kr else 0
    rohr([(0,-t/2-.06,h),(0,t/2+.06,h)],.035,bgold,7,e,None,1);k=max(2,int(t/.3));kugeln([(0,-t/2+t*(i+.5)/k,h+.06,.04) for i in range(k)],.04,bgold,e,8)
def turm6(par,x,y,r,h,sp,z=0,m=None,fe=3,an=1,dm=None,n=8,fin=1):# achteckiger Kathedralturm mit Wimpergen
    m=m or smarm;ro=-pi/2+pi/n;Netz().prisma(ngon(n,r*1.22,ro,x,y),z,z+.14,.95,(1,1,1),None,(x,y)).ob(dmarm,.02,2,True,par);Netz().prisma(ngon(n,r,ro,x,y),z+.1,z+h,.92,(1,1,1),None,(x,y)).ob(m,.02,2,True,par);ap=cos(pi/n);b=2*r*sin(pi/n)
    for i in range(n):# Eckdienste
        a=ro+i*2*pi/n
        if sin(a)<.55:rohr([(x+r*1.0*cos(a),y+r*1.0*sin(a),z+.1),(x+r*.93*cos(a),y+r*.93*sin(a),z+h)],.036*min(1.2,r*2.6),dmarm,7,par,None,1)
    for q in(.36,.7):leiste(ngon(n,r*(1-.08*q)*1.0,ro,x,y),z+h*q,.04,.08,bgold,.006,par) if h>1.2 else 0
    for i in range(n):
        a=ro+(i+.5)*2*pi/n
        if sin(a)>.35:continue
        for j in range(fe):zz=z+h*(.07+.92*j/fe)+.05;q=r*(1-.08*(zz-z)/h)*ap;lanz(par,T(x+q*cos(a),y+q*sin(a),zz,0,0,a+pi/2),b*.5,h*.62/fe,an>(i+j)%2 if an<2 else 1,None,False)
        q=r*.95*ap;platte2d([(-b*.56,0),(0,b*1.25),(b*.56,0)],.07,m,.008,par,T(x+q*cos(a),y+q*sin(a),z+h-.06,0,0,a+pi/2));rohr([T(x+q*cos(a),y+q*sin(a),z+h-.06,0,0,a+pi/2)@V(p) for p in((-b*.58,-.045,0),(0,-.045,b*1.3),(b*.58,-.045,0))],.016,bgold,6,par,None,1);rose(par,(x+q*1.07*cos(a),y+q*1.07*sin(a),z+h+b*.32),b*.17,1,None,pi/2,0) if r>.3 else 0
    leiste(ngon(n,r*.94,ro,x,y),z+h-.05,.07,.13,bgold,.01,par);return nadel6(par,x,y,z+h,r*.95,sp,dm,n,fin)
def bogen6(par,a,b,h,w=.1):# Strebebogen
    a,b=V(a),V(b);m=a.lerp(b,.45)+V((0,0,h));rohr([a,a.lerp(m,.55)+V((0,0,h*.28)),m,b],w*.5,dmarm,8,par,None,6);rohr([p+V((0,-w*.35,w*.35)) for p in(a,a.lerp(m,.55)+V((0,0,h*.28)),m,b)],w*.16,bgold,6,par,None,6)
Z0=.32
def teich(r=2.55,st=1,steg=True,insel_=.735):# Vierpass-Becken mit spiegelndem rotem Wasser, Stufen und Terrasse
    g=leer(VIERTEL);Netz().prisma(vpass(r*1.05),-.02,.09,.985).ob(hmarm,.02,2,True,g);Netz().prisma(vpass(r),.07,.13).ob(dmarm,.01,1,True,g);n=len(vpass(r));A,B=vpass(r),vpass(r*.915);v=[(x,y,.1) for x,y in A]+[(x,y,.25) for x,y in A]+[(x,y,.25) for x,y in B]+[(x,y,.1) for x,y in B];Netz().add(v,[(a*n+i,a*n+(i+1)%n,((a+1)%4)*n+(i+1)%n,((a+1)%4)*n+i) for a in range(4) for i in range(n)]).ob(smarm,.018,2,True,g)
    for q,w in((.957,.026),)+(((.99,.014),) if st>2 else ()):P=vpass(r*q);rohr([(x,y,.255) for x,y in P]+[(*P[0],.255)],w,bgold,6,g,None,1)
    Netz().add([(x,y,.17) for x,y in vpass(r*.93)],[tuple(range(n))]).ob(teichm,0,0,False,g)
    R=r*insel_;[Netz().prisma(ngon(48,R*q),z0,z1).ob(m,.015,2,True,g) for q,z0,z1,m in((1.05,.1,.225,dmarm),(1.0,.2,Z0-.02,smarm))];torus(R*1.0,.016,bgold,g,T(0,0,Z0-.025),80,6);N=[Netz(),Netz()];k=.37# Schachbrettboden, über Eck
    for i in range(-9,10):
        for j in range(-9,10):
            x,y=k*(i+j)*.7071,k*(i-j)*.7071
            if math.hypot(x,y)<R*.97-.2:N[(i+j)%2 if 0 else i%2 ^ j%2].box((x,y,Z0-.01),(k*.965,k*.965,.03),T(x,y,0,0,0,pi/4)@T(-x,-y,0),grau(.12))
    Netz().prisma(ngon(48,R*.965),Z0-.05,Z0-.012).ob(rmarm,0,1,True,g);N[0].ob(hmarm,.01,1,True,g);N[1].ob(dmarm,.01,1,True,g)
    if steg:
        for i in range(3):Netz().box((0,-r*1.0-.1+.13*i,.05+.09*i),(1.05-.08*i,.3,.1)).ob(hmarm,.015,2,True,g)
        Netz().box((0,-(r*.93+R)/2,.2),(.78,r*.93-R+.3,.2)).ob(hmarm,.015,2,True,g);[Netz().box((s*.42,-(r*.97+R)/2,.24),(.08,r*.97-R+.05,.26)).ob(dmarm,.015,2,True,g) for s in(-1,1)];[rohr([(s*.42,-r*.97-.02,.385),(s*.42,-R-.02,.385)],.022,bgold,6,g,None,1) for s in(-1,1)];[(Netz().box((s*.46,-r*.98,.28),(.17,.17,.46)).ob(dmarm,.02,2,True,g),kugel((s*.46,-r*.98,.58),.095,bgold,g,n=14)) for s in(-1,1)]
    for i in range(2 if st<3 else 5):a=[-2.45,-.7,-1.1,-2.05,-2.9][i];q=R+.32*r/2.55;rose(g,(q*cos(a),q*sin(a),.17),.13,st>2,None,0);kugel((q*cos(a)+.12,q*sin(a)-.05,.175),.11,blatt,g,(1,1,.12),10)
    [bluete(g,R*1.14*cos(a),R*1.14*sin(a),.18,5,.28) for a in((-2.2,-.95,-.4,-2.75) if st>2 else (-.95,))];bluete(g,0,-R*.75,Z0+.008,[4,0,14,0,26][st-1],R*.8)
    q=r*.845;e=leer(T(q,.12,.178),g);w=[.13,.16,.19][PH(st)]*r/2.55# Mond spiegelt sich im Wasser
    if PH(st)==2:drehk([(w,0),(1e-4,.004)],mondf,30,0,e,T(0,0,0,0,0,0,(1.0,1.25,1)))
    else:sichel(e,T(0,-w,0,pi/2,0,0),w,mondf,.006,rand=False,of=.45 if PH(st)==0 else .7)
    return leer(T(0,0,Z0)@VIERTEL)
def zaun6(par,r,a0,a1,h=.42,k=None):# Schmiedezaun mit Rosenspitzen entlang der Terrasse
    k=k or int(abs(a1-a0)*r/.15);L=[(r*cos(a0+(a1-a0)*i/k),r*sin(a0+(a1-a0)*i/k)) for i in range(k+1)];N=Netz();[N.box((x,y,h/2),(.022,.022,h)) for x,y in L];N.ob(dmarm,.004,1,True,par);[rohr([(x,y,h*q) for x,y in L],.014,bgold,5,par,None,1) for q in(.22,.82)];kugeln([(x,y,h+.02,.027) for x,y in L],.027,bgold,par,8)
def saal(par,x,y,w,d,h,dh,st,an=1,laengs=False,m=None,ro_=0,nf=0,frei=.8):# Hauptschiff mit Strebepfeilern
    m=m or smarm;Netz().box((x,y,.07),(w+.18,d+.18,.16)).ob(dmarm,.025,2,True,par);Netz().box((x,y,h/2),(w,d,h)).ob(m,.02,2,True,par);P=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)];leiste(P,h-.07,.09,.14,dmarm,.015,par);leiste(P,h-.1,.03,.1,bgold,.005,par);giebeld(par,x,y,h,w,d,dh,None,laengs)
    if not laengs:platte2d([(-w/2,0),(0,dh*.9),(w/2,0)],.1,m,.01,par,T(x,y-d/2-.03,h-.02));rosette(par,T(x,y-d/2-.07,h+dh*.32),ro_,an) if ro_ else 0
    for i in range(nf):
        u=x-w/2+(i+.5)*w/nf
        if abs(u-x)>frei/2:lanz(par,T(u,y-d/2-.01,h*.16),w/nf*.42,h*.66,an if an!=1 else 1)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Palast des Blutmonds, Wahrzeichen: Kristall im Mond
    S(1);g=teich(2.6,st);a=PH(st);S(2);kr=lambda x,y,z,s:kristall((x,y,z),.2*s,.85*s,blau,g,(0,0,0),6,.45)
    if a==0:
        saal(g,0,.25,1.35,1.5,.95,1.0,st,0,ro_=.0);tor6(g,T(0,-.53,0),.5,.82,1);lanz(g,T(0,-.57,1.12),.2,.42,1);[strebe(g,k*.74,-.5,0,1.0) for k in(-1,1)];[strebe(g,k*.74,.4,0,.95,fi=.35) for k in(-1,1)];halter(g,0,.0,2.3,.42,.35);mond6(g,0,.0,2.62,.52,st);kr(0,-.08,2.28,.95);[busch6(g,k*1.05,-.95,.95,0,3) for k in(-1,1)];return
    if a==1:
        saal(g,0,.75,2.5,1.1,1.25,.95,st,1,True,nf=6,frei=1.2);S(3);saal(g,0,.2,1.45,1.7,1.35,1.25,st,1,ro_=.3);tor6(g,T(0,-.68,0),.56,.95);S(4);[turm6(g,k*1.02,-.32,.36,1.95,1.45,fe=3) for k in(-1,1)];halter(g,0,-.1,2.95,.42,.35);mond6(g,0,-.1,3.36,.68,st);kr(0,-.2,2.92,1.15)
        [kandel(g,k*.75,-1.45,.95) for k in(-1,1)];[busch6(g,k*1.35,-.95,.95,1,4) for k in(-1,1)];[strebe(g,k*1.32,.25,0,1.15) for k in(-1,1)];return
    saal(g,0,.8,2.75,1.15,1.4,1.05,st,1,True,nf=8,frei=1.3);S(3);saal(g,0,.2,1.55,1.75,1.55,1.4,st,1,ro_=.36);tor6(g,T(0,-.72,0),.6,1.05);S(4);[turm6(g,k*1.12,-.3,.4,2.5,1.75,fe=4,an=2) for k in(-1,1)];S(5);[turm6(g,k*1.5,1.05,.27,1.9,1.2,fe=2,an=2,dm=dachs_) for k in(-1,1)];mz=3.95;mond6(g,0,.35,mz,.84,st);[rohr([(k*.98,-.2,2.75),(k*1.02,.15,3.1),(k*.9,.33,3.5)],lambda t:.06*(1-t)+.02,bgold,8,g) for k in(-1,1)];kr(0,-.62,mz-.66,1.3);S(6)
    [bogen6(g,(k*1.62,-.2,1.0),(k*1.05,.55,1.5),.25) for k in(-1,1)];[strebe(g,k*1.62,-.2,0,1.05,fi=.4) for k in(-1,1)];[kandel(g,k*.8,-1.45,1.05) for k in(-1,1)];[busch6(g,k*1.25,-1.15,1,1,5) for k in(-1,1)];zaun6(g,1.82,-pi/2+.32,-pi/2+1.25);zaun6(g,1.82,-pi/2-.32,-pi/2-1.25);[fleder(g,p,s,rz,k) for p,s,rz,k in(((-1.35,-.3,4.35),.34,.3,1),((1.3,-.5,4.75),.28,-.3,0),((1.75,-.2,3.5),.24,-.2,1),((-1.85,-.1,3.3),.22,.2,0))];ranke(g,[(-.75,-.74,.0),(-.62,-.8,.6),(-.5,-.78,1.15),(-.2,-.8,1.42),(.2,-.8,1.42),(.5,-.78,1.15),(.62,-.8,.6),(.75,-.74,0)],.035,1,7,.085)
def dach8(par,z,r,h,m=None,n=8,nc=None,nr=3,x=0,y=0):# geschwungenes Achteckdach mit hochgezogenen Ecken
    m=m or dachr;nc=nc or bgold;K=8;J=9;v=[];ro=-pi/2+pi/n
    for j in range(J+1):
        t=j/J;q=r*((1-t)**1.55*.93+.07);zz=z+h*t**.72
        for i in range(n):
            for k in range(K):
                u=k/K;a0,a1=ro+i*2*pi/n,ro+(i+1)*2*pi/n;ec=abs(1-2*u)**2.2;px=cos(a0)*(1-u)+cos(a1)*u;py=sin(a0)*(1-u)+sin(a1)*u;f=1+.1*ec*(1-t)**3;v.append((x+q*px*f,y+q*py*f,zz+.26*r*ec*(1-t)**3.2))
    M_=n*K;o=Netz().add(v,[(j*M_+i,j*M_+(i+1)%M_,(j+1)*M_+(i+1)%M_,(j+1)*M_+i) for j in range(J) for i in range(M_)]+[tuple(range(M_-1,-1,-1)),tuple(J*M_+i for i in range(M_))]).ob(m,0,1,True,par);o.data.set_sharp_from_angle(angle=.5)
    for i in range(M_):
        if sin(ro+i*2*pi/M_)>.75:continue
        L=[V(v[j*M_+i])+V((0,0,.012)) for j in range(J+1)]
        if i%K==0:rohr(L,.036*min(1.15,r),nc,7,par,None,1);d=(L[0]-L[1]).normalized();rohr([L[0],L[0]+d*.1*r+V((0,0,.06*r)),L[0]+d*.13*r+V((0,0,.2*r))],lambda t:.036*(1-t)+.008,nc,7,par);kugel(L[0]+d*.02+V((0,0,-.13)),.05,rotg,par,(1,1,1.3),10)
        elif i%2==0:rohr(L,.016,m,5,par,None,1)
    rohr([v[i] for i in range(M_)]+[v[0]],.03,nc,6,par,None,1)
def mondtor(par,M,r,st,an=1):# rundes Mondtor mit rotem Papierfenster
    e=leer(M,par);z=r*1.02;drehk([(r*1.28,-.13),(r*1.28,.13),(r,.16),(r,-.13)],dmarm,56,.02,e,T(0,0,z,pi/2,0,0),deckel=False);[torus(q,w,bgold,e,T(0,-.15,z,pi/2,0,0),60,8) for q,w in((r*1.27,.03),(r*1.0,.034))];drehk([(r,.06),(1e-4,.06)],papier if an else dunkelg,48,0,e,T(0,0,z,pi/2,0,0));n=Netz()
    for u in(-.6,-.3,0,.3,.6):hh=math.sqrt(1-u*u)*r;n.box((u*r,-.075,z),(.022,.03,2*hh))
    for u in(-.45,0,.45):hh=math.sqrt(1-u*u)*r;n.box((0,-.08,z+u*r),(2*hh,.03,.022))
    n.ob(eiche6,.003,1,True,e);[rose(e,(r*1.14*cos(a),-.15,z+r*1.14*sin(a)),.075,1,None,pi/2) for a in(pi/4,3*pi/4,pi/2)] if st>2 else 0;return e
@geb
def dojo(st):# Pagode hinter dem Mondtor, Wahrzeichen: Yin und Yang
    S(51);g=teich(2.5,st);a=PH(st);S(52)
    def stock(z,r,h,an,ro=-pi/2+pi/8):
        Netz().prisma(ngon(8,r,ro,0,.4),z,z+h).ob(smarm,.02,2,True,g)
        for i in range(8):
            w=ro+i*pi/4
            if sin(w)<.6:rohr([(r*1.02*cos(w),.4+r*1.02*sin(w),z),(r*1.02*cos(w),.4+r*1.02*sin(w),z+h)],.05,rmarm,8,g,None,1)
            w+=pi/8;b=2*r*sin(pi/8)
            if sin(w)<.35:Netz().box((0,0,0),(b*.66,.05,h*.62),T(r*.925*cos(w),.4+r*.925*sin(w),z+h*.5,0,0,w+pi/2)).ob(papier if an>1 or (an and i%2) else dunkelg,.004,1,True,g);[Netz().box((0,0,0),d,T(r*.925*cos(w),.4+r*.925*sin(w),z+h*.5,0,0,w+pi/2)@T(u,-.035,q)).ob(eiche6,.003,1,True,g) for u,q,d in((0,0,(.022,.02,h*.62)),(-b*.17,0,(.018,.02,h*.62)),(b*.17,0,(.018,.02,h*.62)),(0,0,(b*.66,.02,.022)),(0,h*.32,(b*.76,.05,.04)),(0,-h*.32,(b*.76,.05,.04)))]
        leiste(ngon(8,r*1.0,ro,0,.4),z+h-.09,.06,.1,bgold,.008,g)
    L=[[(.16,.95,.85,1.5,.75)],[(.16,1.12,.95,1.68,.72),(1.62,.74,.6,1.22,.75)],[(.16,1.18,1.0,1.78,.68),(1.64,.84,.6,1.36,.55),(2.66,.56,.48,1.0,.62)]][a]
    Netz().prisma(ngon(8,L[0][1]*1.25,-pi/2+pi/8,0,.4),0,.17,.97,(1,1,1),None,(0,.4)).ob(dmarm,.025,2,True,g)
    for i,(z,r,h,rd,dh) in enumerate(L):stock(z,r,h,0 if a==0 else 1 if a==1 else 2);dach8(leer(T(0,.4,0),g),z+h-.03,rd,dh,(dachr,dachs_,dachr)[i]);top=z+h+dh-.03
    S(53);mondtor(g,T(0,.4-L[0][1]*.93-.2,.12),[.44,.5,.54][a],st);Netz().box((0,.4-L[0][1]-.32,.06),(.95,.5,.13)).ob(hmarm,.02,2,True,g)
    s=[.8,.98,1.12][a];zz=top+.14+.45*s
    if a==2:mond6(g,0,.62,zz+.05,.8,st)
    elif a==1:sichel(g,T(0,.46,zz-.72),.72,mondf,.1,rand=True,of=.55)
    else:sichel(g,T(0,.46,zz-.56),.56,mondf,.08,rand=True,of=.36)
    rohr([(0,.4,top-.1),(0,.4,top+.2)],.06,bgold,8,g,None,1);hier(koenig,lambda:yinyang(g,T(0,.36 if a<2 else -.3,zz),s),gold=bgold,weissf=hellw,tief=nachts);S(54)
    if a==0:ahornb(g,-1.38,-.45,.62,1);busch6(g,1.2,-.85,.85,0,3);return
    # Gong als Mondscheibe
    q=leer(T(1.42,-.75,0,0,0,-.25),g);[rohr([(x,0,0),(x*1.05,0,1.35)],.055,dmarm,9,q,None,1) for x in(-.42,.42)];rohr([(-.68,0,1.42),(-.3,0,1.34),(.3,0,1.34),(.68,0,1.42)],.055,rmarm,8,q);kugeln([(x,0,1.42,.06) for x in(-.7,.7)],.06,bgold,q);drehk([(.31,-.03),(.33,0),(.31,.03)],bgold,34,.01,q,T(0,0,.8,pi/2,0,0));torus(.24,.014,rmarm,q,T(0,-.035,.8,pi/2,0,0),30,5);kugel((0,-.03,.8),.08,bgold,q,(1,.5,1),14)
    ahornb(g,-1.42,-.5,.86,1);[kandel(g,k*.98,-1.28,.8) for k in(-1,1)]
    if a==2:ahornb(g,1.62,.75,.95,2);ahornb(g,-1.62,.65,.98,0);zaun6(g,1.78,-pi/2-.42,-pi/2-1.35);zaun6(g,1.78,-pi/2+.42,-pi/2+1.2);[fleder(g,p,s_,rz,k) for p,s_,rz,k in(((-1.3,-.2,4.0),.3,.3,1),((1.4,-.4,3.6),.26,-.3,0),((1.15,-.3,4.9),.22,-.2,1))];[klinge6(g,T(-1.6+.17*i,-.95-.09*i,0,0,.12*(i-1),.1),.7) for i in range(3)]
def klinge6(par,M,h=1):e=leer(M,par);platte2d([(-.035,0),(-.05,h*.12),(-.045,h*.66),(.045,h*.66),(.05,h*.12),(.035,0)],.03,stahlb,.008,e);drehk([(.1,h*.65),(.1,h*.69)],bgold,16,.005,e);rohr([(0,0,h*.68),(0,0,h*.94)],.028,rmarm,8,e,None,1);kugel((0,0,h*.95),.036,bgold,e,n=8)
def schwert6(par,M,s=1,mitte=None):# Fürstenschwert: heller Stahl, rote Blutrinne, goldene Mondsichel als Parierstange
    q=leer(M@T(s=s),par);platte2d([(-.14,-.1),(-.34,.35),(-.3,2.0),(.3,2.0),(.34,.35),(.14,-.1)],.1,stahlb,.035,q);platte2d([(-.03,.2),(-.045,.45),(-.04,1.9),(.04,1.9),(.045,.45),(.03,.2)],.14,rotg,.005,q);[Netz().box((0,-.075,.55+.3*i),(.17,.02,.03),T(0,0,0,0,(.5,-.5)[i%2],0)@T()).ob(bgold,.004,1,True,q) for i in range(0)]
    sichel(q,T(0,0,1.9),.78,goldh,.2,q=.86,of=.42);sichel(q,T(0,-.06,1.98),.66,bgold,.16,q=.8,of=.36);drehk([(.2,-.14),(.23,0),(.2,.14)],bgold,24,.02,q,T(0,0,2.1,pi/2,0,0));kugel((0,-.1,2.1),.14,rotg,q,n=18);rohr([(0,0,2.2),(0,0,2.78)],.072,rmarm,10,q,None,1);[torus(.076,.018,bgold,q,T(0,0,z),18,6) for z in(2.32,2.46,2.6,2.74)];kristall((0,0,2.8),.12,.36,kerze,q,(0,0,0),6,.45);return q
def windung(par,x,y,z0,z1,r,n,dr=.05,auf=1,bl=6,rs=.13,ph=0):# Ranke, die sich um etwas windet
    k=n*8;P=[(x+r*cos(ph+i*2*pi/8),y+r*.62*sin(ph+i*2*pi/8),z0+(z1-z0)*i/k) for i in range(k+1)];rohr(P,lambda t:dr*(1.15-.6*t),ast,9,par,None,5);j=0
    for i,p in enumerate(P):
        a=ph+i*2*pi/8;dorn(par,p,(cos(a),sin(a),U(-.2,.6)),dr*3,dr*.65)
        if sin(a)<.2:[blattn(par,(p[0]+U(-.13,.13),p[1]-dr*1.2,p[2]+U(-.1,.1)),dr*3.2) for _ in range(4)]
        if sin(a)<-.6 and j<bl:rose(par,(p[0],p[1]-dr*1.4,p[2]+.02),rs,auf,None,.95);j+=1
@geb
def festung(st):# Dornenburg, Wahrzeichen: Schwert, von Rosenranken umschlungen
    S(121);teich(3.1,st,insel_=.8);g=leer(T(0,0,Z0)@VIERTEL);a=PH(st);n=8;R=[1.95,2.12,2.2][a];h=[.72,1.0,1.12][a];ro=-pi/2+pi/n
    st_=lambda q,i=.83:[(R*q*(1 if k%2==0 else i)*cos(ro+k*pi/n),R*q*(1 if k%2==0 else i)*sin(ro+k*pi/n)) for k in range(2*n)]# Sternschanze
    S(122);Netz().prisma(st_(1.04),0,.15,.98).ob(dmarm,.02,2,True,g);Netz().prisma(st_(1),.1,h,.95).ob(smarm,.025,2,True,g);P=st_(.95);leiste(P,h-.06,.1,.17,dmarm,.02,g);rohr([(x*1.05,y*1.05,h-.1) for x,y in P]+[(P[0][0]*1.05,P[0][1]*1.05,h-.1)],.026,bgold,6,g,None,1)
    for k in range(2*n):# Fenster und Dornenzinnen
        A_,B_=V(P[k]),V(P[(k+1)%(2*n)]);m=(A_+B_)/2;w=math.atan2(-(B_.x-A_.x),B_.y-A_.y)
        if sin(w)<.3 and abs(m.x)>.55:lanz(g,T(m.x*1.02,m.y*1.02,h*.24,0,0,w+pi/2),.17,h*.56,a>0 or k%5==1,None,False)
        for t in(.25,.62,.98):p=A_.lerp(B_,t);horn_((p.x*.98,p.y*.98,h+.02),(p.x*1.06,p.y*1.06,h+.16),(p.x*1.04,p.y*1.04,h+.36),.05,g,dmarm)
    rohr([(x*.8,y*.8,h+.0) for x,y in P]+[(P[0][0]*.8,P[0][1]*.8,h)],.02,bgold,6,g,None,1);Netz().prisma([(x*.79,y*.79) for x,y in P],h-.03,h+.006).ob(rmarm,0,1,True,g)
    S(123);tor6(g,T(0,-R*.955*.83*1.05+.02,0),[.52,.62,.68][a],[.72,.98,1.1][a])
    T_=[k for k in range(0,2*n,2)];wi=lambda k:ro+k*pi/n
    if a==0:[fiale(g,P[k][0]*1.0,P[k][1]*1.0,h-.1,.75,.11) for k in T_]
    else:
        for k in T_:
            w=wi(k);vorn=sin(w)<-.5 and abs(cos(w))<.6;x,y=R*.97*cos(w),R*.97*sin(w);turm6(g,x,y,.31 if a==1 else .34,h+([.3,.55][a-1] if vorn else [.5,.95][a-1]),[.95,1.25][a-1],fe=2,an=2 if a>1 else 1,dm=dachr if (k//2)%2==0 or a<2 else dachs_,fin=a>1) if a>1 or (k//2)%2==0 or vorn else fiale(g,x,y,h-.1,.8,.11)
    S(124);r0=[1.0,1.2,1.25][a];Netz().prisma(ngon(16,r0,0),h-.05,h+.22,.92).ob(dmarm,.03,2,True,g);Netz().prisma(ngon(16,r0*.8,0),h+.2,h+.42,.9).ob(rmarm,.03,2,True,g);[torus(r0*q,.026,bgold,g,T(0,0,z),60,6) for q,z in((.93,h+.22),(.73,h+.42))]
    s=[.78,1.0,1.18][a];z=h+.42;S(125)
    if a==2:mond6(g,0,.75,z+1.72*s,1.28,st)
    elif a==1:sichel(g,T(0,.4,z+1.0),.98,mondf,.1,rand=True,of=.5)
    schwert6(g,T(0,0,z-.05,0,0,.0),s);windung(g,0,0,z-.05,z+[1.0,1.2,1.35][a]*s,.44*s,[1,2,2][a],[.045,.05,.055][a],a>0,[2,2,3][a],[.13,.16,.18][a],.6)
    S(126)# große Dornenranken um die Burg
    for k in(-1,1):
        if a>0:ranke(g,[(k*2.05,-1.35,-.1),(k*1.9,-1.62,.5),(k*1.35,-1.78,h*.95),(k*.85,-1.75,h+.35),(k*.45,-1.8,h+.3)],.075,1,5,.15,1.3)
        if a>1:ranke(g,[(k*2.45,.2,-.1),(k*2.62,-.1,1.0),(k*2.3,-.3,1.9),(k*1.75,-.35,2.3),(k*1.3,-.3,2.0)],.1,1,5,.18,1.4)
        busch6(g,k*1.0,-2.12,.9,a>0,3+a)
    if a>0:[kandel(g,k*.62,-2.2,.95) for k in(-1,1)]
    if a>1:[wache6(g,k*.98,-1.98,.0,.92) for k in(-1,1) if 0];[fleder(g,p,s_,rz,k) for p,s_,rz,k in(((-1.9,-.5,3.9),.36,.3,1),((1.95,-.6,3.6),.32,-.3,0),((1.5,-.3,5.0),.26,-.2,1),((-1.45,-.3,5.1),.24,.2,0))]
perg=mat('#d9bd94',0,.6,.1,6,.3,'#fff0d0',.4,'#4a2a18',.06)
rubin=mat('#d4082a',.0,.08,0,5,0,None,0,var=0,coat=1,emi='#ff1030',es=.75);porz=mat('#f0e8e4',0,.25,.02,5,.3,'#ffffff',.4,'#3a2028',.03,coat=.7)
def buch6(par,M,s):return hier(schatten,lambda:schatten.buch5(par,M,s),samt=dachr,dgold=bgold,bein=perg,vio=rosed,mag=rosed)
def buchz6(par,p,q,s,m):return hier(schatten,lambda:schatten.buchzu(par,p,q,s,m),bein=porz,vio=kerze)
@geb
def bib(st):# Kapitelhaus der verbotenen Bücher, Wahrzeichen: Buch
    S(11);g=teich(2.5,st);a=PH(st);n=10;R=[.98,1.12,1.2][a];h=[1.0,1.35,1.6][a];y0=.42;ro=-pi/2+pi/n;S(12)
    Netz().prisma(ngon(n,R*1.12,ro,0,y0),0,.16,.96,(1,1,1),None,(0,y0)).ob(dmarm,.02,2,True,g);Netz().prisma(ngon(n,R,ro,0,y0),.1,h,.96,(1,1,1),None,(0,y0)).ob(smarm,.02,2,True,g);leiste(ngon(n,R*.96,ro,0,y0),h-.07,.1,.15,dmarm,.015,g);leiste(ngon(n,R*.98,ro,0,y0),h-.1,.03,.1,bgold,.005,g)
    for i in range(n):# hohe Fenster, Strebepfeiler mit Bögen
        w=ro+(i+.5)*2*pi/n;ap=R*.975*cos(pi/n)
        if sin(w)<.3 and abs(w+pi/2)>.2 and abs(w-3*pi/2)>.2:lanz(g,T(ap*cos(w),y0+ap*sin(w),h*.16,0,0,w+pi/2),2*R*sin(pi/n)*.52,h*.7,a>0 or i==1)
        w=ro+i*2*pi/n
        if a>0 and (sin(w)<.5 and abs(cos(w))>.4):q=R*1.42;x,y=q*cos(w),y0+q*sin(w);strebe(g,x,y,0,h*.72,.14,.14,.42);bogen6(g,(x,y,h*.66),(R*.94*cos(w),y0+R*.94*sin(w),h*.95),.1,.08)
        elif a==0:fiale(g,R*1.0*cos(w),y0+R*1.0*sin(w),h-.1,.5,.06)
    # steiles Zehneckdach mit Laterne
    H=[.62,.8,.95][a];pr=[(1.08,0),(.86,.12),(.55,.5),(.36,1)];v=[(R*q*cos(ro+i*2*pi/n),y0+R*q*sin(ro+i*2*pi/n),h+H*t) for q,t in pr for i in range(n)];Netz().add(v,[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(3) for i in range(n)]+[tuple(range(n-1,-1,-1)),tuple(3*n+i for i in range(n))]).ob(dachr,.01,1,False,g);[rohr([v[j*n+i] for j in range(4)],.024,bgold,6,g,None,1) or kugeln([(*V(v[j*n+i]).lerp(V(v[(j+1)*n+i]),.5),.035) for j in range(3)],.035,bgold,g,8) for i in range(n) if sin(ro+i*2*pi/n)<.6];rohr([v[i] for i in range(n)]+[v[0]],.028,bgold,6,g,None,1);z=h+H
    if a>0:turm6(g,0,y0,R*.4,[0,.42,.6][a],.001,z-.08,fe=1,an=2,fin=0) if 0 else (Netz().prisma(ngon(8,R*.36,pi/8,0,y0),z-.05,z+.4).ob(smarm,.015,2,True,g),[lanz(g,T(R*.335*cos(w),y0+R*.335*sin(w),z+.02,0,0,w+pi/2),.15,.32,1,None,False) for w in(-pi/2,-pi/4,-3*pi/4,0,pi)],torus(R*.38,.03,bgold,g,T(0,y0,z+.4),40,6));z+=.4
    S(13);b=[.62,.78,.86][a];yv=y0-R*1.02;Netz().box((0,yv,h*.42),(b*1.35,.5,h*.84)).ob(smarm,.02,2,True,g);giebeld(g,0,yv,h*.84,b*1.35,.5,[.62,.85,.95][a]);platte2d([(-b*.66,0),(0,[.55,.76,.86][a]),(b*.66,0)],.08,smarm,.01,g,T(0,yv-.27,h*.83));tor6(g,T(0,yv-.27,0),[.34,.38,.42][a],h*.5);rosette(g,T(0,yv-.3,h*.84+[.17,.2,.22][a]),[.2,.27,.31][a],1,8 if a else 6)
    [strebe(g,k*b*.74,yv-.2,0,h*.86,.12,.14,.42) for k in(-1,1)]
    s=[.58,.72,.84][a];S(14);halter(g,0,y0,z+.12,.4*s,.25);(mond6(g,0,y0+.3,z+.42+.5*s,[.5,.86,1.02][a],st) if a else sichel(g,T(0,y0+.15,z-.02),.62,mondf,.08,rand=True,of=.4));buch6(g,T(0,y0-.12,z+.3+.3*s,.75,0,0),s)
    if a==0:busch6(g,1.2,-.95,.9,0,3);busch6(g,-1.2,-.95,.8,0,3);return
    [kandel(g,k*.72,-1.5,.9) for k in(-1,1)];[buchz6(g,p,q,.55,m) for p,q,m in(((-1.62,-.7,1.3),(.2,.3,.5),dachr),((1.68,-.6,1.55),(-.1,-.35,-.4),dachs_),((-1.5,-.3,2.35),(.1,-.2,.3),rmarm),((1.45,-.4,2.6),(.1,.25,-.3),dachr))[:2*a]];[busch6(g,k*1.28,-1.05,.85,1,4) for k in(-1,1)]
    if a>1:zaun6(g,1.78,-pi/2+.4,-pi/2+1.3);zaun6(g,1.78,-pi/2-.4,-pi/2-1.3);[fleder(g,p,s_,rz,k) for p,s_,rz,k in(((-1.25,-.2,4.0),.3,.3,1),((1.3,-.4,4.3),.26,-.3,0))]
def kupp6(par,x,y,z,r,h,m=None,n=12,kn=True):# Kuppel mit Goldrippen und Laterne
    m=m or dachr;pr=[(r*1.0*cos(t)**.8,h*sin(t)) for t in np.linspace(0,pi/2*.93,11)];drehk([(r*1.06,-.03),(r*1.06,.03)]+[(q,z_+.03) for q,z_ in pr],m,48,0,par,T(x,y,z));torus(r*1.06,.035,bgold,par,T(x,y,z),54,7)
    for i in range(n):w=-pi/2+(i+.5)*2*pi/n;(rohr([(x+q*1.01*cos(w),y+q*1.01*sin(w),z+z_+.035) for q,z_ in pr],lambda t:.024*(1.2-.6*t),bgold,6,par,None,1) if sin(w)<.7 else 0)
    if kn:drehk([(r*.2,h*.98),(r*.24,h*1.05),(r*.16,h*1.12),(r*.15,h*1.28),(r*.22,h*1.32),(r*.03,h*1.62)],bgold,14,.006,par,T(x,y,z))
    return z+h
def maske6(par,M,s=1,m=None,nc=None,froh=0):# venezianische Maske mit Federn
    e=leer(M@T(s=s),par);m=m or porz;nc=nc or bgold;kugel((0,0,0),.5,m,e,(.8,.42,1.12),36);kugel((0,-.2,-.05),.1,m,e,(.62,.9,1.7),14)
    for k in(-1,1):
        kugel((k*.17,-.185,.1),.105,nachts,e,(1.15,.3,.62),16);rohr([(k*(.17+.135*cos(t)),-.215+.02*abs(cos(t)),.1+.085*sin(t)) for t in np.linspace(0,2*pi,17)],.014,nc,5,e,None,1);rohr([(k*.05,-.225,.2),(k*.17,-.22,.265),(k*.33,-.15,.22)],.018,nc,6,e);kugel((k*.17,-.225,.1),.022,rotg,e,n=8)
        kristall((k*.23,-.2,-.14),.028,.1,rubin,e,(pi,0,0),6,.5)
    rohr([(-.15,-.16,-.3+(.05 if froh else -.06)),(0,-.195,-.33+(-.03 if froh else .04)),(.15,-.16,-.3+(.05 if froh else -.06))],.03,rosem,8,e);rohr([(.41*cos(t),-.02,.56*sin(t)) for t in np.linspace(0,2*pi,40)],.03,nc,7,e,None,1);kristall((0,-.2,.32),.06,.2,rubin,e,(0,0,0),6,.45)
    for i,t in enumerate(np.linspace(-1.0,1.0,7)):L=.62-.16*abs(t);q=leer(T(.36*math.sin(t),.03+.01*i,.44*cos(t),0,t,0),e);platte2d([(0,0),(.075,L*.35),(.07,L*.75),(0,L),(-.07,L*.75),(-.075,L*.35)],.03,(dachr,rosem,dachs_)[i%3],.01,q);rohr([(0,-.02,0),(0,-.02,L*.85)],.01,nc,5,q,None,1)
    return e
def freitreppe(par,y,b,k,z,t=.17):# geschwungene Freitreppe
    for i in range(k):q=b*(1+.13*(k-1-i));P=[(-q/2,0)]+[(q/2*sin(w),-t*(k-i)-.12*cos(w)) for w in np.linspace(-pi/2,pi/2,14)]+[(q/2,0)];Netz().prisma([(x,y+yy) for x,yy in P],0,z*(i+1)/k).ob((hmarm,rmarm)[0],.012,2,True,par)
    Netz().add([(x,y-t*(k-i)-.13+.02 if j==0 else y-t*(k-i-1)-.11,z*(i+1)/k+.006) for i in range(k) for j in(0,1) for x in(-b*.17,b*.17)],[(4*i,4*i+1,4*i+3,4*i+2) for i in range(k)]).ob(rosed,0,1,False,par)
@geb
def oper(st):# Maskenball-Saal mit Freitreppe und Kuppel, Wahrzeichen: Masken
    S(21);g=teich(2.6,st);a=PH(st);w=[1.7,2.0,2.15][a];h=[1.05,1.35,1.55][a];y0=.55;S(22);Netz().box((0,y0,.13),(w+.35,1.5,.26)).ob(dmarm,.03,2,True,g);Netz().box((0,y0,.2+h/2),(w,1.2,h)).ob(smarm,.03,2,True,g);yv=y0-.6;freitreppe(g,yv-.12,[.8,.95,1.05][a],4,.26)
    P=[(-w/2,yv),(w/2,yv),(w/2,yv+1.2),(-w/2,yv+1.2)];leiste(P,h+.1,.12,.2,dmarm,.02,g);leiste(P,h+.06,.035,.14,bgold,.006,g)
    for i,x in enumerate((-1,0,1)):# drei Festsaalbögen mit Vorhang
        x*=w*.31;b=w*.235;platte2d(spb(b,h*.78,9),.1,(kerzl if a>0 or i==1 else dunkelg),0,g,T(x,yv-.0,.26));rohr([(x+u,yv-.06,.26+z) for u,z in spb(b*1.06,h*.8,9)],.026,bgold,7,g,None,1)
        for k in(-1,1):platte2d([(0,h*.72),(k*b*.5,h*.45),(k*b*.5,0),(k*b*.3,0),(k*b*.36,h*.3),(k*b*.2,h*.5)],.05,dachr,.015,g,T(x,yv-.08,.26));kugel((x+k*b*.4,yv-.12,.26+h*.3),.03,bgold,g,n=8)
    for x in(-1.5,-.5,.5,1.5):x*=w*.31;drehk([(.085,0),(.07,.06),(.055,.1),(.05,h*.82),(.085,h*.9),(.085,h*.93)],bgold if a>1 else rmarm,16,.008,g,T(x,yv-.13,.26));fiale(g,x,yv-.1,h+.18,.38,.05) if a>0 else 0
    z=h+.22;S(23)
    if a==0:zk=kupp6(g,0,y0,z,.62,.55,None,10)
    else:Netz().prisma(ngon(16,[0,.74,.82][a],0,0,y0),z-.05,z+.36).ob(smarm,.02,2,True,g);[lanz(g,T([0,.72,.8][a]*cos(q),y0+[0,.72,.8][a]*sin(q),z+.0,0,0,q+pi/2),.15,.3,1,None,False) for q in np.arange(-pi-.1,.3,pi/7)];zk=kupp6(g,0,y0,z+.36,[0,.8,.9][a],[0,.75,.92][a],None,14)
    s=[.78,.92,1.08][a];zm=zk+[.44,.58,.7][a]*1.0;S(24);(mond6(g,0,y0+.25,zm+.12,[0,.72,.88][a],st) if a else sichel(g,T(0,y0+.1,zm-.5),.5,mondf,.08,rand=True,of=.4))
    maske6(g,T(-.36*s,y0-.2,zm+.06,-.05,.16,0),s*.86,porz,bgold,1);maske6(g,T(.4*s,y0-.34,zm-.06,-.05,-.16,0),s*.86,dachs_,bgold,0)
    if a==0:[busch6(g,k*1.25,-.75,.9,0,3) for k in(-1,1)];return
    S(25)
    for k in(-1,1):# Seitenpavillons
        x=k*(w/2+.2);r=[0,.36,.42][a];hh=[0,1.05,1.5][a];Netz().prisma(ngon(12,r*1.12,0,x,y0-.15),0,.2).ob(dmarm,.02,2,True,g);Netz().prisma(ngon(12,r,0,x,y0-.15),.1,hh,.97,(1,1,1),None,(x,y0-.15)).ob(smarm,.02,2,True,g);[lanz(g,T(x+r*.95*cos(q),y0-.15+r*.95*sin(q),zz,0,0,q+pi/2),.15,.42,1,None,False) for q in(-pi/2,-pi/2-.9,-pi/2+.9) for zz in((.3,) if a<2 else(.25,.85))];kupp6(g,x,y0-.15,hh,r*1.02,r*1.05,dachs_,8)
    [kandel(g,k*.95,-1.25,.95) for k in(-1,1)];[busch6(g,k*1.38,-.85,.85,1,4) for k in(-1,1)]
    if a>1:[maskt6(g,x,y,rz,m) for x,y,rz,m in((-.45,-1.35,.4,dachr),(-.12,-1.45,-.5,dachs_))];zaun6(g,1.84,-pi/2+.5,-pi/2+1.25);zaun6(g,1.84,-pi/2-.5,-pi/2-1.25);[fleder(g,p,s_,rz,k) for p,s_,rz,k in(((-1.35,-.2,4.0),.3,.3,1),((1.4,-.4,3.7),.26,-.3,0))]
def maskt6(par,x,y,rz,m,s=.62):# Maskentänzer
    e=leer(T(x,y,0,0,0,rz,s),par);drehk([(.34,0),(.3,.12),(.19,.45),(.11,.68),(.15,.85),(.12,1.0),(.05,1.04)],m,20,.01,e);torus(.33,.02,bgold,e,T(0,0,.03),26,6);[rohr([(k*.13,0,.93),(k*.33,-.08,.88),(k*.42,-.12,1.12)],.045,m,8,e) for k in(-1,1)];kugel((0,0,1.17),.13,porz,e,(1,.95,1.1),16);platte2d([(-.13,1.2),(-.05,1.25),(.05,1.25),(.13,1.2),(.06,1.14),(-.06,1.14)],.08,bgold,.01,e,T(0,-.1,0));[platte2d([(k*.03,1.24),(k*.12,1.5),(k*.2,1.42),(k*.1,1.22)],.03,rosem,.01,e,T(0,-.08,0)) for k in(-1,1)];kugel((0,.05,1.24),.12,dachs_,e,n=12)
kerzl=vflamm('#ffd890','#ff7a30','#c01020',1.25)
def pokal6(par,M,st):# Rosenkelch
    p=leer(M,par);Netz().prisma(ngon(8,.6,pi/8),0,.14,.88).ob(dmarm,.02,2,True,p);Netz().prisma(ngon(8,.46,pi/8),.13,.27,.85).ob(rmarm,.02,2,True,p);drehk([(.3,.27),(.22,.32),(.09,.44),(.075,.6),(.14,.68),(.075,.76),(.1,.86),(.3,.98),(.47,1.2),(.52,1.5),(.56,1.62),(.5,1.62),(.45,1.42),(.02,1.25)],bgold,40,.01,p);drehk([(.49,1.52),(1e-4,1.54)],teichm,32,0,p)
    [platte2d([(-.13,0),(0,.36),(.13,0),(0,-.1)],.05,rubin,.02,p,T(.44*cos(w),.44*sin(w),1.22,-.28,0,w+pi/2)) for w in np.arange(-pi,.1,pi/4)];[ranke(p,[(k*.4,-.02,1.05),(k*.8,-.04,1.0),(k*.92,-.02,1.35),(k*.56,0,1.58)],.04,st>1,1,.1,1.0) for k in(-1,1)];return p
@geb
def arena(st):# Duellhof mit Spiegelwasser und Säulengang, Wahrzeichen: Pokal
    S(41);g=teich(2.7,st,insel_=.8);a=PH(st);torus(1.18,.045,bgold,g,T(0,0,.03),64,8);Netz().add([(x,y,.03) for x,y in ngon(56,1.18)],[tuple(range(56))]).ob(teichm,0,0,False,g);[Netz().box((x,y,.045),d).ob(m,.012,2,True,g) for x,y,d,m in((0,0,(2.4,.46,.09),hmarm),(0,-.62,(.5,1.15,.09),hmarm),(0,.62,(.5,1.15,.09),hmarm))];Netz().prisma(ngon(32,.72,0),0,.12).ob(dmarm,.02,2,True,g);torus(.7,.02,bgold,g,T(0,0,.12),50,6)
    R=1.82;auf=[.95,.72,.66][a];K=[7,9,10][a];H=[.75,1.35,1.55][a];W=[-pi/2+auf+(2*pi-2*auf)*i/K for i in range(K+1)];S(42);b=2*R*sin((W[1]-W[0])/2)
    for i,w in enumerate(W):
        x,y=R*cos(w),R*sin(w);q=H*(1 if a or i%3 else .55);drehk([(.16,0),(.14,.07),(.095,.12),(.085,q*.86),(.14,q*.95),(.15,q)],(rmarm,smarm)[i%2],14,.012,g,T(x,y,0));fiale(g,x,y,H+.28 if a else q,.5 if a else .001 if i%3==0 else .34,.07) if a or i%3 else 0
    if a>0:
        for i in range(K):# Spitzbogengang
            w=(W[i]+W[i+1])/2;r=R*cos((W[1]-W[0])/2);M=T(r*cos(w),r*sin(w),0,0,0,w+pi/2);e=leer(M,g);bb=b*.74;A=[(x,z+H-.52) for x,z in spb(bb,.5,9)][1:-1];P=[(-b/2,H+.3),(-b/2,H-.08)]+[(-bb/2,H-.08)]+[q for q in A if q[1]>H-.08]+[(bb/2,H-.08),(b/2,H-.08),(b/2,H+.3)];platte2d(P,.18,smarm,.012,e);[rohr([(x,s*.1,z) for x,z in A],.018,bgold,6,e,None,1) for s in(-1,1)];Netz().box((0,0,H+.32),(b*1.03,.27,.07)).ob(dmarm,.012,1,True,e);rohr([(-b*.51,-.14,H+.33),(b*.51,-.14,H+.33)],.022,bgold,6,e,None,1)
            if a>1 and i%2==0:lat=leer(T(0,0,H-.28),e);kugel((0,0,0),.075,kerze,lat,(1,1,1.25),12);rohr([(0,0,.08),(0,0,.3)],.01,bgold,5,lat,None,1)
    else:rohr([(R*cos(w),R*sin(w),.3) for w in np.linspace(W[0],W[-1],40)],.035,bgold,7,g,None,1)
    S(43);s=[.72,.95,1.12][a];pokal6(g,T(0,0,.12,0,0,0,s),st);z=.12+1.62*s;kristall((0,0,z-.12*s),.17*s,.62*s,rubin,g,(0,0,0),6,.45)
    if a==0:sichel(g,T(0,.5,z-.1),.62,mondf,.08,rand=True,of=.45)
    else:mond6(g,0,.75,z+[0,.35,.5][a],[0,.78,1.0][a],st)
    for i,(k,r0) in enumerate(((-1,.95),(1,.95))):# gekreuzte Degen vorn
        for q in(-1,1):klinge6(g,T(k*1.42+q*.1,-1.42,.02,0,q*.5,0),[.7,.85,.95][a])
    if a>0:[kandel(g,k*.62,-1.75,.9) for k in(-1,1)];[busch6(g,k*1.0,-1.75,.7,1,4) for k in(-1,1)]
    else:[busch6(g,k*1.0,-1.7,.7,0,3) for k in(-1,1)]
    if a>1:[fleder(g,p,s_,rz,k) for p,s_,rz,k in(((-1.5,-.2,3.4),.32,.3,1),((1.5,-.4,3.7),.28,-.3,0),((1.75,0,2.8),.24,-.2,1))];[ranke(g,[(k*1.35,-1.5,0),(k*1.55,-1.25,.6),(k*1.62,-1.0,1.2),(k*1.5,-1.05,1.75)],.045,1,4,.11,1.2) for k in(-1,1)]
def obelisk(par,x,y,h,b=.17):Netz().box((x,y,.12),(b*2,b*2,.24)).ob(dmarm,.02,2,True,par);Netz().box((x,y,.27),(b*1.6,b*1.6,.05)).ob(bgold,.01,1,True,par);Netz().box((0,0,0),(b*1.25,b*1.25,h),T(x,y,.3+h/2),(1,1,1),0,.62).ob(smarm,.015,2,True,par);Netz().prisma(ngon(4,b*.56,pi/4),h+.3,h+.55,.02).ob(bgold,.006,1,False,par,T(x,y,0));[kristall((x,y-b*(.62-.12*q),.3+h*q),b*.24,b*.7,rubin,par,(0,0,0),6,.5) for q in(.3,.6)]
@geb
def schatz(st):# Rubingruft, Wahrzeichen: Truhe
    S(61);g=teich(2.55,st);a=PH(st);k=[2,3,4][a];b=[1.75,2.05,2.2][a];y0=.4;t=.3;S(62)
    for i in range(k):q=b*(1-.17*i);Netz().box((0,y0,t*(i+.5)),(q,q*.92,t)).ob((dmarm,smarm)[i%2],.03,2,True,g);P=[(-q/2,y0-q*.46),(q/2,y0-q*.46),(q/2,y0+q*.46),(-q/2,y0+q*.46)];leiste(P,t*(i+1)-.045,.035,.05,bgold,.006,g);[kristall((x,y0-q*.46-.005,t*(i+.28)),.045,.15,rubin,g,(0,0,0),6,.5) for x in np.linspace(-q*.42,q*.42,6) if abs(x)>.46 or i>1]
    zt=t*k;S(63);hp=[.62,.74,.82][a];yv=y0-b*.46-.1;Netz().box((0,yv+.12,hp*.46),(.95,.5,hp*.92)).ob(smarm,.02,2,True,g);giebeld(g,0,yv+.12,hp*.9,.95,.5,.36);platte2d([(-.46,0),(0,.32),(.46,0)],.08,smarm,.01,g,T(0,yv-.15,hp*.9));tor6(g,T(0,yv-.14,0),.44,hp*.72,1);platte2d([(-.09,0),(0,.11),(.09,0),(0,-.11)],.1,rubin,.02,g,T(0,yv-.19,hp*.9+.12));[strebe(g,q*.5,yv-.06,0,hp*.92,.12,.14,.4) for q in(-1,1)]
    s=[1.0,1.28,1.5][a];yt=y0+.12;S(64);hier(wild,lambda:kiste(leer(T(0,yt,zt),g),s),roh=eiche6,goldd=bgold,gold=bgold,kristr=rubin,blau=rubin);[kristall((x*s,yt+y*s,zt+.62*s),.07*s,.24*s,rubin,g,(U(-.4,.4),U(-.4,.4),0),6,.5) for x,y in((-.32,.05),(-.12,-.12),(.08,.08),(.3,-.08),(0,-.02))]
    zm=zt+1.0*s;(mond6(g,0,yt+.62,zm+.32*a,[0,.72,.92][a],st) if a else sichel(g,T(0,yt+.55,zt+.42),.56,mondf,.08,rand=True,of=.45))
    S(65);mz=lambda *q:hier(wild,lambda:wild.muenzen(*q),gold=bgold,goldd=bgold);mz(1.12,-1.12,0,.3+.06*a,.18+.07*a,50+40*a,g);[kristall((1.12+x,-1.15+y,.14+.05*a),.07,.24,rubin,g,(rx,ry,0),6,.5) for x,y,rx,ry in((-.1,0,.3,-.2),(.12,.05,-.1,.4),(.02,-.14,.5,.1))]
    if a==0:[obelisk(g,q*1.32,-.35,.75) for q in(-1,1)];busch6(g,-1.15,-1.05,.9,0,3);return
    [obelisk(g,q*1.42,-.3,[0,1.25,1.6][a]) for q in(-1,1)];[kandel(g,q*.72,-1.42,.9) for q in(-1,1)];mz(-1.12,-1.15,0,.26,.16,50,g);ranke(g,[(-b*.5,y0-b*.48,.02),(-b*.44,y0-b*.46,.45),(-b*.3,y0-b*.42,.7),(-b*.2,y0-b*.4,1.0)],.035,1,4,.1,1.2)
    if a>1:[obelisk(g,q*1.5,1.15,1.7) for q in(-1,1)];ranke(g,[(b*.5,y0-b*.48,.02),(b*.44,y0-b*.46,.45),(b*.3,y0-b*.42,.7),(b*.22,y0-b*.36,1.15)],.035,1,4,.1,1.2);zaun6(g,1.8,-pi/2+.45,-pi/2+1.3);zaun6(g,1.8,-pi/2-.45,-pi/2-1.3);[fleder(g,p,s_,rz,k_) for p,s_,rz,k_ in(((-1.35,-.2,3.9),.3,.3,1),((1.4,-.4,3.6),.26,-.3,0))]
trauben=mat('#5a1a4a',0,.25,.1,8,.3,'#d070b0',.5,'#12020e',.12,coat=.6);panel=mat('#ff9a78',0,.12,0,5,0,None,0,var=0,coat=1,emi='#ff7a4a',es=.55);panel2=mat('#c04a48',0,.12,0,5,0,None,0,var=0,coat=1,emi='#ff3028',es=.4);mondw=mat('#7a0a1a',.1,.04,.3,3,0,None,0,var=.1,coat=1,emi='#d0142c',es=.16);strahl6=mat('#ff5a68',0,.06,.2,5,0,None,0,var=0,coat=1,emi='#ff3048',es=.35);eisen6=mat('#24202a',.7,.32,.15,6,.8,'#b0a8b4',.6,'#040205',.06)
MZ=lambda *q:hier(wild,lambda:wild.muenzen(*q),gold=bgold,goldd=bgold)
FL6=lambda g,L:[fleder(g,p,s,rz,k) for p,s,rz,k in L]
def hantel6(par,M,r,l):return hier(schatten,lambda:schatten.hantel5(par,M,r,l),obs=eisen6,obsd=dmarm,vio=rotg,mag=rotg,dgold=bgold,bein=stahlb)
def hellebarde(par,M,h=1.6):e=leer(M,par);rohr([(0,0,0),(0,0,h)],.026,eiche6,8,e,None,1);platte2d([(-.03,h*.98),(0,h*1.24),(.03,h*.98)],.04,stahlb,.008,e);platte2d([(.0,h*.8),(.24,h*.74),(.3,h*.9),(.24,h*1.02),(.0,h*.95)],.04,stahlb,.01,e);platte2d([(0,h*.93),(-.22,h*.88),(0,h*.83)],.04,stahlb,.008,e);[torus(.034,.013,bgold,e,T(0,0,h*q),12,5) for q in(.78,.98)];return e
def puppe6(par,x,y,rz=0):e=leer(T(x,y,0,0,0,rz),par);rohr([(0,0,0),(0,0,.95)],.045,eiche6,8,e,None,1);rohr([(-.3,0,.68),(.3,0,.68)],.04,eiche6,8,e,None,1);drehk([(.1,.34),(.17,.5),(.18,.72),(.09,.82)],rosed,14,.01,e);kugel((0,0,.95),.1,hmarm,e,n=12);torus(.09,.02,bgold,e,T(0,-.17,.58,pi/2,0,0),16,5);Netz().prisma(ngon(8,.2),0,.07).ob(dmarm,.01,1,True,e)
@geb
def halle(st):# Waffenkammer, Wahrzeichen: Hantel auf Dornenarmen
    S(31);g=teich(2.55,st);a=PH(st);w=[1.8,2.2,2.4][a];h=[.85,1.05,1.2][a];y0=.5;yv=y0-.6;S(32);Netz().box((0,y0,.08),(w+.22,1.42,.18)).ob(dmarm,.025,2,True,g);Netz().box((0,y0,h/2),(w,1.2,h)).ob(smarm,.025,2,True,g);giebeld(g,0,y0,h,w,1.2,[.5,.62,.7][a],None,True);k=[1,3,3][a]
    for i in range(k):# Zwerchgiebel
        x=(i-(k-1)/2)*w*.33;b=[.85,.62,.68][a];hg=h+[.42,.34,.4][a];Netz().box((x,yv+.06,hg/2),(b,.34,hg)).ob(smarm,.02,2,True,g);giebeld(g,x,yv+.06,hg,b,.34,b*.85);platte2d([(-b*.5,0),(0,b*.78),(b*.5,0)],.08,smarm,.01,g,T(x,yv-.13,hg-.01));rosette(g,T(x,yv-.15,hg+b*.2),b*.17,1,6)
        if x or k==1:
            if x:lanz(g,T(x,yv-.12,.24),.24,h*.72,1)
    tor6(g,T(0,yv-.12,0),.46,h*.78);[strebe(g,q*w*.5,yv+.02,0,h*1.0,.15,.18,.42) for q in(-1,1)];S(33)
    for q in(-1,1):# gekreuzte Hellebarden
        hellebarde(g,T(q*.34,yv-.26,h*.52,0,-q*.62,0)@T(0,0,-.75),1.35) if a else hellebarde(g,T(q*w*.36,yv-.22,.05),1.2)
    s=[.5,.64,.78][a];z=h+[.5,.62,.7][a]+.1;zz=z+s*1.15
    for q in(-1,1):x=q*s*.62;rohr([(q*w*.36,y0,z-.35),(q*w*.42,y0-.05,z+.15),(x*1.35,y0-.08,zz-s*.35),(x,y0-.08,zz+s*.12)],lambda t:.095*(1-t)+.03,ast,9,g);[dorn(g,(q*w*.41,y0-.1,z+.1*j),(q,-.5,.3),.16,.04) for j in(-1,0.5,1.8)]
    (mond6(g,0,y0+.75,zz+.25,[0,.82,1.0][a],st) if a else sichel(g,T(0,y0+.5,zz-.45),.62,mondf,.08,rand=True,of=.45));hantel6(g,T(0,y0-.12,zz,0,-.07,-.55),s,s*2.9);S(34)
    hantel6(g,T(1.15,-1.2,.24,0,0,-.75),.24,.85);puppe6(g,-1.3,-.95,.3)
    if a==0:busch6(g,.75,-1.4,.6,0,2);return
    [turm6(g,q*(w*.5+.14),.95,.27,[0,1.25,1.75][a],[0,.85,1.15][a],fe=2,an=2,dm=dachs_) for q in(-1,1)];[kandel(g,q*.7,-1.42,.9) for q in(-1,1)];puppe6(g,1.62,-.55,-.4);[busch6(g,q*1.05,-1.5,.6,1,3) for q in(-1,)]
    for i in range(3):e=leer(T(-1.62+.13*i,-.42+.02*i,0,0,.06*(i-1),0),g);klinge6(e,T(0,0,0),.8)
    if a>1:[hellebarde(g,T(q*1.75,.15,0,0,q*.05,0),1.5) for q in(-1,1)];ranke(g,[(w*.5,yv-.12,0),(w*.47,yv-.2,.5),(w*.38,yv-.2,.95),(w*.3,yv-.18,1.3)],.035,1,4,.1,1.2);FL6(g,(((-1.4,-.2,3.6),.3,.3,1),((1.45,-.4,3.9),.26,-.3,0)))
def spalier(par,x,y,l,auf,rz=0,wein=True):# Rebzeile
    e=leer(T(x,y,0,0,0,rz),par);k=max(2,int(l/.45));[rohr([(-l/2+l*i/k,0,0),(-l/2+l*i/k,0,.62)],.022,eiche6,6,e,None,1) for i in range(k+1)];[rohr([(-l/2,0,z),(l/2,0,z)],.01,bgold,5,e,None,1) for z in(.32,.55)];Netz().box((0,0,.05),(l+.12,.26,.1)).ob(ast,.02,1,True,e)
    for i in range(k):
        cx=-l/2+l*(i+.5)/k;rohr([(cx,0,.05),(cx+.05,0,.3),(cx-.03,0,.56)],.024,ast,6,e)
        for j in range(15):blattn(e,(cx+U(-.2,.2),-.04+U(-.05,.05),U(.28,.66)),.13)
        if wein:[kugeln([(cx+dx+U(-.035,.035)*(1-q/4),-.12+U(-.02,.02),.42-.035*q+U(-.01,.01)) for q in range(5) for _ in range(3 if q<3 else 1)],.03,trauben,e,8) for dx in(-.1,.1)]
        elif auf>=0:[rose(e,(cx+dx,-.1,zz),.085,auf,None,.9) for dx,zz in((-.12,.5),(.08,.36),(.14,.58))]
def apfel6(par,M):return hier(koenig,lambda:koenig.apfel(par,M,schatten.apfelm),eiche=ast,gruen=blatt)
@geb
def farm(st):# Glashaus mit Rosen und Wein, Wahrzeichen: Apfel
    S(71);g=teich(2.55,st);a=PH(st);R=[.82,.92,1.02][a];h=[.62,.8,.95][a];y0=.5;n=8;ro=-pi/2+pi/n;S(72)
    def glash(x,y,r,hh,dh,nn=8):# achteckiges Glashaus mit Spitzkuppel
        q0=-pi/2+pi/nn;Netz().prisma(ngon(nn,r*1.06,q0,x,y),0,.2).ob(dmarm,.02,2,True,g);pr=[(1.0,.18),(1.0,hh),(.93,hh+dh*.3),(.7,hh+dh*.66),(.36,hh+dh*.92),(.14,hh+dh*1.04)];v=[(x+r*q*cos(q0+i*2*pi/nn),y+r*q*sin(q0+i*2*pi/nn),z) for q,z in pr for i in range(nn)];k=len(pr);F=[[],[]]
        for j in range(k-1):
            for i in range(nn):F[(i+j)%2].append((j*nn+i,j*nn+(i+1)%nn,(j+1)*nn+(i+1)%nn,(j+1)*nn+i))
        [Netz().add(v,f).ob(m,0,1,False,g) for f,m in zip(F,(panel,panel2))]
        for i in range(nn):
            if sin(q0+i*2*pi/nn)>.75:continue
            rohr([v[j*nn+i] for j in range(k)],.026,bgold,6,g,None,1);A,B=[(V(v[j*nn+i]),V(v[j*nn+(i+1)%nn])) for j in range(k)],0;[rohr([(p+q)/2 for p,q in A],.011,eisen6,5,g,None,1)];[rohr([p.lerp(q,t) for t in(0,1)],.02,bgold,6,g,None,1) for p,q in A[1:]]
        for i in range(nn):# Rosen hinter den Scheiben als Schatten
            w=q0+(i+.5)*2*pi/nn
            if sin(w)<.2:q=r*cos(pi/nn)+.012;[blattn(g,(x+q*cos(w)+U(-.16,.16)*sin(w),y+q*sin(w)+U(-.16,.16)*-cos(w),U(.22,hh*.7)),.12) for _ in range(7)]
        return hh+dh*1.04
    z=glash(0,y0,R,h,[.7,.85,1.0][a]);yv=y0-R*.95;Netz().box((0,yv+.02,.38),(.62,.3,.76)).ob(smarm,.02,2,True,g);giebeld(g,0,yv+.02,.74,.62,.3,.42);tor6(g,T(0,yv-.14,0),.32,.6);S(73)
    s=[.66,.84,.98][a];(mond6(g,0,y0+.45,z+.42*s+.25,[0,.7,.88][a],st) if a else sichel(g,T(0,y0+.3,z-.12),.52,mondf,.08,rand=True,of=.4));halter(g,0,y0,z+.12,.42*s,.3);apfel6(g,T(0,y0-.05,z+.02,0,.08,0,s));S(74)
    spalier(g,1.05,-1.15,.9,a>0,.0);spalier(g,-1.05,-1.15,.9,a>0,0,False)
    if a==0:return
    [glash(q*(R+.42),y0-.02,[0,.38,.46][a],[0,.5,.68][a],[0,.42,.52][a],6) and fiale(g,q*(R+.42),y0-.02,[0,.93,1.2][a],.4,.05) for q in(-1,1)];spalier(g,1.45,-.62,.7,1);spalier(g,-1.45,-.62,.7,1,0,False);[kandel(g,q*.42,-1.62,.85) for q in(-1,1)]
    f=leer(T(.42,-1.02,.14,0,pi/2,.3),g) if 0 else None
    if a>1:
        ahornb(g,1.72,.75,.85,2);ahornb(g,-1.72,.75,.85,0)
        for x,y in((.62,-.72),(-.62,-.72)):drehk([(.13,0),(.17,.14),(.17,.22),(.13,.36)],eiche6,16,.01,g,T(x,y,0));[torus(.165,.016,bgold,g,T(x,y,zz),20,5) for zz in(.09,.27)]
        FL6(g,(((-1.3,-.2,3.5),.3,.3,1),((1.35,-.4,3.8),.26,-.3,0)))
def herz6(par,M):e=leer(M,par);K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];platte2d([(x*1.17,z*1.17-.01) for x,z in K],.16,goldh,.03,e,T(0,.1,0));herz2(e,T());return e
@geb
def brunnen(st):# Kelch mit rotem Mondwasser, Wahrzeichen: Herz
    S(81);g=teich(2.4,st);a=PH(st);R=[1.0,1.15,1.28][a];S(82);P=vpass(R*1.12,64,.42,.6);[Netz().prisma([(x*q,y*q) for x,y in P],z0,z1).ob(m,.02,2,True,g) for q,z0,z1,m in((1.12,0,.12,hmarm),(1.0,.1,.4,smarm))];rohr([(x*1.0,y*1.0,.4) for x,y in P]+[(*P[0],.4)],.035,bgold,7,g,None,1);Netz().add([(x*.93,y*.93,.41) for x,y in P],[tuple(range(len(P)))]).ob(mondw,0,0,False,g)
    def schale6(z,r):drehk([(r*.1,z),(r*.5,z+.05),(r*.9,z+.2),(r,z+.32),(r*.93,z+.32),(r*.8,z+.26),(1e-4,z+.24)],(bgold if a>1 else hmarm),40,.01,g);[torus(r*q_,.012,dmarm,g,T(0,0,z+zz_),40,5) for q_,zz_ in((.72,.12),(.94,.23))];torus(r*.99,.026,bgold,g,T(0,0,z+.32),50,7);drehk([(r*.93,z+.285),(1e-4,z+.285)],mondw,40,0,g)
    def fall(z,r,zu,n,w0=0):[rohr([(r*cos(q),r*sin(q),z),((r+.1)*cos(q),(r+.1)*sin(q),z-.03),((r+.17)*cos(q),(r+.17)*sin(q),(z*.55+zu*.45)),((r+.2)*cos(q),(r+.2)*sin(q),zu)],lambda t:.03*(1-.4*t),strahl6,7,g) for q in[w0+i*2*pi/n for i in range(n)]]
    L=[[(.85,.5)],[(.82,.66),(1.5,.36)],[(.82,.78),(1.5,.5),(2.1,.28)]][a];drehk([(.34,.35),(.26,.5),(.13,.62),(.11,L[0][0]+.05)],rmarm,20,.012,g);zp=.41
    for i,(z,r) in enumerate(L):schale6(z,r);fall(z+.3,r*.97,zp,[7,8,6][i] if a else 6,i*.35-.2);zp=z+.29;(drehk([(.12,z+.24),(.08,z+.4),(.09,L[i+1][0]+.04)],bgold,14,.006,g) if i<len(L)-1 else 0)
    z=L[-1][0]+.3;s=[.56,.72,.86][a];S(83);drehk([(.1,z-.08),(.05,z+.1),(.07,z+.16)],bgold,12,.005,g);zh=z+.16+.68*s;(mond6(g,0,.45,zh+.12,[0,.78,.98][a],st) if a else sichel(g,T(0,.25,zh-.62),.62,mondf,.08,rand=True,of=.4));herz6(g,T(0,-.05,zh,0,0,0,s));S(84)
    [busch6(g,q*1.3,-.95,.75,a>0,3+a) for q in(-1,1)]
    if a==0:return
    for q in(-1,1):# geflügelte Wasserspeier
        speier(g,T(q*R*1.02,-R*.62,.38,0,0,q*.5),.8);[strebe(g,q*1.5,.9,0,[0,.9,1.3][a],.18,.18,.5)]
    [kandel(g,q*.68,-1.42,.9) for q in(-1,1)];ranke(g,[(-R*.8,-R*.75,.05),(-R*.4,-R*1.1,.42),(0,-R*1.14,.36),(R*.4,-R*1.1,.42),(R*.8,-R*.75,.05)],.035,1,6,.1,1.1)
    if a>1:zaun6(g,1.68,-pi/2+.5,-pi/2+1.3);zaun6(g,1.68,-pi/2-.5,-pi/2-1.3);FL6(g,(((-1.25,-.2,3.6),.3,.3,1),((1.3,-.4,3.9),.26,-.3,0)))
def speier(par,M,s=1):# Wasserspeier, kauernd
    e=leer(M@T(s=s),par);kugel((0,.02,.2),.18,dmarm,e,(.85,1.15,1.05),14);rohr([(0,-.05,.3),(0,-.2,.42),(0,-.32,.44)],.09,dmarm,10,e);kugel((0,-.3,.47),.11,dmarm,e,(.95,1.25,.9),14);rohr([(0,-.36,.44),(0,-.48,.41)],lambda t:.07*(1-t)+.02,dmarm,8,e,None,1)
    for k in(-1,1):horn_((k*.06,-.26,.55),(k*.14,-.2,.66),(k*.1,-.14,.76),.035,e,bgold);kugel((k*.055,-.4,.5),.022,rotg,e,n=8);platte2d([(0,0),(k*.12,.34),(k*.42,.52),(k*.36,.22),(k*.42,.05),(k*.22,.06)],.035,dmarm,.008,e,T(k*.08,.08,.26,-.2,0,-k*.3));rohr([(k*.12,-.1,.12),(k*.13,-.22,.02)],.055,dmarm,8,e,None,1)
def treppeng(b,h,n):P=[(-b/2,0)];[P.extend([(-b/2+b*.42*i/n,h*(i+1)/n),(-b/2+b*.42*(i+1)/n,h*(i+1)/n)]) for i in range(n)];return P+[(-x,z) for x,z in P[::-1]]
def hausg(par,x,y,w,d,h,hg,n,st,tor=False):# Haus mit Treppengiebel
    Netz().box((x,y,.08),(w+.14,d+.14,.17)).ob(dmarm,.02,2,True,par);Netz().box((x,y,h/2),(w,d,h)).ob(smarm,.02,2,True,par);platte2d([(-w/2,0),(0,hg*.86),(w/2,0)],d,dachr,.01,par,T(x,y+.04,h-.02));yy=y-d/2-.02;Pt=treppeng(w,hg,n);platte2d(Pt,.14,smarm,.012,par,T(x,yy,h-.03));rohr([(x+u,yy-.08,h-.03+z) for u,z in Pt],.018,bgold,6,par,None,1)
    [(Netz().box((x+s*(w/2-w*.42*(i+.5)/n),yy,h+hg*(i+1)/n),(w*.42/n*.9,.2,.05)).ob(bgold,.01,1,True,par),fiale(par,x+s*(w/2-w*.42*(i+.5)/n),yy,h+hg*(i+1)/n,.26,.032)) for i in range(n) for s in(-1,1)];leiste([(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],h-.08,.07,.12,bgold,.008,par)
    k=max(2,round(w/.36));[lanz(par,T(x+w*((i+.5)/k-.5),yy-.0,h*.5),w/k*.46,h*.36,1 if st>1 or i%2 else 0,None,False) for i in range(k)];[lanz(par,T(x+w*((i+.5)/k-.5),yy-.0,.2),w/k*.46,h*.28,st>1,None,False) for i in range(k) if not tor or abs((i+.5)/k-.5)>.2]
@geb
def bank(st):# Münzhaus mit Treppengiebeln und Wasserspeiern, Wahrzeichen: Goldmünze
    S(91);g=teich(2.55,st);a=PH(st);w=[1.25,1.35,1.45][a];h=[1.05,1.45,1.75][a];hg=[.6,.75,.85][a];y0=.45;S(92);hausg(g,0,y0,w,1.2,h,hg,4,st,True);yv=y0-.62
    if a:[hausg(g,q*(w/2+.42),y0+.1,.84,1.0,[0,.95,1.2][a],[0,.5,.6][a],3,st) for q in(-1,1)]
    tor6(g,T(0,yv-.0,0),.42,h*.5);rosette(g,T(0,yv-.08,h+hg*.3),[.17,.21,.25][a],1,8);[speier(g,T(q*(w/2+.02),yv-.02,h-.12,0,0,q*.35),[.5,.6,.68][a]) for q in(-1,1)];S(93)
    s=[.5,.62,.74][a];z=h+hg+.05+s;yM=y0-.35;(mond6(g,0,yM+.6,z+.18,[0,.88,1.05][a],st) if a else sichel(g,T(0,yM+.25,z-.72),.7,mondf,.08,rand=True,of=.45));halter(g,0,yM,z-s*.75,s*.9,.35);m=leer(T(0,yM-.05,z,0,0,0,s),g);wild.muenze(m,Matrix.Identity(4),goldh,rosed);torus(1.02,.04,bgold,m,T(rx=pi/2),60,6);S(94);MZ(1.2,-1.2,0,.28+.05*a,.16+.06*a,45+30*a,g)
    if a==0:busch6(g,-1.15,-1.05,.85,0,3);return
    MZ(-.95,-1.45,0,.2,.12,30,g);q=leer(T(-1.4,-1.0,0,0,0,.2),g);drehk([(.16,0),(.12,.05),(.03,.1),(.03,1.1),(.06,1.14)],bgold,12,.005,q);rohr([(-.42,0,.98),(0,0,1.12),(.42,0,1.05)],.026,bgold,7,q)
    for k,zz in((-1,.98),(1,1.05)):[rohr([(k*.42,0,zz),(k*.42+x,0,zz-.36)],.007,bgold,4,q,None,1) for x in(-.13,.13)];drehk([(1e-4,-.05),(.13,-.03),(.18,.03)],bgold,20,0,q,T(k*.42,0,zz-.38))
    rose(q,(-.42,0,.6),.1,1);kugel((.42,0,.71),.075,goldh,q,(1,1,.6),12);[kandel(g,q_*.6,-1.45,.9) for q_ in(-1,1)];busch6(g,1.5,-.75,.75,1,3)
    if a>1:zaun6(g,1.82,-pi/2+.75,-pi/2+1.3);FL6(g,(((-1.4,-.2,3.7),.3,.3,1),((1.45,-.4,4.0),.26,-.3,0),((1.6,0,2.9),.22,-.2,1)));ranke(g,[(w*.45,yv-.05,0),(w*.42,yv-.12,.6),(w*.36,yv-.12,1.2),(w*.2,yv-.12,1.75)],.035,1,4,.1,1.2)
def glocke(par,M,s=1):e=leer(M@T(s=s),par);drehk([(.34,0),(.3,.06),(.22,.28),(.18,.44),(.08,.52),(1e-4,.53)],bgold,28,.006,e);[torus(q,.016,goldh,e,T(0,0,z),28,5) for q,z in((.315,.05),(.21,.33))];kugel((0,0,-.03),.06,eisen6,e,n=10);torus(.05,.016,bgold,e,T(0,0,.57,pi/2,0,0),12,5)
def horn6(par,M,s=1):return hier(schatten,lambda:schatten.trichter5(par,M,s),obsd=goldh,dgold=bgold,bein=porz,portm=teichm,vio=rotg)
@geb
def radio(st):# Glockenturm mit Fledermäusen, Wahrzeichen: Horn
    S(101);g=teich(2.35,st);a=PH(st);b=[.46,.5,.54][a];H=[1.0,1.5,1.85][a];y0=.4;S(102);[Netz().box((0,y0,z),(b*2*q,b*2*q,.16)).ob(m,.02,2,True,g) for z,q,m in((.08,1.4,dmarm),(.22,1.22,smarm))];Netz().box((0,y0,.3+(H-.3)/2),(b*2,b*2,H-.3),None,(1,1,1),0,.92).ob(smarm,.02,2,True,g)
    for sx in(-1,1):
        for sy in(-1,1):Netz().box((sx*b*.98,y0+sy*b*.98,H*.5+.1),(.17,.17,H-.2),None,(1,1,1),0,.8).ob(dmarm,.02,2,True,g)
    k=[1,2,3][a]
    for i in range(k):zz=.3+(H-.4)*(i+.0)/k+(.55 if i==0 and k==1 else 0)*0;(lanz(g,T(q*b*.42,y0-b*.985+.02*i,zz+.12),.17,(H-.4)/k*.68,1,None,False) for q in(-1,1)).__class__;[lanz(g,T(q*b*.42,y0-b*.99+.02*i,zz+.1),.18,(H-.4)/k*.7,1 if i or a else 0,None,False) for q in(-1,1)] if i else 0
    tor6(g,T(0,y0-b*1.2,0),.34,[.62,.55,.6][a]);[leiste([(-q,y0-q),(q,y0-q),(q,y0+q),(-q,y0+q)],z,.05,.08,bgold,.008,g) for q,z in((b*.98,H*.5),(b*.95,H-.04))]
    # offene Glockenstube
    hb=[.62,.74,.82][a];q=b*.98;Netz().box((0,y0,H+.05),(q*2.3,q*2.3,.12)).ob(dmarm,.02,2,True,g);[drehk([(.075,0),(.06,.05),(.055,hb-.06),(.085,hb)],rmarm,12,.006,g,T(sx*q*.88,y0+sy*q*.88,H+.1)) for sx in(-1,1) for sy in(-1,1)];zb=H+.1+hb
    for M_,l in((T(0,y0-q*.9,0),q*1.76),(T(-q*.9,y0,0,0,0,-pi/2),q*1.76),(T(q*.9,y0,0,0,0,pi/2),q*1.76)):e=leer(M_,g);A=spb(l*.8,.42,9)[1:-1];z0=zb-.34;platte2d([(-l/2,zb+.02),(-l/2,z0)]+[(x,z0-.08+z) for x,z in A if z>.08]+[(l/2,z0),(l/2,zb+.02)],.1,smarm,.01,e);rohr([(x,-.06,z0-.08+z) for x,z in A if z>.08],.016,bgold,6,e,None,1)
    glocke(g,T(0,y0,H+.2),[.85,1.0,1.15][a]);kugel((0,y0+.2,H+.45),.1,kerze,g,n=10);Netz().box((0,y0,zb+.06),(q*2.4,q*2.4,.14)).ob(dmarm,.02,2,True,g);leiste([(-q*1.2,y0-q*1.2),(q*1.2,y0-q*1.2),(q*1.2,y0+q*1.2),(-q*1.2,y0+q*1.2)],zb+.1,.05,.07,bgold,.008,g);[fiale(g,sx*q*1.1,y0+sy*q*1.1,zb+.12,.5,.065) for sx in(-1,1) for sy in(-1,1)]
    # Pyramidendach, darauf das Horn
    hd=[.35,.42,.48][a];Netz().prisma(ngon(4,q*1.5,pi/4,0,y0),zb+.12,zb+.12+hd,.4,(1,1,1),None,(0,y0)).ob(dachr,.012,1,False,g);z=zb+.12+hd;s=[.82,.96,1.1][a];S(103);(mond6(g,0,y0+.75,z+.62*s,[0,.8,1.0][a],st) if a else sichel(g,T(0,y0+.5,z-.0),.62,mondf,.08,rand=True,of=.45));e,k_=horn6(g,T(0,y0,z-.02,0,0,-.75),s)
    if a:[torus(.72+.19*i,.022,goldh,e,k_@T(0,0,.72+.17*i),50,6) for i in range(a)]
    S(104);busch6(g,-1.15,-.9,.85,a>0,3+a)
    if a==0:glocke(g,T(1.1,-.95,.03,0,.25,0),.7);return
    [kandel(g,q_*.72,-1.3,.9) for q_ in(-1,1)];[strebe(g,q_*(b*2.1),y0-.1,0,[0,.95,1.3][a],.17,.17,.5) or bogen6(g,(q_*b*2.05,y0-.1,[0,.85,1.2][a]),(q_*b*1.02,y0-.1,[0,1.3,1.7][a]),.12,.09) for q_ in(-1,1)];busch6(g,1.2,-.85,.8,1,4)
    FL6(g,(((-1.15,-.2,H+1.0),.3,.3,1),((1.2,-.3,H+.75),.26,-.3,0),((-.95,-.5,H+.2),.22,.2,0),((1.05,-.4,H+1.5),.24,-.2,1))[:4 if a>1 else 2])
    if a>1:zaun6(g,1.65,-pi/2+.45,-pi/2+1.3);zaun6(g,1.65,-pi/2-.45,-pi/2-1.3)
def rolle6(par,M,s=1):# Filmrolle
    r=leer(M@T(s=s),par);drehk([(.8,-.1),(.86,-.07),(.86,.07),(.8,.1),(1e-4,.1)],eisen6,44,.015,r);[torus(.86,.045,bgold,r,T(0,0,q),50,6) for q in(.05,-.05)];torus(.74,.022,rotg,r,T(0,0,.11),50,6);[drehk([(.19,.09),(.19,.115),(1e-4,.115)],kerzl if i%2 else bunt,20,0,r,T(.46*cos(w),.46*sin(w),0)) or torus(.2,.032,bgold,r,T(.46*cos(w),.46*sin(w),.115),22,6) for i,w in enumerate(np.arange(pi/2,6.2+pi/2,2*pi/5))];kugel((0,0,.1),.12,rubin,r);return r
leinw=vflamm('#ffe2a0','#ff9a50','#a01828',1.15)
@geb
def kino(st):# Schattentheater, Wahrzeichen: Filmrolle
    S(111);g=teich(2.6,st);a=PH(st);b=[1.5,1.8,2.0][a];h=[1.25,1.5,1.7][a];y0=.95;S(112);Netz().box((0,y0,.13),(b+.5,.95,.26)).ob(dmarm,.025,2,True,g);Netz().box((0,y0+.18,.2+h/2),(b+.3,.5,h)).ob(smarm,.025,2,True,g);giebeld(g,0,y0+.18,h+.18,b+.3,.5,[.6,.72,.8][a]);yv=y0-.1;platte2d([(-(b+.3)/2,0),(0,[.54,.64,.72][a]),((b+.3)/2,0)],.12,smarm,.012,g,T(0,yv-.02,h+.16));P=spb(b,h*1.02,11)
    platte2d([(x,min(z,h*.98)) for x,z in P],.06,leinw,0,g,T(0,yv-.0,.24));yb=yv-.07;S(7)# Leinwand mit Schattenfiguren
    sc=lambda L,z0=.24:platte2d(L,.03,nachts,0,g,T(0,yb,z0));B=b*.5
    sc([(-B*.98,0),(-B*.98,h*.1),(-B*.6,h*.16),(-B*.2,h*.1),(B*.3,h*.14),(B*.98,h*.08),(B*.98,0)]);[sc([(x-w,h*.08),(x-w,hh*.72),(x,hh),(x+w,hh*.72),(x+w,h*.08)]) for x,w,hh in((-B*.58,.06,h*.5),(-B*.42,.09,h*.62),(-B*.26,.055,h*.44))]
    for k,x in((-1,B*.16),(1,B*.42)):e=leer(T(x,yb,.24+h*.12,0,0,0,h*.36),g);platte2d([(-.2,0),(-.07,.55),(-.1,.72),(.1,.72),(.07,.55),(.2,0)] if k<0 else [(-.11,0),(-.09,.75),(.09,.75),(.11,0)],.05,nachts,0,e);kugel((0,0,.86),.1,nachts,e,(1,.3,1),12);rohr([(-k*.06,0,.66),(-k*.2,0,.62),(-k*.3,0,.74)],.035,nachts,6,e)
    drehk([(h*.12,0),(1e-4,.01)],mondf,30,0,g,T(B*.05,yb+.02,.24+h*.74,pi/2,0,0));e=leer(T(B*.45,yb-.01,.24+h*.62),g);platte2d([(0,.05),(.1,.12),(.24,.1),(.17,.02),(.1,.03),(0,-.05),(-.1,.03),(-.17,.02),(-.24,.1),(-.1,.12)],.02,nachts,0,e)
    S(113)
    for k in(-1,1):# Samtvorhang, seitlich gerafft
        n=[6,7,7][a]
        for i in range(n):x0=k*(B*1.02-i*B*.5/n);x1=k*(B*1.04-i*B*.16/n);rohr([(x0,yb-.1-.03*(i%2),.2+h*.98-abs(i)*.0),(x0*.99,yb-.12-.04*(i%2),.2+h*.62),(x1,yb-.13-.03*(i%2),.2+h*.36),(x1*1.0+k*-.03*i,yb-.12-.04*(i%2),.24)],B*.5/n*.72,(dachr,rosed)[i%2],8,g)
        torus(.13,.03,bgold,g,T(k*B*.96,yb-.14,.2+h*.36,0,0,0,(1,.9,1.6)),18,6);strebe(g,k*(B+.2),yv-.12,0,h+.3,.17,.2,.5)
    N=9;[platte2d([(-.0,0),(b/N*.5,-.2),(b/N,0)],.05,dachr if i%2 else rosed,.01,g,T(-B+b*i/N,yb-.17,.2+h*.99)) for i in range(N)];rohr([(-B-.05,yb-.18,.2+h*1.0),(B+.05,yb-.18,.2+h*1.0)],.04,bgold,8,g,None,1);rohr([(-B,yb-.12,.27),(B,yb-.12,.27)],.03,bgold,7,g,None,1);kugeln([(-B+b*(i+.5)/10,yb-.16,.31) for i in range(10)],.032,kerze,g,8)
    z=h+.18+[.6,.72,.8][a];s=[.5,.62,.74][a];S(114);yR=y0-.05;(mond6(g,0,yR+.7,z+.75*s+.18,[0,.84,1.02][a],st) if a else sichel(g,T(0,yR+.4,z-.25),.62,mondf,.08,rand=True,of=.45));halter(g,0,yR,z+.12,.8*s,.3);rolle6(g,T(0,yR-.05,z+.8*s,pi/2,0,0),s)
    for j in range([1,2,2][a]):# Samtsessel
        for i,x in enumerate((-.84,-.28,.28,.84) if j%2==0 else(-.56,0,.56)):
            yy=-.35-.5*j;e=leer(T(x,yy,0,0,0,pi),g);Netz().box((0,-.0,.15),(.34,.3,.12)).ob(rosed,.04,2,True,e);platte2d([(x_*1.0,z_) for x_,z_ in spb(.36,.5)],.08,dachr,.03,e,T(0,-.17,.08));rohr([(x_,-.2,.08+z_) for x_,z_ in spb(.38,.52)],.016,bgold,6,e,None,1);[Netz().box((k*.19,0,.17),(.05,.3,.2)).ob(bgold,.012,1,True,e) for k in(-1,1)]
    if a==0:[busch6(g,q*1.35,-.7,.8,0,3) for q in(-1,1)];return
    [kandel(g,q*1.35,-.95,1.0) for q in(-1,1)];[busch6(g,q*1.5,-.35,.75,1,4) for q in(-1,1)]
    if a>1:[turm6(g,q*(B+.42),y0+.25,.26,1.75,1.1,fe=2,an=2,dm=dachs_) for q in(-1,1)];zaun6(g,1.84,-pi/2+.4,-pi/2+1.1);zaun6(g,1.84,-pi/2-.4,-pi/2-1.1);FL6(g,(((-1.35,-.2,3.6),.3,.3,1),((1.4,-.4,3.9),.26,-.3,0)))
@geb
def bauplatz(st):# leeres Becken, Marmorblöcke, erster Rosentrieb
    S(131);g=teich(2.45,1);S(132)
    for x,y,z,w,m in((-.75,.55,.2,.1,smarm),(-.3,.62,.2,-.05,smarm),(-.55,.55,.56,.2,rmarm),(.95,.65,.2,.3,smarm)):Netz().box((0,0,0),(.52,.42,.36),T(x,y,z,0,0,w)).ob(m,.03,2,True,g)
    [drehk([(.2,0),(.2,.3)],hmarm,18,.02,g,T(x,y,z,rx,0,.4)) for x,y,z,rx in((1.0,-.2,.2,pi/2),(1.28,.1,0,0),(1.28,.1,.32,0))]
    [strebe(g,k*.42,-.1,0,[.7,1.15][k>0],.17,.2,.001) if 0 else Netz().box((k*.5,-.15,.35+.2*(k>0)),(.2,.24,.7+.4*(k>0))).ob(dmarm,.02,2,True,g) for k in(-1,1)];rohr([(.5,-.15,1.1),(.45,-.15,1.4),(.25,-.15,1.62)],.09,dmarm,8,g);bogen_=[(x,-.28,z) for x,z in spb(.98,1.75,9)];rohr(bogen_,.014,bgold,6,g,None,1)
    ranke(g,[(-.5,-.3,0),(-.62,-.34,.35),(-.45,-.34,.7),(-.5,-.32,.98)],.03,0,2,.09,1.2);kandel(g,-1.25,-.65,.85);busch6(g,1.05,-.95,.8,0,3);sichel(g,T(0,-.15,.72),.24,mondf,.06,rand=True,of=.4);rohr([(0,-.15,0),(0,-.15,.76)],.03,bgold,8,g,None,1)
SK={('radio',5):.93,('radio',3):.97}
def rotlicht():# Gegenlicht vom Mond und warmes Licht von vorn links
    def sun(dv,e,c,w):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c);l.angle=w;o=bpy.data.objects.new('s',l);o.visible_glossy=False;bpy.context.scene.collection.objects.link(o);o.rotation_euler=(-V(dv)).to_track_quat('-Z','Y').to_euler()
    sun((-1.0,1.0,.32),2.6,'#ff3a40',.15);sun((-1.2,-.5,.5),.8,'#ffd0b0',.3);sun((.9,-.3,.6),.8,'#d8c8e0',.3)
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);g=teich(2.55,st);S(122);wk.kammer(g,PH(st),wk.pal(gross=.88,wand=smarm,wand2=dmarm,rahmen=bgold,rand=bgold,dach=dachr,fenster=panel,tuer=eiche6,holz=eiche6,stoff=rosed,licht=kerze,kugel=rubin,auge=rotg,ring=rotg,wf=porz,z0=0))
def setze(f,st,M=None):
    allein=M is None;sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st)
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
    if allein:rotlicht()
LICHTB=dict(sonne=2.7,himmel=.5,hc=('#5c5260','#a08e92'),rand=0,schein=.7,bel=.25)
if __name__=='__main__':haupt(G,setze,FL,'b','bfeuer.json',LICHTB,mat('#3a3440',0,.8,.4,5))
