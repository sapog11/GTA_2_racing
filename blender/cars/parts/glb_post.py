import json,struct,sys
src,dst=sys.argv[1],sys.argv[2]
b=open(src,'rb').read();L=struct.unpack('<I',b[12:16])[0];g=json.loads(b[20:20+L]);o0=20+L+8;BL=struct.unpack('<I',b[20+L:24+L])[0];BIN=b[o0:o0+BL]
for m in g['materials']:m.pop('extensions',None)
g['extensionsUsed']=[e for e in g.get('extensionsUsed',[]) if e!='KHR_materials_specular'] or None
if g['extensionsUsed'] is None:g.pop('extensionsUsed')
# dedupe textures by image bytes
def imgbytes(i):
  bv=g['bufferViews'][g['images'][i]['bufferView']];return BIN[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']]
seen={};tmap={}
for ti,t in enumerate(g['textures']):
  key=(imgbytes(t['source']),t.get('sampler'))
  tmap[ti]=seen.setdefault(key,ti)
def fix(x):
  if isinstance(x,dict):
    for k,v in x.items():
      if k.endswith('Texture') and isinstance(v,dict) and 'index' in v:v['index']=tmap[v['index']]
      else:fix(v)
  elif isinstance(x,list):
    for v in x:fix(v)
fix(g['materials'])
used=sorted(set(tmap.values()));tre={o:n for n,o in enumerate(used)}
g['textures']=[g['textures'][i] for i in used]
for m in g['materials']:
  def rf(x):
    if isinstance(x,dict):
      for k,v in x.items():
        if k.endswith('Texture') and isinstance(v,dict) and 'index' in v:v['index']=tre[v['index']]
        else:rf(v)
  rf(m)
uimg=sorted(set(t['source'] for t in g['textures']));ire={o:n for n,o in enumerate(uimg)}
for t in g['textures']:t['source']=ire[t['source']]
g['images']=[g['images'][i] for i in uimg]
# repack: keep bufferViews referenced by accessors or images
ref=set(a['bufferView'] for a in g['accessors'] if 'bufferView' in a)|set(i['bufferView'] for i in g['images'])
bmap={};nbv=[];chunks=[];off=0
for k,bv in enumerate(g['bufferViews']):
  if k not in ref:continue
  d=BIN[bv.get('byteOffset',0):bv.get('byteOffset',0)+bv['byteLength']]
  while off%4:chunks.append(b'\0');off+=1
  nb=dict(bv);nb['byteOffset']=off;bmap[k]=len(nbv);nbv.append(nb);chunks.append(d);off+=len(d)
for a in g['accessors']:
  if 'bufferView' in a:a['bufferView']=bmap[a['bufferView']]
for i in g['images']:i['bufferView']=bmap[i['bufferView']]
g['bufferViews']=nbv;nbin=b''.join(chunks)
while len(nbin)%4:nbin+=b'\0'
g['buffers']=[{'byteLength':len(nbin)}]
js=json.dumps(g,separators=(',',':')).encode()
while len(js)%4:js+=b' '
open(dst,'wb').write(struct.pack('<III',0x46546C67,2,28+len(js)+len(nbin))+struct.pack('<II',len(js),0x4E4F534A)+js+struct.pack('<II',len(nbin),0x004E4942)+nbin)
print('images',len(g['images']),'size',28+len(js)+len(nbin))
