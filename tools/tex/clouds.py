"""Tileable cloud picture for the sky shader -> public/art/tex/clouds.webp (R = density, G = sunlit part, B = thin high clouds)"""
import numpy as np
from PIL import Image
N = 1024; rng = np.random.default_rng(11)
def noise(fr, seed_shift=0):
    g = rng.random((fr, fr)); t = np.arange(N) / N * fr; i = t.astype(int); f = t - i; f = f * f * f * (f * (f * 6 - 15) + 10); j = (i + 1) % fr
    a = g[np.ix_(i, i)]; b = g[np.ix_(i, j)]; c = g[np.ix_(j, i)]; d = g[np.ix_(j, j)]; fx = f[None, :]; fy = f[:, None]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
def fbm(f0, o, gain=.5, billow=False):
    s = 0; w = 1; k = 0
    for q in range(o):
        n = noise(f0 * 2 ** q); n = 1 - abs(n * 2 - 1) if billow else n; s = s + n * w; k += w; w *= gain
    return s / k
def nz(a): return (a - a.min()) / (a.max() - a.min())
base = nz(fbm(4, 4)); puff = nz(fbm(9, 6, .55, True)); d = nz(base * .72 + puff * .42 * nz(base) + .1 * puff)
# warp for wispy edges
wx = (fbm(8, 4) - .5) * 46; wy = (fbm(8, 4) - .5) * 46; Y, X = np.mgrid[0:N, 0:N]; d = d[(Y + wy).astype(int) % N, (X + wx).astype(int) % N]
# sun from +x,-y: march through the density towards the light
occ = np.zeros_like(d); cov = np.clip((d - .47) / .3, 0, 1)
for s in range(1, 15): occ += np.roll(np.roll(cov, -s * 4, 1), s * 3, 0) * (1 - s / 16)
lit = np.exp(-occ * .3); lit = nz(lit) * .75 + .25 * nz(puff)
hi = nz(fbm(3, 5)); st = nz(sum(np.roll(noise(64), k * 3, 1) for k in range(1)) * .0 + noise(32) * .4 + noise(8) * .6); hi = np.clip(hi * .8 + st * .3 - .35, 0, 1)
Image.fromarray((np.dstack([d, lit, nz(hi)]) * 255).astype('uint8')).save('public/art/tex/clouds.webp', quality=86)
