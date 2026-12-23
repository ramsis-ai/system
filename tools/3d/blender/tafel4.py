# Beschriftete Tafeln fürs Handy: python tafel4.py neon|schatten dorf|geb|stufen|leute
import sys
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),s)
z_,was=sys.argv[1:3];neon=z_=='neon';k_='n' if neon else 's';Q=f'{k_}hd/';NM='Neonstadt' if neon else 'Schattenreich';Z=4 if neon else 5;BG=((38,92,112),(24,62,86)) if neon else ((74,62,120),(44,36,82))
N=dict(rathaus='Rathaus',bib='Bibliothek',oper='Oper',halle='Trainingshalle',arena='Arena',dojo='Dojo',schatz='Schatzkammer',farm='Farm',brunnen='Brunnen',bank='Bank',radio='Radio',kino='Kino',festung='Kriegsfestung')
def tafel(titel,unter,L,aus,sp=2,W=1080,pf=Q):
    z=W//sp;R=-(-len(L)//sp);H=150+R*(z+20);im=Image.new('RGB',(W,H),(16,24,48));d=ImageDraw.Draw(im);d.text((36,26),titel,font=F(46),fill=(255,214,96));d.text((36,90),unter,font=F(27,0),fill=(214,226,250))
    for i,(f,n) in enumerate(L):
        x,y=i%sp*z,150+i//sp*(z+20);k=Image.new('RGB',(z-16,z+4),BG[1]);dk=ImageDraw.Draw(k);cx,cy=(z-16)//2,int(z*.72)
        for r in range(40):q=1-r/40;dk.ellipse((cx-z*.62*q,cy-z*.42*q,cx+z*.62*q,cy+z*.42*q),fill=tuple(int(b+(a-b)*(1-q)) for a,b in zip(*BG)))
        p=Image.open(pf+f+'.png').resize((z+10,z+10),Image.LANCZOS);k.paste(p,(-13,-22),p);t=F(34 if sp==2 else 24);w=dk.textlength(n,font=t);dk.rounded_rectangle((cx-w/2-18,z-58,cx+w/2+18,z-8),14,fill=(16,24,48));dk.text((cx-w/2,z-54),n,font=t,fill=(255,255,255));im.paste(k,(x+8,y+4))
    im.save(aus,quality=90)
if was=='dorf':
    im=Image.open(f'{k_}dorf_gut.png').convert('RGB');w,h=im.size;im=im.crop((int(w*.01),int(h*.08),int(w*.99),int(h*.9)));o=Image.new('RGB',(im.width,im.height+110),(16,24,48));o.paste(im,(0,110));ImageDraw.Draw(o).text((36,28),NM+': das ganze Dorf, voll ausgebaut',font=F(48),fill=(255,214,96));o.save(f'{NM}_0_Dorf.jpg',quality=90)
if was=='geb':
    for i,g in enumerate((('rathaus','festung','dojo','schatz'),('bib','oper','halle','arena'),('farm','brunnen','bank','radio','kino'))):tafel(f'{NM} {i+1} von 3',f'Zeitalter {Z}, höchste Ausbaustufe',[(g_+'_5',N[g_]) for g_ in g],f'{NM}_{i+1}_Gebaeude.jpg')
if was=='stufen':tafel('So wächst das Rathaus',f'5 Stufen: {NM}',[(f'rathaus_{s}',f'Stufe {s}') for s in(1,2,3,4,5)],f'{NM}_4_Stufen.jpg')
if was=='leute':tafel(f'Bewohner: {NM}','laufen im Dorf herum und jubeln beim Ausbau',[(f'{k_}leute_{i}',n) for i,n in enumerate(('Technikerin','Kurierin','Musiker','Android') if neon else ('Schattenmagierin','Schattenkrieger','Mondgärtner','Geist'))],f'{NM}_5_Bewohner.jpg',pf='')
