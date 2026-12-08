# "LABE AIR" classic livery: white top, light-grey belly, navy cheatline with red pinstripe, navy tail with Labe waves.
# Two atlases: fuselage+fin (liner_fus_*) and wings+stabilisers (liner_wing_*). usage: python liner_tex.py <outdir>
import sys, os, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from liner_def import *
from texlib import Canvas, FONT

OUT = sys.argv[1]
NAVY, RED, WHITE, BELLY, LINE, DARK = (18, 38, 92), (200, 28, 40), (244, 245, 247), (196, 200, 206), (150, 154, 160), (20, 26, 34)

# ================= fuselage + fin
F = FUS_ATLAS; s = F['scale']
C = Canvas(base=WHITE)
TOP = lambda x, y: C.PX((x * s, y * s))
SL = lambda x, z: C.PX((-x * s, F['side_z0'] + z * s))
SR = lambda x, z: C.PX((x * s, F['side_z1'] + z * s))
xs = np.linspace(-18.75, 18.75, 300)
# top view: frames, lap joints, antennas footprints, emergency exit hatches over the wing
for x in np.arange(17.0, -18.0, -2.1):
    hw = section(x)[0]; C.line(TOP, (x, -hw), (x, hw), 1, LINE, 25); C.rivets(TOP, (x, -hw * .95), (x, hw * .95), .12, .05, (200, 202, 206))
for f in (0.35, 0.75):
    for sg in (1, -1): C.polyline(TOP, [(x, sg * section(x)[0] * f) for x in xs[20:-10]], 1, LINE, 20)
C.text(TOP, NAME, 6.0, 0.0, 0.42, fill=NAVY)                       # roof titles readable from the top-down camera
# cockpit roof windows / escape hatch outline
C.poly(TOP, [(16.8, -0.4), (16.2, -0.4), (16.2, 0.4), (16.8, 0.4)], outline=LINE, w=1, depth=30)

for P in (SL, SR):
    # belly grey below the waterline
    pts = [(x, section(x)[3] - 0.55) for x in xs] + [(x, -3.0) for x in xs[::-1]]
    C.poly(P, pts, fill=BELLY)
    # cheatline (navy) along the windows + red pinstripe below
    up = [(x, section(x)[3] + WIN_Z + 0.42) for x in xs if x < 17.6]
    lo = [(x, section(x)[3] + WIN_Z - 0.38) for x in xs if x < 17.6][::-1]
    C.poly(P, up + lo, fill=NAVY)
    C.polyline(P, [(x, section(x)[3] + WIN_Z - 0.55) for x in xs if x < 17.4], 4, RED, 0)
    # passenger windows (white-framed dark ovals inside the cheatline)
    for x in WIN_X:
        if abs(x - 1.2) < 0.6 or abs(x + 0.6) < 0.4: continue     # over-wing exits
        z = section(x)[3] + WIN_Z
        px, pz = P(x, z); w = C.m(0.12 * s); h = C.m(0.19 * s)
        C.dc.rounded_rectangle([px - w - 3, pz - h - 3, px + w + 3, pz + h + 3], radius=int(w), fill=(200, 205, 215))
        C.dc.rounded_rectangle([px - w, pz - h, px + w, pz + h], radius=int(w), fill=DARK)
        C.dh.rounded_rectangle([px - w, pz - h, px + w, pz + h], radius=int(w), fill=96)
    # doors: 2 front, 2 rear, over-wing exits
    for (x, w, h) in ((15.2, 0.86, 1.85), (-13.2, 0.86, 1.85), (1.2, 0.5, 0.95), (-0.6, 0.5, 0.95)):
        z0 = section(x)[3] - (0.55 if h > 1 else -0.1)
        C.poly(P, [(x - w / 2, z0), (x + w / 2, z0), (x + w / 2, z0 + h), (x - w / 2, z0 + h)], outline=(120, 124, 130), w=2, depth=55)
    for x in (15.2, -13.2):   # door windows
        z = section(x)[3] + WIN_Z + 0.2; px, pz = P(x, z); r = C.m(0.1 * s)
        C.dc.ellipse([px - r, pz - r, px + r, pz + r], fill=DARK)
    # cockpit windows (dark, slanted)
    cz = section(17.0)[3]
    for (x0, x1) in ((17.85, 17.25), (17.15, 16.6), (16.5, 16.0)):
        C.poly(P, [(x0, cz + 0.55), (x1, cz + 0.62), (x1 + 0.08, cz + 0.98), (x0 - 0.15, cz + 0.88)], fill=DARK, outline=(90, 94, 100), w=2)
    # titles + registration + flag
    C.text(P, NAME, 6.5, section(6.5)[3] + 1.02, 0.42, fill=NAVY)
    C.text(P, REG, -15.6, section(-15.6)[3] + 0.15, 0.2, fill=NAVY)
    # frames / panel joints
    for x in np.arange(17.0, -17.5, -2.1):
        h = section(x); C.line(P, (x, h[3] - h[2]), (x, h[3] + h[1]), 1, LINE, 25)
    # radome joint
    C.line(P, (17.9, section(17.9)[3] - 1.0), (17.9, section(17.9)[3] + 0.4), 2, LINE, 40)
    # fin: navy with Labe waves + red sun
    rle, rte, tle, tte = (FIN['rle'][0], FIN['rle'][2]), (FIN['rte'][0], FIN['rte'][2]), (FIN['tle'][0], FIN['tle'][2]), (FIN['tte'][0], FIN['tte'][2])
    C.poly(P, [rle, tle, tte, rte], fill=NAVY)
    def fat(f, c):
        le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f); te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
        return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
    sx, sz = fat(.62, .45); px, pz = P(sx, sz); r = C.m(1.05 * s)
    C.dc.ellipse([px - r, pz - r, px + r, pz + r], fill=RED)
    for k, (f0, amp) in enumerate(((0.18, .25), (0.3, .22), (0.42, .2))):
        wave = [fat(f0 + amp * 0.25 * math.sin(c * 2 * math.pi * 1.2 + k), c) for c in np.linspace(0, 1, 40)]
        wave2 = [fat(f0 + 0.07 + amp * 0.25 * math.sin(c * 2 * math.pi * 1.2 + k), c) for c in np.linspace(1, 0, 40)]
        C.poly(P, wave + wave2, fill=WHITE)
    C.poly(P, [fat(.05, .74), fat(.95, .74), fat(.95, 1), fat(.05, 1)], outline=(10, 22, 60), w=2, depth=60)   # rudder
    # APU exhaust soot
    for i in range(20):
        C.line(P, (-18.0 - i * .03, section(-18)[3] - .3), (-18.0 - i * .03, section(-18)[3] + .3), 3, (170 - i * 3, 170 - i * 3, 172 - i * 3), 0)
