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


def gblur(A, r):
    from scipy.ndimage import gaussian_filter
    return np.dstack([gaussian_filter(A[..., k].astype(np.float32), r) for k in range(A.shape[2])])


def flatten_paint(C, pos, nrm, cov, bb, cell=0.022):
    """Tripo bakes blotchy lighting and 'dents' into the albedo. Replace the paint's low/mid frequencies by a
    3-D smoothed colour field (voxel average, trilinear), keep only fine detail (seams, edges)."""
    lo, hi = bb; ext = hi - lo
    fy = (pos[..., 1] - lo[1]) / ext[1]
    side = cov & (np.abs(nrm[..., 2]) > 0.6) & (fy > 0.3) & (fy < 0.55)
    if side.sum() < 500: return C, None
    ref = colour_mode(C, side)
    dist = np.linalg.norm(C - ref, axis=2); lref = ref.mean()
    paint = cov & (dist < 0.16 + 0.25 * lref)                 # tolerant on light paints (baked shading spans more)
    from scipy.ndimage import gaussian_filter
    lum_ = C @ np.array([.3, .59, .11], np.float32); near = gaussian_filter(paint.astype(np.float32), 4) > .35
    core = paint.copy()                                       # colour statistics from clean paint only
    paint = paint | (cov & near & (lum_ > ref @ np.array([.3, .59, .11])) & (dist < .55))  # + baked highlights / chips
    if paint.sum() < 2000: return C, None
    g = np.floor((pos - lo) / cell).astype(int) + 1; dims = g[cov].max(0) + 3
    S = np.zeros(tuple(dims) + (3,)); Nn = np.zeros(tuple(dims))
    pi = g[core]; np.add.at(S, (pi[:, 0], pi[:, 1], pi[:, 2]), C[core]); np.add.at(Nn, (pi[:, 0], pi[:, 1], pi[:, 2]), 1)
    for ax in range(3):                                       # 3-tap box blur on the grid (x3 axes)
        S = (np.roll(S, 1, ax) + S + np.roll(S, -1, ax)); Nn = (np.roll(Nn, 1, ax) + Nn + np.roll(Nn, -1, ax))
    M = S / np.maximum(Nn, 1e-6)[..., None]
    f = (pos - lo) / cell + 0.5; i0 = np.floor(f).astype(int); t = f - i0
    out = np.zeros_like(C); wsum = np.zeros(C.shape[:2])
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                ix = np.clip(i0[..., 0] + dx, 0, dims[0] - 1); iy = np.clip(i0[..., 1] + dy, 0, dims[1] - 1); iz = np.clip(i0[..., 2] + dz, 0, dims[2] - 1)
                w = (t[..., 0] if dx else 1 - t[..., 0]) * (t[..., 1] if dy else 1 - t[..., 1]) * (t[..., 2] if dz else 1 - t[..., 2])
                w = w * (Nn[ix, iy, iz] > 0.5)
                out += M[ix, iy, iz] * w[..., None]; wsum += w
    sm = out / np.maximum(wsum, 1e-6)[..., None]
    # blemishes: small non-paint islands on the upper body (dark blotches on light paint, grey scratches on
    # black paint) that are surrounded by paint -> repaint from the smoothed paint field. Glass/vents are big.
    from scipy import ndimage
    cand = cov & ~paint & (nrm[..., 1] > .3) & (fy > .45)
    cand = ndimage.binary_dilation(cand, iterations=2) & cov & ~core
    lab, n = ndimage.label(cand)
    if n:
        idx = np.arange(1, n + 1)
        sizes = ndimage.sum(np.ones(lab.shape, np.float32), lab, idx)
        nearP = gaussian_filter(paint.astype(np.float32), 10)
        around = ndimage.mean(nearP, lab, idx)
        ok = (sizes < C.shape[0] * C.shape[1] * .0016) & (around > .5)
        blem = ok[np.maximum(lab - 1, 0)] & (lab > 0) & (wsum > 0.3)
        print('  blemishes', int(ok.sum()), 'px', int(blem.sum()))
        paint = paint | blem
    detail = C - gblur(C, 2.0); detail[paint & ~core] = 0      # specks: no detail carried over
    m = gblur((paint & (wsum > 0.3)).astype(np.float32)[..., None], 1.5)[..., 0]
    new = np.clip(sm + detail * 0.7, 0, 1)
    R = C * (1 - m[..., None]) + new * m[..., None]
    # 2-D hole fill: small non-paint specks inside paint islands (incl. texels the rasteriser missed) take the
    # normalised-blur colour of the surrounding paint
    holes = ~paint; lab, n = ndimage.label(holes)
    if n:
        idx = np.arange(1, n + 1); sizes = ndimage.sum(np.ones(lab.shape, np.float32), lab, idx)
        around = ndimage.mean(gaussian_filter(paint.astype(np.float32), 6), lab, idx)
        ok = (sizes < C.shape[0] * C.shape[1] * .0012) & (around > .55)
        hm = ok[np.maximum(lab - 1, 0)] & (lab > 0)
        hm = ndimage.binary_dilation(hm, iterations=1)
        pw = paint & ~hm
        num = np.dstack([gaussian_filter(R[..., k] * pw, 5) for k in range(3)]); den = gaussian_filter(pw.astype(np.float32), 5)
        fill = num / np.maximum(den, 1e-4)[..., None]
        R[hm] = fill[hm]; m = np.maximum(m, hm.astype(np.float32))
        print('  holes', int(ok.sum()), 'px', int(hm.sum()))
    return R, m


