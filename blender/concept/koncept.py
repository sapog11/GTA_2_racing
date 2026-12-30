"""Koncept, clean body: dents removed (normal filtering that keeps the creases), left half mirrored, no textures.
blender -b -P koncept.py -> public/models/cars/ai/koncept_b.glb"""
import bpy,bmesh,numpy as np,math
from mathutils import Vector
D='D:/Usti_web/public/models/cars/ai/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=D+'koncept.glb'); S=bpy.context.scene; bpy.context.view_layer.update()
OB=[o for o in S.objects if o.type=='MESH' and not o.name.startswith('Wheel')]
for o in OB:
    M=o.matrix_world.copy(); o.parent=None; o.data.transform(M); o.matrix_world.identity()
    o.data.normals_split_custom_set([(0,0,0)]*len(o.data.loops)) if o.data.has_custom_normals else None
P=[];F=[];own=[];key={};nm0=[o.name for o in OB]
for k,o in enumerate(OB):
    idx=[]
    for v in o.data.vertices:
        q=tuple(round(c*4000) for c in v.co)
        if q not in key: key[q]=len(P); P.append(tuple(v.co))
        idx.append(key[q])
    o['ix']=idx
    for p in o.data.polygons:
        t=[idx[i] for i in p.vertices]
        if len(set(t))==3: F.append(t); own.append(k)
own0=own; own=[nm0.index({'Trim_IntakeF':'Body_BumperF','Lamp_Front':'Body_BumperF','Trim_Cowl':'Body','Trim_EngineCover':'Body','Lamp_Rear':'Body_Trunk'}.get(nm0[k],nm0[k])) for k in own0]
P=np.array(P); F=np.array(F); P0=P.copy(); nm=[o.name for o in OB]
print('V',len(P),'F',len(F))
# faces sharing a vertex
vf=[[] for _ in P]
for i,t in enumerate(F):
    for a in t: vf[a].append(i)
I=[];J=[]
for i,t in enumerate(F):
    for j in set(vf[t[0]]+vf[t[1]]+vf[t[2]]):
        if j!=i: I.append(i);J.append(j)
I=np.array(I);J=np.array(J)
def fn(P):
    a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]]; n=np.cross(b-a,c-a); A=np.linalg.norm(n,axis=1)+1e-12; return n/A[:,None],A/2,(a+b+c)/3
grille=np.array([nm[k] in('Trim_IntakeF','Trim_EngineCover') for k in own0])
for rnd,(sg,ni,vi) in enumerate(((.55,12,12),(.42,14,14),(.32,14,14))):
    n,A,C=fn(P); sc=np.mean(np.linalg.norm(C[I]-C[J],axis=1)); N=n.copy()
    for _ in range(ni):
        w=A[J]*np.exp(-((N[I]-N[J])**2).sum(1)/(2*sg*sg))*np.exp(-((C[I]-C[J])**2).sum(1)/(2*(sc*2)**2)); w[grille[I]]*=.15
        M=n*A[:,None]*.05; np.add.at(M,I,N[J]*w[:,None]); M+=N*A[:,None]; N=M/(np.linalg.norm(M,axis=1)[:,None]+1e-12)
    for _ in range(vi):
        C=(P[F[:,0]]+P[F[:,1]]+P[F[:,2]])/3; d=np.zeros_like(P); c=np.zeros(len(P))
        for k in range(3):
            v=F[:,k]; e=((C-P[v])*N).sum(1)[:,None]*N; np.add.at(d,v,e); np.add.at(c,v,1)
        P=P+d/np.maximum(c,1)[:,None]
    mv=P-P0; l=np.linalg.norm(mv,axis=1); lim=.011; P=P0+mv*np.minimum(1,lim/np.maximum(l,1e-9))[:,None]
