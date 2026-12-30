"""Clean estate for the traffic, modelled from scratch (no scanned texture, so no cracks): one mesh, one palette material.
blender -b -P kombi2.py -> public/models/cars/ai/traffic_kombi_b.glb"""
import bpy,bmesh,math,sys,os
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D='D:/Usti_web/public/models/cars/ai/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
#      name    colour (linear)     metal rough emis
PAL=[('paint',(.36,.39,.43),.45,.30,0),('glass',(.010,.013,.018),.0,.06,0),('plast',(.028,.029,.032),.0,.55,0),('seam',(.012,.012,.014),.0,.8,0),('chrome',(.62,.64,.67),.6,.18,0),('lamp',(.80,.84,.88),.1,.10,.22),('red',(.42,.008,.010),.0,.16,.45),('amber',(.85,.27,.02),.0,.2,.15),('well',(.006,.006,.007),.0,.95,0),('white',(.6,.6,.62),.0,.2,.1)]
IX={p[0]:i for i,p in enumerate(PAL)}; N=len(PAL)
def im(nm,f,cs):
    i=bpy.data.images.new(nm,N*4,4); i.colorspace_settings.name=cs; i.pixels=[q for y in range(4) for k in range(N*4) for q in list(f(PAL[k//4]))+[1]]; i.pack(); return i
M=bpy.data.materials.new('Kombi'); M.use_nodes=True; nt=M.node_tree; B=nt.nodes['Principled BSDF']
def tex(i): n=nt.nodes.new('ShaderNodeTexImage'); n.image=i; n.interpolation='Closest'; return n
srgb=lambda c:[12.92*v if v<.0031308 else 1.055*v**(1/2.4)-.055 for v in c]
nt.links.new(tex(im('k_c',lambda p:srgb(p[1]),'sRGB')).outputs[0],B.inputs['Base Color'])
sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tex(im('k_mr',lambda p:(1,p[3],p[2]),'Non-Color')).outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],B.inputs['Roughness']); nt.links.new(sp.outputs[2],B.inputs['Metallic'])
nt.links.new(tex(im('k_e',lambda p:srgb([v*p[4] for v in p[1]]),'sRGB')).outputs[0],B.inputs['Emission Color']); B.inputs['Emission Strength'].default_value=1
class G:
    def __init__(s): s.bm=bmesh.new(); s.uv=s.bm.loops.layers.uv.new('UVMap')
    def f(s,vs,c,sm=True):
        vs=[v for i,v in enumerate(vs) if v is not vs[i-1]]
        if len(vs)<3: return
        try: q=s.bm.faces.new(vs)
        except ValueError: return
        q.smooth=sm
        for l in q.loops: l[s.uv].uv=((IX[c]+.5)/N,.5)
    def v(s,p): return s.bm.verts.new(p)
    def rings(s,R,c,closed=True):
        for a,b in zip(R,R[1:]):
            n=len(a)
            for i in range(n if closed else n-1): j=(i+1)%n; s.f((a[i],a[j],b[j],b[i]),c)
    def box(s,c,h,col,k=.82):
        """rounded box: centre, half sizes"""
        R=[]
        for z,q in((-1,k),(-.7,1),(.7,1),(1,k)):
            r=[]
            for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1)):
                for a,b in(((1,k),(k,1)) if sx*sy>0 else ((k,1),(1,k))): r.append(s.v((c[0]+h[0]*sx*a*q,c[1]+h[1]*sy*b*q,c[2]+h[2]*z)))
            R.append(r)
        s.rings(R,col); s.f(R[0][::-1],col); s.f(R[-1],col)
    def done(s,nm,fix=True):
        if fix: bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces)
        me=bpy.data.meshes.new(nm); s.bm.to_mesh(me); s.bm.free(); me.materials.append(M); o=bpy.data.objects.new(nm,me); S.collection.objects.link(o); return o
def cr(P,n):
    """Catmull-Rom through P"""
    P=[P[0]]+P+[P[-1]]; o=[]
    for a,b,c,d in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n): t=i/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(len(b))))
    return o+[P[-1]]
