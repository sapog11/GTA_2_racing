import bpy, sys, math, os
from mathutils import Vector
argv = sys.argv[sys.argv.index("--") + 1:]
glb, outdir = argv[0], argv[1]
views = argv[2:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
_opt = glb.replace(".glb", "_opt.glb")
if os.path.exists(_opt) and os.environ.get("WITH_OPT", "1") == "1": bpy.ops.import_scene.gltf(filepath=_opt)
objs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
mn = Vector((1e9,)*3); mx = Vector((-1e9,)*3)
for o in objs:
    if o.name.startswith("Trim_Antenna"): continue
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c)
        mn = Vector((min(mn[i], w[i]) for i in range(3))); mx = Vector((max(mx[i], w[i]) for i in range(3)))
ctr = (mn+mx)/2; L = max(mx-mn)
sc = bpy.context.scene
w = bpy.data.worlds.new("W"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.75,0.8,0.85,1); sc.world = w
HDR = "C:/Program Files/Blender Foundation/Blender 5.3/5.3/datafiles/studiolights/world/studio.exr"
if os.path.exists(HDR):                       # studio HDRI: reflections show the body lines
    nt = w.node_tree; env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(HDR)
    nt.links.new(env.outputs[0], nt.nodes["Background"].inputs[0]); nt.nodes["Background"].inputs[1].default_value = 1.2
    for m in bpy.data.materials:
        b = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes and m.node_tree else None
        if b and m.name.startswith("m_paint"): b.inputs["Roughness"].default_value = 0.18; b.inputs["Metallic"].default_value = 0.0
for e, rz in [(3.0, 35), (1.2, 215)]:
    s = bpy.data.objects.new("s", bpy.data.lights.new("s", "SUN")); s.data.energy = e
    s.rotation_euler = (math.radians(50), 0, math.radians(rz)); sc.collection.objects.link(s)
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x, sc.render.resolution_y = 1000, 650
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 70
V = {"rear": (-1,0,0.12,0.75), "rear34": (-1,-0.8,0.35,0.9), "front34": (1,-0.8,0.3,0.9), "front": (1,0,0.1,0.75),
     "side": (0,-1,0.05,0.85), "rear34r": (-1,0.8,0.35,0.9), "top": (0,0,1,0.85),
     "hl": (1,-0.5,0.12,0.22), "hl2": (1,0,0.05,0.24),
     "win_s": (0,-1,0.25,0.45), "win_f": (1,-0.6,0.55,0.5), "win_r": (-1,-0.7,0.5,0.5)}
for n in views:
    x,y,z,k = V[n]; v = Vector((x,y,z)).normalized(); tg = ctr + (Vector({"hl":(0.44,-0.11,-0.04),"hl2":(0.46,0,-0.04)}[n])*L if n in ("hl","hl2") else Vector((0,0,0)))
    cam.location = tg + v*L*2.6*k; cam.rotation_euler = (tg-cam.location).to_track_quat("-Z","Y").to_euler()
    sc.render.filepath = os.path.join(outdir, n+".png"); bpy.ops.render.render(write_still=True)
