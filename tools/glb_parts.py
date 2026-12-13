#!/usr/bin/env python3
"""Per-node bounding boxes of a .glb/.gltf (no deps but numpy). Usage: glb_parts.py model.glb [out.json]
Output mm in glTF axes (X right, Y up, Z; the long axis is reported as 'len_axis')."""
import json,struct,sys,os,numpy as np
def load(p):
    if p.endswith('.glb'):
        b=open(p,'rb').read();off=12;js=None;bin_=None
        while off<len(b):
            l,t=struct.unpack('<II',b[off:off+8]);c=b[off+8:off+8+l];off+=8+l
            if t==0x4E4F534A:js=json.loads(c)
            elif t==0x004E4942:bin_=c
        return js,bin_
    js=json.load(open(p));u=js['buffers'][0].get('uri');return js,open(os.path.join(os.path.dirname(p),u),'rb').read() if u else None
def mat(n):
    if 'matrix' in n:return np.array(n['matrix']).reshape(4,4).T
    t=np.array(n.get('translation',[0,0,0]));q=n.get('rotation',[0,0,0,1]);s=n.get('scale',[1,1,1])
    x,y,z,w=q;R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    M=np.eye(4);M[:3,:3]=R*np.array(s);M[:3,3]=t;return M
def run(p):
    js,_=load(p);nodes=js['nodes'];acc=js['accessors'];out=[]
    def walk(i,M,path):
        n=nodes[i];M2=M@mat(n);nm=n.get('name','node%d'%i)
        if 'mesh' in n:
            mn=np.full(3,1e9);mx=np.full(3,-1e9);tris=0;mats=set()
            for pr in js['meshes'][n['mesh']]['primitives']:
                a=acc[pr['attributes']['POSITION']]
                if 'min' not in a:continue
                lo,hi=np.array(a['min']),np.array(a['max'])
                for c in range(8):
                    v=np.array([hi[0] if c&1 else lo[0],hi[1] if c&2 else lo[1],hi[2] if c&4 else lo[2],1.0]);w=(M2@v)[:3];mn=np.minimum(mn,w);mx=np.maximum(mx,w)
                if 'indices' in pr:tris+=acc[pr['indices']]['count']//3
                if 'material' in pr:mats.add(js.get('materials',[])[pr['material']].get('name','m%d'%pr['material']))
            out.append(dict(name=nm,path='/'.join(path+[nm]),min=mn.tolist(),max=mx.tolist(),tris=tris,mats=sorted(mats)))
        for c in n.get('children',[]):walk(c,M2,path+[nm])
    sc=js['scenes'][js.get('scene',0)]['nodes']
    for r in sc:walk(r,np.eye(4),[])
    return out
if __name__=='__main__':
    o=run(sys.argv[1])
    if len(sys.argv)>2:json.dump(o,open(sys.argv[2],'w'))
    for r in o:print(r['name'],[round(v*1000) for v in r['min']],[round(v*1000) for v in r['max']],r['tris'],r['mats'])
