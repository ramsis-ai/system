# Schattenjäger in 3D mit fünf Rüstungen: python held.py 1,2,3,4,5 <Proben> <Breite> [t]   Blickrichtung -y, Ausgabe t_held<stufe>.png
import sys;from tiere3 import *
HAUT=dict(c='#e8b48c');A3=lambda *p:V(p)
POSE=dict(huL=(.25,.0,1.95),knL=(.5,-.5,1.2),anL=(.62,-.45,.36),zeL=(.74,-.88,.13),huR=(-.25,.04,1.95),knR=(-.6,.0,1.17),anR=(-.88,.46,.36),zeR=(-1.06,.14,.13),scL=(.6,-.02,3.04),elL=(1.0,-.2,2.5),haL=(.92,-.78,2.72),scR=(-.6,.02,3.04),elR=(-1.05,.28,2.52),haR=(-1.28,-.08,2.06),becken=(0,.02,2.0),brust=(0,-.05,2.8),hals=(0,-.08,3.22),kopf=(0,-.16,3.78),sw=(-.62,-.62,-.42))
def klinge(par,M,L,b,m,rand,griff,par_m,art=0):# Schwert: 0 Dolch, 1 Eisen, 2 Goldklinge, 3 Kristall, 4 Schatten;  Klinge zeigt nach +z
    e=leer(M,par);rohr([(0,0,-.3),(0,0,.06)],.05,griff,9,e,None,1);[torus(.052,.012,par_m,e,T(0,0,z),14,5) for z in(-.24,-.16,-.08)];kugel((0,0,-.35),.075,par_m,e,n=12)
    if art==0:P_=[(-b,.12),(-b*.95,L*.72),(0,L),(b*.95,L*.72),(b,.12)];pw=[(-.2,.06),(-.2,.13),(.2,.13),(.2,.06)]
    elif art==1:P_=[(-b,.14),(-b*.92,L*.86),(0,L),(b*.92,L*.86),(b,.14)];pw=[(-.36,.1),(-.34,.18),(.34,.18),(.36,.1),(.12,.04),(-.12,.04)]
    elif art==2:P_=[(-b*.8,.14),(-b*.7,L*.4),(-b*1.1,L*.72),(0,L),(b*1.1,L*.72),(b*.7,L*.4),(b*.8,.14)];pw=[(-.46,.32),(-.3,.12),(-.1,.03),(.1,.03),(.3,.12),(.46,.32),(.2,.2),(-.2,.2)]
    elif art==3:P_=[(-b*.7,.12),(-b*1.25,L*.3),(-b*.8,L*.45),(-b*1.05,L*.68),(0,L),(b*.95,L*.62),(b*.7,L*.4),(b*1.2,L*.22),(b*.7,.12)];pw=[(-.4,.02),(-.24,.2),(.24,.2),(.4,.02),(0,.0)]
    else:P_=[(-b*.6,.12),(-b*1.5,L*.18),(-b*.7,L*.3),(-b*1.0,L*.62),(-b*.2,L*1.0),(b*.7,L*.66),(b*.85,L*.4),(b*1.7,L*.26),(b*.8,L*.16),(b*.6,.12)];pw=[(-.42,.34),(-.3,.05),(0,-.02),(.3,.05),(.42,.34),(.16,.17),(-.16,.17)]
    platte2d(P_,.06,m,.018,e);mx=sum(p[0] for p in P_)/len(P_);platte2d([(mx+(x-mx)*.42,.14+(z-.14)*.86) for x,z in P_],.075,rand,.004,e);platte2d(pw,.12,par_m,.02,e);return e
