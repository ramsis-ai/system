# Umgebung der Ausbau-Animation: python buehne.py wild [Proben] [Breite]   → buehne_wild.png (22 x 22 Baueinheiten, Mitte = Standplatz am Boden)
# python buehne.py leute 0 0 → leute_0..3.png (Dorfbewohner, freigestellt)
import sys;import wild;from wild import *
import kit
a=sys.argv[1];PR=int(sys.argv[2] or 0) if len(sys.argv)>2 else 24;W=int(sys.argv[3] or 0) if len(sys.argv)>3 else 2200
q2=.70710678
def P(u,t):return ((u-t)*q2,(u+t)*q2) # u = Bildschirm rechts, t = Tiefe nach hinten
nadel=mat('#1f7048',0,.8,.4,6,0,None,.5,'#04180c',.2);nadel2=mat('#2f8a3e',0,.8,.4,6,0,None,.5,'#04180c',.2)
def tanne(x,y,s,m):
    stamm((x,y,0),(x,y,.6*s),.12*s,None,None,False)
    for l in range(4):q=1-l*.21;z=(.45+l*.52)*s;n_=11;v=[(0,0,z+1.1*s*q)]+[((.95*q if i%2 else .72*q)*s*cos(i*pi/n_),(.95*q if i%2 else .72*q)*s*sin(i*pi/n_),z-(.12*s if i%2 else 0)) for i in range(2*n_)];ton(Netz().add(v,[(0,1+i,1+(i+1)%(2*n_)) for i in range(2*n_)]).ob(m,0,1,False,None,T(x,y,0,0,0,l)),.75+.17*l)
def mensch(i,par,geht=0):# kleiner Dorfbewohner, Arme hoch
    fell=[rot,tuerk,ocker,leder][i];haut=mat(['#e0a878','#b87a4c','#f0c090','#8a5a38'][i],0,.6,.1,8,.2,'#ffe0c0',.3,'#4a2010',.05,sub=.15);haar=mat(['#3a2010','#1a1210','#b5601a','#241810'][i],0,.8,.4,12)
    for k in(-1,1):rohr([(k*.1,0,.32),(k*.12,-.02,.05)],.065,haut,10,par,None,1);kugel((k*.12,-.06,.04),.08,leder,par,(1,1.5,.7),12)
    drehk([(.24,.26),(.2,.5),(.17,.72),(.08,.8)],fell,18,.01,par);torus(.215,.03,seil,par,T(0,0,.46),20,6)
    for k in(-1,1):L_=[(k*.16,0,.7),(k*.27,-.03*k,.55),(k*.27,-.12*k,.38)] if geht else [(k*.16,0,.7),(k*.32,-.03,.86),(k*.36,-.05,1.12)];rohr(L_,.05,haut,10,par);kugel((L_[2][0],L_[2][1],L_[2][2]+(-.03 if geht else .04)),.065,haut,par,(1,1,1),12)
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);kugel((0,.05,1.05),.21,haar,par,(1.05,1,.95),20)
    for k in(-1,1):kugel((k*.075,-.2,1.0),.03,tief,par,(1,.6,1.3),10)
    kugel((0,-.2,.9),.045,rot,par,(1.2,.5,.8),10)
    if i%2:rohr([(0,.05,1.24),(.04,.05,1.4)],.035,knochen,8,par,None,1)
    else:torus(.2,.025,weissf,par,T(0,0,1.08,.1,0,0),24,6)
if a=='geher':
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        S(i);mensch(i,leer(T(rz=pi/4+.5)),1);szene((0,0,.72),1.75,160,160,32,aus=f'geher_{i}.png',richt=RI,trans=True,rand=1.2)
    sys.exit()
if a=='leute':
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        S(i);mensch(i,leer(T(rz=pi/4)));szene((0,0,.72),1.75,300,300,32,aus=f'leute_{i}.png',richt=RI,trans=True,rand=1.2)
    sys.exit()
