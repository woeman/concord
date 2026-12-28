"""The sea cities of Phoenicia, from their excavated plans, coins and what ancient writers say of them.
Each function fills a Model and returns it with its picture size; its docstring says what it is."""
from parts import *

def tyre():
    """Tyre on its island: a double harbour behind a wall in the sea, tall painted houses, and the temple of Melqart with its two pillars, one of gold and one of emerald"""
    m = Model('tyre'); W = oval(1.06, .84, 14, .22, wob=.08, seed=4); rockbase(m, W, .05, out=1.13)
    with m.at(0, 0, .046): seawall(m, W, .16, .07, towers=[0, 2, 3, 5, 6, 8, 9, 10, 11, 13], tw=.13, th=1.75)
    # the harbour: a basin inside the wall with stone quays and a gate for ships
    B = [(-.74, -.5), (-.1, -.62), (-.04, -.3), (-.24, -.2), (-.7, -.24)]; m.prism(B, .046, .02, 'lime', 'spring', k=.3)
    for (a, b), (c, d) in zip(B, B[1:] + B[:1]):
        with m.at((a + c) / 2, (b + d) / 2, .05, math.atan2(d - b, c - a)): m.box(0, 0, 0, math.hypot(c - a, d - b) + .04, .04, .035, 'lime', k=.25)
    for i, (x, y, t) in enumerate(((-.56, -.4, .2), (-.36, -.46, .1), (-.22, -.4, -.3))): hh, dk = ship(m, .22, .034, .045, x, y, .062, t, n=12, w=4); m.tube([(x, y, .08), (x, y, .27)], .005, 'cedar', 5); m.tube([(x - .06 * cos(t + 1.5), y - .06 * sin(t + 1.5), .235), (x + .06 * cos(t + 1.5), y + .06 * sin(t + 1.5), .235)], .009, ['sail', '#ece2cc', 'crimson'][i], 6)
    # Melqart's temple, on its own terrace
    T = .13; m.box(.36, .1, .046, .78, .74, T - .046, 'lime', 'limesmall', k=.35, bev=.008)
    for i in range(6): m.box(.36, -.27 - (i + .5) * .024, .046, .34, .024, (T - .046) * (6 - i) / 7, 'limesmall', k=.2)
    m.box(.36, .24, T, .36, .4, .34, 'limewash', 'roofclay', k=.35, taper=.97); m.box(.36, .24, T + .3, .37, .41, .05, 'frieze', k=.2); m.box(.36, .24, T + .35, .4, .44, .02, 'gold', 'roofclay', k=.2); crown(m, .36, .24, T + .37, .39, .43, 'limewash', .065, .05, .022)
    m.box(.36, .3, T + .36, .2, .2, .16, 'limewash', 'roofclay', k=.3); m.box(.36, .3, T + .5, .22, .22, .026, 'gold', 'roofclay', k=.2); crown(m, .36, .3, T + .52, .21, .21, 'limewash', .07, .045, .02)
    with m.at(.36, .036, T): m.slab(rect(-.11, 0, .11, .27), [rect(-.055, 0, .055, .2)], .03, 'limewash', k=.2, back='cedar'); m.box(0, -.004, .2, .15, .012, .03, 'frieze', k=.12); m.box(0, -.01, .235, .24, .03, .02, 'gold', k=.1)
    for q, c in ((-1, 'gold'), (1, 'emerald')): m.box(.36 + q * .17, -.05, T, .1, .1, .03, 'limesmall', k=.2); m.lathe(.36 + q * .17, -.05, T + .03, [(.036, 0), (.032, .02), (.03, .4), (.043, .43), (.05, .47), (.03, .48), (0, .5)], 16, c, k=.2); m.ring(.36 + q * .17, -.05, T + .4, .03, .008, .02, 16, 'gold', .1)
    m.box(.36, -.13, T, .09, .09, .05, 'limesmall', k=.2); m.lathe(.36, -.13, T + .05, [(.03, 0), (.036, .01), (.02, .02), (.026, .05), (.01, .08), (0, .1)], 8, '#ffb347', k=.1)
    for i in range(6): column(m, .02, -.16 + i * .1, T, .17, .013, cap='gold'); column(m, .7, -.16 + i * .1, T, .17, .013, cap='gold')
    for q in (.02, .7): m.box(q, .09, T + .17, .04, .56, .02, 'cedar', k=.15); m.box(q + (.0), .09, T + .19, .07, .59, .012, 'purple', k=.2)
    # the houses, packed and tall
    H = [(-.78, .02, .3), (-.62, -.06, .24), (-.74, .24, .36), (-.56, .16, .42), (-.38, .02, .3), (-.58, .4, .34), (-.38, .26, .48), (-.36, .5, .36), (-.18, .12, .34), (-.16, .36, .42), (-.12, .6, .3), (.1, .6, .28), (.32, .66, .26), (.54, .6, .3), (.74, .4, .26), (.84, .16, .3), (.82, -.1, .24), (.62, -.4, .22), (.4, -.52, .24), (.18, -.54, .28), (.12, -.38, .2), (-.18, -.08, .24), (.78, -.28, .2)]
    for i, (x, y, h) in enumerate(H): towerhouse(m, x, y, .046, .14 + .035 * rnd(i, 1), .13 + .03 * rnd(i, 2), h, ['limewash', 'ochrewash', 'limewash', 'rosewash', 'limewash'][i % 5], (rnd(i, 5) - .5) * .5, i, 3 if h < .32 else 4, ['purple', None, 'crimson', None, '#ece2cc'][i % 5])
    for i in range(7): m.palm(-.86 + i * .26 + .05 * rnd(i), [-.2, -.7, -.76, -.72, -.68, -.4, .7][i] if i else -.16, .046, .22, i, 8)
    for i in range(9): person(m, .2 + .05 * i, -.32 + .06 * rnd(i, 3) - .1, .05, i, .055, i)
    return m, 1024

