# Koncept Z 1 with its armour for the web zombie mode: body + kit + wheels of the PC game, fewer triangles, atlases scaled down.
# blender -b -P z1z.py -- <out.glb> [picture.png]
import bpy, bmesh, math, sys, os, tempfile
from mathutils import Matrix, Vector as V
A = sys.argv[sys.argv.index('--') + 1:]; U = 'C:/Users/Office/Desktop/Gonochki-models/deploy-kz/unity/Usti/Assets/'; T = tempfile.mkdtemp()
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; D = bpy.data
def load(f):
    old = set(D.objects); bpy.ops.import_scene.gltf(filepath=U + 'Models/' + f); new = [o for o in D.objects if o not in old]
    for o in new:
        if o.type == 'MESH': M = o.matrix_world.copy(); o.parent = None; o.data.transform(M); o.matrix_world = Matrix()
    keep = [o for o in new if o.type == 'MESH']; [D.objects.remove(o) for o in new if o not in set(keep)]
    return keep
def only(*o): bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in o]; bpy.context.view_layer.objects.active = o[-1]
def join(name, os_):
    only(*os_)
    if len(os_) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active; o.name = o.data.name = name; return o
def light(o, goal, ang=32):
    only(o); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=2e-4); bmesh.ops.triangulate(bm, faces=bm.faces[:]); bm.to_mesh(o.data); bm.free(); n = len(o.data.polygons)
    if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    if goal < n: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = goal / n; bpy.ops.object.modifier_apply(modifier='d')
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); print('LIGHT', o.name, n, '->', len(o.data.polygons)); return o
def split(o):
    only(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT'); return list(bpy.context.selected_objects)
mk = lambda o: o.data.materials[0].name.split('.')[0]
def mat(n, col, met, ro, em=None, es=1):
    m = D.materials.new(n); m.use_nodes = True; b = next(x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = met; b.inputs['Roughness'].default_value = ro
    if em: b.inputs['Emission Color'].default_value = (*em, 1); b.inputs['Emission Strength'].default_value = es
    return m
def atlas(n, src, N):
    import numpy as np
    m = mat(n, (1, 1, 1), 1, 1); nt = m.node_tree; b = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED')
    def tex(tag, size, f=None):
        i = D.images.load(U + f'Textures/{src}_{tag}.png'); i.colorspace_settings.name = 'sRGB' if tag == 'color' else 'Non-Color'; i.scale(size, size)
        if f: p = np.empty(size * size * 4, 'f'); i.pixels.foreach_get(p); i.pixels.foreach_set(f(p.reshape(-1, 4)).ravel()); i.update()
        j = D.images.new(f'{n}_{tag}', size, size); j.colorspace_settings.name = i.colorspace_settings.name; q = np.empty(size * size * 4, 'f'); i.pixels.foreach_get(q); q[3::4] = 1; j.pixels.foreach_set(q); j.filepath_raw = f'{T}/{n}_{tag}.png'; j.file_format = 'PNG'; j.save(); t = nt.nodes.new('ShaderNodeTexImage'); t.image = j; return t
    c = tex('color', N); nt.links.new(c.outputs[0], b.inputs['Base Color'])
    def orm(p): o = p.copy(); o[:, 0] = p[:, 1]; o[:, 1] = 1 - p[:, 3]; o[:, 2] = p[:, 0]; return o
    r = tex('mask', N // 2, orm); s = nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(r.outputs[0], s.inputs[0]); nt.links.new(s.outputs[1], b.inputs['Roughness']); nt.links.new(s.outputs[2], b.inputs['Metallic'])
    k = tex('normal', N); nm = nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(k.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal']); return m
BA, KA = atlas('z_body', 'z1body', 1024), atlas('z_kit', 'z1kit', 1024)
FL = dict(dark=mat('z_dark', (.018, .018, .02), .3, .5), glass=mat('z_glass', (.012, .016, .02), .1, .07), blue=mat('z_blue', (.02, .1, .2), 0, .4, (.12, .6, 1), 2.2), white=mat('z_lamp', (.8, .85, .9), 0, .2, (.86, .93, 1), 2.6), red=mat('z_red', (.4, .01, .01), 0, .3, (1, .03, .05), 2), chrome=mat('z_chrome', (.6, .6, .62), .9, .2), decal=None)
def setm(o, m): o.data.materials.clear(); o.data.materials.append(m); [setattr(p, 'material_index', 0) for p in o.data.polygons]
body = {o.name.split('.')[0]: o for o in load('Z1Body.glb')}; dec = body['Trim_Decal'].data.materials[0]
kit = {o.name.split('.')[0]: o for o in load('Z1Kit.glb')}; W = [o for o in load('z1.glb')]
B = light(body['Body_Main'], 12500); setm(B, BA); B.name = 'Body_Main'
dk = light(join('Trim_Dark', [body['Trim_Dark'], body['Trim_Int']]), 5500); setm(dk, FL['dark'])
gl = light(body['Glass'], 1500); de = light(body['Trim_Decal'], 1700); ch = light(body['Trim_Chrome'], 400); setm(ch, FL['chrome']); ch.name = 'Trim_Chrome'
bl, wh, rd = [light(body['Lamp_Accent'], 900)], [body['Lamp_Head']], [body['Lamp_Rear']]; at = []; gg = [gl]
for nm, goal in (('Armor', 11000), ('Details', 9000)):
    o = kit[nm]; light(o, goal)
    for q in split(o):
        k = mk(q); (bl if k == 'glow' else wh if k == 'lamp' else rd if k == 'lamp_red' else gg if k == 'tint' else at).append(q)
KT = join('Trim_Kit', at); setm(KT, KA)
def group(n, L, m): o = join(n, L); setm(o, m); return o
GL = group('Glass', gg, FL['glass']); BL = group('Lamp_Accent', bl, FL['blue']); WH = group('Lamp_Head', wh, FL['white']); RD = group('Lamp_Rear', rd, FL['red'])
UP = [B, dk, de, ch, KT, GL, BL, WH, RD]
for o in UP: o.data.transform(Matrix.Translation((0, 0, .04)))
# wheels of the web model: length 1, front = +X there
Q = Matrix.Rotation(-math.pi / 2, 4, 'Z') @ Matrix.Scale(4.6, 4); wh4, cal = [], []
for o in W:
    n = o.name.split('.')[0]
    if n.startswith(('Wheel_', 'Caliper')): o.data.transform(Q); (wh4 if n[0] == 'W' else cal).append(o)
    else: D.objects.remove(o)
tyre = mat('z_tyre', (.017, .0165, .016), 0, .88); rim = mat('z_rim', (.05, .052, .058), .7, .35)
CA = join('Trim_Caliper', cal)
steel = mat('z_ring', (.30, .20, .035), .5, .45)
def new(n, bm, m, ang=35):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); d = D.meshes.new(n); bm.to_mesh(d); bm.free(); o = D.objects.new(n, d); sc.collection.objects.link(o); setm(o, m); only(o); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); return o
def lathe(bm, prof, c, seg):
    rr = [[bm.verts.new(c + V((x, r * math.cos(t), r * math.sin(t)))) for x, r in prof] for t in (2 * math.pi * k / seg for k in range(seg))]
    for k in range(seg):
        for i in range(len(prof) - 1): bm.faces.new((rr[k][i], rr[k][i + 1], rr[(k + 1) % seg][i + 1], rr[(k + 1) % seg][i]))
def block(bm, c, t, x0, x1, r0, r1, w, skew):
    # a rubber block across the tread: narrower at the top, skewed like a chevron
    vs = []
    for r, k in ((r0, 1), (r1, .78)):
        for x, s in ((x0, -1), (x1, 1)):
            for e in (-1, 1): q = t + e * w * k / 2 / r1 + skew * (s + 1) / 2; vs.append(bm.verts.new(c + V((x if r == r0 else x0 + (x - x0) * .97, r * math.cos(q), r * math.sin(q)))))
    for f in ((4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)): bm.faces.new([vs[i] for i in f])
def tread(c, R, W, sd):
    bm = bmesh.new(); h = W * .5; k = R - .028; ri = R * .66
    lathe(bm, [(-h * .74, ri), (-h * .98, ri + .035), (-h, R * .82), (-h * .9, k - .012), (-h * .7, k), (h * .7, k), (h * .9, k - .012), (h, R * .82), (h * .98, ri + .035), (h * .74, ri)], c, 30); N = 17
    for i in range(N):
        t = 2 * math.pi * i / N; p = 2 * math.pi / N
        for s, o in ((-1, 0), (1, p / 2)):
            block(bm, c, t + o, s * .012, s * h * .62, k - .004, R + .002, .052, .13); long = i % 2          # chevron
            block(bm, c, t + o + p * .5, s * h * .55, s * h * (1.0 if long else .93), k - .02, R - .002, .062, .06)   # shoulder
            x = s * h; q = t + o + p * .5; vs = []                                                                # lug on the side wall
            for r in (R * (.80 if long else .87), R * .955):
                for e in (-1, 1): vs.append(bm.verts.new(c + V((x * 1.0, r * math.cos(q + e * .05), r * math.sin(q + e * .05))))); vs.append(bm.verts.new(c + V((x * 1.075, r * math.cos(q + e * .038), r * math.sin(q + e * .038)))))
            for f in ((1, 3, 7, 5), (0, 1, 5, 4), (2, 6, 7, 3), (0, 2, 3, 1), (4, 5, 7, 6)): bm.faces.new([vs[i_] for i_ in f])
    return new('t', bm, tyre, 28)
def ring(c, R, W, sd):
    # bead lock: a painted steel ring with bolts on the outer side
    bm = bmesh.new(); x = sd * W * .5; r0, r1 = R * .60, R * .695
    lathe(bm, [(x * .80, r0), (x * .97, r0 + .004), (x * .99, r0 + .012), (x * .99, r1 - .008), (x * .9, r1)], c, 30)
    for i in range(12):
        t = 2 * math.pi * i / 12; m = c + V((0, (r0 + r1) / 2 * math.cos(t), (r0 + r1) / 2 * math.sin(t))); a = [bm.verts.new(m + V((x * .985, .0095 * math.cos(u), .0095 * math.sin(u)))) for u in (k * math.pi / 3 for k in range(6))]; b = [bm.verts.new(v.co + V((sd * .010, 0, 0))) for v in a]
        bm.faces.new(b); [bm.faces.new((a[k], a[(k + 1) % 6], b[(k + 1) % 6], b[k])) for k in range(6)]
    return new('g', bm, steel)
for o in wh4:
    n = o.name.split('.')[0]; ps = split(o); ty = [q for q in ps if mk(q).startswith('Tyre')]; rm = [q for q in ps if q not in ty]
    c = sum((V(x) for x in ty[0].bound_box), V()) / 8; R0 = ty[0].dimensions.z / 2; WD = ty[0].dimensions.x; sd = 1 if c.x > 0 else -1
    a = tread(c, R0, WD, sd); D.objects.remove(ty[0]); b = light(join('r', rm), 2300); setm(b, rim); b = join('r', [b, ring(c, R0, WD, sd)]); o = join(n, [a, b])
    c = sum((V(x) for x in o.bound_box), V()) / 8; o.data.transform(Matrix.Translation(-c)); o.location = c; print('WHEEL', n, [round(x, 3) for x in c], [round(x, 3) for x in o.dimensions])
for m in [m for m in D.materials if m.users == 0]: D.materials.remove(m)
# the game's frame: front = +X, length of the bare car = 1
R = Matrix.Scale(1 / 4.6, 4) @ Matrix.Rotation(math.pi / 2, 4, 'Z')
for o in [o for o in D.objects if o.type == 'MESH']: L = R @ o.location; o.data.transform(R); o.location = L
print('TRIS', sum(len(o.data.polygons) for o in D.objects if o.type == 'MESH'), 'MATS', len({m.name for o in D.objects for m in o.data.materials}))
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=A[0], export_format='GLB', export_image_format='WEBP', export_image_quality=82, export_apply=True, export_animations=False); print('KB', os.path.getsize(A[0]) // 1024)
if len(A) > 1:
    w = sc.world = D.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .62, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
    l = D.objects.new('s', D.lights.new('s', 'SUN')); l.data.energy = 3; l.rotation_euler = (.7, .3, .5); sc.collection.objects.link(l)
    bpy.ops.mesh.primitive_plane_add(size=8); setm(bpy.context.object, mat('fl', (.2, .2, .21), 0, .8))
    cm = D.objects.new('c', D.cameras.new('c')); cm.data.lens = 60; sc.collection.objects.link(cm); sc.camera = cm; sc.render.engine = 'CYCLES'; sc.cycles.samples = 12; sc.cycles.use_denoising = False; sc.render.resolution_x, sc.render.resolution_y = 900, 560
    for k, p in enumerate(((2.1, -1.7, .9), (-2.1, -1.7, 1.0), (.95, -1.0, .16), (.1, -.01, 3.2))): cm.location = p; cm.rotation_euler = ((V((.28, -.2, .1)) if k == 2 else V((.02, 0, .15))) - V(p)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = A[1].replace('.png', f'_{k}.png'); bpy.ops.render.render(write_still=True)
