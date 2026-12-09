# Rebuild facade emissive maps from the windows actually painted on each kit texture (the old *_em masks
# were offset). Windows are found per floor band by edge-density profiles; a window is lit if the old mask
# touched it (keeps the lit/dark pattern). Only the glass glows: shrunk rect, ceiling gradient, warm palette,
# base-texture detail kept. Writes kit_*_em2.jpg and a debug overlay. Run: python blender/city/window_em.py
import os, random, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'art', 'tex')
DBG = sys.argv[1] if len(sys.argv) > 1 else None
rnd = random.Random(11)
PAL = [(1., .78, .45)] * 4 + [(1., .7, .36)] * 3 + [(1., .86, .62)] * 2 + [(.95, .92, .85), (.62, .75, 1.), (1., .6, .28)]
W3 = np.array([.3, .59, .11])


def runs(mask, minlen):
    r = []; i = 0; n = len(mask)
    while i < n:
        if mask[i]:
            j = i
            while j < n and mask[j]: j += 1
            if j - i >= minlen: r.append((i, j))
            i = j
        else: i += 1
    return r


dbg = []
ALL = {}
for k in ['plaster', 'brick', 'panel', 'modern', 'industrial', 'stone', 'baroque', 'plaster2', 'func', 'panel2', 'brick2']:
    base = np.asarray(Image.open(os.path.join(D, 'kit_%s.jpg' % k)).convert('RGB'), np.float32) / 255
    old = np.asarray(Image.open(os.path.join(D, 'kit_%s_em.jpg' % k)).convert('L'), np.float32) / 255
    N = base.shape[0]; lum = base @ W3
    g = np.hypot(ndimage.sobel(lum, 0), ndimage.sobel(lum, 1))
    out = np.zeros_like(base); rects = []
    med = np.median(base.reshape(-1, 3), 0); dist = np.abs(base - med).sum(2)
    sat = base.max(2) - base.min(2)
    g = np.hypot(ndimage.sobel(lum, 0), ndimage.sobel(lum, 1)); gmed = np.median(g)
    cands = [dist > t for t in (.15, .2, .28, .36, .45)] + [(lum > .55) & (sat < .14), (lum > .45) & (sat < .1), lum < np.median(lum) - .12]
    best = []
    for msk in cands:
        for cl in (5, 9, 13):
            m = ndimage.binary_closing(msk, np.ones((cl, cl)))
            m = ndimage.binary_opening(m, np.ones((5, 5)))
            lab, n = ndimage.label(m); rr = []
            for sl in ndimage.find_objects(lab):
                ya, yb, a, b = sl[0].start, sl[0].stop, sl[1].start, sl[1].stop
                w, h = b - a, yb - ya
                if not (N * .04 < w < N * .2 and N * .06 < h < N * .3 and .8 < h / w < 3.2): continue
                if (lab[sl] > 0).mean() < .45 or yb > N * .93: continue
                if g[ya:yb, a:b].mean() < gmed * 1.3: continue
                rr.append((ya, yb, a, b))
            if len(rr) > len(best): best = rr
    rects = best
    ALL[k] = [[round(a / N, 3), round(1 - yb / N, 3), round(b / N, 3), round(1 - ya / N, 3)] for (ya, yb, a, b) in rects]
    for (ya, yb, a, b) in rects:
        h, w = yb - ya, b - a
        Y0, Y1, X0, X1 = ya + int(h * .1), yb - int(h * .08), a + int(w * .12), b - int(w * .12)
        if Y1 - Y0 < 8 or X1 - X0 < 8: continue
        if old[ya:yb, a:b].mean() < .08 and rnd.random() > .2: continue  # keep roughly the old lit pattern
        c = np.array(PAL[rnd.randrange(len(PAL))]) * rnd.uniform(.8, 1.2)
        yy = np.linspace(0, 1, Y1 - Y0)[:, None, None]
        gg = (1.05 - .45 * yy) * c * (.5 + .8 * lum[Y0:Y1, X0:X1, None])
        out[Y0:Y1, X0:X1] = gg
    out = np.asarray(Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
    Image.fromarray(out).save(os.path.join(D, 'kit_%s_em2.jpg' % k), quality=90)
    print(k, len(rects), flush=True)
    if DBG: dbg.append(Image.fromarray((np.clip(base * .5 + out / 255, 0, 1) * 255).astype(np.uint8)).resize((300, 300)))
if DBG:
    c = Image.new('RGB', (300 * 6, 600))
    for i, im in enumerate(dbg): c.paste(im, ((i % 6) * 300, (i // 6) * 300))
    c.save(DBG)

import json
open(os.path.join(D, '..', '..', 'winrects.js'), 'w').write('window.WINRECTS=' + json.dumps(ALL, separators=(',', ':')) + ';')
print('WINRECTS written')
