# Bus shelter for ÚSTÍ (DPMÚL style): steel frame, glass back + side walls, roof, bench, timetable, line 52 sign.
# Height normalised to 1; width along X (~2.4), open side faces -Y (Blender) = +Z in glTF.
# Run: blender -b --factory-startup --python blender/city/busstop.py -- public/models/city/busstop.glb
import bpy, bmesh, sys, os
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'busstop.glb'
bpy.ops.wm.read_factory_settings(use_empty=True)


def mat(name, col, metal=0., rough=.5, alpha=1., emit=None, tex=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough
    if alpha < 1: b.inputs['Alpha'].default_value = alpha; m.surface_render_method = 'BLENDED'
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = 1.5
    if tex:
        t = m.node_tree.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(tex)
        m.node_tree.links.new(t.outputs['Color'], b.inputs['Base Color'])
        if emit: m.node_tree.links.new(t.outputs['Color'], b.inputs['Emission Color'])
    return m


def box(name, m, x0, x1, y0, y1, z0, z1, uv=False):
    bm = bmesh.new(); v = [bm.verts.new((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    for f in [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]: bm.faces.new([v[i] for i in f])
    if uv:
        lay = bm.loops.layers.uv.new('UV')
        for f in bm.faces:
            for l in f.loops:
                c = l.vert.co; l[lay].uv = ((c.x - x0) / max(x1 - x0, 1e-6), (c.z - z0) / max(z1 - z0, 1e-6)) if abs(f.normal.y) > .5 else ((c.y - y0) / max(y1 - y0, 1e-6), (c.z - z0) / max(z1 - z0, 1e-6))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); me.materials.append(m); return o


D = os.path.dirname(os.path.abspath(__file__))
# textures are drawn by busstop_tex.py (system python + PIL) -> _bs_sign.png, _bs_tt.png

FR = mat('Frame', (.12, .13, .15), .7, .4)
GL = mat('Glass', (.55, .7, .78), 0, .05, alpha=.28)
RF = mat('Roof', (.2, .22, .25), .5, .45)
WD = mat('Bench', (.55, .33, .17), 0, .6)
SG = mat('Sign', (1, 1, 1), 0, .4, emit=(1, 1, 1), tex=os.path.join(D, '_bs_sign.png'))
TT = mat('Timetable', (1, 1, 1), 0, .4, emit=(1, 1, 1), tex=os.path.join(D, '_bs_tt.png'))
LT = mat('Light', (1, .95, .85), 0, .3, emit=(1, .95, .85))

W, Dp, H = 1.4, .62, 1.0; x0, x1 = -W / 2, W / 2; yb = Dp / 2; t = .025
for x in (x0, 0, x1):                                   # posts back + front
    box('postB', FR, x - t, x + t, yb - t, yb + t, 0, H * .9)
for x in (x0, x1): box('postF', FR, x - t, x + t, -yb - t, -yb + t, 0, H * .9)
box('roof', RF, x0 - .08, x1 + .08, -yb - .12, yb + .06, H * .9, H * .97)
box('roofLip', FR, x0 - .08, x1 + .08, -yb - .14, -yb - .1, H * .86, H * .97)
box('lightStrip', LT, x0 + .2, x1 - .2, -.05, .05, H * .885, H * .9)
box('glassBack', GL, x0, x1, yb - .008, yb + .008, .06, H * .88)
for x in (x0, x1): box('glassSide', GL, x - .008, x + .008, -yb * .2, yb, .06, H * .88)
box('rail', FR, x0, x1, yb - .02, yb + .02, H * .42, H * .45)
box('benchSeat', WD, x0 + .12, x1 - .5, .12, .32, .2, .23)
box('benchBack', WD, x0 + .12, x1 - .5, .3, .33, .25, .42)
for x in (x0 + .17, x1 - .55): box('benchLeg', FR, x - .02, x + .02, .14, .3, 0, .2)
box('timetable', TT, x1 - .45, x1 - .12, yb - .03, yb - .012, .28, .88, uv=True)
# sign pole with 52 board at the front-right
box('signPole', FR, x1 + .12, x1 + .16, -yb - .2, -yb - .16, 0, 1.25)
box('signBoard', SG, x1 + .02, x1 + .26, -yb - .21, -yb - .15, 1.0, 1.24, uv=True)

bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_yup=True)
print('busstop ok')
