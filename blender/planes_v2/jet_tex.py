# Paints the jet texture atlas (top projection): base colour + height -> normal map.
# usage: python jet_tex.py <outdir>
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jet_def import *

OUT = sys.argv[1]
W = 2048
SS = 2                      # supersample for crisp thin lines
R = W * SS
random.seed(7); np.random.seed(7)

def P(x, y):
    u, v = uv(x, y)
    return (u * R, (1 - v) * R)

col = Image.new('RGB', (R, R), (140, 147, 155))
hgt = Image.new('L', (R, R), 128)
dc = ImageDraw.Draw(col); dh = ImageDraw.Draw(hgt)
FONT = 'C:/Windows/Fonts/arialbd.ttf'

# ---------- camo: soft blotches, two greys ----------
def blotches(n, rgb, rmin, rmax, alpha):
    lay = Image.new('L', (R // 8, R // 8), 0); d = ImageDraw.Draw(lay)
    for _ in range(n):
        cx, cy = random.uniform(0, R // 8), random.uniform(0, R // 8)
        pts = [(cx + random.uniform(rmin, rmax) * math.cos(a), cy + random.uniform(rmin, rmax) * math.sin(a))
               for a in np.linspace(0, 2 * math.pi, 14, endpoint=False)]
        d.polygon(pts, fill=255)
    lay = lay.filter(ImageFilter.GaussianBlur(3)).resize((R, R), Image.BILINEAR)
    col.paste(Image.new('RGB', (R, R), rgb), (0, 0), lay.point(lambda v: int(v * alpha)))
blotches(60, (112, 119, 128), 6, 18, 0.75)
blotches(40, (160, 166, 172), 5, 14, 0.55)

def line(a, b, w=2, c=(52, 56, 62), depth=46):
    dc.line([P(*a), P(*b)], fill=c, width=w * SS)
    dh.line([P(*a), P(*b)], fill=128 - depth, width=w * SS + 1)

def poly(pts, w=2, closed=True, **k):
    q = pts + [pts[0]] if closed else pts
    for a, b in zip(q, q[1:]):
        line(a, b, w, **k)

def rivets(a, b, step=0.11, off=0.05, side=1):
    ax, ay = a; bx, by = b
    L = math.hypot(bx - ax, by - ay)
    if L < 1e-6: return
    nx, ny = -(by - ay) / L * off * side, (bx - ax) / L * off * side
    n = int(L / step)
    for i in range(1, n):
        t = i / n; x = ax + (bx - ax) * t + nx; y = ay + (by - ay) * t + ny
        px, py = P(x, y); r = 1.6 * SS
        dc.ellipse([px - r, py - r, px + r, py + r], fill=(98, 104, 112))
        dh.ellipse([px - r, py - r, px + r, py + r], fill=150)

def hatch(cx, cy, w, h, screws=True, rot=0):
    cs = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]
    ca, sa = math.cos(rot), math.sin(rot)
    pts = [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in cs]
    poly(pts, 2, depth=40)
    if screws:
        for (x, y) in cs:
            x *= 0.82; y *= 0.8
            px, py = P(cx + x * ca - y * sa, cy + x * sa + y * ca); r = 2.2 * SS
            dc.ellipse([px - r, py - r, px + r, py + r], fill=(70, 75, 82)); dh.ellipse([px - r, py - r, px + r, py + r], fill=105)

def text(s, x, y, size, rot=0, fill=(40, 44, 50), anchor='mm'):
    f = ImageFont.truetype(FONT, int(size / UV_S * R))
    tw = int(f.getlength(s)) + 40; th = int(size / UV_S * R * 1.6)
    t = Image.new('L', (tw, th), 0); ImageDraw.Draw(t).text((tw / 2, th / 2), s, font=f, fill=255, anchor='mm')
    t = t.rotate(rot, expand=True, resample=Image.BICUBIC)
    px, py = P(x, y)
    col.paste(Image.new('RGB', t.size, fill), (int(px - t.width / 2), int(py - t.height / 2)), t)

# ---------- fuselage panel layout (both sides) ----------
xs = np.linspace(-8.4, 10.3, 400)
for side in (1, -1):
    for frac in (0.32, 0.64, 0.9):
        pts = [(x, side * section(x)[0] * frac) for x in xs if x < 9.6]
        poly(pts, 2, closed=False)
        if frac == 0.64:
            for a, b in zip(pts[::12], pts[12::12]): rivets(a, b, side=side)
# transverse frames
for x in (9.6, 8.35, 4.4, 3.0, 1.6, 0.2, -1.4, -2.9, -4.4, -5.9, -7.2, -8.0):
    hw = section(x)[0]
    line((x, -hw * 0.98), (x, hw * 0.98), 2)
    rivets((x, -hw * 0.9), (x, hw * 0.9), step=0.1, off=0.045)
# spine & centreline
line((4.4, 0), (-8.4, 0), 2)
# radome joint (lighter composite nose)
pts = [(x, s * section(x)[0]) for s in (1, -1) for x in np.linspace(10.4, 8.35, 30)]
dc.polygon([P(*p) for p in [(x, section(x)[0]) for x in np.linspace(10.4, 8.35, 40)] +
            [(x, -section(x)[0]) for x in np.linspace(8.35, 10.4, 40)]], fill=(126, 132, 140))
line((8.35, -0.6), (8.35, 0.6), 3, depth=55)
# canopy glass covers fuselage here -> dark sill frame around it
cx0, cx1, cw = CANOPY['x0'], CANOPY['x1'], CANOPY['width']
sill = [(cx0 + 0.15, 0)] + [(x, cw * 1.08 * math.sqrt(max(0, 1 - ((x - (cx0 + cx1) / 2) / ((cx0 - cx1) / 2 + .15)) ** 2)))
                            for x in np.linspace(cx0, cx1, 30)]
sill = sill + [(x, -y) for x, y in reversed(sill)]
poly(sill, 3, c=(45, 48, 54), depth=60)
# hatches & access panels
for side in (1, -1):
    for (x, y, w, h) in [(6.6, .55, .55, .22), (5.2, .62, .7, .28), (2.5, 1.2, .8, .35), (0.9, 1.25, .6, .4),
                         (-0.8, 1.0, 1.1, .45), (-2.4, 1.15, .7, .3), (-3.6, .55, .9, .35), (-5.2, 1.0, .8, .32),
                         (-6.6, .7, .6, .3), (7.5, .32, .35, .16), (-1.6, .35, .5, .25)]:
        hatch(x, side * y, w, h)
    # airbrake / spine doors
    poly([(-2.0, side * .12), (-3.4, side * .12), (-3.4, side * .5), (-2.0, side * .5)], 2, depth=52)
    # vents (louvres)
    for i in range(6):
        line((1.9 - i * .07, side * .62), (1.9 - i * .07, side * .88), 1, c=(40, 42, 48), depth=60)
    # refuel-like small round port
    px, py = P(-0.2, side * 0.25); r = 0.07 / UV_S * R
    dc.ellipse([px - r, py - r, px + r, py + r], outline=(50, 54, 60), width=2 * SS)
    dh.ellipse([px - r, py - r, px + r, py + r], outline=90, width=2 * SS)
# intake tops
for side in (1, -1):
    I = INTAKE
    poly([(I['x_front'], side * I['y_in']), (I['x_front'] - .4, side * I['y_out']),
          (I['x_back'], side * I['y_out']), (I['x_back'], side * I['y_in'])], 2, depth=55)
    for i in range(1, 5):
        x = I['x_front'] - 0.45 * i
        rivets((x, side * I['y_in']), (x, side * I['y_out']), step=0.09, off=0)

# ---------- lifting surfaces ----------
def surface(d, mirror, n_ribs, le_band=0.12, te_band=0.24, ctrl=(0.45, 0.98), split=None):
    for side in (1, -1) if mirror else (1,):
        rle, tle, tte, rte = [(x, side * y) for x, y in planform(d)]
        def at(f, c):  # f = span fraction, c = chord fraction
            le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f)
            te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
            return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
        # outline
        poly([rle, tle, tte, rte], 2, depth=30)
        # leading-edge flap & trailing-edge control surfaces (deeper groove)
        poly([at(0.02, le_band), at(0.99, le_band)], 2, closed=False, depth=60)
        c0, c1 = ctrl
        poly([at(c0, 1 - te_band), at(c1, 1 - te_band), at(c1, 1), at(c0, 1)], 3, depth=64)
        if split:
            poly([at(0.02, 1 - te_band * .9), at(split, 1 - te_band * .9), at(split, 1), at(0.02, 1)], 3, depth=64)
        # hinge rivets
        rivets(at(0.03, 1 - te_band - .03), at(0.98, 1 - te_band - .03), step=.12, off=0)
        rivets(at(0.03, le_band + .03), at(0.98, le_band + .03), step=.12, off=0)
        # ribs & spars
        for i in range(1, n_ribs):
            f = i / n_ribs
            line(at(f, le_band), at(f, 1 - te_band), 1, c=(92, 98, 106), depth=22)
            rivets(at(f, le_band + .02), at(f, 1 - te_band - .02), step=.12, off=.035)
        for c in (0.38, 0.6):
            poly([at(0.02, c), at(0.97, c)], 1, closed=False, c=(92, 98, 106), depth=22)
        yield side, at

for side, at in surface(WING, True, 9, ctrl=(0.52, 0.97), split=0.5):
    # walkway & stencils on wing root
    a, b, c, d = at(0.05, .2), at(0.22, .2), at(0.22, .55), at(0.05, .55)
    poly([a, b, c, d], 1, c=(60, 64, 70), depth=8)
    mx, my = at(0.32, .45)
    text('NO STEP', mx, my, 0.16, rot=-90 if side > 0 else 90, fill=(60, 64, 70))
    ex, ey = at(0.62, .42)
    # squadron emblem: ring with "Z"
    px, py = P(ex, ey); r = 0.42 / UV_S * R
    dc.ellipse([px - r, py - r, px + r, py + r], fill=(70, 76, 84)); dc.ellipse([px - r * .8, py - r * .8, px + r * .8, py + r * .8], fill=(150, 156, 164))
    text('Z', ex, ey, 0.55, rot=-90 if side > 0 else 90, fill=(70, 76, 84))
    # nav-light lens area and wingtip
    lx, ly = at(0.985, .55)
    px, py = P(lx, ly); r = 0.07 / UV_S * R
    dc.ellipse([px - r, py - r, px + r, py + r], fill=(200, 40, 40) if side > 0 else (40, 190, 80))
    # wing tail number
    tx, ty = at(0.8, .45)
    text('ÚL-01' if side > 0 else '52', tx, ty, 0.3, rot=-90 if side > 0 else 90, fill=(80, 86, 94))
for _ in surface(HSTAB, True, 5, le_band=0.0, te_band=0.0001, ctrl=(0.02, 0.98)):
    pass

# ---------- vertical tails, mapped into the free atlas corner ----------
for side, (dx, y0) in TAIL_UV.items():
    rle, rte, tle, tte = (VTAIL['rle'][0] + dx, y0), (VTAIL['rte'][0] + dx, y0), (VTAIL['tle'][0] + dx, y0 + VT_H), (VTAIL['tte'][0] + dx, y0 + VT_H)
    dc.polygon([P(*p) for p in (rle, tle, tte, rte)], fill=(132, 139, 147))
    poly([rle, tle, tte, rte], 2)
    def at(f, c):
        le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f)
        te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
        return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
    poly([at(0.05, .72), at(.95, .72), at(.95, 1), at(.05, 1)], 3, depth=64)        # rudder
    for i in range(1, 6):
        line(at(i / 6, .05), at(i / 6, .7), 1, c=(92, 98, 106), depth=22); rivets(at(i / 6, .06), at(i / 6, .69), step=.1)
    poly([at(.02, .3), at(.98, .3)], 1, closed=False, c=(92, 98, 106), depth=22)
    # tail art: stylised angel wing + number (Ústí — město andělů)
    mx, my = at(0.55, .42)
    text('01', mx, my - 0.55, 0.45, fill=(58, 62, 70))
    for k in range(5):
        px, py = P(mx - .5 + k * .22, my + .35 - k * .05); rr = (.12 + k * .03) / UV_S * R
        dc.ellipse([px - rr, py - rr * .45, px + rr, py + rr * .45], fill=(60 + k * 8, 66 + k * 8, 76 + k * 8))
    text('ÚSTÍ', mx, my + 0.15, 0.22, fill=(58, 62, 70))

# ---------- weathering: streaks along airflow + fine grain ----------
grain = (np.random.rand(R // 4, R // 4) * 255).astype(np.uint8)
g = Image.fromarray(grain).resize((R, R), Image.BILINEAR).filter(ImageFilter.GaussianBlur(1))
streak = Image.fromarray((np.random.rand(R // 32, 8) * 255).astype(np.uint8)).resize((R, R), Image.BICUBIC)
c = np.asarray(col).astype(np.float32)
c *= (0.94 + 0.12 * np.asarray(g, np.float32)[..., None] / 255) * (0.96 + 0.06 * np.asarray(streak, np.float32)[..., None] / 255)
col = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))

col = col.resize((W, W), Image.LANCZOS)
hgt = hgt.resize((W, W), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
h = np.asarray(hgt, np.float32) / 255.0
k = 5.0
dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k
dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
n = np.dstack([-dx, dy, np.ones_like(h)])
n /= np.linalg.norm(n, axis=2, keepdims=True)
nrm = Image.fromarray(((n * 0.5 + 0.5) * 255).astype(np.uint8))
os.makedirs(OUT, exist_ok=True)
col.save(f'{OUT}/jet_col.png'); nrm.save(f'{OUT}/jet_nrm.png')
print('tex ok')
