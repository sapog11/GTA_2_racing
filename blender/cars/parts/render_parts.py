import bpy,sys,math,colorsys,hashlib
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:];out=args[0];mode=args[1] if len(args)>1 else 'parts'
sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH';sh=sc.display.shading
sh.light='STUDIO';sc.render.resolution_x=640;sc.render.resolution_y=420;sc.render.film_transparent=False
PAL={'Body':(.75,.75,.75),'Body_Roof':(.2,.5,1),'Body_Hood':(1,.55,0),'Body_Trunk':(.6,.2,.9),'Body_BumperF':(1,.15,.15),'Body_BumperR':(.9,.3,.5),'Body_DoorFL':(.1,.8,.3),'Body_DoorFR':(.1,.6,.2),'Body_DoorRL':(.3,.9,.6),'Body_DoorRR':(.2,.7,.5),'Body_MirrorL':(1,1,0),'Body_MirrorR':(.9,.9,0),'Body_Intake':(.1,.1,.1),'Glass_Front':(0,.9,.9),'Glass_Rear':(0,.7,.8),'Glass_SideL':(0,.5,.7),'Glass_SideR':(0,.4,.6),'Lamp_Front':(1,1,1),'Lamp_Rear':(1,0,0),'Body_Spoiler':(.5,.3,.1),'Trim_Cowl':(.35,0,.35),'Trim_IntakeF':(.1,.1,.1),'Body_IntakeF':(.1,.1,.1)}
if mode=='parts':
    sh.color_type='OBJECT'
    for o in bpy.data.objects:
        if o.type=='MESH':
            c=PAL.get(o.name,(.3,.3,.3)) if not o.name.startswith('Wheel') else (.15,.15,.15);o.color=(*c,1)
else:
    sh.color_type='TEXTURE'
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.lens=50
views={'rear':(-.9,.45,.75),'hood':(.9,.45,.75),'fl':(1.3,.95,.6),'rl':(-1.3,.95,.55),'side':(0,1.6,.18),'top':(0,.0001,1.8),'front':(1.6,0,.25)}
for k,p in views.items():
    co.location=Vector(p);d=Vector((0,0,.14))-co.location;co.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=f'{out}_{k}.png';bpy.ops.render.render(write_still=True)
