#!/usr/bin/env python3
"""Vesnice a úzké silnice mezi Ústím a Děčínem -> public/map/villages.js (doplněk k usti.js, přidává se až ve hře).
Vstup: src.json.gz (fetch.py) + public/map/usti.js. Spustit: python3 tools/villages/build.py (shapely, scipy, pillow)."""
import json,gzip,math,os,sys,collections,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely.strtree import STRtree
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE+'/..');ROOT=HERE+'/../..'
import blocks as BL
T=60;ROAD,WALK,BUILD,GRASS,WATER,BRIDGE,PLAZA,LOT,FOREST=range(9)
rd=lambda f:(lambda s:json.loads(s[s.index('=')+1:s.rindex(';')]))(open(ROOT+'/public/map/'+f).read())
U=rd('usti.js');B=rd('blocks.js');W,H=U['W'],U['H'];S=json.load(gzip.open(HERE+'/src.json.gz'))
MX=111320*math.cos(math.radians(50.66));P=lambda q:(round((q[1]-13.98)*MX/9.6,2),round((50.80-q[0])*111320/9.6,2))
import base64
tl=np.frombuffer(base64.b64decode(U['tiles']),np.uint8);tiles=np.repeat(tl[0::2],tl[1::2])[:W*H].reshape(H,W).copy();T0=tiles.copy()
XM=1475                      # východně už je Děčín z původní mapy
WID={'primary':2.0,'secondary':1.3,'tertiary':.78,'tertiary_link':.78,'unclassified':.7,'residential':.68,'living_street':.68}   # dlaždice; auto má šířku asi .24
E=U['edges'];old={};seg=set()
for i,e in enumerate(E):
    for k,p in enumerate(e[2]):old.setdefault(tuple(p),[]).append((i,k))
    for a,b in zip(e[2],e[2][1:]):seg|={(tuple(a),tuple(b)),(tuple(b),tuple(a))}
OL=[LineString(e[2]) for e in E];ot=STRtree(OL)
def dup(a,b):
    m=Point((a[0]+b[0])/2,(a[1]+b[1])/2);return OL[ot.nearest(m)].distance(m)<.6 and OL[ot.nearest(Point(a))].distance(Point(a))<.6 and OL[ot.nearest(Point(b))].distance(Point(b))<.6
OP=list(old);op=STRtree([Point(p) for p in OP])
def snap(p):# konec nové silnice na nejbližší bod staré
    if p in old:return p
    q=OP[op.nearest(Point(p))];return q if math.dist(p,q)<4 else p
# ---- nové silnice ----
ins=lambda p:1<p[0]<XM and 1<p[1]<1340
raw=[]
for h,n,br,ow,g in S['roads']:
    q=[];g=[P(x) for x in g];g=[p for i,p in enumerate(g) if not i or p!=g[i-1]]
    for a,b in zip(g,g[1:]):
        if (a,b) in seg or not(ins(a) and ins(b)) or dup(a,b):
            if len(q)>1:raw.append((h,n,ow,q))
            q=[];continue
        q=q or [a];q.append(b)
    if len(q)>1:raw.append((h,n,ow,q))
for r in raw:
    g=r[3]
    for i in(0,-1):
        p=g[i];q=snap(p)
        if q!=p and OL[ot.nearest(Point(p))].distance(Point(p))<.6:g[i]=q
# jen to, co souvisí se starou sítí
par={}
def fd(x):
    while par.setdefault(x,x)!=x:par[x]=par[par[x]];x=par[x]
    return x
for h,n,ow,g in raw:
    for a,b in zip(g,g[1:]):par[fd(a)]=fd(b)
good={fd(p) for p in list(par) if p in old};raw=[r for r in raw if fd(r[3][0]) in good]
cnt=collections.Counter()
for h,n,ow,g in raw:
    for i,p in enumerate(g):cnt[p]+=2 if i in(0,len(g)-1) else 1
nid={};nx=max(max(e[0],e[1]) for e in E)+1;split=collections.defaultdict(dict)
def node(p):
    global nx
    if p in nid:return nid[p]
    if p in old:
        i,k=old[p][0];e=E[i]
        if k==0:nid[p]=e[0]
        elif k==len(e[2])-1:nid[p]=e[1]
        else:
            nid[p]=nx;nx+=1
            for i,k in old[p]:split[i][k]=nid[p]
        return nid[p]
    nid[p]=nx;nx+=1;return nid[p]
