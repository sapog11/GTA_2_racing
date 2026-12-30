"""Bolt-on armour fitted to each garage car. Nodes A1 (level 1) and A2 (added on level 2), one palette material.
blender -b -P armor.py -- golfik felda ...   (writes models/cars/ai/<id>_arm.glb + preview D:/Usti_tmp/arm/<id>_p.png)"""
import bpy,bmesh,math,os,sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(HERE,'..','..','public','models','cars','ai')
# win: side windows (x,z); ws: windscreen top/bottom x; roof, hood: x range
C={
'civka':dict(win=[[(-.33,.228),(-.30,.295),(-.12,.308),(-.115,.225)],[(-.095,.225),(-.10,.308),(-.005,.30),(.13,.225)]],ws=(.03,.165),roof=(-.30,-.02),hood=(.235,.37),xd=-.10,z1=.175),
'dzip':dict(win=[[(-.18,.297),(-.17,.385),(-.035,.385),(-.02,.297)],[(.005,.297),(.005,.385),(.125,.385),(.18,.297)],[(-.385,.30),(-.355,.38),(-.215,.38),(-.205,.30)]],ws=(.135,.225),roof=None,hood=(.25,.41),xd=.0,z1=.24),
'krosik':dict(win=[[(-.21,.272),(-.185,.33),(-.05,.34),(-.04,.265)],[(-.018,.262),(-.03,.34),(.055,.33),(.15,.26)]],ws=(.10,.215),roof=(-.27,.04),hood=(.285,.41),xd=-.03,z1=.20),
'felda':dict(win=[[(-.385,.262),(-.345,.345),(-.305,.35),(-.305,.262)],[(-.285,.258),(-.225,.36),(-.08,.365),(-.068,.258)],[(-.045,.258),(-.055,.365),(.04,.36),(.16,.258)]],ws=(.07,.19),roof=(-.30,.03),hood=(.26,.41),xd=-.06,z1=.195),
'golfik':dict(win=[[(-.342,.236),(-.318,.318),(-.15,.332),(-.143,.225)],[(-.125,.222),(-.13,.332),(-.0,.322),(.145,.222)]],ws=(.055,.195),roof=(-.33,.01),hood=(.26,.39),xd=-.13,z1=.175),
'bavorak':dict(win=[[(-.25,.222),(-.17,.276),(-.09,.283),(-.08,.216)],[(-.062,.214),(-.07,.283),(.0,.273),(.085,.21)]],ws=(.035,.165),roof=(-.19,-.01),hood=(.23,.38),xd=-.07,z1=.165),
'imprezka':dict(win=[[(-.26,.232),(-.21,.305),(-.09,.312),(-.078,.225)],[(-.055,.223),(-.06,.312),(.035,.298),(.145,.216)]],ws=(.06,.195),roof=(-.22,.02),hood=None,xd=-.07,z1=.175),
'supka':dict(win=[[(-.215,.226),(-.15,.262),(-.08,.274),(-.078,.212)],[(-.06,.21),(-.06,.275),(-.005,.27),(.075,.207)]],ws=(.025,.16),roof=(-.14,-.02),hood=(.22,.37),xd=-.07,z1=.165),
'koncept':dict(win=[[(-.06,.212),(-.07,.25),(.03,.246),(.115,.207)]],ws=(.035,.165),roof=(-.15,.0),hood=(.26,.37),xd=-.02,z1=.155),
'koncept2':dict(win=[[(-.085,.168),(-.055,.193),(.045,.196),(.125,.168)]],ws=(.055,.180),roof=(-.13,.03),hood=(.225,.335),xd=.0,z1=.140)}
# G: grille cover (half width, z0, z1); R: rear window cover ('x-',half low,half high,z0,z1) or ('z',half rear,half front,x0,x1); W: 'roof' | 'boot' | 'stock'
X={'civka':((.088,.142,.174),('x-',.125,.105,.238,.302),'roof'),'dzip':((.10,.198,.252),('x-',.115,.105,.31,.375),'roof'),'krosik':((.10,.075,.112),('x-',.145,.115,.282,.345),'roof'),'felda':((.094,.168,.206),('x-',.15,.12,.275,.35),'roof'),
'golfik':((.088,.143,.173),('x-',.13,.105,.24,.312),'roof'),'bavorak':((.075,.135,.169),('z',.115,.10,-.30,-.205),'boot'),'imprezka':((.078,.128,.165),('z',.115,.10,-.32,-.235),None),'supka':((.072,.128,.157),('z',.10,.085,-.265,-.16),None),'koncept':((.12,.062,.10),('z',.10,.085,-.31,-.17),None),'koncept2':((.085,.036,.071),('z',.10,.085,-.30,-.18),None)}
PAL=[('steel',(.35,.36,.38),.45,.46),('iron',(.50,.505,.515),.45,.52),('edge',(.64,.645,.655),.55,.38),('rivet',(.74,.74,.75),.6,.32),('dark',(.14,.145,.155),.2,.6),('slit',(.012,.013,.016),.0,.16),('carbon',(.33,.34,.36),.45,.42),('red',(.62,.05,.05),.1,.4)]  # sRGB
IX={p[0]:i for i,p in enumerate(PAL)}; N=len(PAL)
LZ={'krosik':(.166,.198),'felda':(.176,.214),'golfik':(.156,.188),'civka':(.150,.182),'imprezka':(.162,.194),'bavorak':(.146,.176),'supka':(.140,.170),'koncept':(.118,.158),'koncept2':(.088,.108)}
def heavy(id,c,g,A,B,V,zr,zf,MI,height,w,x0,x1,sill,zb,zt):
    """full battle kit: front ram and rear ram that follow the bumper, lamp guards, wheel skirts, body frame, mirror shells"""
    def hull(P):
        P=sorted(set(P)); r=[]
        for Q in(P,P[::-1]):
            h=[]
            for p in Q:
                while len(h)>1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0: h.pop()
                h.append(p)
            r+=h[:-1]
        return r
    def path(end,za,zc,cut,n=41,sm=3):
        """symmetric outline of the nose or tail between two heights, cut = where it ends on the side"""
        P=[((v.x if end>0 else -v.x),abs(v.y)) for v in V if za<=v.z<=zc and (v.x if end>0 else -v.x)>cut]
        P+=[(x,-y) for x,y in P]; h=hull([(round(x,4),round(y,4)) for x,y in P]); h=[p for p in h if p[1]>=-1e-6]; h.sort(key=lambda p:math.atan2(p[1],p[0]-cut)); h=[(h[0][0],0)]+[p for p in h if p[1]>.002]
        h=[p for p in h if p[0]>cut+.004]+[(cut,max(p[1] for p in h))]
        def rs(h,n):
            L=[0]
            for a,b in zip(h,h[1:]): L.append(L[-1]+math.dist(a,b))
            o=[];k=0
            for i in range(n):
                s=L[-1]*i/(n-1)
                while k<len(h)-2 and L[k+1]<s: k+=1
                t=(s-L[k])/((L[k+1]-L[k]) or 1); o.append((h[k][0]+(h[k+1][0]-h[k][0])*t,h[k][1]+(h[k+1][1]-h[k][1])*t))
            return o
        q=rs(h,n//2+1)
        for _ in range(sm): q=[q[0]]+[tuple(.25*a[k]+.5*b[k]+.25*c_[k] for k in(0,1)) for a,b,c_ in zip(q,q[1:],q[2:])]+[q[-1]]
        q=q[::-1]+[(x,-y) for x,y in q[1:]]; N_=[]
        for i in range(len(q)): a,b=q[max(0,i-1)],q[min(len(q)-1,i+1)]; d=math.dist(a,b) or 1; nx,ny=(b[1]-a[1])/d,-(b[0]-a[0])/d; s_=1 if nx*(q[i][0]-cut)+ny*q[i][1]>=0 else -1; N_.append((nx*s_,ny*s_))
        return q,N_
    def sweep(end,q,N_,prof,col,i0=0,i1=None,prow=0,cap='edge',cols=None):
        i1=len(q)-1 if i1 is None else i1; R=[]
        for i in range(i0,i1+1):
            x,y=q[i]; pr=prow*max(0,1-abs(y)/(w*.8)); r=[]
            for z,o in prof: X_=x+N_[i][0]*o+pr*(1 if o>0 else 0); r.append(A2.bm.verts.new((X_*end,y+N_[i][1]*o,z)))
            R.append(r)
        m=len(prof)
        for a,b in zip(R,R[1:]):
            for k in range(m): k2=(k+1)%m; A2.f((a[k],a[k2],b[k2],b[k]),(cols[k] if cols else col))
        for r in(R[0],R[-1]): A2.f(r,cap)
        return R
    def rivet(p,nn,r=.0052):
        nn=Vector(nn).normalized(); X_=nn.orthogonal().normalized(); Y_=nn.cross(X_); K=6; lo,hi=[[A2.bm.verts.new(Vector(p)+(X_*math.cos(6.2832*k/K)+Y_*math.sin(6.2832*k/K))*r*q+nn*h) for k in range(K)] for q,h in((1,-.0008),(.62,.0028))]
        for k in range(K): j=(k+1)%K; A2.f((lo[k],lo[j],hi[j],hi[k]),'rivet',True)
        A2.f(hi,'rivet')
    A2=B; koncept=id.startswith('koncept')
    for end,WL in((1,zf),(-1,zr)):
        cut=(max(a[1] for a in WL)+.020) if end>0 else -(min(a[0] for a in WL)-.020); far=x1 if end>0 else -x0
        z0=max(.030,zb-.020) if id!='dzip' else .105; zt={'koncept2':.080,'koncept':.112}.get(id,zt); z1=zt+(.006 if end>0 else .010); cut=min(cut,far-.05)
        q,N_=path(end,z0,z1+.01,cut); n=len(q); H=z1-z0; pr=.016 if end>0 else .004
        # main shell: tucked under, broad inclined face, top lip
        P=[(z0,-.010),(z0+.004,.006),(z0+H*.30,.021),(z0+H*.74,.021),(z1,.011),(z1+.002,-.010)]
        sweep(end,q,N_,P,'steel',prow=pr,cols=['dark','iron','iron','iron','edge','dark'])
        # recessed air slots between the ribs, two rows
        for za,zc in((z0+H*.36,z0+H*.46),(z0+H*.58,z0+H*.68)):
            for i in range(2,n-3,3):
                if i+2>n-2 or abs(q[i+1][1])<.075: continue
                sweep(end,q,N_,[(za,.0205),(za+.0008,.0216),(zc-.0008,.0216),(zc,.0205)],'slit',i,i+2,prow=pr,cap='slit')
        # vertical ribs
        for i in range(1,n-1,3):
            x,y=q[i]
            if abs(y)<.070: continue
            i_=max(0,min(n-2,i)); a=[(z0+.002,.004),(z0+H*.28,.022),(z0+H*.30,.0285),(z0+H*.76,.0285),(z1+.004,.013),(z1+.004,.004)]
            t=.0042; tx,ty=-N_[i][1],N_[i][0]; pp=pr*max(0,1-abs(y)/(w*.8)); RR=[[A2.bm.verts.new(((x+N_[i][0]*o+pp+tx*t*s)*end,y+N_[i][1]*o+ty*t*s,z)) for z,o in a] for s in(-1,1)]
            for k in range(len(a)): k2=(k+1)%len(a); A2.f((RR[0][k],RR[0][k2],RR[1][k2],RR[1][k]),'edge')
            A2.f(RR[0],'steel'); A2.f(RR[1],'steel')
            rivet(((x+N_[i][0]*.0285+pp)*end,y+N_[i][1]*.0285,z0+H*.53),(N_[i][0]*end,N_[i][1],0),.0036)
        # red tow hooks
        for sg in(-1,1):
            i=min(range(n),key=lambda k:abs(q[k][1]-sg*.066)); x=q[i][0]+pr*.6
            A2.slab([((x+.012)*end,z0+H*.10),((x+.034)*end,z0+H*.12),((x+.040)*end,z0+H*.26),((x+.030)*end,z0+H*.36),((x+.012)*end,z0+H*.38)],sg*.066-.004,sg*.066+.004,'red')
        # lamp guards: three flat bars that wrap the corner, tied by uprights
        gz=LZ.get(id,(g[1]-.004,g[2]+.004)) if end>0 else ({'dzip':(.20,.265),'krosik':(.232,.262),'felda':(.19,.245)}.get(id,(.165,.205)))
        if koncept and end<0: gz=(.150,.180) if id=='koncept' else(.108,.142)
        q2,N2=path(end,gz[0]-.012,gz[1]+.012,far-.075,n=41); yi=.098; I=[i for i in range(len(q2)) if q2[i][1]>yi]; J=[i for i in range(len(q2)) if q2[i][1]<-yi]
        for S_ in(I,J):
            if len(S_)<3: continue
            for k in range(3):
                z=gz[0]+(gz[1]-gz[0])*k/2; h=.0032; sweep(end,q2,N2,[(z-h,.002),(z-h,.0095),(z-h*.5,.0115),(z+h*.5,.0115),(z+h,.0095),(z+h,.002)],'steel',S_[0],S_[-1])
            for i in(S_[0],S_[len(S_)//2],S_[-1]):
                x,y=q2[i]; nx,ny=N2[i]; tx,ty=-ny,nx; za,zc=gz[0]-.008,gz[1]+.008; RR=[[A2.bm.verts.new(((x+nx*o+tx*.0045*s)*end,y+ny*o+ty*.0045*s,z)) for z,o in((za,-.004),(za,.012),(za+.003,.0145),(zc-.003,.0145),(zc,.012),(zc,-.004))] for s in(-1,1)]
                for k in range(6): k2=(k+1)%6; A2.f((RR[0][k],RR[0][k2],RR[1][k2],RR[1][k]),'edge')
                A2.f(RR[0],'edge'); A2.f(RR[1],'edge')
                for z in(za+.005,zc-.005): rivet(((x+nx*.0145)*end,y+ny*.0145,z),(nx*end,ny,0),.003)
    # wheel skirts: angular plate over the arch, open below so that the wheel can steer
    for WL,rear in((zf,0),(zr,1)):
        a=min(p[0] for p in WL); b=max(p[1] for p in WL); r=(b-a)/2; cx=(a+b)/2; cz=max(p[2] for p in WL)-r
        ys=max(abs(v.y) for v in V if abs(v.x-cx)<r*1.35 and cz-.01<v.z<cz+r*1.5)
        ro=r*1.42; ht=[h for h in(height('z',cx+dx,sg*w*.80,.05) for dx in(-r*.6,0,r*.6) for sg in(-1,1)) if h]; lim=min(cz+r*1.36,(min(ht) if ht else 9)+.004+(.010 if koncept and not rear else 0))
        for sg in(-1,1):
            S_=[]; K=20; F_=[]
            for i in range(K+1):
                if rear: # nearly closed cover
                    u=-1+2*i/K; x=cx+ro*u; top=min(lim,cz+r*.10+(1-abs(u))*r*3.0); bot=cz+r*.02; p,q_=(x,bot),(x,max(top,bot+.012))
                else:
                    th=math.radians(6+168*i/K); cs,sn=math.cos(th),math.sin(th); k=min(ro/max(abs(cs),1e-3),(lim-cz)/max(sn,1e-3),ro*1.13); p,q_=(cx+r*.99*cs,cz+r*.99*sn),(cx+k*cs,cz+k*sn)
                e=lambda t,y:Vector((p[0]+(q_[0]-p[0])*t,sg*y,p[1]+(q_[1]-p[1])*t)); yo=ys+.012; S_.append([e(0,ys-.010),e(0,yo-.004),e(.06,yo),e(.90,yo-.001),e(1,yo-.006),e(1,ys-.014)]); F_.append((p,q_,yo))
            A2.loft(S_,'iron','edge')
            for i in range(1,K,3 if not rear else 4):
                p,q_,yo=F_[i]; 
                for t in((.82,) if not rear else (.12,.84)): rivet((p[0]+(q_[0]-p[0])*t,sg*(yo-.0005),p[1]+(q_[1]-p[1])*t),(0,sg,0),.0045)
            if rear: # raised rib and hub plate
                zc=cz+r*.62; A2.slab([(cx-r*.62,zc-.006),(cx+r*.62,zc-.006),(cx+r*.55,zc+.006),(cx-r*.55,zc+.006)],sg*(ys+.010),sg*(ys+.018),'edge')
    # body frame: flat beams from the scuttle over the roof edge to the tail, B pillar and two cross members
    if c['ws']: xa,xb=c['ws']
    else: xa,xb=(.03,.17)
    rx=c['roof'][0] if c['roof'] else -.36; k,h0,h1,p0,p1=X[id][1]
    xe=(p0-.02) if k=='z' else rx-.010; hw=.128 if id not in('supka','koncept','koncept2') else .108; hb=min(w*.93,hw+.034)
    def beam(P3,up,wd=.013,t=.0105,col='steel'):
        S_=[]
        for i,p in enumerate(P3):
            a,b=P3[max(0,i-1)],P3[min(len(P3)-1,i+1)]; T_=(b-a).normalized(); U=up(p); U=(U-T_*U.dot(T_)).normalized(); Q_=T_.cross(U); s=wd/2
            S_.append([p+Q_*u*s+U*v for u,v in((-1,-.006),(-1,t*.65),(-.62,t),(.62,t),(1,t*.65),(1,-.006))])
        A2.loft(S_,col,'edge'); L_=0
        for i in range(1,len(P3)-1):
            L_+=(P3[i]-P3[i-1]).length
            if L_>.075: L_=0; p=P3[i]; T_=(P3[i+1]-P3[i-1]).normalized(); U=up(p); U=(U-T_*U.dot(T_)).normalized(); rivet(p+U*t,U,.0036)
    for sg in(-1,1):
        P3=[]; n=34
        for i in range(n+1):
            x=(xb+.012)+(xe-xb-.012)*i/n
            y=hw+(hb-hw)*max(0,min(1,(x-xa)/(xb-xa))) if x>xa else hw+((hb-hw)*.8*max(0,min(1,(rx-x)/max(.02,rx-xe))) if k=='z' else 0)
            h=height('z',x,sg*y,.05); P3.append(Vector((x,sg*y,h if h else (P3[-1].z if P3 else .2))))
        for _ in range(5):
            Zs=[p.z for p in P3]
            for i in range(1,n): P3[i].z=max(Zs[i]-.001,.25*Zs[i-1]+.5*Zs[i]+.25*Zs[i+1])
        beam(P3,lambda p:Vector((0,sg*.55,1)))
        if koncept: continue
        # B pillar
        zt_=max(p.z for p in P3)-.006; P4=[]
        for i in range(15):
            z=sill+.004+(zt_-sill-.004)*i/14; y=height('y+' if sg>0 else 'y-',xd_(c),z,.05); P4.append(Vector((xd_(c),sg*(y if y else hw),z)))
        for _ in range(4):
            Ys=[abs(p.y) for p in P4]
            for i in range(1,14): P4[i].y=sg*max(Ys[i]-.002,.25*Ys[i-1]+.5*Ys[i]+.25*Ys[i+1])
        for p in P4:
            if p.z<c['z1']+.004: p.y+=sg*.0075
        beam(P4,lambda p:Vector((0,sg,.25)),wd=.015)
    for x in((xa-.004),(rx-.004)):
        P5=[]
        for i in range(17): y=-hw+2*hw*i/16; h=height('z',x,y,.05); P5.append(Vector((x,y,h or .3)))
        beam(P5,lambda p:Vector((0,0,1)),wd=.014)
    # mirror shells: bevelled armour cap from the front, glass stays open
    if not MI:
        q=[p for p in V if p.z>c['z1']+.020 and c['xd']+.04<p.x<.30]; m=max(abs(p.y) for p in q); q=[p for p in q if abs(p.y)>m-.026]
        zz=sorted(p.z for p in q); xx=sorted(p.x for p in q); a,b=zz[len(zz)//20],zz[-1-len(zz)//20]; e,f_=xx[len(xx)//20],xx[-1-len(xx)//20]; print('MBOX',id,round(b-a,3),round(f_-e,3),round(m-w,3))
        if m-w>.012 and b-a<.075: MI=[[p for p in q if a-.004<=p.z<=b+.004 and e-.004<=p.x<=f_+.004]]
    print('MIR',id,[len(q) for q in MI])
    for sg in(-1,1):
        P=[p for q in MI for p in q if p.y*sg>0]
        if not P: continue
        ym=sorted(abs(p.y) for p in P); ya,yb=ym[len(ym)//3],ym[-1]; ya=ya if koncept else min(ya,yb-.046); Q_=[p for p in P if abs(p.y)>=ya]; e=.006
        a,b=min(p.x for p in Q_),max(p.x for p in Q_); za,zc=min(p.z for p in Q_),max(p.z for p in Q_); xm=a+(b-a)*.25; S_=[]
        for x,k_ in((xm,1),(b-(b-a)*.25,1),(b+e,.72)):
            cy,cz_=(ya+yb)/2,(za+zc)/2; hy,hz=(yb-ya)/2+e,(zc-za)/2+e; S_.append([Vector((x,sg*(cy+hy*k_*u),cz_+hz*k_*v)) for u,v in((-1,-.6),(-.75,-1),(.75,-1),(1,-.6),(1,.6),(.75,1),(-.75,1),(-1,.6))])
        A2.loft(S_[1:],'steel','steel'); R0=[[A2.bm.verts.new(p) for p in s_] for s_ in S_[:2]]
        for i in range(8): j=(i+1)%8; A2.f((R0[0][i],R0[0][j],R0[1][j],R0[1][i]),'steel')
        rivet((b-(b-a)*.35,sg*(yb+e),(za+zc)/2),(0,sg,0),.003)
xd_=lambda c:c['xd']
def run(id):
    c=C[id]; bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=os.path.join(D,(id+'_b' if id.startswith('koncept') else id)+'.glb')); bpy.context.view_layer.update()
    V=[];F=[];WH=[];MI=[]
    for o in S.objects:
        if o.type!='MESH': continue
        P=[o.matrix_world@v.co for v in o.data.vertices]
        if o.name.startswith('Wheel') or(o.parent and o.parent.name.startswith('Wheel')): WH.append((min(p.x for p in P),max(p.x for p in P),max(p.z for p in P))); continue
        if 'Mirror' in o.name: MI.append(P); continue
        k=len(V); V+=P; F+=[[k+i for i in p.vertices] for p in o.data.polygons]
    T=BVHTree.FromPolygons(V,F); x0=min(v.x for v in V); x1=max(v.x for v in V); zr=[w for w in WH if w[1]<0]; zf=[w for w in WH if w[0]>0]
    xr=max(w[1] for w in zr)+.022; xf=min(w[0] for w in zf)-.022
    img=lambda nm,f,cs:mkimg(nm,f,cs)
    def mkimg(nm,f,cs):
        im=bpy.data.images.new(nm,N*4,4); im.colorspace_settings.name=cs; im.pixels=[q for y in range(4) for i in range(N*4) for q in list(f(PAL[i//4]))+[1]]; im.pack(); return im
    M=bpy.data.materials.new('ArmM'); M.use_nodes=True; nt=M.node_tree; B=nt.nodes['Principled BSDF']; a=nt.nodes.new('ShaderNodeTexImage'); a.image=mkimg('arm_c',lambda p:p[1],'sRGB'); a.interpolation='Closest'; nt.links.new(a.outputs[0],B.inputs['Base Color'])
    b=nt.nodes.new('ShaderNodeTexImage'); b.image=mkimg('arm_mr',lambda p:(1,p[3],p[2]),'Non-Color'); b.interpolation='Closest'; sp=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(b.outputs[0],sp.inputs[0]); nt.links.new(sp.outputs[1],B.inputs['Roughness']); nt.links.new(sp.outputs[2],B.inputs['Metallic'])
    # projection: ax 'y+','y-','x+','x-','z' ; a,b plane coords -> point & outward dir
    PR={'y-':(lambda a,b,h:Vector((a,-h,b)),Vector((0,-1,0))),'y+':(lambda a,b,h:Vector((a,h,b)),Vector((0,1,0))),'x+':(lambda a,b,h:Vector((h,a,b)),Vector((1,0,0))),'x-':(lambda a,b,h:Vector((-h,a,b)),Vector((-1,0,0))),'z':(lambda a,b,h:Vector((a,b,h)),Vector((0,0,1)))}
    def height(ax,a,b,lim):
        f,d=PR[ax]; r=T.ray_cast(f(a,b,1.0),-d); 
        if r[0] is None: return None
        h=1.0-r[3]; return h if h>lim else None
    def field(ax,G,lim,sm,hi=9):
        """heights on a grid, holes filled, smoothed, lifted so that it does not sink into the body"""
        R=len(G); K=len(G[0]); H=[[(lambda q:None if q is None or q>hi else q)(height(ax,*p,lim)) for p in r] for r in G]
        for _ in range(40):
            if all(h is not None for r in H for h in r): break
            H2=[r[:] for r in H]
            for i in range(R):
                for j in range(K):
                    if H[i][j] is None:
                        q=[H[y][x] for y,x in((i-1,j),(i+1,j),(i,j-1),(i,j+1)) if 0<=y<R and 0<=x<K and H[y][x] is not None]
                        if q: H2[i][j]=sum(q)/len(q)
            H=H2
        if any(h is None for r in H for h in r): return None
        Z=[r[:] for r in H]
        for _ in range(sm):
            Q=[r[:] for r in Z]
            for i in range(R):
                for j in range(K):
                    # linear extrapolation outside keeps the edge slope
                    g=lambda y,x:Z[y][x] if 0<=y<R and 0<=x<K else None
                    v=[]
                    for (p,q) in(((i-1,j),(i+1,j)),((i,j-1),(i,j+1))):
                        A,E=g(*p),g(*q)
                        if A is not None and E is not None: v.append((A+E)/2)
                    if v: Q[i][j]=.4*Z[i][j]+.6*sum(v)/len(v)
            Z=Q
        d=sorted(H[i][j]-Z[i][j] for i in range(R) for j in range(K)); up=max(0,d[int(len(d)*.96)]); return [[z+up for z in r] for r in Z]
    class P:
        def __init__(s): s.bm=bmesh.new(); s.uv=s.bm.loops.layers.uv.new('UVMap')
        def f(s,vs,c,sm=False):
            try: q=s.bm.faces.new(vs)
            except ValueError: return
            for l in q.loops: l[s.uv].uv=((IX[c]+.5)/N,.5)
            q.smooth=sm
        def bolt(s,ax,a,b,h,r=.0042):
            f,d=PR[ax]; R=[[s.bm.verts.new(f(a+k*math.cos(i*math.pi/3),b+k*math.sin(i*math.pi/3),h+z)) for i in range(6)] for k,z in((r,-.001),(r,.0028),(r*.55,.0045))]
            for q in range(2):
                for i in range(6): j=(i+1)%6; s.f((R[q][i],R[q][j],R[q+1][j],R[q+1][i]),'bolt',True)
            s.f(R[2],'bolt',True)
        def plate(s,ax,Q,lim,t=.008,nu=14,nv=6,ch=.14,cv=.22,bev=.0035,col='steel',bolts=None,sm=10,gap=.0015,slit=None,vs=None,hi=9,rv=(3,3)):
            """Q: corners (a,b) order u0v0,u1v0,u1v1,u0v1 ; octagonal patch over the body"""
            cu=ch
            vs=vs or [0,cv]+[cv+(1-2*cv)*i/(nv-2) for i in range(1,nv-2)]+[1-cv,1]
            def pt(u,v): a=[(1-v)*((1-u)*Q[0][k]+u*Q[1][k])+v*((1-u)*Q[3][k]+u*Q[2][k]) for k in(0,1)]; return tuple(a)
            G=[]
            for v in vs:
                m=cu*(1 if v in(0,1) else 0); G.append([pt(m+(1-2*m)*j/(nu-1),v) for j in range(nu)])
            Z=field(ax,G,lim,sm,hi)
            if Z is None: print('MISS',id,ax,Q); return None
            fn,_=PR[ax]; R=len(G); ca=sum(p[0] for p in Q)/4; cb=sum(p[1] for p in Q)/4
            def ins(p,k): d=math.hypot(p[0]-ca,p[1]-cb) or 1; return (p[0]-(p[0]-ca)/d*k,p[1]-(p[1]-cb)/d*k)
            edge=lambda i,j:i in(0,R-1) or j in(0,nu-1)
            top=[[s.bm.verts.new(fn(*(ins(G[i][j],bev*1.3) if edge(i,j) else G[i][j]),Z[i][j]+gap+t)) for j in range(nu)] for i in range(R)]
            hole=set()
            if slit:
                for r0,j0,j1 in slit: hole|={(r0,j) for j in range(j0,j1)}
            for i in range(R-1):
                for j in range(nu-1):
                    if (i,j) not in hole: s.f((top[i][j],top[i][j+1],top[i+1][j+1],top[i+1][j]),col,True)
            for r0,j0,j1 in slit or []:
                lp=[(r0,j) for j in range(j0,j1+1)]+[(r0+1,j) for j in range(j1,j0-1,-1)]; U=[s.bm.verts.new(top[i][j].co) for i,j in lp]; W=[s.bm.verts.new(fn(*ins(G[i][j],0),Z[i][j]+gap+t*.25)) for i,j in lp]; n=len(lp)
                for q in range(n): w=(q+1)%n; s.f((U[q],U[w],W[w],W[q]),'edge')
                m=j1-j0
                for q in range(m): s.f((W[q],W[q+1],W[n-2-q],W[n-1-q]),'slit')
            loop=[(0,j) for j in range(nu)]+[(i,nu-1) for i in range(1,R)]+[(R-1,j) for j in range(nu-2,-1,-1)]+[(i,0) for i in range(R-2,0,-1)]
            E=[s.bm.verts.new(fn(*G[i][j],Z[i][j]+gap+t-bev)) for i,j in loop]; K=[s.bm.verts.new(fn(*G[i][j],Z[i][j]-.004)) for i,j in loop]; I=[s.bm.verts.new(top[i][j].co) for i,j in loop]
            for q in range(len(loop)): w=(q+1)%len(loop); s.f((I[q],I[w],E[w],E[q]),'edge'); s.f((E[q],E[w],K[w],K[q]),'dark')
            if rv:
                nr,nc=rv; pts=[]
                for q in range(nc): pts+=[(.075+.85*q/(nc-1),.075),(.075+.85*q/(nc-1),.925)]
                for q in range(1,nr-1): pts+=[(.045,.075+.85*q/(nr-1)),(.955,.075+.85*q/(nr-1))]
                for uu,vv in pts:
                    i=min(range(R-1),key=lambda k:abs((vs[k]+vs[k+1])/2-vv)); fv=min(1,max(0,(vv-vs[i])/(vs[i+1]-vs[i]))); jf=uu*(nu-1); j=min(nu-2,int(jf)); fu=jf-j
                    L2=lambda A,B,C_,D_:(A.co*(1-fu)+B.co*fu)*(1-fv)+(C_.co*(1-fu)+D_.co*fu)*fv
                    a_,b_,c_,d_=top[i][j],top[i][j+1],top[i+1][j],top[i+1][j+1]; o_=L2(a_,b_,c_,d_); nn=(b_.co-a_.co).cross(c_.co-a_.co).normalized(); fr=(fn(*ins(G[i][j],0),Z[i][j]+1)-fn(*ins(G[i][j],0),Z[i][j])); nn=nn if nn.dot(fr)>0 else -nn
                    X_=nn.orthogonal().normalized(); Y_=nn.cross(X_); K=6; r_=.0052
                    lo=[s.bm.verts.new(o_+(X_*math.cos(6.2832*k/K)+Y_*math.sin(6.2832*k/K))*r_-nn*.0005) for k in range(K)]; hi_=[s.bm.verts.new(o_+(X_*math.cos(6.2832*k/K)+Y_*math.sin(6.2832*k/K))*r_*.62+nn*.0028) for k in range(K)]
                    for k in range(K): w=(k+1)%K; q_=(lo[k],lo[w],hi_[w],hi_[k]); s.f(q_,'rivet',True)
                    s.f(hi_,'rivet')
            return G,Z
        def cover(s,ax,Q,lim,t=.009,two=False,nu=14,n=1,sm=14,ch=.06,hi=9,rv=(2,3)):
            """solid window shutter with one narrow vision slit (two = split in the middle, n = number of slits)"""
            if n==1: vs=[0,.12,.34,.56,.68,.88,1]; rows=[3]
            else: vs=[0,.10]+[q for k in range(n) for q in(.10+.80*(k+.28)/n,.10+.80*(k+.72)/n)]+[.90,1]; rows=[2+2*k for k in range(n)]
            sl=[]
            for r in rows: sl+=[(r,2,nu//2-1),(r,nu//2,nu-3)] if two else [(r,2,nu-3)]
            return s.plate(ax,Q,lim,t=t,nu=nu,ch=ch,vs=vs,sm=sm,slit=sl,hi=hi,rv=rv)
        def loft(s,SEC,col='carbon',cap='edge'):
            R=[[s.bm.verts.new(p) for p in q] for q in SEC]; n=len(R[0])
            for a,b in zip(R,R[1:]):
                for i in range(n): j=(i+1)%n; s.f((a[i],a[j],b[j],b[i]),col,True)
            s.f([s.bm.verts.new(v.co) for v in R[0]],cap); s.f([s.bm.verts.new(v.co) for v in R[-1]][::-1],cap)
        def blade(s,ST,cap='edge'):
            """ST: stations (y,xLead,zLead,xTrail,zTrail,thick)"""
            S=[]
            for y,xa,za,xb,zb,t in ST:
                P=[(0,0),(.12,.42),(.38,.60),(.75,.38),(1,.12),(1,-.05),(.7,-.22),(.3,-.38),(.08,-.28)]
                S.append([Vector((xa+(xb-xa)*u,y,za+(zb-za)*u+t*v)) for u,v in P])
            s.loft(S,'carbon',cap)
        def slab(s,P,y0,y1,col='carbon'):
            """flat side profile P (x,z) extruded in y, small bevel"""
            cx=sum(p[0] for p in P)/len(P); cz=sum(p[1] for p in P)/len(P); k=.93; S=[]
            for y,f in((y0,k),(y0+(y1-y0)*.25,1),(y0+(y1-y0)*.75,1),(y1,k)): S.append([Vector((cx+(x-cx)*f,y,cz+(z-cz)*f)) for x,z in P])
            s.loft(S,col,col)
        def done(s,nm):
            bmesh.ops.recalc_face_normals(s.bm,faces=s.bm.faces); me=bpy.data.meshes.new(nm); s.bm.to_mesh(me); print('TRI',id,nm,sum(len(p.vertices)-2 for p in me.polygons)); s.bm.free(); o=bpy.data.objects.new(nm,me); me.materials.append(M); S.collection.objects.link(o); return o
    A=P(); AC=P(); Bz=P(); sill=min(v.z for v in V if xr+.03<v.x<xf-.03 and abs(v.y)>.13)+.014; w=max(abs(v.y) for v in V if abs(v.x)<.1 and v.z<c['z1']); top=max(v.z for v in V); xd=c['xd']; z1=c['z1']
    g,rw,wk=X[id]; GF=P(); GR=P(); WG=P()
    for ax in('y-','y+'):
        L=w*.72; A.plate(ax,[(xr,sill),(xf,sill),(xf-.035,z1),(xr+.035,z1)],L,nu=18,t=.0075,ch=.05,cv=.18,sm=12,rv=(3,6),col='iron')
        for q in c['win']: Bz.cover(ax,[q[0],q[3],q[2],q[1]],w*.4,nu=12)
    b0=max(.045,sill-.012); zt=b0+.105 if id!='dzip' else .19; zb=b0 if id!='dzip' else .12
    # bumper corners: stop where the body turns away, so that nothing sticks out
    for ax,xe,zz in(('x+',x1,zt),('x-',-x0,zt+.012)):
        z0=zb+.022; zm=(z0+zz)/2; ref=height(ax,.08,zm,xe-.3) or xe; yo=.08
        while yo<w*.93:
            hs=[height(ax,yo+.006,z,xe-.3) for z in(z0+.006,zm,zz-.006)]
            if any(h is None or h<ref-.045 for h in hs): break
            yo+=.006
        yo-=.008
        if ax=='x-' and id in('supka','koncept','koncept2'): continue
        if yo<.115: print('NARROW',id,ax,yo); continue
        for sg in(-1,1): AC.plate(ax,[(sg*.078,z0),(sg*yo,z0),(sg*(yo-.008),zz),(sg*.078,zz)],xe-.2,nu=9,nv=5,sm=4,t=.006,ch=.06,rv=(2,2))
    if c['roof']: a,b=c['roof']; hw=.105 if id not in('supka','koncept','koncept2') else .085; Bz.plate('z',[(a,-hw),(b,-hw*.95),(b,hw*.95),(a,hw)],top-.06,nu=14,nv=8,ch=.05,cv=.09,col='iron')
    if c['hood']: a,b=c['hood']; Bz.plate('z',[(a,-.13),(b,-.105),(b,.105),(a,.13)],.08,nu=10,nv=9,ch=.05,cv=.09,col='iron')
    if c['ws']: a,b=c['ws']; e=a+(b-a)*.12; Bz.plate('z',[(e,-.120),(e,.120),(b-.006,.142),(b-.006,-.142)],.12,t=.009,nu=16,ch=.05,vs=[0,.10,.30,.52,.64,.88,1],sm=14,slit=[(3,2,7),(3,8,13)],rv=(2,5))
    hw,za,zc=g; GF.cover('x+',[(-hw,za),(hw,za),(hw*.94,zc),(-hw*.94,zc)],x1-.16,n=2 if zc-za>.035 else 1,nu=14,t=.010,sm=6,ch=.03)
    k,h0,h1,p0,p1=rw
    if k=='x-': GR.cover('x-',[(-h0,p0),(h0,p0),(h1,p1),(-h1,p1)],.05,n=2,nu=14,sm=14,hi=(height('x-',-.105,.345,.05) or 9)+.012 if id=='dzip' else 9)
    else: GR.cover('z',[(p1,-h1),(p1,h1),(p0,h0),(p0,-h0)],.10,n=2,nu=14,sm=14)
    zat=lambda x,y:height('z',x,y,.05)
    if wk=='roof':
        zr=zat(c['roof'][0]+.02 if c['roof'] else -.36,0); xe=(c['roof'][0] if c['roof'] else -.36)
        while xe>x0+.01 and (zat(xe-.004,0) or 0)>zr-.022: xe-=.004
        st=[]
        for i in range(13): y=-.128+.256*i/12; e=abs(y)/.128; za=max(zat(xe+.03,y) or 0,zr-.03); st.append((y,xe+.040,za+.002,xe-.050+.012*e*e,za+.012-.004*e,.013))
        WG.blade(st)
        for sg in(-1,1): z=st[0][2]; WG.slab([(xe+.012,z-.004),(xe-.058,z-.012),(xe-.062,z+.026),(xe-.030,z+.026)],sg*.126,sg*.131)
    elif wk=='boot':
        xb=x0+.10; zc=max(zat(xb+.02*i,0) or 0 for i in range(-3,2)); hw=w*.92; zz=zc+.062
        WG.blade([(-hw+2*hw*i/12,x0+.105,zz-.004*abs(i-6)/6,x0+.028,zz+.016-.004*abs(i-6)/6,.012) for i in range(13)])
        for sg in(-1,1):
            WG.slab([(x0+.112,zz-.026),(x0+.018,zz-.020),(x0+.012,zz+.030),(x0+.06,zz+.028),(x0+.112,zz+.012)],sg*hw,sg*(hw+.005)); y=sg*.085; b=zat(xb,y); WG.slab([(xb+.030,b-.004),(xb-.012,b-.004),(xb-.030,zz+.006),(xb-.006,zz+.004)],y-.003,y+.003)
    heavy(id,c,g,A,Bz,V,[q for q in WH if q[1]<0],zf,MI,height,w,x0,x1,sill,zb,zt)
    os_=[A.done('A1')]+([AC.done('A1C')] if len(AC.bm.faces) else [])+[Bz.done('A2'),GF.done('GF'),GR.done('GR')]+([WG.done('WG')] if wk else [])
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in os_]; bpy.ops.export_scene.gltf(filepath=os.path.join(D,id+'_arm.glb'),use_selection=True,export_format='GLB',export_yup=True)
    if os.environ.get('NOR'): return
    W=bpy.data.worlds.new('w'); S.world=W; W.use_nodes=True; W.node_tree.nodes['Background'].inputs[0].default_value=(.6,.65,.72,1); S.render.engine='CYCLES'; S.cycles.samples=6; S.view_settings.view_transform='Standard'
    l=bpy.data.lights.new('s','SUN'); l.energy=2.5; lo=bpy.data.objects.new('s',l); lo.rotation_euler=(.8,0,.9); S.collection.objects.link(lo); cd=bpy.data.cameras.new('c'); cd.lens=60; co=bpy.data.objects.new('c',cd); S.collection.objects.link(co); S.camera=co; S.render.resolution_x=620; S.render.resolution_y=380
    for n,v in enumerate(((1.35,-1.25,.75),(-1.35,-1.2,.75))): v=Vector(v); co.location=v+Vector((0,0,.15)); co.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); S.render.filepath=f'D:/Usti_tmp/arm/{id}_p{n}.png'; bpy.ops.render.render(write_still=True)
for i in sys.argv[sys.argv.index('--')+1:]: run(i)
