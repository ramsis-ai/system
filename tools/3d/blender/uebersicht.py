# Übersicht der Samurai-Gebäude für den Nutzer: python uebersicht.py <Ordner mit Bildern> <Präfix> <Stufe> <Ziel.jpg> [Kachelgröße]
import sys
from PIL import Image,ImageDraw,ImageFont
ordner,pre,st,ziel=sys.argv[1:5];K=int(sys.argv[5]) if len(sys.argv)>5 else 360
N=[('rathaus','Rathaus'),('bib','Bibliothek'),('akad','Akademie'),('wunder','Wunderkammer'),('oper','Oper'),('halle','Trainingshalle'),('arena','Arena'),('dojo','Dojo'),('schatz','Schatzkammer'),('farm','Farm'),('brunnen','Brunnen'),('bank','Bank'),('radio','Radio'),('kino','Kino'),('festung','Kriegsfestung')]
try:F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',K//14)
except Exception:F=ImageFont.load_default()
B=Image.new('RGB',(5*K,3*(K+K//9)),(58,92,54));d=ImageDraw.Draw(B)
for i,(n,t) in enumerate(N):
    x,y=(i%5)*K,(i//5)*(K+K//9)
    try:im=Image.open(f'{ordner}/{pre}{n}_{st}.png').convert('RGBA').resize((K,K),Image.LANCZOS);B.paste(im,(x,y),im)
    except Exception as e:d.text((x+10,y+K//2),'fehlt',fill=(255,120,120),font=F)
    w=d.textlength(t,font=F);d.text((x+(K-w)/2,y+K-2),t,fill=(255,244,214),font=F)
B.save(ziel,quality=88);print(ziel,B.size)
