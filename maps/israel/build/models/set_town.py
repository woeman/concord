"""What a player builds: two kinds of house, two citadels, a market stall; and the ships at sea."""
from parts import *
from set_north import Fine, palm2, cloth, twin, folk, kine, bigbeast, pot, clump, stone, opening, washing, oven, ladder, logs, trail, near, on, cot, tree3, loft, either, person

# ---------- helpers (no docstrings, so they are not taken for models) ----------
def rim(m, w, d, z, mat, t=.03, h=.04, gaps=()):  # the low wall round a flat roof, rounded by weather; gaps: sides (0 front, 1 right, 2 back, 3 left) cut short for a stair
    for s in range(4):
        a, b = (w, d) if s % 2 == 0 else (d, w); L = a - (t * 2.02 if s % 2 else 0); cut = .15 if s in gaps else 0
        with m.at(0, 0, z, s * pi / 2): m.box(-cut / 2 * (1 if s == 1 else -1), -b / 2 + t / 2, 0, L - cut, t, h, mat, k=.25, taper=.985)
def nubs(m, x0, x1, y, z, n, r=.016, out=.03, turn=0):  # roof beams showing through the wall
    with m.at(0, 0, 0, turn):
        for i in range(n):
            x = x0 + (x1 - x0) * i / max(1, n - 1); a = [(x - r / 2, y, z), (x + r / 2, y, z), (x + r / 2, y, z + r), (x - r / 2, y, z + r)]; b = [(p[0], y - out * (.8 + .4 * rnd(i)), p[2]) for p in a]; m.face(b, 'timberpale', k=.1); [m.face([a[j], a[(j + 1) % 4], b[(j + 1) % 4], b[j]], 'timber', k=.1) for j in range(4)]
def door(m, x, y, z, w, h, turn=0, leaf=True):  # a doorway with a worn sill, a timber lintel and a plank door standing open in its shadow
    with m.at(x, y, z, turn):
        opening(m, 0, 0, 0, w, h, 0, False); m.box(0, -.022, -.006, w * 1.35, .045, .016, 'honeysmall', k=.2)
        if leaf: m.both([(-w * .46, -.004, .012), (-w * .34, -w * .62, .012), (-w * .34, -w * .62, h * .96), (-w * .46, -.004, h * .96)], 'timberpale', k=.15)
def yard(m, r, seed, mat='court', n=8):  # stones and tufts that break the edge of the ground
    for i in range(n):
        a = i * 2 * pi / n + rnd(i, seed); x, y = cos(a) * r[0], sin(a) * r[1]
        if i % 3: stone(m, x, y, .002, .020 + .014 * rnd(i, seed + 1), .016 + .014 * rnd(i, seed + 2), 'limecrag', i + seed, 5)
        else: clump(m, x, y, .012, .034, ['olive', 'fig'][i % 2], i + seed, .6, 5, 2, leaves=8)
def spread(m, x, y, z, w, d, cloth, what, turn=0):  # fruit or grain drying on a cloth
    with m.at(x, y, z, turn): m.face([(-w / 2, -d / 2, .004), (w / 2, -d / 2, .004), (w / 2, d / 2, .004), (-w / 2, d / 2, .004)], cloth, k=.25); m.lathe(0, 0, .005, [(w * .40, 0), (w * .28, .012), (0, .018)], 8, what, k=.2, plan=lambda a: (1 + .08 * sin(a * 3)) * (1 if d >= w else math.sqrt((cos(a)) ** 2 + (sin(a) * d / w) ** 2)))

