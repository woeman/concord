"""Pieces that the Israel models share: mounds, stone walls and gates, mudbrick houses, packed towns, trees, people, animals and boats.
x right, y away from the viewer, z up. The game looks from -y and above, so the best side of every model faces -y."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from kit import *

_box = Model.box
def _uneven(s, x, y, z, w, d, h, *a, **k): s.boxes = getattr(s, 'boxes', 0) + 1; return _box(s, x, y, z, w, d, h + .003 * (s.boxes * .618 % 1), *a, **k)  # no two tops at one height: faces that share a plane bake black
Model.box = _uneven
DARK = '#33241c'
CLOTHES = ['#9b3b32', '#ece2cc', '#3f6186', '#c08a3e', '#7c8a52', '#e6d3ae', '#6c3a5a']

def area(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))) / 2
def oval(rx, ry, n, a0=0, x=0, y=0, wob=0, seed=0): return [(x + cos(a0 + i * 2 * pi / n) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a0 + i * 2 * pi / n) * ry * (1 + wob * (rnd(i, seed) - .5))) for i in range(n)]
def circle(x, y, r, n=20): return oval(r, r, n, 0, x, y)
def quad(x, y, w, d, turn=0): c, s = cos(turn), sin(turn); return [(x + a * c - b * s, y + a * s + b * c) for a, b in ((-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2))]
def inset(pts, d):
    """a plan drawn in by d on every side"""
    p = pts if area(pts) > 0 else pts[::-1]; n = len(p); o = []
    for i in range(n):
        a, b, c = p[i - 1], p[i], p[(i + 1) % n]; u = Vector((b[0] - a[0], b[1] - a[1])).normalized(); v = Vector((c[0] - b[0], c[1] - b[1])).normalized(); m = Vector((-u.y - v.y, u.x + v.x)); m = m.normalized() * (d / max(.45, m.normalized().dot(Vector((-u.y, u.x))))); o.append((b[0] + m.x, b[1] + m.y))
    return o
def inside(p, x, y):
    c = False
    for (a, b), (e, f) in zip(p, p[1:] + p[:1]):
        if (b > y) != (f > y) and x < (e - a) * (y - b) / (f - b) + a: c = not c
    return c

# ---------- ground ----------
def deck(m, plan, z, mat, holes=(), k=.5):
    """a level floor with holes left in it"""
    every = [plan if area(plan) > 0 else plan[::-1]] + [h if area(h) < 0 else h[::-1] for h in holes]; flat = [p for q in every for p in q]
    for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]): a = [flat[i] for i in t]; a = a if area(a) > 0 else a[::-1]; m.face([(p[0], p[1], z) for p in a], mat, k=k)
def pit(m, plan, z, depth, mat, floor=None, k=.3, taper=1.0):
    """the sides and bottom of a hole left by deck()"""
    p = plan if area(plan) > 0 else plan[::-1]; n = len(p); cx = sum(q[0] for q in p) / n; cy = sum(q[1] for q in p) / n; lo = [(cx + (q[0] - cx) * taper, cy + (q[1] - cy) * taper) for q in p]
    for i in range(n): j = (i + 1) % n; m.face([(*p[i], z), (*p[j], z), (*lo[j], z - depth), (*lo[i], z - depth)], mat, k=k)
    deck(m, lo, z - depth, floor or mat, k=k)
def tell(m, top, h, out=.34, mat='tell', floor='court', holes=(), seed=0, rows=7, rough=.05, n=72, steep=1.5):
    """a city mound: a plan at height h with worn slopes running out to the ground by `out`. holes: plans left open in the top, for pit()"""
    p = top if area(top) > 0 else top[::-1]; L = [0]
    for a, b in zip(p, p[1:] + p[:1]): L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    def along(u):
        d = (u % 1) * L[-1]; i = max(j for j in range(len(p)) if L[j] <= d + 1e-9); t = (d - L[i]) / (L[i + 1] - L[i]); a, b = p[i], p[(i + 1) % len(p)]; return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
    cx = sum(q[0] for q in p) / len(p); cy = sum(q[1] for q in p) / len(p)
    def f(u, v):
        x, y = along(u); dx, dy = x - cx, y - cy; l = math.hypot(dx, dy); g = 1 - v; w = fbm(x * 2.4 + seed * 3, y * 2.4, 0, seed); gully = abs(noise3(x * 7, y * 7, 0, seed + 5)) * g * (1 - g) * .5; r = out * g ** .92 * (1 + w * .5); e = 1 + r / l
        return (cx + dx * e, cy + dy * e, max(-.012 if v == 0 else .0, h * v ** (1 / steep) * (1 - gully) + fbm(x * 5, y * 5, v * 3, seed + 2) * rough * g * v * 4))
    m.mesh(f, n, rows, mat, k=.6, uv=(max(2, round(L[-1] * 1.25 / .6)), max(1, math.hypot(h, out) / .6))); P = [f(i / n, 1)[:2] for i in range(n)]; deck(m, P, h - .001, floor, holes)
    return f
def apron(m, rx, ry, mat='court', n=36, seed=0, h=.016, wob=.16, x=0, y=0):
    """a thin skirt of trodden ground that runs out to nothing, so a piece grows out of the land"""
    P = [(x + cos(a) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a) * ry * (1 + wob * (rnd(i, seed) - .5))) for i, a in ((i, i * 2 * pi / n) for i in range(n))]; I = [(x + (p[0] - x) * .84, y + (p[1] - y) * .84) for p in P]
    for i in range(n): j = (i + 1) % n; m.face([(*P[i], -.012), (*P[j], -.012), (*I[j], h), (*I[i], h)], mat, k=.5)
    deck(m, I, h, mat); return h
def stair(m, x, y, z, w, run, rise, n, mat='honeysmall', turn=0):
    """n steps climbing away from the viewer"""
    with m.at(x, y, z, turn):
        for i in range(n): m.box(0, (i + .5) * run / n, 0, w, run / n, rise * (i + 1) / n, mat, k=.25)

# ---------- walls and gates ----------
def merlons(m, x0, x1, y, z, n, w, h, d, mat, k=.3):
    for i in range(n): m.box(x0 + (x1 - x0) * (i + .5) / n, y, z, w, d, h, mat, k=k, taper=.9)
def crown(m, x, y, z, w, d, mat, step=.07, h=.03, t=.02, turn=0):
    """battlements all round a flat top"""
    with m.at(x, y, z, turn):
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): merlons(m, -a / 2, a / 2, -b / 2 + t / 2, 0, max(2, round(a / step)), step * .58, h, t, mat)
def tower(m, x, y, z, w, d, h, foot='field', wall='mudwash', turn=0, k=.3, cap=True, split=.42):
    """a square tower: stone below, plastered brick above, battlements"""
    with m.at(x, y, z, turn): m.box(0, 0, 0, w, d, h * split, foot, k=k, taper=.97); m.box(0, 0, h * split - .002, w * .95, d * .95, h * (1 - split), wall, 'roof', k=k, taper=.97); m.box(0, 0, h * .93, w * 1.0, d * 1.0, h * .04, 'timber', k=.2); cap and crown(m, 0, 0, h * .998, w * .94, d * .94, wall, min(.05, w / 3), min(.024, w * .2), .016)
def wall(m, pts, z, h, t=.05, foot='field', body='mudwash', closed=True, towers=(), tw=.13, td=None, th=1.45, step=.055, gap=()):
    """a town wall along a plan: stone below and plastered brick above, a walk along the top, battlements on the outer side. towers: which corners carry one. gap: which sides are left open"""
    P = pts if area(pts) > 0 else pts[::-1]; n = len(P); S = range(n if closed else n - 1)
    for i in S:
        if i in gap: continue
        (a, b), (c, d) = P[i], P[(i + 1) % n]; L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, z, math.atan2(d - b, c - a)): m.box(0, 0, -.02, L + t * .7, t, h * .45 + .02, foot, k=.3); m.box(0, 0, h * .45 - .002, L + t * .6, t * .92, h * .55, body, 'roof', k=.3); merlons(m, -L / 2, L / 2, -t / 2 + .012, h * .998, max(1, round(L / step)), step * .58, .022, .016, body)
    for i in towers: a, b = P[i]; c, d = P[(i + 1) % n]; e, f = P[i - 1]; tower(m, a, b, z - .02, tw, td or tw, h * th, foot, body, math.atan2(d - f, c - e))
def rarch(w, spring, n=9, base=0, x=0): r = w / 2; return [(x - r, base)] + [(x - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, base)]
def gate6(m, x, y, z, w, d, h, turn=0, mat='honey', wallm='mudwash', drop=.02):
    """a six-chambered gate: three rooms on each side of a paved passage, two towers in front. Open to the sky, so the plan can be read from above"""
    with m.at(x, y, z, turn):
        p = w * .24; m.box(0, 0, 0, w * .98, d, .012, 'pave', k=.2); side = (w - p) / 2
        for s in (-1, 1):
            cx = s * (p / 2 + side / 2); m.box(s * (w / 2 - .022), 0, 0, .044, d, h * .8, mat, k=.25)
            for i in range(4): yy = -d / 2 + .022 + (d - .044) * i / 3; m.box(cx - s * .004, yy * .985, 0, side - .012, .044, h * .8 - .004, mat, 'roof', k=.25)
            tower(m, s * (p / 2 + side * .52), -d / 2 - .05, 0, side * 1.02, .14, h * 1.25, mat, wallm, 0, .25); m.box(s * (p / 2 + side * .52), -d / 2 - .05, -drop, side * 1.08, .15, drop + .004, 'field', k=.25, taper=.95)
        m.box(0, -d / 2 - .03, h * .70, p * 1.1, .09, h * .3, wallm, 'roof', k=.25); merlons(m, -p / 2, p / 2, -d / 2 - .065, h * .998, 3, p * .2, .03, .018, wallm)
        with m.at(0, -d / 2 - .052, 0): m.slab(rect(-p / 2, 0, p / 2, h * .72), [rarch(p * .74, h * .4)], .05, mat, k=.25)
        for s in (-1, 1): m.box(s * p * .30, -d / 2 + .035, .01, p * .05, p * .44, h * .55, 'timber', k=.15, turn=s * .3)

# ---------- columns ----------
def column(m, x, y, z, h, r, mat='honeybig', cap='plain', seg=14, flutes=False):
    """plain (a block), leaf (Corinthian), or volute (the curling capital of the kingdoms of Israel and Judah, on a square pier)"""
    if cap == 'volute':
        m.box(x, y, z, r * 2.2, r * 2, h - r * 2.3, mat, k=.2); t = z + h - r * 2.3; m.box(x, y, t, r * 2.5, r * 2.1, r * .25, mat, k=.1); m.prism([(x - r * .5, y - r), (x + r * .5, y - r), (x + r * .5, y + r), (x - r * .5, y + r)], t + r * .25, r * 1.5, mat, k=.1)
        for s in (-1, 1):
            with m.at(x + s * r * 1.15, y - r * 1.0, t + r * 1.15, 0, 1, pi / 2): m.lathe(0, 0, 0, [(r * .85, -r * 2), (r * .85, 0), (r * .6, r * .1), (r * .5, -.0), (r * .25, r * .12), (0, r * .12)], 12, mat, k=.1)
        m.box(x, y, z + h - r * .5, r * 4.3, r * 2.2, r * .5, mat, k=.1); return
    m.lathe(x, y, z, [(r * 1.4, 0), (r * 1.4, r * .4), (r * 1.15, r * .6), (r, r)], seg, mat, k=.2); m.lathe(x, y, z + r, [(r, 0), (r * .96, h * .5), (r * .84, h - r * 3)], seg, mat, k=.25, plan=(lambda a: 1 - .06 * abs(sin(a * seg / 4))) if flutes else None); t = z + h - r * 2.1
    m.lathe(x, y, t, [(r * .84, 0), (r * .98, r * .3), (r * 1.05, r * .9), (r * 1.55, r * 1.6)], seg, mat, k=.2, plan=(lambda a: 1 + .12 * cos(a * 8)) if cap == 'leaf' else None); m.box(x, y, z + h - r * .55, r * 3, r * 3, r * .55, mat, k=.2)

# ---------- houses ----------
def windows(m, x0, x1, y, z, n, w=.022, h=.03):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; m.box(x, y, z, w, .006, h, DARK, k=.1); m.box(x, y - .002, z + h, w * 1.5, .012, .007, 'timber', k=.1)
def parapet(m, w, d, z, wash, t=.013, h=.022):
    for s in range(4):
        a, b = (w, d) if s % 2 == 0 else (d, w)
        with m.at(0, 0, z, s * pi / 2): m.box(0, -b / 2 + t / 2, 0, a - (t * 2.1 if s % 2 else 0), t, h, wash, k=.2)
def house(m, x, y, z, w, d, h, wash='mudwash', turn=0, seed=0, foot='field', upper=None, door=True, things=True, roof='roof'):
    """a flat-roofed house: stone footing, plastered brick, beam ends under the roof, a low wall round it, and the life that goes on up there"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h * .26, foot, k=.3); m.box(0, 0, h * .26 - .002, w * .985, d * .985, h * .74, wash, roof, k=.35, taper=.985); parapet(m, w * .97, d * .97, h - .001, wash)
        for q in range(max(2, int(w / .05))): m.box(-w * .44 + q * w * .88 / max(1, int(w / .05) - 1), -d / 2 - .004, h - .028, .008, .02, .008, 'timber', k=.1)
        if door: dx = (rnd(seed, 1) - .5) * w * .4; m.box(dx, -d / 2 - .002, 0, .036, .01, min(.07, h * .62), DARK, k=.1); m.box(dx, -d / 2 - .005, min(.07, h * .62), .052, .014, .009, 'timber', k=.1)
        for s in range(1, 4):
            a, b = (w, d) if s % 2 == 0 else (d, w)
            with m.at(0, 0, 0, s * pi / 2): windows(m, -a * .4, a * .4, -b / 2 * .99 - .001, h * .55, 1 if a < .16 else 2, .02, .026)
        up = upper if upper is not None else rnd(seed, 2) > .55
        if up: q = 1 if rnd(seed, 3) > .5 else -1; house(m, q * w * .2, d * .18, h - .002, w * .54, d * .58, h * .62, wash, 0, seed + 31, foot=wash, upper=False, things=False)
        if things:
            k = rnd(seed, 4)
            if k < .3: awning(m, -w * .22, -d * .12, h, w * .42, d * .5, .05, ['red', 'linen', 'blue', 'ochre'][int(rnd(seed, 5) * 4)])
            elif k < .5: m.box(-w * .2, -d * .15, h + .001, w * .36, d * .36, .006, ['figs', 'flour', 'barley'][int(rnd(seed, 6) * 3)], k=.2)
            elif k < .75: [jar(m, -w * .3 + i * .032, -d * .3, h, .04, mat=['clay', 'claypale'][i % 2]) for i in range(3)]
