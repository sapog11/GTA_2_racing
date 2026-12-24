"""City trees made in Blender (runs headless: pip install bpy pillow).
usage: trees.py clump <lime|limew|spruce|sprucew> <work>   renders the branch picture (Cycles, transparent)
       trees.py tree  <lime|limew|spruce|sprucew> <work>   builds the near model + far crossed cards -> <work>/out/*.glb
'w' = winter. Model is 1 unit high, base at 0; the game scales it."""
import bpy, sys, math, random, os
from mathutils import Vector, Matrix, Quaternion
MODE, KIND, WD = sys.argv[1:4]
WIN = KIND.endswith('w'); SPR = KIND.startswith('spruce')
rnd = random.Random({'lime': 11, 'spruce': 5}[KIND.rstrip('w')])
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

def mesh(name, V, F, mat, uv=None, col=None, nor=None, mats=None):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F)
    for m in (mat if isinstance(mat, list) else [mat]): me.materials.append(m)
    if mats: me.polygons.foreach_set('material_index', mats)
    if uv:
        l = me.uv_layers.new(name='UVMap')
        for i, lp in enumerate(me.loops): l.data[i].uv = uv[i]
    if col:
        c = me.color_attributes.new(name='Col', type='BYTE_COLOR', domain='CORNER')
        for i in range(len(me.loops)): c.data[i].color = (*col[me.loops[i].vertex_index], 1)
    if nor: me.normals_split_custom_set_from_vertices(nor)
    me.validate(); ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); return ob

def flat(name, rgb, rough=.9, trans=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = .15
    if trans: b.inputs['Transmission Weight'].default_value = 0
    return m

def light(sun=2.2, amb=.75):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.93, .97, 1, 1); w.node_tree.nodes['Background'].inputs[1].default_value = amb
    s = bpy.data.objects.new('sun', bpy.data.lights.new('sun', 'SUN')); s.data.energy = sun; s.data.angle = .35; s.rotation_euler = (math.radians(28), math.radians(18), 0); sc.collection.objects.link(s)

def render(path, w, h, loc, rot, size, spp=40):
    c = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(c); c.data.type = 'ORTHO'; c.data.ortho_scale = size; c.location = loc; c.rotation_euler = rot; c.data.clip_end = 100; sc.camera = c
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = spp; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 4; sc.cycles.transparent_max_bounces = 40
    r.film_transparent = True; r.resolution_x, r.resolution_y = w, h; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; r.filepath = path; r.threads_mode = 'FIXED'; r.threads = 2
    bpy.ops.render.render(write_still=True)

def tube(V, F, UV, C, pts, rad, sides, shade=lambda p: 1.0, cap=False, vs=3.0):
    """pts/rad polyline -> tube; UV per face corner"""
    rings = []; up = Vector((0, 0, 1)); prev = None; L = 0
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized() if prev is None else (prev - d * prev.dot(d)).normalized(); prev = a; b = d.cross(a)
        if i: L += (p - pts[i - 1]).length
        base = len(V)
        for k in range(sides):
            t = k / sides * math.tau; q = p + (a * math.cos(t) + b * math.sin(t)) * rad[i]; V.append(q); s = shade(q); C.append((s, s, s))
        rings.append((base, L))
    for (a0, l0), (a1, l1) in zip(rings, rings[1:]):
        for k in range(sides):
            k2 = (k + 1) % sides; F.append((a0 + k, a0 + k2, a1 + k2, a1 + k)); u0, u1 = k / sides, (k + 1) / sides; UV += [(u0, l0 * vs), (u1, l0 * vs), (u1, l1 * vs), (u0, l1 * vs)]

# ---------------------------------------------------------------- branch picture
def grow(p, d, ln, r, lvl, out, wob=.25, n=5):
    pts, rad = [p.copy()], [r]
    for i in range(n):
        d = (d + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-.6, .9))) * wob * .5).normalized(); p = p + d * ln / n; pts.append(p.copy()); rad.append(r * (1 - .75 * (i + 1) / n))
    out.append((pts, rad, lvl, d)); return pts, d

