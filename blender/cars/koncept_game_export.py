# Koncept Z -> game GLB.  usage: blender -b design/koncept_build/koncept.blend -P blender/cars/koncept_game_export.py -- <out_dir>
# 1) split the body by material, glue everything into ~9 game materials (Body_Main / Glass / Lamp_* / Trim_*)
# 2) build tuning parts (<Class>_Opt_<Slot>) and the manifest koncept_tune.json
# 3) normalise to game units (length 1.0, centred, nose +X), export koncept.glb + koncept_opt.glb
import bpy, bmesh, math, json, sys, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree

OUT_DIR = sys.argv[sys.argv.index('--') + 1]
os.makedirs(OUT_DIR, exist_ok=True)
ACCENT = (.55, .95, .05, 1)

MATS = {}
def mat(name, col, metal=0.0, rough=.5, alpha=1.0, emit=None, coat=False):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True; m.diffuse_color = col
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = col; p.inputs['Metallic'].default_value = metal
    p.inputs['Roughness'].default_value = rough; p.inputs['Alpha'].default_value = alpha
    if alpha < 1:
        if hasattr(m, 'surface_render_method'): m.surface_render_method = 'BLENDED'
        if hasattr(m, 'blend_method'): m.blend_method = 'BLEND'
    if emit:
        p.inputs['Emission Color'].default_value = emit; p.inputs['Emission Strength'].default_value = 3.0
    if coat:
        for k, v in (('Coat Weight', 1.0), ('Coat Roughness', .05)):
            if k in p.inputs: p.inputs[k].default_value = v
    MATS[name] = m; return m

CLASS_MAT = {
    'Body_Main': lambda: mat('paint', (.03, .03, .035, 1), .5, .25, coat=True),
    'Glass': lambda: mat('glass', (.006, .008, .011, 1), 0, .06, alpha=.5),
    'Lamp_Head': lambda: mat('drl', (.8, .9, 1, 1), 0, .2, emit=(.8, .9, 1, 1)),
    'Lamp_Rear': lambda: mat('lamp_red', (.3, .01, .015, 1), 0, .2, emit=(.6, .02, .02, 1)),
    'Lamp_Accent': lambda: mat('accent', ACCENT, 0, .3, emit=ACCENT),
    'Trim_Chrome': lambda: mat('chrome', (.8, .82, .85, 1), .9, .2),
    'Trim_Int': lambda: mat('interior', (.05, .05, .055, 1), 0, .7),
    'Trim_Mesh': lambda: mat('mesh', (.04, .04, .045, 1), .6, .45),
    'Trim_Dark': lambda: mat('dark', (.02, .02, .024, 1), .2, .5),
}
def klass(mname):
    n = mname[2:] if mname.startswith('g_') else mname
    if n == 'Body' or n.startswith('Body'): return 'Body_Main'
    if n.startswith('Glass_Mirror') or n == 'Glass': return 'Glass'
    if n.startswith('Lamp_Accent'): return 'Lamp_Accent'
    if n.startswith('Lamp_Rear') and not n.startswith('Lamp_RearRev'): return 'Lamp_Rear'
    if n.startswith('Lamp_'): return 'Lamp_Head'
    if n.startswith('Chrome'): return 'Trim_Chrome'
    if n.startswith('Int_'): return 'Trim_Int'
    if n.startswith(('Trim_Mesh', 'Grille')): return 'Trim_Mesh'
    return 'Trim_Dark'

