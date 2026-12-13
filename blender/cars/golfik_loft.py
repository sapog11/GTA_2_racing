# Golfik body from scratch: loft of blueprint sections (mm). f = distance from front, X = 4149 - f.
import bpy, bmesh, math
from mathutils import Vector
L = 4149.0
for _o in [o for o in bpy.data.objects if o.type == 'MESH']: bpy.data.objects.remove(_o, do_unlink=True)

_PC = {}
def interp(tab, t):
    """monotone cubic (PCHIP) through the table: C1-smooth, no overshoot, flat runs stay flat.
    (smoothstep per segment gave zero slope at every key -> waves in reflections)"""
    key = id(tab)
    if key not in _PC or _PC[key][0] != len(tab):
        ks = sorted(tab); ys = [tab[k] for k in ks]; n = len(ks)
        h = [ks[i + 1] - ks[i] for i in range(n - 1)]; dl = [(ys[i + 1] - ys[i]) / h[i] for i in range(n - 1)]
        m = [0.0] * n
        m[0], m[-1] = dl[0], dl[-1]
        for i in range(1, n - 1):
            if dl[i - 1] * dl[i] <= 0: m[i] = 0.0
            else:
                w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]
                m[i] = (w1 + w2) / (w1 / dl[i - 1] + w2 / dl[i])
        _PC[key] = (len(tab), ks, ys, m)
    _, ks, ys, m = _PC[key]
    if t <= ks[0]: return ys[0]
    if t >= ks[-1]: return ys[-1]
    lo, hi = 0, len(ks) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if ks[mid] <= t: lo = mid
        else: hi = mid
    hh = ks[hi] - ks[lo]; u = (t - ks[lo]) / hh
    h00 = 2 * u ** 3 - 3 * u ** 2 + 1; h10 = u ** 3 - 2 * u ** 2 + u; h01 = -2 * u ** 3 + 3 * u ** 2; h11 = u ** 3 - u ** 2
    return h00 * ys[lo] + h10 * hh * m[lo] + h01 * ys[hi] + h11 * hh * m[hi]

# --- blueprint data (golfik.md section A) ---
WPLAN = {0: 0, 5: 349, 25: 459, 50: 579, 75: 645, 100: 691, 125: 725, 150: 744, 200: 760, 250: 779, 300: 796, 400: 814, 500: 847, 600: 860, 800: 866, 1000: 866, 1200: 860,
         1400: 854, 1600: 858, 1800: 862, 2000: 866, 2400: 866, 2800: 862, 3000: 858, 3200: 874, 3400: 874,
         3600: 866, 3800: 817, 4000: 747, 4062: 700, 4133: 500, 4138: 300, 4149: 0}
ZT = {0: 790, 60: 800, 150: 815, 250: 826, 700: 925, 1150: 1004, 1550: 1215, 1950: 1392,
      2300: 1440, 2700: 1454, 3200: 1440, 3600: 1408, 3700: 1365, 3880: 1205, 4050: 1021, 4100: 975, 4149: 950}
ZS_BASE = {0: 230, 60: 190, 120: 172, 200: 165, 480: 152, 1300: 152, 3000: 158, 3700: 217, 3800: 250, 3900: 260, 4000: 285, 4100: 300, 4149: 330}
BELT = {0: 600, 250: 735, 1150: 935, 1600: 900, 2650: 905, 3520: 960, 4050: 960, 4149: 940}
# top edge (roof edge / hood edge): (half width, height)
TOPW = {250: 690, 1150: 714, 1950: 545, 2300: 552, 2700: 552, 3200: 540, 3700: 505, 4050: 640, 4149: 600}   # roof edge measured at z~1420
TOPZ = {250: 805, 1150: 982, 1950: 1388, 2700: 1404, 3700: 1335, 4050: 990, 4149: 940}
WHEELS = [(895, 362), (3400, 362)]; RARCH = 360          # tyre R 343: arch 17 mm off the tread
TUMBLE = {300: .93, 400: .955, 500: .985, 600: 1.0, 700: .99, 800: .962, 900: .922, 1000: .875}

def zs(f):
    z = interp(ZS_BASE, f)
    for wf, wz in WHEELS:
        d = abs(f - wf)
        if d < RARCH: z = max(z, wz + math.sqrt(RARCH * RARCH - d * d))
    return z

def cr(p0, p1, p2, p3, t):
    t2, t3 = t * t, t * t * t
    return tuple(.5 * ((2 * p1[k]) + (-p0[k] + p2[k]) * t + (2 * p0[k] - 5 * p1[k] + 4 * p2[k] - p3[k]) * t2 +
                       (-p0[k] + 3 * p1[k] - 3 * p2[k] + p3[k]) * t3) for k in range(2))

def resample(pts, n):
    d = [0]
    for a, b in zip(pts, pts[1:]): d.append(d[-1] + math.dist(a, b))
    out = []
    for i in range(n + 1):
        s = d[-1] * i / n; j = 1
        while j < len(d) - 1 and d[j] < s: j += 1
        u = 0 if d[j] == d[j - 1] else (s - d[j - 1]) / (d[j] - d[j - 1])
        a, b = pts[j - 1], pts[j]; out.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    return out

NSEG = (6, 6, 6, 9)
JC0 = NSEG[0] + NSEG[1]  # A-B lower side, B-C upper side, C-D greenhouse, D-E crown

def section(f):
    """half-section (y,z) list from bottom-outer to top-centre; fixed vertex count; loops at belt & top edge."""
    fe = min(max(f, 250), 4050)
    W = interp(WPLAN, fe); s = 864.0
    zb = zs(fe); zt = interp(ZT, fe); zbelt = interp(BELT, fe)
    wt, zte = interp(TOPW, fe), interp(TOPZ, fe)
    zmax = max(600, zb + 70)
    if zmax > zbelt - 60: zmax = (zb + zbelt) / 2
    A = (W * interp(TUMBLE, max(zb, 300)) / 1.0 * .985, zb)
    B = (W, zmax)
    C = (W * interp(TUMBLE, min(zbelt, 1000)) * .995, zbelt)
    D = (wt, zte)
    if zbelt > zte - 25: C = (max(C[0], wt + 30), min(zbelt, zte - 25))
    zt = max(zt, zte + 12 + .04 * wt)       # crown must stand above its edge (else the windshield/roof sags = concave)
    E = (0, zt)
    crown = [(wt * (1 - u), zt - (zt - zte) * (1 - u) ** 2.2) for u in (.25, .5, .75)]
    # greenhouse bows OUT (barrel): measured on the reference, width fraction 0.15/0.32/0.57/0.83 at height 0.21/0.43/0.64/0.85
    G = (C[0] - .36 * (C[0] - D[0]), C[1] + .5 * (D[1] - C[1])) if D[1] - C[1] > 120 else (C[0] * .42 + D[0] * .58, C[1] * .3 + D[1] * .7)   # hood shoulder: convex, z rises monotonically
    ctrl = [A, B, C, G, D] + crown + [E]
    ext = [(A[0], A[1] - 50)] + ctrl + [(-crown[-1][0], crown[-1][1])]
    dense = []; owner = []
    for i in range(1, len(ext) - 2):
        for k in range(12):
            dense.append(cr(ext[i - 1], ext[i], ext[i + 1], ext[i + 2], k / 12)); owner.append(i - 1)
    dense.append(E); owner.append(len(ctrl) - 1)
    # split dense polyline at control indices 1(B),2(C),3(D)
    idx = [0, 12, 24, 48, len(dense) - 1]
    out = []
    for si in range(4):
        seg = resample(dense[idx[si]:idx[si + 1] + 1], NSEG[si])
        out += seg if si == 0 else seg[1:]
    for j in range(JC0 + 1, len(out)):      # from the belt up, height never drops: no grooves along hood / roof edge
        if out[j][1] < out[j - 1][1]: out[j] = (out[j][0], out[j - 1][1] + .01)
    # front / rear nose: scale section down
    if f < 250 or f > 4050:
        if f < 250:
            p = interp(WPLAN, f) / interp(WPLAN, 250); zt2 = interp(ZT, f); zb2 = interp(ZS_BASE, f)
        else:
            p = interp(WPLAN, f) / interp(WPLAN, 4050); zt2 = interp(ZT, f); zb2 = interp(ZS_BASE, f)
        jb, jd = NSEG[0], NSEG[0] + NSEG[1] + NSEG[2]
        z0, zB, zD, zE = out[0][1], out[jb][1], out[jd][1], out[-1][1]
        zDt = zt2 - (21 if f < 250 else 0.3 * (zt2 - 600))
        def mz(j, z):
            if j <= jb: return zb2 + (z - z0) / (zB - z0) * (600 - zb2)
            if j <= jd: return 600 + (z - zB) / (zD - zB) * (zDt - 600)
            return zDt + (z - zD) / (zE - zD) * (zt2 - zDt)
        out = [(y * p, mz(j, z)) for j, (y, z) in enumerate(out)]
    return out

