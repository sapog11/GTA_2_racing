# recolor blood-red pixels in GLB textures to mud brown; repacks the GLB buffer
import sys,json,struct,io
import numpy as np
from PIL import Image
def mud(png_bytes,mime):
    im=Image.open(io.BytesIO(png_bytes));mode=im.mode;a=np.asarray(im.convert('RGB')).astype(np.float32)/255
    r,g,b=a[...,0],a[...,1],a[...,2];mx=a.max(-1);mn=a.min(-1);sat=(mx-mn)/(mx+1e-6)
    m=(r>=mx-1e-6)&(sat>.22)&(r>g*1.22)&(np.abs(g-b)<.13)&(mx<.9)
    k=np.clip((sat-.22)/.15,0,1)*m
    lum=(.3*r+.59*g+.11*b);v=np.clip(lum*1.25+.05,0,1)
    mudc=np.stack([v*.62+.04,v*.5+.03,v*.32+.02],-1)
    out=a*(1-k[...,None])+mudc*k[...,None]
    o=Image.fromarray((out*255).clip(0,255).astype(np.uint8));bio=io.BytesIO()
    o.save(bio,'JPEG' if 'jpeg' in mime else 'PNG',quality=85);return bio.getvalue(),int(m.sum())
for fn in sys.argv[1:]:
    d=open(fn,'rb').read();assert d[:4]==b'glTF'
    jl=struct.unpack('<I',d[12:16])[0];J=json.loads(d[20:20+jl]);bo=20+jl;bl=struct.unpack('<I',d[bo:bo+4])[0];BIN=d[bo+8:bo+8+bl]
    views=[BIN[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']] for v in J['bufferViews']]
    tot=0
    for im in J.get('images',[]):
        if 'bufferView' in im:
            nb,c=mud(views[im['bufferView']],im.get('mimeType','image/png'));views[im['bufferView']]=nb;tot+=c
    nb=b'';
    for i,v in enumerate(J['bufferViews']):
        while len(nb)%4:nb+=b'\0'
        v['byteOffset']=len(nb);v['byteLength']=len(views[i]);nb+=views[i]
    while len(nb)%4:nb+=b'\0'
    J['buffers'][0]['byteLength']=len(nb)
    js=json.dumps(J,separators=(',',':')).encode();js+=b' '*((4-len(js)%4)%4)
    out=b'glTF'+struct.pack('<II',2,12+8+len(js)+8+len(nb))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(nb))+b'BIN\0'+nb
    open(fn,'wb').write(out);print(fn.split('/')[-1],tot)
