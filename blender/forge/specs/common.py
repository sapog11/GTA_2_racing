# Shared detail + tuning library for FORGE specs.  Every spec supplies tables/params; this builds lamps, grilles, kit and all tuning parts.
import math
from mathutils import Vector

FRONT = (-1, 0, 0); REAR = (1, 0, 0); DOWN = (0, 0, -1)
SHAPES = {   # normalised (u along y outward, v up) outlines
    'slit':  [(0, 0), (.49, .23), (.99, .74), (1, 1), (.49, .84), (0, .65)],
    'wide':  [(0, .12), (.05, 0), (.95, 0), (1, .12), (1, .88), (.95, 1), (.05, 1), (0, .88)],
    'blade': [(0, .2), (.6, 0), (1, .1), (1, .75), (.55, 1), (0, .6)],
    'round': [(.5 + .5 * math.cos(2 * math.pi * k / 16), .5 + .5 * math.sin(2 * math.pi * k / 16)) for k in range(16)],
    'tall':  [(0, 0), (1, 0), (1, 1), (.15, 1), (0, .8)],
    'hex':   [(.25, 0), (.75, 0), (1, .5), (.75, 1), (.25, 1), (0, .5)],
    'arrow': [(0, 0), (1, .25), (1, 1), (0, .7)],
}


