# Builds the new detailed fighter "jet" and exports GLB.
# usage: blender -b --factory-startup --python jet_build.py -- <texdir> <out.glb>
import sys, os, math
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from jet_def import *
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:]
TEX, OUT = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)

# ---------------------------------------------------------------- materials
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
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 1.0
        nt.links.new(t.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

M = {
    'skin': mat('Skin', metal=0.25, rough=0.55, tex=f'{TEX}/jet_col.png', nrm=f'{TEX}/jet_nrm.png'),
    'glass': mat('CanopyGlass', (0.30, 0.25, 0.12), metal=0.6, rough=0.05, alpha=0.32),
    'frame': mat('CanopyFrame', (0.20, 0.21, 0.23), metal=0.3, rough=0.5),
    'cockpit': mat('Cockpit', (0.07, 0.075, 0.08), rough=0.8),
    'seat': mat('Seat', (0.12, 0.13, 0.11), rough=0.85),
    'yellow': mat('EjectHandle', (0.9, 0.7, 0.05), rough=0.5),
    'helmet': mat('Helmet', (0.75, 0.76, 0.78), rough=0.4),
    'visor': mat('Visor', (0.6, 0.4, 0.1), metal=0.8, rough=0.1),
    'flight': mat('FlightSuit', (0.22, 0.25, 0.17), rough=0.9),
    'mfd': mat('MFD', (0.02, 0.05, 0.03), emit=(0.25, 1.0, 0.45), estr=2.5),
    'mfd2': mat('MFDAmber', (0.05, 0.03, 0.0), emit=(1.0, 0.55, 0.1), estr=2.0),
    'hud': mat('HUD', (0.2, 0.9, 0.4), emit=(0.2, 1.0, 0.4), estr=1.0, alpha=0.25),
    'intake': mat('IntakeDark', (0.02, 0.02, 0.025), rough=0.9),
    'noz': mat('NozzleMetal', (0.32, 0.27, 0.22), metal=0.9, rough=0.35),
    'nozin': mat('NozzleInner', (0.10, 0.08, 0.07), metal=0.8, rough=0.5),
    'turbine': mat('Turbine', (0.05, 0.05, 0.05), metal=0.7, rough=0.4, emit=(1.0, 0.35, 0.08), estr=0.6),
    'missile': mat('Missile', (0.85, 0.86, 0.84), rough=0.45),
    'band': mat('MissileBand', (0.85, 0.65, 0.05), rough=0.5),
    'seeker': mat('Seeker', (0.15, 0.12, 0.10), metal=0.9, rough=0.15),
    'pylon': mat('Pylon', (0.45, 0.48, 0.52), metal=0.3, rough=0.55),
    'red': mat('NavRed', (1, 0.05, 0.05), emit=(1, 0.05, 0.03), estr=6),
    'green': mat('NavGreen', (0.05, 1, 0.2), emit=(0.05, 1, 0.2), estr=6),
    'white': mat('NavWhite', (1, 1, 1), emit=(1, 1, 1), estr=5),
    'form': mat('FormationLight', (0.6, 1, 0.3), emit=(0.55, 1, 0.3), estr=3),
    'probe': mat('Probe', (0.6, 0.6, 0.62), metal=0.9, rough=0.3),
}
MATS = list(M.values()); MI = {k: MATS.index(v) for k, v in M.items()}

# ---------------------------------------------------------------- geometry accumulator
V, F, FM, FS, FUV = [], [], [], [], []
def add(verts, faces, m, smooth=True, uvs=None):
    """uvs: list per vertex (u,v) or None -> top projection."""
    o = len(V); V.extend(verts)
    for f in faces:
        F.append([o + i for i in f]); FM.append(MI[m]); FS.append(smooth)
        FUV.append([uvs[i] if uvs else uv(verts[i][0], verts[i][1]) for i in f])

def grid(rows, m, closed_u=True, smooth=True, uvs=None, flip=False):
    """rows: list of rings (list of points). Builds quad strip surface."""
    n = len(rows[0]); verts = [p for r in rows for p in r]
    faces = []
    for i in range(len(rows) - 1):
        for j in range(n if closed_u else n - 1):
            a, b = i * n + j, i * n + (j + 1) % n
            c, d = (i + 1) * n + (j + 1) % n, (i + 1) * n + j
            faces.append([a, d, c, b] if flip else [a, b, c, d])
    add(verts, faces, m, smooth, [u for r in uvs for u in r] if uvs else None)
    return len(V) - len(verts)

def cap(ring, m, smooth=False, flip=False, centre=None):
    c = centre or tuple(sum(p[k] for p in ring) / len(ring) for k in range(3))
    verts = list(ring) + [c]; n = len(ring)
    faces = [[i, (i + 1) % n, n] if not flip else [(i + 1) % n, i, n] for i in range(n)]
    add(verts, faces, m, smooth)

def lathe(profile, axis_pt, m, seg=24, smooth=True, cap_end=False, flip=False, axis='x', squash=(1, 1)):
    """profile: list of (t, r) along axis; revolve around axis through axis_pt."""
    rows = []
    for t, r in profile:
        ring = []
        for k in range(seg):
            a = 2 * math.pi * k / seg
            dy, dz = r * math.cos(a) * squash[0], r * math.sin(a) * squash[1]
            if axis == 'x': ring.append((axis_pt[0] + t, axis_pt[1] + dy, axis_pt[2] + dz))
            else: ring.append((axis_pt[0] + dy, axis_pt[1] + dz, axis_pt[2] + t))
        rows.append(ring)
    grid(rows, m, smooth=smooth, flip=flip)
    if cap_end: cap(rows[-1], m)
    return rows

def box(c, s, m, rot_y=0.0, smooth=False):
    cx, cy, cz = c; sx, sy, sz = s[0] / 2, s[1] / 2, s[2] / 2
    pts = []
    for x, y, z in [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]:
        X, Z = x * sx, z * sz
        ca, sa = math.cos(rot_y), math.sin(rot_y)
        pts.append((cx + X * ca + Z * sa, cy + y * sy, cz - X * sa + Z * ca))
    add(pts, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], m, smooth)