def house1():
    """a flat-roofed village house of stone and plaster with an upper room, an outside stair, jars and a vine over the door"""
    m = Fine('house1'); m.smooth = 75; m.leaves = 11; apron(m, .56, .46, 'court', 22, 2, wob=.22); X, Y, w, d, h = -.06, .06, .62, .44, .30
    with m.at(X, Y, .008):
        m.box(0, 0, 0, w * 1.02, d * 1.03, .085, 'field', k=.3, taper=.985); m.box(0, 0, .083, w, d, h - .083, 'mudwash', 'roof', k=.35, taper=.985); rim(m, w * .985, d * .985, h - .002, 'mudwash', .030, .042, (1,)); nubs(m, -w * .43, w * .43, -d / 2 + .003, h - .045, 6); nubs(m, -w * .40, w * .40, -d / 2 + .003, h - .045, 4, turn=pi)
        door(m, .05, -d * .5 - .006, .010, .082, .165); opening(m, -.20, -d * .497, .175, .045, .050); opening(m, .22, -d * .497, .18, .040, .045); opening(m, -.19, d * .495, .175, .045, .048, pi); door(m, .12, d * .5 + .005, .008, .070, .150, pi, False); opening(m, -w * .4955, .06, .175, .045, .048, -pi / 2)
        # the upper room
        with m.at(-.135, .055, h): m.box(0, 0, 0, .32, .30, .215, 'lime', 'roof', k=.3, taper=.985); rim(m, .314, .294, .213, 'lime', .024, .032); nubs(m, -.12, .12, -.145, .175, 4, .013, .024); door(m, .06, -.149, .0, .070, .145); opening(m, -.085, -.148, .085, .036, .045); opening(m, .03, .1485, .085, .040, .045, pi); opening(m, -.1585, .02, .085, .040, .045, -pi / 2); pot(m, -.08, .05, .213, .07, 'claypale', 6); spread(m, .05, -.02, .214, .14, .12, 'linen', 'figs')
        cz = h + .001; cloth(m, .168, -.02, cz, .215, .25, .135, 'red', .04, .20, .006); spread(m, .165, -.03, cz, .15, .12, 'ochre', 'barley'); [pot(m, .05 + i * .06, .155, cz, .075, ['clay', 'claypale'][i], 5) for i in range(2)]
    for i in range(7): m.box(.305, -.165 + i * .05, .0, .105 - .004 * (i % 2), .052, .045 * (i + 1), 'field', 'honeysmall', k=.2)
    # the vine over the door, on a rail between two posts
    for x in (-.10, .14): m.tube([(x, -.285, 0), (x + .006, -.285, .215)], .008, 'timber', 4)
    m.tube([(-.13, -.285, .212), (.17, -.285, .218)], .007, 'timber', 4); m.tube([(-.115, -.262, 0), (-.10, -.25, .10), (-.115, -.27, .21), (.02, -.25, .235)], .012, '#5a4032', 5, r1=.006)
    for i in range(5): clump(m, -.115 + i * .064, -.255 + .022 * (i % 2), .232 + .012 * rnd(i), .052, 'vine', i, .55, 6, 3)
    for i in range(3): m.lathe(-.07 + i * .08, -.285, .165, [(0, 0), (.011, .012), (.014, .030), (0, .040)], 5, '#4b1a4a', k=.1)
    for i in range(3): pot(m, -.33 + i * .068, -.215 - .012 * (i % 2), .012, .11 - .012 * (i == 1), ['clay', 'claypale', 'clay'][i], 7)
    oven(m, .40, -.27, .012, .058); person(m, .02, -.345, .014, 1, .165, .5, 'jar', 7, True); tree3(m, -.46, .12, .005, .30, 3, 'fig')
    # behind: the winter's wood, a goat, washing
    logs(m, -.20, .325, .010, .16, .017, pi / 2, (4, 3)); kine(m, .20, .375, .012, 'goat', .085, 2.6, 1, None, True); yard(m, (.49, .40), 3, n=5); return m, 768
def house2():
    """a four-room house of the hill country: pillared yard in front, broad room behind, with an oven, jars and a goat"""
    m = Fine('house2'); m.smooth = 75; m.leaves = 8; apron(m, .56, .50, 'court', 20, 5, wob=.2); w, d, h = .74, .60, .22
    m.box(0, .19, .008, w, .22, .302, 'field', 'roof', k=.34, taper=.985)
    with m.at(0, .19, .308): rim(m, w * .985, .216, 0, 'mudwarm', .026, .042)
    with m.at(-.17, .195, .308): m.box(0, 0, 0, .27, .165, .165, 'mudwarm', 'roof', k=.3, taper=.98); rim(m, .264, .160, .163, 'mudwarm', .020, .026); opening(m, .03, -.082, .002, .062, .125, 0, False); opening(m, -.05, .082, .07, .035, .04, pi); opening(m, .134, 0, .07, .032, .04, pi / 2)
    door(m, 0, .080, .012, .085, .165, 0, False); opening(m, -.24, .0805, .195, .042, .045); opening(m, .24, .0805, .195, .042, .045); [opening(m, x, .2985, .185, .040, .045, pi) for x in (-.18, .17)]; nubs(m, -w * .42, w * .42, -.297, .262, 6, turn=pi)
    for s in (-1, 1):
        m.box(s * (w / 2 - .025), -.11, .008, .05, .390, h, 'field', 'mudwarm', k=.3); m.box(s * .225, -.275, .008, .262, .05, h * .90, 'field', 'mudwarm', k=.3, taper=.98); [m.box(s * .165, -.20 + i * .115, .01, .042, .042, h * .87, 'honey', k=.15, taper=.94) for i in range(3)]
        m.box(s * .255, -.085 if s < 0 else -.02, h * .88 + .01, .245, .33 if s < 0 else .20, .026, 'roof', k=.3)
    spread(m, -.255, -.07, h * .88 + .037, .13, .20, 'ochre', 'figs'); pot(m, -.31, -.20, h * .88 + .036, .06, 'claypale', 5)
    for i in range(3): pot(m, .225 + i * .058, -.20 + .012 * (i % 2), .012, .11, ['clay', 'claypale', 'clay'][i], 6)
    oven(m, .065, -.06, .012, .050); kine(m, -.085, -.15, .014, 'goat', .080, .6, 1, None, False); person(m, -.02, -.375, .012, 0, .165, -.3, None, 6, True); spread(m, .17, .19, .309, .20, .12, 'linen', 'barley'); ladder(m, (.10, .02, .012), (.10, .078, .345), .045, 5)
    logs(m, -.18, .345, .008, .13, .017, pi / 2, (3, 2)); pot(m, .10, .335, .008, .085, 'clay', 6); [stone(m, x, y, .0, .028, .022, 'limecrag', i, 5) for i, (x, y) in enumerate(((.46, .20), (-.47, -.14), (.36, -.38)))]; clump(m, -.44, .24, .02, .045, 'olive', 2, .7, 5, 2); return m, 768
