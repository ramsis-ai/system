# Endlosvideo aus gang_frei/: python tierfilm.py aus.mp4 <Spalten> <Kachel px> tier_art:Bilder:Name ...   (12 Bilder je Sekunde bei Ruhe, weich überblendet; Lauf 24)
import sys,subprocess,cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
aus,sp,z,*L=sys.argv[1:];sp,z=int(sp),int(z);F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',round(z*.062))
yy,xx=np.mgrid[0:z,0:z].astype('f');r=np.clip(1-np.hypot((xx-z/2)/(z*.62),(yy-z*.68)/(z*.5)),0,1)[...,None];bg=np.array([22,26,46],'f')+(np.array([78,96,146],'f')-np.array([22,26,46],'f'))*r**1.2
B=[];LEN=[]
for q in L:
    f,n,na=q.split(':');n=int(n);K=[]
    for i in range(n):
        p=np.asarray(Image.open(f'gang_frei/{f}_{i:03d}.png').convert('RGBA').resize((z,z),Image.LANCZOS)).astype('f');a=p[...,3:]/255;rand=np.minimum(np.minimum(xx,z-1-xx),np.minimum(yy,z-1-yy));a=a*np.clip(rand/(z*.07),0,1)[...,None];K.append(np.clip(bg*(1-a)+p[...,:3]*a,0,255).astype('uint8'))
    t=Image.new('L',(z,z));d=ImageDraw.Draw(t);w=d.textlength(na,font=F);d.text(((z-w)/2,z*.915),na,font=F,fill=255);m=(np.asarray(t)[...,None]/255.)
    K=[(k*(1-m)+255*m).astype('uint8') for k in K];B.append((K,'lauf' in f))
R=-(-len(B)//sp);leer=np.full((z,z,3),(12,14,28),np.uint8);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{sp*z}x{R*z}','-r','24','-i','-','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',aus],stdin=subprocess.PIPE)
def bild(b,i):
    K,lauf=b;n=len(K)
    if lauf:return K[i%n]
    q=K[(i//2)%n];return q if i%2==0 else cv2.addWeighted(q,.5,K[(i//2+1)%n],.5,0)
for i in range(288):
    c=[bild(b,i) for b in B]+[leer]*(R*sp-len(B));p.stdin.write(np.vstack([np.hstack(c[j*sp:(j+1)*sp]) for j in range(R)]).tobytes())
p.stdin.close();p.wait()
