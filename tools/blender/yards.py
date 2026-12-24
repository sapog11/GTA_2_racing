"""Czech courtyards and house details (headless Blender): yards.py <out.glb> [preview.png]
One node per kind and material: <kind>_M (lit) / <kind>_L (lamps, on at night). 10 units = 1 m, front = -Y (game +Z)."""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix, noise
OUT = sys.argv[1]; PRE = sys.argv[2] if len(sys.argv) > 2 else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vc import *
rnd = random.Random(5); STEEL, GAL, CONC, WOOD, DW = '#4a5a52', '#9aa1a6', '#8f8d86', '#9a6a3c', '#6a4526'

def cloth(col, x, y, z, w, h, sag=.6, kind='sheet'):
    """hanging laundry in the XZ plane, slightly blown"""
    def f(b):
        nx, nz = 5, 4; R = []
        for j in range(nz + 1):
            v = j / nz; R.append([b.verts.new(((i / nx - .5) * w * (1 - (.1 * v if kind == 'sheet' else 0)), math.sin(i * 1.5 + x) * .5 * v + v * v * 1.6, -v * h)) for i in range(nx + 1)])
        for A, B in zip(R, R[1:]):
            for i in range(nx): b.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
    put(f, TM(x, y, z), col)
def laundry():
    for x in (-24, 24):
        tube(STEEL, [(x, 0, 0), (x, 0, 20)], .75, 6); tube(STEEL, [(x, -13, 20), (x, 13, 20)], .6, 6); tube(STEEL, [(x, -9, 20), (x, 0, 14)], .4, 5); tube(STEEL, [(x, 9, 20), (x, 0, 14)], .4, 5); box(CONC, x, 0, .3, 4, 4, .8)
    for y in (-12, -4, 4, 12): tube('#d8d8d0', [(-24, y, 20.4), (0, y, 19.6), (24, y, 20.4)], .13, 3)
    X = -19
    for c, w, h in (('#f0eee6', 14, 11), ('#4a7ab8', 7, 8), ('#c8323a', 7, 8), ('#f2f2f2', 7, 8)): cloth(c, X + w / 2, -12, 19.8, w, h); X += w + 1
    # trousers, shirt with sleeves
    for x in (-14, -4): cloth('#2a3a5c', x - 1.7, 4, 19.7, 3.1, 11); cloth('#2a3a5c', x + 1.7, 4, 19.7, 3.1, 11)
    for x, c in ((6, '#e8b83a'), (16, '#5a9a5c')): cloth(c, x, 4, 19.7, 6, 8); cloth(c, x - 4, 4, 19.6, 2.4, 3.6); cloth(c, x + 4, 4, 19.6, 2.4, 3.6)
    cloth('#d8a0b8', 6, 12, 19.8, 15, 10); cloth('#e6e0d0', -11, 12, 19.8, 13, 11)
def klepadlo():  # carpet-beating frame, on every Czech estate
    for x in (-13, 13): tube(STEEL, [(x, 0, 0), (x, 0, 16)], .8, 7); box(CONC, x, 0, .3, 4, 4, .8)
    tube(STEEL, [(-13, 0, 16), (13, 0, 16)], .8, 7); tube(STEEL, [(-13, 0, 9), (13, 0, 9)], .5, 6)
    def rug(co): return lin('#7a1f2a') if abs(co.x) > 5.2 or (int((co.z + 30) * .55) % 3 == 0) else lin('#c9a25a')
    for s in (-1, 1): put(lambda b: bmesh.ops.create_grid(b, x_segments=8, y_segments=8, size=.5), TM(-1, s * 1, 11.4 if s < 0 else 12.4, 13, 1, 10.4 if s < 0 else 8.4) @ Matrix.Rotation(PI / 2, 4, 'X'), rug, smooth=False)
    box('#7a1f2a', -1, 0, 16.8, 13, 2.2, .4)
def sandbox():
    for x, y, a, b in ((0, -15, 33, 3), (0, 15, 33, 3), (-15, 0, 3, 27), (15, 0, 3, 27)): rbox(WOOD, x, y, 1.6, a, b, 3.2, .4)
    def sand(co): n = noise.noise(co * .25); return tuple(Vector(lin('#d9bd84')) * (1 + n * .35))
    def f(b):
        bmesh.ops.create_grid(b, x_segments=9, y_segments=9, size=13.6)
        for v in b.verts: v.co.z = 1.3 + noise.noise(v.co * .16) * 1.6 + (4.5 * math.exp(-((v.co.x - 5) ** 2 + (v.co.y - 4) ** 2) / 14))
    put(f, TM(), sand)
    cone('#d8262e', -6, -5, 2.6, 1.4, 1.9, 3, seg=10); tube('#f2c200', [(-1, -8, 1.8), (2.4, -8.6, 2)], .3, 5); rbox('#f2c200', 3.4, -8.8, 2, 2.4, 1.8, .5, .15); rbox('#2a7ad0', 4, 5 - 11, 2.3, 4, 2, 1.6, .3)
