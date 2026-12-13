#!/usr/bin/env python3
"""Blueprint sheets of the game planes drawn from blender/planes_v2/*_def.py (the authoritative geometry, metres).
usage: python3 tools/plane_sheets.py   -> design/planes/<id>/*.png + <id>/spec.json"""
import sys,os,math,json,importlib
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(HERE,'..','blender','planes_v2'))
OUT=os.path.join(HERE,'..','design','planes')
PAPER=(243,239,228);INK=(34,34,34);RED=(190,40,40);GR=(150,146,135)
SS=2
def F(sz):
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p):return ImageFont.truetype(p,sz*SS)
    return ImageFont.load_default()
class Sheet:
    def __init__(s,title,sub,W=1600,H=1000):
        s.W,s.H=W,H;s.im=Image.new('RGB',(W*SS,H*SS),PAPER);s.d=ImageDraw.Draw(s.im)
        s.d.rectangle([12*SS,12*SS,(W-12)*SS,(H-12)*SS],outline=GR,width=2*SS)
        s.d.text((40*SS,30*SS),title,fill=INK,font=F(34));s.d.text((40*SS,76*SS),sub,fill=(90,90,90),font=F(20))
    def P(s,pts):return [(x*SS,y*SS) for x,y in pts]
    def line(s,pts,w=3,c=INK,closed=False):
        p=s.P(pts+([pts[0]] if closed else []));s.d.line(p,fill=c,width=int(w*SS),joint='curve')
    def dash(s,a,b,c=GR,w=2,on=14,off=8):
        L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L;t=0
        while t<L:s.line([(a[0]+ux*t,a[1]+uy*t),(a[0]+ux*min(t+on,L),a[1]+uy*min(t+on,L))],w,c);t+=on+off
    def text(s,xy,t,sz=20,c=RED,anchor='la'):s.d.text((xy[0]*SS,xy[1]*SS),t,fill=c,font=F(sz),anchor=anchor)
    def dimh(s,x0,x1,y,txt):
        s.line([(x0,y),(x1,y)],2,RED);s.line([(x0,y-9),(x0,y+9)],2,RED);s.line([(x1,y-9),(x1,y+9)],2,RED);s.text(((x0+x1)/2,y-8),txt,20,RED,'ms')
    def dimv(s,x,y0,y1,txt):
        s.line([(x,y0),(x,y1)],2,RED);s.line([(x-9,y0),(x+9,y0)],2,RED);s.line([(x-9,y1),(x+9,y1)],2,RED);s.text((x+14,(y0+y1)/2),txt,20,RED,'lm')
    def save(s,p):
        os.makedirs(os.path.dirname(p),exist_ok=True);s.im.resize((s.W,s.H),Image.LANCZOS).save(p)
def mm(v):return f"{round(v*1000)} mm"
def load(id):
    m=importlib.import_module(id+'_def');return m
def sec(m,x):
    if hasattr(m,'section'):hw,ht,hb,zc=m.section(x);return hw,ht,hb,zc
    r=m.fus_r(x);return r,r*m.ZSQ,r*m.ZSQ,0.0   # su7
def sn(m):return getattr(m,'SUPER_N',2.0)
def ring(m,x,n=72):
    hw,ht,hb,zc=sec(m,x);e=2.0/sn(m);o=[]
    for k in range(n):
        a=2*math.pi*k/n;c,s=math.cos(a),math.sin(a)
        o.append((hw*math.copysign(abs(c)**e,c),zc+(ht if s>=0 else hb)*math.copysign(abs(s)**e,s)))
    return o
def xr(m):
    if hasattr(m,'SECTIONS'):return m.SECTIONS[-1][0],m.SECTIONS[0][0]
    return m.FUS[-1][0],m.FUS[0][0]
def surfaces(m):
    o={}
    for k in('WING','HSTAB','STAB','VTAIL','FIN'):
        if hasattr(m,k):o[k]=getattr(m,k)
    return o
