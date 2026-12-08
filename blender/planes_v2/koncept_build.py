# Builds "KONCEPT Z" (game id: koncept): stealth delta, full glass cockpit with pilot, glowing purple engines,
# laser emitter. usage: blender -b --factory-startup --python koncept_build.py -- <texdir> <out.glb>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from lib import reset, mat, Builder, Atlas
from koncept_def import *

argv = sys.argv[sys.argv.index('--') + 1:]; TEX, OUT = argv[0], argv[1]
reset()
PU = (0.58, 0.12, 1.0)
M = {
    'skin': mat('BodySkin', metal=0.35, rough=0.5, tex=f'{TEX}/koncept_body_col.png', nrm=f'{TEX}/koncept_body_nrm.png'),
    'wskin': mat('WingSkin', metal=0.35, rough=0.5, tex=f'{TEX}/koncept_wing_col.png', nrm=f'{TEX}/koncept_wing_nrm.png'),
    'glass': mat('CanopyGlass', (0.35, 0.18, 0.5), metal=0.7, rough=0.03, alpha=0.35),
    'frame': mat('CanopyFrame', (0.06, 0.06, 0.07), metal=0.5, rough=0.4),
    'neon': mat('NeonPurple', PU, emit=PU, estr=5),
    'pink': mat('NeonPink', (1, .2, .75), emit=(1, .2, .75), estr=4),
    'cyan': mat('NeonCyan', (.2, .9, 1), emit=(.2, .9, 1), estr=4),
    'tub': mat('CockpitTub', (0.04, 0.04, 0.05), rough=0.75),
    'carbon': mat('Carbon', (0.07, 0.07, 0.08), metal=0.4, rough=0.35),
    'leather': mat('SeatLeather', (0.09, 0.03, 0.14), rough=0.6),
    'yellow': mat('EjectHandle', (0.95, 0.75, 0.05), rough=0.45),
    'suit': mat('FlightSuit', (0.05, 0.05, 0.06), rough=0.85),
    'helmet': mat('Helmet', (0.03, 0.03, 0.035), metal=0.6, rough=0.2),
    'visor': mat('Visor', (0.6, 0.2, 1.0), metal=0.9, rough=0.05),
    'scr1': mat('ScreenPurple', (0.1, 0.02, 0.2), emit=(0.55, 0.2, 1.0), estr=2.5),
    'scr2': mat('ScreenCyan', (0.02, 0.1, 0.12), emit=(0.15, 0.85, 1.0), estr=2.5),
    'scr3': mat('ScreenAmber', (0.1, 0.05, 0.0), emit=(1.0, 0.55, 0.1), estr=2.0),
    'hud': mat('HUDGlass', (0.4, 0.9, 1.0), emit=(0.3, 0.9, 1.0), estr=0.8, alpha=0.22),
    'button': mat('Buttons', (0.2, 0.2, 0.2), emit=(0.9, 0.9, 1.0), estr=1.2),
    'intake': mat('IntakeDark', (0.015, 0.015, 0.02), rough=0.9),
    'fan': mat('FanBlades', (0.1, 0.1, 0.12), metal=0.85, rough=0.3),
    'noz': mat('NozzleMetal', (0.12, 0.11, 0.13), metal=0.95, rough=0.3),
    'chrome': mat('Chrome', (0.9, 0.9, 0.95), metal=1.0, rough=0.1),
    'glow': mat('EngineGlow', PU, emit=(0.75, 0.3, 1.0), estr=8),
    'lens': mat('LaserLens', (1, .6, 1), emit=(0.9, 0.4, 1.0), estr=10),
    'red': mat('NavRed', (1, .05, .05), emit=(1, .05, .03), estr=6), 'green': mat('NavGreen', (.05, 1, .2), emit=(.05, 1, .2), estr=6),
    'white': mat('NavWhite', (1, 1, 1), emit=(1, 1, 1), estr=6),
    'form': mat('FormationStrip', (.4, 1, .5), emit=(.4, 1, .5), estr=2.5),
}
BA, WA = Atlas(**BODY_ATLAS), Atlas(**WING_ATLAS)
B = Builder(M, BA, atlases={'skin': BA, 'wskin': WA})

