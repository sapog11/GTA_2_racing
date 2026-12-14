import bpy,mathutils
bpy.ops.wm.open_mainfile(filepath='/tmp/kz/kz.blend')
for o in list(bpy.data.objects):
    if o.name.endswith('.001'): bpy.data.objects.remove(o,do_unlink=True)
# apply mirror/subsurf modifiers on body if any left
dg=bpy.context.evaluated_depsgraph_get()
meshes=[o for o in bpy.data.objects if o.type=='MESH']
k=0.865/ (4.65)   # old koncept.glb length 0.865 game units; blender body is 4.65 m
xs=[];ys=[]
for o in meshes:
    for v in o.data.vertices:
        w=o.matrix_world@v.co; xs.append(w.x); ys.append(w.y)
cx=(min(xs)+max(xs))/2
print('bbox x',min(xs),max(xs),'y',min(ys),max(ys))
T=mathutils.Matrix.Scale(k,4)@mathutils.Matrix.Translation((-cx,0,0))
for o in meshes:
    if o.type!='MESH':continue
    bpy.context.view_layer.objects.active=o
    for m in list(o.modifiers):
        try: bpy.ops.object.modifier_apply(modifier=m.name)
        except Exception as e: print('mod',o.name,e)
    M=T@o.matrix_world
    if o.name.startswith(('Wheel_','Caliper_')):
        co=[M@v.co for v in o.data.vertices]
        c=mathutils.Vector([(min(getattr(v,a) for v in co)+max(getattr(v,a) for v in co))/2 for a in 'xyz'])
        if o.name.startswith('Wheel_'): pass
        o.data.transform(mathutils.Matrix.Translation(-c)@M); o.matrix_world=mathutils.Matrix.Translation(c)
    else:
        o.data.transform(M); o.matrix_world=mathutils.Matrix.Identity(4)
    for p in o.data.polygons:p.use_smooth=True
bpy.ops.export_scene.gltf(filepath='/tmp/kz/koncept_new.glb',export_format='GLB',use_selection=False,export_yup=True,export_apply=False,export_cameras=False,export_lights=False)