def slits(m, P, z, which, tw, up):  # narrow windows in the three outer faces of each corner tower, which stand askew to the walls
    P = P if area(P) > 0 else P[::-1]; n = len(P)
    for i in which:
        (a, b), (c, d), (e, f) = P[i], P[(i + 1) % n], P[i - 1]
        with m.at(a, b, z, math.atan2(d - f, c - e)): [opening(m, 0, -tw * .4705, up, .022, .048, 0, False), opening(m, tw * .4705, 0, up, .022, .048, pi / 2, False), opening(m, -tw * .4705, 0, up, .022, .048, -pi / 2, False)]
def ramp(m, S, z, w, y, rows=4):  # the paved way up to the gate, lying on the slope wherever it swells
    E = (-1, -.5, 0, .5, 1); R = [[(e * w, y, z + .004) for e in E]]
    for i in range(rows * 2 + 1):
        v = 1 - i / rows / 2; q = w * (1.05 + .25 * i / rows)
        R.append([(lambda p: (e * q, p[1], max(.004, p[2]) + .014))(min((S(k / 240, v) for k in range(240)), key=lambda p: abs(p[0] - e * q) + (9 if p[1] > 0 else 0))) for e in E])
    for a, b in zip(R, R[1:]):
        for i in range(4): q = (a[i + 1], a[i], b[i], b[i + 1]); m.face(q, 'pave', uv=[(p[0] / .3, p[1] / .3) for p in q])
def keepslope(m, S, seed, n=12):  # thorn and stone on the slope of a citadel
    for i in range(n):
        u = (i + .6 * rnd(i, seed)) / n; p = on(S, u, .10 + .5 * rnd(i, seed + 1), .0)
        if abs(p[0]) < .18 and p[1] < 0: continue
        clump(m, *p, .034 + .016 * rnd(i, 5), ['olive', 'fig', 'oak'][i % 3], i, .7, 5, 3, leaves=8) if i % 2 else stone(m, *p, .034, .030, 'limecrag', i + seed, 5)