# ======================= fuselage / centre body, cockpit cut-out
NR = 56
xs = []; x = SECTIONS[0][0]
while x > SECTIONS[-1][0]: xs.append(x); x -= 0.08
xs.append(SECTIONS[-1][0])
rows = [[ring_point(x, 2 * math.pi * k / NR) for k in range(NR)] for x in xs]
cx, cax, cw = (CANOPY['x0'] + CANOPY['x1']) / 2, (CANOPY['x0'] - CANOPY['x1']) / 2, CANOPY['width']
def in_cockpit(q):
    p = [sum(v[k] for v in q) / 4 for k in range(3)]; fx = (p[0] - cx) / (cax * 0.92)
    return abs(fx) < 1 and abs(p[1]) < cw * 0.9 * math.sqrt(1 - fx * fx) and p[2] > 0.35
B.grid(rows, 'skin', flip=True, skip=in_cockpit)
B.cap(rows[-1], 'skin')
# tail closure: dark recessed plate between the nozzles
B.box((-4.02, 0, 0.05), (0.05, 2.2, 0.45), 'noz')
# cockpit tub
tub = []
for i in range(1, 16):
    fx = -1 + 2 * i / 16; x = cx + fx * cax * 0.92; w = cw * 0.9 * math.sqrt(1 - fx * fx)
    tub.append([(x, w * math.cos(a), 0.62 - 0.75 * math.sqrt(1 - fx * fx) * math.sin(a)) for a in [math.pi * k / 14 for k in range(15)]])
B.grid(tub, 'tub', closed_u=False)

# ======================= canopy: one-piece tinted bubble, frame, neon sill
crow = []
for i in range(29):
    fx = -1 + 2 * i / 28; x = cx + fx * cax; r = math.sqrt(max(0, 1 - fx * fx)) ** 0.7
    prof = r * (1 - 0.35 * max(0, fx))
    zb = section(x)[3] + section(x)[1] - 0.14
    crow.append([(x, cw * r * math.cos(a), zb + CANOPY['height'] * prof * math.sin(a)) for a in [math.pi * k / 22 for k in range(23)]])
B.grid(crow, 'glass', closed_u=False, flip=True, mode='top')
for sgn in (1, -1):
    rail = [row[0] if sgn > 0 else row[-1] for row in crow]
    rail = [(p[0], p[1] * 1.03, p[2]) for p in rail]
    B.grid([rail, [(p[0], p[1], p[2] + 0.05) for p in rail]], 'frame', closed_u=False)
    B.grid([[(p[0], p[1] * 1.05, p[2] - 0.01) for p in rail], [(p[0], p[1] * 1.05, p[2] + 0.015) for p in rail]], 'neon', closed_u=False)
bow = crow[17]
B.grid([[(p[0] + .035, p[1] * 1.02, p[2] + .012) for p in bow], [(p[0] - .035, p[1] * 1.02, p[2] + .012) for p in bow]], 'frame', closed_u=False)

# ======================= interior: ejection seat, pilot, panoramic display, consoles, HUD, stick, throttle, pedals
zf = 0.02; sx = cx - 0.35
B.box((sx, 0, zf), (0.55, 0.5, 0.12), 'leather')                                     # seat pan
B.box((sx - 0.33, 0, zf + 0.45), (0.12, 0.52, 0.9), 'leather', rot_y=-0.3)           # back
B.box((sx - 0.5, 0, zf + 0.98), (0.12, 0.36, 0.26), 'carbon', rot_y=-0.3)            # headbox
B.box((sx - 0.44, 0, zf + 1.0), (0.02, 0.2, 0.12), 'neon', rot_y=-0.3)               # Z light on headbox
for sgn in (1, -1):
    B.box((sx - 0.38, sgn * 0.28, zf + 0.5), (0.1, 0.05, 1.0), 'carbon', rot_y=-0.3)  # seat rails
    B.box((sx + 0.05, sgn * 0.27, zf + 0.12), (0.18, 0.04, 0.05), 'yellow')           # side handles
B.box((sx + 0.25, 0, zf + 0.05), (0.08, 0.14, 0.04), 'yellow')                        # ejection loop
# pilot
B.box((sx - 0.12, 0, zf + 0.4), (0.32, 0.42, 0.55), 'suit', rot_y=-0.3)              # torso
B.box((sx + 0.25, 0, zf + 0.12), (0.62, 0.34, 0.16), 'suit')                          # thighs
B.box((sx + 0.6, 0, zf - 0.08), (0.16, 0.3, 0.38), 'suit', rot_y=0.3)                 # shins
for sgn in (1, -1):
    B.box((sx + 0.02, sgn * 0.25, zf + 0.38), (0.4, 0.09, 0.09), 'suit', rot_y=0.55)  # arms to stick/throttle
    B.box((sx - 0.06, sgn * 0.12, zf + 0.5), (0.03, 0.04, 0.55), 'neon', rot_y=-0.3)  # harness straps (glow)
