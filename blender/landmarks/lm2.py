# rozšíření stavebnice: jednoduchá okna, hranoly, valby, písmo
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lmlib import *
import lmlib
MT.update({'ochre':((.66,.38,.10),'plaster'),'cream':((.76,.66,.46),'plaster'),'whitep':((.78,.77,.73),'plaster'),'paleb':((.60,.68,.74),'plaster'),'pink':((.62,.30,.25),'plaster'),'dslate':((.055,.062,.075),'slate'),'rbrick':((.36,.085,.045),'brick'),'panel':((.55,.54,.50),'block'),'beige':((.52,.43,.30),'conc'),'dbeige':((.34,.27,.18),'conc'),'bblue':((.10,.24,.48),'metal'),'orange':((.80,.25,.03),'metal'),'yellow':((.85,.58,.05),'metal'),'redm':((.55,.05,.04),'metal'),'timber':((.06,.032,.018),'metal'),'dark':((.045,.05,.055),'metal'),'browntile':((.13,.07,.045),'slate'),'gravel':((.22,.21,.20),'plaster')})
import random
RN=random.Random(7)
MT['gdark']=((.022,.030,.042),'metal')
LIT=.45
def gl(m):return m if m!='glass' or RN.random()<LIT else 'gdark'   # v noci svítí jen část oken
_win=win
def win(x,y,ang,z,w,h,kind='g',fr='stone',fw=2.6,d=2.6,mull=2,cross=2,glass='glass',rose=True,sill=True):_win(x,y,ang,z,w,h,kind,fr,fw,d,mull,cross,gl(glass),rose,sill)
def pane(x,y,ang,z,w,h,fr='trim',fw=1.6,d=1.4,mull=1,cross=0,glass='glass'):
    """rovné okno: rám + sklo, ~20 trojúhelníků"""
    with at(T(x,y,z),R(ang-90)):
        glass=gl(glass);a=w/2; poly([(-a,.4,0),(a,.4,0),(a,.4,h),(-a,.4,h)],[[1,0,3,2]],glass)
        if fr:
            O=[(-a-fw,-fw),(a+fw,-fw),(a+fw,h+fw),(-a-fw,h+fw)];I=[(-a,0),(a,0),(a,h),(-a,h)]
            p=[(u,d,v) for u,v in O]+[(u,d,v) for u,v in I]+[(u,0,v) for u,v in O]+[(u,.3,v) for u,v in I];f=[]
            for i in range(4): j=(i+1)%4;f+=[[j,i,4+i,4+j],[i,j,8+j,8+i],[4+j,4+i,12+i,12+j]]
            poly(p,f,fr)
            for i in range(1,mull):u=-a+w*i/mull;poly([(u-.6,d*.8,0),(u+.6,d*.8,0),(u+.6,d*.8,h),(u-.6,d*.8,h)],[[1,0,3,2]],fr)
            for i in range(1,cross+1):q=h*i/(cross+1);poly([(-a,d*.8,q-.6),(a,d*.8,q-.6),(a,d*.8,q+.6),(-a,d*.8,q+.6)],[[1,0,3,2]],fr)
def side(x0,x1,y0,y1):
    """čtyři stěny kvádru: (úhel, střed, délka, směr podél)"""
    return [(-90,((x0+x1)/2,y0),x1-x0,(1,0)),(90,((x0+x1)/2,y1),x1-x0,(1,0)),(180,(x0,(y0+y1)/2),y1-y0,(0,1)),(0,(x1,(y0+y1)/2),y1-y0,(0,1))]
def grid(x0,x1,y0,y1,zs,w,h,step,sides=(0,1,2,3),marg=6,**k):
    for i in sides:
        an,(cx,cy),L_,(dx,dy)=side(x0,x1,y0,y1)[i];n=max(1,int((L_-2*marg+.01)/step))
        for z in zs:
            for q in range(n):o=(q-(n-1)/2)*(L_-2*marg)/n;pane(cx+dx*o,cy+dy*o,an,z,w,h,**k)
