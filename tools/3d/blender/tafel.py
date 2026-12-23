# Beschriftete Tafeln fürs Handy: python tafel.py
from PIL import Image,ImageDraw,ImageFont
import glob,random
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
wi=Image.open('buehne_koenig.png').convert('RGB');gr=wi.crop((330,640,400,720)).resize((8,8)).resize((1,1)).getpixel((0,0))
def tafel(titel,unter,L,aus,sp=2,W=1080):
    z=W//sp;R=-(-len(L)//sp);H=150+R*(z+20);im=Image.new('RGB',(W,H),(16,24,48));d=ImageDraw.Draw(im);d.text((36,26),titel,font=F(46),fill=(255,214,96));d.text((36,90),unter,font=F(27,0),fill=(214,226,250))
    for i,(f,n) in enumerate(L):
        x,y=i%sp*z,150+i//sp*(z+20);k=Image.new('RGB',(z-16,z+4),(78,140,58));dk=ImageDraw.Draw(k);cx,cy=(z-16)//2,int(z*.72)
        for r in range(40):q=1-r/40;dk.ellipse((cx-z*.62*q,cy-z*.42*q,cx+z*.62*q,cy+z*.42*q),fill=(int(78+34*(1-q)),int(140+38*(1-q)),int(58+22*(1-q))))
        p=Image.open(f'khd/{f}.png').resize((z+10,z+10),Image.LANCZOS);k.paste(p,(-13,-22),p);t=F(34 if sp==2 else 24);w=dk.textlength(n,font=t);dk.rounded_rectangle((cx-w/2-18,z-58,cx+w/2+18,z-8),14,fill=(16,24,48));dk.text((cx-w/2,z-54),n,font=t,fill=(255,255,255));im.paste(k,(x+8,y+4))
    im.save(aus,quality=90)
N=dict(rathaus='Rathaus',bib='Bibliothek',oper='Oper',halle='Trainingshalle',arena='Arena',dojo='Dojo',schatz='Schatzkammer',farm='Farm',brunnen='Brunnen',bank='Bank',radio='Radio',kino='Kino',festung='Kriegsfestung')
U='Zeitalter 2, höchste Ausbaustufe'
G=list(N);tafel('Königreich 1 von 3',U,[(g+'_5',N[g]) for g in('rathaus','festung','dojo','schatz')],'kt1.jpg');tafel('Königreich 2 von 3',U,[(g+'_5',N[g]) for g in('bib','oper','halle','arena')],'kt2.jpg');tafel('Königreich 3 von 3',U,[(g+'_5',N[g]) for g in('farm','brunnen','bank','radio','kino')],'kt3.jpg')
tafel('So wächst das Rathaus','5 Stufen im Königreich',[(f'rathaus_{s}',f'Stufe {s}') for s in(1,2,3,4,5)],'kt4.jpg')
im=Image.open('kdorf_gut.png').convert('RGB');w,h=im.size;im=im.crop((int(w*.03),int(h*.08),int(w*.97),int(h*.88)));o=Image.new('RGB',(im.width,im.height+110),(16,24,48));o.paste(im,(0,110));d=ImageDraw.Draw(o);d.text((36,28),'Königreich: das ganze Dorf, voll ausgebaut',font=F(48),fill=(255,214,96));o.save('kt0.jpg',quality=90)