B.sphere((sx - 0.2, 0, zf + 0.86), 0.15, 'helmet', sc=(1.15, 1, 1.05))
B.sphere((sx - 0.09, 0, zf + 0.84), 0.125, 'visor', sc=(.6, 1, .62))
B.box((sx - 0.08, 0, zf + 0.72), (0.08, 0.12, 0.12), 'suit')                          # oxygen mask
# instrument panel: curved glare shield + one wide panoramic touchscreen + 2 side screens
ip = cx + cax * 0.55
B.box((ip, 0, 0.5), (0.08, 0.98, 0.34), 'carbon', rot_y=0.35)
B.box((ip - 0.04, 0, 0.52), (0.02, 0.82, 0.22), 'scr1', rot_y=0.35)
for sgn in (1, -1):
    B.box((ip - 0.05, sgn * 0.3, 0.52), (0.021, 0.2, 0.17), 'scr2', rot_y=0.35)
B.box((ip - 0.05, 0, 0.36), (0.02, 0.18, 0.06), 'scr3', rot_y=0.35)
B.box((ip + 0.08, 0, 0.7), (0.32, 1.0, 0.04), 'carbon')                               # glare shield
B.box((ip - 0.02, 0, 0.82), (0.015, 0.2, 0.2), 'hud', rot_y=-0.25)                    # HUD combiner
B.box((ip + 0.02, 0, 0.72), (0.1, 0.18, 0.04), 'frame')
for sgn in (1, -1):                                                                   # side consoles with lit buttons
    B.box((sx + 0.1, sgn * 0.42, 0.3), (0.9, 0.14, 0.08), 'carbon')
    for i in range(6):
        B.box((sx - 0.2 + i * 0.12, sgn * 0.42, 0.345), (0.05, 0.08, 0.012), 'button' if i % 2 else 'scr2')
B.box((sx + 0.42, 0, 0.22), (0.035, 0.035, 0.3), 'carbon', rot_y=-0.2)               # centre stick
B.box((sx + 0.45, 0, 0.38), (0.07, 0.05, 0.08), 'carbon')
B.box((sx + 0.1, 0.4, 0.42), (0.1, 0.05, 0.12), 'carbon')                            # throttle
for sgn in (1, -1): B.box((sx + 0.95, sgn * 0.12, 0.05), (0.04, 0.1, 0.16), 'frame', rot_y=0.4)  # pedals

# ======================= delta wing + canted twin fins
wings = B.lifting(WING, 'wskin', nspan=14, nch=22)
B.lifting(VTAIL, 'skin', nspan=8, mode='normal')
for side, rle, rte, tle, tte, nrm in wings:
    tip = tle.lerp(tte, 0.35)
    B.sphere((tip.x, tip.y + side * 0.03, tip.z), 0.06, 'red' if side > 0 else 'green', seg=10, rings=6)
    B.box((tle.lerp(tte, .75).x, tip.y + side * 0.02, tip.z), (0.35, 0.02, 0.03), 'white')
    # neon leading-edge tube (underglow look)
    a, b = rle.lerp(tle, 0.08), tle
    a = a + Vector((0, 0, -0.03)); b = b + Vector((0, 0, -0.03))
    B.lathe_axis([(0, 0.022), ((b - a).length, 0.022)], tuple(a), tuple(b - a), 'neon', seg=8, cap_end=True)
    # formation-light strips
    for f in (0.35, 0.7):
        p = rle.lerp(tle, f).lerp(rte.lerp(tte, f), 0.5)
        B.box((p.x, p.y, p.z + 0.06 * (1 - f)), (0.5, 0.04, 0.012), 'form', rot_z=side * 0.9)
# fin-tip lights
for sgn in (1, -1):
    t = Vector(VTAIL['tte']); B.sphere((t.x + 0.05, sgn * t.y, t.z - 0.05), 0.045, 'white', seg=8, rings=6)
    B.box(((VTAIL['rle'][0] + VTAIL['tle'][0]) / 2 + 0.05, sgn * (VTAIL['rle'][1] + VTAIL['tle'][1]) / 2, (VTAIL['rle'][2] + VTAIL['tle'][2]) / 2),
          (0.03, 0.03, 0.9), 'neon', rot_x=-sgn * VT_CANT)

