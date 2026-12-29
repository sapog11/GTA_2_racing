# Buses: like big_paint/pickup_paint, but the camera is searched only around the front right corner, the unseen side is the exact mirror of the seen one,
# and the rear gets plain stripes with tail lamps instead of a copied windscreen.  python bus_paint.py <dir> <n>
import sys, os, numpy as np, trimesh
D, n = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__))
m = trimesh.load(f'{D}/{n}.glb', force='mesh', process=True); m.merge_vertices(); c = trimesh.graph.connected_component_labels(m.edges_unique, node_count=len(m.vertices)); b = np.bincount(c)
k = (b[c] > .01 * len(c)) | False; L = m.vertices[c == b.argmax()]; k &= (m.vertices[:, 1] > L[:, 1].min() - .02); m.update_faces(k[m.faces].all(1)); m.remove_unreferenced_vertices(); m.export(f'{D}/{n}c.glb'); print(n, 'kept %.3f' % k.mean())
from PIL import Image; Image.open(f'{D}/{n}.png').save(f'{D}/{n}c.png')
for s in ('pickup_paint.py', 'big_paint.py'):
    t = open(f'{H}/{s}', encoding='utf8').read()
    for a, b_ in (('range(0, 360, 6) for e in (0, 8, 16, 24, 32, 40)', 'range(290, 345, 4) for e in (0, 5, 10, 15, 20)'), ('for p in (0, .2))', 'for p in (0, .15, .3))'), ('for M in ([-1, 1, 1], [1, 1, -1], [-1, 1, -1])', 'for M in ([-1, 1, 1],)')): assert a in t, a; t = t.replace(a, b_)
    sys.argv = [s, D, n + 'c']; exec(compile(t, s, 'exec'), {'__name__': 'x'})
for s in ('_col', '_fine'):
    q = trimesh.load(f'{D}/{n}c{s}.ply', process=False); V = np.array(q.vertices); C = np.array(q.visual.vertex_colors)[:, :3].astype(float); N = np.array(q.vertex_normals)
    side = (np.abs(N[:, 0]) > .8) & (np.abs(V[:, 2]) < .75); y0, y1 = V[:, 1].min(), V[:, 1].max(); bi = ((V[:, 1] - y0) / (y1 - y0) * 59).astype(int); lum = C.mean(1); P = np.zeros((60, 3))
    for i in range(60): w = side & (bi == i); P[i] = np.median(C[w], 0) if w.sum() > 4 else P[max(i - 1, 0)]
    rear = (N[:, 2] < -.45) & (V[:, 2] < V[:, 2].min() + .16); C[rear] = P[bi[rear]]; h = (V[:, 1] - y0) / (y1 - y0); lamp = rear & (np.abs(V[:, 0]) > np.abs(V[side, 0]).max() * .8) & (h > .3) & (h < .46); C[lamp] = (190, 22, 18)
    q.visual.vertex_colors = np.hstack([C.clip(0, 255), np.full((len(C), 1), 255)]).astype('uint8'); q.export(f'{D}/{n}{s}.ply')
