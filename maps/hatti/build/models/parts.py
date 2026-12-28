"""Pieces that the Hatti models share: walls of fitted stone under mud plaster, the parabolic gate, lions and sphinxes, carved gods, pines, animals and people."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from kit import *

_box = Model.box
def _uneven(s, x, y, z, w, d, h, *a, **k): s.boxes = getattr(s, 'boxes', 0) + 1; return _box(s, x, y, z, w, d, h + .0004 * (s.boxes % 6), *a, **k)  # no two tops at one height: faces that share a plane bake black
Model.box = _uneven

DARK = '#241d1f'
CLOTHES = ['#8f3b25', '#e6d8b8', '#2f5a72', '#c08a34', '#5a6b4a', '#6b4a62']

def person(m, x, y, z, c=0, h=.085, turn=0):
    """someone at work, in a long belted robe: every third one wears the tall Hittite cap"""
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.015, .034), (.0125, .038), (.0175, .058), (.007, .066)], 8, CLOTHES[c % 6], k=.1); m.lathe(0, 0, .064, [(.006, 0), (.0105, .009), (.009, .018), (.0075, .02), (.0, .043)] if c % 3 == 0 else [(.006, 0), (.0105, .009), (.009, .019), (0, .024)], 8, ['#ddb866', '#2a1c18', '#5a2a1e', '#3a2a22'][c % 4], k=.1); m.box(0, -.0085, .07, .011, .005, .010, '#b9805a')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTHES[c % 6], 5)

# ---------- walls ----------
def merlons(m, x0, x1, y, z, n, h, d, mat='mudpale', fill=.74, trim=None):
    """the round-headed triangles that crowned Hittite walls, known from their clay models of towers"""
    n = max(1, n); w = (x1 - x0) / n
    for i in range(n):
        with m.at(x0 + w * (i + .5), y - d / 2, z): a = w * fill / 2; m.slab([(-a, -.004), (a, -.004), (a * .92, h * .22), (a * .62, h * .62), (a * .26, h * .94), (0, h), (-a * .26, h * .94), (-a * .62, h * .62), (-a * .92, h * .22)], [], d, mat, k=.25)
        if trim: m.box(x0 + w * (i + .5), y - d / 2 - .002, z + h * .2, a * .5, .004, h * .22, trim, k=.1)

def beams(m, x0, x1, y, z, n, r=.007, out=.02):
    """the ends of the roof beams, showing in a row"""
    for i in range(n): m.box(x0 + (x1 - x0) * (i + .5) / n, y, z, r * 1.7, out, r * 1.7, 'timber', k=.1)

def wall(m, x0, y0, x1, y1, h, t=.08, stone=.36, z=0, both=True, wash='mudwash', step=.052, foot='cyclop'):
    """a stretch of city wall: fitted stone below, mud brick and plaster above, a walk along the top"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        m.box(0, 0, 0, L + t * .5, t * 1.3, h * stone, foot, k=.3, taper=.985); m.box(0, 0, h * stone - .002, L + t * .3, t, h * (1 - stone), wash, 'roofmud', k=.3, taper=.99)
        n = max(1, round(L / step))
        for s in ((-1, 1) if both else (-1,)): merlons(m, -L / 2, L / 2, s * (t / 2 - .010), h - .002, n, .036, .016); m.box(0, s * (t / 2 + .001), h * .83, L, .006, .012, 'trim', k=.12); beams(m, -L / 2, L / 2, s * (t / 2 + .003), h * .905, max(2, round(L / .05)))

