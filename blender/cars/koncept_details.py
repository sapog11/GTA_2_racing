
# ---------------- Koncept Z details (ray-cast onto the finished body) ----------------
from mathutils.bvhtree import BVHTree
ACCENT = (.55, .95, .05)          # lime accent lines (old Koncept Z identity)
def build_details_kz():
    bvh = BVHTree.FromObject(bpy.data.objects['KZBody'], bpy.context.evaluated_depsgraph_get())
    FR = lambda y, z: (L + 900, y, z); FRD = (-1, 0, 0)
    _me = bpy.data.objects['KZBody'].data; _mn = [m.name for m in _me.materials]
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
    def box(bm, c, size, tilt=0.0, bevel=0):
        r = bmesh.ops.create_cube(bm, size=1.0)['verts']
        M = mathutils.Matrix.Translation(Vector(c)) @ mathutils.Matrix.Rotation(math.radians(tilt), 4, 'Y') @ mathutils.Matrix.Diagonal((*size, 1))
        bmesh.ops.transform(bm, matrix=M, verts=r)
        if bevel:
            es = list({e for v in r for e in v.link_edges})
    # headlamp LED: a thin bright line along the top of each lamp slit + an L-shaped DRL blade down the outer end
    def led(bm):
        for sy in (1, -1):
            P, N = rays(bvh, [FR(sy * y, 538) for y in lin(470, 930, 24)], FRD)
            if len(P) > 3: strip(bm, P, N, 7, 4, off=-1, taper=2)
    addon_obj('Lamp_LED', (1, 1, 1, 1), led)
    # intake meshes: horizontal blades inside the recessed intakes (front centre, front corners)
    def mesh_front(bm):
        for z in range(190, 400, 26):
            for P, N in rays_in([FR(y, z) for y in lin(-960, 960, 96)], FRD, ('g_GrilleLow', 'g_GrilleSide')):
                strip(bm, P, N, 6, 16, off=0)
    addon_obj('Trim_Mesh', (.05, .05, .055, 1), mesh_front)
    def mesh_side(bm):
        for sy in (1, -1):
            for z in range(300, 640, 30):
                for P, N in rays_in([(L - f, sy * 2500, z) for f in lin(2760, 3080, 24)], (0, -sy, 0), ('g_GrilleSide',)):
                    strip(bm, P, N, 7, 14, off=0)
    addon_obj('Trim_MeshSide', (.05, .05, .055, 1), mesh_side)
    # carbon splitter blade and side skirts, each with a lime accent line on the edge
    def carbon(bm):
        P, N = rays(bvh, [FR(y, 150) for y in lin(-940, 940, 48)], FRD)
        if len(P) > 3: strip(bm, P, N, 26, 45, off=-8, taper=3)
        for sy in (1, -1):
            P, N = rays(bvh, [(L - f, sy * 2500, 150) for f in lin(1420, 3330, 40)], (0, -sy, 0))
            if len(P) > 3: strip(bm, P, N, 34, 30, off=-6, taper=3)
        for y in (-470, -260, 260, 470):                         # diffuser fins
            P, N = rays(bvh, [RR(y, z) for z in lin(160, 315, 8)], RRD)
            if len(P) > 2: strip(bm, P, N, 7, 40, off=-4)
    addon_obj('Trim_Carbon', (.03, .03, .035, 1), carbon)
    def accent(bm):
        P, N = rays(bvh, [FR(y, 170) for y in lin(-900, 900, 48)], FRD)
        if len(P) > 3: strip(bm, P, N, 5, 3, off=36, taper=3)
        for sy in (1, -1):
            P, N = rays(bvh, [(L - f, sy * 2500, 168) for f in lin(1440, 3310, 40)], (0, -sy, 0))
            if len(P) > 3: strip(bm, P, N, 5, 3, off=24, taper=3)
        P, N = rays(bvh, [RR(y, 335) for y in lin(-820, 820, 40)], RRD)
        if len(P) > 3: strip(bm, P, N, 5, 3, off=1, taper=3)
    addon_obj('Lamp_Accent', (*ACCENT, 1), accent)
    # rear light bar LED and centre twin exhaust
    def rled(bm):
        P, N = rays(bvh, [RR(y, 828) for y in lin(-900, 900, 60)], RRD)
        if len(P) > 3: strip(bm, P, N, 8, 4, off=-1, taper=2)
    addon_obj('Lamp_RearLED', (1, .05, .05, 1), rled)
    def exhaust(bm):
        for y in (-95, 95):
            P, N = rays(bvh, [RR(y, 250)], RRD)
            if P: cyl(bm, P[0] + Vector((-25, 0, 0)), P[0] + Vector((60, 0, 0)), 46, seg=24, cap=False); cyl(bm, P[0] + Vector((-24, 0, 0)), P[0] + Vector((60, 0, 0)), 41, seg=24, cap=False)
    addon_obj('Chrome_Exhaust', (.8, .8, .82, 1), exhaust)
    def exhole(bm):
        for y in (-95, 95):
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
    def seats(bm):
        for sy in (1, -1):
            y = sy * 360
            box(bm, (L - 2350, y, 330), (480, 470, 110), 0, 30)
            box(bm, (L - 2640, y, 650), (120, 470, 620), 26, 35)
            box(bm, (L - 2560, y + sy * 210, 430), (520, 60, 180), 0, 20)      # bolsters
    addon_obj('Int_Seats', (.05, .05, .055, 1), seats)
    def dash(bm):
        box(bm, (L - 1520, 0, 760), (360, 1500, 130), -10, 30)
        box(bm, (L - 1680, 0, 560), (180, 1400, 260), 0, 25)
        box(bm, (L - 2000, 0, 360), (700, 260, 200), 0, 25)
    addon_obj('Int_Dash', (.03, .03, .03, 1), dash)
    def steer(bm):
        c = Vector((L - 1860, 360, 780)); ax = Vector((-math.cos(math.radians(22)), 0, math.sin(math.radians(22))))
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
        ob = bpy.data.objects['KZBody']; me = ob.data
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
    def to2(p, ax): return mathutils.Vector((p.x, p.z)) if ax == 'y' else mathutils.Vector((p.y, p.z))
    def windows(seal):
        def fill(bm):
            for pts, n in glass_loops():
                ax = 'y' if abs(n.y) > max(abs(n.x), abs(n.z)) else 'x'
                sg = 1 if (n.y if ax == 'y' else n.x) > 0 else -1
                P2 = [to2(p, ax) for p in pts]
                simp = dp(P2 + [P2[0]], 6)[:-1]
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
                    r = 55 if ax == 'y' else 70
                    t = min(r * math.tan(turn / 2), d1.length * .45, d2.length * .45)
                    A2, B2 = Pc - d1n * t, Pc + d2n * t
                    arc = [A2 + (Pc - A2) * (2 * u * (1 - u)) * 1.0 + (B2 - A2) * (u * u) * 1.0 - (Pc - A2) * (2 * u * (1 - u)) * 0 for u in ()]
                    arc = [(1 - u) ** 2 * A2 + 2 * u * (1 - u) * Pc + u * u * B2 for u in [k / 8 for k in range(9)]]
                    if not seal:                            # corner fill: fan from the sharp corner over the arc
                        hit = lambda q: rays(bvh, [((q.x, sg * 2500, q.y) if ax == 'y' else (sg * 9000, q.x, q.y))], ((0, -sg, 0) if ax == 'y' else (-sg, 0, 0)))
                        Pc3 = hit(Pc + (Pc - (A2 + B2) / 2).normalized() * 6); arc3 = [hit(q) for q in arc]
                        if Pc3[0] and all(h[0] for h in arc3):
                            c = bm.verts.new(Pc3[0][0] + Pc3[1][0] * 1.2)
                            av = [bm.verts.new(h[0][0] + h[1][0] * 1.2) for h in arc3]
                            for k in range(8): bm.faces.new((c, av[k], av[k + 1]))
                    out += arc
                if seal and len(out) > 4:
                    # inset 6 mm toward the glass centre, then cast onto the body
                    cen = sum(out, mathutils.Vector((0, 0))) / len(out)
                    ins = [q + (cen - q).normalized() * 6 for q in out]
                    o3 = [((q.x, sg * 2500, q.y) if ax == 'y' else (sg * 9000, q.x, q.y)) for q in ins]
                    PP, NN = rays(bvh, o3, ((0, -sg, 0) if ax == 'y' else (-sg, 0, 0)))
                    if len(PP) == len(ins): strip(bm, PP, NN, 14, 1.6, off=.3, closed=True)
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
        for sy in (1, -1):                                        # end plates
            for yy in (w['span'] - 2,):
                c = Vector((L - w['f'] - w['chord'] / 2, sy * (yy + 4), w['z'] - 30))
                box(bm, c, (w['chord'] + 40, 8, 150), 0, 3)
            P, N = rays(bvh, [(L - w['f'] - 40, sy * w['py'], 2500)], (0, 0, -1))   # swan-neck pylon from the deck up to the wing
            if P:
                b = P[0]; top = Vector((L - w['f'] - 60, sy * w['py'], w['z'] + 10))
                pts = [b + (top - b) * t + Vector((-60 * math.sin(math.pi * t), 0, 0)) for t in lin(0, 1, 8)]
                strip(bm, pts, [Vector((1, 0, 0))] * len(pts), 14, 90, off=-45)
    addon_obj('Trim_Wing', (.03, .03, .035, 1), wing)
    # rear lamp end blades: vertical red LED down each tail corner
    def rblade(bm):
        for sy in (1, -1):
            P, N = rays(bvh, [RR(sy * 905, z) for z in lin(825, 640, 10)], RRD)
            if len(P) > 3: strip(bm, P, N, 9, 4, off=-1, taper=2)
    addon_obj('Lamp_RearLED2', (1, .05, .05, 1), rblade)
    # headlamp projectors: three small lenses inside each slit
    def proj(bm):
        for sy in (1, -1):
            for y in (560, 660, 760):
                P, N = rays(bvh, [FR(sy * y, 515)], FRD)
                if P: cyl(bm, P[0] - N[0] * 6, P[0] + N[0] * 1, 15, seg=16)
    addon_obj('Lamp_Proj', (.9, .92, .95, 1), proj)
    for o in bpy.data.objects:
        if o.type == 'MESH' and o.name not in ('KZBody',) and not o.name.startswith(('Wheel_', 'Caliper_')):
            bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()
            if o.name in ('Body_Mirror', 'Chrome_Exhaust', 'Trim_MirrorStalk', 'Int_Wheel', 'Trim_Wing', 'Lamp_Proj'):
                for p in o.data.polygons: p.use_smooth = True
