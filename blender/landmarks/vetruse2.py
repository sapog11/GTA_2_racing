import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# místní osy: x na východ, y na sever; počátek 26250,100880; natočení -6°
def tim(x0,x1,y0,y1,z0,z1,sides=(0,1,2,3),st=17):
    for i in sides:
        an,(cx,cy),L,(dx,dy)=side(x0,x1,y0,y1)[i]
        with at(T(cx,cy,0),R(an-90)):
            for z in(z0,(z0+z1)/2-3,z1-3):box(-L/2-1,L/2+1,0,1.7,z,z+3,'timber')
            n=max(2,round(L/st))
            for q in range(n+1):
                u=-L/2+L*q/n;box(u-1.3,u+1.3,0,1.6,z0,z1,'timber')
                if q<n and q%2==0:
                    a,b=u+1.5,u+L/n-1.5;h=(z1-z0)/2-4;poly([(a,1.4,z0+3),(a+2.6,1.4,z0+3),(b,1.4,z0+3+h),(b-2.6,1.4,z0+3+h)],[[1,0,3,2]],'timber')
F=34
# stará výletní restaurace: hlavní trakt, příčné křídlo se štíty
box(-35,113,-105,77,0,2*F,'ochre');band(-35,113,-105,77,0,9,2,'dstone');band(-35,113,-105,77,F-2,3.5,2,'trim');band(-35,113,-105,77,2*F-2,4,2.6,'trim')
box(-33,111,-103,75,2*F,3*F,'cream');tim(-33,111,-103,75,2*F+2,3*F)
grid(-35,113,-105,77,[10],10,19,24,mull=2,cross=1);grid(-35,113,-105,77,[F+7],9,19,22,mull=2,cross=1);grid(-33,111,-103,75,[2*F+9],8,16,20,fr='timber',mull=2)
hip(-33,111,-103,75,3*F,3*F+62,'dslate',7,.93)
for x,w in((-10,40),(88,40)):   # dva štíty k řece i do dvora
    for s in(-1,1):
        yy=-105 if s<0 else 77
        with at(T(x,yy,0),R(90*s)):
            box(-30,5,-w/2,w/2,2*F,3*F,'cream');box(0,5,-w/2,w/2,0,2*F,'ochre');gable(-48,5,-w/2,w/2,3*F,3*F+40,'dslate','cream',5,2)
            for u in(-13,0,13):box(5,6.4,u-1.2,u+1.2,3*F,3*F+(24 if u==0 else 12),'timber')
            box(5,6.6,-w/2,w/2,3*F-2,3*F+1.5,'timber');box(5,6.6,-12,12,3*F+12,3*F+14.5,'timber');tim(-w/2,w/2,0,0,2*F+2,3*F,()) if 0 else None
            for z,h in((10,19),(F+7,19),(2*F+8,17)):
                for u in(-9,9):pane(5,u,0,z,10,h,'trim' if z<2*F else 'timber',1.5,1.5,2,1)
            pane(5,0,0,3*F+16,6,10,'trim',1.2,1.2,1)
for y in(-60,-20,20,52):
    for s,x in((1,111),(-1,-33)):dormer(x-s*8,y,0 if s>0 else 180,3*F+6,14,15,26,'cream','dslate')
for x,y in((20,-50),(62,20),(20,40)):box(x-4,x+4,y-6,y+6,3*F+30,3*F+78,'rbrick');box(x-5,x+5,y-7,y+7,3*F+76,3*F+79,'dstone')
# vyhlídková terasa na opěrné zdi k městu a k Labi
loft([[(113,-118,0),(168,-104,0),(172,60,0),(150,104,0),(113,104,0)],[(113,-118,18),(166,-103,18),(170,59,18),(148,102,18),(113,102,18)]],'dstone')
for a,b in(((166,-103),(170,59)),((170,59),(148,102)),((113,-118),(166,-103))):
    L=math.dist(a,b);n=int(L/9);an=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
    with at(T(a[0],a[1],18),R(an)):
        for i in range(n+1):box(i*L/n-.8,i*L/n+.8,-.8,.8,0,9,'trim')
        box(0,L,-1.2,1.2,8.6,10.6,'trim')
