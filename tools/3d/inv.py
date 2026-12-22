from PIL import Image
import base64,io
from playwright.sync_api import sync_playwright
def b64(im,s=None):
    if s: im=im.resize((s,s))
    f=io.BytesIO();im.convert('RGB').save(f,'JPEG',quality=92);return 'data:image/jpeg;base64,'+base64.b64encode(f.getvalue()).decode()
J=[Image.open(f'o_j{i}.png') for i in range(5)]
C=dict(helm=(480,310,270),schulter=(300,470,260),brust=(500,560,300),hand=(300,720,230),guertel=(500,770,250),stiefel=(500,1040,330),klinge=(810,590,370),umhang=(260,960,330))
def cr(t,k):
    x,y,s=C[k];return b64(J[t].crop((x-s//2,y-s//2,x+s//2,y+s//2)),200)
def pet(n,x,y,s):
    im=Image.open(f'o_{n}.png');w,h=im.size;return b64(im.crop((int(x*w-s*w/2),int(y*h-s*w/2),int(x*w+s*w/2),int(y*h+s*w/2))),200)
RAR=['#8d97ab','#4fcf6a','#3f9bff','#b45cff','#ffb52e']
def slot(img,r,n='',lv=''):
    return f'<div class="s" style="--r:{RAR[r]}"><img src="{img}">{f"<b>{lv}</b>" if lv else ""}{f"<i>{n}</i>" if n else ""}</div>'
left=[('helm','Helm',5),('schulter','Schultern',5),('brust','Brust',5),('guertel','Gürtel',4)];right=[('klinge','Klinge',5),('hand','Handschuh',4),('umhang','Umhang',4),('stiefel','Stiefel',5)]
bag=[slot(cr(t,k),t) for t,k in [(3,'helm'),(3,'klinge'),(2,'brust'),(3,'schulter'),(1,'helm'),(2,'klinge'),(0,'brust'),(2,'schulter'),(1,'klinge'),(0,'stiefel')]]
tiere=[slot(pet('glut',.56,.42,.36),4),slot(pet('frost',.56,.42,.36),4),slot(pet('ross',.68,.2,.34),3),slot(pet('wolf',.72,.3,.4),2),slot(pet('panther',.72,.27,.4),3)]
hero=J[4].crop((90,60,960,1470))
html=f'''<meta charset=utf-8><style>*{{box-sizing:border-box;margin:0}}body{{width:1080px;background:#070913;font-family:"Liberation Sans",sans-serif;color:#eaf0ff;padding:28px}}
.p{{position:relative;background:linear-gradient(#141a33,#0b0e1d);border:5px solid #3a4468;border-radius:14px;box-shadow:0 0 0 3px #05060c,inset 0 0 0 3px #0a0d1a,inset 0 0 90px #5a2cff40;padding:26px}}
.p:before,.p:after{{content:"";position:absolute;top:-16px;width:90px;height:26px;background:linear-gradient(#ffe08a,#a8691a);clip-path:polygon(0 50%,20% 0,80% 0,100% 50%,80% 100%,20% 100%)}}.p:before{{left:40px}}.p:after{{right:40px}}
h1{{text-align:center;font-size:40px;letter-spacing:6px;color:#ffd97a;text-shadow:0 0 18px #ff9a2e80;margin-bottom:20px}}h2{{font-size:26px;color:#a9b6dd;letter-spacing:3px;margin:26px 0 14px}}
.h{{display:grid;grid-template-columns:170px 1fr 170px;gap:20px}}.c{{display:flex;flex-direction:column;justify-content:space-between}}.m{{border-radius:12px;overflow:hidden;border:3px solid #2a3154;height:850px;background:#0a0d1c}}.m img{{width:100%;height:100%;object-fit:cover}}
.s{{position:relative;aspect-ratio:1;border-radius:12px;border:4px solid var(--r);overflow:hidden;background:#0a0d1c;box-shadow:0 0 18px color-mix(in srgb,var(--r) 65%,transparent)}}.s img{{width:100%;height:100%;display:block}}.s:after{{content:"";position:absolute;inset:0;background:radial-gradient(circle,transparent 45%,color-mix(in srgb,var(--r) 45%,transparent) 110%);}}
.s b{{position:absolute;right:6px;top:4px;font-size:24px;z-index:2;text-shadow:0 2px 4px #000,0 0 4px #000}}.s i{{position:absolute;left:0;right:0;bottom:0;text-align:center;font:700 21px "Liberation Sans";padding:5px 0;background:#05070fd0;z-index:2}}
.g{{display:grid;grid-template-columns:repeat(5,1fr);gap:16px}}.l{{display:flex;justify-content:space-between;margin-top:26px;font-size:24px;font-weight:700}}</style>
<div class=p><h1>AUSRÜSTUNG</h1><div class=h><div class=c>{''.join(slot(cr(4,k),v-1,n,'St. '+str(v)) for k,n,v in left)}</div><div class=m><img src="{b64(hero)}"></div><div class=c>{''.join(slot(cr(4,k),v-1,n,'St. '+str(v)) for k,n,v in right)}</div></div>
<h2>TASCHE</h2><div class=g>{''.join(bag)}</div><h2>BEGLEITER</h2><div class=g>{''.join(tiere)}</div>
<div class=l>{''.join(f'<span style="color:{c}">{n}</span>' for c,n in zip(RAR,['Gewöhnlich','Ungewöhnlich','Selten','Episch','Legendär']))}</div></div>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport=dict(width=1080,height=1000));g.set_content(html);g.wait_for_timeout(500);g.screenshot(path='9 Inventar Probe.png',full_page=True)
from PIL import ImageDraw,ImageFont
import glob
F=glob.glob('/usr/share/fonts/**/LiberationSans-Bold.ttf',recursive=True)[0]
o=Image.new('RGB',(1080,1840))
for i,(n,t) in enumerate((('glut','Glutdrache'),('frost','Frostdrache'))):
    o.paste(Image.open(f'o_{n}.png').convert('RGB').crop((0,130,1080,1050)),(0,i*920));ImageDraw.Draw(o).text((540,i*920+870),t,font=ImageFont.truetype(F,50),anchor='mm',fill='#fff',stroke_width=7,stroke_fill='#0a0d1c')
o.save('8 Drachen Probe.png')
a=Image.open('9 Inventar Probe.png').convert('RGB');H=1500;a=a.resize((a.width*H//a.height,H));q=o.resize((1080*H//1840,H));z=Image.new('RGB',(a.width+q.width,H));z.paste(a,(0,0));z.paste(q,(a.width,0));z.save('ov6.png')