def sel(objs, active=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[0]

# ---------------------------------------------------------------- 1) split + glue
body = bpy.data.objects['KZBody']
sel([body]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
wheels = [o for o in meshes if o.name.startswith(('Wheel_', 'Caliper_'))]
groups = {}
for o in meshes:
    if o in wheels: continue
    if not o.data.polygons: continue
    key = klass(o.data.materials[o.data.polygons[0].material_index].name if o.data.materials else o.name)
    groups.setdefault(key, []).append(o)
for o in meshes:
    if o not in wheels and not o.data.polygons: bpy.data.objects.remove(o, do_unlink=True)
game = {}
for key, objs in groups.items():
    sel(objs); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for o in objs:
        for md in list(o.modifiers):
            try: bpy.ops.object.modifier_apply(modifier=md.name)
            except Exception: pass
    sel(objs); bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active; ob.name = key; ob.data.name = key
    ob.data.materials.clear(); ob.data.materials.append(CLASS_MAT[key]())
    for p in ob.data.polygons: p.material_index = 0
    game[key] = ob
for w in wheels:
    sel([w]); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)

# ---------------------------------------------------------------- 2) tuning parts (world metres, same frame as the body)
shell = [game['Body_Main'], game['Glass']]
vs, fs = [], []
for o in shell:
    b = len(vs); vs += [o.matrix_world @ v.co for v in o.data.vertices]
    for p in o.data.polygons:
        ix = [b + i for i in p.vertices]
        for i in range(1, len(ix) - 1): fs.append((ix[0], ix[i], ix[i + 1]))
BVH = BVHTree.FromPolygons(vs, fs)
def surf_z(x, y):
    h = BVH.ray_cast(Vector((x, y, 3)), Vector((0, 0, -1))); return h[0].z if h[0] else None
def surf_x(y, z, front):
    o, d = (Vector((7, y, z)), Vector((-1, 0, 0))) if front else (Vector((-3, y, z)), Vector((1, 0, 0)))
    h = BVH.ray_cast(o, d); return h[0].x if h[0] else None

OPT = {}
def new_part(name, cls_mat):
    me = bpy.data.meshes.new(name); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    me.materials.append(cls_mat); OPT[name] = ob; return ob
def commit(ob, bm):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(ob.data); bm.free()
    for p in ob.data.polygons: p.use_smooth = True
def chaikin(pts, it=2, closed=False):
    for _ in range(it):
        out = [] if closed else [pts[0]]
        n = len(pts)
        for i in range(n if closed else n - 1):
            a, b = pts[i], pts[(i + 1) % n]; out += [a * .75 + b * .25, a * .25 + b * .75]
        if not closed: out.append(pts[-1])
        pts = out
    return pts
def tube(bm, pts, r, n=8, closed=False):
    rings = []
    for i, p in enumerate(pts):
        t = (pts[(i + 1) % len(pts) if closed else min(i + 1, len(pts) - 1)] - pts[(i - 1) % len(pts) if closed else max(i - 1, 0)]).normalized()
        a = Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))
        u = t.cross(a).normalized(); v = t.cross(u).normalized()
        rings.append([bm.verts.new(p + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * r) for k in range(n)])
    pairs = list(zip(rings, rings[1:])) + ([(rings[-1], rings[0])] if closed else [])
    for A, B in pairs:
        for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
    if not closed:
        for ring in (rings[0], rings[-1]): bm.faces.new(ring)
def hull(bm, pts):
    vv = [bm.verts.new(Vector(p)) for p in pts]
    bmesh.ops.convex_hull(bm, input=vv)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')

PAINT_M, DARK_M = CLASS_MAT['Body_Main'](), CLASS_MAT['Trim_Dark']()
DRL_M, GLOW_M = CLASS_MAT['Lamp_Head'](), mat('glow', (.7, 1.0, .1, 1), 0, .3, emit=(.7, 1.0, .1, 1))
POOL_M = mat('glow_pool', (.7, 1.0, .1, 1), 0, .3, alpha=.3, emit=(.7, 1.0, .1, 1))

# armor: side slabs, nose and tail tube frames, roll cage + roof lights
ob = new_part('Trim_Opt_ArmorSide', DARK_M); bm = bmesh.new()
for sy in (1, -1):
    x0, x1 = 1.35, 3.25; secs = []
    for x, inset in ((x0, .06), (x0 + .18, 0), (x1 - .18, 0), (x1, .06)):
        for yy, zz in ((.74, .22 + inset), (.92 - inset, .22 + inset + .03), (.92 - inset, .54 - inset), (.74, .54 - inset)):
            secs.append((x, sy * yy, zz))
    hull(bm, secs)
commit(ob, bm)
def nose_bar(front, zs):
    pts_all = []
    for z in zs:
        pts = []
        for y in [i * .62 / 8 for i in range(-8, 9)]:
            x = surf_x(y, z, front)
            if x is not None: pts.append(Vector((x + (.05 if front else -.05), y, z)))
        if len(pts) > 3: pts_all.append(chaikin(pts, 1))
    return pts_all
ob = new_part('Trim_Opt_ArmorFront', DARK_M); bm = bmesh.new()
rails = nose_bar(True, (.30, .52))
for r in rails: tube(bm, r, .02)
for i in (0, -1):
    if len(rails) == 2: tube(bm, [rails[0][i], rails[1][i]], .02)
