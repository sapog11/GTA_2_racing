#!/usr/bin/env python3
"""Story clips: 5 Figma frames per song, English captions, cuts follow the song's ENERGY (quiet -> sad/calm frame, loud chorus -> action frame).
usage: build_stories.py <outdir> [rock|phonk|lofi|techno ...]   (frames in public/art/story/<key><1-5>.jpg; needs ffmpeg, numpy, Pillow)"""
import os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = os.path.join(os.path.dirname(__file__), '..', '..', 'public')
OUT = sys.argv[1]; ONLY = sys.argv[2:]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 720, 1280, 30
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
DUR = 32.0  # story length before end card (lyric stories override per clip)
import json, re
LYR = os.path.join(os.path.dirname(__file__), 'lyrics')
# key: title, mp3, accent, frame use per energy level, last frame, English captions per frame (1..5)
S = {
 'rock': dict(t='ROCK RÁDIO', mp3='rock_alt.mp3', col='#ff2e3b', low=[1], mid=[2, 4], high=[3, 4], last=5,
   cap={1: 'Ústí. Night. Nobody sleeps.', 2: 'Word on the street: Kladivo wants the city.', 3: 'FLOOR IT! THEY ARE RIGHT BEHIND US!', 4: 'One bridge. One hammer. No backing down.', 5: 'Sunrise. The city stays ours.'},
   map=[(r'run|street|siren', [3]), (r'pressure|mercy|exit|wall|bleed|pipes|chest', [4]), (r'fall|find my way|place', [5]), (r'heart|shadow|sky|rain|story', [1, 2])], dur=34),
 'phonk': dict(t='PHONK DRIFT', mp3='phonk_v1.mp3', col='#b04dff', low=[1, 4], mid=[2, 4], high=[3], last=5,
   cap={1: 'Midnight. Engines warm.', 2: 'Kladivo and his crew roll in.', 3: 'DRIFT OR DIE!', 4: 'Do not blink...', 5: 'Dawn. Nobody beat us.'},
   map=[(r'slid|smoke|drift|side to side', [3]), (r'grind|gear|pavement|peel', [1]), (r'midnight|bridge|static|engine|brain', [4]), (r'night shift|shadow|fog|hall', [2]), (r'dawn|sun', [5])], dur=34),
 'lofi': dict(t='LO-FI VEČER', mp3='lofi.mp3', col='#a1887f', low=[2, 4, 1], mid=[1, 4], high=[1, 2], last=5,
   cap={1: 'Rain, coffee, silence.', 2: 'Some things stay in the garage.', 3: '', 4: 'The last tram left a long time ago.', 5: 'Tomorrow is another run.'}),
 'techno': dict(t='TECHNO TOVÁRNA', mp3='techno_v1.mp3', col='#00d0ff', low=[4], mid=[8, 1, 2], high=[6, 7, 3], last=5,
   cap={1: 'Night shift. The line never stops.', 2: 'Sparks, steel, rhythm.', 3: 'THE MACHINE IS THE BEAT!', 4: 'Silence between shifts...', 5: 'Shift over. Hands up.'},
   map=[(r'move your body|factory|rhythm|energy', [6, 7, 3]), (r'machine|breath|dark|steel|fire|spark', [8, 1, 2])], dur=36),
}

def hexrgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def sh(*a): subprocess.run(list(map(str, a)), check=True)

def energy(mp3):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    n = len(x) // 8000
    e = np.sqrt((x[:n * 8000].reshape(n, 8000) ** 2).mean(1))
    k = np.ones(3) / 3
    return np.convolve(e, k, 'same')

