# Entwurf Meistersterne: Farbstufen über fertige Gebäudebilder gelegt (so könnte es die App auch machen, ohne neue 3D-Bilder)
import cairocffi as ca,numpy as np,cv2,math,random
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
R='/home/claude/system/img/'
ST=[('Bronze',(214,128,70),(255,196,140)),('Silber',(176,192,214),(255,255,255)),('Gold',(255,184,32),(255,240,170)),('Diamant',(60,214,255),(220,252,255)),('Legende',(255,60,90),(255,220,120))]
def lade(p,z):
    a=np.array(Image.open(p).convert('RGBA').resize((z,z),Image.LANCZOS));return a
def grund(z,c1,c2):
    yy,xx=np.mgrid[0:z,0:z].astype('f');d=np.clip(np.hypot((xx/z-.5)/.62,(yy/z-.72)/.42),0,1)[...,None];return (np.array(c1)*(1-d)+np.array(c2)*d).astype('f')
def leg(bg,rgb,al):return bg*(1-al[...,None])+np.array(rgb,'f')*al[...,None] if np.ndim(rgb)==1 else bg*(1-al[...,None])+rgb*al[...,None]
def schirm(bg,rgb,al):return 255-(255-bg)*(1-np.array(rgb,'f')/255*np.clip(al,0,1)[...,None])
def cai(z,f):
    s=ca.ImageSurface(ca.FORMAT_A8,z,z);c=ca.Context(s);f(c);s.flush();st=s.get_stride();return np.frombuffer(s.get_data(),np.uint8).reshape(z,st)[:,:z].astype('f')/255
def ell(c,z,r,vorn=None):
    c.save();c.translate(z*.5,z*.719);c.scale(r*z,r*z*.633)
    a=(0,2*math.pi) if vorn is None else (0,math.pi) if vorn else (math.pi,2*math.pi);c.new_sub_path();c.arc(0,0,1,*a);c.restore()
def regen(z):# Regenbogenverlauf für die Legende
    x=np.linspace(0,1,z);k=np.array([(255,70,90),(255,170,40),(255,240,90),(70,240,160),(70,180,255),(200,90,255),(255,70,90)],'f');i=x*6;j=np.minimum(i.astype(int),5);t=(i-j)[:,None];r=k[j]*(1-t)+k[j+1]*t;return np.broadcast_to(r[None],(z,z,3)).astype('f')
def stern(c,x,y,r):
    for i in range(10):q=r if i%2==0 else r*.46;a=-math.pi/2+i*math.pi/5;(c.move_to if i==0 else c.line_to)(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path()
def bild(p,z,s,art,gr,n=3,farben=None):# farben: je Teil (aura, kante, ring) eine eigene Farbstufe
    a=lade(p,z);al=a[...,3].astype('f')/255;b=grund(z,*gr);T=ST[s] if s is not None else None
    fest=(al>.75).astype('f')
    def fa(t):i=(farben or {}).get(t,s);return (regen(z) if i==4 else np.broadcast_to(np.array(ST[i][1],'f'),(z,z,3))),ST[i][2]
    if T:
        if 'ring' in art:
            fb,h=fa('ring');hin=cai(z,lambda c:(ell(c,z,.405,False),c.set_line_width(z*.02),c.stroke()));hh=cai(z,lambda c:(ell(c,z,.405,False),c.set_line_width(z*.006),c.stroke()));glow=cv2.GaussianBlur(cai(z,lambda c:(ell(c,z,.40),c.set_line_width(z*.06),c.stroke())),(0,0),z*.018)
            fl=cv2.GaussianBlur(cai(z,lambda c:(ell(c,z,.42),c.fill())),(0,0),z*.02);b=255-(255-b)*(1-fb/255*(fl*.4)[...,None]);b=255-(255-b)*(1-fb/255*np.clip(glow*.9,0,1)[...,None]);b=b*(1-hin[...,None])+fb*hin[...,None];b=b*(1-.8*hh[...,None])+np.array(h,'f')*.8*hh[...,None]
        if 'aura' in art:
            fb,h=fa('aura')
            k=cv2.dilate(fest,np.ones((5,5),np.uint8));g=cv2.GaussianBlur(k,(0,0),z*.03)*1.25+cv2.GaussianBlur(k,(0,0),z*.008)*.8;b=255-(255-b)*(1-fb/255*np.clip(g,0,1)[...,None])
    b=b*(1-al[...,None])+a[...,:3].astype('f')*al[...,None]
    if T:
        if 'kante' in art:
            fb,h=fa('kante')
            ka=np.clip(cv2.dilate(fest,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))-fest,0,1);ka=cv2.GaussianBlur(ka,(0,0),.8);b=b*(1-ka[...,None])+fb*ka[...,None]
        if 'ring' in art:
            fb,h=fa('ring');vo=cai(z,lambda c:(ell(c,z,.405,True),c.set_line_width(z*.02),c.stroke()));hl=cai(z,lambda c:(ell(c,z,.405,True),c.set_line_width(z*.006),c.stroke()));b=b*(1-vo[...,None])+fb*vo[...,None];b=b*(1-.8*hl[...,None])+np.array(h,'f')*.8*hl[...,None]
            rnd=random.Random(3);fu=cai(z,lambda c:[(c.arc(z*(.5+.4*math.cos(w)),z*(.719+.25*math.sin(w))-rnd.uniform(0,.3)*z,rnd.uniform(.003,.008)*z,0,7),c.fill()) for w in [rnd.uniform(-.3,3.4) for _ in range(10+5*s)]]);b=255-(255-b)*(1-np.array(h,'f')/255*np.clip(fu+cv2.GaussianBlur(fu,(0,0),z*.012)*3,0,1)[...,None])
        if 'stern' in art:
            fb,h=fa('stern')
            x0=z*.5-(n-1)*z*.05;Y=z*.045+z*.02;um=cai(z,lambda c:[(stern(c,x0+i*z*.1,Y,z*.062),c.fill()) for i in range(n)]);sn=cai(z,lambda c:[(stern(c,x0+i*z*.1,Y,z*.045),c.fill()) for i in range(n)]);b=b*(1-um[...,None])+np.array((18,20,40),'f')*um[...,None];ve=np.linspace(1.15,.8,z)[:,None,None];b=b*(1-sn[...,None])+np.clip((fb*.65+np.array(h,'f')*.35),0,255)*sn[...,None]
    return Image.fromarray(np.clip(b,0,255).astype('uint8'))