def sphere(c, r, m, seg=16, rings=10, sc=(1, 1, 1)):
    rows = []
    for i in range(1, rings):
        th = math.pi * i / rings
        rows.append([(c[0] + r * sc[0] * math.cos(th), c[1] + r * sc[1] * math.sin(th) * math.cos(2 * math.pi * k / seg),
                      c[2] + r * sc[2] * math.sin(th) * math.sin(2 * math.pi * k / seg)) for k in range(seg)])
    grid(rows, m)
    cap(rows[0], m, True, flip=True, centre=(c[0] + r * sc[0], c[1], c[2]))
    cap(rows[-1], m, True, centre=(c[0] - r * sc[0], c[1], c[2]))

# ---------------------------------------------------------------- fuselage
NR = 64
xs = []
x = SECTIONS[0][0]
while x > SECTIONS[-1][0]:
    xs.append(x); x -= 0.06 if x > 8.0 else 0.16
xs.append(SECTIONS[-1][0])
rows = [[ring_point(x, 2 * math.pi * k / NR) for k in range(NR)] for x in xs]
# cockpit opening: drop top faces inside the canopy footprint
cxc = (CANOPY['x0'] + CANOPY['x1']) / 2; cax = (CANOPY['x0'] - CANOPY['x1']) / 2
def in_canopy(p, shrink=0.93):
    fx = (p[0] - cxc) / (cax * shrink)
    return abs(fx) < 1 and abs(p[1]) < CANOPY['width'] * shrink * math.sqrt(1 - fx * fx) and p[2] > 0.3
verts = [p for r in rows for p in r]; faces = []
for i in range(len(rows) - 1):
    for j in range(NR):
        q = [i * NR + j, i * NR + (j + 1) % NR, (i + 1) * NR + (j + 1) % NR, (i + 1) * NR + j]
        ctr = tuple(sum(verts[k][a] for k in q) / 4 for a in range(3))
        if not in_canopy(ctr): faces.append([q[0], q[3], q[2], q[1]])
add(verts, faces, 'skin')
cap(rows[-1], 'skin', flip=True)

# cockpit tub (inside, dark) - half ellipsoid hanging below the opening
tub = []
for i in range(1, 15):
    fx = -1 + 2 * i / 15; x = cxc + fx * cax * 0.95; w = CANOPY['width'] * 0.93 * math.sqrt(1 - fx * fx)
    tub.append([(x, w * math.cos(a), 0.66 - 0.5 * math.sqrt(1 - fx * fx) * math.sin(a)) for a in [math.pi * k / 12 for k in range(13)]])
grid(tub, 'cockpit', closed_u=False, flip=True)

# ---------------------------------------------------------------- canopy (glass + frame)
cz = CANOPY['z']; ch = CANOPY['height']; cw = CANOPY['width']
crow = []
for i in range(0, 25):
    fx = -1 + 2 * i / 24; x = cxc + fx * cax
    r = math.sqrt(max(0, 1 - fx * fx)) ** 0.8
    prof = r * (1 - 0.35 * max(0, fx))          # sharper windscreen at the front
    crow.append([(x, cw * r * math.cos(a), cz + ch * prof * math.sin(a)) for a in [math.pi * k / 20 for k in range(21)]])
