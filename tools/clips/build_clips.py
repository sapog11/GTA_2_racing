#!/usr/bin/env python3
"""Comic-style music clips WITHOUT any paid AI: Ken-Burns moves over the game's comic art, beat-synced cuts, title cards.
usage: build_clips.py <outdir> [station ...]      (needs ffmpeg + Pillow; vertical 720x1280, ~22 s)
Each clip: station name card -> 4-6 beat-cut shots -> end card with andelyusti.cz/radio."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = os.path.join(os.path.dirname(__file__), '..', '..', 'public')
OUT = sys.argv[1]; ONLY = sys.argv[2:]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 720, 1280, 30
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

# key: (title, song title, mp3, start sec in mp3, bpm, accent color, [images...])
C = {
 'rock':     ('ROCK RÁDIO', 'Metal', 'rock_metal.mp3', 14, 140, '#ff2e3b', ['st_rock', 'shootout', 'panel_chase2', 'zombie', 'panel_cutoff', 'gang']),
 'disco':    ('DISCO ÚSTÍ', 'Disco Ústí I', 'disco_v1.mp3', 10, 120, '#ff3fa4', ['st_disco', 'panel_plaza', 'bridge', 'street', 'panel_river', 'kaja']),
 'chem174':  ('CHEMIČKA 174', 'Chemička 174 II', 'chemicka_174.mp3', 12, 174, '#00e676', ['st_chem174', 'panel_chase2', 'panel_chase2', 'racestart', 'shootout', 'panel_car']),
 'jungle':   ('JUNGLE STŘEKOV', 'Jungle Střekov II', 'jungle_strekov.mp3', 12, 160, '#9ccc65', ['st_jungle', 'm_zamek', 'm_labe', 'bridge', 'street', 'panel_river']),
 'oldschool':('OLDSCHOOL HIP-HOP', 'Oldschool HIP-HOP I', 'oldschool_v1.mp3', 10, 90, '#ffcc00', ['st_oldschool', 'rap', 'gang', 'street', 'lucie', 'marek']),
 'phonk':    ('PHONK DRIFT', 'Phonk Drift I', 'phonk_v1.mp3', 10, 140, '#b04dff', ['ld_drift', 'panel_cutoff', 'racestart', 'panel_car', 'panel_chase2', 'shootout']),
 'lofi':     ('LO-FI VEČER', 'LO-FI Večer II', 'lofi.mp3', 8, 80, '#a1887f', ['bridge', 'street', 'panel_river', 'panel_plaza', 'sky', 'kaja']),
}

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def card(text, size, color, path, sub=None, subsize=34, skew=-0.12, rot=-3):
    """Transparent comic title: yellow fill + thick black stroke, skewed."""
    f = ImageFont.truetype(FONT, size)
    # wrap into lines that fit 88% width
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= W * .86 or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = int(size * 1.12); hh = lh * len(lines) + (int(subsize * 1.6) if sub else 0) + 80
    im = Image.new('RGBA', (W, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sw = max(4, size // 9)
    y = 30
    for ln in lines:
        x = (W - f.getlength(ln)) / 2
        d.text((x + 5, y + 6), ln, font=f, fill=(0, 0, 0, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        d.text((x, y), ln, font=f, fill=color, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        y += lh
    if sub:
        fs = ImageFont.truetype(FONT, subsize); x = (W - fs.getlength(sub)) / 2
        d.text((x, y + 8), sub, font=fs, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im = im.transform(im.size, Image.AFFINE, (1, skew, -skew * hh / 2, 0, 1, 0), resample=Image.BICUBIC)
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    im.save(path)

def sh(*a):
    subprocess.run(list(map(str, a)), check=True)

def build(key):
    title, song, mp3, a0, bpm, col, imgs = C[key]
    B = 60.0 / bpm; tmp = tempfile.mkdtemp(); acc = hexrgb(col)
    # shots: 2 beats each for fast tempos, 4 beats for slow ones
    nb = 2 if bpm >= 120 else 4
    sd = nb * B; n_shots = max(5, int(17.0 / sd))
    files = []
    for i in range(n_shots):
        src = imgs[i % len(imgs)]
        p = os.path.join(R, 'art', src + '.jpg')
        frames = int(round(sd * FPS))
        zin = i % 2 == 0
        # cover-scale the art to 1.5x the output height, take a window that pans left<->right
        z0, z1 = (1.0, 1.22) if zin else (1.22, 1.0)
        pan = ('(iw-iw/zoom)*on/%d' % frames) if i % 3 else ('(iw-iw/zoom)*(1-on/%d)' % frames)
        vf = (f"scale=-2:{int(H*1.5)},crop={int(W*1.5)}:{int(H*1.5)}:(iw-{int(W*1.5)})*{[.5,.2,.8][i%3]}:0,"
              f"zoompan=z='{z0}+({z1}-{z0})*on/{frames}':x='{pan}':y='(ih-ih/zoom)/2':d={frames}:s={W}x{H}:fps={FPS},"
              f"eq=contrast=1.08:saturation=1.15,fade=t=in:st=0:d=0.08:color=white,setsar=1")
        f = f'{tmp}/s{i}.mp4'
        sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', p, '-vf', vf, '-frames:v', frames, '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', f)
        files.append(f)
    # end card shot: first image, blurred + darkened
    ed = 4.0
    endf = f'{tmp}/end.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', os.path.join(R, 'art', imgs[0] + '.jpg'), '-vf',
       f"scale=-2:{H},crop={W}:{H},boxblur=14:2,eq=brightness=-0.28,fade=t=in:st=0:d=0.1:color=white,setsar=1,fps={FPS}",
       '-t', ed, '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', endf)
    files.append(endf)
    open(f'{tmp}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
    base = f'{tmp}/base.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt', '-c', 'copy', base)
    total = n_shots * sd + ed
    # title cards
    card(title, 110, (255, 204, 26), f'{tmp}/t1.png', sub='ÚSTÍ RÁDIO')
    card('♪ ' + song, 52, (255, 255, 255), f'{tmp}/t2.png', skew=-0.08, rot=-2)
    card('POSLOUCHEJ ZDARMA', 78, acc, f'{tmp}/t3.png', sub='andelyusti.cz/radio', subsize=46)
    card('ÚSTÍ – MĚSTO ANDĚLŮ', 60, (255, 204, 26), f'{tmp}/t4.png', sub='hra + rádio • zdarma', subsize=36)
    ov = [('t1', 0.1, 2.6, H * 0.30), ('t2', 2.4, total - ed - 0.1, H * 0.80), ('t3', total - ed + 0.25, total, H * 0.30), ('t4', total - ed + 1.6, total, H * 0.62)]
    inp = ['-i', base]; fc = []; last = '[0:v]'
    for k, (pid, a, b, y) in enumerate(ov, 1):
        inp += ['-loop', '1', '-i', f'{tmp}/{pid}.png']
        fc.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={b-a-0.18:.2f}:d=0.18:alpha=1,setpts=PTS-STARTPTS+{a:.2f}/TB,"
                  f"scale=w='iw*(1+0.3*max(0,1-(t-{a:.2f})/0.15))':h=-1:eval=frame[s{k}]")
        fc.append(f"{last}[s{k}]overlay=x='(W-w)/2':y={int(y)}-h/2:enable='between(t,{a:.2f},{b:.2f})':eof_action=pass[o{k}]")
        last = f'[o{k}]'
    # accent bars top/bottom
    fc.append(f"{last}drawbox=x=0:y=0:w={W}:h=10:color={col}@1:t=fill,drawbox=x=0:y={H-10}:w={W}:h=10:color={col}@1:t=fill[v]")
    ai = len(ov) + 1
    inp += ['-ss', a0, '-i', os.path.join(R, 'music', mp3)]
    fc.append(f"[{ai}:a]afade=t=in:st=0:d=0.3,afade=t=out:st={total-1.6:.2f}:d=1.6[a]")
    out = os.path.join(OUT, f'clip_{key}_v.mp4')
    sh('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
       '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out)
    print(out, f'{total:.1f}s')

for k in C:
    if not ONLY or k in ONLY: build(k)