def slide():
    for y in (-3.6, 3.6): tube('#d8262e', [(-13, y, 0), (-9, y, 15)], .5, 6); tube('#d8262e', [(-5, y, 0), (-5, y, 22)], .5, 6); tube('#d8262e', [(-9, y, 15), (-9, y, 22), (-5, y, 22)], .45, 6); tube('#e8c21a', [(-5, y, 16), (1, y, 14), (9, y, 5.6), (14, y, 3.2), (18, y, 3)], .55, 6)
    for i in range(5): tube(GAL, [(-12.6 + i * .8, -3.6, 1.6 + i * 3), (-12.6 + i * .8, 3.6, 1.6 + i * 3)], .35, 5)
    rbox(WOOD, -7, 0, 15, 5, 7.4, .8, .2)
    def ch(b):
        R = [[b.verts.new((x, y, z)) for y in (-3.4, 3.4)] for x, z in ((-5, 15.2), (1, 13.2), (9, 4.8), (14, 2.4), (18, 2.2))]
        for A, B in zip(R, R[1:]): b.faces.new((A[0], B[0], B[1], A[1]))
    put(ch, TM(), '#c4ccd2'); tube('#e8c21a', [(15, -3, 0), (15, -3, 2.4)], .4, 5); tube('#e8c21a', [(15, 3, 0), (15, 3, 2.4)], .4, 5)
def swing():
    for x in (-16, 16):
        for s in (-1, 1): tube('#2a6ac0', [(x, s * 8, 0), (x, 0, 23)], .65, 6)
    tube('#2a6ac0', [(-17, 0, 23), (17, 0, 23)], .75, 7)
    for x, a in ((-7, .25), (7, -.12)):
        for o in (-2.6, 2.6): tube(GAL, [(x + o, 0, 23), (x + o, math.sin(a) * 18, 23 - math.cos(a) * 18)], .16, 4)
        rbox('#c8262e' if a > 0 else '#e8b81a', x, math.sin(a) * 18, 23 - math.cos(a) * 18, 6.4, 2.8, .7, .2)
def dome():  # climbing frame
    R = 15; C = ['#d8262e', '#e8c21a', '#2a6ac0', '#3a9a4a']
    for k in range(4): a = k * PI / 4; tube(C[k], [(math.cos(a) * R * math.cos(t * PI / 10), math.sin(a) * R * math.cos(t * PI / 10), R * math.sin(t * PI / 10)) for t in range(11)], .5, 5)
    for j, e in enumerate((.35, .75, 1.15)): tube(C[j], [(math.cos(t * PI / 8) * R * math.cos(e), math.sin(t * PI / 8) * R * math.cos(e), R * math.sin(e)) for t in range(17)], .45, 5)
def pingpong():
    rbox('#5f7f74', 0, 0, 7.8, 27, 15, 1.3, .25); box('#e8ece8', 0, 0, 8.52, 27, .35, .05)
    for s in (-1, 1): box('#e8ece8', 0, s * 7.3, 8.52, 27, .35, .05); box('#e8ece8', s * 13.3, 0, 8.52, .35, 15, .05); rbox(CONC, s * 8, 0, 3.6, 2.6, 11, 7.2, .3)
    box('#8a9298', 0, 0, 9.4, .4, 16, 1.6)
def picnic():
    for y in (-2.6, 0, 2.6): rbox(WOOD, 0, y, 8, 20, 2.3, .8, .15)
    for s in (-1, 1): rbox(WOOD, 0, s * 8.6, 4.7, 20, 3.4, .8, .15)
    for x in (-7, 7): tube(DW, [(x, -8.4, 4.2), (x, 8.4, 4.2)], .6, 4); tube(DW, [(x, -5.6, 0), (x, -1.6, 7.6)], .7, 4); tube(DW, [(x, 5.6, 0), (x, 1.6, 7.6)], .7, 4)
    cone('#3a7a44', 4, 1, 9.5, .55, .55, 2.4, seg=8); cone('#e8e0d0', -3, -1.6, 9, .6, .6, 1.2, seg=8)
