"""The land of Hatti: volcano and snow, fairy chimneys, the salt lake, the northern woods, and what people dig, grow, herd and smelt there."""
from parts import *
from capital import court

def person_row(m, L, h=.095, z=0):
    for i, p in enumerate(L): person(m, p[0], p[1], p[2] if len(p) > 2 else z, i, h, i * 1.3)

# ---------- mountains ----------
def erciyes():
    """Erciyes, the white volcano above Kanesh: snow down its gullies, small cones on its skirts, and shepherds at its foot"""
    m = Model('erciyes'); massif(m, 1.10, 1.02, [(0, 0, 1.0, .98), (.07, .05, .97, .9), (-.46, .16, .50, .5), (.50, -.10, .42, .46), (.2, .5, .42, .5)], 'volcano', 5, 1.22, 1.0, (84, 32), .36, sharp=1.02)
    for i, (x, y, r, h) in enumerate(((-.86, -.66, .17, .14), (.80, -.70, .14, .11), (1.12, .22, .15, .13))): m.lathe(x, y, 0, [(r, 0), (r * .7, h * .45), (r * .34, h * .96), (r * .26, h), (r * .12, h * .8), (0, h * .76)], 18, 'tuffcap', k=.3, plan=lambda a, i=i: 1 + .07 * sin(a * 3 + i) + .05 * sin(a * 7))
    for i in range(9): sheep(m, -.34 + .09 * (i % 5) + .03 * rnd(i), -1.10 - .08 * (i // 5) - .04 * rnd(i, 2), 0, i * 1.1, .85, 'wool' if i % 4 else '#3a302a')
    person(m, .20, -1.12, 0, 3, .10); [pine(m, cos(3.5 + i * .33) * 1.38, sin(3.5 + i * .33) * 1.08, 0, .16 + .06 * rnd(i), i) for i in range(9) if i not in (3, 4)]; return m, 1024

def snowrange():
    """the Anti-Taurus in late winter: grey-blue rock with the snow still in every gully, and firs along the foot"""
    m = Model('snowrange'); massif(m, 1.06, .98, [(-.42, .04, .86, .62), (.08, -.02, 1.0, .66), (.52, .06, .80, .54), (-.12, .42, .62, .5)], 'peak', 9, 1.42, .84, (88, 28), .34, sharp=.94)
    for i in range(24): a = 3.25 + i * .128; pine(m, cos(a) * (1.50 + .08 * rnd(i)), sin(a) * (.90 + .1 * rnd(i, 3)), 0, .17 + .10 * rnd(i, 1), i, i % 4 == 0)
    return m, 1024

def cilician():
    """the Cilician Gates: the one easy way through the Taurus, a road so narrow that a wall could close it"""
    m = Model('cilician')
    def side(q, seed, h):
        def f(u, v):
            y = -.95 + 1.9 * u; n = fbm(y * 1.8 + seed, v * 1.7, 1, seed, 5); H = h * (.86 + .26 * noise3(y * 1.7, seed, 1)) * min(1, 6 * min(u, 1 - u) + .02) ** .5; g = .16 + .03 * sin(y * 4.2) * q
            if v < .56: w = v / .56; return (q * (g + .05 * w ** 2.2 + .06 * n * w + .02 * sin(w * 24)) + .035 * sin(y * 4.2) * 0, y, H * w)
            w = (v - .56) / .44; return (q * (g + .05 + .06 * n + w * .72 * (1 - .3 * (2 * u - 1) ** 2)), y * (1 - .05 * w), H * (1 - w ** 1.25) + .10 * n * (1 - w) * w * 3)
        p = lambda u, v: f(u, v) if q > 0 else f(1 - u, v)
        m.mesh(p, 56, 34, 'crag', k=.5); return f
    a = side(-1, 4, .94); b = side(1, 11, .86); R = [(-.13, -1.12), (.13, -1.12), (.15, 0), (.13, 1.02), (-.13, 1.02), (-.15, 0)]; m.prism(R, 0, .014, 'earth', k=.4)
    S = [(.035 + .014 * sin(i), -1.0 + i * .2) for i in range(11)] + [(.070 + .014 * sin(i), -1.0 + i * .2) for i in range(10, -1, -1)]; m.water(S, .019, 'melt')
    tower(m, -.15, -.98, .15, .40, z=0); tower(m, .15, -.98, .15, .36, z=0); wall(m, -.10, -.98, .10, -.98, .20, .07, .5); gate(m, -.01, -1.045, .012, .085, .13, depth=.03)
    for i in range(4): donkey(m, -.03, -1.20 - i * .10 if i else -.80, 0 if i else .016, pi / 2, 1.0, ['kilim', 'wool', 'kilimblue', 'kilim'][i])
    person_row(m, [(.03, -1.16), (-.10, -1.28), (.10, -1.34), (-.02, -.50, .015)], .085)
    for i in range(18): q = -1 if i % 2 else 1; u = (i + .5) / 18; p = (a if q < 0 else b)(u, .66 + .2 * rnd(i)); pine(m, p[0], p[1], p[2] - .03, .15 + .09 * rnd(i, 2), i)
    for i in range(10): q = -1 if i % 2 else 1; pine(m, q * (.50 + .34 * rnd(i, 5)), -.94 - .1 * rnd(i, 6), 0, .2 + .1 * rnd(i, 7), i)
    return m, 1024

def ankara():
    """the rock of Ankara, with a wall along its brow and the lower town at its feet"""
    m = Model('ankara'); m.hill(0, .10, .86, .52, 'cragwarm', 12, 48, 12, .62, .20, .56); T = .50; P = [(-.36, -.24), (.02, -.34), (.38, -.20), (.44, .20), (.10, .44), (-.34, .34)]
    for i, (a, b) in enumerate(zip(P, P[1:] + P[:1])): wall(m, *a, *b, .19, .07, .42, T - .02); tower(m, *a, .13, .28, z=T - .03, turn=math.atan2(a[1] - .05, a[0]) + pi / 2)
    court(m, .04, .12, T, .30, .26, .15); house(m, -.20, .06, T, .13, .12, .10, .3, seed=2, ladder=False); house(m, .26, .02, T, .12, .11, .09, -.3, seed=4, ladder=False)
    for i in range(10): t = i / 9; m.box(.30 + .30 * (1 - t), -.36 - .44 * (1 - t), 0, .11, .09, .06 + .46 * t ** .8, 'cut', k=.2, turn=.6)
    for i, (x, y, t) in enumerate(((-.62, -.56, .3), (-.36, -.72, .1), (-.10, -.66, -.1), (-.80, -.30, .7), (.80, -.34, -.8), (.2, -.82, 0))): house(m, x, y, .0, .19, .16, .13 + .06 * (i % 2), t, ['mudwash', 'mudpale'][i % 2], i, 1 + i % 2)
    person_row(m, [(.02, -.92), (.42, -.88), (-.24, -.88)]); [oak(m, cos(a) * .92, .1 + sin(a) * .9, 0, .22, i) for i, a in enumerate((.1, .6, 1.2, 1.8, 2.5, 3.0))]; return m, 1024


def rockcastle():
    """the black rock of Afyon: a needle of lava two hundred metres high with a fort on the top, and marble cut at its foot"""
    m = Model('rockcastle')
    def f(u, v):
        a = u * 2 * pi; n = fbm(cos(a) * 1.8, sin(a) * 1.8, v * 1.6, 31, 5); g = abs(sin(a * 5 + n * 2)) * .10; q = (.62 - .30 * v ** .6 + .05 * (v > .97)) * (1 + .26 * n - g * (1 - v)); return (cos(a) * q * 1.12, .10 + sin(a) * q * .9, .98 * v + .05 * n * v)
    m.mesh(f, 60, 34, 'tuffcap', k=.5); T = .955; m.prism([f(i / 30, .99)[:2] for i in range(30)], T - .02, .03, 'tuffcap', 'dry', k=.4)
    P = [(-.22, -.06), (.04, -.13), (.25, .0), (.22, .22), (-.04, .29), (-.24, .20)]
    for a, b in zip(P, P[1:] + P[:1]): wall(m, *a, *b, .11, .05, .5, T); tower(m, *a, .085, .16, z=T, win=False)
    house(m, .02, .09, T, .16, .12, .10, 0, seed=1, ladder=False)
    for i in range(4): m.box(-.70 + .05 * i, -.32 + .10 * i, 0, .46 - .08 * i, .34 - .07 * i, .07 + .075 * i, 'marble', k=.3)
    for i in range(7): m.box([.30, .48, .66, .38, .58, -.30, -.16][i], [-.70, -.66, -.60, -.84, -.80, -.80, -.70][i], 0, .13, .09, .08, 'marble', k=.3, turn=.3 * i)
    lion(m, .82, -.44, 0, .95, .4, 'marble'); person_row(m, [(-.44, -.60), (-.62, -.62), (.40, -.94), (.18, -.80), (.70, -.76)]); ox(m, .02, -.92, 0, .2, 1.3)
    for i in range(9): a = .2 + i * .36; oak(m, cos(a) * .82, .10 + sin(a) * .8, 0, .18 + .06 * rnd(i), i)
    return m, 1024

# ---------- Cappadocia, the salt, the steppe ----------
def chimney(m, x, y, h, r, seed=0, cap=True, doors=True):
    pl = lambda a: 1 + .10 * sin(a * 3 + seed) + .06 * sin(a * 7 + seed * 2); m.lathe(x, y, 0, [(r * 1.5, 0), (r * 1.06, h * .14), (r * .86, h * .4), (r * .62, h * .7), (r * .50, h * .86), (0, h * .88)], 20, 'tuff', k=h * .8, plan=pl)
    if cap: m.lathe(x, y, h * .84, [(r * .46, 0), (r * .86, h * .035), (r * .80, h * .09), (r * .34, h * .19), (0, h * .225)], 14, 'tuffcap', k=.3, plan=lambda a: 1 + .12 * sin(a * 2 + seed) + .08 * sin(a * 5))
    if doors:
        for i, (z, a) in enumerate(((.02, -1.5), (.34, -1.9), (.52, -1.1))):
            rr = r * (1.40 if z < .1 else 1.0 - z * .32) * pl(a) - .004; px, py = x + cos(a) * rr, y + sin(a) * rr
            with m.at(px, py, h * z, a + pi / 2, 1, -.10 if z > .1 else -.26): m.slab([(-.028, 0), (.028, 0), (.028, .05), (.018, .066), (-.018, .066), (-.028, .05)] if z < .1 else [(-.018, 0), (.018, 0), (.018, .03), (0, .042), (-.018, .03)], [], .05, DARK, k=.1); m.box(0, -.004, .068 if z < .1 else .044, (.07 if z < .1 else .05), .012, .007, 'cutpale', k=.1)

def chimneys():
    """the fairy chimneys of Cappadocia: soft white tuff worn into towers, each under a hat of hard dark stone, with homes cut inside"""
    m = Model('chimneys'); m.hill(0, .06, 1.02, .05, 'tuff', 3, 40, 4, .7, .1, .86)
    for i, (x, y, h, r) in enumerate(((-.10, .16, 1.12, .19), (.26, .28, .90, .16), (-.46, .30, .84, .16), (.56, .02, .66, .14), (-.62, -.16, .52, .13), (.12, .62, .74, .15), (-.24, .64, .58, .14), (.78, .40, .46, .12))): chimney(m, x, y, h, r, i, True, i < 5)
    for i, (x, y) in enumerate(((-.30, -.36), (.0, -.44), (.36, -.40))): m.lathe(x, y, .04, [(.13, 0), (.10, .10), (.03, .22), (0, .25)], 14, 'tuff', k=.3, plan=lambda a, i=i: 1 + .12 * sin(a * 3 + i))
    field(m, .30, -.70, .42, .20, 'oak', 5, .020, 1, .04, 1.0); person_row(m, [(-.10, -.26), (.06, -.62), (.52, -.52), (-.46, -.50), (-.2, -.74)], .095, .046); donkey(m, -.36, -.68, .046, .4, 1.2, 'kilim')
    for i in range(7): a = .3 + i * .48; poplar(m, cos(a) * .92, .06 + sin(a) * .9, .0, .30 + .1 * rnd(i), i)
    return m, 1024

def dovecotes():
    """a cliff of tuff full of dove holes with painted sills, and cones where people store their apples and lemons"""
    m = Model('dovecotes')
    def f(u, v): x = -.9 + 1.8 * u; n = fbm(x * 1.5, v * 1.2, 2, 13, 4); r = abs(sin(x * 6 + n * 2)); H = .74 * (.62 + .44 * r + .1 * n) * min(1, 6 * min(u, 1 - u) + .15) ** .5; return (x, .16 + .10 * (1 - r) + .22 * v ** 1.2 + .05 * n, H * v)
    m.mesh(f, 90, 26, 'tuff', k=.6, uv=(5, 1.4)); T = [f(i / 90, 1) for i in range(91)]
    for i in range(90): a, b = T[i], T[i + 1]; m.face([a, b, (b[0], .88, 0), (a[0], .88, 0)], 'tuff', k=.5)
    for q in (0, 90): m.both([f(q / 90, j / 6) for j in range(7)] + [(T[q][0], .88, 0)], 'tuff', .5)
    for i in range(6):
        u = (.17 + .131 * i); x, y, z = f(u, .5)
        with m.at(x, y - .004, z - .05, 0, 1, -.22): m.box(0, 0, 0, .13, .02, .13, 'mudpale', k=.1); [m.box(-.045 + .03 * j, -.008, .02 + .036 * r, .015, .012, .02, DARK, k=.05) for j in range(4) for r in range(3)]; m.box(0, -.012, .125, .15, .03, .012, ['trim', '#2f5a72'][i % 2], k=.1); m.box(0, -.012, .006, .15, .03, .010, ['trim', '#2f5a72'][i % 2], k=.1)
    for i in range(5): chimney(m, -.72 + i * .36, -.36 + .12 * (i % 2), .34 + .12 * rnd(i, 4), .11, i + 9, i % 2 == 0)
    for i in range(14): a = i * 1.7; m.tube([(-.6 + i * .09, -.05 + .1 * sin(a), .66 + .14 * sin(a * 2)), (-.585 + i * .09, -.05 + .1 * sin(a), .648 + .14 * sin(a * 2)), (-.57 + i * .09, -.05 + .1 * sin(a), .662 + .14 * sin(a * 2))], .006, '#f6f4ef', 4)
    person_row(m, [(-.30, -.62), (.12, -.60), (.44, -.62)]); [m.bush(-.56 + i * .25, -.66, .0, .045, 'citrus' if i % 2 else 'oak', i) for i in range(5)]; return m, 1024

def saltlake():
    """the great salt lake: a floor of white crust and rose water, salt raked into heaps, and flamingos"""
    m = Model('saltlake'); m.prism(oval(1.16, .82, 44, 0, 0, 0, .12, 3), 0, .016, 'salt', k=.5)
    for i, (x, y, a, b) in enumerate(((.10, .12, .62, .40), (-.66, -.20, .26, .22), (.58, -.42, .30, .15))): m.prism(oval(a, b, 28, .3 * i, x, y, .18, i), .012, .010, 'salt', 'saltpool', k=.5)
    for i in range(11): a = i * .57; r = .68 + .2 * rnd(i); x, y = cos(a) * r * 1.2, sin(a) * r * .8; h = .09 + .06 * rnd(i, 2); m.lathe(x, y, .014, [(h * 1.15, 0), (h * .55, h * .55), (h * .12, h), (0, h * 1.05)], 14, 'snow', k=.2, plan=lambda t, i=i: 1 + .06 * sin(t * 5 + i))
    for i in range(13):  # flamingos
        x, y = .10 + (rnd(i, 7) - .5) * .86, .12 + (rnd(i, 8) - .5) * .52; t = i * 1.9; p = ['#f39a96', '#f6c4bd', '#ee7f86'][i % 3]
        with m.at(x, y, .020, t, 1.25): [m.tube([(q * .005, 0, 0), (q * .005, .002, .05)], .0022, '#d4646a', 4) for q in (-1, 1)]; m.bush(0, .004, .050, .0165, p, i, seg=8, sq=.75); m.tube([(0, .020, .062), (0, .034, .056)], .006, p, 5, r1=.001); m.tube([(0, -.012, .06), (0, -.024, .078), (0, -.017, .098), (0, -.024, .108)] if i % 3 else [(0, -.012, .06), (0, -.028, .055), (0, -.030, .030), (0, -.024, .014)], .0035, p, 5); m.box(0, -.029, .102 if i % 3 else .008, .005, .012, .006, '#2a1c1c', k=.05)
    person_row(m, [(-.80, .10), (-.42, -.44), (.0, -.56), (.90, .02), (.36, -.60)], .10, .016); ox(m, -.12, -.66, .016, .1, 1.35); m.box(-.32, -.67, .05, .20, .11, .02, 'timber', k=.15); m.lathe(-.32, -.67, .07, [(.075, 0), (.03, .05), (0, .062)], 10, 'snow', k=.1)
    for q in (-1, 1):
        with m.at(-.32, -.67 + q * .064, .05, 0, 1, pi / 2): m.lathe(0, 0, -.006, [(.045, 0), (.045, .012), (0, .012)], 12, 'pale', k=.1)
    return m, 1024

def tumulus():
    """the Midas mound at Gordion, fifty-three metres of earth over a chamber of pine, with one side opened to show the king's table"""
    m = Model('tumulus')
    def f(u, v): a = -pi / 2 + .62 + u * (2 * pi - 1.24); q = 1 - v; n = fbm(cos(a) * q * 2, sin(a) * q * 2, 0, 5, 4); return (cos(a) * q * .98 * (1 + .03 * n), .06 + sin(a) * q * .98 * (1 + .03 * n), .74 * v ** .92 + .02 * n)
    m.mesh(f, 56, 20, 'dry', k=.6)
    for u, s in ((0, 1), (1, -1)): P = [f(u, j / 10) for j in range(11)]; c = P + [(0, .06, 0)]; m.face(c if s > 0 else c[::-1], 'earth', k=.6)
    m.box(0, -.10, 0, .54, .36, .26, 'timber', k=.25); m.face([(-.31, -.31, .255), (.31, -.31, .255), (0, -.31, .37)], 'timber', k=.2)
    for q in (-1, 1): m.face([(q * .33, -.33, .25), (0, -.33, .385), (0, .06, .385), (q * .33, .06, .25)][::-q], 'timber', k=.2)
    with m.at(0, -.292, .0): m.slab(rect(-.27, .0, .27, .25), [rect(-.21, .012, .21, .21)], .018, 'pale', k=.2, back=DARK)
    m.box(0, -.36, 0, .56, .14, .012, 'pale', k=.2); m.box(-.11, -.36, .012, .17, .08, .055, 'timber', k=.12); m.box(-.11, -.36, .067, .18, .085, .012, 'kilim', k=.12); m.tube([(-.19, -.36, .09), (-.05, -.36, .09)], .015, '#c9b48a', 7)
    for i in range(3): m.box(.09 + i * .075, -.37, .012, .05, .05, .05, 'pale', k=.08); m.lathe(.09 + i * .075, -.37, .062, [(.012, 0), (.022, .014), (.018, .026), (0, .022)], 10, 'gold', k=.08)
    for i in range(3): m.lathe(-.20 + i * .05, -.45, .0, [(.014, 0), (.026, .02), (.020, .042), (0, .038)], 10, 'bronze', k=.08)
    for i, (x, y, r, h) in enumerate(((-.98, -.50, .22, .15), (.98, -.40, .20, .13), (.86, .72, .24, .16))): m.lathe(x, y, 0, [(r, 0), (r * .6, h * .6), (r * .2, h * .95), (0, h)], 18, 'dry', k=.4)
    person_row(m, [(-.32, -.62), (-.12, -.66), (.12, -.62), (.34, -.60)]); ox(m, .66, -.72, 0, 2.9, 1.3); ox(m, .66, -.64, 0, 2.9, 1.3); m.box(.90, -.69, .05, .20, .13, .015, 'timber', k=.12); [m.box(.90, -.69 + q * .06, .065, .20, .008, .045, 'timber', k=.1) for q in (-1, 1)]
    for q in (-1, 1):
        with m.at(.90, -.69 + q * .074, .05, 0, 1, pi / 2): m.lathe(0, 0, -.006, [(.05, 0), (.05, .012), (0, .012)], 14, 'pale', k=.1)
    return m, 1024

def midasstone():
    """the Midas monument near Eskişehir: a cliff cut like the front of a house, patterned all over like a carpet"""
    m = Model('midasstone')
    def f(u, v):
        x = -.86 + 1.72 * u; n = fbm(x * 1.6, v * 1.5, 2, 17, 4); p = max(0, 1 - (abs(x) / .50) ** 8); top = .98 * (.78 + .2 * p + .16 * noise3(x * 2.2, 3)) * min(1, 5 * min(u, 1 - u) + .06) ** .55; y = .16 + .10 * v + .12 * n * (1 - p) + .22 * x * x; return (x, y * (1 - p) + .15 * p, v * top)
    m.mesh(f, 64, 30, 'tuff', k=.6, uv=(3, 1.4)); T = [f(i / 64, 1) for i in range(65)]
    for i in range(64): a, b = T[i], T[i + 1]; m.face([a, b, (b[0] * .95, .60, b[2] * .7), (a[0] * .95, .60, a[2] * .7)], 'dry', k=.4); m.face([(a[0] * .95, .60, a[2] * .7), (b[0] * .95, .60, b[2] * .7), (b[0] * .95, .86, 0), (a[0] * .95, .86, 0)], 'tuff', k=.5)
    for q in (0, 64): a = T[q]; m.both([f(q / 64, j / 6) for j in range(7)] + [(a[0] * .95, .60, a[2] * .7), (a[0] * .95, .86, 0)], 'tuff', .5)
    m.slab([(-.42, .06), (.42, .06), (.42, .66), (0, .86), (-.42, .66)], [rect(-.085, .06, .085, .30)], .06, '#d9b9a2', k=.2, back=DARK) if False else None
    with m.at(0, .118, 0):
        m.slab([(-.42, .05), (.42, .05), (.42, .64), (0, .84), (-.42, .64)], [rect(-.08, .05, .08, .27)], .035, 'tuff', k=.6, back=DARK); [m.box(q * .395, -.006, .05, .05, .02, .59, '#c9937a', k=.2) for q in (-1, 1)]; m.box(0, -.0065, .60, .84, .02, .045, '#c9937a', k=.2)
        for q in (-1, 1): m.tube([(q * .43, -.004, .645), (0, -.004, .85)], .018, '#c9937a', 5); m.ring(q * .035, 0, .885, .02, .012, .012, 10, 'tuff', .1)
        for j in range(5):
            for i in range(7):
                x = -.318 + i * .106; z = .125 + j * .105
                if abs(x) < .12 and z < .33: continue
                m.box(x, -.004, z - .036, .024, .012, .072, '#b9785e', k=.1); m.box(x, -.0045, z - .012, .072, .012, .024, '#b9785e', k=.1); [m.box(x + a * .036, -.004, z + b * .036 - .008, .016, .012, .016, '#e9d3bf', k=.1) for a in (-1, 1) for b in (-1, 1)]
    for i in range(3): m.box(0, .06 - i * .06, 0, .32 + .06 * i, .07, .05 - i * .016, 'cutpale', k=.2)
    standing(m, 0, .10, .052, .19, 'relief', hat=False); person_row(m, [(-.10, -.22), (.06, -.26), (.28, -.18), (-.40, -.16)]); [pine(m, [-.94, -.76, .92, .74, .5, -.52][i], [-.20, .02, -.16, .04, .70, .72][i], 0, .30 + .12 * rnd(i), i) for i in range(6)]
    for i in range(6): p = f(.12 + .15 * i, 1); pine(m, p[0], p[1] + .18, p[2] * .88, .14, i + 7)
    return m, 1024

def sheepfold():
    """summer grazing on the high plain: black tents, a fold of dry stone, and more sheep than anyone has counted"""
    m = Model('sheepfold'); m.prism(oval(1.0, .76, 30, 0, 0, 0, .1, 2), 0, .008, 'dry', k=.5); n = 22
    for i in range(n): a = .5 + i * (2 * pi - .5) / n; m.box(.36 + cos(a) * .42, .10 + sin(a) * .34, 0, .135, .05, .07 + .012 * rnd(i), 'cyclopsmall', k=.2, turn=math.atan2(cos(a) * .34, -sin(a) * .42))
    for i in range(24): a = i * 2.4; r = .06 + .27 * (i / 24) ** .5; sheep(m, .36 + cos(a) * r, .10 + sin(a) * r * .8, .008, i * 1.7, .80, 'wool' if i % 5 else '#4a3b32')
    for i, (x, y, t) in enumerate(((-.50, .26, .2), (-.44, -.24, -.2))):  # goat-hair tents
        with m.at(x, y, .008, t):
            w, d, h = .40, .30, .19; Z = lambda u, v: h * (.52 + .48 * (1 - abs(2 * u - 1) ** 1.5)) * (1 - .35 * abs(2 * v - 1) ** 2); g = lambda u, v: ((u - .5) * w, (v - .5) * d, Z(u, v)); m.mesh(g, 10, 8, '#3b322e', k=.3); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .006))(g(1 - u, v)), 10, 8, '#54463d', k=.3)
            for q in (-1, 1): m.both([(q * w / 2, -d / 2, 0), (q * w / 2, d / 2, 0), (q * w / 2, d / 2, Z(1, 1)), (q * w / 2, 0, Z(1, .5)), (q * w / 2, -d / 2, Z(1, 0))], '#3b322e', .3); [m.tube([(q * w * .5, s * d * .5, Z(1, 0)), (q * w * .72, s * d * .66, 0)], .003, '#b9a276', 3) for s in (-1, 1)]
            m.both([(-w / 2, d / 2, 0), (w / 2, d / 2, 0), (w / 2, d / 2, Z(1, 1)), (0, d / 2, Z(.5, 1)), (-w / 2, d / 2, Z(0, 1))], '#3b322e', .3); m.box(0, -.02, .0, .28, .20, .012, 'kilim', k=.16); [m.tube([(a * w * .24, -d * .49, 0), (a * w * .24, -d * .49, Z(.5 + a * .24, 0))], .005, 'pale', 5) for a in (-1, 1)]
    m.lathe(-.12, -.44, .008, [(.05, 0), (.05, .02), (0, .014)], 9, 'cut', k=.1); m.lathe(-.12, -.44, .024, [(.022, 0), (.014, .03), (0, .055)], 7, '#f29a35', k=.1); person_row(m, [(-.02, -.42), (-.20, -.52), (-.14, .0), (.86, -.22), (.16, -.40)], .10, .008); beast(m, .72, -.34, .008, 2.6, 1.0, '#d8b98a', '#c9a878', neck=.1); donkey(m, -.80, .0, .008, 1.2, 1.2, 'kilimblue')
    return m, 1024

