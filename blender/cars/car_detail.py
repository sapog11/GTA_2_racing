# Sharper, more detailed car textures for models/cars/ai/*.glb (Tripo cars, nose +X, up +Y, side Z, length ~1).
#  - base colour and normal map 1024 -> 2048, unsharp + local contrast
#  - panel gaps / seams found in the texture get darker and get real depth in the normal map
#  - player cars (not traffic_*) get a Ústí street look painted in 3-D:
#    rear-window sticker "ÚSTÍ NAD LABEM", twin side stripes, small "ÚL" tag on the rear fender
# usage: python car_detail.py <src_dir> <dst_dir> [ids...]
import sys, os, io, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from glbtex import read_glb, acc, image_bytes, write_glb, node_world, rasterise

SRC, DST = sys.argv[1], sys.argv[2]
IDS = sys.argv[3:] or [f[:-4] for f in sorted(os.listdir(SRC)) if f.endswith('.glb')]
RES = 2048
FONT = 'C:/Windows/Fonts/impact.ttf' if os.path.exists('C:/Windows/Fonts/impact.ttf') else 'C:/Windows/Fonts/arialbd.ttf'
FONT2 = 'C:/Windows/Fonts/arialbd.ttf'
os.makedirs(DST, exist_ok=True)
ACCENT = {'civka': (60, 255, 40), 'dzip': (255, 140, 0), 'krosik': (255, 220, 0), 'felda': (255, 255, 255), 'golfik': (255, 40, 160),
          'bavorak': (0, 190, 255), 'imprezka': (255, 210, 0), 'supka': (255, 60, 40), 'koncept': (170, 60, 255)}


def text_layer(s, w, h, font=FONT, fill=255, pad=0.08):
    """white text on black, fitted into w x h pixels."""
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im); size = h
    while size > 6:
        f = ImageFont.truetype(font, size); bb = d.textbbox((0, 0), s, font=f)
        if bb[2] - bb[0] <= w * (1 - 2 * pad) and bb[3] - bb[1] <= h * (1 - 2 * pad): break
        size -= 2
    d.text((w / 2, h / 2), s, font=f, fill=fill, anchor='mm')
    return np.asarray(im, np.float32) / 255


def sample(layer, u, v):
    """layer HxW in 0..1, u,v in 0..1 (u right, v down) -> values; outside -> 0."""
    H, W = layer.shape; x = (u * W).astype(int); y = (v * H).astype(int)
    ok = (x >= 0) & (y >= 0) & (x < W) & (y < H); out = np.zeros(u.shape, np.float32)
    out[ok] = layer[y[ok], x[ok]]; return out


