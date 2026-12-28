"""The cities round Hattusa, and the houses, farms and forts that stand all over the board."""
from parts import *
from capital import court
from highland import person_row, field, boat

def ring(m, P, h, t, stone, z, tw, th, wash='mudwash', foot='cyclop', skip=(), towers=True):
    for i, (a, b) in enumerate(zip(P, P[1:] + P[:1])):
        if i in skip: continue
        wall(m, *a, *b, h, t, stone, z, wash=wash, foot=foot)
    cx = sum(p[0] for p in P) / len(P); cy = sum(p[1] for p in P) / len(P)
    if towers: [tower(m, *a, tw, th, z=z - .01, turn=math.atan2(a[1] - cy, a[0] - cx) + pi / 2, wash=wash, foot=foot) for a in P]

def kanesh():
    """Kanesh: the palace on its round mound, and below it the walled quarter where the merchants of Assur lived and traded"""
    m = Model('kanesh'); m.hill(0, .34, .78, .24, 'dry', 24, 48, 6, .7, .05, .78); T = .235; n = 11; P = [(cos(i * 2 * pi / n + .2) * .58, .34 + sin(i * 2 * pi / n + .2) * .54) for i in range(n)]; ring(m, P, .15, .06, .45, T - .02, .11, .23)
    court(m, 0, .38, T, .44, .36, .18, 0, storey=1.6); [house(m, .02 + cos(a) * .38, .34 + sin(a) * .36, T, .13, .11, .10, a, ['mudwash', 'mudpale'][i % 2], i, ladder=False) for i, a in enumerate((.3, 1.1, 2.1, 2.9, 3.7, 5.6))]
    for i in range(6): m.box(0, -.26 - i * .06, 0, .16, .062, T * (1 - (i + .6) / 6), 'cut', k=.2)
    W = [(-.92, -.36), (-.60, -.98), (.0, -1.10), (.60, -.98), (.92, -.36)]
    for a, b in zip(W, W[1:]): wall(m, *a, *b, .11, .05, .5)
    for i, a in enumerate(W): tower(m, *a, .10, .18)
    for i, (x, y, t) in enumerate(((-.66, -.46, .1), (-.42, -.52, 0), (-.62, -.70, .3), (-.36, -.76, .1), (.40, -.52, -.1), (.66, -.46, .1), (.38, -.78, 0), (.60, -.70, -.3), (-.18, -.92, 0), (.20, -.92, .1))): house(m, x, y, 0, .19, .15, .10 + .07 * (i % 3 == 0), t, ['mudpale', 'mudwash', '#e6d6b8'][i % 3], i, 2 if i % 3 == 0 else 1, ladder=i % 2 == 0)
    for i in range(3): X = -.20 + i * .20; [m.tube([(X + q * .07, -.70 + s * .05, 0), (X + q * .07, -.70 + s * .05, .12)], .005, 'timber', 4) for q in (-1, 1) for s in (-1, 1)]; m.both([(X - .085, -.76, .11), (X + .085, -.76, .11), (X + .085, -.64, .135), (X - .085, -.64, .135)], ['kilim', 'felt', 'kilimblue'][i], .2); m.box(X, -.70, 0, .12, .06, .05, 'timber', k=.1); [m.bush(X - .04 + j * .027, -.70, .052, .012, [['#c9ccd2', '#aab0b8'], ['#b8433a', '#2f5f80'], ['clay', '#d8a83e']][i][j % 2], j, seg=6) for j in range(4)]
    for i in range(6): donkey(m, .10 + i * .14, -1.22 - .03 * (i % 2), 0, pi, 1.05, ['kilim', 'wool', 'kilimblue', 'felt'][i % 4])
    person_row(m, [(-.10, -.62), (.12, -.60), (-.26, -.60), (.28, -.62), (0, -.82), (.0, -1.24), (.52, -1.14)], .085); [oak(m, cos(a) * .80, .34 + sin(a) * .80, 0, .20, i) for i, a in enumerate((.4, .9, 1.5, 2.1, 2.7))]; return m, 1536

def caravan():
    """the donkey road from Assur: tin and cloth for Kanesh, forty days on the way"""
    m = Model('caravan')
    for i in range(7): donkey(m, -.72 + i * .22, .05 * sin(i * 1.4), 0, .05 * cos(i), 1.55, ['kilim', 'wool', 'kilimblue', 'felt', 'kilim', 'wool', 'kilimblue'][i])
    person_row(m, [(.92, .04), (-.52, -.13), (.10, .14), (.46, -.14), (-.90, .06)], .125); boulder(m, .3, .26, 0, .06, 'crag', 3); boulder(m, -.36, .24, 0, .045, 'crag', 5); [tuft(m, -.8 + i * .3, .3 * (-1) ** i, 0, .04, i) for i in range(6)]; return m, 768

def archive():
    """the palace of Sapinuwa: scribes at work in the shade, and shelf upon shelf of clay letters"""
    m = Model('archive'); m.box(0, .06, 0, 1.44, 1.10, .05, 'cut', 'cutpale', k=.3); T = .05; court(m, 0, .32, T, 1.0, .54, .24, 0, 'mudpale', storey=1.5)
    for q in (-1, 1):  # the open wings, their shelves showing
        with m.at(q * .50, -.22, T):
            m.box(0, .14, 0, .40, .03, .20, 'mudwash', k=.3); m.box(0, -.02, .20, .44, .36, .018, 'timber', 'roofmud', k=.3); [m.tube([(s * .18, -.17, 0), (s * .18, -.17, .20)], .011, 'trim', 6) for s in (-1, 0, 1)]
            for r in range(4): m.box(0, .105, .018 + r * .045, .37, .05, .006, 'pale', k=.1); [m.box(-.165 + j * .030, .098, .024 + r * .045, .019, .030, .022 + .008 * rnd(j, r), ['clay', '#c98a5a', '#a8623c'][(j + r) % 3], k=.05, bev=.003) for j in range(12)]
            for s in (-1, 1): person(m, s * .09, -.06, 0, 1 + s, .085); m.box(s * .09, -.105, 0, .07, .04, .028, 'timber', k=.08); m.box(s * .09, -.108, .028, .022, .016, .005, 'clay', k=.05)
    m.box(0, -.22, T, .10, .10, .05, 'cut', k=.1); standing(m, 0, -.22, T + .05, .26, 'relief'); [sphinx(m, q * .14, -.02, T, .72) for q in (-1, 1)]
    for i in range(3): m.box(0, -.52 - i * .05, 0, .40, .055, T * (1 - (i + 1) / 4), 'cut', k=.2)
    person_row(m, [(-.14, -.40, T), (.12, -.42, T), (.0, -.72)], .09); donkey(m, .30, -.72, 0, .3, 1.2, 'kilim'); [poplar(m, [-.84, .84, -.82, .82][i], [.44, .40, -.12, -.10][i], 0, .46, i) for i in range(4)]; return m, 1024

