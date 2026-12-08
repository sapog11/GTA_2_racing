# Shared Blender helpers for procedural vehicles (planes_v2). Import inside Blender.
# Geometry is accumulated per "part" (a separate object, e.g. the propeller) and exported as one GLB.
import math, os
import bpy
from mathutils import Vector

# atlas: 20x20 "metre" canvas, top view in the middle band, left/right side views in the top/bottom bands
class Atlas:
    def __init__(self, x_off=0.0, side_z0=6.6, side_z1=-8.4, scale=1.0):
        self.xo, self.zl, self.zr, self.s = x_off, side_z0, side_z1, scale
    def top(self, x, y): return ((x - self.xo) * self.s, y * self.s)
    def side(self, x, z, s):
        return (-(x - self.xo) * self.s, self.zl + z * self.s) if s > 0 else ((x - self.xo) * self.s, self.zr + z * self.s)
    @staticmethod
    def uv(a): return ((a[0] + 10) / 20, (a[1] + 10) / 20)

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def mat(name, rgb=(0.5, 0.5, 0.5), metal=0.0, rough=0.5, emit=None, estr=0.0, alpha=1.0, tex=None, nrm=None, nrm_str=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = estr
    if alpha < 1:
        b.inputs['Alpha'].default_value = alpha
        try: m.surface_render_method = 'BLENDED'
        except Exception: m.blend_method = 'BLEND'
    if tex:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex)
        nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    if nrm:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(nrm); t.image.colorspace_settings.name = 'Non-Color'
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = nrm_str
        nt.links.new(t.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

class Builder:
    def __init__(self, mats, atlas=None, atlases=None):
        self.atlases = atlases or {}
        self.M = mats; self.MATS = list(mats.values()); self.MI = {k: self.MATS.index(v) for k, v in mats.items()}
        self.A = atlas or Atlas(); self.parts = {}; self.part = 'body'

    def use(self, part):
        self.part = part
        return self

    def _p(self):
        return self.parts.setdefault(self.part, dict(V=[], F=[], FM=[], FS=[], FUV=[]))

    def face_uv(self, pts, mode, m=None):
        A = self.atlases.get(m, self.A)
        if mode == 'top': return [A.uv(A.top(p[0], p[1])) for p in pts]
        n = Vector((0, 0, 0))
        for i in range(len(pts)):
            a, b = Vector(pts[i]), Vector(pts[(i + 1) % len(pts)])
            n += Vector(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
        if n.length > 0: n.normalize()
        if mode == 'auto' and abs(n.y) > 0.5:
            cy = sum(p[1] for p in pts) / len(pts)          # side by position (robust to flipped windings)
            s = (1 if cy > 0 else -1) if abs(cy) > 1e-4 else (1 if n.y > 0 else -1)
            return [A.uv(A.side(p[0], p[2], s)) for p in pts]
        if mode == 'normal' and abs(n.y) > 0.5:
            return [A.uv(A.side(p[0], p[2], -1 if n.y > 0 else 1)) for p in pts]  # winding of lifting() faces is inward
        return [A.uv(A.top(p[0], p[1])) for p in pts]

    def add(self, verts, faces, m, smooth=True, mode='auto', uvs=None):
        P = self._p(); o = len(P['V']); P['V'].extend(verts)
        for f in faces:
            P['F'].append([o + i for i in f]); P['FM'].append(self.MI[m]); P['FS'].append(smooth)
            P['FUV'].append([uvs[i] for i in f] if uvs else self.face_uv([verts[i] for i in f], mode, m))

    def grid(self, rows, m, closed_u=True, smooth=True, flip=False, mode='auto', skip=None):
        n = len(rows[0]); verts = [p for r in rows for p in r]; faces = []
        for i in range(len(rows) - 1):
            for j in range(n if closed_u else n - 1):
                q = [i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j]
                if skip and skip([verts[k] for k in q]): continue
                faces.append(q[::-1] if flip else q)
        self.add(verts, faces, m, smooth, mode)

    def cap(self, ring, m, smooth=False, flip=False, centre=None, mode='auto'):
        c = centre or tuple(sum(p[k] for p in ring) / len(ring) for k in range(3))
        verts = list(ring) + [c]; n = len(ring)
        self.add(verts, [[i, (i + 1) % n, n] if not flip else [(i + 1) % n, i, n] for i in range(n)], m, smooth, mode)

    def lathe(self, profile, o, m, seg=24, smooth=True, cap_end=False, flip=False, sq=(1, 1), mode='auto'):
        """profile (t, r) along +X from origin o."""
        rows = [[(o[0] + t, o[1] + r * math.cos(2 * math.pi * k / seg) * sq[0], o[2] + r * math.sin(2 * math.pi * k / seg) * sq[1])
                 for k in range(seg)] for t, r in profile]
        self.grid(rows, m, smooth=smooth, flip=flip, mode=mode)
        if cap_end: self.cap(rows[-1], m, flip=flip, mode=mode)
        return rows

    def lathe_axis(self, profile, o, axis, m, seg=16, smooth=True, cap_end=False, flip=False):
        """lathe along an arbitrary axis vector."""
        ax = Vector(axis).normalized(); up = Vector((0, 0, 1)) if abs(ax.z) < 0.9 else Vector((1, 0, 0))
        u = ax.cross(up).normalized(); v = ax.cross(u)
        rows = [[tuple(Vector(o) + ax * t + (u * math.cos(2 * math.pi * k / seg) + v * math.sin(2 * math.pi * k / seg)) * r)
                 for k in range(seg)] for t, r in profile]
        self.grid(rows, m, smooth=smooth, flip=flip)
        if cap_end: self.cap(rows[-1], m, flip=flip)

    def box(self, c, s, m, rot_y=0.0, rot_z=0.0, rot_x=0.0, smooth=False, mode='auto'):
        cx, cy, cz = c; pts = []
        for x, y, z in [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]:
            X, Y, Z = x * s[0] / 2, y * s[1] / 2, z * s[2] / 2
            Y, Z = Y * math.cos(rot_x) - Z * math.sin(rot_x), Y * math.sin(rot_x) + Z * math.cos(rot_x)
            X, Z = X * math.cos(rot_y) + Z * math.sin(rot_y), -X * math.sin(rot_y) + Z * math.cos(rot_y)
            X, Y = X * math.cos(rot_z) - Y * math.sin(rot_z), X * math.sin(rot_z) + Y * math.cos(rot_z)
            pts.append((cx + X, cy + Y, cz + Z))
        self.add(pts, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], m, smooth, mode)

    def sphere(self, c, r, m, seg=16, rings=10, sc=(1, 1, 1), mode='auto'):
        rows = [[(c[0] + r * sc[0] * math.cos(math.pi * i / rings), c[1] + r * sc[1] * math.sin(math.pi * i / rings) * math.cos(2 * math.pi * k / seg),
                  c[2] + r * sc[2] * math.sin(math.pi * i / rings) * math.sin(2 * math.pi * k / seg)) for k in range(seg)] for i in range(1, rings)]
        self.grid(rows, m, mode=mode)
        self.cap(rows[0], m, True, flip=True, centre=(c[0] + r * sc[0], c[1], c[2]), mode=mode)
        self.cap(rows[-1], m, True, centre=(c[0] - r * sc[0], c[1], c[2]), mode=mode)

    # ---------- lifting surface with a symmetric NACA section
    @staticmethod
    def naca(s, t):
        return 5 * t * (0.2969 * math.sqrt(s) - 0.126 * s - 0.3516 * s * s + 0.2843 * s ** 3 - 0.1036 * s ** 4)

    def lifting(self, d, m='skin', mirror=True, nspan=10, nch=16, mode='top'):
        out = []
        for side in ((1, -1) if mirror else (1,)):
            P = lambda p: Vector((p[0], side * p[1], p[2]))
            rle, rte, tle, tte = P(d['rle']), P(d['rte']), P(d['tle']), P(d['tte'])
            nrm = (rte - rle).cross(tle - rle).normalized()
            spn = ((tle + tte) / 2 - (rle + rte) / 2).normalized(); chord = (rte - rle).normalized()
            ss = [0.5 * (1 - math.cos(math.pi * i / nch)) for i in range(nch + 1)]
            rows = []
            for i in range(nspan + 1):
                f = i / nspan; le, te = rle.lerp(tle, f), rte.lerp(tte, f); c = (te - le).length
                t = d['tr'] * (1 - f) + d['tt'] * f
                top = [le + (te - le) * s + nrm * self.naca(s, t) * c for s in ss]
                bot = [le + (te - le) * s - nrm * self.naca(s, t) * c for s in reversed(ss[1:-1])]
                rows.append([tuple(p) for p in top + bot])
            flip = chord.cross(spn).dot(nrm) > 0
            self.grid(rows, m, flip=flip, mode=mode); self.cap(rows[-1], m, flip=not flip, mode=mode)
            out.append((side, rle, rte, tle, tte, nrm))
        return out

    # ---------- build objects + export
    def build(self, smooth_angle=40):
        objs = []
        for name, P in self.parts.items():
            me = bpy.data.meshes.new(name); me.from_pydata(P['V'], [], P['F'])
            for m in self.MATS: me.materials.append(m)
            uvl = me.uv_layers.new(name='UVMap')
            for poly, mi, sm, uvs in zip(me.polygons, P['FM'], P['FS'], P['FUV']):
                poly.material_index = mi; poly.use_smooth = sm
                for li, u in zip(poly.loop_indices, uvs): uvl.data[li].uv = u
            me.validate(); me.update()
            ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob)
            bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
            try: bpy.ops.object.shade_smooth_by_angle(angle=math.radians(smooth_angle), keep_sharp_edges=True)
            except Exception as e: print('smooth fail', e)
            # drop unused material slots
            used = sorted({p.material_index for p in me.polygons})
            objs.append(ob)
        return objs

    def export(self, out, origins=None):
        """origins: {part_name: (x,y,z)} pivot for animated parts (e.g. propeller hub)."""
        objs = self.build()
        for ob in objs:
            if origins and ob.name in origins:
                o = Vector(origins[ob.name])
                ob.data.transform(__import__('mathutils').Matrix.Translation(-o)); ob.location = o
        body = next(o for o in objs if o.name == 'body')
        for ob in objs:
            if ob is not body: ob.parent = body
        tris = sum(len(p.vertices) - 2 for ob in objs for p in ob.data.polygons)
        print('TRIS', tris)
        bpy.ops.object.select_all(action='SELECT')
        bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', export_image_format='JPEG', export_jpeg_quality=88,
                                  use_selection=True, export_apply=True)
        bpy.ops.wm.save_as_mainfile(filepath=out.replace('.glb', '.blend'))
        print('EXPORTED', out, os.path.getsize(out))