def awning(m, x, y, z, w, d, h, cloth='red', turn=0):
    with m.at(x, y, z, turn):
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * w * .46, b * d * .46, 0), (a * w * .46, b * d * .46, h)], .004, 'timber', 4)
        f = lambda u, v: ((u - .5) * w, (v - .5) * d, h - .02 * sin(pi * u) * sin(pi * v) + .004); m.mesh(f, 4, 3, cloth, k=.2, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .004))(f(1 - u, v)), 4, 3, cloth, k=.2, uv=(1, 1))
def fourroom(m, x, y, z, w, d, h, wash='mudwash', turn=0, seed=0, pillars='honey'):
    """the 'four-room' house of the Iron Age hill country: an open yard between two pillared side rooms, a broad room across the back"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .01, 'court', k=.3); b = d * .32; house(m, 0, d / 2 - b / 2, 0, w, b, h * 1.25, wash, 0, seed, upper=False, door=False)
        for s in (-1, 1):
            m.box(s * (w / 2 - .012), -b / 2, 0, .024, d - b, h, 'field', wash, k=.25); rw = w * .27
            for i in range(3): m.box(s * (w / 2 - rw), -d / 2 + .04 + (d - b - .06) * i / 2, .008, .022, .022, h * .84, pillars, k=.15)
            m.box(s * (w / 2 - rw / 2), -b / 2 - (.03 if s > 0 else -.0), h * .84, rw + .03, (d - b) * (.99 if s < 0 else .8), .016, 'roof', k=.3)
        for s in (-1, 1): m.box(s * (w * .5 + .036) / 2, -d / 2 + .016, 0, w / 2 - .046, .024, h * .9, 'field', wash, k=.25)
        m.lathe(w * .02, -d * .12, .009, [(.026, 0), (.022, .02), (.012, .03), (.009, .024), (0, .022)], 9, 'clay', k=.1); jar(m, -.05, d * .1, .01, .05); jar(m, -.02, d * .12, .01, .045); m.box(.05, -d * .02, .01, .03, .018, .012, 'basalt', k=.1)
def packed(m, plan, z, size=.15, gap=.018, seed=0, h=(.10, .16), washes=('mudwash', 'mudpale', 'mudwarm', 'lime', 'mudwash'), turn=0, keep=(), lanes=.35, foot='field', most=99, solid=()):
    """houses fitted close together inside a plan, in crooked rows with lanes between. keep: circles (x, y, r) and solid: plans, to leave free. Gives back how many"""
    xs = [p[0] for p in plan]; ys = [p[1] for p in plan]; R = max(max(xs) - min(xs), max(ys) - min(ys)) * .75; cx, cy = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2; n = 0; c, s = cos(turn), sin(turn); v = -R; row = 0
    while v < R:
        dp = size * (.85 + .3 * rnd(row, seed)); u = -R + rnd(row, seed + 1) * size; tries = 0
        while u < R:
            w = size * (.8 + .6 * rnd(int(u * 97), row + seed)); uu, vv = u + w / 2, v + dp / 2 + (rnd(int(u * 31), seed) - .5) * .02; x, y = cx + uu * c - vv * s, cy + uu * s + vv * c; was = u; u += w + gap * (3.2 if rnd(int(u * 53), seed + 3) < lanes * .5 else 1)
            if n >= most or not all(inside(plan, *p) for p in quad(x, y, w * .96, dp * .96, turn)) or any(math.hypot(x - a, y - b) < r + max(w, dp) * .55 for a, b, r in keep) or any(inside(q, *p) for q in solid for p in quad(x, y, w * 1.05, dp * 1.05, turn) + [(x, y)]): u = was + size * .17; continue
            house(m, x, y, z, w, dp, h[0] + (h[1] - h[0]) * rnd(n, seed + 5), washes[int(rnd(n, seed + 6) * len(washes))], turn + (rnd(n, seed + 7) - .5) * .05, seed * 50 + n, foot); n += 1
        v += dp + gap * (3.4 if rnd(row, seed + 9) < lanes else 1); row += 1
    return n
def stables(m, x, y, z, w, d, h, turn=0, bays=9):
    """a long pillared hall: a paved aisle between two rows of pillars with mangers, its roof left off over the aisle to show them"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .01, 'pave', k=.2)
        for s in (-1, 1): m.box(0, s * (d / 2 - .014), 0, w, .028, h, 'field', 'mudwash', k=.25); m.box(s * (w / 2 - .014), 0, 0, .028, d - .05, h, 'field', 'mudwash', k=.25)
        for s in (-1, 1):
            for i in range(bays): px = -w / 2 + .05 + (w - .1) * i / (bays - 1); m.box(px, s * d * .17, .008, .02, .02, h * .8, 'honey', k=.12); i < bays - 1 and m.box(px + (w - .1) / (bays - 1) / 2, s * d * .17, .008, (w - .1) / (bays - 1) * .55, .024, h * .3, 'honeysmall', k=.12)
            m.box(0, s * d * .335, h * .95, w * .985, d * .31, .014, 'roof', k=.35)