def nerik():
    """Nerik: the storm god's temple among the northern woods, with a hidden stair down to a spring"""
    m = Model('nerik'); m.hill(0, .10, .98, .16, 'oak', 26, 42, 6, .7, .09, .74); T = .155; ring(m, [(-.56, -.28), (.56, -.28), (.62, .36), (.0, .66), (-.62, .36)], .15, .06, .5, T - .01, .12, .25); court(m, 0, .22, T, .52, .40, .19, 0, 'mudpale', True, storey=1.55); gate(m, 0, -.335, T, .11, .15, depth=.05)
    for q in (-1, 1): house(m, q * .42, .02, T, .14, .13, .10, q * .4, seed=q + 3, ladder=False)
    with m.at(.10, -.50, T - .02):  # the spring stair
        m.box(0, -.06, 0, .34, .26, .05, 'cyclopsmall', k=.2); m.slab([(-.12, .05), (.12, .05), (.10, .19), (0, .25), (-.10, .19)], [[(-.05, .05), (-.04, .13), (0, .18), (.04, .13), (.05, .05)]], .12, 'cyclopsmall', k=.2, back=DARK); pool(m, [(-.09, -.16), (.09, -.16), (.09, -.03), (-.09, -.03)], .045, 'cut', 'melt', .022, .03)
    beast(m, -.30, -.46, T + .04, .2, 1.7, '#6e4632', '#4a2f22', horns='ox', neck=0); m.box(-.30, -.46, T - .01, .22, .10, .05, 'cut', k=.15); person_row(m, [(-.10, -.52, T), (.30, -.50, T), (.0, -.42, T), (.0, .0, T)], .09)
    for i in range(17): a = -.55 + i * .26; pine(m, cos(a) * (.90 + .08 * rnd(i)), .10 + sin(a) * (.90 + .08 * rnd(i)), .03, .36 + .18 * rnd(i, 1), i) if not 4.2 < a % 6.28 < 5.3 else None
    return m, 1024

def sarissa():
    """Sarissa: a hill town with four gates and four dams, and its sacred pool on the mountain, where the king came to pray"""
    m = Model('sarissa'); m.hill(0, .22, .84, .30, 'dry', 27, 46, 8, .75, .10, .66); T = .292; P = [(-.40, -.10), (.0, -.20), (.42, -.08), (.52, .26), (.26, .60), (-.24, .62), (-.52, .28)]; ring(m, P, .14, .055, .5, T - .02, .11, .23); court(m, 0, .30, T, .38, .32, .16, .1, storey=1.6); [house(m, *p, T, .12, .11, .09, i, 'mudwash', i, ladder=False) for i, p in enumerate(((-.30, .10), (.30, .08), (.32, .38), (-.28, .44)))]
    m.prism(oval(.30, .17, 22, 0, -.40, -.70, .06, 3), 0, .03, 'cut', 'cutpale', k=.3); m.prism(oval(.255, .135, 22, 0, -.40, -.70, .04, 3), .026, .012, 'cutpale', 'melt', k=.3)
    for i in range(7): a = .2 + i * .45; m.slab([(0, 0)] * 0 or [(-.022, 0), (.022, 0), (.018, .10), (0, .115), (-.018, .10)], [], .018, 'relief', k=.1) if False else m.box(-.40 + cos(a) * .32, -.70 + sin(a) * .20, 0, .036, .022, .10 + .03 * rnd(i), 'relief', k=.1, turn=a + pi / 2, taper=.8)
    with m.at(.42, -.66, 0): m.box(0, 0, 0, .56, .07, .09, 'cyclopsmall', k=.2, taper=.95); m.water([(-.26, .035), (.26, .035), (.20, .20), (-.20, .20)], .06, 'melt'); m.prism([(-.28, .03), (.28, .03), (.22, .215), (-.22, .215)], 0, .052, 'cut', k=.2)
    person_row(m, [(-.12, -.62), (-.14, -.78), (.42, -.78), (.02, -.44), (-.66, -.88)], .09); [sheep(m, .05 + i * .10, -.90 - .04 * (i % 2), 0, i, .9) for i in range(4)]; [pine(m, [-.86, -.74, .84, .90, -.94][i], [-.3, -.44, -.30, .1, .1][i], 0, .30 + .1 * rnd(i), i) for i in range(5)]; return m, 1024

def samuha():
    """Samuha: a river town of the Red River, where grain boats tied up under the temple of the goddess"""
    m = Model('samuha'); m.hill(0, .30, .80, .18, 'dry', 28, 42, 6, .7, .08, .76); T = .175; ring(m, [(-.50, .0), (.0, -.10), (.50, .0), (.56, .44), (.0, .72), (-.56, .44)], .15, .06, .5, T - .01, .12, .25); court(m, 0, .34, T, .46, .36, .19, 0, storey=1.6); [house(m, *p, T, .12, .11, .10, i, ['mudwash', 'mudpale'][i % 2], i, ladder=False) for i, p in enumerate(((-.36, .18), (.36, .18), (-.36, .44), (.36, .46)))]
    S = lambda t: -.68 + .07 * sin(t * 5 + 1); R = [(-1.0 + t * .1, S(t * .1) - .16) for t in range(21)] + [(-1.0 + t * .1, S(t * .1) + .16) for t in range(20, -1, -1)]; m.prism(R, 0, .012, 'earth', k=.3); m.water([(x * .995, y) for x, y in R], .018, 'deep'); m.box(-.10, -.52, 0, .50, .12, .05, 'cut', k=.2); boat(m, -.22, -.68, .1, 0, .34, .06); boat(m, .46, -.70, -.15, 2, .30, .055)
    person_row(m, [(-.26, -.50), (-.10, -.52), (.06, -.50)], .09, .05); [pithos(m, -.02 + i * .06, -.485, .05, .06) for i in range(3)]; [poplar(m, -.90 + i * .3, -.40 + .05 * sin(i), 0, .34, i) for i in range(7) if i not in (2, 3)]; return m, 1024

