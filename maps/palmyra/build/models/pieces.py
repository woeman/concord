"""The ten small pieces that stand all over the board beside the number tiles. They are seen an inch wide or less, so each is one
strong outline, one strong colour and a big dark opening; the small things are there for when the player comes close.
Every opening is a real frame standing proud of its wall with the dark set back inside it, never a patch painted on."""
from stone import *
TURQ, CRIM, SAFF, PURP, INK = '#1f9d9c', '#b3163c', '#e8a21c', '#6a2383', '#241a19'

# ---------- lean helpers: the shared kit is made for sights with ten times the triangles ----------
def earth(m, rx, ry, top='sandfloor', side='sandfloor', seed=0, h=.03, n=22, sq=.78, out=1.06):
    """trodden ground whose edge slopes away into the board; sq below 1 squares the oval off"""
    f = lambda v: math.copysign(abs(v) ** sq, v); P = []
    for i in range(n): a = 2 * pi * i / n; w = 1 + .07 * (rnd(i, seed) - .5); P.append((rx * f(cos(a)) * w, ry * f(sin(a)) * w))
    for i in range(n): a, b = P[i], P[(i + 1) % n]; m.face([(a[0] * out, a[1] * out, 0), (b[0] * out, b[1] * out, 0), (*b, h), (*a, h)], side, k=.5)
    m.water(P, h, top); return h
def shell(m, x, y, z, w, d, h, wall, roof='packed', rim=.026, drop=.04, turn=0, taper=1., cap=None, k=.5):
    """a flat-roofed block whose walls stand up round the roof as a parapet"""
    with m.at(x, y, z, turn):
        a, b = w / 2, d / 2; q, r = a * taper, b * taper; R4 = lambda p, s, t: [(-p, -s, t), (p, -s, t), (p, s, t), (-p, s, t)]; L = [R4(a, b, 0), R4(q, r, h), R4(q - rim, r - rim, h), R4(q - rim, r - rim, h - drop)]
        for i in range(4):
            j = (i + 1) % 4
            for n, mt in ((0, wall), (1, cap or wall), (2, wall)): m.face([L[n][i], L[n][j], L[n + 1][j], L[n + 1][i]], mt, k=k)
        m.face(L[3], roof, k=k)
def opening(m, x, y, z, pts, rim=.022, deep=.022, trim='goldpale', back=INK, sill=False):
    """a moulded frame round an outline [(x, z)...] on a wall that faces -y at y; what is behind sits back in the dark"""
    with m.at(x, y, z):
        n = len(pts); cx = sum(p[0] for p in pts) / n; lo = min(p[1] for p in pts); hi = max(p[1] for p in pts); wd = max(p[0] for p in pts) - min(p[0] for p in pts); O = []
        for i, p in enumerate(pts):
            foot = abs(p[1] - lo) < 1e-6; O.append((cx + (p[0] - cx) * (1 + 2 * rim / wd), p[1] - (rim if foot and sill else 0) if foot else p[1] + rim * max(0, (p[1] - lo) / (hi - lo)) ** 2))
        ar = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)); P, Q = (pts, O) if ar > 0 else (pts[::-1], O[::-1])
        for i in range(n):
            j = (i + 1) % n; a, b, c, d = P[i], P[j], Q[i], Q[j]
            if abs(a[1] - lo) < 1e-6 and abs(b[1] - lo) < 1e-6 and not sill: continue
            m.face([(c[0], -deep, c[1]), (d[0], -deep, d[1]), (b[0], -deep, b[1]), (a[0], -deep, a[1])], trim, k=.25); m.face([(c[0], .004, c[1]), (d[0], .004, d[1]), (d[0], -deep, d[1]), (c[0], -deep, c[1])], trim, k=.25); m.face([(a[0], -deep, a[1]), (b[0], -deep, b[1]), (b[0], -.003, b[1]), (a[0], -.003, a[1])], trim, k=.25)
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in P]]): a = [P[i] for i in t]; s = (a[1][0] - a[0][0]) * (a[2][1] - a[0][1]) - (a[2][0] - a[0][0]) * (a[1][1] - a[0][1]); a = a if s > 0 else a[::-1]; m.face([(p[0], -.003, p[1]) for p in a], back, k=.25)
def window(m, x, y, z, w=.07, h=.1, trim='goldpale', back=INK): opening(m, x, y, z, rect(-w / 2, 0, w / 2, h), w * .24, .02, trim, back, True)
def doorway(m, x, y, z, w=.15, h=.28, leaf='cedar', trim='goldpale', round=False):
    opening(m, x, y, z, rarch(w, h - w / 2, 6) if round else rect(-w / 2, 0, w / 2, h), w * .17, .035, trim, leaf); m.box(x, y - .006, z, .009, .006, h * .96, INK)
def post(m, x, y, z, h, r, mat='goldpale', seg=8):
    """column: plinth, shaft, flaring capital, square slab"""
    m.lathe(x, y, z, [(r * 1.4, 0), (r * 1.36, r * .55), (r, r * .9), (r * .86, h - r * 2.3), (r * 1.34, h - r * .55)], seg, mat, k=.3); m.box(x, y, z + h - r * .56, r * 2.9, r * 2.9, r * .56, mat, k=.2)
def folk(m, x, y, z, c=0, h=.13, turn=0, carry=None):
    with m.at(x, y, z, turn, h / .13):
        m.lathe(0, 0, 0, [(.031, 0), (.022, .055), (.027, .092), (.011, .102)], 7, CLOTHES[c % 6], k=.1); m.lathe(0, 0, .098, [(.011, 0), (.017, .014), (.013, .03), (0, .035)], 6, ['#2a1c18', '#8e1f3a', '#ece2cc'][c % 3], k=.1); m.box(0, -.013, .107, .017, .008, .016, '#b9805a')
        for q in (-1, 1): m.tube([(q * .023, 0, .09), (q * .031, -.02, .056)], .0065, CLOTHES[c % 6], 4)
        if carry: m.lathe(0, 0, .134, [(.008, 0), (.021, .016), (.019, .034), (.01, .042), (0, .041)], 6, carry, k=.1)
