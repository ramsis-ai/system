# Greif und Begleiter in 3D: python tiere2.py greif|kater|eule|welpe|drache <Proben> <Breite> [t]   Blickrichtung -y, Ausgabe t_<name>.png
import tiere;from tiere import *
def nur(o):o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
def federn(par,L,m,rund=.55,wo=.0):# viele Federn in einem Netz: (Wurzel, Richtung, Normale, Länge, Breite, Biegung, hell)
    N=Netz();S_=7
    for p,d,n,l,w,bg,c in L:
        p,d,n=V(p),V(d).normalized(),V(n).normalized();n=(n-d*n.dot(d)).normalized();s=d.cross(n);v=[];C=[]
        for i in range(S_+1):
            t=i/S_;q=w*(min(1,.35+2.6*t))*(1 if t<rund else max(0,(1-((t-rund)/(1-rund))**2.2))**.6)+.004;z=p+d*l*t-n*bg*l*t*t+s*wo*l*t*t;h=c*(1.05-.5*t**3);v+=[tuple(z-s*q-n*w*.22),tuple(z+n*w*.12),tuple(z+s*q-n*w*.22)];C+=[(h*.86,)*3,(h*1.12,)*3,(h*.92,)*3]
        N.add(v,[(i*3+j,i*3+j+1,i*3+j+4,i*3+j+3) for i in range(S_) for j in(0,1)],C[0]) if 0 else None
        k=len(N.v);N.v+=v;N.f+=[(k+i*3+j,k+i*3+j+1,k+i*3+j+4,k+i*3+j+3) for i in range(S_) for j in(0,1)];N.c+=C;N.n=len(N.v)
    return N.ob(m,0,1,True,par)
def kralle(par,x,y,z,s,m,mk,hinten=True,winkel=(-.55,0,.55),b=0):# Vogelfuß
    for w in winkel+((pi,) if hinten else()):
        d=V((sin(w),-cos(w),0));l=s*(1 if w!=pi else .65);p=V((x,y,z));rohr([tuple(p),tuple(p+d*l*.45+V((0,0,.03*s))),tuple(p+d*l+V((0,0,-(z-b)*.55)))],lambda t:s*(.17-.05*t),m,8,par);q=p+d*l+V((0,0,-(z-b)*.55));rohr([tuple(q),tuple(q+d*l*.25+V((0,0,.05*s))),tuple(q+d*l*.45+V((0,0,-(z-b)*.42)))],lambda t:s*.1*(1-t)+.004,mk,7,par)
def auge2(par,k,x,y,z,r,iris,pup=(.45,1),weiss=None,rich=(0,-1,0),sch=1):# großes Auge mit Glanzpunkt
    d=V((k*rich[0],rich[1],rich[2])).normalized();p=V((k*x,y,z))
    T_=[kugel(tuple(p+d*r*.16),r,iris,par,n=24),kugel(tuple(p+d*r*.16),r,schwarz,par,(pup[0],1.2,pup[1]),28),nur(kugel(tuple(p+d*r*.16+V((-.24*r,-1.12*r,.34*r))),r*.2,leucht('#ffffff',1.6),par,n=10))]
    for o in T_:o['auge']=tuple(p)
