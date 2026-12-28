# Geisterheer: Umgebung. python dorfg.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import geister;from geister import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
GR=dict(farbe='#5a6663',halm='#56705f',blueten=('#7dffc0','#c8ffe4','#4a5a54'));platte7=mat('#8b9693',0,.8,.5,5,.45,'#d4deda',.75,'#0c1212',.2);weg7=mat('#454f4e',0,.95,.6,3,.2,'#80908c',.5,'#0a0e0e',.22);see7=mat('#0f4a3a',.1,.05,.3,2.4,0,None,0,var=.15,coat=1,emi='#2affa0',es=.3)
def koerper7(par,geht,m=gkoerper):# Rumpf, Helm mit Kamm, dunkle Augen; schwebt, unten läuft er aus
    b=.05 if geht else 0;O=[drehk([(.03,.0),(.13,.05),(.25,.2),(.26,.38),(.2,.58),(.25,.82),(.11,.95)],m,22,0,par,T(0,b,0,.12 if geht else 0,0,0)),kugel((0,-.02,1.07),.17,m,par,(1,1,1.1),20),drehk([(.225,1.05),(.215,1.16),(.14,1.31),(.02,1.42)],ghelm,20,0,par),torus(.222,.018,glh,par,T(0,0,1.06),26,5)]
    O+=[kugel((0,-.075,.99),.15,nachts,par,(1.05,.85,.95),18)]+[kugel((k*.068,-.2,1.0),.036,gl,par,(1.3,.5,.75),12) for k in(-1,1)]+[platte2d([(-.018,.9),(-.03,1.1),(.03,1.1),(.018,.9)],.05,ghelm,0,par,T(0,-.215,.0))]+[rohr([(0,.16,1.24),(0,.08,1.52),(0,-.06,1.55)],lambda t:.05*(1-t*.4),m,7,par)]+[drehk([(.18,-.05),(.13,.07),(.02,.13)],ghelm,14,0,par,T(k*.28,0,.85,0,k*.4,0)) for k in(-1,1)]+[torus(.225,.018,glh,par,T(0,b*.6,.5),24,5)]
    [nur(o) for o in O]
def arm7(par,L,m=gkoerper):nur(rohr(L,.06,m,9,par));nur(kugel(L[-1],.075,ghelm,par,n=12))
def pferd7(par,geht):# Geisterpferd mit Flammenmähne
    m=gkoerper;O=[kugel((0,.12,.66),.3,m,par,(.78,1.35,.85),24),kugel((0,-.22,.74),.23,m,par,(.85,1.0,1.1),20),rohr([(0,-.26,.78),(0,-.42,1.02),(0,-.47,1.22)],lambda t:.17-.05*t,m,12,par),kugel((0,-.53,1.26),.14,m,par,(.85,1.15,1.0),16),rohr([(0,-.56,1.24),(0,-.76,1.08)],lambda t:.115-.03*t,m,10,par),kugel((0,-.77,1.08),.088,ghelm,par,n=12)]
    O+=[Netz().prisma(ngon(4,.05),0,.16,.1).ob(ghelm,0,1,False,par,T(k*.07,-.48,1.36)) for k in(-1,1)]+[kugel((k*.1,-.6,1.3),.035,nachts,par,(.6,1,1.2),10) for k in(-1,1)]
    for i,(x,y) in enumerate(((-.14,-.25),(.14,-.25),(-.14,.42),(.14,.42))):d=(.16 if i in(0,3) else -.16) if geht else (-.22 if i==1 else 0);hoch=.12 if not geht and i==1 else 0;O+=[rohr([(x,y,.55),(x,y-d*.5,.3+hoch),(x,y-d*(1 if geht else .2),.05+hoch)],lambda t:.085-.035*t,m,8,par),kugel((x,y-d*(1 if geht else .2),.05+hoch),.065,glh,par,(1,1.1,.7),10)]
    for i in range(6):z=1.42-.12*i;y=-.42+.07*i;O.append(rohr([(0,y,z),(.03*(-1)**i,y+.14,z+.1),(.05*(-1)**i,y+.27,z+.03)],lambda t:.06*(1-t)+.006,glh if i%2 else ghelm,7,par))
    O+=[rohr([(0,.5,.8),(.05,.72,.82),(-.04,.86,.6),(.05,.95,.4)],lambda t:.07*(1-t)+.012,glh,8,par),nur(torus(.245,.02,glh,par,T(0,.1,.68,pi/2,0,0,(.95,1.0,1)),26,5)),platte2d([(-.13,1.3),(0,1.42),(.13,1.3),(.07,1.12),(-.07,1.12)],.04,ghelm,0,par,T(0,-.66,.02,-.5,0,0))]
    [nur(o) for o in O]
