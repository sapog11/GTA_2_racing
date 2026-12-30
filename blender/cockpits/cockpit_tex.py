# Instrument-panel textures for the first-person plane cockpits (plain Python + PIL).
# One 2048x2048 atlas per type:  top half = main panel face, bottom-left = left console, bottom-right = right console.
# Usage: python cockpit_tex.py <outdir> [types]
import sys, os, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

F = 'C:/Windows/Fonts/arialbd.ttf'; FN = 'C:/Windows/Fonts/arial.ttf'
FI = 'C:/Windows/Fonts/impact.ttf' if os.path.exists('C:/Windows/Fonts/impact.ttf') else F
if not os.path.exists(F): F = FN = FI = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(s, f=F): return ImageFont.truetype(f, int(s))

W = 2048

def noise_fill(im, box, col, amt=6, seed=1):
    r = random.Random(seed); d = ImageDraw.Draw(im); x0, y0, x1, y1 = box
    d.rectangle(box, fill=col)
    for _ in range(int((x1 - x0) * (y1 - y0) / 60)):
        x, y = r.uniform(x0, x1), r.uniform(y0, y1); k = r.randint(-amt, amt)
        d.point((x, y), fill=tuple(max(0, min(255, c + k)) for c in col))

def screw(d, x, y, r=7):
    d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 152, 156), outline=(40, 40, 44), width=2)
    d.line((x - r * .7, y - r * .7, x + r * .7, y + r * .7), fill=(60, 60, 64), width=2)

def plate(d, box, col, edge=(0, 0, 0), screws=True, rad=10):
    d.rounded_rectangle(box, rad, fill=col, outline=edge, width=3)
    if screws:
        x0, y0, x1, y1 = box
        for x, y in ((x0 + 14, y0 + 14), (x1 - 14, y0 + 14), (x0 + 14, y1 - 14), (x1 - 14, y1 - 14)): screw(d, x, y, 6)

def gauge(d, cx, cy, R, label='', lo=0, hi=10, val=3, maj=10, nums=True, face=(14, 14, 16), tick=(235, 235, 230),
          needle=(255, 255, 255), arc=None, start=-225, span=270, bezel=(55, 57, 62), fsz=None, cyr=False):
    d.ellipse((cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12), fill=bezel, outline=(10, 10, 12), width=3)
    d.ellipse((cx - R - 4, cy - R - 4, cx + R + 4, cy + R + 4), fill=(25, 25, 28))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=face)
    if arc:
        for a0, a1, c in arc:
            d.arc((cx - R * .86, cy - R * .86, cx + R * .86, cy + R * .86), start + span * a0 - 90 + 90, start + span * a1 - 90 + 90, fill=c, width=int(R * .08))
    n = maj * 5
    for i in range(n + 1):
        a = math.radians(start + span * i / n); big = i % 5 == 0
        r0 = R * (.74 if big else .82); r1 = R * .92
        d.line((cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * r1, cy + math.sin(a) * r1), fill=tick, width=4 if big else 2)
        if big and nums:
            v = lo + (hi - lo) * i / n; t = ('%g' % v)
            fs = fsz or R * .2; f = font(fs)
            rr = R * .56; d.text((cx + math.cos(a) * rr, cy + math.sin(a) * rr), t, font=f, fill=tick, anchor='mm')
    if label: d.text((cx, cy + R * .38), label, font=font(R * .15), fill=(200, 200, 195), anchor='mm')
    a = math.radians(start + span * (val - lo) / (hi - lo))
    d.line((cx - math.cos(a) * R * .15, cy - math.sin(a) * R * .15, cx + math.cos(a) * R * .8, cy + math.sin(a) * R * .8), fill=needle, width=max(4, int(R * .06)))
    d.ellipse((cx - R * .09, cy - R * .09, cx + R * .09, cy + R * .09), fill=(40, 40, 40), outline=(120, 120, 120), width=2)