def greif():# Löwenleib, Adlerkopf, erhobene Schwingen
    S(7);gf=mat('#c98a34',0,.75,.3,7,.3,'#ffd890',.6,'#3a1c06',.14,sheen=.3);ws=mat('#e8dcc4',0,.75,.25,7,.35,'#ffffff',.6,'#6a5434',.12,sheen=.2);br=mat('#8a5a26',0,.75,.3,7,.3,'#e0b070',.6,'#241004',.14);gelb=mat('#f0aa1e',.05,.42,.2,9,.4,'#ffe890',.6,'#6a3604',.1);kr=mat('#2a2220',.2,.3,.1,7,.6,'#a89a90',.4,'#000000',.05);blauz=mat('#1d4fa0',0,.7,.35,8,.3,'#7ab0ff',.5,'#04102a',.1);auge=leucht('#ffb020',1.7,'#ffe890');glut=leucht('#ffb830',1.7,'#fff0b0')
    f=Feld();f.e((0,-.75,1.95),(.6,.8,.78),k=.3);f.k((0,-.4,1.9),(0,1.05,1.85),.55,.4,.3);f.e((0,1.2,1.85),(.46,.58,.54),k=.3);f.k((0,-1.0,2.3),(0,-1.5,3.05),.52,.36,.3)
    f.e((0,-1.72,3.3),(.4,.46,.4),k=.15);f.e((0,-2.05,3.24),(.25,.24,.24),k=.12);f.b((.19,-1.98,3.47),(.26,.4,.08),(.25,0,-.25),.03,.06);f.e((.29,-2.02,3.34),(.1,.1,.08),(0,0,.4),.03,1)
    VB={1:[(.45,-.95,1.7,.32),(.48,-1.3,1.15,.2),(.47,-1.42,.55,.11),(.47,-1.5,.2,.1)],-1:[(-.45,-.8,1.7,.32),(-.48,-.55,1.12,.2),(-.47,-.3,.55,.11),(-.47,-.38,.2,.1)]};HB={1:[(.4,1.15,1.65,.4),(.44,.75,1.12,.25),(.44,1.1,.62,.14),(.44,.8,.2,.13)],-1:[(-.4,1.25,1.65,.4),(-.44,1.1,1.1,.25),(-.44,1.65,.68,.14),(-.44,1.55,.2,.13)]}
    for k_,P_ in VB.items():f.kette(P_[:2],.12,0)
    HF=[]
    for k_,P_ in HB.items():f.kette(P_,.12,0);x,y,z,_=P_[-1];HF.append((x,y-.15));f.e((x,y-.15,.13),(.2,.28,.14),k=.1,mir=0);[f.e((x+dx,y-.38+abs(dx)*.4,.1),(.07,.12,.085),k=.05,mir=0) for dx in(-.12,0,.12)]
    lo,hi=(-1.0,-2.6,-.05),(1.0,2.0,3.9);h=.022;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,gf,g,par=r,farbe=lambda v:np.where((v[:,1]<-.95+.35*(v[:,2]-2))[:,None],np.array([[1.18,1.5,2.6]]),1.0))
    fell(r,g,lo,h,lambda x,y,z:0 if y<-.35 or z<.35 else(.1 if z<1.2 else .19),gf,2600)
    fell(r,g,lo,h,lambda x,y,z:0 if y>-.2 or z<1.05 or y<-2.12 else(.2 if z>3.0 else .4 if y<-.6 else .32),ws,3300,seed=8,hell=.35,zug=lambda x,y,z:(.25*np.sign(x),.25,-1) if y>-1.5 or z<2.6 else (.1*np.sign(x),1,-.35))
    fell(r,g,lo,h,lambda x,y,z:0 if y>-.1 or y<-1.9 or not 1.0<z<1.55 else .26,br,300,seed=2,zug=(0,.2,-1))
    # Schnabel, Augen, Federohren
    rohr([(0,-2.12,3.3),(0,-2.42,3.32),(0,-2.66,3.14),(0,-2.68,2.9)],lambda t:.2*(1-t)**.65+.012,gelb,14,r);rohr([(0,-2.1,3.12),(0,-2.34,3.08),(0,-2.5,3.0)],lambda t:.13*(1-t)**.7+.01,gelb,12,r);rohr([(.16,-2.12,3.17),(.1,-2.4,3.15),(0,-2.55,3.05),(-.1,-2.4,3.15),(-.16,-2.12,3.17)],.013,kr,6,r)
    for k_ in(-1,1):kugel((k_*.27,-2.03,3.35),.115,auge,r,n=22);kugel((k_*.3,-2.05,3.35),.115,schwarz,r,(.86,.62,.62),18);kugel((k_*.07,-2.35,3.37),.022,kr,r,n=8);federn(r,[((k_*(.22+.03*i),-1.72+.09*i,3.55),(k_*.35,.62+.1*i,.95-.12*i),(k_,-.4,0),.62-.07*i,.075,.15,1) for i in range(4)],ws)
    federn(r,[((U(-.16,.16),-1.7+.12*i,3.68-.03*i),(U(-.3,.3),1,.5-.09*i),(0,-.3,1),.42,.07,.2,U(.9,1.1)) for i in range(7)],ws)
    # Vorderbeine: Adlerfänge
    for P_ in VB.values():rohr([p[:3] for p in P_[1:]],lambda t:.135-.03*t,gelb,12,r);p=P_[-1];kralle(r,p[0],p[1],.17,.42,gelb,kr);a_,b_=V(P_[1][:3]),V(P_[2][:3]);[torus(.125-.01*i,.02,gelb,r,T(*a_.lerp(b_,.35+.3*i))@(b_-a_).to_track_quat('Z','Y').to_matrix().to_4x4(),16,5) for i in range(3)]
    for x,y in HF:[zahn((x+dx,y-.34+abs(dx)*.4,.09),(x+dx*1.15,y-.52+abs(dx)*.4,.02),.042,kr,r) for dx in(-.12,0,.12)]
    P_=[(0,1.65,2.0),(0,2.05,2.05),(.1,2.45,1.75),(.15,2.85,1.6),(.12,3.15,1.95),(.05,3.2,2.3)];rohr(P_,lambda t:.1-.045*t,gf,12,r);sf=Feld();sf.e((.05,3.2,2.35),(.13,.13,.26),mir=0);lo2=(-.4,2.7,1.8);fell(r,sf.gitter(lo2,(.5,3.7,2.9),.04),lo2,.04,lambda x,y,z:.36,br,420,seed=9,zug=(.05,.2,1))
    # Schwingen: Handschwingen, Armschwingen, Deckfedern
    for k_ in(-1,1):
        Q=[V((k_*.42,-.55,2.4)),V((k_*.95,-.05,3.25)),V((k_*1.3,-.62,4.25)),V((k_*1.45,-.35,4.75))];n_=V((k_,-.25,.12));rohr([tuple(q) for q in Q],lambda t:.15*(1-t)+.05,ws,12,r);wf=Feld();wf.kette([(*q,.16-.035*i) for i,q in enumerate(Q)],.1,0);lw=tuple(min(q[i] for q in Q)-.35 for i in range(3));hw=tuple(max(q[i] for q in Q)+.35 for i in range(3));fell(r,wf.gitter(lw,hw,.04),lw,.04,lambda x,y,z:.26,ws,620,seed=11,hell=.35,zug=(k_*.1,1,-.2));A_=lambda t:Q[min(2,int(t*3))].lerp(Q[min(2,int(t*3))+1],t*3-min(2,int(t*3)));B_=[]
        ri=lambda t:V((k_*(.16+.12*t),1.0,-.55+1.9*t**1.7))
        lay=lambda n,l0,l1,w,t0,t1,off,hell:[(tuple(A_(t0+(t1-t0)*i/(n-1))+n_*off+V((U(-.01,.01),0,0))),tuple(ri(t0+(t1-t0)*i/(n-1))+V((0,0,U(-.03,.03)))),tuple(n_),(l0+(l1-l0)*(i/(n-1))**1.2)*U(.96,1.04),w,.1,hell*U(.92,1.06)) for i in range(n)]
        federn(r,lay(17,1.1,2.5,.17,.12,1.0,-.03,1),br,.75);federn(r,lay(16,.85,1.55,.15,.1,.98,.035,1),gf,.7);federn(r,lay(17,.6,.9,.13,.06,.97,.085,1),ws,.65);federn(r,lay(18,.32,.46,.1,.04,.96,.135,1.05),ws,.6)
    # Sattel und Brustband
    a=Feld();a.b((0,.42,2.5),(1.4,.85,1.3),r=.12,k=0,mir=0);ruest(r,g,a,lo,hi,h,blauz,glut,.17);a=Feld();a.b((0,.4,2.7),(.66,.6,.9),r=.1,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,dgold,.27)
    [rohr([(k_*.4,-.75,2.62),(k_*.36,-1.3,2.3),(0,-1.62,2.12)],.045,dgold,8,r) for k_ in(-1,1)];kristall((0,-1.68,2.02),.15,.42,leucht('#5cc8ff',1.5,'#d0f2ff'),r,(.2,0,0),6,.45)
    return dict(ziel=(0,.6,2.95),breite=8.2)