def garage():  # one map tile: two garages side by side
    for i, c in ((-1, ('#7c8a78', '#3f6b4a')), (1, ('#a08c74', '#7a3a2a'))):
        x = i * 15; box(c[0], x, 0, 12.5, 29.6, 56, 25); box('#4a4640', x, 0, 25.6, 31, 59, 1.6); box('#b8b4aa', x, -28.2, 11, 24.4, .6, 22); 
        for s in (-1, 1):
            box(c[1], x + s * 5.8, -28.7, 10.4, 11, .7, 20.4)
            for z in (4, 10.4, 16.8): box('#2c2c2c' if i > 0 else '#30503a', x + s * 5.8, -29.1, z, 9.4, .3, .5)
        rbox('#c8c8c0', x + 1.6, -29.3, 10, .7, .6, 2.2, .1); box('#e8e4d8', x - 9, -28.9, 22.6, 3.4, .3, 2); box('#77736a', x, -32, .3, 27, 9, .6)
def dump():  # bins behind a low wall
    for x, y, a, b in ((0, 12, 46, 2), (-22, 2, 2, 20), (22, 2, 2, 20)): box('#a49c8e', x, y, 6.5, a, b, 13); box('#6a665e', x, y, 13.4, a + 1.4, b + 1.4, .9)
    box('#7d7a72', 0, 1, .2, 46, 24, .4)
    for x, c, l in ((-14.5, '#2a5fae', '#1d4686'), (-4.8, '#e0b81e', '#b89414'), (4.9, '#2f7d3c', '#1f5c2a'), (14.6, '#3a3d40', '#26282a')):
        put(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=4, radius1=5.1, radius2=6.2, depth=9), TM(x, 4, 6, rz=PI / 4), c, smooth=False); rbox(l, x, 3.6, 11.1, 9.2, 9.4, 1.6, .5); box('#f0f0ea', x, -.45, 7, 3, .3, 2.6, rx=.12)
        for s in (-1, 1): cone('#1a1a1a', x + s * 3, 1, .9, .9, .9, .8, seg=8, ry=PI / 2)
    ball('#1c1c20', 19, -5, 2, 2.4, s=(1.2, 1, .9), u=8, v=6); rbox('#b08a5a', -19, -4.5, 2, 5, 4, 4, .2, rz=.3)
