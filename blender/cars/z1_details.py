
# ---------------- Koncept Z details (ray-cast onto the finished body) ----------------
from mathutils.bvhtree import BVHTree
ACCENT = (.55, .95, .08)          # lime accent lines (old Koncept Z identity)
def build_details_z1():
    bvh = BVHTree.FromObject(bpy.data.objects['Z1Body'], bpy.context.evaluated_depsgraph_get())
    FR = lambda y, z: (L + 900, y, z); FRD = (-1, 0, 0)
    _me = bpy.data.objects['Z1Body'].data; _mn = [m.name for m in _me.materials]
    def rays_in(origins, d, names):
        """ray hits restricted to faces of the given parts; returns runs of consecutive hits (blades stop at the opening edge)"""
        d = Vector(d).normalized(); runs, cur = [], []
        for o in origins:
            loc, nor, i, dist = bvh.ray_cast(Vector(o), d)
            ok = loc is not None and i is not None and i < len(_me.polygons) and _mn[_me.polygons[i].material_index] in names
            if ok:
                if nor.dot(d) > 0: nor = -nor
                cur.append((loc, nor))
            elif cur: runs.append(cur); cur = []
        if cur: runs.append(cur)
        return [([a for a, b in r], [b for a, b in r]) for r in runs if len(r) > 3]
    RR = lambda y, z: (-900, y, z); RRD = (1, 0, 0)
    def sm(P, N, it=14):                                             # straighten wobbly ray-cast lines: moving average, ends pinned
        P = [Vector(p) for p in P]; N = [Vector(n) for n in N]
        for _ in range(it):
            P = [P[0]] + [(P[i - 1] + 2 * P[i] + P[i + 1]) / 4 for i in range(1, len(P) - 1)] + [P[-1]]
            N = [N[0]] + [((N[i - 1] + 2 * N[i] + N[i + 1]) / 4).normalized() for i in range(1, len(N) - 1)] + [N[-1]]
        return P, N
    def box(bm, c, size, tilt=0.0, bevel=0):
        r = bmesh.ops.create_cube(bm, size=1.0)['verts']
        M = mathutils.Matrix.Translation(Vector(c)) @ mathutils.Matrix.Rotation(math.radians(tilt), 4, 'Y') @ mathutils.Matrix.Diagonal((*size, 1))
        bmesh.ops.transform(bm, matrix=M, verts=r)
        if bevel:
            es = list({e for v in r for e in v.link_edges})
    # headlamp LED: a thin bright line along the top of each lamp slit + an L-shaped DRL blade down the outer end
    ZT, ZB, YI, YO = 556, 492, 330, 640
    def zlines(sy):                                                  # slim slanted LED slit: inner end low, outer end high (like the concept art)
        return [[(sy * 300, 516), (sy * 735, 602)], [(sy * 740, 600), (sy * 706, 566)], [(sy * 706, 566), (sy * 590, 556)]]
    def led(bm):
        for sy in (1, -1):
            for (ya, za), (yb, zb) in zlines(sy):
                P, N = rays(bvh, [FR(ya + (yb - ya) * t, za + (zb - za) * t) for t in lin(0, 1, 22)], FRD)
                if len(P) > 3: strip(bm, P, N, 8, 4, off=-1, taper=2)
    addon_obj('Lamp_LED', (1, 1, 1, 1), led)
    def nose_bridge(bm):                                            # centre piece between the two Z lamps: carbon blade (wide) + lime bar below
        P, N = rays(bvh, [FR(y, 548) for y in lin(-300, 300, 40)], FRD)
        if len(P) > 3: strip(bm, P, N, 26, 8, off=5, taper=3)

    def nose_bar(bm):                                               # lime edge lines of the intakes (vertical outer strips + diagonal canard edges)
        for sy in (1, -1):
            for (y0, z0), (y1, z1) in (((775, 215), (790, 520)), ((320, 560), (235, 215)), ((320, 560), (770, 510)), ((330, 195), (880, 205))):
                P, N = rays(bvh, [FR(sy * (y0 + (y1 - y0) * t), z0 + (z1 - z0) * t) for t in lin(0, 1, 18)], FRD)
                if len(P) > 3: P, N = sm(P, N); strip(bm, P, N, 12, 5, off=2, taper=2)
    addon_obj('Lamp_AccentNose', (*ACCENT, 1), nose_bar)
    # intake meshes: horizontal blades inside the recessed intakes (front centre, front corners)
    def mesh_front(bm):
        for z in range(180, 392, 20):
            for P, N in rays_in([FR(y, z) for y in lin(-960, 960, 96)], FRD, ('g_GrilleLow', 'g_GrilleSide')):
                strip(bm, P, N, 6, 16, off=0)
        for y in range(-960, 961, 48):                               # vertical bars -> honeycomb grid
            for P, N in rays_in([FR(y, z) for z in lin(175, 400, 24)], FRD, ('g_GrilleLow', 'g_GrilleSide')):
                strip(bm, P, N, 5, 16, off=1)
    addon_obj('Trim_Mesh', (.2, .21, .22, 1), mesh_front)
    def mesh_side(bm):
        for sy in (1, -1):
            for z in range(300, 640, 30):
                for P, N in rays_in([(L - f, sy * 2500, z) for f in lin(2760, 3080, 24)], (0, -sy, 0), ('g_GrilleSide',)):
                    strip(bm, P, N, 7, 14, off=0)
    addon_obj('Trim_MeshSide', (.05, .05, .055, 1), mesh_side)
    def skirt_runs(f0, f1, n):
        """f-intervals of the side skirt clipped out of the wheel openings (skirts must not cross the wheels)"""
        runs, cur = [], []
        for f in lin(f0, f1, n):
            if any(abs(f - w[0]) < 410 for w in WHEELS):
                if cur: runs.append(cur); cur = []
            else: cur.append(f)
        if cur: runs.append(cur)
        return [r for r in runs if len(r) > 3]
    # carbon splitter blade and side skirts, each with a lime accent line on the edge
    def carbon(bm):
        P, N = rays(bvh, [FR(y, 150) for y in lin(-790, 790, 48)], FRD)
        if len(P) > 3: strip(bm, P, N, 26, 45, off=-8, taper=3)
        for sy in (1, -1):
            for fr in skirt_runs(1420, 3330, 60):
                P, N = rays(bvh, [(L - f, sy * 2500, 150) for f in fr], (0, -sy, 0))
                if len(P) > 3: strip(bm, P, N, 34, 30, off=-6, taper=3)
        for y in (-470, -260, 260, 470):                         # diffuser fins
            P, N = rays(bvh, [RR(y, z) for z in lin(160, 315, 8)], RRD)
            if len(P) > 2: strip(bm, P, N, 7, 40, off=-4)
    # wheel tubs: closed dark liner behind and above each wheel (arch + inner bulkhead), so nothing shows through the spokes
    def tubs(bm):
        for (wf, wz, ra), tr, R in zip(WHEELS, TRACK, (358, 376)):
            for sy in (1, -1):
                cx, cy, cz = L - wf, sy * (tr - (25 if R == 358 else 20)), wz; rr = R + 24; y_in = cy - sy * 250; y_out = cy - sy * 160
                N = 20; rings = []
                for yy in (y_out, cy, y_in):
                    rings.append([bm.verts.new((cx + rr * math.cos(math.pi * k / (N - 1)), yy, cz + rr * math.sin(math.pi * k / (N - 1)))) for k in range(N)])
                for A, B in zip(rings, rings[1:]):
                    for k in range(N - 1): bm.faces.new((A[k], A[k + 1], B[k + 1], B[k]))
                c = bm.verts.new((cx, y_in, cz)); r_ = rings[-1]
                for k in range(N - 1): bm.faces.new((c, r_[k + 1], r_[k]))
    addon_obj('Dark_WellLiner', (.01, .01, .012, 1), tubs)
    # wheel guards: curved mudguard over each exposed wheel (body colour, paintable)
    def guards(bm):
        for (wf, wz, ra), tr, R, hw, sh in zip(WHEELS, TRACK, (358, 376), (167, 187), (25, 20)):
            for sy in (1, -1):
                cx, cy, cz = L - wf, sy * (tr - sh), wz
                th = [math.radians(18 + 144 * i / 18) for i in range(19)]
                ys = [sy * (500 + (abs(cy) + hw - 500) * j / 6) for j in range(7)]
                def ring(r, yy): return [bm.verts.new((cx + r * math.cos(t), yy, cz + r * math.sin(t))) for t in th]
                for r_o, r_i in ((R + 46, R + 34),):
                    O = [ring(r_o - 14 * (abs(j - 3) / 3) ** 3, yy) for j, yy in enumerate(ys)]       # slight crown across the width
                    I = [ring(r_i - 14 * (abs(j - 3) / 3) ** 3, yy) for j, yy in enumerate(ys)]
                    for X in (O, I):
                        for A, B in zip(X, X[1:]):
                            for k in range(len(th) - 1): bm.faces.new((A[k], A[k + 1], B[k + 1], B[k]))
                    for k in range(len(th) - 1):                                                    # outer and inner side edges
                        bm.faces.new((O[0][k], O[0][k + 1], I[0][k + 1], I[0][k])); bm.faces.new((O[-1][k], I[-1][k], I[-1][k + 1], O[-1][k + 1]))
                    for j in range(len(ys) - 1):                                                    # front and rear ends
                        bm.faces.new((O[j][0], I[j][0], I[j + 1][0], O[j + 1][0])); bm.faces.new((O[j][-1], O[j + 1][-1], I[j + 1][-1], I[j][-1]))
    # wheel guards off: the hooked shells above the front wheels (user feedback)
    # addon_obj('Body_WheelGuard', (.12, .12, .13, 1), guards)
    GUARDS = [(L - wf, sy * (tr - sh), wz, R + 46, hw, sy) for (wf, wz, ra), tr, R, hw, sh in zip(WHEELS, TRACK, (358, 376), (167, 187), (25, 20)) for sy in (1, -1)]
    def guard_accent(bm):                                           # lime edge light along the outer rim of each guard
        for cx, cy, cz, r, hw, sy in GUARDS:
            P = []; N = []
            for i in range(19):
                t = math.radians(18 + 144 * i / 18); P.append(Vector((cx + (r - 14) * math.cos(t), cy + sy * (hw + 1), cz + (r - 14) * math.sin(t)))); N.append(Vector((0, sy, 0)))
            strip(bm, P, N, 7, 3, off=0)
