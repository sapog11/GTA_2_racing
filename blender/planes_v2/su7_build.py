# Builds the Su-7B (natural metal, Soviet markings) and exports GLB.
# usage: blender -b --factory-startup --python su7_build.py -- <texdir> <out.glb>
import sys, os, math
import bpy
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from su7_def import *

argv = sys.argv[sys.argv.index('--') + 1:]
TEX, OUT = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, rgb=(0.5, 0.5, 0.5), metal=0.0, rough=0.5, emit=None, estr=0.0, alpha=1.0, tex=None, nrm=None):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = estr
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: m.blend_method = 'BLEND'
    if tex:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex)
        nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    if nrm:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(nrm); t.image.colorspace_settings.name = 'Non-Color'
        nm = nt.nodes.new('ShaderNodeNormalMap')
        nt.links.new(t.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

M = {
    'skin': mat('NaturalMetal', metal=0.55, rough=0.38, tex=f'{TEX}/su7_col.png', nrm=f'{TEX}/su7_nrm.png'),
    'glass': mat('CanopyGlass', (0.55, 0.62, 0.65), metal=0.3, rough=0.03, alpha=0.22),
    'frame': mat('CanopyFrame', (0.55, 0.57, 0.6), metal=0.6, rough=0.4),
    'cockpit': mat('CockpitGrey', (0.16, 0.2, 0.2), rough=0.8),          # Soviet grey-turquoise cockpit
    'panel': mat('InstrumentPanel', (0.04, 0.04, 0.045), rough=0.7),
    'gauge': mat('Gauges', (0.85, 0.85, 0.8), emit=(0.9, 0.95, 0.8), estr=0.6),
    'seat': mat('SeatKS4', (0.10, 0.11, 0.10), rough=0.85),
    'yellow': mat('EjectHandles', (0.9, 0.7, 0.05), rough=0.5),
    'helmet': mat('HelmetZSh', (0.85, 0.85, 0.82), rough=0.45),
    'visor': mat('Visor', (0.15, 0.12, 0.1), metal=0.7, rough=0.1),
    'flight': mat('FlightSuit', (0.30, 0.28, 0.20), rough=0.9),
    'intake': mat('IntakeDuct', (0.03, 0.03, 0.035), rough=0.9),
    'cone': mat('ShockCone', (0.62, 0.64, 0.66), metal=0.6, rough=0.35),
    'noz': mat('NozzleMetal', (0.30, 0.25, 0.20), metal=0.9, rough=0.4),
    'nozin': mat('NozzleInner', (0.10, 0.08, 0.07), metal=0.8, rough=0.5),
    'turbine': mat('Turbine', (0.05, 0.05, 0.05), metal=0.7, rough=0.4, emit=(1.0, 0.35, 0.08), estr=0.6),
    'tank': mat('DropTank', (0.66, 0.68, 0.70), metal=0.6, rough=0.35),
    'pod': mat('RocketPodUB16', (0.42, 0.45, 0.38), rough=0.6),
    'podface': mat('PodTubes', (0.05, 0.05, 0.05), rough=0.6),
    'pylon': mat('Pylon', (0.55, 0.57, 0.6), metal=0.5, rough=0.45),
    'dielec': mat('Dielectric', (0.22, 0.26, 0.2), rough=0.6),
    'gun': mat('GunBarrel', (0.1, 0.1, 0.1), metal=0.8, rough=0.4),
    'chute': mat('ChuteCont', (0.6, 0.62, 0.64), metal=0.5, rough=0.4),
    'red': mat('NavRed', (1, 0.05, 0.05), emit=(1, 0.05, 0.03), estr=6),
    'green': mat('NavGreen', (0.05, 1, 0.2), emit=(0.05, 1, 0.2), estr=6),
    'white': mat('NavWhite', (1, 1, 1), emit=(1, 1, 1), estr=5),
    'probe': mat('Probe', (0.7, 0.7, 0.72), metal=0.9, rough=0.3),
    'stripe': mat('ProbeStripe', (0.8, 0.1, 0.1), rough=0.5),
}
MATS = list(M.values()); MI = {k: MATS.index(v) for k, v in M.items()}

V, F, FM, FS, FUV = [], [], [], [], []
def face_uv(pts, mode):
    if mode == 'top':
        return [to_uv(A_top(p[0], p[1])) for p in pts]
    # auto: side projection for faces that look sideways
    n = Vector((0, 0, 0))
    for i in range(len(pts)):
        a, b = Vector(pts[i]), Vector(pts[(i + 1) % len(pts)])
        n += Vector(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
    if n.length > 0: n.normalize()
    if abs(n.y) > 0.5:
        s = 1 if n.y > 0 else -1
        return [to_uv(A_side(p[0], p[2], s)) for p in pts]
    return [to_uv(A_top(p[0], p[1])) for p in pts]

def add(verts, faces, m, smooth=True, mode='auto', uvs=None):
    o = len(V); V.extend(verts)
    for f in faces:
        F.append([o + i for i in f]); FM.append(MI[m]); FS.append(smooth)
        FUV.append([uvs[i] for i in f] if uvs else face_uv([verts[i] for i in f], mode))

def grid(rows, m, closed_u=True, smooth=True, flip=False, mode='auto', skip=None):
    n = len(rows[0]); verts = [p for r in rows for p in r]; faces = []
    for i in range(len(rows) - 1):
        for j in range(n if closed_u else n - 1):
            q = [i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j]
            if skip and skip([verts[k] for k in q]): continue
            faces.append(q[::-1] if flip else q)
    add(verts, faces, m, smooth, mode)

def cap(ring, m, smooth=False, flip=False, centre=None, mode='auto'):
    c = centre or tuple(sum(p[k] for p in ring) / len(ring) for k in range(3))
    verts = list(ring) + [c]; n = len(ring)
    add(verts, [[i, (i + 1) % n, n] if not flip else [(i + 1) % n, i, n] for i in range(n)], m, smooth, mode)

def lathe(profile, o, m, seg=24, smooth=True, cap_end=False, flip=False, sq=(1, 1)):
    rows = [[(o[0] + t, o[1] + r * math.cos(2 * math.pi * k / seg) * sq[0], o[2] + r * math.sin(2 * math.pi * k / seg) * sq[1])
             for k in range(seg)] for t, r in profile]
    grid(rows, m, smooth=smooth, flip=flip)
    if cap_end: cap(rows[-1], m, flip=flip)
    return rows

def box(c, s, m, rot_y=0.0, rot_z=0.0):
    cx, cy, cz = c; pts = []
    for x, y, z in [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]:
        X, Y, Z = x * s[0] / 2, y * s[1] / 2, z * s[2] / 2
        X, Z = X * math.cos(rot_y) + Z * math.sin(rot_y), -X * math.sin(rot_y) + Z * math.cos(rot_y)
        X, Y = X * math.cos(rot_z) - Y * math.sin(rot_z), X * math.sin(rot_z) + Y * math.cos(rot_z)
        pts.append((cx + X, cy + Y, cz + Z))
    add(pts, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], m, False)

def sphere(c, r, m, seg=16, rings=10, sc=(1, 1, 1)):
    rows = [[(c[0] + r * sc[0] * math.cos(math.pi * i / rings), c[1] + r * sc[1] * math.sin(math.pi * i / rings) * math.cos(2 * math.pi * k / seg),
              c[2] + r * sc[2] * math.sin(math.pi * i / rings) * math.sin(2 * math.pi * k / seg)) for k in range(seg)] for i in range(1, rings)]
    grid(rows, m)
    cap(rows[0], m, True, flip=True, centre=(c[0] + r * sc[0], c[1], c[2]))
    cap(rows[-1], m, True, centre=(c[0] - r * sc[0], c[1], c[2]))

# ---------------------------------------------------------------- fuselage + dorsal spine
NR = 56
xs = []; x = FUS[0][0]
while x > FUS[-1][0]:
    xs.append(x); x -= 0.08 if x > 6 else 0.15
xs.append(FUS[-1][0])
def fus_pt(x, a):
    r = fus_r(x); c, s = math.cos(a), math.sin(a)
    sp = spine_h(x)
    z = r * ZSQ * s
    if s > 0 and sp > 0:                       # blend the spine ridge into the top
        z += sp * max(0.0, (s - 0.55) / 0.45) ** 1.5
    return (x, r * c, z)
cxc = (CANOPY['x0'] + CANOPY['x1']) / 2; cax = (CANOPY['x0'] - CANOPY['x1']) / 2
def in_canopy(q):
    p = [sum(v[k] for v in q) / 4 for k in range(3)]
    fx = (p[0] - cxc) / (cax * 0.92)
    return abs(fx) < 1 and abs(p[1]) < CANOPY['width'] * 0.9 * math.sqrt(1 - fx * fx) and p[2] > 0.4
rows = [[fus_pt(x, 2 * math.pi * k / NR) for k in range(NR)] for x in xs]
grid(rows, 'skin', flip=True, skip=in_canopy)
# cockpit tub
tub = []
for i in range(1, 14):
    fx = -1 + 2 * i / 14; x = cxc + fx * cax * 0.93; w = CANOPY['width'] * 0.9 * math.sqrt(1 - fx * fx)
    tub.append([(x, w * math.cos(a), fus_r(x) * ZSQ - 0.05 - 0.55 * math.sqrt(1 - fx * fx) * math.sin(a)) for a in [math.pi * k / 12 for k in range(13)]])
grid(tub, 'cockpit', closed_u=False)

# ---------------------------------------------------------------- nose intake: lip, duct, shock cone
X0 = FUS[0][0]; RI = 0.43
lathe([(0, FUS[0][1]), (0.04, 0.475), (0.02, RI + 0.01), (-0.05, RI)], (X0, 0, 0), 'skin', seg=48, sq=(1, ZSQ))
lathe([(-0.05, RI), (-1.4, RI * 0.95)], (X0, 0, 0), 'intake', seg=48, sq=(1, ZSQ))
cap([(X0 - 1.4, RI * .95 * math.cos(2 * math.pi * k / 48), RI * .95 * ZSQ * math.sin(2 * math.pi * k / 48)) for k in range(48)], 'intake')
lathe([(0.62, 0.0), (0.5, 0.06), (0.25, 0.17), (0.0, 0.25), (-0.4, 0.29), (-1.3, 0.29)], (X0, 0, 0), 'cone', seg=32)
lathe([(0.62, 0.0), (0.55, 0.035), (0.45, 0.075)], (X0, 0, 0), 'dielec', seg=32)
# air-data boom (PVD) on the upper nose, offset right, with red stripes
lathe([(0.0, 0.05), (0.4, 0.04), (1.9, 0.025), (2.05, 0.0)], (7.6, -0.28, 0.38), 'probe', seg=12)
for t in (0.6, 1.0, 1.4):
    lathe([(t, 0.036), (t + 0.15, 0.033)], (7.6, -0.28, 0.38), 'stripe', seg=12)
lathe([(0.0, 0.025), (0.8, 0.0)], (7.8, 0.3, 0.32), 'probe', seg=8)             # small backup probe

# ---------------------------------------------------------------- canopy + frame
cw, ch = CANOPY['width'], CANOPY['height']
def canopy_ring(x, scale=1.0, n=20):
    fx = (x - cxc) / cax; r = math.sqrt(max(0, 1 - fx * fx)) ** 0.7
    prof = r * (1 - 0.45 * max(0, fx)) * scale
    zb = fus_r(x) * ZSQ - 0.12
    return [(x, cw * r * math.cos(a) * scale, zb + ch * prof * math.sin(a)) for a in [math.pi * k / n for k in range(n + 1)]]
grid([canopy_ring(cxc + (-1 + 2 * i / 24) * cax) for i in range(25)], 'glass', closed_u=False, flip=True, mode='top')
for fx in (0.34, 0.0, -0.95):
    x = cxc + fx * cax; ring = canopy_ring(x, 1.015)
    grid([[(p[0] + .035, p[1], p[2]) for p in ring], [(p[0] - .035, p[1], p[2]) for p in ring]], 'frame', closed_u=False)
grid([[(cxc + .34 * cax, 0, p[2]) for p in canopy_ring(cxc + .34 * cax, 1.015)[9:12]],
      [(cxc + .95 * cax, 0, p[2]) for p in canopy_ring(cxc + .34 * cax, 1.015)[9:12]]], 'frame', closed_u=False)
# rear-view periscope on the canopy roof
box((cxc + 0.05, 0, fus_r(cxc) * ZSQ - 0.12 + ch * 1.0), (0.18, 0.06, 0.06), 'frame')

# cockpit interior
px = cxc - 0.2; zf = fus_r(px) * ZSQ - 0.27
box((px - 0.1, 0, zf - 0.12), (0.5, 0.46, 0.1), 'seat')
box((px - 0.42, 0, zf + 0.2), (0.12, 0.46, 0.66), 'seat', rot_y=-0.25)
box((px - 0.55, 0, zf + 0.55), (0.16, 0.38, 0.18), 'seat', rot_y=-0.25)
for s in (1, -1):
    box((px - 0.05, s * 0.25, zf + 0.05), (0.3, 0.04, 0.05), 'yellow')     # KS-4 side handles
box((px - 0.18, 0, zf + 0.12), (0.34, 0.38, 0.46), 'flight', rot_y=-0.22)
box((px + 0.25, 0, zf - 0.05), (0.55, 0.3, 0.14), 'flight')
sphere((px - 0.12, 0, zf + 0.47), 0.135, 'helmet', sc=(1.1, 1, 1.05))
sphere((px - 0.02, 0, zf + 0.44), 0.115, 'visor', sc=(0.55, 1.0, 0.6))
for s in (1, -1):
    box((px + 0.08, s * 0.22, zf + 0.05), (0.36, 0.08, 0.08), 'flight', rot_y=0.45)
ipx = cxc + 0.5
box((ipx, 0, zf + 0.1), (0.07, 0.62, 0.34), 'panel', rot_y=0.25)
for i, (dy, dz) in enumerate([(-.2, .17), (-.07, .17), (.07, .17), (.2, .17), (-.2, .05), (-.07, .05), (.07, .05), (.2, .05), (0, -.05)]):
    lathe([(0.0, 0.0), (0.0, 0.045), (-0.01, 0.045)], (ipx - 0.04 - dz * 0.25, dy, zf + dz), 'gauge', seg=12)
box((ipx + 0.06, 0, zf + 0.34), (0.12, 0.1, 0.12), 'panel')                  # ASP-5 gunsight
add([(ipx + 0.0, -0.07, zf + 0.4), (ipx + 0.0, 0.07, zf + 0.4), (ipx + 0.03, 0.07, zf + 0.52), (ipx + 0.03, -0.07, zf + 0.52)], [[0, 1, 2, 3]], 'glass', False)
box((px + 0.25, 0, zf + 0.05), (0.03, 0.03, 0.2), 'panel')                   # stick
for s in (1, -1):
    box((px, s * 0.33, zf), (0.8, 0.1, 0.05), 'cockpit')
    for i in range(5):
        box((px - 0.25 + i * 0.12, s * 0.33, zf + 0.03), (0.04, 0.05, 0.02), 'gauge' if i % 2 else 'panel')

# ---------------------------------------------------------------- lifting surfaces
def naca(s, t): return 5 * t * (0.2969 * math.sqrt(s) - 0.126 * s - 0.3516 * s * s + 0.2843 * s ** 3 - 0.1036 * s ** 4)
def lifting(d, mirror=True, nspan=10, nch=16, mode='top'):
    out = []
    for side in ((1, -1) if mirror else (1,)):
        P = lambda p: Vector((p[0], side * p[1], p[2]))
        rle, rte, tle, tte = P(d['rle']), P(d['rte']), P(d['tle']), P(d['tte'])
        nrm = (rte - rle).cross(tle - rle).normalized()
        spn = ((tle + tte) / 2 - (rle + rte) / 2).normalized(); chord = (rte - rle).normalized()
        ss = [0.5 * (1 - math.cos(math.pi * i / nch)) for i in range(nch + 1)]
        rows = []
        for i in range(nspan + 1):
            f = i / nspan; le, te = rle.lerp(tle, f), rte.lerp(tte, f); c = (te - le).length
            t = d['tr'] * (1 - f) + d['tt'] * f
            top = [le + (te - le) * s + nrm * naca(s, t) * c for s in ss]
            bot = [le + (te - le) * s - nrm * naca(s, t) * c for s in reversed(ss[1:-1])]
            rows.append([tuple(p) for p in top + bot])
        flip = chord.cross(spn).dot(nrm) > 0
        grid(rows, 'skin', flip=flip, mode=mode); cap(rows[-1], 'skin', flip=not flip, mode=mode)
        out.append((side, rle, rte, tle, tte, nrm))
    return out
wings = lifting(WING)
lifting(STAB, nspan=6)
fin = lifting(FIN, mirror=False, nspan=10, mode='auto')

# wing fences (two per wing, full chord, over the top and wrapping the leading edge)
for side, rle, rte, tle, tte, nrm in wings:
    for f in FENCES:
        le, te = rle.lerp(tle, f), rte.lerp(tte, f); c = (te - le).length
        t = WING['tr'] * (1 - f) + WING['tt'] * f
        base = [le + (te - le) * s + Vector((0, 0, naca(s, t) * c)) for s in [i / 12 for i in range(13)]]
        hgt = [0.04 + 0.11 * math.sin(math.pi * min(1, s * 1.6)) for s in [i / 12 for i in range(13)]]
        top = [b + Vector((0, 0, h)) for b, h in zip(base, hgt)]
        for dy in (0.012, -0.012):
            grid([[tuple(b + Vector((0, dy, 0))) for b in base], [tuple(p + Vector((0, dy, 0))) for p in top]], 'pylon', closed_u=False, smooth=False)
        lo = le + Vector((-0.02, 0, -naca(0.05, t) * c - 0.08))
        grid([[tuple(le + Vector((0.08, dy, 0))) for dy in (0.012, -0.012)], [tuple(lo + Vector((0, dy, 0))) for dy in (0.012, -0.012)]], 'pylon', closed_u=False, smooth=False)
    # wing-tip nav light
    tip = tle.lerp(tte, 0.35)
    sphere((tip.x, tip.y + side * 0.03, tip.z), 0.055, 'red' if side > 0 else 'green', seg=10, rings=6)
    # NR-30 cannon barrels at the wing roots
    gx, gy = rle.x - 0.35, rle.y + side * 0.18
    lathe([(0.0, 0.07), (0.5, 0.05), (0.9, 0.035), (0.95, 0.035)], (gx - 0.2, gy, rle.z), 'gun', seg=10)

# ---------------------------------------------------------------- engine nozzle + brake-chute container
lathe([(0.15, fus_r(NOZ_X) * 1.0), (-0.1, NOZ_R), (-0.55, NOZ_R * 0.95)], (NOZ_X, 0, 0), 'noz', seg=40, sq=(1, ZSQ))
lathe([(-0.55, NOZ_R * .95), (-0.55, NOZ_R * .86)], (NOZ_X, 0, 0), 'noz', seg=40)
lathe([(-0.55, NOZ_R * .86), (-0.1, NOZ_R * .85), (0.3, NOZ_R * .72)], (NOZ_X, 0, 0), 'nozin', seg=40, flip=True)
cap([(NOZ_X + 0.3, NOZ_R * .72 * math.cos(2 * math.pi * k / 40), NOZ_R * .72 * math.sin(2 * math.pi * k / 40)) for k in range(40)], 'turbine', flip=True)
lathe([(0.29, 0.0), (0.29, 0.14), (0.05, 0.0)], (NOZ_X, 0, 0), 'nozin', seg=16)
for k in range(20):
    a = 2 * math.pi * k / 20
    box((NOZ_X - 0.35, NOZ_R * .84 * math.cos(a), NOZ_R * .84 * math.sin(a)), (0.4, 0.02, 0.02), 'nozin')
fin_te = fin[0][2]
lathe([(0.35, 0.0), (0.2, 0.15), (-0.8, 0.17), (-0.9, 0.12)], (fin_te.x + 0.35, 0, FIN_Z0 - 0.02), 'chute', seg=16, cap_end=True)
sphere((fin[0][4].x - 0.05, 0, fin[0][4].z - 0.05), 0.045, 'white', seg=8, rings=6)   # tail light
# cooling scoops on the rear fuselage
for s in (1, -1):
    for x, z in ((-2.0, 0.55), (-3.3, -0.35), (-6.4, 0.2), (-4.4, 0.45)):
        r = fus_r(x)
        box((x, s * math.sqrt(max(0.01, r * r - (z / ZSQ) ** 2)), z), (0.35, 0.09, 0.09), 'skin', rot_z=s * 0.15)

# ---------------------------------------------------------------- stores: 2 ventral drop tanks, 2 UB-16 rocket pods
def tank(x, y, z, L=3.4, r=0.26):
    lathe([(L * .5, 0.0), (L * .42, r * .55), (L * .25, r * .92), (0, r), (-L * .25, r * .95), (-L * .42, r * .6), (-L * .5, 0.0)], (x, y, z), 'tank', seg=20)
    for a in (45, 135, 225, 315):
        ar = math.radians(a)
        box((x - L * .43, y + r * .6 * math.cos(ar), z + r * .6 * math.sin(ar)), (0.35, 0.015 + .2 * abs(math.cos(ar)), 0.015 + .2 * abs(math.sin(ar))), 'tank')
for s in (1, -1):
    y = s * 0.38; zb = -fus_r(0) * ZSQ
    box((-0.6, y, zb - 0.06), (1.4, 0.06, 0.14), 'pylon')
    tank(-0.4, y, zb - 0.4)
for side, rle, rte, tle, tte, nrm in wings:
    f = 0.36; le, te = rle.lerp(tle, f), rte.lerp(tte, f); mid = le.lerp(te, 0.4)
    box((mid.x, mid.y, mid.z - 0.12), (1.2, 0.06, 0.16), 'pylon')
    o = (mid.x + 0.1, mid.y, mid.z - 0.38)
    lathe([(1.0, 0.15), (0.9, 0.17), (-0.6, 0.17), (-0.85, 0.12), (-0.95, 0.05)], o, 'pod', seg=20, cap_end=True)
    cap([(o[0] + 1.0, o[1] + .15 * math.cos(2 * math.pi * k / 20), o[2] + .15 * math.sin(2 * math.pi * k / 20)) for k in range(20)], 'podface', flip=True)
    for k in range(16):                                 # 16 tube mouths
        rr = 0.105 if k < 10 else 0.05; a = 2 * math.pi * (k if k < 10 else k - 10) / (10 if k < 10 else 6)
        lathe([(0.0, 0.026), (0.03, 0.026), (0.03, 0.018)], (o[0] + 0.99, o[1] + rr * math.cos(a), o[2] + rr * math.sin(a)), 'pylon', seg=8)
# antennas
for x, z in ((-1.2, 1.02), (-0.2, -0.85), (5.0, -0.78)):
    box((x, 0, z), (0.3, 0.02, 0.16), 'dielec', rot_y=0.4)
box((0.8, 0, fus_r(0.8) * ZSQ + 0.23), (0.12, 0.1, 0.05), 'red')              # beacon

# ---------------------------------------------------------------- build
me = bpy.data.meshes.new('Su7B'); me.from_pydata(V, [], F)
for m in MATS: me.materials.append(m)
uvl = me.uv_layers.new(name='UVMap')
for poly, mi, sm, uvs in zip(me.polygons, FM, FS, FUV):
    poly.material_index = mi; poly.use_smooth = sm
    for li, u in zip(poly.loop_indices, uvs): uvl.data[li].uv = u
me.validate(); me.update()
ob = bpy.data.objects.new('Su7B', me); bpy.context.scene.collection.objects.link(ob)
bpy.context.view_layer.objects.active = ob; ob.select_set(True)
try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40), keep_sharp_edges=True)
except Exception as e: print('smooth fail', e)
print('TRIS', sum(len(p.vertices) - 2 for p in me.polygons))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=88, use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT.replace('.glb', '.blend'))
print('EXPORTED', OUT, os.path.getsize(OUT))