def date(m, x, y, z, h, seed=0, n=12):
    """a palm with few, broad fronds"""
    a = seed * 2.4; b = h * .1; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * t) for t in (0, .5, 1)]; m.tube(P, h * .04, 'timber', 6, r1=h * .027, k=.07); c = P[-1]
    for i in range(n):
        q = i * 2 * pi / n + seed + .2 * (rnd(i, seed) - .5); hi = i % 2; L = h * (.54 + .07 * rnd(i, seed)); up = (.1, .78)[hi]; W = h * .105; o = []
        for t, w in ((0, .4), (.42, 1), (1, 0)): r = L * t * (.98 if not hi else .84); o.append((c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (up * t - (1.0 - .1 * hi) * t * t * (.82 if not hi else 1)), W * w))
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for s in (-1, 1): nx, ny = -sin(q) * s, cos(q) * s; m.both([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .5), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .5)] if w1 else [(x0, y0, z0), (x1, y1, z1), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .5)], 'frond' if hi else 'palmdark', k=h * .3)
    for i in range(3): q = i * 2.1 + seed; m.lathe(c[0] + cos(q) * h * .07, c[1] + sin(q) * h * .07, c[2] - h * .15, [(0, 0), (h * .045, h * .035), (h * .03, h * .09), (0, h * .11)], 5, '#d06e1c')
def awning(m, x0, x1, y0, y1, z0, z1, mats, drop=.05, sag=.03, n=None, scallop=True):
    """striped cloth from the back edge (y1, z1) down to the front edge (y0, z0), with a cut hanging edge. Two-sided"""
    n = n or len(mats); at = lambda t, v: (x0 + (x1 - x0) * t, y0 + (y1 - y0) * v, z0 + (z1 - z0) * v - sag * 4 * v * (1 - v))
    at0 = at
    for i in range(n):                                                                                                                # every other stripe lies a hair higher, so that the colours meet in a clean line
        at = lambda t, v, e=.0016 * (i % 2): (lambda q: (q[0], q[1], q[2] + e))(at0(t, v)); a, b, c = i / n, (i + 1) / n, mats[i % len(mats)]
        for v in (0, .5): m.both([at(a, v), at(b, v), at(b, v + .5), at(a, v + .5)], c, k=.22)
        p, q = at(a, 0), at(b, 0); mid = ((p[0] + q[0]) / 2, p[1] - .004, p[2] - drop * 1.5); m.both([(p[0], p[1] - .002, p[2] - drop * (.7 if scallop else 1)), mid, (q[0], q[1] - .002, q[2] - drop * (.7 if scallop else 1)), q, p], c, k=.22)
def pot(m, x, y, z, h=.1, mat='adobered'): m.lathe(x, y, z, [(h * .14, 0), (h * .36, h * .45), (h * .3, h * .72), (h * .13, h * .84), (h * .2, h), (0, h * .96)], 7, mat, k=.12)
def crown(m, w, d, z, mat, t=.035, h=.07, step=.13, sides=(0, 1, 2, 3), steps=False):
    """battlements round a flat top, standing on its parapet"""
    for s in sides:
        a, b = (w, d) if s % 2 == 0 else (d, w); n = max(2, round(a / step))
        with m.at(0, 0, z, s * pi / 2):
            for i in range(n):
                x = -a / 2 + (a - a / n * .6) * i / (n - 1) + a / n * .3; u = a / n * .6
                if steps: m.box(x, -b / 2 + t / 2 + .001 * s, 0, u, t, h * .5, mat, k=.35); m.box(x, -b / 2 + t / 2 + .001 * s, h * .5, u * .5, t, h * .5, mat, k=.35)
                else: m.box(x, -b / 2 + t / 2 + .001 * s, 0, u, t, h, mat, k=.35)
def roof2(m, x, y, z, w, d, h, tile='redtile', wall='goldpale', turn=0, over=.03, k=.34):
    """pitched roof, ridge along y, a framed gable at the front"""
    with m.at(x, y, z, turn):
        a, b = w / 2 + over, d / 2 + over; m.box(0, 0, 0, 2 * a, 2 * b, h * .14, wall, k=.3); e = h * .14; c = (0, 0)
        m.face([(-a, b, e), (-a, -b, e), (0, -b, h), (0, b, h)], tile, k=k); m.face([(a, -b, e), (a, b, e), (0, b, h), (0, -b, h)], tile, k=k); m.face([(a, b, e), (-a, b, e), (0, b, h)], wall, k=.3)
        i, y0, y1 = .74, -b, -b + .035; A, B, C = (-a, e), (a, e), (0, h); g = h * .36; s = lambda p: (p[0] * i, g + (p[1] - g) * i); a2, b2, c2 = s(A), s(B), s(C)
        for p, q, r, t in ((A, B, b2, a2), (B, C, c2, b2), (C, A, a2, c2)): m.face([(p[0], y0, p[1]), (q[0], y0, q[1]), (r[0], y0, r[1]), (t[0], y0, t[1])], wall, k=.3); m.face([(t[0], y0, t[1]), (r[0], y0, r[1]), (r[0], y1, r[1]), (t[0], y1, t[1])], wall, k=.3)
        m.face([(a2[0], y1, a2[1]), (b2[0], y1, b2[1]), (c2[0], y1, c2[1])], 'plasterred', k=.3); m.lathe(0, y1 - .004, g * .72, [(0, 0), (w * .05, w * .05), (0, w * .1)], 6, 'gilt')
def flag(m, x, y, z, h, mat=CRIM, w=.16, hh=.22):
    """a hanging standard with a swallow tail and a gilt tip, big enough to be seen from far off"""
    m.tube([(x, y, z), (x, y, z + h)], .011, 'timber', 5); m.tube([(x - w * .6, y - .014, z + h * .93), (x + w * .6, y - .014, z + h * .93)], .009, 'gilt', 4); T = z + h * .93; Y = y - .024
    m.both([(x - w / 2, Y, T - hh), (x, Y - .012, T - hh * .78), (x + w / 2, Y, T - hh), (x + w / 2, Y, T), (x - w / 2, Y, T)], mat, k=.2); m.both([(x - w / 2, Y - .016, T - hh * .32), (x + w / 2, Y - .016, T - hh * .32), (x + w / 2, Y - .016, T - hh * .2), (x - w / 2, Y - .016, T - hh * .2)], 'gilt', k=.2); m.lathe(x, y, z + h, [(.016, 0), (.026, .024), (0, .07)], 6, 'gilt')
