# Schattenjäger, zweite Fassung mit mehr Details: python held2.py 1,2,3,4,5 <Proben> <Breite> [t] [kopf]   Ausgabe t2_held<stufe>.png
# Neu gegenüber held.py: ausmodelliertes Gesicht mit echten Augen, Haar aus rund 300 Strähnen, Hände mit Fingern, Rüstung aus einzelnen Lamellen mit Nieten, Nähten und Gravuren, die auf der Oberfläche liegen (auf())
import sys;import held;from held import *
POSE=dict(POSE,sw=(-.74,-.62,-.14),haL=(.9,-.74,2.68),elL=(1.02,-.16,2.5))
hh=.016
def fluegel(r,art,sch,gl,fl):# Schwingen als Reittier zum Tragen: feder | haut
    import tiere2,tiere3
    if art=='feder':dk=mat('#0e0b16',.1,.35,.35,9,.6,'#6a5aa0',.55,'#000000',.16,coat=.3);mi=mat('#1c1530',.1,.35,.3,9,.6,'#8a70d0',.5,'#020106',.15,coat=.3);he=mat('#33245a',.1,.35,.3,9,.6,'#b498f0',.5,'#06020e',.14,coat=.2)
    else:dk=mat('#2a1c14',0,.5,.35,9,.7,'#b08050',.7,'#060201',.14);mi=mat('#6a1a16',0,.6,.4,4,.5,'#e08a5a',.7,'#140202',.18,emi='#ff5a10',es=.1);he=mat('#a8742a',.85,.3,.2,9,.7,'#ffe0a0',.6,'#241002',.1)
    for k in(-1,1):
        Q=[V((k*.2,.42,2.95)),V((k*.95,.75,3.7)),V((k*1.75,.85,4.55)),V((k*2.05,.8,4.85))];n_=V((k*.12,-1,.1)).normalized();A_=lambda t:Q[min(2,int(t*3))].lerp(Q[min(2,int(t*3))+1],t*3-min(2,int(t*3)))
        platte2d([(-.2,-.3),(-.24,.2),(0,.34),(.24,.2),(.2,-.3),(0,-.42)],.08,sch,.02,r,T(k*.2,.42,2.9));kugel((k*.2,.36,2.95),.07,gl,r,n=12)
        if art=='feder':
            rohr([tuple(q) for q in Q],lambda t:.11*(1-t)+.04,dk,12,r);ri=lambda t:V((k*(.1+1.3*t**1.5),.12,-1.05+1.6*t**2.2));lay=lambda n,l0,l1,w,t0,t1,off,hell:[(tuple(A_(t0+(t1-t0)*i/(n-1))+n_*off),tuple(ri(t0+(t1-t0)*i/(n-1))+V((0,U(-.03,.03),U(-.04,.04)))),tuple(n_),(l0+(l1-l0)*(i/(n-1))**1.1)*U(.94,1.06),w,.1,hell*U(.9,1.1)) for i in range(n)]
            tiere2.federn(r,lay(20,1.35,2.35,.125,.06,1.0,-.03,1),dk,.78);tiere2.federn(r,lay(18,.95,1.55,.11,.06,.98,.03,1),mi,.72);tiere2.federn(r,lay(19,.55,.85,.095,.04,.97,.08,1),he,.65);tiere2.federn(r,lay(20,.28,.4,.08,.02,.96,.125,1),mi,.6)
            for i in range(9):t=.2+.8*i/8;p=A_(t)+ri(t).normalized()*(1.35+1.0*t)*.74;d=ri(t).normalized();flz(r,tuple(p),tuple(p+d*U(.25,.5)+V((U(-.1,.1),U(0,.2),U(.05,.3)))),U(.045,.08),fl[i%2],.2)
        else:
            W_=Q[2];E=Q[1];F=[(k*2.55,1.0,5.75),(k*3.1,1.35,4.55),(k*2.9,1.4,3.25),(k*2.0,1.2,2.2)];rohr([tuple(Q[0]),tuple(E)],lambda t:.12-.03*t,dk,12,r);rohr([tuple(E),tuple(W_)],lambda t:.09-.02*t,dk,12,r);[rohr([tuple(W_),tuple(W_.lerp(V(p),.5)+V((0,-.12,.18))),p],lambda t:.055*(1-t)+.012,dk,9,r) for p in F];[torus(.075,.02,he,r,Matrix.Translation(W_.lerp(V(p),.18)+V((0,-.04,.08)))@(V(p)-W_).to_track_quat('Z','X').to_matrix().to_4x4(),14,6) for p in F];horn_(tuple(W_),(k*1.72,.5,4.85),(k*1.6,.35,5.15),.075,r,he);horn_(tuple(E),(k*1.0,.45,3.85),(k*.9,.25,4.0),.06,r,he);tiere3.membran(r,k,tuple(W_),F+[(k*.6,.75,2.45),(k*.3,.5,2.75)],mi,.18,.24)
