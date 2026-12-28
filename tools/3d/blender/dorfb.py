# Blutmond: Umgebung. python dorfb.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import blut;from blut import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
blut.ahorn[:]=[mat(c,0,.65,.35,6,.4,k,.5,'#140104',.2) for c,k in(('#a00c1c','#f04848'),('#74081a','#d03048'),('#c42a1c','#ff7a50'))]# Umland: tieferes Rot
GR=dict(farbe='#4a2c3a',halm='#5c2334',blueten=('#e8283c','#ffb0a8','#8c1024'));wegh=marm('#6b4e56','#3c222c',.4,1.5,me=0,ro=.6,bump=.12,bs=5,kante=.35,kc='#a8868c',dreck=.7,dc='#16080e',var=.1,coat=.08);wegd=marm('#453039','#2c1720',.35,1.5,me=0,ro=.55,bump=.1,bs=5,kante=.35,kc='#7e6068',dreck=.7,dc='#0c0408',var=.1,coat=.1);wegr=marm('#5c2230','#35101a',.35,1.5,me=0,ro=.55,bump=.1,bs=5,kante=.35,kc='#96505a',dreck=.7,dc='#0c0306',var=.1,coat=.1);wegg=mat('#9a7440',.8,.45,.15,7,.5,'#d8b478',.6,'#1c0c04',.08)# Wege ruhig, nah am Boden (Rückmeldung 24.12.: helles Schachbrett stach heraus)
def pfad6(A,B,w,z=.0,haupt=False):# helle und dunkle Marmorplatten im Wechsel, Goldkante am Hauptweg
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,z+.002),(L,w*2.3,.02),T(m.x,m.y,0,0,0,rz)).ob(wegd,.0);N=[Netz(),Netz()];k=max(1,int(L/.62))
    for i in range(k):
        for j in(-1,1):p=A+d*((i+.5)*L/k)+s*(j*w/2);N[(i+(j>0))%2].box((0,0,z+.03),(L/k*.95,w*.95,.06+U(0,.012)),T(p.x,p.y,0,0,0,rz),grau(.12),.006)
    N[0].ob(wegh,.015);N[1].ob(wegr if haupt else wegd,.015);[rohr([A+s*(j*w*1.05)+V((0,0,z+.06)),B+s*(j*w*1.05)+V((0,0,z+.06))],.025,wegg,6,None,None,1) for j in(-1,1)] if haupt else 0
def wand(a,b,h=1.0):# Marmorsockel mit Schmiedezaun, Goldspitzen und Rosenranken
    A,B=V((*a,0)),V((*b,0));L=(B-A).length;d=(B-A)/L;rz=math.atan2(d.y,d.x);m=(A+B)/2;s=V((d.y,-d.x,0));hs=h*.42;Netz().box((0,0,hs/2),(L,.34,hs),T(m.x,m.y,0,0,0,rz)).ob(smarm,.03);Netz().box((0,0,hs),(L,.44,.09),T(m.x,m.y,0,0,0,rz)).ob(hmarm,.02);k=max(2,int(L/.17));N=Netz();K=[]
    for i in range(k):p=A.lerp(B,(i+.5)/k);N.box((p.x,p.y,hs+h*.33),(.035,.035,h*.66));K.append((p.x,p.y,hs+h*.68,.042))
    N.ob(eisen6,0,1);kugeln(K,.042,bgold,None,8);[rohr([A+V((0,0,hs+h*q)),B+V((0,0,hs+h*q))],.022,bgold,6,None,None,1) for q in(.14,.54)];n=max(1,int(L/2.4))
    for i in range(n):# Ranken nach außen
        u=(i+U(.2,.8))/n;R=[A.lerp(B,min(1,max(0,u+dx/L)))+s*.26+V((0,0,z)) for dx,z in((-.7,.0),(-.4,h*.5),(.0,h*.85),(.45,h*.7),(.8,h*.95))];rohr(R,.035,ast,6)
        for j in range(26):t=U(0,3.99);p=R[int(t)].lerp(R[int(t)+1],t%1)+s*.05;blattn(None,(p.x+U(-.1,.1),p.y+U(-.1,.1),p.z+U(-.1,.1)),.17)
        [rose(None,tuple(R[j]+s*.12),.13,1,None,.6,rz) for j in(1,2,3,4)]
