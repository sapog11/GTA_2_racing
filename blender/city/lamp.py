# Historic post-top street lamp (cast iron, fluted pole, lantern with glowing glass). Height normalised to 1.
# blender -b --factory-startup --python blender/city/lamp.py -- out.glb
import bpy, bmesh, math, sys
from mathutils import Matrix, Vector
out = sys.argv[sys.argv.index('--') + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(n, c, met=0., r=.5, em=None, es=0., alpha=None):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = met; b.inputs['Roughness'].default_value = r
    if em: b.inputs['Emission Color'].default_value = (*em, 1); b.inputs['Emission Strength'].default_value = es
    if alpha is not None: b.inputs['Alpha'].default_value = alpha; m.blend_method = 'BLEND'
    return m


IRON = mat('Iron', (.035, .04, .045), .6, .45)
GOLD = mat('Trim', (.45, .36, .16), .9, .3)
GLASS = mat('LampGlass', (1., .85, .6), 0, .2, (1., .78, .45), 3.)
BULB = mat('Bulb', (1, .9, .7), 0, .3, (1., .85, .6), 8.)
parts = []


def lathe(name, prof, m, seg=24, flute=0):
    bm = bmesh.new(); rings = []
    for (r, z) in prof:
        ring = []
        for i in range(seg):
            a = i / seg * 2 * math.pi; rr = r * (1 + (flute * (.5 + .5 * math.cos(a * 8)) if flute else 0))
            ring.append(bm.verts.new((rr * math.cos(a), rr * math.sin(a), z)))
        rings.append(ring)
    for k in range(len(rings) - 1):
        for i in range(seg):
            bm.faces.new((rings[k][i], rings[k][(i + 1) % seg], rings[k + 1][(i + 1) % seg], rings[k + 1][i]))
    bm.faces.new(list(reversed(rings[0]))); bm.faces.new(rings[-1])
    return add(name, bm, m)


def add(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); parts.append(o); return o


def box(name, sx, sy, sz, loc, m, rot=0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(rot, 3, 'Z'))
    bmesh.ops.translate(bm, vec=loc, verts=bm.verts)
    o = add(name, bm, m)
    for p in o.data.polygons: p.use_smooth = False
    return o


# base: stepped plinth + bell, fluted shaft, collars
lathe('Base', [(.055, 0), (.055, .02), (.048, .025), (.048, .05), (.04, .06), (.036, .1), (.03, .14), (.022, .17), (.018, .19)], IRON, 8)
lathe('Shaft', [(.014, .19), (.011, .72), (.0105, .76)], IRON, 24, flute=.12)
lathe('Collar1', [(.0, .2), (.022, .2), (.024, .21), (.022, .22), (0, .22)], GOLD)
lathe('Collar2', [(.0, .6), (.017, .6), (.02, .61), (.017, .62), (0, .62)], GOLD)
lathe('Neck', [(.012, .76), (.02, .77), (.026, .785), (.032, .795), (.032, .805), (0, .805)], IRON)

# scroll brackets under the lantern
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    bm = bmesh.new(); pts = []
    for i in range(13):
        t = i / 12; r = .012 + .038 * t; z = .72 + .08 * t + .03 * math.sin(t * math.pi) * (1 - t)
        pts.append((r, z))
    prev = None
    for (r, z) in pts:
        c = Vector((r * math.cos(a), r * math.sin(a), z))
        q = [bm.verts.new(c + Vector(v) * .004) for v in ((1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0))]
        if prev:
            for i in range(4): bm.faces.new((prev[i], prev[(i + 1) % 4], q[(i + 1) % 4], q[i]))
        prev = q
    add('Bracket%d' % k, bm, IRON)

# lantern: tapered 4-sided frame with glass panes
Hb, Ht, rb, rt = .805, .925, .036, .055
lathe('LBottom', [(0, Hb - .006), (rb + .006, Hb - .006), (rb + .006, Hb + .004), (0, Hb + .004)], IRON, 4)
for k in range(4):
    a = k * math.pi / 2 + math.pi / 4
    bm = bmesh.new()
    for i in range(2):
        z = Hb if i == 0 else Ht; r = (rb if i == 0 else rt) * 1.42
        for dv in ((.003, .003), (-.003, .003), (-.003, -.003), (.003, -.003)):
            bm.verts.new((r * math.cos(a) + dv[0], r * math.sin(a) + dv[1], z))
    bm.verts.ensure_lookup_table(); v = bm.verts
    for i in range(4): bm.faces.new((v[i], v[(i + 1) % 4], v[4 + (i + 1) % 4], v[4 + i]))
    add('Post%d' % k, bm, IRON)
bm = bmesh.new(); ring = []
for z, r in ((Hb + .004, rb), (Ht - .004, rt)):
    ring.append([bm.verts.new((r * 1.38 * math.cos(k * math.pi / 2 + math.pi / 4), r * 1.38 * math.sin(k * math.pi / 2 + math.pi / 4), z)) for k in range(4)])
for i in range(4): bm.faces.new((ring[0][i], ring[0][(i + 1) % 4], ring[1][(i + 1) % 4], ring[1][i]))
g = add('Glass', bm, GLASS)
for p in g.data.polygons: p.use_smooth = False
lathe('Bulb', [(0, .83), (.014, .84), (.017, .86), (.012, .88), (0, .885)], BULB, 12)
# roof: flared cap, dome, finial
lathe('Roof', [(0, Ht), (rt * 1.55, Ht), (rt * 1.6, Ht + .008), (rt * 1.1, Ht + .03), (rt * .7, Ht + .05), (rt * .3, Ht + .062), (0, Ht + .065)], IRON, 4)
lathe('RoofTrim', [(0, Ht + .001), (rt * 1.62, Ht + .001), (rt * 1.62, Ht + .006), (0, Ht + .006)], GOLD, 4)
lathe('Finial', [(.006, Ht + .062), (.01, Ht + .07), (.006, Ht + .078), (.009, Ht + .085), (0, 1.)], GOLD, 12)

for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active = parts[0]
bpy.ops.export_scene.gltf(filepath=out, export_format='GLB', use_selection=True, export_yup=True, export_apply=True)
print('lamp ok', len(parts))