def vox_sample(pos, lo, cell, sel, vals):
    """average `vals` of texels `sel` per voxel (3-tap blurred), trilinear sample back at every texel"""
    g = np.floor((pos - lo) / cell).astype(int) + 1; dims = np.maximum(g.reshape(-1, 3).max(0) + 3, 3)
    S = np.zeros(tuple(dims) + (vals.shape[-1],)); Nn = np.zeros(tuple(dims))
    pi = g[sel]; np.add.at(S, (pi[:, 0], pi[:, 1], pi[:, 2]), vals[sel]); np.add.at(Nn, (pi[:, 0], pi[:, 1], pi[:, 2]), 1)
    for ax in range(3):
        S = np.roll(S, 1, ax) + S + np.roll(S, -1, ax); Nn = np.roll(Nn, 1, ax) + Nn + np.roll(Nn, -1, ax)
    M = S / np.maximum(Nn, 1e-6)[..., None]
    f = (pos - lo) / cell + 0.5; i0 = np.floor(f).astype(int); t = f - i0
    out = np.zeros(pos.shape[:2] + (vals.shape[-1],)); ws = np.zeros(pos.shape[:2])
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                ix = np.clip(i0[..., 0] + dx, 0, dims[0] - 1); iy = np.clip(i0[..., 1] + dy, 0, dims[1] - 1); iz = np.clip(i0[..., 2] + dz, 0, dims[2] - 1)
                w = (t[..., 0] if dx else 1 - t[..., 0]) * (t[..., 1] if dy else 1 - t[..., 1]) * (t[..., 2] if dz else 1 - t[..., 2]) * (Nn[ix, iy, iz] > .5)
                out += M[ix, iy, iz] * w[..., None]; ws += w
    return out / np.maximum(ws, 1e-6)[..., None], ws


def colour_mode(C, sel):
    """most common colour (12^3 histogram) of the selected texels, refined by the median of its bin"""
    lum = C @ np.array([.3, .59, .11], np.float32); lit = sel & (lum > .13)
    if lit.sum() > .25 * sel.sum(): sel = lit                 # black glass/tyres/trim must not win over the paint
    q = np.clip((C[sel] * 12).astype(int), 0, 11); k = q[:, 0] * 144 + q[:, 1] * 12 + q[:, 2]
    b = np.bincount(k, minlength=1728).argmax(); return np.median(C[sel][k == b], 0)


