# "KONCEPT Z" — secret stealth delta (game id: koncept). Metres = game units (FLY_GLB l = 13.8 -> scale 1).
# +X nose, +Y left, +Z up. Matches the old procedural layout: engines at y ±1.65 / z 0.70, nozzles x≈-4,
# canted twin fins at y ±2.5, laser emitter under the nose at (3.6, 0, -0.42).
import math

SECTIONS = [  # x, half-width, top, bottom, z-centre
    (8.30, 0.02, 0.02, 0.02, 0.00),
    (7.70, 0.26, 0.15, 0.11, 0.02),
    (6.80, 0.58, 0.28, 0.21, 0.05),
    (5.60, 0.90, 0.42, 0.29, 0.08),
    (4.40, 1.12, 0.55, 0.35, 0.10),
    (3.20, 1.32, 0.60, 0.39, 0.10),
    (1.80, 1.52, 0.56, 0.41, 0.08),
    (0.20, 1.66, 0.48, 0.41, 0.06),
    (-1.60, 1.66, 0.42, 0.39, 0.05),
    (-3.00, 1.52, 0.36, 0.33, 0.05),
    (-4.00, 1.30, 0.29, 0.27, 0.05),
]
SUPER_N = 3.4                   # chined stealth section
WING = dict(rle=(5.2, 0.9, 0.04), rte=(-3.75, 0.9, 0.04), tle=(-3.05, 7.9, -0.06), tte=(-4.45, 7.9, -0.06), tr=0.07, tt=0.035)
VT_CANT = math.radians(22); VT_H = 2.6
def _tip(y0, x, z0=0.25): return (x, y0 + VT_H * math.sin(VT_CANT), z0 + VT_H * math.cos(VT_CANT))
VTAIL = dict(rle=(-1.3, 2.5, 0.25), rte=(-4.05, 2.5, 0.25), tle=_tip(2.5, -3.65), tte=_tip(2.5, -4.75), tr=0.06, tt=0.04)
CANOPY = dict(x0=4.95, x1=1.75, width=0.62, height=0.58)
ENG_Y, ENG_Z = 1.65, 0.70
ENG_X0, ENG_X1 = 1.25, -3.75     # intake lip, nozzle exit plane
NOZ_X = -4.15
LASER = (3.6, 0.0, -0.42)
REG = 'OK-ZZ01'


def section(x):
    S = SECTIONS
    if x >= S[0][0]: return S[0][1:]
    if x <= S[-1][0]: return S[-1][1:]
    for i in range(len(S) - 1):
        if S[i][0] >= x >= S[i + 1][0]: break
    p0 = S[max(i - 1, 0)]; p1 = S[i]; p2 = S[i + 1]; p3 = S[min(i + 2, len(S) - 1)]
    t = (p1[0] - x) / (p1[0] - p2[0]); out = []
    for k in range(1, 5):
        a, b, c, d = p0[k], p1[k], p2[k], p3[k]
        v = 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3)
        out.append(max(v, 0.01) if k < 4 else v)
    return tuple(out)


def ring_point(x, ang):
    hw, ht, hb, zc = section(x); c, s = math.cos(ang), math.sin(ang); e = 2.0 / SUPER_N
    return (x, hw * math.copysign(abs(c) ** e, c), zc + (ht if s >= 0 else hb) * math.copysign(abs(s) ** e, s))


def planform(d):
    return [d['rle'][:2], d['tle'][:2], d['tte'][:2], d['rte'][:2]]

BODY_ATLAS = dict(x_off=2.0, side_z0=5.6, side_z1=-8.0, scale=1.25)   # body + nacelles + fins
WING_ATLAS = dict(x_off=1.9, side_z0=0, side_z1=0, scale=1.2)         # delta wing (top projection)
