# Wunderkammer: Haus der Hobbys (Cardistry, Mentalism, Parfüm, Brettspiele). Ein gemeinsamer Baukörper für alle Zeitalter:
# Jedes Zeitalter stellt seinen Sockel und gibt Materialien mit (pal), auf Wunsch auch ein eigenes Dach (dachf).
# Wahrzeichen: Kartenfächer mit Kristallkugel auf dem Dach. Dazu Flakon, Würfel und Schachtisch. Vorn = -y in der Gruppe g.
from bl import *
import bl,types
U=bl.rnd.uniform
LICHT=[]# (Gruppe, Punkt, Größe): Laternen fürs Flackern im Dorf, siehe punkte()
ph=lambda st,top=5:0 if st<3 else 1 if st<top else 2
_HERZ=[(16*sin(t)**3/34,(13*cos(t)-5*cos(2*t)-2*cos(3*t)-cos(4*t)+2.5)/34) for t in[i*2*pi/30 for i in range(30)]]
def pal(**k):# Palette mit Vorgaben, alles lässt sich je Zeitalter überschreiben
    d=dict(wandart='glatt',dachart='kuppel',ecken=8,z0=.1,flamme=None,dachf=None,extra=None,gross=1.0,band=None)
    M=dict(karte=lambda:mat('#f7f2e6',0,.42,0,5,.2,'#ffffff',.2,'#6a5a40',.03,emi='#fff6e0',es=.1),krot=lambda:mat('#d4142e',0,.4,0,5,0,None,0,var=0,emi='#ff1c38',es=.22),kschw=lambda:mat('#15121e',0,.4,0,5,0,None,0,var=0),
        rand=lambda:mat('#f2b23a',1,.26,.1,6,.5,'#ffefb0',.4,'#4a2400',.04),wf=lambda:mat('#f4ecd8',0,.3,.05,5,.4,'#ffffff',.35,'#6a5030',.04,coat=.6),wfa=lambda:mat('#1a1420',0,.35,0,5,0,None,0,var=0),
        kugel=lambda:mat('#7a48ff',0,.05,0,5,0,None,0,var=0,coat=1,emi='#8a54ff',es=1.0),auge=lambda:leucht('#8f5cff',1.5),ring=lambda:leucht('#b48cff',1.6),licht=lambda:leucht('#ffc860',1.9),fenster=lambda:mat('#ffe2a0',0,.3,0,5,0,None,0,var=0,emi='#ffc45a',es=1.15),
        dunkel=lambda:mat('#120e16',0,.9,0,5,0,None,0,var=0),dach=lambda:mat('#6a2fb0',0,.5,.2,8,.4,'#c9a0ff',.6,'#12021e',.1),wand=lambda:mat('#aeb6cc',0,.7,.5,5,.55,'#eef2ff',.7,'#1a2038',.14),wand2=lambda:mat('#7580a0',0,.72,.5,5,.5,'#c4cee8',.75,'#10152a',.16),holz=lambda:mat('#7a4520',0,.65,.5,9,.5,'#c98a4e',.7,'#170a02',.25),stoff=lambda:mat('#7a2aa8',0,.55,.2,8,.4,'#d8a8ff',.6,'#14021e',.1),
        glas=lambda:[mat(c,0,.07,0,5,0,None,0,var=0,coat=1,emi=e,es=.28) for c,e in(('#f2a02c','#ff9a18'),('#f0589c','#ff4a8c'),('#22b8a8','#18d0b8'))])
    for n,f in M.items():d[n]=k[n] if n in k else f()
    for n in('rahmen','tuer'):d[n]=k.get(n) or (d['rand'] if n=='rahmen' else d['holz'])
    d.update({n:v for n,v in k.items() if n not in M});return types.SimpleNamespace(**d)