def dehighlight(C, pos, nrm, cov, bb):
    """Tripo bakes the studio key light as big whitish blotches on roofs/bonnets. Up-facing texels that are a
    washed-out version of the car's paint (side colour) or of its roof colour are set back to that colour."""
    lo, hi = bb; ext = hi - lo
    fy = (pos[..., 1] - lo[1]) / ext[1]; lw = np.array([.3, .59, .11], np.float32); lum = C @ lw
    side = cov & (np.abs(nrm[..., 2]) > 0.6) & (fy > 0.3) & (fy < 0.55)
    top = cov & (nrm[..., 1] > .7) & (fy > .75)
    refs = []; zone = []
    if side.sum() > 500: refs.append(colour_mode(C, side)); zone.append(fy < .72)
    if top.sum() > 500:
        tl = lum[top]; refs.append(colour_mode(C, top & (lum <= np.percentile(tl, 45)))); zone.append(fy >= .72)
    up = np.clip((nrm[..., 1] - .1) / .35, 0, 1)
    W = np.zeros(C.shape[:2]); T = np.zeros_like(C)
    for ref, zn in zip(refs, zone):
        lr = float(ref @ lw); cn = C - lum[..., None]; rn = ref - lr
        hue = np.linalg.norm(cn - rn * np.clip((1 - lum) / max(1 - lr, .05), 0, 1.2)[..., None], axis=2)
        w = np.clip((lum - lr - .04) / .12, 0, 1) * (hue < .08 + .12 * lr + .3 * np.clip(lum - lr - .15, 0, 1)) * up * cov * zn * ((lum - lr) < .55)
        better = w > W; W = np.where(better, w, W); T[better] = ref
        print('  ref', np.round(ref, 2), round(float(w.mean()), 4))
    W = gblur(W[..., None].astype(np.float32), 1.5)[..., 0]; T = gblur(T, 1.5)
    new = np.clip(T + (C - gblur(C, 1.5)) * .35, 0, 1)
    return C * (1 - W[..., None]) + new * W[..., None]


# lamp boxes (fz0, fz1, fy0, fy1) measured on orthographic projections of the bodies
LAMPS = {'bavorak': ('front', 'e46', [(.1, .285, .41, .575), (.715, .9, .41, .575)]),
         'supka': ('rear', 'supra', [(.035, .31, .44, .665), (.69, .965, .44, .665)])}


def lamp_img(kind, w, h):
    """RGBA lamp drawn for a w x h box (u right = outer side, v down)."""
    S = 4; W_, H_ = w * S, h * S; im = Image.new('RGBA', (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if kind == 'e46':      # clear lens, chrome bowl, twin projectors with white 'angel eye' rings, amber strip outside
        d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), radius=int(H_ * .45), fill=(170, 176, 184, 255), outline=(40, 42, 46, 255), width=S * 2)
        for k in range(H_ // 2):
            c = int(150 + 70 * (1 - k / (H_ / 2))); d.line((S * 3, H_ / 2 - k, W_ - S * 3, H_ / 2 - k), fill=(c, c + 4, c + 10, 70))
        R = H_ * .36
        for cx in (W_ * .3, W_ * .66):
            cy = H_ * .52
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(205, 210, 218, 255), outline=(250, 252, 255, 255), width=int(S * 3))
            r2 = R * .55; d.ellipse((cx - r2, cy - r2, cx + r2, cy + r2), fill=(70, 74, 82, 255), outline=(150, 154, 160, 255), width=S)
            r3 = R * .18; d.ellipse((cx - r3 - R * .12, cy - r3 - R * .12, cx + r3 - R * .12, cy + r3 - R * .12), fill=(255, 255, 255, 230))
        d.rounded_rectangle((W_ * .88, H_ * .25, W_ * .98, H_ * .75), radius=S * 3, fill=(255, 150, 30, 255))
    else:                  # supra: smoked housing, big round red lamp + inner ring lamp, chrome bezels
        d.rounded_rectangle((0, 0, W_ - 1, H_ - 1), radius=int(H_ * .48), fill=(40, 12, 14, 255), outline=(20, 20, 22, 255), width=S * 2)
        for cx, R, inner in ((W_ * .7, H_ * .42, False), (W_ * .28, H_ * .42, True)):
            cy = H_ * .5
            d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(185, 20, 22, 255), outline=(190, 190, 195, 255), width=S * 2)
            for k in range(1, 5):
                r = R * (1 - k * .18); d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(235, 60, 50, 255) if k % 2 else (120, 8, 10, 255), width=S * 2)
            if inner: d.ellipse((cx - R * .3, cy - R * .3, cx + R * .3, cy + R * .3), fill=(230, 230, 235, 255))
            d.ellipse((cx - R * .55, cy - R * .75, cx - R * .1, cy - R * .45), fill=(255, 190, 180, 140))
    return np.asarray(im.resize((w, h), Image.LANCZOS), np.float32) / 255


