"""The north of the Jordan map: the cities of the limestone hills, the black basalt towns, the warm valley and the tableland's edge."""
from parts import *
from mathutils.bvhtree import BVHTree

# ---------- helpers of the north ----------
ss = lambda t: (lambda q: q * q * (3 - 2 * q))(min(1, max(0, t)))
def mixx(a, b, t): return a + (b - a) * t

def land(m, rx, ry, hf, mat, na=56, nr=13, seed=0, rough=.13, k=.55, x=0, y=0, lip=.10, cliff=None, steep=.9, skip=None):
    """ground with an uneven edge that sinks into the map. hf(x, y) is its height, mat a surface or mat(x, y, z, slope). cliff: the surface of steep places. Gives back a function for the true height of the finished ground at a place"""
    R = [1 + rough * fbm(cos(i * 2 * pi / na) * 1.6, sin(i * 2 * pi / na) * 1.6, 0, seed) for i in range(na)]; Q = [1.0, .965] + [.93 * (1 - j / (nr - 1)) ** .92 for j in range(1, nr)]; P = []
    for j, q in enumerate(Q):
        row = []
        for i in range(na): a = i * 2 * pi / na; X, Y = x + cos(a) * rx * R[i] * q, y + sin(a) * ry * R[i] * q; row.append((X, Y, -.014 if j == 0 else hf(X, Y) * ss((1 - q) / lip + .12)))
        P.append(row)
    V, F = [], []; m.sheets += 2; sh = m.sheets
    for j in range(len(Q) - 1):
        for i in range(na):
            c = [P[j][i], P[j][(i + 1) % na], P[j + 1][(i + 1) % na], P[j + 1][i]]
            if Q[j + 1] < 1e-4: c = c[:3]
            n = (Vector(c[1]) - Vector(c[0])).cross(Vector(c[2]) - Vector(c[0])); n = n.normalized() if n.length else Vector((0, 0, 1)); sl = math.hypot(n.x, n.y) / max(.05, n.z); cen = [sum(p[a] for p in c) / len(c) for a in range(3)]
            b = len(V); V += c; F.append(list(range(b, b + len(c))))
            if skip and all(skip(p[0], p[1]) for p in c): continue  # hidden under a floor: leave its room in the picture to what can be seen
            if cliff and sl > steep and j: L = 2 * pi * (rx + ry) / 2 * Q[j] / na; m.face(c, cliff, uv=[((i + d) * L / .5, p[2] / .42) for d, p in zip((0, 1, 1, 0), c)])
            else: m.face(c, mat(*cen, sl) if callable(mat) else mat, uv=[(p[0] / k, p[1] / k) for p in c], sheet=sh)
    T = BVHTree.FromPolygons(V, F)
    def z(X, Y): h = T.ray_cast(Vector((X, Y, 5)), Vector((0, 0, -1))); return h[0].z if h[0] else 0
    return z

def ribbon(m, pts, w, gz, mat, up=.006, k=.22, kerb=None, n=4, across=3):
    """a road, path or stream laid over the ground along pts. uv runs along it"""
    P = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]; c = pts[i - 1] if i else a; d = pts[i + 2] if i + 2 < len(pts) else b
        for s in range(n): t = s / n; P.append(tuple(.5 * (2 * a[e] + (b[e] - c[e]) * t + (2 * c[e] - 5 * a[e] + 4 * b[e] - d[e]) * t * t + (3 * a[e] - c[e] - 3 * b[e] + d[e]) * t ** 3) for e in (0, 1)))
    P.append(tuple(pts[-1])); G = []; L = [0]; W = w if callable(w) else (lambda t: w)
    for i, p in enumerate(P):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; u = Vector((b[0] - a[0], b[1] - a[1], 0)).normalized(); q = W(i / (len(P) - 1)) / 2; L.append(L[-1] + (math.hypot(P[i + 1][0] - p[0], P[i + 1][1] - p[1]) if i + 1 < len(P) else 0))
        row = [(p[0] - u.y * q * s, p[1] + u.x * q * s) for s in [-1 + 2 * e / across for e in range(across + 1)]]; z = [gz(*c) for c in row]; zz = max(z) if kerb == 'level' else None; G.append([(*c, (zz if zz is not None else h) + up) for c, h in zip(row, z)])
    for i in range(len(P) - 1):
        for e in range(across): c = [G[i][e], G[i][e + 1], G[i + 1][e + 1], G[i + 1][e]]; m.face(c[::-1], mat, uv=[(L[i + d] / k, f / across * w0 / k) for d, f, w0 in ((1, e, W(0)), (1, e + 1, W(0)), (0, e + 1, W(0)), (0, e, W(0)))])
        for e, s in ((0, 1), (across, -1)): a, b = G[i][e], G[i + 1][e]; f = [(a[0], a[1], a[2] - up * 2.5), (b[0], b[1], b[2] - up * 2.5), b, a]; m.face(f[::-1] if s > 0 else f, mat if kerb in (None, 'level') else kerb, k=k)
    return P

def over(gz, x, y, r, n=12):
    """the highest ground under a round footprint"""
    return max(gz(x + cos(i * 2 * pi / n) * r * q, y + sin(i * 2 * pi / n) * r * q) for i in range(n) for q in (.3, .7, 1))

def col(m, x, y, z, h, r, mat='dressed', cap='leaf', turn=0, seg=8):
    """a column for the long rows: square foot, tapering shaft, and a capital: 'leaf' (Corinthian) or 'scroll' (Ionic, its two rolls facing the way turn points)"""
    m.box(x, y, z, r * 2.9, r * 2.9, r * .7, mat, k=.2, turn=turn); t = h - r * (2.3 if cap == 'leaf' else 1.5)
    m.lathe(x, y, z, [(r * 1.28, r * .7), (r * 1.2, r * 1.2), (r, r * 1.35), (r * .84, t)], seg, mat, k=.2)
    with m.at(x, y, z + t, turn):
        if cap == 'leaf': m.lathe(0, 0, 0, [(r * .9, 0), (r * 1.12, r * .7), (r * 1.1, r * .9), (r * 1.5, r * 1.8)], seg, mat, k=.15); m.box(0, 0, r * 1.75, r * 2.9, r * 2.9, r * .55, mat, k=.2)
        elif cap == 'scroll':
            m.lathe(0, 0, 0, [(r * .84, 0), (r * 1.2, r * .6)], seg, mat, k=.2); m.box(0, 0, r * .55, r * 2.7, r * 2.3, r * .95, mat, k=.2)
            for q in (-1, 1): m.tube([(q * r * 1.35, -r * 1.25, r * .55), (q * r * 1.35, r * 1.25, r * .55)], r * .62, mat, 6, k=.15)

def beam(m, a, b, z, r, mat='dressed', trim=None):
    """the beam over two columns, with its projecting cornice"""
    t = math.atan2(b[1] - a[1], b[0] - a[0]); L = math.hypot(b[0] - a[0], b[1] - a[1]); x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    m.box(x, y, z - .001, L + r * .9, r * 2.3, r * 1.4, mat, k=.25, turn=t); m.box(x, y, z + r * 1.38, L + r * 1.4, r * 3.3, r * .8, trim or mat, k=.25, turn=t)

def row(m, a, b, n, h, r, z=0, mat='dressed', cap='leaf', skip=(), lone=(), zf=None):
    """a straight row of light columns with its beam. skip: columns that are missing; lone: beams that are missing"""
    P = [(a[0] + (b[0] - a[0]) * i / (n - 1), a[1] + (b[1] - a[1]) * i / (n - 1)) for i in range(n)]; t = math.atan2(b[1] - a[1], b[0] - a[0])
    for i, p in enumerate(P):
        if i not in skip: col(m, *p, z, h, r, mat, cap, t)
    for i in range(n - 1):
        if i not in lone and i not in skip and i + 1 not in skip: beam(m, P[i], P[i + 1], z + h, r, mat)

def hall(m, x, y, z, w, d, h, nx, ny, r, mat='dressed', turn=0, base=.08, tile='redtile', cap='leaf', wall_='limebig', steps=6, cella=True, pitch=.25, side=True, far=True):
    """a temple: podium with mouldings and a broad stair, columns all round, a walled room with a tall door, beam and cornice, and a pitched roof with its gable"""
    with m.at(x, y, z, turn):
        W, D = w + r * 5, d + r * 5; m.box(0, 0, 0, W * 1.04, D * 1.03, base * .2, mat, k=.3); m.box(0, 0, base * .2 - .001, W * .985, D * .99, base * .66, wall_, k=.3); m.box(0, 0, base * .84, W * 1.03, D * 1.02, base * .16, mat, 'paving', k=.3)
        sw = w * .78; q = .022
        for i in range(steps): m.box(0, -D / 2 * 1.02 - (i + .5) * q, 0, sw, q, base * (steps - i) / (steps + 1), mat, k=.2)
        for s in (-1, 1): m.box(s * (sw / 2 + .016), -D / 2 * 1.02 - steps * q / 2, 0, .032, steps * q + .006, base * .94, wall_, mat, k=.25)
        X = [-w / 2 + w * i / (nx - 1) for i in range(nx)]; Y = [-d / 2 + d * j / (ny - 1) for j in range(ny)]
        for i in range(nx):
            for j in range(ny):
                if j == 0 or (j == ny - 1 and far) or (i in (0, nx - 1) and side): col(m, X[i], Y[j], base, h, r, mat, cap)
        if cella:
            cw, c0, c1 = w * .66, -d * .30, d * .40; m.box(0, (c0 + c1) / 2, base, cw, c1 - c0, h * 1.02, wall_, k=.3); doorway(m, 0, c0, base, cw * .30, h * .66, frame=mat, leaf='cedar', round=False, depth=.012)
        b = base + h; e = r * 2.4; m.box(0, 0, b - .001, w + e, d + e, r * 1.5, mat, k=.25); m.box(0, 0, b + r * 1.48, w + e * .92, d + e * .92, r * 1.1, wall_, k=.25); m.box(0, 0, b + r * 2.56, w + e * 1.7, d + e * 1.7, r * .8, mat, k=.25); t = b + r * 3.34
        if tile:
            R = w * pitch; roof(m, 0, 0, t + .008, w + e, d + e, R, tile, mat, over=r * .9)
            for s in (-1, 1):
                for p in (-1, 1): A = (p * (w / 2 + e * .8), s * (d / 2 + e * .78), t + .010); m.tube([A, (0, A[1], t + .014 + R * 1.02)], r * .55, mat, 5, k=.2)
            m.lathe(0, -d / 2 - e * .70, t + R * 1.05, [(r * .9, 0), (r * .6, r * .7), (r * 1.2, r * 1.5), (0, r * 2.6)], 7, mat, k=.1)

def cavea(m, x, y, z, r, rows, rise, inner=.34, turn=0, riser='limebig', tread='dressed', rim='dressed', outer='limebig', a=pi, seg=32, aisles=6, walk=None, foot=.03, lip=.028, width=.035, stair='paving', floor='paving', batter=.02, skirt=0, bands=None, doors=0, apron=0):
    """the half round of a theatre, open to -y: steps of seats with pale edges, stairs running up between the wedges, one level walk part way, and a wall round the top"""
    a0, a1 = pi / 2 - a / 2, pi / 2 + a / 2; W = [1.0] * rows
    if walk: W[walk] = 1.9
    T = sum(W); Ri = r * inner; q = (r - Ri) / T; e = [0]
    for w in W: e.append(e[-1] + w)
    R = [Ri + q * v for v in e]; H = [foot + rise * (i + 1) / rows + (rise / rows * .9 if walk and i > walk else 0) for i in range(rows)]; top = H[-1] + lip
    pr = [(r + width + batter, -skirt), (r + width, top), (r, top), (r, H[-1])]; mt = [outer, rim]; mt += [riser]
    for i in range(rows - 1, -1, -1):
        zz = H[i]; pr.append((R[i], zz)); mt.append(tread if not bands or (i % bands) else rim); pr.append((R[i], H[i - 1] if i else 0)); mt.append(riser)
    with m.at(x, y, z, turn):
        m.lathe(0, 0, 0, pr, seg, riser, k=.25, a0=a0, a1=a1, mats=mt)
        for s in (a0, a1):
            f = lambda R0, R1, h: [(R0 * cos(s), R0 * sin(s), -skirt), (R1 * cos(s), R1 * sin(s), -skirt), (R1 * cos(s), R1 * sin(s), h), (R0 * cos(s), R0 * sin(s), h)]
            for i in range(rows): g = f(R[i], R[i + 1], H[i]); m.face(g if s == a0 else g[::-1], outer, k=.25)
            g = f(r, r + width + batter * .5, top); m.face(g if s == a0 else g[::-1], outer, k=.25)
        for j in range(aisles + 1):
            s = a0 + (a1 - a0) * (j + (.16 if j == 0 else -.16 if j == aisles else 0)) / aisles
            for i in range(rows):
                h0 = H[i - 1] if i else 0
                L_ = (R[i] - (R[i - 1] if i else Ri - q)) * .98; g = R[i] - L_ / 2; m.box(g * cos(s), g * sin(s), h0 - .001, r * .052, L_, (H[i] - h0) * .5, stair, k=.2, turn=s - pi / 2)
        if doors and walk:
            for j in range(aisles):
                s = a0 + (a1 - a0) * (j + .5) / aisles; g = R[walk + 1]; h0 = H[walk]; m.box((g - .002) * cos(s), (g - .002) * sin(s), h0, r * .07, .010, (H[walk + 1] - h0) * .92, rim, k=.2, turn=s - pi / 2); m.box((g - .008) * cos(s), (g - .008) * sin(s), h0, r * .045, .008, (H[walk + 1] - h0) * .74, DARK, k=.2, turn=s - pi / 2)
        if apron: m.face([(-r, -apron, .006), (r, -apron, .006), (r, .002, .006), (-r, .002, .006)], floor, k=.2)
        N = 20; m.prism([(Ri * cos(a0 + (a1 - a0) * i / N) * 1.0, Ri * sin(a0 + (a1 - a0) * i / N)) for i in range(N + 1)] + [(-Ri, -Ri * .24), (Ri, -Ri * .24)], 0, .009, floor, k=.2)
    return top

def arch3(m, x, y, z, w, h, d, mat='limebig', trim='dressed', turn=0, leafy=True):
    """the gate of an emperor: one great way between two small ones, four half columns on tall feet, small windows over the side ways, and a gable in the middle of the attic"""
    with m.at(x, y, z, turn):
        a = w / 2; H = h * .70; holes = [rarch(w * .25, h * .36, 9)] + [rarch(w * .125, h * .21, 7, 0, q * w * .315) for q in (-1, 1)] + [rect(q * w * .315 - w * .045, h * .40, q * w * .315 + w * .045, h * .56) for q in (-1, 1)]
        with m.at(0, -d / 2, 0): m.slab(rect(-a, 0, a, H), holes, d, mat, k=.28)
        for s in (-1, 1):
            Y = s * (d / 2 + .004)
            for X in (-.44, -.19, .19, .44): m.box(X * w, Y + s * .012, 0, w * .074, .032, h * .12, trim, k=.2); col(m, X * w, Y + s * .012, h * .12, H - h * .12, w * .021, trim, 'leaf')
            if leafy: [m.lathe(X * w, Y + s * .012, h * .15, [(w * .024, 0), (w * .040, h * .05), (w * .026, h * .06)], 8, trim, k=.1) for X in (-.44, -.19, .19, .44)]
            m.ring(0, 0, 0, 0, 0, 0, 3, trim) if 0 else None
            for X, W, S in ((0, w * .25, h * .36), (-w * .315, w * .125, h * .21), (w * .315, w * .125, h * .21)):  # the moulded face of each arch
                n = 9; r0, r1 = W / 2, W / 2 + w * .022
                for i in range(n): p, q = pi * i / n, pi * (i + 1) / n; c = [(X + r0 * cos(p), Y, S + r0 * sin(p)), (X + r1 * cos(p), Y, S + r1 * sin(p)), (X + r1 * cos(q), Y, S + r1 * sin(q)), (X + r0 * cos(q), Y, S + r0 * sin(q))]; m.face(c if s < 0 else c[::-1], trim, k=.2)
        m.box(0, 0, H - .001, w * 1.04, d * 1.42, h * .05, trim, k=.25); m.box(0, 0, H + h * .048, w * 1.09, d * 1.62, h * .022, trim, k=.25); m.box(0, 0, H + h * .069, w * .99, d * .98, h * .12, mat, k=.28); m.box(0, 0, H + h * .188, w * 1.04, d * 1.15, h * .03, trim, k=.25)
        roof(m, 0, 0, H + h * .228, w * .46, d * 1.02, h * .10, trim, trim, over=.008)

