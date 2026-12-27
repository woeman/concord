#!/usr/bin/env python3
"""The houses and small works of the headwaters map: black basalt banded with pale limestone, as the walls and houses of
Diyarbakir are built, grey field stone in the high villages, flat earth roofs on poplar poles, and last winter's snow on them.
Built with the kits made for Babylon and Iraq. What each one is drawn from: ../../NOTES.md.

    pip install bpy numpy pillow
    python3 tigris.py ../../models [names]        writes tig-<name>.glb; with no names, all of them
    python3 tigris.py --look picture.png name [turn] [height]      a close picture, to judge one by
"""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iraq/build'))
import iraq, kit
from iraq import niche, niches, oak, people, sheep, ground
from kit import Shape, T, pi

kit.PAINT.update({
    'basalt': ('brick', '#6a6c74', '#54565f', '#8c8a84'), 'basalt2': ('brick', '#7b7c82', '#62646c', '#98958d'), 'band': ('brick', '#d9d2c1', '#c0b8a5', '#8f897c'), 'grey stone': ('brick', '#a09c93', '#847f77', '#66625c'), 'grey stone2': ('brick', '#b3ada1', '#969085', '#746f67'),
    'tuff': ('brick', '#a98270', '#8d6a5a', '#6f5447'), 'earth roof': ('wash', '#8f8168', '#71654f', 3), 'snow': ('wash', '#f3f6fa', '#d5dfec', 1.6), 'slate': ('tiles', '#6d7781', '#56606b', '#454e58'), 'lead': ('wash', '#8d98a1', '#707b86', 4),
    'crag': ('wash', '#8d8b8a', '#605e60', 2.4), 'carved': ('wash', '#a8887a', '#7f6358', 5), 'carved2': ('wash', '#aba69b', '#827e76', 5), 'cold grass': ('wash', '#7f8763', '#646e50', 2.4), 'mud': ('wash', '#857661', '#685b4a', 2.2), 'poplar pole': ('wash', '#7c6249', '#594531', 8), 'pine': ('wash', '#486045', '#334834', 6), 'hay': ('wash', '#c4a761', '#a0854a', 9), 'felt': ('wash', '#4a4642', '#33302e', 5), 'ice water': ('wash', '#6f9aa6', '#4f7d8c', 1.6), 'ore': ('wash', '#5b5560', '#403c48', 3), 'glow': ('flat', '#d99a4a'), 'kilim': ('stripes', '#8a3b34', '#d8c49a', 9), 'kilim2': ('stripes', '#36506b', '#cbb88f', 9),
})
MODELS = {}
def model(size=512, **k):
    def add(f): MODELS[f.__name__] = (f, size, k); return f
    return add

def snow(s, x, y, z, w, d, R, h=.03, turn=0, cover=1.0):  # snow lying on a roof: a soft low pillow that has melted back from the edges
    s.push(x, y, z, turn); n, m, a = 9, 7, R.uniform(0, 9); P = []
    for j in range(m + 1):
        for i in range(n + 1):
            u, v = i / n * 2 - 1, j / m * 2 - 1; q = 1 - max(abs(u), abs(v)) ** 5; e = .93 + .07 * math.sin(i * 1.9 + a) * math.cos(j * 2.3 + a); P.append((u * w / 2 * e * cover, v * d / 2 * e * cover, h * max(0, q) ** .5 * (.75 + .25 * math.sin(i * 1.3 + j * 1.7 + a)) - .004))
    s.mesh(P, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], 'snow'); s.pop()
def window(s, x, y, z, w=.06, h=.1, turn=0, lit=False, rim='band'):  # a small deep window in a pale frame
    s.push(x, y, z, turn); s.box(0, -.004, -.014, w + .034, .016, h + .034, rim, skip='kb'); s.box(0, -.014, 0, w, .006, h, 'glow' if lit else 'pane', skip='kb'); s.pop()
