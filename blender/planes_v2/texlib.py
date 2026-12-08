# PIL painting helpers on the 20x20 m atlas (see lib.Atlas): colour + height (-> normal map).
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = 'C:/Windows/Fonts/arialbd.ttf'
FONT_GRAF = 'C:/Windows/Fonts/impact.ttf' if os.path.exists('C:/Windows/Fonts/impact.ttf') else FONT

class Canvas:
    def __init__(self, W=2048, SS=2, base=(150, 150, 150)):
        self.W, self.SS = W, SS; self.R = W * SS
        self.col = Image.new('RGB', (self.R, self.R), base); self.hgt = Image.new('L', (self.R, self.R), 128)
        self.dc = ImageDraw.Draw(self.col); self.dh = ImageDraw.Draw(self.hgt)

    def PX(self, a):
        return ((a[0] + 10) / 20 * self.R, (1 - (a[1] + 10) / 20) * self.R)

    def m(self, metres):  # metres -> pixels
        return metres / 20 * self.R

    def poly(self, P, pts, fill=None, outline=None, w=2, depth=0):
        q = [P(*p) for p in pts]
        if fill: self.dc.polygon(q, fill=fill)
        if outline:
            self.dc.line(q + [q[0]], fill=outline, width=int(w * self.SS))
            if depth: self.dh.line(q + [q[0]], fill=128 - depth, width=int(w * self.SS) + 1)

    def line(self, P, a, b, w=2, c=(50, 54, 60), depth=40):
        self.dc.line([P(*a), P(*b)], fill=c, width=int(w * self.SS))
        if depth: self.dh.line([P(*a), P(*b)], fill=128 - depth, width=int(w * self.SS) + 1)

    def polyline(self, P, pts, w=2, c=(50, 54, 60), depth=40):
        for a, b in zip(pts, pts[1:]): self.line(P, a, b, w, c, depth)

    def rivets(self, P, a, b, step=0.1, off=0.04, c=(100, 104, 110)):
        ax, ay = a; bx, by = b; L = math.hypot(bx - ax, by - ay)
        if L < 1e-6: return
        nx, ny = -(by - ay) / L * off, (bx - ax) / L * off; n = max(2, int(L / step))
        for i in range(1, n):
            t = i / n; px, py = P(ax + (bx - ax) * t + nx, ay + (by - ay) * t + ny); r = 1.4 * self.SS
            self.dc.ellipse([px - r, py - r, px + r, py + r], fill=c); self.dh.ellipse([px - r, py - r, px + r, py + r], fill=148)

    def text(self, P, s, x, y, size, rot=0, fill=(255, 255, 255), outline=None, ow=0.08, font=FONT, skew=0.0):
        hpx = max(8, int(self.m(size)))
        f = ImageFont.truetype(font, hpx)
        tw = int(f.getlength(s)) + hpx; th = int(hpx * 1.8)
        def layer(stroke):
            t = Image.new('L', (tw, th), 0)
            ImageDraw.Draw(t).text((tw / 2, th / 2), s, font=f, fill=255, anchor='mm', stroke_width=stroke)
            if skew: t = t.transform(t.size, Image.AFFINE, (1, skew, -skew * th / 2, 0, 1, 0), Image.BICUBIC)
            return t.rotate(rot, expand=True, resample=Image.BICUBIC)
        px, py = P(x, y)
        if outline:
            t = layer(max(1, int(hpx * ow)))
            self.col.paste(Image.new('RGB', t.size, outline), (int(px - t.width / 2), int(py - t.height / 2)), t)
        t = layer(0)
        self.col.paste(Image.new('RGB', t.size, fill), (int(px - t.width / 2), int(py - t.height / 2)), t)

    def stripes_clip(self, P, region, draw_fn):
        """draw on a layer, then keep it only inside `region` polygon (metres in P space)."""
        lay = Image.new('RGBA', (self.R, self.R), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        draw_fn(d)
        mask = Image.new('L', (self.R, self.R), 0); ImageDraw.Draw(mask).polygon([P(*p) for p in region], fill=255)
        a = Image.fromarray(np.minimum(np.asarray(lay.split()[3]), np.asarray(mask)))
        self.col.paste(lay.convert('RGB'), (0, 0), a)

    def weather(self, grain=0.06, streak=0.05, seed=1):
        rng = np.random.default_rng(seed); R = self.R
        g = Image.fromarray((rng.random((R // 4, R // 4)) * 255).astype(np.uint8)).resize((R, R), Image.BILINEAR)
        s = Image.fromarray((rng.random((R // 24, 6)) * 255).astype(np.uint8)).resize((R, R), Image.BICUBIC)
        c = np.asarray(self.col).astype(np.float32)
        c *= (1 - grain / 2 + grain * np.asarray(g, np.float32)[..., None] / 255) * (1 - streak / 2 + streak * np.asarray(s, np.float32)[..., None] / 255)
        self.col = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)); self.dc = ImageDraw.Draw(self.col)

    def save(self, out_col, out_nrm, k=5.0):
        col = self.col.resize((self.W, self.W), Image.LANCZOS)
        hgt = self.hgt.resize((self.W, self.W), Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.6))
        h = np.asarray(hgt, np.float32) / 255.0
        dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * k; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * k
        n = np.dstack([-dx, dy, np.ones_like(h)]); n /= np.linalg.norm(n, axis=2, keepdims=True)
        col.save(out_col); Image.fromarray(((n * .5 + .5) * 255).astype(np.uint8)).save(out_nrm)
