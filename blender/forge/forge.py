# FORGE: from-scratch car generator.  usage: blender -b -P forge.py -- <spec_name> <out.glb>
# A car is a SPEC (python dict in specs/<name>.py): side profile, plan width, zones, wheels, style.
# Pipeline: loft body from the spec -> classify faces into named parts -> cut arches -> inset glass (seals) -> details by ray casts -> wheels -> export glb
import bpy, bmesh, math, sys, os, importlib.util
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

argv = sys.argv[sys.argv.index('--') + 1:]
SPEC_NAME, OUT = argv[0], argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
spec_mod = importlib.util.spec_from_file_location('spec', os.path.join(HERE, 'specs', SPEC_NAME + '.py'))
SP = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(SP)
L = SP.L

# ------------------------------------------------------------------ helpers
def pchip(tbl):
    xs = sorted(tbl); ys = [tbl[x] for x in xs]; n = len(xs)
    d = [(ys[i + 1] - ys[i]) / (xs[i + 1] - xs[i]) for i in range(n - 1)]
    m = [d[0]] + [0 if d[i - 1] * d[i] <= 0 else 2 / (1 / d[i - 1] + 1 / d[i]) for i in range(1, n - 1)] + [d[-1]]
    def f(x):
        if x <= xs[0]: return ys[0]
        if x >= xs[-1]: return ys[-1]
        i = max(j for j in range(n - 1) if xs[j] <= x); h = xs[i + 1] - xs[i]; t = (x - xs[i]) / h
        h00 = 2 * t ** 3 - 3 * t ** 2 + 1; h10 = t ** 3 - 2 * t ** 2 + t; h01 = -2 * t ** 3 + 3 * t ** 2; h11 = t ** 3 - t ** 2
        return h00 * ys[i] + h10 * h * m[i] + h01 * ys[i + 1] + h11 * h * m[i + 1]
    return f
def lin(a, b, n): return [a + (b - a) * i / (n - 1) for i in range(n)]

ZB, ZTOP, W, BELT, RATIO = (pchip(SP.ZB), pchip(SP.ZTOP), pchip(SP.W), pchip(SP.BELT), pchip(SP.RATIO))
ZN = SP.ZN
CROWN = pchip(getattr(SP, 'CROWN', {0: 30, 9999: 30})); SHF = pchip(getattr(SP, 'SH', {0: 0, 9999: 0})); SMOOTH = getattr(SP, 'SMOOTH', 2)

# ------------------------------------------------------------------ materials (one per class, shared by parts)
MATS = {}
def mat(cls, col, metal=0.0, rough=.5, alpha=1.0, emit=None, coat=False):
    if cls in MATS: return MATS[cls]
    m = bpy.data.materials.new('m_' + cls); m.use_nodes = True; m.diffuse_color = col
    p = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    p.inputs['Base Color'].default_value = col; p.inputs['Metallic'].default_value = metal; p.inputs['Roughness'].default_value = rough
    p.inputs['Alpha'].default_value = alpha
    if alpha < 1:
        if hasattr(m, 'surface_render_method'): m.surface_render_method = 'BLENDED'
        if hasattr(m, 'blend_method'): m.blend_method = 'BLEND'
    if emit:
        p.inputs['Emission Color'].default_value = emit; p.inputs['Emission Strength'].default_value = 3.0
    if coat:
        for k, v in (('Coat Weight', 1.0), ('Coat Roughness', .05)):
            if k in p.inputs: p.inputs[k].default_value = v
    MATS[cls] = m; return m
def cls_of(part):
    n = part
    if n.startswith('Body'): return 'paint'
    if n == 'Glass': return 'glass'
    if n == 'Glass_Lens': return 'lens'
    if n.startswith('Chrome'): return 'chrome'
    if n == 'Lamp_Turn': return 'amber'
    if n.startswith('Lamp_Rear'): return 'lamp_red'
    if n.startswith(('Lamp_Drl', 'Lamp_Bulb', 'Lamp_Opt')): return 'drl'
    if n.startswith('Glow'): return 'glow'
    if n == 'Plate_White': return 'white'
    if n == 'Plate_Blue': return 'blue'
    return 'dark'
