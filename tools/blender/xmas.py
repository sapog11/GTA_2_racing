"""Christmas models for the game (headless Blender): xmas.py <kind> <out.glb> [preview.png]
kinds: tree (street Christmas tree), bag, gold, santa (sleigh + Santa + 4 reindeer, faces +X), bus, trolley (face +X).
One vertex-coloured mesh per material: 'M' = lit, 'L' = glowing lamps, 'G' = glass. Colours are vertex colours, so the game needs one or two draw calls."""
import bpy, bmesh, sys, math, random
from mathutils import Vector, Matrix, noise
KIND, OUT = sys.argv[1:3]; PRE = sys.argv[3] if len(sys.argv) > 3 else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; rnd = random.Random(7); PI = math.pi
BM = {k: bmesh.new() for k in 'MLG'}; CL = {k: b.loops.layers.float_color.new('Col') for k, b in BM.items()}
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
def lathe(col, prof, seg=20, mat=None, bump=0, k='M'):
    def f(b):
        rows = [[b.verts.new((max(r, .001) * math.cos(t / seg * math.tau) * (1 + bump * math.sin(t * 2.4 + z)), max(r, .001) * math.sin(t / seg * math.tau) * (1 + bump * math.sin(t * 1.7 + z * 2)), z)) for t in range(seg)] for r, z in prof]
        for A, B in zip(rows, rows[1:]):
            for t in range(seg): b.faces.new((A[t], A[(t + 1) % seg], B[(t + 1) % seg], B[t]))
        b.faces.new(rows[0][::-1]); b.faces.new(rows[-1])
    put(f, mat or Matrix.Identity(4), col, k)
WHT, RED, GOLD, SKIN = '#f4f5f2', '#c4161c', '#e8b030', '#e9b08c'

def tree():
    cone('#5b3a22', 0, 0, 4, 3.4, 2.6, 9, seg=8); lathe('#7a1216', [(7.5, 0), (8, 1), (6.6, 6), (7.2, 6.6), (0, 6.4)], 14)
    # drooping needle boughs in tiers, snow on the top side
    N = 11
    for t in range(N):
        f = t / (N - 1); z = 10 + 46 * f; R = 20 * (1 - f) ** .82 + 2.2; m = max(7, int(17 - 9 * f))
        for i in range(m):
            a = (i + (t % 2) * .5 + rnd.uniform(-.15, .15)) / m * math.tau; r = R * rnd.uniform(.88, 1.1); w = r * .27 + 1.3; dz = -r * .42
            def fn(b, r=r, w=w, dz=dz):
                S = [(0, .25), (.35, 1), (.72, .82), (1, .08)]; L = []
                for s, ww in S: L.append([b.verts.new((s * r, -w * ww, dz * s * s - 1.7 * ww)), b.verts.new((s * r, 0, dz * s * s + .9)), b.verts.new((s * r, w * ww, dz * s * s - 1.7 * ww))])
                for A, B in zip(L, L[1:]):
                    for j in (0, 1): b.faces.new((A[j], B[j], B[j + 1], A[j + 1]))
            c0, c1, sn = Vector(lin('#0e3a22')), Vector(lin('#2a7a3c')), Vector(lin('#eef5fb')); zz = z
            def col(co, r=r, z=zz): q = min(1, math.hypot(co.x, co.y) / (r + .01)); c = c0.lerp(c1, q ** 1.5); s = max(0, min(1, (noise.noise(co * .34) - .06 + q * .16) * 2.6)); return tuple(c.lerp(sn, s * .6))
            put(fn, TM(0, 0, z, rz=a), col, smooth=False)
    cone('#2f8a45', 0, 0, 58, 3.6, .3, 13, seg=9)
    LC = ['#ff3b30', '#ffd23a', '#4aa8ff', '#52ff8a', '#ff6bd6', '#fff2c0']
    for i in range(64):  # spiral of bulbs
        f = i / 63; z = 11 + 45 * f; R = 20.5 * (1 - f) ** .82 + 2.4; a = f * math.tau * 5.2; ico(LC[i % 6], math.cos(a) * R * .9, math.sin(a) * R * .9, z - R * .2, .95, n=1)
    for i in range(22):
        f = (i / 22) ** 1.2; z = 13 + 38 * f; R = 20 * (1 - f) ** .82 + 1.6; a = i * 2.4; ball([RED, GOLD, '#d8dde4', '#1f56c4'][i % 4], math.cos(a) * R * .93, math.sin(a) * R * .93, z - R * .32, 1.75, u=7, v=5)
    def star(b):
        P = [(math.sin(i * PI / 5) * (6 if i % 2 == 0 else 2.6), math.cos(i * PI / 5) * (6 if i % 2 == 0 else 2.6)) for i in range(10)]; F = b.verts.new((0, 1.5, 0)); K = b.verts.new((0, -1.5, 0)); V = [b.verts.new((x, 0, z)) for x, z in P]
        for i in range(10): b.faces.new((F, V[i], V[(i + 1) % 10])); b.faces.new((K, V[(i + 1) % 10], V[i]))
    put(star, TM(0, 0, 67), '#ffd94a', 'L', False)
    for i, (c, r2) in enumerate([('#d02030', '#ffe08a'), ('#2458c8', '#ffffff'), ('#e8b030', '#c4161c'), ('#2a8f4c', '#ffe08a')]):  # presents
        a = i * 1.57 + .5; s = 6 + i % 3; x, y = math.cos(a) * 13, math.sin(a) * 13; rbox(c, x, y, s / 2, s, s, s, .35, rz=a); box(r2, x, y, s / 2, s * 1.03, s * .2, s * 1.03, rz=a); box(r2, x, y, s / 2, s * .2, s * 1.03, s * 1.03, rz=a); ball(r2, x, y, s + .5, 1.2, s=(1.6, .8, .8), u=8, v=5, rz=a)

