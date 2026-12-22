# Böden je Zeitalter für die Vorführseite
import sys;from kit import *
import kit
a=sys.argv[1];U=bl.rnd.uniform;bl.rnd.seed(4)
if a=='wild':
    wiese(20,.5,halme=52000)
elif a=='koenig':
    wiese(20,3.9,halme=50000);n=Netz()
    for r in range(13):
        R=.28+r*.27;k=max(5,int(2*pi*R/.42));o=U(0,1)
        for i in range(k):a0=(i+o)*2*pi/k;w=2*pi*R/k;n.box((0,0,.03),(.25,w*.93,.08+U(0,.03)),T(R*cos(a0),R*sin(a0),0,0,0,a0),grau(.16),.012)
    n.ob(sockel,.03);Netz().prisma(ngon(40,3.75),0,.03).ob(moer,0)
elif a=='maschine':
    wiese(20,4.0,halme=50000);P=ngon(8,3.9,pi/8);Netz().prisma(P,0,.07).ob(dstahl,.03);n=Netz()
    for i in range(-7,8):
        for j in range(-7,8):
            x,y=i*.52,j*.52
            if max(abs(x),abs(y))<3.45 and abs(x)+abs(y)<4.85:n.box((x,y,.09),(.48,.48,.05),None,grau(.14));
    n.ob(stahl if 0 else mat('#6a6f80',.5,.45,.4,6,.6,'#d8deee',.6,'#0a0c14',.2),.02);leiste(P,.05,.1,.12,gold,.02)
else:
    Netz().add([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)]).ob(mat('#141a3c',.4,.35,.2,3,var=.15),0)
    for i in range(-14,15):
        for q in(0,1):m=(blauf if i%4 else rosa);w=.012 if i%4 else .03;Netz().box((i*.75,0,.01) if q else (0,i*.75,.01),(w,40,.01) if q else (40,w,.01)).ob(m,0,1)
szene((0,0,0),26,1500,1500,16,aus=f'boden_{a}.png',richt=(10,-10,8.165),sonne=3.7 if a!='neon' else 1.2,himmel=.5 if a!='neon' else .35)