def class_material(part):
    c = cls_of(part); P = SP.PAINT
    return {'paint': lambda: mat('paint', P, .5, .25, coat=True), 'glass': lambda: mat('glass', (.006, .008, .011, 1), 0, .06),
            'lens': lambda: mat('lens', (.1, .13, .17, 1), 0, .05, .3), 'chrome': lambda: mat('chrome', (.8, .82, .85, 1), .9, .2),
            'amber': lambda: mat('amber', (.9, .42, .03, 1), 0, .3), 'lamp_red': lambda: mat('lamp_red', (.3, .01, .015, 1), 0, .2, emit=(.6, .02, .02, 1)),
            'drl': lambda: mat('drl', (.8, .9, 1, 1), 0, .2, emit=(.8, .9, 1, 1)), 'glow': lambda: mat('glow', SP.GLOW, 0, .3, emit=SP.GLOW),
            'white': lambda: mat('white', (.9, .9, .9, 1), 0, .4), 'blue': lambda: mat('blue', (.03, .15, .6, 1), 0, .4),
            'dark': lambda: mat('dark', (.02, .02, .024, 1), 0, .8)}[c]()

# ------------------------------------------------------------------ body loft
def chaikin(pts, tags, it=2):
    for _ in range(it):
        np_, nt = [pts[0]], [tags[0]]
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            np_ += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]; nt += [tags[i], tags[i]]
        np_.append(pts[-1]); nt.append(tags[-1]); pts, tags = np_, nt
    return pts, tags

def section(f):
    zb, zt, w = ZB(f), ZTOP(f), W(f)
    zbelt = min(BELT(f), zt - 60); wr = w * RATIO(f); crown = CROWN(f); sh = SHF(f)
    zs = max(zb + 125, zbelt - 70); zs = min(zs, (zb + zbelt) / 2 + 20)
    ctrl = [(0, zb), (w * .78, zb), (w * .97, zb + 45), (w, zb + 115), (w + sh, zs), (w, zbelt), (wr, zt - crown), (0, zt)]
    tags = [0, 1, 2, 3, 3, 4, 5, 5]
    return chaikin(ctrl, tags, SMOOTH)

def part_of(f, tag):
    Z = ZN; sill = Z['door0'] - 100 <= f <= Z['door1'] + 100
    if tag <= 1: return 'Dark_Floor'
    if tag == 5:
        if f < Z['wsb']: return 'Body_Hood'
        if f <= Z['wst']: return 'Glass'
        if f < Z['rg0']: return 'Body_Roof'
        if f <= Z['rg1']: return 'Glass'
        return 'Body_Hatch'
    if tag == 4:
        if f < Z['wsb']: return 'Body_Fender'
        if f < Z['mt0']: return 'Body_Pillar'
        if f < Z['gl0']: return 'Trim_Pillar'
        if f <= Z['gl1']: return 'Glass'
        return 'Body_Quarter'
    if f < 420: return 'Body_BumperF'
    if f > L - 420: return 'Body_BumperR'
    if tag == 2 and sill: return 'Trim_Sill'
    if f < Z['door0']: return 'Body_Fender'
    if f <= Z['door1']: return 'Body_Door'
    return 'Body_Quarter'

bpy.ops.wm.read_factory_settings(use_empty=True)
base_f = list(range(0, L + 1, 50)) + [0, 8, 24, 50, 90, 140, L - 8, L - 24, L - 90, L - 140]
extra = [v for k, v in ZN.items() if isinstance(v, (int, float)) and 0 < v < L] + [SP.WHEELS[0][0], SP.WHEELS[1][0]]
STN = sorted(set(base_f + extra))
bm = bmesh.new(); PARTS = []; PIDX = {}
def pidx(name):
    if name not in PIDX: PIDX[name] = len(PARTS); PARTS.append(name)
    return PIDX[name]
