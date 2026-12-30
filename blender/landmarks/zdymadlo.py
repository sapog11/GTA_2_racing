# Masarykovo zdymadlo pod Střekovem: osa x přes řeku (západ -> východ), -y proti proudu (jih je ve hře +y)
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lmlib import *
def pier(x,h,w=15,L=62):
    # zakulacené zhlaví proti proudu
    nose=[(x-w,L),(x-w,-L),(x-w*.7,-L-14),(x,-L-20),(x+w*.7,-L-14),(x+w,-L),(x+w,L)][::-1];nose=nose if 1 else nose
    P=[(x-w,-L),(x-w*.7,-L-14),(x,-L-20),(x+w*.7,-L-14),(x+w,-L),(x+w,L),(x-w,L)];loft([[(a,b,-14) for a,b in P],[(a,b,46) for a,b in P]],'dconc');loft([[(x+(a-x)*1.08,b*1.03,46) for a,b in P],[(x+(a-x)*1.08,b*1.03,50) for a,b in P]],'conc')
    box(x-w*.86,x+w*.86,-L*.72,L*.55,50,h,'conc');band(x-w*.86,x+w*.86,-L*.72,L*.55,h-4,4,2.4,'conc');box(x-w*.86-1.4,x+w*.86+1.4,-L*.72-1.4,L*.55+1.4,50,58,'conc')
    for s in(-1,1):
        for y in(-34,-20,-6,8,22):box(min(x+s*w*.86,x+s*(w*.86+2)),max(x+s*w*.86,x+s*(w*.86+2)),y-2.2,y+2.2,58,h-4,'conc')
    for yy,a in((-L*.72,-90),(L*.55,90)):win(x,yy,a,66,7,h-84 if h<150 else 54,'s','conc',1.6,2,2,3)
def girder(x0,x1,y,z0,z1,w=3):
    box(x0,x1,y-w,y+w,z0,z0+4,'blue');box(x0,x1,y-w,y+w,z1-4,z1,'blue');n=max(2,int((x1-x0)/22))
    for i in range(n+1):x=x0+(x1-x0)*i/n;box(x-1.6,x+1.6,y-w*.8,y+w*.8,z0,z1,'blue')
    for i in range(n):
        a=x0+(x1-x0)*i/n;b=x0+(x1-x0)*(i+1)/n;p,q=((a,z0+3),(b,z1-3)) if i%2 else ((a,z1-3),(b,z0+3));poly([(p[0],y-1.2,p[1]-1.6),(q[0],y-1.2,q[1]-1.6),(q[0],y-1.2,q[1]+1.6),(p[0],y-1.2,p[1]+1.6),(p[0],y+1.2,p[1]-1.6),(q[0],y+1.2,q[1]-1.6),(q[0],y+1.2,q[1]+1.6),(p[0],y+1.2,p[1]+1.6)],[[0,1,2,3],[5,4,7,6],[3,2,6,7],[1,0,4,5]],'blue')
def rail(x0,x1,y,z,ax='x'):
    L=x1-x0;n=max(1,int(L/16))
    def b(u0,u1,a,c):box(u0,u1,y-.5,y+.5,a,c,'rail') if ax=='x' else box(y-.5,y+.5,u0,u1,a,c,'rail')
    for i in range(n+1):u=x0+L*i/n;b(u-.5,u+.5,z,z+10)
    for h in(5,9.4):b(x0,x1,z+h,z+h+1)
