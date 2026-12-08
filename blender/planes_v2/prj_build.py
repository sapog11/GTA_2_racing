# Projectiles for the game, one GLB with vertex-coloured meshes (cheap for InstancedMesh):
#   rocket  - S-8 style unguided aircraft rocket       missile - guided air-to-air missile (white, seeker, canards)
#   rpg     - PG-7 style RPG grenade (ground)           grenade - F-1 "limonka" hand grenade
#   bomb    - FAB/Mk-82 style low-drag bomb             shell   - 30 mm cannon round / casing
# Every mesh is normalised: nose at x=+0.5, tail at x=-0.5 (length 1), body radius 1 in y/z,
# so the game scales it with (length, radius, radius).
# usage: blender -b --factory-startup --python prj_build.py -- <out.glb>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
from lib import reset, mat, Builder

OUT = sys.argv[sys.argv.index('--') + 1:][0]
reset()
C = {
    'olive': (0.20, 0.24, 0.13), 'olive2': (0.28, 0.30, 0.17), 'dark': (0.07, 0.07, 0.075), 'grey': (0.55, 0.57, 0.6),
    'steel': (0.45, 0.46, 0.48), 'white': (0.86, 0.87, 0.86), 'yellow': (0.95, 0.72, 0.05), 'red': (0.75, 0.06, 0.05),
    'brown': (0.4, 0.22, 0.08), 'brass': (0.78, 0.58, 0.22), 'copper': (0.72, 0.36, 0.18), 'black': (0.025, 0.025, 0.03),
    'glass': (0.25, 0.2, 0.12), 'blue': (0.1, 0.25, 0.6),
}
M = {k: mat(k, v, rough=0.5) for k, v in C.items()}
B = Builder(M)
seg = 20

def fins(x0, x1, r_root, r_tip, n, m, sweep=0.0, th=0.006, phase=0.0, part=None):
    for k in range(n):
        a = phase + 2 * math.pi * k / n
        ca, sa = math.cos(a), math.sin(a)
        P = lambda x, r: (x, r * ca, r * sa)
        n_ = (-sa * th, ca * th)
        pts = [P(x0, r_root), P(x1, r_root), P(x1 + sweep, r_tip), P(x0 - (x0 - x1) * 0.35 + sweep, r_tip)]
        top = [(p[0], p[1] + n_[0], p[2] + n_[1]) for p in pts]; bot = [(p[0], p[1] - n_[0], p[2] - n_[1]) for p in pts]
        B.add(top + bot, [[0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]], m, smooth=False)

DIM = {}
# ---------------------------------------------------------------- S-8 unguided rocket (1.57 m, d 0.08)
B.use('rocket'); L, R = 1.57, 0.04; DIM['rocket'] = (L, R)
x = -L / 2
B.lathe([(0, 0.0), (0, 0.034), (0.03, 0.036), (0.03, R)], (x, 0, 0), 'dark', seg=seg)
B.lathe([(0.03, R), (0.95, R)], (x, 0, 0), 'olive', seg=seg)
B.lathe([(0.95, R), (1.0, R)], (x, 0, 0), 'red', seg=seg)
B.lathe([(1.0, R), (1.22, R), (1.40, 0.03), (1.52, 0.012), (1.57, 0.0)], (x, 0, 0), 'grey', seg=seg)
fins(x + 0.2, x + 0.04, R, R * 2.4, 6, 'dark', sweep=-0.03)
# ---------------------------------------------------------------- guided missile (2.9 m, d 0.127)
B.use('missile'); L, R = 2.9, 0.0635; DIM['missile'] = (L, R)
x = -L / 2
B.lathe([(0, 0.0), (0, 0.05), (0.04, R)], (x, 0, 0), 'black', seg=seg)
B.lathe([(0.04, R), (1.3, R)], (x, 0, 0), 'white', seg=seg)
B.lathe([(1.3, R), (1.38, R)], (x, 0, 0), 'brown', seg=seg)
B.lathe([(1.38, R), (2.3, R)], (x, 0, 0), 'white', seg=seg)
B.lathe([(2.3, R), (2.4, R)], (x, 0, 0), 'yellow', seg=seg)
B.lathe([(2.4, R), (2.7, R), (2.82, 0.045)], (x, 0, 0), 'white', seg=seg)
B.lathe([(2.82, 0.045), (2.87, 0.03), (2.9, 0.0)], (x, 0, 0), 'glass', seg=seg)
fins(x + 0.42, x + 0.02, R, R * 4.2, 4, 'white', sweep=-0.05, phase=math.pi / 4)
fins(x + 2.42, x + 2.22, R, R * 2.6, 4, 'white', sweep=-0.02, phase=math.pi / 4)
for k in range(4):                                           # rollerons at the tail-fin tips
    a = math.pi / 4 + k * math.pi / 2
    B.lathe_axis([(-0.004, 0), (-0.004, 0.03), (0.004, 0.03), (0.004, 0)], (x + 0.06, R * 4.0 * math.cos(a), R * 4.0 * math.sin(a)),
                 (-math.sin(a), math.cos(a), 0) if False else (0, -math.sin(a), math.cos(a)), 'steel', seg=10)