def melqart():
    """a small shrine by the shore, like the one at Amrit's coast: a stone cella crowned with rearing cobras"""
    m = Model('melqart'); m.box(0, 0, 0, .8, .8, .05, 'lime', k=.4, bev=.008); m.box(0, .05, .05, .42, .42, .06, 'limesmall', k=.3); m.box(0, .05, .11, .34, .34, .34, 'lime', k=.3); m.box(0, .05, .45, .4, .4, .03, 'gold', k=.2)
    for i in range(8): m.lathe(-.175 + i * .05, -.135, .48, [(.013, 0), (.018, .028), (.01, .046), (0, .056)], 7, 'limewash', k=.1)
    with m.at(0, -.135, .11): m.slab(rect(-.12, 0, .12, .29), [rect(-.06, 0, .06, .21)], .03, 'limewash', k=.2, back=DARK); m.box(0, -.01, .22, .16, .014, .03, 'frieze', k=.1)
    for q in (-1, 1): m.box(q * .27, -.24, .05, .07, .07, .02, 'limesmall', k=.2); m.box(q * .27, -.24, .07, .045, .045, .26, 'limewash', k=.2, taper=.7); m.lathe(q * .27, -.24, .33, [(.018, 0), (.03, .012), (0, .04)], 4, 'gold', k=.1)
    for i in range(5): person(m, -.2 + i * .1, -.34, .05, i, .07, i)
    for q in (-1, 1): m.palm(q * .46, .26, 0, .5, q + 2)
    return m, 768

