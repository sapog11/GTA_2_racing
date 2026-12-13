import bpy,bmesh,sys,json,math,numpy as np
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:]
src,out=args[0],args[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
body=bpy.data.objects['Body'];me=body.data
P=json.loads(open(args[2]).read()) if len(args)>2 else {}
g=lambda k,d:P.get(k,d)
import numpy as _np
_co=_np.array([v.co[:] for v in me.vertices]);_mn,_mx=_co.min(0),_co.max(0)
def XP(t):return _mn[0]+t*(_mx[0]-_mn[0])
def ZP(t):return _mn[2]+t*(_mx[2]-_mn[2])
def YP(t):return t*(_mx[1]-_mn[1])/2
bpy.ops.object.select_all(action='DESELECT');body.select_set(True);bpy.context.view_layer.objects.active=body
bpy.ops.object.mode_set(mode='EDIT')
planes=[((XP(t),0,0),(1,0,0)) for t in g('cutsX',[.07,.15,.36,.40,.53,.88])]+[((0,0,ZP(t)),(0,0,1)) for t in g('cutsZ',[.15,.58,.60,.68,.90,.92])]+[((0,s_*YP(t),0),(0,1,0)) for t in g('cutsY',[.62,.78]) for s_ in(1,-1)]
GB=g('glassEnd',[.745,.722]);HB=g('hoodStart',[.775,.742])
def vplanes(a,b):
    r=[]
    for s_ in(1,-1):
        dx=XP(b)-XP(a);dy=s_*YP(.6);r.append(((XP(a),0,0),(dy,-dx,0)))
    return r
def xzplane(p1,p2):
    dx=XP(p2[0])-XP(p1[0]);dz=ZP(p2[1])-ZP(p1[1]);return ((XP(p1[0]),0,ZP(p1[1])),(dz,0,-dx))
CP=g('cPillar',[[.36,.68],[.435,.92]]);AP=g('aLine',[[.52,.92],[.68,.68]])
planes+=vplanes(*GB)+vplanes(*HB)+[xzplane(*CP),xzplane(*AP)]
for co,no in planes:
    bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.bisect(plane_co=co,plane_no=no,use_fill=False,clear_inner=False,clear_outer=False)
bpy.ops.object.mode_set(mode='OBJECT');me=body.data
print('after cuts faces',len(me.polygons))
img=me.materials[0].node_tree.nodes  # find base color image
bc=None
for n in img:
    if n.type=='TEX_IMAGE' and n.image and 'normal' not in n.image.name and 'metal' not in n.image.name: bc=n.image
W,H=bc.size;px=np.empty(W*H*4,np.float32);bc.pixels.foreach_get(px);px=px.reshape(H,W,4)
nf=len(me.polygons)
cen=np.empty(nf*3,np.float32);me.polygons.foreach_get('center',cen);cen=cen.reshape(-1,3)
nor=np.empty(nf*3,np.float32);me.polygons.foreach_get('normal',nor);nor=nor.reshape(-1,3)
area=np.empty(nf,np.float32);me.polygons.foreach_get('area',area)
uv=np.empty(len(me.loops)*2,np.float32);me.uv_layers[0].data.foreach_get('uv',uv);uv=uv.reshape(-1,2)
ls=np.empty(nf,np.int32);me.polygons.foreach_get('loop_start',ls);lt=np.empty(nf,np.int32);me.polygons.foreach_get('loop_total',lt)
fuv=np.array([uv[s:s+t].mean(0) for s,t in zip(ls,lt)])
col=px[np.clip((fuv[:,1]%1)*H,0,H-1).astype(int),np.clip((fuv[:,0]%1)*W,0,W-1).astype(int),:3]
V=col.max(1);S=(col.max(1)-col.min(1))/(col.max(1)+1e-5)
x,y,z=cen.T;nx,ny,nz=nor.T
mn,mx=_mn,_mx
L=mx[0]-mn[0];X=(x-mn[0])/L          # 0 rear .. 1 front
Wd=mx[1]-mn[1];Yn=y/(Wd/2)            # -1..1
Hh=mx[2]-mn[2];Z=(z-mn[2])/Hh         # 0 bottom .. 1 top
belt=g('belt',.58)
def xb(B,Yv):return B[0]+(B[1]-B[0])*np.minimum(np.abs(Yv)/.6,1.3)
def winds(part):
    xg=xb(GB,Yn);xh=xb(HB,Yn)
    part[(part=='Body_Hood')|(part=='Glass_Front')|(part=='Trim_Cowl')]='Body'
    part[up&(X>.53)&(X<xg)&(nz>.2)&(np.abs(Yn)<.62)&(np.abs(ny)<.6)]='Glass_Front'
    part[(Z>.55)&(X>=xg)&(X<xh)&(nz>.3)&(np.abs(Yn)<.72)]='Trim_Cowl'
    part[(nz>0)&(X>=xh)&(X<=g('bfX',.88))&(Z>.42)&(np.abs(Yn)<.78)]='Body_Hood'
    return part
part=np.array(['Body']*nf,dtype=object)
up=Z>belt
part[(nz>0)&(X<.15)&(X>=.07)&(Z>.42)&(np.abs(Yn)<.80)]='Body_Trunk'
part[(X>g('bfX',.88))&(Z<=.62)]='Body_BumperF'
part[(X<g('brX',.07))&(Z<=.70)]='Body_BumperR'
door=(np.abs(ny)>.3)&(Z>.15)&(Z<=belt)&(X>g('doorX0',.40))&(X<g('doorX1',.66))
part[door&(y>0)]='Body_DoorFL';part[door&(y<0)]='Body_DoorFR'
part[up&(X>.36)&(X<=.53)&(Z>.90)&(nz>.6)]='Body_Roof'
# smoothing by face adjacency (majority of neighbours)
ek=np.empty(len(me.loops),np.int32);me.loops.foreach_get('edge_index',ek)
fid=np.repeat(np.arange(nf),lt)
order=np.argsort(ek);eks=ek[order];fs=fid[order]
same=eks[1:]==eks[:-1];A=fs[:-1][same];B=fs[1:][same]
nb=[[] for _ in range(nf)]
for a_,b_ in zip(A,B):nb[a_].append(b_);nb[b_].append(a_)
from collections import Counter
for it in range(g('smooth',1)):
    newp=part.copy()
    for i in range(nf):
        if not nb[i]:continue
        c=Counter([part[j] for j in nb[i]]);c[part[i]]+=1
        lab,cnt=c.most_common(1)[0]
        if cnt>=2 and lab!=part[i]:newp[i]=lab
    part=newp
part=winds(part)
def lin(p1,p2,Xv):return p1[1]+(p2[1]-p1[1])*(Xv-p1[0])/(p2[0]-p1[0])
e=1e-4
xc=CP[0][0]+(Z-CP[0][1])*(CP[1][0]-CP[0][0])/(CP[1][1]-CP[0][1])
win=(Z>.68+e)&(Z<.92-e)&(X>xc+e)&(Z<lin(AP[0],AP[1],X)-e)&(np.abs(ny)>.3)&(np.abs(Yn)>.4)
part[win&(y>0)]='Glass_SideL';part[win&(y<0)]='Glass_SideR'
part[(X>.15)&(X<.36)&(nz>.3)&(np.abs(Yn)<.62)&(Z>.6)]='Trim_EngineCover'
mir=(np.abs(Yn)>g('mirY',.86))&(Z>belt-.04)&(Z<belt+.22)&(X>.56)&(X<.70)
part[mir&(y>0)]='Body_MirrorL';part[mir&(y<0)]='Body_MirrorR'
lamp=(V>g('lampV',.55))&((X>.86)|(X<.08))&(Z>.3)
part[lamp&(X>.5)]='Lamp_Front';part[lamp&(X<=.5)]='Lamp_Rear'
intk=(V<.06)&(part=='Body_BumperF')&(Z<.5)
part[intk]='Body_IntakeF'
names=sorted(set(part))
print('COUNTS',{n:int((part==n).sum()) for n in names})
# separate
bpy.ops.object.select_all(action="DESELECT");body.select_set(True);bpy.context.view_layer.objects.active=body
for n in names:
    if n=='Body':continue
    sel=(part==n)
    bpy.ops.object.mode_set(mode='EDIT');bm=bmesh.from_edit_mesh(body.data);bm.faces.ensure_lookup_table()
    for v in bm.verts:v.select=False
    for e in bm.edges:e.select=False
    for f in bm.faces:f.select=False
    for i in np.nonzero(sel)[0]:bm.faces[int(i)].select=True
    bm.select_mode={'FACE'};bm.select_flush_mode();bmesh.update_edit_mesh(body.data)
    bpy.ops.mesh.separate(type='SELECTED');bpy.ops.object.mode_set(mode='OBJECT')
    new=[o for o in bpy.context.selected_objects if o!=body][-1];new.name=n;new.data.name=n
    keep=part!=n;part=part[keep];me=body.data
    for o in bpy.context.selected_objects:o.select_set(False)
    body.select_set(True)
print('OBJS',[o.name for o in bpy.data.objects])
bpy.ops.wm.save_as_mainfile(filepath=out)
