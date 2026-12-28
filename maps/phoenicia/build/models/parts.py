"""Pieces that the Phoenician models share: stepped battlements, columns, temples, tall flat-roofed houses, cedars and ships."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from kit import *

_box = Model.box
def _uneven(s, x, y, z, w, d, h, *a, **k): s.boxes = getattr(s, 'boxes', 0) + 1; return _box(s, x, y, z, w, d, h + .0004 * (s.boxes % 6), *a, **k)  # no two tops at one height: faces that share a plane bake black
Model.box = _uneven

DARK = '#2c2028'
CLOTHES = ['#6a2380', '#ece2cc', '#b8683a', '#2a6f9a', '#8e1f3a', '#c9973a']

def person(m, x, y, z, c=0, h=.085, turn=0):
    """someone at work, seen from a long way up"""
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.02, 0), (.015, .035), (.018, .058), (.007, .066)], 8, CLOTHES[c % 6], k=.1); m.lathe(0, 0, .064, [(.006, 0), (.0105, .009), (.009, .019), (0, .024)], 8, ['#2a1c18', '#8e1f3a', '#2a1c18', '#ece2cc'][c % 4], k=.1); m.box(0, -.0085, .07, .011, .005, .011, '#b9805a')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTHES[c % 6], 5)

def rarch(w, spring, n=8, base=0, x=0):
    """a round arch, as an outline from its left foot"""
    r = w / 2; return [(x - r, base)] + [(x - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, base)]

def merlons(m, x0, x1, y, z, n, w, h, d, mat, k=.3):
    """the stepped battlements of the Phoenician coast"""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; m.box(x, y, z, w, d, h * .4, mat, k=k); m.box(x, y, z + h * .4, w * .62, d, h * .32, mat, k=k); m.box(x, y, z + h * .72, w * .28, d, h * .28, mat, k=k)
def crown(m, x, y, z, w, d, mat, step=.06, h=.035, t=.02, turn=0):
    """battlements all round a flat top"""
    with m.at(x, y, z, turn):
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): merlons(m, -a / 2, a / 2, -b / 2 + t / 2, 0, max(2, round(a / step)), step * .72, h, t, mat)

def column(m, x, y, z, h, r, mat='limewash', cap='bell', flutes=True, seg=12):
    """a shaft with a base and a capital: bell (lotus), scroll (the curling leaves of Phoenicia) or leaf (Corinthian)"""
    m.lathe(x, y, z, [(r * 1.45, 0), (r * 1.45, r * .4), (r * 1.2, r * .5), (r * 1.25, r * .8), (r, r)], seg, mat, k=.2)
    m.lathe(x, y, z + r, [(r, 0), (r * .97, h * .4), (r * .85, h - r * 3)], seg, mat, k=.25, plan=(lambda a: 1 - .05 * abs(cos(a * seg / 4))) if flutes else None); t = z + h - r * 2
    if h < r * 9.5: m.lathe(x, y, z + h - r * 3, [(r * .9, 0), (r * .86, r * .5), (0, r * .2)], seg, mat, k=.2); return  # broken off short
    if cap == 'scroll':
        m.lathe(x, y, t, [(r * .86, 0), (r * 1.05, r * .3), (r * .9, r * .5)], seg, 'gold', k=.2)
        for q in (-1, 1): m.lathe(x + q * r * 1.0, y, t + r * .95, [(0, -r * .5), (r * .6, -r * .3), (r * .6, r * .3), (0, r * .5)], 9, mat, k=.2); m.box(x + q * r * .6, y, t + r * .5, r * 1.1, r * 1.7, r * .8, mat, k=.2)
    else: m.lathe(x, y, t, [(r * .84, 0), (r * .95, r * .25), (r * 1.0, r * .8), (r * 1.5, r * 1.5)], seg, 'gold' if cap == 'gold' else mat, k=.2, plan=(lambda a: 1 + .12 * cos(a * 8)) if cap == 'leaf' else None)
    m.box(x, y, z + h - r * .55, r * 3, r * 3, r * .55, mat, k=.2)

def roof(m, x, y, z, w, d, h, mat='redtile', gable='limewash', turn=0, over=.03, k=.22, hip=0):
    """a pitched roof, ridge running front to back; hip draws the ends in"""
    with m.at(x, y, z, turn):
        a, b = w / 2 + over, d / 2 + over; f, g = -b + hip, b - hip; t = .012
        m.face([(-a, -b, 0), (0, f, h), (0, g, h), (-a, b, 0)][::-1], mat, k=k); m.face([(a, -b, 0), (a, b, 0), (0, g, h), (0, f, h)], mat, k=k)
        if hip: m.face([(-a, -b, 0), (a, -b, 0), (0, f, h)], mat, k=k); m.face([(a, b, 0), (-a, b, 0), (0, g, h)], mat, k=k)
        else: m.face([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (0, -d / 2, h * .93)], gable, k=k); m.face([(w / 2, d / 2, 0), (-w / 2, d / 2, 0), (0, d / 2, h * .93)], gable, k=k)
        m.box(0, 0, -t, w + over * 2, d + over * 2, t, gable, k=k); m.tube([(0, f, h), (0, g, h)], .009, mat, 6, k=.1)

def temple(m, x, y, z, w, d, h, nx, ny, mat='roman', cap='leaf', roofed='redtile', turn=0, base=.07, cella=.66, steps=5, door=True):
    """a columned temple on a podium: nx columns on the front, ny along each side"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w + .1, d + .1, base, mat, k=.4, bev=.008); r = min(w / nx, d / ny) * .2
        for i in range(steps): m.box(0, -d / 2 - .05 - (i + .5) * .026, 0, w * .66, .026, base * (steps - i) / (steps + 1), mat, k=.3)
        for i in range(nx):
            for j in range(ny):
                if i in (0, nx - 1) or j in (0, ny - 1): column(m, -w / 2 + r * 1.6 + (w - r * 3.2) * i / (nx - 1), -d / 2 + r * 1.6 + (d - r * 3.2) * j / (ny - 1), base, h, r, mat, cap)
        cw, cd = w * cella, d * .72; m.box(0, d * .06, base, cw, cd, h * .98, mat, k=.35)
        if door:
            with m.at(0, d * .06 - cd / 2 - .012, base): m.slab(rect(-cw * .3, 0, cw * .3, h * .82), [rect(-cw * .18, 0, cw * .18, h * .66)], .014, mat, k=.2, back='cedar')
        for g, hh, ww in ((0, h * .07, 0), (h * .07, h * .06, .012), (h * .13, h * .05, .03)): m.box(0, 0, base + h + g, w + ww, d + ww, hh, 'frieze' if g == h * .07 and roofed == 'gold' else mat, k=.3)
        if roofed: roof(m, 0, 0, base + h * 1.19, w, d, w * .24, roofed, mat)