def figur(i,par,geht=0):# 0 Wache, 1 Bannerträger, 2 Trommler, 3 Geisterpferd
    if i==3:pferd7(par,geht);return
    koerper7(par,geht);hoch=0 if geht else .34;speer=lambda x,y,z0,l,rx=0:(nur(rohr([(x,y,z0),(x,y+rx,z0+l)],.02,glh,6,par,None,1)),nur(platte2d([(-.055,0),(0,.28),(.055,0),(0,-.06)],.025,glh,0,par,T(x,y+rx,z0+l-.02))))
    if i==0:
        arm7(par,[(.28,0,.82),(.42,-.08,.7+hoch*.6),(.4,-.2,.72+hoch)]);speer(.4,-.21,.02+hoch*.8,1.5);arm7(par,[(-.28,0,.82),(-.38,-.12,.66),(-.28,-.26,.6)])
        nur(drehk([(.24,-.02),(.24,.02),(.1,.05),(1e-4,.075)],ghelm,26,0,par,T(-.26,-.3,.62,pi/2,0,.15)));nur(torus(.24,.02,glh,par,T(-.26,-.31,.62,pi/2,0,.15),28,5));nur(platte2d([(-.015,-.15),(-.015,.15),(.015,.15),(.015,-.15)],.02,glh,0,par,T(-.27,-.37,.62)))
    elif i==1:
        arm7(par,[(.28,0,.82),(.38,-.1,.8+hoch*.5),(.3,-.2,.92+hoch*.6)]);arm7(par,[(-.28,0,.82),(-.12,-.22,.64),(.2,-.24,.66)]);nur(rohr([(.3,-.22,.0),(.3,-.22,1.95)],.022,glh,6,par,None,1));nur(kugel((.3,-.22,1.98),.05,glh,par,n=8));gfahne(par,.31,-.22,1.86,.5,.66,ghelm);nur(platte2d([(-.1,.12),(0,-.02),(.1,.12),(.07,.2),(-.07,.2)],.03,glh,0,par,T(.56,-.27,1.44)))
    else:
        nur(drehk([(.2,-.15),(.235,0),(.2,.15)],gkoerper,24,0,par,T(0,-.34,.52,.35,0,0)));[nur(torus(.205,.02,glh,par,T(0,-.34,.52,.35,0,0)@T(0,0,z),26,5)) for z in(-.14,.14)]
        for k in(-1,1):
            z=(.86 if k>0 else .68) if geht else 1.12;y=-.3 if geht else -.12;arm7(par,[(k*.27,0,.82),(k*.38,-.12,.72+hoch*.3),(k*.3,y,z)]);nur(rohr([(k*.3,y,z),(k*.12,y-.12,z-.1+hoch*.7)],.016,glh,6,par,None,1));nur(kugel((k*.12,y-.12,z-.1+hoch*.7),.035,glh,par,n=8))
def leeren():[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def heer(L):# viele Krieger als Kopien eines Netzes: (x,y,s,rz,art)
    V_={}
    for art in sorted({q[4] for q in L}):
        vor=set(bpy.data.objects);e=soldat(None,0,0,1,0,art);bpy.context.view_layer.update();V_[art]=[(o.data,o.matrix_world.copy()) for o in set(bpy.data.objects)-vor if o.type=='MESH'];[bpy.data.objects.remove(o) for o in set(bpy.data.objects)-vor]
    for x,y,s,rz,art in L:
        M=T(x,y,0,0,0,rz,s)
        for me,W_ in V_[art]:o=bpy.data.objects.new('h',me);bpy.context.scene.collection.objects.link(o);o.matrix_world=M@W_;nur(o)
def pfad7(A,B,w,z=0.,haupt=False):# alte, versetzte Platten, manche fehlen
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,z+.002),(L,w*2.3,.02),T(m.x,m.y,0,0,0,rz)).ob(weg7,0);N=Netz();k=max(1,int(L/.6))
    for i in range(k):
        for j in(-1,1):
            if U(0,1)<.13:continue
            p=A+d*((i+.5+U(-.06,.06))*L/k)+s*(j*w/2+U(-.03,.03));N.box((0,0,z+.03),(L/k*U(.82,.95),w*U(.84,.95),.07+U(0,.03)),T(p.x,p.y,0,U(-.03,.03),U(-.03,.03),rz+U(-.06,.06)),grau(.18),.02)
    N.ob(platte7,.02)
    if haupt:[kl(None,[A+s*(j*w*1.12)+V((0,0,z+.05)),B+s*(j*w*1.12)+V((0,0,z+.05))],.02) for j in(-1,1)]