def run_details(G):
    ray, strip, patch, dbm, lin, math_, L_, SP = G['ray'], G['strip'], G['patch'], G['dbm'], G['lin'], G['math'], G['L'], G['SP']
    g = lambda n, d=None: getattr(SP, n, d)
    nrm = lambda n: Vector((n.x, n.y * .3, 0)).normalized()
    OX = L_ + 700

    def mapped(shape, box, sy):
        y0, y1, z0, z1 = box
        return [(sy * (y0 + u * (y1 - y0)), z0 + v * (z1 - z0)) for u, v in SHAPES[shape]]
    def edge_strip(part, poly_pts, dirv, ox, w, h, off, taper=2):
        P, N = [], []
        for (a, c), (b, d) in zip(poly_pts, poly_pts[1:]):
            for t in range(8):
                y, z = a + (b - a) * t / 8, c + (d - c) * t / 8
                p_, n_ = ray((ox, y, z), dirv)
                if p_: P.append(p_); N.append(nrm(n_) if dirv == FRONT else n_)
        if len(P) > 5: strip(part, P, N, w, h, off=off, taper=taper)

    # ---------------- headlights
    HL = g('HL')                                      # dict(box=(y0,y1,z0,z1), shape, eyes=[(cy,cz,r)], cells=n)
    for sy in (1, -1):
        shape, box = HL.get('shape', 'slit'), HL['box']
        if HL.get('cells'):                           # pixel-style: n x m little squares
            nx, nz = HL['cells']; y0, y1, z0, z1 = box; dy, dz = (y1 - y0) / nx, (z1 - z0) / nz
            for i in range(nx):
                for j in range(nz):
                    poly = [(sy * (y0 + (i + a) * dy), z0 + (j + b) * dz) for a, b in ((.1, .1), (.9, .1), (.9, .9), (.1, .9))]
                    patch(dbm('Lamp_Bulb' if (i + j) % 2 == 0 else 'Lamp_Front'), poly, FRONT, OX, 2.0, 2)
            patch(dbm('Glass_Lens'), [(sy * y0, z0), (sy * y1, z0), (sy * y1, z1), (sy * y0, z1)], FRONT, OX, 4.0, 3)
            continue
        poly = mapped(shape, box, sy)
        patch(dbm('Chrome_Reflector' if HL.get('chrome', True) else 'Lamp_Front'), poly, FRONT, OX, 1.0, 3)
        patch(dbm('Glass_Lens'), poly, FRONT, OX, 3.5, 3)
        for cy_, cz_, r_ in HL.get('eyes', []):
            patch(dbm('Lamp_Bulb'), [(sy * (cy_ + r_ * math_.cos(2 * math_.pi * k / 16)), cz_ + r_ * math_.sin(2 * math_.pi * k / 16)) for k in range(16)], FRONT, OX, 2.0, 2)
        if HL.get('drl', True):
            top = [p for p in poly if True]
            y0, y1, z0, z1 = box
            edge_strip(dbm('Lamp_Drl'), [(sy * (y0 + .02 * (y1 - y0)), z1 - .08 * (z1 - z0)), (sy * (y0 + .5 * (y1 - y0)), z1 - .06 * (z1 - z0)), (sy * (y1 - .02 * (y1 - y0)), z1 - .04 * (z1 - z0))], FRONT, OX, 8, 3, 2.0)

    # ---------------- grille / intakes
    GR = g('GRILLE')                                  # dict(box, bars, side=(y0,y1,z0,z1) or None, chromeframe)
    if GR:
        y0, y1, z0, z1 = GR['box']
        patch(dbm('Dark_Grille'), [(y0, z0), (y1, z0), (y1 * 1.04, z1), (y0 * 1.04, z1)], FRONT, OX, 1.0, 3)
        for k in range(GR.get('bars', 0)):
            z = z0 + (k + 1) * (z1 - z0) / (GR['bars'] + 1)
            edge_strip(dbm('Chrome_Grille'), [(y0 * .95, z), (y1 * .95, z)], FRONT, OX, 10, 6, 1.5)
        if GR.get('frame'):
            edge_strip(dbm('Chrome_Grille'), [(y0, z1), (y1, z1), (y1, z0), (y0, z0), (y0, z1)], FRONT, OX, 14, 8, 1.2)
        if GR.get('side'):
            for sy in (1, -1):
                a, b, c, d = GR['side']
                patch(dbm('Dark_Grille'), [(sy * a, c), (sy * b, c), (sy * b, d), (sy * a, d + 20)], FRONT, OX, 1.0, 3)
        if GR.get('glow', True):
            edge_strip(dbm('Glow_Edge'), [(y0, z1 + 8), (y1, z1 + 8)], FRONT, OX, 7, 4, 1.0, 3)

    # ---------------- rear lamps, plate, exhaust
    RL = dict(g('RLAMP')); Wend = SP.W[max(SP.W)]; RL['box'] = (.18 * Wend, .98 * Wend, RL['box'][2], RL['box'][3])
    for sy in (1, -1):
        patch(dbm('Lamp_Rear'), mapped(RL.get('shape', 'wide'), RL['box'], sy), REAR, -700, 4.0, 3)
    if RL.get('bar'):
        P, N = [], []
        for y in lin(-RL['box'][1], RL['box'][1], 40):
            p_, n_ = ray((-700, y, RL['bar']), REAR)
            if p_: P.append(p_); N.append(n_)
        if len(P) > 8: strip(dbm('Lamp_Rear'), P, N, 40, 3, off=1.0, taper=3)
    pc, pw, ph = g('PLATE', (0, 250, 440)); pz = pw
    patch(dbm('Plate_White'), [(-250, g('PZ', 440) - 60), (250, g('PZ', 440) - 60), (250, g('PZ', 440) + 60), (-250, g('PZ', 440) + 60)], REAR, -700, 1.0, 2)
    for (ey, ez, er) in g('EXH', []):
        p_, n_ = ray((-700, ey, ez), REAR)
        if p_:
            bmx = dbm('Chrome_Exhaust'); N_ = 14
            A = [bmx.verts.new(p_ + Vector((0, er * math_.cos(2 * math_.pi * k / N_), er * math_.sin(2 * math_.pi * k / N_)))) for k in range(N_)]
            B = [bmx.verts.new(p_ + Vector((-80, er * math_.cos(2 * math_.pi * k / N_), er * math_.sin(2 * math_.pi * k / N_)))) for k in range(N_)]
            for k in range(N_): bmx.faces.new((A[k], A[(k + 1) % N_], B[(k + 1) % N_], B[k]))

    # ---------------- body kit (always on)
    WR = g('WR', 340); WZ = g('WHEEL_Z', WR); gap = g('ARCH_GAP', 28)
    def arch_points(wf, sg, rr):
        Pp, Nn = [], []
        for deg in range(-8, 189, 6):
            a = math_.radians(deg); x, z = L_ - wf + rr * math_.cos(a), WZ + rr * math_.sin(a)
            p_, n_ = ray((x, sg * 2400, z), (0, -sg, 0))
            if p_ and abs(n_.z) < .5: Pp.append(p_); Nn.append(n_)
        return Pp, Nn
    for wf, wr_ in SP.WHEELS:
        for sg in (1, -1):
            P, N = arch_points(wf, sg, wr_ + gap + 34)
            if len(P) > 12: strip(dbm('Body_Kit_Flares'), P, N, g('FLW', 70), 26, off=-4, taper=4)
            if g('GLOWEDGE', True):
                P, N = arch_points(wf, sg, wr_ + gap + g('FLW', 70) + 6)
                if len(P) > 12: strip(dbm('Glow_Edge'), P, N, 8, 5, off=18, taper=3)
    zsk = g('ZSK', 215); f0s, f1s = g('SKIRT', (1250, 3200))
    for sg in (1, -1):
        P, N = [], []
        for f in lin(f0s, f1s, 44):
            p_, n_ = ray((L_ - f, sg * 2400, zsk), (0, -sg, 0))
            if p_: P.append(p_); N.append(n_)
        if len(P) > 8:
            strip(dbm('Body_Kit_Skirts'), P, N, 90, 34, off=-6, taper=6)
            if g('GLOWEDGE', True): strip(dbm('Glow_Edge'), P, N, 9, 5, off=-4, taper=4)
    sw = g('SPLW', 760)
    P, N = [], []
    for y in lin(-sw, sw, 44):
        p_, n_ = ray((OX, y, g('ZSPL', 205)), FRONT)
        if p_: P.append(p_); N.append(nrm(n_))
    if len(P) > 8:
        strip(dbm('Body_Kit_Splitter'), P, N, 34, 96, off=-12, taper=3)
        if g('GLOWEDGE', True): strip(dbm('Glow_Edge'), P, N, 9, 5, off=-4, taper=3)
    P, N = [], []
    for y in lin(-700, 700, 36):
        p_, n_ = ray((-700, y, g('ZDIF', 225)), REAR)
        if p_: P.append(p_); N.append(n_)
    if len(P) > 8: strip(dbm('Trim_Kit_Diffuser'), P, N, 26, 84, off=-10, taper=3)
    # mirrors
    mf, mz = g('MIR')
    for sg in (1, -1):
        p_, n_ = ray((L_ - mf, sg * 2400, mz), (0, -sg, 0))
        if p_:
            import bmesh as _bm
            _bm.ops.create_uvsphere(dbm('Trim_MirrorShell'), u_segments=16, v_segments=10, radius=1.0,
                                    matrix=G['Matrix'].Translation(p_ + Vector((0, sg * 95, 40))) @ G['Matrix'].Diagonal((g('MIRS', 95), 40, 62, 1)))
    if g('KITWING', False): wing(G, dbm('Body_Kit_Wing'), 'duck', 0)


