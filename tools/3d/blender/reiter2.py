# Der Schattenjäger (zweite Fassung) reitet die neuen Tiere: python reiter2.py <knochen|tiger|spinne|wolf|ross> <Rüstung 1-5> <Proben> <Breite> [t]   Ausgabe t_reiter2_<tier>_<stufe>.png
import sys;import held2 as H;from held2 import *;import tiere4
SITZ=dict(knochen=(.12,3.32,.72),tiger=(.38,2.68,.66),spinne=(-.12,2.62,.74),wolf=(.38,2.8,.68),ross=(.18,3.22,.66))
def reiter(tier,st):kw=getattr(tiere4,tier)();y,z,s=SITZ[tier];H.held2(st,ritt=True);H.held2.wurzel.matrix_world=T(0,y,z-1.78*s,s=s);kw=dict(kw);u=dict(knochen=.1,tiger=.6,spinne=.35,wolf=.75,ross=.55)[tier];kw['ziel']=(kw['ziel'][0],kw['ziel'][1],kw['ziel'][2]+u);kw['breite']*=dict(knochen=1,tiger=1.08,spinne=1,wolf=1.12,ross=1.1)[tier];return kw
if __name__=='__main__':
    import time;t0=time.time();w,st,PR,W=sys.argv[1],*map(int,sys.argv[2:5]);tr='t' in sys.argv[5:];kw=reiter(w,st);o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(erde if tr else mat('#2a3658',0,.8,.4,5),0);o.is_shadow_catcher=tr
    szene(W=W,H=W,proben=PR,aus=f't_reiter2_{w}_{st}.png',richt=(10,-8.5,4.2),trans=tr,sonne=3.6,himmel=.6,hc=('#8fa8e8','#ffe8d0'),rand=3.2,sr=(.35,-1,1.0),schein=.6,**kw);print(w,st,round(time.time()-t0),'s',flush=True)
