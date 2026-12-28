"""Hattusa and the places of its gods: the city wall and tunnel, the carved rock, the sphinxes, the spring, the kings cut in stone."""
from parts import *

def court(m, x, y, z, w, d, h, turn=0, wash='mudpale', green=False, seed=0, storey=1.5):
    """a Hittite temple: rooms round an open court, a pillared porch at the back, great cut stones along the foot"""
    with m.at(x, y, z, turn):
        t = min(w, d) * .27
        for bx, by, bw, bd, bh in ((0, -d / 2 + t / 2, w, t, h), (-w / 2 + t / 2, 0, t, d - t * 1.02, h * .93), (w / 2 - t / 2, 0, t, d - t * 1.02, h * .96), (0, d / 2 - t * .62, w * .98, t * 1.22, h * storey)):
            m.box(bx, by, 0, bw * 1.02, bd * 1.02, h * .3, 'cut', k=.25); m.box(bx, by, h * .3 - .002, bw, bd, bh - h * .3, wash, 'roofmud', k=.3, taper=.99)
        m.box(0, 0, 0, w * .6, d * .6, .012, 'cutpale', k=.3)
        for i in range(4):
            a, b, hh = (w, d, h if i == 0 else h * storey) if i % 2 == 0 else (d, w, h * .94)
            with m.at(0, 0, 0, i * pi / 2): beams(m, -a * .48, a * .48, -b / 2 - .004, hh - .03, max(3, int(a / .036)), .006, .024); m.box(0, -b / 2 - .001, hh * .74, a * .99, .006, .011, 'trim', k=.12); [(m.box(-a * .4 + a * .8 * j / 5, -b / 2 - .001, hh * .48, .02, .008, .045, DARK, k=.1), m.box(-a * .4 + a * .8 * j / 5, -b / 2 - .002, hh * .48 + .045, .032, .012, .006, 'timber', k=.1)) for j in range(6) if i or abs(j - 2.5) > 1]
        merlons(m, -w / 2, w / 2, -d / 2 + .010, h - .003, max(3, int(w / .06)), .036, .016); merlons(m, -w * .48, w * .48, d / 2 - t * 1.2, h * storey - .003, max(3, int(w / .06)), .036, .016)
        gate(m, 0, -d / 2 - .03, 0, .10, .13, depth=.028)
        for i in range(4): X = -w * .19 + w * .38 * i / 3; m.box(X, d / 2 - t * 1.32, 0, .022, .022, h * .8, 'trim', k=.1); m.box(X, d / 2 - t * 1.32, h * .8, .036, .03, .014, 'gold', k=.1)
        m.box(0, d / 2 - t * 1.32, h * .8 + .014, w * .44, .034, .016, 'timber', k=.1)
        if green: m.box(0, -d * .05, .012, .06, .06, .055, 'green', k=.15, bev=.006)

