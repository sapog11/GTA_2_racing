# Golfik body from scratch: loft of blueprint sections (mm). f = distance from front, X = 4149 - f.
import bpy, bmesh, math
L = 4149.0

def interp(tab, t):
    ks = sorted(tab)
    if t <= ks[0]: return tab[ks[0]]
    if t >= ks[-1]: return tab[ks[-1]]
    for a, b in zip(ks, ks[1:]):
        if a <= t <= b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u) if (b - a) > 300 else u
            return tab[a] + (tab[b] - tab[a]) * u

# --- blueprint data (golfik.md section A) ---
WPLAN = {0: 0, 13: 300, 50: 500, 126: 700, 200: 756, 400: 801, 600: 840, 800: 866, 1000: 866, 1200: 860,
         1400: 854, 1600: 858, 1800: 862, 2000: 866, 2400: 866, 2800: 862, 3000: 858, 3200: 874, 3400: 874,
         3600: 866, 3800: 817, 4000: 747, 4062: 700, 4133: 500, 4138: 300, 4149: 0}
ZT = {0: 520, 40: 640, 90: 745, 160: 795, 250: 826, 700: 925, 1150: 1004, 1550: 1215, 1950: 1392,
      2300: 1440, 2700: 1454, 3200: 1440, 3700: 1395, 3880: 1225, 4050: 1021, 4100: 940, 4130: 820,
      4145: 680, 4149: 600}
ZS_BASE = {0: 200, 30: 195, 80: 195, 480: 200, 1300: 290, 3000: 290, 3010: 290, 3800: 260, 4100: 260, 4149: 265}
BELT = {0: 600, 250: 790, 1150: 935, 1600: 895, 2650: 905, 3520: 925, 4050: 960, 4149: 940}
# top edge (roof edge / hood edge): (half width, height)
TOPW = {250: 690, 1150: 714, 1950: 600, 2700: 556, 3700: 516, 4050: 640, 4149: 600}
TOPZ = {250: 805, 1150: 982, 1950: 1388, 2700: 1404, 3700: 1360, 4050: 990, 4149: 940}
WHEELS = [(895, 362), (3400, 362)]; RARCH = 395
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

NSEG = (5, 6, 6, 9)  # A-B lower side, B-C upper side, C-D greenhouse, D-E crown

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
    E = (0, zt)
    crown = [(wt * (1 - u), zt - (zt - zte) * (1 - u) ** 2.2) for u in (.25, .5, .75)]
    ctrl = [A, B, C, D] + crown + [E]
    ext = [(A[0], A[1] - 50)] + ctrl + [(-crown[-1][0], crown[-1][1])]
    dense = []; owner = []
    for i in range(1, len(ext) - 2):
        for k in range(12):
            dense.append(cr(ext[i - 1], ext[i], ext[i + 1], ext[i + 2], k / 12)); owner.append(i - 1)
    dense.append(E); owner.append(len(ctrl) - 1)
    # split dense polyline at control indices 1(B),2(C),3(D)
    idx = [0, 12, 24, 36, len(dense) - 1]
    out = []
    for si in range(4):
        seg = resample(dense[idx[si]:idx[si + 1] + 1], NSEG[si])
        out += seg if si == 0 else seg[1:]
    # front / rear nose: scale section down
    if f < 250 or f > 4050:
        if f < 250:
            p = interp(WPLAN, f) / interp(WPLAN, 250); zt2 = interp(ZT, f); zb2 = interp(ZS_BASE, f)
        else:
            p = interp(WPLAN, f) / interp(WPLAN, 4050); zt2 = interp(ZT, f); zb2 = interp(ZS_BASE, f)
        z0, z1 = out[0][1], out[-1][1]
        out = [(y * p, zb2 + (z - z0) * (zt2 - zb2) / (z1 - z0)) for y, z in out]
    return out

