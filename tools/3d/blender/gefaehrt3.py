# Dampfross: gepanzertes Dampf-Dreirad. python gefaehrt3.py <Proben> <Breite> [ohne]
import sys;from tierkit import *
def gefaehrt3():
    T_=Tier((-1,-1,-1),(1,1,1),.05,81);r,m=T_.r,T_.m;ms=buckel(mat('#7e5c2a',.95,.36,.25,9,.8,'#e8c480',.8,'#140a02',.24),18,.08);ku=buckel(mat('#7a4430',.95,.40,.25,8,.7,'#d89a78',.75,'#120602',.30),16,.10);ei=m['dunkel'];st_=m['stahl'];hz=mat('#4a2c18',0,.55,.6,5,.7,'#a87a4c',.7,'#0c0502',.24);le=m['led'];gl=leucht('#ff8a24',3.2,'#fff0c0');gls=mat('#ffd890',0,.05,0,5,0,None,0,var=0,coat=1,emi='#ffb040',es=1.2)
    niete=lambda P,q=.022,mm=None:kugeln([tuple(p) for p in P],q,mm or ms,r,9)
    def zyl(M,R0,L,mm,n=48,bev=.012,flach=False):return drehk([(1e-4,-L/2),(R0,-L/2),(R0,L/2),(1e-4,L/2)],mm,n,bev,r,M,not flach)
    def ring(M,R0,q,mm,n=56):return torus(R0,q,mm,r,M,n,9)
    X90=T(0,0,0,0,pi/2,0);Y90=T(0,0,0,pi/2,0,0)
    def rad(x,y,z,R0,b,sp,stachel=False,seite=1):# Speichenrad, Achse entlang x
        M=T(x,y,z)@X90;drehk([(R0-.13,-b*.5),(R0-.02,-b*.5),(R0+.015,-b*.36),(R0+.015,b*.36),(R0-.02,b*.5),(R0-.13,b*.5)],ei,72,.01,r,M,True,False,False);drehk([(R0-.13,b*.5),(R0-.13,-b*.5)],ei,72,0,r,M,True,False,False);drehk([(R0-.20,-b*.36),(R0-.12,-b*.36),(R0-.12,b*.36),(R0-.20,b*.36),(R0-.20,-b*.36)],hz,72,.008,r,M,True,False,False)
        for i in range(sp):a=i*2*pi/sp;p=V((x,y+.18*cos(a),z+.18*sin(a)));q=V((x,y+(R0-.18)*cos(a),z+(R0-.18)*sin(a)));d=(q-p);Q=d.to_track_quat('Z','X').to_matrix().to_4x4();drehk([(.046,0),(.034,d.length*.12),(.030,d.length*.5),(.040,d.length*.88),(.052,d.length)],hz,12,0,r,Matrix.Translation(p)@Q);torus(.043,.012,ms,r,Matrix.Translation(p.lerp(q,.12))@Q,14,6)
        zyl(M,.20,b*1.5,ei);zyl(M,.13,b*2.1,ms);ring(M@T(0,0,seite*b*.76),.17,.022,ms);kugel((x+seite*b*1.1,y,z),.10,ms,r,(1,1,1),20)
        n=22
        niete([(x+s*b*.51,y+(R0-.075)*cos(a),z+(R0-.075)*sin(a)) for a in np.arange(n)*2*pi/n for s in(-1,1)],.020)
        if stachel:[horn_((x+dx,y+(R0)*cos(a),z+R0*sin(a)),(x+dx,y+(R0+.07)*cos(a),z+(R0+.07)*sin(a)),(x+dx,y+(R0+.15)*cos(a),z+(R0+.15)*sin(a)),.055,r,st_) for i,a in enumerate(np.arange(20)*pi/10) for dx in((-b*.25,b*.25) if i%2 else (0,))]
        else:[Netz().box((0,0,0),(b*.95,.06,.045),T(x,y+(R0+.02)*cos(a),z+(R0+.02)*sin(a),a-pi/2,0,0)).ob(ei,.01,2,True,r) for a in np.arange(26)*2*pi/26]
    zr=[]
    def zahnrad(M,R0,z,d,mm,loch=5):
        P=[];vor=set(bpy.data.objects)
        for i in range(z):
            for u,q in((-.30,1),(-.17,1.13),(.17,1.13),(.30,1)):a=(i+u)*2*pi/z;P.append((R0*q*cos(a),R0*q*sin(a)))
        Netz().prisma(P,-d/2,d/2).ob(mm,.008,2,True,r,M);drehk([(R0*.62,-d*.62),(R0*.86,-d*.62),(R0*.86,d*.62),(R0*.62,d*.62)],ei,40,.006,r,M,True,False,False);zyl(M,R0*.24,d*1.9,ei,24);niete([tuple(M@V((R0*.44*cos(a),R0*.44*sin(a),d*.6))) for a in np.arange(loch)*2*pi/loch],R0*.075)
        e_=leer(M,r);e_['kn']=f'zr{len(zr)}';zr.append(e_)
        for o in set(bpy.data.objects)-vor-{e_}:o.parent=e_;o.matrix_parent_inverse=Matrix(M).inverted()
    rad(1.22,1.45,1.22,1.18,.24,12,False,1);rad(-1.22,1.45,1.22,1.18,.24,12,False,-1);rad(0,-2.25,1.02,1.0,.34,10,True,1);zyl(T(0,1.45,1.22)@X90,.07,2.7,ei)
    # Rahmen
    for k in(-1,1):
        rohr([(k*.62,1.95,1.25),(k*.62,1.0,1.18),(k*.58,.1,1.02),(k*.45,-.75,1.22),(k*.22,-1.28,2.0),(k*.10,-1.42,2.45)],.075,ei,14,r,None,8);rohr([(k*.60,1.9,1.62),(k*.60,.9,1.6),(k*.52,.05,1.45),(k*.36,-.80,1.70)],.045,ms,12,r,None,8)
        [(rohr([(k*.60,y,1.18+.0*y),(k*.60,y+.1,1.60)],.035,ei,8,r,None,1)) for y in(1.7,1.0,.35)]
        # Gabel mit Federn
        rohr([(k*.24,-1.45,2.52),(k*.27,-1.72,1.95),(k*.27,-2.02,1.45),(k*.27,-2.25,1.02)],.062,ms,14,r,None,8);A=V((k*.36,-1.66,2.05));C=V((k*.36,-2.12,1.18));d=C-A;Q=d.to_track_quat('Z','X').to_matrix().to_4x4();rohr([tuple(A),tuple(C)],.03,st_,10,r,None,1);rohr([tuple(Matrix.Translation(A)@Q@V((.07*cos(a),.07*sin(a),d.length*(.12+.6*a/(2*pi*8))))) for a in np.linspace(0,2*pi*8,130)],.014,ei,6,r,None,1);zyl(T(k*.30,-2.25,1.02)@X90,.11,.14,ei,24);zyl(Matrix.Translation(A)@Q,.055,.14,ms,20);zyl(Matrix.Translation(C)@Q,.055,.14,ms,20)
    zyl(T(0,-1.47,2.5,.32,0,0),.13,.50,ei,28);ring(T(0,-1.42,2.70,.32,0,0),.135,.022,ms);ring(T(0,-1.52,2.32,.32,0,0),.135,.022,ms);zyl(T(0,-1.50,2.60,.32,0,0)@X90,.055,.66,ms,20)
    # Rammschild: Drachenschädel aus Messing am Bug
    f=Feld();f.k((0,.12,0),(0,-.62,-.12),.26,.13,.1,0,0);f.k((.13,-.28,.13),(.30,.12,.22),.06,.09,.06);f.e((.18,-.12,.05),(.09,.09,.06),k=.02,op=1);f.k((0,.05,-.20),(0,-.52,-.32),.14,.07,.08,0,0);f.b((0,-.45,-.19),(.4,.6,.05),(.2,0,0),.01,.02,1,0);f.e((.07,-.68,-.05),(.03,.05,.03),k=.02,op=1);MB=T(0,-1.86,2.42,.10,0,0,1.18);f.netz((-.5,-.95,-.55),(.5,.5,.5),.018,ms,None,None,r,MB);eb=leer(MB,r)
    for k in(-1,1):nur(kugel((k*.165,-.165,.055),.055,gl,eb,n=14));hornr([(k*.20,.10,.17),(k*.42,.30,.36),(k*.62,.22,.62),(k*.66,-.02,.84)],.09,st_,eb,12);hornr([(k*.24,.12,.02),(k*.46,.34,.02),(k*.60,.36,-.12)],.055,st_,eb,8);zaehne(eb,[((k*(.05+.02*i),-.60+.11*i,-.20+.0*i),(k*(.05+.02*i),-.62+.11*i,-.31),.022) for i in range(5)],m['bein'])
    # Kessel
    KM=T(0,1.32,2.12)@T(0,0,0,pi/2,0,0);kr=.66;drehk([(1e-4,-.98),(.20,-.97),(.44,-.90),(kr*.93,-.76),(kr,-.62),(kr,.62),(kr*.93,.76),(.44,.90),(.20,.97),(1e-4,.98)],ku,72,.0,r,KM)
    for y in(-.62,-.21,.21,.62):drehk([(kr+.002,-.05),(kr+.030,-.045),(kr+.030,.045),(kr+.002,.05)],ei if abs(y)>.4 else ms,72,.006,r,KM@T(0,0,y),True,False,False);niete([tuple(KM@V(((kr+.032)*cos(a),(kr+.032)*sin(a),y))) for a in np.arange(26)*2*pi/26],.021)
    niete([tuple(KM@V((.53*cos(a),.53*sin(a),s*.86))) for a in np.arange(16)*pi/8 for s in(-1,1)],.022)
    for s in(-1,1):# Feuerluke und Manometer an den Seiten
        M_=T(s*.63,1.02,2.02,0,s*pi/2,0);drehk([(.17,-.03),(.235,-.03),(.235,.05),(.19,.06),(.17,.05)],ei,36,.006,r,M_,True,False,False);nur(zyl(M_@T(0,0,-.0),.17,.03,gl,30,0));[rohr([tuple(M_@V((x,-.17*math.sqrt(max(0,1-(x/.17)**2)),.045))),tuple(M_@V((x,.17*math.sqrt(max(0,1-(x/.17)**2)),.045)))],.014,ei,8,r,None,1) for x in(-.10,-.033,.033,.10)];niete([tuple(M_@V((.212*cos(a),.212*sin(a),.058))) for a in np.arange(10)*pi/5],.016)
        M_=T(s*.60,1.72,2.36,0,s*1.05,0);drehk([(1e-4,.02),(.12,.02),(.13,.045),(.15,.05),(.155,.0),(.14,-.05)],ms,36,.004,r,M_);zyl(M_@T(0,0,.03),.118,.012,mat('#efe6d0',0,.5),30,0);rohr([tuple(M_@V((0,0,.045))),tuple(M_@V((.05,.075,.045)))],.007,mat('#7a1010',0,.4),6,r,None,1);[Netz().box((0,0,0),(.008,.022,.004),M_@T(.095*cos(a),.095*sin(a),.04,0,0,a+pi/2)).ob(ei,0,1,False,r) for a in np.arange(-.6,3.9,.45)]
        # Kolben, Pleuel, Kurbel
        zyl(T(s*.92,.12,1.22)@Y90,.17,.62,ku,36);[drehk([(.165,-.03),(.20,-.03),(.20,.03),(.165,.03)],ei,36,.006,r,T(s*.92,.12+y,1.22)@Y90,True,False,False) for y in(-.30,0,.30)];rohr([(s*.92,.40,1.22),(s*.92,.92,1.24)],.035,st_,12,r,None,1);a=.7;ku_=(s*1.0,1.45+.36*cos(a),1.22+.36*sin(a));P=[(-.05,-.05),(-.05,.05),(.05,.05),(.05,-.05)];A=V((s*.97,.90,1.24));C=V((s*1.0,*ku_[1:]));rohr([tuple(A),tuple(A.lerp(C,.5)+V((0,0,.01))),tuple(C)],lambda t:.055-.02*sin(t*pi),st_,10,r,None,5,.55);zyl(Matrix.Translation(C)@X90,.09,.12,ms,24);zyl(Matrix.Translation(A)@X90,.075,.12,ms,24);platte2d([(-.10,-.12),(-.07,.42),(.07,.42),(.10,-.12)],.06,ei,.012,r,T(s*1.02,1.45,1.22,0,0,pi/2)@T(0,0,0,0,pi/2-a,0))
        # Zahnräder
        zahnrad(T(s*.74,.62,1.62)@X90,.27,14,.07,ms);zahnrad(T(s*.74,.92,1.36+.0)@X90,.125,8,.07,st_,3);zahnrad(T(s*.78,.30,1.86)@X90,.15,9,.06,ku,4)
        # Rohre
        rohr([(s*.50,.62,2.50),(s*.72,.40,2.42),(s*.78,.15,2.05),(s*.80,.10,1.62),(s*.90,.12,1.40)],.055,ku,14,r,None,10);[torus(.062,.018,ms,r,Matrix.Translation(V(p))@V(q).to_track_quat('Z','X').to_matrix().to_4x4(),20,7) for p,q in(((s*.505,.60,2.50),(s*.4,-.5,.1)),((s*.79,.12,1.85),(0,.1,1)))];rohr([(s*.52,1.95,2.30),(s*.80,2.10,2.20),(s*.95,2.12,2.55),(s*.98,2.22,3.10),(s*1.05,2.42,3.32)],lambda t:.075+.03*(t>.92),ms,16,r,None,10);ring(T(s*1.05,2.42,3.32,-.8,0,-s*.2),.10,.02,ei,28)
        # Kotflügel, Tritt, Seitenlaterne
        P=[(1.45+1.36*cos(a),1.22+1.36*sin(a)) for a in np.linspace(.35,2.75,26)];v=[];[v.extend([(s*1.05,y,z),(s*1.22,1.45+(y-1.45)*1.03,1.22+(z-1.22)*1.03),(s*1.40,y,z)]) for y,z in P];o=Netz().add(v,[(i*3+j,i*3+j+1,(i+1)*3+j+1,(i+1)*3+j) for i in range(25) for j in range(2)]).ob(ku,0,2,True,r);o.modifiers.new('d','SOLIDIFY').thickness=.03;[rohr([tuple(np.array((s*x,y,z))) for y,z in P],.022,ms,8,r,None,2) for x in(1.04,1.41)];Netz().box((s*.86,-.42,.86),(.46,.36,.05)).ob(ei,.015,2,True,r);rohr([(s*.60,-.1,1.05),(s*.80,-.35,.88)],.03,ei,8,r,None,1)
        L_=T(s*.62,-1.18,2.42);drehk([(.02,-.20),(.12,-.17),(.135,-.13),(.135,-.11)],ms,8,.006,r,L_,flach=True);drehk([(.135,.11),(.15,.13),(.06,.23),(.02,.26)],ms,8,.006,r,L_,flach=True);drehk([(.105,-.11),(.105,.11)],gls,16,0,r,L_);[rohr([tuple(L_@V((.125*cos(a),.125*sin(a),-.12))),tuple(L_@V((.125*cos(a),.125*sin(a),.12)))],.010,ms,6,r,None,1) for a in np.arange(8)*pi/4+pi/8];rohr([(s*.62,-1.18,2.69),(s*.50,-1.24,2.72),(s*.24,-1.40,2.62)],.02,ei,7,r);punktlicht((s*.75,-1.3,2.42),5,'#ffb050',.1)
    # Schornstein
    drehk([(.30,2.70),(.33,2.76),(.24,2.86),(.185,3.1),(.17,3.6),(.175,4.05),(.23,4.16),(.30,4.36),(.33,4.42),(.29,4.44),(.24,4.36),(.13,4.10)],ei,48,.0,r,T(0,1.75,-.05),True,False,False);[ring(T(0,1.75,z-.05),R0,.025,ms,48) for z,R0 in((3.12,.195),(3.6,.182),(4.06,.19),(4.43,.31))];[horn_((.31*cos(a),1.75+.31*sin(a),4.36),(.36*cos(a),1.75+.36*sin(a),4.50),(.40*cos(a),1.75+.40*sin(a),4.68),.045,r,ms) for a in np.arange(8)*pi/4]
    drehk([(.22,2.68),(.24,2.74),(.24,2.92),(.17,3.04),(.05,3.09),(1e-4,3.10)],ms,36,0,r,T(0,1.12,0));zyl(T(0,1.12,3.14),.035,.12,ei,14);rohr([(-.12,1.12,3.20),(.12,1.12,3.20)],.028,ms,10,r,None,1)
    # Sitz: Ledersessel mit Knöpfen
    f=Feld();f.b((0,-.12,1.86),(1.02,.95,.24),(.06,0,0),.10,.05,0,0);f.b((0,.42,2.26),(1.0,.22,.86),(-.16,0,0),.09,.10,0,0);[f.k((k*.50,.30,2.12),(k*.52,-.42,2.05),.09,.075,.08,0,0) for k in(-1,1)];
    for i in range(5):
        for j in range(3):f.e((-.36+.18*i,.30,2.08+.22*j),(.022,.05,.022),k=.10,op=1,mir=0)
    for i in range(5):
        for j in range(3):f.e((-.36+.18*i,-.42+.25*j,1.99),(.022,.022,.03),k=.09,op=1,mir=0)
    f.netz((-.75,-.75,1.5),(.75,.75,2.85),.018,buckel(mat('#5a1c18',0,.42,.3,9,.6,'#c0685a',.65,'#0e0302',.18,coat=.15),45,.3,d=.008),par=r);niete([(-.36+.18*i,.300,2.08+.22*j) for i in range(5) for j in range(3)],.022);rohr([(-.50,.34,1.86),(-.50,.50,2.62),(-.25,.55,2.76),(0,.56,2.80),(.25,.55,2.76),(.50,.50,2.62),(.50,.34,1.86)],.030,ms,9,r,None,6);[rohr([(k*.40,-.1,1.76),(k*.42,-.05,1.45)],.035,ei,8,r,None,1) for k in(-1,1)]
    # Frontpanzer
    for k in(-1,1):platte2d([(-.42,-.42),(-.55,.05),(-.30,.52),(.10,.62),(.46,.40),(.52,-.05),(.25,-.45)],.035,st_,.012,r,T(k*.56,-1.02,1.62,0,k*.10,k*pi/2*1.0)@T(0,0,0,0,k*.25,0));niete([(k*.585,-1.02+k*0+y,1.62+z) for y,z in((-.40,.0),(-.25,.42),(.05,.50),(.38,.28),(.42,-.05),(.2,-.36),(-.3,-.32))],.024)
    T_.sitz=(0,-.10,2.02);T_.r=r;return T_
