import sys;wer,PR,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);import time;t0=time.time()
import figA
import sets3;f=(dict(a=figA.figur_a,b=figA.figur_b,c=figA.figur_c,koenig=figA.koenig,lava=figA.lava,drache=figA.drachenritter,wild=figA.wildnis,masch=figA.maschine_,neon=figA.neon_,schatten=figA.schatten_,blut=figA.blut_,geist=figA.geist_,eis=figA.eis_).get(wer) or getattr(sets3,wer))(.03 if H<800 and 'fein' not in sys.argv else .022);print('gebaut',round(time.time()-t0),flush=True)
from figA import *
from studio import *;studio(k=1.45 if wer in 'bc' else getattr(f,'licht',1.15),akz=getattr(f,'akz',dict(koenig='#7aa0ff',lava='#ff9a5a',drache='#ffa070').get(wer,'#5a90ff' if wer=='a' else '#9a5aff')))
o=Netz().add([(-19,-19,0),(19,-19,0),(19,19,0),(-19,19,0)],[(0,1,2,3)]).ob(mat('#1a1c24',0,.9,.5,3,.3,'#5a6488',.3),0)
ziel=eval(sys.argv[4]) if len(sys.argv)>4 else (0,.1,2.35);br=float(sys.argv[5]) if len(sys.argv)>5 else 5.4;W=int(H*.8) if len(sys.argv)<6 else H
dist=br/36*85*1.0;L_=br
RI=(2.4,-10,.9);PE=(85,br*85/36);AUS=f'fig_{wer}.png'
if hasattr(f,'flamme'):[punktlicht(tuple(a*(1-q)+b*q+np.array((0,-.12,.1))),9,'#4a8cff' if wer in('a','koenig') else '#8a3cff',.12) for a,b in f.flamme for q in(.25,.75)]
np.save(f'fig_{wer}_d.npy',np.array(getattr(f,'dampf',[])));np.save(f'fig_{wer}_fl.npy',np.array(getattr(f,'flamme',[])))
szene(ziel,br,W,H,PR,aus=AUS,richt=RI,persp=PE,himmel=.10,sonne=.25,sr=(-.8,-1,1.15),hc=('#2a3458','#5a5a70'),rand=.3,schein=.5,tiefe=f'fig_{wer}.npy');print(round(time.time()-t0),'s')
import json;json.dump(dict(ziel=[float(x) for x in ziel],RI=RI,PE=PE,W=W,H=H),open(f'fig_{wer}.json','w'))