def dromedary(m, x, y, z, turn, k, load, c='#c99a63'):
    """a camel .5 long at k=1 that is plainly a camel from above: a long rising neck, a hump between two bales, a tail"""
    with m.at(x, y, z, turn, k):
        m.lathe(0, 0, 0, [(0, .17), (.05, .18), (.07, .22), (.066, .27), (.045, .315), (.03, .37), (0, .395)], 8, c, k=.2, plan=lambda a: 1 + .85 * cos(a) ** 2)
        for a in (-.1, .1):
            for q in (-1, 1): m.tube([(a, q * .036, .23), (a + .012, q * .036, .11), (a, q * .038, 0)], .02, c, 5, r1=.014)
        m.tube([(.08, 0, .25), (.19, 0, .225)], .046, c, 7, r1=.036); m.tube([(.178, 0, .2), (.226, 0, .43)], .037, c, 7, r1=.023); m.tube([(.2, 0, .42), (.25, 0, .425), (.3, 0, .395)], .029, c, 6, r1=.017); [m.tube([(.208, q * .018, .44), (.198, q * .026, .468)], .008, c, 4) for q in (-1, 1)]; m.tube([(-.12, 0, .27), (-.15, 0, .15)], .009, '#7d5632', 4)
        for q in (-1, 1): m.box(-.005, q * .098, .17, .17, .075, .13, load, k=.18, bev=.02)
        m.box(-.005, 0, .292, .12, .2, .016, 'silkgold', k=.18); m.tube([(.285, 0, .385), (.2, -.03, .3), (.1, -.05, .31)], .006, CRIM, 4)
def shrub(m, x, y, z, r, mat='pomegranate', seed=0, sq=1., seg=7): m.lathe(x, y, z - r * .1, [(r * .6, 0), (r, r * .6 * sq), (r * .7, r * 1.25 * sq), (0, r * 1.6 * sq)], seg, mat, k=r * 2, plan=lambda a: 1 + .16 * sin(a * 3 + seed))

def fit(m, px):
    """what leans out past the edge (a palm, a mast) draws the whole piece in, so that none is wider than its place"""
    hi = max(max(abs(v[0]), abs(v[1])) for v in m.v); k = min(1, 1.04 / hi); m.v = [(x * k, y * k, z * k) for x, y, z in m.v]; return m, px

# ---------- homes ----------
def house1():
    """a merchant's house in gold stone: a tall back wing with a columned gallery, a roof terrace in front of it under crimson silk, a pedimented door"""
    m = Model('house1'); z = earth(m, .98, .8, 'sandfloor', 'sandfloor', 3)
    m.box(0, .1, z, 1.5, 1.16, .055, 'goldworn', 'paving', k=.5); z += .055
    shell(m, .0, .36, z, 1.4, .56, 1.0, 'gold', rim=.045, drop=.05, cap='goldpale', k=.62); shell(m, -.18, -.16, z, 1.04, .5, .56, 'gold', 'paving', rim=.04, drop=.05, cap='goldpale', k=.62)
    m.box(0, .36, z + .93, 1.46, .62, .035, 'goldpale', k=.4); m.box(-.18, -.165, z + .5, 1.09, .54, .03, 'goldpale', k=.4)
    with m.at(0, .36, 0): crown(m, 1.4, .56, z + 1.0, 'goldpale', .045, .1, .2, (0, 1, 3), True)
    for i in range(3): opening(m, -.44 + i * .28, .08, z + .6, rarch(.17, .17, 6), .034, .035, 'goldpale', INK)          # the gallery looks over the terrace
    for i in range(4): post(m, -.58 + i * .28, .045, z + .51, .38, .026)
    m.box(-.16, .05, z + .89, .96, .075, .035, 'goldpale', k=.3)
    window(m, .5, .08, z + .62, .1, .16); doorway(m, .5, .08, z, .15, .3, TURQ)
    doorway(m, -.18, -.41, z, .2, .36, 'cedar'); m.box(-.18, -.445, z + .385, .34, .09, .03, 'goldpale', k=.2)
    for s in (-1, 1): post(m, -.18 + s * .15, -.455, z, .39, .022)
    p = [(-.37, z + .415), (.01, z + .415), (-.18, z + .525)]
    with m.at(-.18, -.495, 0): m.slab([(a + .18, b) for a, b in p], [], .08, 'goldpale', k=.2)
    for x in (-.52, .17): window(m, x, -.41, z + .24, .09, .14)
    awning(m, -.64, -.2, -.36, .07, z + .74, z + .9, [CRIM, '#f0e2c4'], .06, .03, 6)
    for x in (-.63, -.21): m.tube([(x, -.345, z + .5), (x, -.345, z + .75)], .012, 'timber', 5)
    m.box(-.42, -.12, z + .512, .26, .17, .03, 'silkpurple', k=.15); pot(m, .2, -.28, z + .51, .12); shrub(m, .26, -.1, z + .52, .07, 'pomegranate', 2)
    date(m, .63, -.28, z - .055, .98, 1); pot(m, .36, -.5, z - .05, .13); pot(m, .44, -.57, z - .05, .11, 'adobepale'); folk(m, .1, -.63, z - .055, 1, .17, .3); folk(m, -.02, -.66, z - .055, 0, .165, -1)
    return fit(m, 512)
def house2():
    """a mud-brick court house: four ranges round an open yard with its pool and tree, low in front so that the yard is seen"""
    m = Model('house2'); z = earth(m, .98, .88, 'packed', 'sandfloor', 8); w = 'adobeplain'; m.box(0, .06, z, .9, .8, .018, 'sandfloor', k=.5)
    shell(m, 0, .56, z, 1.56, .42, .78, w, 'adobepale', .05, .06, taper=.97, cap='adobepale', k=.6); shell(m, -.6, .03, z, .38, .68, .56, w, 'adobepale', .045, .05, taper=.97, cap='adobepale', k=.6); shell(m, .62, .03, z, .34, .68, .47, w, 'adobepale', .045, .05, taper=.97, cap='adobepale', k=.6)
    shell(m, -.43, -.47, z, .72, .34, .48, w, 'adobepale', .045, .05, taper=.97, cap='adobepale', k=.6); shell(m, .53, -.5, z, .52, .1, .3, w, 'adobepale', .02, .02, cap='adobepale', k=.6); shell(m, .5, .58, z + .7, .46, .34, .4, w, 'adobepale', .045, .05, taper=.96, cap='adobepale', k=.6)
    m.box(.1, -.49, z, .09, .16, .46, w, k=.5); m.box(.3, -.49, z, .09, .16, .455, w, k=.5); m.box(.2, -.49, z + .42, .36, .2, .08, 'adobepale', k=.5); m.face([(.145, -.46, z), (.255, -.46, z), (.255, -.46, z + .42), (.145, -.46, z + .42)], TURQ); m.box(.2, -.465, z, .01, .01, .41, INK)
    for q in range(6): m.tube([(-.66 + q * .25, .36, z + .66), (-.66 + q * .25, .3, z + .66)], .016, 'timber', 5)                            # beam ends
    for q in range(4): m.tube([(-.68 + q * .17, -.63, z + .385), (-.68 + q * .17, -.68, z + .385)], .015, 'timber', 5)
    doorway(m, 0, .353, z, .17, .32, 'cedar', 'adobepale', True); window(m, -.27, .353, z + .28, .09, .15, 'adobepale'); window(m, .27, .353, z + .28, .09, .15, 'adobepale'); window(m, .5, .41, z + .83, .1, .14, 'adobepale')
    for x in (-.6, -.28): window(m, x, -.637, z + .17, .09, .14, 'adobepale')
    for i in range(5): m.box(-.33, .28 - i * .085, z, .15, .085, .48 - i * .09, 'adobepale', k=.5)                       # stair to the roof
    pool(m, [(.0, -.2), (.26, -.2), (.26, .0), (.0, .0)], z + .016, 'goldpale', 'spring', .035, .05)
    m.tube([(.36, .17, z), (.33, .15, z + .36)], .024, 'wood', 5); [shrub(m, .33 + .09 * cos(i * 2.1), .15 + .09 * sin(i * 2.1), z + .3 + .05 * i, .13, 'pomegranate', i) for i in range(3)]
    awning(m, .5, .76, -.24, .3, z + .6, z + .68, [SAFF, '#f0e2c4'], .05, .03, 4)
    for x in (.515, .745): m.tube([(x, -.225, z + .42), (x, -.225, z + .61)], .011, 'timber', 5); m.tube([(x, .285, z + .42), (x, .285, z + .69)], .011, 'timber', 5)
    m.lathe(-.62, .05, z + .51, [(.1, 0), (.12, .05), (.085, .12), (.03, .15), (0, .145)], 8, 'adobered', k=.3)
    for i, (x, y) in enumerate([(.45, -.68), (.56, -.72), (.53, -.63)]): pot(m, x, y, z, .13 - .02 * i, ['adobered', 'adobepale', 'adobered'][i])
    folk(m, .17, -.72, z, 3, .165, .2, 'adobered'); folk(m, -.08, -.1, z, 1, .15, 2)
    return fit(m, 512)