grid(crow, 'glass', closed_u=False)
# frame: windscreen bow + rear arch + sill rails
for fx in (0.42, -0.86):
    x = cxc + fx * cax; r = math.sqrt(max(0, 1 - fx * fx)) ** 0.8; prof = r * (1 - 0.35 * max(0, fx))
    arc = [(x, cw * r * math.cos(a) * 1.02, cz + ch * prof * math.sin(a) * 1.02) for a in [math.pi * k / 20 for k in range(21)]]
    grid([[(p[0] + .045, p[1], p[2]) for p in arc], [(p[0] - .045, p[1], p[2]) for p in arc]], 'frame', closed_u=False)
for s in (1, -1):
    rail = [(cxc + fx * cax, s * cw * math.sqrt(max(0, 1 - fx * fx)) ** 0.8 * 1.01, cz + 0.02) for fx in [-1 + 2 * i / 24 for i in range(25)]]
    grid([rail, [(p[0], p[1], p[2] + 0.06) for p in rail]], 'frame', closed_u=False)

# ---------------------------------------------------------------- cockpit interior
px = cxc - 0.15
box((px - 0.15, 0, 0.42), (0.55, 0.5, 0.12), 'seat')                         # seat pan
box((px - 0.48, 0, 0.72), (0.14, 0.5, 0.7), 'seat', rot_y=-0.28)             # backrest
box((px - 0.6, 0, 1.0), (0.18, 0.42, 0.2), 'seat', rot_y=-0.28)            # headbox
box((px - 0.52, 0, 1.11), (0.08, 0.22, 0.05), 'yellow')                        # ejection handle
for s in (1, -1):
    box((px - 0.52, s * 0.06, 1.13), (0.06, 0.04, 0.08), 'yellow')
# pilot
box((px - 0.2, 0, 0.66), (0.36, 0.42, 0.48), 'flight', rot_y=-0.25)          # torso
box((px + 0.25, 0, 0.5), (0.6, 0.32, 0.16), 'flight')                          # legs
sphere((px - 0.15, 0, 1.0), 0.14, 'helmet', sc=(1.1, 1, 1.05))
sphere((px - 0.05, 0, 0.98), 0.12, 'visor', sc=(0.6, 1.02, 0.7))
for s in (1, -1):
    box((px + 0.05, s * 0.24, 0.65), (0.4, 0.09, 0.09), 'flight', rot_y=0.4)    # arms
# instrument panel + coaming + MFDs
ipx = cxc + 0.55
box((ipx, 0, 0.72), (0.08, 0.78, 0.36), 'cockpit', rot_y=0.35)
box((ipx + 0.12, 0, 0.92), (0.3, 0.7, 0.06), 'cockpit')                       # glare shield
for dy, mm in ((-0.24, 'mfd'), (0, 'mfd2'), (0.24, 'mfd')):
    box((ipx - 0.05, dy, 0.73), (0.02, 0.2, 0.18), mm, rot_y=0.35)
add([(ipx + 0.05, -0.12, 0.98), (ipx + 0.05, 0.12, 0.98), (ipx + 0.1, 0.12, 1.16), (ipx + 0.1, -0.12, 1.16)], [[0, 1, 2, 3]], 'hud', False)
box((px + 0.25, 0, 0.62), (0.03, 0.03, 0.22), 'cockpit')                       # stick
for s in (1, -1):                                                               # side consoles with buttons
    box((px, s * 0.36, 0.58), (0.9, 0.12, 0.06), 'cockpit')
    for i in range(6):
        box((px - 0.3 + i * 0.12, s * 0.36, 0.615), (0.04, 0.05, 0.02), 'mfd2' if i % 3 == 0 else 'frame')
    box((px - 0.1, s * 0.33, 0.68), (0.12, 0.05, 0.1), 'frame')                 # throttle / grip

# ---------------------------------------------------------------- lifting surfaces (NACA symmetric airfoil)
def naca(s, t):
    return 5 * t * (0.2969 * math.sqrt(s) - 0.126 * s - 0.3516 * s * s + 0.2843 * s ** 3 - 0.1036 * s ** 4)

