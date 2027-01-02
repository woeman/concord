"""The hill country, the plain and the coast: terraces, Aphek, Joppa, Gezer, Gibeon, Jericho, Ekron and the bell caves."""
from parts import *
from set_samaria import Model, person, sheet, hole, hood, rug, stubs, rungs, line, backs, ledges, logs, keel, brow, ewe, ass

# ---------- helpers (they take arguments, so they are not read as models) ----------
def lobes(rx, ry, x=0, y=0, n=48, seed=0, k=1.0):  # an uneven natural outline; the same seed gives outlines that run side by side
    return [(x + cos(a) * rx * q, y + sin(a) * ry * q) for a, q in ((a, 1 + k * (.06 * sin(2 * a + .6 + seed) + .05 * sin(3 * a + 2 + seed * 2) + .02 * sin(7 * a + seed))) for a in (i * 2 * pi / n for i in range(n)))]
def drystone(m, plan, z0, z1, mat='terrace', lean=.014, lip=.018, curb=.012, k=.36):  # a dry-stone wall round a plan: battered face, uneven coping, a low inner lip
    p = plan if area(plan) > 0 else plan[::-1]; n = len(p); a = inset(p, lean); b = inset(p, lean + lip); h = [z1 + curb * (.5 + .9 * rnd(i, 7)) for i in range(n)]
    for i in range(n): j = (i + 1) % n; m.face([(*p[i], z0), (*p[j], z0), (*a[j], h[j]), (*a[i], h[i])], mat, k=k); m.face([(*a[i], h[i]), (*a[j], h[j]), (*b[j], h[j]), (*b[i], h[i])], 'honeysmall', k=k); m.face([(*b[i], h[i]), (*b[j], h[j]), (*b[j], z1 - .002), (*b[i], z1 - .002)], mat, k=k)
    return b
def jug(m, x, y, z, h=.06, mat='clay', lean=0, turn=0):  # a light jar, for when there are hundreds
    with m.at(x, y, z, turn, h, 0, lean): m.lathe(0, 0, 0, [(.12, 0), (.33, .52), (.12, .86), (.17, 1), (0, .96)], 5 if h < .07 else 7, mat, k=2)
def datepalm(m, x, y, z, h, seed=0, n=9):  # a lighter palm than the kit's, with fruit
    a = seed * 2.4; b = h * .09; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z - .01 + h * t) for t in (0, .5, 1)]; m.tube(P, h * .04, 'wood', 5, r1=h * .026, k=.1); c = P[-1]
    for i in range(n):
        q = i * 2.399 + seed; up = .62 - .8 * (i % 3) / 2; L = h * (.44 + .06 * (i % 2)); W = h * .062; o = []
        for t in (0, .35, .7, 1): r = L * t; o.append((c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (up * t - .85 * t * t), W * (sin(pi * min(1, t * .9 + .12)) + .05)))
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for sd in (-1, 1): nx, ny = -sin(q) * sd, cos(q) * sd; m.leaf([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .45), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .45)], 'frond' if i % 3 else 'leaf', k=h * .3)
    for i in range(3): q = i * 2.1 + seed; m.lathe(c[0] + cos(q) * h * .075, c[1] + sin(q) * h * .075, c[2] - h * .17, [(0, 0), (h * .04, h * .05), (0, h * .13)], 5, '#a8571f')
def willow(m, x, y, z, h, seed=0):  # a round crown with hanging strands
    m.tube([(x, y, z - .01), (x + h * .05, y, z + h * .3), (x + h * .02, y + h * .02, z + h * .6)], h * .05, 'timber', 6, r1=h * .03)
    for i in range(5): t = i * 2.4 + seed; q = h * (.2 if i else 0); m.bush(x + cos(t) * q, y + sin(t) * q, z + h * (.56 + (.14 if not i else 0)), h * .2, 'leaf', seed + i, seg=7, sq=.8)
    for i in range(18):
        t = i * 2.4 + seed; q = h * (.26 + .12 * rnd(i, seed)); X, Y = x + cos(t) * q, y + sin(t) * q; w = h * .052; l = h * (.26 + .22 * rnd(i, seed + 2)); tx, ty = -sin(t) * w, cos(t) * w; Z = z + h * .68
        m.both([(X - tx, Y - ty, Z), (X + tx, Y + ty, Z), (x + cos(t) * q * 1.22 + tx * .8, y + sin(t) * q * 1.22 + ty * .8, Z - l * .5), (x + cos(t) * q * 1.22 - tx * .8, y + sin(t) * q * 1.22 - ty * .8, Z - l * .5)], 'reeds', k=h * .4)
        m.both([(x + cos(t) * q * 1.22 - tx * .8, y + sin(t) * q * 1.22 - ty * .8, Z - l * .5), (x + cos(t) * q * 1.22 + tx * .8, y + sin(t) * q * 1.22 + ty * .8, Z - l * .5), (x + cos(t) * q * 1.25, y + sin(t) * q * 1.25, Z - l * 1.1)], 'reeds', k=h * .4)
def duck(m, x, y, z, L=.06, turn=0, c='#e9dfca', head='#2f5a44'):
    with m.at(x, y, z, turn, L): m.lathe(0, 0, 0, [(.18, 0), (.30, .14), (.24, .30), (0, .40)], 7, c, plan=lambda a: 1 + .55 * abs(cos(a)) ** 2); m.tube([(.34, 0, .2), (.42, 0, .46), (.44, 0, .58)], .085, head, 5); m.tube([(.44, 0, .56), (.66, 0, .52)], .06, '#d79a35', 4, r1=.03); m.tube([(-.36, 0, .26), (-.58, 0, .38)], .09, c, 4, r1=.01)
def standing(m, x, y, z, h, w, d, seed=0, turn=0, mat='limecrag'):  # a rough upright stone, narrowed and broken at the top
    with m.at(x, y, z, turn, 1, (rnd(seed, 8) - .5) * .09, (rnd(seed, 9) - .5) * .13):
        n = 9; lv = [0, .18, .4, .62, .82, .95, 1]; R = []; blunt = .35 * (rnd(seed, 6) > .5); slant = (rnd(seed, 7) - .5) * .5; waist = .16 * rnd(seed, 5)
        for j, t in enumerate(lv):
            q = (1.06, 1.0 - waist, .97 - waist * .5, .95, .84 + blunt * .3, .64 + blunt * .8, .40 + blunt * 1.2)[j]; R.append([(cos(a) * w / 2 * q * (1 + .2 * (rnd(i, seed) - .5) + .10 * (rnd(i * 7 + j, seed) - .5)) + (rnd(seed, 3) - .5) * w * .4 * t * t, sin(a) * d / 2 * q * (1 + .28 * (rnd(i, seed + 1) - .5)), h * t * (1 - (.09 * rnd(i, seed + 2) + slant * .5 * (.5 + .5 * cos(a + seed)) * (slant > 0) + abs(slant) * .3 * (.5 + .5 * sin(a)) * (slant < 0) if j > 3 else 0))) for i, a in ((i, i * 2 * pi / n + .2) for i in range(n))])
        for j in range(len(lv) - 1):
            for i in range(n): q = (i + 1) % n; m.face([R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], mat, k=.34)
        m.face(R[-1], mat, k=.34)
def lane(m, pts, w, z, mat='pave'):  # a path laid on level ground
    P = [Vector(p) for p in pts]; S = []
    for i, p in enumerate(P): t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); S.append((p + Vector((t.y, -t.x)) * w / 2 * (.85 + .3 * rnd(i, 3)), p - Vector((t.y, -t.x)) * w / 2 * (.85 + .3 * rnd(i, 4))))
    for (a, b), (c, d) in zip(S, S[1:]): m.face([(*a, z), (*c, z), (*d, z), (*b, z)], mat, k=.4)

def oliv(m, x, y, z, h, seed=0, leaf='olive'):  # a lighter olive: a forked grey trunk under a broken silver crown
    a = seed * 2.1; q = (x + cos(a) * h * .06, y + sin(a) * h * .06, z + h * .2); m.tube([(x, y, z - .012), q, (x + cos(a + 1) * h * .1, y + sin(a + 1) * h * .1, z + h * .46)], h * .07, 'timber', 5, r1=h * .035); m.tube([q, (x + cos(a + 3) * h * .17, y + sin(a + 3) * h * .17, z + h * .45)], h * .045, 'timber', 4, r1=h * .02)
    for i in range(5 if h > .2 else 4): t = i * (1.57 if h > .2 else 2.09) + seed; r = h * (.22 if i else 0); m.bush(x + cos(t) * r, y + sin(t) * r, z + h * (.42 + .1 * rnd(i, seed) + (.16 if not i else 0)), h * (.19 + .05 * rnd(i, seed + 1)), leaf, seed + i, seg=6, sq=.76)
def crag(m, x, y, z, r, n=5, mat='limecrag', seed=0):  # broken rock in few faces
    for i in range(n):
        a = i * 2.4 + seed; q = r * rnd(i, seed); X, Y = x + cos(a) * q, y + sin(a) * q; w = r * (.28 + .32 * rnd(i, seed + 1)); h = r * (.3 + .45 * rnd(i, seed + 2)); R = [[(X + cos(b) * w * k * (1 + .5 * (rnd(j, i + seed) - .5)), Y + sin(b) * w * k * (1 + .5 * (rnd(j, i + seed + 1) - .5)), z + e * h * (1 - .35 * rnd(j, i + seed + 4))) for j, b in ((j, j * pi / 3 + i) for j in range(6))] for k, e in ((1, -.1), (.93, .5), (.66, .90))]
        for A, B in zip(R, R[1:]):
            for j in range(6): k = (j + 1) % 6; m.face([A[j], A[k], B[k], B[j]], mat, k=.25)
        t = tuple(sum(p[c] for p in R[-1]) / 6 + (.10 * h if c == 2 else 0) for c in range(3)); [m.face([R[-1][j], R[-1][(j + 1) % 6], t], mat, k=.25) for j in range(6)]
def pot(m, x, y, z, h=.04, mat='clay'):  # a jar seen from far off
    with m.at(x, y, z, 0, h): m.lathe(0, 0, 0, [(.14, 0), (.33, .55), (.13, .93), (0, .95)], 5, mat, k=2)
def smooth(p, n=1):  # round the corners of a plan
    for _ in range(n): p = [q for a, b in zip(p, p[1:] + p[:1]) for q in ((a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75))]
    return p
def skirt(m, plan, mat, h=.016, d=.10):  # ground that runs out to nothing at a soft uneven rim
    p = plan if area(plan) > 0 else plan[::-1]; q = inset(p, d); n = len(p)
    for i in range(n): j = (i + 1) % n; m.face([(*p[i], -.012), (*p[j], -.012), (*q[j], h), (*q[i], h)], mat, k=.5)
    deck(m, q, h, mat)