def stone(s, x, y, z, w, d, h, R, turn=0, m='basalt', roof=True, lit=.35, door=True, white=.8):  # a flat-roofed house: walls of dark stone with pale courses, poles under an earth roof, and snow
    s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, m, .99, top='earth roof', skip='b')
    if m in ('basalt', 'basalt2'): [s.box(0, 0, h * q, w * 1.004, d * 1.006, .022, 'band', skip='bt') for q in ((.36, .74) if h > .3 else (.55,))]
    n = max(3, round(w / .085)); [s.box((i + .5) / n * w - w / 2, 0, h - .012, .02, d + .1, .02, 'poplar pole') for i in range(n)]; s.box(0, 0, h + .006, w + .06, d + .06, .032, 'earth roof')
    if roof: snow(s, R.uniform(-.02, .02), .01, h + .036, w * white, d * white, R)
    if door: niche(s, -w * .2, -d / 2 - .004, 0, .1, .19, 'teak', 'band')
    k = 2 if w > .36 else 1; [window(s, w * (.08 + .25 * i), -d / 2, h * .42, lit=R.random() < lit) for i in range(k)]; [window(s, q * w / 2, d * .08, h * .42, turn=q * pi / 2, lit=R.random() < lit * .5) for q in (-1, 1)]
    if h > .42: [window(s, w * (-.26 + .26 * i), -d / 2, h * .72, .055, .085, lit=R.random() < lit) for i in range(3)]
    s.pop()
def chimney(s, x, y, z, h=.14, m='grey stone'): s.box(x, y, z, .07, .07, h, m, .92); s.box(x, y, z + h, .09, .09, .018, 'band'); s.box(x, y, z + h + .018, .06, .06, .01, 'felt')
def cottage(s, x, y, z, w, d, h, R, turn=0, m='grey stone'):  # a mountain house under a steep slate roof. The snow holds on the side away from the sun
    s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, m, .99, skip='bt'); r = h * .85; e = .036
    for q in (-1, 1): s.poly([(q * w / 2, -d / 2, h), (q * w / 2, d / 2, h), (q * w / 2, 0, h + r)][::q], m)
    a, b = w / 2 + e, d / 2 + e; low = h - e * r / (d / 2)
    for q in (-1, 1):
        F = [(-a, q * b, low), (a, q * b, low), (a, 0, h + r + .012), (-a, 0, h + r + .012)]; s.poly(F[::-q], 'slate'); s.poly([(u, v, w_ - .026) for u, v, w_ in F][::q], 'poplar pole'); s.poly([(-a, q * b, low - .026), (a, q * b, low - .026), (a, q * b, low), (-a, q * b, low)][::-q], 'poplar pole')
        for c in (-1, 1): s.poly([(c * a, q * b, low - .026), (c * a, 0, h + r - .014), (c * a, 0, h + r + .012), (c * a, q * b, low)][::c * q], 'poplar pole')
        if True: k = .9 if q > 0 else .45; G = [(-a * .95, q * b * k, low + (1 - k) * (h + r - low) + .02), (a * .95, q * b * k, low + (1 - k) * (h + r - low) + .02), (a * .93, 0, h + r + .035), (-a * .93, 0, h + r + .035)]; s.poly(G[::-q], 'snow'); s.poly([(u, v, w_ - .02) for u, v, w_ in G[:2]][::-1][::q] + [p for p in G[:2]][::q], 'snow')
    niche(s, -w * .18, -d / 2 - .003, 0, .09, min(.18, h * .72), 'teak', 'band'); [window(s, w * (.1 + .25 * i), -d / 2, h * .22, .055, .08, lit=R.random() < .45) for i in range(2)]; window(s, w / 2, 0, h * .85, .05, .08, pi / 2); window(s, -w / 2, 0, h * .85, .05, .08, -pi / 2, True); chimney(s, w * .24, d * .12, h + r * .5, r * .75); s.pop()