def cylx(bmx, a, b, r, N_=10):
    ax = (b - a).normalized(); u = ax.orthogonal().normalized(); v = ax.cross(u)
    A = [bmx.verts.new(a + (u * math.cos(2 * math.pi * k / N_) + v * math.sin(2 * math.pi * k / N_)) * r) for k in range(N_)]
    B = [bmx.verts.new(b + (u * math.cos(2 * math.pi * k / N_) + v * math.sin(2 * math.pi * k / N_)) * r) for k in range(N_)]
    for k in range(N_): bmx.faces.new((A[k], A[(k + 1) % N_], B[(k + 1) % N_], B[k]))
    bmx.faces.new(A[::-1]); bmx.faces.new(B)


def blade(G, bmx, f0, f1, zc, span, rise=1.0, pl=(-70, 90)):
    lin, L_ = G['lin'], G['L']
    prof = [(0, 0), (.06, .05), (.3, .09), (.6, .07), (.9, .035), (1, .014), (.88, 0), (.5, .012), (.2, .016), (.04, .007)]
    rgs = [[bmx.verts.new((L_ - (f0 + (f1 - f0) * t), y, zc + 10 * (1 - (abs(y) / span) ** 2) * rise + h * (f1 - f0))) for t, h in prof] for y in lin(-span, span, 25)]
    m_ = len(prof)
    for A, B in zip(rgs, rgs[1:]):
        for k in range(m_): bmx.faces.new((A[k], A[(k + 1) % m_], B[(k + 1) % m_], B[k]))
    bmx.faces.new(rgs[0][::-1]); bmx.faces.new(rgs[-1])
    for s in (1, -1):
        c = Vector((L_ - (f0 + f1) / 2, s * span, zc + 40)); vs = [bmx.verts.new(c + Vector((dx, dy, dz))) for dx in ((f1 - f0) / -2, (f1 - f0) / 2) for dy in (-6, 6) for dz in pl]
        for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)): bmx.faces.new([vs[i] for i in q])