FA, FB = 250, 4050                 # loft range; nose and tail are separate grid caps
ST = [f for f in sorted(set([250, 330, 420, 480, 500, 520, 560, 620, 700, 800, 895,
                 990, 1070, 1150, 1230, 1270, 1290, 1310, 1360, 1440, 1520, 1577, 1650, 1800, 1950, 2100, 2300,
                 2500, 2610, 2643, 2690, 2750, 2900, 2990, 3005, 3025, 3060, 3120, 3200, 3300, 3400, 3520, 3600, 3680, 3770,
                 3790, 3810, 3880, 3960, 4050])) if FA <= f <= FB]
JC = NSEG[0] + NSEG[1]; JD = JC + NSEG[2]; JE = JD + NSEG[3]; JB = NSEG[0]
COLORS = {'Body': (.55, .56, .58, 1), 'Glass': (.55, .75, .9, 1), 'Body_Door': (.95, .6, .1, 1),
          'Body_Fender': (.2, .7, .25, 1), 'Body_Quarter': (.2, .45, .85, 1), 'Body_Roof': (.95, .85, .2, 1),
          'Body_Hood': (.6, .25, .8, 1), 'Body_Hatch': (.2, .8, .8, 1), 'Body_BumperF': (.85, .15, .15, 1),
          'Body_BumperR': (.85, .2, .65, 1), 'Body_Front': (.55, .35, .2, 1), 'Trim_Sill': (.15, .15, .15, 1),
          'Lamp_Front': (.95, .95, .8, 1), 'Grille': (.08, .08, .1, 1), 'GrilleLow': (.08, .08, .1, 1),
          'Fog': (.85, .85, .7, 1), 'Lamp_Rear': (.8, .05, .05, 1), 'Lamp_RearRev': (.95, .95, .95, 1),
          'Plate_Rear': (.97, .97, .97, 1), 'Trim_Pillar': (.03, .03, .03, 1), 'GrilleSide': (.08, .08, .1, 1), 'Trim_Diffuser': (.04, .04, .045, 1)}
PN = list(COLORS)

def panel(fa, fb, j):
    fm = (fa + fb) / 2
    if JC <= j < JD - 1 and (1600 <= fm <= 2610 or 2690 <= fm <= 3520): return 'Glass'
    if j == JD - 1 and 1600 <= fm <= 3520: return 'Body_Roof'          # roof rail above the side glass
    if fm > 3760 and JB + 1 <= j <= JB + 3: return 'Lamp_Rear'          # tail lamp wraps round the corner
    if JC <= j < JD and 2610 < fm < 2690: return 'Trim_Pillar'
    if JC <= j < JD and 1300 <= fm < 1600: return 'Trim_Pillar'     # black mirror triangle ahead of the door glass
    if JD <= j and (1160 <= fm <= 1940 or 3720 <= fm <= 4040): return 'Glass'
    if fm < 480 and j < JB: return 'Body_BumperF'
    if fm > 3790 and j < JB: return 'Body_BumperR'
    if j >= JD:
        if fm < 1160: return 'Body_Hood'
        if fm < 3720: return 'Body_Roof'
        return 'Body_Hatch'
    if fm < 1577:
        if fm >= 1160 and j >= JC: return 'Body'          # A-pillar
        return 'Body_Fender'
    if fm < 2643: return 'Trim_Sill' if j < 1 else 'Body_Door'
    return 'Trim_Sill' if (j < 1 and fm < 3010) else 'Body_Quarter'

NOSE_ROLL, NOSE_PLAN = 70, 14
FINV = sorted((v, k) for k, v in WPLAN.items() if k <= 250)       # half width -> distance from nose
def nose_depth(y, z, ymax):
    """how far (mm) the nose surface sits ahead of station FA at half-width y, height z"""
    yy = y / ymax * interp(WPLAN, FA)
    f = interp({v: k for v, k in FINV}, yy)
    d = FA - f
    k = (d / FA) ** 1.5
    r = d - k * (max(0, z - 480) * .46 + max(0, 330 - z) * .55)
    # round the hood's leading edge: upper rows roll back (reference centre line: z 712 @ f 100, 790 @ 200, 830 @ 300)
    if z > 650: r -= NOSE_ROLL * min(1, (z - 650) / 160) ** 1.6 * (0.55 + 0.45 * k)
    # soften the nose in plan toward the top: middle of the width pulls back a little
    u = min(1, y / ymax)
    if z > 560: r -= NOSE_PLAN * min(1, (z - 560) / 240) * (u * u) * (1 - u) * 4
    return max(r, 12 if z > 700 else 0)
def tail_depth(y, z, ymax):
    u = min(1, y / ymax)
    # bumper shelf: the bumper stands ~80 mm proud of the hatch, step at z 600..660 (measured), hatch face above
    if z <= 600: dmax = 99
    elif z <= 660: dmax = 99 - (z - 600) / 60 * 77
    else: dmax = max(6, 22 - (z - 660) * .03)
    if z < 330: dmax -= (330 - z) * .3
    return dmax * (1 - u ** 2.5)

NCOL = NSEG[3]                     # cap columns per half = crown segments, so the crown edge matches
# column positions as fraction of the half width (outer -> centre); seams land on lamp / grille edges
CAPF = {True: [0, .055, .2, .34, .478, .511, .62, .745, .875, 1],      # front: lamp |y| 410..717, grille |y| < 386
        False: [0, .07, .2, .33, .45, .49, .62, .745, .875, 1]}           # rear: lamp |y| > ~400
def cap_part(front, j, k):
    if front:
        if j < JB:
            if 1 <= j <= 2 and k >= 4: return 'GrilleLow'          # centre intake z ~236..382, |y| < 400
            if 1 <= j <= 2 and 1 <= k <= 3: return 'GrilleSide'    # side intakes with round fogs
            return 'Body_BumperF'
        if j < JC:
            if 1 <= k <= 3: return 'Lamp_Front'                    # lamp band z 600..735, |y| 400..725
            if k >= 5: return 'Grille'                             # thin grille between the lamps
            return 'Body_Front'
        return 'Body_Hood'                                         # hood comes down to the lamps
    if j < JB:
        if j == 0: return 'Trim_Diffuser'                          # dark lower valance under the rear bumper
        if 2 <= j <= 3 and 5 <= k: return 'Plate_Rear'
        return 'Body_BumperR'
    if JB + 1 <= j <= JB + 2 and k <= 1: return 'Lamp_Rear'        # wedge tail lamp: lower part to the corner
    if j == JB + 3 and k <= 3: return 'Lamp_Rear'                  # upper arm reaching in toward the centre
    if j == JB + 1 and k == 1: return 'Lamp_RearRev'
    return 'Body_Quarter' if k < 1 else 'Body_Hatch'

def cap(bm, sec_verts, sec, front, tags):
    """grid cap: rows 0..JD as horizontal spans (outer point -> centre), then a strip up to the crown edge"""
    rows = []
    ymax = max(y for y, z in sec)
    for j in range(JD + 1):
        y0, z0 = sec[j]
        r = [sec_verts[j]]
        for k in range(1, NCOL + 1):
            y = y0 * (1 - CAPF[front][k])
            d = nose_depth(y, z0, ymax) if front else tail_depth(y, z0, ymax)
            x = (L - FA + d) if front else (L - FB - d)
            r.append(bm.verts.new((x, y, z0)))
        rows.append(r)
    crown = sec_verts[JD:]          # D ... E, NCOL+1 verts, already in the loft
    for j in range(JD):
        a, b = rows[j], rows[j + 1]
        for k in range(NCOL):
            q = (a[k], a[k + 1], b[k + 1], b[k]) if front else (a[k], b[k], b[k + 1], a[k + 1])
            f = bm.faces.new(q)
            t = cap_part(front, j, k)
            tags.append((f, t))
    a, b = rows[JD], crown            # top strip: hood front / hatch top
    for k in range(NCOL):
        q = (a[k], a[k + 1], b[k + 1], b[k]) if not front else (a[k], b[k], b[k + 1], a[k + 1])
        if a[k] is b[k] or a[k + 1] is b[k + 1]:
            vs = [v for v in dict.fromkeys(q)]
            if len(vs) < 3: continue
            f = bm.faces.new(vs)
        else: f = bm.faces.new(q)
        tags.append((f, 'Body_Hood' if front else 'Body_Hatch'))

def skew(f, j):
    """C-pillar: the station-3520 column leans forward toward the roof, so the quarter glass gets a curved rear edge (no cell steps)"""
    w = (f - 3300) / 220 if 3300 <= f <= 3520 else ((3700 - f) / 180 if 3520 < f <= 3700 else 0)
    if j < JC: return 0
    t = min(1, (j - JC) / (JD - 1 - JC)) ** 1.7
    if j > JD - 1: t *= max(0, 1 - (j - JD + 1) / (JE - JD + 1))
    return 140 * t * w

def build(name='GolfBody'):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    lay = bm.faces.layers.int.new('pn')   # layer first: adding it later invalidates face refs
    rows, secs, tags = [], [], []
    for f in ST:
        sec = section(f); secs.append(sec)
        rows.append([bm.verts.new((L - f + skew(f, j), y, z)) for j, (y, z) in enumerate(sec)])
    for i, (a, b) in enumerate(zip(rows, rows[1:])):
        for j in range(len(a) - 1):
            tags.append((bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])), panel(ST[i], ST[i + 1], j)))
    cap(bm, rows[0], secs[0], True, tags)
    cap(bm, rows[-1], secs[-1], False, tags)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for v in bm.verts:
        if abs(v.co.y) < .5: v.co.y = 0
    for f, t in tags: f[lay] = PN.index(t)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.get(name)
    if ob: bpy.data.objects.remove(ob, do_unlink=True)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new('mir', 'MIRROR'); m.use_axis = (False, True, False); m.use_clip = True; m.use_mirror_merge = True; m.merge_threshold = 1
    s = ob.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 2
    ob.scale = (.001, .001, .001)
    for p in me.polygons: p.use_smooth = True
    return ob