def hut(m, x, y, z, w, d, h, wash='mudwash', turn=0, seed=0, upper=None, foot='field', clutter=True, rear=True):  # a town house at a third of the cost of house(): for places with dozens
    with m.at(x, y, z, turn):
        a, b = w / 2, d / 2; f = h * .28; t = .013; C = [(-a, -b), (a, -b), (a, b), (-a, b)]; I = [(-a + t, -b + t), (a - t, -b + t), (a - t, b - t), (-a + t, b - t)]; g = h - .020
        for i in range(4):
            j = (i + 1) % 4; A, B, E, F = C[i], C[j], I[i], I[j]; m.face([(*A, -.004), (*B, -.004), (*B, f), (*A, f)], foot, k=.3); m.face([(*A, f), (*B, f), (*B, h), (*A, h)], wash, k=.35); m.face([(*A, h), (*B, h), (*F, h), (*E, h)], wash, k=.3); m.face([(*E, h), (*F, h), (*F, g), (*E, g)], wash, k=.3)
        m.face([(*p, g) for p in I], 'roof', k=.4); dx = (rnd(seed, 1) - .5) * w * .5; e = -b - .002; dh = min(.066, h * .6); m.face([(dx - .017, e, 0), (dx + .017, e, 0), (dx + .017, e, dh), (dx - .017, e, dh)], DARK); m.face([(dx - .025, e - .010, dh), (dx + .025, e - .010, dh), (dx + .025, e - .010, dh + .008), (dx - .025, e - .010, dh + .008)], 'timber', k=.1); m.face([(dx - .025, e - .010, dh + .008), (dx + .025, e - .010, dh + .008), (dx + .025, e + .002, dh + .009), (dx - .025, e + .002, dh + .009)], 'timber', k=.1)
        for X in (-w * .32, w * .32):
            if abs(X - dx) > .034: m.face([(X - .009, e, h * .55), (X + .009, e, h * .55), (X + .009, e, h * .55 + .024), (X - .009, e, h * .55 + .024)], DARK)
        for q in (-1, 1): m.face([(q * (a + .002), -q * .010, h * .5), (q * (a + .002), q * .010, h * .5), (q * (a + .002), q * .010, h * .5 + .024), (q * (a + .002), -q * .010, h * .5 + .024)], DARK)
        if rear: backs(m, w, d, h, seed + 7, .32 if clutter else 0)
        elif clutter: [hole(m, w, d, 2, q * w * .24, h * .55, .016, .022) for q in (-1, 1)]
        for i in range(4 if rear else 0): X = (i / 3 - .5) * w * .76; m.face([(X - .004, e, h - .034), (X + .004, e, h - .034), (X + .004, e, h - .025), (X - .004, e, h - .025)], DARK)
        k = rnd(seed, 4)
        if upper if upper is not None else rnd(seed, 2) > .66: hut(m, (1 if k > .5 else -1) * w * .2, d * .16, g, w * .55, d * .60, h * .66, wash, 0, seed + 31, False, wash, False, rear); k = k * .5 + .5
        if clutter:
            if k < .3:
                c = ['red', 'linen', 'blue', 'ochre'][int(rnd(seed, 5) * 4)]; m.both([(-a * .8, -b * .8, g + .042), (a * .3, -b * .8, g + .042), (a * .3, b * .5, g + .052), (-a * .8, b * .5, g + .052)], c, k=.2); [m.tube([(X, Y, g), (X, Y, g + .045)], .0035, 'timber', 3) for X in (-a * .76, a * .26) for Y in (-b * .74, b * .44)]
            elif k < .45: m.box(-w * .1, -d * .06, g, w * .5, d * .44, .006, ['figs', 'flour', 'barley'][int(rnd(seed, 6) * 3)], k=.2)
            elif k < .8: [pot(m, -w * .28 + i * .03, -d * .25, g, .038, ['clay', 'claypale'][i % 2]) for i in range(3 if rear else 2)]
def trail(m, f, u0, u1, w, mat='pave', rows=7, lift=.007):  # a path laid down the slope of a tell(), from its top to the ground
    P = []
    for i in range(rows + 1):
        v = 1 - i / rows * .97; u = u0 + (u1 - u0) * (i / rows); a, b = (Vector(f(u + q * w, v)) for q in (-1, 1)); P.append((a + Vector((0, 0, lift)), b + Vector((0, 0, lift))))
    for (a, b), (c, d) in zip(P, P[1:]): m.face([tuple(c), tuple(d), tuple(b), tuple(a)], mat, k=.45)
def plot(m, x, y, z, w, d, mat, rows=5, turn=0, h=.022, seed=0, n=7):  # a small garden bed: red soil with uneven planted rows
    with m.at(x, y, z, turn):
        q = smooth(quad(0, 0, w * 1.08, d * 1.12)); m.prism(q, -.004, .009, 'redearth', 'redearth', k=.35, taper=.95); u = d / rows
        for r in range(rows):
            Y = -d / 2 + u * (r + .5); R = [(-w * .47 + w * .94 * i / n, .6 + .6 * rnd(i, r + seed)) for i in range(n + 1)]
            for (a, p), (b, t) in zip(R, R[1:]): m.face([(a, Y - u * .34 * p, .005), (b, Y - u * .34 * t, .005), (b, Y, .005 + h * t), (a, Y, .005 + h * p)], mat, k=.2); m.face([(b, Y + u * .34 * t, .005), (a, Y + u * .34 * p, .005), (a, Y, .005 + h * p), (b, Y, .005 + h * t)], mat, k=.2)
def clad(m, x, y, z, w, d, h):  # a skin over the two long sides of gate6, whose cross walls end level with them
    for s in (-1, 1): m.box(x + s * (w / 2 + .003), y, z - .02, .012, d + .006, h * .8 + .026, 'field', 'mudwash', k=.3)
def row(m, plan, z, size, deep, h, washes, seed=0, off=.0, a0=0, a1=360, skip=(), gap=.008, rear=True):  # houses side by side along a contour, each facing out over the slope
    p = inset(plan, off + deep / 2); L = [0]; n = len(p); cx = sum(q[0] for q in p) / n; cy = sum(q[1] for q in p) / n
    for a, b in zip(p, p[1:] + p[:1]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    def at(d): i = max(j for j in range(n) if L[j] <= d % L[-1] + 1e-9); t = (d % L[-1] - L[i]) / (L[i + 1] - L[i]); a, b = p[i], p[(i + 1) % n]; return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    d = 0; k = 0
    while d < L[-1] - size * .6:
        w = size * (.8 + .5 * rnd(k, seed)); a, b, c = at(d), at(d + w), at(d + w / 2); t = math.atan2(b[1] - a[1], b[0] - a[0]); g = math.degrees(math.atan2(c[1] - cy, c[0] - cx)) % 360; x, y = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        if (a0 <= g <= a1 or a0 <= g + 360 <= a1) and not any(math.hypot(x - X, y - Y) < R + w * .45 for X, Y, R in skip): hut(m, x, y, z, w * .97, deep * (.88 + .14 * rnd(k, seed + 2)), h * (.8 + .5 * rnd(k, seed + 1)), washes[int(rnd(k, seed + 6) * len(washes))], t, seed * 40 + k, rear=rear)
        d += w + gap * (3 if rnd(k, seed + 3) > .8 else 1); k += 1

class Cut:  # a hill sliced open along its front: half an oval behind a face that leans back. Hollows are spun shapes cut by the same face
    def __init__(s, m, rx, ry, yc, h, out, lean=.2, seed=0, amp=1): s.amp = amp; s.m, s.rx, s.ry, s.yc, s.h, s.out, s.lean, s.seed, s.hol = m, rx, ry, yc, h, out, lean, seed, []
    def y(s, z): return s.yc + z * s.lean
    def wob(s, a): return 1 + .5 * s.amp * sin(a) * (.17 * sin(3 * a + s.seed) + .11 * sin(5 * a + s.seed * 2))
    def top(s, a): q = s.wob(a); return s.rx * cos(a) * q, s.y(s.h) + s.ry * sin(a) * q
    def slope(s, a, v): x, y = s.top(a); g = (1 - v) ** .9 * s.out * (1 + .35 * fbm(x * 3, y * 3, 1, s.seed)); z = s.h * v ** .72 + (fbm(x * 5, y * 5, v * 3, s.seed) * .10 * s.h * sin(pi * v)) * (1 if 0 < v < 1 else 0); return x + cos(a) * g, y - (s.h - z) * s.lean * (1 - sin(a)) + sin(a) * g, z if v > 0 else -.012
    def hollow(s, x, back, prof, mat, floor, seg=18, k=.4):  # prof: [(height, radius)] from the bottom; back: how far its middle stands behind the top edge
        y0 = s.y(s.h) + back; L = []
        for z, r in prof: a = math.asin(max(-1, min(1, (s.y(z) - y0) / r))); L.append((z, r, a))
        P = lambda i, q: (x + cos(L[i][2] + (pi - 2 * L[i][2]) * q) * L[i][1], y0 + sin(L[i][2] + (pi - 2 * L[i][2]) * q) * L[i][1], L[i][0])
        for i in range(len(L) - 1):
            for j in range(seg): a, b = j / seg, (j + 1) / seg; s.m.face([P(i, b), P(i, a), P(i + 1, a), P(i + 1, b)], mat, k=k)
        deck(s.m, [P(0, j / seg)[:2] for j in range(seg + 1)][: seg if L[0][2] <= -pi / 2 + 1e-6 else seg + 1], L[0][0], floor, k=k); s.hol.append((x, L, [P(len(L) - 1, j / seg)[:2] for j in range(seg + 1)] if prof[-1][0] > s.h - 1e-6 else None))
    def build(s, face, side, floor, holes=(), rooms=(), n=40, rows=6, k=.5):  # holes: plans left open in the top; rooms: [(x, z)...] openings left in the face
        m = s.m; m.mesh(lambda u, v: s.slope(u * pi, v), n, rows, side, k=.6, uv=(5, max(1, math.hypot(s.h, s.out) / .6))); E = [s.top(pi * i / n) for i in range(n + 1)]; tops = []; fh = list(rooms); ho = list(holes); bite = []
        for x, L, ring in s.hol:
            o = [(z, r * cos(a)) for z, r, a in L if a > -pi / 2 + 1e-4]; i = len(o) - 1
            if ring is None: fh.append([(x - w, z) for z, w in o] + [(x + w, z) for z, w in o[::-1] if w > 1e-4])
            elif len(o) == len(L): bite.append((x, o, ring))
            else:  # the roof closes in front: find where
                za, zb = o[-1][0], L[len(o)][0]; o.append((za + (zb - za) * .45, o[-1][1] * .55)); fh.append([(x - w, z) for z, w in o] + [(x + w, z) for z, w in o[::-1]]); ho.append(ring[:-1])
        bite.sort(key=lambda b: b[0]); yt = s.y(s.h); plan = [E[-1]]
        for x, o, ring in bite: plan += ring[::-1]
        plan += E[:-1]; deck(m, plan, s.h - .001, floor, ho, k=k)
        left = [s.slope(pi, v / rows) for v in range(rows + 1)]; right = [s.slope(0, v / rows) for v in range(rows + 1)]; shape = [(p[0], p[2]) for p in left[1:]]
        for x, o, ring in bite: shape += [(x - w, z) for z, w in o[::-1]] + [(x + w, z) for z, w in o]
        shape += [(p[0], p[2]) for p in right[::-1]][:-1] + [(right[0][0], -.012), (left[0][0], -.012)]; every = [shape if area(shape) > 0 else shape[::-1]] + [q if area(q) < 0 else q[::-1] for q in fh]; flat = [p for q in every for p in q]
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]): a = [flat[i] for i in t]; a = a if area(a) > 0 else a[::-1]; m.face([(p[0], s.y(p[1]), p[1]) for p in a], face, k=k)

class Cliff(Cut):  # the same, but worn into steep beds and narrow shelves, and running out further behind
    V = [(0, 1.12), (.13, .82), (.28, .56), (.52, .45), (.58, .31), (.81, .20), (.87, .09), (1, 0)]
    def slope(s, a, v):
        i = min(6, int(v * 7)); t = v * 7 - i; (z0, g0), (z1, g1) = s.V[i], s.V[i + 1]; z, g = z0 + (z1 - z0) * t, g0 + (g1 - g0) * t; x, y = s.top(a); e = sin(pi * min(1, v * 1.05)) if v < 1 else 0
        g *= s.out * (1 + .9 * sin(a) ** 2) * (1 + .5 * fbm(x * 3, y * 3, 1, s.seed)); z = s.h * (z + e * .13 * fbm(x * 2.2, y * 2.2, 3, s.seed)); g += e * .05 * fbm(x * 6, y * 6, v * 5, s.seed + 2)
        return x + cos(a) * g, y - (s.h - z) * s.lean * (1 - sin(a)) + sin(a) * g, z if v > 0 else -.012
def olivepress(m, x, y, z, k=1.0, turn=0):  # the press of parts.py with a worker's sweep, a heap of olives and baskets
    with m.at(x, y, z, turn, k): press(m, 0, 0, 0); m.bush(-.27, -.13, 0, .045, '#5d6238', 2, seg=7, sq=.6); m.lathe(-.19, -.16, 0, [(.02, 0), (.032, .03), (.026, .031), (0, .024)], 8, 'thatch', k=.1); m.bush(-.19, -.16, .02, .022, '#4a4f2c', 1, seg=6, sq=.5)

# ---------- the far side of a hill. f(u, v) is what tell(), brow() and Cut.slope() give: u .25 is straight behind, v 0 the foot and 1 the top ----------
def facing(f, u, v): a, b = f(u, v), f(u + .01, v); return math.atan2(b[1] - a[1], b[0] - a[0])
def wild(m, f, rocks=(), scrub=(), seed=0, mat='limecrag', h=.055, r=.036):  # shelves of rock (u, v, width) and low bushes (u, v)
    for i, (u, v, w) in enumerate(rocks): a = f(u, v); ledges(m, [(a[0], a[1], a[2] - h * .36, w, w * .5, h * (.8 + .5 * rnd(i, seed)), facing(f, u, v))], mat, seed + i * 5)
    for i, (u, v) in enumerate(scrub): a = f(u, v); m.bush(a[0], a[1], a[2] - r * .42, r * (.8 + .5 * rnd(i, seed + 4)), ['oak', 'olive', 'vine'][i % 3], i, seg=6, sq=.75)
