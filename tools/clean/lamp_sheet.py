"""Rear-lamp detail sheet: zoomed depth map (iso-lines every 5 mm), texture crop, 10 mm grid, depth numbers.
usage: cd /tmp && python3 /home/user/gta_2_racing/tools/clean/lamp_sheet.py <id> [scratch col_rear.png dir]"""
import sys,os,json,math
import numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,os.path.dirname(__file__))
import meshlib as M
from cars import CARS
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
SC='/tmp/claude-0/-home-user/ebaa5676-a9c3-5878-9986-7661b0bb7735/scratchpad'
def F(s):
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',):
        if os.path.exists(p):return ImageFont.truetype(p,s)
    return ImageFont.load_default()
def run(cid):
    cfg=CARS[cid];L=cfg['L'];spec={e['id']:e for e in json.load(open(os.path.join(ROOT,'design/blueprints',cid+'_parts/spec.json')))}
    glb=os.path.join(ROOT,'public/models/cars/ai',cid+'.glb');T=M.triangles(glb);C=M.to_car(T,L,ref=T)
    H_=int(C[...,1].max())+4;HW=int(math.ceil(max(abs(C[...,2].min()),C[...,2].max())))+2
    zf,y,xl=C[...,0],C[...,1],C[...,2]
    D=M.raster(-xl+HW,H_-y,zf,2*HW,H_,'max')          # viewer x = -xl ; rows = H_-y
    # lamp bbox from spec (viewer coords, y negative) — fallback by name
    key=[k for k in spec if 'svetlo_zadni' in k or 'zadni_svetla' in k]
    lo=None
    if key:
        LL=[l for l in spec[key[0]]['loops'] if sum(p[0] for p in l)/len(l)<0] or [[(-p[0],p[1]) for p in l] for l in spec[key[0]]['loops']]
        pts=[p for l in LL for p in l];xs=[p[0] for p in pts];ys=[-p[1] for p in pts]
        x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys)
        lo=(x0,x1,y0,y1)
    if not lo:print(cid,'no lamp spec');return
    pad=60;X0,X1,Y0,Y1=[int(v) for v in (lo[0]-pad,lo[1]+pad,lo[2]-pad,lo[3]+pad)]
    S=6                                              # px per mm
    w,h=(X1-X0)*S,(Y1-Y0)*S
    # depth crop
    r0,r1=H_-Y1,H_-Y0;c0,c1=X0+HW,X1+HW
    cr=D[r0:r1,c0:c1].copy()
    ok=np.isfinite(cr)
    ring=np.ones_like(ok)
    lx0,lx1,ly0,ly1=[int(v) for v in lo];rim=(slice(Y1-ly1-0 if False else 0,None),)
    # lamp mask rows/cols inside crop
    m=np.zeros(cr.shape,bool);m[(Y1-ly1):(Y1-ly0),(lx0-X0):(lx1-X0)]=True
    base=np.nanpercentile(cr[~m&ok],50) if (~m&ok).any() else 0
    lampz=cr[m&ok]
    rel=cr-base                                       # + = sticks out backwards (rear)
    im=Image.new('RGB',(w+40,h+560),(243,238,226));d=ImageDraw.Draw(im)
    vmin,vmax=-40,40
    g=np.clip((rel-vmin)/(vmax-vmin),0,1);g=np.where(ok,g,np.nan)
    rgb=np.full(cr.shape+(3,),243,np.uint8)
    rgb[ok]=(np.stack([60+150*g[ok],90+110*g[ok],200-140*g[ok]],-1)).astype(np.uint8)
    # iso lines each 5 mm
    q=np.floor(np.where(ok,rel,0)/5);ed=np.zeros(cr.shape,bool);ed[:-1]|=q[:-1]!=q[1:];ed[:,:-1]|=q[:,:-1]!=q[:,1:];ed&=ok
    rgb[ed]=(20,20,20)
    im.paste(Image.fromarray(rgb).resize((w,h),Image.NEAREST),(20,20))
    # grid 10 mm, 50 bold
    for xx in range(X0-X0%10+10,X1,10):
        px=20+(xx-X0)*S;d.line([(px,20),(px,20+h)],fill=(120,120,120) if xx%50==0 else (190,190,190),width=2 if xx%50==0 else 1)
        if xx%50==0:d.text((px+2,22+h+2),str(xx),fill=(30,70,160),font=F(14))
    for yy in range(Y0-Y0%10+10,Y1,10):
        py=20+(Y1-yy)*S;d.line([(20,py),(20+w,py)],fill=(120,120,120) if yy%50==0 else (190,190,190),width=2 if yy%50==0 else 1)
        if yy%50==0:d.text((22,py-16),str(yy),fill=(30,70,160),font=F(14))
    # lamp loops outline (red) from spec
    for l in LL:
        P=[(p[0],-p[1]) for p in l]
        d.line([(20+(a-X0)*S,20+(Y1-b)*S) for a,b in P+[P[0]]],fill=(200,30,30),width=3)
    # texture crop
    tp=os.path.join(SC,cid+'_col_rear.png');tx=None
    if os.path.exists(tp):
        t=Image.open(tp).convert('RGBA');a=np.array(t)[...,3]>10;ys_,xs_=np.where(a)
        tx0,tx1,ty0,ty1=xs_.min(),xs_.max()+1,ys_.min(),ys_.max()+1
        ok2=np.isfinite(D);rr,cc=np.where(ok2);ux0,ux1,vy0,vy1=cc.min(),cc.max()+1,rr.min(),rr.max()+1
        sx=(tx1-tx0)/(ux1-ux0);sy=(ty1-ty0)/(vy1-vy0)
        box=(tx0+(c0-ux0)*sx,ty0+(r0-vy0)*sy,tx0+(c1-ux0)*sx,ty0+(r1-vy0)*sy)
        tx=t.convert('RGB').crop(tuple(int(v) for v in box)).resize((w//2,h//2),Image.LANCZOS)
    d.text((20,h+44),'%s – zadní světlo (levé z pohledu zezadu): hloubková mapa, izolinie po 5 mm, mřížka 10 mm (tučně 50); červeně obrys ze spec'%CARS[cid]['title'],fill=(20,20,20),font=F(18))
    dz=(np.percentile(lampz,95)-np.percentile(lampz,5)) if len(lampz) else 0
    info=dict(car=cid,lamp_bbox_mm=dict(x=[lx0,lx1],y=[ly0,ly1],w=lx1-lx0,h=ly1-ly0),surround_z_mm=round(float(base)),lamp_z_median_rel_mm=round(float(np.median(lampz-base)),1) if len(lampz) else None,lamp_z_range_mm=round(float(dz),1),note='rel>0 = lamp sticks out rearward from surrounding body; ~0 = flat (texture only)')
    d.text((20,h+74),'okno %d × %d mm (x %d…%d, y %d…%d); hloubka vůči okolí: medián %s mm, rozsah %.1f mm  →  %s'%(lx1-lx0,ly1-ly0,lx0,lx1,ly0,ly1,info['lamp_z_median_rel_mm'],dz,'PLOCHÉ (jen textura)' if dz<8 else 'má reliéf'),fill=(160,30,30),font=F(18))
    if tx:im.paste(tx,(20,h+110))
    im=im.crop((0,0,im.size[0],h+110+(tx.size[1] if tx else 0)+20))
    out=os.path.join(ROOT,'design/blueprints',cid+'_lamp.png');im.save(out);json.dump(info,open(os.path.join(ROOT,'design/cars',cid+'_lamp.json'),'w'),indent=1,ensure_ascii=False)
    print(cid,info)
for c in sys.argv[1:]:run(c)