for x,y in((136,-70),(140,-25),(142,20)):lathe([(.8,18),(.8,38)],'dark',6,x,y);lathe([(13,37),(1,45)],'orange',10,x,y);lathe([(5,28),(5,29.5)],'trim',8,x,y)
# spojka k věži
box(19,72,72,118,0,2*F,'ochre');band(19,72,72,118,2*F-2,4,2,'trim');hip(19,72,72,118,2*F+2,2*F+34,'dslate',4,.9);grid(19,72,72,118,[F+6],8,18,20,(2,3),mull=2,cross=1)
# hranolová věž (17 px na půl strany), ochoz, čtyři věžičky, prohnutá střecha s lucernou
with at(T(47,122,0)):
    W=17;box(-W,W,-W,W,0,186,'ochre');band(-W,W,-W,W,0,10,2,'dstone')
    for z in(50,170):band(-W,W,-W,W,z,3,1.8,'trim')
    for sx in(-1,1):
        for sy in(-1,1):
            for i in range(14):
                a=5.2 if i%2 else 3.4;b=8.6-a;x0,y0=sx*(W+.8),sy*(W+.8);box(min(x0,x0-sx*a),max(x0,x0-sx*a),min(y0,y0-sy*b),max(y0,y0-sy*b),12+i*11.3,17.5+i*11.3,'trim')
    for a in(0,90,180,270):
        with at(R(a)):
            pane(W,0,0,60,9,22,'trim',2,2,2,1);poly([(W+2.6,-8,85),(W+2.6,8,85),(W+2.6,0,93),(W,-8,85),(W,8,85),(W,0,93)],[[0,1,2],[3,0,2,5],[1,4,5,2],[0,3,4,1]],'trim')
            pane(W,0,0,102,5,17,'trim',1.6,1.6,1);P=[(math.cos(i*math.pi/7)*6,math.sin(i*math.pi/7)*6) for i in range(14)]
            poly([(W+1.4,u,137+v) for u,v in P],[list(range(14))],'trim');poly([(W+1.8,u*.68,137+v*.68) for u,v in P],[list(range(14))],'glass')
            for u in(-6,6):pane(W,u,0,154,2.6,10,'trim',.8,.8,1)
            for u in(-14,-7,0,7,14):loft([[(W,u-1.6,176),(W+.5,u-1.6,176),(W+.5,u+1.6,176),(W,u+1.6,176)],[(W,u-1.6,189),(W+5,u-1.6,189),(W+5,u+1.6,189),(W,u+1.6,189)]],'ochre')
    G=W+4.5;box(-G,G,-G,G,188,217,'ochre');band(-G,G,-G,G,189,3,1.4,'trim');band(-G,G,-G,G,216,4,2.4,'trim')
    for a in(0,90,180,270):
        with at(R(a)):win(G,0,0,196,14,18,'r','trim',2,1.6,3,1)
        with at(R(a+45),T(G*1.414-1,0,0)):lathe([(1.5,176),(6.4,188),(6.4,216),(7.6,217),(7.6,219),(6.6,220),(5,226),(.5,231),(.3,238)],'ochre',10);lathe([(7.0,219),(6.7,221),(5.2,227),(.8,232),(.3,240)],'copper',10);win(6.3,0,0,199,3.4,12,'r','trim',.9,.9,1,0,sill=False)
    p=[(23.5,220),(16,236),(11,252),(7.8,268),(6.2,277)];loft([rect(-r,r,-r,r,z) for r,z in p],'dslate');box(-7,7,-7,7,277,279,'dslate');box(-5,5,-5,5,279,291,'timber');[pane(5*math.cos(math.radians(a)),5*math.sin(math.radians(a)),a,280.5,5,8.5,'trim',.6,.6,1) for a in(0,90,180,270)]
    lathe([(8,291),(7,294),(6.4,299),(4,304),(1,309),(.5,311),(.5,316),(1.8,317.5),(.5,319),(.3,330)],'copper',10)
    for s in(-1,1):loft([[(s*11-3,W-1,0),(s*11+3,W-1,0),(s*11+3,W+9,0),(s*11-3,W+9,0)],[(s*11-3,W-1,46),(s*11+3,W-1,46),(s*11+3,W+1,46),(s*11-3,W+1,46)]],'ochre')
# hotelové křídlo na západě
H=3*F
for x0,x1,y0,y1 in((-168,-62,-132,0),(-146,-70,-2,80),(-146,-3,78,134)):
    box(x0,x1,y0,y1,0,H,'cream');band(x0,x1,y0,y1,0,9,1.4,'dstone');band(x0,x1,y0,y1,H-3,4,2.4,'trim')
grid(-168,-62,-132,0,[10,F+8,2*F+8],10,18,24,(0,2,3),mull=2,cross=1);grid(-146,-70,-2,80,[10,F+8,2*F+8],10,18,22,(2,3),mull=2,cross=1);grid(-146,-3,78,134,[10,F+8,2*F+8],10,18,22,(0,1,2),mull=2,cross=1)
hip(-168,-62,-132,0,H,H+52,'dslate',5,.96);hip(-146,-70,-40,120,H,H+42,'dslate',4,.96);hip(-146,-3,78,134,H,H+38,'dslate',4,.94)
for y in(-108,-66,-24):dormer(-164,y,180,H+4,14,14,26,'cream','dslate');dormer(-66,y,0,H+4,14,14,26,'cream','dslate')
for x in(-120,-86,-52,-22):dormer(x,130,90,H+4,14,14,22,'cream','dslate')
for y in(22,56):dormer(-142,y,180,H+4,14,14,22,'cream','dslate')
build('vetruse2',math.radians(-6),2048,skirt=120,view=[((330,330,210),(0,10,110)),((-330,-360,230),(-30,0,80))])
