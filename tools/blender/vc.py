"""Shared helpers for vertex-coloured game models (headless Blender). Used by xmas.py and yards.py."""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, noise
PI = math.pi
def reset():
    """start a new model: fresh meshes for 'M' (lit), 'L' (lamps), 'G' (glass)"""
    for k in 'MLG': BM[k] = bmesh.new(); CL[k] = BM[k].loops.layers.float_color.new('Col')
BM, CL = {}, {}
def lin(h): return tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
def put(fn, mat, col, k='M', smooth=True, bev=0):
    """build into a temp bmesh, transform, colour, append"""
    b = bmesh.new(); fn(b)
    if bev: bmesh.ops.bevel(b, geom=list(b.edges), offset=bev, segments=2, affect='EDGES', profile=.6)
    bmesh.ops.transform(b, matrix=mat, verts=b.verts); me = bpy.data.meshes.new('t'); b.to_mesh(me); b.free(); T = BM[k]; n0 = len(T.faces); T.from_mesh(me); T.faces.ensure_lookup_table(); c = lin(col) if isinstance(col, str) else col
    for f in T.faces[n0:]:
        f.smooth = smooth
        for l in f.loops: l[CL[k]] = (*(c(l.vert.co) if callable(c) else c), 1)
    bpy.data.meshes.remove(me)
def TM(x=0, y=0, z=0, sx=1, sy=1, sz=1, rx=0, ry=0, rz=0): return Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X') @ Matrix.Diagonal((sx, sy, sz, 1))
def box(col, x, y, z, sx, sy, sz, bev=0, k='M', **r): put(lambda b: bmesh.ops.create_cube(b, size=1), TM(x, y, z, 1, 1, 1, **r) @ Matrix.Identity(4) if 0 else TM(x, y, z, sx, sy, sz, **r), col, k, False) if not bev else rbox(col, x, y, z, sx, sy, sz, bev, k, **r)
def rbox(col, x, y, z, sx, sy, sz, bev, k='M', **r):
    def f(b): bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=(sx, sy, sz), verts=b.verts)
    put(f, TM(x, y, z, **r), col, k, True, bev)
def ball(col, x, y, z, r, k='M', s=(1, 1, 1), u=12, v=8, **q): put(lambda b: bmesh.ops.create_uvsphere(b, u_segments=u, v_segments=v, radius=r), TM(x, y, z, *s, **q), col, k)
def ico(col, x, y, z, r, k='L', n=1): put(lambda b: bmesh.ops.create_icosphere(b, subdivisions=n, radius=r), TM(x, y, z), col, k)
def cone(col, x, y, z, r1, r2, h, k='M', seg=14, **q): put(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=h), TM(x, y, z, **q), col, k)
def tube(col, pts, r, seg=7, k='M'):
    """round bar through points; r = number or list"""
    P = [Vector(p) for p in pts]; Rr = r if isinstance(r, (list, tuple)) else [r] * len(P)
    def f(b):
        prev = None; rows = []
        for i, p in enumerate(P):
            d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = d.orthogonal().normalized() if prev is None else (prev - d * prev.dot(d)).normalized(); prev = a; c = d.cross(a)
            rows.append([b.verts.new(p + (a * math.cos(t / seg * math.tau) + c * math.sin(t / seg * math.tau)) * Rr[i]) for t in range(seg)])
        for A, B in zip(rows, rows[1:]):
            for t in range(seg): b.faces.new((A[t], A[(t + 1) % seg], B[(t + 1) % seg], B[t]))
        b.faces.new(rows[0][::-1]); b.faces.new(rows[-1])
    put(f, Matrix.Identity(4), col, k)
def lathe(col, prof, seg=20, mat=None, bump=0, k='M', cap=True):
    def f(b):
        rows = [[b.verts.new((max(r, .001) * math.cos(t / seg * math.tau) * (1 + bump * math.sin(t * 2.4 + z)), max(r, .001) * math.sin(t / seg * math.tau) * (1 + bump * math.sin(t * 1.7 + z * 2)), z)) for t in range(seg)] for r, z in prof]
        for A, B in zip(rows, rows[1:]):
            for t in range(seg): b.faces.new((A[t], A[(t + 1) % seg], B[(t + 1) % seg], B[t]))
        if cap: b.faces.new(rows[0][::-1]); b.faces.new(rows[-1])
    put(f, mat or Matrix.Identity(4), col, k)
WHT, RED, GOLD, SKIN = '#f4f5f2', '#c4161c', '#e8b030', '#e9b08c'

reset()
