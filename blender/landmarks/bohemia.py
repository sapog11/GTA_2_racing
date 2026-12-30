import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# Interhotel Bohemia: modrobílá šachovnice, střešní nápis, nízká podnož s modrou markýzou. počátek 27302,96865
box(-119,119,-168,168,0,62,'panel','gravel');ribbon(-119,119,-168,168,3,27,.6,'glass',22,'redm',1.4);box(-125,125,-174,174,30,39,'bblue',None,True);ribbon(-119,119,-168,168,43,14,.6,'glass',13,'trim',1)
for an,(cx,cy),L,(dx,dy) in side(-119,119,-168,168):
    n=int(L/44)
    for q in range(n):o=(q-(n-1)/2)*L/n;pane(cx+dx*o,cy+dy*o,an,3,14,24,'redm',2.4,3,1)
A=(-96,96,-30,48);z0=62;f=30;N=11
box(*A,z0,z0+N*f,'whitep','gravel')
for i,(an,(cx,cy),L,(dx,dy)) in enumerate(side(*A)):
    n=10 if L>150 else 3;c=L/n
    for k in range(N):
        z=z0+k*f
        for q in range(n):
            u=(q-(n-1)/2)*c;x,y=cx+dx*u,cy+dy*u
            if i<2:
                with at(T(x,y,z),R(an-90)):
                    box(-c/2+.4,c/2-.4,0,1.6,.6,10,'bblue' if (k+q)%2 else 'whitep')
                pane(x,y,an,z+11.5,c-4,16,'trim',1.4,1.8,2)
            elif q==1:pane(x,y,an,z+9,c*.62,17,'trim',1.4,1.4,2)
    with at(T(cx,cy,0),R(an-90)):
        if i<2:
            for q in range(n+1):u=-L/2+L*q/n;box(u-.9,u+.9,0,2.6,z0,z0+N*f,'trim')
T0=z0+N*f
band(*A,T0-2,8,2.5,'trim');box(-30,50,-16,34,T0+4,T0+34,'whitep');box(-34,54,-20,38,T0+34,T0+37,'conc');ribbon(-30,50,-16,34,T0+14,12,.5,'glass',12,'trim')
for y,an in((-28,-90),(46,90)):
    text('INTERHOTEL',0,y,an,T0+36,1.5) if 0 else None
    for x in(-70,-35,0,35,70):box(x-.7,x+.7,y-1,y+1,T0+5,T0+24,'dark')
    box(-84,84,y-.8,y+.8,T0+21,T0+23,'dark');text('BOHEMIA',0,y,an,T0+24,4.0)
for x,y in((60,10),(-60,20)):box(x-9,x+9,y-9,y+9,T0+4,T0+14,'zinc')
lathe([(1.2,T0+37),(.8,T0+84),(.2,T0+98)],'redm',6,-20,8)
for x,y in((-80,110),(60,-110),(-20,-100)):box(x-14,x+14,y-10,y+10,62,72,'zinc')
build('bohemia',math.radians(-6.5),2048,view=[((-430,-520,330),(0,0,200)),((420,430,120),(0,0,190))])
