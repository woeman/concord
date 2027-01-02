"""Pieces that the Jordan models share: walls and towers of chalk limestone, flat-roofed houses, columns, theatres, rock-cut fronts, camels, tents, trees and people."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from kit import *

_box = Model.box
def _uneven(s, x, y, z, w, d, h, *a, **k): s.boxes = getattr(s, 'boxes', 0) + 1; return _box(s, x, y, z, w, d, h + .0004 * (s.boxes % 6), *a, **k)  # no two tops at one height: faces that share a plane bake black
Model.box = _uneven

DARK = '#2b211c'
CLOTHES = ['#a8322a', '#efe2c4', '#2f4a7a', '#c9852c', '#6b4a3a', '#7f8f4f']

def person(m, x, y, z, c=0, h=.085, turn=0, hold=None):
    """someone at work in a long belted robe, a cloth over the head. hold: 'staff', 'basket' or 'spear'"""
    col = CLOTHES[c % 6]
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.016, .032), (.0135, .038), (.0185, .057), (.007, .066)], 9, col, k=.1); m.ring(0, 0, .035, .0135, .003, .005, 9, DARK, .1)
        m.lathe(0, 0, .063, [(.006, 0), (.0105, .009), (.009, .019), (0, .023)], 8, '#a8734c', k=.1); m.lathe(0, .0028, .064, [(.0125, 0), (.0132, .010), (.011, .021), (0, .027)], 9, CLOTHES[(c * 2 + 1) % 6] if c % 3 else '#f2e8d2', k=.1, a0=-.9, a1=pi + .9)
        for q in (-1, 1): m.tube([(q * .016, 0, .057), (q * .022, -.012, .036)], .0048, col, 5)
        if hold in ('staff', 'spear'): m.tube([(.025, -.014, 0), (.024, -.013, .1 if hold == 'staff' else .13)], .0024, 'cedar', 4); hold == 'spear' and m.lathe(.024, -.013, .128, [(.005, 0), (0, .016)], 4, 'bronze', k=.1)
        if hold == 'basket': m.lathe(0, 0, .088, [(.010, 0), (.019, .010), (.016, .010), (0, .012)], 9, 'wheat', k=.1)

def rarch(w, spring, n=8, base=0, x=0):
    """a round arch, as an outline from its left foot"""
    r = w / 2; return [(x - r, base)] + [(x - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, base)]
def par(w, h, n=9, base=0, x=0):
    """the outline of a Hittite gateway: a tall parabola of two leaning stones"""
    return [(x + w / 2 * q, base + h * (1 - abs(q) ** 2.5)) for q in [-1 + 2 * i / (2 * n) for i in range(2 * n + 1)]]

def merlons(m, x0, x1, y, z, n, w, h, d, mat, k=.3, style='block'):
    """battlements in a row. 'block': plain castle teeth; 'step': the stepped ones of the old cities and the Nabataeans; 'round': round-headed"""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        if style == 'step': m.box(x, y, z, w, d, h * .4, mat, k=k); m.box(x, y, z + h * .4, w * .62, d, h * .32, mat, k=k); m.box(x, y, z + h * .72, w * .28, d, h * .28, mat, k=k)
        elif style == 'round':
            with m.at(x, y - d / 2, z): m.slab([(-w / 2, -.004), (w / 2, -.004)] + [(w / 2 * cos(pi * i2 / 6), h * .5 + h * .5 * sin(pi * i2 / 6)) for i2 in range(7)], [], d, mat, k=k)
        else: m.box(x, y, z, w, d, h, mat, k=k, bev=min(w, h) * .12)
def crown(m, x, y, z, w, d, mat, step=.06, h=.035, t=.02, turn=0, style='block'):
    """battlements all round a flat top"""
    with m.at(x, y, z, turn):
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): merlons(m, -a / 2, a / 2, -b / 2 + t / 2, 0, max(2, round(a / step)), step * .66, h, t, mat, style=style)

# ---------- walls ----------
def wall(m, x0, y0, x1, y1, h, t=.06, mat='limesmall', z=0, style='block', batter=1.25, step=.055, both=False, mh=.032):
    """a stretch of city wall with a sloping foot, a walk along the top and battlements on the outer (right-hand, -y when run from left to right) edge"""
    L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / step))
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        m.box(0, 0, 0, L + t * .4, t, h, mat, 'paving', k=.3)
        if batter > 1: a = t / 2; b = t * (batter - .5); m.face([(-L / 2, -b, 0), (L / 2, -b, 0), (L / 2, -a - .001, h * .4), (-L / 2, -a - .001, h * .4)], mat, k=.3)
        for s in ((-1, 1) if both else (-1,)): merlons(m, -L / 2, L / 2, s * (t / 2 - .009), h - .002, n, L / n * .62, mh, .018, mat, style=style)

def tower(m, x, y, w, h, d=None, z=0, turn=0, mat='lime', style='block', slits=True, batter=1.1, talus=.3, mh=.038, door=False):
    """a square tower: a sloping foot, arrow slits, a string course and battlements on a slightly wider head"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * batter, d * batter, h * talus, mat, k=.3, taper=1 / batter); m.box(0, 0, h * talus - .002, w, d, h * (1 - talus), mat, 'paving', k=.3, taper=.985); m.box(0, 0, h * .84, w * 1.03, d * 1.03, .010, 'dressed', k=.2); m.box(0, 0, h - .014, w * 1.07, d * 1.07, .018, mat, 'paving', k=.3); crown(m, 0, 0, h + .002, w * 1.07, d * 1.07, mat, max(.045, w / 4), mh, .018, style=style)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                if slits: [m.box(q * a * .24, -b / 2 * .992, h * f, .011, .008, .042, DARK, k=.1) for q in ((-1, 1) if a > .13 else (0,)) for f in (.48, .68)]
                if door and i == 0: m.slab(rect(-.032, 0, .032, .085), [rarch(.038, .045)], .012, 'dressed', k=.2, back=DARK) if 0 else doorway(m, 0, -b * batter / 2 - .004, 0, .038, .066)

