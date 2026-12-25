#!/usr/bin/env python3
"""Skutečné domy z OpenStreetMap -> public/map/blocks.js (potřebuje shapely, scipy, numpy).
Vstup: tools/blocks/*.json (obrysy, patra, adresy, okolní silnice hry). Silnice ve hře jsou širší než skutečné,
proto se celý blok lineárně přimkne dovnitř tak, aby u všech ulic zbyl chodník WALKW."""
import json,glob,math,os
import numpy as np
from scipy.optimize import minimize
from shapely.geometry import Polygon,LineString,Point,MultiPolygon,box
from shapely.ops import unary_union
from shapely import coverage_simplify,set_precision
HERE=os.path.dirname(os.path.abspath(__file__));T=60;WALKW=27;FL=38
r1=lambda v:round(float(v),1)
def polys(g):
    if g.is_empty:return[]
    if g.geom_type=='Polygon':return[g]
    return[p for q in getattr(g,'geoms',[]) for p in polys(q)]
def fit(P,roads,reg):
    """p' = c + A(p-c) + t ; maximalizuje plochu, drží odstup od silnic, tlumí zkosení"""
    pts=np.array(unary_union(P).convex_hull.exterior.coords[:-1]);c=pts.mean(0);C=[]
    for w,l in roads:
        for a,b in zip(l,l[1:]):
            a,b=np.array(a),np.array(b);L=np.hypot(*(b-a))
            if L<40:continue
            n=np.array([-(b-a)[1],(b-a)[0]])/L
            if n@(c-a)<0:n=-n
            if n@(c-a)>700 or not LineString([a,b]).distance(Polygon(reg).exterior)<12:continue
            C.append((n,n@a+w*T/2+WALKW))
    N=np.array([q[0] for q in C]);D=np.array([q[1] for q in C])
    def tr(x):A=np.array([[x[0],x[1]],[x[2],x[3]]]);return c+(pts-c)@A.T+x[4:]*100
    f=lambda x:-(x[0]*x[3]-x[1]*x[2])+3*(x[1]+x[2])**2+1.2*(x[0]-x[3])**2+3*(x[1]-x[2])**2
    # silnice je zakřivená: omezení platí jen pro body poblíž daného úseku -> kontrola přes skutečnou vzdálenost
    R=[(LineString(l),w*T/2+WALKW) for w,l in roads]
    def con(x):q=tr(x);return np.array([min(l.distance(Point(p))-m for l,m in R) for p in q])/100
    s=minimize(f,[.7,0,0,.7,0,0],constraints={'type':'ineq','fun':con},method='SLSQP',options={'maxiter':300})
    A=s.x[:4].reshape(2,2);print('fit',s.success,A.round(3).tolist(),(s.x[4:]*100).round(1),'min odstup',round(con(s.x).min()*100,1))
    return lambda p:(c+(np.array(p)-c)@A.T+s.x[4:]*100)
def roof(P,streets,lv,H):
    """valby nad uličními hranami; vrací [(polygon, normála roviny, (bod,normála))] a funkci výšky"""
    pl=[]
    for a,b in streets:
        a,b=np.array(a),np.array(b);L=np.hypot(*(b-a));n=np.array([-(b-a)[1],(b-a)[0]])/L
        if n@(np.array(P.centroid.coords[0])-a)<0:n=-n
        if any(n@q[1]>.985 for q in pl):continue
        pl.append((a,n))
    if not pl:return None
    a,n=pl[0];d=sorted((np.array(P.exterior.coords)-a)@n);D=d[int(len(d)*.8)]
    if len(pl)==1:pl.append((a+n*D,-n))
    ins=min(D/2,46);sl=.8 if lv<5 else .7;cap=ins*sl
    big=3e5;out=[]
    def half(p,n):# polorovina n·(x-p)>=0
        t=np.array([-n[1],n[0]]);return Polygon([p-t*big,p+t*big,p+t*big+n*big,p-t*big+n*big])
    for i,(p,n) in enumerate(pl):
        g=P.intersection(half(p+n*ins,-n))
        for j,(q,m) in enumerate(pl):
            if j==i:continue
            k=n-m;K=np.hypot(*k)
            if K<.02:continue
            # n·(x-p) <= m·(x-q)
            c=(n@p-m@q)/K;k=k/K;g=g.intersection(half(k*c,-k))
        out+=[(q,p,n,sl) for q in polys(g) if q.area>4]
    g=P
    for p,n in pl:g=g.intersection(half(p+n*ins,n))
    out+=[(q,None,None,cap) for q in polys(g) if q.area>4]
    hf=lambda x:min([cap]+[max(-6,(np.array(x)-p)@n*sl) for p,n in pl])
    return out,hf
