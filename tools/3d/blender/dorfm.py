# Maschinenzeit: Umgebung. python dorfm.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import maschine;from maschine import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
laub=mat('#7a8f2e',0,.8,.4,5,.4,'#dff080',.6,'#1c2408',.2);laub2=mat('#c98a2a',0,.8,.4,5,.4,'#ffe08a',.6,'#3a1c02',.2);laub3=mat('#b5562a',0,.8,.4,5,.4,'#ffb070',.6,'#300c02',.2);platte=mat('#8d8a86',0,.8,.45,4,.4,'#ccc8c0',.65,'#1c1a18',.13)
def baum(x,y,s,i):# herbstliche Alleebäume
    rohr([(x,y,0),(x+.05*s,y,.5*s),(x,y,.95*s)],lambda t:.13*s*(1-t)+.05*s,roh,7);m=(laub,laub2,laub,laub3)[i%4]
    for dx,dy,z,r in((0,0,1.55,.62),(.42,.1,1.2,.45),(-.4,.16,1.25,.46),(.05,-.42,1.15,.46),(.1,.35,1.3,.45)):ton(kugel((x+dx*s,y+dy*s,z*s),r*s,m,None,(1,1,.88),9),U(.85,1.2)*(.9+.12*z))
def weg(A,B,w,z=.0,gleis=False):# Betonplatten, auf Wunsch mit Gleis
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));n=Netz();k=max(1,int(L/.62));rz=math.atan2(d.y,d.x)
    for i in range(k):
        for j in(-1,1):p=A+d*((i+.5)*L/k)+s*(j*w/2);n.box((0,0,z+.02),(L/k*.95,w*.95,.05+U(0,.012)),T(p.x,p.y,0,0,0,rz),grau(.1))
    n.ob(platte,.015);c=[A-s*w,B-s*w,B+s*w,A+s*w];Netz().add([(p.x,p.y,z+.008) for p in c],[(0,1,2,3)]).ob(moer,0)
    if gleis:
        m=int(L/.3);n=Netz();[n.box((0,0,z+.065),(.1,w*1.0,.03),T(*(A+d*((i+.5)*L/m)).xy,0,0,0,rz)) for i in range(m)];n.ob(holzr,.005);[rohr([A+s*(q*w*.36)+V((0,0,z+.1)),B+s*(q*w*.36)+V((0,0,z+.1))],.022,stahl,6,None,None,1) for q in(-1,1)]
def wand(a,b,h=1.0):# Backsteinmauer mit Eisenzaun und Pfeilern
    n=Netz();h0=h*.5;mauer(n,a,b,0,h0,.24,.14,.3,.012,.16,.004);mauer(n,b,a,0,h0,.24,.14,.3,.012,.16,.004);n.ob(ziegel,.01);A,B=V((*a,0)),V((*b,0));L=(B-A).length;rz=math.atan2((B-A).y,(B-A).x);m=(A+B)/2;Netz().box((0,0,h0+.03),(L,.34,.08),T(m.x,m.y,0,0,0,rz)).ob(beton,.015);k=max(1,int(L/1.4))
    for i in range(k+1):p=A.lerp(B,i/k);Netz().box((0,0,h*.52),(.32,.32,h*1.04),T(p.x,p.y,0,0,0,rz)).ob(ziegel,.02);Netz().box((0,0,h*1.07),(.4,.4,.08),T(p.x,p.y,0,0,0,rz)).ob(beton,.02);kugel((p.x,p.y,h*1.17),.1,messing,None,(1,1,1),12)
    [rohr([(*A.xy,z),(*B.xy,z)],.022,eisen,6,None,None,1) for z in(h*.62,h*.92)];n=Netz();q=int(L/.16)
    for i in range(q):p=A.lerp(B,(i+.5)/q);n.box((p.x,p.y,h*.78),(.025,.025,h*.42))
    n.ob(eisen,0)