def thin(g,eps=.05):return [[round(x,2),round(y,2)] for x,y in LineString(g).simplify(eps).coords]
new=[];names=[]
for h,n,ow,g in raw:
    q=[g[0]]
    for i,p in enumerate(g[1:],1):
        q.append(p)
        if i==len(g)-1 or cnt[p]>1 or p in old:
            if q[0]!=q[-1] or len(q)>3:new.append([node(q[0]),node(q[-1]),thin(q),WID[h],ow if h=='primary' else 0,0]);names.append(n)
            q=[p]
# ---- staré venkovské silničky zúžit ----
I=np.zeros((H+1,W+1),np.int32);I[1:,1:]=np.cumsum(np.cumsum(T0==BUILD,0),1)
def near(x,y,r=5):
    x=min(max(x,0),W-1);y=min(max(y,0),H-1);x0,x1,y0,y1=max(0,x-r),min(W,x+r+1),max(0,y-r),min(H,y+r+1);return I[y1,x1]-I[y0,x1]-I[y1,x0]+I[y0,x0]
nar=set()
for i,e in enumerate(E):
    if e[3]>3.3 or e[4]:continue
    q=[near(int(x),int(y)) for x,y in e[2]];xs=[p[0] for p in e[2]];ys=[p[1] for p in e[2]];l=LineString(e[2]).length
    if 340<min(xs) and max(xs)<1400 and max(ys)<1290 or 1180<min(xs) and max(xs)<1310 and max(ys)<1420 or sum(q)/len(q)<4 and max(q)<26:
        if not e[5] or l<6:nar.add(i)
par.clear()
for i in nar:par[fd(E[i][0])]=fd(E[i][1])
tot=collections.Counter()
for i in nar:tot[fd(E[i][0])]+=LineString(E[i][2]).length
nar={i for i in nar if tot[fd(E[i][0])]>250}
NW=lambda i:.78 if E[i][3]>3 else .7
print('nové úseky',len(new),'km',round(sum(LineString(e[2]).length for e in new)*9.6/1000,1),'zúžené',len(nar),'km',round(sum(LineString(E[i][2]).length for i in nar)*9.6/1000,1),'dělení',len(split))
# ---- dlaždice ----
SS=4
def mask(ps,line=0):
    im=Image.new('L',(W*SS,H*SS),0);d=ImageDraw.Draw(im)
    for p in ps:
        q=[(x*SS,y*SS) for x,y in p]
        if line:d.line(q,fill=255,width=max(1,int(line*SS)),joint='curve')
        elif len(q)>2:d.polygon(q,fill=255)
    return np.asarray(im.resize((W,H),Image.BOX))
north=np.zeros((H,W),bool);north[:1290,:XM]=True
known=np.zeros((H,W),bool)   # kde máme data o lesích a polích
for i,j in S['cells']:
    x0,y1=P((50.68+i*.015,13.98+j*.02));x1,y0=P((50.68+i*.015+.015,13.98+j*.02+.02));known[max(0,int(y0)):max(0,int(y1)),max(0,int(x0)):int(x1)]=True
zone=north&known
fo=np.asarray(Image.fromarray((mask([[P(p) for p in g] for g in S['forest'] if len(g)>3])>110).astype(np.uint8)*255).filter(ImageFilter.ModeFilter(5)))>99
tiles[zone&(tiles==FOREST)&~fo]=GRASS
wide=np.zeros((H,W),bool)
for w in sorted({e[3] for e in E}):
    ps=[e[2] for i,e in enumerate(E) if i not in nar and e[3]==w]
    if ps:wide|=mask(ps,w*.78+1.6)>60
was=mask([E[i][2] for i in nar],5)>30
c=was&~wide&np.isin(tiles,(ROAD,WALK,BRIDGE));tiles[c]=GRASS
allr=[(e[2],e[3]) for e in new]+[(E[i][2],NW(i)) for i in nar]
for w in sorted({w for _,w in allr}):
    m=mask([g for g,q in allr if q==w],w+.7)>95;tiles[m&(tiles!=WATER)&(tiles!=BRIDGE)]=ROAD;tiles[m&(tiles==WATER)]=BRIDGE