def kummanni():
    """Kummanni, the holy city of Kizzuwatna: the storm god Teshub on his bulls, and a temple to Hebat under the snow line"""
    m = Model('kummanni'); m.hill(0, .20, 1.0, .10, 'crag', 29, 44, 5, .7, .12, .84); T = .095; m.box(0, .26, T, 1.10, .74, .08, 'cyclopsmall', 'cutpale', k=.3); court(m, 0, .36, T + .08, .62, .46, .24, 0, 'mudpale', True, storey=1.5)
    for q in (-1, 1): tower(m, q * .42, -.02, .17, .44, z=T + .06); m.lathe(q * .20, -.02, T + .08, [(.045, 0), (.03, .02), (.03, .05), (.055, .07), (.05, .085), (0, .08)], 14, 'bronze', k=.1); m.lathe(q * .20, -.02, T + .16, [(.032, 0), (.02, .035), (0, .075)], 8, '#f59a35', k=.1)
    for i in range(4): m.box(0, -.14 - i * .05, T - .02, .34, .052, .10 * (1 - (i + .6) / 4) + .02, 'cut', k=.2)
    for q in (-1, 1): beast(m, .0, -.52 + q * .045, T + .06, -pi / 2 + .0, 2.0, 'bronze', 'bronze', horns='ox', neck=0)
    m.box(0, -.50, T - .02, .26, .28, .08, 'cut', k=.2); standing(m, 0, -.49, T + .20, .30, 'relief'); m.tube([(.05, -.55, T + .36), (.10, -.58, T + .44), (.08, -.59, T + .46), (.13, -.62, T + .54)], .006, 'gold', 5); person_row(m, [(-.24, -.54), (.26, -.50), (-.34, -.38), (.30, -.66), (-.14, -.72)], .095, T - .004)
    for i in range(12): a = -.2 + i * .32; pine(m, cos(a) * .92, .20 + sin(a) * .92, .05, .32 + .12 * rnd(i), i, i % 2 == 0); 
    return m, 1024

def melid():
    """Melid, now Arslantepe, the lion mound: two lions and a bearded king at the gate"""
    m = Model('melid'); m.hill(0, .28, .86, .22, 'earth', 31, 44, 7, .65, .06, .74); T = .215; ring(m, [(-.52, .02), (.52, .02), (.58, .46), (.0, .76), (-.58, .46)], .16, .06, .4, T - .01, .13, .27, 'mudbrick', 'cut'); court(m, 0, .36, T, .48, .36, .20, 0, 'mudwash', storey=1.5); [house(m, *p, T, .13, .11, .10, i * .7, 'mudwash', i, ladder=False) for i, p in enumerate(((-.38, .26), (.38, .26), (-.32, .50), (.34, .50)))]
    for q in (-1, 1): tower(m, q * .22, -.40, .20, .42, .22, .30, foot='cut'); lion(m, q * .115, -.53, 0, 1.05); wall(m, q * .22, -.34, q * .30, .0, .22, .07, .4, foot='cut')
    gate(m, 0, -.46, 0, .15, .26, depth=.08, room=1.5); m.box(-.36, -.62, 0, .10, .10, .04, 'cut', k=.1); standing(m, -.36, -.62, .04, .34, 'relief', hat=False); [god(m, q * (.40 + .09 * i), -.505, .02, .16, 'relief', 0, -q, arm='sign', robe=i % 2 == 1) for q in (-1, 1) for i in range(0)]
    person_row(m, [(-.06, -.70), (.08, -.68), (.30, -.66), (-.52, -.52)], .095); [m.tree([-.70, .60, .80, -.86, .74][i], [-.40, -.44, -.10, -.04, .20][i], 0, .30, 'blossom', i) for i in range(5)]; return m, 1024