def goats():
    """white Angora goats, whose long hair is still called mohair"""
    m = Model('goats'); m.hill(0, .1, .74, .16, 'dry', 14, 30, 6, .9, .12, .4)
    for i in range(13): a = i * 2.4; r = .12 + .46 * (i / 13) ** .6; x, y = cos(a) * r, .1 + sin(a) * r * .9; q = math.hypot(x, y - .1) / .74; z = .155 if q < .4 else .16 * max(0, (1 - q) / .6) ** .9; beast(m, x, y, z - .004, i * 1.3, 1.05, '#f2ede2', '#cfc6b6', horns='goat', fleece='wool', neck=.6)
    for i in range(3): boulder(m, [-.3, .34, .1][i], [.44, .40, .56][i], .06, .08, 'crag', i)
    person(m, -.52, -.40, .0, 1, .105); person(m, .5, -.34, .0, 3, .105); [m.bush(cos(i * 1.1) * .78, .1 + sin(i * 1.1) * .74, 0, .05, 'oak', i) for i in range(6)]; return m, 768

# ---------- the northern woods ----------
def pinewood():
    """a stand of firs on the Black Sea slopes"""
    m = Model('pinewood'); [pine(m, x, y, 0, h, i) for i, (x, y, h) in enumerate(((0, .12, .74), (-.26, -.04, .56), (.27, .0, .60), (.06, -.24, .42), (-.12, .34, .50), (.40, .28, .46), (-.42, .24, .40)))]; [m.bush(cos(i * 1.3) * .46, sin(i * 1.3) * .36, 0, .05, 'oak', i, sq=.6) for i in range(5)]; boulder(m, -.30, -.28, 0, .06, 'crag', 2); return m, 768

