# Gemeinsame Materialien und Bauteile
from bl import *
import bl
neu()
gold=mat('#f7a81b',1,.24,.12,5,.5,'#ffe9a0',.55,'#5a2a00',.05);goldd=mat('#c9801a',1,.33,.2,6,.5,'#ffd77a',.5,'#3a1a00')
stein=mat('#59647f',0,.72,.55,5,.55,'#a9b7d6',.75,'#0b0e1c',.2,verlauf=('#2b3350',.1,1.6,.55));stein2=mat('#7d88a3',0,.7,.5,5,.5,'#c6d0e6',.7,'#141829',.18);fels=mat('#64729c',.0,.6,.45,5,1,'#d2deff',.85,'#0a0e22',.16);glas=mat('#0b1a3a',.4,.06,0,5,0,None,0,coat=1);rosa=leucht('#ff1fa8',2.0,'#ff7ad0');klinge=mat('#c9d8f4',.55,.2,0,9,.9,'#ffffff',.45,'#1a2440',0);moer=mat('#1c2033',0,.9,.3)
sockel=mat('#a79f92',0,.8,.5,4,.4,'#e6dfd0',.7,'#2a2420',.18);stahl=mat('#b4bfd4',.6,.34,.25,7,.6,'#ffffff',.6,'#0c0f1a');dstahl=mat('#3f4968',.6,.38,.25,6,.7,'#a8b8e0',.6,'#05060c');dach=mat('#2448b8',.1,.42,.25,8,.6,'#9ab8ff',.6,'#050a2a',.1);rot=mat('#c4182a',0,.55,.15,8,.35,'#ff7a6a',.6,'#2a0208',.1);rotm=mat('#bc142a',.35,.32,.2,6,.6,'#ff8f80',.6,'#1c0106')
holz=mat('#7a4520',0,.65,.5,9,.5,'#c98a4e',.7,'#170a02',.25);knochen=mat('#f1e2bf',0,.42,.2,6,.3,'#ffffff',.6,'#6a4418',.12,coat=.3);horn=mat('#2a2436',.2,.3,.3,7,.6,'#b7a6e0',.5,'#020106',coat=.4)
lava=leucht('#ff3a00',1.5,'#ff8410');feuer=flammmat();auge_=leucht('#ff6a04',1.6,'#ffc030');licht=leucht('#ffc860',1.9);blau=leucht('#1aa0ff',2.6,'#6fdcff');blauf=leucht('#1590ff',2.2);viol=leucht('#8a30ff',2.8,'#c98aff')
leder=mat('#b5834f',0,.8,.5,5,.35,'#f0cf9c',.6,'#2a1405',.22);roh=mat('#8a5a30',0,.75,.7,7,.6,'#dba66a',.8,'#1a0c04',.25);spitze=mat('#e2bd86',0,.7,.4,9,.3,'#fff0cf',.4,'#5a3410',.15);seil=mat('#c9a86a',0,.9,.5,20,.2,'#fff0c0',.6,'#3a2408',.1);erde=mat('#8a6440',0,.95,.6,3,.2,'#c49a6a',.5,'#2a1808',.22)
stroh_=mat('#d9a441',0,.85,.3,12,.5,'#ffe08a',.75,'#4a2a08',.2);tuerk=mat('#18b0a2',0,.6,.3,8,.4,'#a8fff2',.6,'#03201e',.15);ocker=mat('#f0a22a',0,.65,.3,8,.4,'#ffe2a0',.6,'#3a1c02',.12);weissf=mat('#f4ead6',0,.7,.3,8,.3,'#ffffff',.5,'#5a4020',.1);sand=mat('#e3c07a',0,.95,.5,4,.1,None,.4,'#7a5220',.15);wasser=mat('#1f9fe8',.0,.05,.25,5,0,None,0,'#000',.1,coat=1,emi='#0a6fd0',es=.25);gruen=mat('#3f9a3a',0,.8,.4,6,.5,'#a8e070',.6,'#08200a',.2);kristr=leucht('#ff1f4a',1.7,'#ff7a90');tief=mat('#1a0f08',0,.9)
def boden(n,r,rot_=0,h=.16,m=None):
    P=ngon(n,r,rot_);q=Netz();q.prisma(P,-.02,h*.5,1,(.8,.8,.8));q.ob(sockel,.03);k=Netz()
    for i in range(n):mauer(k,P[i-1],P[i],h*.45,h*.8,.34,.4,.5,jit=.006)
    k.ob(sockel,.025);I=ngon(n,r-.3,rot_);Netz().prisma(I,0,h).ob(m or stein2,.02)
    for i in range(70):# Pflaster und lose Steine
        a=rnd.uniform(0,6.28);d=r+rnd.uniform(.03,.7)**1.3;s=rnd.uniform(.04,.13);kristallstein(d*cos(a),d*sin(a),s)
    return P
