# Source = the plain zombify.py output (public/models/people/zombie before commit "zombie v3"), NOT the already mutated files.
# usage: blender -b --python zombie_mutate.py -- <src_dir> <dst_dir> <variant>
# Zombie upgrade: reshape skinned Tripo zombies in bind pose + bone-attached extras (glowing eyes, pustules, claws, spikes)
import bpy,bmesh,sys,os,math,random
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
args=sys.argv[sys.argv.index('--')+1:];SRC,DST,VAR=args[0],args[1],args[2]
SPEC={
 'girl':      ('girl',      dict(bulk=.7,eyes=(1,.25,.05),head=1.75,hand=2.2)),
 'office':    ('office',    dict(bulk=.75,eyes=(1,.25,.05),head=1.75,hand=2.2)),
 'pub_guy':   ('pub_guy',   dict(bulk=.8,eyes=(1,.25,.05),belly=.03,head=1.7,hand=2.3)),
 'street_guy':('street_guy',dict(bulk=.75,eyes=(1,.25,.05),head=1.75,hand=2.2)),
 'worker':    ('worker',    dict(bulk=.75,eyes=(1,.25,.05),head=1.7,hand=2.3)),
 'babicka':   ('babicka',   dict(bulk=.7,eyes=(1,.25,.05),head=1.75,hand=2.1)),
 'tank':      ('pub_guy',   dict(bulk=1.25,tank=1,eyes=(1,.1,.02),spikes=1,head=1.2,hand=2.8)),
 'boomer':    ('pub_guy',   dict(bulk=.5,belly=.24,eyes=(.8,1,.1),pustules=16,head=1.6,hand=2.0)),
 'hunter':    ('street_guy',dict(bulk=.55,eyes=(.3,.7,1),claws=1,head=1.6,hand=2.2)),
 'blade':     ('street_guy',dict(bulk=.6,eyes=(1,.85,.2),head=1.3,hand=.55,blades=1,spikes=1)),
 'boss':      ('pub_guy',   dict(bulk=1.6,tank=1,eyes=(1,.05,.0),spikes=1,head=1.3,hand=3.0,pustules=24,belly=.08)),
 'spitter':   ('office',    dict(bulk=.55,eyes=(.5,1,.1),head=1.7,hand=2.0,throat=.1,sacs=10)),
}
src,C=SPEC[VAR];random.seed(hash(VAR)%999)
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=os.path.join(SRC,src+'.glb'))
for o in list(bpy.data.objects):
    if o.name.startswith('Icosphere'):bpy.data.objects.remove(o)
arm=[o for o in bpy.data.objects if o.type=='ARMATURE'][0];me=[o for o in bpy.data.objects if o.type=='MESH'][0]
arm.data.pose_position='REST';bpy.context.view_layer.update()
M=arm.matrix_world.inverted()@me.matrix_world;Mi=M.inverted();B=arm.data.bones
gi={g.index:g.name for g in me.vertex_groups}
V=me.data.vertices
P=[M@v.co for v in V];W=[{gi[g.group]:g.weight for g in v.groups if g.weight>0} for v in V]
def wsum(i,pref):return sum(w for n,w in W[i].items() if any(n.startswith(p) for p in pref))
def seg(b,p):
    h,t=B[b].head_local,B[b].tail_local;d=t-h;L=d.length_squared or 1e-9;s=max(0,min(1,(p-h).dot(d)/L));return h+d*s
# bone chains for radial scaling
LIMB=['L_Upperarm','L_Forearm','L_Thigh','L_Calf','R_Upperarm','R_Forearm','R_Thigh','R_Calf']
def axis_bone(n):
    for k in LIMB:
        if n.startswith(k):return k
    return None
# vertex normals in arm space
me.data.calc_normals_split() if hasattr(me.data,'calc_normals_split') else None
N0=[(M.to_3x3()@v.normal) for v in V];KEY={}
for i,p in enumerate(P):KEY.setdefault((round(p.x,4),round(p.y,4),round(p.z,4)),[]).append(i)
N=[None]*len(P)
for ids in KEY.values():
    a=sum((N0[i] for i in ids),Vector()).normalized()
    for i in ids:N[i]=a