def scene(m, x, y, z, w, h, d=.05, mat='limebig', trim='dressed', n=8, turn=0, wallh=None, r=None, deck='cedarpale', deep=None, two=False, gaps=(), back=True):
    """the stage of a theatre: a wooden floor with niches under its edge, a wall with three doors, and pale columns in front of it on the side of the seats (+y), standing clear above it"""
    wallh = wallh or h * .55; r = r or h * .05; deep = deep or w * .16; f = .036
    with m.at(x, y, z, turn):
        m.box(0, deep * .5, 0, w, deep, f, trim, deck, k=.2); [m.box(-w / 2 + w * (i + .5) / 9, deep + .001, 0, w * .05, .008, f * .8, mat, k=.1) for i in range(9)]
        with m.at(0, -d, 0): m.slab(rect(-w / 2, 0, w / 2, wallh), [rect(q * w * .29 - w * .030, 0, q * w * .29 + w * .030, wallh * .62) for q in (-1, 1)] + [rarch(w * .10, wallh * .5, 7)], d, mat, k=.25)
        m.box(0, -d / 2, wallh - .002, w * 1.012, d * 1.25, .012, trim, k=.2); [m.box(q * w * .29, -d - .004, wallh * .62, w * .085, .014, .010, trim, k=.2) for q in (-1, 1)]
        X = [-w / 2 * .94 + w * .94 * i / (n - 1) for i in range(n)]
        for i, v in enumerate(X): i in gaps or col(m, v, deep * .24, f, h - f, r, trim)
        for i in range(n - 1): i in gaps or i + 1 in gaps or i == n // 2 - 1 and n % 2 == 0 or beam(m, (X[i], deep * .24), (X[i + 1], deep * .24), h, r, trim)

def bosstower(m, x, y, z, w, h, d=None, turn=0, mat='lime', trim='dressed', slits=True, teeth='block', door=False, foot=.26, flare=1.14, top='paving', arches=False, mh=.034):
    """a square fortress tower of bossed blocks: sloping foot, string courses, slits with pale frames, a stepped-out head and battlements with pale caps"""
    d = d or w; K = .42 if mat == 'lime' else .36 if mat == 'limerough' else .26
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * flare, d * flare, h * foot, mat, k=K, taper=1 / flare); m.box(0, 0, h * foot - .002, w, d, h * (1 - foot) - .012, mat, k=K); m.box(0, 0, h * foot - .004, w * 1.02, d * 1.02, .009, trim, k=.2); m.box(0, 0, h - .030, w * 1.05, d * 1.05, .012, trim, k=.2); m.box(0, 0, h - .020, w * 1.09, d * 1.09, .020, mat, top, k=K)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w); n = max(2, round(a * 1.09 / .052))
            with m.at(0, 0, 0, i * pi / 2):
                for j in range(n): X = a * 1.09 * ((j + .5) / n - .5); c = a * 1.09 / n * .62; m.box(X, -b * .545 + .009, h - .001, c, .018, mh, mat, trim, k=.2)
                if slits and i != 2:
                    for q in ((-1, 1) if a > .13 else (0,)):
                        for f in (.44, .70): m.box(q * a * .24, -b / 2, h * f, .021, .006, .044, trim, k=.1); m.box(q * a * .24, -b / 2 - .002, h * f + .006, .009, .006, .032, DARK, k=.1)
                if arches and i == 0: m.box(0, -b / 2 - .012, h * .58, a * .34, .030, .046, mat, trim, k=.2); [m.box(s * a * .12, -b / 2 - .010, h * .58 - .012, .014, .024, .014, trim, k=.1) for s in (-1, 0, 1)]
        if door: doorway(m, 0, -d / 2 * (1 + (flare - 1) * .6), 0, .040, .066, depth=.02, leaf='cedar')

def tree(m, x, y, z, h, mat='olive', seed=0, n=5, trunk='cedarpale', spread=.24, low=.42):
    """a light round-headed tree for groves"""
    m.tube([(x, y, z - .005), (x + h * .03 * cos(seed), y, z + h * .5)], h * .055, trunk, 5, r1=h * .03)
    for i in range(n): a = i * 2.4 + seed; q = h * spread * (0 if i == n - 1 else 1); m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (low + (.24 if i == n - 1 else .10 * rnd(i, seed))), h * (.22 + .05 * rnd(i, seed)), mat, seed + i, seg=7, sq=.84)
def poplar(m, x, y, z, h, seed=0, mat='spring'):
    """a tall thin poplar of the valley springs"""
    m.tube([(x, y, z - .005), (x, y, z + h * .24)], h * .020, 'cedarpale', 5); m.lathe(x, y, z, [(h * .035, h * .12), (h * .095, h * .26), (h * .115, h * .46), (h * .085, h * .70), (h * .045, h * .89), (0, h)], 9, mat, k=h * .4, plan=lambda a: 1 + .17 * sin(a * 3 + seed) + .10 * sin(a * 5 + seed * 2))
def flowers(m, x, y, z, n=6, r=.05, seed=0, cols=('#a8322a', '#c0392b', '#e6d9b4')):
    for i in range(n): a = i * 2.4 + seed; q = r * (i / n) ** .5; s = .004 + .002 * rnd(i, seed); m.lathe(x + cos(a) * q, y + sin(a) * q * .8, z - .002, [(s * .6, 0), (s, s * .8), (0, s * 1.7)], 5, cols[(i + seed) % len(cols)], k=.1)

# ---------- 1 Gerasa ----------
def gerasa():
    """Jerash: the oval forum inside its ring of Ionic columns, the colonnaded street running back from it, the temple of Zeus on its podium, the south theatre, and the triple arch of Hadrian"""
    m = Model('gerasa'); G = 'limebig'
    def hf(x, y): return .012 + .05 * ss((-x - .50) / .16) * ss((y + .62) / .3) + .045 * ss((y - .42) / .2) * ss((.02 - x) / .12) + .006 * fbm(x * 4, y * 4)
    gz = land(m, .97, .91, hf, 'spring', 54, 12, 3, .10, lip=.12, k=.34, x=.04, y=-.03, skip=lambda x, y: (((x - .03) * .987 + (y + .26) * .159) / .47) ** 2 + (((y + .26) * .987 - (x - .03) * .159) / .335) ** 2 < 1)
    cx, cy, tl, rx, ry = .03, -.26, .16, .50, .365; fz = .024
    def ov(a, o=0):
        e = 1 + .05 * cos(a - 1.1); X, Y = (rx * e + o) * cos(a), (ry * e + o) * sin(a); return cx + X * cos(tl) - Y * sin(tl), cy + X * sin(tl) + Y * cos(tl)
    # the floor: rings of long slabs that follow the curve
    n = 64; rings = [(.055, 'dressed'), (-.030, 'limesmall'), (-.085, 'paving'), (-.10, 'limesmall'), (-.17, 'limesmall'), (-.24, 'limesmall')]; A = [2 * pi * i / n for i in range(n)]
    for i in range(n):
        p, q = A[i], A[i] + 2 * pi / n; hi = fz + .012; f = lambda o, z: (*ov(p, o), z); g = lambda o, z: (*ov(q, o), z); u0, u1 = i * 44 / n, (i + 1) * 44 / n
        m.face([f(.068, 0), g(.068, 0), g(.055, hi), f(.055, hi)], 'dressed', k=.3); m.face([f(.055, hi), g(.055, hi), g(-.034, hi), f(-.034, hi)], 'limesmall', uv=[(u0 / 4, 0), (u1 / 4, 0), (u1 / 4, .25), (u0 / 4, .25)]); m.face([f(-.034, hi), g(-.034, hi), g(-.034, fz), f(-.034, fz)], 'dressed', k=.3)
        for j, (a, b, mt) in enumerate(((-.034, -.090, 'limebig'), (-.097, -.153, 'limebig'), (-.160, -.216, 'limebig'), (-.223, -.268, 'limebig'))):
            s = j * .5; m.face([f(a, fz), g(a, fz), g(b, fz), f(b, fz)], mt, uv=[(u0 / (8 + j) + s, a * 3.0), (u1 / (8 + j) + s, a * 3.0), (u1 / (8 + j) + s, b * 3.0), (u0 / (8 + j) + s, b * 3.0)]); m.face([f(b, fz), g(b, fz), g(b - .007, fz), f(b - .007, fz)], '#9c8257', k=.3)
    flat(m, [ov(a, -.275) for a in A], fz, 'paving', k=.2)
    # the ring of columns, evenly spaced, with the two ways in left open
    F = [i * 2 * pi / 2000 for i in range(2000)]; L = [0]
    for i in range(2000): a, b = ov(F[i], .012), ov(F[(i + 1) % 2000], .012); L.append(L[-1] + math.hypot(a[0] - b[0], a[1] - b[1]))
    N = 42; C = []
    for i in range(N): s = L[-1] * i / N; j = min(range(2000), key=lambda q: abs(L[q] - s)); C.append((F[j], ov(F[j], .012)))
    gap = lambda a: 1.02 < a < 1.56 or 3.46 < a < 3.86; h, r = .125, .0098; zc = fz + .011
    for i, (a, p) in enumerate(C):
        if gap(a): continue
        b, q = C[(i + 1) % N]; w = ov(a + .01, .012); t = math.atan2(w[1] - p[1], w[0] - p[0]); col(m, *p, zc, h, r, 'roofclay', 'scroll', t)
        if not gap(b): beam(m, p, q, zc + h, r, 'roofclay', 'dressed')
    m.box(cx, cy, fz - .001, .088, .088, .012, 'dressed', k=.2, turn=tl); m.box(cx, cy, fz + .010, .056, .056, .040, G, 'dressed', k=.2, turn=tl); col(m, cx, cy, fz + .049, .135, .0105, 'roofclay', 'scroll', tl)
    # the street: slabs laid slantwise, a raised walk and columns on both sides, shops behind
    S0, S1 = (.175, .06), (.40, .90); d = Vector((S1[0] - S0[0], S1[1] - S0[1])); LL = d.length; d /= LL; t = math.atan2(d.y, d.x)
    with m.at(*S0, 0, t):
        m.face([(-.02, -.062, .026), (LL, -.062, .026), (LL, .062, .026), (-.02, .062, .026)], 'limebig', uv=[(0, 0), (1.6, 1.6), (1.35, 1.85), (-.25, .25)])
        for s in (-1, 1):
            m.box(LL / 2 + .03, s * .088, 0, LL - .06, .052, .040, 'dressed', 'limesmall', k=.2); hs = [.15] * 3 + [.19] * 3 + [.15] * 3; n = 9; X = [.10 + (LL - .16) * i / (n - 1) for i in range(n)]
            for i in range(n): col(m, X[i], s * .082, .039, hs[i], .0100, 'roofclay', 'leaf')
            for i in range(n - 1): hs[i] == hs[i + 1] and beam(m, (X[i], s * .082), (X[i + 1], s * .082), .039 + hs[i], .0100, 'roofclay', 'dressed')
            for i in range(4):  # shops with sloping roofs under the height of the beam
                x = .17 + i * .205 + (.02 if s > 0 else 0)
                if s > 0 and i == 2: continue
                H = .088 + .012 * (i % 2); m.box(x, s * .158, 0, .186, .085, H, 'limesmall', k=.25); roofz = H
                m.box(x, s * .158, H - .001, .192, .091, .010, 'dressed', 'roofclay', k=.25); m.box(x + .03, s * .165, H + .008, .07, .05, .034, 'limesmall', 'roofclay', k=.25)
    # Zeus on his podium, looking across to the forum
    zx, zy = -.69, -.27; z0 = gz(zx, zy) - .012; hall(m, zx, zy, z0, .235, .34, .205, 6, 7, .0125, 'roofclay', .42, .085, 'redtile', steps=6)
    # the theatre
    tx, ty = -.58, .31; tz = over(gz, tx, ty, .1); cavea(m, tx, ty, tz, .285, 9, .165, .33, .30, 'limesmall', 'dressed', 'dressed', G, aisles=5, walk=5, skirt=.06, seg=28)
    with m.at(tx, ty, tz, .30): scene(m, 0, -.135, 0, .44, .125, .035, G, 'dressed', 6, r=.0068, deep=.07, wallh=.075)
    # the arch
    arch3(m, .68, -.57, -.004, .30, .27, .075, G, 'dressed', -.18)
    ribbon(m, [(.65, -.74), (.68, -.57), (.66, -.45), (.52, -.36)], .085, gz, 'limebig', .008, .25)
    # the tall columns of Artemis on the terrace at the back
    ax, ay = -.10, .60; z1 = .075; m.box(ax, ay, 0, .34, .36, z1, G, 'paving', k=.3); m.box(ax, ay, 0, .36, .38, z1 * .4, 'dressed', k=.3)
    for i in range(5): m.box(ax, ay - .19 - .022 * (i + .5), 0, .22, .022, z1 * (5 - i) / 6, 'dressed', k=.2)
    hall(m, ax, ay + .01, z1 - .002, .20, .24, .215, 6, 6, .0120, 'roofclay', 0, .045, 'redtile', steps=3, side=False, far=False)
    for p in ((-.83, .12, .15), (-.27, .36, .14), (.68, .18, .17), (.82, .03, .14), (.64, .46, .15), (-.52, -.66, .13), (-.38, .78, .15)): tree(m, *p[:2], gz(*p[:2]), p[2], ['olive', 'oak'][int(p[2] * 100) % 2], p[0] * 9, 4, spread=.19)
    for p in ((.60, .24), (-.20, .33), (-.90, -.02)): m.cypress(*p, gz(*p), .20, p[0] * 7)
    for i, p in enumerate(((.16, -.36), (.20, -.34), (-.17, -.22), (.26, -.18))): person(m, *p, fz, i, .070, i * 1.3, (None, 'staff', 'basket')[i % 3])
    return m, 1536

