# GLB texture tools: read/write GLB with replaced images, rasterise surface position/normal into texture space
# (so effects can be painted in 3-D and stay continuous across chaotic Tripo UV islands).
import io, json, struct
import numpy as np

CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
NC = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


def read_glb(p):
    d = open(p, 'rb').read()
    n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); o = 20 + n
    bl = struct.unpack('<I', d[o:o + 4])[0]
    return j, bytearray(d[o + 8:o + 8 + bl])


def acc(j, b, i):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0); nc = NC[a['type']]; dt = np.dtype(CT[a['componentType']])
    stride = bv.get('byteStride', 0) or nc * dt.itemsize
    raw = np.frombuffer(bytes(b[off:off + stride * (a['count'] - 1) + nc * dt.itemsize]), np.uint8)
    out = np.lib.stride_tricks.as_strided(raw, (a['count'], nc * dt.itemsize), (stride, 1)).copy().view(dt).reshape(a['count'], nc)
    if a.get('normalized'):
        out = out.astype(np.float32) / np.iinfo(dt).max
    return out


def image_bytes(j, b, idx):
    bv = j['bufferViews'][j['images'][idx]['bufferView']]
    return bytes(b[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']])


def write_glb(p, j, b, new_images):
    """new_images: {image_index: jpeg/png bytes}; every bufferView is re-laid out in order."""
    views = j['bufferViews']; repl = {j['images'][k]['bufferView']: v for k, v in new_images.items()}; nb = bytearray()
    for k, bv in enumerate(views):
        data = repl[k] if k in repl else bytes(b[bv.get('byteOffset', 0):bv.get('byteOffset', 0) + bv['byteLength']])
        while len(nb) % 4: nb.append(0)
        bv['byteOffset'] = len(nb); bv['byteLength'] = len(data); nb.extend(data)
    while len(nb) % 4: nb.append(0)
    j['buffers'][0]['byteLength'] = len(nb)
    js = json.dumps(j, separators=(',', ':')).encode()
    while len(js) % 4: js += b' '
    out = (struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(nb)) + struct.pack('<II', len(js), 0x4E4F534A) + js
           + struct.pack('<II', len(nb), 0x004E4942) + nb)
    open(p, 'wb').write(out)


def node_world(j):
    """world matrix per node index (column-major glTF -> numpy 4x4)."""
    import math
    W = {}
    def local(n):
        if 'matrix' in n: return np.array(n['matrix'], np.float64).reshape(4, 4).T
        t = n.get('translation', [0, 0, 0]); r = n.get('rotation', [0, 0, 0, 1]); s = n.get('scale', [1, 1, 1])
        x, y, z, w = r
        R = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        M = np.eye(4); M[:3, :3] = R * np.array(s); M[:3, 3] = t; return M
    def walk(i, P):
        M = P @ local(j['nodes'][i]); W[i] = M
        for c in j['nodes'][i].get('children', []): walk(c, M)
    for root in j['scenes'][j.get('scene', 0)]['nodes']: walk(root, np.eye(4))
    return W


def rasterise(tris_uv, tris_p, tris_n, res, dilate=4):
    """tris_uv (T,3,2) in 0..1 (glTF v down), tris_p/tris_n (T,3,3) -> pos, nrm (res,res,3), coverage (res,res)."""
    pos = np.zeros((res, res, 3), np.float32); nrm = np.zeros((res, res, 3), np.float32); cov = np.zeros((res, res), bool)
    U = tris_uv * res
    for t in range(len(U)):
        a, b_, c = U[t]
        x0, x1 = max(int(min(a[0], b_[0], c[0])) - 1, 0), min(int(max(a[0], b_[0], c[0])) + 2, res)
        y0, y1 = max(int(min(a[1], b_[1], c[1])) - 1, 0), min(int(max(a[1], b_[1], c[1])) + 2, res)
        if x1 <= x0 or y1 <= y0: continue
        den = (b_[1] - c[1]) * (a[0] - c[0]) + (c[0] - b_[0]) * (a[1] - c[1])
        if abs(den) < 1e-12: continue
        gx, gy = np.meshgrid(np.arange(x0, x1) + .5, np.arange(y0, y1) + .5)
        l1 = ((b_[1] - c[1]) * (gx - c[0]) + (c[0] - b_[0]) * (gy - c[1])) / den
        l2 = ((c[1] - a[1]) * (gx - c[0]) + (a[0] - c[0]) * (gy - c[1])) / den; l3 = 1 - l1 - l2
        m = (l1 > -0.03) & (l2 > -0.03) & (l3 > -0.03)
        if not m.any(): continue
        L = np.stack([l1[m], l2[m], l3[m]], 1); yy, xx = gy[m].astype(int), gx[m].astype(int)
        pos[yy, xx] = L @ tris_p[t]; nrm[yy, xx] = L @ tris_n[t]; cov[yy, xx] = True
    for _ in range(dilate):
        for ax in (0, 1):
            for sh in (1, -1):
                sc = np.roll(cov, sh, ax); fill = sc & ~cov
                pos[fill] = np.roll(pos, sh, ax)[fill]; nrm[fill] = np.roll(nrm, sh, ax)[fill]; cov |= fill
    n = np.linalg.norm(nrm, axis=2, keepdims=True); nrm = nrm / np.maximum(n, 1e-6)
    return pos, nrm, cov