def wacht(x,y,h=1.9,fahn=None,m=None):# Wachturm mit Kuppel und Lampe
    drehk([(.42,0),(.36,h)],ziegel,22,.01,None,T(x,y,0));[drehk([(q,z),(q+.05,z+.04),(q,z+.1)],messing,24,0,None,T(x,y,0)) for q,z in((.41,.25),(.365,h*.75))];Netz().prisma(ngon(16,.48,0,x,y),h,h+.12).ob(beton,.02);kugel((x,y,h+.32),.24,licht,None,(1,1,1),18);[rohr([(x+.36*cos(b),y+.36*sin(b),h+.1),(x+.36*cos(b),y+.36*sin(b),h+.55)],.03,eisen,6,None,None,1) for b in np.arange(0,6.2,pi/3)];kuppel(None,x,y,h+.55,.44,m or patina,.8);rohr([(x,y,h+.85),(x,y,h+1.45)],.025,messing,6,None,None,1)
    if fahn:e=leer(T(x,y,h+1.43,0,0,pi/4));wimpel(e,(0,0,0),.5,.3,fahn)
def figur(i,par,geht=0):# 0 Ingenieur, 1 Pilotin, 2 Kesselwart, 3 Blechroboter
    haut=mat(['#f0c090','#b87a4c','#e0a878','#8a5a38'][i],0,.6,.1,8,.2,'#ffe0c0',.3,'#4a2010',.05,sub=.15) if i<3 else messing;kl=[blau_,leder,eiche,kupfer][i]
    for k in(-1,1):rohr([(k*.1,0,.34),(k*.12,-.02,.05)],.07,[eiche,creme,eisen,eisen][i],10,par,None,1);kugel((k*.12,-.06,.04),.085,[eisen,eiche,eisen,messing][i],par,(1,1.5,.7),12)
    if i==3:Netz().box((0,0,.55),(.42,.32,.46)).ob(kl,.05,3,True,par);rundf(par,T(0,-.17,.56),.1,glut_);[kugel((x,-.165,z),.018,messing,par,n=8) for x in(-.17,.17) for z in(.38,.72)]
    else:drehk([(.25,.28),(.21,.5),(.19,.72),(.08,.8)],kl,18,.01,par);torus(.22,.03,messing if i!=2 else eisen,par,T(0,0,.46),20,6)
    if i==0:[Netz().box((x,-.19,.62),(.05,.03,.26)).ob(messing,.005,1,True,par) for x in(-.08,.08)]
    if i==2:platte2d([(-.13,.7),(.13,.7),(.15,.32),(-.15,.32)],.06,leder,.01,par,T(0,-.2,0))
    for k in(-1,1):
        L_=[(k*.2,0,.7),(k*.29,-.03*k,.56),(k*.29,-.12*k,.4)] if geht else [(k*.18,0,.7),(k*.33,-.03,.86),(k*.37,-.05,1.1)];rohr(L_,.055,kl if i!=3 else eisen,10,par);kugel((L_[2][0],L_[2][1],L_[2][2]+(-.03 if geht else .06)),.068,haut,par,(1,1,1),12)
    if i==3:Netz().box((0,-.02,1.0),(.36,.32,.3)).ob(messing,.05,3,True,par);[kugel((k*.085,-.18,1.02),.055,blau,par,(1,.5,1),12) for k in(-1,1)];Netz().box((0,-.185,.91),(.16,.02,.03)).ob(tief,0,1,True,par);rohr([(0,0,1.15),(0,0,1.32)],.018,eisen,6,par,None,1);kugel((0,0,1.35),.045,rot,par,n=10);rad(par,T(0,.24,.58,pi/2,0,0),.17,.05,messing,8,3);return
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);[kugel((k*.075,-.2,1.0),.03,tief,par,(1,.6,1.3),10) for k in(-1,1)];kugel((0,-.2,.9),.045,rot,par,(1.2,.5,.8),10);haar=mat(['#3a2010','#7a2a14','#8a8580'][i],0,.8,.4,12)
    if i==0:drehk([(.3,1.12),(.3,1.15),(.2,1.16)],eisen,24,.005,par);drehk([(.19,1.15),(.2,1.48),(1e-4,1.5)],eisen,24,.01,par);torus(.2,.022,rot,par,T(0,0,1.19),26,6);rad(par,T(.14,-.15,1.26,pi/2,0,.75),.08,.03,messing,8,3)
    if i==1:kugel((0,.03,1.04),.225,leder,par,(1.03,1,.95),22);[torus(.065,.022,messing,par,T(k*.085,-.19,1.13,pi/2-.25,0,0),18,6) or kugel((k*.085,-.185,1.13),.055,blauf,par,(1,.4,1),12) for k in(-1,1)];rohr([(-.1,.12,.8),(.06,.2,.76),(.24,.22,.55)],.06,rot,8,par)
    if i==2:drehk([(.21,1.06),(.2,1.18),(.12,1.24),(1e-4,1.25)],eisen,20,.01,par);Netz().box((0,-.2,1.09),(.26,.16,.03)).ob(eisen,.01,1,True,par);kugel((0,-.2,.93),.07,haar,par,(1.9,.7,.7),12)
