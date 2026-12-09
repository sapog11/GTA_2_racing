# High-detail tyre for ÚSTÍ racing (player/garage cars).
# Units: outer radius 1, bead (rim seat) radius .7, width 1 along Z (z -.5..+.5), +Z = outer sidewall (lettering).
# Real geometry: carcass lathe, 4 rows of directional tread blocks with circumferential grooves, rim-protector rib,
# raised sidewall lettering (fictional brand). Exported without Y-up conversion: three.js gets the axis on Z,
# same convention as tyreGeo() in r3.js.
# Run: blender -b -P blender/cars/tyre.py
import bpy, bmesh, math, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'models', 'parts')
SEG = 112          # carcass segments around
NB = 60            # tread blocks per row
FONT = 'C:/Windows/Fonts/arialbd.ttf'

bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, col, rough, metal=0.0):
    m = bpy.data.materials.new(name); b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m


RUB = mat('Rubber', (.028, .028, .032), .9)
TRD = mat('Tread', (.022, .022, .025), .95)
LET = mat('Letters', (.16, .16, .17), .75)


def link(name, bm, m, smooth=True, angle=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m)
    for p in me.polygons: p.use_smooth = smooth
    if angle:
        md = o.modifiers.new('wn', 'WEIGHTED_NORMAL'); md.keep_sharp = True
    return o


def P(r, a, z):
    return (r * math.cos(a), r * math.sin(a), z)


# ---------------- carcass: lathe profile (r, z), outer half mirrored ----------------
half = [(.700, .395), (.712, .445), (.735, .472), (.745, .488), (.760, .496), (.800, .503), (.850, .505), (.900, .497),
        (.935, .480), (.958, .455), (.970, .425), (.973, .40)]
prof = [(r, -z) for (r, z) in half] + [(.973, .0)] + [(r, z) for (r, z) in reversed(half)]
bm = bmesh.new(); rings = []
for i in range(SEG):
    a = i / SEG * 2 * math.pi
    rings.append([bm.verts.new(P(r, a, z)) for (r, z) in prof])
for i in range(SEG):
    A, B = rings[i], rings[(i + 1) % SEG]
    for k in range(len(prof) - 1):
        bm.faces.new((A[k], B[k], B[k + 1], A[k + 1]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
# normals must point away from the axis on the tread / outward on the sidewalls
cz = sum(f.calc_center_median().z for f in bm.faces)
if sum(((f.calc_center_median().x * f.normal.x + f.calc_center_median().y * f.normal.y)) for f in bm.faces) < 0:
    bmesh.ops.reverse_faces(bm, faces=bm.faces)
link('carcass', bm, RUB)


# ---------------- tread blocks ----------------
def block(bm, a0, a1, z0, z1, skew, r_top_in, r_top_out, chamfer=.012):
    """hexahedron block in (angle, z), sheared by `skew` (radians per unit z) for a directional pattern.
    top surface slightly chamfered: inner ring of the top face sits lower at the edges."""
    rb = .968
    def ang(a, z): return a + skew * z
    cs = []
    for (a, z) in ((a0, z0), (a1, z0), (a1, z1), (a0, z1)):
        rt = r_top_in + (r_top_out - r_top_in) * ((abs(z) - .03) / .41 if abs(z) > .03 else 0)
        cs.append((ang(a, z), z, rt))
    bot = [bm.verts.new(P(rb, a, z)) for (a, z, rt) in cs]
    # chamfer: top edge ring (slightly lower) + inset top cap
    mid_a = sum(c[0] for c in cs) / 4; mid_z = sum(c[1] for c in cs) / 4
    edge = [bm.verts.new(P(rt - chamfer * .6, a, z)) for (a, z, rt) in cs]
    k = .82
    top = [bm.verts.new(P(rt, mid_a + (a - mid_a) * k, mid_z + (z - mid_z) * k)) for (a, z, rt) in cs]
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((bot[i], bot[j], edge[j], edge[i]))
        bm.faces.new((edge[i], edge[j], top[j], top[i]))
    bm.faces.new(top)


bm = bmesh.new(); pitch = 2 * math.pi / NB
rows = [(-.44, -.245, .0, -.55), (-.205, -.035, .5, -.9), (.035, .205, .5, .9), (.245, .44, .0, .55)]
for (z0, z1, off, skew) in rows:
    shoulder = abs(z0) > .2 and abs(z1) > .2
    for i in range(NB):
        a0 = (i + off) * pitch; a1 = a0 + pitch * (.74 if shoulder else .8)
        block(bm, a0, a1, z0, z1, skew, 1.0, .988 if shoulder else 1.0)
# shoulder lugs running onto the sidewall: short ribs between blocks, give the 'cut' look from the side
for s in (-1, 1):
    for i in range(NB):
        a = (i + .37) * pitch
        v = [bm.verts.new(P(r, a + da, s * z)) for (r, z) in ((.968, .44), (.962, .455)) for da in (-pitch * .1, pitch * .1)]
        w = [bm.verts.new(P(r - .01, a + da, s * (z + .012))) for (r, z) in ((.985, .435), (.97, .462)) for da in (-pitch * .1, pitch * .1)]
        for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
            bm.faces.new([(v + w)[q] for q in f])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
link('tread', bm, TRD, smooth=False)


# ---------------- sidewall lettering (outer side, +Z), twice around ----------------
def side_text(txt, ang0, size, rmid, lean=1):
    bpy.ops.object.text_add(); t = bpy.context.object; t.data.body = txt
    try: t.data.font = bpy.data.fonts.load(FONT)
    except Exception: pass
    t.data.size = size; t.data.extrude = .006; t.data.resolution_u = 2; t.data.bevel_depth = 0; t.data.align_x = 'CENTER'; t.data.align_y = 'CENTER'
    bpy.ops.object.convert(target='MESH'); o = bpy.context.object
    me = o.data
    for v in me.vertices:
        x, y, z = v.co
        a = ang0 - x / rmid                       # text runs clockwise seen from outside
        r = rmid + y
        zs = .505 - max(0, r - .85) * .22 - max(0, .80 - r) * .1
        v.co = (r * math.cos(a), r * math.sin(a), zs + z + .004)
    me.materials.clear(); me.materials.append(LET)
    md = o.modifiers.new('dec', 'DECIMATE'); md.ratio = .35
    bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='dec')
    return o


for k in range(2):
    base = k * math.pi
    side_text('ÚSTÍ GRIP', base + math.pi / 2, .075, .845)
    side_text('225/45 R17  94W', base + math.pi / 2 + 1.25, .045, .845)
    side_text('LABE SPORT', base + math.pi / 2 - 1.15, .045, .845)
# rim protector rib ring on both sides
for s in (-1, 1):
    bm = bmesh.new(); n = SEG; prof2 = [(.745, .488), (.755, .506), (.775, .51), (.79, .505)]
    R = [[bm.verts.new(P(r, i / n * 2 * math.pi, s * z)) for (r, z) in prof2] for i in range(n)]
    for i in range(n):
        A, B = R[i], R[(i + 1) % n]
        for q in range(len(prof2) - 1): bm.faces.new((A[q], B[q], B[q + 1], A[q + 1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum(f.normal.z * s for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    link('rib%d' % (s > 0), bm, RUB)

bpy.ops.object.select_all(action='SELECT')
for o in bpy.context.selected_objects: bpy.context.view_layer.objects.active = o
bpy.ops.object.join()
tot = sum(len(p.vertices) - 2 for p in bpy.context.object.data.polygons)
print('tyre tris', tot)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, 'tyre_hd.glb'), export_format='GLB', use_selection=True, export_apply=True, export_yup=False)