def held2(st,umhang=None,ritt=False,schwingen=None):
    S(20+st);D=dict(RITT,sw=(-.5,.18,.95)) if ritt else POSE;q=st-1;W3=lambda *a:a[q]
    haut=mat('#edb48c',0,.5,.06,22,.12,'#ffe0c8',.35,'#8a4028',.05,sub=.08);lippe=mat('#c47a60',0,.45,.05,10,0,None,.3,'#6a2418',.04);haar=[mat(c,0,.38,.15,14,.3,k,.5,'#000000',.1) for c,k in(('#12121a','#4a5276'),('#1c1c28','#6a74a0'),('#262838','#8a94c4'))]
    leder=mat('#6a4026',0,.6,.35,9,.5,'#d09a68',.7,'#160804',.16);lederd=mat('#33211a',0,.62,.35,9,.5,'#9a7458',.65,'#080302',.15);naht=mat('#e8cfa0',0,.8,0,5,0,None,0,var=.05);stahl=mat('#98a0ac',.85,.28,.12,9,.85,'#ffffff',.65,'#0c0e14',.1);stahld=mat('#565e6c',.85,.36,.15,9,.8,'#dfe8f8',.65,'#06080c',.1);gold=mat('#e2a83c',.9,.24,.1,9,.7,'#fff0b8',.6,'#3a1c04',.08);kett=mat('#6a7280',.8,.4,.5,34,.6,'#dfe8f8',.6,'#050608',.15);stoffd=mat(W3('#3f352c','#2a2f3e','#1c1c26','#16243f','#120d1c'),0,.85,.45,12,.35,W3('#a08c74','#6a7694','#6a6a8a','#5a80c0','#6a4aa0'),.65,'#040406',.14)
    pl=W3(mat('#7c4c2a',0,.55,.3,9,.55,'#e6ac78',.7,'#1a0a04',.15),stahl,mat('#24252f',.6,.3,.12,9,.85,'#a8acc8',.6,'#030305',.1),mat('#2a5cb0',.4,.22,.18,7,.85,'#c8f0ff',.55,'#051228',.12,coat=.5),mat('#1e1630',.5,.26,.14,8,.9,'#a48ae0',.6,'#020106',.12,coat=.4));pl2=W3(lederd,stahld,mat('#3a3b4a',.6,.32,.12,9,.7,'#8488a4',.6,'#050507',.1),mat('#3f78c8',.4,.24,.15,7,.7,'#9ccaf4',.5,'#0a1c3a',.1,coat=.5),mat('#362a54',.5,.28,.14,8,.75,'#8a70c8',.6,'#050210',.1,coat=.4))
    ka=W3(lederd,stahld,gold,mat('#b8d4ec',.85,.2,.08,9,.6,'#ffffff',.5,'#12304e',.06),mat('#7a56c8',.85,.22,.1,9,.7,'#d8c0ff',.5,'#12062a',.08));kx=mat('#5abcff',0,.1,.12,5,.7,'#ffffff',.4,'#1a5a9a',.05,emi='#3cb4ff',es=.7,coat=.6) if st==4 else ka;gl=W3(leucht('#4aa8f0',1.4,'#a8e0ff'),leucht('#4aa8f0',1.5,'#a8e0ff'),leucht('#ffb020',1.6,'#ffe68a'),leucht('#3cc4ff',1.9,'#c8f6ff'),leucht('#a044ff',2.0,'#dcb4ff'));niet=W3(gold,stahl,gold,gl,gl);sch=W3(stahl,gold,gold,gold,gold)
    um=mat(umhang or W3('#54432f','#84202a','#182a62','#123a74','#160c26'),0,.82,.4,9,.3,W3('#b89a74','#ff8a80','#7a98f0','#7ac8ff','#8a5af0'),.55,'#040408',.14);umi=mat(W3('#3a2e22','#4a1018','#5a1a22','#0c2044','#3a1470'),0,.85,.3,9,.2,None,.5,'#040408',.12)
    um.name='UMHANG';umi.name='UMHANG'
    kl=W3(mat('#98a0ac',.85,.28,.12,9,.85,'#ffffff',.65,'#0c0e14',.1),mat('#98a0ac',.85,.28,.12,9,.85,'#ffffff',.65,'#0c0e14',.1),mat('#e8e0d0',.85,.2,.08,9,.7,'#ffffff',.4,'#5a4418',.06),mat('#7ad0ff',.1,.1,.12,5,.7,'#ffffff',.4,'#1a5a9a',.06,emi='#4ab8ff',es=.5,coat=.6),mat('#241640',.5,.2,.1,6,.8,'#c8a0ff',.5,'#050210',.06,emi='#6a20f0',es=.25))
    kl.name='KLINGE'
    fl=W3(*[[vflamm(a,b,c,1.6),vflamm(d,e,f_,1.5)] for a,b,c,d,e,f_ in(('#ffffff','#8adcff','#2a7af0','#e8fcff','#5cc0ff','#1a50d0'),('#ffffff','#8adcff','#2a7af0','#e8fcff','#5cc0ff','#1a50d0'),('#ffffe0','#ffd050','#f08a10','#fff0b0','#ffb030','#d86a08'),('#ffffff','#8adcff','#2a7af0','#e8fcff','#5cc0ff','#1a50d0'),('#ffffff','#b45cff','#5a18e0','#f0d8ff','#8a34ff','#3a0ab8'))])
    r=leer();held2.wurzel=r;lo,hi=(-1.75,-1.35,-.03),(1.45,1.0,3.62);h=hh;f=Feld()
    K=lambda a,b,ra,rb,k=.1:f.k(D[a] if isinstance(a,str) else a,D[b] if isinstance(b,str) else b,ra,rb,k,0,0)
    f.e((0,-.02,2.88),(.5,.31,.4),k=.12,mir=0);f.e((.22,-.2,2.98),(.25,.16,.18),k=.08);f.e((.3,.16,2.95),(.24,.16,.3),k=.1);K('becken',(0,-.02,2.6),.31,.32,.15);f.e((0,.03,2.02),(.37,.29,.23),k=.12,mir=0);K((0,-.0,3.12),(0,-.06,3.42),.18,.135,.1)
    for s in'LR':
        K('hu'+s,'kn'+s,.245,.16,.12);K('kn'+s,'an'+s,.165,.11,.08);a,z=V(D['an'+s]),V(D['ze'+s]);f.k((a.x,a.y+.03,z.z+.04),tuple(z),.13,.1,.08,0,0);K('sc'+s,'el'+s,.185,.125,.14);K('el'+s,'ha'+s,.135,.085,.06);u=V(D['sc'+s]).lerp(V(D['el'+s]),.45);f.e(tuple(u),(.165,.17,.2),k=.08,mir=0)
        c=V(D['kn'+s]).lerp(V(D['an'+s]),.32)+V((0,.08,0));f.e(tuple(c),(.15,.17,.28),k=.1,mir=0)
    g=f.gitter(lo,hi,h);f.netz(lo,hi,h,W3(stoffd,kett,kett,stoffd,stoffd),g,par=r)
    def auf(P,l):# Punkte auf die Oberfläche in Höhe l legen
        P=np.array(P,np.float32).reshape(-1,3)
        for _ in range(7):e_=.004;d=f.an(P);G=np.stack([(f.an(P+np.eye(3,dtype=np.float32)[i]*e_)-f.an(P-np.eye(3,dtype=np.float32)[i]*e_)) for i in range(3)],1);G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-6;P=P-G*(d-l)[:,None]
        return P
    lin=lambda P,l,w,m,fl_=.6:rohr([tuple(p) for p in auf(P,l)],w,m,6,r,None,4 if len(P)<14 else 2,fl_)
    pkt=lambda P,l,w,m:kugeln([(*p,w) for p in auf(P,l)],w,m,r,9)
    def pl_(F,A,B,d,m=None,kk=None,kd=.0105):# Platte im Ausschnitt A..B
        A=np.maximum(np.floor((np.minimum(A,B)-np.array(lo))/h).astype(int),0);B_=np.minimum(np.ceil((np.array(B)-np.array(lo))/h).astype(int)+1,g.shape);G=g[A[0]:B_[0],A[1]:B_[1],A[2]:B_[2]];l0=np.array(lo)+A*h;s=F.gitter(tuple(l0),tuple(l0+(np.array(G.shape)-1+.25)*h),h);F.netz(l0,None,h,m or pl,np.maximum(np.maximum(G-d,s),-(G+.05)),par=r);F.netz(l0,None,h,kk or ka,np.maximum(np.maximum(G-d-.012,np.abs(s)-kd),-(G+.05)),par=r)
    def R(z0,z1,d,m=None,kk=None,x=.62,y0=-.8,y1=.8,rot=0):F=Feld();F.b((0,(y0+y1)/2,(z0+z1)/2),(2*x,y1-y0,z1-z0),(rot,0,0),.04,0,0,0);pl_(F,(-x-.1,max(y0,-.75),z0-.15),(x+.1,min(y1,.75),z1+.15),d,m,kk)
    def band(p,q_,t0,t1,d,m=None,kk=None,w=.5,vorn=None):# Schiene um ein Glied; vorn = Richtung, dann nur die Vorderseite
        p,q_=V(D[p]) if isinstance(p,str) else V(p),V(D[q_]) if isinstance(q_,str) else V(q_);a_,b_=p.lerp(q_,t0),p.lerp(q_,t1);c=(a_+b_)/2;M=(b_-a_).to_track_quat('Z','Y').to_matrix().to_4x4();F=Feld();F._a(2,0,0,False,Matrix.Translation(c)@M,[w/2,w/2,(b_-a_).length/2,.03])
        if vorn is not None:n_=V(vorn).normalized();F._a(3,2,.02,False,None,[*n_,(n_@c)+.0]) if 0 else F._a(2,2,.02,False,Matrix.Translation(c+n_*w*.42),[w*.62,w*.42,w*.9,.02])
        E=w*.75+.05;pl_(F,tuple(min(a_[i],b_[i])-E for i in range(3)),tuple(max(a_[i],b_[i])+E for i in range(3)),d,m,kk)
    def um_(p,q_,t,l,n=10,ph=0,R_=.3):# Punkte rings um ein Glied
        p,q_=V(D[p]),V(D[q_]);c=p.lerp(q_,t);ax=(q_-p).normalized();u=ax.cross(V((1,0,0))).normalized();w=ax.cross(u);return [tuple(c+(u*cos(a)+w*sin(a))*R_) for a in(ph+i*2*pi/n for i in range(n))]
    def la(p,q_,w0,P):# Linie auf einem Glied: (t, Winkel)
        p,q_=V(D[p]),V(D[q_]);ax=(q_-p).normalized();fw=V((.25 if p.x>0 else -.1,-1,0));u=(fw-ax*fw.dot(ax)).normalized();w=ax.cross(u);return [tuple(p.lerp(q_,t)+(u*cos(a+w0)+w*sin(a+w0))*.3) for t,a in P]
    # ---- Hände
    def hand(s,M,curl,spr,panz):
        e=leer(M@T(s=1.12),r);hm=stoffd if panz else haut;F=Feld();F.b((0,0,.02),(.17,.07,.17),(0,0,0),.035,0,0,0);F.e((s*.07,.02,-.02),(.05,.05,.07),k=.04,mir=0);F.netz((-.16,-.1,-.12),(.16,.12,.16),.011,hm,par=e)
        for i in range(4):
            x=-.068+.045*i;l=(.062,.072,.068,.052)[i if s<0 else 3-i];p=V((x,0,.095));w=0;L=[p]
            for j in range(3):w+=curl[j];d=V((x*spr*2.2,sin(w),cos(w)));p=p+d*l*(1,.85,.7)[j];L.append(p)
            rohr([tuple(x_) for x_ in L],lambda t:.0265-.006*t,hm,8,e,None,4)
            if panz:[Netz().box((0,0,0),(.05,.022,.052),Matrix.Translation((L[j]+L[j+1])/2+V((0,-.022*cos(sum(curl[:j+1])),.022*sin(sum(curl[:j+1])))))@T(0,0,0,-sum(curl[:j+1]))).ob(pl,.008,2,True,e) for j in range(3)];kugel((x,-.03,.1),.024,niet if st>2 else pl2,e,n=9)
        rohr([(s*.075,.02,-.02),(s*.12,.06,.04),(s*(.09 if curl[0]>.9 else .13),.1 if curl[0]>.9 else .08,.1)],lambda t:.032-.008*t,hm,8,e)
        if panz:platte2d([(-.09,-.07),(-.1,.05),(-.05,.1),(.05,.1),(.1,.05),(.09,-.07)],.03,pl,.012,e,T(0,-.045,0));platte2d([(-.03,-.04),(0,.06),(.03,-.04),(0,-.07)],.03,ka,.004,e,T(0,-.053,0))
        return e
    def rahmen(z,x):z=z.normalized();x=(x-z*x.dot(z)).normalized();y=z.cross(x);return Matrix(((x.x,y.x,z.x,0),(x.y,y.y,z.y,0),(x.z,y.z,z.z,0),(0,0,0,1)))
    hr,er=V(D['haR']),V(D['elR']);sw=V(D['sw']).normalized();zf=(hr-er).normalized();MR=Matrix.Translation(hr+zf*.05)@rahmen(zf-sw*zf.dot(sw)*.999,sw);hand(-1,MR,(1.25,1.35,.9),.0,st>1);sg=MR@V((0,.07,.115))
    hl,el=V(D['haL']),V(D['elL']);zf=(hl-el).normalized();oben=V((-.1,-.25,1));zz=(zf-oben*zf.dot(oben)*.75).normalized()
    if ritt or st==5:sl=V((.3,-.35,-.9)).normalized() if not ritt else V((1,0,0));ML=Matrix.Translation(hl+zf*.05)@rahmen(zf-sl*zf.dot(sl)*.999,sl);hand(1,ML,(1.25,1.35,.9),0,st>1);slg=ML@V((0,.07,.115))
    else:yy=oben-zz*oben.dot(zz);ML=Matrix.Translation(hl+zf*.05)@rahmen(zz,yy.normalized().cross(zz));hand(1,ML,(.12,.35,.4),.55,st>1);slg=ML@V((0,.2,.12))
    # ---- Kopf
    k=Feld();k.e((0,-.09,3.88),(.335,.375,.375),k=.1,mir=0);k.e((0,-.24,3.72),(.245,.235,.29),k=.1,mir=0);k.k((.2,-.1,3.66),(.07,-.36,3.505),.075,.07,.09);k.e((0,-.405,3.485),(.075,.06,.05),k=.06,mir=0);k.e((.165,-.355,3.735),(.085,.07,.055),k=.07);k.k((.05,-.455,3.905),(.215,-.38,3.92),.036,.03,.05);k.k((0,-.45,3.87),(0,-.545,3.715),.026,.036,.04,0,0);k.e((.034,-.515,3.702),(.024,.03,.02),k=.02)
    k.e((.128,-.488,3.822),(.066,.045,.036),k=.03,op=1);k.e((0,-.487,3.612),(.07,.03,.017),k=.014,mir=0);k.e((0,-.482,3.578),(.055,.032,.02),k=.014,mir=0);k.k((-.07,-.512,3.597),(.07,-.512,3.597),.0055,.0055,.012,1,0)
    k.e((.35,-.09,3.76),(.045,.08,.115),(-.15,0,.45),k=.02);k.e((.392,-.12,3.765),(.022,.045,.07),(-.15,0,.45),k=.012,op=1);k.k((.11,.0,3.6),(.035,-.17,3.2),.05,.035,.06);k.k((0,-.04,3.1),(0,-.06,3.6),.155,.15,.08,0,0);lk,hk=(-.5,-.72,3.12),(.5,.42,4.36);gk=k.gitter(lk,hk,.0105);k.netz(lk,hk,.0105,haut,gk,par=r)
    weiss=mat('#eef0f4',0,.2,0,5,0,None,0,var=0,coat=.5);irc=W3('#4a9ad8','#4a9ad8','#e0a030','#38c4ff','#a848ff')
    for o in(-1,1):
        c=V((o*.13,-.414,3.82));kugel(tuple(c),.066,weiss,r,n=28);kugel(tuple(c+V((0,.012,.024))),.0695,haut,r,n=28);d=V((o*.02-.05,-1,-.03)).normalized();iris=mat(irc,0,.25,0,5,0,None,0,var=.1,emi=irc,es=W3(.35,.45,.7,1.3,2.0));kugel(tuple(c+d*.0385),.037,iris,r,n=22);kugel(tuple(c+d*.0585),.0185,schwarz,r,n=16);nur(kugel(tuple(c+d*.0705+V((-.011,0,.012))),.006,leucht('#ffffff',2.2),r,n=9))
        bg=lambda a0,a1,R_,n,dz=0:[tuple(c+V((R_*sin(a)*o,-math.sqrt(max(0,R_*R_-(R_*sin(a))**2))*cos(.0),0))+V((0,0,dz*cos(a*1.25)))) for a in np.linspace(a0,a1,n)];rohr(bg(-1.15,1.2,.07,9,.034),.0125,haut,8,r);nur(rohr(bg(-1.05,1.25,.0745,9,.025),lambda t:.006+.0025*sin(t*pi),haar[0],6,r));rohr(bg(-1.1,1.2,.069,9,-.031),.0115,haut,8,r);rohr(bg(-.3,1.1,.074,7,-.024),.0025,haar[0],5,r)
        rohr([(o*.045,-.505,3.882),(o*.12,-.505,3.918),(o*.2,-.455,3.928),(o*.255,-.385,3.9)],lambda t:.017*(1-t)**.6+.004,haar[0],8,r,None,5,.5);[rohr([(o*(.05+.03*i),-.51+.008*i,3.876+.007*i),(o*(.075+.03*i),-.512+.01*i,3.905+.005*i)],lambda t:.006*(1-t)+.002,haar[1],4,r,None,1) for i in range(6)]
    kp=lambda P,l:(lambda P:[P:=P-(lambda G:G/(np.linalg.norm(G,axis=1,keepdims=True)+1e-6))(np.stack([(k.an(P+np.eye(3,dtype=np.float32)[i]*.004)-k.an(P-np.eye(3,dtype=np.float32)[i]*.004)) for i in range(3)],1))*(k.an(P)-l)[:,None] for _ in range(6)][-1])(np.array(P,np.float32))
    rohr([tuple(p) for p in kp([(-.075,-.53,3.594),(-.03,-.54,3.599),(0,-.54,3.595),(.03,-.54,3.599),(.08,-.53,3.603)],.004)],.004,mat('#5a2018',0,.6,var=0),5,r);[rohr([tuple(p) for p in kp(P,.0005)],w,lippe,6,r,None,5,.5) for P,w in(([(-.06,-.54,3.606),(-.02,-.55,3.614),(0,-.55,3.609),(.02,-.55,3.614),(.06,-.54,3.608)],.0085),([(-.045,-.54,3.582),(0,-.55,3.577),(.045,-.54,3.584)],.0085))]
    rohr([tuple(p) for p in kp([(.17,-.5,4.0),(.185,-.5,3.93),(.2,-.5,3.86),(.205,-.48,3.76),(.195,-.46,3.69)],.001)],lambda t:.0055*sin(pi*min(1,t*.96+.03))+.001,mat('#f4c4a8',0,.5,var=0),5,r)# Narbe
    # Haare
    a=Feld();a.b((0,.06,4.2),(1.2,.92,.66),(-.42,0,0),.05,0,0,0);k.netz(lk,hk,.0105,haar[0],np.maximum(np.maximum(gk-.035,a.gitter(lk,hk,.0105)),-(gk+.04)),par=r);rh=np.random.default_rng(7);cr=V((.03,.12,1)).normalized();n_=0;i=0
    while n_<430:
        i+=1;z=rh.uniform(-.42,1);w=rh.uniform(0,2*pi);s_=math.sqrt(max(0,1-z*z));n=V((s_*cos(w),s_*sin(w),z))
        if n.z<-.42 or(n.y<-.42 and n.z<.52) or(n.y<-.3 and n.z<.2):continue
        n_+=1;p=V((.345*n.x,-.09+.385*n.y,3.88+.385*n.z));weg=(n-cr*n.dot(cr));weg=weg.normalized() if weg.length>.05 else V((0,1,0));ob=max(0,n.z);d=(weg*1.0+n*(.2+.42*ob*ob)+V((-.3 if n.y<.3 else -.1,.35*ob,-.75*(1-ob)))).normalized();l=rh.uniform(.2,.3)*(1.2 if ob>.6 else 1.0)*(1.1 if n.y>.4 else .95);b=rh.uniform(.03,.05);j=V(tuple(rh.normal(0,.1,3)));d=(d+j).normalized();e2=(d+V((-.12,.1,-1.05+.5*ob))-n*.35*(1-ob)+j*.7).normalized();rohr([tuple(p-n*.02),tuple(p+d*l*.4+n*.02),tuple(p+d*l*.72+e2*l*.12),tuple(p+d*l*.8+e2*l*.5)],lambda t:b*(1-t)**.62*(1-.25*(1-min(1,t*5)))+.002,haar[0 if rh.random()<.55 else 1 if rh.random()<.75 else 2],6,r,None,4,.5)
    for i in range(26):# Stirnsträhnen, nach links gekämmt
        x=-.27+.56*i/25+rh.uniform(-.012,.012);z=4.115-.32*abs(x)**1.6;y=-.375+.5*x*x;l=rh.uniform(.2,.33)*(1.2 if x<-.05 else .85);b=rh.uniform(.02,.036);sx=-.55 if x<.12 else .35;rohr([(x+.03,y+.12,z+.04),(x+sx*l*.25,y-.12,z+.005),(x+sx*l*.6,y-.135+.25*(x+sx*l*.6)**2,z-l*.42),(x+sx*l*.8,y-.1+.45*(x+sx*l*.8)**2,z-l*.85)],lambda t:b*(1-t)**.6*(.55+.45*min(1,t*4))+.002,haar[int(rh.integers(0,3))],6,r,None,5,.45)
    # ---- Rumpf
    dB=W3(.045,.07,.08,.08,.085)
    if st==1:
        R(2.3,3.24,dB);R(2.0,2.32,dB+.02,pl,None);[lin([(x0,-.7,3.18-.0),(x0*.92,-.7,2.8),(x0*.8,-.7,2.36)],dB+.003,.009,lederd) for x0 in(-.3,.3)];[pkt([(x0*(1-.22*t)+e_,-.7,3.16-.8*t) for t in np.linspace(0,1,24)],dB+.004,.0085,naht) for x0 in(-.3,.3) for e_ in(-.028,.028)]
        lin([(0,-.7,3.2),(0,-.7,2.34)],dB+.002,.012,schwarz)
        for i in range(8):z=3.1-.1*i;[lin([(-.055*o,-.7,z),(.055*o,-.7,z-.085)],dB+.012,.009,naht,1) for o in(-1,1)];pkt([(o*.06,-.7,z) for o in(-1,1)],dB+.006,.014,gold)
        P_=[(-.46,-.25,3.12),(-.3,-.6,3.0),(-.05,-.7,2.78),(.2,-.7,2.54),(.4,-.5,2.34),(.46,-.1,2.2)];lin(P_,dB+.02,.042,lederd,.28);[pkt([(x,y,z+e_) for x,y,z in[tuple(V(P_[1]).lerp(V(P_[4]),t)) for t in np.linspace(0,1,20)]],dB+.032,.006,naht) for e_ in(-.03,.03)]
        for i,c_ in enumerate(('#e0403a','#48c860','#4a90f0')):p=V(tuple(auf([(-.2+.17*i,-.7,2.915-.165*i)],dB+.055)[0]));e=leer(Matrix.Translation(p)@T(0,0,0,0,.35,0),r);drehk([(1e-4,-.075),(.034,-.07),(.036,.03),(.018,.045),(.018,.07)],mat(c_,0,.08,0,5,0,None,0,var=0,coat=1,emi=c_,es=.5),12,.004,e);drehk([(.02,.066),(.02,.092),(1e-4,.095)],leder,10,.003,e);torus(.037,.008,gold,e,T(0,0,-.02),14,5)
    else:
        for i,(z0,z1) in enumerate(((2.22,2.33),(2.31,2.42),(2.40,2.52))):R(z0,z1,dB-.03+.007*i,pl2 if i%2 else pl)
        R(2.5,3.2,dB);R(3.16,3.31,.06,pl2);lin([(0,-.7,3.14),(0,-.75,2.9),(0,-.7,2.52)],dB+.004,W3(0,.016,.014,.012,.012),pl2 if st==2 else ka)
        [pkt([(o*x,-.7,z) for x in np.linspace(.08,.44,7)],dB+.004,.0125,niet) for o in(-1,1) for z in((2.535,) if st>2 else(2.54,3.12))]
        if st==2:[lin([(o*.04,-.7,2.58+.0),(o*.2,-.7,2.66+.0),(o*.36,-.6,2.86),(o*.4,-.45,3.06)],dB+.002,.009,stahld) for o in(-1,1)];[lin([(o*.06,-.7,2.62),(o*.2,-.7,2.71),(o*.33,-.6,2.88),(o*.36,-.5,3.05)],dB+.002,.006,stahld) for o in(-1,1)]
        else:
            sp=lambda cx,cz,R_,ph,n_,o,win=1:[(o*(cx+R_*(1-.86*t)*cos(ph+win*t*n_*2*pi)),-.7,cz+R_*(1-.86*t)*sin(ph+win*t*n_*2*pi)) for t in np.linspace(0,1,26)]
            if st==3:
                for o in(-1,1):[lin(sp(cx,cz,R_,ph,1.35,o,w_),dB+.003,.0085,gold,1) for cx,cz,R_,ph,w_ in((.27,2.99,.095,3.4,-1),(.31,2.73,.075,1.2,1),(.15,2.63,.055,0,1),(.4,2.88,.05,3.6,1))];[lin([(o*.05,-.7,2.56),(o*.18,-.7,2.6),(o*.32,-.6,2.64),(o*.4,-.5,2.8),(o*.38,-.5,3.0),(o*.24,-.6,3.1)],dB+.002,.0065,gold,1)]
            else:# Runenlinien
                for o in(-1,1):[lin([(o*x,-.7,z) for x,z in P_],dB+.003,.0075,gl,1) for P_ in(((.09,2.58),(.17,2.66),(.17,2.76),(.28,2.86),(.28,3.04)),((.24,2.58),(.32,2.66),(.32,2.78),(.4,2.86)),((.1,2.72),(.1,2.62)))];pkt([(o*x,-.7,z) for x,z in((.28,3.04),(.4,2.86),(.1,2.72))],dB+.005,.017,gl)
    # Gürtel mit Taschen
    gd=.115;R(2.08,2.2,gd,lederd if st>1 else leder,W3(naht,stahld,gold,gold,gold),kd=0) if 0 else R(2.08,2.2,gd,lederd,W3(leder,stahld,gold,gold,gold));pkt([(.6*sin(w),-.6*cos(w),2.14) for w in np.linspace(-1.35,1.35,15) if abs(w)>.35],gd+.005,.012,sch)
    e=leer(Matrix.Translation(V(tuple(auf([(0,-.7,2.14)],gd+.02)[0]))),r);platte2d([(-.1,-.075),(-.12,0),(-.1,.075),(.1,.075),(.12,0),(.1,-.075)],.05,sch,.014,e);(kugel((0,-.03,0),.042,gl,e,(1,.5,1),16) if st>2 else (platte2d([(-.06,-.042),(-.06,.042),(.06,.042),(.06,-.042)],.056,lederd,.004,e),rohr([(0,-.035,-.05),(0,-.035,.05)],.009,stahl,6,e,None,1)))
    for w,b_ in((-.95,.1),(.85,.085),(1.3,.1)):
        if ritt:continue
        p=V(tuple(auf([(.7*sin(w),-.7*cos(w),2.08)],gd+.05)[0]));e=leer(Matrix.Translation(p)@T(0,0,-.04,0,0,w),r);Netz().box((0,0,0),(b_*1.7,.09,.17)).ob(leder,.02,3,True,e);Netz().box((0,-.012,.05),(b_*1.8,.1,.085)).ob(lederd,.018,3,True,e);kugel((0,-.068,.02),.015,sch,e,n=9);kugeln([(x*b_*.75,-.047,-.075+.018*j,.005) for x in(-1,1) for j in range(5)],.005,naht,e,6)
    # ---- Beine und Arme
    for s in'LR':
        o=1 if s=='L' else -1;kn,an,hu=('kn'+s,'an'+s,'hu'+s)
        if st==1:
            band(kn,an,.1,.99,.045,lederd,leder);band(kn,an,.05,.2,.075,leder,naht);[lin(um_(kn,an,t,0,14)+um_(kn,an,t,0,14)[:1],.058,.022,leder,.3) for t in(.4,.62,.84)];[pkt([la(kn,an,0,[(t,.0)])[0]],.07,.024,gold) for t in(.4,.62,.84)];band(hu,kn,.72,1.1,.03,leder,naht);pkt(la(hu,kn,0,[(.8,-.4),(.8,0),(.8,.4),(1.0,-.4),(1.0,.4)]),.034,.01,naht)
            L=[];[L.append(um_('el'+s,'ha'+s,.2+.7*i/60,0,20,i*20/60*2*pi*.0+i*.66)[0]) for i in range(60)];lin(L,.026,.03,mat('#d8c8a8',0,.9,.4,9,.3,'#fff4e0',.6,'#5a4830',.12),.32);band('el'+s,'ha'+s,.12,.24,.045,leder,naht)
        else:
            [band(hu,kn,.3+.13*i,.47+.13*i,.045+.006*i,pl2 if i%2 else pl,None,.62) for i in range(3)];band(kn,an,.16,.97,.052,pl);band(kn,an,.2,.9,.075,pl2,None,.5,(.25*o if s=='L' else -.1,-1,0))
            # Kniekachel
            kp_=V(D[kn]);v_=V((.12 if s=='L' else -.1,-1,.12)).normalized();MK=Matrix.Translation(kp_+v_*.15)@rahmen(V((0,0,1)),V((1,.1 if s=='L' else -.1,0)));e=leer(MK,r);kugel((0,.0,0),.15,pl,e,(1,.62,1.08),22);torus(.125,.017,ka,e,T(0,-.045,0,pi/2,0,0,(1,1.1,1)),26,7);[platte2d([(0,-.09),(o_*.13,-.13),(o_*.19,0),(o_*.13,.13),(0,.09)],.03,pl2,.01,e,T(o_*.09,.045,0,0,0,o_*.7)) for o_ in(-1,1)];(kugel((0,-.09,0),.04,gl,e,(1,.6,1),12) if st in(3,4) else horn_((0,-.06,.0),(0,-.2,.06),(0,-.26,.24),.06,e,pl) if st==5 else kugel((0,-.09,0),.03,niet,e,n=10))
            [pkt([la(kn,an,0,[(t,a_)])[0] for t in(.27,.5,.74,.86) for a_ in(-.72,.72)],.082,.011,niet)];lin(la(kn,an,0,[(.24,0),(.5,0),(.88,0)]),.079,.011,ka)
            if st==3:[lin(la(kn,an,0,[(.58+.08*math.cos(.5+u*7)*(1-u),o_*(.33+.24*math.sin(.5+u*7)*(1-u))) for u in np.linspace(0,1,20)]),.078,.0075,gold,1) for o_ in(-1,1)]
            if st>3:[lin(la(kn,an,0,[(.34,o_*.5),(.44,o_*.25),(.62,o_*.25),(.72,o_*.5)]),.079,.007,gl,1) for o_ in(-1,1)]
            # Arme
            band('sc'+s,'el'+s,.55,.8,.04,pl2);band('el'+s,'ha'+s,.2,.92,.045,pl);band('el'+s,'ha'+s,.2,.4,.066,pl2);band('el'+s,'ha'+s,.8,.95,.066,pl2);E_=V(D['el'+s]);b_=(E_-V(D['sc'+s])).normalized()-(V(D['ha'+s])-E_).normalized();b_=b_.normalized();kugel(tuple(E_+b_*.05),.165,pl,r,(1,1,1),22);horn_(tuple(E_+b_*.16),tuple(E_+b_*.27),tuple(E_+b_*.36+V((0,0,.06*(st>3)))),.05,r,sch if st<4 else pl);pkt(um_('el'+s,'ha'+s,.3,0,9)+um_('el'+s,'ha'+s,.87,0,8),.072,.011,niet)
            if st>2:lin(la('el'+s,'ha'+s,0,[(.45,-.6),(.52,0),(.6,.6),(.68,0),(.76,-.6)]),.05,.0075,ka if st==3 else gl,1)
        # Schuhe mit Sohle und Lamellen
        a_,z=V(D[an]),V(D['ze'+s]);A0=V((a_.x,a_.y+.03,z.z+.04));F=Feld();F.b((0,0,0),(.9,1.6,.09),(0,0,0),.01,0,0,0) if 0 else None;bo=lederd if st==1 else pl
        for i in range(4):band(tuple(A0),tuple(z),-.35+.38*i,.12+.38*i if i<3 else 1.9,.03+.006*(3-i),(lederd,leder)[i%2] if st==1 else (pl,pl2)[i%2],None if st>1 else naht,.44)
        d_=(z-A0);d_.z=0;d_=d_.normalized();e=leer(Matrix.Translation(V(((A0.x+z.x)/2,(A0.y+z.y)/2,z.z-.105)))@rahmen(V((0,0,1)),V((d_.y,-d_.x,0))*-1),r);l_=(z-A0).length;sg_=1;Netz().prisma([(x,y*1.0) for x,y in((-.09,l_*.5+.17),(-.13,l_*.5+.04),(-.12,-.0),(-.1,-l_*.5-.1),(0,-l_*.5-.17),(.1,-l_*.5-.1),(.12,0),(.13,l_*.5+.04),(.09,l_*.5+.17))],-.03,.03).ob(mat('#1c1613',0,.8,.2,5,.2,'#6a5a50',.5,var=.05),.012,2,True,e)
        if st>1:horn_(tuple(z+d_*.08+V((0,0,.02))),tuple(z+d_*.17+V((0,0,.01))),tuple(z+d_*.26+V((0,0,.05 if st>3 else .01))),.085,r,pl2)
    # Kettenhemd-Rock und Beintaschen
    if st in(2,3) and not ritt:
        N=[];t0=[(cos(a_)*.0155,sin(a_)*.0155) for a_ in np.arange(10)*pi/5];tm=Netz()
        for j in range(8):
            z=2.07-.038*j;R_=(.44+.018*j,.36+.02*j);m__=62
            for i in range(m__):
                w=(i+.5*(j%2))*2*pi/m__;p=V((R_[0]*sin(w),-R_[1]*cos(w),z));M=Matrix.Translation(p)@Matrix.Rotation(w,4,'Z')@T(0,0,0,.25*(-1)**i,0,0);k0=len(tm.v);v=[M@V(((.0175+.0055*cos(b))*cos(a_),.0055*sin(b),(.0175+.0055*cos(b))*sin(a_))) for a_ in np.arange(9)*2*pi/9 for b in(0,2.1,4.2)];tm.v+=[tuple(x) for x in v];tm.f+=[(k0+i_*3+b,k0+((i_+1)%9)*3+b,k0+((i_+1)%9)*3+(b+1)%3,k0+i_*3+(b+1)%3) for i_ in range(9) for b in range(3)];tm.c+=[(1,1,1)]*27
        tm.n=len(tm.v);tm.ob(stahl if st==2 else stahld,0,1,True,r);drehk([(.425,2.08),(.56,1.77)],schwarz,40,0,r,T(s=(1,.86,1)),True,False,False)
    if st>1 and not ritt:
        ta,tb=W3((pl,pl2),(mat('#a2aab8',.85,.28,.1,9,.12,'#ffffff',.5,'#0c0e14',.08),mat('#646e80',.85,.32,.1,9,.12,'#dfe8f8',.5,'#06080c',.08)),(mat('#2c2e3a',.65,.28,.1,9,.12,'#a8acc8',.5,'#030305',.08),mat('#474a5e',.65,.3,.1,9,.12,'#a8acc8',.5,'#050507',.08)),(pl,pl2),(pl,pl2))
        for j,(w,l) in enumerate(((-.62,.66),(.62,.66),(1.45,.7),(-1.45,.7),(0,.5))[:4 if st<3 else 5]):
            p=V((.47*sin(w),-.41*cos(w),2.07));M_=Matrix.Translation(p)@T(0,0,0,-.34 if abs(w)<1 else -.16,0,w);b_=.17 if j<4 else .1
            for i in range(4):z=-l*.23*i;c_=1+.09*i;platte2d([(-b_*c_,0),(-b_*c_*1.05,-l*.27),(0,-l*(.33 if i<3 else .42)),(b_*c_*1.05,-l*.27),(b_*c_,0)],.034,(ta,tb)[i%2],.011,r,M_@T(0,-.004*i,z));kugeln([(x*b_*c_*.82,-.022-.004*i,z-.045,.0125) for x in(-1,1)],.0125,niet,r,8)
            if st>2:rohr([(0,-.03,-.08),(0,-.042,-l*.95)],.009,ka,6,r,M_,1);kristall((0,-.045,-l*1.0),.03,.1,gl,r and leer(M_,r),(0,0,0),6,.45)
    elif st==1 and not ritt:
        for w in np.arange(-pi,pi,.42):p=V((.43*sin(w),-.38*cos(w),2.08));M_=Matrix.Translation(p)@T(0,0,0,-.22,0,w);l=U(.4,.52);platte2d([(-.1,0),(-.115,-l*.9),(-.04,-l),(.05,-l*.93),(.115,-l),(.1,0)],.022,(leder,lederd)[int(abs(w)*5)%2],.008,r,M_);kugeln([(x*.09,-.014,-l*(.08+.095*i),.0055) for x in(-1,1) for i in range(9)],.0055,naht,r,6,) if 0 else [kugel(tuple(M_@V((x*.09,-.014,-l*(.1+.16*i)))),.0065,naht,r,n=6) for x in(-1,1) for i in range(5)]
    # ---- Schulterstücke
    for o,s in((1,'L'),(-1,'R')):
        e=leer(T(o*.63,.0,3.1,0,o*.5,0,1.0),r);n_l=W3(3,5,4,4,4)
        for i in range(n_l):
            t=i/(n_l-1);R_=.36-.13*(1-t)**1.0*0-.035*i*(1 if st!=5 else .8);M_=T(o*(.16-.105*i*3/(n_l-1)*.55),0,-.17+.3*t,0,-o*.12*i,0);nk=W3(26,30,30,8,10)[0] if 0 else (26,30,30,8,10)[q];drehk([(R_*1.0,-.085),(R_*1.05,-.03),(R_*.96,.05),(R_*.68,.115),(1e-4,.15)],(pl,pl2)[i%2],nk,.01,e,M_,st<4);torus(R_*1.045,.0135 if st>2 else .012,ka,e,M_@T(0,0,-.055),nk if st>3 else 34,7);kugeln([tuple(M_@V((R_*1.02*cos(w),R_*1.02*sin(w),.0)))+(.0125,) for w in np.arange(0,6.2,2*pi/(12 if st<4 else 8))],.0125,niet,e,8)
        if st==1:[lin_ for lin_ in()]
        if st==2:platte2d([(-.3,-.02),(-.26,.13),(0,.23),(.2,.16),(.26,-.02)],.035,pl,.012,e,T(-o*.12,0,.17,0,0,pi/2)) if 0 else platte2d([(-.24,0),(-.2,.13),(-.04,.2),(.14,.17),(.24,0)],.035,pl2,.012,e,T(-o*.1,0,.13,0,0,pi/2))
        if st==3:
            kugel((0,0,.21),.085,gl,e,n=16);torus(.09,.02,gold,e,T(0,0,.2),20,7);[horn_((o*.03,y,.17),(o*.2,y*1.9,.32),(o*.22,y*2.6,.62),.065,e,gold) for y in(-.13,.13)];[rohr([(R0*cos(w)*.98,R0*sin(w)*.98,-.02+.09*t_) for t_,R0,w in[(u,.33*(1-.25*u),a0+.35*sin(u*pi)) for u in np.linspace(0,1,7)]],.008,gold,5,e) for a0 in np.arange(0,6.2,.52)]
        if st==4:
            kz=mat('#7ad0ff',.0,.08,.12,5,.7,'#ffffff',.4,'#1a5a9a',.05,emi='#4ac0ff',es=.45,coat=.7);[kristall((o*x,y,.08),w_,l,(kz,kx,kz)[j%3],e,(-y*1.5,o*(x*1.7),U(0,1)),6,.42) for j,(x,y,l,w_) in enumerate(((0,0,.92,.11),(.15,-.13,.6,.075),(.15,.14,.66,.08),(-.1,-.12,.44,.06),(.28,.02,.5,.07),(-.1,.13,.5,.06),(.24,-.2,.3,.045),(.26,.2,.34,.05),(-.02,-.21,.3,.045)))]
        if st==5:[horn_((o*(.06+.11*i),y,.12-.04*i),(o*(.38+.11*i),y*1.35,.28-.05*i),(o*(.52+.13*i),y*1.8,.74-.13*i),.085-.012*i,e,pl2,None) for i,y in((0,-.13),(0,.13),(1,-.04),(2,.03))];[flz(e,(o*U(.0,.2),U(-.16,.16),.14),(o*U(.05,.42),U(-.05,.45),U(.45,.95)),U(.045,.08),fl[j%2],.2) for j in range(15)]
    # ---- Kragen, Schal, Schmuck
    if st==1:
        S(5);fe=Feld();fe.kette([(-.42,.06,3.18,.1),(-.22,-.27,3.16,.085),(.22,-.27,3.16,.085),(.42,.06,3.18,.1),(.0,.3,3.26,.12),(-.42,.06,3.18,.1)],.06,0);l_,h_=(-.75,-.6,2.92),(.75,.62,3.55);fell(r,fe.gitter(l_,h_,.026),l_,.026,lambda x,y,z:.17,mat('#8a7458',0,.8,.3,9,.35,'#ecd8b8',.65,'#24160a',.16,sheen=.3),1700,seed=3,hell=.5,zug=lambda x,y,z:(np.sign(x)*.5,-.2 if y<0 else .5,-1));rohr([tuple(p) for p in auf([(-.2,-.6,3.12),(0,-.7,2.98),(.2,-.6,3.12)],dB+.03)],.007,lederd,5,r);[horn_(tuple(auf([(x,-.7,z)],dB+.04)[0]),tuple(auf([(x,-.75,z-.05)],dB+.05)[0]),tuple(auf([(x*1.05,-.75,z-.13)],dB+.055)[0]),.02,r,naht) for x,z in((-.07,2.99),(0,2.97),(.07,2.99))]
    if st==2:
        S(6);fe=Feld()
        for a0,zz_,R_,rr in((0,3.27,.25,.085),(1,3.35,.235,.075)):fe.kette([(R_*1.05*sin(w),-.04-R_*cos(w)*1.05,zz_+.03*sin(w*2+a0)-.03*cos(w),rr+.012*sin(w*3+a0)) for w in np.linspace(-pi,pi,15)],.03,0)
        fe.k((.12,-.34,3.24),(.19,-.5,2.98),.08,.085,.05,0,0);fe.k((.19,-.5,2.98),(.15,-.53,2.62),.08,.09,.05,0,0);fe.b((.15,-.62,2.8),(.012,.2,.6),(0,.1,0),.004,.02,1,0);fe.b((.2,-.62,2.8),(.012,.2,.6),(0,.12,0),.004,.02,1,0);fe.netz((-.5,-.75,2.45),(.5,.42,3.55),.0145,um,par=r);[rohr([(.09+.03*i,-.56,2.56),(.085+.032*i,-.57,2.46)],.009,um,5,r,None,1) for i in range(5)];pkt([(o*.36,-.6,3.02) for o in(-1,1)],dB+.01,.035,gold)
    if st==3:
        e=leer(Matrix.Translation(V(tuple(auf([(0,-.7,2.9)],dB+.015)[0]))),r);drehk([(.105,-.02),(.115,.015),(.08,.035),(1e-4,.04)],gold,28,.006,e,T(0,0,0,pi/2,0,0));[platte2d([(-.02,.1),(0,.245 if i%2 else .17),(.02,.1)],.026,gold,.004,e,T(0,0,0,0,i*pi/8,0)) for i in range(16)];kugel((0,-.04,0),.055,gl,e,(1,.6,1),18);torus(.068,.01,gold,e,T(0,-.035,0,pi/2,0,0),22,6)
        for z0,x0 in((3.02,.0),(2.93,.05)):P_=[(-.42,-.6,3.14),(-.22,-.7,z0-.05),(0,-.75,z0-.14 if 0 else z0-.4),(.22,-.7,z0-.05),(.42,-.6,3.14)]
        ck=auf([tuple(V((-.42,-.6,3.12)).lerp(V((.42,-.6,3.12)),t)+V((0,-.1,-.62*sin(pi*t)**.8 if 0 else -.16*sin(pi*t)))) for t in np.linspace(0,1,24)],dB+.02);[torus(.0165,.0055,gold,r,Matrix.Translation(V(tuple(p)))@T(0,0,0,pi/2*(i%2),.3,0),12,5) for i,p in enumerate(ck)]
        for i,x in enumerate(np.linspace(-1.15,1.15,9)):p=kp([(.36*sin(x),-.12-.42*cos(x),4.02)],.03)[0];platte2d([(-.028,-.02),(0,.075-.02*abs(x)),(.028,-.02)],.018,gold,.004,r,Matrix.Translation(V(tuple(p)))@T(0,0,0,0,0,x))
        rohr([tuple(p) for p in kp([(.4*sin(x),-.12-.42*cos(x),4.0) for x in np.linspace(-1.35,1.35,15)],.03)],.016,gold,7,r);kugel(tuple(kp([(0,-.55,4.03)],.045)[0]),.026,gl,r,(1,.6,1.2),12)
    if st==4:
        p=V(tuple(auf([(0,-.7,2.76)],dB+.0)[0]));[kristall((p.x+x,p.y,p.z+z),b_,l,kx if j else gl,r,(.12,x*3.2,0),6,.45) for j,(x,z,b_,l) in enumerate(((0,0,.08,.34),(-.11,.06,.05,.24),(.11,.06,.05,.24),(-.19,.13,.035,.17),(.19,.13,.035,.17)))]
        for s in'LR':[kristall(tuple(auf([la('el'+s,'ha'+s,0,[(t,a_)])[0]],.03)[0]),.032,.2-.04*i,kx if i%2 else gl,r,(-.5,(.5 if s=='L' else -.5),0),6,.45) for i,(t,a_) in enumerate(((.35,-1.3),(.5,-1.3),(.65,-1.3)))]
        rohr([tuple(p) for p in kp([(.4*sin(x),-.12-.42*cos(x),3.99+.0*x) for x in np.linspace(-1.35,1.35,15)],.03)],.013,stahl,7,r);[kristall(tuple(kp([(.36*sin(x),-.12-.42*cos(x),4.0)],.03)[0]),.024-.006*abs(x),.17-.07*abs(x),gl if i%2==0 else kx,r,(-.1,x*.5,0),6,.4) for i,x in enumerate((-.7,-.35,0,.35,.7))]
    if st==5:
        e=leer(Matrix.Translation(V(tuple(auf([(0,-.7,2.86)],dB+.012)[0]))),r);platte2d([(0,-.27),(-.07,-.08),(-.23,.03),(-.12,.03),(-.17,.19),(-.05,.09),(0,.2),(.05,.09),(.17,.19),(.12,.03),(.23,.03),(.07,-.08)],.04,ka,.006,e);kugel((0,-.03,.02),.048,gl,e,(1,.6,1),16);[lin([(o*.42,-.4,3.1-.12*i),(o*.3,-.7,3.02-.12*i),(o*.2,-.7,2.95-.12*i)],dB+.004,lambda t:.016*(1-t)+.004,ka,1) for o in(-1,1) for i in range(4)]
        [horn_(tuple(kp([(o*.3,-.33,4.0)],.02)[0]),(o*.5,-.27,4.12),(o*.5,-.08,4.52),.06,r,pl2) for o in(-1,1)];[horn_(tuple(kp([(o*.17,-.5,4.02)],.02)[0]),(o*.22,-.58,4.14),(o*.2,-.5,4.3),.03,r,pl2) for o in(-1,1)];a=Feld();a.b((0,-.36,3.985),(.95,.55,.07),(.12,0,0),.015,0,0,0);k.netz(lk,hk,.0105,pl2,np.maximum(np.maximum(gk-.045,a.gitter(lk,hk,.0105)),-(gk+.04)),par=r);kugel(tuple(kp([(0,-.6,3.99)],.055)[0]),.03,gl,r,(1.2,.6,1),12);[flz(r,(o*.2,-.46,3.83),(o*(.36+.05*i),-.36,3.86+.07*i),.018,fl[i%2],.15) for o in(-1,1) for i in range(2)]
        for s in'LR':[horn_(tuple(auf([la('el'+s,'ha'+s,0,[(t,-1.5 if s=='L' else 1.5)])[0]],.04)[0]),tuple(auf([la('el'+s,'ha'+s,0,[(t-.05,-1.5 if s=='L' else 1.5)])[0]],.13)[0]),tuple(auf([la('el'+s,'ha'+s,0,[(t-.2,-1.5 if s=='L' else 1.5)])[0]],.2)[0]),.035,r,pl2) for t in(.45,.62,.79)]
    # ---- Umhang mit Falten, Futter und Saum
    if not schwingen:
        n,m_=64,40;v=[];B_=W3(.62,1.05,1.5,1.65,1.8);LZ=W3(1.5,2.0,2.55,2.6,2.75);fa=lambda s,t:.055*t**.7*(sin(s*13+1.2)+.5*sin(s*23+t*2+.5))*(.4+.6*t)
        for i in range(m_+1):
            t=i/m_
            for j in range(n+1):
                s=-1+2*j/n;b=(.52+B_*t**1.15*.62);x=s*b-.3*t*t;y=.26+.12*(1-s*s)*(1-t)+t**1.2*(1.05-.28*s*s)+.09*t*sin(s*9+t*3)-.2*abs(s)**3*(1-t)+fa(s,t);z=3.24-LZ*t+.45*t*t*(.6+.4*s)+.05*t*sin(s*7+2)-.1*abs(s)*(1-t);zf_=(abs(sin(s*17+.7))**1.5*.3+.12*abs(sin(s*41))) if st==5 else (.05*abs(sin(s*19)) if st==1 else 0);z+=zf_*max(0,t-.72)/.28*(1 if st==5 else 1);v.append((x,y+(1.05*t if ritt else 0),z+(LZ*t*.42+.12*sin(t*6+s*2)*t if ritt else 0)))
        F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(m_) for j in range(n)];Netz().add([(x,y+.018,z) for x,y,z in v],F_).ob(um,0,1,True,r);Netz().add([(x,y-.018,z) for x,y,z in v],F_).ob(umi,0,1,True,r);sa=W3(leder,gold,gold,ka,ka);rohr([v[m_*(n+1)+j] for j in range(n+1)],.024,sa,6,r,None,1);[rohr([v[i*(n+1)+c] for i in range(m_+1)],.024,sa,6,r,None,1) for c in(0,n)]
        if st>2 and st<5:rohr([tuple(V(v[(m_-3)*(n+1)+j])+V((0,-.022,0))) for j in range(2,n-1)],.011,sa,5,r,None,1)
        if st==5:[flz(r,v[m_*(n+1)+(j*5)%(n+1)],tuple(V(v[m_*(n+1)+(j*5)%(n+1)])+V((U(-.25,.25),U(.2,.6),U(-.1,.45)))),U(.06,.11),fl[j%2],.2) for j in range(30)]
    else:fluegel(r,schwingen,sch,gl,fl)
    for o in(-1,1):p=V(tuple(auf([(o*.4,-.45,3.17)],W3(.09,.1,.1,.1,.1))[0]));kugel(tuple(p),.062,sch,r,(1,.7,1),16);torus(.062,.012,W3(leder,stahl,gold,stahl,stahl),r,Matrix.Translation(p)@T(0,0,0,pi/2-.3,0,o*.5),20,6);(kugel(tuple(p+V((o*.012,-.045,0))),.026,gl,r,n=10) if st>2 else 0)
    # ---- Waffen
    def schwert(M,L,b,art):
        e=leer(M,r);rohr([(0,0,-.17),(0,0,.17)],.034,lederd,10,e,None,1);L_=[(.037*cos(t*50),.037*sin(t*50),-.16+.32*t) for t in np.linspace(0,1,70)];rohr(L_,.0075,naht if st==1 else sch,5,e,None,1);drehk([(1e-4,-.27),(.05,-.25),(.058,-.21),(.04,-.175),(.045,-.165)],sch,14,.006,e);(kugel((0,-.0,-.235),.045,gl,e,(1.1,1.1,1),14) if st>2 else 0);z0=.18
        P_,pw=((([(-b,0),(-b*.98,.3),(-b*.9,L*.75),(0,L),(b*.55,L*.8),(b*.98,.3),(b,0)]),[(-.17,-.03),(-.19,.02),(.19,.02),(.17,-.03)]),(([(-b,0),(-b*.94,L*.84),(0,L),(b*.94,L*.84),(b,0)]),[(-.33,.0),(-.35,.05),(-.12,.035),(0,.07),(.12,.035),(.35,.05),(.33,.0),(.1,-.04),(-.1,-.04)]),(([(-b*.75,0),(-b*.68,L*.36),(-b*1.1,L*.72),(0,L),(b*1.1,L*.72),(b*.68,L*.36),(b*.75,0)]),[(-.45,.22),(-.36,.05),(-.14,-.03),(.14,-.03),(.36,.05),(.45,.22),(.28,.1),(.1,.07),(0,.14),(-.1,.07),(-.28,.1)]),(([(-b*.7,0),(-b*1.3,L*.2),(-b*.8,L*.32),(-b*1.15,L*.55),(-b*.7,L*.7),(0,L),(b*.95,L*.62),(b*.7,L*.44),(b*1.25,L*.25),(b*.7,0)]),[(-.38,-.04),(-.42,.14),(-.2,.08),(0,.16),(.2,.08),(.42,.14),(.38,-.04),(0,-.05)]),(([(-b*.6,0),(-b*1.7,L*.1),(-b*.75,L*.2),(-b*1.5,L*.34),(-b*.8,L*.42),(-b*1.0,L*.66),(-b*.1,L),(b*.75,L*.66),(b*.85,L*.36),(b*1.9,L*.22),(b*.8,L*.1),(b*.6,0)]),[(-.45,.3),(-.36,.04),(-.1,-.05),(.1,-.05),(.36,.04),(.45,.3),(.26,.12),(.1,.05),(0,.12),(-.1,.05),(-.26,.12)]))[art]
        platte2d([(x,z+z0) for x,z in P_],.05,kl,.017,e);mx=0;platte2d([(x*.3,z0+.02+z*.82) for x,z in(P_ if art in(0,1) else [(-b,0),(-b*.8,L*.6),(0,L),(b*.8,L*.6),(b,0)])],.054,W3(stahld,stahld,gold,gl,gl),.003,e);platte2d([(x,z+z0-.01) for x,z in pw],.085,sch if st not in(4,5) else pl,.016,e);kugel((0,-.045,z0+.02),.036,gl if st>2 else sch,e,n=12);kugel((0,.045,z0+.02),.036,gl if st>2 else sch,e,n=12)
        if st>2:
            for i in range(6):z=z0+.22+L*.1*i;[platte2d([(-.018,-.02),(-.004,.03),(.02,.012),(.004,-.03)],.066,gold if st==3 else gl,0,e,T(((-1)**i)*b*.42,0,z,0,.6*i,0)) if st>3 else torus(.022,.0045,gold,e,T(((-1)**i)*b*.38,o*.028,z,pi/2,0,0),12,4) for o in(-1,1)]
        return e
    dreh=lambda p,d:Matrix.Translation(p)@d.normalized().to_track_quat('Z','X').to_matrix().to_4x4()
    schwert(dreh(sg,sw)@T(rz=.9),W3(.85,1.6,1.8,1.85,1.8),W3(.07,.085,.11,.11,.105),q)
    if ritt:rohr([tuple(slg),(.12,-1.5,2.2),(0,-2.1,2.15)],.022,leder,6,r)
    elif st==5:schwert(dreh(slg,sl)@T(rz=.8),1.15,.085,4)
    else:
        c=slg+V((0,-.02,.1));nur(kugel(tuple(c),W3(.05,.075,.1,.115,.1),gl,r,n=20));[flz(r,tuple(c+V((U(-.06,.06),U(-.06,.06),-.04))),tuple(c+V((U(-.17,.17),U(-.13,.17),U(.2,.5)*(.6+.2*q)))),U(.03,.055)*(.8+.15*q),fl[j%2],.2) for j in range(7+3*q)];nur(kugeln([(c.x+U(-.25,.25),c.y+U(-.2,.2),c.z+U(0,.6),U(.008,.017)) for _ in range(8+4*q)],.01,gl,r,6))
        if st>2:[nur(torus(R_,.007,gl,r,Matrix.Translation(c)@T(0,0,0,a_,b_,0),36,5)) for R_,a_,b_ in((.19,.5,.2),(.23,-.3,.5))]
    if st==1 and not ritt:M_=dreh(V((.47,.1,2.0)),V((.2,.25,-1)));e=leer(M_,r);platte2d([(-.06,0),(-.055,.45),(0,.55),(.055,.45),(.06,0)],.05,leder,.014,e);platte2d([(-.066,.0),(-.066,.06),(.066,.06),(.066,.0)],.06,gold,.008,e);rohr([(0,0,-.2),(0,0,.0)],.03,lederd,9,e,None,1);kugel((0,0,-.22),.04,gold,e,n=12)
    if st>=4:nur(kugeln([(U(-1.2,1.1),U(-.5,.7),U(.1,3.6),U(.008,.02)) for _ in range(46)],.012,gl,r,6))
    return dict(ziel=(-.1,.05,2.18),breite=5.7)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];fa=next((x for x in('feder','haut') if x in sys.argv[4:]),None);kw=held2(int(w),schwingen=fa);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3658',0,.8,.4,5),0);o.is_shadow_catcher=tr
        if 'kopf' in sys.argv[4:]:kw=dict(ziel=(0,-.1,3.55),breite=2.1)
        if fa:kw=dict(ziel=(.05,.4,2.75),breite=8.9)
        szene(W=W,H=W,proben=PR,aus=f't2_held{w}{"k" if "kopf" in sys.argv[4:] else ""}{"_"+fa if fa else ""}.png',richt=(4.5,-10,2.6),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(-.5,-1,1.1),schein=.45,**kw);print(w,round(time.time()-t0),'s',flush=True)
