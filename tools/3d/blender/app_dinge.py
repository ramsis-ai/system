# Gegenstände in die App: python app_dinge.py <repo>  (liest dinge/) -> img/dinge/<name>.webp (240), <name>_m.webp (Maske), dk_<name>.webp (Deko im Dorf, 320)
import sys,glob,os
from PIL import Image
R=sys.argv[1]+'/img/dinge/';os.makedirs(R,exist_ok=True)
for f in sorted(glob.glob('dinge/*.png')):
    n=os.path.basename(f)[:-4];im=Image.open(f).convert('RGBA');w=320 if n.startswith('dk_') else 240;im=im.resize((w,w),Image.LANCZOS)
    if n.endswith('_m'):g=im.convert('RGB').convert('L');im=Image.merge('RGBA',(Image.new('L',g.size,255),)*3+(g,))
    im.save(R+n+'.webp',quality=84,method=6)
print(len(glob.glob(R+'*.webp')))