def castle1():
    """a citadel of honey stone: four towers, a chambered gate and a hall with curling capitals"""
    m = Fine('castle1'); m.smooth = 62; m.leaves = 10; top = oval(.56, .50, 14, .2, wob=.05, seed=6); S = tell(m, top, .10, .15, 'tell', 'court', seed=3, n=40, rows=4); z = .10
    P = [(-.42, -.34), (.42, -.34), (.44, .36), (-.44, .36)]; wall(m, P, z, .20, .07, 'field', 'mudwash', towers=[0, 1, 2, 3], tw=.19, th=1.75, step=.10, gap=[0])
    for s in (-1, 1): m.box(s * .29, -.34, z - .02, .22, .07, .22, 'field', 'roof', k=.3); merlons(m, s * .29 - .1, s * .29 + .1, -.365, z + .199, 3, .045, .03, .02, 'mudwash')
    gate6(m, 0, -.24, z, .36, .22, .25, mat='honey', drop=.1); m.box(.0, .15, z, .48, .27, .36, 'honeybig', 'roofpale', k=.25); m.box(0, .15, z + .33, .50, .29, .022, 'timber', k=.2)
    with m.at(0, .15, z + .36): crown(m, 0, 0, 0, .48, .27, 'lime', .10, .04, .026)
    # the room on the hall roof, with its door, its windows and a shade beside it
    with m.at(-.115, .165, z + .36): m.box(0, 0, 0, .20, .17, .155, 'lime', 'roof', k=.25, taper=.98); rim(m, .196, .166, .153, 'lime', .018, .026); opening(m, .099, -.01, .001, .05, .105, pi / 2, False); [opening(m, x, -.0845, .07, .032, .040) for x in (-.045, .045)]; [opening(m, x, .0845, .07, .032, .040, pi) for x in (-.045, .045)]; opening(m, -.099, 0, .07, .032, .040, -pi / 2)
    m.both([(.04, .07, z + .475), (.20, .06, z + .47), (.20, .22, z + .485), (.04, .23, z + .48)], 'red', k=.3); [m.tube([(x, y, z + .36), (x, y, z + .475)], .005, 'timber', 3) for x, y in ((.045, .075), (.195, .065), (.195, .215), (.045, .225))]
    door(m, 0, .0125, z, .09, .17, 0, False); [opening(m, -.18 + i * .09, .0145, z + .215, .035, .052) for i in range(5) if i != 2]
    # the hall from behind and the sides: piers, high windows, a service door, stores against the wall
    for i in range(5): m.box(-.20 + i * .10, .288, z - .002, .030, .020, .325, 'honeysmall', k=.25)
    for i in range(4): opening(m, -.15 + i * .10, .2865, z + .215, .034, .052, pi)
    door(m, .15, .2865, z, .060, .13, pi, False)
    for s in (-1, 1): [opening(m, s * .2405, .09 + i * .12, z + .215, .034, .052, s * pi / 2) for i in range(2)]
    for s in (-1, 1): column(m, s * .085, -.02, z, .235, .02, 'honeysmall', 'volute'); palm2(m, s * .30, .0, z, .28, 3 + s, 7)
    m.box(0, -.02, z + .235, .27, .07, .022, 'timber', k=.15); ramp(m, S, z, .10, -.40)
    m.box(.325, .20, z, .09, .17, .10, 'mudwarm', 'roof', k=.3); opening(m, .2795, .20, z + .001, .05, .075, -pi / 2, False); [pot(m, .305, .145 + i * .045, z + .10, .05, ['clay', 'claypale'][i % 2], 5) for i in range(3)]; ladder(m, (-.37, .18, z), (-.40, .18, z + .20), .035, 6); [pot(m, -.32 + .05 * i, .325 - .0 * i, z, .06, ['clay', 'claypale'][i % 2], 5) for i in range(2)]
    slits(m, P, z, (0, 1, 2, 3), .19, .235)
    for i, (x, y, q, l, t) in enumerate(((-.3, -.14, z, None, .4), (.27, -.12, z, 'jar', -.6), (.05, -.56, .055, 'staff', 2.9), (-.10, .245, z + .555 - .195, None, 2.8), (.41, .05, z + .20, 'staff', 1.5))): person(m, x, y, q, [3, 1, 4, 2, 4][i], .102, t, l, 5, i < 3)
    keepslope(m, S, 4, 9); return m, 1024