def ang(a,b):return math.degrees(math.atan2(a,b))
def surf_info(d,fin=False):
    """returns dict of span, chords, sweeps"""
    rle,rte,tle,tte=d['rle'],d['rte'],d['tle'],d['tte']
    dy=tle[1]-rle[1];dz=tle[2]-rle[2];dx=tle[0]-rle[0]
    L=math.sqrt(dy*dy+dz*dz) if fin or abs(dy)<1e-6 else abs(dy)
    span=math.sqrt(dy*dy+dz*dz)
    cr=rle[0]-rte[0];ct=tle[0]-tte[0]
    return dict(span_m=round(span,3),root_chord_m=round(cr,3),tip_chord_m=round(ct,3),taper=round(ct/cr,3),
      le_sweep_deg=round(math.degrees(math.atan2(-dx,span)),1),te_sweep_deg=round(math.degrees(math.atan2(-(tte[0]-rte[0]),span)),1),
      dihedral_deg=round(math.degrees(math.atan2(dz,abs(dy))) if abs(dy)>1e-6 else 90.0,1),t_root=d['tr'],t_tip=d['tt'],
      thick_root_mm=round(d['tr']*cr*1000),thick_tip_mm=round(d['tt']*ct*1000),area_m2=round((cr+ct)/2*span,2),root=rle[:3],tip=tle[:3])
