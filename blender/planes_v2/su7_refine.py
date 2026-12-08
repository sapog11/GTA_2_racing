# Su-7B: refine the Figma Weave (Tripo H3.1) image-to-3D result for the game.
# usage: blender -b --factory-startup --python su7_refine.py -- <tripo.glb> <out.glb>
# - orient nose +X, Z up, real size (17.4 m incl. boom), level the 4.3 deg nose-down pitch
# - remove the landing gear (gear legs / wheels are loose parts hanging below the airframe)
# - decimate to ~32k tris, textures 4K -> 2K JPEG, natural-metal material tweak
# - add emissive nav lights (red/green wingtips, white tail), anti-collision beacon, afterburner glow in the nozzle
import bpy, sys, math, os
from mathutils import Vector, Matrix

a = sys.argv[sys.argv.index('--') + 1:]
SRC, OUT = a[0], a[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
ob = [o for o in bpy.context.scene.objects if o.type == 'MESH'][0]
me = ob.data
me.transform(ob.matrix_world); ob.matrix_world = Matrix()
me.transform(Matrix.Rotation(math.radians(90), 4, 'Z'))
xs = [v.co.x for v in me.vertices]
me.transform(Matrix.Scale(17.4 / (max(xs) - min(xs)), 4))
me.transform(Matrix.Rotation(math.radians(-4.3), 4, 'Y'))
# centre: x mid, y symmetric, z at fuselage axis (~ nozzle centre)
vs = [v.co for v in me.vertices]
cx = (max(v.x for v in vs) + min(v.x for v in vs)) / 2
me.transform(Matrix.Translation((-cx, 0, 0)))

# ---- remove landing gear (loose parts below the airframe)
bpy.context.view_layer.objects.active = ob; ob.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
parts = [o for o in bpy.context.scene.objects if o.type == 'MESH']
GEAR_Z = float(os.environ.get('GEAR_Z', '-2.62'))
removed = 0
for o in parts:
    zs = [v.co.z for v in o.data.vertices]
    vv = [v.co for v in o.data.vertices]
    xc = (max(v.x for v in vv) + min(v.x for v in vv)) / 2; yc = abs((max(v.y for v in vv) + min(v.y for v in vv)) / 2)
    nose_leg = 3.9 < xc < 4.6 and yc < 0.3 and min(zs) < -1.75
    main_leg = -1.75 < xc < -0.85 and 1.5 < yc < 2.45 and min(zs) < -1.5
    if min(zs) < GEAR_Z or nose_leg or main_leg:
        bpy.data.objects.remove(o, do_unlink=True); removed += 1
print('REMOVED gear parts:', removed)
for o in [o for o in bpy.context.scene.objects if o.type == 'MESH']:
    vv = [v.co for v in o.data.vertices]
    mn_ = [min(v[i] for v in vv) for i in range(3)]; mx_ = [max(v[i] for v in vv) for i in range(3)]
    if mn_[2] < -1.7 and os.environ.get('LIST'):
        print('LOW %5d x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f' % (len(o.data.polygons), mn_[0], mx_[0], mn_[1], mx_[1], mn_[2], mx_[2]))
parts = [o for o in bpy.context.scene.objects if o.type == 'MESH']
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active; ob.name = 'Su7B'; me = ob.data

# ---- decimate
TARGET = int(os.environ.get('TRIS', '32000'))
tris = sum(len(p.vertices) - 2 for p in me.polygons)
if tris > TARGET:
    d = ob.modifiers.new('dec', 'DECIMATE'); d.ratio = TARGET / tris; d.use_collapse_triangulate = True
    bpy.ops.object.modifier_apply(modifier='dec')
print('TRIS', sum(len(p.vertices) - 2 for p in ob.data.polygons))

# ---- textures 2K, material tweak
for m in ob.data.materials:
    for n in m.node_tree.nodes:
        if n.type == 'TEX_IMAGE' and n.image and n.image.size[0] > 2048:
            n.image.scale(2048, 2048)
    b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)

# ---- repaint the bort number: wipe the garbled red marking on the nose sides, paint "27" (red, white outline)
import numpy as np
img = next(n.image for m in ob.data.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.name.startswith('Color'))
TW, TH = img.size; px = np.array(img.pixels[:], dtype=np.float32).reshape(TH, TW, 4)
mask = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'su7_bort27.png'))
# remove all red markings (stars) from the texture: red-dominant texels + their white rim -> inpaint with nearby metal
def boxblur(a, r):
    c = np.cumsum(np.cumsum(np.pad(a, ((r + 1, r), (r + 1, r)) + ((0, 0),) * (a.ndim - 2), mode='edge'), 0), 1)
    return (c[2 * r + 1:, 2 * r + 1:] - c[:-2 * r - 1, 2 * r + 1:] - c[2 * r + 1:, :-2 * r - 1] + c[:-2 * r - 1, :-2 * r - 1])