def castle2():
    """a governor's keep: a tall plastered tower house on a stone terrace inside a ring of low wall, with storerooms and a cistern"""
    m = Fine('castle2'); m.smooth = 62; m.leaves = 10; top = oval(.56, .48, 16, .1, wob=.06, seed=9); S = tell(m, top, .09, .15, 'tell', 'court', seed=8, n=40, rows=4); z = .09; W = oval(.49, .41, 8, pi / 8)
    wall(m, W, z, .15, .06, 'field', 'mudwarm', towers=[1, 3, 4, 7], tw=.15, th=1.5, step=.075, gap=[5]); tower(m, -.085, -.39, z - .05, .12, .12, .30, 'honey', 'mudwarm'); tower(m, .085, -.39, z - .05, .12, .12, .30, 'honey', 'mudwarm'); m.box(0, -.38, z + .15, .09, .07, .06, 'timber', k=.2)
    with m.at(0, -.385, z): [m.both([(s * .026, -.02, .0), (s * .020, .05, .0), (s * .020, .05, .145), (s * .026, -.02, .145)], 'timberpale', k=.15) for s in (-1, 1)]
    m.box(-.07, .10, z, .50, .36, .09, 'honeybig', 'pave', k=.3, taper=.96); tower(m, -.10, .13, z + .09, .34, .27, .44, 'honey', 'lime'); door(m, -.10, -.0045, z + .09, .075, .140, 0, False); [opening(m, -.10 + (i - 1) * .088, -.0005, z + .345, .036, .062) for i in range(3)]
    # the keep's other faces: windows on each floor, beam ends, a privy bay on corbels at the back
    [opening(m, -.10 + (i - 1) * .088, .2605, z + .345, .036, .062, pi) for i in range(3) if i != 1]; [opening(m, -.10 + s * .1665, .07 + i * .11, z + .345, .036, .062, s * pi / 2) for s in (-1, 1) for i in range(2)]; [opening(m, -.10 + s * .168, .13, z + .17, .024, .055, s * pi / 2, False) for s in (-1, 1)]; [opening(m, -.10 + s * .09, .262, z + .16, .024, .055, pi, False) for s in (-1, 1)]
    m.box(-.10, .285, z + .31, .085, .055, .135, 'timberpale', 'timber', k=.2); [m.box(-.10 + s * .03, .282, z + .285, .014, .050, .027, 'timber', k=.1) for s in (-1, 1)]; opening(m, -.10, .3125, z + .375, .026, .035, pi, False)
    nubs(m, -.24, .04, -.004, z + .292, 6, .014, .022); nubs(m, -.04, .24, -.262, z + .292, 6, .014, .022, turn=pi)
    with m.at(-.10, .16, z + .525): m.box(0, 0, 0, .17, .13, .105, 'mudred', 'roof', k=.3, taper=.98); rim(m, .166, .127, .103, 'mudred', .015, .022); opening(m, .03, -.0645, .001, .045, .080, 0, False); opening(m, .0, .0645, .045, .03, .03, pi)
    stair(m, -.10, -.24, z, .12, .17, .09, 5, 'honeysmall')
    for i in range(3): cot(m, .30, -.13 + i * .145, z, .17, .12, .13, ['mudwash', 'mudpale', 'mudred'][i], .03 * i - pi / 2 * 0, 11 + i, upper=False)
    m.ring(-.31, -.17, z, .07, .018, .03, 14, 'honeysmall', .2); m.lathe(-.31, -.17, z, [(.06, .006), (0, .007)], 14, 'pool', k=.3); tree3(m, -.40, .10, z, .20, 2); ramp(m, S, z, .06, -.45)
    # the back court: washing, wood, jars, an oven; the watch on the wall and the tower
    washing(m, (-.10, .335), (.10, .335), z, .085, ('linen', 'red', 'linen', 'blue'), 1); oven(m, .175, -.235, z, .034); logs(m, -.30, .26, z, .09, .012, .6, (3, 2)); [pot(m, .145, .00 + i * .05, z + .09, .06, ['clay', 'claypale'][i % 2], 6) for i in range(3)]
    for i, (x, y, q, c, l, t) in enumerate(((.10, -.20, z, 2, None, -.6), (-.24, -.14, z, 1, 'jar', 1.4), (.02, .05, z + .532, 4, 'staff', .4), (.0, -.56, .045, 3, 'staff', .2), (.0, .385, z + .15, 4, 'staff', 2.9))): person(m, x, y, q, c, .102, t, l, 5, i < 2)
    slits(m, W, z, (1, 3, 4, 7), .15, .135); keepslope(m, S, 7, 9); return m, 1024