def scale_for(w,h,pw,ph):return min(pw/w,ph/h)
def build(id,title):
    m=load(id);x0,x1=xr(m);S=surfaces(m);sp={'id':id,'title':title,'length_m':round(x1-x0,2),'surfaces':{}}
    for k,d in S.items():sp['surfaces'][k]=surf_info(d,k in('VTAIL','FIN'))
    ext=[x0]+[d[p][0] for d in S.values() for p in('rle','rte','tle','tte')];xe0=min(ext)
    wing=S['WING'];span=2*max(wing['tle'][1],wing['rle'][1])
    sp['span_m']=round(span,2)
    cv=getattr(m,'CANOPY',None)
    if cv:sp['canopy']=cv
    ds=os.path.join(OUT,id);sub=f"{id} • délka {mm(x1-x0)} • rozpětí {mm(span)} • rozměry v mm, nos vlevo (půdorys/bokorys), osa x = podélná"
    # ---------- top
    sh=Sheet(f"{title} – půdorys",sub);k=scale_for(x1-xe0,span,1350,700);ox=170+(x1)*k;oy=560
    X=lambda x:ox-x*k;Y=lambda y:oy-y*k   # nose to the left (x big -> left)
    xs=[x1-(x1-x0)*i/80 for i in range(81)]
    ol=[(X(x),Y(sec(m,x)[0])) for x in xs]+[(X(x),Y(-sec(m,x)[0])) for x in xs[::-1]]
    sh.line(ol,3,closed=True)
    for kk,d in S.items():
        if kk in('VTAIL','FIN'):continue
        for sg in(1,-1):
            pts=[(d['rle'][0],d['rle'][1]),(d['tle'][0],d['tle'][1]),(d['tte'][0],d['tte'][1]),(d['rte'][0],d['rte'][1])]
            sh.line([(X(a),Y(sg*b)) for a,b in pts],3,closed=True)
    if cv:
        cx=(cv['x0']+cv['x1'])/2;cax=(cv['x0']-cv['x1'])/2;w=cv['width']
        sh.line([(X(cx+cax*math.cos(t)),Y(w*math.sin(t))) for t in [2*math.pi*i/60 for i in range(60)]],3,closed=True)
    sh.dash((X(x1+.4),Y(0)),(X(x0-.4),Y(0)));sh.dimh(X(x1),X(x0),oy+span*k/2+60,f"délka trupu {mm(x1-x0)}");sh.dimv(70,Y(span/2),Y(-span/2),f"{mm(span)}")
    sh.save(os.path.join(ds,'01_pudorys.png'))
    # ---------- side
    zs=[];
    for x in xs:hw,ht,hb,zc=sec(m,x);zs+= [zc+ht,zc-hb]
    zmax=max(zs+[d[p][2] for d in S.values() for p in('tle','tte','rle','rte')]);zmin=min(zs+[d[p][2] for d in S.values() for p in('tle','tte','rle','rte')])
    sh=Sheet(f"{title} – bokorys",sub);k=scale_for(x1-xe0,zmax-zmin+.4,1350,600);ox=170+x1*k;oy=700+zmin*k
    X=lambda x:ox-x*k;Z=lambda z:oy-z*k
    top=[(X(x),Z(sec(m,x)[3]+sec(m,x)[1])) for x in xs];bot=[(X(x),Z(sec(m,x)[3]-sec(m,x)[2])) for x in xs[::-1]]
    sh.line(top+bot,3,closed=True)
    for kk,d in S.items():
        if kk in('VTAIL','FIN'):sh.line([(X(d[a][0]),Z(d[a][2])) for a in('rle','tle','tte','rte')],3,closed=True)
        else:sh.line([(X(d['rle'][0]),Z(d['rle'][2])),(X(d['rte'][0]),Z(d['rte'][2]))],3)
    if cv:
        cx=(cv['x0']+cv['x1'])/2;cax=(cv['x0']-cv['x1'])/2;zb=sec(m,cx)[3]+sec(m,cx)[1]*0.9 if 'z' not in cv else cv['z']-cv['height']*.1
        h=cv['height']
        sh.line([(X(cx+cax*math.cos(t)),Z(zb+h*math.sin(t))) for t in [math.pi*i/40 for i in range(41)]],3)
    sh.dimh(X(x1),X(x0),Z(zmin)+60,f"{mm(x1-x0)}");sh.dimv(70,Z(zmax),Z(zmin),f"{mm(zmax-zmin)}")
    sh.save(os.path.join(ds,'02_bokorys.png'));sp['height_m']=round(zmax-zmin,2)
    # ---------- front (rings every station)
    ys=[d[p][1] for d in S.values() for p in('tle','tte')];zv=[d[p][2] for d in S.values() for p in('tle','tte')]
    ymax=max(max(ys),max(sec(m,x)[0] for x in xs));zt=max(zmax,max(zv));zb2=min(zmin,min(zv))
    sh=Sheet(f"{title} – pohled zepředu (řezy trupem každých 1/8 délky)",sub);k=scale_for(2*ymax,zt-zb2+.3,1400,700);ox=800;oy=800+zb2*k
    Y=lambda y:ox+y*k;Z=lambda z:oy-z*k
    for i in range(1,9):
        x=x0+(x1-x0)*i/9;sh.line([(Y(a),Z(b)) for a,b in ring(m,x)],3 if i%2 else 2,INK if i%2 else GR,closed=True)
    for kk,d in S.items():
        for sg in(1,-1):
            if kk in('VTAIL','FIN'):sh.line([(Y(sg*d['rle'][1]),Z(d['rle'][2])),(Y(sg*d['tle'][1]),Z(d['tle'][2]))],3)
            else:sh.line([(Y(sg*d['rle'][1]),Z(d['rle'][2])),(Y(sg*d['tle'][1]),Z(d['tle'][2]))],3)
    sh.dash((Y(0),Z(zt+.2)),(Y(0),Z(zb2-.2)));sh.dimh(Y(-ymax),Y(ymax),Z(zb2)+60,mm(2*ymax));sh.dimv(70,Z(zt),Z(zb2),mm(zt-zb2))
    sh.save(os.path.join(ds,'03_celo_rezy.png'))
    # ---------- surfaces (planform of one half, with dimension)
    names={'WING':'Křídlo','HSTAB':'Vodorovná ocasní plocha','STAB':'Vodorovná ocasní plocha','VTAIL':'Svislý ocas (šikmý)','FIN':'Kýl'}
    for kk,d in S.items():
        inf=sp['surfaces'][kk];fin=kk in('VTAIL','FIN')
        sh=Sheet(f"{title} – {names[kk]} (jedna půlka)",f"{id} • rozpětí {mm(inf['span_m'])} • kořen {mm(inf['root_chord_m'])} / konec {mm(inf['tip_chord_m'])} • šíp náběžky {inf['le_sweep_deg']}° • štíhlost profilu {inf['t_root']*100:.1f}% → {inf['t_tip']*100:.1f}%")
        sp_=inf['span_m'];ch=max(inf['root_chord_m'],inf['tip_chord_m']);kx=scale_for(max(ch+abs(d['tle'][0]-d['rle'][0]),1),sp_,1000,720)
        rx=d['rle'][0];ky=lambda t:t
        yy=lambda p:(d[p][2]-d['rle'][2]) if fin else (d[p][1]-d['rle'][1])
        pts=[(rx-d[p][0],yy(p)) for p in('rle','tle','tte','rte')]
        ox,oy=420,150+0 ;pp=[(ox+a*kx,oy+b*kx) for a,b in pts]
        sh.line(pp,3.5,closed=True)
        sh.dimv(ox-60,pp[0][1],pp[1][1],mm(sp_));sh.dimh(pp[0][0],pp[3][0],pp[0][1]-20,mm(inf['root_chord_m']));sh.dimh(pp[1][0],pp[2][0],pp[1][1]+30,mm(inf['tip_chord_m']))
        sh.text((900,200),f"náběžná hrana: {inf['le_sweep_deg']}°",22,INK);sh.text((900,240),f"odtoková hrana: {inf['te_sweep_deg']}°",22,INK);sh.text((900,280),f"zúžení (konec/kořen): {inf['taper']}",22,INK)
        sh.text((900,320),f"tloušťka kořen / konec: {inf['thick_root_mm']} / {inf['thick_tip_mm']} mm",22,INK);sh.text((900,360),f"plocha půlky: {inf['area_m2']} m²",22,INK)
        if not fin:sh.text((900,400),f"V-úhel (dihedral): {inf['dihedral_deg']}°",22,INK)
        else:sh.text((900,400),f"náklon od svislice: {round(90-inf['dihedral_deg'],1) if abs(d['tle'][1]-d['rle'][1])>1e-6 else 0}°",22,INK)
        sh.text((900,450),f"kořen LE x/y/z: {mm(d['rle'][0])} / {mm(d['rle'][1])} / {mm(d['rle'][2])}",20,INK);sh.text((900,485),f"konec LE x/y/z: {mm(d['tle'][0])} / {mm(d['tle'][1])} / {mm(d['tle'][2])}",20,INK)
        sh.save(os.path.join(ds,f"0{4+list(S).index(kk)}_{kk.lower()}.png"))
    # ---------- sections grid
    sh=Sheet(f"{title} – řezy trupem (plná šířka a výška v daném řezu)",sub,1600,1100);nx=6;kk_=min(220,1500/(nx*2.4))
    xsec=[s[0] for s in m.SECTIONS] if hasattr(m,'SECTIONS') else [s[0] for s in m.FUS]
    sp['stations']=[]
    for i,x in enumerate(xsec):
        r,c=divmod(i,nx);cx=120+c*250;cy=300+r*330;hw,ht,hb,zc=sec(m,x);k2=min(100/max(hw,ht+hb,.1),170)
        sh.line([(cx+a*k2,cy-(b-zc)*k2) for a,b in ring(m,x)],3,closed=True)
        sh.text((cx,cy+ (hb+.0)*k2+55),f"x={mm(x)}",18,INK,'ms');sh.text((cx,cy+(hb)*k2+80),f"š {mm(2*hw)} • v {mm(ht+hb)}",18,RED,'ms')
        sp['stations'].append(dict(x_mm=round(x*1000),width_mm=round(2*hw*1000),height_mm=round((ht+hb)*1000),top_mm=round((zc+ht)*1000),bottom_mm=round((zc-hb)*1000),zc_mm=round(zc*1000)))
    sh.save(os.path.join(ds,'07_rezy.png'))
    json.dump(sp,open(os.path.join(ds,'spec.json'),'w'),indent=1,ensure_ascii=False);return sp
if __name__=='__main__':
    for id,t in(('koncept','Koncept Z (letoun)'),('jet','Stíhačka JET'),('sport','Sportovní letoun ANDĚL'),('liner','Dopravní letoun LABE AIR'),('su7','Su-7B')):
        s=build(id,t);print(id,s['length_m'],s['span_m'],s['height_m'])
