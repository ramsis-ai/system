# Samurai-Welt: Umgebung. python dorfj.py leute | geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
# Das Gelände zeigt das Viertel vor dem Osttor (Felder (4,1) bis (4,3)), die drei Denkmal-Plätze bleiben frei.
import sys,math,bpy,numpy as np;import samurai;from samurai import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
ahorn=mat('#d8482a',0,.8,.4,5,.4,'#ffb070',.6,'#3a0a04',.2);laubj=mat('#4f9a36',0,.8,.4,5,.4,'#c8ee80',.6,'#0c2408',.2);pflj=mat('#cfc8b6',0,.85,.5,5,.35,'#f4eee0',.65,'#3a3426',.15);haar=mat('#1a1418',0,.6,.2,8,.2,'#5a5060',.4)
def baumj(x,y,s,i):# Kiefer, Laubbaum, Kirsche oder Ahorn
    k=[0,3,1,0,3,2,3,0][i%8]
    if k==0:rohr([(x,y,0),(x+.1*s,y,.5*s),(x-.04*s,y,1.0*s),(x+.06*s,y,1.5*s)],lambda t:.1*s*(1-t)+.04*s,dunkel,7);[ton(kugel((x+dx*s,y+dy*s,z*s),r*s,kiefer,None,(1.35,1.2,.42),9),U(.85,1.2)) for dx,dy,z,r in((.4,0,.75,.38),(-.34,.1,1.1,.38),(.36,-.1,1.42,.36),(0,.05,1.8,.42))];return
    rohr([(x,y,0),(x+.05*s,y,.5*s),(x,y,.95*s)],lambda t:.13*s*(1-t)+.05*s,dunkel,7);m=[0,bluete,ahorn,laubj][k]
    for dx,dy,z,r in((0,0,1.55,.62),(.42,.1,1.2,.45),(-.4,.16,1.25,.46),(.05,-.42,1.15,.46),(.1,.35,1.3,.45)):ton(kugel((x+dx*s,y+dy*s,z*s),r*s,m,None,(1,1,.88),9),U(.85,1.2)*(.9+.12*z))
def wegj(A,B,w,z=.0):# Kiesweg mit Trittplatten
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));n=Netz();k=max(1,int(L/.52));rz=math.atan2(d.y,d.x)
    for i in range(k):p=A+d*((i+.5)*L/k)+s*U(-.05,.05);n.box((0,0,z+.025),(L/k*.74,w*1.15,.05+U(0,.015)),T(p.x,p.y,0,0,0,rz+U(-.05,.05)),grau(.1),.012)
    n.ob(pflj,.02);f=Netz();c=[A-s*w,B-s*w,B+s*w,A+s*w];f.add([(p.x,p.y,z+.008) for p in c],[(0,1,2,3)]).ob(kies,0)
def wallj(a,b,h=1.0):# Steinsockel mit weißer Mauer und Ziegelkappe
    n=Netz();mauer(n,a,b,.0,h*.5,.34,.25,.5);mauer(n,b,a,.0,h*.5,.34,.25,.5);n.ob(bruch,.02);dobei(None,a,b,h*.5,h*.5,.3)
def turmj(x,y,h=1.7,gross=1.0):# Wehrturm auf Steinsockel
    tuermchen(None,x,y,0,gross,gross,.7*gross,.55*gross,False,1,h-.7*gross)
