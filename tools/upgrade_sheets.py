#!/usr/bin/env python3
"""Upgrade kit catalogue (from public/r3.js zMesh) -> design/upgrades/kits.json + 3-view sheets + per-car scaled tables.
Units in kits.json: u = platform unit (Koncept Z: 46 u = body length, 1 u ~ 101 mm). x forward, y up, z sideways (three.js).
Per car: x_mm = u*Lmm/46, y_mm = u*Lmm/46*sy/sx, z_mm = u*Lmm/46*w/sx  (r3.js zMesh: kit.scale = zs*(sx,sy,w), zs=L/(46*sx))."""
import json,math,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from plane_sheets import Sheet,INK,RED,GR,mm
ROOT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..');OUT=os.path.join(ROOT,'design','upgrades')
# primitive: ('box',sx,sy,sz,x,y,z,rotz) | ('cyl',r,h,axis,x,y,z) | ('foil',chord,thk,span,x,y,z,rotz)
KITS={
 'wing':dict(name='Křídlo GT (wing)',note='profil: Bézier, tětiva 4.6 u (×0.85 skupina), rozpětí 19.6 u (×0.72·w), úhel -0.1 rad, druhý prvek -0.32 rad; boční desky 6.2×3.1 u tl. 0.22; 2 stojky 1.8×4.4 u; gurney 0.12×0.5 u',
   origin=(-19.6,12.1,0),group_scale=(.85,.62,.72),prims=[('foil',4.6,.62,19.6,0,4.5,0,-.1),('foil',4.6*.5,.5,19.6,-1.6,5.4,0,-.32),('box',.12,.5,19.6,-2.25,4.95,0,0),('box',6.2,3.1,.22,-.4,4.9,10,0),('box',6.2,3.1,.22,-.4,4.9,-10,0),('box',1.8,4.4,.5,.3,2.35,5.5,0),('box',1.8,4.4,.5,.3,2.35,-5.5,0)]),
 'duck':dict(name='Ducktail (zadní lipa)',note='plochý box 2×0.45×16 u, sklon -0.18 rad',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',2,.45,16,-20.6,12.45,0,-.18)]),
 'skirts':dict(name='Prahy (boční lišty)',note='2× carbon 18×0.6×0.5 u',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',18,.6,.5,-1.2,3.1,11.45,0),('box',18,.6,.5,-1.2,3.1,-11.45,0)]),
 'scoop':dict(name='Sání na kapotě (scoop)',note='lakovaný box 5×1.1×6 u, sklon -0.06; carbon čelo 0.4×0.8×5',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',5,1.1,6,14.5,10.7,0,-.06),('box',.4,.8,5,17,10.6,0,0)]),
 'flaps':dict(name='Zástěrky (blatníky)',note='2× 0.4×3.6×3.4 u za zadními koly',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.4,3.6,3.4,-21.8,2.6,10,0),('box',.4,3.6,3.4,-21.8,2.6,-10,0)]),
 'blower':dict(name='Kompresor na kapotě (blower)',note='základna 6.5×1.4×5.4, blok 5.6×2.4×4.2, 5 žeber, chrom. sání r1.3/1.5 u v. 2.2, víčko r1.55 v. 0.4',origin=(14.2,10.3,0),group_scale=(1,1,1),prims=[('box',6.5,1.4,5.4,0,.6,0,0),('box',5.6,2.4,4.2,0,2.2,0,0),('cyl',1.4,2.2,'y',.6,4.3,0),('cyl',1.55,.4,'y',.6,5.5,0)]),
 'pipes':dict(name='Boční výfuky (pipes)',note='2× válec r0.5 u, délka 12 u, chrom',origin=(0,0,0),group_scale=(1,1,1),prims=[('cyl',.5,12,'x',-2,2.1,11.6),('cyl',.5,12,'x',-2,2.1,-11.6)]),
 'rally':dict(name='Rally lišta se světly',note='lišta 2×1×13 u + 4 světla 0.6×1.8×2.2 u (x .2, y 15.4, z ±1.5/±4.5), emisivní',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',2,1,13,-1,14.3,0,0)]+[('box',.6,1.8,2.2,.2,15.4,z,0) for z in(-4.5,-1.5,1.5,4.5)]),
 'rails':dict(name='Střešní nosiče (rails)',note='2× 16×0.45×0.5 u',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',16,.45,.5,-6,14,5.6,0),('box',16,.45,.5,-6,14,-5.6,0)]),
 'ladder':dict(name='Žebřík na střeše',note='5 příček 0.3×0.3×11 u, rozteč 3.6 u',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.3,.3,11,-8+i*3.6,14.2,0,0) for i in range(5)]),
 'armor':dict(name='Pancíř (armor)',note='boční pláty 3× 7.4×3.4×0.45 u (x -9,-1,7; y 6.2; z ±12.1), nýty r0.18 u po 2.2 u, čelní/zadní pláty 0.5×2.6×20 u; šířka karoserie ×1.04',origin=(0,0,0),group_scale=(1,1,1),
   prims=[('box',7.4,3.4,.45,x,6.2,z,0) for x in(-9,-1,7) for z in(-12.1,12.1)]+[('box',.5,2.6,20,23.3,4.8,0,0),('box',.5,2.6,20,-23.2,4.8,0,0)]),
 'grill_front':dict(name='Přední rám / bull bar (grill=front)',note='2 vodorovné trubky r0.35 u délka 20 u (y 6.8 a 4, x 23.6), 4 svislé délka 5.6 u (z ±3, ±9.5, y 5.4), 2 šikmé délka 2.4 u',origin=(0,0,0),group_scale=(1,1,1),
   prims=[('cyl',.35,20,'z',23.6,6.8,0),('cyl',.35,20,'z',23.6,4,0)]+[('cyl',.35,5.6,'y',23.6,5.4,z) for z in(-9.5,-3,3,9.5)]),
 'grill_rear':dict(name='Zadní mřížka (grill=both)',note='6 lamel 0.25×0.25×15 u (y 12.9+0.3i, sklon 0.35 rad) + 4 svislé 0.25×2×0.25 u',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.25,.25,15,-19.9,12.9+i*.3,0,.35) for i in range(6)]+[('box',.25,2,.25,-19.8,13.7,z,.35) for z in(-7,-2.3,2.3,7)]),
 'tail_bar':dict(name='Zadní světelná lišta (tl=bar)',note='emisivní 0.2×0.18×17.5 u, y 12.4',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.2,.18,17.5,-20.35,12.4,0,0)]),
 'tail_split':dict(name='Zadní světla split',note='pouzdro 0.35×1.1×4.2 + svítivá část 0.4×0.35×3.8 u (y 11.6/11.75, z ±6.2 ·w), sklon ±0.08; brzdový bod 0.4×0.7×0.7 (z ±7.9)',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.35,1.1,4.2,-20.9,11.6,z,0) for z in(-6.2,6.2)]),
 'tail_round':dict(name='Zadní světla kulatá',note='4× válec r0.95 u, délka 0.3, y 11.4, z ±5.4 a ±8 (·w)',origin=(0,0,0),group_scale=(1,1,1),prims=[('cyl',.95,.3,'x',-20.9,11.4,z) for z in(-8,-5.4,5.4,8)]),
 'tail_vertical':dict(name='Zadní světla svislá',note='pouzdro 0.35×3.4×1.5 u + svítivá 0.4×3×0.9 u (y 10.8, z ±8.6·w)',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.35,3.4,1.5,-20.9,10.8,z,0) for z in(-8.6,8.6)]),
 'exhaust':dict(name='Koncovky výfuku + difuzor',note='koncovky r0.42 u délka 0.9 u (měřítko 0.7) y 4.35, x -22.6, z ±5.4 (nebo ±4.6/±6.2 s křídlem); difuzor = parts/rear_diffuser.glb (viz níže), x -22.4, y 2.9',origin=(0,0,0),group_scale=(1,1,1),prims=[('cyl',.42,.9,'x',-22.6,4.35,z*.9) for z in(-5.4,5.4)]),
 'plate':dict(name='SPZ (přední/zadní)',note='deska 5.2×1.15 u; zadní x -23.15 y 5.6, přední x 23.2 y 3.3',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.05,1.15,5.2,-23.15,5.6,0,0),('box',.05,1.15,5.2,23.2,3.3,0,0)]),
 'intake':dict(name='Sání plástve (intake_honeycomb)',note='3 sací otvory: střed (z 0, š 8, v 1.3, y 3.7), boky (z ±8.2, š 3, v 1.2, y 4, otočení 0.35 rad); parts/intake_honeycomb.glb jednotkový panel 1000×1000 mm',origin=(0,0,0),group_scale=(1,1,1),prims=[('box',.2,1.3,8,40,3.7,0,0),('box',.2,1.2,3,40,4,8.2,0),('box',.2,1.2,3,40,4,-8.2,0)]),
}
PARTS=json.load(open(os.path.join(ROOT,'design','data','_parts.json'))) if os.path.exists(os.path.join(ROOT,'design','data','_parts.json')) else {}
def bbox(it):
    ox,oy,oz=it['origin'];gx,gy,gz=it['group_scale'];mn=[1e9]*3;mx=[-1e9]*3
    for p in it['prims']:
        if p[0]=='box':_,a,b,c,x,y,z,r=p;hx,hy,hz=a/2,b/2,c/2
        elif p[0]=='foil':_,ch,t,sp_,x,y,z,r=p;hx,hy,hz=ch/2,t/2,sp_/2
        else:
            _,r_,h,ax,x,y,z=p;hx,hy,hz={'x':(h/2,r_,r_),'y':(r_,h/2,r_),'z':(r_,r_,h/2)}[ax];r=0
        for sx in(-1,1):
            for sy in(-1,1):
                for sz in(-1,1):
                    px=sx*hx;py=sy*hy;pz=sz*hz;qx=px*math.cos(r)-py*math.sin(r);qy=px*math.sin(r)+py*math.cos(r)
                    v=(ox+(x+qx)*gx,oy+(y+qy)*gy,oz+(z+pz)*gz)
                    for i in range(3):mn[i]=min(mn[i],v[i]);mx[i]=max(mx[i],v[i])
    return mn,mx