def catalhoyuk():
    """Çatalhöyük, eight thousand years old when Rome was new: houses packed so tight that the roofs were the streets"""
    m = Model('catalhoyuk'); m.hill(0, .08, .96, .10, 'earth', 33, 42, 5, .8, .06, .84); T = .094; k = 0
    for j in range(5):
        for i in range(7):
            x = -.60 + i * .20 + .03 * sin(j * 2.1); y = -.40 + j * .24
            if (x / .78) ** 2 + ((y - .08) / .64) ** 2 > 1 or (i, j) in ((3, 1),): continue
            h = .13 + .07 * rnd(i, j + 3) + .05 * (1 - abs(j - 2) / 2); k += 1; w, d = .192, .232; m.box(x, y, T, w, d, h, ['mudpale', 'mudwash', '#efe4cc'][k % 3], 'roofmud', k=.3)
            with m.at(x, y, T + h):
                [m.box(0, q * (d / 2 - .008), -.002, w - .002, .014, .014, 'mudwash', k=.2) for q in (-1, 1)]; [m.box(q * (w / 2 - .008), 0, -.003, .014, d - .032, .013, 'mudwash', k=.2) for q in (-1, 1)]
                m.box(.045, .05, -.0015, .052, .052, .008, DARK, k=.1); [m.tube([(.045 + q * .013, .032, 0), (.045 + q * .013, .066, .085)], .0034, 'pale', 4) for q in (-1, 1)]; [m.tube([(.032, .032 + .0068 * r, .017 * r), (.058, .032 + .0068 * r, .017 * r)], .0026, 'pale', 4) for r in range(1, 5)]
                if k % 4 == 0: m.lathe(-.045, -.05, 0, [(.034, 0), (.034, .02), (.022, .038), (0, .044)], 10, 'mudbrick', k=.1); m.box(-.045, -.082, .004, .018, .008, .014, '#f0762a', k=.05)
                elif k % 4 == 1: m.box(-.04, -.03, .0, .07, .10, .006, 'kilim', k=.12)
                elif k % 4 == 2: m.lathe(-.045, -.04, 0, [(.032, 0), (.016, .02), (0, .028)], 9, 'wheat', k=.1)
                if k % 3 == 0: person(m, -.02, .055, 0, k, .085)
    with m.at(.0, -.555, T): m.box(0, .0, 0, .24, .05, .17, 'mudpale', k=.2); [m.lathe(q * .06, -.03, .10, [(.018, -.02), (.022, 0), (.012, .018), (0, .02)], 9, 'mudwash', k=.1) for q in (-1, 1)]; [m.tube([(q * .06 + s * .012, -.034, .108), (q * .06 + s * .046, -.045, .118), (q * .06 + s * .052, -.052, .148)], .006, '#5a4634', 5, r1=.002) for q in (-1, 1) for s in (-1, 1)]; m.box(0, -.027, .028, .20, .004, .035, 'trim', k=.1)
    person_row(m, [(-.14, -.66), (.16, -.67)], .09, T); [sheep(m, -.42 + i * .10, -.60 - .03 * (i % 2) - .05 * i, T * (1 if i < 3 else .95), i, .9) for i in range(4)]; field(m, .52, -.68, .34, .20, 'wheat', 5, .020, 6, turn=-.3); return m, 1024

def gordion():
    """Gordion: the great gate of the Phrygians, striped halls inside, and an ox cart tied with a famous knot"""
    m = Model('gordion'); m.hill(0, .20, .94, .12, 'dry', 35, 44, 6, .7, .06, .84); T = .115
    for q in (-1, 1): m.box(q * .28, -.36, T - .04, .30, .34, .42, 'cutpale', 'roofmud', k=.3, taper=.93); m.box(q * .28, -.36, T + .20, .295, .335, .02, '#a84a34', k=.2); merlons(m, q * .28 - .14, q * .28 + .14, -.36 - .148, T + .378, 5, .04, .02); [m.box(q * .28, -.36, T + .06 + .07 * i, .305 - .012 * i, .345 - .012 * i, .010, '#a84a34', k=.2) for i in range(2)]; wall(m, q * .42, -.26, q * .74, -.06, .24, .09, .8, T - .03, foot='cutpale'); wall(m, q * .74, -.06, q * .66, .52, .20, .08, .7, T - .03, foot='cutpale')
    wall(m, -.66, .52, .66, .52, .20, .08, .7, T - .03, foot='cutpale'); m.box(0, -.22, T, .28, .06, .26, 'timber', k=.2); gate(m, 0, -.262, T, .14, .21, mat='timber', depth=.03, room=1.9)
    for i, (x, w) in enumerate(((-.40, .22), (-.12, .24), (.17, .24), (.44, .22))):
        with m.at(x, .24, T): m.box(0, 0, 0, w, .40, .14, 'mudpale', k=.3); [m.box(0, 0, .02 + .05 * j, w * 1.01, .404, .010, 'timber', k=.15) for j in range(3)]; roofed(m, w, .40, .14, 'thatch' if i % 2 else 'redtile'); m.box(0, -.204, 0, .05, .012, .09, DARK, k=.1); m.ring(0, -.21, .115, .012, .010, .006, 10, 'gold', .1)
    with m.at(0, -.72, 0, .2):
        m.box(-.02, 0, .055, .20, .13, .014, 'timber', k=.12); [m.box(-.02, q * .06, .069, .20, .010, .045, 'pale', k=.1) for q in (-1, 1)]; [m.lathe(-.02 + 0, 0, 0, [(0, 0), (0, .001)], 3, 'pale')] if False else None
        for q in (-1, 1):
            with m.at(-.02, q * .078, .055, 0, 1, pi / 2): m.lathe(0, 0, -.007, [(.055, 0), (.055, .014), (0, .014)], 16, 'pale', k=.1); m.lathe(0, 0, -.010, [(.014, 0), (.014, .020), (0, .020)], 8, 'bronze', k=.1)
        m.tube([(.08, 0, .062), (.32, 0, .072)], .008, 'timber', 6); m.box(.32, 0, .066, .014, .15, .014, 'pale', k=.1); [m.ring(.27 + .008 * i, 0, .062 + .003 * (i % 2), .012, .006, .010, 9, '#d8b45a', .1) for i in range(5)]; [m.bush(.28, .012 * q, .078, .014, '#d8b45a', q, seg=7) for q in (-1, 0, 1)]
    ox(m, .46, -.74, 0, .3, 1.45); ox(m, .44, -.63, 0, .3, 1.45); person_row(m, [(-.24, -.72), (-.18, -.84), (.06, -.90), (0, -.46, T)], .10); [tuft(m, cos(i * .8) * .96, .2 + sin(i * .8) * .92, 0, .05, i) for i in range(8)]; return m, 1024
def roofed(m, w, d, h, mat):
    a, b, R = w / 2 + .02, d / 2 + .02, w * .42; m.face([(-a, -b, h), (0, -b, h + R), (0, b, h + R), (-a, b, h)][::-1], mat, k=.22); m.face([(a, -b, h), (a, b, h), (0, b, h + R), (0, -b, h + R)], mat, k=.22); [m.both([(-w / 2, q * d / 2, h), (w / 2, q * d / 2, h), (0, q * d / 2, h + R * .92)], 'mudpale', .2) for q in (-1, 1)]; m.tube([(0, -b, h + R), (0, b, h + R)], .010, 'timber', 5); m.box(0, 0, h - .006, w + .03, d + .03, .008, 'timber', k=.2)

