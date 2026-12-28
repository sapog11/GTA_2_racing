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
PANEL=('terasa','brezno','nestemice','mojzir','dobetice')
r1=lambda v:round(float(v),1)
ri=lambda v:int(round(float(v)))
def polys(g):
    if g.is_empty:return[]
    if g.geom_type=='Polygon':return[g]
    return[p for q in getattr(g,'geoms',[]) for p in polys(q)]
def fit(P,free):
    """jedna skupina domů: p' = c + A(p-c) + t, co nejblíž skutečnosti, celá uvnitř volné plochy (bez vozovky a chodníku)"""
    U=unary_union([p.buffer(1.5,join_style=2) for p in P]);pts=[]
    for g in polys(U):
        e=g.simplify(6).exterior;pts+=[e.interpolate(d).coords[0] for d in np.arange(0,e.length,34)]+list(e.coords[:-1])
    pts=np.array(pts);c=np.array(U.centroid.coords[0]);bd=free.boundary
    def tr(x,q):A=np.array([[x[0],x[1]],[x[2],x[3]]]);return c+(q-c)@A.T+x[4:]*100
    def con(x):return np.array([(1 if free.contains(Point(p)) else -1)*bd.distance(Point(p)) for p in tr(x,pts)])/100
    I=np.array([1,0,0,1,0,0.])
    if con(I).min()>=-.01:return (lambda q:np.array(q)),1,0
    f=lambda x:4*((x[0]-1)**2+(x[3]-1)**2)+6*(x[0]-x[3])**2+9*(x[1]**2+x[2]**2)+.6*(x[4]**2+x[5]**2)
    best=None
    for s0 in(.95,.85,.72):
        s=minimize(f,[s0,0,0,s0,0,0],constraints={'type':'ineq','fun':con},method='SLSQP',options={'maxiter':80,'ftol':1e-5})
        if con(s.x).min()>-.03 and min(s.x[0],s.x[3])>.55 and(best is None or s.fun<best.fun):best=s
    if best is None:return None,0,0
    x=best.x;return (lambda q:tr(x,np.array(q))),round(float((x[0]+x[3])/2),2),round(float(np.hypot(*x[4:])*100))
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
    S=fn if isinstance(fn,dict) else json.load(open(fn));H=S['houses'];P=[set_precision(Polygon(h['p']).buffer(0),.1) for h in H];reg0=Polygon(S['region']).buffer(0)
    ok=[max(polys(p),key=lambda q:q.area) if polys(p) else None for p in P];H=[h for h,p in zip(H,ok) if p is not None and p.area>300];P=[p for p in ok if p is not None and p.area>300]
    asph=unary_union([LineString(l).buffer(w*T/2,cap_style=2) for w,l in S['roads']]);free=reg0.difference(asph.buffer(S.get('walk',WALKW)))
    WMIN=S.get('walk',WALKW);FREE={}
    fr=lambda w:FREE.setdefault(w,reg0.difference(asph.buffer(w)))
    # skupiny domů, které se dotýkají
    grp=[];left=set(range(len(P)))
    while left:
        st=[left.pop()];g=list(st)
        while st:
            a=st.pop()
            for b in [b for b in left if P[b].distance(P[a])<4]:left.discard(b);st.append(b);g.append(b)
        grp.append(g)
    keep=[];placed=[];todo=sorted(grp,key=lambda g:-sum(P[i].area for i in g));wd2=free.buffer(8)
    def put(g,w=None):
        a=fit([P[i] for i in g],fr(w) if w else free)
        if not w and(a[0] is None or a[1]<.76):
            b=fit([P[i] for i in g],wd2)
            if b[0] is not None:a=b
        return a
    # prostor před domem: zkouší se největší odstup od vozovky, který dům skoro nezmenší a nikam daleko neposune
    def steps(g):
        n=S.get('d');A=sum(P[i].area for i in g);w=[80,64,50,38] if n in PANEL and A>2500 else [38,32] if n in(None,'centrum') else [74,60,48,38,30] if len(g)<4 and A<14000 else [48,38,30]
        return [x for x in w if x>WMIN] if S.get('walk')!=12 else []
    def wide(g,done):
        base=None
        for w in steps(g):
            a=put(g,w)
            if a[0] is None or a[1]<.88 or a[2]>70:continue
            if clash(U_(g,a[0]),done):continue
            return a
        return put(g)
    U_=lambda g,mv:unary_union([Polygon(mv(np.array(P[i].exterior.coords))).buffer(0) for i in g])
    clash=lambda U,done:any(U.intersection(d[3]).area>.01*U.area for d in done)
    done=[]
    while todo:
        g=todo.pop(0);mv,sc,sh=wide(g,done)
        if mv is None:print('  vynecháno',[H[i].get('n') or (H[i].get('s'),H[i].get('o')) for i in g][:6],round(sum(P[i].area for i in g)));continue
        U=unary_union([Polygon(mv(np.array(P[i].exterior.coords))).buffer(0) for i in g]);hit=[k for k,d in enumerate(done) if U.intersection(d[3]).area>.01*U.area]
        if hit:# po přimknutí se skupiny překryly -> posunout společně
            m=g+[i for k in hit for i in done[k][0]];b=put(m)
            if b[0] is not None:
                done=[d for k,d in enumerate(done) if k not in hit];todo.insert(0,m) if any(unary_union([Polygon(b[0](np.array(P[i].exterior.coords))).buffer(0) for i in m]).intersection(d[3]).area>50 for d in done) else done.append((m,b[0],b[1],unary_union([Polygon(b[0](np.array(P[i].exterior.coords))).buffer(0) for i in m]),b[2]));continue
            print('  překryv',[(H[i].get('s'),H[i].get('o')) for i in g][:4]);continue
        done.append((g,mv,sc,U,sh))
    for g,mv,sc,U,sh in done:
        q=[Polygon(mv(np.array(P[i].exterior.coords))).buffer(0) for i in g]
        if len(g)>1 or U.area>9000:print('  skupina',len(g),'měřítko',sc,'posun',sh)
        try:q=list(coverage_simplify(q,5)) if len(q)>1 else [q[0].simplify(4)]
        except Exception as e:print('cov',e);q=[p.simplify(2.5) for p in q]
        for i,p in zip(g,q):
            pp=polys(p.buffer(-1.6,join_style=2).buffer(1.6,join_style=2))
            if pp:keep.append((H[i],max(pp,key=lambda q:q.area)))
    H=[h for h,_ in keep];P=[p for _,p in keep]
    allu=unary_union([p.buffer(1.2,join_style=2) for p in P]);roads=[(LineString(l),w) for w,l in S['roads'] if len(l)>1]
    out=[]
    for i,h in enumerate(H):
        p=P[i]
        if p.area<250:continue
        small=h['b'] in('garage','garages') or(not h.get('o') and h['b']=='yes' and(p.area<5200 or not S.get('d')))
        lv=h['lv'] or(1 if small else 0)
        if S.get('d') in PANEL and not lv and not small and h['b'] in('yes','apartments','residential'):lv=8 if p.area>(8200 if S['d']=='brezno' else 6000 if S['d']!='terasa' else 5000) else 2
        if S.get('d') in('predlice','trmice') and h['b'] in('yes','ruins') and p.area>9500:h['b']='industrial';lv=lv or 2
        if not lv:# bez údaje: průměr sousedů
            nb=[H[j]['lv'] for j in range(len(H)) if j!=i and H[j]['lv'] and P[j].distance(p)<3];lv=round(sum(nb)/len(nb)) if nb else 3
        mr=p.minimum_rotated_rectangle;c=list(mr.exterior.coords);wd=min(math.dist(c[0],c[1]),math.dist(c[1],c[2]));ch=h['b']=='church'
        h['flat']=not ch and not small and(lv>=7 or wd>125 and not S.get('sikma') or S.get('d') in PANEL and lv>3 or h['b'] in('commercial','retail','industrial','warehouse','transportation','parking'));h['ch']=ch
        if ch:lv=4
        if h['flat'] and lv<2:lv=2
        if lv>=7 and wd<60 and p.area<2500:lv=6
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
                d=min([r.distance(m)-w*T/2 for r,w in roads]or[9e9]);out2=Point(m.x+n[0]*40,m.y+n[1]*40)
                k='s' if d<95 and min(r.distance(out2)-w*T/2 for r,w in roads)<d-15 else 'y'
                if k=='s' and allu.contains(Point(m.x+n[0]*12,m.y+n[1]*12)):k='y'
                parts.append((s,k,0))
            for s,k,h0 in parts:
                q=list(s.coords);q=[q[0],q[-1]]
                if (q[1][0]-q[0][0])*(b[0]-a[0])+(q[1][1]-q[0][1])*(b[1]-a[1])<0:q=q[::-1]
                E.append([q[0],q[1],k,h0])
                if k=='s' and s.length>24:st.append((s.length,q))
        st=[q for _,q in sorted(st,key=lambda z:-z[0])];R=None;fc=[];gb=[]
        if not h['small'] and not h['flat']:
            if not st:# dům ve dvoře: hřeben podél nejdelší hrany
                e=max(E,key=lambda e:math.dist(e[0],e[1]));st=[(e[0],e[1])]
            if S.get('sikma'):# valba do všech čtyř stran
                q=list(p.minimum_rotated_rectangle.exterior.coords);st=sorted([(q[k],q[k+1]) for k in range(4)],key=lambda e:-math.dist(*e))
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
        if h['b'] in('civic','commercial','retail'):o['civ']=1
        if h['flat']:o['flat']=1
        if h['ch']:o['church']=1
        if h.get('n'):o['n']=h['n']
        if fc:o['r']=fc
        if gb:o['g']=gb
        out.append(o)
    U=unary_union([P[i] for i in range(len(H)) if 'H' in H[i]]);reg=reg0;tl=[]
    core=free.buffer(-20 if S.get('d') in(None,'centrum') else -4)
    old=set(map(tuple,S.get('keep',[])))
    x0,y0,x1,y1=reg.bounds
    for ty in range(int(y0//T),int(y1//T)+1):
        for tx in range(int(x0//T),int(x1//T)+1):
            q=box(tx*T,ty*T,tx*T+T,ty*T+T);c=q.centroid
            if q.intersection(reg).area<.5*T*T:continue
            if min([r.distance(c)-w*T/2 for r,w in roads]or[9e9])<S.get('road',4):tl.append([tx,ty,0]);continue # vozovka
            cov=q.intersection(U).area/T/T;tl.append([tx,ty,2 if cov>.55 else 3 if (cov<.04 and core.contains(q) if S.get('d') in(None,'centrum') else cov<.4 and core.contains(c)) and not S.get('paved') else 1])
    d={'n':S['name'],'d':S.get('d',''),'g':[r1(v) for p in S['region'] for v in p],'t':tl,'h':out};print(S['name'],'domů',len(out),'dlaždic',len(tl),{k:sum(t[2]==k for t in tl) for k in range(4)});return d
def pack(D):
    # mimo historické jádro stačí celé px (16 cm): menší soubor
    # dlaždice po řádcích: [y,x0,"0112…"]
    for d in D:
        o=[]
        for x,y,k in sorted(d['t'],key=lambda q:(q[1],q[0])):
            if o and o[-1][0]==y and o[-1][1]+len(o[-1][2])==x:o[-1][2]+=str(k)
            else:o.append([y,x,str(k)])
        d['t']=o
    R=lambda v:int(round(v))
    for d in D:
        if not d['d']:continue
        d['g']=[R(v) for v in d['g']]
        for h in d['h']:
            h['p']=[R(v) for v in h['p']];h['e']=[[R(v) for v in e[:4]]+e[4:] for e in h['e']];h['e']=[e for e in h['e'] if e[:2]!=e[2:4]]
            for k in 'xywh':h[k]=R(h[k])
            h['x']-=1;h['y']-=1;h['w']+=2;h['h']+=2
            for f in h.get('r',[]):f[0]=[v if i%3==2 else R(v) for i,v in enumerate(f[0])]
    return D
if __name__=='__main__':
    from multiprocessing import Pool
    with Pool(min(4,os.cpu_count())) as q:D=q.map(build,sorted(glob.glob(HERE+'/blocks/*.json')),1)
    pack(D)
    s='/* vygenerováno: tools/blocks.py; data © OpenStreetMap contributors (ODbL) */\nwindow.BLOCKS='+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\n'
    open(HERE+'/../public/map/blocks.js','w').write(s);print(len(s),'B')
