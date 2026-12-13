#!/usr/bin/env python3
"""Clean technical drawing + 3D part table for one car.  usage: clean_sheet.py <id> [id...]
silhouettes: exact from the GLB (z-buffer raster -> traced outline); parts: closed loops from the measured G tables (tools/pipeline/man_<id>.py)
outputs: design/blueprints/<id>_clean.png , design/cars/<id>_parts.json"""
import sys,os,json,math,runpy,numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.normpath(os.path.join(HERE,'..','..'))
sys.path.insert(0,HERE);sys.path.insert(0,os.path.join(ROOT,'tools','pipeline'));import meshlib as M
from cars import CARS
PAPER=(243,239,228);INK=(30,30,30);RED=(180,35,35);GR=(200,196,185);GR5=(150,165,190);BLUE=(40,100,170);PART=(20,70,140);DOOR=(150,60,20)
SS=2;K=0.5
def F(sz):
    for p in('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf','/usr/share/fonts/dejavu/DejaVuSans.ttf'):
        if os.path.exists(p):return ImageFont.truetype(p,sz*SS)
    return ImageFont.load_default()
def sym_loop(loop,step=25):
    """make a closed glass loop left/right symmetric: half width = mean of left & right extent per height"""
    P=np.array(loop,float);ys=np.arange(math.ceil(P[:,1].min()),P[:,1].max(),step);L_=[];R_=[]
    for y in ys:
        xs=[]
        for a,b in zip(P,np.roll(P,-1,0)):
            if (a[1]-y)*(b[1]-y)<=0 and a[1]!=b[1]:xs.append(a[0]+(y-a[1])*(b[0]-a[0])/(b[1]-a[1]))
        if len(xs)>=2:hw=(max(xs)-min(xs))/2;L_.append((-hw,y));R_.append((hw,y))
    return [[round(x),round(y)] for x,y in L_+R_[::-1]]
def clip_x(poly,xc,keep_ge):
    out=[];n=len(poly)
    for i in range(n):
        a,b=poly[i],poly[(i+1)%n];ina=(a[0]>=xc)==keep_ge;inb=(b[0]>=xc)==keep_ge
        if ina:out.append(a)
        if ina!=inb:t=(xc-a[0])/(b[0]-a[0]);out.append((xc,a[1]+t*(b[1]-a[1])))
    return out
class Sheet:
    def __init__(s,W,H,title,sub):
        s.W,s.H=W,H;s.im=Image.new('RGB',(W*SS,H*SS),PAPER);s.d=ImageDraw.Draw(s.im)
        s.d.rectangle([10*SS,10*SS,(W-10)*SS,(H-10)*SS],outline=GR,width=2*SS)
        s.d.text((36*SS,24*SS),title,fill=INK,font=F(34));s.d.text((36*SS,70*SS),sub,fill=(90,90,90),font=F(18))
    def line(s,pts,w=2,c=INK,closed=False):
        p=[(x*SS,y*SS) for x,y in pts]+([(pts[0][0]*SS,pts[0][1]*SS)] if closed else []);s.d.line(p,fill=c,width=max(1,int(w*SS)),joint='curve')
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
    def save(s,p):os.makedirs(os.path.dirname(p),exist_ok=True);s.im.resize((s.W,s.H),Image.LANCZOS).save(p)