def wacht(x,y,h=1.9,gross=False):turm6(None,x,y,.4 if not gross else .46,h,.95*h**.6,fe=max(1,int(h/.7)),an=2,dm=dachr if gross else dachs_)
def teich6(x,y,r,s=1,seed=0):# Spiegelteich im Umland
    n=36;L=[(x+r*(1+.16*sin(2*w+seed)+.08*sin(3*w+seed*2))*cos(w),y+r*s*(1+.16*sin(2*w+seed)+.08*sin(3*w+seed*2))*sin(w)) for w in np.arange(n)*2*pi/n];Netz().add([(p,q,.035) for p,q in L],[tuple(range(n))]).ob(teichm,0,0,False);K=Netz()
    for i,(p,q) in enumerate(L):K.box((0,0,0),(U(.16,.3),U(.14,.22),U(.08,.16)),T(p,q,.03,0,0,U(0,3)),grau(.2),.02)
    K.ob(wegd,.02,1);bluete(None,x,y,.045,8,r*.7);[rose(None,(x+r*.5*cos(w),y+r*s*.5*sin(w),.04),.17,1) for w in(U(0,3),U(3,6))]
def saeulenr(x,y,s,i):# überwucherte Säule
    e=leer(T(x,y,0,0,0,U(0,3),s));h=[1.5,.8,1.2][i%3];Netz().box((0,0,.08),(.5,.5,.16)).ob(dmarm,.02,2,True,e);drehk([(.2,.14),(.15,.24),(.13,h),(.2,h+.06),(.2,h+.12)],hmarm,14,.012,e);windung(e,0,0,.1,h*.9,.2,2,.028,1,3,.1);(kugel((0,0,h+.28),.17,bgold,e,n=16) if i%3!=1 else 0)
