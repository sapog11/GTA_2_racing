import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# Magistrát: cihlová deska s betonovou mřížkou, schodišťová věž, sál na sloupech, žlutý pylon. počátek 25325,97155
f=38;H=6*f
X0,X1,Y0,Y1=-147,52,-88,5
box(X0,X1,Y0,Y1,0,H,'rbrick','gravel');band(X0,X1,Y0,Y1,0,12,1,'dstone')
# betonová mřížka s okny na jih a na sever
for s,y,x0,x1 in((-1,Y0,X0+16,X1-16),(1,Y1,X0+16,-52)):
    n=round((x1-x0)/19)
    with at(T((x0+x1)/2,y,0),R(-180 if s<0 else 0)):
        L=x1-x0
        for i in range(n+1):u=-L/2+L*i/n;box(u-1.5,u+1.5,0,5,14,H-6,'trim')
        for k in range(6):
            z=14+k*(H-20)/6;box(-L/2-1.5,L/2+1.5,0,5.4,z-2,z+2,'trim');box(-L/2,L/2,0,2,z+2,z+10,'conc')
            for i in range(n):u=-L/2+L*(i+.5)/n;pane(u,.2,90,z+11,L/n-5,20,'dark',.8,1,2)
        box(-L/2-1.5,L/2+1.5,0,5.4,H-8,H-4,'trim')
for x,an in((X0,180),(X1,0)):
    for k in range(6):pane(x,(Y0+Y1)/2,an,18+k*f,12,20,'trim',2,2,2)
# vysoká cihlová věž schodiště se svislým pásem
box(-52,-14,Y1-6,Y1+24,0,H+46,'rbrick');pane(-33,Y1+24,90,20,11,H+8,'trim',2,2,2,11);box(-55,-11,Y1-9,Y1+27,H+46,H+50,'conc')
# tenká betonová markýza střechy na sloupcích
box(X0-9,X1+9,Y0-9,Y1+9,H+13,H+17,'conc','gravel',True)
for x in(X0+4,X0+53,-10,X1-4):
    for y in(Y0+4,Y1-4):box(x-1.5,x+1.5,y-1.5,y+1.5,H,H+13,'conc')
box(X0+28,X1-50,Y0+20,Y1-16,H,H+12,'glass')
# spojka a severní sál na sloupech
box(-48,35,5,92,0,2*f,'rbrick','gravel');grid(-48,35,5,92,[10,f+8],14,20,20,(2,3),mull=2)
box(-55,152,92,177,40,130,'panel','gravel',True);band(-55,152,92,177,38,5,2,'conc');band(-55,152,92,177,126,6,2.4,'conc')
for i in range(8):
    for y in(98,171):x=-48+i*27.5;box(x-3,x+3,y-3,y+3,0,40,'conc')
box(-30,120,110,160,0,40,'glass')
for i in range(9):x=-42+i*22.6;box(x-1.6,x+1.6,177,181,46,124,'conc');box(x-1.6,x+1.6,88,92,46,124,'conc')
for i in range(8):x=-30.7+i*22.6;pane(x,177,90,58,15,52,'dark',1,1.2,2,3)
# jižní cihlové křídlo
box(-43,40,-177,-88,0,3*f,'rbrick','gravel');band(-43,40,-177,-88,3*f-3,6,2,'conc');grid(-43,40,-177,-88,[10,f+8,2*f+8],13,20,19,(0,2,3),fr='trim',mull=2)
# vstup: markýza, schody
box(62,72,-60,-10,0,1,'conc');box(52,82,-64,-6,30,34,'conc');[box(78,80,y-1,y+1,0,30,'dark') for y in(-60,-10)];pane(52,-35,0,2,42,26,'dark',2,2,4)
# žlutý pylon s dvěma otvory a zvony
box(96,110,-30,-22,0,150,'yellow');box(130,144,-30,-22,0,150,'yellow')
for z in(0,60,104,148):box(110,130,-30,-22,z,z+(10 if z in(0,148) else 6),'yellow')
box(110,130,-30,-22,10,60,'yellow');box(96,144,-30,-22,150,158,'yellow')
for z in(94,137):lathe([(7,z-24),(6,z-20),(4,z-10),(2.4,z-4),(.5,z-3)],'gold',10,120,-26);box(119.4,120.6,-26.6,-25.4,z-4,z+12,'dark')
text('MAGISTRAT',56,-88+0,-90,200,0.01) if 0 else None
build('magistrat',math.radians(-.6),2048,view=[((330,-430,240),(0,0,110)),((-400,380,230),(0,20,110))])
