# Shared geometry definition of the new "jet" (fighter). Units: metres.
# Blender axes: +X = nose, +Y = left wing, +Z = up. Used by jet_tex.py (texture) and jet_build.py (mesh).
import math

# fuselage stations: (x, half_width, top_height, bottom_height, z_centre)
SECTIONS = [
    (10.40, 0.015, 0.015, 0.015, 0.02),
    (10.00, 0.13, 0.11, 0.09, 0.03),
    (9.30, 0.32, 0.25, 0.20, 0.05),
    (8.30, 0.55, 0.40, 0.31, 0.08),
    (7.00, 0.76, 0.52, 0.40, 0.11),
    (5.60, 0.92, 0.58, 0.47, 0.12),
    (4.20, 1.30, 0.58, 0.52, 0.08),
    (3.00, 1.68, 0.56, 0.55, 0.03),
    (1.00, 1.80, 0.52, 0.55, 0.00),
    (-1.50, 1.80, 0.48, 0.52, 0.00),
    (-4.00, 1.66, 0.44, 0.47, 0.00),
    (-6.20, 1.45, 0.38, 0.42, 0.00),
    (-7.70, 1.28, 0.34, 0.38, 0.00),
    (-8.40, 1.24, 0.33, 0.36, 0.00),
]
SUPER_N = 2.7          # superellipse exponent -> slightly chined, stealthy section
X_MIN, X_MAX = -10.0, 10.5

# lifting surfaces: root LE, root TE, tip LE, tip TE (x,y,z), root/tip thickness ratio
WING = dict(rle=(2.4, 1.55, 0.02), rte=(-5.6, 1.55, 0.02), tle=(-3.7, 6.10, -0.10),
            tte=(-5.35, 6.10, -0.10), tr=0.055, tt=0.04)
HSTAB = dict(rle=(-5.9, 1.30, 0.0), rte=(-8.9, 1.30, 0.0), tle=(-7.9, 3.85, -0.02),
             tte=(-9.25, 3.85, -0.02), tr=0.05, tt=0.04)
VT_CANT = math.radians(26)
VT_H = 2.75
def _vt_tip(y0, x, h=VT_H):
    return (x, y0 + h * math.sin(VT_CANT), 0.42 + h * math.cos(VT_CANT))
VTAIL = dict(rle=(-4.3, 1.18, 0.42), rte=(-7.7, 1.18, 0.42), tle=_vt_tip(1.18, -6.65),
             tte=_vt_tip(1.18, -7.95), tr=0.05, tt=0.035)

CANOPY = dict(x0=8.15, x1=4.45, width=0.52, height=0.74, z=0.52)
NOZZLES = [(-8.30, 0.62, 0.02), (-8.30, -0.62, 0.02)]
NOZ_R = 0.47
INTAKE = dict(x_front=4.6, x_back=2.2, y_in=0.95, y_out=1.72, z_top=0.32, z_bot=-0.42)


def section(x):
    """Interpolated (hw, ht, hb, zc) at x (Catmull-Rom over stations)."""
    S = SECTIONS
    if x >= S[0][0]:
        return S[0][1:]
    if x <= S[-1][0]:
        return S[-1][1:]
    for i in range(len(S) - 1):
        if S[i][0] >= x >= S[i + 1][0]:
            break
    p0 = S[max(i - 1, 0)]; p1 = S[i]; p2 = S[i + 1]; p3 = S[min(i + 2, len(S) - 1)]
    t = (p1[0] - x) / (p1[0] - p2[0])
    out = []
    for k in range(1, 5):
        a, b, c, d = p0[k], p1[k], p2[k], p3[k]
        v = 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3)
        out.append(max(v, 0.01) if k < 4 else v)
    return tuple(out)


def ring_point(x, ang):
    hw, ht, hb, zc = section(x)
    c, s = math.cos(ang), math.sin(ang)
    e = 2.0 / SUPER_N
    y = hw * math.copysign(abs(c) ** e, c)
    z = zc + (ht if s >= 0 else hb) * math.copysign(abs(s) ** e, s)
    return (x, y, z)


def planform(d):
    """Top-view polygon (x,y) of a surface, left side."""
    return [d['rle'][:2], d['tle'][:2], d['tte'][:2], d['rte'][:2]]

# texture atlas: top-view projection, square region
UV_X0, UV_Y0, UV_S = -10.0, -10.25, 20.5
TAIL_UV = {1: (12.0, 4.0), -1: (12.0, 7.2)}   # vertical tails mapped to a free atlas corner: (x shift, y base)


def uv(x, y):
    return ((x - UV_X0) / UV_S, (y - UV_Y0) / UV_S)