def paint(ob):
    me = ob.data
    for n in PN:
        mat = bpy.data.materials.get('g_' + n) or bpy.data.materials.new('g_' + n)
        mat.diffuse_color = COLORS[n]
        if mat.name not in [m.name for m in me.materials if m]: me.materials.append(mat)
    idx = {m.name: i for i, m in enumerate(me.materials)}
    pn = me.attributes['pn'].data
    for p in me.polygons: p.material_index = idx['g_' + PN[pn[p.index].value]]

for n in ('Cube',):
    o = bpy.data.objects.get(n)
    if o: bpy.data.objects.remove(o, do_unlink=True)
paint(build())

def wheels():
    for n in [o.name for o in bpy.data.objects if o.name.startswith('RefWheel')]: bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    for i,(wf,wz) in enumerate(WHEELS):
        for sy in (1,-1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.343, depth=.22, location=((L-wf)/1000, sy*.745, wz/1000), rotation=(math.pi/2,0,0))
            o=bpy.context.object; o.name='RefWheel'; o.color=(.05,.05,.05,1)
            m=bpy.data.materials.get('g_Tyre') or bpy.data.materials.new('g_Tyre'); m.diffuse_color=(.04,.04,.04,1); o.data.materials.append(m)

def finish(ob, gap=4.0):
    """apply mirror+subsurf, then open panel gaps: every part inset along its border, rim -> Trim_Gap"""
    bpy.context.view_layer.objects.active = ob
    for m in list(ob.modifiers):
        if m.type == 'SUBSURF': m.levels = 1
        bpy.ops.object.modifier_apply(modifier=m.name)
    me = ob.data
    gm = bpy.data.materials.get('g_Trim_Gap') or bpy.data.materials.new('g_Trim_Gap'); gm.diffuse_color = (.02, .02, .02, 1)
    if 'g_Trim_Gap' not in [m.name for m in me.materials]: me.materials.append(gm)
    gi = [m.name for m in me.materials].index('g_Trim_Gap')
    bm = bmesh.new(); bm.from_mesh(me)
    mats = sorted(set(f.material_index for f in bm.faces))
    for mi in mats:
        name = me.materials[mi].name
        if name in ('g_Trim_Gap', 'g_Tyre'): continue
        reg = [f for f in bm.faces if f.material_index == mi]
        glass = name == 'g_Glass'
        dep = {'g_Grille': -24, 'g_GrilleLow': -30, 'g_GrilleSide': -22, 'g_Fog': -12, 'g_Lamp_Front': -16, 'g_Lamp_Rear': 5, 'g_Lamp_RearRev': -2, 'g_Plate_Rear': -2}.get(name, -9 if glass else -3)
        r = bmesh.ops.inset_region(bm, faces=reg, thickness=(10 if glass else gap), depth=dep,
                                   use_boundary=False, use_even_offset=False)  # even offset explodes at triangle/pole corners
        for f in r['faces']: f.material_index = gi
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True


# ---------------- add-ons: grille slats, honeycomb, wheels ----------------
def nose_x(y, z):
    ym = interp(WPLAN, FA) * 1.0
    return L - FA + nose_depth(abs(y), z, ym)

def conformed_bar(bm, y0, y1, z, h, d, back, step=20):
    """horizontal bar following the nose surface: front face 'back' mm behind the surface, depth d, height h"""
    n = max(2, int(abs(y1 - y0) / step))
    ring = []
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n
        xf = nose_x(y, z) - back
        ring.append([bm.verts.new((xf, y, z - h / 2)), bm.verts.new((xf, y, z + h / 2)),
                     bm.verts.new((xf - d, y, z + h / 2)), bm.verts.new((xf - d, y, z - h / 2))])
    for a, b in zip(ring, ring[1:]):
        for k in range(4):
            bm.faces.new((a[k], b[k], b[(k + 1) % 4], a[(k + 1) % 4]))
    bm.faces.new(ring[0][::-1]); bm.faces.new(ring[-1])

def addon_obj(name, color, fill):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); fill(bm); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.get(name)
    if ob: bpy.data.objects.remove(ob, do_unlink=True)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.get('g_' + name) or bpy.data.materials.new('g_' + name); mat.diffuse_color = color
    me.materials.append(mat); ob.scale = (.001, .001, .001)
    for p in me.polygons: p.use_smooth = False
    return ob

GRILLE = dict(y=372, z0=612, z1=726, bars=3, bar_h=13, bar_d=16, back=14)     # upper grille slats (mm)
LOWER = dict(y=385, z0=246, z1=372, cell=30, wall=4, back=16)                  # lower intake honeycomb
def slats(bm):
    g = GRILLE
    for i in range(g['bars']):
        z = g['z0'] + (g['z1'] - g['z0']) * (i + .5) / g['bars']
        conformed_bar(bm, -g['y'], g['y'], z, g['bar_h'], g['bar_d'], g['back'])
    for yv in (-130, 130):                                   # two vertical struts
        for zz in range(g['z0'], g['z1'], 10):
            pass
def honeycomb(bm):
    c = LOWER; z = c['z0'] + c['cell'] / 2; row = 0
    while z < c['z1']:                                       # staggered short bars read as a mesh at game distance
        conformed_bar(bm, -c['y'], c['y'], z, c['wall'], 10, c['back'], step=30)
        z += c['cell'] * .5; row += 1
    y = -c['y']
    while y <= c['y']:
        for zz in range(int(c['z0']), int(c['z1']), 8):
            pass
        y += c['cell']
addon_obj('Trim_GrilleSlats', (.75, .75, .78, 1), slats)
addon_obj('Trim_Honeycomb', (.75, .75, .78, 1), honeycomb)

RIM = dict(spokes=15, r_hub=78, r_lip=252, r_face=232, face_y=104, hub_y=88, w_hub=26, w_rim=15, thick=20,
           pcd=50, lugs=5, lug_r=9, cap_r=34, disc=(82, 150, 22), cal=dict(r0=118, r1=168, ang=(100, 160), y=(2, 52)))
def revolve(bm, prof, N, mi, off=0.0):
    rings = [[bm.verts.new((r * math.cos(2 * math.pi * (i + off) / N), y, r * math.sin(2 * math.pi * (i + off) / N))) for r, y in prof] for i in range(N)]
    for i in range(N):
        A, B = rings[i], rings[(i + 1) % N]
        for j in range(len(prof) - 1):
            f = bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])); f.material_index = mi
def rim_mesh(name, so):
    """clean procedural 17-inch multi-spoke rim in mm, axle along y, outer face toward so*y"""
    R = RIM; me = bpy.data.meshes.new(name); bm = bmesh.new()
    mats = ['Rim_Alloy', 'Rim_Barrel', 'Brake_Disc', 'Lug_Chrome']
    for n, c in zip(mats, ((.75, .76, .78, 1), (.35, .35, .37, 1), (.25, .25, .26, 1), (.85, .85, .87, 1))):
        m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.diffuse_color = c; me.materials.append(m)
    Y = lambda y: y * so
    revolve(bm, [(r, Y(y)) for r, y in ((226, 70), (233, 100), (241, 110), (250, 112), (254, 104), (253, 92), (246, 86))], 72, 0)      # outer lip
    revolve(bm, [(r, Y(y)) for r, y in ((246, 86), (238, 60), (236, -90), (246, -104), (252, -110))], 72, 1)                            # barrel
    revolve(bm, [(r, Y(y)) for r, y in ((40, R['hub_y'] + 16), (R['r_hub'] - 8, R['hub_y'] + 10), (R['r_hub'], R['hub_y'] + 2), (R['r_hub'] + 2, R['hub_y'] - 18), (60, R['hub_y'] - 22))], 48, 0)  # hub disc
    revolve(bm, [(r, Y(y)) for r, y in ((0, R['hub_y'] + 26), (R['cap_r'] * .6, R['hub_y'] + 24), (R['cap_r'], R['hub_y'] + 18), (R['cap_r'] + 2, R['hub_y'] + 12))], 32, 3)  # centre cap
    for sk in range(R['spokes']):                                                                       # spokes: dished, tapered, rounded section
        a0 = 2 * math.pi * sk / R['spokes']; rings = []
        for i in range(9):
            t = i / 8; r = R['r_hub'] - 6 + (R['r_face'] - R['r_hub'] + 10) * t
            w = R['w_hub'] + (R['w_rim'] - R['w_hub']) * t; yf = R['hub_y'] + 6 + (R['face_y'] - R['hub_y'] - 6) * t ** .8
            sec = [(-w / 2, yf - R['thick']), (-w / 2, yf - 5), (-w * .3, yf), (w * .3, yf), (w / 2, yf - 5), (w / 2, yf - R['thick'])]
            ca, sa = math.cos(a0), math.sin(a0)
            rings.append([bm.verts.new((r * ca - u * sa, Y(y), r * sa + u * ca)) for u, y in sec])
        for A, B in zip(rings, rings[1:]):
            for k in range(5):
                f = bm.faces.new((A[k], A[k + 1], B[k + 1], B[k])); f.material_index = 0
    for lk in range(R['lugs']):                                                                        # lug bolts (hex heads)
        a0 = 2 * math.pi * lk / R['lugs'] + .3; cx, cz = R['pcd'] * math.cos(a0), R['pcd'] * math.sin(a0)
        prof = [(0, R['hub_y'] + 22), (R['lug_r'] * .7, R['hub_y'] + 21), (R['lug_r'], R['hub_y'] + 17), (R['lug_r'], R['hub_y'] + 8)]
        rings = [[bm.verts.new((cx + r * math.cos(2 * math.pi * i / 6), Y(y), cz + r * math.sin(2 * math.pi * i / 6))) for r, y in prof] for i in range(6)]
        for i in range(6):
            A, B = rings[i], rings[(i + 1) % 6]
            for j in range(len(prof) - 1):
                f = bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])); f.material_index = 3
    d0, d1, dt = R['disc']                                                                             # brake disc
    revolve(bm, [(r, Y(y)) for r, y in ((d0, 30), (d1, 30), (d1, 30 - dt), (d0, 30 - dt), (d0, 30))], 48, 2)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return me