def lamp_fix(cid, C, pos, nrm, cov, bb):
    if cid not in LAMPS: return C
    face, kind, boxes = LAMPS[cid]; lo, hi = bb; ext = hi - lo
    fx = (pos[..., 0] - lo[0]) / ext[0]; fy = (pos[..., 1] - lo[1]) / ext[1]; fz = (pos[..., 2] - lo[2]) / ext[2]
    sgn = 1 if face == 'front' else -1
    facing = cov & (sgn * nrm[..., 0] > .3) & ((fx > .75) if face == 'front' else (fx < .25))
    for side, (z0, z1, y0, y1) in enumerate(boxes):
        img = lamp_img(kind, 400, max(60, int(400 * (y1 - y0) * ext[1] / max((z1 - z0) * ext[2], 1e-6))))
        u = (fz - z0) / (z1 - z0); u = 1 - u if side == 0 else u          # outer side = u 1
        v = 1 - (fy - y0) / (y1 - y0); ok = facing & (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
        H_, W_ = img.shape[:2]; px = np.clip((u[ok] * W_).astype(int), 0, W_ - 1); py_ = np.clip((v[ok] * H_).astype(int), 0, H_ - 1)
        s = img[py_, px]; a = s[:, 3:4]; C[ok] = C[ok] * (1 - a) + s[:, :3] * a
    return C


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
    C = dehighlight(C, pos, nrm, cov, body_bb)
    C, PM = flatten_paint(C, pos, nrm, cov, body_bb)
    # (lamps are rebuilt as 3-D lens meshes at runtime: r3.js aiLamps)
    lum = C @ np.array([.3, .59, .11], np.float32)
    blur = np.asarray(Image.fromarray((lum * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10)), np.float32) / 255
    C = np.clip(C + (lum - blur)[..., None] * 0.12, 0, 1)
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
    # ---------------- metallic-roughness: Tripo's is noisy (glitter = 'dents'); calm paint, smooth the rest
    pbr = mat['pbrMetallicRoughness']
    if 'metallicRoughnessTexture' in pbr:
        mi = j['textures'][pbr['metallicRoughnessTexture']['index']]['source']
        if mi not in new:
            from scipy.ndimage import gaussian_filter
            MR = np.asarray(Image.open(io.BytesIO(image_bytes(j, b, mi))).convert('RGB').resize((RES, RES), Image.LANCZOS), np.float32) / 255
            MR = np.dstack([gaussian_filter(MR[..., k], 3) for k in range(3)])
            if PM is not None:
                tgt = np.array([1, .42, .12], np.float32)          # (occlusion, roughness, metal) for paint
                MR = MR * (1 - PM[..., None]) + tgt * PM[..., None]
            sat_ = C.max(2) - C.min(2); gl = cov & ((C @ np.array([.3, .59, .11])) < .25) & (sat_ < .1)
            MR[gl, 1] = np.minimum(MR[gl, 1], .15)                 # glass: smooth, not lumpy
            bio = io.BytesIO(); Image.fromarray((np.clip(MR, 0, 1) * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS).save(bio, 'JPEG', quality=90); new[mi] = bio.getvalue()
    for k in new: j['images'][k]['mimeType'] = 'image/jpeg'
    write_glb(f'{DST}/{cid}.glb', j, b, new)
    out.resize((1024, 1024)).save(f'{DST}/../{cid}_col_preview.jpg', quality=80) if os.path.isdir(f'{DST}/..') else None
    print('car', cid, os.path.getsize(f'{DST}/{cid}.glb'))


for c in IDS: process(c)
