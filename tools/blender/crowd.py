"""Pictures of the walking city people for the distant crowd (one texture, one draw call in the game).
usage: crowd.py render <model index> <work>   |   crowd.py pack <work> <out.webp>
cell = 64x128; order: model*8+direction (0 = facing the camera, then turning left by 45 deg), 6 walk phases + 1 standing -> index = phase*48+cell, 32 per row"""
import sys, os, math
N = ['babicka', 'girl', 'office', 'pub_guy', 'street_guy', 'worker']; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/models/people/ai/')
if sys.argv[1] == 'render':
    import bpy
    from mathutils import Vector
    i, wd = int(sys.argv[2]), sys.argv[3]; bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    bpy.ops.import_scene.gltf(filepath=R + N[i] + '.glb'); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
    for o in bpy.data.objects:
        if o.type == 'MESH' and not any(m.type == 'ARMATURE' for m in o.modifiers): o.hide_render = True
    ad = arm.animation_data
    for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 1.25
    s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.1; s.data.angle = .6; sc.collection.objects.link(s)
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = 1.10
    r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 10; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 2; r.use_persistent_data = True; r.film_transparent = True; r.resolution_x = 64; r.resolution_y = 128; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; r.threads_mode = 'FIXED'; r.threads = 2
    act = {a.name.split('_')[0].split('.')[0]: a for a in bpy.data.actions}
    def use(a):
        ad.action = a
        if getattr(a, 'slots', None): ad.action_slot = a.slots[0]
    def heads(n): return arm.matrix_world @ arm.pose.bones[n].head
    for ph in range(7):
        a = act['walk'] if ph < 6 else act['idle']; use(a); f0, f1 = a.frame_range; f = f0 + (f1 - f0) * (ph / 6 if ph < 6 else .2); sc.frame_set(int(f), subframe=f % 1)
        L = heads('L_Upperarm') - heads('R_Upperarm'); fr = L.cross(Vector((0, 0, 1))); ang = math.atan2(fr.y, fr.x); hip = heads('Pelvis')
        for d in range(8):
            t = ang - d * math.pi / 4; el = math.radians(10); v = Vector((math.cos(t) * math.cos(el), math.sin(t) * math.cos(el), math.sin(el))); c.location = Vector((hip.x, hip.y, .5)) + v * 4; c.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); s.rotation_euler = (Vector((v.x, v.y, 1.3))).to_track_quat('Z', 'Y').to_euler()
            r.filepath = f'{wd}/cr/{ph}_{i}_{d}.png'; bpy.ops.render.render(write_still=True)
else:
    from PIL import Image
    im = Image.new('RGBA', (2048, 1408))
    for ph in range(7):
        for i in range(6):
            for d in range(8): k = ph * 48 + i * 8 + d; im.paste(Image.open(f'{sys.argv[2]}/cr/{ph}_{i}_{d}.png'), (k % 32 * 64, k // 32 * 128))
    im.save(sys.argv[3], quality=80, method=6, alpha_quality=80)
