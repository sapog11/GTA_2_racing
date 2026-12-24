# Plane impact sounds: pwall (building), pland (wheels touch down), pslam (hard ground hit). Needs numpy, scipy, ffmpeg. Run from the repo root.
import numpy as np, subprocess
from scipy.signal import butter,sosfilt
sr=44100;R=np.random.default_rng(4)
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
def lp(x,f): return sosfilt(butter(3,f,'low',fs=sr,output='sos'),x)
def N(t): return R.standard_normal(len(t))
def T(s): return np.arange(int(s*sr))/sr
def save(x,n):
    x=np.tanh(x/np.abs(x).max()*1.5);x*=.89/np.abs(x).max();k=int(.05*sr);x[-k:]*=np.linspace(1,0,k)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-b:a','96k','public/sfx/'+n+'.mp3'],input=x.astype('f4').tobytes(),check=True)
def boom(t,f0,f1,d,k): return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*k))/sr)*np.exp(-t/d)
def bits(t,cs,lo,hi,dl,dh,al,ah,fade):
    x=np.zeros(len(t))
    for c in cs:
        fr=R.uniform(lo,hi);x+=(t>=c)*bp(N(t),fr,fr*1.6)*np.exp(-np.clip(t-c,0,9)/R.uniform(dl,dh))*R.uniform(al,ah)*np.exp(-c*fade)
    return x
# building: deep hit, concrete crack, crunching sheet metal, falling rubble; no ringing tones
t=T(1.9);n=N(t)
save(1.25*boom(t,95,36,.26,16)+1.1*lp(n,1500)*np.exp(-t/.07)+.55*bp(n,1400,5200)*np.exp(-t/.022)+.3*lp(n,320)*np.exp(-t/.5)
 +bits(t,R.uniform(.03,.42,16),350,1900,.012,.05,.35,.95,2)+bits(t,np.minimum(.3+R.exponential(.38,34),1.7),500,2600,.006,.02,.12,.4,1.3),'pwall')
# touch down: two short tyre chirps, suspension thump, rolling
t=T(.75);n=N(t);u=np.clip(t-.09,0,9)
save(.85*(bp(n,850,1500)*(1-np.exp(-t*300))*np.exp(-t/.055)+(t>.09)*bp(N(t),950,1700)*np.exp(-u/.04)*.6)+.9*boom(t,85,48,.075,25)+.35*lp(n,260)*np.exp(-t/.25),'pland')
# hard ground hit: dull and earthy
t=T(1.1);n=N(t)
save(1.3*boom(t,80,34,.2,18)+.9*lp(n,700)*np.exp(-t/.09)+.45*bp(n,500,1800)*np.exp(-t/.2)*(1+.6*np.sin(2*np.pi*23*t)),'pslam')
