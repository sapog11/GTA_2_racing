# Stavebnice pro dominanty Ústí: tvary, materiály, vypečení do jedné textury. 1 jednotka = 1 px hry; x podél osy, y napříč, z nahoru.
import bpy, math, os, numpy as np
from mathutils import Matrix, Vector
V=[];F=[];FM=[];MATS=[];X=[Matrix.Identity(4)]
def mi(m):
    if m not in MATS: MATS.append(m)
    return MATS.index(m)
def poly(pts,faces,m):
    b=len(V)
    for p in pts: V.append(tuple(X[-1]@Vector(p)))
    for f in faces: F.append([b+i for i in f]);FM.append(mi(m))
class at:
    def __init__(s,*ms): s.m=ms
    def __enter__(s):
        q=X[-1].copy()
        for m in s.m:q=q@m
        X.append(q)
    def __exit__(s,*a): X.pop()
T=lambda x,y=0,z=0:Matrix.Translation((x,y,z))
R=lambda d,ax='Z':Matrix.Rotation(math.radians(d),4,ax)
def loft(rings,m,cap=True,bot=False):
    n=len(rings[0]);P=[p for r in rings for p in r];f=[]
    for k in range(len(rings)-1):
        for i in range(n): j=(i+1)%n;f.append([k*n+i,k*n+j,k*n+n+j,k*n+n+i])
    if cap:f.append([(len(rings)-1)*n+i for i in range(n)])
    if bot:f.append(list(range(n))[::-1])
    poly(P,f,m)
