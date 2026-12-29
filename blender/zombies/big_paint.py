# Colour a Tripo shape from the picture it was made of: find the camera by the outline, project, fill the hidden side from its mirror twin.
# big_paint.py: same, but the mesh is split finely first, so windows and stones stay sharp.  python big_paint.py <dir> <n> ..  ->  <n>_fine.ply
import sys, numpy as np, trimesh
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree
D = sys.argv[1]
def cam(az, el, V, per):
    a, e = np.radians(az), np.radians(el); f = np.array([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)]); r = np.array([np.cos(a), 0, -np.sin(a)]); u = np.cross(f, r); z = V @ f; k = 1 / (1 - z * per); return np.stack([V @ r * k, V @ u * k], 1), z, f
def fit(p, mbox): lo, hi = p.min(0), p.max(0); s = max(mbox[2] - mbox[0], mbox[3] - mbox[1]) / max(hi - lo); c = (lo + hi) / 2; return np.stack([(p[:, 0] - c[0]) * s + (mbox[0] + mbox[2]) / 2, -(p[:, 1] - c[1]) * s + (mbox[1] + mbox[3]) / 2], 1)
for n in sys.argv[2:]:
    m = trimesh.load(f'{D}/{n}.glb', force='mesh'); V = np.array(m.vertices); V -= (V.min(0) + V.max(0)) / 2; V /= abs(V).max(); Nn = np.array(m.vertex_normals); im = np.array(Image.open(f'{D}/{n}.png')).astype(float); A = im[..., 3] > 128; S = 112; q = 1024 / S
    small = nd.zoom(A.astype(float), 1 / q, order=1) > .5; ys, xs = np.nonzero(A); mb = np.array([xs.min(), ys.min(), xs.max(), ys.max()], float); mbs = mb / q; P = V[np.random.default_rng(0).choice(len(V), min(len(V), 14000), False)]; lum = nd.zoom(nd.gaussian_filter(im[..., :3].mean(2), 4), 1 / q, order=1); eb = np.hypot(nd.sobel(lum, 0), nd.sobel(lum, 1)) * small; eb /= eb.max()
    def score(az, el, per):
        p, z, f = cam(az, el, P, per); p = fit(p, mbs); i = np.round(p).astype(int); ok = ((i >= 0) & (i < S)).all(1); g = np.zeros((S, S), bool); g[i[ok, 1], i[ok, 0]] = 1; g = nd.binary_closing(g, iterations=2) ; return (g & small).sum() / (g | small).sum()
    L = sorted(((score(a, e, p), a, e, p) for a in range(0, 360, 6) for e in (0, 8, 16, 24, 32, 40) for p in (0, .2)), reverse=True)[:6]; best = L[0]
    for st in (3, 1.5, .7):
        for b in list(L): L += [(score(b[1] + i * st, b[2] + j * st, p), b[1] + i * st, b[2] + j * st, p) for i in (-1, 0, 1) for j in (-1, 0, 1) for p in {b[3], max(0, b[3] - .07), b[3] + .07}]
        L = sorted(set(L), reverse=True)[:5]
    best = L[0]; print(n, 'fit', [round(float(x), 2) for x in best], 'others', [(round(float(l[0]), 3), round(float(l[1]))) for l in L[1:3]], flush=True)
    lo0 = cam(best[1], best[2], V, best[3])[0]; V1, F1 = trimesh.remesh.subdivide_to_size(V, m.faces, .016, max_iter=12); t1 = trimesh.Trimesh(V1, F1, process=False); t1.merge_vertices(); V, FF = np.array(t1.vertices), t1.faces; Nn = np.array(t1.vertex_normals); print(n, 'fine', len(V), flush=True)
    p, z, f = cam(best[1], best[2], V, best[3]); p = fit(p, mb); R = 256; i = np.clip((p / 1024 * R).astype(int), 0, R - 1); zb = np.full((R, R), -9.); np.maximum.at(zb, (i[:, 1], i[:, 0]), z); zb = nd.maximum_filter(zb, 3); face = Nn @ f
    x, y = np.clip(p, 0, 1023).T; inside = nd.map_coordinates(nd.binary_erosion(A, iterations=4).astype(float), [y, x], order=1) > .5; vis = (z > zb[i[:, 1], i[:, 0]] - .07) & (face > .22) & inside
    C = np.stack([nd.map_coordinates(im[..., k], [y, x], order=1) for k in range(3)], 1); src, col, nor = [V[vis]], [C[vis]], [Nn[vis]]
    for M in ([-1, 1, 1], [1, 1, -1], [-1, 1, -1]): src.append(V[vis] * M); col.append(C[vis]); nor.append(Nn[vis] * M)
    w = .55; T = cKDTree(np.hstack([np.vstack(src), np.vstack(nor) * w])); d, j = T.query(np.hstack([V, Nn * w]), k=3, workers=4); cc = np.vstack(col)[j]; ww = (1 / (d + .002) ** 2)[..., None]; H = (cc * ww).sum(1) / ww.sum(1); H[vis] = C[vis]
    trimesh.Trimesh(V, FF, vertex_colors=np.hstack([H.clip(0, 255), np.full((len(H), 1), 255)]).astype('uint8'), process=False).export(f'{D}/{n}_fine.ply'); print(n, 'seen %.2f' % vis.mean(), flush=True)
