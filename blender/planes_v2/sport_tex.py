# "ANDĚL" livery — Ústí street style: matte black, neon-green hot-rod flames with pink outline, graffiti on the wings,
# checkered rudder. usage: python sport_tex.py <outdir>
import sys, os, math, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sport_def import *
from texlib import Canvas, FONT, FONT_GRAF
from PIL import ImageDraw

OUT = sys.argv[1]; random.seed(47)
S = ATLAS['scale']
C = Canvas(base=(24, 25, 29))
TOP = lambda x, y: C.PX((x * S, y * S))
SL = lambda x, z: C.PX((-x * S, ATLAS['side_z0'] + z * S))
SR = lambda x, z: C.PX((x * S, ATLAS['side_z1'] + z * S))
GREEN, GREEN2, PINK, WHITE, GREY = (57, 255, 20), (170, 255, 120), (255, 40, 160), (240, 240, 240), (62, 64, 70)

def flames(P, x_front, x_root, W_fn, zc_fn=lambda x: 0.0, n=5, L=2.2, seed=1):
    rnd = random.Random(seed)
    lens = [L * rnd.uniform(0.55, 1.0) for _ in range(n)]
    def outline(scale, grow):
        pts = []
        for i in range(121):
            t = -1 + 2 * i / 120
            ph = (t + 1) / 2 * n; k = min(n - 1, int(ph)); f = ph - k
            tip = (0.5 - 0.5 * math.cos(2 * math.pi * f)) ** 2.2
            x = x_root - lens[k] * scale * tip + 0.12 * math.sin(f * math.pi) * scale
            w = W_fn(x_root) * (1 + grow)
            pts.append((x, zc_fn(x) + t * w + 0.18 * tip * scale * (1 if k % 2 else -1)))
        return [(x_front + 0.02, zc_fn(x_front) - W_fn(x_front) * (1 + grow))] + pts + [(x_front + 0.02, zc_fn(x_front) + W_fn(x_front) * (1 + grow))]
    C.poly(P, outline(1.08, 0.04), fill=PINK)
    C.poly(P, outline(1.0, 0.0), fill=GREEN)
    C.poly(P, outline(0.5, -0.5), fill=(205, 255, 70))

# ---------------- fuselage: top view
xs = np.linspace(-3.45, 3.2, 200)
hw = lambda x: section(x)[0]
for frac in (0.45, 0.85):
    for s in (1, -1):
        C.polyline(TOP, [(x, s * hw(x) * frac) for x in xs], 1, GREY, 30)
for x in (2.6, 1.6, 0.6, -0.6, -1.8, -2.8):
    C.line(TOP, (x, -hw(x)), (x, hw(x)), 1, GREY, 30); C.rivets(TOP, (x, -hw(x) * .9), (x, hw(x) * .9), .07, .03, (48, 50, 56))
flames(TOP, 3.25, 3.0, lambda x: hw(x) * 0.95, n=5, L=3.3, seed=3)
# pink pinstripes along the spine
for s in (1, -1):
    C.polyline(TOP, [(x, s * (hw(x) * 0.25)) for x in np.linspace(-3.3, 0.2, 60)], 2, PINK, 0)
# cockpit sill
cx, cax, cw = (CANOPY['x0'] + CANOPY['x1']) / 2, (CANOPY['x0'] - CANOPY['x1']) / 2, CANOPY['width']
sill = [(cx + cax * math.cos(a), cw * 1.06 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 60)]
C.poly(TOP, sill, outline=(10, 10, 12), w=4, depth=60)

# ---------------- fuselage: sides
for P in (SL, SR):
    for x in (2.6, 1.6, 0.6, -0.6, -1.8, -2.8):
        h = section(x); C.line(P, (x, h[3] - h[2]), (x, h[3] + h[1]), 1, GREY, 30)
    flames(P, 3.25, 2.95, lambda x: (section(x)[1] + section(x)[2]) / 2 * 0.95, zc_fn=lambda x: section(x)[3], n=4, L=3.4, seed=8)
    C.polyline(P, [(x, section(x)[3] + 0.05) for x in np.linspace(-3.4, 1.2, 60)], 3, PINK, 0)
    C.text(P, REG, -1.75, 0.05, 0.22, fill=WHITE, outline=(0, 0, 0))
    # exhaust soot
    for i in range(30):
        C.line(P, (2.25 - i * 0.045, -0.3), (2.25 - i * 0.045, -0.05), 3, (int(40 + i), int(38 + i), int(36 + i)), 0)
    # fin: checkered rudder + big 47
    rle, rte, tle, tte = (VTAIL['rle'][0], VTAIL['rle'][2]), (VTAIL['rte'][0], VTAIL['rte'][2]), (VTAIL['tle'][0], VTAIL['tle'][2]), (VTAIL['tte'][0], VTAIL['tte'][2])
    C.poly(P, [rle, tle, tte, rte], fill=(24, 25, 29), outline=GREY, w=1, depth=25)
    def fat(f, c):
        le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f); te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
        return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
    N = 6
    for i in range(N):
        for j in range(3):
            c0, c1 = 0.55 + 0.15 * j, 0.55 + 0.15 * (j + 1)
            if (i + j) % 2 == 0:
                C.poly(P, [fat(i / N, c0), fat((i + 1) / N, c0), fat((i + 1) / N, c1), fat(i / N, c1)], fill=GREEN)
    C.line(P, fat(0.02, .55), fat(.98, .55), 2, (8, 8, 10), 60)
    mx, mz = fat(.45, .28)
    C.text(P, '47', mx, mz, 0.42, fill=PINK, outline=WHITE, font=FONT_GRAF)

