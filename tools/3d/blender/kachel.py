# Größentest: alle Proben als kleine Kacheln wie im Inventar. python kachel.py aus.png <Kantenlänge>
import json,sys,cv2,numpy as np
d=[x for x in json.load(open('seite/bilder.json')) if x['gruppe'] not in('Szenerie',)];K=int(sys.argv[2]);S=9;Z=[]
for x in d:
    b=x['bild']
    if b.endswith('.webp'):continue
    g=cv2.imread('seite/'+b);h,w=g.shape[:2];s=min(h,w);g=g[(h-s)//2:(h+s)//2,(w-s)//2:(w+s)//2]
    # auf das Motiv zuschneiden: heller oder bunter als der Hintergrund
    m=g.max(2).astype(float);e=cv2.GaussianBlur(np.abs(cv2.Laplacian(cv2.GaussianBlur(m,(0,0),1.5),cv2.CV_64F)),(0,0),6);q=e>e.max()*.12;yy,xx=np.nonzero(q);x0,x1,y0,y1=np.percentile(xx,1),np.percentile(xx,99),np.percentile(yy,1),np.percentile(yy,99);c=max(x1-x0,y1-y0)*1.08;cx,cy=(x0+x1)/2,(y0+y1)/2;c=min(c,s);a=int(np.clip(cx-c/2,0,s-c));t=int(np.clip(cy-c/2,0,s-c));k=cv2.resize(g[t:t+int(c),a:a+int(c)],(K,K),interpolation=cv2.INTER_AREA);k=cv2.copyMakeBorder(k,3,3,3,3,cv2.BORDER_CONSTANT,value=(120,70,90));cv2.putText(k,str(x['nr']),(6,K-2),0,.45,(255,255,255),1,cv2.LINE_AA);Z.append(cv2.copyMakeBorder(k,5,5,5,5,cv2.BORDER_CONSTANT,value=(28,14,18)))
while len(Z)%S:Z.append(np.full_like(Z[0],20))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(Z[i:i+S]) for i in range(0,len(Z),S)]))