new=[p.copy() for p in P]
def grow(bone,f,pivot_tail=False):
    b=B[bone];c=b.head_local
    for i,p in enumerate(P):
        w=W[i].get(bone,0)
        if w>0:new[i]+=(p-c)*(f-1)*w
if C.get('head'):grow('Head',C['head'])
if C.get('hand'):
    for L in 'LR':grow(L+'_Hand',C['hand'])
def radial(fac_fn):
    for i,p in enumerate(P):
        d=Vector()
        for n,w in W[i].items():
            k=axis_bone(n)
            if not k:continue
            f=fac_fn(k)
            if f==1:continue
            c=seg(k,p);d+=w*(f-1)*(p-c)
        new[i]+=d
def blob(c,r,a,dirv=None):
    for i,p in enumerate(P):
        q=(p-c).length_squared/(r*r)
        if q<6:new[i]+=(dirv if dirv else N[i])*a*math.exp(-q)
H=max(p.z for p in P);head=B['Head'].head_local;fwd=Vector((1,0,0))
if C.get('gaunt'):
    g=C['gaunt'];radial(lambda k:g if ('arm' in k or 'Forearm' in k) else (g*1.04 if ('Thigh' in k or 'Calf' in k) else 1))
    # sunken cheeks / ribs: pull chest-side verts in a bit
    for i,p in enumerate(P):
        w=wsum(i,['Spine02','Spine01']);
        if w>.3:new[i]+=-N[i]*.006*w*(1-g)*6
if C.get('belly'):
    a=C['belly'];c=(B['Spine01'].head_local+B['Waist'].head_local)/2+fwd*.04
    for i,p in enumerate(P):
        h=Vector((p.x-c.x+.03,p.y-c.y,0))
        if h.length<1e-4:continue
        h.normalize();q=((p.z-c.z)/.16)**2+((p.y-c.y)/.2)**2
        f=max(0,h.dot(fwd)*.7+.3)*math.exp(-q)*(1-min(1,wsum(i,['L_','R_'])))
        new[i]+=h*a*f
if C.get('throat'):
    n0=B['NeckTwist01'].head_local;c=n0+Vector((.035,0,-.01))
    for i,p in enumerate(P):
        q=((p-c).length/.06)**2
        if q<6 and (W[i].get('NeckTwist01',0)+W[i].get('NeckTwist02',0)+W[i].get('Spine02',0)+W[i].get('Head',0))>.3:new[i]+=N[i]*C['throat']*math.exp(-q)
if C.get('bulk'):
    b_=C['bulk'];radial(lambda k:1+1.0*b_ if 'Upperarm' in k else (1+1.3*b_ if 'Forearm' in k else (1+.55*b_ if 'Thigh' in k else (1+.6*b_ if 'Calf' in k else 1))))
    for s_ in (1,-1):
        sh=B[('L' if s_>0 else 'R')+'_Upperarm'].head_local;blob(sh+Vector((0,0,.03)),.1,.07*b_)
        pc=Vector((B['Spine02'].head_local.x+.06,sh.y*.5,sh.z-.09));blob(pc,.09,.05*b_,Vector((1,0,0)))
        hd=B[('L' if s_>0 else 'R')+'_Hand'].head_local;blob(hd+Vector((0,0,-.04)),.06,.03*b_)
    sp=B['Spine02'].head_local;blob(sp+Vector((-.06,0,.04)),.12,.06*b_);blob(sp+Vector((.05,0,0)),.1,.035*b_)
if C.get('tank'):
    # massive shoulders, arms and fists, small head sunk into hulking back
    for i,p in enumerate(P):
        w=wsum(i,['Head','Neck']);
        if w>.2:new[i]=new[i].lerp(head+(p-head)*.82+Vector((.01,0,-.035)),w)
