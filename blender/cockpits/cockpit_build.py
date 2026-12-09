# First-person cockpits for the planes (eye at origin; Blender X forward, Y left, Z up; metres).
# Parts: body (static tub/panel/frames), yoke (stick or wheel: roll+pitch), col (yoke column: pitch slide), thr (throttle).
# blender -b --factory-startup --python cockpit_build.py -- <type> <tex.png> <out.glb>
import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'planes_v2'))
import bpy
from mathutils import Vector
from lib import reset, mat, Builder

argv = sys.argv[sys.argv.index('--') + 1:]
TYPE, TEX, OUT = argv[0], argv[1], argv[2]
reset()

C = dict(
    sport=dict(px=.7, yl=.42, yr=-.42, zb=-.6, zt=-.27, tilt=.1, tub=(.05, .05, .06), frame=(.08, .08, .09), cons=(.7, .62, -.46), canopy='bubble', ctl='stick'),
    jet=dict(px=.7, yl=.44, yr=-.44, zb=-.6, zt=-.27, tilt=.1, tub=(.16, .17, .19), frame=(.2, .21, .23), cons=(.6, .6, -.44), canopy='fighter', ctl='hotas'),
    su7=dict(px=.7, yl=.44, yr=-.44, zb=-.6, zt=-.27, tilt=.1, tub=(.19, .4, .38), frame=(.16, .3, .29), cons=(.6, .62, -.42), canopy='soviet', ctl='soviet'),
    liner=dict(px=.85, yl=.45, yr=-1.65, zb=-.72, zt=-.32, tilt=.1, tub=(.24, .28, .32), frame=(.3, .34, .38), cons=None, canopy='liner', ctl='yoke'),
    koncept=dict(px=.72, yl=.48, yr=-.48, zb=-.6, zt=-.27, tilt=.1, tub=(.03, .03, .04), frame=(.05, .05, .06), cons=(.6, .62, -.44), canopy='bubble', ctl='butterfly'),
)[TYPE]

M = dict(
    panel=mat('Panel', (1, 1, 1), 0, .55, tex=TEX),
    tub=mat('Tub', C['tub'], .1, .75), frame=mat('Frame', C['frame'], .3, .5),
    dark=mat('Dark', (.02, .02, .022), 0, .8), rubber=mat('Rubber', (.015, .015, .015), 0, .9),
    metal=mat('Metal', (.55, .56, .58), .9, .3), chrome=mat('Chrome', (.85, .85, .87), 1, .12),
    grip=mat('Grip', (.03, .03, .03), 0, .65), red=mat('Red', (.7, .04, .03), 0, .4, emit=(1, .1, .05), estr=.6),
    yellow=mat('Yellow', (.9, .7, .05), 0, .45), white=mat('White', (.85, .85, .82), 0, .5),
    glass=mat('HUDGlass', (.3, .9, .5), 0, .05, alpha=.1), neon=mat('Neon', (.6, .1, 1), 0, .3, emit=(.75, .2, 1), estr=4),
    cyan=mat('NeonCyan', (0, .8, 1), 0, .3, emit=(0, .85, 1), estr=3), leather=mat('Leather', (.07, .05, .04), 0, .7),
)
# backlight: panel texture also drives emission (instruments glow at night)
nt = M['panel'].node_tree; b = nt.nodes['Principled BSDF']; t = [n for n in nt.nodes if n.type == 'TEX_IMAGE'][0]
nt.links.new(t.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .22

B = Builder(M)

def quad(p, uv, m='panel'):
    B.add(p, [[0, 1, 2, 3]], m, smooth=False, uvs=uv)

def tube(pts, r, m, seg=10, joints=True):
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b); L = (b - a).length
        B.lathe_axis([(0, r), (L, r)], tuple(a), tuple((b - a) / L), m, seg=seg)
    if joints:
        for p in pts: B.sphere(p, r, m, seg=seg, rings=6)

def cyl(a, b, r0, r1, m, seg=14, cap=True):
    a, b = Vector(a), Vector(b); L = (b - a).length
    B.lathe_axis([(0, 0), (0, r0), (L, r1), (L, 0)] if cap else [(0, r0), (L, r1)], tuple(a), tuple((b - a) / L), m, seg=seg)

