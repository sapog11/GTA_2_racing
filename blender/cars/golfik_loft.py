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
ZT = {0: 790, 60: 800, 150: 815, 250: 826, 700: 925, 1150: 1004, 1550: 1215, 1950: 1392,
      2300: 1440, 2700: 1454, 3200: 1440, 3700: 1395, 3880: 1225, 4050: 1021, 4100: 975, 4149: 950}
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
          'Plate_Rear': (.97, .97, .97, 1)}
PN = list(COLORS)

def panel(fa, fb, j):
    fm = (fa + fb) / 2
    if JC <= j < JD and (1600 <= fm <= 2610 or 2690 <= fm <= 3520): return 'Glass'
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

FINV = sorted((v, k) for k, v in WPLAN.items() if k <= 250)       # half width -> distance from nose
def nose_depth(y, z, ymax):
    """how far (mm) the nose surface sits ahead of station FA at half-width y, height z"""
    yy = y / ymax * interp(WPLAN, FA)
    f = interp({v: k for v, k in FINV}, yy)
    d = FA - f
    k = (d / FA) ** 1.5
    return d - k * (max(0, z - 480) * .28 + max(0, 330 - z) * .35)
def tail_depth(y, z, ymax):
    u = min(1, y / ymax)
    dmax = 99 if z <= 620 else max(8, 99 - (z - 620) * .24)
    if z < 330: dmax -= (330 - z) * .3
    return dmax * (1 - u ** 2.5)

NCOL = NSEG[3]                     # cap columns per half = crown segments, so the crown edge matches
# column positions as fraction of the half width (outer -> centre); seams land on lamp / grille edges
CAPF = {True: [0, .065, .215, .345, .465, .497, .62, .745, .875, 1],      # front: lamp |y| 410..717, grille |y| < 386
        False: [0, .07, .2, .33, .45, .49, .62, .745, .875, 1]}           # rear: lamp |y| > ~400
def cap_part(front, j, k):
    if front:
        if j < JB:
            if 2 <= j <= 3 and 4 <= k: return 'GrilleLow'          # lower intake, z ~360..520, |y| < 410
            if 2 <= j <= 3 and k == 2: return 'Fog'
            return 'Body_BumperF'
        if j < JC:
            if 1 <= k <= 3: return 'Lamp_Front'
            if 5 <= k: return 'Grille'
        return 'Body_Front'
    if j < JB:
        if 2 <= j <= 3 and 5 <= k: return 'Plate_Rear'
        return 'Body_BumperR'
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

def build(name='GolfBody'):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    lay = bm.faces.layers.int.new('pn')   # layer first: adding it later invalidates face refs
    rows, secs, tags = [], [], []
    for f in ST:
        sec = section(f); secs.append(sec)
        rows.append([bm.verts.new((L - f, y, z)) for y, z in sec])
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
        dep = {'g_Grille': -28, 'g_GrilleLow': -32, 'g_Fog': -12, 'g_Lamp_Front': -5, 'g_Lamp_Rear': -2, 'g_Lamp_RearRev': -2, 'g_Plate_Rear': -2}.get(name, -9 if glass else -3)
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

GRILLE = dict(y=372, z0=612, z1=772, bars=4, bar_h=13, bar_d=16, back=14)     # upper grille slats (mm)
LOWER = dict(y=395, z0=372, z1=505, cell=30, wall=4, back=16)                  # lower intake honeycomb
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

def wheels():
    for n in [o.name for o in bpy.data.objects if o.name.startswith(('RefWheel', 'Wheel_'))]:
        bpy.data.objects.remove(bpy.data.objects[n], do_unlink=True)
    lib = r"C:\Users\ZORYX\AppData\Local\Temp\claude\s\599494117572\scratchpad\golf\g5.blend"
    with bpy.data.libraries.load(lib) as (src, dst):
        dst.objects = [n for n in src.objects if n.startswith('Wheel_')]
    import mathutils
    for ob in dst.objects:
        bpy.context.scene.collection.objects.link(ob)
        me = ob.data
        co = [ob.matrix_world @ v.co for v in me.vertices]
        zmin, zmax = min(c.z for c in co), max(c.z for c in co)
        sc = 686.0 / (zmax - zmin) / 1000                       # tyre diameter 686 mm -> metres
        cen = mathutils.Vector([(min(c[i] for c in co) + max(c[i] for c in co)) / 2 for i in range(3)])   # bbox centre, not mean (rim is asymmetric)
        front = ob.name[-2] == 'F'; left = ob.name[-1] == 'L'
        wf = WHEELS[0][0] if front else WHEELS[1][0]
        # bake: centre at origin, scale, then place
        ob.data.transform(mathutils.Matrix.Translation(-(ob.matrix_world.inverted() @ cen)))
        ob.location = ((L - wf) / 1000, (.745 if left else -.745), .362)
        ob.scale = (sc, sc, sc)
        ob.rotation_euler = (0, 0, 0)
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

RLAMP = dict(y0=410, y1=705, z0=720, z1=900, r=46)                      # rear lamp, rounded rectangle (mm)
RCIRC = [(625, 818, 52), (495, 818, 46)]                                # inner circles (y, z, r)
RREV = dict(y0=432, y1=683, z0=732, z1=764, r=14)                       # reverse-light strip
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
addon_obj('Trim_RearLampFrame', (.03, .03, .03, 1), rear_lamps('frame'))
addon_obj('Lamp_Rear', (.75, .03, .03, 1), rear_lamps('red'))
addon_obj('Lamp_RearDark', (.25, .01, .015, 1), rear_lamps('dark'))
addon_obj('Trim_RearRing', (.8, .8, .82, 1), rear_lamps('ring'))
addon_obj('Lamp_RearRev', (.95, .95, .95, 1), rear_lamps('rev'))

