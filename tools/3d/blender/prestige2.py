# Tafel: Steigerung nach Sternen (Schein, Rand, Kreis) mal Farben (Bronze bis Legende)
import sys;from prestige import *
W=1080;z=340;im,d=kopf(W,190+5*(z+62),'Prestige: 3 Sterne je Farbe',['1 Stern: Schein · 2 Sterne: Rand · 3 Sterne: Kreis','Danach nächste Farbe, die alte bleibt, bis sie ersetzt ist'])
for i,(n,_,_) in enumerate(ST):
    for k in range(3):
        A=['aura']+(['kante'] if k>0 or i>0 else [])+(['ring'] if k>1 or i>0 else [])+['stern'];fb=dict(aura=i,kante=i if k>0 else i-1,ring=i if k>1 else i-1,stern=i)
        b=bild(R+'koenig/hd/bib_5.webp',z,i,A,G1,k+1,fb);im.paste(b,(12+k*(z+13),180+i*(z+62)))
    d.text((24,180+i*(z+62)+z+8),f'{i+1}. {n}',font=F(32),fill='white')
im.save('Prestige_4_Steigerung.jpg',quality=90);im.resize((720,int(im.height*2/3))).save('sicht/p4.png')
W=1080;im,d=kopf(W,140+2*830,'Reittiere: erster Entwurf',['Riesenwolf und Schattenross, neu in 3D modelliert'])
for i,(t,n) in enumerate((('wolf','Riesenwolf'),('ross','Schattenross'))):
    a=Image.open(f't_{t}.png').resize((1080,1080),Image.LANCZOS);k=Image.fromarray(np.clip(grund(1080,(74,92,150),(30,38,70)),0,255).astype('uint8'));k.paste(a,(0,0),a);k=k.crop((20,170,1060,980));im.paste(k,(20,140+i*830));l=d.textlength(n,font=F(38));d.rounded_rectangle((540-l/2-24,140+i*830+735,540+l/2+24,140+i*830+795),16,fill=(16,24,48));d.text((540-l/2,140+i*830+741),n,font=F(38),fill='white')
im.save('Reittiere_1.jpg',quality=92);im.resize((720,int(im.height*2/3))).save('sicht/r1.png')
