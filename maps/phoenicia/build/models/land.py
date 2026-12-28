"""The mountains and the inland valley: cedars, caves, castles and Rome's great temples, and the houses, farms and forts that stand all over the board."""
from parts import *
from monuments import fortress

def field(m, x, y, w, d, mat, crop, rows=8, r=.018, seed=0, z=.0, sq=.8, gap=1.8):
    m.box(x, y, z, w, d, .012, 'redearth', k=.4)
    for i in range(rows):
        X = x - w / 2 + w * (i + .5) / rows; m.box(X, y, z + .01, w / rows * .55, d * .97, .009, mat, k=.3); n = max(2, int(d / (r * gap)))
        for j in range(n): m.bush(X + (rnd(i * 31 + j, seed) - .5) * r * .4, y - d / 2 + d * (j + .5) / n, z + .018, r * (.8 + .4 * rnd(j, i + seed)), crop, i + j, seg=5, sq=sq)

def goat(m, x, y, z, turn=0, c='#3a2c26', k=1):
    with m.at(x, y, z, turn, k):
        m.tube([(-.026, 0, .032), (0, 0, .034), (.024, 0, .034)], .0125, c, 7, k=.1); m.tube([(.024, 0, .038), (.036, 0, .054), (.052, 0, .049)], .0075, c, 6, r1=.004)
        for q in (-1, 1): m.tube([(.036, q * .004, .06), (.028, q * .01, .074), (.016, q * .013, .078)], .0026, '#8a7a60', 4, r1=.001); [m.tube([(a, q * .007, .026), (a, q * .007, 0)], .0028, c, 4) for a in (-.018, .018)]