def run(cid):
    cfg=CARS[cid];L=cfg['L'];sp=os.path.join(ROOT,'design','blueprints',cid+'_parts','spec.json')
    spec={e['id']:e for e in json.load(open(sp))}
    mp=os.path.join(ROOT,'tools','pipeline','man_%s.py'%cid)
    if os.path.exists(mp):ns=runpy.run_path(mp,run_name='x');man={e['id']:e for e in (ns.get('P_') or ns.get('P'))};rr=ns['rr']
    else:
        import manlib;man={};rr=manlib.rr
    for f in('%s_manual.json'%cid,):
        if os.path.exists(f):os.remove(f)
    glb=os.path.join(ROOT,'public','models','cars','ai',cid+'.glb')
    allT=M.triangles(glb);bodyT,wheelT=M.triangles_split(glb)
    C=M.to_car(allT,L,ref=allT);CB=M.to_car(bodyT,L,ref=allT)
    H_=int(C[...,1].max())+4;HW=int(math.ceil(max(abs(C[...,2].min()),C[...,2].max())))+2;W_=2*HW;LW=int(L)+4
    V={}
    zf,y,xl=C[...,0],C[...,1],C[...,2];Vv=H_-y
    fb=M.raster(xl+HW,Vv,zf,W_,H_,'min');V['front']=dict(depth=fb,sil=M.outlines(np.isfinite(fb)))
    rb=M.raster(xl+HW,Vv,zf,W_,H_,'max');V['rear']=dict(depth=rb,sil=M.outlines(np.isfinite(rb)))     # NB viewer-x for rear = -xl, handled below
    # rear viewer coords: raster with u=-xl
    rb=M.raster(-xl+HW,Vv,zf,W_,H_,'max');V['rear']=dict(depth=rb,sil=M.outlines(np.isfinite(rb)))
    sb=M.raster(L-zf+2,Vv,xl,LW,H_,'min');sbb=M.raster(L-CB[...,0]+2,H_-CB[...,1],CB[...,2],LW,H_,'min')
    V['side']=dict(depth=sb,sil=M.outlines(np.isfinite(sbb)))
    # sheet layout
    n_est=len(cfg['front'])+len(cfg['rear'])+len(cfg['side'])+8;rows=math.ceil(n_est/4);TOP=130+rows*17+60
    PH=int(H_*K);SW=2400;SH=int(TOP+PH+150+PH+130)
    sh=Sheet(SW,SH,cfg['title']+' – čistý technický výkres (obrysy z modelu + změřené díly)','mřížka 50/100 mm (čtverce 100 mm, tučně 500) • počátek: osa auta / země / předek • nejisté prvky čárkovaně a v tabulce s *')
    P_front=(SW*0.25,TOP+PH);P_rear=(SW*0.75,TOP+PH);P_side=(SW*0.5-L*K/2+2*K,TOP+PH+150+PH)
    parts=[]
    def grid(ox,oy,x0,x1,h):
        for gx in range(int(x0//50)*50,int(x1)+1,50):
            sh.line([(ox+gx*K,oy-h*K),(ox+gx*K,oy)],1,GR5 if gx%500==0 else (GR if gx%100==0 else (222,218,208)))
        for gy in range(0,int(h)+1,50):sh.line([(ox+x0*K,oy-gy*K),(ox+x1*K,oy-gy*K)],1,GR5 if gy%500==0 else (GR if gy%100==0 else (222,218,208)))
        for gx in range(int(x0//100)*100,int(x1)+1,100):
            if gx%500!=0:sh.text((ox+gx*K,oy+4),str(abs(gx)//100*100 if False else abs(gx)),9,(130,140,160),'ma')
    for ox,oy in((P_front[0],P_front[1]),(P_rear[0],P_rear[1])):grid(ox,oy,-HW,HW,H_)
    grid(P_side[0],P_side[1],0,L,H_)
    def put_sil(view,ox,oy,uoff):
        for o in V[view]['sil']:sh.line([(ox+(u-uoff)*K,oy-(H_-v)*K) for u,v in o],3,INK,True)
    put_sil('front',*P_front,HW);put_sil('rear',*P_rear,HW);put_sil('side',*P_side,2)
    # wheels (side): tyre over the body line, disc inside
    wz=[w for w in json.load(open(os.path.join(ROOT,'design','data','%s_wheels.json'%cid)))] if os.path.exists(os.path.join(ROOT,'design','data','%s_wheels.json'%cid)) else None
    # wheel centres from tris of wheel nodes
    wc=M.wheel_centres(wheelT,L,allT)
    for zc,yc in wc:
        cx=P_side[0]+(L-zc)*K;cy=P_side[1]-yc*K;r=cfg['wr']
        sh.d.ellipse([(cx-r*K)*SS,(cy-r*K)*SS,(cx+r*K)*SS,(cy+r*K)*SS],fill=PAPER,outline=INK,width=3*SS)
        rd=cfg['disc'];sh.d.ellipse([(cx-rd*K)*SS,(cy-rd*K)*SS,(cx+rd*K)*SS,(cy+rd*K)*SS],outline=INK,width=2*SS)
        sh.d.ellipse([(cx-30*K)*SS,(cy-30*K)*SS,(cx+30*K)*SS,(cy+30*K)*SS],outline=INK,width=SS)
    def sample(view,loops,mapuv):
        d=V[view]['depth'];im=Image.new('L',(d.shape[1],d.shape[0]),0);dr=ImageDraw.Draw(im)
        for l in loops:dr.polygon([mapuv(x,yy) for x,yy in l],fill=255)
        m=np.array(im)>0;v=d[m];v=v[np.isfinite(v)]
        return (float(np.percentile(v,5)),float(np.percentile(v,95))) if len(v) else (None,None)
    n=[0]
    def part(pid,name,view,loops,ox,oy,mapuv,conf=True,door=False):
        n[0]+=1;col=DOOR if door else (PART if conf else (110,110,110))
        for l in loops:
            pts=[(ox+x*K,oy-yy*K) for x,yy in l]
            if conf or door:sh.line(pts,2.4 if door else 2.2,col,True)
            else:sh.dash(pts,1.6,col)
        xs=[p[0] for l in loops for p in l];ys=[p[1] for l in loops for p in l]
        z0,z1=sample(view,loops,mapuv)
        parts.append(dict(n=n[0],id=pid,name=name,view=view,confirmed=conf,x=[round(min(xs)),round(max(xs))],y=[round(min(ys)),round(max(ys))],depth=[None if z0 is None else round(z0),None if z1 is None else round(z1)],loops=[[[round(a),round(b)] for a,b in l] for l in loops]))
        l0=loops[0];cx=ox+(min(x for x,_ in l0)+max(x for x,_ in l0))/2*K;cy=oy-(min(v for _,v in l0)+max(v for _,v in l0))/2*K
        sh.d.ellipse([(cx-9)*SS,(cy-9)*SS,(cx+9)*SS,(cy+9)*SS],fill=PAPER,outline=RED,width=SS);sh.text((cx,cy),str(n[0]),13,RED,'mm')
    fuv=lambda x,yy:(x+HW,H_-yy);suv=lambda u,yy:(u+2,H_-yy)
    for pid in cfg['front']:part(pid,man[pid]['t'],'front',man[pid]['loops'],*P_front,fuv)
    if '30_celni_sklo' in spec:part('30_celni_sklo','Čelní sklo (symetrizováno)','front',[sym_loop([(x,-yy) for x,yy in spec['30_celni_sklo']['loops'][0]])],*P_front,fuv)
    for pid in cfg['rear']:part(pid+'_r',man[pid]['t'],'rear',man[pid]['loops'],*P_rear,fuv)
    if '31_zadni_sklo' in spec:part('31_zadni_sklo','Zadní sklo (symetrizováno)','rear',[sym_loop([(x,-yy) for x,yy in spec['31_zadni_sklo']['loops'][0]])],*P_rear,fuv)
    if cfg.get('auto') or '40_svetlo_predni' in spec:
        for k,nm in(('40_svetlo_predni','Přední světla (z textury, nejisté)'),('41_mlhovka','Mlhovky (z textury, nejisté)')):
            if k in spec and not cfg['front']:part(k,nm,'front',[[(x,-yy) for x,yy in l] for l in spec[k]['loops']],*P_front,fuv,conf=False)
    if '43_zrcatko' in spec and not cfg['front']:
        part('43_zrcatko','Zrcátka (z textury, nejisté)','front',[[(x,-yy) for x,yy in l] for l in spec['43_zrcatko']['loops']],*P_front,fuv,conf=False)
    if '42_svetlo_zadni' in spec:part('42_svetlo_zadni','Zadní světla (z textury, nejisté)','rear',[[(x,-yy) for x,yy in l] for l in spec['42_svetlo_zadni']['loops']],*P_rear,fuv,conf=False)
    # side windows + doors
    wins=[k for k in spec if k.split('_')[0] in('71','72','73')] if not cfg.get('nowin') else [];doors=[k for k in spec if k.split('_')[0] in('74','75')] if not cfg.get('nowin') else []
    for k in wins:part(k,spec[k]['t'],'side',[[(x,-yy) for x,yy in spec[k]['loops'][0]]],*P_side,suv)
    if len(doors)>=2:
        for k in doors:part(k,spec[k]['t'],'side',[[(x,-yy) for x,yy in spec[k]['loops'][0]]],*P_side,suv,conf=False,door=True)
    elif doors:
        d0=[(x,-yy) for x,yy in spec[doors[0]]['loops'][0]];xs=[p[0] for p in d0];lo,hi=min(xs),max(xs);B=hi-(hi-lo)*(1-(cfg.get('bpillar') or .48))
        B=lo+(hi-lo)*(cfg.get('bpillar') or .48)  # rear door = lo..B  (u grows toward the front)
        part('74_dvere_zadni','Dveře zadní (odvozeno z okna; B-sloupek nejistý)','side',[clip_x(d0,B,False)],*P_side,suv,conf=False,door=True)
        part('74_dvere_predni','Dveře přední (odvozeno z okna; B-sloupek nejistý)','side',[clip_x(d0,B,True)],*P_side,suv,conf=False,door=True)
    for r in cfg['side']:
        z0,z1=(L-r['z1'],L-r['z0']) if r['rear'] is False else (r['z0'],r['z1'])
        u0,u1=(L-r['z1'],L-r['z0']) if not r['rear'] else (r['z0'],r['z1'])
        part('side_'+r['name'],r['name']+(' (bokorys, schematicky)' if not r['conf'] else ''),'side',[rr(u0,r['y0'],u1,r['y1'],r['r'])],*P_side,suv,conf=r['conf'])
    # axes, captions, dims
    for ox,oy,t,dx in((P_front[0],P_front[1],'PŘEDEK  (levá strana auta vpravo)',0),(P_rear[0],P_rear[1],'ZADEK  (levá strana auta vlevo)',0),(P_side[0],P_side[1],'BOK – pravá strana (předek vpravo)',L*K/2)):
        sh.text((ox+dx,oy+30),t,22,INK,'ma')
    for ox,oy in((P_front[0],P_front[1]),(P_rear[0],P_rear[1])):
        sh.line([(ox,oy-(H_+30)*K),(ox,oy)],1.4,RED);sh.text((ox+4,oy-(H_+34)*K),'osa auta',14,RED,'ma')
        for g in(-1000,-500,500,1000):sh.text((ox+g*K,oy+4),str(abs(g)),12,BLUE,'ma')
    for g in range(0,int(L)+1,500):sh.text((P_side[0]+g*K,P_side[1]+4),str(g),12,BLUE,'ma')
    ox,oy=P_side;sh.dimh(ox,ox+L*K,oy+94,'%d mm'%round(L))
    wb=wc[-1][0]-wc[0][0] if len(wc)>=2 else 0
    if wb:sh.dimh(ox+(L-wc[-1][0])*K,ox+(L-wc[0][0])*K,oy-(H_+10)*K,'rozvor %d mm'%round(wb))
    sh.dimv(ox-16,oy,oy-(H_-4)*K,'%d mm'%(H_-4));sh.dimh(P_front[0]-HW*K,P_front[0]+HW*K,P_front[1]+84,'%d mm (se zrcátky)'%(2*HW))
    ly=130;sh.text((60,ly-30),'Díly (č. → kód, x/y [mm]; h = z od předku (přední/zadní pohled) / boční vzdálenost od osy (bok); * nejisté)',16,INK)
    cols=[60,640,1220,1800]
    for i,p in enumerate(parts):
        c=cols[i%4];r=ly+(i//4)*17;z=p['depth'];zt='' if z[0] is None else '  h %s…%s'%(z[0],z[1])
        sh.text((c,r),'%d %s%s x %d…%d y %d…%d%s'%(p['n'],p['id'][:20],'' if p['confirmed'] else '*',p['x'][0],p['x'][1],p['y'][0],p['y'][1],zt),12,RED if not p['confirmed'] else INK)
    out=os.path.join(ROOT,'design','blueprints',cid+'_clean.png');sh.save(out)
    json.dump(dict(car=cid,L=L,wheelbase=round(wb),wheel_centres=[[round(a),round(b)] for a,b in wc],frame='y = height from ground; z = distance from nose; front/rear views: x = viewer horizontal (front view: car-left to the right; rear view: car-right to the right), side view: right side of the car, x = L - z (front on the right)',
        silhouettes={v:[[[round(float(u)-(HW if v!='side' else 2)),round(float(H_-w))] for u,w in o] for o in V[v]['sil']] for v in V},parts=parts),open(os.path.join(ROOT,'design','cars',cid+'_parts.json'),'w'),separators=(',',':'))
    print(out,len(parts),'parts',wc)
if __name__=='__main__':
    for c in sys.argv[1:]:run(c)