rings = []; half_idx = None; htags = None
for f in STN:
    pts, tags = section(f); n = len(pts)
    ring = [(pts[i][0], pts[i][1]) for i in range(n)] + [(-pts[i][0], pts[i][1]) for i in range(n - 2, 0, -1)]
    hi = list(range(n)) + list(range(n - 2, 0, -1)); half_idx, htags = hi, tags
    x = L - f
    rings.append([bm.verts.new((x, y, z)) for y, z in ring])
M = len(rings[0])
for i in range(len(STN) - 1):
    fm = (STN[i] + STN[i + 1]) / 2
    for k in range(M):
        k2 = (k + 1) % M
        t = htags[min(half_idx[k], half_idx[k2])] if abs(half_idx[k] - half_idx[k2]) <= 1 else 5
        fc = bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
        fc.material_index = pidx(part_of(fm, t))
for ring, nm in ((rings[0], 'Body_BumperR'), (rings[-1], 'Body_BumperF')):
    fc = bm.faces.new(ring[::-1] if nm == 'Body_BumperF' else ring); fc.material_index = pidx(nm)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
me = bpy.data.meshes.new('Body'); bm.to_mesh(me); bm.free()
body = bpy.data.objects.new('Body', me); bpy.context.scene.collection.objects.link(body)
for nm in PARTS: me.materials.append(class_material(nm) if False else bpy.data.materials.new('p_' + nm))

# ------------------------------------------------------------------ wheel arches (boolean) + well liners
def cutter(cx, cz, r, y0, y1, sign):
    bmc = bmesh.new(); N = 48
    ring = lambda y: [bmc.verts.new((cx + r * math.cos(2 * math.pi * k / N), y, cz + r * math.sin(2 * math.pi * k / N))) for k in range(N)]
    a, b = ring(sign * y0), ring(sign * y1)
    for k in range(N): bmc.faces.new((a[k], a[(k + 1) % N], b[(k + 1) % N], b[k]))
    bmc.faces.new(a[::-1]); bmc.faces.new(b)
    bmesh.ops.recalc_face_normals(bmc, faces=bmc.faces)
    m2 = bpy.data.meshes.new('cut'); bmc.to_mesh(m2); bmc.free()
    ob = bpy.data.objects.new('cut', m2); bpy.context.scene.collection.objects.link(ob); return ob
bpy.context.view_layer.objects.active = body
liner_slot = pidx('Dark_WellLiner'); me.materials.append(bpy.data.materials.new('p_Dark_WellLiner'))
for (wf, wr_) in SP.WHEELS:
    for sg in (1, -1):
        cu = cutter(L - wf, SP.WHEEL_Z, wr_ + SP.ARCH_GAP, 560, 1200, sg)
        cu.data.materials.append(me.materials[liner_slot])
        md = body.modifiers.new('b', 'BOOLEAN'); md.object = cu; md.operation = 'DIFFERENCE'; md.solver = 'EXACT'
        bpy.ops.object.modifier_apply(modifier=md.name)
        bpy.data.objects.remove(cu, do_unlink=True)

# ------------------------------------------------------------------ glass inset: real seal groove around every window
bm = bmesh.new(); bm.from_mesh(body.data)
gi = [i for i, m in enumerate(body.data.materials) if m.name == 'p_Glass']
if gi:
    gfaces = [f for f in bm.faces if f.material_index == gi[0]]
    res = bmesh.ops.inset_region(bm, faces=gfaces, thickness=14, depth=-7, use_even_offset=True, use_boundary=True)
    seal_slot = pidx('Trim_GlassSeal')
    if len(body.data.materials) <= seal_slot: body.data.materials.append(bpy.data.materials.new('p_Trim_GlassSeal'))
    for f in res['faces']: f.material_index = seal_slot
for f in bm.faces: f.smooth = True
bm.to_mesh(body.data); bm.free()

