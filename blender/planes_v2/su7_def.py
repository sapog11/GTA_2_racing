# Su-7B "Fitter-A" — shared geometry (metres). Blender axes: +X nose, +Y left, +Z up.
import math

# fuselage: (x, radius, z_centre); slightly taller than wide
FUS = [(8.40, 0.50, 0.0), (8.00, 0.565, 0.0), (7.00, 0.66, 0.0), (5.50, 0.74, 0.0), (4.00, 0.78, 0.0),
       (2.00, 0.80, 0.0), (-1.00, 0.80, 0.0), (-4.00, 0.78, 0.0), (-6.00, 0.74, 0.0), (-7.60, 0.67, 0.0),
       (-8.10, 0.63, 0.0)]
ZSQ = 1.05
BORT = '27'

def fus_r(x):
    if x >= FUS[0][0]: return FUS[0][1]
    if x <= FUS[-1][0]: return FUS[-1][1]
    for a, b in zip(FUS, FUS[1:]):
        if a[0] >= x >= b[0]:
            t = (a[0] - x) / (a[0] - b[0]); t = t * t * (3 - 2 * t)
            return a[1] + (b[1] - a[1]) * t

def spine_h(x):
    """extra height of the dorsal spine (gargrot) above the fuselage top"""
    if x > 2.3 or x < -6.6: return 0.0
    if x > 1.6: return 0.24 * (2.3 - x) / 0.7
    if x < -4.2: return 0.24 * (x + 6.6) / 2.4
    return 0.24

T = math.tan
WING = dict(rle=(1.9, 0.70, -0.20), rte=(-3.2, 0.70, -0.20),
            tle=(1.9 - 3.77 * T(math.radians(60)), 4.47, -0.34), tte=(1.9 - 3.77 * T(math.radians(60)) - 1.35, 4.47, -0.34),
            tr=0.07, tt=0.045)
STAB = dict(rle=(-4.75, 0.55, -0.12), rte=(-7.15, 0.55, -0.12),
            tle=(-4.75 - 2.05 * T(math.radians(55)), 2.60, -0.18), tte=(-4.75 - 2.05 * T(math.radians(55)) - 0.75, 2.60, -0.18),
            tr=0.055, tt=0.045)
FIN_Z0, FIN_H = 0.95, 2.25
FIN = dict(rle=(-3.55, 0.0, FIN_Z0), rte=(-7.35, 0.0, FIN_Z0),
           tle=(-3.55 - FIN_H * T(math.radians(56)), 0.0, FIN_Z0 + FIN_H), tte=(-3.55 - FIN_H * T(math.radians(56)) - 1.05, 0.0, FIN_Z0 + FIN_H),
           tr=0.06, tt=0.045)
CANOPY = dict(x0=4.55, x1=2.25, width=0.40, height=0.58)
NOZ_X, NOZ_R = -8.10, 0.56
FENCES = (0.42, 0.74)            # span fractions of the wing fences

# texture atlas, 20 x 20 m canvas
def A_top(x, y): return (x - 0.4, y)
def A_side(x, z, s): return (-(x - 0.4), 6.6 + z) if s > 0 else (x - 0.4, -8.4 + z)
def to_uv(a): return ((a[0] + 10) / 20, (a[1] + 10) / 20)

def planform(d):
    return [d['rle'][:2], d['tle'][:2], d['tte'][:2], d['rte'][:2]]