def logs(s, x, y, z, n=4, turn=0, L=.2):
    s.push(x, y, z, turn)
    for r in range(3): [s.tube([((i - (n - r - 1) / 2) * .046, -L / 2, .022 + r * .04), ((i - (n - r - 1) / 2) * .046, L / 2, .022 + r * .04)], .023, 'poplar pole', 6, ends=True) for i in range(n - r)]
    s.pop()
def poplar(s, x, y, z, h, R):  # bare below, a tight upright crown above
    s.tube([(x, y, z), (x, y, z + h * .5)], .022 * h / .7, 'trunk', 5)
    for i in range(5): k = h * (.13 - .018 * i); s.turn(x + R.uniform(-.012, .012), y + R.uniform(-.012, .012), z + h * (.2 + .15 * i), [(.004, 0), (k * .8, h * .06), (k, h * .13), (k * .5, h * .22), (.004, h * .27)], 'leaf', 7)
def spruce(s, x, y, z, h, R, white=True):
    s.tube([(x, y, z), (x, y, z + h * .3)], .03 * h, 'trunk', 5)
    for i in range(4): r = h * (.25 - .05 * i); b = z + h * (.16 + .19 * i); s.turn(x, y, b, [(r, 0), (r * .55, h * .12), (.004, h * .3)], 'pine', 8); (white and i > 0) and s.turn(x, y, b + h * .085, [(r * .62, .004), (r * .35, h * .1), (.004, h * .22)], 'snow', 8)
def wall(s, pts, h=.07, m='grey stone'):  # a dry stone wall through the points
    for (a, b), (c, d) in zip(pts, pts[1:]): s.box((a + c) / 2, (b + d) / 2, .03, math.hypot(c - a, d - b) + .03, .045, h, m, .98, turn=math.atan2(d - b, c - a), ty=.75, skip='b')
    for a, b in pts: s.box(a, b, .03, .062, .062, h * 1.18, m, .85, skip='b')

# ---------------------------------------------------------------- houses
@model(512)
def house():  # two blocks at two heights, with steps to the lower roof, as in the villages round Diyarbakir
    s = Shape(); R = random.Random(11); ground(s, .62, 'mud', .85); stone(s, -.12, .08, .035, .52, .44, .42, R); stone(s, .3, .02, .035, .34, .4, .24, R, m='basalt2', door=False); chimney(s, -.02, .16, .46)
    [s.box(.42 - i * .055, -.25, .035, .056, .1, .045 * (i + 1), 'grey stone2', skip='b') for i in range(5)]; logs(s, -.46, -.18, .03, 4, .3); wall(s, [(-.5, -.42), (-.1, -.46), (.1, -.42)]); return s
@model(512)
def house2():  # a taller house of red-brown tuff, with a timber gallery over the door, as at Bitlis and Ahlat
    s = Shape(); R = random.Random(12); ground(s, .58, 'mud', .85); stone(s, 0, .08, .035, .5, .44, .56, R, m='tuff'); s.box(0, .08, .3, .515, .455, .022, 'band', skip='bt'); chimney(s, .12, .16, .6)
    s.box(0, -.2, .3, .36, .14, .018, 'teak'); s.box(0, -.2, .5, .4, .17, .018, 'teak2'); snow(s, 0, -.21, .518, .34, .13, R, .022); [s.box(-.165 + i * .055, -.26, .318, .012, .012, .182 if i % 3 == 0 else .085, 'teak2') for i in range(7)]; s.box(0, -.26, .4, .35, .014, .014, 'teak2'); stone(s, -.36, .12, .035, .24, .34, .2, R, m='grey stone', door=False); logs(s, .36, -.02, .03, 4); return s
@model(512)
def house3():  # a mountain cottage of grey stone and slate
    s = Shape(); R = random.Random(13); ground(s, .58, 'cold grass', .85); cottage(s, -.04, .08, .035, .6, .4, .24, R); s.box(.38, .1, .035, .2, .3, .16, 'grey stone2', top='earth roof'); snow(s, .38, .1, .195, .2, .29, R); wall(s, [(-.5, -.1), (-.46, -.38), (.0, -.44)]); wall(s, [(.2, -.42), (.46, -.32)]); spruce(s, -.45, .3, .02, .5, R); logs(s, .3, -.24, .03, 4, .2); return s