# ---- domy: shluky podél silnic ----
K=lambda g:[(x*T,y*T) for x,y in map(P,g)]
lines=[LineString([(x*T,y*T) for x,y in g]) for g,_ in allr];wd=[w for _,w in allr]
oth=[(LineString([(x*T,y*T) for x,y in e[2]]),e[3]*.78) for i,e in enumerate(E) if i not in nar and min(p[1] for p in e[2])<1400 and min(p[0] for p in e[2])<XM+40]
AL=lines+[l for l,_ in oth];AW=wd+[w for _,w in oth];tr=STRtree(AL);trn=STRtree(lines)
reg=unary_union([Polygon(list(zip(b['g'][::2],b['g'][1::2]))).buffer(30) for b in B])
houses=[];sk=collections.Counter()
for b,lv,nm,st,no,co,g in S['houses']:
    p=Polygon(K(g)).buffer(0);c=p.centroid
    if p.is_empty or not(60<c.x<XM*T and 60<c.y<1330*T) or reg.intersects(p):sk['mimo']+=1;continue
    A=p.area/39.06;d=lines[trn.nearest(c)].distance(p)
    if c.x>1380*T and near(int(c.x/T),int(c.y/T),3)>0 or c.y>1330*T or c.x<330*T and c.y>1200*T or d>(210 if no else 130) or A<34 or b in('garage','garages','carport','shed','roof','greenhouse','ruins') and A<140:sk['malé/daleko']+=1;continue
    if not no and b=='yes' and(A<60 or d>210):sk['kůlna']+=1;continue
    if b in('barn','farm_auxiliary','stable','cowshed','sty'):b='barn'
    v={'p':[list(q) for q in max(BL.polys(p),key=lambda q:q.area).exterior.coords[:-1]],'b':b,'lv':lv or(2 if no or b in('house','detached','residential','farm','barn','civic','school') else 0)}
    if b in('house','residential','detached','farm') and not lv and A>330:v['lv']=3
    if no:v['s'],v['o'],v['c']=st,no,co
    if nm:v['n']=nm
    houses.append((v,p))
print('domů',len(houses),dict(sk))
Z=unary_union([p.buffer(75) for _,p in houses]);ps=[Polygon(q.exterior) for q in BL.polys(Z)];ps=[q for q in ps if not any(o is not q and o.contains(q) for o in ps)]
# velké obce rozřezat podle mřížky, aby byly nárazy a kreslení rychlé
par.clear();HP=[p for _,p in houses];ht=STRtree(HP)
for i,p in enumerate(HP):
    for j in ht.query(p.buffer(3)):
        if HP[j].distance(p)<4:par[fd(i)]=fd(int(j))