def stall():
    """a market stall: jars, baskets of figs, grain and olives under a striped shade, a donkey waiting"""
    m = Fine('stall'); m.smooth = 75; m.leaves = 9; apron(m, .46, .38, 'court', 20, 4, wob=.2)
    [m.tube([(a * .24 - .06, b * .15, 0), (a * .24 - .062, b * .152, .268 + .035 * b + .010 * (b > 0))], .0095, 'timber', 5) for a in (-1, 1) for b in (-1, 1)]; [m.tube([(-.335, b * .15, .276 + .033 * b + .010 * (b > 0)), (-.06, b * .15, .262 + .037 * b + .014 * (b > 0)), (.215, b * .152, .276 + .033 * b + .010 * (b > 0))], .007, 'timber', 4) for b in (-1, 1)]
    g = lambda u, v: Vector((-.345 + .57 * u, -.20 + .38 * v, .245 + .082 * v - .018 * sin(pi * u) * sin(pi * v) + .016 * (v < .01) * 0))
    for i in range(4):
        for j in range(3): q = [g(i / 4, j / 3), g((i + 1) / 4, j / 3), g((i + 1) / 4, (j + 1) / 3), g(i / 4, (j + 1) / 3)]; uv = [(p.y / .32, p.x / .32) for p in q]; twin(m, [p + Vector((0, 0, .002)) for p in q], uv, Vector((0, 0, .002)), 'red')
    for i in range(8): a, b = g(i / 8, 0), g((i + 1) / 8, 0); z = Vector((0, 0, .002)); m.both([a + z, b + z, (a + b) / 2 + Vector((0, -.006, -.030))], 'ochre', k=.2)  # a fringe of points
    m.box(-.06, -.05, .105, .46, .16, .018, 'timberpale', k=.25); [m.box(-.06 + a * .20, -.05 + b * .060, .008, .022, .022, .098, 'timber', k=.15) for a in (-1, 1) for b in (-1, 1)]; m.both([(-.275, -.125, .104), (.155, -.125, .104), (.155, -.128, .035), (.05, -.128, .028), (-.06, -.128, .036), (-.17, -.128, .027), (-.275, -.128, .035)][::-1], 'linen', k=.3)
    for i, c in enumerate(('figs', 'grain', 'olive', 'flour', '#a3402f')): X = -.235 + i * .087; m.lathe(X, -.045 - .012 * (i % 2), .123, [(.028, 0), (.039, .028), (.034, .029)], 8, 'thatch', k=.1); m.lathe(X, -.045 - .012 * (i % 2), .150, [(.034, 0), (.019, .016), (0, .021)], 8, c, k=.12)
    for i in range(3): pot(m, -.30 + i * .070, -.205 - .010 * (i % 2), .012, .115 - .014 * (i == 1), ['clay', 'claypale', 'clay'][i], 8)
    m.lathe(-.085, -.215, .010, [(.030, 0), (.044, .035), (.039, .036), (0, .046)], 8, 'thatch', k=.1, mats=['thatch', 'thatch', 'anemone'])
    folk(m, -.05, .085, .010, .20, 0, '#3f6186', ((-.20, -.34, .66), (.22, -.28, .62)), '#e9dcc0', .04, '#e6d3ae'); folk(m, .075, -.235, .010, .19, 2.9, '#9b3b32', ((-.14, -.30, .62), (.20, -.10, .46)), '#3a271c', .09, '#e9dcc0')
    kine(m, .335, .03, .010, 'donkey', .140, 1.9, 0, None, False)
    with m.at(.335, .03, .010, 1.9): m.box(-.01, 0, .134, .080, .078, .010, 'ochre', k=.2); [m.lathe(-.01, s * .052, .060, [(.022, 0), (.034, .045), (.030, .078), (0, .086)], 7, 'thatch', k=.15) for s in (-1, 1)]; [m.tube([(x, s * .030, .09), (x, s * .030, 0)], .009, '#6c5d52', 4, r1=.006) for x in () for s in (-1, 1)]
    for i, (x, y) in enumerate(((-.27, .20), (-.20, .235))): m.lathe(x, y, .010, [(.036, 0), (.045, .03), (.036, .068), (.014, .085), (.024, .100), (0, .096)], 7, ['linen', '#b08a58'][i], k=.3)
    [stone(m, x, y, .0, .022, .018, 'limecrag', i, 5) for i, (x, y) in enumerate(((.20, .28), (-.40, -.06), (.27, -.24)))]; return m, 768