def wing(G, bmx, kind, lvl):
    ray, lin, L_, SP = G['ray'], G['lin'], G['L'], G['SP']
    wf, wy, wh = getattr(SP, 'WING', (L_ - 300, 560, 200))[:3]
    def down(f, y):
        p_, n_ = ray((L_ - f, y, 3200), DOWN); return p_, n_
    if kind == 'duck':
        P, N = [], []
        for y in lin(-wy * 1.3, wy * 1.3, 40):
            p_, n_ = down(wf + 30, y)
            if p_: P.append(p_); N.append(Vector((0, 0, 1)))
        if len(P) > 8: G['strip'](bmx, P, N, 150, 62, off=-8, taper=4)
        return
    pz = [down(wf, s * wy)[0] for s in (1, -1)]
    if not all(pz): return
    zb = max(p.z for p in pz) + wh
    for p_ in pz: cylx(bmx, Vector((p_.x, p_.y, p_.z - 10)), Vector((L_ - (wf + 20), p_.y, zb - 16)), 14)
    span = wy + 230
    if kind == 'gt': blade(G, bmx, wf - 160, wf + 190, zb, span)
    else: blade(G, bmx, wf - 140, wf + 200, zb, span); blade(G, bmx, wf - 60, wf + 190, zb + 150, span, .5, pl=(-210, 90))


