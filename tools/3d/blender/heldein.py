# App-Bilder des Schattenjägers: python heldein.py <repo>   (app_held*.png, app_maske*.png -> img/held/)
import sys,os,numpy as np
from PIL import Image
Z=sys.argv[1]+'/img/held/';os.makedirs(Z,exist_ok=True)
for s in range(1,6):
    if not os.path.exists(f'app_held{s}.png'):continue
    i=Image.open(f'app_held{s}.png');i.save(Z+f'r{s}.webp',quality=84,method=6);b=i.convert('RGBA');b.resize((150,188),Image.LANCZOS).save(Z+f't{s}.webp',quality=80,method=6)
    m=np.asarray(Image.open(f'app_maske{s}.png').convert('RGBA')).astype('f')
    for k,n in((0,'u'),(1,'k')):a=np.clip(m[...,k]*m[...,3]/255,0,255).astype('uint8');o=np.zeros((*a.shape,4),'uint8');o[...,:3]=255;o[...,3]=a;Image.fromarray(o).resize((450,int(450*a.shape[0]/a.shape[1])),Image.LANCZOS).save(Z+f'{n}{s}.webp',quality=60,method=6)
print(sum(os.path.getsize(Z+f) for f in os.listdir(Z))//1024,'KB')