# ------------------------------------------------------------------ details by ray casts
# ------------------------------------------------------------------ panel seams: dark hairline ribbons along every edge between two different Body_* parts
def build_seams():
    mnames = [m.name[2:] for m in body.data.materials]
    bms = bmesh.new(); bms.from_mesh(body.data); bms.edges.ensure_lookup_table(); out = bmesh.new(); n_ = 0
    for e in bms.edges:
        if len(e.link_faces) != 2: continue
        a, b = (mnames[f.material_index] for f in e.link_faces)
        if a == b or not (a.startswith('Body') and b.startswith('Body')): continue
        v0, v1 = e.verts; d = (v1.co - v0.co).normalized()
        for v in (v0, v1): pass
        nrm0, nrm1 = v0.normal, v1.normal
        w = 4.0
        q = []
        for v, nv in ((v0, nrm0), (v1, nrm1)):
            across = d.cross(nv).normalized()
            q += [out.verts.new(v.co + nv * .35 - across * w), out.verts.new(v.co + nv * .35 + across * w)]
        out.faces.new((q[0], q[1], q[3], q[2])); n_ += 1
    bms.free(); return out
SEAMS = build_seams()

bvh = BVHTree.FromObject(body, bpy.context.evaluated_depsgraph_get())
DET = {}      # part name -> bmesh
OPT = {}
def obm(name):
    if name not in OPT: OPT[name] = bmesh.new()
    return OPT[name]
def dbm(name):
    if name not in DET: DET[name] = bmesh.new()
    return DET[name]
def ray(o, d):
    d = Vector(d).normalized(); loc, nor, i, dist = bvh.ray_cast(Vector(o), d)
    if loc is None: return None, None
    if nor.dot(d) > 0: nor = -nor
    return loc, nor
def strip(bm_, P, N, w, h, off=0.0, closed=False, taper=0):
    n = len(P); rg = []
    for i in range(n):
        a = P[(i + 1) % n] if (closed or i < n - 1) else P[i]; b = P[i - 1] if (closed or i > 0) else P[i]
        t = (a - b).normalized(); nr = N[i]; bn = nr.cross(t).normalized(); ww = w
        if taper and not closed:
            e = min(i, n - 1 - i)
            if e < taper: ww = w * (.45 + .55 * e / taper)
        c = P[i] + nr * off
        rg.append([bm_.verts.new(c - bn * ww / 2), bm_.verts.new(c + bn * ww / 2), bm_.verts.new(c + bn * ww / 2 + nr * h), bm_.verts.new(c - bn * ww / 2 + nr * h)])
    for i in range(n if closed else n - 1):
        A, B = rg[i], rg[(i + 1) % n]
        for k in range(4): bm_.faces.new((A[k], B[k], B[(k + 1) % 4], A[(k + 1) % 4]))
    if not closed: bm_.faces.new(rg[0][::-1]); bm_.faces.new(rg[-1])
def patch(bm_, poly, direction, org_x, off, rings_n=4):
    """flat-ish patch on the surface for a (y,z) polygon, projected along `direction` from x=org_x; domed by off at the centre"""
    cy = sum(p[0] for p in poly) / len(poly); cz = sum(p[1] for p in poly) / len(poly); rg = []
    for r in range(rings_n + 1):
        t = 1 - r / rings_n; row = []
        for y, z in poly:
            yy, zz = cy + (y - cy) * t, cz + (z - cz) * t
            P, N = ray((org_x, yy, zz), direction)
            if P is None: return False
            row.append(bm_.verts.new(P + N * (off * (1 - t * t) + .3)))
        rg.append(row)
    n = len(poly)
    for a, b in zip(rg, rg[1:]):
        for k in range(n): bm_.faces.new((a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]))
    return True