def roundtower(m, x, y, r, h, z=0, mat='lime', style='block', talus=.28, batter=1.18, mh=.038, seg=20, slits=True):
    """a round tower on a spreading foot"""
    m.lathe(x, y, z, [(r * batter, 0), (r * 1.01, h * talus), (r, h * .84), (r * 1.05, h * .855), (r * 1.05, h), (r * .8, h), (r * .8, h - .012), (0, h - .012)], seg, mat, k=.3, mats=[mat] * 6 + ['paving'])
    n = max(6, round(2 * pi * r / .058))
    for i in range(n):
        a = i * 2 * pi / n
        with m.at(x + cos(a) * r * .95, y + sin(a) * r * .95, z + h - .003, a + pi / 2): merlons(m, -.02, .02, 0, 0, 1, 2 * pi * r / n * .62, mh, .018, mat, style=style)
    if slits: [m.box(x + cos(a) * r * 1.0, y + sin(a) * r * 1.0, z + h * f, .011, .010, .042, DARK, k=.1, turn=a + pi / 2) for a in (-2.6, -1.57, -.55) for f in (.42, .66)]

def doorway(m, x, y, z, w, h, turn=0, frame='dressed', leaf='cedar', round=True, depth=.016, t=.24):
    """a dressed stone frame with a dark wooden door or an open archway (leaf=DARK), its back against the wall at y"""
    with m.at(x, y - depth, z, turn): a = w / 2; f = w * t; m.slab(rect(-a - f, 0, a + f, h + f) if not round else [(-a - f, 0), (a + f, 0), (a + f, h * .98), (a * .7, h + f * 1.2), (-a * .7, h + f * 1.2), (-a - f, h * .98)], [rarch(w, h - a) if round else rect(-a, 0, a, h)], depth, frame, k=.2, back=leaf)

def gatehouse(m, x, y, w, h, z=0, turn=0, mat='lime', style='block', tw=.12, depth=.16, arch=.5, leaf=DARK):
    """two towers with an arched gate between"""
    with m.at(x, y, z, turn):
        for q in (-1, 1): tower(m, q * (w / 2 - tw / 2), 0, tw, h, depth, mat=mat, style=style)
        g = w - tw * 2; m.box(0, .012, 0, g + .01, depth * .72, h * .84, mat, 'paving', k=.3); doorway(m, 0, .012 - depth * .36 - .001, 0, g * .62, h * arch, leaf=leaf); merlons(m, -g / 2, g / 2, .012 - depth * .36 + .01, h * .84, max(2, int(g / .05)), .03, .034, .018, mat, style=style)

def column(m, x, y, z, h, r, mat='dressed', cap='leaf', flutes=True, seg=12):
    """a shaft with a base and a capital: bell (lotus), scroll (the curling leaves of Phoenicia) or leaf (Corinthian)"""
    m.lathe(x, y, z, [(r * 1.45, 0), (r * 1.45, r * .4), (r * 1.2, r * .5), (r * 1.25, r * .8), (r, r)], seg, mat, k=.2)
    m.lathe(x, y, z + r, [(r, 0), (r * .97, h * .4), (r * .85, h - r * 3)], seg, mat, k=.25, plan=(lambda a: 1 - .05 * abs(cos(a * seg / 4))) if flutes else None); t = z + h - r * 2
    if h < r * 9.5: m.lathe(x, y, z + h - r * 3, [(r * .9, 0), (r * .86, r * .5), (0, r * .2)], seg, mat, k=.2); return  # broken off short
    if cap == 'scroll':
        m.lathe(x, y, t, [(r * .86, 0), (r * 1.05, r * .3), (r * .9, r * .5)], seg, 'gold', k=.2)
        for q in (-1, 1): m.lathe(x + q * r * 1.0, y, t + r * .95, [(0, -r * .5), (r * .6, -r * .3), (r * .6, r * .3), (0, r * .5)], 9, mat, k=.2); m.box(x + q * r * .6, y, t + r * .5, r * 1.1, r * 1.7, r * .8, mat, k=.2)
    else: m.lathe(x, y, t, [(r * .84, 0), (r * .95, r * .25), (r * 1.0, r * .8), (r * 1.5, r * 1.5)], seg, 'gold' if cap == 'gold' else mat, k=.2, plan=(lambda a: 1 + .12 * cos(a * 8)) if cap == 'leaf' else None)
    m.box(x, y, z + h - r * .55, r * 3, r * 3, r * .55, mat, k=.2)

def roof(m, x, y, z, w, d, h, mat='redtile', gable='dressed', turn=0, over=.03, k=.22, hip=0):
    """a pitched roof, ridge running front to back; hip draws the ends in"""
    with m.at(x, y, z, turn):
        a, b = w / 2 + over, d / 2 + over; f, g = -b + hip, b - hip; t = .012
        m.face([(-a, -b, 0), (0, f, h), (0, g, h), (-a, b, 0)], mat, k=k); m.face([(a, -b, 0), (a, b, 0), (0, g, h), (0, f, h)], mat, k=k)
        if hip: m.face([(-a, -b, 0), (a, -b, 0), (0, f, h)], mat, k=k); m.face([(a, b, 0), (-a, b, 0), (0, g, h)], mat, k=k)
        else: m.face([(-w / 2, -d / 2, 0), (w / 2, -d / 2, 0), (0, -d / 2, h * .93)], gable, k=k); m.face([(w / 2, d / 2, 0), (-w / 2, d / 2, 0), (0, d / 2, h * .93)], gable, k=k)
        m.box(0, 0, -t, w + over * 2, d + over * 2, t, gable, k=k); m.tube([(0, f, h), (0, g, h)], .009, mat, 6, k=.1)

