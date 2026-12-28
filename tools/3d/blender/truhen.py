# Entwürfe für neue Lootboxen (28.12.2026, Ramsis hat noch nicht gewählt). FREI=1 python truhen.py <name,name> <Proben> <Breite> -> dinge/<name>.png
# Namen: truhe_c|r|e|l (zu), truhe_auf, wuerfel_r, wuerfel_auf, fell_r, fell_auf. Die Farbe steht für die Seltenheit.
import sys
_t=open('dinge.py').read();_i=_t.index("if __name__=='__main__':");exec(compile(_t[:_i],'dinge.py','exec'))
RF=dict(c='#c4d0e0',r='#4aa8ff',e='#b06aff',l='#ffc83a')
eisen_=lambda:mat('#4a4e58',.95,.38,.2,10,.8,'#c8ccd6',.6,'#0c0c10',.12)
def deckel(d,ho,band,R_=.60,B=.95):# gewölbter Deckel, Scharnier hinten oben
    n=12
    for x0,x1,mm,r_ in((-B,B,ho,R_),(-B+.05,-B+.21,band,R_+.035),(-.08,.08,band,R_+.035),(B-.21,B-.05,band,R_+.035)):
        P=[(-r_*cos(w)-.60,r_*sin(w)) for w in np.linspace(0,pi,n+1)];Netz().add([(x,p,q) for x in(x0,x1) for p,q in P],[(i,i+1,n+2+i,n+1+i) for i in range(n)]+[tuple(range(n,-1,-1)),tuple(range(n+1,2*n+2))]).ob(mm,.015,2,True,d)
def schatz(z,f):# was beim Öffnen zu sehen ist
    m=stf();go=m['gold'];rg=np.random.default_rng(3);[drehk([(1e-4,0),(.13,0),(.13,.035),(1e-4,.035)],go,20,.008,None,T(rg.uniform(-.7,.7),rg.uniform(-.4,.36),z+rg.uniform(0,.12),rg.uniform(-.5,.5),rg.uniform(-.5,.5),0)) for _ in range(40)]
    [kristall((x,y,z+.06),.11,.3,leucht(c,1.6,'#ffffff'),None,(rx,.3,0),6,.4) for x,y,c,rx in((-.45,-.2,f,.3),(.35,-.1,'#ffffff',-.2),(.0,.2,f,.1))];punktlicht((0,-.3,z+.7),45,f,.3)
def truhe(f,auf=0.):# A: schwere Schatztruhe, Eisen und Eiche, Edelstein in der Farbe der Seltenheit
    m=stf();ho=buckel(mat('#4a2c16',0,.62,.6,6,.7,'#8a6038',.75,'#0c0502',.25),22,.35,d=.015);ei=eisen_();go=m['gold'];gl=leucht(f,2.6)
    Netz().box((0,0,.07),(2.35,1.62,.14)).ob(m['stein'],.04,2);Netz().box((0,0,.59),(1.9,1.2,.9)).ob(ho,.03,3)
    fu=mat('#1c0f06',0,.9);[Netz().box((0,s*.603,z),(1.9,.012,.014)).ob(fu,0) for z in(.44,.74) for s in(-1,1)]
    [Netz().box((x,0,.59),(.16,1.26,.94)).ob(ei,.02,2) for x in(-.82,0,.82)];[Netz().box((0,y,z),(1.96,.08,.10)).ob(ei,.015,2) for y in(-.60,.60) for z in(.20,1.0)]
    [kugel((x+dx,-.645,z),.03,go,None,(1,.6,1),8) for x in(-.82,.82) for dx in(-.045,.045) for z in(.32,.6,.86)]
    d=leer(T(0,.60,1.06,auf,0,0));deckel(d,ho,ei);[kugel((x,-.6-.63*cos(w),.63*sin(w)),.03,go,d,(1,1,1),8) for x in(-.82,0,.82) for w in(.5,1.1,1.57,2.0,2.6)]
    nur(Netz().box((0,-.02,1.03),(1.74,1.04,.05)).ob(gl,.01))
    platte2d([(-.2,-.24),(-.22,.1),(0,.22),(.22,.1),(.2,-.24)],.10,go,.02,None,T(0,-.66,.82));kristall((0,-.74,.76),.1,.22,gl,None,(pi/2,0,0),6,.4)
    [torus(.16,.035,ei,None,T(s*.98,0,.66,0,pi/2,0),24,8) for s in(-1,1)];punktlicht((0,-1.1,1.2),14,f,.3)
    if auf:schatz(1.04,f)
