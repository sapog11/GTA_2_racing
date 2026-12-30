"""KHR_mesh_quantization: int16 positions, int8 normals, uint16 uv. python quant.py in.glb out.glb"""
import sys,json,struct,numpy as np
a=open(sys.argv[1],'rb').read(); jl=struct.unpack('<I',a[12:16])[0]; J=json.loads(a[20:20+jl]); B=a[20+jl+8:]
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def rd(i):
    A=J['accessors'][i]; v=J['bufferViews'][A['bufferView']]; n=NC[A['type']]; o=v.get('byteOffset',0)+A.get('byteOffset',0); return np.frombuffer(B,CT[A['componentType']],A['count']*n,o).reshape(-1,n)
out=bytearray(); V=[]; AC=[]
def add(arr,ct,ty,norm=False,tgt=34962,mm=False,stride=None):
    global out
    while len(out)%4: out+=b'\0'
    v={'buffer':0,'byteOffset':len(out),'byteLength':arr.nbytes,'target':tgt}
    if stride: v['byteStride']=stride
    out+=arr.tobytes(); V.append(v); A={'bufferView':len(V)-1,'componentType':ct,'count':len(arr),'type':ty}
    if norm: A['normalized']=True
    if mm: A['min']=[int(x) for x in arr.min(0)[:3]]; A['max']=[int(x) for x in arr.max(0)[:3]]
    AC.append(A); return len(AC)-1
pad=lambda x,t:np.hstack([x,np.zeros((len(x),1))]).astype(t)
S=[]
for m in J['meshes']:
    k=max(np.abs(rd(p['attributes']['POSITION'])).max() for p in m['primitives']); S.append(float(k))
    for p in m['primitives']:
        at=p['attributes']; q={}
        for n,i in at.items():
            d=rd(i)
            if n=='POSITION': q[n]=add(pad(np.round(d/k*32767),np.int16),5122,'VEC3',True,mm=True,stride=8)
            elif n=='NORMAL': q[n]=add(pad(np.round(d*127),np.int8),5120,'VEC3',True,stride=4)
            elif n.startswith('TEXCOORD') and d.dtype==np.float32 and d.min()>=0 and d.max()<=1: q[n]=add(np.round(d*65535).astype(np.uint16),5123,'VEC2',True)
            elif n.startswith('COLOR'):
                f=d/np.iinfo(d.dtype).max if d.dtype!=np.float32 else d
                if f.shape[1]==3: f=np.hstack([f,np.ones((len(f),1))])
                q[n]=add(np.round(f*255).astype(np.uint8),5121,'VEC4',True)
        p['attributes']=q
        if 'indices' in p: I=rd(p['indices']); mx=I.max(); p['indices']=add(I.astype(np.uint16 if mx<65535 else np.uint32),5123 if mx<65535 else 5125,'SCALAR',tgt=34963)
for n in J['nodes']:
    if 'mesh' in n: k=S[n['mesh']]; s=n.get('scale',[1,1,1]); n['scale']=[x*k for x in s]
for im in J.get('images',[]):
    v=J['bufferViews'][im['bufferView']]; o=v.get('byteOffset',0)
    while len(out)%4: out+=b'\0'
    V.append({'buffer':0,'byteOffset':len(out),'byteLength':v['byteLength']}); out+=B[o:o+v['byteLength']]; im['bufferView']=len(V)-1
while len(out)%4: out+=b'\0'
J['accessors']=AC; J['bufferViews']=V; J['buffers']=[{'byteLength':len(out)}]
for k in('extensionsUsed','extensionsRequired'): J[k]=sorted(set(J.get(k,[]))|{'KHR_mesh_quantization'})
j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-len(j)%4)
open(sys.argv[2],'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(out))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(out),b'BIN\0')+out); print(sys.argv[2],len(a),'->',28+len(j)+len(out))
