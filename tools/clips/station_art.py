#!/usr/bin/env python3
"""Free (no AI credits) pop-up art for radio stations: crops existing comic art to 720x480, tints with the station colour, adds halftone + vignette.
usage: station_art.py   -> public/art/st_<key>.jpg for every station that has none yet (--force to redo)"""
import os, sys, re, json
from PIL import Image, ImageDraw, ImageChops, ImageEnhance, ImageFilter
R = os.path.join(os.path.dirname(__file__), '..', '..', 'public')
SRC = {'macht': 'racestart', 'phonk': 'ld_drift', 'synth': 'street', 'techno': 'shootout', 'tramp': 'm_labe', 'labe': 'panel_river',
       'noc': 'panel_plaza', 'dnb': 'panel_chase2', 'liquid': 'm_leky', 'lofi': 'm_taxi', 'rap': 'rap', 'trap': 'gang'}
COL = {'macht': '#ff8a00', 'phonk': '#b04dff', 'synth': '#5c6bff', 'techno': '#00d0ff', 'tramp': '#8bc34a', 'labe': '#29b6f6',
       'noc': '#7e57c2', 'dnb': '#1de9b6', 'liquid': '#4dd0e1', 'lofi': '#a1887f', 'rap': '#ff7043', 'trap': '#e040fb'}
def rgb(h): h = h.lstrip('#'); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
W, H = 720, 480
for k, s in SRC.items():
    out = os.path.join(R, 'art', f'st_{k}.jpg')
    if os.path.exists(out) and '--force' not in sys.argv: continue
    p = os.path.join(R, 'art', s + '.jpg')
    if not os.path.exists(p): print('missing', s); continue
    im = Image.open(p).convert('RGB'); w, h = im.size
    tw, th = (w, int(w * 2 / 3)) if h >= w * 2 / 3 else (int(h * 3 / 2), h)
    x0, y0 = (w - tw) // 2, (h - th) // 3
    im = im.crop((x0, y0, x0 + tw, y0 + th)).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12)
    c = rgb(COL[k])
    tint = Image.new('RGB', (W, H), c)
    im = Image.blend(im, ImageChops.multiply(im, tint), .38)
    # colour glow from bottom
    g = Image.new('L', (W, H)); d = ImageDraw.Draw(g)
    for y in range(H): d.line([(0, y), (W, y)], fill=int(130 * (y / H) ** 2))
    im = Image.composite(Image.new('RGB', (W, H), c), im, g.point(lambda v: v * .55))
    # halftone dots on the lower third
    ov = Image.new('L', (W, H), 0); d = ImageDraw.Draw(ov)
    for yy in range(int(H * .62), H, 9):
        for xx in range((yy // 9 % 2) * 4, W, 9):
            r = 1 + 2.4 * (yy - H * .62) / (H * .38); d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=70)
    im = Image.composite(Image.new('RGB', (W, H), (0, 0, 0)), im, ov)
    # vignette
    v = Image.new('L', (W, H), 0); dv = ImageDraw.Draw(v); dv.ellipse([-W * .25, -H * .25, W * 1.25, H * 1.25], fill=255); v = v.filter(ImageFilter.GaussianBlur(70))
    im = Image.composite(im, ImageEnhance.Brightness(im).enhance(.55), v)
    im.save(out, quality=84); print('wrote', out)
