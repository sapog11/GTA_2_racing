# "KONCEPT Z" livery — Ústí street style: matte graphite stealth skin, purple neon lightning, huge chrome Z on the spine,
# graffiti on the wings, hazard chevrons, Z roundels. Two atlases: body (koncept_body_*) and wing (koncept_wing_*).
# usage: python koncept_tex.py <outdir>
import sys, os, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from koncept_def import *
from texlib import Canvas, FONT, FONT_GRAF

OUT = sys.argv[1]; random.seed(7)
BASE, PANEL, DARK = (30, 31, 37), (58, 60, 70), (12, 12, 15)
PU, PU2, PINK, WHITE, YEL, CYAN = (150, 40, 255), (205, 140, 255), (255, 50, 190), (236, 236, 240), (255, 205, 20), (60, 230, 255)

def lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

def zshape(cx, cy, h, w, th, rot=0.0):
    """Z letter polygon (metres), centred, height h (along x), width w (along y), stroke th."""
    pts = [(h / 2, w / 2), (h / 2, -w / 2), (h / 2 - th, -w / 2), (-h / 2 + th, w / 2 - th * 0.2) , (-h / 2 + th, w / 2),
           (-h / 2, w / 2), (-h / 2, -w / 2), (-h / 2 + th, -w / 2), (h / 2 - th, -w / 2 + th * 0.2), (h / 2 - th, w / 2)]
    # reorder as a proper Z outline: top bar, diagonal, bottom bar
    P = [(h / 2, w / 2), (h / 2, -w / 2), (h / 2 - th, -w / 2), (-h / 2 + th, w / 2 - th * 1.4), (-h / 2 + th, -w / 2),
         (-h / 2, -w / 2), (-h / 2, w / 2), (-h / 2 + th, w / 2), (h / 2 - th, -w / 2 + th * 1.4), (h / 2 - th, w / 2)]
    c, s = math.cos(rot), math.sin(rot)
    return [(cx + x * c - y * s, cy + x * s + y * c) for x, y in P]

def lightning(C, P, x0, x1, zc_fn, amp, w, col, glow, seed=1, n=9):
    rnd = random.Random(seed); xs = np.linspace(x0, x1, n); pts = []
    for i, x in enumerate(xs):
        pts.append((x, zc_fn(x) + (amp * (1 if i % 2 else -1) * rnd.uniform(0.4, 1.0) if 0 < i < n - 1 else 0)))
    C.polyline(P, pts, w * 2.4, glow, 0); C.polyline(P, pts, w, col, 0)

# ================================================= body + nacelles + fins
A = BODY_ATLAS; s = A['scale']; xo = A['x_off']
C = Canvas(base=BASE)
TOP = lambda x, y: C.PX(((x - xo) * s, y * s))
SL = lambda x, z: C.PX((-(x - xo) * s, A['side_z0'] + z * s))
SR = lambda x, z: C.PX(((x - xo) * s, A['side_z1'] + z * s))
xs = np.linspace(-4.0, 8.3, 240)
hw = lambda x: section(x)[0]

# --- top: panel lines, rivets, access hatches
for x in np.arange(7.4, -4.0, -0.75):
    C.line(TOP, (x, -hw(x)), (x, hw(x)), 1, PANEL, 32); C.rivets(TOP, (x, -hw(x) * .95), (x, hw(x) * .95), .07, .035, (46, 47, 55))
for f in (0.3, 0.62, 0.9):
    for sg in (1, -1): C.polyline(TOP, [(x, sg * hw(x) * f) for x in xs[4:]], 1, PANEL, 26)
for (x, y, a, b) in [(6.2, 0.0, 0.5, 0.3), (-1.0, 0.55, 0.6, 0.35), (-1.0, -0.55, 0.6, 0.35), (-3.2, 0.0, 0.5, 0.5)]:
    C.poly(TOP, [(x + a / 2, y + b / 2), (x - a / 2, y + b / 2), (x - a / 2, y - b / 2), (x + a / 2, y - b / 2)], outline=(18, 18, 22), w=2, depth=55)
# canopy sill shadow
cx, cax, cw = (CANOPY['x0'] + CANOPY['x1']) / 2, (CANOPY['x0'] - CANOPY['x1']) / 2, CANOPY['width']
C.poly(TOP, [(cx + cax * 1.04 * math.cos(a), cw * 1.1 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 64)], outline=DARK, w=5, depth=70)
# twin neon spine stripes nose -> tail
for sg in (1, -1):
    C.polyline(TOP, [(x, sg * (0.14 + 0.06 * max(0, 5 - x) / 9)) for x in np.linspace(-3.9, 1.6, 40)], 7, (70, 18, 130), 0)
    C.polyline(TOP, [(x, sg * (0.14 + 0.06 * max(0, 5 - x) / 9)) for x in np.linspace(-3.9, 1.6, 40)], 3, PU2, 0)
    C.polyline(TOP, [(x, sg * hw(x) * 0.55) for x in np.linspace(5.2, 8.0, 30)], 3, PU, 0)