def bogen(b,h,n=8):return[(-b/2,0)]+[(-b/2*cos(pi*i/n),h-b/2+b/2*sin(pi*i/n)) for i in range(n+1)]+[(b/2,0)]
# ---------- Kleinteile ----------
def symbol(e,name,P,s=1,x=0,z=0,y=-.024):
    def pl(Q,m,yy=0):return platte2d([(x+a*s,z+b*s) for a,b in Q],.014,m,0,e,T(0,y+yy,0))
    if name=='herz':pl(_HERZ,P.krot)
    elif name=='karo':pl([(0,.5),(.36,0),(0,-.5),(-.36,0)],P.krot)
    elif name=='pik':pl([(a,.1-b) for a,b in _HERZ],P.kschw);pl([(-.17,-.5),(0,-.1),(.17,-.5)],P.kschw)
    elif name=='kreuz':[pl(ngon(14,.21,0,a,b),P.kschw) for a,b in((0,.24),(-.24,-.06),(.24,-.06))];pl([(-.15,-.5),(0,-.02),(.15,-.5)],P.kschw);pl(ngon(8,.13),P.kschw)
    elif name=='auge':n=12;pl([(-.5+i/n,.3*sin(pi*i/n)) for i in range(n+1)]+[(.5-i/n,-.3*sin(pi*i/n)) for i in range(1,n)],P.kschw);pl(ngon(18,.2),P.auge,-.008);pl(ngon(12,.085),P.kschw,-.016)
def karte(par,M,name,P,s=1,ecke=True):# Spielkarte, 0.62 mal 0.9, schaut nach -y, Mitte im Ursprung
    e=leer(M@T(s=s),par);b,h,r=.31,.45,.075;R=lambda q:[(sx*(b-r)+(r+q)*cos(w),sz*(h-r)+(r+q)*sin(w)) for sx,sz,w0 in((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi)) for w in[w0+i*pi/8 for i in range(5)]]
    platte2d(R(.028),.03,P.rand,.006,e,T(0,.006,0));platte2d(R(0),.03,P.karte,0,e,T(0,-.006,0));symbol(e,name,P,.42 if name!='auge' else .5)
    if ecke:[symbol(e,name,P,.12 if name!='auge' else .14,k*(b-.085),k*(h-.1)) for k in(-1,1)]
    return e
def faecher(par,M,P,n=3,s=1,weit=None):# aufgefächerte Karten, Drehpunkt im Ursprung
    e=leer(M@T(s=s),par);N={1:['auge'],3:['pik','auge','herz'],5:['kreuz','herz','auge','pik','karo']}[n];w=weit or {1:0,3:.56,5:.37}[n];m=(n-1)/2
    for i in range(n):karte(e,T(0,-.05*(m-abs(i-m)),0,0,(i-m)*w,0)@T(0,0,.86),N[i],P)
    return e
def wuerfel(par,M,P,s=.4):# Augen: oben 5, vorn 6, rechts 3, links 4
    e=leer(M,par);Netz().box((0,0,s/2),(s,s,s)).ob(P.wf,s*.13,3,True,e);q=s*.27;r=s*.085;A={1:[(0,0)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(-1,1),(1,-1)],5:[(-1,-1),(1,1),(-1,1),(1,-1),(0,0)],6:[(-1,-1),(-1,0),(-1,1),(1,-1),(1,0),(1,1)]}
    L=[(u*q,v*q,s-r*.35,r) for u,v in A[5]]+[(u*q,-s/2+r*.35,s/2+v*q,r) for u,v in A[6]]+[(s/2-r*.35,u*q,s/2+v*q,r) for u,v in A[3]]+[(-s/2+r*.35,u*q,s/2+v*q,r) for u,v in A[4]]+[(0,s/2-r*.35,s/2,r)]
    kugeln(L,r,P.wfa,e,10);return e
