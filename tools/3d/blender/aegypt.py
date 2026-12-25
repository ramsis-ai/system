# Stilprobe Ägypten als Zeitalter: Pyramiden in jedem Gebäude. python aegypt.py <name> 5 [Proben] [Breite] [t]
# Erkennungszeichen: Sandsteinsockel mit Friesen, Pyramidenform als Grundform, Goldspitzen, Lapisblau, Türkis und Rot, Feuerschalen
import eis as EIS_;from eis import *
import kit
S1=mat('#dcb06a',0,.85,.55,4,.55,'#fff0c4',.75,'#7a4a18',.16);S2=mat('#b8824a',0,.85,.6,4,.5,'#f0c888',.8,'#4a2408',.18);S3=mat('#f0dcae',0,.8,.4,4,.4,'#ffffff',.6,'#9a7038',.12);AU=mat('#f2a81c',1,.22,.12,6,.6,'#fff0b0',.5,'#5a2a00',.06);LA=mat('#1a48c0',.1,.35,.2,8,.5,'#9ac0ff',.5,'#04103a',.1,coat=.4);TK=mat('#14a896',.05,.4,.2,8,.5,'#a8fff0',.5,'#03282a',.1,coat=.3);RO=mat('#c8361e',0,.5,.2,8,.5,'#ff9a78',.5,'#2a0604',.12);SA=mat('#e2b468',0,.95,.5,3.5,0,None,0,var=.14);SW=mat('#1c1a24',.2,.35,.2,8,.6,'#8a86a0',.5,'#020204',.1,coat=.4);GR=mat('#3f8f2e',0,.75,.3,7,.4,'#b8ec70',.6,'#0c2a04',.18);HO=mat('#8a5a2c',0,.8,.6,8,.5,'#d8a468',.8,'#1c0c02',.2);WA=wasser;GL=leucht('#ffb43c',2.0,'#fff0b8');DU=mat('#2a1608',0,.9,var=0)
G={};FL.clear();geb=lambda f:G.setdefault(f.__name__,f);BUNT=(LA,AU,TK,AU,RO,AU)
def sockela(r=2.55,frei=.34):# runder Sandsteinsockel mit Fries und Sandwehen, Treppe vorn
    g=leer(VIERTEL);n=48;P=lambda q:[(q*cos(i*2*pi/n),q*sin(i*2*pi/n)) for i in range(n)];Netz().prisma(P(r*1.03),.0,.16,.99).ob(S2,.03,2,True,g);Netz().prisma(P(r*.97),.14,.44,.99).ob(S1,.02,2,True,g);Netz().prisma(P(r*1.02),.42,.56,1.).ob(S3,.03,2,True,g);Netz().prisma(P(r*.93),.5,.60,1.).ob(SA,.02,2,True,g)
    L=[Netz() for _ in range(6)]
    for i in range(60):
        w=i*2*pi/60;
        if abs(math.remainder(w+pi/2,2*pi))<frei:continue
        L[i%6].box((r*.975*cos(w),r*.975*sin(w),.29),(.05,.17,.18),None) if 0 else L[i%6].box((0,0,0),(.05,.17,.18),T(r*.975*cos(w),r*.975*sin(w),.29,0,0,w))
    [q.ob(BUNT[i],.012,2,True,g) for i,q in enumerate(L)]
    haufen(g,[(r*1.12*cos(w),r*1.12*sin(w),U(.34,.52),U(.05,.13)) for w in np.arange(0,6.28,.20) if abs(math.remainder(w+pi/2,2*pi))>frei+.10],SA,h=.045,k=.34);haufen(g,[(r*q*cos(w),r*q*sin(w),U(.3,.5),U(.04,.10)) for w,q in((.3,.75),(2.7,.75),(1.2,.8),(2.0,.8),(3.6,.72),(-.5,.7))],SA,h=.045,z=.56,k=.22)
    for j in range(3):Netz().prisma([(-.62,-r+.12-.26*j),(-.66,-r-.18-.26*j),(.66,-r-.18-.26*j),(.62,-r+.12-.26*j)],-.02,.58-.18*j).ob((S3,S1,S3)[j],.03,2,True,g)
    for k in(-1,1):Netz().box((k*.78,-r-.12,.30),(.22,.72,.62)).ob(S1,.03,2,True,g);Netz().box((k*.78,-r-.12,.62),(.28,.78,.06)).ob(AU,.015,2,True,g)
    return leer(T(0,0,ZE_-.02)@VIERTEL)
def pyra(par,x,y,r,h,k,bis=None,z0=0,m=S1,kante=None,stein_=.34):# Pyramide aus Blöcken; bis = Zahl der Lagen (abgeschnitten)
    bis=bis or k;N=Netz();hh=h/k
    for i in range(bis):
        a=r*(1-i/k);n=max(1,round(2*a/stein_))
        for s in range(4):
            for j in range(n):N.box((-a+(j+.5+(.25 if i%2 and n>2 else 0)*0)*2*a/n,-a+.16-U(0,.018),(i+.5)*hh),(2*a/n*.975,.34,hh*.97),T(x,y,z0,0,0,s*pi/2),grau(.11),.012)
        N.box((0,0,(i+.5)*hh),(2*a-.5,2*a-.5,hh),T(x,y,z0)) if a>.35 else 0
    N.ob(m,.018,2,True,par);return z0+hh*bis,r*(1-bis/k)
def spitze_(par,x,y,z,r,h,m=None):Netz().add([(x-r,y-r,z),(x+r,y-r,z),(x+r,y+r,z),(x-r,y+r,z),(x,y,z+h)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(3,2,1,0)]).ob(m or AU,.02,2,False,par)
def obel(par,x,y,h=1.9,s=1.):
    e=leer(T(x,y,0,s=s),par);Netz().box((0,0,.10),(.46,.46,.20)).ob(S2,.02,2,True,e);Netz().prisma([(-.15,-.15),(.15,-.15),(.15,.15),(-.15,.15)],.18,h,.70).ob(S3,.015,2,True,e);spitze_(e,0,0,h,.11,.26);[[Netz().box((0,-(.148-.045*q),.34+q*(h-.6)),(.11,.02,.10)).ob(BUNT[(i*2+o)%6],.006,1,True,leer(T(rz=o*pi/2),e)) for i,q in enumerate(np.linspace(0,1,6))] for o in(0,1)]
def saeul(par,x,y,h,m=None,r=.15):
    e=leer(T(x,y,0),par);drehk([(1e-4,0),(r*1.5,0),(r*1.5,.07),(r*1.1,.10),(r,.2),(r*1.05,h*.45),(r*.86,h*.80),(1e-4,h*.80)],S3,20,.0,e);drehk([(r*.86,h*.80),(r*.95,h*.84),(r*1.9,h*.97),(r*1.8,h),(1e-4,h)],m or LA,20,0,e);[torus(r*.92,.022,AU,e,T(0,0,h*q),20,7) for q in(.74,.79)];torus(r*1.85,.022,AU,e,T(0,0,h*.975),24,7);[drehk([(r*1.02,h*q),(r*1.07,h*q+.01),(r*1.07,h*q+.07),(r*1.02,h*q+.08)],BUNT[i*2],20,0,e,None,True,False,False) for i,q in enumerate((.22,.34,.56))]
