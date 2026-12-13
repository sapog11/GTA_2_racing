import math,json
def rr(x0,y0,x1,y1,r=12):
    pts=[]
    for cx,cy,a0 in((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)):
        for i in range(7):
            a=math.radians(a0+90*i/6);pts.append([round(cx+r*math.cos(a)),round(cy+r*math.sin(a))])
    return pts
def circ(cx,cy,r,n=36):return [[round(cx+r*math.cos(2*math.pi*i/n)),round(cy+r*math.sin(2*math.pi*i/n))] for i in range(n)]
def rect(x0,y0,x1,y1):return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
def pair(f):return [f(1),f(-1)]
def P(id,t,n,car,loops,note,sym=True):
    d=dict(id=id,t=t,n=n,car=car,loops=loops,note=note)
    if sym:d['sym']=1;d['axis']=0
    return d
