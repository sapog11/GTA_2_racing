# Builds the "LABE AIR" airliner (game id: liner). Fan rotors are separate nodes "fan_L"/"fan_R".
# usage: blender -b --factory-startup --python liner_build.py -- <texdir> <out.glb>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
from lib import reset, mat, Builder, Atlas
from liner_def import *

argv = sys.argv[sys.argv.index('--') + 1:]; TEX, OUT = argv[0], argv[1]
reset()
M = {
    'fus': mat('FuselageSkin', metal=0.15, rough=0.4, tex=f'{TEX}/liner_fus_col.png', nrm=f'{TEX}/liner_fus_nrm.png'),
    'wing': mat('WingSkin', metal=0.35, rough=0.45, tex=f'{TEX}/liner_wing_col.png', nrm=f'{TEX}/liner_wing_nrm.png'),
    'navy': mat('Navy', (0.02, 0.05, 0.2), metal=0.2, rough=0.35),
    'red': mat('Red', (0.65, 0.03, 0.05), rough=0.4),
    'nacelle': mat('Nacelle', (0.9, 0.9, 0.92), metal=0.2, rough=0.35),
    'lip': mat('IntakeLip', (0.8, 0.82, 0.85), metal=1.0, rough=0.2),
    'fan': mat('FanBlades', (0.12, 0.12, 0.13), metal=0.8, rough=0.35),
    'spinner': mat('Spinner', (0.85, 0.86, 0.88), metal=0.9, rough=0.2),
    'core': mat('CoreNozzle', (0.25, 0.22, 0.2), metal=0.9, rough=0.4),
    'hot': mat('HotCore', (0.1, 0.05, 0.02), emit=(1.0, 0.4, 0.1), estr=0.8),
    'dark': mat('DarkInside', (0.02, 0.02, 0.025), rough=0.9),
    'pylon': mat('Pylon', (0.75, 0.77, 0.8), metal=0.3, rough=0.4),
    'fairing': mat('Fairing', (0.72, 0.74, 0.78), metal=0.2, rough=0.4),
    'navred': mat('NavRed', (1, .05, .05), emit=(1, .05, .03), estr=6), 'navgreen': mat('NavGreen', (.05, 1, .2), emit=(.05, 1, .2), estr=6),
    'navwhite': mat('NavWhite', (1, 1, 1), emit=(1, 1, 1), estr=6),
    'landing': mat('LandingLight', (1, .97, .85), emit=(1, .97, .85), estr=8),
    'logo': mat('TailLogoLight', (1, 1, 1), emit=(0.9, 0.9, 1.0), estr=1.5),
}
B = Builder(M, atlases={'fus': Atlas(**FUS_ATLAS), 'wing': Atlas(**WING_ATLAS)})

# ---------------- fuselage
NR = 56
xs = []; x = SECTIONS[0][0]
while x > SECTIONS[-1][0]:
    xs.append(x); x -= 0.12 if (x > 15 or x < -10) else 0.5
xs.append(SECTIONS[-1][0])
rows = [[ring_point(x, 2 * math.pi * k / NR) for k in range(NR)] for x in xs]
B.grid(rows, 'fus', flip=True)
B.cap(rows[-1], 'dark')
# wing-body fairing (belly)
fr = []
for i in range(17):
    x = 6.5 - 11.0 * i / 16; f = math.sin(math.pi * i / 16) ** 0.6
    fr.append([(x, 2.05 * math.cos(a) * (0.6 + 0.4 * f), -1.1 - 0.55 * f * math.sin(a)) for a in [math.pi + math.pi * k / 16 for k in range(17)]])
B.grid(fr, 'fairing', closed_u=False, flip=True)

# ---------------- wings, winglets, flap-track fairings, stabilisers, fin
wings = B.lifting(WING, 'wing', nspan=14, nch=20)
B.lifting(HSTAB, 'wing', nspan=6)
B.lifting(FIN, 'fus', mirror=False, nspan=10, mode='auto')
for side, rle, rte, tle, tte, nrm in wings:
    # blended winglet
    base_le, base_te = tle, tte
    rows = []
    for i in range(9):
        f = i / 8; h = 2.3 * f
        le = base_le + Vector((-1.2 * f ** 1.2, side * 0.25 * f ** 0.5, h)); te = base_te + Vector((-0.35 * f, side * 0.25 * f ** 0.5, h))
        c = (te - le).length; ring = []
        for k in range(12):
            a = 2 * math.pi * k / 12
            p = le + (te - le) * (0.5 - 0.5 * math.cos(a)) + Vector((0, side * 0.035 * math.sin(a) * (1 - 0.6 * f), 0))
            ring.append(tuple(p))
        rows.append(ring)
    B.grid(rows, 'navy'); B.cap(rows[-1], 'red')
    # nav lights + strobe
    B.sphere(tuple(tle.lerp(tte, 0.5) + Vector((0, side * 0.08, 0.05))), 0.09, 'navred' if side > 0 else 'navgreen', seg=10, rings=6)
    B.box(tuple(tte + Vector((-0.1, side * 0.05, 0))), (0.25, 0.05, 0.05), 'navwhite')
    # flap-track fairings (canoes)
    for f in (0.15, 0.32, 0.55, 0.72):
        te = rte.lerp(tte, f); le = rle.lerp(tle, f); p = le.lerp(te, 0.62)
        B.sphere((p.x - 0.9, p.y, p.z - 0.2), 1.4, 'fairing', seg=10, rings=8, sc=(1.0, 0.09, 0.16))
    # landing light in the wing root
    r0 = rle.lerp(tle, 0.06)
    B.box((r0.x - 0.05, r0.y, r0.z - 0.08), (0.1, 0.45, 0.1), 'landing')