def umhang(*q):hier(kit,lambda:kit.fahne(*q),rohr=lambda *a_,**k_:None,kugel=lambda *a_,**k_:None)
def figur(i,par,geht=0):# 0 Fürstin, 1 Wächter, 2 Maskentänzer, 3 Fledermaus-Diener
    if i==3:# kleiner runder Diener mit Flügeln
        kugel((0,0,.62),.36,mat('#2c1c2c',0,.7,.25,9,.4,'#8a6a88',.6,'#08030a',.1,sheen=.4),par,(.95,.88,1.05),24);kugel((0,-.2,.5),.22,porz,par,(.9,.62,1.0),18);[(kugel((k*.12,-.3,.76),.075,porz,par,(1,.6,1.15),14),kugel((k*.115,-.35,.76),.036,nachts,par,(1,.5,1.2),10)) for k in(-1,1)]
        for k in(-1,1):
            Netz().prisma(ngon(4,.13,pi/4),0,.32,.12).ob(fledm,.02,2,True,par,T(k*.2,0,.9,0,k*.3,0));hoch=.35 if geht else .75;platte2d([(0,.0),(k*.16,.18+hoch*.35),(k*.36,.18+hoch*.55),(k*.48,-.0+hoch*.45),(k*.38,-.0+hoch*.2),(k*.3,-.14+hoch*.15),(k*.2,-.08),(k*.05,-.18)],.04,fledm,.012,par,T(k*.3,.04,.6));kugel((k*.13,-.04,.22),.1,fledm,par,(1,1.4,.6),10);platte2d([(0,0),(k*.12,.07),(k*.12,-.07)],.05,rosem,.012,par,T(0,-.37,.44));platte2d([(k*.03,.6),(k*.06,.51),(k*.085,.6)],.03,porz,0,par,T(0,-.335,.03))
        kugel((0,-.4,.44),.03,bgold,par,n=8);return
    if i==1:# Wächter in schwarzer Rüstung
        rm=mat('#2c2732',.6,.28,.1,6,.8,'#c0b4c0',.6,'#050306',.06,coat=.4);[rohr([(k*.11,0,.42),(k*.14,-.03 if geht else 0,.05)],.085,rm,8,par,None,1) or kugel((k*.14,-.07,.06),.095,rm,par,(1,1.5,.7),12) for k in(-1,1)];drehk([(.27,.36),(.21,.56),(.27,.82),(.12,.94)],rm,18,.012,par);torus(.225,.03,bgold,par,T(0,0,.56),24,6);umhang((0,.22,.92),.46,.78,dachr,par);[drehk([(.17,-.06),(.13,.06),(.02,.13)],rm,12,.01,par,T(k*.29,0,.85,0,k*.4,0)) or torus(.155,.018,bgold,par,T(k*.29,0,.83,0,k*.4,0),18,5) for k in(-1,1)]
        kugel((0,-.02,1.1),.19,rm,par,(1,1,1.1),20);Netz().box((0,-.195,1.1),(.24,.06,.05)).ob(rotg,.012,2,True,par);[rohr([(0,.02,1.28),(0,.1+.03*j,1.46-.02*j),(0,.26+.04*j,1.4-.07*j)],lambda t:.055*(1-t*.6),rosem,7,par) for j in range(3)];platte2d([(-.11,.2),(0,-.16),(.11,.2)],.05,dachr,.01,par,T(0,-.27,.66));rose(par,(0,-.3,.72),.055,1,None,pi/2)
        if geht:rohr([(.28,0,.8),(.38,-.1,.6),(.36,-.22,.62)],.055,rm,8,par);rohr([(-.28,0,.8),(-.36,.02,.6),(-.32,-.1,.46)],.055,rm,8,par);hellebarde(par,T(.36,-.24,.02),1.4)
        else:[rohr([(k*.28,0,.8),(k*.42,-.04,.95),(k*.44,-.06,1.16)],.055,rm,8,par) or kugel((k*.44,-.06,1.2),.075,rm,par,n=12) for k in(-1,1)]
        return
    haut=mat(['#f0d4c8','','#e8c4b0'][i],0,.5,.05,8,.2,'#ffffff',.3,'#5a2430',.04,sub=.12);kl=[dachr,0,dachs_][i];[kugel((k*.1,-.05,.05),.085,eisen6,par,(1,1.5,.7),12) for k in(-1,1)]
    drehk([(.42,.05),(.37,.2),(.26,.45),(.16,.64),(.19,.76),(.08,.84)] if i==0 else [(.25,.12),(.24,.4),(.2,.74),(.08,.82)],kl,26,.012,par);torus(.41 if i==0 else .245,.024,bgold,par,T(0,0,.08 if i==0 else .16),30,6);torus(.165 if i==0 else .225,.024,bgold,par,T(0,0,.63 if i==0 else .42),24,6);[kugeln([(0,-.24+.02*j,.5+.09*j,.022) for j in range(3)],.022,bgold,par,8)] if i==2 else rose(par,(0,-.19,.7),.06,1,None,pi/2)
    for k in(-1,1):
        L_=[(k*.18,0,.72),(k*.29,-.04*k,.57),(k*.28,-.13*k,.43)] if geht else [(k*.17,0,.72),(k*.33,-.04,.86),(k*.38,-.06,1.1)];rohr(L_,.055,kl,10,par);kugel((*L_[2][:2],L_[2][2]+(-.03 if geht else .06)),.062,haut,par,(1,1,1),12)
    kugel((0,-.02,1.0),.2,haut,par,(.96,.95,1.05),24)
    if i==0:# Krone, langes dunkles Haar, hoher Kragen
        ha=mat('#2a1420',.1,.4,.3,9,.5,'#a05a70',.5,'#050104',.1,coat=.4);kugel((0,.05,1.05),.215,ha,par,(1.02,.95,1.05),22);drehk([(.2,.55),(.24,.75),(.2,1.0)],ha,20,.01,par,T(0,.1,0,0,0,0,(1,.55,1)));kugel((0,-.055,.985),.182,haut,par,(.95,.9,1),22);[kugel((k*.07,-.21,1.0),.03,nachts,par,(1,.5,1.3),10) for k in(-1,1)];rohr([(-.04,-.212,.9),(0,-.222,.89),(.04,-.212,.9)],.014,rosem,6,par);[platte2d([(k*.05,0),(k*.3,.3),(k*.34,.05),(k*.18,-.08)],.03,dachr,.012,par,T(0,.1,.8)) for k in(-1,1)];torus(.15,.03,bgold,par,T(0,0,1.2),26,7);[Netz().prisma(ngon(4,.035),0,.16 if j%2 else .11,.1).ob(bgold,.004,1,False,par,T(.15*cos(w),.15*sin(w),1.2)) for j,w in enumerate(np.arange(0,6.2,pi/5))];kristall((0,-.16,1.2),.04,.13,rubin,par,(0,0,0),6,.45)
    else:# Dreispitz und weiße Maske
        kugel((0,-.075,1.0),.175,porz,par,(.95,.85,1.05),22);[kugel((k*.07,-.215,1.03),.036,nachts,par,(1.25,.4,.8),10) for k in(-1,1)];platte2d([(-.025,.0),(0,-.02),(.025,0),(0,.1)],.14,porz,.008,par,T(0,-.2,.95));rohr([(-.05,-.2,.89),(0,-.215,.875),(.05,-.2,.89)],.012,rosem,6,par);kugel((0,.02,1.15),.16,dachs_,par,(1,1,.7),18);v=[(.34*cos(w),.34*sin(w)) for w in(-pi/2,pi/6,5*pi/6)];[rohr([(*v[j],1.2),((v[j][0]+v[j-1][0])*.36,(v[j][1]+v[j-1][1])*.36,1.24),(*v[j-1],1.2)],.045,dachs_,8,par) for j in range(3)];[rohr([(.1+.02*j,.05,1.26),(.2+.05*j,.08,1.45),(.36+.05*j,.1,1.46-.06*j)],lambda t:.04*(1-t*.6),(rosem,dachr)[j%2],7,par) for j in range(3)];umhang((0,.2,.86),.44,.7,rosed,par)