# ======================= engines: blended nacelles, fans, vectoring nozzles with purple glow
for sgn in (1, -1):
    o = (ENG_X0, sgn * ENG_Y, ENG_Z)
    prof = [(0.0, 0.54), (-0.15, 0.62), (-0.6, 0.7), (-1.6, 0.72), (-3.0, 0.68), (-ENG_X0 + ENG_X1 + 0.0, 0.6)]
    B.lathe(prof, o, 'skin', seg=36, sq=(1, 0.86))
    # intake lip (chrome) + dark duct + fan
    B.lathe([(0.04, 0.5), (0.0, 0.54), (-0.05, 0.56)], o, 'chrome', seg=36, sq=(1, .86))
    B.lathe([(0.04, 0.5), (-0.55, 0.46)], o, 'intake', seg=36, sq=(1, .86), flip=True)
    B.lathe([(-0.55, 0.0), (-0.45, 0.14), (-0.55, 0.16)], o, 'chrome', seg=20)
    for k in range(14):
        a = 2 * math.pi * k / 14
        B.box((ENG_X0 - 0.6, sgn * ENG_Y + 0.29 * math.cos(a), ENG_Z + 0.29 * 0.86 * math.sin(a)), (0.03, 0.08, 0.3), 'fan', rot_x=a + math.pi / 2 + 0.5)
    B.lathe([(-0.62, 0.0), (-0.62, 0.46)], o, 'intake', seg=24, sq=(1, .86))
    # nozzle: 12 vectoring petals, inner duct, neon ring, glow disc
    ne = (ENG_X1, sgn * ENG_Y, ENG_Z)
    B.lathe([(0.0, 0.6), (-0.4, 0.5), (-0.4, 0.44), (0.1, 0.4)], ne, 'noz', seg=36, sq=(1, .86))
    for k in range(12):
        a = 2 * math.pi * k / 12
        B.box((ENG_X1 - 0.22, sgn * ENG_Y + 0.56 * math.cos(a), ENG_Z + 0.56 * 0.86 * math.sin(a)), (0.42, 0.02, 0.2), 'frame',
              rot_x=a, rot_z=0.0)
    B.lathe([(-0.39, 0.47), (-0.39, 0.42)], ne, 'neon', seg=36, sq=(1, .86))
    B.lathe([(0.0, 0.4), (0.6, 0.32), (0.6, 0.0)], ne, 'glow', seg=28, sq=(1, .86), flip=True)
    B.lathe([(0.45, 0.0), (0.45, 0.12), (0.2, 0.06)], ne, 'noz', seg=16)              # centre body

# ======================= laser emitter under the nose
lx, ly, lz = LASER
B.sphere((lx - 0.2, 0, lz + 0.12), 0.35, 'skin', sc=(2.2, 0.75, 0.45))               # fairing
B.lathe([(-0.5, 0.2), (0.0, 0.2), (0.15, 0.16), (0.55, 0.13), (0.7, 0.12)], (lx, ly, lz), 'carbon', seg=18)
for t in (0.1, 0.3, 0.5):
    B.lathe([(t, 0.165), (t + 0.04, 0.165)], (lx, ly, lz), 'neon', seg=18)
B.lathe([(0.7, 0.12), (0.72, 0.1), (0.76, 0.0)], (lx, ly, lz), 'lens', seg=18)

# ======================= probe, antennas, belly neon, lights
B.lathe([(0, 0.03), (0.45, 0.02), (0.55, 0.008)], (8.2, 0, 0.0), 'chrome', seg=10, cap_end=True)
B.box((-0.6, 0, 0.5), (0.25, 0.015, 0.12), 'frame', rot_y=0.5)
B.box((1.0, 0, -0.36), (5.5, 0.06, 0.02), 'neon')                                    # belly underglow
for sgn in (1, -1):
    B.box((0.2, sgn * 1.15, -0.3), (4.2, 0.05, 0.02), 'pink')
B.sphere((-1.0, 0, -0.38), 0.07, 'red', seg=10, rings=6)                              # anti-collision beacons
B.sphere((-1.4, 0, 0.47), 0.07, 'red', seg=10, rings=6)
for sgn in (1, -1):                                                                   # intake-side formation strips
    B.box((2.0, sgn * 1.5, 0.15), (0.6, 0.02, 0.04), 'form', rot_z=-sgn * 0.2)

B.export(OUT)
