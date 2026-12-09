# City props for ÚSTÍ, modelled in metres, origin at ground centre, front = -Y (Blender) = +Z in glTF.
# In game they are instanced with scale 13 (px per metre).
# Run: python blender/city/props_tex.py ; blender -b -P blender/city/props.py
import bpy, bmesh, math, os
H = os.path.dirname(os.path.abspath(__file__)); TEX = os.path.join(H, 'tex'); OUT = os.path.join(H, '..', '..', 'public', 'models', 'city')


def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, col, rough=.6, metal=0., tex=None, emit=0):
    m = bpy.data.materials.new(name); b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if tex:
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(TEX, tex))
        m.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
        if emit: m.node_tree.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit
    return m


MESH = {}  # material -> bmesh (one mesh per material keeps draw calls low)


def B(m):
    if m.name not in MESH: MESH[m.name] = (bmesh.new(), m)
    return MESH[m.name][0]


def box(m, x0, x1, y0, y1, z0, z1, uvface=None):
    bm = B(m); v = [bm.verts.new((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    fs = [bm.faces.new([v[i] for i in f]) for f in [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]]
    lay = bm.loops.layers.uv.get('UV') or bm.loops.layers.uv.new('UV')
    for f in fs:
        f.normal_update(); n = f.normal
        for l in f.loops:
            c = l.vert.co
            if uvface and abs(n.y) > .5: l[lay].uv = ((c.x - x0) / (x1 - x0) * (1 if n.y < 0 else -1), (c.z - z0) / (z1 - z0))
            elif uvface and abs(n.x) > .5: l[lay].uv = ((c.y - y0) / (y1 - y0) * (1 if n.x > 0 else -1), (c.z - z0) / (z1 - z0))
            else: l[lay].uv = (.02, .02)
    return fs


def cyl(m, p0, p1, r, seg=8):
    """cylinder between two points"""
    bm = B(m); import mathutils
    a = mathutils.Vector(p0); b = mathutils.Vector(p1); d = (b - a); L = d.length; z = d.normalized()
    x = z.orthogonal().normalized(); y = z.cross(x)
    ra = [bm.verts.new(a + (x * math.cos(t) + y * math.sin(t)) * r) for t in [i / seg * 2 * math.pi for i in range(seg)]]
    rb = [bm.verts.new(v.co + d) for v in ra]
    for i in range(seg):
        j = (i + 1) % seg; bm.faces.new((ra[i], ra[j], rb[j], rb[i]))
    bm.faces.new(list(reversed(ra))); bm.faces.new(rb)


def finish(name):
    objs = []
    for k, (bm, m) in MESH.items():
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        me = bpy.data.meshes.new(k); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(k, me); me.materials.append(m)
        bpy.context.collection.objects.link(o); objs.append(o)
    MESH.clear()
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, name + '.glb'), export_format='GLB', use_selection=True, export_yup=True, export_apply=True)
    print(name, sum(len(p.vertices) - 2 for o in objs for p in o.data.polygons), 'tris')


# ---------------- playground (10 x 8 m) ----------------
def playground():
    reset()
    RUB = mat('Rubber', (.55, .16, .12), .95); SAND = mat('Sand', (.78, .68, .48), 1); WOOD = mat('Wood', (.45, .28, .14), .8)
    RED = mat('Red', (.8, .1, .08), .45); YEL = mat('Yellow', (.95, .72, .05), .45); BLU = mat('Blue', (.1, .3, .75), .45)
    STEEL = mat('Steel', (.6, .62, .65), .35, .8); GRN = mat('Green', (.15, .55, .2), .5)
    box(RUB, -5, 5, -4, 4, 0, .04)
    # swing: A-frames at x=-4.2 and -1.4, bar at 2.4 m
    for x in (-4.2, -1.4):
        for s in (-1, 1): cyl(STEEL, (x, s * .9, 0), (x, 0, 2.4), .05)
    cyl(BLU, (-4.3, 0, 2.4), (-1.3, 0, 2.4), .07)
    for xs in (-3.5, -2.1):
        for dx in (-.22, .22): cyl(STEEL, (xs + dx, 0, 2.38), (xs + dx, 0, .5), .012, 4)
        box(RED, xs - .26, xs + .26, -.11, .11, .44, .5)
    # slide tower: platform 1.5 m, roof, ladder, chute
    tx, ty = 2, 1.5
    for dx in (-.6, .6):
        for dy in (-.6, .6): box(WOOD, tx + dx - .06, tx + dx + .06, ty + dy - .06, ty + dy + .06, 0, 2.7)
    box(WOOD, tx - .7, tx + .7, ty - .7, ty + .7, 1.45, 1.55)
    for s in (-1, 1): box(GRN, tx - .66, tx + .66, ty + s * .63 - .03, ty + s * .63 + .03, 1.55, 2.1)
    bm = B(RED); v = [bm.verts.new(p) for p in ((tx - .85, ty - .85, 2.6), (tx + .85, ty - .85, 2.6), (tx + .85, ty + .85, 2.6), (tx - .85, ty + .85, 2.6), (tx, ty, 3.3))]
    for i in range(4): bm.faces.new((v[i], v[(i + 1) % 4], v[4]))
    bm.faces.new(v[3::-1])
    for s in (-1, 1): box(STEEL, tx - .7 - .9, tx - .7, ty + s * .3 - .03, ty + s * .3 + .03, 0, 0, None) if False else None
    for k in range(6):  # ladder on -x side
        z = .25 * k + .2; box(WOOD, tx - 1.2 + k * .08, tx - 1.1 + k * .08, ty - .32, ty + .32, z, z + .05)
    for s in (-1, 1): cyl(WOOD, (tx - 1.25, ty + s * .35, 0), (tx - .7, ty + s * .35, 1.5), .05, 6)
    # chute: curved trough from platform (+x side) down to ground
    bm = B(YEL); N = 10; prev = None
    for i in range(N + 1):
        t = i / N; x = tx + .7 + t * 2.6; z = 1.5 - 1.3 * (t * t * (3 - 2 * t)) ; ring = []
        for a in range(7):
            th = math.pi * a / 6; ring.append(bm.verts.new((x, ty + math.cos(th) * .35, z + .1 - math.sin(th) * .18 + (.18 if a in (0, 6) else 0))))
        if prev:
            for a in range(6): bm.faces.new((prev[a], prev[a + 1], ring[a + 1], ring[a]))
        prev = ring
    # sandbox with wooden border
    sx, sy = 2.2, -2.2
    box(SAND, sx - 1.4, sx + 1.4, sy - 1.1, sy + 1.1, 0, .18)
    for s in (-1, 1):
        box(WOOD, sx - 1.5, sx + 1.5, sy + s * 1.15 - .1, sy + s * 1.15 + .1, 0, .3)
        box(WOOD, sx + s * 1.45 - .1, sx + s * 1.45 + .1, sy - 1.1, sy + 1.1, 0, .3)
    # spring riders
    for (x, y, m) in ((-2.6, -2.4, GRN), (-1.2, -2.6, YEL)):
        cyl(STEEL, (x, y, 0), (x, y, .45), .06, 6); box(m, x - .35, x + .35, y - .12, y + .12, .45, .7); box(m, x + .2, x + .38, y - .1, y + .1, .7, 1.0)
    # bench + fence posts around
    box(WOOD, -4.6, -3.0, 3.3, 3.7, .42, .48); box(WOOD, -4.6, -3.0, 3.66, 3.72, .48, .9)
    for x in (-4.5, -3.1): box(STEEL, x - .03, x + .03, 3.3, 3.7, 0, .42)
    for i in range(21):
        x = -5 + i * .5
        for y in (-4, 4):
            if not (y == -4 and -1 < x < 1): box(GRN, x - .03, x + .03, y - .03, y + .03, 0, .9)
    for y in (-4, 4):
        box(GRN, -5, -1, y - .03, y + .03, .8, .86) if y == -4 else box(GRN, -5, 5, y - .03, y + .03, .8, .86)
        if y == -4: box(GRN, 1, 5, y - .03, y + .03, .8, .86)
    for x in (-5, 5):
        for i in range(17): box(GRN, x - .03, x + .03, -4 + i * .5 - .03, -4 + i * .5 + .03, 0, .9)
        box(GRN, x - .03, x + .03, -4, 4, .8, .86)
    finish('playground')


# ---------------- shipping container 12.2 x 2.44 x 2.59 ----------------
def container(name, tex, col):
    reset()
    P = mat('Paint', col, .7); L = mat('Logo', (1, 1, 1), .7, tex=tex); S = mat('Frame', tuple(c * .6 for c in col), .6, .3)
    X, Y, Z = 6.1, 1.22, 2.59
    box(P, -X + .1, X - .1, -Y + .06, Y - .06, .1, Z - .1)
    for s in (-1, 1):  # corrugation ribs
        for i in range(48):
            x = -X + .3 + i * .245; box(P, x, x + .1, s * Y - .05, s * Y + .05, .12, Z - .12)
    box(L, -X + .3, X - .3, -Y - .06, -Y - .055, .25, Z - .25, True); box(L, -X + .3, X - .3, Y + .055, Y + .06, .25, Z - .25, True)
    for (x0, x1) in ((-X, -X + .15), (X - .15, X)):  # corner posts and rails
        for s in (-1, 1): box(S, x0, x1, s * Y - .08 if s > 0 else -Y, s * Y if s > 0 else -Y + .08, 0, Z)
    for z0 in (0, Z - .12):
        for s in (-1, 1): box(S, -X, X, s * Y - .08 if s > 0 else -Y, s * Y if s > 0 else -Y + .08, z0, z0 + .12)
    for y in (-.6, -.25, .25, .6): box(S, X - .02, X + .04, y - .02, y + .02, .15, Z - .15)  # door bars
    box(S, X - .01, X + .02, -.01, .01, .1, Z - .1)
    finish(name)


# ---------------- billboard 6 x 3 m on two posts, 5.5 m tall ----------------
def billboard(name, tex):
    reset()
    ST = mat('Steel', (.35, .36, .38), .4, .7); AD = mat('Ad', (1, 1, 1), .5, tex=tex, emit=.25); BK = mat('Back', (.15, .15, .16), .7)
    for x in (-1.6, 1.6): cyl(ST, (x, .1, 0), (x, .1, 2.6), .13, 8)
    box(BK, -3.15, 3.15, 0, .22, 2.45, 5.55)
    box(AD, -3, 3, -.02, 0, 2.6, 5.4, True)
    box(ST, -3.2, 3.2, -.6, .1, 2.35, 2.42)  # catwalk
    for i in range(4):
        x = -2.4 + i * 1.6; cyl(ST, (x, -.4, 5.7), (x, -.9, 5.55), .03, 5); box(ST, x - .12, x + .12, -1.0, -.82, 5.45, 5.6)  # lamps
    finish(name)


# ---------------- kiosk (trafika) 2.6 x 2 x 2.6 ----------------
def kiosk():
    reset()
    W = mat('Wall', (.85, .85, .8), .6); G = mat('Glass', (.25, .35, .4), .1, .2); SG = mat('Sign', (1, 1, 1), .5, tex='kiosk.png', emit=.3)
    R = mat('Roof', (.15, .45, .25), .5); M = mat('Mags', (.8, .5, .3), .8)
    box(W, -1.3, 1.3, -1, 1, 0, 2.3); box(G, -1.1, 1.1, -1.02, -1, 1.0, 2.0); box(W, -1.3, 1.3, -1.25, -1, .9, 1.0)
    box(M, -1.0, 1.0, -.98, -.9, 1.05, 1.6)
    box(R, -1.5, 1.5, -1.6, 1.2, 2.3, 2.45); box(SG, -1.3, 1.3, -1.62, -1.6, 2.45, 2.95, True); box(R, -1.3, 1.3, -1.6, -1.2, 2.45, 2.95)
    finish('kiosk')


# ---------------- far LOD tree, height 1, crown ~.75 wide (matches tree.glb) ----------------
def tree_lo():
    reset(); import random; random.seed(4)
    BK = mat('Bark', (.25, .17, .1), .9); LF = mat('Leaves', (.13, .3, .11), .85)
    cyl(BK, (0, 0, 0), (0, 0, .45), .04, 6)
    for (x, y, z, r) in ((0, 0, .62, .3), (.14, .08, .5, .2), (-.12, -.1, .52, .2), (.02, -.12, .78, .18)):
        bm = B(LF); g = bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)['verts']
        for v in g: v.co = (v.co.x * (1 + random.uniform(-.15, .15)) + x, v.co.y * (1 + random.uniform(-.15, .15)) + y, v.co.z * .9 * (1 + random.uniform(-.1, .1)) + z)
    finish('tree_lo')


