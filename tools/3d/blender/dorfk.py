# Königreich: Umgebung. python dorfk.py leute | buehne <Proben> <Breite> | gelaende 0|1 <Proben> <Breite> | dorf <Stufe> <Proben> <Breite>
import sys;import koenig;from koenig import *
import kit
a=sys.argv[1];q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2)
laub=mat('#4f9a36',0,.8,.4,5,.4,'#c8ee80',.6,'#0c2408',.2);laub2=mat('#2f7f3c',0,.8,.4,5,.4,'#a0e090',.6,'#04200c',.2);zyp=mat('#1f6a48',0,.8,.45,7,.3,'#7fd0a0',.6,'#031a10',.18);pfl=mat('#b3a890',0,.85,.5,5,.35,'#efe6d2',.65,'#3a3020',.15)
def baum(x,y,s,i):# Laubbaum oder Zypresse
    if i%3==0:rohr([(x,y,0),(x,y,.4*s)],.09*s,roh,7,None,None,1);ton(drehk([(.02,.2*s),(.34*s,.45*s),(.4*s,.9*s),(.3*s,1.6*s),(.12*s,2.25*s),(.01,2.55*s)],zyp,10,0,None,T(x,y,0,0,0,i)),U(.8,1.2));return
    rohr([(x,y,0),(x+.05*s,y,.5*s),(x,y,.95*s)],lambda t:.13*s*(1-t)+.05*s,roh,7);m=laub if i%2 else laub2
    for dx,dy,z,r in((0,0,1.55,.62),(.42,.1,1.2,.45),(-.4,.16,1.25,.46),(.05,-.42,1.15,.46),(.1,.35,1.3,.45)):ton(kugel((x+dx*s,y+dy*s,z*s),r*s,m,None,(1,1,.88),9),U(.85,1.2)*(.9+.12*z))
def weg(A,B,w,z=.0):# Pflasterweg
    A,B=V((*A,0)),V((*B,0));d=(B-A);L=d.length;d/=L;s=V((-d.y,d.x,0));n=Netz();k=max(1,int(L/.34));rz=math.atan2(d.y,d.x)
    for i in range(k):
        for j in range(4):p=A+d*((i+.5+(.25 if j%2 else -.25))*L/k)+s*((j-1.5)*w/2);n.box((0,0,z+.02),(L/k*.93,w/2*.92,.05+U(0,.02)),T(p.x,p.y,0,0,0,rz),grau(.12))
    n.ob(pfl,.015);f=Netz();c=[A-s*w,B-s*w,B+s*w,A+s*w];f.add([(p.x,p.y,z+.008) for p in c],[(0,1,2,3)]).ob(moer,0)
def burgmauer(a,b,h=1.0,tuerme=False):# Mauer mit Zinnen
    n=Netz();mauer(n,a,b,.0,h,.34,.25,.5);mauer(n,b,a,.0,h,.34,.25,.5);n.ob(quad,.02);n=Netz();zinnen(n,[a,b],h,.26,.24,.36,.46,False);n.ob(quad,.02)