def byblos():
    """Byblos: the temple of the obelisks, dozens of small standing stones left as gifts, above the old round harbour with its rolls of papyrus"""
    m = Model('byblos'); m.hill(0, .36, .88, .12, 'maquis', 5, 40, 5, .7, .08, .84); T = .12; m.box(-.18, .3, T, 1.06, .84, .04, 'lime', 'limesmall', k=.4, bev=.006)
    # the court with its obelisks round a raised cella
    m.box(-.18, .4, T + .04, .36, .34, .1, 'lime', k=.3); m.box(-.18, .42, T + .14, .16, .16, .03, 'limesmall', k=.2); m.box(-.18, .42, T + .17, .1, .1, .46, 'limewash', k=.25, taper=.62); m.lathe(-.18, .42, T + .63, [(.044, 0), (0, .06)], 4, 'gold', k=.1, a0=pi / 4, a1=2.25 * pi)
    k = 0
    for i in range(9):
        for j in range(6):
            x, y = -.62 + i * .11, .02 + j * .115
            if abs(x + .18) < .22 and .2 < y < .62 or rnd(k, 3) < .12: k += 1; continue
            h = .11 + .16 * rnd(k, 1); m.box(x + .02 * (rnd(k, 5) - .5), y + .02 * (rnd(k, 6) - .5), T + .04, .038, .036, h, ['limewash', 'limesmall', 'roofclay'][k % 3], k=.2, taper=.66, turn=rnd(k, 7) * .4); m.lathe(x, y, T + .04 + h, [(.017, 0), (0, .026)], 4, ['gold', 'limewash'][k % 4 > 0], k=.1, a0=pi / 4, a1=2.25 * pi); k += 1
    for (x, y, w, d) in ((-.18, .74, 1.1, .05), (-.72, .3, .05, .9), (.36, .42, .05, .68)): m.box(x, y, T, w, d, .14, 'lime', k=.3)
    # the town and its sea wall
    seawall(m, [(-.98, -.12), (-.46, -.3), (.1, -.26), (.62, -.18), (1.0, .06)], .22, .08, towers=[0, 1, 2, 3, 4], tw=.15, th=1.6, closed=False)
    for i, (x, y, h) in enumerate(((.56, .1, .26), (.74, .2, .32), (.58, .32, .3), (.8, .42, .24), (.6, .56, .3), (.76, .66, .24), (.46, -.06, .2), (-.86, .2, .22), (-.84, .44, .26), (.5, .8, .22), (.28, .86, .22))): towerhouse(m, x, y, .09, .16, .15, h, ['limewash', 'ochrewash', 'rosewash'][i % 3], (rnd(i) - .5) * .4, i, 3, ['purple', None, '#ece2cc'][i % 3])
    m.prism(oval(.52, .24, 18, 0, -.1, -.74), .0, .016, 'cliff', 'spring', k=.3)
    for i, (x, y) in enumerate(((-.3, -.72), (.12, -.8))): ship(m, .3, .045, .06, x, y, .014, .3 - i * .7, n=14, w=5); m.tube([(x, y, .05), (x, y, .32)], .006, 'cedar', 5)
    for i in range(14): x, y = -.62 + (i % 7) * .05, -.46 - (i // 7) * .045; m.tube([(x, y - .02, .02), (x, y + .02, .02)], .014, '#e9d9ae', 7)
    for i in range(6): person(m, -.2 + i * .1, -.44 + .03 * rnd(i), 0, i, .065, i)
    return m, 1024

def sidon():
    """the sea castle of Sidon: two towers on a rock in the harbour, old columns laid through its walls, joined to the shore by a low bridge of arches"""
    m = Model('sidon'); R = oval(.62, .48, 11, .2, 0, .4, .14, 3); rockbase(m, R, .09, out=1.16)
    m.box(-.3, .42, .09, .36, .52, .36, 'lime', 'roofclay', k=.32, taper=.98); crown(m, -.3, .42, .45, .36, .52, 'lime', .06, .045, .022); m.lathe(-.3, .5, .45, [(.12, 0), (.115, .03), (.09, .075), (.045, .105), (0, .112)], 16, 'limewash', k=.2)
    m.box(.34, .34, .09, .3, .32, .3, 'lime', 'roofclay', k=.32, taper=.98); crown(m, .34, .34, .39, .3, .32, 'lime', .06, .045, .022); seawall(m, [(-.1, .66), (.46, .62)], .28, .06, closed=False, towers=[1], tw=.13, th=1.25); m.box(.02, .2, .09, .42, .06, .2, 'lime', k=.3); crown(m, .02, .2, .29, .42, .06, 'lime', .06, .035, .016)
    for i in range(16):  # drums of older columns laid through the walls
        x = -.44 + (i % 4) * .09; m.tube([(x, .18, .16 + (i // 4) * .07), (x, .148, .16 + (i // 4) * .07)], .016, ['greystone', 'rosewash', 'limewash'][i % 3], 9, k=.1)
    with m.at(.02, .165, .09): m.slab(rect(-.09, 0, .09, .19), [rarch(.09, .09)], .03, 'limewash', k=.2, back='cedar')
    # the bridge
    n = 9; L = .98; H = [rarch(L / n * .7, .05, 7, 0, -L / 2 + L / n * (i + .5)) for i in range(n)]
    with m.at(.05, -.33, 0, pi / 2): m.slab(rect(-L / 2, 0, L / 2, .13), H, .15, 'lime', k=.3); m.box(0, .075, .128, L, .17, .012, 'limesmall', k=.25); m.box(0, .0, .14, L, .016, .022, 'lime', k=.2); m.box(0, .15, .14, L, .016, .022, 'lime', k=.2)
    # glass blowers on the shore
    m.box(-.52, -.66, 0, .3, .24, .16, 'limewash', 'roofclay', k=.25); m.box(-.52, -.79, .13, .34, .12, .01, 'crimson', k=.16)
    m.lathe(-.2, -.62, 0, [(.09, 0), (.088, .06), (.06, .11), (.03, .13), (.026, .17), (.0, .17)], 12, 'terracotta', k=.2); m.box(-.2, -.708, .02, .05, .014, .04, '#ff9a3c')
    for i in range(12): x, y = -.62 + (i % 6) * .045, -.86 - (i // 6) * .05; m.lathe(x, y, 0, [(.012, 0), (.017, .015), (.007, .03), (.011, .044), (0, .043)], 8, ['#2f8fd0', '#1fb5a5', '#7a3fb0', '#e2b552'][i % 4], k=.1)
    for i in range(6): person(m, [-.36, -.24, -.1, .03, .06, .02][i], [-.74, -.78, -.7, -.5, -.1, -.3][i], [0, 0, 0, .14, .14, .14][i], i, .07, i)
    for i, (x, y) in enumerate(((.5, -.36), (.62, -.06))): ship(m, .3, .05, .06, x, y, 0, .5 + i, n=14, w=5); m.tube([(x, y, .03), (x, y, .34)], .006, 'cedar', 5); m.tube([(x - .1, y, .29), (x + .1, y, .31)], .012, ['sail', 'crimson'][i], 6)
    return m, 1024

def dyeworks():
    """the purple works: vats of boiling murex, cloth drying on lines, and the hill of broken shells that every dye town left behind"""
    m = Model('dyeworks'); m.hill(.56, .34, .42, .36, 'shells', 6, 34, 9, .85, .12); m.hill(.14, .56, .24, .17, 'shells', 9, 24, 6, .9, .12); m.box(-.32, -.02, 0, 1.0, .7, .025, 'limesmall', k=.35, bev=.005)
    for i in range(6):
        x, y = -.68 + (i % 3) * .3, -.16 + (i // 3) * .26; m.lathe(x, y, .025, [(.1, 0), (.1, .07), (.112, .075), (.112, .092), (.092, .092), (.092, .078)], 18, 'limewash', k=.2); m.lathe(x, y, .1, [(.093, 0), (0, .001)], 18, ['#5c1470', '#8a2f9c', '#3f1a66', '#9c2450', '#6a1f80', '#4a1230'][i], k=.1); m.box(x, y - .108, .03, .04, .02, .03, '#ff8a3c')
    m.box(-.36, .42, 0, .7, .24, .2, 'limewash', 'roofclay', k=.3, bev=.006); windows(m, -.66, -.06, .298, .09, 5, .034, .055); m.box(-.36, .25, .185, .76, .16, .012, 'purple', k=.18); [m.tube([(-.72 + i * .24, .18, 0), (-.72 + i * .24, .18, .186)], .008, 'cedar', 5) for i in range(4)]
    C = ['dyed', 'purple', '#9c2f6e', 'dyed', '#c23a5a', 'purple', '#7a3fb0']
    for r in range(2):
        y = -.5 - r * .2
        for i in range(5): m.tube([(-.86 + i * .4, y, 0), (-.86 + i * .4, y, .27)], .009, 'cedar', 5)
        m.tube([(-.86, y, .262), (.74, y, .262)], .003, '#efe6d2', 3)
        for i in range(8):
            x = -.76 + i * .196; h = .15 + .05 * rnd(i, r); f = lambda u, v, x=x, y=y, h=h, i=i: (x - .075 + .15 * u, y + .02 * sin(u * 7 + i) * v, .262 - h * v); c = C[(i + r * 3) % 7]; m.mesh(f, 6, 4, c, k=.16); m.mesh(lambda u, v: f(1 - u, v), 6, 4, c, k=.16)
    for i in range(10): person(m, [-.53, -.23, .06, -.5, -.2, .2, .3, -.6, 0, .5][i], [-.3, -.3, -.24, .1, .1, .1, -.1, -.4, -.6, -.4][i], .02 if i < 5 else 0, i, .08, i)
    for i in range(6): m.lathe(.2 + (i % 3) * .07, -.14 - (i // 3) * .08, 0, [(.026, 0), (.034, .03), (.03, .03), (0, .026)], 9, 'cedarpale', k=.1); m.bush(.2 + (i % 3) * .07, -.14 - (i // 3) * .08, .02, .024, 'shells', i, seg=6)
    return m, 1024

def arwad():
    """Arwad, the island town: walls of stones as big as rooms, five storeys of houses and boats drawn up on the rock"""
    m = Model('arwad'); W = oval(.92, .7, 12, .1, wob=.1, seed=8); rockbase(m, W, .06, out=1.16)
    with m.at(0, 0, .05): seawall(m, W, .24, .1, towers=[0, 1, 3, 4, 6, 7, 9, 10], tw=.15, th=1.4)
    for i in range(24):
        a = i * 2 * pi / 24 + .1; r = 0 if i % 3 == 0 else 1; h = .22 + .3 * rnd(i, 1) + (.12 if i % 2 else 0); q = .68 if i % 2 else .4; towerhouse(m, cos(a) * .92 * q * .98, sin(a) * .7 * q, .055, .15, .14, h, ['limewash', 'limesmall', 'ochrewash', 'limewash'][i % 4], a + (0 if i % 2 else .4), i, 4, [None, 'purple', None, 'crimson', None][i % 5])
    m.box(0, .02, .05, .3, .28, .36, 'lime', 'roofclay', k=.32); crown(m, 0, .02, .41, .3, .28, 'lime', .06, .05, .022); m.tube([(0, .02, .4), (0, .02, .76)], .007, 'cedar', 5); m.both([(.0, .02, .75), (.16, .03, .73), (.15, .03, .65), (.0, .02, .64)], 'purple', .12)
    for i, (x, y, t) in enumerate(((-.5, -.86, .1), (.1, -.9, -.1), (.62, -.76, .4))): ship(m, .34, .05, .065, x, y, 0, t, n=14, w=5); m.tube([(x, y, .03), (x, y, .36)], .006, 'cedar', 5); m.tube([(x - .11, y - .02, .31), (x + .11, y + .02, .33)], .013, ['sail', '#ece2cc', 'crimson'][i], 6)
    return m, 1024

def amrit():
    """the shrine of Amrit: a throne room of stone standing in the middle of a square pool cut from the rock, with pillars all round"""
    m = Model('amrit'); P = .16; m.box(0, 0, 0, 1.5, 1.5, .02, 'cliff', k=.5)
    for i in range(4):
        with m.at(0, 0, 0, i * pi / 2):
            m.box(0, -.66, 0, 1.5 if i % 2 else 1.14, .18, P, 'cliff', 'limesmall', k=.4)
            for j in range(9): m.box(-.58 + j * .145, -.62, P, .05, .05, .2, 'lime', k=.25)
            m.box(0, -.62, P + .2, 1.31 if i % 2 else 1.16, .08, .03, 'lime', k=.3); merlons(m, -.62, .62, -.62, P + .23, 14, .055, .04, .03, 'limewash')
    m.box(0, 0, .02, 1.14, 1.14, .03, 'spring', k=.6); m.box(0, 0, 0, .34, .34, .2, 'cliff', k=.3, taper=.94); m.box(0, .02, .2, .24, .24, .26, 'lime', k=.25); m.box(0, .02, .46, .3, .3, .03, 'lime', k=.2); crown(m, 0, .02, .49, .29, .29, 'limewash', .058, .05, .024)
    m.box(0, -.105, .22, .15, .02, .19, DARK); m.box(0, -.112, .39, .19, .02, .025, 'gold', k=.1); m.box(0, -.09, .22, .06, .05, .07, 'limesmall', k=.1)
    for i in range(8): m.bush(-.42 + i * .12, -.3 + .1 * sin(i * 2), .05, .02, 'vine', i, sq=.3); 
    for i in range(6): person(m, -.4 + i * .16, -.71, P, i, .07, i)
    for i in range(6): a = i * 1.05 + .4; m.cypress(cos(a) * .98, sin(a) * .98, 0, .4 + .1 * rnd(i), i)
    return m, 1024

def kition():
    """Kition: Astarte's temple beside the ship sheds of the war fleet, and copper from the Cypriot hills cast in ox-hide shapes"""
    m = Model('kition'); m.box(-.1, .3, 0, 1.3, .84, .04, 'lime', 'limesmall', k=.4, bev=.006)
    m.box(-.3, .42, .04, .6, .5, .22, 'limewash', 'roofclay', k=.32); crown(m, -.3, .42, .26, .6, .5, 'limewash', .067, .05, .022); m.box(-.3, .5, .25, .3, .3, .16, 'limewash', 'roofclay', k=.3); m.box(-.3, .5, .39, .32, .32, .025, 'frieze', k=.2); crown(m, -.3, .5, .415, .31, .31, 'limewash', .062, .045, .02)
    with m.at(-.3, .155, .04): m.slab(rect(-.12, 0, .12, .25), [rect(-.055, 0, .055, .17)], .03, 'limewash', k=.2, back='cedar'); m.box(0, -.005, .18, .16, .014, .03, 'frieze', k=.1)
    for q in (-1, 1): column(m, -.3 + q * .17, .08, .04, .3, .024, cap='scroll')
    for i in range(5): column(m, -.66 + i * .18, -.04, .04, .16, .014, cap='scroll')
    m.box(-.3, -.04, .2, .8, .05, .02, 'cedar', k=.15); m.both([(-.7, -.07, .222), (.1, -.07, .222), (.1, .1, .235), (-.7, .1, .235)], 'purple', .2)
    for i in range(4):  # ship sheds
        x = .28 + i * .17; m.box(x - .085, .34, .04, .02, .66, .14, 'lime', k=.25); roof(m, x, .34, .18, .16, .66, .06, 'redtile', 'limewash', over=.006)
        if i < 3: ship(m, .4, .036, .05, x, -.02, .03, pi / 2, n=12, w=4)
    m.box(.875, .34, .04, .02, .66, .14, 'lime', k=.25)
    for i in range(12):  # copper ingots
        x, y, z = -.62 + (i % 4) * .13, -.44 - (i // 8) * .15, .0 + .022 * (i // 4 % 2)
        with m.at(x, y, z, .1 * (i % 3)): m.prism([(-.05, -.036), (0, -.022), (.05, -.036), (.042, 0), (.05, .036), (0, .022), (-.05, .036), (-.042, 0)], 0, .018, 'copper', k=.15)
    m.lathe(.1, -.42, 0, [(.1, 0), (.09, .1), (.05, .17), (.035, .2), (.0, .2)], 12, 'terracotta', k=.2); m.box(.1, -.515, .02, .05, .014, .045, '#ff9a3c'); m.hill(.4, -.48, .15, .1, 'copper', 3, 16, 5, .9, .14)
    for i in range(7): person(m, -.6 + i * .16, -.3 + .06 * rnd(i, 2), 0, i, .08, i)
    return m, 1024

def salamis():
    """the gymnasium of Salamis on Cyprus: marble columns round a court open to the sky, with statues and a pool"""
    m = Model('salamis'); m.box(0, .05, 0, 1.6, 1.24, .04, 'marble', 'limesmall', k=.4, bev=.008)
    for i in range(12):
        x = -.7 + i * 1.4 / 11
        for y in (-.42, .5):
            h = .34 if not (y < 0 and i in (3, 8, 9)) else (.12, .2, .09)[(i - 3) % 5 % 3]; column(m, x, y, .04, h, .021, 'marble', 'leaf')
    for j in range(1, 7):
        for x in (-.7, .7): column(m, x, -.42 + j * .92 / 7, .04, .34, .021, 'marble', 'leaf')
    for y, a, b in ((.5, -.73, .73), (-.42, -.73, -.4), (-.42, -.22, .2)): m.box((a + b) / 2, y, .38, b - a, .06, .04, 'marble', k=.3)
    for x in (-.7, .7): m.box(x, .04, .38, .06, .858, .04, 'marble', k=.3)
    m.box(0, .04, .04, .56, .4, .03, 'marble', k=.3); m.box(0, .04, .068, .48, .32, .006, 'spring', k=.4)
    for i, (x, y) in enumerate(((-.46, -.2), (-.46, .28), (.46, -.2), (.46, .28), (0, .36))):
        m.box(x, y, .04, .07, .07, .07, 'marble', k=.2)
        with m.at(x, y, .11, 0, 1.4): m.lathe(0, 0, 0, [(.02, 0), (.017, .05), (.014, .075), (.02, .1), (.008, .112)], 9, '#ece7da', k=.1); m.bush(0, 0, .112, .011, '#ece7da', seg=7); m.tube([(.016, 0, .1), (.034, -.01, .08), (.03, -.02, .11 + .02 * (i % 2))], .005, '#ece7da', 5); m.tube([(-.016, 0, .1), (-.026, 0, .07)], .005, '#ece7da', 5)
    m.box(0, .84, 0, 1.3, .22, .3, 'roman', 'roofclay', k=.35)
    with m.at(0, .725, 0): m.slab(rect(-.62, .04, .62, .3), [rarch(.13, .16, 7, .05, -.5 + i * .2) for i in range(6)], .02, 'marble', k=.3, back=DARK)
    m.box(0, .84, .3, 1.36, .28, .02, 'redtile', k=.2)
    for i in range(5): person(m, -.3 + i * .15, -.26 + .05 * rnd(i), .04, i, .075, i)
    for q in (-1, 1): m.cypress(q * .9, .5, 0, .5, q); m.cypress(q * .92, -.1, 0, .46, q + 3); m.tree(q * .92, -.44, 0, .26, 'olive', q)
    return m, 1024

def ushu():
    """the great cisterns of Ras al-Ain that watered island Tyre: springs rise in stone towers and run off along an aqueduct"""
    m = Model('ushu'); m.prism(oval(.38, .38, 8, .39, -.4, .16), 0, .26, 'lime', 'limesmall', k=.35, taper=.94); m.prism(oval(.28, .28, 8, .39, -.4, .16), .258, .006, 'spring', k=.5); m.prism(oval(.25, .25, 8, .39, .22, .5), 0, .2, 'lime', 'limesmall', k=.35, taper=.94); m.prism(oval(.18, .18, 8, .39, .22, .5), .198, .006, 'spring', k=.5)
    for i in range(8): a = .39 + i * pi / 4; m.box(-.4 + cos(a) * .35, .16 + sin(a) * .35, .25, .05, .05, .05, 'lime', k=.2)
    n = 8; L = 1.16; H = [rarch(L / n * .66, .1, 7, 0, -L / 2 + L / n * (i + .5)) for i in range(n)]
    with m.at(.5, -.02, 0, -.32): m.slab(rect(-L / 2, 0, L / 2, .2), H, .09, 'lime', k=.3); m.box(0, .045, .195, L, .1, .02, 'limesmall', k=.2); m.box(0, .045, .214, L, .05, .004, 'spring', k=.3)
    for i in range(3): m.box(-.4 + (i - 1) * .1, -.24 - i * .0, 0, .06, .08, .03, 'limesmall', k=.2)
    m.face([(-.44, -.215, .25), (-.36, -.215, .25), (-.36, -.26, .02), (-.44, -.26, .02)][::-1], 'foam', k=.3); m.prism(oval(.26, .13, 14, 0, -.4, -.38), 0, .02, 'limesmall', 'spring', k=.3)
    for i in range(16): a = rnd(i, 3) * 6.28; r = .9 + .2 * rnd(i, 4); x, y = cos(a) * r, sin(a) * r * .8; (m.palm(x, y, 0, .42 + .14 * rnd(i), i, 9) if i % 2 else m.tree(x, y, 0, .28, ['olive', 'leaf'][i % 4 // 2], i))
    for i in range(6): person(m, -.6 + i * .09, -.54, 0, i, .075, i); jar(m, -.58 + i * .09, -.5, 0, .045)
    return m, 1024

def hammon():
    """Umm al-Amad, old Hammon: a hill sanctuary of the god of the sea and the goddess Astarte, looking out over the water"""
    m = Model('hammon'); m.hill(0, .1, .96, .2, 'maquis', 12, 40, 6, .8, .1, .72); T = .195; m.box(0, .12, T, 1.06, .84, .04, 'lime', 'limesmall', k=.4, bev=.006); temple(m, .12, .22, T + .04, .4, .54, .26, 4, 6, 'limewash', 'scroll', None, cella=.6, base=.05); m.box(.12, .22, T + .4, .38, .52, .02, 'roofclay', k=.3); crown(m, .12, .22, T + .4, .42, .56, 'limewash', .06, .045, .02)
    for i in range(6): column(m, -.44, -.18 + i * .12, T + .04, .2 if i not in (2, 5) else .09, .02, cap='scroll')
    m.box(-.44, .04, T + .24, .05, .2, .03, 'limewash', k=.2)
    for q in (-1, 1):  # sphinx throne
        with m.at(-.2 + q * .06, -.18, T + .04, -pi / 2): m.box(0, 0, 0, .1, .034, .045, 'limewash', k=.1); m.tube([(-.04, 0, .05), (.04, 0, .06), (.05, 0, .09)], .02, 'limewash', 7, r1=.014); m.bush(.055, 0, .09, .015, 'limewash', 1, seg=7); m.both([(-.04, q * .02, .06), (.02, q * .022, .06), (-.02, q * .03, .12), (-.06, q * .026, .11)], 'gold', .1)
    m.box(-.2, -.16, T + .04, .08, .06, .06, 'limesmall', k=.1); m.box(-.2, -.13, T + .1, .08, .015, .07, 'limesmall', k=.1)
    for i in range(4): person(m, -.32 + i * .09, -.27, T + .04, i, .07, i)
    for i in range(14): a = i * .45; r = .84 + .1 * rnd(i, 3); (olive(m, cos(a) * r, .1 + sin(a) * r * .92, .03, .26, i) if i % 3 else m.cypress(cos(a) * r, .1 + sin(a) * r * .92, .03, .4, i))
    return m, 1024

def rouche():
    """the Pigeon Rocks off Beirut: two stacks of white limestone in the surf, one of them with an arch worn right through"""
    m = Model('rouche')
    def stack(x, y, r, h, seed, arched):
        def f(u, v):
            a = u * 2 * pi; n = fbm(cos(a) * 1.6 + seed, sin(a) * 1.6, v * 2.2, seed, 4); w = 1 + .16 * sin(v * 17 + n * 3) * (1 - v) * .5; q = r * (1.02 - .18 * sin(v * pi) ** 1.5 + .06 * v) * (1 + .3 * n) * w * (1 if v < .93 else .93 - (v - .93) * 3)
            return (x + cos(a) * q * (1.35 if arched else .9), y + sin(a) * q * .75, h * v ** .92 + .02 * n)
        if not arched: m.mesh(f, 26, 18, 'cliff', k=.5); m.bush(x, y, h * .97, r * .74, 'maquis', seed, sq=.3, seg=11); return
        for q, s in ((-1, 0), (1, 5)):
            def g(u, v, q=q, s=s): a = u * 2 * pi; n = fbm(cos(a) * 1.7 + s, sin(a) * 1.7, v * 2, seed + s, 4); lean = -q * r * .62 * max(0, v - .5) ** 1.3 * 1.5; k = r * (.62 - .12 * sin(v * pi) + .22 * max(0, v - .55)) * (1 + .3 * n); return (x + q * r * .86 + lean + cos(a) * k, y + sin(a) * k * 1.05, h * v ** .95 + .02 * n)
            m.mesh(g, 20, 16, 'cliff', k=.5)
        def top(u, v): a = u * 2 * pi; n = fbm(cos(a) * 1.7, sin(a) * 1.7, v, seed + 9, 4); t = sin(v * pi) ** .5; return (x + cos(a) * r * 1.42 * (.12 + .88 * t) * (1 + .16 * n), y + sin(a) * r * .78 * (.12 + .88 * t) * (1 + .16 * n), h * (.72 + .36 * v))
        m.mesh(top, 26, 8, 'cliff', k=.5); m.bush(x - r * .4, y, h * 1.03, r * .6, 'maquis', 3, sq=.26, seg=11); m.bush(x + r * .5, y, h * 1.03, r * .62, 'maquis', 5, sq=.26, seg=11)
    stack(-.2, 0, .34, .82, 3, True); stack(.62, -.12, .2, .66, 8, False); stack(.36, .34, .1, .2, 5, False)
    for x, y, a, b, h in ((-.2, 0, .7, .4, .006), (.62, -.12, .3, .24, .011)): m.prism(oval(a, b, 20, 0, x, y, .12, 2), 0, h, 'foam', k=.4)
    return m, 1024

def shipyard():
    """a shipyard at Batroun: a hull on the slip with her ribs still bare, cedar trunks floated down from the mountain, and planks in the sun"""
    m = Model('shipyard'); L, B, H = 1.0, .17, .19
    with m.at(.05, .22, .1):
        rib = lambda u: (-L / 2 + L * u, B * (1 - abs(2 * u - 1) ** 3), .03 + H * .9 * max(0, abs(2 * u - 1) - .7) ** 1.6 * 3, H + H * max(0, abs(2 * u - 1) - .55) ** 1.7 * 2.4); m.tube([(rib(t / 14)[0], 0, rib(t / 14)[2]) for t in range(15)], .016, 'cedar', 6)
        for i in range(1, 17): x, b, k, t = rib(i / 17); m.tube([(x, -b, t), (x, -b * .92, k + (t - k) * .45), (x, -b * .5, k + .012), (x, 0, k), (x, b * .5, k + .012), (x, b * .92, k + (t - k) * .45), (x, b, t)], .0085, 'cedarpale', 5)
        for s in (-1, 1):
            for v in range(5 if s > 0 else 3):
                for i in range(1, 17):
                    f = lambda i, v: (lambda x, b, k, t: (x, s * (b * (.35 + .65 * min(1, v) ** .55) + .009), k + (t - k) * v))(*rib(i / 17)); c = [f(i, v * .16), f(i + 1, v * .16) if i < 16 else f(16.6, v * .16), f(i + 1, v * .16 + .145) if i < 16 else f(16.6, v * .16 + .145), f(i, v * .16 + .145)]; m.both(c, 'cedar', .2)
            for i in (3, 7, 11, 15): x = rib(i / 18)[0]; m.tube([(x, s * .3, -.1), (x, s * B * .86, .11)], .01, 'cedarpale', 5)
    for i in range(6): m.box(-.38 + i * .17, .22, 0, .05, .3, .1, 'cedar', k=.15)
    for r in range(3):
        for i in range(5 - r): m.tube([(-.86, -.34 + i * .062 + r * .031, .03 + r * .053), (-.24, -.36 + i * .062 + r * .031, .03 + r * .053)], .03, 'cedar', 8, k=.2)
    for i in range(5): m.box(.2, -.26, i * .019, .5, .16, .013, 'cedarpale', k=.2, turn=.02 * i)
    m.box(.7, .5, 0, .34, .3, .2, 'limewash', 'roofclay', k=.25); m.box(.7, .3, .19, .4, .16, .012, 'purple', k=.18); [m.tube([(.54 + i * .32, .24, 0), (.54 + i * .32, .24, .19)], .009, 'cedar', 5) for i in range(2)]
    m.tube([(-.1, .56, 0), (0, .3, .62)], .014, 'cedar', 6); m.tube([(.1, .56, 0), (0, .3, .62)], .014, 'cedar', 6); m.tube([(0, .3, .62), (0, .24, .36)], .003, '#efe6d2', 3)
    for i in range(10): person(m, [-.5, -.24, .02, .3, .54, -.5, 0, .3, .45, -.3][i], [.02, -.02, -.02, 0, .02, -.44, -.14, -.42, -.14, .52][i], 0, i, .085, i)
    return m, 1024

def kilns():
    """the potters of Sarepta: two-storey kilns, drying yards and rows of jars for wine and oil"""
    m = Model('kilns')
    for i, (x, y, s) in enumerate(((-.42, .24, 1), (.04, .34, 1.1), (.46, .22, .95))): m.lathe(x, y, 0, [(.18 * s, 0), (.175 * s, .1), (.15 * s, .2), (.09 * s, .27), (.05 * s, .29), (.05 * s, .33), (.036 * s, .33), (.036 * s, .28), (0, .28)], 18, ['terracotta', 'mudred', 'terracotta'][i], k=.25, plan=lambda a: 1 + .02 * sin(a * 5)); m.box(x, y - .19 * s, 0, .13, .1, .12, 'mudred', k=.2); m.box(x, y - .245 * s, .01, .06, .012, .075, '#ff8a3c')
    for r in range(5):
        for i in range(13): jar(m, -.62 + i * .062 + .03 * (r % 2), -.22 - r * .07, 0, .066, 0, ['terracotta', '#d58a58', 'terracotta', '#b5583a'][(i + r) % 4])
    m.box(.52, -.34, 0, .32, .26, .15, 'limewash', 'roofclay', k=.25); m.box(.52, -.5, .15, .38, .13, .01, 'crimson', k=.16); [m.tube([(.38 + i * .28, -.55, 0), (.38 + i * .28, -.55, .15)], .008, 'cedar', 5) for i in range(2)]
    for i in range(3): m.lathe(.36 + i * .1, -.6, 0, [(.026, 0), (.026, .02), (.036, .024), (.036, .03), (0, .03)], 10, 'cedarpale', k=.1); m.lathe(.36 + i * .1, -.6, .03, [(.012, 0), (.02, .018), (.012, .034), (0, .034)], 9, 'terracotta', k=.1); person(m, .36 + i * .1, -.66, 0, i, .075, pi)
    for i in range(9): m.tube([(-.86 + .012 * (i % 3), .02 + .03 * (i // 3) + .05, .015 + .026 * (i % 3)), (-.66, .03 * (i // 3) + .05, .015 + .026 * (i % 3))], .012, 'cedar', 6)
    for i in range(5): person(m, [-.7, -.3, .1, .3, -.1][i], [-.1, .0, .02, -.1, -.12][i], 0, i + 2, .08, i)
    return m, 1024

def trader():
    """a Phoenician merchant ship, round and deep, with a horse's head at the prow, a purple striped sail and jars stacked on deck"""
    m = Model('trader'); L, B, H = 1.25, .19, .24; h, d = ship(m, L, B, H, prow='horse', n=30, w=8)
    m.tube([(.02, 0, .1), (.02, 0, 1.18)], .017, 'cedar', 8, r1=.01); m.lathe(.02, 0, 1.09, [(.02, 0), (.045, .01), (.045, .05), (.036, .05), (.036, .012)], 10, 'cedarpale', k=.1); sail(m, .05, .4, 1.04, .84, 'sail', .17)
    for q in (-1, 1): m.tube([(.02, 0, 1.08), (-.12, q * .17, .24)], .0028, '#efe6d2', 3); m.tube([(.05, q * .44, 1.02), (-.45, q * .12, .3)], .0022, '#efe6d2', 3)
    for e in (-.6, .6): m.tube([(.02, 0, 1.12), (e, 0, .42)], .0028, '#efe6d2', 3)
    for i in range(22): jar(m, [-.3, .22][i // 11] + (i % 11 // 3) * .055 - .06, -.075 + (i % 3) * .072, .15, .085, .0, ['terracotta', '#d58a58'][i % 2])
    m.box(-.42, 0, d(.17) - .02, .16, .2, .1, 'cedar', k=.15); m.box(-.42, 0, d(.17) + .08, .19, .23, .012, 'purple', k=.15); [m.tube([(-.5, q * .15, .36), (-.6, q * .27, .02)], .009, 'cedarpale', 5) for q in (-1, 1)]; [m.box(-.605, q * .275, 0, .05, .014, .1, 'cedarpale', k=.1) for q in (-1, 1)]
    for i in range(6): person(m, [-.52, -.14, .1, .4, .46, -.2][i], [.02, .1, -.12, .03, -.05, -.08][i], [.3, .165, .165, .21, .22, .165][i], i, .095, i)
    return m, 1024

def galley():
    """a war galley of the coast: a bronze ram, two banks of oars and shields along the rail"""
    m = Model('galley'); L, B, H = 1.5, .13, .17; h, d = ship(m, L, B, H, prow='fan', ram=True, side=('cedar', 'crimson', 'gold'), n=30, w=7); oars(m, h, 17, L, H, .17, .82, .22); oars(m, h, 16, L, H, .19, .8, .16, mat='cedar')
    for q in (-1, 1):
        for i in range(15): u = .19 + .62 * i / 14; p = h(u, 1, q); m.lathe(p[0], p[1] + q * .012, p[2] + .005, [(.001, -.026), (.02, -.018), (.027, 0), (.02, .018), (.001, .026)], 8, ['gold', 'purple', '#ece2cc'][i % 3], k=.1)
        p = h(.97, .72, q); m.bush(p[0] - .02, p[1] + q * .004, p[2] - .02, .017, '#f6efe0', seg=7); m.bush(p[0] - .02, p[1] + q * .016, p[2] - .015, .009, DARK, seg=6)
    m.box(0, 0, .17, .95, .1, .012, 'cedarpale', k=.2); m.tube([(.05, 0, .1), (.05, 0, .86)], .014, 'cedar', 7, r1=.009); sail(m, .07, .34, .78, .62, 'crimson', .12)
    for e in (-.62, .62): m.tube([(.05, 0, .84), (e, 0, .32)], .0026, '#efe6d2', 3)
    for i in range(8): person(m, -.4 + i * .115, .0, .182, [0, 4, 1][i % 3], .09, 1.57); m.tube([(-.4 + i * .115 + .01, -.02, .19), (-.4 + i * .115 + .01, -.02, .33)], .0025, 'cedar', 3)
    return m, 1024

def fishers():
    """a fishing beach: two small boats drawn up, nets on poles and baskets of the morning's catch"""
    m = Model('fishers')
    for i, (x, y, t) in enumerate(((-.34, .12, .5), (.3, .2, .9))): ship(m, .5, .075, .09, x, y, 0, t, n=16, w=5, side=(['cedar', '#ece2cc'][i], ['purple', 'glass'][i], 'gold')); m.tube([(x, y, .05), (x, y, .46)], .008, 'cedar', 5); m.tube([(x - .15 * cos(t), y - .15 * sin(t), .43), (x + .15 * cos(t), y + .15 * sin(t), .37)], .018, '#ece2cc', 6)
    for i in range(4): m.tube([(-.5 + i * .22, -.28, 0), (-.5 + i * .22, -.28, .2)], .007, 'cedar', 5)
    f = lambda u, v: (-.5 + .66 * u, -.28 - .02 * sin(v * 3), .19 - .15 * v - .03 * abs(sin(u * 3 * pi)) * (1 - v)); m.mesh(f, 12, 3, '#6f8f90', k=.2); m.mesh(lambda u, v: f(1 - u, v), 12, 3, '#6f8f90', k=.2)
    for i in range(6): x, y = .24 + (i % 3) * .08, -.24 - (i // 3) * .09; m.lathe(x, y, 0, [(.026, 0), (.036, .026), (.032, .026), (0, .022)], 9, 'cedarpale', k=.1); [m.tube([(x - .02 + j * .01, y - .012, .03), (x - .012 + j * .01, y + .014, .032)], .006, '#c9d6de', 5, r1=.002) for j in range(4)]
    for i in range(6): person(m, [-.4, -.1, .12, .3, .5, .05][i], [-.36, -.36, -.12, -.4, -.3, .3][i], 0, i, .085, i)
    return m, 768