def leeren():[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def warm():pass
if a in('leute','geher'):
    for i in range(4):
        if i:leeren()
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.76),1.85,160 if g_ else 300,160 if g_ else 300,32,aus=f'b{a}_{i}.png',richt=RI,trans=True,rand=1.4,schein=.6)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;g=leer();[Netz().prisma(ngon(72,q),z0,z1).ob(m,.02,2,True,g) for q,z0,z1,m in((r+.35,-.02,.05,hmarm),(r,.03,.07,dmarm))];torus(r,.045,bgold,g,T(0,0,.08),90,7);N=[Netz(),Netz()];k=.52
    for i in range(-11,12):
        for j in range(-11,12):
            x,y=k*i,k*j
            if math.hypot(x,y)<r-.32:N[(i+j)%2].box((x,y,.075),(k*.97,k*.97,.03),None,grau(.12))
    N[0].ob(wegh,.01);N[1].ob(wegd,.01);torus(2.4,.022,bgold,g,T(0,0,.095),70,6);bluete(None,0,0,.1,60,3.3)
    pfad6(P(0,-3.9),P(0,-24),.95,0,True);pfad6(P(-2.8,2.8),P(-7,7),.6);pfad6(P(2.8,2.8),P(7,7),.6);pfad6(P(0,3.9),P(0,9.6),.7)
    for nm,st,u,t in(('farm',3,-7.4,5.8),('schatz',3,7.2,6.0),('rathaus',5,0,12.6),('radio',3,-8.4,13.4),('bib',3,8.3,13.4),('halle',3,-11.0,-1.6),('brunnen',3,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[kandel(leer(T(*P(u,t),0,0,0,pi/4)),0,0,1.75) for u,t in((-3.95,1.7),(3.95,1.7),(-3.95,-2.6),(3.95,-2.6))]
    for k_ in(-1,1):figur(1,leer(T(*P(k_*4.5,-.3),0,0,0,pi/4-k_*.4,1.35)),1);saeulenr(*P(k_*3.4,4.9),1.5,0);teich6(*P(k_*5.8,-4.6),1.3,.8,k_+2)
    wand(P(-22,17.5),P(-1.9,17.5),1.7);wand(P(1.9,17.5),P(22,17.5),1.7);[wacht(*P(u,17.5),2.6,abs(u)<3) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18 or math.hypot(abs(u)-5.8,t+4.6)<2.4:continue
        if t>18.8 or (abs(u)>4.8 and t<-6.2-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.85**2 for p,q_ in B_):continue
            B_.append((u,t))
    [saeulenr(*P(u,t),U(1.2,1.6),i) if i%6==1 else ahornb(None,*P(u,t),U(1.7,2.3),i) for i,(u,t) in enumerate(B_)];wiese(17,4.2,halme=48000,**GR);rotlicht();szene((0,0,0),22,W,W,PR,aus='buehne_blut.png',richt=RI,**LICHTB)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4])
    S(210);B_=[]
    for _ in range(4000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y));fr=max(x,-y)>L
        if b<L+1.2 or min(abs(x),abs(y))<1.35 and b<L+7:continue
        if fr and b<L+2.4 and U(0,1)<.7:continue
        if any((x-p)**2+(y-q)**2<(1.9 if not fr else 2.4)**2 for p,q,_s in B_):continue
        B_.append((x,y,U(.85,1.3)))
        if len(B_)>190:break
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # der Wald weicht dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war
    for i,q in enumerate(B_):
        if not q:continue
        x,y,s=q
        f_=max(x,-y)>L
        if vorn and not f_:continue
        S(400+i)
        if i%6==2:saeulenr(x,y,s*1.15,i)
        elif i%9==4:teich6(x,y,U(.9,1.4),.9,i)
        elif i%5==3:busch6(None,x,y,s*1.7,1,6)
        else:ahornb(None,x,y,s*(1.25 if f_ else 1.55),i)
    if not vorn:# riesiger Mond hinter dem Dorf
        x,y=P(0,22.6);e=leer(T(x,y,2.0,0,0,pi/4));kugel((0,0,0),3.5,mondf,e,(1,.06,1),72);torus(3.72,.07,bgold,e,T(rx=pi/2),90,8)
    for (i,j) in((2,3),(3,3)):# Tanzplatz und Rosengarten
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_;e=leer(T(x,y,0,0,0,pi/4))
        if i==2:
            Netz().prisma(vpass(2.2),-.01,.07).ob(hmarm,.03,2,True,e);N=[Netz(),Netz()]
            for p in range(-6,7):
                for q in range(-6,7):
                    if math.hypot(p*.34,q*.34)<1.62:N[(p+q)%2].box((p*.34,q*.34,.075),(.33,.33,.03),None,grau(.1))
            N[0].ob(wegh,.01,1,True,e);N[1].ob(rmarm,.01,1,True,e);torus(1.75,.03,bgold,e,T(0,0,.09),60,6);[maskt6(e,dx,dy,r_,m,.8) for dx,dy,r_,m in((-.75,.25,.5,dachr),(-.35,.1,-2.3,dachs_),(.55,-.35,.9,rosed),(.95,-.2,-2.0,dachs_),(.3,.75,.2,dachr))];[kandel(e,k*1.95,-.0,1.15) for k in(-1,1)]
        else:
            for r_,n in((1.95,16),(1.15,9)):[busch6(e,r_*cos(w),r_*sin(w),.72,1,3) for w in np.arange(n)*2*pi/n if abs(math.remainder(w+pi/2,2*pi))>.3]
            Netz().prisma(ngon(20,.62),0,.12).ob(hmarm,.02,2,True,e);[drehk([(.05,.1),(.04,1.0)],bgold,8,0,e,T(.5*cos(w),.5*sin(w),0)) for w in np.arange(pi/4,6.2,pi/2)];dach8(e,1.0,.72,.5,dachr);sichel(e,T(0,0,1.5),.2,mondf,.05)
    S(320);x,y=-.5*D_,-1.5*D_;e=leer(T(x,y,0,0,0,pi/4));Netz().prisma(vpass(2.35),-.01,.12).ob(hmarm,.03,2,True,e);Netz().prisma(vpass(2.12),.1,.19).ob(smarm,.02,2,True,e);Q_=vpass(1.98);rohr([(p,q,.2) for p,q in Q_]+[(*Q_[0],.2)],.035,bgold,6,e,None,1);Netz().add([(p,q,.2) for p,q in Q_],[tuple(range(len(Q_)))]).ob(teichm,0,0,False,e);drehk([(.62,.206),(1e-4,.21)],mondf,44,0,e,T(.35,.2,0,0,0,0,(1,1.25,1)));[rose(e,(1.5*cos(w),1.5*sin(w),.2),.18,1) for w in(-2.4,-1.2,.2,2.5)];bluete(e,0,0,.21,16,1.5)
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.85 if fr else 1.15;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.05),(1.05,L))):A_,B2=(pt(p),pt(q));wand(*((A_,B2) if (s_>0)==(ax==0) or 0 else (B2,A_)),h) if 0 else wand(A_,B2,h)
        for t in((YB,) if ost else (-1.05,1.05)):wacht(*pt(t),1.1 if fr else 1.5,fr)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wand((L2,p),(L2,q),.85) for p,q in((-L,-1.05),(1.05,YB))];[wacht(L2,t,1.1,True) for t in(-1.05,1.05)]
    S(232);wand((L,-L),(L2,-L),.85);wacht(L2,-L,1.4,True)
    if not vorn:S(233);wand((L,YB),(L2,YB),1.15);wacht(L2,YB,1.9,True)
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        wacht(x,y,1.4 if max(x,-y)>L-.1 else 1.9,True)
    if not vorn:
        S(200);pfad6((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.4*D_ if k_==0 else 2.0*D_;pfad6((k_*D_,-e_),(k_*D_,e_),.42,.004,k_==0);pfad6((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        S(230);[bluete(None,U(-L,L),U(-L,L),.02,7,1.1) for _ in range(46)];wiese(30,.1,halme=22000,**GR)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();rotlicht();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'bdorf_{st}.png' if dorf else 'bgel_vorn.png' if vorn else 'bgel.png',richt=RI,trans=vorn,**LICHTB)
print('fertig',a)