def village():
    """steep mud domes and flat houses round a well under one palm"""
    m = Model('village'); z = earth(m, .98, .76, 'packed', 'sandfloor', 5); dome = [(.245, 0), (.24, .2), (.205, .4), (.135, .59), (.055, .7), (0, .725)]
    for i, (x, y, k) in enumerate([(-.56, .26, 1.14), (-.1, .42, 1.3), (-.74, -.2, .9)]):
        m.lathe(x, y, z, [(r * k, h * k) for r, h in dome], 14, 'adobepale', k=.55); m.box(x, y, z, .5 * k, .5 * k, .2 * k, 'adobeplain', 'adobepale', k=.5, bev=.02); m.lathe(x, y, z + .7 * k, [(.055 * k, 0), (.06 * k, .03), (.03 * k, .035), (0, .03)], 8, 'adobered', k=.2); doorway(m, x, y - .25 * k, z, .13 * k, .27 * k, 'cedar', 'limewash', True)
        for a in (-.9, .9): (lambda r: m.box(x + sin(a) * r, y - cos(a) * r, z + .42 * k, .042, .02, .042, INK, turn=a))(.19 * k)
    shell(m, .52, .34, z, .66, .46, .5, 'adobeplain', 'adobepale', .045, .05, .0, .97, 'adobepale', k=.6); doorway(m, .4, .112, z, .15, .3, TURQ, 'limewash'); window(m, .66, .112, z + .22, .1, .13, 'limewash')
    for q in range(5): m.tube([(.28 + q * .12, .12, z + .405), (.28 + q * .12, .06, z + .405)], .014, 'timber', 5)
    awning(m, .2, .56, -.2, .1, z + .36, z + .42, [CRIM, '#f0e2c4'], .05, .03, 4)
    for x in (.215, .545): m.tube([(x, -.185, z), (x, -.185, z + .36)], .013, 'timber', 5)
    m.lathe(-.12, -.22, z, [(.15, 0), (.145, .1), (.1, .1), (.1, .03), (0, .03)], 12, 'goldpale', k=.2, mats=['goldpale', 'goldpale', INK, 'spring'])
    for q in (-1, 1): m.tube([(-.12 + q * .135, -.22, z + .08), (-.12 + q * .1, -.22, z + .36)], .014, 'timber', 5)
    m.tube([(-.28, -.22, z + .345), (.04, -.22, z + .345)], .016, 'timber', 6)
    date(m, .66, -.1, z, .96, 1); folk(m, .1, -.26, z, 2, .16, 1.9); folk(m, -.3, -.4, z, 4, .16, -2.3, 'adobered')
    sheep(m, .5, -.46, z, .4, 2.0)
    for i in range(3): pot(m, .29 + i * .09, .03 - .03 * (i % 2), z, .11, ['adobered', 'adobepale', 'adobered'][i])
    return fit(m, 512)
def farm():
    """a walled farm with a tower room, its channel, a barley strip, greens and an ox at the plough"""
    m = Model('farm'); z = earth(m, 1.0, .74, 'earth', 'sandfloor', 6)
    with m.at(-.5, .2, 0):
        m.box(0, 0, z, .74, .74, .014, 'sandfloor', k=.5); shell(m, 0, .27, z, .8, .3, .44, 'limewash', 'adobepale', .04, .05, cap='adobepale', k=.6); shell(m, -.25, .25, z + .36, .3, .32, .42, 'limewash', 'adobepale', .04, .05, taper=.96, cap='adobepale', k=.6)
        for x, y, w, d in ((-.375, -.13, .05, .5), (.375, -.13, .05, .5), (-.24, -.37, .32, .05), (.27, -.37, .26, .05)): m.box(x, y, z, w, d, .2, 'limewash', 'adobepale', k=.5)
        for x in (-.07, .12): m.box(x, -.37, z, .07, .1, .34, 'limewash', k=.4)
        m.box(.025, -.37, z + .31, .32, .13, .05, 'cedar', k=.3); window(m, -.25, .09, z + .52, .09, .13, 'adobepale'); doorway(m, .06, .12, z, .13, .27, TURQ, 'adobepale'); window(m, .27, .12, z + .17, .09, .13, 'adobepale')
        awning(m, -.36, -.12, -.1, .1, z + .3, z + .36, ['palmthatch'], .03, .02, 2); m.tube([(-.34, -.09, z), (-.34, -.09, z + .3)], .012, 'timber', 5); m.tube([(-.14, -.09, z), (-.14, -.09, z + .3)], .012, 'timber', 5); folk(m, .12, -.1, z, 0, .15, .4); pot(m, .28, -.2, z, .1)
    def strip(x0, x1, y, d, h, mat, top=None): m.box((x0 + x1) / 2, y, z, x1 - x0, d, h, mat, top, k=.28, bev=.012)
    m.box(.47, .26, z, .96, .6, .05, 'barley', k=.3, bev=.02)
    for j in range(7):                                                                                                                # standing barley: rows with ragged ears, one behind another
        y = .0 + .085 * j; n = 11; x0 = .0 + .02 * (j % 2); top = [z + .13 + .05 * rnd(i, j) + (.035 if i % 2 else 0) for i in range(n + 1)]
        for i in range(n):
            a, b = x0 + .086 * i, x0 + .086 * (i + 1); m.face([(a, y - .05, z + .045), (b, y - .05, z + .045), (b, y, top[i + 1]), (a, y, top[i])], 'barley', k=.2); m.face([(b, y + .04, z + .045), (a, y + .04, z + .045), (a, y, top[i]), (b, y, top[i + 1])], 'barley', k=.2)
    strip(-.05, .95, -.1, .085, .028, 'goldpale', 'spring'); m.box(-.05, -.3, z, .085, .46, .027, 'goldpale', 'spring', k=.28, bev=.012)
    for i in range(3):
        strip(.06, .62, -.24 - i * .13, .1, .03, 'earth'); [shrub(m, .11 + j * .1, -.24 - i * .13, z + .03, .052, ('greenfield', 'vine', 'greenfield')[i], j + i, seg=5) for j in range(6)]
    ox(m, .78, -.36, z, -pi / 2 + .1, 2.1); folk(m, .9, -.5, z, 4, .165, -.8)
    for x, y, h, s in ((-.76, -.46, .72, 1), (-.14, .5, .95, 4)): date(m, x, y, z, h, s, 10)
    return fit(m, 512)