def process(cid):
    j, b = read_glb(f'{SRC}/{cid}.glb')
    mat = j['materials'][0]; ci = j['textures'][mat['pbrMetallicRoughness']['baseColorTexture']['index']]['source']
    ni = j['textures'][mat['normalTexture']['index']]['source'] if 'normalTexture' in mat else None
    W = node_world(j); TU, TP, TN = [], [], []; body_bb = None; wheels = []
    for i, n in enumerate(j['nodes']):
        if 'mesh' not in n: continue
        M = W[i]
        if n.get('name', '').startswith('Wheel'): wheels.append(M[:3, 3])
        for pr in j['meshes'][n['mesh']]['primitives']:
            if pr.get('material', 0) != 0 or 'TEXCOORD_0' not in pr['attributes']: continue
            P = acc(j, b, pr['attributes']['POSITION']).astype(np.float64); N = acc(j, b, pr['attributes']['NORMAL']).astype(np.float64)
            UV = acc(j, b, pr['attributes']['TEXCOORD_0']).astype(np.float32); I = acc(j, b, pr['indices']).reshape(-1, 3)
            P = (np.c_[P, np.ones(len(P))] @ M.T)[:, :3]; N = N @ M[:3, :3].T
            if n.get('name') == 'Body': body_bb = (P.min(0), P.max(0))
            TU.append(UV[I]); TP.append(P[I].astype(np.float32)); TN.append(N[I].astype(np.float32))
    TU, TP, TN = np.concatenate(TU), np.concatenate(TP), np.concatenate(TN)
    pos, nrm, cov = rasterise(TU, TP, TN, RES)
    lo, hi = body_bb; L, H, Wd = hi - lo
    # ---------------- base colour: upscale, sharpen, local contrast
    col = Image.open(io.BytesIO(image_bytes(j, b, ci))).convert('RGB').resize((RES, RES), Image.LANCZOS)
    col = col.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2))
    C = np.asarray(col, np.float32) / 255
    lum = C @ np.array([.3, .59, .11], np.float32)
    blur = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
    C = np.clip(C + (lum - blur)[..., None] * 0.35, 0, 1)
    # ---------------- seams: thin dark lines relative to their surroundings
    b3 = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)), np.float32) / 255
    seam = np.clip(((b3 - lum) / np.maximum(b3, 0.05) - 0.2) * 6, 0, 1) * cov * (b3 > 0.12)
    seam = np.asarray(Image.fromarray((seam * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)), np.float32) / 255
    C = C * (1 - 0.3 * seam[..., None])
    # ---------------- street style for player cars (3-D placed decals)
    X, Y, Z = pos[..., 0], pos[..., 1], pos[..., 2]; nx, ny, nz = nrm[..., 0], nrm[..., 1], nrm[..., 2]
    fx = (X - lo[0]) / L; fy = (Y - lo[1]) / H; fz = (Z - lo[2]) / Wd
    def far_from_wheels(m):
        for w in wheels:
            m = m & (np.hypot(X - w[0], Y - w[1]) > 0.115)
        return m
    if not cid.startswith('traffic') and cid in ACCENT:
        acc_c = np.array(ACCENT[cid], np.float32) / 255
        side = (np.abs(nz) > 0.6) & cov
        paint = side & far_from_wheels(np.ones_like(cov)) & (fy > 0.17) & (fy < 0.45)
        pm = paint & (fy > 0.25) & (fy < 0.36)
        base_l = float(np.median(lum[pm])) if pm.any() else 0.5
        stripe = np.array([1, 1, 1], np.float32) if base_l < 0.55 else np.array([0.05, 0.05, 0.06], np.float32)
        # twin stripes along the doors
        y1 = 0.33
        s1 = paint & (np.abs(fy - y1) < 0.012) & (fx > 0.12) & (fx < 0.92)
        s2 = paint & (np.abs(fy - (y1 - 0.035)) < 0.006) & (fx > 0.14) & (fx < 0.9)
        C[s1] = stripe; C[s2] = acc_c
        # "ÚL" tag on the rear fender, both sides read front-to-back correctly
        tag = text_layer('ÚSTÍ', 600, 160, FONT)
        ru = (fx - 0.06) / 0.2; rv = 1 - (fy - 0.36) / 0.08
        left = side & (nz > 0); right = side & (nz < 0)
        tv = np.zeros_like(fx)
        tv[left] = sample(tag, 1 - ru[left], rv[left]); tv[right] = sample(tag, ru[right], rv[right])
        tv *= far_from_wheels(np.ones_like(cov)) & (fy > 0.3)
        # (fender tag disabled: lands badly on some bodies)
        # windshield sun-strip: forward-up facing glass near the roof line
        ws = cov & (nx > 0.25) & (ny > 0.25) & (fx > 0.4) & (fx < 0.8)
        sat = C.max(2) - C.min(2)
        glass = ws & (lum < 0.32) & (sat < 0.12)
        if glass.sum() > 500: ws = glass
        if False and ws.any():                     # windshield sun-strip: dropped at the user's request
            ytop = np.percentile(Y[ws], 97); yb = ytop - 0.22 * (ytop - np.percentile(Y[ws], 3))
            band = ws & (Y > yb) & (Y < ytop + 0.01) & (lum < 0.5)
            C[band] = C[band] * 0.15 + np.array([0.02, 0.03, 0.06]) * 0.85
            lay = text_layer('ÚSTÍ', 900, 180, FONT)
            u = 1 - (Z - lo[2]) / Wd; v = (ytop - Y) / (ytop - yb)
            t = sample(lay, u, v) * band
            C = C * (1 - t[..., None]) + acc_c * t[..., None]
        # rear-window sticker
        rw = cov & (nx < -0.25) & (ny > 0.15) & (lum < 0.45) & (fx < 0.35) & (fy > 0.55)
        if rw.any():
            ytop = np.percentile(Y[rw], 95); yb = ytop - 0.16 * (ytop - np.percentile(Y[rw], 5))
            lay = text_layer('ÚSTÍ NAD LABEM', 1400, 150, FONT2)
            u = (Z - lo[2]) / Wd; v = (ytop - Y) / (ytop - yb)
            t = sample(lay, (u - 0.15) / 0.7, v) * rw
            C = C * (1 - t[..., None]) + np.array([1, 1, 1]) * 0.95 * t[..., None]
    out = Image.fromarray((np.clip(C, 0, 1) * 255).astype(np.uint8))
    bio = io.BytesIO(); (out if not cid.startswith('traffic') else out.resize((1024, 1024), Image.LANCZOS)).save(bio, 'JPEG', quality=87); new = {ci: bio.getvalue()}   # GPU budget: 2048 only for player cars
    # ---------------- normal map: upscale + seam grooves
    if ni is not None:
        nm = Image.open(io.BytesIO(image_bytes(j, b, ni))).convert('RGB').resize((RES, RES), Image.LANCZOS)
        Nn = np.asarray(nm, np.float32) / 127.5 - 1
        h = np.asarray(Image.fromarray((seam * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
        dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 2.2; dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 2.2
        Nn = Nn + np.dstack([dx, -dy, np.zeros_like(h)])               # groove = negative height
        Nn /= np.maximum(np.linalg.norm(Nn, axis=2, keepdims=True), 1e-6)
        bio = io.BytesIO(); Image.fromarray(((Nn * .5 + .5) * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(bio, 'JPEG', quality=90); new[ni] = bio.getvalue()
    for k in new: j['images'][k]['mimeType'] = 'image/jpeg'
    write_glb(f'{DST}/{cid}.glb', j, b, new)
    out.resize((1024, 1024)).save(f'{DST}/../{cid}_col_preview.jpg', quality=80) if os.path.isdir(f'{DST}/..') else None
    print('car', cid, os.path.getsize(f'{DST}/{cid}.glb'))


for c in IDS: process(c)