# ---------- small things ----------
def jar(m, x, y, z, h=.05, lean=0, mat='clay', turn=0):
    """a storage jar: shoulders, pointed foot, two handles"""
    with m.at(x, y, z, turn, h / .05, lean): m.lathe(0, 0, 0, [(.004, 0), (.013, .014), (.017, .031), (.013, .041), (.006, .045), (.008, .05), (0, .049)], 8, mat, k=.1); [m.tube([(q * .014, 0, .036), (q * .02, 0, .043), (q * .008, 0, .047)], .0022, mat, 3) for q in (-1, 1)]
def person(m, x, y, z, c=0, h=.085, turn=0, load=None):
    """someone at work, seen from a long way up. load: 'jar' on the head, 'staff' in the hand"""
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.016, .035), (.018, .058), (.007, .066)], 8, CLOTHES[c % 7], k=.1); m.lathe(0, 0, .063, [(.006, 0), (.0105, .009), (.0095, .018), (0, .024)], 8, ['#33231b', '#e9dcc0', '#33231b', '#9b3b32'][c % 4], k=.1); m.box(0, -.0085, .069, .011, .005, .011, '#a9744c')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTHES[c % 7], 5)
        if load == 'jar': jar(m, 0, 0, .086, .04)
        if load == 'staff': m.tube([(.024, -.014, 0), (.022, -.012, .09)], .0025, 'timber', 4)
