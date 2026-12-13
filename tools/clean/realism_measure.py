"""Measures REALISM_CHECKLIST numbers from GLB vertices (mm): nose profile, hood/roof crown, mirrors, side-glass barrel (from spec)."""
import sys,os,json,math
import numpy as np
sys.path.insert(0,os.path.dirname(__file__))
import meshlib as M
from cars import CARS
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
def pts(c):
    L=CARS[c]['L'] if c in CARS else 4149
    glb=os.path.join(ROOT,'public/models/cars/ai',c+'.glb');T=M.triangles(glb);C=M.to_car(T,L,ref=T)
    V=C.reshape(-1,3);cen=C.mean(axis=1);return L,np.vstack([V,cen])
def run(c):
    L,P=pts(c);z,y,x=P[:,0],P[:,1],P[:,2]
    H=y.max();out={'id':c,'L':round(L),'H':round(H)}
    # nose profile: highest point near axis at distance f from nose
    prof={}
    for f in(50,100,200,300,500):
        m=(abs(x)<80)&(abs(z-f)<25)
        prof[f]=round(float(y[m].max())) if m.any() else None
    out['nose_top_y']=prof
    # front face rake: lowest/frontmost points at axis
    # crown of hood/roof: centre height minus height at |x|=300 and 500
    cr={}
    for lab,f in(('hood',.22*L),('hood2',.30*L),('roof',.50*L),('roof2',.58*L)):
        def top(lo,hi):
            m=(abs(z-f)<30)&(abs(x)>=lo)&(abs(x)<hi);return float(y[m].max()) if m.any() else None
        c0,c3,c5=top(0,60),top(280,330),top(480,530)
        cr[lab]=dict(z=round(f),axis=None if c0 is None else round(c0),x300=None if c3 is None else round(c3),x500=None if c5 is None else round(c5),convex=(c0 is not None and c3 is not None and c0>=c3-2))
    out['crown']=cr
    # mirrors: vertices outside body half width, y 650..1350
    body=np.percentile(abs(x[y<600]),99.5)
    m=(abs(x)>body+15)&(y>650)&(y<1350)&(x>0)
    if m.sum()>20:
        out['mirror']=dict(body_half=round(float(body)),x_out=[round(float(x[m].min())),round(float(x[m].max()))],y=[round(float(y[m].min())),round(float(y[m].max()))],z_from_nose=[round(float(z[m].min())),round(float(z[m].max()))],w=round(float(x[m].max()-x[m].min())),h=round(float(y[m].max()-y[m].min())),d=round(float(z[m].max()-z[m].min())))
    else:out['mirror']=None
    # rear: lowest y points behind rear axle near axis = exhaust/bumper; report rear bumper overhang
    m=(z>L-250)&(abs(x)<700);out['rear_low_y']=round(float(y[m].min())) if m.any() else None
    out['rear_end_z']=round(float(z.max()))
    # tail step: z of rear at y=0.45H vs y=0.75H at axis
    def rz(h):
        mm=(abs(x)<80)&(abs(y-h)<30);return round(float(z[mm].max())) if mm.any() else None
    out['tail_z']={'0.25H':rz(.25*H),'0.45H':rz(.45*H),'0.65H':rz(.65*H),'roof_edge':rz(.9*H)}
    return out
if __name__=='__main__':
    res=[run(c) for c in sys.argv[1:]]
    json.dump(res,open('/tmp/realism.json','w'),indent=1)
    for r in res:print(r['id'],r['nose_top_y'],r['mirror'] and (r['mirror']['w'],r['mirror']['h'],r['mirror']['d']),[ (k,v['convex']) for k,v in r['crown'].items()])
