# Seamless pitched-roof textures: clay pantiles (roof_pitch.jpg) and slate (roof_slate.jpg), 1024^2.
# u runs along the eave, v up the slope (image top = ridge). Run: python blender/city/roof_tex.py
import os, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'art', 'tex')
N = 1024
rnd = random.Random(5)


def noise(sz, sc, seed):
    r = np.random.default_rng(seed); a = r.random((sz // sc + 2, sz // sc + 2))
    im = Image.fromarray((a * 255).astype(np.uint8)).resize((sz + 2 * sc, sz + 2 * sc), Image.BICUBIC)
    return np.asarray(im, np.float32)[sc:sc + sz, sc:sc + sz] / 255


def clay():
    img = np.zeros((N, N, 3), np.float32); RH, TW = 64, 64
    yy, xx = np.mgrid[0:RH, 0:TW].astype(np.float32)
    hump = .72 + .28 * np.sin(xx / TW * math.pi) ** .7                     # barrel profile across the tile
    lap = np.clip(1 - (yy - (RH - 14)) / 14, .45, 1)                       # shadow where the next row overlaps
    lap = np.where(yy > RH - 14, lap, 1) * np.clip(.82 + yy / RH * .25, 0, 1.06)
    for r in range(N // RH):
        off = (TW // 2) * (r % 2)
        for c in range(N // TW + 1):
            base = np.array([rnd.uniform(.58, .74), rnd.uniform(.25, .33), rnd.uniform(.16, .22)])
            if rnd.random() < .12: base *= rnd.uniform(.7, .85)            # odd darker tiles
            if rnd.random() < .08: base = base * .6 + np.array([.32, .3, .18]) * .4   # weathered / mossy
            t = base[None, None, :] * (hump * lap)[..., None]
            t[:, :2] *= .55; t[:, -2:] *= .6                                # gaps
            x0 = c * TW - off; y0 = r * RH
            for dx in (0, N):
                xs, xe = max(x0 - dx, 0), min(x0 - dx + TW, N)
                if xe > xs: img[y0:y0 + RH, xs:xe] = t[:, xs - (x0 - dx):xe - (x0 - dx)]
    n = noise(N, 8, 1)[..., None] * .18 + noise(N, 64, 2)[..., None] * .14 + .84
    img = np.clip(img * n, 0, 1)
    moss = noise(N, 96, 3) > .78
    img[moss] = img[moss] * .7 + np.array([.24, .27, .14]) * .3
    return img


def slate():
    img = np.zeros((N, N, 3), np.float32); RH, TW = 48, 64
    for r in range(N // RH + 1):
        off = (TW // 2) * (r % 2)
        for c in range(N // TW + 2):
            g = rnd.uniform(.2, .3); col = np.array([g, g * 1.04, g * 1.14])
            yy = np.arange(RH, dtype=np.float32)[:, None, None]
            t = np.ones((RH, TW, 3), np.float32) * col * (.78 + .3 * yy / RH)
            t[-4:] *= .45; t[:, :2] *= .5
            x0 = c * TW - off; y0 = r * RH
            for dx in (0, N):
                xs, xe = max(x0 - dx, 0), min(x0 - dx + TW, N); ye = min(y0 + RH, N)
                if xe > xs and ye > y0: img[y0:ye, xs:xe] = t[:ye - y0, xs - (x0 - dx):xe - (x0 - dx)]
    n = noise(N, 6, 4)[..., None] * .2 + noise(N, 80, 5)[..., None] * .12 + .84
    return np.clip(img * n, 0, 1)


for name, fn in (('roof_pitch', clay), ('roof_slate', slate)):
    a = fn(); im = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.SMOOTH)
    im.save(os.path.join(OUT, name + '.jpg'), quality=88); print(name, 'ok')