HANDLE = dict(f0=2425, f1=2595, z=855, h=30, out=9, r=12)              # door pull handle (mm)
def handles(bm):
    for sy in (1, -1):
        def surf(f, z): return mathutils.Vector((L - f, sy * side_y(f, z), z))
        ov = lambda f, z: mathutils.Vector((0, sy, 0))
        global outv
        old = outv; outv = ov
        pts = rrect(HANDLE['f0'], HANDLE['f1'], HANDLE['z'] - HANDLE['h'] / 2, HANDLE['z'] + HANDLE['h'] / 2, HANDLE['r'])
        plate(bm, pts, surf, HANDLE['out'], HANDLE['out'] + 2)
        outv = old
addon_obj('Trim_Handle', (.1, .1, .11, 1), handles)

MIRROR = dict(f=1665, depth=92, reach=190, h=168, z0=870, rise=18)      # door mirror housing (mm)
def mirrors(part):
    def fill(bm):
        m = MIRROR
        for sy in (1, -1):
            yb = side_y(m['f'], m['z0'] + 40) - 10
            # housing: lofted rounded sections along y (body -> tip), front bulged, back flat
            secs = []
            N = 7
            for i in range(N + 1):
                t = i / N
                y = yb + m['reach'] * t
                zc = m['z0'] + m['h'] / 2 + m['rise'] * t
                hh = m['h'] / 2 * (0.62 + 0.38 * math.sin(math.pi * min(1, .2 + t * .9)))
                fb = m['depth'] * (0.75 + 0.25 * math.sin(math.pi * min(1, .15 + t)))
                ring = []
                for k in range(16):
                    a = 2 * math.pi * k / 16
                    ca, sa = math.cos(a), math.sin(a)
                    dx = (fb * 0.67 * ca ** 0.6 if ca >= 0 else -fb * 0.33 * (-ca) ** 2.5) if part == 'body' else 0
                    zz = zc + hh * sa
                    ring.append(bm.verts.new((L - m['f'] + dx, sy * y, zz)))
                secs.append(ring)
            if part == 'body':
                for a, b in zip(secs, secs[1:]):
                    for k in range(16): bm.faces.new((a[k], a[(k + 1) % 16], b[(k + 1) % 16], b[k]))
                bm.faces.new(secs[-1])
                # sail: triangle to the window corner
                xs = L - 1610
                v = [bm.verts.new((xs + 40, sy * (side_y(1610, 930) - 2), 905)), bm.verts.new((xs - 55, sy * (side_y(1700, 930) - 2), 905)),
                     bm.verts.new((xs - 60, sy * (side_y(1690, 1040) - 2), 1040))]
                bm.faces.new(v)
            else:   # mirror glass on the flat back face (x slightly behind the housing back)
                for a, b in zip(secs[1:-2], secs[2:-1]):
                    pass
                gl = []
                for i, t in enumerate((0.12, 0.92)):
                    pass
                y0 = yb + m['reach'] * .12; y1 = yb + m['reach'] * .93
                zc0 = m['z0'] + m['h'] / 2
                pts = rrect(y0, y1, zc0 - m['h'] * .33, zc0 + m['h'] * .33, 22)
                ring = [bm.verts.new((L - m['f'] - m['depth'] * 0.25 - 2, sy * y, z + m['rise'] * (y - yb) / m['reach'])) for y, z in pts]
                bm.faces.new(ring if sy < 0 else ring[::-1])
    return fill
mb = addon_obj('Body_Mirror', (.95, .55, .75, 1), mirrors('body'))
addon_obj('Glass_Mirror', (.7, .8, .9, 1), mirrors('glass'))
for n in ('Body_Mirror', 'Trim_Handle', 'Lamp_Rear', 'Lamp_RearDark', 'Trim_RearRing', 'Lamp_RearRev'):
    o = bpy.data.objects[n]; bpy.context.view_layer.objects.active = o
    for p in o.data.polygons: p.use_smooth = n in ('Body_Mirror',)
    bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()


# headlamp reflectors: two discs per lamp, sitting in the 5 mm lamp recess
def nose_surf(y, z): return mathutils.Vector((nose_x(y, z), y, z))
HREF = [(625, 690, 52), (490, 690, 44)]
def reflectors(bm):
    global outv
    old = outv; outv = lambda y, z: mathutils.Vector((1, 0, 0))
    for sy in (1, -1):
        for cy, cz, r in HREF:
            plate(bm, [(sy * y, z) for y, z in circle(cy, cz, r)], nose_surf, -2.5, 2)
    outv = old
addon_obj('Chrome_Reflector', (.85, .87, .9, 1), reflectors)
for n in ('Trim_RearLampFrame', 'Chrome_Reflector'):
    o = bpy.data.objects[n]
    bmo = bmesh.new(); bmo.from_mesh(o.data); bmesh.ops.recalc_face_normals(bmo, faces=bmo.faces); bmo.to_mesh(o.data); bmo.free()