def saeuler(x,y,s,i):e=leer(T(x,y,0,0,0,U(0,3),s));rsaeule(e,0,0,[1.6,1.1,1.8][i%3],3 if i%3 else 1,[.45,.4,.7][i%3],.16);truemmer(e,[(U(-.6,.6),U(-.6,.6),U(.08,.16)) for _ in range(4)]);(drehk([(.165,0),(.16,.6)],gst2,14,.012,e,T(.5,.1,.16,pi/2,0,1.0)) if i%3!=1 else 0)
def irrlicht(x,y,z,s=.12):nur(kugel((x,y,z),s,glh,None,(1,1,1.2),10));nur(rohr([(x,y,z),(x+.05,y,z+s*2.4),(x-.02,y,z+s*4)],lambda t:s*.6*(1-t)+.004,gl,6))
def fels7(x,y,s,i):e=leer(T(x,y,0,0,0,0,s));berg(e,0,0,.85,[1.6,1.1,2.0][i%3],(gfels,gfelsd)[i%2],10,5);berg(e,.7,-.2,.5,[.7,.9,.6][i%3],(gfelsd,gfels)[i%2],9,4);(berg(e,-.6,-.3,.4,.5,gfels,8,3) if i%2 else 0)
def turmr(x,y,h,r=.5,st=3):rturm(None,x,y,r,h,st,.5,.85,.95);nebel(None,x,y,.2,1.0,3)
def feld7(x,y,i):# Umland-Element
    k=i%8
    if k in(0,3,6):baumtot(None,x,y,U(1.7,2.4))
    elif k in(1,5):fels7(x,y,U(1.15,1.7),i)
    elif k==2:saeuler(x,y,U(1.1,1.4),i)
    elif k==4:e=leer(T(x,y,0,0,0,U(0,3),1.5));waffen(e,[(U(-.7,.7),U(-.7,.7)) for _ in range(6)]);irrlicht(x+.3,y,.9)
    else:baumtot(None,x,y,U(1.4,1.8));irrlicht(x-.6,y-.4,U(.6,1.1))