def torj(x,y,rz,s=1.3):holztor(leer(T(x,y,0,0,0,rz)),0,0,s)
def figurj(i,par,geht=0):# 0 Samurai, 1 Dame im Kimono, 2 Händler mit Strohhut, 3 Mönch
    haut=mat(['#f0c090','#f6d4b0','#e0a878','#c8905c'][i],0,.6,.1,8,.2,'#ffe0c0',.3,'#4a2010',.05,sub=.15);kl=[zinnober,bluete,indigo,ocker][i]
    for k in(-1,1):
        if i!=1:rohr([(k*.1,0,.34),(k*.12,-.02,.05)],.07,[schwarz,haut,weissb,ocker][i],10,par,None,1)
        kugel((k*.12,-.06,.04),.08,[schwarz,zinnober,dunkel,stroh_][i],par,(1,1.5,.7),12)
    if i==1:drehk([(.3,.03),(.27,.2),(.18,.5),(.17,.72),(.08,.8)],kl,22,.01,par);drehk([(.19,.44),(.2,.5),(.19,.6)],zinnober,20,.008,par);torus(.2,.02,gold,par,T(0,0,.52),20,6);[kugel((.22*cos(w),.22*sin(w),.14+.1*j),.035,weissb,par,(1,1,.5),8) for j,w in enumerate((-1.2,-1.9,-.6))]
    else:drehk([(.25,.28),(.21,.5),(.19,.72),(.08,.8)],kl,18,.01,par);torus(.22,.03,[gold,0,weissb,seil][i],par,T(0,0,.46),20,6)
    if i==0:platte2d([(-.15,.72),(.15,.72),(.14,.4),(-.14,.4)],.1,schwarz,.01,par,T(0,-.16,0));[Netz().box((0,-.215,q),(.26,.012,.022)).ob(gold,0,1,True,par) for q in(.46,.54,.62)];[Netz().box((k*.25,0,.71),(.15,.22,.05)).ob(schwarz,.012,1,True,par) for k in(-1,1)];[Netz().box((k*.25,0,.74),(.16,.23,.012)).ob(gold,0,1,True,par) for k in(-1,1)]
    if i==2:platte2d([(-.1,.7),(.1,.7),(.09,.4),(-.09,.4)],.1,weissb,.01,par,T(0,-.16,0))
    if i==3:torus(.2,.03,dunkel,par,T(0,-.03,.74,.35,0,0),22,6)
    for k in(-1,1):L_=[(k*.17,0,.7),(k*.28,-.03*k,.56),(k*.28,-.12*k,.4)] if geht else [(k*.17,0,.7),(k*.33,-.03,.86),(k*.37,-.05,1.1)];rohr(L_,.055,kl,10,par);kugel((L_[2][0],L_[2][1],L_[2][2]+(-.03 if geht else .06)),.066,haut,par,(1,1,1),12)
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);[kugel((k*.075,-.2,1.0),.03,tief,par,(1,.6,1.3),10) for k in(-1,1)];kugel((0,-.2,.9),.045,rot,par,(1.2,.5,.8),10)
    if i==0:# Helm mit goldenen Hörnern, Schwert
        drehk([(.225,1.02),(.235,1.12),(.17,1.26),(.02,1.33)],schwarz,24,.01,par);torus(.235,.022,gold,par,T(0,0,1.05),28,6);[rohr([(k*.05,-.2,1.14),(k*.17,-.21,1.26),(k*.2,-.2,1.46)],lambda t:.04*(1-t)+.008,gold,7,par) for k in(-1,1)];kugel((0,-.22,1.16),.04,gold,par,n=10)
        e=leer(T(.29,-.16,.36,1.0,.1,0,.55) if geht else T(.37,-.06,1.12,0,.15,0,.62),par);platte2d([(-.04,.14),(-.04,.84),(.01,.98),(.045,.84),(.04,.14)],.035,klinge,.006,e);drehk([(.1,.1),(.1,.14)],gold,10,.004,e);rohr([(0,0,-.1),(0,0,.1)],.035,schwarz,6,e,None,1)
    elif i==1:kugel((0,.05,1.02),.22,haar,par,(1.05,1,1),20);kugel((0,.08,1.26),.12,haar,par,n=14);[rohr([(-.2*k,.08,1.2),(.2*k,.08,1.34)],.012,gold,5,par,None,1) for k in(-1,1)];[kugel((.17+.03*j,-.08,1.12+.06*j),.04,bluete if j%2 else weissb,par,n=8) for j in range(3)]
    elif i==2:kugel((0,.03,1.03),.21,haar,par,(1.02,1,.95),16);drehk([(.4,1.08),(.22,1.2),(.02,1.3)],stroh_,24,.008,par);torus(.4,.014,seil,par,T(0,0,1.08),28,5)
    else:
        if not geht:rohr([(.37,-.05,.0),(.37,-.05,1.5)],.025,dunkel,6,par,None,1);[torus(.05,.012,gold,par,T(.37,-.05,1.42+.07*j,pi/2,0,0),10,4) for j in range(2)]