def feuera(par,x,y,h=.62,s=.62):
    e=leer(T(x,y,0),par);drehk([(1e-4,0),(.17,0),(.15,.06),(.07,.10),(.055,h*.7),(.10,h*.84),(1e-4,h*.86)],S3,18,0,e);drehk([(.05,h*.82),(.22,h*.95),(.25,h*1.06),(.20,h*1.05),(.10,h*.96),(1e-4,h*.95)],AU,24,.0,e);flamme((0,0,h*.98),s,e);FL.append((0,0,h+.2,.42,e))
def palme_(par,x,y,h=1.5,s=1.):
    e=leer(T(x,y,0,0,0,U(0,6),s),par);Q=[(0,0,-.05),(.05,.02,h*.5),(.20,.05,h)];rohr(Q,lambda t:(.085-.03*t)*(1+.14*abs(sin(t*24))),HO,9,e,None,10);c=V(Q[-1]);N=Netz()
    for i in range(11):
        w=i*2.4;el=U(.2,.7) if i<8 else 1.;L=U(.75,.95);d=V((cos(w),sin(w),0));pt=[c+d*L*q*cos(el*(1-q*.6))+V((0,0,L*(q*sin(el)-.95*q*q))) for q in np.linspace(0,1,9)];se=V((-sin(w),cos(w),0))
        for j in range(1,9):
            p=pt[j];r_=(pt[j]-pt[j-1]).normalized();l=.32*sin(min(1,.14+j/9)*pi)**.7+.03
            for o in(-1,1):b=p+se*o*l+r_*l*.5+V((0,0,-l*.42));m_=p.lerp(b,.45)+V((0,0,.03));N.add([p-r_*.05,p+r_*.05,m_+r_*.035,b,m_-r_*.035],[(0,1,2,4),(4,2,3)],grau(.16))
    N.ob(GR,0,1,False,e);kugeln([tuple(c+V((.08*cos(a),.08*sin(a),-.08))) for a in np.arange(4)*1.57],.05,HO,e)
def krug(par,x,y,s=1.,m=None):drehk([(1e-4,0),(.07,0),(.13,.12),(.14,.22),(.08,.32),(.06,.36),(.09,.40),(.07,.41),(.04,.36),(1e-4,.35)],m or RO,18,0,par,T(x,y,0,s=s));torus(.137*s,.010,AU,par,T(x,y,.2*s),18,6)
def sonne(par,M,s=1.):# geflügelte Sonnenscheibe
    e=leer(M@T(s=s),par);kugel((0,-.02,0),.15,RO,e,(1,.45,1),24);torus(.165,.025,AU,e,T(0,-.02,0,pi/2,0,0),30,8)
    for k in(-1,1):
        for lage,(n,l,m_) in enumerate(((7,.72,AU),(6,.52,LA),(5,.32,TK))):
            for i in range(n):q=i/(n-1);w=k*(pi/2+.06-.42*q);a=l*(1-.42*q);platte2d([(-.030,0),(-.036,a*.7),(0,a),(.036,a*.7),(.030,0)],.030,m_,.006,e,T(k*.13,-.012*lage,.05-.11*q,0,w,0))
def pylon(par,y,w=2.1,h=1.5,tief=.42,m=S1,tuer=(.62,1.0)):# Torbau aus zwei schrägen Türmen
    e=leer(T(0,y,0),par);tw=(w-tuer[0])/2
    for k in(-1,1):
        c=k*(tuer[0]/2+tw/2);Netz().prisma([(c-tw/2,-tief/2),(c+tw/2,-tief/2),(c+tw/2,tief/2),(c-tw/2,tief/2)],0,h,.84,(1,1,1),None,(c,0)).ob(m,.025,2,True,e);Netz().box((c,0,h+.04),(tw*.98,tief*1.05,.09)).ob(AU,.02,2,True,e);Netz().box((c,0,h+.07),(tw*.86,tief*.84,.09)).ob(S3,.02,2,True,e);[Netz().box((c+x*tw*.30,-tief*.5+.012-.0,h-.10),(tw*.2,.03,.10)).ob(BUNT[(i*2)%6],.006,1,True,e) for i,x in enumerate((-1,0,1))]
        Netz().prisma([(c-.05,-.12),(c+.05,-.12),(c+.05,.0),(c-.05,.0)],0,.02).ob(S3,0,1,True,e);fahne((c,-tief*.5-.03,h*.80),.30,h*.52,(LA,RO)[k>0],e,0,.03)
    Netz().box((0,.02,tuer[1]+.09),(tuer[0]+.2,tief*.92,.20)).ob(S3,.02,2,True,e);Netz().box((0,.05,tuer[1]/2),(tuer[0],tief*.6,tuer[1])).ob(DU,0,1,False,e);nur(Netz().box((0,-tief*.27,tuer[1]*.46),(tuer[0]*.98,.03,tuer[1]*.92)).ob(GL,0,1,False,e));[Netz().box((x*tuer[0]*.5,-tief*.30,tuer[1]*.46),(.035,.04,tuer[1]*.92)).ob(HO,.005,1,True,e) for x in(-.96,-.32,.32,.96)];Netz().box((0,-tief*.30,tuer[1]*.55),(tuer[0],.04,.04)).ob(HO,.005,1,True,e);FL.append((0,-tief*.5,tuer[1]*.5,.6,e));sonne(e,T(0,-tief*.52,tuer[1]+.17),.62);return e
def krall(par,x,y,z,r,h,n=4):# goldene Fassung für das Wahrzeichen
    for i in range(n):w=i*2*pi/n+pi/4;rohr([(x+r*.9*cos(w),y+r*.9*sin(w),z),(x+r*1.5*cos(w),y+r*1.5*sin(w),z+h*.35),(x+r*1.25*cos(w),y+r*1.25*sin(w),z+h*.75),(x+r*.75*cos(w),y+r*.75*sin(w),z+h)],lambda t:.055*(1-t*.75),AU,9,par)
def schakal(par,x,y,rz,s=1.):# liegender Wächter mit Goldhalsband
    e=leer(T(x,y,0,0,0,rz,s),par);Netz().box((0,.05,.13),(.52,1.15,.26)).ob(S3,.02,2,True,e);Netz().box((0,.05,.27),(.56,1.19,.04)).ob(AU,.01,2,True,e);f=Feld();f.k((0,-.18,.52),(0,.34,.46),.15,.15,.08,0,0);f.e((.12,.36,.42),(.10,.17,.14),k=.06);f.k((.09,-.20,.38),(.09,-.52,.34),.055,.045,.04);f.k((.12,.30,.33),(.16,.02,.33),.05,.04,.04);f.k((0,-.24,.60),(0,-.34,.86),.11,.085,.08,0,0);f.e((0,-.36,.92),(.085,.10,.08),k=.05,mir=0);f.k((0,-.42,.90),(0,-.60,.85),.055,.028,.05,0,0);f.k((.045,-.32,.97),(.060,-.29,1.17),.036,.008,.03);f.netz((-.4,-.75,.2),(.4,.7,1.3),.022,SW,par=e);torus(.115,.028,AU,e,T(0,-.28,.70,.35,0,0),22,8);[nur(kugel((k*.055,-.425,.935),.014,GL,e,n=8)) for k in(-1,1)];[torus(.050,.012,AU,e,T(k*.045,-.312,1.02,.1,k*.1,0),12,6) for k in(-1,1)]