def caliper_mesh(name, so, front):
    c = RIM['cal']; me = bpy.data.meshes.new(name); bm = bmesh.new()
    m = bpy.data.materials.get('Brake_Caliper') or bpy.data.materials.new('Brake_Caliper'); m.diffuse_color = (.55, .04, .04, 1); me.materials.append(m)
    a0, a1 = [math.radians(x if front else 180 - x) for x in c['ang']]
    prof = [(c['r0'], c['y'][0]), (c['r1'], c['y'][0]), (c['r1'], c['y'][1]), (c['r0'], c['y'][1])]
    rings = []
    for i in range(9):
        a = a0 + (a1 - a0) * i / 8
        rings.append([bm.verts.new((r * math.cos(a), y * so, r * math.sin(a))) for r, y in prof])
    for A, B in zip(rings, rings[1:]):
        for k in range(4): bm.faces.new((A[k], A[(k + 1) % 4], B[(k + 1) % 4], B[k]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1][::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return me
def wheels():
    for n in [o.name for o in bpy.data.objects if o.name.startswith(('RefWheel', 'Wheel_', 'Caliper_'))]:
        bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    for front in (True, False):
        for left in (True, False):
            tag = ('F' if front else 'R') + ('L' if left else 'R'); so = 1 if left else -1
            wf = WHEELS[0][0] if front else WHEELS[1][0]
            ob = bpy.data.objects.new('Wheel_' + tag, rim_mesh('Wheel_' + tag, so)); bpy.context.scene.collection.objects.link(ob)
            ob.location = ((L - wf) / 1000, so * .745, .362); ob.scale = (.001, .001, .001)
            make_tyre(ob)
            cb = bpy.data.objects.new('Caliper_' + tag, caliper_mesh('Caliper_' + tag, so, front)); bpy.context.scene.collection.objects.link(cb)
            cb.location = ob.location; cb.scale = ob.scale

TYRE = dict(rim_cut=400, R=343, w=120, N=144, grooves=(-40, 0, 40), gw=11, gd=8, sipe_every=3, sipe_d=6, protector=(288, 300, 3))
def tyre_profile():
    """half-section (r, y) of the tyre in mm, inner bead -> tread -> outer bead; grooves cut into the tread"""
    T = TYRE; R = T['R']
    side = [(252, 112), (262, 118), (275, 121), (T['protector'][0], 122), (294, 122 + T['protector'][2]), (T['protector'][1], 122), (318, 119), (331, 112), (339, 100), (342, 88)]
    tread_y = [86, 62]
    for g in sorted(T['grooves'], reverse=True):
        tread_y += [g + T['gw'] / 2 + 1, g + T['gw'] / 2, g - T['gw'] / 2, g - T['gw'] / 2 - 1]
    tread_y += [-62, -86]
    tread = []
    for y in tread_y:
        ing = any(abs(y - g) <= T['gw'] / 2 + .01 for g in T['grooves'])
        tread.append((R - (T['gd'] if ing else 0), y))
    return [(r, -y) for r, y in side] + tread + [(r, y) for r, y in reversed(side)]
def make_tyre(ob):
    me = ob.data; s = ob.scale[0] * 1000.0; T = TYRE
    bm = bmesh.new(); bm.from_mesh(me)
    cut = [f for f in bm.faces if all(math.hypot(v.co.x, v.co.z) * s > T['rim_cut'] for v in f.verts)]
    bmesh.ops.delete(bm, geom=cut, context='FACES')
    mat = bpy.data.materials.get('Tyre_Rubber') or bpy.data.materials.new('Tyre_Rubber'); mat.diffuse_color = (.02, .02, .02, 1)
    if 'Tyre_Rubber' not in [m.name for m in me.materials if m]: me.materials.append(mat)
    mi = [m.name for m in me.materials].index('Tyre_Rubber')
    prof = tyre_profile(); N = T['N']; rings = []
    for i in range(N):
        a = 2 * math.pi * i / N; sipe = i % T['sipe_every'] == 0
        ring = []
        for r, y in prof:
            if sipe and 62 <= abs(y) <= 90 and r > 338: r -= T['sipe_d']            # lateral grooves on the shoulder blocks
            ring.append(bm.verts.new((r * math.cos(a) / s, y / s, r * math.sin(a) / s)))
        rings.append(ring)
    for i in range(N):
        A, B = rings[i], rings[(i + 1) % N]
        for j in range(len(prof) - 1):
            f = bm.faces.new((A[j], A[j + 1], B[j + 1], B[j])); f.material_index = mi; f.smooth = False
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
wheels()

# ---------------- add-ons 2: rear lamps (conformed rounded plates), mirrors, door handles ----------------
SEC_FB = None
def tail_x(y, z):
    global SEC_FB
    if SEC_FB is None: SEC_FB = section(FB)
    ym = max(p[0] for p in SEC_FB)
    return L - FB - tail_depth(abs(y), z, ym)

def side_y(f, z):
    """body half-width at station f, height z (on the side, below the roof edge)"""
    sec = section(f)
    pts = sec[:JD + 1]
    for (y0, z0), (y1, z1) in zip(pts, pts[1:]):
        if min(z0, z1) <= z <= max(z0, z1) and z1 != z0:
            return y0 + (y1 - y0) * (z - z0) / (z1 - z0)
    return pts[-1][0] if z > pts[-1][1] else pts[0][0]

def rrect(y0, y1, z0, z1, r, n=6):
    pts = []
    for cy, cz, a0 in ((y1 - r, z1 - r, 0), (y0 + r, z1 - r, 90), (y0 + r, z0 + r, 180), (y1 - r, z0 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n); pts.append((cy + r * math.cos(a), cz + r * math.sin(a)))
    return pts
def circle(cy, cz, r, n=28): return [(cy + r * math.cos(2 * math.pi * i / n), cz + r * math.sin(2 * math.pi * i / n)) for i in range(n)]

def plate(bm, outline, surf, out, thick, rings=4, hole=None):
    """plate conformed to a surface: surf(y,z)->point, out(y,z)->outward unit offset vector; front at +out mm, back at out-thick"""
    cy = sum(p[0] for p in outline) / len(outline); cz = sum(p[1] for p in outline) / len(outline)
    def P(y, z, o):
        b = surf(y, z); n = outv(y, z); return bm.verts.new(b + n * o)
    layers = []
    ts = [1 - i / rings for i in range(rings)] if hole is None else None
    if hole is None:
        loops = [[(cy + (y - cy) * t, cz + (z - cz) * t) for y, z in outline] for t in ts]
    else:
        loops = [outline, hole]
    front = [[P(y, z, out) for y, z in lp] for lp in loops]
    back = [P(y, z, out - thick) for y, z in loops[0]]
    for a, b in zip(front, front[1:]):
        for i in range(len(a)):
            bm.faces.new((a[i], a[(i + 1) % len(a)], b[(i + 1) % len(b)], b[i]))
    if hole is None:
        c = P(cy, cz, out); last = front[-1]
        for i in range(len(last)): bm.faces.new((last[i], last[(i + 1) % len(last)], c))
    a = front[0]
    for i in range(len(a)):
        bm.faces.new((back[i], back[(i + 1) % len(a)], a[(i + 1) % len(a)], a[i]))
    if hole is not None:
        hb = [P(y, z, out - thick) for y, z in loops[1]]; h = front[1]
        for i in range(len(h)): bm.faces.new((h[i], h[(i + 1) % len(h)], hb[(i + 1) % len(h)], hb[i]))

import mathutils
def tail_surf(y, z): return mathutils.Vector((tail_x(y, z), y, z))
outv = lambda y, z: mathutils.Vector((-1, 0, 0))

RLAMP = dict(y0=380, y1=648, z0=720, z1=900, r=46)                      # rear lamp, rounded rectangle (mm)
RCIRC = [(572, 818, 50), (452, 818, 45)]                                # inner circles (y, z, r)
RREV = dict(y0=400, y1=628, z0=732, z1=764, r=14)                       # reverse-light strip
def rear_lamps(kind):
    def fill(bm):
        for sy in (1, -1):
            if kind == 'frame':
                pts = [(sy * y, z) for y, z in rrect(RLAMP['y0'] - 14, RLAMP['y1'] + 14, RLAMP['z0'] - 14, RLAMP['z1'] + 14, RLAMP['r'] + 12)]
                plate(bm, pts, tail_surf, 5.5, 8)
            elif kind == 'red':
                pts = [(sy * y, z) for y, z in rrect(RLAMP['y0'], RLAMP['y1'], RLAMP['z0'], RLAMP['z1'], RLAMP['r'])]
                plate(bm, pts, tail_surf, 7, 9)
            elif kind == 'dark':
                for cy, cz, r in RCIRC: plate(bm, [(sy * y, z) for y, z in circle(cy, cz, r)], tail_surf, 8.5, 2)
            elif kind == 'ring':
                for cy, cz, r in RCIRC:
                    plate(bm, [(sy * y, z) for y, z in circle(cy, cz, r + 7)], tail_surf, 9, 2.5,
                          hole=[(sy * y, z) for y, z in circle(cy, cz, r)])
            elif kind == 'rev':
                plate(bm, [(sy * y, z) for y, z in rrect(RREV['y0'], RREV['y1'], RREV['z0'], RREV['z1'], RREV['r'])], tail_surf, 8.5, 2)
    return fill

HANDLE = dict(f0=2415, f1=2600, z=858, h=36, out=14, r=12)               # door pull handle: bar 185 x 36, 14 mm proud              # door pull handle (mm)
def handle_bar(bm):
    """Golf-IV pull handle: body-coloured bar standing 14 mm proud, pill section, lock cylinder at the front end"""
    H = HANDLE; N = 16; M = 20
    for sy in (1, -1):
        rings = []
        for i in range(M + 1):
            t = i / M; f = H['f0'] + (H['f1'] - H['f0']) * t
            e = math.sqrt(max(0.0, 1 - (2 * t - 1) ** 8))                     # rounded ends
            hh = H['h'] / 2 * max(.25, e); dd = H['out'] * max(.15, e)
            ring = []
            for k in range(N):
                a_ = 2 * math.pi * k / N; c, s_ = math.cos(a_), math.sin(a_)
                z = H['z'] + hh * math.copysign(abs(s_) ** .6, s_)
                o = 1 + dd * (.5 + .5 * math.copysign(abs(c) ** .6, c))      # 1 mm (back) .. out (front face)
                ring.append(bm.verts.new((L - f, sy * (side_y(f, z) + o), z)))
            rings.append(ring)
        for i in range(M):
            for k in range(N):
                q = (rings[i][k], rings[i][(k + 1) % N], rings[i + 1][(k + 1) % N], rings[i + 1][k])
                bm.faces.new(q if sy > 0 else q[::-1])
        for r_, rev in ((rings[0], True), (rings[-1], False)):
            c = bm.verts.new(sum((v.co for v in r_), Vector()) / N)
            for k in range(N):
                q = (r_[k], r_[(k + 1) % N], c); bm.faces.new(q[::-1] if rev == (sy > 0) else q)
def handle_pocket(bm):
    """dark finger recess behind the bar (slightly bigger, flush with the door)"""
    H = HANDLE
    for sy in (1, -1):
        def surf(f, z): return mathutils.Vector((L - f, sy * side_y(f, z), z))
        global outv
        old = outv; outv = lambda f, z: mathutils.Vector((0, sy, 0))
        plate(bm, rrect(H['f0'] + 10, H['f1'] - 10, H['z'] - H['h'] / 2 - 6, H['z'] + H['h'] / 2 + 4, 16), surf, .4, 1)
        outv = old
def handle_lock(bm):
    H = HANDLE
    for sy in (1, -1):
        f = H['f0'] + 16; p = Vector((L - f, sy * (side_y(f, H['z']) + H['out'] + 1), H['z']))
        cyl(bm, p - Vector((0, sy * 3, 0)), p + Vector((0, sy * 2, 0)), 10, seg=16)
addon_obj('Body_Handle', (.95, .55, .75, 1), handle_bar)
addon_obj('Dark_HandlePocket', (.01, .01, .01, 1), handle_pocket)

MIRROR = dict(f=1665, back=1712, depth=105, gap=-6, reach=225, h=150, zc=972, rise=10, cup=14, p=2.6, neck=.32, arm=dict(f=1690, z=925, w=70, h=34))
def mirrors(part):
    """Golf-IV style mirror: superellipse housing lofted outward, aero front, flat back with glass in a black frame, short arm to the sail"""
    def sup(c, p): return math.copysign(abs(c) ** (2 / p), c)
    def fill(bm):
        m = MIRROR; N, K = 12, 28
        for sy in (1, -1):
            yb = side_y(m['f'], m['zc'] - 30)
            secs = []
            for i in range(N + 1):
                t = i / N
                y = yb + m['gap'] + m['reach'] * t
                e = 1.0 if t < .8 else math.sqrt(max(.06, 1 - ((t - .8) / .2) ** 2))        # round outer end
                u = min(1, t / m['neck']); nk = .42 + .58 * (u * u * (3 - 2 * u))           # neck: narrow at the door, swells outward
                hh = m['h'] / 2 * nk * e * (.9 + .1 * t)
                dep = m['depth'] * (1 - .22 * t) * (.55 + .45 * nk) * e                      # teardrop from the top: deep at the root
                zc = m['zc'] + m['rise'] * t + (1 - nk) * 18                                 # root sits on the sail, housing hangs a bit lower
                xb = L - m['back'] + 0 * t
                ring = []
                for k in range(K):
                    a = 2 * math.pi * k / K; ca, sa = math.cos(a), math.sin(a)
                    x = xb + (dep * sup(ca, m['p']) if ca >= 0 else -m['cup'] * e * sup(-ca, 8))
                    ring.append(bm.verts.new((x, sy * y, zc + hh * sup(sa, m['p']))))
                secs.append(ring)
            if part == 'body':
                for A, B in zip(secs, secs[1:]):
                    for k in range(K): bm.faces.new((A[k], A[(k + 1) % K], B[(k + 1) % K], B[k]))
                c = bm.verts.new(sum((v.co for v in secs[-1]), Vector()) / K)
                for k in range(K): bm.faces.new((secs[-1][k], secs[-1][(k + 1) % K], c))
                bm.faces.new(secs[0])
            elif part == 'sail':
                # black triangle filling the FRONT corner of the door window: front edge flush with the glass edge (f 1590),
                # so no sliver of glass is left between it and the A-pillar trim; follows the glass curvature (subdivided)
                SA = dict(f0=1582, f1=1712, z0=900, z1=1068)
                n = 8; G = {}
                for i in range(n + 1):
                    for k in range(n + 1 - i):
                        f = SA['f0'] + (SA['f1'] - SA['f0']) * i / n; z = SA['z0'] + (SA['z1'] - SA['z0']) * k / n
                        G[i, k] = bm.verts.new((L - f, sy * (side_y(f, z) + 2.5), z))
                for i in range(n):
                    for k in range(n - i):
                        q = (G[i, k], G[i + 1, k], G[i, k + 1])
                        bm.faces.new(q if sy > 0 else q[::-1])
                        if k + 1 <= n - i - 1:
                            q = (G[i + 1, k], G[i + 1, k + 1], G[i, k + 1])
                            bm.faces.new(q if sy > 0 else q[::-1])
            else:                                                                            # glass + black frame on the back face
                kind = part
                ins = 10 if kind == 'glass' else 3
                ring_pts = []
                for i in range(1, N):
                    pass
                y0 = yb + m['gap'] + 12; y1 = yb + m['gap'] + m['reach'] * .9
                pts = rrect(y0 + ins, y1 - ins, m['zc'] - m['h'] / 2 + 12 + ins, m['zc'] + m['h'] / 2 - 10 - ins, 34 - ins)
                xg = L - m['back'] - m['cup'] - (1.5 if kind == 'glass' else .8)
                ring = [bm.verts.new((xg, sy * y, z + m['rise'] * (y - yb - m['gap']) / m['reach'])) for y, z in pts]
                bm.faces.new(ring if sy < 0 else ring[::-1])
    return fill
mb = addon_obj('Body_Mirror', (.95, .55, .75, 1), mirrors('body'))
addon_obj('Glass_Mirror', (.7, .8, .9, 1), mirrors('glass'))
addon_obj('Trim_MirrorFrame', (.02, .02, .02, 1), mirrors('frame'))
addon_obj('Trim_Sail', (.03, .03, .03, 1), mirrors('sail'))
for n in ('Body_Mirror', 'Body_Handle'):
    o = bpy.data.objects[n]; bpy.context.view_layer.objects.active = o
    for p in o.data.polygons: p.use_smooth = n in ('Body_Mirror',)
    bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()


# headlamp reflectors: two discs per lamp, sitting in the 5 mm lamp recess
def nose_surf(y, z): return mathutils.Vector((nose_x(y, z), y, z))
HREF = [(632, 668, 46), (488, 668, 40)]
def reflectors(bm):
    """parabolic reflector bowls (30 mm deep) set into the lamp recess, each with a bulb; rim ring is a separate add-on"""
    for sy in (1, -1):
        for cy, cz, r in HREF:
            base = nose_surf(sy * cy, cz) - Vector((14, 0, 0)); N = 28; prof = []
            for i in range(7):
                rho = r * (1 - i / 6) + 8 * (i / 6); dep = 30 * (1 - (rho / r) ** 2)
                prof.append((rho, -dep))
            rings = [[bm.verts.new(base + Vector((d, sy * 0 + rho * math.cos(2 * math.pi * k / N) * sy, rho * math.sin(2 * math.pi * k / N))) ) for rho, d in prof] for k in range(N)]
            for k in range(N):
                A, B = rings[k], rings[(k + 1) % N]
                for j in range(len(prof) - 1): bm.faces.new((A[j], A[j + 1], B[j + 1], B[j]))
            for k in range(N): pass
            c = bm.verts.new(base + Vector((-30, 0, 0)))
            for k in range(N): bm.faces.new((rings[k][-1], rings[(k + 1) % N][-1], c))
def bulbs(bm):
    for sy in (1, -1):
        for cy, cz, r in HREF:
            c = nose_surf(sy * cy, cz) - Vector((14 + 16, 0, 0))
            bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=9, matrix=mathutils.Matrix.Translation(c))
def rims(bm):
    for sy in (1, -1):
        for cy, cz, r in HREF:
            base = nose_surf(sy * cy, cz) - Vector((13, 0, 0)); N = 32
            P = [base + Vector((0, sy * (r + 2) * math.cos(2 * math.pi * k / N), (r + 2) * math.sin(2 * math.pi * k / N))) for k in range(N)]
            strip(bm, P, [Vector((1, 0, 0))] * N, 5, 3, closed=True)
addon_obj('Chrome_Reflector', (.85, .87, .9, 1), reflectors)
addon_obj('Lamp_Bulb', (.95, .95, .9, 1), bulbs)
for n in ('Chrome_Reflector', 'Lamp_Bulb'):
    o = bpy.data.objects[n]
    bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()


# ---------------- realism pass 1: small parts conformed to the FINISHED body by ray casts ----------------
from mathutils import Vector
from mathutils.bvhtree import BVHTree
def body_bvh():
    ob = bpy.data.objects['GolfBody']
    return BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())

def rays(bvh, origins, d):
    """cast each origin along d; returns (points, outward normals) for the hits"""
    d = Vector(d).normalized(); P, N = [], []
    for o in origins:
        loc, nor, i, dist = bvh.ray_cast(Vector(o), d)
        if loc is None: continue
        if nor.dot(d) > 0: nor = -nor
        P.append(loc); N.append(nor)
    return P, N

def strip(bm, P, N, w, h, off=0.0, closed=False, taper=0):
    """rectangular tube along points P lying on a surface with normals N: width w across, height h off the surface"""
    n = len(P); rings = []
    for i in range(n):
        a = P[(i + 1) % n] if (closed or i < n - 1) else P[i]
        b = P[i - 1] if (closed or i > 0) else P[i]
        t = (a - b).normalized(); nr = N[i]; bn = nr.cross(t).normalized()
        ww = w
        if taper and not closed:
            e = min(i, n - 1 - i)
            if e < taper: ww = w * (.45 + .55 * e / taper)
        c = P[i] + nr * off
        rings.append([bm.verts.new(c - bn * ww / 2), bm.verts.new(c + bn * ww / 2),
                      bm.verts.new(c + bn * ww / 2 + nr * h), bm.verts.new(c - bn * ww / 2 + nr * h)])
    for i in range(n if closed else n - 1):
        A, B = rings[i], rings[(i + 1) % n]
        for k in range(4): bm.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    if not closed:
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])