def trader():
    """a round merchant ship of the eastern sea, oars stowed, its brown and cream sail full, jars and timber on deck"""
    m = Fine('trader'); m.smooth = 75; L, B, H = 1.25, .19, .24; h, d = ship(m, L, B, H, side=('timber', 'timberpale', 'timber'), n=26, w=6); m.tube([(.02, 0, .1), (.02, 0, 1.12)], .017, 'timber', 8, r1=.01)
    f = lambda u, v: Vector((.045 + .17 * sin(pi * min(1, v * .95 + .03)) ** .8 * (1 - .35 * (2 * u - 1) ** 2), (u - .5) * .82 * (1 - .06 * sin(pi * v)), 1.02 - .62 * v - .030 * sin(pi * u) * v))  # the sail, woven both sides
    for i in range(10):
        for j in range(7):
            q = [f(i / 10, j / 7), f((i + 1) / 10, j / 7), f((i + 1) / 10, (j + 1) / 7), f(i / 10, (j + 1) / 7)]; uv = [(c[0] / 10 * 2, c[1] / 7 * 1.6) for c in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; twin(m, q[::-1], uv[::-1], Vector((.003, 0, 0)), 'ochre')
    m.tube([(.03, -.46, 1.005), (.03, 0, 1.035), (.03, .46, 1.005)], .012, 'timber', 6); [m.tube([f(.1 + .2 * i, t / 5) + Vector((.012, 0, 0)) for t in range(6)], .003, '#efe6d2', 3) for i in range(5)]
    for q in (-1, 1): m.tube([(.02, 0, 1.08), (-.12, q * .165, .255)], .003, '#efe6d2', 3); m.tube([(.02, 0, 1.08), (.12, q * .165, .255)], .003, '#efe6d2', 3); m.tube([(.045, q * .41, .40), (-.30, q * .165, .27)], .003, '#efe6d2', 3); m.tube([(.03, q * .45, 1.0), (-.34, q * .150, .29)], .0025, '#efe6d2', 3)
    a, b = h(1, 1, 1), h(0, 1, 1); m.tube([(.02, 0, 1.10), (a[0] - .02, 0, a[2])], .003, '#efe6d2', 3); m.tube([(.02, 0, 1.10), (b[0] + .05, 0, b[2])], .003, '#efe6d2', 3)
    # stem and stern posts, a rail on uprights, a little deck shelter for the helmsman
    m.tube([(a[0] - .05, 0, a[2] - .07), (a[0] + .01, 0, a[2] + .02), (a[0] + .03, 0, a[2] + .10), (a[0] + .01, 0, a[2] + .145)], .026, 'timber', 6, r1=.014); m.tube([(b[0] + .05, 0, b[2] - .07), (b[0] + .005, 0, b[2] - .02), (b[0] - .022, 0, b[2] + .04), (b[0] - .027, 0, b[2] + .10), (b[0] - .010, 0, b[2] + .155), (b[0] + .030, 0, b[2] + .190), (b[0] + .070, 0, b[2] + .195)], .028, 'timber', 6, r1=.010)
    dz = lambda x: d((x + L / 2) / L) - .002
    with m.at(-.43, 0, dz(-.43)): [m.tube([(x, y, 0), (x, y, .125)], .006, 'timber', 4) for x in (-.055, .065) for y in (-.085, .085)]; [m.both([(-.07, y0, z0), (.08, y0, z0), (.08, y1, z1), (-.07, y1, z1)], 'goathair', k=.3) for y0, z0, y1, z1 in ((-.10, .118, 0, .150), (0, .150, .10, .118))]
    for i in range(18): k, r = i // 9, i % 9; x = [-.285, .235][k] + (r // 3) * .066; pot(m, x + .010 * (r % 2), -.070 + (r % 3) * .070, dz(x), .105, ['clay', 'claypale', 'clay', '#a85a38'][i * 7 % 4], 7)
    for i in range(5): m.tube([(-.10, -.115 + i * .020, dz(0) + .010 + .014 * (i % 2)), (.17, -.112 + i * .020, dz(0) + .010 + .014 * (i % 2))], .010, ['#9a6a42', '#b07c4e'][i % 2], 5)  # cedar logs
    for q in (-1, 1): m.lathe(.10, q * .085 if q > 0 else .03, dz(.1), [(.030, 0), (.032, .010), (.014, .016), (.012, .002)], 9, '#cdb98c', k=.1)  # coils of rope
    for q in (-1, 1):  # steering oars with broad blades
        m.tube([(-.50, q * .135, .40), (-.59, q * .225, .10)], .009, 'timberpale', 5); e = Vector((-.59, q * .225, .10)); t = Vector((-.09, q * .09, -.30)).normalized(); s = Vector((.045, 0, 0)); m.both([e - s * .3, e + s * .3, e + s + t * .05, e + s + t * .15, e - s + t * .15, e - s + t * .05], 'timberpale', k=.2)
    for i, (x, y, t, l) in enumerate(((-.515, .0, 1.2, None), (-.17, .10, 2.2, None), (.06, .12, .4, 'jar'), (.455, .03, 1.6, 'staff'), (.18, -.105, -1.2, None))): person(m, x, y, dz(x), i, .125, t, l, 7, True)
    return m, 1024

# ---------- walkers. Each is a string along x, walking towards +x, standing at height 0: look.js bends it to follow the road ----------
def bundle(m, x, y, z, c, r=.022, L=.075):  # a sack or rolled cloth tied across a saddle
    m.tube([(x - L / 2, y, z), (x, y, z + .004), (x + L / 2, y, z)], r, c, 7); [m.tube([(x + q * L * .28, y - r * .1, z + r * 1.02), (x + q * L * .28, y + (1 if y > 0 else -1) * r * 1.03, z), (x + q * L * .28, y, z - r)], .003, 'timber', 3) for q in (-1, 1)]
def camel(m, x, y, h, hide='#c89c64', step=0):  # one-humped, long-legged, neck dipping then rising; h: height at the shoulder, head towards +x
    with m.at(x, y, 0, 0, h):
        loft(m, [(-.62, .86, .06, .09), (-.56, .84, .15, .19), (-.34, .84, .20, .24), (-.14, .93, .20, .31), (.02, 1.00, .17, .34), (.18, .92, .20, .30), (.36, .82, .19, .24), (.50, .80, .13, .19)], hide)
        m.tube([(.42, 0, .82), (.60, 0, .74), (.76, 0, .84), (.84, 0, 1.06), (.90, 0, 1.24)], .115, hide, 7, r1=.062); loft(m, [(.84, 1.26, .05, .06), (.93, 1.28, .068, .078), (1.06, 1.23, .05, .055), (1.17, 1.19, .042, .046), (1.20, 1.18, .025, .03)], hide)
        for q in (-1, 1): m.tube([(.88, q * .045, 1.31), (.85, q * .075, 1.39)], .02, hide, 4, r1=.004); m.box(.985, q * .056, 1.265, .022, .012, .022, DARK)
        for i, (lx, q) in enumerate(((.36, 1), (.36, -1), (-.44, 1), (-.44, -1))):
            d = .13 * (1 if (i + step) % 2 else -1); b = .03 if lx > 0 else -.05; m.tube([(lx, q * .10, .78), (lx + b + d * .35, q * .105, .40), (lx + d, q * .105, .03)], .075 if lx > 0 else .085, hide, 6, r1=.036); m.box(lx + d + .015, q * .105, 0, .10, .085, .035, '#a87c4a')
        m.tube([(-.62, 0, .90), (-.68, 0, .70), (-.67, 0, .52)], .022, hide, 4, r1=.030)
def caravan():
    """a string of laden donkeys and camels with their drivers"""
    m = Fine('caravan'); m.smooth = 75
    row = [(.50, 'donkey', .125, 'thatch'), (.25, 'camel', .185, 'red'), (-.04, 'camel', .18, 'blue'), (-.30, 'donkey', .12, 'claypale'), (-.53, 'camel', .18, 'ochre')]
    folk(m, .66, .01, 0, .155, pi / 2, '#9b3b32', ((-.14, -.30, .62), (.20, -.10, .46)), '#e9dcc0', .04, '#e6d3ae'); folk(m, .12, -.085, 0, .15, pi / 2, '#3f6186', ((-.20, -.34, .66), (.22, -.28, .62)), '#3a271c', .04, '#e6d3ae'); folk(m, -.69, .02, 0, .15, pi / 2, '#b98a3c', ((-.14, -.30, .62), (.20, -.10, .46)), '#e9dcc0', .09, '#e9dcc0')
    for i, (x, kd, h, c) in enumerate(row):
        cm = kd == 'camel'; camel(m, x, 0, h, ['#c89c64', '#b98a55', '#d6b07c'][i % 3], i) if cm else bigbeast(m, x, 0, 0, kd, h, 0, ['#8d7d70', '#a08c78'][i // 3], None, .10); b = h * (.86 if cm else .80); w = h * (.24 if cm else .30)
        m.box(x, 0, b + (.016 if not cm else h * .27), .085, w * 1.5, .008, 'red' if c != 'red' else 'ochre', k=.2)
        for s in (-1, 1):
            if c == 'claypale': [pot(m, x + q * .030, s * w * .95, b - .045, .062, 'clay' if q > 0 else 'claypale', 7) for q in (-1, 1)]
            else: bundle(m, x, s * w * .92, b - .008, c, .024 if cm else .019, .095 if cm else .075); bundle(m, x, s * w * .5, b + (.040 if cm else .026), 'linen' if s > 0 else 'thatch', .016, .07)
    for (a, _, ha, _), (b, _, hb, _) in zip(row, row[1:]): m.tube([(a - .09, 0, ha * .82), ((a + b) / 2 + .02, 0, .075), (b + .16, 0, hb * 1.05)], .0022, 'timber', 3)
    return m, 768
def herd():
    """sheep and goats on the move with a shepherd and a boy"""
    m = Fine('herd'); m.smooth = 75
    folk(m, .60, .02, 0, .155, pi / 2, '#8a5a3a', ((-.14, -.30, .62), (.20, -.10, .46)), '#e9dcc0', .04, '#e6d3ae'); folk(m, -.62, -.05, 0, .12, pi / 2, '#b98a3c', ((-.14, -.30, .62), (.20, -.10, .46)), '#3a271c', .04, '#e9dcc0')
    for i in range(17): x = .46 - .060 * i + .02 * sin(i * 2.3); y = (-.085, .01, .09)[i % 3] * (1 - .25 * abs(x)) + .018 * sin(i * 5.1); k = 'goat' if i % 5 == 0 else 'sheep'; kine(m, x, y, 0, k, .068 + .008 * sin(i * 3.7), .22 * sin(i * 1.7), i, None, False)
    return m, 512