# ---------- 2 Bostra ----------
def bostra():
    """Bostra: the great black theatre with its stage of pale columns, wrapped by the basalt fortress; in front a paved street with a basalt arch and the four tall columns of the nymphaeum"""
    m = Model('bostra'); B, T, P = 'basalt', 'basaltpale', 'dressed'
    gz = land(m, .95, .84, lambda x, y: .014 + .004 * fbm(x * 4, y * 4), 'scrub', 54, 10, 7, .09, lip=.1, k=.34, y=.06, skip=lambda x, y: y > .02 and math.hypot(x, y - .13) < .55)
    Y = .13; r = .47; top = cavea(m, 0, Y, .010, r, 12, .285, .30, 0, B, T, P, B, seg=36, aisles=7, walk=6, doors=1, foot=.035, width=.11, lip=.03, batter=0, stair=P, floor='paving')
    for i in range(15): a = pi * (i + .5) / 15; col(m, cos(a) * (r + .022), Y + sin(a) * (r + .022), top + .008, .062, .0066, P, 'scroll', a + pi / 2, 7)
    for i in range(14): a, b = pi * (i + .5) / 15, pi * (i + 1.5) / 15; q = r + .022; beam(m, (cos(a) * q, Y + sin(a) * q), (cos(b) * q, Y + sin(b) * q), top + .070, .0066, P)
    # the fortress round it
    R = .685; A = [-.06, .58, 1.18, pi - 1.18, pi - .58, pi + .06]; H = [.47, .50, .55, .585, .52, .48]; W = [.17, .155, .17, .18, .155, .17]; V = [(cos(a) * R, Y + sin(a) * R * .98) for a in A]
    for i in range(5):
        (x0, y0), (x1, y1) = V[i], V[i + 1]; t = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0); h = top + .035
        with m.at((x0 + x1) / 2, (y0 + y1) / 2, 0, t):
            m.box(0, -.0, 0, L, .075, h, B, T, k=.28); m.box(0, -.008, h * .62, L, .064, .010, T, k=.2); n = round(L / .06)
            for j in range(n): m.box(-L / 2 + L * (j + .5) / n, -.029, h - .002, L / n * .60, .018, .034, B, P, k=.2)
    for i, (x, y) in enumerate(V): bosstower(m, x, y, 0, W[i], H[i], turn=A[i] - pi / 2 if 0 < i < 5 else 0, mat=B, trim=P if i % 2 == 0 else T, top=T, foot=.24, arches=i in (0, 5))
    # the stage
    SY = Y - .115; scene(m, 0, SY, .010, .92, .215, .05, B, P, 14, r=.0098, deep=.10, wallh=.125, deck='cedarpale')
    for s in (-1, 1):  # the side halls of the stage join it to the fortress
        m.box(s * .545, Y - .09, 0, .17, .20, .185, B, T, k=.28); [m.box(s * .545 + q * .055, Y - .185, .183, .034, .018, .030, B, P, k=.2) for q in (-1, 0, 1)]; doorway(m, s * .545, Y - .19, 0, .05, .085, leaf=DARK, frame=P); m.box(s * .545, Y - .195, .135, .15, .012, .010, P, k=.2)
        bosstower(m, s * .71, -.17, 0, .165, .315 if s < 0 else .33, turn=0, mat=B, trim=P, top=T, foot=.26, door=False); m.box(s * .70, -.045, 0, .07, .16, .235, B, T, k=.28)
    # the street in front
    ribbon(m, [(-.80, -.46), (-.45, -.47), (0, -.48), (.45, -.47), (.80, -.45)], .18, gz, 'limebig', .008, .30, n=3)
    ribbon(m, [(0, -.42), (0, -.26), (0, -.05)], .20, gz, 'limebig', .006, .30, n=2)
    # the basalt arch across the street's side, and the nymphaeum
    with m.at(-.44, -.55, .0, .10):
        for s in (-1, 1): m.box(s * .088, 0, 0, .062, .085, .20, B, k=.26); m.box(s * .088, 0, .13, .072, .095, .012, P, k=.2); m.box(s * .088, 0, 0, .074, .098, .028, T, k=.2); m.box(s * .088, -.046, .045, .030, .008, .058, DARK, k=.1); m.box(s * .088, -.046, .104, .046, .016, .010, P, k=.2)
        with m.at(0, -.0425, 0): m.slab([(-.119, .20), (.119, .20), (.119, .255), (-.119, .255)], [], .085, B, k=.26) if 0 else None
        n = 10; rr = .057
        for i in range(n):
            p, q = pi * i / n, pi * (i + 1) / n; z0 = .142
            for yy, sg in ((-.0425, 1), (.0425, -1)):
                a = [(rr * cos(p), yy, z0 + rr * sin(p)), ((rr + .012) * cos(p), yy, z0 + (rr + .012) * sin(p)), ((rr + .012) * cos(q), yy, z0 + (rr + .012) * sin(q)), (rr * cos(q), yy, z0 + rr * sin(q))]; m.face(a if sg > 0 else a[::-1], P, k=.2)
                a = [((rr + .012) * cos(p), yy, z0 + (rr + .012) * sin(p)), ((rr + .012) * cos(p) * 1.0 if 0 < i else .119, yy, .228), ((rr + .012) * cos(q) if i < n - 1 else -.119, yy, .228), ((rr + .012) * cos(q), yy, z0 + (rr + .012) * sin(q))]; m.face(a if sg > 0 else a[::-1], B, k=.26)
            m.face([(rr * cos(p), -.0425, z0 + rr * sin(p)), (rr * cos(q), -.0425, z0 + rr * sin(q)), (rr * cos(q), .0425, z0 + rr * sin(q)), (rr * cos(p), .0425, z0 + rr * sin(p))], T, k=.2)
        m.box(0, 0, .226, .262, .105, .014, P, k=.2); m.box(0, 0, .239, .236, .082, .040, B, k=.26); m.box(0, 0, .278, .252, .098, .012, P, k=.2)
    with m.at(.46, -.50, .0, -.14):
        m.box(0, .03, 0, .32, .12, .045, T, P, k=.25); m.box(0, .078, .04, .30, .028, .10, B, P, k=.25)
        for i in range(4): col(m, -.123 + .082 * i, .030, .044, .25, .0135, P, 'leaf', seg=10)
        for i in (0, 2): beam(m, (-.123 + .082 * i, .030), (-.041 + .082 * i, .030), .294, .0135, P)
        pool(m, [(-.15, -.13), (.15, -.13), (.15, -.045), (-.15, -.045)], .0, T, 'springwater', .020, .036)
        for q in (-.08, 0, .08): m.face([(q - .008, -.0305, .034), (q + .008, -.0305, .034), (q + .008, -.0305, .062), (q - .008, -.0305, .062)], 'foam', k=.1); m.box(q, -.030, .058, .026, .012, .016, P, k=.1)
    for i, p in enumerate(((-.16, -.50), (-.12, -.47), (.18, -.52), (.30, -.66), (-.68, -.47), (.02, .10))): person(m, *p, .022, i + 1, .074, i * 1.7, (None, 'basket', 'staff')[i % 3])
    camel(m, -.76, -.60, gz(-.76, -.60) - .001, .15, .95, 'madder'); camel(m, .77, -.66, gz(.77, -.66) - .001, 2.9, .95, 'indigo')
    for p in ((-.80, -.30, .15), (.86, -.27, .15), (-.24, -.64, .13), (.16, -.67, .12)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.19)
    return m, 1536

# ---------- more helpers ----------
def rampart(m, P, h, gz=None, t=.06, mat='lime', trim='dressed', close=False, sink=.05, both=False, line=.66, step=.058, top='paving', teeth=True, k=.26):
    """walls from point to point with a walk, a string course and pale-capped battlements on the right-hand side as you go. Points may carry their own ground height"""
    N = len(P) if close else len(P) - 1
    for i in range(N):
        a, b = P[i], P[(i + 1) % len(P)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); za = a[2] if len(a) > 2 else gz(*a) if gz else 0; zb = b[2] if len(b) > 2 else gz(*b) if gz else 0; z = max(za, zb); lo = min(za, zb) - sink
        with m.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 0, math.atan2(b[1] - a[1], b[0] - a[0])):
            m.box(0, 0, lo, L + t * .36, t, z + h - lo, mat, top, k=k); m.box(0, 0, z + h * line, L, t * 1.10, .009, trim, k=.2)
            if teeth:
                n = max(1, round(L / step))
                for s in ((-1, 1) if both else (-1,)):
                    for j in range(n): m.box(-L / 2 + L * (j + .5) / n, s * (t / 2 - .008), z + h - .001, L / n * .60, .016, .030, mat, trim, k=.2)