def lin(K,x):
    for (a,p),(b,q) in zip(K,K[1:]):
        if x<=b: t=(x-a)/(b-a); t=max(0,min(1,t)); return p+(q-p)*t
    return K[-1][1]
# ---- outline seen from above (half), from nose to tail
W0=.190
H=cr([(.5,0),(.4985,.05),(.494,.10),(.484,.145),(.463,.173),(.43,.186),(.38,.1895)],5)[:-1]+[(.38-.76*i/38,W0) for i in range(39)]+cr([(-.38,.1895),(-.44,.187),(-.473,.174),(-.489,.148),(-.496,.10),(-.4985,.05),(-.5,0)],5)[1:]
n=len(H); LOOP=[H[i] for i in range(n)]+[(x,-y) for x,y in H[-2:0:-1]]; NL=len(LOOP)
def nrm(L):
    o=[]
    for i in range(len(L)): a,b=L[i-1],L[(i+1)%len(L)]; d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; o.append((-(b[1]-a[1])/d,(b[0]-a[0])/d))
    s=1 if o[0][0]>0 else -1; return [(s*x,s*y) for x,y in o]
NO=nrm(LOOP); ZB=.052
zt=lambda x:lin([(-.5,.238),(.15,.236),(.215,.230),(.36,.214),(.45,.199),(.5,.186)],x)
IN=[(0,.022),(.05,.009),(.18,.003),(.42,0),(.60,-.0012),(.70,.0002),(.82,.0045),(.92,.0095),(.97,.0145),(1,.022)]
def surf(i,z,off=0):
    x,y=LOOP[i]; f=(z-ZB)/(zt(x)-ZB); d=lin(IN,f)-off; return (x-NO[i][0]*d,y-NO[i][1]*d,z)
g=G(); R=[]
for f,_ in IN:
    R.append([g.v(surf(i,ZB+f*(zt(LOOP[i][0])-ZB))) for i in range(NL)])
g.rings(R,'paint')
def deck(R0,k,dz):
    o=[]
    for i,v in enumerate(R0): x,y,z=v.co; o.append((x*(1-.018*(1-k)),y*k,z+dz))
    return o
T0=R[-1]; L2=[[g.v(p) for p in deck(T0,k,dz)] for k,dz in((.82,.0030),(.60,.0052),(.30,.0066))]
g.rings([T0]+L2,'paint'); E=L2[-1]
for i in range(1,n-1): j=(NL-i)%NL; i2=i+1; j2=(NL-i2)%NL; g.f((E[i],E[i2],E[j2],E[j]),'paint')
g.f((E[0],E[1],E[NL-1]),'paint'); bt=R[0]
for i in range(0,n-1): j=(NL-i)%NL; j2=(NL-i-1)%NL; g.f((bt[i],bt[i+1],bt[j2],bt[j]),'well')
body=g.done('Body')
# ---- wheel arches
XF,XR,RW,RA=.305,-.262,.0735,.0865
for x in(XF,XR):
    for sg in(-1,1):
        c=G(); a=[[c.v((x+RA*math.cos(6.2832*k/40),sg*y,RW+.003+RA*math.sin(6.2832*k/40))) for k in range(40)] for y in(.105,.26)]; c.rings(a,'well'); c.f(a[0],'well'); c.f(a[1],'well'); o=c.done('cut')
        m=body.modifiers.new('b','BOOLEAN'); m.operation='DIFFERENCE'; m.object=o; m.solver='EXACT'; bpy.context.view_layer.objects.active=body; bpy.ops.object.modifier_apply(modifier='b'); bpy.data.objects.remove(o)