GC={}
for i,p in enumerate(HP):
    r=HP[fd(i)].centroid;GC.setdefault((int(r.x//2600),int(r.y//2600)),[]).append(i)
jobs=[];used=[];R0=[]
for k,ix in sorted(GC.items()):
    z=unary_union([HP[i].buffer(80) for i in ix])
    for q in BL.polys(z):R0.append([Polygon(q.exterior),[i for i in ix if q.contains(HP[i].centroid)]])
core=[unary_union([HP[i].buffer(4) for i in ix]) for _,ix in R0];ct=STRtree(core);done=[]
pl=[(n,Point(*[v*T for v in P((a,o))])) for n,_,a,o in S['places']]
for n,(q,ix) in enumerate(R0):
    for j in ct.query(q):
        if j!=n:q=q.difference(core[j].buffer(10))
    dt=[d for d in done if d.intersects(q)]
    if dt:q=q.difference(unary_union(dt).buffer(1))
    q=q.difference(reg)
    qs=[Polygon(x.exterior).simplify(8) for x in BL.polys(q) if x.area>3000]
    for x in qs:
        hs=[i for i in ix if x.contains(HP[i].centroid)]
        if not hs:continue
        done.append(x);rr=[[AW[j],list(map(list,AL[j].coords))] for j in tr.query(x.buffer(260))]
        nm=min(pl,key=lambda a:a[1].distance(x.centroid))[0] if pl else '?'
        jobs.append({'name':nm,'d':'vesnice','walk':15,'road':10,'region':[list(c) for c in x.exterior.coords],'roads':rr,'houses':[houses[i][0] for i in hs]})
print('bloků',len(jobs),'domů v nich',sum(len(j['houses']) for j in jobs),flush=True)
def small(b):# úsporný zápis; rozbalí VIL.un() ve vesnice.js
    R=round;D=lambda q,x=0,y=0:[v for i in range(0,len(q),2) for v in((q[i]-(q[i-2] if i else x)),(q[i+1]-(q[i-1] if i else y)))]
    g=[R(v) for c in list(Polygon(list(zip(b['g'][::2],b['g'][1::2]))).simplify(14).exterior.coords)[:-1] for v in c];X,Y=g[0],g[1];o=[b['n'],D(g),[],[]]
    y0=min(t[0] for t in b['t']);x0=min(t[1] for t in b['t']);o[2]=[y0,x0]+[v for i,t in enumerate(b['t']) for v in(t[0]-y0,t[1]-x0,t[2])]
    for h in b['h']:
        q=h['p'];n=len(q)//2;ed=[[q[2*i],q[2*i+1],q[2*i+2-2*n],q[2*i+3-2*n]] for i in range(n)]
        if len(h['e'])==n and all(e[:4]==k and e[4]!='p' for e,k in zip(h['e'],ed)):E=''.join(e[4] for e in h['e'])
        else:E=[v for e in h['e'] for v in(e[0]-X,e[1]-Y,e[2]-e[0],e[3]-e[1],e[4]+str(e[5]) if e[4]=='p' else e[4])]
        f={k:h[k] for k in('civ','flat','church','n','small') if h.get(k)}
        if h.get('o'):f['s'],f['o'],f['c']=h['s'],h['o'],h.get('c')
        hx,hy=h['p'][0],h['p'][1];r=[]
        for c,nn in h.get('r',[]):
            xy=[v for i in range(0,len(c),3) for v in(R(c[i]),R(c[i+1]))];r.append([D(xy,hx,hy),[R(v*2) for v in c[2::3]],[R(v*100) for v in nn] if nn else 0])
        gb=[]
        for ax,ay,bx,by,l in h.get('g',[]):
            j=min(range(len(h['e'])),key=lambda i:math.dist(h['e'][i][:2],(ax,ay))+math.dist(h['e'][i][2:4],(bx,by)));gb.append([j]+[v for t,z in l[:-1] for v in(R(t),R(z*2))]+[-1,R(l[-1][1]*2)])
        o[3].append([D(q,X,Y),h['H'],h['lv'],E,r,gb]+([f] if f else []))
    return o
if __name__=='__main__':
    if '-n' in sys.argv:D=[]
    else:
        from multiprocessing import Pool
        with Pool(3) as q:D=BL.pack(q.map(BL.build,jobs,1))
        D=[small(d) for d in D if d['h']]
    # změněné dlaždice jako běhy [index, délka, hodnota]
    f=tiles.ravel();ch=f!=T0.ravel();run=[];i=0;ix=np.nonzero(ch)[0];last=0
    if len(ix):
        br=np.nonzero((np.diff(ix)!=1)|(np.diff(f[ix].astype(int))!=0))[0]+1
        for s in np.split(ix,br):run+=[int(s[0])-last,len(s),int(f[s[0]])];last=int(s[0])
    ex={p[0] for p in U['places']};pc=[[n,t,*P((a,o))] for n,t,a,o in S['places'] if n not in ex and ins(P((a,o)))]
    out={'e':new,'s':[[i,sorted([k,n] for k,n in v.items())] for i,v in sorted(split.items())],'n':[[i,NW(i)] for i in sorted(nar)],'t':run,'p':pc,'b':D}
    s='/* vygenerováno: tools/villages/build.py; data © OpenStreetMap contributors (ODbL) */\nwindow.VILLAGES='+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\n'
    open(ROOT+'/public/map/villages.js' if '-n' not in sys.argv else '/tmp/kz/vtest.js','w').write(s);print('běhů',len(run)//3,'velikost',len(s),'gz',len(gzip.compress(s.encode())),{k:len(json.dumps(v)) for k,v in out.items()})