XS=[-500,-340,-180,-20,140,300];H=[116,116,116,116,186,186]
for x,h in zip(XS,H):pier(x,h,15 if h<150 else 19)
for i in range(5):
    x0,x1=XS[i]+13,XS[i+1]-13;hi=i==4;z=150 if hi else 92
    for y in(-26,14):girder(x0,x1,y,z,z+(28 if hi else 22))
    box(x0,x1,-26,14,z+(27 if hi else 21),z+(30 if hi else 24),'blue');rail(x0,x1,-27,z+(30 if hi else 24));rail(x0,x1,15,z+(30 if hi else 24))
    # stavidlo a přepad s pěnou
    box(x0-2,x1+2,-22,-14,-10,34,'dsteel');n=int((x1-x0)/18);[box(x0+(x1-x0)*k/n-1.2,x0+(x1-x0)*k/n+1.2,-14,-9,-8,34,'dsteel') for k in range(n+1)];box(x0,x1,-24,-12,33,37,'blue')
    loft([[(x0,-13,16),(x1,-13,16),(x1,40,-1),(x0,40,-1)],[(x0,-13,19),(x1,-13,19),(x1,46,1.5),(x0,46,1.5)]],'foam');s=(i*7)%5
    for k in range(9):a=x0+(x1-x0)*(k+.5)/9;box(a-6,a+6,40+((k*5+s)%4)*6,66+((k*7+s)%5)*9,-2,1.6+(k%3)*.5,'foam')
    for q in range(3):box(x0+(x1-x0)*(.2+.3*q)-7,x0+(x1-x0)*(.2+.3*q)+7,-18,6,z+(30 if hi else 24),z+(41 if hi else 35),'blue')
    if hi:[box(x0+a,x0+a+4,-20,-16,37,z,'dsteel') for a in(20,x1-x0-24)]
# strojovny na věžích
for x in(140,300):
    box(x-20,x+20,-44,34,186,212,'conc');band(x-20,x+20,-44,34,210,4,3,'conc')
    for y in(-32,-14,4,22):
        for s in(-1,1):win(x+s*20,y,0 if s>0 else 180,192,10,13,'s','conc',1.2,1.4,2,1)
    lathe([(1,214),(.6,244)],'dsteel',6,x,-6);lathe([(2,243),(2,247)],'lamp',6,x,-6)
box(-526,-486,-60,40,-14,60,'dconc');box(-524,-488,-34,20,60,84,'conc');mansz=0;loft([rect(-528,-484,-38,24,84),rect(-514,-498,-24,10,98)],'slate')
# plavební komory u střekovského břehu
for x0,x1 in((322,344),(404,420),(480,506)):
    box(x0,x1,-330,300,-14,28,'dconc',top='conc');rail(-326,296,x0+2,28,'y');rail(-326,296,x1-2,28,'y')
    for y in range(-300,300,60):box((x0+x1)/2-1,(x0+x1)/2+1,y-1,y+1,28,58,'dsteel');box((x0+x1)/2-4,(x0+x1)/2+4,y-1.6,y+1.6,57,59.5,'lamp')
for a,b in((344,404),(420,480)):
    for y in(-300,-20,270):
        m=(a+b)/2;poly([(a,y,-10),(m,y-16,-10),(b,y,-10),(a,y,24),(m,y-16,24),(b,y,24),(a,y+5,-10),(m,y-11,-10),(b,y+5,-10),(a,y+5,24),(m,y-11,24),(b,y+5,24)],[[0,1,4,3],[1,2,5,4],[7,6,9,10],[8,7,10,11],[3,4,10,9],[4,5,11,10]],'dsteel');[box(m-2+q,m+2+q,y-18,y-15,-8,26,'blue') for q in(-3,3)]
# velín
box(408,474,40,86,28,64,'conc');band(408,474,40,86,60,4,2.6,'conc');box(420,462,46,80,64,92,'conc');loft([rect(415,467,41,85,92),rect(415,467,41,85,96)],'slate')
for x in(418,432,446,460):
    for s,y in((-1,40),(1,86)):win(x,y,90*s,38,9,15,'s','conc',1.2,1.4,2,1)
for x in(428,441,454):
    for s,y in((-1,46),(1,80)):win(x,y,90*s,72,10,14,'s','conc',1.2,1.4,2,0)
for s,x in((-1,420),(1,462)):win(x,63,0 if s>0 else 180,72,22,14,'s','conc',1.2,1.4,3,0)
build('zdymadlo',0,2048,skirt=0,view=[((-420,560,170),(60,0,60)),((560,430,150),(150,0,70))])
