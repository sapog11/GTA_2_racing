# Zombie car from a town car: rust and mud, barred windows, welded plates, spiked ram, stacks, hub spikes and our zombies as crew.
# blender -b -P zcar.py -- <traffic car.glb> <out.glb> <zombies roof,right[,left]> <seed>       (model: length 1, front +X, up +Z)
import bpy, bmesh, sys, os, math, random
import numpy as np
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree
SRC, OUT, names, seed = sys.argv[sys.argv.index('--') + 1:]; names = names.split(','); random.seed(int(seed)); ZD = 'D:/Usti_web/public/models/people/zombie3'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=SRC); sc = bpy.context.scene
body = bpy.data.objects['Body']; wheels = [o for o in bpy.data.objects if o.name.startswith('Wheel_')]
def only(*o): bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in o]; bpy.context.view_layer.objects.active = o[-1]
only(body); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True) if body.parent is None else None
if len(body.data.polygons) > 7500: d = body.modifiers.new('d', 'DECIMATE'); d.ratio = 7000 / len(body.data.polygons); bpy.ops.object.modifier_apply(modifier='d')
bpy.context.view_layer.update(); W = body.matrix_world.copy(); P = np.array([W @ v.co for v in body.data.vertices]); mn, mx = P.min(0), P.max(0); print('box', mn.round(3), mx.round(3), [(w.name, [round(c, 3) for c in w.matrix_world.translation]) for w in wheels])
tree = BVHTree.FromPolygons([V(p) for p in P], [tuple(p.vertices) for p in body.data.polygons])
hit = lambda o, d: (lambda r: r[0] and (r[0], r[1]))(tree.ray_cast(V(o), V(d).normalized()))
top = lambda x, y=0: (lambda r: r[0].z if r else None)(hit((x, y, 2), (0, 0, -1)))
# --- skin ---
def mat(n, c, me=0.0, ro=.7, em=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = next(q for q in m.node_tree.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = me; b.inputs['Roughness'].default_value = ro
    if em: b.inputs['Emission Color'].default_value = (*em, 1); b.inputs['Emission Strength'].default_value = 3
    return m
IRON, BONE, GLOW, PLATE = mat('ziron', (.06, .045, .035), .5, .7), mat('zbone', (.62, .55, .42)), mat('zglow', (.3, .8, .1), 0, .5, (.35, 1, .08)), mat('zplate', (.17, .075, .035), .4, .8)
bm_ = body.data.materials[0]; base = next(n for n in bm_.node_tree.nodes if n.type == 'TEX_IMAGE' and any(l.to_socket.name == 'Base Color' or l.to_node.type in ('MIX', 'MIX_RGB') for l in n.outputs[0].links)).image
bk = bpy.data.materials.new('bake'); bk.use_nodes = True; T = bk.node_tree; T.nodes.clear(); N = lambda t, **k: (lambda n: ([setattr(n, a, b) for a, b in k.items()], n)[1])(T.nodes.new(t)); K = T.links.new
tx = N('ShaderNodeTexImage', image=base); geo = N('ShaderNodeNewGeometry'); hsv = N('ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value = .35; hsv.inputs['Value'].default_value = .55; K(tx.outputs[0], hsv.inputs['Color'])
def noise(scale, lo, hi, w):
    n = N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = scale; n.inputs['Detail'].default_value = 8; n.inputs['Roughness'].default_value = .68; a = N('ShaderNodeVectorMath', operation='ADD'); a.inputs[1].default_value = (w, w * 1.7, seed_ := float(seed)); K(geo.outputs['Position'], a.inputs[0]); K(a.outputs[0], n.inputs['Vector']); r = N('ShaderNodeMapRange'); r.inputs[1].default_value = lo; r.inputs[2].default_value = hi; K(n.outputs[0], r.inputs[0]); return r.outputs[0]
def over(col, c, f):
    m = N('ShaderNodeMix', data_type='RGBA'); K(f, m.inputs[0]); K(col, m.inputs[6]); m.inputs[7].default_value = (*c, 1); return m.outputs[2]
c = over(hsv.outputs[0], (.10, .12, .06), noise(3, .45, .62, 3)); c = over(c, (.20, .075, .025), noise(7, .52, .62, 9)); c = over(c, (.055, .02, .01), noise(16, .56, .66, 21))
sep = N('ShaderNodeSeparateXYZ'); K(geo.outputs['Position'], sep.inputs[0]); mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = mn[2] + .17; mr.inputs[2].default_value = mn[2] + .03; K(sep.outputs[2], mr.inputs[0]); mu = N('ShaderNodeMath', operation='MULTIPLY'); K(mr.outputs[0], mu.inputs[0]); K(noise(9, .3, .6, 33), mu.inputs[1]); c = over(c, (.085, .06, .032), mu.outputs[0])
e = N('ShaderNodeEmission'); K(c, e.inputs[0]); o = N('ShaderNodeOutputMaterial'); K(e.outputs[0], o.inputs[0]); im = bpy.data.images.new('zcar_color', 1024, 1024); t = N('ShaderNodeTexImage', image=im); T.nodes.active = t
body.data.materials.clear(); body.data.materials.append(bk); sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 4; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6; only(body); bpy.ops.object.bake(type='EMIT', margin=6); im.filepath_raw = OUT + '.jpg'; im.file_format = 'JPEG'; im.save(quality=84)
skin = mat('zskin', (1, 1, 1), .15, .75); q = skin.node_tree; n = q.nodes.new('ShaderNodeTexImage'); n.image = im; q.links.new(n.outputs[0], next(b for b in q.nodes if b.type == 'BSDF_PRINCIPLED').inputs['Base Color']); body.data.materials.clear(); body.data.materials.append(skin)
base.scale(512, 512)      # only the wheels still use the original picture
for im_ in bpy.data.images:
    if im_ not in (base, im) and im_.size[0] > 256: im_.scale(256, 256)
# --- iron work ---
B = {k: bmesh.new() for k in ('i', 'b', 'g', 'p')}
def rod(p, a, r, k='i', seg=6, r2=None):
    p, a = V(p), V(a); d = a - p
    if d.length < 1e-5: return
    bmesh.ops.create_cone(B[k], cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=d.length, matrix=Matrix.Translation((p + a) / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
spike = lambda p, d, l, r=.013: rod(p, V(p) + V(d).normalized() * l, r, 'b', 7, .001)
def line(pts, r=.0055, k='i'): [rod(a, b, r, k, 5) for a, b in zip(pts, pts[1:])]
roof = max(top(x) or 0 for x in np.linspace(-.3, .2, 26)); hw = mx[1]
xs = [x for x in np.linspace(-.45, .45, 91) if (top(x) or 0) > roof - .03]; rf, rb = max(xs), min(xs); hood = top(min(mx[0] - .1, .33)) or .2; print('roof', round(roof, 3), 'from', round(rb, 2), 'to', round(rf, 2), 'hood', round(hood, 3))
for y in np.linspace(-hw * .62, hw * .62, 6):      # windscreen bars follow the glass
    pts = [h[0] + V((.008, 0, .006)) for z in np.linspace(hood + .015, roof - .012, 7) if (h := hit((1.5, y, z), (-1, 0, 0))) and h[0].x > 0]
    if len(pts) > 2: line(pts, .006)
for z in (hood + (roof - hood) * .35, hood + (roof - hood) * .7): line([h[0] + V((.01, 0, .006)) for y in np.linspace(-hw * .72, hw * .72, 9) if (h := hit((1.5, y, z), (-1, 0, 0)))], .006)
belt = hood + (roof - hood) * .15
for s in (-1, 1):
    for i, x in enumerate(np.linspace(rb + .02, rf + .04, 9)):
        pts = [h[0] + V((0, s * .008, 0)) for z in np.linspace(belt, roof - .03, 5) if (h := hit((x, s * 2, z), (0, -s, 0)))]
        if len(pts) > 2 and not (len(names) > (1 if s < 0 else 2) and abs(x - (rf - .10)) < .07): line(pts, .0045)
    for cx, wd in ((rf - .10, .17), (rb + .12, .19)):            # welded door plates
        z0, z1 = mn[2] + .085, belt - .005; g = [[h[0] + V((0, s * .009, 0)) if (h := hit((cx + (u - .5) * wd + random.uniform(-.004, .004), s * 2, z0 + (z1 - z0) * w_), (0, -s, 0))) else None for u in np.linspace(0, 1, 5)] for w_ in np.linspace(0, 1, 5)]
        if any(p is None for r_ in g for p in r_): continue
        vv = [[B['p'].verts.new(p) for p in r_] for r_ in g]; [B['p'].faces.new([vv[a][b], vv[a][b + 1], vv[a + 1][b + 1], vv[a + 1][b]][::s]) for a in range(4) for b in range(4)]
        ring = g[0] + [r_[-1] for r_ in g[1:]] + g[-1][::-1][1:] + [r_[0] for r_ in g[::-1][1:]]; line(ring, .0045); spike(g[2][2], (0, s, 0), .055)
fx = mx[0]; z0 = mn[2] + .035                                        # spiked ram
for z in (z0, z0 + .055, z0 + .11): line([(fx - .05, -hw * 1.02, z), (fx + .035, -hw * .55, z), (fx + .05, 0, z), (fx + .035, hw * .55, z), (fx - .05, hw * 1.02, z)], .012)
for y in np.linspace(-hw * .95, hw * .95, 7): x = fx + .05 - .1 * (abs(y) / hw) ** 2; rod((x, y, z0 - .015), (x, y, z0 + .13), .009); spike((x, y, z0 + .055), (1, y * 1.2, -.05), .10, .014); spike((x, y, z0 + .11), (1, y * 1.5, .5), .07)
line([(rb, -hw * .55, roof + .025), (rf - .02, -hw * .55, roof + .025), (rf - .02, hw * .55, roof + .025), (rb, hw * .55, roof + .025), (rb, -hw * .55, roof + .025)], .008)      # roof rack
for x in np.linspace(rb, rf - .02, 4):
    for s in (-1, 1): rod((x, s * hw * .55, (top(x, s * hw * .5) or roof) - .01), (x, s * hw * .55, roof + .027), .006); spike((x, s * hw * .55, roof + .025), (0, s * .9, 1), .065)
for s in (-1, 1):
    y = s * hw * .80; zt = roof + .07; x = rb - .02; rod((x, y, mn[2] + .16), (x, y, zt), .017, 'i', 10); rod((x, y, zt), (x - .03, y, zt + .035), .017, 'i', 10); rod((x - .031, y, zt + .036), (x - .034, y, zt + .040), .013, 'g', 10)          # stacks
    if h := hit((2, s * hw * .70, hood - .05), (-1, 0, 0)): rod(h[0] - V((.004, 0, 0)), h[0] + V((.012, 0, 0)), .028, 'i', 14); rod(h[0] + V((.010, 0, 0)), h[0] + V((.015, 0, 0)), .022, 'g', 14)
extra = []
for k, m in (('i', IRON), ('b', BONE), ('g', GLOW), ('p', PLATE)): d = bpy.data.meshes.new('x' + k); B[k].to_mesh(d); d.materials.append(m); o = bpy.data.objects.new('x' + k, d); sc.collection.objects.link(o); extra.append(o)
# --- wheels: dark, with hub spikes ---
for w in wheels:
    s = 1 if w.matrix_world.translation.y > 0 else -1; bm = bmesh.new(); bm.from_mesh(w.data); p = np.array([w.matrix_world @ v.co for v in bm.verts]); cen = (p.min(0) + p.max(0)) / 2; r = (p[:, 2].max() - p[:, 2].min()) / 2; yo = p[:, 1].max() if s > 0 else p[:, 1].min(); w.data.materials.append(BONE); w.data.materials.append(IRON); I = w.matrix_world.inverted()
    def cone(at, d, l, r1, mi):
        d = V(d); g = bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=r1, radius2=.001 if mi == n0 else r1 * .8, depth=l, matrix=I @ Matrix.Translation(V(at) + d * l / 2) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4())
        for f in {f for v in g['verts'] for f in v.link_faces}: f.material_index = mi
    n0 = len(w.data.materials) - 2; cone((cen[0], yo - s * .015, cen[2]), (0, s, 0), .02, r * .45, n0 + 1)
    for a in range(5): cone((cen[0] + math.cos(a * 1.257) * r * .33, yo, cen[2] + math.sin(a * 1.257) * r * .33), (0, s, 0), .04, .011, n0)
    bm.to_mesh(w.data); bm.free()
# --- crew ---
def zomb(n, loc, rot, h, t, tris=1700):
    b = set(bpy.data.objects); ac = set(bpy.data.actions); bpy.ops.import_scene.gltf(filepath=f'{ZD}/{n}.glb'); new = [o for o in bpy.data.objects if o not in b]; arm = next(o for o in new if o.type == 'ARMATURE'); m = max((o for o in new if o.type == 'MESH' and o.vertex_groups), key=lambda o: len(o.data.vertices)); act = next(a for a in bpy.data.actions if a not in ac and a.name.startswith('atk1'))
    for tr in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(tr)
    arm.animation_data.action = act
    if act.slots: arm.animation_data.action_slot = act.slots[0]
    sc.frame_set(int(act.frame_range[0] + t * sc.render.fps)); d = bpy.data.meshes.new_from_object(m.evaluated_get(bpy.context.evaluated_depsgraph_get())); mw = m.matrix_world.copy(); o = bpy.data.objects.new('rider', d); sc.collection.objects.link(o); o.matrix_world = mw
    for q in new: bpy.data.objects.remove(q, do_unlink=True)
    o.vertex_groups.clear(); only(o); k = o.modifiers.new('d', 'DECIMATE'); k.ratio = tris / len(d.polygons); bpy.ops.object.modifier_apply(modifier='d'); bpy.context.view_layer.update(); lo = min((o.matrix_world @ x.co).z for x in o.data.vertices)
    M = Matrix.Translation(loc) @ rot.to_4x4() @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Scale(h / 1.8, 4) @ Matrix.Translation((0, 0, -lo - .95)) @ o.matrix_world
    for ma in o.data.materials:
        for nd in list(ma.node_tree.nodes):
            if nd.type == 'NORMAL_MAP': ma.node_tree.nodes.remove(nd)
        for nd in ma.node_tree.nodes:
            if nd.type == 'TEX_IMAGE' and nd.image and nd.image.size[0] > 512: nd.image.scale(512, 512)
    o.data.transform(M); o.matrix_world = Matrix.Identity(4); return o
R = lambda a, x: Matrix.Rotation(a, 3, x); xr = rf - .10; H = .42
crew = [zomb(names[0], V((xr - .03, 0, roof - .02)), R(.2, 'Y'), H, .38), zomb(names[1], V((xr, -hw * .62, (belt + roof) / 2 - .02)), R(1.0, 'X') @ R(-.5, 'Z'), H * .92, .30)]
if len(names) > 2: crew.append(zomb(names[2], V((xr - .02, hw * .62, (belt + roof) / 2 - .02)), R(-1.0, 'X') @ R(.5, 'Z'), H * .92, .45))
only(*extra, *crew, body); bpy.ops.object.join()
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=82, export_animations=False, export_skins=False); os.remove(OUT + '.jpg'); print('ZCAR', len(body.data.polygons), [len(w.data.polygons) for w in wheels], os.path.getsize(OUT) // 1024, 'KB', [m.name for m in body.data.materials])