def lathe(bmx, prof, sg, mi, N=40, closed=True):
    """revolve profile [(radius, y_offset)] around the local y axis (the axle); outward = sg"""
    rg = [[bmx.verts.new((rad * math.cos(2 * math.pi * a / N), yo * sg, rad * math.sin(2 * math.pi * a / N))) for rad, yo in prof] for a in range(N)]
    m_ = len(prof)
    for a in range(N):
        A, B = rg[a], rg[(a + 1) % N]
        for j in range(m_ if closed else m_ - 1):
            fc = bmx.faces.new((A[j], A[(j + 1) % m_], B[(j + 1) % m_], B[j])); fc.material_index = mi
def make_wheel(tag, cx, cy, cz, sg, r, width=255, style='spokes'):
    bmx = bmesh.new(); rr = r * .67; w2 = width / 2
    lathe(bmx, [(rr, -w2 * .82), (rr + 55, -w2 * .98), (r - 18, -w2 * .95), (r, -w2 * .55), (r, w2 * .55), (r - 18, w2 * .95), (rr + 55, w2 * .98), (rr, w2 * .82)], sg, 0)          # tyre
    lathe(bmx, [(rr, w2 * .82), (rr - 8, w2 * .9), (rr * .62, w2 * .72), (rr * .2, w2 * .78), (1, w2 * .8)], sg, 1, closed=False)                                              # dished rim face
    lathe(bmx, [(rr, -w2 * .82), (rr * .96, -w2 * .5), (rr, w2 * .82)], sg, 2, closed=False)                                                                                      # barrel
    lathe(bmx, [(rr * .45, w2 * .2), (rr * .84, w2 * .2), (rr * .84, w2 * .3), (rr * .45, w2 * .3)], sg, 3)                                                                       # brake disc
    lathe(bmx, [(1, w2 * .82), (rr * .18, w2 * .82), (rr * .18, w2 * .9), (1, w2 * .9)], sg, 4)                                                                                     # hub cap
    nsp = SP.SPOKES
    for s in range(nsp):                                                                         # spokes: raised blades from hub to rim
        a = 2 * math.pi * s / nsp; ca, sa = math.cos(a), math.sin(a); vs = []
        for rad, hw, yo in ((rr * .2, 22, w2 * .9), (rr * .95, 14, w2 * .86)):
            for dy in (0, 9):
                for sd in (-1, 1):
                    px, pz = rad * ca - sd * hw * sa, rad * sa + sd * hw * ca
                    vs.append(bmx.verts.new((px, (yo + dy) * sg, pz)))
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            fc = bmx.faces.new([vs[i] for i in q]); fc.material_index = 1
    bmesh.ops.recalc_face_normals(bmx, faces=bmx.faces)
    for v in bmx.verts: v.co = Vector((v.co.x * k_, v.co.y * k_, v.co.z * k_))
    me_ = bpy.data.meshes.new('Wheel_' + tag); bmx.to_mesh(me_); bmx.free()
    for nm_, col_, mt_, rg_ in (('Tyre_Rubber', (.018, .018, .02, 1), 0, .92), ('Rim_Alloy', SP.RIM, .6, .3), ('Rim_Barrel', (.015, .015, .018, 1), .6, .4), ('Brake_Disc', (.3, .3, .31, 1), .7, .4), ('Lug_Chrome', (.85, .85, .87, 1), .9, .15)):
        me_.materials.append(mat(nm_, col_, mt_, rg_))
    for p in me_.polygons: p.use_smooth = True
    ob = bpy.data.objects.new('Wheel_' + tag, me_); bpy.context.scene.collection.objects.link(ob)
    ob.location = (cx * k_ - 0.5, cy * k_, cz * k_)
    # caliper
    cb = bmesh.new()
    for a0 in (-.35, .35):
        pass
    vs = [cb.verts.new((x, y * sg, z)) for x, y, z in ((rr * .3, w2 * .22, -rr * .85), (rr * .3, w2 * .34, -rr * .85), (rr * .75, w2 * .34, -rr * .55), (rr * .75, w2 * .22, -rr * .55),
                                                      (rr * .3, w2 * .22, -rr * .5), (rr * .3, w2 * .34, -rr * .5), (rr * .75, w2 * .34, -rr * .25), (rr * .75, w2 * .22, -rr * .25))]
    for q in ((0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)): cb.faces.new([vs[i] for i in q])
    bmesh.ops.recalc_face_normals(cb, faces=cb.faces)
    for v in cb.verts: v.co = Vector((v.co.x * k_, v.co.y * k_, v.co.z * k_))
    mc = bpy.data.meshes.new('Caliper_' + tag); cb.to_mesh(mc); cb.free(); mc.materials.append(mat('Brake_Caliper', (.6, .04, .04, 1), .2, .35))
    oc = bpy.data.objects.new('Caliper_' + tag, mc); bpy.context.scene.collection.objects.link(oc); oc.location = ob.location
    return ob