@model(768)
def village():  # a high village stepped up its slope, a small mosque, a spring, poplars
    s = Shape(); R = random.Random(14); ground(s, 1.15, 'cold grass', .85, h=.05)
    for x, y, w, d, h, t, m in ((-.66, .4, .42, .36, .32, .15, 'grey stone'), (-.16, .56, .46, .36, .38, 0, 'basalt'), (.38, .5, .42, .36, .34, -.1, 'grey stone2'), (.8, .1, .38, .36, .3, -.4, 'tuff'), (-.86, -.1, .38, .34, .28, .4, 'basalt2')): stone(s, x, y, .045, w, d, h, R, t, m)
    cottage(s, -.42, -.42, .045, .46, .34, .2, R, .1); cottage(s, .62, -.46, .045, .44, .34, .2, R, -.25, 'grey stone2')
    s.push(.1, -.3, .045); s.box(0, 0, 0, .28, .28, .2, 'band', top='lead'); s.cyl(0, 0, .2, .12, .05, 'basalt', 12); s.turn(0, 0, .25, [(.12, 0), (.112, .05), (.075, .1), (.004, .13)], 'lead', 14); niche(s, 0, -.142, 0, .09, .15, 'teak', 'basalt'); s.cyl(.19, .02, 0, .035, .5, 'band', 10, .03); s.cyl(.19, .02, .36, .05, .02, 'basalt', 10); s.turn(.19, .02, .5, [(.036, 0), (.004, .13)], 'lead', 10); s.pop()
    [poplar(s, x, y, .03, h, R) for x, y, h in ((-1.02, .3, .6), (.98, .5, .7), (1.06, -.2, .55), (.1, .9, .65), (-.45, .88, .6), (-.8, -.6, .5))]; [sheep(s, .1 + R.uniform(-.25, .25), -.8 + R.uniform(-.06, .06), .04, R, 1.05, k == 0) for k in range(6)]; people(s, R, 4, -.25, .35, .05, .2, .045, .95); return s
@model(1024)
def town():  # a quarter of Diyarbakir: courtyard houses of banded basalt, a market street, and a mosque with its square minaret
    s = Shape(); R = random.Random(15); ground(s, 1.5, 'mud', .92, n=36)
    for x, y, w, d, h, t, m in ((-1.05, .55, .5, .42, .42, .1, 'basalt'), (-.5, .85, .52, .42, .46, 0, 'basalt2'), (.1, 1.0, .5, .4, .4, 0, 'basalt'), (.7, .85, .5, .42, .48, -.1, 'tuff'), (1.12, .4, .44, .46, .38, -.2, 'basalt'), (-1.15, -.05, .42, .46, .36, .15, 'basalt2'), (-.95, -.62, .5, .42, .44, .1, 'basalt'), (1.1, -.25, .44, .42, .46, -.1, 'basalt2'), (.85, -.8, .5, .4, .38, -.15, 'basalt'), (-.4, -.95, .5, .38, .34, .05, 'grey stone2'), (.22, -1.02, .48, .38, .4, 0, 'basalt')): stone(s, x, y, .045, w, d, h, R, t, m); R.random() < .6 and chimney(s, x + .1, y + .1, .05 + h)
    s.push(.12, .2, .045); s.box(0, 0, 0, 1.0, .62, .34, 'basalt', top='lead'); [s.box(0, 0, z, 1.006, .626, .03, 'band', skip='bt') for z in (.1, .2, .31)]; niches(s, -.46, .46, -.312, 0, 5, .27, 'shade', 'band', .6)  # the great mosque: a front of arches, a leaded dome
    s.cyl(0, .02, .34, .24, .1, 'band', 16); s.turn(0, .02, .44, [(.24, 0), (.225, .09), (.165, .17), (.08, .22), (.004, .235)], 'lead', 20); snow(s, -.34, .02, .345, .26, .5, R, .025); snow(s, .35, .04, .345, .24, .46, R, .025); s.turn(0, .02, .67, [(.01, 0), (.02, .02), (.004, .09)], 'gold', 6)
    s.push(-.66, .1, 0); [s.box(0, 0, i * .17, .17 - .004 * i, .17 - .004 * i, .17, 'band' if i % 2 else 'basalt', skip='b') for i in range(6)]; s.box(0, 0, 1.02, .2, .2, .03, 'band'); s.box(0, 0, 1.05, .12, .12, .13, 'basalt2'); s.turn(0, 0, 1.18, [(.1, 0), (.004, .2)], 'lead', 8); s.pop(); s.pop()
    s.box(.1, -.42, .045, 1.1, .5, .01, 'pave'); [s.push(x, -.55, .05) and (s.box(0, .06, 0, .15, .1, .08, 'teak'), s.poly([(-.12, -.06, .15), (.12, -.06, .15), (.12, .12, .2), (-.12, .12, .2)], m), s.pop()) for x, m in ((-.3, 'kilim'), (.05, 'kilim2'), (.4, 'kilim'))]; people(s, R, 9, -.4, .6, -.4, -.25, .055, .95); [poplar(s, x, y, .03, .55, R) for x, y in ((-1.4, .3), (1.38, .7), (-.7, -.35), (.45, -.62))]; return s
