# Setzt die Bilder aus gang/ zu einem Endlosvideo zusammen. python gangfilm.py aus.mp4
import sys,subprocess,cv2,numpy as np
L=lambda t,a,n:[cv2.imread(f'gang/{t}_{a}_{i:03d}.png')[...,:3] for i in range(n)]
B={(t,a):L(t,a,n) for t in('wolf','ross') for a,n in(('lauf',16),('stand',36))};s=B['wolf','lauf'][0].shape[0];H=56
def schrift(im,t,x):
    from PIL import Image,ImageDraw,ImageFont
    p=Image.fromarray(im);d=ImageDraw.Draw(p);d.text((x,12),t,font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26),fill=(110,210,255));return np.array(p)
kopf=np.full((H,2*s,3),(48,24,16),np.uint8);k1=schrift(schrift(kopf,'Riesenwolf',24),'Schattenross',s+24)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{2*s}x{2*s+H}','-r','24','-i','-','-c:v','libx264','-crf','19','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
def ruhe(b,i):# 12 Bilder je Sekunde, dazwischen weich übergeblendet
    q=b[(i//2)%36];return q if i%2==0 else cv2.addWeighted(q,.5,b[(i//2+1)%36],.5,0)
for i in range(288):p.stdin.write(np.vstack([k1,np.hstack([B[t,'lauf'][i%16] for t in('wolf','ross')]),np.hstack([ruhe(B[t,'stand'],i) for t in('wolf','ross')])]).tobytes())
p.stdin.close();p.wait()
