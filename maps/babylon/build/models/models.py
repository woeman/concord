#!/usr/bin/env python3
"""Every sculpted piece on the Babylon map, modelled here from plans, photographs and measured drawings (see SOURCES.md).

    node ../walls.mjs /tmp/art/walls                      the glazed brick pictures, first
    python3 models.py /tmp/art/walls ../../models [names]    writes <name>.glb; with no names, all of them
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit
from kit import Shape, T, pi
from PIL import Image

MODELS = {}
def model(size=512, **k):
    def add(f): MODELS[f.__name__] = (f, size, k); return f
    return add
def ground(s, r, mat='earth', k=.8, n=28, h=.05, rng=None, y=0):  # a low uneven apron of trodden earth, so that nothing stands on a hard edge
    rng = rng or random.Random(4); R = [rng.uniform(.9, 1.06) for _ in range(n)]
    P = [(r * R[i] * math.cos(T * i / n), y + r * k * R[i] * math.sin(T * i / n), -.02) for i in range(n)] + [(r * .86 * R[i] * math.cos(T * i / n), y + r * .86 * k * R[i] * math.sin(T * i / n), h) for i in range(n)] + [(0, y, h * 1.1)]
    s.mesh(P, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)], mat)

def stream(s, x, y, w, d, z=.062, seed=1, bank='earth2'):  # still water beside a landmark: wavering edges, rounded ends and a low bank of mud, never a bare slab
    R = random.Random(seed); n = 15; side = lambda q: [(x - w / 2 + w * i / (n - 1), y + q * d / 2 * (max(0, 1 - abs(2 * i / (n - 1) - 1) ** 5) ** .5) * R.uniform(.88, 1.06)) for i in range(n)]
    lo, up = side(-1), side(1); ring = lo + up[-2:0:-1]; m = len(ring); s.poly([(a, b, z) for a, b in ring], 'canal'); P = []
    for k, h in ((0, z - .004), (.03, z + .022), (.1, z - .03), (.13, -.02)):
        for i, (a, b) in enumerate(ring):
            u, v = ring[i - 1], ring[(i + 1) % m]; tx, ty = v[0] - u[0], v[1] - u[1]; l = math.hypot(tx, ty) or 1; P.append((a + ty / l * k, b - tx / l * k, h))
    s.mesh(P, [(j * m + i, (j + 1) * m + i, (j + 1) * m + (i + 1) % m, j * m + (i + 1) % m) for j in range(3) for i in range(m)], bank)

# ---------------------------------------------------------------- the Ishtar Gate, both gates and the walled street
def gatehouse(s, w, d, h, tw, th, arch, front, y0, back=False):
    """A gate block w wide and d deep with two towers tw wide standing th high in front of it."""
    s.wall(-w / 2, w / 2, 0, h, y0, d, 'lapis', [(0, arch, h * .5, arch * .95)], inner='inner', front='front', uvbox=(-w / 2, w / 2, 0, h), n=12)
    s.rows(0, y0 + d / 2, h, w - .04, d - .04, .13, 'lapis2', mw=.15, mt=.07, cap='gold')
    for q in (-1, 1):
        x = q * (w / 2 + tw / 2 - .06); y = y0 - .1; e = d + .2
        for a, b, U in (((x - tw / 2, y), (x + tw / 2, y), 1), ((x + tw / 2, y), (x + tw / 2, y + e), e / tw), ((x + tw / 2, y + e), (x - tw / 2, y + e), 1), ((x - tw / 2, y + e), (x - tw / 2, y), e / tw)):
            s.poly([(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], th), (a[0], a[1], th)], 'tower', [(0, 0), (U, 0), (U, 1), (0, 1)])
        s.poly([(x - tw / 2, y, th), (x + tw / 2, y, th), (x + tw / 2, y + e, th), (x - tw / 2, y + e, th)], 'roof')
        s.box(x, y + e / 2, th - .015, tw + .06, e + .06, .05, 'gold', top='roof', skip=''); s.rows(x, y + e / 2, th + .035, tw + .01, e + .01, .15, 'lapis2', mw=.14, mt=.07, cap='gold')
    # the gold bands that frame the arch
    for k in range(12):
        a, b = pi * k / 12, pi * (k + 1) / 12; r0, r1 = arch * 1.0, arch * 1.17; z = h * .5; f = lambda r, t: (-r * math.cos(t), y0 - .012, z + r * .95 * math.sin(t))
        s.poly([f(r0, a), f(r0, b), f(r1, b), f(r1, a)][::-1], 'gold')
    for q in (-1, 1): s.box(q * arch * 1.085, y0 - .006, 0, arch * .17, .014, h * .5, 'gold', skip='kb')
@model(1024, footprint=1.0, ao=.7)
def ishtar():
    s = Shape(); R = random.Random(3); s.box(0, 1.1, -.05, 4.6, 6.4, .07, 'earth', .97)
    s.box(0, .9, .02, .92, 6.2, .02, 'pave', skip='b'); s.box(0, .9, .02, .5, 6.2, .025, 'pavered', skip='b')
    gatehouse(s, 1.12, .55, 1.62, .52, 1.95, .27, 'front', 0)
    s.box(-.86, .95, .02, .4, .95, 1.3, 'lapis'); s.box(.86, .95, .02, .4, .95, 1.3, 'lapis')
    for q in (-1, 1): s.rows(q * .86, .95, 1.32, .4, .93, .12, 'lapis2', mw=.14, mt=.06, cap='gold')
    gatehouse(s, 1.4, .8, 2.2, .66, 2.65, .3, 'front', 1.5)
    # the walls of the street, with sixty lions on each side in the real one
    for q in (-1, 1):
        x = q * .612; L = 1.75; y0, y1 = -.12 - L, -.12
        f = [(x - q * .0, y0, .02), (x, y1, .02), (x, y1, .74), (x, y0, .74)]; s.poly(f[::-1] if q > 0 else f, 'street', [(0, 1), (1, 1), (1, 0), (0, 0)] if q > 0 else [(0, 0), (1, 0), (1, 1), (0, 1)])
        s.box(q * .74, (y0 + y1) / 2, .02, .24, L, .72, 'brick', skip='b'); s.merlons((q * .66, y0, 0), (q * .66, y1, 0), .74, .15, .11, .07, 'lapis2', cap='gold')
        for k in range(3): s.box(q * .86, y0 + .25 + k * .62, .02, .18, .26, .9, 'brick2'); s.rows(q * .86, y0 + .25 + k * .62, .92, .18, .26, .07, 'brick2', mw=.08, mt=.04)
        # the double city wall runs off to each side
        for yy, hh, ww in ((.28, 1.15, .22), (1.9, 1.6, .3)):
            s.box(q * 1.72, yy, .0, 1.1, ww, hh, 'brick', .995); s.merlons((q * 1.72 - .55, yy - ww / 2 + .035, 0), (q * 1.72 + .55, yy - ww / 2 + .035, 0), hh, .12, .09, .06, 'brick2')
            s.box(q * 1.98, yy, 0, .3, ww + .16, hh + .2, 'brick2', .98); s.rows(q * 1.98, yy, hh + .2, .3, ww + .15, .08, 'brick2', mw=.1, mt=.05)
    for k in range(9): s.person(R.uniform(-.18, .18), -1.9 + k * .22 + R.uniform(-.05, .05), .045, R, 1.0)
    for x, y in ((-1.5, -.8), (-1.9, -1.3), (1.5, -.7), (1.95, -1.2), (-1.35, -1.6), (1.35, -1.7), (-1.6, 3.2), (1.7, 3.3), (1.2, 3.8), (-1.1, 3.9)): s.palm(x, y, 0, R.uniform(.7, 1.0), R, 1.05, leaves=13)
    for x, y in ((-1.35, 1.15), (1.35, 1.1), (-1.8, 1.05), (1.8, 1.15)): s.house(x, y, 0, .42, .34, .3, R, 0, R.choice(['plaster', 'plaster2']))
    return s

# ---------------------------------------------------------------- Etemenanki, the great ziggurat of Babylon
@model(1024, footprint=1.0)
def etemenanki():
    # seven stages, 91 m on a side and 91 m high in the tablet from Esagil; a long middle stair and two along the front
    s = Shape(); R = random.Random(7); s.box(0, -.55, -.05, 6.4, 7.5, .1, 'pave', .985)
    W = [4.55, 3.9, 3.05, 2.55, 2.1, 1.65, 1.25]; H = [1.65, .9, .32, .32, .32, .32, .75]; z = .05; col = ['brick', 'brick2', 'burnt', 'brick2', 'brick', 'burnt', 'lapis']
    for i, (w, h, c) in enumerate(zip(W, H, col)):
        s.box(0, 0, z, w, w, h, c, 1 - .035 * h, top='pave'); n = max(3, round(w / .34)) if i < 6 else 5
        for k in range(n):  # buttresses: every face of a Mesopotamian tower is ribbed
            q = (k + .5) / n * w * .97 - w * .485
            for a in range(4): s.push(turn=a * pi / 2); s.box(q, -w / 2 - .005, z, w / n * .5, .07, h * .98, c, 1, ty=.6); s.pop()
        if i == 6: s.rows(0, 0, z + h, w - .04, w - .04, .16, 'lapis2', mw=.17, mt=.07, cap='gold'); s.box(0, 0, z - .0, w + .06, w + .06, .06, 'gold'); s.box(0, 0, z + h - .05, w + .05, w + .05, .052, 'gold', top='pave'); s.box(0, -w / 2 - .035, z + .06, .3, .06, .46, 'dark'); s.box(0, -w / 2 - .03, z + .52, .42, .08, .05, 'gold'); [s.box(e * .18, -w / 2 - .03, z + .06, .06, .08, .46, 'gold') for e in (-1, 1)]
        else: s.box(0, 0, z + h - .02, w * (1 - .035 * h) + .05, w * (1 - .035 * h) + .05, .05, 'brick2', top='pave')
        z += h
    top2 = .05 + H[0] + H[1]
    # the great middle stair, straight out from the front, and the two against the wall
    n = 24; L = 1.95; h2 = top2 - .05
    for k in range(n): u = k / n; s.box(0, -W[1] / 2 - L * (1 - u) + L / n / 2 - .0, .05, .62, L / n + .002, h2 * (k + 1) / n, 'pave', skip='bk')
    for q in (-1, 1):
        y0, y1 = -W[1] / 2 - L, -W[1] / 2; x = q * .37
        for a, b in ((x - .06, x + .06),): P = [(a, y0 - .05, .05), (a, y1, .05), (a, y1, .05 + h2 + .14), (a, y0 - .05, .2)]; s.poly(P[::-1], 'brick2'); s.poly([(b, *p[1:]) for p in P], 'brick2'); s.poly([(a, y0 - .05, .2), (b, y0 - .05, .2), (b, y1, .05 + h2 + .14), (a, y1, .05 + h2 + .14)], 'gold'); s.poly([(a, y0 - .05, .05), (b, y0 - .05, .05), (b, y0 - .05, .2), (a, y0 - .05, .2)], 'brick2')
        m = 18; w0 = W[0] / 2; run = w0 - .45
        for k in range(m): u = (k + 1) / m; s.box(q * (w0 - run * (k + .5) / m), -w0 - .2, .05, run / m + .002, .42, H[0] * u, 'pave', skip='bk')
        s.box(q * (w0 - run - .13 + .0), -w0 - .2, .05, .3, .42, H[0], 'brick2', top='pave')
    # the walled precinct, a few trees and the houses of the priests
    for x0, y0, x1, y1 in ((-2.97, -4.05, 2.97, -4.05), (2.97, -4.05, 2.97, 2.97), (2.97, 2.97, -2.97, 2.97), (-2.97, 2.97, -2.97, -4.05)):
        L2 = math.hypot(x1 - x0, y1 - y0); s.push((x0 + x1) / 2, (y0 + y1) / 2, .05, math.atan2(y1 - y0, x1 - x0)); f = y0 == y1 == -4.05
        for q in (-1, 1): s.box(q * (L2 / 4 + .2), 0, 0, L2 / 2 - .4, .16, .42, 'plaster2'); s.merlons((q * .42, -.0, 0), (q * L2 / 2, 0, 0), .42, .13, .09, .07, 'plaster2'); s.box(q * .34, 0, 0, .24, .3, .62, 'lapis' if f else 'brick2'); s.rows(q * .34, 0, .62, .24, .3, .08, 'lapis2' if f else 'brick2', mw=.09, mt=.05, cap='gold' if f else None)
        s.pop()
    for x, y in ((2.62, -2.55), (-2.62, -2.5), (2.65, 1.2), (-2.65, .4), (-2.6, 2.5), (2.55, 2.6), (1.4, -3.2), (-1.4, -3.3), (2.3, -3.6), (-2.3, -3.5)): s.palm(x, y, .05, R.uniform(.55, .75), R, .95, leaves=12)
    for k in range(7): s.person(R.uniform(-.9, .9), -3.75 + R.uniform(-.15, .15), .06, R, 1.0)
    return s

# ---------------------------------------------------------------- houses, a village, a town, a farm
@model(512)
def house():
    s = Shape(); R = random.Random(11); ground(s, .62, 'earth', .85); s.house(-.12, .05, .04, .62, .5, .34, R); s.house(.33, .1, .04, .3, .36, .26, R, 0, 'plaster2', extra=False)
    s.box(.1, -.33, .04, .74, .04, .13, 'plaster3'); s.box(.46, -.17, .04, .04, .34, .13, 'plaster3'); s.palm(-.42, -.28, .03, .66, R, .82); s.jars(.28, -.2, .04, 4, R); s.box(.05, -.2, .04, .12, .12, .07, 'plaster3', .8); return s
@model(512)
def house2():
    s = Shape(); R = random.Random(23); ground(s, .6, 'earth', .85); s.house(.05, .12, .04, .5, .42, .44, R, .0, 'plaster2'); s.house(-.34, .02, .04, .32, .5, .25, R, 0, 'plaster')
    for k in range(6): s.box(.36 + .0, -.1 + k * .055 - .06, .04, .12, .055, .07 * (k + 1), 'plaster3')
    s.palm(.42, -.3, .03, .55, R, .75); s.palm(.33, -.36, .03, .4, R, .6); s.jars(-.1, -.25, .04, 3, R); s.box(-.02, -.22, .25, .3, .2, .012, 'awning1'); [s.box(-.02 + a * .14, -.31, .04, .014, .014, .21, 'wood') for a in (-1, 1)]; return s
@model(768)
def village():
    s = Shape(); R = random.Random(5); ground(s, 1.15, 'earth', .85)
    for x, y, w, d, h, t in ((-.62, .42, .42, .36, .28, .2), (-.15, .52, .46, .34, .36, -.1), (.38, .46, .4, .38, .27, .12), (.72, .08, .34, .4, .3, 1.4), (-.78, -.05, .36, .34, .25, 1.75), (-.38, -.42, .4, .32, .3, .1), (.2, -.5, .44, .34, .26, -.15), (.58, -.4, .3, .28, .24, .3)): s.house(x, y, .045, w, d, h, R, t, R.choice(['plaster', 'plaster2', 'plaster3']))
    s.turn(0, 0, .04, [(.11, 0), (.11, .08), (.08, .08), (.08, .02)], 'stone', 12, sm=False); s.cyl(0, 0, .05, .08, .02, 'water', 12); [s.box(q * .12, 0, .04, .02, .02, .22, 'wood') for q in (-1, 1)]; s.box(0, 0, .25, .28, .02, .02, 'wood')
    for x, y in ((-.95, .3), (.98, -.2), (.1, .82), (-.62, -.72), (.95, .4), (-.35, .82), (.3, .14)): s.palm(x, y, .03, R.uniform(.5, .75), R, .85, leaves=12)
    for k in range(5): s.person(R.uniform(-.35, .3), R.uniform(-.2, .25), .045, R, .95)
    s.jars(.2, -.16, .045, 5, R); return s
@model(768)
def town():
    # a quarter like the Merkes: crooked lanes, houses shut to the street, each round its own court; a small temple in the middle
    s = Shape(); R = random.Random(9); ground(s, 1.5, 'earth', .92, n=36)
    def court(x, y, w, d, h, t, m):
        s.push(x, y, .045, t); q = w * .3
        for a in ((0, -d / 2 + q / 2, w, q, h), (0, d / 2 - q / 2, w, q, h * 1.25), (-w / 2 + q / 2, 0, q, d - 2 * q, h * .95), (w / 2 - q / 2, 0, q, d - 2 * q, h)):
            s.box(a[0], a[1], 0, a[2], a[3], a[4], m, 1, top='roof'); e = .028
            for b in ((0, -a[3] / 2 + e / 2, a[2], e), (0, a[3] / 2 - e / 2, a[2], e), (-a[2] / 2 + e / 2, 0, e, a[3] - 2 * e), (a[2] / 2 - e / 2, 0, e, a[3] - 2 * e)): s.box(a[0] + b[0], a[1] + b[1], a[4], b[2], b[3], .045, m)
        s.box(0, 0, 0, w - 2 * q, d - 2 * q, .02, 'pave'); s.box(-.05, -d / 2 - .004, 0, .1, .012, .18, 'wood', skip='kb'); s.box(-.05, -d / 2 - .012, .18, .15, .03, .02, 'plaster2')
        for i in range(3): s.box((i - 1) * w * .28 + .05, -d / 2 - .003, h * .66, .045, .01, .05, 'dark', skip='kb')
        for i in range(3): s.box(w / 2 + .003, (i - 1) * d * .28, h * .62, .01, .045, .05, 'dark', skip='lb'); s.box(-w / 2 - .003, (i - 1) * d * .28, h * .62, .01, .045, .05, 'dark', skip='rb')
        s.pop()
    M = ['plaster', 'plaster2', 'plaster3', 'plaster2']
    for x, y, w, d, h, t in ((-.95, .62, .6, .52, .36, .08), (-.28, .82, .58, .5, .42, -.05), (.4, .8, .56, .5, .36, .04), (1.0, .55, .52, .5, .4, -.1), (-1.08, -.02, .5, .52, .34, .02), (1.1, -.1, .48, .54, .36, .06), (-.92, -.62, .56, .5, .38, -.08), (-.27, -.82, .56, .48, .34, .05), (.38, -.8, .54, .5, .4, -.03), (.95, -.68, .5, .46, .34, .1)): court(x, y, w, d, h, t, R.choice(M))
    s.push(0, .02, .045); s.box(0, 0, 0, .95, .74, .1, 'brick2', .98, top='pave'); s.box(0, .1, .1, .8, .46, .42, 'white', 1, top='roof')
    for k in range(7): s.box((k - 3) * .118, -.135, .1, .05, .03, .42, 'white')
    s.rows(0, .1, .52, .8, .46, .07, 'white', mw=.08, mt=.04); s.box(0, -.14, .1, .15, .04, .28, 'lapis'); s.box(0, -.163, .1, .09, .01, .22, 'dark'); [s.box(q * .16, -.17, .1, .12, .1, .54, 'white') for q in (-1, 1)]; [s.rows(q * .16, -.17, .64, .12, .1, .05, 'lapis2', mw=.05, mt=.03, cap='gold') for q in (-1, 1)]; [s.box(0, -.4 - k * .03, 0, .3, .035, .1 - k * .03, 'pave') for k in range(3)]; s.pop()
    for x, y in ((-1.36, .35), (1.4, .28), (-.62, .36), (.66, .3), (-1.34, -.4), (.68, -.38), (-.62, -.34), (1.38, -.45), (.05, 1.2), (-.6, -1.2), (.7, -1.15)): s.palm(x, y, .03, R.uniform(.5, .8), R, .85, leaves=11)
    for x, y, m in ((-.55, .03, 'awning1'), (.62, -.02, 'awning2'), (.05, -.48, 'awning1')): s.box(x, y, .26, .22, .15, .012, m); [s.box(x + a * .1, y + b * .065, .045, .01, .01, .21, 'wood') for a in (-1, 1) for b in (-1, 1)]; s.box(x, y, .045, .18, .1, .07, 'wood')
    for k in range(12): a = R.uniform(0, T); r = R.uniform(.5, .62); s.person(r * math.cos(a), r * .8 * math.sin(a), .045, R, .9)
    return s
def field(s, x, y, w, d, mat, turn=0): s.push(x, y, .03, turn); s.box(0, 0, 0, w, d, .035, mat, .97); s.pop()
@model(768)
def farm():
    s = Shape(); R = random.Random(15); ground(s, 1.25, 'earth2', .8, h=.035)
    # a canal along the front, with a shaduf: a pole, a bucket, and a lump of clay to balance it
    stream(s, 0, -.62, 1.9, .2)
    for i, (x, m) in enumerate(((-.8, 'crop'), (-.42, 'gold crop'), (-.04, 'sesame'))): field(s, x, -.18, .33, .56, m); s.box(x + .19, -.2, .02, .04, .6, .02, 'canal')
    for i, (x, m) in enumerate(((-.8, 'gold crop'), (-.42, 'crop'))): field(s, x, .45, .33, .5, m)
    s.house(.45, .35, .03, .52, .4, .3, R, -.05); s.house(.88, .2, .03, .26, .34, .22, R, .05, 'plaster2', extra=False)
    for x, y in ((.3, -.1), (.55, -.2)): s.turn(x, y, .03, [(.1, 0), (.12, .08), (.1, .19), (.05, .27), (.005, .3)], 'plaster3', 10)
    s.push(.72, -.48, .03); s.box(-.05, 0, 0, .05, .05, .26, 'plaster3', .7); s.box(.05, 0, 0, .05, .05, .26, 'plaster3', .7); s.tube([(0, .3, .16), (0, -.05, .27), (0, -.34, .4)], .011, 'wood', 5); s.turn(0, .3, .1, [(.01, 0), (.05, .03), (.045, .08), (.01, .11)], 'earth', 8); s.tube([(0, -.33, .4), (0, -.33, .1)], .004, 'mat', 4); s.turn(0, -.33, .04, [(.02, 0), (.035, .06)], 'wood', 8); s.pop()
    for x, y in ((-1.02, .15), (-.98, -.42), (1.05, .5), (.15, .7), (-.15, .66), (.12, -.42), (1.0, -.38), (-.62, .82)): s.palm(x, y, .02, R.uniform(.55, .85), R, .9, leaves=12)
    for k in range(4): s.person(R.uniform(-.7, .6), R.uniform(-.5, .1), .05, R, .95)
    for k in range(7): x, y = .75 + R.uniform(-.22, .2), -.08 + R.uniform(-.1, .1); s.turn(x, y, .055, [(.005, -.02), (.028, 0), (.03, .02), (.005, .042)], 'wool', 7); s.box(x + .03, y, .065, .022, .018, .022, 'hair')
    return s

# ---------------------------------------------------------------- the brickworks: a kiln, rows of brick drying in the sun, clay pits
@model(512)
def kiln():
    s = Shape(); R = random.Random(19); ground(s, 1.15, 'earth', .85)
    s.push(-.32, .2, .04); s.box(0, 0, 0, .8, .62, .5, 'burnt', .9, top='soot')
    for q in (-1, 0, 1):
        x = q * .25; P = [(x - .07, -.325, 0), (x + .07, -.325, 0)] + [(x + .07 * math.cos(pi * k / 8), -.31 - .0 * k, .1 + .08 * math.sin(pi * k / 8)) for k in range(9)]; s.poly(P, 'fire' if q else 'fire'); s.box(x, -.33, .185, .19, .03, .025, 'brick2')
    [s.box(q * .365, 0, .5, .05, .57, .12, 'burnt') for q in (-1, 1)]; [s.box(0, q * .27, .5, .7, .05, .12, 'burnt') for q in (-1, 1)]; [s.cyl(-.22 + i * .22, -.1 + j * .2, .48, .04, .1, 'soot', 8, .03) for i in range(3) for j in range(2)]; [s.box(.5 + .0, -.1 + k * .07, 0, .22, .07, .08 * (k + 1), 'brick2') for k in range(5)]; s.pop()
    m = ['brick2', 'plaster2', 'lapis']
    for r in range(3):
        for c in range(9): s.box(.1 + c * .1, -.35 - r * .15, .04, .07, .045, .035 + .035 * ((c + r) % 3 > 0), m[0 if r < 2 else 2] if (c + r) % 4 else 'plaster2')
    for x, y, a in ((.42, .1, 3), (.68, .12, 4), (.55, .35, 5)):
        for k in range(a): s.box(x, y, .04 + k * .05, .2, .15, .046, 'lapis' if x == .68 else 'burnt', .98, turn=.05 * (k % 2))
    s.cyl(-.62, -.42, .03, .25, .035, 'canal', 14); s.turn(-.62, -.42, .02, [(.32, 0), (.29, .05), (.23, .03)], 'earth', 14); s.box(-.2, -.55, .04, .3, .2, .1, 'reed', .8)
    for k in range(6): s.person(R.uniform(-.35, .8), R.uniform(-.62, -.1), .045, R, .95)
    s.palm(-.95, .35, .02, .7, R, .85); s.palm(.92, .5, .02, .62, R, .8); s.palm(-.85, .55, .02, .5, R, .7); s.box(.4, .62, .04, .7, .28, .2, 'plaster3', top='mat'); return s

# ---------------------------------------------------------------- the fortress of a capital, and a market stall
@model(768)
def castle():
    s = Shape(); R = random.Random(31); ground(s, 1.32, 'earth', .95, n=32); W = 1.9
    s.turn(0, 0, .0, [(1.3, .02), (1.26, .055), (1.12, .055), (1.08, .02)], 'canal', 40) ; s.box(0, 0, .02, W + .12, W + .12, .1, 'brick2', .97)
    for a in range(4):
        s.push(turn=a * pi / 2); y = -W / 2
        if a: s.box(0, y, .1, W, .18, .56, 'brick', .985)
        else: [s.box(q * (W / 4 + .09), y, .1, W / 2 - .18, .18, .56, 'brick', .985) for q in (-1, 1)]
        s.merlons((-W / 2, y - .06, 0), (W / 2, y - .06, 0), .66, .1, .08, .05, 'brick2')
        for q in ((-1, 0, 1) if a else (-1, 1)): x = q * W / 4; s.box(x, y - .06, .1, .2, .2, .66, 'brick2', .97); s.rows(x, y - .06, .76, .2, .2, .07, 'brick2', mw=.07, mt=.04)
        s.box(-W / 2, y, .08, .36, .36, .82, 'brick', .95); s.rows(-W / 2, y, .9, .35, .35, .09, 'brick2', mw=.09, mt=.05); s.box(-W / 2, y, .84, .37, .37, .035, 'gold'); s.pop()
    s.push(0, -W / 2 - .05, .1); s.wall(-.17, .17, 0, .66, -.06, .3, 'lapis', [(0, .1, .3, .1)], inner='lapis2'); [s.box(q * .25, .06, 0, .2, .36, .86, 'lapis') for q in (-1, 1)]; [s.rows(q * .25, .06, .89, .2, .36, .08, 'lapis2', mw=.07, mt=.045, cap='gold') for q in (-1, 1)]; [s.box(q * .25, .06, .855, .225, .385, .036, 'gold', top='roof') for q in (-1, 1)]; s.box(0, .09, .66, .34, .3, .03, 'gold', top='roof'); [s.box(q * .25, .06, z, .212, .372, .03, 'cream') for q in (-1, 1) for z in (.12, .66)]; s.box(0, -.32, -.08, .24, .5, .06, 'wood'); s.pop()
    # inside: a palace round two courts, a hall with a blue front, and a date garden
    s.box(0, .3, .1, 1.3, .78, .4, 'plaster2', .99, top='roof'); s.box(-.33, .26, .5, .36, .4, .004, 'pave'); s.box(.33, .26, .5, .36, .4, .004, 'pave'); s.rows(0, .3, .5, 1.28, .76, .06, 'plaster2', mw=.08, mt=.04); s.box(0, .42, .1, .46, .4, .78, 'white', .97, top='roof'); s.rows(0, .42, .88, .44, .38, .07, 'lapis2', mw=.07, mt=.045, cap='gold'); s.box(0, .215, .52, .38, .02, .3, 'lapis'); s.box(0, .205, .52, .12, .02, .22, 'dark'); s.box(0, -.1, .1, .5, .03, .34, 'lapis'); s.box(0, -.112, .1, .12, .02, .22, 'dark'); [s.box(q * .2, -.115, .1, .05, .02, .3, 'gold') for q in (-1, 1)]
    for x, y in ((-.62, -.45), (.62, -.42), (-.38, -.6), (.4, -.62), (-.66, -.1), (.68, -.1)): s.palm(x, y, .1, R.uniform(.42, .6), R, .75, leaves=11)
    s.house(-.48, -.32, .1, .3, .24, .22, R, 0, 'plaster', extra=False); s.house(.45, -.3, .1, .28, .24, .22, R, 0, 'plaster3', extra=False)
    s.tube([(0, .42, .88), (0, .42, 1.32)], .009, 'wood', 6); s.poly([(0, .42, 1.3), (.24, .43, 1.27), (.22, .43, 1.15), (0, .42, 1.17)], 'cloth3'); s.poly([(0, .42, 1.3), (.24, .43, 1.27), (.22, .43, 1.15), (0, .42, 1.17)][::-1], 'cloth3')
    for k in range(6): s.person(R.uniform(-.35, .35), R.uniform(-.62, -.3), .1, R, .9)
    return s
@model(256)
def shaduf():  # the lifting pole of the canals: a pivot, a long pole, a lump of clay at one end and a bucket at the other
    s = Shape(); R = random.Random(151); ground(s, .62, 'earth2', .8); stream(s, .34, 0, .42, .5, seed=10)
    [s.box(-.08, q * .13, .03, .11, .09, .46, 'plaster', .75) for q in (-1, 1)]; s.tube([(-.08, -.17, .47), (-.08, .17, .47)], .016, 'wood', 6); s.tube([(-.52, 0, .34), (-.08, 0, .49), (.36, 0, .66)], .017, 'wood', 6, .011)
    s.turn(-.5, 0, .25, [(.005, 0), (.07, .03), (.085, .09), (.06, .15), (.0005, .17)], 'plaster2', 9); s.tube([(.36, 0, .66), (.36, 0, .2)], .005, 'wood', 4); s.turn(.36, 0, .1, [(.028, 0), (.05, .1), (.043, .1), (.02, .02)], 'reed', 9)
    s.person(.12, -.1, .06, R, 1.7, 'cloth1'); field(s, -.32, .33, .3, .16, 'crop'); field(s, -.32, -.33, .3, .16, 'gold crop'); return s
@model(256)
def stall():
    s = Shape(); R = random.Random(2)
    for x, m in ((-.28, 'awning1'), (.28, 'awning2')):
        [s.box(x + a * .2, b * .16, 0, .02, .02, .335 if b < 0 else .425, 'wood') for a in (-1, 1) for b in (-1, 1)]; s.poly([(x - .25, -.24, .33), (x + .25, -.24, .33), (x + .25, .2, .46), (x - .25, .2, .46)], m); s.poly([(x - .25, -.24, .33), (x + .25, -.24, .33), (x + .25, .2, .46), (x - .25, .2, .46)][::-1], m); s.box(x, -.06, 0, .4, .18, .13, 'wood')
        for k in range(4): s.turn(x - .15 + k * .1, -.06, .13, [(.04, 0), (.045, .02), (.02, .05), (.003, .06)], R.choice(['gold', 'dates', 'leaf', 'red']), 8)
    s.jars(0, -.28, 0, 5, R, 1.1); s.jars(.0, .1, 0, 3, R, 1.3); s.person(-.3, .1, 0, R, 1.6); s.person(.3, .1, 0, R, 1.6); s.person(.08, -.42, 0, R, 1.6); s.box(-.45, -.3, 0, .12, .12, .1, 'reed'); return s


# ================================================================ sights: one real place for almost every city
def people(s, R, n, x0, x1, y0, y1, z=.04, k=1):
    for _ in range(n): s.person(R.uniform(x0, x1), R.uniform(y0, y1), z, R, k)
def ribbed(s, x, y, z, w, d, h, mat, t=.96, n=6, top='pave', proud=.05, turn=0):  # a stage of a tower, with its buttresses
    s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, mat, t, top=top)
    for a, L, e in ((0, w, d), (pi / 2, d, w), (pi, w, d), (-pi / 2, d, w)):
        s.push(turn=a); m = max(2, round(n * L / max(w, d)))
        for i in range(m): s.box((i + .5) / m * L * .95 - L * .475, -e / 2 - .003, 0, L / m * .48, proud, h * .985, mat, 1, ty=.5)
        s.pop()
    s.pop()
def flight(s, x, y, z, w, run, h, mat='pave', n=14, turn=0, rail=None):  # stairs that climb away from (x, y)
    s.push(x, y, z, turn)
    for i in range(n): s.box(0, run * (i + .5) / n, 0, w, run / n + .002, h * (i + 1) / n, mat, skip='bk')
    if rail:
        for q in (-1, 1): X = q * (w / 2 + .03); s.poly([(X - .03, 0, 0), (X + .03, 0, 0), (X + .03, 0, .1), (X - .03, 0, .1)], rail); s.poly([(X - .03, 0, .1), (X + .03, 0, .1), (X + .03, run, h + .1), (X - .03, run, h + .1)], rail); s.poly([(X + .03, 0, 0), (X + .03, run, 0), (X + .03, run, h + .1), (X + .03, 0, .1)], rail); s.poly([(X - .03, 0, .1), (X - .03, run, h + .1), (X - .03, run, 0), (X - .03, 0, 0)], rail)
    s.pop()
def dome(s, x, y, z, r, h, mat, n=18): s.turn(x, y, z, [(r * math.cos(pi / 2 * i / 7), h * math.sin(pi / 2 * i / 7)) for i in range(7)] + [(.002, h)], mat, n)
def quffa(s, x, y, z, R, k=1, load=True):  # the round boat: a basket of reeds under pitch. Herodotus thought it Babylon's greatest wonder after the city itself
    s.turn(x, y, z, [(.05 * k, 0), (.13 * k, .02 * k), (.155 * k, .075 * k), (.145 * k, .12 * k), (.125 * k, .12 * k), (.13 * k, .075 * k), (.1 * k, .04 * k), (.002, .036 * k)], 'pitch', 16); s.turn(x, y, z + .115 * k, [(.15 * k, 0), (.146 * k, .012 * k), (.124 * k, .012 * k), (.122 * k, 0)], 'reed', 16)
    if load: [s.turn(x + .05 * k * math.cos(i * 2.1), y + .05 * k * math.sin(i * 2.1), z + .05 * k, [(.03 * k, 0), (.034 * k, .05 * k), (.002, .08 * k)], ('mat', 'gold', 'dates')[i], 7) for i in range(3)]; s.person(x - .08 * k, y + .02 * k, z + .04 * k, R, k * .95)
def boat(s, x, y, z, L, R, turn=0, sail=False, mat='wood'):  # a river boat with high ends
    s.push(x, y, z, turn); n = 10; P = []
    for i in range(n + 1): u = i / n * 2 - 1; w = .15 * L * (1 - u ** 4) + .004; e = .05 * L + .22 * L * u ** 4; P += [(u * L / 2, -w, e), (u * L / 2, 0, e - .09 * L * (1 - u ** 4) - .01), (u * L / 2, w, e)]
    F = [f for i in range(n) for f in ((i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3), (i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4))]; s.mesh(P, [f[::-1] for f in F], mat); s.mesh([(a, b * .9, c + .006) for a, b, c in P], F, mat)
    s.box(0, 0, .02 * L, .34 * L, .2 * L, .1 * L, 'mat'); [s.box(-.3 * L + .6 * L * i, 0, .05 * L, .03 * L, .24 * L, .015 * L, mat) for i in range(2)]
    if sail: s.tube([(0, 0, .02), (0, 0, .75 * L)], .012 * L, 'wood', 6); Q = [(-.02 * L, -.24 * L, .3 * L), (-.02 * L, .24 * L, .3 * L), (.05 * L, .25 * L, .5 * L), (0, .2 * L, .72 * L), (0, -.2 * L, .72 * L), (.05 * L, -.25 * L, .5 * L)]; s.mesh(Q, [(0, 1, 2, 5), (5, 2, 3, 4)], 'cream'); s.mesh(Q, [(5, 2, 1, 0), (4, 3, 2, 5)], 'cream')
    s.person(-.3 * L, 0, .06 * L, R, .85); s.pop()
def sheep(s, x, y, z, R, k=1, dark=False):
    a = R.uniform(0, T); s.push(x, y, z, a); m = 'wooldark' if dark else 'wool'; s.turn(0, 0, .03 * k, [(.004, -.004), (.03 * k, .006 * k), (.034 * k, .024 * k), (.022 * k, .044 * k), (.002, .05 * k)], m, 7); s.box(.036 * k, 0, .045 * k, .026 * k, .02 * k, .024 * k, 'hair'); [s.box(i * .017 * k, j * .013 * k, 0, .006 * k, .006 * k, .035 * k, 'hair') for i in (-1, 1) for j in (-1, 1)]; s.pop()

@model(768)
def taqkasra():  # the arch of Ctesiphon: 37 m high, 26 m across, 50 m deep, in brick, without a frame to hold it while it was built
    s = Shape(); R = random.Random(41); ground(s, 3.1, 'earth', .85, n=36); H, W, D = 3.0, 4.7, 2.6; aw = 1.18; n = 22
    prof = [(-aw * (1 - .06 * math.sin(pi * i / 14)), 1.75 * i / 7) for i in range(8)] + [(-aw * math.cos(pi * i / n) * (1 - .05), 1.75 + 1.05 * math.sin(pi * i / n) ** .92) for i in range(1, n)] + [(aw * (1 - .06 * math.sin(pi * i / 14)), 1.75 * i / 7) for i in range(7, -1, -1)]
    y0, y1 = -D / 2, D / 2
    for a, b in zip(prof, prof[1:]): s.poly([(a[0], y0, a[1]), (a[0], y1, a[1]), (b[0], y1, b[1]), (b[0], y0, b[1])], 'brick2', smooth=True)
    for a, b in zip(prof[7:-7], prof[8:-7]): s.poly([(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y0, H), (a[0], y0, H)], 'ruin'); s.poly([(a[0], y0 + .02, a[1] + .12), (a[0], y1, a[1] + .16), (b[0], y1, b[1] + .16), (b[0], y0 + .02, b[1] + .12)][::-1], 'ruin', smooth=True)
    for a, b in zip(prof, prof[1:]): f = [(a[0] * 1.0, y0 - .01, a[1]), (b[0], y0 - .01, b[1]), (b[0] * 1.09, y0 - .01, 1.7 + (b[1] - 1.7) * 1.05 if b[1] > 1.7 else b[1]), (a[0] * 1.09, y0 - .01, 1.7 + (a[1] - 1.7) * 1.05 if a[1] > 1.7 else a[1])]; s.poly(f[::-1], 'brick2')
    for q in (-1, 1):  # the front wings with their rows of blind arches; the right one is lower, as the river left it
        x0, x1 = q * aw * 1.0, q * (aw + W * .36); lo, hi = min(x0, x1), max(x0, x1); h = H if q < 0 else H * .97
        s.box((lo + hi) / 2, y0 + .16, 0, hi - lo, .32, h, 'ruin'); tiers = [(0, .92, 3), (.95, .62, 5), (1.6, .5, 5), (2.13, .42, 7), (2.58, .34, 7)]
        for z, th, m in tiers:
            s.box((lo + hi) / 2, y0 - .015, z + th, hi - lo, .06, .035, 'brick2')
            for i in range(m):
                cx = lo + (i + .5) * (hi - lo) / m; r = (hi - lo) / m * .33; hh = th * .86; s.poly([(cx - r, y0 - .004, z + .02), (cx + r, y0 - .004, z + .02)] + [(cx + r * math.cos(pi * k / 8), y0 - .004, z + hh - r + r * math.sin(pi * k / 8)) for k in range(9)], 'shade')
                for e in (-1, 1): s.cyl(cx + e * (hi - lo) / m * .43, y0 - .0, z, .035, th, 'brick2', 7, cap=False)
        s.box((lo + hi) / 2 + q * .1, y0 + .75, 0, (hi - lo) * .8, .9, .55, 'ruin', .85); s.box((lo + hi) / 2, y1 - .5, 0, (hi - lo) * .5, .7, .32, 'ruin', .8)
        s.box(q * (aw + .12), 0, 0, .26, D, 1.72, 'ruin', .9)
    for i in range(16): a = R.uniform(0, T); s.box(R.uniform(-2.4, 2.4), R.choice([-1.9, 1.75]) + R.uniform(-.3, .3), .03, R.uniform(.06, .16), R.uniform(.06, .12), R.uniform(.04, .1), 'ruin', .8, turn=a)
    for x, y in ((-2.6, -1.5), (-2.3, -1.9), (2.55, -1.6), (2.75, .9), (-2.7, 1.0), (1.9, -2.1)): s.palm(x, y, .03, R.uniform(.55, .8), R, 1)
    people(s, R, 9, -.9, .9, -2.1, .2, .05); return s
@model(768)
def borsippa():  # the tower of Nabu at Borsippa. Seven stages, each the colour of a wandering star, from the inscription's list of planets and Rawlinson's reading of the bricks
    s = Shape(); R = random.Random(43); s.box(0, -.3, -.04, 5.1, 5.7, .08, 'pave', .98); W = [3.7, 3.2, 2.7, 2.2, 1.75, 1.3, .9]; H = [.62, .5, .46, .42, .36, .34, .5]; z = .04
    for i, c in enumerate(('black', 'ochre', 'red', 'gold', 'turq', 'lapis', 'silver')): ribbed(s, 0, 0, z, W[i], W[i], H[i], c, .97, 9 - i, top='pave'); s.box(0, 0, z + H[i] - .02, W[i] * .97 + .04, W[i] * .97 + .04, .03, 'cream' if i < 6 else 'gold', top='pave'); z += H[i]
    s.rows(0, 0, z + .01, .86, .86, .1, 'silver', mw=.11, mt=.05); s.box(0, -.47, z - .5, .2, .04, .32, 'dark'); zz = [.04]; [zz.append(zz[-1] + h) for h in H]
    for i in range(6): run = .55 if i == 0 else .3; s.push(0, 0, 0, 0); flight(s, 0, -W[i] / 2 - run, zz[i], .42 - i * .035, run + .02, H[i], n=8, rail='cream'); s.pop()
    for q in (-1, 1): s.box(q * 1.45, -2.95, .04, 2.0, .12, .3, 'brick2'); s.merlons((q * .46, -2.95, 0), (q * 2.44, -2.95, 0), .34, .11, .08, .05, 'brick2'); s.box(q * .34, -2.95, .04, .22, .26, .5, 'lapis'); s.rows(q * .34, -2.95, .54, .22, .26, .07, 'lapis2', mw=.08, mt=.04, cap='gold')
    for x, y in ((2.2, -2.3), (-2.2, -2.3), (1.5, -2.5), (-1.5, -2.45), (2.3, 1.9), (-2.3, 1.8)): s.palm(x, y, .03, R.uniform(.5, .7), R, .85)
    people(s, R, 7, -.8, .8, -2.75, -2.45, .05); return s
@model(768)
def nippur():  # Enlil's ziggurat inside its court, with the river quarter and its canal
    s = Shape(); R = random.Random(47); ground(s, 2.9, 'earth', .9, n=34); s.box(0, .35, .02, 3.5, 3.1, .12, 'brick2', .97, top='pave'); z = .14
    for w, d, h, c in ((2.3, 1.75, .8, 'brick'), (1.55, 1.15, .45, 'brick2'), (.85, .65, .3, 'burnt')): ribbed(s, 0, .55, z, w, d, h, c, .93, 8); s.box(0, .55, z + h - .015, w * .93 + .03, d * .93 + .03, .025, 'cream', top='pave'); z += h
    s.box(0, .55, z, .5, .4, .32, 'lapis', .97, top='roof'); s.rows(0, .55, z + .32, .49, .39, .07, 'lapis2', mw=.08, mt=.04, cap='gold'); s.box(0, .345, z, .12, .02, .2, 'dark'); [s.box(q * .09, .34, z, .035, .03, .23, 'gold') for q in (-1, 1)]
    flight(s, 0, -1.05, .14, .36, .8, .8, n=16, rail='cream'); [flight(s, q * 1.12, -.52 + .0, .14, .3, .82, .8, n=12, turn=q * pi / 2, rail='cream') for q in (-1, 1)]
    for a in ((0, -1.18, 3.5, .13), (0, 1.88, 3.5, .13)):
        for q in (-1, 1): s.box(q * (a[2] / 4 + .1), a[1], .1, a[2] / 2 - .2, a[3], .42, 'plaster2'); s.merlons((q * .22, a[1], 0), (q * a[2] / 2, a[1], 0), .52, .1, .07, .06, 'plaster2')
    for q in (-1, 1): s.box(q * 1.69, .35, .1, .13, 2.95, .42, 'plaster2'); s.merlons((q * 1.69, -1.1, 0), (q * 1.69, 1.8, 0), .52, .1, .07, .06, 'plaster2'); s.box(q * .28, -1.18, .1, .2, .24, .62, 'brick2'); s.rows(q * .28, -1.18, .72, .2, .24, .07, 'brick2', mw=.07, mt=.04)
    stream(s, 0, -2.1, 3.9, .26, seed=2); [s.house(x, y, .04, .42, .34, .27, R, t, R.choice(['plaster', 'plaster2', 'plaster3'])) for x, y, t in ((-1.5, -1.62, .05), (-.95, -1.68, -.06), (.95, -1.66, .04), (1.5, -1.6, -.05), (2.1, -.9, 1.5), (2.12, -.3, 1.6), (-2.1, -.7, 1.6), (-2.1, .1, 1.5))]
    [s.palm(x, y, .03, R.uniform(.5, .72), R, .85) for x, y in ((-2.2, -1.5), (2.3, -1.5), (.4, -1.75), (-.4, -1.8), (2.2, 1.0), (-2.25, 1.1), (1.35, -.75), (-1.35, -.8))]; quffa(s, -.7, -2.1, .06, R, .9); quffa(s, .8, -2.08, .06, R, .9); people(s, R, 8, -1.2, 1.2, -1.02, -.75, .15); return s
@model(512)
def kish():  # the red ziggurat of Zababa at Kish, wearing away, and the plano-convex palace in front
    s = Shape(); R = random.Random(53); ground(s, 1.9, 'earth', .85); z = .03
    for w, h, t in ((1.75, .5, .9), (1.35, .42, .84), (.95, .32, .76)): ribbed(s, .1, .35, z, w, w * .85, h, 'burnt', t, 7, top='red'); z += h
    s.box(.1, .35, z, .6, .5, .12, 'burnt', .55); [s.box(.1 + R.uniform(-1.05, 1.05), .35 + R.choice([-1, 1]) * R.uniform(.75, .95), .02, .14, .1, .08, 'burnt', .7, turn=R.uniform(0, 3)) for _ in range(12)]; flight(s, .1, -.72, .03, .3, .45, .48, n=9, rail='burnt')
    for i in range(5): s.box(-1.25 + (i % 3) * .42, -.75 - (i // 3) * .32 - .1, .03, .38, .28, .14 + .07 * (i % 2), 'plaster2', top='earth')
    for i in range(6): s.cyl(-1.2 + i * .15, -.52, .03, .035, .26, 'brick2', 8)
    [s.palm(x, y, .02, R.uniform(.5, .75), R, .9) for x, y in ((1.4, -.5), (1.25, -.8), (-1.45, .4), (1.5, .3))]; people(s, R, 5, -.6, .9, -1.0, -.75, .04); return s
@model(768)
def isin():  # the temple of Gula, who healed, and her dogs
    s = Shape(); R = random.Random(59); ground(s, 1.75, 'earth', .88); s.box(0, .2, .02, 2.3, 1.75, .12, 'brick2', .97, top='pave'); s.box(0, .5, .14, 1.9, 1.0, .5, 'white', .99, top='roof'); s.box(0, .5, .64, 1.0, .6, .28, 'white', .98, top='roof'); s.rows(0, .5, .64, 1.88, .98, .08, 'white', mw=.1, mt=.05); s.rows(0, .5, .92, .98, .58, .08, 'lapis2', mw=.09, mt=.05, cap='gold')
    for i in range(12): x = (i - 5.5) * .155; s.box(x, -.02, .14, .06, .05, .5, 'white') if abs(x) > .2 else None
    [s.box(q * .23, -.06, .14, .18, .16, .74, 'lapis') for q in (-1, 1)]; [s.rows(q * .23, -.06, .88, .18, .16, .07, 'lapis2', mw=.07, mt=.04, cap='gold') for q in (-1, 1)]; s.box(0, -.015, .14, .28, .05, .44, 'gold'); s.box(0, -.045, .14, .17, .02, .34, 'dark'); flight(s, 0, -.98, .02, .5, .3, .12, n=4)
    def dog(x, y, z, k, t, m): s.push(x, y, z, t, k); s.box(0, 0, .0, .2, .13, .05, 'stone'); s.box(-.02, 0, .05, .11, .07, .09, m, .8); s.box(.03, 0, .05, .05, .07, .15, m, .8); s.box(.055, 0, .19, .06, .05, .05, m); s.box(.095, 0, .19, .04, .03, .03, m); [s.box(.04, q * .018, .24, .012, .01, .025, m) for q in (-1, 1)]; [s.box(.065, q * .022, .05, .016, .016, .11, m) for q in (-1, 1)]; s.tube([(-.07, 0, .06), (-.12, 0, .1), (-.1, 0, .16)], .011, m, 5); s.pop()
    [dog(q * .42, -.5, .14, 1.7, -pi / 2, 'gold') for q in (-1, 1)]; [dog(R.uniform(-.9, .9), R.uniform(-1.2, -1.0), .02, .8, R.uniform(0, T), R.choice(['wooldark', 'ochre', 'cream'])) for _ in range(5)]
    [s.box(q * .85, -.45, .14, .3, .3, .06, 'plaster3', top='leaf') for q in (-1, 1)]; [s.palm(x, y, .03, R.uniform(.5, .7), R, .85) for x, y in ((1.35, -.4), (-1.35, -.3), (1.4, .7), (-1.4, .8), (1.2, -.9))]; people(s, R, 7, -.7, .7, -.85, -.55, .15); return s
@model(512)
def ebabbar():  # the White House of the sun god at Sippar
    s = Shape(); R = random.Random(61); ground(s, 1.75, 'earth', .88); s.box(0, .2, .02, 2.4, 1.8, .1, 'stone', .98, top='pave'); s.box(-.35, .45, .12, 1.4, 1.1, .46, 'white', .99, top='roof'); s.rows(-.35, .45, .58, 1.38, 1.08, .08, 'white', mw=.1, mt=.05)
    z = .12
    for w, h in ((.78, .5), (.58, .36), (.4, .28)): ribbed(s, .78, .5, z, w, w, h, 'white', .95, 5, top='pave'); s.box(.78, .5, z + h - .015, w * .95 + .03, w * .95 + .03, .025, 'gold', top='pave'); z += h
    s.box(.78, .5, z, .24, .24, .2, 'lapis', top='gold'); [s.box(-.35 + (i - 4) * .155, -.12, .12, .06, .05, .46, 'white') for i in range(9) if i not in (3, 4, 5)]; s.box(-.35, -.12, .12, .42, .12, .62, 'lapis'); s.rows(-.35, -.12, .74, .42, .12, .07, 'lapis2', mw=.08, mt=.04, cap='gold'); s.box(-.35, -.185, .12, .17, .02, .36, 'dark')
    # the sun disc on its stand: four points and four waves of light
    s.push(-.35, -.78, .12); s.box(0, 0, 0, .3, .2, .12, 'stone', .9); s.box(0, 0, .12, .05, .05, .16, 'wood'); s.M = s.M @ kit.Matrix.Translation((0, 0, .46)) @ kit.Matrix.Rotation(pi / 2, 4, 'X'); s.cyl(0, 0, -.02, .2, .04, 'gold', 24); s.poly([(.2 * math.cos(T * i / 24), .2 * math.sin(T * i / 24), -.02) for i in range(24)][::-1], 'gold'); s.cyl(0, 0, .021, .05, .012, 'red', 12)
    for i in range(8): a = i * pi / 4; r = .17; w = .035 if i % 2 else .05; s.poly([(w * math.cos(a - pi / 2), w * math.sin(a - pi / 2), .026), (r * math.cos(a), r * math.sin(a), .026), (w * math.cos(a + pi / 2), w * math.sin(a + pi / 2), .026)], 'red' if i % 2 else 'lapis2')
    s.pop(); [s.palm(x, y, .03, R.uniform(.5, .7), R, .85) for x, y in ((1.45, -.4), (-1.45, -.2), (1.2, -.8), (-1.4, .8), (1.45, .8))]; people(s, R, 6, -.9, .4, -1.1, -.9, .03); people(s, R, 3, .1, .9, -.6, -.3, .13); return s
@model(768)
def seleucia():  # a Greek market square laid out on the Tigris: colonnades, a theatre, a ship at the steps
    s = Shape(); R = random.Random(67); ground(s, 2.2, 'earth', .85, n=32); s.box(0, 0, .02, 3.0, 2.3, .06, 'pave', .985)
    def col(x, y, z, h, r=.032): s.box(x, y, z, r * 2.7, r * 2.7, .025, 'cream'); s.cyl(x, y, z + .025, r, h - .06, 'cream', 9, r * .85, cap=False); s.box(x, y, z + h - .035, r * 2.8, r * 2.8, .035, 'cream', 1)
    for y, d in ((.86, .36),): s.box(0, y + .1, .08, 2.5, .16, .42, 'white'); [col(-1.18 + i * .1685, y - .16, .08, .42) for i in range(15)]; s.box(0, y - .02, .5, 2.55, .44, .05, 'cream'); s.poly([(-1.3, y - .27, .55), (1.3, y - .27, .55), (1.3, y + .0, .68), (-1.3, y + .0, .68)], 'red'); s.poly([(1.3, y + .25, .55), (-1.3, y + .25, .55), (-1.3, y, .68), (1.3, y, .68)], 'red'); [s.poly([(q * 1.3, y - .27 * q, .55), (q * 1.3, y + .27 * q, .55), (q * 1.3, y, .68)], 'cream') for q in (-1, 1)]
    s.push(-1.12, -.1, .08); s.box(0, 0, 0, .56, .86, .1, 'cream', .97); s.box(0, .04, .1, .3, .56, .36, 'white'); [col(a * .21, -.35 + b * .14, .1, .38, .026) for a in (-1, 1) for b in range(6)]; [col(a * .07, c * .35, .1, .38, .026) for a in (-1, 1) for c in (-1, 1)]; s.box(0, 0, .48, .52, .8, .04, 'cream'); [s.poly(p, 'red') for p in ([(.27, -.42, .52), (.27, .42, .52), (0, .42, .68), (0, -.42, .68)], [(-.27, .42, .52), (-.27, -.42, .52), (0, -.42, .68), (0, .42, .68)])]; s.poly([(-.26, -.41, .52), (.26, -.41, .52), (0, -.41, .67)], 'gold'); s.poly([(.26, .41, .52), (-.26, .41, .52), (0, .41, .67)], 'cream'); s.pop()
    for k in range(6): r0 = .26 + k * .075; s.turn(1.05, -.05, .08, [(r0, .0), (r0, .06 * (k + 1)), (r0 + .078, .06 * (k + 1)), (r0 + .078, 0)], 'cream', 18, sm=False, a0=-.15, a1=pi + .15)
    s.cyl(1.05, -.05, .08, .25, .012, 'pave', 20); s.box(1.05, -.42, .08, .74, .14, .26, 'white', top='red'); [col(.76 + i * .145, -.33, .08, .26, .018) for i in range(5)]
    s.cyl(0, .12, .08, .16, .05, 'stone', 16); s.cyl(0, .12, .13, .1, .12, 'cream', 12); s.person(0, .12, .25, R, 1.8, 'gold'); stream(s, 0, -1.42, 2.8, .42, seed=3); [s.box(0, -1.16 - i * .035, .02, 1.1, .04, .055 - i * .012, 'stone') for i in range(4)]; boat(s, -.75, -1.42, .04, .62, R, .05, True); quffa(s, .7, -1.4, .05, R, .9)
    people(s, R, 14, -.7, .65, -.9, .55, .08); [s.palm(x, y, .03, R.uniform(.5, .7), R, .8) for x, y in ((1.7, .6), (-1.75, .5), (1.75, -.5), (-1.75, -.6))]; return s
@model(512)
def bridge():  # the brick piers were boat-shaped, pointed into the stream; the planks could be taken up at night
    s = Shape(); R = random.Random(71); L = 4.4
    for q in (-1, 1): s.box(q * (L / 2 + .02), 0, -.12, .5, .74, .5, 'brick', .95, top='pave'); [s.box(q * (L / 2 - .1), e * .33, .3, .2, .16, .42, 'lapis') for e in (-1, 1)]; [s.rows(q * (L / 2 - .1), e * .33, .72, .2, .16, .07, 'lapis2', mw=.07, mt=.04, cap='gold') for e in (-1, 1)]
    for i in range(5):
        x = (i - 2) * .74; w, a, b = .13, .3, .56; lo = [(x - w, a), (x - w, -a), (x, -b), (x + w, -a), (x + w, a)]
        for j in range(5): p, q = lo[j], lo[(j + 1) % 5]; s.poly([(p[0], p[1], -.25), (q[0], q[1], -.25), (q[0], q[1], .24), (p[0], p[1], .24)], 'burnt')
        s.poly([(p[0], p[1], .24) for p in lo], 'pave'); s.box(x, 0, .24, .24, .56, .04, 'stone')
    for i in range(44): s.box((i - 21.5) * .092, 0, .28 + .0 * i, .082, .44, .025, 'wood')
    for e in (-1, 1): s.box(0, e * .2, .25, 4.0, .05, .035, 'wood'); s.box(0, e * .215, .36, 4.0, .016, .016, 'wood'); [s.box((i - 9) * .22, e * .215, .3, .02, .02, .075, 'wood') for i in range(19)]
    for x in (-1.3, -.5, .2, .9, 1.5): s.person(x, R.uniform(-.1, .1), .305, R, 1.15)
    s.push(-.95, 0, .305); s.box(0, 0, .035, .2, .12, .07, 'mat'); [s.push(0, q * .075, .04).tilt(pi / 2, 'X') and (s.cyl(0, 0, -.008, .04, .016, 'wood', 10), s.pop()) for q in (-1, 1)]; s.pop(); return s
@model(512)
def boats():
    s = Shape(); R = random.Random(73); [quffa(s, x, y, 0, R, k, l) for x, y, k, l in ((-.42, -.25, 1.1, True), (.05, .12, 1.0, True), (.5, -.3, 1.2, True), (-.75, .3, .9, False))]; boat(s, .42, .42, -.01, .95, R, .15, True); boat(s, -.15, -.62, -.01, .7, R, -.1, False, 'reed'); return s
@model(512)
def barrage():  # thirty-six gates of iron across the river
    s = Shape(); R = random.Random(79); L = 4.4; n = 14
    for q in (-1, 1): s.box(q * (L / 2 + .12), 0, -.12, .46, .9, .54, 'stone', .97, top='pave'); s.house(q * (L / 2 + .14), .1, .42, .3, .3, .24, R, 0, 'brick', extra=False)
    s.wall(-L / 2, L / 2, -.2, .42, -.17, .34, 'burnt', [((i + .5) * L / n - L / 2, L / n * .36, .36, L / n * .3) for i in range(n)], n=6); s.box(0, 0, .42, L, .44, .04, 'stone', top='pave'); [s.box(0, e * .2, .46, L, .025, .08, 'burnt', top='stone') for e in (-1, 1)]
    for i in range(n): x = (i + .5) * L / n - L / 2; s.box(x, .06, -.15 + (i % 3) * .06, L / n * .7, .02, .38, 'steel')
    for i in range(n + 1): x = i * L / n - L / 2; s.poly([(x - .035, -.17, -.2), (x, -.36, -.2), (x, -.3, .28), (x - .035, -.17, .3)], 'stone'); s.poly([(x, -.36, -.2), (x + .035, -.17, -.2), (x + .035, -.17, .3), (x, -.3, .28)], 'stone'); s.box(x, .0, .46, .03, .03, .3, 'steel')
    s.box(0, 0, .74, L, .05, .035, 'steel'); s.box(0, -.0, .775, L, .015, .02, 'steel'); people(s, R, 6, -1.8, 1.8, -.12, .1, .46); [s.push(x, .02, .46) and (s.box(0, 0, .02, .26, .12, .07, 'cream'), s.box(-.03, 0, .09, .14, .11, .05, 'glass', .85), s.pop()) for x in (-.9, 1.05)]
    for i in range(n): x = (i + .5) * L / n - L / 2; s.poly([(x - .1, -.5, -.02), (x + .1, -.5, -.02), (x + .09, -.18, .0), (x - .09, -.18, .0)], 'cream')
    return s
@model(512)
def weir():  # the brick weir on the Nahrawan canal, above Uskaf
    s = Shape(); R = random.Random(83); ground(s, 1.8, 'earth2', .85); stream(s, 0, .58, 2.5, .62, .1, 4); stream(s, 0, -.6, 2.5, .5, .064, 5); s.wall(-1.3, 1.3, .02, .5, -.12, .4, 'brick', [((i - 3.5) * .3, .09, .2, .09) for i in range(8)], n=7); s.box(0, .08, .5, 2.6, .44, .03, 'pave')
    for i in range(9): x = (i - 4) * .3; s.poly([(x - .05, -.12, .02), (x, -.34, .02), (x, -.26, .42), (x - .05, -.12, .46)], 'brick2'); s.poly([(x, -.34, .02), (x + .05, -.12, .02), (x + .05, -.12, .46), (x, -.26, .42)], 'brick2')
    for i in range(8): x = (i - 3.5) * .3; s.poly([(x - .07, -.52, .045), (x + .07, -.52, .045), (x + .06, -.1, .16), (x - .06, -.1, .16)], 'cream')
    for q in (-1, 1): s.box(q * 1.42, .08, .02, .34, .8, .52, 'brick2', .95); s.rows(q * 1.42, .08, .54, .32, .78, .07, 'brick2', mw=.09, mt=.05)
    [field(s, x, -1.12, .32, .3, m) for x, m in ((-.9, 'crop'), (-.52, 'gold crop'), (-.14, 'crop'), (.24, 'sesame'), (.62, 'gold crop'))]; [s.palm(x, y, .02, R.uniform(.5, .75), R, .85) for x, y in ((1.3, -.75), (1.1, -1.05), (-1.4, -.8), (1.5, .9), (-1.5, .95), (-.9, 1.15), (.8, 1.15))]; people(s, R, 5, -1.1, 1.1, -.02, .2, .53); boat(s, .3, .6, .08, .6, R, .1); return s
@model(768)
def grove():  # a date garden: tall palms, oranges in their shade, vegetables under the oranges, water through the middle
    s = Shape(); R = random.Random(89); ground(s, 1.5, 'earth2', .85, h=.03); stream(s, 0, 0, 2.5, .15, seed=6); [s.box(x, q * .5, .015, .07, .9, .03, 'canal') for x, q in ((-.7, 1), (0, -1), (.7, 1))]
    for i in range(16): x = -1.15 + (i % 6) * .45 + R.uniform(-.06, .06); y = (-.72, .35, .78)[i // 6] + R.uniform(-.07, .07); s.palm(x, y, .02, R.uniform(.7, 1.1), R, 1.05)
    for i in range(12): x, y = R.uniform(-1.2, 1.2), R.choice([-1, 1]) * R.uniform(.2, .62); r = R.uniform(.07, .1); s.tube([(x, y, .02), (x, y, .12)], .012, 'wood', 5); s.turn(x, y, .1, [(.01, 0), (r, r * .5), (r * .95, r * 1.2), (r * .4, r * 1.75), (.003, r * 1.8)], 'leaf', 8); [s.turn(x + r * .9 * math.cos(j * 1.6), y + r * .9 * math.sin(j * 1.6), .1 + r * .8, [(.002, -.012), (.013, 0), (.002, .013)], 'fire' if False else 'ochre', 5) for j in range(4)]
    [field(s, x, y, .3, .22, m) for x, y, m in ((-.35, .2, 'crop'), (.35, .22, 'sesame'), (-1.0, -.25, 'sesame'), (.45, -.3, 'crop'), (1.05, -.25, 'crop'))]; s.house(1.05, .55, .02, .32, .28, .22, R, -.1, 'plaster2', extra=False); people(s, R, 5, -.9, .9, -.4, .4, .04); return s
@model(512)
def noria():  # a great water wheel, lifting the river to an aqueduct one pot at a time
    s = Shape(); R = random.Random(97); ground(s, 1.55, 'earth2', .85); stream(s, -.15, -.62, 2.4, .44, seed=7)
    for q in (-1, 1): s.box(-.35, -.44 + q * .15, .02, .3, .08, .62, 'brick', .6); s.wall(-.22, 1.3, .02, .78, -.02 if q > 0 else -.0, .16, 'brick', [(.02 + i * .3, .1, .4, .1) for i in range(5)], n=7) if q > 0 else None
    s.box(.54, .06, .78, 1.52, .16, .02, 'canal'); [s.box(.54, .06 + e * .085, .78, 1.52, .02, .05, 'brick2') for e in (-1, 1)]
    s.push(-.35, -.44, .66).tilt(pi / 2, 'X'); n = 24
    for r in (.62, .52):
        for e in (-.05, .05): s.tube([(r * math.cos(T * i / n), r * math.sin(T * i / n), e) for i in range(n + 1)], .013, 'wood', 5)
    for i in range(12): a = T * i / 12; [s.tube([(.04 * math.cos(a), .04 * math.sin(a), e), (.63 * math.cos(a), .63 * math.sin(a), e)], .01, 'wood', 4) for e in (-.05, .05)]
    for i in range(n): a = T * i / n; c = (.62 * math.cos(a), .62 * math.sin(a)); s.push(*c, 0, a); s.box(0, 0, -.06, .05, .015, .12, 'wood'); s.turn(.02, .03, .05, [(.012, 0), (.024, .02), (.012, .05)], 'pot', 6); s.pop()
    s.cyl(0, 0, -.12, .04, .24, 'wood', 10); s.pop()
    [field(s, x, y, .3, .3, m) for x, y, m in ((.35, .5, 'sesame'), (.72, .5, 'crop'), (1.08, .5, 'sesame'), (.35, .85, 'gold crop'), (.72, .85, 'sesame'))]; [s.palm(x, y, .02, R.uniform(.5, .8), R, .9) for x, y in ((-1.1, .3), (-.85, .55), (-1.15, .75), (1.3, -.3), (.95, -.25), (-.4, .8))]; s.house(-.55, .3, .03, .36, .3, .24, R, .1, extra=False); people(s, R, 4, -.2, 1.0, -.35, -.12, .04); return s
@model(512)
def granary():  # tall mud-brick grain houses, like beehives
    s = Shape(); R = random.Random(101); ground(s, 1.3, 'earth', .85)
    for x, y, r, h in ((-.6, .3, .26, .7), (-.02, .38, .28, .78), (.56, .28, .25, .66), (-.32, -.08, .2, .5), (.28, -.1, .21, .54)): s.turn(x, y, .03, [(r * 1.02, 0), (r, h * .3), (r * .9, h * .55), (r * .66, h * .8), (r * .3, h * .96), (.004, h)], R.choice(['plaster', 'plaster2']), 18); s.box(x, y - r * .97, .03, .1, .05, .16, 'wood'); [s.box(x + r * .75 * math.cos(a) , y + r * .75 * math.sin(a), .03 + h * .66, .03, .03, .03, 'wood') for a in (-2.2, -1.1, .2)]
    for x, y, r in ((-.85, -.45, .15), (.78, -.4, .17), (.05, -.6, .13)): s.turn(x, y, .035, [(r, 0), (r * .7, r * .4), (r * .25, r * .8), (.004, r * .9)], 'gold', 14)
    for i in range(7): s.turn(-.35 + i * .1, -.42 + (i % 2) * .06, .035, [(.03, 0), (.038, .04), (.02, .075), (.024, .09)], 'mat', 7)
    [field(s, x, .85, .3, .26, 'gold crop') for x in (-.7, -.35, 0, .35, .7)]; people(s, R, 6, -.6, .7, -.6, -.3, .04); [s.palm(x, y, .02, .65, R, .85) for x, y in ((1.02, .1), (-1.05, .05))]; return s
@model(512)
def flock():  # the fold: a wall of brush, black tents, sheep and goats, and wool drying on lines
    s = Shape(); R = random.Random(103); ground(s, 1.45, 'earth2', .85)
    for i in range(20): a = T * i / 20; s.box(-.35 + .62 * math.cos(a), .1 + .5 * math.sin(a), .02, .22, .07, .09, 'reed', .8, turn=a + pi / 2) if i not in (15, 16) else None
    [sheep(s, -.35 + R.uniform(-.42, .42), .1 + R.uniform(-.33, .33), .045, R, 1.35, R.random() < .25) for _ in range(22)]; [sheep(s, R.uniform(-.6, 1.1), R.uniform(-1.0, -.55), .03, R, 1.35, R.random() < .3) for _ in range(12)]
    for x, y, t in ((.65, .45, .2), (.95, -.08, -.3)):
        s.push(x, y, .04, t); P = [(-.3, -.2, .02), (0, -.24, .24), (.3, -.2, .02), (.3, .2, .02), (0, .24, .24), (-.3, .2, .02)]; s.poly([P[0], P[1], P[4], P[5]][::-1], 'pitch'); s.poly([P[1], P[2], P[3], P[4]][::-1], 'pitch'); s.poly([P[0], P[2], P[1]], 'dark'); s.poly([P[3], P[5], P[4]], 'pitch'); [s.tube([(q * .3, -.2, .02), (q * .46, -.3, 0)], .005, 'mat', 4) for q in (-1, 1)]; s.box(0, -.36, 0, .24, .18, .01, 'red'); s.pop()
    for i in range(3): s.box(.1 + i * .22, .82, .03, .015, .015, .22, 'wood'); s.box(.21 + i * .22, .82, .13, .16, .012, .1, ('cream', 'red', 'cloth3')[i]) if i < 2 else None
    people(s, R, 6, -.2, .9, -.5, .2, .04, 1.05); [s.palm(x, y, .02, .6, R, .85) for x, y in ((-1.15, -.5), (1.2, .5))]; return s
@model(512)
def paddies():  # amber rice, standing in water
    s = Shape(); R = random.Random(107); ground(s, 1.5, 'earth2', .85, h=.02)
    for i in range(5):
        for j in range(4):
            if (i, j) == (4, 3): continue
            x, y = -1.0 + i * .48, -.62 + j * .42; s.box(x, y, .02, .44, .38, .03, 'canal' if (i + j) % 3 else 'leaf'); [s.box(x, y + (k - 2) * .065, .035, .4, .022, .06, 'gold crop' if (i * 3 + j) % 4 == 0 else 'crop', .9, ty=.4) for k in range(5)] if (i + j) % 3 else None
    [s.box(-1.25 + i * .48, 0, .02, .035, 1.7, .05, 'earth', .7) for i in range(6)]; [s.box(-.05, -.83 + j * .42, .02, 2.45, .035, .05, 'earth', 1, ty=.7) for j in range(5)]
    s.house(.95, .66, .03, .36, .3, .24, R, -.1, 'plaster2', extra=False); [s.palm(x, y, .02, .65, R, .85) for x, y in ((1.2, .3), (.65, .9), (-1.25, .75))]; people(s, R, 7, -.9, .7, -.6, .6, .05); return s
@model(512)
def potters():  # painted jars from Jemdet Nasr, set out to dry beside the kiln
    s = Shape(); R = random.Random(109); ground(s, 1.25, 'earth', .85)
    def jar(x, y, k): P = [(.05, 0), (.11, .06), (.135, .13), (.12, .19), (.07, .235), (.05, .25), (.062, .275)]; [s.turn(x, y, .035, [(a * k, b * k) for a, b in P[i:i + 2]], m, 14) for i, m in enumerate(('pot', 'cream', 'cloth2', 'cream', 'soot', 'pot'))]
    [jar(x, y, k) for x, y, k in ((-.55, -.3, 1.7), (-.12, -.42, 1.35), (.25, -.3, 1.6), (.62, -.42, 1.2), (-.85, -.05, 1.2), (.0, -.05, 1.1), (.55, -.05, 1.05))]; [s.turn(R.uniform(-.7, .8), R.uniform(-.75, -.6), .035, [(.02, 0), (.05, .03), (.055, .045), (.045, .045), (.02, .015)], R.choice(['pot', 'red', 'cream']), 10) for _ in range(9)]
    s.turn(.45, .42, .03, [(.3, 0), (.29, .2), (.24, .36), (.14, .47), (.08, .5), (.07, .47)], 'burnt', 18); s.box(.45, .13, .03, .14, .06, .13, 'fire'); s.box(.45, .11, .16, .2, .07, .03, 'burnt'); s.house(-.35, .5, .03, .6, .4, .3, R, .05); s.box(-.35, .2, .3, .5, .24, .014, 'mat'); [s.box(-.35 + q * .23, .1, .03, .016, .016, .27, 'wood') for q in (-1, 1)]; people(s, R, 5, -.6, .3, .0, .2, .04, 1.1); s.palm(1.0, .1, .02, .7, R, .9); s.palm(-1.0, .4, .02, .6, R, .85); return s
@model(512)
def bazaar():  # the covered market of Kifl: one long brick vault with light falling through the roof
    s = Shape(); R = random.Random(113); ground(s, 1.6, 'earth', .8); L = 2.3
    for y in (-.02,):
        s.wall(-L / 2, L / 2, .03, .42, y - .32, .64, 'brick', [(-L / 2 + .16 + i * .283, .09, .17, .09) for i in range(8)], inner='shade', n=7, back=True, top=False); m = 10
        for i in range(m): a, b = pi * i / m, pi * (i + 1) / m; f = lambda t: (y - .32 * math.cos(t), .42 + .2 * math.sin(t)); p, q = f(a), f(b); s.poly([(-L / 2, p[0], p[1]), (L / 2, p[0], p[1]), (L / 2, q[0], q[1]), (-L / 2, q[0], q[1])], 'brick2', smooth=True)
        for e in (-1, 1): s.poly(([(e * L / 2, y - .32 * math.cos(pi * i / m), .42 + .2 * math.sin(pi * i / m)) for i in range(m + 1)])[::e], 'brick'); s.poly(([(e * (L / 2 + .004), y - .14, .03), (e * (L / 2 + .004), y + .14, .03)] + [(e * (L / 2 + .004), y + .14 * math.cos(pi * i / 8), .28 + .15 * math.sin(pi * i / 8)) for i in range(9)])[::e], 'dark'); s.poly(([(e * (L / 2 + .002), y - .19, .03), (e * (L / 2 + .002), y + .19, .03)] + [(e * (L / 2 + .002), y + .19 * math.cos(pi * i / 8), .28 + .2 * math.sin(pi * i / 8)) for i in range(9)])[::e], 'turq')
        for i in range(7): x = (i - 3) * .31; dome(s, x, y, .59, .11, .1, 'brick2', 12); s.cyl(x, y, .685, .03, .012, 'dark', 8)
    [s.box(-.95 + i * .47, -.46, .27, .3, .2, .014, ('awning1', 'awning2')[i % 2]) for i in range(5)]; [s.box(-.95 + i * .47, -.44, .03, .26, .13, .09, 'wood') for i in range(5)]; [s.turn(-1.02 + i * .235, -.45, .12, [(.05, 0), (.04, .03), (.003, .055)], R.choice(['gold', 'red', 'dates', 'leaf']), 8) for i in range(10)]
    people(s, R, 14, -1.1, 1.1, -.85, -.58, .04, 1.05); [s.house(x, .62, .03, .42, .34, .3, R, 0, m) for x, m in ((-.8, 'plaster2'), (-.25, 'plaster'), (.35, 'plaster2'), (.9, 'plaster3'))]; [s.palm(x, y, .02, .7, R, .9) for x, y in ((1.35, -.3), (-1.35, .3), (.05, .85))]; return s
@model(768)
def khan():  # a road house between the rivers: one gate, a well, and a room for every load
    s = Shape(); R = random.Random(127); ground(s, 1.55, 'earth', .9); W = 1.7; h = .36
    for a in range(4):
        s.push(turn=a * pi / 2)
        if a: s.wall(-W / 2 + (.26 if a > 1 else 0), W / 2 - (.26 if a == 3 else 0), .03, h, -W / 2, .26, 'brick', [], back=False); s.wall(-W / 2 + .26, W / 2 - .26, .03, h, -W / 2 + .259, .001, 'brick2', [((i - 2.5) * .19, .065, .13, .065) for i in range(6)], back=False, sides=False, top=False, inner='shade'); s.push(0, -W / 2 + .26, 0, pi); [s.poly([(x - .065, -.003, .03), (x + .065, -.003, .03)] + [(x + .065 * math.cos(pi * k / 6), -.003, .16 + .065 * math.sin(pi * k / 6)) for k in range(7)], 'dark') for x in [(i - 2.5) * .19 for i in range(6)]]; s.pop()
        else: [s.box(q * (W / 4 - .03), -W / 2 + .13, .03, W / 2 - .46, .26, h - .03, 'brick') for q in (-1, 1)]; s.box(-W / 2 + .13, -W / 2 + .13, .03, .26, .26, h - .031, 'brick')
        s.merlons((-W / 2, -W / 2 + .03, 0), (W / 2, -W / 2 + .03, 0), h, .08, .055, .05, 'brick2'); s.cyl(-W / 2 + .05, -W / 2 + .05, .02, .14, .46, 'brick2', 12, .125, top='roof'); s.pop()
    s.wall(-.22, .22, .03, .62, -W / 2 - .05, .36, 'brick2', [(0, .11, .24, .13)], inner='shade'); s.rows(0, -W / 2 + .13, .62, .44, .34, .06, 'brick2', mw=.08, mt=.04); s.box(0, -W / 2 - .052, .47, .32, .01, .08, 'turq')
    s.box(0, 0, .02, 1.1, 1.1, .02, 'pave'); s.turn(0, 0, .04, [(.1, 0), (.1, .07), (.07, .07), (.07, .02)], 'stone', 12, sm=False)
    def camel(x, y, t, m='ochre'): s.push(x, y, .04, t, 1.15); s.turn(0, 0, .09, [(.003, 0), (.04, .01), (.045, .035), (.03, .06), (.012, .085), (.002, .09)], m, 8); s.box(-.045, 0, .1, .05, .05, .045, m, .8); s.box(.045, 0, .1, .04, .045, .04, m, .8); s.tube([(.05, 0, .12), (.095, 0, .115), (.115, 0, .17)], .012, m, 5); s.box(.128, 0, .165, .045, .018, .02, m); [s.box(i * .04, j * .018, 0, .01, .01, .11, m) for i in (-1, 1) for j in (-1, 1)]; [s.box(0, j * .045, .1, .06, .025, .05, 'cloth2') for j in (-1, 1)]; s.pop()
    [camel(x, y, t) for x, y, t in ((-.3, .3, .4), (.3, .25, 2.4), (.32, -.2, 1.2), (-.45, -1.15, .1), (-.15, -1.2, .05), (.15, -1.16, -.05), (.45, -1.2, .1))]; people(s, R, 8, -.4, .7, -1.3, -.95, .04); [s.palm(x, y, .03, .7, R, .9) for x, y in ((1.2, -.6), (-1.25, .5), (1.2, .5))]; return s
@model(512)
def powerhouse():  # Musayyib's four chimneys beside the Euphrates
    s = Shape(); R = random.Random(131); ground(s, 1.7, 'earth', .8); stream(s, 0, -.9, 2.7, .3, seed=8); s.box(0, .1, .03, 2.0, .5, .5, 'concrete', top='roof'); s.box(0, -.2, .03, 2.0, .18, .32, 'greywall', top='steel'); [s.box((i - 9.5) * .1, -.292, .17, .06, .012, .1, 'glass') for i in range(20)]; [s.box((i - 1.5) * .5, .1, .53, .36, .4, .2, 'steel') for i in range(4)]
    for i in range(4): x = (i - 1.5) * .5; s.cyl(x, .58, .03, .085, 1.75, 'cream', 16, .055, top='soot'); [s.cyl(x, .58, z, r, .1, 'red', 16, r * .985, cap=False) for z, r in ((1.62, .06), (1.34, .066), (1.06, .072))]; s.box(x, .42, .4, .07, .24, .07, 'steel')
    for x in (1.25, 1.5): s.cyl(x, .35, .03, .13, .18, 'silver', 16); s.cyl(x, .35, .21, .132, .03, 'silver', 16, .03)
    for x in (-1.3, -1.6):  # pylons
        for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1)): s.tube([(x + a * .07, -.2 + b * .07, .03), (x + a * .015, -.2 + b * .015, .8)], .007, 'steel', 4)
        [s.box(x, -.2, z, .28 - k * .05, .012, .012, 'steel') for k, z in enumerate((.56, .68, .79))]; [s.box(x, -.2, z, .09, .09, .008, 'steel') for z in (.2, .38)]
    [s.palm(x, y, .02, .55, R, .8) for x, y in ((-.9, -.6), (-.6, -.65), (.9, -.62), (1.3, -.5), (.5, -.64))]; [s.push(x, -.5, .035) and (s.box(0, 0, .015, .14, .065, .04, m), s.box(-.01, 0, .055, .08, .06, .03, 'glass', .85), s.pop()) for x, m in ((-.2, 'cream'), (.15, 'cloth2'), (.7, 'cloth3'))]; return s
@model(512)
def mound():  # a dig: a trench cut in steps through five thousand years, with a tent and sieves
    s = Shape(); R = random.Random(137); ground(s, 1.7, 'earth', .85); n = 26; rr = [R.uniform(.9, 1.08) for _ in range(n)]
    for k, (r, z) in enumerate(((1.45, .03), (1.2, .2), (.95, .34), (.6, .42))):
        r2, z2 = ((1.2, .2), (.95, .34), (.6, .42), (0, .45))[k]; P = [(r * rr[i] * math.cos(T * i / n), .1 + r * .72 * rr[i] * math.sin(T * i / n), z) for i in range(n)] + [(r2 * rr[i] * math.cos(T * i / n), .1 + r2 * .72 * rr[i] * math.sin(T * i / n), z2) for i in range(n)]; s.mesh(P, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], 'earth')
    s.push(.15, -.35, .1); [s.box(0, -.1 + k * .13, .0, .8, .14, .12 + k * .085, ('ruin', 'plaster3', 'earth2', 'plaster')[k % 4], top='plaster2') for k in range(5)]; [s.box(q * .43, .2, .0, .07, .95, .44, 'earth', top='earth2') for q in (-1, 1)]; [s.box(-.3 + i * .2, -.1 + (i % 3) * .13, .12 + (i % 3) * .085, .16, .035, .06, 'brick2') for i in range(4)]; s.tube([(-.28, -.2, .02), (-.28, .35, .5)], .008, 'wood', 4); s.tube([(-.2, -.2, .02), (-.2, .35, .5)], .008, 'wood', 4); s.pop()
    s.push(-1.0, -.55, .06, .2); P = [(-.26, -.17), (.26, -.17), (.26, .17), (-.26, .17)]; s.box(0, 0, 0, .52, .34, .16, 'cream', 1, top='cream'); s.poly([(-.29, -.2, .16), (.29, -.2, .16), (.29, 0, .3), (-.29, 0, .3)], 'cream'); s.poly([(.29, .2, .16), (-.29, .2, .16), (-.29, 0, .3), (.29, 0, .3)], 'cream'); [s.poly([(q * .27, -.18 * q, .16), (q * .27, .18 * q, .16), (q * .27, 0, .29)], 'cream') for q in (-1, 1)]; s.box(0, -.172, 0, .12, .01, .15, 'dark'); s.pop()
    for x, y, r in ((1.05, -.55, .17), (1.3, -.3, .13)): s.turn(x, y, .05, [(r, 0), (r * .5, r * .5), (.004, r * .8)], 'plaster3', 12)
    [s.jars(-.55, -.72, .05, 4, R), s.jars(.75, -.75, .05, 3, R)]; people(s, R, 9, -.6, 1.0, -.85, -.45, .1); [s.box(-.4 + i * .1, -.92, .04, .075, .055, .05, 'wood') for i in range(4)]; return s
@model(768)
def harbour():  # Mashkan-shapir: a river port with canals inside its walls
    s = Shape(); R = random.Random(139); ground(s, 1.75, 'earth', .85); stream(s, 0, -.74, 2.8, .6, .066, 9); s.box(.1, .0, .02, .26, .9, .045, 'canal'); [s.box(.1 + q * .16, 0, .02, .07, .9, .09, 'brick', top='pave') for q in (-1, 1)]; [s.box(q * .88 + .1, -.4, .02, 1.42, .1, .09, 'brick', top='pave') for q in (-1, 1)]
    s.wall(-.28, .48, .1, .3, .12, .2, 'brick', [(.1, .12, .02, .12)], n=8); [s.house(x, y, .04, w, .36, h, R, t, m) for x, y, w, h, t, m in ((-.5, -.12, .5, .34, 0, 'plaster2'), (-1.05, -.1, .42, .28, .05, 'plaster'), (.68, -.12, .5, .36, 0, 'plaster3'), (1.2, -.1, .38, .27, -.05, 'plaster2'), (-.62, .42, .46, .3, .08, 'plaster3'), (.72, .42, .5, .32, -.06, 'plaster'), (-.1, .72, .44, .28, .02, 'plaster2'))]
    [s.turn(x, -.42 + R.uniform(-.02, .02), .11, [(.025, 0), (.04, .05), (.03, .09), (.018, .11)], 'pot', 7) for x in (-.9, -.8, -.7, .5, .6)]; [s.box(x, -.42, .11, .09, .06, .03, 'red', .8) for x in (-.4, -.28, .9, 1.02)]; boat(s, -.75, -.72, .05, .85, R, .06, True); boat(s, .85, -.78, .05, .7, R, -.12, True); quffa(s, .1, -.66, .06, R, .95); quffa(s, .1, -.12, .06, R, .8); people(s, R, 9, -1.1, 1.3, -.44, -.38, .11); [s.palm(x, y, .03, .65, R, .85) for x, y in ((-1.4, .2), (1.45, .25), (.35, .55), (-1.15, .5), (1.2, .6))]; return s
@model(512)
def monastery():  # Dayr Qunna, a school among orchards, where Al-Farabi's teachers learned their logic
    s = Shape(); R = random.Random(149); ground(s, 1.65, 'earth2', .88); W, D = 1.9, 1.4
    for a, b, w, d in ((0, -D / 2, W, .1), (0, D / 2, W, .1), (-W / 2, 0, .1, D), (W / 2, 0, .1, D)):
        if b < 0: [s.box(q * (W / 4 + .08), b, .03, W / 2 - .16, d, .3, 'plaster2') for q in (-1, 1)]
        else: s.box(a, b, .03, w - (.2 if w > d else 0), d - (.0 if w > d else .1), .3, 'plaster2')
    [s.cyl(x * W / 2, y * D / 2, .02, .12, .42, 'plaster2', 12, .11, top='roof') for x in (-1, 1) for y in (-1, 1)]; s.wall(-.17, .17, .03, .46, -D / 2 - .06, .2, 'brick2', [(0, .085, .2, .1)], inner='shade'); s.rows(0, -D / 2 + .04, .46, .34, .2, .05, 'brick2', mw=.07, mt=.04)
    s.box(-.25, .3, .03, .95, .5, .42, 'brick2', .99, top='roof'); m = 8
    for i in range(m): a, b = pi * i / m, pi * (i + 1) / m; f = lambda t: (.3 - .25 * math.cos(t), .45 + .2 * math.sin(t)); p, q = f(a), f(b); s.poly([(-.72, p[0], p[1]), (.22, p[0], p[1]), (.22, q[0], q[1]), (-.72, q[0], q[1])], 'plaster2', smooth=True)
    [s.poly([(x, .3 - .25 * math.cos(pi * i / m), .45 + .2 * math.sin(pi * i / m)) for i in range(m + 1)][::e], 'plaster2') for x, e in ((.22, 1), (-.72, -1))]; [s.poly([(-.6 + i * .2 - .04, .045, .12), (-.6 + i * .2 + .04, .045, .12)] + [(-.6 + i * .2 + .04 * math.cos(pi * k / 6), .045, .28 + .05 * math.sin(pi * k / 6)) for k in range(7)], 'dark') for i in range(4)]; s.box(.32, .3, .03, .2, .2, .75, 'brick2', .95, top='roof'); s.cyl(.32, .3, .78, .13, .16, 'red', 8, .001, sm=False)
    [s.box(.72, -.35 + i * .27, .03, .3, .25, .24, 'plaster', top='roof') for i in range(3)]; [s.box(.566, -.35 + i * .27, .03, .012, .08, .15, 'wood') for i in range(3)]
    for i in range(12): x, y = -.8 + (i % 4) * .22, -.5 + (i // 4) * .19; r = .065; s.turn(x, y, .06, [(.01, 0), (r, r * .5), (r * .9, r * 1.2), (.004, r * 1.8)], 'leaf', 7)
    for i in range(16): a = T * i / 16; x, y = 1.42 * math.cos(a), 1.15 * math.sin(a); s.turn(x, y, .06, [(.01, 0), (.09, .05), (.08, .11), (.004, .16)], 'leaf', 7) if i not in (11, 12, 13) else None
    people(s, R, 6, -.1, .5, -.5, -.1, .04, 1.05); [s.palm(x, y, .02, .65, R, .85) for x, y in ((1.25, -.65), (-1.25, -.7), (-1.2, .7))]; return s
@model(768)
def gardens():  # the Hanging Gardens, if they were ever here: terraces on brick vaults, watered from the river
    s = Shape(); R = random.Random(151); s.box(0, 0, -.03, 3.3, 2.7, .07, 'pave', .98); z = .04; q = [(2.9, 2.2, .5), (2.3, 1.7, .46), (1.65, 1.2, .42), (1.0, .72, .38)]
    for k, (w, d, h) in enumerate(q):
        y = .18 + k * .09; m = max(3, round(w / .32)); s.wall(-w / 2, w / 2, z, z + h, y - d / 2, .2, 'brick2', [((i + .5) * w / m - w / 2, w / m * .33, h * .42, w / m * .3) for i in range(m)], inner='shade', back=False, n=7); s.box(0, y + .1, z, w, d - .2, h, 'brick2', top='earth2'); s.poly([(-w / 2, y - d / 2 + .15, z), (w / 2, y - d / 2 + .15, z), (w / 2, y - d / 2 + .15, z + h), (-w / 2, y - d / 2 + .15, z + h)], 'dark'); z += h
        s.box(0, y - d / 2 + .025, z, w, .05, .06, 'lapis', top='gold'); [s.box(e * (w / 2 - .025), y, z, .05, d - .1, .06, 'lapis', top='gold') for e in (-1, 1)]; dn = (q[k + 1][1] if k < 3 else 0); y2 = y - d / 2 + .13
        for i in range(int(w * 8)):
            e = R.random(); x = R.uniform(-w / 2 + .1, w / 2 - .1); yy = R.uniform(y2, y2 + (.1 if k < 3 else .4)); r = R.uniform(.05, .095); s.turn(x, yy, z, [(.01, 0), (r, r * .5), (r * .9, r * 1.2), (.004, r * 1.9)], R.choice(['leaf', 'leaf', 'frond', 'frond2', 'flower']), 7)
        for i in range(int(w * 3)): x = (i + .5) / int(w * 3) * w - w / 2; L = R.uniform(.12, .3); s.poly([(x - .05, y - d / 2 - .012, z + .02), (x - .025, y - d / 2 - .014, z - L), (x + .03, y - d / 2 - .014, z - L * .8), (x + .06, y - d / 2 - .012, z + .02)], 'leaf')
        for e in (-1, 1): s.palm(e * (w / 2 - .16), y2 + .06, z, R.uniform(.42, .6), R, .72); s.palm(e * (w / 2 - .15), y + d * .2, z, R.uniform(.45, .6), R, .72) if k < 3 else None
    s.poly([(-.05, .18 + .27 - .37, z - .3), (.05, .18 + .27 - .37, z - .3), (.05, .18 + .27 - .37, z + .02), (-.05, .18 + .27 - .37, z + .02)], 'canal'); [s.box(0, .18 + k * .09 - q[k][1] / 2 - .008, sum(a[2] for a in q[:k]) + .05, .07, .02, q[k][2], 'canal') for k in range(4)]; s.box(0, -1.12, .03, 1.5, .2, .03, 'canal'); [s.box(0, -1.12 + e * .115, .03, 1.56, .03, .05, 'lapis', top='gold') for e in (-1, 1)]; people(s, R, 7, -1.2, 1.2, -1.28, -1.24, .04); return s

def main():
    walls, out, *names = sys.argv[1:]; os.makedirs(out, exist_ok=True)
    for f in ('tower', 'front', 'street', 'inner'): kit.PIC[f] = Image.open(f'{walls}/{f}.png').convert('RGB')
    for n in names or MODELS:
        f, size, k = MODELS[n]; s = f(); kit.bake(s, f'{out}/bab-{n}.glb', size, **k)
if __name__ == '__main__': main()