def hattusa():
    """Hattusa from the south: the paved bank of Yerkapı with its tunnel and stairs, the ring of walls, the temple quarter and the citadel on its crag"""
    m = Model('hattusa'); m.hill(0, .08, 1.22, .22, 'crag', 4, 56, 7, .75, .10, .80); T = .205
    m.prism(oval(.96, .92, 40, 0, 0, .1, .02, 2), T - .01, .012, 'dry', k=.5)
    # Yerkapı: a bank of paving stones, wide at the foot
    B = [(-.94, -1.38, 0), (.94, -1.38, 0), (.66, -.80, .36), (-.66, -.80, .36)]; F = [(-.56, -.44, .36), (.56, -.44, .36)]
    m.face(B, 'cutpale', k=.32); m.face([B[3], B[2], F[1], F[0]], 'dry', k=.4)
    m.face([B[1], (.92, -.30, .10), F[1], B[2]], 'cutpale', k=.32); m.face([(-.92, -.30, .10), B[0], B[3], F[0]], 'cutpale', k=.32)
    slope = lambda t: (-1.38 + .58 * t, .36 * t)
    for i in range(1, 6): t = i / 6; w = .94 - .28 * t; yy, zz = slope(t); m.box(0, yy, zz, w * 2 * .99, .008, .006, '#8c949a', k=.3)
    for q in (-1, 1):  # the two stairs
        for i in range(15): t = (i + .3) / 15; yy, zz = slope(t); m.box(q * (.62 - .10 * t), yy - .008, max(0, zz - .012), .12, .044, .040, 'cut', k=.2)
    with m.at(0, -1.42, 0): m.slab([(-.10, 0), (.10, 0), (.085, .125), (.04, .165), (-.04, .165), (-.085, .125)], [[(-.044, 0), (-.034, .075), (0, .122), (.034, .075), (.044, 0)]], .16, 'cyclopsmall', k=.2, back=DARK)
    # the wall, high on the bank and running down to the gates
    Z = .345; wall(m, -.60, -.66, .60, -.66, .19, .07, .34, Z)
    for x in (-.60, -.36, .36, .60): tower(m, x, -.685, .15, .30, .13, z=Z)
    for q in (-1, 1): tower(m, q * .115, -.69, .125, .33, .14, z=Z)
    gate(m, 0, -.74, Z + .005, .095, .15, depth=.05); [sphinx(m, q * .062, -.758, Z + .002, .62) for q in (-1, 1)]; [m.box(0, -.66, Z + .20 + .018 * i, .11 - .02 * i, .07, .02, 'mudpale', 'roofmud', k=.2) for i in range(1)]
    ring = [(-.60, -.64), (-.92, -.30), (-1.0, .10), (-.90, .48), (-.62, .80), (-.22, .97), (.22, .97), (.62, .80), (.90, .48), (1.0, .10), (.92, -.30), (.60, -.64)]
    for i, (a, b) in enumerate(zip(ring, ring[1:])):
        wall(m, *a, *b, .17, .06, .36, T - .03, step=.056)
        if 0 < i: tower(m, *a, .12, .26, z=T - .035, turn=math.atan2(a[1] - .1, a[0]) + pi / 2)
    for q, beastly in ((-1, lion), (1, None)):  # the Lion Gate in the west, the King's Gate in the east
        with m.at(q * 1.0, -.08, T - .05, q * 1.36):
            tower(m, -.10, -.02, .11, .30, .13); tower(m, .10, -.02, .11, .30, .13); gate(m, 0, -.09, 0, .085, .15, depth=.05)
            if beastly: [lion(m, s * .066, -.10, 0, .50) for s in (-1, 1)]
            else: god(m, .078, -.092, .02, .13, 'relief', face=-1, arm='mace')
    # temples of the upper city, each turned a little its own way
    for i, (x, y, w, d, h, t) in enumerate(((-.62, .12, .32, .28, .13, .2), (.60, -.02, .30, .28, .12, -.25), (-.20, -.14, .34, .28, .13, .05), (.26, -.18, .26, .24, .11, -.1), (-.58, .52, .26, .24, .11, .5), (.66, .42, .26, .24, .11, -.5))): court(m, x, y, T, w, d, h, t, green=i == 2, seed=i)
    # the citadel on its rock
    m.hill(.04, .48, .44, .30, 'crag', 9, 40, 8, .55, .16, .66, z=T - .02); C = T + .27
    for a, b in zip([(-.22, .28), (.30, .28), (.34, .62), (.02, .74), (-.26, .62)], [(.30, .28), (.34, .62), (.02, .74), (-.26, .62), (-.22, .28)]): wall(m, *a, *b, .12, .05, .4, C, step=.05); tower(m, *a, .10, .19, z=C)
    court(m, .04, .50, C, .32, .26, .20, 0, 'mudpale', storey=1.45); house(m, -.14, .40, C, .12, .11, .13, 0, seed=1, ladder=False); house(m, .22, .40, C, .10, .10, .12, 0, 'mudpale', 2, ladder=False)
    m.tube([(.04, .60, C + .28), (.04, .60, C + .52)], .006, 'timber', 5); m.both([(.045, .60, C + .51), (.21, .61, C + .49), (.19, .61, C + .41), (.045, .60, C + .40)], 'kilim', .16)
    for i in range(16):
        a = .5 + i * .385; r = .30 + .5 * rnd(i, 4); x, y = cos(a) * r * 1.0, .1 + sin(a) * r * .9
        if math.hypot(x - .04, y - .48) > .46 and y > -.32 and min(math.hypot(x - p, y - q) for p, q in ((-.62, .12), (.60, -.02), (-.20, -.14), (.26, -.18), (-.58, .52), (.66, .42))) > .24: house(m, x, y, T, .10, .09, .07, a, 'mudwash', i, ladder=False)
    for i in range(9): person(m, [-.02, .05, .12, -.3, .3, -.44, .5, 0, -.12][i], [-1.5, -1.52, -1.49, -1.5, -1.51, -.33, -.30, -.30, -.36][i], [0, 0, 0, 0, 0, T, T, T, T][i], i, .07, i)
    for i in range(12): a = 3.4 + i * .23 if i < 5 else .1 + (i - 5) * .45; r = 1.24 + .05 * rnd(i); (pine if i % 3 else oak)(m, cos(a) * r, .08 + sin(a) * r * .98, 0, .20 + .07 * rnd(i, 2), i) if abs(cos(a)) > .72 or sin(a) > 0 else None
    return m, 1536

