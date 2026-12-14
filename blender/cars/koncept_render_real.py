# realistic EEVEE render of golfik_new.blend: node materials by part, studio HDRI, floor
import bpy, math, mathutils, sys
OUT = "C:/Users/ZORYX/AppData/Local/Temp/claude/s/599494117572/scratchpad/kz/r_"
import os
QA = os.environ.get("KZQA") == "1"
DX = 0.255
HDR = "C:/Program Files/Blender Foundation/Blender 5.3/5.3/datafiles/studiolights/world/studio.exr"
PAINT = (.02, .021, .024)   # Koncept Z: gloss black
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
    if n == 'Lamp_LED': return 'led'
    if n.startswith('Lamp_RearLED'): return 'rled'
    if n == 'Lamp_Proj': return 'led'
    if n == 'Lamp_Accent': return 'accent'
    if n == 'Lamp_Front': return 'smoke'
    if n in ('Trim_Carbon', 'Trim_Splitter', 'Trim_Diffuser', 'Trim_Wing'): return 'carbon'
    if n.startswith('Trim_Mesh'): return 'grille'
    if n.startswith('Body'): return 'paint'
    if n == 'Int_Seats': return 'fabric'
    if n == 'Glass': return 'glass'
    if n == 'Glass_Mirror': return 'chrome'
    if n == 'Glass_HeadLens': return 'lens'
    if n.startswith('Chrome') or n in ('Trim_RearRing',): return 'chrome'
    if n == 'Lamp_Front': return 'housing'
    if n == 'Lamp_Bulb': return 'bulb'
    if n == 'Fog': return 'reflector'
    if n.startswith('Lamp_RearRev'): return 'rev'
    if n == 'Lamp_RearInner': return 'redinner'
    if n.startswith('Lamp_Rear'): return 'redlamp'
    if n == 'Plate_Rear': return 'plate'
    if n in ('Plate_FrontWhite', 'Plate_RearWhite'): return 'platew'
    if n == 'Lamp_SideRepeater': return 'amber'
    if n == 'Lamp_RearRefl': return 'refl'
    if n in ('Plate_FrontBlue', 'Plate_RearBlue'): return 'plateb'
    if n.startswith('Grille') or n in ('Trim_Honeycomb', 'Trim_GrilleSlats'): return 'grille'
    if n == 'Dark_Silencer': return 'steel'
    if n in ('Trim_Gap', 'Dark_WellLiner', 'Dark_ExhaustHole', 'Trim_FuelGap'): return 'void'
    return 'plastic'
SPEC = {'led': dict(base=(1, 1, 1), rough=.1, emis=(6, 6, 6.5)), 'rled': dict(base=(.6, .02, .02), rough=.1, emis=(5, .1, .1)),
        'accent': dict(base=(.55, .95, .05), rough=.2, emis=(1.6, 3.2, .1)), 'smoke': dict(base=(.01, .01, .012), rough=.04, coat=1.),
        'carbon': dict(base=(.018, .018, .02), rough=.35, coat=.8),
        'paint': dict(base=PAINT, rough=.14, metal=.1, coat=1.),
        'glass': dict(base=(.01, .012, .014), rough=.02, coat=0., ior=1.5, alpha=.55),
        'lens': dict(base=(.9, .92, .95), rough=.02, alpha=.12),
        'chrome': dict(base=(.95, .95, .96), rough=.04, metal=1.),
        'reflector': dict(base=(.92, .93, .95), rough=.28, metal=.85, emis=(.35, .36, .38)),
        'rev': dict(base=(.9, .9, .9), rough=.1, alpha=.8),
        'redlamp': dict(base=(.05, .002, .003), rough=.05, coat=1., emis=(.025, 0, 0)),   # smoked
        'platew': dict(base=(.85, .85, .83), rough=.7),
        'plateb': dict(base=(.01, .05, .35), rough=.35),
        'redinner': dict(base=(.55, .02, .02), rough=.15, metal=.6, emis=(.15, 0, 0)),
        'fabric': dict(base=(.05, .05, .055), rough=.95),
        'steel': dict(base=(.12, .12, .12), rough=.55, metal=.8),
        'housing': dict(base=(.55, .56, .58), rough=.4, metal=1.),
        'bulb': dict(base=(.95, .95, .9), rough=.1, emis=(.6, .6, .55)),
        'amber': dict(base=(.95, .42, .02), rough=.06, coat=1., emis=(.9, .35, 0)),
        'refl': dict(base=(.25, .01, .01), rough=.15, coat=1.),
        'plate': dict(base=(.03, .03, .035), rough=.6),
        'grille': dict(base=(.025, .025, .028), rough=.55),
        'void': dict(base=(.004, .004, .004), rough=.9),
        'plastic': dict(base=(.03, .03, .032), rough=.62)}
for m in list(bpy.data.materials):
    if m.name.startswith('g_') or m.name.startswith('a_'):
        if QA: mat(m.name, base=tuple(m.diffuse_color[:3]), rough=.45)
        else: mat(m.name, **SPEC[kind(m.name[2:])])