def lifting(d, mirror=True, nspan=10, nch=16, tail_uv=None):
    for side in ((1, -1) if mirror else (1,)):
        P = lambda p: Vector((p[0], side * p[1], p[2]))
        rle, rte, tle, tte = P(d['rle']), P(d['rte']), P(d['tle']), P(d['tte'])
        nrm = (rte - rle).cross(tle - rle).normalized()
        if nrm.z < 0 and abs(nrm.z) > 0.5: nrm = -nrm
        spn = ((tle + tte) / 2 - (rle + rte) / 2).normalized()
        ss = [0.5 * (1 - math.cos(math.pi * i / nch)) for i in range(nch + 1)]
        rows, uvr = [], []
        for i in range(nspan + 1):
            f = i / nspan
            le, te = rle.lerp(tle, f), rte.lerp(tte, f); c = (te - le).length
            t = d['tr'] * (1 - f) + d['tt'] * f
            top = [le + (te - le) * s + nrm * naca(s, t) * c for s in ss]
            bot = [le + (te - le) * s - nrm * naca(s, t) * c for s in reversed(ss[1:-1])]
            ring = [tuple(p) for p in top + bot]; rows.append(ring)
            if tail_uv:
                dx, y0 = TAIL_UV[side]
                base = rle.lerp(rte, 0)
                uvr.append([uv(p[0] + dx, y0 + (Vector(p) - rle).dot(spn)) for p in ring])
        chord = (rte - rle).normalized()
        flip = chord.cross(spn).dot(nrm) > 0
        grid(rows, 'skin', uvs=uvr if tail_uv else None, flip=flip)
        cap(rows[-1], 'skin', flip=not flip)
        yield side, rle, rte, tle, tte, nrm

wing_data = list(lifting(WING))
list(lifting(HSTAB, nspan=6))
vt = list(lifting(VTAIL, nspan=8, tail_uv=True))

# ---------------------------------------------------------------- intakes
I = INTAKE
for s in (1, -1):
    yi, yo = s * I['y_in'], s * I['y_out']
    front = [(I['x_front'], yi, I['z_top']), (I['x_front'] - 0.45, yo, I['z_top'] - 0.05),
             (I['x_front'] - 0.55, yo, I['z_bot'] + 0.08), (I['x_front'] - 0.1, yi, I['z_bot'])]
    back = [(I['x_back'] - 1.6, yi * 0.98, I['z_top'] - 0.05), (I['x_back'] - 1.6, s * 1.78, I['z_top'] - 0.1),
            (I['x_back'] - 1.6, s * 1.78, I['z_bot'] + 0.12), (I['x_back'] - 1.6, yi * 0.98, I['z_bot'] + 0.05)]
    lip = 0.06
    inner = [(p[0] - 0.05, p[1] - s * lip * (1 if k in (1, 2) else -1), p[2] - lip * (1 if k in (0, 1) else -1)) for k, p in enumerate(front)]
    grid([front, back], 'skin', flip=s < 0)
    grid([front, inner], 'skin', flip=s > 0)
    deep = [(p[0] - 0.9, p[1] * 0.97, p[2] * 0.9) for p in inner]
    grid([inner, deep], 'intake', flip=s < 0)
    cap(deep, 'intake')
    # boundary-layer splitter plate
    box((I['x_front'] + 0.05, s * (I['y_in'] - 0.04), (I['z_top'] + I['z_bot']) / 2), (0.5, 0.03, I['z_top'] - I['z_bot']), 'pylon')

# ---------------------------------------------------------------- engine nozzles
for (nx, ny, nz) in NOZZLES:
    o = (nx, ny, nz)
    lathe([(0.25, NOZ_R * 1.02), (-0.05, NOZ_R), (-0.55, NOZ_R * 0.93), (-0.95, NOZ_R * 0.84)], o, 'noz', seg=32)
    lathe([(-0.95, NOZ_R * 0.84), (-0.95, NOZ_R * 0.76)], o, 'noz', seg=32)
    lathe([(-0.95, NOZ_R * 0.76), (-0.3, NOZ_R * 0.8), (0.1, NOZ_R * 0.7)], o, 'nozin', seg=32, flip=True)
    # petals: ridges
    for k in range(16):
        a = 2 * math.pi * k / 16
        r = NOZ_R * 0.9
        box((nx - 0.72, ny + r * math.cos(a), nz + r * math.sin(a)), (0.45, 0.02, 0.02), 'nozin')
    # turbine face + spokes
    cap([(nx + 0.1, ny + NOZ_R * 0.7 * math.cos(2 * math.pi * k / 32), nz + NOZ_R * 0.7 * math.sin(2 * math.pi * k / 32)) for k in range(32)], 'turbine', flip=True)
    lathe([(0.05, 0.0), (0.05, 0.12), (-0.15, 0.0)], (nx, ny, nz), 'nozin', seg=16)
    for k in range(10):
        a = 2 * math.pi * k / 10
        box((nx + 0.08, ny + 0.17 * math.cos(a), nz + 0.17 * math.sin(a)), (0.03, 0.03 + 0.25 * abs(math.sin(a)), 0.03 + 0.25 * abs(math.cos(a))), 'nozin')

