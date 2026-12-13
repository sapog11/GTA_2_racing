#!/usr/bin/env python3
"""Clean technical drawing + 3D part table for one car.  usage: clean_sheet.py bavorak
silhouettes: exact from the GLB (z-buffer raster -> traced outline); parts: closed loops from the measured G tables (tools/pipeline/man_<id>.py)
outputs: design/blueprints/<id>_clean.png , design/cars/<id>_parts.json"""
import sys,os,json,math,runpy,numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.join(HERE,'..','..')
sys.path.insert(0,HERE);import meshlib as M
PAPER=(243,239,228);INK=(30,30,30);RED=(180,35,35);GR=(190,186,175);BLUE=(40,100,170);PART=(20,70,140)
SS=2;K=0.5   # sheet px per mm
def F(sz):
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p):return ImageFont.truetype(p,sz*SS)
    return ImageFont.load_default()
CFG={'bavorak':dict(L=4471.25,glb='public/models/cars/ai/bavorak.glb',title='Bavorák E46',wheels=[(934,372),(3489,376)],wr=371,disc=260)}
def build(cid):
    cfg=CFG[cid];L=cfg['L']
    C=M.to_car(M.triangles(os.path.join(ROOT,cfg['glb'])),L);W_=2*int(math.ceil(max(abs(C[...,2].min()),C[...,2].max())))+4;H_=int(C[...,1].max())+4
    zf,y,xl=C[...,0],C[...,1],C[...,2];HW=W_//2;V={}
    # front: u = xl (car-left to viewer's right); depth = zf min
    U=xl+HW;Vv=H_-y;fb=M.raster(U,Vv,zf,W_,H_,'min');V['front']=dict(depth=fb,W=W_,H=H_,hw=HW,sil=M.outlines(np.isfinite(fb)))
    U=-xl+HW;rb=M.raster(U,Vv,zf,W_,H_,'max');V['rear']=dict(depth=rb,W=W_,H=H_,hw=HW,sil=M.outlines(np.isfinite(rb)))
    LW=int(L)+4;U=L-zf+2;sb=M.raster(U,Vv,xl,LW,H_,'min');V['side']=dict(depth=sb,W=LW,H=H_,hw=2,sil=M.outlines(np.isfinite(sb)))  # right side, front at right, depth = xl (min = most right)
    return cfg,V,L,W_,H_,HW
def pxloops(view,loops,mapx,mapy):return [[(mapx(x),mapy(y)) for x,y in l] for l in loops]
class Sheet:
    def __init__(s,W,H,title,sub):
        s.W,s.H=W,H;s.im=Image.new('RGB',(W*SS,H*SS),PAPER);s.d=ImageDraw.Draw(s.im)
        s.d.rectangle([10*SS,10*SS,(W-10)*SS,(H-10)*SS],outline=GR,width=2*SS)
        s.d.text((36*SS,24*SS),title,fill=INK,font=F(34));s.d.text((36*SS,70*SS),sub,fill=(90,90,90),font=F(18))
    def line(s,pts,w=2,c=INK,closed=False):
        p=[(x*SS,y*SS) for x,y in pts]+([(pts[0][0]*SS,pts[0][1]*SS)] if closed else []);s.d.line(p,fill=c,width=int(w*SS),joint='curve')
    def dash(s,pts,w,c,on=9,off=6):
        pts=pts+[pts[0]]
        for a,b in zip(pts,pts[1:]):
            L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1;ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L;t=0
            while t<L:s.line([(a[0]+ux*t,a[1]+uy*t),(a[0]+ux*min(t+on,L),a[1]+uy*min(t+on,L))],w,c);t+=on+off
    def dimh(s,x0,x1,y,t):
        s.line([(x0,y),(x1,y)],1.6,RED);s.line([(x0,y-7),(x0,y+7)],1.6,RED);s.line([(x1,y-7),(x1,y+7)],1.6,RED);s.text(((x0+x1)/2,y-6),t,15,RED,'ms')
    def dimv(s,x,y0,y1,t):
        s.line([(x,y0),(x,y1)],1.6,RED);s.line([(x-7,y0),(x+7,y0)],1.6,RED);s.line([(x-7,y1),(x+7,y1)],1.6,RED);s.text((x+8,(y0+y1)/2),t,15,RED,'lm')
    def text(s,xy,t,sz=18,c=INK,anchor='la'):s.d.text((xy[0]*SS,xy[1]*SS),t,fill=c,font=F(sz),anchor=anchor)
    def save(s,p):s.im.resize((s.W,s.H),Image.LANCZOS).save(p)
