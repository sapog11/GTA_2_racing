# usage: blender -b --python zombie_car_riders.py -- <z_car.glb> <zombie_dir> <out.glb> name1,name2[,name3]
# add half-dead zombies sticking out of a zombie car: roof hatch + side window
import bpy,sys,os,math
from mathutils import Vector,Matrix
a=sys.argv[sys.argv.index('--')+1:];CAR,ZDIR,OUT=a[0],a[1],a[2];names=a[3].split(',')
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=CAR)
car=[o for o in bpy.data.objects if o.type=='MESH']
body=max([o for o in car if not o.name.startswith('wheel')],key=lambda o:len(o.data.vertices))
bb=[body.matrix_world@Vector(c) for c in body.bound_box];mn=Vector((min(p.x for p in bb),min(p.y for p in bb),min(p.z for p in bb)));mx=Vector((max(p.x for p in bb),max(p.y for p in bb),max(p.z for p in bb)))
L=mx.y-mn.y;Hc=mx.z
def zomb(n,loc,rot,h,piv=0):
    before=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=os.path.join(ZDIR,n+'.glb'));new=[o for o in bpy.data.objects if o not in before]
    arm=[o for o in new if o.type=='ARMATURE'][0];me=max([o for o in new if o.type=='MESH'],key=lambda o:len(o.data.vertices))
    arm.data.pose_position='REST'
    for md in list(me.modifiers):me.modifiers.remove(md)
    mw=me.matrix_world.copy();me.parent=None;me.matrix_world=mw
    for o in new:
        if o is not me:bpy.data.objects.remove(o,do_unlink=True)
    me.vertex_groups.clear();bpy.context.view_layer.update()
    vs=[me.matrix_world@v.co for v in me.data.vertices];zmin=min(v.z for v in vs);zmax=max(v.z for v in vs);s=h/(zmax-zmin)
    me.matrix_world=Matrix.Translation(loc)@rot.to_4x4()@Matrix.Translation((0,0,-h*piv))@Matrix.Scale(s,4)@Matrix.Translation((0,0,-zmin))@me.matrix_world
    return me
parts=[]
# roof: torso rising from the middle of the roof, arms out
parts.append(zomb(names[0],Vector(((mn.x+mx.x)/2,(mn.y+mx.y)/2+L*.08,Hc-L*.2)),Matrix.Rotation(-math.pi/2,3,'Z')@Matrix.Rotation(.35,3,'Y'),L*.4))
# side window: leaning out sideways, head and arm dangling
parts.append(zomb(names[1],Vector((mx.x-L*.12,(mn.y+mx.y)/2-L*.02,Hc-L*.1)),Matrix.Rotation(1.15,3,'Y'),L*.38,.5))
if len(names)>2:parts.append(zomb(names[2],Vector((mn.x+L*.12,(mn.y+mx.y)/2+L*.14,Hc-L*.1)),Matrix.Rotation(-1.15,3,'Y')@Matrix.Rotation(math.pi,3,'Z'),L*.36,.5))
bpy.ops.object.select_all(action='DESELECT')
for p in parts:p.select_set(True)
body.select_set(True);bpy.context.view_layer.objects.active=body;bpy.ops.object.join()
bpy.ops.export_scene.gltf(filepath=OUT,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=80)
print('OK',OUT,round(os.path.getsize(OUT)/1024),'KB',flush=True)
