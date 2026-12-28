# Schattenreich: Umgebung. python dorfs.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import schatten;from schatten import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
GR=dict(farbe=Q['feld'],halm=Q['halm'],blueten=Q['bl']);wegm=mat(Q['weg'],0,.7,.45,5,.5,Q['pfk'],.7,'#0c0a0e',.16)
def pfad5(A,B,w,z=.0,haupt=False):# Steinplatten über glühendem Spalt
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));rz=math.atan2(d.y,d.x);m=(A+B)/2;Netz().box((0,0,z+.004),(L,w*1.75,.02),T(m.x,m.y,0,0,0,rz)).ob(leucht(Q['glut'],.8) if haupt else leucht(Q['glut'],.45),0);n=Netz();k=max(1,int(L/.62))
    for i in range(k):
        for j in(-1,1):p=A+d*((i+.5+.25*j)*L/k)+s*(j*w/2);n.box((0,0,z+.03),(L/k*.88,w*.92,.07+U(0,.02)),T(p.x,p.y,0,0,0,rz+U(-.05,.05)),grau(.14),.02)
    n.ob(wegm,.02)
def wand(a,b,h=1.0):# Obsidianmauer mit Hornzacken und Runenband
    n=Netz();mauer(n,a,b,0,h*.72,.3,.24,.42,.018,.16,.008);mauer(n,b,a,0,h*.72,.3,.24,.42,.018,.16,.008);n.ob(obs,.018);A,B=V((*a,0)),V((*b,0));L=(B-A).length;rz=math.atan2((B-A).y,(B-A).x);m=(A+B)/2;Netz().box((0,0,h*.76),(L,.42,.1),T(m.x,m.y,0,0,0,rz)).ob(obsd,.02);s=V(((B-A).y,-(B-A).x,0)).normalized()
    [rohr([A+s*(q*.215)+V((0,0,h*.7)),B+s*(q*.215)+V((0,0,h*.7))],.02,viol_,6,None,None,1) for q in(-1,1)];k=max(1,int(L/.55))
    for i in range(k):p=A.lerp(B,(i+.5)/k);g_=1.5 if i%4==0 else 1;horn_((p.x,p.y,h*.76),(p.x+s.x*.12,p.y+s.y*.12,h*.76+.2*g_),(p.x,p.y,h*.76+.42*g_),.075*g_)
def wacht(x,y,h=1.9,fahn=False,m=None):nadelt(None,x,y,0,.42,h,.95*h**.5,6,m or obs,2,mag if fahn else eisl)
def insel5(x,y,z,s,i):# schwebende Insel im Umland
    e=scholle(None,x,y,z,1.0*s,0,i)
    if i%3==0:nadelt(e,0,0,0,.42*s,.9*s,.9*s,6,obs,2,(viol_,eisl,mag)[i%3])
    elif i%3==1:baum5(e,0,0,.95*s,i)
    else:tor5(e,T(0,0,0,0,0,pi/4),.55*s,.9*s,(portm,porte)[i%2])