def beast(m, x, y, z, kind='sheep', turn=0, k=1.0, seed=0, load=None):
    """sheep, goat, donkey, ox or camel, head towards +x. load: a colour or surface for packs on its back"""
    L, H, B, N, hide, leg = {'sheep': (.06, .034, .021, .016, '#efe6d2', '#4a3a30'), 'goat': (.055, .036, .016, .022, ['#3a2c26', '#6b4a34', '#d9c7a6'][seed % 3], '#2c211c'), 'donkey': (.085, .058, .02, .038, '#8d7d70', '#6c5d52'), 'ox': (.11, .062, .03, .026, ['#9a5a34', '#c49a6a'][seed % 2], '#6d3f26'), 'camel': (.12, .1, .026, .062, '#c89c64', '#b08450')}[kind]
    with m.at(x, y, z, turn, k):
        bump = lambda t: (.022 * math.exp(-((t - .5) / .16) ** 2) if kind == 'camel' else 0); n = 7; P = [(L * (i / n - .5), 0, H + bump(i / n) * .7) for i in range(n + 1)]; rr = [B * (.35 + .65 * sin(pi * min(1, max(0, (i / n) * .86 + .1))) ** .5) + bump(i / n) * .5 for i in range(n + 1)]
        rings = [[(p[0], cos(j * pi / 4) * r, p[2] + sin(j * pi / 4) * r * .95) for j in range(8)] for p, r in zip(P, rr)]
        for i in range(n):
            for j in range(8): q = (j + 1) % 8; m.face([rings[i][j], rings[i][q], rings[i + 1][q], rings[i + 1][j]], hide, k=.1)
        m.face(rings[0][::-1], hide); m.face(rings[-1], hide); hx, hz = L * .5 + N * .55, H + N * (1.0 if kind != 'ox' else .35)
        m.tube([(L * .40, 0, H + B * .2), (L * .5 + N * .25, 0, H + N * (.35 if kind == 'camel' else .5)), (hx, 0, hz)], B * .52, hide, 6, r1=B * .36); m.tube([(hx - B * .1, 0, hz + B * .1), (hx + B * .9, 0, hz - B * .25)], B * .42, hide, 6, r1=B * .26)
        for a in (-1, 1):
            m.tube([(hx, a * B * .3, hz + B * .25), (hx - B * .1, a * B * (.5 if kind != 'donkey' else .35), hz + B * (.45 if kind != 'donkey' else 1.1))], B * .12, hide, 4, r1=.001)
            if kind in ('ox', 'goat'): m.tube([(hx, a * B * .22, hz + B * .35), (hx - B * .1, a * B * .6, hz + B * .8), (hx - B * (.1 if kind == 'ox' else .7), a * B * .6, hz + B * 1.2)], B * .09, '#d8cbb0', 4, r1=.001)
            for b in (-1, 1): m.tube([(b * L * .36, a * B * .5, H), (b * L * .36 + .002, a * B * .5, 0)], B * .2, leg, 4, r1=B * .13)
        m.tube([(-L * .5, 0, H + B * .4), (-L * .56, 0, H - B * .5)], B * .1, leg, 4)
        if load:
            m.box(0, 0, H + B * .72 + (.016 if kind == 'camel' else 0), L * .5, B * 2.1, .006, 'red', k=.1)
            for a in (-1, 1): m.box(0, a * B * 1.35, H - B * .6, L * .46, B * .8, B * 1.5, load, k=.1, bev=.003)