def draw_view(sh,it,view,ox,oy,k):
    gx,gy,gz=it['group_scale'];O=it['origin']
    def pr(x,y,z):
        X=O[0]+x*gx;Y=O[1]+y*gy;Z=O[2]+z*gz
        return {'side':(-Z*0+ -X,Y),'top':(-X,Z),'front':(Z,Y)}[view]
    def P(a,b):return (ox+a*k,oy-b*k) if view!='top' else (ox+a*k,oy+b*k)
    for p in it['prims']:
        if p[0]=='box':
            _,a,b,c,x,y,z,r=p;pts=[]
            for sx,sy,sz in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1)) if view!='top' else((-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)):
                if view=='front':pass
                px=sx*a/2;py=sy*b/2;pz=sz*c/2;qx=px*math.cos(r)-py*math.sin(r);qy=px*math.sin(r)+py*math.cos(r)
                pts.append(P(*pr(x+qx,y+qy,z+pz)))
            if view=='front':
                pts=[]
                for sz,sy in((-1,-1),(1,-1),(1,1),(-1,1)):
                    pts.append(P(*pr(x,y+sy*b/2*math.cos(r)+0,z+sz*c/2)))
            sh.line(pts,3,closed=True)
        elif p[0]=='foil':
            _,ch,t,sp_,x,y,z,r=p;pts=[]
            if view=='top':
                for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1)):pts.append(P(*pr(x+sx*ch/2,y,z+sz*sp_/2)))
            elif view=='side':
                for i in range(24):
                    tt=math.pi*i/23;px=-ch/2+ch*i/23;py=t*math.sin(tt)*.5
                    pts.append(P(*pr(x+px*math.cos(r)-py*math.sin(r),y+px*math.sin(r)+py*math.cos(r),z)))
                for i in range(23,-1,-1):
                    px=-ch/2+ch*i/23;py=-t*.1*math.sin(math.pi*i/23)
                    pts.append(P(*pr(x+px*math.cos(r)-py*math.sin(r),y+px*math.sin(r)+py*math.cos(r),z)))
            else:
                for sz in(-1,1):
                    for sy in(-1,1):pts.append(P(*pr(x,y+sy*t/2,z+sz*sp_/2)))
                pts=[pts[0],pts[1],pts[3],pts[2]]
            sh.line(pts,3,closed=True)
        else:
            _,r_,h,ax,x,y,z=p
            if (view=='side' and ax in('x','y')) or (view=='front' and ax in('y','z')) or (view=='top' and ax in('x','z')):
                hx,hy,hz={'x':(h/2,r_,r_),'y':(r_,h/2,r_),'z':(r_,r_,h/2)}[ax]
                if view=='side':hz=0
                elif view=='front':hx=0
                else:hy=0
                sh.line([P(*pr(x+sa*hx,y+sb*hy,z+sc*hz)) for sa,sb,sc in((-1,-1,-1),(1,-1,-1),(1,1,1),(-1,1,1))] if view=='top' else [P(*pr(x+sa*hx,y+sb*hy,z+sa*hz)) for sa,sb in((-1,-1),(1,-1),(1,1),(-1,1))],3,closed=True)
            else:
                n=24;rr=r_
                a_=lambda t:(math.cos(t)*rr,math.sin(t)*rr)
                pts=[]
                for i in range(n):
                    c,s=a_(2*math.pi*i/n)
                    if view=='side':pts.append(P(*pr(x+c,y+s,z)))
                    elif view=='front':pts.append(P(*pr(x,y+s,z+c)))
                    else:pts.append(P(*pr(x+c,y,z+s)))
                sh.line(pts,3,closed=True)