def liongate():
    """the Lion Gate of Hattusa close to: two great leaning stones, a lion growing out of each, and towers of mud brick on fitted rock"""
    m = Model('liongate'); m.hill(0, .06, .98, .07, 'crag', 3, 44, 4, .7, .1, .84); T = .062
    for q in (-1, 1): tower(m, q * .36, .10, .36, .74, .40, .34, T); wall(m, q * .54, .16, q * .92, .22, .44, .13, .42, T - .02)
    tower(m, 0, .20, .40, .56, .16, .02, T + .30, win=False, wash='mudpale'); m.box(0, .20, T, .37, .10, .34, DARK, k=.2)
    gate(m, 0, -.12, T, .25, .37, depth=.12, room=1.62, leaves=True)
    for q in (-1, 1): lion(m, q * .165, -.15, T, 1.18)
    m.box(0, -.34, 0, .34, .34, T + .014, 'cutpale', k=.3); [m.box(0, -.54 - i * .05, 0, .32, .055, T * (1 - (i + 1) / 4), 'cut', k=.2) for i in range(3)]
    for i, (x, y) in enumerate(((-.05, -.36), (.06, -.4), (-.36, -.42), (.42, -.36), (.0, -.74), (.12, -.76))): person(m, x, y, T + .015 if y > -.5 and abs(x) < .16 else T * (y > -.72), i, .10, i * 1.3)
    for q in (-1, 1): m.tube([(q * .26, -.30, T), (q * .26, -.30, T + .42)], .007, 'timber', 5); m.box(q * .26, -.297, T + .24, .065, .006, .17, 'kilim' if q < 0 else 'kilimblue', k=.14)
    for i in range(7): boulder(m, cos(3.5 + i * .95) * .88, .06 + sin(3.5 + i * .95) * .84, 0, .05 + .04 * rnd(i), 'crag', i)
    donkey(m, .26, -.62, T, 2.6, 1.25, 'kilim'); pine(m, -.78, .52, .02, .42, 1); pine(m, .80, .50, .02, .36, 2); pine(m, -.6, .66, .02, .34, 4)
    return m, 1024