@geb
def rathaus(st):# große Pyramide, der Kristall schwebt an der Spitze
    S(3);g=sockela(2.6);S(4);y0=.62;z,a=pyra(g,0,y0,1.74,3.25,12,9)
    Netz().prisma([(-.30,-1.30),(.30,-1.30),(.30,-.10),(-.30,-.10)],0,.01).ob(S3,0,1,True,g);[Netz().box((0,y0-1.74*(1-(i+.5)/12)-.06,(i+.5)*.271),(.46,.30,.271)).ob((S3,AU)[i%2],.02,2,True,g) for i in range(9)];[Netz().box((k*.29,y0-1.74*(1-(i+.5)/12)-.05,(i+.5)*.271+.05),(.10,.32,.32)).ob(LA,.02,2,True,g) for i in range(9) for k in(-1,1)]
    Netz().box((0,y0,z+.05),(a*2.25,a*2.25,.12)).ob(AU,.03,2,True,g);Netz().box((0,y0,z+.14),(a*1.8,a*1.8,.10)).ob(LA,.02,2,True,g);krall(g,0,y0,z+.16,.30,.85);kristall((0,y0,z+.24),.33,1.30,blau,g,(0,0,0),4,.42);[torus(q,.026,AU,g,T(0,y0,z+.80,.22*(-1)**i,.12,0),52,8) for i,q in enumerate((.66,.86))];[kristall((.86*cos(w),y0+.86*sin(w),z+.72),.05,.2,blau,g,(0,0,0),4,.5) for w in(.4,1.9,3.5,5.2)]
    pylon(g,-1.10,2.0,1.02,.36,S1,(.56,.78));[(pyra(g,k*1.72,.55,.50,.80,5,4,0,S3,None,.26),spitze_(g,k*1.72,.55,.64,.115,.24)) for k in(-1,1)];S(5);[obel(g,k*1.42,-1.05,1.65,.86) for k in(-1,1)];[feuera(g,k*.86,-1.62) for k in(-1,1)];palme_(g,-2.02,-.35,1.3,.9);palme_(g,2.05,-.25,1.5,.85);krug(g,1.78,-.80,.9);krug(g,1.98,-.66,.7,TK)
@geb
def dojo(st):# Stufenpyramide mit Säulengängen, Yin und Yang auf der Spitze
    S(21);g=sockela(2.55);S(22);y0=.45;z=0
    for i,(w,h) in enumerate(((1.50,.80),(1.14,.70),(.80,.62),(.48,.46))):
        N=Netz();n=max(2,round(w*2/.36))
        for q in range(3):
            for s in range(4):[N.box((-w+(j+.5)*2*w/n,-w+.10,(q+.5)*h/3),(2*w/n*.975,.22,h/3*.97),T(0,y0,z,0,0,s*pi/2),grau(.1),.01) for j in range(n)]
        N.box((0,0,h/2),(2*w-.3,2*w-.3,h),T(0,y0,z));N.ob((S1,S3)[i%2],.018,2,True,g);Netz().box((0,y0,z+h+.035),(2*w+.14,2*w+.14,.09)).ob(RO if i%2==0 else LA,.02,2,True,g);Netz().box((0,y0,z+h+.10),(2*w+.08,2*w+.08,.045)).ob(AU,.012,2,True,g);Netz().box((0,y0,z+h+.115),(2*w-.02,2*w-.02,.05)).ob(S1,.012,2,True,g)
        for s in range(4):
            e=leer(T(0,y0,z,0,0,s*pi/2),g);[Netz().box((x,-w-.012,h*.80),(.10,.03,.10)).ob(BUNT[j%6],.006,1,True,e) for j,x in enumerate(np.linspace(-w*.86,w*.86,max(4,round(w*8))))]
            if s in(0,1,3) and i<3:[nur(platte2d([(-.085,0),(-.085,h*.42),(.085,h*.42),(.085,0)],.05,GL,0,e,T(x,-w-.006,h*.14))) for x in((-w*.62,w*.62) if s==0 else (-w*.5,0,w*.5))]
        z+=h+.12
    Z=z;[Netz().box((0,y0-1.86+.118*i,.085+.17*i-.0),(.74-.018*i,.26,.17)).ob((S3,S1)[i%2],.02,2,True,g) for i in range(12)];[rohr([(k*.44,y0-1.98,.10),(k*.40,y0-.62,2.08)],.055,AU,8,g,None,1) for k in(-1,1)]
    s=1.10;zy=Z+.12+.46*s;krall(g,0,y0,Z-.02,.24,.42);hier(koenig,lambda:yinyang(g,T(0,y0-.02,zy),s),gold=AU,weissf=S3,tief=SW);torus(.64,.030,AU,g,T(0,y0-.02,zy,pi/2,0,0),50,8);[spitze_(leer(T(0,y0-.02,zy)@T(0,0,0,0,w,0),g),0,0,.66,.055,.24) for w in np.arange(8)*pi/4]
    S(23);[schakal(g,k*1.02,-1.42,k*.12,.92) for k in(-1,1)];[feuera(g,k*1.72,-.98,.58,.55) for k in(-1,1)];palme_(g,-2.08,-.10,1.5,.85);palme_(g,2.08,.05,1.3,.9)
