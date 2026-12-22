#!/usr/bin/env python3
"""Hook promo (~21 s, 174 BPM cuts). Re-cuts the promo masters: crops away baked captions, adds comic title cards.
usage: build.py <land|vert> <titles_dir> <out.mp4>   (needs ffmpeg; titles from titles.js)"""
import subprocess, sys, os, tempfile
mode, TD, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
R = os.path.join(os.path.dirname(__file__), '..', '..')
SRC = os.path.join(R, 'promo', 'usti_promo_landscape.mp4' if mode == 'land' else 'usti_promo_vertical.mp4')
MUS = os.path.join(R, 'public', 'music', 'chemicka_174.mp3')
W, H = (1280, 720) if mode == 'land' else (720, 1280)
SFX = 'l' if mode == 'land' else 'v'
B = 60 / 174.0
# (source start, beats)
CL = [(4.4,4),(15.0,4),(13.6,4),(6.4,4),(19.4,4),(21.0,4),(31.0,2),(39.4,2),(40.8,2),(26.6,2),(12.2,2),(45.0,2),(8.0,4),(42.2,4)]
tmp = tempfile.mkdtemp()
files = []; t = 0.0; marks = []
for i, (ss, bt) in enumerate(CL):
    d = bt * B; f = f'{tmp}/c{i}.mp4'
    vf = f'crop=iw:ih*0.66:0:0,scale=-2:{H},crop={W}:{H},fade=t=in:st=0:d=0.09:color=white,setsar=1,fps=30'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',f'{d:.3f}','-i',SRC,'-vf',vf,'-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',f],check=True)
    files.append(f); marks.append(t); t += d
# end card from master (logo + store info baked), uncropped
ef = f'{tmp}/end.mp4'; ed = 4.6
subprocess.run(['ffmpeg','-v','error','-y','-ss','48.6','-t',str(ed),'-i',SRC,'-vf',f'scale={W}:{H},fade=t=in:st=0:d=0.12:color=white,setsar=1,fps=30','-an','-c:v','libx264','-preset','fast','-crf','17','-pix_fmt','yuv420p',ef],check=True)
files.append(ef); T_END = t; t += ed; TOTAL = t
open(f'{tmp}/l.txt','w').write(''.join(f"file '{f}'\n" for f in files))
base = f'{tmp}/base.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{tmp}/l.txt','-c','copy',base],check=True)
# title cards: (png id, start, end)
tt = [('t1',0.15,marks[0]+4*B-0.05),('t2',marks[3]+.05,marks[3]+4*B),('t3',marks[5]+.05,marks[5]+4*B),
      ('w1',marks[6],marks[6]+2*B),('w2',marks[7],marks[7]+2*B),('w3',marks[8],marks[8]+2*B),('w4',marks[9],marks[9]+2*B),('w5',marks[10],marks[10]+2*B),
      ('t4',marks[12]+.05,marks[12]+4*B),('t5',marks[13]+.05,marks[13]+4*B),('end',T_END+1.0,TOTAL),('url',T_END+1.6,TOTAL)]
inp = ['-i', base]; fc = []; last = '[0:v]'
for k, (pid, a, b) in enumerate(tt, 1):
    inp += ['-loop','1','-i',f'{TD}/{pid}_{SFX}.png']
    fc.append(f"[{k}:v]format=rgba,setpts=PTS+{a:.3f}/TB,scale=w='iw*(1+0.35*max(0,1-(t-{a:.3f})/0.16))':h=-1:eval=frame[s{k}]")
    fc.append(f"{last}[s{k}]overlay=x='(W-w)/2':y='(H-h)/2':enable='between(t,{a:.3f},{b:.3f})':eof_action=pass[o{k}]")
    last = f'[o{k}]'
inp += ['-ss','0','-i',MUS]; ai = len(tt) + 1
fc.append(f"[{ai}:a]afade=t=in:st=0:d=0.2,afade=t=out:st={TOTAL-1.4:.2f}:d=1.4,volume=1.0[a]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fc),'-map',last,'-map','[a]','-t',f'{TOTAL:.2f}','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
print('ok', OUT, round(TOTAL,1), 's')