# ---------- strong places ----------
def turret(m, x, y, z, w, h, mat, trim, steps=False, win=(0,), turn=0, step=.14, roof='packed', slit=.62):
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * 1.12, w * 1.12, h * .13, mat, trim, k=.62, bev=.02); shell(m, 0, 0, h * .12, w, w, h * .88, mat, roof, .05, .05, taper=.95, k=.62); q = w * .95; m.box(0, 0, h * .9, q * 1.07, q * 1.07, h * .045, trim, k=.4); crown(m, q * 1.0, q * 1.0, h, trim, .05, .1, step, steps=steps)
        for s in win:
            with m.at(0, 0, 0, s * pi / 2): opening(m, 0, -w / 2 * (1 - .05 * slit) - .004, h * slit, rarch(w * .2, h * .12, 4), .024, .03, trim, INK)
def castle1():
    """a square Roman fort of the desert road: four great corner towers, a twin-towered gate, a red-tiled headquarters and its standards"""
    m = Model('castle1'); z = earth(m, 1.0, .86, 'packed', 'sandfloor', 4); st, tr = 'limestone', 'gypsum'; X, Y = .7, .54
    m.box(0, 0, z, 1.3, 1.0, .012, 'sandfloor', k=.5)
    for x, y, w, d, s in ((-.45, -Y, .5, .13, 0), (.45, -Y, .5, .13, 0), (0, Y, 1.3, .13, 2), (-X, 0, .13, 1.0, 3), (X, 0, .13, 1.0, 1)):
        m.box(x, y, z, w, d, .5, st, 'packed', k=.62); L = w if s % 2 == 0 else d; n = max(2, round(L / .15))
        with m.at(x, y, z + .5, s * pi / 2): [m.box(-L / 2 + L * (i + .5) / n, -.04, 0, L / n * .58, .045, .1, tr, k=.35) for i in range(n)]
    for x in (-X, X):
        for y in (-Y, Y): turret(m, x, y, z, .38, .86 if y < 0 else .94, st, tr, win=(0, 1 if x > 0 else 3))
    for x in (-.235, .235): turret(m, x, -Y - .04, z, .25, .8, st, tr, win=(0,), step=.12)
    with m.at(0, -Y - .1, z): m.slab(rect(-.12, 0, .12, .58), [rarch(.18, .27, 10)], .16, st, k=.5); m.box(0, .08, .58, .25, .2, .035, tr, k=.3); [m.box(q * .07, .005, .61, .055, .045, .09, tr, k=.3) for q in (-1, 0, 1)]; opening(m, 0, -.002, .41, rect(-.06, 0, .06, .06), .02, .02, tr, CRIM, True)
    with m.at(0, -Y + .0, z): m.face([(-.095, .0, 0), (.095, .0, 0), (.095, .0, .37), (-.095, .0, .37)], 'cedar'); m.box(0, -.006, 0, .012, .008, .36, INK); [m.box(0, -.005, q, .18, .006, .018, '#c08a3e') for q in (.09, .22)]
    m.box(0, .14, z, .62, .42, .36, tr, k=.5); roof2(m, 0, .14, z + .36, .42, .62, .2, turn=pi / 2, wall=tr); doorway(m, 0, -.07, z, .12, .25, 'cedar', tr); [window(m, q * .2, -.07, z + .12, .07, .12, tr) for q in (-1, 1)]
    flag(m, -.235, -Y - .04, z + .76, .44, CRIM, .2, .24); flag(m, .235, -Y - .04, z + .76, .44, CRIM, .2, .24)
    m.face([(-.12, -.8, z + .004), (.12, -.8, z + .004), (.07, -.6, z + .005), (-.07, -.6, z + .005)], 'paving', k=.3)
    for x, c in ((-.17, 0), (.17, 0), (.36, 4)): folk(m, x, -.79, z, c, .165, .2)
    for x in (-.17, .17): m.tube([(x + .045, -.81, z), (x + .045, -.81, z + .25)], .007, 'timber', 4)
    return fit(m, 768)
def drum(m, x, y, z, r, h, mat, trim, band, n=16, mer=9, slits=()):
    """a round tower: battered foot, coloured courses, flaring crown with merlons"""
    m.lathe(x, y, z, [(r * 1.16, 0), (r * 1.03, h * .16), (r * 1.0, h * .17), (r * .96, h * .5), (r * .96, h * .58), (r * .95, h * .86), (r * 1.1, h * .93), (r * 1.1, h), (r * .92, h), (r * .92, h - .05), (0, h - .05)], n, mat, k=.62, mats=[mat, trim, mat, band, mat, trim, trim, trim, mat, 'packed'])
    for i in range(mer):
        a = 2 * pi * (i + .5) / mer
        with m.at(x + cos(a) * r * 1.01, y + sin(a) * r * 1.01, z + h, a + pi / 2): m.box(0, 0, 0, r * .44, r * .17, .095, trim, k=.35); m.box(0, 0, .095, r * .22, r * .17, .05, trim, k=.35)
    for a in slits:
        with m.at(x + sin(a) * r * .955, y - cos(a) * r * .955, 0, a): opening(m, 0, 0, z + h * .66, rarch(.05, .11, 4), .02, .025, trim, INK)