# ---- greenhouse
def hoop(t):
    s=t*t*.0; z=.226+.098*t; xf=.212-.150*t-.010*math.sin(math.pi*t); xr=-.489+.030*t-.0*t; hw=.1735-.0335*t+.004*math.sin(math.pi*t); r=.030-.004*t; P=[]
    bow=.017
    for i in range(9): y=(hw-r)*i/8; P.append((xf-bow*(y/hw)**2,y))
    x0=xf-bow*((hw-r)/hw)**2
    for i in range(1,6): a=math.pi/2*i/6; P.append((x0-r*1.1*(1-math.cos(a)),hw-r+r*math.sin(a)))
    xa=x0-r*1.1; xb=xr+.010+r*.8
    for i in range(33): P.append((xa+(xb-xa)*i/32,hw))
    for i in range(1,6): a=math.pi/2*i/6; P.append((xb-r*.8*math.sin(a),hw-r+r*math.cos(a)))
    for i in range(8,-1,-1): y=(hw-r)*i/8; P.append((xr+.010*(y/(hw-r))**2,y))
    return [(x,y,z) for x,y in P]+[(x,-y,z) for x,y in P[-2:0:-1]]
g=G(); R=[[g.v(p) for p in hoop(t)] for t in(0,.12,.25,.4,.55,.7,.82,.92,1)]; g.rings(R,'paint'); top=[v.co.copy() for v in R[-1]]; cx=-.20; m=len(top); hn=(m+2)//2; prev=R[-1]
for k,dz in((.965,.0050),(.90,.0088),(.72,.0128),(.42,.0158)):
    r=[g.v((cx+(p.x-cx)*(1-(1-k)*.38),p.y*k,p.z+dz)) for p in top]; g.rings([prev,r],'paint'); prev=r
for i in range(1,hn-2): j=(m-i)%m; j2=(m-i-1)%m; g.f((prev[i],prev[i+1],prev[j2],prev[j]),'paint')
g.f((prev[0],prev[1],prev[m-1]),'paint'); g.f((prev[hn-2],prev[hn-1],prev[hn]),'paint'); cab=g.done('Cabin')
# ---- details that follow the surface
def tree(o): return BVHTree.FromPolygons([v.co for v in o.data.vertices],[p.vertices[:] for p in o.data.polygons])
TC,TB=tree(cab),tree(body); DR={'y+':Vector((0,1,0)),'y-':Vector((0,-1,0)),'x+':Vector((1,0,0)),'x-':Vector((-1,0,0)),'z':Vector((0,0,1))}
d=G()
def at(T,ax,u,v,off):
    e=DR[ax]; p=Vector((0,u,v)) if ax[0]=='x' else Vector((u,0,v)) if ax[0]=='y' else Vector((u,v,0)); h,nn,_,_=T.ray_cast(p+e,-e)
    if h is None: return None
    if nn.dot(e)<0: nn=-nn
    return h+nn*off
def rnd(Q,r,k=5):
    """polygon with rounded corners"""
    o=[]
    for i in range(len(Q)):
        a,b,c=Vector(Q[i-1]),Vector(Q[i]),Vector(Q[(i+1)%len(Q)]); p=b+(a-b).normalized()*r; q=b+(c-b).normalized()*r
        for t in range(k+1): t/=k; o.append(tuple(p*(1-t)**2+b*2*t*(1-t)+q*t*t))
    return o
def pane(T,ax,Q,col,off,r=.008,grow=0,rg=6):
    c=Vector((sum(p[0] for p in Q)/len(Q),sum(p[1] for p in Q)/len(Q))); 
    if grow: Q=[tuple(Vector(p)+Vector((math.copysign(grow,p[0]-c.x),math.copysign(grow,p[1]-c.y)))) for p in Q]
    P=rnd(Q,r); P=[p for a,b in zip(P,P[1:]+P[:1]) for p in [a]+([tuple(Vector(a).lerp(Vector(b),i/6)) for i in range(1,6)] if math.dist(a,b)>.03 else [])]
    RR=[]
    for k in range(rg): s=1-k/rg; RR.append([at(T,ax,c.x+(p[0]-c.x)*s,c.y+(p[1]-c.y)*s,off) for p in P])
    if any(q is None for r_ in RR for q in r_): print('MISS',ax,Q); return
    RV=[[d.v(q) for q in r_] for r_ in RR]; d.rings(RV,col); d.f(RV[-1],col)
