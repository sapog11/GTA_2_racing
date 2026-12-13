# realistic EEVEE render of golfik_new.blend: node materials by part, studio HDRI, floor
import bpy, math, mathutils, sys
OUT = "C:/Users/ZORYX/AppData/Local/Temp/claude/s/599494117572/scratchpad/live/r_"
HDR = "C:/Program Files/Blender Foundation/Blender 5.3/5.3/datafiles/studiolights/world/studio.exr"
PAINT = (.42, .02, .025)
def mat(name, base, rough=.5, metal=0., coat=0., alpha=1., trans=0., emis=None, ior=1.45):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); p = nt.nodes.new('ShaderNodeBsdfPrincipled')
    nt.links.new(p.outputs[0], o.inputs[0])
    p.inputs['Base Color'].default_value = (*base, 1); p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal; p.inputs['Coat Weight'].default_value = coat
    p.inputs['Coat Roughness'].default_value = .03; p.inputs['IOR'].default_value = ior
    p.inputs['Transmission Weight'].default_value = trans; p.inputs['Alpha'].default_value = alpha
    if emis: p.inputs['Emission Color'].default_value = (*emis, 1); p.inputs['Emission Strength'].default_value = 1.5
    if name.startswith('g_Body') or name == 'g_Trim_Gap':        # inside of the shell seen through glass: dark lining
        geo = nt.nodes.new('ShaderNodeNewGeometry'); dk = nt.nodes.new('ShaderNodeBsdfPrincipled')
        dk.inputs['Base Color'].default_value = (.035, .035, .038, 1); dk.inputs['Roughness'].default_value = .9
        mix = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(geo.outputs['Backfacing'], mix.inputs[0])
        nt.links.new(p.outputs[0], mix.inputs[1]); nt.links.new(dk.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], o.inputs[0])
    if alpha < 1 or trans > 0:
        try: m.surface_render_method = 'BLENDED'
        except Exception: pass
    return p
def kind(n):
    if n.startswith('Body'): return 'paint'
    if n == 'Int_Seats': return 'fabric'
    if n in ('Glass', 'Glass_Mirror'): return 'glass'
    if n == 'Glass_HeadLens': return 'lens'
    if n.startswith('Chrome') or n in ('Trim_RearRing',): return 'chrome'
    if n in ('Lamp_Front', 'Fog'): return 'reflector'
    if n.startswith('Lamp_RearRev'): return 'rev'
    if n == 'Lamp_RearInner': return 'redinner'
    if n.startswith('Lamp_Rear'): return 'redlamp'
    if n == 'Plate_Rear': return 'plate'
    if n == 'Plate_FrontWhite': return 'platew'
    if n == 'Plate_FrontBlue': return 'plateb'
    if n.startswith('Grille') or n in ('Trim_Honeycomb', 'Trim_GrilleSlats'): return 'grille'
    if n in ('Trim_Gap', 'Dark_WellLiner', 'Dark_ExhaustHole', 'Trim_FuelGap'): return 'void'
    return 'plastic'
SPEC = {'paint': dict(base=PAINT, rough=.32, metal=.55, coat=1.),
        'glass': dict(base=(.01, .012, .014), rough=.02, coat=0., ior=1.5, alpha=.55),
        'lens': dict(base=(.9, .92, .95), rough=.02, alpha=.12),
        'chrome': dict(base=(.92, .92, .93), rough=.08, metal=1.),
        'reflector': dict(base=(.92, .93, .95), rough=.28, metal=.85, emis=(.35, .36, .38)),
        'rev': dict(base=(.9, .9, .9), rough=.1, alpha=.8),
        'redlamp': dict(base=(.35, .01, .015), rough=.08, coat=1., emis=(.25, 0, 0)),
        'platew': dict(base=(.85, .85, .83), rough=.7),
        'plateb': dict(base=(.01, .05, .35), rough=.35),
        'redinner': dict(base=(.55, .02, .02), rough=.15, metal=.6, emis=(.15, 0, 0)),
        'fabric': dict(base=(.05, .05, .055), rough=.95),
        'plate': dict(base=(.03, .03, .035), rough=.6),
        'grille': dict(base=(.025, .025, .028), rough=.55),
        'void': dict(base=(.004, .004, .004), rough=.9),
        'plastic': dict(base=(.03, .03, .032), rough=.62)}