for i,v in enumerate(V):v.co=Mi@new[i]
me.data.update()
bpy.context.view_layer.objects.active=me
try:
    bpy.ops.mesh.customdata_custom_splitnormals_clear()
except Exception as e:print('cn',e)
# keep feet on ground / height ratio stable
bpy.context.view_layer.update()
bvh=BVHTree.FromPolygons([M@v.co for v in V],[tuple(f.vertices) for f in me.data.polygons])
def mat(name,col,em=0,rough=.6,met=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=met
    if em:b.inputs['Emission Color'].default_value=(*col,1);b.inputs['Emission Strength'].default_value=em
    return m
PARTS=[]
def attach(ob,bone):PARTS.append((ob,bone))
def sphere(name,loc,r,m,bone,seg=8,scale=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=max(4,seg//2+1),radius=r)
    d=bpy.data.meshes.new(name);bm.to_mesh(d);bm.free();[setattr(p,'use_smooth',True) for p in d.polygons]
    o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);d.materials.append(m)
    o.location=arm.matrix_world@loc;o.scale=scale;bpy.context.view_layer.update();attach(o,bone);return o
def cone(name,base,tip,r,m,bone,seg=6):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=0,depth=(tip-base).length)
    d=bpy.data.meshes.new(name);bm.to_mesh(d);bm.free();o=bpy.data.objects.new(name,d);bpy.context.scene.collection.objects.link(o);d.materials.append(m)
    q=(tip-base).to_track_quat('Z','Y');o.matrix_world=arm.matrix_world@(Matrix.Translation((base+tip)/2)@q.to_matrix().to_4x4());bpy.context.view_layer.update();attach(o,bone);return o
# glowing eyes: find face surface at eye height by ray from front
hv=[new[i] for i in range(len(P)) if W[i].get('Head',0)>.6]
zmin=min(p.z for p in hv);zmax=max(p.z for p in hv);hc=sum(hv,Vector())/len(hv)
ez=zmin+(zmax-zmin)*.52;eyes=[]
if C.get('eyes'):
    em=mat('zeye',C['eyes'],em=5)
    sock=mat('zsock',(.02,.0,.0),rough=1)
    hw=(max(p.y for p in hv)-min(p.y for p in hv))
    for s in (1,-1):
        o=Vector((hc.x+.3,hc.y+s*hw*.17,ez));hit=bvh.ray_cast(o,Vector((-1,0,0)))
        if hit[0] is None:continue
        pt=hit[0]+Vector((-.004,0,0));r=hw*.07
        sphere('zsock_'+str(s),pt+Vector((-.002,0,0)),r*1.35,sock,'Head',scale=(.5,1,.8))
        eyes.append(sphere('zeye_'+str(s),pt+Vector((.0025,0,0)),r,em,'Head',scale=(.6,1,.75)))
if C.get('pustules'):
    pm=mat('zpus',(.5,.62,.1),em=.3,rough=.2);c=(B['Spine01'].head_local+B['Waist'].head_local)/2
    n=0;tries=0
    while n<C['pustules'] and tries<500:
        tries+=1;a=random.uniform(-2.2,2.2);z=c.z+random.uniform(-.1,.2)
        dv=Vector((math.cos(a),math.sin(a),0));o=Vector((c.x,c.y,z))+dv*.5;hit=bvh.ray_cast(o,-dv)
        if hit[0] is None:continue
        _,_,fi,_=bvh.find_nearest(hit[0]);vi=me.data.polygons[fi].vertices[0]
        if wsum(vi,['L_','R_'])>.15 or wsum(vi,['Spine','Waist','Pelvis','Hip'])<.5:continue
        r=random.uniform(.008,.02);n+=1
        sphere('zpus%d'%n,hit[0]+hit[1]*r*.3,r,pm,'Spine01' if z>B['Spine01'].head_local.z else 'Waist',seg=8)
if C.get('sacs'):
    sm=mat('zsac',(.45,.85,.1),em=1.5,rough=.15);c=B['NeckTwist01'].head_local;n=0;tries=0
    while n<C['sacs'] and tries<400:
        tries+=1;a_=random.uniform(-1.6,1.6);z=c.z+random.uniform(-.05,.03);dv=Vector((math.cos(a_),math.sin(a_),0));o=Vector((c.x,c.y,z))+dv*.3;hit=bvh.ray_cast(o,-dv)
        if hit[0] is None:continue
        r=random.uniform(.006,.014);n+=1;sphere('zsac%d'%n,hit[0]+hit[1]*r*.3,r,sm,'NeckTwist01' if z<B['NeckTwist02'].head_local.z else 'NeckTwist02',seg=8)
if C.get('claws'):
    cm=mat('zclaw',(.85,.8,.65),rough=.35)
    for s,L in ((1,'L'),(-1,'R')):
        h=B[L+'_Hand'];d=(h.tail_local-h.head_local).normalized()
        hvv=[new[i] for i in range(len(P)) if W[i].get(L+'_Hand',0)>.5];tipd=max((p-h.head_local).dot(d) for p in hvv)
        tip=h.head_local+d*(tipd-.012)
        for k in range(4):
            base=tip+Vector((.011*(k-1.5),0,0))
            cone('zclaw%s%d'%(L,k),base,base+d*.07+Vector((.015,0,0)),.006,cm,L+'_Hand')
if C.get('blades'):
    bl=mat('zbone',(.86,.8,.62),rough=.3)
    for s,L in ((1,'L'),(-1,'R')):
        f=B[L+'_Forearm'];d=(f.tail_local-f.head_local).normalized()
        w0=f.tail_local
        cone('zblade%s'%L,w0-d*.03,w0+d*.42+Vector((.06,0,-.02)),.03,bl,L+'_Forearm',seg=4)
        cone('zbladeb%s'%L,f.head_local+d*.02,f.head_local-d*.14+Vector((-.03,0,.03)),.018,bl,L+'_Forearm',seg=4)
    hd=B['Head'].head_local
    for s in (1,-1):cone('zjaw%d'%s,hd+Vector((.05,s*.035,-.0)),hd+Vector((.11,s*.07,-.07)),.009,bl,'Head',seg=4)
if C.get('spikes'):
    bm_=mat('zbone',(.82,.76,.62),rough=.4)
    sp=B['Spine02'];
    for k in range(6):
        y=random.uniform(-.08,.08);z=sp.head_local.z+random.uniform(-.05,.07)
        o=Vector((-.5,y,z));hit=bvh.ray_cast(o,Vector((1,0,0)))
        if hit[0] is None:continue
        cone('zspike%d'%k,hit[0]+Vector((.01,0,0)),hit[0]+Vector((-.06,y*.5,.04)),.014,bm_,'Spine02')
    for s,L in ((1,'L'),(-1,'R')):
        sh=B[L+'_Upperarm'].head_local;o=sh+Vector((0,s*.3,.25));hit=bvh.ray_cast(o,(sh-o).normalized())
        if hit[0]:cone('zsh'+L,hit[0],hit[0]+Vector((-.02,s*.04,.06)),.016,bm_,L+'_Upperarm')
for ob,bone in PARTS:
    vg=ob.vertex_groups.new(name=bone);vg.add(list(range(len(ob.data.vertices))),1.0,'REPLACE')
    for q in ob.data.polygons:q.use_smooth=True
bpy.ops.object.select_all(action='DESELECT')
for ob,_ in PARTS:ob.select_set(True)
me.select_set(True);bpy.context.view_layer.objects.active=me
if PARTS:bpy.ops.object.join()
arm.data.pose_position='POSE'
os.makedirs(DST,exist_ok=True);out=os.path.join(DST,VAR+'.glb')
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_image_format='JPEG',export_jpeg_quality=82,export_animations=True,export_skins=True,export_apply=False)
print('OK',VAR,round(os.path.getsize(out)/1024),'KB',flush=True)
