# Ruler only: orthographic views of the old koncept.glb with a 100 mm grid; plus a vertex dump in mm
import bpy, math, mathutils, sys, json
argv = sys.argv[sys.argv.index('--') + 1:]; glb, out = argv[0], argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
ms = [o for o in bpy.data.objects if o.type == 'MESH']
bb = [mathutils.Vector((min((o.matrix_world @ mathutils.Vector(c))[i] for o in ms for c in o.bound_box) for i in range(3))),
      mathutils.Vector((max((o.matrix_world @ mathutils.Vector(c))[i] for o in ms for c in o.bound_box) for i in range(3)))]
print('BB', [list(map(lambda v: round(v, 4), b)) for b in bb])
names = sorted(set(o.name for o in ms)); print('NAMES', names[:80])
# scale: real length 4650 mm along X
Lr = 4650.0; S = Lr / (bb[1].x - bb[0].x)
print('S', S)
def mm(v): return ((bb[1].x - v.x) * S, v.z * S if False else -v.y * S if False else v.y * S, (v.z - bb[0].z) * S)
# dump vertices (f from front=+X, y lateral, z height) by object name
D = {}
for o in ms:
    pts = []
    for v in o.data.vertices:
        w = o.matrix_world @ v.co
        pts.append((round((bb[1].x - w.x) * S), round(w.y * S), round((w.z - bb[0].z) * S)))
    D[o.name] = pts
json.dump({'S': S, 'pts': D}, open(out + '/kpts.json', 'w'))
sc = bpy.context.scene
sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'TEXTURE'
sc.render.film_transparent = False
sc.world = bpy.data.worlds.new('w'); sc.world.color = (1, 1, 1)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
c = (bb[0] + bb[1]) / 2; Lm = bb[1].x - bb[0].x
V = {'side': ((0, -1, 0), 1.08), 'front': ((1, 0, 0), .55), 'rear': ((-1, 0, 0), .55), 'top': ((0, 0, 1), 1.08), 'q': ((.75, -.8, .45), 1.25), 'qr': ((-.8, -.75, .45), 1.25)}
for k, (d, sz) in V.items():
    cam.data.type = 'ORTHO' if k not in ('q', 'qr') else 'PERSP'
    dv = mathutils.Vector(d).normalized()
    if cam.data.type == 'ORTHO':
        cam.data.ortho_scale = Lm * sz; cam.location = c + dv * Lm * 3
        sc.render.resolution_x, sc.render.resolution_y = (1400, 700) if k in ('side', 'top') else (900, 600)
    else:
        cam.data.lens = 50; cam.location = c + dv * Lm * 1.6; sc.render.resolution_x, sc.render.resolution_y = 1200, 800
    cam.rotation_euler = (-dv).to_track_quat('-Z', 'Y' if k != 'top' else 'X').to_euler()
    if k == 'top': cam.rotation_euler = (0, 0, math.pi / 2)
    sc.render.filepath = out + '/ref_' + k + '.png'; bpy.ops.render.render(write_still=True)
print('REF_OK')