def flakon(par,M,P,m,form=0,s=1):# Parfümflakon: 0 Schulterflasche, 1 bauchig mit Zerstäuber, 2 schlank
    e=leer(M@T(s=s),par);B=[[(1e-4,0),(.15,0),(.19,.03),(.19,.27),(.15,.33),(.06,.36),(.055,.43)],[(1e-4,0),(.09,0),(.2,.09),(.23,.2),(.17,.31),(.06,.37),(.055,.43)],[(1e-4,0),(.1,0),(.125,.02),(.1,.42),(.05,.47),(.05,.52)]][form]
    if form==0:platte2d([(-.15,0),(.15,0),(.27,.13),(.27,.3),(.13,.44),(-.13,.44),(-.27,.3),(-.27,.13)],.2,m,.03,e);t=.5;drehk([(.06,.42),(.055,t)],m,12,0,e);platte2d([(-.11,.15),(.11,.15),(.11,.29),(-.11,.29)],.02,P.rahmen,.004,e,T(0,-.1,0))
    else:drehk(B,m,22,0,e);t=B[-1][1]
    drehk([(.07,t-.01),(.078,t+.05),(.04,t+.07)],P.rahmen,14,.005,e)
    if form==1:rohr([(.05,0,t+.03),(.2,0,t+.09),(.3,0,t-.01)],.02,P.rahmen,6,e);kugel((.37,0,t-.04),.085,P.stoff,e,n=12);kugel((0,0,t+.1),.045,P.rahmen,e,n=10)
    elif form==0:kugel((0,0,t+.16),.1,m,e,n=14)
    else:kugel((0,0,t+.13),.07,m,e,n=12)
    return e
def kristallkugel(par,M,P,r=.3):
    e=leer(M,par);drehk([(r*.78,0),(r*.82,r*.1),(r*.5,r*.2),(r*.4,r*.4),(r*.62,r*.52)],P.rahmen,24,.008,e);kugel((0,0,r*1.36),r,P.kugel,e,n=28);return e
def schachtisch(par,M,P,s=1):
    e=leer(M@T(s=s),par);drehk([(.2,0),(.07,.05),(.055,.3),(.31,.36),(.31,.41)],P.holz,18,.01,e);N=[Netz(),Netz()];q=.12
    for i in range(4):
        for j in range(4):N[(i+j)%2].box(((i-1.5)*q,(j-1.5)*q,.42),(q*.98,q*.98,.03))
    N[0].ob(P.wf,.004,1,True,e);N[1].ob(P.wfa,.004,1,True,e)
    for (i,j),m,h in(((0,0),P.wf,.13),((2,1),P.wf,.2),((3,3),P.wfa,.2),((1,2),P.wfa,.13)):x,y=(i-1.5)*q,(j-1.5)*q;drehk([(.042,.435),(.02,.435+h*.7)],m,10,0,e,T(x,y,0));kugel((x,y,.435+h*.8),.032,m,e,n=10)
    return e
def laterne(par,x,y,z,P,h=1.0):
    if P.flamme:rohr([(x,y,z),(x,y,z+h)],.045,P.holz,8,par,None,1);P.flamme((x,y,z+h+.04),.7,par)
    else:rohr([(x,y,z),(x,y,z+h)],.03,P.rahmen,8,par,None,1);drehk([(.09,0),(.06,.04)],P.rahmen,10,0,par,T(x,y,z));kugel((x,y,z+h+.09),.105,P.licht,par,n=14);drehk([(.13,0),(.02,.09)],P.rahmen,10,0,par,T(x,y,z+h+.17))
    LICHT.append((par,(x,y,z+h+.09),.7 if P.flamme else .5))