# huge chrome Z on the spine between the engines
C.poly(TOP, zshape(-1.6, 0.0, 2.1, 1.25, 0.36), fill=(10, 10, 12))
C.poly(TOP, zshape(-1.55, 0.0, 2.1, 1.25, 0.36), fill=PU, outline=WHITE, w=4, depth=-25)
C.poly(TOP, zshape(-1.55, 0.0, 1.7, 0.95, 0.18), fill=PU2)
C.text(TOP, 'KONCEPT', 1.1, 0.0, 0.2, rot=90, fill=WHITE)
# nacelle tops: hazard chevrons at the intake, panel rings, NO STEP
for sg in (1, -1):
    y = sg * ENG_Y
    for i in range(6):
        x0 = ENG_X0 - 0.05 - i * 0.12
        C.poly(TOP, [(x0, y - 0.55), (x0 - 0.06, y - 0.55), (x0 - 0.06, y + 0.55), (x0, y + 0.55)], fill=YEL if i % 2 == 0 else DARK)
    for x in np.arange(0.4, -3.8, -0.6):
        C.line(TOP, (x, y - 0.7), (x, y + 0.7), 1, PANEL, 30); C.rivets(TOP, (x, y - 0.66), (x, y + 0.66), .06, .03, (46, 47, 55))
    C.text(TOP, 'NO STEP', -2.6, y, 0.12, rot=90, fill=YEL)
    lightning(C, TOP, 0.2, -3.6, lambda x: y, 0.18, 3, PU2, (70, 18, 130), seed=3 + sg)

# --- sides: chine lightning, nose art, fins
for P in (SL, SR):
    for x in np.arange(7.4, -4.0, -0.75):
        h = section(x); C.line(P, (x, h[3] - h[2]), (x, h[3] + h[1]), 1, PANEL, 30)
    C.polyline(P, [(x, section(x)[3] + 0.02) for x in xs], 2, PANEL, 40)          # chine line
    lightning(C, P, 8.0, -3.9, lambda x: section(x)[3] - 0.06, 0.12, 4, PU2, (80, 20, 150), seed=11, n=15)
    C.text(P, 'Z-01', 6.3, 0.08, 0.3, fill=WHITE, outline=PU, ow=0.12, font=FONT_GRAF, skew=0.2)
    C.text(P, REG, -1.0, -0.12, 0.15, fill=(180, 180, 190))
    C.text(P, 'ÚSTÍ', 0.8, 0.1, 0.32, fill=PU2, outline=(0, 0, 0), ow=0.1, font=FONT_GRAF, skew=0.25)
    # rescue arrow + ejection triangle under the canopy
    C.poly(P, [(4.3, 0.42), (4.0, 0.56), (4.0, 0.28)], fill=YEL)
    C.text(P, 'RESCUE', 3.6, 0.42, 0.08, fill=YEL)
    # nacelle sides
    for x in np.arange(0.6, -3.8, -0.6):
        C.line(P, (x, ENG_Z - 0.6), (x, ENG_Z + 0.6), 1, PANEL, 30)
    # fin: dark, neon edge, big Z, checker tip, angel tag
    v = VTAIL
    rle, rte, tle, tte = (v['rle'][0], v['rle'][2]), (v['rte'][0], v['rte'][2]), (v['tle'][0], v['tle'][2]), (v['tte'][0], v['tte'][2])
    C.poly(P, [rle, tle, tte, rte], fill=(24, 24, 30), outline=PANEL, w=1, depth=25)
    def fat(f, c): return lerp(lerp(rle, tle, f), lerp(rte, tte, f), c)
    C.poly(P, [fat(0, 0), fat(1, 0), fat(1, .07), fat(0, .07)], fill=PU)
    for i in range(8):
        for j in range(2):
            if (i + j) % 2 == 0:
                C.poly(P, [fat(.86 + j * .07, i / 8), fat(.86 + (j + 1) * .07, i / 8), fat(.86 + (j + 1) * .07, (i + 1) / 8), fat(.86 + j * .07, (i + 1) / 8)], fill=WHITE)
    C.poly(P, [fat(.05, .78), fat(.84, .78), fat(.84, 1), fat(.05, 1)], outline=DARK, w=2.5, depth=60)   # rudder
    zx, zz = fat(.42, .42)
    C.text(P, 'Z', zx, zz, 1.25, fill=PU, outline=WHITE, ow=0.06, font=FONT_GRAF, skew=0.2)
    ax_, az_ = fat(.72, .35)
    C.text(P, 'ÚL', ax_, az_, 0.22, fill=WHITE, font=FONT_GRAF)

