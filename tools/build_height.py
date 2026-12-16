# Build public/map/height.png from open Terrarium elevation tiles (AWS terrain tiles, derived from SRTM/EU-DEM etc.).
# Output: RGBA8 PNG, R*256+G = (elev_m - BASE)/RANGE*65535, grid cell = CELL game px, origin (0,0) = game map corner.
import math,io,json,urllib.request,sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
LA0,LA1,LO0,LO1,TM=50.62,50.80,13.98,14.24,9.6;T=60;W,H=1911,2087;CELL=192
MY=111320;MX=111320*math.cos(math.radians(50.66));Z=12;BASE=100.0;RANGE=700.0
def tile(lat,lon):
    n=2**Z;return (lon+180)/360*n,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*n
x0,y0=tile(LA1+.01,LO0-.01);x1,y1=tile(LA0-.01,LO1+.01)
xs=range(int(x0),int(x1)+1);ys=range(int(y0),int(y1)+1)
big=np.zeros((len(ys)*256,len(xs)*256))
for i,y in enumerate(ys):
    for j,x in enumerate(xs):
        d=urllib.request.urlopen(f'https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{Z}/{x}/{y}.png').read()
        a=np.asarray(Image.open(io.BytesIO(d)).convert('RGB')).astype(float)
        big[i*256:(i+1)*256,j*256:(j+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
big=gaussian_filter(big,1.2)
nx,ny=-(-W*T//CELL),-(-H*T//CELL)
out=np.zeros((ny,nx))
for j in range(ny):
    for i in range(nx):
        gx,gy=(i+.5)*CELL/T,(j+.5)*CELL/T
        lon=LO0+gx*TM/MX;lat=LA1-gy*TM/MY
        tx,ty=tile(lat,lon);px=(tx-xs[0])*256;py=(ty-ys[0])*256
        px=min(max(px,0),big.shape[1]-1.001);py=min(max(py,0),big.shape[0]-1.001)
        ix,iy=int(px),int(py);fx,fy=px-ix,py-iy
        out[j,i]=(big[iy,ix]*(1-fx)+big[iy,ix+1]*fx)*(1-fy)+(big[iy+1,ix]*(1-fx)+big[iy+1,ix+1]*fx)*fy
print('elev m',out.min(),out.max(),'grid',nx,ny)
v=np.clip((out-BASE)/RANGE*65535,0,65535).astype(np.uint32)
rgba=np.zeros((ny,nx,4),np.uint8);rgba[...,0]=v>>8;rgba[...,1]=v&255;rgba[...,3]=255
Image.fromarray(rgba,'RGBA').save('public/map/height.png',optimize=True)
json.dump({'cell':CELL,'nx':nx,'ny':ny,'base':BASE,'range':RANGE,'src':'Terrarium (AWS Open Data Terrain Tiles)'},open('public/map/height.json','w'))