def tent(m, x, y, z, w, d, h, turn=0, cloth='goathair'):
    """a long low tent of goat hair on poles, its front open"""
    with m.at(x, y, z, turn):
        f = lambda u, v: ((u - .5) * w, (v - .5) * d, h * (.30 + .70 * (1 - abs(v - .42) * 1.45) * (.84 + .16 * abs(cos(u * pi * 2.5))))); m.mesh(f, 12, 6, cloth, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .005))(f(1 - u, v)), 12, 6, cloth, k=.3, uv=(1, 1))
        for s in (-1, 1): m.both([(s * w / 2, -d * .2, 0), (s * w / 2, d / 2, 0), (s * w / 2, d / 2, h * .3), (s * w / 2, -d * .08, h * .92)], cloth, k=.2)
        m.both([(-w / 2, d / 2, 0), (w / 2, d / 2, 0), (w / 2, d / 2, h * .32), (-w / 2, d / 2, h * .32)], cloth, k=.3); m.box(0, .02, 0, w * .92, d * .6, .006, 'red', k=.3)
        for i in range(4): X = (i / 3 - .5) * w * .96; m.tube([(X, -d / 2, 0), (X, -d / 2, h * .32)], .004, 'timber', 4); m.tube([(X, -d * .5, h * .3), (X * 1.05, -d * .82, 0)], .0018, '#c9b48c', 3)
