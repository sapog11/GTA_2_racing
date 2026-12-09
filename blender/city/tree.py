# Street tree for ÚSTÍ (linden / chestnut look). Height normalised to 1, base at origin, up = +Z (exported Y-up).
# Run: blender -b --factory-startup --python blender/city/tree.py -- public/models/city/tree.glb [seed]
import bpy, bmesh, math, random, sys, mathutils
from mathutils import Vector, noise

args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = args[0] if args else 'tree.glb'
random.seed(int(args[1]) if len(args) > 1 else 7)
bpy.ops.wm.read_factory_settings(use_empty=True)


def vmat(name, rough=.8):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    a = nt.nodes.new('ShaderNodeVertexColor'); a.layer_name = 'Col'; nt.links.new(a.outputs['Color'], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = rough; return m


def new_obj(name, bm, m):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o); me.materials.append(m)
    for at in list(me.color_attributes):
        if at.name != 'Col': me.color_attributes.remove(at)
    me.color_attributes.active_color_name = 'Col'; me.color_attributes.render_color_index = 0
    return o


def paint(bm, fn):
    lay = bm.loops.layers.color.new('Col')
    for f in bm.faces:
        for l in f.loops: l[lay] = (*fn(l.vert.co, l.vert.normal), 1)


# ---------------- trunk + branches (tapered tubes along curved paths)
bark = bmesh.new()
def tube(pts, r0, r1, seg=7):
    rings = []
    for i, p in enumerate(pts):
        t = i / (len(pts) - 1); r = r0 + (r1 - r0) * t
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
        a = d.orthogonal().normalized(); b = d.cross(a)
        rings.append([bark.verts.new(p + (a * math.cos(k / seg * 6.283) + b * math.sin(k / seg * 6.283)) * r * (1 + .08 * noise.noise(p * 40 + Vector((k, 0, 0))))) for k in range(seg)])
    for i in range(len(rings) - 1):
        for k in range(seg):
            bark.faces.new((rings[i][k], rings[i][(k + 1) % seg], rings[i + 1][(k + 1) % seg], rings[i + 1][k]))

trunk = [Vector((noise.noise(Vector((0, 0, z * 3))) * .02, noise.noise(Vector((5, 0, z * 3))) * .02, z)) for z in [i * .05 for i in range(10)]]
tube(trunk, .045, .028)
tips = []
for i in range(6):
    a = i / 6 * 6.283 + random.uniform(-.3, .3); z0 = random.uniform(.3, .45); L = random.uniform(.22, .32)
    p0 = trunk[int(z0 / .05)]; d = Vector((math.cos(a) * .8, math.sin(a) * .8, 1)).normalized()
    pts = [p0 + d * (L * k / 5) + Vector((0, 0, -.06 * (k / 5) ** 2)) for k in range(6)]
    tube(pts, .022, .008, 5); tips.append(pts[-1])
paint(bark, lambda co, n: (lambda v: (.23 + v, .18 + v, .13 + v))(.05 * noise.noise(co * 60)))
new_obj('bark', bark, vmat('Bark', .95))

# ---------------- canopy: many noisy leaf clumps forming a dome, ambient-occluded vertex colours
leaf = bmesh.new()
centres = [Vector((0, 0, .72))] + [t + Vector((0, 0, .08)) for t in tips]
for i in range(14):   # mobile budget: ~21 clumps x 80 tris (was 31 x 320)
    a = random.uniform(0, 6.283); r = random.uniform(.05, .3); z = random.uniform(.5, .92) - (r * .45)
    centres.append(Vector((math.cos(a) * r, math.sin(a) * r, z)))
CEN = Vector((0, 0, .66))
for c in centres:
    s = random.uniform(.11, .175) * (1.25 if c.z > .75 else 1)
    tmp = bmesh.new(); bmesh.ops.create_icosphere(tmp, subdivisions=2, radius=s)
    for v in tmp.verts:
        d = v.co.normalized(); v.co = d * s * (1 + .3 * noise.noise(d * 3 + c * 9) + .18 * noise.noise(d * 11 + c * 5))
        v.co.z *= .85; v.co += c
    me = bpy.data.meshes.new('t'); tmp.to_mesh(me); tmp.free(); leaf.from_mesh(me); bpy.data.meshes.remove(me)

def leafcol(co, n):
    rel = co - CEN; out = max(0, rel.normalized().dot(n)) if rel.length > 1e-4 else 0
    up = max(0, n.z) * .5 + .5
    occ = min(1, rel.length / .38) * (.35 + .65 * out)          # inner faces darker
    v = noise.noise(co * 35) * .09 + noise.noise(co * 140) * .09
    g = .3 + .5 * occ * up + v
    return (g * .52, g * 1.0, g * .34)
paint(leaf, leafcol)
for f in leaf.faces: f.smooth = True
uvl = leaf.loops.layers.uv.new('UV')
for f in leaf.faces:
    for l in f.loops:
        d = (l.vert.co - CEN); u = math.atan2(d.y, d.x) / 6.283 * 6; v = d.z * 5
        l[uvl].uv = (u, v)
m = vmat('Leaves', .9); nt = m.node_tree; tx = nt.nodes.new('ShaderNodeTexImage')
import os; tx.image = bpy.data.images.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'leaf_tex.png'))
mix = nt.nodes.new('ShaderNodeMix'); mix.data_type = 'RGBA'; mix.blend_type = 'MULTIPLY'; mix.inputs['Factor'].default_value = 1
vc = [n for n in nt.nodes if n.type == 'VERTEX_COLOR'][0]; b = nt.nodes['Principled BSDF']
nt.links.new(vc.outputs['Color'], mix.inputs['A']); nt.links.new(tx.outputs['Color'], mix.inputs['B']); nt.links.new(mix.outputs['Result'], b.inputs['Base Color'])
new_obj('leaves', leaf, m)

# normalise height to 1, export (Y up)
bpy.ops.object.select_all(action='SELECT')
zs = [ (o.matrix_world @ Vector(c)).z for o in bpy.context.selected_objects for c in o.bound_box]
k = 1 / (max(zs) - min(zs))
for o in bpy.context.selected_objects: o.scale = (k, k, k)
bpy.ops.object.transform_apply(scale=True)
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_vertex_color='ACTIVE', export_yup=True)
print('tree ok', sum(len(o.data.polygons) for o in bpy.context.selected_objects))
