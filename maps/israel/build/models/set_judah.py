"""Judah and the Philistine coast: Lachish, the garden palace of Ramat Rahel, a vineyard, the scroll caves, Masada, En Gedi and Ashkelon."""
import parts
from parts import *

# ---------- helpers for this file ----------
def soft(rx, ry, n, e=3.2, x=0, y=0, wob=0, seed=0):  # a rectangle with worn corners
    o = []
    for i in range(n):
        a = (i + .5) * 2 * pi / n; c, s = cos(a), sin(a); r = (abs(c) ** e + abs(s) ** e) ** (-1 / e) * (1 + wob * (rnd(i, seed) - .5)); o.append((x + c * r * rx, y + s * r * ry))
    return o
def slant(m, a, b, t, h, mat, top=None, drop=.02, k=.3):  # a low wall whose foot may climb from a to b
    dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1; nx, ny = -dy / l * t / 2, dx / l * t / 2
    P = [(a[0] + nx, a[1] + ny, a[2]), (a[0] - nx, a[1] - ny, a[2]), (b[0] - nx, b[1] - ny, b[2]), (b[0] + nx, b[1] + ny, b[2])]; lo = [(p[0], p[1], p[2] - drop) for p in P]; hi = [(p[0], p[1], p[2] + h) for p in P]
    for i in range(4): j = (i + 1) % 4; m.face([lo[i], lo[j], hi[j], hi[i]], mat, k=k)
    m.face(hi, top or mat, k=k)
def road(m, pts, w, mat='pave', side='field', base=0, curb=0, ct=.016, cmat='honeysmall', drop=None):  # a made way through points in space, banked up from base (or by drop)
    n = len(pts); L = []; R = []
    for i, p in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n - 1, i + 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / l * w / 2, (b[0] - a[0]) / l * w / 2; L.append((p[0] + nx, p[1] + ny, p[2])); R.append((p[0] - nx, p[1] - ny, p[2]))
    low = lambda p: (p[0], p[1], p[2] - drop if drop else min(base, p[2] - .004))
    for i in range(n - 1):
        m.face([R[i], R[i + 1], L[i + 1], L[i]], mat, k=.25); m.face([low(R[i]), low(R[i + 1]), R[i + 1], R[i]], side, k=.3); m.face([low(L[i + 1]), low(L[i]), L[i], L[i + 1]], side, k=.3)
        if curb: slant(m, L[i], L[i + 1], ct, curb, cmat); slant(m, R[i], R[i + 1], ct, curb, cmat)
    m.face([low(L[0]), low(R[0]), R[0], L[0]], side, k=.3); m.face([low(R[-1]), low(L[-1]), L[-1], R[-1]], side, k=.3)
def crag(m, top, h, out, mat='cliff', floor='tellbare', low='tellbare', seed=0, rows=9, n=90, talus=.35, rough=.06, skip=None, holes=(), c=None, sheer=.25, flute=6):  # a cliff: loose slope at the foot, then sheer rock in beds and buttresses
    p = top if area(top) > 0 else top[::-1]; L = [0]
    for a, b in zip(p, p[1:] + p[:1]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    cx, cy = c or (sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p))
    def f(u, v):
        d = (u % 1) * L[-1]; i = max(j for j in range(len(p)) if L[j] <= d + 1e-9); t = (d - L[i]) / (L[i + 1] - L[i]); a, b = p[i], p[(i + 1) % len(p)]; x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; dx, dy = x - cx, y - cy; l = math.hypot(dx, dy)
        r = out * (sheer + (1 - sheer) * (1 - v / talus) ** 1.25) if v < talus else out * sheer * (1 - (v - talus) / (1 - talus)); z = h * v
        r += rough * (noise3(x * flute, y * flute, z * 1.5, seed) * 1.1 + .45 * noise3(x * 17, y * 17, z * 3, seed + 3) + .5 * noise3(x * 1.2, y * 1.2, z * 14, seed + 6)) * (1 if v > .1 else .6)
        return (cx + dx * (1 + r / l), cy + dy * (1 + r / l), -.012 if v == 0 else z + (fbm(x * 5, y * 5, v * 3, seed + 2) * rough * .5 if v < 1 else 0))
    us = lambda i: i / n; m.sheets += 4; uv = (max(2, round(L[-1] / .6)), max(1, h / .5))
    for i in range(n):
        for j in range(rows):
            q = [(i / n, j / rows), ((i + 1) / n, j / rows), ((i + 1) / n, (j + 1) / rows), (i / n, (j + 1) / rows)]; P = [f(*a) for a in q]; M = [sum(a[b] for a in P) / 4 for b in range(3)]
            if skip and skip(*M): continue
            m.face(P, low if (j + .5) / rows < talus * .8 else mat, k=.6, uv=[(a[0] * uv[0], a[1] * uv[1]) for a in q], sheet=m.sheets - 3 + i * 4 // n)
    deck(m, [f(i / n, 1)[:2] for i in range(n)], h - .001, floor, holes, k=.6); return f
def spot(f, x, z, side=-1):  # where a cliff face stands at a given place along it and height: (y, turn)
    best = None
    for i in range(360):
        for j in range(25):
            p = f(i / 360, j / 24); q = f(i / 360 + .004, j / 24)
            if (q[0] - p[0]) * -side < 0: continue
            d = (p[0] - x) ** 2 + (p[2] - z) ** 2 + (.0005 * p[1] * -side)
            if best is None or d < best[0]: best = (d, p[1], math.atan2(q[1] - p[1], q[0] - p[0]))
    return best[1], best[2]
def mouth(m, x, y, z, w, h, depth=.14, turn=0, rock='chalk', inner='darkrock', seed=0, rake=0, lip=.03, n=13, back=DARK, floor=None, band=None, spread=1.5):  # a cave mouth with a rocky lip: pair with crag(skip=)
    with m.at(x, y, z, turn):
        def loop(k, Y, kz=None, dz=0, e=.7): return [(-cos(pi * i / (n - 1)) * w / 2 * k * (1 + .16 * (rnd(i, seed) - .5) * (1 if 0 < i < n - 1 else 0)), (lambda Z: (Y + rake * Z, Z))(dz + h * (kz or k) * sin(pi * i / (n - 1)) ** e * (1 + .18 * (rnd(i, seed + 1) - .5)))) for i in range(n)]
        A = [loop(spread * 1.1, .26, spread * 1.06, -.03, .36), loop(spread, .05, spread, -.03, .44), loop(1.2, -lip, 1.14), loop(1.0, -lip * .6), loop(.86, depth, .8)]
        for a, b, mt in ((A[0], A[1], rock), (A[1], A[2], rock), (A[2], A[3], band or rock), (A[3], A[4], inner)):
            for i in range(n - 1): p = lambda q: (q[0], q[1][0], q[1][1]); m.face([p(a[i]), p(b[i]), p(b[i + 1]), p(a[i + 1])], mt, k=.35)
        e = A[4]; m.face([(q[0], q[1][0], q[1][1]) for q in e], back, k=.3); q = [(-w * .60, -lip, .004), (w * .60, -lip, .004), (w * .44, depth, .004), (-w * .44, depth, .004)]; m.face(q, floor or rock, k=.3); d = [(-w * .74, .05, -.07), (w * .74, .05, -.07), (w * .76, .24, -.03), (-w * .76, .24, -.03)]; m.face([d[0], d[1], q[1], q[0]], rock, k=.35)
        for i, j in ((1, 2), (3, 0)): m.face([d[i], d[j], q[j], q[i]], rock, k=.35)
def ladder(m, a, b, w=.04, r=.004):  # two poles and rungs from a up to b
    A, B = Vector(a), Vector(b); s = (B - A).cross(Vector((0, 0, 1))).normalized() * w / 2; L = (B - A).length; [m.tube([A + s * q, B + s * q], r, 'timber', 4) for q in (-1, 1)]; n = max(3, int(L / .035))
    for i in range(1, n): p = A + (B - A) * i / n; m.tube([p - s * 1.15, p + s * 1.15], r * .8, 'timberpale', 4)
def basin(m, x, y, z, w, d, h=.02, t=.016, wet='pool', edge='lime', turn=0):
    with m.at(x, y, z, turn):
        for s in (-1, 1): m.box(0, s * (d - t) / 2, 0, w, t, h, edge, k=.25); m.box(s * (w - t) / 2, 0, 0, t, d - t * 2, h, edge, k=.25)
        m.box(0, 0, 0, w - t, d - t, h * .55, wet, k=.3)
def runnel(m, a, b, z, w=.02, edge='lime'):
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    with m.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, math.atan2(b[1] - a[1], b[0] - a[0])): m.box(0, 0, 0, L, w, .009, 'pool', k=.3); [m.box(0, s * (w / 2 + .005), 0, L, .010, .015, edge, k=.2) for s in (-1, 1)]
def fruit(m, x, y, z, h, seed=0, col='#c8402a', leaf='oak'):  # a small round tree with its fruit showing
    m.tube([(x, y, z), (x, y, z + h * .45)], h * .04, 'timber', 5)
    for i in range(3): t = i * 2.1 + seed; q = h * .13; blob(m, x + cos(t) * q, y + sin(t) * q, z + h * (.40 + .10 * i), h * .25, leaf, seed + i, 6, .9)
    for i in range(5): t = i * 1.25 + seed + 3.4; q = h * .30; X, Y, Z = x + cos(t) * q, y + sin(t) * q * .95, z + h * (.52 + .24 * rnd(i, seed)); m.lathe(X, Y, Z, [(0, 0), (h * .04, h * .035), (0, h * .07)], 4, col, k=.1)
def ibex(m, x, y, z, turn=0, k=1.0, c='#a8794a'):  # the wild goat of the cliffs, with its great ridged horns
    with m.at(x, y, z, turn, k):
        m.tube([(-.032, 0, .040), (-.020, 0, .042), (.012, 0, .040), (.030, 0, .046)], .0155, c, 6, k=.1, r1=.011); m.tube([(.024, 0, .046), (.038, 0, .066)], .009, c, 5, k=.1, r1=.007); m.tube([(.034, 0, .067), (.054, 0, .060)], .0075, c, 5, k=.1, r1=.004); m.box(.010, 0, .026, .036, .018, .004, '#efe0c4', k=.1)
        for q in (-1, 1):
            m.tube([(.036, q * .004, .070), (.032, q * .008, .090), (.014, q * .013, .102), (-.008, q * .016, .096)], .0042, '#3d2f24', 4, r1=.0015); m.tube([(.033, q * .006, .068), (.028, q * .015, .070)], .003, c, 3, r1=.001)
            for b in (-1, 1): m.tube([(b * .022, q * .008, .038), (b * .024, q * .008, 0)], .0042, '#5a4430', 4, r1=.003)
def vrows(m, x, y, z, w, d, rows=4, turn=0, seed=0, each=6, leaf='vine'):  # rows of low vines, light enough to use anywhere
    with m.at(x, y, z, turn):
        for q in range(rows):
            Y = -d / 2 + d * (q + .5) / rows; m.box(0, Y, 0, w, d / rows * .62, .008, 'redearth', k=.3); [blob(m, -w / 2 + w * (i + .5) / each, Y, .012, w / each * .46, leaf, i + q * 3 + seed, 6, .8) for i in range(each)]
