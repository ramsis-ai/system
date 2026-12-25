# Tafel der 13 Ägypten-Gebäude: python tafelae.py aus.jpg [Kachelbreite]
import sys,os
from PIL import Image,ImageDraw,ImageFont
aus=sys.argv[1];K=int(sys.argv[2]) if len(sys.argv)>2 else 480
N=[('rathaus','Rathaus'),('dojo','Dojo'),('festung','Kriegsfestung'),('schatz','Schatzkammer'),('bib','Bibliothek'),('oper','Oper'),('halle','Trainingshalle'),('arena','Arena'),('brunnen','Brunnen'),('bank','Bank'),('farm','Farm'),('radio','Radio'),('kino','Kino')]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(K*.062));RE=[3,3,3,4];B=4*K;H=int(K*1.10);T=Image.new('RGB',(B,H*len(RE)),(233,196,128));d=ImageDraw.Draw(T)
for y in range(T.height):t=y/T.height;d.line([(0,y),(B,y)],fill=(int(242-26*t),int(212-40*t),int(152-50*t)))
i=0
for r,n in enumerate(RE):
    b=B//n
    for k in range(n):
        w,t=N[i];i+=1;q=f'aehd/{w}_5.png'
        if not os.path.exists(q):print('nur Vorschau:',w);q=f'ae_{w}_5.png'
        im=Image.open(q).convert('RGBA');im=im.crop(im.getbbox());s=min(K*1.12/im.width,K*.98/im.height);im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS);x=b*k+b//2;T.paste(im,(x-im.width//2,H*r+int(H*.90)-im.height),im);d.text((x,H*r+int(H*.955)),t,font=f,fill=(74,38,12),anchor='mm')
T.save(aus,quality=90);print(T.size)