def kuppel(par,x,y,z,r,h,P,form='kuppel',n=40,rot=0,rippen=8):# Dach als Drehkörper mit Rippen, gibt die Höhe der Spitze zurück
    F={'zwiebel':[(.9,0),(1.05,.15),(1.02,.33),(.82,.55),(.5,.74),(.25,.88),(.1,1.0)],'kegel':[(1.1,-.05),(.78,.24),(.5,.5),(.27,.75),(.09,1.0)],'kuppel':[(cos(t),sin(t)) for t in[pi/2*.965*i/8 for i in range(9)]]}[form]
    prof=[(r*a,h*b) for a,b in F];drehk(prof,P.dach,n,0,par,T(x,y,z,0,0,rot),flach=n<12)
    for k in range(rippen):w=rot+k*2*pi/rippen;rohr([(x+a*cos(w),y+a*sin(w),z+b) for a,b in prof],.03,P.rahmen,6,par,None,3 if form!='kegel' and n>=12 else 1)
    return z+h
# ---------- das Haus ----------
def kammer(g,a,P):# a = Ausbau 0, 1, 2
    G=P.gross;cy=.55*G;r=[.95,1.15,1.3][a]*G;h=[1.0,1.25,1.42][a]*G;z0=P.z0;zs=z0+.13;n=P.ecken;rot=pi/n;rund=P.wandart!='glatt';ri=r if rund else r*cos(pi/n);vor={'glatt':0,'stein':.02,'stamm':.09}[P.wandart]
    poly=lambda q,zz=None:ngon(n,q,rot,0,cy) if not rund else ngon(40,q,0,0,cy)
    # Sockel und Wand
    Netz().prisma(poly(r+.2),z0-.04,zs,.97,(1,1,1),None,(0,cy)).ob(P.wand2,.03,2,True,g)
    if P.wandart=='glatt':
        Netz().prisma(poly(r),zs,zs+h).ob(P.wand,.02,2,True,g);[rohr([(x,y,zs),(x,y,zs+h)],.05,P.rahmen,8,g,None,1) for x,y in poly(r+.01)];leiste(poly(r),zs+h-.04,.1,.12,P.rahmen,.015,g);leiste(poly(r),zs+.0,.12,.07,P.wand2,.015,g)
    elif P.wandart=='stein':
        N=Netz();turm(N,0,cy,zs,h,r,r*.97,.2,.3,.16);N.ob(P.wand,.02,2,True,g);drehk([(r-.08,zs),(r-.08,zs+h)],P.dunkel,24,0,g,T(0,cy,0));torus(r+.02,.05,P.rahmen,g,T(0,cy,zs+h),48,8)
    else:
        k=int(2*pi*r/.17);[rohr([(r*cos(w),cy+r*sin(w),zs-.05),(r*cos(w)+U(-.01,.01),cy+r*sin(w),zs+h+U(-.04,.07))],.088,P.wand,8,g,None,1) for w in[i*2*pi/k for i in range(k)]];drehk([(r-.06,zs),(r-.06,zs+h-.05)],P.dunkel,24,0,g,T(0,cy,0));[torus(r+.09,.03,P.band or P.wand2,g,T(0,cy,zs+q),40,6) for q in(.22,h-.2)]
    # Tür und Schaufenster
    rw=ri+vor;bt,ht=[.42,.48,.52][a]*G,[.68,.82,.9][a]*G;e=leer(T(0,cy-rw,zs),g);platte2d(bogen(bt,ht),.07,P.tuer,.01,e);rohr([(x,-.045,z) for x,z in bogen(bt+.08,ht+.04)],.035,P.rahmen,8,e,None,1);kugel((bt*.27,-.06,ht*.45),.035,P.rahmen,e,n=10)
    Netz().box((0,cy-rw-.2,z0+.04),(bt+.3,.4,.1)).ob(P.wand2,.02,2,True,g)
    bw,hw=[.3,.36,.4][a]*G,[.5,.6,.68][a]*G;zw=zs+h*.26
    for k in(-1,1):
        w=-pi/2+k*(2*pi/n if not rund else .82);e=leer(T(rw*cos(w),cy+rw*sin(w),zw,0,0,w+pi/2),g);platte2d(bogen(bw,hw),.07,P.fenster,0,e);rohr([(x,-.045,z) for x,z in bogen(bw+.06,hw+.03)],.03,P.rahmen,8,e,None,1);rohr([(0,-.05,0),(0,-.05,hw)],.014,P.rahmen,6,e,None,1);rohr([(-bw/2,-.05,hw*.5),(bw/2,-.05,hw*.5)],.014,P.rahmen,6,e,None,1)
        Netz().box((0,-.12,-.04),(bw+.16,.24,.05)).ob(P.holz,.012,2,True,e);[flakon(e,T((i-1)*bw*.36,-.14,-.015),P,P.glas[(i+k)%3],(i+k)%3,.4+.06*a) for i in range(3)]
    if a:# Markise über der Tür
        e=leer(T(0,cy-rw-.02,zs+ht+.16,-.62,0,0),g);q=(bt+.34)/6;[Netz().box(((i-2.5)*q,-.2,0),(q*.98,.42,.03)).ob((P.stoff,P.karte)[i%2],.006,1,True,e) for i in range(6)]
    # Dach, beim größten Ausbau mit Tambour
    zt=zs+h;rd=r+.12
    if a==2:
        r2=r*.66;h2=.38*G
        if rund:drehk([(r+.16,zt-.02),(r2+.04,zt+.3)],P.dach,40,0,g,T(0,cy,0));[rohr([((r+.16)*cos(w),cy+(r+.16)*sin(w),zt-.02),((r2+.04)*cos(w),cy+(r2+.04)*sin(w),zt+.3)],.03,P.rahmen,6,g,None,1) for w in[i*pi/4 for i in range(8)]];torus(r+.16,.035,P.rahmen,g,T(0,cy,zt-.02),48,8)
        else:Netz().prisma(poly(r+.16),zt-.02,zt+.3,(r2+.04)/(r+.16),(1,1,1),None,(0,cy)).ob(P.dach,.01,1,False,g);[rohr([(x,y,zt-.02),((x)*(r2+.04)/(r+.16),cy+(y-cy)*(r2+.04)/(r+.16),zt+.3)],.03,P.rahmen,6,g,None,1) for x,y in poly(r+.16)]
        zt+=.28;drehk([(r2,zt),(r2,zt+h2)],P.wand,40 if rund else n,.012,g,T(0,cy,0,0,0,0 if rund else rot),flach=not rund)
        for w in(-pi/2,-pi/2-.9,-pi/2+.9):e=leer(T((r2*(1 if rund else cos(pi/n))+.0)*cos(w),cy+(r2*(1 if rund else cos(pi/n)))*sin(w),zt+h2*.5,0,0,w+pi/2),g);drehk([(.13,0),(1e-4,.03)],P.fenster,16,0,e,T(rx=pi/2));torus(.14,.022,P.rahmen,e,T(0,-.02,0,pi/2,0,0),20,6)
        torus(r2+.03,.04,P.rahmen,g,T(0,cy,zt+h2),40,8);zt+=h2;rd=r2+.1
    hd=[.8,.9,.9][a]*G
    if P.dachf:zt=P.dachf(g,0,cy,zt,rd,hd)
    else:zt=kuppel(g,0,cy,zt-.02,rd,hd,P,P.dachart,40 if rund else n,0 if rund else rot,n if not rund else 8);(torus(rd*1.0,.04,P.rahmen,g,T(0,cy,zt-hd),48,8) if rund else leiste(poly(rd),zt-hd-.03,.07,.07,P.rahmen,.012,g))
    # Wahrzeichen
    s=[.78,.98,1.06][a]*G;drehk([(.22*s,-.1*s),(.15*s,0),(.11*s,.12*s),(.2*s,.17*s),(.2*s,.2*s)],P.rahmen,20,.008,g,T(0,cy,zt-.02));zf=zt+.12*s
    faecher(g,T(0,cy+.05*s,zf,-.1,0,0),P,[3,3,5][a],s);kristallkugel(g,T(0,cy-.14*s,zt+.16*s),P,.19*s)
    if a==2:[torus(q*s,.022,P.ring,g,T(0,cy,zf+.72*s,pi/2+w,0,v),64,6) for q,w,v in((.95,-.12,.0),(1.08,.2,.5))]
    # Vor dem Haus: Flakon, Würfel, Schachtisch, Laternen
    f=[1.0,1.5,1.9][a]*G;x,y=-1.45*G,-.72*G
    if a:drehk([(.3*G,z0-.02),(.26*G,z0+.06),(.2*G,z0+.12),(.2*G,z0+.16+.12*a),(.27*G,z0+.2+.12*a),(.27*G,z0+.24+.12*a)],P.wand2,20,.01,g,T(x,y,0));flakon(g,T(x,y,z0+.24+.12*a,0,0,.25),P,P.glas[1],0,f)
    else:Netz().box((x,y,z0+.11),(.42*G,.42*G,.22)).ob(P.holz,.02,2,True,g);flakon(g,T(x,y,z0+.22,0,0,.25),P,P.glas[1],0,f)
    x,y=1.42*G,-.75*G;q=[.36,.4,.46][a]*G;wuerfel(g,T(x,y,z0,0,0,.5),P,q)
    if a:wuerfel(g,T(x+.03,y+.02,z0+q,0,0,-.35),P,q*.74);wuerfel(g,T(x-.52*G,y-.3*G,z0,0,0,1.1),P,q*.62)
    if a==2:wuerfel(g,T(x+.4*G,y+.42*G,z0,0,0,.2),P,q*.8)
    if a:schachtisch(g,T(.72*G,-1.55*G,z0,0,0,.3),P,(1.0+.12*a)*G);[laterne(g,k*.8*G,cy-rw-.32,z0,P,.95*G) for k in(-1,1)]
    if a==2:# schwebende Karten und Wimpel
        for i,(w,q,zz) in enumerate(((-2.2,1.25,.55),(-.9,1.35,.8),(.35,1.05,1.25),(2.6,1.15,1.0))):karte(g,T(q*cos(w)*1.3*s,cy-.3+q*sin(w)*.3,zt+zz*.9*s-.5,U(-.4,.4),U(-.5,.5),U(-.6,.6)),('karo','herz','pik','kreuz')[i],P,.5*s,False)
        for k in(-1,1):x,y=k*1.86*G,.2*G;rohr([(x,y,z0),(x,y,z0+2.3*G)],.035,P.rahmen,8,g,None,1);kugel((x,y,z0+2.34*G),.06,P.rahmen,g,n=10);e=leer(T(x-k*.02,y-.05,z0+2.2*G,0,0,0,G),g);platte2d([(-.2,0),(.2,0),(.2,-.62),(0,-.8),(-.2,-.62)],.025,P.stoff,.004,e);symbol(e,'herz' if k<0 else 'pik',pal_weiss(P),.24,0,-.34,-.022)
    if P.extra:P.extra(g,a,dict(cy=cy,r=r,h=h,zs=zs,zt=zt,z0=z0,rw=rw,s=s))
def pal_weiss(P):# Zeichen auf dunklem Stoff: beide Farben hell
    q=types.SimpleNamespace(**vars(P));q.kschw=P.karte;q.krot=P.karte;return q
def punkte(M):# Laternen in Bildschirm-Koordinaten des Dorfs (1 Baueinheit = 28.76 px), wie FEUER in dorf.js
    bpy.context.view_layer.update();L=[]
    for par,p,s in LICHT:v=(M@par.matrix_world if M is not None else par.matrix_world)@V(p);L.append([round((v.x+v.y)*.7071*28.76,1),round(((v.x-v.y)*.35355-v.z*.866)*28.76,1),s])
    return L