def ohr(par,k,p,h,b,m,mi,kipp=.2,vorn=.1):
    e=leer(T(k*p[0],p[1],p[2],-vorn,k*kipp,-k*.25),par);Netz().add([(-b,-b*.4,-.12),(b,-b*.4,-.12),(b*.85,b*.7,-.12),(-b*.85,b*.7,-.12),(0,b*.15,h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]).ob(m,.05,3,True,e);Netz().add([(-b*.6,-b*.48,-.02),(b*.6,-b*.48,-.02),(0,-.03,h*.72)],[(0,1,2)]).ob(mi,0,1,False,e)
def kater():# Schattenkater: sitzt, Schwanzspitze brennt violett
    S(8);fe=mat('#3a2c5e',0,.7,.3,7,.3,'#b8a0f0',.7,'#08040f',.15,sheen=.5);inn=mat('#8a5ac8',0,.7,.2,7,.2,'#e0c0ff',.5,'#2a1050',.1);iris=leucht('#b04cff',1.35,'#d898ff');gl=leucht('#b070ff',1.8,'#f0dcff');nase=mat('#ff9ac8',0,.4,.1,6,.2,'#ffffff',.4,'#803050',.05);fl=[vflamm('#ffffff','#b45cff','#5a18e0',1.6),vflamm('#f0d8ff','#8a34ff','#3a0ab8',1.5)]
    f=Feld();f.k((0,.38,.78),(0,-.12,1.6),.68,.42,.3);f.e((.42,.32,.5),(.36,.6,.48),k=.15);f.k((.23,-.42,1.2),(.23,-.62,.2),.21,.15,.12);f.e((.23,-.74,.14),(.18,.25,.14),k=.08);f.e((.56,-.32,.13),(.17,.34,.13),k=.08);f.e((0,-.34,2.32),(.72,.6,.6),k=.12);f.e((.34,-.66,2.12),(.27,.22,.21),k=.15);f.e((.11,-.92,2.1),(.15,.12,.11),k=.06);f.e((0,-.86,1.97),(.13,.13,.09),k=.06);f.e((.29,-.9,2.4),(.15,.1,.15),k=.05,op=1)
    lo,hi=(-1.15,-1.3,-.05),(1.15,1.2,3.1);h=.02;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,fe,g,par=r);fell(r,g,lo,h,lambda x,y,z:0 if z<.3 or(y<-.62 and z>1.85) else(.22 if y<-.2 and 1.1<z<1.75 else .2 if abs(x)>.55 and 1.9<z<2.3 else .11),fe,4200,hell=.45,zug=lambda x,y,z:(.3*np.sign(x),.2,-1) if z<1.9 else (.6*np.sign(x),.8,-.4))
    for k in(-1,1):
        auge2(r,k,.285,-.82,2.41,.18,iris,(.55,.88),None,(.25,-1,0));ohr(r,k,(.42,-.3,2.82),.62,.27,fe,inn,.22);[rohr([(k*.17,-.98,2.1-.05*j),(k*.55,-1.02,2.16-.1*j),(k*.95,-.92,2.2-.19*j)],lambda t:.011*(1-t)+.003,gl,5,r) for j in range(3)];[rohr([(k*.23+dx,-.95,.2),(k*.23+dx,-.985,.1)],.012,schwarz,5,r,None,1) for dx in(-.06,.06)]
    kugel((0,-1.045,2.15),.05,nase,r,(1.3,.8,.8),12);[rohr([(0,-1.05,2.1),(k*.05,-1.06,2.03),(k*.13,-1.03,2.04)],.011,schwarz,5,r) for k in(-1,1)];platte2d([(.13*cos(w)-(.0 if i<12 else 0),.13*sin(w)) for i,w in enumerate(np.linspace(.9,2*pi-.9,12))]+[(.045+.1*cos(w),.1*sin(w)) for w in np.linspace(2*pi-1.15,1.15,12)],.03,gl,.003,r,T(-.02,-.905,2.72,-.42,0,0))
    P_=[(.1,1.0,.35),(.75,1.15,.22),(1.12,.55,.2),(1.08,-.1,.22),(.95,-.5,.42)];rohr(P_,lambda t:.17-.05*t,fe,12,r);sf=Feld();sf.kette([(*p,.16) for p in P_],.1,0);lo2=(-.3,-.9,-.05);fell(r,sf.gitter(lo2,(1.6,1.6,.9),.04),lo2,.04,lambda x,y,z:.14,fe,700,seed=9,zug=(.1,-.6,.3));[flz(r,(.95+U(-.07,.07),-.5+U(-.07,.07),.42),(.95+U(-.25,.3),-.55+U(-.25,.2),.85+U(0,.5)),U(.06,.11),fl[i%2],.2) for i in range(12)]
    a=Feld();a.b((0,-.2,1.82),(1.6,1.6,.11),(.2,0,0),r=.03,k=0,mir=0);ruest(r,g,a,lo,hi,h,mat('#3a1c6a',.0,.6,.3,6,.3,'#c090ff',.5,'#0a0418',.1),dgold,.045,.016);kristall((0,-.8,1.58),.1,.28,gl,r,(.15,0,0),6,.45)
    return dict(ziel=(.05,.05,1.6),breite=4.2)