@model(768)
def farm():  # a stone barn and house round a yard, hay in stacks on poles, the flock in its fold
    s = Shape(); R = random.Random(16); ground(s, 1.15, 'cold grass', .85, h=.04); cottage(s, -.45, .42, .04, .74, .44, .26, R, .06, 'grey stone'); stone(s, .28, .5, .04, .42, .38, .3, R, -.08, 'basalt2'); wall(s, [(.55, .3), (1.0, .2), (1.02, -.4), (.5, -.62), (.1, -.5), (.12, -.1), (.55, .0)], .08)
    for x, y, k in ((-.75, -.12, 1), (-.45, -.3, .85), (-.85, -.48, .9)): stack(s, x, y, k)
    [sheep(s, .55 + R.uniform(-.3, .33), -.24 + R.uniform(-.2, .2), .035, R, 1.2, k % 5 == 0) for k in range(11)]; people(s, R, 2, -.2, .1, -.2, 0, .04, 1.05); [poplar(s, x, y, .02, h, R) for x, y, h in ((-1.02, .3, .62), (.75, .72, .7), (.95, .5, .6), (.0, .85, .55))]; logs(s, -.05, .2, .035, 5, 1.2, .26); return s
def stack(s, x, y, k, white=True):  # hay heaped round a pole, as it is kept through the winter
    s.turn(x, y, .02, [(.13 * k, 0), (.16 * k, .1 * k), (.13 * k, .2 * k), (.05 * k, .3 * k), (.004, .33 * k)], 'hay', 12); s.tube([(x, y, .3 * k), (x, y, .42 * k)], .01, 'poplar pole', 5); white and s.turn(x, y, .02 + .235 * k, [(.115 * k, -.012 * k), (.055 * k, .072 * k), (.004, .11 * k)], 'snow', 12)
@model(256)
def hay():  # three haystacks inside a low wall
    s = Shape(); R = random.Random(17); ground(s, .58, 'cold grass', .85); [stack(s, x, y, k) for x, y, k in ((-.2, .12, 1.25), (.2, .16, 1.05), (.02, -.18, 1.1))]; wall(s, [(-.46, .1), (-.4, -.32), (.0, -.46), (.36, -.34)], .07); return s
def brook(s, R, x0, x1, y):  # a stream across the ground, with stones along both sides
    n = 12; at = lambda i: (x0 + (x1 - x0) * i / n, y + .05 * math.sin(i * .9)); w = .075
    for i in range(n): (a, b), (c, d) = at(i), at(i + 1); s.poly([(a, b - w, .066), (c, d - w, .066), (c, d + w, .066), (a, b + w, .066)], 'ice water'); [s.cyl(a + R.uniform(-.03, .03), b + q * (w + .012), .03, R.uniform(.028, .045), R.uniform(.04, .058), 'crag', 6, .02, sm=False) for q in (-1, 1)]
