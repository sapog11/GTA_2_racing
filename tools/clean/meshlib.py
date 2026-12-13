"""GLB -> triangles in car millimetres + z-buffer rasteriser + silhouette contour tracing (numpy/scipy/PIL only).
Car frame: zf = distance from nose, y = height from ground, xl = lateral (car-LEFT positive). glTF: +X nose, +Y up, -Z left (as in the game cars)."""
import json,struct,numpy as np
from scipy import ndimage
def load(p):
    b=open(p,'rb').read();off=12;js=None;bn=None
    while off<len(b):
        l,t=struct.unpack('<II',b[off:off+8]);c=b[off+8:off+8+l];off+=8+l
        if t==0x4E4F534A:js=json.loads(c)
        elif t==0x004E4942:bn=c
    return js,bn
def mat(n):
    if 'matrix' in n:return np.array(n['matrix']).reshape(4,4).T
    t=np.array(n.get('translation',[0,0,0]));q=n.get('rotation',[0,0,0,1]);s=n.get('scale',[1,1,1])
    x,y,z,w=q;R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M=np.eye(4);M[:3,:3]=R*np.array(s);M[:3,3]=t;return M
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(js,bn,i):
    a=js['accessors'][i];bv=js['bufferViews'][a['bufferView']];dt=np.dtype(CT[a['componentType']]);n=NC[a['type']]
    o=bv.get('byteOffset',0)+a.get('byteOffset',0);st=bv.get('byteStride') or dt.itemsize*n
    if st==dt.itemsize*n:return np.frombuffer(bn,dt,a['count']*n,o).reshape(a['count'],n)
    return np.stack([np.frombuffer(bn,dt,n,o+k*st) for k in range(a['count'])])
def triangles(path):
    """world-space triangles (N,3,3) in glTF axes (metres)"""
    js,bn=load(path);out=[];nodes=js['nodes']
    def walk(i,M):
        n=nodes[i];M2=M@mat(n)
        if 'mesh' in n:
            for pr in js['meshes'][n['mesh']]['primitives']:
                P=acc(js,bn,pr['attributes']['POSITION']).astype(float)
                P=(M2[:3,:3]@P.T).T+M2[:3,3]
                idx=acc(js,bn,pr['indices'])[:,0].astype(int) if 'indices' in pr else np.arange(len(P))
                out.append(P[idx].reshape(-1,3,3))
        for c in n.get('children',[]):walk(c,M2)
    for r in js['scenes'][js.get('scene',0)]['nodes']:walk(r,np.eye(4))
    return np.concatenate(out)
def to_car(T,L,ref=None):
    """glTF -> car mm. returns (N,3,3) columns [zf,y,xl]; ref = triangle set that defines the bounding box (default T)"""
    R=T if ref is None else ref
    xmax,xmin=R[...,0].max(),R[...,0].min();s=L/(xmax-xmin);ymin=R[...,1].min()
    C=np.empty_like(T);C[...,0]=(xmax-T[...,0])*s;C[...,1]=(T[...,1]-ymin)*s;C[...,2]=-T[...,2]*s
    return C
def raster(U,V,D,W,H,mode):
    """U,V pixel coords (N,3), D depth (N,3); mode 'min'|'max' -> depth buffer (H,W), nan where empty"""
    buf=np.full((H,W),np.inf if mode=='min' else -np.inf)
    for k in range(len(U)):
        u,v,d=U[k],V[k],D[k]
        x0,x1=int(np.floor(u.min())),int(np.ceil(u.max()));y0,y1=int(np.floor(v.min())),int(np.ceil(v.max()))
        x0=max(x0,0);y0=max(y0,0);x1=min(x1,W-1);y1=min(y1,H-1)
        if x1<x0 or y1<y0:continue
        det=(v[1]-v[2])*(u[0]-u[2])+(u[2]-u[1])*(v[0]-v[2])
        if abs(det)<1e-9:continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
        a=((v[1]-v[2])*(gx-u[2])+(u[2]-u[1])*(gy-v[2]))/det;b=((v[2]-v[0])*(gx-u[2])+(u[0]-u[2])*(gy-v[2]))/det;c=1-a-b
        m=(a>=-1e-6)&(b>=-1e-6)&(c>=-1e-6)
        if not m.any():continue
        dd=a*d[0]+b*d[1]+c*d[2];sub=buf[y0:y1+1,x0:x1+1]
        sub[m]=np.minimum(sub[m],dd[m]) if mode=='min' else np.maximum(sub[m],dd[m])
    buf[~np.isfinite(buf)]=np.nan;return buf
