# Beschriftete Tafeln Geisterheer fürs Handy. python tafel7.py <ordner> <aus.jpg> "Titel" "Unterzeile" bild:Text ... [-s Spalten]
import sys
from PIL import Image,ImageDraw,ImageFont
a=sys.argv[1:];sp=2
ABZ=''
if '-a' in a:i=a.index('-a');ABZ=a[i+1];del a[i:i+2]
if '-s' in a:i=a.index('-s');sp=int(a[i+1]);del a[i:i+2]
pf,aus,titel,unter,*L=a;F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
W=1080 if sp<3 else 1500;z=W//sp;R=-(-len(L)//sp);H=150+R*(z+20);im=Image.new('RGB',(W,H),(12,24,24));d=ImageDraw.Draw(im);d.text((36,26),titel,font=F(46),fill=(140,255,198));d.text((36,90),unter,font=F(26,0),fill=(214,236,228));BG=((74,104,98),(30,48,48))
for i,q in enumerate(L):
    f,n=q.split(':');n=n.replace('-',' ');x,y=i%sp*z,150+i//sp*(z+20);k=Image.new('RGB',(z-16,z+4),BG[1]);dk=ImageDraw.Draw(k);cx,cy=(z-16)//2,int(z*.72)
    for r in range(60):t=1-r/60;dk.ellipse((cx-z*.66*t,cy-z*.46*t,cx+z*.66*t,cy+z*.46*t),fill=tuple(int(v+(u-v)*(1-t)) for u,v in zip(*BG)))
    p=Image.open(pf+'/'+f+'.png').convert('RGBA').resize((z+10,z+10),Image.LANCZOS);k.paste(p,(-13,-4),p);t=F(34 if sp==2 else 30);w=dk.textlength(n,font=t);dk.rounded_rectangle((cx-w/2-18,z-58,cx+w/2+18,z-8),14,fill=(12,24,24));dk.text((cx-w/2,z-54),n,font=t,fill=(255,255,255));im.paste(k,(x+8,y+4))

if ABZ:# Abzeichen-Leiste unten
    b=Image.open(ABZ).convert('RGB');b=b.resize((W,int(b.height*W/b.width)),Image.LANCZOS);o=Image.new('RGB',(W,H+b.height+60),(12,24,24));o.paste(im,(0,0));ImageDraw.Draw(o).text((36,H+8),'Abzeichen: das neue ganz rechts',font=F(30),fill=(140,255,198));o.paste(b,(0,H+56));im=o
im.save(aus,quality=91)