px, yl, yr, zb, zt, tl = C['px'], C['yl'], C['yr'], C['zb'], C['zt'], C['tilt']
xt = px + tl
# ---------- main panel face (texture top half), backing box, glareshield
quad([(px, yl, zb), (px, yr, zb), (xt, yr, zt), (xt, yl, zt)], [(0, .5), (1, .5), (1, 1), (0, 1)])
B.add([(px + .01, yl, zb), (xt + .01, yl, zt), (xt + .01, yr, zt), (px + .01, yr, zb)], [[0, 1, 2, 3]], 'dark', smooth=False)
for y in (yl, yr):   # side cheeks
    B.add([(px, y, zb), (xt, y, zt), (xt + .25, y, zt), (px + .25, y, zb)], [[0, 1, 2, 3], [3, 2, 1, 0]], 'tub', smooth=False)
B.box((xt + .04, (yl + yr) / 2, zt + .01), (.2, yl - yr + .06, .04), 'dark')                         # thin glareshield
cyl((xt - .055, yl + .03, zt + .02), (xt - .055, yr - .03, zt + .02), .016, .016, 'rubber', seg=10)   # padded lip
B.box((px + .05, (yl + yr) / 2, zb - .08), (.3, yl - yr + .06, .16), 'tub')                             # under-panel
# ---------- side consoles (texture bottom half) + tub walls
if C['cons']:
    x0, yo, zc = -.45, C['cons'][1], C['cons'][2]; x1 = C['cons'][0]; yi = yo - .2
    for s, u0 in ((1, 0), (-1, .5)):
        quad([(x0, s * yo, zc), (x1, s * yo, zc), (x1, s * yi, zc), (x0, s * yi, zc)][::(1 if s > 0 else -1)] if False else
             [(x0, s * yo, zc), (x0, s * yi, zc), (x1, s * yi, zc), (x1, s * yo, zc)],
             [(u0, 0), (u0 + .5, 0), (u0 + .5, .5), (u0, .5)])
        B.box(((x0 + x1) / 2, s * (yi - .01), zc - .2), (x1 - x0, .02, .4), 'tub')                        # console inner wall
        B.box(((x0 + x1) / 2, s * (yo + .06), zc + .08), (x1 - x0 + .3, .12, .5), 'tub')                   # cockpit wall / sill
        cyl((x0 - .2, s * (yo + .07), zc + .34), (x1 + .25, s * (yo + .05), zc + .34), .022, .022, 'rubber', seg=10, cap=False)
    B.box((.2, 0, -1.08), (1.4, 1.2, .04), 'dark')                                                       # floor
# ---------- canopy / windshield frames
fr = 'frame'
def arch(x, A, Bz, z0, r, n=18, m=fr):
    tube([(x - .08 * math.sin(math.pi * i / n), A * math.cos(math.pi * i / n), z0 + Bz * math.sin(math.pi * i / n)) for i in range(n + 1)], r, m, joints=False)
if C['canopy'] == 'bubble':
    arch(-.75, .56, .62, -.16, .03)                          # rear hoop behind the head
    for s in (1, -1): cyl((-.8, s * .58, -.2), (1.2, s * .6, zt + .02), .018, .018, fr, cap=False)
    if TYPE == 'koncept':
        arch(1.35, .62, .8, zt + .02, .01, m='neon'); cyl((xt - .05, .47, zt + .04), (xt - .05, -.47, zt + .04), .006, .006, 'cyan', cap=False)
elif C['canopy'] in ('fighter', 'soviet'):
    s7 = C['canopy'] == 'soviet'
    AX, AA, AB, AZ = 1.25, .6, .78, zt + .02
    arch(AX, AA, AB, AZ, .024 if s7 else .018)
    arch(-.7, .56, .62, -.16, .035)
    if s7:                                                   # flat windscreen: thin posts well outside the aim point
        zp = AZ + AB * math.sqrt(1 - (.3 / AA) ** 2)
        for s in (1, -1): tube([(xt + .02, s * .3, zt + .04), (AX - .04, s * .3, zp)], .02, fr)
        cyl((AX - .04, .3, zp), (AX - .04, -.3, zp), .018, .018, fr, cap=False)
        # ASP gunsight: small body low on the coaming + reflector glass
        B.box((xt - .03, 0, zt + .06), (.1, .07, .05), 'dark'); B.box((xt - .08, 0, zt + .05), (.03, .06, .04), 'metal')
        B.add([(xt, .05, zt + .085), (xt, -.05, zt + .085), (xt + .03, -.05, zt + .17), (xt + .03, .05, zt + .17)], [[0, 1, 2, 3], [3, 2, 1, 0]], 'glass', smooth=False)
    else:                                                    # HUD combiner glass around the aim point
        B.box((xt - .02, 0, zt + .05), (.12, .12, .04), 'dark')
        for dx, h in ((0, .2), (.04, .22)):
            B.add([(xt + dx, .07, zt + .07), (xt + dx, -.07, zt + .07), (xt + dx + .04, -.07, zt + .07 + h), (xt + dx + .04, .07, zt + .07 + h)], [[0, 1, 2, 3], [3, 2, 1, 0]], 'glass', smooth=False)
    for s in (1, -1): cyl((-.8, s * .58, -.2), (AX, s * .6, AZ), .02, .02, fr, cap=False)