def redhouse(m, x, y, z, w, d, h, turn=0, wash='limesmall', seed=0, arches=True):
    """a mountain house: cut stone, a red tiled roof and the triple arch that lights its middle hall"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h, wash, k=.28); roof(m, 0, 0, h, w, d, min(w, d) * .34, 'redtile', wash, over=.014, k=.18, hip=min(w, d) * .4)
        with m.at(0, -d / 2 - .008, 0): m.box(0, 0, 0, .034, .012, .062, 'glass', k=.1); [windows(m, q * w * .33 - .02, q * w * .33 + .02, 0, h * .18, 1, .024, .04, '#2f7f8f', 'limewash') for q in (-1, 1)]
        if arches and h > .15:
            with m.at(0, -d / 2 - .012, h * .5): a = min(.036, w * .13); m.slab(rect(-a * 1.9, 0, a * 1.9, h * .44), [rarch(a * .8, h * .24, 5, .006, q * a * 1.08) for q in (-1, 0, 1)], .011, 'limewash', k=.15, back='#3a6f8f', edge=False)
            for q in (-1, 1): windows(m, q * w * .36 - .015, q * w * .36 + .015, -d / 2 - .001, h * .56, 1, .022, .04, '#2f7f8f', 'limewash')
        for s in (-1, 1):
            with m.at(0, 0, 0, s * pi / 2): windows(m, -d * .32, d * .32, -w / 2 - .001, h * .56 if h > .15 else h * .4, 2, .022, .038, '#2f7f8f', 'limewash')

# ---------- the mountain ----------
def cedars():
    """the Cedars of God: trees two thousand years old on a stony shoulder of the mountain, with snow still lying between them"""
    m = Model('cedars'); m.hill(0, 0, 1.05, .16, 'cliff', 6, 40, 7, .9, .16, .3); g = lambda x, y: .15 * max(0, 1 - math.hypot(x, y)) ** .5
    m.prism(oval(.3, .16, 14, 0, -.36, -.3, .3, 2), .115, .012, 'snow', k=.4); m.prism(oval(.26, .14, 14, .4, .32, -.36, .3, 4), .1, .014, 'snow', k=.4); m.prism(oval(.34, .16, 14, 0, .1, .1, .3, 6), .15, .012, 'snow', k=.4)
    for i, (x, y, h) in enumerate(((0, .02, .86), (-.46, .18, .66), (.44, .22, .7), (-.2, .5, .6), (.24, .56, .56), (-.66, -.24, .5), (.62, -.2, .54), (-.12, -.5, .42), (.34, -.6, .36))): cedar(m, x, y, g(x, y) - .01, h, i, i in (3, 4))
    for i in range(12): a = i * .53; m.bush(cos(a) * .86, sin(a) * .86, .03, .035 + .02 * rnd(i), 'maquis', i, sq=.6)
    for i in range(3): person(m, -.12 + i * .1, -.26, .13, i, .06, i)
    m.box(.2, -.78, .02, .16, .12, .1, 'limesmall', k=.2); roof(m, .2, -.78, .12, .16, .12, .05, 'redtile', 'limesmall', over=.01)
    return m, 1024

def cedarwood():
    """a stand of three cedars, for the slopes round about"""
    m = Model('cedarwood'); [cedar(m, x, y, 0, h, i + 11) for i, (x, y, h) in enumerate(((0, .1, .7), (-.28, -.1, .52), (.3, -.06, .46)))]; [m.bush(cos(i * 1.3) * .4, sin(i * 1.3) * .32, 0, .04, 'maquis', i, sq=.6) for i in range(5)]; return m, 512

def loggers():
    """cedar for Egypt and for Tyre: great trunks felled, trimmed and dragged by oxen down to the sea"""
    m = Model('loggers'); 
    for i, (x, y) in enumerate(((-.5, .3), (-.2, .42), (.6, .36))): cedar(m, x, y, 0, .6 - .05 * i, i + 21)
    for i, (x, y) in enumerate(((.1, .3), (.3, .16), (-.36, .02))): m.lathe(x, y, 0, [(.045, 0), (.036, .05), (0, .05)], 9, 'cedarpale', k=.1)
    for r in range(3):
        for i in range(4 - r): m.tube([(-.72, -.36 + i * .078 + r * .039, .036 + r * .066), (-.06, -.38 + i * .078 + r * .039, .036 + r * .066)], .036, 'cedar', 9, k=.2)
    m.tube([(.12, -.3, .04), (.52, -.3, .055)], .034, 'cedar', 9, k=.2)
    for q in (-1, 1):  # a yoke of oxen
        with m.at(.72, -.3 + q * .055, 0): m.tube([(-.06, 0, .075), (0, 0, .08), (.055, 0, .078)], .029, '#a8764a', 8, k=.1); m.tube([(.06, 0, .085), (.1, 0, .082)], .018, '#a8764a', 7, r1=.012); [m.tube([(.09, s * .012, .096), (.1, s * .034, .112), (.108, s * .03, .13)], .004, '#efe6d2', 4, r1=.001) for s in (-1, 1)]; [m.tube([(a, s * .016, .06), (a, s * .016, 0)], .006, '#7d5636', 5) for a in (-.045, .04) for s in (-1, 1)]
    m.box(.78, -.3, .108, .014, .16, .012, 'cedar'); m.tube([(.52, -.3, .06), (.78, -.3, .11)], .004, '#efe6d2', 3)
    for i in range(7): person(m, [.0, .22, .4, .86, .56, -.4, .14][i], [.18, .06, -.2, -.42, -.42, -.5, -.44][i], 0, i, .085, i)
    return m, 1024

def afqa():
    """the cave of Afqa, where the river of Adonis bursts from the cliff and falls past a ruined temple"""
    m = Model('afqa'); H = 1.0; CZ, CX = .46, .0
    def f(u, v):
        x = -1.05 + 2.1 * u; n = fbm(x * 1.6, v * 1.5, 2, 7, 5); arc = .55 * (x / 1.05) ** 2; top = H * (.78 + .26 * noise3(x * 1.8, 1, 3) + .16 * cos(x * 2.2)); led = .05 * sin(v * 26 + n * 4)
        y = .36 - arc + .24 * v ** 1.2 + .17 * n + led * .5; e = ((x - CX) / .23) ** 2 + ((v * top - CZ) / .15) ** 2; y += .34 * max(0, 1 - e) ** .5 if e < 1 else 0; return (x, y, v * top)
    m.mesh(f, 88, 54, lambda x, y, z, fn: DARK if (((x - CX) / .2) ** 2 + ((z - CZ) / .13) ** 2 < 1) else 'cliff', k=.6)
    T = [f(i / 88, 1) for i in range(89)]; [m.face([T[i], T[i + 1], (T[i + 1][0] * .92, .95, T[i + 1][2] * .72), (T[i][0] * .92, .95, T[i][2] * .72)], 'maquis', k=.4) for i in range(88)]; [m.face([(T[i][0] * .92, .95, T[i][2] * .72), (T[i + 1][0] * .92, .95, T[i + 1][2] * .72), (T[i + 1][0] * .92, 1.12, 0), (T[i][0] * .92, 1.12, 0)], 'cliff', k=.4) for i in range(88)]
    for q in (0, 88): a = T[q]; p = [f(q / 88, j / 8) for j in range(9)]; c = p + [(a[0] * .92, .95, a[2] * .72), (a[0] * .92, 1.12, 0)]; m.both(c, 'cliff', .4)
    fall = lambda u, v: (-.09 + .18 * u + .025 * sin(v * 6 + u * 9) + (u - .5) * .12 * v, .3 - .34 * v ** .7 + .014 * sin(u * 26), CZ - .06 - (CZ - .08) * v ** 1.6); m.mesh(fall, 26, 14, lambda x, y, z, fn: '#f6ffff' if int((x + .3) * 90) % 3 else '#bfe6ea', k=.3)
    low = lambda u, v: (-.13 + .26 * u + .03 * sin(v * 5), -.03 - .22 * v, .055 + .03 * (1 - v) * sin(u * 20) ** 2); m.mesh(low, 10, 6, '#f6ffff', k=.3)
    m.prism(oval(.38, .2, 20, 0, 0, -.32, .16, 4), .0, .03, 'cliff', 'spring', k=.3); 
    R = lambda t: (.0 + .34 * t + .1 * sin(t * 5), -.44 - .52 * t); L = [(R(i / 10)[0] - .09, R(i / 10)[1]) for i in range(11)] + [(R(i / 10)[0] + .09, R(i / 10)[1]) for i in range(10, -1, -1)]; m.water(L, .024, 'spring')
    with m.at(-.56, -.36, 0, .4): m.box(0, 0, 0, .4, .32, .05, 'roman', k=.3); [column(m, -.14 + (i % 3) * .14, -.1 + (i // 3) * .2, .05, [.24, .24, .1, .24, .07, .16][i], .02, 'roman') for i in range(6)]; m.box(-.07, -.1, .29, .2, .05, .03, 'roman', k=.2)
    for i in range(18): x = -.95 + i * .112; z = f(max(0, min(1, (x + 1.05) / 2.1)), 1); (pine if i % 3 == 0 else olive)(m, x, z[1] + .1, z[2] - .05, .16 + .08 * rnd(i), i)
    for i in range(8): m.tree([.5, .64, .8, .44, -.84, -.3, .9, .3][i], [-.3, -.5, -.2, -.66, -.2, -.74, -.5, -.86][i], 0, .22 + .06 * rnd(i), ['leaf', 'vine'][i % 2], i)
    return m, 1024

def dogriver():
    """Nahr al-Kalb, the Dog River: every army that forced this pass cut its name in the rock, and an old bridge crosses below"""
    m = Model('dogriver')
    def f(u, v):
        x = -.98 + 1.5 * u; n = fbm(x * 1.8, v * 1.6, 5, 17, 5); e = abs((x + .23) / .75); t = .86 * (1 - e ** 3 * .6) * (.94 + .1 * noise3(x * 2, 4)); return (x, .16 + .2 * v + .12 * n + .3 * e ** 2.4, t * v)
    m.mesh(f, 50, 26, 'cliff', k=.6); T = [f(i / 50, 1) for i in range(51)]; [m.face([T[i], T[i + 1], (T[i + 1][0], .9, T[i + 1][2] * .3), (T[i][0], .9, T[i][2] * .3)], 'maquis', k=.4) for i in range(50)]; [m.face([(T[i][0], .9, T[i][2] * .3), (T[i + 1][0], .9, T[i + 1][2] * .3), (T[i + 1][0], 1.0, 0), (T[i][0], 1.0, 0)], 'cliff', k=.4) for i in range(50)]
    for q in (0, 50): a = T[q]; m.both([f(q / 50, j / 8) for j in range(9)] + [(a[0], .9, a[2] * .3), (a[0], 1.0, 0)], 'cliff', .4)
    for i, (x, z, h) in enumerate(((-.68, .14, .26), (-.42, .3, .28), (-.2, .1, .3), (.06, .34, .24), (.26, .14, .24), (-.02, .1, .2))):
        y = f((x + .98) / 1.5, z / .8)[1] - .07; w = h * .52
        with m.at(x, y, z): m.box(0, .095, -.02, w * 1.25, .12, h * 1.12, 'limesmall', k=.3); m.slab([p for p in rarch(w * 1.12, h * .8, 8)], [rarch(w * .84, h * .76, 8, h * .05)], .03, 'limewash', k=.2, back='lime'); m.lathe(0, .018, h * .1, [(.026, 0), (.018, h * .3), (.026, h * .46), (.01, h * .52), (.017, h * .6), (0, h * .68)], 7, 'roman', k=.1); [m.box(w * .22 * (1 if j % 2 else .4), .018, h * (.12 + j * .06), w * .2, .012, .006, DARK) for j in range(5)]
    P = lambda t: (-1.05 + 2.1 * t, -.42 + .07 * sin(t * 6)); m.water([(P(i / 20)[0], P(i / 20)[1] - .17) for i in range(21)] + [(P(i / 20)[0], P(i / 20)[1] + .17) for i in range(20, -1, -1)], .02, 'spring')
    with m.at(.52, -.4, 0, pi / 2):  # a humpbacked bridge
        n = 24; up = lambda x: .06 + .2 * (1 - (x / .44) ** 2); shape = [(-.44, 0)] + [(-.44 + .88 * i / n, up(-.44 + .88 * i / n)) for i in range(n + 1)] + [(.44, 0)]
        with m.at(0, -.08, 0): m.slab(shape, [rarch(.32, .02, 12), rarch(.11, .02, 6, 0, -.29), rarch(.11, .02, 6, 0, .29)], .16, 'lime', k=.28)
        for i in range(n): a, b = -.44 + .88 * i / n, -.44 + .88 * (i + 1) / n; [m.face([(a, y0, up(a) + .025), (b, y0, up(b) + .025), (b, y0 + .02, up(b) + .025), (a, y0 + .02, up(a) + .025)], 'limesmall', k=.2) or m.both([(a, yy, up(a)), (b, yy, up(b)), (b, yy, up(b) + .025), (a, yy, up(a) + .025)], 'lime', .2) for y0 in (-.08, .06) for yy in (y0, y0 + .02)]; m.face([(a, -.08, up(a) + .002), (b, -.08, up(b) + .002), (b, .08, up(b) + .002), (a, .08, up(a) + .002)], 'limesmall', k=.3)
    for i in range(6): person(m, -.7 + i * .17, -.08 - .05 * rnd(i), 0, i, .08, i)
    for i in range(9): m.tree(-.9 + i * .23, -.76 - .06 * rnd(i), 0, .22 + .06 * rnd(i, 2), ['leaf', 'olive', 'vine'][i % 3], i)
    return m, 1024

def berytus():
    """Berytus, the law school of the Roman world: a porch of columns, a street of shops and students with their scrolls"""
    m = Model('berytus'); m.box(0, .3, 0, 1.3, .8, .04, 'roman', 'limesmall', k=.4, bev=.006); temple(m, 0, .38, .04, .62, .54, .34, 6, 5, 'roman', 'leaf', 'redtile', base=.08, steps=6)
    for q in (-1, 1):
        for i in range(6): column(m, q * .5, .0 + i * .13, .04, .24, .017, 'roman', 'leaf')
        m.box(q * .5, .325, .28, .06, .72, .03, 'roman', k=.2); m.box(q * .6, .32, .04, .16, .7, .22, 'limewash', k=.25); m.box(q * .555, .32, .31, .27, .76, .016, 'redtile', k=.2)
    for i in range(9): x = -.88 + i * .22; column(m, x, -.4, 0, .27, .02, 'roman', 'leaf') if i != 4 else None
    for a, b in ((-.92, -.18), (.18, .92)): m.box((a + b) / 2, -.4, .27, b - a, .06, .035, 'roman', k=.2)
    m.box(0, -.62, 0, 2.0, .26, .012, 'limesmall', k=.35)
    with m.at(0, -.37, 0): m.slab(rect(-.17, 0, .17, .44), [rarch(.2, .22, 9)], .09, 'roman', k=.25); m.box(0, .045, .43, .4, .14, .03, 'limewash', k=.2); m.box(0, .045, .46, .3, .1, .07, 'roman', k=.2)
    for i in range(11): person(m, -.8 + i * .16, -.6 + .12 * (rnd(i, 2) - .5), .012, i * 2 + 1, .085, i); m.tube([(-.8 + i * .16 - .02, -.625, .06), (-.8 + i * .16 + .01, -.625, .06)], .005, '#f3ead0', 5) if i % 2 else None
    for q in (-1, 1): [m.cypress(q * (.82 + .1 * j), .1 + .28 * j, 0, .4 + .08 * j, j + q) for j in range(3)]
    return m, 1024

def hermeltower():
    """the lone tower of Hermel: carved with boar and stags at bay, capped with a pyramid, and nobody knows whose it was"""
    m = Model('hermeltower'); m.hill(0, 0, .8, .1, 'maquis', 15, 34, 5, .8, .1, .4)
    for i in range(3): m.box(0, 0, .09 + i * .035, .62 - i * .06, .62 - i * .06, .036, 'basalt', k=.3)
    m.box(0, 0, .195, .42, .42, .4, 'lime', k=.3, taper=.99); m.box(0, 0, .59, .47, .47, .03, 'limesmall', k=.2); m.box(0, 0, .62, .36, .36, .3, 'lime', k=.3, taper=.98); m.box(0, 0, .92, .41, .41, .03, 'limesmall', k=.2); m.lathe(0, 0, .95, [(.285, 0), (0, .46)], 4, 'limesmall', k=.3, a0=pi / 4, a1=2.25 * pi)
    for s in range(4):
        with m.at(0, 0, 0, s * pi / 2):
            for q in (-1, 1): m.box(q * .19, -.212, .2, .036, .014, .385, 'limewash', k=.2); m.box(q * .165, -.182, .625, .03, .014, .29, 'limewash', k=.2)
            with m.at(-.05, -.214, .36, 0, 2.1, 0): m.tube([(-.03, 0, .02), (.02, 0, .024)], .014, 'roman', 6); m.tube([(.02, 0, .03), (.045, 0, .045)], .008, 'roman', 5); [m.tube([(a, 0, .018), (a + .006, 0, -.008)], .0035, 'roman', 4) for a in (-.028, -.016, .008, .02)]; [m.tube([(.045, 0, .05), (.04 + q * .014, 0, .076)], .002, 'roman', 3) for q in (-1, 1)]
            m.tube([(.06, -.214, .3), (.12, -.214, .44)], .004, 'roman', 4); m.lathe(.12, -.212, .3, [(0, -.03), (.024, 0), (0, .03)], 8, 'roman', k=.1)
    for i in range(5): goat(m, -.3 + i * .15, -.5 + .06 * rnd(i), .07, i, ['#3a2c26', '#e6dccb', '#6e4a36'][i % 3], 1.3)
    person(m, .42, -.42, .06, 1, .1); return m, 1024

def beaufort():
    """Beaufort: a castle of dark gold stone on the edge of a cliff, three hundred metres above the Litani"""
    m = Model('beaufort'); m.hill(0, .1, .96, .72, 'cliff', 21, 52, 18, .72, .24, .5, freq=2.8); T = .69
    fortress(m, -.03, .14, T, .66, .4, .2, 'roman', .075, [(-1, -1, .32), (.2, -1.03, .28), (1, 1, .32), (-1, 1, .28)], roof='limesmall'); m.box(.2, .1, T + .16, .24, .26, .26, 'lime', 'roofclay', k=.3, taper=.96); crown(m, .2, .1, T + .42, .24, .26, 'lime', .06, .04, .02); m.box(-.2, .2, T + .16, .24, .18, .12, 'roman', 'redtile', k=.3); m.tube([(.2, .1, T + .4), (.2, .1, T + .72)], .006, 'cedar', 5); m.both([(.2, .1, T + .71), (.36, .11, .69 + T), (.35, .11, T + .6), (.2, .1, T + .6)], 'crimson', .12)
    with m.at(-.18, -.07, T): m.slab(rect(-.07, 0, .07, .17), [arch(.07, .08, .13, 6)], .03, 'lime', k=.2, back=DARK)
    for i in range(10): t = i / 9; a = 3.7 + 1.0 * t; r = .82 - .3 * t; m.box(cos(a) * r, .1 + sin(a) * r, max(0, .7 * t ** .8 - .08), .1, .1, .06, 'limesmall', k=.3, turn=a)
    for i in range(20): a = 2.6 + i * .37; r = .93 + .1 * rnd(i); (pine if i % 3 else olive)(m, cos(a) * r, .1 + sin(a) * r, 0, .18 + .08 * rnd(i, 2), i)
    return m, 1024

def snowrange():
    """the white ridge that gave Lebanon its name, Laban, milk: limestone peaks under winter snow"""
    m = Model('snowrange')
    def f(u, v):
        a = u * 2 * pi; t = 1 - v; q = .05 + .95 * t ** 1.05; n = fbm(cos(a) * q * 2.4 + 3, sin(a) * q * 2.4, v * .6, 41, 5); g = 1 - abs(2 * abs(noise3(cos(a) * 3.1, sin(a) * 3.1, v * .6, 5)) - .35) * 1.3; mid = sin(min(1, v * 1.06) * pi) ** .7 if v < .94 else .3; rr = q * (1 + .22 * n * min(1, v * 4 + .25) + .1 * g * mid)
        return (cos(a) * rr * 1.25, sin(a) * rr * .8, .98 * v ** 1.02 + .2 * n * mid)
    m.mesh(f, 88, 34, 'snowlime', uv=(2, 1)); P = [f(i / 88, 1) for i in range(88)]; [m.face([P[i], P[(i + 1) % 88], (0, 0, 1.0)], '#eef1f5') for i in range(88)]
    def peak(X, Y, R, H, s):
        def h(u, v): a = u * 2 * pi; t = 1 - v; q = .05 + .95 * t ** 1.02; n = fbm(cos(a) * q * 2.2 + s, sin(a) * q * 2.2, v * .6, s, 4); mid = sin(min(1, v) * pi) ** .7 if v < .94 else .2; return (X + cos(a) * q * R * (1 + .25 * n), Y + sin(a) * q * R * .85 * (1 + .25 * n), H * v ** 1.02 + .14 * n * mid)
        m.mesh(h, 48, 20, 'snowlime', uv=(2, 1)); P = [h(i / 48, 1) for i in range(48)]; [m.face([P[i], P[(i + 1) % 48], (X, Y, H * 1.02)], '#eef1f5') for i in range(48)]
    peak(-.86, .1, .62, .7, 7); peak(.84, -.06, .6, .64, 13)
    for i in range(26): a = 3.3 + i * .125; r = 1.12 + .12 * rnd(i); cedar(m, cos(a) * r * 1.2, sin(a) * r * .8, 0, .17 + .06 * rnd(i, 1), i) if i % 3 == 0 else m.bush(cos(a) * r * 1.2, sin(a) * r * .8, 0, .04, 'maquis', i, sq=.6)
    m.smooth = 50; return m, 1024

def hermon():
    """Mount Hermon, broad and white above three countries, with a shrine near its top"""
    m = Model('hermon')
    def f(u, v):
        a = u * 2 * pi; t = 1 - v; q = .2 + .8 * t ** 1.1; n = fbm(cos(a) * q * 2.2 + 8, sin(a) * q * 2.2, v * .5, 23, 5); g = 1 - abs(2 * abs(noise3(cos(a) * 2.8, sin(a) * 2.8, v * .5, 9)) - .35) * 1.3; mid = sin(min(1, v * 1.05) * pi) ** .7 if v < .95 else .3; rr = q * (1 + .2 * n * min(1, v * 4 + .25) + .08 * g * mid); return (cos(a) * rr * 1.35, sin(a) * rr * .82, .84 * v ** .95 + .17 * n * mid)
    m.mesh(f, 88, 32, 'snowbroad', uv=(2, 1)); P = [f(i / 88, 1) for i in range(88)]; [m.face([P[i], P[(i + 1) % 88], (0, 0, .86)], '#eef1f5') for i in range(88)]
    m.lathe(0, 0, .85, [(.1, 0), (.1, .035), (.088, .035), (.088, .0)], 18, 'limesmall', k=.2); m.box(0, 0, .86, .05, .05, .07, 'lime', k=.2)
    for i in range(24): a = 3.3 + i * .13; r = 1.12 + .1 * rnd(i); m.tree(cos(a) * r * 1.3, sin(a) * r * .82, 0, .15 + .05 * rnd(i, 1), ['olive', 'leafdark'][i % 2], i)
    m.smooth = 50; return m, 1024

def barouk():
    """a village of the Chouf in the time of Fakhr al-Din: stone houses with red roofs stepping down a green hillside, and a small palace at the top"""
    m = Model('barouk'); D = [.62, .4, .16, -.1, -.36, -.6]; Z = [.42, .34, .26, .17, .09, 0]
    for i, (y, z) in enumerate(zip(D, Z)):
        if z: w = 1.7 - .16 * (5 - i) * .6; m.box(0, y + .1, 0, w, .28 + (.18 if i == 0 else .06), z, 'cliff', 'maquis', k=.4); m.box(0, y - .04 - (.09 if i == 0 else .03), 0, w, .02, z + .012, 'limesmall', k=.3)
    k = 0
    for i, (y, z) in enumerate(list(zip(D, Z))[1:]):
        n = 4 + i % 2
        for j in range(n):
            x = (-(n - 1) / 2 + j) * (1.36 / n) + .05 * (rnd(k) - .5); k += 1
            if rnd(k, 3) < .16: m.tree(x, y + .06, z, .24, 'olive', k); continue
            redhouse(m, x, y + .06, z, .17 + .05 * rnd(k, 1), .14, [.17, .12, .2][k % 3], (rnd(k, 2) - .5) * .24, ['limesmall', 'limewash', 'ochrewash'][k % 3], k)
    m.box(0, .66, .42, .72, .3, .2, 'limesmall', k=.3); roof(m, 0, .66, .62, .72, .3, .1, 'redtile', 'limesmall', over=.02, hip=.13)
    with m.at(0, .5, .42): m.slab(rect(-.34, 0, .34, .2), [arch(.07, .09, .14, 6, .012, -.27 + i * .09) for i in range(7)], .02, 'limewash', k=.2, back='#3a4f6f')
    for i in range(10): m.cypress([-.5, .5, -.62, .62, -.78, .8, -.86, .86, -.9, .9][i], [.66, .66, .56, .54, .2, .2, -.1, -.1, -.4, -.4][i], [.41, .41, .0, .0, 0, 0, 0, 0, 0, 0][i], .28, i)
    for i in range(6): person(m, -.4 + i * .17, -.66, 0, i, .07, i)
    return m, 1024

def anjar():
    """Anjar: a palace town of slender arches, two storeys high, that flowered for forty years beside its spring"""
    m = Model('anjar'); m.box(0, 0, 0, 1.6, 1.3, .03, 'roman', 'limesmall', k=.4, bev=.006); n = 7; L = 1.2
    for y, tiers in ((.34, 2), (-.06, 2)):
        with m.at(0, y, .03):
            hh = .27
            for i in range(n + 1): x = -L / 2 + L * i / n; column(m, x, .03, 0, hh, .015, 'roman', 'leaf') if i % 2 else m.box(x, .03, 0, .05, .06, hh, 'roman', k=.2)
            H = [rarch(L / n * .72, .0, 8, -.001, -L / 2 + L / n * (i + .5)) for i in range(n)]
            with m.at(0, 0, hh): m.slab(rect(-L / 2 - .025, 0, L / 2 + .025, .12), [[(p, max(q, .0)) for p, q in h] for h in H], .06, 'roman', k=.24)
            m.box(0, .03, hh + .12, L + .08, .075, .014, 'limewash', k=.2); w = L / (n * 2)
            keep = [i for i in range(n * 2) if y > 0 or i not in (4, 5, 6, 11, 12, 13)]
            for i in keep:
                x = -L / 2 + w * (i + .5)
                with m.at(x, .012, hh + .134): m.slab(rect(-w / 2, 0, w / 2, .15), [rarch(w * .66, .085, 6, .0)], .036, 'roman', k=.24)
    for q in (-1, 1): m.box(q * .7, .14, .03, .05, .5, .2 + .1 * (q > 0), 'roman', k=.3); 
    for i in range(4):  # tetrapylon
        x, y = -.5 + (i % 2) * .22, -.5 + (i // 2) * .22; m.box(x, y, .03, .09, .09, .05, 'limesmall', k=.2); [column(m, x + a * .025, y + b * .025, .08, .24, .0105, 'roman', 'leaf', False, 9) for a in (-1, 1) for b in (-1, 1)]; m.box(x, y, .32, .1, .1, .03, 'roman', k=.2)
    for i in range(6): m.box(.1 + (i % 3) * .16, -.52 + (i // 3) * .17, .03, .14, .015, .05, 'limesmall', k=.2); m.box(.03 + (i % 3) * .16, -.45 + (i // 3) * .17, .03, .015, .14, .06, 'limesmall', k=.2)
    for i in range(6): person(m, -.2 + i * .13, -.26, .03, i, .07, i); 
    for i in range(8): m.cypress(-.9 if i % 2 else .9, -.5 + i * .16, 0, .36 + .08 * rnd(i), i)
    return m, 1024

def baalbek():
    """Baalbek: six columns still standing of the largest temple Rome ever raised, on blocks no one has moved since, with the temple of Bacchus below"""
    m = Model('baalbek'); m.box(-.06, .36, 0, 1.7, .72, .19, 'roman', 'limesmall', k=.55, bev=.008)
    for i in range(3): m.box(-.93, .15 + i * .24, 0, .06, .235, .13, 'limesmall', k=.6)
    for i in range(6): column(m, -.62 + i * .155, .08, .19, .84, .044, 'roman', 'leaf', seg=16)
    for g, hh, d in ((1.03, .055, .1), (1.085, .045, .125), (1.13, .03, .15)): m.box(-.2325, .08, g, .92 + (d - .1), d, hh, ['roman', 'limesmall', 'roman'][int((g - 1) * 20) % 3], k=.3)
    for i in range(12): m.box(-.62 + i * .0705, .012, 1.095, .018, .02, .03, 'limewash', k=.1)
    for i in range(9): x, y = -.72 + (i % 5) * .34, .42 + (i // 5) * .2; m.lathe(x, y, .19, [(.052, 0), (.046, [.1, .04, .16, .06][i % 4]), (0, [.1, .04, .16, .06][i % 4])], 13, 'roman', k=.2)
    for i in range(4): x = .36 + i * .1; m.tube([(x, .3 + .1 * (i % 2), .23), (x + .07, .36 + .1 * (i % 2), .23)], .043, 'roman', 13, k=.2)
    with m.at(.26, -.46, 0, -pi / 2): temple(m, 0, 0, 0, .54, .96, .46, 6, 9, 'roman', 'leaf', 'limesmall', base=.13, cella=.6, steps=8)
    for i in range(9): person(m, [-.5, -.42, -.2, .0, -.6, -.7, -.3, .5, .7][i], [-.3, -.46, -.2, -.1, -.6, -.4, -.7, -.86, -.84][i], 0, i, .075, i)
    for i in range(6): m.tree(-.86 + i * .06, -.74 + .08 * (i % 2), 0, .22 + .05 * rnd(i), ['leaf', 'olive'][i % 2], i)
    with m.at(-.78, -.12, 0, .35): m.box(0, 0, 0, .42, .11, .1, 'limesmall', k=.6)  # the stone left in the quarry
    return m, 1024

def qadesh():
    """Qadesh: the walled hill between two arms of the Orontes where Ramesses and the Hittites fought with chariots"""
    m = Model('qadesh'); m.prism(oval(1.02, .82, 26, 0, 0, 0, .06, 3), 0, .014, 'maquis', 'spring', k=.4); m.hill(0, 0, .82, .26, 'maquis', 31, 40, 7, .75, .09, .74); T = .25; W = oval(.6, .54, 12, .13)
    with m.at(0, 0, T - .02): seawall(m, W, .15, .06, 'mudpale', towers=list(range(0, 12, 2)), tw=.12, th=1.5)
    m.box(0, .12, T, .34, .28, .24, 'mudpale', 'roofclay', k=.3); crown(m, 0, .12, T + .24, .34, .28, 'mudpale', .06, .045, .022); m.box(0, .12, T + .19, .35, .29, .03, 'frieze', k=.2)
    for i in range(12): a = i * .55; towerhouse(m, cos(a) * .42, sin(a) * .36, T, .13, .11, .13 + .05 * rnd(i), ['ochrewash', 'mudpale', 'limewash'][i % 3], a, i, 2, ['crimson', None][i % 2])
    m.box(0, -.72, .0, .13, .34, .05, 'cedar', k=.2)
    for i in range(3):  # chariots
        with m.at(-.5 + i * .42, -.86 - .06 * (i % 2), 0, .1 * i, 1.25): [m.tube([(cos(a) * .035 - .03, q * .034, .035 + sin(a) * .035) for a in [j * pi / 6 for j in range(13)]], .004, 'cedar', 4) for q in (-1, 1)]; m.box(-.03, 0, .036, .05, .05, .03, 'gold', k=.1); person(m, -.03, 0, .04, i, .08, 1.57); m.tube([(0, 0, .04), (.09, 0, .055)], .004, 'cedar', 4); [(m.tube([(.05, q * .018, .052), (.105, q * .018, .056)], .014, ['#6e4a36', '#e6dccb', '#3a2c26'][i], 7), m.tube([(.105, q * .018, .06), (.125, q * .018, .085), (.145, q * .018, .078)], .008, ['#6e4a36', '#e6dccb', '#3a2c26'][i], 6, r1=.005), [m.tube([(a, q * .018 + s * .007, .046), (a, q * .018 + s * .007, 0)], .003, '#3a2c26', 4) for a in (.055, .1) for s in (-1, 1)]) for q in (-1, 1)]
    return m, 1024

# ---------- the working country ----------
def terraces():
    """vines on stone terraces, cut into the hill by hand and never let go"""
    m = Model('terraces'); n = 5
    for i in range(n):
        z = (i) * .075; y = -.42 + i * .22; w = 1.5 - i * .14; b = lambda x: .05 * cos(x * 2.4)
        if i: m.box(0, y + .11 + (.0), 0, w, .26, z, 'cliff', 'redearth', k=.4); m.box(0, y - .02, 0, w, .022, z + .02, 'limesmall', k=.25)
        else: m.box(0, y + .06, 0, w, .26, .012, 'redearth', k=.4)
        for r in range(2):
            for j in range(int(w / .1)): x = -w / 2 + .07 + j * .1; Y = y + .05 + r * .1; m.tube([(x, Y, z + .01), (x, Y, z + .06)], .006, 'cedar', 4); m.bush(x, Y, z + .045, .034, 'vine', i * 7 + j + r, seg=6, sq=.7); m.bush(x + .01, Y - .026, z + .045, .009, '#5c1f6e', j, seg=5, sq=1.4) if (i + j) % 2 else None
    redhouse(m, .3, .68, .3, .22, .16, .18, 0, 'limesmall', 1); m.box(.3, .68, 0, .36, .26, .3, 'cliff', 'maquis', k=.3); m.cypress(.52, .7, .28, .3, 1); olive(m, .06, .68, .28, .24, 2); m.box(.05, .68, 0, .3, .2, .29, 'cliff', 'maquis', k=.3)
    for i in range(5): person(m, -.5 + i * .26, -.42 + .22 * (i % 3) - .0, .075 * (i % 3) + .01, i, .075, i)
    return m, 1024

def press():
    """the olive harvest: old silver trees, a millstone turned by a donkey and jars of new oil"""
    m = Model('press')
    for i in range(12): olive(m, -.7 + (i % 6) * .28 + .05 * rnd(i), .3 + (i // 6) * .27 + .05 * rnd(i, 1), 0, .3 + .06 * rnd(i, 2), i)
    m.lathe(-.2, -.2, 0, [(.17, 0), (.17, .05), (.15, .06), (.15, .045), (0, .045)], 20, 'limesmall', k=.2); m.tube([(-.24, -.25, .115), (-.29, -.29, .115)], .066, 'lime', 14, k=.2); m.tube([(-.2, -.2, .05), (-.2, -.2, .19)], .012, 'cedar', 6); m.tube([(-.2, -.2, .12), (-.44, -.41, .11)], .008, 'cedar', 5)
    with m.at(-.46, -.38, 0, -.8, 1.7): goat(m, 0, 0, 0, 0, '#7d7168')
    m.box(.38, -.12, 0, .4, .28, .19, 'limewash', 'roofclay', k=.25); m.box(.38, -.29, .17, .44, .14, .01, 'purple', k=.16); [m.tube([(.2 + i * .36, -.35, 0), (.2 + i * .36, -.35, .17)], .008, 'cedar', 5) for i in range(2)]
    for i in range(14): jar(m, .18 + (i % 7) * .06, -.42 - (i // 7) * .06, 0, .06)
    for i in range(6): x = -.6 + i * .2; m.lathe(x, .1, 0, [(.034, 0), (.044, .034), (.04, .034), (0, .03)], 9, 'cedarpale', k=.1); m.bush(x, .1, .022, .03, '#4a4a2a', i, seg=6); person(m, x + .07, .12, 0, i, .085, i)
    return m, 1024

def threshing():
    """the wheat of the Bekaa, that fed Rome's armies: gold stubble, stooks and a threshing floor"""
    m = Model('threshing'); field(m, -.36, .26, .9, .62, 'wheat', 'wheat', 11, .024, 3, sq=1.2); field(m, .52, .34, .5, .46, 'vine', 'vine', 5, .026, 5)
    m.lathe(.28, -.36, 0, [(.26, 0), (.26, .014), (0, .015)], 26, 'limesmall', k=.3); m.lathe(.28, -.36, .013, [(.21, 0), (.1, .03), (0, .034)], 18, 'wheat', k=.2)
    for i in range(9): x, y = -.72 + (i % 5) * .15, -.24 - (i // 5) * .16; m.lathe(x, y, 0, [(.032, 0), (.018, .05), (.034, .095), (0, .1)], 8, 'wheat', k=.1)
    with m.at(.2, -.3, .03, .6, 1.7): goat(m, 0, 0, 0, 0, '#a8764a')
    for i in range(7): person(m, [-.6, -.3, 0, .36, .4, .1, -.4][i], [-.12, -.14, -.12, -.44, -.26, -.5, -.5][i], .015, i, .085, i)
    return m, 1024

def snowcarriers():
    """snow from the mountain, packed in straw and carried down by mule to cool the wine of the coast"""
    m = Model('snowcarriers'); m.hill(-.2, .3, .5, .3, 'snow', 5, 28, 8, .8, .14); m.lathe(.42, .22, 0, [(.2, 0), (.2, .07), (.17, .07), (.17, .03), (0, .03)], 18, 'limesmall', k=.2); m.lathe(.42, .22, .03, [(.17, 0), (.1, .06), (0, .075)], 14, 'snow', k=.2)
    for i in range(4):
        with m.at(-.5 + i * .3, -.3 - .05 * (i % 2), 0, .1, 1.7): goat(m, 0, 0, 0, 0, ['#6e5a48', '#8a7a68', '#4a3a30', '#7d6a58'][i]); [m.box(0, q * .02, .03, .026, .016, .024, ['wheat', 'snow'][i % 2], k=.1) for q in (-1, 1)]
        person(m, -.42 + i * .3, -.4, 0, i, .085, 1.57)
    for i in range(3): person(m, [.2, .36, .0][i], [.02, -.02, -.04][i], 0, i, .085, i)
    for i in range(3): cedar(m, [-.8, .74, .86][i], [.1, .5, .16][i], 0, .5 - .06 * i, i + 31, i == 0)
    return m, 768

def ruin():
    """a Roman road station in the hills, two columns up and the rest lying in the grass"""
    m = Model('ruin'); m.box(0, .06, 0, .7, .5, .05, 'roman', 'limesmall', k=.35, bev=.006); [column(m, -.24 + (i % 4) * .16, -.1 + (i // 4) * .32, .05, [.36, .36, .1, .2, .07, .24, .14, .05][i], .024, 'roman', 'leaf') for i in range(8)]; m.box(-.16, -.1, .41, .22, .06, .04, 'roman', k=.2); m.tube([(.1, -.34, .026), (.34, -.4, .026)], .024, 'roman', 11, k=.2); m.tube([(-.34, -.36, .026), (-.2, -.42, .026)], .024, 'roman', 11, k=.2)
    for i in range(6): m.bush(cos(i) * .44, sin(i) * .36, 0, .05, 'maquis', i, sq=.6)
    return m, 512

def shrine():
    """a wayside shrine: a small stone room with a stepped crown, a pine and a jar of water for travellers"""
    m = Model('shrine'); m.box(0, .04, 0, .3, .3, .04, 'lime', k=.25); m.box(0, .06, .04, .2, .2, .2, 'limewash', 'roofclay', k=.2); m.box(0, .06, .22, .22, .22, .026, 'frieze', k=.16); crown(m, 0, .06, .246, .21, .21, 'limewash', .05, .045, .02); m.box(0, -.042, .04, .06, .01, .12, DARK); m.box(0, -.05, .16, .09, .016, .016, 'gold')
    for q in (-1, 1): m.box(q * .1, -.08, .04, .026, .026, .13, 'limewash', k=.1, taper=.7)
    pine(m, .24, .16, 0, .44, 2); jar(m, -.17, -.08, .0, .07); person(m, .1, -.2, 0, 1, .085); return m, 512

# ---------- what stands in every land ----------
def house1():
    """a flat-roofed coast house with a purple shade, a court wall and a fig tree"""
    m = Model('house1'); towerhouse(m, -.12, .1, 0, .34, .28, .32, 'limewash', 0, 1, 2, 'purple'); towerhouse(m, .18, .16, 0, .26, .24, .2, 'ochrewash', 0, 2, 1)
    for (x, y, w, d) in ((-.3, -.2, .02, .34), (.3, -.18, .02, .42), (-.17, -.37, .28, .02), (.2, -.37, .22, .02)): m.box(x, y, 0, w, d, .1, 'limewash', k=.2)
    m.tree(.18, -.18, 0, .3, 'vine', 2); [jar(m, -.24 + i * .05, -.12, 0, .07) for i in range(4)]; person(m, .02, -.3, 0, 0, .09); return m, 512

def house2():
    """a mountain house of cut stone with a red roof and a triple arch"""
    m = Model('house2'); redhouse(m, 0, .08, 0, .46, .36, .34, 0, 'limesmall', 1); m.box(.32, .1, 0, .2, .24, .14, 'limesmall', 'roofclay', k=.25); m.box(0, -.2, 0, .6, .2, .03, 'limesmall', k=.25); [m.tube([(-.24 + i * .16, -.27, .03), (-.24 + i * .16, -.27, .17)], .007, 'cedar', 5) for i in range(4)]; [m.tube([(-.29, q, .17), (.29, q, .17)], .006, 'cedar', 4) for q in (-.27, -.19, -.12)]; [m.tube([(-.24 + i * .16, -.29, .176), (-.24 + i * .16, -.1, .176)], .005, 'cedar', 4) for i in range(4)]; [m.bush(-.24 + i * .068, -.2 + .05 * (i % 2 * 2 - 1), .175, .046, 'vine', i, seg=7, sq=.32) for i in range(8)]; m.cypress(-.36, .14, 0, .44, 1); person(m, .1, -.34, 0, 4, .09); return m, 512

def castle1():
    """the citadel of a coast city: square towers with stepped battlements round a painted hall"""
    m = Model('castle1'); seawall(m, [(-.42, -.36), (.42, -.36), (.42, .4), (-.42, .4)], .22, .07, tw=.17, th=1.7); m.box(0, .02, 0, .8, .72, .03, 'limesmall', k=.3); m.box(0, .08, .03, .4, .36, .34, 'limewash', 'roofclay', k=.25); m.box(0, .08, .31, .42, .38, .045, 'frieze', k=.2); crown(m, 0, .08, .356, .41, .37, 'limewash', .06, .055, .024); m.box(.06, .12, .35, .2, .18, .15, 'limewash', 'roofclay', k=.2); crown(m, .06, .12, .5, .2, .18, 'limewash', .05, .04, .02)
    with m.at(0, -.41, 0): m.slab(rect(-.13, 0, .13, .3), [rarch(.12, .13, 8)], .06, 'lime', k=.25, back='cedar'); merlons(m, -.13, .13, .03, .3, 5, .036, .034, .05, 'limewash'); m.box(0, -.006, .225, .2, .014, .03, 'frieze', k=.12)
    for q in (-1, 1): column(m, q * .1, -.13, .03, .24, .016, cap='gold'); 
    m.tube([(.06, .12, .48), (.06, .12, .82)], .006, 'cedar', 5); m.both([(.06, .12, .81), (.24, .13, .79), (.22, .13, .69), (.06, .12, .68)], 'purple', .12); return m, 1024

def castle2():
    """a mountain fort on its rock, with a keep and one long stair"""
    m = Model('castle2'); m.hill(0, .04, .6, .26, 'cliff', 3, 34, 8, .8, .2, .6); T = .25; fortress(m, 0, .06, T, .6, .48, .18, 'roman', .07, [(-1, -1, .28), (1, -1, .28), (1, 1, .3), (-1, 1, .32)], roof='limesmall'); m.box(-.06, .1, T + .16, .24, .22, .22, 'lime', 'roofclay', k=.25, taper=.96); crown(m, -.06, .1, T + .38, .23, .21, 'lime', .06, .04, .02)
    with m.at(.06, -.2, T): m.slab(rect(-.06, 0, .06, .15), [arch(.06, .07, .11, 5)], .03, 'lime', k=.2, back=DARK)
    for i in range(7): m.box(.06 + .03 * i, -.26 - i * .04, max(0, T - .02 - i * .036) * .55, .1, .045, .035 + max(0, T - .02 - i * .036) * .45, 'limesmall', k=.2)
    for i in range(7): pine(m, cos(2.9 + i * .9) * .58, .04 + sin(2.9 + i * .9) * .56, 0, .2, i)
    return m, 1024

def town():
    """a harbour town: tall painted houses round a square with a well"""
    m = Model('town'); [towerhouse(m, cos(a) * r, sin(a) * r * .8, 0, .17 + .04 * rnd(i, 1), .15, .2 + .16 * rnd(i, 2), ['limewash', 'ochrewash', 'limewash', 'rosewash'][i % 4], a + pi / 2 + (rnd(i) - .5) * .3, i, 2 + (i % 2), ['purple', None, 'crimson', None, '#ece2cc'][i % 5]) for i, (a, r) in enumerate([(i * 2 * pi / 11 + .3, .5) for i in range(11)] + [(i * 2 * pi / 5, .24) for i in range(3)]) if not 4.3 < a % (2 * pi) < 5.1]
    m.lathe(.06, -.14, 0, [(.05, 0), (.05, .04), (.038, .04), (.038, .02), (0, .02)], 12, 'lime', k=.1); m.palm(-.1, -.2, 0, .34, 2, 9); [person(m, -.12 + i * .07, -.36 + .06 * rnd(i), 0, i, .07, i) for i in range(5)]; return m, 1024

def village():
    """a hill village: red roofs, a spring and a mulberry for the silkworms"""
    m = Model('village'); [redhouse(m, x, y, 0, .2 + .04 * rnd(i), .16, h, t, ['limesmall', 'limewash', 'ochrewash'][i % 3], i) for i, (x, y, h, t) in enumerate(((-.36, .2, .2, .2), (-.06, .3, .14, -.1), (.26, .22, .2, .15), (-.3, -.12, .13, .4), (.36, -.1, .18, -.3), (.04, .02, .2, 0)))]; [olive(m, x, y, 0, .22, i) for i, (x, y) in enumerate(((-.52, 0), (.52, .1), (.1, -.24), (-.14, .46)))]; m.cypress(.16, .4, 0, .34, 1); m.cypress(-.5, .36, 0, .3, 2); [person(m, -.1 + i * .1, -.26, 0, i, .075, i) for i in range(3)]; return m, 1024

def farm():
    """a small farm: vines, wheat and a stone hut"""
    m = Model('farm'); field(m, -.2, .1, .42, .5, 'wheat', 'wheat', 6, .022, 1, sq=1.2); field(m, .26, .1, .36, .5, 'vine', 'vine', 4, .03, 2); redhouse(m, .0, -.34, 0, .2, .15, .12, .05, 'limesmall', 1, False); olive(m, .24, -.3, 0, .24, 1); olive(m, -.26, -.32, 0, .22, 2); person(m, -.12, -.2, 0, 1, .085); return m, 768

def quarry():
    """a limestone quarry: steps cut in the hill, and blocks waiting on rollers"""
    m = Model('quarry')
    for i in range(4): m.box(-.045 * i, .1 + i * .1, 0, .96 - i * .12, .62 - i * .14, .08 + i * .1, 'cliff', 'limesmall', k=.4)
    for i in range(6): m.box(-.34 + (i % 3) * .24, -.36 - (i // 3) * .13, .02, .17, .09, .085, 'lime', k=.3); [m.tube([(-.4 + (i % 3) * .24 + q * .06, -.42 - (i // 3) * .13, .011), (-.4 + (i % 3) * .24 + q * .06, -.3 - (i // 3) * .13, .011)], .01, 'cedar', 6) for q in (0, 2)]
    m.tube([(.3, -.1, .08), (.38, -.02, .56)], .012, 'cedar', 6); m.tube([(.46, -.1, .08), (.38, -.02, .56)], .012, 'cedar', 6); m.tube([(.38, -.02, .56), (.38, -.06, .26)], .003, '#efe6d2', 3); m.box(.38, -.06, .19, .1, .08, .07, 'lime', k=.2)
    for i in range(6): person(m, [-.3, 0, .24, .36, -.2, .1][i], [-.12, -.13, -.3, -.24, .1, .12][i], [.08, .08, 0, 0, .19, .19][i] + .001, i, .08, i)
    return m, 768

def stall():
    """a quay-side stall: purple cloth, glass, jars and cedar chests under a striped shade"""
    m = Model('stall'); [m.tube([(a * .2, b * .13, 0), (a * .2, b * .13, .24 + .03 * b)], .009, 'cedar', 5) for a in (-1, 1) for b in (-1, 1)]; m.both([(-.24, -.18, .2), (.24, -.18, .2), (.24, .16, .275), (-.24, .16, .275)], 'sail', .3); m.box(0, -.06, 0, .38, .12, .09, 'cedar', k=.15); [m.lathe(-.15 + i * .06, -.06, .09, [(.012, 0), (.018, .016), (.007, .032), (.011, .045), (0, .044)], 8, ['#2f8fd0', '#1fb5a5', '#7a3fb0'][i % 3], k=.1) for i in range(3)]; m.tube([(.04, -.06, .105), (.16, -.06, .105)], .016, 'dyed', 8); m.tube([(.05, -.03, .125), (.15, -.03, .125)], .015, 'crimson', 8); [jar(m, -.2 + i * .06, -.2, 0, .075) for i in range(5)]; m.box(.2, -.22, 0, .1, .07, .06, 'cedarpale', k=.1); person(m, 0, .06, 0, 0, .1); person(m, .06, -.3, 0, 4, .1, pi); return m, 512