def column(m, x, y, z, h, r, mat='marble', broken=False):
    m.lathe(x, y, z, [(r * 1.5, 0), (r * 1.5, r * .5), (r * 1.1, r * .8), (r, r * 1.1), (r * .88, h * (.6 if broken else 1) - r * 2)] + ([(0, h * .55)] if broken else []), 12, mat, k=.25, plan=lambda a: 1 - .05 * abs(cos(a * 5)))
    if not broken: m.lathe(x, y, z + h - r * 2, [(r * .88, 0), (r * 1.2, r * .6), (r * 1.6, r * 1.3), (0, r * 1.3)], 12, mat, k=.2); m.box(x, y, z + h - r * .7, r * 3.2, r * 3.2, r * .7, mat, k=.2)

def perge():
    """Perge, the Parha of the bronze tablet: two round towers, a street of columns with a stream down the middle, and oleanders"""
    m = Model('perge'); m.box(0, 0, 0, 1.24, 1.50, .025, 'cutpale', k=.35)
    for q in (-1, 1):
        m.lathe(q * .30, -.52, .02, [(.19, 0), (.175, .20), (.175, .42), (.19, .43), (.19, .455), (.165, .455), (.165, .43), (0, .43)], 24, 'cutpale', k=.3); m.ring(q * .30, -.52, .25, .172, .012, .02, 24, 'marble', .2); [m.box(q * .30 + cos(a) * .176, -.52 + sin(a) * .176, .32, .03, .012, .05, DARK, turn=a + pi / 2, k=.1) for a in (-2.4, -1.57, -.75)]; wall(m, q * .46, -.46, q * .62, -.40, .30, .07, .98, foot='cutpale')
        for i in range(8): column(m, q * .17, -.24 + i * .13, .025, .24, .020, broken=(i * 3 + q) % 7 == 2)
        for i in range(2): m.box(q * .17, -.11 + i * .39, .265, .04, .30, .025, 'marble', k=.2)
        for i in range(4): m.box(q * .36, -.18 + i * .24, .024, .22, .20, .15, 'cutpale', k=.3); m.face([(q * .36 - .12, -.29 + i * .24, .174), (q * .36 + .12, -.29 + i * .24, .174), (q * .36 + .12, -.18 + i * .24, .235), (q * .36 - .12, -.18 + i * .24, .235)], 'redtile', k=.2); m.face([(q * .36 - .12, -.18 + i * .24, .235), (q * .36 + .12, -.18 + i * .24, .235), (q * .36 + .12, -.07 + i * .24, .174), (q * .36 - .12, -.07 + i * .24, .174)], 'redtile', k=.2)
    m.slab([(-.13, .02), (.13, .02), (.13, .34), (-.13, .34)], [[(-.06, .02)] + [(-.06 * cos(pi * i / 8), .20 + .06 * sin(pi * i / 8)) for i in range(9)] + [(.06, .02)]], .08, 'marble', k=.2) if False else None
    with m.at(0, -.38, .025): m.slab([(-.13, 0), (.13, 0), (.13, .34), (-.13, .34)], [[(-.06, 0)] + [(-.06 * cos(pi * i / 8), .19 + .06 * sin(pi * i / 8)) for i in range(9)] + [(.06, 0)]], .07, 'marble', k=.2)
    m.box(0, .26, .024, .11, .98, .02, 'marble', k=.2); m.water([(-.04, -.22), (.04, -.22), (.04, .74), (-.04, .74)], .048, 'melt'); [m.box(0, -.10 + i * .2, .03, .10, .014, .022, 'marble', k=.1) for i in range(5)]
    person_row(m, [(.10, .0), (-.10, .20), (.11, .42), (-.04, -.64), (.10, -.68)], .085, .026); [m.bush([-.56, .56, -.54, .55, -.1, .12][i], [-.66, -.64, .66, .68, -.70, .70][i], .02, .05, ['#d8688a', 'citrus'][i % 2], i) for i in range(6)]; [pine(m, [-.70, .72, .70][i], [.4, .3, -.2][i], 0, .34, i) for i in range(3)]; return m, 1024

def tarhuntassa():
    """a castle of Tarhuntassa above the southern sea, its king carved at the gate; nobody has yet found the city itself"""
    m = Model('tarhuntassa'); m.hill(0, .14, .82, .50, 'cragwarm', 37, 46, 12, .60, .24, .56); T = .48; ring(m, [(-.34, -.12), (.02, -.20), (.38, -.08), (.40, .30), (.02, .48), (-.36, .34)], .17, .06, .55, T - .02, .13, .27); court(m, .02, .16, T, .34, .28, .16, 0, storey=1.6)
    for i in range(12): t = i / 11; m.box(-.44 + .30 * t, -.80 + .56 * t, 0, .12, .07, .03 + .44 * t ** .9, 'cut', k=.2, turn=-.3)
    with m.at(.34, -.62, 0): m.box(0, .02, 0, .34, .08, .40, 'cragwarm', k=.4, taper=.9); god(m, 0, -.022, .03, .30, 'relief', 0, -1, arm='mace'); sundisc(m, .02, -.024, .345, .16)
    person_row(m, [(.26, -.76), (.42, -.78), (-.52, -.88)], .10); [beast(m, [-.70, -.62, .66, .74][i], [-.40, -.52, -.30, -.42][i], 0, i, 1.0, '#6e5238', '#4b3826', horns='goat', neck=.8) for i in range(4)]; [pine(m, cos(a) * .88, .14 + sin(a) * .86, 0, .26 + .1 * rnd(i), i) for i, a in enumerate((-.2, .3, .9, 1.6, 2.2, 2.8, 3.3))]; return m, 1024