def adi(d, cx, cy, R, sky=(40, 110, 190), gnd=(120, 80, 40), bezel=(55, 57, 62), roll=8, pitch=0.12):
    d.ellipse((cx - R - 12, cy - R - 12, cx + R + 12, cy + R + 12), fill=bezel, outline=(10, 10, 12), width=3)
    im = Image.new('RGB', (2 * R, 2 * R), sky); dd = ImageDraw.Draw(im)
    h = R + pitch * R
    dd.polygon([(-R, h + math.tan(math.radians(roll)) * R * 2), (3 * R, h - math.tan(math.radians(roll)) * R * 2), (3 * R, 3 * R), (-R, 3 * R)], fill=gnd)
    for k in (-2, -1, 1, 2):
        y = h - k * R * .22; w = R * (.25 if k % 2 else .4)
        dd.line((R - w, y, R + w, y), fill=(240, 240, 240), width=3)
    dd.line((-R, h + math.tan(math.radians(roll)) * R * 2, 3 * R, h - math.tan(math.radians(roll)) * R * 2), fill=(250, 250, 250), width=3)
    mk = Image.new('L', (2 * R, 2 * R), 0); ImageDraw.Draw(mk).ellipse((0, 0, 2 * R, 2 * R), fill=255)
    d._image.paste(im, (int(cx - R), int(cy - R)), mk)
    d.line((cx - R * .6, cy, cx - R * .2, cy, cx - R * .1, cy + R * .1), fill=(255, 200, 0), width=6)
    d.line((cx + R * .6, cy, cx + R * .2, cy, cx + R * .1, cy + R * .1), fill=(255, 200, 0), width=6)
    d.ellipse((cx - 6, cy - 6, cx + 6, cy + 6), fill=(255, 200, 0))

