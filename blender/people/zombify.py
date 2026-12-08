# Turns the rigged AI people (models/people/ai/*.glb) into zombie variants (models/people/zombie/*.glb).
# The texture is repainted in 3-D space: every texel knows its surface point (rasterised from the UV layout),
# so rot, blood, dirt and wounds stay continuous across the chaotic Tripo UV islands.
#   - skin  -> sickly grey-green with dark veins, darker eye sockets/mouth
#   - cloth -> desaturated, dirty, torn holes with dried blood rims
#   - blood -> mouth/chest/hands splatter with drips running down
# usage: python zombify.py <src_dir> <dst_dir> [names...]
import sys, os, io, json, struct, math
import numpy as np
from PIL import Image, ImageFilter

SRC, DST = sys.argv[1], sys.argv[2]
NAMES = sys.argv[3:] or ['babicka', 'girl', 'office', 'pub_guy', 'street_guy', 'worker']
RES = 1024
os.makedirs(DST, exist_ok=True)

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}

def read_glb(p):
    d = open(p, 'rb').read()
    n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); o = 20 + n
    bl = struct.unpack('<I', d[o:o + 4])[0]; return j, bytearray(d[o + 8:o + 8 + bl])

def acc(j, b, i):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0); nc = NC[a['type']]; dt = np.dtype(CT[a['componentType']])
    stride = bv.get('byteStride', 0) or nc * dt.itemsize
    raw = np.frombuffer(bytes(b[off:off + stride * (a['count'] - 1) + nc * dt.itemsize]), np.uint8)
    out = np.lib.stride_tricks.as_strided(raw, (a['count'], nc * dt.itemsize), (stride, 1)).copy().view(dt).reshape(a['count'], nc)
    return out