def build(fn):
    S=json.load(open(fn));H=S['houses'];P=[set_precision(Polygon(h['p']).buffer(0),.1) for h in H];mv=fit(P,S['roads'],S['region'])
    P=[Polygon(mv(np.array(p.exterior.coords))) for p in P]
    try:P=list(coverage_simplify(P,5))
    except Exception as e:print('cov',e);P=[p.simplify(2.5) for p in P]
    P=[max(polys(p.buffer(0)),key=lambda q:q.area) for p in P]
    allu=unary_union([p.buffer(1.2,join_style=2) for p in P]);roads=[(LineString(l),w) for w,l in S['roads']]
    out=[]
    for i,h in enumerate(H):
        p=P[i]
        if p.area<250:continue
        small=h['b'] in('garage','garages') or(not h.get('o') and h['b']=='yes')
        lv=h['lv'] or(1 if small else 0)
        if not lv:# bez údaje: průměr sousedů
            nb=[H[j]['lv'] for j in range(len(H)) if j!=i and H[j]['lv'] and P[j].distance(p)<3];lv=round(sum(nb)/len(nb)) if nb else 3
        h['L']=lv;h['H']=(26 if small else lv*FL+4);h['small']=small
    for i,h in enumerate(H):
        p=P[i]
        if 'H' not in h:continue
        co=list(p.exterior.coords)
        if not p.exterior.is_ccw:co=co[::-1]
        nb=[(P[j].buffer(1.6,join_style=2),H[j]) for j in range(len(H)) if j!=i and 'H' in H[j] and P[j].distance(p)<3]
        E=[];st=[]
        for a,b in zip(co,co[1:]):
            L=math.dist(a,b)
            if L<1.2:continue
            seg=LineString([a,b]);parts=[];rest=seg
            for g,q in nb:
                x=rest.intersection(g)
                for s in ([x] if x.geom_type=='LineString' else getattr(x,'geoms',[])):
                    if s.geom_type=='LineString' and s.length>(1.5 if L<9 else 5):parts.append((s,'p',q['H']));rest=rest.difference(s.buffer(.05))
            for s in ([rest] if rest.geom_type=='LineString' else getattr(rest,'geoms',[])):
                if s.length<1:continue
                m=s.interpolate(.5,normalized=True);n=((b[1]-a[1])/L,-(b[0]-a[0])/L)
                d=min(r.distance(m)-w*T/2 for r,w in roads);out2=Point(m.x+n[0]*40,m.y+n[1]*40)
                k='s' if d<95 and min(r.distance(out2)-w*T/2 for r,w in roads)<d-15 else 'y'
                if k=='s' and allu.contains(Point(m.x+n[0]*12,m.y+n[1]*12)):k='y'
                parts.append((s,k,0))
            for s,k,h0 in parts:
                q=list(s.coords);q=[q[0],q[-1]]
                if (q[1][0]-q[0][0])*(b[0]-a[0])+(q[1][1]-q[0][1])*(b[1]-a[1])<0:q=q[::-1]
                E.append([q[0],q[1],k,h0])
                if k=='s' and s.length>24:st.append((s.length,q))
        st=[q for _,q in sorted(st,key=lambda z:-z[0])];R=None;fc=[];gb=[]
        if not h['small']:
            if not st:# dům ve dvoře: hřeben podél nejdelší hrany
                e=max(E,key=lambda e:math.dist(e[0],e[1]));st=[(e[0],e[1])]
            ov=p.buffer(3.6,join_style=2)
            for g,_ in nb:ov=ov.difference(g.buffer(-1.6,join_style=2))
            ov=max(polys(ov),key=lambda q:q.area).union(p);ov=max(polys(ov),key=lambda q:q.area).simplify(.6)
            R=roof(ov,st,h['L'],h['H'])
        if R:
            fac,hf=R
            # rovina je posunutá ven o přesah: srovnat tak, aby okraj byl o kousek níž než římsa
            for q,pp,n,sl in fac:
                c=list(q.exterior.coords)[:-1]
                z=[r1(((np.array(x)-pp)@n*sl) if n is not None else sl) for x in c]
                fc.append([[v for x,zz in zip(c,z) for v in(r1(x[0]),r1(x[1]),zz)],None if n is None else [round(float(n[0]),3),round(float(n[1]),3)]])
            for e in E:# štíty: stěna nad římsou až po střechu
                L=math.dist(e[0],e[1]);N=max(2,int(L/3));q=[(t/N,hf((e[0][0]+(e[1][0]-e[0][0])*t/N,e[0][1]+(e[1][1]-e[0][1])*t/N))) for t in range(N+1)]
                if max(z for _,z in q)<3:continue
                l=[z for z in LineString([(t*L,z) for t,z in q]).simplify(.4).coords];gb.append([r1(e[0][0]),r1(e[0][1]),r1(e[1][0]),r1(e[1][1]),[[r1(t),r1(max(0,z))] for t,z in l]])
        b=p.bounds;o={'x':r1(b[0]),'y':r1(b[1]),'w':r1(b[2]-b[0]),'h':r1(b[3]-b[1]),'H':h['H'],'lv':h['L'],'p':[r1(v) for q in co[:-1] for v in q],'e':[[r1(e[0][0]),r1(e[0][1]),r1(e[1][0]),r1(e[1][1]),e[2],e[3]] for e in E]}
        if h.get('o'):o['s'],o['o'],o['c']=h['s'],h['o'],h.get('c')
        if h['small']:o['small']=1
        if h['b']=='civic':o['civ']=1
        if fc:o['r']=fc
        if gb:o['g']=gb
        out.append(o)
    U=unary_union([P[i] for i in range(len(H)) if 'H' in H[i]]);reg=Polygon(S['region']);tl=[]
    core=polys(U.buffer(45,join_style=2).buffer(-45,join_style=2));core=max(core,key=lambda q:q.area);core=Polygon(core.exterior)
    x0,y0,x1,y1=reg.bounds
    for ty in range(int(y0//T),int(y1//T)+1):
        for tx in range(int(x0//T),int(x1//T)+1):
            q=box(tx*T,ty*T,tx*T+T,ty*T+T);c=q.centroid
            if q.intersection(reg).area<.5*T*T:continue
            if min(r.distance(c)-w*T/2 for r,w in roads)<4:tl.append([tx,ty,0]);continue # vozovka
            cov=q.intersection(U).area/T/T;tl.append([tx,ty,2 if cov>.55 else 3 if cov<.04 and core.contains(q) else 1])
    d={'n':S['name'],'g':[r1(v) for p in S['region'] for v in p],'t':tl,'h':out};print(S['name'],'domů',len(out),'dlaždic',len(tl),{k:sum(t[2]==k for t in tl) for k in range(4)});return d
if __name__=='__main__':
    D=[build(f) for f in sorted(glob.glob(HERE+'/blocks/*.json'))]
    s='/* vygenerováno: tools/blocks.py; data © OpenStreetMap contributors (ODbL) */\nwindow.BLOCKS='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'
    open(HERE+'/../public/map/blocks.js','w').write(s);print(len(s),'B')