if a in('leute','geher'):
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.72),1.75,160 if g_ else 300,160 if g_ else 300,32,aus=f'm{a}_{i}.png',richt=RI,trans=True,rand=1.2)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;Netz().prisma(ngon(60,r),-.02,.015).ob(moer,0);k=Netz();m=7
    for i in range(-m,m+1):
        for j in range(-m,m+1):
            u,t=i*.66,j*.66;x,y=P(u,t)
            if math.hypot(abs(u)+.33,abs(t)+.33)<r-.1:k.box((0,0,.0),(.62,.62,.09),T(x,y,0,0,0,pi/4),grau(.12))
    k.ob(platte,.02);[torus(q,w_,m_,None,T(0,0,z),110,8) for q,w_,m_,z in((r-.02,.13,eisen,.04),(r-.24,.035,messing,.06),(2.95,.02,messing,.05))];kugeln([((r-.02)*cos(b),(r-.02)*sin(b),.17,.05) for b in np.arange(0,6.28,.16)],.05,messing)
    weg(P(0,-3.7),P(0,-24),.95,0,True);weg(P(-2.7,2.7),P(-7,7),.6);weg(P(2.7,2.7),P(7,7),.6);weg(P(0,3.7),P(0,9.6),.7)
    for nm,st,u,t in(('farm',4,-7.3,5.6),('schatz',4,7.1,5.8),('rathaus',4,0,12.0),('radio',3,-8.3,13.2),('bib',4,8.2,13.2),('halle',3,-11.0,-1.6),('brunnen',4,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[lampe(*P(u,t),1.55) for u,t in((-3.95,1.7),(3.95,1.7),(-3.95,-2.6),(3.95,-2.6))]
    for k_ in(-1,1):x,y=P(k_*3.1,4.7);stand(None,x,y,3.4,rot if k_<0 else gruenm,pi/4,.8,1.5);e=leer(T(*P(k_*5.0,-3.9),0,0,0,pi/4));rad(e,T(0,0,.62,pi/2,0,0),.62,.16,(messing,kupfer)[k_>0],14);rad(e,T(k_*-.95,-.1,.36,pi/2,0,.2),.36,.14,(kupfer,messing)[k_>0],10);tesla(leer(T(rz=0)),*P(k_*5.2,.2),1.7)
    wand(P(-22,17.5),P(-1.9,17.5),1.7);wand(P(1.9,17.5),P(22,17.5),1.7);[wacht(*P(u,17.5),2.6,rot if abs(u)<3 else None) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18:continue
        if t>18.8 or (abs(u)>4.8 and t<-6.2-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.75**2 for p,q_ in B_):continue
            B_.append((u,t))
    [baum(*P(u,t),U(1.0,1.4),i) for i,(u,t) in enumerate(B_)];wiese(17,4.0,halme=48000,farbe='#7f9a48');szene((0,0,0),22,W,W,PR,aus='buehne_maschine.png',richt=RI)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4])
    S(210);B_=[]
    for _ in range(4000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y));fr=max(x,-y)>L
        if b<L+1.2 or min(abs(x),abs(y))<1.35 and b<L+7:continue
        if fr and b<L+2.4 and U(0,1)<.7:continue
        if any((x-p)**2+(y-q)**2<(1.8 if not fr else 2.4)**2 for p,q,_s in B_):continue
        B_.append((x,y,U(.85,1.3)))
        if len(B_)>200:break
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # der Wald weicht dem neuen Viertel vor dem Osttor (v110), die übrigen Bäume bleiben, wie sie waren
    for i,q in enumerate(B_):
        if not q:continue
        x,y,s=q
        if vorn and not max(x,-y)>L:continue
        if i%23==7 and not max(x,-y)>L:schlot(None,x,y,0,2.6,.22)# einzelne Schlote im Umland
        else:baum(x,y,s*(.85 if max(x,-y)>L else 1),i)
    for (i,j) in((2,3),(3,3)):# Lagerplatz mit Zahnrädern und Kesseln, kleiner Park
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_
        if i==2:
            e=leer(T(x,y,0,0,0,pi/4));Netz().prisma(ngon(8,2.0,pi/8),-.01,.05).ob(platte,.02,2,True,e);kessel(e,-.7,.7,.45,.38,1.3);kessel(e,.75,.75,.45,.38,1.0,.2);rad(e,T(-.9,-.6,.55,pi/2-.2,0,0),.55,.16,kupfer);rad(e,T(.1,-.75,.4,pi/2-.2,0,0),.4,.14,messing);[Netz().box((1.0+U(-.3,.3),-.7+U(-.3,.3),.14+.13*(q//4)),(.5,.24,.12),T(0,0,0)).ob(ziegel,.01,1,True,e) for q in range(8)];tesla(e,1.5,-.0,1.2)
        else:[baum(x+dx,y+dy,U(.7,.95),k_+i) for k_,(dx,dy) in enumerate(((-1.5,1.4),(.2,1.5),(1.5,.9),(-1.2,-.4)))];lampe(x+.4,y-.5,1.2);[Netz().box((x+q,y-1.2,.3),(.7,.3,.06)).ob(holzr,.02) for q in(-.6,.6)]
    S(320);x,y=-.5*D_,-1.5*D_;drehk([(2.15,0),(2.15,.38),(1.98,.42),(1.95,.2)],kupfer,56,.01,None,T(x,y));torus(2.15,.05,messing,None,T(x,y,.36),64,8);drehk([(1e-4,.24),(1.97,.24)],wasser,48,0,None,T(x,y));kugeln([(x+2.17*cos(b),y+2.17*sin(b),.18,.05) for b in np.arange(0,6.28,.2)],.05,messing);rohrl(None,[(x-2.6,y+.3,.1),(x-2.6,y+.3,.9),(x-1.5,y+.2,.9),(x-1.3,y+.2,.35)],.1);man(None,x-2.6,y+.05,1.1,.22);rohr([(x-1.3,y+.2,.8),(x-1.2,y+.15,.3)],.06,wasser2,8)
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.85 if fr else 1.15;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.05),(1.05,L))):wand(pt(p),pt(q),h)
        for t in((YB,) if ost else (-1.05,1.05)):wacht(*pt(t),1.35 if fr else 1.7,rot if fr else None)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wand((L2,p),(L2,q),.85) for p,q in((-L,-1.05),(1.05,YB))];[wacht(L2,t,1.35,rot) for t in(-1.05,1.05)]
    S(232);wand((L,-L),(L2,-L),.85);wacht(L2,-L,1.6,rot,kupfer)
    if not vorn:S(233);wand((L,YB),(L2,YB),1.15);wacht(L2,YB,2.2,rot,kupfer)
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        wacht(x,y,1.6 if max(x,-y)>L-.1 else 2.2,rot,kupfer)
    if not vorn:
        S(200);weg((2*D_,-2*D_),(2*D_,1.0*D_),.42,.003) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.4*D_ if k_==0 else 2.0*D_;weg((k_*D_,-e_),(k_*D_,e_),.42,.003);weg((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        wiese(30,.1,halme=22000,farbe='#7f9a48')
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'mdorf_{st}.png' if dorf else 'mgel_vorn.png' if vorn else 'mgel.png',richt=RI,trans=vorn)
print('fertig',a)