# ---------------- engines (turbofans) on pylons
for side in (1, -1):
    y = side * ENG_Y; x0 = ENG_X0; o = (x0, y, ENG_Z)
    prof = [(0.0, ENG_R * 0.93), (-0.05, ENG_R * 1.0), (-0.6, ENG_R * 1.04), (-2.6, ENG_R * 1.0), (-3.6, ENG_R * 0.86), (-ENG_L + 0.4, ENG_R * 0.72)]
    B.lathe(prof, o, 'nacelle', seg=40)
    B.lathe([(0.0, ENG_R * 0.93), (0.05, ENG_R * 0.88), (-0.1, ENG_R * 0.82)], o, 'lip', seg=40)
    B.lathe([(-0.1, ENG_R * 0.82), (-0.6, ENG_R * 0.82)], o, 'dark', seg=40, flip=True)
    # navy cowling band with red stripe
    B.lathe([(-0.9, ENG_R * 1.045), (-2.3, ENG_R * 1.015)], o, 'navy', seg=40)
    B.lathe([(-2.3, ENG_R * 1.016), (-2.45, ENG_R * 1.01)], o, 'red', seg=40)
    # core cowl + nozzle + plug
    B.lathe([(-ENG_L + 0.4, ENG_R * 0.72), (-ENG_L - 0.4, ENG_R * 0.55), (-ENG_L - 0.9, ENG_R * 0.42)], o, 'core', seg=32)
    B.lathe([(-ENG_L - 0.9, ENG_R * 0.42), (-ENG_L - 0.9, ENG_R * 0.3)], o, 'core', seg=32)
    B.cap([(x0 - ENG_L - 0.9, y + ENG_R * .3 * math.cos(2 * math.pi * k / 32), ENG_Z + ENG_R * .3 * math.sin(2 * math.pi * k / 32)) for k in range(32)], 'hot', flip=True)
    B.lathe([(-ENG_L - 0.85, ENG_R * 0.28), (-ENG_L - 1.5, ENG_R * 0.12), (-ENG_L - 1.7, 0.0)], o, 'core', seg=24)
    # pylon to the wing
    B.box((x0 - 2.6, y, ENG_Z + 1.05), (3.6, 0.28, 0.75), 'pylon', rot_y=-0.12)
    # fan rotor node (spins in game): spinner + 22 blades
    B.use('fan_L' if side > 0 else 'fan_R')
    B.lathe([(-0.75, ENG_R * 0.32), (-0.45, ENG_R * 0.3), (-0.2, ENG_R * 0.18), (0.0, 0.0)], (x0 - 0.15, y, ENG_Z), 'spinner', seg=24)
    for k in range(22):
        a = 2 * math.pi * k / 22
        r0, r1 = ENG_R * 0.3, ENG_R * 0.8
        for t in range(4):
            r = r0 + (r1 - r0) * (t + 0.5) / 4
            B.box((x0 - 0.62, y + r * math.cos(a), ENG_Z + r * math.sin(a)), (0.05, 0.03, (r1 - r0) / 4 + 0.01), 'fan', rot_x=a - math.pi / 2 + 0.0, rot_z=0.55 - 0.08 * t)
    B.use('body')

# ---------------- lights, antennas, details
B.sphere((-18.82, 0, 1.2), 0.08, 'navwhite', seg=8, rings=6)                # tail light
B.box((2.0, 0, 2.02), (0.35, 0.22, 0.1), 'navred'); B.box((-2.0, 0, -2.05), (0.35, 0.22, 0.1), 'navred')   # beacons
for x, z, h in ((9.0, 1.98, 0.35), (3.0, 1.98, 0.3), (-4.0, 1.98, 0.45), (12.0, -1.98, -0.3)):
    B.box((x, 0, z + h / 2), (0.55, 0.04, abs(h)), 'pylon', rot_y=0.35)
B.box((-14.5, 0, FIN['rle'][2] + 0.3), (1.0, 0.5, 0.06), 'logo')               # tail-logo flood light glow
# pitot probes
for s_ in (1, -1):
    B.box((16.6, s_ * 1.66, -0.3), (0.25, 0.06, 0.04), 'pylon')

B.export(OUT, origins={'fan_L': (ENG_X0 - 0.6, ENG_Y, ENG_Z), 'fan_R': (ENG_X0 - 0.6, -ENG_Y, ENG_Z)})