print('moved mean %.4f max %.4f'%(np.linalg.norm(P-P0,axis=1).mean(),np.linalg.norm(P-P0,axis=1).max()))
def mat(n,c,me,r,em=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=me; b.inputs['Roughness'].default_value=r
    if em: b.inputs['Emission Color'].default_value=(*em[0],1); b.inputs['Emission Strength'].default_value=em[1]
    return m
MT={'Body':mat('Paint',(.045,.052,.066),.2,.3),'Glass':mat('Glass',(.012,.014,.018),.1,.06),'Trim':mat('Trim',(.018,.019,.022),.2,.45),'Lamp_Front':mat('Lamp_F',(.9,.95,1),0,.2,((.8,.92,1),1.2)),'Lamp_Rear':mat('Lamp_R',(.7,.02,.02),0,.2,((1,.03,.02),1.0))}
WE=[o for o in S.objects if o.type=='MESH' and o.name.startswith('Wheel')]
out=[]
OB.sort(key=lambda o:o.name not in('Body_DoorFR','Body_MirrorR','Glass_SideR'))
for o in OB:
    n=o.name; ix=o['ix']; f=[ (a,own_) for a,own_ in zip(F,own) if nm[own_]==n]
    me=bpy.data.meshes.new(n); us=sorted({int(i) for a,_ in f for i in a}); mp={i:k for k,i in enumerate(us)}
    me.from_pydata([tuple(P[i]) for i in us],[],[tuple(mp[int(i)] for i in a) for a,_ in f]); me.update()
    if not f and n not in('Body_DoorFR','Body_MirrorR','Glass_SideR'): bpy.data.objects.remove(o); continue
    if n in('Body_DoorFR','Body_MirrorR','Glass_SideR'): old=o.data; bpy.data.objects.remove(o); continue
    bm=bmesh.new(); bm.from_mesh(me)
    lr=n in('Body_DoorFL','Body_MirrorL','Glass_SideL')
    if not lr:
        g=bm.verts[:]+bm.edges[:]+bm.faces[:]; bmesh.ops.bisect_plane(bm,geom=g,plane_co=(0,0,0),plane_no=(0,1,0),clear_inner=True)
        for v in bm.verts:
            if abs(v.co.y)<.0012: v.co.y=0
        d=bmesh.ops.duplicate(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:])['geom']; fs=[q for q in d if isinstance(q,bmesh.types.BMFace)]
        for q in d:
            if isinstance(q,bmesh.types.BMVert): q.co.y*=-1
        bmesh.ops.reverse_faces(bm,faces=fs); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0006)
    for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(32))
    for q in bm.faces: q.smooth=True; q.material_index=0
    m=MT.get(n) or MT[n.split('_')[0]]; bm.to_mesh(me); me.materials.append(m); o.data=me; o.name=n; out.append(o)
    if lr:
        b2=bm.copy()
        for v in b2.verts: v.co.y*=-1
        bmesh.ops.reverse_faces(b2,faces=b2.faces[:]); m2=bpy.data.meshes.new(n+'2'); b2.to_mesh(m2); m2.materials.append(m); q=bpy.data.objects.new({'Body_DoorFL':'Body_DoorFR','Body_MirrorL':'Body_MirrorR','Glass_SideL':'Glass_SideR'}[n],m2); S.collection.objects.link(q); out.append(q)
    bm.free()
for o in out:
    if 'ix' in o: del o['ix']
for o in WE:
    for i in range(len(o.data.materials)): o.data.materials[i]=MT['Trim']

# ---- clean details -------------------------------------------------------
from mathutils.bvhtree import BVHTree
MT['Dark']=mat('Trim',(.018,.019,.022),.2,.45); MT['Chrome']=mat('Chrome',(.55,.56,.58),.95,.22)
def sym(h): return h+[(-a,b) for a,b in reversed(h) if abs(a)>1e-6]
def inside(p,Q):
    c=False
    for (x1,y1),(x2,y2) in zip(Q,Q[1:]+Q[:1]):
        if (y1>p[1])!=(y2>p[1]) and p[0]<(x2-x1)*(p[1]-y1)/(y2-y1)+x1: c=not c
    return c
mir=lambda Q:[(-a,b) for a,b in Q]
SI=[(.168,.106),(.180,.1165),(.1965,.1165),(.2005,.107),(.2005,.046),(.170,.068)]
VR=[(.094,.1815),(.180,.1815),(.186,.176),(.186,.1575),(.088,.1575)]
RG=[('Trim_IntakeF','x+',[sym([(0,.0795),(.097,.0775),(.143,.0415),(0,.0455)]),SI,mir(SI)],lambda c:c.x>.36),
    ('Trim_RearDiff','x-',[sym([(0,.1035),(.088,.0995),(.122,.086),(.156,.058),(.156,.0),(0,.0)]),VR,mir(VR)],lambda c:c.x<-.40),
    ('Trim_EngineCover','z',[sym([(0,-.150),(.108,-.150),(.128,-.24),(.131,-.336),(0,-.344)])],lambda c:c.z>.19 and c.x<-.12)]
