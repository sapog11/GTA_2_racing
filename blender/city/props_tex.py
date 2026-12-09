# Textures for city props: billboard ads (fictional brands, Czech), container logo, kiosk sign.
# Run with system python (PIL): python blender/city/props_tex.py
from PIL import Image, ImageDraw, ImageFont
import os
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tex'); os.makedirs(D, exist_ok=True)
F = lambda s: ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', s)
FI = lambda s: ImageFont.truetype('C:/Windows/Fonts/ariali.ttf', s)


def grad(w, h, c0, c1):
    im = Image.new('RGB', (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        t = y / h; d.line([(0, y), (w, y)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)))
    return im


# billboard A: mobile operator
im = grad(1024, 512, (20, 40, 120), (60, 140, 230)); d = ImageDraw.Draw(im)
for i in range(6): d.ellipse((620 + i * 30 - 200, 60 + i * 20 - 200, 620 + i * 30 + 200, 60 + i * 20 + 200), outline=(255, 255, 255, 60), width=3)
d.text((50, 70), 'LABENET', font=F(130), fill=(255, 255, 255))
d.text((55, 230), '5G všude, i na Střekově', font=F(52), fill=(255, 220, 60))
d.rounded_rectangle((55, 340, 470, 440), 18, fill=(255, 220, 60)); d.text((80, 352), 'jen 199 Kč', font=F(64), fill=(20, 40, 120))
d.text((700, 440), 'labenet.cz', font=FI(40), fill=(230, 240, 255))
im.save(os.path.join(D, 'bb_a.png'))

# billboard B: bakery / food
im = grad(1024, 512, (250, 200, 120), (230, 120, 40)); d = ImageDraw.Draw(im)
for (x, y, r) in ((780, 250, 170), (900, 360, 110), (650, 380, 90)):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(190, 120, 50), outline=(120, 70, 25), width=8)
    d.arc((x - r * .7, y - r * .7, x + r * .7, y + r * .7), 200, 340, fill=(240, 200, 140), width=10)
d.text((45, 60), 'PEKÁRNA', font=F(110), fill=(90, 40, 10))
d.text((48, 180), 'U ANDĚLA', font=F(110), fill=(255, 255, 255))
d.text((50, 330), 'Čerstvé rohlíky každé ráno', font=F(40), fill=(90, 40, 10))
d.text((50, 400), 'Mírové náměstí 7', font=FI(36), fill=(255, 245, 230))
im.save(os.path.join(D, 'bb_b.png'))

# container side logo strip (on corrugated paint): 1024x256
for name, col, txt in (('cont_a', (150, 50, 35), 'LABETRANS'), ('cont_b', (30, 80, 140), 'ELBE LINE')):
    im = Image.new('RGB', (1024, 256), col); d = ImageDraw.Draw(im)
    for x in range(0, 1024, 16): d.line([(x, 0), (x, 256)], fill=tuple(int(c * .78) for c in col), width=5)
    d.text((70, 70), txt, font=F(120), fill=(235, 235, 230))
    d.text((760, 200), 'CSQU 304128 4', font=F(26), fill=(235, 235, 230))
    im.save(os.path.join(D, name + '.png'))

# kiosk sign 512x128
im = Image.new('RGB', (512, 128), (30, 110, 60)); d = ImageDraw.Draw(im)
d.text((30, 18), 'TRAFIKA', font=F(80), fill=(255, 255, 255)); d.text((380, 40), 'noviny\nlosy', font=F(24), fill=(255, 230, 90))
im.save(os.path.join(D, 'kiosk.png'))
print('ok')