def yazilikaya():
    """Yazılıkaya: a room without a roof between cliffs, where two lines of gods walk towards each other and meet at the back wall"""
    m = Model('yazilikaya'); m.hill(0, .1, 1.08, .06, 'crag', 5, 44, 4, .7, .1, .86); T = .055; m.prism(oval(.40, .56, 20, 0, 0, -.06, .03), T - .004, .010, 'cutpale', k=.3)
    def cliff(P, h, seed, back, end):  # a standing rock face following P, leaning back, broken along the top
        n = len(P) - 1
        def f(u, v):
            i = min(n - 1, int(u * n)); t = u * n - i; x = P[i][0] + (P[i + 1][0] - P[i][0]) * t; y = P[i][1] + (P[i + 1][1] - P[i][1]) * t; dx, dy = P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]; L = math.hypot(dx, dy); nx, ny = -dy / L * back, dx / L * back; low = min(1, .5 + 9 * min(u, 1 - u)) if end is None else min(1, .02 + 5 * (u if end == 0 else 1 - u)) ** .6
            H = h * (.80 + .34 * noise3(u * 4.5, seed, .2) + .14 * sin(u * 23 + seed)) * low; w = v * 1.6; N = fbm(x * 2.4 + seed, y * 2.4, v, seed, 4); flat = 1 if v < .42 else .3
            if w <= 1: o = .05 * w ** 2 + .035 * N * (1 - flat * .75) ; return (x + nx * o, y + ny * o, H * w)
            s = (w - 1) / .6; o = .05 + .40 * s; return (x + nx * o + .05 * N, y + ny * o + .05 * N, H * (1 - s ** 1.5 * 1.0) + .05 * N * (1 - s))
        m.mesh(f, 14 * n, 20, 'crag', k=.5)
    L = [(-.52, -.66), (-.44, -.22), (-.36, .16), (-.17, .46)]; R = [(.17, .46), (.38, .14), (.47, -.24), (.56, -.70)]
    cliff(L, .60, 3, 1, 0); cliff(R, .54, 8, 1, 1); cliff([(-.21, .42), (0, .54), (.21, .42)], .70, 5, 1, None)
    # the gods on the left, the goddesses on the right, larger as they near the middle
    for i in range(9): t = i / 8.6; a, b = ((-.505, -.57), (-.425, -.20)) if t < .5 else ((-.425, -.20), (-.335, .18)); s = t * 2 % 1; x, y = a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s; god(m, x + .020, y, T + .055, .20 + .05 * t, 'relief', math.atan2(b[1] - a[1], b[0] - a[0]), 1, seed=i, arm='mace' if i % 2 else 'sign')
    for i in range(8): t = i / 7.6; a, b = ((.525, -.58), (.455, -.22)) if t < .5 else ((.455, -.22), (.355, .16)); s = t * 2 % 1; x, y = a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s; god(m, x - .020, y, T + .055, .20 + .05 * t, 'relief', math.atan2(b[1] - a[1], b[0] - a[0]) + pi, -1, robe=True, seed=i, arm='sign')
    god(m, -.085, .455, T + .10, .37, 'relief', .42, 1, arm='mace'); god(m, .085, .455, T + .10, .36, 'relief', -.42, -1, robe=True, arm='sign'); sundisc(m, 0, .475, T + .50, .26)
    for q in (-1, 1): m.lathe(q * .06, .36, T, [(.03, 0), (.026, .05), (.036, .06), (.036, .075), (.022, .07), (0, .068)], 12, 'cut', k=.1); m.lathe(q * .06, .36, T + .07, [(.018, 0), (.012, .022), (0, .045)], 8, '#f2a53a', k=.1)
    m.box(0, .24, T + .004, .14, .08, .055, 'cut', k=.15); jar(m, -.03, .24, T + .06, .05); jar(m, .03, .245, T + .06, .045, 'gold')
    for i, (x, y) in enumerate(((-.08, .06), (.06, .10), (.0, -.12), (.16, -.06), (-.18, -.10), (.02, -.40), (-.12, -.44), (.18, -.42))): person(m, x, y, T + .005, i, .095, pi if y > -.2 else i)
    house(m, -.24, -.84, .01, .26, .16, .13, .1, 'mudpale', 3, porch=True); house(m, .28, -.86, .01, .24, .15, .12, -.12, 'mudwash', 4); gate(m, .02, -.88, .01, .11, .15, depth=.05)
    for i in range(12): a = .1 + i * .27; pine(m, cos(a) * .97, .12 + sin(a) * .92, .0, .28 + .12 * rnd(i), i) if abs(cos(a)) > .1 else None
    return m, 1536

