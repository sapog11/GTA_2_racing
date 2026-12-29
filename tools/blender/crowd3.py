"""Far-crowd pictures of the 8 new people (models/people/v3), appended to the old 6: 14 kinds, index = phase*112 + kind*8 + direction, 32 per row.
render <i> <work>  |  pack <work> <old crowd.webp> <out.webp>"""
import sys, os, math
N = ['u_girl', 'u_zena', 'u_babicka', 'u_deda', 'u_office', 'u_pub', 'u_street', 'u_worker']; R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/models/people/v3/'); a_ = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
if a_[0] == 'render':
    import bpy
    from mathutils import Vector, Matrix
    wd = a_[2]; first = True
    for i in map(int, a_[1].split(',')):
        bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; bpy.ops.import_scene.gltf(filepath=R + N[i] + '.glb'); arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
        for o in bpy.data.objects:
            if o.type == 'MESH' and not any(m.type == 'ARMATURE' for m in o.modifiers): o.hide_render = True
        ad = arm.animation_data
        for t in list(ad.nla_tracks): ad.nla_tracks.remove(t)
        w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 1.6
        s = bpy.data.objects.new('s', bpy.data.lights.new('s', 'SUN')); s.data.energy = 1.4; s.data.angle = .6; sc.collection.objects.link(s); c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); sc.collection.objects.link(c); sc.camera = c; c.data.type = 'ORTHO'; c.data.ortho_scale = 1.10 * 1.8
        r = sc.render; r.engine = 'CYCLES'; sc.cycles.samples = 10; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 2; r.use_persistent_data = True; r.film_transparent = True; r.resolution_x = 64; r.resolution_y = 128; r.image_settings.color_mode = 'RGBA'; sc.view_settings.view_transform = 'Standard'; r.threads_mode = 'FIXED'; r.threads = 3
        act = {a.name.split('_')[0].split('.')[0]: a for a in bpy.data.actions}
        for ph in range(7):
            a = act['walk'] if ph < 6 else act['idle']; ad.action = a
            if a.slots: ad.action_slot = a.slots[0]
            f0, f1 = a.frame_range; f1 = f0 + (f1 - f0) / CY if (CY := {'walk': 4}.get(a.name.split('_')[0], 1)) and ph < 6 else f1; f = f0 + (f1 - f0) * (ph / 6 if ph < 6 else .2); sc.frame_set(int(f), subframe=f % 1)
            for d in range(8):
                t = -math.pi / 2 - d * math.pi / 4; el = math.radians(10); v = Vector((math.cos(t) * math.cos(el), math.sin(t) * math.cos(el), math.sin(el))); c.location = Vector((0, 0, .9)) + v * 6; c.rotation_euler = v.to_track_quat('Z', 'Y').to_euler(); s.rotation_euler = Vector((v.x, v.y, 1.3)).to_track_quat('Z', 'Y').to_euler(); r.filepath = f'{wd}/cr3/{ph}_{i}_{d}.png'; bpy.ops.render.render(write_still=True)
else:
    from PIL import Image
    old = Image.open(a_[2]).convert('RGBA'); im = Image.new('RGBA', (2048, 3200)); put = lambda k, q: im.paste(q, (k % 32 * 64, k // 32 * 128))
    for ph in range(7):
        for i in range(6):
            for d in range(8): k = ph * 48 + i * 8 + d; x, y = k % 32 * 64, k // 32 * 128; put(ph * 112 + i * 8 + d, old.crop((x, y, x + 64, y + 128)))
        for i in range(8):
            for d in range(8): put(ph * 112 + (i + 6) * 8 + d, Image.open(f'{a_[1]}/cr3/{ph}_{i}_{d}.png').convert('RGBA'))
    im.save(a_[3], quality=80, method=6, alpha_quality=80)
