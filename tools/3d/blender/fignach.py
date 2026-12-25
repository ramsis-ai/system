# Nachbearbeitung der Figurenprobe: Hintergrund, Schattenflammen an den Klingen, Tusche
import sys,json,cv2;from feuer import *;from studio import tusche
wer=sys.argv[1];h=float(sys.argv[2]) if len(sys.argv)>2 else .03;j=json.load(open(f'fig_{wer}.json'));W,H=j['W'],j['H'];T=np.load(f'fig_{wer}.npy');Q=np.load(f'fig_{wer}_fl.npy')
if wer=='b':
    import shutil;shutil.copy('fig_b.png','fig_b_t.png');tusche('fig_b_t.png','fig_b.npy',(22,8,16),1,5);g=cv2.imread('fig_b_t.png')
else:g=cv2.imread(f'fig_{wer}.png')
kam,px=kamera_p(j['ziel'],j['RI'],j['PE'][0],j['PE'][1],W,H);x=g.astype(np.float32)/255;yy,xx=np.mgrid[0:H,0:W]
r=np.hypot((xx-W*.5)/(W*.62),(yy-H*.44)/(H*.55));gr=np.clip(1-r,0,1)[...,None]**1.4*np.array(dict(a=(.36,.19,.10),masch=(.10,.21,.33),neon=(.34,.12,.32),schatten=(.40,.12,.22),blut=(.12,.06,.36),geist=(.22,.28,.08),eis=(.46,.32,.16),wild=(.11,.25,.24),koenig=(.42,.24,.12),lava=(.07,.15,.40),drache=(.12,.12,.38),samurai=(.15,.11,.38),pirat=(.32,.27,.09),aegypten=(.09,.22,.40)).get(wer,(.42,.14,.24)),np.float32);A=np.clip((np.where(T>900,T*0+99,T)-(j['PE'][1]+2.2))/7,0,1)[...,None];A=np.where(T[...,None]>900,1,A).astype(np.float32);A=cv2.GaussianBlur(A,(0,0),.8)[...,None];x=1-(1-x)*(1-gr*A);g=np.clip(x*255,0,255).astype(np.uint8)
F=np.zeros((H,W,4),np.float32);fu=np.zeros((H,W,3),np.float32);ta=EIS if wer in('a','koenig') else SEELE if wer=='geist' else VIOLETT
for a,b in Q:
    lo=np.minimum(a,b)-.55;hi=np.maximum(a,b)+np.array((.55,.55,1.25));f=Feuer(lo,hi,h,auftrieb=5.5,wirbel=9,kuehl2=.9,kuehl1=1.5,rauch=.5,rauchweg=.9,unruhe=16,druck=1)
    n=9;f.lauf(lambda t:[(*(a*(1-u)+b*u),.07+.02*np.sin(t*11+i*2),.25*np.sin(t*7+i),.25*np.cos(t*6+i*1.7),.9,.8+.2*np.sin(t*9+i*3),2) for i,u in enumerate(np.linspace(0,1,n))],70,funken=.35,it=12,dt=.016,leben=.8,fall=-1.0)
    o=f.bild(kam,W,H,px,T,farbe=ta,dichte=5.5,rdichte=2.0,rfarbe=(.03,.02,.05) if wer in('b','c','schatten') else (.03,.04,.06));F=np.dstack([F[...,:3]*(1-o[...,3:])+o[...,:3],1-(1-F[...,3:])*(1-o[...,3:])]);fu+=f.funkenbild(kam,W,H,px,T,farbe=(1.4,.5,3.2) if wer in('b','c','schatten') else (.5,3.0,1.6) if wer=='geist' else (.6,1.6,3.2))
cv2.imwrite(f'fig_{wer}_fertig.png',mischen(g,F,fu,.6)[...,:3])

import os
if os.path.exists(f'fig_{wer}_d.npy') and len(np.load(f'fig_{wer}_d.npy')):# Dampf aus den Schloten
    import shutil,tierkit;D=np.load(f'fig_{wer}_d.npy');aus=f'fig_{wer}_fertig.png';shutil.copy(f'fig_{wer}.npy',aus+'.npy');lo,hi=D[:,:3].min(0)-np.array((1.1,.9,.15)),D[:,:3].max(0)+np.array((1.1,1.3,2.2));tierkit.geisternebel(aus,j['ziel'],j['PE'][1]*36/j['PE'][0],j['RI'],j['PE'][0],[tuple(x) for x in D],FEUER,h=.028,n=74,dichte=2.5,st=.8,box=(tuple(lo),tuple(hi)),funken=.15,auf=2.2,rfarbe=(.40,.39,.40),rauch=6.0,rd=1.5)