def alaca():
    """Alaca Höyük: the sphinx gate in a wall of carved stones, and the bronze sun standards from the royal graves"""
    m = Model('alaca'); m.hill(0, .16, .98, .10, 'dry', 6, 44, 5, .7, .06, .84); T = .09
    for q in (-1, 1):
        wall(m, q * .22, -.12, q * .84, -.10, .34, .11, .50, T - .03, foot='cut'); tower(m, q * .30, -.14, .22, .50, .22, .42, T - .02, foot='cut'); tower(m, q * .84, -.06, .17, .40, z=T - .03, foot='cut')
        for i in range(5): god(m, q * (.44 + i * .066), -.158, T + .012, .105, 'relief', 0, -q, i % 2 == 1, i, 'sign' if i % 2 else 'mace')
        m.box(q * .57, -.166, T + .12, .36, .018, .012, 'cutpale', k=.2); sphinx(m, q * .115, -.24, T, 1.12)
        wall(m, q * .84, -.02, q * .62, .72, .26, .09, .45, T - .03)
    wall(m, -.62, .72, .62, .72, .26, .09, .45, T - .03); gate(m, 0, -.20, T, .15, .27, depth=.09, room=1.4); m.box(0, -.05, T + .27, .28, .16, .12, 'mudpale', 'roofmud', k=.25); merlons(m, -.14, .14, -.12, T + .388, 4, .04, .018)
    m.box(0, -.42, 0, .24, .36, T + .018, 'cutpale', k=.3); court(m, 0, .34, T, .50, .42, .17, 0)
    for i, (x, y) in enumerate(((-.46, .20), (.48, .22), (-.42, .50), (.44, .52), (-.24, .06), (.26, .05))): house(m, x, y, T, .15, .13, .10, i * .7, ['mudwash', 'mudpale'][i % 2], i)
    for q in (-1, 1):  # the sun standards: a ring of bronze filled with a net, with little birds and a stag
        with m.at(q * .30, -.56, .0):
            m.box(0, 0, 0, .10, .10, .07, 'cut', k=.15); m.tube([(0, 0, .07), (0, 0, .26)], .008, 'bronze', 6)
            with m.at(0, .006, .36, 0, 1, pi / 2):
                m.ring(0, 0, 0, .098, .012, .012, 24, 'gold', .1)
                for s in range(5):
                    e = -.066 + s * .033; c = (max(0, .098 ** 2 - e * e)) ** .5; m.tube([(e, -c, .006), (e, c, .006)], .004, 'gold', 5); m.tube([(-c, e, .006), (c, e, .006)], .004, 'gold', 5)
            for a in range(7): b = pi * (a + .5) / 7; m.tube([(cos(b) * .105, 0, .36 + sin(b) * .105), (cos(b) * .135, 0, .36 + sin(b) * .135)], .005, 'gold', 5); m.bush(cos(b) * .142, 0, .354 + sin(b) * .142, .012, 'gold', 1, seg=7)
    for i, (x, y) in enumerate(((-.05, -.44), (.06, -.50), (-.12, -.70), (.14, -.68), (.46, -.44), (-.5, -.46))): person(m, x, y, T + .019 if abs(x) < .13 and y > -.6 else T - .012, i, .095, i)
    ox(m, -.55, -.42, T - .01, .4, 1.4); [tuft(m, cos(i * .7 + .3) * .92, .16 + sin(i * .7 + .3) * .88, .0, .05, i) for i in range(9)]
    return m, 1024