def kopf(W,H,t,u):im=Image.new('RGB',(W,H),(16,24,48));d=ImageDraw.Draw(im);d.text((36,26),t,font=F(46),fill=(255,214,96));[d.text((36,90+34*i),x,font=F(27,0),fill=(214,226,250)) for i,x in enumerate(u)];return im,d
def feld(im,d,k,x,y,n,q=30):im.paste(k,(x,y));w=d.textlength(n,font=F(q));cx=x+k.width/2;yy=y+k.height+8;d.text((cx-w/2,yy),n,font=F(q),fill='white')
G1=((112,178,80),(78,140,58));G2=((38,92,112),(24,62,86))
if __name__=='__main__':
    B=R+'koenig/hd/bib_5.webp';W=1080
    # Tafel 1: drei Arten
    im,d=kopf(W,1330,'Prestige: Wo sitzt die Farbe?',['Beispiel: Bibliothek am Limit mit 3 Goldsternen']);z=516
    for i,(art,n) in enumerate(((None,'Heute, ohne Prestige'),(('ring','stern'),'A: Ring am Boden'),(('aura','stern'),'B: Leuchten rundum'),(('kante','stern'),'C: Farbiger Rand'))):feld(im,d,bild(B,z,2 if art else None,art or(),G1),16+i%2*(z+16),150+i//2*(z+66),n)
    im.save('Prestige_1_Arten.jpg',quality=90)
    # Tafel 2: Farbleiter
    im,d=kopf(W,1945,'Prestige: die Farbleiter',['Variante A am Rathaus, je Farbe 5 Sterne,','danach kommt die nächste Farbe'])
    for i,(n,_,_) in enumerate(ST):feld(im,d,bild(R+'koenig/hd/rathaus_5.webp',z,i,('ring','stern'),G1,[2,3,4,5,5][i]),16+i%2*(z+16),180+i//2*(z+66),f'{i+1}. {n}')
    im.save('Prestige_2_Farben.jpg',quality=90)
    # Tafel 3: in jedem Zeitalter lesbar
    L=[(R+'wild/hd/halle_4.webp','Wildnis',G1,0),(R+'maschine/hd/halle_5.webp','Maschinenzeit',G1,2),('nhd/halle_5.png','Neonstadt',G2,2),('v_blut/s_rathaus_t.png','Schattenreich',((66,58,62),(40,34,38)),2)]
    import os
    if os.path.exists(L[3][0]):
        im,d=kopf(W,1330,'Prestige in allen Zeitaltern',['Der Ring bleibt auch neben Neon gut zu erkennen'])
        for i,(p,n,g,s) in enumerate(L):feld(im,d,bild(p,z,s,('ring','stern'),g),16+i%2*(z+16),150+i//2*(z+66),n)
        im.save('Prestige_3_Zeitalter.jpg',quality=90)