def clump():
    light(1.5 if WIN else 2.4, .62 if WIN else .8); bark = flat('b', (.10, .07, .05)); snow = flat('s', (.86, .9, .97), .6)
    br = []
    if not SPR:  # a fan of twigs seen from the side, filling a disc
        for k in range(9):
            a = math.radians(-115 + 230 * k / 8 if WIN else -160 + 320 * k / 8) + rnd.uniform(-.1, .1); d = Vector((math.sin(a), rnd.uniform(-.35, .35), math.cos(a)))
            pts, _ = grow(Vector((0, 0, -.12)), d, rnd.uniform(.8, .98), .016, 0, br, .3, 7)
            for i in range(1, 7):
                for s in (-1, 1):
                    dd = (pts[i] - pts[i - 1]).normalized(); q = Quaternion((0, 1, 0), s * rnd.uniform(.5, 1.1)) @ dd; q.y += rnd.uniform(-.5, .5)
                    p2, _ = grow(pts[i], q.normalized(), rnd.uniform(.2, .36) * (1.15 - i * .09), .008, 1, br, .4, 4)
                    if WIN:
                        for j in (1, 2, 3):
                            q2 = Quaternion((0, 1, 0), rnd.choice((-1, 1)) * rnd.uniform(.5, 1.1)) @ (p2[j] - p2[j - 1]).normalized(); grow(p2[j], q2, rnd.uniform(.07, .15), .0045, 2, br, .4, 3)
    else:  # flat drooping spruce branch: axis along +x, twigs to both sides (seen from above)
        ax = [Vector((-.97 + 1.92 * i / 14, 0, .02 * math.sin(i))) for i in range(15)]; br.append((ax, [.022 * (1 - i / 17) for i in range(15)], 0, Vector((1, 0, 0))))
        for i in range(1, 15):
            w = .78 * math.sin(math.pi * min(1, (i + 1.5) / 15.5)) ** .7 * (1 - .35 * i / 14) + .06
            for s in (-1, 1):
                for h in (0, .5):
                    p = ax[i] + Vector((-.13 * h, 0, 0)); a = math.radians(rnd.uniform(38, 55)); d = Vector((math.cos(a), s * math.sin(a), rnd.uniform(-.1, .1))); grow(p, d, w * rnd.uniform(.75, 1.05), .008, 1, br, .12, 6)
    V, F, UV, C = [], [], [], []
    for pts, rad, lvl, _ in br: tube(V, F, UV, C, pts, rad, 6 if lvl == 0 else 4)
    mesh('tw', V, F, bark)
    if WIN and not SPR:  # snow lying on the upper side of every twig
        V, F, UV, C = [], [], [], []
        for pts, rad, lvl, _ in br:
            if lvl == 2 and rnd.random() < .45: continue
            k = [max(r * .95, .0042) * rnd.uniform(.7, 1.25) for r in rad]; tube(V, F, UV, C, [p + Vector((0, .002, r * 1.0)) for p, r in zip(pts, k)], k, 5)
        mesh('sn', V, F, snow)
    if not SPR and not WIN:
        pal = [flat('l%d' % i, c, .55) for i, c in enumerate([(.055, .13, .022), (.075, .17, .03), (.11, .22, .04), (.16, .27, .055), (.045, .10, .02)])]
        V, F, MI = [], [], []
        def leaf(p, d, s):
            d = d.normalized(); sd = d.cross(Vector((rnd.uniform(-.6, .6), 1, rnd.uniform(-.6, .6)))).normalized(); up = sd.cross(d); b = len(V)
            for t, w, z in ((0, 0, 0), (.25, .36, .03), (.6, .34, .03), (1, 0, -.08)):
                if w: V.extend([p + d * s * t + sd * s * w + up * s * z, p + d * s * t, p + d * s * t - sd * s * w + up * s * z])
                else: V.append(p + d * s * t + up * s * z)
            F.extend([(b, b + 1, b + 2), (b, b + 2, b + 3), (b + 1, b + 4, b + 5, b + 2), (b + 2, b + 5, b + 6, b + 3), (b + 4, b + 7, b + 5), (b + 5, b + 7, b + 6)]); MI.extend([rnd.randrange(5)] * 6)
        for pts, rad, lvl, _ in br:
            for i in range(2 if lvl == 0 else 0, len(pts)):
                for _k in range(3 if lvl else 2):
                    a = rnd.uniform(0, math.tau); d = Vector((math.cos(a), rnd.uniform(-.7, .3), math.sin(a) - .25)); leaf(pts[i] + Vector((rnd.uniform(-.03, .03), rnd.uniform(-.05, .05), rnd.uniform(-.03, .03))), d, rnd.uniform(.085, .145))
        mesh('lf', V, F, pal, mats=MI)
    if SPR:
        pal = [flat('n%d' % i, c, .6) for i, c in enumerate([(.018, .055, .028), (.026, .075, .034), (.038, .10, .042), (.06, .13, .05)])]
        V, F, MI = [], [], []
        for pts, rad, lvl, _ in br:
            for a, b in zip(pts, pts[1:]):
                n = max(3, int((b - a).length / .0085)); d = (b - a).normalized()
                for i in range(n):
                    p = a.lerp(b, i / n)
                    for s in (-1, 1, rnd.choice((-1, 1))):
                        sd = Vector((-d.y, d.x, 0)) * s; q = (d * rnd.uniform(.5, 1) + sd * rnd.uniform(.6, 1) + Vector((0, 0, rnd.uniform(-.2, .7)))).normalized(); ln = rnd.uniform(.05, .08); w = d.cross(q).cross(q).normalized() * .0042; k = len(V)
                        V.extend([p + w, p - w, p + q * ln]); F.append((k, k + 1, k + 2)); MI.append(rnd.randrange(4))
        mesh('nd', V, F, pal, mats=MI)
        if WIN:  # snow pillows on the twigs
            V, F, UV, C = [], [], [], []
            for pts, rad, lvl, _ in br:
                if lvl and rnd.random() < .5: continue
                m = len(pts)
                k = [(.0165 if lvl else .02) * rnd.uniform(.65, 1.2) * (1 - .6 * i / m) for i in range(m)]; k[0] *= .5; k[-1] = .004
                tube(V, F, UV, C, [p + Vector((0, 0, .02)) for p in pts], k, 7)
            ob = mesh('sn', V, F, snow)
        render(f'{WD}/tex/{KIND}.png', 512, 512, (0, 0, 5), (0, 0, 0), 2.0, 48)
    else: render(f'{WD}/tex/{KIND}.png', 512, 512, (0, -5, .16 if WIN else 0), (math.pi / 2, 0, 0), 1.96, 48)