def scarp(m, P, gz, out=.06, back=.05, mat='chalk', beds=4, seed=0, k=.34, n=5, lift=.012, top=None, rough=.5, chunk=0):
    """a low cliff of level beds along a line, hiding a step in the ground. The low side is on the right as you go"""
    Q = []
    for i in range(len(P) - 1):
        a, b = P[i], P[i + 1]; c = P[i - 1] if i else a; d = P[i + 2] if i + 2 < len(P) else b
        for s in range(n): t = s / n; Q.append(tuple(.5 * (2 * a[e] + (b[e] - c[e]) * t + (2 * c[e] - 5 * a[e] + 4 * b[e] - d[e]) * t * t + (3 * a[e] - c[e] - 3 * b[e] + d[e]) * t ** 3) for e in (0, 1)))
    Q.append(tuple(P[-1])); N = len(Q); G = []; L = [0]; T = [0]
    for j in range(beds): T += [(j + .62) / beds, (j + .78) / beds]
    T.append(1); O = [1.0]
    for j in range(beds): w = 1 - (j + .3) / beds; O += [w * .9 + .12, w * .9 - .10]
    O.append(-.05)
    for i, p in enumerate(Q):
        a, b = Q[max(0, i - 1)], Q[min(N - 1, i + 1)]; u = Vector((b[0] - a[0], b[1] - a[1])).normalized(); nn = (u.y, -u.x); L.append(L[-1] + (math.hypot(Q[i + 1][0] - p[0], Q[i + 1][1] - p[1]) if i + 1 < N else 0)); e = min(1, 4 * min(i, N - 1 - i) / (N - 1) + .12)
        z0 = gz(p[0] + nn[0] * out, p[1] + nn[1] * out) - .012; z1 = max(z0 + .01, gz(p[0] - nn[0] * back, p[1] - nn[1] * back) + lift * e); r_ = []
        for t, o in zip(T, O): w = out * (o + rough * fbm(p[0] * 9 + seed, p[1] * 9, t * 3, seed)) * (.35 + .65 * e); w += out * chunk * (.65 * rnd(i // 2, seed) + .35 * rnd(i // 2, seed + 3 + int(t * beds * .99)) - .42) * (1 if t < 1 else .7); r_.append((p[0] + nn[0] * w, p[1] + nn[1] * w, z0 + (z1 - z0) * t))
        r_.append((p[0] - nn[0] * back * (1.2 + .6 * rnd(i, seed)), p[1] - nn[1] * back * (1.2 + .6 * rnd(i, seed)), z1 - lift * e - .006)); G.append(r_)
    for i in range(N - 1):
        for j in range(len(G[0]) - 1):
            c = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; m.face(c, top or mat if j == len(G[0]) - 2 else mat, uv=[(L[i + q] / k, (p[2] + (.02 * j if j > len(T) - 2 else 0)) / k * 1.6) for q, p in zip((0, 1, 1, 0), c)])

def rocks(m, pts, mat='chalk', gz=None):
    for i, p in enumerate(pts): boulder(m, p[0], p[1], gz(p[0], p[1]) if gz else 0, p[2], mat, i * 1.3 + p[0] * 5)

def dwelling(m, x, y, z, w, d, h, turn=0, mat='basalt', trim='basaltpale', floors=2, roof_='roofclay', stair=1, seed=0, upper=True, foot=None):
    """a tall stone house: corner stones, paired windows under pale lintels, long roofing slabs stepping out as a cornice, and a stair of single stones sticking out of the wall. stair: 1 right side, -1 left side, 2 up the front, 0 none"""
    with m.at(x, y, z, turn):
        m.box(0, 0, -.02, w * 1.04, d * 1.04, .035, foot or mat, trim, k=.2); m.box(0, 0, .012, w, d, h - .012, mat, k=.24)
        for f in range(1, floors): m.box(0, 0, h * f / floors, w * 1.025, d * 1.025, .008, trim, k=.2)
        m.box(0, 0, h - .016, w * 1.05, d * 1.05, .008, trim, k=.2); m.box(0, 0, h - .009, w * 1.11, d * 1.11, .012, mat, k=.2)
        n = max(3, int(d * 1.1 / .042)); [m.box(0, -d * .555 + d * 1.11 * (j + .5) / n, h + .002, w * 1.09, d * 1.11 / n * .94, .007 + .003 * (j % 2), trim, k=.3) for j in range(n)]  # the long roofing slabs
        doorway(m, -w * .22, -d / 2 + .001, 0, .038, .062, depth=.014, leaf='cedar', round=False, frame=trim)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            if i == 2: continue
            with m.at(0, 0, 0, i * pi / 2):
                for f in range(floors):
                    X = ([] if stair == 2 else [a * .22]) if f == 0 and i == 0 else [a * .22] if i == 0 and stair == 2 and f < max(2, floors - 1) else [-a * .22, a * .22]
                    for q in X:
                        zz = h * (f + .42) / floors; m.box(q, -b / 2, zz, .042, .006, .036, trim, k=.1); [m.box(q + e * .010, -b / 2 - .002, zz + .005, .012, .006, .026, DARK, k=.1) for e in (-1, 1)]; m.box(q, -b / 2 - .002, zz + .036, .052, .014, .007, trim, k=.1)
        if stair:
            H = h if stair != 2 else h / floors; n = max(4, int(H / .027)); L = min((w if stair == 2 else d) * .9, n * .030)
            for j in range(n):
                t = (j + .5) / n; zz = H * (j + 1) / n - .010
                if stair == 2: m.box(w * .10 - (t - .5) * L, -d / 2 - .022, zz, L / n * 1.15, .050, .013, trim, k=.1)
                else: m.box(stair * (w / 2 + .020), -d / 2 * .9 + t * L, zz, .050, L / n * 1.15, .013, trim, k=.1)
        if stair == 2: m.box(-w * .33, -d / 2 - .022, H - .010, w * .22, .050, .013, trim, k=.1); doorway(m, -w * .30, -d / 2 + .001, H + .002, .034, min(.056, h / floors * .6), depth=.010, leaf='cedar', round=False, frame=trim)
        if upper: q = 1 if seed % 2 else -1; m.box(q * w * .20, d * .16, h + .006, w * .52, d * .56, .062, mat, k=.24); m.box(q * w * .20, d * .16, h + .066, w * .59, d * .64, .010, trim, k=.3); m.box(q * w * .20, d * .16 - d * .28 - .002, h + .010, .024, .006, .042, 'cedar', k=.1)

# ---------- 3 Gadara ----------
def gadara():
    """Umm Qais: a black basalt theatre let into the edge of a green hill, white limestone columns round a black-paved court beside it, old olives, and a spring coming out at the foot of the rock"""
    m = Model('gadara'); tx, ty, r, tb = -.27, .04, .34, .115
    def hf(x, y):
        e = y + .30 + .07 * sin(x * 4 + 1) + .03 * sin(x * 11); h = .014 + .10 * ss(e / .07 + .5) + .17 * ss((y - .02 + .05 * sin(x * 5)) / .34) * ss((.80 - abs(x)) / .2) * (1 - .45 * ss((x - .10) / .2)) + .006 * fbm(x * 5, y * 5)
        d = math.hypot(x - tx, y - ty); q = ss((d - r * .96) / .05)
        if y < ty + .03 and abs(x - tx) < r * 1.1: q = max(0, q) ; h2 = min(h, tb - .006)
        else: h2 = tb - .006
        h = mixx(min(h, h2), h, q)
        c = ss((max(abs(x - .43), abs(y - .05)) - .215) / .035); return mixx(.155, h, c) if y > -.22 else h
    gz = land(m, .82, .74, hf, 'spring', 54, 17, 11, .10, lip=.10, k=.34, skip=lambda x, y: y > ty - .1 and math.hypot(x - tx, y - ty) < r * .95 or max(abs(x - .43), abs(y - .05)) < .22)
    B, T, W = 'basalt', 'basaltpale', 'marble'; edge = lambda x: -.30 - .07 * sin(x * 4 + 1) - .03 * sin(x * 11); scarp(m, [(x, edge(x)) for x in (-.66, -.55, -.4, -.25, -.12, 0, .1, .2, .32, .45, .55, .63)], gz, .055, .05, 'chalk', 3, 2, n=3)
    cavea(m, tx, ty, tb - .004, r, 10, .195, .32, .0, B, T, 'dressed', B, seg=30, aisles=5, walk=5, doors=1, foot=.03, width=.055, skirt=.06, batter=.006, stair='dressed', apron=.21)
    with m.at(tx, ty, tb - .004): scene(m, 0, -.135, 0, .52, .13, .035, B, 'dressed', 8, r=.0072, deep=.06, wallh=.070, gaps=(6,))
    # the white court
    cx, cy, cz = .43, .05, .158; m.box(cx, cy, cz - .09, .47, .47, .097, 'limebig', B, k=.3); m.box(cx, cy, cz + .004, .33, .33, .006, T, k=.3); z = cz + .006
    X = .20; h, rr = .215, .0125
    row(m, (cx - X, cy + X), (cx + X, cy + X), 6, h, rr, z, W); row(m, (cx - X, cy - X), (cx - X, cy + X - .08), 5, h, rr, z, W, lone=(0, 1), skip=()); row(m, (cx + X, cy - X), (cx + X, cy + X - .08), 5, h, rr, z, W, skip=(1,), lone=(0,))
    for p, q in (((cx - X, cy + X - .08), (cx - X, cy + X)), ((cx + X, cy + X - .08), (cx + X, cy + X))): beam(m, p, q, z + h, rr, W)
    for i in range(4): m.box(cx, cy - .235 - .022 * (i + .5), .05, .24, .022, cz - .044 - .012 * (i + 1), W, k=.2)
    m.lathe(cx, cy, z + .004, [(.066, 0), (.066, .012), (.052, .014), (.052, .05), (.060, .054), (.060, .062), (.046, .062), (.046, .050), (0, .050)], 8, W, k=.2, mats=[W] * 7 + ['springwater'])
    with m.at(cx - .02, cy - .21, z, .3): m.tube([(0, 0, .014), (.11, .02, .014)], .0125, W, 8)
    # black houses behind on the crest
    for p in ((.14, .50, .17, .14, .16, -.1, 1), (-.18, .58, .18, .15, .14, .12, 0), (.40, .52, .16, .14, .13, -.2, 0)): dwelling(m, p[0], p[1], gz(p[0], p[1] - .05) - .004, *p[2:5], p[5], B, T, 2, stair=p[6], seed=int(p[0] * 50), upper=p[0] < .3)
    # the spring
    sx = .10; sy = edge(sx) - .048; rocks(m, ((sx - .075, sy + .004, .042), (sx + .075, sy + .004, .046), (sx + .15, sy - .03, .030), (sx - .15, sy - .03, .028)), 'chalk', gz)
    pool(m, [(sx + .10 * cos(a), sy - .085 + .060 * sin(a)) for a in [i * 2 * pi / 10 for i in range(10)]], gz(sx, sy - .1) - .006, 'limebig', 'springwater', .026, .034)
    m.mesh(lambda u, v: (sx + .022 - .044 * u, sy + .050 - .075 * sin(v * pi / 2), .118 - .085 * v ** 1.8), 3, 6, 'foam', k=.1)
    ribbon(m, [(sx + .09, sy - .12), (sx + .20, sy - .17), (sx + .25, sy - .145), (sx + .31, sy - .150)], lambda t: .046 * (1 - .75 * t ** 3), gz, 'springwater', .005, .2)
    for i, a in enumerate((.3, 2.9, 3.6, 5.9, 5.2)): tuft(m, sx + .125 * cos(a), sy - .10 + .085 * sin(a), gz(sx, sy - .1), .024, i, 'leaf')
    for p in ((-.66, .18, .17), (-.60, -.20, .19), (-.50, -.42, .17), (-.10, -.60, .14), (.74, .28, .15), (.60, -.42, .17), (-.05, .46, .15), (-.52, .46, .17), (.70, -.14, .15)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.21)
    for i, p in enumerate(((.28, -.50, 'b'), (.36, -.13, 0), (.50, -.08, 0), (-.27, .0, 0))): person(m, p[0], p[1], max(gz(p[0], p[1]), z if 0 < i < 3 else 0) + .002, i, .072, i * 2, ('basket', None, 'staff', None)[i])
    for i, p in enumerate(((-.30, -.46), (-.22, -.52))): goat(m, *p, gz(*p), i * 1.3 + .4, .8)
    return m, 1024

# ---------- 4 Ajlun ----------
def ajlun():
    """Ajlun: the castle on its round green hill: square bossed towers crowded together at different heights, the dry ditch cut in the rock all round, a bridge over it, and evergreen oaks down the slopes"""
    m = Model('ajlun'); c0 = (0, .06); E = lambda x, y: (abs((x - c0[0]) / .318) ** 3.2 + abs((y - c0[1]) / .285) ** 3.2) ** (1 / 3.2)
    def hf(x, y):
        d = math.hypot(x / 1.0, (y - .03) / .93); h = .016 + (.30 - .075 * ss(-y / .25)) * ss((.735 - d) / .36) + .010 * fbm(x * 5, y * 5); e = E(x, y)
        q = ss((e - 1.455) / .05); return mixx(.085, h, q) if e > .98 else .155
    gz = land(m, .76, .72, hf, lambda x, y, z, s: 'mudwash' if E(x, y) < 1.46 else 'spring', 64, 27, 5, .05, lip=.12, k=.34)
    # the rim of the ditch: cut rock
    n = 44; W = lambda a, e, z: (c0[0] + .318 * e * (1 if cos(a) > 0 else -1) * abs(cos(a)) ** (2 / 3.2), c0[1] + .285 * e * (1 if sin(a) > 0 else -1) * abs(sin(a)) ** (2 / 3.2), z); U = [0]
    for i in range(n): p, q = W(i * 2 * pi / n, 1.3, 0), W((i + 1) * 2 * pi / n, 1.3, 0); U.append(U[-1] + math.hypot(p[0] - q[0], p[1] - q[1]))
    for i in range(n):
        a, b = i * 2 * pi / n, (i + 1) * 2 * pi / n; za, zb = gz(*W(a, 1.58, 0)[:2]), gz(*W(b, 1.58, 0)[:2]); pr = lambda t, zt: [W(t, 1.39, .080), W(t, 1.41, .085 + (zt - .085) * .46), W(t, 1.43, .085 + (zt - .085) * .52), W(t, 1.45, zt + .014), W(t, 1.57, zt + .010), W(t, 1.64, gz(*W(t, 1.64, 0)[:2]) - .012)]; A, B_ = pr(a, za), pr(b, zb)
        R_ = lambda t: [W(t, 1.20, .080), W(t, 1.155, .118), W(t, 1.175, .124), W(t, 1.10, .164), W(t, .9, .166)]; C, D = R_(a), R_(b)
        for j in range(4): m.face([C[j], D[j], D[j + 1], C[j + 1]], 'gorge', uv=[(U[i] * 2.4, j * .2), (U[i + 1] * 2.4, j * .2), (U[i + 1] * 2.4, j * .2 + .2), (U[i] * 2.4, j * .2 + .2)])
        for j in range(5): m.face([B_[j], A[j], A[j + 1], B_[j + 1]], 'gorge', uv=[(U[i + 1] * 3, j * .17), (U[i] * 3, j * .17), (U[i] * 3, j * .17 + .17), (U[i + 1] * 3, j * .17 + .17)])
    L, T, z = 'lime', 'dressed', .15
    # curtain walls and inner building
    m.box(.0, .07, z, .46, .41, .215, L, 'paving', k=.42); m.box(-.02, .10, z + .21, .30, .26, .085, L, 'roofclay', k=.42); m.box(-.02, .10, z + .292, .315, .275, .012, T, 'paving', k=.26)
    for s, a, b, ln in ((0, (-.23, -.145), (.23, -.145), 0), (1, (.235, -.14), (.235, .28), 0), (2, (.23, .28), (-.23, .28), 0), (3, (-.235, .28), (-.235, -.14), 0)): rampart(m, [(*a, z + .01), (*b, z + .01)], .245, None, .05, L, T, k=.42)
    for x, y, w, d, h, a in ((-.235, .262, .190, .18, .585, 0), (.225, .275, .165, .165, .50, 0), (-.245, -.125, .165, .165, .415, 1), (.250, -.10, .175, .19, .475, 1), (-.015, .115, .165, .165, .525, 1), (.07, -.172, .125, .12, .345, 0)): bosstower(m, x, y, z, w, h, d, 0, L, T, arches=bool(a), foot=.22, flare=1.13)
    doorway(m, .07, -.172 - .0705, z + .085, .052, .080, leaf=DARK, depth=.022, frame=T)
    for x in (-.09, -.15): m.box(x, -.1725, z + .12, .016, .006, .05, DARK, k=.1)
    # the bridge: a stone pier and arches over the ditch, a timber leaf by the gate
    bx = .07; y1 = -.24; y0 = E; yb = c0[1] - .285 * 1.56; zt = gz(bx, yb - .02) + .006; zg = z + .086
    for k_, (ya, yc, za, zc) in enumerate(((y1 + .004, y1 - .050, zg, zg + .002), (y1 - .050, yb - .05, zg + .002, zt + .004))):
        m.face([(bx - .042, yc, zc), (bx + .042, yc, zc), (bx + .042, ya, za), (bx - .042, ya, za)], 'cedarpale' if k_ == 0 else 'paving', k=.16)
        for s in (-1, 1): f = [(bx + s * .042, yc, zc - .03), (bx + s * .042, ya, za - .03), (bx + s * .042, ya, za), (bx + s * .042, yc, zc)]; m.face(f if s > 0 else f[::-1], 'cedar' if k_ == 0 else L, k=.2)
    for s in (-1, 1): m.face([(bx + s * .042 - .008, yb - .05, zt + .0), (bx + s * .042 + .008, yb - .05, zt), (bx + s * .042 + .008, yb - .05, zt + .03), (bx + s * .042 - .008, yb - .05, zt + .03)], T, k=.2); [m.box(bx + s * .042, y, mixx(zg, zt, (y1 - .06 - y) / (y1 - .01 - yb)), .012, .030, .026, L, T, k=.2) for y in [y1 - .075 - .034 * i for i in range(4)]]
    [m.box(bx, y1 - v, .08, .072, .026, zg - .095 - .25 * v, L, k=.2) for v in (.060, .125)]
    # the way up
    ribbon(m, [(bx, yb - .035), (.05, -.485), (-.06, -.535), (-.20, -.525), (-.28, -.575), (-.20, -.655), (-.06, -.69)], .056, gz, 'limefield', .007, .22, n=5)
    oaks = [(-.53, -.26, .17), (-.40, -.44, .15), (-.60, -.08, .15), (-.62, .12, .14), (.34, -.47, .17), (.48, -.36, .15), (.20, -.56, .14), (.58, -.18, .17), (.62, .04, .14), (.42, -.55, .12), (-.52, -.44, .12), (-.58, .32, .15), (.58, .27, .15), (.06, -.60, .11), (.35, .55, .14), (-.36, .54, .15), (-.66, -.20, .11), (.68, -.10, .11)]
    for i, p in enumerate(oaks): tree(m, *p[:2], gz(*p[:2]), p[2] * 1.05, 'oak' if i % 4 != 2 else 'olive', p[0] * 9 + i, 4 if p[1] < .2 else 3, 'cedar', .21, .36)
    for i, p in enumerate(((.07, -.28), (-.13, -.535), (-.26, -.62))): person(m, *p, gz(*p) + .006, i, .070, i * 2, ('spear', 'staff', 'basket')[i])
    donkey(m, -.19, -.53, gz(-.19, -.53) + .006, .2, .95, 'madder')
    for i in range(7): a = i * 2.4; x, y = cos(a) * .60, sin(a) * .58; tuft(m, x, y, gz(x, y), .026, i, 'oak')
    m.tube([(-.235, .262, z + .58), (-.235, .262, z + .685)], .0045, 'cedar', 5); m.mesh(lambda u, v: (-.235 + .075 * u, .264 - .012 * sin(u * 5), z + .68 - .045 * v - .01 * u), 5, 2, '#e0a030', k=.2); m.mesh(lambda u, v: (-.235 + .075 * (1 - u), .260 - .012 * sin((1 - u) * 5), z + .68 - .045 * v - .01 * (1 - u)), 5, 2, '#e0a030', k=.2)
    return m, 1024

# ---------- 5 Rabbath Ammon ----------
def ammon():
    """Rabbath Ammon, called Philadelphia: the citadel hill with the tall round columns of the temple of Hercules at its edge, the great theatre cut into the hill below, a colonnaded square in front, and an old Ammonite round tower of huge stones on a spur"""
    m = Model('ammon'); ty, r, tb = -.13, .385, .020; H = .315
    def hf(x, y):
        yb = -.10 - .10 * ss((abs(x) - .3) / .3) + .05 * sin(x * 7 + 1); h = .014 + .13 * ss((y - yb) / .14) * ss((.86 - abs(x)) / .16) + (H - .144) * ss((y - .13 - .04 * sin(x * 9)) / .16) * ss((.74 - abs(x)) / .14); h += .006 * fbm(x * 5, y * 5)
        d = math.hypot(x, y - ty); return mixx(.014, h, ss((d - r * .98) / .05)) if y > ty - .1 else min(h, .016)
    gz = land(m, .84, .80, hf, lambda x, y, z, s: 'spring', 52, 17, 9, .07, lip=.09, k=.34, y=.03, skip=lambda x, y: y > -.24 and math.hypot(x, y + .13) < .36)
    cavea(m, 0, ty, tb, r, 10, .250, .30, 0, 'limesmall', 'dressed', 'dressed', 'limebig', seg=27, aisles=5, walk=5, doors=1, foot=.032, width=.05, skirt=.04, batter=.01, apron=.20, stair='paving')
    scene(m, 0, ty - .140, tb - .004, .64, .155, .040, 'limebig', 'dressed', 8, r=.0085, deep=.07, wallh=.080)
    for s in (-1, 1): m.box(s * .355, ty - .10, 0, .075, .145, .150, 'limebig', 'dressed', k=.25); doorway(m, s * .355, ty - .1725, .01, .036, .062, leaf=DARK)
    # the scarps of the hill on both sides
    scarp(m, [(-.74, -.06), (-.66, -.14), (-.55, -.15), (-.46, -.12), (-.415, -.06)], gz, .05, .06, 'chalk', 3, 3, n=3); scarp(m, [(.415, -.06), (.47, -.13), (.58, -.16), (.68, -.13), (.76, -.05)], gz, .05, .06, 'chalk', 3, 6, n=3)
    # the citadel: its wall along the crest, towers, and the temple
    T, L = 'dressed', 'limesmall'
    cr = lambda x, y: gz(x, y) - .004
    rampart(m, [(-.66, .36), (-.58, .235), (-.38, .245), (-.27, .285)], .085, cr, .045, L, T, sink=.10); rampart(m, [(.27, .285), (.40, .245), (.58, .235), (.66, .36)], .085, cr, .045, L, T, sink=.10)
    for x, y, h in ((-.60, .245, .20), (.60, .245, .21)): bosstower(m, x, y, cr(x, y) - .06, .115, h, None, 0, 'limebig', T, foot=.22)
    tx, yy = -.09, .50; z = H + .004; h, rr = .285, .0185; m.box(tx, yy, z - .05, .47, .36, .075, 'limebig', 'paving', k=.3); m.box(tx, yy, z + .022, .44, .33, .030, T, 'paving', k=.3); [m.box(tx, yy - .185 - .020 * (i + .5), z - .04, .25, .020, .092 * (4 - i) / 5, T, k=.2) for i in range(3)]; z += .050
    X = .19; Y0 = yy - .125; P = [(tx - X + 2 * X * i / 5, Y0) for i in range(6)]
    for p in P: col(m, *p, z, h, rr, T, 'leaf', seg=11)
    for i in range(5): beam(m, P[i], P[i + 1], z + h, rr, T)
    for s in (-1, 1):
        for j in (1, 2): (s < 0 or j < 2) and (col(m, tx + s * X, Y0 + .085 * j, z, h, rr, T, 'leaf', seg=11), beam(m, (tx + s * X, Y0 + .085 * (j - 1)), (tx + s * X, Y0 + .085 * j), z + h, rr, T))
    col(m, tx + X, Y0 + .17, z, h * .46, rr, T, 'none', seg=11)
    m.box(tx, yy + .055, z - .002, .27, .19, .165, 'limebig', T, k=.28); m.box(tx, yy + .055, z + .160, .29, .21, .014, T, 'roofclay', k=.28); doorway(m, tx, yy + .055 - .095, z, .062, .118, round=False, depth=.014)
    with m.at(tx + .30, yy - .10, H, .5): m.tube([(-.07, 0, .016), (.05, .01, .016)], rr * .95, T, 9); m.lathe(.10, .02, 0, [(rr * .9, 0), (rr * .9, .03), (rr * 1.5, .052), (0, .052)], 9, T, k=.15)
    # the Ammonite tower: rings of huge rough blocks
    ax, ay = .60, .035; z = gz(ax, ay) - .02; R = .098
    for c in range(6):
        n = 11; RR = R * (1 - .022 * c)
        for i in range(n):
            if c == 5 and i % 11 in (2, 3, 4, 8): continue
            a = (i + .5 * (c % 2) + .12 * (rnd(i, c) - .5)) * 2 * pi / n; m.box(cos(a) * (RR - .014 + .005 * rnd(i, c + 9)) + ax, sin(a) * (RR - .014 + .005 * rnd(i, c + 9)) + ay, z + .038 * c, 2 * pi * RR / n * (.90 + .12 * rnd(i, c + 3)), .044, .0375, 'limerough' if (i + c) % 3 else 'limebig', k=.34, turn=a + pi / 2, bev=.005)
    m.lathe(ax, ay, z, [(R * .86, 0), (R * .80, .185), (0, .19)], 11, 'limefield', k=.2); doorway(m, ax - .01, ay - R * .97, z + .014, .036, .060, depth=.014, leaf=DARK, round=False)
    # houses on the left spur
    for i, p in enumerate(((-.60, .05, .15, .12, .10, .2), (-.50, .13, .13, .11, .10, -.2), (.45, .13, .13, .11, .09, .1))[:2]): house(m, p[0], p[1], gz(p[0], p[1] - .04) - .006, p[2], p[3], p[4], p[5], ('limewash', 'dressed', 'limewash')[i], i + 2, 1, room=i == 0, stairs=False, shade=None)
    # the square in front
    ribbon(m, [(-.60, -.44), (-.3, -.455), (0, -.46), (.3, -.455), (.60, -.44)], .20, gz, 'limebig', .009, .30, n=2)
    row(m, (-.47, -.565), (.47, -.565), 10, .115, .0095, .018, T, lone=(4,), skip=())
    m.box(0, -.565, 0, 1.0, .05, .020, T, k=.2)
    for i, p in enumerate(((-.20, -.44), (-.15, -.46), (.24, -.43))): person(m, *p, .022, i, .074, i * 2.2, ('staff', None, 'basket')[i % 3])
    for p in ((-.74, .12, .15), (-.70, -.28, .17), (.72, -.27, .17), (.76, .16, .13), (.40, .52, .16), (-.50, .50, .16)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.2)
    for p in ((-.64, -.42), (.66, -.42), (-.42, .60)): m.cypress(*p, gz(*p), .20, p[0] * 7)
    return m, 1024

# ---------- 6 Umm el-Jimal ----------
def stable(m, x, y, z, w, d, h, n, turn=0, mat='basalt', trim='basaltpale'):
    """a long low stable: a row of arches with a stone manger in each, hay in the troughs, a slab roof above"""
    with m.at(x, y, z, turn):
        s = w / n
        with m.at(0, -d / 2, 0): m.slab(rect(-w / 2, 0, w / 2, h), [[(p[0], p[1] + .040) for p in rarch(s * .66, h * .34, 6, 0, -w / 2 + s * (i + .5))] for i in range(n)], .022, mat, k=.24)
        m.box(0, d * .12, 0, w, d * .70, h, mat, k=.24); m.box(0, 0, h - .001, w * 1.05, d * 1.12, .014, trim, k=.3); m.box(0, .004, h + .012, w * .98, d * .96, .010, mat, trim, k=.3)
        for i in range(n): X = -w / 2 + s * (i + .5); m.box(X, -d / 2 - .010, 0, s * .80, .034, .042, trim, k=.15); m.box(X, -d / 2 - .010, .040, s * .62, .020, .006, 'wheat', k=.1)

def ummeljimal():
    """Umm el-Jimal: a town built wholly of black basalt: tall houses with stairs of single stones sticking out of the walls and roofs of long slabs, yards with mangers and camels, the barracks tower, and a great open reservoir"""
    m = Model('ummeljimal'); B, R, T, P = 'basalt', 'basaltrough', 'basaltpale', 'dressed'
    gz = land(m, .82, .76, lambda x, y: .014 + .005 * fbm(x * 4, y * 4), 'roofclay', 50, 9, 13, .10, lip=.1, k=.5)
    z = .012
    dwelling(m, -.46, .40, z, .27, .20, .36, .10, B, T, 3, stair=2, seed=1)
    dwelling(m, -.10, .47, z, .22, .18, .27, -.05, B, T, 2, stair=1, seed=2)
    dwelling(m, -.62, .02, z, .20, .19, .25, .28, B, T, 2, stair=2, seed=3)
    dwelling(m, .62, -.02, z, .19, .17, .24, -.25, B, T, 2, stair=2, seed=5)
    dwelling(m, -.28, -.50, z, .16, .14, .125, .12, B, T, 1, stair=1, seed=4, upper=False)
    # the barracks with its tower
    with m.at(.42, .42, z, -.06):
        m.box(0, 0, 0, .40, .26, .15, B, R, k=.24); m.box(.0, .02, .149, .24, .10, .003, 'paving', k=.2)
        for s, L_, a in ((-1, .40, 0), (1, .40, 0)): m.box(0, s * .115, .148, L_ * 1.02, .05, .014, T, k=.3)
        for s in (-1, 1): m.box(s * .182, 0, .148, .05, .25, .014, T, k=.3)
        doorway(m, -.04, -.13, 0, .050, .078, leaf='cedar', round=False, frame=P, depth=.016); [(m.box(q, -.1305, .085, .030, .006, .034, T, k=.1), m.box(q, -.1325, .090, .016, .006, .024, DARK, k=.1)) for q in (-.15, .05, .15)]
        tx, ty, w, h = .125, .065, .135, .60; m.box(tx, ty, 0, w, w, h, B, T, k=.24, taper=.93); [m.box(tx, ty, h * f, w * (1 - .07 * f) + .006, w * (1 - .07 * f) + .006, .009, T, k=.2) for f in (.34, .58, .96)]
        for i in range(4):
            with m.at(tx, ty, 0, i * pi / 2):
                b = -w / 2 * .945; m.box(0, b - .018, h * .78, .060, .040, .072, B, T, k=.2); [m.box(q * .022, b - .016, h * .78 - .016, .012, .034, .018, P, k=.1) for q in (-1, 0, 1)]; m.box(0, b - .0385, h * .78 + .028, .018, .006, .030, DARK, k=.1)
                for f in (.44, .64): m.box(0, -w / 2 * (1 - .07 * f), h * f, .034, .006, .044, P, k=.1); m.box(0, -w / 2 * (1 - .07 * f) - .002, h * f + .006, .018, .006, .032, DARK, k=.1)
        for i in range(4):
            with m.at(tx, ty, h - .002, i * pi / 2): [m.box(q * w * .30, -w / 2 * .93 + .010, 0, .030, .018, .026, B, T, k=.2) for q in (-1, 0, 1)]
    # yards: the stable, walls and a gate
    stable(m, -.22, .165, z, .36, .10, .125, 5, .04)
    rampart(m, [(-.50, .24, z), (-.43, .17, z)], .075, None, .035, R, T, teeth=False, sink=.01); rampart(m, [(-.50, -.14, z), (-.36, -.19, z), (-.24, -.20, z)], .070, None, .035, R, T, teeth=False, sink=.01); rampart(m, [(-.12, -.20, z), (.02, -.19, z), (.06, -.04, z), (.03, .17, z)], .070, None, .035, R, T, teeth=False, sink=.01)
    for q in (-.225, -.135): m.box(q, -.20, z, .034, .042, .105, B, T, k=.2)
    m.box(-.18, -.20, z + .104, .150, .046, .018, T, k=.2)
    # the reservoir: a deep stone basin with steps and a channel
    rx, ry, w, d = .30, -.38, .50, .30; rim = .058
    with m.at(rx, ry, 0, .05):
        m.water([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], .026, 'pool')
        for s in (-1, 1): m.box(0, s * (d / 2 + .020), 0, w + .08, .046, rim, B, T, k=.24); m.box(s * (w / 2 + .020), 0, 0, .046, d - .004, rim - .002, B, T, k=.24)
        for s in (-1, 1): m.box(0, s * (d / 2 - .010), 0, w, .024, .036, T, k=.2)
        for i in range(4): m.box(-w / 2 + .018 + .020 * i, d / 2 - .05, 0, .021, .075, .052 - .008 * i, P, k=.15)
        m.box(w / 2 + .085, d / 2 - .06, 0, .10, .050, .046, B, k=.2); m.box(w / 2 + .085, d / 2 - .06, .044, .096, .020, .005, 'springwater', k=.2)
    camel(m, -.01, -.62, z, .45, 1.0, 'madder'); camel(m, -.14, -.325, z, .05, 1.0, None); camel(m, -.27, -.02, z, .5, .95, None, sit=True); camel(m, .60, -.62, gz(.60, -.62) - .001, 2.5, .95, 'indigo')
    horse(m, -.12, .02, z, 2.2, 1.15)
    for i, p in enumerate(((-.36, .02), (.10, .16), (.30, -.62), (-.05, -.43), (.22, .14))): person(m, *p, z, i + 1, .074, i * 1.9, ('basket', 'staff', None, 'staff', None)[i])
    for i, p in enumerate(((.33, -.63), (.36, -.61), (-.40, -.34), (-.37, -.37))): jar(m, *p, z, .046, mat='terracotta')
    for p in ((-.74, .26, .14), (.74, .26, .14), (-.56, -.36, .15)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.2)
    return m, 1024

# ---------- 7 Succoth ----------
def tell(m, x, y, rx, ry, h, bands, seed=0, n=44, out=.30, top='mudwash', k=.3, rough=.10):
    """a town mound cut open in layers: each band of old floors, ash and brick a little further in. bands: [(surface, thickness, step in)...] from the bottom. Gives back its top"""
    T = sum(b[1] for b in bands); S = sum(b[2] for b in bands); R = lambda a, j: 1 + rough * fbm(cos(a) * 1.8, sin(a) * 1.8, j * .35, seed); z = -.012; e = 1 + out; rows = [(e, z, None, 0)]
    for j, (mt, t, s) in enumerate(bands): z2 = h * sum(b[1] for b in bands[:j + 1]) / T; rows.append((e - out * s / S * .35, z2, mt, j)); e -= out * s / S; rows.append((e, z2 + .002, mt, j + .6))
    P = [[(x + cos(a) * rx * f * R(a, j), y + sin(a) * ry * f * R(a, j), zz) for a in [i * 2 * pi / n for i in range(n)]] for f, zz, mt, j in rows]; L = [i * 2 * pi * (rx + ry) / 2 / n / k for i in range(n + 1)]
    for r in range(len(rows) - 1):
        for i in range(n): j = (i + 1) % n; d = math.hypot(rows[r + 1][1] - rows[r][1], (rows[r + 1][0] - rows[r][0]) * rx) / k; m.face([P[r][i], P[r][j], P[r + 1][j], P[r + 1][i]], rows[r + 1][2], uv=[(L[i], r * .37), (L[i + 1], r * .37), (L[i + 1], r * .37 + d), (L[i], r * .37 + d)])
    flat(m, [(p[0], p[1]) for p in P[-1]], rows[-1][1], top, k=.5); return rows[-1][1]

def furnace(m, x, y, z, h=.12, turn=0, glow=True):
    """a clay smelting furnace: a leaning beehive with a glowing mouth, a hot top, and a bag bellows beside it"""
    with m.at(x, y, z, turn):
        r = h * .44; m.lathe(0, 0, -.006, [(r * 1.12, 0), (r * 1.08, h * .22), (r * .88, h * .58), (r * .60, h * .92), (r * .62, h), (r * .40, h), (r * .36, h * .93), (0, h * .92)], 14, 'mudred', k=.2, mats=['mudred', 'terracotta', 'mudred', 'slag', 'slag', 'ember', 'ember'], plan=lambda a: 1 + .05 * sin(a * 3 + x * 9))
        with m.at(0, -r * 1.16, 0): m.slab([(-r * .62, 0), (r * .62, 0), (r * .5, h * .42), (0, h * .54), (-r * .5, h * .42)], [[(-r * .36, 0), (-r * .33, h * .24), (0, h * .36), (r * .33, h * .24), (r * .36, 0)]], r * .5, 'terracotta', k=.15, back='ember')
        m.face([(-r * .34, -r * 1.9, .006), (r * .34, -r * 1.9, .006), (r * .34, -r * 1.05, .010), (-r * .34, -r * 1.05, .010)], 'ember', k=.15)
        for q in (1,): m.lathe(r * 2.1, r * .2, 0, [(.026, 0), (.030, .014), (.022, .030), (.006, .040), (0, .041)], 9, '#7a4a2c', k=.1); m.tube([(r * 2.0, r * .2, .012), (r * 1.0, 0, .018)], .006, 'slag', 5)

def succoth():
    """Succoth in the Jordan valley: a town of mud brick on its mound of older towns, the clay ground in front with its pits and moulds, furnaces, glowing bronze and finished basins, and green watered fields"""
    m = Model('succoth')
    PT = ((.02, -.36, .125, .085), (.30, -.50, .10, .07))
    land(m, .80, .74, lambda x, y: .018 + .005 * fbm(x * 5, y * 5), 'mudwash', 46, 9, 21, .10, lip=.08, k=.34, skip=lambda x, y: ((x + .16) / .45) ** 2 + ((y - .27) / .28) ** 2 < 1); land(m, .245, .46, lambda x, y: .027, 'spring', 30, 4, 5, .16, x=.60, y=.11, lip=.14, k=.3); land(m, .12, .30, lambda x, y: .027, 'spring', 18, 3, 8, .16, x=-.70, y=.16, lip=.2, k=.3)
    gz = lambda x, y: .027 if x > .40 or x < -.62 and y > -.1 else .018
    for a, b, p, q in PT: m.lathe(a, b, .021, [(p * 1.5, -.004), (p * 1.22, .020), (p * 1.05, .030), (p * .92, .022), (p * .80, .006), (0, .004)], 22, 'mudwash', k=.3, mats=['mudwash', 'mudred', 'mudred', 'mudred', 'redearth'], plan=lambda t, p=p, q=q, a=a: (1 + .07 * sin(t * 3 + a * 20) + .04 * sin(t * 7 + a * 5)) * p * q / math.hypot(q * cos(t), p * sin(t)) / p)
    top = tell(m, -.16, .27, .40, .245, .185, [('mudwash', 1.5, 1.2), ('slag', .22, .3), ('brickpale', 1.1, .9), ('earth', .5, .6), ('mudwash', 1.0, .9), ('brick', .8, .7), ('ochrewash', .5, .4)], 4, out=.34)
    # the town, tight together, its walls one with the edge of the mound
    for i, (x, y, w, d, h, t) in enumerate(((-.44, .22, .15, .14, .11, .25), (-.30, .36, .17, .14, .15, .05), (-.12, .40, .18, .14, .20, 0), (.085, .33, .15, .14, .13, -.2), (-.27, .175, .14, .12, .09, .1), (-.01, .19, .16, .12, .10, -.08))): house(m, x, y, top - .004, w, d, h, t, ('mudwash', 'ochrewash', 'mudwash', 'ochrewash')[i % 4], i * 2 + 1, 2 if h > .14 else 1, room=i in (1, 4), stairs=False, foot='brickpale', shade=('madder', None, None, 'indigo', None, 'saffron')[i])
    # a stepped street up the mound
    for i in range(8): m.box(-.145, -.095 + .019 * i, 0, .075, .020, (top + .002) * (i + 1) / 8, 'brickpale', 'mudwash', k=.15)
    # the casting ground
    furnace(m, -.56, -.20, gz(-.56, -.20), .150, .15); furnace(m, -.37, -.25, gz(-.37, -.25), .135, 0); furnace(m, -.58, -.43, gz(-.58, -.43), .120, .3)
    with m.at(-.26, -.50, .016, .12):  # a long mould bedded in clay, full of hot bronze, with its pouring channel
        m.box(0, 0, 0, .30, .11, .034, 'mudred', 'terracotta', k=.2); m.box(0, 0, .0345, .24, .055, .003, 'ember', k=.15); m.box(-.17, .02, 0, .07, .03, .040, 'mudred', 'ember', k=.15); m.box(0, .070, 0, .27, .018, .026, 'mudred', k=.2)
    for x, y, r in ((.17, -.62, .052), (.05, -.60, .043), (-.45, -.57, .046)):  # finished basins
        m.lathe(x, y, gz(x, y) - .003, [(r * .5, 0), (r * .42, r * .25), (r * .9, r * .6), (r * 1.1, r * 1.0), (r * 1.18, r * 1.06), (r * 1.0, r * 1.06), (r * .8, r * .68), (0, r * .5)], 16, 'bronze', k=.2, mats=['copper'] * 4 + ['#e0b050', '#c08a3a', '#a8743a'])
    for i in range(3): m.tube([(-.07 + .0 * i, -.645 + .030 * i, .030), (-.24, -.655 + .030 * i, .030)], .013, '#c9923e', 9)
    for i in range(7): m.box(-.02 + .045 * (i % 4) + .02 * (i // 4), -.175 + .035 * (i // 4), gz(0, -.17) - .002, .036, .026, .020, 'brickpale' if i % 2 else 'mudwash', k=.1, turn=.1 * sin(i * 9))
    for i, (x, y) in enumerate(((-.47, -.33), (-.25, -.395), (-.40, -.45), (.05, -.35), (.31, -.49), (-.145, .0))): person(m, x, y, gz(x, y) + (.10 if i == 5 else 0), i, .078, i * 1.7, ('staff', None, 'staff', None, 'basket', None, 'basket', 'basket')[i])
    # water and fields
    ribbon(m, [(.43, .56), (.40, .40), (.39, .16), (.40, -.06), (.44, -.24), (.53, -.31), (.64, -.34)], lambda t: .042 * (1 - .8 * max(0, (t - .6) / .4)), lambda x, y: .028, 'springwater', .006, .2, n=3)
    field(m, .60, .34, .25, .21, 'spring', 5, .024, 1, .022, turn=-.05, gap=1.9); field(m, .60, .09, .25, .20, 'sugar', 5, .025, 2, .022, turn=-.12, gap=1.9); field(m, .60, -.14, .21, .15, 'vine', 4, .023, 3, .022, turn=-.22, gap=1.9)
    for i, p in enumerate(((.47, .53, .30), (-.70, .12, .28), (.78, -.02, .24), (-.64, .38, .24))): m.palm(*p[:2], .010, p[2], i, 9)
    return m, 1024

# ---------- 8 Pella ----------
def pella():
    """Pella: a green valley of running spring water, with a small covered-sided odeon and a row of columns on its bank, stone-walled terraces of olives, and tall poplars"""
    m = Model('pella'); ax = lambda y: .02 + .10 * sin(y * 4.2 + .6) - .10 * y
    ox, oy, r = .40, .06, .235; TE = (-.05, .13, .31); tv = lambda x, y: .80 * (y + .12) - .52 * (x + .30) + .02 * sin(x * 9 - y * 5)
    def hf(x, y):
        d = ax(y) - x; h = .020 + sum(.062 * ss((tv(x, y) - e) / .030 + .5) for e in TE) * ss((d - .09) / .03) * ss((.80 - math.hypot(x, y * 1.05)) / .14) if d > 0 else .020 + .035 * ss((-d - .10) / .035) + .10 * ss((y - .30) / .16) * ss((-d - .14) / .12)
        h += .16 * ss((y - .44 - .06 * sin(x * 7)) / .07) * ss((.50 - abs(x - ax(.5))) / .16); q = math.hypot(x - ox, y - oy); 
        return mixx(.053, h, ss((q - r) / .05)) if x > .1 else h
    gz = land(m, .80, .74, hf, 'spring', 62, 22, 17, .07, lip=.08, k=.34, skip=lambda x, y: y > oy - .1 and math.hypot(x - ox, y - oy) < r * .95)
    # terrace walls of field stones
    for e, x0, x1 in ((TE[0], -.60, -.14), (TE[1], -.66, -.155), (TE[2], -.62, -.16)):
        P = []
        for i in range(9):
            x = x0 + (x1 - x0) * i / 8; y = -.12
            for _ in range(12): y += (e - tv(x, y)) / .8
            P.append((x + .010, y - .016))
        scarp(m, P, gz, .012, .045, 'limefield', 1, 3, .46, 2, .016, rough=.10)
    # the head of the spring
    hx = ax(.44); scarp(m, [(hx - .20, .40), (hx - .14, .425), (hx - .07, .435), (hx, .44), (hx + .07, .435), (hx + .14, .425), (hx + .21, .41)], gz, .055, .085, 'chalk', 4, 8, n=3)
    zz = gz(ax(.36), .36); pool(m, [(ax(.33) + .115 * cos(a), .345 + .075 * sin(a)) for a in [i * 2 * pi / 12 for i in range(12)]], zz - .004, 'limerough', 'springwater', .030, .034)
    for q, w, dy in ((0, .066, 0),): m.mesh(lambda u, v, q=q, w=w, dy=dy: (hx + q + (w / 2 - w * u) * (.75 + .6 * v) + .003 * sin(v * 9), .425 + dy - .066 * sin(v * pi / 2) - .006 * sin(u * pi), .185 - .15 * v ** 1.9), 4, 7, 'foam', k=.1)
    rocks(m, ((hx - .13, .405, .045), (hx + .14, .405, .050), (hx - .19, .35, .032), (hx + .19, .33, .030)), 'chalk', gz)
    Y = [.28, .18, .06, -.06, -.18, -.30, -.42, -.54, -.64, -.71]; ribbon(m, [(ax(y), y) for y in Y], lambda t: (.085 + .045 * t) * (1 - .5 * max(0, (t - .8) / .2) ** 2), gz, 'springwater', .007, .30, n=3)
    for i, y in enumerate((.22, .05, -.14, -.33, -.50)):
        for s in (-1, 1): X = ax(y) + s * (.062 + .012 * i * .6); (boulder(m, X, y, gz(X, y), .016 + .006 * rnd(i, s + 2), 'chalk', i), tuft(m, X + s * .018, y + .035, gz(X, y), .022, i, ('leaf', 'reed')[i % 2]))
    # the odeon on the bank
    z = .052; cavea(m, ox, oy, z, r, 7, .135, .36, .0, 'limebig', 'dressed', 'dressed', 'limebig', seg=24, aisles=4, foot=.024, width=.035, skirt=.05, apron=.15, stair='paving')
    with m.at(ox, oy, z): scene(m, 0, -.105, 0, .40, .115, .030, 'limebig', 'dressed', 6, r=.0078, deep=.055, wallh=.060)
    row(m, (.245, -.215), (.70, -.20), 7, .175, .0125, .050, 'dressed', lone=(4,)); m.box(.4725, -.2075, .0, .52, .055, .056, 'limebig', 'dressed', k=.25, turn=.033)
    m.box(.49, -.11, .0, .50, .18, .058, 'limebig', 'paving', k=.25) if 0 else None
    # a small stone bridge
    yb = -.255; X0, X1 = ax(yb) - .105, ax(yb) + .105; n = 8; zb = .030; A = [(X0 + (X1 - X0) * i / n, zb + .050 * sin(pi * i / n)) for i in range(n + 1)]
    for i in range(n):
        (a, za), (b, zc) = A[i], A[i + 1]; m.face([(a, yb - .032, za), (b, yb - .032, zc), (b, yb + .032, zc), (a, yb + .032, za)], 'paving', k=.16)
        for s in (-1, 1): y = yb + s * .032; lo = lambda x: .012 + .046 * max(0, 1 - ((x - (X0 + X1) / 2) / .070) ** 2) ** .5; f = [(a, y, lo(a)), (b, y, lo(b)), (b, y, zc + .016), (a, y, za + .016)]; m.face(f if s < 0 else f[::-1], 'limebig', k=.2); g = [(a, y - s * .010, za), (b, y - s * .010, zc), (b, y - s * .010, zc + .016), (a, y - s * .010, za + .016)]; m.face(g if s > 0 else g[::-1], 'limebig', k=.2); t = [(a, y, za + .016), (b, y, zc + .016), (b, y - s * .010, zc + .016), (a, y - s * .010, za + .016)]; m.face(t if s < 0 else t[::-1], 'dressed', k=.2)
    # houses on the upper terrace
    for i, (x, y, w, d, h, t) in enumerate(((-.60, .22, .16, .14, .13, .25), (-.42, .36, .17, .14, .11, .1))): house(m, x, y, gz(x, y) - .006, w, d, h, t, ('limewash', 'dressed', 'limewash')[i], i * 2 + 4, 1, room=i == 0, stairs=False)
    for p in ((-.22, .23, .16), (-.30, .08, .16), (-.23, -.02, .15), (-.25, -.36, .16), (-.46, .05, .16), (-.58, -.02, .15), (-.44, -.16, .16), (-.60, -.24, .14), (-.44, -.42, .15)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9 + p[1] * 5, 4, spread=.2)
    for i, p in enumerate(((.16, .30, .36), (.24, .40, .42), (-.15, .34, .34), (.66, -.34, .30), (.71, -.25, .36), (.74, .22, .36), (.29, -.56, .31))): poplar(m, *p[:2], gz(*p[:2]), p[2], i * 1.7)
    for i, p in enumerate(((.13, .02), (.175, -.275), (.55, -.27), (.40, .04))): person(m, *p, gz(*p) + (.010 if i == 3 else 0), i + 1, .074, i * 2.1, ('basket', 'staff', None, None)[i])
    for i, p in enumerate(((-.16, -.55), (-.22, -.50))): sheep(m, *p, gz(*p), i * 1.4, .8)
    return m, 1024

# ---------- 9 Nebo ----------
def kneel(m, x, y, z, c=0, turn=0, k=1):
    """a craftsman on his knees, bent over the floor he is laying; turn 0 faces -y"""
    col_ = CLOTHES[c % 6]
    with m.at(x, y, z, turn, k):
        m.lathe(0, .016, 0, [(.021, 0), (.022, .012), (.013, .024), (0, .027)], 8, col_, k=.1, plan=lambda a: 1 + .30 * abs(sin(a))); m.tube([(0, .018, .020), (0, .002, .038), (0, -.010, .046)], .0125, col_, 7, k=.1, r1=.0115); m.lathe(0, -.020, .040, [(.006, 0), (.0100, .008), (.0090, .017), (0, .021)], 7, '#a8734c', k=.1); m.lathe(0, -.0185, .044, [(.0115, 0), (.0122, .008), (.0095, .016), (0, .0205)], 8, CLOTHES[(c * 2 + 1) % 6] if c % 3 else '#f2e8d2', k=.1, a0=-.7, a1=pi + .7)
        for q in (-1, 1): m.tube([(q * .012, -.006, .042), (q * .016, -.024, .020), (q * .007, -.036, .004)], .0042, '#a8734c' if q > 0 else col_, 5)

def basket(m, x, y, z, r, mat): m.lathe(x, y, z, [(r * .72, 0), (r, r * .85), (r * 1.06, r * .95), (r * .9, r * .95), (r * .84, r * .78), (0, r * 1.05)], 9, 'cedarpale', k=.08, mats=['cedarpale', 'cedarpale', 'cedarpale', 'cedarpale', mat])
STONES = ['#a8402c', '#f0e3c6', '#3f6680', '#d29a3a', '#33302f', '#6f8a4a']

def nebo():
    """Nebo: a bare headland standing out over the valley: a shepherd's black tent and his flock on top, a craftsmen's floor of mosaic half laid, and at the foot a spring in the rocks hung with maidenhair fern"""
    m = Model('nebo'); H = .35
    A = [(-.44, .38), (-.62, .24), (-.69, .06), (-.62, -.10), (-.47, -.20), (-.30, -.215), (-.13, -.19), (.0, -.155), (.12, -.19), (.28, -.26), (.44, -.25), (.58, -.15), (.68, .02)]; back = [(.72, .22), (.56, .42), (.24, .50), (-.14, .47)]; cx, cy = .0, .14
    B_ = [(cx + (x - cx) * .84 + .02 * sin(i * 2.1), cy + (y - cy) * (.70 if y < 0 else .84) + .012 * sin(i * 1.7)) for i, (x, y) in enumerate(A)]; backB = [(cx + (x - cx) * .80, cy + (y - cy) * .80) for x, y in back]
    def sd(Q, x, y):
        n = len(Q); ins = False; d = 9
        for i in range(n):
            (x0, y0), (x1, y1) = Q[i], Q[(i + 1) % n]
            if (y0 > y) != (y1 > y) and x < (x1 - x0) * (y - y0) / (y1 - y0) + x0: ins = not ins
            t = min(1, max(0, ((x - x0) * (x1 - x0) + (y - y0) * (y1 - y0)) / ((x1 - x0) ** 2 + (y1 - y0) ** 2))); d = min(d, math.hypot(x - x0 - t * (x1 - x0), y - y0 - t * (y1 - y0)))
        return d if ins else -d
    def hf(x, y):
        soft = max(ss((x - .50) / .14), ss((y - .24) / .14), .75 * math.exp(-((x + .03) / .11) ** 2)); w = mixx(.045, .17, soft); tp = H + .012 - .168 + .075 * ss((-x - .36) / .22)
        return .018 + .006 * fbm(x * 5, y * 5) * (1 if sd(B_ + backB, x, y) < .03 else .2) + .150 * ss(sd(A + back, x, y) / w + .5) + tp * ss(sd(B_ + backB, x, y) / w + .5)
    gz = land(m, .82, .67, hf, lambda x, y, z, s: 'stubble' if sd(A + back, x, y) > 0 else 'scrub', 66, 26, 31, .06, lip=.08, k=.34, y=.03)
    scarp(m, A[1:8], gz, .046, .030, 'gorge', 3, 5, .40, 5, .010, rough=.4, chunk=1.1); scarp(m, A[7:12], gz, .046, .030, 'gorge', 3, 6, .40, 5, .010, rough=.4, chunk=1.1)
    scarp(m, B_[1:7], gz, .036, .034, 'gorge', 3, 9, .36, 5, .012, rough=.4, chunk=1.2); scarp(m, B_[8:12], gz, .036, .034, 'gorge', 3, 11, .36, 5, .012, rough=.4, chunk=1.2)
    for i, (x, y, r) in enumerate(((-.68, -.13, .036), (-.60, -.19, .026), (-.50, -.275, .040), (-.43, -.29, .024), (-.26, -.29, .030), (.26, -.335, .034), (.34, -.34, .022), (.52, -.27, .038), (.62, -.20, .026), (-.40, -.15, .022), (.42, -.20, .022), (-.58, .0, .020))): boulder(m, x, y, gz(x, y) - .004, r, 'chalk', i * 1.7)
    gt = gz; rnd_ = [(.02, .30, .028), (.20, .33, .03), (.50, -.03, .024), (-.02, -.0, .022), (-.60, -.05, .022), (.36, -.16, .022), (-.38, -.12, .020), (.60, -.05, .022)]
    for i, (x, y, r) in enumerate(rnd_): tuft(m, x, y, gt(x, y) - .004, r, i, ('scrub', 'spring')[i % 2])
    for i, (x, y, r) in enumerate(((-.53, .06, .028), (-.50, -.01, .020), (.48, .13, .032), (.34, .30, .030), (.40, -.09, .022))): boulder(m, x, y, gz(x, y), r, 'chalk', i)
    # the black tent
    tent(m, -.20, .165, H + .012, .36, .19, .115, .10, 'goat', 4, 'madder')
    m.lathe(-.12, .0, H + .010, [(.030, 0), (.026, .010), (.016, .008), (0, .012)], 9, 'limerough', k=.1, mats=['limerough', 'slag', 'ember'])
    # the floor of mosaic, half laid, under no roof
    fx, fy, s = .23, .10, .145; z = H + .012
    with m.at(fx, fy, z, -.12):
        m.box(0, 0, 0, s * 2 + .05, s * 2 + .05, .012, 'limebig', 'dressed', k=.25); m.box(0, 0, .0115, s * 2 + .010, s * 2 + .010, .004, '#33302f', k=.3); m.box(0, 0, .0150, s * 2 - .006, s * 2 - .006, .003, 'limewash', k=.3); Z = .0205
        n = 8; q = (2 * s - .012) / n; e = -s + .006; F = [8, 8, 8, 7, 5, 5, 3, 2]  # how far each row has got
        for j in range(n): w = F[j]; m.face([(e, e + q * j, Z), (e + q * w, e + q * j, Z), (e + q * w, e + q * (j + 1), Z), (e, e + q * (j + 1), Z)], 'mosaictile', uv=[(0, j / n * 1.0), (w / n * 1.0, j / n * 1.0), (w / n * 1.0, (j + 1) / n * 1.0), (0, (j + 1) / n * 1.0)])
        for j in range(3): m.box(e + q * (F[7 - j * 2] + .8), e + q * (7.5 - j * 2), Z - .002, .028, .020, .006, STONES[j], k=.1, turn=j)
        kneel(m, e + q * 6.6, e + q * 4.9, Z, 2, -1.3, 1.1); kneel(m, e + q * 4.3, e + q * 7.3, Z, 0, -.9, 1.1); kneel(m, e + q * 7.1, e + q * 2.9, Z, 3, -2.6, 1.1)
        for i, (x, y) in enumerate(((s + .045, -.10), (s + .050, -.055), (s + .048, -.01), (s + .052, .035), (s + .046, .08))): basket(m, x, y, 0, .019, STONES[i])
        m.box(-.05, -s - .055, 0, .15, .045, .030, 'cedarpale', k=.1); [m.box(-.10 + .03 * i, -s - .055, .030, .018, .024, .008, STONES[(i + 1) % 6], k=.1) for i in range(4)]
    person(m, fx + .02, fy - .205, z, 5, .080, 2.8, 'basket')
    # the shepherd at the point, looking out, and his flock
    person(m, -.50, .085, gz(-.50, .085), 1, .088, -.9, 'staff')
    for i, p in enumerate(((-.36, -.01, 3.3), (-.29, -.055, .5), (-.24, .01, 2.6), (-.42, .07, 1.2), (-.34, .05, 4.0))): (goat if i == 3 else sheep)(m, p[0], p[1], gz(p[0], p[1]), p[2], .85)
    oak(m, .46, .24, gz(.46, .24) - .004, .20, 2, 'olive')
    # the spring in its rocks
    sx, sy = .005, -.245; rocks(m, ((sx - .10, sy - .005, .060), (sx + .105, sy - .01, .064), (sx - .165, sy - .06, .038), (sx + .17, sy - .065, .040), (sx - .03, sy + .045, .060), (sx + .05, sy + .05, .055)), 'chalk', gz)
    m.mesh(lambda u, v: (sx + (.020 - .040 * u) * (1 + .4 * v), sy + .020 - .060 * sin(v * pi / 2), .140 - .115 * v ** 1.8), 3, 6, 'foam', k=.1)
    pool(m, [(sx + .105 * cos(a), sy - .085 + .055 * sin(a)) for a in [i * 2 * pi / 11 for i in range(11)]], .012, 'limerough', 'springwater', .024, .030)
    for i in range(13): a = i / 12 * pi; X, Y_ = sx + cos(a) * (.085 + .035 * rnd(i, 3)), sy + .005 + .035 * sin(a) - .03 * abs(cos(a)); m.bush(X, Y_, .075 + .060 * sin(a) + .02 * rnd(i, 5), .024 + .008 * rnd(i, 1), ('vine', 'sugar', 'leaf')[i % 3], i, seg=6, sq=.75)
    for i in range(7): a = pi + i / 6 * pi; tuft(m, sx + .135 * cos(a), sy - .085 + .080 * sin(a), .016, .022, i, ('sugar', 'vine')[i % 2])
    ribbon(m, [(sx - .07, sy - .125), (sx - .16, sy - .19), (sx - .28, sy - .20), (sx - .40, sy - .25)], lambda t: .036 * (1 - .7 * t * t), gz, 'springwater', .006, .2)
    person(m, sx + .165, sy - .125, gz(sx + .165, sy - .125), 0, .080, -1.2, 'basket'); jar(m, sx + .20, sy - .15, .018, .045)
    for i, p in enumerate(((-.66, -.26), (-.50, -.36), (.50, -.40), (.70, -.24), (.28, -.46))): tuft(m, *p, gz(*p), .028, i, 'scrub')
    return m, 1024

# ---------- 10 Heshbon ----------
def heshbon():
    """Heshbon: a hill fort of rough stone and mud brick, vines on walled terraces down its slope, a stepped road up to the gate, and below it the great plastered reservoir"""
    m = Model('heshbon'); hx, hy = -.04, .27; e_ = lambda x, y: math.hypot((x - hx) / .40, (y - hy) / .25)
    ST = ((1.24, .062), (1.62, .066), (2.00, .066)); top = .262
    def hf(x, y):
        e = e_(x, y); h = .018 + .004 * fbm(x * 6, y * 6) + (top - .018 - .194) * ss((2.35 - e) / .22); h += sum(v * ss((c - e) / .09 + .5) for c, v in ST); return h
    gz = land(m, .84, .78, hf, lambda x, y, z, s: 'stubble' if e_(x, y) < 1.2 else 'spring', 58, 22, 41, .08, lip=.09, k=.34, y=-.01, skip=lambda x, y: abs(x - .335) < .27 and abs(y + .435) < .13)
    for c, v in ST:  # the terrace walls, in front and round both sides
        A = [pi * (1.04 + .92 * i / 11) for i in range(12)]; scarp(m, [(hx + cos(a) * .40 * (c + .03), hy + sin(a) * .25 * (c + .03)) for a in A], gz, .014, .040, 'limefield', 1, 4, .46, 2, .014, rough=.10)
    for j, c in enumerate((1.45, 1.82)):  # vines along them
        n = 15 + j * 4
        for i in range(n):
            a = pi * (1.06 + .88 * (i + .5) / n); x, y = hx + cos(a) * .40 * c, hy + sin(a) * .25 * c
            if abs(x + .05 + .085 * max(0, (.0 - y) / .36) ** 2) < .078: continue
            m.tube([(x, y, gz(x, y) - .004), (x, y, gz(x, y) + .030)], .004, 'cedar', 4); m.bush(x, y, gz(x, y) + .016, .024 + .005 * rnd(i, j), 'vine', i, seg=6, sq=.9); i % 3 == 0 and m.bush(x + .008, y - .019, gz(x, y) + .016, .008, '#5a3050', i, seg=5)
    # the fort
    N = 11; P = [(hx + cos(a) * .385, hy + sin(a) * .235) for a in [(-.5 + (i + .5) / N * 2) * pi for i in range(N)]]; zt = top - .006; S, B, T = 'limerough', 'mudwash', 'dressed'
    for i in range(N - 1):
        a, b = P[i], P[i + 1]; rampart(m, [(*a, zt), (*b, zt)], .070, None, .050, S, T, teeth=False, sink=.03, line=.95); rampart(m, [(*a, zt + .068), (*b, zt + .068)], .036, None, .040, B, T, sink=.002, line=.5)
    for i in (1, 3, 5, 7, 9): bosstower(m, *P[i], zt - .03, .105, .20 if i in (3, 5, 7) else .185, None, math.atan2(P[i][1] - hy, P[i][0] - hx) + pi / 2, S, T, foot=.30, flare=1.18)
    g = .5 * (P[0][0] + P[-1][0]); gy = P[0][1] - .004  # the gate
    for s in (0, 1): bosstower(m, g - .06 + (.175 if s else -.02) - .02, gy, zt - .03, .095, .205, .11, 0, S, T, foot=.3)
    gx = g - .0025; m.box(gx, gy + .010, zt - .02, .11, .075, .135, B, 'roofclay', k=.3); doorway(m, gx, gy - .0275, zt + .004, .050, .072, leaf=DARK, depth=.018); [m.box(gx + q * .034, gy - .018, zt + .114, .020, .018, .024, B, T, k=.2) for q in (-1, 0, 1)]
    for i, (x, y, w, d, h, t) in enumerate(((-.22, .33, .15, .13, .12, .15), (-.02, .385, .19, .14, .19, 0), (.17, .35, .15, .13, .125, -.15), (-.13, .215, .13, .11, .09, .05), (.15, .205, .13, .11, .095, -.1))): house(m, x, y, zt, w, d, h, t, ('limewash', 'mudwash', 'dressed', 'ochrewash', 'limewash')[i], i * 2 + 3, 2 if i == 1 else 1, room=i in (0, 2), stairs=False, shade=(None, None, 'indigo', 'madder', None)[i])
    # the stepped road
    n = 20; y0, y1 = gy - .050, -.365; rx = lambda y: gx - .085 * max(0, (y0 - y) / (y0 - y1)) ** 2
    for i in range(n): t = (i + .5) / n; y = y0 + (y1 - y0) * t; z = mixx(zt + .012, .030, t ** 1.30); x = rx(y); m.box(x, y, 0, .088, (y0 - y1) / n * 1.02, z, 'limefield', 'dressed', k=.18); [m.box(x + s * .048, y, 0, .016, (y0 - y1) / n * 1.02, z + .018, 'limefield', T, k=.2) for s in (-1, 1)]
    ribbon(m, [(gx - .085, -.355), (gx - .10, -.42), (gx - .17, -.51), (gx - .20, -.62), (gx - .17, -.74)], .078, gz, 'limefield', .007, .22)
    # the reservoir
    w, d, rim = .58, .31, .062
    with m.at(.335, -.435, 0, -.04):
        m.water([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], .028, 'pool')
        for s in (-1, 1): m.box(0, s * (d / 2 + .018), 0, w + .088, .054, rim, 'limebig', 'limewash', k=.28); m.box(s * (w / 2 + .018), 0, 0, .054, d - .004, rim - .002, 'limebig', 'limewash', k=.28)
        for s in (-1, 1): m.box(0, s * (d / 2 - .010), 0, w, .022, .046, 'limewash', k=.3); m.box(s * (w / 2 - .010), 0, 0, .022, d - .03, .045, 'limewash', k=.3)
        for i in range(5): m.box(-w / 2 + .030 + .022 * i, d / 2 - .065, 0, .0225, .088, .058 - .0065 * i, 'limewash', k=.2)
        m.box(w / 2 - .04, d / 2 + .018, .060, .10, .075, .055, 'limebig', T, k=.2); doorway(m, w / 2 - .04, d / 2 - .0195, .060, .030, .042, leaf=DARK, depth=.008)
    for i, p in enumerate(((.025, -.40, .060), (.18, -.605, .060), (.47, -.265, .060), (gx - .135, -.47, .028))): person(m, *p, i, .076, i * 1.9, ('basket', None, 'staff', 'basket')[i])
    donkey(m, gx - .195, -.59, .030, 1.3, 1, 'terracotta')
    for p in ((-.66, -.22, .15), (-.58, -.47, .15), (.72, -.14, .16), (-.72, .10, .14), (.70, .22, .15)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.2)
    return m, 1024

# ---------- 11 Arbela ----------
def crop(m, Q, z=.018, rows=9, h=.040, mat='wheat', n=9, seed=0, cut=0):
    """a field of standing corn inside four corners (near left, near right, far right, far left): thick, sharp-sided, its top combed in rows and moving in the wind. cut: the part of it, from the left, already reaped to stubble"""
    def at(u, v): a, b, c, d = Q; w = 1 + .03 * sin(v * 7 + seed); return tuple((a[i] * (1 - u) * (1 - v) + b[i] * u * (1 - v) + c[i] * u * v + d[i] * (1 - u) * v) * (1 if i else w) for i in (0, 1))
    U = rows * 2
    def f(i, j): u, v = i / U, j / n; x, y = at(u, v); return (x + .004 * sin(j * 3.1 + i), y + .004 * sin(i * 2.3 + j), z + h * (.80 + (.20 if i % 2 else -.06) + .22 * fbm(x * 9, y * 9, seed) + .07 * rnd(i * 31 + j, seed)))
    c0 = round(cut * U)
    for i in range(c0, U):
        for j in range(n): m.face([f(i, j), f(i + 1, j), f(i + 1, j + 1), f(i, j + 1)], mat, k=.16)
    lo = lambda p: (p[0], p[1], z - .034)
    for i in range(c0, U): a, b = f(i, 0), f(i + 1, 0); m.face([lo(a), lo(b), b, a], mat, k=.16); a, b = f(i + 1, n), f(i, n); m.face([lo(a), lo(b), b, a], mat, k=.16)
    for j in range(n): a, b = f(c0, j + 1), f(c0, j); m.face([lo(a), lo(b), b, a], mat, k=.16); a, b = f(U, j), f(U, j + 1); m.face([lo(a), lo(b), b, a], mat, k=.16)
    for i in range(0, c0, 2):  # stubble rows
        for j in range(n): g = lambda q, w, e: (*at((i + q) / U, (j + w) / n), z + e); m.face([g(.2, 0, .002), g(.9, 0, .012), g(.9, 1, .012), g(.2, 1, .002)], 'stubble', k=.16); m.face([g(.9, 0, .012), g(1.6, 0, .002), g(1.6, 1, .002), g(.9, 1, .012)], 'stubble', k=.16)
def sheaf(m, x, y, z, h=.06, lean=0, turn=0):
    with m.at(x, y, z, turn, 1, 0, lean): m.lathe(0, 0, 0, [(h * .26, 0), (h * .14, h * .42), (h * .17, h * .5), (h * .36, h * .92), (h * .22, h * 1.05), (0, h)], 7, 'wheat', k=.08, plan=lambda a: 1 + .12 * sin(a * 3 + x * 30)); m.ring(0, 0, h * .38, h * .15, h * .03, h * .10, 7, '#8f6a2c', .1)

def arbela():
    """Arbela: a broad low town mound held by a great wall foot of dark basalt boulders under pale limestone, in a sea of wheat, with a threshing floor and its oxen"""
    m = Model('arbela')
    gz = land(m, .88, .76, lambda x, y: .016 + .006 * fbm(x * 4, y * 4), 'spring', 50, 10, 51, .09, lip=.1, k=.34, y=-.02, skip=lambda x, y: ((x + .02) / .50) ** 2 + ((y - .33) / .26) ** 2 < 1)
    tx, ty, rx, ry = -.02, .33, .46, .235; h = .165
    top = tell(m, tx, ty, rx, ry, h, [('basaltrough', .36, .26), ('basaltrough', .22, .22), ('limerough', .22, .16), ('limerough', .18, .30), ('spring', .34, 1.5)], 6, 46, .26, 'mudwash', .34, .05)
    for i, p in enumerate(((-.40, .28, .15, .13, .11, .3), (-.27, .41, .17, .14, .13, .1), (-.07, .45, .19, .15, .19, 0), (.14, .43, .16, .14, .12, -.1), (.31, .33, .15, .13, .11, -.3), (-.22, .255, .14, .12, .09, .1), (.16, .26, .15, .12, .095, -.1))): house(m, p[0], p[1], top - .004, *p[2:6], ('limewash', 'dressed', 'limesmall', 'limewash', 'dressed', 'mudwash', 'limewash')[i], i * 2 + 1, 2 if p[4] > .15 else 1, room=i in (1, 4), stairs=False, foot='basaltrough', shade=('madder', None, None, None, 'indigo', None, 'saffron')[i])
    # the gate through the wall foot, with its ramp
    gy = ty - ry * 1.235
    for s in (-1, 1): m.box(tx + s * .080, gy + .010, 0, .075, .10, .085, 'basaltrough', k=.3); m.box(tx + s * .080, gy + .010, .084, .072, .096, .085, 'limerough', k=.3, taper=.95); [m.box(tx + s * .080 + q * .022, gy - .028, .168, .020, .018, .026, 'limerough', 'dressed', k=.2) for q in (-1, 1)]; m.box(tx + s * .080, gy + .010, .163, .080, .104, .008, 'dressed', k=.2)
    for i in range(7): m.box(tx, gy - .045 + .026 * i, 0, .088, .027, .022 + (top - .018) * (i + 1) / 7, 'limefield', 'paving', k=.2)
    # wheat all round
    crop(m, [(-.72, -.41), (-.33, -.34), (-.37, -.05), (-.84, -.05)], rows=10, n=9, seed=1); crop(m, [(-.46, -.68), (.03, -.75), (-.05, -.58), (-.62, -.47)], rows=11, n=6, seed=2)
    crop(m, [(.43, -.18), (.84, -.17), (.84, .12), (.54, .12)], rows=9, n=8, seed=3, cut=.34); crop(m, [(.30, -.67), (.57, -.62), (.83, -.24), (.43, -.24)], rows=9, n=10, seed=4)
    # the threshing floor
    fx, fy, r = .12, -.33, .205; z = .026
    m.lathe(fx, fy, 0, [(r * 1.10, -.004), (r * 1.06, z + .012), (r * .97, z + .012), (r * .96, z), (r * .80, z + .001)], 28, 'limefield', k=.2, mats=['limefield', 'dressed', 'dressed', 'paving']); m.lathe(fx, fy, z + .001, [(r * .80, 0), (r * .76, .007), (r * .36, .007), (r * .32, .001), (0, .001)], 28, 'wheat', k=.2, mats=['wheat', 'wheat', 'wheat', 'paving'], plan=lambda a: 1 + .03 * sin(a * 7))
    for i, a in enumerate((-.95, -.95)): q = r * (.50 + .20 * i); ox(m, fx + cos(a) * q, fy + sin(a) * q, z + .006, a + pi / 2, 1.15, ('#8f5a3a', '#4a3228')[i])
    a = -1.72; q = r * .60; X, Y = fx + cos(a) * q, fy + sin(a) * q; m.box(X, Y, z + .008, .075, .050, .010, 'cedar', k=.1, turn=a + pi / 2); person(m, X, Y, z + .016, 0, .080, a + pi / 2 + 1.57, None); b = -1.12; m.tube([(X + .03, Y - .004, z + .018), (fx + cos(b) * r * .60, fy + sin(b) * r * .60, z + .05)], .0035, 'cedar', 4); b = -.72; m.tube([(fx + cos(b) * r * .44, fy + sin(b) * r * .44, z + .082), (fx + cos(b) * r * .76, fy + sin(b) * r * .76, z + .082)], .0045, 'cedar', 5)
    m.lathe(fx - .02, fy + .035, z, [(.062, 0), (.046, .026), (.018, .052), (0, .058)], 12, '#dcae52', k=.12, plan=lambda a: 1 + .06 * sin(a * 3)); person(m, fx + .065, fy + .085, z + .006, 2, .080, -.8, 'staff')
    for i, p in enumerate(((fx - .25, fy + .05), (fx - .275, fy), (fx - .235, fy - .01), (fx - .26, fy + .10), (fx + .245, fy - .12), (fx + .27, fy - .08), (.44, .12), (.47, .07), (-.27, -.33), (.11, -.64), (.16, -.62))): sheaf(m, *p, .018, .066, .12 * sin(i * 5), i)
    for i, p in enumerate(((fx + .24, fy + .05), (fx + .28, fy + .09))): pithos(m, *p, .016, .065)
    sacks(m, fx + .25, fy + .005, .018, 4)
    for i, p in enumerate(((.53, -.06), (-.30, -.42), (-.02, -.02))): person(m, *p, .030 if i < 2 else .020, i + 3, .078, i * 2.3, (None, 'basket', 'staff')[i])
    donkey(m, .08, -.06, .020, .3, 1, 'wheat')
    for p in ((-.64, .20, .16), (.62, .24, .17), (.52, .42, .14), (-.60, .44, .14)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.2)
    return m, 1024

# ---------- 12 Madaba ----------
def shed(m, pts, mat='redtile', under='cedar', t=.012, k=.22):
    """a sloping roof from its four corners, low edge first, anticlockwise from above"""
    lo = [(p[0], p[1], p[2] - t) for p in pts]; m.face(pts, mat, k=k); m.face(lo[::-1], under, k=.2)
    for i in range(4): j = (i + 1) % 4; m.face([lo[i], lo[j], pts[j], pts[i]], 'dressed', k=.2)

def madaba():
    """Madaba: the workshop of the mosaic makers: under open porches the craftsmen lay one great picture floor of trees and animals, with baskets of coloured stone, a cutting bench and a second floor already finished outside"""
    m = Model('madaba'); W, T, D = 'limewash', 'dressed', 'limesmall'
    gz = land(m, .82, .74, lambda x, y: .015 + .004 * fbm(x * 4, y * 4), 'roofclay', 50, 14, 61, .10, lip=.1, k=.5, skip=lambda x, y: abs(x) < .475 and -.26 < y < .54)
    z = .030; cx, cy, s = .0, .03, .295
    m.box(cx, cy + .11, 0, .96, .92 - .10, z, 'limebig', 'paving', k=.28); [m.box(cx, cy - .30 - .022 * (i + .5), 0, .50, .022, z * (2 - i) / 3, T, k=.2) for i in range(2)]
    # the great floor: one whole picture, a corner still bare
    Z = z + .0110; m.box(cx, cy, z - .001, s * 2 + .05, s * 2 + .05, .004, T, k=.3); m.box(cx, cy, z + .0025, s * 2 + .012, s * 2 + .012, .003, '#33302f', k=.3)
    m.face([(cx - s, cy - s, Z), (cx + s, cy - s, Z), (cx + s, cy + s, Z), (cx - s, cy + s, Z)], 'mosaic', uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    Q = [(1, .02), (1, 1), (-.02, 1), (-.02, .86), (.14, .86), (.14, .70), (.34, .70), (.34, .52), (.56, .52), (.56, .30), (.78, .30), (.78, .02)]; flat(m, [(cx + p * s, cy + q * s) for p, q in Q], Z + .0022, W, k=.4)
    for p in ((.66, .86, .5), (.84, .62, .5)): m.ring(cx + p[0] * s, cy + p[1] * s, Z + .002, .026, .003, .002, 14, '#a8402c', .1)
    m.tube([(cx + .05 * s, cy + .93 * s, Z + .004), (cx + .95 * s, cy + .93 * s, Z + .004)], .0022, '#a8402c', 4); m.tube([(cx + .93 * s, cy + .08 * s, Z + .004), (cx + .93 * s, cy + .93 * s, Z + .004)], .0022, '#a8402c', 4)
    for i, (p, q, t) in enumerate(((.50, .84, -.9), (.86, .44, -2.3), (.64, .60, -.8), (.20, .66, .9))): m.box(cx + p * s, cy + q * s, Z + .002, .055, .046, .005, 'cedarpale', k=.1, turn=t); kneel(m, cx + p * s, cy + q * s, Z + .004, (0, 2, 3, 1)[i], t, 1.25)
    for i, (p, q) in enumerate(((.86, .86), (.96, .70), (.24, .93), (.70, .16 - .06), (.90, .22))): basket(m, cx + p * s, cy + q * s, Z + .002, .020, STONES[i])
    # porches round three sides
    hc, r = .175, .0115; yb = cy + .335; yw = cy + .50; xs = .345; xw = .47
    row(m, (cx - xs, yb), (cx + xs, yb), 6, hc, r, z, T)
    row(m, (cx + xs, cy - .25), (cx + xs, yb), 5, hc, r, z, T)  # the side of the evening sun is left open, for the light to work by
    m.box(cx, yw, 0, xw * 2 + .05, .045, .335, W, T, k=.3); m.box(cx + xw, cy + .135, 0, .045, .77, .328, W, T, k=.3); m.box(cx - xw, cy + .405, 0, .045, .215, .328, W, T, k=.3); m.box(cx - xw, cy + .02, 0, .040, .54, .075, W, T, k=.3); m.box(cx - xw + .052, cy + .05, z, .055, .40, .030, 'cedarpale', k=.12); m.box(cx, yw - .0235, z, xw * 2, .006, .070, 'madder', k=.14) if 0 else m.box(cx, yw - .0235, z, xw * 2 - .05, .004, .075, 'rosewash', k=.3); m.box(cx, yw - .0235, z + .074, xw * 2 - .05, .007, .008, T, k=.2)
    e0, e1 = z + hc + .030, .318
    xi = xs - .028; yi = yb - .028; xo = xw - .018; yo = yw - .018; shed(m, [(cx - xo, yi, e0), (cx + xi, yi, e0), (cx + xo, yo, e1), (cx - xo, yo, e1)])
    shed(m, [(cx + xi, yi, e0), (cx + xi, cy - .285, e0), (cx + xo, cy - .285, e1), (cx + xo, yo, e1)]); [m.tube([(cx + q * xi, yi, e0 + .004), (cx + q * xo, yo, e1 + .004)], .008, 'redtile', 5, k=.1) for q in (1,)]
    for i in range(3): X = cx - .24 + .24 * i; m.box(X, yw - .027, z + .095, .05, .006, .07, DARK if i != 1 else 'cedar', k=.1)
    # benches and stone under the porches
    for i in range(6): basket(m, cx - .418, cy - .12 + .066 * i, z + .030, .024, STONES[i])
    # the finished floor outside
    with m.at(-.44, -.50, .010, .10):
        m.box(0, 0, -.012, .40, .27, .034, 'limebig', T, k=.28); m.box(0, 0, .0215, .365, .235, .0035, '#33302f', k=.3); m.face([(-.176, -.111, .0285), (.176, -.111, .0285), (.176, .111, .0285), (-.176, .111, .0285)], 'mosaictile', uv=[(0, 0), (1.5, 0), (1.5, .946), (0, .946)]); kneel(m, .09, .03, .029, 1, .5, 1.2); jar(m, .155, .075, .029, .05)
    # the cutting yard: blocks of coloured stone, a bench, heaps of little cubes
    for i, (x, y, a) in enumerate(((.27, -.44, 0), (.37, -.42, .3), (.47, -.44, .8), (.30, -.54, .2), (.41, -.53, .5), (.52, -.54, .1))): m.lathe(x, y, .014, [(.040, 0), (.030, .016), (.012, .032), (0, .036)], 9, STONES[i], k=.06, plan=lambda t, i=i: 1 + .08 * sin(t * 3 + i)); [m.box(x + cos(rnd(j, i) * 6.3) * (.044 + .018 * rnd(j, i + 9)), y + sin(rnd(j, i) * 6.3) * (.040 + .018 * rnd(j, i + 9)), .014, .008, .008, .007, STONES[i], k=.1, turn=j) for j in range(5)]
    with m.at(.17, -.56, .016, -.15): m.box(0, 0, .040, .16, .060, .010, 'cedarpale', k=.12); [m.box(q * .065, p * .020, 0, .012, .012, .041, 'cedar', k=.1) for q in (-1, 1) for p in (-1, 1)]; [m.box(-.05 + .035 * i, .008, .0495, .022, .018, .014, STONES[(i * 2) % 6], k=.1) for i in range(4)]
    for i, (x, y, w, c) in enumerate(((.62, -.32, .07, 0), (.70, -.27, .06, 3), (.64, -.25, .05, 2), (.69, -.345, .05, 1))): m.box(x, y, .010, w, w * .8, w * .7, STONES[c], k=.1, turn=i * .8, bev=.006)
    person(m, .17, -.505, .016, 3, .082, 0, None); person(m, .56, -.44, .016, 5, .082, -1.2, 'basket'); person(m, -.16, -.40, .016, 1, .082, .6, 'staff'); donkey(m, .63, -.13, .014, -1.2, 1.05, 'terracotta'); person(m, .55, -.19, .016, 0, .082, .8, 'staff'); person(m, -.58, -.16, .016, 0, .082, 1.2, 'basket')
    m.lathe(-.66, -.20, .008, [(.085, 0), (.080, .026), (.066, .028), (.064, .016), (0, .017)], 16, 'limefield', k=.15, mats=['limefield', 'dressed', 'dressed', 'foam']); [pithos(m, -.55 + .05 * i, .02 + .05 * (i % 2), .012, .066) for i in range(2)]; m.box(-.60, .12, .010, .09, .06, .045, 'redtile', k=.12); sacks(m, -.56, -.30, .014, 4)
    for i, p in enumerate(((-.64, .32, .17, .14, .13, .15), (.63, .36, .16, .14, .12, -.15))): house(m, p[0], p[1], .012, *p[2:6], W, i + 2, 1, room=True, stairs=False, shade=None)
    for p in ((-.72, .02, .17), (.70, .12, .17), (-.74, -.34, .13)): tree(m, *p[:2], gz(*p[:2]), p[2], 'olive', p[0] * 9, 4, spread=.2)
    return m, 1024
