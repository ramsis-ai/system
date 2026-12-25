import sys
from PIL import Image
aus,z,*L=sys.argv[1:];z=int(z);sp=3
im=Image.new('RGB',(sp*z,-(-len(L)//sp)*z),(40,60,58))
for i,n in enumerate(L):
    p=Image.open(n+('' if n.endswith('.webp') else '.png')).convert('RGBA').resize((z,z),Image.LANCZOS);im.paste(p,(i%sp*z,i//sp*z),p)
im.save(aus,quality=90)