def run_opts(G):
    ray, strip, obm, lin, math_, L_, SP = G['ray'], G['strip'], G['obm'], G['lin'], G['math'], G['L'], G['SP']
    g = lambda n, d=None: getattr(SP, n, d)
    nrm = lambda n: Vector((n.x, n.y * .3, 0)).normalized()
    OX = L_ + 700
    def down(f, y):
        p_, n_ = ray((L_ - f, y, 3200), DOWN); return p_, n_
    def line_f(f0, f1, y, n=16):
        pr = [down(f, y) for f in lin(f0, f1, n)]; pr = [q for q in pr if q[0]]; return [q[0] for q in pr], [q[1] for q in pr]
    # wings
    wing(G, obm('Body_Opt_Wing_Duck'), 'duck', 1); wing(G, obm('Body_Opt_Wing_Big'), 'gt', 2); wing(G, obm('Body_Opt_Wing_Dual'), 'dual', 3)
    # hood: scoop + vents
    h0, h1, hw, hh = g('HOOD', (500, 900, 210, 70))
    bmx = obm('Body_Opt_Scoop'); fs = lin(h0, h1, 12); ys = lin(-hw, hw, 9); rows = []; ok = True
    for f in fs:
        row = []
        for y in ys:
            p_, n_ = down(f, y)
            if not p_: ok = False; break
            u = (f - h0) / (h1 - h0); v = abs(y) / hw
            row.append(bmx.verts.new(p_ + Vector((0, 0, hh * math_.sin(math_.pi * u ** .8) * max(0, 1 - v * v) ** .6 - 2))))
        if not ok: break
        rows.append(row)
    if ok:
        for a, b in zip(rows, rows[1:]):
            for k in range(len(ys) - 1): bmx.faces.new((a[k], a[k + 1], b[k + 1], b[k]))
    bmx = obm('Trim_Opt_HoodVents')
    for y in g('VENTS', (-.9, -.7, -.5, .5, .7, .9)):
        P, N = line_f(h0 - 40, h1 + 80, y * hw * 1.7 if abs(y) < 2 else y, 14)
        if len(P) > 6: strip(bmx, P, N, 22, 5, off=1.5, taper=2)
    # front lip + canards
    sw = g('SPLW', 760) + 60; bmx = obm('Body_Opt_Splitter_Race'); P, N = [], []
    for y in lin(-sw, sw, 44):
        p_, n_ = ray((OX, y, g('ZSPL', 205) - 5), FRONT)
        if p_: P.append(p_); N.append(nrm(n_))
    if len(P) > 8: strip(bmx, P, N, 70, 20, off=-6, taper=3)
    bmx = obm('Body_Opt_Canards')
    for s in (1, -1):
        P, N = [], []
        for y in (sw - 130, sw - 70, sw - 10, sw + 50):
            p_, n_ = ray((OX, s * y, g('ZSPL', 205) + 90), FRONT)
            if p_: P.append(p_); N.append(nrm(n_))
        if len(P) > 3: strip(bmx, P, N, 70, 9, off=-6)
    # diffuser
    bmx = obm('Trim_Opt_DiffuserBig'); P, N = [], []
    for y in lin(-720, 720, 40):
        p_, n_ = ray((-700, y, g('ZDIF', 225) - 10), REAR)
        if p_: P.append(p_); N.append(n_)
    if len(P) > 8: strip(bmx, P, N, 38, 130, off=-12, taper=3)
    for y in lin(-600, 600, 7):
        a, na = ray((-700, y, g('ZDIF', 225) + 15), REAR)
        if a: cylx(bmx, a + Vector((-4, 0, -10)), a + Vector((-120, 0, -70)), 9)
    # armour
    zsk = g('ZSK', 215); f0s, f1s = g('SKIRT', (1250, 3200)); bmx = obm('Trim_Opt_ArmorSide')
    for sg in (1, -1):
        for z, w_ in ((zsk, 110), (zsk + 220, 44)):
            P, N = [], []
            for f in lin(f0s, f1s, 40):
                p_, n_ = ray((L_ - f, sg * 2400, z), (0, -sg, 0))
                if p_: P.append(p_); N.append(n_)
            if len(P) > 8: strip(bmx, P, N, w_, 30, off=10, taper=5)
        for f in lin(f0s + 200, f1s - 100, 8):
            P, N = [], []
            for z in lin(zsk, zsk + 220, 7):
                p_, n_ = ray((L_ - f, sg * 2400, z), (0, -sg, 0))
                if p_: P.append(p_); N.append(n_)
            if len(P) > 4: strip(bmx, P, N, 24, 24, off=6)
    fz = g('ARMZ', 330); bmx = obm('Trim_Opt_ArmorFront'); P, N = [], []
    for y in lin(-sw + 40, sw - 40, 36):
        p_, n_ = ray((OX, y, fz), FRONT)
        if p_: P.append(p_); N.append(nrm(n_))
    if len(P) > 8: strip(bmx, P, N, 60, 56, off=34, taper=3)
    for y in (-sw * .65, -sw * .33, sw * .33, sw * .65):
        a, na = ray((OX, y, fz), FRONT); b, nb = ray((OX, y, fz + 280), FRONT)
        if a and b: cylx(bmx, a + na * 56, b + nb * 40, 14)
    bmx = obm('Trim_Opt_ArmorRear'); P, N = [], []
    for y in lin(-sw + 40, sw - 40, 36):
        p_, n_ = ray((-700, y, fz - 10), REAR)
        if p_: P.append(p_); N.append(n_)
    if len(P) > 8: strip(bmx, P, N, 60, 52, off=30, taper=3)
    # roof rack
    r0, r1, rw = g('RACK', (2000, 3200, 380)); bmx = obm('Trim_Opt_ArmorRoof')
    for y in (-rw, -rw / 3, rw / 3, rw):
        P, N = line_f(r0, r1, y, 22)
        if len(P) > 6: strip(bmx, P, N, 34, 36, off=24, taper=3)
    for f in lin(r0 + 80, r1 - 40, 4):
        pr = [down(f, y) for y in lin(-rw * 1.1, rw * 1.1, 18)]; pr = [q for q in pr if q[0]]
        if len(pr) > 6: strip(bmx, [q[0] for q in pr], [q[1] for q in pr], 38, 38, off=24, taper=2)
    bml = obm('Lamp_Opt_RoofLamps'); bmb = obm('Trim_Opt_RoofLightBar')
    for y in lin(-rw * .8, rw * .8, 4):
        p_, n_ = down(r0, y)
        if p_:
            c = p_ + Vector((0, 0, 100)); cylx(bmb, c + Vector((-22, 0, 0)), c + Vector((50, 0, 0)), 42, 16); cylx(bml, c + Vector((50, 0, 0)), c + Vector((55, 0, 0)), 35, 16)
    # neon underglow
    YL = g('GLOWY', 585); fa, fb = g('GLOWF', (430, g('L') - 350)); bmx = obm('Glow_Opt_Underglow'); loop = []
    for f in lin(fa, fb, 24): loop.append((L_ - f, YL, 75))
    for y in lin(YL, -YL, 9)[1:]: loop.append((L_ - fb, y, 75))
    for f in lin(fb, fa, 24)[1:]: loop.append((L_ - f, -YL, 75))
    for y in lin(-YL, YL, 9)[1:-1]: loop.append((L_ - fa, y, 75))
    pts = [Vector(p) for p in loop]
    for i in range(len(pts)): cylx(bmx, pts[i], pts[(i + 1) % len(pts)], 15, 8)
    bmp = obm('Glow_Opt_UnderPool')
    def ring(y0):
        r_ = [(L_ - f, y, 6) for f, y in [(f, y0) for f in lin(fa - 50, fb + 50, 12)]]
        r_ += [(L_ - (fb + 50), y, 6) for y in lin(y0, -y0, 5)[1:]]
        r_ += [(L_ - f, -y0, 6) for f in lin(fb + 50, fa - 50, 12)[1:]]
        r_ += [(L_ - (fa - 50), y, 6) for y in lin(-y0, y0, 5)[1:-1]]
        return [Vector(p) for p in r_]
    vo = [bmp.verts.new(p) for p in ring(YL + 115)]; vi = [bmp.verts.new(p) for p in ring(YL - 115)]
    for i in range(len(vo)):
        j = (i + 1) % len(vo); bmp.faces.new((vo[i], vo[j], vi[j], vi[i]))


