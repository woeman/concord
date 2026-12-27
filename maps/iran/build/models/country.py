"""Iran's working country: bridges, fields, camps and boats, and the houses, forts and farms that stand all over the board.
The same rules as monuments.py: each function returns (Model, picture size) and its docstring says what it is."""
from kit import *
from monuments import arcade, crenels, fortress, minaret, pishtaq, windcatcher

DARK = '#33241a'
CLOTH = ['#a8322c', '#1f6f78', '#e9dcc0', '#c9973a', '#2f4f86', '#6b4a6e']

def person(m, x, y, z, c=0, h=.085, turn=0):
    """someone at work, seen from a long way up: a robe, shoulders, a head and a scarf"""
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.02, 0), (.015, .035), (.018, .058), (.007, .066)], 8, CLOTH[c % 6], k=.1); m.lathe(0, 0, .064, [(.006, 0), (.0105, .009), (.009, .019), (0, .024)], 8, CLOTH[(c + 2) % 6], k=.1); m.box(0, -.0085, .07, .011, .005, .011, '#c98f63')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTH[c % 6], 5)

def sheep(m, x, y, z, turn=0, dark=False, k=1):
    with m.at(x, y, z, turn, k):
        w = '#4a3a30' if dark else 'wool'; m.tube([(-.026, 0, .03), (0, 0, .033), (.024, 0, .031)], .0155, w, 8, k=.1); m.bush(-.03, 0, .022, .008, w, 1, seg=6); m.tube([(.03, 0, .038), (.044, 0, .033)], .008, '#4a3a30', 6, r1=.005)
        for a in (-.018, .018):
            for q in (-1, 1): m.tube([(a, q * .008, .024), (a, q * .008, 0)], .003, '#4a3a30', 4)

def door(m, w=.05, h=.1, mat='mudpale', leaf='wood', arched=True):
    """a doorway with a wooden leaf, set on a wall that faces the reader at y = 0"""
    m.slab(rect(-w * .85, 0, w * .85, h * 1.28), [arch(w, h * .62, h, 5) if arched else rect(-w / 2, 0, w / 2, h)], .012, mat, k=.2, back=leaf)

def field(m, x, y, w, d, mat, crop, rows=8, r=.018, seed=0, z=.0, sq=.8, gap=1.8):
    m.box(x, y, z, w, d, .012, 'soil', k=.4)
    for i in range(rows):
        X = x - w / 2 + w * (i + .5) / rows; m.box(X, y, z + .01, w / rows * .55, d * .97, .009, mat, k=.3); n = max(2, int(d / (r * gap)))
        for j in range(n): m.bush(X + (rnd(i * 31 + j, seed) - .5) * r * .4, y - d / 2 + d * (j + .5) / n, z + .018, r * (.8 + .4 * rnd(j, i + seed)), 'leaf' if crop == 'berry' and rnd(j, i) > .68 else crop, i + j, seg=5, sq=sq)

def wall(m, pts, h=.09, t=.03, mat='mud'):
    for (a, b), (c, d) in zip(pts, pts[1:]):
        with m.at((a + c) / 2, (b + d) / 2, 0, math.atan2(d - b, c - a)): m.box(0, 0, 0, math.hypot(c - a, d - b) + t, t, h, mat, k=.35, taper=.9, bev=.005)

def river(m, half, wide, seed=0, mat='water', y=0, z=.012):
    """a reach of water, or a strip of turf, with soft uneven banks"""
    n = 26; edge = lambda i, q: (-half + 2 * half * i / n, y + q * wide * (1 - abs(2 * i / n - 1) ** 6 * .75) * (1 + .22 * noise3(i * .33, q * 3, seed))); m.water([edge(i, -1) for i in range(n + 1)] + [edge(i, 1) for i in range(n, -1, -1)], z, mat)

# ---------- landmarks ----------
def siosepol():
    """Si-o-se-pol: the bridge of thirty-three arches at Isfahan, two storeys of brick on stone piers over the Zayandeh Rud"""
    m = Model('siosepol'); river(m, 1.38, .5, 1); n = 17; L = 2.3; w = L / n
    for q in (-1, 1):
        with m.at(0, q * .13, .012, 0 if q < 0 else pi):
            H = [arch(w * .68, .1, .17, 6, .0, -L / 2 + w * (i + .5)) for i in range(n)]; U = [arch(w * .32, .27, .305, 5, .225, -L / 2 + w * (i / 2 + .25)) for i in range(n * 2)]
            m.slab(rect(-L / 2, 0, L / 2, .205), H, .26 if q < 0 else .02, 'brick', k=.25, edge=q > 0); m.slab(rect(-L / 2, .205, L / 2, .335), U, .06, 'brick', k=.2, back='brickpale', jamb='brickpale')
            m.box(0, .0, .2, L, .03, .012, 'glaze', k=.1); m.box(0, .03, .33, L, .075, .012, 'brickpale', k=.2)
    m.box(0, 0, .19, L, .24, .025, 'stone', k=.25)
    for i in range(n + 1): x = -L / 2 + w * i; m.prism([(x - w * .17, -.13), (x, -.24), (x + w * .17, -.13), (x + w * .17, .13), (x, .24), (x - w * .17, .13)], .0, .075, 'stone', k=.2)
    for q in (-1, 1):
        for p in (-1, 1): m.lathe(q * L / 2, p * .135, 0, [(.045, 0), (.04, .36), (.047, .365), (.047, .385), (0, .4)], 12, 'brick', k=.2)
        m.box(q * 1.24, 0, 0, .2, .34, .2, 'brick', 'stone', k=.25)
        for i in range(7): x = q * (.25 + i * .15); m.tree(x, .68 + .06 * rnd(i, q), 0, .27 + .05 * rnd(i), 'leaf', i); m.tree(x + .05, -.7 - .06 * rnd(i, q + 3), 0, .24 + .05 * rnd(i, 2), 'leaf', i + 9) if i % 2 else None
    for i in range(9): person(m, -.95 + i * .24, -.02 + .1 * (rnd(i) - .5), .215, i, .07, i)
    river(m, 1.3, .2, 7, 'grass', .7, .008); river(m, 1.3, .2, 9, 'grass', -.72, .008); return m, 1024

def susa():
    """Susa of the Elamites: the walled mound above the river, and the high temple with bronze horns that an Assyrian carved before he burned it"""
    m = Model('susa'); m.hill(0, .16, .92, .2, 'tan', 9, 44, 6, .8, .09, .74); river(m, 1.1, .13, 3, 'water', -.86); P = [(cos(a) * .66, .16 + sin(a) * .6) for a in [i * 2 * pi / 14 + .22 for i in range(14)]]
    for i, (a, b) in enumerate(P):
        c, d = P[(i + 1) % 14]; L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, .19, math.atan2(d - b, c - a)): m.box(0, 0, 0, L, .055, .12, 'brickred', k=.28, taper=.97); crenels(m, -L / 2, L / 2, -.012, .118, 5, .03, .024, .022, 'brickred')
        with m.at(a, b, .18, math.atan2(b - .16, a)): m.box(0, 0, 0, .1, .1, .19, 'brickred', k=.28, taper=.95); m.box(0, 0, .15, .1, .1, .014, 'glaze', k=.08); [m.box(p * .035, q * .035, .188, .028, .028, .026, 'brickred') for p in (-1, 1) for q in (-1, 1)]
    with m.at(0, .3, .2):  # the high temple
        z = 0
        for w, h in ((.56, .13), (.42, .13), (.3, .12)):
            m.box(0, 0, z, w, w * .86, h, 'brickred', 'mudred', k=.22, taper=.97, bev=.006)
            for i in range(7): m.box((i - 3) * w * .135, -w * .428, z, w * .05, .014, h * .92, 'brickred', k=.2) if abs(i - 3) > .5 else None
            z += h
        m.box(0, 0, z, .2, .17, .15, 'cobalt', 'mudred', k=.14); m.box(0, 0, z + .14, .22, .19, .016, 'glaze', k=.08)
        with m.at(0, -.087, z): m.slab(rect(-.035, 0, .035, .11), [arch(.036, .05, .085, 5)], .012, 'yellow', k=.15, back='#2a1c12')
        for p in (-1, 1):
            for q in (-1, 1): m.tube([(p * .09, q * .075, z + .15), (p * .125, q * .09, z + .2), (p * .12, q * .088, z + .25), (p * .1, q * .08, z + .28)], .013, '#c98f3a', 7, r1=.003)
        n = 14
        for j in range(n): t = j / n; m.box(0, -.52 + .28 * t + .01, 0, .1, .28 / n, .02 + .24 * t, 'brickpale', k=.18)
    k = 0
    for i in range(7):
        for j in range(3):
            x, y = -.45 + i * .15, -.27 + j * .15; k += 1
            if abs(x) < .1 or math.hypot(x / .56, (y - .16) / .5) > .95 or (y > -.02 and abs(x) < .32): continue
            w, h = .11 + .02 * rnd(k), .06 + .06 * rnd(k, 1); m.box(x, y, .2, w, .12, h, 'mud' if k % 2 else 'mudpale', k=.25, bev=.005); m.box(x, y, .2 + h, w * .9, .108, .01, 'mudpale', '#c9a877', k=.2); m.box(x, y - .061, .2, .025, .005, .05, '#33241a')
    with m.at(0, -.44, .17):
        for q in (-1, 1): m.box(q * .085, 0, 0, .09, .13, .24, 'brickred', k=.25, taper=.95); m.box(q * .085, 0, .2, .092, .132, .016, 'glaze', k=.08); crenels(m, q * .085 - .04, q * .085 + .04, -.054, .238, 3, .026, .024, .022, 'brickred')
        m.box(0, .02, .13, .1, .08, .07, 'brickred', k=.2); m.box(0, -.075, .005, .1, .13, .02, 'stone', k=.2)
    for i in range(13): a = 3.3 + i * .47; m.palm(cos(a) * .95, .1 + sin(a) * .84, 0, .27 + .08 * rnd(i), i, 8) if abs(cos(a)) > .16 else None
    return m, 1024