def cyl(bm, p0, p1, r, seg=14, cap=True):
    p0, p1 = Vector(p0), Vector(p1); ax = (p1 - p0).normalized()
    u = ax.orthogonal().normalized(); v = ax.cross(u)
    A = [bm.verts.new(p0 + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)]
    B = [bm.verts.new(p1 + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r) for k in range(seg)]
    for k in range(seg): bm.faces.new((A[k], A[(k + 1) % seg], B[(k + 1) % seg], B[k]))
    if cap: bm.faces.new(A[::-1]); bm.faces.new(B)

def lin(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)]

# all numbers in mm, f = distance from the front, y + = left
WIPERS = [dict(y0=-640, y1=-95, f=1228), dict(y0=-55, y1=440, f=1228)]     # blades parked along the cowl (LHD)
ANTENNA = dict(f=3560, len=360, tilt=28, r=3.2)
BRAKE3 = dict(f=3698, y=190, w=20, h=9)
RWIPER = dict(y0=0, y1=-380, z0=1034, z1=1066)
EXHAUST = dict(ys=(-425, -505), z=262, f0=3930, f1=4158, r=27, sil=dict(f=3860, z=300, r=88, y0=-130, y1=-600))   # twin tips tucked under the bumper + transverse silencer
FUEL = dict(f=3330, z=842, r=56)                                           # right rear quarter
STRIPS = dict(f0=1262, f1=3050, z=468, w=34, h=6)                          # door rubbing strip at the bumper-top line
FOG = dict(y=600, z=309, r=26)
LENS = dict(y0=404, y1=722, z0=606, z1=730, r=46)
PLATEF = dict(w=530, h=124, z=468, r=10, eu=42)                             # front plate holder on the bumper (EU 520x110 plate)
TLRING = [(650, 735, 44, 'Chrome_TailRing'), (515, 812, 22, 'Lamp_RearRevLens')]   # tail-lamp round elements (y, z, r)
SPOILER = dict(f0=3560, f1=3790, drop=20, under=58, fu=3690, edge=18)    # roof spoiler lip over the rear glass (measured: roof ends f 3765 at z 1400)
PLATER = dict(w=520, h=110, z=444, eu=42)                               # rear EU plate in the bumper recess (recess y +-326, z 408..481)
RREFL = dict(y0=560, y1=700, z=372, h=26)                               # red reflectors at the rear bumper corners
REPEAT = dict(f0=1290, f1=1360, z=735, h=22)                            # side indicator repeater on the front fender
GFRAME = dict(y=392, z0=604, z1=732, r=16)                              # chrome surround of the upper grille
FLOOR = dict(f0=260, f1=3950, y=600, z=176)                             # dark underbody so nothing shows through from below
ARCHLIP = dict(gap=10, w=26, h=6, a0=8, a1=172)                            # arch flare lip just outside the arch edge