# ---------------- wings
for s in (1, -1):
    rle, tle, tte, rte = [(x, s * y) for x, y in planform(WING)]
    def at(f, c):
        le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f); te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
        return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
    C.poly(TOP, [rle, tle, tte, rte], outline=GREY, w=1, depth=20)
    # neon wing-tip band + pink leading-edge stripe
    C.poly(TOP, [at(.9, 0), at(1, 0), at(1, 1), at(.9, 1)], fill=PINK)
    C.poly(TOP, [at(.86, 0), at(.9, 0), at(.9, 1), at(.86, 1)], fill=GREEN)
    C.poly(TOP, [at(0.04, 0), at(.86, 0), at(.86, .06), at(0.04, .06)], fill=GREEN)
    # ailerons (full span, aerobatic) + spar lines + rivets
    C.poly(TOP, [at(.08, .72), at(.98, .72), at(.98, 1), at(.08, 1)], outline=(8, 8, 10), w=2.5, depth=64)
    for c in (0.25, 0.5):
        C.line(TOP, at(.02, c), at(.98, c), 1, GREY, 20); C.rivets(TOP, at(.02, c), at(.98, c), .08, 0, (48, 50, 56))
    for i in range(1, 9):
        C.line(TOP, at(i / 9, .06), at(i / 9, .72), 1, GREY, 18)
    # graffiti
    gx, gy = at(.47, .42)
    word = 'ÚSTÍ' if s > 0 else 'ANDĚL'
    C.text(TOP, word, gx + 0.04, gy - s * 0.04, 0.78, rot=90 if s > 0 else -90, fill=(0, 0, 0), font=FONT_GRAF, skew=0.25)
    C.text(TOP, word, gx, gy, 0.78, rot=90 if s > 0 else -90, fill=GREEN, outline=PINK, ow=0.1, font=FONT_GRAF, skew=0.25)
    # angel halo tag near the root
    ax, ay = at(.13, .36); px, py = TOP(ax, ay); r = C.m(0.3) * S
    C.dc.ellipse([px - r * .45, py - r, px + r * .45, py + r], outline=(255, 230, 90), width=int(C.m(0.06) * S))
    C.dc.ellipse([px - r * .45 - 3, py - r - 3, px + r * .45 + 3, py + r + 3], outline=PINK, width=3)

# ---------------- horizontal stabiliser: sunburst stripes
for s in (1, -1):
    rle, tle, tte, rte = [(x, s * y) for x, y in planform(HSTAB)]
    C.poly(TOP, [rle, tle, tte, rte], outline=GREY, w=1, depth=20)
    for i in range(5):
        a = i / 5; b = a + 0.1
        C.poly(TOP, [(rle[0] + (tle[0] - rle[0]) * a, rle[1] + (tle[1] - rle[1]) * a), (rle[0] + (tle[0] - rle[0]) * b, rle[1] + (tle[1] - rle[1]) * b),
                     (rte[0] + (tte[0] - rte[0]) * b, rte[1] + (tte[1] - rte[1]) * b), (rte[0] + (tte[0] - rte[0]) * a, rte[1] + (tte[1] - rte[1]) * a)],
               fill=GREEN if i % 2 == 0 else PINK)
    C.line(TOP, (rle[0] - (rle[0] - rte[0]) * .65, rle[1]), (tle[0] - (tle[0] - tte[0]) * .6, tle[1]), 2.5, (8, 8, 10), 60)

C.weather(grain=0.05, streak=0.03, seed=47)
os.makedirs(OUT, exist_ok=True)
C.save(f'{OUT}/sport_col.png', f'{OUT}/sport_nrm.png')
print('tex ok')
