import bpy,sys
D='/home/user/gta_2_racing/blender/cars/'
g={'__name__':'kz'}
exec(compile(open(D+'koncept_loft.py').read(),'loft','exec'),g)
ob=bpy.data.objects['KZBody']
g['finish'](ob); g['wheels']()
exec(compile(open(D+'koncept_details.py').read(),'det','exec'),g)
g['build_details_kz']()
print('OBJS',[(o.name,len(o.data.vertices)) for o in bpy.data.objects if o.type=='MESH'])
bpy.ops.wm.save_as_mainfile(filepath='/tmp/kz/kz.blend')