@model(512)
def mill():  # a water mill on the snowmelt: stone house, timber race, turning wheel
    s = Shape(); R = random.Random(18); ground(s, .75, 'cold grass', .85); cottage(s, -.1, .14, .035, .56, .42, .32, R, 0, 'basalt2'); brook(s, R, -.58, .62, -.33); s.push(.34, -.12, .24).tilt(pi / 2); n = 14
    for q in (-.05, .05): s.turn(0, 0, q, [(.2, 0), (.23, 0), (.23, .012), (.2, .012), (.2, 0)], 'teak', 20, sm=False); [s.box(.1 * math.cos(a), .1 * math.sin(a), q, .22, .02, .012, 'teak2', turn=a) for a in [k * pi / 4 for k in range(8)]]
    [s.box(.215 * math.cos(a), .215 * math.sin(a), -.05, .07, .012, .11, 'teak2', turn=a) for a in [T * k / n for k in range(n)]]; s.cyl(0, 0, -.1, .025, .22, 'poplar pole', 8); s.pop()
    s.box(.62, -.12, .44, .5, .09, .018, 'teak'); [s.box(.62, -.12 + q * .045, .455, .5, .012, .04, 'teak2') for q in (-1, 1)]; s.box(.62, -.12, .458, .5, .07, .01, 'ice water'); [s.box(.55 + k * .27, -.12, .03, .025, .07, .42, 'poplar pole') for k in range(2)]; [spruce(s, x, y, .02, h, R) for x, y, h in ((-.55, .3, .55), (.5, .42, .6))]; return s
@model(512)
def mine():  # a mine in the hillside: a timbered mouth, ore carts, a stone hoist house, heaps of dark spoil
    s = Shape(); R = random.Random(19); ground(s, 1.0, 'mud', .85)
    for i in range(11): a = pi * (i + .5) / 11; q = R.uniform(.24, .36); s.cyl(-.25 + .62 * math.cos(a), .5 + .22 * math.sin(a), .0, q, R.uniform(.4, .8) * (1.1 - .4 * abs(math.cos(a))), 'crag', 7, q * .5, top='snow' if i % 2 else 'crag', a0=R.uniform(0, 1), sm=False)
    s.box(-.25, .2, .03, .5, .3, .46, 'crag', .9, top='snow'); niche(s, -.25, .045, .03, .24, .3, 'shade'); [s.box(-.25 + q * .14, .03, .03, .035, .04, .3, 'teak') for q in (-1, 1)]; s.box(-.25, .03, .33, .38, .05, .04, 'teak'); [s.box(-.25 + q * .045, -.26, .035, .012, .6, .012, 'iron') for q in (-1, 1)]; [s.box(-.25, -.02 - k * .09, .03, .15, .025, .01, 'poplar pole') for k in range(6)]
    for y in (-.18, -.46): s.box(-.25, y, .07, .12, .17, .1, 'iron', 1.15); s.turn(-.25, y, .165, [(.07, 0), (.05, .03), (.004, .05)], 'ore', 7); [s.push(-.25 + a * .065, y + b * .055, .06).tilt(pi / 2, 'Y') and (s.cyl(0, 0, -.008, .028, .016, 'felt', 8), s.pop()) for a in (-1, 1) for b in (-1, 1)]
    stone(s, .48, .22, .035, .4, .36, .4, R, -.1, 'basalt2'); s.cyl(.6, .3, .4, .055, .5, 'tuff', 10, .042); [s.turn(x, y, .02, [(r, 0), (r * .5, r * .5), (.004, r * .75)], 'ore', 9) for x, y, r in ((.35, -.4, .26), (.68, -.28, .2), (.1, -.55, .16))]; people(s, R, 3, -.1, .1, -.3, -.05, .04, 1.1); return s