def kristfeld(x,y,s,i):[kristall((x+U(-.5,.5)*s,y+U(-.5,.5)*s,-.05),U(.1,.2)*s,U(.6,1.5)*s,(vio,eis,obsd,mag)[(i+j)%4],None,(U(-.3,.3),U(-.3,.3),U(0,3)),6,.5) for j in range(6)]
def figur(i,par,geht=0):# 0 Schattenmagierin, 1 Schattenkrieger, 2 Mondgärtner, 3 Geist
    if i==1:
        krieger(par,.93,geht==1,None,geht==1)
        if not geht:[rohr([(k*.27,0,.75),(k*.4,-.04,.92),(k*.42,-.06,1.12)],.055,obsd,8,par) or kugel((k*.42,-.06,1.17),.075,obs,par,n=12) for k in(-1,1)]
        return
    if i==3:
        gm=mat('#c8e8ff',0,.4,0,5,0,None,.2,'#4060a0',0,coat=.3,emi='#60c0ff',es=.32);drehk([(.02,.12),(.2,.2),(.26,.42),(.24,.7),(.25,.92),(.17,1.12),(1e-4,1.2)],gm,24,0,par);[rohr([(.17*cos(a),.17*sin(a),.3),(.22*cos(a),.22*sin(a),.16),(.17*cos(a+.3),.17*sin(a+.3),.05)],lambda t:.08*(1-t)+.01,gm,8,par) for a in np.arange(0,6.2,pi/3)];[kugel((k*.085,-.215,.9),.045,nachts,par,(1,.5,1.5),12) for k in(-1,1)];kugel((0,-.24,.76),.04,nachts,par,(1,.5,1.2),10);torus(.16,.02,vio,par,T(0,0,1.24,.15,0,0),26,6)
        for k in(-1,1):rohr([(k*.2,-.02,.7),(k*.34,-.08,.72 if geht else .85),(k*.38,-.12,.6 if geht else 1.08)],lambda t:.07*(1-.4*t),gm,8,par)
        return
    haut=mat(['#c8b0e8','','#8a78c0'][i],0,.6,.1,8,.2,'#f0e0ff',.3,'#2a1440',.05,sub=.12);kl=[samt,0,petrol][i]
    for k in(-1,1):kugel((k*.11,-.06,.05),.09,obsd,par,(1,1.5,.7),12)
    drehk([(.3,.06),(.25,.3),(.2,.6),(.19,.74),(.08,.82)] if i==0 else [(.25,.1),(.24,.4),(.2,.74),(.08,.82)],kl,22,.01,par);torus(.235,.025,(mag,0,eis)[i],par,T(0,0,.42),24,6)
    for k in(-1,1):
        L_=[(k*.19,0,.7),(k*.29,-.04*k,.56),(k*.29,-.13*k,.42)] if geht else [(k*.18,0,.7),(k*.33,-.03,.86),(k*.37,-.05,1.1)];rohr(L_,.06,kl,10,par);kugel((*L_[2][:2],L_[2][2]+(-.03 if geht else .06)),.066,haut,par,(1,1,1),12)
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);[kugel((k*.075,-.195,1.0),.036,(vio,0,eis)[i],par,(1,.6,1.2),10) for k in(-1,1)];kugel((0,-.2,.9),.035,nachts,par,(1.4,.5,.6),10)
    if i==0:drehk([(.36,1.1),(.35,1.13),(.2,1.17)],samt,26,.005,par);rohr([(0,.02,1.12),(0,.04,1.35),(.06,.08,1.52),(.2,.1,1.6)],lambda t:.21*(1-t)**.9+.015,samt,14,par);torus(.2,.024,dgold,par,T(0,.02,1.19),26,6);kugeln([(k*.19,.05,.95-.09*j,.075) for k in(-1,1) for j in range(3)],.07,mat('#e8e0ff',0,.7,.3,9),par);(rohr([(-.4,-.1,.05),(-.4,-.1,1.15)],.022,obsd,6,par,None,1),kristall((-.4,-.1,1.1),.07,.3,vio,par,(0,0,0),6,.45)) if geht else 0
    if i==2:drehk([(1e-4,1.46),(.2,1.42),(.34,1.26),(.36,1.12),(.3,1.08),(1e-4,1.1)],mat('#2a8fb0',0,.5,.2,6),26,0,par);kugeln([(.3*cos(b),.3*sin(b),1.27,.045) for b in np.arange(0,6.2,1.05)],.045,eis,par);torus(.33,.018,eis,par,T(0,0,1.09),28,6);[horn_((k*.17,0,1.02),(k*.29,.0,1.06),(k*.32,0,1.2),.045,par) for k in(-1,1)]