def temple(m, x, y, z, w, d, h, nx, ny, mat='dressed', cap='leaf', roofed='redtile', turn=0, base=.07, cella=.66, steps=5, door=True):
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
        for g, hh, ww in ((0, h * .07, 0), (h * .07, h * .06, .012), (h * .13, h * .05, .03)): m.box(0, 0, base + h + g, w + ww, d + ww, hh, 'fresco' if g == h * .07 and roofed == 'gold' else mat, k=.3)
        if roofed: roof(m, 0, 0, base + h * 1.19, w, d, w * .24, roofed, mat)

def windows(m, x0, x1, y, z, n, w=.026, h=.045, leaf=DARK, trim='cedar'):
    for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; m.box(x, y, z, w, .008, h, leaf, k=.1); m.box(x, y - .003, z + h, w * 1.5, .014, .008, trim, k=.1); m.box(x, y - .003, z - .008, w * 1.5, .014, .008, trim, k=.1)

def beams(m, x0, x1, y, z, n, r=.006, out=.022):
    """the ends of the roof beams, showing in a row"""
    for i in range(n): m.box(x0 + (x1 - x0) * (i + .5) / n, y, z, r * 1.8, out, r * 1.8, 'cedar', k=.1)

def house(m, x, y, z, w, d, h, turn=0, wash='limewash', seed=0, floors=1, room=None, stairs=None, foot='limefield', dome=False, shade=None):
    """a flat-roofed house: fieldstone foot, plastered or stone walls, beam ends, a low wall round the roof, an upper room, outside stairs, a striped shade"""
    room = rnd(seed, 3) > .5 if room is None else room; stairs = rnd(seed, 5) > .6 if stairs is None else stairs; q0 = 1 if seed % 2 else -1
    with m.at(x, y, z, turn):
        s = min(.03, h * .22); m.box(0, 0, 0, w * 1.035, d * 1.035, s, foot, k=.22); m.box(0, 0, s - .002, w, d, h - s, wash, 'roofclay', k=.3, taper=.985)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                m.box(0, -b / 2 * .985 + .006, h - .003, a * .985 - (.026 if i % 2 else .001), .013, .020, wash, k=.2)
                if not dome: beams(m, -a * .45, a * .45, -b / 2 * .985 - .005, h - .024, max(3, int(a / .036)))
                for f in range(floors):
                    for q in ((-1, 1) if a > .13 else (0,)):
                        if i == 0 and f == 0 and q == -q0: continue
                        zz = s + (h - s) * (f + .44) / floors; m.box(q * a * .25, -b / 2 * .99, zz, .021, .008, min(.032, h * .24), DARK, k=.1); m.box(q * a * .25, -b / 2 * .99 - .002, zz + min(.032, h * .24), .034, .012, .006, 'dressed', k=.1)
        for f in range(1, floors): m.box(0, 0, s + (h - s) * f / floors, w * 1.01, d * 1.01, .009, 'dressed', k=.12)
        doorway(m, -q0 * w * .25, -d / 2 + .001, 0, .032, min(.062, h * .62), depth=.014, leaf='cedar')
        if room: m.box(q0 * w * .17, d * .15, h - .002, w * .5, d * .52, .062, wash, 'roofclay', k=.2, taper=.98); m.box(q0 * w * .17, d * .15 - d * .26, h + .002, .024, .008, .042, 'cedar', k=.1)
        if dome: m.dome(0, 0, h - .004, min(w, d) * .36, min(w, d) * .30, wash, 16, 6, bulge=0, k=.3)
        if stairs:
            n = 6; L = min(d * .9, .17); [m.box(q0 * (w / 2 + .018), -d / 2 + .01 + L * (j + .5) / n, 0, .034, L / n, h * (j + 1) / n * .99, foot, 'paving', k=.2) for j in range(n)]
        if shade:
            A, B = w * .44, d * .3; Y = -d * .16; [m.tube([(p * A * .92, Y + r * B, h), (p * A * .92, Y + r * B, h + .06)], .0042, 'cedar', 4) for p in (-1, 1) for r in (-1, 1)]; m.mesh(lambda u, v: (-A + 2 * A * u, Y - B * 1.1 + 2.2 * B * v, h + .066 - .012 * sin(pi * u) - .006 * sin(pi * v)), 5, 3, shade, k=.16); m.mesh(lambda u, v: (A - 2 * A * u, Y - B * 1.1 + 2.2 * B * v, h + .062 - .012 * sin(pi * u) - .006 * sin(pi * v)), 5, 3, shade, k=.16)

def village(m, spots, wash=('limewash', 'dressed', 'mudwash', 'limewash', 'limesmall'), shades=('madder', None, 'indigo', None, 'saffron', None), z=0, k=1, s0=0):
    """houses at [(x, y, turn) or (x, y, turn, z)...], each a different size, wash and roof"""
    for i, p in enumerate(spots):
        j = i + s0; w, d, h = (.15 + .05 * rnd(j, 1)) * k, (.13 + .04 * rnd(j, 2)) * k, (.085 + .05 * rnd(j, 4)) * k; two = rnd(j, 9) > .62; house(m, p[0], p[1], p[3] if len(p) > 3 else z, w, d, h * (1.5 if two else 1), p[2], wash[j % len(wash)], j, 2 if two else 1, shade=shades[j % len(shades)])

# ---------- Roman things ----------
def colonnade(m, x0, y0, x1, y1, n, h, r, z=0, mat='dressed', cap='leaf', beam=True, broken=(), seg=10):
    """a line of columns with its beam; broken: which ones stand alone without the beam over them"""
    for i in range(n): column(m, x0 + (x1 - x0) * i / (n - 1), y0 + (y1 - y0) * i / (n - 1), z, h, r, mat, cap, False, seg)
    if beam:
        t = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0) / (n - 1)
        for i in range(n - 1):
            if i in broken or i + 1 in broken: continue
            f = (i + .5) / (n - 1); m.box(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, z + h - .001, L + r * .3, r * 2.5, r * 1.3, mat, k=.2, turn=t); m.box(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, z + h + r * 1.28, L + r * .3, r * 3.2, r * .8, mat, k=.2, turn=t)