ST = sorted(set([0, 6, 13, 25, 40, 60, 85, 115, 150, 200, 250, 330, 420, 480, 500, 520, 560, 620, 700, 800, 895,
                 990, 1070, 1150, 1230, 1270, 1290, 1310, 1360, 1440, 1520, 1577, 1650, 1800, 1950, 2100, 2300,
                 2500, 2610, 2643, 2690, 2750, 2900, 2990, 3005, 3025, 3060, 3120, 3200, 3300, 3400, 3520, 3600, 3680, 3770,
                 3790, 3810, 3880, 3960, 4050, 4090, 4115, 4133, 4143, 4149]))

def build(name='GolfBody'):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    rows = []
    for f in ST:
        row = []
        for y, z in section(f):
            x = L - f
            if f < 320:   # nose: bumper most forward at z~450, grille/hood lip set back
                k = (1 - f / 320) ** 1.5
                x -= k * (max(0, z - 480) * .28 + max(0, 330 - z) * .35)
            if f > 3990:  # tail: hatch leans forward above the bumper
                k = ((f - 3990) / 159) ** 1.5
                x += k * (max(0, z - 620) * .12 + max(0, 330 - z) * .3)
            row.append(bm.verts.new((x, y, z)))
        rows.append(row)
    for a, b in zip(rows, rows[1:]):
        for j in range(len(a) - 1):
            bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.get(name)
    if ob: bpy.data.objects.remove(ob, do_unlink=True)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new('mir', 'MIRROR'); m.use_axis = (False, True, False); m.use_clip = True; m.use_mirror_merge = True; m.merge_threshold = 1
    s = ob.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 2
    ob.scale = (.001, .001, .001)
    for p in me.polygons: p.use_smooth = True
    return ob

if __name__ == '__main__' or True:
    for n in ('Cube',):
        o = bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o, do_unlink=True)
    build()

# ---- panels by grid cells (station f-range x section segment) ----
JC = NSEG[0] + NSEG[1]; JD = JC + NSEG[2]; JE = JD + NSEG[3]
COLORS = {'Body': (.62, .63, .65, 1), 'Glass': (.05, .07, .09, 1), 'Pillar': (.62, .63, .65, 1)}
def panel(fa, fb, j):
    """fa,fb: station range of the cell (from front), j: segment index from bottom"""
    fm = (fa + fb) / 2
    if JC <= j < JD and (1600 <= fm <= 2610 or 2690 <= fm <= 3520): return 'Glass'   # side windows
    if JD <= j and 1160 <= fm <= 1940: return 'Glass'      # windshield
    if JD <= j and 3720 <= fm <= 4040: return 'Glass'      # rear glass
    return 'Body'

def paint(ob):
    me = ob.data
    names = list(COLORS)
    for n in names:
        mat = bpy.data.materials.get('g_' + n) or bpy.data.materials.new('g_' + n)
        mat.diffuse_color = COLORS[n]
        if mat.name not in [m.name for m in me.materials if m]: me.materials.append(mat)
    idx = {m.name: i for i, m in enumerate(me.materials)}
    nj = JE
    for p in me.polygons:
        i, j = divmod(p.index, nj)
        p.material_index = idx['g_' + panel(ST[i], ST[i + 1], j)]
paint(bpy.data.objects['GolfBody'])

def wheels():
    for n in [o.name for o in bpy.data.objects if o.name.startswith('RefWheel')]: bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    for i,(wf,wz) in enumerate(WHEELS):
        for sy in (1,-1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=.343, depth=.22, location=((L-wf)/1000, sy*.745, wz/1000), rotation=(math.pi/2,0,0))
            o=bpy.context.object; o.name='RefWheel'; o.color=(.05,.05,.05,1)
            m=bpy.data.materials.get('g_Tyre') or bpy.data.materials.new('g_Tyre'); m.diffuse_color=(.04,.04,.04,1); o.data.materials.append(m)
wheels()
