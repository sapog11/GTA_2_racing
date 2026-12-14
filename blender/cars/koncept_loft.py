# Koncept Z body from scratch: loft of blueprint sections (mm). f = distance from front, X = L - f.
# Mid-engine coupe 4650 x 2130 x 1180. Old koncept.glb used only as a RULER (design/cars/koncept.md J).
import bpy, bmesh, math, mathutils
from mathutils import Vector
L = 4650.0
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


# --- blueprint (koncept.md J1) ---
WPLAN = {0: 0, 4: 380, 20: 520, 60: 640, 120: 740, 200: 830, 300: 900, 450: 965, 560: 1000, 650: 1015, 800: 1040, 1180: 1042, 1400: 1015,
         1600: 965, 1800: 942, 2400: 942, 2700: 962, 2900: 1005, 3100: 1048, 3300: 1070, 3900: 1070, 4100: 1058, 4250: 1030,
         4350: 1000, 4450: 950, 4550: 860, 4610: 740, 4640: 520, 4650: 0}
ZT = {0: 380, 150: 470, 300: 560, 650: 712, 1000: 795, 1300: 838, 1500: 935, 1700: 1030, 1900: 1105,
      2100: 1155, 2250: 1176, 2500: 1172, 2800: 1140, 3000: 1105, 3200: 1058, 3400: 1018, 3700: 975, 4000: 942, 4300: 908, 4650: 880}
ZS_BASE = {0: 170, 60: 135, 200: 122, 3000: 128, 4300: 150, 4450: 175, 4600: 240, 4650: 290}
BELT = {0: 470, 300: 610, 900: 760, 1300: 830, 1700: 860, 2400: 862, 2900: 880, 3300: 900, 3800: 868, 4300: 825, 4650: 790}
TOPW = {300: 620, 650: 660, 1000: 690, 1300: 700, 1500: 720, 1700: 650, 1950: 590, 2400: 565, 2800: 565, 3100: 600, 3300: 680, 3600: 760, 4100: 800, 4450: 770, 4650: 700}
TOPZ = {300: 560, 650: 680, 1000: 770, 1300: 812, 1500: 925, 1700: 1000, 1950: 1060, 2400: 1092, 2800: 1088, 3100: 1050, 3300: 1010, 3600: 960, 4100: 908, 4450: 880, 4650: 860}
ZMAXW = {0: 330, 1500: 420, 2600: 450, 3200: 600, 3700: 720, 4300: 650, 4650: 500}    # height of the widest point of the section
WHEELS = [(990, 360, 382), (3745, 378, 400)]      # (f, axle z, arch radius) - tyre R 358 front / 376 rear
TYRE_R = {0: 358, 1: 376}; TRACK = (855, 850)       # wheel centre |y| front / rear
TUMBLE = {200: .9, 300: .95, 400: .985, 500: 1.0, 600: .995, 700: .975, 800: .94, 900: .89, 1000: .83}

def zs(f):
    z = interp(ZS_BASE, f)
    for wf, wz, ra in WHEELS:
        d = abs(f - wf)
        if d < ra: z = max(z, wz + math.sqrt(ra * ra - d * d))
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
JC0 = NSEG[0] + NSEG[1]
FA, FB = 560, 4300                 # loft range; nose and tail are separate grid caps
def section(f):
    fe = min(max(f, FA), FB)
    W = interp(WPLAN, fe)
    zb = zs(fe); zt = interp(ZT, fe); zbelt = interp(BELT, fe)
    wt, zte = interp(TOPW, fe), interp(TOPZ, fe)
    zmax = max(interp(ZMAXW, fe), zb + 70)
    if zmax > zbelt - 60: zmax = (zb + zbelt) / 2
    A = (W * interp(TUMBLE, max(zb, 200)) * .985, zb)
    B = (W, zmax)
    C = (W * interp(TUMBLE, min(zbelt, 1000)) * .995, zbelt)
    D = (wt, zte)
    if zbelt > zte - 25: C = (max(C[0], wt + 30), min(zbelt, zte - 25))
    zt = max(zt, zte + 12 + .04 * wt)
    E = (0, zt)
    crown = [(wt * (1 - u), zt - (zt - zte) * (1 - u) ** 2.2) for u in (.25, .5, .75)]
    G = (C[0] - .36 * (C[0] - D[0]), C[1] + .5 * (D[1] - C[1])) if D[1] - C[1] > 120 else (C[0] * .42 + D[0] * .58, C[1] * .3 + D[1] * .7)
    ctrl = [A, B, C, G, D] + crown + [E]
    ext = [(A[0] * .97, A[1] - 50)] + ctrl + [(-crown[-1][0], crown[-1][1])]
    dense = []
    for i in range(1, len(ext) - 2):
        for k in range(12): dense.append(cr(ext[i - 1], ext[i], ext[i + 1], ext[i + 2], k / 12))
    dense.append(E)
    idx = [0, 12, 24, 48, len(dense) - 1]
    out = []
    for si in range(4):
        seg = resample(dense[idx[si]:idx[si + 1] + 1], NSEG[si])
        out += seg if si == 0 else seg[1:]
    for j in range(JC0 + 1, len(out)):
        if out[j][1] < out[j - 1][1]: out[j] = (out[j][0], out[j - 1][1] + .01)
    return out