def _moore(m,start):
    D=[(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)]  # (dy,dx) clockwise from east
    pts=[start];cur=start;bd=6  # came from west -> backtrack dir index 6
    first=True;lim=m.size
    while lim>0:
        lim-=1;found=False
        for k in range(8):
            d=(bd+1+k)%8;ny,nx=cur[0]+D[d][0],cur[1]+D[d][1]
            if m[ny,nx]:
                bd=(d+4)%8;cur=(ny,nx);found=True;break
        if not found:break
        if cur==start and len(pts)>2:break
        pts.append(cur)
    return pts
def dp(pts,eps):
    pts=np.asarray(pts,float)
    if len(pts)<3:return pts
    keep=np.zeros(len(pts),bool);keep[0]=keep[-1]=True;st=[(0,len(pts)-1)]
    while st:
        a,b=st.pop();p,q=pts[a],pts[b];d=q-p;n=np.hypot(*d)
        seg=pts[a+1:b]
        if len(seg)==0:continue
        dist=np.abs(d[0]*(seg[:,1]-p[1])-d[1]*(seg[:,0]-p[0]))/n if n>0 else np.hypot(*(seg-p).T)
        i=int(np.argmax(dist))
        if dist[i]>eps:keep[a+1+i]=True;st+=[(a,a+1+i),(a+1+i,b)]
    return pts[keep]
def outlines(mask,eps=2.0,minlen=40):
    """outer contours of every connected blob -> list of [(u,v)] in pixel (row=v) coordinates"""
    lab,n=ndimage.label(mask);res=[]
    for i in range(1,n+1):
        m=np.pad(lab==i,1)
        if m.sum()<minlen*minlen/4:continue
        ys,xs=np.nonzero(m);j=np.lexsort((xs,ys))[0];start=(ys[j],xs[j])
        pts=_moore(m,start);p=np.array([(x-1,y-1) for y,x in pts],float)
        res.append(dp(np.vstack([p,p[:1]]),eps))
    return res
def triangles_split(path):
    """(body triangles, wheel triangles) by node name 'Wheel*' (glTF metres)"""
    js,bn=load(path);body=[];wh=[];nodes=js['nodes']
    def walk(i,M_,w):
        n=nodes[i];M2=M_@mat(n);w=w or n.get('name','').lower().startswith('wheel')
        if 'mesh' in n:
            for pr in js['meshes'][n['mesh']]['primitives']:
                P=acc(js,bn,pr['attributes']['POSITION']).astype(float);P=(M2[:3,:3]@P.T).T+M2[:3,3]
                idx=acc(js,bn,pr['indices'])[:,0].astype(int) if 'indices' in pr else np.arange(len(P))
                (wh if w else body).append(P[idx].reshape(-1,3,3))
        for c in n.get('children',[]):walk(c,M2,w)
    for r in js['scenes'][js.get('scene',0)]['nodes']:walk(r,np.eye(4),False)
    return np.concatenate(body),(np.concatenate(wh) if wh else np.zeros((0,3,3)))
def wheel_centres(wheelT,L,ref):
    """(zf,y) of the two axle centres in car mm from the wheel triangles"""
    if len(wheelT)==0:return []
    xmax,xmin=ref[...,0].max(),ref[...,0].min();s=L/(xmax-xmin);ymin=ref[...,1].min()
    P=wheelT.reshape(-1,3);zf=(xmax-P[:,0])*s;yy=(P[:,1]-ymin)*s
    mid=(zf.min()+zf.max())/2;out=[]
    for sel in(zf<mid,zf>=mid):
        a=zf[sel];b=yy[sel];out.append((round(float((a.min()+a.max())/2)),round(float((b.min()+b.max())/2))))
    return out
