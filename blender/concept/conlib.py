"""shared helpers for the concept cars: ribbons, raised light bars and pipes that follow the body"""
import bpy,bmesh,math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
T=None;out=None
def tree(obs):
    V=[];F=[]
    for o in obs: k=len(V); V+=[o.matrix_world@v.co for v in o.data.vertices]; F+=[[k+i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(V,F)
DIR={'x+':(1,0,0),'x-':(-1,0,0),'y+':(0,1,0),'y-':(0,-1,0),'z':(0,0,1)}
def hitp(ax,u,v):
    n=Vector(DIR[ax]); p=Vector((0,u,v)) if ax[0]=='x' else Vector((u,0,v)) if ax[0]=='y' else Vector((u,v,0)); r=T.ray_cast(p+n,-n); return r[0],r[1]
def smooth(P,n=3):
    for _ in range(n):
        Q=[P[0]]
        for a,b in zip(P,P[1:]): Q+=[tuple(.75*x+.25*y for x,y in zip(a,b)),tuple(.25*x+.75*y for x,y in zip(a,b))]
        P=Q+[P[-1]]
    return P
class R:
    def __init__(s): s.bm=bmesh.new()
    def strip(s,ax,P,w,lift=.0004,step=.004,box=0,taper=False,sm=2,maxd=.012):
        """band of width w along the surface; box>0 = raised bar with bevelled sides"""
        D=[P[0]]
        for a,b in zip(P,P[1:]):
            n=max(1,int(math.dist(a,b)/step)); D+=[tuple(a[k]+(b[k]-a[k])*i/n for k in(0,1)) for i in range(1,n+1)]
        rows=[]; n=len(D); C_=[hitp(ax,*q) for q in D]; dep=[None if c[0] is None else c[0].dot(Vector(DIR[ax])) for c in C_]
        for i in range(n):
            if dep[i] is None: dep[i]=dep[i-1] if i else None
        for _ in range(sm): dep=[dep[i] if i in(0,n-1) or None in dep[i-1:i+2] else .25*dep[i-1]+.5*dep[i]+.25*dep[i+1] for i in range(n)]
        for i in range(n):
            a,b=D[max(0,i-1)],D[min(n-1,i+1)]; l=math.dist(a,b) or 1; nx,ny=-(b[1]-a[1])/l,(b[0]-a[0])/l; ww=w*(1 if not taper else max(.12,min(1,min(i,n-1-i)/(n*.16))))/2
            if dep[i] is None: rows.append(None); continue
            e=[]
            for t,h in(((-1,0),(-.7,box),(.7,box),(1,0)) if box else ((-1,0),(1,0))):
                u,v=D[i][0]+nx*ww*t,D[i][1]+ny*ww*t; q=hitp(ax,u,v)[0]; d=dep[i]
                if q is not None and abs(q.dot(Vector(DIR[ax]))-d)<maxd: d=max(d,q.dot(Vector(DIR[ax]))) if box else q.dot(Vector(DIR[ax]))
                nn=Vector(DIR[ax]); p=Vector((0,u,v)) if ax[0]=='x' else Vector((u,0,v)) if ax[0]=='y' else Vector((u,v,0)); e.append(s.bm.verts.new(p+nn*(d+lift+h)))
            rows.append(e)
        for a,b in zip(rows,rows[1:]):
            if a and b and (a[0].co-b[0].co).length<step*6:
                for k in range(len(a)-1): s.bm.faces.new((a[k],a[k+1],b[k+1],b[k]))
    def tube(s,c,r,l,wall=.0022,K=20):
        rg=[]
        for x,q in((0,r),(-l,r),(-l-.001,r-wall*.5),(-l,r-wall),(0,r-wall)): rg.append([s.bm.verts.new((c[0]+x,c[1]+q*math.cos(6.2832*k/K),c[2]+q*math.sin(6.2832*k/K))) for k in range(K)])
        for a,b in zip(rg,rg[1:]):
            for k in range(K): w=(k+1)%K; s.bm.faces.new((a[k],a[w],b[w],b[k]))
    def done(s,n,m,sgn=None):
        for f in s.bm.faces: f.smooth=True
        bmesh.ops.triangulate(s.bm,faces=s.bm.faces[:]); s.bm.normal_update()
        me=bpy.data.meshes.new(n); s.bm.to_mesh(me); s.bm.free(); m.use_backface_culling=False; me.materials.append(m); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); out.append(o)
