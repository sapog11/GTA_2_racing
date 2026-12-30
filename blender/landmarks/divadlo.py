# Severočeské divadlo: bílé průčelí do náměstí (+x), zelené mansardy a kopule
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lmlib import *
def col(x,y,z0,z1,r=3.2,m='trim'):lathe([(r*1.5,z0),(r*1.5,z0+3),(r*1.05,z0+4),(r,z0+5),(r*.86,z1-6),(r*1.35,z1-3),(r*1.5,z1-2),(r*1.5,z1)],m,10,x,y)
def pil(x,y,a,z0,z1,w=6,d=2.2):
    with at(T(x,y),R(a-90)):box(-w/2,w/2,-.5,d,z0,z1,'trim');box(-w/2-1.3,w/2+1.3,-.5,d+1.2,z1-5,z1,'trim');box(-w/2-1.3,w/2+1.3,-.5,d+1.2,z0,z0+5,'trim')
def statue(x,y,z,k=1):
    box(x-3*k,x+3*k,y-3*k,y+3*k,z,z+6*k,'trim');lathe([(2.6*k,z+6*k),(3*k,z+9*k),(2.1*k,z+16*k),(2.8*k,z+20*k),(1*k,z+22*k),(1.7*k,z+24*k),(1.6*k,z+26*k),(.2,z+27.6*k)],'trim',8,x,y)
def corn(x0,x1,y0,y1,z):band(x0,x1,y0,y1,z,3,2.4,'trim');band(x0,x1,y0,y1,z+3,3.4,5,'trim');
def mans(x0,x1,y0,y1,z,h,i,m='dcopper'):
    loft([rect(x0-2,x1+2,y0-2,y1+2,z),rect(x0+i*.35,x1-i*.35,y0+i*.35,y1-i*.35,z+h*.55),rect(x0+i,x1-i,y0+i,y1-i,z+h)],m);band(x0+i,x1-i,y0+i,y1-i,z+h-1,2.6,1,'trim')
# hmoty
box(-160,62,-84,84,0,96,'white');band(-160,62,-84,84,0,13,2.6,'grey');corn(-160,62,-84,84,92);mans(-158,60,-82,82,98,24,22)
box(-132,-24,-56,56,90,168,'white');corn(-132,-24,-56,56,164);mans(-130,-26,-54,54,170,34,24)
box(56,140,-80,80,0,112,'white');band(56,140,-80,80,0,13,2.6,'grey');corn(56,140,-80,80,108);box(60,136,-76,76,114,126,'white');band(60,136,-76,76,124,3,1.6,'trim')
# střední rizalit
box(136,162,-41,41,0,134,'white');band(136,162,-41,41,0,13,2.4,'grey');corn(136,162,-41,41,128)
def ov(y,z):return 0
# oblý štít
P=[(-41,134)]+[(-24+0,140)]+[(24*math.sin(math.radians(a)),140+20*math.cos(math.radians(a))) for a in range(-80,81,20)]+[(24,140),(41,134)];n=len(P);poly([(163,y,z) for y,z in P]+[(152,y,z) for y,z in P],[list(range(n)),list(range(n,2*n))[::-1]]+[[i,n+i,n+(i+1)%n,(i+1)%n] for i in range(n)],'white')
Q=[(y*1.05,z+(2 if z>134 else 0)) for y,z in P];poly([(165,y,z) for y,z in P]+[(165,y,z+3) for y,z in P]+[(150,y,z+3) for y,z in P],[[i,i+1,n+i+1,n+i] for i in range(n-1)]+[[n+i,n+i+1,2*n+i+1,2*n+i] for i in range(n-1)],'trim')
with at(T(163,0,146),R(-90)):P=[(math.cos(i*math.pi/8)*8,1,math.sin(i*math.pi/8)*8) for i in range(16)][::-1];poly(P,[list(range(16))],'trim');poly([(a*.72,1.5,b*.72) for a,_,b in P],[list(range(16))],'glass')
for y in(-25,0,25):
    win(162,y,0,54,15,44,'r','trim',3,3,2,2);win(162,y,0,3,14,34,'r','trim',3,3,1,0,'wood',False,False);box(162,166,y-9,y+9,103,108,'trim')