def torturm(x,y,h=1.7,fahn=None):turmk(None,x,y,.42,h,.95,blau_,fahn,1)
def figur(i,par,geht=0):# 0 Ritter, 1 Dame, 2 Händler, 3 Hofnarr
    haut=mat(['#f0c090','#b87a4c','#e0a878','#8a5a38'][i],0,.6,.1,8,.2,'#ffe0c0',.3,'#4a2010',.05,sub=.15);kl=[stahl,purpur,blau_,rotd][i]
    for k in(-1,1):
        if i!=1:rohr([(k*.1,0,.34),(k*.12,-.02,.05)],.07,[stahl,haut,eiche,(ocker if k<0 else blau_)][i],10,par,None,1)
        kugel((k*.12,-.06,.04),.08,[dstahl,purpur,leder,gold][i],par,(1,1.5,.7),12)
    if i==1:drehk([(.36,.03),(.3,.2),(.18,.5),(.17,.72),(.08,.8)],kl,22,.01,par);torus(.36,.025,gold,par,T(0,0,.05),30,6);torus(.185,.025,gold,par,T(0,0,.52),20,6)
    else:drehk([(.25,.28),(.21,.5),(.19,.72),(.08,.8)],kl,18,.01,par);torus(.22,.03,[gold,0,eiche,gold][i],par,T(0,0,.46),20,6)
    if i==0:platte2d([(-.14,.72),(.14,.72),(.13,.36),(-.13,.36)],.1,blau_,.01,par,T(0,-.16,0));platte2d([(-.03,.66),(.03,.66),(.03,.42),(-.03,.42)],.12,gold,.003,par,T(0,-.17,0))
    for k in(-1,1):L_=[(k*.17,0,.7),(k*.28,-.03*k,.56),(k*.28,-.12*k,.4)] if geht else [(k*.17,0,.7),(k*.33,-.03,.86),(k*.37,-.05,1.1)];rohr(L_,.055,kl if i!=3 or k<0 else ocker,10,par);kugel((L_[2][0],L_[2][1],L_[2][2]+(-.03 if geht else .06)),.066,haut if i else stahl,par,(1,1,1),12)
    kugel((0,-.02,.98),.2,haut,par,(1,.95,1.05),24);[kugel((k*.075,-.2,1.0),.03,tief,par,(1,.6,1.3),10) for k in(-1,1)];kugel((0,-.2,.9),.045,rot,par,(1.2,.5,.8),10)
    if i==0:
        drehk([(.225,1.02),(.235,1.12),(.17,1.26),(.02,1.33)],stahl,24,.01,par);torus(.235,.022,gold,par,T(0,0,1.05),28,6);rohr([(0,.02,1.3),(0,.16,1.48),(0,.32,1.3)],lambda t:.07*(1-t)+.02,rot,8,par);e=leer(T(.29,-.16,.36,1.0,.1,0,.55) if geht else T(.37,-.06,1.12,0,.15,0,.62),par);platte2d([(-.06,.12),(-.06,.8),(0,.95),(.06,.8),(.06,.12)],.04,klinge,.008,e);platte2d([(-.18,.06),(-.18,.13),(.18,.13),(.18,.06)],.08,gold,.01,e)
    elif i==1:haar=mat('#5a2a10',0,.7,.3,10);kugel((0,.05,1.02),.22,haar,par,(1.05,1,1),20);rohr([(0,.12,1.0),(.03,.2,.75),(0,.2,.5)],lambda t:.12*(1-t)+.04,haar,10,par);drehk([(.15,1.13),(.16,1.2)],gold,20,.005,par);[rohr([(.155*cos(q),.155*sin(q),1.19),(.165*cos(q),.165*sin(q),1.3)],lambda t:.03*(1-t)+.006,gold,6,par,None,1) for q in np.arange(0,6.2,1.047)];kugel((0,-.165,1.18),.028,kristr,par,n=10)
    elif i==2:haar=mat('#c9762a',0,.7,.3,10);kugel((0,-.13,.88),.13,haar,par,(1.1,.7,1),14);drehk([(.3,1.1),(.3,1.13),(.19,1.14),(.17,1.26),(.02,1.3)],eiche,24,.01,par);rohr([(.16,.05,1.2),(.3,.12,1.4)],lambda t:.03*(1-t)+.008,rot,6,par,None,1);topf(0,0,.001) if 0 else None
    else:
        kugel((0,.0,1.08),.2,rotd,par,(1.05,1,.8),18)
        for k in(-1,1):rohr([(k*.08,0,1.16),(k*.26,0,1.32),(k*.4,-.02,1.12)],lambda t:.1*(1-t)+.02,ocker if k>0 else blau_,10,par);kugel((k*.41,-.02,1.06),.05,gold,par,n=12)