def loggers():
    """a clearing in the woods of Pala: firs felled for roof beams, and cabins of whole logs"""
    m = Model('loggers')
    for i, (x, y, h) in enumerate(((-.72, .30, .66), (-.46, .50, .78), (-.14, .56, .62), (.24, .56, .74), (.60, .46, .66), (.84, .16, .52), (-.88, -.02, .48))): pine(m, x, y, 0, h, i)
    logcabin(m, -.38, .10, 0, .34, .28, .15, .15); logcabin(m, .38, .14, 0, .26, .24, .13, -.25)
    for i, (x, y) in enumerate(((0, .22), (.10, -.10), (-.08, -.02), (.66, -.12), (-.66, -.20))): m.lathe(x, y, 0, [(.045, 0), (.036, .045), (0, .045)], 9, 'pale', k=.1)
    for r in range(3):
        for i in range(4 - r): m.tube([(-.66, -.46 + i * .074 + r * .037, .034 + r * .062), (-.10, -.48 + i * .074 + r * .037, .034 + r * .062)], .034, 'timber', 9, k=.2)
    m.tube([(.10, -.36, .04), (.52, -.36, .05)], .034, 'timber', 9, k=.2); ox(m, .68, -.40, 0, 0, 1.5); ox(m, .68, -.31, 0, 0, 1.5); m.tube([(.52, -.36, .06), (.64, -.355, .09)], .004, '#d9caa6', 3)
    person_row(m, [(.12, .02), (.0, -.26), (.36, -.48), (.86, -.36), (-.40, -.18), (.24, -.22)], .10); return m, 1024

