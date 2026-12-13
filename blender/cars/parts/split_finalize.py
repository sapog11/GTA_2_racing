import bpy,sys,json,math,numpy as np
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
glb,pjson,carid,lenmm=args[0],args[1],args[2],float(args[3])
# rename intake: dark trim, not paint
for o in bpy.data.objects:
    if o.name=='Body_IntakeF':o.name='Trim_IntakeF';o.data.name='Trim_IntakeF'
import bmesh as _bm
# per-part 'sanding': smooth each panel on its own, cut edges stay fixed so panels still meet
SAND=[('Glass_',14,.6),('Body_Hood',10,.6),('Body_Roof',10,.6),('Body_Trunk',8,.6),('Body_Door',8,.6),('Body_Mirror',3,.5),('Body_Bumper',4,.5),('Trim_Cowl',4,.5),('Body',3,.5)]
for o in bpy.data.objects:
    if o.type!='MESH' or o.name.startswith(('Wheel','Lamp','Trim_Engine','Trim_Intake','Body_Intake')):continue
    it,fa=next(((i,f) for p_,i,f in SAND if o.name.startswith(p_)),(0,0))
    if not it:continue
    b=_bm.new();b.from_mesh(o.data)
    inner=[v for v in b.verts if not v.is_boundary]
    for k in range(it):_bm.ops.smooth_vert(b,verts=inner,factor=fa,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    b.to_mesh(o.data);b.free();o.data.update()
    print('sanded',o.name,it)
base=bpy.data.objects['Body'].data.materials[0]
gm=bpy.data.materials.new('Glass');gm.use_nodes=True;bs=gm.node_tree.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value=(.015,.02,.028,1);bs.inputs['Metallic'].default_value=0;bs.inputs['Roughness'].default_value=.05;bs.inputs['Alpha'].default_value=1.0
try:gm.surface_render_method='DITHERED'
except Exception:pass
lm=base.copy();lm.name='Lamp';tm=base.copy();tm.name='Trim'
for o in bpy.data.objects:
    if o.type!='MESH':continue
    if o.name.startswith('Glass'):o.data.materials.clear();o.data.materials.append(gm)
    elif o.name.startswith('Lamp'):o.data.materials[0]=lm
    elif o.name.startswith('Trim'):o.data.materials[0]=tm
# overall bounds (body + parts, without wheels)
allc=np.vstack([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('Wheel')])
mn,mx=allc.min(0),allc.max(0);k=lenmm/(mx[0]-mn[0])
HINGE={'Body_Hood':'rear_top','Body_Trunk':'front_top','Body_DoorFL':'front','Body_DoorFR':'front','Body_DoorRL':'front','Body_DoorRR':'front'}
parts={}
for o in sorted(bpy.data.objects,key=lambda o:o.name):
    if o.type!='MESH':continue
    co=np.array([o.matrix_world@v.co for v in o.data.vertices]);a,b=co.min(0),co.max(0);c=(a+b)/2
    h=HINGE.get(o.name)
    if h=='rear_top':piv=Vector((a[0],c[1],b[2]))
    elif h=='front_top':piv=Vector((b[0],c[1],b[2]))
    elif h=='front':piv=Vector((b[0],(b[1] if c[1]>0 else a[1]),c[2]))
    else:piv=Vector(c)
    if not o.name.startswith('Wheel'):
        bpy.context.scene.cursor.location=piv;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.context.view_layer.objects.active=o
        bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
    o.data.calc_loop_triangles()
    ns=np.array([p.normal*p.area for p in o.data.polygons]).sum(0);ns=ns/ (np.linalg.norm(ns)+1e-9)
    mm=lambda v:[round(float(x)*k) for x in v]
    parts[o.name]={
      'kind':('glass' if o.name.startswith('Glass') else 'lamp' if o.name.startswith('Lamp') else 'wheel' if o.name.startswith('Wheel') else 'trim' if o.name.startswith('Trim') else 'paint'),
      'size_mm':mm(b-a),'center_mm':mm(c-np.array([ (mn[0]+mx[0])/2,0,mn[2]])),
      'pivot_mm':mm(np.array(piv)-np.array([(mn[0]+mx[0])/2,0,mn[2]])),'hinge':h,
      'normal':[round(float(x),3) for x in ns],
      'pitch_deg':round(math.degrees(math.asin(max(-1,min(1,ns[2])))),1),'yaw_deg':round(math.degrees(math.atan2(ns[1],ns[0])),1),
      'tris':len(o.data.loop_triangles),'fit':{'offset_mm':[0,0,0],'scale':[1,1,1],'rot_deg':[0,0,0],'note':''}}
P={'car':carid,'length_mm':round(lenmm),'width_mm':round((mx[1]-mn[1])*k),'height_mm':round((mx[2]-mn[2])*k),
   'axes':'x = forward, y = left, z = up; origin = centre of the car on the ground',
   'fit_help':'fit.* = manual corrections after test-fitting (подпилить): offset in mm, scale, rotation in degrees',
   'parts':parts}
json.dump(P,open(pjson,'w'),ensure_ascii=False,indent=1)
bpy.ops.export_scene.gltf(filepath=glb,export_format='GLB',export_yup=True,export_apply=True,export_image_format='JPEG',export_jpeg_quality=88)
print('DONE',len(parts))
