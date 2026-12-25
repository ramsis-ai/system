# Endlosschleife: Glutdrache speit echtes Feuer. python glutfilm.py <Breite> <h> <Bilder>
import sys,cv2,time,subprocess;W,h,B=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]);from feuer import *
ZIEL=(.1,-.35,2.9);BR=11.2;RI=(10,-8.5,4.2);UE=14
g=cv2.resize(cv2.imread('gp_grund.png'),(W,W),interpolation=cv2.INTER_AREA);T=cv2.resize(np.load('gp_tiefe.npy'),(W,W),interpolation=cv2.INTER_NEAREST)
f=Feuer((-1.9,-8.6,1.0),(1.9,-2.75,6.6),h,auftrieb=6.5,wirbel=10,kuehl2=.55,kuehl1=.36,rauch=.55,unruhe=24,druck=10)
q=lambda t:[(0,-3.1,3.84,.21,1.0*np.sin(t*9),-9,-1.5+.8*np.sin(t*13),1,2),(.05,-3.25,3.8,.17,2.2+np.sin(t*17),-8,-2.2,.95,2),(-.05,-3.25,3.8,.17,-2.2+np.sin(t*15),-8,-.6,.95,2)]
kam=kamera(ZIEL,RI);px=BR/W;f.lauf(q,85,funken=.5,it=13,dt=.011);L_=[]
for i in range(B+UE):
    f.lauf(q,3,funken=.5,it=12,dt=.011);o=f.bild(kam,W,W,px,T,dichte=10,rdichte=2.2);L_.append(mischen(g,o,f.funkenbild(kam,W,W,px,T))[...,:3])
    if i==0:cv2.imwrite('gfilm0.png',L_[0])
for i in range(UE):w=(i+1)/(UE+1);L_[i]=cv2.addWeighted(L_[i],w,L_[B+i],1-w,0)
p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{W} -r 30 -i - -vf loop=2:{B} -c:v libx264 -pix_fmt yuv420p -crf 17 Feuerprobe_Glutdrache.mp4'.split(),stdin=subprocess.PIPE);[p.stdin.write(b[...,::-1].tobytes()) for b in L_[:B]];p.stdin.close();p.wait();print('fertig')