def rect(x0,x1,y0,y1,z): return [(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]
def box(x0,x1,y0,y1,z0,z1,m,top=None,bot=False):
    loft([rect(x0,x1,y0,y1,z0),rect(x0,x1,y0,y1,z1)],m,top is None,bot or z0>1)
    if top:poly(rect(x0,x1,y0,y1,z1),[[0,1,2,3]],top)
def ring(n,r,z,cx=0,cy=0,ph=0,sx=1,sy=1): return [(cx+math.cos(ph+i*2*math.pi/n)*r*sx,cy+math.sin(ph+i*2*math.pi/n)*r*sy,z) for i in range(n)]
def lathe(prof,m,n=12,cx=0,cy=0,ph=None,sx=1,sy=1): loft([ring(n,max(r,.05),z,cx,cy,math.pi/n if ph is None else ph,sx,sy) for r,z in prof],m)
def gable(x0,x1,y0,y1,z0,z1,roof,wall,ov=3,t=2.4):
    """sedlová střecha, hřeben podél x"""
    c=(y0+y1)/2;s=(z1-z0)/((y1-y0)/2);
    for xx,fl in((x0,1),(x1,0)):poly([(xx,y0,z0),(xx,y1,z0),(xx,c,z1)],[[0,2,1] if not fl else [0,1,2]][::1] if 0 else ([[1,0,2]] if fl else [[0,1,2]]),wall)
    a,b=x0-ov,x1+ov
    for sg,yy in((-1,y0),(1,y1)):
        e=yy+sg*ov;ze=z0-ov*s;P=[(a,e,ze),(b,e,ze),(b,c,z1),(a,c,z1)];Q=[(p[0],p[1],p[2]+t*1.5) for p in P]
        pts=P+Q;fs=[[0,1,2,3],[7,6,5,4],[0,4,5,1],[1,5,6,2],[3,7,4,0]]
        if sg>0:fs=[f[::-1] for f in fs]
        fs=[f[::-1] for f in fs[:2]]+fs[2:] if sg<0 and 0 else fs
        poly(pts,fs,roof)
def arch(w,h,kind='g',n=7):
    """obrys okna: g lomený, r kulatý, s rovný; x napříč, y nahoru, od parapetu"""
    a=w/2
    if kind=='s':return [(-a,0),(a,0),(a,h),(-a,h)]
    P=[(-a,0),(a,0)]
    if kind=='r':
        for i in range(n+1):t=math.pi*i/n;P.append((a*math.cos(t),h-a+a*math.sin(t)))
    else:
        rr=w*1.0;y0=h-w*.866
        for i in range(n//2+1):t=math.radians(60)*i/(n//2);P.append((a-rr+rr*math.cos(t),y0+rr*math.sin(t)))
        for i in range(n//2,-1,-1):t=math.radians(60)*i/(n//2);P.append((-a+rr-rr*math.cos(t),y0+rr*math.sin(t)))
    return P
def win(x,y,ang,z,w,h,kind='g',fr='stone',fw=2.6,d=2.6,mull=2,cross=2,glass='glass',rose=True,sill=True):
    """okno na stěně: bod na stěně, směr ven (stupně)"""
    with at(T(x,y,z),R(ang-90)):      # místní -> x vlevo podél, y ven, z nahoru
        P=arch(w,h,kind);O=[]
        cx=0;cy=h*.45
        n=len(P)
        for i,(a,b) in enumerate(P):
            a0,b0=P[i-1];a1,b1=P[(i+1)%n];d0=Vector((a-a0,b-b0));d1=Vector((a1-a,b1-b))
            d0=d0.normalized() if d0.length>1e-4 else Vector((1,0));d1=d1.normalized() if d1.length>1e-4 else d0
            n0=Vector((d0.y,-d0.x));n1=Vector((d1.y,-d1.x));nn=(n0+n1);nn=nn/max(.5,nn.dot(n0)) if nn.length>1e-3 else n0
            O.append((a+nn.x*fw,b+nn.y*fw))
        poly([(-a,.35,b) for a,b in P],[list(range(n))],glass) if 1 else 0
        p=[(-a,.2,b) for a,b in O]+[(-a,d,b) for a,b in O]+[(-a,d,b) for a,b in P]+[(-a,.2,b) for a,b in P];f=[]
        for i in range(n):
            j=(i+1)%n
            for k in range(3):f.append([k*n+i,k*n+j,k*n+n+j,k*n+n+i])
        poly(p,f,fr)
        for i in range(1,mull):
            u=-w/2+w*i/mull;top=h-(w*.55 if kind!='s' else 0);box(u-.45,u+.45,.2,1.3,0,top,fr)
        for i in range(1,cross+1):
            q=(h-w*.6)*i/(cross+1);box(-w/2,w/2,.2,1.0,q-.35,q+.35,fr)
        if rose and kind=='g' and w>9:
            r=w*.24;zz=h-w*.62
            q=[(math.cos(i*math.pi/5)*r,.2,zz+math.sin(i*math.pi/5)*r) for i in range(10)];q2=[(a*.72,.2,zz+(c-zz)*.72) for a,b,c in q]
            pp=[(a,1.4,c) for a,b,c in q]+[(a,1.4,c) for a,b,c in q2]+q+q2;ff=[]
            for i in range(10):j=(i+1)%10;ff+=[[i,10+i,10+j,j],[i,j,20+j,20+i],[10+j,10+i,30+i,30+j]]
            poly(pp,ff,fr)
        if sill:box(-w/2-fw-1,w/2+fw+1,.2,d+1.6,-fw-1.4,-fw+.6,fr)
def butt(x,y,ang,w,d,h,m='stone',cap='dstone'):
    """odstupněný opěrák"""
    with at(T(x,y),R(ang-90)):
        a=w/2
        for z0,z1,dd in((0,h*.42,d),(h*.42,h*.8,d*.68),(h*.8,h,d*.4)):
            box(-a,a,-1,dd,z0,z1-3,m);poly([(-a-.6,-1,z1-3),(a+.6,-1,z1-3),(a+.6,dd+.8,z1-3),(-a-.6,dd+.8,z1-3),(-a-.6,-1,z1+3),(a+.6,-1,z1+3)],[[3,2,5,4],[2,1,5],[0,3,4],[0,1,2,3]],cap)
def band(x0,x1,y0,y1,z,h,o,m):
    box(x0-o,x1+o,y0-o,y1+o,z,z+h,m)
# ---- materiály: (barva, vzor, měřítko, rozptyl)
MT={'plaster':((.70,.57,.34),'plaster'),'stone':((.42,.38,.31),'block'),'dstone':((.13,.12,.11),'block'),'brick':((.42,.115,.055),'brick'),'dbrick':((.20,.055,.035),'brick'),
 'slate':((.115,.14,.135),'slate'),'gslate':((.10,.155,.125),'slate'),'copper':((.17,.42,.33),'copper'),'dcopper':((.14,.24,.19),'copper'),'zinc':((.36,.42,.42),'copper'),'white':((.80,.74,.60),'clean'),'trim':((.90,.86,.76),'clean'),'grey':((.42,.41,.38),'block'),
 'conc':((.60,.56,.46),'conc'),'dconc':((.30,.28,.24),'conc'),'blue':((.22,.42,.55),'metal'),'dsteel':((.07,.085,.09),'metal'),'wood':((.13,.055,.025),'metal'),'gold':((.8,.5,.09),'metal'),'foam':((.85,.9,.92),'plaster'),'rail':((.05,.16,.42),'metal')}
def material(k):
    m=bpy.data.materials.new(k);m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    c,kind=MT[k];g=N('ShaderNodeNewGeometry')
    def vm(op,a,b=None):
        q=N('ShaderNodeVectorMath');q.operation=op
        for i,s in enumerate((a,b)):
            if s is None:continue
            if isinstance(s,tuple):q.inputs[i].default_value=s
            else:L(s,q.inputs[i])
        return q.outputs['Value' if op=='DOT_PRODUCT' else 'Vector']
    tn=vm('NORMALIZE',vm('CROSS_PRODUCT',(.0007,.0011,1),g.outputs['True Normal']));bt=vm('CROSS_PRODUCT',g.outputs['True Normal'],tn)
    cb=N('ShaderNodeCombineXYZ');L(vm('DOT_PRODUCT',g.outputs['Position'],tn),cb.inputs[0]);L(vm('DOT_PRODUCT',g.outputs['Position'],bt),cb.inputs[1]);uv=cb.outputs[0]
    def noise(vec,s,d=4,sc=(1,1,1)):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=sc;L(vec,mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
    def mul(col,f,lo,hi):
        r=N('ShaderNodeMapRange');r.inputs[1].default_value=.3;r.inputs[2].default_value=.7;r.inputs[3].default_value=lo;r.inputs[4].default_value=hi;L(f,r.inputs[0]);q=N('ShaderNodeVectorMath');q.operation='SCALE';L(col,q.inputs[0]);L(r.outputs[0],q.inputs['Scale']);return q.outputs[0]
    rgb=N('ShaderNodeRGB');rgb.outputs[0].default_value=(*c,1);col=rgb.outputs[0]
    if kind in('brick','block','slate'):
        b=N('ShaderNodeTexBrick');W,H,mo,mc={'brick':(3.4,1.5,.16,(.34,.27,.21)),'block':(11,6,.3,tuple(q*.45 for q in c)),'slate':(5,3.6,.3,tuple(q*.4 for q in c))}[kind]
        b.inputs['Scale'].default_value=1;b.inputs['Brick Width'].default_value=W;b.inputs['Row Height'].default_value=H;b.inputs['Mortar Size'].default_value=mo;b.inputs['Mortar Smooth'].default_value=.3;v={'brick':.32,'block':.38,'slate':.3}[kind]
        b.inputs['Color1'].default_value=(*[q*(1-v) for q in c],1);b.inputs['Color2'].default_value=(*[min(1,q*(1+v)) for q in c],1);b.inputs['Mortar'].default_value=(*mc,1);L(uv,b.inputs['Vector']);col=b.outputs[0]
    P=g.outputs['Position'];col=mul(col,noise(P,.045,5),.72,1.22);col=mul(col,noise(P,.4,3),.86,1.12)
    if kind in('plaster','conc','copper','metal'):col=mul(col,noise(uv,.35,4,(1,.06,1)),.74 if kind!='metal' else .9,1.14)     # stékance
    if kind=='clean':col=mul(col,noise(uv,.35,4,(1,.06,1)),.9,1.06)
    s=N('ShaderNodeSeparateXYZ');L(P,s.inputs[0]);r=N('ShaderNodeMapRange');r.inputs[1].default_value=-2;r.inputs[2].default_value=34;r.inputs[3].default_value=.62;r.inputs[4].default_value=1;L(s.outputs[2],r.inputs[0]);q=N('ShaderNodeVectorMath');q.operation='SCALE';L(col,q.inputs[0]);L(r.outputs[0],q.inputs['Scale']);col=q.outputs[0]
    def ao(col,dist,lo):
        a=N('ShaderNodeAmbientOcclusion');a.samples=10;a.inputs['Distance'].default_value=dist;r=N('ShaderNodeMapRange');r.inputs[1].default_value=.15;r.inputs[2].default_value=.95;r.inputs[3].default_value=lo;r.inputs[4].default_value=1.04;L(a.outputs['AO'],r.inputs[0]);q=N('ShaderNodeVectorMath');q.operation='SCALE';L(col,q.inputs[0]);L(r.outputs[0],q.inputs['Scale']);return q.outputs[0]
    col=ao(col,34,.42);col=ao(col,4,.5)
    e=N('ShaderNodeEmission');o=N('ShaderNodeOutputMaterial');L(col,e.inputs[0]);L(e.outputs[0],o.inputs[0]);return m
def build(name,rot,size=2048,out='D:/Usti_web/public/models/lm/',view=None,q=84,skirt=32):
    """rot = úhel osy ve hře (po směru hodin), střed = počátek"""
    if skirt:V[:]=[(a,b,c-skirt) if c<.01 else (a,b,c) for a,b,c in V]     # základy pod svah
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;M=Matrix.Rotation(-rot,4,'Z');obs=[]
    for gl in(0,1):
        idx=[i for i,m in enumerate(FM) if (MATS[m] in('glass','lamp'))==bool(gl)]
        if not idx:continue
        for key in (['glass','lamp'] if gl else [None]):
            ii=[i for i in idx if key is None or MATS[FM[i]]==key]
            if not ii:continue
            me=bpy.data.meshes.new(key or 'body');us=sorted({v for i in ii for v in F[i]});mp={v:k for k,v in enumerate(us)};me.from_pydata([V[v] for v in us],[],[[mp[v] for v in F[i]] for i in ii]);o=bpy.data.objects.new(key or 'body',me);sc.collection.objects.link(o)
            if key is None:
                names=[m for m in MATS if m not in('glass','lamp')]
                for n in names:me.materials.append(material(n))
                me.polygons.foreach_set('material_index',[names.index(MATS[FM[i]]) for i in ii]);body=o
            else:
                m=bpy.data.materials.new(key);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.02,.03,.045,1) if key=='glass' else (.9,.7,.4,1);b.inputs['Roughness'].default_value=.18;b.inputs['Emission Color'].default_value=(1,.62,.24,1);b.inputs['Emission Strength'].default_value=.02;me.materials.append(m)
            obs.append(o)
    bpy.context.view_layer.objects.active=body;body.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.mesh.normals_make_consistent(inside=False) if 0 else None
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=.0012,area_weight=0,correct_aspect=True,scale_to_bounds=False);bpy.ops.object.mode_set(mode='OBJECT')
    gp=bpy.data.meshes.new('g');gp.from_pydata([(a,b,-skirt) for a,b in((-900,-900),(900,-900),(900,900),(-900,900))],[],[[0,1,2,3]]);go=bpy.data.objects.new('g',gp);sc.collection.objects.link(go)
    sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=5;sc.render.threads_mode='FIXED';sc.render.threads=6
    im=bpy.data.images.new(name,size,size);
    for m in body.data.materials:n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=im;m.node_tree.nodes.active=n
    for o in sc.objects:o.select_set(o is body)
    bpy.context.view_layer.objects.active=body;bpy.ops.object.bake(type='EMIT',margin=6);im.pack()
    pm=bpy.data.materials.new('body');pm.use_nodes=True;t=pm.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.9;n=t.nodes.new('ShaderNodeTexImage');n.image=im;t.links.new(n.outputs[0],b.inputs['Base Color'])
    body.data.materials.clear();body.data.materials.append(pm);body.data.polygons.foreach_set('material_index',[0]*len(body.data.polygons));body.data.update()
    tris=sum(len(p.vertices)-2 for o in obs for p in o.data.polygons)
    if view is not None:
        w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.7,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
        s=bpy.data.objects.new('s',bpy.data.lights.new('s','SUN'));s.data.energy=3.2;s.data.angle=.02;s.rotation_euler=(math.radians(50),0,math.radians(35));sc.collection.objects.link(s);cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));cam.data.clip_end=6000;cam.data.lens=32;sc.collection.objects.link(cam);sc.camera=cam;sc.render.resolution_x=760;sc.render.resolution_y=720;sc.cycles.samples=20;sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard'
        for i,(p,tg) in enumerate(view):cam.location=p;cam.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'D:/Usti_tmp/lm/{name}_{i}.png';bpy.ops.render.render(write_still=True)
    for o in obs:o.data.transform(M);o.data.update()
    os.makedirs(out,exist_ok=True)
    for o in sc.objects:o.select_set(o in obs)
    bpy.ops.export_scene.gltf(filepath=out+name+'.glb',export_format='GLB',use_selection=True,export_yup=True,export_image_format='WEBP',export_image_quality=q,export_animations=False,export_draco_mesh_compression_enable=False)
    print('LM',name,'tris',tris,'KB',os.path.getsize(out+name+'.glb')//1024,flush=True)
