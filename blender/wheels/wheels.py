"""Road wheels for traffic / parked cars. One mesh + one material each (palette texture + AO in vertex colours).
Axle = Blender Y (outer face towards -Y => glTF +Z), radius 1, width 1 (scaled in game). blender -b -P wheels.py"""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','..','public','models','cars','wheels.glb'); PREV=sys.argv[-1] if sys.argv[-1].endswith('.png') else 'D:/Usti_tmp/wh/wheels.png'
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.device='CPU'
# palette: name,(srgb),metal,rough
PAL=[('tyre',(.055,.055,.06),0,.92),('wall',(.085,.085,.09),0,.78),('rim',(.70,.71,.73),.55,.34),('lip',(.80,.81,.83),.6,.25),('dark',(.035,.035,.04),.2,.8),('nut',(.42,.42,.44),.7,.4),('disc',(.30,.29,.29),.6,.5),('cap',(.18,.18,.2),.3,.45)]
IX={p[0]:i for i,p in enumerate(PAL)}; N=len(PAL)
def img(nm,f,cs):
    im=bpy.data.images.new(nm,N*4,4); px=[]
    for y in range(4):
        for i in range(N*4): px+=list(f(PAL[i//4]))+[1]
    im.colorspace_settings.name=cs; im.pixels=px; im.pack(); return im
IC=img('wheel_c',lambda p:p[1],'sRGB'); IM=img('wheel_mr',lambda p:(1,p[3],p[2]),'Non-Color')
M=bpy.data.materials.new('WheelM'); M.use_nodes=True; nt=M.node_tree; B=nt.nodes['Principled BSDF']
a=nt.nodes.new('ShaderNodeTexImage'); a.image=IC; a.interpolation='Closest'
vc=nt.nodes.new('ShaderNodeVertexColor'); vc.layer_name='Col'; mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1
nt.links.new(a.outputs[0],mx.inputs[6]); nt.links.new(vc.outputs[0],mx.inputs[7]); nt.links.new(mx.outputs[2],B.inputs['Base Color'])
b=nt.nodes.new('ShaderNodeTexImage'); b.image=IM; b.interpolation='Closest'; sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(b.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],B.inputs['Roughness']); nt.links.new(sp.outputs[2],B.inputs['Metallic'])
LO=False
class W:
    def __init__(s): s.pl=[]; s.bm=bmesh.new(); s.nt=s.bm.faces.layers.int.new('pl'); s.uv=s.bm.loops.layers.uv.new('UVMap')
    def col(s,f,c,sm=True):
        u=(IX[c]+.5)/N
        for l in f.loops: l[s.uv].uv=(u,.5)
        f.smooth=sm
    def lathe(s,prof,n=40,sm=True,wrap=None):
        """prof: [(r,y,colour of the strip that starts here)]; y<0 = outside"""
        if LO: n=max(14,int(n*.5))
        R=[]
        for r,y,_ in prof: R.append([s.bm.verts.new((r*math.cos(t),y,r*math.sin(t))) for t in[2*math.pi*i/n for i in range(n)]])
        for k in range(len(prof)-1):
            for i in range(n):
                j=(i+1)%n; f=s.bm.faces.new((R[k][i],R[k][j],R[k+1][j],R[k+1][i])); s.col(f,prof[k][2],sm)
    def disc(s,r,y,c,n=24):
        if LO: n=max(14,int(n*.5))
        s.col(s.bm.faces.new([s.bm.verts.new((r*math.cos(2*math.pi*i/n),y,r*math.sin(2*math.pi*i/n))) for i in range(n)]),c)
    def poly(s,pts,y0,y1,c,side=None,bev=.0):
        """extruded plate: pts (x,z) outline, front at y0 (outer), back y1; small chamfer on the front edge"""
        cx=sum(p[0] for p in pts)/len(pts); cz=sum(p[1] for p in pts)/len(pts)
        def sh(p,k): d=math.hypot(p[0]-cx,p[1]-cz) or 1; return (p[0]-(p[0]-cx)/d*k,p[1]-(p[1]-cz)/d*k)
        Yf=y0 if callable(y0) else (lambda x,z:y0); Yb=y1 if callable(y1) else (lambda x,z:y1)
        F=[s.bm.verts.new((sh(p,bev)[0],Yf(*p),sh(p,bev)[1])) for p in pts]; E=[s.bm.verts.new((p[0],Yf(*p)+bev*.8,p[1])) for p in pts]; K=[s.bm.verts.new((p[0],Yb(*p),p[1])) for p in pts]; n=len(pts)
        A=[s.bm.faces.new(F)]; A[0].normal_update(); s.col(A[0],c,False); nt=s.nt; s.np=getattr(s,'np',0)+1
        for i in range(n):
            j=(i+1)%n
            for q,cc in(((F[i],E[i],E[j],F[j]),c),((E[i],K[i],K[j],E[j]),side or c)): f=s.bm.faces.new(q); s.col(f,cc,False); f[nt]=s.np
        A[0][nt]=-s.np
    def tyre(s,ri=.68,sq=.0,n=40,treads=True):
        g='tyre'; w='wall'
        P=[(ri,-.40,w),(ri+.03,-.455,w),(ri+(1-ri)*.38,-.5,w),(ri+(1-ri)*.62,-.495,w),(.945-sq*.0,-.455,g),(.985,-.385,g),(1,-.29,g)]
        for y in(() if LO else(-.17,.0,.17)): P+=[(1,y-.035,'dark'),(.972,y-.025,'dark'),(.972,y+.025,'dark'),(1,y+.035,g)]
        P+=[(1,.29,g),(.985,.385,g),(.945,.455,w),(ri+(1-ri)*.4,.5,w),(ri,.42,w)]
        s.lathe(P,n)
    def barrel(s,ri=.68,depth=.3,lip='lip',n=40,disc=True):
        s.lathe([(ri+.012,-.435,lip),(ri-.012,-.455,lip),(ri-.04,-.435,lip),(ri-.055,-.38,'rim'),(ri-.075,-.3,'dark'),(ri-.10,depth,'dark')],n)
        s.disc(ri-.09,depth-.02,'dark',n)
        if disc: s.lathe([(.18,.02,'disc'),(.18,-.02,'disc'),(ri*.72,-.02,'disc'),(ri*.72,.03,'disc')],28)
    def nuts(s,n,r,y,c='nut',k=.032,h=.05,ph=0):
        if LO: return
        for i in range(n):
            t=2*math.pi*i/n+ph; x,z=r*math.cos(t),r*math.sin(t); s.poly([(x+k*math.cos(q*math.pi/3),z+k*math.sin(q*math.pi/3)) for q in range(6)],y-h,y,c,bev=.006)
    def hub(s,r,y,c='cap'): s.lathe([(r,y+.07,'rim'),(r,y+.01,'rim'),(r*.9,y-.008,c),(r*.45,y-.022,c),(.001,y-.024,c)],20)
    def spokes(s,n,prof,y,c='rim',split=0,back=.10,ph=0):
        """prof [(r,halfwidth)], y(r) = front face"""
        for i in range(n):
            for sg in((-1,1) if split else (0,)):
                t=2*math.pi*i/n+ph; L=[];Rr=[]
                for r,h in prof:
                    o=sg*split*(r/prof[-1][0])
                    L.append((r,o-h)); Rr.append((r,o+h))
                pts=[(r*math.cos(t)-q*math.sin(t),r*math.sin(t)+q*math.cos(t)) for r,q in L+Rr[::-1]]
                f=lambda x,z:y(math.hypot(x,z)); s.poly(pts,f,lambda x,z:f(x,z)+back,c,'cap' if False else c,bev=.014)
    def done(s,nm,x):
        nm+='_lo' if LO else ''
        bmesh.ops.remove_doubles(s.bm,verts=s.bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces); s.bm.normal_update()
        nt=s.bm.faces.layers.int.get('pl')
        if nt:
            bad={-f[nt] for f in s.bm.faces if f[nt]<0 and f.normal.y>0}; bmesh.ops.reverse_faces(s.bm,faces=[f for f in s.bm.faces if abs(f[nt]) in bad])
        me=bpy.data.meshes.new(nm); s.bm.to_mesh(me); s.bm.free(); o=bpy.data.objects.new(nm,me); S.collection.objects.link(o); me.materials.append(M)
        me.color_attributes.new('Col','BYTE_COLOR','CORNER'); me.attributes.active_color=me.color_attributes['Col']; o['px']=x; return o
O=[]
def cap(nm):   # plastic wheel cover: domed, 9 slots
    w=W(); w.tyre(.66,n=36); w.barrel(.66,n=36,disc=False); n=9
    y=lambda r:-.405-.05*(1-(r/.62)**2)
    ring=[(.62,'lip'),(.585,'rim')]
    w.lathe([(.645,-.36,'lip'),(.635,-.425,'lip'),(.60,-.432,'rim'),(.56,-.425,'rim')],36)
    for i in range(n):
        t0=2*math.pi*i/n; d=2*math.pi/n
        a=lambda r,q:(r*math.cos(t0+q*d),r*math.sin(t0+q*d)); w.poly([a(.30,.0),a(.565,.05),a(.565,.30),a(.565,.55),a(.30,.60)],lambda x,z:y(math.hypot(x,z)),-.33,'rim',bev=.012)
    w.lathe([(.33,-.36,'rim'),(.325,y(.32)-.006,'rim'),(.2,y(.2)-.01,'rim'),(.13,y(.13)-.012,'cap'),(.11,y(.1)-.02,'cap'),(.001,y(0)-.022,'cap')],27); w.nuts(5,.215,y(.21)-.004,k=.022,h=.012); return w.done(nm,len(O))
def al(nm,n,prof,split=0,dish=.05,ri=.70,ph=0,nn=5,hubr=.12,back=.1):
    w=W(); w.tyre(ri); w.barrel(ri); Y=lambda r:-.40+dish*(1-(r/ri))*1.6
    w.spokes(n,prof,Y,split=split,ph=ph,back=back); w.lathe([(.23,Y(.2)+.12,'rim'),(.225,Y(.2)-.004,'rim'),(hubr,Y(.1)-.008,'rim')],25); w.hub(hubr,Y(.1)-.008); w.nuts(nn,.175,Y(.17)-.004,'nut',.02,.012); return w.done(nm,len(O))
def truck(nm,rear):
    w=W(); w.tyre(.62); ri=.62; w.lathe([(ri+.012,-.43,'lip'),(ri-.02,-.45,'lip'),(ri-.045,-.40,'rim')]+([(ri-.07,.0,'rim'),(.50,.12,'rim')] if rear else [(ri-.07,-.30,'rim'),(.50,-.27,'rim')]),40)
    y0=.10 if rear else -.30
    n=10
    # dish with hand holes
    for i in range(n):
        d=2*math.pi/n; t=i*d; a=lambda r,q:(r*math.cos(t+q*d),r*math.sin(t+q*d)); w.poly([a(.33,.0),a(.56,.0),a(.56,.27),a(.56,.54),a(.33,.54)],y0,y0+.08,'rim',bev=.01); w.poly([a(.33,.54),a(.38,.54),a(.38,.77),a(.38,1),a(.33,1)],y0,y0+.08,'rim',bev=.004); w.poly([a(.52,.54),a(.56,.54),a(.56,.77),a(.56,1),a(.52,1)],y0,y0+.08,'rim',bev=.004)
    w.disc(.56,y0+.12,'dark',40)
    if rear: w.lathe([(.35,y0,'rim'),(.34,y0-.02,'rim'),(.24,y0-.03,'rim'),(.22,y0-.30,'cap'),(.17,y0-.36,'cap'),(.001,y0-.37,'cap')],30)
    else: w.lathe([(.35,y0,'rim'),(.33,y0-.05,'rim'),(.2,y0-.06,'rim'),(.18,y0-.17,'cap'),(.13,y0-.2,'cap'),(.001,y0-.205,'cap')],30)
    w.nuts(10,.28,y0-(.02 if rear else .05),'nut',.024,.045); return w.done(nm,len(O))
def off(nm):
    w=W(); ri=.56; g='tyre'; w.lathe([(ri,-.40,'wall'),(ri+.03,-.46,'wall'),(.76,-.5,'wall'),(.88,-.48,'wall'),(.93,-.42,g),(.945,-.2,g),(.945,.2,g),(.93,.42,'wall'),(.8,.5,'wall'),(ri,.42,'wall')],40)
    n=12 if LO else 20
    for i in range(n):
        for sd in(-1,1):
            t=2*math.pi*(i+(.25 if sd>0 else -.25))/n; d=.36*2*math.pi/n*1.0
            # tread block: box in (r,t,y)
            V=[]
            for r in(.93,1.0):
                k=.0 if r<1 else .012
                for(tt,yy) in((t-d+k,sd*.05),(t+d-k,sd*.05),(t+d-k,sd*.43),(t-d+k,sd*.43)): V.append(w.bm.verts.new((r*math.cos(tt),yy,r*math.sin(tt))))
            for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): w.col(w.bm.faces.new([V[z] for z in q]),g,False)
            V=[]   # shoulder lug
            for r,yy in((.90,.40),(.985,.42),(.955,.51),(.84,.515)):
                for tt in(t-d*.8,t+d*.8): V.append(w.bm.verts.new((r*math.cos(tt),sd*yy,r*math.sin(tt))))
            for q in((2,3,5,4),(4,5,7,6),(0,2,4,6),(1,3,5,7)): w.col(w.bm.faces.new([V[z] for z in q]),g,False)
    w.lathe([(ri+.012,-.43,'cap'),(ri-.02,-.45,'cap'),(ri-.045,-.40,'cap'),(ri-.06,-.24,'cap'),(ri-.075,-.22,'cap')],36); n=8; y0=-.25
    for i in range(n):
        d=2*math.pi/n; t=i*d; a=lambda r,q:(r*math.cos(t+q*d),r*math.sin(t+q*d)); w.poly([a(.27,0),a(.50,0),a(.50,.3),a(.50,.62),a(.27,.62)],y0,y0+.08,'cap',bev=.012)
    w.lathe([(.50,y0+.01,'cap'),(.44,y0+.0,'cap')],36); w.disc(.5,y0+.1,'dark',36); w.lathe([(.30,y0+.03,'cap'),(.29,y0-.03,'cap'),(.17,y0-.04,'cap'),(.155,y0-.17,'nut'),(.12,y0-.19,'nut'),(.001,y0-.19,'nut')],26); w.nuts(6,.23,y0-.03,'nut',.024,.03); return w.done(nm,len(O))
for LO in(False,True):
    O.append(cap('cap'))
    O.append(al('five',5,[(.15,.10),(.36,.085),(.60,.10),(.665,.15)]))
    O.append(al('split',5,[(.15,.045),(.40,.036),(.665,.045)],split=.115))
    O.append(al('multi',14,[(.15,.03),(.40,.022),(.665,.034)],dish=.08,ri=.72,back=.07))
    O.append(truck('truckF',0)); O.append(truck('truckR',1)); O.append(off('off'))
for o in O: o.scale=(1,.45,1); o.location=(o['px']%7*2.3,0,-(o['px']//7)*2.3)
bpy.context.view_layer.update()
W0=bpy.data.worlds.new('w'); S.world=W0; W0.light_settings.distance=.55
S.render.bake.target='VERTEX_COLORS'
for o in O:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; S.cycles.samples=48; bpy.ops.object.bake(type='AO')
    ca=o.data.color_attributes['Col']
    for d in ca.data: v=min(1,.12+d.color[0]*1.12); d.color=(v,v,v,1)
    print('TRIS',o.name,sum(len(p.vertices)-2 for p in o.data.polygons))
# preview
W0.use_nodes=True; W0.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.68,1); W0.node_tree.nodes['Background'].inputs[1].default_value=.8
L=bpy.data.lights.new('s','SUN'); L.energy=3; lo=bpy.data.objects.new('s',L); lo.rotation_euler=(math.radians(50),0,math.radians(25)); S.collection.objects.link(lo)
C=bpy.data.cameras.new('c'); C.type='ORTHO'; C.ortho_scale=16.4; c=bpy.data.objects.new('c',C); S.collection.objects.link(c); v=Vector((-.35,-1,.12)).normalized(); c.location=Vector((6.9,0,-1.15))+v*14; c.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); S.camera=c
S.render.resolution_x=1400; S.render.resolution_y=440; S.cycles.samples=32; S.render.filepath=PREV; S.view_settings.view_transform='Standard'; bpy.ops.render.render(write_still=True)
for o in O: o.scale=(1,1,1); o.location=(0,0,0)
bpy.ops.object.select_all(action='DESELECT')
for o in O: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT,use_selection=True,export_format='GLB',export_yup=True,export_vertex_color='MATERIAL',export_normals=True); print('SIZE',os.path.getsize(OUT))
