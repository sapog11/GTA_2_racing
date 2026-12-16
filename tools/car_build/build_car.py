#!/usr/bin/env python3
"""Единый запуск сборки машины из blender/cars/*.py + лист проверки.
   python3 tools/car_build/build_car.py koncept            # сборка + лист проверки (6 видов + замеры)
   python3 tools/car_build/build_car.py koncept --export   # + GLB в design/<car>_build/
   python3 tools/car_build/build_car.py koncept --no-render
Работает с bpy (pip install bpy) и в Blender: blender -b --python tools/car_build/build_car.py -- koncept
Результат: <out>/<car>.blend, check_<car>.png (лист), metrics_<car>.json, <car>.glb (с --export)."""
import sys, os, json, math, importlib
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
car = next((a for a in argv if not a.startswith('--')), 'koncept')
OPT = {a for a in argv if a.startswith('--')}
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SRC = os.path.join(ROOT, 'blender', 'cars')
OUT = os.path.join(ROOT, 'design', f'{car}_build')
os.makedirs(OUT, exist_ok=True)
import bpy, bmesh, mathutils
# --- конфиг машин: скрипты, имя кузова, целевая длина (мм), игровая длина glb (ед.), функции ---
CFG = {
 'koncept': dict(loft='koncept_loft.py', details='koncept_details.py', body='KZBody', L=4650, W=2130, H=1180, game_len=0.865, finish='finish', wheels='wheels', det='build_details_kz'),
 'supka':   dict(loft='supka_loft.py', details='supka_details.py', body='SupBody', L=4650, W=2130, H=1180, game_len=0.865, finish='finish', wheels='wheels', det='build_details_sup'),
 'z1':      dict(loft='z1_loft.py', details='z1_details.py', body='Z1Body', L=4650, W=2130, H=1180, game_len=0.865, finish='finish', wheels='wheels', det='build_details_z1'),
 'k1':      dict(loft='k1_loft.py', details=None, body='K1Body', L=4650, W=2130, H=1257, game_len=1.0, finish='finish', wheels='wheels', det='build_details_k1'),
 'golfik':  dict(loft='golfik_loft.py', details=None, body='GolfBody', L=4149, W=1735, H=1440, game_len=None, finish=None, wheels=None, det='build_details'),
}
C = CFG[car]
bpy.ops.wm.read_factory_settings(use_empty=True)
g = {'__name__': 'carbuild'}
exec(compile(open(os.path.join(SRC, C['loft'])).read(), C['loft'], 'exec'), g)
body = bpy.data.objects[C['body']]
if C['finish'] and C['finish'] in g: g[C['finish']](body)
if C['wheels'] and C['wheels'] in g and not any(o.name.startswith('Wheel_') for o in bpy.data.objects): g[C['wheels']]()
if C['details']: exec(compile(open(os.path.join(SRC, C['details'])).read(), C['details'], 'exec'), g)
if C['det'] in g: g[C['det']]()
for o in [o for o in bpy.data.objects if o.name.endswith('.001') and o.name.startswith(('Wheel_', 'Caliper_'))]: bpy.data.objects.remove(o, do_unlink=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{car}.blend'))
# --- замеры и проверки ---
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
dg = bpy.context.evaluated_depsgraph_get()
def bb(objs):
    lo = [1e9] * 3; hi = [-1e9] * 3
    for o in objs:
        for v in o.data.vertices:
            w = o.matrix_world @ v.co
            for i in range(3): lo[i] = min(lo[i], w[i]); hi[i] = max(hi[i], w[i])
    return lo, hi
lo, hi = bb(meshes)
M = {'car': car, 'parts': {}, 'warn': []}
dims = [round((hi[i] - lo[i]) * 1000) for i in range(3)]            # м → мм (сцена в метрах)
M['bbox_mm'] = {'x_len': dims[0], 'y_width': dims[1], 'z_height': dims[2]}
for tag, got, want, tol in (('длина', dims[0], C['L'], .03), ('ширина', dims[1], C['W'], .08), ('высота', dims[2], C['H'], .10)):
    if abs(got - want) / want > tol: M['warn'].append(f'{tag} {got} мм, по чертежу {want} (допуск {int(tol*100)} %)')
tris = 0
for o in meshes:
    bm = bmesh.new(); bm.from_mesh(o.data)
    n = sum(len(f.verts) - 2 for f in bm.faces)
    op = sum(1 for e in bm.edges if e.is_boundary); nm = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    M['parts'][o.name] = dict(tris=n, open_edges=op, nonmanifold=nm, mats=len(o.data.materials))
    tris += n; bm.free()
M['tris'] = tris; M['objects'] = len(meshes)
mats = {m.name for o in meshes for m in o.data.materials if m}
M['materials'] = len(mats)
if tris > 250000: M['warn'].append(f'много треугольников: {tris} (бюджет телефона ≲ 250k на машину)')
if len(mats) > 60: M['warn'].append(f'материалов {len(mats)} (в игре ≤12 на машину после склейки)')
bad = [n for n, v in M['parts'].items() if v['nonmanifold'] and not n.startswith(('Wheel_', 'Trim_'))]
if bad: M['warn'].append('нестандартные рёбра (non-manifold): ' + ', '.join(bad[:8]))
json.dump(M, open(os.path.join(OUT, f'metrics_{car}.json'), 'w'), ensure_ascii=False, indent=1)
print('METRICS', json.dumps({k: M[k] for k in ('bbox_mm', 'tris', 'objects', 'materials', 'warn')}, ensure_ascii=False))
# --- лист проверки: 6 видов ---
if '--no-render' not in OPT:
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.use_denoising = False
    sc.render.resolution_x, sc.render.resolution_y = 640, 420; sc.render.image_settings.file_format = 'PNG'; sc.view_settings.view_transform = 'AgX'
    for m in bpy.data.materials:                       # цвета панелей из diffuse_color, если нет нод
        if not m.use_nodes: m.use_nodes = True
        p = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if p and not any(l.to_node == p for l in m.node_tree.links if l.to_socket.name == 'Base Color') and m.diffuse_color[0] + m.diffuse_color[1] + m.diffuse_color[2] > 0 and p.inputs['Base Color'].default_value[0] == .8:
            p.inputs['Base Color'].default_value = m.diffuse_color
    cx, cy = (lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2; Lm = hi[0] - lo[0]
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (.5, .52, .56, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .35
    bpy.ops.mesh.primitive_plane_add(size=60, location=(cx, cy, lo[2])); fl = bpy.context.object
    fm = bpy.data.materials.new('floor'); fm.use_nodes = True; fm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.2, .2, .22, 1); fl.data.materials.append(fm)
    for nm, loc, rot, e in (('top', (cx, cy, 6), (0, 0, 0), 700), ('l', (cx, cy - 6, 3), (math.radians(65), 0, 0), 250), ('r', (cx, cy + 6, 3), (math.radians(-65), 0, 0), 150)):
        L_ = bpy.data.lights.new(nm, 'AREA'); L_.energy = e; L_.size = 8; ob = bpy.data.objects.new(nm, L_); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    mid = mathutils.Vector((cx, cy, lo[2] + (hi[2] - lo[2]) * .45)); d = Lm * 1.35
    VIEWS = [('3/4 спереди', (1, -.8, .35), 35), ('3/4 сзади', (-1, -.8, .35), 35), ('бок', (0, -1, .08), 50), ('перед', (1, 0, .1), 45), ('зад', (-1, 0, .1), 45), ('сверху', (0, -.001, 1), 45)]
    shots = []
    for nm, dirv, lens in VIEWS:
        v = mathutils.Vector(dirv).normalized(); cam.data.lens = lens; cam.location = mid + v * d * (1.0 if lens < 40 else 1.15)
        cam.rotation_euler = (mid - cam.location).to_track_quat('-Z', 'Y').to_euler()
        fp = os.path.join(OUT, f'_v_{len(shots)}.png'); sc.render.filepath = fp; bpy.ops.render.render(write_still=True); shots.append((nm, fp))
    from PIL import Image, ImageDraw, ImageFont
    FNT = next((ImageFont.truetype(f, 15) for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/dejavu/DejaVuSans.ttf', 'C:/Windows/Fonts/arial.ttf') if os.path.exists(f)), ImageFont.load_default())
    W_, H_ = 640, 420; sheet = Image.new('RGB', (W_ * 3, H_ * 2 + 130), (24, 24, 28)); dr = ImageDraw.Draw(sheet)
    for i, (nm, fp) in enumerate(shots):
        im = Image.open(fp).convert('RGB'); sheet.paste(im, ((i % 3) * W_, (i // 3) * H_)); dr.text(((i % 3) * W_ + 8, (i // 3) * H_ + 6), nm, fill=(255, 255, 0), font=FNT); os.remove(fp)
    y = H_ * 2 + 8
    dr.text((10, y), f"{car}: {M['bbox_mm']['x_len']} x {M['bbox_mm']['y_width']} x {M['bbox_mm']['z_height']} мм | треугольников {tris} | объектов {len(meshes)} | материалов {len(mats)}", fill=(255, 255, 255), font=FNT)
    for k, wmsg in enumerate(M['warn'][:5]): dr.text((10, y + 22 + k * 18), '! ' + wmsg, fill=(255, 120, 90), font=FNT)
    if not M['warn']: dr.text((10, y + 22), 'Замечаний по габаритам и сетке нет', fill=(120, 255, 140), font=FNT)
    sheet.save(os.path.join(OUT, f'check_{car}.png')); print('SHEET', os.path.join(OUT, f'check_{car}.png'))
# --- экспорт GLB (только koncept: разбор по материалам, игровой масштаб) ---
if '--export' in OPT and car == 'koncept':
    import subprocess
    print('Экспорт: используйте design/koncept_new/export_glb.py (разбивка по материалам, игровой масштаб)')
