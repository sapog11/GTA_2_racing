# usage: blender -b --python zombie_car.py -- <kenney_car.glb> <out.glb> <seed>
# Zombie car from a Kenney car: dented body, baked rust/mould/blood texture, boarded windows, spiked ram, bone spikes, green lights
import bpy,bmesh,sys,os,math,random
from mathutils import Vector,Matrix,noise
a=sys.argv[sys.argv.index('--')+1:];SRC,OUT,SEED=a[0],a[1],int(a[2])
random.seed(SEED)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=SRC)
sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=4;sc.cycles.device='CPU'
nw=[o for o in bpy.data.objects if o.type=='MESH' and not o.name.startswith('wheel')]
if len(nw)>1:
    bpy.ops.object.select_all(action='DESELECT')
    for o in nw:o.select_set(True)
    bpy.context.view_layer.objects.active=nw[0];bpy.ops.object.join()
body=bpy.context.view_layer.objects.active if len(nw)>1 else nw[0];me=body.data
bb=[body.matrix_world@Vector(c) for c in body.bound_box];mn=Vector((min(v.x for v in bb),min(v.y for v in bb),min(v.z for v in bb)));mx=Vector((max(v.x for v in bb),max(v.y for v in bb),max(v.z for v in bb)))
L=mx.y-mn.y;W=mx.x-mn.x;H=mx.z-mn.z
# --- dents
for v in me.vertices:
    p=body.matrix_world@v.co;n=noise.noise(p*3.1+Vector((SEED,0,0)))
    if n<-.25:v.co-=v.normal*(-n-.25)*.09
me.update()
# --- bake grime texture on new UV
orig=me.uv_layers[0].name
uv2=me.uv_layers.new(name='bake');me.uv_layers.active=uv2
bpy.ops.object.select_all(action='DESELECT');bpy.context.view_layer.objects.active=body;body.select_set(True)
bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.01);bpy.ops.object.mode_set(mode='OBJECT')
img=bpy.data.images.new('zcar_tex',1024,1024)
src_mat=me.materials[0];m=src_mat.copy();m.name='zcar';me.materials[0]=m
nt=m.node_tree;N=nt.nodes;Lk=nt.links
bsdf=[n for n in N if n.type=='BSDF_PRINCIPLED'][0];teximg=[n for n in N if n.type=='TEX_IMAGE'][0]
uvn=N.new('ShaderNodeUVMap');uvn.uv_map=orig;Lk.new(uvn.outputs[0],teximg.inputs[0])
tc=N.new('ShaderNodeTexCoord')
def noi(scale,det=6,rough=.6):
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=rough;Lk.new(tc.outputs['Object'],n.inputs['Vector']);return n
def ramp(inp,stops):
    r=N.new('ShaderNodeValToRGB');Lk.new(inp,r.inputs[0]);el=r.color_ramp.elements
    el[0].position,el[0].color=stops[0];el[1].position,el[1].color=stops[1];return r
def mix(a,b,fac,mode='MIX'):
    x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=mode;Lk.new(fac,x.inputs[0]);Lk.new(a,x.inputs[6]) if not isinstance(a,tuple) else None
    if isinstance(a,tuple):x.inputs[6].default_value=a
    if isinstance(b,tuple):x.inputs[7].default_value=b
    else:Lk.new(b,x.inputs[7])
    return x.outputs[2]
# desaturate + darken original paint toward olive
hs=N.new('ShaderNodeHueSaturation');hs.inputs['Saturation'].default_value=.45;hs.inputs['Value'].default_value=.75;Lk.new(teximg.outputs[0],hs.inputs['Color'])
base=mix(hs.outputs[0],(.2,.24,.12,1),ramp(noi(1.6).outputs[0],((.3,(.15,.15,.15,1)),(.8,(.55,.55,.55,1)))).outputs[0])
rust=ramp(noi(11,8,.7).outputs[0],((.58,(0,0,0,1)),(.64,(1,1,1,1))))
c1=mix(base,(.36,.14,.04,1),rust.outputs[0])
mould=ramp(noi(18,6,.65).outputs[0],((.64,(0,0,0,1)),(.7,(1,1,1,1))))
c2=mix(c1,(.18,.32,.05,1),mould.outputs[0])
blood=ramp(noi(7,10,.8).outputs[0],((.7,(0,0,0,1)),(.72,(1,1,1,1))))
c3=mix(c2,(.28,.0,.0,1),blood.outputs[0])
dirt=ramp(noi(14,4).outputs[0],((.3,(.55,.55,.55,1)),(.8,(1,1,1,1))))
c4=mix(c3,dirt.outputs[0],None if False else dirt.outputs[1],'MULTIPLY') if False else None
mm=N.new('ShaderNodeMix');mm.data_type='RGBA';mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1;Lk.new(c3,mm.inputs[6]);Lk.new(dirt.outputs[0],mm.inputs[7])
em=N.new('ShaderNodeEmission');Lk.new(mm.outputs[2],em.inputs[0]);out=[n for n in N if n.type=='OUTPUT_MATERIAL'][0];Lk.new(em.outputs[0],out.inputs[0])
it=N.new('ShaderNodeTexImage');it.image=img;N.active=it;it.select=True
sc.cycles.bake_type='EMIT';bpy.ops.object.select_all(action='DESELECT');body.select_set(True);bpy.context.view_layer.objects.active=body
bpy.ops.object.bake(type='EMIT',margin=4,use_clear=True)
img.filepath_raw=os.path.splitext(OUT)[0]+'_tex.png';img.file_format='PNG';img.save()
# rebuild clean material
for n in list(N):
    if n not in (out,):N.remove(n)
