"""Annotated realism sheet: colour renders (side/rear) + mm grid + measured items from design/cars/realism/<id>.json
json: {"title":..,"L":mm,"W":mm(width incl mirrors),"side":[items],"rear":[items]}
item: {"t":"rect","x0":..,"x1":..,"y0":..,"y1":..,"label":..} | {"t":"poly","pts":[[x,y]..],"label":..} | {"t":"circle","x":..,"y":..,"r":..,"label":..}
side coords: x = z from nose (mm), y height. rear coords: x from axis (+ = viewer right), y height.
usage: python3 realism_sheet.py <id> [...]   (needs scratchpad <id>_col_side.png/_rear.png)"""
import sys,os,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),'..','..'))
SC='/tmp/claude-0/-home-user/ebaa5676-a9c3-5878-9986-7661b0bb7735/scratchpad'
def F(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
def bbox(im):
    a=np.array(im.convert('RGBA'))
    m=(a[...,3]>10)&~((a[...,0]>240)&(a[...,1]>240)&(a[...,2]>240))
    ys,xs=np.where(m);return xs.min(),xs.max()+1,ys.min(),ys.max()+1
def view(cid,kind,cfg):
    im=Image.open(os.path.join(SC,cid+'_col_%s.png'%kind)).convert('RGB')
    x0,x1,y0,y1=bbox(im)
    if kind=='side':k=(x1-x0)/cfg['L']
    else:k=(x1-x0)/cfg['W']
    # crop around the car with margin
    mg=40;box=(max(0,x0-mg),max(0,y0-mg),min(im.width,x1+mg),min(im.height,y1+mg+30))
    S=1.0;cr=im.crop(box);d=ImageDraw.Draw(cr)
    ox,oy=x0-box[0],y1-box[1]            # origin: left edge of car, ground line
    def P(x,y):
        if kind=='side':return (ox+(cfg['L']-x)*k,oy-y*k)      # front at right
        return (ox+(x+cfg['W']/2)*k,oy-y*k)
    # grid 100 mm, bold 500
    w,h=cr.size
    rng=range(0,int(cfg['L'] if kind=='side' else cfg['W'])+1,100)
    for v in rng:
        px=ox+v*k;bold=(v%500==0)
        d.line([(px,0),(px,h)],fill=(255,255,255) if bold else (150,160,170),width=1)
        if bold:d.text((px+2,h-18),str(v if kind=='side' else v-int(cfg['W']/2)),fill=(255,255,0),font=F(14))
    for v in range(0,int((y1-y0)/k)+1,100):
        py=oy-v*k;bold=(v%500==0);d.line([(0,py),(w,py)],fill=(255,255,255) if bold else (150,160,170),width=1)
        if bold:d.text((4,py-16),str(v),fill=(255,255,0),font=F(14))
    for it in cfg.get(kind,[]):
        col=(255,60,60) if it.get('c') is None else tuple(it['c'])
        if it['t']=='rect':
            a=P(it['x0'],it['y1']);b=P(it['x1'],it['y0']);d.rectangle([min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1])],outline=col,width=3);lp=(min(a[0],b[0]),min(a[1],b[1])-18)
        elif it['t']=='poly':
            pp=[P(*q) for q in it['pts']];d.line(pp+[pp[0]],fill=col,width=3);lp=(min(q[0] for q in pp),min(q[1] for q in pp)-18)
        else:
            c=P(it['x'],it['y']);r=it['r']*k;d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],outline=col,width=3);lp=(c[0]-r,c[1]-r-18)
        d.text(lp,it['label'],fill=(255,230,0),font=F(15),stroke_width=2,stroke_fill=(0,0,0))
    return cr
def run(cid):
    cfg=json.load(open(os.path.join(ROOT,'design/cars/realism',cid+'.json')))
    A=view(cid,'side',cfg);B=view(cid,'rear',cfg)
    W=max(A.width,B.width);im=Image.new('RGB',(W,A.height+B.height+90),(243,238,226));d=ImageDraw.Draw(im)
    d.text((20,12),cfg['title']+' – реализм: замеры (мм), сетка 100 мм, жирная 500',fill=(20,20,20),font=F(26))
    d.text((20,50),'красное = замеренный элемент; подписи = размеры; отсчёт: бок z от носа, зад x от оси, y от земли',fill=(80,80,80),font=F(16))
    im.paste(A,(0,80));im.paste(B,(0,80+A.height+10))
    out=os.path.join(ROOT,'design/blueprints',cid+'_realism.png');im.save(out);print(out,im.size)
for c in sys.argv[1:]:run(c)