def eule():# Weise Eule auf Büchern, Doktorhut und Brille
    S(9);br=mat('#8a5528',0,.75,.3,7,.3,'#e8b478',.6,'#241004',.14,sheen=.3);db=mat('#5c3414',0,.75,.3,7,.3,'#c08a50',.6,'#160802',.14);cr=mat('#ecd6a8',0,.75,.25,7,.3,'#ffffff',.5,'#6a4a20',.1);gelb=mat('#f0a020',.05,.42,.2,9,.4,'#ffe890',.6,'#6a3604',.1);kr=mat('#2a2220',.2,.3,.1,7,.6,'#a89a90',.4,'#000000',.05);iris=leucht('#ffa818',1.5,'#ffe070');bl_=mat('#1f3f86',0,.65,.3,7,.3,'#7aa0f0',.6,'#040a20',.1)
    r=leer();z0=.62
    for i,(m,w,z) in enumerate(((mat('#8a2030',0,.6,.3,6,.4,'#ff9090',.5,'#200408',.1),.12,0),(mat('#1e6a5a',0,.6,.3,6,.4,'#80f0d0',.5,'#041814',.1),-.2,.31))):e=leer(T(0,.05,z,0,0,w),r);[Netz().box((0,0,q),(2.0-.15*i,1.5,.05)).ob(m,.015,2,True,e) for q in(.025,.285)];Netz().box((.02,0,.155),(1.88-.15*i,1.4,.22)).ob(mat('#f0e2c0',0,.9,.2,30,.2,None,.5,'#a08858',.05),.01,1,True,e);Netz().box((-.98+.075*i,0,.155),(.06,1.5,.3)).ob(m,.02,2,True,e);[Netz().box((-.985+.075*i,y,.155),(.075,.05,.31)).ob(dgold,.01,1,True,e) for y in(-.5,.5)]
    f=Feld();f.e((0,.05,z0+1.05),(.72,.66,.92),k=.2);f.e((0,-.04,z0+2.1),(.76,.62,.6),k=.2);f.e((.3,-.5,z0+2.12),(.3,.14,.31),k=.1);lo,hi=(-1.1,-1.1,.5),(1.1,1.1,3.6);h=.022;g=f.gitter(lo,hi,h);bauch=lambda x,y,z:y<-.25 and z<z0+1.6 and abs(x)<.56-.25*abs(z-z0-.95)
    f.netz(lo,hi,h,br,g,par=r);ge=lambda x,y,z:abs(x)>.02 and y<-.42 and (abs(x)-.31)**2+(z-z0-2.12)**2<.31**2
    fell(r,g,lo,h,lambda x,y,z:0 if bauch(x,y,z) or ge(x,y,z) or z<z0+.2 else(.2 if z>z0+1.65 else .3),br,3600,hell=.4,zug=lambda x,y,z:(.2*np.sign(x),.3,-1) if z<z0+1.8 else (.4*np.sign(x),1,-.3));fell(r,g,lo,h,lambda x,y,z:.2 if bauch(x,y,z) else 0,cr,900,seed=3,hell=.3,zug=(0,-.1,-1))
    for k in(-1,1):
        n=26;federn(r,[((k*.31+.1*cos(w),-.62-.03,z0+2.12+.1*sin(w)),(cos(w),.18,sin(w)),(0,-1,0),.27,.05,-.05,U(.92,1.08)) for w in np.arange(n)*2*pi/n],cr,.6);auge2(r,k,.31,-.66,z0+2.12,.175,iris,(.76,.78),None,(.06,-1,0));torus(.25,.024,dgold,r,T(k*.31,-.8,z0+2.12,pi/2,0,0),36,8)
        rohr([(k*.55,-.78,z0+2.16),(k*.76,-.45,z0+2.2),(k*.8,-.1,z0+2.2)],.018,dgold,6,r)
        federn(r,[((k*(.28+.05*i),-.42+.1*i,z0+2.5),(k*(1.3+.2*i),.2,.55-.12*i),(k*.3,-1,0),.52-.06*i,.07,.1,1) for i in range(4)],db)
        # angelegte Flügel
        F_=[]
        for lage,(n,l,w,zz) in enumerate(((9,1.0,.12,1.05),(9,.7,.12,1.35),(9,.46,.11,1.62))):
            for i in range(n):t=i/(n-1);F_.append(((k*(.8+.03*lage-.16*(2*t-.8)**2),-.42+.95*t,z0+zz+.05*lage-.1*t),(k*-.1,.42,-1),(k,-.45+.95*t,.12),l*(.55+.6*t),w,.14,(1.0,1.25,1.5)[lage]*U(.93,1.05)))
        federn(r,F_[:9],br,.7);federn(r,F_[9:18],br,.7);federn(r,F_[18:],br,.7);kralle(r,k*.3,-.42,z0+.12,.34,gelb,kr,False,b=z0)
    torus(.06,.022,dgold,r,T(0,-.84,z0+2.12,pi/2,0,0),16,6);rohr([(0,-.68,z0+2.02),(0,-.88,z0+1.92),(0,-.87,z0+1.74)],lambda t:.11*(1-t)**.7+.01,gelb,10,r);federn(r,[((x,.55,z0+.45),(x*.5,.75,-.75),(0,1,.5),.6,.11,.1,1) for x in(-.3,-.15,0,.15,.3)],db)
    e=leer(T(.03,.02,z0+2.62,-.12,.08,0),r);drehk([(.5,-.12),(.52,.1),(.48,.18)],bl_,28,.01,e);Netz().box((0,0,.2),(1.45,1.45,.06),T(rz=pi/4)).ob(bl_,.02,2,True,e);kugel((0,0,.24),.06,dgold,e,n=12);q=.92;rohr([(0,0,.25),(-.45,-.3,.26),(-.68,-.46,.2),(-.7,-.48,-.2)],.018,dgold,6,e);rohr([(-.7,-.48,-.18),(-.7,-.48,-.48)],lambda t:.05+.04*t,dgold,10,e,None,1)
    return dict(ziel=(0,0,1.95),breite=4.6)
