# Červený kostel (chrám apoštola Pavla)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lmlib import *
def frieze(x0,x1,y,z,s,m='dbrick'):          # obloučkový vlys pod římsou
    n=int((x1-x0)/5)
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;box(x-1.1,x+1.1,min(y,y+s*2),max(y,y+s*2),z-6,z,m)
    box(x0,x1,min(y,y+s*2.6),max(y,y+s*2.6),z,z+3,m)
def gfr(x,y0,y1,z0,z1,s,m='dbrick'):         # stupňovitý vlys ve štítu, stěna kolmo na x
    c=(y0+y1)/2;h=(y1-y0)/2
    for i in range(9):
        t=i/9
        for q in(-1,1):yy=c+q*h*(1-t);zz=z0+(z1-z0)*t;box(min(x,x+s*2.2),max(x,x+s*2.2),yy-1.6,yy+1.6,zz-10,zz-1,m)
Y0,Y1=-44,34
box(-52,88,Y0,Y1,0,90,'brick');band(-52,88,Y0,Y1,0,10,1.8,'dstone');gable(-52,86,Y0,Y1,90,158,'slate','brick',2.5)
for s,y in((-1,Y0),(1,Y1)):
    for x in(-46,-18,10,38):butt(x,y,90*s,6,8,78,'brick','dstone')
    for x in(-32,-4,24):win(x,y,90*s,30,11,40,'r','dbrick',3,2.2,2,2)
    frieze(-50,40,y,82,s)
# příčná loď se štíty
box(-84,-52,-56,46,0,94,'brick');band(-84,-52,-56,46,0,10,1.8,'dstone')
with at(T(-68,-5,0),R(90)):gable(-51,51,-16,16,94,140,'slate','brick',1.5)
for s,y in((-1,-56),(1,46)):
    win(-68,y,90*s,28,9,36,'r','dbrick',3,2.2,2,2)
    with at(T(-68,y,84),R(90*s-90)):
        P=[(math.cos(i*math.pi/8)*9,1.2,math.sin(i*math.pi/8)*9) for i in range(16)][::-1];poly(P,[list(range(16))],'dbrick');P=[(a*.68,1.7,b*.68) for a,_,b in P];poly(P,[list(range(16))],'glass')
    for q in(-84,-52):lathe([(3.4,90),(3.4,108),(4.4,109),(.4,122)],'dbrick',6,q,y)
    lathe([(2.6,136),(2.6,146),(3.6,147),(.4,158)],'dbrick',6,-68,y)
    frieze(-83,-53,y,72,s)