def karatepe():
    """Karatepe in the hills above Adana: a gate lined with stories in stone, with one text in two languages that helped people read Luwian"""
    m = Model('karatepe'); m.hill(0, .18, .98, .16, 'oak', 39, 44, 6, .7, .08, .80); T = .155
    for q in (-1, 1): tower(m, q * .32, -.28, .24, .42, .26, .40, T - .02, foot='basalt'); wall(m, q * .44, -.24, q * .74, -.06, .24, .09, .5, T - .02, foot='basalt'); wall(m, q * .17, -.16, q * .17, .20, .22, .06, .74, T - .01, foot='basalt'); wall(m, q * .74, -.06, q * .58, .58, .20, .08, .5, T - .02, foot='basalt'); lion(m, q * .165, -.44, T, .95, 0, '#7a7d86')
    wall(m, -.58, .58, .58, .58, .20, .08, .5, T - .02, foot='basalt'); m.box(0, .0, T - .004, .27, .80, .010, 'cutpale', k=.3)
    for q in (-1, 1):
        for i in range(5):
            with m.at(q * .131, -.10 + i * .065, T + .01, q * pi / 2 * -1): m.box(0, .004, 0, .060, .014, .13, '#767a84', k=.1); god(m, 0, 0, .008, .11, '#a3a6ae', 0, 1 if i % 2 else -1, i % 3 == 2, arm='none') if i % 2 == 0 else [m.box(-.018 + .009 * a, -.004, .02 + .017 * b, .005, .006, .010, '#c3c6cc', k=.05) for a in range(5) for b in range(6)]
    standing(m, 0, .30, T + .10, .28, '#8a8d96', hat=False); m.box(0, .30, T, .16, .16, .10, 'basalt', k=.15); [house(m, *p, T, .15, .13, .11, .3 * i, 'mudwash', i) for i, p in enumerate(((-.42, .30), (.42, .28), (-.36, .08), (.38, .06)))]
    person_row(m, [(-.04, -.02), (.05, .10), (0, -.52), (.12, -.60)], .09, T); [pine(m, cos(a) * .92, .18 + sin(a) * .92, .02, .30 + .12 * rnd(i), i) for i, a in enumerate((-.3, .1, .6, 1.1, 1.6, 2.2, 2.7, 3.2))]; return m, 1024

def marqas():
    """Marqas: the citadel of Gurgum on its mound, and a stone lion with a king's whole family tree written over its body"""
    m = Model('marqas'); m.hill(0, .26, .84, .34, 'earth', 41, 46, 9, .66, .08, .68); T = .335; ring(m, [(-.44, .0), (.0, -.12), (.44, .0), (.50, .42), (.0, .70), (-.50, .42)], .16, .06, .5, T - .02, .12, .25, foot='basalt'); court(m, 0, .30, T, .42, .32, .17, 0, storey=1.6); [house(m, *p, T, .12, .11, .10, i, 'mudpale', i, ladder=False) for i, p in enumerate(((-.32, .16), (.32, .16), (.32, .42), (-.32, .42)))]
    with m.at(.40, -.62, 0):
        m.box(0, 0, 0, .62, .24, .06, 'basalt', k=.2); m.tube([(.20, 0, .24), (.0, 0, .25), (-.10, 0, .26)], .085, '#6d7079', 12, k=.2); m.bush(.20, 0, .165, .086, '#6d7079', 3, seg=12)
        with m.at(-.10, 0, .06, -pi / 2): lion(m, 0, 0, 0, 1.35, 0, '#6d7079')
        for q in (-1, 1): m.tube([(.20, q * .05, .22), (.23, q * .055, .13), (.20, q * .055, .07)], .036, '#6d7079', 8); [m.box(.02 + .024 * a, q * .083, .20 + .022 * b, .013, .012, .011, '#d5d2c6', k=.05) for a in range(8) for b in range(4)]
        m.tube([(.28, 0, .26), (.34, 0, .18), (.31, 0, .08)], .014, '#6d7079', 6)
    for i in range(6): m.box(-.22 + .02 * i, -.66 + .075 * i, 0, .16, .08, T * (i + .8) / 6, 'cut', k=.2)
    person_row(m, [(.02, -.72), (.34, -.84), (-.46, -.76), (.58, -.82)], .10); [m.tube([(-.86 + .01 * i, -.30 + .06 * i, .16), (-.86 + .01 * i, -.30 + .06 * i, .05)], .012, '#b8231f', 5, r1=.003) for i in range(6)]; m.tube([(-.86, -.32, .165), (-.80, .04, .165)], .004, '#c9b98c', 4); [m.tube([(-.86 + .06 * i, -.32 + .36 * i, 0), (-.86 + .06 * i, -.32 + .36 * i, .175)], .008, 'timber', 5) for i in range(2)]; [oak(m, [.84, .90, -.80][i], [-.10, .24, .30][i], 0, .24, i) for i in range(3)]; return m, 1024

def carchemish():
    """Carchemish on the Euphrates: the long wall of carved slabs, black stone and white by turns, and a stair up to the citadel"""
    m = Model('carchemish'); m.hill(.34, .52, .56, .42, 'earth', 43, 42, 10, .62, .08, .64); T = .41; ring(m, [(.04, .36), (.38, .22), (.64, .42), (.60, .74), (.20, .80)], .14, .055, .5, T - .02, .11, .22, foot='basalt'); court(m, .36, .54, T, .30, .24, .15, 0)
    m.box(-.10, -.10, 0, 1.44, .74, .03, 'cutpale', k=.3); wall(m, -.80, .20, -.02, .20, .30, .10, .60, .02, foot='cutpale')
    for i in range(11): x = -.77 + i * .072; m.box(x, .128, .03, .068, .02, .145, 'cutpale' if i % 2 else '#4c4f57', k=.15); god(m, x, .120, .04, .125, '#e9e6dc' if i % 2 == 0 else '#5b5e67', 0, 1, i % 3 == 1, i, 'sign' if i % 3 == 0 else 'none')
    for i in range(9): m.box(.18, -.12 + i * .055, .02, .32, .057, .045 * (i + 1), 'cut', k=.25)
    for q in (-1, 1): m.box(.18 + q * .19, .10, .02, .05, .52, .20, 'basalt', k=.2); lion(m, .18 + q * .19, -.20, .03, .80, 0, '#5b5e67')
    m.box(-.46, -.18, .03, .20, .14, .05, 'basalt', k=.15); [beast(m, -.46, -.18 + q * .035, .08, -pi / 2, 1.3, '#5b5e67', '#5b5e67', horns='ox', neck=0) for q in ()]; standing(m, -.46, -.17, .08, .34, '#5b5e67')
    m.box(-.10, -.50, 0, 1.44, .09, .14, 'cyclopsmall', k=.25); m.prism([(-.98, -1.02), (.84, -1.02), (.84, -.55), (-.98, -.55)], 0, .012, 'earth', k=.3); m.water([(-.97, -1.01), (.83, -1.01), (.83, -.548), (-.97, -.548)], .018, 'deep')
    for i in range(3): boat(m, -.60 + i * .52, -.74 - .08 * (i % 2), .1 * i, i, .32, .06)
    [house(m, *p, .03, .17, .14, .12 + .06 * (i % 2), .1 * i, ['mudwash', 'mudpale'][i % 2], i, 1 + i % 2) for i, p in enumerate(((-.70, -.34), (-.22, -.36), (.48, -.30), (.56, -.02)))]; person_row(m, [(-.62, .02), (-.30, .02), (-.10, .0), (.18, -.26), (.04, -.34), (-.44, -.32)], .09, .032); [poplar(m, [-.90, -.90, .80][i], [-.1, .34, -.36][i], 0, .42, i) for i in range(3)]; return m, 1536