def oldbridge():
    """Pol-e Dokhtar country: a Sasanian bridge of tall pointed arches on boat-shaped piers, one span long fallen"""
    m = Model('oldbridge'); river(m, 1.12, .44, 4, 'lake'); X = [-.86, -.44, .02, .5, .92]; P = [.34, .5, .56, .46, .3]
    for i, (a, b) in enumerate(zip(X, X[1:])):
        w = b - a; h = min(P[i], P[i + 1]); t = max(P[i], P[i + 1]); c = (a + b) / 2
        if i == 2:  # the fallen span: two broken springers
            for q, x in ((1, a), (-1, b)): m.box(x + q * .055, .0, 0, .11, .26, (h + .02) * (1 if q > 0 else .8), 'brickred', k=.24, taper=.85)
            continue
        with m.at(0, -.13, .0): m.slab([(a, 0), (b, 0), (b, P[i + 1] + .06), (a, P[i] + .06)], [arch(w * .72, h * .42, h * .92, 9, 0, c)], .26, 'brickred', k=.24); m.slab([(a, P[i] + .055), (b, P[i + 1] + .055), (b, P[i + 1] + .09), (a, P[i] + .09)], [], .03, 'stone', k=.2)
        with m.at(0, .1, 0): m.slab([(a, P[i] + .055), (b, P[i + 1] + .055), (b, P[i + 1] + .09), (a, P[i] + .09)], [], .03, 'stone', k=.2)
        with m.at(0, -.136, 0): m.slab([(a + w * .1, h * .2), (b - w * .1, h * .2), (b - w * .1, h * .99), (a + w * .1, h * .99)], [arch(w * .73, h * .42, h * .925, 9, h * .2, c)], .008, 'stone', k=.12)
    for x, h in zip(X, P): m.prism([(x - .075, -.15), (x, -.32), (x + .075, -.15), (x + .075, .15), (x, .3), (x - .075, .15)], 0, h * .42, 'stone', k=.22, taper=.9); m.lathe(x, -.17, h * .42, [(.06, 0), (.0, .09)], 8, 'stone', k=.2)
    for q in (-1, 1): m.hill(q * 1.02, 0, .3, .33 if q < 0 else .28, 'tan', q + 5, 20, 6, 1.0, .2, .3)
    for i in range(7): m.lathe(.24 + rnd(i) * .2, -.3 + rnd(i, 1) * .5, 0, [(.05, 0), (.04, .03), (0, .045)], 6, 'brickred', k=.2)
    for i in range(9): x = -1.0 + i * .25; m.tree(x, .62 + .1 * rnd(i), 0, .22 + .08 * rnd(i, 2), 'leaf', i); m.bush(x + .1, -.66, 0, .05, 'leaf', i)
    return m, 1024

def dam():
    """The Karaj dam: a thin double-curved wall of pale concrete holding a blue lake between brown mountains"""
    m = Model('dam'); H = .62
    def wallf(u, v): a = (u - .5) * 1.5; r = .62 - .05 * sin(v * pi) - .04 * (1 - v); return (sin(a) * r * 1.02, .42 - cos(a) * r * .75, H * v)
    m.mesh(lambda u, v: wallf(u, v), 28, 8, 'marble', k=.34)
    for i in range(28): a, b = wallf(i / 28, 1), wallf((i + 1) / 28, 1); m.face([a, b, (b[0], b[1] + .05, H), (a[0], a[1] + .05, H)], 'stone', k=.2); m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, H, .034, .012, .022, 'marble', k=.1, turn=math.atan2(b[1] - a[1], b[0] - a[0]))
    m.water([(sin((i / 20 - .5) * 1.5) * .6, .46 - cos((i / 20 - .5) * 1.5) * .45) for i in range(21)] + [(.62, .98), (.2, 1.06), (-.25, 1.02), (-.6, .95)], H * .86, 'lake')
    def side(q, s):
        def f(u, v): y = -.72 + 1.8 * u; e = min(1, (1 - abs(2 * u - 1)) * 4) ** .7; n = fbm(u * 3, v * 2.6, 0, s); x = .3 + .22 * (1 - math.exp(-((y - .05) / .22) ** 2)) * .25 + .0 + v * .78 + n * .06; h = (sin(min(1, v * 1.35) * pi * .5) ** .8 * (.82 + .3 * n) * (1 - max(0, v - .72) / .28 * 1.0)) * e; return (q * x, y, max(0, h))
        m.mesh(f if q < 0 else (lambda u, v: f(1 - u, v)), 30, 18, 'tan', uv=(3, 1.6))
    side(1, 3); side(-1, 11)
    m.box(0, -.3, 0, .3, .13, .08, 'white', 'greystone', k=.2); m.water([(-.12, -.98), (.12, -.98), (.17, -.38), (-.17, -.38)], .01, 'water')
    for i in range(10): m.tree((-1) ** i * (.22 + .1 * rnd(i)), -.5 - .05 * i, 0, .16 + .06 * rnd(i, 1), 'leaf', i)
    m.smooth = 50; return m, 1024

def bazaar():
    """The bazaar of Tabriz: long brick halls under rows of domes, with a tiled gateway and the goods set out"""
    m = Model('bazaar')
    def hall(L, w=.27):
        m.box(0, 0, 0, L, w - .044, .2, 'brick', 'mudpale', k=.25); n = round(L / .2)
        for i in range(n): x = -L / 2 + L * (i + .5) / n; m.lathe(x, 0, .198, [(.09, 0), (.088, .02), (.07, .056), (.038, .08), (.02, .085), (.02, .096), (0, .1)], 14, 'brickpale', k=.2)
        for q in (0, pi):
            with m.at(0, 0, 0, q): arcade(m, -L / 2, L / 2, -w / 2 - .004, 0, .2, n, .025, 'brick', 'brickpale', 1)
    with m.at(0, 0, .015): hall(1.9)
    for x in (-.6, .02, .64):
        for q in (-1, 1):
            with m.at(x, q * .43, .015, pi / 2): hall(.6)
    m.lathe(.02, 0, .2, [(.17, 0), (.165, .06), (.17, .065)], 24, 'glaze', around=5); m.dome(.02, 0, .262, .16, .15, 'brickpale', 24, 7); pishtaq(m, .02, -.79, .015, .3, .4, .09); m.box(0, 0, 0, 2.05, 1.6, .016, 'stone', k=.4)
    for i in range(16):
        x = -.9 + (i % 8) * .26; y = -.88 if i < 8 else .88
        if abs(x - .02) < .16 and i < 8: continue
        for q in (-1, 1): m.tube([(x + q * .06, y + .04, 0), (x + q * .06, y + .04, .12)], .004, 'wood', 4)
        m.both([(x - .07, y - .05, .085), (x + .07, y - .05, .085), (x + .07, y + .06, .125), (x - .07, y + .06, .125)], CLOTH[i % 6]); m.box(x, y, 0, .11, .05, .035, 'wood', k=.1); [m.bush(x - .035 + j * .035, y, .038, .015, ['#d9812e', '#8c2f2a', '#e3b23c'][j], j, seg=6) for j in range(3)]; person(m, x + .05, y - .08, 0, i, .07, i)
    return m, 1024

