import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# Muzeum: krémová novorenesance, vyšší střed, mansardy. počátek 24010,96940
f=46;H=2*f+8
def blk(x0,x1,y0,y1,h,sides,roof=34,cx=1):
    box(x0,x1,y0,y1,0,h,'cream')
    for k in range(5):band(x0,x1,y0,y1,2+k*8.4,6.6,1.4,'whitep')       # bosované přízemí
    band(x0,x1,y0,y1,f-2,4,2.6,'trim');band(x0,x1,y0,y1,h-9,3,1.6,'trim');band(x0,x1,y0,y1,h-3,5,5,'trim')
    for i in sides:
        an,(a,b),L,(dx,dy)=side(x0,x1,y0,y1)[i];n=max(1,round((L-14)/25))
        for q in range(n):
            o=(q-(n-1)/2)*(L-14)/n;x,y=a+dx*o,b+dy*o;win(x,y,an,10,10,25,'r','trim',2,3,2,1);pane(x,y,an,f+9,10.5,27,'trim',2.2,2.4,2,2)
            with at(T(x,y,f+39),R(an-90)):poly([(-9,.5,0),(9,.5,0),(0,.5,7),(-9,4,0),(9,4,0),(0,4,7)],[[4,3,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]],'trim')
            if n>1 and q<n-1:
                u=o+(L-14)/n/2
                with at(T(a+dx*u,b+dy*u,0),R(an-90)):box(-1.8,1.8,0,2.2,f+4,h-9,'trim');box(-2.6,2.6,0,3,h-13,h-9,'trim')
    if roof:hip(x0,x1,y0,y1,h+2,h+roof+10,'dslate',4,.55,(h+roof,13))
blk(-165,-118,-118,118,H,(0,1,2,3));blk(118,165,-118,118,H,(0,1,2,3));blk(-118,118,-106,-52,H,(0,1),30);blk(-118,118,52,106,H,(0,1),30)
for s in(-1,1):      # střední rizality se sloupy, štítem a kupolí
    y0,y1=(-122,-50) if s<0 else (50,122);blk(-40,40,y0,y1,H+26,(0,) if s<0 else (1,),0);yy=-122 if s<0 else 122
    with at(T(0,yy,0),R(180 if s<0 else 0)):
        for u in(-36,-14,14,36):lathe([(3.4,f+2),(3,f+5),(2.6,H+4),(3.8,H+8)],'trim',8,u,5)
        box(-42,42,0,10,H+8,H+14,'trim');poly([(-44,0,H+30),(44,0,H+30),(0,0,H+56),(-44,9,H+30),(44,9,H+30),(0,9,H+56)],[[4,3,5],[0,1,4,3],[1,2,5,4],[2,0,3,5]],'whitep');box(-12,12,8.5,11,H+36,H+42,'gold')
        win(0,0,90,0,18,36,'r','trim',4,5,2,1,'wood',False,False);[box(-24-i*2,24+i*2,0,22-i*5,-1,8-i*2.6+0*i,'stone') for i in(0,)]
    loft([rect(-44,44,y0-4,y1+4,H+28),rect(-34,34,y0+8,y1-8,H+62),rect(-24,24,y0+16,y1-16,H+70)],'dslate')
    box(-14,14,(y0+y1)/2-10,(y0+y1)/2+10,H+70,H+74,'trim');lathe([(9,H+74),(9,H+84),(10,H+85),(7,H+94),(1,H+99),(.4,H+116)],'copper',10,0,(y0+y1)/2)
for x in(-141,141):
    for y in(-90,-30,30,90):dormer(x-20 if x<0 else x+20,y,180 if x<0 else 0,H+6,12,13,14,'cream','dslate')
for x in(-90,-62,62,90):
    for y,an in((-104,-90),(104,90)):dormer(x,y,an,H+6,12,13,14,'cream','dslate')
build('muzeum',math.radians(-8.5),2048,view=[((-380,-430,200),(0,0,60)),((0,-430,70),(0,0,70))])