if a in('leute','geher'):
    for i in range(4):
        if i:leeren()
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+(.75 if i==3 else .5*g_))),g_);geisterlicht();szene((0,0,.92),2.3,160 if g_ else 300,160 if g_ else 300,32,aus=f'g{a}_{i}.png',richt=RI,trans=True,rand=1.0,schein=.45)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;g=leer();n=40;w0=[1+U(-.035,.035) for _ in range(n)];Netz().prisma([(r*1.07*w0[i]*cos(i*2*pi/n),r*1.07*w0[i]*sin(i*2*pi/n)) for i in range(n)],-.02,.06).ob(gfels,.03,2,True,g);N=Netz()
    for q in range(1,10):# Platten im Rund
        d=q*.43-.2;c=max(4,int(2*pi*d/.55));o=U(0,1)
        for i in range(c):
            if U(0,1)<.07:continue
            w=(i+o)*2*pi/c;N.box((0,0,.06),(.405,2*pi*d/c*.94,.07+U(0,.025)),T(d*cos(w),d*sin(w),0,U(-.02,.02),U(-.02,.02),w),grau(.2),.015)
    N.ob(platte7,.02,1,True,g);wellen(g,T(0,0,.13),[(r*.99,0),(2.45,0)],.02);[ton(kugel((U(-3.3,3.3),U(-3.3,3.3),.09),U(.12,.26),moos,g,(1,1,.2),9),U(.7,1.1)) for _ in range(12)]
    pfad7(P(0,-3.9),P(0,-24),.95,0,True);pfad7(P(-2.8,2.8),P(-7,7),.6);pfad7(P(2.8,2.8),P(7,7),.6);pfad7(P(0,3.9),P(0,9.6),.7)
    for nm,st,u,t in(('farm',3,-7.4,5.8),('schatz',3,7.2,6.0),('rathaus',5,0,12.6),('radio',3,-8.4,13.4),('bib',3,8.3,13.4),('halle',3,-11.0,-1.6),('brunnen',3,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[laterng(leer(T(*P(u,t),0,0,0,pi/4,1.65)),0,0,1.1) for u,t in((-3.95,1.7),(3.95,1.7),(-3.95,-2.6),(3.95,-2.6))]
    for k_ in(-1,1):figur(k_<0,leer(T(*P(k_*4.6,-.3),0,0,0,pi/4-k_*.4,1.35)));saeuler(*P(k_*3.5,4.9),1.5,0);[nebel(None,*P(k_*U(4.5,8),U(-6,-3)),.15,1.6,5) for _ in range(3)]
    heer([(*P(k_*(2.05+1.45*j),-6.9-2.9*i-1.45*(j%2)),1.25,pi/4-k_*.35,1 if (i+2*j)%5==0 else 2 if j==0 and i%4==2 else 0) for k_ in(-1,1) for j in range(3) for i in range(6)])# das Heer steht am Weg Spalier
    for p,q in(((-22,17.5),(-1.9,17.5)),((1.9,17.5),(22,17.5))):S(int(7+p[0])%50);rmauer(None,P(*p),P(*q),1.9,3,.4,.5,1.0)
    [turmr(*P(u,17.5),3.0,.62) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18 or(abs(u)<6.3 and t<0):continue
        if t>18.8 or (abs(u)>5.2 and t<-6.2-abs(u)*.1) or (abs(u)>5.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<2.0**2 for p,q_ in B_):continue
            B_.append((u,t))
    for i,(u,t) in enumerate(B_):S(500+i);(berg(None,*P(u,t),U(1.6,2.2),U(3.2,5.0),(gfels,gfelsd)[i%2],13,7) if t>20 and i%2==0 else feld7(*P(u,t),i))
    S(9);[nebel(None,*P(U(-13,13),U(-22,18)),.12,U(1.2,2.0),4) for _ in range(34)];wiese(17,4.4,halme=36000,**GR);geisterlicht();szene((0,0,0),22,W,W,PR,aus='buehne_geist.png',richt=RI,**LICHTG)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4])
    S(210);B_=[]
    for _ in range(4000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y));fr=max(x,-y)>L
        if b<L+1.2 or min(abs(x),abs(y))<1.35 and b<L+7:continue
        if fr and b<L+2.4 and U(0,1)<.7:continue
        if not fr and b<L+7.0 and (x<-L)!=(y>L):continue# hier steht das Heer
        if any((x-p)**2+(y-q)**2<(2.0 if not fr else 2.4)**2 for p,q,_s in B_):continue
        B_.append((x,y,U(.85,1.3)))
        if len(B_)>170:break
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # der Wald weicht dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war
    for i,q in enumerate(B_):
        if not q:continue
        x,y,s=q
        f_=max(x,-y)>L
        if vorn and not f_:continue
        S(400+i);feld7(x,y,i)
    if not vorn:# das Heer in Reihen hinter den Mauern
        H_=[]
        for j in range(4):
            for i in range(17):
                p=-L+1.0+i*1.55+.5*(j%2)
                if abs(p)<1.7:continue
                H_+=[(-(L+2.2+1.35*j),p,1.25,0.35+U(-.1,.1),1 if (i+j)%6==0 else 0),(p,L+2.2+1.35*j,1.25,1.2+U(-.1,.1),1 if (i+2*j)%6==1 else 0)]
        heer(H_);S(60);[berg(None,*P(u,t),r,h,m,14,7,.1) for u,t,r,h,m in((0,25.5,3.4,5.2,gfelsd),(-4.6,24.2,2.4,3.4,gfels),(4.7,24.2,2.4,3.0,gfels))];[nebel(None,*P(u,20.6),.3,2.0,6) for u in(-3,0,3)]
    for (i,j) in((2,3),(3,3)):# Lagerfeuer der Geister und Gedenksteine
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_
        if vorn:continue
        e=leer(T(x,y,0,0,0,pi/4))
        if i==2:
            Netz().prisma(ngon(18,2.1),-.01,.05).ob(weg7,.03,2,True,e);kl(e,[(2.0*cos(w),2.0*sin(w),.07) for w in np.linspace(0,2*pi,40)],.018);[megalith(e,.55*cos(w),.55*sin(w),0,.26,.22,.2,w) for w in np.arange(0,6.2,pi/4)];flam6(e,(0,0,.08),1.5)
            [soldat(e,1.45*cos(w),1.45*sin(w),.85,w-pi/2,art) for w,art in((-2.6,0),(-3.5,1),(-.5,0),(.4,0),(1.2,2),(2.0,0))];[Netz().box((0,0,.1),(.7,.24,.18),T(1.6*cos(w),1.6*sin(w),0,0,0,w+pi/2)).ob(totholz,.04,2,True,e) for w in(-1.9,-1.2)]
        else:
            for r_,n_ in((1.95,9),(1.0,5)):
                for k in range(n_):
                    w=k*2*pi/n_+.35*r_
                    if abs(math.remainder(w+pi/2,2*pi))<.32:continue
                    megalith(e,r_*cos(w),r_*sin(w),-.03,.42,.2,U(.6,.95),U(-.25,.25),(gst,gst2)[k%2],-.06);kl(e,[(r_*cos(w)-.09,r_*sin(w)-.13,.4),(r_*cos(w)+.09,r_*sin(w)-.13,.4)],.014);kl(e,[(r_*cos(w),r_*sin(w)-.13,.28),(r_*cos(w),r_*sin(w)-.13,.52)],.014)
            gschwert(e,T(0,0,1.15,0,pi,0),1.1);wellen(e,T(0,0,.06),[(.4,0),(.5,0)]);[irrlicht(x+U(-1.6,1.6),y+U(-1.6,1.6),U(.9,1.4),.09) for _ in range(4)]
    S(320);x,y=-.5*D_,-1.5*D_
    if not vorn:# Nebelsee aus Licht
        e=leer(T(x,y,0,0,0,pi/4));n=34;Q_=[(2.1*(1+.1*sin(3*w+1)+.06*sin(5*w))*cos(w),2.0*(1+.1*sin(3*w+1)+.06*sin(5*w))*sin(w)) for w in np.arange(n)*2*pi/n];Netz().add([(p,q,.05) for p,q in Q_],[tuple(range(n))]).ob(see7,0,0,False,e);N=Netz();[N.box((0,0,0),(U(.26,.46),U(.2,.3),U(.14,.26)),T(p,q,.06,U(-.2,.2),U(-.2,.2),U(0,3)),grau(.2),.03) for p,q in Q_];N.ob(gst2,.025,1,True,e);wellen(e,T(.2,.1,.07),[(.5,0),(.95,0),(1.4,0)],.014);nebel(e,0,0,.16,1.5,7);soldat(e,.2,.15,.95,.1,0);rsaeule(e,-1.2,.9,1.5,3,.5,.15);[irrlicht(x+dx,y+dy,.8,.1) for dx,dy in((.9,-.6),(-.8,.3))]
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=1.0 if fr else 1.5;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.05),(1.05,L))):S(230+int(p*3)+7*ax+13*s_);rmauer(None,pt(p),pt(q),h,3,.36,.5,1.0)
        for t in((YB,) if ost else (-1.05,1.05)):S(240+int(t*3)+7*ax+13*s_);turmr(*pt(t),1.5 if fr else 2.0,.46)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[rmauer(None,(L2,p),(L2,q),1.0,3,.36,.5,1.0) for p,q in((-L,-1.05),(1.05,YB))];[turmr(L2,t,1.5,.46) for t in(-1.05,1.05)]
    S(232);rmauer(None,(L,-L),(L2,-L),1.0,3,.36,.5,1.0);turmr(L2,-L,1.9,.55)
    if not vorn:S(233);rmauer(None,(L,YB),(L2,YB),1.5,3,.36,.5,1.0);turmr(L2,YB,2.4,.55)
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        S(int(250+x+3*y));turmr(x,y,1.9 if max(x,-y)>L-.1 else 2.4,.55)
    if not vorn:
        S(200);pfad7((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.4*D_ if k_==0 else 2.0*D_;pfad7((k_*D_,-e_),(k_*D_,e_),.42,.004,k_==0);pfad7((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        S(230);[nebel(None,U(-L,L),U(-L,L),.1,U(.9,1.5),3) for _ in range(30)];[waffen(leer(T(U(-L,L),U(-L,L),0,0,0,U(0,3),1.1)),[(U(-.5,.5),U(-.5,.5)) for _ in range(3)]) for _ in range(16)];[ton(kugel((U(-L,L),U(-L,L),.0),U(.3,.7),moos,None,(1,1,.1),9),U(.6,1.0)) for _ in range(40)];wiese(30,.1,halme=17000,**GR)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();geisterlicht();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'gdorf_{st}.png' if dorf else 'ggel_vorn.png' if vorn else 'ggel.png',richt=RI,trans=vorn,**LICHTG)
print('fertig',a)