def welpe():# Schattenwolf-Welpe: sitzt, Kopf schief, Zunge raus
    S(10);fe=mat('#4a5aa8',0,.75,.3,7,.3,'#b8c8ff',.7,'#060818',.16,sheen=.4);ws=mat('#dfe6ff',0,.75,.25,7,.3,'#ffffff',.5,'#5a6aa0',.1);inn=mat('#8a9ae8',0,.7,.2,7,.2,'#e0e8ff',.5,'#202a60',.1);iris=leucht('#28a8ff',1.4,'#8ae0ff');gl=leucht('#4cc4ff',1.8,'#d8f6ff');zu=mat('#ff7a9a',0,.4,.2,6,.2,'#ffd0dc',.4,'#80203a',.05)
    f=Feld();f.k((0,.42,.8),(0,-.18,1.6),.62,.46,.3);f.e((.42,.36,.5),(.36,.56,.48),k=.15);f.k((.27,-.42,1.25),(.27,-.6,.22),.23,.18,.12);f.e((.27,-.74,.16),(.22,.29,.16),k=.08);f.e((.58,-.28,.14),(.19,.36,.14),k=.08);f.e((0,-.4,2.35),(.66,.6,.56),k=.12);f.k((0,-.8,2.18),(0,-1.25,2.12),.31,.2,.14);f.e((.36,-.6,2.12),(.27,.25,.24),k=.15);f.k((0,-.8,2.0),(0,-1.12,1.93),.18,.12,.06);f.e((.28,-.88,2.46),(.14,.11,.14),k=.05,op=1)
    lo,hi=(-1.15,-1.6,-.05),(1.15,1.3,3.1);h=.02;g=f.gitter(lo,hi,h);r=leer();hell_=lambda x,y,z:(y<-.45 and .7<z<1.85 and abs(x)<.36) or(z>1.8 and y<-.55 and (z<2.12 or(abs(x)<.13 and z<2.3)))
    f.netz(lo,hi,h,fe,g,par=r,farbe=lambda v:np.where(((v[:,1]<-.5)&(v[:,2]<2.12)&(v[:,2]>.7)&(abs(v[:,0])<.42)|((v[:,1]<-.9)&(v[:,2]>1.8)&(v[:,2]<2.3)))[:,None],np.array([[8.5,6.6,2.1]]),1.0));zg=lambda x,y,z:(.3*np.sign(x),.15,-1) if z<1.9 else (.7*np.sign(x),.8,-.35)
    fell(r,g,lo,h,lambda x,y,z:0 if hell_(x,y,z) or z<.3 or(y<-.75 and z>1.8) else(.34 if abs(x)>.45 and 1.85<z<2.4 else .24),fe,4200,hell=.45,zug=zg);fell(r,g,lo,h,lambda x,y,z:(.3 if z<1.85 else .16 if y>-.95 else 0) if hell_(x,y,z) else 0,ws,1100,seed=3,hell=.2,zug=zg)
    for k in(-1,1):auge2(r,k,.27,-.83,2.47,.165,iris,(.74,.78),None,(.22,-1,0));ohr(r,k,(.4,-.32,2.78),.72,.27,fe,inn,.16);rohr([(k*.15,-.98,2.735),(k*.27,-.95,2.75),(k*.4,-.84,2.665)],.025,ws,6,r);[rohr([(k*.27+dx,-.98,.24),(k*.27+dx,-1.03,.1)],.013,schwarz,5,r,None,1) for dx in(-.07,.07)]
    kugel((0,-1.44,2.2),.1,schwarz,r,(1.25,.8,.8),16);[rohr([(0,-1.45,2.13),(k*.06,-1.42,2.03),(k*.2,-1.2,2.03)],.013,schwarz,5,r) for k in(-1,1)];e=leer(T(.0,-1.2,1.93,.45,0,0),r);platte2d([(-.075,.02),(-.085,-.2),(-.05,-.3),(.05,-.3),(.085,-.2),(.075,.02)],.04,zu,.018,e)
    P_=[(-.1,.95,.5),(-.5,1.25,.75),(-.95,1.15,1.2),(-1.1,.95,1.75)];rohr(P_,lambda t:.12+.12*sin(t*pi),fe,12,r);sf=Feld();sf.kette([(*p,q) for p,q in zip(P_,(.13,.23,.27,.1))],.1,0);lo2=(-1.8,.3,.0);fell(r,sf.gitter(lo2,(.4,2.0,2.4),.045),lo2,.045,lambda x,y,z:.34,fe,620,seed=9,zug=(-.3,0,1));fell(r,sf.gitter(lo2,(.4,2.0,2.4),.045),lo2,.045,lambda x,y,z:.36 if z>1.55 else 0,ws,120,seed=5,zug=(-.1,0,1))
    a=Feld();a.b((0,-.25,1.84),(1.7,1.7,.14),(.3,0,0),r=.03,k=0,mir=0);ruest(r,g,a,lo,hi,h,leder,dgold,.07,.018);drehk([(.17,-.03),(.19,0),(.17,.03)],dgold,22,.01,r,T(0,-.93,1.42,pi/2-.2,0,0));nur(platte2d([(-.02,-.1),(-.02,.1),(.08,.02),(.02,-.02),(.02,-.1)],.03,gl,0,r,T(0,-.975,1.42)))
    return dict(ziel=(-.05,.0,1.6),breite=4.3)