def door_panel():
    box('#d6d2c8', 0, .6, 14.5, 32, 4, 29); box('#3c4248', 0, -1.5, 12.4, 21, .6, 23)
    for s in (-1, 1): box('#1a242c', s * 5, -1.9, 13, 8.2, .5, 19); box('#aab2b8', s * .9, -2.4, 12, .4, .7, 5)
    box('#aab2b8', 0, -2, 12.4, .8, .7, 23); rbox('#c9c4b8', 0, -9, 27.4, 34, 20, 2.2, .3); box('#b03028', 0, -19.1, 27.4, 34.2, .4, 2.4)
    for s in (-1, 1): tube(GAL, [(s * 14.6, -17, 0), (s * 14.6, -17, 26.6)], .8, 7)
    box('#9b978e', 0, -8, .9, 26, 14, 1.8); box('#a8a49a', 0, -5.5, 2.4, 24, 9, 1.4); box('#c4c8cc', 13.4, -1.8, 13, 3, .7, 6)
    for i in range(6): box('#2a2e32', 12.8 + (i % 2) * 1.3, -2.25, 11 + (i // 2) * 1.7, .7, .2, .9)
    box('#1f4f9c', -13, -1.8, 21, 4, .4, 3.2); box('#ffe2a8', 0, -7, 26.1, 6, 2.2, .5, k='L')
def door_old():
    box('#d9cfba', 0, .4, 14.6, 21, 3.4, 29.2); box('#cbbfa6', 0, -1.6, 29.6, 24, 6, 1.8); box('#d9cfba', 0, -.6, 31.4, 18, 3.6, 2)
    for s in (-1, 1): box('#cbbfa6', s * 9, -1.5, 14, 2.4, 1.4, 28); rbox('#5c3420', s * 3.5, -1.6, 10.6, 6.6, 1, 21, .15); box('#432414', s * 3.5, -2.2, 5.6, 4.4, .4, 7); box('#16202a', s * 3.5, -2.2, 14.8, 4.2, .4, 9); box('#432414', s * 3.5, -2.4, 14.8, .4, .3, 9)
    box('#16202a', 0, -1.9, 24.4, 13.6, .5, 4.6); box('#e8c060', 1.1, -2.6, 10.5, .4, .7, 2.6)
    for i in range(3): box('#a39d92', 0, -4.6 - i * 1.6, 2.6 - i * .95, 19 + i * 2.4, 6 + i * 2.6, 1)
    tube('#1c1c1e', [(11.6, -.6, 21), (11.6, -3.6, 22)], .35, 5); cone('#1c1c1e', 11.6, -3.6, 21.6, 1.7, .5, 1.4, seg=6); ball('#ffd890', 11.6, -3.6, 20, 1.15, 'L', u=7, v=5); box('#1f4f9c', -11.8, -1.4, 19, 3.4, .3, 2.6)
def pipe():  # 100 high, scaled in the game
    tube('#7d6a58', [(0, -2, 1.5), (0, -2, 100)], 1.15, 6); tube('#7d6a58', [(0, -2, 1.6), (0, -5, .8)], 1.2, 6); rbox('#6b5a4a', 0, -2, 98.6, 4.6, 4, 3, .4)
    for z in (22, 48, 74): box('#4c4038', 0, -1.4, z, 3.4, 2.6, .5)
def aerial():
    tube(GAL, [(0, 0, 0), (0, 0, 24)], .42, 5); tube(GAL, [(-8, 0, 22), (9, 0, 22)], .28, 4)
    for i in range(9): tube(GAL, [(-7 + i * 1.9, -3.8 + i * .25, 22), (-7 + i * 1.9, 3.8 - i * .25, 22)], .17, 3)
    tube(GAL, [(-3, 0, 15), (5, 0, 15)], .24, 4)
    for i in range(4): tube(GAL, [(-3 + i * 2.5, -5, 15), (-3 + i * 2.5, 5, 15)], .17, 3)
def dish():
    tube(GAL, [(0, 0, 0), (0, -3.4, 0), (0, -3.8, 1.6)], .4, 5)
    def f(b):
        R = [[b.verts.new((math.cos(t / 14 * math.tau) * r, r * r * .055, math.sin(t / 14 * math.tau) * r)) for t in range(14)] for r in (.2, 2.4, 4.3)]
        for A, B in zip(R, R[1:]):
            for t in range(14): b.faces.new((A[t], A[(t + 1) % 14], B[(t + 1) % 14], B[t]))
    put(f, TM(0, -4.4, 2.6, rx=-.4) @ Matrix.Rotation(PI, 4, 'Z'), '#e2e2dc'); tube(GAL, [(0, -4.6, -1.2), (0, -9, .2)], .22, 4); rbox('#3a3c40', 0, -9.2, .6, 1.1, 1.6, 1.1, .2)
def ac():
    rbox('#e6e6e0', 0, -3.6, 0, 9.4, 4, 7, .3); put(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=14, radius1=2.8, radius2=2.8, depth=.3), TM(-1.4, -5.7, 0, rx=PI / 2), '#3c4044'); box('#c8c8c2', -1.4, -5.95, 0, 5.4, .2, .4); box('#c8c8c2', -1.4, -5.95, 0, .4, .2, 5.4)
    for s in (-1, 1): tube(GAL, [(s * 3.6, 0, -4), (s * 3.6, -5.4, -4)], .35, 4)
KINDS = [laundry, klepadlo, sandbox, slide, swing, dome, pingpong, picnic, garage, dump, door_panel, door_old, pipe, aerial, dish, ac]
MAT = {}
for k in 'ML':
    m = MAT[k] = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; v = nt.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; nt.links.new(v.outputs[0], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .7
tot = {}
for fn in KINDS:
    reset(); fn()
    for k in 'ML':
        if not BM[k].faces: continue
        bmesh.ops.triangulate(BM[k], faces=BM[k].faces)
        me = bpy.data.meshes.new(fn.__name__ + '_' + k); BM[k].to_mesh(me); me.color_attributes.active_color_name = 'Col'; me.color_attributes.render_color_index = me.color_attributes.find('Col'); me.materials.append(MAT[k]); o = bpy.data.objects.new(me.name, me); sc.collection.objects.link(o); tot[fn.__name__] = tot.get(fn.__name__, 0) + len(me.polygons)
print(tot)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_vertex_color='ACTIVE', export_active_vertex_color_when_no_material=True, export_animations=False)
if PRE:
    for i, fn in enumerate(KINDS):
        for o in sc.objects:
            if o.name[:-2] == fn.__name__ and o.type == 'MESH':
                o.location = ((i % 6) * 66, -(i // 6) * 95, 0)
                if fn is pipe: o.scale = (1, 1, .5)
                if fn in (dish, ac, aerial): o.scale = (2, 2, 2); o.location.z = 12 if fn is not aerial else 0
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.7, .8, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .7
    s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3; s.rotation_euler = (.8, .4, 0); sc.collection.objects.link(s); pl = bpy.data.meshes.new('p'); pl.from_pydata([(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)], [], [(0, 1, 2, 3)]); sc.collection.objects.link(bpy.data.objects.new('p', pl))
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c; d = Vector((.35, -1, .75)).normalized(); c.data.type = 'ORTHO'; c.data.ortho_scale = 420; c.location = Vector((165, -90, 8)) + d * 600; c.data.clip_end = 2000; c.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 16; r.resolution_x = 1500; r.resolution_y = 950; r.filepath = PRE; sc.view_settings.view_transform = 'Standard'; r.threads_mode = 'FIXED'; r.threads = 3; bpy.ops.render.render(write_still=True)