# ---------------- factory chimney, 30 m, brick with steel rings + red/white top ----------------
def chimney():
    reset(); BR = mat('Brick', (.42, .2, .13), .9); RW = mat('Red', (.75, .1, .08), .6); WH = mat('White', (.9, .9, .88), .6); ST = mat('Steel', (.3, .3, .32), .5, .6)
    bm = B(BR); seg = 16; rings = []
    for (r, z) in ((1.9, 0), (1.5, 24)):
        rings.append([bm.verts.new((r * math.cos(i / seg * 6.283), r * math.sin(i / seg * 6.283), z)) for i in range(seg)])
    for i in range(seg): j = (i + 1) % seg; bm.faces.new((rings[0][i], rings[0][j], rings[1][j], rings[1][i]))
    for k, z in enumerate((24, 26, 28)):
        cyl(RW if k % 2 == 0 else WH, (0, 0, z), (0, 0, z + 2), 1.5 - k * .05, seg)
    bm = B(BR); top = [bm.verts.new((1.35 * math.cos(i / seg * 6.283), 1.35 * math.sin(i / seg * 6.283), 30.01)) for i in range(seg)]; bm.faces.new(top)
    for z in (6, 12, 18): cyl(ST, (0, 0, z), (0, 0, z + .25), 1.9 - z / 24 * .4 + .06, seg)
    box(BR, -2.6, 2.6, -2.6, 2.6, 0, 1.5)
    for k in range(12): box(ST, 1.85 - k * .016 * 0, 1.95, -.25, .25, 1.5 + k * 2, 1.6 + k * 2)  # ladder rungs
    finish('chimney')


