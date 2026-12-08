# Builds the "ANDĚL" aerobatic plane (game id: sport). Propeller is a separate node named "prop" (pivot at hub).
# usage: blender -b --factory-startup --python sport_build.py -- <texdir> <out.glb>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from lib import reset, mat, Builder, Atlas
from sport_def import *

argv = sys.argv[sys.argv.index('--') + 1:]; TEX, OUT = argv[0], argv[1]
reset()
M = {
    'skin': mat('Skin', metal=0.1, rough=0.6, tex=f'{TEX}/sport_col.png', nrm=f'{TEX}/sport_nrm.png'),
    'glass': mat('Glass', (0.12, 0.2, 0.25), metal=0.4, rough=0.04, alpha=0.3),
    'frame': mat('Frame', (0.05, 0.05, 0.06), rough=0.5),
    'chrome': mat('Chrome', (0.9, 0.9, 0.92), metal=1.0, rough=0.12),
    'pinkchrome': mat('PinkChrome', (1.0, 0.25, 0.65), metal=0.9, rough=0.2),
    'cockpit': mat('Cockpit', (0.05, 0.05, 0.06), rough=0.8),
    'seat': mat('SeatGreen', (0.15, 0.6, 0.08), rough=0.7),
    'helmet': mat('Helmet', (0.05, 0.05, 0.05), metal=0.3, rough=0.3),
    'visor': mat('VisorPink', (1.0, 0.2, 0.6), metal=0.8, rough=0.1),
    'suit': mat('Suit', (0.08, 0.08, 0.09), rough=0.85),
    'gauge': mat('Gauges', (0.9, 0.95, 0.85), emit=(0.6, 1.0, 0.4), estr=1.2),
    'panel': mat('Panel', (0.03, 0.03, 0.035), rough=0.7),
    'blade': mat('PropBlade', (0.04, 0.04, 0.045), rough=0.45),
    'tip': mat('PropTip', (0.25, 1.0, 0.08), emit=(0.25, 1.0, 0.08), estr=1.5),
    'tyre': mat('Tyre', (0.03, 0.03, 0.03), rough=0.9),
    'pant': mat('WheelPant', (0.22, 1.0, 0.08), rough=0.4),
    'intake': mat('Intake', (0.02, 0.02, 0.02), rough=0.9),
    'red': mat('NavRed', (1, .05, .05), emit=(1, .05, .03), estr=6), 'green': mat('NavGreen', (.05, 1, .2), emit=(.05, 1, .2), estr=6),
    'white': mat('NavWhite', (1, 1, 1), emit=(1, 1, 1), estr=5),
    'neon': mat('UnderNeon', (1.0, 0.15, 0.6), emit=(1.0, 0.15, 0.6), estr=4),
}
B = Builder(M, Atlas(**ATLAS))

# ---------------- fuselage with cockpit opening
NR = 48
xs = []; x = SECTIONS[0][0]
while x > SECTIONS[-1][0]: xs.append(x); x -= 0.06
xs.append(SECTIONS[-1][0])
rows = [[ring_point(x, 2 * math.pi * k / NR) for k in range(NR)] for x in xs]
cx, cax, cw = (CANOPY['x0'] + CANOPY['x1']) / 2, (CANOPY['x0'] - CANOPY['x1']) / 2, CANOPY['width']
def in_cockpit(q):
    p = [sum(v[k] for v in q) / 4 for k in range(3)]; fx = (p[0] - cx) / (cax * 0.9)
    return abs(fx) < 1 and abs(p[1]) < cw * 0.92 * math.sqrt(1 - fx * fx) and p[2] > 0.3
B.grid(rows, 'skin', flip=True, skip=in_cockpit)
B.cap(rows[-1], 'skin')
tub = []
for i in range(1, 14):
    fx = -1 + 2 * i / 14; x = cx + fx * cax * 0.9; w = cw * 0.92 * math.sqrt(1 - fx * fx)
    tub.append([(x, w * math.cos(a), 0.5 - 0.55 * math.sqrt(1 - fx * fx) * math.sin(a)) for a in [math.pi * k / 12 for k in range(13)]])