def kaska():
    """a Kaska village in the high woods: log houses inside a fence of stakes, pigs, weaving, and a watcher on a platform"""
    m = Model('kaska'); m.hill(0, .06, .96, .20, 'oak', 15, 40, 7, .7, .12, .72); T = .192; n = 46
    for i in range(n):
        a = i * 2 * pi / n
        if 4.50 < a < 4.94: continue
        x, y = cos(a) * .68, .06 + sin(a) * .62; m.lathe(x, y, T - .03, [(.022, 0), (.021, .16 + .02 * rnd(i)), (0, .21 + .02 * rnd(i))], 6, 'timber', k=.2)
    for z in (.06, .12): m.tube([(cos(4.98 + i * .23) * .66, .06 + sin(4.98 + i * .23) * .60, T + z) for i in range(26)], .008, 'pale', 5)
    for i, (x, y, w, d, t) in enumerate(((-.30, .26, .28, .24, .5), (.04, .38, .30, .24, 0), (.36, .20, .26, .22, -.6), (-.40, -.10, .22, .20, 1.1))): logcabin(m, x, y, T, w, d, .13, t)
    for q in (-1, 1): [m.tube([(.22 + q * .055, -.30 + s * .055, T), (.22 + q * .04, -.30 + s * .04, T + .36)], .010, 'timber', 6) for s in (-1, 1)]
    m.box(.22, -.30, T + .34, .15, .15, .014, 'pale', k=.12); m.lathe(.22, -.30, T + .47, [(.12, 0), (.05, .07), (0, .11)], 4, 'thatch', k=.2, a0=pi / 4, a1=2 * pi + pi / 4); [m.tube([(.22 + q * .06, -.30 + s * .06, T + .35), (.22 + q * .06, -.30 + s * .06, T + .48)], .006, 'timber', 5) for q in (-1, 1) for s in (-1, 1)]; person(m, .22, -.30, T + .355, 4, .09)
    m.lathe(-.02, .02, T, [(.05, 0), (.05, .016), (0, .012)], 10, 'crag', k=.1); m.lathe(-.02, .02, T + .012, [(.022, 0), (.014, .03), (0, .06)], 7, '#f29a35', k=.1); person_row(m, [(-.10, -.04), (.08, .0), (.02, -.20), (-.18, .06), (0, -.42)], .095, T)
    for i in range(5): beast(m, -.14 + .07 * i, -.24 - .05 * (i % 2), T, i, .8, '#6b5148', '#4b3830', neck=-.6, ears=True)
    m.box(-.18, -.34, T, .012, .012, .14, 'timber'); m.box(-.04, -.34, T, .012, .012, .14, 'timber'); m.tube([(-.19, -.34, T + .135), (-.03, -.34, T + .135)], .006, 'timber', 5); m.both([(-.165, -.34, T + .03), (-.055, -.34, T + .03), (-.055, -.34, T + .13), (-.165, -.34, T + .13)], 'kilim', .16)
    for i in range(15): a = -.3 + i * .29; r = .88 + .08 * rnd(i); pine(m, cos(a) * r, .06 + sin(a) * r, .03, .34 + .18 * rnd(i, 1), i) if not 4.3 < a % 6.28 < 5.2 else None
    return m, 1024