def run_wheels(G):
    SP = G['SP']; WW = getattr(SP, 'WW', 255)
    for tag, (wf, wr_), sg, tk in (('FL', SP.WHEELS[0], 1, SP.TRACK), ('FR', SP.WHEELS[0], -1, SP.TRACK), ('RL', SP.WHEELS[1], 1, getattr(SP, 'TRACKR', SP.TRACK)), ('RR', SP.WHEELS[1], -1, getattr(SP, 'TRACKR', SP.TRACK))):
        G['make_wheel'](tag, G['L'] - wf, sg * tk, getattr(SP, 'WHEEL_Z', wr_), sg, wr_, WW)


TUNE = [
    {"id": "wing", "label": "Spoiler", "options": [{"v": 0, "label": "Žádný"}, {"v": 1, "label": "Kachní ocas", "parts": ["Body_Opt_Wing_Duck"], "price": 4500}, {"v": 2, "label": "GT křídlo", "parts": ["Body_Opt_Wing_Big"], "price": 9000}, {"v": 3, "label": "Dvouplošník", "parts": ["Body_Opt_Wing_Dual"], "price": 14000}]},
    {"id": "hood", "label": "Kapota", "options": [{"v": 0}, {"v": 1, "label": "Nasávání", "parts": ["Body_Opt_Scoop"], "price": 3500}, {"v": 2, "label": "Žebra", "parts": ["Trim_Opt_HoodVents"], "price": 3000}]},
    {"id": "front", "label": "Přední lip", "options": [{"v": 0}, {"v": 1, "label": "Závodní", "parts": ["Body_Opt_Splitter_Race", "Body_Opt_Canards"], "price": 5500}]},
    {"id": "rear", "label": "Difuzor", "options": [{"v": 0}, {"v": 1, "label": "Velký", "parts": ["Trim_Opt_DiffuserBig"], "price": 4000}]},
    {"id": "armor", "label": "Pancíř", "options": [{"v": 0}, {"v": 1, "label": "Terénní", "parts": ["Trim_Opt_ArmorSide", "Trim_Opt_ArmorFront", "Trim_Opt_ArmorRear", "Trim_Opt_ArmorRoof", "Lamp_Opt_RoofLamps", "Trim_Opt_RoofLightBar"], "price": 12000, "hp": 1.5}]},
    {"id": "glow", "label": "Neon pod autem", "options": [{"v": 0}, {"v": 1, "label": "Neon", "parts": ["Glow_Opt_Underglow", "Glow_Opt_UnderPool"], "price": 6000, "tint": True}]},
]
