# micro.webp  R = asphalt height, G = snow height, B = cracks (tileable)
# street.webp atlas 2x2: manhole | drain / crack cluster | patch
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd
import sys
N=512; R=np.random.default_rng(7); out=sys.argv[1]
def n01(a): lo,hi=np.percentile(a,.5),np.percentile(a,99.5); return np.clip((a-lo)/(hi-lo),0,1)
def bl(s): return n01(nd.gaussian_filter(R.standard_normal((N,N)),s,mode='wrap'))
yy,xx=np.mgrid[0:N,0:N]
def cells(k):
    p=R.random((k,2))*N; d1=np.full((N,N),1e9); d2=d1.copy(); idx=np.zeros((N,N),int)
    for i,(a,b) in enumerate(p):
        dx=np.abs(xx-a);dx=np.minimum(dx,N-dx);dy=np.abs(yy-b);dy=np.minimum(dy,N-dy);d=np.hypot(dx,dy)
        m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1); idx[m]=i
    return d1,d2,idx
# asphalt: stones of different height + pits
d1,d2,idx=cells(2600); st=R.random(2600)[idx]; A=np.clip((d2-d1)/4,0,1)*(.45+.55*st)
A=n01(A*.75+bl(1)*.3+bl(9)*.35)
# snow: soft lumps, crumbs, footprints
S=bl(26)*.55+bl(8)*.4+bl(2.2)*.18+bl(.8)*.07
F=np.zeros((N,N))
for t in range(3):
    a=R.random()*6.28; x,y=R.random(2)*N; s=1
    for k in range(9):
        x+=np.cos(a)*36; y+=np.sin(a)*36; a+=R.normal()*.12; s=-s
        px,py=x-np.sin(a)*8*s,y+np.cos(a)*8*s
        dx=(xx-px+N/2)%N-N/2; dy=(yy-py+N/2)%N-N/2
        u=dx*np.cos(a)+dy*np.sin(a); v=-dx*np.sin(a)+dy*np.cos(a)
        F=np.maximum(F,np.clip(1.25-np.hypot(u/11,v/(4.6-.06*u)),0,.5)*2)
S=n01(S)-F*.42
# cracks
d1,d2,_=cells(9); w=nd.map_coordinates(d2-d1,[(yy+18*(bl(7)-.5)*2)%N,(xx+18*(bl(7)-.5)*2)%N],order=1,mode='wrap')
C=np.clip(1-w/2.2,0,1)*(bl(30)>.45)
C=nd.gaussian_filter(C,.6,mode='wrap')
Image.fromarray((np.dstack([A,np.clip(S*.8+.2,0,1),np.clip(C*1.2,0,1)])*255).astype('uint8')).save(out+'/micro.webp',quality=82,method=6)
# atlas
K=4; M=256*K; at=Image.new('RGBA',(512,512))
def put(im,i): at.paste(im.resize((256,256),Image.LANCZOS),((i%2)*256,(i//2)*256))
im=Image.new('RGBA',(M,M)); d=ImageDraw.Draw(im); c=M/2
def ring(r,col): d.ellipse([c-r,c-r,c+r,c+r],fill=col)
ring(.485*M,(120,120,122,255)); ring(.45*M,(34,35,39,255)); ring(.435*M,(92,90,88,255)); ring(.40*M,(58,58,61,255))
s=M*.062
for i in range(-8,9):
    for j in range(-8,9):
        x,y=c+i*s,c+j*s
        if np.hypot(x-c,y-c)<.355*M:
            o=(i+j)%2; w,h=(s*.4,s*.15) if o else (s*.15,s*.4)
            d.rounded_rectangle([x-w+3,y-h+3,x+w+3,y+h+3],s*.12,fill=(28,28,31,255)); d.rounded_rectangle([x-w,y-h,x+w,y+h],s*.12,fill=(128,124,118,255))
for a in (0.6,3.74): x,y=c+np.cos(a)*.38*M,c+np.sin(a)*.38*M; d.ellipse([x-14,y-14,x+14,y+14],fill=(12,12,14,255))
put(im,0)
im=Image.new('RGBA',(M,M)); d=ImageDraw.Draw(im)
d.rounded_rectangle([M*.04,M*.2,M*.96,M*.8],20,fill=(112,112,114,255)); d.rounded_rectangle([M*.08,M*.24,M*.92,M*.76],12,fill=(66,65,66,255))
for i in range(9):
    x=M*(.13+i*.088); d.rounded_rectangle([x,M*.29,x+M*.045,M*.71],14,fill=(8,8,10,255)); d.line([x+M*.05,M*.29,x+M*.05,M*.71],fill=(140,136,128,255),width=6)
put(im,1)
im=Image.new('RGBA',(M,M)); d=ImageDraw.Draw(im)
def crack(x,y,a,l,w):
    while l>0 and w>1:
        a+=R.normal()*.35; X,Y=x+np.cos(a)*34,y+np.sin(a)*34
        d.line([x,y,X,Y],fill=(12,12,15,225),width=int(w))
        if R.random()<.22: crack(X,Y,a+R.choice([-1,1])*R.uniform(.6,1.2),l*.5,w*.65)
        x,y=X,Y; l-=1; w*=.965
        if not(60<x<M-60 and 60<y<M-60): break
crack(70,c,0,30,13); crack(c,c,1.6,12,9); crack(c*.8,c,-1.4,12,9)
put(im.filter(ImageFilter.GaussianBlur(1.5)),2)
im=Image.new('RGBA',(M,M)); d=ImageDraw.Draw(im)
P=[(M*.08,M*.17),(M*.5,M*.14),(M*.93,M*.18),(M*.91,M*.5),(M*.94,M*.84),(M*.5,M*.86),(M*.07,M*.82),(M*.1,M*.5)]
d.polygon(P,fill=(38,39,43,190)); d.line(P+[P[0]],fill=(10,10,12,240),width=22,joint='curve')
put(im,3)
a=np.array(at).astype(float); g=R.normal(0,7,(512,512,1)); a[...,:3]=np.clip(a[...,:3]+g,0,255)
Image.fromarray(a.astype('uint8')).save(out+'/street.webp',quality=88,method=6)
