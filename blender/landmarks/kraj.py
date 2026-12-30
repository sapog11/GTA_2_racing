import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# Krajský úřad: béžový brutalismus, vodorovné etáže, nástavba, kruhová věž schodiště. počátek 26050,96410
f=36;A=(-98,98,-178,176)
box(-90,90,-168,166,0,30,'dbeige');ribbon(-90,90,-168,166,4,23,.6,'glass',18,'dbeige',1.4)
for x in range(-88,89,44):
    for y in(-172,170):box(x-4,x+4,y-4,y+4,0,30,'beige')
for y in range(-130,140,44):
    for x in(-94,94):box(x-4,x+4,y-4,y+4,0,30,'beige')
for k in range(4):
    o=(3-k)*0+ (6 if k%2==0 else 0);z=30+k*f;x0,x1,y0,y1=A[0]-o,A[1]+o,A[2]-o,A[3]+o
    loft([rect(x0+5,x1-5,y0+5,y1-5,z),rect(x0,x1,y0,y1,z+4),rect(x0,x1,y0,y1,z+16),rect(x0+6,x1-6,y0+6,y1-6,z+18)],'beige',True,True)
    box(A[0]+6,A[1]-6,A[2]+6,A[3]-6,z+16,z+f,'dbeige');ribbon(A[0]+6,A[1]-6,A[2]+6,A[3]-6,z+18,16,.6,'glass',13,'beige',1.8)
    for an,(cx,cy),L,(dx,dy) in side(x0,x1,y0,y1):
        with at(T(cx,cy,z),R(an-90)):
            for q in range(int(L/26)+1):u=-L/2+L*q/int(L/26);box(u-.7,u+.7,0,.8,4,16,'dbeige')
z=30+4*f;box(-102,102,-182,180,z,z+7,'beige','gravel',True)
box(-52,60,-96,104,z+7,z+7+f,'dbeige');ribbon(-52,60,-96,104,z+14,18,.6,'glass',15,'beige',1.8);loft([rect(-58,66,-102,110,z+7+f),rect(-61,69,-105,113,z+12+f),rect(-61,69,-105,113,z+22+f)],'beige',True,True)
with at(T(-104,96,0)):
    lathe([(26,0),(26,z+52),(28,z+53),(28,z+60),(1,z+61)],'beige',20)
    for a in range(120,260,20):pane(26*math.cos(math.radians(a))*.985,26*math.sin(math.radians(a))*.985,a,26,3.4,z+10,'dbeige',.8,.8,1,9)
for x,y in((0,-60),(20,50)):box(x-14,x+14,y-10,y+10,z+f+29,z+f+42,'zinc')
for x in(-30,0,30):lathe([(1,0),(.7,90)],'zinc',6,x,-206);box(x+.5,x+24,-206.4,-205.6,70,86,('bblue','redm','trim')[(x+30)//30])
box(-40,40,-196,-168,28,32,'beige')
build('kraj',math.radians(-3),2048,skirt=44,view=[((-400,-430,260),(0,0,110)),((-420,380,150),(0,0,110))])
