# blender -b -P pickup_bake.py -- <in_col.ply> <out.glb> <tris>
import bpy, sys, os
SRC, OUT, TR = sys.argv[sys.argv.index('--') + 1:]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.wm.ply_import(filepath=SRC, forward_axis='NEGATIVE_Z', up_axis='Y'); hi = bpy.context.object
bpy.ops.object.transform_apply(rotation=True); bpy.ops.object.shade_smooth(); lo = hi.copy(); lo.data = hi.data.copy(); sc.collection.objects.link(lo); bpy.context.view_layer.objects.active = lo; hi.select_set(False); lo.select_set(True)
d = lo.modifiers.new('d', 'DECIMATE'); d.ratio = int(TR) / len(lo.data.polygons); bpy.ops.object.modifier_apply(modifier='d'); [lo.data.color_attributes.remove(a) for a in list(lo.data.color_attributes)]
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.01); bpy.ops.object.mode_set(mode='OBJECT')
a = bpy.data.materials.new('hi'); a.use_nodes = True; t = a.node_tree; t.nodes.clear(); c = t.nodes.new('ShaderNodeVertexColor'); c.layer_name = hi.data.color_attributes[0].name; e = t.nodes.new('ShaderNodeEmission'); o = t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(c.outputs[0], e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0]); hi.data.materials.clear(); hi.data.materials.append(a)
m = bpy.data.materials.new('pk'); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = .5; b.inputs['Metallic'].default_value = .25; lo.data.materials.clear(); lo.data.materials.append(m)
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 8; sc.render.threads_mode = 'FIXED'; sc.render.threads = 4; hi.select_set(True); I = {}
for k, ty in (('c', 'EMIT'), ('n', 'NORMAL')):
    im = bpy.data.images.new(os.path.basename(OUT)[:-4] + '_' + k, 512, 512); n = t.nodes.new('ShaderNodeTexImage'); n.image = im; t.nodes.active = n; I[k] = n
    if k == 'n': im.colorspace_settings.name = 'Non-Color'
    bpy.ops.object.bake(type=ty, use_selected_to_active=True, cage_extrusion=.03, max_ray_distance=.08, margin=6); im.pack()
t.links.new(I['c'].outputs[0], b.inputs['Base Color']); nm = t.nodes.new('ShaderNodeNormalMap'); t.links.new(I['n'].outputs[0], nm.inputs['Color']); t.links.new(nm.outputs[0], b.inputs['Normal'])
z = min(v.co.z for v in lo.data.vertices)
for v in lo.data.vertices: v.co.z -= z
bpy.data.objects.remove(hi); bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=84); print('PK', os.path.basename(OUT), len(lo.data.polygons), os.path.getsize(OUT) // 1024, 'KB')