def kandovan():
    """Kandovan: a village cut into cones of volcanic rock, with people still at home behind the painted shutters"""
    m = Model('kandovan'); m.hill(0, .35, 1.0, .3, 'tan', 6, 30, 7, 1.1, .1, .3); g = lambda x, y: .3 * max(0, 1 - max(0, math.hypot(x, y - .35) - .3) / .72) ** 1.1
    for i in range(17):
        a = i * 2.4; r = .16 + .19 * i ** .52; x, y = cos(a) * r * .95, .16 + sin(a) * r * .72; h = .42 + .22 * rnd(i, 4) - .12 * (y < -.2); w = .15 + .035 * rnd(i, 5); z = g(x, y) - .04
        def cone(u, v, x=x, y=y, h=h, w=w, z=z, i=i): a = u * 2 * pi; q = w * (1 - v ** 1.5 * .97) * (1 + .16 * fbm(cos(a) + i, sin(a), v * 2, i)); return (x + cos(a) * q, y + sin(a) * q, z + h * v)
        m.mesh(cone, 18, 10, 'tan', uv=(1.4, 1), k=.5)
        for j in range(3):
            q = -pi / 2 + (j - 1) * .75 + .2 * rnd(i, j); v = (.36, .1, .56)[j]; wh = .06 if j != 1 else .075; p, t = cone(q / (2 * pi), v), cone(q / (2 * pi), v + wh / h)
            with m.at(p[0], p[1], p[2], q + pi / 2, tilt=-math.atan2(math.hypot(p[0] - t[0], p[1] - t[1]), wh)): m.box(0, .004, 0, .042, .02, wh, 'white'); m.box(0, -.005, .006, .028, .012, wh - .014, ['#1f62a8', 'wood', '#2f7f74'][i % 3])
    for i in range(9): x, y = -.85 + i * .21, -.62 - .06 * rnd(i); m.tree(x, y, 0, .2 + .07 * rnd(i, 1), 'leaf', i)
    for i in range(6): person(m, -.4 + i * .16, -.5, .02, i, .075, i)
    return m, 1024

