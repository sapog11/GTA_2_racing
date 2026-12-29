# Tripo shape with projected colours (<n>_col.ply) -> light GLB with colours in the vertices, no textures.
# python vc.py in_col.ply out.glb tris brightness car|house [wheels "x,y,r;x,y,r;zmin"]     (car: front +X, length 1; house: height 1)
import sys, numpy as np, trimesh, pymeshlab
from scipy.spatial import cKDTree
src, out, tr, br, kind = sys.argv[1:6]; W = sys.argv[6] if len(sys.argv) > 6 else ''; m = trimesh.load(src, process=False); V = np.array(m.vertices); C = np.array(m.visual.vertex_colors)[:, :3] / 255.
s = pymeshlab.MeshSet(); s.add_mesh(pymeshlab.Mesh(vertex_matrix=V, face_matrix=np.array(m.faces))); s.meshing_merge_close_vertices(); s.meshing_decimation_quadric_edge_collapse(targetfacenum=int(tr), preservenormal=True, planarquadric=True, planarweight=.0005); q = s.current_mesh(); P, F = q.vertex_matrix(), q.face_matrix()
d, j = cKDTree(V).query(P, k=3); w = 1 / (d + 1e-4); c = (C[j] * w[..., None]).sum(1) / w.sum(1)[:, None]
g = c.mean(1, keepdims=True); c = np.clip(g + (c - g) * float(__import__("os").environ.get("SAT", "1")), 0, 1); lin = np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4) * float(br); c8 = np.hstack([lin.clip(0, 1) * 255, np.full((len(c), 1), 255)]).round().astype('uint8')
if kind == 'car': P = np.stack([P[:, 2], P[:, 1], -P[:, 0]], 1)
lo, hi = P.min(0), P.max(0); P = P - [(lo[0] + hi[0]) / 2, lo[1], (lo[2] + hi[2]) / 2]; P /= (hi[0] - lo[0]) if kind == 'car' else (hi[1] - lo[1])
N = trimesh.Trimesh(P, F, process=False).vertex_normals; sc = trimesh.Scene(); left = np.ones(len(F), bool); cen = P[F].mean(1)
def add(sel, name, o=(0, 0, 0)):
    u, i = np.unique(F[sel], return_inverse=True); t = trimesh.Trimesh(P[u] - o, i.reshape(-1, 3), vertex_normals=N[u], vertex_colors=c8[u], process=False); sc.add_geometry(t, node_name=name, geom_name=name, transform=trimesh.transformations.translation_matrix(o)); return len(i.reshape(-1, 3))
info = []
if W:
    *L, zm = W.split(';')
    for k, l in enumerate(L):
        cx, cy, r = map(float, l.split(','))
        for sd in (1, -1):
            sel = left & (np.hypot(cen[:, 0] - cx, cen[:, 1] - cy) < r) & (cen[:, 2] * sd > float(zm)); left &= ~sel; z = P[F[sel]][..., 2]; n = f"Wheel_{'FR'[k > 0]}{'RL'[sd < 0]}{k or ''}"; info.append((n, add(sel, n, (cx, cy, (z.min() + z.max()) / 2))))
info.append(('Body', add(left, 'Body'))); b = sc.export(file_type='glb', include_normals=True); open(out, 'wb').write(b); print(out.split('/')[-1], ((hi - lo) / (hi - lo).max()).round(2), info, len(b) // 1024, 'KB')
