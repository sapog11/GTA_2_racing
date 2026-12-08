# Su-7B texture atlas: natural metal with per-panel tone variation, panel seams, rivets, red stars, bort number.
# usage: python su7_tex.py <outdir>
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from su7_def import *

OUT = sys.argv[1]
W = 2048; SS = 2; R = W * SS
random.seed(3); np.random.seed(3)
FONT = 'C:/Windows/Fonts/arialbd.ttf'

col = Image.new('RGB', (R, R), (168, 172, 176)); hgt = Image.new('L', (R, R), 128)
dc = ImageDraw.Draw(col); dh = ImageDraw.Draw(hgt)
def PX(a): return ((a[0] + 10) / 20 * R, (1 - (a[1] + 10) / 20) * R)
TOP = lambda x, y: PX(A_top(x, y))
SL = lambda x, z: PX(A_side(x, z, 1))
SR = lambda x, z: PX(A_side(x, z, -1))
VIEWS = [TOP, SL, SR]

def tone():
    b = random.randint(166, 184); t = random.randint(-3, 3)
    return (b + t, b + 2, b + 5 - t)

def panel(P, pts, fill=True):
    q = [P(*p) for p in pts]
    if fill: dc.polygon(q, fill=tone())
    dc.line(q + [q[0]], fill=(78, 80, 84), width=2 * SS)
    dh.line(q + [q[0]], fill=88, width=2 * SS + 1)

def line(P, a, b, w=2, c=(78, 80, 84), d=40):
    dc.line([P(*a), P(*b)], fill=c, width=w * SS); dh.line([P(*a), P(*b)], fill=128 - d, width=w * SS + 1)

def rivets(P, a, b, step=0.09, off=0.04):
    ax, ay = a; bx, by = b; L = math.hypot(bx - ax, by - ay)
    if L < 1e-6: return
    nx, ny = -(by - ay) / L * off, (bx - ax) / L * off
    n = max(2, int(L / step))
    for i in range(1, n):
        t = i / n; px, py = P(ax + (bx - ax) * t + nx, ay + (by - ay) * t + ny); r = 1.5 * SS
        dc.ellipse([px - r, py - r, px + r, py + r], fill=(132, 135, 139)); dh.ellipse([px - r, py - r, px + r, py + r], fill=148)

def star(P, cx, cy, r, rot=0):
    def pts(rr):
        out = []
        for k in range(10):
            a = math.radians(90 + rot) + k * math.pi / 5
            q = rr if k % 2 == 0 else rr * 0.382
            out.append(P(cx + q * math.cos(a), cy + q * math.sin(a)))
        return out
    dc.polygon(pts(r * 1.22), fill=(196, 24, 30))       # thin red outline
    dc.polygon(pts(r * 1.12), fill=(240, 240, 236))     # white border
    dc.polygon(pts(r), fill=(200, 18, 26))              # red star
    # shading split (classic two-tone star)
    for k in range(5):
        a = math.radians(90 + rot) + k * 2 * math.pi / 5
        b = a + math.pi / 5
        dc.polygon([P(cx, cy), P(cx + r * math.cos(a), cy + r * math.sin(a)), P(cx + r * .382 * math.cos(b), cy + r * .382 * math.sin(b))], fill=(168, 12, 20))

def text(P, s, x, y, size, rot=0, fill=(200, 20, 28), outline=None):
    px, py = P(x, y); px2, _ = P(x + size, y); hpx = abs(px2 - px) or size / 20 * R
    f = ImageFont.truetype(FONT, int(hpx))
    tw = int(f.getlength(s)) + 60; th = int(hpx * 1.7)
    m = Image.new('L', (tw, th), 0); d = ImageDraw.Draw(m)
    if outline:
        mo = Image.new('L', (tw, th), 0); ImageDraw.Draw(mo).text((tw / 2, th / 2), s, font=f, fill=255, anchor='mm', stroke_width=int(hpx * .08))
        mo = mo.rotate(rot, expand=True)
        col.paste(Image.new('RGB', mo.size, outline), (int(px - mo.width / 2), int(py - mo.height / 2)), mo)
    d.text((tw / 2, th / 2), s, font=f, fill=255, anchor='mm'); m = m.rotate(rot, expand=True)
    col.paste(Image.new('RGB', m.size, fill), (int(px - m.width / 2), int(py - m.height / 2)), m)

FR = [8.4, 7.75, 7.0, 6.2, 5.4, 4.6, 2.25, 1.4, 0.4, -0.6, -1.6, -2.6, -3.6, -4.6, -5.6, -6.6, -7.4, -8.1]
# ---------------- fuselage, top view (also used for the underside)
for a, b in zip(FR, FR[1:]):
    for lo, hi in ((-1, -.66), (-.66, -.3), (-.3, .3), (.3, .66), (.66, 1)):
        panel(TOP, [(a, fus_r(a) * lo), (a, fus_r(a) * hi), (b, fus_r(b) * hi), (b, fus_r(b) * lo)])
    for s in (1, -1):
        rivets(TOP, (a, s * fus_r(a) * .66), (b, s * fus_r(b) * .66), off=0)
    rivets(TOP, (a, -fus_r(a)), (a, fus_r(a)), off=0.035)
