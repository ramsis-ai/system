# Der Schattenjäger reitet: python reiter.py <wolf|ross|greif|glut|frost> <Rüstung 1-5> <Proben> <Breite> [t]   Ausgabe t_reiter_<tier>_<stufe>.png
import sys;import held as H;from held import *
SITZ=dict(wolf=(.38,2.8,.68),ross=(.18,3.22,.66),greif=(.4,2.84,.64),glut=(.15,3.08,.8),frost=(.15,3.08,.8))# y, Höhe des Sattels, Größe
def reiter(tier,st):
    kw=dict(wolf=wolf,ross=ross,greif=greif,glut=glutdrache,frost=frostdrache)[tier]();y,z,s=SITZ[tier];H.held(st,ritt=True);H.held.wurzel.matrix_world=T(0,y,z-1.78*s,s=s);kw=dict(kw);kw['ziel']=(kw['ziel'][0],kw['ziel'][1],kw['ziel'][2]+dict(wolf=.75,ross=.55,greif=.0,glut=.1,frost=.1)[tier]);kw['breite']*=dict(wolf=1.12,ross=1.1,greif=1,glut=1,frost=1)[tier];return kw
if __name__=='__main__':
    import time;t0=time.time();w,st,PR,W=sys.argv[1],*map(int,sys.argv[2:5]);tr='t' in sys.argv[5:];kw=reiter(w,st);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3658',0,.8,.4,5),0);o.is_shadow_catcher=tr
    szene(W=W,H=W,proben=PR,aus=f't_reiter_{w}_{st}.png',richt=(10,-8.5,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.6,**kw);print(w,st,round(time.time()-t0),'s',flush=True)