def theatre(m, x, y, r, rows=9, rise=None, z=0, turn=0, mat='limebig', stage=True, a=pi, inner=.34, back=.03, aisles=5, foot=0):
    """a half round of stone seats, open to the south (-y), with stairs between the blocks and a stage wall low in front"""
    rise = rise or r * .5; q = (r * (1 - inner)) / rows
    with m.at(x, y, z, turn):
        a0, a1 = pi / 2 - a / 2, pi / 2 + a / 2; pr = []
        for i in range(rows): R = r * inner + q * i; pr += [(R, rise * i / rows + foot), (R, rise * (i + 1) / rows + foot)]
        pr += [(r, rise + foot), (r, rise + back + foot), (r + .03, rise + back + foot), (r + .045, 0)]
        m.lathe(0, 0, 0, pr[::-1], 36, mat, k=.3, a0=a0, a1=a1, inside=False)
        for s in (a0, a1):  # the two cut ends
            c = [(p[0] * cos(s), p[0] * sin(s), p[1]) for p in pr] + [(r * inner * cos(s), r * inner * sin(s), 0)]
            for i in range(rows): R0, R1 = r * inner + q * i, r * inner + q * (i + 1); f = [(R0 * cos(s), R0 * sin(s), 0), (R1 * cos(s), R1 * sin(s), 0), (R1 * cos(s), R1 * sin(s), rise * (i + 1) / rows + foot), (R0 * cos(s), R0 * sin(s), rise * (i + 1) / rows + foot)]; m.face(f if s == a0 else f[::-1], mat, k=.3)
            f = [(r * cos(s), r * sin(s), 0), ((r + .045) * cos(s), (r + .045) * sin(s), 0), ((r + .03) * cos(s), (r + .03) * sin(s), rise + back + foot), (r * cos(s), r * sin(s), rise + back + foot)]; m.face(f if s == a0 else f[::-1], mat, k=.3)
        for j in range(aisles):
            s = a0 + (a1 - a0) * (j + .5) / aisles
            for i in range(rows): R = r * inner + q * (i + .25); m.box(R * cos(s), R * sin(s), rise * i / rows + foot, .022, q * .6, rise / rows * .55, 'dressed', k=.2, turn=s - pi / 2)
        m.prism([(r * inner * cos(a0 + (a1 - a0) * i / 16), r * inner * sin(a0 + (a1 - a0) * i / 16)) for i in range(17)], 0, .010, 'paving', k=.3)
        if stage: m.box(0, -r * .17, 0, r * 1.5, r * .16, .05, mat, 'paving', k=.3); m.box(0, -r * .30, 0, r * 1.6, r * .12, .12, mat, 'paving', k=.3); colonnade(m, -r * .7, -r * .22, r * .7, -r * .22, 8, .09, .008, .05, beam=True, seg=8)

def archgate(m, x, y, z, w, h, d=.12, mat='limebig', turn=0, three=True):
    """a Roman arch: one great way between two small ones, with columns and a pediment-like attic"""
    with m.at(x, y, z, turn):
        a = w / 2; holes = [rarch(w * .28, h * .40)] + ([rarch(w * .13, h * .24, 8, 0, q * w * .32) for q in (-1, 1)] if three else []); m_ = [(-a, 0), (a, 0), (a, h * .86), (-a, h * .86)]
        with m.at(0, -d / 2, 0): m.slab(m_, holes, d, mat, k=.3)
        m.box(0, 0, h * .86 - .001, w * 1.06, d * 1.3, h * .05, 'dressed', k=.2); m.box(0, 0, h * .91, w * .96, d * .96, h * .12, mat, k=.3); m.box(0, 0, h * 1.03, w * 1.02, d * 1.1, h * .03, 'dressed', k=.2)
        for q in (-1, 1):
            for p in (.20, .44): column(m, q * w * p, -d / 2 - .022, 0, h * .86, w * .024, 'dressed', 'leaf', False, 8)

