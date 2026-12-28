# Neonstadt: Umgebung. python dorfn.py leute|geher | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import neon;from neon import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
GR=dict(farbe='#2c7a84',halm='#1f8f8c',blueten=('#ff4fb4','#5fe0ff','#ffd84a'));asph=mat('#39437a',.1,.6,.2,4,.4,'#8a9ae0',.55,'#04050e',.1)
def strasse(A,B,w,z=.0,haupt=False):# Glasasphalt mit Leuchtstreifen
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));n=Netz();k=max(1,int(L/.9));rz=math.atan2(d.y,d.x)
    for i in range(k):p=A+d*((i+.5)*L/k);n.box((0,0,z+.02),(L/k*.96,w*2,.05),T(p.x,p.y,0,0,0,rz),grau(.08))
    n.ob(asph,.012,1);[rohr([A+s*(q*w)+V((0,0,z+.05)),B+s*(q*w)+V((0,0,z+.05))],.022,cyan if haupt else lila,6,None,None,1) for q in(-1,1)]
    n=Netz();m=max(1,int(L/.6));[n.box((0,0,z+.052),(.26,.045,.012),T(*(A+d*((i+.5)*L/m)).xy,0,0,0,rz)) for i in range(m)];n.ob(weissn if haupt else pinkf,0)
def wand(a,b,h=1.0):# Lichtzaun: Pfosten mit Energiefeld
    A,B=V((*a,0)),V((*b,0));L=(B-A).length;rz=math.atan2((B-A).y,(B-A).x);m=(A+B)/2;Netz().box((0,0,h*.13),(L,.34,h*.26),T(m.x,m.y,0,0,0,rz)).ob(nacht,.04);Netz().box((0,0,h*.27),(L,.38,.05),T(m.x,m.y,0,0,0,rz)).ob(weiss,.015);k=max(1,int(L/1.7))
    for i in range(k+1):p=A.lerp(B,i/k);Netz().box((0,0,h*.5),(.2,.3,h),T(p.x,p.y,0,0,0,rz),(1,1,1),0,.7).ob(weiss,.03);kugel((p.x,p.y,h*1.06),.085,pink,None,(1,1,1),12)
    [rohr([(*A.xy,h*z),(*B.xy,h*z)],.024,q,6,None,None,1) for z,q in((.45,cyan),(.68,pink),(.9,cyan))];o=Netz().box((0,0,h*.6),(L,.015,h*.62),T(m.x,m.y,0,0,0,rz)).ob(FELD,0);o.visible_shadow=False
def feldm():
    m=leucht('#3aa0ff',.8);n=m.node_tree;x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=.16;t=n.nodes.new('ShaderNodeBsdfTransparent');n.links.new(t.outputs[0],x.inputs[1]);n.links.new(n.nodes['Emission'].outputs[0],x.inputs[2]);n.links.new(x.outputs[0],n.nodes['Material Output'].inputs[0]);return m
FELD=feldm()
def wacht(x,y,h=1.9,fahn=False,m=None):# Wachmast mit Schwebering
    tur(None,x,y,6,.42,0,h,.74,m or nacht,cyan if not fahn else pink,2,None,-pi/4-pi/2+pi/6+0);drehk([(.2,h),(.5,h+.18),(.52,h+.28),(.3,h+.38)],weiss,30,.015,None,T(x,y,0));kugel((x,y,h+.5),.2,cyan if not fahn else pink,None,(1,1,1),18);torus(.42,.024,pink if not fahn else cyan,None,T(x,y,h+.52,.25,.1,0),40,6)