elif C['canopy'] == 'liner':
    top, bot = .58, zt + .06
    for y, k in ((.62, 1), (-.58, 1), (-1.78, 1)):
        tube([(xt + .02, y, bot), (xt + .38, y * (1 if abs(y) < .7 else .97), top)], .03 if abs(y + .58) < .01 else .04, fr)
    cyl((xt + .38, .66, top), (xt + .38, -1.82, top), .035, .035, fr)
    for s, y in ((1, .7), (-1, -1.86)):                      # side window frames + walls
        cyl((-.5, y, top - .05), (xt + .3, y, top - .02), .04, .04, fr); cyl((-.5, y, -.3), (xt, y, -.3), .045, .045, fr)
        tube([(.2, y, -.3), (.25, y, top - .04)], .04, fr)
        B.box((.2, y + s * .05, -.75), (1.6, .08, .9), 'tub')
        B.box((-.2, y - s * .02, -.33), (1.3, .12, .06), 'dark')          # arm-rest sill
    B.box((.1, -.58, .74), (1.4, 2.8, .05), 'tub')                       # ceiling
    quad([(.45, .6, .7), (-.4, .6, .7), (-.4, -1.75, .7), (.45, -1.75, .7)], [(0, .5), (0, 0), (.5, 0), (.5, .5)])  # overhead panel (above the head)
    # centre pedestal with thrust levers
    quad([(.05, -.4, -.55), (.05, -.72, -.55), (.78, -.72, -.74), (.78, -.4, -.74)], [(.5, 0), (1, 0), (1, .5), (.5, .5)])
    B.box((.42, -.56, -.95), (.75, .32, .4), 'tub'); B.box((.2, -.56, -1.12), (1.8, 2.6, .04), 'dark')
    B.use('thr')
    for y in (-.5, -.62):
        tube([(.42, y, -.62), (.32, y, -.42)], .012, 'metal', joints=False); cyl((.32, y + .045, -.41), (.32, y - .045, -.41), .028, .028, 'grip')
    B.use('body')
# ---------- controls
def grip_stick(base, top, r=.024, L=.14, style='stick'):
    tube([base, top], .014 if style != 'soviet' else .018, 'metal', joints=False)
    cyl(base, (base[0] - .02, base[1], base[2] + .12), .09, .03, 'rubber', seg=16)            # boot
    gx, gy, gz = top
    if style == 'soviet':     # thick bakelite grip + brake lever loop + red button
        cyl((gx, gy, gz), (gx - .03, gy, gz + .16), .028, .032, 'grip', seg=14)
        B.sphere((gx - .03, gy, gz + .17), .034, 'grip', seg=14, rings=8)
        cyl((gx - .035, gy + .01, gz + .19), (gx - .035, gy + .01, gz + .205), .012, .012, 'red')
        tube([(gx + .02, gy, gz + .12), (gx + .09, gy, gz + .1), (gx + .1, gy, gz + .02), (gx + .03, gy, gz + .01)], .007, 'chrome')
        cyl((gx - .02, gy - .03, gz + .13), (gx - .02, gy - .05, gz + .13), .01, .01, 'metal')
    elif style == 'hotas':
        cyl((gx, gy, gz), (gx - .045, gy, gz + .16), .03, .036, 'grip', seg=14)
        B.box((gx - .05, gy, gz + .175), (.07, .06, .04), 'grip', rot_y=-.3)
        for dy in (.015, -.015): cyl((gx - .06, gy + dy, gz + .19), (gx - .06, gy + dy, gz + .205), .008, .008, 'metal')
        cyl((gx - .04, gy + .03, gz + .2), (gx - .04, gy + .03, gz + .214), .01, .01, 'red')
        B.box((gx + .025, gy, gz + .1), (.02, .025, .045), 'metal', rot_y=.4)                     # trigger
        B.box((gx - .02, gy - .035, gz + .06), (.06, .02, .05), 'grip')                             # pinky lever
    else:                     # sport: slim grip, yellow top
        cyl((gx, gy, gz), (gx - .02, gy, gz + .13), .022, .026, 'grip', seg=12)
        B.sphere((gx - .02, gy, gz + .135), .028, 'yellow', seg=12, rings=6)
        cyl((gx - .005, gy + .02, gz + .1), (gx + .02, gy + .02, gz + .1), .007, .007, 'red')