commit(ob, bm)
ob = new_part('Trim_Opt_ArmorRear', DARK_M); bm = bmesh.new()
rails = nose_bar(False, (.27, .58))
for r in rails: tube(bm, r, .02)
for i in (0, -1):
    if len(rails) == 2: tube(bm, [rails[0][i], rails[1][i]], .02)
commit(ob, bm)
ob = new_part('Trim_Opt_ArmorRoof', DARK_M); bm = bmesh.new()
for x in (2.15, 2.95):
    pts = []
    for y in [i * .5 / 8 for i in range(-8, 9)]:
        z = surf_z(x, y)
        if z is not None: pts.append(Vector((x, y, z + .07)))
    if len(pts) > 4:
        tube(bm, chaikin(pts, 1), .016)
        for e in (pts[0], pts[-1]): tube(bm, [e, e + Vector((0, 0, -.1))], .016)
for y in (-.34, 0, .34):
    a, b = surf_z(2.15, y), surf_z(2.95, y)
    if a is not None and b is not None: tube(bm, [Vector((2.15, y, a + .07)), Vector((2.95, y, b + .07))], .014)
commit(ob, bm)
zr = surf_z(3.2, 0) or 1.0
ob = new_part('Trim_Opt_RoofLightBar', DARK_M); bm = bmesh.new()
hull(bm, [(3.16, -.36, zr + .02), (3.16, .36, zr + .02), (3.24, -.36, zr + .02), (3.24, .36, zr + .02), (3.16, -.36, zr + .09), (3.16, .36, zr + .09), (3.22, -.36, zr + .08), (3.22, .36, zr + .08)])
commit(ob, bm)
ob = new_part('Lamp_Opt_RoofLamps', DRL_M); bm = bmesh.new()
for y in (-.27, -.09, .09, .27):
    hull(bm, [(3.235, y - .07, zr + .03), (3.235, y + .07, zr + .03), (3.255, y - .07, zr + .03), (3.255, y + .07, zr + .03), (3.235, y - .07, zr + .08), (3.235, y + .07, zr + .08), (3.255, y - .07, zr + .08), (3.255, y + .07, zr + .08)])
commit(ob, bm)

# hood scoop (paint)
ob = new_part('Body_Opt_Scoop', PAINT_M); bm = bmesh.new(); pts = []
for x, h in ((3.58, .14), (3.96, .02)):
    for y in (-.17, .17):
        z = surf_z(x, y) or .8; pts += [(x, y, z - .01), (x, y, z + h)]
hull(bm, pts); commit(ob, bm)
# front: race splitter + end plates (paint), canards in front of the wheels
xn = surf_x(0, .2, True) or 4.6
ob = new_part('Body_Opt_Splitter_Race', PAINT_M); bm = bmesh.new()
hull(bm, [(4.05, -.80, .085), (4.05, .80, .085), (xn + .10, -.60, .085), (xn + .10, .60, .085), (4.05, -.80, .11), (4.05, .80, .11), (xn + .10, -.60, .11), (xn + .10, .60, .11)])
for sy in (1, -1):
    hull(bm, [(4.05, sy * .80, .085), (xn + .02, sy * .66, .085), (4.05, sy * .80, .24), (xn - .12, sy * .70, .22), (4.05, sy * .812, .085), (xn + .02, sy * .672, .085), (4.05, sy * .812, .24), (xn - .12, sy * .712, .22)])
commit(ob, bm)
ob = new_part('Body_Opt_Canards', PAINT_M); bm = bmesh.new()
for sy in (1, -1):
    hull(bm, [(4.46, sy * .62, .30), (4.46, sy * .90, .35), (4.22, sy * .62, .27), (4.22, sy * .90, .30), (4.46, sy * .62, .312), (4.46, sy * .90, .362), (4.22, sy * .62, .282), (4.22, sy * .90, .312)])
commit(ob, bm)
# rear: big diffuser ramp + fins
ob = new_part('Trim_Opt_DiffuserBig', DARK_M); bm = bmesh.new()
hull(bm, [(.66, -.58, .12), (.66, .58, .12), (.04, -.56, .27), (.04, .56, .27), (.66, -.58, .132), (.66, .58, .132), (.04, -.56, .282), (.04, .56, .282)])
for y in [-.45 + .15 * i for i in range(7)]:
    hull(bm, [(.66, y - .006, .12), (.66, y + .006, .12), (.04, y - .006, .27), (.04, y + .006, .27), (.66, y - .006, .06), (.66, y + .006, .06), (.04, y - .006, .06), (.04, y + .006, .06)])
