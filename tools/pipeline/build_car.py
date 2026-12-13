import json,math,sys,numpy as np
from gen import dp
from seg3 import extract,sc
import seg3
from scipy import ndimage as ndi
from PIL import Image
def load(id):
    d=json.load(open(f'{id}_an.json'));mm=d['mm'];T=d['top']
    zs=np.array([(z-d['min'][2])*mm for z in T['zs']]);xs=np.array([(x-d['ctr'][0])*mm for x in T['xs']]);H=T['h']
    prof=[]
    for i in range(len(zs)):
        v=[H[i][j] for j in range(len(xs)) if abs(xs[j])<60 and H[i][j] is not None]
        prof.append(max(v) if v else None)
    S=d['side'];sz_=np.array([(z-d['min'][2])*mm for z in S['zs']]);ys=np.array([(y-d['min'][1])*mm for y in S['ys']])
    return d,mm,zs,xs,H,prof,S,sz_,ys
def halfw(S,sz_,ys,z,y):
    i=int(np.argmin(abs(sz_-z)));best=None
    for dy in(0,-25,-50,25,50):
        j=int(np.argmin(abs(ys-(y+dy))));v=S['x'][i][j]
        if v is not None:best=v if best is None else max(best,v)
    return best
def angles(zs,prof):
    a={}
    for i,z in enumerate(zs):
        if prof[i] is None:continue
        j0=max(0,i-2);j1=min(len(zs)-1,i+2)
        if prof[j0] is None or prof[j1] is None:continue
        a[round(z)]=math.degrees(math.atan2(prof[j1]-prof[j0],zs[j1]-zs[j0]))
    return a
def regions(zs,prof,a,mm_len):
    Z=sorted(a)
    peak=max((z for z in Z if prof[int(np.argmin(abs(zs-z)))] is not None),key=lambda z:prof[int(np.argmin(abs(zs-z)))])
    def reg(cond,lo,hi):
        best=None;cur=None
        for z in Z:
            if z<lo or z>hi:continue
            if cond(a[z]):
                if cur is None:cur=[z,z]
                else:cur[1]=z
            else:
                if cur and (best is None or cur[1]-cur[0]>best[1]-best[0]):best=cur
                cur=None
        if cur and (best is None or cur[1]-cur[0]>best[1]-best[0]):best=cur
        return best
    ws=reg(lambda x:x>16,600,peak)
    rg=reg(lambda x:x<-14,peak,mm_len-60)
    return peak,ws,rg
if __name__=='__main__':
    id=sys.argv[1];d,mm,zs,xs,H,prof,S,sz_,ys=load(id);L=d['sz'][2]*mm
    a=angles(zs,prof);peak,ws,rg=regions(zs,prof,a,L)
    print(id,'L',round(L),'peak',peak,'ws',ws,'rg',rg)

# ---------- full builder ----------
def dark_front(id,view):
    mm,sz=sc(id);k=seg3.kview(view,sz);s=mm/k
    im=np.asarray(Image.open(f'{id}_col_{view}.png').convert('RGB')).astype(float)
    sil=ndi.binary_fill_holes(im.min(axis=2)<235)
    ys_,xs_=np.nonzero(sil);ty,by=ys_.min(),ys_.max();band=np.zeros_like(sil);band[int(ty+0.52*(by-ty)):int(ty+0.60*(by-ty)),:]=True
    pm=float(np.median(im[sil&band].max(axis=1)));thr=50 if pm>90 else max(6,0.4*pm)
    dark=(im.max(axis=2)<thr)&sil;dark=ndi.binary_opening(dark,structure=np.ones((9,9)))
    lab,n=ndi.label(dark);res=[]
    for i,sl in enumerate(ndi.find_objects(lab),1):
        m=lab[sl]==i;a=int(m.sum())
        if a<6000:continue
        pts=seg3.outline(m,sl[1].start,sl[0].start,3)
        res.append(dict(a=a,poly=[[round(v) for v in seg3.tomm(view,s,mm,sz,x,y)] for x,y in pts]))
    return res,sil,s,mm,sz
