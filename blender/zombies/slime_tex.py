# Slime puddles: slime.webp = 2x2 shapes (colour+alpha), slime_n.webp = tileable ripples normal map
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, distance_transform_edt as D
N=512
def noise(s,seed,wrap=True):
    r=np.random.default_rng(seed).normal(size=(N,N));g=G(r,s,mode='wrap');return g/g.std()
sheet=np.zeros((N*2,N*2,4))
Y,X=np.mgrid[0:N,0:N]/N*2-1
for k in range(4):
    R=np.random.default_rng(k+5);f=np.zeros((N,N))
    for i in range(9): a,r=R.uniform(0,6.28),R.uniform(0,.42);q=R.uniform(.16,.30);f+=np.exp(-((X-r*np.cos(a))**2+(Y-r*np.sin(a))**2)/(q*q))
    for i in range(16): a,r=R.uniform(0,6.28),R.uniform(.62,.86);q=R.uniform(.018,.05);f+=1.4*np.exp(-((X-r*np.cos(a))**2+(Y-r*np.sin(a))**2)/(q*q))   # droplets
    for i in range(6):                                                    # runs
        a=R.uniform(0,6.28);t=np.clip(X*np.cos(a)+Y*np.sin(a),0,R.uniform(.55,.8));w=.05+.03*np.sin(t*14+i);f+=.9*np.exp(-((X-t*np.cos(a))**2+(Y-t*np.sin(a))**2)/(w*w))
    f+=.05*noise(9,k+40);m=f>.62;m&=(np.hypot(X,Y)<.93);d=D(m)/N*2;h=np.clip(d/.16,0,1);h=np.sqrt(1-(1-h)**2)                  # thickness
    n1,n2=noise(26,k+1),noise(7,k+9)
    c=np.array([.20,.30,.03])[None,None]*(1-h[...,None])*.55+h[...,None]*np.array([.36,.62,.05])
    c*=(1+.22*n1+.10*n2)[...,None];vein=np.exp(-(noise(16,k+70)/.13)**2)*h;c+=vein[...,None]*np.array([.20,.26,.02])
    rot=np.clip((noise(20,k+90)-.75)*1.6,0,1)*h;c=c*(1-rot[...,None]*.8)+rot[...,None]*.8*np.array([.13,.10,.03])
    H=G(h,2)*24+n2*.35*h;gy,gx=np.gradient(H);nz=1/np.sqrt(gx*gx+gy*gy+1);l=np.clip((-gx*-.5-gy*-.62+.6)*nz,0,1);c*=(.5+.75*l)[...,None];c+=(np.clip((l-.93)/.07,0,1)**2*.75*(h>.1))[...,None]
    for i in range(14):                                                   # bubbles
        a,r=R.uniform(0,6.28),R.uniform(0,.5);x,y,q=r*np.cos(a),r*np.sin(a),R.uniform(.015,.05);rr=np.hypot(X-x,Y-y)/q;ins=(rr<1)&(d>.08);c[ins]=c[ins]*(.75+.5*rr[ins][:,None]**3)+.12*rr[ins][:,None]**4;g=np.exp(-((X-x+q*.35)**2+(Y-y+q*.4)**2)/(q*q*.03))*ins;c+=g[...,None]*.9
    a=np.clip(G(m.astype(float),1.1)*1.0,0,1)*(.72+.26*h);wet=G(m.astype(float),9)*.38;al=np.maximum(a,wet*(1-m));c=np.where(m[...,None],c,.02)
    y,x=divmod(k,2);sheet[y*N:y*N+N,x*N:x*N+N,:3]=np.clip(c,0,1);sheet[y*N:y*N+N,x*N:x*N+N,3]=al*(np.hypot(X,Y)<.98)
Image.fromarray((sheet*255).astype('uint8')).save('public/models/fx/slime.webp',quality=86,method=6)
b=noise(15,3)+.35*noise(5,4);gy=(np.roll(b,-1,0)-np.roll(b,1,0))*3.2;gx=(np.roll(b,-1,1)-np.roll(b,1,1))*3.2;q=np.sqrt(gx*gx+gy*gy+1);Image.fromarray((np.dstack([-gx/q,gy/q,1/q])*127.5+127.5).astype('uint8')).resize((256,256)).save('public/models/fx/slime_n.webp',quality=90)
bg=Image.new('RGBA',(N*2,N*2),(70,70,74,255));bg.alpha_composite(Image.open('public/models/fx/slime.webp').convert('RGBA'));bg.convert('RGB').resize((700,700)).save('_look/slime.jpg')