# ---------- the pieces that stand all over the board ----------
def castle1():
    """a Hittite fort: four towers of mud brick on fitted stone, round a hall"""
    m = Model('castle1'); P = [(-.40, -.36), (.40, -.36), (.40, .38), (-.40, .38)]; m.box(0, 0, 0, .8, .74, .02, 'cutpale', k=.3); ring(m, P, .24, .08, .42, 0, .20, .42); [tower(m, q * .115, -.38, .13, .38, .15) for q in (-1, 1)]; gate(m, 0, -.445, 0, .10, .17, depth=.05); court(m, 0, .08, .02, .40, .36, .24, 0, storey=1.5); m.tube([(0, .20, .36), (0, .20, .70)], .007, 'timber', 5); m.both([(.007, .20, .69), (.20, .21, .67), (.18, .21, .57), (.007, .20, .56)], 'kilim', .16); return m, 1024
def castle2():
    """a mountain fort on grey rock"""
    m = Model('castle2'); m.hill(0, .04, .62, .26, 'crag', 45, 34, 8, .75, .2, .62); T = .25; P = [(-.32, -.18), (.30, -.20), (.36, .20), (.0, .36), (-.36, .20)]; ring(m, P, .19, .07, .5, T - .02, .16, .31); tower(m, 0, .08, .24, .44, z=T); [m.box(.05, -.30 - i * .05, 0, .12, .055, (T - .02) * (1 - (i + .4) / 6), 'cut', k=.2) for i in range(6)]; gate(m, .05, -.25, T - .01, .09, .14, depth=.05); [pine(m, cos(2.9 + i * .9) * .60, .04 + sin(2.9 + i * .9) * .58, 0, .24, i) for i in range(7) if i != 2]; return m, 1024
def house1():
    """a flat-roofed house of stone, timber and mud plaster"""
    m = Model('house1'); house(m, 0, 0, 0, .40, .32, .25, 0, 'mudwash', 1, 2); house(m, .30, .06, 0, .22, .22, .15, 0, 'mudpale', 3, ladder=False); pithos(m, -.10, -.24, 0, .08); pithos(m, -.02, -.22, 0, .065); tuft(m, .36, -.16, 0, .05, 1, 'oak'); return m, 512
def house2():
    """a house with a yard and a vine shade on the roof"""
    m = Model('house2'); house(m, -.06, .06, 0, .36, .30, .16, 0, 'mudpale', 2); m.box(-.12, .10, .158, .20, .18, .12, 'mudwash', 'roofmud', k=.25); [m.tube([(.06 + a * .07, .0 + b * .08, .158), (.06 + a * .07, .0 + b * .08, .26)], .005, 'timber', 4) for a in (-1, 1) for b in (-1, 1)]; m.box(.06, .0, .258, .19, .20, .010, 'thatch', k=.12)
    for a, b, c, d in ((.13, -.12, .322, -.12), (.345, -.105, .345, .20)): m.box((a + c) / 2, (b + d) / 2, 0, math.hypot(c - a, d - b), .03, .06 + .002 * (a > .2), 'cyclopsmall', k=.15, turn=math.atan2(d - b, c - a))
    donkey(m, .24, .04, 0, 1.2, 1.0); jar(m, -.24, -.14, 0, .06); return m, 512
def town():
    """a walled town of the plateau"""
    m = Model('town'); m.hill(0, .02, .74, .07, 'dry', 47, 34, 4, .8, .05, .84); T = .066; n = 8; ring(m, [(cos(i * 2 * pi / n + .39) * .56, .02 + sin(i * 2 * pi / n + .39) * .52) for i in range(n)], .14, .055, .45, T - .01, .11, .23); court(m, .0, .12, T, .28, .24, .15, 0, storey=1.6); [house(m, cos(a) * .36, .02 + sin(a) * .33, T, .14, .12, .09 + .06 * (i % 2), a + pi / 2, ['mudwash', 'mudpale'][i % 2], i, ladder=False) for i, a in enumerate((.2, .9, 2.2, 2.9, 3.7, 5.6))]; gate(m, 0, -.53, T, .09, .12, depth=.04); person_row(m, [(-.06, -.24), (.08, -.28), (.0, -.40)], .07, T); return m, 1024
def village():
    """a village: flat roofs, a threshing floor and a walnut tree"""
    m = Model('village'); [house(m, x, y, 0, w, .16, h, t, ['mudwash', 'mudpale', '#e6d6b8'][i % 3], i, 1 + (h > .17)) for i, (x, y, w, h, t) in enumerate(((-.36, .20, .22, .20, .2), (-.06, .30, .20, .13, -.1), (.26, .22, .24, .19, .15), (-.34, -.12, .18, .12, .4), (.40, -.08, .20, .13, -.3)))]; m.lathe(.02, -.10, 0, [(.13, 0), (.13, .014), (.12, .014), (0, .012)], 20, 'cutpale', k=.2); m.lathe(.02, -.10, .013, [(.09, 0), (.03, .02), (0, .03)], 12, 'wheat', k=.15); ox(m, .10, -.06, .013, 2, 1.0); oak(m, -.10, .06, 0, .32, 2); oak(m, .52, .20, 0, .24, 4); person_row(m, [(-.12, -.18), (.20, -.20), (.0, -.28)], .078); return m, 1024