def bag(gold=False):
    c0, c1 = (lin('#f0b62a'), lin('#8a5a08')) if gold else (lin('#d3202c'), lin('#6d0712'))
    def cc(co): f = max(0, min(1, .5 + noise.noise(co * .22) * .9 + (co.z - 9) * .03)); return tuple(Vector(c1).lerp(Vector(c0), f))
    lathe(cc, [(6.8, 0), (9.6, 1.2), (11, 5), (10.8, 9.5), (8.8, 14), (5.4, 17.4), (3.2, 19), (3, 20), (4.6, 22), (6, 24.2), (5.3, 24.8), (2.6, 22)], 22, bump=.055)
    tube('#ffe7a0' if not gold else '#c4161c', [(math.cos(t / 12 * math.tau) * 3.7, math.sin(t / 12 * math.tau) * 3.7, 19.4) for t in range(13)], .8, 6); 
    for s in (-1, 1): tube('#ffe7a0' if not gold else '#c4161c', [(3.6, 0, 19.4), (6, s * 1.6, 19), (7.4, s * 3, 16), (7.6, s * 3.4, 13.6)], [.6, .6, .6, .8], 6)
    # Kc in raised letters on both sides
    for sg in (1, -1):
        cu = bpy.data.curves.new('t', 'FONT'); cu.body = 'Kč'; cu.size = 9.5; cu.extrude = .5; cu.offset = .28; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.resolution_u = 2; o = bpy.data.objects.new('t', cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh().copy()
        put(lambda b: b.from_mesh(me), TM(0, -10.7 * sg, 7.6, rx=PI / 2, rz=0 if sg > 0 else PI), '#ffe27a' if not gold else '#8a0f16', 'L' if not gold else 'M', False); bpy.data.objects.remove(o)
    for i in range(9): a = i * .7; cone(GOLD, math.cos(a) * (12.5 + i % 3 * 2), math.sin(a) * (12.5 + i % 2 * 2.5), .7 + (i % 3) * .5, 2.3, 2.3, .8, seg=12, rx=(i % 3 - 1) * .3)

def deer(x, y, nose=False, ph=0):
    B, D, Lc = '#8a5a34', '#4a2e1a', '#d9b98c'; z = 13
    ball(B, x, y, z, 5, s=(1.75, .78, .92), u=14, v=9); ball(Lc, x + 7.6, y, z - .6, 3.2, s=(.9, .95, 1.15), u=10, v=7); ball(WHT, x - 8.6, y, z + 2, 1.5, u=8, v=5)
    tube(B, [(x + 6, y, z + 1), (x + 9.5, y, z + 6), (x + 11, y, z + 10)], [3.2, 2.3, 1.9], 9); ball(B, x + 13, y, z + 11.4, 2.5, s=(1.5, .9, .95), u=10, v=7); ball(Lc, x + 16, y, z + 10.6, 1.5, s=(1.1, .9, .85), u=8, v=6); ball('#ff2a1a' if nose else '#20140c', x + 17.5, y, z + 11, 1.15 if nose else .7, 'L' if nose else 'M', u=8, v=6)
    for s in (-1, 1):
        ball('#140c06', x + 14.4, y + s * 1.9, z + 12.5, .42, u=6, v=4); ball(B, x + 11, y + s * 2.8, z + 12.6, 1.2, s=(.5, 1.5, .7), u=7, v=5, rx=s * .5)
        tube(Lc, [(x + 11.8, y + s, z + 13), (x + 10.4, y + s * 3, z + 17), (x + 11, y + s * 4.6, z + 21), (x + 13, y + s * 5, z + 23.5)], [.6, .55, .45, .25], 5); tube(Lc, [(x + 10.4, y + s * 3, z + 17), (x + 13.6, y + s * 3.6, z + 19)], [.45, .2], 5); tube(Lc, [(x + 11, y + s * 4.6, z + 21), (x + 8.8, y + s * 5.4, z + 23.6)], [.4, .2], 5)
        for fx, sw in ((6, 1), (-6, -1)):  # gallop
            k = sw * (.9 if (s > 0) ^ (ph % 2 == 0) else .5); tube(B, [(x + fx, y + s * 2.4, z - 2), (x + fx + 3.4 * k, y + s * 2.4, z - 7), (x + fx + 5.4 * k + 1.5, y + s * 2.4, z - 11.5)], [1.7, 1.05, .8], 7); ball(D, x + fx + 5.4 * k + 1.8, y + s * 2.4, z - 12.2, 1.05, s=(1.2, .9, .8), u=7, v=5)
    tube(RED, [(x + 4.2, y + math.cos(t / 10 * math.tau) * 4.35, z + math.sin(t / 10 * math.tau) * 5) for t in range(11)], .6, 5); tube(RED, [(x + 8.6, y + math.cos(t / 10 * math.tau) * 2.9, z + 4.6 + math.sin(t / 10 * math.tau) * 2.6) for t in range(11)], .6, 5); ico('#ffd94a', x + 10.6, y, z + 2.4, .9, 'L')

def santa():
    # curved sleigh shell
    def shell(b):
        S = [(-25, 13, 25), (-22, 6, 21), (-14, 3, 17), (0, 2.6, 13), (12, 3.4, 13), (20, 7, 15), (25, 13, 19)]; W = [9.5, 11, 11.5, 11.5, 11, 9.5, 6.5]; R = []
        for (x, z0, z1), w in zip(S, W): R.append([b.verts.new(v) for v in ((x, -w, z1), (x, -w * .93, (z0 + z1) / 2), (x, -w * .6, z0), (x, w * .6, z0), (x, w * .93, (z0 + z1) / 2), (x, w, z1))])
        for A, B in zip(R, R[1:]):
            for i in range(5): b.faces.new((A[i], B[i], B[i + 1], A[i + 1])); 
        b.faces.new(R[0]); b.faces.new(R[-1][::-1]); g = bmesh.ops.solidify(b, geom=list(b.faces), thickness=.9)
    put(shell, TM(), lambda co: lin('#c9141d') if co.z > 5 else lin('#7d0a10'))
    for s in (-1, 1):
        e = [(-25, 25), (-22, 21), (-14, 17), (0, 13), (12, 13), (20, 15), (25, 19)]; W = [9.5, 11, 11.5, 11.5, 11, 9.5, 6.5]; tube(GOLD, [(x, s * w, z + .3) for (x, z), w in zip(e, W)], 1.05, 7)
        tube(GOLD, [(-27, s * 9, -5), (-10, s * 9, -5.6), (14, s * 9, -5.6), (25, s * 9, -4), (31, s * 9, 1), (31.5, s * 9, 6), (28.5, s * 9, 8), (26.6, s * 9, 6)], .95, 7)
        for x in (-16, 0, 13): tube(GOLD, [(x, s * 9, -5.4), (x + 1, s * 8.4, 3)], .75, 6)
        for i in range(9): ico(['#fff0b0', '#ff4a3a', '#ffd23a'][i % 3], -21 + i * 5, s * 11.6, 8.4 - 1.6 * math.sin(i / 8 * PI), .85, 'L')
        tube('#5a3018', [(25, s * 5, 12), (52, s * 9, 13), (98, s * 9, 14)], .35, 4)
    box('#5e1016', -4, 0, 9, 9, 19, 3); rbox('#7d1a20', -9, 0, 16, 3, 19, 14, 1)
    # sack with presents behind Santa
    lathe(lambda co: tuple(Vector(lin('#5c3a1c')).lerp(Vector(lin('#a8713c')), max(0, min(1, .5 + noise.noise(co * .25))))), [(6, 0), (9.6, 2), (10.4, 8), (8.6, 15), (6.6, 18.5), (7.4, 20), (5, 19)], 18, TM(-17, 0, 8), .05)
    for c, x, y, z, s, a in (('#2458c8', -18, -4, 29, 6, .4), ('#2a8f4c', -14.5, 4, 29, 5.5, 1), ('#e8b030', -21, 3.5, 28.5, 5, .1), ('#d02060', -17, 0, 33, 4.6, .7)): rbox(c, x, y, z, s, s, s, .3, rz=a, ry=.25); box(WHT, x, y, z, s * 1.03, s * .18, s * 1.03, rz=a, ry=.25)
    # Santa
    ball(RED, -1, 0, 17, 7.4, s=(1, 1.05, 1.02), u=16, v=11); tube('#17120e', [(-1 + math.cos(t / 14 * math.tau) * 7.5, math.sin(t / 14 * math.tau) * 7.8, 15.6) for t in range(15)], 1, 6); box(GOLD, 6.6, 0, 15.6, 1.2, 3.4, 2.8); tube(WHT, [(6.2, 0, 11), (6.9, 0, 17), (4.6, 0, 22.4)], 1, 6)
    ball(SKIN, .4, 0, 27.4, 4, u=14, v=10); ball('#e79a86', 4.2, 0, 27, .95, u=8, v=6)
    for s in (-1, 1): ball('#1a1210', 3.7, s * 1.45, 28.4, .5, u=6, v=5); ball('#f0a090', 3.3, s * 2.3, 26.8, .85, s=(.6, 1, .8), u=7, v=5); ball(WHT, 3.9, s * 1.3, 25.9, 1.35, s=(.8, 1.5, .7), u=8, v=6, rx=-s * .35); ball(WHT, 3.7, s * 1.5, 29.6, .7, s=(.6, 1.5, .55), u=7, v=5)
    def beard(co): return lin('#ffffff')
    for i in range(16): a = (i - 7.5) / 7.5 * 1.35; ball(beard, .6 + math.cos(a) * 3.5, math.sin(a) * 3.5, 24.8 - (i % 2) * 1.3, 1.75, u=8, v=6)
    for x, z, r in ((3.6, 23, 2.6), (3.9, 21, 2.2), (3.9, 19.4, 1.5)): ball(beard, x, 0, z, r, u=9, v=6)
    tube(WHT, [(.2 + math.cos(t / 12 * math.tau) * 3.9, math.sin(t / 12 * math.tau) * 4, 30.3) for t in range(13)], 1.25, 7); tube(RED, [(.2, 0, 30), (-.4, 0, 33.6), (-2.6, .8, 36), (-5.6, 1.6, 35), (-7.4, 2, 32)], [3.9, 3, 2, 1.3, .8], 12); ball(WHT, -7.8, 2, 31, 1.6, u=9, v=6)
    # right arm waves, left holds the reins
    tube(RED, [(-.6, 6.2, 21.4), (1, 10.4, 25), (1.6, 11.6, 30.5)], [2.7, 2.4, 2.1], 9); ball(WHT, 1.7, 11.7, 31.4, 2.4, s=(1, 1, .6), u=9, v=6); ball('#1c3a24', 1.9, 11.9, 34, 2.1, s=(.8, 1.1, 1.2), u=9, v=7); tube('#1c3a24', [(1.9, 10.4, 33.6), (2, 9, 35.4)], .7, 6)
    tube(RED, [(-.6, -6.2, 21.4), (4, -7.6, 18.4), (9, -6, 18.4)], [2.7, 2.4, 2], 9); ball(WHT, 9.4, -5.9, 18.4, 2.2, s=(.6, 1, 1), u=9, v=6); ball('#1c3a24', 11.4, -5.6, 18.5, 1.9, u=9, v=7)
    for s in (-1, 1): tube('#5a3018', [(12, -5.4, 18.4), (30, s * 3, 19), (54, s * 9, 24)], .28, 4)
    # jet pipes
    for y in (-6, 0, 6): put(lambda b: bmesh.ops.create_cone(b, cap_ends=False, segments=14, radius1=3.1, radius2=2.2, depth=9), TM(-29.5, y, 8.5, ry=PI / 2), '#8d949c'); cone('#ffb040', -31.6, y, 8.5, 2.3, 2.3, .4, 'L', ry=PI / 2)
    for i, (x, y) in enumerate(((50, -9), (50, 9), (86, -9), (86, 9))): deer(x, y, i > 1, i)

def bus(tr=False):
    L, W = (112, 27) if tr else (104, 27); hl, hw = L / 2, W / 2; BODY = '#f2f3f0'; C1 = '#c8102e' if tr else '#1d5fb4'; DK = '#17191c'; GL = '#0d141b'
    # body shell: rounded cross section swept with softened ends
    def shell(b):
        P = []; n = 7
        for cx, cz, a0 in ((hw - 1.2, 5.4, -90), (hw - 4.6, 33, 0), (-hw + 4.6, 33, 90), (-hw + 1.2, 5.4, 180)):
            r = 1.2 if cz < 10 else 4.6
            for i in range(n): a = math.radians(a0 + 90 * i / (n - 1)); P.append((cx + math.cos(a) * r, cz + math.sin(a) * r * (.72 if cz > 10 else 1)))
        xs = [(-hl, .90, 1.6), (-hl + .8, .965, .5), (-hl + 2.6, 1, 0), (-10, 1, 0), (14, 1, 0), (hl - 5, 1, 0), (hl - 1.8, .975, .35), (hl - .3, .93, 1.1), (hl + .4, .87, 2.2)]; R = []
        for x, s, d in xs: R.append([b.verts.new((x, y * s, 20 + (z - 20) * (1 - d * .035))) for y, z in P])
        for A, B in zip(R, R[1:]):
            for i in range(len(P)): j = (i + 1) % len(P); b.faces.new((A[i], B[i], B[j], A[j]))
        b.faces.new(R[0]); b.faces.new(R[-1][::-1]); bmesh.ops.recalc_face_normals(b, faces=b.faces)
    def paint(co):
        if co.z < 6: return lin('#2a2d31')
        if co.z < 13.2: return lin(C1)
        return lin(BODY)
    put(shell, TM(), BODY)
    for s in (-1, 1):
        y = s * (hw + .06); box(C1, 0, y, 9.6, L - 5.5, .5, 6.6); box('#ffffff', 0, y, 13.5, L - 5.5, .55, .5); box(DK, 0, y, 5.6, L - 6, .5, 1.6)
        box(GL, -1.5, y, 23.4, L - 9, .55, 15.6, k='G'); box(C1, 0, s * (hw - .4), 34.2, L - 10, 1, 1.2)
        # sweep in the livery
        for k in range(6): box('#ffc21a' if not tr else '#ffffff', -hl + 14 + k * 2.6, y + s * .06, 9.6, 1.1, .5, 6.6, ry=.5)
        n = 7
        for i in range(n + 1): x = -hl + 5 + i * (L - 14) / n; box('#0a0d10', x, y + s * .18, 23.4, .8, .5, 15.6)
        for i in range(n): x = -hl + 5 + (i + .5) * (L - 14) / n; box('#2c3a46', x, y + s * .2, 27.8, (L - 14) / n - 2, .35, .35)
        # wheels, arches
        for ax in (hl - 22, -hl + 25):
            put(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=24, radius1=8.1, radius2=8.1, depth=.7), TM(ax, y + s * .05, 7, rx=PI / 2), DK)
        # mirrors
        tube(DK, [(hl - 1, s * (hw - 1), 32), (hl + 3.4, s * (hw + 1.6), 31.6), (hl + 3.8, s * (hw + 1.8), 28)], .45, 6); rbox(DK, hl + 3.8, s * (hw + 1.9), 25.4, 1.6, 2.4, 5.6, .5)
    y = -(hw + .3)  # doors on the right side (blender -y = game +z)
    for dx in ((hl - 11, 4, -hl * .62) if tr else (hl - 11, 2, -hl * .58)):
        box('#0a0c0e', dx, y, 17.6, 11.4, .6, 26.6); 
        for q in (-2.7, 2.7): box('#33424e', dx + q, y - .22, 18.4, 4.6, .5, 23.4, k='G'); tube('#f0c020', [(dx + q * .42, y - .7, 12), (dx + q * .42, y - .7, 22)], .28, 5)
    # front
    def curve(x, hy, z0, z1, col, k='M', bulge=1.8):
        def f(b):
            n = 8; A = [b.verts.new((x + bulge * (1 - (i / n * 2 - 1) ** 2), (i / n * 2 - 1) * hy, z0)) for i in range(n + 1)]; B = [b.verts.new((x - .9 + bulge * (1 - (i / n * 2 - 1) ** 2), (i / n * 2 - 1) * hy, z1)) for i in range(n + 1)]
            for i in range(n): b.faces.new((A[i], A[i + 1], B[i + 1], B[i]))
        put(f, TM(), col, k)
    curve(hl + .9, hw - 1.6, 14.4, 31.4, GL, 'G'); curve(hl + .5, hw - 2.2, 31.2, 35, '#07080a'); curve(hl + 1, hw - 1.3, 9.8, 14.6, C1); curve(hl + 1.2, hw - .9, 4, 8.2, '#24272b'); curve(hl + 1.5, 5, 10.8, 13.6, '#d9dcdf')
    for s in (-1, 1):
        rbox('#101214', hl + .7, s * (hw - 4.2), 8.6, 1.6, 6, 3.4, .6); ball('#fff6de', hl + 1.3, s * (hw - 5.4), 8.6, 1.25, 'L', s=(.5, 1, 1), u=10, v=7); ball('#fff6de', hl + 1.2, s * (hw - 2.7), 8.6, 1, 'L', s=(.5, 1, 1), u=10, v=7); box('#ffa31a', hl + .9, s * (hw - 1.4), 11, .6, 1, 1.6, k='L')
        tube('#101214', [(hl + 2.6, s * 2, 14.8), (hl + 2.3, s * 6, 20), (hl + 1.6, s * 7.4, 24)], .22, 5)
        rbox('#5a0c10', -hl - .1, s * (hw - 2.6), 13, .9, 2.6, 8.6, .4); box('#ff2a1a', -hl - .5, s * (hw - 2.6), 15, .5, 1.9, 3, k='L'); box('#ffa31a', -hl - .5, s * (hw - 2.6), 11.2, .5, 1.9, 2, k='L')
    box(GL, -hl - .05, 0, 25, .6, W - 7, 10.4, k='G'); box(C1, -hl - .02, 0, 10.4, .6, W - 9, 6); box('#24272b', -hl - .3, 0, 5.4, 1.6, W - 3, 3); box('#e8e8e4', -hl - .5, 0, 8.6, .5, 7, 2)
    for i in range(4): box('#33373c', -hl - .4, 0, 16.4 + i * .8, .4, W - 12, .35)
    # roof
    if tr:
        rbox('#dcdfe2', -L * .16, 0, 38, L * .44, W * .62, 3.4, 1); rbox('#c6cacf', L * .24, 0, 37.7, 20, W * .55, 2.6, .8)
        for k in range(7): box('#8c9298', -L * .34 + k * 6, 0, 39.8, .8, W * .5, .3)
        rbox('#3a3e44', -L * .05, 0, 40.4, 8, 9, 1.6, .4)
        for s in (-2.6, 2.6): tube('#22252a', [(-L * .05, s, 41), (-L * .05 - 20, s * 1.1, 48), (-L * .05 - 57, s * 1.15, 59)], [.6, .5, .35], 6); rbox('#22252a', -L * .05 - 57.5, s * 1.15, 59.2, 3, 1.2, 1.2, .3)
    else:
        rbox('#dcdfe2', L * .14, 0, 37.9, 26, W * .68, 3.4, 1); rbox('#c6cacf', -L * .28, 0, 37.5, 16, W * .5, 2.4, .8)
        for k in range(6): box('#8c9298', L * .14 - 10 + k * 4, 0, 39.7, .8, W * .55, .3)
        for x in (-8, 34): box('#3a3e44', x, 0, 36.9, 7, 7, 1)
{'tree': tree, 'bag': bag, 'gold': lambda: bag(True), 'santa': santa, 'bus': bus, 'trolley': lambda: bus(True)}[KIND]()
MT = {}
for k, b in BM.items():
    if not b.faces: continue
    if KIND not in ('tree',): bmesh.ops.recalc_face_normals(b, faces=b.faces)
    me = bpy.data.meshes.new(k); b.to_mesh(me); me.color_attributes.active_color_name = 'Col'; me.color_attributes.render_color_index = me.color_attributes.find('Col'); m = bpy.data.materials.new(k); m.use_nodes = True; nt = m.node_tree; bs = nt.nodes['Principled BSDF']; v = nt.nodes.new('ShaderNodeVertexColor'); v.layer_name = 'Col'; nt.links.new(v.outputs[0], bs.inputs['Base Color']); bs.inputs['Roughness'].default_value = {'M': .5, 'L': .4, 'G': .08}[k]
    if k == 'L': nt.links.new(v.outputs[0], bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value = 1.6
    if KIND == 'tree': m.use_backface_culling = False
    me.materials.append(m); o = bpy.data.objects.new(k, me); sc.collection.objects.link(o)
print(KIND, 'tris', sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in bpy.data.objects))
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_vertex_color='ACTIVE', export_active_vertex_color_when_no_material=True, export_animations=False)
if PRE:
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.35, .42, .55, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .8
    s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 3; s.rotation_euler = (.7, .35, 0); sc.collection.objects.link(s); c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c
    sz, zz, a = {'tree': (90, 33, -.9), 'bag': (48, 11, -1.2), 'gold': (48, 11, -1.2), 'santa': (165, 14, -.95), 'bus': (125, 19, -.75), 'trolley': (150, 26, -.75)}[KIND]; ctr = Vector((38 if KIND == 'santa' else -10 if KIND == 'trolley' else 0, 0, zz)); d = Vector((math.cos(a), math.sin(a), .32)).normalized(); c.data.type = 'ORTHO'; c.data.ortho_scale = sz; c.location = ctr + d * 300; c.data.clip_end = 900; c.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 20; r.resolution_x = 800; r.resolution_y = 560 if KIND not in ('tree', 'bag', 'gold') else 800; r.filepath = PRE; sc.view_settings.view_transform = 'Standard'; r.threads_mode = 'FIXED'; r.threads = 2; bpy.ops.render.render(write_still=True)
