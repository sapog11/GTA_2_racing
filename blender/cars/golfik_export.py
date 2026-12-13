import bpy, bmesh, sys, mathutils, json
argv = sys.argv[sys.argv.index('--') + 1:]
OUT = argv[0]
S, x0, z0 = 4149.669671931073, -0.4999646246433258, 0.0009349349420517683
k = 1000.0 / S
T = mathutils.Matrix.Translation((x0, 0, z0)) @ mathutils.Matrix.Scale(k, 4)   # world metres -> game units
for o in [o for o in bpy.data.objects if o.type != 'MESH' or o.name.startswith('RefWheel')]:
    bpy.data.objects.remove(o, do_unlink=True)
RENAME = {'Lamp_RearRev': 'Rev_Rear', 'Lamp_RearDark': 'Dark_RearLamp', 'Trim_RearRing': 'Chrome_RearRing'}
def principled(mat, n):
    mat.use_nodes = True
    nt = mat.node_tree; p = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if p is None: p = nt.nodes.new('ShaderNodeBsdfPrincipled'); nt.links.new(p.outputs[0], next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL').inputs[0])
    p.inputs['Base Color'].default_value = mat.diffuse_color
    p.inputs['Metallic'].default_value = .9 if 'Chrome' in n or 'Reflector' in n or 'Ring' in n else 0.0
    if n == 'Glass_HeadLens':
        p.inputs['Alpha'].default_value = .18
        if hasattr(mat, 'surface_render_method'): mat.surface_render_method = 'BLENDED'
        if hasattr(mat, 'blend_method'): mat.blend_method = 'BLEND'
    p.inputs['Roughness'].default_value = .06 if n.startswith('Glass') else (.2 if 'Chrome' in n or 'Ring' in n or 'Reflector' in n else .55)
PAINT = {'Glass': (.006, .008, .011, 1), 'Trim_Sill': (.03, .03, .03, 1), 'Trim_Gap': (.01, .01, .01, 1), 'Grille': (.015, .015, .017, 1),
         'GrilleLow': (.015, .015, .017, 1), 'Lamp_Front': (.82, .84, .86, 1), 'Fog': (.8, .8, .75, 1), 'Lamp_Rear': (.32, .015, .02, 1),
         'Rev_Rear': (.9, .9, .9, 1), 'Plate_Rear': (.03, .03, .035, 1), 'Trim_GrilleSlats': (.12, .12, .13, 1), 'Trim_Honeycomb': (.12, .12, .13, 1),
         'Body_Mirror': (.5, .04, .04, 1), 'Glass_Mirror': (.55, .6, .65, 1), 'Trim_Handle': (.04, .04, .04, 1), 'Dark_RearLamp': (.18, .01, .01, 1),
         'Chrome_RearRing': (.75, .75, .78, 1), 'Trim_RearLampFrame': (.02, .02, .02, 1), 'Chrome_Reflector': (.8, .82, .85, 1), 'GrilleSide': (.015, .015, .017, 1), 'Dark_WellLiner': (.02, .02, .02, 1),
         'Trim_Pillar': (.02, .02, .02, 1), 'Trim_Sail': (.02, .02, .02, 1), 'Trim_Wipers': (.02, .02, .02, 1), 'Trim_Antenna': (.02, .02, .02, 1),
         'Lamp_RearBrake3': (.8, .03, .03, 1), 'Trim_RearWiper': (.02, .02, .02, 1), 'Chrome_Exhaust': (.75, .75, .78, 1), 'Dark_ExhaustHole': (.01, .01, .01, 1),
         'Trim_FuelGap': (.01, .01, .01, 1), 'Trim_SideStrip': (.03, .03, .03, 1), 'Glass_HeadLens': (.9, .93, .97, 1)}
# 1) split the body by material into named parts
body = bpy.data.objects['GolfBody']
for o in bpy.context.selected_objects: o.select_set(False)
bpy.context.view_layer.objects.active = body; body.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
for o in list(bpy.data.objects):
    if o.type != 'MESH': continue
    if o.name.startswith('GolfBody'):
        mats = [m for m in o.data.materials if m]
        used = {p.material_index for p in o.data.polygons}
        m = o.data.materials[next(iter(used))] if used else None
        if m is None: bpy.data.objects.remove(o, do_unlink=True); continue
        o.name = m.name[2:]
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in RENAME: o.name = RENAME[o.name.split('.')[0]]
# 2) bake transforms into game units; wheels keep their centre as origin
info = {}
for o in bpy.data.objects:
    if o.type != 'MESH': continue
    if o.data.users > 1: o.data = o.data.copy()
    M = T @ o.matrix_world
    if o.name.startswith('Wheel_'):
        co = [M @ v.co for v in o.data.vertices]
        c = mathutils.Vector(((min(v.x for v in co) + max(v.x for v in co)) / 2, (min(v.y for v in co) + max(v.y for v in co)) / 2, (min(v.z for v in co) + max(v.z for v in co)) / 2))
        o.data.transform(mathutils.Matrix.Translation(-c) @ M)
        o.matrix_world = mathutils.Matrix.Translation(c)
        info[o.name] = [round(c.x, 4), round(c.y, 4), round(c.z, 4)]
    else:
        o.data.transform(M); o.matrix_world = mathutils.Matrix.Identity(4)
    for p in o.data.polygons: p.use_smooth = True
    # materials: one per object, flat colour
    nm = o.name.split('.')[0]
    for i, mat in enumerate(o.data.materials):
        if mat is None: continue
        if nm in PAINT and not nm.startswith('Wheel'):
            mat = mat.copy(); mat.name = 'm_' + nm; mat.diffuse_color = PAINT[nm]; o.data.materials[i] = mat
        elif nm.startswith('Body'):
            mat = mat.copy(); mat.name = 'm_paint'; mat.diffuse_color = (.56, .11, .14, 1); o.data.materials[i] = mat
        if not mat.name.startswith('Material') and mat.name != 'Tyre': principled(mat, nm)
# 3) export
for o in bpy.data.objects: o.select_set(o.type == 'MESH')
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_yup=True, export_apply=True)
print('WHEELS', json.dumps(info))
print('OBJECTS', sorted(o.name for o in bpy.data.objects if o.type == 'MESH'))
