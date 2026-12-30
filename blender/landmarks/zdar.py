import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lm2 import *
# Palác Zdar: bílý funkcionalismus, ustupující patra, zaoblená nároží
f=38;A=(-164,164,-143,143)
rbox(*A,26,0,34,'dark');rbox(-166,166,-145,145,28,34,39,'whitep')
ribbon(-164+27,164-27,-143,143,4,28,.7,'glass',26,'whitep',1.2);ribbon(-164,164,-143+27,143-27,4,28,.7,'glass',26,'whitep',1.2)
def floors(x0,x1,y0,y1,r,z0,n,top='gravel'):
    rbox(x0,x1,y0,y1,r,z0,z0+n*f,'whitep',top)
    for i in range(n):
        z=z0+i*f+11;P0=rr(x0-.6,x1+.6,y0-.6,y1+.6,r,z);P1=[(a,b,z+18) for a,b,_ in P0];[poly([P0[k],P0[(k+1)%len(P0)],P1[(k+1)%len(P0)],P1[k]],[[0,1,2,3]],gl('glass')) if math.dist(P0[k],P0[(k+1)%len(P0)])<40 else [poly([tuple(P0[k][c]+(P0[(k+1)%len(P0)][c]-P0[k][c])*t for c in range(3)) for t in(j/8,(j+1)/8)]+[tuple(P1[k][c]+(P1[(k+1)%len(P0)][c]-P1[k][c])*t for c in range(3)) for t in((j+1)/8,j/8)],[[0,1,2,3]],gl('glass')) for j in range(8)] for k in range(len(P0))]
        N=len(P0)
        for k in range(N):
            a,b=P0[k],P0[(k+1)%N];L=math.dist(a,b);m=max(1,round(L/17));ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
            for q in range(m):
                s=L*q/m;x,y=a[0]+ux*s,a[1]+uy*s;w=2.2 if q%3==0 else .9;poly([(x-ux*w+uy*.5,y-uy*w-ux*.5,z),(x+ux*w+uy*.5,y+uy*w-ux*.5,z),(x+ux*w+uy*.5,y+uy*w-ux*.5,z+18),(x-ux*w+uy*.5,y-uy*w-ux*.5,z+18)],[[0,1,2,3]],'whitep' if q%3==0 else 'dark')
        loft([rr(x0-2,x1+2,y0-2,y1+2,r+1,z-3),rr(x0-2,x1+2,y0-2,y1+2,r+1,z-1)],'panel',True,True)
floors(*A,26,39,3);floors(-150,136,-118,122,24,39+3*f,1);floors(-118,86,-84,96,20,39+4*f,1)
# oranžové dílce, sloupky zábradlí teras
for x,z in((-96,39),(-28,39+f),(62,39),(110,39+2*f),(-70,39+2*f)):
    for y,an in((-143,-90),(143,90)):
        with at(T(x,y,z+11),R(an-90)):box(-8,8,0,1.8,0,18,'orange')
for x0,x1,y0,y1,z in((-162,162,-141,141,39+3*f),(-148,134,-116,120,39+4*f)):
    for i,(an,(cx,cy),L,(dx,dy)) in enumerate(side(x0,x1,y0,y1)):
        with at(T(cx,cy,z),R(an-90)):
            box(-L/2+22,L/2-22,-.5,.5,9,10.4,'dark');[box(u-.5,u+.5,-.5,.5,0,9,'dark') for u in [(-L/2+22)+(L-44)*q/10 for q in range(11)]]
box(-40,10,-20,40,39+5*f,39+5*f+22,'whitep');box(-60,-48,20,40,39+5*f,39+5*f+14,'zinc')
for y,an in((-84,-90),(96,90)):text('ZDAR',-16,y,an,39+5*f+3,4.6)
# markýza nad vchody
for y in(-143,143):s=1 if y>0 else -1;box(-150,150,min(y,y+s*16),max(y,y+s*16),35,37.5,'whitep')
build('zdar',math.radians(-8.5),2048,view=[((-420,-470,260),(0,0,100)),((420,-300,90),(0,0,100))])