if a in('leute','geher'):
    for i in range(4):
        if i:[bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
        g_=a=='geher';S(i);figur(i,leer(T(rz=pi/4+.5*g_)),g_);szene((0,0,.72),1.75,160 if g_ else 300,160 if g_ else 300,32,aus=f'k{a}_{i}.png',richt=RI,trans=True,rand=1.2)
elif a=='buehne':
    PR,W=int(sys.argv[2]),int(sys.argv[3]);S(1);k=Netz();r=3.8
    for i in range(15):
        R=.14+i*.27;z=max(5,int(2*pi*R/.42));o=U(0,1)
        for j in range(z):q=(j+o)*2*pi/z;w=2*pi*R/z;k.box((0,0,.0),(.25,w*.93,.07+U(0,.02)),T(R*cos(q),R*sin(q),0,0,0,q),grau(.13))
    k.ob(sockel,.02);Netz().prisma(ngon(60,r),-.02,.015).ob(moer,0);q=Netz();z=int(2*pi*r/.55)
    for j in range(z):b=j*2*pi/z;q.box((0,0,.04),(.3,2*pi*r/z*.95,.18),T(r*cos(b),r*sin(b),0,0,0,b),grau(.1))
    q.ob(quad,.03);torus(r-.24,.03,gold,None,T(0,0,.05),110,8)
    weg(P(0,-3.7),P(0,-24),.95);weg(P(-2.7,2.7),P(-7,7),.6);weg(P(2.7,2.7),P(7,7),.6);weg(P(0,3.7),P(0,9.6),.7)
    for nm,st,u,t in(('dojo',3,-7.2,5.6),('bib',4,7.0,5.8),('rathaus',4,0,12.0),('radio',3,-8.2,13.2),('bank',4,8.2,13.2),('farm',3,-10.9,-1.6),('brunnen',4,10.9,-1.2)):setze(G[nm],st,T(*P(u,t),0))
    kit._st.__init__();S(5)
    for u,t in((-3.95,1.7),(3.95,1.7),(-3.95,-2.6),(3.95,-2.6)):laterne(*P(u,t),1.5)
    for k_ in(-1,1):x,y=P(k_*3.1,4.7);stand(None,x,y,3.4,rot if k_<0 else blau_,pi/4,.8,1.5);x,y=P(k_*4.7,-4.2);kugelbaum(x,y,1.1);x,y=P(k_*5.3,.2);hecke(None,[P(k_*5.0,-.9),P(k_*5.0,1.2)],.5)
    burgmauer(P(-22,17.5),P(-1.7,17.5),1.9);burgmauer(P(1.7,17.5),P(22,17.5),1.9);[torturm(*P(u,17.5),2.9,rot if abs(u)<3 else None) for u in(-9.5,-1.7,1.7,9.5)]
    S(210);B_=[]
    for _ in range(9000):
        u,t=U(-15,15),U(-30,34)
        if abs(u)<1.9 and t<18:continue
        if t>18.8 or (abs(u)>4.8 and t<-5.8-abs(u)*.1) or (abs(u)>4.2 and -13<t<-8.0):
            if any((u-p)**2+((t-q_)*.8)**2<1.65**2 for p,q_ in B_):continue
            B_.append((u,t))
    [baum(*P(u,t),U(1.0,1.4),i) for i,(u,t) in enumerate(B_)];print(len(B_),'Bäume');wiese(17,4.0,halme=52000,farbe='#74ad48');szene((0,0,0),22,W,W,PR,aus='buehne_koenig.png',richt=RI)
else:
    D_=6.7;K=28.76;L=2.06*D_;L2=3.06*D_;YB=1.06*D_;dorf=a=='dorf' # L2, YB: neues Viertel vor dem Osttor (v110), Felder (4,1) bis (4,3)
    D_=6.7;K=28.76;L=2.06*D_;dorf=a=='dorf';vorn=a=='gelaende' and sys.argv[2]=='1';st=int(sys.argv[2]);PR,W=int(sys.argv[3]),int(sys.argv[4])
    S(210);B_=[]
    for _ in range(4000):
        u,v=U(-22,22),U(-18,17);x=(u/.7071+v/.35355)/2;y=(u/.7071-v/.35355)/2;b=max(abs(x),abs(y));fr=max(x,-y)>L
        if b<L+1.2 or min(abs(x),abs(y))<1.35 and b<L+7:continue
        if fr and b<L+2.4 and U(0,1)<.7:continue
        if any((x-p)**2+(y-q)**2<(1.6 if not fr else 2.3)**2 for p,q,_s in B_):continue
        B_.append((x,y,U(.85,1.35)))
        if len(B_)>240:break
    B_=[(x,y,s_) if not(L-1<x<L2+1.5 and -L-1.5<y<YB+1.5) else None for x,y,s_ in B_] # der Wald weicht dem neuen Viertel, die übrigen Bäume bleiben, wie sie waren
    [baum(q[0],q[1],q[2]*(.85 if max(q[0],-q[1])>L else 1),i) for i,q in enumerate(B_) if q and (max(q[0],-q[1])>L or not vorn)]
    # zwei Parkplätze und der Schlossteich
    for (i,j) in((2,3),(3,3)):
        S(300+i);x,y=(i-1.5)*D_,-(j-1.5)*D_;[baum(x+dx,y+dy,U(.7,.95),k_+i) for k_,(dx,dy) in enumerate(((-1.5,1.4),(.2,1.5),(1.5,.9),(-1.2,-.4)))];hecke(None,[(x-1.7,y-1.7),(x+1.7,y-1.7)],.42);hecke(None,[(x+1.7,y-1.7),(x+1.7,y-.3)],.42);[kugeln([(x+U(-.9,1.2),y-1.0+U(-.35,.35),.14) for _ in range(12)],.07,m) for m in(rot,ocker,purpur)]
    S(320);x,y=-.5*D_,-1.5*D_;n=Netz();Q=ngon(8,2.05,pi/8,x,y);[mauer(n,Q[i-1],Q[i],.0,.32,.3,.18,.42) for i in range(8)];n.ob(quad,.02);Netz().prisma(ngon(8,1.95,pi/8,x,y),.0,.2).ob(wasser,0);leiste(Q,.32,.07,.26,marmor,.02)
    for dx,dy in((.5,.3),(-.6,-.4)):e=leer(T(x+dx,y+dy,.24,0,0,dx*3));kugel((0,0,.08),.2,weissf,e,(1,1.5,.7),14);rohr([(0,-.22,.12),(0,-.34,.3),(0,-.3,.46),(0,-.4,.47)],lambda t:.06*(1-t)+.03,weissf,8,e);rohr([(0,-.4,.47),(0,-.5,.44)],lambda t:.03*(1-t)+.005,ocker,6,e,None,1)
    kugelbaum(x-1.9,y+2.2,.95);kugelbaum(x+2.0,y+2.0,.95)
    S(220)
    for s_,ax in((1,0),(-1,0),(1,1),(-1,1)):
        fr=(ax==1 and s_>0)or(ax==0 and s_<0)
        if vorn and not fr:continue
        h=.8 if fr else 1.15;pt=lambda t:(s_*L,t) if ax else (t,s_*L);ost=ax==1 and s_>0 # die Ostmauer steht nur noch oberhalb des neuen Viertels
        for p,q in(((YB,L),) if ost else ((-L,-1.0),(1.0,L))):burgmauer(pt(p),pt(q),h)
        for t in(() if ost else (-.98,.98)):turmk(None,*pt(t),.36,1.55 if fr else 2.0,.85,blau_,rot if fr else None,1)
        for t in((YB,) if ost else (-L*.5,L*.5)):x,y=pt(t);n=Netz();turm(n,x,y,0,h+.3,.36,.33,.24,.32,.14);zinnen(n,ngon(8,.33,0,x,y),h+.3,.15,.16,.12,.26);n.ob(quad,.02);drehk([(.31,0),(.3,h+.28)],moer,14,0,None,T(x,y))
    for x,y in((L,L),(L,-L),(-L,-L)):
        if vorn and max(x,-y)<L-.1:continue
        if vorn and (x,y)==(-L,L):continue
        turmk(None,x,y,.55,1.7 if max(x,-y)>L-.1 else 2.5,1.2,rotd,rot,1)
    # Neues Viertel: Außenmauer im Osten mit Tor, verlängerte Südmauer, hinten die Nordmauer. Eigene Startwerte, damit beide Bilder gleich sind
    S(231);[burgmauer((L2,p),(L2,q),.8) for p,q in((-L,-1.0),(1.0,YB))];[turmk(None,L2,t,.36,1.55,.85,blau_,rot,1) for t in(-.98,.98)]
    for t in(-L*.5,):n=Netz();turm(n,L2,t,0,1.1,.36,.33,.24,.32,.14);zinnen(n,ngon(8,.33,0,L2,t),1.1,.15,.16,.12,.26);n.ob(quad,.02);drehk([(.31,0),(.3,1.08)],moer,14,0,None,T(L2,t))
    S(232);burgmauer((L,-L),(L2,-L),.8);turmk(None,L2,-L,.55,1.7,1.2,rotd,rot,1)
    if not vorn:S(233);burgmauer((L,YB),(L2,YB),1.15);turmk(None,L2,YB,.55,2.5,1.2,rotd,rot,1)
    if not vorn:
        S(200);weg((2*D_,-2*D_),(2*D_,1.0*D_),.42,.003) # Weg, wo die alte Mauer stand
        for k_ in(-1,0,1):
            e_=3.4*D_ if k_==0 else 2.0*D_;weg((k_*D_,-e_),(k_*D_,e_),.42,.003);weg((-e_,k_*D_),(3.0*D_ if k_==-1 else e_,k_*D_),.42,.0)
        wiese(30,.1,halme=26000,farbe='#74ad48')
    if dorf:
        for nm,(i,j) in dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1)).items():setze(G[nm],st,T((i-1.5)*D_,-(j-1.5)*D_,0,s=(.92 if nm=='festung' else 1)*.88))
    kit._st.__init__()
    szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus=f'kdorf_{st}.png' if dorf else 'kgel_vorn.png' if vorn else 'kgel.png',richt=RI,trans=vorn)
print('fertig',a)
