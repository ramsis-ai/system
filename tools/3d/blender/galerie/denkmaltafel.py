from PIL import Image,ImageDraw,ImageFont
f=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s);D='/home/claude/w/st/'
R=[('Gesundheit: Berg','gipfel','#8fd8a0'),('Vermögen: Goldbaum','baum','#ffd166'),('Auftreten A: Mikrofon (alter Entwurf)','stimme','#b8b2cc'),('Auftreten B: Redner mit Publikum (neu)','redner','#7fb2ff')]
W,Z,ZH=1080,258,286;B=Image.new('RGB',(W,96+4*(ZH+122)),'#0c0a16');d=ImageDraw.Draw(B);d.text((20,20),'Denkmäler für deine Jahresziele',font=f(38),fill='#fff');y=88
for t,k,c in R:
    d.text((20,y+8),t,font=f(28),fill=c);y+=52
    for i,n in enumerate((1,4,8,12)):
        im=Image.open(D+f'd_{k}_{n}.png').convert('RGBA');w,h=im.size;im=im.crop((int(w*.18),int(h*.19),int(w*.82),int(h*.90))).resize((Z,ZH),Image.LANCZOS)
        x=12+i*(Z+8);T=Image.new('RGB',(Z,ZH),'#2c3f34');M=Image.new('L',(Z,ZH),0);ImageDraw.Draw(M).rounded_rectangle((0,0,Z-1,ZH-1),14,fill=255);T.paste(im,(0,0),im);B.paste(T,(x,y),M);d.text((x+Z//2,y+ZH+16),f'{n} Etappe'+('n' if n>1 else ''),font=f(20),fill='#b8b2cc',anchor='mm')
    y+=ZH+44
B=B.crop((0,0,W,y));B.save('/home/claude/q/Denkmaeler.jpg',quality=89);print(B.size)