for y in(-38,-13,13,38):box(162,170,y-4.4,y+4.4,0,46,'grey');col(166,y,46,126,3.4)
box(160,172,-43,43,126,131,'trim');box(162,176,-34,34,44,47,'trim')
for i in range(-10,11):lathe([(1,47),(1.4,50),(.8,53)],'trim',6,174,i*3.3)
box(172,176,-34,34,53,55,'trim');[box(162+6*k,196-6*k,-36+2*k,36-2*k,2.4*k,2.4*k+2.4,'grey') for k in range(3)]
for y in(-38,38):statue(162,y,134,1.2)
statue(160,0,163,1.35)
# hlavní kopule nad předsálím a hledištěm
def sup(rx,ry,z,cx,n=28,e=2.7):return [(cx+rx*math.copysign(abs(math.cos(t))**(2/e),math.cos(t)),ry*math.copysign(abs(math.sin(t))**(2/e),math.sin(t)),z) for t in[i*2*math.pi/n for i in range(n)]]
loft([sup(48,58,124,92),sup(48,58,136,92)],'white');loft([sup(50,60,136,92),sup(50,60,139,92)],'trim')
loft([sup(49,59,139,92),sup(47,57,152,92),sup(41,51,166,92),sup(31,40,177,92),sup(20,27,183,92)],'dcopper',True);loft([sup(21,28,182,92),sup(21,28,187,92)],'trim');loft([sup(19,26,187,92),sup(8,12,194,92)],'dcopper')
for i in range(14):
    t=i*2*math.pi/14+.1;pts=[(48.5,58.5,140),(46.5,56.5,152),(40.8,50.8,166),(30.8,39.8,177)]     # žebra
    for a,b in zip(pts,pts[1:]):
        def pt(q,d,o=0):
            c,s=math.cos(t+o),math.sin(t+o);e=2.7;return (92+(q[0]+d)*math.copysign(abs(c)**(2/e),c),(q[1]+d)*math.copysign(abs(s)**(2/e),s),q[2]+d*.6)
        poly([pt(a,1.2,-.02),pt(a,1.2,.02),pt(b,1.2,.02),pt(b,1.2,-.02)],[[0,1,2,3]],'copper')
# nárožní věže s kopulkami
for s in(-1,1):
    with at(T(128,s*70,0)):
        lathe([(27,0),(27,13),(24.5,13.5),(24.5,108),(27,109),(29.5,112),(29.5,115),(24,115.5),(24,130),(27,131),(27,134)],'white',20);lathe([(25.5,134),(25,142),(21.5,151),(14,158),(7,161)],'dcopper',20);lathe([(7.4,161),(6.4,162),(6.4,169),(8,170),(3,176),(.5,186)],'trim',10)
        for a in(-60,-20,20,60) if 1 else ():
            A=a if s<0 else a;q=math.radians(A);win(24.2*math.cos(q),24.2*math.sin(q),A,56,8.4,34,'r','trim',2,2.4,2,2);win(24.2*math.cos(q),24.2*math.sin(q),A,20,8,20,'s','trim',1.8,2,2,1);win(23.7*math.cos(q),23.7*math.sin(q),A,118,6,8,'r','trim',1.2,1.4,1,0,sill=False)
# boky: pilastry, okna, ozdobná pásy
for s in(-1,1):
    for i in range(8):
        x=-150+i*28.5;pil(x,s*84,90*s,13,92,6)
        if i<7:
            xx=x+14.2;win(xx,s*84,90*s,50,11,32,'r','trim',2.4,2.6,2,2);win(xx,s*84,90*s,20,10,20,'s','trim',2,2,2,1);y=s*84;box(xx-7,xx+7,min(y,y+s*1.8),max(y,y+s*1.8),84,88,'trim')
    for x in(66,86):pil(x,s*80,90*s,13,108,6)
    win(76,s*80,90*s,52,10,40,'r','trim',2.4,2.6,2,2);win(76,s*80,90*s,20,10,20,'s','trim',2,2,2,1)
    for i in range(5):win(-116+i*19,s*56,90*s,124,9,24,'r','trim',2,2,2,1)
    for x in(66,104):statue(x,s*74,127)
    win(-60,s*84,90*s,2,14,28,'r','trim',3,3,1,0,'wood',False,False)
for y in(-60,-36,-12,12,36,60):win(-160,y,180,50,10,30,'r','trim',2.2,2.4,2,2);win(-160,y,180,20,10,20,'s','trim',2,2,2,1)
for y in(-72,-48,-24,0,24,48,72):pil(-160,y,180,13,92,6)
# průčelí mezi věžemi a rizalitem
for s in(-1,1):win(140,s*46,0,56,7,34,'r','trim',1.8,2.4,1,2)
# lucerny u vchodu
for y in(-34,34):lathe([(1.4,0),(.7,3),(.7,26),(2,27)],'dsteel',6,186,y);lathe([(2,27),(3,29),(3,35),(.5,38)],'lamp',8,186,y)
build('divadlo',math.radians(-5),2048,view=[((420,-190,40),(60,0,90)),((190,330,130),(-20,0,90))])
