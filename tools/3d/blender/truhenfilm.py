# Entwurf der neuen Öffnen-Animation als GIF (28.12.2026): python3 truhenfilm.py  -> /home/claude/zeig/Lootbox-Animation-Entwurf.gif und ein Streifen mit vier Standbildern
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=440,560;F=[Image.open(f'dinge/truhe_f{i}.png').convert('RGBA') for i in range(6)];CY=150 # Truhe sitzt bei y=CY
fb=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17);fk=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",13)
yy,xx=np.mgrid[0:H,0:W].astype('f')
def grund():
    g=np.zeros((H,W,3),'f');t=(yy/H)[...,None];g[:]=np.array([6,10,22])*(1-t)+np.array([10,24,48])*t;return g
def schein(g,cx,cy,r,c,a):
    d=np.clip(1-np.hypot(xx-cx,(yy-cy)*1.25)/r,0,1)[...,None]**2*a;return g+(np.array(c,'f')-g)*d
def bild(truhe,dy=0,rot=0,sq=1,halo=0,blitz=0,karten=0,wahl=0):
    g=grund();g=schein(g,W/2,CY+300,330,(70,120,220),.25)
    if halo:g=schein(g,W/2,CY+250,150+140*halo,(176,106,255),.75*halo)
    im=Image.fromarray(g.clip(0,255).astype('uint8')).convert('RGBA');t=truhe
    if rot:t=t.rotate(rot,resample=Image.BICUBIC,center=(220,330))
    if sq!=1:t=t.resize((440,int(440*sq)),Image.LANCZOS)
    im.alpha_composite(t,(0,int(CY+dy+440*(1-sq)))) if CY+dy+440*(1-sq)>-440 else 0
    if karten:
        d=ImageDraw.Draw(im,'RGBA')
        for i,(c,titel,unter) in enumerate((((74,168,255),"Essenz ×120","selten"),((176,106,255),"Besucher: Händler","episch"),((196,208,224),"Sammelkarte","gewöhnlich"))):
            e=min(1,karten*1.25-i*.12);e=max(0,e);e=1-(1-e)**3
            if e<=0:continue
            x=W/2+(i-1)*145*e;y=CY+250-(250-88)*e;w=58+78*e;h=84+90*e;gr=wahl and i==1
            if gr:d.rounded_rectangle((x-w/2-6,y-h/2-6,x+w/2+6,y+h/2+6),14,fill=(*c,90))
            d.rounded_rectangle((x-w/2,y-h/2,x+w/2,y+h/2),10,fill=(10,20,40,245),outline=(*c,255),width=3)
            if e>.85:
                d.ellipse((x-22,y-46,x+22,y-2),outline=(*c,255),width=3);d.polygon([(x,y-40),(x+9,y-24),(x,y-8),(x-9,y-24)],fill=(*c,255))
                d.text((x,y+24),titel,font=fk,fill=(235,242,255,255),anchor="mm");d.text((x,y+46),unter,font=fk,fill=(*c,255),anchor="mm")
    if blitz:im.alpha_composite(Image.new('RGBA',(W,H),(255,246,220,int(255*blitz))))
    return im.convert('RGB')
B=[];D=[]
def add(im,ms=70):B.append(im);D.append(ms)
for k in range(6):t=k/5;add(bild(F[0],dy=-420*(1-t)**2*(1 if k<5 else 0),sq=.9 if k==5 else 1),60)   # 1 landen
add(bild(F[0]),260)
for k in range(12):add(bild(F[0],rot=(2.6 if k%2 else -2.6)*(k/11+.3),halo=k/11),55)                # 2 rütteln, Licht wächst
for i,(n,bl) in enumerate(((1,0),(2,.15),(3,.75),(4,.35),(5,.1))):add(bild(F[n],halo=1,blitz=bl),70)   # 3 Deckel springt auf
for k in range(14):add(bild(F[5],halo=1-.5*k/13,karten=(k+1)/14),60)                                  # 4 Karten steigen
add(bild(F[5],halo=.5,karten=1),700)
for k in range(3):add(bild(F[5],halo=.5,karten=1,wahl=1),160);add(bild(F[5],halo=.5,karten=1),120)   # 5 Wahl
add(bild(F[5],halo=.5,karten=1,wahl=1),1800)
P=[b.quantize(colors=200,method=Image.MEDIANCUT,dither=Image.FLOYDSTEINBERG) for b in B]
P[0].save('/home/claude/zeig/Lootbox-Animation-Entwurf.gif',save_all=True,append_images=P[1:],duration=D,loop=0,disposal=1)
S=Image.new('RGB',(W*4,H));[S.paste(B[i],(j*W,0)) for j,i in enumerate((6,17,21,len(B)-1))];S.save('truhenfilm_streifen.jpg',quality=86);print(len(B),'Bilder',sum(D)/1000,'s')
