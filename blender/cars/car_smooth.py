# Hide the lumpy AI-scan "dents" of the car bodies: normals are recomputed from a Taubin-smoothed copy of the Body mesh
# (welded by position, extra smoothing on glass), angle-aware. Positions are kept, so no cracks; only NORMAL is rewritten.
# Usage: python car_smooth.py <src_dir> <dst_dir> [ids]
import sys, os, io
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from glbtex import read_glb, acc, image_bytes, write_glb, CT, NC

def put(j, b, i, arr):
    a = j['accessors'][i]; bv = j['bufferViews'][a['bufferView']]
    off = bv.get('byteOffset', 0) + a.get('byteOffset', 0); stride = bv.get('byteStride', 0) or arr.shape[1] * 4
    assert a['componentType'] == 5126
    for k in range(arr.shape[1]):
        v = np.frombuffer(b, np.uint8)  # noqa
    data = arr.astype(np.float32)
    if stride == data.shape[1] * 4:
        b[off:off + data.nbytes] = data.tobytes()
    else:
        for r in range(len(data)): b[off + r * stride:off + r * stride + data.shape[1] * 4] = data[r].tobytes()
    if 'min' in a: a['min'] = data.min(0).tolist(); a['max'] = data.max(0).tolist()

def smooth_prim(j, b, prim, tex, iters=24, lam=.5, mu=-.53):
    at = prim['attributes']; P = acc(j, b, at['POSITION']).astype(np.float64); n = len(P)
    I = acc(j, b, prim['indices']).reshape(-1, 3).astype(np.int64)
    UV = acc(j, b, at['TEXCOORD_0']) if 'TEXCOORD_0' in at else None
    span = np.ptp(P, 0).max()
    key = np.round(P / (span * 3e-4)).astype(np.int64)
    _, W, inv_cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True); W = W.ravel(); m = W.max() + 1
    Q = np.zeros((m, 3)); np.add.at(Q, W, P); Q /= np.bincount(W, minlength=m)[:, None]
    E = np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]]); E = W[E]; E = E[E[:, 0] != E[:, 1]]
    E = np.unique(np.sort(E, 1), axis=0); deg = np.bincount(E.ravel(), minlength=m).astype(np.float64)
    # boundary verts (open edges) stay put -> silhouette edges/wheel arches keep their shape
    FE = np.sort(W[np.concatenate([I[:, [0, 1]], I[:, [1, 2]], I[:, [2, 0]]])], 1); FE = FE[FE[:, 0] != FE[:, 1]]
    ue, ec = np.unique(FE, axis=0, return_counts=True); bnd = np.zeros(m, bool); bnd[ue[ec == 1].ravel()] = True
    f = np.ones(m)
    if tex is not None and UV is not None:
        T = np.asarray(tex.convert('RGB'), np.float32) / 255; H, Wd = T.shape[:2]
        px = np.clip((UV[:, 0] % 1) * Wd, 0, Wd - 1).astype(int); py = np.clip((UV[:, 1] % 1) * H, 0, H - 1).astype(int)
        c = T[py, px]; lum = c.mean(1); sat = c.max(1) - c.min(1); g = ((lum < .3) & (sat < .12)).astype(np.float64)
        gw = np.zeros(m); np.add.at(gw, W, g); gw /= np.bincount(W, minlength=m); f = 1 + 1.2 * gw
    f[bnd] = 0
    for it in range(iters):
        for k in (lam, mu):
            S = np.zeros((m, 3)); np.add.at(S, E[:, 0], Q[E[:, 1]]); np.add.at(S, E[:, 1], Q[E[:, 0]])
            L = S / np.maximum(deg, 1)[:, None] - Q; Q = Q + np.clip(k * f, -1, 1)[:, None] * L
    Pn = Q[W]
    # normals: area-weighted face normals, averaged per welded vertex only over faces within 50 deg of the corner's face
    a, bb_, c = Pn[I[:, 0]], Pn[I[:, 1]], Pn[I[:, 2]]; FN = np.cross(bb_ - a, c - a)
    FNu = FN / np.maximum(np.linalg.norm(FN, axis=1, keepdims=True), 1e-12)
    own = np.zeros((n, 3)); [np.add.at(own, I[:, k], FN) for k in range(3)]
    own /= np.maximum(np.linalg.norm(own, axis=1, keepdims=True), 1e-12)
    wf = np.repeat(np.arange(len(I)), 3); wv = W[I.ravel()]                     # (welded vertex, face) incidences
    order = np.argsort(wv, kind='stable'); wv, wf = wv[order], wf[order]; starts = np.searchsorted(wv, np.arange(m + 1))
    N = np.zeros((n, 3))
    for v in range(n):
        w = W[v]; fs = wf[starts[w]:starts[w + 1]]; ok = FNu[fs] @ own[v] > .64
        s = FN[fs[ok]].sum(0) if ok.any() else own[v]; N[v] = s / max(np.linalg.norm(s), 1e-12)
    # positions stay as scanned (silhouette, no cracks); only the SHADING comes from the smoothed surface
    if 'NORMAL' in at: put(j, b, at['NORMAL'], N)
    return np.abs(Pn - P).max() / span

def run(src, dst):
    j, b = read_glb(src)
    tex = None
    try:
        mt = j['materials'][0]; ti = mt['pbrMetallicRoughness']['baseColorTexture']['index']
        tex = Image.open(io.BytesIO(image_bytes(j, b, j['textures'][ti]['source'])))
    except Exception: pass
    out = []
    for nd in j['nodes']:
        if nd.get('name') != 'Body' or 'mesh' not in nd: continue
        for prim in j['meshes'][nd['mesh']]['primitives']:
            out.append(smooth_prim(j, b, prim, tex))
    write_glb(dst, j, b, {})
    return out

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
    ids = sys.argv[3:] or sorted(f[:-4] for f in os.listdir(src) if f.endswith('.glb'))
    for cid in ids:
        r = run(os.path.join(src, cid + '.glb'), os.path.join(dst, cid + '.glb'))
        print('smooth', cid, ['%.4f' % x for x in r])