def well(m, x, y, z, r=.06):
    m.lathe(x, y, z, [(r * 1.25, 0), (r * 1.2, r * .7), (r * .8, r * .75), (r * .78, r * .1), (0, r * .1)], 14, 'honeysmall', k=.15); m.lathe(x, y, z, [(r * .78, r * .3), (0, r * .31)], 14, 'pool', k=.2)
def press(m, x, y, z, k=1.0, turn=0):
    """an olive press: a round crushing stone in its basin, and a long beam weighted with stones over the baskets"""
    with m.at(x, y, z, turn, k):
        m.lathe(-.13, 0, 0, [(.085, 0), (.085, .035), (.07, .038), (.066, .022), (0, .022)], 18, 'honeybig', k=.2)
        with m.at(-.13 + .02, 0, .055, .5, 1, 0, pi / 2): m.lathe(0, 0, -.02, [(0, 0), (.04, 0), (.042, .02), (.04, .04), (0, .04)], 14, 'basaltcut', k=.1)
        m.tube([(-.24, .06, .06), (-.02, -.06, .06)], .006, 'timber', 5); m.box(.06, .11, 0, .05, .04, .17, 'field', k=.2); m.tube([(.06, .13, .14), (.16, -.02, .11), (.26, -.17, .09)], .012, 'timber', 6); m.lathe(.12, .03, 0, [(.045, 0), (.045, .012), (.034, .013), (.034, .085), (0, .09)], 12, 'thatch', k=.1)
        for i in range(2): X, Y = .215 + i * .035, -.10 - i * .05; m.tube([(X, Y, .095), (X, Y, .05)], .002, '#c9b48c', 3); m.lathe(X, Y, .0, [(.012, 0), (.022, .006), (.02, .05), (0, .052)], 8, 'honeybig', k=.1)
        m.lathe(.12, -.06, 0, [(.028, 0), (.03, .02), (.024, .021), (.022, .014), (0, .014)], 12, 'oil', k=.1)

# ---------- growing things ----------
def olive(m, x, y, z, h, seed=0):
    """a low twisted trunk that forks, under a broken silver crown"""
    a = seed * 2.1; m.tube([(x, y, z - .01), (x + cos(a) * h * .05, y + sin(a) * h * .05, z + h * .2), (x + cos(a + 1) * h * .09, y + sin(a + 1) * h * .09, z + h * .42)], h * .075, 'timber', 6, r1=h * .035); m.tube([(x + cos(a) * h * .05, y + sin(a) * h * .05, z + h * .18), (x + cos(a + 3) * h * .16, y + sin(a + 3) * h * .16, z + h * .44)], h * .045, 'timber', 5, r1=h * .02)
    for i in range(6): t = i * 2.4 + seed; q = h * (.23 if i else 0); m.bush(x + cos(t) * q, y + sin(t) * q, z + h * (.42 + .1 * rnd(i, seed) + (.13 if not i else 0)), h * (.19 + .04 * rnd(i, seed + 1)), 'olive', seed + i, seg=7, sq=.74)
def almond(m, x, y, z, h, seed=0, leaf='almond'):
    """an almond in flower, on dark bare boughs"""
    m.tube([(x, y, z - .01), (x + h * .02, y, z + h * .34)], h * .04, '#4a332a', 5, r1=h * .028)
    for i in range(7): t = i * 2.4 + seed; q = h * (.05 + .17 * (i > 0) * (1 - i / 12)); X, Y, Z = x + cos(t) * q, y + sin(t) * q, z + h * (.42 + .38 * (i / 7) + .04 * rnd(i, seed)); m.tube([(x + h * .02, y, z + h * .3), (X, Y, Z + h * .06)], h * .015, '#4a332a', 4, r1=h * .007); m.bush(X, Y, Z, h * (.135 + .03 * rnd(i, seed + 2)), leaf, seed + i, seg=7, sq=.8)
