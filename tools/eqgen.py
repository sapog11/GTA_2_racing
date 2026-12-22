# Předpočítá spektrum (24 pásem, 12 fps) pro každou skladbu -> public/music/eq/<name>.eq (uint8)
import subprocess,numpy as np,glob,os,sys
SR=22050;FPS=12;NB=24;N=2048
edges=np.geomspace(50,10000,NB+1);fr=np.fft.rfftfreq(N,1/SR)
idx=[(np.searchsorted(fr,edges[i]),max(np.searchsorted(fr,edges[i+1]),np.searchsorted(fr,edges[i])+1)) for i in range(NB)]
win=np.hanning(N)
for f in sorted(glob.glob('public/music/*.mp3')):
    o='public/music/eq/'+os.path.basename(f)[:-4]+'.eq'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    x=np.frombuffer(raw,dtype=np.float32);hop=SR//FPS;nf=max(1,(len(x)-N)//hop)
    M=np.zeros((nf,NB),np.float32)
    for k in range(nf):
        s=np.abs(np.fft.rfft(x[k*hop:k*hop+N]*win))
        for b,(a,e) in enumerate(idx):M[k,b]=s[a:e].mean()
    M=20*np.log10(M+1e-6);hi=np.percentile(M,99);lo=hi-55
    M=np.clip((M-lo)/(hi-lo),0,1)**1.3
    open(o,'wb').write((M*255).astype(np.uint8).tobytes())
    print(o,nf)
