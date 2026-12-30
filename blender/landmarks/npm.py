# Kostel Nanebevzetí Panny Marie se šikmou věží. blender -b -P npm.py
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lmlib import *
# loď
box(-116,92,-62,62,0,132,'plaster');band(-116,92,-62,62,0,9,1.6,'dstone');band(-116,92,-62,62,127,5,2.4,'stone');gable(-116,92,-62,62,132,236,'gslate','plaster',3.5)
xs=[-102+i*31 for i in range(7)]
for s in(-1,1):
    for i,x in enumerate(xs):butt(x,s*62,90*s,7,15,122,'stone')
    for i in range(6):win(xs[i]+15.5,s*62,90*s,32,15.5,78,'g','stone',2.8,2.6,3,3)
    for i in range(3):       # vikýře
        x=-80+i*62
        with at(T(x,s*44,163)):box(-5,5,-6 if s>0 else -10,10 if s>0 else 6,-3,9,'gslate')
# presbytář
ap=[(92,-40),(128,-40),(152,-17),(152,17),(128,40),(92,40)];loft([[(a,b,0) for a,b in ap],[(a,b,126) for a,b in ap]],'plaster');loft([[(92+(a-92)*1.02,b*1.04,121) for a,b in ap],[(92+(a-92)*1.05,b*1.07,127) for a,b in ap]],'stone')
loft([[(92+(a-92)*1.07,b*1.09,126) for a,b in ap],[(92+(a-92)*.42,b*.02,206) for a,b in ap]],'gslate')
for a,b,an in((128,-40,-67),(152,-17,-22),(152,17,22),(128,40,67),(110,-40,-90),(110,40,90)):butt(a,b,an,7,15,116,'stone')
for a,b,an in((101,-40,-90),(119,-40,-90),(140,-28.5,-44),(152,0,0),(140,28.5,44),(119,40,90),(101,40,90)):win(a,b,an,32,11 if abs(b)>30 else 15,76,'g','stone',2.4,2.4,2,3)
# sanktusník
with at(T(84,0,0)):lathe([(6.5,228),(6.5,246),(8,247),(5,254),(3,270),(.6,306)],'copper',8);lathe([(1.5,306),(1.5,309),(.3,310),(.3,318)],'gold',6);[win(math.cos(math.radians(a))*6,math.sin(math.radians(a))*6,a,236,3,8,'g','copper',.8,.8,1,0,sill=False) for a in(0,90,180,270)]
# sakristie, předsíň
box(20,70,-86,-60,0,52,'plaster');band(20,70,-86,-60,0,7,1.2,'dstone');loft([rect(17,73,-89,-60,50),rect(26,64,-63,-60,82)],'gslate');[win(x,-86,-90,16,7,24,'g','stone',1.8,2,2,1) for x in(32,45,58)]
box(-40,-10,60,84,0,58,'stone');gable_=None
with at(T(-25,72,0),R(90)):gable(-12,12,-15,15,58,84,'gslate','stone',2)
win(-25,84,90,0,14,44,'g','dstone',4,4,1,0,'wood',False,False)
# věž (nakloněná jako ve skutečnosti, trochu víc, ať je to vidět)
with at(T(-141,-4,0),R(3.1,'X')):
    w=27;box(-w,w,-w,w,-4,206,'plaster');band(-w,w,-w,w,-4,14,2.5,'dstone')
    for sx in(-1,1):
        for sy in(-1,1):
            for k in range(17):
                a=9 if k%2 else 6.5;b=6.5 if k%2 else 9;x0,y0=sx*(w+.9),sy*(w+.9);box(min(x0,x0-sx*a),max(x0,x0-sx*a),min(y0,y0-sy*b),max(y0,y0-sy*b),10+k*11.4,21+k*11.4,'stone')
    for z in(76,142):band(-w,w,-w,w,z,3.2,2.2,'stone')
    # zčernalé patro se zvony
    box(-w-1,w+1,-w-1,w+1,206,256,'dstone');band(-w,w,-w,w,204,4,4,'stone');band(-w,w,-w,w,254,5,4.5,'dstone')
    for a in(0,90,180,270):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
        for o in(-10,10):win(c*(w+1)-s*o,s*(w+1)+c*o,a,214,10,34,'g','stone',2,2.4,2,1)
        if a!=0:
            win(c*w,s*w,a,92,8,30,'g','stone',2,2,2,1);win(c*w,s*w,a,158,8,28,'g','stone',2,2,2,1)
            with at(T(c*(w+.5),s*(w+.5),194),R(a-90)):    # hodiny
                poly([(math.cos(i*math.pi/8)*8,1,math.sin(i*math.pi/8)*8) for i in range(16)][::-1],[list(range(16))],'trim');[box(-.6+0,.6,1,2,1 if i else -.5,6,'gold') for i in(0,)];poly([(0,1.6,-.7),(5,1.6,1.5),(5,1.6,2.6),(0,1.6,.7)][::-1],[[0,1,2,3]],'gold')
    # zábradlí ochozu
    for a in(0,90,180,270):
        with at(R(a)):
            for i in range(-4,5):box(w+2.5,w+4.5,i*6.6-1,i*6.6+1,259,268,'dstone')
            box(w+2,w+5,-w-5,w+5,267,269.5,'dstone')
    # jehlan se štíty a nárožní věžičky
    O=[(27,257),(21.5,276),(15.5,300),(10,336),(5.4,384),(1,446)];lathe(O,'copper',8)
    for a in(0,90,180,270):
        with at(R(a),T(15,0,262)):gable(0,12,-7,7,0+14,30,'copper','copper',1);box(0,12,-7,7,-4,14,'copper');win(12,0,0,0,7,15,'g','copper',1.2,1.2,2,0,sill=False)
        with at(R(a+45),T(33,0,0)):lathe([(5.6,250),(5.6,274),(7,275),(4,284),(2.2,300),(.4,326)],'copper',8);lathe([(1.1,326),(1.1,328.5),(.2,329),(.2,335)],'gold',6)
    lathe([(2.6,446),(3.4,449),(2.6,452),(.5,453),(.5,474)],'gold',8);box(-4.5,4.5,-.5,.5,463,465,'gold')
    # portál
    win(-w,0,180,0,17,48,'g','dstone',7,7,1,0,'wood',False,False);win(-w-3,0,180,1,17,46,'g','stone',3,7,2,1,'wood',False,False)
    with at(T(-w-6,0,0),R(90)):gable_=0
    for y in(-20,20):lathe([(4.2,0),(4.2,56),(5.2,57),(2.6,66),(.4,88)],'dstone',8,-w-6,y)
    poly([(-w-4,-15,52),(-w-4,15,52),(-w-4,0,86),(-w-8,-15,52),(-w-8,15,52),(-w-8,0,86)],[[3,4,5][::-1],[0,3,5,2],[1,2,5,4],[0,1,4,3]],'dstone')
# schodišťová věžička
with at(T(-116,38,0)):lathe([(9,0),(9,158),(10.5,159),(6.5,172),(.5,214)],'dstone',8);[win(9*math.cos(math.radians(a))*.95,9*math.sin(math.radians(a))*.95,a,z,2.6,12,'g','stone',.8,1,1,0,sill=False) for a,z in((90,40),(90,90),(90,130),(180,110))]
build('npm',math.radians(-13),2048,view=[((-330,-330,34),(-40,0,170)),((60,-330,60),(-20,0,130))])