ST = sorted(set([560, 608, 660, 730, 820, 900, 990, 1080, 1180, 1300, 1400, 1500, 1600, 1700, 1800, 1950, 2100, 2250,
                 2400, 2550, 2700, 2780, 2860, 2960, 3060, 3150, 3250, 3360, 3470, 3600, 3745, 3890, 4000, 4120, 4200, 4300]))
JC = NSEG[0] + NSEG[1]; JD = JC + NSEG[2]; JE = JD + NSEG[3]; JB = NSEG[0]
COLORS = {'Body': (.55, .56, .58, 1), 'Glass': (.15, .3, .5, 1), 'Body_Door': (.95, .6, .1, 1),
          'Body_Fender': (.2, .7, .25, 1), 'Body_Quarter': (.2, .45, .85, 1), 'Body_Roof': (.95, .85, .2, 1),
          'Body_Hood': (.6, .25, .8, 1), 'Body_Deck': (.2, .8, .8, 1), 'Body_BumperF': (.85, .15, .15, 1),
          'Body_BumperR': (.85, .2, .65, 1), 'Trim_Sill': (.15, .15, .15, 1), 'Lamp_Front': (.95, .95, .8, 1),
          'GrilleLow': (.08, .08, .1, 1), 'GrilleSide': (.08, .08, .1, 1), 'Lamp_Rear': (.8, .05, .05, 1),
          'Plate_Rear': (.97, .97, .97, 1), 'Trim_Pillar': (.03, .03, .03, 1), 'Trim_Diffuser': (.04, .04, .045, 1),
          'Trim_Splitter': (.04, .04, .045, 1), 'Grille': (.08, .08, .1, 1)}
PN = list(COLORS)

def panel(fa, fb, j):
    fm = (fa + fb) / 2
    if JC <= j < JD - 1 and 1700 <= fm <= 3150: return 'Glass'                    # one long side window
    if JC <= j < JD and 1300 <= fm < 1700: return 'Trim_Pillar'                     # black A-pillar base / mirror triangle
    if j == JD - 1 and 1700 <= fm <= 3150: return 'Body_Roof'                       # roof rail above the glass
    if j >= JD:
        if fm < 1300: return 'Body_Hood'
        if fm < 1950: return 'Glass'                                                 # windshield
        if fm < 3150: return 'Body_Roof'
        if fm < 3470 and j > JD + 1: return 'Glass'                                  # rear window between the buttresses
        return 'Body_Deck'
    if 2780 <= fm <= 3060 and 2 <= j <= JB + 2: return 'GrilleSide'                 # side air intake ahead of the rear wheel

    if j < 1 and 1400 <= fm <= 3360: return 'Trim_Sill'
    if fm < 760 and j < JB: return 'Body_BumperF'
    if fm < 1400: return 'Body_Fender'
    if fm < 2960: return 'Body_Door'
    return 'Body_Quarter'

FINV = sorted((v, k) for k, v in WPLAN.items() if k <= FA)
def nose_depth(y, z, ymax):
    """nose ahead of station FA: splitter lip forward at z~160, face leans back up to the hood"""
    yy = y / ymax * interp(WPLAN, FA)
    f = interp({v: k for v, k in FINV}, yy)
    d = FA - f
    return max(4, d * interp(NOSEP, z))
NOSEP = {100: .8, 160: .92, 220: 1.0, 300: .97, 380: .9, 450: .8, 520: .66, 580: .5, 630: .32, 680: .14, 720: .03}   # profile: low tip, hood falls to it
def tail_depth(y, z, ymax):
    u = min(1, y / ymax)
    return max(4, 300 * interp(TAILP, z) * (1 - u ** 2.4))