def castle2():
    """a gate fort with two great round towers, a keep rising behind them, purple and gold at the gate"""
    m = Model('castle2'); st, tr, bd = 'goldbig', 'goldpale', 'basaltbig'; z = earth(m, .98, .84, 'packed', 'sandfloor', 9, .04)
    pts = [(-.66, -.28), (-.66, .38), (.66, .38), (.66, -.28)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, z, math.atan2(d - b, c - a)): m.box(0, 0, 0, L, .13, .52, st, 'packed', k=.62); n = round(L / .16); [m.box(-L / 2 + L * (i + .5) / n, .045, .52, L / n * .58, .04, .1, tr, k=.35) for i in range(n)]
    for q in (-1, 1): m.box(q * .5, -.3, z, .4, .13, .52, st, 'packed', k=.62); [m.box(q * .5 + e * .11, -.345, z + .52, .1, .04, .1, tr, k=.35) for e in (-1, 0, 1)]
    for q in (-1, 1): drum(m, q * .34, -.38, z, .215, 1.02, st, tr, bd, 18, 9, (0, q * .9)); drum(m, q * .7, .36, z, .165, .74, st, tr, bd, 14, 7, (0,))
    m.box(0, -.26, z, .36, .3, .7, st, 'packed', k=.62); m.box(0, -.27, z + .7, .4, .33, .04, tr, k=.3)
    for i in range(3): m.box(-.12 + i * .12, -.41, z + .735, .07, .04, .1, tr, k=.35)
    opening(m, 0, -.41, z, rarch(.22, .3, 10), .045, .05, tr, 'cedar'); m.box(0, -.418, z, .012, .008, .39, INK); [m.box(0, -.416, z + h, .19, .006, .018, '#c08a3e') for h in (.1, .24)]
    opening(m, 0, -.41, z + .5, rarch(.1, .1, 6), .024, .03, tr, INK)
    shell(m, 0, .16, z, .56, .46, 1.12, st, 'packed', .05, .05, taper=.95, k=.62); m.box(0, .16, z + 1.0, .58, .48, .04, tr, k=.4); m.box(0, .16, z + .8, .562, .462, .05, bd, k=.4)
    with m.at(0, .16, 0): crown(m, .535, .44, z + 1.12, tr, .05, .13, .17, steps=True)
    for q in (-1, 0, 1): opening(m, q * .15, -.055, z + .86, rarch(.075, .07, 4), .02, .03, tr, INK)
    flag(m, 0, .16, z + 1.06, .5, PURP, .24, .28)
    for q in (-1, 1): m.both([(q * .34 - .07, -.625, z + .3), (q * .34, -.63, z + .24), (q * .34 + .07, -.625, z + .3), (q * .34 + .07, -.605, z + .62), (q * .34 - .07, -.605, z + .62)], 'silkpurple', k=.18)
    with m.at(0, -.66, 0): [folk(m, x, 0, z, c, .165, t) for x, c, t in ((-.1, 3, 0), (.12, 4, .3))]
    return fit(m, 768)
# ---------- town and trade ----------
def town():
    """gold houses packed round a columned temple and a street that comes in through an arch"""
    m = Model('town'); z = earth(m, 1.0, .78, 'paving', 'sandfloor', 2); w = ['gold', 'goldplain', 'goldpale', 'limewash']
    H = [(-.76, .36, .34, .3, .46, 0), (-.8, .0, .3, .32, .36, 1), (-.72, -.34, .36, .28, .3, 3), (-.42, .5, .3, .26, .6, 2), (-.37, -.38, .28, .3, .44, 0), (.8, .34, .32, .32, .5, 1), (.82, -.02, .28, .3, .38, 0), (.74, -.36, .34, .3, .32, 2), (.4, -.38, .28, .3, .48, 3), (.44, .52, .32, .24, .66, 0)]
    for i, (x, y, a, b, h, c) in enumerate(H):
        shell(m, x, y, z, a, b, h, w[c], ('packed', 'adobepale')[i % 2], .032, .04, 0, .985, 'goldpale', k=.55)
        if y < .2 or abs(x) > .7: doorway(m, x - a * .18, y - b / 2, z, .09, .18, [TURQ, 'cedar'][i % 2]); window(m, x + a * .22, y - b / 2, z + h * .5, .055, .09)
        else: window(m, x - .05, y - b / 2, z + h * .7, .055, .09); window(m, x + .07, y - b / 2, z + h * .7, .055, .09)
    for x, y, zz, a, c in ((-.8, .0, .36, .2, CRIM), (.74, -.36, .32, .22, SAFF)): awning(m, x - a / 2, x + a / 2, y - .12, y + .1, z + zz + .12, z + zz + .16, [c, '#f0e2c4'], .03, .02, 4); [m.tube([(x + q * a * .47, y - .11, z + zz - .04), (x + q * a * .47, y - .11, z + zz + .12)], .009, 'timber', 4) for q in (-1, 1)]
    m.box(0, .24, z, .56, .7, .1, 'goldpale', 'paving', k=.4); m.box(0, .24, z + .05, .62, .76, .045, 'goldpale', k=.4); Z = z + .1; m.box(0, .33, Z, .36, .46, .52, 'goldpale', k=.5)          # the temple
    for i in range(4): post(m, -.195 + i * .13, -.05, Z, .52, .031, 'goldpale')
    for i in range(3): [post(m, q * .225, .12 + i * .19, Z, .52, .03, 'goldpale', 7) for q in (-1, 1)]
    opening(m, 0, .1, Z, rect(-.06, 0, .06, .34), .024, .03, 'goldpale', INK); roof2(m, 0, .24, Z + .52, .47, .62, .24)
    with m.at(0, -.6, z): m.slab(rect(-.23, 0, .23, .44), [rarch(.2, .22, 8)], .13, 'gold', k=.45); m.box(0, .065, .44, .52, .19, .035, 'goldpale', k=.3); m.box(0, .065, .475, .44, .13, .09, 'gold', k=.4); m.box(0, .065, .565, .5, .17, .03, 'goldpale', k=.3); [post(m, q * .165, -.02, 0, .44, .024) for q in (-1, 1)]
    date(m, -.56, .16, z, .74, 1, 9); date(m, .58, .12, z, .66, 3, 9); shrub(m, .58, -.14, z, .07); folk(m, .02, -.24, z, 0, .14, .5)
    return fit(m, 768)