for m in list(bpy.data.materials):
    if m.name.startswith('g_') or m.name.startswith('a_'): mat(m.name, **SPEC[kind(m.name[2:])])
# wheels: tyres/rims keep their own materials but make tyre rubber realistic
for m in bpy.data.materials:
    ln = m.name.lower()
    if m.use_nodes and ('tyre' in ln or 'tire' in ln or 'rubber' in ln):
        p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if p: p.inputs['Base Color'].default_value = (.025, .025, .025, 1); p.inputs['Roughness'].default_value = .85
sc = bpy.context.scene
ids = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]
sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in ids else 'BLENDER_EEVEE_NEXT'
e = sc.eevee
for a, v in (('use_raytracing', True), ('taa_render_samples', 64), ('use_shadows', True), ('use_gtao', True)):
    try: setattr(e, a, v)
    except Exception: pass
try: e.ray_tracing_options.resolution_scale = '1'
except Exception: pass
sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast' if 'AgX - Medium High Contrast' in [i.identifier for i in sc.view_settings.bl_rna.properties['look'].enum_items] else 'None'
w = bpy.data.worlds.new('studio'); sc.world = w; w.use_nodes = True; nt = w.node_tree
bgn = nt.nodes['Background']; bgn.inputs[1].default_value = 1.0
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs[2], ramp.inputs[0])
ramp.color_ramp.elements[0].position = .45; ramp.color_ramp.elements[0].color = (.06, .06, .065, 1)
ramp.color_ramp.elements[1].position = .75; ramp.color_ramp.elements[1].color = (.5, .52, .55, 1)
nt.links.new(ramp.outputs[0], bgn.inputs[0])
for o in [o for o in sc.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
def area(nm, loc, rot, e, sx, sy):
    L = bpy.data.lights.new(nm, 'AREA'); L.shape = 'RECTANGLE'; L.size, L.size_y = sx, sy; L.energy = e
    ob = bpy.data.objects.new(nm, L); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = [math.radians(a) for a in rot]
    try: ob.visible_glossy = True; ob.visible_camera = False
    except Exception: pass
area('top', (2.07, 0, 4.5), (0, 0, 0), 1400, 7, 2.2)
area('left', (2.07, -5, 2.2), (65, 0, 0), 500, 7, 1.2)
area('right', (2.07, 5, 2.2), (-65, 0, 0), 300, 7, 1.2)
area('front', (8, -1, 2), (0, 60, 0), 350, 1.5, 3)
area('back', (-4, 1, 2), (0, -60, 0), 250, 1.5, 3)
bpy.ops.mesh.primitive_plane_add(size=60, location=(2.07, 0, 0)); fl = bpy.context.object
fm = bpy.data.materials.new('floor'); fm.use_nodes = True; fp = fm.node_tree.nodes['Principled BSDF']
fp.inputs['Base Color'].default_value = (.16, .16, .17, 1); fp.inputs['Roughness'].default_value = .45; fl.data.materials.append(fm)
cam = bpy.data.objects.new('RCam', bpy.data.cameras.new('RCam')); sc.collection.objects.link(cam); sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = 1200, 800
V = {'fl': ((8.4, -4.6, 1.55), (2.0, 0, .6), 50), 'rl': ((-3.9, -4.6, 1.6), (2.1, 0, .6), 50),
     'side': ((2.07, -10.5, .8), (2.07, 0, .7), 50), 'front': ((11, 0, .95), (2.07, 0, .65), 50),
     'rear': ((-7, 0, 1.0), (2.07, 0, .7), 50), 'cfl': ((5.6, -2.0, 1.0), (3.75, -0.5, .62), 40),
     'hood': ((5.2, -1.3, 1.35), (2.6, 0.2, .9), 35), 'crr': ((-1.6, -2.2, 1.1), (0.35, -0.5, .7), 35),
     'top': ((2.07, 0, 11), (2.07, 0.001, 0), 50), 'rhigh': ((-3.2, -3.0, 2.6), (1.6, 0, .7), 45)}
for k in (sys.argv[sys.argv.index('--') + 1].split(',') if '--' in sys.argv else V):
    p, t, lens = V[k]; cam.location = p; cam.data.lens = lens
    cam.rotation_euler = (mathutils.Vector(t) - mathutils.Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = OUT + k + '.png'; bpy.ops.render.render(write_still=True)
print('REAL_OK')