def write_glb(p, j, b, new_img_bytes, img_index):
    # rebuild the BIN chunk: every bufferView copied in order, the image view replaced
    views = j['bufferViews']; nb = bytearray()
    for k, bv in enumerate(views):
        data = new_img_bytes if k == j['images'][img_index]['bufferView'] else bytes(b[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']])
        while len(nb) % 4: nb.append(0)
        bv['byteOffset'] = len(nb); bv['byteLength'] = len(data); nb.extend(data)
    while len(nb) % 4: nb.append(0)
    j['buffers'][0]['byteLength'] = len(nb)
    js = json.dumps(j, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(nb)) + struct.pack('<II', len(js), 0x4E4F534A) + js + struct.pack('<II', len(nb), 0x004E4942) + nb
    open(p, 'wb').write(out)

# ---------- smooth 3-D value noise
rng = np.random.default_rng(13)
PERM = rng.permutation(4096)
GR = rng.random(4096).astype(np.float32)
def vnoise(P, f):
    q = P * f; i = np.floor(q).astype(np.int64); t = q - i; t = t * t * (3 - 2 * t); acc_ = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                h = PERM[(PERM[(PERM[(i[:, 0] + dx) & 4095] + i[:, 1] + dy) & 4095] + i[:, 2] + dz) & 4095]
                w = (t[:, 0] if dx else 1 - t[:, 0]) * (t[:, 1] if dy else 1 - t[:, 1]) * (t[:, 2] if dz else 1 - t[:, 2])
                acc_ = acc_ + GR[h] * w
    return acc_
def fbm(P, f, o=4):
    s, a, n = 0, 1, 0
    for k in range(o): s = s + vnoise(P + k * 17.3, f * 2 ** k) * a; n += a; a *= 0.5
    return s / n

def rgb2hsv(c):
    r, g, b = c[:, 0], c[:, 1], c[:, 2]; mx = c.max(1); mn = c.min(1); d = mx - mn + 1e-6
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    return h, d / (mx + 1e-6), mx

def zombify(name):
    j, b = read_glb(f'{SRC}/{name}.glb')
    prim = j['meshes'][0]['primitives'][0]
    P = acc(j, b, prim['attributes']['POSITION']).astype(np.float32)
    UV = acc(j, b, prim['attributes']['TEXCOORD_0']).astype(np.float32)
    N = acc(j, b, prim['attributes']['NORMAL']).astype(np.float32)
    I = acc(j, b, prim['indices']).reshape(-1, 3)
    ii = j['textures'][j['materials'][prim['material']]['pbrMetallicRoughness']['baseColorTexture']['index']]['source']
    bv = j['bufferViews'][j['images'][ii]['bufferView']]
    src = Image.open(io.BytesIO(bytes(b[bv['byteOffset']:bv['byteOffset'] + bv['byteLength']]))).convert('RGB').resize((RES, RES), Image.LANCZOS)
    col = np.asarray(src, np.float32) / 255
    # normalise the body: y up 0..1
    lo, hi = P.min(0), P.max(0); H = hi[1] - lo[1]; Pn = (P - lo) / H
    # ---- rasterise surface position + normal into texture space
    pos = np.zeros((RES, RES, 3), np.float32); nrm = np.zeros((RES, RES, 3), np.float32); cov = np.zeros((RES, RES), bool)
    U = UV * RES; U[:, 1] = UV[:, 1] * RES                    # glTF uv: v down, image row = v*RES
    for tri in I:
        a, b_, c = U[tri]; xs = (a[0], b_[0], c[0]); ys = (a[1], b_[1], c[1])
        x0, x1 = max(int(min(xs)) - 1, 0), min(int(max(xs)) + 2, RES); y0, y1 = max(int(min(ys)) - 1, 0), min(int(max(ys)) + 2, RES)
        if x1 <= x0 or y1 <= y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        den = (b_[1] - c[1]) * (a[0] - c[0]) + (c[0] - b_[0]) * (a[1] - c[1])
        if abs(den) < 1e-9: continue
        l1 = ((b_[1] - c[1]) * (gx - c[0]) + (c[0] - b_[0]) * (gy - c[1])) / den
        l2 = ((c[1] - a[1]) * (gx - c[0]) + (a[0] - c[0]) * (gy - c[1])) / den; l3 = 1 - l1 - l2
        m = (l1 > -0.02) & (l2 > -0.02) & (l3 > -0.02)
        if not m.any(): continue
        L = np.stack([l1[m], l2[m], l3[m]], 1)
        yy, xx = gy[m].astype(int), gx[m].astype(int)
        pos[yy, xx] = L @ Pn[tri]; nrm[yy, xx] = L @ N[tri]; cov[yy, xx] = True
    # dilate coverage so seams get values too
    for _ in range(4):
        for ax in (0, 1):
            for sh in (1, -1):
                sp = np.roll(pos, sh, ax); sc = np.roll(cov, sh, ax); fill = sc & ~cov
                pos[fill] = sp[fill]; nrm[fill] = np.roll(nrm, sh, ax)[fill]; cov |= fill
    C = col.reshape(-1, 3).copy(); X = pos.reshape(-1, 3); NN = nrm.reshape(-1, 3); y = X[:, 1]
    hh, ss, vv = rgb2hsv(C)
    skin = ((hh < 0.11) | (hh > 0.96)) & (ss > 0.18) & (ss < 0.75) & (vv > 0.3)
    skin = np.asarray(Image.fromarray((skin.reshape(RES, RES) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.5)), np.float32).reshape(-1) / 255
    lum = C @ np.array([0.3, 0.59, 0.11], np.float32)
    n1 = fbm(X, 9.0); n2 = fbm(X, 34.0, 3); n3 = fbm(X + 5, 4.0, 3)
    # skin: grey-green with bruises and veins
    rot = np.stack([0.56 + 0.08 * n1, 0.58 + 0.07 * n1, 0.50 + 0.05 * n1], 1) * (0.6 + 0.7 * lum[:, None])
    veins = np.clip(1 - np.abs(n2 - 0.5) * 30, 0, 1) ** 2
    rot = rot * (1 - 0.18 * veins[:, None]) + np.array([0.25, 0.12, 0.25]) * 0.18 * veins[:, None]
    bruise = np.clip((n3 - 0.58) * 6, 0, 1)
    rot = rot * (1 - 0.5 * bruise[:, None]) + np.array([0.28, 0.2, 0.32]) * 0.5 * bruise[:, None]
    # cloth: desaturate, darken, dirt from the ground up
    g = lum[:, None]
    cloth = C * 0.45 + g * 0.35
    dirt = np.clip((0.35 - y) * 2.2, 0, 1) * (0.5 + 0.5 * n1) + 0.25 * np.clip((n3 - 0.45) * 3, 0, 1)
    cloth = cloth * (1 - 0.45 * dirt[:, None]) + np.array([0.22, 0.18, 0.12]) * 0.45 * dirt[:, None]
    out = cloth * (1 - skin[:, None]) + rot * skin[:, None]
    # torn holes in the cloth: dark flesh holes with red rims
    tear = fbm(X * np.array([1, 0.6, 1]) + 11, 7.0, 3)
    hole = np.clip((tear - 0.66) * 14, 0, 1) * (1 - skin)
    rim = np.clip(1 - np.abs(tear - 0.645) * 60, 0, 1) * (1 - skin)
    out = out * (1 - hole[:, None]) + np.array([0.25, 0.04, 0.04]) * hole[:, None] * (0.6 + 0.4 * n2[:, None])
    out = out * (1 - 0.7 * rim[:, None]) + np.array([0.12, 0.1, 0.08]) * 0.7 * rim[:, None]
    # blood: mouth/chin, chest, hands + drips (stretched noise along y)
    front = np.clip(NN[:, 0] * 1.2, 0, 1)                       # +X is the face side of these characters
    face = np.exp(-((y - 0.86) / 0.045) ** 2) * front
    chest = np.exp(-((y - 0.68) / 0.09) ** 2) * (0.4 + 0.6 * front)
    drip = fbm(X * np.array([7, 0.9, 7]) + 3, 6.0, 3)
    blood_amt = np.clip(face * 1.6 + chest * 0.9, 0, 1) * np.clip((fbm(X + 7, 12.0, 3) - 0.42) * 5, 0, 1)
    blood_amt = np.maximum(blood_amt, np.clip((drip - 0.62) * 9, 0, 1) * np.clip((0.86 - y) * 3, 0, 1) * (face + chest > 0.05) * 0.9)
    spl = np.clip((fbm(X + 21, 26.0, 2) - 0.7) * 10, 0, 1) * (y > 0.2)
    blood_amt = np.clip(blood_amt + spl * 0.8, 0, 1)
    wet = np.array([0.42, 0.02, 0.02]); dry = np.array([0.22, 0.03, 0.03])
    bcol = wet * (1 - n1[:, None]) + dry * n1[:, None]
    out = out * (1 - blood_amt[:, None]) + bcol * blood_amt[:, None]
    # dark eye sockets/mouth already dark in the source: deepen them on the face
    darkface = np.clip((0.35 - lum) * 4, 0, 1) * np.exp(-((y - 0.89) / 0.05) ** 2) * front
    out = out * (1 - 0.6 * darkface[:, None])
    img = Image.fromarray((np.clip(out, 0, 1).reshape(RES, RES, 3) * 255).astype(np.uint8))
    bio = io.BytesIO(); img.save(bio, 'JPEG', quality=88); img.save(f'{DST}/{name}_tex.jpg', quality=80)
    j['images'][ii]['mimeType'] = 'image/jpeg'
    write_glb(f'{DST}/{name}.glb', j, b, bio.getvalue(), ii)
    print('zombie', name, os.path.getsize(f'{DST}/{name}.glb'))

for n in NAMES: zombify(n)