C.weather(grain=0.05, streak=0.025, seed=11)
os.makedirs(OUT, exist_ok=True)
C.save(f'{OUT}/koncept_body_col.png', f'{OUT}/koncept_body_nrm.png')

# ================================================= delta wing
A = WING_ATLAS; s = A['scale']; xo = A['x_off']
C = Canvas(base=BASE)
TOP = lambda x, y: C.PX(((x - xo) * s, y * s))
for sg in (1, -1):
    rle, tle, tte, rte = [(x, sg * y) for x, y in planform(WING)]
    def at(f, c): return lerp(lerp(rle, tle, f), lerp(rte, tte, f), c)
    C.poly(TOP, [rle, tle, tte, rte], outline=PANEL, w=1, depth=20)
    # spars, ribs, rivets
    for c in (0.18, 0.4, 0.62):
        C.line(TOP, at(0, c), at(1, c), 1, PANEL, 26); C.rivets(TOP, at(0, c), at(1, c), .08, .0, (46, 47, 55))
    for i in range(1, 12):
        C.line(TOP, at(i / 12, 0.04), at(i / 12, 0.8), 1, PANEL, 20)
    # elevons (2 per side) + split-brake at the tip
    for f0, f1 in ((0.12, 0.5), (0.52, 0.9)):
        C.poly(TOP, [at(f0, .8), at(f1, .8), at(f1, 1), at(f0, 1)], outline=DARK, w=2.5, depth=64)
    C.poly(TOP, [at(.91, .7), at(1, .7), at(1, 1), at(.91, 1)], outline=DARK, w=2, depth=60)
    # leading edge neon band (purple -> pink)
    for i in range(20):
        f0, f1 = i / 20, (i + 1) / 20; k = i / 19
        col = tuple(int(PU[j] + (PINK[j] - PU[j]) * k) for j in range(3))
        C.poly(TOP, [at(f0, 0), at(f1, 0), at(f1, .05), at(f0, .05)], fill=col)
    # tribal purple flames licking back from the leading edge
    rnd = random.Random(5 + sg)
    for i in range(9):
        f = 0.08 + i * 0.09; L = rnd.uniform(0.22, 0.38)
        C.poly(TOP, [at(f - .035, .05), at(f + .035, .05), at(f + .05, L * .6), at(f + .02, L)], fill=(95, 25, 170))
        C.poly(TOP, [at(f - .015, .05), at(f + .02, .05), at(f + .03, L * .5), at(f + .015, L * .75)], fill=PU2)
    # hazard wing-tip
    for i in range(10):
        C.poly(TOP, [at(.955, i / 10), at(1, i / 10), at(1, (i + 1) / 10), at(.955, (i + 1) / 10)], fill=YEL if i % 2 == 0 else DARK)
    # Z roundel
    rx, ry = at(.74, .42); px, py = TOP(rx, ry); r = C.m(0.62 * s)
    C.dc.ellipse([px - r, py - r, px + r, py + r], fill=WHITE); r2 = r * 0.86
    C.dc.ellipse([px - r2, py - r2, px + r2, py + r2], fill=PU)
    C.text(TOP, 'Z', rx, ry, 0.9, rot=90 if sg > 0 else -90, fill=WHITE, font=FONT_GRAF)
    # graffiti words along the span
    gx, gy = at(.42, .5)
    word = 'ÚSTÍ' if sg > 0 else 'MĚSTO ANDĚLŮ'
    size = 1.0 if sg > 0 else 0.62
    C.text(TOP, word, gx + 0.05, gy - sg * 0.05, size, rot=90 if sg > 0 else -90, fill=(0, 0, 0), font=FONT_GRAF, skew=0.25)
    C.text(TOP, word, gx, gy, size, rot=90 if sg > 0 else -90, fill=PU2, outline=PINK, ow=0.1, font=FONT_GRAF, skew=0.25)
    # angel halo tag near the root
    hx, hy = at(.1, .55); px, py = TOP(hx, hy); r = C.m(0.35 * s)
    C.dc.ellipse([px - r * .45, py - r, px + r * .45, py + r], outline=(255, 225, 90), width=int(C.m(0.07 * s)))
    C.dc.ellipse([px - r * .45 - 3, py - r - 3, px + r * .45 + 3, py + r + 3], outline=PINK, width=3)
    # walkway outline near the root
    C.poly(TOP, [at(0.0, .25), at(.08, .25), at(.08, .6), at(0.0, .6)], outline=(90, 92, 100), w=1.5, depth=0)

C.weather(grain=0.05, streak=0.025, seed=12)
C.save(f'{OUT}/koncept_wing_col.png', f'{OUT}/koncept_wing_nrm.png')
print('tex ok')