BY={o.name:o for o in out}
for name,ax,PL,cond in RG:
    vv=[];ff=[]
    pj=(lambda c:(c.y,c.z)) if ax!='z' else (lambda c:(c.y,c.x))
    for o in list(BY.values()):
        if not o.name.startswith('Body') or 'Door' in o.name or 'Mirror' in o.name: continue
        bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); hit=False
        for Q in PL:
            for a,b in zip(Q,Q[1:]+Q[:1]):
                d=(b[0]-a[0],b[1]-a[1]); lo=[min(q[k] for q in Q)-.004 for k in(0,1)]; hi=[max(q[k] for q in Q)+.004 for k in(0,1)]
                fs=[f for f in bm.faces if cond(f.calc_center_median()) and all(lo[k]-.02<pj(f.calc_center_median())[k]<hi[k]+.02 for k in(0,1))]
                if not fs: continue
                L_=math.hypot(*d); no=Vector((0,d[1]/L_,-d[0]/L_)) if ax!='z' else Vector((-d[0]/L_,d[1]/L_,0)); co=Vector((0,a[0],a[1])) if ax!='z' else Vector((a[1],a[0],0))
                g=set(fs); 
                for f in fs: g|=set(f.edges)|set(f.verts)
                bmesh.ops.bisect_plane(bm,geom=list(g),dist=1e-5,plane_co=co,plane_no=no)
        sel=[f for f in bm.faces if cond(f.calc_center_median()) and any(inside(pj(f.calc_center_median()),Q) for Q in PL)]
        for f in sel:
            k=len(vv); vv+=[tuple(v.co) for v in f.verts]; ff.append(tuple(range(k,k+len(f.verts))))
        if sel:
            bmesh.ops.delete(bm,geom=sel,context='FACES'); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.to_mesh(o.data)
        bm.free()
    me=bpy.data.meshes.new(name); me.from_pydata(vv,[],ff); bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.triangulate(bm,faces=bm.faces[:])
    for f in bm.faces: f.smooth=True
    for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(32))
    bm.to_mesh(me); bm.free(); me.materials.append(MT['Dark']); o=bpy.data.objects.new(name,me); S.collection.objects.link(o); out.append(o); print('REG',name,len(ff))
V_=[];F_=[]
for o in out: k=len(V_); V_+=[v.co.copy() for v in o.data.vertices]; F_+=[[k+i for i in p.vertices] for p in o.data.polygons]
T=BVHTree.FromPolygons(V_,F_)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import conlib; from conlib import R,smooth
conlib.T=T; conlib.out=out
lf=R(); lr=R(); g=R(); ch=R()
for k in(1,-1):
    lf.strip('x+',smooth([(k*a,b) for a,b in[(.100,.1225),(.125,.1265),(.165,.1315),(.190,.1395),(.198,.146)]]),.0062,.0004,box=.0016,taper=True)
    lf.strip('x+',smooth([(k*a,b) for a,b in[(.1945,.137),(.1985,.124),(.2025,.108)]]),.0034,.0004,box=.0012,taper=True)
rear=[(.2045,.128),(.2005,.150),(.195,.172),(.186,.1865),(.165,.1905),(.12,.1925),(0,.1932)]
lr.strip('x-',smooth(rear+[(-a,b) for a,b in rear[-2::-1]]),.0066,.0004,box=.0022,taper=False)
for k in(1,-1):
    for z in(.1755,.1695,.1635): lr.strip('x-',[(k*.112,z),(k*.178,z)],.0022,.0006,box=.0010,maxd=.004)
# panel gaps
for ax in('y+','y-'):
    for P_ in([(.158,.150),(.166,.120),(.160,.070),(.140,.058)],[(.140,.058),(-.060,.060)],[(-.060,.060),(-.083,.100),(-.078,.150),(-.070,.180)]): g.strip(ax,smooth(P_,2),.0019,.0005,maxd=.006)
hd=[(.232,.140),(.300,.150),(.360,.150),(.396,.118),(.408,.060),(.411,0)]
g.strip('z',smooth(hd+[(a,-b) for a,b in hd[-2::-1]]),.0019,.0005,maxd=.006)
g.strip('x-',[(-.150,.1235),(.150,.1235)],.0018,.0005); 
for k in(1,-1): ch.tube((-.455,k*.021,.0745),.0125,.028)
lf.done('Lamp_Front',MT['Lamp_Front']); lr.done('Lamp_Rear',MT['Lamp_Rear']); g.done('Trim_Gap',MT['Dark']); ch.done('Trim_Exhaust',MT['Chrome'])
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in out+WE]
print('NODES',sorted(o.name for o in out))
bpy.ops.export_scene.gltf(filepath=D+'koncept_b.glb',use_selection=True,export_format='GLB',export_yup=True,export_apply=False)