# ---------- rock-cut fronts ----------
def tombfront(m, x, y, z, w, h, turn=0, mat='rosecut', kind='temple', door=.3, rough='rose'):
    """a front carved out of the cliff, standing .05 out of the wall at y. 'temple': columns and a broken pediment round a small round temple, two storeys; 'steps': the plain kind with two big corner steps; 'urn': one tall order with a pediment"""
    with m.at(x, y, z, turn):
        a = w / 2; u = w * .035
        if kind == 'steps':
            with m.at(0, -.03, 0): m.slab(rect(-a, 0, a, h), [rect(-w * .11, 0, w * .11, h * .30)], .05, mat, k=.3, back=DARK, edge=True)
            for q in (-1, 1): m.box(q * (a - u), -.036, 0, u * 2, .016, h * .66, mat, k=.3); m.box(q * (a - u), -.040, h * .62, u * 2.6, .024, h * .04, mat, k=.2)
            m.box(0, -.038, h * .66, w * 1.02, .03, h * .035, mat, k=.2); m.box(0, -.042, h * .74, w * 1.06, .04, h * .03, mat, k=.2); m.box(0, -.046, h * .77, w * 1.10, .05, h * .02, mat, k=.2)
            for q in (-1, 1): [m.box(q * (w * .055 + w * .09 * (j + .5)), -.034, h * .79, w * .09, .05, h * .21 * (j + 1) / 5, mat, k=.3) for j in range(5)]
            m.box(0, -.040, h * .30, w * .34, .03, h * .025, mat, k=.2); m.face([(-w * .15, -.056, h * .325), (w * .15, -.056, h * .325), (0, -.056, h * .40)], mat, k=.2)
        else:
            H = h * (.46 if kind == 'temple' else .74); n = 6 if kind == 'temple' else 4
            with m.at(0, -.02, 0): m.slab(rect(-a, 0, a, H), [rect(-w * .09, 0, w * .09, H * .58)], .05, mat, k=.3, back=DARK)
            X = [-.44, -.31, -.17, .17, .31, .44] if n == 6 else [-.44, -.2, .2, .44]
            for p in X: column(m, p * w, -.045, 0, H, w * .030, mat, 'leaf', False, 10)
            m.box(0, -.04, H - .001, w * 1.02, .066, h * .035, mat, k=.2); m.box(0, -.045, H + h * .034, w * 1.06, .08, h * .02, mat, k=.2); m.box(0, -.038, H + h * .053, w * .98, .054, h * .03, mat, k=.2)
            def ped(x0, x1, zz, hh, yy=-.07, cutl=0, cutr=0):
                mx = (x0 + x1) / 2; pts = [(x0, zz), (x1, zz), (mx, zz + hh)]
                with m.at(0, yy, 0): m.slab(pts, [], .06, mat, k=.3)
                for p, q in (((x0 - .008, zz), (mx, zz + hh + .008)), ((mx, zz + hh + .008), (x1 + .008, zz))): m.tube([(p[0], yy + .01, p[1]), (q[0], yy + .01, q[1])], h * .012, mat, 5, k=.2)
            if kind == 'temple':
                ped(-w * .34, w * .34, H + h * .083, h * .085); B = H + h * .13; T = h * .30; m.box(0, .0, H + h * .08, w * .98, .03, h * .52, mat, k=.3)
                with m.at(0, -.02, B): m.lathe(0, 0, 0, [(w * .135, 0), (w * .135, T * .04), (w * .10, T * .05), (w * .10, T), (w * .15, T * 1.02), (w * .15, T * 1.12), (w * .13, T * 1.14), (w * .05, T * 1.52), (w * .03, T * 1.54), (w * .05, T * 1.62), (w * .035, T * 1.78), (0, T * 1.82)], 18, mat, k=.3); [column(m, cos(s) * w * .122, sin(s) * w * .122, T * .04, T * .97, w * .018, mat, 'leaf', False, 8) for s in (-2.5, -1.95, -1.2, -.64)]
                for q in (-1, 1):
                    m.box(q * w * .345, -.012, B - h * .05, w * .25, .05, T + h * .05, mat, k=.3); [column(m, q * w * p, -.045, B - h * .046, T + h * .045, w * .022, mat, 'leaf', False, 8) for p in (.245, .445)]; m.box(q * w * .345, -.036, B + T - .002, w * .28, .07, h * .035, mat, k=.2)
                    with m.at(0, -.066, B + T + h * .033): m.slab([(q * w * .485, 0), (q * w * .205, 0), (q * w * .205, h * .085)] if q > 0 else [(q * w * .485, 0), (q * w * .205, 0), (q * w * .205, h * .085)], [], .07, mat, k=.3)
            else: ped(-w * .5, w * .5, H + h * .083, h * .13)

# ---------- ground and rock ----------
def flat(m, pts, z, mat, k=.42):
    """a level floor inside an outline"""
    a = sum(pts[i][0] * pts[(i + 1) % len(pts)][1] - pts[(i + 1) % len(pts)][0] * pts[i][1] for i in range(len(pts))); pts = pts if a > 0 else pts[::-1]
    for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in pts]]):
        q = [pts[i] for i in t]; ar = (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]); q = q if ar > 0 else q[::-1]; m.face([(p[0], p[1], z) for p in q], mat, k=k)

def patch(m, rx, ry, mat='paving', h=.014, x=0, y=0, z=0, seed=0, n=40, rough=.16, edge=None):
    """a flat working floor with an uneven edge that slopes away into the ground: no plinth"""
    R = [(1 + rough * (fbm(cos(i * 2 * pi / n) * 1.7, sin(i * 2 * pi / n) * 1.7, 0, seed))) for i in range(n)]; f = lambda i, q: (x + cos(i * 2 * pi / n) * rx * R[i % n] * q, y + sin(i * 2 * pi / n) * ry * R[i % n] * q)
    for i in range(n): a, b, c, d = f(i, 1.07), f(i + 1, 1.07), f(i + 1, .96), f(i, .96); m.face([(*a, z - .012), (*b, z - .012), (*c, z + h), (*d, z + h)], edge or mat, k=.4)
    flat(m, [f(i, .96) for i in range(n)], z + h, mat)
    return z + h

def crag(m, pts, h, mat='gorge', top=None, beds=6, out=.34, seed=0, z=0, sub=3, rough=.10, k=.5, notch=.55):
    """a rock with a level top in the plan pts (anticlockwise), standing on spreading ledges: hard beds stand proud, soft beds cut back. Gives back the height of its top"""
    N = len(pts); P = []
    for i in range(N):
        a, b = pts[i], pts[(i + 1) % N]
        for t in range(sub): P.append((a[0] + (b[0] - a[0]) * t / sub, a[1] + (b[1] - a[1]) * t / sub))
    n = len(P); cx = sum(p[0] for p in P) / n; cy = sum(p[1] for p in P) / n; rows = []
    for j in range(beds + 1):
        for e in ((0,) if j == 0 else (0, 1) if j < beds else (0,)):
            t = (j - (1 - notch) * (1 if e == 0 and j else 0)) / beds if j else 0; t = min(1, max(0, t)) if j < beds else 1; f = 1 + out * (1 - (j if e == 0 else j + .55) / beds if j < beds or e else 0) ** 1.25
            rows.append((min(1, t), [(cx + (p[0] - cx) * f * (1 + rough * fbm(p[0] * 7, p[1] * 7, t * 2, seed) * (1.5 - t)), cy + (p[1] - cy) * f * (1 + rough * fbm(p[0] * 7, p[1] * 7, t * 2 + 5, seed) * (1.5 - t))) for p in P]))
    rows[-1] = (1, P); rows.sort(key=lambda r: r[0])
    L = [0]
    for i in range(n): L.append(L[-1] + math.hypot(P[(i + 1) % n][0] - P[i][0], P[(i + 1) % n][1] - P[i][1]))
    for (t0, A), (t1, B) in zip(rows, rows[1:]):
        for i in range(n): j = (i + 1) % n; za, zb = z + h * t0 - (.012 if t0 == 0 else 0), z + h * t1; m.face([(*A[i], za), (*A[j], za), (*B[j], zb), (*B[i], zb)], mat, k=k, uv=[(L[i] / k, t0 * h / k), (L[i + 1] / k, t0 * h / k), (L[i + 1] / k, t1 * h / k), (L[i] / k, t1 * h / k)])
    flat(m, P, z + h, top or mat); return z + h