def run(cid):
    cfg,V,L,W_,H_,HW=build(cid);ns=runpy.run_path(os.path.join(ROOT,'tools','pipeline','man_%s.py'%cid)) if os.path.exists(os.path.join(ROOT,'tools','pipeline','man_%s.py'%cid)) else {}
    spec={e['id']:e for e in json.load(open(os.path.join(ROOT,'design','blueprints',cid+'_parts','spec.json')))}
    man={e['id']:e for e in ns.get('P',[])}
    SW,SH=2400,1940;sh=Sheet(SW,SH,cfg['title']+' – čistý technický výkres (obrysy z modelu + změřené díly)','mřížka 100 mm • počátek: osa auta / země / předek • žádné odhadované čáry, nejisté prvky čárkovaně')
    # panel origins (sheet px of ground-level axis points)
    P_front=(SW*0.25,950);P_rear=(SW*0.75,950);P_side=(SW*0.5-L*K/2+2*K,1830)
    parts_out=[]
    def grid(ox,oy,x0,x1,h):  # x0..x1 mm relative (u), ground at oy
        for gx in range(int(x0//100)*100,int(x1)+1,100):
            sh.line([(ox+gx*K,oy-h*K),(ox+gx*K,oy)],1,GR if gx%500 else (150,170,200))
        for gy in range(0,int(h)+1,100):sh.line([(ox+x0*K,oy-gy*K),(ox+x1*K,oy-gy*K)],1,GR if gy%500 else (150,170,200))
    def put_sil(view,ox,oy,uoff):
        for o in V[view]['sil']:sh.line([(ox+(u-uoff)*K,oy-(V[view]['H']-v)*K) for u,v in o],3,INK,True)
    grid(P_front[0],P_front[1],-1100,1100,1400);grid(P_rear[0],P_rear[1],-1100,1100,1400)
    sx0=-2;grid(P_side[0],P_side[1],0,L,1400)
    put_sil('front',P_front[0],P_front[1],HW);put_sil('rear',P_rear[0],P_rear[1],HW);put_sil('side',P_side[0],P_side[1],2)
    def sample(view,loops,mapuv):
        d=V[view]['depth'];vals=[]
        im=Image.new('L',(d.shape[1],d.shape[0]),0);dr=ImageDraw.Draw(im)
        for l in loops:dr.polygon([mapuv(x,y) for x,y in l],fill=255)
        m=np.array(im)>0;v=d[m];v=v[np.isfinite(v)]
        return (float(np.percentile(v,5)),float(np.percentile(v,95))) if len(v) else (None,None)
    n=[0]
    def part(pid,name,view,loops,sym,ox,oy,mapx,mapy,mapuv,conf=True,tag=True,extra=None):
        n[0]+=1;col=PART if conf else (120,120,120)
        for l in loops:
            pts=[(ox+mapx(x)*K,oy-mapy(y)*K) for x,y in l]
            if conf:sh.line(pts,2.2,col,True)
            else:sh.dash(pts,1.6,col)
        xs=[p[0] for l in loops for p in l];ys=[p[1] for l in loops for p in l]
        z0,z1=sample('front' if view=='front' else view,loops,mapuv)
        rec=dict(n=n[0],id=pid,name=name,view=view,confirmed=conf,sym=sym,x=[min(xs),max(xs)],y=[min(ys),max(ys)],depth=[None if z0 is None else round(z0),None if z1 is None else round(z1)],loops=[[[round(a),round(b)] for a,b in l] for l in loops])
        if extra:rec.update(extra)
        parts_out.append(rec)
        if tag:
            l0=loops[0];cx=ox+(min(mapx(x) for x,_ in l0)+max(mapx(x) for x,_ in l0))/2*K;cy=oy-(min(mapy(v) for _,v in l0)+max(mapy(v) for _,v in l0))/2*K
            sh.d.ellipse([(cx-9)*SS,(cy-9)*SS,(cx+9)*SS,(cy+9)*SS],fill=PAPER,outline=RED,width=SS);sh.text((cx,cy),str(n[0]),13,RED,'mm')
    fx=lambda x:x;fy=lambda y:y
    def fuv(view):
        if view=='front':return lambda x,y:(x+HW,H_-y)
        if view=='rear':return lambda x,y:(-x+HW,H_-y)
    # front view parts (x: car-left positive ; man loops use signed x which are symmetric)
    for pid,nm in(('80_spodni_mrizka','Spodní mřížka'),('81_svetla_predni_par','Přední světla (pár)'),('82_mlhovky_par','Mlhovky (pár)'),('83_spz_predni_vyklenek','Výklenek SPZ vpředu'),('86_zrcatka_par','Zrcátka (pár)')):
        e=man[pid];part(pid,nm,'front',e['loops'],True,P_front[0],P_front[1],fx,fy,fuv('front'))
    gl=spec['30_celni_sklo']['loops'];part('30_celni_sklo','Čelní sklo','front',[[(x,-y) for x,y in l] for l in gl],True,P_front[0],P_front[1],fx,fy,fuv('front'))
    for pid,nm in(('84_spz_zadni_vyklenek','Výklenek SPZ vzadu'),('85_vyfuk_par','Výfuk (2 koncovky)'),('86_zrcatka_par','Zrcátka (pár)')):
        e=man[pid];part(pid+'_r',nm,'rear',e['loops'],True,P_rear[0],P_rear[1],fx,fy,fuv('rear'))
    gl=spec['31_zadni_sklo']['loops'];part('31_zadni_sklo','Zadní sklo','rear',[[(x,-y) for x,y in l] for l in gl],True,P_rear[0],P_rear[1],fx,fy,fuv('rear'))
    tl=spec['42_svetlo_zadni']['loops'];part('42_svetlo_zadni','Zadní světla (z textury, nejisté)','rear',[[(x,-y) for x,y in l] for l in tl],True,P_rear[0],P_rear[1],fx,fy,fuv('rear'),conf=False)
    # side (right side, front on the right: u = L - zf ; sheet x = ox + u*K)
    suv=lambda u,y:(u+2,H_-y)
    for pid,nm in(('71_okno_boc','Boční okno'),('74_dvere','Dveře (odvozeno, švy nejsou v textuře)')):
        part(pid,nm,'side',[[(x,-y) for x,y in spec[pid]['loops'][0]]],False,P_side[0],P_side[1],fx,fy,suv,conf=(pid=='71_okno_boc'))
    # handle & mirror in side view
    hz0,hz1=2500,2693;part('87_klika','Klika dveří','side',[[(L-hz1+x,733+y) for x,y in man['87_klika']['loops'][0]]],False,P_side[0],P_side[1],fx,fy,suv)
    mz0,mz1=1669,1906;rr=ns['rr'];part('86_zrcatko_bok','Zrcátko (bokorys)','side',[rr(L-mz1,913,L-mz0,1041,14)],False,P_side[0],P_side[1],fx,fy,suv)
    # wheels
    for zc,yc in cfg['wheels']:
        u=L-zc;cx=P_side[0]+u*K;cy=P_side[1]-yc*K
        for r,w in((cfg['wr'],3),(cfg['disc'],2)):
            sh.d.ellipse([(cx-r*K)*SS,(cy-r*K)*SS,(cx+r*K)*SS,(cy+r*K)*SS],outline=INK,width=w*SS)
    # axes + captions
    for (ox,oy,t) in((P_front[0],P_front[1],'PŘEDEK  (levá strana auta vpravo)'),(P_rear[0],P_rear[1],'ZADEK  (levá strana auta vlevo)'),(P_side[0],P_side[1],'BOK – pravá strana (předek vpravo)')):
        sh.text((ox+(0 if 'BOK' not in t else L*K/2),oy+34),t,22,INK,'ma')
    for ox in(P_front[0],P_rear[0]):sh.line([(ox,P_front[1]-1420*K),(ox,P_front[1])],1.4,RED)
    sh.text((P_front[0]+4,P_front[1]-1440*K),'osa auta',14,RED,'ma')
    for ox,oy in((P_front[0],P_front[1]),(P_rear[0],P_rear[1])):
        for g in(-1000,-500,500,1000):sh.text((ox+g*K,oy+8),str(abs(g)),12,BLUE,'ma')
    for g in range(0,int(L)+1,500):sh.text((P_side[0]+g*K,P_side[1]+8),str(g),12,BLUE,'ma')
    for g in(500,1000,1500):sh.text((P_front[0]-1120*K,P_front[1]-g*K),str(g),12,BLUE,'rm')
    # overall dims
    ox,oy=P_side[0],P_side[1];sh.dimh(ox,ox+L*K,oy+94,'%d mm'%round(L));wb=cfg['wheels'][1][0]-cfg['wheels'][0][0]
    sh.dimh(ox+(L-cfg['wheels'][1][0])*K,ox+(L-cfg['wheels'][0][0])*K,oy-1400*K-14,'rozvor %d mm'%round(wb));sh.dimv(ox-16,oy,oy-(H_-4)*K,'%d mm'%(H_-4))
    ox,oy=P_front[0],P_front[1];sh.dimh(ox-HW*K,ox+HW*K,oy+94,'%d mm (se zrcátky)'%(2*HW))
    # legend table
    ly=140;sh.text((60,ly-34),'Díly (číslo → kód, x/y [mm]; hloubka = z od předku (přední/zadní pohled) nebo boční vzdálenost od osy)',16,INK)
    cols=[60,640,1220,1800];i=0
    for p in parts_out:
        c=cols[(i//12)%4] if False else cols[i%4];r=ly+(i//4)*18
        z=p['depth'];zt='' if z[0] is None else '  h %s…%s'%(z[0],z[1])
        sh.text((c,r),'%d %s%s  x %d…%d  y %d…%d%s'%(p['n'],p['id'][:18],'' if p['confirmed'] else '*',p['x'][0],p['x'][1],p['y'][0],p['y'][1],zt),12,RED if not p['confirmed'] else INK)
        i+=1
    out=os.path.join(ROOT,'design','blueprints',cid+'_clean.png');sh.save(out)
    json.dump(dict(car=cid,L=L,frame='x: car-left positive (front/rear views mirrored for the viewer), y: height from ground, z: distance from nose; side views: right side, front at right',
        silhouettes={v:[[[round(float(u)-V[v]['hw']) if v!='side' else round(float(u)-2),round(float(V[v]['H']-w))] for u,w in o] for o in V[v]['sil']] for v in V},parts=parts_out),open(os.path.join(ROOT,'design','cars',cid+'_parts.json'),'w'),separators=(',',':'))
    print(out,len(parts_out),'parts')
if __name__=='__main__':run(sys.argv[1])
