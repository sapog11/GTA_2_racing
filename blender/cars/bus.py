# City bus, line 52 (traffic). Same layout as the Tripo traffic cars: node 'Body' + 'Wheel_FL/FR/RL/RR',
# nose +X, up +Y (glTF), length 1. Texture from bus_tex.py (_bus_tex.png).
# Run: python blender/cars/bus_tex.py && blender -b --factory-startup --python blender/cars/bus.py -- public/models/cars/ai/traffic_bus.glb
import bpy, bmesh, sys, os, math
OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'traffic_bus.glb'
D = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)

X0, X1, Y, Z0, Z1 = -.5, .5, .105, .03, .285
m = bpy.data.materials.new('BusBody'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = bpy.data.images.load(os.path.join(D, '_bus_tex.png')); nt.links.new(tx.outputs['Color'], b.inputs['Base Color'])
b.inputs['Roughness'].default_value = .45; b.inputs['Metallic'].default_value = .1

bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
for v in bm.verts:
    v.co.x = X0 if v.co.x < 0 else X1; v.co.y = -Y if v.co.y < 0 else Y; v.co.z = Z0 if v.co.z < 0 else Z1
bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.014, segments=3, affect='EDGES', profile=.5)
# front: slight rake of the windscreen (top front edge pulled back) + rounder roof edge
for v in bm.verts:
    if v.co.x > .45 and v.co.z > .2: v.co.x -= (v.co.z - .2) * .09
uv = bm.loops.layers.uv.new('UV'); A = 2048.
for f in bm.faces:
    n = f.normal
    for l in f.loops:
        x, y, z = l.vert.co; vf = min(max((z - Z0) / (Z1 - Z0), 0), 1)
        if abs(n.y) >= max(abs(n.x), abs(n.z)):
            u = (x - X0) if n.y < 0 else (X1 - x)
            l[uv].uv = (u * 1600 / A, .5 + .5 * vf)
        elif n.x >= max(abs(n.y), abs(n.z)):
            l[uv].uv = ((1600 + (y + Y) / (2 * Y) * 448) / A, .5 + .5 * vf)
        elif -n.x >= max(abs(n.y), abs(n.z)):
            l[uv].uv = ((1600 + (Y - y) / (2 * Y) * 448) / A, .5 * vf)
        elif n.z > 0:
            l[uv].uv = ((x - X0) * 1600 / A, .5 * (y + Y) / (2 * Y))
        else:
            l[uv].uv = (330 / A, .5 + .5 * .05)
for f in bm.faces: f.smooth = True
me = bpy.data.meshes.new('Body'); bm.to_mesh(me); bm.free(); me.materials.append(m)
body = bpy.data.objects.new('Body', me); bpy.context.collection.objects.link(body)
md = body.modifiers.new('wn', 'WEIGHTED_NORMAL'); md.keep_sharp = True

# wheels
tyre = bpy.data.materials.new('Tyre'); tyre.use_nodes = True; tb = tyre.node_tree.nodes['Principled BSDF']; tb.inputs['Base Color'].default_value = (.03, .03, .035, 1); tb.inputs['Roughness'].default_value = .9
hub = bpy.data.materials.new('Hub'); hub.use_nodes = True; hb = hub.node_tree.nodes['Principled BSDF']; hb.inputs['Base Color'].default_value = (.6, .62, .65, 1); hb.inputs['Metallic'].default_value = .8; hb.inputs['Roughness'].default_value = .35
R, Wd = .046, .03
for name, x, y in (('Wheel_FL', .3, Y - .02), ('Wheel_FR', .3, -Y + .02), ('Wheel_RL', -.2, Y - .02), ('Wheel_RR', -.2, -Y + .02)):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=R, radius2=R, depth=Wd)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(math.pi / 2, 3, 'X'))
    h = bmesh.new(); bmesh.ops.create_cone(h, cap_ends=True, segments=16, radius1=R * .6, radius2=R * .55, depth=Wd * 1.08)
    bmesh.ops.rotate(h, verts=h.verts, cent=(0, 0, 0), matrix=__import__('mathutils').Matrix.Rotation(math.pi / 2, 3, 'X'))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(tyre)
    mh = bpy.data.meshes.new(name + 'h'); h.to_mesh(mh); h.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.location = (x, y, R)
    oh = bpy.data.objects.new(name + '_hub', mh); mh.materials.append(hub); bpy.context.collection.objects.link(oh); oh.parent = o
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_image_format='JPEG')
print('bus ok')