def build_details():
    bvh = body_bvh()
    def wipers(bm):
        for w in WIPERS:
            ys = lin(w['y0'], w['y1'], 18)
            P, N = rays(bvh, [(L - w['f'], y, 2500) for y in ys], (0, 0, -1))
            strip(bm, P, N, 16, 13, off=9, taper=2)                       # blade
            P2, N2 = rays(bvh, [(L - w['f'] + 22, y, 2500) for y in lin(w['y0'] - 25, w['y1'] - 70, 14)], (0, 0, -1))
            strip(bm, P2, N2, 9, 7, off=24)                                 # arm
            P3, N3 = rays(bvh, [(L - w['f'] + 40, w['y1'] - 40, 2500)], (0, 0, -1))
            if P3: cyl(bm, P3[0], P3[0] + N3[0] * 30, 17, seg=16)            # pivot cap
    addon_obj('Trim_Wipers', (.02, .02, .02, 1), wipers)

    def antenna(bm):
        a = ANTENNA; P, N = rays(bvh, [(L - a['f'], 0, 2500)], (0, 0, -1)); p = P[0]
        cyl(bm, p - Vector((0, 0, 4)), p + Vector((0, 0, 16)), 16, seg=12)
        t = math.radians(a['tilt']); d = Vector((-math.sin(t), 0, math.cos(t)))
        cyl(bm, p + Vector((0, 0, 14)), p + Vector((0, 0, 14)) + d * a['len'], a['r'], seg=8)
    addon_obj('Trim_Antenna', (.02, .02, .02, 1), antenna)

    def brake3(bm):
        b = BRAKE3; P, N = rays(bvh, [(L - b['f'], y, 2500) for y in lin(-b['y'], b['y'], 12)], (0, 0, -1))
        strip(bm, P, N, b['w'], b['h'], off=-1, taper=2)
    addon_obj('Lamp_RearBrake3', (.8, .03, .03, 1), brake3)

    def rwiper(bm):
        r = RWIPER; n = 14
        ys = lin(r['y0'], r['y1'], n); zs_ = lin(r['z0'], r['z1'], n)
        P, N = rays(bvh, [(L - 4600, y, z) for y, z in zip(ys, zs_)], (1, 0, 0))
        strip(bm, P, N, 14, 12, off=10, taper=2)
        P0, N0 = rays(bvh, [(L - 4600, 0, r['z0'] - 22)], (1, 0, 0))
        if P0: cyl(bm, P0[0], P0[0] + N0[0] * 26, 15, seg=12)                # pivot cap
    addon_obj('Trim_RearWiper', (.02, .02, .02, 1), rwiper)

    def exhaust(bm):
        e = EXHAUST
        for y in e['ys']:
            cyl(bm, (L - e['f0'], y, e['z']), (L - e['f1'], y, e['z']), e['r'], seg=20, cap=False)
            cyl(bm, (L - e['f0'], y, e['z']), (L - e['f1'] + 1, y, e['z']), e['r'] - 3, seg=20, cap=False)
    addon_obj('Chrome_Exhaust', (.8, .8, .82, 1), exhaust)
    def silencer(bm):
        e = EXHAUST; sv = e['sil']; yc = sum(e['ys']) / 2
        cyl(bm, (L - sv['f'], sv['y0'], sv['z']), (L - sv['f'], sv['y1'], sv['z']), sv['r'], seg=24)        # transverse rear box
        for y in e['ys']: cyl(bm, (L - sv['f'] - 40, y, e['z'] + 5), (L - e['f0'] - 10, y, e['z']), 24, seg=12)  # box -> tips
        cyl(bm, (L - sv['f'] + 60, sv['y0'] + 40, sv['z'] - 20), (L - 1500, -120, 250), 26, seg=12)          # pipe forward under the floor
    addon_obj('Dark_Silencer', (.06, .06, .06, 1), silencer)
    def exhole(bm):
        e = EXHAUST
        for y in e['ys']:
            c = Vector((L - e['f1'] + 12, y, e['z']))
            vs = [bm.verts.new(c + Vector((0, math.cos(2 * math.pi * k / 20), math.sin(2 * math.pi * k / 20))) * (e['r'] - 3)) for k in range(20)]
            bm.faces.new(vs)
    addon_obj('Dark_ExhaustHole', (.01, .01, .01, 1), exhole)

    def fuel(bm):
        u = FUEL; pts = [(u['f'] + u['r'] * math.cos(2 * math.pi * k / 32), u['z'] + u['r'] * math.sin(2 * math.pi * k / 32)) for k in range(32)]
        P, N = rays(bvh, [(L - f, -2000, z) for f, z in pts], (0, 1, 0))
        strip(bm, P, N, 4, 1.2, off=-.4, closed=True)
    addon_obj('Trim_FuelGap', (.01, .01, .01, 1), fuel)

    def side_strips(bm):
        s = STRIPS
        for sy in (1, -1):
            P, N = rays(bvh, [(L - f, sy * 2000, s['z']) for f in lin(s['f0'], s['f1'], 60)], (0, -sy, 0))
            strip(bm, P, N, s['w'], s['h'], off=-.5, taper=3)
    addon_obj('Trim_SideStrip', (.03, .03, .03, 1), side_strips)

    def lens(bm):
        global outv
        def nn(y, z):                                   # true surface normal of the nose (lens follows the rake)
            dy = nose_surf(y + 2, z) - nose_surf(y - 2, z); dz = nose_surf(y, z + 2) - nose_surf(y, z - 2)
            n = dy.cross(dz).normalized(); return n if n.x > 0 else -n
        old = outv; outv = nn
        for sy in (1, -1):
            pts = [(sy * y, z) for y, z in rrect(LENS['y0'], LENS['y1'], LENS['z0'], LENS['z1'], LENS['r'])]
            cy = sum(p[0] for p in pts) / len(pts); cz = sum(p[1] for p in pts) / len(pts); R = 7
            rings = []
            for i in range(R + 1):                          # domed lens: 0.6 mm at the edge, +7 mm in the middle
                t = 1 - i / R
                rings.append([bm.verts.new(nose_surf(cy + (y - cy) * t, cz + (z - cz) * t) + nn(cy + (y - cy) * t, cz + (z - cz) * t) * (0.6 + 7 * (1 - t * t))) for y, z in pts])
            n_ = len(pts)
            for A, B in zip(rings, rings[1:-1]):
                Bn = rings[rings.index(B)]
                for k in range(n_): bm.faces.new((A[k], A[(k + 1) % n_], Bn[(k + 1) % n_], Bn[k]))
            c = bm.verts.new(nose_surf(cy, cz) + nn(cy, cz) * 7.6); last = rings[-2]
            for k in range(n_): bm.faces.new((last[k], last[(k + 1) % n_], c))
        outv = old
    addon_obj('Glass_HeadLens', (.85, .9, .95, 1), lens)

    def fogs(bm):
        global outv
        old = outv; outv = lambda y, z: Vector((1, 0, 0))
        for sy in (1, -1):
            plate(bm, [(sy * y, z) for y, z in circle(FOG['y'], FOG['z'], FOG['r'])], nose_surf, -10, 4)
        outv = old
    addon_obj('Fog', (.85, .85, .8, 1), fogs)
    def liners(bm):
        for wf, wz in WHEELS:
            for sy in (1, -1):
                ring_in, ring_out = [], []
                for i in range(25):
                    a = math.radians(-12 + 204 * i / 24)
                    x = L - wf + RARCH * 1.01 * math.cos(a); z = wz + RARCH * 1.01 * math.sin(a)
                    yo = side_y(wf - (RARCH * math.cos(a)), max(z, 200)) - 6
                    ring_in.append(bm.verts.new((x, sy * 560, z))); ring_out.append(bm.verts.new((x, sy * yo, z)))
                for a, b in zip(range(24), range(1, 25)):
                    bm.faces.new((ring_in[a], ring_in[b], ring_out[b], ring_out[a]))
    addon_obj('Dark_WellLiner', (.02, .02, .02, 1), liners)
    def nn(y, z):
        dy = nose_surf(y + 2, z) - nose_surf(y - 2, z); dz = nose_surf(y, z + 2) - nose_surf(y, z - 2)
        n = dy.cross(dz).normalized(); return n if n.x > 0 else -n
    def plate_front(part, y0, y1, z0, z1, r, out, thick):
        """flat plate following the centre profile: a simple ny x nz grid front + side walls (fan caps left holes)"""
        def f(bm):
            ny, nz = 24, 6
            def V(y, z, o): return bm.verts.new(Vector((nose_x(0, z), y, z)) + nn(0, z) * o)
            G = [[V(y0 + (y1 - y0) * i / ny, z0 + (z1 - z0) * k / nz, out) for k in range(nz + 1)] for i in range(ny + 1)]
            for i in range(ny):
                for k in range(nz): bm.faces.new((G[i][k], G[i + 1][k], G[i + 1][k + 1], G[i][k + 1]))
            rim = [G[i][0] for i in range(ny + 1)] + [G[ny][k] for k in range(1, nz + 1)] + [G[i][nz] for i in range(ny - 1, -1, -1)] + [G[0][k] for k in range(nz - 1, 0, -1)]
            back = [bm.verts.new(v.co - nn(0, v.co.z) * thick) for v in rim]
            for i in range(len(rim)): bm.faces.new((rim[i], back[i], back[(i + 1) % len(rim)], rim[(i + 1) % len(rim)]))
        addon_obj(part, (.02, .02, .02, 1), f)
    P_ = PLATEF; hw, hh = P_['w'] / 2, P_['h'] / 2
    plate_front('Trim_PlateHolder', -hw, hw, P_['z'] - hh, P_['z'] + hh, P_['r'], 5, 8)
    plate_front('Plate_FrontWhite', -hw + 12 + P_['eu'], hw - 12, P_['z'] - hh + 12, P_['z'] + hh - 12, 4, 6.5, 2)
    plate_front('Plate_FrontBlue', -hw + 12, -hw + 12 + P_['eu'], P_['z'] - hh + 12, P_['z'] + hh - 12, 4, 6.5, 2)

    def archlips(bm):
        a = ARCHLIP
        for wf, wz in WHEELS:
            for sy in (1, -1):
                pts = []
                for i in range(33):
                    t = math.radians(a['a0'] + (a['a1'] - a['a0']) * i / 32)
                    pts.append((L - wf + (RARCH + a['gap']) * math.cos(t), sy * 2000, wz + (RARCH + a['gap']) * math.sin(t)))
                P, N = rays(bvh, pts, (0, -sy, 0))
                if len(P) > 4: strip(bm, P, N, a['w'], a['h'], off=-1, taper=4)
    addon_obj('Body_ArchLip', (.5, .04, .04, 1), archlips)

    def tail_ring(y, z, r, sy, n=32):
        P, N = rays(bvh, [(-600, sy * (y + r * math.cos(2 * math.pi * i / n)), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], (1, 0, 0))
        return P, N
    def tailrings(bm):
        for y, z, r, nm in TLRING:
            for sy in (1, -1):
                P, N = tail_ring(y, z, r, sy)
                if len(P) == 32: strip(bm, P, N, 7, 3, off=-.5, closed=True)
    addon_obj('Chrome_TailRing', (.8, .8, .82, 1), tailrings)
    def tailcores(bm):
        for y, z, r, nm in TLRING:
            for sy in (1, -1):
                P, N = tail_ring(y, z, r - 3, sy)
                if len(P) != 32: continue
                c = sum(P, Vector()) / 32; nrm = sum(N, Vector()).normalized()
                ring = [bm.verts.new(p + n * .8) for p, n in zip(P, N)]
                cv = bm.verts.new(c + nrm * (3 if nm == 'Chrome_TailRing' else 1.5))
                for i in range(32): bm.faces.new((ring[i], ring[(i + 1) % 32], cv))
    addon_obj('Lamp_RearInner', (.5, .02, .02, 1), tailcores)

    # ---- interior (seen through the tinted glass): seats, headrests, rear bench, dash, steering wheel; LHD: driver at +y ----
    def box(bm, c, size, tilt=0.0, bevel=0):
        r = bmesh.ops.create_cube(bm, size=1.0)['verts']
        M = mathutils.Matrix.Translation(Vector(c)) @ mathutils.Matrix.Rotation(math.radians(tilt), 4, 'Y') @ mathutils.Matrix.Diagonal((*size, 1))
        bmesh.ops.transform(bm, matrix=M, verts=r)
        if bevel:
            es = list({e for v in r for e in v.link_edges})
            bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=2, affect='EDGES')
    def seats(bm):
        for sy in (1, -1):                                          # front seats: cushion, backrest, headrest
            y = sy * 370
            box(bm, (L - 2440, y, 500), (480, 480, 120), 0, 30)
            box(bm, (L - 2740, y, 830), (130, 480, 600), 14, 35)
            box(bm, (L - 2810, y, 1215), (90, 250, 170), 14, 30)
        box(bm, (L - 3200, 0, 520), (460, 1240, 130), 0, 30)      # rear bench
        box(bm, (L - 3460, 0, 820), (120, 1240, 520), 18, 35)
        for y in (-420, 0, 420): box(bm, (L - 3530, y, 1150), (80, 230, 150), 18, 28)
    addon_obj('Int_Seats', (.05, .05, .055, 1), seats)
    def dash(bm):
        box(bm, (L - 1400, 0, 860), (380, 1360, 150), -12, 30)    # dash top under the windshield base
        box(bm, (L - 1560, 0, 640), (160, 1300, 300), 0, 25)
        box(bm, (L - 1700, 0, 470), (500, 200, 240), 0, 25)       # centre console
    addon_obj('Int_Dash', (.03, .03, .03, 1), dash)
    def steer(bm):
        c = Vector((L - 1790, 370, 905)); ax = Vector((-math.cos(math.radians(24)), 0, math.sin(math.radians(24))))   # face toward the driver, column 24 deg up from horizontal (car), not a bus
        u = Vector((0, 1, 0)); v = ax.cross(u).normalized(); n = 28
        P = [c + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * 185 for k in range(n)]
        N = [ax] * n
        strip(bm, P, N, 26, 26, off=-13, closed=True)
        cyl(bm, c, c - ax * 40, 55, seg=16)                         # hub
        cyl(bm, c - ax * 40, c - ax * 300, 30, seg=10)              # column
    addon_obj('Int_Wheel', (.02, .02, .02, 1), steer)

    def spoiler(bm):
        sp = SPOILER; ys = lin(-560, 560, 29); prof = []
        for y in ys:
            P, N = rays(bvh, [(L - sp['f0'], y, 2500)], (0, 0, -1))
            if not P: prof.append(None); continue
            prof.append(P[0])
        ok = [(y, p) for y, p in zip(ys, prof) if p is not None]
        rings = []
        for y, p in ok:
            zr = p.z; e = 1 - (abs(y) / 560) ** 6                    # ends sweep down with the roof curve
            pts = [Vector((L - sp['f0'], y, zr + 1)), Vector((L - sp['f1'] + (1 - e) * 60, y, zr - sp['drop'] * e - 30 * (1 - e))),
                   Vector((L - sp['f1'] + 6 + (1 - e) * 60, y, zr - sp['drop'] * e - sp['edge'] - 30 * (1 - e))),
                   Vector((L - sp['fu'], y, zr - sp['under'])), Vector((L - sp['f0'] - 20, y, zr - 25))]
            rings.append([bm.verts.new(q) for q in pts])
        for A, B in zip(rings, rings[1:]):
            for k in range(5): bm.faces.new((A[k], A[(k + 1) % 5], B[(k + 1) % 5], B[k]))
        bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    addon_obj('Body_Spoiler', (.5, .04, .04, 1), spoiler)

    # ---- rounded window corners: black rubber seal along a filleted outline + corner fill (glass cells are square) ----
    def glass_loops():
        ob = bpy.data.objects['GolfBody']; me = ob.data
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

    addon_obj('Chrome_LampRim', (.85, .87, .9, 1), rims)
    addon_obj('Chrome_HandleLock', (.85, .87, .9, 1), handle_lock)

    # ---- realism pass 3: rear plate, bumper reflectors, side repeaters, grille frame, floor ----
    def plate_rear(part, y0, y1, z0, z1, out, thick):
        def f(bm):
            ny, nz = 24, 6
            def V(y, z, o): return bm.verts.new(Vector((tail_x(0, z) - o, y, z)))
            G = [[V(y0 + (y1 - y0) * i / ny, z0 + (z1 - z0) * k / nz, out) for k in range(nz + 1)] for i in range(ny + 1)]
            for i in range(ny):
                for k in range(nz): bm.faces.new((G[i][k], G[i][k + 1], G[i + 1][k + 1], G[i + 1][k]))
            rim = [G[i][0] for i in range(ny + 1)] + [G[ny][k] for k in range(1, nz + 1)] + [G[i][nz] for i in range(ny - 1, -1, -1)] + [G[0][k] for k in range(nz - 1, 0, -1)]
            back = [bm.verts.new(v.co + Vector((thick, 0, 0))) for v in rim]
            for i in range(len(rim)): bm.faces.new((rim[(i + 1) % len(rim)], back[(i + 1) % len(rim)], back[i], rim[i]))
        addon_obj(part, (.02, .02, .02, 1), f)
    PR = PLATER; hw = PR['w'] / 2; hh = PR['h'] / 2
    # seen from behind the viewer's left is the car's +y: the EU blue band goes there
    plate_rear('Plate_RearWhite', -hw, hw - PR['eu'], PR['z'] - hh, PR['z'] + hh, 4, 6)
    plate_rear('Plate_RearBlue', hw - PR['eu'], hw, PR['z'] - hh, PR['z'] + hh, 4, 6)

    def reflectors_rear(bm):
        r = RREFL
        for sy in (1, -1):
            P, N = rays(bvh, [(-800, sy * y, r['z']) for y in lin(r['y0'], r['y1'], 10)], (1, 0, 0))
            if len(P) > 3: strip(bm, P, N, r['h'], 1.5, off=-.3, taper=1)
    addon_obj('Lamp_RearRefl', (.6, .02, .02, 1), reflectors_rear)

    def repeaters(bm):
        r = REPEAT
        for sy in (1, -1):
            P, N = rays(bvh, [(L - f, sy * 2500, r['z']) for f in lin(r['f0'], r['f1'], 8)], (0, -sy, 0))
            if len(P) > 3: strip(bm, P, N, r['h'], 2.5, off=-.3, taper=2)
    addon_obj('Lamp_SideRepeater', (.9, .45, .05, 1), repeaters)

    def grille_frame(bm):
        g = GFRAME; pts = rrect(-g['y'], g['y'], g['z0'], g['z1'], g['r'], n=6)
        P, N = rays(bvh, [(L + 800, y, z) for y, z in pts], (-1, 0, 0))
        if len(P) == len(pts): strip(bm, P, N, 9, 4, off=-.5, closed=True)
    addon_obj('Chrome_GrilleFrame', (.85, .87, .9, 1), grille_frame)

    def floor(bm):
        fl = FLOOR
        vs = [bm.verts.new((L - f, y, fl['z'])) for f, y in ((fl['f0'], -fl['y']), (fl['f1'], -fl['y']), (fl['f1'], fl['y']), (fl['f0'], fl['y']))]
        bm.faces.new(vs[::-1])
    addon_obj('Dark_Floor', (.02, .02, .02, 1), floor)
    for n in ('Chrome_HandleLock', 'Plate_RearWhite', 'Plate_RearBlue', 'Lamp_RearRefl', 'Lamp_SideRepeater', 'Chrome_GrilleFrame', 'Dark_Floor', 'Chrome_LampRim', 'Trim_GlassSeal', 'Trim_GlassCorner', 'Dark_Silencer', 'Body_Spoiler', 'Int_Seats', 'Int_Dash', 'Int_Wheel', 'Chrome_TailRing', 'Lamp_RearInner', 'Trim_PlateHolder', 'Plate_FrontWhite', 'Plate_FrontBlue', 'Body_ArchLip', 'Fog', 'Dark_WellLiner', 'Trim_Wipers', 'Trim_Antenna', 'Lamp_RearBrake3', 'Trim_RearWiper', 'Chrome_Exhaust', 'Dark_ExhaustHole',
              'Trim_FuelGap', 'Trim_SideStrip', 'Glass_HeadLens', 'Trim_Sail'):
        o = bpy.data.objects[n]
        bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()
        for p in o.data.polygons: p.use_smooth = n in ('Glass_HeadLens', 'Chrome_LampRim', 'Dark_Silencer', 'Body_Spoiler', 'Trim_Antenna', 'Chrome_Exhaust', 'Trim_SideStrip', 'Body_ArchLip')