# ---------------- fuselage sides (z range covers fuselage + spine), both sides
for P in (SL, SR):
    for a, b in zip(FR, FR[1:]):
        zs = [-1.0, -0.45, 0.0, 0.45, 1.3]
        for lo, hi in zip(zs, zs[1:]):
            panel(P, [(a, lo), (a, hi), (b, hi), (b, lo)])
        rivets(P, (a, -0.9), (a, 1.1), off=0.035)
    for z in (-0.45, 0.0, 0.45):
        rivets(P, (8.4, z), (-8.1, z), off=0.035)
    # air brakes (four petals on rear fuselage)
    for z0 in (0.12, -0.62):
        panel(P, [(-5.15, z0), (-5.15, z0 + .45), (-6.15, z0 + .45), (-6.15, z0)], fill=False)
        line(P, (-5.2, z0 + .22), (-6.1, z0 + .22), 1, d=20)
    # cockpit boarding step, hatches, intake-duct joints
    for (x, z, w, h) in [(6.5, -.2, .35, .3), (5.2, .25, .5, .25), (1.0, -.3, .6, .35), (-0.9, .3, .4, .25),
                         (-2.9, -.25, .55, .3), (-4.2, .35, .35, .25), (-7.0, -.15, .4, .3)]:
        panel(P, [(x - w / 2, z - h / 2), (x + w / 2, z - h / 2), (x + w / 2, z + h / 2), (x - w / 2, z + h / 2)], fill=False)
    # exhaust-heat discoloration (blued / straw) on rear fuselage
    for i in range(60):
        x = -7.0 - i * 0.018
        c = (int(150 - i * .6), int(140 - i * .5), int(120 + i * .25))
        dc.line([P(x, -0.9), P(x, 0.95)], fill=c, width=int(0.02 / 20 * R) + 2)
    # bort number on the nose (red, white outline) + inscription
    text(P, BORT, 6.0, -0.05, 0.72, fill=(205, 22, 28), outline=(245, 245, 240))
    text(P, 'НЕ СТУПАТЬ', 1.6, 0.62, 0.11, fill=(90, 92, 96))
    # fin
    rle, tle, tte, rte = (FIN['rle'][0], FIN['rle'][2]), (FIN['tle'][0], FIN['tle'][2]), (FIN['tte'][0], FIN['tte'][2]), (FIN['rte'][0], FIN['rte'][2])
    q = [P(*p) for p in (rle, tle, tte, rte)]; dc.polygon(q, fill=(176, 179, 183))
    def fat(f, c):
        le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f)
        te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
        return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
    for i in range(6):
        f0, f1 = i / 6, (i + 1) / 6
        for c0, c1 in ((0, .35), (.35, .7)):
            panel(P, [fat(f0, c0), fat(f1, c0), fat(f1, c1), fat(f0, c1)])
        rivets(P, fat(f0, .02), fat(f0, .68), off=0)
    panel(P, [fat(0.08, .72), fat(.92, .72), fat(.92, 1), fat(0.08, 1)])                       # rudder
    line(P, fat(.08, .72), fat(.92, .72), 3, d=60)
    star(P, *fat(.5, .42), 0.55)
    # fin tip dielectric cap
    dc.polygon([P(*fat(.93, 0)), P(*tle), P(*tte), P(*fat(.93, 1))], fill=(70, 74, 70))

# ---------------- wing + stabilizer (top view; the underside shares it)
def surf(d, n_rib, flap=None, ail=None, st=True):
    for s in (1, -1):
        rle, tle, tte, rte = [(x, s * y) for x, y in planform(d)]
        def at(f, c):
            le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f)
            te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
            return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
        cs = [0, .15, .4, .7, 1]
        for i in range(n_rib):
            f0, f1 = i / n_rib, (i + 1) / n_rib
            for c0, c1 in zip(cs, cs[1:]):
                panel(TOP, [at(f0, c0), at(f1, c0), at(f1, c1), at(f0, c1)])
            rivets(TOP, at(f0, .02), at(f0, .98), off=0.03)
        for c in cs[1:-1]:
            rivets(TOP, at(.01, c), at(.99, c), off=0)
        if flap:
            panel(TOP, [at(flap[0], .74), at(flap[1], .74), at(flap[1], 1), at(flap[0], 1)], fill=False)
            line(TOP, at(flap[0], .74), at(flap[1], .74), 3, d=64)
        if ail:
            panel(TOP, [at(ail[0], .72), at(ail[1], .72), at(ail[1], 1), at(ail[0], 1)], fill=False)
            line(TOP, at(ail[0], .72), at(ail[1], .72), 3, d=64)
        yield s, at

for s, at in surf(WING, 7, flap=(0.02, 0.5), ail=(0.52, 0.96)):
    star(TOP, *at(.8, .45), 0.42, rot=0 if s > 0 else 180)
    for f in FENCES:
        line(TOP, at(f, -0.02), at(f, 1.0), 4, c=(95, 98, 102), d=10)
    text(TOP, 'НЕ СТУПАТЬ', *at(.18, .45), 0.11, rot=-90 if s > 0 else 90, fill=(90, 92, 96))
for _ in surf(STAB, 4):
    pass
# gun ports at wing roots
for s in (1, -1):
    px, py = TOP(1.6, s * 0.85); r = 0.07 / 20 * R
    dc.ellipse([px - r, py - r, px + r, py + r], fill=(40, 40, 42))

# ---------------- weathering
g = Image.fromarray((np.random.rand(R // 4, R // 4) * 255).astype(np.uint8)).resize((R, R), Image.BILINEAR)
streak = Image.fromarray((np.random.rand(R // 24, 6) * 255).astype(np.uint8)).resize((R, R), Image.BICUBIC)
c = np.asarray(col).astype(np.float32)
c *= (0.95 + 0.08 * np.asarray(g, np.float32)[..., None] / 255) * (0.95 + 0.07 * np.asarray(streak, np.float32)[..., None] / 255)
col = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((W, W), Image.LANCZOS)
hgt = hgt.resize((W, W), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
h = np.asarray(hgt, np.float32) / 255.0; k = 5.0
dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
os.makedirs(OUT, exist_ok=True)
col.save(f'{OUT}/su7_col.png'); Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(f'{OUT}/su7_nrm.png')
print('tex ok')
