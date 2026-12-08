# "ANDĚL" aerobatic monoplane (game id: sport). Metres; +X nose, +Y left, +Z up.
import math

SECTIONS = [  # x, half-width, top, bottom, z-centre
    (3.20, 0.50, 0.47, 0.46, 0.00),
    (2.60, 0.56, 0.54, 0.52, 0.00),
    (1.60, 0.56, 0.58, 0.55, 0.02),
    (0.60, 0.53, 0.56, 0.58, 0.00),
    (-0.60, 0.47, 0.51, 0.55, -0.02),
    (-1.80, 0.35, 0.43, 0.45, 0.02),
    (-2.80, 0.21, 0.35, 0.31, 0.08),
    (-3.45, 0.08, 0.26, 0.16, 0.12),
]
SUPER_N = 2.25
WING = dict(rle=(1.55, 0.45, -0.30), rte=(-0.20, 0.45, -0.30), tle=(1.22, 3.85, -0.27), tte=(0.12, 3.85, -0.27), tr=0.16, tt=0.12)
HSTAB = dict(rle=(-2.50, 0.15, 0.12), rte=(-3.35, 0.15, 0.12), tle=(-2.92, 1.58, 0.12), tte=(-3.42, 1.58, 0.12), tr=0.08, tt=0.07)
VTAIL = dict(rle=(-2.15, 0.0, 0.38), rte=(-3.48, 0.0, 0.30), tle=(-3.02, 0.0, 1.62), tte=(-3.58, 0.0, 1.62), tr=0.08, tt=0.06)
CANOPY = dict(x0=1.30, x1=-1.05, width=0.43, height=0.50, z=0.40)
SPIN_X = 3.20
PROP_R = 1.05
REG = 'OK-UL47'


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

ATLAS = dict(x_off=0.0, side_z0=6.6, side_z1=-8.4, scale=1.3)