def boulder(m, x, y, z, r, mat='gorge', seed=0, sq=.8):
    m.lathe(x, y, z - r * .1, [(r * .86, 0), (r * 1.0, r * .3 * sq), (r * .9, r * .75 * sq), (r * .55, r * 1.1 * sq), (0, r * 1.22 * sq)], 9, mat, k=.4, plan=lambda a: 1 + .2 * sin(a * 2 + seed * 1.7) + .13 * sin(a * 5 + seed * 3.1))

def oval(rx, ry, n, a0=0, x=0, y=0, wob=0, seed=0): return [(x + cos(a0 + i * 2 * pi / n) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a0 + i * 2 * pi / n) * ry * (1 + wob * (rnd(i, seed) - .5))) for i in range(n)]

def pool(m, pts, z=.0, edge='dressed', water='pool', rim=.03, h=.04):
    """still water behind a kerb of cut stones"""
    n = len(pts); m.water(pts, z + h * .62, water)
    for i in range(n): (a, b), (c, d) = pts[i], pts[(i + 1) % n]; L = math.hypot(c - a, d - b); m.box((a + c) / 2, (b + d) / 2, z, L + rim * (1.16 if i % 2 else .8), rim, h, edge, k=.2, turn=math.atan2(d - b, c - a))

def field(m, x, y, w, d, crop='wheat', rows=7, r=.018, seed=0, z=0, sq=1.1, gap=1.6, turn=0, wall_=None, soil='earth'):
    """rows of a crop, with a low stone wall round it if wanted"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .010, soil, k=.4)
        for i in range(rows):
            X = -w / 2 + w * (i + .5) / rows; m.box(X, 0, .008, w / rows * .6, d * .97, .009, crop, k=.3); n = max(2, int(d / (r * gap)))
            for j in range(n): m.bush(X + (rnd(i * 31 + j, seed) - .5) * r * .4, -d / 2 + d * (j + .5) / n, .016, r * (.8 + .4 * rnd(j, i + seed)), crop, i + j, seg=5, sq=sq)
        if wall_:
            for i in range(4): a, b = (w, d) if i % 2 == 0 else (d, w); m.at(0, 0, 0, i * pi / 2).__enter__(); m.box(0, -b / 2 - .012, 0, a + .05, .02, .026, wall_, k=.2); m.M.pop()

# ---------- things that grow and walk ----------
def olive(m, x, y, z, h, seed=0):
    """an old olive: a thick twisted trunk that forks, and a grey-green head in separate clouds"""
    m.tube([(x, y, z), (x + h * .03 * cos(seed), y + h * .03, z + h * .2), (x - h * .04, y, z + h * .42)], h * .075, 'cedarpale', 7, r1=h * .04); m.tube([(x + h * .02, y, z + h * .2), (x + h * .14, y + h * .03, z + h * .45)], h * .045, 'cedarpale', 6, r1=h * .025)
    for i in range(9): a = i * 2.4 + seed; q = h * (.10 + .22 * ((i * 5 % 9) / 9)); m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.42 + .30 * rnd(i, seed + 3)), h * (.15 + .05 * rnd(i, seed)), 'olive', seed + i, seg=7, sq=.78)
def oak(m, x, y, z, h, seed=0, mat='oak'):
    """an evergreen oak of Ajlun: short trunk, broad dark head"""
    m.tube([(x, y, z), (x + h * .02, y, z + h * .42)], h * .055, 'cedar', 7, r1=h * .035)
    for i in range(11): a = i * 2.4 + seed; t = i / 10; q = h * .30 * (1 - t ** 1.6) + h * .03; m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.36 + .40 * t), h * (.17 + .045 * rnd(i, seed)), mat, seed + i, seg=7, sq=.82)
def acacia(m, x, y, z, h, seed=0):
    """an umbrella thorn: leaning stems under a flat spreading crown"""
    for i in range(3): a = seed + i * 2.1; m.tube([(x, y, z), (x + cos(a) * h * .10, y + sin(a) * h * .10, z + h * .35), (x + cos(a) * h * .34, y + sin(a) * h * .34, z + h * .80)], h * .040, 'cedarpale', 6, r1=h * .018)
    for i in range(8): a = seed + i * 2.4; q = h * .50 * ((i + .5) / 8) ** .6; m.bush(x + cos(a) * q, y + sin(a) * q, z + h * (.80 + .07 * rnd(i, seed) - .05 * q / h), h * (.20 + .04 * rnd(i, seed + 2)), 'acacia', i + seed, seg=8, sq=.38)
def tuft(m, x, y, z, r, seed=0, mat='scrub'): m.bush(x, y, z, r, mat, seed, sq=.6, seg=7)

def beast(m, x, y, z, turn=0, k=1, c='#8a6a48', legs='#5a4434', ears=True, horns=None, mane=None, load=None, tail=True, neck=1.0, fleece=None):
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
def sheep(m, x, y, z, turn=0, k=.8, c='wool'): beast(m, x, y, z, turn, k, '#4a3d34' if c == 'wool' else '#2b2522', '#4a3d34', fleece=c, tail=False, neck=.2)
def goat(m, x, y, z, turn=0, k=.8): beast(m, x, y, z, turn, k, '#3a2f2a', '#2b2320', horns='goat', neck=.6)
def horse(m, x, y, z, turn=0, k=1.35, c='#7a4a2c'): beast(m, x, y, z, turn, k, c, '#4e3020', mane='#2b1c14', neck=2.2)
def ox(m, x, y, z, turn=0, k=1.2, c='#8f5a3a'): beast(m, x, y, z, turn, k, c, '#4e3224', horns='ox', neck=0)

def camel(m, x, y, z, turn=0, k=1, load=None, rider=None, c='#c79a62', sit=False):
    """a dromedary about .17 tall, looking along +x: deep chest, one high hump, long curved neck. load: a surface for its packs; rider: a clothes number; sit: lying down"""
    dk = '#8f6a42'
    with m.at(x, y, z - (.062 if sit else 0) * k, turn, k):
        def egg(cx, cy, cz, a, b, h, mat=c, n=10, lean=0):
            with m.at(cx, cy, cz, 0, 1, 0, lean): pr = [(sin(pi * i / 6), -cos(pi * i / 6)) for i in range(7)]; [m.face([(a * r * cos(t), b * r * sin(t), h * zz) for r, zz, t in q], mat, k=.2) for i in range(6) for j in range(n) for q in [[(pr[i][0], pr[i][1], 2 * pi * j / n), (pr[i][0], pr[i][1], 2 * pi * (j + 1) / n), (pr[i + 1][0], pr[i + 1][1], 2 * pi * (j + 1) / n), (pr[i + 1][0], pr[i + 1][1], 2 * pi * j / n)][(0 if i else 1):]] if 0 < i < 5]; m.lathe(0, 0, 0, [(0, -h)] + [(1e-4 + a * .5, -h * .866)], n, mat, k=.2, plan=lambda t: math.hypot(cos(t), sin(t) * b / a)); m.lathe(0, 0, 0, [(a * .5, h * .866), (0, h)], n, mat, k=.2, plan=lambda t: math.hypot(cos(t), sin(t) * b / a))
        egg(0, 0, .100, .062, .027, .030); egg(.040, 0, .098, .030, .025, .031); egg(-.046, 0, .100, .026, .024, .028); egg(-.004, 0, .128, .032, .019, .032)
        m.tube([(.055, 0, .100), (.083, 0, .096), (.100, 0, .116), (.106, 0, .146), (.112, 0, .166)], .0175, c, 9, k=.15, r1=.0095)
        m.tube([(.104, 0, .170), (.126, 0, .168), (.146, 0, .158)], .0115, c, 8, k=.15, r1=.0072); [m.tube([(.106, q * .007, .176), (.101, q * .011, .186)], .0036, dk, 5, r1=.0015) for q in (-1, 1)]
        if sit: [m.tube([(a - .02, q * .020, .068), (a + .022, q * .022, .070)], .010, c, 7, k=.15) for a in (-.045, .045) for q in (-1, 1)]
        else:
            for q in (-1, 1):
                m.tube([(.046, q * .015, .092), (.047, q * .016, .046), (.046, q * .016, .006)], .0098, c, 7, k=.15, r1=.0052); m.tube([(-.050, q * .015, .098), (-.060, q * .016, .050), (-.052, q * .016, .006)], .0115, c, 7, k=.15, r1=.0052)
                for a in (.048, -.050): m.box(a, q * .016, 0, .018, .014, .008, dk, k=.1)
        m.tube([(-.070, 0, .108), (-.080, 0, .086), (-.078, 0, .062)], .0035, dk, 5)
        if load:
            m.mesh(lambda u, v: (-.034 + .060 * u, -.036 * cos(pi * v), .100 + .066 * sin(pi * v) ** .7 - .012 * abs(cos(pi * v))), 3, 8, load, k=.12); m.mesh(lambda u, v: (-.034 + .060 * (1 - u), -.0355 * cos(pi * v), .0995 + .065 * sin(pi * v) ** .7 - .012 * abs(cos(pi * v))), 3, 8, load, k=.12)
            for q in (-1, 1): m.tube([(-.036, q * .040, .098), (.030, q * .040, .098)], .0175, 'linen' if load != 'linen' else 'madder', 8, k=.12); m.ring(-.018, q * .040, .078, .002, .018, .038, 8, 'cedar', .1) if 0 else None
        if rider is not None: person(m, -.002, 0, .150, rider, .075, pi / 2)

def tent(m, x, y, z, w=.5, d=.26, h=.13, turn=0, mat='goat', poles=5, inside='madder', seed=0):
    """a long low Bedouin tent of goat hair, open to the south: peaks over the poles, sagging between, its bright dividing cloth, rugs and cushions"""
    with m.at(x, y, z, turn):
        n = (poles - 1) * 6; top = lambda u: h * (1 - .13 * (1 - cos(u * (poles - 1) * 2 * pi)) / 2 - .16 * (2 * u - 1) ** 2)
        def f(u, v):
            X = -w / 2 + w * u
            if v < .4: t = v / .4; return (X, -d * .5 + d * .32 * t, h * .62 + .008 * cos(u * (poles - 1) * 2 * pi) + (top(u) - h * .62) * t ** .8)
            t = (v - .4) / .6; return (X * (1 + .04 * t), -d * .18 + d * .68 * t, top(u) * (1 - t) + h * .10 * t - h * .09 * sin(t * pi))
        m.mesh(f, n, 10, mat, k=.3, uv=(w / .3, d / .22)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .005))(f(1 - u, v)), n, 5, mat, k=.3, uv=(w / .3, d / .22))
        for s in (-1, 1): m.both([(s * w * .51, -d * .46, 0), (s * w * .53, d * .5, 0), (s * w * .515, d * .5, h * .13), (s * w * .50, -d * .14, h * .74), (s * w * .495, -d * .48, h * .56)], mat, k=.3)
        m.both([(-w * .52, d * .49, 0), (w * .52, d * .49, 0), (w * .515, d * .485, h * .14), (-w * .515, d * .485, h * .14)], mat, k=.3)
        m.both([(w * .07, -d * .42, 0), (w * .06, d * .36, 0), (w * .06, d * .30, h * .26), (w * .065, -d * .16, h * .84), (w * .07, -d * .42, h * .6)], inside, k=.13)
        for i in range(poles): X = (-.5 + i / (poles - 1)) * w * .96; m.tube([(X, -d * .5, 0), (X, -d * .49, h * .64)], .0055, 'cedarpale', 5); m.tube([(X, -d * .5, h * .62), (X * 1.03, -d * .78, 0)], .0026, '#d9c49a', 4)
        m.box(-w * .2, -d * .16, 0, w * .42, d * .5, .006, 'madder', k=.16); m.box(w * .28, -d * .16, 0, w * .32, d * .5, .006, 'indigo', k=.16)
        for i in range(4): m.box(-w * .36 + i * w * .11, d * .10, .004, w * .09, .032, .024, ['saffron', 'madder', 'linen', 'indigo'][i], k=.1, bev=.005)

# ---------- pots and boats ----------
def jar(m, x, y, z, h=.05, lean=0, mat='terracotta', turn=0):
    """a store jar with two ears"""
    with m.at(x, y, z, turn, h / .05, lean): m.lathe(0, 0, 0, [(.007, 0), (.014, .010), (.018, .026), (.014, .039), (.007, .044), (.009, .050), (0, .049)], 10, mat, k=.1); [m.tube([(q * .014, 0, .036), (q * .021, 0, .043), (q * .008, 0, .047)], .0024, mat, 4) for q in (-1, 1)]
def pithos(m, x, y, z, h, mat='terracotta'): m.lathe(x, y, z, [(h * .16, 0), (h * .38, h * .38), (h * .40, h * .6), (h * .22, h * .88), (h * .27, h), (h * .19, h), (h * .17, h * .9), (0, h * .88)], 14, mat, k=.15); m.ring(x, y, z + h * .55, h * .395, .003, h * .04, 14, mat, .1)

def sacks(m, x, y, z, n=5, seed=0, mat='linen'):
    for i in range(n): a = i * 2.4 + seed; q = .016 * i ** .7; m.bush(x + cos(a) * q, y + sin(a) * q, z + (.018 if i == 0 and n > 3 else 0), .017, [mat, 'mudwash', 'wool'][i % 3], i, seg=7, sq=.72)
def awning(m, x, y, z, w, d, h=.085, mat='madder', turn=0):
    """a striped market shade on four poles with goods under it"""
    with m.at(x, y, z, turn):
        [m.tube([(p * w * .46, r * d * .46, 0), (p * w * .46, r * d * .46, h + (.012 if r > 0 else 0))], .0048, 'cedar', 5) for p in (-1, 1) for r in (-1, 1)]; f = lambda u, v: (-w / 2 + w * u, -d / 2 + d * v, h + .004 + .016 * v - .014 * sin(pi * u)); m.mesh(f, 6, 3, mat, k=.15); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .004))(f(1 - u, v)), 6, 3, mat, k=.15)
        m.box(0, d * .12, 0, w * .8, d * .36, .034, 'cedarpale', k=.15); [m.bush(-w * .3 + w * .15 * i, d * .12, .034, .014, ['#c9852c', '#a8322a', 'wheat', '#6f8a4a', '#7c5233'][i], i, seg=6) for i in range(5)]

def ship(m, L, B, H, x=0, y=0, z=0, turn=0, rise=1.0, side=('cedar', 'madder', 'saffron'), prow=None, ram=False, n=24, w=7, stations=None):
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
        m.mesh(lambda u, v: f(1 - u, v), 14, 10, mat, k=.3, uv=(1, 1)); m.mesh(lambda u, v: (lambda p: (p[0] - .006, p[1], p[2]))(f(u, v)), 14, 10, mat, k=.3, uv=(1, 1))
        m.tube([(0, -w * .54, z1 - .01), (0, 0, z1 + .015), (0, w * .54, z1 - .01)], .011, 'cedar', 6)
        for i in range(5): m.tube([(lambda p: (p[0] + .004, p[1], p[2]))(f(.1 + .2 * i, t / 6)) for t in range(7)], .003, '#efe6d2', 3)

def oars(m, hull, n, L, H, u0=.24, u1=.76, reach=.2, z=.0, mat='cedarpale'):
    for s in (-1, 1):
        for i in range(n): u = u0 + (u1 - u0) * i / (n - 1); a = hull(u, .7, s); m.tube([a, (a[0] - .05, a[1] + s * reach, .012)], .0045, mat, 4); m.box(a[0] - .052, a[1] + s * (reach + .012), .004, .012, .05, .012, mat, k=.1)

def rockbase(m, pts, h, mat='gorge', out=1.12, k=.4, seed=0, top='roofclay'):
    """a low shelf of sea rock under a plan"""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; P = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        for t in (0, .5): P.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    lo = [(cx + (p[0] - cx) * out * (1 + .1 * (rnd(i, seed) - .3)), cy + (p[1] - cy) * out * (1 + .1 * (rnd(i, seed) - .3)), 0) for i, p in enumerate(P)]; up = [(p[0], p[1], h) for p in P]; N = len(P)
    ccw = sum(P[i][0] * P[(i + 1) % N][1] - P[(i + 1) % N][0] * P[i][1] for i in range(N)) > 0
    for i in range(N): j = (i + 1) % N; f = [lo[i], lo[j], up[j], up[i]]; m.face(f if ccw else f[::-1], mat, k=k)
    m.prism([(p[0], p[1]) for p in P], h - .002, .002, mat, top)