#    addon_obj('Lamp_AccentGuard', (*ACCENT, 1), guard_accent)
    def guard_louvres(bm):                                          # three cooling slits across the top of each guard
        for cx, cy, cz, r, hw, sy in GUARDS:
            for deg in (64, 90, 116):
                t = math.radians(deg); P = []; N = []
                for j in range(7):
                    u = abs(j - 3) / 3; rr = r - 14 * u ** 3 + .5
                    P.append(Vector((cx + rr * math.cos(t), cy + sy * (-hw + 2 * hw * j / 6) * .72, cz + rr * math.sin(t)))); N.append(Vector((math.cos(t), 0, math.sin(t))))
                strip(bm, P, N, 12, 5, off=1, taper=2)
#    addon_obj('Trim_Carbon4', (.03, .03, .035, 1), guard_louvres)
    addon_obj('Trim_Carbon', (.03, .03, .035, 1), carbon)
    def accent(bm):
        P, N = rays(bvh, [FR(y, 170) for y in lin(-760, 760, 48)], FRD)
        if len(P) > 3: strip(bm, P, N, 5, 3, off=36, taper=3)
        for sy in (1, -1):
            for fr in skirt_runs(1440, 3310, 60):
                P, N = rays(bvh, [(L - f, sy * 2500, 168) for f in fr], (0, -sy, 0))
                if len(P) > 3: strip(bm, P, N, 5, 3, off=24, taper=3)
        P, N = rays(bvh, [RR(y, 335) for y in lin(-680, 680, 40)], RRD)
        if len(P) > 3: strip(bm, P, N, 5, 3, off=1, taper=3)
    def tail_lime(bm):
        for sy in (1, -1):
            for (y0, z0), (y1, z1) in (((790, 175), (640, 335)), ((640, 335), (-640 * 0 + 150, 335)), ((150, 335), (150, 190))):
                P, N = rays(bvh, [RR(sy * (y0 + (y1 - y0) * t), z0 + (z1 - z0) * t) for t in lin(0, 1, 18)], RRD)
                if len(P) > 3: P, N = sm(P, N, 8); strip(bm, P, N, 12, 5, off=2, taper=2)
    addon_obj('Lamp_AccentTail', (*ACCENT, 1), tail_lime)
    addon_obj('Lamp_Accent', (*ACCENT, 1), accent)
    # rear light bar LED and centre twin exhaust
    def rled(bm):
        P, N = rays(bvh, [RR(y, 828) for y in lin(-760, 760, 60)], RRD)
        if len(P) > 3: strip(bm, P, N, 8, 4, off=-1, taper=2)
    addon_obj('Lamp_RearLED', (1, .05, .05, 1), rled)
    def exhaust(bm):
        for y in (-400, -270, 270, 400):
            P, N = rays(bvh, [RR(y, 250)], RRD)
            if P: cyl(bm, P[0] + Vector((-25, 0, 0)), P[0] + Vector((60, 0, 0)), 46, seg=24, cap=False); cyl(bm, P[0] + Vector((-24, 0, 0)), P[0] + Vector((60, 0, 0)), 41, seg=24, cap=False)
    addon_obj('Chrome_Exhaust', (.8, .8, .82, 1), exhaust)
    def exhole(bm):
        for y in (-400, -270, 270, 400):
            P, N = rays(bvh, [RR(y, 250)], RRD)
            if P:
                c = P[0] + Vector((-10, 0, 0))
                vs = [bm.verts.new(c + Vector((0, math.cos(2 * math.pi * k / 24), math.sin(2 * math.pi * k / 24))) * 41) for k in range(24)]
                bm.faces.new(vs)
    addon_obj('Dark_ExhaustHole', (.01, .01, .01, 1), exhole)
    # aero mirrors: teardrop pod on a thin stalk from the door top
    def mirrors(part):
        def fill(bm):
            for sy in (1, -1):
                f0 = 1700; z0 = 905; yb = side_y(f0, z0)
                c = Vector((L - f0, sy * (yb + 165), z0 + 40))
                if part == 'pod':
                    N, M = 20, 12; rings = []
                    for i in range(M + 1):
                        t = i / M; rx = 95 * (1 - t) ** .5 if t > 0 else 95
                        x = -60 + 170 * t                                # long axis along the car, rounded front
                        r = math.sin(math.pi * min(1, t * 1.15)) ** .6 * 1.0 if t < 1 else 0
                        rings.append([bm.verts.new(c + Vector((x - 60, 82 * r * math.cos(2 * math.pi * k / N), 44 * r * math.sin(2 * math.pi * k / N)))) for k in range(N)])
                    for A, B in zip(rings, rings[1:]):
                        for k in range(N): bm.faces.new((A[k], A[(k + 1) % N], B[(k + 1) % N], B[k]))
                    bm.faces.new(rings[0])
                elif part == 'stalk':
                    cyl(bm, Vector((L - f0 + 20, sy * (yb - 10), z0)), c + Vector((10, -sy * 40, -10)), 11, seg=10)
                else:
                    vs = [bm.verts.new(c + Vector((-121, 76 * math.cos(2 * math.pi * k / 20) * .92, 40 * math.sin(2 * math.pi * k / 20) * .92))) for k in range(20)]
                    bm.faces.new(vs)
        return fill
    addon_obj('Body_Mirror', (.03, .03, .03, 1), mirrors('pod'))
    addon_obj('Trim_MirrorStalk', (.03, .03, .03, 1), mirrors('stalk'))
    addon_obj('Glass_Mirror', (.7, .8, .9, 1), mirrors('glass'))
    # interior: two bucket seats, dash, steering wheel (LHD, driver at +y)
    def seats(bm):                                               # tandem: driver in front, gunner behind, both on the centre line
        for k, (f0, dz) in enumerate(((2300, 0), (2960, 45))):
            box(bm, (L - f0, 0, 330 + dz), (480, 470, 110), 0, 30)                   # cushion
            box(bm, (L - f0 - 290, 0, 650 + dz), (120, 470, 620), 26, 35)            # back
            box(bm, (L - f0 - 360, 0, 1010 + dz * .6), (90, 260, 150), 20, 28)       # head rest
            for sy in (1, -1): box(bm, (L - f0 - 210, sy * 235, 430 + dz), (520, 60, 180), 0, 20)   # bolsters
        for sy in (1, -1): box(bm, (L - 2640, sy * 300, 470), (560, 40, 80), 0, 10)      # grab rails between the seats
        addon_obj('Int_Seats', (.05, .05, .055, 1), seats)
    def dash(bm):
        box(bm, (L - 1520, 0, 760), (360, 1000, 130), -10, 30)
        box(bm, (L - 1680, 0, 560), (180, 900, 260), 0, 25)
        box(bm, (L - 2000, 0, 360), (700, 260, 200), 0, 25)
    addon_obj('Int_Dash', (.03, .03, .03, 1), dash)
    def steer(bm):
        c = Vector((L - 1860, 0, 780)); ax = Vector((-math.cos(math.radians(22)), 0, math.sin(math.radians(22))))
        u = Vector((0, 1, 0)); v = ax.cross(u).normalized(); n = 28
        P = [c + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n) * .85) * 170 for k in range(n)]
        strip(bm, P, [ax] * n, 26, 26, off=-13, closed=True)
        cyl(bm, c, c - ax * 40, 55, seg=16); cyl(bm, c - ax * 40, c - ax * 280, 30, seg=10)
    addon_obj('Int_Wheel', (.02, .02, .02, 1), steer)
    def wiper(bm):
        P, N = rays(bvh, [(L - 1330, y, 2500) for y in lin(-620, 380, 22)], (0, 0, -1))
        strip(bm, P, N, 14, 12, off=8, taper=2)
    addon_obj('Trim_Wipers', (.02, .02, .02, 1), wiper)
    def glass_loops():
        ob = bpy.data.objects['Z1Body']; me = ob.data
        gi = [m.name for m in me.materials].index('g_Glass')
        bm0 = bmesh.new(); bm0.from_mesh(me)
        be = [e for e in bm0.edges if len(e.link_faces) == 2 and sum(f.material_index == gi for f in e.link_faces) == 1]
        adj = {}
        for e in be:
            a_, b_ = e.verts; adj.setdefault(a_.index, []).append(b_.index); adj.setdefault(b_.index, []).append(a_.index)
        co = {v.index: v.co.copy() for v in bm0.verts}
        nrm = {}
        for e in be:
            gf = [f for f in e.link_faces if f.material_index == gi][0]
            for v in e.verts: nrm[v.index] = gf.normal.copy()
        bm0.free()
        seen, loops = set(), []
        for st in adj:
            if st in seen: continue
            lp = [st]; seen.add(st); prev, cur = None, st
            while True:
                nx = [n for n in adj[cur] if n != prev and n not in seen]
                if not nx: break
                prev, cur = cur, nx[0]; lp.append(cur); seen.add(cur)
            if len(lp) > 12: loops.append(([co[i] for i in lp], sum((nrm[i] for i in lp), Vector()).normalized()))
        return loops
    def dp(pts, eps):
        if len(pts) < 3: return pts
        a_, b_ = pts[0], pts[-1]; ab = b_ - a_; L2 = ab.length_squared or 1e-9
        dmax, k = 0, 0
        for i in range(1, len(pts) - 1):
            t = max(0, min(1, (pts[i] - a_).dot(ab) / L2)); d = (a_ + ab * t - pts[i]).length
            if d > dmax: dmax, k = d, i
        if dmax < eps: return [a_, b_]
        return dp(pts[:k + 1], eps)[:-1] + dp(pts[k:], eps)
    def to2(p, ax): return mathutils.Vector((p.x, p.z)) if ax == 'y' else (mathutils.Vector((p.x, p.y)) if ax == 'z' else mathutils.Vector((p.y, p.z)))
    def org(q, ax, sg): return (q.x, sg * 2500, q.y) if ax == 'y' else ((q.x, q.y, 2500) if ax == 'z' else (sg * 9000, q.x, q.y))
    def dirv(ax, sg): return (0, -sg, 0) if ax == 'y' else ((0, 0, -1) if ax == 'z' else (-sg, 0, 0))
    def windows(seal):
        def fill(bm):
            for pts, n in glass_loops():
                ax = 'z' if (abs(n.z) > .55 and abs(n.z) >= max(abs(n.x), abs(n.y))) else ('y' if abs(n.y) > max(abs(n.x), abs(n.z)) else 'x')
                sg = 1 if (n.y if ax == 'y' else (n.z if ax == 'z' else n.x)) > 0 else -1
                P2 = [to2(p, ax) for p in pts]
                simp = dp(P2 + [P2[0]], 16 if ax == 'y' else 6)[:-1]
                m = len(simp)
                if m < 3: continue
                area = sum(simp[i].x * simp[(i + 1) % m].y - simp[(i + 1) % m].x * simp[i].y for i in range(m))
                out = []                                     # filleted outline (2D), corners with turn > 30 deg get radius
                for i in range(m):
                    Pp, Pc, Pn = simp[i - 1], simp[i], simp[(i + 1) % m]
                    d1 = (Pc - Pp); d2 = (Pn - Pc)
                    if d1.length < 1 or d2.length < 1: continue
                    d1n, d2n = d1.normalized(), d2.normalized()
                    turn = math.acos(max(-1, min(1, d1n.dot(d2n))))
                    if turn < math.radians(30): out.append(Pc); continue
                    r = 95 if ax == 'y' else (140 if ax == 'z' else 120)
                    t = min(r * math.tan(turn / 2), d1.length * .45, d2.length * .45)
                    A2, B2 = Pc - d1n * t, Pc + d2n * t
                    arc = [A2 + (Pc - A2) * (2 * u * (1 - u)) * 1.0 + (B2 - A2) * (u * u) * 1.0 - (Pc - A2) * (2 * u * (1 - u)) * 0 for u in ()]
                    arc = [(1 - u) ** 2 * A2 + 2 * u * (1 - u) * Pc + u * u * B2 for u in [k / 8 for k in range(9)]]
                    if not seal:                            # corner fill: fan from the sharp corner over the arc
                        hit = lambda q: rays(bvh, [org(q, ax, sg)], dirv(ax, sg))
                        Pc3 = hit(Pc + (Pc - (A2 + B2) / 2).normalized() * 6); arc3 = [hit(q) for q in arc]
                        if Pc3[0] and all(h[0] for h in arc3):
                            c = bm.verts.new(Pc3[0][0] + Pc3[1][0] * 1.2)
                            av = [bm.verts.new(h[0][0] + h[1][0] * 1.2) for h in arc3]
                            for k in range(8): bm.faces.new((c, av[k], av[k + 1]))
                    out += arc
                if seal and len(out) > 4:
                    # inset 6 mm toward the glass centre, then cast onto the body
                    for _ in range(3):                          # relax the closed outline: no kinks left at the corners
                        out = [(out[i - 1] + out[i] * 2 + out[(i + 1) % len(out)]) / 4 for i in range(len(out))]
                    cen = sum(out, mathutils.Vector((0, 0))) / len(out)
                    ins = [q + (cen - q).normalized() * 6 for q in out]
                    o3 = [org(q, ax, sg) for q in ins]
                    PP, NN = rays(bvh, o3, dirv(ax, sg))
                    if len(PP) == len(ins): strip(bm, PP, NN, 16, 2.4, off=.3, closed=True, taper=0)
        return fill
    addon_obj('Trim_GlassSeal', (.015, .015, .015, 1), windows(True))
    addon_obj('Trim_GlassCorner', (.015, .015, .015, 1), windows(False))

    # rear wing: carbon blade on two swan-neck pylons over the deck end
    WING = dict(f=4230, z=1105, span=820, chord=270, th=26, aoa=-7, py=420)
    def wing(bm):
        w = WING; a = math.radians(w['aoa'])
        def sec(y):
            pts = []
            for k in range(12):                                   # simple aerofoil: rounded nose, thin tail
                t = k / 11; x = -w['chord'] * t; hh = w['th'] * (1 - t) ** .7 * math.sin(math.pi * min(1, (t + .04) / .3)) ** .4 if t > 0 else w['th'] * .6
                pts.append((x, hh))
            up = [(x, hh) for x, hh in pts]; lo = [(x, -hh * .45) for x, hh in pts[::-1]]
            ring = up + lo[1:-1]
            return [bm.verts.new((L - w['f'] + x * math.cos(a) - z * math.sin(a), y, w['z'] + x * math.sin(a) + z * math.cos(a))) for x, z in ring]
        ys = lin(-w['span'], w['span'], 33); rings = [sec(y) for y in ys]
        for A, B in zip(rings, rings[1:]):
            n = len(A)
            for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
        def tube(pts, r0, r1, seg=10):                              # thin round pylon along a curve
            rg = []
            for i, p in enumerate(pts):
                t = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]; t.normalize(); u = t.cross(Vector((0, 1, 0)))
                if u.length < .1: u = t.cross(Vector((1, 0, 0)))
                u.normalize(); v = t.cross(u); r = r0 + (r1 - r0) * i / (len(pts) - 1)
                rg.append([bm.verts.new(p + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)])
            for A, B in zip(rg, rg[1:]):
                for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
            bm.faces.new(rg[0][::-1]); bm.faces.new(rg[-1])
        def plate(sy):                                            # shaped end plate: swept-back trapezoid with rounded tail, 7 mm thick
            xf, zw = L - w['f'], w['z']; c0 = w['chord']
            poly = [(xf + 25, zw - 55), (xf + 30, zw + 45), (xf - c0 * .35, zw + 78), (xf - c0 - 25, zw + 104), (xf - c0 - 40, zw + 40), (xf - c0 - 15, zw - 118), (xf - c0 * .55, zw - 108), (xf - c0 * .15, zw - 76)]
            y0 = sy * (w['span'] - 1); y1 = y0 + sy * 7
            A = [bm.verts.new((x, y0, z)) for x, z in poly]; B = [bm.verts.new((x, y1, z)) for x, z in poly]
            n = len(poly)
            for k in range(n): bm.faces.new((A[k], A[(k + 1) % n], B[(k + 1) % n], B[k]))
            bm.faces.new(A[::-1]); bm.faces.new(B)
        for sy in (1, -1):
            plate(sy)
            P, N = rays(bvh, [(L - w['f'] - 40, sy * w['py'], 2500)], (0, 0, -1))   # swan-neck pylon: thin curved tube from the deck up to the wing
            if P:
                b0 = P[0] - Vector((0, 0, 4)); top = Vector((L - w['f'] - w['chord'] * .45, sy * w['py'], w['z'] - 6))
                p1 = b0 + Vector((-10, 0, (top.z - b0.z) * .75)); p2 = top + Vector((95, 0, -(top.z - b0.z) * .3))
                pts = []
                for t in lin(0, 1, 16):
                    q = (1 - t) ** 3 * b0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * top; pts.append(q)
                tube(pts, 9.5, 6.5); tube([b0 + Vector((0, 0, -3)), b0 + Vector((0, 0, 9))], 22, 20, seg=16)
    # (wing removed: concept art has none)
    # rear lamp end blades: vertical red LED down each tail corner
    def smooth_pts(P, N, it=3):
        for _ in range(it):
            P = [P[0]] + [(P[i - 1] + P[i] * 2 + P[i + 1]) / 4 for i in range(1, len(P) - 1)] + [P[-1]]
            N = [N[0]] + [((N[i - 1] + N[i] * 2 + N[i + 1]) / 4).normalized() for i in range(1, len(N) - 1)] + [N[-1]]
        return P, N
    def rblade(bm):
        for sy in (1, -1):
            for yy in (775,):                                   # twin vertical LED blades at each tail corner, hits smoothed (no jag)
                rr = rays_in([RR(sy * yy, z) for z in lin(805, 470, 36)], RRD, ('g_Lamp_Rear', 'g_Body_BumperR', 'g_GrilleSide', 'g_Body_Roof'))
                for P, N in rr:
                    P, N = smooth_pts(P, N, 4); strip(bm, P, N, 7 if yy == 892 else 5, 4, off=-1, taper=2)
            for z in (715, 655, 595, 535):                          # chevron light-guides: slanted inward-down bars, brighter toward the outside
                rr = rays_in([RR(sy * y, z - (y - 700) * .35) for y in lin(700, 790, 14)], RRD, ('g_Lamp_Rear', 'g_Body_BumperR'))
                for P, N in rr:
                    P, N = smooth_pts(P, N, 2); strip(bm, P, N, 8, 4, off=-1, taper=2)
    addon_obj('Lamp_RearLED2', (1, .05, .05, 1), rblade)
    def rrev(bm):
        for sy in (1, -1):
            rr = rays_in([RR(sy * y, 440) for y in lin(715, 780, 10)], RRD, ('g_Lamp_Rear', 'g_Body_BumperR'))
            for P, N in rr: strip(bm, P, N, 16, 5, off=-1, taper=2)
    addon_obj('Lamp_RearRev', (.95, .95, .95, 1), rrev)
    def rbezel(bm):                                              # chrome bezel line framing each cluster
        for sy in (1, -1):
            for yy in (698, 792):
                rr = rays_in([RR(sy * yy, z) for z in lin(770, 395, 30)], RRD, ('g_Lamp_Rear', 'g_Body_BumperR', 'g_Body_Roof'))
                for P, N in rr:
                    P, N = smooth_pts(P, N, 3); strip(bm, P, N, 4, 3, off=-.5)
    addon_obj('Chrome_RearBezel', (.9, .9, .92, 1), rbezel)
    # headlamp projectors: three small lenses inside each slit
    PROJ = [(sy, y, z) for sy in (1, -1) for (y, z) in ((430, 506), (530, 526), (630, 546))]
    def proj_lens(bm):
        for sy, y, zz in PROJ:
            P, N = rays(bvh, [FR(sy * y, zz)], FRD)
            if P: cyl(bm, P[0] - N[0] * 2, P[0] + N[0] * 16, 21, seg=24)
    def proj_ring(bm):
        for sy, y, zz in PROJ:
            P, N = rays(bvh, [FR(sy * y, zz)], FRD)
            if P:
                c = P[0] - N[0] * 1; t = N[0]; u = t.cross(Vector((0, 0, 1))).normalized(); v = t.cross(u)
                for r0, r1 in ((27, 30),):
                    A = [bm.verts.new(c + (u * math.cos(2 * math.pi * k / 24) + v * math.sin(2 * math.pi * k / 24)) * r0) for k in range(24)]
                    B = [bm.verts.new(c + t * 11 + (u * math.cos(2 * math.pi * k / 24) + v * math.sin(2 * math.pi * k / 24)) * r1) for k in range(24)]
                    for k in range(24): bm.faces.new((A[k], A[(k + 1) % 24], B[(k + 1) % 24], B[k]))
    def proj_cup(bm):
        for sy, y, zz in PROJ:
            P, N = rays(bvh, [FR(sy * y, zz)], FRD)
            if P: cyl(bm, P[0] - N[0] * 8, P[0] + N[0] * 8, 27, seg=20)
    addon_obj('Chrome_ProjRing', (.9, .9, .92, 1), proj_ring)
    proj = proj_lens
    addon_obj('Lamp_Proj', (.9, .92, .95, 1), proj)
    # nose sculpt: angled hood louvers either side of the centre line + carbon brow over each lamp slit + bumper-corner canards
    def hood_sculpt(bm):
        for sy in (1, -1):
            for i, f in enumerate(lin(820, 1180, 6)):
                P, N = [], []
                for t in lin(0, 1, 10):
                    y = 150 + 230 * t; fx = f + 70 * t                          # louvre sweeps back toward the fender
                    hp, hn = rays(bvh, [(L - fx, sy * y, 2500)], (0, 0, -1))
                    if hp and hn[0].z > .85: P.append(hp[0]); N.append(hn[0])
                if len(P) > 6: strip(bm, P, N, 14, 9, off=5, taper=2)
    def hood_creases(bm):                                           # sharp faceted creases from the cowl toward the headlamps
        for sy in (1, -1):
            for (f0, y0), (f1, y1) in (((1250, 110), (520, 600)), ((1150, 60), (640, 330)), ((1330, 380), (1000, 690))):
                P, N = [], []
                for t in lin(0, 1, 26):
                    hp, hn = rays(bvh, [(L - (f0 + (f1 - f0) * t), sy * (y0 + (y1 - y0) * t), 2500)], (0, 0, -1))
                    if hp and hn[0].z > .45: P.append(hp[0]); N.append(hn[0])
                if len(P) > 6: strip(bm, P, N, 14, 7, off=2, taper=3)
    # hood creases off: the solid facets already carry these lines and the strips cut through them
    # addon_obj('Trim_Carbon2', (.03, .03, .035, 1), hood_creases)
    def gtri(bm, A, B, C, la, lb, lc, ray, n=6):                    # flat planar facet: plane through three lifted corner hits, pushed out until the body no longer pokes through
        H = []
        for pt in (A, B, C):
            o, d = ray(*pt); hp, hn = rays(bvh, [o], d)
            if not hp: return
            H.append((hp[0], hn[0]))
        P = [H[0][0] + H[0][1] * (4 + la), H[1][0] + H[1][1] * (4 + lb), H[2][0] + H[2][1] * (4 + lc)]
        nrm = (P[1] - P[0]).cross(P[2] - P[0]).normalized()
        if nrm.dot(H[0][1] + H[1][1] + H[2][1]) < 0: nrm = -nrm
        grid = {}
        shift = 0.0
        for i in range(n + 1):
            for j in range(n + 1 - i):
                a_, b_ = i / n, j / n; c_ = 1 - a_ - b_
                uv = (A[0] * a_ + B[0] * b_ + C[0] * c_, A[1] * a_ + B[1] * b_ + C[1] * c_)
                q = P[0] * a_ + P[1] * b_ + P[2] * c_
                o, d = ray(*uv); hp, hn = rays(bvh, [o], d)
                if hp: shift = max(shift, (hp[0] - q).dot(nrm) + 3)
                grid[(i, j)] = q
        V = {k: bm.verts.new(q + nrm * shift) for k, q in grid.items()}
        for i in range(n):
            for j in range(n - i):
                bm.faces.new([V[(i, j)], V[(i + 1, j)], V[(i, j + 1)]])
                if j < n - i - 1: bm.faces.new([V[(i + 1, j)], V[(i + 1, j + 1)], V[(i, j + 1)]])
        # skirt: close the gap under the lifted edge so the facet reads as a raised solid panel instead of a floating sliver
        per = [(i, 0) for i in range(n + 1)] + [(n - j, j) for j in range(1, n + 1)] + [(0, j) for j in range(n - 1, 0, -1)]
        cen = sum((V[k].co for k in per), Vector()) / len(per)
        low = {}
        for (i, j) in per:
            a_, b_ = i / n, j / n; c_ = 1 - a_ - b_
            uv = (A[0] * a_ + B[0] * b_ + C[0] * c_, A[1] * a_ + B[1] * b_ + C[1] * c_)
            o, d = ray(*uv); hp, hn = rays(bvh, [o], d)
            low[(i, j)] = bm.verts.new((hp[0] - hn[0] * 4) if hp else grid[(i, j)])
        for k in range(len(per)):
            p0, p1 = per[k], per[(k + 1) % len(per)]
            try: f = bm.faces.new([V[p0], V[p1], low[p1], low[p0]])
            except ValueError: continue
            if f.normal.dot(f.calc_center_median() - cen) < 0: f.normal_flip()
    def hood_facets(bm):
        for sy in (1, -1):
            ray = lambda f, y, sy=sy: ((L - f, sy * y, 2500), (0, 0, -1))
            gtri(bm, (1320, 70), (540, 300), (1050, 330), 48, 6, 36, ray)
            gtri(bm, (540, 300), (560, 640), (1050, 330), 6, 0, 36, ray)
            gtri(bm, (1050, 330), (560, 640), (1250, 640), 36, 0, 12, ray)
    # hood facets off: sharp planes by the A-pillar read as hooks (user feedback)
    # addon_obj('Body_HoodFacet', (.12, .12, .13, 1), hood_facets)
    def side_facets(bm):                                            # blade-like planes on the doors and flanks
        for sy in (1, -1):
            ray = lambda f, z, sy=sy: ((L - f, sy * 2500, z), (0, -sy, 0))
            gtri(bm, (1750, 330), (2600, 300), (2250, 660), 6, 6, 44, ray)
            gtri(bm, (1750, 330), (2250, 660), (1800, 720), 6, 44, 10, ray)
            gtri(bm, (2600, 300), (2650, 620), (2250, 660), 6, 30, 44, ray)
            # rear-flank facet off: fragmented plane over the rear side intake
    # side facets off: dark door planes behind the front wheels read as torn fragments (user feedback)
    # addon_obj('Body_SideFacet', (.12, .12, .13, 1), side_facets)
    def tail_facets(bm):                                            # angular planes across the rear face
        for sy in (1, -1):
            ray = lambda y, z, sy=sy: ((-900, sy * y, z), (1, 0, 0))
            gtri(bm, (60, 790), (690, 790), (330, 470), 40, 10, 2, ray)
            gtri(bm, (60, 790), (330, 470), (60, 430), 40, 2, 20, ray)
            gtri(bm, (690, 790), (760, 560), (330, 470), 10, 30, 2, ray)
    # addon_obj('Body_TailFacet', (.12, .12, .13, 1), tail_facets)      # covered the tail lamps (user feedback)
    pass
    def more_facets(bm):                                            # extra crisp planes: fenders, deck, sills, nose lip
        for sy in (1, -1):
            top = lambda f, y, sy=sy: ((L - f, sy * y, 2500), (0, 0, -1))
            side = lambda f, z, sy=sy: ((L - f, sy * 2500, z), (0, -sy, 0))
            front = lambda y, z, sy=sy: ((L + 900, sy * y, z), (-1, 0, 0))
            gtri(bm, (1330, 700), (700, 700), (1050, 960), 8, 8, 36, top)
            gtri(bm, (3400, 800), (4200, 780), (3800, 440), 6, 6, 30, top)
            gtri(bm, (4200, 780), (4250, 450), (3800, 440), 6, 6, 30, top)
            # nose-lip facets off: jagged spikes over the bumper
    # more facets off: leftover planes on fenders and deck (user feedback)
    # addon_obj('Body_MoreFacet', (.12, .12, .13, 1), more_facets)
    def canards(bm):                                                # angular winglets inside the front intakes
        for sy in (1, -1):
            for (A, B, C) in (((330, 235), (740, 250), (600, 400)), ((250, 215), (330, 215), (300, 290))):
                o = lambda y, z, sy=sy: ((L + 900, sy * y, z), (-1, 0, 0))
                gtri(bm, A, B, C, 70, 70, 100, o)
    # canards off: spiky winglets inside the intakes read as torn fragments (user feedback)
    # addon_obj('Trim_Canard', (.3, .31, .33, 1), canards)
    def plate(bm):                                                  # blank plate recess (no real plate)
        P, N = rays(bvh, [FR(y, 275) for y in lin(-175, 175, 14)], FRD)
        if len(P) > 3: strip(bm, P, N, 62, 5, off=1)
    addon_obj('Plate_Front', (.8, .8, .82, 1), plate)
    def side_blade(bm):                                             # carbon flap + angular frame of the side blade intake
        for sy in (1, -1):
            for (f0, z0), (f1, z1) in (((2740, 335), (3100, 285)), ((2790, 640), (2790, 340))):
                P, N = rays(bvh, [(L - (f0 + (f1 - f0) * t), sy * 2500, z0 + (z1 - z0) * t) for t in lin(0, 1, 16)], (0, -sy, 0))
                if len(P) > 3: strip(bm, P, N, 34, 20, off=-8, taper=3)
    # side blade flap off: it cut across the rear side intake and read as torn pieces (user feedback)
    # addon_obj('Trim_Carbon', (.04, .04, .045, 1), side_blade)
    def side_lime(bm):
        for sy in (1, -1):
            for (f0, z0), (f1, z1) in (((2720, 650), (2760, 330)), ((2700, 330), (3150, 250)), ((3110, 640), (3120, 300))):
                P, N = rays(bvh, [(L - (f0 + (f1 - f0) * t), sy * 2500, z0 + (z1 - z0) * t) for t in lin(0, 1, 20)], (0, -sy, 0))
                if len(P) > 3: P, N = sm(P, N); strip(bm, P, N, 10, 4, off=2, taper=2)
    # side lime strips off: they crossed the rear side intake (user feedback)
    # addon_obj('Lamp_AccentSide', (*ACCENT, 1), side_lime)
    # engine deck: twin buttress ridges + louvred centre vent (was a blank slab behind the cabin)
    def deck_ridges(bm):
        for sy in (1, -1):
            for yy, w, h in ((300, 30, 24), (345, 12, 14)):
                P, N = [], []
                for f in lin(3470, 4190, 34):
                    hp, hn = rays(bvh, [(L - f, sy * yy, 2500)], (0, 0, -1))
                    if hp and hn[0].z > .7: P.append(hp[0]); N.append(hn[0])
                if len(P) > 6: strip(bm, P, N, w, h, off=3, taper=4)
    # addon_obj('Trim_Carbon3', (.03, .03, .035, 1), deck_ridges)      # replaced by the engine window rails
    def deck_louvres(bm):
        for f in lin(3600, 4120, 12):
            P, N = [], []
            for y in lin(-250, 250, 26):
                hp, hn = rays(bvh, [(L - f, y, 2500)], (0, 0, -1))
                if hp and hn[0].z > .7: P.append(hp[0]); N.append(hn[0])
            if len(P) > 10: strip(bm, P, N, 22, 7, off=1, taper=3)
    # addon_obj('Trim_Mesh2', (.04, .04, .045, 1), deck_louvres)       # replaced by the glass engine window
    pass
    # fender flares: separate shells arching over each wheel (crest above the tyre, wall wrapping down in front/behind it)
    def flare(sy, wi):
        def fill(bm):
            fc, zc, ra = WHEELS[wi]; yo = (TRACK[wi] + (171 if wi == 0 else 213)) + 50; yin = 700
            span = ra * 1.35; NF, NA = 30, 12; rows = []
            for i in range(NF + 1):
                f = fc - span + 2 * span * i / NF; d = abs(f - fc) / span
                w = math.cos(math.pi / 2 * min(1, d)) ** 1.6
                hp, hn = rays(bvh, [(L - f, sy * 520, 2500)], (0, 0, -1))
                if not hp: rows.append(None); continue
                zin = hp[0].z - 8
                zcr = max(zin, zc + ra - 20) * w + zin * (1 - w) + 38 * w
                x = hp[0].x
                dd = abs(f - fc); zl = zc + math.sqrt(max(0, (ra + 12) ** 2 - dd ** 2)) if dd < ra + 12 else zc
                zl = zl * w + (zin - 6) * (1 - w)
                yy = yin + (yo - yin) * w
                row = []
                for k in range(NA + 1):
                    a = k / NA; row.append(bm.verts.new((x, sy * (yin + (yy - yin) * math.sin(math.pi / 2 * a) ** .8), zl + (zcr - zl) * math.cos(math.pi / 2 * a) ** .75)))
                rows.append(row)
            for r0, r1 in zip(rows, rows[1:]):
                if r0 and r1:
                    for k in range(NA): bm.faces.new((r0[k], r0[k + 1], r1[k + 1], r1[k]))
        return fill
    for sy, nm in ((1, 'L'), (-1, 'R')):
        for wi, nf in ((0, 'F'), (1, 'R')):
            pass  # flares off: addon_obj('Body_Fender' + nf + nm, (.12, .12, .13, 1), flare(sy, wi))
    def sill_lime(bm):                                              # one clean lime blade line along the sill (Figma): rises toward the rear intake
        for sy in (1, -1):
            for (f0, z0), (f1, z1) in (((1330, 250), (2700, 232)), ((2700, 232), (3330, 330))):
                P, N = rays(bvh, [(L - (f0 + (f1 - f0) * t), sy * 2500, z0 + (z1 - z0) * t) for t in lin(0, 1, 30)], (0, -sy, 0))
                if len(P) > 5: P, N = sm(P, N, 24); strip(bm, P, N, 13, 5, off=2, taper=2)
    addon_obj('Lamp_AccentSill', (*ACCENT, 1), sill_lime)
    def arch_rims(bm):                                              # dark carbon lip hugging the top of every wheel arch
        for fc, zc, ra in WHEELS:
            for sy in (1, -1):
                P, N = [], []
                for dg in lin(8, 172, 40):
                    t = math.radians(dg); R = ra + 34
                    hp, hn = rays(bvh, [(L - (fc + R * math.cos(t)), sy * 2500, zc + R * math.sin(t))], (0, -sy, 0))
                    if hp: P.append(hp[0]); N.append(hn[0])
                if len(P) > 8: P, N = sm(P, N, 6); strip(bm, P, N, 26, 14, off=-2, taper=3)
    # arch rim lip off: its ends flick into a hook over the front wheels (user feedback)
    # addon_obj('Trim_ArchRim', (.03, .03, .035, 1), arch_rims)
    def arch_lime(bm):
        for fc, zc, ra in WHEELS:
            for sy in (1, -1):
                P, N = [], []
                for dg in lin(25, 155, 34):
                    t = math.radians(dg); R = ra + 58
                    hp, hn = rays(bvh, [(L - (fc + R * math.cos(t)), sy * 2500, zc + R * math.sin(t))], (0, -sy, 0))
                    if hp: P.append(hp[0]); N.append(hn[0])
                if len(P) > 8: P, N = sm(P, N, 10); strip(bm, P, N, 7, 4, off=3, taper=3)
    # ================= TUNING (optional parts, separate objects Body_Opt_*/Trim_Opt_*/Lamp_Opt_*) =================
    def _box(bm, c, size):
        cx, cy, cz = size[0] / 2, size[1] / 2, size[2] / 2; vs = []
        for sx in (-1, 1):
            for sy_ in (-1, 1):
                for sz in (-1, 1): vs.append(bm.verts.new(Vector(c) + Vector((sx * cx, sy_ * cy, sz * cz))))
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): bm.faces.new([vs[i] for i in q])
    def o_wing(bm):                                                 # GT wing: swan-neck pylons, thick cambered blade, angular endplates
        fm, yu = 3950, 520; zs_ = []
        for sy in (1, -1):
            P, N = rays(bvh, [(L - fm, sy * yu, 2600)], (0, 0, -1))
            if not P: return
            zs_.append(P[0].z)
        z0 = max(zs_); zb = z0 + 215; fb0, fb1 = 3880, 4170; chord = fb1 - fb0; W = 700
        for sy in (1, -1):
            P, N = rays(bvh, [(L - fm, sy * yu, 2600)], (0, 0, -1))
            a = Vector((P[0].x, sy * yu, P[0].z - 8)); b = Vector((L - (fb0 + chord * .45), sy * yu, zb - 14))
            cyl(bm, a, Vector((a.x - 40, a.y, (a.z + b.z) / 2)), 14, seg=10); cyl(bm, Vector((a.x - 40, a.y, (a.z + b.z) / 2)), b, 14, seg=10)
        prof = [(0, 0), (.05, .05), (.25, .075), (.55, .06), (.85, .032), (1, .012), (.85, 0), (.5, .008), (.2, .012), (.04, .006)]
        rings = []
        for y in lin(-W, W, 25):
            cz = zb + 10 * (1 - (abs(y) / W) ** 2); rings.append([bm.verts.new((L - (fb0 + chord * t), y, cz + h * chord - (.045 * chord if h < .02 and t > .1 else 0))) for t, h in prof])
        m = len(prof)
        for A, B in zip(rings, rings[1:]):
            for k in range(m): bm.faces.new((A[k], A[(k + 1) % m], B[(k + 1) % m], B[k]))
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
        for sy in (1, -1):                                          # angular endplates (slanted slabs)
            y = sy * (W + 8); xs = [L - fb0 + 30, L - fb1 - 40]
            vs = [bm.verts.new((xs[0], y, zb - 30)), bm.verts.new((xs[1], y, zb - 70)), bm.verts.new((xs[1], y, zb + 150)), bm.verts.new((xs[0], y, zb + 60))]
            vs2 = [bm.verts.new((v.co.x, y + sy * 12, v.co.z)) for v in vs]
            bm.faces.new(vs); bm.faces.new(vs2[::-1])
            for i in range(4): bm.faces.new((vs[i], vs[(i + 1) % 4], vs2[(i + 1) % 4], vs2[i]))
    addon_obj('Body_Opt_Wing_1', (.04, .04, .045, 1), o_wing)
    def o_wing_lime(bm):
        fm = 3950; fb0, fb1 = 3880, 4170
        for sy in (1, -1):
            P, N = rays(bvh, [(L - fm, sy * 520, 2600)], (0, 0, -1))
            if not P: continue
            zb = max(rays(bvh, [(L - fm, s * 520, 2600)], (0, 0, -1))[0][0].z for s in (1, -1)) + 215
            vs = [bm.verts.new((L - fb0 + 31, sy * 721, zb + 4 + dz)) for dz in (0, 54)] + [bm.verts.new((L - fb1 - 41, sy * 721, zb - 66 + dz)) for dz in (0, 54)]
            bm.faces.new((vs[0], vs[1], vs[3], vs[2]))
    addon_obj('Lamp_Opt_WingLime', (*ACCENT, 1), o_wing_lime)
    def o_splitter(bm):                                             # wide stepped front splitter with dive-plane tips
        P, N = rays(bvh, [FR(y, 150) for y in lin(-900, 900, 56)], FRD)
        if len(P) > 6: strip(bm, P, [Vector((n.x, n.y * .15, 0)).normalized() for n in N], 30, 120, off=-14, taper=3)
        for sy in (1, -1):
            P, N = rays(bvh, [FR(sy * y, 245) for y in lin(480, 900, 20)], FRD)
            if len(P) > 4: strip(bm, P, [Vector((n.x, n.y * .2, 0)).normalized() for n in N], 22, 80, off=-10, taper=2)
    addon_obj('Trim_Opt_Splitter_1', (.04, .04, .045, 1), o_splitter)
    def o_split_lime(bm):
        P, N = rays(bvh, [FR(y, 150) for y in lin(-900, 900, 56)], FRD)
        if len(P) > 6: strip(bm, P, [Vector((n.x, n.y * .15, 0)).normalized() for n in N], 6, 126, off=6, taper=3)
    addon_obj('Lamp_Opt_SplitLime', (*ACCENT, 1), o_split_lime)
    def o_skirts(bm):                                               # deep side blades with a kicked-up front fin
        for sy in (1, -1):
            for fr in skirt_runs(1420, 3330, 60):
                P, N = rays(bvh, [(L - f, sy * 2500, 170) for f in fr], (0, -sy, 0))
                if len(P) > 3: strip(bm, P, N, 70, 70, off=-12, taper=3)
    addon_obj('Trim_Opt_Skirt_1', (.04, .04, .045, 1), o_skirts)
    def o_diffuser(bm):                                             # big rear blade + tall fins
        P, N = rays(bvh, [RR(y, 160) for y in lin(-800, 800, 48)], RRD)
        if len(P) > 6: strip(bm, P, N, 30, 110, off=-14, taper=3)
        for y in (-640, -520, -150, 150, 520, 640):
            P, N = rays(bvh, [RR(y, z) for z in lin(170, 335, 8)], RRD)
            if len(P) > 2: strip(bm, P, N, 9, 95, off=-6)
    addon_obj('Trim_Opt_Diffuser_1', (.04, .04, .045, 1), o_diffuser)
    def o_scoop(bm):                                                # angular hood scoop with forward-facing mouth
        f0, f1, hw, h = 1000, 1380, 150, 95
        def top(f, y):
            hp, hn = rays(bvh, [(L - f, y, 2500)], (0, 0, -1)); return hp[0] if hp else None
        F = [top(f0, y) for y in (-hw, hw)]; R = [top(f1, y) for y in (-hw, hw)]
        if None in F or None in R: return
        a = [bm.verts.new(p + Vector((0, 0, 4))) for p in F]; b = [bm.verts.new(p + Vector((0, 0, h))) for p in F]
        c = [bm.verts.new(p + Vector((0, 0, 4))) for p in R]; d = [bm.verts.new(p + Vector((0, 0, 14))) for p in R]
        bm.faces.new((a[0], a[1], b[1], b[0])); bm.faces.new((b[0], b[1], d[1], d[0]))
        bm.faces.new((a[0], b[0], d[0], c[0])); bm.faces.new((a[1], c[1], d[1], b[1]))
    addon_obj('Body_Opt_Scoop_1', (.04, .04, .045, 1), o_scoop)
    # ---- body-conforming shells (armour kit + vinyl livery): a grid of rays onto the body, offset along the normal, walled to the body ----
    def inpoly(pt, poly):
        x, y = pt; c = False
        for i in range(len(poly)):
            x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        return c
    def shell(bm, ray, us, vs, inside, off, wall=True):
        G = {}
        for i, u in enumerate(us):
            for j, v in enumerate(vs):
                o, d = ray(u, v); d = Vector(d).normalized()
                loc, nor, idx, _ = bvh.ray_cast(Vector(o), d)
                if loc is not None:
                    if nor.dot(d) > 0: nor = -nor
                    G[i, j] = (loc, nor)
        cells = set()
        for i in range(len(us) - 1):
            for j in range(len(vs) - 1):
                if all(k in G for k in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))) and inside((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2): cells.add((i, j))
        V = {}
        def vt(k):
            if k not in V:
                p, n = G[k]; V[k] = (bm.verts.new(p + n * off), bm.verts.new(p + n * .5))
            return V[k]
        for (i, j) in cells:
            a, b, c, d = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
            bm.faces.new([vt(k)[0] for k in (a, b, c, d)])
            if wall:
                for nb, (p, q) in (((i, j - 1), (a, b)), ((i + 1, j), (b, c)), ((i, j + 1), (c, d)), ((i - 1, j), (d, a))):
                    if nb not in cells: bm.faces.new((vt(p)[0], vt(q)[0], vt(q)[1], vt(p)[1]))
    def shellp(bm, ray, poly, step, off, wall=True, sm_it=0):
        """polygon-bounded shell: grid nodes outside the polygon snap to its nearest edge, so the outline stays crisp (no staircase)"""
        xs = [q[0] for q in poly]; ys = [q[1] for q in poly]
        us = lin(min(xs), max(xs), max(3, int((max(xs) - min(xs)) / step))); vs = lin(min(ys), max(ys), max(3, int((max(ys) - min(ys)) / step)))
        def snap(pt):
            if inpoly(pt, poly): return pt
            best, bd = pt, 1e18
            for i in range(len(poly)):
                a = Vector(poly[i]); b = Vector(poly[(i + 1) % len(poly)]); ab = b - a; t = max(0, min(1, (Vector(pt) - a).dot(ab) / ab.length_squared)); c = a + ab * t
                dd = (c - Vector(pt)).length
                if dd < bd: bd, best = dd, (c.x, c.y)
            return best
        G = {}
        for i, u in enumerate(us):
            for j, v in enumerate(vs):
                q = snap((u, v)); o, d = ray(q[0], q[1]); d = Vector(d).normalized()
                loc, nor, idx, _ = bvh.ray_cast(Vector(o), d)
                if loc is not None:
                    if nor.dot(d) > 0: nor = -nor
                    G[i, j] = (loc, nor)
        S = dict(G)
        for _ in range(sm_it):                                       # relax the offset surface so it floats over the body creases as one clean panel
            S2 = {}
            for (i, j), (pp, n) in S.items():
                nb = [S[k] for k in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)) if k in S]
                if nb: S2[i, j] = ((pp * 2 + sum((q[0] for q in nb), Vector())) / (2 + len(nb)), ((n * 2 + sum((q[1] for q in nb), Vector())) / (2 + len(nb))).normalized())
                else: S2[i, j] = (pp, n)
            S = S2
        cells = set()
        for i in range(len(us) - 1):
            for j in range(len(vs) - 1):
                ks = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
                if all(k in G for k in ks) and (inpoly(((us[i] + us[i + 1]) / 2, (vs[j] + vs[j + 1]) / 2), poly) or any(inpoly((us[k[0]], vs[k[1]]), poly) for k in ks)): cells.add((i, j))
        V = {}
        def vt(k):
            if k not in V:
                pp, n = S[k]; V[k] = (bm.verts.new(pp + n * off), bm.verts.new(G[k][0] + G[k][1] * .5))
            return V[k]
        for (i, j) in cells:
            a, b, c, d = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
            bm.faces.new([vt(k)[0] for k in (a, b, c, d)])
            if wall:
                for nb, (p_, q_) in (((i, j - 1), (a, b)), ((i + 1, j), (b, c)), ((i, j + 1), (c, d)), ((i - 1, j), (d, a))):
                    if nb not in cells: bm.faces.new((vt(p_)[0], vt(q_)[0], vt(q_)[1], vt(p_)[1]))
    def pill(cu, cv, ru, rv, n=32, e=4.0):                          # superellipse: long rounded panel, clean ends
        out = []
        for k in range(n):
            a = 2 * math.pi * k / n; cs, sn = math.cos(a), math.sin(a)
            out.append((cu + ru * math.copysign(abs(cs) ** (2 / e), cs), cv + rv * math.copysign(abs(sn) ** (2 / e), sn)))
        return out
    def circ(cu, cv, ru, rv, n=28): return [(cu + ru * math.cos(2 * math.pi * k / n), cv + rv * math.sin(2 * math.pi * k / n)) for k in range(n)]
    SIDE = lambda sy: (lambda f, z: ((L - f, sy * 2500, z), (0, -sy, 0)))
    TOP = lambda f, y: ((L - f, y, 2500), (0, 0, -1))
    FRONT = lambda y, z: ((L + 900, y, z), (-1, 0, 0))
    REAR = lambda y, z: ((-900, y, z), (1, 0, 0))
    def o_armor(bm):                                                # door + sill shields: faceted shells that follow the flanks (no slabs)
        for sy in (1, -1):
            shellp(bm, SIDE(sy), [(1500, 165), (2680, 165), (2760, 215), (2660, 262), (1620, 262), (1470, 222)], 22, 9, sm_it=4)   # flat sill armour
            for k in range(3):                                                                          # three thin slats on the lower door
                o = 150 * k
                shellp(bm, SIDE(sy), [(1700 + o, 285), (1790 + o, 285), (1880 + o, 345), (1790 + o, 345)], 14, 8)
    addon_obj('Trim_Opt_ArmorSide_1', (.06, .06, .065, 1), o_armor)
    def o_armor_front(bm):                                          # chevron brow bar following the nose
        shellp(bm, FRONT, [(-700, 150), (700, 150), (660, 178), (-660, 178)], 14, 26, sm_it=4)
    addon_obj('Trim_Opt_ArmorFront_1', (.06, .06, .065, 1), o_armor_front)
    def o_armor_roof(bm):                                           # roof spine rib
        shellp(bm, TOP, [(1700, -170), (2350, -220), (2400, 0), (2350, 220), (1700, 170), (1650, 0)], 24, 22, sm_it=10)
    addon_obj('Trim_Opt_ArmorRoof_1', (.06, .06, .065, 1), o_armor_roof)
    def o_armor_rear(bm):
        shellp(bm, REAR, [(-420, 470), (420, 470), (380, 530), (200, 575), (-200, 575), (-380, 530)], 22, 14, sm_it=4)
    addon_obj('Trim_Opt_ArmorRear_1', (.06, .06, .065, 1), o_armor_rear)
    def o_fender(bm):                                               # fender-top guards
        for sy in (1, -1):
            for fc in (3745,):                                        # front wheels stay fully open
                shellp(bm, lambda f, y, sy=sy: TOP(f, sy * y), pill(fc, 905, 360, 75, e=5.0), 24, 12, sm_it=10)   # slim fender guard
    addon_obj('Trim_Opt_ArmorFender_1', (.06, .06, .065, 1), o_fender)
    # ---- vinyl livery: racing stripes, side wedge + roundel, spray-paint scribbles (separate Decal_* objects) ----
    def d_stripe(bm):
        for lo, hi in ((-25, 1330), (1900, 3370)):                        # hood stripes now run right to the nose; ends rounded + smoothed so they do not butt into the seam
            for sg in (1, -1): shellp(bm, TOP, [(lo + 40, sg * 42), (lo, sg * 60), (lo, sg * 130), (lo + 40, sg * 148), (hi - 30, sg * 148), (hi, sg * 135), (hi, sg * 55), (hi - 30, sg * 42)], 18, 7, wall=False, sm_it=6)
    addon_obj('Decal_Stripe', (.9, .9, .9, 1), d_stripe)
    def d_side(bm):
        for sy in (1, -1):
            shellp(bm, SIDE(sy), [(1560, 330), (2700, 373), (2700, 396), (1560, 353)], 22, 7, wall=False)
            shellp(bm, SIDE(sy), [(1560, 380), (2700, 424), (2700, 439), (1560, 395)], 22, 7, wall=False)
    addon_obj('Decal_Side', (.9, .9, .9, 1), d_side)
    def d_graf(bm):
        import random
        rnd = random.Random(7); strokes = []
        for k in range(6):
            f0, z0 = rnd.uniform(3500, 3800), rnd.uniform(400, 620); pts = []
            for t in range(40): pts.append((f0 + 130 * math.sin(t * .35 + k) + t * 6, z0 + 60 * math.sin(t * .7 + k * 2) + t * 1.5 * (-1) ** k))
            strokes.append(pts)
        for sy in (1, -1):
            shell(bm, SIDE(sy), lin(3400, 4150, 230), lin(350, 700, 130), lambda u, v: any((u - a) ** 2 + (v - b) ** 2 < 9 ** 2 for s_ in strokes for a, b in s_), 7, wall=False)
    addon_obj('Decal_Graffiti', (.9, .9, .9, 1), d_graf)
    # ---- shark teeth: two rows of triangular teeth in the front intake (upper hangs from the top lip, lower rises from the splitter) with a lime LED band between
    def teeth(bm):
        for zb, dirn in ((392, -1), (186, 1)):
            for y in range(-820, 821, 72):
                if abs(y) < 60: continue
                P0, N0 = rays(bvh, [FR(y - 26, zb), FR(y + 26, zb), FR(y, zb + dirn * 46)], FRD)
                if len(P0) < 3: continue
                a, b, t = P0[0] + N0[0] * 4, P0[1] + N0[1] * 4, P0[2] + N0[2] * 26
                m = (a + b) / 2 + N0[2] * 14
                v = [bm.verts.new(p) for p in (a, b, t, m)]
                for tri in ((0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 2, 1)): bm.faces.new([v[k] for k in tri])
    addon_obj('Trim_Teeth', (.86, .88, .9, 1), teeth)
    def teeth_band(bm):
        P, N = rays(bvh, [FR(y, 289) for y in lin(-880, 880, 70)], FRD)
        if len(P) > 6: strip(bm, P, N, 9, 6, off=3, taper=2)
    addon_obj('Lamp_AccentTeeth', (*ACCENT, 1), teeth_band)
    # ---- SHARK style: dorsal fin on the deck, gill slits behind the front wheels, white belly counter-shading ----
    def fin(bm):
        prof = [(3180, 930), (3300, 1000), (3650, 1130), (3980, 1215), (3930, 1090), (4060, 905), (3800, 905), (3500, 905)]   # (f, z) swept-back dorsal blade
        for th in (14, -14):
            pass
        vs0 = [bm.verts.new((L - f, 14, z)) for f, z in prof]; vs1 = [bm.verts.new((L - f, -14, z)) for f, z in prof]
        bm.faces.new(vs0); bm.faces.new(list(reversed(vs1)))
        n = len(prof)
        for i in range(n): bm.faces.new((vs0[i], vs0[(i + 1) % n], vs1[(i + 1) % n], vs1[i]))
    addon_obj('Body_Shark_Fin', (.1, .15, .22, 1), fin)
    def gills(bm):
        for sy in (1, -1):
            for k in range(4):
                o = 70 * k
                shellp(bm, SIDE(sy), [(1330 + o, 380 + 10 * k), (1372 + o, 380 + 10 * k), (1452 + o, 640 - 8 * k), (1410 + o, 640 - 8 * k)], 10, 3, wall=False)
    addon_obj('Trim_Gills', (.01, .01, .012, 1), gills)
    def belly(bm):
        for sy in (1, -1):
            shellp(bm, SIDE(sy), [(1380, 210), (2710, 210), (2710, 318), (2600, 330), (1900, 300), (1380, 335)], 22, 2.2, wall=False)
    addon_obj('Decal_Belly', (.9, .9, .9, 1), belly)
    # ---- side intake: bright bezel, slanted vanes, one light line along the top
    def side_line(bm, pts, w, h, off, n=20):
        for sy in (1, -1):
            for (f0, z0), (f1, z1) in zip(pts, pts[1:]):
                P, N = rays(bvh, [(L - (f0 + (f1 - f0) * t), sy * 2500, z0 + (z1 - z0) * t) for t in lin(0, 1, n)], (0, -sy, 0))
                if len(P) > 3: strip(bm, P, N, w, h, off=off, taper=1)
    def intake_bezel(bm): side_line(bm, [(2752, 300), (3092, 312), (3100, 632), (2766, 622), (2752, 300)], 20, 14, 6)
    addon_obj('Chrome_IntakeBezel', (.8, .82, .85, 1), intake_bezel)
    def intake_vanes(bm):
        for z in (340, 415, 490, 565): side_line(bm, [(2790, z), (3062, z + 26)], 16, 46, 2)
    addon_obj('Trim_IntakeVanes', (.05, .05, .055, 1), intake_vanes)
    def intake_led(bm): side_line(bm, [(2778, 604), (3078, 612)], 9, 8, 20)
    addon_obj('Lamp_AccentIntake', (*ACCENT, 1), intake_led)
    # ---- headlamps: dark surround, three lens blocks under the blade, second thin light line
    def nose_line(bm, pts, w, h, off):
        for sy in (1, -1):
            for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
                P, N = rays(bvh, [FR(sy * (y0 + (y1 - y0) * t), z0 + (z1 - z0) * t) for t in lin(0, 1, 18)], FRD)
                if len(P) > 3: strip(bm, P, N, w, h, off=off, taper=1)
    def lamp_surround(bm): nose_line(bm, [(300, 540), (745, 628), (752, 556), (560, 520), (300, 494), (300, 540)], 16, 14, 1)
    addon_obj('Trim_LampSurround', (.02, .02, .025, 1), lamp_surround)
    def lamp_cells(bm):
        for y in (430, 510, 590):
            zc = 516 + (y - 300) * .2 - 18
            nose_line(bm, [(y - 24, zc), (y + 24, zc + 10)], 24, 16, 2)
    addon_obj('Lamp_LensCells', (1, 1, 1, 1), lamp_cells)
    def lamp_line2(bm): nose_line(bm, [(350, 510), (600, 540), (728, 566)], 8, 6, 8)
    addon_obj('Lamp_LED2', (1, 1, 1, 1), lamp_line2)
    # ---- engine window: V engine bay under a ribbed glass cover with solid side rails
    def engine_bay(bm):
        shellp(bm, TOP, [(3420, -250), (4080, -215), (4080, 215), (3420, 250)], 24, 5, wall=False)
    addon_obj('Trim_EngineBay', (.015, .015, .018, 1), engine_bay)
    def engine_heads(bm):
        for sg in (1, -1):
            for k in range(5):
                o = 122 * k
                shellp(bm, TOP, [(3470 + o, sg * 55), (3560 + o, sg * 55), (3560 + o, sg * 185), (3470 + o, sg * 185)], 16, 30)
    addon_obj('Chrome_EngineHeads', (.75, .76, .8, 1), engine_heads)
    def top_line(bm, f0, y0, f1, y1, w, h, off, n=30):
        P, N = [], []
        for t in lin(0, 1, n):
            hp, hn = rays(bvh, [(L - (f0 + (f1 - f0) * t), y0 + (y1 - y0) * t, 2500)], (0, 0, -1))
            if hp and hn[0].z > .6: P.append(hp[0]); N.append(hn[0])
        if len(P) > 3: strip(bm, P, N, w, h, off=off, taper=1)
    def engine_glass(bm):
        shellp(bm, TOP, [(3400, -275), (4100, -232), (4100, 232), (3400, 275)], 24, 56, wall=False)
    addon_obj('Glass_Engine', (.1, .14, .18, 1), engine_glass)
    def glass_ribs(bm):
        for f in lin(3500, 4000, 5): top_line(bm, f, -250 + (f - 3400) * .06, f, 250 - (f - 3400) * .06, 14, 6, 56)
    addon_obj('Glass_EngineRibs', (.2, .26, .32, 1), glass_ribs)
    gm = bpy.data.materials.get('g_Glass')
    if gm:
        for nm in ('Glass_Engine', 'Glass_EngineRibs'): bpy.data.objects[nm].data.materials[0] = gm
    def engine_rails(bm):
        for sg in (1, -1): top_line(bm, 3390, sg * 292, 4110, sg * 248, 44, 66, 0)
        top_line(bm, 3390, -292, 3390, 292, 36, 66, 0)
        top_line(bm, 4110, -248, 4110, 248, 36, 66, 0)
    addon_obj('Body_EngineRails', (.1, .15, .22, 1), engine_rails)
    # ---- tail lamps: dark housing, four lit blades, two round lenses
    def rear_line(bm, pts, w, h, off):
        for sy in (1, -1):
            for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
                P, N = rays(bvh, [((-900, sy * (y0 + (y1 - y0) * t), z0 + (z1 - z0) * t), (1, 0, 0))[0] for t in lin(0, 1, 16)], (1, 0, 0))
                if len(P) > 3: strip(bm, P, N, w, h, off=off, taper=1)
    def tail_housing(bm): rear_line(bm, [(520, 500), (770, 520), (790, 720), (560, 700), (520, 500)], 18, 16, 2)
    addon_obj('Trim_TailHousing', (.02, .02, .025, 1), tail_housing)
    def tail_blades(bm):
        for k, z in enumerate((545, 590, 635, 680)): rear_line(bm, [(570 + 10 * k, z), (740 + 8 * k, z + 14)], 18, 14, 4)
    addon_obj('Lamp_RearBlades', (1, .05, .05, 1), tail_blades)
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name not in ('Z1Body',) and not o.name.startswith(('Wheel_', 'Caliper_')):
            bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()
            if o.name in ('Body_WheelGuard', 'Body_Mirror', 'Chrome_Exhaust', 'Trim_MirrorStalk', 'Int_Wheel', 'Trim_Wing', 'Lamp_Proj'):
                for p in o.data.polygons: p.use_smooth = True