def hazel():
    """hazelnuts on the steep green coast, dried on mats in the sun"""
    m = Model('hazel')
    for i in range(3): w = .92 - .20 * i; y = -.10 + .22 * i; m.box(0, y + .2, 0, w * 1.5, .62 - .2 * i, .08 + .09 * i, 'cyclopsmall', 'oak', k=.25, taper=.98)
    for r in range(3):
        for i in range(8 - 2 * r): x = -.56 + .08 * r * 2 + i * .16; m.bush(x, -.16 + .22 * r + .1, .085 + .09 * r, .062, 'citrus' if (i + r) % 3 else 'oak', i + r * 9, sq=1.1)
    logcabin(m, .30, .46, .26, .24, .20, .12, -.2)
    for i in range(3): m.box(-.42 + i * .40, -.38, .0, .32, .20, .010, 'felt', k=.2); m.box(-.42 + i * .40, -.38, .008, .27, .15, .012, ['#a8683a', '#c08a50', '#8f5a34'][i], k=.1)
    for i in range(4): m.lathe(-.58 + i * .36, -.56, 0, [(.032, 0), (.044, .05), (0, .046)], 10, 'thatch', k=.1); m.lathe(-.58 + i * .36, -.56, .044, [(.038, 0), (.018, .018), (0, .02)], 8, '#a8683a', k=.1)
    person_row(m, [(-.22, -.42), (.18, -.44), (.56, -.50), (-.66, -.34), (0, .02, .09), (.34, .22, .18)], .095); [pine(m, [-.62, -.40, .66, -.1][i], [.56, .66, .60, .70][i], 0 if i != 3 else .0, .44, i) for i in range(4)]; return m, 1024