k_ = 1.0 / float(L)

SP.details(globals())
if len(SEAMS.faces): DET['Trim_Gap'] = SEAMS

# ------------------------------------------------------------------ split into parts + wheels
def finish_part(name, bmx):
    bmesh.ops.recalc_face_normals(bmx, faces=bmx.faces)
    for f in bmx.faces: f.smooth = name.startswith(('Body', 'Glass', 'Lamp', 'Chrome', 'Glow'))
    m2 = bpy.data.meshes.new(name); bmx.to_mesh(m2); bmx.free(); m2.materials.append(class_material(name))
    ob = bpy.data.objects.new(name, m2); bpy.context.scene.collection.objects.link(ob); return ob
bpy.context.view_layer.objects.active = body
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='MATERIAL'); bpy.ops.object.mode_set(mode='OBJECT')
for ob in list(bpy.data.objects):
    if ob.type == 'MESH' and ob.name.startswith('Body') and ob.data.materials:
        used = {p.material_index for p in ob.data.polygons}
        mname = ob.data.materials[next(iter(used))].name[2:] if used else None
        if not mname: bpy.data.objects.remove(ob, do_unlink=True); continue
        ob.name = mname; ob.data.materials.clear(); ob.data.materials.append(class_material(mname))
for nm, bmx in DET.items(): finish_part(nm, bmx)
SP.wheels(globals())
if hasattr(SP, 'opts'):
    SP.opts(globals())
    if hasattr(SP, 'opts2'): SP.opts2(globals())
    for nm, bmx in OPT.items(): finish_part(nm, bmx)

# ------------------------------------------------------------------ export (game units: length 1.0, nose +X, centred)
S = float(L); k = 1.0 / S
for ob in bpy.data.objects:
    if ob.type != 'MESH' or ob.name.startswith('Wheel_') or ob.name.startswith('Caliper_'): continue
    me_ = ob.data
    for v in me_.vertices: v.co = Vector((v.co.x * k - 0.5, v.co.y * k, v.co.z * k))
import json
if hasattr(SP, 'TUNE'): json.dump({'car': SPEC_NAME, 'slots': SP.TUNE}, open(OUT.replace('.glb', '_tune.json'), 'w'), ensure_ascii=False, indent=1)
isopt = lambda o: "_Opt_" in o.name
for ob in bpy.data.objects: ob.select_set(ob.type == "MESH" and not isopt(ob))
if os.path.exists(OUT): os.remove(OUT)
bpy.ops.export_scene.gltf(filepath=OUT, export_format="GLB", use_selection=True, export_yup=True, export_apply=True)
OPTOUT = OUT.replace(".glb", "_opt.glb")
if any(isopt(o) for o in bpy.data.objects):
    for ob in bpy.data.objects: ob.select_set(ob.type == "MESH" and isopt(ob))
    bpy.ops.export_scene.gltf(filepath=OPTOUT, export_format="GLB", use_selection=True, export_yup=True, export_apply=True)
tris = sum(len(p.vertices) - 2 for ob in bpy.data.objects if ob.type == 'MESH' for p in ob.data.polygons)
print('FORGE_OK', SPEC_NAME, 'parts', len([o for o in bpy.data.objects if o.type == 'MESH']), 'tris', tris, 'mats', len(MATS), os.path.getsize(OUT))