rgb = px[..., :3]
red = (rgb[..., 0] > rgb[..., 1] + 0.12) & (rgb[..., 0] > rgb[..., 2] + 0.12) & (rgb[..., 0] > 0.25)
mask_r = boxblur(red.astype(np.float32), 12) > 0.5      # dilate ~12 px to catch the white outline
keep = (~mask_r).astype(np.float32)
fill = rgb.copy()
for r in (6, 14, 30):
    num = boxblur(rgb * keep[..., None], r); den = boxblur(keep, r)[..., None]
    est = num / np.maximum(den, 1e-6)
    todo = mask_r & (den[..., 0] > 0.5)
    fill[todo] = est[todo]
    if r == 30: fill[mask_r & ~todo] = np.median(rgb[~mask_r], 0)
rgb[mask_r] = fill[mask_r]
px[..., :3] = rgb
print('STARS removed texels:', int(mask_r.sum()))
nimg = next((n.image for m in ob.data.materials for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image and n.image.name.startswith('Normal')), None)
if nimg is not None and tuple(nimg.size) == (TW, TH):
    npx = np.array(nimg.pixels[:], dtype=np.float32).reshape(TH, TW, 4)
    nf = npx[..., :3].copy()
    for r in (6, 14, 30):
        e = boxblur(nf * keep[..., None], r) / np.maximum(boxblur(keep, r), 1e-6)[..., None]
        npx[..., :3][mask_r] = e[mask_r]
    nimg.pixels[:] = npx.ravel(); nimg.update(); print('normal map cleaned')
MW, MH = mask.size; mk = np.array(mask.pixels[:], dtype=np.float32).reshape(MH, MW, 4)[::-1]   # row 0 = top
NX, NZ, NHt = float(os.environ.get('BX', '5.05')), float(os.environ.get('BZ', '-0.97')), 0.9
WIPE = (4.25, 5.85, -1.5, -0.45)   # x0, x1, z0, z1 of the old garbled marking
acc = []
NW = NHt * MW / MH
uvl = ob.data.uv_layers.active.data
for poly in ob.data.polygons:
    n = poly.normal
    if abs(n.y) < 0.55: continue
    cen = poly.center
    if not (3.4 < cen.x < 6.2 and -1.45 < cen.z < 0.05): continue
    side = 1 if n.y > 0 else -1
    li = list(poly.loop_indices)
    for k in range(1, len(li) - 1):
        tri = [li[0], li[k], li[k + 1]]
        U = np.array([uvl[t].uv[:] for t in tri]) * [TW, TH]
        P = np.array([ob.data.vertices[ob.data.loops[t].vertex_index].co[:] for t in tri])
        x0, y0 = np.floor(U.min(0)).astype(int); x1, y1 = np.ceil(U.max(0)).astype(int)
        if x1 - x0 > 200 or y1 - y0 > 200: continue
        xs_, ys_ = np.meshgrid(np.arange(x0, x1 + 1), np.arange(y0, y1 + 1))
        q = np.stack([xs_.ravel() + .5, ys_.ravel() + .5], 1)
        T = np.array([U[1] - U[0], U[2] - U[0]]).T
        if abs(np.linalg.det(T)) < 1e-9: continue
        bc = np.linalg.solve(T, (q - U[0]).T).T; l1, l2 = bc[:, 0], bc[:, 1]; l0 = 1 - l1 - l2
        ins = (l0 >= -0.02) & (l1 >= -0.02) & (l2 >= -0.02)
        if not ins.any(): continue
        qx = xs_.ravel()[ins] % TW; qy = ys_.ravel()[ins] % TH
        W3 = l0[ins, None] * P[0] + l1[ins, None] * P[1] + l2[ins, None] * P[2]
        acc.append((qx, qy, W3, side))
allc = np.concatenate([px[a[1], a[0], :3][(a[2][:, 0] > WIPE[0]) & (a[2][:, 0] < WIPE[1]) & (a[2][:, 2] > WIPE[2]) & (a[2][:, 2] < WIPE[3])] for a in acc])
med = np.median(allc, 0) if len(allc) else np.array([.6, .6, .62])
for qx, qy, W3, side in acc:
        inw = (W3[:, 0] > WIPE[0]) & (W3[:, 0] < WIPE[1]) & (W3[:, 2] > WIPE[2]) & (W3[:, 2] < WIPE[3])
        cc = px[qy, qx, :3]
        dev = np.abs(cc.mean(1) - med.mean()) > 0.09
        cc[inw & dev] = med * (0.97 + 0.06 * np.random.rand((inw & dev).sum(), 1))
        px[qy, qx, :3] = cc