b=N.new('ShaderNodeBsdfPrincipled');b.inputs['Roughness'].default_value=.85;b.inputs['Metallic'].default_value=.1;t=N.new('ShaderNodeTexImage');t.image=img;u=N.new('ShaderNodeUVMap');u.uv_map='bake'
Lk.new(u.outputs[0],t.inputs[0]);Lk.new(t.outputs[0],b.inputs['Base Color']);Lk.new(b.outputs[0],out.inputs[0])
me.uv_layers.remove(me.uv_layers[orig]);me.uv_layers.active=me.uv_layers['bake']
# --- extras
def pm(name,col,em=0,rough=.6,met=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=met
    if em:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    return m
MB=pm('zbone',(.8,.74,.6),rough=.45);MW=pm('zwood',(.28,.18,.1),rough=.9);MI=pm('ziron',(.12,.11,.1),rough=.5,met=.8);MG=pm('zglow',(.45,1,.15),em=8)
parts=[]
def add(bm,name,mat):
    d=bpy.data.meshes.new(name);bm.to_mesh(d);bm.free();o=bpy.data.objects.new(name,d);sc.collection.objects.link(o);d.materials.append(mat);parts.append(o);return o
def box(c,s,mat,rot=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=s,verts=bm.verts);bmesh.ops.rotate(bm,cent=(0,0,0),matrix=Matrix.Rotation(rot,3,'Y'),verts=bm.verts);bmesh.ops.translate(bm,vec=c,verts=bm.verts);return add(bm,'box',mat)
def cone(base,tip,r,mat,seg=6):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=0,depth=(tip-base).length);q=(tip-base).to_track_quat('Z','Y')
    bmesh.ops.transform(bm,matrix=Matrix.Translation((base+tip)/2)@q.to_matrix().to_4x4(),verts=bm.verts);return add(bm,'cone',mat)
from mathutils.bvhtree import BVHTree
dg=bpy.context.evaluated_depsgraph_get();bvh=BVHTree.FromObject(body,dg)
inv=body.matrix_world.inverted()
def hit(o,d):
    r=bvh.ray_cast(inv@o,(inv.to_3x3()@d).normalized())
    return (body.matrix_world@r[0],(body.matrix_world.to_3x3()@r[1]).normalized()) if r[0] else (None,None)
fy=mn.y;zb=mn.z+H*.32
# front ram: iron bar + bone spikes
box(Vector((0,fy-.06,zb)),Vector((W*.95,.06,.1)),MI)
box(Vector((0,fy-.06,zb+.14)),Vector((W*.8,.05,.06)),MI)
for k in range(7):
    x=(k/6-.5)*W*.85;b0=Vector((x,fy-.08,zb+random.uniform(-.03,.12)));cone(b0,b0+Vector((random.uniform(-.05,.05),-.28-random.uniform(0,.12),random.uniform(-.04,.06))),.035,MB)
# roof spikes
for k in range(5+SEED%3):
    o=Vector((random.uniform(-W*.3,W*.3),random.uniform(mn.y+L*.35,mn.y+L*.7),mx.z+1));p,n=hit(o,Vector((0,0,-1)))
    if p:cone(p,p+n*.25+Vector((0,random.uniform(-.1,.1),0)),.04,MB)
# boards over side windows + windscreen
for s in (1,-1):
    for k in range(2):
        o=Vector((s*(W+1),mn.y+L*(.45+k*.14),mn.z+H*.78));p,n=hit(o,Vector((-s,0,0)))
        if p:box(p+n*.02,Vector((.03,L*.13,.06)),MW,rot=random.uniform(-.35,.35))
o=Vector((0,mn.y-1,mn.z+H*.8));p,n=hit(o,Vector((0,1,.2)))
if p:
    for k in range(2):box(p+n*.03+Vector((0,0,(k-.5)*.12)),Vector((W*.75,.03,.07)),MW,rot=0)
# glowing green headlights
for s in (1,-1):
    o=Vector((s*W*.32,mn.y-1,mn.z+H*.45));p,n=hit(o,Vector((0,1,0)))
    if p:box(p+Vector((0,-.01,0)),Vector((.16,.03,.07)),MG)
# join extras into body
bpy.ops.object.select_all(action='DESELECT')
for o in parts:o.select_set(True)
body.select_set(True);bpy.context.view_layer.objects.active=body;bpy.ops.object.join()
# darken wheels (shared colormap): leave
bpy.ops.export_scene.gltf(filepath=OUT,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=85)
print('OK',OUT,round(os.path.getsize(OUT)/1024),'KB')
