import sys;W=int(sys.argv[2]) if len(sys.argv)>2 else 600;wer=sys.argv[1]
from haar import *
import figA;from studio import *
f=figA.kopf_a() if wer=='a' else figA.kopf_b() if wer=='b' else (lambda f:(figA.kopf_b_haar(f,'c'),f)[1])(figA.koerper(C_REG,{'head':(-2,0,-8)},'#bf8f74','#955248',.03))
studio(k=1.1,akz='#5a90ff' if wer=='a' else '#9a5aff')
c=f.m.kopf['head'];szene(tuple(c+np.array((0,-.1,.14))),1.15,W,W,int(sys.argv[3]) if len(sys.argv)>3 else 24,aus=f'kopf_{wer}.png',richt=(1.2,-10,.6),persp=(100,3.6),himmel=.12,sonne=.3,sr=(-.7,-1,1.0),hc=('#2a3458','#5a5a70'),rand=.3,schein=.5)
print({k:(v[0].round(3),round(v[1],3)) for k,v in f.auge.items()})