def mfd(d, box, kind='radar', bezel=(42, 44, 48), btn=True, col=(70, 255, 120)):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 14, fill=bezel, outline=(10, 10, 10), width=3)
    if btn:
        for i in range(5):
            for (bx, by) in (((x0 + 40 + i * (x1 - x0 - 80) / 4), y0 + 16), ((x0 + 40 + i * (x1 - x0 - 80) / 4), y1 - 16)):
                d.rounded_rectangle((bx - 16, by - 9, bx + 16, by + 9), 3, fill=(20, 20, 22), outline=(90, 90, 95))
            for (bx, by) in ((x0 + 16, y0 + 40 + i * (y1 - y0 - 80) / 4), (x1 - 16, y0 + 40 + i * (y1 - y0 - 80) / 4)):
                d.rounded_rectangle((bx - 9, by - 16, bx + 9, by + 16), 3, fill=(20, 20, 22), outline=(90, 90, 95))
    s = (x0 + 34, y0 + 34, x1 - 34, y1 - 34); sx0, sy0, sx1, sy1 = s
    d.rectangle(s, fill=(4, 10, 8) if kind != 'pfd' else (0, 0, 0))
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2; w, h = sx1 - sx0, sy1 - sy0
    f = font(h * .07)
    if kind == 'radar':
        for r in (.25, .5, .75, 1):
            d.arc((cx - w * .45 * r, sy1 - h * .9 * r - 10, cx + w * .45 * r, sy1 + h * .9 * r - 10), 210, 330, fill=col, width=2)
        for a in (-60, -30, 0, 30, 60):
            aa = math.radians(a - 90); d.line((cx, sy1 - 10, cx + math.cos(aa) * w * .45, sy1 - 10 + math.sin(aa) * h * .9), fill=(30, 120, 60), width=1)
        for (dx, dy) in ((-.12, .3), (.08, .45), (.2, .25)):
            x, y = cx + dx * w, sy0 + dy * h; d.rectangle((x - 7, y - 4, x + 7, y + 4), fill=col)
        d.text((sx0 + 10, sy0 + 8), 'RWS  40', font=f, fill=col); d.text((sx1 - 10, sy0 + 8), 'A1', font=f, fill=col, anchor='ra')
    elif kind == 'map':
        r = random.Random(3)
        d.rectangle(s, fill=(14, 22, 18))
        for _ in range(40):
            x, y = r.uniform(sx0, sx1), r.uniform(sy0, sy1); d.line((x, y, x + r.uniform(-60, 60), y + r.uniform(-60, 60)), fill=(60, 80, 70), width=2)
        d.line((sx0 + w * .1, sy1 - h * .1, cx, cy, sx1 - w * .15, sy0 + h * .2), fill=(255, 0, 255), width=4)
        d.polygon([(cx, cy - 16), (cx - 11, cy + 12), (cx + 11, cy + 12)], fill=(255, 255, 255))
        d.text((sx0 + 10, sy0 + 8), 'ÚSTÍ n.L.', font=f, fill=(120, 255, 255))
        d.text((sx1 - 10, sy1 - 8), '10 NM', font=f, fill=(120, 255, 255), anchor='rd')
    elif kind == 'eng':
        for i, (lab, v) in enumerate((('N1', .82), ('EGT', .7))):
            for j in range(2):
                gx, gy = sx0 + w * (.27 + .46 * j), sy0 + h * (.27 + .46 * i); R = min(w, h) * .17
                d.arc((gx - R, gy - R, gx + R, gy + R), 180, 360 - 30, fill=(240, 240, 240), width=4)
                d.pieslice((gx - R, gy - R, gx + R, gy + R), 180, 180 + 180 * v, fill=(60, 60, 60))
                a = math.radians(180 + 180 * v); d.line((gx, gy, gx + math.cos(a) * R, gy + math.sin(a) * R), fill=(255, 255, 255), width=5)
                d.text((gx, gy + R * .5), '%.1f' % (v * 100), font=f, fill=(0, 255, 0), anchor='mm')
            d.text((cx, sy0 + h * (.27 + .46 * i)), lab, font=f, fill=(0, 220, 255), anchor='mm')
    elif kind == 'pfd':
        ax0 = sx0 + w * .18; ax1 = sx1 - w * .18
        d.rectangle((ax0, sy0 + 8, ax1, cy), fill=(40, 110, 200)); d.rectangle((ax0, cy, ax1, sy1 - 8), fill=(130, 85, 40))
        d.line((ax0, cy, ax1, cy), fill=(255, 255, 255), width=3)
        for k in (-2, -1, 1, 2):
            y = cy - k * h * .1; ww = w * (.06 if k % 2 else .12); d.line((cx - ww, y, cx + ww, y), fill=(255, 255, 255), width=2)
        d.line((cx - w * .2, cy, cx - w * .06, cy), fill=(255, 220, 0), width=7); d.line((cx + w * .06, cy, cx + w * .2, cy), fill=(255, 220, 0), width=7)
        for x in (sx0 + 6, ax1 + 6):
            d.rectangle((x, sy0 + 20, x + w * .15, sy1 - 20), fill=(60, 64, 70))
            for k in range(8):
                y = sy0 + 40 + k * (h - 80) / 7; d.line((x + w * .1, y, x + w * .15, y), fill=(255, 255, 255), width=2)
        d.rectangle((sx0 + 6, cy - 20, sx0 + w * .15, cy + 20), fill=(0, 0, 0), outline=(255, 255, 255), width=2)
        d.text((sx0 + w * .08, cy), '310', font=f, fill=(255, 255, 255), anchor='mm')
        d.rectangle((ax1 + 6, cy - 20, sx1 - 2, cy + 20), fill=(0, 0, 0), outline=(255, 255, 255), width=2)
        d.text((ax1 + w * .09, cy), '3500', font=f, fill=(255, 255, 255), anchor='mm')
        d.text((cx, sy0 + 20), 'SPD   LNAV   VNAV', font=f, fill=(0, 255, 0), anchor='mt')
    elif kind == 'neon':
        d.rectangle(s, fill=(10, 4, 20))
        for i in range(12):
            y = sy0 + h * i / 12; d.line((sx0, y, sx1, y), fill=(40, 10, 70), width=1)
        pts = [(sx0 + w * i / 30, cy + math.sin(i * .7) * h * .2 + math.sin(i * 1.9) * h * .07) for i in range(31)]
        d.line(pts, fill=(200, 60, 255), width=4)
        d.text((sx0 + 12, sy0 + 10), 'KONCEPT Z // SYS OK', font=f, fill=(0, 240, 255))
        d.text((sx1 - 12, sy1 - 10), 'ÚSTÍ', font=font(h * .16, FI), fill=(255, 60, 200), anchor='rd')