TAILP = {130: .22, 250: .48, 380: .78, 500: .95, 600: 1.0, 700: .9, 770: .72, 830: .5, 870: .3, 900: .12, 930: .02}

NCOL = NSEG[3]
CAPF = {True: [0, .03, .12, .25, .37, .47, .6, .74, .87, 1], False: [0, .06, .18, .3, .42, .52, .64, .76, .88, 1]}
def cap_part(front, z, yf):
    """part by real height z and |y| fraction of the half width (0 = centre)"""
    if front:
        if z < 165: return 'Trim_Splitter'
        if z < 400: return 'GrilleLow' if yf < .55 else ('GrilleSide' if yf < .9 else 'Body_BumperF')
        if 490 <= z <= 545 and .45 <= yf <= .97: return 'Lamp_Front'        # slim lamp slit
        if z < 490: return 'Body_BumperF'
        return 'Body_Hood'
    if z < 330: return 'Trim_Diffuser'
    if 790 <= z <= 845: return 'Lamp_Rear'                                   # full-width light bar
    if 440 <= z <= 560 and yf < .27: return 'Plate_Rear'
    if 380 <= z <= 760 and yf > .8: return 'GrilleSide'                       # outer rear vents
    return 'Body_BumperR' if z < 760 else 'Body_Deck'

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
            zc = (a[k].co.z + a[k + 1].co.z + b[k].co.z + b[k + 1].co.z) / 4; yc = (abs(a[k].co.y) + abs(a[k + 1].co.y)) / 2
            t = cap_part(front, zc, yc / max(1, abs(rows[j][0].co.y)))
            tags.append((f, t))
    a, b = rows[JD], crown            # top strip: hood front / hatch top
    for k in range(NCOL):
        q = (a[k], a[k + 1], b[k + 1], b[k]) if not front else (a[k], b[k], b[k + 1], a[k + 1])
        if a[k] is b[k] or a[k + 1] is b[k + 1]:
            vs = [v for v in dict.fromkeys(q)]
            if len(vs) < 3: continue
            f = bm.faces.new(vs)
        else: f = bm.faces.new(q)
        tags.append((f, 'Body_Hood' if front else 'Body_Deck'))

def build(name='KZBody'):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    lay = bm.faces.layers.int.new('pn')
    rows, secs, tags = [], [], []
    for f in ST:
        sec = section(f); secs.append(sec)
        rows.append([bm.verts.new((L - f, y, z)) for j, (y, z) in enumerate(sec)])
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
paint(build())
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

def addon_obj(name, color, fill):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); fill(bm); bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.get(name)
    if ob: bpy.data.objects.remove(ob, do_unlink=True)
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
    mat = bpy.data.materials.get('g_' + name) or bpy.data.materials.new('g_' + name); mat.diffuse_color = color
    me.materials.append(mat); ob.scale = (.001, .001, .001)
    for p in me.polygons: p.use_smooth = False
    return ob
RIM = dict(spokes=10, r_hub=70, r_lip=252, r_face=234, face_y=100, hub_y=92, w_hub=34, w_rim=24, thick=24, twist=.42,
           pcd=0, lugs=1, lug_r=30, cap_r=26, disc=(82, 150, 22), cal=dict(r0=118, r1=168, ang=(100, 160), y=(2, 52)))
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
            ca, sa = math.cos(a0 + R.get('twist', 0) * t), math.sin(a0 + R.get('twist', 0) * t)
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

def wheels():
    for front in (True, False):
        for left in (True, False):
            tag = ('F' if front else 'R') + ('L' if left else 'R'); so = 1 if left else -1
            wf, wz, ra = WHEELS[0 if front else 1]; R = TYRE_R[0 if front else 1]; sc = R / 343.0
            ob = bpy.data.objects.new('Wheel_' + tag, rim_mesh('Wheel_' + tag, so)); bpy.context.scene.collection.objects.link(ob)
            ob.location = ((L - wf) / 1000, so * TRACK[0 if front else 1] / 1000, wz / 1000); ob.scale = (.001, .001, .001)
            make_tyre(ob)
            ob.scale = (.001 * sc, .001 * sc * (1.25 if front else 1.5), .001 * sc)       # 20-inch, wide supercar tyres (255 / 305)
            cb = bpy.data.objects.new('Caliper_' + tag, caliper_mesh('Caliper_' + tag, so, front)); bpy.context.scene.collection.objects.link(cb)
            cb.location = ob.location; cb.scale = ob.scale
wheels()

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