import glob,os
from PIL import Image
Z='/home/claude/system/img/wild/'
Image.open('buehne_wild.png').convert('RGB').save(Z+'buehne.webp',quality=74,method=5)
for i in range(4):Image.open(f'leute_{i}.png').save(Z+f'leute_{i}.webp',quality=86,method=5)
for f in glob.glob('hd/*.png'):Image.open(f).save(Z+'hd/'+os.path.basename(f)[:-3]+'webp',quality=82,method=5)
