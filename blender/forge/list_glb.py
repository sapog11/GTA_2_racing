import bpy, sys
argv = sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=argv[0])
rows=[]
for o in bpy.context.scene.objects:
    if o.type=="MESH":
        rows.append((o.name, sum(len(p.vertices)-2 for p in o.data.polygons), ",".join(m.name for m in o.data.materials if m)))
for r in sorted(rows): print("OBJ", *r)