def hull(pts):
    P=sorted(set(map(tuple,pts)))
    if len(P)<4:return [list(p) for p in P]
    cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[]
    for p in P:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0:lo.pop()
        lo.append(p)
    up=[]
    for p in reversed(P):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0:up.pop()
        up.append(p)
    return [list(p) for p in lo[:-1]+up[:-1]]
def bb(poly):
    xs=[p[0] for p in poly];ys=[p[1] for p in poly];return min(xs),max(xs),min(ys),max(ys)
def build(id,proto):
    d,mm,zs,xs,H,prof,S,sz_,ys=load(id);L=d['sz'][2]*mm
    a=angles(zs,prof);peak,ws,rg=regions(zs,prof,a,L)
    P=[];info={}
    def hz(z):
        i=int(np.argmin(abs(zs-z)));return prof[i]
    def panel(name,z0,z1,key,n='1×',note=''):
        zz=[z for z in zs if z0<=z<=z1 and prof[int(np.argmin(abs(zs-z)))] is not None]
        if len(zz)<3:return
        sl=[0];W=[]
        for i,z in enumerate(zz):
            h=hz(z);w=halfw(S,sz_,ys,z,h-20)
            W.append(2*(w if w else 700))
            if i:sl.append(sl[-1]+math.hypot(z-zz[i-1],h-hz(zz[i-1])))
        left=[[round(s_),round(w/2)] for s_,w in zip(sl,W)];right=[[round(s_),-round(w/2)] for s_,w in zip(sl,W)][::-1]
        ang=math.degrees(math.atan2(hz(zz[-1])-hz(zz[0]),zz[-1]-zz[0]))
        cr={}
        zm=(z0+z1)/2;i=int(np.argmin(abs(zs-zm)));row=H[i]
        c=[row[j] for j in range(len(xs)) if abs(xs[j])<60 and row[j] is not None]
        if c:
            for dx in(300,500):
                vs=[row[int(np.argmin(abs(xs-s_*dx)))] for s_ in(-1,1)];vs=[v for v in vs if v is not None]
                if len(vs)==2:cr[dx]=round(max(c)-sum(vs)/2,1)
        info[key]=dict(name=name,z0=round(zs[zs>=z0][0]) if 0 else round(z0),z1=round(z1),h0=round(hz(zz[0])),h1=round(hz(zz[-1])),surf=round(sl[-1]),w0=round(W[0]),w1=round(W[-1]),wmax=round(max(W)),ang=round(ang,1),crown=cr)
        P.append(dict(id=key,t=name,n=n,loops=[left+right],note=f'rozvinutý půdorys po ploše: délka {round(sl[-1])} mm, šířka {round(W[0])}→{round(W[-1])} mm (max {round(max(W))}), sklon {round(ang,1)}°, vzepětí {cr.get(300,"?")}/{cr.get(500,"?")} mm (±300/±500); '+note))
    # hood
    z_h0=next((z for z in sorted(a) if z>=100 and a[z]<35),150)
    panel('Kapota',z_h0,ws[0],'04_kapota')
    panel('Čelní sklo (plocha po ose)',ws[0],ws[1],'05_celni_sklo_plocha')
    panel('Střecha',ws[1],rg[0],'06_strecha')
    panel('Zadní sklo (plocha po ose)',rg[0],rg[1],'07_zadni_sklo_plocha')
    zt=next((z for z in sorted(a) if z>rg[1] and a[z]<-60),L-80)
    if zt-rg[1]>80:panel('Zadní horní plocha (víko / zadní část)',rg[1],zt,'08_zadni_plocha')
    # side windows
    seg,_=extract(id,'side')
    wins=[c for c in seg if c['kind']=='dark' and bb(c['poly'])[2]>800 and bb(c['poly'])[3]>1000]
    if wins:
        mx=max(c['a'] for c in wins);wins=[c for c in wins if c['a']>0.25*mx]
    wins.sort(key=lambda c:bb(c['poly'])[0])
    for i,c in enumerate(wins,1):
        z0,z1,y0,y1=bb(c['poly']);info[f'okno{i}']=dict(z0=z0,z1=z1,y0=y0,y1=y1,w=z1-z0,h=y1-y0)
        loop=[[round(L-z),y] for z,y in hull(c['poly'])]  # front to the right
        P.append(dict(id=f'7{i}_okno_boc',t=f'Boční okno {i} (z textury)',n='2×',loops=[loop],note=f'poloha od předku: z {z0}–{z1} mm, výška {y0}–{y1} mm; obrys z textury modelu'))
    # doors derived
    if wins:
        cuts=[]
        bounds=[bb(w['poly'])[0] for w in wins]+[bb(wins[-1]['poly'])[1]]
        # dveře = okno + dolní část do y=330
        for i,c in enumerate(wins):
            z0,z1,y0,y1=bb(c['poly'])
            if len(wins)>=3 and i==len(wins)-1:continue   # malé zadní okno = boční okénko kufru, ne dveře
            hp=[[round(L-z),y] for z,y in hull(c['poly'])];lx=min(hp,key=lambda p:p[0]);rx=max(hp,key=lambda p:p[0])
            up=[p for p in hp if p in(lx,rx) or p[1]>=lx[1]+(rx[1]-lx[1])*(p[0]-lx[0])/max(1,rx[0]-lx[0])]
            up.sort(key=lambda p:p[0]);loop=[[lx[0],330]]+up+[[rx[0],330]]
            P.append(dict(id=f'7{i+4}_dvere',t=f'Dveře {i+1} (odvozeno z okna)',n='2×',loops=[loop],note='obrys okna + spodní hrana 330 mm (práh); hrany dveří odvozené, švy v textuře nejsou'))
    # front / rear glass
    for view,name,key in(('front','Čelní sklo (pohled zepředu)','30_celni_sklo'),('rear','Zadní sklo (pohled zezadu)','31_zadni_sklo')):
        dk,sil,s,mm_,sz=dark_front(id,view)
        dk=[c for c in dk if bb(c['poly'])[2]>800 and (bb(c['poly'])[1]-bb(c['poly'])[0])>600]
        if dk:
            c=max(dk,key=lambda c:c['a']);x0,x1,y0,y1=bb(c['poly'])
            P.append(dict(id=key,t=name,n='1×',loops=[hull([[p[0],p[1]] for p in c['poly']])],note=f'průmět: šířka {x1-x0} mm (dole/nahoře viz obrys), výška {y0}–{y1} mm'))
            info[key]=dict(x0=x0,x1=x1,y0=y0,y1=y1)
    # lamps etc. from np comps front/rear
    def lamps(view,filt,name,key,n='2×'):
        seg,_=extract(id,view);cs=[c for c in seg if c['kind']=='np' and c['a']>2500 and filt(*bb(c['poly']))]
        if not cs:return
        left=[c for c in cs if (bb(c['poly'])[0]+bb(c['poly'])[1])/2<0];right=[c for c in cs if (bb(c['poly'])[0]+bb(c['poly'])[1])/2>=0]
        pick=lambda l:max(l,key=lambda c:c['a']) if l else None
        c0=pick(left) or pick(right);c1=pick(right) or pick(left)
        big=c0 if (c0['a']>=c1['a']) else c1
        pol=hull([[p[0],p[1]] for p in big['poly']])
        mir=[[-x,y] for x,y in pol][::-1]
        if (bb(big['poly'])[0]+bb(big['poly'])[1])/2>0:pol,mir=mir,pol
        x0,x1,y0,y1=bb(big['poly'])
        info[key]=dict(w=x1-x0,h=y1-y0,x0=x0,x1=x1,y0=y0,y1=y1)
        P.append(dict(id=key,t=name+' (pár L+P, souměrně)',n=n,sym=1,loops=[pol,mir],note=f'jedno: {x1-x0} × {y1-y0} mm, x {x0}…{x1} od osy, výška {y0}–{y1} mm (z textury)'))
    lamps('front',lambda x0,x1,y0,y1:abs(x0)>150 and abs(x1)>200 and 450<y0<1000 and y1<900 and (x1-x0)<650,'Přední světlo','40_svetlo_predni')
    lamps('front',lambda x0,x1,y0,y1:y1<460 and y0>150 and min(abs(x0),abs(x1))>200 and (x1-x0)<500,'Přední spodní otvor / mlhovka','41_mlhovka')
    lamps('rear',lambda x0,x1,y0,y1:min(abs(x0),abs(x1))>150 and 450<y0<1050 and y1<1050 and (x1-x0)<650,'Zadní světlo','42_svetlo_zadni')
    lamps('front',lambda x0,x1,y0,y1:min(abs(x0),abs(x1))>650 and y0>780 and y1<1250 and (x1-x0)<330,'Zrcátko','43_zrcatko')
    # wheels
    seg,_=extract(id,'side');wh=d['wheels'];wl=[]
    for w in wh:
        zf=w['z'];wl.append(w)
    if wh:
        w=wh[0];R=w['dy']/2;rim=None
        for c in seg:
            if c['kind']=='np':
                x0,x1,y0,y1=bb(c['poly']);cz=L-(x0+x1)/2 if 0 else (x0+x1)/2
                if abs(((x0+x1)/2)-(L-w['z']+0))<90 or abs(((x0+x1)/2)-w['z'])<90:
                    if abs((y0+y1)/2-w['y'])<90 and (x1-x0)<R*1.9 and (x1-x0)>R*0.8:rim=max(x1-x0,y1-y0)/2
        info['wheel']=dict(r=round(R),width=round(w['dx']),rim=round(rim) if rim else None,centres=[(round(q['z']),round(q['y'])) for q in wh])
        circ=[round(R),round(rim) if rim else round(R*0.72),round(R*0.2)]
        P.append(dict(id='50_kolo',t='Kolo (pneu + disk)',n='4×',circles=circ,note=f'pneu r {round(R)} mm, šířka {round(w["dx"])} mm, disk r {circ[1]} mm, náboj r {circ[2]} mm; osy od předku: '+', '.join(f"z {round(q['z'])}/v {round(q['y'])}" for q in wh)))
    # bumpers: silhouette of front/rear view up to bumper top
    for view,name,key in(('front','Přední nárazník','60_naraznik_predni'),('rear','Zadní nárazník','61_naraznik_zadni')):
        o=d[view];yy=[(y-d['min'][1])*mm for y in o['ys']];zc=[]
        for j,y in enumerate(yy):
            row=o['z'][j];vals=[row[i] for i in range(len(xs)) if abs(xs[i])<80 and row[i] is not None]
            zc.append(sum(vals)/len(vals) if vals else None)
        base=[(y,z) for y,z in zip(yy,zc) if z is not None and 200<y<420]
        if not base:continue
        z0=min(z for y,z in base) if view=='front' else max(z for y,z in base)
        top=None
        for y,z in zip(yy,zc):
            if y>350 and z is not None and ((view=='front' and z>z0+90) or (view=='rear' and z<z0-90)):top=y;break
        if top is None or top>800:top=620
        rows=[]
        for j,y in enumerate(yy):
            if 150<y<=top:
                row=o['z'][j];ix=[i for i in range(len(xs)) if row[i] is not None]
                if ix:rows.append((y,xs[min(ix)],xs[max(ix)]))
        if not rows:continue
        # silhouette from non-null extents
        pts=[[round(x0),round(y)] for y,x0,x1 in rows]+[[round(x1),round(y)] for y,x0,x1 in rows][::-1]
        # convexity profile
        j=int(np.argmin([abs(y-500) for y in yy]));row=o['z'][j];conv={}
        for dx in(0,300,500,700):
            v=[row[int(np.argmin(abs(xs-s_*dx)))] for s_ in(-1,1)];v=[q for q in v if q is not None]
            if v:conv[dx]=sum(v)/len(v)
        cv={k:round(abs(conv[k]-conv[0])) for k in conv} if 0 in conv else {}
        info[view+'_bumper']=dict(top=round(top),w=round(max(r[2] for r in rows)-min(r[1] for r in rows)),conv=cv)
        P.append(dict(id=key,t=name,n='1×',sym=1,loops=[pts],note=f'výška 150–{round(top)} mm, vypouklost v půdorysu (výška 500): '+', '.join(f'±{k} mm: {v}' for k,v in cv.items() if k)))
    # side outline
    return d,mm,L,a,peak,ws,rg,P,info
if __name__=='__main__':
    pass
