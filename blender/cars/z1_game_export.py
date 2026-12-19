# Koncept Z 1 (z1) -> game GLB.  usage: blender -b design/z1_build/z1.blend -P blender/cars/z1_game_export.py -- <out_dir>
# 1) split the body by material, glue everything into ~9 game materials (Body_Main / Glass / Lamp_* / Trim_*)
# 2) build tuning parts (<Class>_Opt_<Slot>) and the manifest z1_tune.json
# 3) normalise to game units (length 1.0, centred, nose +X), export koncept.glb + koncept_opt.glb
import bpy, bmesh, math, json, sys, os
from mathutils import Vector
from mathutils.bvhtree import BVHTree

OUT_DIR = sys.argv[sys.argv.index('--') + 1]
os.makedirs(OUT_DIR, exist_ok=True)
ACCENT = (.15, .7, 1.0, 1)                                     # shark variant: ice-blue accent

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
    'Trim_Decal': lambda: mat('decal', (.9, .93, .97, 1), 0, .3),
    'Trim_Dark': lambda: mat('dark', (.02, .02, .024, 1), .2, .5),
}
def klass(mname):
    n = mname[2:] if mname.startswith('g_') else mname
    if n == 'Body' or n.startswith('Body'): return 'Body_Main'
    if n.startswith('Glass_Mirror') or n == 'Glass': return 'Glass'
    if n.startswith('Decal_'): return 'Trim_Decal'
    if n.startswith('Trim_Teeth'): return 'Trim_Decal'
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
body = bpy.data.objects['Z1Body']
sel([body]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.name == 'Decal_Graffiti']: bpy.data.objects.remove(o, do_unlink=True)
allm = [o for o in bpy.data.objects if o.type == 'MESH']
OPTOBJ = [o for o in allm if '_Opt_' in o.name]
meshes = [o for o in allm if o not in OPTOBJ]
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

# wheel/caliper materials only carry viewport colours in the .blend -> give them real PBR values for glTF
WM = {"Rim_Alloy": ((.09, .09, .1, 1), 1.0, .28), "Rim_Barrel": ((.45, .45, .47, 1), 1.0, .4), "Brake_Disc": ((.3, .3, .31, 1), 1.0, .35), "Lug_Chrome": ((.9, .9, .92, 1), 1.0, .1), "Tyre_Rubber": ((.008, .008, .0085, 1), 0.0, .95), "Brake_Caliper": ((.45, .85, .03, 1), 0.0, .35)}
for w in wheels:
    for m in w.data.materials:
        if m and m.name in WM:
            col, mt, rg = WM[m.name]; m.use_nodes = True; pr = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
            pr.inputs["Base Color"].default_value = col; pr.inputs["Metallic"].default_value = mt; pr.inputs["Roughness"].default_value = rg; m.diffuse_color = col
# ---------------------------------------------------------------- 2) tuning parts: Body_Opt_*/Trim_Opt_*/Lamp_Opt_* built in z1_details.py
OPT = {}
PAINT_M, DARK_M, ACC_M = CLASS_MAT["Body_Main"](), CLASS_MAT["Trim_Dark"](), CLASS_MAT["Lamp_Accent"]()
for o in OPTOBJ:
    sel([o]); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.data.materials.clear(); o.data.materials.append(PAINT_M if o.name.startswith("Body_Opt") else ACC_M if o.name.startswith("Lamp_Opt") else DARK_M)
    for p in o.data.polygons: p.material_index = 0
    OPT[o.name] = o
TUNE = [
    {"id": "wing", "label": "K\u0159\u00eddlo", "options": [{"v": 0}, {"v": 1, "label": "GT k\u0159\u00eddlo", "parts": ["Body_Opt_Wing_1", "Lamp_Opt_WingLime"], "price": 6500}]},
    {"id": "hood", "label": "Kapota", "options": [{"v": 0}, {"v": 1, "label": "Nas\u00e1v\u00e1n\u00ed", "parts": ["Body_Opt_Scoop_1"], "price": 3500}]},
    {"id": "front", "label": "P\u0159edn\u00ed lip", "options": [{"v": 0}, {"v": 1, "label": "Z\u00e1vodn\u00ed", "parts": ["Trim_Opt_Splitter_1", "Lamp_Opt_SplitLime"], "price": 5500}]},
    {"id": "skirts", "label": "Prahy", "options": [{"v": 0}, {"v": 1, "label": "Hlubok\u00e9", "parts": ["Trim_Opt_Skirt_1"], "price": 3000}]},
    {"id": "rear", "label": "Difuzor", "options": [{"v": 0}, {"v": 1, "label": "Velk\u00fd", "parts": ["Trim_Opt_Diffuser_1"], "price": 4000}]},
    {"id": "armor", "label": "Panc\u00ed\u0159", "options": [{"v": 0}, {"v": 1, "label": "Tvarov\u00fd", "parts": ["Trim_Opt_ArmorSide_1", "Trim_Opt_ArmorFront_1", "Trim_Opt_ArmorRear_1", "Trim_Opt_ArmorRoof_1", "Trim_Opt_ArmorFender_1"], "price": 12000, "hp": 1.5}]},
]
json.dump({"car": "z1", "slots": TUNE}, open(os.path.join(OUT_DIR, "z1_tune.json"), "w"), ensure_ascii=False, indent=1)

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
glb = os.path.join(OUT_DIR, 'z1.glb')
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