def sinope():
    """Sinope: a harbour on a narrow neck of land, boats full of bonito, and Diogenes at home in his jar"""
    m = Model('sinope'); m.prism([(-1.0, .06), (-.62, -.22), (-.14, -.26), (.22, -.20), (.60, -.30), (.92, -.04), (.88, .42), (.40, .58), (.10, .40), (-.30, .44), (-.70, .60), (-1.02, .44)], 0, .05, 'crag', 'dry', k=.4); T = .049
    P = [(-.80, .10), (-.50, -.08), (-.10, -.12), (.26, -.06), (.62, -.12)]
    for a, b in zip(P, P[1:]): wall(m, *a, *b, .16, .06, .5, T)
    for p in P: tower(m, *p, .12, .27, z=T - .01)
    for i, (x, y, t) in enumerate(((-.62, .18, .2), (-.36, .10, 0), (-.10, .10, -.1), (.16, .16, .1), (.44, .12, 0), (-.24, .28, .1), (.40, .34, -.2), (-.60, .38, .1), (.64, .26, .3))): house(m, x, y, T, .18, .15, .12 + .07 * (i % 2), t, ['mudpale', 'mudwash', '#e9dfcc'][i % 3], i, 1 + i % 2)
    m.box(-.24, -.42, 0, .09, .36, .035, 'cut', k=.2); m.box(.34, -.44, 0, .09, .34, .035, 'cut', k=.2)
    with m.at(.05, -.215, T + .055, .6, 1.0, 0, pi / 2): pithos(m, 0, 0, -.07, .17)   # Diogenes' jar, on its side
    person(m, .055, -.235, .05, 1, .085); [m.tube([(.10 + i * .02, -.25, .05), (.115 + i * .02, -.25, .062)], .006, '#c9a06a', 5) for i in range(2)]
    for i, (x, y, t) in enumerate(((-.42, -.52, .2), (.10, -.56, -.1), (.52, -.60, .3), (-.74, -.44, .6))): boat(m, x, y, t, i)
    person_row(m, [(-.24, -.44, .036), (-.24, -.34, .036), (.34, -.48, .036), (.34, -.34, .036)], .09); [m.box(-.22, -.52 + i * .05, .035, .05, .035, .022, 'pale', k=.1) for i in range(3)]; return m, 1024

def boat(m, x, y, turn=0, seed=0, L=.30, B=.055, sail=True):
    with m.at(x, y, 0, turn):
        h = lambda u, v, s: (-L / 2 + L * u, s * max(.002, B * (1 - abs(2 * u - 1) ** 2.6) * (.4 + .6 * v ** .6)), .004 + .05 * v + .05 * abs(2 * u - 1) ** 3 * (.4 + .6 * v))
        for s in (-1, 1):
            for i in range(12):
                for j in range(3): c = [h(i / 12, j / 3, s), h((i + 1) / 12, j / 3, s), h((i + 1) / 12, (j + 1) / 3, s), h(i / 12, (j + 1) / 3, s)]; m.both(c, 'timber' if j < 2 else ['trim', '#2f5a72', 'gold'][seed % 3], .15)
        m.prism([h(i / 12, .5, 1)[:2] for i in range(1, 12)] + [h(i / 12, .5, -1)[:2] for i in range(11, 0, -1)], .024, .006, 'pale', k=.12)
        if sail: m.tube([(0, 0, .03), (0, 0, .28)], .005, 'timber', 5); m.tube([(-.005, -.08, .26), (-.005, .08, .26)], .004, 'timber', 5); m.mesh(lambda u, v: (.03 * sin(pi * v), (u - .5) * .15, .26 - .16 * v), 6, 5, ['felt', 'kilim', 'wool', 'kilimblue'][seed % 4], k=.16); m.mesh(lambda u, v: (.03 * sin(pi * v) - .004, (.5 - u) * .15, .26 - .16 * v), 6, 5, ['felt', 'kilim', 'wool', 'kilimblue'][seed % 4], k=.16)
        person(m, -.08, 0, .030, seed, .08, pi / 2); [m.bush(.06 + i * .018, .01 * (-1) ** i, .030, .010, '#9fb4bf', i, seg=6) for i in range(4)]

def fishers():
    """a fishing boat drawn up on the shingle, with the nets out to dry"""
    m = Model('fishers'); boat(m, -.10, -.08, .2, 1, .42, .075); m.prism(oval(.5, .3, 18, 0, 0, .12, .2, 3), 0, .008, 'felt', k=.3)
    for i in range(3): m.tube([(.02 + i * .16, .22, 0), (.02 + i * .16, .22, .15)], .006, 'timber', 5)
    [m.tube([(.02, .22, .14 - r * .03), (.18, .215, .12 - r * .03), (.34, .22, .14 - r * .03)], .0024, '#c9b98c', 3) for r in range(4)]; [m.tube([(.02 + c * .032, .218, .13), (.02 + c * .032, .218, .03)], .0022, '#c9b98c', 3) for c in range(11)]
    [m.lathe(-.30 + i * .07, .16, .008, [(.026, 0), (.034, .03), (0, .026)], 9, 'thatch', k=.1) for i in range(3)]; person(m, .12, .10, .008, 2, .095); person(m, -.20, .28, .008, 4, .095); return m, 512


# ---------- work ----------
def silos():
    """grain for a bad year: the great clay-lined pits of the Hittites, sealed with straw and earth, enough to feed thousands"""
    m = Model('silos'); m.hill(0, .16, .94, .12, 'dry', 18, 36, 5, .8, .06, .80); T = .114
    for i, (x, y) in enumerate(((-.42, .30), (.0, .34), (.42, .30), (-.22, .02), (.22, .02))):
        m.ring(x, y, T - .01, .145, .03, .035, 20, 'cyclopsmall', .2)
        if i < 3: m.lathe(x, y, T, [(.15, 0), (.12, .035), (.05, .07), (0, .078)], 18, 'thatch', k=.2)
        else: m.lathe(x, y, T, [(.146, 0), (.10, .028), (0, .046)], 18, 'wheat', k=.2)
    for i in range(12): p = [(-.52 + .1 * i, -.36 - .05 * (i % 2)) for i in range(12)][i]; m.lathe(p[0], p[1], T * .8 if abs(p[0]) < .5 else .05, [(.028, 0), (.034, .03), (.022, .055), (.012, .058), (.016, .068), (0, .066)], 8, 'felt', k=.1)
    house(m, -.62, -.10, T * .6, .22, .18, .14, .5, seed=3); field(m, .10, -.76, 1.1, .26, 'wheat', 14, .020, 4, sq=1.5); donkey(m, .50, -.28, T, 2.4, 1.2, 'felt'); donkey(m, .64, -.20, T, 2.2, 1.2, 'felt')
    person_row(m, [(-.12, -.14, T), (.10, -.18, T), (.32, -.16, T), (-.30, -.22, T), (.0, .16, T), (.36, -.58)], .098); return m, 1024

