# blender -b -P big_bake.py -- <in_col.ply> <out.glb> <tris> <texture size> <brightness> <car|house> [wheels: x,y,r;x,y,r;zmin]   (car: front +X, length 1)
import bpy, sys, os
A = sys.argv[sys.argv.index('--') + 1:]; SRC, OUT, TR = A[:3]; TX, BR, KIND = int(A[3]), float(A[4]), A[5]; WH = A[6] if len(A) > 6 else ''; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.wm.ply_import(filepath=SRC, forward_axis='NEGATIVE_Z', up_axis='Y'); hi = bpy.context.object
bpy.ops.object.transform_apply(rotation=True); bpy.ops.object.shade_smooth(); hi.select_set(False); bpy.ops.wm.ply_import(filepath=SRC.replace('_fine', '_col'), forward_axis='NEGATIVE_Z', up_axis='Y'); lo = bpy.context.object; hi.select_set(False); bpy.context.view_layer.objects.active = lo; lo.select_set(True); bpy.ops.object.transform_apply(rotation=True); bpy.ops.object.shade_smooth(); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode='OBJECT')
d = lo.modifiers.new('d', 'DECIMATE'); d.ratio = int(TR) / len(lo.data.polygons); bpy.ops.object.modifier_apply(modifier='d'); [lo.data.color_attributes.remove(a) for a in list(lo.data.color_attributes)]
import numpy as np  # box charts: every face takes the main direction of its smoothed neighbourhood, so islands stay large
M = lo.data; nf = len(M.polygons); fn = np.zeros(nf * 3); M.polygons.foreach_get('normal', fn); fn = fn.reshape(-1, 3); ar = np.zeros(nf); M.polygons.foreach_get('area', ar); lv = np.zeros(nf * 3, int); M.loops.foreach_get('vertex_index', lv); lv = lv.reshape(-1, 3); g = fn * ar[:, None]; nv = len(M.vertices)
for _ in range(5):
    vs = np.zeros((nv, 3)); [np.add.at(vs, lv[:, k], g) for k in range(3)]; g2 = vs[lv].sum(1); g = g2 / (np.linalg.norm(g2, axis=1)[:, None] + 1e-9) * ar[:, None] + fn * ar[:, None] * .6
ax = np.abs(g).argmax(1); sg = np.take_along_axis(g, ax[:, None], 1)[:, 0] > 0; co = np.zeros(nv * 3); M.vertices.foreach_get('co', co); co = co.reshape(-1, 3); uvl = M.uv_layers.new(name='UVMap'); q = co[lv]; uv = np.zeros((nf, 3, 2))
for a_, (i, j) in enumerate(((1, 2), (0, 2), (0, 1))):
    for s_ in (0, 1): k = (ax == a_) & (sg == bool(s_)); uv[k, :, 0] = q[k][:, :, i] * (1 if s_ else -1) + (a_ * 2 + s_) * 10; uv[k, :, 1] = q[k][:, :, j]
uvl.data.foreach_set('uv', uv.ravel()); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(rotate=False, margin=.0015, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
a = bpy.data.materials.new('hi'); a.use_nodes = True; t = a.node_tree; t.nodes.clear(); c = t.nodes.new('ShaderNodeVertexColor'); c.layer_name = hi.data.color_attributes[0].name; e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial'); e.inputs[1].default_value = BR; t.links.new(c.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); hi.data.materials.clear(); hi.data.materials.append(a)
m = bpy.data.materials.new('pk'); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .72 if KIND == 'car' else .9; b.inputs['Metallic'].default_value = .2 if KIND == 'car' else 0; lo.data.materials.clear(); lo.data.materials.append(m)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 8; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; hi.select_set(True); I = {}
for k, ty in (('c', 'EMIT'), ('n', 'NORMAL')):
    im = bpy.data.images.new(os.path.basename(OUT)[:-4] + '_' + k, TX, TX); n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.nodes.active = n; I[k] = n
    if k == 'n': im.colorspace_settings.name = 'Non-Color'
    bpy.ops.object.bake(type=ty, use_selected_to_active=True, cage_extrusion=.03, max_ray_distance=.08, margin=4); im.pack()
t.links.new(I['c'].outputs[0], b.inputs['Base Color']); nm = t.nodes.new('ShaderNodeNormalMap'); t.links.new(I['n'].outputs[0], nm.inputs['Color']); t.links.new(nm.outputs[0], b.inputs['Normal'])
import math
from mathutils import Vector
bpy.data.objects.remove(hi); V = lo.data.vertices
if KIND == 'car':  # shape looks along +Z (Blender -Y): turn to +X
    for v in V: x, y, z = v.co; v.co = (-y, x, z)
mn = [min(v.co[i] for v in V) for i in range(3)]; mx = [max(v.co[i] for v in V) for i in range(3)]; k = 1 / (mx[0] - mn[0]) if KIND == 'car' else 1 / (mx[2] - mn[2])
for v in V: v.co = ((v.co.x - (mn[0] + mx[0]) / 2) * k, (v.co.y - (mn[1] + mx[1]) / 2) * k, (v.co.z - mn[2]) * k)
lo.data.update(); lo.name = 'Body' if KIND == 'car' else 'House'; print('DIM', [round((mx[i] - mn[i]) * k, 3) for i in range(3)])
if WH:
    *W, zm = WH.split(';'); zm = float(zm)
    for i, w in enumerate(W):
        cx, cz, r = map(float, w.split(','))
        for sd in (1, -1):
            S = [p.index for p in lo.data.polygons if math.hypot(p.center.x - cx, p.center.z - cz) < r and p.center.y * sd > zm]
            if not S: continue
            bpy.ops.object.select_all(action='DESELECT'); lo.select_set(True); bpy.context.view_layer.objects.active = lo; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
            for j in S: lo.data.polygons[j].select = True
            bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT'); o = [q for q in bpy.context.selected_objects if q != lo][0]; o.name = f"Wheel_{'F' if i == 0 else 'R'}{'L' if sd > 0 else 'R'}{i or ''}"
            ys = [v.co.y for v in o.data.vertices]; c = Vector((cx, (min(ys) + max(ys)) / 2, cz)); [setattr(v, 'co', v.co - c) for v in o.data.vertices]; o.location = c
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=84); print('PK', os.path.basename(OUT), [(o.name, len(o.data.polygons)) for o in bpy.data.objects if o.type == 'MESH'], os.path.getsize(OUT) // 1024, 'KB')