def eflatun():
    """Eflatunpınar: the storm god and the sun goddess carved on a wall of great blocks, standing in the pool of their own spring"""
    m = Model('eflatun'); m.hill(0, .12, 1.06, .09, 'dry', 8, 44, 5, .75, .08, .86); T = .082
    P = [(-.62, -.62), (.62, -.62), (.62, .26), (-.62, .26)]; m.box(0, -.18, T - .03, 1.32, .96, .034, 'cut', k=.3); pool(m, P, T, 'cut', 'melt', .06, .055); W = T + .036
    y = .22; H = .72; m.box(0, y + .10, T, .76, .17, H * .93, 'cyclopsmall', k=.3)
    def block(x, z, w, h, d=.05): m.box(x, y - .002 * ((x * 7 + z * 11) % 3), T + z, w - .006, d, h - .006, 'carved', k=.2, bev=.004)
    for i in range(5): block(-.30 + i * .15, 0, .15, .19, .056)
    for i in range(5):  # mountain gods in scaled skirts, water running from three of them
        x = -.30 + i * .15; standing(m, x, y - .045, T + .03, .155, 'relief', hands='chest')
        if i in (1, 2, 3): [m.tube([(x + s * .022, y - .055, T + .10), (x + s * .024, y - .085, T + .085), (x + s * .025, y - .105, W)], .0055, '#e8fbfb', 5, k=.1) for s in (-1, 1)]
    for i in range(6): x = [-.32, -.225, -.055, .055, .225, .32][i]; pass
    for q in (-1, 1):
        block(q * .145, .19, .15, .27, .06); standing(m, q * .145, y - .05, T + .195, .235, 'relief', hat=q < 0)
        if q > 0: m.ring(q * .145, y - .05, T + .195 + .235 * .86, .012, .020, .010, 14, 'gold', .1)
        for r in range(2): block(q * .042 if r == 0 else q * .042, .19 + r * .135, .075, .135, .05); block(q * .265, .19 + r * .135, .085, .135, .05); [god(m, q * xx, y - .028, T + .20 + r * .135, .115, 'relief', 0, -q, arm='none') for xx in (.042, .265)]; 
        block(q * .345, .19, .065, .27, .05); god(m, q * .345, y - .028, T + .20, .22, 'relief', 0, -q, arm='none')
        block(q * .165, .46, .33, .10, .06); sundisc(m, q * .165, y - .036, T + .515, .29)
    block(0, .56, .76, .15, .075); sundisc(m, 0, y - .048, T + .645, .70); m.box(0, y + .06, T + H - .008, .78, .20, .03, 'cut', k=.2)
    for q in (-1, 1): m.box(q * .50, .245, T + .04, .13, .05, .17, 'carved', k=.2); standing(m, q * .50, .21, T + .05, .14, 'relief', hat=False)
    m.box(.0, -.60, T + .05, .22, .10, .05, 'cut', k=.2); lion(m, -.36, .60, T, 1.0, .5); lion(m, -.18, .64, T, 1.0, .5)
    for i, (x, yy) in enumerate(((-.03, -.72), (.06, -.74), (-.2, -.73), (.28, -.71), (.75, -.1), (-.74, -.06), (.74, .1))): person(m, x, yy, T - .012, i, .095, pi if i < 4 else i)
    for i in range(5): m.bush([-.5, -.42, .5, .44, -.54][i], [-.5, -.54, -.52, -.46, -.2][i], W, .022, 'oak', i, sq=.25)
    for i in range(10): a = -.35 + i * .43; r = .93; poplar(m, cos(a) * r, .12 + sin(a) * r * .95, .02, .42 + .12 * rnd(i), i) if not 3.9 < a % 6.28 < 5.6 else None
    for i in range(12): tuft(m, cos(i * .55) * 1.0, .12 + sin(i * .55) * .98, 0, .045, i)
    return m, 1024

