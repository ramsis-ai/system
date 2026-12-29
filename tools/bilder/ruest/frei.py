# Schritt 1: Figuren freistellen (rembg, isnet-general-use), auf die Figur zuschneiden. python frei.py <Ordner mit r2_<n>_roh.png>
import sys, json
from rembg import remove, new_session
from PIL import Image, ImageFilter
D = sys.argv[1]; N = ['wild', 'koenig', 'masch', 'neon', 'schatten', 'blut', 'geist', 'lava', 'eis']
ses = new_session("isnet-general-use"); B = {}
for n in N:
    o = remove(Image.open(f'{D}/r2_{n}_roh.png').convert('RGB'), session=ses, post_process_mask=True)
    a = o.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.8)); o.putalpha(a)
    bb = a.point(lambda v: 255 if v > 12 else 0).getbbox(); B[n] = bb; o.crop(bb).save(f'{D}/f_{n}.png'); print(n, bb, flush=True)
json.dump(B, open(f'{D}/bbox.json', 'w'))