@model(1024)
def castle():  # the walls of Diyarbakir: round basalt towers banded in white, a deep gate, and a keep behind
    s = Shape(); R = random.Random(20); ground(s, 1.24, 'cold grass', .93, n=40); W, D, h = 1.95, 1.7, .5
    for i, (L, e) in enumerate(((W, D), (D, W), (W, D), (D, W))):
        s.push(turn=i * pi / 2); y = -e / 2 + .07; gate = .3 if i == 0 else 0
        for q in ((-1, 1) if gate else (0,)): x, w = (q * (L / 4 + gate / 4), L / 2 - gate / 2) if gate else (0, L - .28); s.box(x, y, .03, w, .14, h, 'basalt', top='earth roof'); [s.box(x, y, .03 + z, w, .146, .028, 'band', skip='bt') for z in (.16, .34)]; s.merlons((x - w / 2, y - .05, 0), (x + w / 2, y - .05, 0), h + .03, .075, .055, .045, 'basalt2', steps=1)
        k = 4
        for j in range(k):
            x = (j / (k - 1) - .5) * L
            if j == k - 1: continue
            r = .17 if j == 0 else .12; H = h * (1.32 if j == 0 else 1.14); s.cyl(x, y - .04 * (j > 0), .03, r, H, 'basalt', 16, r * .94, top='earth roof'); [s.cyl(x, y - .04 * (j > 0), .03 + H * z, r * (1.012 - .06 * z), .03, 'band', 16, cap=False) for z in (.3, .58, .84)]; [s.box(x + r * .86 * math.cos(a), y - .04 * (j > 0) + r * .86 * math.sin(a), .03 + H, .055, .04, .06, 'basalt2', turn=a + pi / 2) for a in [T * m / 8 for m in range(8)]]; j == 0 and snow(s, x, y, .033 + H, r * 1.25, r * 1.2, R, .02)
        s.pop()
    s.push(0, -.84, .03); s.wall(-.17, .17, 0, .66, -.08, .26, 'basalt', [(0, .09, .24, .1)], inner='shade'); [s.box(0, -.082, z, .34, .012, .03, 'band', skip='kb') for z in (.44, .56)]; s.merlons((-.17, -.04, 0), (.17, -.04, 0), .66, .07, .055, .045, 'basalt2', steps=1); s.pop()
    s.box(0, .02, .03, 1.65, 1.4, .012, 'pave'); s.push(.1, .32, .04); s.box(0, 0, 0, .52, .46, .86, 'basalt', .97, top='earth roof'); [s.box(0, 0, z, .528 - z * .018, .468 - z * .016, .03, 'band', skip='bt') for z in (.2, .44, .68)]; s.rows(0, 0, .86, .5, .44, .06, 'basalt2', mw=.075, mt=.045, steps=1); snow(s, 0, 0, .862, .4, .34, R, .03); niche(s, 0, -.235, 0, .13, .24, 'teak', 'band'); [window(s, q * .13, -.228, z, .045, .1, lit=z < .6) for q in (-1, 1) for z in (.52, .74)]; s.pop()
    stone(s, -.5, .3, .04, .5, .4, .36, R, 0, 'basalt2'); stone(s, .62, .1, .04, .34, .5, .3, R, 0, 'grey stone2'); stone(s, -.62, -.28, .04, .34, .36, .28, R, .05, 'basalt'); people(s, R, 6, -.3, .4, -.45, -.2, .045, 1); people(s, R, 3, -.12, .12, -1.2, -1.05, .045, 1); poplar(s, .5, -.4, .04, .5, R); return s
