import json,math,sys
def dp(pts,tol):
    if len(pts)<3:return pts
    (x0,y0),(x1,y1)=pts[0],pts[-1];dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy) or 1
    mi,md=0,0
    for i in range(1,len(pts)-1):
        d=abs(dy*(pts[i][0]-x0)-dx*(pts[i][1]-y0))/L
        if d>md:mi,md=i,d
    if md>tol:return dp(pts[:mi+1],tol)[:-1]+dp(pts[mi:],tol)
    return [pts[0],pts[-1]]
def metrics(id):
    d=json.load(open(f'{id}_an.json'));mm=d['mm'];T=d['top']
    zs=[(z-d['min'][2])*mm for z in T['zs']];xs=[(x-d['ctr'][0])*mm for x in T['xs']];H=T['h']
    ci=min(range(len(xs)),key=lambda i:abs(xs[i]))
    prof=[(zs[i],H[i][ci]) for i in range(len(zs)) if H[i][ci] is not None]
    # centre column may miss; use max across |x|<60
    prof=[]
    for i in range(len(zs)):
        v=[H[i][j] for j in range(len(xs)) if abs(xs[j])<60 and H[i][j] is not None]
        if v:prof.append((zs[i],max(v)))
    bp=dp(prof,12)
    segs=[]
    for (za,ha),(zb,hb) in zip(bp,bp[1:]):
        segs.append(dict(z0=round(za),h0=round(ha),z1=round(zb),h1=round(hb),ang=round(math.degrees(math.atan2(hb-ha,zb-za)),1),len=round(math.hypot(zb-za,hb-ha))))
    roof=max(prof,key=lambda p:p[1])
    def crown(zt):
        i=min(range(len(zs)),key=lambda i:abs(zs[i]-zt));row=H[i];out={}
        c=[row[j] for j in range(len(xs)) if abs(xs[j])<60 and row[j] is not None]
        if not c:return None
        c=max(c)
        for dx in (200,400,500,600):
            vs=[]
            for s in(-1,1):
                j=min(range(len(xs)),key=lambda j:abs(xs[j]-s*dx))
                if row[j] is not None and abs(xs[j]-s*dx)<30:vs.append(row[j])
            if len(vs)==2:out[dx]=round(c-sum(vs)/2,1)
        return out
    cr=[]
    for sg in segs:
        zm=(sg['z0']+sg['z1'])/2;cr.append((round(zm),crown(zm)))
    S=d['side'];sz_=[(z-d['min'][2])*mm for z in S['zs']];ys=[(y-d['min'][1])*mm for y in S['ys']]
    hw=[]
    for i in range(0,len(sz_),4):
        row=[x for j,x in enumerate(S['x'][i]) if x is not None and ys[j]<850]
        if row:hw.append((round(sz_[i]),round(max(row))))
    allhw=[x for i in range(len(sz_)) for j,x in enumerate(S['x'][i]) if x is not None]
    ip=min(range(len(sz_)),key=lambda i:abs(sz_[i]-roof[0]))
    tum=[(round(ys[j]),round(x)) for j,x in enumerate(S['x'][ip]) if x is not None and j%4==0]
    conv={}
    for nm in('front','rear'):
        o=d[nm];yy=[(y-d['min'][1])*mm for y in o['ys']];res={}
        for yt in(450,550):
            j=min(range(len(yy)),key=lambda j:abs(yy[j]-yt));row=o['z'][j]
            vals={}
            for dx in(0,300,500,700):
                js=[min(range(len(xs)),key=lambda k:abs(xs[k]-s*dx)) for s in(-1,1)]
                v=[row[k] for k in js if row[k] is not None]
                if v:vals[dx]=sum(v)/len(v)
            if 0 in vals:res[yt]={dx:round(abs(vals[dx]-vals[0])) for dx in vals}
        conv[nm]=res
    whl=[dict(n=w['n'],x=round(w['x']),y=round(w['y']),z=round(w['z']),dy=round(w['dy']),dx=round(w['dx'])) for w in d['wheels']]
    return dict(id=id,len=round(d['sz'][2]*mm),wid=round(d['sz'][0]*mm),hgt=round(d['sz'][1]*mm),roof=[round(roof[0]),round(roof[1])],segs=segs,crown=cr,hw=hw,maxhw=round(max(allhw)),tum=tum,conv=conv,wheels=whl)
if __name__=='__main__':
    for id in sys.argv[1:]:
        m=metrics(id);json.dump(m,open(f'{id}_m.json','w'));print(json.dumps(m)[:1500])