B.grid(tub, 'cockpit', closed_u=False)

# cowling front: lip + dark cooling intakes either side of the spinner
B.lathe([(0, 0.49), (0.05, 0.46), (0.03, 0.40), (-0.15, 0.38)], (SPIN_X, 0, 0), 'skin', seg=40)
B.lathe([(-0.15, 0.38), (-0.4, 0.36)], (SPIN_X, 0, 0), 'intake', seg=40); B.cap([(SPIN_X - 0.4, 0.36 * math.cos(2 * math.pi * k / 40), 0.36 * math.sin(2 * math.pi * k / 40)) for k in range(40)], 'intake')
for s in (1, -1):  # cylinder-head bumps + chrome exhaust stubs
    B.sphere((2.75, s * 0.5, 0.18), 0.16, 'skin', sc=(1.8, .5, .7))
    for i in range(3):
        B.lathe_axis([(0, 0.05), (0.22, 0.05), (0.22, 0.04)], (2.45 - i * 0.22, s * 0.5, -0.22), (0, s * 0.6, -0.8), 'chrome', seg=10, cap_end=True)

# spinner (chrome) — part of the propeller node so it spins
B.use('prop')
B.lathe([(0.0, 0.36), (0.12, 0.35), (0.3, 0.27), (0.45, 0.15), (0.55, 0.0)], (SPIN_X, 0, 0), 'chrome', seg=32)
B.cap([(SPIN_X, 0.36 * math.cos(2 * math.pi * k / 32), 0.36 * math.sin(2 * math.pi * k / 32)) for k in range(32)], 'chrome', flip=True)
for b in range(3):  # three twisted blades
    a0 = 2 * math.pi * b / 3; rows = []
    for i in range(13):
        r = 0.18 + (PROP_R - 0.18) * i / 12
        ch = 0.20 * (1 - 0.55 * (i / 12) ** 1.4) * (0.7 if i == 0 else 1)
        th = 0.035 * (1 - 0.6 * i / 12)
        pitch = math.radians(48 - 30 * i / 12)
        ring = []
        for k in range(10):
            ang = 2 * math.pi * k / 10
            u, v = ch / 2 * math.cos(ang), th / 2 * math.sin(ang)          # chord along tangent, thickness along x
            tx = -u * math.sin(pitch) + v * math.cos(pitch); tt = u * math.cos(pitch) + v * math.sin(pitch)
            ring.append((SPIN_X + 0.16 + tx, r * math.cos(a0) - tt * math.sin(a0), r * math.sin(a0) + tt * math.cos(a0)))
        rows.append(ring)
    B.grid(rows[:11], 'blade'); B.grid(rows[10:], 'tip')
    B.cap(rows[-1], 'tip')
B.use('body')

# ---------------- canopy: one-piece bubble + frame
crow = []
for i in range(25):
    fx = -1 + 2 * i / 24; x = cx + fx * cax; r = math.sqrt(max(0, 1 - fx * fx)) ** 0.75
    prof = r * (1 - 0.25 * max(0, fx))
    zb = section(x)[3] + section(x)[1] - 0.12
    crow.append([(x, cw * r * math.cos(a), zb + CANOPY['height'] * prof * math.sin(a)) for a in [math.pi * k / 20 for k in range(21)]])
B.grid(crow, 'glass', closed_u=False, flip=True, mode='top')
for s in (1, -1):
    rail = [(p[0], p[1] * 1.02, p[2]) for p in [row[0] if s > 0 else row[-1] for row in crow]]
    B.grid([rail, [(p[0], p[1], p[2] + 0.05) for p in rail]], 'frame', closed_u=False)
bow = crow[19]; B.grid([[(p[0] + .03, p[1] * 1.02, p[2] * 1.0 + .01) for p in bow], [(p[0] - .03, p[1] * 1.02, p[2] + .01) for p in bow]], 'frame', closed_u=False)