# ---------------------------------------------------------------- model
def texmat(name, path, alpha, vcol=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(path)
    b.inputs['Roughness'].default_value = 1; b.inputs['Metallic'].default_value = 0; b.inputs['Specular IOR Level'].default_value = 0
    if vcol:
        a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; x = nt.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; nt.links.new(t.outputs[0], x.inputs[6]); nt.links.new(a.outputs[0], x.inputs[7]); nt.links.new(x.outputs[2], b.inputs['Base Color'])
    else: nt.links.new(t.outputs[0], b.inputs['Base Color'])
    if alpha:
        r = nt.nodes.new('ShaderNodeMath'); r.operation = 'ROUND'; nt.links.new(t.outputs[1], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Alpha']); m.use_backface_culling = False
    else: m.use_backface_culling = True
    return m

def card(V, F, UV, C, N, p, u, v, su, sv, sh, nf, seg=1):
    """picture plane, centre p, axes u,v; nf(q) = lighting normal"""
    b = len(V)
    for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        q = p + u * su * a + v * sv * c; V.append(q); s = sh(q); C.append((s, s, s)); N.append(nf(q))
    F.append((b, b + 1, b + 2, b + 3)); UV.extend([(0, 0), (1, 0), (1, 1), (0, 1)])

def tree():
    bark = texmat('Bark', f'{WD}/tex/bark.jpg', False); leaves = texmat('Leaves', f'{WD}/tex/{KIND}.png', True)
    V, F, UV, C = [], [], [], []; LV, LF, LU, LC, LN = [], [], [], [], []
    if SPR:
        tube(V, F, UV, C, [Vector((0, 0, z)) for z in (0, .03, .4, .97)], [.024, .017, .011, .002], 6, lambda q: .55 if q.z > .12 else .9, vs=4)
        nf = lambda q: Vector((q.x, q.y, .16)).normalized(); T = 19
        for t in range(T):
            f = t / (T - 1); z = .17 + .77 * f ** .95; R = .30 * (1 - f) ** .8 + .03; n = 11 if t < 7 else 9 if t < 12 else 6 if t < 16 else 4; drop = math.radians(30 - 55 * f)
            for k in range(n):
                a = (k + (t % 2) * .5) / n * math.tau + rnd.uniform(-.2, .2); r = R * rnd.uniform(.78, 1.12); o = Vector((math.cos(a), math.sin(a), 0)); dr = drop + rnd.uniform(-.12, .12); u = (o * math.cos(dr) - Vector((0, 0, 1)) * math.sin(dr)).normalized(); s = Vector((0, 0, 1)).cross(o); w = u.cross(s)
                p = Vector((0, 0, z)) + u * r * .5; sh = lambda q: min(1, .3 + .72 * Vector((q.x, q.y)).length / max(R, .05))
                for tw in (.45, -.75): card(LV, LF, LU, LC, LN, p - Vector((0, 0, .008 if tw < 0 else 0)), u, (s * math.cos(tw) + w * math.sin(tw)).normalized(), r * .55, max(r * .43, .045), sh, nf)
        for k in range(3):
            a = k * math.pi / 3; card(LV, LF, LU, LC, LN, Vector((0, 0, .925)), Vector((0, 0, 1)), Vector((math.cos(a), math.sin(a), 0)), .08, .035, lambda q: 1, nf)
    else:
        cc = Vector((0, 0, .635)); RX, RZ = .335, .365; ell = lambda q: math.sqrt(((q.x - cc.x) / RX) ** 2 + ((q.y - cc.y) / RX) ** 2 + ((q.z - cc.z) / RZ) ** 2)
        shade = lambda q: .95 if q.z < .28 else (.8 if WIN else .5)
        tr = [Vector((0, 0, -.01)), Vector((.002, 0, .03)), Vector((.006, .004, .16)), Vector((-.004, .01, .30)), Vector((.012, 0, .46)), Vector((0, -.01, .64)), Vector((.015, .005, .84))]; rr = [.042, .029, .023, .020, .015, .009, .003]
        tube(V, F, UV, C, tr, rr, 8, shade, vs=3.2); ends = []
        def lim(p, d, ln, r, n, w=.3):
            pts, rad = [p.copy()], [r]
            for i in range(n):
                d = (d + Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-.5, .9))) * w * .5).normalized(); q = p + d * ln / n
                if ell(q) > .86: break
                p = q; pts.append(p.copy()); rad.append(r * (1 - .72 * (i + 1) / n))
            return pts, rad, d
        for k in range(11):
            z = .27 + .045 * k; i = max(j for j in range(len(tr) - 1) if tr[j].z <= z); f = (z - tr[i].z) / (tr[i + 1].z - tr[i].z); p = tr[i].lerp(tr[i + 1], f); a = k * 2.4 + rnd.uniform(-.3, .3); el = math.radians(28 + 4.2 * k)
            d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el))); pts, rad, _ = lim(p, d, .36 - .012 * k, .0125 - .0006 * k, 5, .28); tube(V, F, UV, C, pts, rad, 5, shade); ends.append(pts[-1])
            for i in range(1, len(pts)):
                for s in ((-1, 1) if i > 1 else (rnd.choice((-1, 1)),)):
                    d2 = (Quaternion((0, 0, 1), s * rnd.uniform(.5, 1.1)) @ (pts[i] - pts[i - 1]).normalized() + Vector((0, 0, rnd.uniform(-.1, .5)))).normalized(); p2, r2, _ = lim(pts[i], d2, rnd.uniform(.12, .2), rad[i] * .6, 3, .4)
                    if len(p2) > 1: tube(V, F, UV, C, p2, r2, 3, shade); ends.append(p2[-1])
        # crown: branch pictures on the shell and inside
        pos = []
        for i in range(74 if not WIN else 60):
            y = 1 - (i + .5) * 2 / (74 if not WIN else 60); r = math.sqrt(1 - y * y); a = i * 2.39996; k = rnd.uniform(.62, .82); pos.append(cc + Vector((math.cos(a) * r * RX, math.sin(a) * r * RX, y * RZ * (1 if y > 0 else .8))) * k)
        for i in range(14): pos.append(cc + Vector((rnd.uniform(-1, 1) * RX, rnd.uniform(-1, 1) * RX, rnd.uniform(-1, 1) * RZ)) * .33)
        nf = lambda q: ((q - cc) + Vector((0, 0, .10))).normalized()
        sh = lambda q: max(.36, min(1.05, (.42 + .5 * ell(q)) * (.74 + .3 * (q.z - .3) / .7))) if not WIN else max(.75, min(1, .7 + .3 * ell(q)))
        for p in pos:
            o = (p - cc); o = Vector((o.x / RX, o.y / RX, o.z / RZ)).normalized(); v = (o * .8 + Vector((0, 0, .75)) + Vector((rnd.uniform(-.4, .4), rnd.uniform(-.4, .4), 0))).normalized(); a = rnd.uniform(0, math.tau); u = v.cross(Vector((math.cos(a), math.sin(a), .1))).normalized(); s = rnd.uniform(.105, .14) * (1.12 if WIN else 1); card(LV, LF, LU, LC, LN, p, u, v, s, s, sh, nf)
    ob = mesh('Bark', V, F, bark, UV, C); [setattr(q, 'use_smooth', True) for q in ob.data.polygons]; lo = mesh('Leaves', LV, LF, leaves, LU, LC, LN)
    print('TRIS', KIND, sum(len(q.vertices) - 2 for o in (ob, lo) for q in o.data.polygons), 'cards', len(LF), 'height', max(q.z for q in LV))
    exp(f'{WD}/out/{KIND}.glb')
    # far version: pictures of the model itself on 3 crossed planes + one from above
    for m in (bark, leaves):  # unlit pictures: the game lights them itself
        nt = m.node_tree; b = nt.nodes['Principled BSDF']; src = b.inputs['Base Color'].links[0].from_socket; e = nt.nodes.new('ShaderNodeEmission'); nt.links.new(src, e.inputs[0]); out = nt.nodes['Material Output']
        if m is leaves:
            x = nt.nodes.new('ShaderNodeMixShader'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(b.inputs['Alpha'].links[0].from_socket, x.inputs[0]); nt.links.new(tr.outputs[0], x.inputs[1]); nt.links.new(e.outputs[0], x.inputs[2]); nt.links.new(x.outputs[0], out.inputs[0])
        else: nt.links.new(e.outputs[0], out.inputs[0])
    S = 1.04
    for i, a in enumerate((0, 60, 120)):
        t = math.radians(a); render(f'{WD}/tex/{KIND}_v{i}.png', 512, 512, (math.sin(t) * 5, -math.cos(t) * 5, .5), (math.pi / 2, 0, t), S, 24)
    render(f'{WD}/tex/{KIND}_v3.png', 512, 512, (0, 0, 5), (0, 0, 0), S, 24)

def exp(p):
    bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', export_image_format='WEBP', export_image_quality=82, export_vertex_color='ACTIVE', export_active_vertex_color_when_no_material=True, export_animations=False, export_cameras=False, export_lights=False, export_yup=True)

def far():
    from PIL import Image
    at = Image.new('RGBA', (1024, 1024))
    for i in range(4): at.paste(bleed(Image.open(f'{WD}/tex/{KIND}_v{i}.png')), (i % 2 * 512, i // 2 * 512))
    at.save(f'{WD}/tex/{KIND}_far.png'); m = texmat('Cards', f'{WD}/tex/{KIND}_far.png', True, False); V, F, UV, N = [], [], [], []; S = .52
    cx = lambda i: (i % 2 * .5, .5 - i // 2 * .5)
    for i, a in enumerate((0, 60, 120)):
        t = math.radians(a); u = Vector((math.cos(t), math.sin(t), 0)); b = len(V); x, y = cx(i)
        for s, z in ((-1, -.02), (1, -.02), (1, 1.02), (-1, 1.02)): q = u * S * s + Vector((0, 0, z)); V.append(q); N.append((u * s * .55 + Vector((0, 0, .35 + z * .5))).normalized())
        F.append((b, b + 1, b + 2, b + 3)); UV.extend([(x, y), (x + .5, y), (x + .5, y + .5), (x, y + .5)])
    b = len(V); x, y = cx(3); V.extend([Vector((-S, -S, .5)), Vector((S, -S, .5)), Vector((S, S, .5)), Vector((-S, S, .5))]); N.extend([Vector((0, 0, 1))] * 4); F.append((b, b + 1, b + 2, b + 3)); UV.extend([(x, y), (x + .5, y), (x + .5, y + .5), (x, y + .5)])
    mesh('Cards', V, F, m, UV, None, N); exp(f'{WD}/out/{KIND}_lo.glb')

def bleed(im):
    """colour of the edge pixels spreads into the transparent area (no dark halo in mipmaps)"""
    from PIL import Image, ImageFilter
    im = im.convert('RGBA'); a = im.getchannel('A'); base = Image.new('RGB', im.size); base.paste(im.convert('RGB'), mask=a.point(lambda v: 255 if v > 200 else 0)); out = im.convert('RGB'); w = a.point(lambda v: 255 if v > 200 else 0); acc = base; aw = w
    import numpy as np
    c = np.asarray(base).astype(float); m = np.asarray(w).astype(float) / 255; res = np.asarray(out).astype(float); done = m > .5; res[~done] = 0
    for r in (2, 5, 12, 40, 140):
        cb = np.stack([np.asarray(Image.fromarray((c[..., k]).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float) for k in range(3)], -1); mb = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float) / 255
        ok = (~done) & (mb > .03); res[ok] = cb[ok] / mb[ok][:, None]; done |= ok
    if (~done).any(): res[~done] = c[m > .5].mean(0)
    r = Image.fromarray(res.clip(0, 255).astype('uint8')); r.putalpha(a); return r

if MODE == 'clump':
    clump(); from PIL import Image; p = f'{WD}/tex/{KIND}.png'; bleed(Image.open(p)).save(p)
elif MODE == 'tree': tree()
else: far()
