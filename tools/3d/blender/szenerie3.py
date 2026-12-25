# Szenerie Ägypten: nur das Umland, das Dorf bleibt. python szenerie3.py <Proben> <Breite> ; danach python szenerie3.py dorf <zeit> <aus.jpg>
import sys
RI=(10,-10,9.3);K=28.76
if sys.argv[1]!='dorf':
    from tierkit import *
    q2=.70710678;P=lambda u,t:((u-t)*q2,(u+t)*q2);PR,W=int(sys.argv[1]),int(sys.argv[2]);S(7);rg=np.random.default_rng(7);fluss=lambda u:(-13.2-.055*(u+16)**2 if u<-3 else -99)
    # Gelände: Dünen mit Rippeln, Flussbett
    n=520;g=np.linspace(-34,34,n);X,Y=np.meshgrid(g,g,indexing='ij');Uu=(X+Y)*q2;Tt=(Y-X)*q2
    def nl(u):return -10.4-.62*(u+21)-.9*np.sin(u*.35)# Mittellinie des Flusses (Bildlage u, Tiefe t)
    fd=(Tt-nl(Uu))/1.18;im=np.maximum(np.abs(X),np.abs(Y));au=np.clip((im-15.6)/4,0,1);dn=(np.sin(X*.42+1.3*np.sin(Y*.23))*np.sin(Y*.31+.8*np.sin(X*.27)+1)*.5+.5)**1.6*1.5+.25*np.sin(X*.9+Y*.6);Z=au*dn;ri=.030*np.sin((X*1.0+Y*.45+.5*np.sin(X*.5))*8.5)*au;Z=Z+ri;fl=np.exp(-(fd/2.6)**4);Z=Z*(1-fl)-1.05*np.exp(-(fd/2.05)**4)
    sand=mat('#d9a860',0,.95,.35,3,.35,'#ffe4b0',.0,None,.10) if 0 else mat('#d4a25c',0,.95,.4,3.2,.0,None,0,var=.10);C=np.ones((n*n,4),'f');ufer=np.exp(-((np.abs(fd)-2.35)/.55)**2)*(rg.random(X.shape)*.3+.8);c=np.ones((n,n,3))*(.86+.20*np.clip(Z/1.5,0,1))[...,None];gr=np.array((.42,.72,.34));c=c*(1-np.clip(ufer,0,1)[...,None])+c*gr*np.clip(ufer,0,1)[...,None];c=np.where((np.abs(fd)<2.0)[...,None],c*np.array((.62,.58,.52)),c);C[:,:3]=c.reshape(-1,3)
    I=np.arange(n*n).reshape(n,n);F=np.stack([I[:-1,:-1],I[1:,:-1],I[1:,1:],I[:-1,1:]],-1).reshape(-1,4);me=bpy.data.meshes.new('g');me.from_pydata(np.stack([X,Y,Z],-1).reshape(-1,3).tolist(),[],F.tolist());me.update();me.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel());fertig(me,sand,0,2,True)
    H=lambda x,y:float(map_coordinates(Z,[[(x+34)/68*(n-1)],[(y+34)/68*(n-1)]],order=1,mode='nearest')[0]);PP=lambda u,t:(*P(u,t),H(*P(u,t)))
    # Wasser
    wa=mat('#1c8aa0',0,.08,.18,1.6,.0,None,0,var=.12,coat=.6);u=np.linspace(-34,8,120);v=[];[v.extend([(*P(a,nl(a)-2.7),-.28),(*P(a,nl(a)+2.7),-.28)]) for a in u];Netz().add(v,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(119)]).ob(wa,0,0,False)
    st=mat('#d8b478',0,.85,.5,2.6,.6,'#fff0c8',.75,'#6a4014',.16);st2=mat('#b88a50',0,.85,.55,2.6,.6,'#f0d098',.75,'#4a2a0c',.18);go=mat('#e8ae2c',.95,.22,.1,6,.5,'#fff4c0',.5,'#5a3000',.08);bl=mat('#1c50b0',0,.35,.15,6,.4,'#8ac0ff',.5,'#041030',.1);tk=mat('#18a098',0,.35,.15,6,.4,'#a0fff0',.5,'#042a28',.1);ro=mat('#b83a24',0,.45,.2,6,.4,'#ffa080',.5,'#2a0804',.12);dkl=mat('#1a0e06',0,.9,var=0);ho=mat('#7a4a24',0,.7,.5,6,.5,'#d8a068',.7,'#1c0a02',.2);gl=leucht('#ffc050',2.6,'#fff0c0');gt=leucht('#b85a10',.55,'#ffb050');lei=mat('#f4ead0',0,.85,.2,5,.2,'#ffffff',.4,'#8a7450',.06)
    def pyramide(u,t,r,h,k=16,gold=True,rot_=.0):
        x,y,z=PP(u,t);N=Netz()
        for i in range(k):
            a=r*(1-i/k);hh=h/k;m_=max(1,round(a*2/1.05))
            for s in range(4):
                for j in range(m_):
                    if i>k-2 and gold:continue
                    p=-a+(j+.5)*2*a/m_;d=U(.0,.03);M=T(x,y,z-.4,0,0,rot_+s*pi/2);N.box((p,-a+.42-d,(i+.5)*hh),(2*a/m_*.985,.86,hh*.985),M,tuple(c*q for c,q in zip(grau(.10),(1.05,1,.94))),.012)
        N.ob(st,.03,1,True)
        if gold:Netz().add([(x+rx,y+ry,z-.4+h*(k-2)/k) for rx,ry in((-r*2/k*1.05,-r*2/k*1.05),(r*2/k*1.05,-r*2/k*1.05),(r*2/k*1.05,r*2/k*1.05),(-r*2/k*1.05,r*2/k*1.05))]+[(x,y,z-.4+h*1.03)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]).ob(go,.02,1,False)
        return x,y,z
    x,y,z=pyramide(-13.5,18.2,4.6,6.6,17);pyramide(-20.2,12.6,3.3,4.6,13);pyramide(-6.2,24.5,3.6,5.0,14);
    # Eingang mit Fackeln an der großen Pyramide
    e=leer(T(x+0,y-4.6,z-.1));Netz().box((0,-.1,.75),(1.7,.7,1.7)).ob(st2,.04,2,True,e);Netz().box((0,-.47,.62),(.75,.05,1.25)).ob(dkl,.0,1,False,e);nur(Netz().box((0,-.50,.62),(.70,.03,1.2)).ob(gt,0,1,False,e));Netz().box((0,-.5,1.45),(1.95,.16,.22)).ob(go,.02,2,True,e);punktlicht((x,y-5.5,z+1.0),7,'#ffb040',.35)
    def obelisk(u,t,h=4.2):
        x,y,z=PP(u,t);Netz().box((x,y,z+.18),(1.05,1.05,.5)).ob(st2,.04,2,True);Netz().prisma([(x-.32,y-.32),(x+.32,y-.32),(x+.32,y+.32),(x-.32,y+.32)],z+.4,z+h,.68,(1,1,1),None,(x,y)).ob(st,.03,2,True);Netz().prisma([(x-.22,y-.22),(x+.22,y-.22),(x+.22,y+.22),(x-.22,y+.22)],z+h,z+h+.55,.02,(1,1,1),None,(x,y)).ob(go,.01,1,False);[[Netz().box((x+(0 if s else .305-.09*q),y-(.305-.09*q if s else 0),z+.75+q*(h-1.2)),(.20 if s else .03,.03 if s else .20,.13)).ob((bl,tk,ro)[i%3],.008,1,True) for i,q in enumerate(np.linspace(0,1,8))] for s in(0,1)]
    [obelisk(u,t,h) for u,t,h in((-2.2,22.5,4.6),(2.4,22.5,4.6),(-22,2.2,3.8),(-22,-2.4,3.8))]
    def saeule(u,t,h,ganz=True,kippen=0):
        x,y,z=PP(u,t);e=leer(T(x,y,z,kippen,kippen*.4,U(0,3)));drehk([(1e-4,0),(.50,0),(.50,.18),(.40,.24),(.36,.4),(.40,h*.4),(.33,h*.82),(.33,h*.86)] if ganz else [(1e-4,0),(.50,0),(.50,.18),(.40,.24),(.36,.4),(.38,h*.45),(.34,h*.55),(1e-4,h*.5)],st,20,.0,e)
        if ganz:drehk([(.33,h*.86),(.36,h*.9),(.62,h),(.58,h+.05),(1e-4,h+.05)],tk if U(0,1)<.5 else ro,20,0,e);[torus(.35,.05,m_,e,T(0,0,h*q),20,7) for q,m_ in((.80,go),(.74,bl))];Netz().box((0,0,h+.14),(.9,.9,.2)).ob(st2,.03,2,True,e)
    # Felsentempel rechts oben
    x,y,z=PP(15.0,17.6);N=Netz()
    for i in range(70):
        a=U(0,1);uu=8.6+a*14;tt=24.2-abs(a-.5)*3-a*7.5+U(-.6,1.8);px,py,pz=PP(uu,tt);s_=U(1.1,2.1);hh=U(3.4,6.4)*(1-.35*abs(a-.45));N.prisma([(px+s_*U(.75,1.2)*cos(w),py+s_*U(.75,1.2)*sin(w)) for w in np.sort(rg.uniform(0,2*pi,7))],pz-.6,pz+hh,U(.72,.9),grau(.14),None,(px,py))
    N.ob(mat('#c08850',0,.9,.8,1.6,.8,'#f8d49a',.8,'#4a2408',.2),.09,2,True)
    fx,fy=P(13.2,15.8);fz=H(fx,fy);e=leer(T(fx,fy,fz,0,0,0));Netz().prisma([(-3.0,-.2),(3.0,-.2),(3.0,1.8),(-3.0,1.8)],-.3,4.6,.90,(1,1,1),None,(0,.8)).ob(st,.06,2,True,e);Netz().box((0,-.22,4.35),(6.0,.5,.36)).ob(go,.03,2,True,e);[Netz().box((-2.5+.5*i,-.44,4.35),(.22,.08,.20)).ob((bl,ro,tk)[i%3],.01,1,True,e) for i in range(11)];Netz().box((0,-.34,1.05),(1.15,.25,2.2)).ob(dkl,.0,1,False,e);Netz().box((0,-.36,2.32),(1.7,.4,.26)).ob(go,.02,2,True,e);nur(Netz().box((0,-.48,1.05),(1.08,.03,2.1)).ob(gt,0,1,False,e));punktlicht((fx,fy-1.3,fz+1.4),9,'#ffb040',.4)
    for k in(-1,1):# sitzende Kolosse
        for j,xx in enumerate((1.45,2.35)):f=Feld();b=T(k*xx,-.75,0);f.b((0,.15,.35),(.72,.80,.75),(0,0,0),.05,.03,0,0);f.k((.17,-.10,.82),(.17,-.42,.80),.17,.15,.05);f.k((.17,-.42,.80),(.17,-.44,.12),.14,.12,.05);f.k((0,.20,.85),(0,.16,1.45),.28,.34,.08,0,0);f.k((.34,.16,1.42),(.30,-.05,.98),.13,.10,.08);f.k((.30,-.05,.98),(.18,-.36,.98),.10,.09,.05);f.e((0,.08,1.86),(.20,.20,.25),k=.05,mir=0);f.b((0,.16,1.80),(.62,.20,.62),(.0,0,0),.08,.06,0,0);f.k((0,-.10,1.68),(0,-.12,1.50),.05,.04,.03,0,0);f.netz((-.6,-.75,-.05),(.6,.7,2.35),.035,st2,None,None,e,b);drehk([(.16,2.05),(.20,2.25),(.13,2.62),(.06,2.72),(1e-4,2.76)],go,16,0,e,b);Netz().box((k*xx,-.75+.16-.12,1.82),(.60,.06,.10)).ob(bl,.01,1,True,e)
    # Sphinx rechts vorn auf Sockel
    sx,sy,sz=PP(14.6,-13.6);e=leer(T(sx,sy,sz-.1,0,0,.42));Netz().box((0,.1,.35),(3.0,6.4,1.0)).ob(st2,.06,2,True,e);[Netz().box((s*1.52,-2.6+.65*i,.45),(.05,.42,.42)).ob((bl,go,tk)[i%3],.01,1,True,e) for i in range(9) for s in(-1,1)]
    f=Feld();f.k((0,-.6,1.75),(0,1.9,1.60),.80,.74,.3,0,0);f.e((.52,1.9,1.45),(.42,.75,.70),k=.2);f.k((.52,-.8,1.25),(.52,-2.55,1.08),.32,.25,.15);f.e((.52,-2.65,1.05),(.28,.32,.22),k=.1);f.k((0,-.9,1.9),(0,-1.15,2.7),.62,.44,.3,0,0);f.e((0,-1.25,3.18),(.42,.44,.52),k=.12,mir=0);f.e((0,-1.60,3.10),(.085,.15,.15),k=.05,mir=0);f.k((.10,-1.62,3.36),(.28,-1.52,3.36),.035,.03,.04);f.e((0,-1.56,2.90),(.17,.10,.05),k=.03,mir=0);f.k((0,-1.62,2.78),(0,-1.72,2.35),.07,.09,.04,0,0);f.e((.17,-1.60,3.25),(.09,.06,.05),k=.03,op=1);f.k((.0,-1.65,2.92),(.13,-1.6,2.93),.02,.02,.02,1);f.k((.6,1.9,1.1),(.95,.9,1.0),.12,.10,.1,0,0);g_=f.gitter((-1.5,-3.2,.7),(1.5,3.0,4.3),.045);f.netz((-1.5,-3.2,.7),(1.5,3.0,4.3),.045,st,g_,None,e);# Kopftuch in Streifen
    v=[];nz,nx=17,30
    for i in range(nz):
        q=i/(nz-1);w_=.50+.46*sin(min(1,q*1.25)*pi/2);zz=3.80-1.62*q
        for j in range(nx):a_=(j/(nx-1)*2-1)*2.25;v.append((sin(a_)*w_*(.62 if i==0 else 1),-1.12+cos(a_)*(.50+.22*q)*(.6 if i==0 else 1)+(-.10*q if abs(a_)>1.7 else 0),zz))
    for j0,mm in((0,go),(1,bl)):o=Netz().add(v,[(i*nx+j,i*nx+j+1,(i+1)*nx+j+1,(i+1)*nx+j) for i in range(nz-1) for j in range(nx-1) if i%2==j0]).ob(mm,0,1,True,e);o.modifiers.new('d','SOLIDIFY').thickness=.08 if j0==0 else .05
    kugel((0,-1.14,3.76),.40,go,e,(1.02,1.05,.42),24);rohr([(sin(a_)*.50,-1.14-cos(a_)*.50,3.58) for a_ in np.linspace(-1.5,1.5,14)],.055,go,8,e);rohr([(0,-1.62,3.58),(0,-1.80,3.78),(0,-1.70,3.98),(0,-1.86,4.10)],lambda t:.05+.02*sin(t*pi),go,9,e)
    [Netz().box((0,-1.30+.0*i,2.34-.13*i),(1.05+.05*i,.95,.09)).ob((go,tk,go,bl)[i],.02,1,True,e) for i in range(3)]
    [nur(kugel((k*.17,-1.60,3.25),.05,gl,e,n=10)) for k in(-1,1)]
    # Palmen
    blm=[mat(c,0,.7,.2,6,.3,'#c8f07a',.5,'#0c2204',.16) for c in('#3f8a2c','#57a034','#2f7430')];stm=mat('#9a6a3a',0,.85,.7,9,.7,'#e0b47c',.8,'#2a1404',.2)
    def palme(u,t,s=1.):
        x,y,z=PP(u,t);h=U(2.6,3.8)*s;dx,dy=U(-.7,.7)*s,U(-.7,.7)*s;Q=[(x,y,z-.2),(x+dx*.25,y+dy*.25,z+h*.4),(x+dx,y+dy,z+h)];rohr(Q,lambda q:(.17-.06*q)*s*(1+.12*abs(sin(q*46))),stm,9,None,None,14);c=V(Q[-1]);N=[Netz(),Netz(),Netz()]
        for i in range(13):
            w=i*2.4+U(-.2,.2);el=U(.15,.75) if i<9 else U(.8,1.2);L=U(1.5,2.0)*s;d=V((cos(w),sin(w),0));pts=[c+d*L*q*cos(el*(1-q*.6))+V((0,0,L*(q*sin(el)-.95*q*q))) for q in np.linspace(0,1,12)];se=V((-sin(w),cos(w),0));nn=N[i%3]
            for j in range(1,12):
                p=pts[j];r=(pts[j]-pts[j-1]).normalized();l=.62*s*sin(min(1,.12+j/12)*pi)**.7+.06
                for o in(-1,1):b=p+se*o*l+r*l*.55+V((0,0,-l*.42));m_=p.lerp(b,.45)+V((0,0,.05*s));nn.add([p-r*.075*s,p+r*.075*s,m_+r*.05*s,b,m_-r*.05*s],[(0,1,2,4),(4,2,3)],grau(.16))
        [nn.ob(m_,0,1,False) for nn,m_ in zip(N,blm)];kugeln([tuple(c+V((.16*cos(a)*s,.16*sin(a)*s,-.14*s))) for a in np.arange(5)*1.26],.09*s,ho)
    for u in np.arange(-22,-1,1.35):
        for sd in(-1,1):
            if U(0,1)<.72:
                t=float(nl(u))+sd*U(3.0,4.0);x_,y_=P(u,t)
                if max(abs(x_),abs(y_))>16.2 and t>-24:palme(u+U(-.3,.3),t,U(.75,1.1))
    # Oase rechts
    ox,oy=P(20.0,-5.6);Q=[(ox+(1.9+.3*sin(3*w))*cos(w),oy+(2.4+.3*sin(2*w+1))*sin(w)) for w in np.arange(40)*pi/20];oz=H(ox,oy);Netz().prisma([(ox+(a-ox)*1.25,oy+(b-oy)*1.25) for a,b in Q],oz-.6,oz+.10,.96,(.5,.75,.36),None,(ox,oy)).ob(sand,.03,2,True);Netz().add([(a,b,oz+.13) for a,b in Q],[tuple(range(40))]).ob(wa,0,0,False);[palme(u,t,s) for u,t,s in((17.6,-6.0,1.0),(18.6,-8.4,1.15),(21.0,-8.6,.95),(21.2,-3.2,1.0),(18.8,-2.6,.9),(20.8,.6,.85),(8.2,-19.6,1.0),(6.6,-21.0,.9),(19.2,8.6,1.0),(20.9,7.2,.85),(-17.6,8.0,.9),(-8.6,19.8,.85))]
    # Schilf, Büsche, Steine, Krüge
    N=Netz()
    for _ in range(1500):
        u=U(-24,2);t=float(nl(u))+rg.choice((-1,1))*U(2.1,2.8);x,y=P(u,t);h=U(.35,.8);a=U(0,6);N.add([(x-.02,y,-.35),(x+.02,y,-.35),(x+U(-.15,.15),y+U(-.15,.15),h-.1)],[(0,1,2)],grau(.25))
    N.ob(blm[1],0,1,False);N=Netz()
    for _ in range(90):
        u,t=U(-22,22),U(-24,26);x,y=P(u,t)
        if max(abs(x),abs(y))<16.4 or abs((t-nl(u))/1.18)<3.0:continue
        z=H(x,y);r=U(.12,.42);N.prisma([(x+r*U(.8,1.2)*cos(w),y+r*U(.8,1.2)*sin(w)) for w in np.arange(6)*pi/3],z-.1,z+r*1.1,.65,grau(.15),None,(x,y))
    N.ob(st2,.04,2,False);[saeule(u,t,h,g_,k_) for u,t,h,g_,k_ in((8.2,-15.8,3.2,True,0),(10.0,-17.6,3.2,True,0),(10.9,-19.6,2.6,False,0),(6.6,-17.2,2.4,False,.06),(17.8,2.6,2.8,True,0),(19.0,4.4,2.6,False,0))];x,y,z=PP(12.4,-20.4);drehk([(1e-4,0),(.36,0),(.33,2.2),(1e-4,2.2)],st,18,.0,None,T(x,y,z+.30,pi/2,0,.7))
    # Boote
    def boot(u,t,w,s,seg):
        x,y=P(u,t);e=leer(T(x,y,-.20,0,0,w,s));f=Feld();f.e((0,0,.18),(.52,1.55,.34),k=.1,mir=0);f.e((0,0,.42),(.42,1.40,.36),k=.08,op=1,mir=0);f.b((0,0,.75),(3,5,.62),(0,0,0),.01,.02,1,0);f.k((0,-1.35,.30),(0,-1.80,.95),.14,.06,.15,0,0);f.k((0,1.35,.30),(0,1.75,.85),.14,.07,.15,0,0);f.netz((-.8,-2.1,-.3),(.8,2.1,1.2),.03,ho,par=e);torus(.10,.04,go,e,T(0,-1.86,1.02,0,pi/2,0),16,7);[torus(.12,.03,m_,e,T(0,yy,.52+.22*abs(yy)/1.6,1.2 if yy<0 else -1.2,0,0),16,6) for yy,m_ in((-1.58,ro),(1.54,bl))];[Netz().box((0,yy,.36),(.80,.16,.05)).ob(ho,.01,1,True,e) for yy in(-.6,.1,.75)]
        rohr([(0,-.15,.2),(0,-.15,2.7)],.045,ho,8,e,None,1);v=[];n1=14
        for i in range(n1):
            for j in range(n1):a=i/(n1-1);b=j/(n1-1)*(1-a);v.append((.10+.40*sin(a*pi)*sin(b*pi+.3)*1.0,-.75+2.2*b+.45*a,.72+1.95*a+.12*b))
        o=Netz().add(v,[(i*n1+j,i*n1+j+1,(i+1)*n1+j+1,(i+1)*n1+j) for i in range(n1-1) for j in range(n1-1)]).ob(seg,0,1,True,e);o.modifiers.new('d','SOLIDIFY').thickness=.03;rohr([(.08,-.80,.70),(.10,1.55,.86)],.03,ho,7,e,None,1);rohr([(.08,-.80,.70),(.08,-.30,2.75)],.03,ho,7,e,None,1)
    boot(-12.6,float(nl(-12.6)),.62,1.25,lei);boot(-18.8,float(nl(-18.8))+.5,.35,1.0,ro)
    # Zelte und Kamele auf dem Handelsweg
    def zelt(u,t,m1,m2,w):
        x,y,z=PP(u,t);e=leer(T(x,y,z,0,0,w));v=[];
        for i in range(17):a=i*2*pi/16;v+=[(1.25*cos(a),1.25*sin(a),1.0),(1.35*cos(a),1.35*sin(a),.78)]
        for j,mm in((0,m1),(1,m2)):Netz().add(v+[(0,0,1.95)],[(2*i,2*i+2,34) for i in range(16) if (i//2)%2==j]+[(2*i+1,2*i+3,2*i+2,2*i) for i in range(16) if (i//2)%2==j]).ob(mm,0,1,False,e)
        [rohr([(1.2*cos(a),1.2*sin(a),0),(1.2*cos(a),1.2*sin(a),1.0)],.04,ho,7,e,None,1) for a in np.arange(4)*pi/2+pi/4];kugel((0,0,2.0),.08,go,e,n=12);Netz().box((0,.1,.35),(1.1,.6,.1)).ob(ho,.02,1,True,e);[drehk([(.05,0),(.13,.10),(.11,.22),(.06,.28),(.08,.32)],(ro,tk,go)[i%3],12,0,e,T(-.4+.27*i,.1,.40)) for i in range(4)]
    zelt(17.4,-1.0,ro,lei,.3) if 0 else zelt(20.2,3.4,ro,lei,.3);zelt(-19.4,6.0,bl,lei,.8);zelt(2.6,-21.6,tk,lei,.1)
    def kamel(u,t,w,s=1.):
        x,y,z=PP(u,t);e=leer(T(x,y,z,0,0,w,s*.62));f=Feld();f.k((0,-.55,1.55),(0,.60,1.55),.40,.38,.2,0,0);f.e((0,.05,1.98),(.24,.36,.34),k=.2,mir=0);f.kette([(0,-.75,1.65,.24),(0,-1.20,1.50,.17),(0,-1.45,1.95,.14),(0,-1.55,2.35,.13)],.12,0);f.k((0,-1.55,2.42),(0,-1.98,2.30),.16,.10,.08,0,0);f.k((.10,-1.45,2.52),(.15,-1.40,2.66),.05,.02,.03)
        for a,yy,dy in((1,-.55,-.12),(-1,-.55,.12),(1,.62,.10),(-1,.62,-.12)):f.kette([(a*.22,yy,1.35,.17),(a*.23,yy+dy*.5,.75,.10),(a*.23,yy+dy,.12,.08)],.08,0);f.e((a*.23,yy+dy-.04,.07),(.11,.15,.07),k=.04,mir=0)
        f.netz((-.6,-2.2,-.05),(.6,1.2,2.8),.04,mat('#c08a4c',0,.9,.4,6,.4,'#f0c890',.5,'#4a2408',.14),par=e);Netz().box((0,.05,1.75),(.92,.72,.06)).ob(ro,.02,2,True,e);[Netz().box((o*.47,.05,1.45),(.06,.72,.62)).ob(ro,.02,2,True,e) for o in(-1,1)];[Netz().box((o*.51,.05,1.28),(.06,.74,.08)).ob(go,.01,1,True,e) for o in(-1,1)]
    [kamel(u,t,w,1.35) for u,t,w in((16.6,10.0,1.2),(18.2,11.2,1.1),(-11.0,-23.0,1.9),(-13.4,-22.2,2.0),(3.6,-18.8,.9))]
    # Ägypten als ganzes Zeitalter: eigene Wege und Mauern
    def dorfmauer(vorn=False):
        L=14.05;D_=6.7;lm=mat('#d0a058',0,.9,.6,2.2,.55,'#ffe8b0',.75,'#6a3c12',.16);tor=1.25;SE=[((-1,1),0),((1,1),1),((1,-1),2),((-1,-1),3)]
        def wand(e,x0,x1):
            n=max(1,round((x1-x0)/.62));N=Netz()
            for q in range(3):[N.box((x0+(j+.5+(.25 if q%2 else 0)*0)*(x1-x0)/n,.0+.0*q,.20+.40*q),((x1-x0)/n*.98,.62-.07*q,.39),None,grau(.12),.015) for j in range(n)]
            N.ob(lm,.03,1,True,e);Netz().box(((x0+x1)/2,0,1.24),(x1-x0,.58,.10)).ob(st,.03,1,True,e);m_=max(1,round((x1-x0)/.62));[Netz().prisma([(x0+(j+.5)*(x1-x0)/m_-.20,-.20),(x0+(j+.5)*(x1-x0)/m_+.20,-.20),(x0+(j+.5)*(x1-x0)/m_+.20,.20),(x0+(j+.5)*(x1-x0)/m_-.20,.20)],1.28,1.66,.45,(1,1,1),None,(x0+(j+.5)*(x1-x0)/m_,0)).ob(st,.02,1,True,e) for j in range(m_)];[Netz().box((x0+(j+.5)*(x1-x0)/(m_*2),-.29,.98),(.16,.05,.16)).ob((bl,go,tk,go,ro,go)[j%6],.01,1,True,e) for j in range(m_*2)]
        def turm(x,y,h=2.3,r_=.85):
            k=6;N=Netz()
            for i in range(k-1):
                a_=r_*(1-i/(k*1.5));[N.box((-a_+(j+.5)*2*a_/3,-a_+.16,(i+.5)*h/k),(2*a_/3*.98,.32,h/k*.97),T(x,y,0,0,0,s_*pi/2),grau(.1),.015) for s_ in range(4) for j in range(3)];N.box((0,0,(i+.5)*h/k),(2*a_-.4,2*a_-.4,h/k),T(x,y,0))
            N.ob(lm,.03,1,True);z=h/k*(k-1);a_=r_*(1-(k-1)/(k*1.5));Netz().box((x,y,z+.05),(a_*2.4,a_*2.4,.12)).ob(go,.03,2,True);Netz().add([(x-a_,y-a_,z+.1),(x+a_,y-a_,z+.1),(x+a_,y+a_,z+.1),(x-a_,y+a_,z+.1),(x,y,z+1.0)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]).ob((bl,ro)[(x>0)==(y>0)],.02,1,False);Netz().add([(x-.22,y-.22,z+.70),(x+.22,y-.22,z+.70),(x+.22,y+.22,z+.70),(x-.22,y+.22,z+.70),(x,y,z+1.12)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]).ob(go,.01,1,False)
        for s_ in range(4):# 0: vorn links (y=-L), 1: vorn rechts (x=+L), 2 und 3 hinten
            if vorn and s_>1:continue
            e=leer(T(0,0,0,0,0,s_*pi/2)@T(0,-L,0))
            for x0,x1 in((-L,-tor),(tor,L)):wand(e,x0,x1)
            for k in(-1,1):Netz().prisma([(k*(tor+.42)-.52,-.48),(k*(tor+.42)+.52,-.48),(k*(tor+.42)+.52,.48),(k*(tor+.42)-.52,.48)],0,2.35,.80,(1,1,1),None,(k*(tor+.42),0)).ob(st,.04,2,True,e);Netz().box((k*(tor+.42),0,2.42),(.98,.92,.16)).ob(go,.03,2,True,e);[Netz().box((k*(tor+.42),-.47+.040*i,.5+.36*i),(.42,.05,.20)).ob((bl,tk,ro,bl,tk)[i],.01,1,True,e) for i in range(5)]
        [turm(x*L,y*L) for x in(-1,1) for y in(-1,1) if not vorn or (x,y)!=(-1,1)]
        if vorn:return
        # Wege aus hellen Platten zwischen den Bauplätzen
        we=mat('#ecd4a0',0,.85,.4,3,.4,'#fff8dc',.6,'#9a6a30',.12);N=Netz()
        for ach in(0,1):
            for c_ in(-D_,0,D_):
                for i in range(int(2*(L+(2.4 if c_==0 else -.6))/.72)):
                    a_=-(L+(2.4 if c_==0 else -.6))+(i+.5)*.72
                    for q in(-.36,.36):
                        if U(0,1)<.05:continue
                        x,y=(a_,c_+q) if ach else (c_+q,a_);N.box((x+U(-.02,.02),y+U(-.02,.02),.015),(.66,.66,.06),None,grau(.12),.01)
        N.ob(we,.015,1,True)
        gr_=mat('#7f9a38',0,.95,.6,2.2,0,None,0,var=.26);[Netz().prisma([(x_+qx*w_,y_+qy*h_) for qx,qy,w_,h_ in((-1,-1,2.55,2.75),(1,-1,2.55,2.75),(1,-1,2.75,2.55),(1,1,2.75,2.55),(1,1,2.55,2.75),(-1,1,2.55,2.75),(-1,1,2.75,2.55),(-1,-1,2.75,2.55))],-.02,.045).ob(gr_,.02,1,True) for x_ in(-1.5*D_,-.5*D_,.5*D_,1.5*D_) for y_ in(-1.5*D_,-.5*D_,.5*D_,1.5*D_)]
        ut=lambda x,y:((x+y)*q2,(y-x)*q2);bus=[mat(c_,0,.8,.4,5,.4,'#c8f080',.5,'#0c2204',.18) for c_ in('#3f8a2c','#5aa034')];bt=[mat(c_,0,.6,var=.1) for c_ in('#e85a8a','#f0b428','#f4f0e0','#c03ad0')]
        def busch(x,y,q):kugel((x,y,q*.55),q,bus[int(U(0,1.99))],None,(1,1,.85),10);kugeln([(x+q*.75*cos(w),y+q*.75*sin(w),q*(.75+.3*sin(w*3))) for w in np.arange(0,6.2,.9)],q*.17,bt[int(U(0,3.99))])
        # Teich mit Lotus
        x,y=-.5*D_,-1.5*D_;n_=40;K_=lambda q:[(x+q*(1+.10*sin(3*w)+.06*cos(5*w))*cos(w),y+q*.82*(1+.10*sin(3*w)+.06*cos(5*w))*sin(w)) for w in np.arange(n_)*2*pi/n_];Netz().prisma(K_(2.15),0,.20,.96).ob(st,.04,2,True);Netz().prisma(K_(1.90),.05,.225,1.).ob(wa,0,1,False);[(drehk([(1e-4,0),(.26,0),(.27,.015),(1e-4,.03)],bus[1],16,0,None,T(x+a_,y+b_,.23)),[Netz().prisma([(-.05,0),(0,.02),(.05,0),(0,-.02)],0,.26,.3).ob(bt[0],0,1,True,None,T(x+a_,y+b_,.25,0,0,w)@T(0,-.06,0,.6,0,0)) for w in np.arange(6)*pi/3]) for a_,b_ in((-.9,.35),(.7,-.5),(.95,.55),(-.3,-.85))];[palme(*ut(x+a_,y+b_),q) for a_,b_,q in((-2.1,1.6,.72),(1.9,1.9,.62),(2.2,-1.4,.70))];[busch(x+a_,y+b_,q) for a_,b_,q in((-2.2,-.9,.34),(-1.9,-1.6,.28),(1.2,2.1,.30))]
        # Palmengarten
        x,y=.5*D_,-1.5*D_;[palme(*ut(x+a_,y+b_),q) for a_,b_,q in((-1.5,1.4,.85),(.2,1.7,.72),(1.7,.9,.80),(-1.6,-.6,.70),(1.2,-1.0,.78))];[busch(x+a_,y+b_,q) for a_,b_,q in((-.6,.2,.36),(.6,.1,.32),(-.4,-1.4,.36),(.4,-1.7,.30),(-1.6,-1.9,.32),(2.0,-1.9,.34),(1.0,.6,.26))]
        # Obeliskplatz
        x,y=1.5*D_,-1.5*D_;Netz().box((x,y,.09),(3.4,3.4,.16)).ob(st,.04,2,True);Netz().box((x,y,.18),(2.8,2.8,.12)).ob(we,.03,2,True);obelisk(*ut(x,y),3.4);[busch(x+a_,y+b_,.30) for a_ in(-2.1,2.1) for b_ in(-2.1,-.7,.7,2.1)];[(drehk([(1e-4,0),(.22,0),(.18,.1),(.08,.16),(.07,.7),(.14,.85),(.30,.98),(.33,1.1),(1e-4,1.0)],go,20,0,None,T(x+a_,y+b_,.22)),nur(kugel((x+a_,y+b_,1.38),.17,gl,None,(1,1,1.5),12))) for a_ in(-1.1,1.1) for b_ in(-1.1,1.1)]
    if 'mauer' in sys.argv:dorfmauer()
    # Flache Mitte, damit das Dorf eigene Wege und Mauern behält
    szene((0,0,1.606),1200/K,W,round(W*860/1200),PR,aus='szenerie_mauer.png' if 'mauer' in sys.argv else 'szenerie_aegypten.png',richt=RI,sonne=3.6,sr=(-.75,-.55,.85),himmel=.55,hc=('#8ab8f0','#ffd8a0'),rand=.8,schein=.55,bel=-.10);print('fertig')
    if 'mauer' in sys.argv:# vordere Mauern freigestellt
        LB=dict(sonne=3.6,sr=(-.75,-.55,.85),himmel=.55,hc=('#8ab8f0','#ffd8a0'),rand=.8,schein=.55,bel=-.10);[bpy.data.objects.remove(o) for o in list(bpy.data.objects)];S(7);[None for _ in range(1)];dorfmauer(True);szene((0,0,1.606),1200/K,W,round(W*860/1200),max(8,PR//2),aus='szenerie_vorn.png',richt=RI,trans=True,**LB)
elif sys.argv[2]=='aegypt':# ganzes Dorf mit den Ägypten-Gebäuden: python szenerie3.py dorf aegypt aus.jpg
    from PIL import Image
    aus=sys.argv[3];S=2000/1200;D=6.7;E=28.76;Kf=.88;im=Image.open('szenerie_mauer.png').convert('RGBA').resize((2000,1433),Image.LANCZOS);import os;O=[]
    LG=dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1))
    for n,(i,j) in LG.items():x,y=(i-1.5)*D,-(j-1.5)*D;O.append(((x-y),n,600+(x+y)*.7071*E,470+(x-y)*.35355*E))
    for _,n,x,y in sorted(O):
        w=next((q for q in(f'aehd/{n}_5.png',f'ae_{n}_5.png') if os.path.exists(q)),None)
        if not w:print('fehlt',n);continue
        f=n=='festung';s=(9.4*.92 if f else 7.7)*E*Kf;dy=(2.75*.92 if f else 1.95)*.866*E*Kf;p=Image.open(w).convert('RGBA').resize((round(s*S),)*2,Image.LANCZOS);im.alpha_composite(p,(max(0,round((x-s/2)*S)),max(0,round((y-dy-s/2)*S))))
    im.alpha_composite(Image.open('szenerie_vorn.png').convert('RGBA').resize((2000,1433),Image.LANCZOS));im.convert('RGB').save(aus,quality=91)
else:
    from PIL import Image,ImageDraw,ImageFilter
    import numpy as np
    Rp='../system/img/';z,aus=sys.argv[2],sys.argv[3];P=Rp+z+'/';S=2000/1200;D=6.7;E=28.76;Kf=.88;b=Image.open('szenerie_aegypten.png').convert('RGB').resize((2000,1433),Image.LANCZOS);g=Image.open(P+'gelaende.webp').convert('RGB')
    pkt=lambda x,y,h=0:((600+(x+y)*.7071*E)*S,(470+(x-y)*.35355*E*1.0-h*.836*E)*S);L=14.35;m=Image.new('L',g.size,0);d=ImageDraw.Draw(m);q=[pkt(-L,L),pkt(L,L),pkt(L,-L),pkt(-L,-L)];d.polygon(q,fill=255);d.polygon([pkt(-L,-L),pkt(-L,L),pkt(-L,L,1.75),pkt(-L,-L,1.75)],fill=255);d.polygon([pkt(-L,L),pkt(L,L),pkt(L,L,1.75),pkt(-L,L,1.75)],fill=255);m0=m.copy();d=ImageDraw.Draw(m);tw=[(40,440,30,62),(600,712,30,68),(1160,430,30,62),(297,565,22,55),(340,588,22,55),(860,592,22,55),(902,565,22,55),(300,300,22,50),(340,282,22,50),(860,275,22,50),(902,298,22,50)]
    for x,y,r,h in tw:d.rectangle([(x-r)*S,(y-h-20)*S,(x+r)*S,(y+14)*S],fill=255)
    def ohne_gruen(l,m0,m):# außerhalb der Mauer nur Turm und Stein, keine Baumreste
        q=np.array(l.convert('RGB')).astype(float);gr=np.clip((q[...,1]-np.maximum(q[...,0],q[...,2])*1.04)/14,0,1);a0=np.array(m0)/255.;a1=np.array(m)/255.;r=np.maximum(a0,a1*(1-gr));return Image.fromarray((r*255).astype('uint8')).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.GaussianBlur(1.2))
    m1=ohne_gruen(g,m0.filter(ImageFilter.GaussianBlur(5)),m);im=Image.composite(g,b,m1).convert('RGBA')
    v=Image.open(P+'vorn.webp').convert('RGBA');mv=ohne_gruen(v,m0,m)
    # Bäume direkt an der Mauer ganz zeigen oder ganz weglassen, nie halb
    import cv2;q=np.array(v).astype(np.int16);gr=((q[...,3]>90)&(q[...,1]>np.maximum(q[...,0],q[...,2])*1.02)).astype('uint8');gr=cv2.erode(gr,np.ones((3,3),'uint8'));n_,L_,st_,_=cv2.connectedComponentsWithStats(gr);inn=np.array(m0)>128;mv=np.array(mv);dr=np.zeros(n_,bool);wg=np.zeros(n_,bool)
    for i in range(1,n_):
        if st_[i,4]<60:continue
        an=inn[L_==i].mean()
        if .22<an<.999 and st_[i,4]<4500:dr[i]=1
        elif 0<an<=.22 and st_[i,4]<4500:wg[i]=1
    B_=cv2.dilate((dr[L_]).astype('uint8'),np.ones((5,5),'uint8'));tr=cv2.dilate(B_,np.vstack([np.ones((26,3),'uint8'),np.zeros((26,3),'uint8')]));mv=np.where((B_>0)|((tr>0)&(gr==0)),255,mv).astype('uint8');WG=cv2.GaussianBlur(cv2.dilate(wg[L_].astype('uint8')*255,np.ones((9,9),'uint8')),(0,0),1.2);im=Image.composite(b,im.convert('RGB'),Image.fromarray(WG)).convert('RGBA');mv=Image.fromarray((mv*(1-WG/255.)).astype('uint8')).filter(ImageFilter.GaussianBlur(.7));
    LG=dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1));import os;O=[]
    for n,(i,j) in LG.items():x,y=(i-1.5)*D,-(j-1.5)*D;O.append(((x-y),n,600+(x+y)*.7071*E,470+(x-y)*.35355*E))
    for _,n,x,y in sorted(O):
        f=n=='festung';s=(9.4*.92 if f else 7.7)*E*Kf;dy=(2.75*.92 if f else 1.95)*.866*E*Kf;W=[P+f'hd/{n}_{k}.webp' for k in(5,4,3)]+[P+f'{n}_{k}.webp' for k in(5,4,3)];W=[w for w in W if os.path.exists(w)]
        if not W:print('fehlt',n);continue
        p=Image.open(W[0]).convert('RGBA').resize((round(s*S),)*2,Image.LANCZOS);im.alpha_composite(p,(max(0,round((x-s/2)*S)),max(0,round((y-dy-s/2)*S))))
    a=np.array(v);a[...,3]=(a[...,3]*(np.array(mv)/255.)).astype('uint8');im.alpha_composite(Image.fromarray(a));im.convert('RGB').save(aus,quality=91)