# Standplatz: festgetretene Erde mit Steinkranz, Weg nach vorn und zu den Häusern
S(1);weg=mat('#b98d55',0,.95,.5,2,.1,None,.3,'#4a2c10',.2)
def fl(L,z=.012):Netz().add([(x,y,z) for x,y in L],[tuple(range(len(L)))]).ob(weg,0)
fl([(r*cos(i*2*pi/60),r*sin(i*2*pi/60)) for i in range(60) for r in[3.75+U(-.12,.12)]])
def pfad(A,B,w,z):
    A,B=V((*A,0)),V((*B,0));d=(B-A).normalized();s=V((-d.y,d.x,0));n=26;l=[A.lerp(B,i/n)-s*(w+U(-.08,.08)) for i in range(n+1)]+[A.lerp(B,1-i/n)+s*(w+U(-.08,.08)) for i in range(n+1)];fl([(p.x,p.y) for p in l],z)
pfad(P(0,0),P(0,-24),.95,.016);pfad(P(0,0),P(-9,7),.6,.019);pfad(P(0,0),P(9,7),.6,.022);pfad(P(0,0),P(0,22),.7,.025)
for i in range(46):
    w_=i*2*pi/46;x,y=(3.8*cos(w_),3.8*sin(w_));u,t=(x+y)*q2,(y-x)*q2
    if abs(u)<1.0 and t<0:continue
    kristallstein(x,y,U(.12,.24))
# Häuser im Hintergrund
for nm,st,u,t in(('halle',3,-6.6,4.6),('bib',4,6.4,5.2),('oper',3,0,10.4),('radio',3,-7.6,11.6),('dojo',3,7.8,12.2),('farm',2,-10.6,-2.2),('kino',3,10.8,-1.2)):setze(G[nm],st,T(*P(u,t),0))
kit._st.__init__();S(5)
for i in range(26):# Steine nochmals, weil setze() die Sammlung leert
    w_=i*2*pi/26+.1;x,y=(3.86*cos(w_),3.86*sin(w_));u,t=(x+y)*q2,(y-x)*q2
    if abs(u)<1.0 and t<0:continue
    kristallstein(x,y,U(.12,.26))
# Fackeln und Fahnenmasten am Platz
for u,t in((-3.9,1.7),(3.9,1.7),(-3.9,-2.6),(3.9,-2.6)):x,y=P(u,t);fackel((x,y,0),1.5,None,1.0);punktlicht((x,y,2.0),30,'#ff8a3a')
for k in(-1,1):x,y=P(k*3.0,4.4);e=leer(T(x,y,0,0,0,pi/4));stamm((0,0,0),(0,0,3.3),.09,e);fahne((.0,-.14,3.2),.8,1.5,rot if k<0 else tuerk,e);kugel((0,0,3.4),.14,gold,e)
# Palisade quer dahinter mit Tor
for i in range(-66,67):
    u=i*.31
    if abs(u)<1.25:continue
    x,y=P(u,16+abs(u)*.12);pfahl(x,y,1.5+U(-.1,.15),.165)
# Wald
S(210);B_=[]
for _ in range(9000):
    u,t=U(-15,15),U(-30,34)
    if abs(u)<1.9 and t<17:continue
    if t>16.8 and U(0,1)<.95 or (abs(u)>4.6 and t<-5.5-abs(u)*.1) or (abs(u)>12.5 and t<15) or (abs(u)>4 and -13<t<-8.0):
        if any((u-p)**2+((t-q)*.8)**2<1.5**2 for p,q in B_):continue
        B_.append((u,t))
print(len(B_),'Bäume')
for i,(u,t) in enumerate(B_):tanne(*P(u,t),U(1.0,1.55),nadel if i%3 else nadel2)
for u,t,s in((-4.7,-4.2,.8),(4.8,-4.4,.8),(-5.2,.4,.6),(5.2,.2,.65),(-3.6,7,.6),(3.7,7.4,.6)):busch(*P(u,t),s)
fels([(*P(5.6,-3.0),.9,.7),(*P(6.2,-2.5),.6,.45)]);fels([(*P(-5.7,-2.6),.8,.6)])
kit._st.ob(fels_,.02);wiese(17,3.9,halme=60000)
szene((0,0,0),22,W,W,PR,aus=f'buehne_{a}.png',richt=RI)
