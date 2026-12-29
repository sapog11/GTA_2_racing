# Light copy of a sculpted zombie for the phone: fewer triangles, new UVs, colour + relief baked down, only the moves the web game plays.
# blender -b -P lite.py -- <D:/Characters name> <out.glb> <triangles> <texture size> <attack clip> <attack clip>
import bpy, bmesh, sys, os, math, tempfile, numpy as np
name, out, tris, N, atk1, atk2 = sys.argv[sys.argv.index('--') + 1:]; tris = int(tris); N = int(N); S = 'D:/Characters/' + name; T = tempfile.mkdtemp()
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=S + '.glb'); sc = bpy.context.scene
hi = max((o for o in bpy.data.objects if o.type == 'MESH' and o.vertex_groups), key=lambda o: len(o.data.polygons)); rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
rig.data.pose_position = 'REST'
PARTS = [x for x in os.environ.get('PARTS', '').split(',') if x]; HS, HA = (.36, .14) if PARTS else (.24, .22)      # people: hair or a hat joined to the body
if PARTS:
    ps = [o for o in bpy.data.objects if o.type == 'MESH' and o is not hi and o.name.split('.')[0] in PARTS]; print('parts', [o.name for o in ps]); bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in ps + [hi]]; bpy.context.view_layer.objects.active = hi; bpy.ops.object.join()
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o is not hi]: bpy.data.objects.remove(o)
low = hi.copy(); low.data = hi.data.copy(); low.name = name; sc.collection.objects.link(low)
def only(*o): bpy.ops.object.select_all(action='DESELECT'); [x.select_set(True) for x in o]; bpy.context.view_layer.objects.active = o[-1]
only(low); bm = bmesh.new(); bm.from_mesh(low.data); bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=1e-5); bm.to_mesh(low.data); bm.free()
if low.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
# every part of the body gets its own share, so that a detailed head does not eat the limbs
full = len(low.data.polygons); nm_ = {g.index: g.name for g in low.vertex_groups}; HEAD = ('head', 'neck'); HAND = ('hand', 'index', 'middle', 'ring', 'pinky', 'thumb')
def part(v):
    if not v.groups: return 'body'
    n = nm_[max(v.groups, key=lambda g: g.weight).group]; return 'head' if n.startswith(HEAD) else 'hand' if n.startswith(HAND) else 'body'
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode='OBJECT')
for k, share in (('head', HS), ('hand', HA), ('body', 1 - HS - HA)):
    pt = [part(v) for v in low.data.vertices]
    for turn in range(3):
        sel = [sum(pt[i] == k for i in p.vertices) >= 2 for p in low.data.polygons]; n = sum(sel); goal = tris * share
        if n < goal * 1.05: break
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT'); low.data.polygons.foreach_set('select', sel)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.decimate(ratio=goal / n); bpy.ops.object.mode_set(mode='OBJECT'); pt = [part(v) for v in low.data.vertices]
    print('part', k, n, '->', sum(sum(pt[i] == k for i in p.vertices) >= 2 for p in low.data.polygons))
hz = [v.index for v in low.data.vertices if part(v) == 'head']; bpy.ops.object.shade_smooth()
while len(low.data.uv_layers): low.data.uv_layers.remove(low.data.uv_layers[0])
low.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=.004); bpy.ops.object.mode_set(mode='OBJECT')
hs = set(hz); hi_ix = {g.index for g in low.vertex_groups if g.name in ('head', 'neck')}; hv = {v.index for v in low.data.vertices if sum(g.weight for g in v.groups if g.group in hi_ix) > .5}; uv = low.data.uv_layers[0].data
for p in low.data.polygons:
    if all(i in hv for i in p.vertices):
        for l in p.loop_indices: uv[l].uv = uv[l].uv * 1.9
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=.004, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')
# colour with the soft shade of the hollows and a glow map for the eyes
def img(f, data): i = bpy.data.images.load(f); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; return i
mh = bpy.data.materials.new('hi'); mh.use_nodes = True; nt = mh.node_tree; nt.nodes.clear(); tc = nt.nodes.new('ShaderNodeTexImage'); tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = img(S + '_normal.png', True); nm = nt.nodes.new('ShaderNodeNormalMap'); em = nt.nodes.new('ShaderNodeEmission'); pb = nt.nodes.new('ShaderNodeBsdfDiffuse'); mo = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(tn.outputs[0], nm.inputs['Color']); nt.links.new(nm.outputs[0], pb.inputs['Normal']); nt.links.new(tc.outputs[0], em.inputs[0]); hi.data.materials.clear(); hi.data.materials.append(mh)
ml = bpy.data.materials.new(name + '_web'); ml.use_nodes = True; low.data.materials.clear(); low.data.materials.append(ml); L = ml.node_tree; bs = next(n for n in L.nodes if n.type == 'BSDF_PRINCIPLED')
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 1; sc.render.threads_mode = 'FIXED'; sc.render.threads = 6
size = max(hi.dimensions)
def bake(tag, typ, n, spp=1, **k):
    i = bpy.data.images.new(tag, n, n, alpha=False); i.colorspace_settings.name = 'Non-Color' if typ == 'NORMAL' else 'sRGB'; nd = L.nodes.new('ShaderNodeTexImage'); nd.image = i; L.nodes.active = nd; sc.cycles.samples = spp; only(hi, low)
    bpy.ops.object.bake(type=typ, use_selected_to_active=True, cage_extrusion=size * .02, max_ray_distance=size * .05, margin=6, **k); i.filepath_raw = f'{T}/{tag}.jpg'; i.file_format = 'JPEG'; sc.render.image_settings.quality = 84; i.save(quality=84); return nd
tc.image = img(S + '_color.png', False); nt.links.new(em.outputs[0], mo.inputs[0]); c = bake('color', 'EMIT', N); tc.image = img(S + '_glow.png', False); g = bake('glow', 'EMIT', 256)
nt.links.new(pb.outputs[0], mo.inputs[0]); n = bake('normal', 'NORMAL', N // 2, 4, normal_space='TANGENT')
L.links.new(c.outputs[0], bs.inputs['Base Color']); nn = L.nodes.new('ShaderNodeNormalMap'); L.links.new(n.outputs[0], nn.inputs['Color']); L.links.new(nn.outputs[0], bs.inputs['Normal']); L.links.new(g.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1; bs.inputs['Roughness'].default_value = .82; bs.inputs['Metallic'].default_value = 0
bpy.data.objects.remove(hi); rig.data.pose_position = 'POSE'
# moves: the names the web game asks for
want = {'Idle': 'idle', 'Walk': 'walk', 'Run': 'run', 'Hit': 'hit', atk1: 'atk1', atk2: 'atk2'}; acts = {}
for a in list(bpy.data.actions):
    b = a.name.split('_Zombie')[0].split('_Boss')[0]
    if b in want and b not in acts: acts[b] = a
    else: bpy.data.actions.remove(a)
if rig.animation_data:
    for t in list(rig.animation_data.nla_tracks): rig.animation_data.nla_tracks.remove(t)
for k, a in acts.items(): a.name = want[k]
rig.animation_data.action = acts['Walk']; only(rig, low); bpy.context.view_layer.objects.active = rig
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_yup=True, export_tangents=False, export_image_format='JPEG', export_jpeg_quality=84, export_frame_step=2, export_optimize_animation_size=True, export_apply=False)
print('LITE', name, full, '->', len(low.data.polygons), 'clips', sorted(want[k] for k in acts), os.path.getsize(out) // 1024, 'KB')