def drache():# Babydrache: sitzt, Flügel offen, kleine Flamme
    S(11);ha=mat('#2fa36c',0,.5,.35,11,.45,'#a8ffd0',.6,'#04281a',.12,coat=.25);ba=mat('#f4dfa0',0,.55,.2,7,.3,'#ffffff',.5,'#8a6420',.08);ho=mat('#f0e0b0',.05,.4,.2,8,.4,'#ffffff',.5,'#7a5a28',.08);me_=mat('#f08038',0,.55,.25,5,.35,'#ffd0a0',.5,'#6a1c04',.12);kn=mat('#b84a18',0,.55,.2,6,.4,'#ffb080',.5,'#3a0c02',.1);iris=leucht('#ffc020',1.6,'#fff0a0');bk=mat('#ff9a90',0,.8,0,5,0,None,0,var=0);fl=[vflamm('#ffffc0','#ffa020','#f04808',1.6),vflamm('#fff0a0','#ff7a14','#d82004',1.6)]
    f=Feld();f.k((0,.3,.78),(0,-.08,1.55),.68,.42,.3);f.e((.48,.12,.45),(.32,.52,.42),k=.14);f.e((.52,-.42,.16),(.2,.36,.16),k=.1);f.k((.36,-.25,1.5),(.5,-.6,1.2),.15,.11,.1);f.e((.46,-.72,1.18),(.12,.14,.1),k=.06);f.k((0,-.1,1.6),(0,-.3,2.1),.34,.3,.2);f.e((0,-.36,2.5),(.7,.64,.58),k=.15);f.k((0,-.75,2.36),(0,-1.2,2.32),.42,.34,.2);f.e((.17,-1.42,2.5),(.13,.13,.1),k=.08);f.e((.17,-1.55,2.53),(.045,.05,.04),k=.02,op=1);f.b((0,-1.35,2.2),(1.2,.9,.025),(.08,0,0),.01,.02,1);f.e((.33,-.86,2.68),(.17,.12,.18),k=.05,op=1)
    lo,hi=(-1.1,-1.75,-.05),(1.1,1.2,3.2);h=.02;g=f.gitter(lo,hi,h);r=leer();f.netz(lo,hi,h,ha,g,par=r)
    a=Feld();a.e((0,-.75,1.0),(.42,.75,.85),k=0,mir=0);gg=g-.03;s_=a.gitter(lo,hi,h)
    for i in range(6):b=Feld();b.b((0,-.5,.42+.235*i),(1.6,1.4,.2),(.25,0,0),r=.05,k=0,mir=0);f.netz(lo,hi,h,ba,np.maximum(np.maximum(g-.045,s_),np.maximum(b.gitter(lo,hi,h),-(g+.06))),par=r)
    b=Feld();b.e((0,-1.25,2.02),(.4,.6,.17),k=0,mir=0);f.netz(lo,hi,h,ba,np.maximum(np.maximum(g-.012,b.gitter(lo,hi,h)),-(g+.05)),par=r)
    for k in(-1,1):
        auge2(r,k,.33,-.8,2.7,.2,iris,(.66,.86),None,(.3,-1,.05));horn_((k*.32,-.12,2.95),(k*.5,.12,3.35),(k*.42,.38,3.68),.15,r,ho);nur(kugel((k*.52,-.93,2.42),.1,bk,r,(.7,.6,.6),12));platte2d([(0,0),(.35,.18),(.42,.02),(.3,-.05),(.34,-.18),(.1,-.12)] if k>0 else [(0,0),(-.35,.18),(-.42,.02),(-.3,-.05),(-.34,-.18),(-.1,-.12)],.06,me_,.015,r,T(k*.56,-.32,2.5,0,-k*.25,k*.35,1.25));[zahn((k*.52+dx,-.72,.12),(k*.52+dx,-.92,.04),.05,ho,r) for dx in(-.11,0,.11)];[zahn((k*.46+dx,-.82,1.18),(k*.46+dx,-.93,1.13),.025,ho,r) for dx in(-.05,.05)];zahn((k*.2,-1.42,2.24),(k*.2,-1.44,2.12),.03,ho,r)
        # Flügel
        q=lambda x,y,z:(k*x,y,z);A0,E,W_=q(.3,.35,1.75),q(.85,.75,2.45),q(1.15,.62,3.1);F=[q(1.0,1.0,3.95),q(1.85,1.15,3.45),q(2.05,1.15,2.6),q(1.6,.95,1.85)];rohr([A0,E,W_],lambda t:.1-.03*t,kn,10,r);[rohr([W_,tuple(V(W_).lerp(V(p),.5)+V((0,.12,.06))),p],lambda t:.055*(1-t)+.012,kn,8,r) for p in F];zahn(W_,q(1.05,.4,3.35),.06,ho,r);v=[];fc=[];R_=F+[q(.42,.55,1.35)]
        for i in range(4):
            a_,b_=V(R_[i]),V(R_[i+1]);n=8;m_=6;o=len(v)
            for u in range(n+1):
                for w in range(m_+1):s=u/n;t=w/m_;e_=a_.lerp(b_,s);e_=e_.lerp(V(W_),.28*sin(pi*s));p=V(W_).lerp(e_,t);bg=V(W_).lerp(a_,.5)*0;v.append(tuple(p+V((0,.12*sin(pi*t)*(1 if i<3 else .6)+.1*sin(pi*s)*t,.06*sin(pi*t)))))
            fc+=[(o+u*(m_+1)+w,o+u*(m_+1)+w+1,o+(u+1)*(m_+1)+w+1,o+(u+1)*(m_+1)+w) for u in range(n) for w in range(m_)]
        Netz().add(v,fc).ob(me_,0,1,True,r)
    P_=[(0,.75,.35),(-.45,1.3,.25),(-1.05,1.2,.2),(-1.35,.6,.22),(-1.3,.1,.4)];rohr(P_,lambda t:.34*(1-t)**.8+.05,ha,14,r);platte2d([(0,-.05),(-.22,.12),(-.1,.2),(0,.48),(.1,.2),(.22,.12)],.07,me_,.02,r,T(-1.3,.08,.4,.15,0,.7))
    Z=[(0,.32,2.98,.2),(0,.3,2.6,.2),(0,.32,2.15,.18),(0,.5,1.75,.2),(0,.78,1.35,.2),(0,.98,.95,.18),(-.12,1.08,.62,.15)];[Netz().add([(x-.045,y-.08,z-.1),(x+.045,y-.08,z-.1),(x,y+.02,z+.12),(x,y+s*1.3,z+s*.55)],[(0,1,3),(1,2,3),(2,0,3),(2,1,0)]).ob(me_,.012,2,True,r) for x,y,z,s in Z]
    [flz(r,(U(-.05,.05),-1.55,2.22),(U(-.16,.16),-1.95-U(0,.25),2.45+U(-.1,.55)),U(.1,.16),fl[i%2],.18) for i in range(13)]
    return dict(ziel=(.05,.05,1.95),breite=5.2)
if __name__=='__main__':
    import time
    for w in sys.argv[1].split(','):
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)];t0=time.time();PR=int(sys.argv[2]);W=int(sys.argv[3]);tr='t' in sys.argv[4:];kw=dict(greif=greif,kater=kater,eule=eule,welpe=welpe,drache=drache)[w]();o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#3a4a7a',0,.8,.4,5),0);o.is_shadow_catcher=tr
        szene(W=W,H=W,proben=PR,aus=f't_{w}.png',richt=(10,-8.5,4.2) if w=='greif' else (6,-10,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0) if w=='greif' else (-.6,-1,1.1),schein=.6,**kw);print(w,round(time.time()-t0),'s',flush=True)