for qx, qy, W3, side in acc:
        c = px[qy, qx, :3]
        red = (c[:, 0] > c[:, 1] + 0.08) & (c[:, 0] > c[:, 2] + 0.08)
        g = (c[:, 1] + c[:, 2]) / 2
        c[red] = np.stack([g[red] * 1.02, g[red], g[red] * 1.03], 1)
        gx = (W3[:, 0] - (NX - NW / 2)) / NW if side < 0 else ((NX + NW / 2) - W3[:, 0]) / NW
        gy = ((NZ + NHt / 2) - W3[:, 2]) / NHt
        ok = (gx >= 0) & (gx < 1) & (gy >= 0) & (gy < 1)
        mx_ = np.clip((gx * MW).astype(int), 0, MW - 1); my_ = np.clip((gy * MH).astype(int), 0, MH - 1)
        fill = ok & (mk[my_, mx_, 0] > 0.5); outl = ok & (mk[my_, mx_, 1] > 0.5) & ~fill
        c[outl] = [0.93, 0.93, 0.9]; c[fill] = [0.78, 0.06, 0.08]
        px[qy, qx, :3] = c
img.pixels[:] = px.ravel()
img.update()
print('BORT painted')

# ---- lights & glow
vs = [v.co for v in ob.data.vertices]
mn = Vector([min(v[i] for v in vs) for i in range(3)]); mx = Vector([max(v[i] for v in vs) for i in range(3)])
def emat(name, rgb, s):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Emission Color'].default_value = (*rgb, 1)
    b.inputs['Emission Strength'].default_value = s; return m
def ball(loc, r, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=r, location=loc)
    o = bpy.context.active_object; o.data.materials.append(m); return o
def tip(side):
    """wingtip = vertex with extreme y"""
    v = max(vs, key=lambda v: side * v.y); return v
extra = []
for side, col in ((1, (1, 0.05, 0.05)), (-1, (0.05, 1, 0.2))):
    t = tip(side); extra.append(ball((t.x, t.y - side * 0.02, t.z + 0.02), 0.07, emat('Nav' + str(side), col, 6)))
# tail light: rearmost point of the fin (highest z region at the back)
fin = max((v for v in vs if v.z > mx.z - 0.6), key=lambda v: -v.x)
extra.append(ball((fin.x - 0.03, 0, fin.z - 0.1), 0.06, emat('NavWhite', (1, 1, 1), 5)))
# beacon on the spine
spine = [v for v in vs if abs(v.y) < 0.12 and abs(v.x - 1.0) < 0.15]
if spine:
    z = max(v.z for v in spine); extra.append(ball((1.0, 0, z + 0.03), 0.06, emat('Beacon', (1, 0.1, 0.05), 5)))
# afterburner glow disc inside the nozzle (rear of fuselage, centred on its ring)
core = [v for v in vs if abs(v.y) < 0.9 and abs(v.z + 0.4) < 1.0]
nx_ = min(v.x for v in core)
ring = [v for v in core if v.x < nx_ + 0.3]
if ring:
    cy = sum(v.y for v in ring) / len(ring); cz = (max(v.z for v in ring) + min(v.z for v in ring)) / 2
    r = (max(v.y for v in ring) - min(v.y for v in ring)) / 2 * 0.72
    bpy.ops.mesh.primitive_circle_add(vertices=32, radius=r, fill_type='NGON', location=(nx_ + 0.35, cy, cz), rotation=(0, math.radians(90), 0))
    g = bpy.context.active_object; g.data.materials.append(emat('Afterburner', (1, 0.42, 0.1), 3)); extra.append(g)
    print('NOZZLE', nx_, cy, cz, r)
bpy.ops.object.select_all(action='DESELECT')
for o in extra + [ob]: o.select_set(True)
bpy.context.view_layer.objects.active = ob; bpy.ops.object.join()
ob = bpy.context.view_layer.objects.active
vs = [ob.matrix_world @ v.co for v in ob.data.vertices]
print('BB', [round(min(v[i] for v in vs), 2) for i in range(3)], [round(max(v[i] for v in vs), 2) for i in range(3)])
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=88, use_selection=True)
print('EXPORTED', OUT, os.path.getsize(OUT))