@geb
def bib(st):# Säulentempel, darüber eine Glaspyramide mit dem Buch
    S(41);g=sockela(2.55);S(42);y0=.50;w,d,h=3.0,1.9,1.32;Netz().box((0,y0+.12,h/2),(w*.92,d*.72,h)).ob(S1,.03,2,True,g);Netz().box((0,y0-.05,.05),(w+.2,d+.25,.12)).ob(S3,.03,2,True,g);Netz().box((0,y0,h+.10),(w+.18,d+.18,.22)).ob(S3,.03,2,True,g);Netz().box((0,y0,h+.25),(w+.32,d+.32,.10)).ob(AU,.025,2,True,g);Netz().box((0,y0,h+.28),(w+.16,d+.16,.10)).ob(S1,.02,2,True,g);[spitze_(g,k*(w/2+.02),y0+q*(d/2+.02),h+.33,.10,.26) for k in(-1,1) for q in(-1,1)]
    [Netz().box((x,y0-d/2-.10,h+.10),(.15,.03,.13)).ob(BUNT[i%6],.006,1,True,g) for i,x in enumerate(np.linspace(-1.45,1.45,16))];[saeul(g,x,y0-d/2+.08,h,(LA,TK,TK,LA)[i]) for i,x in enumerate((-1.30,-.55,.55,1.30))];[saeul(g,k*1.36,y0+y,h,LA) for k in(-1,1) for y in(-.25,.45)]
    e=leer(T(0,y0-.62,0),g);Netz().box((0,.05,.45),(.68,.2,.92)).ob(DU,0,1,False,e);nur(Netz().box((0,-.07,.43),(.62,.03,.86)).ob(GL,0,1,False,e));[Netz().box((x*.31,-.09,.43),(.03,.03,.86)).ob(HO,.004,1,True,e) for x in(-1,0,1)];sonne(e,T(0,-.12,1.04),.66);FL.append((0,-.2,.5,.6,e))
    # Glaspyramide mit goldenen Rippen, Buch im Licht
    z=h+.30;r,ph=.98,1.55;gl_=mat('#2a8ae0',.0,.05,.05,4,.3,'#c8f0ff',.3,None,.06,trans=.78,ior=1.12,coat=1,emi='#3aa8ff',es=.22) if 0 else mat('#58b8f4',0,.04,.0,4,0,None,0,var=.04,trans=.86,ior=1.06,coat=1);Netz().box((0,y0,z+.06),(2.3,2.0,.14)).ob(S2,.03,2,True,g);P=[(-r,-r*.86),(r,-r*.86),(r,r*.86),(-r,r*.86)];Netz().add([(x,y0+y,z+.12) for x,y in P]+[(0,y0,z+.12+ph)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]).ob(gl_,0,1,False,g)
    [rohr([(x,y0+y,z+.12),(0,y0,z+.12+ph)],.040,AU,8,g,None,1) for x,y in P];[rohr([(P[i][0]*(1-t),y0+P[i][1]*(1-t),z+.12+ph*t),(P[(i+1)%4][0]*(1-t),y0+P[(i+1)%4][1]*(1-t),z+.12+ph*t)],.028 if t else .045,AU,8,g,None,1) for i in range(4) for t in(0,.36,.68)];kugel((0,y0,z+.16+ph),.085,AU,g,n=16);nur(kugel((0,y0+.1,z+.40),.22,GL,g,(1.6,1,.5),18));punktlicht((0,y0-.1,z+.9),14,'#ffd070',.2)
    hier(schatten,lambda:schatten.buch5(g,T(0,y0-.05,z+2.02),1.12),samt=LA,dgold=AU,bein=S3,vio=GL,mag=GL);torus(.80,.026,AU,g,T(0,y0-.05,z+2.12,.16,.10,0),52,8)
    S(43);[obel(g,k*1.36,-1.30,1.75,.92) for k in(-1,1)];[feuera(g,k*.74,-1.42,.55,.52) for k in(-1,1)]
    for x,y,rz in((-1.92,-.55,.5),(-1.70,-.72,.9),(1.86,-.50,-.4)):rohr([(x-.17*cos(rz),y-.17*sin(rz),.09),(x+.17*cos(rz),y+.17*sin(rz),.09)],.075,S3,12,g,None,1);torus(.078,.014,RO,g,T(x,y,.09,0,pi/2,rz),16,6)
    palme_(g,2.10,.15,1.35,.85);krug(g,-2.02,.02,.9,TK)
@geb
def schatz(st):# aufgebrochene Pyramide, das Gold quillt heraus. Wahrzeichen: Truhe
    S(61);g=sockela(2.55);S(62);y0=.60;z,a=pyra(g,0,y0,1.60,2.5,10,6);e=leer(T(0,y0-1.42,0),g)
    for k in(-1,1):Netz().prisma([(k*.50-.17,-.22),(k*.50+.17,-.22),(k*.50+.17,.5),(k*.50-.17,.5)],0,1.24,.92).ob(S3,.03,2,True,e);[Netz().box((k*.50,-.225,.25+.2*i),(.17,.03,.11)).ob(BUNT[(i*2+(k>0))%6],.006,1,True,e) for i in range(5)]
    Netz().box((0,.12,1.30),(1.52,.78,.20)).ob(S3,.03,2,True,e);Netz().box((0,.12,1.44),(1.66,.90,.09)).ob(AU,.02,2,True,e);Netz().box((0,.35,.6),(.78,.2,1.2)).ob(DU,0,1,False,e);nur(Netz().box((0,.23,.52),(.74,.03,.95)).ob(GL,0,1,False,e));sonne(e,T(0,-.30,1.33),.78);FL.append((0,-.1,.5,.6,e))
    MZ9(0,y0-1.55,.0,.62,.42,90,g);MZ9(.15,y0-2.05,0,.50,.24,60,g);MZ9(-.55,y0-2.0,0,.30,.14,34,g);[kristall((x,y,.18),.07,.22,m_,g,(U(-.4,.4),U(-.4,.4),0),6,.5) for x,y,m_ in((-.25,-1.12,LA),(.32,-1.22,TK),(.05,-1.42,RO),(-.62,-1.35,TK))]
    Netz().box((0,y0,z+.05),(a*2.12,a*2.12,.12)).ob(AU,.03,2,True,g);Netz().box((0,y0,z+.14),(a*1.85,a*1.85,.10)).ob(RO,.02,2,True,g);s=1.42;hier(EIS_,lambda:truhe9(g,T(0,y0-.02,z+.18),s),holz9=HO,gold9=AU,silb=AU,eisgl=GL);[spitze_(g,k*a*.88,y0+q*a*.88,z+.18,.10,.34) for k in(-1,1) for q in(-1,1)];torus(1.02,.028,AU,g,T(0,y0,z+.80,.18,.10,0),54,8)
    S(63);[schakal(g,k*1.55,-.86,k*.18,.88) for k in(-1,1)];[feuera(g,k*1.02,-1.72,.52,.50) for k in(-1,1)];palme_(g,2.10,.30,1.4,.85);palme_(g,-2.10,.25,1.2,.9);krug(g,-1.0,-1.36,.8);krug(g,1.32,-1.62,.7,LA)