_st=Netz()
def kristallstein(x,y,s):_st.box((0,0,0),(s*1.5,s*1.1,s),T(x,y,s*.3,rnd.random(),rnd.random(),rnd.random()*3),grau(.2),s*.2)
FEUER=[]
def flamme(p,s=1,par=None,m=None):# Zungen, die sich nach oben verdrehen
    FEUER.append((tuple(p),s,par))
    for i in range(9):
        a=i*2.4;q=0 if i==0 else .145;h=(.88 if i==0 else .3+.085*((i*5)%5))*s;w=(.135 if i==0 else .068)*s;b=rnd.uniform(-.5,.5)
        x0,y0=p[0]+cos(a)*q*s,p[1]+sin(a)*q*s;rohr([(x0,y0,p[2]-.04*s),(x0+.05*s*cos(a+1),y0+.05*s*sin(a+1),p[2]+h*.35),(x0-.06*s*cos(a+b),y0-.06*s*sin(a+b),p[2]+h*.7),(x0+.03*s*cos(a),y0+.03*s*sin(a),p[2]+h)],lambda t:w*((1-t)**.9*(.7+1.7*t))+.002,m or feuer,8,par)
def schale(p,s=1,par=None):
    drehk([(.05*s,-.3*s),(.06*s,-.12*s),(.2*s,0),(.23*s,.1*s),(.17*s,.1*s),(.12*s,.03*s)],goldd,20,.01,par,T(*p));flamme((p[0],p[1],p[2]+.08*s),s,par)
def fahne(p,l,h,m,par=None,rz=0,welle=.07,spitz=True):# hängendes Banner, Oberkante bei p
    n=Netz();nx,nz=8,12;v=[];
    for j in range(nz+1):
        for i in range(nx+1):
            u=i/nx-.5;t=j/nz;z=-t*h-(max(0,.5-abs(u)*1.0)*.5*l*t if spitz else 0);v.append((u*l*(1-.06*t),-welle*sin(u*7+t*3)*t-.02,z))
    n.add(v,[(j*(nx+1)+i,(j+1)*(nx+1)+i,(j+1)*(nx+1)+i+1,j*(nx+1)+i+1) for j in range(nz) for i in range(nx)]);o=n.ob(m,0,2,True,par,T(*p,0,0,rz));q=o.modifiers.new('s','SOLIDIFY');q.thickness=.025
    rohr([(-l*.62,0,.02),(l*.62,0,.02)],.028,gold,8,par,T(*p,0,0,rz),1);[kugel(V(T(*p,0,0,rz)@V((k*l*.64,0,.02))),.05,gold,par) for k in(-1,1)];return o
def schwerter(par,M,s=1):# gekreuzte Klingen als Wappen
    for k in(-1,1):
        e=leer(M@T(0,-.02*k,0,0,k*.72,0,s),par);platte2d([(-.07,-.1),(-.075,.75),(0,.95),(.075,.75),(.07,-.1)],.05,stahl,.022,e);platte2d([(-.2,-.17),(-.22,-.08),(.22,-.08),(.2,-.17)],.09,gold,.02,e);rohr([(0,0,-.16),(0,0,-.4)],.035,rot,8,e,None,1);kugel((0,0,-.44),.06,gold,e)
