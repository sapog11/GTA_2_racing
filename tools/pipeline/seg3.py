import numpy as np,json,sys,math
from PIL import Image,ImageDraw
from scipy import ndimage as ndi
from gen import dp
def sc(id):
    d=json.load(open(f'{id}_an.json'));return d['mm'],d['sz']
def kview(view,sz):
    dims={'side':(sz[2],sz[1]),'top':(sz[0],sz[2]),'front':(sz[0],sz[1]),'rear':(sz[0],sz[1])}[view]
    return min(2400/dims[0],1700/dims[1])*0.9
def tomm(view,s,mm,sz,px,py):
    L=sz[2]*mm;H=sz[1]*mm
    if view=='side':return (L/2-(px-1200)*s, H/2+(850-py)*s)
    return ((px-1200)*s, H/2+(850-py)*s)
def outline(m,x0,y0,tol):
    up=[];lo=[]
    for cx in range(m.shape[1]):
        col=np.nonzero(m[:,cx])[0]
        if len(col):up.append((x0+cx,y0+col[0]));lo.append((x0+cx,y0+col[-1]))
    return dp(up,tol)+dp(lo[::-1],tol)
def extract(id,view):
    mm,sz=sc(id);k=kview(view,sz);s=mm/k
    im=np.asarray(Image.open(f'{id}_col_{view}.png').convert('RGB')).astype(float)
    sil=im.min(axis=2)<235
    sil=ndi.binary_fill_holes(sil)
    ys_,xs_=np.nonzero(sil);ty,by=ys_.min(),ys_.max();band=np.zeros_like(sil);band[int(ty+0.52*(by-ty)):int(ty+0.60*(by-ty)),:]=True
    bm=sil&band;paint=np.median(im[bm],axis=0);pm=float(np.median(im[bm].max(axis=1)))
    thr=50 if pm>90 else max(6,0.4*pm);dthr=95 if pm>90 else max(30,2.2*pm)
    dist=np.sqrt(((im-paint)**2).sum(axis=2))
    dark=(im.max(axis=2)<thr)&sil
    res=[]
    if view=='side':
        op=ndi.binary_opening(dark,structure=np.ones((31,31)))
        rec=ndi.binary_dilation(op,structure=np.ones((33,33)))&dark
        lab,n=ndi.label(rec)
        for i,sl in enumerate(ndi.find_objects(lab),1):
            m=lab[sl]==i;a=int(m.sum())
            if a<8000:continue
            pts=outline(m,sl[1].start,sl[0].start,3)
            res.append(dict(kind='dark',a=a,poly=[[round(v) for v in tomm(view,s,mm,sz,x,y)] for x,y in pts]))
    npaint=(dist>dthr)&sil
    npaint=ndi.binary_opening(npaint,structure=np.ones((3,3)))
    lab,n=ndi.label(ndi.binary_closing(npaint,structure=np.ones((7,7))))
    for i,sl in enumerate(ndi.find_objects(lab),1):
        m=lab[sl]==i;a=int(m.sum())
        if a<500 or a>0.5*sil.sum():continue
        pts=outline(m,sl[1].start,sl[0].start,3)
        res.append(dict(kind='np',a=a,poly=[[round(v) for v in tomm(view,s,mm,sz,x,y)] for x,y in pts]))
    return res,(s,mm,sz)
if __name__=='__main__':
    id=sys.argv[1];out={}
    for view in('side','front','rear'):
        r,_=extract(id,view);out[view]=r
        print(view,len(r))
        for c in r:
            xs=[p[0] for p in c['poly']];ys=[p[1] for p in c['poly']]
            if c['kind']=='dark' or c['a']>1500:print(' ',c['kind'],c['a'],'x',min(xs),max(xs),'y',min(ys),max(ys))
    json.dump(out,open(f'{id}_seg.json','w'))