def stores(m, x, y, z, w, d, n, h=.05, turn=0, side='field', wash='lime', open_=3):  # long storerooms side by side, some with the roof off to show the jars
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .008, 'court', k=.3); u = w / n
        for i in range(n + 1): m.box(-w / 2 + i * u, 0, 0, .012, d, h, side, wash, k=.25)
        for s in (-1, 1): m.box(0, s * (d / 2 - .006), 0, w, .012, h * (.97 if s > 0 else .8), side, wash, k=.25)
        for i in range(n):
            X = -w / 2 + (i + .5) * u
            if i % open_ == 1: [pot(m, X + (q // (1 if d > .2 else 2) % 2 - .5) * u * .36, -d * .42 + (q // 2 + .5) * d * .84 / 6, .008, .034, mat=['clay', 'claypale'][(q * 7 + i) % 3 > 0]) for q in range(0, 12, 1 if d > .2 else 2)]
            else: m.box(X, 0, h * .86, u * .98, d * .96, .012, ['roof', 'roofpale'][i % 2], k=.3); m.box(X, -d / 2 - .001, 0, u * .4, .006, h * .6, DARK, k=.1)

# lighter makes of the shared pieces, for towns where there are dozens of each
def pot(m, x, y, z, h=.05, lean=0, mat='clay', turn=0):
    with m.at(x, y, z, turn, h / .05, lean): m.lathe(0, 0, 0, [(.005, 0), (.017, .028), (.012, .041), (.006, .044), (.008, .05)], 6, mat, k=.1); m.lathe(0, 0, .049, [(.008, 0), (0, .0005)], 6, DARK)
def blob(m, x, y, z, r, mat, seed=0, seg=6, sq=.8): m.lathe(x, y, z - r * .1, [(r * .6, 0), (r, r * .6 * sq), (r * .74, r * 1.3 * sq), (0, r * 1.7 * sq)], seg, mat, k=r * 2.4, plan=lambda a: 1 + .16 * sin(a * 3 + seed * 1.7) + .1 * sin(a * 2 + seed * 3.1))
def tree(m, x, y, z, h, seed=0, leaf='olive', n=6):  # a broken crown over a forked trunk
    a = seed * 2.1; m.tube([(x, y, z - .01), (x + cos(a) * h * .06, y + sin(a) * h * .06, z + h * .24), (x + cos(a + 1) * h * .08, y + sin(a + 1) * h * .08, z + h * .5)], h * .07, 'timber' if leaf != 'almond' else '#4a332a', 5, r1=h * .03)
    for i in range(n): t = i * 2.4 + seed; q = h * (.22 if i else 0); blob(m, x + cos(t) * q, y + sin(t) * q, z + h * (.42 + .12 * rnd(i, seed) + (.16 if not i else 0)), h * (.19 + .05 * rnd(i, seed + 1)), leaf, seed + i)
def datepalm(m, x, y, z, h, seed=0, n=9):
    a = seed * 2.4; b = h * .1; c = (x + cos(a) * b, y + sin(a) * b, z + h); m.tube([(x, y, z), (x + cos(a) * b * .3, y + sin(a) * b * .3, z + h * .5), c], h * .035, 'wood', 5, r1=h * .024, k=.1)
    for i in range(n):
        q = i * 2.399 + seed; up = .5 - .75 * (i % 3) / 2; L = h * (.46 + .06 * (i % 2)); o = [(c[0] + cos(q) * L * t, c[1] + sin(q) * L * t, c[2] + L * (up * t - .85 * t * t), h * w) for t, w in ((0, .012), (.35, .066), (.7, .052), (1, .004))]
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for sd in (-1, 1): nx, ny = -sin(q) * sd, cos(q) * sd; m.both([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .45), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .45)], 'frond' if i % 3 else 'leaf', k=h * .3)
    for i in range(2): q = i * 3 + seed; blob(m, c[0] + cos(q) * h * .06, c[1] + sin(q) * h * .06, c[2] - h * .1, h * .035, '#a8571f', i, 5)
def folk(m, x, y, z, c=0, h=.085, turn=0, load=None):
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.016, .035), (.018, .058), (.006, .066)], 6, CLOTHES[c % 7], k=.1); m.lathe(0, 0, .063, [(.007, 0), (.011, .012), (0, .024)], 6, ['#33231b', '#e9dcc0', '#33231b', '#9b3b32'][c % 4], k=.1); m.box(0, -.0085, .069, .011, .005, .011, '#a9744c')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTHES[c % 7], 4)
        if load == 'jar': pot(m, 0, 0, .086, .04)
        if load == 'staff': m.tube([(.024, -.014, 0), (.022, -.012, .09)], .0025, 'timber', 3)
def volute(m, x, y, z, h, r, mat='honeysmall', seg=10):  # the square pier with two curls, facing the viewer
    m.box(x, y, z, r * 2.2, r * 2, h - r * 2.2, mat, k=.2); t = z + h - r * 2.3; m.box(x, y, t, r * 2.5, r * 2.1, r * .25, mat, k=.1); m.prism([(x - r * .55, y - r), (x + r * .55, y - r), (x + r * .55, y + r), (x - r * .55, y + r)], t + r * .25, r * 1.5, mat, k=.1)
    for s in (-1, 1):
        with m.at(x + s * r * 1.15, y - r * 1.0, t + r * 1.15, 0, 1, pi / 2): m.lathe(0, 0, 0, [(r * .9, -r * 2), (r * .9, 0), (r * .5, -r * .12), (0, r * .15)], seg, mat, k=.1)
    m.box(x, y, z + h - r * .5, r * 4.3, r * 2.2, r * .5, mat, k=.1)
def shade(m, x, y, z, w, d, h, cloth='red', turn=0):  # an awning of one sagging cloth on four poles
    with m.at(x, y, z, turn):
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * w * .46, b * d * .46, 0), (a * w * .46, b * d * .46, h)], .004, 'timber', 3)
        for i in range(3): X = [(q / 3 - .5) * w for q in (i, i + 1)]; Z = [h + .004 - .014 * (q in (1, 2)) for q in (i, i + 1)]; m.both([(X[0], -d / 2, Z[0]), (X[1], -d / 2, Z[1]), (X[1], d / 2, Z[1]), (X[0], d / 2, Z[0])], cloth, k=.2)
def turret(m, x, y, z, w, d, h, foot='field', wall='lime', turn=0):  # a small plain tower with a low wall round its roof
    with m.at(x, y, z, turn): m.box(0, 0, 0, w, d, h * .35, foot, k=.3); m.box(0, 0, h * .35 - .002, w * .95, d * .95, h * .65, wall, 'roof', k=.3); parapet(m, w * .98, d * .98, h - .001, wall, .009, .015); m.box(0, -d * .475, h * .62, .012, .004, .022, DARK, k=.1)
def town(*a, **k):  # packed(), with the lighter jars on its roofs
    was, win, aw = parts.jar, parts.windows, parts.awning; parts.jar = pot; parts.awning = shade; parts.windows = lambda m, *q, **w: (m.M[-1].to_3x3() @ Vector((0, 1, 0))).y > .5 and win(m, *q, **w)  # none at the back, where nobody looks
    try: return packed(*a, **k)
    finally: parts.jar, parts.windows, parts.awning = was, win, aw