# apsida
def half(r,z,n=10):return [(-84-math.sin(i*math.pi/n)*r,-5+math.cos(i*math.pi/n)*r,z) for i in range(n+1)]
loft([half(27,0),half(27,72)],'brick');loft([half(28.6,0),half(28.6,9)],'dstone');loft([half(28.8,69),half(29.4,73)],'dbrick');loft([half(30,72),half(.4,102)],'zinc')
for a in(110,145,180,215,250):win(-84+26.7*math.cos(math.radians(a)),-5+26.7*math.sin(math.radians(a)),a,28,8,30,'r','dbrick',2.6,2.2,2,1)
for i in range(16):a=math.radians(95+i*170/15);box(-84+28*math.cos(a)-1,-84+28*math.cos(a)+1,-5+28*math.sin(a)-1,-5+28*math.sin(a)+1,62,69,'dbrick')
# přístavek
box(-50,-16,34,58,0,46,'brick');band(-50,-16,34,58,0,8,1.4,'dstone')
with at(T(-33,46,0),R(90)):gable(-14,12,-17,17,46,68,'slate','brick',1.5)
[win(x,58,90,20,6,18,'r','dbrick',2,2,1,0) for x in(-41,-33,-25)]
# průčelí
gfr(88,Y0,Y1,90,158,1);band(86,88,Y0,Y1,86,3,2.4,'dbrick')
for s in(-1,1):lathe([(4,0),(4,92),(5,93),(.5,112)],'dbrick',6,87,(Y0 if s<0 else Y1))
win(88,-5,0,8,24,40,'r','dbrick',5,5,1,0,'wood',False,False);win(92,-5,0,8,26,41,'r','dbrick',4,2.5,1,0,'wood',False,False)
poly([(90,-25,50),(90,15,50),(90,-5,74),(94,-25,50),(94,15,50),(94,-5,74)],[[3,4,5],[0,3,5,2][::-1],[1,2,5,4][::-1],[0,1,4,3][::-1]],'dbrick')
for y in(-30,20):win(88,y,0,22,6,20,'r','dbrick',2.4,2.2,1,0)
for y in(-14,-5,4):win(88,y,0,86,6,22 if y==-5 else 17,'r','dbrick',2,2,1,1)
box(88,100,-20,10,0,3,'grey',bot=False);box(88,96,-18,8,3,6,'grey')
lathe([(1.4,158),(1.4,166),(.3,167),(.3,176)],'gold',6,87,-5)
# schodišťová věžička s kuželem
with at(T(86,-46,0)):lathe([(13,0),(13,9),(12,9.5),(12,74),(13.6,75),(13.6,79)],'brick',14);lathe([(14.6,79),(.4,104)],'zinc',14);[win(11.6*math.cos(math.radians(a)),11.6*math.sin(math.radians(a)),a,z,4.6,16,'r','dbrick',1.6,1.6,1,0) for a in(-80,-35,10) for z in(22,50)]
# věž
with at(T(58,-62,0)):
    w=19;box(-w,w,-w,w,0,204,'brick');band(-w,w,-w,w,0,11,2.2,'dstone')
    for z in(70,140):band(-w,w,-w,w,z,3,1.8,'dbrick')
    for sx in(-1,1):
        for sy in(-1,1):box(sx*w-3.4,sx*w+3.4,sy*w-3.4,sy*w+3.4,0,196,'brick');loft([rect(sx*w-3.6,sx*w+3.6,sy*w-3.6,sy*w+3.6,196),rect(sx*w-.3,sx*w+.3,sy*w-.3,sy*w+.3,208)],'dstone')
    for a in(0,90,180,270):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        win(c*w,s*w,a,86,7,26,'r','dbrick',2.4,2,1,1);win(c*w,s*w,a,30,6,22,'r','dbrick',2.2,2,1,0)
        for o in(-7,7):win(c*w-s*o,s*w+c*o,a,150,8.5,36,'r','dbrick',2.4,2.6,1,2)
        with at(R(a)):
            poly([(w-3,-w,204),(w+1.6,-w-1,204),(w+1.6,w+1,204),(w-3,w,204),(w+1.6,0,230),(w-6,0,230)],[[1,2,4],[0,1,4,5],[2,3,5,4]],'brick')
            for i in range(-3,4):box(w,w+2,i*5-1.1,i*5+1.1,192,199,'dbrick')
            with at(T(w+1.7,0,211),R(-90)):P=[(math.cos(i*math.pi/7)*6,.5,math.sin(i*math.pi/7)*6) for i in range(14)][::-1];poly(P,[list(range(14))],'trim');poly([(-.4,.9,0),(.4,.9,0),(.4,.9,5),(-.4,.9,5)][::-1],[[0,1,2,3]],'dstone');poly([(0,.9,-.5),(4,.9,-.5),(4,.9,.5),(0,.9,.5)][::-1],[[0,1,2,3]],'dstone')
    v=15;box(-v,v,-v,v,204,252,'brick');band(-v,v,-v,v,249,4,2.4,'dbrick')
    for a in(0,90,180,270):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        for o in(-8,0,8):win(c*v-s*o,s*v+c*o,a,231,5,15,'r','dbrick',1.4,1.8,1,0)
    loft([rect(-v-3.4,v+3.4,-v-3.4,v+3.4,252),rect(-v+1,v-1,-v+1,v-1,264),rect(-6,6,-6,6,318),rect(-.4,.4,-.4,.4,352)],'slate')
    lathe([(1.4,351),(1.8,353),(.3,355),(.3,370)],'gold',6);box(-3.4,3.4,-.4,.4,362,363.6,'gold')
build('pavel',math.radians(33.7),2048,view=[((330,-230,40),(20,-10,130)),((-260,250,60),(-10,0,90))])