if a in('leute','geher'):
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.75),1.8,160 if g_ else 300,160 if g_ else 300,32,aus=f's{a}_{i}.png',richt=RI,trans=True,rand=1.6,schein=.6)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;n=Netz()
    for q in range(1,13):
        d=q*.31-.15;c=max(5,int(2*pi*d/.5));o=U(0,1)
        for i in range(c):w=(i+o)*2*pi/c;n.box((0,0,.01),(.285,2*pi*d/c*.93,.07+U(0,.02)),T(d*cos(w),d*sin(w),0,0,0,w),grau(.16),.01)
    n.ob(pfl,.018,1);Netz().add([(x,y,.018) for x,y in ngon(60,r-.05)],[tuple(range(60))]).ob(leucht(Q['glut'],.7),0);torus(r,.13,obsd,None,T(0,0,.03),70,8);runen(None,T(0,0,.075),3.35,vio,40,.022);runen(None,T(0,0,.075),4.15,eisl,48,.018)
    pfad5(P(0,-3.7),P(0,-24),.95,0,True);pfad5(P(-2.7,2.7),P(-7,7),.6);pfad5(P(2.7,2.7),P(7,7),.6);pfad5(P(0,3.7),P(0,9.6),.7)
    for nm,st,u,t in(('farm',4,-7.4,5.8),('schatz',4,7.2,6.0),('rathaus',4,0,12.2),('radio',3,-8.4,13.4),('bib',4,8.3,13.4),('halle',3,-11.0,-1.6),('brunnen',4,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[lat5(*P(u,t),1.7,None,m) for u,t,m in((-3.95,1.7,sfeuer),(3.95,1.7,efeuer),(-3.95,-2.6,efeuer),(3.95,-2.6,sfeuer))]
    for k_ in(-1,1):
        e=leer(T(*P(k_*3.2,4.8),0,0,0,pi/4));tor5(e,T(),1.0,1.9,(portm,porte)[k_>0]);kristfeld(*P(k_*5.3,-3.7),1.0,k_+1);krieger(leer(T(*P(k_*4.4,-.2),0,0,0,pi/4-k_*.4)),1.35)
    wand(P(-22,17.5),P(-1.9,17.5),1.7);wand(P(1.9,17.5),P(22,17.5),1.7);[wacht(*P(u,17.5),2.6,abs(u)<3) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18:continue
        if t>18.8 or (abs(u)>4.8 and t<-6.2-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.85**2 for p,q_ in B_):continue
            B_.append((u,t))
    [insel5(*P(u,t),U(1.4,2.6),U(.8,1.2),i) if t>18.8 and i%3==0 else kristfeld(*P(u,t),1.1,i) if i%6==1 else baum5(None,*P(u,t),U(1.3,1.8),i) for i,(u,t) in enumerate(B_)];wiese(17,4.2,halme=48000,**GR);szene((0,0,0),22,W,W,PR,aus='buehne_schatten.png',richt=RI,**LICHTS)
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
    B_=[q if not(L-1<q[0]<L2+1.5 and -L-1.5<q[1]<YB+1.5) else None for q in B_] # der Wald weicht dem neuen Viertel vor dem Osttor (v110), der Rest bleibt, wie er war
    for i,q in enumerate(B_):
        if not q:continue
        x,y,s=q
        f_=max(x,-y)>L
        if vorn and not f_:continue
        S(400+i)
        if i%4==1 and not f_:insel5(x,y,U(1.1,2.2),s*.95,i//4)
        elif i%7==3:kristfeld(x,y,s,i)
        else:baum5(None,x,y,s*(1.1 if f_ else 1.35),i)
    for (i,j) in((2,3),(3,3)):# Portalplatz und Mondgarten
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_
        if i==2:e=leer(T(x,y,0,0,0,pi/4));Netz().prisma(ngon(9,2.1),-.01,.08,.95).ob(pfl,.03,2,True,e);runen(e,T(0,0,.1),1.7,vio,24,.022);tor5(e,T(0,.45,.08),1.1,1.9);[krieger(leer(T(k*1.15,-.45,.08),e),.9) for k in(-1,1)]
        else:[pilz(None,x+dx,y+dy,h_,r_,(samt,petrol)[k_%2],(mag,eis)[k_%2]) for k_,(dx,dy,h_,r_) in enumerate(((-1.4,1.3,1.1,.6),(.2,1.5,.8,.45),(1.5,.8,1.3,.62),(-1.2,-.5,.6,.36),(-.6,.5,.4,.26)))];lat5(x+.4,y-.6,1.2);kristfeld(x+1.3,y-1.0,.7,2)
    S(320);x,y=-.5*D_,-1.5*D_;drehk([(1e-4,.1),(1.95,.1)],portm,60,0,None,T(x,y));torus(2.05,.16,obsd,None,T(x,y,.1),60,10);runen(None,T(x,y,.26),2.05,eisl,30,.02);[horn_((x+2.1*cos(b),y+2.1*sin(b),.05),(x+2.5*cos(b),y+2.5*sin(b),.6),(x+2.05*cos(b),y+2.05*sin(b),1.25),.17) for b in np.arange(pi/8,6.3,pi/4)];[geist(None,(x+dx,y+dy,z),1.3,m) for dx,dy,z,m in((-.7,.3,1.0,eis),(.6,-.2,1.3,mag),(.1,.8,1.7,vio))]
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.85 if fr else 1.15;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.05),(1.05,L))):wand(pt(p),pt(q),h)
        for t in((YB,) if ost else (-1.05,1.05)):wacht(*pt(t),1.1 if fr else 1.5,fr)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wand((L2,p),(L2,q),.85) for p,q in((-L,-1.05),(1.05,YB))];[wacht(L2,t,1.1,True) for t in(-1.05,1.05)]
    S(232);wand((L,-L),(L2,-L),.85);wacht(L2,-L,1.4,True)
    if not vorn:S(233);wand((L,YB),(L2,YB),1.15);wacht(L2,YB,1.9,True)
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        wacht(x,y,1.4 if max(x,-y)>L-.1 else 1.9,True)
    if not vorn:
        S(200);pfad5((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.4*D_ if k_==0 else 2.0*D_;pfad5((k_*D_,-e_),(k_*D_,e_),.42,.004,k_==0);pfad5((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        wiese(30,.1,halme=22000,**GR)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'sdorf_{st}.png' if dorf else 'sgel_vorn.png' if vorn else 'sgel.png',richt=RI,trans=vorn,**LICHTS)
print('fertig',a)