def umlandturm(x,y,h,i):tur(None,x,y,(4,6,8)[i%3],U(.55,.8),0,h,U(.72,.9),(nacht,violett,petrol,nacht)[i%4],(cyan,pink,lila)[i%3],3,None,-pi/2 if i%3==1 else None);rohr([(x,y,h),(x,y,h+.6)],.025,chrom,6,None,None,1);kugel((x,y,h+.65),.06,(pink,cyan)[i%2],n=10)
def figur(i,par,geht=0):# 0 Technikerin, 1 Kurierin mit Helm, 2 Musiker mit Kopfhörern, 3 Androide
    haut=mat(['#f0c090','#b87a4c','#8a5a38'][i],0,.6,.1,8,.2,'#ffe0c0',.3,'#4a2010',.05,sub=.15) if i<3 else weiss;kl=[violett,gelbm,petrol,weiss][i];nc=[pink,cyan,gelbn,cyan][i]
    for k in(-1,1):rohr([(k*.1,0,.34),(k*.12,-.02,.05)],.07,schwarz if i<3 else chrom,10,par,None,1);kugel((k*.12,-.06,.05),.09,weiss,par,(1,1.5,.7),12);torus(.075,.014,nc,par,T(k*.12,-.04,.03,s=(1,1.5,1)),18,5)
    drehk([(.25,.28),(.22,.5),(.2,.72),(.08,.8)],kl,20,.01,par);torus(.225,.02,nc,par,T(0,0,.46),24,6);neon(par,[(-.1,-.215,.5),(0,-.215,.62),(.1,-.215,.5)],nc,.014)
    for k in(-1,1):
        L_=[(k*.2,0,.7),(k*.29,-.03*k,.56),(k*.29,-.12*k,.4)] if geht else [(k*.18,0,.7),(k*.33,-.03,.86),(k*.37,-.05,1.1)];rohr(L_,.055,kl,10,par);p=L_[2];kugel((p[0],p[1],p[2]+(-.03 if geht else .06)),.068,haut,par,(1,1,1),12);torus(.062,.014,nc,par,T(p[0],p[1],p[2]-.0),16,5)
    if i==3:
        kugel((0,-.02,1.0),.21,weiss,par,(1,.95,1.02),26);kugel((0,-.075,1.01),.17,schwarz,par,(1,.95,.72),22);[kugel((k*.07,-.225,1.02),.034,cyan,par,(1,.5,1.3),12) for k in(-1,1)];[torus(.075,.02,cyan,par,T(k*.2,0,1.0,0,pi/2,0),18,6) for k in(-1,1)];rohr([(0,0,1.2),(0,0,1.33)],.016,chrom,6,par,None,1);kugel((0,0,1.36),.045,pink,par,n=10);return
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);kugel((0,-.2,.9),.045,rot,par,(1.2,.5,.8),10);haar=mat(['#ff3aa8','#1a1210','#28d8f0'][i],0,.6,.4,12,emi=['#ff3aa8','#000000','#28d8f0'][i],es=.12 if i!=1 else 0)
    if i!=0:[kugel((k*.075,-.2,1.0),.03,tief,par,(1,.6,1.3),10) for k in(-1,1)]
    if i==0:kugel((0,.05,1.06),.215,haar,par,(1.06,1,.95),22);[kugel((k*.2,.08,1.2),.1,haar,par,n=14) for k in(-1,1)];Netz().box((0,-.19,1.02),(.32,.05,.085)).ob(cyan,.02,2,True,par)
    if i==1:kugel((0,.03,1.05),.235,gelbm,par,(1.03,1,.95),24);Netz().box((0,-.17,1.14),(.3,.06,.08)).ob(pink,.02,2,True,par);rohr([(0,-.12,1.27),(0,.2,1.2)],.03,weiss,8,par)
    if i==2:[kugel((.05*q,.05-.05*q,1.17+.05*q),.13-.02*q,haar,par,(1.2,1.1,.8),12) for q in range(3)];rohr([(.215*cos(t),.0,1.0+.24*sin(t)) for t in np.linspace(0,pi,11)],.022,schwarz,7,par,None,1);[(drehk([(.08,-.03),(.085,.03)],schwarz,18,.005,par,T(k*.215,0,1.0,0,pi/2,0)),torus(.07,.016,gelbn,par,T(k*.25,0,1.0,0,pi/2,0),18,5)) for k in(-1,1)]