def windows(m, x0, x1, y, z, n, w=.026, h=.045, leaf=DARK, trim='cedar'):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; m.box(x, y, z, w, .008, h, leaf, k=.1); m.box(x, y - .003, z + h, w * 1.5, .014, .008, trim, k=.1); m.box(x, y - .003, z - .008, w * 1.5, .014, .008, trim, k=.1)

def towerhouse(m, x, y, z, w, d, h, wash='limewash', turn=0, seed=0, floors=3, awning=None):
    """one of the tall houses of the island cities: painted plaster, cedar beams showing at every floor, a roof room and a shade"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h, wash, 'roofclay', k=.3, taper=.97, bev=.004); fh = h / floors
        for f in range(floors):
            if f: m.box(0, 0, f * fh - .006, w * 1.015, d * 1.015, .01, 'cedar', k=.15)
            n = max(2, int(w / .07))
            for s in range(4):
                a, b = (w, d) if s % 2 == 0 else (d, w)
                with m.at(0, 0, 0, s * pi / 2):
                    if f: windows(m, -a * .42, a * .42, -b / 2 * (1 - .03 * f / floors) - .001, f * fh + fh * .32, max(1, int(a / .075)), .022, min(.05, fh * .42))
        m.box(-w * .12 * (1 if seed % 2 else -1), -d / 2 - .003, 0, .034, .012, min(.07, fh * .7), 'cedar', k=.1)
        for q in range(int(w / .035)): m.box(-w / 2 + .02 + q * .035, -d / 2 - .004, h - .03, .009, .022, .009, 'cedar', k=.1)
        for s in range(4):  # a low wall round the roof
            a, b = (w, d) if s % 2 == 0 else (d, w)
            with m.at(0, 0, h - .004, s * pi / 2): m.box(0, -b / 2 * .97 + .007, 0, a * .97 - (.03 if s % 2 else .002), .012, .022, wash, k=.2)
        if rnd(seed, 3) > .35: m.box(w * .16 * (1 if seed % 2 else -1), d * .14, h - .002, w * .5, d * .48, .07, wash, 'roofclay', k=.2)
        if awning:
            for p in (-1, 1): m.tube([(p * w * .4, -d * .4, h), (p * w * .4, -d * .4, h + .06)], .004, 'cedar', 4)
            m.both([(-w * .46, -d * .46, h + .058), (w * .46, -d * .46, h + .058), (w * .46, d * .05, h + .072), (-w * .46, d * .05, h + .072)], awning, k=.16)

def sqtower(m, x, y, z, w, h, mat='lime', turn=0, band=None):
    with m.at(x, y, z, turn): m.box(0, 0, 0, w, w, h, mat, 'roofclay', k=.32, taper=.95); m.box(0, 0, h * .86, w * 1.05, w * 1.05, h * .05, band or mat, k=.2); m.box(0, 0, h * .97, w * 1.06, w * 1.06, .02, mat, 'roofclay', k=.3); crown(m, 0, 0, h * .97 + .02, w * 1.04, w * 1.04, mat, w / 3, .034, .018)

def seawall(m, pts, h, t=.07, mat='lime', towers=None, tw=.12, th=1.4, closed=True):
    """a wall along points, a walk along the top, battlements outside, a square tower at the corners asked for"""
    P = pts + ([pts[0]] if closed else [])
    for i, ((a, b), (c, d)) in enumerate(zip(P, P[1:])):
        L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, 0, math.atan2(d - b, c - a)): m.box(0, 0, 0, L + t * .6, t, h, mat, 'roofclay', k=.34, taper=1); merlons(m, -L / 2, L / 2, -t / 2 + .011, h, max(1, round(L / .055)), .042, .032, .02, mat)
    for i in (range(len(pts)) if towers is None else towers):
        a, b = pts[i]; c, d = pts[(i + 1) % len(pts)]; sqtower(m, a, b, 0, tw, h * th, mat, math.atan2(d - b, c - a))

def cedar(m, x, y, z, h, seed=0, snow=False):
    """a cedar of Lebanon: a thick trunk that forks low, long level boughs, each carrying its own flat plate of dark green, and a flat top"""
    s = seed * 1.7; m.lathe(x, y, z, [(h * .075, 0), (h * .05, h * .05), (h * .042, h * .34), (h * .03, h * .62), (h * .012, h * .9)], 8, 'cedar', k=.2); n = 11
    for i in range(n):
        t = i / (n - 1); top = i > n - 3; a = i * 2.4 + s; off = h * ((.30 - .13 * t) * (.8 + .4 * rnd(i, seed + 5)) if not top else .05 * (n - 1 - i)); r = h * (.2 + .05 * rnd(i, seed) if not top else .25 - .04 * (i - n + 2)); zz = z + h * (.34 + .58 * t + .03 * (rnd(i, seed + 2) - .5)); cx, cy = x + cos(a) * off, y + sin(a) * off
        m.tube([(x, y, zz - h * .1), (x + cos(a) * off * .6, y + sin(a) * off * .6, zz - h * .015), (cx, cy, zz)], h * .019, 'cedar', 5, r1=h * .008)
        pl = lambda q, a=a, i=i: (1 + .16 * sin(q * 3 + i + s) + .11 * sin(q * 5 + i * 2 + s) + .05 * sin(q * 9 + i)) * (1 + .2 * abs(sin(q - a)))
        m.lathe(cx, cy, zz - h * .008, [(r * .3, 0), (r * .9, h * .004), (r, h * .018), (r * .8, h * .036), (r * .4, h * .05), (0, h * .056)], 13, 'needles', k=h * .5, plan=pl)
        if snow: m.lathe(cx, cy, zz + h * .024, [(r * .76, 0), (r * .5, h * .018), (r * .2, h * .028), (0, h * .032)], 13, 'snow', k=.2, plan=pl)

def olive(m, x, y, z, h, seed=0): m.tree(x, y, z, h, 'olive', seed)
def pine(m, x, y, z, h, seed=0):
    """an umbrella pine"""
    m.tube([(x, y, z), (x + h * .04 * sin(seed), y, z + h * .72)], h * .03, 'cedar', 6, r1=h * .02)
    for i in range(5): a = i * 2.4 + seed; q = h * .17 * (i > 0); m.bush(x + h * .04 * sin(seed) + cos(a) * q, y + sin(a) * q, z + h * (.68 + .03 * rnd(i, seed)), h * .2, 'leafdark', i + seed, seg=8, sq=.6)

def ship(m, L, B, H, x=0, y=0, z=0, turn=0, rise=1.0, side=('cedar', 'purple', 'gold'), prow=None, ram=False, n=24, w=7, stations=None):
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
    for i in range(1, n - 1): m.face([(hull(i / n, 1, -1, .012)[0], hull(i / n, 1, -1, .012)[1], deck(i / n)), (hull((i + 1) / n, 1, -1, .012)[0], hull((i + 1) / n, 1, -1, .012)[1], deck((i + 1) / n)), (hull((i + 1) / n, 1, 1, .012)[0], hull((i + 1) / n, 1, 1, .012)[1], deck((i + 1) / n)), (hull(i / n, 1, 1, .012)[0], hull(i / n, 1, 1, .012)[1], deck(i / n))], 'cedarpale', k=.2)
    a, b = hull(1, 1, 1), hull(0, 1, 1)
    if prow == 'horse':  # the hippos: a horse's head looking forward
        P = [(a[0] - .03, 0, a[2] - .06), (a[0] + .02, 0, a[2] + .04), (a[0] + .02, 0, a[2] + .13), (a[0] + .05, 0, a[2] + .185)]; m.tube(P, .034, side[0], 8, r1=.026); m.tube([(a[0] + .035, 0, a[2] + .19), (a[0] + .1, 0, a[2] + .155), (a[0] + .135, 0, a[2] + .13)], .026, side[0], 8, r1=.015)
        for q in (-1, 1): m.tube([(a[0] + .03, q * .013, a[2] + .2), (a[0] + .022, q * .016, a[2] + .245)], .009, side[0], 5, r1=.002); m.bush(a[0] + .068, q * .023, a[2] + .176, .006, '#f6efe0', seg=5)
        for i in range(6): t = i / 5; m.bush(a[0] - .012 + .03 * t - .02 * sin(t * 3), 0, a[2] + .02 + t * .17, .017, 'gold', i, seg=6)
        for q in (.10, .125): m.ring(a[0] + .045 + q * .55, 0, a[2] + .19 - q * .55, .02, .004, .008, 8, 'gold', .1)
    if prow in ('horse', 'fan'):  # the stern sweeps up and over in a fan
        for i in range(-2, 3): m.tube([(b[0] + .02, i * .008, b[2] - .04), (b[0] - .03, i * .014, b[2] + .09), (b[0] + .03, i * .024, b[2] + .19), (b[0] + .1, i * .034, b[2] + .2)], .012, 'gold' if i % 2 else side[1], 6, r1=.005)
    if ram: m.tube([(L * .44, 0, H * .28), (L * .56, 0, H * .24)], .034, 'copper', 8, r1=.016); [m.box(L * .555, 0, H * .24 + q * .018 - .004, .05, .05, .008, 'copper', k=.1) for q in (-1, 0, 1)]
    M.__exit__(); return hull, deck

def sail(m, x, z0, z1, w, mat='sail', belly=.14, turn=0, y=0):
    """a square sail full of wind, on a yard with its ropes, the brails showing as seams"""
    with m.at(x, y, 0, turn):
        f = lambda u, v: (belly * sin(pi * min(1, v * .95 + .03)) ** .8 * (1 - .35 * (2 * u - 1) ** 2), (u - .5) * w * (1 - .06 * sin(pi * v)), z1 - (z1 - z0) * v)
        m.mesh(f, 14, 10, mat, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .006, p[1], p[2]))(f(1 - u, v)), 14, 10, mat, k=.3, uv=(1, 1))
        m.tube([(0, -w * .54, z1 - .01), (0, 0, z1 + .015), (0, w * .54, z1 - .01)], .011, 'cedar', 6)
        for i in range(5): m.tube([(lambda p: (p[0] + .004, p[1], p[2]))(f(.1 + .2 * i, t / 6)) for t in range(7)], .003, '#efe6d2', 3)

def oars(m, hull, n, L, H, u0=.24, u1=.76, reach=.2, z=.0, mat='cedarpale'):
    for s in (-1, 1):
        for i in range(n): u = u0 + (u1 - u0) * i / (n - 1); a = hull(u, .7, s); m.tube([a, (a[0] - .05, a[1] + s * reach, .012)], .0045, mat, 4); m.box(a[0] - .052, a[1] + s * (reach + .012), .004, .012, .05, .012, mat, k=.1)

def jar(m, x, y, z, h=.05, lean=0, mat='terracotta', turn=0):
    """a Canaanite jar: shoulders, pointed foot, two ears"""
    with m.at(x, y, z, turn, h / .05, lean): m.lathe(0, 0, 0, [(.003, 0), (.012, .014), (.017, .032), (.014, .041), (.006, .045), (.008, .05), (0, .049)], 9, mat, k=.1); [m.tube([(q * .014, 0, .037), (q * .02, 0, .044), (q * .008, 0, .047)], .0022, mat, 4) for q in (-1, 1)]

def rockbase(m, pts, h, mat='cliff', out=1.12, k=.4, seed=0, top='roofclay'):
    """a low shelf of sea rock under a plan"""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; P = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        for t in (0, .5): P.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    lo = [(cx + (p[0] - cx) * out * (1 + .1 * (rnd(i, seed) - .3)), cy + (p[1] - cy) * out * (1 + .1 * (rnd(i, seed) - .3)), 0) for i, p in enumerate(P)]; up = [(p[0], p[1], h) for p in P]; N = len(P)
    ccw = sum(P[i][0] * P[(i + 1) % N][1] - P[(i + 1) % N][0] * P[i][1] for i in range(N)) > 0
    for i in range(N): j = (i + 1) % N; f = [lo[i], lo[j], up[j], up[i]]; m.face(f if ccw else f[::-1], mat, k=k)
    m.prism([(p[0], p[1]) for p in P], h - .002, .002, mat, top)

def oval(rx, ry, n, a0=0, x=0, y=0, wob=0, seed=0): return [(x + cos(a0 + i * 2 * pi / n) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a0 + i * 2 * pi / n) * ry * (1 + wob * (rnd(i, seed) - .5))) for i in range(n)]