def tower(m, x, y, w, h, d=None, stone=.32, z=0, turn=0, wash='mudwash', win=True, foot='cyclop'):
    """a flat-roofed tower standing forward of the wall, with windows high up"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * 1.08, d * 1.08, h * stone, foot, k=.3, taper=.98); m.box(0, 0, h * stone - .002, w, d, h * (1 - stone), wash, 'roofmud', k=.3, taper=.975); m.box(0, 0, h * .8, w * 1.02, d * 1.02, .014, 'trim', k=.12); m.box(0, 0, h - .012, w * 1.1, d * 1.1, .022, wash, 'roofmud', k=.3)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                merlons(m, -a * .55, a * .55, -b * .55 + .010, h + .008, max(2, round(a / .055)), .042, .018); beams(m, -a * .5, a * .5, -b * .5 - .006, h - .032, max(2, round(a / .036)), .0065, .03)
                if win:
                    for q in ((-1, 1) if a > .13 else (0,)): m.box(q * a * .22, -b / 2 * .985, h * .62, .02, .008, .04, DARK, k=.1); m.box(q * a * .22, -b / 2 * .985 - .002, h * .62 + .04, .032, .012, .007, 'timber', k=.1)

def par(w, h, n=9, base=0, x=0):
    """the outline of a Hittite gateway: a tall parabola of two leaning stones"""
    return [(x + w / 2 * q, base + h * (1 - abs(q) ** 2.5)) for q in [-1 + 2 * i / (2 * n) for i in range(2 * n + 1)]]

def gate(m, x, y, z, w, h, turn=0, mat='cut', depth=.1, back=DARK, room=1.7, leaves=False):
    """the gateway stones; back: what is seen through it"""
    with m.at(x, y, z, turn):
        a = w * room / 2; m.slab([(-a, 0), (a, 0), (a * .97, h * 1.06), (a * .7, h * 1.17), (-a * .7, h * 1.17), (-a * .97, h * 1.06)], [par(w, h)], depth, mat, k=.3, back=back)
        for q in (-1, 1):
            m.box(q * w * .57, -.004, 0, w * .10, .02, h * .62, 'relief', k=.2, taper=.8)
        if leaves:
            for q in (-1, 1):
                with m.at(q * w * .47, depth * .3, 0, -q * 1.15): m.slab([(0, .004), (-q * w * .44, .004), (-q * w * .44, h * .93), (-q * w * .2, h * .8), (0, h * .35)], [], .012, 'timber', k=.2)

# ---------- carved beasts and gods ----------
def lion(m, x, y, z, k=1, turn=0, mat='relief', mouth=True):
    """the front half of a lion growing out of a gate stone, facing -y: a broad roaring head, a ruff and two square paws"""
    with m.at(x, y, z, turn, k):
        m.lathe(0, .02, 0, [(.062, 0), (.066, .05), (.066, .12), (.05, .165), (0, .175)], 12, mat, k=.2)
        for q in (-1, 1): m.tube([(q * .038, -.03, .1), (q * .04, -.05, .05), (q * .04, -.052, .012)], .021, mat, 8, k=.2); m.box(q * .04, -.075, 0, .042, .06, .024, mat, k=.15, bev=.004)
        with m.at(0, -.030, .162, 0, 1, pi / 2): m.lathe(0, 0, 0, [(.050, -.03), (.074, -.008), (.080, .010), (.060, .024), (0, .026)], 24, mat, k=.2, plan=lambda a: 1 + .09 * cos(a * 12))   # the mane, in rays
        m.lathe(0, -.066, .128, [(.016, 0), (.038, .012), (.046, .034), (.040, .058), (.022, .072), (0, .076)], 12, mat, k=.2)
        m.tube([(0, -.085, .166), (0, -.120, .160), (0, -.134, .157)], .0225, mat, 9, k=.15, r1=.017); m.box(0, -.151, .163, .017, .010, .010, '#6d6a68', k=.1); m.tube([(0, -.085, .134), (0, -.122, .131)], .018, mat, 8, k=.15, r1=.013); m.box(0, -.112, .139, .027, .040, .010, '#6a2a24', k=.1) if mouth else None
        for q in (-1, 1): m.bush(q * .021, -.104, .182, .0075, '#f4eee0', 1, seg=6); m.bush(q * .021, -.111, .1835, .0038, '#1c1a1e', 1, seg=5); m.bush(q * .046, -.056, .212, .015, mat, 2, seg=7); m.box(q * .010, -.138, .1405, .005, .005, .009, '#f4eee0', k=.1) if mouth else None

def sphinx(m, x, y, z, k=1, turn=0, mat='relief', wings=True):
    """a gate sphinx: a woman's calm face between curling locks, a lion's paws, and wings folded back"""
    with m.at(x, y, z, turn, k):
        m.lathe(0, .015, 0, [(.056, 0), (.06, .1), (.056, .17), (.034, .205), (.022, .215)], 12, mat, k=.2)
        for q in (-1, 1): m.tube([(q * .034, -.02, .12), (q * .034, -.045, .06), (q * .034, -.046, .01)], .018, mat, 8, k=.2); m.box(q * .034, -.068, 0, .036, .052, .02, mat, k=.15, bev=.004)
        m.lathe(0, -.016, .195, [(.018, 0), (.034, .016), (.04, .045), (.036, .068), (.024, .084), (0, .09)], 12, mat, k=.2); m.box(0, -.054, .226, .009, .012, .016, mat, k=.1); m.box(0, -.0525, .2165, .018, .006, .004, '#7a4038', k=.05)
        for q in (-1, 1): m.box(q * .0145, -.0515, .240, .010, .006, .005, '#26323c', k=.05); m.tube([(q * .036, -.012, .27), (q * .049, -.02, .235), (q * .046, -.026, .195), (q * .032, -.044, .165), (q * .018, -.050, .172), (q * .022, -.052, .184)], .0105, mat, 7, k=.1)
        m.lathe(0, -.01, .277, [(.038, 0), (.042, .01), (.03, .026), (0, .034)], 12, mat, k=.1)
        if wings:
            for q in (-1, 1):
                for i in range(5): m.tube([(q * .05, .0, .10 + i * .017), (q * (.095 + .004 * i), .035, .13 + i * .022), (q * (.105 + .006 * i), .09, .155 + i * .027)], .010, mat, 5, k=.1, r1=.004)

def sundisc(m, x, y, z, w, mat='relief', col='gold', turn=0):
    """the winged sun, the sign of the Hittite kings"""
    with m.at(x, y, z, turn):
        with m.at(0, 0, 0, 0, 1, pi / 2): m.lathe(0, 0, 0, [(w * .1, 0), (w * .1, .010), (w * .07, .014), (0, .015)], 16, col, k=.1)
        for q in (-1, 1):
            for i in range(4): L = w * (.5 - .075 * i); m.box(q * (w * .08 + (L - w * .08) / 2), .001 * i, w * (.035 - .042 * i), L - w * .08, .012 - .001 * i, w * .034, mat, k=.1)

def god(m, x, y, z, h, mat='relief', turn=0, face=1, robe=False, seed=0, arm='mace', col=None):
    """a carved figure walking, seen from the side as at Yazılıkaya: tall horned cap, kilt or pleated robe, curled shoes. It stands .02 out of the wall at y = 0"""
    with m.at(x, y, z, turn, h):
        n = [0]
        def P(pts, i=0, c=None):  # each piece lies a hair further out than the one before it
            n[0] += 1
            with m.at(0, -(.010 * i + .0035 * n[0]) * (.2 / h) ** .5, 0): m.slab([(face * a, b) for a, b in pts], [], .030 / h ** .5, c or mat, k=.4)
        if robe:
            P([(-.13, .02), (.12, .02), (.10, .30), (.075, .45), (-.065, .45), (-.11, .3)]); [P([(-.115 + j * .042, .03), (-.103 + j * .042, .03), (-.070 + j * .025, .42), (-.080 + j * .025, .42)], 2) for j in range(6)]; P([(.10, 0), (.19, 0), (.20, .035), (.17, .028), (.1, .035)])
            P([(-.075, .70), (.075, .70), (.085, .88), (.05, .885), (0, .89), (-.05, .885), (-.085, .88)])   # the flat crown of a goddess, like a city wall
            for j in range(4): P([(-.075 + j * .042, .88), (-.05 + j * .042, .88), (-.05 + j * .042, .915), (-.075 + j * .042, .915)])
        else:
            for s, a in ((0, .07), (1, -.09)): P([(a - .035, .03), (a + .04, .03), (.055 - s * .05, .30), (-.03 - s * .03, .30)], s); P([(a - .035, 0), (a + .09, .008), (a + .115, .045), (a + .07, .035), (a - .035, .04)], s)
            P([(-.10, .26), (.11, .24), (.075, .45), (-.065, .45)], 1); P([(-.05, .70), (.075, .70), (.062, .80), (.036, .92), (.006, 1.0), (-.022, .93), (-.045, .80)]); [P([(.05 - j * .008, .76 + j * .055), (.09 - j * .010, .775 + j * .055), (.088 - j * .010, .795 + j * .055), (.046 - j * .008, .775 + j * .055)], 1) for j in range(3)]
        P([(-.075, .43), (.075, .43), (.115, .60), (.04, .635), (-.04, .635), (-.105, .60)], 1); P([(-.052, .60), (.03, .60), (.062, .645), (.082, .665), (.056, .71), (-.05, .71)], 2)
        P([(.07, .60), (.09, .56), (.18, .60), (.235, .66), (.215, .685), (.165, .635)], 3); P([(-.07, .60), (-.105, .57), (-.16, .47), (-.06, .42), (-.055, .445), (-.12, .48)], 3)
        if arm == 'mace': P([(.215, .56), (.235, .56), (.245, .80), (.225, .80)], 2); P([(.205, .79), (.262, .79), (.262, .84), (.205, .84)], 3, col or 'gold')
        elif arm == 'sign': P([(.21, .71), (.28, .71), (.265, .75), (.28, .79), (.21, .79), (.225, .75)], 2, col or 'gold')

def standing(m, x, y, z, h, mat='relief', turn=0, hat=True, hands='chest', robe=True, seed=0):
    """a god or king in the round, facing -y"""
    with m.at(x, y, z, turn, h):
        m.lathe(0, 0, 0, [(.15, 0), (.145, .1), (.115, .4), (.105, .46), (.14, .62), (.12, .68), (.045, .71)], 12, mat, k=.3, plan=lambda a: .78 + .22 * abs(cos(a))); m.lathe(0, -.012, .70, [(.04, 0), (.066, .03), (.07, .08), (.058, .125), (0, .14)], 11, mat, k=.2); m.box(0, -.078, .755, .014, .02, .03, mat, k=.1)
        for q in (-1, 1): m.tube([(q * .125, 0, .62), (q * .15, -.05, .52), (q * .045, -.125, .5)], .034, mat, 7, k=.2, r1=.026); m.box(q * .05, -.12, 0, .06, .1, .035, mat, k=.1)
        if hat: m.lathe(0, 0, .80, [(.074, 0), (.066, .06), (.035, .17), (0, .23)], 11, mat, k=.2); [m.ring(0, 0, .82 + j * .045, .068 - .012 * j, .012, .014, 11, mat, .1) for j in range(3)]

# ---------- houses ----------
def house(m, x, y, z, w, d, h, turn=0, wash='mudwash', seed=0, floors=1, ladder=True, porch=False):
    """a flat-roofed house: stone foot, timber lacing in mud plaster, beams showing under the roof"""
    with m.at(x, y, z, turn):
        s = min(.05, h * .3); m.box(0, 0, 0, w * 1.03, d * 1.03, s, 'cyclopsmall', k=.22); m.box(0, 0, s - .002, w, d, h - s, wash, 'roofmud', k=.3, taper=.985)
        for f in range(1, floors): m.box(0, 0, s + (h - s) * f / floors, w * 1.012, d * 1.012, .010, 'timber', k=.12)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                beams(m, -a * .47, a * .47, -b / 2 * .985 - .006, h - .024, max(3, int(a / .034)), .0055, .026); m.box(0, -b / 2 * .985 + .005, h - .003, a * .985 - (.024 if i % 2 else .001), .012, .017, wash, k=.2)
                for f in range(floors):
                    for q in ((-1, 1) if a > .13 else (0,)):
                        if i == 0 and f == 0 and q <= 0: continue
                        zz = s + (h - s) * (f + .42) / floors; m.box(q * a * .25, -b / 2 * .988, zz, .022, .008, min(.032, h * .2), DARK, k=.1); m.box(q * a * .25, -b / 2 * .988 - .002, zz + min(.032, h * .2), .034, .012, .006, 'timber', k=.1)
        dh = min(.068, h * .62); m.box(-w * .22, -d / 2 - .003, 0, .034, .014, dh, 'timber', k=.1); m.box(-w * .22, -d / 2 - .006, dh, .05, .02, .009, 'cut', k=.1)
        if floors == 1 and rnd(seed, 3) > .55: m.box(w * .18, d * .14, h - .002, w * .5, d * .5, .06, wash, 'roofmud', k=.2)
        if ladder:
            X = w * .28; [m.tube([(X + q * .013, -d / 2 - .055, 0), (X + q * .013, -d / 2 - .004, h + .035)], .0032, 'pale', 4) for q in (-1, 1)]; [m.tube([(X - .013, -d / 2 - .055 + .051 * j / 6, (h + .035) * j / 6), (X + .013, -d / 2 - .055 + .051 * j / 6, (h + .035) * j / 6)], .0026, 'pale', 4) for j in range(1, 6)]
        if rnd(seed, 7) > .4: m.lathe(-w * .22, d * .2, h - .002, [(.03, 0), (.034, .012), (0, .034)], 9, 'thatch', k=.1)

def logcabin(m, x, y, z, w, d, h, turn=0, roof='thatch'):
    """a cabin of the northern woods: logs crossed at the corners under a steep shingled roof"""
    with m.at(x, y, z, turn):
        n = 6; r = h / n / 2
        for i in range(n):
            for q in (-1, 1): m.tube([(-w / 2 - .02, q * d / 2, r + i * 2 * r), (w / 2 + .02, q * d / 2, r + i * 2 * r)], r * 1.06, 'timber', 6, k=.2); m.tube([(q * w / 2, -d / 2 - .02, r * 1.9 + i * 2 * r * .97), (q * w / 2, d / 2 + .02, r * 1.9 + i * 2 * r * .97)], r * 1.04, 'timber', 6, k=.2)
        a, b, R = w / 2 + .035, d / 2 + .05, w * .52; m.face([(-a, -b, h), (0, -b, h + R), (0, b, h + R), (-a, b, h)], roof, k=.2); m.face([(a, -b, h), (a, b, h), (0, b, h + R), (0, -b, h + R)], roof, k=.2); m.face([(-a, -b, h - .012), (0, -b, h + R - .016), (0, b, h + R - .016), (-a, b, h - .012)][::-1], 'timber', k=.2); m.face([(a, -b, h - .012), (a, b, h - .012), (0, b, h + R - .016), (0, -b, h + R - .016)][::-1], 'timber', k=.2)
        for q in (-1, 1): m.both([(-w / 2, q * d / 2, h), (w / 2, q * d / 2, h), (0, q * d / 2, h + R * .93)], 'pale', .2); m.tube([(-a, q * b, h - .006), (0, q * b, h + R), (a, q * b, h - .006)], .008, 'timber', 5)
        m.box(0, -d / 2 - r * 1.1, 0, .045, .012, h * .7, 'pale', k=.1); m.box(0, -d / 2 - r * 1.2, h * .7, .06, .014, .010, 'timber', k=.1)

# ---------- things that grow and walk ----------
def pine(m, x, y, z, h, seed=0, snow=False):
    """a tall fir of the Pontic slopes: ragged skirts of dark needles"""
    m.tube([(x, y, z), (x, y, z + h * .35)], h * .028, 'timber', 6); n = 6
    for i in range(n):
        t = i / n; r = h * .24 * (1 - t) ** .85 + h * .02; zz = z + h * (.16 + .74 * t); pl = lambda a, i=i: 1 + .2 * sin(a * 5 + i * 1.9 + seed) + .1 * sin(a * 9 + seed * 2 + i)
        m.lathe(x, y, zz, [(r * .2, h * .03), (r, 0), (r * .62, h * .08), (r * .2, h * .185), (0, h * .24)], 13, 'pine', k=h * .5, plan=pl)
        if snow: m.lathe(x, y, zz + h * .022, [(r * .82, 0), (r * .55, h * .072), (r * .16, h * .17), (0, h * .2)], 13, 'snow', k=.2, plan=lambda a, i=i: pl(a) * (.8 + .16 * sin(a * 2 + i)))
def oak(m, x, y, z, h, seed=0): m.tree(x, y, z, h, 'oak', seed)
def poplar(m, x, y, z, h, seed=0):
    m.tube([(x, y, z), (x, y, z + h * .3)], h * .022, 'wood', 5); [m.lathe(x + h * .022 * cos(i * 2.4 + seed), y + h * .022 * sin(i * 2.4 + seed), z + h * (.1 + .2 * i), [(h * .03, 0), (h * .09, h * .1), (h * .085, h * .22), (h * .04, h * .33), (0, h * (.36 if i < 3 else .3))], 9, 'poplar', k=h * .4, plan=lambda a, i=i: 1 + .16 * sin(a * 4 + i + seed)) for i in range(4)]
def tuft(m, x, y, z, r, seed=0, mat='dry'): m.bush(x, y, z, r, mat, seed, sq=.55, seg=7)

def beast(m, x, y, z, turn=0, k=1, c='#8a6a48', legs='#5e452e', ears=True, horns=None, mane=None, load=None, tail=True, neck=1.0, fleece=None):
    """a four-legged animal about .1 long: donkey, ox, horse, sheep or goat by its parts"""
    with m.at(x, y, z, turn, k):
        r = .017 if not fleece else .022; m.tube([(-.036, 0, .05), (-.02, 0, .053), (.012, 0, .052), (.034, 0, .054)], r, fleece or c, 9, k=.15)
        for a in (-.036, .032): m.bush(a, 0, .053 - r * .72, r * .98, fleece or c, 1, seg=8)
        for a in (-.03, .028):
            for q in (-1, 1): m.tube([(a, q * .009, .045), (a + .002, q * .010, .022), (a, q * .010, 0)], .0044, legs, 5, k=.1)
        m.tube([(.032, 0, .058), (.046, 0, .072 + .008 * neck)], .0095, fleece or c, 7, k=.1, r1=.008); m.tube([(.044, 0, .076 + .008 * neck), (.068, 0, .064 + .008 * neck)], .0082, c, 7, k=.1, r1=.0052)
        if ears: [m.tube([(.043, q * .004, .083 + .008 * neck), (.040, q * .008, .098 + .008 * neck)], .003, c, 5, r1=.001) for q in (-1, 1)]
        if horns: [m.tube([(.046, q * .005, .083 + .008 * neck), (.046, q * .018, .090 + .008 * neck), (.052, q * .022, .104 + .008 * neck)] if horns == 'ox' else [(.044, q * .004, .083 + .008 * neck), (.034, q * .012, .098 + .008 * neck), (.022, q * .02, .092 + .008 * neck)], .0032, '#e8dcc0', 5, r1=.001) for q in (-1, 1)]
        if mane: m.tube([(.026, 0, .070), (.040, 0, .090 + .008 * neck)], .005, mane, 5)
        if tail: m.tube([(-.042, 0, .056), (-.052, 0, .040), (-.052, 0, .024)], .0026, legs, 4)
        if load:
            for q in (-1, 1): m.tube([(-.026, q * .026, .050), (.020, q * .026, .050)], .014, load, 8, k=.12)
            m.box(-.003, 0, .066, .042, .04, .012, load if not load.startswith('#') else 'kilim', k=.1)
def donkey(m, x, y, z, turn=0, k=1, load=None): beast(m, x, y, z, turn, k, '#8b7d70', '#5f544c', load=load, mane='#3c342f')
def sheep(m, x, y, z, turn=0, k=.8, c='wool'): beast(m, x, y, z, turn, k, '#4a3d34' if c == 'wool' else '#e8dec8', '#4a3d34', fleece=c, tail=False, neck=.2)
def ox(m, x, y, z, turn=0, k=1.2, c='#8f5a3a'): beast(m, x, y, z, turn, k, c, '#4e3224', horns='ox', neck=0)

def jar(m, x, y, z, h=.05, mat='clay', turn=0):
    """a red burnished jug with the long beaked spout of the Hittite potters"""
    with m.at(x, y, z, turn, h / .05): m.lathe(0, 0, 0, [(.006, 0), (.015, .010), (.017, .020), (.010, .032), (.0055, .037), (.0065, .042), (0, .041)], 10, mat, k=.1); m.tube([(0, 0, .040), (.004, -.007, .047), (.004, -.018, .055)], .0055, mat, 6, r1=.002, k=.1); m.tube([(0, .006, .040), (0, .020, .034), (0, .015, .020)], .0024, mat, 5)
def pithos(m, x, y, z, h, mat='clay'): m.lathe(x, y, z, [(h * .16, 0), (h * .38, h * .38), (h * .40, h * .6), (h * .22, h * .88), (h * .27, h), (h * .19, h), (h * .17, h * .9), (0, h * .88)], 14, mat, k=.15); m.ring(x, y, z + h * .55, h * .395, .003, h * .04, 14, mat, .1)

def field(m, x, y, w, d, crop, rows=7, r=.018, seed=0, z=0, sq=1.1, gap=1.6, turn=0):
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .012, 'earth', k=.4)
        for i in range(rows):
            X = -w / 2 + w * (i + .5) / rows; m.box(X, 0, .010, w / rows * .6, d * .97, .009, crop, k=.3); n = max(2, int(d / (r * gap)))
            for j in range(n): m.bush(X + (rnd(i * 31 + j, seed) - .5) * r * .4, -d / 2 + d * (j + .5) / n, .018, r * (.8 + .4 * rnd(j, i + seed)), crop, i + j, seg=5, sq=sq)

def boulder(m, x, y, z, r, mat='crag', seed=0, sq=.8):
    m.lathe(x, y, z - r * .1, [(r * .86, 0), (r * 1.0, r * .3 * sq), (r * .9, r * .75 * sq), (r * .55, r * 1.1 * sq), (0, r * 1.22 * sq)], 9, mat, k=.4, plan=lambda a: 1 + .2 * sin(a * 2 + seed * 1.7) + .13 * sin(a * 5 + seed * 3.1))
def oval(rx, ry, n, a0=0, x=0, y=0, wob=0, seed=0): return [(x + cos(a0 + i * 2 * pi / n) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a0 + i * 2 * pi / n) * ry * (1 + wob * (rnd(i, seed) - .5))) for i in range(n)]
def pool(m, pts, z=.0, edge='cut', water='melt', rim=.03, h=.04):
    """still water behind a kerb of cut stones"""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; m.water(pts, z + h * .62, water)
    for i in range(n): (a, b), (c, d) = pts[i], pts[(i + 1) % n]; L = math.hypot(c - a, d - b); m.box((a + c) / 2, (b + d) / 2, z, L + rim * (1.16 if i % 2 else .8), rim, h, edge, k=.2, turn=math.atan2(d - b, c - a))

def massif(m, r, h, peaks, mat='peak', seed=0, wide=1.25, deep=.85, n=(64, 26), rough=.26, x=0, y=0, sharp=1.15):
    """a mountain: peaks is a list of (x, y, how high, how wide), joined by ridges, with gullies running down"""
    ph = [rnd(seed, i) * 6 for i in range(4)]
    def f(u, v):
        a = u * 2 * pi; q = (1 - v) ** .9; X, Y = cos(a) * q, sin(a) * q; e = 0
        for px, py, k, w in peaks: e = max(e, k * max(0, 1 - (math.hypot(X - px, Y - py) / w) ** sharp))
        N = fbm(X * 2.6 + ph[0], Y * 2.6 + ph[1], .3, seed, 5); R = 1 - abs(2 * abs(noise3(X * 4.1 + ph[2], Y * 4.1 + ph[3], seed * .7)) - .5) * 1.4; g = max(0, 1 - q) ** .5; z = h * max(0, e * (1 + .30 * N) + rough * .42 * R * min(1, e * 2.2) * g + .02 * g)
        return (x + X * r * wide, y + Y * r * deep, z * min(1, (1 - q) * 7))
    top = max(p[2] for p in peaks) * h
    m.sheets += 4
    for i in range(n[0]):
        for j in range(n[1]):
            c = [(i / n[0], j / n[1]), ((i + 1) / n[0], j / n[1]), ((i + 1) / n[0], (j + 1) / n[1]), (i / n[0], (j + 1) / n[1])]; p = [f(*q) for q in c]
            if sum(abs(q[2]) < 5e-4 for q in p) >= 3: continue
            m.face(p, mat, k=.6, uv=[(q[0] * 4, min(.98, p[t][2] / (top * 1.18))) for t, q in enumerate(c)], sheet=m.sheets - 3 + i * 4 // n[0])
    return f