# ---------------- interior
zf = 0.05
B.box((cx - 0.35, 0, zf), (0.5, 0.48, 0.08), 'seat'); B.box((cx - 0.62, 0, zf + 0.35), (0.1, 0.48, 0.7), 'seat', rot_y=-0.35)
B.box((cx - 0.3, 0, zf + 0.33), (0.32, 0.4, 0.5), 'suit', rot_y=-0.3); B.box((cx + 0.15, 0, zf + 0.08), (0.6, 0.3, 0.14), 'suit')
B.sphere((cx - 0.3, 0, zf + 0.72), 0.135, 'helmet', sc=(1.1, 1, 1.05)); B.sphere((cx - 0.2, 0, zf + 0.7), 0.115, 'visor', sc=(.55, 1, .6))
for s in (1, -1): B.box((cx - 0.05, s * 0.23, zf + 0.3), (0.38, 0.08, 0.08), 'suit', rot_y=0.5)
ip = cx + cax * 0.7
B.box((ip, 0, 0.42), (0.06, 0.66, 0.26), 'panel', rot_y=0.3)
for dy in (-0.22, -0.11, 0, 0.11, 0.22):
    for dz in (0.47, 0.37):
        B.lathe([(0, 0), (0, 0.04), (-0.01, 0.04)], (ip - 0.04 - (dz - .4) * .3, dy, dz), 'gauge', seg=10)
B.box((cx + 0.15, 0, 0.25), (0.03, 0.03, 0.28), 'panel')

# ---------------- wing, tail
wings = B.lifting(WING, nspan=10)
B.lifting(HSTAB, nspan=6)
B.lifting(VTAIL, mirror=False, nspan=8, mode='auto')
for side, rle, rte, tle, tte, nrm in wings:
    tip = tle.lerp(tte, 0.3)
    B.sphere((tip.x, tip.y + side * 0.03, tip.z), 0.05, 'red' if side > 0 else 'green', seg=10, rings=6)
    B.box((tle.lerp(tte, .6).x, tip.y + side * 0.02, tip.z), (0.3, 0.02, 0.03), 'white')         # strobe
    # aileron spade (aerobatic counter-balance)
    sp = rte.lerp(tte, 0.62)
    B.box((sp.x - 0.05, sp.y, sp.z - 0.32), (0.28, 0.02, 0.2), 'frame')
    B.box((sp.x + 0.05, sp.y, sp.z - 0.16), (0.04, 0.02, 0.32), 'frame')
B.sphere((VTAIL['tte'][0] - 0.03, 0, VTAIL['tte'][2] - 0.1), 0.04, 'white', seg=8, rings=6)
# smoke-system pipe and antenna
B.lathe([(0, 0.035), (0.35, 0.035)], (-3.75, 0, 0.12), 'chrome', seg=10, cap_end=True)
B.box((-1.6, 0, 0.48), (0.18, 0.015, 0.22), 'frame', rot_y=0.4)

# ---------------- landing gear: spring legs + neon wheel pants + tailwheel
for s in (1, -1):
    top = Vector((1.35, s * 0.32, -0.45)); bot = Vector((1.45, s * 1.05, -1.15))
    d = (bot - top); n = 8
    B.grid([[tuple(top.lerp(bot, i / n) + Vector((dx, 0, dz))) for dx, dz in ((.09, .02), (-.09, .02), (-.09, -.02), (.09, -.02))] for i in range(n + 1)], 'chrome', smooth=False)
    B.sphere((bot.x - 0.05, bot.y, bot.z - 0.08), 0.36, 'pant', sc=(1.0, 0.26, 0.38))
    B.lathe_axis([(-0.06, 0.0), (-0.06, 0.24), (0.06, 0.24), (0.06, 0.0)], (bot.x, bot.y, bot.z - 0.13), (0, 1, 0), 'tyre', seg=16)
B.box((-3.25, 0, -0.22), (0.25, 0.04, 0.12), 'chrome', rot_y=0.5)
B.lathe_axis([(-0.03, 0), (-0.03, 0.08), (0.03, 0.08), (0.03, 0)], (-3.37, 0, -0.32), (0, 1, 0), 'tyre', seg=12)
# under-belly neon strip (Ústí style)
B.box((0.2, 0, -0.56), (2.6, 0.06, 0.02), 'neon')

B.export(OUT, origins={'prop': (SPIN_X, 0, 0)})