def sheet(id,it):
    mn,mx=bbox(it);U=101
    dx,dy,dz=[(mx[i]-mn[i])*U for i in range(3)]
    sh=Sheet(f"Modernizace – {it['name']}",f"{id} • rozměry na platformě Koncept Z (1 u = {U} mm): d {round(dx)} × v {round(dy)} × š {round(dz)} mm • ",1600,1000)
    def ext(view):
        a_,b_={'side':(0,1),'top':(0,2),'front':(2,1)}[view];return mx[a_]-mn[a_],mx[b_]-mn[b_],(mn[a_]+mx[a_])/2,(mn[b_]+mx[b_])/2
    import textwrap
    for view,(cx0,cy0,W,H,lab) in {'side':(400,330,640,330,'bokorys (předek vlevo)'),'top':(1180,330,640,330,'půdorys'),'front':(780,700,1100,230,'pohled zepředu')}.items():
        w,h,ca,cb=ext(view);k=min(W/max(w,.5),H/max(h,.5),70)
        if view=='side':draw_view(sh,it,view,cx0+ca*k,cy0+cb*k,k)
        elif view=='top':draw_view(sh,it,view,cx0+ca*k,cy0-cb*k,k)
        else:draw_view(sh,it,view,cx0-ca*k,cy0+cb*k,k)
        sh.text((cx0-W/2,cy0-H/2-30),lab+f"   (měřítko {round(k*100/101)} px/100 mm)",18,INK)
    for i,l in enumerate(textwrap.wrap(it['note'],120)):sh.text((60,900+i*26),l,19,INK)
    sh.text((60,860),'u = jednotka platformy Koncept Z; mm na autě = u × délka_auta/46 (tabulky per auto v design/cars/<id>.md)',17,GR)
    os.makedirs(OUT,exist_ok=True);sh.save(os.path.join(OUT,f'{id}.png'))
    return dict(id=id,name=it['name'],note=it['note'],origin=it['origin'],group_scale=it['group_scale'],prims=it['prims'],bbox_u=[[round(v,2) for v in mn],[round(v,2) for v in mx]],size_mm_koncept=[round(dx),round(dy),round(dz)])
if __name__=='__main__':
    out={k:sheet(k,v) for k,v in KITS.items()}
    json.dump(out,open(os.path.join(OUT,'kits.json'),'w'),indent=1,ensure_ascii=False);print(len(out),'kits')