# ---------------------------------------------------------------- weapons under the wings
def missile(x, y, z, L=3.0, r=0.085):
    lathe([(L * .5, 0.0), (L * .5 - .12, r * .55), (L * .5 - .3, r), (-L * .5, r), (-L * .5 - .01, r * .5)], (x, y, z), 'missile', seg=14, cap_end=True)
    sphere((x + L * .5 - .03, y, z), r * .45, 'seeker', seg=10, rings=6)
    lathe([(L * .5 - .45, r * 1.01), (L * .5 - .58, r * 1.01)], (x, y, z), 'band', seg=14)
    for a in (0, 90, 180, 270):
        ar = math.radians(a + 45)
        for fx, fl in ((L * .5 - .5, .18), (-L * .5 + .15, .26)):
            box((x + fx, y + (r + fl / 2) * math.cos(ar), z + (r + fl / 2) * math.sin(ar)), (0.22, 0.012 + fl * abs(math.cos(ar)) * .7, 0.012 + fl * abs(math.sin(ar)) * .7), 'missile')
for side, rle, rte, tle, tte, nrm in wing_data:
    for f in (0.38, 0.68):
        le, te = rle.lerp(tle, f), rte.lerp(tte, f)
        mid = le.lerp(te, 0.45); zb = mid.z - 0.12
        box((mid.x, mid.y, zb + 0.05), (min(2.0, (le - te).length * 0.6), 0.07, 0.14), 'pylon')
        missile(mid.x + 0.2, mid.y, zb - 0.1, L=2.9 if f < .5 else 2.4)
    # wingtip nav light + formation strip
    tip = tle.lerp(tte, 0.5)
    sphere((tip.x + .35, tip.y + side * 0.04, tip.z), 0.06, 'red' if side > 0 else 'green', seg=10, rings=6)
    box((tip.x - .2, tip.y + side * 0.02, tip.z + .02), (0.6, 0.02, 0.025), 'form')
# formation strips on fuselage and fins, tail light, beacon
for s in (1, -1):
    box((-1.0, s * 1.79, 0.05), (1.2, 0.02, 0.03), 'form')
    box((7.2, s * section(7.2)[0] * 0.98, 0.1), (0.7, 0.02, 0.03), 'form')
for side, rle, rte, tle, tte, nrm in vt:
    sphere(tuple(tte + (tte - tle).normalized() * 0.05), 0.05, 'white', seg=10, rings=6)
box((-2.6, 0, 0.5), (0.12, 0.1, 0.05), 'red')                                  # anti-collision beacon
box((1.5, 0, -0.56), (0.12, 0.1, 0.05), 'red')
# antennas (blades)
for x, z, h in ((0.5, 0.5, 0.18), (-4.8, 0.44, 0.14), (2.2, -0.56, -0.15), (-3.0, -0.5, -0.12)):
    box((x, 0, z + h / 2), (0.25, 0.02, abs(h)), 'pylon', rot_y=0.3)
# pitot probe + AoA vanes
lathe([(0.0, 0.03), (0.7, 0.012), (0.75, 0.0)], (10.35, 0, 0.02), 'probe', seg=10)
for s in (1, -1):
    box((9.0, s * 0.3, 0.05), (0.12, 0.08, 0.01), 'probe')

# ---------------------------------------------------------------- build object
me = bpy.data.meshes.new('JetV2')
me.from_pydata(V, [], F)
for m in MATS: me.materials.append(m)
uvl = me.uv_layers.new(name='UVMap')
for poly, mi, sm, uvs in zip(me.polygons, FM, FS, FUV):
    poly.material_index = mi; poly.use_smooth = sm
    for li, u in zip(poly.loop_indices, uvs):
        uvl.data[li].uv = u
me.validate(); me.update()
ob = bpy.data.objects.new('JetV2', me); bpy.context.scene.collection.objects.link(ob)
bpy.context.view_layer.objects.active = ob; ob.select_set(True)
try:
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40), keep_sharp_edges=True)
except Exception as e:
    print('smooth by angle failed', e)
print('TRIS', sum(len(p.vertices) - 2 for p in me.polygons), 'VERTS', len(me.vertices))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=88,
                          use_selection=True, export_apply=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT.replace('.glb', '.blend'))
print('EXPORTED', OUT, os.path.getsize(OUT))