def track(m, f, u0, u1, v0=.04, v1=.95, w=.010, mat='tellbare', n=12):  # a goat path up it
    P = [(f(u, v), f(u + w, v)) for u, v in ((u0 + (u1 - u0) * t + .012 * sin(t * 9), v0 + (v1 - v0) * t) for t in (i / n for i in range(n + 1)))]; z = lambda p: (p[0], p[1], p[2] + .009)
    for (a, b), (c, d) in zip(P, P[1:]): m.face([z(a), z(b), z(d), z(c)], mat, k=.4)

# ---------- the models ----------
def terraces():
    """The hills of Ephraim: dry-stone terraces winding round a hillside, planted with olives and vines, a round watchtower among them and an olive press at work below"""
    m = Model('terraces'); m.smooth = 56; n = 44; S = [(.93, .60, .02, .10, .0), (.76, .50, .07, .16, .5), (.60, .40, .04, .215, 1.1), (.455, .295, .10, .255, 1.5), (.30, .18, .07, .30, 2.1)]; Z = [.085, .175, .265, .35, .43]
    P = [lobes(rx, ry, x, y, n, sd, .8) for rx, ry, x, y, sd in S]; G = lobes(1.14, .86, .0, -.06, 52, 3, 1.1); skirt(m, G, 'tell', .018, .13)
    hf = brow(m, .12, .42, .76, .60, 'tell', 5, 34, 9, -.01, .17, .2); hg = brow(m, -.42, .40, .48, .345, 'tell', 8, 24, 7, -.01, .2, .2)
    for i, p in enumerate(P): b = drystone(m, p, 0 if i == 0 else Z[i - 1] - .004, Z[i]); deck(m, b, Z[i], ['redearth', 'turf', 'redearth', 'turf', 'turf'][i], [P[i + 1]] if i < 4 else ())
    def on(i, a, t): j = a / 360 * n % n; q = int(j); f = j - q; A = [P[l][q][c] * (1 - f) + P[l][(q + 1) % n][c] * f for l in (i, i + 1) for c in (0, 1)]; return A[0] * (1 - t) + A[2] * t, A[1] * (1 - t) + A[3] * t, Z[i]
    for i, a0, a1, c in ((0, 194, 348, 14), (2, 196, 342, 11)):  # vines along the red terraces
        for q in range(c):
            for t in (.36, .70): a = a0 + (a1 - a0) * (q + .5 * (t > .5)) / (c - 1); (263 < a < 277) or m.bush(*on(i, a, t), .030 + .010 * rnd(q, i + int(t * 9)), 'vine', q, seg=5, sq=.74)
    for i, a, t, h in ((1, 214, .5, .20), (1, 236, .5, .18), (1, 256, .5, .19), (1, 290, .5, .19), (1, 352, .5, .18), (3, 200, .5, .17), (3, 228, .5, .18), (3, 340, .5, .17)): oliv(m, *on(i, a, t), h, a)
    oliv(m, -.02, .22, Z[4], .22, 3); oliv(m, .18, .24, Z[4], .19, 2, leaf='almond'); oliv(m, .10, .47, .55, .22, 1, leaf='oak'); oliv(m, .30, .50, .50, .19, 4, leaf='oak'); oliv(m, -.42, .42, .32, .20, 2); oliv(m, -.62, .40, .22, .18, 6, leaf='almond')
    for x, y, z, r, c in ((.22, .36, .48, .10, 3), (-.10, .52, .46, .11, 3), (-.50, .26, .26, .09, 3), (.80, .24, .10, .10, 3), (.95, .18, .01, .12, 3), (-.84, .24, .06, .10, 3)): crag(m, x, y, z, r, c, 'limecrag', int(x * 20) + 30)
    # the far side of the hill, left wild: shelves of rock, oak scrub, a goat path and a herd boy with his goats
    for i, (u, v, w) in enumerate(((.10, .30, .22), (.17, .52, .20), (.22, .22, .24), (.27, .62, .18), (.31, .36, .24), (.38, .55, .18), (.42, .25, .20), (.14, .74, .15), (.33, .80, .14))[:8]): a = hf(u, v); b = hf(u + .01, v); t = math.atan2(b[1] - a[1], b[0] - a[0]); ledges(m, [(a[0], a[1], a[2] - .022, w, w * .5, .062, t)] + ([(a[0] + cos(t) * w * .42, a[1] + sin(t) * w * .42, a[2] - .03, w * .55, w * .4, .05, t + .6)] if i % 4 == 1 else []), 'limecrag', i * 5)
    for i, (u, v) in enumerate(((.13, .18), (.20, .42), (.29, .12), (.35, .16), (.36, .70), (.41, .42))): a = hf(u, v); m.bush(a[0], a[1], a[2] - .016, .036 + .016 * rnd(i, 4), ['oak', 'olive', 'oak', 'vine'][i % 4], i, seg=6, sq=.75)
    Pt = [(hf(.215 + .15 * t + .012 * sin(t * 9), .05 + .84 * t), hf(.215 + .15 * t + .012 * sin(t * 9) + .009, .05 + .84 * t)) for t in (i / 12 for i in range(13))]
    for (a, b), (c, d) in zip(Pt, Pt[1:]): m.face([(a[0], a[1], a[2] + .009), (b[0], b[1], b[2] + .009), (d[0], d[1], d[2] + .009), (c[0], c[1], c[2] + .009)], 'tellbare', k=.4)
    a = hf(.262, .30); person(m, a[0], a[1], a[2] + .004, 1, .11, 2.9, 'staff'); [ewe(m, *hf(u, v), .095, t, i, 'goat', i == 1) for i, (u, v, t) in enumerate(((.235, .36, .3),))]
    for i in range(5): x = .05 + .025 * i; y = min(p[1] for p in P[i] if abs(p[0] - x) < .09); zl = .016 if i == 0 else Z[i - 1]; stair(m, x, y - .060, zl - .004, .060, .10, Z[i] - zl + .010, 5, 'honeysmall')
    # the watchtower
    tx, ty, tz = on(1, 321, .55); m.lathe(tx, ty, tz - .02, [(.104, 0), (.097, .09), (.087, .21), (.082, .25), (.066, .253), (.064, .225), (0, .225)], 18, 'terrace', k=.3, mats=['terrace', 'terrace', 'terrace', 'honeysmall', 'honeysmall', 'court']); m.box(tx - .01, ty - .097, tz, .04, .02, .075, DARK, k=.1); m.box(tx - .01, ty - .100, tz + .075, .07, .026, .016, 'honey', k=.1)
    for i in range(9): a = -.1 + i * .30; m.box(tx + cos(a) * .106, ty + sin(a) * .106, tz - .01, .042, .035, .0235 * (i + 1), 'honeysmall', k=.15, turn=a + pi / 2)
    for a in range(4): m.tube([(tx + cos(a * pi / 2 + .6) * .05, ty + sin(a * pi / 2 + .6) * .05, tz + .20), (tx + cos(a * pi / 2 + .6) * .05, ty + sin(a * pi / 2 + .6) * .05, tz + .315)], .005, 'timber', 4)
    m.lathe(tx, ty, tz + .305, [(.080, 0), (.05, .022), (0, .036)], 9, 'thatch', k=.1); person(m, tx - .012, ty - .04, tz + .206, 1, .085, 0)
    # the press and its people, on a trodden floor at the foot of the hill
    z = .022; deck(m, smooth(quad(-.36, -.63, .86, .34, .04), 2), z, 'court'); olivepress(m, -.34, -.64, z, .84, .05); person(m, -.585, -.57, z, 2, .13, -1.2); person(m, -.27, -.755, z, 0, .13, .4); beast(m, -.66, -.70, z, 'donkey', .25, 1.15, 0, 'thatch')
    for i in range(6): jug(m, -.03 + i % 3 * .046, -.63 - i // 3 * .046, z, .075, ['clay', 'claypale'][i % 2])
    for i, (x, y) in enumerate(((.33, -.60), (.60, -.56), (.50, -.73), (-.90, -.40)  )): oliv(m, x, y, .018, .20, i * 3 + 1)
    person(m, .44, -.64, .018, 3, .13, 1, 'staff'); [m.lathe(x, y, .018, [(.022, 0), (.036, .035), (.03, .036), (0, .028)], 8, 'thatch', k=.1) for x, y in ((.35, -.72), (.58, -.66))]; m.bush(.35, -.72, .042, .026, '#4a4f2c', 1, seg=6, sq=.5); person(m, *on(0, 232, .12), 4, .11, 2); person(m, *on(2, 283, .15), 5, .11, 0, 'jar'); crag(m, .82, -.54, .01, .11, 5, 'limecrag', 2); crag(m, -.84, -.60, .01, .09, 4, 'limecrag', 5); crag(m, .12, -.80, .01, .07, 4, 'limecrag', 7)
    for i in range(7): m.bush(.16 + .035 * i, -.70 + .04 * sin(i * 2), .016, .016, 'anemone', i, seg=5)
    return m, 1024

def aphek():
    """Aphek by the springs of the Yarkon about 3,230 years ago: the square two-storey mudbrick house of the Egyptian governor, its stair outside, above clear pools, reeds and willows"""
    m = Model('aphek'); m.smooth = 34; H = .07
    pool = [(.93, -.16), (.80, -.03), (.60, .0), (.44, -.08), (.28, -.20), (.10, -.27), (-.10, -.31), (-.32, -.34), (-.52, -.33), (-.62, -.42), (-.56, -.53), (-.36, -.58), (-.12, -.55), (.06, -.57), (.20, -.64), (.40, -.66), (.58, -.58), (.74, -.50), (.90, -.38)]; src = oval(.10, .07, 14, 0, -.70, -.16, .2, 3); pool = smooth(pool)
    tell(m, lobes(1.0, .80, .0, .0, 40, 1), H, .19, 'turf', 'turf', [pool, src], 2, 5, .02, 64, 1.9); pit(m, pool, H, .045, 'earth', 'pool', .3, .96); pit(m, src, H, .04, 'limecrag', 'spring', .3, .9)
    lane(m, [(-.66, -.24), (-.60, -.30), (-.56, -.37)], .05, H + .003, 'spring')
    for p, r, g in ((pool, .035, 1), (src, .03, 1)):
        for i, (x, y) in enumerate(p): i % 3 == 0 and crag(m, x, y, H - .014, r * 1.3, 2, 'limecrag', i)
    # the house
    with m.at(-.10, .18, H, -.10):
        W, D, h1, h2 = .56, .46, .25, .22; m.prism(smooth(quad(0, -.03, W + .30, D + .26)), -.03, .045, 'field', 'court', k=.4, taper=.97); z = .015; m.box(0, 0, z, W, D, .06, 'fieldbig', k=.4); m.box(0, 0, z + .058, W * .985, D * .985, h1 - .058, 'mudbrick', 'roof', k=.5, taper=.985); m.box(0, 0, z + h1 - .016, W * 1.0, D * 1.0, .014, 'timber', k=.2)
        q = z + h1; m.box(-.055, .035, q - .004, W - .12, D - .08, h2, 'mudwash', 'roof', k=.45, taper=.985); m.box(-.055, .035, q + h2 - .05, W - .116, D - .076, .012, '#8f3a2a', k=.2); m.box(-.055, .035, q + h2 - .018, W - .09, D - .05, .024, 'lime', 'lime', k=.3, taper=1.03)
        with m.at(-.055, .035, 0): crown(m, 0, 0, q + h2 + .005, W - .10, D - .06, 'mudwash', .062, .032, .022)
        m.box(-.055, .035, q + h2 + .002, W - .15, D - .11, .006, 'roofpale', k=.3)
        with m.at(0, 0, 0): parapet(m, W * .985, D * .985, q - .002, 'mudbrick', .016, .034)
        windows(m, -W * .46, W * .40, -D / 2 + .0, z + .13, 5, .03, .045); windows(m, -.30, .17, -D / 2 + .074, q + .08, 4, .034, .06)
        with m.at(0, 0, 0, pi / 2): windows(m, -.18, .2, -W / 2, z + .13, 3, .03, .045)
        with m.at(0, 0, 0, -pi / 2): windows(m, -.2, .18, -W / 2, z + .13, 3, .03, .045)
        # the other three sides: shallow brick piers, beam ends, a kitchen door and oven behind, bins, matting aired over the wall, a ladder to the terrace
        with m.at(0, 0, z):
            [m.box(u, D / 2 + .004, .0, .045, .018, h1 - .035, 'mudbrick', k=.5) for u in (-.255, -.085, .085, .255)]; [hole(m, W, D, 2, u, .135, .028, .040, out=.001) for u in (-.17, .17)]; hole(m, W, D, 2, .0, .0, .060, .115, out=.001); hood(m, W, D, 2, .0, .115, .090, o=.018, h=.011)
            stubs(m, W, D, 2, h1 - .045, 9, .026, .011); stubs(m, W, D, 1, h1 - .045, 7, .026, .011); stubs(m, W, D, 3, h1 - .045, 7, .026, .011); rug(m, W, D, 2, .17, h1 + .034, .10, .085, 'red', .016); rug(m, W, D, 3, -.05, h1 + .034, .09, .075, 'linen', .016)
        with m.at(-.055, .035, q): [hole(m, W - .12, D - .08, 2, u, .075, .032, .055, out=.000) for u in (-.15, -.05, .05, .15)]; [hole(m, W - .12, D - .08, s, u, .075, .030, .055, out=.000) for s in (1, 3) for u in (-.1, .1)]
        m.lathe(.13, D / 2 + .075, z - .0, [(.036, 0), (.033, .028), (.018, .044), (.013, .042), (0, .034)], 9, 'clay', k=.1, mats=['clay', 'clay', '#6b3a22', '#e07b2a']); person(m, .07, D / 2 + .075, z, 5, .10, 1.5); logs(m, .235, D / 2 + .035, z, 3, .09, .0095); [jar(m, -.20 - .042 * i, D / 2 + .035, z, .065, mat=['clay', 'claypale'][i % 2]) for i in range(2)]; rungs(m, -.335, .10, z - .0, h1 + .06, -pi / 2, .22, .05)
        # the stair climbs the front wall to a door on the upper floor
        n = 12
        for i in range(n): m.box(-.225 + i * .036, -D / 2 - .045, z, .037, .09, (h1 + .0) * (i + 1) / n, 'mudbrick', 'honeysmall', k=.3)
        m.box(.235, -D / 2 - .045, z, .10, .092, h1 - .002, 'mudbrick', 'honeysmall', k=.3); m.box(-.055 + .15, -D / 2 + .072, q, .055, .012, .10, DARK, k=.1); m.box(-.055 + .15, -D / 2 + .067, q + .10, .085, .02, .012, 'timber', k=.1); m.box(-.255, -D / 2 - .003, z, .05, .012, .11, DARK, k=.1); m.box(-.255, -D / 2 - .006, z + .11, .08, .02, .012, 'timber', k=.1)
        person(m, .06, -D / 2 - .05, z + h1 * .68, 1, .095, -1.5, 'jar'); awning(m, -.16, .07, q + h2 + .006, .19, .17, .085, 'blue'); [jar(m, .05 + .045 * i, .12, q + h2 + .008, .06) for i in range(3)]; person(m, .03, .0, q + h2 + .008, 1, .095, .3)
        # a yard with round grain stores at its side
        for (x, y, w, d) in ((.50, .24, .36, .026), (.67, .02, .026, .44), (.60, -.19, .14, .026)): m.box(x, y, -.03, w, d, .125, 'mudbrick', 'mudwash', k=.35)
        m.prism(quad(.49, .03, .34, .42), -.03, .038, 'court', 'court')
        for i, (x, y) in enumerate(((.42, .14), (.57, .12), (.50, -.01))): m.lathe(x, y, .006, [(.068, 0), (.068, .075), (.05, .125), (.022, .155), (0, .16)], 12, ['mudwash', 'mudpale', 'mudwarm'][i], k=.3); m.box(x, y - .064, .065, .032, .012, .035, DARK, k=.1)
        beast(m, .55, -.12, .008, 'donkey', 2.6, 1.0, 1, 'linen'); person(m, .41, -.12, .008, 2, .10, 1); [jar(m, -.37 + .04 * (i % 2), -.02 + i * .045, .015, .07, mat=['clay', 'claypale'][i % 2]) for i in range(5)]
    # life round the water
    for i, (x, y, h) in enumerate(((.80, .20, .36), (.90, .04, .31), (-.62, .34, .38), (-.76, .14, .33), (.60, .52, .34), (-.42, .58, .32))): datepalm(m, x, y, H, h, i + 1, 10)
    willow(m, -.84, -.34, H, .36, 2); willow(m, .36, .02, H, .30, 5); willow(m, .78, -.60, H - .01, .27, 1)
    for i, (x, y, r, c) in enumerate(((-.50, -.56, .07, 12), (-.66, -.44, .05, 8), (.24, -.66, .07, 12), (.84, -.46, .07, 11), (.90, -.10, .06, 9), (.52, -.05, .05, 7), (.02, -.58, .05, 8), (-.30, -.33, .05, 7), (-.78, -.20, .04, 6))): reeds(m, x, y, H - .03, .13, c, i, r)
    zz = H - .043; boat(m, .36, -.40, zz - .012, .34, .30, None, True); person(m, .28, -.425, zz + .02, 1, .11, 0); m.tube([(.255, -.47, zz), (.235, -.40, zz + .21)], .004, 'timber', 4); person(m, .42, -.38, zz + .02, 0, .10, 1)
    for i, (x, y, t) in enumerate(((-.05, -.43, .3), (.02, -.47, .5), (-.14, -.46, .2), (.66, -.24, 2.6), (.72, -.30, 2.9), (-.40, -.45, 3.4))): duck(m, x, y, zz, .062, t, ['#e9dfca', '#8a6a4a', '#b9a98c'][i % 3], ['#2f5a44', '#e9dfca', '#6b4a34'][i % 3])
    person(m, -.44, -.29, H, 3, .11, .2, 'jar'); person(m, -.53, -.27, H, 2, .11, -.6); lane(m, [(-.38, -.10), (-.44, -.20), (-.47, -.31)], .07, H + .004, 'dust'); [jar(m, -.36 + .045 * i, -.27, H, .06) for i in range(3)]
    plot(m, .62, .33, H, .26, .24, 'flax', 5, -.1, .026, 1)
    beast(m, -.28, -.71, H - .012, 'ox', .2, .95, 1); beast(m, -.06, -.74, H - .014, 'ox', 2.8, .85, 0); person(m, -.17, -.70, H - .006, 4, .11, 0, 'staff')
    for i in range(12): m.bush(.05 + .035 * i, -.76 + .03 * sin(i * 2.3), H - .030, .015, ['anemone', 'flax'][i % 3 == 0], i, seg=5)
    for i, (x, y) in enumerate(((-.92, .0), (.24, .64), (-.06, .68), (-.58, .52))): m.bush(x, y, H - .02, .045, 'oak', i, seg=7); m.bush(x + .05, y - .03, H - .02, .03, 'vine', i + 3, seg=6)
    # behind the house: a bean plot, sheep on the grass, washing between posts, stones at the edge
    plot(m, .10, .60, H, .24, .15, 'vine', 4, .1, .024, 3); line(m, -.24, .61, H, .26, .13, .12, 4, 3); person(m, -.20, .67, H, 0, .105, .2); [ewe(m, x, y, H, .10, t, i, 'sheep', i == 0) for i, (x, y, t) in enumerate(((.40, .62, .4), (.48, .55, 2.0)))]
    for i, (x, y, r) in enumerate(((-.80, .44, .06), (.36, .74, .05), (.86, .38, .06), (-.98, .16, .05))): crag(m, x, y, H - .035, r, 3, 'limecrag', i + 4)
    return m, 1024

def joppa():
    """Joppa about 3,250 years ago: the port on its headland, stepped houses up the hill, and the gate of the Egyptian garrison with the carved stone jambs of Ramesses II"""
    m = Model('joppa'); m.smooth = 56; T = [.10, .185, .27, .355]; n = 44; washes = ('mudwash', 'mudpale', 'lime', 'mudwarm', 'mudwash', 'lime')
    P = [lobes(.84, .64, .12, .05, n, 2), lobes(.63, .44, .19, .11, n, 2.5), lobes(.45, .30, .26, .15, n, 3.1), lobes(.265, .175, .30, .18, n, 3.8)]
    def foot(u, v): i = u * n; q = int(i) % n; f = i - int(i); x, y = (P[0][q][c] * (1 - f) + P[0][(q + 1) % n][c] * f for c in (0, 1)); a = u * 2 * pi; o = (.15 + .05 * sin(a * 3)) * (1 - v); w = 1.1 + .5 * noise3(x * 4, y * 4, v * 2, 3); return x + cos(a) * o * w, y + sin(a) * o * w, -.012 if v == 0 else T[0] * v ** .55 + noise3(x * 9, y * 9, v * 4) * .05 * sin(pi * v)
    m.mesh(foot, 50, 3, lambda x, y, z, f: 'kurkar' if x + .5 * noise3(x * 4, y * 4, z * 7, 2) < .10 else 'tell', k=.35); deck(m, P[0], T[0], 'court')
    for i in (1, 2, 3): b = drystone(m, P[i], T[i - 1] - .004, T[i], 'field', .010, .014, .006, .3); deck(m, b, T[i], 'court')
    G = (.42, -.47); w = inset(P[0], .035)[::2]; c = len(w); skip = [i for i in range(c) if abs((w[i][0] + w[(i + 1) % c][0]) / 2 - G[0]) < .20 and w[i][1] < 0]; sea = [i for i in range(c) if w[i][0] < -.42 and -.24 < w[i][1] < .0]
    wall(m, w, T[0], .080, .040, 'field', 'mudwash', towers=[i for i in range(0, c, 5) if i not in skip and (i - 1) not in skip and i not in sea], tw=.095, gap=skip + sea, step=.13)
    # the Egyptian gate
    with m.at(G[0], G[1] + .01, T[0] - .004, .12, 1.12):
        for s in (-1, 1):
            m.box(s * .185, 0, -.07, .165, .19, .11, 'fieldbig', k=.35, taper=.97); m.box(s * .185, 0, .038, .155, .18, .235, 'mudbrick', 'roof', k=.45, taper=.93); m.box(s * .185, 0, .262, .158, .18, .016, 'lime', k=.2, taper=1.06)
            with m.at(s * .185, 0, .276): crown(m, 0, 0, 0, .150, .17, 'mudwash', .055, .03, .02)
            m.box(s * .078, -.090, 0, .062, .08, .225, 'chalk', k=.6)  # the two stone jambs, carved in rows and picked out in blue and red
            for r in range(7):
                for q in range(2): X = s * .078 + (q - .5) * .026; Z = .022 + r * .028; w2, h2 = [(.016, .007), (.007, .018), (.014, .014), (.016, .005)][int(rnd(r * 2 + q, 5 + s) * 4)]; m.face([(X - w2 / 2, -.1312, Z), (X + w2 / 2, -.1312, Z), (X + w2 / 2, -.1312, Z + h2), (X - w2 / 2, -.1312, Z + h2)], ['#8a5a34', '#2f5d86', '#9b3b2a'][(r + q) % 3], k=.1)
            m.face([(s * .078 - .027, -.1312, .010), (s * .078 + .027, -.1312, .010), (s * .078 + .027, -.1312, .015), (s * .078 - .027, -.1312, .015)], '#8a5a34', k=.1); m.box(s * .042, -.02, .004, .008, .085, .17, 'timber', k=.15, turn=s * .25)
        m.box(0, -.090, .223, .225, .088, .036, 'chalk', k=.6); m.box(0, -.092, .258, .235, .095, .018, 'lime', k=.3, taper=1.08); [m.face([(X - .0045, -.1352, .231), (X + .0045, -.1352, .231), (X + .0045, -.1352, .249), (X - .0045, -.1352, .249)], ['#2f5d86', '#9b3b2a', '#8a5a34'][i % 3], k=.1) for i, X in ((i, -.095 + i * .019) for i in range(11))]
        m.box(0, .03, .22, .21, .14, .05, 'mudwash', 'roof', k=.3); m.box(0, .02, .0, .10, .22, .006, 'pave', k=.3); m.box(0, .080, 0, .212, .046, .225, 'mudbrick', k=.45); hole(m, .2, .106, 0, 0, 0, .125, .20, out=-.108); hole(m, .2, .206, 2, 0, .004, .088, .150); hood(m, .2, .206, 2, 0, .154, .125, o=.014, h=.012); [hole(m, .2, .206, 2, u, .182, .018, .022) for u in (-.07, .07)]
        for s in (-1, 1):  # the towers from inside the town: slits, beam ends, a stair to the roof
            with m.at(s * .185, 0, 0): hole(m, .15, .172, 2, .0, .16, .022, .045); hole(m, .15, .172, 2, s * .035, .0, .034, .075); stubs(m, .15, .172, 2, .118, 5, .018, .009); hole(m, .146, .17, 2 - s, .0, .16, .022, .045)
        R = [(-.065, -.10, .004), (.065, -.10, .004), (.12, -.36, -.10), (-.06, -.38, -.10)]; m.face([R[3], R[2], R[1], R[0]], 'pave', k=.3); m.face([R[0], (-.13, -.10, -.11), R[3]], 'field', k=.3); m.face([R[1], R[2], (.15, -.10, -.11)], 'field', k=.3)
        for s in (-1, 1): person(m, s * .105, -.175, -.03, 1, .085, 0, 'staff')
    # the town going up the hill, house above house
    st = [(x, min(p[1] for p in P[i] if abs(p[0] - x) < .06)) for i, x in ((1, .02), (2, .12), (3, .22))]
    row(m, inset(P[1], -.085), T[0],  .112, .080, .078, washes, 3, .0, 170, 375, [(G[0], G[1] + .06, .17), (st[0][0], st[0][1] - .04, .03)], rear=False)
    for i, a, b in ((1, 168, 372), (2, 160, 385), (3, 150, 400)): row(m, P[i], T[i], .114, .090 if i < 3 else .080, .088, washes, i * 5 + 1, .016, a, b, [(x, y + .03, .025) for x, y in st] + [(x, y - .04, .025) for x, y in st], rear=False)
    for i, a, b, dp in ((1, 32, 165, .064), (2, 28, 158, .060), (3, 42, 148, .070)): row(m, P[i], T[i], .155, dp, .084, washes, i * 7 + 3, .014, a, b, rear=False)
    for i, (x, y) in enumerate(((.30, .17), )): datepalm(m, x, y, T[3], .20, i + 2, 8)
    for (x, y), i in zip(st, (1, 2, 3)): stair(m, x, y - .065, T[i - 1] - .003, .055, .09, T[i] - T[i - 1] + .006, 6, 'honeysmall')
    # the slope behind, outside the wall
    wild(m, foot, [(.10, .45, .17), (.16, .25, .20), (.23, .5, .18), (.29, .22, .22), (.36, .5, .17), (.43, .3, .18)], [(.07, .3), (.13, .5), (.20, .3), (.265, .45), (.32, .35), (.40, .45)], 3, 'kurkar', .05, .032); a = foot(.25, .2); [ewe(m, *foot(u, v), .085, t, i, 'goat', i == 0) for i, (u, v, t) in enumerate(((.255, .25, .5), ))]
    for i, (x, y, t) in enumerate(((-.56, -.02, -1.3), (-.57, .12, -1.5), (-.54, .26, -1.8), (-.44, .41, -2.3), (-.42, -.20, -.7), (-.27, -.29, -.5), (-.12, -.35, -.3))): hut(m, x, y, T[0], .115, .082, .08 + .02 * rnd(i, 4), washes[(i * 2 + 1) % 6], t, i + 80, rear=False)
    person(m, .14, .58, T[0], 4, .08, 1.5, 'jar'); person(m, .40, .58, T[0], 2, .08, -1.5); [jar(m, .24 + .035 * i, .565, T[0], .05) for i in range(3)]
    # the harbour on the sea side
    W = smooth([(-.18, -.90), (-.14, -.62), (-.40, -.40), (-.74, -.14), (-.92, .16), (-1.10, .08), (-1.16, -.22), (-1.12, -.56), (-.92, -.84), (-.60, -1.00), (-.34, -1.00)], 2); m.prism(W, -.012, .026, 'sea', 'sea', k=.5, taper=.97); foam = inset(W, .05)
    for i in range(0, len(W), 1): j = (i + 1) % len(W); W[i][1] < -.1 and W[i][0] < -.3 and m.face([(*foam[i], .0152), (*foam[j], .0152), (*inset(W, .05 + .016 + .012 * rnd(j, 1))[j], .0154), (*inset(W, .05 + .016 + .012 * rnd(i, 1))[i], .0154)], '#cfe9e4')
    A, B = (-.88, -.20), (-.28, -.60); ta = math.atan2(B[1] - A[1], B[0] - A[0]); quay(m, A, B, -.01, .17, .082, 'honeybig'); quay(m, (-.25, -.58), (-.34, -.92), -.01, .085, .070, 'honeybig')
    def on(t, o): return A[0] + (B[0] - A[0]) * t - sin(ta) * o, A[1] + (B[1] - A[1]) * t + cos(ta) * o
    for i in range(5): x, y = on(.06 + .22 * i, -.075); m.tube([(x, y, .0), (x, y, .105)], .008, 'timber', 5)
    for i in range(10): a = 2.5 + i * .23; crag(m, -.65 + cos(a) * .46, -.43 + sin(a) * .47, .0, .075, 1, 'kurkar', i + 2)
    sx, sy = on(.55, -.175); hull, dk = ship(m, .50, .066, .080, sx, sy, .014, ta, 1.1, ('timber', '#9b3b2a', '#d0a552'), n=14, w=4)
    with m.at(sx, sy, .014, ta):
        keel(m, hull)
        m.tube([(0, 0, .03), (0, 0, .36)], .008, 'timber', 6); q9 = m.at(0, 0, 0, .95); q9.__enter__(); m.tube([(0, -.15, .315), (0, -.05, .322), (0, .05, .322), (0, .15, .315)], .006, 'timber', 5); m.tube([(.0, -.14, .303), (0, -.07, .300), (0, 0, .306), (0, .07, .300), (0, .14, .303)], .016, '#efe3c8', 6, k=.1); q9.__exit__(); [m.tube([(0, 0, .35), (q, 0, .12)], .0022, '#c9b48c', 3) for q in (-.22, .22)]
        [jug(m, -.13 + i * .030, (-.02, .02)[i % 2], .055, .055, ['clay', 'claypale'][i % 2]) for i in range(7)]; person(m, .14, 0, .055, 1, .08, 1); person(m, -.17, 0, .06, 2, .08, 1)
    boat(m, -1.00, -.14, .012, .20, 1.2, None, True)
    for i in range(8): x, y = on(.10 + .07 * (i % 4), .035 + .038 * (i // 4)); jug(m, x, y, .074, .058, ['clay', 'claypale'][i % 2])
    for i, (t, o) in enumerate(((.50, -.02), (.80, -.03), (.04, .0))): x, y = on(t, o); person(m, x, y, .074, i, .085, i * 1.4, 'jar' if i % 2 else None)
    for i in range(4): x, y = on(.70 + .055 * (i % 3), .055); m.box(x, y, .074 + (.028 if i == 3 else 0), .042, .034, .028, 'timberpale', k=.1, turn=ta)
    for i, (x, y, h) in enumerate(((.74, -.54, .27), (.86, -.44, .22), (.10, -.60, .24))): datepalm(m, x, y, .0, h, i + 2, 8)
    beast(m, .50, -.90, 0, 'donkey', 1.9, .9, 1, 'linen')
    for i, (x, y) in enumerate(((1.03, -.26), )): oliv(m, x, y, 0, .18, i)
    return m, 1024

def gezer():
    """Gezer: the row of ten tall rough standing stones on its mound, older than anyone could say, with the six-chambered gate, the wall and a few houses behind"""
    m = Model('gezer'); m.smooth = 30; H = .17; top = lobes(.94, .70, 0, .02, 40, 4)
    f = tell(m, top, H, .24, 'tell', 'court', (), 6, 7, .05, 72, 1.6); trail(m, f, .79, .815, .013)
    wild(m, f, [(.05, .45, .18), (.16, .32, .22), (.215, .62, .18), (.27, .28, .22), (.33, .66, .17), (.385, .36, .20), (.445, .6, .16)], [(.08, .3), (.13, .5), (.20, .2), (.30, .5), (.345, .22), (.41, .7), (.47, .35)], 2); track(m, f, .225, .285); a = f(.262, .48); person(m, a[0], a[1], a[2] + .003, 2, .10, 2.8, 'staff'); [ewe(m, *f(u, v), .095, t, i, 'goat', i != 1) for i, (u, v, t) in enumerate(((.235, .40, .4), (.245, .68, 2.2)))]; line(m, .44, .70, H - .004, .22, .10, -.25, 3, 2)
    # the stones stand on a low kerbed bed of pebbles
    bed = [(-.80, -.32), (-.62, -.46), (-.20, -.52), (.30, -.50), (.68, -.38), (.72, -.24), (.40, -.30), (.0, -.33), (-.40, -.29), (-.70, -.20)]; deck(m, bed, H + .005, 'pave', k=.5)
    for i, (a, b) in enumerate(zip(bed, bed[1:] + bed[:1])):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); c = max(2, int(L / .075))
        for q in range(c): t = (q + .5) / c; m.box(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, H - .01, L / c * .9, .035, .024 + .012 * rnd(q, i), 'limecrag', k=.3, turn=math.atan2(b[1] - a[1], b[0] - a[0]) + .2 * (rnd(q, i + 3) - .5), taper=.88)
    X = [-.68, -.545, -.415, -.275, -.135, .015, .165, .315, .46, .595]; hs = [.25, .17, .33, .29, .22, .36, .31, .19, .34, .26]; ws = [.105, .085, .12, .13, .095, .13, .14, .10, .125, .11]
    for i, (x, h, w) in enumerate(zip(X, hs, ws)): y = -.405 + .10 * (x / .7) ** 2 - .0 * i; standing(m, x, y, H - .02, h + .02, w, w * .62, i * 3 + 2, (rnd(i, 4) - .5) * .5, ['limecrag', 'chalk', 'limecrag', 'kurkar'][i % 4]); crag(m, x + .03, y - .04, H, .035, 2, 'limecrag', i)
    # wall and gate
    G = (.17, .10); wl = [(-.02, .13), (-.25, .09), (-.50, .05), (-.74, .05), (-.82, .22), (-.66, .44), (-.36, .58), (.0, .63), (.38, .60), (.68, .46), (.82, .24), (.74, .06), (.55, .06), (.36, .12)]
    wall(m, wl, H, .12, .052, 'field', 'mudwash', False, [2, 3, 5, 7, 9, 11], .12); gate6(m, G[0], G[1] + .07, H, .40, .28, .15, 0, drop=.03)
    lane(m, [(.17, -.07), (.16, -.18), (.10, -.27)], .13, H + .004)
    clad(m, G[0], G[1] + .07, H, .40, .28, .15)
    for i, (x, y, w, d, h) in enumerate(((-.68, .20, .13, .11, .10), (-.54, .17, .12, .12, .12), (-.40, .18, .14, .12, .11), (-.26, .20, .12, .11, .13), (-.13, .22, .11, .12, .10), (-.60, .33, .14, .11, .12), (-.44, .32, .13, .12, .14), (-.28, .34, .15, .12, .11), (-.12, .36, .13, .11, .13), (-.38, .46, .14, .11, .11), (-.20, .49, .15, .11, .12), (.04, .50, .14, .12, .13), (.20, .51, .13, .11, .10), (.36, .48, .14, .12, .12), (.50, .18, .13, .12, .11), (.64, .17, .12, .12, .13), (.52, .32, .14, .12, .12), (.67, .31, .12, .11, .10), (.52, .45, .12, .10, .12))): hut(m, x, y, H, w, d, h, ['mudwash', 'mudpale', 'lime', 'mudwarm', 'mudwash'][(i * 3) % 5], (rnd(i, 3) - .5) * .16 + .04, i * 3 + 1, rear=False)
    # people, for the size of the stones
    for i, (x, y, l) in enumerate(((.09, -.47, None), (-.34, -.48, 'staff'), (.14, -.19, 'jar'), (-.60, -.14, None), (.54, -.12, None), (.24, -.16, None))): person(m, x, y, H + .004, [0, 1, 2, 4, 3, 5][i], .10, [2.6, .5, 0, 1, 4, 1][i], l)
    for i in range(3): beast(m, -.32 + i * .11, -.10 + .03 * (i % 2), H, 'goat', .3 + i, 1.0, i)
    beast(m, .44, -.09, H, 'donkey', 2.9, .95, 1, 'linen')
    for i in range(9): a = f(.715 - .006 * (i % 3) - .012 * (i // 3), .62 - .15 * (i // 3) + .03 * (i % 3)); m.bush(*a, .026, 'vine', i, seg=5, sq=.7)
    for u, v, r in ((.70, .35, .07), (.84, .5, .06), (.88, .25, .08), (.60, .4, .07), (.94, .45, .06)): a = f(u, v); crag(m, a[0], a[1], a[2] - .01, r, 4, 'limecrag', int(u * 50))
    for i in range(14): a = f(.665 + .004 * i, .30 + .25 * rnd(i, 2)); m.bush(a[0], a[1], a[2] - .002, .013, 'anemone', i, seg=5)
    a = f(.806, .45); beast(m, a[0], a[1], a[2] + .006, 'donkey', 1.9, .95, 0, 'clay'); person(m, a[0] + .07, a[1] + .01, a[2], 5, .10, 1)
    for i, (x, y) in enumerate(((-.98, -.20), (-.86, -.56), (1.02, -.22), (.80, -.58), (.98, .34), (-.98, .36))): oliv(m, x, y, .03, .20, i, leaf='almond' if i % 3 == 1 else 'olive')
    return m, 1024

def gibeon():
    """Gibeon: the great round pool cut in the rock with a stair winding down inside its wall, and the wine cellars, bottle-shaped and stopped with stone lids; the hill is cut open to show them"""
    m = Model('gibeon'); m.smooth = 56; H = .42; C = Cut(m, .92, 1.0, -.56, H, .24, .20, 3, .3); px, py, r = -.36, -.06, .355; pool = circle(px, py, r, 36); fy = C.y(H)
    C.hollow(-.70, -H * .2 + .09, [(.024, .17), (.08, .168), (.14, .15), (.19, .118), (.225, .075)], 'limecrag', 'court', 14, .3); m.lathe(-.71, -.49, .018, [(.095, 0), (.095, .018), (.080, .020), (.078, .012), (0, .012)], 14, 'honeysmall', k=.2, mats=['honeysmall', 'honeysmall', 'honeysmall', 'spring']); prof = [(.07, .10), (.10, .125), (.18, .135), (.25, .105), (.30, .055), (.34, .043), (H, .043)]
    for x in (.20, .49, .76): C.hollow(x, 0, prof, 'chalk', 'court', 14)
    mouths = [(.13, -.20), (.36, -.17), (.60, -.20), (.17, .02), (.37, .01)]; openm = [1, 3]; vat = quad(.60, .03, .17, .15, .1)
    holes = [pool, vat] + [circle(*mouths[i], .038, 10) for i in openm]; C.build('limecrag', 'tell', 'court', holes, k=.36)
    for i in openm: pit(m, circle(*mouths[i], .038, 10), H, .13, 'limecrag', DARK, .3)
    skirt(m, lobes(1.12, .38, 0, -.62, 44, 4, .8), 'court', .016, .06)
    # worn rock: beds standing out of the cut face, broken corners, shelves and scrub on the hill behind, a path up it with goats
    ledges(m, [(x, C.y(z) + .012, z, w, .085, h, t) for x, z, w, h, t in ((-.44, .30, .26, .052, .02), (-.16, .345, .30, .050, -.03), (-.80, .355, .22, .046, .05), (-.30, .165, .28, .058, .03), (.00, .205, .20, .050, -.05), (-.02, .075, .24, .060, .04), (-.40, .055, .20, .055, 0))] + [(x, fy + .004, H - .030, w, .075, .046, t) for x, w, t in ((-.86, .17, .1), (.03, .15, -.1), (.385, .085, .1), (.665, .075, 0), (.93, .13, .2))], 'limecrag', 3)
    g = lambda u, v: C.slope(u * 2 * pi, v)
    for e, q in ((0, 1), (.5, -1)): ledges(m, [(a[0] - q * .05, a[1] + .03, a[2] - .05, w, w * .8, h, q * t) for a, w, h, t in ((g(e, .97), .17, .062, .3), (g(e, .70), .19, .085, .9), (g(e, .42), .22, .10, .5), (g(e, .18), .20, .10, 1.2))], 'limecrag', 7 + int(e * 8))
    wild(m, g, [(.07, .45, .20), (.17, .3, .24), (.23, .55, .20), (.285, .25, .24), (.335, .6, .19), (.38, .35, .20), (.43, .7, .17)], [(.05, .65), (.10, .3), (.20, .2), (.21, .74), (.31, .42), (.405, .5), (.45, .3)], 4, 'limecrag', .07, .042)
    track(m, g, .235, .305); a = g(.27, .44); person(m, a[0], a[1], a[2] + .003, 4, .10, 2.8, 'staff'); [ewe(m, *g(u, v), .095, t, i, 'goat', i != 1) for i, (u, v, t) in enumerate(((.25, .36, .4), (.262, .68, 2.2)))]
    # the pool
    pit(m, pool, H, H - .055, 'limecrag', 'pave', .5); m.lathe(px, py, H - .006, [(r + .038, 0), (r + .036, .032), (r + .004, .032), (r + .002, .0)], 36, 'honeysmall', k=.25)
    n = 34
    for i in range(n):
        a = -.15 + i * .158; z = H - .006 - (i + 1) * (H - .065) / n; R0, R1 = r - .002, r - .080; A, B = a, a + .160; f = .054
        Q = [(px + R1 * cos(A), py + R1 * sin(A)), (px + R0 * cos(A), py + R0 * sin(A)), (px + R0 * cos(B), py + R0 * sin(B)), (px + R1 * cos(B), py + R1 * sin(B))]; m.prism(Q, f, z - f, 'honeybig', 'honeysmall', k=.3)
        R2 = R1 - .014; Q = [(px + R2 * cos(A), py + R2 * sin(A)), (px + R1 * cos(A), py + R1 * sin(A)), (px + R1 * cos(B), py + R1 * sin(B)), (px + R2 * cos(B), py + R2 * sin(B))]; m.prism(Q, f, z - f + .034, 'chalk', 'honeysmall', k=.3)
    m.lathe(px + .03, py + .02, .056, [(.125, 0), (.125, .016), (.105, .018), (.103, .004), (0, .004)], 18, 'honeysmall', k=.2, mats=['honeysmall', 'honeysmall', 'honeysmall', 'spring'])
    for i, a in ((3, 0), (9, 1), (15, 2), (22, 5)): t = -.15 + (i + .5) * .158; person(m, px + cos(t) * (r - .042), py + sin(t) * (r - .042), H - .006 - (i + 1) * (H - .065) / n, a, .085, t + (pi if i % 2 else 0), 'jar' if i != 9 else None)
    person(m, px - .10, py - .03, .056, 3, .085, 1.5); jar(m, px - .09, py - .10, .056, .05); person(m, px + r + .09, py - .12, H, 2, .085, -1, 'jar')
    # the cellars: jars below, lids above
    for x in (.20, .49, .76):
        for i in range(6): jug(m, x - .078 + (i % 4) * .052 + (.05 if i > 3 else 0), fy - .030 + (.055 if i > 3 else 0) + .01 * (i % 2), .07, .09, ['clay', 'claypale', 'clay'][i % 3])
    for i, (x, y) in enumerate(mouths):
        m.lathe(x, y, H - .004, [(.062, 0), (.060, .012), (.040, .013), (.038, 0)], 12, 'honeysmall', k=.2)
        if i not in openm: m.lathe(x, y, H + .006, [(.046, 0), (.046, .018), (.014, .022), (.014, .034), (0, .035)], 11, 'limecrag', k=.2)
        else: m.lathe(x + .085, y + .03, H, [(.046, 0), (.046, .018), (.014, .022), (.014, .034), (0, .035)], 11, 'limecrag', k=.2)
    for x in (.20, .49, .76): m.lathe(x + .078, fy + .055, H, [(.046, 0), (.046, .018), (.014, .022), (.014, .034), (0, .035)], 11, 'limecrag', k=.2)
    person(m, .32, -.15, H, 0, .10, 1.5); person(m, .09, .05, H, 4, .10, 1.2); m.tube([(.325, -.16, H + .05), (.36, -.17, H + .02), (.36, -.17, H - .08)], .003, '#c9b48c', 3)
    for i in range(6): jug(m, .43 + (i % 3) * .05, -.07 - (i // 3) * .048, H, .07, ['clay', 'claypale'][i % 2])
    pit(m, vat, H, .035, 'honeysmall', 'wine', .3); m.bush(.64, .05, H - .034, .04, '#54203a', 2, seg=7, sq=.5); [person(m, .56 + .05 * i, .0 + .05 * i, H - .03, 1 + 3 * i, .10, i * 2) for i in range(2)]; m.box(.60, -.085, H, .05, .05, .03, 'honeysmall', k=.2); m.lathe(.60, -.085, H + .03, [(.018, 0), (0, .001)], 8, 'wine')
    # the town behind, and vines on the slope
    plan = [(-.76, .10), (-.62, .32), (-.40, .37), (.30, .16), (.62, .18), (.76, .16), (.58, .34), (.28, .46), (-.16, .48), (-.50, .40), (-.72, .24)]
    for i, (x, y, w, d, h) in enumerate(((-.60, .32, .15, .12, .12), (-.42, .38, .15, .13, .15), (-.24, .41, .15, .12, .11), (-.06, .40, .15, .14, .14), (.12, .38, .15, .13, .12), (.06, .245, .14, .12, .10), (.30, .33, .16, .14, .15), (.47, .29, .13, .12, .11), (.62, .21, .13, .11, .12), (-.33, .53, .15, .12, .12), (-.14, .55, .15, .12, .15), (.05, .53, .15, .12, .11), (.24, .48, .15, .11, .14), (.42, .42, .14, .11, .12))): hut(m, x, y, H, w, d, h, ['mudwash', 'lime', 'mudwarm', 'mudpale', 'mudwash'][i % 5], .12 - i * .03, i * 7 + 2, rear=i in (0, 1, 9, 10, 11, 12, 13))
    for i, (x, y) in enumerate(((-.99, -.44), (1.02, -.36), (-1.02, -.05), (1.03, .0))): oliv(m, x, y, .05, .22, i)
    for i in range(9): m.bush(-.44 + i * .05, -.78 - .05 * (i % 2), .012, .034, 'vine', i, seg=6, sq=.7)
    person(m, .05, -.70, .014, 0, .10, 1.2); beast(m, .30, -.74, .014, 'donkey', .2, 1.0, 0, 'clay'); person(m, .44, -.72, .014, 5, .10, -1); person(m, -.58, -.61, .016, 3, .10, 2.4, 'jar'); person(m, -.78, -.66, .016, 2, .10, 2.9); reeds(m, -.86, -.62, .012, .11, 10, 1, .04)
    for i, (x, r) in enumerate(((-.98, .09), (-.50, .08), (-.36, .11), (-.14, .09), (.02, .07), (.345, .07), (.63, .06), (.94, .10))): crag(m, x, -.575, .008, r, 3, 'limecrag', i * 2 + 1)
    for i in range(7): m.bush(-.95 + i * .30, fy + .02 + .01 * (i % 2), H - .004, .018, 'oak', i, seg=5) if i in (0, 1, 2, 3) else None
    [jar(m, .58 + .045 * i, -.69, .014, .07) for i in range(3)]
    return m, 1024

def jericho():
    """Jericho, the oasis of palms: the round stone tower of the Stone Age with its stair inside, opened at the front, its wall, mudbrick houses on a low mound, and the spring watering green plots"""
    m = Model('jericho'); m.smooth = 32; H = .11; skirt(m, lobes(1.14, .90, 0, -.03, 52, 2), 'turf', .018, .10); deck(m, smooth([(-.95, -.36), (-.60, -.46), (-.20, -.52), (.10, -.64), (.44, -.60), (.50, -.38), (.36, -.24), (.30, .10), (-.9, .1)], 2), .0195, 'dust')
    top = lobes(.62, .44, -.28, .16, 36, 3); f = tell(m, top, H, .14, 'tellbare', 'court', (), 3, 5, .03, 56, 1.5)
    # the tower, with a slot left open to show its stair
    with m.at(-.34, -.22, .012, .02):
        r, h, s, yb = .190, .38, .068, .10; a = math.asin(s / r); A0, A1 = -pi / 2 + a, 3 * pi / 2 - a; m.lathe(0, 0, 0, [(r, 0), (r * .985, h * .3), (r * .95, h * .7), (r * .92, h)], 24, 'fieldbig', k=.34, a0=A0, a1=A1)
        yt = -math.sqrt((r * .92) ** 2 - (s * .92) ** 2); yf = -r * cos(a); T = [(r * .92 * cos(A0 + (A1 - A0) * i / 24), r * .92 * sin(A0 + (A1 - A0) * i / 24)) for i in range(25)] + [(-s * .92, yb), (s * .92, yb)]; deck(m, T, h, 'pave', k=.4)
        for q in (-1, 1): F = [(q * s, yf, 0), (q * s * .92, yt, h), (q * s * .92, yb, h), (q * s, yb, 0)]; m.face(F[::-1] if q < 0 else F, 'field', k=.3)
        m.face([(-s, yb, 0), (s, yb, 0), (s * .92, yb, h), (-s * .92, yb, h)], 'field', k=.3); n = 11
        for i in range(n): m.box(0, yf + .012 + (yb - yf - .012) * (i + .5) / n, 0, s * 1.95, (yb - yf) / n, (h - .012) * (i + 1) / n, 'field', 'honeybig', k=.3)
        for i in range(20): b = A0 + (A1 - A0) * (i + .5) / 20; m.box(cos(b) * r * .87, sin(b) * r * .87, h - .006, .030, .042, .014 + .016 * rnd(i, 2), 'field', k=.25, turn=b, taper=.9)
        person(m, 0, -.045, h * .60, 0, .08, 3.0); person(m, .08, .06, h, 1, .08, .4, 'staff')
    # the old wall running from it
    for pts in ([(-.17, -.225), (-.02, -.265), (.14, -.215), (.27, -.10), (.34, .06), (.335, .22)], [(-.51, -.20), (-.68, -.15), (-.83, -.02), (-.88, .14), (-.82, .32), (-.66, .48), (-.44, .565), (-.18, .575)], [(.335, .22), (.25, .41), (.05, .53)]):
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            L = math.hypot(b[0] - a[0], b[1] - a[1]); t = math.atan2(b[1] - a[1], b[0] - a[0])
            for q in range(3): u = (q + .5) / 3; m.box(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, .0, L / 3 + .012, .062, .155 + .035 * rnd(i * 3 + q, 5), 'fieldbig', 'field', k=.36, turn=t, taper=.9)
    # houses: round ones of the first village, square ones after
    for i, (x, y, r) in enumerate(((-.05, -.09, .075), (.10, .0, .068), (-.56, -.03, .072), (-.71, .09, .066))):
        m.lathe(x, y, H, [(r, 0), (r * 1.0, .055), (r * 1.06, .06), (r * .8, .09), (r * .4, .112), (0, .118)], 14, 'mudwarm', k=.3, mats=['mudbrick', 'thatch', 'mudwarm', 'mudwash', 'mudwash']); m.box(x, y - r, H, .034, .014, .05, DARK, k=.1); m.box(x, y - r - .004, H + .05, .052, .018, .009, 'timber', k=.1)
    for i, (x, y, w, d, h) in enumerate(((-.20, .06, .15, .12, .10), (-.38, .10, .15, .13, .13), (-.02, .12, .14, .12, .11), (.17, .15, .13, .13, .09), (-.57, .17, .15, .13, .11), (-.73, .24, .11, .12, .10), (-.27, .24, .16, .13, .14), (-.08, .28, .15, .13, .11), (.10, .31, .14, .13, .12), (-.45, .31, .14, .12, .10), (-.60, .35, .12, .11, .12), (-.28, .41, .15, .11, .10), (-.10, .43, .13, .10, .12))): hut(m, x, y, H, w, d, h, ['mudbrick', 'mudwash', 'mudwarm', 'mudred', 'mudpale'][i % 5], (rnd(i, 3) - .5) * .2, i * 5 + 1, rear=i > 7)
    # behind: the way up through the gap in the wall, a herd in the shade of the palms, washing, a store of cut fronds
    trail(m, f, .170, .158, .018, 'dust', 9); a = f(.160, .05); person(m, a[0], a[1], .020, 3, .085, 2.6, 'jar'); person(m, .17, .72, .018, 1, .085, .4, 'staff'); [ewe(m, x, y, .018, .085, t, i, ['goat', 'sheep'][i % 2], i != 1) for i, (x, y, t) in enumerate(((.08, .74, .3), (.02, .80, 2.4), (.11, .67, 1.3)))]
    line(m, .24, .58, .018, .22, .09, -.7, 3, 4); logs(m, .34, .66, .016, 3, .13, .010, .9); wild(m, f, [(.24, .35, .15), (.33, .3, .17), (.42, .35, .15), (.09, .3, .14)], [(.20, .1), (.29, .15), (.37, .5), (.45, .15)], 5, 'limecrag', .036, .028)
    # the spring and its channels
    z = .018; sx, sy = .22, -.46; O = oval(.17, .11, 20, 0, sx, sy, .1, 2); m.water(O, z + .010, 'spring')
    for i in range(20): m.box(*O[i], z - .01, .058, .036, .036 + .012 * rnd(i, 3), 'limecrag', k=.25, turn=i * 2 * pi / 20 + pi / 2 + .2 * (rnd(i, 5) - .5), taper=.86)
    def channel(pts, w=.036): lane(m, pts, w, z + .008, 'spring'); [m.box((a[0] + b[0]) / 2 + o * (b[1] - a[1]) / math.hypot(b[0] - a[0], b[1] - a[1]), (a[1] + b[1]) / 2 - o * (b[0] - a[0]) / math.hypot(b[0] - a[0], b[1] - a[1]), z - .005, math.hypot(b[0] - a[0], b[1] - a[1]) + .01, .013, .020, 'earth', k=.2, turn=math.atan2(b[1] - a[1], b[0] - a[0])) for a, b in zip(pts, pts[1:]) for o in (-w * .62, w * .62)]
    channel([(.39, -.43), (.55, -.36), (.66, -.20), (.70, .02), (.70, .26)]); channel([(.38, -.50), (.60, -.54), (.84, -.48)]); channel([(.05, -.50), (-.16, -.58), (-.42, -.57), (-.66, -.50)])
    for x, y, w, d, mt, t in ((.86, -.14, .24, .17, 'vine', .1), (.87, .08, .24, .18, 'barley', .05), (.85, .29, .22, .17, 'flax', -.05), (.53, .02, .22, .18, 'barley', .05), (.52, .24, .24, .18, 'vine', .0), (.52, -.17, .15, .13, 'flax', .3), (.66, -.68, .26, .15, 'vine', .15), (-.34, -.71, .28, .15, 'barley', -.05), (-.66, -.66, .22, .14, 'vine', -.15), (.94, -.36, .15, .12, 'barley', .2)): plot(m, x, y, z, w, d, mt, 5, t, .026, int(x * 30))
    for i, (x, y, h) in enumerate(((.38, -.20, .34), (.46, -.72, .32), (.72, -.35, .34), (.42, .14, .40), (.68, .15, .36), (.99, .00, .36), (.99, .20, .38), (.72, .40, .41), (.52, .42, .36), (.34, .44, .40), (.90, .46, .36), (.18, .62, .40), (-.08, .68, .37), (-.40, .68, .40), (-.66, .60, .36), (-.95, .38, .38), (-1.0, .10, .34), (-.88, -.26, .37), (-.84, -.46, .33), (-.12, -.76, .28), (-.92, -.56, .30), (.90, -.60, .32))): datepalm(m, x, y, z, h, i + 1, 8)
    for i, (x, y, l) in enumerate(((.07, -.38, 'jar'), (.12, -.60, None), (.30, -.62, 'jar'), (-.10, -.50, None), (.60, -.10, None), (-.48, -.71, None), (.78, -.02, None), (-.28, -.42, 'staff'))): person(m, x, y, z, i, .085, i * 1.3, l)
    beast(m, .0, -.42, z, 'donkey', .4, .95, 0, 'clay'); beast(m, -.58, -.38, z, 'goat', .2, 1, 0); beast(m, -.68, -.34, z, 'goat', 1.2, 1, 2)
    return m, 1024

def ekron():
    """Ekron about 2,700 years ago: the olive oil works, a row of pressing rooms with crushing basins and beams weighted with stones, jars by the hundred, donkeys and the town wall"""
    m = Model('ekron'); m.smooth = 74; Z = .035
    f = tell(m, lobes(1.04, .76, 0, .0, 44, 5, .7), Z, .10, 'tellbare', 'court', (), 2, 2, .01, 52, 1.2)
    # the wall behind and at the sides, low in front so the work is seen
    W = [(-.90, -.36), (-.92, .10), (-.84, .50), (-.42, .62), (.04, .64), (.48, .61), (.86, .48), (.93, .08), (.90, -.36)]; wall(m, W[::-1], Z, .15, .055, 'field', 'mudwash', False, [0, 2, 4, 6, 8], .13, step=.105)
    F = [(-.90, -.38), (-.58, -.57), (-.16, -.63)]; E2 = [(.14, -.63), (.58, -.57), (.90, -.38)]
    for L in (F, E2):
        for a, b in zip(L, L[1:]): m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, Z - .03, math.hypot(b[0] - a[0], b[1] - a[1]) + .03, .05, .095, 'field', 'mudwash', k=.35, turn=math.atan2(b[1] - a[1], b[0] - a[0]))
    for s in (-1, 1): tower(m, s * .17 - .01, -.63, Z - .03, .12, .12, .20)
    lane(m, [(-.01, -.74), (-.01, -.58), (-.01, -.40), (-.01, -.08)], .17, Z + .004)
    # the pressing rooms, their roofs left off
    w, d, x0, yb = .425, .36, -.85, .42; h = .125
    m.box(0, yb + .0, Z, 1.72, .034, h * 1.15, 'field', 'mudwash', k=.35)
    for i in range(5): m.box(x0 + i * w, yb - d / 2, Z, .032, d, h * (1 if i % 2 else 1.08), 'field', 'mudwash', k=.3)
    for i in range(4):
        cx = x0 + (i + .5) * w; m.box(cx, yb - d / 2, Z, w - .03, d - .02, .006, 'pave', k=.45); olivepress(m, cx + .0, yb - d * .50 + .01, Z + .006, .80, 0)
        for s in (-1, 1): m.box(cx + s * (w / 2 - .055), yb - d, Z, .10, .03, h * .62, 'field', 'mudwash', k=.3)
        m.box(cx - .145, yb - .055, Z + .004, .09, .055, .045, 'honeybig', 'honeysmall', k=.25); m.box(cx - .145, yb - .055, Z + .048, .065, .034, .003, 'oil', k=.1); person(m, [cx - .165, cx - .03, cx - .165, cx - .01][i], [yb - .21, yb - .30, yb - .22, yb - .09][i], Z + .006, i, .115, i * 1.7)
        for q in (-1, 1): m.tube([(cx + q * w * .5, yb - d + .01, Z + h), (cx + q * w * .5, yb - .01, Z + h * 1.16)], .006, 'timber', 4)
    m.box(x0 + w * .5, yb - .075, Z + h * 1.12, w, .15, .014, 'thatch', 'roof', k=.3); m.box(x0 + w * 3.5, yb - .075, Z + h * 1.12, w, .15, .014, 'thatch', 'roof', k=.3)
    # the lane behind them: slits for air, roof beams, a ladder, pressed-out olive skins for fuel, jars waiting, a donkey and its driver
    with m.at(0, yb, Z): [hole(m, 1.72, .034, 2, u, .075, .030, .032) for u in (-.72, -.50, -.28, -.06, .14, .36, .58, .76)]; stubs(m, 1.72, .034, 2, h * 1.02, 13, .024, .010); hole(m, 1.72, .034, 2, .25, .0, .050, .098); hood(m, 1.72, .034, 2, .25, .098, .075); rug(m, 1.72, .034, 2, -.39, h * 1.15, .085, .06, 'red', .01); rug(m, 1.72, .034, 2, .47, h * 1.15, .08, .07, 'linen', .01)
    rungs(m, -.62, yb + .070, Z, h * 1.35, pi, .28, .05); beast(m, .22, .525, Z, 'donkey', .1, 1.1, 1, 'clay'); person(m, .36, .525, Z, 4, .11, 1.4); person(m, -.30, .52, Z, 0, .11, -1.3, 'jar'); m.bush(-.12, .475, Z, .040, '#3f4128', 3, seg=7, sq=.6); logs(m, .60, .465, Z, 3, .14, .010); [jug(m, -.46 - .046 * i, .462, Z, .075, ['clay', 'claypale'][i % 2]) for i in range(3)]
    wild(m, f, [(.19, .4, .15), (.33, .35, .16), (.11, .35, .14)], [(.15, .3), (.30, .25)], 6, 'limecrag', .036, .028)
    for i, (x, y) in enumerate(((-.50, .74), )): oliv(m, x, y, .010, .20, i + 5)
    # racks of jars
    def rack(x, y, c, turn=0):
        with m.at(x, y, Z, turn):
            L = c * .050 + .02
            for t in range(2): m.box(0, .05 * t, .012 + .062 * t, L, .052, .008, 'timberpale', k=.2); [m.box(0, .05 * t + q * .025, .012 + .062 * t + .022, L, .004, .006, 'timber', k=.2) for q in (-1, 1)]; [jug(m, -L / 2 + .035 + i * .050, .05 * t, .019 + .062 * t, .064, ['clay', 'claypale', 'clay', 'mudred'][int(rnd(i + t * 9, c + int(x * 50)) * 4)]) for i in range(c)]
            for s in (-1, 1): m.box(s * L / 2, .025, 0, .012, .11, .10, 'timber', k=.2)
    for x, y, c, t in ((-.50, -.06, 9, .0), (-.50, -.20, 9, .0), (-.50, -.34, 8, .06), (.50, -.06, 9, .0), (.50, -.20, 9, .0), (.50, -.34, 8, -.06)): rack(x, y, c, t)
    for i in range(8): jug(m, .17 + (i % 4) * .055, -.45 - (i // 4) * .05, Z, .085, ['clay', 'claypale'][i % 2])
    for i, (x, y, t, l) in enumerate(((-.04, -.30, 1.4, 'clay'), (.05, -.50, 1.7, 'thatch'), (.02, -.88, 1.6, 'clay'))): beast(m, x, y, Z if y > -.7 else .012, 'donkey', t, 1.15, i, l)
    for i, (x, y, l) in enumerate(((.06, -.22, None), (-.09, -.42, 'staff'), (-.16, -.13, 'jar'), (.16, -.14, None), (.09, -.84, 'staff'))): person(m, x, y, Z if y > -.7 else .012, i, .115, i * 1.1, l)
    m.bush(-.14, .0, Z, .06, '#5d6238', 1, seg=8, sq=.6); m.bush(.10, .0, Z, .05, '#4a4f2c', 4, seg=8, sq=.6); [m.lathe(x, y, Z, [(.022, 0), (.036, .035), (.03, .036), (0, .028)], 8, 'thatch', k=.1) for x, y in ((-.06, .01), (.03, .01), (-.22, .0))]
    for i, (x, y) in enumerate(((-.74, -.66), (-.46, -.76), (.42, -.77), (.74, -.67))): oliv(m, x, y, .0, .20, i)
    return m, 1024

def bellcaves():
    """The bell caves of Beth Guvrin, cut open at the front: tall pale chambers quarried downward from a hole in the top, men cutting chalk blocks, and a dovecote cave with rows of niches"""
    m = Model('bellcaves'); m.smooth = 40; H = .60; C = Cliff(m, .92, .80, -.40, H, .22, .15, 1); fy = C.y(H)
    def bell(r, t): return [(.030, r), (.10, r * .99), (.19, r * .93), (.28, r * .83), (.37, r * .68), (.45, r * .50), (.52, r * .33), (.57, t), (H, t)]
    C.hollow(-.52, 0, bell(.245, .062), 'chalk', 'dust', 20, .5); C.hollow(.02, .075, bell(.265, .058), 'chalk', 'dust', 22, .5)
    x0, x1, zt, dp = .375, .775, .50, .15; mid = (x0 + x1) / 2; room = [(x0, .02), (x0, zt - .06), (x0 + .05, zt - .015), (mid, zt), (x1 - .05, zt - .015), (x1, zt - .06), (x1, .02)]; more = [circle(-.22, .12, .055, 12), circle(.44, .10, .05, 12)]; C.build('chalk', lambda x, y, z, f: 'tell' if z < .185 else 'chalk', 'turf', more, [room], 44, 7, .6)
    for p in more: pit(m, p, H, .22, 'chalk', DARK, .3, 1.5)
    skirt(m, lobes(1.12, .46, 0, -.44, 48, 3), 'dust', .018, .09)
    # the dovecote
    bk = C.y(.02) + dp
    for a, b in zip(room, room[1:] + room[:1]): m.face([(b[0], C.y(b[1]), b[1]), (a[0], C.y(a[1]), a[1]), (a[0], bk + a[1] * C.lean, a[1]), (b[0], bk + b[1] * C.lean, b[1])], 'chalk', k=.5)
    for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in room]]): a = [room[i] for i in t]; a = a if area(a) > 0 else a[::-1]; m.face([(p[0], bk + p[1] * C.lean, p[1]) for p in a], 'chalk', k=.5)
    for r in range(8):
        m.box(mid, bk + (.075 + r * .046) * C.lean - .005, .075 + r * .046 - .007, .37 if .075 + r * .046 < zt - .07 else .30, .014, .007, 'chalk', k=.3)
        for c in range(9):
            X = mid + (c - 4) * .041; Zz = .075 + r * .046
            if Zz > zt - .07 and abs(c - 4) > 3: continue
            Y = bk + Zz * C.lean - .003; m.face([(X - .013, Y, Zz), (X + .013, Y, Zz), (X + .013, Y + .018 * C.lean, Zz + .018), (X, Y + .030 * C.lean, Zz + .030), (X - .013, Y + .018 * C.lean, Zz + .018)], '#4a3a2b');
        for q in range(3):
            Zz = .075 + r * .046; yy = C.y(Zz) + .035 + q * .038
            if Zz < zt - .09:
                for s, X in ((1, x0 + .002), (-1, x1 - .002)): f = [(X, yy - .012 * s, Zz), (X, yy + .012 * s, Zz), (X, yy + .012 * s, Zz + .018), (X, yy, Zz + .028), (X, yy - .012 * s, Zz + .018)]; m.face(f[::-1] if s > 0 else f, '#4a3a2b')
    for i, (x, y, z) in enumerate(((.47, -.30, .016), (.52, -.33, .016), (.66, -.31, .016), (.60, -.46, .018), (.68, -.50, .018), (.52, -.50, .018))): duck(m, x, y, z, .038, i * 1.3, ['#f3ece0', '#a9a6b0', '#f3ece0'][i % 3], ['#f3ece0', '#6f7686'][i % 2])
    # quarrymen and blocks
    def block(x, y, z, k=1.0, t=0): m.box(x, y, z, .072 * k, .048 * k, .046 * k, 'chalk', '#f4ecd9', k=.35, turn=t, taper=.97)
    def pick(x, y, z, t, c): person(m, x, y, z, c, .125, t); q = m.at(x, y, z, t); q.__enter__(); m.tube([(.022, -.02, .06), (.03, -.085, .13)], .004, 'timber', 4); m.tube([(.005, -.082, .122), (.03, -.086, .135), (.055, -.082, .122)], .005, '#4c4a4a', 4); q.__exit__()
    for i in range(3):
        for q in range(3 - i): block(-.60 + q * .08 + i * .04, -.17, .030 + i * .047, 1, .04 * (q - 1))
    for i in range(2):
        for q in range(4 - i): block(-.08 + q * .08 + i * .04, -.07, .030 + i * .047, 1, .03 * (q - 1))
    pick(-.44, -.25, .030, 2.6, 0); pick(-.64, -.30, .030, -2.6, 3); pick(.12, -.20, .030, 2.7, 2); pick(-.10, -.19, .030, -2.5, 4)
    for i, (x, y, z, t) in enumerate(((-.36, -.52, .018, .1), (-.27, -.53, .018, -.1), (-.18, -.52, .018, .05), (-.32, -.52, .065, 0), (-.23, -.525, .065, .1), (-.36, -.60, .018, .3), (-.70, -.56, .018, .5), (-.60, -.60, .018, -.3), (.28, -.55, .018, .2), (.37, -.56, .018, -.1), (.32, -.55, .065, .1))): block(x, y, z, 1.05, t)
    for x, y, t in ((.10, -.58, .2), (-.12, -.64, 2.9)): beast(m, x, y, .016, 'donkey', t, 1.25, 0); [m.box(x - sin(t) * s * .04, y + cos(t) * s * .04, .065, .055, .03, .042, '#f4ecd9', k=.1, turn=t) for s in (-1, 1)]
    for i, (x, y, l) in enumerate(((.20, -.62, 'staff'), (-.02, -.66, None), (-.48, -.56, None), (.44, -.52, None))): person(m, x, y, .016, i + 1, .125, i * 1.9, l)
    for i in range(14): a = i * 2.4; crag(m, -.25 + cos(a) * .03 * i, -.42 + sin(a) * .008 * i, .014, .022, 1, 'chalk', i)
    # above: a hoist over the light hole, and the green hill
    ox, oy = .02, fy + .075
    for a in range(3): m.tube([(ox + cos(a * 2.1 + .5) * .10, oy + sin(a * 2.1 + .5) * .10, H), (ox, oy, H + .20)], .006, 'timber', 5)
    m.tube([(ox, oy, H + .19), (ox, oy, .30)], .0035, '#c9b48c', 4); m.lathe(ox, oy, .25, [(.02, 0), (.036, .04), (.03, .041), (0, .03)], 8, 'thatch', k=.1); m.tube([(ox, oy, H + .185), (ox + .15, oy + .03, H + .06)], .003, '#c9b48c', 3); person(m, ox + .165, oy + .035, H, 0, .125, 1.6)
    m.lathe(ox, oy, H - .003, [(.082, 0), (.078, .016), (.060, .016), (.058, 0)], 14, 'chalk', k=.2)
    for i in range(7): block([-.34, -.26, -.30, .26, .34, .30, .22][i], fy + [.08, .09, .085, .10, .10, .10, .18][i], H + (.046 if i in (2, 5) else 0), 1, .1 * i)
    brow(m, .11, .15, .20, .085, 'turf', 4, 18, 5, H - .012, .3); brow(m, -.56, .04, .22, .075, 'turf', 9, 18, 5, H - .012, .3, .2, .8)
    for p in more: cx, cy = (sum(q[c] for q in p) / 12 for c in (0, 1)); m.lathe(cx, cy, H - .003, [(.078, 0), (.074, .014), (.056, .014), (.054, 0)], 12, 'chalk', k=.2)
    # behind: shelves with scrub, blocks fallen at the foot, a path, a herd boy
    g = lambda u, v: C.slope(u * 2 * pi, v)
    wild(m, g, [(.06, .04, .22), (.13, .03, .26), (.19, .05, .20), (.30, .03, .26), (.37, .05, .22), (.44, .04, .22), (.16, .50, .18), (.33, .50, .20), (.24, .22, .18)], [(.05, .12), (.085, .24), (.15, .09), (.20, .25), (.29, .13), (.36, .26), (.41, .08), (.465, .20), (.07, .50), (.11, .53), (.21, .49), (.31, .52), (.43, .50), (.14, .79), (.345, .80), (.45, .78)], 3, 'chalk', .09, .042)
    [ewe(m, *g(u, v), .11, t, i, 'goat', i != 1) for i, (u, v, t) in enumerate(((.262, .50, .2), (.285, .22, 2.9), (.18, .16, .5)))]; a = g(.245, .50); person(m, a[0], a[1], a[2] + .002, 4, .125, 2.9, 'staff')
    for i, (x, y, h) in enumerate(((-.70, -.10, .20), (-.56, .05, .22), (.11, .16, .22), (-.06, .30, .20), (.66, -.06, .20), (.62, .14, .22))): oliv(m, x, y, H + (.05 if i in (1, 2) else -.01), h, i, leaf='olive' if i % 2 else 'oak')
    for i, (x, y) in enumerate(((-1.06, -.36), (1.04, -.34), (.84, -.62), (-.88, -.60))): oliv(m, x, y, .01, .24, i + 2)
    for i, x in enumerate((-.86, -.74, -.30, -.18, .24, .36, .50, .70, .84)): crag(m, x, fy + .03, H - .006, .07, 3, 'chalk', i * 3 + 1); i % 2 and m.bush(x + .05, fy + .035, H - .012, .03, 'oak', i, seg=6)
    for i, (x, r) in enumerate(((-.94, .11), (-.80, .07), (-.25, .06), (.31, .07), (.86, .10), (.98, .08))): crag(m, x, -.41, .008, r, 3, 'chalk', i * 2 + 1)
    for i in range(10): m.bush(-.62 + .13 * i, -.02 + .16 * rnd(i, 3), H - .004, .014, 'anemone', i, seg=5)
    return m, 1024