RITT=dict(POSE,huL=(.27,.0,1.95),knL=(.98,-.62,1.5),anL=(1.12,-.22,.72),zeL=(1.16,-.66,.52),huR=(-.27,.0,1.95),knR=(-.98,-.62,1.5),anR=(-1.12,-.22,.72),zeR=(-1.16,-.66,.52),elL=(.86,-.38,2.42),haL=(.3,-.98,2.38),elR=(-1.12,.02,2.75),haR=(-1.35,-.42,3.2),sw=(-.5,.18,.95))
def held(st,umhang=None,ritt=False):
    S(20+st);D=RITT if ritt else POSE;q=st-1
    haut=mat('#e6ae86',0,.55,.1,8,.1,'#ffe0c8',.3,'#8a4a30',.05);haar=mat('#16161f',0,.42,.2,9,.3,'#5a6288',.6,'#000000',.12);anz=mat(('#3a332e','#2b3040','#23232c','#1a2a4a','#150f20')[q],0,.7,.35,9,.3,('#9a8a78','#7a88a8','#80809a','#6a90d0','#7a5ab0')[q],.6,'#050508',.12)
    pl=(mat('#7a4a28',0,.62,.35,7,.5,'#e0a470',.65,'#1c0c04',.16),mat('#8a929e',.8,.32,.15,7,.85,'#ffffff',.65,'#0c0e14',.12),mat('#2b2c36',.55,.34,.15,7,.8,'#a0a4c0',.6,'#040406',.1),mat('#2f62b4',.35,.24,.2,6,.8,'#c0ecff',.55,'#061430',.12,coat=.5),mat('#231a36',.45,.28,.15,6,.85,'#a88ae8',.6,'#020106',.12,coat=.4))[q]
    ka=(mat('#a8743c',.1,.5,.3,7,.5,'#ffd8a0',.5,'#2a1206',.12),mat('#5a6474',.8,.35,.15,7,.8,'#e8f0ff',.6,'#080a10',.1),dgold,leucht('#34b4ff',1.45,'#8ae4ff'),leucht('#8636ff',1.5,'#b274ff'))[q];gl=(leucht('#5ab8ff',2.0,'#d0f0ff'),leucht('#5ab8ff',2.0,'#d0f0ff'),leucht('#ffc040',2.0,'#fff0b0'),leucht('#5cd8ff',2.2,'#e8fcff'),leucht('#b060ff',2.4,'#f0dcff'))[q]
    um=mat(umhang or('#5a4630','#8a1f2a','#1c2f6a','#14407c','#1c0f30')[q],0,.8,.4,7,.25,('#c0a078','#ff8a80','#8aa8ff','#8ad0ff','#a070ff')[q],.5,'#040408',.14);kl=(mat('#c8ced8',.9,.22,.1,7,.7,'#ffffff',.4,'#303848',.06),mat('#d4dae4',.9,.2,.1,7,.7,'#ffffff',.4,'#303848',.06),mat('#e8e0d0',.85,.22,.1,7,.7,'#ffffff',.4,'#5a4418',.06),mat('#8adcff',.1,.12,.1,5,.6,'#ffffff',.4,'#1a5a9a',.06,emi='#5cc8ff',es=.6,coat=.6),mat('#2a1a48',.5,.2,.1,5,.7,'#c8a0ff',.5,'#050210',.06,emi='#7a30ff',es=.35))[q]
    fl=[vflamm('#ffffff','#b45cff','#5a18e0',1.6),vflamm('#f0d8ff','#8a34ff','#3a0ab8',1.5)] if st==5 else [vflamm('#ffffff','#8adcff','#2a7af0',1.6),vflamm('#e8fcff','#5cc0ff','#1a50d0',1.5)] if st!=3 else [vflamm('#ffffe0','#ffd050','#f08a10',1.5),vflamm('#fff0b0','#ffb030','#d86a08',1.5)]
    KD=.0135 if st<4 else .0115;r=leer();held.wurzel=r;lo,hi=(-1.75,-1.3,-.03),(1.4,1.1,4.4);h=.019;f=Feld()
    K=lambda a,b,ra,rb,k=.1:f.k(D[a] if isinstance(a,str) else a,D[b] if isinstance(b,str) else b,ra,rb,k,0,0)
    f.e((0,-.03,2.86),(.5,.33,.42),k=.12,mir=0);f.e((.24,-.2,2.95),(.25,.17,.2),k=.1);K('becken',(0,-.02,2.6),.33,.33,.15);f.e((0,.03,2.02),(.38,.3,.24),k=.12,mir=0);K((0,-.03,3.1),(0,-.1,3.4),.17,.15,.1)
    for s in'LR':
        K('hu'+s,'kn'+s,.25,.17,.12);K('kn'+s,'an'+s,.18,.125,.08);a,z=V(D['an'+s]),V(D['ze'+s]);f.k((a.x,a.y,z.z+.07),tuple(z),.14,.115,.08,0,0);K('sc'+s,'el'+s,.2,.135,.14);K('el'+s,'ha'+s,.14,.095,.06)
        c=V(D['kn'+s]).lerp(V(D['an'+s]),.35)+V((0,.07,0));f.e(tuple(c),(.17,.18,.28),k=.1,mir=0)
    g=f.gitter(lo,hi,h);f.netz(lo,hi,h,anz,g,par=r)
    # Hände
    for s,o in(('L',1),('R',-1)):
        c=V(D['ha'+s]);d=(c-V(D['el'+s])).normalized();hm=(haut,pl,pl,pl,pl)[q] if st>1 else haut;kugel(tuple(c+d*.06),.125,hm,r,(1,1,.95),14)
        if s=='L':[rohr([tuple(c+d*.1+V((x*.7,0,.03))),tuple(c+d*.2+V((x*1.3,-.06,.12))),tuple(c+d*.18+V((x*1.5,-.1,.24)))],lambda t:.038*(1-t*.4),hm,7,r) for x in(-.09,-.03,.03,.09)]
    # Kopf
    k=Feld();k.e((0,-.13,3.84),(.36,.39,.4),k=.1,mir=0);k.k((0,-.2,3.64),(0,-.33,3.535),.25,.15,.12,0,0);k.e((.17,-.33,3.68),(.13,.12,.12),k=.1);k.k((0,-.5,3.79),(0,-.555,3.7),.03,.05,.05,0,0);k.e((.36,-.1,3.74),(.05,.08,.1),k=.04);k.e((.15,-.52,3.815),(.09,.06,.05),k=.05,op=1);k.k((0,-.1,3.1),(0,-.12,3.6),.15,.15,.08,0,0);lk,hk=(-.6,-.8,3.2),(.6,.5,4.5);gk=k.gitter(lk,hk,.014);k.netz(lk,hk,.014,haut,gk,par=r)
    for o in(-1,1):
        nur(kugel((o*.15,-.475,3.805),.062,gl,r,(1.15,.5,.62),16));kugel((o*.145,-.505,3.805),.03,leucht('#ffffff',2.2),r,(1,.4,1),10);rohr([(o*.05,-.535,3.865),(o*.15,-.53,3.905),(o*.26,-.44,3.895)],lambda t:.026-.012*t,haar,7,r)
    rohr([(-.075,-.505,3.575),(0,-.525,3.567),(.085,-.5,3.585)],.011,mat('#8a4434',0,.6,var=0),6,r)
    a=Feld();a.b((0,.05,4.15),(1.2,1.0,.62),(-.32,0,0),.05,0,0,0);k.netz(lk,hk,.014,haar,np.maximum(np.maximum(gk-.05,a.gitter(lk,hk,.014)),-(gk+.05)),par=r)
    str_=lambda p,d,l,w,u=.12:(lambda p,d:rohr([tuple(p),tuple(p+d*l*.5+V((0,0,u*l))),tuple(p+d*l+V((0,0,-u*l*.4)))],lambda t:w*(1-t)**.75+.004,haar,7,r,None,5,.62))(V(p),V(d).normalized())
    for i in range(76):# Haarsträhnen vom Wirbel nach außen
        w=U(0,2*pi);e_=U(.12,1.25);p=V((.36*sin(e_)*cos(w),-.1+.39*sin(e_)*sin(w),3.86+.4*cos(e_)));n_=V((cos(w)*sin(e_),sin(w)*sin(e_),cos(e_)))
        if p.y<-.32 and p.z<4.05:continue
        str_(p,n_*.75+V((.25,.35,.15 if p.z>4.05 else -.75)),U(.26,.42),U(.05,.075))
    for i,x in enumerate((-.27,-.17,-.07,.05,.15,.25,.31)):str_((x,-.36-.08*(1-abs(x)*3),4.12-.12*abs(x)),(x*.9-.25,-.45,-.75-.35*abs(x)),(.38,.36,.34,.3,.26,.3,.36)[i],.06,.16)
    # Rüstung
    R=lambda c,d_,rot=(0,0,0),d=.07,m=pl,kk=ka,kd=KD,mir=0:(lambda a:ruest(r,g,a.b(c,d_,rot,.05,0,0,mir),lo,hi,h,m,kk,d,kd))(Feld());band=lambda a,b,t0,t1,d,w=.62:(lambda p,q_:(lambda c,l,M:(lambda F:(F._a(2,0,0,False,Matrix.Translation(c)@M,[w/2,w/2,l/2,.04]),ruest(r,g,F,lo,hi,h,pl,ka,d,KD)))(Feld()))((p+q_)/2,(q_-p).length,(q_-p).to_track_quat('Z','Y').to_matrix().to_4x4()))(V(D[a]).lerp(V(D[b]),t0),V(D[a]).lerp(V(D[b]),t1))
    R((0,0,2.88),(1.02,1.3,.66),d=(.05,.075,.085,.09,.09)[q]);R((0,0,2.42),(1.0,1.3,.17),d=(.03,.055,.06,.065,.065)[q])
    if st>1:R((0,0,2.26),(1.0,1.3,.1),d=.045)
    R((0,0,2.12),(1.1,1.3,.13),d=.1,m=leder,kk=ka if st<4 else dgold);platte2d([(-.11,-.1),(-.13,.06),(0,.12),(.13,.06),(.11,-.1),(0,-.14)],.07,ka if st in(1,2) else dgold,.02,r,T(0,-.41,2.13));(kugel((0,-.45,2.13),.055,gl,r,(1,.5,1),12) if st>2 else 0)
    for s in'LR':
        band('kn'+s,'an'+s,.12,.98,(.05,.07,.075,.075,.08)[q]);band('el'+s,'ha'+s,.18,.86,(.04,.06,.065,.07,.07)[q],.5)
        if st>1:kp=V(D['kn'+s]);v_=V((.1 if s=='L' else -.12,-1,.1)).normalized();platte2d([(-.13,-.12),(-.15,.05),(0,.2),(.15,.05),(.13,-.12),(0,-.2)],.1,pl if st<3 else ka if st==3 else pl,.03,r,Matrix.Translation(kp+v_*.17)@T(rz=.1 if s=='L' else -.12));(band('hu'+s,'kn'+s,.3,.78,.05,.7))
        a_=V(D['an'+s]);F=Feld();F.b((a_.x,(a_.y+D['ze'+s][1])/2-.05,D['ze'+s][2]),(.55,1.3,.42),(0,0,0),.04,0,0,0);ruest(r,g,F,lo,hi,h,leder if st<2 else pl,ka,.035,.008)
    # Schulterstücke
    for o,s in((1,'L'),(-1,'R')):
        e=leer(T(o*.68,0,3.12,0,o*.42,0),r)
        if st==1:drehk([(.3,-.1),(.31,.0),(.24,.12),(1e-4,.19)],pl,22,.012,e);torus(.305,.02,ka,e,T(0,0,-.06),26,6);[kugel((.25*cos(w),.25*sin(w),.09),.022,ka,e,n=8) for w in np.arange(0,6.2,.8)]
        elif st==2:[drehk([(.36-.05*i,-.16+.12*i),(.37-.05*i,-.04+.12*i),(.29-.05*i,.09+.12*i),(1e-4,.16+.12*i)],pl,26,.012,e) for i in range(3)];[torus(.365-.05*i,.02,ka,e,T(0,0,-.1+.12*i),28,6) for i in range(3)]
        elif st==3:
            for i in range(3):M_=T(o*(.14-.13*i),0,-.14+.13*i,0,-o*.1*i,0);drehk([(.4-.06*i,-.1),(.42-.06*i,.0),(.32-.06*i,.12),(1e-4,.18)],pl,26,.012,e,M_);torus(.415-.06*i,.028,ka,e,M_@T(0,0,-.03),30,7)
            [horn_((o*.02,y,.24),(o*.22,y*1.6,.46),(o*.2,y*2.2,.78),.075,e,dgold) for y in(-.12,.12)];kugel((0,-.0,.32),.09,gl,e,n=14)
        elif st==4:
            for i in range(2):drehk([(.38-.08*i,-.14+.15*i),(.4-.08*i,-.02+.15*i),(.3-.08*i,.12+.15*i),(1e-4,.18+.15*i)],pl,7,.02,e,None,False);torus(.4-.08*i,.02,ka,e,T(0,0,-.08+.15*i),28,6)
            for j,(x,y,l,w_) in enumerate(((.05,0,.85,.0),(.2,-.14,.55,.35),(.2,.15,.6,.35),(-.08,-.12,.42,-.2),(.32,.02,.45,.7))):kristall((o*x,y,.12),.1 if l>.5 else .075,l,ka if j%2 else mat('#7ad0ff',.0,.1,.1,5,.6,'#ffffff',.4,'#1a5a9a',.05,emi='#4ac0ff',es=.5,coat=.7),e,(y*-1.2,o*w_,0),6,.42)
        else:
            for i in range(3):M_=T(o*(.16-.14*i),0,-.15+.14*i,0,-o*.12*i,0);drehk([(.4-.06*i,-.1),(.44-.06*i,.0),(.3-.06*i,.1),(1e-4,.16)],pl,8,.02,e,M_,False);torus(.42-.06*i,.018,ka,e,M_@T(0,0,-.02),8,6)
            [horn_((o*(.1+.12*i),y,.1-.05*i),(o*(.42+.1*i),y*1.3,.3-.05*i),(o*(.58+.1*i),y*1.6,.72-.12*i),.1,e,pl,None) for i,y in((0,-.12),(0,.12),(1,0))];[flz(e,(o*U(.0,.25),U(-.18,.18),.2),(o*U(.1,.5),U(-.1,.45),U(.55,1.0)),U(.06,.1),fl[j%2],.2) for j in range(12)]
    # Brustschmuck je Stufe
    y0=-.46
    if st==1:[rohr([(.42*o,-.3,3.16),(.12*o,-.46,2.8),(-.3*o,-.4,2.45)],.04,leder,7,r,None,5,.5) for o in(1,)];S(5);fe=Feld();fe.kette([(-.42,.05,3.2,.12),(-.2,-.28,3.18,.1),(.2,-.28,3.18,.1),(.42,.05,3.2,.12),(.0,.28,3.28,.13),(-.42,.05,3.2,.12)],.06,0);l_,h_=(-.75,-.6,2.95),(.75,.6,3.55);fell(r,fe.gitter(l_,h_,.03),l_,.03,lambda x,y,z:.2,mat('#8a7458',0,.8,.3,7,.3,'#e8d4b0',.6,'#2a1a0c',.15),700,seed=3,zug=lambda x,y,z:(np.sign(x)*.5,-.2 if y<0 else .5,-1))
    if st==2:platte2d([(-.02,-.3),(-.05,.2),(.05,.2),(.02,-.3)],.05,ka,.01,r,T(0,y0-.02,2.9));fe=Feld();fe.kette([(-.3,.0,3.24,.11),(-.16,-.3,3.2,.11),(.16,-.3,3.2,.11),(.3,.0,3.24,.11),(0,.22,3.28,.12),(-.3,0,3.24,.11)],.08,0);fe.netz((-.6,-.55,3.0),(.6,.5,3.5),.018,um,par=r);rohr([(.1,-.38,3.18),(.2,-.5,2.95),(.16,-.52,2.62)],lambda t:.1+.03*t,um,9,r,None,6,.4)
    if st==3:e=leer(T(0,y0-.03,2.92),r);drehk([(.13,-.03),(.14,.02),(1e-4,.05)],dgold,24,.01,e,T(0,0,0,pi/2,0,0));[platte2d([(-.03,.14),(0,.3 if i%2 else .23),(.03,.14)],.04,dgold,.005,e,T(0,0,0,0,i*pi/6,0)) for i in range(12)];kugel((0,-.05,0),.07,gl,e,(1,.6,1),14)
    if st==4:kristall((0,y0+.02,2.78),.1,.36,ka,r,(.12,0,0),6,.45);[kristall((o*.15,y0+.05,2.86),.06,.24,ka,r,(.12,o*.5,0),6,.45) for o in(-1,1)]
    if st==5:e=leer(T(0,y0-.02,2.88,.08,0,0),r);platte2d([(0,-.3),(-.1,-.05),(-.24,.16),(-.1,.1),(0,.2),(.1,.1),(.24,.16),(.1,-.05)],.05,ka,.008,e);kugel((0,-.04,.02),.055,gl,e,(1,.6,1),12);[horn_((o*.3,-.3,3.92),(o*.52,-.2,4.12),(o*.5,-.02,4.5),.065,r,pl) for o in(-1,1)];a=Feld();a.b((0,-.36,3.96),(.9,.5,.09),(.25,0,0),.02,0,0,0);k.netz(lk,hk,.014,ka,np.maximum(np.maximum(gk-.075,a.gitter(lk,hk,.014)),-(gk+.05)),par=r)
    if st>=3 and not ritt:# Rockplatten
        for j,(w,l) in enumerate(((-.95,.78),(-.4,.62),(.4,.62),(.95,.78),(1.7,.9),(-1.7,.9))):p=V((.4*sin(w),-.36*cos(w),2.08));M_=Matrix.Translation(p)@T(0,0,0,-.32 if abs(w)<1.2 else -.2,0,w);platte2d([(-.17,0),(-.21,-l*.7),(0,-l),(.21,-l*.7),(.17,0)],.05,pl,.015,r,M_);platte2d([(-.03,-.06),(-.05,-l*.66),(0,-l*.84),(.05,-l*.66),(.03,-.06)],.064,ka,.004,r,M_)
    # Umhang
    n,m_=26,18;v=[];B_=(.62,1.05,1.5,1.65,1.8)[q];LZ=(1.5,2.0,2.55,2.6,2.75)[q]
    for i in range(m_+1):
        t=i/m_
        for j in range(n+1):
            s=-1+2*j/n;b=(.52+B_*t**1.15*.62);x=s*b-.3*t*t;y=.24+.12*(1-s*s)*(1-t)+t**1.2*(1.05-.28*s*s)+.09*t*sin(s*9+t*3)-.2*abs(s)**3*(1-t);z=3.24-LZ*t+.45*t*t*(.6+.4*s)+.05*t*sin(s*7+2)-.1*abs(s)*(1-t);v.append((x,y+(1.05*t if ritt else 0),z+(LZ*t*.42+.12*sin(t*6+s*2)*t if ritt else 0)))
    o_=Netz().add(v,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(m_) for j in range(n)]).ob(um,0,1,True,r);md=o_.modifiers.new('d','SOLIDIFY');md.thickness=.035
    if st>=3:rohr([v[m_*(n+1)+j] for j in range(n+1)],.032,ka,7,r,None,2);[rohr([v[i*(n+1)+c] for i in range(m_+1)],.028,ka,7,r,None,2) for c in(0,n)]
    if st==5:[flz(r,v[m_*(n+1)+(j*3)%(n+1)],tuple(V(v[m_*(n+1)+(j*3)%(n+1)])+V((U(-.25,.25),U(.2,.6),U(-.15,.4)))),U(.08,.14),fl[j%2],.2) for j in range(22)]
    [kugel((o*.42,-.24,3.22),.075,dgold if st>2 else ka,r,n=12) for o in(-1,1)]
    # Waffe, linke Hand
    c=V(D['haR'])+(V(D['haR'])-V(D['elR'])).normalized()*.07;Q=V(D['sw']).normalized().to_track_quat('Z','X').to_matrix().to_4x4();klinge(r,Matrix.Translation(c)@Q@T(rz=pi/2 if 0 else .9),(1.0,1.75,1.95,2.0,1.9)[q],(.085,.1,.12,.12,.12)[q],kl,(mat('#8a94a4',.9,.3,var=0),mat('#9aa6b8',.9,.25,var=0),dgold,ka,gl)[q],leder,(ka,ka,dgold,ka,pl)[q],q)
    c=V(D['haL'])+V((0,-.12,.34))
    if ritt:rohr([(.3,-.98,2.38),(.12,-1.5,2.2),(0,-2.1,2.15)],.025,leder,6,r)
    elif st==5:Q=V((.42,-.2,-.88)).normalized().to_track_quat('Z','X').to_matrix().to_4x4();klinge(r,Matrix.Translation(V(D['haL'])+V((0,-.06,.05)))@Q@T(rz=.8),1.35,.11,kl,gl,leder,pl,4)
    else:nur(kugel(tuple(c),(.07,.1,.13,.15)[q],gl,r,n=18));[flz(r,tuple(c+V((U(-.08,.08),U(-.08,.08),-.05))),tuple(c+V((U(-.2,.2),U(-.15,.2),U(.2,.5)*(.6+.2*q)))),U(.04,.07)*(.8+.15*q),fl[j%2],.2) for j in range(5+3*q)]
    return dict(ziel=(-.1,.05,2.18),breite=5.9)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=held(int(w));o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3658',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_held{w}.png',richt=(4.5,-10,2.6),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(-.5,-1,1.1),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