def market():
    """silk under silk: two big striped awnings over counters heaped with cloth, spice and glass, and a loaded camel"""
    m = Model('market'); z = earth(m, 1.0, .72, 'paving', 'sandfloor', 7)
    def stall(x, y, w, d, h, cols, goods, lay):
        with m.at(x, y, z):
            for a in (-w / 2, w / 2):
                for b, hh in ((-d / 2, h), (d / 2, h * 1.3)): m.box(a, b, 0, .034, .034, hh, 'timber', k=.2)
            awning(m, -w / 2 - .05, w / 2 + .05, -d / 2 - .1, d / 2 + .03, h + .01, h * 1.3 + .01, cols, .085, .045, 8); m.tube([(-w / 2 - .03, d / 2, h * 1.3), (w / 2 + .03, d / 2, h * 1.3)], .014, 'timber', 5)
            m.box(0, -d * .2, 0, w * .9, d * .44, .2, goods, k=.25); m.box(0, -d * .2, .2, w * .96, d * .5, .025, 'timberpale', k=.3)
            for i in range(6): lay(i, -w * .4 + w * .16 * i, -d * .2, .225)
    def cloth(i, x, y, h): c = SILK[i % 6]; [m.tube([(x, y - .1, h + .03 + .055 * j), (x, y + .1, h + .03 + .055 * j)], .032 - .003 * j, SILK[(i + j * 2) % 6], 6) for j in (0, 1)]
    def spice(i, x, y, h): m.lathe(x, y - .02, h, [(.05, 0), (.06, .045), (.048, .05), (0, .115)], 7, 'goldthatch', k=.1, mats=['goldthatch', 'goldthatch', ['#d9711c', '#8e1f2a', '#e8b52c', '#5d7a2c', '#e6d8b8', '#b3462a'][i]])
    stall(-.45, .2, .86, .5, .58, [CRIM, '#f6ead0'], 'silkred', cloth); stall(.48, .3, .72, .44, .5, [TURQ, '#f6ead0'], 'silkblue', spice)
    m.box(-.45, .44, z, .82, .05, .54, 'goldplain', k=.4); folk(m, -.5, .26, z, 3, .2, .1); folk(m, .5, .36, z, 4, .2, -.1)
    m.box(-.5, -.38, z, .5, .3, .009, 'silkpurple', k=.22, turn=.12)
    for i in range(4): m.lathe(-.66 + i * .1, -.36 + .03 * (i % 2), z + .009, [(.02, 0), (.045, .05), (.02, .1), (.03, .13), (0, .12)], 7, ['#37b5ac', '#d9a64e', '#2b6fb0', '#37b5ac'][i], k=.1)
    for i in range(3): pot(m, .02 + .1 * (i % 2), .08 - i * .09, z, .18 - .02 * i, ['adobered', 'adobepale', 'adobered'][i])
    dromedary(m, .58, -.34, z, pi + .3, 1.15, 'silkred'); folk(m, .12, -.44, z, 3, .19, -1.2); folk(m, -.13, -.5, z, 1, .19, 1.3); folk(m, -.84, -.24, z, 5, .18, .8)
    return fit(m, 512)
def mine():
    """a bench quarry of gold stone: clean cut steps in a rough hill, columns half freed from the bed, a crane and an ox sledge"""
    m = Model('mine'); z = earth(m, 1.0, .76, 'sandfloor', 'sandfloor', 1); st = 'goldbig'
    def hill_(u, v):                                                                                                                  # one rough hill bent round the cutting, steep where the stone was taken
        a = pi * (-.06 + 1.12 * u); h = (.3 + .74 * sin(pi * min(1, max(0, u))) ** .9) * (1 + .22 * (rnd(round(u * 20), 3) - .5)); R = (1.0, .93, .8, .64, .56)[v]; w = 1 + (.09 * (rnd(round(u * 20), v) - .5) if v else 0); return (cos(a) * R * w, .1 + sin(a) * R * w * .68, z - .02 + h * (0, .46, .86, 1, .0)[v] * (1 + .16 * (rnd(round(u * 20), v + 7) - .5)))
    for i in range(20):
        for v in range(4): q = [hill_(i / 20, v), hill_((i + 1) / 20, v), hill_((i + 1) / 20, v + 1), hill_(i / 20, v + 1)]; m.face(q[:3], ('rock', 'rock', 'rock', 'cliff')[v], k=.6); m.face([q[0], q[2], q[3]], ('rock', 'rock', 'rock', 'cliff')[v], k=.6)
    for u, e in ((0, 1), (1, -1)): q = [hill_(u, v) for v in range(5)]; m.face(q if e < 0 else q[::-1], 'rock', k=.6)
    for i, (x, y, q) in enumerate([(-.84, .0, .12), (.86, -.08, .13), (.7, -.16, .08), (-.66, -.08, .08)]): boulder(m, x, y, z, q, 'rock', i)
    for j, (w, d, h, y) in enumerate([(1.34, .62, .2, .26), (1.12, .44, .42, .34), (.8, .26, .66, .42)]):                                       # the benches, with the channels that free the next blocks
        m.box(0, y, z, w, d, h, st, 'goldpale', k=.55, bev=.012)
        for i in range(1, 5): m.box(-w / 2 + w * i / 5, y - d / 2 - .001, z + h - .19, .016, .012, .17, '#6a4630')
    for i in range(3): x = -.4 + i * .22; m.tube([(x, .1, z + .25), (x, -.06, z + .25)], .07, 'goldpale', 10, k=.3)
    for y in (-.2, -.4): m.lathe(.56 + y * .1, y, z, [(.095, 0), (.095, .15), (0, .15)], 12, 'goldpale', k=.3)
    m.tube([(.1, -.27, z + .07), (.5, -.4, z + .07)], .07, 'goldpale', 12, k=.3)                                                          # a finished shaft on the ground
    P = [(.16, .1, z + .2), (.5, .1, z + .2), (.3, .5, z + .42)]; T = (.34, -.06, z + 1.02); [m.tube([p, T], .022, 'timber', 6) for p in P]; m.tube([(T[0], T[1], T[2] - .03), (T[0], T[1] - .01, z + .58)], .008, '#4b3526', 4); m.box(T[0], T[1] - .01, z + .36, .22, .17, .15, 'goldpale', k=.3, turn=.2); m.tube([(T[0] - .09, T[1] - .01, z + .51), (T[0], T[1] - .01, z + .6), (T[0] + .09, T[1] - .01, z + .51)], .008, '#4b3526', 4); m.lathe(T[0], T[1] - .05, T[2] - .09, [(.0, 0), (.045, .01), (.045, .035), (0, .045)], 8, 'timberpale')
    with m.at(-.34, -.43, z): m.box(0, 0, .03, .36, .24, .03, 'timber', k=.2); [m.box(0, q * .09, 0, .42, .035, .035, 'timber', k=.2) for q in (-1, 1)]; m.box(0, 0, .06, .26, .2, .17, 'goldpale', k=.3, bev=.008); m.tube([(-.2, 0, .05), (-.34, 0, .08)], .01, '#4b3526', 4)
    ox(m, -.74, -.36, z, pi, 2.0); ox(m, -.74, -.51, z, pi, 2.0, '#d8c3a0'); folk(m, -.05, -.5, z, 0, .17, -1.5); folk(m, -.1, .1, z + .2, 1, .16, .4); folk(m, .78, -.34, z, 0, .17, -.9)
    return fit(m, 512)
