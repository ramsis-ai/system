from PIL import Image,ImageDraw,ImageFont
Q='/home/claude/q/';P='/home/claude/tmp/tools/3d/blender/entwuerfe/proben/'
f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
C=dict(panther_ganz=(.12,.24,.88,1),ross_ganz=(.14,.26,.80,.92),adler_ganz=(.10,.02,.96,.88),dampf_ganz=(.10,.06,.92,.88),knochen_ganz=(.14,.08,.98,.92),feuer_ganz=(.11,.05,.97,.91),wolf_ganz=(.14,.20,.82,.88),tiger_ganz=(.06,.18,.88,1),eis_ganz=(.14,.08,.96,.90),wolf_kopf=(.10,.04,.98,.92),eis_kopf=(.06,.16,.72,.82),tiger_kopf=(.24,.26,.96,.98))
C.update({'20':(.12,.04,.90,.82+.0),'21':(.10,.04,.96,.90),'22':(.12,.06,.96,.90),'23':(.14,.10,.88,.84),'24':(.14,.02,.88,.76+.0),'25':(.16,.10,.76,.70+.0),'26':(.12,.06,.98,.92),'27':(.10,.02,.98,.90),'12':(.0,.12,.86,.98)})
C['20']=(.10,.05,.99,.94);C['24']=(.10,.03,.99,.92);C['25']=(.09,.10,.99,1.0)
def bild(k,s):
    im=Image.open(Q+f'i_{k}.png' if '_' in k else P+k+'.jpg').convert('RGB');m=im.size[0];return im.crop(tuple(int(v*m) for v in C[k])).resize((s,s),Image.LANCZOS)
C.update(echse_ganz=(.13,.13,1.0,1.0),n_rabe=(.10,.06,1.0,.96),n_uhrwerk=(.06,.0,1.0,.94),n_flug=(.10,.10,.90,.90),n_drohne=(.05,.02,.97,.94),n_blutross=(.0,.02,.94,.96),n_fledermaus=(.06,.02,1.0,.96),n_schneeeule=(.12,.04,.94,.96),oger_ganz=(.02,.04,.98,1.0))
C.update(n_baer=(.12,.14,.86,.88),n_krabbe=(.0,.06,.90,.96),n_skorpion=(.02,.06,.94,.98),n_yeti=(.10,.06,.94,.90),adler_ganz=(.10,.02,.98,.90))
G=[('1','Wildnis','Stufe 1 bis 3','#c99a5b','echse_ganz','Kriegsechse','21','Drachenkind'),('2','Königreich','Stufe 4 bis 6','#7fb2ff','n_baer','Panzerbär','20','Weise Eule'),('3','Maschinenzeit','Stufe 7 bis 9','#e8a24a','dampf_ganz','Dampfross','n_krabbe','Dampfkrabbe'),('4','Neonstadt','Stufe 10 bis 12','#ff5fc8','n_flug','Schwebe-Bike','n_drohne','Neon-Drohne'),('5','Schattenreich','Stufe 13 bis 15','#a46bff','panther_ganz','Schattenpanther','23','Schattenwelpe'),('6','Blutmond','Stufe 16 bis 18','#ff5a5a','n_blutross','Blutross','n_fledermaus','Fledermaus'),('7','Geisterheer','Stufe 19 bis 21','#7fe0a8','knochen_ganz','Knochendrache','24','Knochenkatze'),('8','Lava','Stufe 22 bis 24','#ff8a3a','n_skorpion','Magma-Skorpion','26','Phönixküken'),('9','Eiszeit','Stufe 25 bis 27','#8fd8ff','tiger_ganz','Säbelzahntiger','n_yeti','Baby-Yeti')]
W,Z=1080,330;KO=110;H=KO+9*(Z+16)+90+300+90+430+30;B=Image.new('RGB',(W,H),'#0c0a16');d=ImageDraw.Draw(B)
def kachel(x,y,s,k,c,t=None):
    d.rounded_rectangle((x-6,y-6,x+s+6,y+s+6),20,fill=c);M=Image.new('L',(s,s),0);ImageDraw.Draw(M).rounded_rectangle((0,0,s-1,s-1),14,fill=255)
    if k:B.paste(bild(k,s),(x,y),M)
    else:B.paste(Image.new('RGB',(s,s),'#17132a'),(x,y),M);d.text((x+s//2,y+s//2-8),'NEU',font=f(s//7),fill=c,anchor='mm')
    if k and k.startswith('n_'):d.rounded_rectangle((x+s-118,y+8,x+s-8,y+38),8,fill='#ffd166');d.text((x+s-63,y+23),'Entwurf',font=f(20),fill='#0c0a16',anchor='mm')
    if t:g=f(23);w=d.textlength(t,font=g);d.rounded_rectangle((x+s//2-w/2-12,y+s-42,x+s//2+w/2+12,y+s-8),10,fill='#0c0a16');d.text((x+s//2,y+s-25),t,font=g,fill='#fff',anchor='mm')
d.text((20,22),'Tiere je Zeitalter',font=f(42),fill='#fff');d.text((22,74),'schalten sich mit deinem Rathaus frei',font=f(23),fill='#b8b2cc')
y=KO+6
for nr,n,st,c,a,ta,b,tb in G:
    d.text((22,y+60),nr,font=f(90),fill=c);d.text((22,y+170),n,font=f(32),fill='#fff');d.text((22,y+214),st,font=f(22),fill='#b8b2cc');kachel(360,y,Z-6,a,c,ta);kachel(360+Z+26,y,Z-6,b,c,tb);y+=Z+16
d.text((20,y+14),'Besondere Tiere (Events und Bosse)',font=f(34),fill='#ffd166');y+=74
import os
L=[('eis_ganz','Eisdrache'),('feuer_ganz','Feuerdrache'),('25','Laternengeist'),('27','Boss-Figur'),('wolf_ganz','Schattenwolf'),('ross_ganz','Schattenross'),('adler_ganz','Sturmadler'),('22','Fuchs')]
for i,(k,t) in enumerate(L):kachel(24+(i%4)*264,y+(i//4)*264,240,k,'#ffd166',t)
y+=190
B=B.crop((0,0,W,y+350));B.save(Q+'Tiere-je-Zeitalter.jpg',quality=88);print(B.size)
