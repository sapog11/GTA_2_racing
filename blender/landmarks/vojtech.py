import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# kostel sv. Vojtěcha: bílomodré průčelí, růžové hlavice, dvě nízké věže. osa x k průčelí; počátek 27462,97995
box(-70,84,-46,46,0,118,'whitep');band(-70,84,-46,46,0,8,2,'dstone');band(-70,84,-46,46,112,5,4,'trim');gable(-70,84,-46,46,118,176,'browntile','whitep',5)
for x in(-52,-20,12,44):
    for s in(-1,1):win(x,s*46,90*s,42,14,48,'r','trim',2.6,2.4,2,2)
for x in(-68,-36,-4,28,60):
    for s in(-1,1):box(x-3.5,x+3.5,min(s*46,s*50),max(s*46,s*50),0,108,'paleb');box(x-4.5,x+4.5,min(s*46,s*51.5),max(s*46,s*51.5),104,112,'pink')
P=[(-70,-34)]+[(-84+34*math.cos(math.radians(a))*1.0,34*math.sin(math.radians(a))) for a in(-90,-126,-162,162,126,90)]+[(-70,34)]
loft([[(a,b,0) for a,b in P],[(a,b,104) for a,b in P]],'whitep');loft([[(-70+(a+70)*1.08,b*1.1,102) for a,b in P],[(-70+(a+70)*1.08,b*1.1,107) for a,b in P],[(-70+(a+70)*.1,b*.06,150) for a,b in P]],'browntile')
for a in(-144,180,144):win(-84+33*math.cos(math.radians(a))*.96,33*math.sin(math.radians(a))*.96,a,42,11,42,'r','trim',2,2,2,2)
# průčelí
box(82,104,-32,32,0,150,'paleb');band(82,104,-32,32,72,5,3.5,'trim');band(82,104,-32,32,144,6,4,'trim')
loft([[(82,-34,150),(104,-34,150),(104,34,150),(82,34,150)],[(82,-20,168),(104,-20,168),(104,20,168),(82,20,168)],[(82,-15,186),(104,-15,186),(104,15,186),(82,15,186)]],'whitep');poly([(107,-20,186),(107,20,186),(107,0,204),(82,-20,186),(82,20,186),(82,0,204)],[[0,1,2],[3,0,2,5],[1,4,5,2],[0,3,4,1],[4,3,5]],'trim')
box(93.4,94.6,-.8,.8,204,226,'gold');box(93.4,94.6,-5,5,216,217.6,'gold')
for y in(-27,-14,14,27):
    for z0,z1 in((4,66),(80,138)):box(104,107,y-3,y+3,z0,z1,'whitep');box(104,108.4,y-4.2,y+4.2,z1,z1+6,'pink')
win(104,0,0,0,19,46,'r','trim',3.4,4,2,1,'wood',False,False);win(104,0,0,88,15,42,'r','trim',3,3,2,2);win(104,0,0,156,7,16,'r','pink',2,2,1,0,sill=False)
for y in(-20.5,20.5):
    for z in(26,94):win(104,y,0,z,6.4,24,'r','pink',1.6,2,1,0,'pink',False)
for s in(-1,1):     # věže
    with at(T(84,s*48,0)):
        w=18;box(-w,w,-w,w,0,166,'whitep');band(-w,w,-w,w,0,8,2,'dstone')
        for z in(72,112,160):band(-w,w,-w,w,z,5,3.2,'trim')
        for sx in(-1,1):
            for sy in(-1,1):
                for z0,z1 in((8,68),(79,108),(119,154)):box(min(sx*w,sx*(w+1.6))-(4 if sx>0 else 0),max(sx*w,sx*(w+1.6))+(4 if sx<0 else 0),min(sy*w,sy*(w+1.6))-(4 if sy>0 else 0),max(sy*w,sy*(w+1.6))+(4 if sy<0 else 0),z0,z1,'paleb');box(sx*w-3.5,sx*w+3.5,sy*w-3.5,sy*w+3.5,z1-1,z1+5,'pink')
        for a in(0,90,180,270):
            win(w*math.cos(math.radians(a)),w*math.sin(math.radians(a)),a,122,12,30,'r','trim',2.2,2.2,2,3)
            if a!=(270 if s>0 else 90):win(w*math.cos(math.radians(a)),w*math.sin(math.radians(a)),a,28,7,26,'r','trim',1.8,2,1,1);win(w*math.cos(math.radians(a)),w*math.sin(math.radians(a)),a,84,7,18,'r','trim',1.6,2,1,1)
        loft([rect(-w-4,w+4,-w-4,w+4,165),rect(-w-4,w+4,-w-4,w+4,167),rect(-w+4,w-4,-w+4,w-4,182),rect(-7,7,-7,7,190)],'browntile');lathe([(6,190),(6,197),(7,198),(3,205),(.5,208),(.3,222)],'copper',8)
for i in range(3):box(104,122-i*6,-22+i*3,22-i*3,-1,3+i*3,'stone')
build('vojtech',math.radians(55),2048,view=[((420,-240,130),(20,0,90)),((-330,330,220),(0,0,80))])