C.weather(grain=0.025, streak=0.02, seed=5)
os.makedirs(OUT, exist_ok=True)
C.save(f'{OUT}/liner_fus_col.png', f'{OUT}/liner_fus_nrm.png')

# ================= wings + stabilisers (top view, shared by the underside)
Wd = WING_ATLAS; sw = Wd['scale']
D = Canvas(base=(214, 217, 222))
TW = lambda x, y: D.PX(((x - Wd['x_off']) * sw, y * sw))
def surface(d, nrib, spoilers=False, flaps=None, ail=None, slats=False):
    for sg in (1, -1):
        rle, tle, tte, rte = [(x, sg * y) for x, y in planform(d)]
        def at(f, c):
            le = (rle[0] + (tle[0] - rle[0]) * f, rle[1] + (tle[1] - rle[1]) * f); te = (rte[0] + (tte[0] - rte[0]) * f, rte[1] + (tte[1] - rte[1]) * f)
            return (le[0] + (te[0] - le[0]) * c, le[1] + (te[1] - le[1]) * c)
        D.poly(TW, [rle, tle, tte, rte], outline=(150, 154, 160), w=1, depth=25)
        for i in range(1, nrib): D.line(TW, at(i / nrib, .12), at(i / nrib, .7), 1, (172, 176, 182), 14)
        for c in (0.15, 0.4, 0.65):
            D.line(TW, at(.01, c), at(.99, c), 1, (165, 169, 175), 18); D.rivets(TW, at(.01, c), at(.99, c), .25, .06, (190, 193, 198))
        if slats:
            for i in range(5): D.poly(TW, [at(.04 + i * .19, 0), at(.21 + i * .19, 0), at(.21 + i * .19, .1), at(.04 + i * .19, .1)], outline=(120, 124, 130), w=1.5, depth=55)
        if flaps:
            for (a, b) in flaps: D.poly(TW, [at(a, .74), at(b, .74), at(b, 1), at(a, 1)], outline=(110, 114, 120), w=2, depth=64)
        if ail: D.poly(TW, [at(ail[0], .76), at(ail[1], .76), at(ail[1], 1), at(ail[0], 1)], outline=(110, 114, 120), w=2, depth=64)
        if spoilers:
            for i in range(5): D.poly(TW, [at(.12 + i * .1, .6), at(.21 + i * .1, .6), at(.21 + i * .1, .73), at(.12 + i * .1, .73)], outline=(130, 134, 140), w=1.5, depth=50)
        yield sg, at
for sg, at in surface(WING, 12, spoilers=True, flaps=((.02, .32), (.36, .7)), ail=(.72, .95), slats=True):
    # walkway, fuel caps, wing-root dark sealant, red "no step" outline
    D.poly(TW, [at(.03, .35), at(.14, .35), at(.14, .6), at(.03, .6)], outline=(200, 30, 40), w=1.5)
    for f in (.3, .6):
        px, py = TW(*at(f, .5)); r = D.m(0.12 * sw)
        D.dc.ellipse([px - r, py - r, px + r, py + r], outline=(120, 124, 130), width=3)
    D.text(TW, NAME, *at(.5, .42), 0.9, rot=-90 if sg < 0 else 90, fill=NAVY)
for _ in surface(HSTAB, 5, ail=(.05, .95)): pass
D.weather(grain=0.03, streak=0.03, seed=9)
D.save(f'{OUT}/liner_wing_col.png', f'{OUT}/liner_wing_nrm.png')
print('tex ok')