def card(text, size, color, path, sub=None, subsize=34, skew=-0.12, rot=-3):
    f = ImageFont.truetype(FONT, size)
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= W * .86 or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = int(size * 1.12); hh = lh * len(lines) + (int(subsize * 1.6) if sub else 0) + 80
    im = Image.new('RGBA', (W, hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sw = max(4, size // 9); y = 30
    for ln in lines:
        x = (W - f.getlength(ln)) / 2
        d.text((x + 5, y + 6), ln, font=f, fill=(0, 0, 0, 255), stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        d.text((x, y), ln, font=f, fill=color, stroke_width=sw, stroke_fill=(0, 0, 0, 255))
        y += lh
    if sub:
        fs = ImageFont.truetype(FONT, subsize); x = (W - fs.getlength(sub)) / 2
        d.text((x, y + 8), sub, font=fs, fill=(255, 255, 255, 255), stroke_width=4, stroke_fill=(0, 0, 0, 255))
    im = im.transform(im.size, Image.AFFINE, (1, skew, -skew * hh / 2, 0, 1, 0), resample=Image.BICUBIC)
    im.rotate(rot, resample=Image.BICUBIC, expand=True).save(path)

def caption(text, path, loud):
    """Comic caption box (yellow, black outline); loud = bigger bold shout."""
    size = 46 if loud else 36
    f = ImageFont.truetype(FONT, size)
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= W * .80 or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur)
    lh = int(size * 1.25); bw = int(max(f.getlength(l) for l in lines)) + 44; bh = lh * len(lines) + 28
    im = Image.new('RGBA', (bw + 14, bh + 14), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, bw + 10, bh + 10], 10, fill=(0, 0, 0, 255))
    d.rounded_rectangle([4, 4, bw, bh], 10, fill=(255, 226, 90, 255) if not loud else (255, 70, 70, 255), outline=(0, 0, 0, 255), width=5)
    y = 14
    for l in lines:
        d.text(((bw - f.getlength(l)) / 2 + 4, y), l, font=f, fill=(15, 15, 15, 255) if not loud else (255, 255, 255, 255)); y += lh
    im.save(path)

def lyric_shots(key, c):
    f = os.path.join(LYR, key + '.json')
    if not os.path.exists(f) or 'map' not in c: return None
    seg = [s for s in json.load(open(f, encoding='utf-8'))['seg'] if s['t'].lower() not in ('music', '') and len(s['t']) > 6]
    # split long segments (whisper merges lines) into ~4 s chunks using word timings
    ex = []
    for s in seg:
        if s['e'] - s['s'] > 5.5 and s.get('w'):
            cur = []; cs = s['w'][0][0]
            for w in s['w']:
                cur.append(w)
                if w[1] - cs >= 3.6:
                    ex.append({'s': cs, 'e': w[1], 't': ''.join(x[2] for x in cur).strip()}); cur = []; cs = w[1]
            if cur: ex.append({'s': cs, 'e': cur[-1][1], 't': ''.join(x[2] for x in cur).strip()})
        else: ex.append(s)
    seg = [s for s in ex if len(s['t']) > 3]
    if len(seg) < 4: return None
    a0 = max(0, seg[0]['s'] - 3); dur = c['dur']
    segs = [s for s in seg if s['s'] - a0 < dur - 3.5]
    shots = []; cnt = {}
    # intro shot (before the first line)
    shots.append([0.0, segs[0]['s'] - a0, 0, 1, None])
    i = 0
    while i < len(segs):
        s = segs[i]; st = s['s'] - a0; txt = s['t']; en = s['e'] - a0
        while i + 1 < len(segs) and (en - st < 2.2) and segs[i + 1]['s'] - a0 - en < 1.5:
            i += 1; txt += ' ' + segs[i]['t']; en = segs[i]['e'] - a0
        nxt = segs[i + 1]['s'] - a0 if i + 1 < len(segs) else min(dur - 3.0, en + 2.0)
        fr = None
        for rx, lst in c['map']:
            if re.search(rx, txt, re.I):
                k = (rx); fr = lst[cnt.get(k, 0) % len(lst)]; cnt[k] = cnt.get(k, 0) + 1; break
        if fr is None: fr = c['mid'][0]
        shots.append([st, max(1.2, nxt - st), 2 if fr in (3, 6, 7) else 1, fr, txt.strip()])
        i += 1
    # fix durations so shots tile [0, end]
    for j in range(len(shots) - 1): shots[j][1] = shots[j + 1][0] - shots[j][0]
    end = shots[-1][0] + shots[-1][1]
    shots.append([end, dur - end, 0, c['last'], None]) if dur - end > 1.0 else None
    if shots[-1][1] < 1.5 and len(shots) > 1: shots[-2][1] += shots[-1][1]; shots.pop()
    shots = [s for s in shots if s[1] > 0.5]
    return a0, dur, shots

def build(key):
    global DUR
    c = S[key]; tmp = tempfile.mkdtemp(); acc = hexrgb(c['col'])
    mp3 = os.path.join(R, 'music', c['mp3'])
    e = energy(mp3); n = len(e)
    LY = lyric_shots(key, c)
    if LY:
        a0, DUR, shots = LY; seq = [s[3] for s in shots]
    else:
        DUR = 32.0
        # window: start so that the loudest 10 s lands ~14 s into the clip
        best, bs = -1, 0
        for s in range(14, max(15, n - 20)):
            m = e[s:s + 10].mean()
            if m > best: best, bs = m, s
        a0 = max(0, bs - 14)
        w = e[a0:a0 + int(DUR)]
        lo, hi = np.percentile(w, 33), np.percentile(w, 66)
        # shots: cut when the energy LEVEL changes (min 2.4 s) or after 4.2 s
        lvl = lambda v: 0 if v < lo else (2 if v > hi else 1)
        shots = []; t = 0.0
        while t < DUR - 3.0:
            l = lvl(w[min(len(w) - 1, int(t + 1))]); d = 2.4
            while t + d < DUR - 3.0 and d < 4.2 and lvl(w[min(len(w) - 1, int(t + d + 1))]) == l: d += 0.6
            shots.append([t, d, l]); t += d
        shots.append([t, DUR - t, 0 if False else 1])
        used = {0: 0, 1: 0, 2: 0}; seq = []; prev = None
        for i, (t0, d, l) in enumerate(shots):
            if i == len(shots) - 1: fr = c['last']
            elif i == 0: fr = 1
            else:
                lst = [c['low'], c['mid'], c['high']][l]
                fr = lst[used[l] % len(lst)]; used[l] += 1
                if fr == prev:
                    used[l] += 1; fr = lst[used[l] % len(lst)]
            prev = fr; seq.append(fr); shots[i].append(fr)
    files = []
    for i, (t0, d, l, fr, *_x) in enumerate(shots):
        frames = int(round(d * FPS)); p = os.path.join(R, 'art', 'story', f'{key}{fr}.jpg')
        z1 = 1.20 if l == 2 else 1.12
        zin = i % 2 == 0
        za, zb = (1.0, z1) if zin else (z1, 1.0)
        vf = (f"scale=1080:1920,zoompan=z='{za}+({zb}-{za})*on/{frames}':x='(iw-iw/zoom)*({0.2 if i%3==0 else 0.8 if i%3==1 else 0.5})':y='(ih-ih/zoom)*0.45':d={frames}:s={W}x{H}:fps={FPS},"
              f"eq=contrast=1.06:saturation={1.25 if l==2 else 1.05 if l==1 else .85},fade=t=in:st=0:d={0.08 if l==2 else 0.25}:color={'white' if l==2 else 'black'},setsar=1")
        f = f'{tmp}/s{i}.mp4'
        sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', p, '-vf', vf, '-frames:v', frames, '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', f)
        files.append(f)
    ed = 4.0; endf = f'{tmp}/end.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-i', os.path.join(R, 'art', 'story', f'{key}{c["last"]}.jpg'), '-vf',
       f"scale=-2:{H},crop={W}:{H},boxblur=12:2,eq=brightness=-0.3,fade=t=in:st=0:d=0.3,setsar=1,fps={FPS}", '-t', ed, '-an', '-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-pix_fmt', 'yuv420p', endf)
    files.append(endf)
    open(f'{tmp}/l.txt', 'w').write(''.join(f"file '{f}'\n" for f in files))
    base = f'{tmp}/base.mp4'
    sh('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/l.txt', '-c', 'copy', base)
    total = DUR + ed
    card(c['t'], 104, (255, 204, 26), f'{tmp}/t1.png', sub='ÚSTÍ RÁDIO')
    card('LISTEN FREE', 80, acc, f'{tmp}/e1.png', sub='andelyusti.cz/radio', subsize=46)
    card('ÚSTÍ – CITY OF ANGELS', 56, (255, 204, 26), f'{tmp}/e2.png', sub='game + radio • free', subsize=36)
    ov = [('t1', 0.2, 2.4, H * 0.18), ('e1', DUR + 0.25, total, H * 0.30), ('e2', DUR + 1.6, total, H * 0.62)]
    for i, (t0, d, l, fr, *x) in enumerate(shots):
        txt = x[0] if x and x[0] else (c['cap'].get(fr, '') if not LY else '')
        if not txt: continue
        if LY and len(txt) > 56: txt = txt[:54].rsplit(' ', 1)[0] + '...'
        caption(txt, f'{tmp}/c{i}.png', l == 2)
        ov.append((f'c{i}', t0 + 0.15, t0 + d - 0.05, H * 0.86))
    inp = ['-i', base]; fc = []; last = '[0:v]'
    for k, (pid, a, b, y) in enumerate(ov, 1):
        inp += ['-loop', '1', '-i', f'{tmp}/{pid}.png']
        fc.append(f"[{k}:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={max(0.2, b-a-0.18):.2f}:d=0.18:alpha=1,setpts=PTS-STARTPTS+{a:.2f}/TB[s{k}]")
        fc.append(f"{last}[s{k}]overlay=x='(W-w)/2':y={int(y)}-h/2:enable='between(t,{a:.2f},{b:.2f})':eof_action=pass[o{k}]")
        last = f'[o{k}]'
    fc.append(f"{last}drawbox=x=0:y=0:w={W}:h=10:color={c['col']}@1:t=fill,drawbox=x=0:y={H-10}:w={W}:h=10:color={c['col']}@1:t=fill[v]")
    ai = len(ov) + 1
    inp += ['-ss', a0, '-i', mp3]
    fc.append(f"[{ai}:a]afade=t=in:st=0:d=0.3,afade=t=out:st={total-1.8:.2f}:d=1.8[a]")
    out = os.path.join(OUT, f'story_{key}_v.mp4')
    sh('ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-t', f'{total:.2f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
       '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out)
    print(key, 'start', a0, 's; frames', seq, '->', out)

for k in S:
    if not ONLY or k in ONLY: build(k)