def derrick():
    """Masjed Soleyman, 1908: the wooden derrick over the first oil well in the Middle East, its boiler, tanks and pipe"""
    m = Model('derrick'); H = 1.05; B = .2; T = .045; L = lambda t: B + (T - B) * t
    with m.at(-.1, .08, .012):
        m.box(0, 0, 0, .5, .5, .035, 'wood', k=.2)
        for a in (-1, 1):
            for b in (-1, 1): m.tube([(a * B, b * B, .03), (a * T, b * T, H)], .013, 'wood', 5)
        for i in range(8):
            t, u = i / 8, (i + 1) / 8
            for k in range(4):
                c = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; (a, b), (d, e) = c[k], c[(k + 1) % 4]; p, q = L(t), L(u); z0, z1 = .03 + (H - .03) * t, .03 + (H - .03) * u
                m.tube([(a * p, b * p, z0), (d * q, e * q, z1)], .0055, 'wood', 4); m.tube([(d * p, e * p, z0), (a * q, b * q, z1)], .0055, 'wood', 4); m.tube([(a * q, b * q, z1), (d * q, e * q, z1)], .007, 'wood', 4)
        m.box(0, 0, H, .13, .13, .025, 'wood', k=.1); m.lathe(0, 0, H + .02, [(.03, 0), (.03, .02), (0, .02)], 10, '#3a3638'); m.tube([(0, 0, .03), (0, 0, H)], .005, '#3a3638', 5); m.tube([(-.36, 0, .16), (.0, 0, .22)], .016, 'wood', 6); m.box(-.2, 0, .03, .04, .05, .16, 'wood', k=.1)
        m.box(.33, .02, 0, .22, .3, .14, 'wood', '#7d6a58', k=.2); m.both([(.2, -.15, .15), (.46, -.15, .15), (.46, .02, .215), (.2, .02, .215)], '#8a7a68'); m.both([(.2, .19, .15), (.46, .19, .15), (.46, .02, .215), (.2, .02, .215)], '#8a7a68')
    m.tube([(-.7, .3, .1), (-.42, .3, .1)], .07, '#3a3638', 12); m.lathe(-.66, .3, .15, [(.018, 0), (.016, .28), (.024, .29), (.024, .31)], 8, '#3a3638'); [m.box(x, .3, 0, .05, .12, .06, 'brickred', k=.2) for x in (-.65, -.47)]
    for x, y, r in ((.55, -.3, .13), (.55, .3, .13), (.28, -.42, .1)): m.lathe(x, y, .012, [(r, 0), (r, .15), (r * .97, .155), (0, .19)], 20, '#8f8f86', k=.3); [m.ring(x, y, .03 + i * .05, r, .004, .008, 20, '#6b5a48') for i in range(3)]
    m.tube([(.0, -.2, .03), (.0, -.42, .03), (.3, -.55, .03), (.84, -.56, .03)], .011, '#5a4a3a', 6)
    for i in range(9): m.lathe(-.6 + (i % 5) * .058, -.35 - (i // 5) * .058, .012, [(.024, 0), (.027, .03), (.024, .06), (0, .06)], 9, ['#3a3638', '#6b2f24'][i % 2])
    for i in range(6): person(m, -.35 + .14 * i, -.3 - .1 * rnd(i), .012, i, .08, i)
    return m, 1024

def garden():
    """Shahzadeh Garden near Mahan: water stepping down a walled garden in bare desert, a pavilion at the top"""
    m = Model('garden'); W, D = .52, 1.05; st = 6
    for i in range(st):
        y = -D + .1 + (i + .5) * (2 * D - .45) / st; d = (2 * D - .45) / st; z = i * .034; m.box(0, y, 0, W * 2 - .06, d, z + .02, 'grass', k=.35); m.box(0, y, z + .02, .26, d, .006, 'marble', k=.2); m.box(0, y, z + .026, .15, d * .92, .003, 'water', k=.3)
        m.face([(-.075, y - d / 2 - .002, z + .026), (.075, y - d / 2 - .002, z + .026), (.075, y - d / 2 + .006, z + .028), (-.075, y - d / 2 + .006, z + .028)], 'white')
        if i: m.face([(-.075, y - d / 2 - .004, z - .012), (.075, y - d / 2 - .004, z - .012), (.075, y - d / 2 - .001, z + .028), (-.075, y - d / 2 - .001, z + .028)], '#d6eef0')
        for q in (-1, 1): m.box(q * .16, y, z + .02, .03, d * .9, .02, 'leafdark', k=.2); m.cypress(q * .2, y - d * .22, z + .02, .3, i); m.cypress(q * .2, y + d * .24, z + .02, .28, i + 5); m.tree(q * .33, y, z + .02, .2 + .05 * rnd(i, q), 'leaf', i); m.tree(q * .43, y + .08, z + .02, .19 + .05 * rnd(i, q + 4), 'leaf', i + 3); [m.bush(q * (.245 + .02 * j), y - d * .4 + .06 * j, z + .025, .013, ['#c8323c', '#e88aa0', '#e3b23c', '#efe9da'][j], j, seg=5) for j in range(4)]
    wall(m, [(-W, -D), (-W, D)], .16); wall(m, [(W, -D), (W, D)], .16); wall(m, [(-W, D), (W, D)], .3)
    for q in (-1, 1): m.box(q * W * .6, -D, 0, W * .7, .06, .16, 'mudpale', k=.3)
    arcade(m, -.24, .24, -D - .05, 0, .26, 5, .05, 'white', 'glaze', 1); m.box(0, -D + .06, 0, .46, .12, .258, 'white', 'mudpale', k=.25)
    with m.at(0, D - .24, .2):
        m.box(0, .04, -.2, .84, .28, .2, 'stone', k=.3); m.box(0, .06, 0, .74, .2, .3, 'white', 'mudpale', k=.3); arcade(m, -.38, .38, -.09, 0, .3, 7, .05, 'white', 'glaze', 2); m.box(0, .06, .3, .78, .24, .014, 'cobalt', 'mudpale', k=.1)
        m.box(0, .06, .31, .24, .16, .1, 'white', 'mudpale', k=.2); arcade(m, -.12, .12, -.03, .31, .1, 3, .02, 'white', 'glaze', 1)
    return m, 1024

def saffron():
    """The saffron harvest of Khorasan: rows of purple crocus picked before sunrise, and the red threads drying on trays"""
    m = Model('saffron'); field(m, -.12, .06, 1.5, 1.24, 'soil', 'crocus', 11, .03, 2, 0, .75, 1.9)
    for i in range(9): person(m, -.75 + (i % 5) * .32 + .05 * rnd(i), -.42 + (i // 5) * .55 + .12 * rnd(i, 1), .02, i, .1, i); m.lathe(-.7 + (i % 5) * .32, -.45 + (i // 5) * .55, .012, [(.026, 0), (.034, .028), (.03, .028), (.0, .02)], 9, 'wood', k=.1); m.bush(-.7 + (i % 5) * .32, -.45 + (i // 5) * .55, .02, .02, 'crocus', i, seg=6)
    for i in range(3): x, y = .84, -.42 + i * .38; m.box(x, y, 0, .28, .26, .16, 'mud', 'mudpale', k=.3, bev=.008); m.lathe(x, y, .16, [(.11, 0), (.1, .03), (.06, .07), (0, .085)], 14, 'mudpale', k=.2); m.box(x - .144, y, 0, .008, .05, .09, 'wood', k=.1); m.box(x - .142, y + .08, .06, .006, .03, .035, DARK)
    for i in range(8): x, y = -.72 + i * .2, -.74; m.box(x, y, 0, .15, .1, .012, 'wood', k=.1); m.bush(x - .03, y, .01, .032, '#b3201e' if i % 2 else 'crocus', i, sq=.3, seg=7); m.bush(x + .035, y, .01, .026, '#d9581e' if i % 2 else 'crocus', i + 1, sq=.3, seg=7)
    return m, 768

def barberry():
    """Barberry at Birjand: thorn hedges red with fruit in autumn, beaten onto cloths and dried under open sheds"""
    m = Model('barberry')
    for x in (-.52, .1): field(m, x, .1, .52, 1.2, 'soil', 'berry', 3, .058, int(x * 10) + 7, 0, 1.0, 1.35)
    for i in range(4): m.both([(-.75 + i * .36, -.76, .014), (-.5 + i * .36, -.78, .014), (-.49 + i * .36, -.58, .016), (-.74 + i * .36, -.57, .016)], 'wool'); m.bush(-.62 + i * .36, -.67, .012, .07, 'berry', i, sq=.35)
    m.box(.72, .1, 0, .34, .95, .01, 'mudpale', k=.3)
    for i in range(5):
        for q in (-1, 1): m.tube([(.72 + q * .14, -.3 + i * .2, 0), (.72 + q * .14, -.3 + i * .2, .28)], .009, 'wood', 5)
    m.box(.72, .1, .28, .38, .94, .025, 'mudpale', k=.3)
    for z in (.09, .18): m.box(.72, .1, z, .26, .82, .008, 'wood', k=.15); [m.bush(.72 + (rnd(i, z) - .5) * .16, -.25 + i * .09, z + .006, .04, 'berry', i, sq=.35, seg=7) for i in range(8)]
    for i in range(7): person(m, [-.22, -.2, .4, .42, -.6, .1, .5][i], [.5, -.1, .3, -.4, -.5, -.53, -.62][i], .0, i, .1, i)
    return m, 768

def rice():
    """Rice terraces in Gilan: flooded steps between the forest and the Caspian, wooden houses on legs with thatched roofs"""
    m = Model('rice'); N = 5
    for i in range(N):
        y0 = -.8 + i * .3; z = i * .055; P = [(-.98 + j * .098, y0 + .05 * sin(j * .7 + i * 1.3) + .03 * sin(j * 1.7 + i)) for j in range(21)]; Q = [(x, .85) for x, _ in P[::-1]]; m.prism(P + Q, z, .055, 'grass', 'grass', k=.4); W = [(x * .97, y + .028) for x, y in P]; U = [(x * .97, y + .27) for x, y in P[::-1]]; m.water(W + U, z + .0555 + .002, 'lake' if i % 2 == 0 else 'water')
        for r in range(6):
            for j in range(26):
                x = -.92 + j * .073; f = (x + .98) / .098; k = int(f); y = P[min(k, 20)][1] + .055 + r * .036; rr = .017 + .006 * rnd(j, r + i); m.lathe(x, y, z + .055, [(rr * .4, 0), (rr, rr * 1.5), (0, rr * 1.7)], 4, 'rice', k=.1)
    for x, y, i in ((-.62, .58, 4), (.58, .6, 4)):
        with m.at(x, y - .02, i * .055 + .055 - .05):
            for a in (-1, 1):
                for b in (-1, 1): m.box(a * .12, b * .09, 0, .025, .025, .1, 'wood', k=.1)
            m.box(0, 0, .1, .32, .26, .014, 'wood', k=.1); m.box(0, .01, .11, .24, .18, .13, 'white', k=.2); m.box(0, -.082, .115, .04, .008, .085, 'wood', k=.1)
            for q in (-1, 1): m.tube([(q * .14, -.115, .11), (q * .14, -.115, .25)], .006, 'wood', 4); m.box(q * .075, -.082, .15, .03, .008, .04, '#1f6f78')
            for q in (0, pi):
                with m.at(0, 0, .23, q): m.both([(-.2, -.17, 0), (.2, -.17, 0), (.1, 0, .16), (-.1, 0, .16)], 'goldthatch', .2)
                with m.at(0, 0, .23, q + pi / 2): m.both([(-.17, -.2, 0), (.17, -.2, 0), (0, -.1, .16)], 'goldthatch', .2)
    for i in range(9): person(m, -.7 + (i % 5) * .32, -.55 + (i // 5) * .32, .058 * (1 + i // 5), i, .1, i)
    for i in range(14): m.tree(-.95 + i * .146, .8 + .08 * rnd(i), .2, .3 + .09 * rnd(i, 1), 'leafdark' if i % 3 else 'leaf', i)
    return m, 1024

def salt():
    """Dasht-e Kavir: the great salt desert, dried into plates with raised edges, and a caravan crossing before the heat"""
    m = Model('salt'); R = .115; k = 0
    def edge(x, y): return math.hypot(x / 1.22, y / .92) + .1 * noise3(x * 2, y * 2, 3)
    m.water([(cos(a) * 1.24 * (1 + .06 * sin(3 * a)), sin(a) * .95 * (1 + .06 * sin(4 * a))) for a in [i * pi / 24 for i in range(48)]], .004, 'salt')
    for j in range(-8, 9):
        for i in range(-10, 11):
            x = (i + (j % 2) / 2) * R * 1.76; y = j * R * 1.53
            if edge(x, y) > .96: continue
            V = []
            for q in range(6):
                a = pi / 6 + q * pi / 3; vx, vy = x + cos(a) * R, y + sin(a) * R; s = (round(vx * 40), round(vy * 40)); V.append((vx + (rnd(s[0], s[1]) - .5) * .06, vy + (rnd(s[1], s[0] + 5) - .5) * .06))
            for q in range(6):
                a, b = V[q], V[(q + 1) % 6]; f = lambda p, t: (x + (p[0] - x) * t, y + (p[1] - y) * t); h = .017 + .012 * rnd(k, q); a1, b1, a2, b2 = f(a, .93), f(b, .93), f(a, .76), f(b, .76); k += 1
                m.face([(*a, .006), (*b, .006), (*b1, h), (*a1, h)], 'salt', k=.3); m.face([(*a1, h), (*b1, h), (*b2, .009), (*a2, .009)], 'salt', k=.3); m.face([(*a2, .009), (*b2, .009), (x, y, .008)], '#e3dccb', k=.3)
    for i in range(8): x = -.86 + i * .235; person(m, x + .13, .16 * sin(i * .55) - .19, .012, i, .13, i) if i in (0, 4, 7) else None
    return m, 1024

def rugs():
    """Carpets of Qom, washed in the river and spread on the bank to dry in the sun"""
    m = Model('rugs'); river(m, 1.12, .15, 5, 'water', .5, .01); k = 0
    for i in range(5):
        for j in range(3):
            x, y = -.84 + i * .42 + .03 * rnd(k), -.68 + j * .34; k += 1; t = (rnd(k, 1) - .5) * .16; w, h = .165, .125
            with m.at(x, y, .006 + .001 * (k % 3), t):
                n = 6
                for a in range(n):
                    u0, u1 = a / n, (a + 1) / n; z = lambda u: .008 + .006 * sin(u * 9 + k); m.face([(-w + 2 * w * u0, -h, z(u0)), (-w + 2 * w * u1, -h, z(u1)), (-w + 2 * w * u1, h, z(u1)), (-w + 2 * w * u0, h, z(u0))], f'rug{(i + j * 2) % 4 + 1}', uv=[(u0, 0), (u1, 0), (u1, 1), (u0, 1)])
                for q in (-1, 1): m.box(q * (w + .008), 0, .004, .018, h * 1.94, .004, 'wool', k=.1)
    for i in range(3):
        x = -.6 + i * .6
        for q in (-1, 1): m.tube([(x + q * .2, .86, 0), (x + q * .2, .86, .34)], .01, 'wood', 6)
        m.tube([(x - .22, .86, .33), (x + .22, .86, .33)], .009, 'wood', 6); 
        for q, r in ((-.1, 1), (.1, 3)): m.both([(x + q - .085, .85, .06), (x + q + .085, .85, .06), (x + q + .085, .858, .345), (x + q - .085, .858, .345)], f'rug{(r + i) % 4 + 1}', .3)
    for i in range(8): person(m, -.8 + i * .23, .3 + .06 * rnd(i) if i % 2 else -.86, .005, i, .1, i)
    for i in range(6): m.lathe(-.95 + i * .37, .75 + .05 * rnd(i), 0, [(.06, 0), (.045, .03), (0, .045)], 7, 'crag', k=.2)
    return m, 1024

def camp():
    """A summer camp of the Bakhtiari: black goat-hair tents pitched on many poles, a flock, dogs and a loom"""
    m = Model('camp'); m.water([(cos(a) * 1.08 * (1 + .07 * sin(3 * a)), sin(a) * .86 * (1 + .07 * sin(5 * a))) for a in [i * pi / 20 for i in range(40)]], .004, 'grass')
    for t, (x, y, r, s) in enumerate(((-.52, .3, .2, 1), (.18, .42, -.12, 1.1), (.68, .05, -.5, .9), (-.72, -.28, .5, .85))):
        with m.at(x, y, .005, r, s):
            L, D, H = .3, .2, .2; nx, ny = 12, 8
            def f(u, v):
                X, Y = (u - .5) * 2, (v - .5) * 2; ridge = max(math.exp(-((X - c) / .3) ** 2) for c in (-.62, 0, .62)); h = H * (1 - abs(Y) ** 1.3) * (.72 + .28 * ridge) + .075; h -= .05 * max(0, abs(X) - .8) * 5 * (1 if abs(Y) < .9 else .5); return (X * L, Y * D, h)
            m.mesh(f, nx, ny, 'goathair', k=.3); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .004))(f(1 - u, v)), nx, ny, 'goathair', k=.3)
            for c in (-.62, 0, .62): m.tube([(c * L, 0, 0), (c * L, 0, H + .1)], .006, 'wood', 5)
            for X in (-1, -.33, .33, 1):
                for q in (-1, 1): m.tube([(X * L * .98, q * D * .98, 0), (X * L * .98, q * D * .98, .085)], .004, 'wood', 4); m.tube([(X * L, q * D, .075), (X * L * 1.12, q * D * 1.55, 0)], .002, 'wool', 3)
            m.box(0, D * .9, 0, L * 1.9, .01, .075, 'wool', k=.2); [m.box(q * L * .97, .02, 0, .01, D * 1.7, .075, f'rug{(t + 1) % 4 + 1}', k=.12) for q in (-1, 1)]; m.box(0, -.02, .002, .26, .2, .005, f'rug{t % 4 + 1}', k=.26); [m.box(-.2 + j * .06, .13, 0, .05, .05, .05, f'rug{(t + j) % 4 + 1}', k=.06) for j in range(6)]
    for i in range(26): a, r = rnd(i) * 6.28, rnd(i, 1) ** .5 * .3; sheep(m, .12 + cos(a) * r * 1.5, -.42 + sin(a) * r * .8, .005, rnd(i, 2) * 6.28, i % 6 == 0, 1.35)
    for i in range(6): person(m, [-.3, .35, .5, -.45, .55, -.1][i], [-.02, .1, -.4, -.45, -.18, .1][i], .005, i, .1, i)
    m.tube([(.36, -.02, 0), (.36, -.02, .11)], .004, 'wood', 4); m.box(-.12, .0, .004, .24, .07, .006, 'rug3', k=.1)
    for i in range(5): m.lathe(-.02 + cos(i * 1.26) * .03, .18 * 0 - .08 + sin(i * 1.26) * .03, .004, [(.012, 0), (0, .014)], 5, 'greystone')
    return m, 1024

def lenj():
    """A lenj, the teak trading boat of the Gulf, sailed by the stars: high stern, raked mast and one great sail"""
    m = Model('lenj'); L, B, H = .8, .2, .2
    def hull(u, v, s, o=0):  # u from stern to stem, v from keel to rail
        x = -L * .5 + L * u; b = B * (1 - max(0, (u - .45) / .55) ** 2.4) * (.62 + .38 * min(1, u / .3)) * (.12 + .88 * v ** .55) - o; k = .0 + .1 * max(0, u - .75) ** 1.0 * 1.2; sheer = H * (.72 + .9 * abs(u - .45) ** 1.9 * (1.5 if u > .45 else 2.1)); return (x + (.16 * v ** 1.2 * max(0, (u - .7) / .3) - .03 * v * max(0, (.2 - u) / .2)), s * max(.004, b), .02 + k + (sheer - k) * v)
    n, w = 22, 7
    for s in (-1, 1):
        for i in range(n):
            for j in range(w): c = [hull(i / n, j / w, s), hull((i + 1) / n, j / w, s), hull((i + 1) / n, (j + 1) / w, s), hull(i / n, (j + 1) / w, s)]; m.face(c if s < 0 else c[::-1], 'wood' if j < 5 else ('#1f6f78' if j == 5 else '#efe6d2'), k=.22)
        for i in range(n):
            a, b = hull(i / n, 1, s), hull((i + 1) / n, 1, s); c, d = hull(i / n, 1, s, .016), hull((i + 1) / n, 1, s, .016); m.both([a, b, d, c], 'wood', .1); e, f = (c[0], c[1], c[2] - .035), (d[0], d[1], d[2] - .035); m.both([c, d, f, e], 'wood', .15)
    for i in range(n): a, b, c, d = hull(i / n, 1, -1, .016), hull((i + 1) / n, 1, -1, .016), hull((i + 1) / n, 1, 1, .016), hull(i / n, 1, 1, .016); m.face([(p[0], p[1], p[2] - .034) for p in (a, b, c, d)], 'wood', k=.15)
    for j in range(w): a, b, c, d = hull(0, j / w, 1), hull(0, j / w, -1), hull(0, (j + 1) / w, -1), hull(0, (j + 1) / w, 1); m.face([a, b, c, d], 'wood', k=.15)
    m.tube([(L * .5 + .1, 0, .2), (L * .5 + .2, 0, .36)], .012, 'wood', 6, r1=.007); z = hull(.12, 1, 1)[2]
    m.box(-.3, 0, z - .06, .16, .24, .1, 'wood', k=.15); m.box(-.3, 0, z + .04, .19, .27, .012, '#efe6d2', k=.2); [m.box(-.3 + q * .05, -.122, z - .01, .03, .006, .03, DARK) for q in (-1, 0, 1)]
    m.tube([(.06, 0, .1), (.13, 0, .92)], .013, 'wood', 7, r1=.008); A, C = Vector((.42, .0, .3)), Vector((-.3, .0, 1.08)); m.tube([A, (A + C) / 2 + Vector((0, 0, .015)), C], .009, 'wood', 6, r1=.005)
    def sail(u, v): a = A.lerp(C, u); f = Vector((-.34, .0, .27)); b = a.lerp(Vector((-.36, 0, .28)), 0) ; e = A.lerp(f, u); p = a.lerp(e, v); bl = sin(pi * v) * sin(pi * min(1, u * 1.05)) * .1; return (p.x, p.y - .012 - bl, p.z - .004)
    m.mesh(sail, 12, 10, 'wool', k=.3); m.mesh(lambda u, v: sail(1 - u, v), 12, 10, 'wool', k=.3)
    for p in ((-.36, 0, .27), (.3, .1, .16), (.3, -.1, .16)): m.tube([(.125, 0, .88), p], .0022, 'wool', 3)
    for i in range(7): m.box(-.1 + (i % 4) * .055, -.05 + (i // 4) * .07, .115, .05, .05, .045, ['wood', 'rug1', '#8a5a34', 'wool'][i % 4], k=.08)
    for i in range(5): person(m, [-.33, -.17, .16, .22, .02][i], [0, .06, -.04, .05, .09][i], [z + .052, .125, .125, .13, .125][i], i, .08, i)
    return m, 1024

def dates():
    """A date grove of the hot south: palms over a mud water channel, ladders and baskets at harvest"""
    m = Model('dates'); m.box(0, 0, 0, 1.7, .1, .02, 'mud', k=.3); m.box(0, 0, .02, 1.7, .05, .002, 'water', k=.4)
    for i in range(15): x = -.78 + (i % 5) * .38 + .1 * (rnd(i) - .5); y = [-.42, .3, .62][i // 5] + .1 * (rnd(i, 1) - .5); m.palm(x, y, 0, .6 + .22 * rnd(i, 2), i, 10)
    for i in range(6): x, y = -.7 + i * .28, -.68; m.lathe(x, y, 0, [(.035, 0), (.045, .035), (.04, .035), (0, .03)], 9, 'wood', k=.1); m.bush(x, y, .024, .03, '#8a4418', i, seg=6)
    for i in range(6): person(m, -.55 + i * .22, -.56 + .05 * rnd(i), 0, i, .1, i)
    m.box(.62, -.16, 0, .24, .18, .13, 'mud', 'mudpale', k=.25, bev=.006); m.box(.62, -.252, 0, .045, .008, .085, 'wood', k=.1); return m, 1024

def mudfort():
    """A desert fort of Khorasan, like Furg: long mud walls stepping along a ridge, round towers and a town at its foot"""
    m = Model('mudfort'); m.hill(0, .2, .95, .36, 'tan', 14, 40, 9, 1.0, .16, .5); T = [(-1, -1, .34), (-.33, -1.02, .3), (.36, -1.02, .3), (1, -1, .36), (1, .3, .32), (1, 1, .34), (0, 1, .32), (-1, 1, .38), (-1, .2, .3)]
    fortress(m, 0, .2, .33, .84, .44, .2, 'mud', .075, T, roof='mudpale'); m.box(-.2, .24, .52, .3, .24, .15, 'mudpale', 'mud', k=.3, taper=.96); crenels(m, -.34, -.06, .125, .665, 6, .034, .03, .024, 'mudpale'); m.lathe(.2, .22, .53, [(.1, 0), (.096, .03), (.06, .08), (0, .1)], 16, 'mudpale', k=.2)
    with m.at(.02, -.025, .33): door(m, .08, .13, 'mudpale')
    for i in range(12):
        x = -.86 + (i % 6) * .34 + .06 * rnd(i); y = -.62 - (i // 6) * .19; w = .16 + .04 * rnd(i, 1); h = .1 + .04 * rnd(i, 2); m.box(x, y, 0, w, .15, h, 'mud' if i % 2 else 'mudpale', k=.25, bev=.006); m.lathe(x, y, h - .002, [(w * .4, 0), (w * .34, .03), (w * .14, .06), (0, .066)], 11, 'mudpale', k=.2); m.box(x, y - .076, 0, .034, .006, .066, 'wood', k=.1)
    return m, 1024

def crags():
    """rocks and juniper in Golestan's forest, for the Persian leopard to stand on"""
    m = Model('crags'); m.hill(0, 0, .56, .3, 'crag', 17, 30, 9, .8, .2, .42)
    for i in range(9): a = i * .7 + .3; r = .5 + .14 * rnd(i); m.hill(cos(a) * r, sin(a) * r * .9, .1 + .08 * rnd(i, 1), .09 + .1 * rnd(i, 2), 'crag', i + 3, 12, 5, .8, .25, .2)
    for i in range(9): a = i * .7 + .62; r = .56 + .1 * rnd(i, 4); m.tree(cos(a) * r, sin(a) * r, 0, .3 + .16 * rnd(i, 5), 'leafdark' if i % 2 else 'leaf', i) if sin(a) > -.35 else m.bush(cos(a) * r, sin(a) * r, 0, .05, 'leaf', i)
    return m, 768

# ---------- pieces that stand all over the board ----------
def house1():
    """a courtyard house: domed rooms, a windcatcher, blue shutters and a tree over the wall"""
    m = Model('house1')
    for x, y, w, d, h in ((-.18, .16, .4, .34, .27), (.2, .2, .34, .28, .22)): m.box(x, y, 0, w, d, h, 'mudpale', k=.3, bev=.012); m.box(x, y, h, w * 1.02, d * 1.02, .018, 'mud', k=.2)
    m.lathe(-.18, .16, .285, [(.15, 0), (.146, .03), (.11, .085), (.05, .125), (.018, .13), (.016, .145), (0, .15)], 18, 'mudpale', k=.25); windcatcher(m, .27, .24, .22, .13, .36)
    wall(m, [(-.38, -.02), (-.38, -.36), (-.1, -.36)], .14, .03, 'mudpale'); wall(m, [(.08, -.36), (.37, -.36), (.37, .06)], .14, .03, 'mudpale')
    with m.at(-.01, -.375, 0): m.slab(rect(-.1, 0, .1, .22), [arch(.095, .1, .16, 6)], .05, 'mudpale', k=.2, back='wood'); m.box(0, -.002, .195, .2, .012, .022, 'glaze', k=.08)
    with m.at(-.18, -.012, 0): door(m, .07, .13, 'white', '#1f62a8')
    for x in (-.31, -.05): m.box(x, -.01, .1, .05, .012, .075, 'white'); m.box(x, -.017, .108, .034, .008, .058, '#1f62a8')
    m.box(.17, .055, .08, .045, .012, .07, 'white'); m.box(.17, .048, .087, .03, .008, .055, '#2f7f74'); m.tree(.22, -.17, 0, .33, 'leaf', 3); m.bush(-.27, -.24, 0, .05, 'leaf', 2); m.box(-.02, -.17, 0, .14, .1, .012, 'rug1', k=.12); return m, 512

def house2():
    """a two-storey town house: a tall painted porch on slim posts, coloured glass and a flat roof for sleeping under the stars"""
    m = Model('house2'); m.box(0, .1, 0, .66, .4, .2, 'brickpale', k=.25, bev=.008); m.box(-.12, .12, .2, .42, .36, .19, 'white', 'mudpale', k=.25, bev=.006); m.box(-.12, .12, .39, .46, .4, .018, 'wood', k=.1); m.box(-.12, .12, .405, .4, .34, .02, 'mudpale', k=.2)
    m.box(-.12, -.135, .2, .44, .16, .012, 'wood', k=.1); m.box(-.12, -.14, .37, .46, .17, .02, 'wood', k=.1)
    for i in range(4): x = -.31 + i * .127; m.tube([(x, -.205, .0), (x, -.205, .37)], .0085, 'wood', 6); m.box(x, -.205, .345, .03, .02, .025, 'wood', k=.05)
    for i in range(3): m.box(-.24 + i * .127, -.064, .215, .07, .008, .13, 'wood', k=.1); [m.box(-.257 + i * .127 + q * .034, -.069, .235 + r * .034, .024, .006, .024, ['#c8323c', '#1f62a8', '#e3b23c', '#2f9f8a'][(q + r + i) % 4]) for q in (0, 1) for r in range(3)]
    with m.at(-.12, -.106, 0): door(m, .08, .14, 'brickpale')
    for x in (.12, .24): m.box(x, -.103, .09, .045, .01, .06, 'white'); m.box(x, -.109, .096, .032, .008, .048, '#1f6f78')
    crenels(m, .13, .32, -.09, .2, 4, .02, .03, .03, 'brickpale'); m.box(.23, .12, .2, .14, .1, .01, 'rug2', k=.12); wall(m, [(-.32, -.1), (-.32, -.42), (.33, -.42), (.33, -.1)], .1, .028, 'brickpale'); m.tree(.2, -.27, 0, .3, 'leaf', 7); m.cypress(-.24, -.31, 0, .36, 2); m.lathe(-.03, -.3, 0, [(.05, 0), (.05, .02), (.04, .02), (.04, .012)], 8, 'marble', k=.1); m.lathe(-.03, -.3, .013, [(.04, 0), (0, .0005)], 8, 'water'); return m, 512

def castle1():
    """a governor's citadel: brick walls and round towers with bands of tile, a turquoise dome over the hall inside"""
    m = Model('castle1'); fortress(m, 0, 0, 0, .84, .78, .24, 'brick', .088, [(-1, -1, .38), (1, -1, .38), (1, 1, .4), (-1, 1, .4), (0, 1.02, .34), (1.02, 0, .34), (-1.02, 0, .34)], roof='mudpale')
    for x in (-.42, .42):
        for y in (-.39, .39): m.ring(x, y, .27, .089, .004, .03, 18, 'cobalt', .12)
    m.box(0, .06, .23, .44, .42, .17, 'brickpale', 'mudpale', k=.25); m.lathe(0, .06, .4, [(.17, 0), (.165, .06)], 28, 'cobalt', around=5); m.dome(0, .06, .458, .158, .22, 'turq', 28, 10, .1, .08, around=4); pishtaq(m, 0, -.42, 0, .27, .4, .1)
    with m.at(0, -.16, .23): m.slab(rect(-.1, 0, .1, .2), [arch(.11, .1, .16, 6)], .02, 'star', k=.15, back=DARK)
    for q in (-1, 1): minaret(m, q * .19, -.13, .24, .4, .022)
    return m, 1024

def castle2():
    """an old mud citadel on a rise, three walls deep, with a keep that watches the road"""
    m = Model('castle2'); m.hill(0, .04, .62, .16, 'mudred', 3, 28, 5, 1, .1, .7); fortress(m, 0, .04, .12, .76, .66, .2, 'mud', .08, [(-1, -1, .34), (1, -1, .34), (1, 1, .36), (-1, 1, .38), (0, 1, .3)], roof='mudpale')
    fortress(m, -.03, .1, .31, .42, .36, .18, 'mudpale', .052, [(-1, -1, .27), (1, -1, .27), (1, 1, .29), (-1, 1, .29)], roof='mud'); m.box(-.03, .12, .48, .18, .16, .2, 'mud', k=.3, taper=.93); crenels(m, -.11, .05, .05, .675, 5, .024, .022, .02, 'mud')
    for q in (-1, 0, 1): m.box(-.03 + q * .045, .042, .58, .018, .012, .045, DARK)
    with m.at(0, -.3, .12): m.slab(rect(-.1, 0, .1, .25), [arch(.1, .1, .17, 6)], .04, 'mudpale', k=.25, back='wood')
    for i in range(6): m.box(.03 * sin(i), -.36 - i * .045, 0, .12, .045, .115 - i * .018, 'stone', k=.2)
    return m, 768

def town():
    """a quarter of a Persian town: a tiled dome and porch, the covered market, and houses round their courts"""
    m = Model('town'); m.box(0, 0, 0, 1.0, .9, .012, 'mud', k=.5, bev=.004); k = 0
    for i in range(6):
        for j in range(5):
            x, y = -.41 + i * .165, -.36 + j * .18; k += 1
            if (i in (2, 3) and j in (2, 3)) or j == 1 and i < 5: continue
            w, d, h = .135 + .02 * rnd(k), .14 + .02 * rnd(k, 1), .09 + .08 * rnd(k, 2); mm = ['mudpale', 'brickpale', 'mud', 'white'][k % 4]; m.box(x, y, .01, w, d, h, mm, 'mudpale', k=.25, bev=.005)
            if k % 3 == 0: m.lathe(x, y, h + .008, [(.055, 0), (.05, .02), (.03, .045), (0, .055)], 12, 'mudpale', k=.2)
            elif k % 3 == 1: windcatcher(m, x + .02, y + .02, h, .055, .2)
            else: m.box(x, y, h + .01, w * .9, d * .9, .014, 'mud', '#cdb083', k=.2); m.box(x, y, h + .024, .06, .045, .004, f'rug{k % 4 + 1}', k=.06)
            m.box(x - .02, y - d / 2 - .002, .01, .026, .006, .055, 'wood', k=.1); m.box(x + .035, y - d / 2 - .002, .045, .02, .006, .025, '#1f62a8')
    m.box(-.06, -.18, .01, .82, .12, .1, 'brick', 'mudpale', k=.2); [m.lathe(-.42 + i * .09, -.18, .108, [(.042, 0), (.036, .018), (.014, .036), (0, .038)], 10, 'brickpale', k=.15) for i in range(9)]; arcade(m, -.46, .34, -.26, .01, .1, 9, .02, 'brick', 'glaze', 1)
    m.box(0, .1, .01, .3, .26, .17, 'brickpale', 'mudpale', k=.2); m.lathe(0, .12, .18, [(.105, 0), (.102, .045)], 24, 'cobalt', around=4); m.dome(0, .12, .223, .1, .15, 'turq', 24, 9, .1, .08, around=3); pishtaq(m, 0, -.045, .01, .19, .27, .06)
    for q in (-1, 1): minaret(m, q * .08, -.02, .27, .26, .015)
    m.cypress(.4, .02, .01, .26, 1); m.tree(-.2, .02, .01, .17, 'leaf', 4); m.tree(.24, .02, .01, .15, 'leaf', 5); return m, 1024

def village():
    """a village of domed mud rooms behind one wall, a threshing floor, and poplars along the channel"""
    m = Model('village'); k = 0
    for i in range(9):
        a = i * 2.4; r = .1 + .12 * i ** .55; x, y = cos(a) * r, .05 + sin(a) * r * .8; w = .15 + .05 * rnd(i); h = .11 + .05 * rnd(i, 1); m.box(x, y, 0, w, w * .95, h, 'mudpale' if i % 2 else 'mud', k=.25, bev=.008); m.lathe(x, y, h - .003, [(w * .44, 0), (w * .4, .03), (w * .24, .075), (w * .08, .096), (0, .1)], 14, 'mudpale' if i % 3 else 'mud', k=.2); m.box(x, y - w * .48, 0, .034, .006, .07, 'wood', k=.1); m.box(x + .045, y - w * .48, .06, .02, .006, .022, DARK)
    windcatcher(m, .08, .3, .0, .09, .4); wall(m, [(-.42, .36), (-.44, -.26), (-.12, -.38)], .09, .03); wall(m, [(.08, -.38), (.42, -.24), (.42, .3)], .09, .03)
    m.lathe(.2, -.24, 0, [(.1, 0), (.1, .008), (0, .01)], 16, 'yellow', k=.2); m.lathe(.2, -.24, .008, [(.05, 0), (.03, .045), (0, .06)], 10, 'goldthatch', k=.1)
    for i in range(5): sheep(m, -.28 + .05 * i, -.28 + .04 * rnd(i), 0, i, i == 2, 1.0)
    for i in range(6): m.lathe(-.42 + i * .15, .43, 0, [(.008, 0), (.008, .05), (.034, .09), (.036, .2), (.018, .32), (0, .36)], 8, 'leaf', k=.2)
    return m, 768

def farm():
    """walled wheat and orchard plots fed by a qanat, the line of wells running back to the hills"""
    m = Model('farm'); field(m, -.24, .16, .42, .42, 'yellow', 'goldthatch', 7, .03, 1, 0, 1.0, 1.9); field(m, .23, -.18, .4, .32, 'grass', 'rice', 5, .03, 4, 0, .9, 2.1)
    for i in range(6): m.tree(.12 + (i % 3) * .13, .14 + (i // 3) * .15, 0, .17 + .03 * rnd(i), 'leaf', i)
    wall(m, [(-.48, .4), (-.48, -.38), (.0, -.38)], .06, .022); wall(m, [(.0, -.38), (.47, -.38), (.47, .4), (-.48, .4)], .06, .022); m.box(0, .0, 0, .035, .74, .008, 'mud', k=.2); m.box(0, .0, .008, .018, .74, .002, 'water', k=.3)
    m.box(-.26, -.2, 0, .2, .16, .12, 'mudpale', k=.25, bev=.006); m.lathe(-.26, -.2, .118, [(.075, 0), (.068, .025), (.03, .06), (0, .065)], 13, 'mudpale', k=.2); m.box(-.26, -.283, 0, .04, .006, .08, 'wood', k=.1); m.box(-.41, -.2, 0, .08, .13, .07, 'mud', k=.2)
    for i in range(3): person(m, [-.1, .1, .3][i], [-.1, -.3, .02][i], 0, i, .07, i)
    return m, 768

def mine():
    """an old turquoise mine, as at Neyshabur: timbered mouths in the rock, spoil heaps and sorted blue stone"""
    m = Model('mine'); m.hill(0, .2, .5, .42, 'redcrag', 7, 30, 9, .9, .2, .16)
    for x, y, s in ((-.16, -.27, 1), (.24, -.17, .85)):
        with m.at(x, y, 0, 0, s): m.box(0, .13, 0, .2, .2, .19, 'rubble', k=.2); m.slab(rect(-.1, 0, .1, .19), [rect(-.055, 0, .055, .13)], .03, 'rubble', k=.2, back='#120c08'); [m.box(q * .062, -.008, 0, .02, .025, .14, 'wood', k=.1) for q in (-1, 1)]; m.box(0, -.008, .135, .17, .028, .024, 'wood', k=.1)
    for x, y, r, c in ((-.38, -.28, .1, 'tan'), (.4, -.3, .09, 'plainturq'), (.24, -.4, .07, 'plainturq'), (-.2, -.42, .07, 'tan')): m.lathe(x, y, 0, [(r, 0), (r * .7, r * .45), (r * .25, r * .8), (0, r * .85)], 10, c, k=.2, plan=lambda a: 1 + .12 * sin(a * 3)); [m.lathe(x + cos(i * 1.1) * r, y + sin(i * 1.1) * r, 0, [(.016, 0), (.013, .014), (0, .02)], 5, c) for i in range(6)]
    m.box(.02, -.34, 0, .12, .07, .045, 'wood', k=.1); m.bush(.02, -.34, .035, .035, 'plainturq', 3, sq=.5); [m.lathe(.02 + a * .045, -.38, .0, [(.018, 0), (.018, .008), (0, .008)], 8, 'wood') for a in (-1, 1)]; [m.tube([(-.16 + q * .025, -.2, .004), (-.02 + q * .025, -.46, .004)], .004, '#5a4a3a', 4) for q in (-1, 1)]
    for i in range(4): person(m, [-.05, .12, .32, -.28][i], [-.42, -.3, -.42, -.34][i], 0, i, .075, i)
    return m, 768

def pigeons():
    """a pigeon tower of the Isfahan plain: a brick drum full of nests, kept for the manure that fed the melon fields"""
    m = Model('pigeons'); m.lathe(0, 0, 0, [(.24, 0), (.225, .4), (.235, .41), (.235, .44), (.215, .44), (.215, .42)], 28, 'mudpale', k=.3); m.ring(0, 0, .3, .229, .005, .05, 28, 'brickpale', .15); m.ring(0, 0, .345, .231, .005, .016, 28, 'glaze', .1)
    m.lathe(0, 0, .42, [(.215, 0), (0, .01)], 24, 'mud', k=.3); m.lathe(0, 0, .42, [(.12, 0), (.115, .16), (.125, .165), (.125, .185), (.1, .185), (0, .2)], 20, 'mudpale', k=.25)
    for a in range(6): q = a * pi / 3 + .3; m.lathe(cos(q) * .168, sin(q) * .168, .42, [(.03, 0), (.028, .05), (.018, .075), (0, .085)], 9, 'mudpale', k=.15)
    for a in range(12): q = a * pi / 6; m.box(cos(q) * .117, sin(q) * .117, .5, .022, .012, .03, DARK, turn=q + pi / 2); m.box(cos(q) * .117, sin(q) * .117, .545, .016, .012, .016, DARK, turn=q + pi / 2)
    m.lathe(0, 0, .61, [(.05, 0), (.048, .06), (.03, .09), (0, .1)], 12, 'brickpale', k=.15)
    with m.at(0, -.236, 0): door(m, .06, .11, 'brickpale')
    for i in range(12): a, r = rnd(i) * 6.28, .15 + .2 * rnd(i, 1); x, y, z = cos(a) * r, sin(a) * r, .62 + .2 * rnd(i, 2); [m.both([(x, y, z), (x + .014, y + .008 * q, z), (x + .004, y + .026 * q, z + .012)], 'wool') for q in (-1, 1)]
    for i in range(10): a = i * .63 + .2; m.bush(cos(a) * .36, sin(a) * .33, 0, .03 + .012 * rnd(i), 'leaf' if i % 3 else '#c9a23c', i, seg=6) if abs(a - 4.71) > .4 else None
    return m, 512

def stall():
    """a market stall: spices in cones, brass and rugs under a striped cloth"""
    m = Model('stall')
    for a in (-1, 1):
        for b in (-1, 1): m.tube([(a * .3, b * .2, 0), (a * .3, b * .2, .4 + .08 * (b > 0))], .012, 'wood', 6)
    for i in range(8): x0 = -.35 + i * .0875; m.both([(x0, -.28, .37), (x0 + .0875, -.28, .37), (x0 + .0875, .24, .5), (x0, .24, .5)], '#1f7f86' if i % 2 else '#efe6d2', .2); m.both([(x0, -.28, .37), (x0 + .0875, -.28, .37), (x0 + .044, -.285, .32)], '#c9973a' if i % 2 else '#1f7f86', .2)
    m.box(0, -.08, 0, .58, .22, .15, 'wood', k=.15); m.box(0, -.193, .02, .5, .006, .12, 'rug1', k=.25)
    for i in range(10): x, y = -.24 + (i % 5) * .12, -.13 + (i // 5) * .1; m.lathe(x, y, .15, [(.05, 0), (.05, .02), (.042, .022), (.02, .06), (0, .08)], 10, 'wood', k=.1, mats=['wood', 'wood'] + [['#d9812e', '#8c2f2a', '#e3b23c', '#6f7a3a', '#c8501e'][i % 5]] * 2)
    for i in range(3): m.tube([(-.26 + i * .2, .17, .03 + .045 * (i % 2)), (-.1 + i * .2, .17, .03 + .045 * (i % 2))], .03, f'rug{i + 1}', 9, k=.1)
    m.both([(-.28, .205, .1), (-.02, .205, .1), (-.02, .2, .44), (-.28, .2, .44)], 'rug3', .35); m.both([(.03, .205, .1), (.27, .205, .1), (.27, .2, .44), (.03, .2, .44)], 'rug4', .35)
    for i in range(3): m.lathe(.38, -.18 + i * .14, 0, [(.03, 0), (.05, .04), (.045, .08), (.018, .11), (.026, .13), (0, .13)], 10, ['#b98a3a', '#1f7f86', '#b98a3a'][i], k=.1)
    person(m, .02, .08, 0, 1, .28); return m, 512