def smelter():
    """a smith's yard: clay furnaces blown with pot bellows, crucibles, and ingots shaped like ox hides"""
    m = Model('smelter'); m.prism(oval(.92, .66, 26, 0, 0, 0, .1, 4), 0, .010, 'earth', k=.4)
    for i, (x, y, s) in enumerate(((-.40, .20, 1.1), (.02, .28, 1.25), (.44, .18, 1.0))):
        m.lathe(x, y, .008, [(.13 * s, 0), (.115 * s, .12 * s), (.075 * s, .27 * s), (.06 * s, .31 * s), (.045 * s, .31 * s), (.04 * s, .26 * s), (0, .25 * s)], 16, 'mudbrick', k=.25); m.lathe(x, y, .255 * s, [(.034 * s, 0), (.022 * s, .05), (0, .10)], 8, '#f58a2a', k=.1)
        with m.at(x, y - .112 * s, .010, 0, 1, .10): m.slab([(-.04, 0), (.04, 0), (.036, .05), (0, .075), (-.036, .05)], [], .05, '#f0701e', k=.1)
        for q in (-1, 1): m.lathe(x + q * .07, y - .25 * s, .008, [(.034, 0), (.038, .025), (.030, .034), (0, .046)], 10, 'felt', k=.1); m.tube([(x + q * .07, y - .22 * s, .022), (x + q * .015, y - .13 * s, .025)], .006, 'clay', 5)
    for j in range(2):
        for i in range(4 - j): 
            with m.at(-.40 + j * .06, -.42 + i * .004, .010 + i * .020, .1 * i + j): m.slab([(0, 0)] * 0 or [(-.07, -.05), (0, -.035), (.07, -.05), (.05, 0), (.07, .05), (0, .035), (-.07, .05), (-.05, 0)], [], .014, 'bronze', k=.1) if False else m.prism([(-.075, -.05), (0, -.034), (.075, -.05), (.056, 0), (.075, .05), (0, .034), (-.075, .05), (-.056, 0)], 0, .016, 'bronze', k=.12)
    m.box(.14, -.36, .008, .12, .09, .07, 'cut', k=.12); m.box(.14, -.36, .078, .07, .018, .010, '#f0701e', k=.08); m.tube([(.24, -.33, .09), (.20, -.36, .16)], .005, 'pale', 5); m.box(.198, -.362, .16, .034, .022, .022, '#3f434c', k=.08)
    for i in range(5): m.lathe(.40 + (i % 3) * .09, -.34 - (i // 3) * .09, .008, [(.02, 0), (.034, .028), (.026, .040), (0, .032)], 9, ['clay', '#2f7f6a', '#6d6a72'][i % 3], k=.1)
    m.lathe(.74, .02, .006, [(.16, 0), (.06, .08), (0, .10)], 12, '#2f8f7a', k=.2, plan=lambda a: 1 + .1 * sin(a * 5)); m.lathe(-.76, .0, .006, [(.14, 0), (.05, .07), (0, .085)], 12, '#2a2a2e', k=.2, plan=lambda a: 1 + .1 * sin(a * 4)); m.box(-.10, .54, 0, .62, .20, .19, 'mudwash', 'roofmud', k=.3); [m.tube([(-.36 + i * .26, .36, 0), (-.36 + i * .26, .36, .19)], .009, 'timber', 5) for i in range(3)] ; m.box(-.10, .42, .19, .66, .16, .014, 'thatch', k=.2)
    person_row(m, [(-.34, -.16), (.10, -.20), (.24, -.36), (-.18, -.44), (.56, -.10), (.02, -.44)], .105, .008); return m, 1024

def silvermine():
    """the silver of the Taurus: a shaft in the rock, baskets of ore, and miners coming out blinking"""
    m = Model('silvermine')
    def f(u, v):
        x = -.90 + 1.80 * u; n = fbm(x * 1.7, v * 1.6, 2, 23, 5); low = min(1, v * 2.4); top = .80 * (.72 + .30 * cos(x * 1.5) + .22 * noise3(x * 2.6, 5)) * min(1, 5 * min(u, 1 - u) + .05) ** .6; return (x, .012 + .16 * v ** 1.6 + (.10 * n + .03 * sin(v * 20 + n * 5)) * low + .10 * x * x, v * top)
    m.mesh(f, 64, 30, 'crag', k=.5); E = [f(i / 64, 1) for i in range(65)]
    for i in range(64): a, b = E[i], E[i + 1]; m.face([a, b, (b[0] * .92, .52, b[2] * .66), (a[0] * .92, .52, a[2] * .66)], 'dry', k=.4); m.face([(a[0] * .92, .52, a[2] * .66), (b[0] * .92, .52, b[2] * .66), (b[0] * .92, .84, 0), (a[0] * .92, .84, 0)], 'crag', k=.4)
    for q in (0, 64): a = E[q]; m.both([f(q / 64, j / 6) for j in range(7)] + [(a[0] * .92, .52, a[2] * .66), (a[0] * .92, .84, 0)], 'crag', .4)
    for i, (x, z, s) in enumerate(((-.12, 0, 1.2), (.34, .0, .8))):
        with m.at(x, .0, z, 0, s): m.box(0, .004, 0, .16, .02, .17, DARK, k=.1); [m.tube([(q * .085, -.012, 0), (q * .070, -.012, .18)], .014, 'timber', 6) for q in (-1, 1)]; m.tube([(-.10, -.012, .185), (.10, -.012, .185)], .016, 'timber', 6)
    for i in range(9):
        p = f(.22 + i * .07, .34 + .3 * rnd(i, 3)); m.tube([(p[0], p[1] - .004, p[2]), (p[0] + .05, p[1] + .004, p[2] + .05), (p[0] + .06, p[1] + .016, p[2] + .11)], .008, '#eef2f6', 4)   # veins of ore
    for i in range(6): m.lathe(-.50 + i * .17, -.30 - .06 * (i % 2), 0, [(.034, 0), (.050, .045), (0, .038)], 10, 'thatch', k=.1); m.lathe(-.50 + i * .17, -.30 - .06 * (i % 2), .036, [(.042, 0), (.02, .02), (0, .024)], 8, '#aab4bf', k=.1)
    m.lathe(.62, -.26, 0, [(.18, 0), (.07, .09), (0, .11)], 12, '#8f9aa6', k=.2, plan=lambda a: 1 + .12 * sin(a * 4)); m.box(-.70, -.34, 0, .24, .18, .13, 'cyclopsmall', 'thatch', k=.2); person_row(m, [(-.12, -.10), (-.02, -.22), (.20, -.18), (.40, -.12), (.44, -.36), (-.30, -.18)], .10); donkey(m, .14, -.46, 0, .2, 1.3, 'felt'); [pine(m, [-.94, .92, .80][i], [-.06, .02, -.12][i], 0, .3, i) for i in range(3)]; return m, 1024

def weavers():
    """wool from the high pastures: washed, dyed red with madder, and woven on standing looms"""
    m = Model('weavers'); m.prism(oval(.90, .62, 26, 0, 0, 0, .1, 6), 0, .008, 'dry', k=.4); house(m, -.36, .30, 0, .42, .26, .20, .1, 'mudpale', 3, 2); house(m, .22, .36, 0, .34, .24, .15, -.1, seed=5)
    for i, (x, y) in enumerate(((-.46, -.06), (-.16, -.04), (.14, -.02))):
        for q in (-1, 1): m.tube([(x + q * .10, y, 0), (x + q * .10, y + .03, .24)], .008, 'timber', 5)
        m.tube([(x - .12, y + .03, .235), (x + .12, y + .03, .235)], .010, 'timber', 6); m.both([(x - .08, y + .004, .07), (x + .08, y + .004, .07), (x + .08, y + .026, .23), (x - .08, y + .026, .23)], ['kilim', 'kilimblue', 'kilim'][i], .2); [m.tube([(x - .075 + j * .025, y, .02), (x - .075 + j * .025, y + .004, .075)], .002, '#efe6d2', 3) for j in range(7)]; [m.bush(x - .075 + j * .025, y, .010, .0085, 'clay', 1, seg=6) for j in range(7)]; person(m, x, y - .07, 0, i, .10, pi)
    for i in range(4): x = .40 + (i % 2) * .20; y = -.02 - (i // 2) * .20; m.lathe(x, y, 0, [(.066, 0), (.076, .06), (.062, .06), (.058, .045), (0, .045)], 14, 'cut', k=.15); m.lathe(x, y, .044, [(.058, 0), (0, .003)], 12, ['#9c2f22', '#2a5a7a', '#c9922e', '#6b3a5a'][i], k=.1)
    for q in (0, 1): m.tube([(-.70 + q * 1.3 * .6, -.40, 0), (-.70 + q * .78, -.40, .22)], .008, 'timber', 5)
    m.tube([(-.70, -.40, .21), (-.31, -.40, .19), (.08, -.40, .21)], .003, '#d9caa6', 3); [m.both([(-.66 + i * .12, -.40, .205), (-.57 + i * .12, -.40, .203), (-.57 + i * .12, -.402, .08), (-.66 + i * .12, -.402, .08)], ['#a8362a', '#2f5f80', '#d29a38', 'wool', '#7a3f5f', '#a8362a'][i], .1) for i in range(6)]
    [sheep(m, .34 + .12 * i, -.44 - .05 * (i % 2), .008, i * .8, .95) for i in range(4)]; person_row(m, [(.30, -.12), (.70, -.16), (-.30, -.48), (.12, -.50)], .10); return m, 1024

def beehives():
    """honey from the high meadows: straw hives on a south wall, among the flowers"""
    m = Model('beehives'); m.hill(0, .1, .70, .10, 'oak', 21, 30, 5, .8, .08, .7); T = .092; m.box(0, .30, T, .90, .07, .15, 'cyclopsmall', k=.2)
    for r in range(2):
        for i in range(6 - r): x = -.36 + i * .145 + r * .07; m.lathe(x, .18 - r * .20, T, [(.048, 0), (.054, .03), (.046, .068), (.026, .094), (0, .102)], 12, 'thatch', k=.12); m.box(x, .18 - r * .20 - .05, T + .008, .016, .012, .014, DARK, k=.05); m.box(x, .18 - r * .2, T - .004, .12, .12, .012, 'cut', k=.1)
    [m.bush(cos(i * 2.4) * .60 * (i / 30) ** .5, .08 + sin(i * 2.4) * .52 * (i / 30) ** .5 - .06, T - .006, .014, ['#e8d24a', '#c86aa0', '#f4efe2', '#8a6ac0'][i % 4], i, seg=5) for i in range(8, 30)]; person(m, -.12, -.20, T, 1, .10); person(m, .20, -.24, T, 3, .10); jar(m, .02, -.30, T, .06); jar(m, .08, -.28, T, .05); oak(m, -.52, .30, .06, .36, 2); oak(m, .54, .22, .06, .32, 5); return m, 768

def orchard():
    """apricots in flower round Melid, with last year's fruit still drying on the roofs"""
    m = Model('orchard'); m.prism(oval(.92, .66, 26, 0, 0, 0, .08, 7), 0, .008, 'oak', k=.4)
    for i in range(11): x, y = -.68 + (i % 4) * .30 + .12 * (i // 4), .34 - (i // 4) * .28; m.tree(x, y, 0, .30 + .05 * rnd(i), 'blossom', i) if abs(x - .52) > .1 or y > .2 else None
    house(m, .54, -.02, 0, .30, .24, .16, -.2, 'mudpale', 1); [m.box(.46 + .08 * i, -.02 - .012 * i, .163, .066, .16, .008, 'thatch', k=.1) for i in range(3)]; [m.bush(.44 + .03 * (i % 6), -.08 + .034 * (i // 6), .170, .010, '#ee8a2c', i, seg=5) for i in range(24)]
    for i in range(3): m.box(-.48 + i * .28, -.48, 0, .22, .14, .010, 'pale', k=.1); [m.bush(-.56 + i * .28 + .032 * (j % 6), -.52 + .034 * (j // 6), .012, .011, ['#f29a38', '#e8792a'][j % 2], j, seg=5) for j in range(18)]
    person_row(m, [(-.30, -.36), (.0, -.38), (.32, -.40), (.24, .12)], .10); donkey(m, .62, -.40, 0, 2.7, 1.2, 'felt'); return m, 1024

def citrus():
    """oranges and lemons on the warm plain of Tarsus, watered by a ditch from the river"""
    m = Model('citrus'); m.box(0, 0, 0, 1.4, .92, .012, 'earth', k=.4)
    for i in range(15): x, y = -.56 + (i % 5) * .28, .30 - (i // 5) * .28; m.tree(x, y, .01, .27, 'citrus', i); [m.bush(x + cos(j * 2.4) * .062, y + sin(j * 2.4) * .062, .11 + .017 * (j % 6), .012, '#f0922a' if i % 3 else '#f2d64a', j, seg=5) for j in range(9)]
    for y in (.16, -.12): m.water([(-.68, y - .022), (.68, y - .022), (.68, y + .022), (-.68, y + .022)], .018, 'melt')
    person_row(m, [(-.14, -.42), (.18, -.40), (.44, .16), (-.42, -.40)], .098, .012); [(m.lathe(-.04 + i * .11, -.42, .012, [(.03, 0), (.042, .036), (0, .032)], 9, 'thatch', k=.1), m.lathe(-.04 + i * .11, -.42, .042, [(.036, 0), (.016, .018), (0, .02)], 8, '#f0922a', k=.1)) for i in range(2)]; ox(m, .60, -.40, .012, .2, 1.3); return m, 1024

def cottonfield():
    """cotton on the plain of Adana, picked into sacks at the end of summer"""
    m = Model('cottonfield'); field(m, 0, .06, 1.3, .66, 'cotton', 12, .032, 3, sq=1.0, gap=1.5); [(m.lathe(-.42 + i * .20, -.42, 0, [(.05, 0), (.07, .05), (.05, .10), (0, .115)], 10, 'wool', k=.15)) for i in range(4)]; m.box(.44, -.44, .05, .28, .15, .02, 'timber', k=.12); m.lathe(.44, -.44, .07, [(.11, 0), (.10, .06), (.03, .11), (0, .115)], 12, 'snow', k=.15)
    for q in (-1, 1):
        with m.at(.44, -.44 + q * .085, .05, 0, 1, pi / 2): m.lathe(0, 0, -.006, [(.05, 0), (.05, .012), (0, .012)], 14, 'pale', k=.1)
    ox(m, .72, -.44, 0, 0, 1.35); person_row(m, [(-.36, .10), (.06, -.02), (.30, .20), (-.12, -.36), (.18, -.40), (-.52, -.34)], .10, .012); return m, 1024