if __name__=='__main__':
    import time;t0=time.time();PR,W=int(sys.argv[1]),int(sys.argv[2]);T_=gefaehrt3();print('Gefährt',round(time.time()-t0),flush=True)
    if 'ohne' not in sys.argv:
        f=reiter_auf(T_.sitz,.80,breit=26,lenker=True);ms=T_.m['stahl'];H=[]
        for s in'LR':c,a,_=f.m.griff(s);c=f.sitzM@V(tuple(c));a=(f.sitzM.to_3x3()@V(tuple(a))).normalized();o=1 if s=='L' else -1;p=c-a*(-1)*.0;q0,q1=c+a*.20,c-a*.16;rohr([tuple(q0),tuple(q1)],.036,T_.m['ledd'],12,T_.r,None,1);rohr([tuple(q0),(o*.42,-1.05,float(q0.z)+.05),(o*.20,-1.36,2.86),(0,-1.42,2.80)],.032,ms,10,T_.r,None,8);kugel(tuple(q1),.055,T_.m['gold'],T_.r,n=14);rohr([tuple(q0+V((0,-.05,0))),tuple(c+V((o*.06,-.16,-.02)))],.012,ms,6,T_.r,None,1)
    else:rohr([(-.75,-.75,2.75),(-.42,-1.05,2.85),(-.2,-1.36,2.86),(0,-1.42,2.80),(.2,-1.36,2.86),(.42,-1.05,2.85),(.75,-.75,2.75)],.032,T_.m['stahl'],10,T_.r,None,8)
    zi,br=(.1,-.05,2.35),7.8;buehne('#8ab0ff',k=1.7,kalt='#a0b8e8',warm='#fff2e4');foto('dampfross.png',zi,br,PR,W,richt=(9,-10,3.0),grund=(.16,.20,.30));import feuer as FE
    geisternebel('dampfross.png',zi,br,(9,-10,3.0),70,[(0,1.75,4.40,.22,.42),(1.08,2.48,3.38,.10,.38),(-1.08,2.48,3.38,.10,.38)],FE.FEUER,h=.045,n=120,dichte=2.5,st=.8,box=((-1.9,.7,3.1),(1.9,4.6,7.0)),funken=.15,auf=2.6,rfarbe=(.42,.42,.44),rauch=9.0,rd=3.4);print(round(time.time()-t0),'s')
