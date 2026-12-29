# Zeitalter 5, Schattenreich: schwebende Inseln, Obsidian, Hörner, violettes Seelenfeuer, Portale. python schatten.py <name> <stufe 1-5> [Proben] [Breite] [t]
import sys;import neon;from neon import *
import kit
import os
# Farbrichtungen: SCH=nacht (Mondasche), blut (Blutmond), geist (Geisterlicht). Stein immer fast schwarz und grau, nur wenig Leuchtfarbe
FARBE=os.environ.get('SCH','nacht')
Q=dict(
 nacht=dict(obs='#2c2a38',obk='#837ca8',obsd='#15141d',odk='#5c5678',insf='#3b3945',ink='#8e8aa4',pfl='#504e5c',pfk='#aaa6be',samt='#35195e',sak='#8258cc',l=(('#2b2440','#6a5a98'),('#38254e','#8a68b0'),('#23283c','#66749a')),v='#6a2cff',v2='#b294ff',m='#9468ff',e='#cfdaff',e2='#ffffff',f1='#8a5cff',f2='#d5deff',glut='#3c1a96',feld='#34333f',halm='#3a3658',bl=('#8a68ff','#cfdaff','#6a6880'),fl=('#efe6ff','#7c3cff','#2c0c90'),fl2=('#ffffff','#b8c8ff','#5060b0'),p=('#d8c8ff','#5a22d8','#0a0420'),p2=('#ffffff','#8c9cd8','#0c1024'),weg='#565462'),
 blut=dict(obs='#30282a',obk='#94787a',obsd='#171214',odk='#6a4e50',insf='#3e3638',ink='#94888a',pfl='#524a4c',pfk='#b2a6a6',samt='#58101c',sak='#d0505c',l=(('#3a1a1e','#a04a4e'),('#4c1218','#c84048'),('#2c2426','#806a6a')),v='#ff1c2c',v2='#ff8c78',m='#ff4a24',e='#ffcdb4',e2='#ffffff',f1='#ff3c30',f2='#ffb478',glut='#8c1010',feld='#383032',halm='#4c2024',bl=('#ff3a3a','#d8b0a0','#6a5656'),fl=('#ffe8d0','#ff2a20','#8c0410'),fl2=('#fff4e0','#ff8a40','#b02808'),p=('#ffc0a8','#d8101c','#1c0204'),p2=('#ffe8d0','#e85020','#200804'),weg='#5a5052'),
 geist=dict(obs='#252e30',obk='#6e9490',obsd='#10171a',odk='#456462',insf='#343e3e',ink='#849896',pfl='#485452',pfk='#a4b8b2',samt='#103c3a',sak='#48a898',l=(('#1c3632','#58a08c'),('#164440','#50b8a4'),('#26302e','#6c8880')),v='#14f090',v2='#a4ffd8',m='#38f0c8',e='#d8fff0',e2='#ffffff',f1='#30f0a0',f2='#d4ffe4',glut='#0a6a4c',feld='#2e3837',halm='#1f5044',bl=('#40ffb0','#d8fff0','#506a64'),fl=('#ecfff6','#18f098','#046a50'),fl2=('#ffffff','#70ffe0','#108c80'),p=('#c8ffe4','#0cb878','#02140e'),p2=('#f0fff8','#48c8b0','#04140f'),weg='#4e5a58'))[FARBE]
obs=mat(Q['obs'],.25,.36,.22,5,.75,Q['obk'],.75,'#040306',.16,coat=.25);obsd=mat(Q['obsd'],.3,.34,.2,5,.8,Q['odk'],.7,'#020103',.14,coat=.3);insf=mat(Q['insf'],0,.7,.6,3,.7,Q['ink'],.8,'#08070a',.22);pfl=mat(Q['pfl'],0,.65,.4,5,.5,Q['pfk'],.75,'#0c0a0e',.16);dgold=mat('#b07a34',.85,.32,.15,6,.5,'#ffdc9c',.5,'#241004',.06,emi='#ff8a20',es=.05);bein=mat('#cfc8c4',0,.5,.25,6,.4,'#ffffff',.65,'#1c1820',.12,coat=.2);samt=mat(Q['samt'],0,.55,.2,8,.4,Q['sak'],.6,'#060208',.1);blutr=mat('#7c1226',0,.5,.2,8,.4,'#e0606c',.6,'#140206',.1);laub5=[mat(c,0,.6,.3,6,.4,k,.6,'#060408',.2) for c,k in Q['l']]
vio=leucht(Q['v'],2.4,Q['v2']);viol_=leucht(Q['v'],1.7);mag=leucht(Q['m'],1.7);eis=leucht(Q['e'],1.6,Q['e2']);eisl=leucht(Q['e'],1.15);violf=leucht(Q['f1'],1.35);magf=leucht(Q['f2'],1.25);seele=mat(Q['v'],0,.06,.25,5,0,None,0,var=0,coat=1,emi=Q['v'],es=.4);quell=mat('#1c4c9c',0,.06,.25,5,0,None,0,var=0,coat=1,emi='#1a68e0',es=.35);hellw=mat('#ffffff',0,.5,0,5,0,None,0,var=0,emi='#ffffff',es=.5);nachts=mat('#05040c',0,.7,0,5,0,None,0,var=0);petrol=mat('#1f4a50',.3,.35,.05,6,.7,'#70b0b0',.6,'#020a0c',.08);weiss=bein
def vflamm(a,b,c,s=1.35):
    m=leucht(b,s);n=m.node_tree;e=n.nodes['Emission'];tc=n.nodes.new('ShaderNodeTexCoord');q=n.nodes.new('ShaderNodeSeparateXYZ');n.links.new(tc.outputs['Generated'],q.inputs[0]);r=n.nodes.new('ShaderNodeValToRGB');n.links.new(q.outputs[2],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin(a),1);k[0].position=.1;k[1].color=(*lin(c),1);k[1].position=.95;x=k.new(.5);x.color=(*lin(b),1);n.links.new(r.outputs[0],e.inputs[0]);return m
sfeuer=vflamm(*Q['fl']);efeuer=vflamm(*Q['fl2'])
IZ=.85
def insel(r=2.55,st=1,a=vio,b=eisl):# schwebende Felsinsel, gibt den Standplatz zurück (Oberkante = 0)
    r*=.95
    k=22;R=[r*(1+U(-.035,.045)) for _ in range(k)];v=[];ringe=[(1.0,IZ,0),(1.03,IZ-.1,.01),(.93,IZ-.24,.04),(.68,IZ-.42,.07),(.4,IZ-.58,.08),(.12,.1,.05)]
    for q,z,j in ringe:
        for i in range(k):w=i*2*pi/k;f=q*R[i]*(1+U(-j,j)*1.6);v.append((f*cos(w),f*sin(w),z+U(-j,j)*1.2))
    Netz().add(v,[(j*k+i,(j+1)*k+i,(j+1)*k+(i+1)%k,j*k+(i+1)%k) for j in range(5) for i in range(k)]+[tuple(range(k)),tuple(5*k+i for i in range(k-1,-1,-1))]).ob(insf,.03,1,False);n=Netz()
    for q in range(1,int(r*.95/.34)+1):# Pflaster in Ringen mit glühenden Fugen
        d=q*.34-.17;c=max(5,int(2*pi*d/.46));o=U(0,1)
        for i in range(c):w=(i+o)*2*pi/c;n.box((0,0,IZ+.01),(.315,2*pi*d/c*.93,.07+U(0,.025)),T(d*cos(w),d*sin(w),0,0,0,w),grau(.16),.01)
    n.ob(pfl,.018,1);Netz().add([(x,y,IZ+.022) for x,y in ngon(40,r*.9)],[tuple(range(40))]).ob(leucht(Q['glut'],.7),0)
    [kristall((q*r*.62*cos(w),q*r*.62*sin(w),IZ-.5+.1*q),.1,.42,(a,b)[i%2],None,(pi+U(-.2,.2),0,0),6,.4) for i,(w,q) in enumerate(((-pi/4,1),(-pi/4-.8,1.1),(-pi/4+.75,1.05),(-pi/4-1.5,1),(-pi/4+1.45,1)))]
    for i in range(6+2*st):w=-pi/4+U(-1.9,1.9);d=r*U(1.02,1.14);s=U(.06,.16);Netz().box((0,0,0),(s*1.5,s*1.2,s),T(d*cos(w),d*sin(w),U(.15,IZ-.1),U(0,3),U(0,3),U(0,3)),grau(.2),s*.2).ob(insf,.01,1,False)
    if st>1:[kristgr(r*.93*cos(w),r*.93*sin(w),IZ,.7+.08*st,(a,b)[i%2],w) for i,w in enumerate([-pi/4+x for x in(1.25,-1.25,1.9,-1.9)][:2*min(2,st-1)])]
    if st>3:[horn_((r*.95*cos(w),r*.95*sin(w),IZ-.1),(r*1.12*cos(w),r*1.12*sin(w),IZ+.45),(r*.96*cos(w),r*.96*sin(w),IZ+1.0),.13) for w in[-pi/4+x for x in(.62,-.62,2.5,-2.5)]]
    return leer(T(0,0,IZ+.05,s=1.03)@VIERTEL)