def wuerfel(f,auf=0.):# B: System-Würfel aus Obsidian mit Runen, schwebt über einem Runenkreis
    m=stf();ob=mat('#12141c',.6,.18,.1,8,.9,'#5a6688',.5,'#000000',.1,coat=.8);ei=eisen_();gl=leucht(f,3.2);z0=.38;h=auf*.6
    torus(1.05,.035,gl,None,T(0,0,.03),56,6);torus(.78,.015,gl,None,T(0,0,.03),48,6);[nur(Netz().box((.92*cos(w),.92*sin(w),.03),(.2,.03,.012),T(0,0,0,0,0,w)).ob(gl,0)) for w in np.arange(8)*pi/4]
    Netz().box((0,0,z0+.43),(1.3,1.3,.86)).ob(ob,.05,3);e=leer(T(0,0,z0+.88+h,0,0,auf*.45));Netz().box((0,0,.22),(1.3,1.3,.44)).ob(ob,.05,3,True,e)
    nur(Netz().box((0,0,z0+.87+h/2),(1.2,1.2,.03+h)).ob(gl,0)) if not auf else kugel((0,0,z0+.95+h/2),.3,gl,None,(1,1,1),16)
    for a in(0,1):# Runen auf den beiden sichtbaren Seiten
        q=(lambda u,z,b,hh:Netz().box((u,-.656,z0+z),(b,.012,hh)).ob(gl,0)) if a==0 else (lambda u,z,b,hh:Netz().box((.656,u,z0+z),(.012,b,hh)).ob(gl,0))
        [q(u,.43,.03,.5) for u in(-.34,.34)];[q(0,z,.71,.03) for z in(.18,.68)];[q(u,.43,.03,.22) for u in(-.12,0,.12)];q(0,.43,.3,.03)
    [Netz().box((sx*.6,sy*.6,z0+z),(.2,.2,.2)).ob(ei,.03,2) for sx in(-1,1) for sy in(-1,1) for z in(.08,)];[Netz().box((sx*.6,sy*.6,.36),(.2,.2,.2)).ob(ei,.03,2,True,e) for sx in(-1,1) for sy in(-1,1)]
    punktlicht((0,-1.2,1.1),16,f,.3)
    if auf:punktlicht((0,0,z0+1.0),60,f,.3)
def fell(f,auf=0.):# C: Kiste im Stil des Zeitalters, hier Wildnis: Holz, Fell, Knochen, Stoßzähne
    m=stf();ho=buckel(mat('#4e3018',0,.7,.6,6,.7,'#8a6038',.75,'#0c0502',.3),18,.4,d=.02);fl=mat('#b08450',0,.95,.9,3,.3,'#e8cfa0',.5,'#3a200c',.3);kn=mat('#e8dcc0',0,.6,.3,8,.5,'#fff8e8',.6,'#6a5a40',.2);seil=mat('#a88a52',0,.9,.5,14,.4,'#d8c088',.6,'#3a2a10',.2);gl=leucht(f,2.6)
    Netz().box((0,0,.52),(1.85,1.15,.9)).ob(ho,.05,3);[drehk([(1e-4,0),(.12,0),(.12,1.12),(1e-4,1.12)],ho,12,.02,None,T(sx*.95,sy*.6,0)) for sx in(-1,1) for sy in(-1,1)]
    [Netz().box((x,0,.52),(.07,1.2,.94)).ob(seil,.02,2) for x in(-.55,.55)]
    d=leer(T(0,.62,1.0,auf,0,0));Netz().box((0,-.62,.08),(2.05,1.34,.16)).ob(fl,.06,3,True,d);[kugel((x,-1.28,.04),.09,fl,d,(1.3,.7,1),8) for x in np.linspace(-.9,.9,9)]
    nur(Netz().box((0,-.02,.98),(1.7,1.0,.04)).ob(gl,.01))
    [(rohr([(-.42*s,-.62,.26),(.42*s,-.62,.78)],.05,kn,10),[kugel((u*s,-.62,v),.075,kn,None,(1,1,1),10) for u,v in((-.44,.24),(.44,.8))]) for s in(-1,1)]
    torus(.17,.04,kn,None,T(0,-.66,.52,pi/2,0,0),20,6);kugel((0,-.66,.52),.13,gl,None,(1,.5,1),12)
    [rohr([(s*1.0,0,.12),(s*1.32,0,.62),(s*1.12,0,1.3)],lambda t:.1*(1-t)+.014,kn,10) for s in(-1,1)];punktlicht((0,-1.1,1.1),14,f,.3)
    if auf:schatz(.98,f)
for _k,_f in RF.items():G['truhe_'+_k]=lambda f=_f:truhe(f)
G['truhe_auf']=lambda:truhe(RF['l'],-1.05);G['wuerfel_r']=lambda:wuerfel(RF['r']);G['wuerfel_auf']=lambda:wuerfel(RF['e'],1.);G['fell_r']=lambda:fell(RF['r']);G['fell_auf']=lambda:fell(RF['l'],-1.0)
def fest_aus():# fester Bildausschnitt, damit die Einzelbilder der Animation deckungsgleich sind
    for x in(-1.25,1.25):
        for y in(-.9,1.5):
            for z in(0,2.3):o=kugel((x,y,z),.01,mat('#000000'),None,(1,1,1),6);o.visible_camera=False;o.visible_shadow=False
for _n,_w in enumerate((0,.12,.35,.65,.9,1.05)):G[f'truhe_f{_n}']=lambda a=_w:(truhe(RF['e'],-a),fest_aus())
exec(compile('\n'*_t[:_i].count('\n')+_t[_i:],'dinge.py','exec'))
