# Kontaktbogen: python3 -I blatt.py <Ausgabe.jpg> <Kachelgröße> <Spalten> <Bild>=<Beschriftung> ...
import sys
from PIL import Image, ImageDraw, ImageFont
aus, k, sp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); P = [a.split('=', 1) for a in sys.argv[4:]]
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', max(14, k // 16)); z = -(-len(P) // sp); h = k + k // 8
T = Image.new('RGB', (sp * k, z * h), (20, 24, 36)); d = ImageDraw.Draw(T)
for n, (p, t) in enumerate(P):
    i = Image.open(p).convert('RGB'); i.thumbnail((k - 8, k - 8), Image.LANCZOS); x, y = (n % sp) * k, (n // sp) * h
    T.paste(i, (x + (k - i.width) // 2, y + 4)); d.text((x + k // 2, y + k + k // 16), t, font=f, fill=(228, 242, 255), anchor='mm')
T.save(aus, quality=86); print(T.size)