# ---------------- industrial fence section 3 m (concrete posts, mesh, barbed wire) along X ----------------
def fence():
    reset(); CO = mat('Concrete', (.6, .6, .57), .9); MS = mat('Mesh', (.35, .37, .38), .5, .6); WI = mat('Wire', (.2, .2, .2), .5, .7)
    box(CO, -1.6, -1.4, -.1, .1, 0, 2.2); box(CO, -1.5, 1.5, -.08, .08, 0, .25)
    for i in range(14): x = -1.4 + i * .2; box(MS, x - .01, x + .01, -.01, .01, .25, 2.0)
    for z in (.25, .9, 1.5, 2.0): box(MS, -1.5, 1.5, -.015, .015, z, z + .03)
    box(CO, -1.6, -1.4, -.1, .45, 2.1, 2.2)
    for k, z in enumerate((2.15, 2.3)):
        box(WI, -1.5, 1.5, .15 + k * .12 - .01, .15 + k * .12 + .01, z, z + .015)
    finish('fence')


chimney()
fence()
tree_lo()
playground()
container('container_a', 'cont_a.png', (.55, .17, .1))
container('container_b', 'cont_b.png', (.1, .28, .5))
billboard('billboard_a', 'bb_a.png')
billboard('billboard_b', 'bb_b.png')
kiosk()
