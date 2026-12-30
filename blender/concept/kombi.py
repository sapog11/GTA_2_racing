"""Estate for the traffic: long tail and roof grown out of the felda body, silver paint, no stickers.
blender -b -P kombi.py -> public/models/cars/ai/traffic_kombi_b.glb"""
import bpy,bmesh,numpy as np,math
D='D:/Usti_web/public/models/cars/ai/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=D+'felda.glb'); S=bpy.context.scene; bpy.context.view_layer.update()
O=[o for o in S.objects if o.type=='MESH']
for o in O:
    M=o.matrix_world.copy(); o.parent=None; o.data.transform(M); o.matrix_world.identity()
B=next(o for o in O if o.name=='Body')
import mathutils
# ---- texture: green -> silver, stickers painted out
img=next(n.image for n in B.data.materials[0].node_tree.nodes if n.type=='TEX_IMAGE' and n.image.colorspace_settings.name=='sRGB'); W,H=img.size
A=np.empty(W*H*4,np.float32); img.pixels.foreach_get(A); A=A.reshape(H,W,4); C=A[...,:3]
def mask(cond):
    m=np.zeros((H,W),bool); uv=B.data.uv_layers.active.data
    for p in B.data.polygons:
        if not cond(p.center,p.normal): continue
        T=np.array([uv[i].uv[:] for i in p.loop_indices])*[W,H]; a=np.floor(T.min(0)).astype(int)-1; b=np.ceil(T.max(0)).astype(int)+1
        a=np.maximum(a,0); b=np.minimum(b,[W-1,H-1]); 
        if (b<=a).any() or (b-a).max()>600: continue
        X,Y=np.meshgrid(np.arange(a[0],b[0]+1)+.5,np.arange(a[1],b[1]+1)+.5); ins=None; s=[]
        for k in range(3):
            P,Q=T[k],T[(k+1)%3]; s.append((Q[0]-P[0])*(Y-P[1])-(Q[1]-P[1])*(X-P[0]))
        s=np.array(s); ins=(s>=-1.5*20).all(0)|(s<=1.5*20).all(0); m[a[1]:b[1]+1,a[0]:b[0]+1]|=ins
    return m
mx,mn=C.max(-1),C.min(-1); L=C.mean(-1); sat=(mx-mn)/(mx+1e-4)
green=(C[...,1]>=C[...,0]*1.12)&(C[...,2]>=C[...,0]*1.05)&(sat>.30)&(L>.07)&(L<.75)
def blur(m,r):
    f=m.astype(np.float32)
    for ax in(0,1):
        c=np.cumsum(np.concatenate([np.zeros_like(np.take(f,[0],ax)),f],ax),ax); n=f.shape[ax]; a=np.clip(np.arange(n)-r,0,n); b=np.clip(np.arange(n)+r+1,0,n); f=(np.take(c,b,ax)-np.take(c,a,ax))/(2*r+1)
    return f
print('L med',np.median(L[green]))
green=(blur(green,4)>.45)&((sat>.12)|(L>.12))&~((C[...,0]>C[...,1]*1.5)&(L>.2))
side=mask(lambda c,n:abs(n.y)>.6 and .055<c.z<.175); rear=mask(lambda c,n:c.x<-.30 and c.z>.255)
sil=np.array([.60,.62,.64]); lum=np.clip(L/np.median(L[green]),.35,1.35)
N=C.copy(); N[green]=(sil*np.clip(.55+.45*lum[...,None],.4,1.18))[green]
st=side&~green&((L>.45)|(sat>.35))&~((C[...,0]>C[...,2]*1.8)&(L>.25)); st=blur(st,3)>.2; st&=side; N[st]=sil
tx=rear&(L>.10)&(sat<.45); tx=(blur(tx,3)>.06)&rear; N[tx]=np.array([.035,.038,.042])
A[...,:3]=N; ni=bpy.data.images.new('kombi',W,H); ni.pixels.foreach_set(A.ravel()); ni.update(); ni.scale(1024,1024); ni.pack()
for o in O:
    for m in o.data.materials:
        for n in m.node_tree.nodes:
            if n.type=='TEX_IMAGE':
                if n.image==img: n.image=ni
                elif n.image!=ni and n.image.size[0]>512: n.image.scale(512,512)
print('green %.2f stripes %.3f text %.3f'%(green.mean(),st.mean(),tx.mean()))
# ---- shape: tail 13 % longer, roof carried back, tailgate more upright
def warp(co):
    x,y,z=co
    f=min(1,max(0,(z-.17)/.07)); xs=-.408+.173*f
    if x<xs:
        t=min(1,(xs-x)/(.5+xs)); x=x-.150*t
        if z>.20: k=min(1,(z-.20)/.15); x-=.030*k*t; z+=.016*k*t
    if z>.30 and x<.1: z-=.010*min(1,(z-.30)/.06)
    return x,y,z
for v in B.data.vertices: v.co=warp(v.co)
for o in O:
    if o!=B and o.name.startswith('Wheel_R'):
        for v in o.data.vertices: v.co.x-=.012
if B.data.has_custom_normals:
    bpy.context.view_layer.objects.active=B; bpy.ops.object.mode_set(mode='OBJECT'); B.select_set(True); bpy.ops.mesh.customdata_custom_splitnormals_clear()
md=B.modifiers.new('d','DECIMATE'); md.ratio=.42
for o in O:
    if o!=B: q=o.modifiers.new('d','DECIMATE'); q.ratio=.35
# length back to 1, centred
xs=[v.co.x for v in B.data.vertices]; k=1/(max(xs)-min(xs)); cx=(max(xs)+min(xs))/2
for o in O:
    for v in o.data.vertices: v.co=((v.co.x-cx)*k,v.co.y*k,v.co.z*k)
# roof rails
dg=bpy.context.evaluated_depsgraph_get(); from mathutils import Vector; from mathutils.bvhtree import BVHTree
T=BVHTree.FromPolygons([v.co for v in B.data.vertices],[p.vertices[:] for p in B.data.polygons]); bm=bmesh.new()
top=lambda x,y:(T.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))[0] or Vector((0,0,.3))).z
for sg in(-1,1):
    y=sg*.128; R=[]; X=[.03-.0165*i for i in range(23)]
    for i,x in enumerate(X):
        e=min(i,len(X)-1-i); z=top(x,y)+(.013 if e>1 else .003+.005*e); R.append([bm.verts.new((x,y+a,z+b)) for a,b in((-.004,-.003),(-.003,.004),(.003,.004),(.004,-.003))])
    for a,b in zip(R,R[1:]):
        for j in range(4): bm.faces.new((a[j],a[(j+1)%4],b[(j+1)%4],b[j]))
    for x in(-.01,-.16,-.30):
        z=top(x,y); q=[bm.verts.new((x+a,y+b,z+c)) for c in(-.004,.012) for a,b in((-.008,-.003),(.008,-.003),(.008,.003),(-.008,.003))]
        for j in range(4): bm.faces.new((q[j],q[(j+1)%4],q[4+(j+1)%4],q[4+j]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); me=bpy.data.meshes.new('Trim_Rails'); bm.to_mesh(me); bm.free(); m=bpy.data.materials.new('Rails'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.03,.03,.034,1); b.inputs['Roughness'].default_value=.4; me.materials.append(m); r=bpy.data.objects.new('Trim_Rails',me); S.collection.objects.link(r); O.append(r)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in O]
bpy.ops.export_scene.gltf(filepath=D+'traffic_kombi_b.glb',use_selection=True,export_format='GLB',export_yup=True,export_apply=True,export_image_format='WEBP',export_image_quality=85)