@geb
def brunnen(st):# Oasenbecken: Wasser läuft über eine kleine Pyramide. Wahrzeichen: Herz mit Schwingen
    S(81);g=sockela(2.5);S(82);y0=.42;R_=1.50
    for i,(q,h) in enumerate(((R_+.24,.16),(R_+.10,.32))):Netz().prisma(ngon(4,q*1.32,pi/4,0,y0),0,h,1.).ob((S2,S3)[i],.03,2,True,g)
    Netz().prisma(ngon(4,(R_-.12)*1.32,pi/4,0,y0),.1,.335,1.).ob(DU,0,1,False,g);wq=mat('#18b4d8',0,.05,.18,3.2,0,None,0,var=.08,coat=1,emi='#0aa0d0',es=.32);Netz().prisma(ngon(4,(R_-.13)*1.32,pi/4,0,y0),.28,.35,1.).ob(wq,0,1,False,g);w_=(R_+.10)*1.32*.7071;[Netz().box((x,y0+k*(w_+.005),.18),(.13,.03,.14)).ob(BUNT[i%6],.006,1,True,g) for k in(-1,) for i,x in enumerate(np.linspace(-w_*.9,w_*.9,12))];[Netz().box((k*(w_+.005),y0+x,.18),(.03,.13,.14)).ob(BUNT[i%6],.006,1,True,g) for k in(-1,1) for i,x in enumerate(np.linspace(-w_*.9,w_*.9,12))]
    z,a=pyra(g,0,y0,.95,1.55,7,5,.28,S1,None,.30);Netz().box((0,y0,z+.04),(a*2.3,a*2.3,.10)).ob(AU,.025,2,True,g);Netz().box((0,y0,z+.10),(a*1.7,a*1.7,.06)).ob(wq,0,1,False,g)
    for k in range(4):# Wasser über die Stufen
        e=leer(T(0,y0,0,0,0,k*pi/2),g);n=22;v=[]
        for i in range(n+1):
            q=i/n;zz=z+.10-q*(z-.30);r_=a*.9+(.95-a*.9)*min(1,(q*1.02));r_+=.05+.022*sin(q*31)
            for x in(-1,-.5,0,.5,1):v.append((x*(.15+.06*q)+.012*sin(q*14+x*3),-r_-(.03 if abs(x)<1 else 0),zz))
        Netz().add(v,[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(n) for j in range(4)]).ob(wq,0,2,True,e);haufen(e,[(U(-.12,.12),-1.0+U(-.05,.05),U(.06,.1),U(.03,.05)) for _ in range(5)],mat('#eafcff',0,.4,var=0,emi='#a0f0ff',es=.3),h=.022,z=.35,k=.05)
    s=1.12;zh=z+.32+.66*s;q=leer(T(0,y0-.05,zh,0,0,0,s),g);K=[(0,.42),(.22,.62),(.47,.6),(.62,.38),(.58,.08),(.34,-.28),(0,-.62),(-.34,-.28),(-.58,.08),(-.62,.38),(-.47,.6),(-.22,.62)];platte2d([(x*1.2,z_*1.2-.01) for x,z_ in K],.16,AU,.03,q,T(0,.12,0));wild.herz(q,T())
    for k in(-1,1):
        for lage,(n,l,m_) in enumerate(((8,1.05,AU),(7,.78,LA),(6,.50,TK))):
            for i in range(n):t=i/(n-1);w=k*(1.05+.75*t);l_=l*(1-.38*t);platte2d([(-.05,0),(-.065,l_*.7),(0,l_),(.065,l_*.7),(.05,0)],.05,m_,.01,q,T(k*.55,.12-.03*lage,.20-.30*t,0,w,0))
    S(83);[saeul(g,k*1.62,y0+q*1.18-.05,1.35,(LA,TK)[q>0],.12) for k in(-1,1) for q in(-1,1)];[feuera(g,k*.92,-1.60,.52,.5) for k in(-1,1)];palme_(g,-2.12,.35,1.35,.85);palme_(g,2.12,.35,1.5,.85)
    for x,y in((-.95,-.42),(1.0,-.35),(.75,1.25),(-1.05,1.1)):drehk([(1e-4,0),(.17,.0),(.18,.012),(1e-4,.02)],GR,18,0,g,T(x,y,.352));[platte2d([(-.03,0),(-.045,.09),(0,.16),(.045,.09),(.03,0)],.012,mat('#f07ab0',0,.6,var=.05),.003,g,T(x,y,.36,0,0,w)@T(0,-.02,0,.55,0,0)) for w in np.arange(6)*pi/3]
@geb
def festung(st):# Lehmburg mit vier Pyramidentürmen, das Schwert steckt in der Mitte
    S(101);g=sockela(2.95,.28);S(102);w=1.75;h=1.15;y0=.35
    for s in range(4):
        e=leer(T(0,y0,0,0,0,s*pi/2),g)
        for x0,x1 in(((-w,-.55),(.55,w)) if s==0 else((-w,w),)):
            N=Netz();n=max(2,round((x1-x0)/.36))
            for q in range(4):[N.box((x0+(j+.5)*(x1-x0)/n,-w+.03*q,(q+.5)*h/4),((x1-x0)/n*.975,.42,h/4*.97),None,grau(.11),.012) for j in range(n)]
            N.ob(S1,.02,2,True,e);Netz().box(((x0+x1)/2,-w+.10,h+.04),(x1-x0,.46,.09)).ob((LA,RO)[s%2],.02,2,True,e);m_=max(2,round((x1-x0)/.30))
            for j in range(m_):x=x0+(j+.5)*(x1-x0)/m_;Netz().prisma([(x-.11,-w-.05),(x+.11,-w-.05),(x+.11,-w+.10),(x-.11,-w+.10)],h+.08,h+.34,.45,(1,1,1),None,(x,-w+.02)).ob(S3,.015,2,True,e)
            [Netz().box((x0+(j+.5)*(x1-x0)/(m_),-w-.212,h*.80),(.11,.03,.11)).ob(BUNT[j%6],.006,1,True,e) for j in range(m_)]
    for kx in(-1,1):
        for ky in(-1,1):
            x,y=kx*w,y0+ky*w;z,a=pyra(g,x,y,.62,2.7,9,5,0,S1,None,.32);Netz().box((x,y,z+.04),(a*2.5,a*2.5,.10)).ob(AU,.02,2,True,g);z2,_=pyra(g,x,y,a*1.02,.62,3,2,z+.08,S3,None,.24);spitze_(g,x,y,z2,.17,.42);[nur(platte2d([(-.05,0),(-.05,.22),(.05,.22),(.05,0)],.05,GL,0,leer(T(x,y,0,0,0,s*pi/2),g),T(0,-.43,.95))) for s in(0,3 if kx<0 else 1)]
    pylon(g,y0-w-.08,1.75,1.62,.5,S1,(.62,.95))
    z,a=pyra(g,0,y0,1.10,1.9,8,5,.0,S2,None,.34);Netz().box((0,y0,z+.04),(a*2.3,a*2.3,.10)).ob(AU,.02,2,True,g);q=leer(T(0,y0,z+.05,0,0,0,1.18),g);st_=mat('#dfe6f2',.85,.18,.08,7,.6,'#ffffff',.4,'#2a3a58',.05)
    platte2d([(-.22,-.4),(-.30,.5),(-.27,1.75),(.27,1.75),(.30,.5),(.22,-.4)],.12,st_,.03,q);platte2d([(-.06,-.2),(-.06,1.70),(.06,1.70),(.06,-.2)],.17,LA,.01,q);[Netz().box((0,-.09,.15+.24*i),(.075,.02,.12)).ob((AU,TK)[i%2],.004,1,True,q) for i in range(7)];sonne(q,T(0,-.02,1.84),1.35);rohr([(0,0,1.95),(0,0,2.50)],.075,LA,14,q,None,1);[torus(.082,.018,AU,q,T(0,0,z_),20,7) for z_ in(2.02,2.13,2.24,2.35,2.46)];kristall((0,0,2.50),.12,.34,blau,q,(0,0,0),6,.4);torus(.62,.026,AU,q,T(0,0,1.10,.16,.12,0),50,8)
    S(103);[schakal(g,k*1.0,-2.02,k*.08,.80) for k in(-1,1)];[feuera(g,k*2.02,-1.72,.50,.48) for k in(-1,1)]
