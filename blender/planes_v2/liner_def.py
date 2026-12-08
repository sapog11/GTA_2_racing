# "LABE AIR" narrow-body airliner (game id: liner). Metres; +X nose, +Y left, +Z up.
import math

SECTIONS = [  # x, half-width, top, bottom, z-centre
    (18.75, 0.05, 0.05, 0.05, -0.30),
    (18.35, 0.72, 0.78, 0.62, -0.26),
    (17.40, 1.28, 1.34, 1.08, -0.16),
    (16.00, 1.72, 1.78, 1.58, -0.06),
    (14.00, 1.95, 1.97, 1.92, 0.00),
    (10.00, 1.98, 1.98, 1.98, 0.00),
    (-6.00, 1.98, 1.98, 1.98, 0.00),
    (-10.00, 1.76, 1.86, 1.46, 0.24),
    (-14.00, 1.26, 1.46, 0.82, 0.60),
    (-17.00, 0.70, 0.90, 0.36, 0.95),
    (-18.75, 0.26, 0.36, 0.16, 1.20),
]
SUPER_N = 2.0
T = math.tan; R = math.radians
WING = dict(rle=(4.0, 1.9, -1.3), rte=(-2.6, 1.9, -1.3), tle=(4.0 - 15.3 * T(R(27)), 17.2, -1.3 + 15.3 * T(R(5))),
            tte=(4.0 - 15.3 * T(R(27)) - 1.6, 17.2, -1.3 + 15.3 * T(R(5))), tr=0.14, tt=0.10)
HSTAB = dict(rle=(-13.4, 1.0, 0.9), rte=(-17.2, 1.0, 0.9), tle=(-13.4 - 5.3 * T(R(32)), 6.3, 1.3), tte=(-13.4 - 5.3 * T(R(32)) - 1.4, 6.3, 1.3), tr=0.10, tt=0.09)
FIN = dict(rle=(-11.6, 0.0, 1.7), rte=(-17.6, 0.0, 1.5), tle=(-11.6 - 6.0 * T(R(36)), 0.0, 7.9), tte=(-11.6 - 6.0 * T(R(36)) - 1.9, 0.0, 7.9), tr=0.11, tt=0.09)
ENG_Y, ENG_Z, ENG_X0, ENG_L, ENG_R = 5.8, -2.45, 6.6, 4.5, 1.05
NAME, REG = 'LABE AIR', 'OK-LBE'
WIN_Z = 0.42
WIN_X = [12.6 - 0.53 * i for i in range(46)]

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
    hw, ht, hb, zc = section(x); c, s = math.cos(ang), math.sin(ang)
    return (x, hw * c, zc + (ht if s >= 0 else hb) * s)

def planform(d):
    return [d['rle'][:2], d['tle'][:2], d['tte'][:2], d['rte'][:2]]

FUS_ATLAS = dict(x_off=0.0, side_z0=3.1, side_z1=-8.9, scale=0.5)    # fuselage + fin
WING_ATLAS = dict(x_off=-1.5, side_z0=0, side_z1=0, scale=0.55)       # wings + stabilisers (top projection)