def oak(m, x, y, z, h, seed=0): almond(m, x, y, z, h, seed, 'oak')
def fig(m, x, y, z, h, seed=0):
    for i in range(6): t = i * 2.4 + seed; q = h * (.26 if i else 0); m.tube([(x, y, z), (x + cos(t) * q * .7, y + sin(t) * q * .7, z + h * .4)], h * .03, '#9c8c78', 4, r1=h * .015); m.bush(x + cos(t) * q, y + sin(t) * q, z + h * (.34 + .16 * (not i) + .08 * rnd(i, seed)), h * .22, 'fig', seed + i, seg=7, sq=.72)
def vines(m, x, y, z, w, d, rows=5, turn=0, seed=0, each=8):
    """rows of low vines over red earth"""
    with m.at(x, y, z, turn):
        for r in range(rows):
            Y = -d / 2 + d * (r + .5) / rows; m.box(0, Y, 0, w, d / rows * .55, .008, 'redearth', k=.3)
            for i in range(each): X = -w / 2 + w * (i + .5) / each; m.tube([(X, Y, 0), (X, Y, .03)], .004, 'timber', 3); m.bush(X, Y, .022, w / each * .46, 'vine', i + r * 3 + seed, seg=6, sq=.62)
def crops(m, x, y, z, w, d, mat='barley', rows=6, turn=0, h=.03, soil='redearth'):
    """a field of standing rows, each a low rounded ridge"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .006, soil, k=.35); u = d / rows
        for r in range(rows): Y = -d / 2 + u * (r + .5); n = 6; m.mesh(lambda a, v, Y=Y: ((a - .5) * w * .97, Y + (v - .5) * u * .74, .004 + h * sin(pi * v) ** .6 * (.82 + .3 * rnd(int(a * n * 2), r))), n, 3, mat, k=.2, uv=(w / .2, 1))
def reeds(m, x, y, z, h, n=12, seed=0, r=.05):
    for i in range(n): a = i * 2.4 + seed; q = r * math.sqrt((i + .5) / n); X, Y = x + cos(a) * q, y + sin(a) * q; l = h * (.7 + .5 * rnd(i, seed)); m.both([(X - .004, Y, z), (X + .004, Y, z), (X + cos(a) * h * .16, Y + sin(a) * h * .16, z + l)], 'reeds', k=.1); i % 3 == 0 and m.tube([(X + cos(a) * h * .1, Y + sin(a) * h * .1, z + l * .8), (X + cos(a) * h * .14, Y + sin(a) * h * .14, z + l * 1.05)], .005, '#8a6a3c', 4)
def terrace(m, pts, z, h, top='turf', face='terrace', k=.35): p = pts if area(pts) > 0 else pts[::-1]; m.prism(p, z, h, face, face, k=k); deck(m, inset(p, .014), z + h + .002, top)
def rocks(m, x, y, z, r, n=5, mat='limecrag', seed=0):
    for i in range(n): a = i * 2.4 + seed; q = r * rnd(i, seed); m.hill(x + cos(a) * q, y + sin(a) * q, r * (.25 + .3 * rnd(i, seed + 1)), r * (.2 + .35 * rnd(i, seed + 2)), mat, seed + i, seg=8, rows=3, rough=.5, z=z - .004)

# ---------- boats ----------
def ship(m, L, B, H, x=0, y=0, z=0, turn=0, rise=1.0, side=('timber', 'purple', '#d0a552'), prow=None, ram=False, n=24, w=7, stations=None):
    """a hull on the water: keel at z, both ends curving up. Gives back a function for the deck height at a place along it"""
    M = m.at(x, y, z, turn); M.__enter__()
    def hull(u, v, s, o=0):
        e = abs(2 * u - 1); b = B * (1 - e ** 3.2) * (.35 + .65 * v ** .6) ; up = H * rise * max(0, e - .55) ** 1.7 * 2.2 ; keel = .0 + H * .9 * max(0, e - .72) ** 1.6 * 3; top = H + up
        return (-L / 2 + L * u + (.10 * L * v ** 1.5 * max(0, (e - .7) / .3) * (1 if u > .5 else -1)) * (.5 if ram and u > .5 else 1), s * max(.003, b - o), keel + (top - keel) * v)
    for s in (-1, 1):
        for i in range(n):
            for j in range(w):
                c = [hull(i / n, j / w, s), hull((i + 1) / n, j / w, s), hull((i + 1) / n, (j + 1) / w, s), hull(i / n, (j + 1) / w, s)]; m.face(c if s < 0 else c[::-1], side[0] if j < w - 2 else side[1] if j == w - 2 else side[2], k=.22)
            a, b, c, d = hull(i / n, 1, s), hull((i + 1) / n, 1, s), hull(i / n, 1, s, .014), hull((i + 1) / n, 1, s, .014); m.both([a, b, d, c], side[0], .1); e, f = (c[0], c[1], c[2] - .05), (d[0], d[1], d[2] - .05); m.both([c, d, f, e], side[0], .15)
    deck = lambda u: hull(u, 1, 1)[2] - H * .32
    for i in range(1, n - 1): m.face([(hull(i / n, 1, -1, .012)[0], hull(i / n, 1, -1, .012)[1], deck(i / n)), (hull((i + 1) / n, 1, -1, .012)[0], hull((i + 1) / n, 1, -1, .012)[1], deck((i + 1) / n)), (hull((i + 1) / n, 1, 1, .012)[0], hull((i + 1) / n, 1, 1, .012)[1], deck((i + 1) / n)), (hull(i / n, 1, 1, .012)[0], hull(i / n, 1, 1, .012)[1], deck(i / n))], 'timberpale', k=.2)
    a, b = hull(1, 1, 1), hull(0, 1, 1)
    if prow == 'horse':  # the hippos: a horse's head looking forward
        P = [(a[0] - .03, 0, a[2] - .06), (a[0] + .02, 0, a[2] + .04), (a[0] + .02, 0, a[2] + .13), (a[0] + .05, 0, a[2] + .185)]; m.tube(P, .034, side[0], 8, r1=.026); m.tube([(a[0] + .035, 0, a[2] + .19), (a[0] + .1, 0, a[2] + .155), (a[0] + .135, 0, a[2] + .13)], .026, side[0], 8, r1=.015)
        for q in (-1, 1): m.tube([(a[0] + .03, q * .013, a[2] + .2), (a[0] + .022, q * .016, a[2] + .245)], .009, side[0], 5, r1=.002); m.bush(a[0] + .068, q * .023, a[2] + .176, .006, '#f6efe0', seg=5)
        for i in range(6): t = i / 5; m.bush(a[0] - .012 + .03 * t - .02 * sin(t * 3), 0, a[2] + .02 + t * .17, .017, '#d0a552', i, seg=6)
        for q in (.10, .125): m.ring(a[0] + .045 + q * .55, 0, a[2] + .19 - q * .55, .02, .004, .008, 8, '#d0a552', .1)
    if prow in ('horse', 'fan'):  # the stern sweeps up and over in a fan
        for i in range(-2, 3): m.tube([(b[0] + .02, i * .008, b[2] - .04), (b[0] - .03, i * .014, b[2] + .09), (b[0] + .03, i * .024, b[2] + .19), (b[0] + .1, i * .034, b[2] + .2)], .012, '#d0a552' if i % 2 else side[1], 6, r1=.005)
    if ram: m.tube([(L * .44, 0, H * .28), (L * .56, 0, H * .24)], .034, 'bronze', 8, r1=.016); [m.box(L * .555, 0, H * .24 + q * .018 - .004, .05, .05, .008, 'copper', k=.1) for q in (-1, 0, 1)]
    M.__exit__(); return hull, deck

def sail(m, x, z0, z1, w, mat='sail', belly=.14, turn=0, y=0):
    """a square sail full of wind, on a yard with its ropes, the brails showing as seams"""
    with m.at(x, y, 0, turn):
        f = lambda u, v: (belly * sin(pi * min(1, v * .95 + .03)) ** .8 * (1 - .35 * (2 * u - 1) ** 2), (u - .5) * w * (1 - .06 * sin(pi * v)), z1 - (z1 - z0) * v)
        m.mesh(f, 14, 10, mat, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .006, p[1], p[2]))(f(1 - u, v)), 14, 10, mat, k=.3, uv=(1, 1))
        m.tube([(0, -w * .54, z1 - .01), (0, 0, z1 + .015), (0, w * .54, z1 - .01)], .011, 'timber', 6)
        for i in range(5): m.tube([(lambda p: (p[0] + .004, p[1], p[2]))(f(.1 + .2 * i, t / 6)) for t in range(7)], .003, '#efe6d2', 3)

def quay(m, a, b, z, w=.07, h=.05, mat='honey'):
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    with m.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z, math.atan2(b[1] - a[1], b[0] - a[0])): m.box(0, 0, 0, L, w, h, mat, 'pave', k=.25)
def boat(m, x, y, z, L=.3, turn=0, sailc=None, nets=True):
    """a small open boat of planks, as found in the mud of the Sea of Galilee"""
    hull, dk = ship(m, L, L * .14, L * .15, x, y, z, turn, side=('timber', 'timberpale', 'timber'), n=12, w=4)
    with m.at(x, y, z, turn):
        if sailc: m.tube([(0, 0, .02), (0, 0, L * .85)], .005, 'timber', 5); sail(m, .006, L * .28, L * .8, L * .55, sailc, L * .1)
        elif nets: m.bush(-L * .2, 0, L * .1, L * .07, 'thatch', 2, seg=7, sq=.5)