def ribbon(x0,x1,y0,y1,z,h,o=.5,m='glass',mull=0,fr='trim',mz=.8):
    """pás oken kolem dokola"""
    for an,(cx,cy),L_,(dx,dy) in side(x0-o,x1+o,y0-o,y1+o):
        with at(T(cx,cy,z),R(an-90)):
            a=L_/2;c=max(1,round(L_/(mull*2 if mull else 40)))
            for i in range(c):u0=-a+L_*i/c;u1=-a+L_*(i+1)/c;poly([(u0,0,0),(u1,0,0),(u1,0,h),(u0,0,h)],[[1,0,3,2]],gl(m))
            if mull:
                n=max(1,int(L_/mull))
                for i in range(n+1):u=-a+L_*i/n;poly([(u-mz,.5,0),(u+mz,.5,0),(u+mz,.5,h),(u-mz,.5,h)],[[1,0,3,2]],fr)
def rr(x0,x1,y0,y1,r,z,n=5):
    P=[]
    for cx,cy,a0 in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for i in range(n+1):t=math.radians(a0+90*i/n);P.append((cx+math.cos(t)*r,cy+math.sin(t)*r,z))
    return P
def rbox(x0,x1,y0,y1,r,z0,z1,m,top=None,n=5):
    loft([rr(x0,x1,y0,y1,r,z0,n),rr(x0,x1,y0,y1,r,z1,n)],m,top is None,z0>1)
    if top:P=rr(x0,x1,y0,y1,r,z1,n);poly(P,[list(range(len(P)))],top)
def hip(x0,x1,y0,y1,z0,z1,m,o=4,k=1.0,mans=None):
    """valbová střecha; mans=(výška zlomu, odskok) dělá mansardu"""
    x0-=o;x1+=o;y0-=o;y1+=o
    R0=[rect(x0,x1,y0,y1,z0),rect(x0,x1,y0,y1,z0+2.5)]
    if mans:zz,s=mans;x0+=s;x1-=s;y0+=s;y1-=s;R0.append(rect(x0,x1,y0,y1,zz))
    a,b=x1-x0,y1-y0;s=min(a,b)/2*k-.05;R0.append(rect(x0+s,x1-s,y0+s,y1-s,z1));loft(R0,m,True,True)
def dormer(x,y,ang,z,w,h,d,wall,roof,fr='trim'):
    with at(T(x,y,z),R(ang)):
        box(-d,0,-w/2,w/2,0,h,wall);gable(-d,0,-w/2,w/2,h,h+w*.55,roof,wall,1.6,1.4);pane(0,0,0,h*.18,w*.55,h*.7,fr,1.1,.8,2)
FONT={'A':'01110100011000111111100011000110001','B':'11110100011000111110100011000111110','D':'11110100011000110001100011000111110','E':'11111100001000011110100001000011111','H':'10001100011000111111100011000110001','I':'01110001000010000100001000010001110','L':'10000100001000010000100001000011111','M':'10001110111010110101100011000110001','O':'01110100011000110001100011000101110','R':'11110100011000111110101001001010001','T':'11111001000010000100001000010000100','Z':'11111000010001000100010001000011111','N':'10001110011010110011100011000110001','U':'10001100011000110001100011000101110','S':'01111100001000001110000010000111110',' ':'0'*35}
def text(s,x,y,ang,z,px,m='lamp',d=2):
    with at(T(x,y,z),R(ang-90)):
        W=len(s)*6*px-px
        for k,ch in enumerate(s):
            b=FONT[ch]
            for r in range(7):
                c=0
                while c<5:
                    if b[r*5+c]=='1':
                        e=c
                        while e<5 and b[r*5+e]=='1':e+=1
                        u0=W/2-(k*6+c)*px;u1=W/2-(k*6+e)*px;v=(6-r)*px;box(u1,u0,0,d,v,v+px*1.02,m);c=e
                    else:c+=1