def farm():
    """barley and vines beside a farmhouse"""
    m = Model('farm'); field(m, -.22, .12, .44, .48, 'wheat', 7, .020, 1, sq=1.5); field(m, .26, .12, .36, .48, 'oak', 4, .032, 2); house(m, .02, -.32, 0, .24, .18, .13, .05, 'mudwash', 1); oak(m, .30, -.32, 0, .26, 1); m.lathe(-.28, -.34, 0, [(.07, 0), (.075, .06), (.03, .13), (0, .15)], 12, 'thatch', k=.15); person(m, -.12, -.20, 0, 1, .085); ox(m, .20, -.22, 0, .4, 1.0); return m, 768
def mine():
    """a copper mine with its spoil heap and a smelting fire"""
    m = Model('mine')
    def rock(u, v):
        a = pi * (1.02 - 1.04 * u) + pi; n = fbm(cos(a) * 1.8 + 3, sin(a) * 1.8 + v * 1.5, 2, 31, 5); r = (1 - v) ** .72 * (1 + .30 * n); return (cos(a) * .52 * r - .02, .20 + sin(a) * (.36 if sin(a) < 0 else .40) * r, .46 * v ** .9 * (1 + .22 * n) + .02 * sin(v * 24) * (1 - v))
    m.mesh(lambda u, v: rock(u * 1.923, v * .985), 56, 22, 'crag', k=.5)
    with m.at(-.12, -.165, 0): m.box(0, 0, 0, .15, .02, .13, DARK, k=.1); [m.tube([(q * .08, -.014, 0), (q * .07, -.014, .14)], .012, 'timber', 6) for q in (-1, 1)]; m.tube([(-.10, -.014, .145), (.10, -.014, .145)], .014, 'timber', 6)
    [boulder(m, .36 + .09 * cos(i * 2.4) * (i > 0), -.32 + .08 * sin(i * 2.4) * (i > 0), .03 * (i == 0), .075 - .006 * i, ['#4d8f7c', '#6f8f84', 'crag'][i % 3], i) for i in range(7)]; m.lathe(-.40, -.32, 0, [(.075, 0), (.05, .12), (.035, .15), (.026, .15), (0, .13)], 14, 'mudbrick', k=.2); m.lathe(-.40, -.32, .13, [(.022, 0), (.012, .04), (0, .07)], 7, '#f58a2a', k=.1); [m.lathe(.0 + i * .09, -.34, 0, [(.026, 0), (.036, .034), (0, .03)], 9, 'thatch', k=.1) for i in range(2)]; person_row(m, [(-.10, -.26), (.18, -.26), (-.28, -.34)], .085); return m, 768
def stall():
    """a market stall under a woven shade: tin, cloth, jugs and grain"""
    m = Model('stall'); [m.tube([(a * .2, b * .13, 0), (a * .2, b * .13, .24 + .03 * b)], .009, 'timber', 5) for a in (-1, 1) for b in (-1, 1)]; m.both([(-.24, -.18, .2), (.24, -.18, .2), (.24, .16, .275), (-.24, .16, .275)], 'kilim', .3); m.box(0, -.06, 0, .38, .12, .09, 'timber', k=.15); [jar(m, -.14 + i * .06, -.06, .09, .055, ['clay', 'gold', 'clay'][i]) for i in range(3)]; m.tube([(.04, -.06, .105), (.16, -.06, .105)], .016, 'kilimblue', 8); m.tube([(.05, -.03, .125), (.15, -.03, .125)], .015, 'trim', 8); [m.lathe(-.20 + i * .075, -.20, 0, [(.028, 0), (.034, .03), (.026, .045), (0, .04)], 9, 'felt', k=.1) for i in range(4)]; person(m, 0, .06, 0, 0, .1); person(m, .10, -.28, 0, 4, .1, pi); return m, 512
def shrine():
    """a standing stone of the storm god, with a bowl for offerings"""
    m = Model('shrine'); m.box(0, .02, 0, .30, .22, .05, 'cut', k=.2); m.box(0, .04, .05, .20, .06, .40, 'carved', k=.25, taper=.9); god(m, 0, .012, .07, .30, 'relief', 0, 1, arm='mace'); sundisc(m, 0, .010, .39, .16); m.lathe(0, -.10, 0, [(.03, 0), (.02, .03), (.04, .06), (.036, .07), (0, .062)], 12, 'cut', k=.1); m.lathe(0, -.10, .062, [(.02, 0), (.012, .025), (0, .05)], 7, '#f59a35', k=.1); [tuft(m, q * .19, .06, 0, .04, q) for q in (-1, 1)]; return m, 512
def ruin():
    """a mound where a city was: stone foundations, and jars nobody came back for"""
    m = Model('ruin'); m.hill(0, .04, .58, .12, 'dry', 49, 30, 6, .9, .1, .66); T = .114; [m.box(x, y, T - .02, w, d, .05 + .05 * rnd(i), 'cyclopsmall', k=.2) for i, (x, y, w, d) in enumerate(((-.16, .18, .30, .05), (-.30, .04, .05, .30), (.0, -.08, .05, .20), (.16, .10, .26, .05), (.28, .0, .05, .24), (-.16, -.12, .26, .05)))]; [pithos(m, .10 + .07 * i, -.02 + .03 * (i % 2), T - .01, .09) for i in range(3)]; [boulder(m, cos(i * 1.4) * .5, .04 + sin(i * 1.4) * .46, .02, .04, 'crag', i) for i in range(6)]; tuft(m, -.12, .04, T, .05, 1); tuft(m, .2, .24, T - .02, .05, 3); return m, 512
