# Livery atlas for the city bus (line 52). Run with system python: python blender/cars/bus_tex.py
# Atlas 2048x1024: side 0..1600 x 0..512 (left->right = rear->front), front 1600..2048 x 0..512, rear 1600..2048 x 512..1024,
# roof 0..1600 x 512..1024.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = os.path.dirname(os.path.abspath(__file__))
def F(sz, b=True):
    for f in ('C:/Windows/Fonts/arialbd.ttf' if b else 'C:/Windows/Fonts/arial.ttf', 'arialbd.ttf'):
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()
W, H = 2048, 1024; im = Image.new('RGB', (W, H), (236, 238, 240)); d = ImageDraw.Draw(im)
WHITE = (238, 240, 242); BLUE = (12, 70, 150); RED = (205, 30, 40); GLASS = (24, 30, 38); DOORG = (40, 50, 60)
# ---------- side (height 512 = bus body height, v=0 bottom -> image y=512)
def sy(f): return int(512 - f * 512)              # fraction of body height -> pixel row
d.rectangle((0, 0, 1600, 512), fill=WHITE)
d.rectangle((0, sy(.2), 1600, sy(0)), fill=BLUE)                       # skirt
d.rectangle((0, sy(.24), 1600, sy(.2)), fill=RED)                       # red pinstripe
d.rectangle((0, sy(.93), 1600, sy(.42)), fill=GLASS)                    # window band
for x in range(70, 1560, 150): d.rectangle((x, sy(.93), x + 10, sy(.42)), fill=(10, 12, 16))   # pillars
for x0 in (150, 760, 1440):                                            # doors (rear, middle, front)
    d.rectangle((x0, sy(.9), x0 + 150, sy(.03)), fill=(70, 74, 80))
    for k in (0, 1):
        xx = x0 + 6 + k * 72; d.rectangle((xx, sy(.86), xx + 66, sy(.08)), fill=DOORG); d.rectangle((xx + 6, sy(.83), xx + 60, sy(.3)), fill=(60, 80, 96))
for (cx) in (480, 1280):                                               # wheel arches (dark)
    d.ellipse((cx - 95, sy(.34), cx + 95, sy(-.3)), fill=(22, 22, 24))
d.rectangle((1220, sy(.985), 1420, sy(.935)), fill=(10, 10, 10))       # side destination LED
d.text((1320, sy(.96)), '52  Divadlo', font=F(30), fill=(255, 170, 30), anchor='mm')
d.text((1030, sy(.32)), 'DPMÚL  •  MHD Ústí', font=F(30), fill=BLUE, anchor='mm')
# ---------- front 1600..2048 (u across width, left->right as seen from front)
fx0 = 1600; fw = 448
d.rectangle((fx0, 0, W, 512), fill=WHITE)
d.rectangle((fx0, sy(.2), W, 512), fill=BLUE); d.rectangle((fx0, sy(.24), W, sy(.2)), fill=RED)
d.rounded_rectangle((fx0 + 14, sy(.95), W - 14, sy(.42)), 26, fill=GLASS)              # windscreen
d.rectangle((fx0 + 40, sy(.95), W - 40, sy(.86)), fill=(8, 8, 8))                    # destination LED
d.text((fx0 + fw // 2, sy(.905)), '52   DIVADLO', font=F(38), fill=(255, 170, 30), anchor='mm')
for x in (fx0 + 40, W - 120):                                                         # headlights
    d.rounded_rectangle((x, sy(.33), x + 80, sy(.26)), 10, fill=(235, 240, 245), outline=(60, 60, 60), width=3)
d.rectangle((fx0 + 170, sy(.17), W - 170, sy(.07)), fill=(245, 245, 240), outline=(20, 20, 20), width=3)   # plate
d.text((fx0 + fw // 2, sy(.12)), 'UL 5252', font=F(30), fill=(10, 10, 10), anchor='mm')
# ---------- rear 1600..2048 x 512..1024
ry = lambda f: int(1024 - f * 512)
d.rectangle((fx0, 512, W, 1024), fill=WHITE); d.rectangle((fx0, ry(.2), W, 1024), fill=BLUE)
d.rectangle((fx0 + 30, ry(.93), W - 30, ry(.62)), fill=GLASS)
d.rectangle((fx0 + 140, ry(.98), W - 140, ry(.94)), fill=(8, 8, 8)); d.text((fx0 + fw // 2, ry(.96)), '52', font=F(26), fill=(255, 170, 30), anchor='mm')
for x in (fx0 + 20, W - 80): d.rectangle((x, ry(.5), x + 60, ry(.3)), fill=(200, 20, 20))
d.rectangle((fx0 + 60, ry(.58), W - 60, ry(.34)), fill=(200, 204, 210))                # engine grille
for y in range(ry(.57), ry(.35), 10): d.line((fx0 + 70, y, W - 70, y), fill=(120, 124, 130), width=3)
# ---------- roof 0..1600 x 512..1024
d.rectangle((0, 512, 1600, 1024), fill=(200, 203, 206))
for x0 in (200, 700, 1100): d.rectangle((x0, 640, x0 + 220, 900), fill=(150, 154, 160), outline=(110, 110, 115), width=4)   # AC units
im = im.filter(ImageFilter.SMOOTH)
im.save(os.path.join(D, '_bus_tex.png')); print('bus tex ok')