if a in('leute','geher'):
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        g_=a=='geher';S(i);figurj(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.72),1.75,160 if g_ else 300,160 if g_ else 300,32,aus=f'j{a}_{i}.png',richt=RI,trans=True,rand=1.2)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;Netz().prisma(ngon(60,r),-.02,.05).ob(kies,.02);[torus(q,.014,weissb,None,T(0,0,.052),90,4) for q in np.arange(.4,r-.2,.3)];q=Netz();z=int(2*pi*r/.5)
    for j in range(z):b=j*2*pi/z;q.box((0,0,.06),(.3,2*pi*r/z*.92,.16+U(0,.04)),T(r*cos(b),r*sin(b),0,0,0,b),grau(.12),.02)
    q.ob(bruch,.035);torus(r-.24,.03,gold,None,T(0,0,.08),110,8)
    wegj(P(0,-3.7),P(0,-24),.95);wegj(P(-2.7,2.7),P(-7,7),.6);wegj(P(2.7,2.7),P(7,7),.6);wegj(P(0,3.7),P(0,9.6),.7)
    for nm,st,u,t in(('dojo',3,-7.2,5.6),('bib',3,7.0,5.8),('rathaus',3,0,12.0),('radio',3,-8.2,13.2),('bank',3,8.2,13.2),('farm',3,-10.9,-1.6),('brunnen',3,10.9,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5)
    for u,t in((-3.95,1.7),(3.95,1.7),(-3.95,-2.6),(3.95,-2.6)):x,y=P(u,t);torlat(None,x,y,1.3)
    for k_ in(-1,1):x,y=P(k_*3.1,4.7);nobori(None,x,y,3.2,zinnober if k_<0 else weissb,pi/4);x,y=P(k_*4.7,-4.2);matsu(None,x,y,1.0);x,y=P(k_*5.3,.2);sakura(None,x,y,1.15)
    wallj(P(-22,17.5),P(-1.7,17.5),1.9);wallj(P(1.7,17.5),P(22,17.5),1.9);[turmj(*P(u,17.5),2.6,1.2) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18:continue
        if t>18.8 or (abs(u)>4.8 and t<-5.8-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.65**2 for p,q_ in B_):continue
            B_.append((u,t))
    [baumj(*P(u,t),U(1.0,1.4),i) for i,(u,t) in enumerate(B_)];print(len(B_),'Bäume');wiese(17,4.0,halme=52000,farbe='#7bb04a');szene((0,0,0),22,W,W,PR,aus='buehne_samurai.png',richt=RI)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=L+D_;YN=D_+.4;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4])
    innen=lambda x,y,m=0:(abs(x)<L+m and abs(y)<L+m) or (L-1<x<L2+m and -L-m<y<YN+m)
    vornb=lambda x,y:(x>L2 and y<YN+1.5) or -y>L
    S(210);B_=[]
    for _ in range(5000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y));fr=vornb(x,y)
        if innen(x,y,1.2):continue
        if min(abs(x),abs(y))<1.35 and b<L+7 and not(x>0 and abs(y)<1.35):continue
        if abs(y)<1.35 and L2<x<L2+7:continue
        if L<x<L+3.5 and y>YN:continue
        if (-8.6<x<-1.4 and L+1.6<y<L+7) or (3.2<x<8.6 and L+1.6<y<L+5.6):continue
        if fr and (b<L+2.4 or (x<L2+1.2+1.2 and y<YN)) and U(0,1)<.7:continue
        if any((x-p)**2+(y-q)**2<(1.6 if not fr else 2.3)**2 for p,q,_s,_f in B_):continue
        B_.append((x,y,U(.85,1.35),fr))
        if len(B_)>250:break
    [baumj(x,y,s*(.85 if fr else 1),i) for i,(x,y,s,fr) in enumerate(B_) if fr or not vorn]
    # Mauern: hinten hoch, vorn niedrig. Vorn sind die Südseite, die Ostseite des Viertels und das Reststück der alten Ostmauer
    S(220);H1,H0=1.15,.8;W_=[]
    W_.append(((-L,L),(-1.0,L),0,0));W_.append(((1.0,L),(L,L),0,0));W_.append(((-L,-L),(-L,-1.0),0,0));W_.append(((-L,1.0),(-L,L),0,0))
    W_.append(((L,YN),(L2,YN),0,0));W_.append(((L,YN),(L,L),1,0))
    W_.append(((-L,-L),(-1.0,-L),1,0));W_.append(((1.0,-L),(L2,-L),1,0));W_.append(((L2,-L),(L2,-1.0),1,0));W_.append(((L2,1.0),(L2,YN),1,0))
    for p,q,fr,_ in W_:
        if vorn and not fr:continue
        wallj(p,q,H0 if fr else H1)
    for x,y,rz,fr in((0,L,0,0),(-L,0,pi/2,0),(0,-L,0,1),(L2,0,pi/2,1)):
        if vorn and not fr:continue
        torj(x,y,rz,1.25);[turmj(x+(0 if rz else k*1.45),y+(k*1.45 if rz else 0),1.25 if fr else 1.6,.8) for k in(-1,1)]
    for x,y,fr,gr in((-L,L,0,1.2),(L,L,1,1.1),(-L,-L,1,1.1),(L2,-L,1,1.1),(L2,YN,1,1.0),(L,YN,0,.9)):
        if vorn and not fr:continue
        turmj(x,y,1.5 if fr else 2.2,gr)
    if not vorn:
        S(200)
        for k_ in(-1,0,1):
            e_=3.4*D_ if k_==0 else 2.0*D_;wegj((k_*D_,-e_),(k_*D_,e_),.42,.003);wegj((-e_,k_*D_),(e_+(D_ if k_==0 else D_ if k_<0 else 0),k_*D_),.42,.0)
        wegj((2*D_,-2.0*D_),(2*D_,D_),.42,.003)
        # Reisfelder und Bambus vor der Nordmauer
        S(230);[reisfeld(None,x,y,2.6,1.8) for x,y in((-6.5,L+3.2),(-3.4,L+3.2),(-6.5,L+5.4),(-3.4,L+5.4))];[bambus(None,x,y,U(1.6,2.2),5,.3) for x,y in((4.2,L+2.6),(5.4,L+3.4),(6.6,L+2.8),(7.6,L+3.8),(5.0,L+4.6))]
        wiese(30,.1,halme=26000,farbe='#7bb04a')
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1),akad=(4,1),wunder=(4,2)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__()
    szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'jdorf_{st}.png' if dorf else 'jgel_vorn.png' if vorn else 'jgel.png',richt=RI,trans=vorn)
print('fertig',a)