def kristgr(x,y,z,s,m,w,par=None):[kristall((x+dx*s,y+dy*s,z-.08),q*s,h*s,m if i<2 else obsd,par,(rx,ry,w+i),6,.55) for i,(dx,dy,q,h,rx,ry) in enumerate(((0,0,.12,.75,.05,.1),(.13,.05,.08,.45,.35,.2),(-.12,.08,.1,.55,-.3,-.25)))]
def horn_(a,b,c,r=.1,par=None,m=None,sp=None):rohr([a,b,c],lambda t:r*(1-t)**.8+.006,m or obsd,8,par,None,8);(kugel(c,.035,sp,par,n=8) if sp else 0)
def gf(par,M,b=.24,h=.6,m=None):hier(koenig,lambda:koenig.fenster(par,M,b,h,m or violf),quad=obsd,tief=obsd)
def nadelt(par,x,y,z,r,h,sp=1.0,n=6,m=None,fe=2,nc=None,krone=True):# Obsidianturm mit Hornkranz und langer Spitze
    m=m or obs;nc=nc or viol_;ro=-pi/2+pi/n;Netz().prisma(ngon(n,r*1.18,ro,x,y),z,z+.12,.92,(1,1,1),None,(x,y)).ob(obsd,.02,2,True,par);Netz().prisma(ngon(n,r,ro,x,y),z+.08,z+h,.84,(1,1,1),None,(x,y)).ob(m,.03,2,True,par);r2=r*.84
    for i in range(n):# Kanten als Rippen
        a=ro+i*2*pi/n
        if sin(a)<.6:rohr([(x+r*1.0*cos(a),y+r*1.0*sin(a),z+.1),(x+r2*1.0*cos(a),y+r2*1.0*sin(a),z+h)],.035*max(.7,r*1.6),obsd,6,par,None,1)
    for i in range(n):
        a=ro+(i+.5)*2*pi/n
        if sin(a)>.3:continue
        for j in range(fe):zz=z+h*(.16+.8*j/fe);q=(r+(r2-r)*(zz-z)/h)*cos(pi/n);gf(par,T(x+q*cos(a),y+q*sin(a),zz,0,0,a+pi/2),r*.38,min(h*.62/fe,r*1.1),(violf,magf)[(i+j)%2])
    Netz().prisma(ngon(n,r2*1.0,ro,x,y),z+h-.02,z+h+.16,1.35,(1,1,1),None,(x,y)).ob(obsd,.02,2,True,par);torus(r2*1.2,.02,nc,par,T(x,y,z+h+.09),30,6)
    if krone:[horn_((x+r2*1.2*cos(a),y+r2*1.2*sin(a),z+h+.08),(x+r2*1.65*cos(a),y+r2*1.65*sin(a),z+h+.26),(x+r2*1.4*cos(a),y+r2*1.4*sin(a),z+h+.62*min(1,r*2.2)+.1),.06*max(.7,r*2),par) for a in[ro+i*2*pi/n for i in range(n)]]
    v=[(x+r2*1.12*cos(ro+i*2*pi/n),y+r2*1.12*sin(ro+i*2*pi/n),z+h+.14) for i in range(n)]+[(x+r2*.5*cos(ro+i*2*pi/n),y+r2*.5*sin(ro+i*2*pi/n),z+h+.14+sp*.42) for i in range(n)]+[(x,y,z+h+.14+sp)];Netz().add(v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(n+i,n+(i+1)%n,2*n) for i in range(n)]+[tuple(range(n-1,-1,-1))]).ob(samt if m is obs else obsd,.012,1,False,par);[rohr([v[i],v[n+i],v[2*n]],.018,nc,5,par,None,1) for i in range(n) if sin(ro+i*2*pi/n)<.6];return z+h+.14+sp
def block(par,x,y,z,w,d,h,m=None,nf=4,frei=0,nc=None,zack=True):# gotischer Baukörper mit Strebepfeilern und Hörnern
    m=m or obs;nc=nc or viol_;Netz().box((x,y,z+.08),(w+.2,d+.2,.18)).ob(obsd,.03,2,True,par);Netz().box((x,y,z+h/2),(w,d,h)).ob(m,.04,2,True,par);P=[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)];leiste(P,z+h-.1,.14,.18,obsd,.025,par);leiste(P,z+h-.13,.03,.1,nc,.004,par)
    for i in range(nf+1):
        u=x-w/2+i*w/nf
        if abs(u-x)<frei/2-.02:continue
        Netz().box((u,y-d/2-.06,z+h*.46),(.13,.2,h*.92),None,(1,1,1),0,.75).ob(obsd,.02,2,True,par)
        if zack:horn_((u,y-d/2-.08,z+h-.05),(u,y-d/2-.22,z+h+.14),(u,y-d/2-.1,z+h+.42),.065,par)
    for i in range(nf):
        u=x-w/2+(i+.5)*w/nf
        if abs(u-x)>=frei/2:gf(par,T(u,y-d/2-.01,z+h*.24),w/nf*.42,h*.56,(violf,magf)[i%2])
def tor5(par,M,b=.7,h=1.0,m=None):# Portal: Spitzbogen aus Hörnern, dahinter Wirbel
    e=leer(M,par);B=lambda s,o:[(-b*s/2,0),(-b*s/2,h*.55),(-b*s*.34,h*.82),(0,h+o),(b*s*.34,h*.82),(b*s/2,h*.55),(b*s/2,0)];platte2d(B(1.5,.24),.22,obsd,.04,e);platte2d(B(1.2,.1),.27,dgold,.015,e);platte2d(B(1.0,0),.3,m or portm,.004,e);[horn_((k*b*.72,-.05,h*.5),(k*b*1.02,-.1,h*.86),(k*b*.7,-.06,h*1.35),.08,e) for k in(-1,1)];horn_((0,-.08,h*1.1),(0,-.16,h*1.3),(0,-.06,h*1.62),.07,e);Netz().box((0,-.36,.03),(b*1.6,.5,.08)).ob(obsd,.02,2,True,e)
def wirbelm(a='#f0c8ff',b='#8a2cff',c='#1a0660'):# Strudel im Portal
    m=leucht(b,1.35);n=m.node_tree;N,L=n.nodes,n.links;tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');L.new(tc.outputs['Object'],mp.inputs[0]);w=N.new('ShaderNodeTexWave');w.wave_type='RINGS';w.rings_direction='SPHERICAL';w.inputs['Scale'].default_value=1.5;w.inputs['Distortion'].default_value=5;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=1.4;mp.inputs[1].default_value=(0,0,-.5);L.new(mp.outputs[0],w.inputs[0]);r=N.new('ShaderNodeValToRGB');L.new(w.outputs[0],r.inputs[0]);k=r.color_ramp.elements;k[0].color=(*lin(c),1);k[0].position=.1;k[1].color=(*lin(a),1);k[1].position=1;x=k.new(.6);x.color=(*lin(b),1);L.new(r.outputs[0],N['Emission'].inputs[0]);return m
portm=wirbelm(*Q['p']);porte=wirbelm(*Q['p2'])
def lat5(x,y,h=1.15,par=None,m=None):# Krallenlaterne mit Seelenfeuer
    e=leer(T(x,y,0),par);drehk([(.13,0),(.09,.08),(.04,.16),(.035,h*.8)],obsd,8,.005,e);[horn_((0,0,h*.72),(.2*cos(a),.2*sin(a),h*.84),(.1*cos(a),.1*sin(a),h*1.12),.035,e) for a in(pi/2,pi/2+2.1,pi/2+4.2)];flamme((0,0,h*.86),.42,e,m or sfeuer);FL.append((x,y,h,.5,par))