if a in('leute','geher'):
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.72),1.75,160 if g_ else 300,160 if g_ else 300,32,aus=f'n{a}_{i}.png',richt=RI,trans=True,rand=1.2,schein=.6)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);r=3.8;Netz().prisma(ngon(6,r*1.06,pi/4),-.02,.012).ob(nacht,0);k=Netz();q=.44
    for i in range(-9,10):
        for j in range(-9,10):
            x,y=q*1.732*(i+j/2),q*1.5*j;x,y=(x-y)*q2,(x+y)*q2
            if math.hypot(x,y)<r-.42:k.prisma(ngon(6,q*.955,pi/4+pi/6,x,y),-.02,.05,1,grau(.14))
    Netz().prisma(ngon(60,r-.3),.0,.022).ob(fugen,0);k.ob(fliese,.015,1);[torus(q_,w_,m_,None,T(0,0,z),110,8) for q_,w_,m_,z in((r-.02,.11,weiss,.04),(r-.2,.035,pink,.07),(2.95,.02,cyan,.06),(r+.12,.03,cyan,.05))]
    strasse(P(0,-3.7),P(0,-24),.95,0,True);strasse(P(-2.7,2.7),P(-7,7),.6);strasse(P(2.7,2.7),P(7,7),.6);strasse(P(0,3.7),P(0,9.6),.7)
    for nm,st,u,t in(('farm',4,-7.3,5.6),('schatz',4,7.1,5.8),('rathaus',4,0,12.0),('radio',3,-8.3,13.2),('bib',4,8.2,13.2),('halle',3,-11.0,-1.6),('brunnen',4,11.0,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5);[lat4(*P(u,t),1.7,None,m) for u,t,m in((-3.95,1.7,cyan),(3.95,1.7,pink),(-3.95,-2.6,pink),(3.95,-2.6,cyan))]
    for k_ in(-1,1):x,y=P(k_*3.1,4.7);e=leer(T(x,y,0,0,0,pi/4));rohr([(0,0,0),(0,0,2.6)],.06,chrom,8,e,None,1);tafel4(e,T(0,-.06,2.6,-.1,0,0),1.1,1.3,2 if k_<0 else 0,pink if k_<0 else cyan);pad4(leer(),*P(k_*5.1,-3.6),.7,.8,3+k_,True,.4)
    for i,(u,t,z,rz) in enumerate(((-6.5,1.5,3.0,.5),(6.8,2.6,3.4,3.6),(-3.2,8.6,4.0,.9),(5.5,-6.5,1.8,2.2))):flug(None,(*P(u,t),z),rz+pi/4,i,1.5)
    wand(P(-22,17.5),P(-1.9,17.5),1.7);wand(P(1.9,17.5),P(22,17.5),1.7);[wacht(*P(u,17.5),2.6,abs(u)<3) for u in(-9.5,-1.9,1.9,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18:continue
        if t>18.8 or (abs(u)>4.8 and t<-6.2-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.8**2 for p,q_ in B_):continue
            B_.append((u,t))
    [umlandturm(*P(u,t),U(1.6,3.4),i) if t>18.8 and i%2 else baum4(None,*P(u,t),U(1.2,1.7),i) for i,(u,t) in enumerate(B_)];wiese(17,4.0,halme=48000,**GR);szene((0,0,0),22,W,W,PR,aus='buehne_neon.png',richt=RI,**LICHTW)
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
        S(400+i);(umlandturm(x,y,s*U(1.3,2.9),i) if i%5 in(1,3) and not f_ else baum4(None,x,y,s*(1.05 if f_ else 1.25),i))
    for (i,j) in((2,3),(3,3)):# Landefeld und Lichtpark
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_
        if i==2:
            e=leer(T(x,y,0,0,0,pi/4));Netz().prisma(ngon(6,2.2,0),-.01,.06).ob(asph,.02,2,True,e);[pad4(e,*p,.42+.12*q,.62,q) for q,p in enumerate(((-.95,.35),(.75,.75),(.35,-.85)))];lat4(-1.7,-.8,1.2,e,pink)
        else:[baum4(None,x+dx,y+dy,U(.85,1.1),k_) for k_,(dx,dy) in enumerate(((-1.5,1.4),(.2,1.5),(1.5,.9),(-1.2,-.4)))];lat4(x+.4,y-.5,1.2);[Netz().box((x+q,y-1.2,.28),(.7,.3,.06)).ob(weiss,.02) for q in(-.6,.6)];[neon(None,[(x+q-.33,y-1.36,.24),(x+q+.33,y-1.36,.24)],pink,.018) for q in(-.6,.6)]
    S(320);x,y=-.5*D_,-1.5*D_;drehk([(2.2,0),(2.2,.3),(2.0,.36),(1.95,.2)],weiss,56,.01,None,T(x,y));torus(2.2,.04,cyan,None,T(x,y,.24),72,8);drehk([(1e-4,.24),(1.97,.24)],wasser,48,0,None,T(x,y));[torus(q,.022,cyanf,None,T(x,y,.25),60,6) for q in(.55,1.05,1.55)];strahl(None,x,y,.25,.25,.7,1.3);kugel((x,y,1.35),.38,wasser2,None,(1,1,1),24);torus(.6,.025,pink,None,T(x,y,1.35,.35,.2,0),44,6)
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.85 if fr else 1.15;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.05),(1.05,L))):wand(pt(p),pt(q),h)
        for t in((YB,) if ost else (-1.05,1.05)):wacht(*pt(t),1.2 if fr else 1.6,fr)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[wand((L2,p),(L2,q),.85) for p,q in((-L,-1.05),(1.05,YB))];[wacht(L2,t,1.2,True) for t in(-1.05,1.05)]
    S(232);wand((L,-L),(L2,-L),.85);wacht(L2,-L,1.5,True,violett)
    if not vorn:S(233);wand((L,YB),(L2,YB),1.15);wacht(L2,YB,2.1,True,violett)
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        wacht(x,y,1.5 if max(x,-y)>L-.1 else 2.1,True,violett)
    if not vorn:
        S(200);strasse((2*D_,-2*D_),(2*D_,1.0*D_),.42,.004,False) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):e_=3.4*D_ if k_==0 else 2.0*D_;strasse((k_*D_,-e_),(k_*D_,e_),.42,.004,k_==0);strasse((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0,k_==0)
        wiese(30,.1,halme=22000,**GR)
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__();szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'ndorf_{st}.png' if dorf else 'ngel_vorn.png' if vorn else 'ngel.png',richt=RI,trans=vorn,**LICHTW)
print('fertig',a)