def lamps(d, x, y, items, w=86, h=34):
    for i, (t, c) in enumerate(items):
        bx = x + (i % 4) * (w + 6); by = y + (i // 4) * (h + 6)
        d.rectangle((bx, by, bx + w, by + h), fill=tuple(int(v * .35) for v in c), outline=(10, 10, 10), width=2)
        d.text((bx + w / 2, by + h / 2), t, font=font(h * .45), fill=c, anchor='mm')

def toggles(d, x, y, n, cap=(200, 200, 200), lbl=None, step=70, col=(230, 230, 230)):
    for i in range(n):
        bx = x + i * step
        d.ellipse((bx - 14, y - 14, bx + 14, y + 14), fill=(30, 30, 32), outline=(140, 140, 140), width=3)
        d.line((bx, y, bx, y - 34), fill=cap, width=9); d.ellipse((bx - 7, y - 42, bx + 7, y - 28), fill=cap)
        if lbl: d.text((bx, y + 32), lbl[i % len(lbl)], font=font(18), fill=col, anchor='mm')

def knobs(d, x, y, n, step=90, col=(20, 20, 20)):
    for i in range(n):
        bx = x + i * step
        d.ellipse((bx - 24, y - 24, bx + 24, y + 24), fill=col, outline=(120, 120, 120), width=3)
        d.line((bx, y, bx, y - 20), fill=(255, 255, 255), width=4)

def console(d, box, col, seed, cyr=False, lbl_col=(235, 235, 230)):
    x0, y0, x1, y1 = box; noise_fill(d._image, box, col, 5, seed)
    r = random.Random(seed); L = ['ВКЛ', 'ВЫКЛ', 'РЛС', 'ОБОГР', 'АРК', 'ТОПЛ'] if cyr else ['ON', 'OFF', 'NAV', 'LDG', 'TAXI', 'FUEL', 'PUMP', 'GEN']
    yy = y0 + 40
    while yy < y1 - 80:
        h = r.choice((120, 150, 170)); plate(d, (x0 + 20, yy, x1 - 20, yy + h), tuple(max(0, c - 12) for c in col))
        k = r.random()
        if k < .4: toggles(d, x0 + 90, yy + h * .55, int((x1 - x0 - 140) / 80), lbl=L, step=80, col=lbl_col)
        elif k < .7: knobs(d, x0 + 90, yy + h * .5, int((x1 - x0 - 140) / 100), step=100)
        else:
            for i in range(int((x1 - x0 - 120) / 60)):
                bx = x0 + 70 + i * 60; d.rounded_rectangle((bx - 22, yy + h / 2 - 22, bx + 22, yy + h / 2 + 22), 5, fill=(28, 28, 30), outline=(150, 150, 150), width=2)
                d.text((bx, yy + h / 2), str(i + 1), font=font(18), fill=(230, 230, 230), anchor='mm')
        yy += h + 18

# ---------------- per type
def tex_sport():
    im = Image.new('RGB', (W, W), (30, 30, 34)); d = ImageDraw.Draw(im)
    noise_fill(im, (0, 0, W, 1024), (36, 36, 40), 7, 1)
    # carbon-ish street panel
    for x in range(0, W, 16): d.line((x, 0, x - 400, 1024), fill=(42, 42, 47), width=3)
    gauge(d, 420, 420, 175, 'KNOTS', 0, 250, 145, 5, arc=[(.2, .55, (40, 200, 60)), (.55, .8, (240, 200, 30)), (.8, .82, (230, 30, 30))])
    adi(d, 1024, 400, 190)
    gauge(d, 1630, 420, 175, 'ALT x100', 0, 10, 3.5, 10)
    gauge(d, 420, 830, 120, 'RPM x100', 0, 30, 24, 6, arc=[(.6, .85, (40, 200, 60)), (.85, .9, (230, 30, 30))])
    gauge(d, 760, 830, 120, 'G', -6, 10, 4.5, 8, arc=[(0, .1, (230, 30, 30)), (.9, 1, (230, 30, 30))])
    mfd(d, (930, 650, 1380, 1000), 'map', btn=False)
    gauge(d, 1560, 830, 120, 'OIL', 0, 100, 60, 5)
    gauge(d, 1840, 830, 100, 'FUEL', 0, 4, 2.5, 4, nums=True)
    d.text((1840, 160), 'ÚSTÍ', font=font(120, FI), fill=(190, 60, 255), anchor='mm')
    d.text((1840, 250), 'MĚSTO ANDĚLŮ', font=font(34), fill=(255, 90, 200), anchor='mm')
    d.rectangle((60, 40, 260, 110), fill=(250, 210, 30)); d.text((160, 75), 'NO STEP', font=font(36), fill=(20, 20, 20), anchor='mm')
    console(d, (0, 1024, 1024, 2048), (34, 34, 38), 11); console(d, (1024, 1024, 2048, 2048), (34, 34, 38), 12)
    return im

def tex_jet():
    im = Image.new('RGB', (W, W), (58, 62, 68)); d = ImageDraw.Draw(im)
    noise_fill(im, (0, 0, W, 1024), (62, 66, 72), 6, 2)
    mfd(d, (60, 300, 620, 860), 'radar'); mfd(d, (1428, 300, 1988, 860), 'map')
    plate(d, (680, 40, 1368, 300), (48, 52, 58))       # up-front control panel
    for i in range(4):
        d.rectangle((720 + i * 160, 70, 850 + i * 160, 130), fill=(10, 20, 12)); d.text((785 + i * 160, 100), ('CRS', 'ALT', 'HDG', 'TCN')[i], font=font(36), fill=(90, 255, 120), anchor='mm')
    for r_ in range(2):
        for i in range(10): d.rounded_rectangle((712 + i * 64, 160 + r_ * 66, 764 + i * 64, 210 + r_ * 66), 6, fill=(30, 32, 36), outline=(160, 160, 160), width=2); d.text((738 + i * 64, 185 + r_ * 66), str((i + 1 + r_ * 10) % 10), font=font(24), fill=(240, 240, 240), anchor='mm')
    mfd(d, (720, 340, 1328, 860), 'eng', btn=True)
    lamps(d, 70, 880, [('MASTER', (255, 180, 0)), ('FIRE', (255, 40, 30)), ('FUEL', (255, 180, 0)), ('HYD', (255, 180, 0)),
                        ('GEN', (255, 180, 0)), ('OXY', (90, 255, 120)), ('GEAR', (90, 255, 120)), ('HOOK', (255, 180, 0))], w=126, h=48)
    lamps(d, 1440, 880, [('ECM', (90, 255, 120)), ('RDR', (90, 255, 120)), ('AAA', (255, 40, 30)), ('SAM', (255, 40, 30)),
                         ('IFF', (255, 180, 0)), ('NAV', (90, 255, 120)), ('AP', (90, 200, 255)), ('A/B', (255, 120, 0))], w=126, h=48)
    d.rectangle((1150, 880, 1340, 1000), fill=(250, 200, 0));
    for k in range(6): d.line((1150 + k * 40, 880, 1150 + k * 40 + 120, 1000), fill=(20, 20, 20), width=14)
    d.ellipse((1205, 900, 1285, 980), fill=(220, 30, 30), outline=(40, 0, 0), width=4); d.text((1245, 940), 'JETT', font=font(22), fill=(255, 255, 255), anchor='mm')
    console(d, (0, 1024, 1024, 2048), (54, 58, 64), 21); console(d, (1024, 1024, 2048, 2048), (54, 58, 64), 22)
    return im

def tex_su7():
    TQ = (52, 55, 62)
    im = Image.new('RGB', (W, W), TQ); d = ImageDraw.Draw(im)
    noise_fill(im, (0, 0, W, 1024), TQ, 8, 3)
    bez = (30, 34, 36); face = (10, 10, 10)
    gauge(d, 300, 300, 150, 'km/h', 0, 1200, 820, 12, bezel=bez, face=face, fsz=26)
    adi(d, 700, 300, 165, sky=(60, 60, 64), gnd=(20, 20, 20), bezel=bez, roll=12)
    gauge(d, 1100, 300, 150, 'km', 0, 10, 2.3, 10, bezel=bez, face=face)
    gauge(d, 1480, 300, 130, 'M', .5, 2.5, 1.2, 8, bezel=bez, face=face, fsz=24)
    gauge(d, 1800, 300, 130, 'm/s', -60, 60, 10, 6, bezel=bez, face=face, start=-180, span=180, fsz=22)
    gauge(d, 300, 690, 120, 'OT. %', 0, 110, 95, 11, bezel=bez, face=face, fsz=20)
    gauge(d, 620, 690, 120, 't°C', 0, 1000, 650, 10, bezel=bez, face=face, fsz=20)
    gauge(d, 940, 690, 120, 'KURS', 0, 360, 120, 12, bezel=bez, face=face, start=-90, span=360, fsz=20)
    gauge(d, 1260, 690, 120, 'G', -2, 10, 3, 6, bezel=bez, face=face)
    gauge(d, 1580, 690, 120, 'PALIVO', 0, 4000, 2600, 8, bezel=bez, face=face, fsz=18)
    gauge(d, 1860, 690, 100, 'P', 0, 250, 160, 5, bezel=bez, face=face, fsz=18)
    lamps(d, 160, 880, [('POŽÁR', (255, 50, 40)), ('POZOR', (255, 50, 40)), ('KOLA', (90, 255, 120)), ('FORSÁŽ', (255, 180, 0)),
                        ('PALIVO', (255, 180, 0)), ('GENER.', (255, 180, 0)), ('KYSLÍK', (90, 255, 120)), ('KORM.', (255, 180, 0))], w=150, h=50)
    d.text((1700, 940), 'ÚSTÍ', font=font(70), fill=(255, 175, 20), anchor='mm')
    d.text((1700, 870), 'ŠERŠEŇ', font=font(44), fill=(240, 240, 235), anchor='mm')
    for k in range(8): d.polygon([(960+k*64,880),(992+k*64,880),(952+k*64,980),(920+k*64,980)], fill=(255,175,20))
    for x in range(40, W, 300): screw(d, x, 30, 9); screw(d, x, 1000, 9)
    console(d, (0, 1024, 1024, 2048), TQ, 31); console(d, (1024, 1024, 2048, 2048), TQ, 32)
    return im

def tex_liner():
    GR = (68, 78, 88)
    im = Image.new('RGB', (W, W), GR); d = ImageDraw.Draw(im)
    noise_fill(im, (0, 0, W, 1024), GR, 5, 4)
    # 6 displays: captain PFD/ND | 2 EICAS | FO ND/PFD   (panel spans y +.45 .. -1.6)
    xs = [40, 360, 700, 1030, 1360, 1690]; kinds = ['pfd', 'map', 'eng', 'eng', 'map', 'pfd']
    for x, k in zip(xs, kinds): mfd(d, (x, 220, x + 310, 560), k, bezel=(30, 32, 36), btn=False)
    lamps(d, 60, 600, [('A/P', (90, 255, 120)), ('A/T', (90, 255, 120)), ('FD', (90, 255, 120)), ('GPWS', (255, 180, 0))], w=70, h=34)
    plate(d, (380, 600, 1660, 760), (52, 60, 70))
    for i, t in enumerate(('GEAR', 'FLAPS', 'BRAKES', 'STBY')):
        bx = 440 + i * 300; d.rounded_rectangle((bx, 630, bx + 240, 730), 8, fill=(30, 30, 32)); d.text((bx + 120, 680), t, font=font(34), fill=(240, 240, 240), anchor='mm')
    d.ellipse((520 - 40, 640, 520 + 40, 720), fill=(90, 255, 120))
    gauge(d, 1500, 880, 90, 'STBY', 0, 400, 250, 8, fsz=16); adi(d, 1720, 880, 90)
    # glareshield MCP strip at the very top
    plate(d, (0, 0, W, 180), (40, 46, 54), screws=False, rad=0)
    for i, t in enumerate(('IAS 250', 'HDG 270', 'ALT 3500', 'V/S +1200')):
        bx = 180 + i * 440; d.rectangle((bx, 40, bx + 260, 110), fill=(5, 5, 5)); d.text((bx + 130, 75), t, font=font(40), fill=(255, 170, 40), anchor='mm')
        knobs(d, bx + 330, 75, 1)
    for i in range(8): d.rounded_rectangle((60 + i * 250, 125, 200 + i * 250, 170), 5, fill=(25, 25, 28), outline=(200, 200, 200), width=2)
    console(d, (0, 1024, 1024, 2048), GR, 41); console(d, (1024, 1024, 2048, 2048), GR, 42)
    return im

def tex_koncept():
    im = Image.new('RGB', (W, W), (12, 12, 16)); d = ImageDraw.Draw(im)
    for x in range(0, W, 12):
        for y in range(0, 1024, 12):
            if (x // 12 + y // 12) % 2: d.rectangle((x, y, x + 11, y + 11), fill=(20, 20, 26))
    mfd(d, (40, 120, 980, 760), 'neon', bezel=(18, 18, 24), btn=False, col=(200, 60, 255))
    mfd(d, (1068, 120, 2008, 760), 'radar', bezel=(18, 18, 24), btn=False, col=(0, 240, 255))
    d.line((0, 90, W, 90), fill=(200, 60, 255), width=8); d.line((0, 800, W, 800), fill=(0, 240, 255), width=4)
    lamps(d, 80, 840, [('SHIELD', (0, 240, 255)), ('LASER', (255, 60, 200)), ('STEALTH', (200, 60, 255)), ('NITRO', (255, 180, 0))] * 2, w=200, h=56)
    d.text((1700, 900), 'Z', font=font(180, FI), fill=(200, 60, 255), anchor='mm')
    console(d, (0, 1024, 1024, 2048), (16, 16, 22), 51, lbl_col=(0, 240, 255)); console(d, (1024, 1024, 2048, 2048), (16, 16, 22), 52, lbl_col=(0, 240, 255))
    return im

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    types = sys.argv[2:] or ['sport', 'jet', 'su7', 'liner', 'koncept']
    for t in types:
        im = globals()['tex_' + t](); im.save(os.path.join(out, 'ck_%s.png' % t)); print('tex', t)