def baum5(par,x,y,s=1,i=0):# toter Schattenbaum, nur jeder dritte trägt noch Laub
    e=leer(T(x,y,0,0,0,i*1.7,s),par);rohr([(0,0,-.05),(.1,0,.35),(-.05,.04,.75),(.05,0,1.1),(-.02,.02,1.5)],lambda t:.13*(1-t)+.02,obsd,7,e);laub=i%3==2
    for j,(dx,dy,z) in enumerate(((.5,.12,1.2),(-.48,.08,1.3),(.08,-.45,1.2),(0,.38,1.45),(.25,-.1,1.7),(-.22,-.12,1.75))):
        z0=.55+.13*j;rohr([(0,0,z0),(dx*.55,dy*.55,z0+.12),(dx,dy,z)],lambda t:.055*(1-t)+.008,obsd,6,e);rohr([(dx*.6,dy*.6,z0+(z-z0)*.45),(dx*1.05+.1,dy*.9-.08,z0+(z-z0)*.6)],lambda t:.025*(1-t)+.005,obsd,5,e,None,1)
        if laub:ton(kugel((dx,dy,z+.03),U(.17,.27),laub5[(i//3)%3],e,(1,1,.7),8),U(.75,1.25))
    kugeln([(.5*cos(a),.5*sin(a),1.3+U(-.3,.45)) for a in[U(0,6.28) for _ in range(3)]],.026,(vio,eis)[i%2],e)
def runen(par,M,r,m=None,n=14,w=.02):# Runenkreis
    e=leer(M,par);m=m or vio;torus(r,w,m,e,None,70,6);torus(r*.84,w*.6,m,e,None,60,5);N=Netz()
    for i in range(n):a=i*2*pi/n;M_=T(r*.92*cos(a),r*.92*sin(a),0,0,0,a);[N.box(c,d,M_) for c,d in(((0,0,0),(r*.11,.018,.012)),((r*.025*(i%3-1),r*.03,0),(.018,r*.06,.012)))[:1+i%2]]
    N.ob(m,0,1,True,e);return e
def geist(par,p,s=1,m=None):e=leer(T(*p,s=s),par);m=m or eis;kugel((0,0,0),.1,m,e,n=14);rohr([(0,0,0),(.1,.05,-.16),(-.02,.06,-.3),(.08,.05,-.46)],lambda t:.085*(1-t)+.004,m,8,e)
def scholle(par,x,y,z,r,turm_=0,i=0):# kleine Schwebeinsel neben dem Hauptbau
    e=leer(T(x,y,z),par);k=11;v=[];S_=[(1,0),(1.03,-.08),(.7,-.3),(.3,-.55),(.05,-.72)]
    for q,zz in S_:
        for j in range(k):w=j*2*pi/k;f=r*q*(1+U(-.08,.08));v.append((f*cos(w),f*sin(w),zz*r*1.5))
    Netz().add(v,[(j*k+a_,(j+1)*k+a_,(j+1)*k+(a_+1)%k,j*k+(a_+1)%k) for j in range(4) for a_ in range(k)]+[tuple(range(k))]).ob(insf,.02,1,False,e);kristall((0,0,-r*.9),r*.18,r*.8,(vio,eis)[i%2],e,(pi,0,0),6,.4)
    if turm_:nadelt(e,0,0,0,r*.55,turm_,turm_*.75,6,obs,1 if turm_<1 else 2,(viol_,eisl)[i%2])
    return e
def kette(par,a,b,m=None):# Kette mit Durchhang
    a,b=V(a),V(b);L=(b-a).length;n=max(4,int(L/.13));d=(b-a).normalized();w=math.atan2(d.y,d.x)
    for i in range(n):t=(i+.5)/n;p=a.lerp(b,t)-V((0,0,.25*L*.3*4*t*(1-t)));torus(.06,.018,m or obsd,par,T(*p,(i%2)*pi/2,0,w,(1.35,.8,1)),12,5)
def krallen(par,x,y,z,r,h,n=4,m=None,ro=pi/4):[horn_((x+r*.45*cos(a),y+r*.45*sin(a),z),(x+r*1.15*cos(a),y+r*1.15*sin(a),z+h*.45),(x+r*.72*cos(a),y+r*.72*sin(a),z+h),.09*(.6+r*.7),par,m) for a in[ro+i*2*pi/n for i in range(n)]]
def orbit5(par,z,r,x=0,y=0,m=None):# Zeichen der höchsten Stufe: Runenring mit kreisenden Kristallen
    e=leer(T(x,y,z,.13,.09,0),par);runen(e,T(),r,m or vio,26,.024)
    for i,a in enumerate((-2.5,-1.95,-1.1,-.45,.5,2.4)):kristall((r*1.0*cos(a),r*1.0*sin(a),-.18),.085,.42,(eis,mag)[i%2],e,(.15,.1,a),6,.45)
G={}
geb=lambda f:G.setdefault(f.__name__,f)
@geb
def rathaus(st):# Schattenschloss, Wahrzeichen: Kristall in Krallen
    S(1);g=insel(2.75,st);h=[.95,1.05,1.15,1.2,1.25][st-1];w=[2.0,2.2,2.3,2.4,2.4][st-1];S(2);block(g,0,.45,0,w,1.6,h,None,6,.9);tor5(g,T(0,-.4,.0),.6,h*.92);z=h
    H=[.5,.85,1.15,1.4,1.55][st-1];S(3);n=6;ro=0;Netz().prisma(ngon(6,.82,0,0,.5),z-.05,z+H,.78,(1,1,1),None,(0,.5)).ob(obs,.04,2,True,g);[gf(g,T(q*.33,.5-.71+.12*0,z+.12+.0),.2,H*.62,m) for q,m in((-1,violf),(0,magf),(1,violf))];leiste(ngon(6,.68,0,0,.5),z+H-.05,.12,.16,obsd,.02,g);z+=H;s=[.75,.85,.95,1.1,1.25][st-1];krallen(g,0,.5,z,.62*s,1.05*s,6,None,pi/6);kristall((0,.5,z+.14),.28*s,1.15*s,blau,g,(0,0,0),6,.45);runen(g,T(0,.5,z+.5*s,.3,.15,0),.6*s,vio,14,.016)
    if st>1:S(4);[nadelt(g,k*(w/2-.02),.9,0,.36,[0,1.3,1.6,1.85,2.05][st-1],[0,.8,.95,1.1,1.25][st-1],6,obs,3) for k in((-1,1) if st>2 else(1,))]
    if st>2:S(5);[lat5(k*.95,-1.45,1.1,g) for k in(-1,1)];[stand5(g,k*1.45,-1.0,1.55,samt) for k in(-1,1)]
    if st>3:S(6);[scholle(g,k*2.35,.35,1.35+.25*k,.5,.75,i) for i,k in enumerate((-1,1))];[geist(g,p,1,m) for p,m in(((-1.1,-.9,1.7),eis),((1.25,-.7,1.9),mag))];[kette(g,(k*1.2,.85,1.5),(k*2.1,.4,1.35+.25*k)) for k in(-1,1)]
    if st>4:S(7);orbit5(g,z-.75,1.7,0,.5)
def stand5(par,x,y,h,m,b=.42,l=.9):hier(koenig,lambda:hier(kit,lambda:koenig.stand(par,x,y,h,m,0,b,l),gold=dgold),eiche=obsd,gold=dgold);kristall((x,y-.1,h-.62),.08,.3,vio,par,(0,0,0),6,.45)
def buch5(par,M,s=1):# Grimoire mit leuchtenden Runen
    b=leer(M@T(s=s),par)
    for k in(-1,1):
        Netz().box((k*.5,0,-.04),(1.12,1.4,.1),T(ry=-k*.2)).ob(samt,.03,2,True,b);[Netz().box((k*.95,y,-.03),(.24,.24,.13),T(ry=-k*.2)).ob(dgold,.02,2,True,b) for y in(-.6,.6)]
        for i in range(3):Netz().box((k*(.47-.01*i),0,.05+i*.05),(.92-.03*i,1.18,.045),T(ry=-k*(.2-.03*i))).ob(bein,.012,1,True,b)
        [Netz().box((k*(.47+.06*((i*2)%3-1)),.42-.17*i,.215),(.5 if i%2 else .34,.05,.02),T(ry=-k*.13)).ob(vio if k<0 else mag,.004,1,True,b) for i in range(6)]
    return b
def buchzu(par,p,rot_,s,m):e=leer(T(*p,*rot_,s),par);Netz().box((0,0,0),(.5,.13,.66)).ob(m,.02,2,True,e);Netz().box((.03,0,0),(.48,.09,.6)).ob(bein,.005,1,True,e);Netz().box((-.02,-.07,0),(.16,.02,.16),T(ry=pi/4)).ob(vio,.004,1,True,e)
@geb
def bib(st):# Archiv der Grimoires, Wahrzeichen: Buch
    S(11);g=insel(2.45,st,vio,mag);h=[1.1,1.25,1.4,1.5,1.6][st-1];S(12);Netz().prisma(ngon(8,1.12,pi/8,0,.45),0,.16,.94,(1,1,1),None,(0,.45)).ob(obsd,.03,2,True,g);Netz().prisma(ngon(8,1.0,pi/8,0,.45),.1,h,.92,(1,1,1),None,(0,.45)).ob(obs,.04,2,True,g)
    for i in range(8):
        a=pi/8+i*pi/4;(horn_((1.02*cos(a),.45+1.02*sin(a),.1),(1.14*cos(a),.45+1.14*sin(a),h*.6),(1.0*cos(a),.45+1.0*sin(a),h+.42),.09,g))
    [gf(g,T(.92*cos(a),.45+.92*sin(a),h*.3,0,0,a+pi/2),.3,h*.55,m) for a,m in((-pi/4,violf),(-3*pi/4,violf),(0,magf),(-pi,magf))];tor5(g,T(0,-.46,0),.46,h*.68);z=h
    n=[0,1,2,3,3][st-1]
    for i in range(n):r=.86-.13*i;Netz().prisma(ngon(8,r,pi/8,0,.45),z,z+.52,.88,(1,1,1),None,(0,.45)).ob((obsd,obs)[i%2],.03,2,True,g);[gf(g,T(r*.9*cos(a),.45+r*.9*sin(a),z+.1,-.06,0,a+pi/2),.17,.32,(magf,violf)[i%2]) for a in(-pi/2,-pi/4,-3*pi/4,0,pi)];torus(r*.93,.022,(vio,mag)[i%2],g,T(0,.45,z+.5),40,6);z+=.5
    s=[.75,.84,.9,.98,1.1][st-1];krallen(g,0,.45,z-.02,.5*s,.55*s,4,None,0);buch5(g,T(0,.45,z+.5+.34*s,.6,0,0),s);runen(g,T(0,.45,z+.28,0,0,0),.55*s,mag,12,.016)
    if st>1:S(14);[buchzu(g,p,q,.62,m) for p,q,m in(((-1.45,-.65,1.0),(.2,.3,.5),samt),((1.5,-.75,1.2),(-.1,-.35,-.4),blutr),((-1.3,.1,1.85),(.1,-.2,.3),petrol),((1.35,.2,2.1),(.1,.25,-.3),samt))[:1+st-1]]
    if st>2:S(15);[lat5(k*.8,-1.5,1.05,g,efeuer if k>0 else None) for k in(-1,1)]
    if st>3:S(16);[nadelt(g,k*1.4,1.05,0,.3,1.7,1.0,6,obs,2,eisl) for k in(-1,1)];[geist(g,p,1,eis) for p in((-.9,-.95,.95),(1.0,-.6,1.6))]
    if st>4:S(17);orbit5(g,z-.75,1.62,0,.45,mag)
def maske5(par,M,s=1,m=None,nc=None,froh=0):e=leer(M@T(s=s),par);hier(wild,lambda:maske(e,Matrix.Identity(4),m or bein,nc or samt,1,froh),roh=obsd,rot=samt,tuerk=vio,ocker=blutr,tief=obsd,auge_=vio if froh==0 else eis,knochen=bein);[horn_((k*.34,.02,.5),(k*.72,.0,.72),(k*.62,-.02,1.18),.1,e) for k in(-1,1)]
@geb
def oper(st):# Kathedrale der Schatten mit Orgelpfeifen, Wahrzeichen: Masken
    S(21);g=insel(2.6,st,mag,vio);b=[1.0,1.12,1.22,1.3,1.34][st-1];h=[1.35,1.5,1.65,1.75,1.85][st-1];S(22);k_=Netz();[k_.box((0,-.3-.13*i,.2-.07*i),(1.7+.3*i,.7,.13)) for i in range(3)];k_.ob(obsd,.02,2,True,g);Netz().box((0,.75,h/2),(b*2,1.2,h)).ob(obs,.04,2,True,g)
    B=[(-.72,0),(-.72,h*.5),(-.45,h*.8),(0,h),(.45,h*.8),(.72,h*.5),(.72,0)];platte2d([(x*1.22,z*1.08) for x,z in B],.2,obsd,.04,g,T(0,.12,.18));rohr([(x*1.05,-.0,.18+z*1.02) for x,z in B],.045,mag,7,g,None,1);vorhang(g,0,.02,.26,1.22,h*.72,blutr);Pg=[(-b,0),(-b,.2),(0,b*.95),(b,.2),(b,0)];platte2d(Pg,.3,obsd,.04,g,T(0,.22,h+.0));rohr([(x,.05,h+z) for x,z in Pg[1:4]],.045,viol_,7,g,None,1)
    n=[3,5,7,7,9][st-1]# Orgelpfeifen hinter dem Giebel
    for i in range(n):q=i-(n-1)/2;hh=h+.9+.13*st-abs(q)*.22;drehk([(.1,h*.5),(.1,hh),(.125,hh+.04),(.09,hh+.05),(.09,hh-.1)],dgold,16,.005,g,T(q*.25,.95,0));kugel((q*.25,.95,hh),.07,vio,g,n=10)
    S(23);s=[.75,.84,.92,1.0,1.12][st-1];z=h+b*.55;maske5(g,T(0,.0,z+.5*s,-.06,0,0),s)
    if st>1:[maske5(g,T(q*(b+.32),-.25,1.0+.1*st,-.05,-q*.12,0),.48,samt if q<0 else petrol,mag if q<0 else eis,q>0) or horn_((q*(b+.32),-.1,0),(q*(b+.45),-.1,.4),(q*(b+.32),-.15,.9),.07,g) for q in(-1,1)]
    if st>2:S(24);[nadelt(g,q*(b+.02),.95,0,.32,h+.3,[0,0,.8,1.0,1.1][st-1],6,obs,3,mag) for q in(-1,1)]
    if st>3:S(25);[lat5(q*1.1,-1.5,1.05,g) for q in(-1,1)];[geist(g,(q*.55,-1.15,.95+.3*(q>0)),.9,(mag,eis)[q>0]) for q in(-1,1)];[scholle(g,q*2.3,.2,1.7,.36,0,i) and flamme((q*2.3,.2,1.7),.7,g,(sfeuer,efeuer)[i]) for i,q in enumerate((-1,1))]
    if st>4:S(26);orbit5(g,z-.75,1.95,0,.5,mag)
def hantel5(par,M,r,l):# Hantel aus Obsidian mit glühendem Kern
    e=leer(M,par);rohr([(-l/2-.08,0,0),(l/2+.08,0,0)],r*.15,bein,12,e,None,1);[torus(r*.18,r*.04,dgold,e,T(q*l,0,0,0,pi/2,0),18,6) for q in(-.12,0,.12)]
    for k in(-1,1):
        for x,q,m in((.3,1.0,obs),(.3+.36*r/l,.78,obsd)):e2=leer(T(k*l*x,0,0,0,pi/2,0),e);Netz().prisma(ngon(9,r*q),-r*.15,r*.15).ob(m,.05*r,2,True,e2);torus(r*q*.72,r*.05,(vio,mag)[x>.31],e2,T(0,0,k*r*.155),36,6);[kristall((r*q*.98*cos(a),r*q*.98*sin(a),0),r*.1,r*.32,obsd,e2,(0,pi/2,0) if 0 else (pi/2*0,0,0),5,.4) if 0 else horn_((r*q*.93*cos(a),r*q*.93*sin(a),0),(r*q*1.08*cos(a),r*q*1.08*sin(a),0),(r*q*1.22*cos(a+.1),r*q*1.22*sin(a+.1),0),r*.11,e2) for a in np.arange(0,6.2,2*pi/9)] if x<.31 else 0
        kristall((k*(l*.3+.42*r),0,0),r*.3,r*.5,vio,e,(0,k*pi/2,0),6,.4)
@geb
def halle(st):# Titanenschmiede, Wahrzeichen: Hantel an Ketten
    S(31);g=insel(2.5,st,eisl,vio);w=[1.9,2.1,2.3,2.4,2.45][st-1];h=[.8,.9,1.0,1.05,1.1][st-1];S(32);block(g,0,.55,0,w,1.4,h,None,5,.8,eisl);tor5(g,T(0,-.17,0),.62,h*.85,porte);s=[.45,.55,.62,.72,.82][st-1];zz=h+.42+s*1.2
    for q in(-1,1):# Hörner als Träger, Hantel hängt an Ketten
        x=q*(w/2-.12);rohr([(x,.6,h-.05),(x*1.3,.6,h+.6+s*.5),(x*1.12,.6,zz+s*.75),(x*.7,.6,zz+s*1.35)],lambda t:.15*(1-t)**.7+.02,obsd,9,g);kette(g,(x*.72,.58,zz+s*1.28),(q*s*.42,.55,zz+s*.12),dgold)
    hantel5(g,T(0,.55,zz,0,-.08,-.5),s,s*2.9);runen(g,T(0,.55,h+.06),.72,eisl,14,.018);hantel5(g,T(1.15,-1.2,.3,0,0,-.4),.25,.9)
    if st>1:# Amboss mit Hammer
        S(34);a=leer(T(-1.3,-1.0,0,0,0,.35),g);Netz().box((0,0,.18),(.5,.36,.36)).ob(obsd,.04,2,True,a);platte2d([(-.42,.36),(-.55,.6),(.35,.6),(.62,.5),(.35,.42),(.2,.36)],.34,obs,.03,a);flamme((-.1,0,.6),.5,a,efeuer);h_=leer(T(.32,-.1,.66,0,-.9,.2),a);rohr([(0,0,0),(0,0,.6)],.03,roh,7,h_,None,1);Netz().box((0,0,.62),(.36,.2,.2)).ob(obsd,.03,2,True,h_)
    if st>2:S(35);[nadelt(g,k*(w/2+.18),1.2,0,.3,1.2+.12*st,.8,6,obs,2,eisl) for k in(-1,1)]
    if st>3:S(36);[lat5(x,-1.55,1.05,g,efeuer) for x in(-.55,.5)];p=leer(T(1.85,-.25,0),g);krieger(p,1.0)
    if st>4:S(37);orbit5(g,zz-.95,1.78,0,.5,eisl)
def krieger(par,s=1,waffe=True,m=None,arme=True):# Schattenkrieger
    e=leer(T(s=s),par);m=m or obsd;[rohr([(k*.11,0,.4),(k*.14,-.02,.04)],.08,m,8,e,None,1) or kugel((k*.14,-.06,.05),.09,m,e,(1,1.5,.7),10) for k in(-1,1)];drehk([(.28,.3),(.2,.55),(.27,.8),(.1,.92)],m,14,.01,e);[drehk([(.17,-.06),(.13,.06),(.02,.13)],obs,10,.01,e,T(k*.29,0,.84,0,k*.4,0)) or horn_((k*.32,0,.9),(k*.44,0,1.0),(k*.4,0,1.16),.05,e) for k in(-1,1)];drehk([(.16,.93),(.19,1.08),(.13,1.24),(.02,1.3)],obs,12,.01,e);[kugel((k*.065,-.165,1.08),.032,vio,e,(1.4,.6,.7),10) for k in(-1,1)];[horn_((k*.13,0,1.2),(k*.27,0,1.3),(k*.22,-.02,1.5),.045,e) for k in(-1,1)];kristall((0,-.24,.6),.06,.2,vio,e,(0,0,0),6,.45);fahne((0,.24,.92),.42,.75,samt,e)
    for k in(-1,1) if arme else():rohr([(k*.28,0,.8),(k*.38,-.06,.6),(k*.34,-.2,.5)],.055,m,8,e)
    if waffe:q=leer(T(.35,-.22,.5),e);rohr([(0,0,-.5),(0,0,.8)],.025,bein,6,q,None,1);platte2d([(-.1,.78),(0,1.25),(.1,.78),(0,.7)],.05,vio,.01,q)
def pokal5(par,M):p=leer(M,par);Netz().prisma(ngon(8,.66,pi/8),0,.18,.85).ob(obsd,.03,2,True,p);Netz().prisma(ngon(8,.48,pi/8),.18,.36,.8).ob(obs,.03,2,True,p);runen(p,T(0,0,.19),.6,vio,12,.014);drehk([(.24,.36),(.1,.6),(.08,.84),(.2,.96),(.46,1.17),(.53,1.57),(.56,1.74),(.48,1.74),(.42,1.47),(.1,1.17)],dgold,36,.01,p);[torus(q,.026,vio,p,T(0,0,z),40,6) for q,z in((.5,1.36),(.56,1.74))];[rohr([V((cos(pi/4),sin(pi/4),0))*(k*x)+V((0,0,z)) for x,z in((.44,1.2),(.82,1.3),(.92,1.75),(.72,2.15))],lambda t:.09*(1-t)+.015,obsd,8,p) for k in(-1,1)];return p
@geb
def arena(st):# zerbrochenes Kolosseum um ein Portal, Wahrzeichen: Pokal
    S(41);insel(2.8,st,vio,eisl);g=leer(T(0,0,IZ+.05,s=.97));cam=-pi/4;drehk([(1e-4,.04),(1.42,.04)],portm,60,0,g);runen(g,T(0,0,.06),1.5,vio,24,.024)
    for q,(r,z) in enumerate([(1.8,.4),(2.05,.72),(2.3,1.05),(2.52,1.4)][:min(4,st)]):# Ränge aus Einzelblöcken
        k=17+q
        for i in range(k):
            a=cam+.72+(i+.5)*(2*pi-1.44)/k
            if (i*7+q*3)%11==0 and q>0:continue
            Netz().box((0,0,z/2),(.27,2*pi*r/k*.82*.78,z),T(r*cos(a),r*sin(a),0,0,0,a),grau(.12)).ob((obs,obsd)[(i+q)%2],.025,2,True,g);kugel((r*cos(a),r*sin(a),z+.09),.075,(violf,obsd,magf)[(i*5+q)%3],g,(1,1,1.2),10) if (i+q)%2 else 0
    if st>1:e=leer(T(rz=cam+pi/2)@T(0,-1.95,0),g);[horn_((k*.7,0,0),(k*1.1,-.05,.9),(k*.18,0,1.75),.2,e) for k in(-1,1)];[horn_((k*.98,0,.7),(k*1.3,0,.85),(k*1.38,0,1.25),.09,e) for k in(-1,1)];kristall((0,0,1.6),.12,.5,vio,e,(0,0,0),6,.45)
    if st>2:# Bogenkranz, teils schwebend
        S(44);H=[0,0,1.45,1.7,1.85][st-1];k=9
        for i in range(k):
            a=cam+.85+(i+.5)*(2*pi-1.7)/k;w_=2*2.68*sin((2*pi-1.7)/k/2)*.86;ho_=0 if i%4!=2 else .35;e=leer(T(2.68*cos(a),2.68*sin(a),ho_,0,0,a+pi/2),g);Bo=lambda q,o:[(-w_/2*q,0),(-w_/2*q,H*.55),(0,H*.85+o),(w_/2*q,H*.55),(w_/2*q,0)]
            [Netz().box((s*w_*.43,0,H*.5),(w_*.17,.3,H)).ob(obs,.03,2,True,e) for s in(-1,1)];Netz().box((0,0,H-.06),(w_*1.02,.36,.24)).ob(obsd,.03,2,True,e);rohr([(x*.7,0,z) for x,z in Bo(1,0)],.05,(viol_,eisl)[i%2],6,e,None,1);[horn_((s*w_*.4,0,H),(s*w_*.52,.05,H+.2),(s*w_*.4,0,H+.5),.07,e) for s in(-1,1)]
    S(46);s=[.62,.7,.8,.9,1.0][st-1];z0=.3+.05*st;e=pokal5(g,T(0,0,z0,s=s));kristall((0,0,1.45),.24,[.5,.6,.75,.9,1.0][st-1],vio if st<5 else blau,e,(0,0,0),6,.45)
    if st>3:S(47);f=leer(VIERTEL,g);[lat5(x,-2.0,1.0,f) for x in(-1.05,1.05)];[scholle(f,q*2.75,.5,2.2,.36,0,i) and krieger(leer(T(q*2.75,.5,2.2),f),.62) for i,q in enumerate((-1,1))]
    if st>4:S(48);orbit5(g,z0+2.3,1.35,0,0,eisl)
def pagode5(z,w,h,par,m,nc):hier(koenig,lambda:pagode(z,w,h,par,m),gold=nc)
@geb
def dojo(st):# Tempel der Schattenklinge, Wahrzeichen: Yin und Yang
    S(51);e=insel(2.45,st,vio,eisl);runen(e,T(0,-1.35,.05),.55,eisl,12,.018);[Netz().box((.03*(i%2),-1.35,.14+.17*i),(.3-.07*i,.26-.06*i,.14),T(0,0,0)).ob((obs,bein,obs)[i],.05,3,True,e) for i in range(3)];S(52);f=leer(T(0,.45,0),e);Netz().box((0,0,.14),(2.6,2.3,.28)).ob(obsd,.05,2,True,f);Netz().box((0,-1.25,.08),(.9,.35,.16)).ob(obs,.02,2,True,f)
    def stock(z,w,h,tu):
        Netz().box((0,0,z+h/2),(w*1.7,w*1.6,h)).ob(obs,.03,2,True,f);[rohr([(x*w*.88,-w*.83,z),(x*w*.88,-w*.83,z+h)],.07,blutr,9,f,None,1) for x in(-1,-.42,.42,1)];Netz().box((0,0,z+h*.93),(w*1.86,w*1.76,.1)).ob(obsd,.02,2,True,f)
        if tu:platte2d([(-w*.33,0),(-w*.33,h*.8),(w*.33,h*.8),(w*.33,0)],.08,portm,.005,f,T(0,-w*.81,z));[Netz().box((x*w*.66,-w*.86,z+h*.42),(.03,.03,h*.8)).ob(obsd,0,1,True,f) for x in(-.5,0,.5)]
        else:[gf(f,T(x*w*.55,-w*.81,z+h*.12),w*.24,h*.66,(violf,magf)[x==0]) for x in(-1,0,1)]
    L=[[(.28,.85,.8)],[(.28,1.05,.92)],[(.28,1.08,.92),(1.86,.72,.58)],[(.28,1.1,.92),(1.86,.78,.6),(2.92,.5,.46)],[(.28,1.15,.95),(1.89,.84,.6),(2.92,.56,.48)]][st-1]
    for i,(z,w,h) in enumerate(L):stock(z,w,h,i==0);dh=[.85,.62,.55][i];pagode5(z+h,w*1.32,dh,f,(samt,obsd,samt)[i],(viol_,eisl,viol_)[i]);z=z+h+dh
    s=[.8,.92,.98,1.0,1.12][st-1];krallen(f,0,.0,z-.12,.5*s,.95*s,2,None,0);hier(koenig,lambda:yinyang(f,T(0,-.02,z+.12+.45*s),s),gold=dgold,weissf=hellw,tief=nachts);torus(.53*s,.026,vio,f,T(0,-.02,z+.12+.45*s,pi/2,0,0),50,6)
    if st>1:q=leer(T(1.62,-.95,0,0,0,-.15),e);[horn_((x,0,0),(x*1.35,0,.8),(x*.9,0,1.5),.08,q) for x in(-.45,.45)];rohr([(-.62,0,1.22),(.62,0,1.22)],.05,obsd,8,q,None,1);drehk([(.33,-.03),(.35,0),(.33,.03)],dgold,30,.01,q,T(0,0,.72,pi/2,0,0));torus(.36,.022,vio,q,T(0,0,.72,pi/2,0,0),36,6)
    if st>2:[lat5(k*.95,-1.75,.9,e,(None,efeuer)[k>0]) for k in(-1,1)];[klinge5(e,T(-1.6+.25*i,-.9+.12*i,.0,0,.14*(i-1),.2),.9+.12*i,(vio,eis,mag)[i]) for i in range(3)]
    if st>3:[baum5(e,k*1.75,.75,.95,i) for i,k in enumerate((-1,1))];[geist(e,(k*1.35,-.2,2.3+.3*k),1,(eis,mag)[k>0]) for k in(-1,1)]
    if st>4:orbit5(f,z-.65,1.5,0,0);q=leer(T(0,-1.98,0),e);[rohr([(x,0,0),(x*1.02,0,1.6)],.075,blutr,9,q,None,1) for x in(-.75,.75)];rohr([(-1.2,0,1.95),(-.55,0,1.72),(.55,0,1.72),(1.2,0,1.95)],.09,obsd,9,q);rohr([(-.9,0,1.42),(.9,0,1.42)],.05,blutr,8,q,None,1);kristall((0,-.02,1.35),.09,.4,vio,q,(0,0,0),6,.45)
def klinge5(par,M,h=1,m=None):e=leer(M,par);platte2d([(-.06,0),(-.075,h*.72),(0,h*.0+h*.0)] if 0 else [(-.05,0),(-.08,h*.2),(-.06,h*.62),(.06,h*.62),(.08,h*.2),(.05,0)],.05,m or vio,.012,e);platte2d([(-.2,h*.62),(-.16,h*.68),(.16,h*.68),(.2,h*.62)],.1,dgold,.015,e);rohr([(0,0,h*.66),(0,0,h*.88)],.032,samt,8,e,None,1);kugel((0,0,h*.92),.05,dgold,e,n=10)
def kiste5(k,s):hier(wild,lambda:kiste(k,s),roh=obsd,goldd=dgold,gold=dgold,kristr=mag);e=leer(T(s=s),k);kugel((0,-.4,.42),.09,vio,e,(1.4,.6,1),16);kugel((0,-.45,.42),.035,obsd,e,(.6,.5,1.6),10);[horn_((x*.52,.0,.12),(x*.72,-.12,.02),(x*.7,-.22,-.16),.08,e) for x in(-1,1)]
@geb
def schatz(st):# Drachenhort, Wahrzeichen: Truhe
    S(61);g=insel(2.5,st,vio,mag);R=[1.05,1.15,1.25,1.32,1.38][st-1];h=[1.05,1.2,1.3,1.4,1.45][st-1];S(62);P=ngon(8,R*1.1,pi/8,0,.4);Netz().prisma(P,0,.16,.94,(1,1,1),None,(0,.4)).ob(obsd,.03,2,True,g);Netz().prisma(ngon(8,R,pi/8,0,.4),.1,h,.86,(1,1,1),None,(0,.4)).ob(obs,.05,2,True,g);leiste(ngon(8,R*.88,pi/8,0,.4),h-.1,.14,.16,obsd,.025,g);leiste(ngon(8,R*.93,pi/8,0,.4),h-.13,.03,.08,mag,.004,g)
    for i in range(8):a=pi/8+i*pi/4;horn_((R*1.02*cos(a),.4+R*1.02*sin(a),.05),(R*1.1*cos(a),.4+R*1.1*sin(a),h*.6),(R*.98*cos(a),.4+R*.98*sin(a),h+.45),.1,g)
    # Drachenschädel als Tor
    t=leer(T(0,.4-R*.92,.08),g);q=.95+.05*st;t=leer(T(s=q),t);platte2d([(-.42,0),(-.5,.42),(-.34,.8),(0,.95),(.34,.8),(.5,.42),(.42,0),(.26,.0),(.24,.36),(-.24,.36),(-.26,0)],.34,bein,.05,t);platte2d([(-.24,0),(-.24,.4),(.24,.4),(.24,0)],.2,portm,0,t);[kugel((k*.24,-.19,.58),.095,vio,t,(1.3,.5,.8),14) or horn_((k*.36,0,.78),(k*.78,-.05,1.0),(k*.86,-.1,1.42),.12,t,bein) for k in(-1,1)];[platte2d([(x-.045,.38),(x+.045,.38),(x,.16)],.3,bein,.008,t,T(0,-.06,0)) for x in(-.18,-.06,.06,.18)]
    S(63);mz=lambda *a_:hier(wild,lambda:wild.muenzen(*a_),gold=gold,goldd=goldd);mz(1.05,-1.2,0,.35+.05*st,.2+.05*st,40+30*st,g);mz(-1.05,-1.25,0,.25+.05*st,.14+.05*st,25+20*st,g) if st>1 else 0;s=[1.05,1.18,1.3,1.42,1.52][st-1];kiste5(leer(T(0,.4,h+.22),g),s);runen(g,T(0,.4,h+.08),.85,vio,16,.018);kristgr(1.3,-1.05,.1,.6,mag,.3,g)
    if st>2:S(65);[nadelt(g,k*1.5,1.05,0,.32,.95+.2*st,.85,6,obs,2,mag) for k in(-1,1)]
    if st>3:S(66);[lat5(k*.95,-1.7,1.0,g) for k in(-1,1)];[krieger(leer(T(k*1.75,-.35,0),g),.85) for k in(-1,1)]
    if st>4:S(67);orbit5(g,h-.05,1.75,0,.4,mag)
def pilz(par,x,y,h,r,m,nc):e=leer(T(x,y,0),par);rohr([(0,0,0),(.05,0,h*.5),(0,0,h)],lambda t:.09*h**.5*(1.3-.5*t),bein,10,e);drehk([(1e-4,h-.02),(r*.9,h-.05),(r,h+.02),(r*.85,h+r*.42),(r*.45,h+r*.68),(1e-4,h+r*.74)],m,26,.0,e);torus(r*.9,.03,nc,e,T(0,0,h-.02),30,6);kugeln([(r*q*cos(a),r*q*sin(a),h+r*z,r*.09) for a,q,z in[(-pi/2+U(-1.4,1.4),q_,z_) for q_,z_ in((.86,.36),(.7,.52),(.93,.2),(.5,.66),(.84,.36),(.6,.58))]],.05,nc,e)
@geb
def farm(st):# Mondgarten mit Leuchtpilzen, Wahrzeichen: Apfel
    S(71);g=insel(2.6,st,eisl,mag);x0=-.5 if st>1 else 0;h=[.95,1.15,1.3,1.45,1.55][st-1];S(72);[rohr([(x0+q*cos(a),.5+q*sin(a),-.05),(x0+.38*cos(a+.7),.5+.38*sin(a+.7),h*.4),(x0+.3*cos(a+1.4),.5+.3*sin(a+1.4),h),(x0+.62*cos(a+1.7),.5+.62*sin(a+1.7),h+.42)],lambda t:.17*(1-t)+.05,obsd,9,g) for a in np.arange(0,6.2,pi/3) for q in(.8,)];tor5(g,T(x0,-.12,0),.42,h*.55)
    n=[5,6,8,9,10][st-1];[ton(kugel((x0+.85*cos(a)*q,.5+.7*sin(a)*q,h+.45+U(-.1,.15)),U(.4,.5),laub5[(i*2)%3],g,(1,1,.72),9),U(.85,1.25)) for i,(a,q) in enumerate([(i*2*pi/(n-1),1) for i in range(n-1)]+[(0,0)])];kugeln([(x0+1.2*cos(a),.5+.9*sin(a),h+.42+U(-.15,.2)) for a in np.arange(-pi,0,.32)],.045,eis,g);z=h+.72;s=[.62,.72,.8,.9,1.02][st-1];krallen(g,x0,.5,z-.02,.62*s,.85*s,5,None,pi/2);apfel(g,T(x0,.5,z+.12,0,.08,0,s),apfelm);torus(.7*s,.02,mag,g,T(x0,.5,z+.12+.5*s,.25,.12,0),44,6)
    def beet5(x,y,l,art):
        Netz().box((x,y,.1),(l,.4,.22)).ob(obsd,.04,2,True,g);Netz().box((x,y,.21),(l-.1,.3,.03)).ob(insf,.01,1,True,g)
        for i in range(int((l-.05)/.27)):px=x-l/2+.18+i*.27;(kuerb5(g,px,y,.62) if art else (kugel((px,y,.32),.11,(eis,mag)[i%2],g,(1,1,1.2),10),[horn_((px,y,.22),(px+.1*k,y,.3),(px+.13*k,y,.44),.03,g,laub5[0]) for k in(-1,1)]))
    S(73);beet5(.55,-1.55,1.45,0);beet5(1.35,-.95,1.2,1) if st>1 else 0;pilz(g,-1.45,-.95,.55,.34,samt,mag)
    if st>1:pilz(g,-1.0,-1.35,.35,.24,petrol,eis)
    if st>2:S(75);pilz(g,1.35,.65,1.3+.12*st,.62,samt,mag);pilz(g,1.9,.2,.8,.38,petrol,eis)
    if st>3:S(77);[lat5(x,-1.75 if x>0 else -1.55,1.0,g,efeuer) for x in(-.35,1.55)];pilz(g,-1.95,.6,1.1,.48,petrol,eis);[geist(g,p,.9,m) for p,m in(((.55,-.6,1.1),mag),((1.5,-.4,2.5),eis))]
    if st>4:S(78);orbit5(g,z-.45,1.6,x0*.5,.5,eisl)
apfelm=mat('#e0183c',.0,.18,.05,4,0,None,.25,'#3a0010',.06,coat=.9,emi='#ff1040',es=.22)
def kuerb5(par,x,y,s):hier(wild,lambda:wild.kuerbis(x,y,s,leer(T(0,0,.18),par)),ocker=samt) if 0 else (kugel((x,y,.34),.15,samt,par,(1,1,.8),10),torus(.14,.014,mag,par,T(x,y,.34,pi/2,0,0,(1,.8,1)),18,5))
@geb
def brunnen(st):# Seelenquelle, Wasser stürzt über den Inselrand, Wahrzeichen: Herz
    S(81);e=insel(2.35,st,vio,eisl);R=[1.1,1.2,1.3,1.35,1.4][st-1];S(82);Netz().prisma(ngon(10,R+.2,0),0,.34,.96).ob(obsd,.04,2,True,e);torus(R+.08,.09,obs,e,T(0,0,.36),50,8);drehk([(1e-4,.35),(R,.35)],quell,50,0,e);[torus(q,.018,weissn,e,T(0,0,.365),50,6) for q in(R*.4,R*.62,R*.84)];[horn_(((R+.16)*cos(a),(R+.16)*sin(a),.25),((R+.36)*cos(a),(R+.36)*sin(a),.55),((R+.2)*cos(a),(R+.2)*sin(a),.95),.085,e) for a in np.arange(pi/10,6.3,2*pi/5 if st<3 else pi/5) if abs(math.remainder(a+pi/2,2*pi))>.42]
    Netz().prisma(ngon(6,.42,0),.3,.95,.55).ob(obs,.03,2,True,e);krallen(e,0,0,.85,.6,.75,6);z=1.15;s=[.68,.8,.9,1.04,1.22][st-1];herz2(e,T(0,0,z+.2+.62*s,0,0,0,s));zh=z+.2+.62*s;[rohr([(.3*cos(a),.3*sin(a),.95),(.62*cos(a),.62*sin(a),1.12),(.82*cos(a),.82*sin(a),.75),(.86*cos(a),.86*sin(a),.36)],.045,quell,8,e) for a in[(i+.5)*2*pi/(4+2*min(st,3)) for i in range(4+2*min(st,3))]]
    # Überlauf nach vorn und Wasserfall über den Rand
    b=.34+.03*st;yr=-2.5;v=[(x,y,zz) for y,zz in((-R+.05,.37),(-R-.22,.34),(-R-.3,.07),(yr+.1,.07),(yr-.05,.0),(yr-.1,-.35),(yr-.06,-.72)) for x in(-b,b)];o=Netz().add(v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(4)]).ob(quell,0,1,True,e);o.modifiers.new('s','SOLIDIFY').thickness=.05;[rohr([(x,yr+.05,.07),(x*1.05,yr-.08,.0),(x*1.12,yr-.17,-.3),(x*1.15,yr-.19,-.62-U(0,.16))],lambda t:.05*(1-.45*t),(quell,weissf,quell,wasser2)[i%4],7,e) for i,x in enumerate(np.linspace(-b*.92,b*.92,15))];kugeln([(U(-b,b)*1.1,yr-.08+U(-.1,.08),-.74+U(-.05,.06),U(.05,.1)) for _ in range(18)],.07,weissf,e);[Netz().box((k*(b+.08),(yr-R)/2-.1,.1),(.12,-yr-R-.3,.16)).ob(obs,.03,2,True,e) for k in(-1,1)]
    if st>1:runen(e,T(0,0,zh,.3,.15,0),.95*s,vio,18,.02)
    if st>2:S(84);[pilz(e,k*1.75,-.55,.5,.3,(samt,petrol)[k>0],(mag,eis)[k>0]) for k in(-1,1)]
    if st>3:S(85);[nadelt(e,k*1.5,1.1,0,.28,1.35,.95,6,obs,2,(viol_,eisl)[k>0]) for k in(-1,1)];[lat5(k*1.1,-1.65,1.0,e) for k in(-1,1)];[geist(e,(k*1.25,-.3,1.7+.2*k),1,(mag,eis)[k>0]) for k in(-1,1)]
    if st>4:S(86);orbit5(e,zh-1.0,1.85,0,0,eisl)
@geb
def bank(st):# Schattenbank, Wahrzeichen: Goldmünze in Krallen
    S(91);g=insel(2.5,st,mag,vio);w=[1.9,2.1,2.3,2.4,2.4][st-1];h=[1.0,1.12,1.2,1.28,1.32][st-1];S(92);block(g,0,.55,0,w,1.35,h,None,6,.85,mag,False);tor5(g,T(0,-.14,0),.58,h*.8);[(drehk([(.13,.1),(.1,.2),(.09,h-.2),(.14,h-.08)],dgold,16,.01,g,T(x,-.3,0))) for x in[k*q for k in(-1,1) for q in((.62,.98) if w>2.2 else (.62,))]]
    Pg=[(-w/2-.12,0),(0,.62),(w/2+.12,0)];platte2d(Pg,.4,obsd,.03,g,T(0,.0,h));rohr([(x,-.2,h+z) for x,z in Pg],.04,mag,7,g,None,1);kugel((0,-.2,h+.24),.13,vio,g,(1.5,.5,.8),16);kugel((0,-.27,h+.24),.05,obsd,g,(.5,.4,1.7),10);H=[.15,.35,.6,.85,.95][st-1];Netz().prisma(ngon(6,.62,0,0,.6),h,h+.3+H,.8,(1,1,1),None,(0,.6)).ob(obs,.03,2,True,g);z=h+.3+H;[gf(g,T(q*.27,.6-.5,h+.42,-.05,0,0),.16,H*.6,(magf,violf)[abs(q)]) for q in(-1,0,1)] if st>2 else 0
    s=[.72,.8,.86,.96,1.08][st-1];krallen(g,0,.6,z-.05,.95*s,1.35*s,2,None,0);krallen(g,0,.6,z-.05,.5*s,.5*s,4,None,pi/4);me=leer(T(0,.52,z+.12+1.0*s,0,0,0,s*.95),g);muenze(me,Matrix.Identity(4),gold,gelbn);torus(1.03,.03,mag,me,T(rx=pi/2),60,6);S(93);mz=lambda *a_:hier(wild,lambda:wild.muenzen(*a_),gold=gold,goldd=goldd);mz(1.4,-1.2,0,.3+.03*st,.2+.04*st,40+20*st,g)
    if st>1:S(94);q=leer(T(-1.4,-1.05,0,0,0,.2),g);rohr([(0,0,0),(0,0,1.15)],.05,obsd,8,q,None,1);rohr([(-.5,0,1.05),(0,0,1.2),(.5,0,1.13)],.035,dgold,8,q);[(rohr([(k*.48,0,zz),(k*.48+x,0,zz-.38)],.01,bein,4,q,None,1)) for k,zz in((-1,1.05),(1,1.13)) for x in(-.14,.14)];[drehk([(1e-4,-.05),(.14,-.03),(.19,.03)],dgold,20,0,q,T(k*.48,0,zz-.4)) for k,zz in((-1,1.05),(1,1.13))];kristall((-.48,0,.64),.08,.28,vio,q,(0,0,0),6,.45);kugel((.48,0,.8),.09,gold,q,(1,1,.6),12)
    if st>2:[nadelt(g,k*(w/2+.15),1.1,0,.3,h+.15*st,.85,6,obs,3,mag) for k in(-1,1)]
    if st>3:S(95);[lat5(k*.85,-1.5,1.05,g) for k in(-1,1)];[(scholle(g,k*2.3,.1,1.75,.38,0,i),mz(k*2.3,.1,1.75,.26,.3,40,g)) for i,k in enumerate((-1,1))]
    if st>4:S(96);orbit5(g,z-.15,1.72,0,.55,mag)
def trichter5(par,M,s=1):# Dämonenhorn
    e=leer(M@T(s=s),par);k=T(0,-.05,.85,1.15,0,0);rohr([(-.45,.35,1.15),(-.5,.4,.45),(0,.35,.12),(.1,.15,.5),(0,-.02,.88)],lambda t:.03+.11*t,obsd,12,e);[torus(.075+.02*i,.022,dgold,e,T(*p,0,.6,0),16,6) for i,p in enumerate(((-.5,.4,.5),(-.2,.38,.2),(.08,.2,.42)))];drehk([(.12,0),(.16,.14),(.26,.36),(.46,.54),(.64,.6),(.62,.64),(.42,.57),(.2,.4)],bein,30,0,e,k);torus(.64,.04,dgold,e,k@T(0,0,.62),44,6);drehk([(.24,.42),(1e-4,.4)],portm,24,0,e,k);torus(.36,.02,vio,e,k@T(0,0,.56),36,6);[horn_(k@V((.62*cos(a),.62*sin(a),.6)),k@V((.8*cos(a),.8*sin(a),.62)),k@V((.86*cos(a),.86*sin(a),.8)),.07,e) for a in np.arange(pi/2,6.3+pi/2,2*pi/5)];return e,k
@geb
def radio(st):# Rufturm, Wahrzeichen: Horn
    S(101);g=insel(2.35,st,vio,mag);H=[1.35,1.75,2.1,2.4,2.6][st-1];S(102);Netz().prisma(ngon(6,1.05,0,0,.45),0,.2,.9,(1,1,1),None,(0,.45)).ob(obsd,.03,2,True,g);Netz().prisma(ngon(6,.85,0,0,.45),.15,.85,.8,(1,1,1),None,(0,.45)).ob(obs,.04,2,True,g);tor5(g,T(0,-.28,.02),.4,.62);[gf(g,T(k*.62,.45-.36,.28,0,0,k*pi/3),.2,.42,magf) for k in(-1,1)]
    for i in range(3):a=pi/2+i*2*pi/3+pi/3;rohr([(.62*cos(a+t*2.2)*(1-.55*t),.45+.62*sin(a+t*2.2)*(1-.55*t),.75+(H-.7)*t) for t in np.linspace(0,1,9)],lambda t:.13-.05*t,(obsd,obs,obsd)[i],9,g,None,2)
    kristall((0,.45,.9),.16,H-.9,vio,g,(0,0,0),6,.4);[runen(g,T(0,.45,z,.12*(-1)**i,.08,0),.52-.03*i,(vio,mag)[i%2],10,.015) for i,z in enumerate(np.arange(1.25,H-.1,.5))];Netz().prisma(ngon(6,.42,0,0,.45),H-.1,H+.12,1.35,(1,1,1),None,(0,.45)).ob(obsd,.03,2,True,g);krallen(g,0,.45,H,.62,.55,6,None,0);s=[.88,.96,1.04,1.14,1.24][st-1];e,k=trichter5(g,T(0,.5,H+.1),s)
    if st>1:[torus(.5+.2*i,.022,(mag,vio,eisl)[i],e,k@T(0,0,.86+.2*i),50,6) for i in range(min(3,st-1))]
    if st>1:# Glocke im Horngestell
        S(103);q=leer(T(1.45,-.7,0,0,0,-.25),g);[horn_((x*.42,0,0),(x*.62,0,.7),(x*.02,0,1.3),.09,q) for x in(-1,1)];drehk([(.3,.42),(.24,.5),(.2,.75),(.1,.88),(1e-4,.9)],dgold,24,.01,q);kugel((0,0,.42),.06,vio,q,n=10);torus(.29,.02,mag,q,T(0,0,.45),28,6)
    if st>2:S(104);[scholle(g,k*1.75,.25,1.25+.3*(k>0),.32,0,i) and horn5(g,k*1.75,.25,1.25+.3*(k>0),k) for i,k in enumerate((-1,1))]
    if st>3:S(105);[lat5(k_*.72,-1.45,1.0,g) for k_ in(-1,1)];[nadelt(g,k_*1.35,1.15,0,.26,1.3,.9,6,obs,2,mag) for k_ in(-1,1)];[geist(g,p,1,eis) for p in((-1.0,-.6,1.2),(.9,-.35,1.9))]
    if st>4:S(106);orbit5(g,H*.62,1.55,0,.45,mag)
def horn5(par,x,y,z,k):e=leer(T(x,y,z,0,0,k*.5,.5),par);trichter5(e,T(),1)
@geb
def kino(st):# Spiegel der Erinnerung, Wahrzeichen: Filmrolle
    S(111);g=insel(2.6,st,mag,vio);b=[1.0,1.15,1.28,1.38,1.44][st-1];h=[1.35,1.55,1.7,1.82,1.92][st-1];y=.95;S(112);F=lambda s,o=0:[(-b*s,0),(-b*s,h*.62+o),(-b*s*.72,h*.9+o),(0,h+.12+o*1.6),(b*s*.72,h*.9+o),(b*s,h*.62+o),(b*s,0)];z0=.28;Netz().box((0,y+.1,.15),(b*2.5,.8,.3)).ob(obsd,.04,2,True,g);platte2d(F(1.16,.14),.3,obs,.05,g,T(0,y+.1,z0));platte2d(F(1.06,.06),.36,dgold,.02,g,T(0,y+.1,z0))
    him=leucht('#2a1080',1.05);n_=him.node_tree;tc=n_.nodes.new('ShaderNodeTexCoord');sx=n_.nodes.new('ShaderNodeSeparateXYZ');n_.links.new(tc.outputs['Generated'],sx.inputs[0]);cr=n_.nodes.new('ShaderNodeValToRGB');n_.links.new(sx.outputs[2],cr.inputs[0]);k=cr.color_ramp.elements;k[0].color=(*lin('#d868ff'),1);k[0].position=.12;k[1].color=(*lin('#140a4c'),1);k[1].position=.95;q=k.new(.5);q.color=(*lin('#5a28d0'),1);n_.links.new(cr.outputs[0],n_.nodes['Emission'].inputs[0]);platte2d(F(1),.4,him,0,g,T(0,y+.1,z0));yb=y-.12;S(7)
    kugel((b*.38,yb,z0+h*.66),h*.17,weissn,g,(1,.08,1),24);kugel((b*.31,yb-.02,z0+h*.7),h*.15,leucht('#4a22b8',.9),g,(1,.05,1),24)# Mondsichel, Schloss, Drache
    [platte2d([(x-w_,0),(x-w_,hh*.72),(x,hh),(x+w_,hh*.72),(x+w_,0)],.02,schwarz,0,g,T(0,yb-.02,z0)) for x,w_,hh in((-b*.72,.09,h*.36),(-b*.5,.12,h*.52),(-b*.27,.1,h*.4),(-b*.02,.08,h*.28),(b*.3,.1,h*.24),(b*.62,.12,h*.32),(b*.85,.08,h*.2))];Netz().box((0,yb-.02,z0+h*.07),(b*1.98,.02,h*.14)).ob(schwarz,0,1,True,g);[Netz().box((x,yb-.04,z0+h*zz),(.03,.02,.06)).ob(gelbn,0,1,True,g) for x,zz in((-b*.5,.33),(-b*.45,.24),(-b*.72,.22),(b*.62,.2),(-b*.27,.25))]
    platte2d([(-.05,.02),(-.3,.16),(-.42,.05),(-.26,.06),(-.12,-.05),(.0,-.04),(.12,-.05),(.26,.06),(.42,.05),(.3,.16),(.05,.02),(0,.09)],.02,schwarz,0,g,T(-b*.18,yb-.02,z0+h*.76));kugeln([(U(-b*.85,b*.85),yb-.0,z0+h*U(.55,.8),.016) for _ in range(14)],.016,weissn,g)
    rohr([(x,y-.12,z0+z) for x,z in F(1.03,.03)],.03,mag,7,g,None,1);[horn_((k*b*1.1,y,z0+h*.55),(k*b*1.4,y-.05,z0+h*.85),(k*b*1.18,y-.05,z0+h*1.3),.13,g) for k in(-1,1)];S(113)
    for j in range([1,2,2,2,3][st-1]):# Grabsteinsitze mit Geistern
        for i,x in enumerate((-.9,-.3,.3,.9) if j%2==0 else(-.6,0,.6)):
            yy=-.3-.52*j;platte2d([(-.17,0),(-.17,.32),(-.1,.44),(.1,.44),(.17,.32),(.17,0)],.09,obs,.025,g,T(x,yy,.0));Netz().box((x,yy+.17,.12),(.32,.3,.1)).ob(samt,.03,2,True,g)
            if (i+j)%2==0:kugel((x,yy+.12,.5),.13,(eisl,magf,violf)[(i+j)%3],g,(1,1,1.15),16)
    z=z0+h+.2;s=[.6,.68,.76,.86,.98][st-1];krallen(g,0,y+.1,z-.05,.75*s,.8*s,2,None,0);r_=leer(T(0,y+.02,z+.12+.8*s,pi/2,0,0,s),g);drehk([(.8,-.1),(.86,-.07),(.86,.07),(.8,.1)],obsd,44,.015,r_);[torus(.86,.045,m,r_,T(0,0,q),50,6) for m,q in((dgold,.05),(dgold,-.05))];torus(.74,.02,mag,r_,T(0,0,.11),50,6);[drehk([(.19,-.12),(.19,.115)],portm if i%2 else porte,20,0,r_,T(.46*cos(a),.46*sin(a),0)) or torus(.2,.032,dgold,r_,T(.46*cos(a),.46*sin(a),.11),22,6) for i,a in enumerate(np.arange(pi/2,6.2+pi/2,2*pi/5))];kugel((0,0,.1),.12,vio,r_)
    if st>2:S(114);[lat5(k*1.75,-.55,1.05,g) for k in(-1,1)];[stand5(g,k*1.55,.35,1.7,blutr) for k in(-1,1)]
    if st>3:S(115);[nadelt(g,k*(b+.42),y+.3,0,.3,1.85,1.0,6,obs,3,mag) for k in(-1,1)];[geist(g,(k*1.3,-.9,1.35+.25*k),1,(eis,mag)[k>0]) for k in(-1,1)]
    if st>4:S(116);orbit5(g,z+.05,1.68,0,y,mag)
@geb
def festung(st):# Zitadelle des Schattenschwerts
    S(121);insel(3.05,st,vio,mag);g=leer(T(0,0,IZ+.05,s=1.0)@VIERTEL);R=2.1;h=[.85,1.0,1.1,1.2,1.25][st-1];P=ngon(6,R,0);S(122);Netz().prisma(ngon(6,R*1.05,0),0,.18,.96).ob(obsd,.04,2,True,g);Netz().prisma(P,.1,h,.93).ob(obs,.05,2,True,g);leiste(ngon(6,R*.94,0),h-.08,.16,.2,obsd,.03,g);leiste(ngon(6,R*.98,0),h-.12,.03,.1,viol_,.004,g)
    for i in range(6):# Wandfenster und Zacken
        a=(i+.5)*pi/3
        if sin(a)>.5:continue
        ap=R*.955*cos(pi/6)
        for u in(-.62,-.2,.2,.62):
            if abs(a+pi/2)%(2*pi)<.1 or abs(a-3*pi/2)<.1:
                if abs(u)<.5:continue
            gf(g,T(ap*cos(a)-u*sin(a),ap*sin(a)+u*cos(a),h*.28,-.06,0,a+pi/2),.2,h*.5,(violf,magf)[abs(u)>.4])
        [horn_((ap*.98*cos(a)-u*sin(a),ap*.98*sin(a)+u*cos(a),h),(ap*1.06*cos(a)-u*sin(a),ap*1.06*sin(a)+u*cos(a),h+.16),(ap*cos(a)-u*sin(a),ap*sin(a)+u*cos(a),h+.4),.06,g) for u in(-.75,-.45,-.15,.15,.45,.75)]
    tor5(g,T(0,-R*.955*cos(pi/6),0),.8,h*.95);n=[2,4,6,6,6][st-1];S(123);[nadelt(g,R*.98*cos(a),R*.98*sin(a),0,.4,h+[.25,.35,.45,.6,.7][st-1],[.7,.8,.95,1.1,1.2][st-1],6,obs,2) for a in[-pi/3,-2*pi/3,0,pi,pi/3,2*pi/3][:n]]
    Netz().prisma(ngon(6,1.25,pi/6),h-.05,h+.45,.85).ob(obsd,.05,2,True,g);Netz().prisma(ngon(6,.95,0),h+.4,h+.8,.8).ob(obs,.05,2,True,g);runen(g,T(0,0,h+.82),.62,vio,14,.02);krallen(g,0,0,h+.45,1.35,1.5,6,None,0)
    # das Schwert steckt im Kern
    s=[.8,.92,1.02,1.12,1.22][st-1];q=leer(T(0,0,h+.7,0,0,.12,s),g);platte2d([(-.2,-.1),(-.27,.55),(-.24,1.95),(.24,1.95),(.27,.55),(.2,-.1)],.12,obsd,.03,q);platte2d([(-.27,.0),(-.36,.55),(-.3,1.95),(.3,1.95),(.36,.55),(.27,0)],.06,vio,.01,q);platte2d([(-.05,.1),(-.06,1.85),(.06,1.85),(.05,.1)],.16,mag,.005,q);[Netz().box((0,-.075,.35+.3*i),(.2,.03,.035),T(0,0,0,0,(.5,-.5)[i%2],0)).ob(weissn,.003,1,True,q) for i in range(5)]
    platte2d([(-.95,2.28),(-.62,1.98),(-.3,1.9),(.3,1.9),(.62,1.98),(.95,2.28),(.55,2.16),(.2,2.14),(-.2,2.14),(-.55,2.16)],.24,dgold,.03,q);kugel((0,-.12,2.03),.12,vio,q,n=16);rohr([(0,0,2.1),(0,0,2.68)],.075,samt,9,q,None,1);[torus(.08,.018,dgold,q,T(0,0,zz),16,6) for zz in(2.25,2.4,2.55)];kristall((0,0,2.66),.13,.4,vio,q,(0,0,0),6,.45)
    if st>2:# Schattenschwingen
        S(125)
        for k in(-1,1):
            for i in range(3+st-2):a=.25+.3*i;L=1.75-.2*i;b_=V((k*.35,.55,h+.9));m_=b_+V((k*L*.62*cos(a),.12,L*.7*sin(a)+.25));e_=b_+V((k*L*cos(a),.1,L*sin(a)+.1));rohr([b_,m_,e_],lambda t:.11*(1-t)+.008,(obsd,samt)[i%2],7,g);rohr([b_+V((0,-.09,0)),m_+V((0,-.1,0)),e_],lambda t:.03*(1-t)+.004,viol_,5,g)
    if st>3:S(126);[(scholle(g,k*2.75,-.35,1.55+.3*k,.55,.8,i),kette(g,(k*1.9,-.1,h+.5),(k*2.45,-.35,1.45+.3*k))) for i,k in enumerate((-1,1))];[lat5(k*.75,-2.25,1.0,g) for k in(-1,1)];[krieger(leer(T(k*1.35,-2.1,0),g),.9) for k in(-1,1)]
    if st>4:S(127);orbit5(g,h+1.25,2.15,0,0)
@geb
def bauplatz(st):
    S(131);e=insel(2.35,1);runen(e,T(0,.1,.05),1.35,vio,20,.024);runen(e,T(0,.1,.05),.8,eisl,14,.018);[horn_((x,y,0),(x*1.12,y*1.12,.45),(x,y,.95),.09,e) for x,y in((-1.5,-1.1),(1.5,-1.1),(1.5,1.3),(-1.5,1.3))];[kette(e,a,b) for a,b in(((-1.5,-1.1,.6),(1.5,-1.1,.6)),((1.5,-1.1,.6),(1.5,1.3,.6)),((-1.5,-1.1,.6),(-1.5,1.3,.6)))]
    [Netz().box((0,0,0),(.55,.4,.3),T(*p,*q),grau(.1)).ob(m,.04,2,True,e) for p,q,m in(((-.4,.2,.18),(0,0,.1),obs),((.25,.25,.18),(0,0,-.1),obsd),((-.08,.2,.55),(.1,.2,.3),obs),((.35,.1,1.05),(.4,.3,.6),obsd),((-.45,.25,1.3),(-.3,.4,.2),obs),((.05,.3,1.7),(.6,.2,1),obsd))];strahl(e,0,.2,.06,.5,.75,1.8,holo(Q['v'],.9,.06));krieger(leer(T(1.0,-.55,0,0,0,-.4),e),.85,False);kristgr(-1.05,-.6,.05,.6,vio,.2,e)
SK={('wunder',5):.93,('wunder',3):.97,('dojo',5):.92,('dojo',4):.95,('radio',5):.94,('radio',4):.97,('bank',5):.93,('bib',5):.95,('rathaus',5):.97,('kino',5):.96}
@geb
def wunder(st):# Wunderkammer (Hobbys), Wahrzeichen: Kartenfächer mit Kristallkugel. Baukörper in wk.py
    import wk;S(121);g=insel(2.5,st,mag,vio);S(122);wk.kammer(g,wk.ph(st),wk.pal(gross=0.93,wand=obs,wand2=obsd,rahmen=dgold,rand=dgold,dach=samt,fenster=violf,tuer=obsd,holz=obsd,stoff=blutr,licht=eisl,kugel=mat(Q['m'],0,.05,0,5,0,None,0,var=0,coat=1,emi=Q['m'],es=1.0),auge=mag,ring=mag,wf=bein,z0=0))
def setze(f,st,M=None):
    sk=SK.get((f.__name__,st))
    if sk:M=(M or Matrix.Identity(4))@T(s=sk)
    vor=set(bpy.context.scene.collection.objects);kit._st.__init__();f(st);kit._st.ob(insf,.02) if kit._st.n else 0
    if M is not None:
        p=leer(M)
        for o in set(bpy.context.scene.collection.objects)-vor-{p}:
            if o.parent is None:o.parent=p
LICHTS=dict(sonne=2.3,himmel=.42,hc=('#5c6480','#8c8894'),rand=3.0,schein=.75,bel=.3)
if __name__=='__main__':haupt(G,setze,FL,'s','sfeuer.json',LICHTS,mat(Q['feld'],0,.8,.4,5))