commit(ob, bm)
# neon: ribbon loop + pool under the car
ob = new_part('Glow_Opt_Underglow', GLOW_M); bm = bmesh.new()
loop = [Vector(p) for p in ((.85, -.74, .15), (.85, .74, .15), (3.3, .74, .15), (4.25, .58, .15), (4.25, -.58, .15), (3.3, -.74, .15))]
tube(bm, chaikin(loop, 3, True), .012, 6, closed=True); commit(ob, bm)
ob = new_part('Glow_Opt_UnderPool', POOL_M); bm = bmesh.new()
pts = [Vector(p) for p in ((.35, -.82, .03), (.35, .82, .03), (4.35, .82, .03), (4.6, 0, .03), (4.35, -.82, .03))]
vv = [bm.verts.new(p) for p in chaikin(pts, 2, True)]; bm.faces.new(vv); commit(ob, bm)

TUNE = [
    {"id": "hood", "label": "Kapota", "options": [{"v": 0}, {"v": 1, "label": "Nasávání", "parts": ["Body_Opt_Scoop"], "price": 3500}]},
    {"id": "front", "label": "Přední lip", "options": [{"v": 0}, {"v": 1, "label": "Závodní", "parts": ["Body_Opt_Splitter_Race", "Body_Opt_Canards"], "price": 5500}]},
    {"id": "rear", "label": "Difuzor", "options": [{"v": 0}, {"v": 1, "label": "Velký", "parts": ["Trim_Opt_DiffuserBig"], "price": 4000}]},
    {"id": "armor", "label": "Pancíř", "options": [{"v": 0}, {"v": 1, "label": "Terénní", "parts": ["Trim_Opt_ArmorSide", "Trim_Opt_ArmorFront", "Trim_Opt_ArmorRear", "Trim_Opt_ArmorRoof", "Lamp_Opt_RoofLamps", "Trim_Opt_RoofLightBar"], "price": 12000, "hp": 1.5}]},
    {"id": "glow", "label": "Neon pod autem", "options": [{"v": 0}, {"v": 1, "label": "Neon", "parts": ["Glow_Opt_Underglow", "Glow_Opt_UnderPool"], "price": 6000, "tint": True}]},
]
json.dump({'car': 'koncept', 'slots': TUNE}, open(os.path.join(OUT_DIR, 'koncept_tune.json'), 'w'), ensure_ascii=False, indent=1)

# ---------------------------------------------------------------- 3) game units + export
body_objs = list(game.values()) + list(OPT.values())
allv = [o.matrix_world @ v.co for o in game.values() for v in o.data.vertices]
xmin, xmax = min(v.x for v in allv), max(v.x for v in allv)
Lb = xmax - xmin; cx = (xmin + xmax) / 2; k = 1.0 / Lb
print('KZ_LEN_M', Lb)
for o in body_objs:
    me = o.data; M = o.matrix_world
    for v in me.vertices:
        w = M @ v.co; v.co = Vector(((w.x - cx) * k, w.y * k, w.z * k))
    o.matrix_world.identity()
for w in wheels:
    ws = [w.matrix_world @ v.co for v in w.data.vertices]
    c = Vector([(min(getattr(p, a) for p in ws) + max(getattr(p, a) for p in ws)) / 2 for a in 'xyz'])
    for v, p in zip(w.data.vertices, ws): v.co = (p - c) * k
    w.matrix_world.identity(); w.location = Vector(((c.x - cx) * k, c.y * k, c.z * k))
    for p in w.data.polygons: p.use_smooth = True
glb = os.path.join(OUT_DIR, 'koncept.glb')
for o in bpy.data.objects: o.select_set(False)
for o in list(game.values()) + wheels: o.select_set(True)
if os.path.exists(glb): os.remove(glb)
bpy.ops.export_scene.gltf(filepath=glb, export_format='GLB', use_selection=True, export_yup=True, export_apply=True)
for o in bpy.data.objects: o.select_set(False)
for o in OPT.values(): o.select_set(True)
opt = glb.replace('.glb', '_opt.glb')
if os.path.exists(opt): os.remove(opt)
bpy.ops.export_scene.gltf(filepath=opt, export_format='GLB', use_selection=True, export_yup=True, export_apply=True)
tris = sum(len(p.vertices) - 2 for o in bpy.data.objects if o.type == 'MESH' for p in o.data.polygons)
print('KZ_EXPORT_OK', {n: len(o.data.polygons) for n, o in game.items()}, 'opt', len(OPT), 'tris', tris, os.path.getsize(glb), os.path.getsize(opt))