def lachish():
    """Lachish about 2,750 years ago: a steep square-shouldered mound with a wall halfway down and another at the top, a bent ramp to an outer bastion, the largest gate in Judah, and the palace-fort on its great podium"""
    m = Model('lachish'); m.smooth = 32; T1, T = .20, .43
    top = soft(.69, .54, 32, 5.5, 0, .05, .02, 2); mid = soft(.88, .72, 36, 5, 0, .03, .03, 4); W = inset(top, .042); V = inset(mid, .03)
    wl = (.50, .41); shaft = quad(*wl, .085, .085)
    tell(m, mid, T1, .15, 'tell', 'tell', seed=4, n=84, rows=5, steep=1.25, rough=.04)
    with m.at(0, 0, T1 - .006): tell(m, top, T - T1 + .006, .105, 'tell', 'court', [shaft], seed=8, n=100, rows=5, steep=1.2, rough=.03)
    gx = -.30; B = (gx - .27, -.90, gx + .27, -.50); bx, by = (B[0] + B[2]) / 2, (B[1] + B[3]) / 2; F = T - .03
    cut = lambda P, x0, x1: [i for i in range(len(P)) if P[i][1] < 0 and P[(i + 1) % len(P)][1] < 0 and x0 < (P[i][0] + P[(i + 1) % len(P)][0]) / 2 < x1]
    g1 = cut(V, B[0], B[2] + .10); wall(m, V, T1, .085, .045, 'fieldbig', 'field', towers=[i for i in range(1, 36, 6) if i not in g1 and i - 1 not in g1], tw=.085, th=1.15, gap=g1, step=.075)
    g2 = cut(W, gx - .17, gx + .17); wall(m, W, T, .10, .05, 'field', 'mudpale', towers=[i for i in range(0, 32, 3) if i not in g2 and i - 1 not in g2], tw=.105, gap=g2, step=.07)
    # the bastion: a great block of masonry standing out from the slope, with a yard on it where the way in turns
    m.prism([(B[0] - .02, B[1] - .03), (B[2] + .02, B[1] - .03), (B[2] + .02, B[3]), (B[0] - .02, B[3])], -.01, .10, 'fieldbig', k=.35, taper=.985); m.box(bx, by, .08, B[2] - B[0], B[3] - B[1], F - .08, 'fieldbig', 'pave', k=.35)
    bw = [(B[0] + .029, B[3] + .0), (B[0] + .029, B[1] + .029), (B[2] - .029, B[1] + .029), (B[2] - .029, B[1] + .08)]; wall(m, bw, F, .095, .04, 'field', 'mudpale', closed=False, step=.07)
    for x, y in ((B[0] + .03, B[1] + .03), (gx, B[1] + .02), (B[2] - .03, B[1] + .035)): tower(m, x, y, F - .03, .12, .12, .18, 'field', 'mudpale')
    oy = B[1] + .17  # the outer gate, facing the head of the ramp
    with m.at(B[2] - .03, oy, F, pi / 2): m.slab(rect(-.085, 0, .085, .155), [rarch(.085, .065)], .05, 'honey', k=.25); merlons(m, -.08, .08, .02, .155, 4, .024, .022, .016, 'mudpale')
    tower(m, B[2] - .03, oy + .13, F - .03, .12, .11, .18, 'field', 'mudpale')
    road(m, [(.86, -.965, .0), (.60, -.965, .10), (.34, -.93, .22), (.12, -.80, .345), (B[2] - .02, oy - .002, F + .004)], .125, 'pave', 'fieldbig', -.01, .022)
    gate6(m, gx, -.335, T, .40, .28, .15, 0, drop=.05)
    for q in (-1, 1):  # the gate's outer sides, and the wall brought up to them
        m.box(gx + q * .206, -.335, T - .01, .036, .29, .135, 'honey', 'roof', k=.25); e = W[g2[0]] if q < 0 else W[(g2[-1] + 1) % len(W)]; slant(m, (*e, T), (gx + q * .20, -.455, T), .05, .10, 'mudpale', 'roof')
    # the palace-fort on its podium
    px, py, pw, pd, P = .07, .14, .44, .38, .105; z = T + P
    m.box(px, py, T, pw + .03, pd + .03, .03, 'fieldbig', k=.3); m.box(px, py, T + .028, pw, pd, P - .028, 'honeybig', 'pave', k=.28, taper=.985)
    for (x, y, w, d, h, r) in ((0, .135, .42, .09, .155, 'roofpale'), (-.165, -.01, .09, .20, .125, 'roof'), (.165, -.01, .09, .20, .125, 'roofpale'), (-.125, -.145, .17, .07, .105, 'roof'), (.125, -.145, .17, .07, .105, 'roofpale')):
        m.box(px + x, py + y, z, w, d, h, 'lime', r, k=.28); m.box(px + x, py + y, z - .001, w * 1.012, d * 1.02, h * .36, 'honey', k=.25); crown(m, px + x, py + y, z + h, w, d, 'lime', .07, .02, .013)
        if y < 0: windows(m, px + x - w * .42, px + x + w * .42, py + y - d / 2 - .001, z + h * .52, 2 if w < .1 else 4, .016, .028)
    for s in (-1, 1):
        for q in (-1, 1): tower(m, px + s * .185, py + q * .155, z - .01, .085, .085, .215 if q > 0 else .175, 'honey', 'lime')
    house(m, px - .03, py + .135, z + .155, .17, .075, .075, 'lime', 0, 7, foot='honey', upper=False, things=False); windows(m, px - .13, px + .13, py + .089, z + .085, 5, .018, .034)
    for s in (-1, 1): volute(m, px + s * .030, py - .172, z, .10, .0125)
    m.box(px, py - .168, z + .10, .11, .034, .018, 'timber', k=.2); m.box(px, py - .135, z, .05, .01, .085, DARK, k=.1); datepalm(m, px - .05, py + .02, z, .13, 2); datepalm(m, px + .06, py - .03, z, .11, 5); basin(m, px, py + .03, z, .08, .05, .012)
    stair(m, px, py - pd / 2 - .125, T, .115, .13, P, 8, 'honeysmall'); [m.box(px + s * .068, py - pd / 2 - .06, T, .02, .13, P * .7, 'honey', k=.2) for s in (-1, 1)]
    # the palace yard with its storehouses
    for s in (-1, 1): m.box(.43, py + s * .19, T, .25, .018, .05, 'field', 'mudwash', k=.25)
    m.box(.55, py, T, .018, .38, .05, 'field', 'mudwash', k=.25); m.box(.43, py, T, .24, .37, .006, 'pave', k=.3); stores(m, .485, py + .0, T + .004, .22, .105, 6, .06, pi / 2, 'field', 'mudpale')
    for i in range(10): pot(m, .325 + (i % 3) * .028, py - .14 + (i // 3) * .03, T + .006, .042, mat=['clay', 'claypale'][i % 3 == 0])
    beast(m, .35, py + .05, T + .006, 'donkey', 1.9, .6, 1, 'claypale'); beast(m, .36, py + .13, T + .006, 'donkey', .3, .6, 2, 'linen')
    for i in range(2): stables(m, .345, -.335 + i * .118, T, .40, .104, .066, 0, 8)
    # the deep well in its corner of the wall
    pit(m, shaft, T, .24, 'limecrag', 'pool', k=.2)
    for q in range(4): m.box(wl[0] + [0, .055, 0, -.055][q], wl[1] + [-.055, 0, .055, 0][q], T, .13 if q % 2 == 0 else .024, .024 if q % 2 == 0 else .086, .026, 'honeysmall', k=.15)
    for s in (-1, 1): m.tube([(wl[0] + s * .058, wl[1], T), (wl[0] + s * .05, wl[1], T + .12)], .006, 'timber', 5)
    m.tube([(wl[0] - .07, wl[1], T + .115), (wl[0] + .07, wl[1], T + .115)], .006, 'timber', 5); m.tube([(wl[0], wl[1], T + .115), (wl[0], wl[1], T - .05)], .002, '#efe6d2', 3)
    solid = [quad(px, py - .05, pw + .05, pd + .15), quad(gx, -.34, .46, .36), quad(.43, py, .28, .42), quad(.345, -.28, .43, .26), quad(px, -.16, .16, .2)]
    town(m, inset(W, .032), T, .09, .009, 5, (.05, .09), turn=.03, solid=solid, keep=[(*wl, .07)], lanes=.4, most=60)
    for i, (x, y) in enumerate(((-.97, -.30), (-.99, .18), (-.90, .62), (.10, .95), (.66, .84), (1.0, .36), (1.01, -.24), (.94, -.66), (.20, -1.02), (-.80, -.78))): tree(m, x, y, .0, .16, i, 'almond' if i % 3 == 1 else 'olive')
    for i, (x, y, q, l) in enumerate(((.70, -.96, .06, 'jar'), (.46, -.95, .17, None), (.20, -.86, .30, 'staff'), (gx + .08, -.68, F, None), (gx, -.72, F, 'staff'), (gx - .1, -.70, F, 'jar'), (gx, -.10, T, None), (px + .1, py - .30, T, 'jar'), (px - .02, py - .24, T + .035, None), (.42, .40, T, 'jar'), (.44, .34, T, None), (px + .09, py - .04, z, None))): folk(m, x, y, q + .002, i, .055, i * 1.3, l)
    beast(m, .31, -.915, .235, 'donkey', 2.8, .6, 1, 'claypale'); return m, 2048

def ramatrahel():
    """Ramat Rahel about 2,600 years ago: the royal palace of cut stone with curling capitals and a window of little columns, and beside it the watered garden, whose plaster still held the pollen of its trees"""
    m = Model('ramatrahel'); m.smooth = 32; T = .15; X, Y, WW, D = -.33, .17, .80, .62; F = Y - D / 2
    tell(m, soft(.86, .66, 26, 3, 0, 0, .05, 3), T, .22, 'tell', 'court', seed=6, n=60, rows=5, steep=1.5)
    m.box(X, Y, T, WW + .03, D + .03, .018, 'honey', 'pave', k=.3); z = T + .016
    wings = ((X, Y + D / 2 - .08, WW, .16, .20, 'roofpale'), (X - WW / 2 + .07, Y - .02, .14, D - .28, .15, 'roof'), (X + WW / 2 - .07, Y - .02, .14, D - .28, .16, 'roofpale'), (X - .255, F + .065, .29, .13, .15, 'roof'), (X + .255, F + .065, .29, .13, .15, 'roofpale'))
    for i, (x, y, w, d, h, r) in enumerate(wings):
        m.box(x, y, z, w, d, h, 'honeybig', r, k=.34); m.box(x, y, z + h - .018, w * 1.012, d * 1.02, .012, 'honeysmall', k=.2)
        with m.at(x, y, 0): parapet(m, w, d, z + h - .001, 'honeysmall', .018, .026)
        if i > 2: windows(m, x - w * .40, x + w * .40, y - d / 2 - .001, z + .065, 3, .026, .05)
    windows(m, X - .22, X + .22, Y + D / 2 - .161, z + .07, 5, .026, .05)
    # the gateway, and over it the royal window with its row of little columns
    m.box(X, F + .09, z, .22, .08, .15, 'honeybig', k=.3); m.box(X, F + .049, z, .085, .006, .115, DARK, k=.1)
    for s in (-1, 1): volute(m, X + s * .070, F - .002, z, .165, .022, seg=14)
    m.box(X, F + .03, z + .165, .26, .10, .022, 'timber', k=.2); u = z + .186
    with m.at(X, F - .005, u):
        m.slab(rect(-.18, 0, .18, .145), [rect(-.135, .022, .135, .112)], .03, 'lime', k=.3, back=DARK); m.box(0, .085, 0, .36, .11, .145, 'lime', 'roofpale', k=.3); m.box(0, .07, .143, .38, .15, .014, 'honeysmall', k=.2); merlons(m, -.18, .18, .005, .156, 7, .030, .024, .018, 'lime'); m.box(0, .006, .018, .285, .03, .010, 'honeysmall', k=.1)
        for i in range(6): volute(m, -.110 + i * .044, .012, .026, .078, .0068, seg=6)
        m.box(0, .008, .102, .285, .026, .010, '#9b3b32', k=.1)
    stair(m, X, F - .075, T - .002, .24, .07, .018, 3, 'honeysmall')
    tower(m, X + WW / 2 - .06, Y + D / 2 - .09, z, .19, .19, .36, 'honeybig', 'lime'); windows(m, X + WW / 2 - .12, X + WW / 2, Y + D / 2 - .19, z + .25, 2, .026, .05)
    house(m, X - .24, Y + D / 2 - .075, z + .199, .24, .11, .10, 'lime', 0, 7, foot='honey', upper=False, things=False); shade(m, X + .02, Y + D / 2 - .08, z + .20, .17, .11, .07, 'red')
    for i in range(5): m.box(X - .20 + i * .10, Y + D / 2 - .215, z, .024, .024, .12, 'honeysmall', k=.15)
    m.box(X, Y + D / 2 - .195, z + .12, .48, .075, .012, 'timber', 'roof', k=.25); basin(m, X, Y - .02, z, .15, .10, .016); datepalm(m, X - .16, Y - .05, z, .20, 2, 7); datepalm(m, X + .16, Y - .03, z, .18, 5, 7)
    for i in range(8): pot(m, X - .245 + (i % 2) * .032, Y - .13 + (i // 2) * .034, z, .052, mat=['clay', 'claypale'][i % 3 == 0])
    # the garden: beds held by low walls, a plastered pool, runnels, and trees from far away
    gx, gy, gw, gd = .44, -.03, .68, 1.02; g = T + .004
    for (x, y, w, d) in ((.79, .04, .022, .90), (.45, .50, .68, .022), (.62, -.415, .34, .022)): m.box(x, y, T - .01, w, d, .05, 'field', 'honeysmall', k=.25)
    beds = [(.245, .37, .20, .20), (.63, .37, .28, .20), (.245, .09, .20, .24), (.655, .09, .22, .24), (.245, -.21, .20, .22), (.655, -.23, .22, .26)]
    for i, (x, y, w, d) in enumerate(beds): m.box(x, y, g, w, d, .018, 'honeysmall', 'turf', k=.25); m.box(x, y, g + .016, w - .025, d - .025, .006, 'turf' if i % 2 else 'redearth', k=.5)
    m.box(.445, .08, g, .14, .30, .010, 'honeysmall', 'lime', k=.25); basin(m, .445, .08, g + .008, .125, .26, .022); basin(m, .445, .385, g, .085, .11, .05); basin(m, .445, -.24, g, .12, .12, .02)
    for a, b in (((.445, .33), (.445, .21)), ((.445, -.05), (.445, -.18)), ((.51, -.085), (.77, -.085)), ((.38, -.085), (.14, -.085)), ((.51, .235), (.77, .235)), ((.38, .235), (.14, .235)), ((.445, -.30), (.445, -.50))): runnel(m, a, b, g + .002)
    b = g + .02
    for x, y, h, s in ((.19, .43, .26, 1), (.30, .43, .22, 2), (.55, .43, .24, 3), (.72, .43, .26, 4), (.73, -.14, .23, 6), (.73, -.33, .25, 8)): datepalm(m, x, y, b, h, s, 7)
    for x, y, s, c, l in ((.19, .145, 1, '#c8402a', 'oak'), (.30, .145, 2, '#e0b030', 'fig'), (.19, .035, 3, '#e0b030', 'fig'), (.30, .035, 4, '#c8402a', 'oak'), (.59, .14, 5, '#c8402a', 'oak'), (.72, .14, 6, '#e0b030', 'fig'), (.59, .04, 7, '#e0b030', 'fig'), (.72, .04, 8, '#c8402a', 'oak')): fruit(m, x, y, b, .15, s, c, l)
    for x, y, s in ((.19, -.16, 1), (.30, -.16, 2), (.60, -.18, 3)): tree(m, x, y, b, .17, s, 'almond')
    vrows(m, .245, -.26, b, .17, .10, 2, 0, 3, 5); fig(m, .61, -.32, b, .14, 4); [blob(m, .54 + .05 * i, .31, b, .022, ['almond', 'flax', 'anemone'][i % 3], i) for i in range(5)]; [blob(m, .165 + .04 * i, .31, b, .02, ['anemone', 'almond', 'flax'][i % 3], i) for i in range(5)]
    # the forecourt and the road up
    m.box(X, -.27, T - .002, .50, .24, .008, 'pave', k=.3); road(m, [(X - .05, -.96, .002), (X - .03, -.82, .075), (X, -.655, T + .006), (X, -.40, T + .007)], .15, 'pave', 'terrace', -.01, .02)
    for s in (-1, 1): [m.cypress(X + s * (.14 + .0 * i), -.28 - .13 * i, T, .17, i) for i in range(2)]; fruit(m, X + s * .29, -.30, T, .15, s + 2, '#c8402a'); datepalm(m, X + s * .31, -.45, T, .2, s + 4, 7)
    for i, (x, y, q, l) in enumerate(((X, -.24, T + .006, None), (X + .05, -.36, T + .006, 'jar'), (X - .05, -.78, .085, 'staff'), (X + .06, -.02, z, None), (X - .08, .0, z, 'jar'), (.38, -.15, g, None), (.50, -.12, g, 'jar'), (.37, .30, g, None), (.52, .28, g, None), (X + .09, -.26, T + .006, None))): folk(m, x, y, q + .002, i + 1, .07, i * 1.3, l)
    for i in range(5): fruit(m, -.02 + i * .125, -.50 + .012 * (i % 2), T - .002, .13, i, '#e0b030' if i % 2 else '#c8402a', 'fig' if i % 2 else 'oak')
    m.box(.23, -.50, T - .004, .62, .10, .010, 'honeysmall', 'turf', k=.25); beast(m, X + .16, -.52, T, 'donkey', 2.9, .8, 1, 'claypale'); pot(m, X + .30, -.56, T, .06); pot(m, X + .335, -.57, T, .055, 0, 'claypale'); folk(m, X + .25, -.54, T, 4, .07, 1); vrows(m, -.66, -.38, T - .002, .26, .20, 4, 0, 5, 6)
    for i, (x, y) in enumerate(((-1.0, -.1), (-.96, .35), (-.62, .84), (.0, .88), (.6, .82), (1.0, .3), (1.02, -.25), (.72, -.72), (.3, -.84), (-.75, -.72))): tree(m, x, y, 0, .18, i, 'olive', 4)
    return m, 1024

def pick(m, x, y, z, c=0, h=.14, turn=0, basket=True):
    person(m, x, y, z, c, h, turn)
    if basket:
        with m.at(x, y, z, turn): m.lathe(.05, -.035, 0, [(.022, 0), (.032, .03), (.026, .031), (0, .028)], 8, 'thatch', k=.1); m.bush(.05, -.035, .024, .022, 'wine', 1, seg=6, sq=.6)
def stock(m, x, y, z, r=.055, seed=0, fruitful=True):  # one vine, staked, with its grapes
    m.tube([(x, y, z), (x + .006, y, z + r * .9)], r * .1, 'timber', 4); a = seed * 1.9; [blob(m, x + q * cos(a) * r * .38, y + q * sin(a) * r * .22, z + r * (.42 + .22 * (q > 0)), r * (.80 + .16 * rnd(seed, q + 9)), 'vine' if (seed + q) % 5 else 'oak', seed + q, 6, .8) for q in (-1, 1)]
    if fruitful:
        for i in range(2): a = -1.57 + (i - .5) * 1.3 + .3 * (rnd(seed, i) - .5); m.lathe(x + cos(a) * r * 1.02, y + sin(a) * r * 1.02, z + r * (.42 + .3 * rnd(seed, i + 4)), [(0, 0), (r * .27, r * .40), (r * .2, r * .62), (0, r * .70)], 5, '#6f2a72', k=.1)

def vineyard():
    """A vineyard in the hills of Judah at the grape harvest: stone terraces, the round watchtower and the keeper's booth, and the press cut in the rock, where the grapes are trodden"""
    m = Model('vineyard'); m.smooth = 35; G = .05
    tell(m, oval(.90, .74, 26, 0, 0, .0, .10, 5), G, .12, 'tell', 'earth', seed=3, n=60, rows=3, steep=1.5)
    P = [oval(.78 - .17 * i, .56 - .115 * i, 30, .1, .09 + .035 * i, .12 + .085 * i, .05, i + 2) for i in range(4)]; z = G; S = .088
    for i, p in enumerate(P):
        terrace(m, p, z - .004, S, 'redearth', 'terrace', .4); z += S; q = inset(p, .015)
        for j in range(len(q)): a, b = q[j], q[(j + 1) % len(q)]; a[1] < .2 and m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z - .002, math.hypot(a[0] - b[0], a[1] - b[1]) * .9, .03, .014 + .012 * rnd(j, i), 'terrace', k=.2, turn=math.atan2(b[1] - a[1], b[0] - a[0]))
        r = inset(p, .085); L = len(r); n = [21, 17, 12, 8][i]
        for j in range(n):
            a = (pi * .93 + j * pi * 1.14 / (n - 1)) / (2 * pi) * L - .1 * L / (2 * pi); k = int(a) % L; t = a % 1; x = r[k][0] + (r[(k + 1) % L][0] - r[k][0]) * t; y = r[k][1] + (r[(k + 1) % L][1] - r[k][1]) * t
            if any(math.hypot(x - u, y - v) < w for u, v, w in ((-.28, .30, .17), (-.43, -.19, .13), (-.35, -.05, .10), (-.17, -.33, .07), (-.27, .08, .09))): continue
            stock(m, x, y, z, .056, j + i * 30, (i + j) % 3 != 0)
    top = z
    # the watchtower, of stones cleared from the field
    tx, ty, tz = -.28, .33, G + S * 2 - .01; H = .50
    m.lathe(tx, ty, tz, [(.150, 0), (.135, H * .45), (.118, H), (.126, H + .012), (.126, H + .05), (.098, H + .05), (.098, H + .01), (0, H + .01)], 18, 'field', k=.3); m.box(tx + .02, ty - .136, tz + S - .005, .062, .03, .115, DARK, k=.1); m.box(tx + .02, ty - .142, tz + S + .11, .10, .035, .018, 'timber', k=.2); m.box(tx - .03, ty - .121, tz + .33, .026, .02, .045, DARK, k=.1); m.box(tx + .065, ty - .108, tz + .36, .022, .02, .04, DARK, k=.1)
    for a in range(4): t = a * pi / 2 + .78; m.tube([(tx + cos(t) * .09, ty + sin(t) * .09, tz + H), (tx + cos(t) * .09, ty + sin(t) * .09, tz + H + .15)], .007, 'timber', 5)
    m.box(tx, ty, tz + H + .145, .21, .20, .014, 'thatch', k=.2, turn=.1); [blob(m, tx - .066 + (i % 3) * .066, ty - .055 + (i // 3) * .11, tz + H + .150, .050, ['reeds', 'vine', 'oak'][i % 3], i, 6, .4) for i in range(6)]; person(m, tx + .03, ty - .05, tz + H + .012, 3, .12, 0, 'staff')
    for i in range(11): a = -2.9 - i * .17; r = .17 - i * .002; m.box(tx + cos(a) * r, ty + sin(a) * r, tz, .075, .045, .05 + i * .032, 'field', 'honeysmall', k=.25, turn=a)
    # steps up through the terraces
    for i, (x, y) in enumerate(((-.20, -.485), (-.385, -.115), (-.29, .0))): stair(m, x, y - .02, G + S * i - .004, .085, .11 if i else .13, S, 4, 'honeysmall', -.55 if i else -.22)
    # the press: a treading floor and two vats cut in a shelf of rock
    with m.at(-.50, -.53, 0, .10):
        R = [(-.27, -.17), (-.10, -.215), (.14, -.19), (.30, -.10), (.29, .12), (.08, .21), (-.27, .22), (-.33, .03)]; fl = quad(-.09, .02, .28, .26); v1 = quad(.145, .05, .10, .10); v2 = circle(.16, -.085, .062, 12); h = .115; n = len(R); low = [(x * 1.13, y * 1.13) for x, y in R]
        for i in range(n): j = (i + 1) % n; m.face([(*low[i], .02), (*low[j], .02), (*R[j], h), (*R[i], h)], 'limecrag', k=.4)
        deck(m, R, h, 'chalk', [fl, v1, v2]); pit(m, fl, h, .030, 'chalk', 'wine'); pit(m, v1, h, .05, 'chalk', 'wine'); pit(m, v2, h, .035, 'chalk', 'wine'); m.box(.073, .05, h - .02, .05, .022, .012, 'wine', k=.1); m.box(.15, -.012, h - .02, .02, .05, .012, 'wine', k=.1)
        for s in (-1, 1): m.tube([(-.09 + s * .17, .03, h), (-.09 + s * .165, .03, h + .26)], .010, 'timber', 6)
        m.tube([(-.28, .03, h + .25), (.10, .03, h + .25)], .009, 'timber', 6)
        for i, (x, y, c) in enumerate(((-.17, .03, 1), (-.085, .0, 3), (.0, .04, 5), (-.13, -.06, 0))):
            folk(m, x, y, h - .028, c, .15, (i - 1) * .4); i < 3 and m.tube([(x + .02, y - .02, h + .07), (x + .01, .03, h + .25)], .003, '#efe6d2', 4)
        for i in range(9): a = i * 2.4; m.bush(-.09 + cos(a) * .10, .02 + sin(a) * .095, h - .032, .020, '#7a2a5a', i, seg=5, sq=.5)
        for i in range(4): pot(m, .245 + .01 * i, -.20 - .0 * i + (i - 1.5) * .055 + .05, .05 if i < 1 else h - .002, .10, mat=['clay', 'claypale'][i % 2])
        person(m, .235, .10, h, 2, .14, -1.2, 'jar')
    # the keeper's booth of green branches
    with m.at(.52, -.50, G, -.15):
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * .14, b * .10, 0), (a * .135, b * .095, .19)], .009, 'timber', 5)
        m.box(0, 0, .185, .32, .24, .016, 'thatch', k=.2)
        for i in range(10): m.bush(-.13 + (i % 5) * .065, -.06 + (i // 5) * .12, .19, .052, ['oak', 'reeds', 'vine'][i % 3], i, seg=6, sq=.45)
        m.both([(-.14, .10, 0), (.14, .10, 0), (.14, .10, .15), (-.14, .10, .15)], 'linen', k=.3); m.box(-.02, .02, 0, .20, .12, .008, 'red', k=.2); person(m, -.04, .0, .006, 1, .12, .3); pot(m, .09, .03, .004, .08); m.lathe(.04, -.03, .008, [(.02, 0), (.03, .014), (0, .012)], 8, 'clay', k=.1); m.bush(.04, -.03, .016, .018, '#5a1f4a', 1, seg=6, sq=.5)
    beast(m, .16, -.60, G, 'donkey', .25, 1.55, 1, 'thatch'); person(m, .28, -.65, G, 0, .14, -.6, 'staff')
    for i in range(4): x, y = -.06 + i * .07, -.69 + .02 * (i % 2); m.lathe(x, y, G, [(.03, 0), (.042, .04), (.034, .041), (0, .036)], 9, 'thatch', k=.1); m.bush(x, y, G + .032, .030, '#5a1f4a' if i % 2 else 'vine', i, seg=7, sq=.6)
    for i, (x, y, k) in enumerate(((.62, -.17, 0), (-.02, -.52, 0), (.30, -.245, 1), (.02, -.20, 1), (.56, .05, 1), (.17, -.045, 2), (.42, .07, 2), (.23, .17, 3))): pick(m, x, y, G + S * (k + 1) - .002 if k else (G + S if i != 1 else G), i, .13, [.5, 0, -.4, .9, -.7, .2, -.5, 0][i])
    fig(m, .78, -.22, G * .6, .24, 2); tree(m, .36, .56, top - S * 2, .26, 3, 'oak'); tree(m, -.80, .12, G * .6, .28, 1); tree(m, -.70, .46, G * .6, .26, 4); tree(m, .80, .42, G * .5, .26, 6); rocks(m, .86, -.02, 0, .07, 4, 'limecrag', 1); rocks(m, -.88, -.25, 0, .07, 4, 'limecrag', 3)
    return m, 1024

def scrolljar(m, x, y, z, h=.15, lid=True, mat='claypale', seed=0):  # the tall straight jar of the caves, with its bowl-shaped lid
    with m.at(x, y, z, seed, h / .15):
        m.lathe(0, 0, 0, [(.022, 0), (.034, .012), (.037, .05), (.036, .100), (.026, .116), (.025, .126), (.018, .126)], 10, mat, k=.15)
        if lid: m.lathe(0, 0, .122, [(.033, 0), (.034, .005), (.022, .018), (.010, .024), (.009, .030), (0, .031)], 10, 'clay', k=.1)
        else:
            m.lathe(0, 0, .118, [(.024, 0), (0, .001)], 10, DARK)
            for i in range(3): a = i * 2.1; m.tube([(cos(a) * .009, sin(a) * .009, .08), (cos(a) * .014, sin(a) * .014, .158 - .008 * i)], .0075, ['#efe2c0', '#d9c08c', '#e9dcc0'][i], 7)

def scrollcaves():
    """The cliffs above the Dead Sea where the scrolls were found: cave mouths in the pale marl, one cut open to show the tall lidded jars, and the small settlement with its stepped cisterns on the terrace below"""
    m = Model('scrollcaves'); m.smooth = 38; T = .10
    pool1 = quad(-.16, -.50, .22, .13); pool2 = quad(.36, -.33, .12, .16); pool3 = circle(-.52, -.30, .07, 16)
    tell(m, [(-.92, -.42), (-.70, -.60), (-.35, -.72), (.05, -.70), (.40, -.74), (.72, -.58), (.93, -.34), (.95, .2), (.85, .56), (.3, .68), (-.4, .68), (-.9, .54), (-.98, .1)], T, .13, 'tellbare', 'dust', [pool1, pool2, pool3], seed=7, n=90, rows=4, steep=1.9, rough=.05)
    top = [(-.84, .16), (-.70, .03), (-.56, .08), (-.46, .20), (-.34, .18), (-.20, .02), (.04, -.02), (.22, .03), (.33, .20), (.44, .22), (.52, .08), (.66, .02), (.80, .10), (.90, .30), (.78, .52), (.3, .60), (-.4, .60), (-.86, .48)]
    holes = [(-.66, .33, .15, .13), (.62, .36, .15, .13), (.66, .14, .12, .11), (-.40, .30, .12, .11), (.385, .42, .12, .11), (-.60, .12, .11, .10)]; big = (-.02, .13, .46, .30)
    sk = lambda x, y, z: y < .45 and any(z > b - .005 and (abs(x - a) / (w * .64)) ** 2.4 + (max(0, z - b) / (h * 1.10)) ** 2.4 < 1 for a, b, w, h in holes + [big])
    with m.at(0, 0, T - .01): f = crag(m, top, .60, .13, 'chalk', 'tellbare', 'chalk', 4, 11, 112, .22, .055, sk, c=(0, .42), flute=7)
    z0 = T - .01
    for i, (a, b, w, h) in enumerate(holes): y, t = spot(f, a, b + h * .4); mouth(m, a, y, z0 + b, w, h, .14, t * .6, 'chalk', 'darkrock', i, .05, .025)
    y, t = spot(f, big[0], big[1] + .1); y -= .01; bz = z0 + big[1]; mouth(m, big[0], y, bz, big[2], big[3], .27, 0, 'chalk', 'limecrag', 9, .42, .05, 17, 'limecrag', 'dust', 'lime', 1.42)
    for i, (x, q, l) in enumerate(((-.155, .12, 1), (-.085, .15, 1), (-.01, .16, 1), (.065, .15, 0), (.135, .12, 1), (-.12, .055, 1), (-.045, .07, 0), (.10, .06, 1))): scrolljar(m, big[0] + x, y + q, bz + .004, .145 + .012 * (i % 3), l, ['claypale', '#d8b98c'][i % 2], i)
    with m.at(big[0] + .03, y + .045, bz + .01, .3, 1, pi / 2, 0): m.lathe(0, 0, -.04, [(.030, 0), (.034, .05), (.032, .09), (0, .09)], 10, 'clay', k=.1)  # one lies fallen
    folk(m, big[0] + .175, y + .03, bz + .004, 1, .12, .6); m.box(big[0], y - .03, T - .01, .66, .19, big[1] + .01, 'chalk', 'dust', k=.3, taper=.94)
    ladder(m, (big[0] - .17, y - .22, T), (big[0] - .15, y - .125, bz + .05)); a, b, w, h = holes[2]; yy, _ = spot(f, a, b); ladder(m, (a + .02, yy - .13, T), (a, yy - .02, z0 + b + .02)); a, b, w, h = holes[0]; yy, _ = spot(f, a, b); ladder(m, (a + .01, yy - .15, T + .02), (a, yy - .02, z0 + b + .02)); a, b, w, h = holes[1]; yy, _ = spot(f, a, b); ladder(m, (a - .07, yy - .04, z0 + .15), (a - .03, yy - .02, z0 + b + .02))
    for i, (x, y, q) in enumerate(((-.60, .30, .10), (-.15, .38, .12), (.25, .44, .09), (.62, .34, .11), (-.38, .48, .08), (.02, .22, .06))): rocks(m, x, y, T + .585, q, 2, 'chalk', i)
    for i in range(9): reeds(m, -.7 + .17 * i, .22 + .26 * rnd(i, 2), T + .588, .05, 5, i, .03)
    ibex(m, .30, .30, T + .588, 2.6, 1.3); ibex(m, .42, .38, T + .588, .4, 1.1); beast(m, -.42, .32, T + .588, 'goat', .6, 1.1, 1)
    # the settlement: a watchtower, long halls round a yard, and stepped pools fed by a channel from the hills
    pit(m, pool1, T, .075, 'lime', 'pool', k=.3); pit(m, pool2, T, .075, 'lime', 'pool', k=.3); pit(m, pool3, T, .05, 'lime', 'pool', k=.3); m.ring(-.52, -.30, T - .003, .07, .018, .02, 16, 'honeysmall', .2)
    for i in range(4): m.box(-.255 + i * .018, -.50, T - .075, .020, .128, .062 - i * .016, 'lime', k=.2); m.box(.36, -.262 - i * .018, T - .075, .118, .020, .062 - i * .016, 'lime', k=.2)
    for x, y, w, d in ((-.16, -.575, .26, .02), (-.16, -.425, .26, .02), (-.28, -.50, .02, .13), (-.04, -.50, .02, .13), (.29, -.33, .02, .20), (.43, -.33, .02, .20), (.36, -.42, .12, .02)): m.box(x, y, T - .002, w, d, .022, 'field', 'lime', k=.25)
    for a, b in (((-.52, -.03), (-.52, -.215)), ((-.45, -.33), (-.22, -.33)), ((-.22, -.33), (-.22, -.42)), ((-.22, -.33), (.28, -.33))): runnel(m, a, b, T, .018)
    tower(m, .12, -.22, T, .13, .13, .20, 'fieldbig', 'mudpale'); house(m, .58, -.42, T, .19, .28, .10, 'mudpale', 0, 3, upper=False); house(m, .10, -.50, T, .20, .12, .10, 'mudwash', 0, 8, upper=True); house(m, -.02, -.235, T, .14, .12, .085, 'mudpale', 0, 5, upper=False); house(m, .26, -.56, T, .10, .15, .08, 'mudwarm', 0, 11, upper=False); house(m, .36, -.16, T, .13, .09, .08, 'mudwash', 0, 15, upper=False)
    house(m, -.40, -.46, T, .15, .13, .085, 'mudwash', .08, 21, upper=False); house(m, -.66, -.40, T, .13, .12, .08, 'mudpale', .15, 24, upper=False); m.lathe(-.36, -.60, T, [(.045, 0), (.045, .03), (.03, .055), (.014, .06), (.012, .045), (0, .045)], 12, 'mudbrick', k=.2)  # the potter's kiln
    for i in range(7): pot(m, -.27 + (i % 4) * .035, -.64 + .035 * (i // 4), T, .06, 0, 'claypale')
    for i, (x, y, l) in enumerate(((-.10, -.37, None), (.22, -.40, 'jar'), (-.33, -.36, 'jar'), (.02, -.61, None), (.44, -.58, None), (.50, -.22, 'staff'), (-.60, -.24, None), (-.06, -.14, None))): folk(m, x, y, T, [1, 5, 1, 3, 5, 1, 0, 1][i], .075, i * 1.4, l)
    for i, (x, y, h) in enumerate(((.70, -.26, .22), (.78, -.38, .18), (-.72, -.22, .22), (-.80, -.33, .17), (-.47, -.57, .17))): datepalm(m, x, y, T - .01, h, i + 1, 7)
    for i in range(8): reeds(m, [-.3, .5, .84, -.82, .02, .3, -.62, .7][i], [-.27, -.63, -.15, -.05, -.66, -.66, -.56, -.56][i], T - .01, .05, 6, i, .03)
    beast(m, .46, -.67, T - .002, 'donkey', .2, .9, 1, 'claypale'); [beast(m, .76, -.12, T, 'goat', i * 1.9, .8, i) for i in range(1)]; return m, 1024

def masada():
    """Masada about 2,000 years ago: a sheer table of rock with Herod's palace stepping down its prow in three tiers, long storerooms, a double wall round the rim, cisterns in the cliff and the winding Snake Path"""
    m = Model('masada'); m.smooth = 36; H = .62; ANG = -.20
    with m.at(0, .06, 0, ANG):
        top = [(-.075, -.56), (.075, -.56), (.17, -.44), (.26, -.24), (.33, .0), (.37, .24), (.33, .48), (.18, .66), (-.02, .74), (-.20, .68), (-.34, .46), (-.37, .20), (-.32, -.04), (-.24, -.26), (-.16, -.44)]
        pool = quad(.17, .34, .13, .09); cist = [circle(-.20, .52, .035, 10), circle(.20, .05, .032, 10)]
        # the prow: two lower shelves of rock standing out from the cliff
        for (y, r, h, s, o) in ((-.90, .165, .30, 3, .12), (-.72, .130, .455, 5, .15)): crag(m, [(r * 1.0 * cos(a), y + r * sin(a)) for a in (i * pi / 7 + .2 for i in range(14))], h, o, 'cliff', 'dust', 'tellbare', s, 7, 36, .4, .022)
        f = crag(m, top, H, .30, 'cliff', 'dust', 'tellbare', 9, 11, 98, .42, .05, holes=[pool] + cist, c=(0, .08), sheer=.14, flute=5)
        # upper tier: rooms round a yard, and a half-round porch at the edge
        m.box(0, -.40, H, .22, .13, .075, 'lime', 'roofpale', k=.3); m.box(0, -.40, H + .058, .23, .14, .010, '#a8433a', k=.2)
        with m.at(0, -.40, H): parapet(m, .22, .13, .078, 'lime'); windows(m, -.10, .10, -.066, .03, 4, .016, .028)
        m.prism([(.085 * cos(a), -.475 + .085 * sin(a)) for a in (pi + i * pi / 10 for i in range(11))], H - .03, .036, 'honeysmall', 'mosaic', k=.25)
        for i in range(7): a = pi + (i + .5) * pi / 7; m.lathe(.074 * cos(a), -.475 + .074 * sin(a), H + .005, [(.009, 0), (.006, .050), (.010, .064)], 6, 'lime', k=.1)
        m.ring(0, -.475, H + .066, .064, .020, .012, 14, 'redtile', .15, pi, 2 * pi); m.prism([(.072 * cos(a), -.475 + .072 * sin(a)) for a in (pi + i * pi / 10 for i in range(11))], H + .066, .008, 'redtile', k=.2)
        # middle tier: a round pavilion in two rings
        z = .455; m.lathe(0, -.72, z - .05, [(.118, 0), (.114, .056), (0, .057)], 22, 'honeysmall', k=.25); m.lathe(0, -.72, z, [(.050, 0), (.050, .070)], 16, '#c9a24a', k=.2)
        for i in range(12): a = i * pi / 6 + .26; m.lathe(.090 * cos(a), -.72 + .090 * sin(a), z + .005, [(.010, 0), (.0068, .056), (.011, .070)], 6, 'lime', k=.1)
        m.lathe(0, -.72, z + .073, [(.104, 0), (.104, .012), (.0, .052)], 22, 'redtile', k=.2)
        # lower tier: a square hall with a walk of columns round it
        z = .30; m.box(0, -.90, z - .06, .25, .22, .068, 'honeysmall', 'mosaic', k=.25); m.box(0, -.89, z, .12, .10, .07, '#a8433a', k=.2); m.box(0, -.89, z - .001, .124, .104, .024, '#d8b45a', k=.2)
        for i in range(6):
            for s in (-1, 1): m.lathe(-.108 + i * .0432, -.90 + s * .094, z + .007, [(.010, 0), (.0068, .056), (.011, .070)], 6, 'lime', k=.1)
        for i in range(1, 4):
            for s in (-1, 1): m.lathe(s * .108, -.994 + i * .047, z + .007, [(.010, 0), (.0068, .056), (.011, .070)], 6, 'lime', k=.1)
        for s in (-1, 1): m.box(0, -.90 + s * .092, z + .077, .25, .036, .014, 'lime', 'redtile', k=.2); m.box(s * .107, -.90, z + .077, .036, .15, .014, 'lime', 'redtile', k=.2)
        m.box(0, -.89, z + .068, .14, .12, .010, 'roofpale', k=.2)
        for (y, z0, z1, t) in ((-.81, .28, .46, .05), (-.61, .44, H + .01, .055)): m.box(.045, y, z0, t, .06, z1 - z0, 'honeysmall', k=.25); [m.box(.045, y - .032, z0 + .035 + .045 * i, .014, .008, .022, DARK, k=.1) for i in range(int((z1 - z0 - .04) / .045))]
        # the double wall round the rim, with rooms between its two skins and towers here and there
        W = inset(top, .030); N = inset(top, .078); n = len(W); skip = (0, n - 1) if area(top) > 0 else (0,)
        for i in range(n):
            if i in (0, 1, n - 1): continue
            a, b = W[i], W[(i + 1) % n]; c, d = N[i], N[(i + 1) % n]; slant(m, (*a, H), (*b, H), .016, .062, 'lime', 'roofpale'); slant(m, (*c, H), (*d, H), .012, .048, 'field', 'lime'); q = max(2, round(math.hypot(b[0] - a[0], b[1] - a[1]) / .066))
            for j in range(q):
                t, t1 = j / q, (j + 1) / q; P = lambda A, B, t: (A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t); u, v = P(a, b, t), P(c, d, t); slant(m, (*u, H), (*v, H), .008, .046, 'field', 'lime')
                if (i * 3 + j) % 3: m.face([(*P(a, b, t), H + .047), (*P(a, b, t1), H + .047), (*P(c, d, t1), H + .050), (*P(c, d, t), H + .050)], ['roof', 'roofpale'][(i + j) % 2], k=.3)
            if i % 2 == 0: turret(m, *((a[0] * .8 + c[0] * .2), (a[1] * .8 + c[1] * .2)), H - .01, .062, .062, .105, 'field', 'lime', math.atan2(b[1] - a[1], b[0] - a[0]))
        m.box(0, -.315, H, .36, .016, .055, 'lime', k=.25)  # the white wall that shut the palace off
        # storerooms, bath house, western palace, gardens, pool
        stores(m, .075, -.19, H, .25, .15, 7, .046, 0, 'field', 'lime', 3); stores(m, .125, -.02, H, .17, .13, 5, .046, 0, 'field', 'lime', 3); house(m, -.12, -.215, H, .09, .11, .062, 'lime', 0, 5, foot='honey', upper=False, things=False); m.lathe(-.12, -.215, H + .062, [(.034, 0), (.030, .018), (.016, .032), (0, .036)], 12, 'roofpale', k=.2)
        px, py = -.19, .12; m.box(px, py, H, .24, .24, .008, 'mosaic', k=.3)
        for (x, y, w, d, h) in ((0, .09, .24, .07, .085), (-.09, -.03, .06, .17, .07), (.095, -.03, .05, .17, .06), (.0, -.10, .13, .04, .055)):
            m.box(px + x, py + y, H, w, d, h, 'lime', 'roofpale', k=.3)
            with m.at(px + x, py + y, H): parapet(m, w, d, h - .001, 'lime', .010, .016)
        windows(m, px - .05, px + .07, py + .054, H + .035, 3, .014, .024); turret(m, px - .085, py + .09, H, .07, .07, .15, 'honey', 'lime'); m.box(px, py - .121, H, .026, .006, .04, DARK, k=.1)
        pit(m, pool, H, .05, 'lime', 'pool', k=.3); m.box(.17, .405, H, .17, .024, .018, 'honeysmall', k=.2); m.box(.17, .278, H, .17, .024, .018, 'honeysmall', k=.2)
        for c in cist: pit(m, c, H, .05, 'lime', 'pool', k=.2)
        m.ring(-.20, .52, H - .002, .035, .012, .016, 10, 'honeysmall', .15); m.ring(.20, .05, H - .002, .032, .012, .016, 10, 'honeysmall', .15)
        crops(m, .03, .33, H, .13, .15, 'barley', 4, 0, .014); crops(m, -.10, .36, H, .10, .11, 'vine', 3, .1, .016); house(m, .02, .55, H, .11, .08, .055, 'mudpale', .1, 8, upper=False, things=False); house(m, .17, .53, H, .09, .07, .05, 'mudwash', -.2, 12, upper=False, things=True); house(m, -.10, .57, H, .08, .07, .05, 'mudpale', .2, 15, upper=False, things=False); house(m, .24, .18, H, .07, .09, .05, 'mudpale', 0, 18, upper=False, things=False)
        datepalm(m, .07, .44, H, .11, 1, 6); datepalm(m, .245, .42, H, .10, 2, 6); datepalm(m, -.05, .22, H, .11, 3, 6); datepalm(m, -.03, .05, H, .10, 4, 6)
        for i, (x, y, l) in enumerate(((-.01, -.28, None), (.03, .10, 'jar'), (.0, .20, None), (.09, .25, 'jar'), (-.03, -.08, 'staff'), (-.05, .46, None), (.11, .44, None), (.02, -.345, None))): folk(m, x, y, H + .002, i, .046, i * 1.3, l)
        for x, y, z, c in ((.05, -.955, .308, 1), (-.02, -.50, H + .006, 0)): folk(m, x, y, z, c, .046, .4)
        # the cisterns: a row of dark mouths in the cliff, with a path to them, and the winding path up the other side
        side = lambda x, y, z: min(((math.hypot(p[0] - x, p[1] - y) + abs(p[2] - z) * 2, p) for p in (f(i / 240, j / 26) for i in range(240) for j in range(27))), key=lambda q: q[0])[1]
        L = [(-.36, -.02), (-.325, -.10), (-.29, -.18), (-.255, -.26), (-.215, -.34)]
        for k, z in ((0, .36), (1, .47)):
            pts = []
            for x, y in L[k:]: p = side(x * 1.12, y * 1.04, z); l = math.hypot(p[0], p[1] - .08); ox, oy = p[0] / l, (p[1] - .08) / l; pts.append((p[0] + ox * .006, p[1] + oy * .006, z)); a = math.atan2(oy, ox) + pi / 2; m.box(p[0] - ox * .004, p[1] - oy * .004, z + .002, .042, .034, .050, 'honeysmall', k=.15, turn=a); m.box(p[0] + ox * .0145, p[1] + oy * .0145, z + .003, .024, .006, .036, DARK, k=.1, turn=a)
            road(m, [(p[0] + (p[0]) * .07, p[1] + (p[1] - .08) * .07, p[2]) for p in pts], .042, 'dust', 'cliff', 0, 0, drop=.03)
        near = lambda x, y, v: min((math.hypot(f(i / 400, v)[0] - x, f(i / 400, v)[1] - y), i / 400) for i in range(400))[1]
        ua, ub = near(.27, -.28, .5), near(.42, .16, .5); K = 6; full = []
        for i in range(K):
            p, q = (ua, ub) if i % 2 else (ub, ua); leg = []
            for t in range(7): t /= 6; u = p + (q - p) * t; v = ((i + t) / K) ** .9; x, y, z = f(u, max(.02, min(1, v))); l = math.hypot(x, y - .08); leg.append((x + x / l * .019, y + (y - .08) / l * .019, max(.004, H * v + .004)))
            road(m, leg, .044, 'sand', 'cliff', 0, 0, drop=.03); full += leg; x, y, z = leg[-1]; m.box(x, y, z - .03, .052, .052, .031, 'terrace', 'sand', k=.2)
        for i in (4, 20, 33): folk(m, *full[i], i, .05, 1, 'jar' if i == 20 else None)
        beast(m, *full[10], 'donkey', 1.0, .55, 1, 'claypale')
    for i, (x, y, r) in enumerate(((-.50, -.46, .09), (.60, -.22, .08), (-.58, .24, .09), (.34, -.84, .08), (-.06, -1.02, .07), (.62, .42, .08), (-.42, .74, .08))): rocks(m, x, y, 0, r, 2, 'cliff', i)
    for i, (x, y) in enumerate(((-.44, -.60), (.54, -.44), (-.62, .0), (.16, -1.02), (.64, .12))): tree(m, x, y, 0, .10, i, 'oak' if i % 2 else 'olive', 4)
    return m, 1024

def engedi():
    """En Gedi: the spring that falls down the desert cliff into green pools, with date palms, ibex on the ledges and the small terraces where balsam was grown"""
    m = Model('engedi'); m.smooth = 38; H = .78
    apron(m, .98, .80, 'dust', 44, 3, .018, .14, 0, .02)
    back = [(-.94, .02), (-.78, -.12), (-.60, -.06), (-.46, .10), (-.30, .16), (-.20, .30), (-.10, .36), (.06, .36), (.17, .30), (.27, .17), (.42, .12), (.55, -.02), (.72, -.10), (.90, .06), (.96, .40), (.70, .72), (.1, .84), (-.6, .76), (-.96, .46)]
    f = crag(m, back, H, .17, 'cliff', 'tellbare', 'tellbare', 6, 12, 116, .25, .075, c=(0, .62), flute=5.5)
    for (x, y, rx, ry, h, s) in ((-.68, .36, .24, .24, .20, 2), (.66, .40, .22, .22, .13, 4), (-.20, .62, .20, .14, .10, 7)):
        with m.at(0, 0, H - .02): crag(m, oval(rx, ry, 14, 0, x, y, .2, s), h, .07, 'cliff', 'tellbare', 'cliff', s, 4, 34, .3, .05)
    # the stream on the height, the long fall, the basin under it, a second fall, and the lower pool
    N = lambda x: spot(f, x, H * .5)[0]; fy = N(-.02) - .055; cx = -.02
    m.prism([(cx - .05, .36), (cx + .05, .36), (cx + .07, .50), (cx + .03, .66), (cx - .05, .66), (cx - .04, .50)], H - .01, .016, 'pool', k=.3)
    pz = .20; pr = oval(.235, .15, 18, 0, cx, fy - .10, .12, 3); m.prism(pr, -.01, pz + .01, 'limecrag', 'limecrag', k=.35); m.prism(inset(pr, .030), pz - .004, .012, 'pool', 'pool', k=.35)
    def fall(x, w, y0, z0, yr, y1, z1, n=10, out=.04):  # a sheet of water: over the lip, then down in folds, pale threads on green
        ys = lambda i: .010 * sin(i * 2.3) + .006 * sin(i * 5.1); rows = [(y0, z0, 1, 0), (yr, z0 - .001, 1, .3)] + [(yr - .012 + (y1 - yr + .012) * (t / 7) ** .6 - out * .3 * sin(pi * min(1, t / 6)), z0 + (z1 - z0) * (t / 7) ** 1.2, 1 + .35 * t / 7, 1) for t in range(1, 8)]
        for (ya, za, ka, fa), (yb, zb, kb, fb) in zip(rows, rows[1:]):
            for i in range(n): a, b = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; m.face([(x + a * kb, yb + ys(i) * fb, zb), (x + b * kb, yb + ys(i + 1) * fb, zb), (x + b * ka, ya + ys(i + 1) * fa, za), (x + a * ka, ya + ys(i) * fa, za)], ['#f6fbf9', '#c9e8e2', '#ffffff', '#b9e2db', '#e2f3ef', '#cfeae5'][(i * 5 + i // 3) % 6], k=.2)
    ry = spot(f, cx, H * .97)[0]; fall(cx, .115, .385, H + .017, ry - .022, fy - .035, pz + .01, 11)
    for i in range(9): a = i * 2.4; blob(m, cx + cos(a) * .07, fy - .05 + sin(a) * .028, pz + .004, .024, '#eef8f5', i, 6, .7)
    ly = fy - .44; lp = oval(.30, .165, 22, 0, cx - .03, ly, .14, 5); m.prism(lp, .0, .026, 'limecrag', 'limecrag', k=.35); m.prism(inset(lp, .026), .012, .022, 'pool', 'pool', k=.35)
    fall(cx - .03, .09, fy - .20, pz + .0135, fy - .262, fy - .30, .034, 8)
    for i in range(6): a = i * 2.4; blob(m, cx - .03 + cos(a) * .05, fy - .31 + sin(a) * .02, .026, .018, '#eef8f5', i, 6, .7)
    sx = cx - .03; road(m, [(sx + .02 + .045 * sin(t * .9), ly - .12 - .052 * t, .0238 - .0006 * t) for t in range(8)], .085, 'pool', 'sand', -.012)
    rocks(m, cx - .20, fy - .22, .0, .08, 4, 'limecrag', 2); rocks(m, cx + .20, fy - .24, .0, .08, 4, 'limecrag', 5); rocks(m, sx - .29, ly + .02, 0, .06, 3, 'limecrag', 7); rocks(m, sx + .29, ly - .05, 0, .06, 3, 'limecrag', 8); rocks(m, sx + .02, ly - .03, .02, .035, 3, 'limecrag', 9)
    # green that hangs wherever the water reaches
    for i in range(26):
        s = -1 if i % 2 else 1; z = .22 + .52 * (i // 2) / 12; x = cx + s * (.085 + .035 * rnd(i, 4) + .03 * (i % 3)); y, _ = spot(f, x, z); blob(m, x, y - .012, z - .02, .030 + .022 * rnd(i, 2), ['oak', 'reeds', 'vine', 'fig'][i % 4], i, 6, .95)
    for i, (a, q) in enumerate(((2.7, 1), (3.3, 1), (.3, 1), (-.25, 1), (3.9, 1), (-.8, 1))): blob(m, cx + cos(a) * .25, fy - .10 + sin(a) * .16, pz - .05, .05, ['oak', 'vine', 'fig'][i % 3], i, 7, .9)
    for i, a in enumerate((2.6, 3.0, 3.5, 3.9, .1, .5, -.4, -.8)): reeds(m, sx + cos(a) * .29, ly + sin(a) * .17, .014, .10, 9, i, .045)
    for i, (x, y, h) in enumerate(((-.42, -.06, .36), (-.36, -.22, .30), (-.50, -.26, .27), (.34, -.04, .36), (.42, -.18, .28), (-.30, -.56, .28), (-.44, -.50, .34), (.24, -.60, .25), (-.60, -.12, .25))): datepalm(m, x, y, .012, h, i + 1, 7 if h < .29 else 8)
    for i, (x, y) in enumerate(((-.37, -.13), (.36, -.13), (-.43, -.33), (-.24, -.64), (.27, -.50), (-.54, -.42), (.40, -.02), (-.50, -.04))): blob(m, x, y, .012, .055, ['oak', 'fig', 'vine'][i % 3], i, 7, .8)
    # balsam on three small terraces, each behind its dry stone wall
    for k in range(3):
        y0 = -.52 + .135 * k; z = .012; h = .035 + .045 * k; w = .44 - .03 * k; bx = .66 - .01 * k; terrace(m, [(bx - w / 2, y0), (bx + w / 2 - .03, y0 + .035), (bx + w / 2, y0 + .30), (bx - w / 2 + .03, y0 + .30)], z, h, 'redearth', 'terrace', .3); m.box(bx, y0 + .022, z + h - .002, w * .9, .018, .012, 'terrace', k=.2, turn=.08)
        for q in range(2):
            for i in range(7 - k): blob(m, bx - w * .40 + i * .058, y0 + .050 + q * .050 + i * .0045, z + h, .023, ['olive', 'vine'][(i + q) % 2], i + q, 6, .95)
    runnel(m, (sx + .28, ly + .09), (.47, ly + .12), .018, .018, 'honeysmall')
    for i, (x, z, c) in enumerate(((-.70, .30, 0), (-.50, .52, 1), (.50, .50, 0), (.76, .42, 1), (-.31, .42, 0))):
        y, t = spot(f, x, z); m.prism(oval(.060, .042, 9, 0, x, y - .010, .3, i), z - .075, .075, 'cliff', 'tellbare', k=.4, taper=1.5); ibex(m, x, y - .035, z, [0, pi, .2, 2.9, .4][i], 1.5, ['#b98a58', '#c79a66'][c])
    ibex(m, -.60, .22, H + .17, .3, 1.7); ibex(m, .30, .26, H - .002, 2.8, 1.5); ibex(m, -.68, -.44, .016, .3, 1.5); ibex(m, -.78, -.34, .016, 1.2, 1.3)
    for i in range(13): a = 2.5 + i * .40; blob(m, sx + cos(a) * (.34 + .03 * (i % 3)), ly + .03 + sin(a) * (.20 + .02 * (i % 2)), .012, .024 + .016 * rnd(i, 3), ['vine', 'reeds', 'oak', 'fig'][i % 4], i, 6, .8)
    for i, (x, y) in enumerate(((-.42, .30), (.36, .42), (.78, .20), (-.02, .74))): tree(m, x, y, H - .01, .13, i, 'oak' if i % 2 else 'olive', 3)
    for i, (x, y, z, l) in enumerate(((.20, -.44, .016, 'jar'), (.56, -.60, .016, None), (.72, -.43, .058, None), (.60, -.29, .10, None), (.13, -.66, .016, 'staff'))): folk(m, x, y, z, i, .12, [0, .6, -.7, .4, -.5][i], l)
    for i in range(3): pot(m, .44 + i * .045, -.63 - .01 * i, .016, .065, 0, ['clay', 'claypale'][i % 2])
    return m, 1024

def bank(m, path, prof, mat='tell', n=40, seed=0, rough=.02, caps=True):  # an earth bank: a profile [(out, height)...] carried along a curve
    L = [0]
    for a, b in zip(path, path[1:]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    def at(u):
        d = u * L[-1]; i = max(j for j in range(len(path) - 1) if L[j] <= d + 1e-9); t = (d - L[i]) / (L[i + 1] - L[i]); g = lambda j: Vector((path[min(j + 1, len(path) - 1)][0] - path[max(j - 1, 0)][0], path[min(j + 1, len(path) - 1)][1] - path[max(j - 1, 0)][1])).normalized(); w = (g(i) * (1 - t) + g(i + 1) * t).normalized(); return path[i][0] + (path[i + 1][0] - path[i][0]) * t, path[i][1] + (path[i + 1][1] - path[i][1]) * t, w.y, -w.x
    k = len(prof) - 1
    def f(u, v):
        x, y, nx, ny = at(u); j = round(v * k); o, h = prof[j]; r = o * (1 + .30 * fbm(x * 2.5, y * 2.5, 0, seed) * (o > .1)); return x + nx * r, y + ny * r, h + (rough * fbm(x * 6, y * 6, h * 4, seed + 1) if 0 < j < k else 0)
    m.mesh(f, n, k, mat, k=.6, uv=(max(2, round(L[-1] / .6)), 1))
    if caps:
        for u, s in ((0, 1), (1, -1)): q = [f(u, j / k) for j in range(k + 1)]; m.face(q if s > 0 else q[::-1], mat if isinstance(mat, str) else 'tell', k=.5)
    return f

def ashkelon():
    """Ashkelon, seaport of the Philistines: a city inside the huge curved earth bank of its Canaanite builders, with their arched gate of mudbrick, and wine jars waiting on the quay for the ships"""
    m = Model('ashkelon'); m.smooth = 34; G = .035; R = .20; cx, cy = -.22, .04
    apron(m, .70, .88, 'sea', 60, 5, .014, .05, -.64, .02); apron(m, .98, .80, 'dust', 44, 8, .020, .07, .12, .03)
    coast = [(-.60, .66), (-.50, .44), (-.53, .20), (-.52, -.10), (-.55, -.34), (-.64, -.58)]; land = coast + [(-.2, -.56), (.3, -.48), (.66, -.2), (.72, .2), (.5, .56), (.0, .74), (-.3, .74)]
    m.prism(land, -.005, G + .005, 'honeysmall', 'court', k=.3)
    E = lambda a, r=1: (cx + 1.0 * r * cos(a), cy + .74 * r * sin(a)); ga = -1.00; w = .165; a0, a1 = -1.98, 1.92
    prof = [(.30, -.012), (.22, .055), (.13, .125), (.055, R), (-.035, R), (-.10, .10), (-.14, G - .01)]
    for s, e, n in ((a0, ga - w, 15), (ga + w, a1, 42)): bank(m, [E(s + (e - s) * i / 20) for i in range(21)], prof, 'tell', n, 3)
    # the wall on the bank
    for s, e, n in ((a0 + .02, ga - w, 4), (ga + w, a1 - .02, 13)):
        P = [E(s + (e - s) * i / n) for i in range(n + 1)]; [turret(m, *P[i], R - .02, .10, .10, .145, 'field', 'mudpale', [0, .5, .9, 0][i % 4] if e < ga else s * 0) for i in range(0, n + 1, 2) if i != (n if s < ga else 0)]; wall(m, P, R - .005, .085, .045, 'field', 'mudpale', False, (), step=.12)
    # the gate: mudbrick on stone, a round arch of three rings of brick, a vaulted way through the bank
    gx, gy = E(ga); turn = math.atan2(gy - cy, (gx - cx) * .55) + pi / 2; turn = .28
    with m.at(gx, gy, 0, turn):
        W2, D2, H2 = .17, .15, .30; A = rarch(.13, .105, 12)
        for s in (-1, 1): m.box(s * .135, .0, 0, .14, D2 * 2, H2 - .06, 'mudbrick', 'roof', k=.3); m.box(s * .135, .0, -.01, .15, D2 * 2 + .01, .055, 'fieldbig', k=.3); tower(m, s * .165, -D2 - .01, -.01, .135, .15, H2 + .07, 'fieldbig', 'mudbrick', 0, .3, True, .2)
        for y in (-D2, D2 - .05): m.at(0, y, 0).__enter__(); m.slab(rect(-.105, 0, .105, H2 - .03), [A], .05, 'mudbrick', k=.3); m.M.pop()
        m.box(0, 0, H2 - .075, .20, D2 * 2 - .1, .03, 'mudbrick', 'roof', k=.3); merlons(m, -.095, .095, -D2 + .012, H2 - .032, 4, .030, .028, .02, 'mudbrick')
        for j, (r, c) in enumerate(((.067, 'lime'), (.083, 'mudred'), (.098, 'lime'))):  # the rings of the arch
            for i in range(11): t = pi * (i + .5) / 11; q = pi / 22 * .94; o = [(cos(t - q) * r, .105 + sin(t - q) * r), (cos(t - q) * (r + .0145), .105 + sin(t - q) * (r + .0145)), (cos(t + q) * (r + .0145), .105 + sin(t + q) * (r + .0145)), (cos(t + q) * r, .105 + sin(t + q) * r)]; Y = -D2 - .012 + .003 * j; m.face([(p[0], Y, p[1]) for p in o], c, k=.2); m.face([(o[1][0], Y, o[1][1]), (o[1][0], Y + .014, o[1][1]), (o[2][0], Y + .014, o[2][1]), (o[2][0], Y, o[2][1])], c, k=.2)
        m.box(0, .03, H2 - .046, .17, .15, .07, 'mudpale', 'roof', k=.3); m.at(0, .03, 0).__enter__(); parapet(m, .17, .15, H2 + .023, 'mudpale'); windows(m, -.07, .07, -.076, H2 - .03, 3, .018, .028); m.M.pop()
        for s in (-1, 1): merlons(m, s * .135 - .06, s * .135 + .06, D2 - .012, H2 - .062, 3, .028, .024, .02, 'mudbrick'); s < 0 and [pot(m, -.15 + .03 * q, .05, H2 - .062, .045) for q in range(3)]
        m.box(0, 0, .0, .13, D2 * 2 + .02, .022, 'pave', k=.25); road(m, [(.03, -.56, .004), (.01, -.40, .016), (0, -D2, .024)], .13, 'pave', 'field', -.01); road(m, [(0, D2 - .01, .024), (0, D2 + .10, G + .006)], .13, 'pave', 'field', -.01)
        folk(m, .015, -.27, .022, 0, .066, .2, 'jar'); folk(m, -.04, -.34, .018, 3, .066, 1, 'staff'); beast(m, .04, -.43, .015, 'donkey', 1.9, .75, 1, 'claypale')
    # houses, the long hall with its round hearth, the winery with its plastered vats
    hx, hy = .10, -.14; m.box(hx, hy, G, .36, .20, .010, 'lime', k=.3)
    for x, y, w_, d in ((0, .095, .36, .018), (-.171, 0, .018, .19), (.171, 0, .018, .19), (-.115, -.095, .13, .018), (.115, -.095, .13, .018)): m.box(hx + x, hy + y, G, w_, d, .085, 'mudbrick', 'mudpale', k=.25)
    for x in (-.085, .0, .085): m.lathe(hx + x, hy + .02, G + .009, [(.014, 0), (.012, .010), (.008, .085)], 6, 'timber', k=.1)
    m.lathe(hx - .04, hy - .03, G + .009, [(.030, 0), (.030, .010), (.022, .011), (.020, .006), (0, .006)], 14, 'field', k=.1); blob(m, hx - .04, hy - .03, G + .012, .014, '#e07a2a', 1, 6); m.box(hx, hy + .060, G + .084, .36, .075, .012, 'roof', k=.3); m.box(hx - .145, hy, G + .009, .03, .16, .018, 'lime', k=.2); folk(m, hx + .05, hy - .04, G + .01, 2, .062, 1); folk(m, hx - .10, hy - .05, G + .01, 0, .062, 2)
    vx, vy = -.30, .24; m.box(vx, vy, G, .30, .24, .012, 'lime', k=.3)
    for x, y, w_, d in ((0, .12, .32, .018), (-.15, 0, .018, .24), (.15, 0, .018, .24)): m.box(vx + x, vy + y, G, w_, d, .07, 'field', 'lime', k=.25)
    for x in (-.085, .015): basin(m, vx + x, vy + .05, G + .011, .09, .10, .035, .014, 'wine', 'lime'); basin(m, vx + x, vy - .045, G + .011, .055, .055, .022, .012, 'wine', 'lime')
    folk(m, vx - .085, vy + .05, G + .03, 1, .062, .4); folk(m, vx + .02, vy + .05, G + .03, 5, .062, -.4); [pot(m, vx + .09 + .026 * (i % 2), vy + .075 - .03 * (i // 2), G + .012, .046, 0, ['clay', 'claypale'][i % 3 == 0]) for i in range(5)]
    mx, my = -.27, -.12; m.box(mx, my, G - .002, .26, .30, .006, 'pave', k=.3)  # the market by the quay
    for i, (x, y, c) in enumerate(((-.07, .09, 'red'), (.06, .09, 'linen'), (-.07, -.02, 'blue'), (.06, -.03, 'ochre'), (.0, -.12, 'purple'))): shade(m, mx + x, my + y, G + .004, .095, .065, .06, c); m.box(mx + x, my + y, G + .004, .07, .03, .022, 'timberpale', k=.1); blob(m, mx + x - .015, my + y, G + .024, .012, ['figs', 'grain', '#c8402a', 'vine', 'flour'][i], i, 6)
    in_ = [E(-1.72, .80), E(-1.3, .76), E(-.9, .78), E(-.5, .84), E(0, .86), E(.5, .85), E(1.0, .83), E(1.5, .83), E(1.75, .80), (-.48, .40), (-.48, -.36)]
    solid = [quad(hx, hy, .38, .24), quad(vx, vy, .34, .30), quad(mx, my, .27, .32), quad(gx - .10, gy + .22, .15, .34, turn)]
    town(m, in_, G, .125, .012, 9, (.055, .10), ('mudwash', 'mudpale', 'mudwarm', 'rose', 'mudred'), turn=.10, solid=solid, lanes=.5, most=24)
    # the quay, its jetty, the jars and the ships
    for a, b in zip(coast[1:], coast[2:5]): quay(m, a, b, .0, .085, G + .018)
    quay(m, (-.53, .02), (-.86, -.03), .0, .075, G + .012); quay(m, (-.86, -.13), (-.86, .09), .0, .07, G + .014); z = G + .019
    for i in range(12): pot(m, -.525 + (i % 3) * .026, -.10 - (i // 3) * .030, z, .05, 0, ['clay', 'claypale', 'clay'][(i * 5) % 3])
    for i in range(6): pot(m, -.70 - (i % 3) * .028, -.02 + (i // 3) * .028, z - .004, .05, 0, ['claypale', 'clay'][i % 2])
    for i, (x, y, c, t, l) in enumerate(((-.62, .0, 0, 1, 'jar'), (-.78, -.02, 3, 4, 'jar'), (-.50, .10, 2, 2, None), (-.52, .24, 5, 1, 'staff'), (-.86, .05, 1, 0, None), (-.53, -.30, 4, .5, 'jar'))): folk(m, x, y, z - .002, c, .064, t, l)
    for (x, y, L, t, c) in ((-.90, -.36, .46, .30, 'linen'), (-.80, .34, .42, 2.85, 'purple')):
        hull, dk = ship(m, L, L * .15, L * .16, x, y, .004, t, 1.3, ('timber', 'red', '#d0a552'), n=12, w=3)
        with m.at(x, y, .004, t):
            m.tube([(0, 0, .03), (0, 0, L * .92)], .007, 'timber', 6); g = lambda u, v: (L * .09 * sin(pi * min(1, v + .03)), (u - .5) * L * .62, L * (.86 - .52 * v)); m.mesh(g, 6, 5, c, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .005, p[1], p[2]))(g(1 - u, v)), 6, 5, c, k=.3, uv=(1, 1)); m.tube([(0, -L * .34, L * .87), (0, L * .34, L * .87)], .006, 'timber', 5)
            for s in (-1, 1):
                m.tube([(s * L * .46, 0, L * .22), (0, 0, L * .9)], .002, '#efe6d2', 3); e = s * L * .5; m.tube([(e * 1.06, 0, L * .18), (e * 1.14, 0, L * .30), (e * 1.20, 0, L * .345), (e * 1.34, 0, L * .33)], .010, 'timber', 6, r1=.004)  # the bird's head at each end
            for i in range(4): pot(m, -L * .28 + i * .030, (i % 2 - .5) * .03, dk(.5) - .002, .045, 0, ['clay', 'claypale'][i % 2])
            folk(m, L * .28, 0, dk(.75), 3, .062, -1.5)
    for i, (x, y) in enumerate(((1.02, -.28), (1.06, .18), (.66, -.74), (-.16, -.90))): tree(m, x, y, .0, .17, i, 'olive', 3)
    for i, (x, y) in enumerate(((-.42, .42), (-.42, -.38), (.34, .10), (-.52, .60), (.78, -.50))): datepalm(m, x, y, G if i < 4 else .0, .19, i, 6)
    vrows(m, .80, -.62, .004, .22, .15, 3, .5, 2, 4); return m, 1024
