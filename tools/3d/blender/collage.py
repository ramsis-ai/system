# Übersicht 2x2: python collage.py aus.png datei:Titel:Unterzeile ...
import sys
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';A=[x.split(':') for x in sys.argv[2:]];w,h,r=600,680,120;n=(len(A)+1)//2
im=Image.new('RGB',(2*w+10,n*(h+r)),'#12172e');d=ImageDraw.Draw(im)
for i,(p,t,u) in enumerate(A):
    a=Image.open(p).convert('RGB');a=a.resize((w,a.height*w//a.width));o=(a.height-h)//2;x,y=i%2*(w+10),i//2*(h+r);im.paste(a.crop((0,o,w,o+h)),(x,y))
    d.text((x+w/2,y+h+42),t,font=ImageFont.truetype(F,46),fill='#fff',anchor='mm');d.text((x+w/2,y+h+90),u,font=ImageFont.truetype(F,31),fill='#ffe39a',anchor='mm')
im.save(sys.argv[1])