def boat():
    """a broad Euphrates trader with one great square sail, its bow to the left"""
    m = Model('boat'); N = 12; f = lambda u: -1.0 + 2.0 * u; wid = lambda u: .016 + .284 * sin(pi * min(1, max(0, u * .98 + .01))) ** .55; sheer = lambda u: .24 + .62 * abs(u - .52) ** 2.3 * 1.9
    def rib(u): w, h = wid(u), sheer(u); e = .05 * (2 * u - 1) ** 2; return [(0, e), (w * .62, .012 + e), (w * .94, .5 * h), (w * .99, .76 * h), (w, h)]
    for i in range(N):
        a, b = i / N, (i + 1) / N; A, B = rib(a), rib(b); xa, xb = f(a), f(b)
        for s in (-1, 1):
            for j in range(4):
                q = [(xa, s * A[j][0], A[j][1]), (xb, s * B[j][0], B[j][1]), (xb, s * B[j + 1][0], B[j + 1][1]), (xa, s * A[j + 1][0], A[j + 1][1])]; m.face(q if s < 0 else q[::-1], ['timber', 'timber', 'cedar', TURQ][j], k=.3)
            i0, i1 = (A[4][0] - .035, B[4][0] - .035); q = [(xa, s * A[4][0], A[4][1]), (xb, s * B[4][0], B[4][1]), (xb, s * i1, B[4][1] + .004), (xa, s * i0, A[4][1] + .004)]; m.face(q if s < 0 else q[::-1], 'timberpale', k=.2)
            q = [(xa, s * i0, A[4][1] + .004), (xb, s * i1, B[4][1] + .004), (xb, s * i1, .15), (xa, s * i0, .15)]
            if 0 < i < N - 1: m.face(q if s < 0 else q[::-1], 'timber', k=.3)
        if i in (0, N - 1): i0, i1 = max(.001, A[4][0] - .03), max(.001, B[4][0] - .03); m.face([(xa, -i0, A[4][1] - .012), (xb, -i1, B[4][1] - .012), (xb, i1, B[4][1] - .012), (xa, i0, A[4][1] - .012)], 'timberpale', k=.2)
        if 0 < i < N - 1: m.face([(xa, -(A[4][0] - .035), .15), (xb, -(B[4][0] - .035), .15), (xb, B[4][0] - .035, .15), (xa, A[4][0] - .035, .15)], 'timberpale', k=.25)
    for s, x, r in ((-1, -1.0, .0), (1, 1.0, .0)): h = sheer(0 if s < 0 else 1); m.tube([(x, 0, .03), (x, 0, h + .17)], .066, 'cedar', 8, r1=.04); m.tube([(x * 1.03, 0, h + .14), (x * .87, 0, h + .2)], .042, 'cedar', 8, r1=.03); m.lathe(x * .87, 0, h + .17, [(0, 0), (.04, .035), (0, .07)], 7, 'gilt')
    m.tube([(0, 0, .15), (0, 0, 1.56)], .032, 'timber', 7, r1=.02); a = -.62; U, B = (cos(a), sin(a)), (sin(a), -cos(a)); z0, z1, W = .5, 1.4, .66       # the yard is braced round, so the sail stands broad to the south and fills towards the bow
    P = lambda u, v, o=0: (lambda s, b: (U[0] * s + B[0] * b, U[1] * s + B[1] * b, z0 + (z1 - z0) * v + .07 * (1 - v) * sin(pi * u)))((2 * u - 1) * W * (.94 + .06 * v), .045 + o + .25 * sin(pi * min(1, v * .85 + .12)) * sin(pi * (.12 + .76 * u)))
    col = lambda i: 'legionred' if i in (1, 2, 5, 6) else 'limewash'
    for i in range(8):
        e = .0016 * (i in (1, 2, 5, 6))
        for j in range(5): m.both([P(i / 8, j / 5, e), P((i + 1) / 8, j / 5, e), P((i + 1) / 8, (j + 1) / 5, e), P(i / 8, (j + 1) / 5, e)], col(i), k=.5)
    m.tube([(U[0] * q * W + B[0] * .07, U[1] * q * W + B[1] * .07, z1 + .012) for q in (-1.12, 0, 1.12)], .027, 'timber', 6); m.tube([P(0, 0), P(.5, 0), P(1, 0)], .014, 'timberpale', 5)
    for e, x in ((-1, -.93), (1, .93)): m.tube([(0, 0, 1.5), (x, 0, .6)], .007, '#4b3526', 4)
    for e in (0, 1): p = P(e, 0); m.tube([p, (.34 + e * .3, (-1, 1)[e] * .18, .3)], .007, '#4b3526', 4) if e else m.tube([p, (-.5, -.2, .3)], .007, '#4b3526', 4)
    m.both([(0, 0, 1.56), (.2, -.03, 1.53), (.03, -.01, 1.46)], TURQ)
    for s in (-1, 1): m.tube([(.74, s * .24, .46), (.9, s * .33, .04)], .016, 'timberpale', 5); m.box(.9, s * .33, .0, .1, .02, .2, 'timberpale', k=.2)
    awning(m, .42, .84, -.2, .0, .62, .74, ['palmthatch'], .03, .0, 3, False); awning(m, .42, .84, .2, .0, .62, .74, ['palmthatch'], .03, .0, 3, False)
    for x in (.44, .82):
        for s in (-1, 1): m.tube([(x, s * .17, .2), (x, s * .17, .63)], .013, 'timber', 5)
    for i, x in enumerate((-.62, -.48, -.34)): [pot(m, x, q * .07, .15, .24, ('adobered', 'adobepale')[(i + (q > 0)) % 2]) for q in (-1, 1)]
    for x, y, c, h in ((-.16, -.08, 'silkblue', .17), (-.16, .1, 'silkgold', .2), (.2, -.07, 'silkpurple', .18), (.2, .1, 'silkred', .2)): m.box(x, y, .15, .2, .15, h, c, k=.2, bev=.025)
    folk(m, .36, -.1, .15, 1, .22, .4); folk(m, .66, 0, .16, 0, .22, pi / 2); folk(m, -.78, 0, .17, 4, .22, -pi / 2)
    return fit(m, 512)