def ivriz():
    """İvriz: a king small at his prayers before a giant of a god, who holds grapes and grain, carved on a cliff above a loud stream"""
    m = Model('ivriz'); H = 1.05
    def f(u, v):
        x = -1.0 + 2.0 * u; n = fbm(x * 1.7, v * 1.6, 2, 21, 5); mid = max(0, 1 - (abs(x + .02) / .46) ** 4); face = mid * max(0, 1 - (abs(v - .42) / .40) ** 6); top = H * (.80 + .22 * noise3(x * 2.1, 1, 8) + .2 * cos(x * 1.6))
        y = .20 + .30 * (x ** 2) * (1 if x > 0 else .8) * -1 + .22 * v ** 1.3 + .15 * n * (1 - face * .93) + .03 * sin(v * 22 + n * 5) * (1 - face); return (x, y * (1 - face) + .20 * face, v * top)
    m.mesh(f, 84, 48, 'cragwarm', k=.55); E = [f(i / 84, 1) for i in range(85)]
    for i in range(84): a, b = E[i], E[i + 1]; m.face([a, b, (b[0] * .94, .98, b[2] * .55), (a[0] * .94, .98, a[2] * .55)], 'dry', k=.4); m.face([(a[0] * .94, .98, a[2] * .55), (b[0] * .94, .98, b[2] * .55), (b[0] * .94, 1.12, 0), (a[0] * .94, 1.12, 0)], 'cragwarm', k=.4)
    for q in (0, 84): a = E[q]; m.both([f(q / 84, j / 8) for j in range(9)] + [(a[0] * .94, .98, a[2] * .55), (a[0] * .94, 1.12, 0)], 'cragwarm', .4)
    with m.at(-.10, .20, .15): god(m, 0, 0, 0, .68, 'relief', 0, 1, arm='none')
    for i in range(16): m.bush(.075 + .035 * cos(i * 2.4) * (1 - i / 22), .172, .60 - .011 * i, .016, '#6d3a5c', i, seg=6)   # the bunch of grapes
    for i in range(4): X = -.225 - i * .010; m.tube([(X + .02, .178, .36), (X - .010 * i, .174, .56 + .02 * (i % 2))], .0032, 'wheat', 5); m.bush(X - .010 * i, .174, .57 + .02 * (i % 2), .010, 'wheat', i, sq=1.9, seg=6)
    with m.at(.31, .195, .15): god(m, 0, 0, 0, .37, 'relief', 0, -1, robe=True, arm='none')
    m.box(.34, .185, .58, .16, .014, .055, 'cutpale', k=.1); [m.box(.28 + .02 * j, .176, .59 + .018 * r, .010, .006, .008, '#6f767c', k=.05) for j in range(7) for r in range(2)]
    R = lambda t: (-.95 + 1.9 * t, -.42 + .10 * sin(t * 7) - .12 * t); S = [(R(i / 14)[0], R(i / 14)[1] - .12) for i in range(15)] + [(R(i / 14)[0], R(i / 14)[1] + .12) for i in range(14, -1, -1)]; m.prism(S, 0, .012, 'earth', k=.3); m.water([(x, y * .995) for x, y in S], .018, 'melt')
    for i in range(22): t = i / 21; x, y = R(t); boulder(m, x, y + (.14 if i % 2 else -.14), 0, .035 + .03 * rnd(i), 'cragwarm', i); 
    for i in range(7): t = (i + .5) / 7; x, y = R(t); boulder(m, x, y + .05 * sin(i * 3), .0, .028, 'crag', i + 40); m.prism(oval(.05, .016, 9, 0, x + .03, y + .05 * sin(i * 3), .2, i), .016, .006, 'foam', k=.2)
    m.box(-.36, -.42, .045, .10, .34, .014, 'pale', k=.15); [m.box(-.36 + q * .045, -.42, .058, .008, .34, .02, 'timber', k=.1) for q in (-1, 1)]
    for i, (x, y) in enumerate(((-.06, -.12), (.10, -.14), (.24, -.10), (-.36, -.36), (-.30, -.70), (.36, -.76))): person(m, x, y, .06 if i == 3 else 0, i, .10, pi if i < 3 else i)
    for i in range(12): x = -.92 + i * .165; e = f(max(0, min(1, (x + 1) / 2)), 1); (oak if i % 2 else pine)(m, x, e[1] + .14, e[2] - .10, .17 + .07 * rnd(i), i)
    for i in range(6): poplar(m, [-.82, -.68, .60, .78, .90, -.94][i], [-.72, -.80, -.72, -.66, -.78, -.60][i], 0, .42 + .1 * rnd(i), i)
    return m, 1024
