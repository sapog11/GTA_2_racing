"""Koncept 2: own rear (pixel lamps in a dark glass band, ducktail, deep diffuser, four pipes), cleaner nose and lime line.
blender -b -P koncept2.py -> public/models/cars/ai/koncept2_b.glb"""
import bpy,bmesh,math,sys,os
from mathutils import Vector
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import conlib; from conlib import R,smooth
D='D:/Usti_web/public/models/cars/ai/'
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=D+'koncept2.glb'); S=bpy.context.scene; bpy.context.view_layer.update()
O={o.name:o for o in S.objects}
def mat(n,c,me,r,em=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=me; b.inputs['Roughness'].default_value=r
    if em: b.inputs['Emission Color'].default_value=(*em[0],1); b.inputs['Emission Strength'].default_value=em[1]
    return m
DK=mat('Trim',(.018,.019,.022),.2,.4); GB=mat('BandGlass',(.010,.010,.013),.1,.12); CB=mat('Carbon',(.03,.032,.036),.2,.32); CH=mat('Chrome',(.55,.56,.58),.95,.22); LF=mat('Lamp_F',(.9,.95,1),0,.2,((.8,.92,1),1.2)); LR=mat('Lamp_R',(.7,.02,.02),0,.2,((1,.03,.02),1.0)); LM=mat('Lime',(.55,.85,.05),0,.35,((.55,.9,.04),.55))
for n in('Trim_Wing','Lamp_Accent','Lamp_RearLED','Lamp_RearLED2','Chrome_Exhaust','Dark_ExhaustHole'):
    if n in O: bpy.data.objects.remove(O.pop(n))
for a,b in(('Lamp_LED','Lamp_FrontLED'),('Lamp_Proj','Lamp_FrontProj'),('Lamp_Front','Trim_LampHouse'),('Lamp_Rear','Trim_RearHouse')): O[a].name=b
for q in('Lamp_Front','Lamp_Rear'): O[q].data.materials[0]=DK
body=[o for o in S.objects if o.type=='MESH' and not o.name.startswith(('Wheel','Caliper','Int_','Lamp','Glass_Mirror','Body_Mirror','Trim_Mirror','Trim_Wipers'))]
out=[]; conlib.T=conlib.tree(body); conlib.out=out
# --- rear: glass band across the tail
b=R(); b.strip('x-',[(-.166,.1255),(.166,.1255)],.034,.0008,box=.0016,maxd=.02); b.done('Trim_RearBand',GB); conlib.T=conlib.tree(body+out)
l=R()
for k in(1,-1):
    for r,z in enumerate((.1345,.1255,.1165)):
        for c in range(5):
            y=.160-c*.0135-(r*.0)
            if c==4 and r!=1: continue
            l.strip('x-',[(k*(y-.0048),z),(k*(y+.0048),z)],.0062,.0006,box=.0016,sm=0)
l.strip('x-',[(-.094,.1255),(.094,.1255)],.0028,.0006,box=.0014); l.done('Lamp_Rear',LR)
# --- ducktail grown out of the deck
z0=[]
def up(x,y):
    r=conlib.T.ray_cast(Vector((x,y,1)),Vector((0,0,-1)))[0]; return r.z if r else None
import itertools
RG=[];N=28;W=.160; bm=bmesh.new()
for i in range(N+1):
    y=-W+2*W*i/N; e=abs(y)/W; f=1-e**5; xa=-.335; xb=-.402+.016*e*e
    za=up(xa,y) or .17; zb=up(xb+.006,y) or za; zm=up((xa+xb)/2,y) or za; h=.026*f+.002
    P=[(xa,za-.002),(xa-.012,(up(xa-.012,y) or za)+.001+.001*f),((xa+xb)/2,zm+.007*f+.001),(xb+.004,zb+h*.86),(xb-.004,zb+h),(xb-.006,zb+h-.004),(xb+.004,zb+h*.35),(xb+.006,zb-.006)]
    RG.append([bm.verts.new((p[0],y,p[1])) for p in P])
for a,c in zip(RG,RG[1:]):
    for k in range(len(a)-1): bm.faces.new((a[k],c[k],c[k+1],a[k+1]))
for r in(RG[0],RG[-1]): bm.faces.new(r)
for f in bm.faces: f.smooth=True
bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
for e in bm.edges: e.smooth=not(len(e.link_faces)==2 and e.calc_face_angle(0)>math.radians(38))
me=bpy.data.meshes.new('Body_Ducktail'); bm.to_mesh(me); bm.free(); me.materials.append(O['Body_Deck'].data.materials[0]); o=bpy.data.objects.new('Body_Ducktail',me); S.collection.objects.link(o)
# --- diffuser fins, pipes
bm=bmesh.new()
for y in(-.128,-.050,-.017,.017,.050,.128):
    P=[(-.375,.026),(-.425,.026),(-.432,.034),(-.420,.058),(-.375,.060)]; a=[bm.verts.new((x,y-.0014,z)) for x,z in P]; c=[bm.verts.new((x,y+.0014,z)) for x,z in P]; bm.faces.new(a); bm.faces.new(c[::-1])
    for i in range(5): j=(i+1)%5; bm.faces.new((a[i],c[i],c[j],a[j]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); me=bpy.data.meshes.new('Trim_Fins'); bm.to_mesh(me); bm.free(); me.materials.append(CB); o=bpy.data.objects.new('Trim_Fins',me); S.collection.objects.link(o)
c=R()
for k in(1,-1):
    for y in(.076,.102): c.tube((-.396,k*y,.0445),.0118,.030)
c.done('Chrome_Pipes',CH)
# --- lime line: one clean stroke per side
a=R(); a.strip('x-',[(-.150,.0635),(.150,.0635)],.0026,.0006,box=.0010)
for ax in('y+','y-'): a.strip(ax,smooth([(-.180,.040),(-.165,.034),(.150,.034)],2),.0030,.0006,box=.0010)
a.strip('x+',smooth([(-.160,.0275),(-.10,.0265),(.10,.0265),(.160,.0275)],2),.0028,.0008,box=.0012); a.done('Glow_Accent',LM)
# --- nose: light blade under the LED line
f=R()
for k in(1,-1): f.strip('x+',smooth([(k*.080,.1035),(k*.125,.1045),(k*.166,.1035),(k*.1755,.098),(k*.178,.086)],3),.0048,.0006,box=.0014,taper=True)
f.done('Lamp_FrontBlade',LF)
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in S.objects if o.type=='MESH' or o.type=='EMPTY']
print('OK',len(out)); bpy.ops.export_scene.gltf(filepath=D+'koncept2_b.glb',use_selection=True,export_format='GLB',export_yup=True)