origins = {}
if C['ctl'] in ('stick', 'hotas', 'soviet'):
    B.use('yoke'); base = (.6, 0, -1.0); top = (.5, 0, -.29 if C['ctl'] != 'soviet' else -.32)
    grip_stick(base, top, style=C['ctl']); origins['yoke'] = base
    B.use('thr'); ty = C['cons'][1] - .1; tz = C['cons'][2]
    B.box((.05, ty, tz + .01), (.4, .06, .02), 'dark')
    if C['ctl'] == 'hotas':
        tube([(.08, ty, tz), (.03, ty, tz + .1)], .012, 'metal', joints=False); B.box((.0, ty - .01, tz + .13), (.11, .07, .06), 'grip')
        cyl((-.02, ty - .05, tz + .14), (-.02, ty - .06, tz + .14), .01, .01, 'red')
    else:
        tube([(.08, ty, tz), (.04, ty, tz + .12)], .01, 'metal', joints=False)
        B.sphere((.035, ty, tz + .14), .03 if C['ctl'] == 'soviet' else .025, 'grip' if C['ctl'] == 'soviet' else 'red', seg=12, rings=6)
    origins['thr'] = (.08, ty, tz)
elif C['ctl'] == 'yoke':
    for name, y0 in (('', 0), ('2', -1.12)):
        B.use('col' + name); colb = (.82, y0, -1.2); hub = (.55, y0, -.3)
        cyl(colb, hub, .04, .032, 'tub', seg=14); cyl((.82, y0, -1.2), (.82, y0, -1.1), .1, .1, 'rubber', seg=16)
        origins['col' + name] = colb
        B.use('yoke' + name); h = Vector(hub)
        B.box((h.x - .02, y0, h.z + .02), (.05, .16, .07), 'tub')
        quad([(h.x - .046, y0 + .06, h.z - .005), (h.x - .046, y0 - .06, h.z - .005), (h.x - .046, y0 - .06, h.z + .045), (h.x - .046, y0 + .06, h.z + .045)],
             [(.08, .52), (.17, .52), (.17, .56), (.08, .56)])
        for s in (1, -1):
            tube([(h.x - .02, y0 + s * .06, h.z + .02), (h.x - .03, y0 + s * .13, h.z - .01), (h.x - .045, y0 + s * .15, h.z + .1), (h.x - .05, y0 + s * .13, h.z + .17)], .02, 'grip')
            cyl((h.x - .05, y0 + s * .125, h.z + .17), (h.x - .05, y0 + s * .12, h.z + .185), .015, .015, 'red' if s > 0 else 'grip')
        origins['yoke' + name] = tuple(h)
    B.use('body')
elif C['ctl'] == 'butterfly':
    B.use('col'); hub = (.52, 0, -.26); cyl((xt - .05, 0, -.36), hub, .03, .026, 'dark', seg=14); origins['col'] = (xt - .05, 0, -.36)
    B.use('yoke'); h = Vector(hub)
    tube([(h.x, .17, h.z + .12), (h.x, .17, h.z - .07), (h.x, .1, h.z - .1), (h.x, -.1, h.z - .1), (h.x, -.17, h.z - .07), (h.x, -.17, h.z + .12)], .022, 'grip')
    B.box((h.x + .01, 0, h.z - .04), (.04, .2, .1), 'dark')
    quad([(h.x - .012, .09, h.z - .085), (h.x - .012, -.09, h.z - .085), (h.x - .012, -.09, h.z + .0), (h.x - .012, .09, h.z + .0)], [(.03, .63), (.47, .63), (.47, .92), (.03, .92)])
    for s in (1, -1):
        cyl((h.x - .015, s * .17, h.z + .12), (h.x - .015, s * .17, h.z - .06), .006, .006, 'neon', cap=False)
        cyl((h.x - .02, s * .17, h.z + .14), (h.x - .02, s * .17, h.z + .155), .014, .014, 'cyan')
    origins['yoke'] = tuple(h)
    B.use('thr'); ty = C['cons'][1] - .1; tz = C['cons'][2]
    tube([(.08, ty, tz), (.04, ty, tz + .11)], .01, 'metal', joints=False); B.box((.03, ty, tz + .13), (.08, .05, .05), 'neon'); origins['thr'] = (.08, ty, tz)
B.use('body')
B.export(OUT, origins)