# ---- Wahrzeichen in Ägypten-Farben
hantelA=lambda par,M,r,l:hier(schatten,lambda:schatten.hantel5(par,M,r,l),obs=SW,obsd=LA,vio=GL,mag=GL,dgold=AU,bein=S3)
maskeA=lambda par,M,q,m,froh:hier(blut,lambda:blut.maske6(par,M,q,m,AU,froh),rotg=GL,rubin=blau,rosem=AU,dachr=LA,dachs_=LA,nachts=DU)
rolleA=lambda par,M,q:hier(blut,lambda:blut.rolle6(par,M,q),eisen6=LA,bgold=AU,rotg=GL,kerzl=GL,bunt=GL,rubin=GL)
hornA=lambda par,M,q:hier(schatten,lambda:schatten.trichter5(par,M,q),obsd=LA,dgold=AU,bein=AU,portm=DU,vio=GL)
pokalA=lambda par,M:hier(schatten,lambda:schatten.pokal5(par,M),obsd=LA,obs=AU,dgold=AU,vio=RO)
def tempel(g,y0,w,d,h,n=2,m=LA,z0=0):# Säulenhalle als Unterbau: Wände, Säulen vorn, Gesims mit Fries
    Netz().box((0,y0+.14,z0+h/2),(w*.92,d*.74,h)).ob(S1,.03,2,True,g);Netz().box((0,y0-.03,z0+.05),(w+.2,d+.2,.12)).ob(S3,.03,2,True,g);Netz().box((0,y0,z0+h+.09),(w+.16,d+.16,.20)).ob(S3,.03,2,True,g);Netz().box((0,y0,z0+h+.23),(w+.28,d+.28,.09)).ob(AU,.025,2,True,g);Netz().box((0,y0,z0+h+.26),(w+.14,d+.14,.09)).ob(S1,.02,2,True,g);q=round(w*5);[Netz().box((x,y0-d/2-.09,z0+h+.09),(.13,.03,.12)).ob(BUNT[i%6],.006,1,True,g) for i,x in enumerate(np.linspace(-w*.48,w*.48,q))];[saeul(g,k*x,y0-d/2+.08,h,(m,TK)[i%2],.13) for k in(-1,1) for i,x in enumerate(np.linspace(w*.45,.50,n))];return z0+h+.30
def tuer_(g,y,w=.62,h=.92,sch=.62):e=leer(T(0,y,0),g);Netz().box((0,.05,h/2),(w+.08,.2,h+.04)).ob(DU,0,1,False,e);nur(Netz().box((0,-.07,h*.48),(w,.03,h*.94)).ob(GL,0,1,False,e));[Netz().box((x*w*.5,-.09,h*.48),(.03,.03,h*.94)).ob(HO,.004,1,True,e) for x in(-1,0,1)];sonne(e,T(0,-.12,h+.14),sch) if sch else 0;FL.append((0,-.2,h*.5,.55,e));return e
@geb
def bank(st):# Münzhaus: Säulenhalle mit steiler Pyramide, darauf die Goldmünze
    S(91);g=sockela(2.5);S(92);y0=.50;z=tempel(g,y0,2.5,1.75,1.15,2);tuer_(g,y0-.58);z2,a=pyra(g,0,y0,1.02,1.55,7,5,z-.02,S1,None,.30);Netz().box((0,y0,z2+.04),(a*2.3,a*2.3,.10)).ob(AU,.02,2,True,g);s=.86;zm=z2+.20+s;krall(g,0,y0,z2+.02,.26,.42);m_=leer(T(0,y0-.05,zm,0,0,0,s),g);wild.muenze(m_,Matrix.Identity(4),AU,LA);[spitze_(leer(T(0,y0-.05,zm)@T(0,0,0,0,w,0),g),0,0,s*1.06,.055,.24) for w in np.arange(12)*pi/6]
    S(93);[obel(g,k*1.62,-.72,1.5,.85) for k in(-1,1)];[feuera(g,k*.80,-1.45,.52,.5) for k in(-1,1)];MZ9(-1.45,-1.05,0,.30,.20,46,g);LV.barren(g,1.40,-1.15,.3,3,AU);palme_(g,-2.05,.35,1.35,.82);palme_(g,2.05,.45,1.2,.85)
@geb
def halle(st):# Tempel der Kraft: Bauleute ziehen Blöcke auf eine Rampe. Wahrzeichen: Hantel
    S(31);g=sockela(2.5);S(32);y0=.55;z,a=pyra(g,0,y0,1.45,2.3,9,5,0,S1,None,.34);Netz().box((0,y0,z+.05),(a*2.15,a*2.15,.12)).ob(AU,.03,2,True,g);Netz().box((0,y0,z+.13),(a*1.9,a*1.9,.10)).ob(RO,.02,2,True,g);pylon(g,y0-1.52,1.75,1.0,.36,S3,(.60,.80))
    r=.62;[Netz().prisma([(k*.62-.13,y0-.22),(k*.62+.13,y0-.22),(k*.62+.13,y0+.22),(k*.62-.13,y0+.22)],z+.15,z+.62,.70,(1,1,1),None,(k*.62,y0)).ob(S3,.03,2,True,g) for k in(-1,1)];hantelA(g,T(0,y0,z+.62+.42,0,-.04,-.06),r,r*2.75)
    S(33);[hantelA(g,T(x,y,.17,0,0,q),.17,.62) for x,y,q in((1.35,-1.20,-.4),(-1.40,-1.15,.5))]
    for x,y,q,m_ in((-1.72,-.45,.42,S3),(-1.78,.02,.36,S2),(1.75,-.30,.44,S3),(-1.72,-.45,.0,None)):
        if m_:Netz().box((0,0,q/2),(q,q,q),T(x,y,0,0,0,U(-.3,.3))).ob(m_,.03,2,True,g)
    Netz().box((0,0,.17),(.34,.34,.34),T(-1.72,-.45,.42,0,0,.3)).ob(S1,.03,2,True,g);[rohr([(1.75-.22*cos(w),-.30-.22*sin(w),.45),(1.75-.22*cos(w),-.30-.22*sin(w),.02)],.022,seil,6,g,None,1) for w in np.arange(4)*pi/2+.78];[feuera(g,k*.95,-1.72,.50,.48) for k in(-1,1)];palme_(g,2.05,.55,1.45,.85);palme_(g,-2.0,.75,1.25,.82)