def strip(T,ax,P,w,col,off=.0007,box=0,step=.006):
    D_=[P[0]]
    for a,b in zip(P,P[1:]): k=max(1,int(math.dist(a,b)/step)); D_+=[tuple(a[q]+(b[q]-a[q])*i/k for q in(0,1)) for i in range(1,k+1)]
    prev=None
    for i,p in enumerate(D_):
        a,b=D_[max(0,i-1)],D_[min(len(D_)-1,i+1)]; l=math.dist(a,b) or 1; nx,ny=-(b[1]-a[1])/l*w/2,(b[0]-a[0])/l*w/2
        e=[at(T,ax,p[0]+nx*t,p[1]+ny*t,off+h) for t,h in(((-1,0),(-.75,box),(.75,box),(1,0)) if box else ((-1,0),(1,0)))]
        if any(q is None for q in e): prev=None; continue
        e=[d.v(q) for q in e]
        if prev and (prev[0].co-e[0].co).length<step*5: d.rings([prev,e],col,False)
        prev=e
def band(i0,i1,prof,col,cap=True):
    """sweep a profile (z, offset) along the outline"""
    ids=[i%NL for i in range(i0,i1+1)]; R=[[d.v(surf(i,z,o)) for i in ids] for z,o in prof]; d.rings(R,col,False)
    if cap:
        for q in(0,-1): d.f([r[q] for r in R],col)
