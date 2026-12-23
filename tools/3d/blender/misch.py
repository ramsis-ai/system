# Gemischtes Dorf aus fertigen Bildern: jedes Gebäude hat sein eigenes Zeitalter
from PIL import Image,ImageDraw,ImageFont
import sys;sys.argv=['x'];from prestige import F
R='/home/claude/system/img/';S=1.8;E=28.76*S;D=6.7
def dorf(land,G,aus,titel,unter):
    im=Image.open(R+land+'/gelaende.webp').convert('RGB').resize((int(1200*S),int(860*S)),Image.LANCZOS);v=Image.open(R+land+'/vorn.webp').convert('RGBA').resize(im.size,Image.LANCZOS);L=[]
    for n,(ij,z,s) in sorted(G.items(),key=lambda q:q[1][0][0]+q[1][0][1]):
        x,y=(ij[0]-1.5)*D,-(ij[1]-1.5)*D;X=im.width/2+(x+y)*.70711*E;Y=im.height/2+(x-y)*.35355*E*1.0+1.606*.866*E
        f=n=='festung';k=.92 if f else 1;w=int((9.4*k if f else 7.7)*E*.88);dy=(2.75*k if f else 1.95)*.866*E*.88
        p=f'{R}{z}/hd/{n}_{s}.webp' if z!='neon' else f'nhd/{n}_{s}.png'
        import os
        if not os.path.exists(p):p=f'{R}{z}/{n}_{s}.webp'
        a=Image.open(p).convert('RGBA').resize((w,w),Image.LANCZOS);im.paste(a,(int(X-w/2),int(Y-dy-w/2)),a);L.append((X,Y,z,n))
    im.paste(v,(0,0),v);d=ImageDraw.Draw(im);C=dict(wild=('Wildnis',(150,92,40)),koenig=('Königreich',(52,96,190)),maschine=('Maschinenzeit',(176,96,34)),neon=('Neonstadt',(190,30,130)))
    for X,Y,z,n in L:t,c=C[z];w=d.textlength(t,font=F(20));y=Y+36*S;d.rounded_rectangle((X-w/2-12,y,X+w/2+12,y+30),9,fill=c);d.text((X-w/2,y+3),t,font=F(20),fill='white')
    w,h=im.size;im=im.crop((int(w*.03),int(h*.07),int(w*.97),int(h*.93)));o=Image.new('RGB',(im.width,im.height+150),(16,24,48));o.paste(im,(0,150));d=ImageDraw.Draw(o);d.text((36,24),titel,font=F(50),fill=(255,214,96));d.text((36,90),unter,font=F(32,0),fill=(214,226,250));o.save(aus,quality=90)
P=dict(rathaus=(0,0),bib=(1,0),kino=(2,0),oper=(0,1),schatz=(1,1),halle=(2,1),bank=(3,0),radio=(0,2),dojo=(1,2),brunnen=(2,2),festung=(3,2),farm=(0,3),arena=(3,1))
Z=dict(rathaus=('neon',5),bib=('neon',5),kino=('neon',5),festung=('neon',5),farm=('neon',5),dojo=('maschine',5),schatz=('maschine',3),halle=('maschine',1),oper=('koenig',3),arena=('koenig',5),radio=('koenig',1),brunnen=('wild',4),bank=('wild',2))
dorf('maschine',{n:(P[n],*Z[n]) for n in P},'Dorf_gemischt.jpg','Jedes Gebäude hat sein eigenes Zeitalter','Beispiel: Rathaus 12. Das Umland zieht nach, wenn die Hälfte der Gebäude so weit ist.')