@model(256)
def stall():  # two stalls under woven kilims, copper pots and cheeses
    s = Shape(); R = random.Random(21)
    for x, m in ((-.27, 'kilim'), (.27, 'kilim2')): [s.box(x + a * .21, b * .16, 0, .02, .02, .33 if b < 0 else .42, 'poplar pole') for a in (-1, 1) for b in (-1, 1)]; Q = [(x - .25, -.24, .32), (x + .25, -.24, .32), (x + .25, .2, .45), (x - .25, .2, .45)]; s.poly(Q, m); s.poly(Q[::-1], m); s.box(x, -.06, 0, .4, .18, .13, 'teak'); [s.turn(x - .15 + k * .1, -.06, .13, [(.03, 0), (.045, .025), (.028, .055), (.003, .06)], R.choice(['rust', 'gold', 'snow', 'hay']), 8) for k in range(4)]
    [s.person(x, y, 0, R, 1.6) for x, y in ((-.3, .1), (.3, .1), (.08, -.42))]; logs(s, -.5, -.2, 0, 3); return s
@model(512)
def shrine():  # a Seljuk tomb tower, as at Ahlat beside Lake Van: a drum of pale stone under a tall stone cone
    s = Shape(); R = random.Random(22); ground(s, .72, 'cold grass', .9); s.box(0, .08, .03, .84, .84, .1, 'basalt2', .96, top='pave'); s.box(0, .08, .13, .7, .7, .16, 'grey stone2', .86); s.cyl(0, .08, .28, .285, .52, 'band', 20, cap=False); s.cyl(0, .08, .28, .3, .03, 'basalt', 20); s.cyl(0, .08, .7, .295, .04, 'basalt2', 20, cap=False); s.cyl(0, .08, .78, .31, .035, 'grey stone2', 20)
    for k in range(8): a = k * pi / 4 - pi / 2; s.push(.283 * math.cos(a), .08 + .283 * math.sin(a), .32, a + pi / 2); niche(s, 0, 0, 0, .15, .34, 'teak' if k == 0 else 'grey stone2', 'basalt2'); s.pop()
    s.turn(0, .08, .81, [(.325, 0), (.31, .02), (.004, .6)], 'grey stone', 20); s.turn(0, .08, 1.4, [(.012, 0), (.025, .03), (.004, .12)], 'gold', 6)
    [s.box(0, -.36 - k * .06, .03, .24, .07, .1 - k * .03, 'pave', skip='b') for k in range(3)]
    for i in range(7): x = R.choice((-1, 1)) * R.uniform(.44, .62); y = R.uniform(-.35, .3); s.box(x, y, .02, .07, .025, R.uniform(.12, .22), 'carved' if i % 2 else 'carved2', 1.05, turn=R.uniform(-.15, .15))
    people(s, R, 2, -.3, -.15, -.5, -.42, .04, 1); return s
@model(512)
def sign():  # the tall carved gravestones of Ahlat, leaning in the grass: the largest such field in the old Muslim world
    s = Shape(); R = random.Random(23); ground(s, .85, 'cold grass', .85)
    for i in range(13):
        a = i * 2.4; r = .17 * math.sqrt(i) + .05; x, y, h = r * math.cos(a), r * math.sin(a) * .8, R.uniform(.34, .72); s.push(x, y, .02, R.uniform(-.2, .2)).tilt(R.uniform(-.09, .09)); m = R.choice(['carved', 'carved2', 'carved']); s.box(0, 0, 0, .15, .04, h, m, 1.06); s.box(0, 0, h, .185, .055, .035, m); s.box(0, 0, h + .033, .16, .045, .012, 'snow'); s.box(0, -.021, h * .5, .1, .006, h * .4, 'carved2' if m == 'carved' else 'carved', skip='kb'); s.box(0, -.022, h * .12, .1, .006, h * .28, 'crag', skip='kb'); s.pop(); s.box(x, y + .13, .02, .12, .2, .06, m, .85)
    return s

def main():
    iraq.MODELS = MODELS
    if sys.argv[1] == '--look': return iraq.look(sys.argv[2], sys.argv[3], *[float(v) for v in sys.argv[4:]])
    out, *names = sys.argv[1:]; os.makedirs(out, exist_ok=True)
    for n in names or MODELS: f, size, k = MODELS[n]; kit.bake(f(), f'{out}/tig-{n}.glb', size, **k)
if __name__ == '__main__': main()