_t = mat('Tyre_Rubber', base=(.008, .008, .0085), rough=.95); _t.inputs['Specular IOR Level'].default_value = .06
mat('Rim_Alloy', base=(.09, .09, .1), rough=.25, metal=1.)          # gunmetal
mat('Rim_Barrel', base=(.45, .45, .47), rough=.4, metal=1.)
mat('Brake_Disc', base=(.3, .3, .31), rough=.35, metal=1.)
mat('Lug_Chrome', base=(.9, .9, .92), rough=.1, metal=1.)
mat('Brake_Caliper', base=(.45, .85, .03), rough=.35, coat=.6)       # lime calipers
# wheels: tyres/rims keep their own materials but make tyre rubber realistic
for m in bpy.data.materials:
    ln = m.name.lower()
    if m.name != 'Tyre_Rubber' and m.use_nodes and ('tyre' in ln or 'tire' in ln or 'rubber' in ln):
        p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if p: p.inputs['Base Color'].default_value = (.018, .018, .019, 1); p.inputs['Roughness'].default_value = .78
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
    ob = bpy.data.objects.new(nm, L); sc.collection.objects.link(ob); ob.location = (loc[0] + DX, loc[1], loc[2]); ob.rotation_euler = [math.radians(a) for a in rot]
    try: ob.visible_glossy = True; ob.visible_camera = False
    except Exception: pass
area('top', (2.07, 0, 4.5), (0, 0, 0), 1400, 7, 2.2)
area('left', (2.07, -5, 2.2), (65, 0, 0), 500, 7, 1.2)
area('right', (2.07, 5, 2.2), (-65, 0, 0), 300, 7, 1.2)
area('front', (8, -1, 2), (0, 60, 0), 350, 1.5, 3)
area('back', (-4, 1, 2), (0, -60, 0), 250, 1.5, 3)
bpy.ops.mesh.primitive_plane_add(size=60, location=(2.07 + DX, 0, 0)); fl = bpy.context.object
fm = bpy.data.materials.new('floor'); fm.use_nodes = True; fp = fm.node_tree.nodes['Principled BSDF']
fp.inputs['Base Color'].default_value = (.16, .16, .17, 1); fp.inputs['Roughness'].default_value = .45; fl.data.materials.append(fm)
cam = bpy.data.objects.new('RCam', bpy.data.cameras.new('RCam')); sc.collection.objects.link(cam); sc.camera = cam
sc.render.resolution_x, sc.render.resolution_y = 1200, 800
V = {'fl': ((8.4, -4.6, 1.55), (2.0, 0, .6), 50), 'rl': ((-3.9, -4.6, 1.6), (2.1, 0, .6), 50),
     'side': ((2.07, -10.5, .8), (2.07, 0, .7), 50), 'front': ((11, 0, .95), (2.07, 0, .65), 50),
     'rear': ((-7, 0, 1.0), (2.07, 0, .7), 50), 'knose': ((4.7, -2.6, .7), (4.35, -0.2, .45), 40), 'ktail': ((-0.6, -2.6, .9), (-0.05, -0.2, .55), 40), 'kwheel': ((3.75, -2.3, .5), (3.65, -0.8, .38), 45), 'kwing': ((-1.6, -2.6, 1.9), (0.4, 0, 1.0), 40), 'cfl': ((5.6, -2.0, 1.0), (3.75, -0.5, .62), 40),
     'hood': ((5.2, -1.3, 1.35), (2.6, 0.2, .9), 35), 'crr': ((-1.6, -2.2, 1.1), (0.35, -0.5, .7), 35),
     'mirb': ((1.3, -1.75, 1.15), (2.42, -0.98, .95), 45), 'wheel': ((3.25, -2.2, .4), (3.25, -0.75, .36), 50), 'win': ((2.4, -3.6, 1.2), (2.3, -0.8, 1.1), 40), 'hlamp': ((5.0, -1.25, .85), (4.1, -0.55, .67), 40), 'rep': ((2.6, -2.2, .95), (2.85, -0.85, .72), 35), 'rplate': ((-1.8, -0.9, .75), (0.05, -0.1, .42), 35), 'handle': ((2.0, -2.0, 1.0), (1.64, -0.8, .86), 28), 'cabin': ((2.45, -1.6, 1.25), (1.9, 0.3, .85), 30), 'mirf': ((4.1, -2.3, 1.25), (2.45, -0.95, .97), 50), 'mirt': ((2.45, -1.0, 2.6), (2.45, -1.0, .97), 50), 'mir': ((2.2, -2.3, 1.25), (2.45, -0.9, .95), 40), 'nside': ((3.4, -3.3, .95), (3.75, -0.2, .72), 45), 'top': ((2.07, 0, 11), (2.07, 0.001, 0), 50), 'rhigh': ((-3.2, -3.0, 2.6), (1.6, 0, .7), 45),
     'tyre': ((3.3, -2.0, .45), (3.25, -0.75, .36), 45), 'exh': ((-1.3, -1.7, .35), (0.2, -0.45, .3), 35)}
for k in (sys.argv[sys.argv.index('--') + 1].split(',') if '--' in sys.argv else V):
    p, t, lens = V[k]; p = (p[0] + DX, p[1], p[2]); t = (t[0] + DX, t[1], t[2]); cam.location = p; cam.data.lens = lens
    cam.rotation_euler = (mathutils.Vector(t) - mathutils.Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = OUT + k + '.png'; bpy.ops.render.render(write_still=True)
print('REAL_OK')
