"""Real lamp glass laid over the painted blobs: public/models/cars/ai/lamps.glb, one node per car (L_supka ...).
blender -b -P lamps.py"""
import bpy,bmesh,math,os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D='D:/Usti_web/public/models/cars/ai/'
# ax, atlas cell, |y| inner, |y| outer, z bottom, z top, bulge
L={'supka':[('x-',0,.082,.186,.142,.197,.004)],'golfik':[('x-',1,.100,.192,.170,.224,.004),('x+',4,.092,.180,.140,.185,.005)],'civka':[('x-',2,.072,.200,.163,.206,.003),('x+',7,.088,.206,.138,.171,.004),('x-',2,-.071,.071,.192,.2055,.002,(.02,.36))],
'bavorak':[('x-',3,.095,.188,.153,.193,.003)],'felda':[('x-',3,.125,.197,.187,.256,.003),('x+',5,.098,.198,.166,.207,.003)],'imprezka':[('x+',6,.095,.187,.128,.184,.005)]}
def car(id):
    bpy.ops.import_scene.gltf(filepath=D+id+'.glb'); bpy.context.view_layer.update(); V=[];F=[]
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH' and not o.name.startswith(('Wheel','L_')) and 'Mirror' not in o.name and not(o.parent and o.parent.name.startswith('Wheel')): k=len(V); V+=[o.matrix_world@v.co for v in o.data.vertices]; F+=[[k+i for i in p.vertices] for p in o.data.polygons]
    for o in list(bpy.context.scene.objects):
        if not o.name.startswith('L_'): bpy.data.objects.remove(o)
    return BVHTree.FromPolygons(V,F)
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
M=bpy.data.materials.new('CarLamps'); M.use_nodes=True; nt=M.node_tree; B=nt.nodes['Principled BSDF']; a=nt.nodes.new('ShaderNodeTexImage'); a.image=bpy.data.images.load('D:/Usti_tmp/arm/lamps.png'); e=nt.nodes.new('ShaderNodeTexImage'); e.image=bpy.data.images.load('D:/Usti_tmp/arm/lamps_e.png')
nt.links.new(a.outputs[0],B.inputs['Base Color']); r=nt.nodes.new('ShaderNodeMath'); r.operation='ROUND'; nt.links.new(a.outputs[1],r.inputs[0]); nt.links.new(r.outputs[0],B.inputs['Alpha']); nt.links.new(e.outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=.6; B.inputs['Roughness'].default_value=.10; B.inputs['Metallic'].default_value=.05
objs=[]
for id,Q in L.items():
    T=car(id); bm=bmesh.new(); uv=bm.loops.layers.uv.new('UVMap'); NU,NV=16,8
    for ax,cell,y0,y1,z0,z1,bul,*ur in Q:
        u0,u1=ur[0] if ur else (.004,.996)
        s=1 if ax=='x+' else -1
        for sg in((1,) if ur else (-1,1)):
            # rows of points spaced evenly along the body surface, so the picture is not stretched where the lamp turns the corner
            H=[];Y=[]
            for j in range(NV+1):
                z=z0+(z1-z0)*j/NV; N=90; X=[]; 
                for i in range(N+1):
                    y=sg*(y0+(y1-y0)*i/N); h=T.ray_cast(Vector((s,y,z)),Vector((-s,0,0))); q=None if h[0] is None else 1-h[3]
                    if q is not None and X and q<X[-1]-.02: q=None
                    if q is None: 
                        if X: break
                        q=.45
                    X.append(q)
                S_=[0]
                for a_,b_ in zip(X,X[1:]): S_.append(S_[-1]+math.hypot(b_-a_,(y1-y0)/N))
                r=[];yy=[];k=0
                for i in range(NU+1):
                    t=S_[-1]*i/NU
                    while k<len(S_)-2 and S_[k+1]<t: k+=1
                    f=(t-S_[k])/max(1e-9,S_[k+1]-S_[k]) if len(S_)>1 else 0; f=min(1,max(0,f)); r.append(X[k]+(X[min(k+1,len(X)-1)]-X[k])*f); yy.append(y0+(y1-y0)*(k+f)/N)
                H.append(r);Y.append(yy)
            RAW=[q[:] for q in H]
            for _ in range(4):
                for A_ in(H,Y):
                    K=[q[:] for q in A_]
                    for j in range(NV+1):
                        for i in range(NU+1):
                            n=[]
                            if 0<i<NU: n.append((A_[j][i-1]+A_[j][i+1])/2)
                            if 0<j<NV: n.append((A_[j-1][i]+A_[j+1][i])/2)
                            if n: K[j][i]=.5*A_[j][i]+.5*sum(n)/len(n)
                    for j in range(NV+1): A_[j][:]=K[j]
            def pos(i,j):
                a=max(i-1,0);b=min(i+1,NU); dx=H[j][b]-H[j][a]; dy=Y[j][b]-Y[j][a]; l=math.hypot(dx,dy) or 1; nx,ny=dy/l,-dx/l; o=.0035+bul*math.sin(math.pi*i/NU)**.6*math.sin(math.pi*j/NV)**.6
                return (s*(H[j][i]+nx*o),sg*(Y[j][i]+ny*o),z0+(z1-z0)*j/NV)
            vs=[[bm.verts.new(pos(i,j)) for i in range(NU+1)] for j in range(NV+1)]
            cu,cv=cell%2*.5,1-(cell//2+1)*.25
            for j in range(NV):
                for i in range(NU):
                    I=[(j,i),(j,i+1),(j+1,i+1),(j+1,i)]
                    if s*sg<0: I=I[::-1]
                    f=bm.faces.new([vs[a][b] for a,b in I]); f.smooth=True
                    for l,(a,b) in zip(f.loops,I): l[uv].uv=(cu+(u0+(u1-u0)*b/NU)*.5,cv+(.008+.984*a/NV)*.25)
    me=bpy.data.meshes.new('L_'+id); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('L_'+id,me); me.materials.append(M); S.collection.objects.link(o); objs.append(o)
    n=sum((p.normal.x>0)==(p.center.x>0) for p in me.polygons)/len(me.polygons); print('LAMP',id,len(me.polygons)*2,'outward %.2f'%n)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in objs]
bpy.ops.export_scene.gltf(filepath=D+'lamps.glb',use_selection=True,export_format='GLB',export_yup=True,export_image_format='WEBP',export_image_quality=88)