@geb
def oper(st):# Freilichttheater am Tempel: Pyramidenbühne mit Goldmasken
    S(71);g=sockela(2.55);S(72);y0=.55;z,a=pyra(g,0,y0+.40,1.34,2.35,10,7,0,S1,None,.34);Netz().box((0,y0-1.30,.10),(2.5,1.1,.20)).ob(S3,.03,2,True,g);Netz().box((0,y0-1.30,.21),(2.4,1.0,.05)).ob(RO,.02,2,True,g);e=leer(T(0,y0-1.30,.22),g)
    for k in(-1,1):Netz().prisma([(k*.98-.20,-.10),(k*.98+.20,-.10),(k*.98+.20,.45),(k*.98-.20,.45)],0,1.42,.90,(1,1,1),None,(k*.98,.17)).ob(S3,.03,2,True,e);[Netz().box((k*.98,-.105+.012*i,.16+.21*i),(.20,.03,.11)).ob(BUNT[(i*2+(k>0))%6],.006,1,True,e) for i in range(6)]
    Netz().box((0,.16,1.50),(2.46,.72,.20)).ob(S3,.03,2,True,e);Netz().box((0,.16,1.63),(2.58,.82,.08)).ob(AU,.02,2,True,e);nur(Netz().box((0,.335,.70),(1.60,.03,1.42)).ob(GL,0,1,False,e));n=60;v=[]
    for k in(-1,1):# Vorhang
        v=[(k*(.78-.52*(j/n)*(1-.55*sin(t*pi*.5)**3)),.22+.035*sin(j*.95),1.40-1.38*t) for t in np.linspace(0,1,9) for j in range(n+1)];Netz().add(v,[(a_*(n+1)+b,a_*(n+1)+b+1,(a_+1)*(n+1)+b+1,(a_+1)*(n+1)+b) for a_ in range(8) for b in range(n)]).ob(RO,0,1,True,e);torus(.16,.03,AU,e,T(k*.62,.20,.62,0,0,0,(1,.5,1)),18,7)
    sonne(e,T(0,-.24,1.53),.95);FL.append((0,-.3,.6,.7,e));Netz().box((0,y0+.40,z+.04),(a*2.3,a*2.3,.10)).ob(AU,.02,2,True,g);s=1.18;zz=z+.16+.52*s;maskeA(g,T(-.44*s,y0+.22,zz+.06,-.05,-.16,.14),s,LA,1);maskeA(g,T(.46*s,y0+.30,zz-.02,-.05,.16,-.14),s,TK,0)
    S(73);[feuera(g,k*1.62,-1.20,.55,.52) for k in(-1,1)];[palme_(g,k*2.10,.10+.2*k,1.35,.85) for k in(-1,1)];[krug(g,x,y,.8,m_) for x,y,m_ in((-1.05,-1.72,TK),(1.12,-1.70,LA))]
@geb
def arena(st):# Rund mit steinernen Rängen, vier Pyramidenspitzen, Pokal auf Stufen
    S(111);g=sockela(2.75,.26);S(112);y0=.25;n=64
    for i in range(4):
        r0=1.35+.25*i;h=.32+.26*i;P=[];w0=-pi/2+.36;w1=3*pi/2-.36;W_=np.linspace(w0,w1,n);v=[]
        for w in W_:v+=[(r0*cos(w),y0+r0*sin(w),0),(r0*cos(w),y0+r0*sin(w),h),((r0+.27)*cos(w),y0+(r0+.27)*sin(w),h),((r0+.27)*cos(w),y0+(r0+.27)*sin(w),0)]
        Netz().add(v,[(j*4+q,(j+1)*4+q,(j+1)*4+(q+1)%4,j*4+(q+1)%4) for j in range(n-1) for q in range(4)]+[(3,2,1,0),((n-1)*4,(n-1)*4+1,(n-1)*4+2,(n-1)*4+3)]).ob((S1,S3)[i%2],.02,2,True,g);L=[Netz() for _ in range(6)];[L[j%6].box((0,0,0),(.03,.13,.10),T((r0-.005)*cos(w),y0+(r0-.005)*sin(w),h-.12,0,0,w)) for j,w in enumerate(np.linspace(w0+.06,w1-.06,26+5*i))];[q.ob(BUNT[j],.006,1,True,g) for j,q in enumerate(L)]
    for w in(.62,2.52,-.72,3.86):x,y=2.28*cos(w),y0+2.28*sin(w);z,a=pyra(g,x,y,.42,2.2,8,5,0,S1,None,.26);Netz().box((x,y,z+.03),(a*2.5,a*2.5,.08)).ob(AU,.02,2,True,g);spitze_(g,x,y,z+.07,a*1.02,.62,LA);spitze_(g,x,y,z+.07+.62*.62,a*.42,.30)
    drehk([(1e-4,.0),(1.33,.0),(1.33,.05),(1e-4,.05)],SA,48,0,g,T(0,y0,0));[torus(q,.022,(AU,LA)[i],g,T(0,y0,.055,s=(1,1,.5)),56,6) for i,q in enumerate((1.12,.92))];z,a=pyra(g,0,y0,.66,.95,5,3,.03,S3,None,.24);Netz().box((0,y0,z+.03),(a*2.4,a*2.4,.08)).ob(AU,.02,2,True,g);s=1.12;pokalA(g,T(0,y0,z+.07,0,0,0,s));[torus(.80,.024,AU,g,T(0,y0,z+.95,.18,.12,0),50,8)]
    S(113);[schakal(g,k*.72,-1.98,k*.10,.78) for k in(-1,1)];[feuera(g,k*1.55,-1.90,.55,.5) for k in(-1,1)];[(rohr([(2.42*cos(w),y0+2.42*sin(w),.9),(2.42*cos(w),y0+2.42*sin(w),2.05)],.028,HO,7,g,None,1),fahne((2.42*cos(w),y0+2.42*sin(w)-.02,2.0),.34,.62,(LA,RO,TK)[i],g,0,.03)) for i,w in enumerate((1.05,1.57,2.09))]
@geb
def farm(st):# Gärten am Nil: Felder in Streifen, Kornspeicher, Schöpfwerk. Wahrzeichen: Apfel
    S(51);g=sockela(2.55);S(52);y0=.70;z,a=pyra(g,.10,y0+.05,1.28,2.0,8,5,0,S1,None,.32);Netz().box((.10,y0+.05,z+.05),(a*2.2,a*2.2,.12)).ob(AU,.03,2,True,g);tuer_(g,y0-1.28,.50,.70,.55)
    s=1.22;hier(koenig,lambda:koenig.apfel(g,T(.10,y0,z+.12,0,0,0,s)),eiche=HO,gruen=GR)
    for k in(-1,1):# Kornspeicher
        x,y=k*1.68,.55;drehk([(1e-4,0),(.40,0),(.42,.5),(.36,.86),(.20,1.10),(.06,1.18),(1e-4,1.19)],S3,28,.0,g,T(x,y,0));torus(.42,.025,(LA,RO)[k>0],g,T(x,y,.50),28,7);platte2d([(-.08,0),(-.08,.20),(.08,.20),(.08,0)],.05,HO,.01,g,T(x,y-.42,.10))
    wq=mat('#18b4d8',0,.05,.18,3.2,0,None,0,var=.08,coat=1,emi='#0aa0d0',es=.32);Netz().box((0,-1.42,.02),(3.0,.22,.05)).ob(wq,0,1,False,g);[Netz().box((0,-1.42+q*.15,.04),(3.05,.07,.10)).ob(S3,.02,2,True,g) for q in(-1,1)]
    er=mat('#6a4424',0,.95,.7,5,.3,'#a87a4a',.6,'#1c0c04',.2)
    for k in(-1,1):# Beete
        Netz().box((k*1.12,-.82,.05),(1.0,.86,.10)).ob(er,.03,2,True,g)
        for i in range(4):
            y=-1.14+.21*i
            for j in range(7):
                x=k*1.12-.42+.14*j
                if (i+(k>0))%2:N=0;rohr([(x,y,.1),(x+U(-.02,.02),y,.42)],.012,GR,5,g,None,1);kugel((x+U(-.02,.02),y,.47),.036,AU,g,(1,1,2.1),8)
                else:kugel((x,y,.15),.075,GR,g,(1,1,.8),9);kugel((x,y-.02,.20),.034,RO if k>0 else TK,g,n=8)
    # Schöpfbaum am Kanal
    rohr([(-1.70,-1.52,0),(-1.70,-1.52,.92)],.045,HO,8,g,None,1);rohr([(-2.10,-1.40,1.22),(-1.70,-1.52,.92),(-1.05,-1.72,.62)],.030,HO,8,g,None,1);kugel((-2.12,-1.40,1.20),.10,S2,g,n=12);rohr([(-1.06,-1.72,.62),(-1.06,-1.72,.30)],.010,seil,5,g,None,1);krug(g,-1.06,-1.72,.55,RO);feuera(g,1.72,-1.62,.48,.46);palme_(g,2.15,-.25,1.35,.82);palme_(g,-2.10,-.35,1.2,.78)