# index helpers on the half outline
def ix(x=None,y=None):
    if y is not None: return min((i for i in range(n//2 if x is None or x>0 else n)),key=lambda i:abs(H[i][1]-y))
    return min(range(n),key=lambda i:abs(H[i][0]-x))
nose=lambda y:min(range(0,n//2),key=lambda i:abs(H[i][1]-y)); tail=lambda y:min(range(n//2,n),key=lambda i:abs(H[i][1]-y))
bf=ix(x=.402); br=ix(x=-.362)
PB=[(.046,-.012),(.049,.004),(.060,.0095),(.098,.0115),(.112,.010),(.119,.003),(.120,-.004)]
band(-bf,bf,PB,'plast'); band(br,NL-br,PB,'plast')
band(-bf,bf,[(.0995,.0118),(.1015,.0135),(.105,.0135),(.107,.0112)],'seam'); band(br,NL-br,[(.0995,.0118),(.1015,.0135),(.105,.0135),(.107,.0112)],'seam')
a=nose(.074); band(-a,a,[(.058,.0098),(.060,.0125),(.074,.0132),(.0765,.0112)],'seam')           # lower air intake
for z in(.0635,.0695): band(-a,a,[(z,.013),(z+.0005,.0152),(z+.002,.0152),(z+.0025,.013)],'plast')
for sg in(-1,1):
    p,q=nose(.095),nose(.135); u=(p,q) if sg>0 else(-q,-p); band(*u,[(.060,.009),(.061,.0135),(.076,.0135),(.077,.0105)],'chrome'); 
a=nose(.082); band(-a,a,[(.134,-.001),(.135,.0022),(.175,.0022),(.176,-.002)],'seam')             # grille
for z in(.1395,.1485,.1575,.1665): band(-a,a,[(z,.002),(z+.0006,.0052),(z+.0032,.0052),(z+.0038,.002)],'chrome' if z<.14 or z>.165 else 'plast')
b=bf+1
for sg in(-1,1):
    p,q,r=nose(.088),nose(.166),ix(x=.425); s_=lambda i,j:(i,j) if sg>0 else(-j,-i)
    band(*s_(p,r),[(.132,-.002),(.1335,.0024),(.177,.0024),(.1785,-.003)],'seam'); band(*s_(p+1,q),[(.1355,.002),(.1375,.0052),(.1725,.0052),(.175,.001)],'lamp'); band(*s_(q,r-1),[(.1355,.002),(.1375,.0050),(.1725,.0050),(.175,.001)],'amber')
    k0=nose(.112); 
    p,r=tail(.128),ix(x=-.448); lo,hi=min(p,r),max(p,r); t_=(lo,hi) if sg>0 else(NL-hi,NL-lo)
    band(*t_,[(.128,-.002),(.1295,.0022),(.226,.0022),(.228,-.004)],'seam')
    for z0,z1,c in((.131,.166,'red'),(.168,.183,'white'),(.185,.199,'amber'),(.201,.2245,'red')): band(t_[0]+(1 if sg>0 else 0),t_[1]-(0 if sg>0 else 1),[(z0,.002),(z0+.0014,.0050),(z1-.0014,.0050),(z1,.001)],c)
for ax,sg in(('y+',1),('y-',-1)):
    for Q in([(.120,.243),(-.018,.243),(-.018,.313),(.018,.313)],[(-.036,.243),(-.196,.243),(-.196,.313),(-.036,.313)],[(-.216,.243),(-.438,.243),(-.424,.313),(-.216,.313)]):
        pane(TC,ax,Q,'seam',.0008,grow=.0042); pane(TC,ax,Q,'glass',.0018)
    strip(TC,ax,[(.138,.2365),(-.448,.2365)],.004,'chrome',.0008,.0012)
    for P in([(.150,.230),(.158,.200),(.158,.080)],[(-.027,.232),(-.027,.080)],[(-.205,.232),(-.205,.195),(-.190,.165)],[(.158,.080),(-.158,.080)]): strip(TB,ax,P,.0018,'seam')
    strip(TB,ax,[(.205,.1375),(-.158,.1375)],.013,'plast',.0006,.0030)
    for x in(.004,-.170): 
        p=at(TB,ax,x,.205,.002); d.box((p.x,p.y,p.z),(.017,.004,.0048),'seam')
    p=at(TB,ax,.180,.176,.001); d.box((p.x,p.y,p.z),(.007,.003,.004),'amber')
    for cx_ in(XF,XR): strip(TB,ax,[(cx_+(RA+.0035)*math.cos(a),RW+.003+(RA+.0035)*math.sin(a)) for a in [math.radians(-12+204*k/36) for k in range(37)]],.0085,'plast',.0004,.0032)
    strip(TB,ax,[(.215,.066),(-.172,.066)],.018,'plast',.0006,.0035)
    y=sg*.196; d.box((.128,sg*.183,.2415),(.008,.012,.005),'plast'); d.box((.124,sg*.207,.250),(.012,.018,.0135),'plast'); d.box((.1125,sg*.207,.250),(.0015,.0145,.0105),'glass')
Q=[(-.146,.240),(.146,.240),(.119,.315),(-.119,.315)]; pane(TC,'x+',Q,'seam',.0010,grow=.004); pane(TC,'x+',Q,'glass',.0022,r=.010,rg=8)
Q=[(-.134,.247),(.134,.247),(.114,.312),(-.114,.312)]; pane(TC,'x-',Q,'seam',.0008,grow=.004); pane(TC,'x-',Q,'glass',.0018)
for y0,y1 in((-.02,-.125),(.055,-.05)): strip(TC,'x+',[(y0,.2425),(y1,.2475)],.0028,'seam',.0026,.002)
strip(TC,'x-',[(0,.2465),(.055,.2515)],.0028,'seam',.0024,.002)
strip(TB,'z',[(.205,-.150),(.44,-.133),(.462,-.112),(.468,0),(.462,.112),(.44,.133),(.205,.150)],.0017,'seam')      # bonnet
strip(TB,'x-',[(-.122,.232),(-.122,.124),(.122,.124),(.122,.232)],.0018,'seam'); strip(TB,'x-',[(-.075,.176),(.075,.176)],.010,'chrome',.0008,.0028)
d.box((-.452,0,.3275),(.017,.104,.0035),'paint')                                                                   # roof spoiler lip
for sg in(-1,1):                                                                                                    # roof rails
    y=sg*.121; zz=lambda x:(at(TC,'z',x,y,0) or Vector((0,0,.32))).z; P=[]; X=[.030-.0182*i for i in range(25)]
    for i,x in enumerate(X): e=min(i,24-i); P.append((x,y,zz(x)+(.0145 if e>1 else (.0005,.009)[e])))
    prev=None
    for x,yy,z in P:
        r=[d.v((x,yy+.0042*math.cos(6.2832*k/8),z+.0036*math.sin(6.2832*k/8))) for k in range(8)]
        if prev: d.rings([prev,r],'plast')
        prev=r
    for x in(-.075,-.195,-.315): d.box((x,y,zz(x)+.007),(.008,.0034,.009),'plast')
d.box((-.489,.105,.046),(.022,.010,.007),'chrome'); det=d.done('Det')
# ---- wheels (the game swaps in its own set, these keep size and place)
WS=[]
for nm,x,sg in(('Wheel_FL',XF,1),('Wheel_FR',XF,-1),('Wheel_RL',XR,1),('Wheel_RR',XR,-1)):
    c=G(); R=[]
    for y,r in((-.024,.062),(-.020,RW),(.018,RW),(.024,.066),(.024,.050)): R.append([c.v((RW*0+r*math.cos(6.2832*k/28),sg*y,r*math.sin(6.2832*k/28))) for k in range(28)])
    c.rings(R,'plast'); c.f(R[0],'plast'); q=[c.v((v.co.x*.98,sg*.020,v.co.z*.98)) for v in R[-1]]; c.rings([R[-1],q],'chrome'); c.f(q,'chrome'); o=c.done(nm); o.location=(x,sg*.158,RW); WS.append(o)
bpy.ops.object.select_all(action='DESELECT')
for o in(cab,det,body): o.select_set(True)
bpy.context.view_layer.objects.active=body; bpy.ops.object.join(); bpy.ops.object.shade_auto_smooth(angle=math.radians(38)) if hasattr(bpy.ops.object,'shade_auto_smooth') else None
print('TRI',sum(len(p.vertices)-2 for p in body.data.polygons)); [o.select_set(True) for o in WS]
bpy.ops.export_scene.gltf(filepath=D+'traffic_kombi_b.glb',use_selection=True,export_format='GLB',export_yup=True,export_apply=True); print('KB',os.path.getsize(D+'traffic_kombi_b.glb')//1024)
W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; nt2=W.node_tree; bg=nt2.nodes['Background']; tc=nt2.nodes.new('ShaderNodeTexCoord'); sx=nt2.nodes.new('ShaderNodeSeparateXYZ'); rp=nt2.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.48; rp.color_ramp.elements[0].color=(.12,.12,.13,1); rp.color_ramp.elements[1].position=.56; rp.color_ramp.elements[1].color=(.62,.70,.80,1); ma=nt2.nodes.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; ma.inputs[1].default_value=.5; ma.inputs[2].default_value=.5; nt2.links.new(tc.outputs['Generated'],sx.inputs[0]); nt2.links.new(sx.outputs[2],ma.inputs[0]); nt2.links.new(ma.outputs[0],rp.inputs[0]); nt2.links.new(rp.outputs[0],bg.inputs[0])
S.render.engine='CYCLES'; S.cycles.samples=24; S.cycles.use_denoising=True; S.view_settings.view_transform='Standard'; l=bpy.data.lights.new('s','SUN'); l.energy=2.2; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.7,.2,.6); S.collection.objects.link(lo); cd=bpy.data.cameras.new('c'); cd.lens=60; co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; S.render.resolution_x=760; S.render.resolution_y=440
for q,v in enumerate(((1.35,-1.15,.62),(-1.4,-1.1,.62),(0,-1.85,.22))): v=Vector(v); co.location=v+Vector((0,0,.15)); co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'D:/Usti_tmp/ck/k{q}.png'; bpy.ops.render.render(write_still=True)
