# Beschriftung: python text.py ein.png aus.png "Titel" ["Unterzeile"]
import sys
from PIL import Image,ImageDraw,ImageFont
i,o,t=sys.argv[1:4];u=sys.argv[4] if len(sys.argv)>4 else '';a=Image.open(i).convert('RGB');W,H=a.size;R=int(W*(.15 if u else .11));im=Image.new('RGB',(W,H+R),'#12172e');im.paste(a,(0,0));H+=R;d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
f=ImageFont.truetype(F,int(W*.062));g=ImageFont.truetype(F,int(W*.034))
d.text((W/2,H-W*(.1 if u else .055)),t,font=f,fill='#fff',stroke_width=int(W*.009),stroke_fill='#12172e',anchor='mm')
if u:d.text((W/2,H-W*.037),u,font=g,fill='#ffe39a',stroke_width=int(W*.006),stroke_fill='#12172e',anchor='mm')
im.save(o)