@geb
def radio(st):# Leuchtturm: Obelisk auf Pyramidenstufen, goldenes Horn und Rufringe
    S(131);g=sockela(2.4);S(132);y0=.45;z,a=pyra(g,0,y0,1.30,1.9,7,3,0,S1,None,.34);Netz().box((0,y0,z+.04),(a*2.12,a*2.12,.10)).ob(RO,.02,2,True,g);Netz().box((0,y0,z+.10),(a*2.02,a*2.02,.05)).ob(AU,.015,2,True,g);tuer_(g,y0-1.32,.50,.66,.55)
    b=.50;h=2.15;Netz().prisma([(-b,y0-b),(b,y0-b),(b,y0+b),(-b,y0+b)],z+.1,z+.1+h,.66,(1,1,1),None,(0,y0)).ob(S3,.03,2,True,g)
    for q in range(4):e=leer(T(0,y0,z+.1,0,0,q*pi/2),g);[Netz().box((x*(.17-.05*i/5),-b*(1-.34*(.16+.32*i)/h)-.004,.18+.32*i),(.17,.04,.18)).ob(BUNT[(i*2+j+q)%6],.008,1,True,e) for i in range(6) for j,x in enumerate((-1,1))]
    z2=z+.1+h;Netz().box((0,y0,z2+.05),(.86,.86,.12)).ob(AU,.025,2,True,g);drehk([(1e-4,.1),(.26,.12),(.30,.26),(.18,.34),(1e-4,.36)],LA,24,0,g,T(0,y0,z2));s=1.12;hornA(g,T(0,y0-.05,z2+.42,0,0,-.75),s);[torus(q,.024,(AU,LA,AU)[i],g,T(0,y0,z2+.95,.16*(-1)**i,.10,0),52,8) for i,q in enumerate((.80,1.02))]
    S(133);[obel(g,k*1.45,-.95,1.35,.80) for k in(-1,1)];[feuera(g,k*.82,-1.62,.52,.5) for k in(-1,1)];palme_(g,1.98,.35,1.35,.85);palme_(g,-1.98,.40,1.2,.85);krug(g,1.60,-.42,.8,TK)
@geb
def kino(st):# Schattenspiel an der Pyramidenwand: Bilder laufen über den Papyrus. Wahrzeichen: Filmrolle
    S(141);g=sockela(2.55);S(142);y0=.72;z,a=pyra(g,0,y0+.12,1.55,2.35,9,5,0,S1,None,.34);B=1.05;h=1.30;y=y0-1.42;pap=mat('#f2dca0',0,.8,.25,6,.1,'#fff4d0',.4,'#a87838',.10,emi='#ffd890',es=.55);Netz().box((0,y+.06,.86),(B*2+.10,.10,h+.10)).ob(HO,.02,2,True,g);nur(Netz().box((0,y-.005,.86),(B*2,.03,h)).ob(pap,0,1,False,g))
    for k in(-1,1):Netz().prisma([(k*(B+.22)-.17,y-.14),(k*(B+.22)+.17,y-.14),(k*(B+.22)+.17,y+.34),(k*(B+.22)-.17,y+.34)],0,1.80,.86,(1,1,1),None,(k*(B+.22),y+.1)).ob(S3,.03,2,True,g);[Netz().box((k*(B+.22),y-.135+.016*i,.20+.24*i),(.18,.03,.12)).ob(BUNT[(i*2+(k>0))%6],.006,1,True,g) for i in range(6)]
    Netz().box((0,y+.08,1.70),(B*2+.86,.52,.18)).ob(S3,.03,2,True,g);Netz().box((0,y+.08,1.82),(B*2+.98,.62,.08)).ob(AU,.02,2,True,g);sonne(g,T(0,y-.22,1.72),.92);FL.append((0,y-.4,.9,.8,g));e=leer(T(0,y-.028,.24),g);sc=lambda P,m_:platte2d(P,.012,m_,.001,e);br=mat('#5a2410',0,.9,var=.05)
    sc([(-1.0,0),(1.0,0),(1.0,.12),(.5,.16),(0,.12),(-.5,.17),(-1.0,.12)],mat('#c88a3c',0,.9,var=.05));[sc([(x-q,.12),(x,.12+q*1.25),(x+q,.12)],mat(c_,0,.9,var=.04)) for x,q,c_ in((-.62,.34,'#d89a48'),(-.18,.22,'#c4823a'))];kugel((.62,-.004,1.02),.12,RO,e,(1,.08,1),20)
    for x in(.18,.50):# laufende Figuren im Profil
        kugel((x,-.012,.66),.055,br,e,(1,.2,1.1),12);sc([(x-.09,.60),(x+.09,.60),(x+.05,.36),(x-.05,.36)],br);sc([(x-.06,.38),(x+.07,.38),(x+.10,.22),(x-.09,.22)],mat('#f4ead0',0,.9,var=.04));[rohr([(x+.02*o,-.012,.24),(x+.10*o,-.012,.13)],.018,br,6,e,None,1) for o in(-1,1)];rohr([(x+.07,-.012,.56),(x+.17,-.012,.50),(x+.19,-.012,.62)],.014,br,6,e,None,2);rohr([(x-.07,-.012,.56),(x-.15,-.012,.44)],.014,br,6,e,None,1);kugel((x-.012,-.014,.70),.058,SW,e,(1,.18,.7),12)
    Netz().box((0,y0+.12,z+.04),(a*2.2,a*2.2,.10)).ob(AU,.02,2,True,g);s=.80;rolleA(g,T(0,y0+.05,z+.12+.90*s,pi/2,0,0),s)
    S(143);[Netz().box((x,-1.28-.30*i,.10),(.42,.17,.20)).ob((S3,S2)[i%2],.03,2,True,g) for i in range(2) for x in(-.62,0,.62)];[Netz().box((x,-1.28-.30*i,.21),(.38,.15,.04)).ob((RO,LA)[i%2],.012,2,True,g) for i in range(2) for x in(-.62,0,.62)];[feuera(g,k*1.72,-1.10,.55,.52) for k in(-1,1)];palme_(g,2.12,.25,1.4,.85);palme_(g,-2.12,.30,1.25,.85)
SK={}
def setze(f,st,M=None):
    sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st)
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
LICHTA=dict(sonne=3.3,himmel=.55,hc=('#a8c8f8','#ffe4b8'),rand=1.0,schein=.6,bel=-.05)
if __name__=='__main__':haupt(G,setze,FL,'ae','afeuer.json',LICHTA,mat('#e0b468',0,.95,.5,4))