# ---------------------------------------------------------------- PG-7 RPG grenade (0.95 m, warhead d 0.085, tube d 0.04)
B.use('rpg'); L, R = 0.95, 0.0425; DIM['rpg'] = (L, R)
x = -L / 2
B.lathe([(0, 0.0), (0, 0.016), (0.25, 0.02)], (x, 0, 0), 'dark', seg=seg)            # tail boom
B.lathe([(0.25, 0.02), (0.27, 0.024), (0.5, 0.024)], (x, 0, 0), 'olive2', seg=seg)   # motor
B.lathe([(0.5, 0.024), (0.56, 0.036), (0.62, R), (0.72, R), (0.82, 0.03), (0.88, 0.016), (0.9, 0.012)], (x, 0, 0), 'olive', seg=seg)
B.lathe([(0.9, 0.012), (0.95, 0.006), (0.95, 0.0)], (x, 0, 0), 'steel', seg=seg)       # piezo nose fuse
fins(x + 0.09, x + 0.01, 0.018, 0.085, 4, 'dark', sweep=-0.01, phase=math.pi / 4)
# ---------------------------------------------------------------- F-1 hand grenade (body 0.1 m + fuse)
B.use('grenade'); L, R = 0.13, 0.03; DIM['grenade'] = (L, R)
x = -L / 2
rows = []
for i in range(19):
    t = i / 18; xx = x + 0.1 * t; r = R * math.sin(math.pi * t) ** 0.6
    ring = []
    for k in range(30):
        a = 2 * math.pi * k / 30; bump = 1.0 if (k % 3 and i % 3) else 0.9
        ring.append((xx, r * bump * math.cos(a), r * bump * math.sin(a)))
    rows.append(ring)
B.grid(rows, 'olive', smooth=False)
B.lathe([(0.1, 0.01), (0.115, 0.01), (0.115, 0.007), (0.13, 0.007), (0.13, 0.0)], (x, 0, 0), 'steel', seg=12)
B.box((x + 0.07, 0.0, 0.028), (0.08, 0.012, 0.004), 'steel', rot_y=-0.35)              # spoon lever
B.lathe_axis([(-0.002, 0.0), (-0.002, 0.012), (0.002, 0.012), (0.002, 0.0)], (x + 0.12, 0.014, 0), (0, 0, 1), 'steel', seg=10)  # pin ring
# ---------------------------------------------------------------- low-drag bomb (2.2 m, d 0.27)
B.use('bomb'); L, R = 2.2, 0.135; DIM['bomb'] = (L, R)
x = -L / 2
B.lathe([(0, 0.0), (0, 0.04), (0.45, 0.085), (0.6, 0.11), (0.62, 0.12)], (x, 0, 0), 'olive2', seg=seg)  # tail cone
B.lathe([(0.62, 0.12), (0.9, R), (1.55, R), (1.8, 0.12), (1.95, 0.095)], (x, 0, 0), 'olive', seg=seg)
B.lathe([(1.95, 0.095), (2.02, 0.08)], (x, 0, 0), 'yellow', seg=seg)
B.lathe([(2.02, 0.08), (2.14, 0.05), (2.18, 0.03), (2.2, 0.0)], (x, 0, 0), 'olive', seg=seg)
B.lathe([(1.15, R + 0.002), (1.19, R + 0.002)], (x, 0, 0), 'yellow', seg=seg)
fins(x + 0.48, x + 0.02, 0.06, R * 2.0, 4, 'olive2', sweep=0.0, phase=math.pi / 4, th=0.006)
for k in range(2):                                           # suspension lugs
    B.box((x + 0.95 + k * 0.4, 0, R + 0.02), (0.05, 0.02, 0.04), 'steel')
# ---------------------------------------------------------------- 30 mm round: brass casing + projectile with copper band
B.use('shell'); L, R = 0.29, 0.0165; DIM['shell'] = (L, R)
x = -L / 2
B.lathe([(0, 0.0), (0, 0.018), (0.008, 0.018), (0.01, 0.015), (0.016, R), (0.15, R), (0.17, 0.0155)], (x, 0, 0), 'brass', seg=16)
B.lathe([(0.17, 0.0155), (0.18, 0.0155), (0.18, 0.0152)], (x, 0, 0), 'copper', seg=16)
B.lathe([(0.18, 0.0152), (0.23, 0.015), (0.265, 0.01), (0.285, 0.004), (0.29, 0.0)], (x, 0, 0), 'steel', seg=16)
B.lathe([(0.235, 0.0151), (0.25, 0.0135)], (x, 0, 0), 'red', seg=16)

# ---------------------------------------------------------------- bake material colours to vertex colours, normalise, export
objs = B.build()
one = bpy.data.materials.new('prj'); one.use_nodes = True
nt = one.node_tree; bsdf = nt.nodes['Principled BSDF']; ca = nt.nodes.new('ShaderNodeVertexColor'); ca.layer_name = 'Col'
nt.links.new(ca.outputs['Color'], bsdf.inputs['Base Color']); bsdf.inputs['Metallic'].default_value = 0.4; bsdf.inputs['Roughness'].default_value = 0.45
for ob in objs:
    me = ob.data
    col = me.color_attributes.new('Col', 'BYTE_COLOR', 'CORNER')
    for p in me.polygons:
        c = me.materials[p.material_index].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
        for li in p.loop_indices: col.data[li].color = (c[0], c[1], c[2], 1)
    me.materials.clear(); me.materials.append(one)
    L, R = DIM[ob.name]
    me.transform(Matrix.Diagonal((1 / L, 1 / R, 1 / R, 1)))
    me.update()
    print('PRJ', ob.name, len(me.polygons))
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=True, export_vertex_color='ACTIVE',
                          export_materials='EXPORT')
print('EXPORTED', OUT, os.path.getsize(OUT))
