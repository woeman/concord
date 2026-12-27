#!/usr/bin/env python3
"""Every piece made for the Iraq map: honey brick and turquoise in the middle, grey stone in the northern hills, reed in the south.
Built with the kit made for Babylon (maps/babylon/build/models/kit.py). What each one is drawn from: SOURCES.md.

    pip install bpy numpy pillow
    python3 iraq.py ../models [names]            writes irq-<name>.glb; with no names, all of them
    python3 iraq.py --look picture.png name [turn] [height]      a close picture, to judge one by
"""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../babylon/build/models'))
import kit, models as bab
from kit import Shape, T, pi

kit.PAINT.update({
    'brick': ('brick', '#cf9f62', '#b98548', '#97703f'), 'brick2': ('brick', '#ddb478', '#c79a5c', '#a37d4c'), 'old': ('brick', '#c39a68', '#a67e4e', '#8c6b46'), 'ruin': ('brick', '#c2a071', '#a58253', '#8f7049'),
    'plaster': ('wash', '#d9b987', '#c09a63', 2.2), 'plaster2': ('wash', '#e6cfa3', '#cbab78', 2.0), 'plaster3': ('wash', '#c8a26c', '#a98249', 2.4), 'roof': ('wash', '#c6a477', '#a98858', 3), 'white': ('wash', '#efe6d2', '#d6c7a8', 2),
    'lime': ('brick', '#dcc69a', '#c6ac7c', '#a48b62'), 'lime2': ('brick', '#e8d6b0', '#d2bb8e', '#ab946c'), 'slab': ('wash', '#dfcda6', '#bfa87c', 3), 'marble': ('wash', '#ddd8c8', '#bdb8a8', 4),
    'field stone': ('brick', '#a79c88', '#8b8171', '#6f675b'), 'field stone2': ('brick', '#b8ac95', '#9b907c', '#776e60'), 'turf roof': ('wash', '#a08f6b', '#83744f', 3), 'rock': ('wash', '#9a907f', '#756c5e', 2.2), 'grass': ('wash', '#8d8a55', '#6f7242', 2.4), 'tell': ('wash', '#b99a66', '#96794a', 1.8),
    'turq': ('tiles', '#35a7a6', '#268c93', '#1c6d78'), 'turq2': ('tiles', '#59bdb4', '#3aa09e', '#257f86'), 'cobalt': ('tiles', '#2d5fa6', '#214a8a', '#7fb7bd'), 'green dome': ('tiles', '#3f9274', '#2d7860', '#1f5b4a'), 'gold': ('wash', '#e6b752', '#bd8b2e', 6),
    'teak': ('wash', '#8a5a34', '#643e22', 7), 'teak2': ('wash', '#a8733f', '#7f522b', 7), 'pane': ('flat', '#33474d'), 'reed': ('weave', '#cdb574', '#9d8748', 90), 'reed bound': ('rings', '#c8ad69', '#957c40', 30), 'lattice': ('weave', '#a48b4e', '#4f3f22', 60),
    'wheat': ('rows', '#dcb555', '#bd9238', 30), 'green wheat': ('rows', '#94a24a', '#718438', 30), 'plough': ('rows', '#8f6a42', '#74522f', 26), 'river': ('wash', '#5f8478', '#476c66', 1.6), 'iron': ('wash', '#8b8578', '#6a6459', 5), 'rust': ('wash', '#a5633a', '#7d4526', 6), 'tank': ('wash', '#dbd7cb', '#b6b1a2', 3), 'tar': ('wash', '#3b332c', '#25201c', 5), 'scorch': ('wash', '#6f5a43', '#46382b', 2.5),
})
kit.PAINT.update({'cloth2': ('flat', '#8e4334'), 'cloth3': ('flat', '#41597a'), 'cloth4': ('flat', '#b48c4c'), 'frond': ('wash', '#7f9b4f', '#587a38', 5), 'frond2': ('wash', '#a3ad5e', '#76904a', 5), 'frondback': ('wash', '#658645', '#4c6c34', 5), 'leaf': ('wash', '#6d8649', '#4b6535', 7), 'awning1': ('stripes', '#37597c', '#e0d2b2', 9)})
FINE = {'turq': .42, 'turq2': .42, 'cobalt': .42, 'green dome': .42}  # glazed tiles are small, and so are bricks beside the size of a gate
plain_material = kit.material
def material(name):
    new = name not in kit.bpy.data.materials; m = plain_material(name)
    if new:
        for n in m.node_tree.nodes:
            if n.type == 'TEX_BRICK': k = FINE.get(name, .62); [setattr(n.inputs[i], 'default_value', n.inputs[i].default_value * k) for i in ('Brick Width', 'Row Height', 'Mortar Size')]
    return m
kit.material = material
MODELS = {}
def model(size=512, **k):
    def add(f): MODELS[f.__name__] = (f, size, k); return f
    return add
ground, people, ribbed, flight, boat, sheep, stream = bab.ground, bab.people, bab.ribbed, bab.flight, bab.boat, bab.sheep, bab.stream

# ---------------------------------------------------------------- the parts Iraq's builders share
def ogive(w, h, n=6):  # half a pointed arch, from the foot to the tip
    r = w * 1.25; a1 = math.acos((r - w) / r); top = r * math.sin(a1); z = h - top * .92
    return [(w, 0), (w, z)] + [(r * math.cos(a1 * i / n) - (r - w), z + r * .92 * math.sin(a1 * i / n)) for i in range(1, n + 1)]
def niche(s, x, y, z, w, h, mat='shade', rim=None, turn=0, n=6):  # a pointed panel on the face of a wall, looking towards the viewer
    s.push(x, y, z, turn); H = ogive(w / 2, h, n); P = H + [(-a, b) for a, b in H[-2::-1]]
    if rim: e = w * .13; Q = ogive(w / 2 + e, h + e * 1.1, n); Q = Q + [(-a, b) for a, b in Q[-2::-1]]; s.poly([(a, -.004, b) for a, b in Q], rim)
    s.poly([(a, -.008, b) for a, b in P], mat); s.pop()
def niches(s, x0, x1, y, z, n, h, mat='shade', rim=None, fill=.62): [niche(s, x0 + (i + .5) * (x1 - x0) / n, y, z, (x1 - x0) / n * fill, h, mat, rim) for i in range(n)]
def onion(s, x, y, z, r, h, mat='turq', n=24, drum=.35, band='cobalt', tip=True):  # a pointed dome on a drum, with a gilded finial
    d = r * drum; s.cyl(x, y, z, r * .97, d, 'brick2', n); s.cyl(x, y, z + d * .55, r * .985, d * .3, band, n, cap=False)
    s.turn(x, y, z + d, [(r * .97, 0), (r * 1.03, h * .13), (r * 1.02, h * .28), (r * .92, h * .48), (r * .72, h * .68), (r * .44, h * .85), (r * .16, h * .97), (.004, h * 1.04)], mat, n)
    if tip: s.turn(x, y, z + d + h, [(.012, 0), (.03, .03), (.012, .06), (.024, .085), (.004, .16)], 'gold', 7)
def minaret_(s, x, y, z, r, h, cap='turq', lean=0, band='turq2', n=16):  # square foot, eight-sided base, banded shaft, corbelled gallery, small dome
    s.push(x, y, z); s.box(0, 0, 0, r * 2.9, r * 2.9, h * .13, 'brick2', .97); s.cyl(0, 0, h * .13, r * 1.35, h * .07, 'brick', 8, r * 1.1, a0=pi / 8, sm=False); s.tilt(lean, 'Y')
    s.cyl(0, 0, h * .18, r, h * .56, 'brick', n, r * .86, cap=False)
    for i in range(6): q = .23 + i * .085; k = 1 - .14 * (q - .18) / .56; s.cyl(0, 0, h * q, r * k * 1.035, h * .02, band if i % 2 else 'brick2', n, cap=False)
    for i in range(3): s.cyl(0, 0, h * (.735 + i * .02), r * (.93 + i * .14), h * .021, 'brick2', n, r * (1.02 + i * .14))
    s.cyl(0, 0, h * .795, r * 1.33, h * .045, band, n, cap=False); s.cyl(0, 0, h * .797, r * 1.24, h * .004, 'pave', n); s.cyl(0, 0, h * .8, r * .62, h * .12, 'brick2', 12); s.cyl(0, 0, h * .905, r * .7, h * .015, band, 12)
    s.turn(0, 0, h * .92, [(r * .62, 0), (r * .68, h * .015), (r * .6, h * .04), (r * .3, h * .066), (.004, h * .08)], cap, 12); s.turn(0, 0, h * .995, [(.01, 0), (.02, .02), (.004, .08)], 'gold', 6); s.pop()
def court(s, x, y, z, w, d, h, R, turn=0, m='brick', front='plain'):  # a brick house shut to the street and open to its own yard, with a timber gallery
    s.push(x, y, z, turn); q = min(w, d) * .3
    for a in ((0, -d / 2 + q / 2, w, q, h), (0, d / 2 - q / 2, w, q, h * 1.12), (-w / 2 + q / 2, 0, q, d - 2 * q, h * .98), (w / 2 - q / 2, 0, q, d - 2 * q, h)):
        s.box(a[0], a[1], 0, a[2], a[3], a[4], m, top='roof'); e = .024
        for b in ((0, -a[3] / 2 + e / 2, a[2], e), (0, a[3] / 2 - e / 2, a[2], e), (-a[2] / 2 + e / 2, 0, e, a[3] - 2 * e), (a[2] / 2 - e / 2, 0, e, a[3] - 2 * e)): s.box(a[0] + b[0], a[1] + b[1], a[4], b[2], b[3], .038, 'brick2')
    s.box(0, 0, 0, w - 2 * q, d - 2 * q, .02, 'pave'); s.box(0, d / 2 - q - .02, h * .52, w - 2 * q, .04, .02, 'teak'); n = max(2, int((w - 2 * q) / .09)); [s.box((i + .5) / n * (w - 2 * q) - (w - 2 * q) / 2, d / 2 - q - .035, 0, .014, .014, h * .98, 'teak') for i in range(n)]
    niche(s, -w * .08, -d / 2, 0, .11, .2, 'teak', 'turq' if R.random() < .4 else 'brick2')
    if front == 'bay': bay(s, w * .22, -d / 2, h * .5, w * .36, h * .42)
    else:
        for i in range(3): niche(s, (i - 1) * w * .3 + .02, -d / 2, h * .56, .055, .09, 'pane', 'brick2')
    for i in range(3): niche(s, w / 2, (i - 1) * d * .28, h * .56, .055, .09, 'pane', None, pi / 2); niche(s, -w / 2, (i - 1) * d * .28, h * .56, .055, .09, 'pane', None, -pi / 2)
    s.pop()
def bay(s, x, y, z, w, h, turn=0):  # a shanasheel: the closed timber balcony of Baghdad and Basra, all small panes and carved screens
    s.push(x, y, z, turn); d = .085; s.box(0, -d / 2, 0, w, d, h, 'teak', skip='k'); s.box(0, -d / 2 - .012, h, w + .05, d + .05, .022, 'teak2', skip='k'); s.box(0, -d / 2 - .004, -.03, w * .96, d * .9, .03, 'teak2', .9, skip='k'); n = max(3, round(w / .062))
    for i in range(n): u = (i + .5) / n * w - w / 2; niche(s, u, -d, h * .36, w / n * .7, h * .5, 'pane', 'teak2', n=4); s.box(u, -d - .004, h * .06, w / n * .74, .006, h * .22, 'lattice', skip='k')
    s.box(0, -d - .008, h * .3, w + .01, .012, .014, 'teak2', skip='k'); [niche(s, q * w / 2, -d / 2, h * .36, .045, h * .5, 'pane', None, q * pi / 2) for q in (-1, 1)]; s.pop()
def plain(s, x, y, z, w, d, h, R, turn=0, m='plaster', bay_=False):  # a small flat-roofed house of brick or mud, sometimes with an upper room
    s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, m, .985, top='roof'); e = .024; [s.box(a, b, h, c, f, .038, m) for a, b, c, f in ((0, -d / 2 + e, w * .98, e), (0, d / 2 - e, w * .98, e), (-w / 2 + e, 0, e, d - 3.05 * e), (w / 2 - e, 0, e, d - 3.05 * e))]
    niche(s, -w * .2, -d / 2, 0, .1, .18, 'teak', 'plaster2'); [niche(s, w * (.1 + i * .22), -d / 2, h * .42, .055, .1, 'pane', 'plaster2') for i in range(2)]; [niche(s, q * w / 2 * .99, 0, h * .42, .055, .1, 'pane', None, q * pi / 2) for q in (-1, 1)]
    if bay_: bay(s, w * .2, -d / 2, h * .54, w * .42, h * .4)
    elif R.random() < .55: s.box(w * .2, d * .14, h, w * .45, d * .55, h * .55, 'plaster2' if m == 'plaster' else 'plaster', .98, top='roof'); niche(s, w * .2, d * .14 - d * .275, h, .08, .14, 'teak')
    else: [s.box(-w * .2 + a * w * .18, b * d * .22, h, .012, .012, .17, 'wood') for a in (-1, 1) for b in (-1, 1)]; s.box(-w * .2, 0, h + .17, w * .46, d * .56, .014, 'reed')
    s.pop()
def hut(s, x, y, z, w, d, h, R, turn=0, m='field stone'):  # a house of the northern hills: rough stone, earth roof on poles, an open porch
    s.push(x, y, z, turn); s.box(0, 0, 0, w, d, h, m, .985, top='turf roof'); s.box(0, 0, h - .002, w + .05, d + .05, .03, 'turf roof'); n = max(3, int(w / .08)); [s.box((i + .5) / n * w - w / 2, -d / 2 - .03, h - .028, .018, .06, .018, 'wood', skip='k') for i in range(n)]
    s.box(-w * .22, -d / 2 - .002, 0, .1, .014, .18, 'teak', skip='kb'); [s.box(w * (.08 + i * .24), -d / 2 - .003, h * .42, .07, .012, .1, 'pane', skip='k') for i in range(2)]; [s.box(w * (.08 + i * .24), -d / 2 - .004, h * .42 + .1, .1, .02, .014, 'wood', skip='k') for i in range(2)]; [s.box(q * w / 2, 0, h * .42, .012, .06, .09, 'pane') for q in (-1, 1)]; s.pop()
def oak(s, x, y, z, h, R):  # a round-headed tree of the hills
    s.tube([(x, y, z), (x + .01, y, z + h * .5)], .03 * h / .5, 'trunk', 6)
    for i in range(6): a = i * 2.4; r = h * .2 * (i > 0); k = h * R.uniform(.2, .27); s.turn(x + r * math.cos(a), y + r * math.sin(a), z + h * (.45 + .08 * (i % 3)), [(.004, 0), (k * .7, k * .2), (k, k * .7), (k * .75, k * 1.3), (.004, k * 1.6)], 'leaf', 8)
def fort(s, w, d, h, z=.03, th=.14, m='brick', n=5, gate=.3, tower=.11, top='brick2'):  # a walled yard with round towers all along it and a gate in the middle of the front
    for i, (L, e) in enumerate(((w, d), (d, w), (w, d), (d, w))):
        s.push(turn=i * pi / 2); y = -e / 2 + th / 2
        if i: s.box(0, y, z, L - 2 * th * (i % 2), th, h, m)
        else: [s.box(q * (L / 4 + gate / 4), y, z, L / 2 - gate / 2, th, h, m) for q in (-1, 1)]
        s.merlons((-L / 2, y - th / 2 + .025, 0), (L / 2, y - th / 2 + .025, 0), z + h, .07, .05, .04, top); k = n if L == w else max(3, round(n * d / w))
        for j in range(k):
            x = (j / (k - 1) - .5) * L
            if i == 0 and abs(x) < gate / 2 + .01: continue
            r = tower * (1.35 if j == 0 else 1)
            if j < k - 1: s.cyl(x, y - th / 2 + .02, z, r, h * 1.03, top, 12, r * .92, top='roof')
        s.pop()

# ---------------------------------------------------------------- the great sights
@model(1024)
def malwiya():  # the spiral minaret of Samarra (848 to 852) and the walls of its mosque. The real tower is 52 m high on a base 33 m wide
    s = Shape(); R = random.Random(3); ground(s, 2.5, 'tell', .98, n=40, y=.1); s.push(0, .95, .03); s.box(0, 0, 0, 2.02, 2.02, .16, 'brick2', .985, top='pave'); [niches(s, -.95, .95, -1.0, .03, 13, .11) if not a else [s.push(turn=a * pi / 2), niches(s, -.95, .95, -1.0, .03, 13, .11), s.pop()] for a in range(4)]
    n, N, H, r0, r1 = 40, 5, 2.62, .93, .3; at = lambda t: r0 + (r1 - r0) * (t / N) ** .92; up = lambda t: .16 + H * (t / N) ** .96; a = lambda i: -pi / 2 - T * i / n
    pt = lambda r, i, z: (r * math.cos(a(i)), r * math.sin(a(i)), z)
    for i in range(n * N):
        t, u = i / n, (i + 1) / n; tn, un = min(N, t + 1), min(N, u + 1); wall = 'brick' if i // n % 2 else 'brick2'
        s.poly([pt(at(t), i, up(t)), pt(at(tn) - .02, i, up(t)), pt(at(un) - .02, i + 1, up(u)), pt(at(u), i + 1, up(u))], 'pave')  # the ramp
        if t < N - 1: s.poly([pt(at(tn), i, up(t)), pt(at(tn), i, up(tn)), pt(at(un), i + 1, up(un)), pt(at(un), i + 1, up(u))], wall, smooth=True)  # the wall above it
        s.poly([pt(at(t) + .004, i, up(t) - .035), pt(at(t) + .004, i, up(t) + .012), pt(at(u) + .004, i + 1, up(u) + .012), pt(at(u) + .004, i + 1, up(u) - .035)], 'plaster2')
    for i in range(n): s.poly([pt(at(i / n), i, .15), pt(at(i / n), i, up(i / n)), pt(at((i + 1) / n), i + 1, up((i + 1) / n)), pt(at((i + 1) / n), i + 1, .15)], 'brick', smooth=True)
    s.cyl(0, 0, up(N) - .5, .27, .82, 'brick2', 20, .255, top='roof'); [niche(s, .272 * math.cos(q), .272 * math.sin(q), up(N) + .02, .1, .24, 'shade', 'plaster2', q + pi / 2) for q in [k * T / 8 for k in range(8)]]; s.cyl(0, 0, up(N) + .3, .28, .03, 'plaster2', 20, top='roof'); s.pop()
    # the long wall of the mosque with its half-round towers, and the stumps of its rows of piers
    s.push(0, -1.25, .03); W, D, h = 3.3, 1.7, .4
    for i, (L, e) in enumerate(((W, D), (D, W), (W, D), (D, W))):
        s.push(turn=i * pi / 2); y = -e / 2; g = (-.62, 0, .62) if L == W and i == 0 else (0,); c = -L / 2
        for x in list(g) + [None]: r = x - .09 if x is not None else L / 2; s.box((c + r) / 2, y, 0, r - c, .11, h + .002 * (i % 2), 'brick'); c = r + .18
        [s.box(x, y, h * .7, .2, .11, h * .3, 'brick') for x in g]; m = 9 if L == W else 5; [s.cyl((j / (m - 1) - .5) * L, y - .05, 0, .075, h * 1.02, 'brick2', 10, .07, top='roof') for j in range(m - 1)]
        s.box(0, y - .058, h * .8, L, .01, .035, 'plaster2'); s.pop()
    s.box(0, 0, -.015, W, D, .02, 'pave')
    for x in range(12):
        for y in range(6):
            if R.random() < .72 and not (3 < x < 8 and 1 < y < 4): s.box(-1.43 + x * .26, -.62 + y * .25, 0, .07, .07, R.uniform(.03, .15), 'old', .95)
    s.pop(); people(s, R, 8, -1.2, 1.2, -2.35, -2.2, .05, .9); people(s, R, 4, -.7, .7, -.35, -.25, .05, .9)
    for x, y in ((2.0, .3), (-2.05, .7), (1.75, 1.5), (-1.8, 1.7), (-2.1, -.3)): s.palm(x, y, .03, R.uniform(.45, .7), R, .85, leaves=12)
    return s

@model(1024)
def roundcity():  # Baghdad as al-Mansur laid it out in 762: a perfect circle, four gates, and a palace under a green dome in the middle
    s = Shape(); R = random.Random(5); n = 64; s.turn(0, 0, 0, [(2.55, -.03), (2.5, .035), (2.36, .035), (2.33, -.0), (2.17, -.0), (2.13, .05), (.01, .05)], 'earth', n); s.turn(0, 0, .012, [(2.345, 0), (2.16, 0)], 'river', n)
    def ring(r, h, th, m, tw, k, gates=True):
        for i in range(n):
            a, b = T * i / n, T * (i + 1) / n; c = (a + b) / 2
            if gates and min(abs(math.remainder(c - g * pi / 2, T)) for g in range(4)) < T / n * 1.05: continue
            L = 2 * r * math.sin(pi / n) * 1.02; s.push(r * math.cos(c), r * math.sin(c), .05, c + pi / 2); s.box(0, 0, 0, L, th, h, m); s.merlons((-L / 2, -th / 2 + .02, 0), (L / 2, -th / 2 + .02, 0), h, .055, .045, .035, 'brick2', steps=2); s.pop()
            if i % k == 0: s.cyl(r * math.cos(a) * 1.02, r * math.sin(a) * 1.02, .05, tw, h * 1.16, 'brick2', 10, tw * .92, top='roof')
    ring(2.02, .27, .07, 'brick', .075, 4); ring(1.76, .46, .11, 'brick', .1, 4)
    for g in range(4):  # the gates: a passage between two towers, with a domed room above
        s.push(turn=g * pi / 2); y = -1.89; s.wall(-.17, .17, .05, .56, y - .2, .42, 'brick2', [(0, .085, .22, .1)], inner='shade'); s.rows(0, y + .01, .56, .34, .42, .045, 'brick2', mw=.06, mt=.035, steps=2); onion(s, 0, y + .02, .58, .125, .15, 'green dome', 16, .4); [s.cyl(q * .2, y - .17, .05, .085, .62, 'brick2', 12, .08, top='roof') for q in (-1, 1)]; [s.cyl(q * .2, y - .17, .6, .088, .035, 'turq', 12) for q in (-1, 1)]; s.box(0, -2.26, .03, .2, .36, .03, 'pave'); s.box(0, -1.2, .05, .16, 1.0, .008, 'pave'); s.pop()
    for r, m in ((1.5, 28), (1.2, 22)):  # the ring of houses
        for i in range(m):
            a = T * (i + .5) / m
            if min(abs(math.remainder(a - g * pi / 2, T)) for g in range(4)) < .17: continue
            s.push(r * math.cos(a), r * math.sin(a), .05, a + pi / 2); w, d, h = R.uniform(.2, .29), R.uniform(.16, .22), R.uniform(.13, .24); s.box(0, 0, 0, w, d, h, R.choice(['plaster', 'plaster2', 'brick', 'plaster3']), .98, top='roof'); s.box(0, 0, h, w * .94, d * .92, .02, 'plaster2', top='roof'); niche(s, 0, -d / 2, 0, .06, .1, 'teak'); niche(s, w * .3, -d / 2, h * .45, .035, .06, 'pane')
            if R.random() < .35: s.box(w * .15, 0, h, w * .4, d * .6, h * .5, 'plaster2', top='roof')
            s.pop()
    s.cyl(0, 0, .05, .92, .012, 'pave', 40)
    # the palace of the Golden Gate: four vaulted halls about a domed one, and the great mosque against its side
    s.push(0, .12, .06); s.box(0, 0, 0, 1.0, 1.0, .34, 'brick2', .995, top='roof'); s.rows(0, 0, .34, .99, .99, .045, 'brick2', mw=.06, mt=.035, steps=2)
    for g in range(4): s.push(turn=g * pi / 2); s.box(0, -.49, 0, .32, .09, .5, 'brick'); niche(s, 0, -.535, 0, .2, .42, 'shade', 'turq'); niches(s, -.48, -.17, -.5, .04, 3, .22, 'shade', 'plaster2'); niches(s, .17, .48, -.5, .04, 3, .22, 'shade', 'plaster2'); s.pop()
    s.box(0, 0, .3, .56, .56, .3, 'brick', .98, top='roof'); [[s.push(turn=g * pi / 2), niches(s, -.27, .27, -.28, .35, 4, .19, 'pane', 'turq'), s.pop()] for g in range(4)]; s.cyl(0, 0, .58, .275, .1, 'brick2', 8, a0=pi / 8, sm=False); onion(s, 0, 0, .66, .25, .4, 'green dome', 28, .35, 'gold'); s.pop()
    s.push(0, -.66, .06); s.box(0, 0, 0, .72, .46, .17, 'brick', top='pave'); s.box(0, 0, .171, .46, .26, .002, 'white'); [s.box(a, b, .17, c, d, .06, 'brick2', top='roof') for a, b, c, d in ((0, .19, .72, .08), (0, -.2, .72, .05), (-.33, 0, .05, .4), (.33, 0, .05, .4))]; niches(s, -.34, .34, -.23, .02, 7, .13, 'shade', 'plaster2'); s.pop(); minaret_(s, .47, -.66, .06, .05, .74, 'turq')
    for x, y in ((-.72, -.3), (.72, .42), (-.74, .42), (-.6, -.62), (.66, -.2)): s.palm(x, y, .05, R.uniform(.28, .4), R, .55, leaves=11)
    for i in range(10): a = R.uniform(0, T); s.palm(2.44 * math.cos(a), 2.44 * math.sin(a), .02, R.uniform(.3, .45), R, .6, leaves=10)
    return s

@model(1024)
def citadel():  # Erbil's citadel: an oval town on a mound made of older towns, its outer houses joined into one wall 25 to 32 m above the plain
    s = Shape(); R = random.Random(8); n = 72; rx, ry, h = 1.72, 1.36, .62; E = lambda a, k, z: (rx * k * math.cos(a), ry * k * math.sin(a), z); wob = [1 + .02 * math.sin(3 * T * i / n) + R.uniform(-.008, .008) for i in range(n)]
    L = [(1.55, -.03), (1.42, .05), (1.3, .18), (1.18, .4), (1.06, h - .04), (1.02, h), (.01, h)]; s.mesh([E(T * i / n, k * wob[i], z) for k, z in L for i in range(n)], [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(6) for i in range(n)], 'tell')
    m = 46
    for i in range(m):  # the wall of houses, each a little different, with tall arched niches
        a = T * (i + .5) / m; x, y, _ = E(a, 1.0, 0); t = math.atan2(rx * math.sin(a), ry * math.cos(a)) + pi / 2; w = math.hypot(E(T * i / m, 1, 0)[0] - E(T * (i + 1) / m, 1, 0)[0], E(T * i / m, 1, 0)[1] - E(T * (i + 1) / m, 1, 0)[1]) * 1.03; H = R.uniform(.27, .4); f = abs(math.remainder(a + pi / 2, T)) < .09
        if f: continue
        s.push(x, y, h - .06, t); s.box(0, .06, 0, w, .2, H + .06, R.choice(['brick', 'brick2', 'old', 'brick']), .995, top='roof'); s.box(0, -.03, H + .055, w, .03, .035, 'brick2'); [niche(s, q * w * .25, -.04, .09, w * .32, H * .72, 'shade', 'plaster2') for q in (-1, 1)]; [niche(s, q * w * .25, -.05, .16, w * .15, H * .26, 'pane') for q in (-1, 1)]; s.pop()
    s.push(0, -ry - .02, h - .06); s.wall(-.17, .17, 0, .62, -.06, .3, 'brick2', [(0, .09, .22, .13)], inner='shade'); s.rows(0, .09, .62, .34, .3, .05, 'brick2', mw=.06, mt=.035); niche(s, 0, -.066, 0, .3, .54, 'brick', 'turq'); niche(s, 0, -.07, 0, .18, .37, 'shade'); s.pop()
    P = [(-.13, -ry * 1.52, .0), (.13, -ry * 1.52, .0), (.13, -ry - .1, h - .04), (-.13, -ry - .1, h - .04)]; s.poly(P, 'pave'); s.poly([P[1], (.13, -ry - .1, 0), P[2]], 'brick'); s.poly([P[0], P[3], (-.13, -ry - .1, 0)], 'brick')
    for i in range(46):  # the town inside
        a = R.uniform(0, T); k = R.uniform(.12, .8) ** .7; x, y, _ = E(a, min(.8, k), 0)
        if abs(x) < .09 or math.hypot(x - .5, y - .25) < .36: continue
        w, d, H = R.uniform(.18, .3), R.uniform(.16, .26), R.uniform(.12, .23); s.push(x, y, h, R.choice([0, .2, -.15, 1.57])); s.box(0, 0, 0, w, d, H, R.choice(['plaster', 'plaster2', 'plaster3', 'brick', 'old']), .98, top='roof'); s.box(0, 0, H, w * .95, d * .93, .018, 'plaster2', top='roof'); niche(s, 0, -d / 2, 0, .06, .1, 'teak'); niche(s, w * .3, -d / 2, H * .45, .035, .06, 'pane'); s.pop()
    s.box(0, -.1, h + .001, .12, 2.2, .006, 'pave'); s.push(.5, .25, h); s.box(0, 0, 0, .42, .36, .2, 'brick2', top='roof'); niches(s, -.2, .2, -.18, .0, 4, .15, 'shade', 'turq'); onion(s, 0, .02, .2, .15, .19, 'turq', 20); minaret_(s, .3, -.1, 0, .042, .72, 'turq'); s.pop()
    for x, y in ((-1.95, -1.5), (-2.2, -.7), (2.1, -1.2), (2.35, .3), (-2.3, .5), (1.4, -1.85), (-1.2, -1.95)): oak(s, x, y, .0, R.uniform(.3, .45), R)
    for x, y in ((-.75, -1.98), (.7, -1.98), (.36, -2.1), (-.4, -2.14), (1.75, -1.62)): plain(s, x, y, .02, .3, .24, .2, R, R.uniform(-.1, .1), 'plaster')
    people(s, R, 7, -.11, .11, -2.3, -1.7, .12, .7); return s

@model(1024)
def nineveh():  # one of Nineveh's fifteen gates, as Sennacherib built it about 700 BC: pale stone below, mud brick above, stepped battlements
    s = Shape(); R = random.Random(12); ground(s, 2.7, 'tell', .7, n=40); s.box(0, -.75, .035, .6, 2.0, .02, 'pave')
    def wall(x, y, w, d, h, st, m='brick'): s.box(x, y, .03, w, d, st, 'lime', 1); s.box(x, y, .03 + st, w * .985, d * .96, h - st, m, .995, top='roof')
    for q in (-1, 1):
        wall(q * 1.62, .3, 1.9, .3, .78, .34); s.merlons((q * 1.62 - .94, .165, 0), (q * 1.62 + .94, .165, 0), .81, .12, .1, .06, 'brick2'); s.merlons((q * 1.62 - .94, .43, 0), (q * 1.62 + .94, .43, 0), .81, .12, .1, .06, 'brick2'); wall(q * 1.72, .22, .36, .56, 1.0, .34); s.rows(q * 1.72, .22, 1.03, .36, .54, .1, 'brick2', mw=.1, mt=.05); s.box(q * 1.72, .22, .93, .375, .575, .035, 'turq')
        wall(q * .56, .0, .56, .95, 1.62, .5); s.box(q * .56, 0, 1.4, .575, .945, .05, 'cobalt'); s.box(q * .56, 0, 1.45, .58, .95, .022, 'gold'); s.rows(q * .56, 0, 1.65, .54, .92, .15, 'brick2', mw=.12, mt=.06, cap='turq2'); s.box(q * 1.62, -.62, .03, 1.7, .14, .3, 'lime2'); s.merlons((q * 1.62 - .84, -.66, 0), (q * 1.62 + .84, -.66, 0), .33, .1, .08, .05, 'lime2')
        for z in (.8, 1.12): niche(s, q * .56, -.472, z, .1, .2, 'dark', 'brick2')
        for k in range(3): s.box(q * (.36 + k * .2), -.474, .56, .05, .03, .84, 'brick2')
        # carved slabs at the foot of the towers
        s.box(q * .56, -.49, .03, .5, .03, .44, 'slab'); [s.box(q * .56 + (k - 1) * .16, -.508, .08, .12, .012, .34, 'lime2') for k in range(3)]
    s.wall(-.3, .3, .03, 1.34, -.3, .72, 'brick', [(0, .2, .52, .22)], inner='slab'); s.merlons((-.3, -.27, 0), (.3, -.27, 0), 1.34, .1, .1, .06, 'brick2')
    for k in range(12): a, b = pi * k / 12, pi * (k + 1) / 12; f = lambda r, t: (-r * math.cos(t), -.312, .55 + r * 1.08 * math.sin(t)); s.poly([f(.2, a), f(.2, b), f(.27, b), f(.27, a)][::-1], 'cobalt'); s.poly([f(.27, a), f(.27, b), f(.29, b), f(.29, a)][::-1], 'gold')
    people(s, R, 9, -.22, .22, -1.7, -.4, .055, 1.0)
    for x, y in ((-2.1, -1.1), (2.1, -1.15), (-1.3, 1.15), (1.5, 1.1), (.6, 1.4)): oak(s, x, y, .02, R.uniform(.4, .6), R)
    for x, y, t in ((-1.3, .95, .1), (-.75, 1.15, -.1), (1.15, .95, .05), (.35, .98, 0)): plain(s, x, y, .03, .36, .3, .24, R, t)
    return s

@model(1024)
def hatra():  # the great hall of the sun god at Hatra, 1st and 2nd centuries: two tall vaulted halls between lower ones, in pale limestone, with columns in the court
    s = Shape(); R = random.Random(14); ground(s, 2.7, 'tell', .8, n=40); s.box(0, .5, .03, 4.3, 1.9, .1, 'slab', .99); [s.box(0, -.47 - k * .06, .03, 4.2, .07, .075 - k * .025, 'slab') for k in range(3)]
    H, y, D = 1.62, -.3, 1.3; X = [(-1.72, .2, .62), (-1.05, .2, .62), (-.44, .33, 1.02), (.44, .33, 1.02), (1.05, .2, .62), (1.72, .2, .62)]
    s.wall(-2.05, 2.05, .13, .13 + H, y, .22, 'lime', [(x, r, h, r) for x, r, h in X], inner='lime2', n=14, top=True); s.box(0, y + .27 + D / 2, .13, 4.0, D, H * .8, 'lime', .99, top='roof')
    for x, r, h in X:  # deep halls behind each arch, with a moulded rim
        s.poly([(x - r, y + .215, .13), (x + r, y + .215, .13)] + [(x + r * math.cos(pi * k / 14), y + .215, .13 + h + r * math.sin(pi * k / 14)) for k in range(15)], 'shade'); niche(s, x, y + .21, .13, r * .55, h * .5, 'dark', 'lime')
        for k in range(14): a, b = pi * k / 14, pi * (k + 1) / 14; f = lambda q, t: (x - q * math.cos(t), y - .02, .13 + h + q * math.sin(t)); s.poly([f(r, a), f(r, b), f(r * 1.16, b), f(r * 1.16, a)][::-1], 'lime2')
        [s.box(x + q * r * 1.08, y - .012, .13, r * .17, .03, h, 'lime2') for q in (-1, 1)]; s.box(x, y - .02, .13 + h - .03, r * 2.5, .02, .03, 'slab') if r < .3 else None
    for x in (-2.0, -1.385, -.79, 0, .79, 1.385, 2.0): s.cyl(x, y - .03, .13, .06, H - .12, 'lime2', 12, .052, cap=False); s.cyl(x, y - .03, .13 + H - .13, .055, .07, 'slab', 12, .09); s.box(x, y - .03, .13, .16, .14, .06, 'slab')
    s.box(0, y + .06, .13 + H, 4.18, .34, .06, 'slab'); s.box(0, y + .08, .19 + H, 4.1, .28, .07, 'lime2'); [s.box(-1.9 + k * .2, y - .105, .13 + H + .01, .07, .02, .04, 'lime2') for k in range(20)]
    for k in range(8):  # the free columns of the court, some broken
        x = -1.75 + k * .5; h = (1.0, 1.0, .5, 1.0, 1.0, .72, 1.0, .3)[k]; s.box(x, -1.2, .03, .2, .2, .07, 'slab'); s.cyl(x, -1.2, .1, .068, h, 'lime2', 14, .058, top='slab')
        if h == 1.0: s.cyl(x, -1.2, 1.1, .06, .1, 'lime', 12, .1); s.box(x, -1.2, 1.2, .22, .22, .05, 'slab')
    s.box(-.0, -1.2, 1.25, .72, .17, .1, 'lime2'); s.box(-1.5, -1.2, 1.25, .72, .17, .1, 'lime2')
    for k in range(16): s.box(R.uniform(-2.2, 2.2), R.uniform(-1.75, -1.45), .03, R.uniform(.07, .2), R.uniform(.07, .13), R.uniform(.05, .11), 'slab', .9, turn=R.uniform(0, 3))
    s.cyl(1.35, -1.55, .1, .06, .5, 'lime2', 12); people(s, R, 8, -1.6, 1.8, -1.05, -.65, .05, 1); return s

@model(1024)
def ukhaidir():  # the fortress palace of Ukhaidir (about 775), alone in the desert: 175 m a side, 17 m walls ribbed with arches, a palace within
    s = Shape(); R = random.Random(17); ground(s, 2.2, 'tell', .9, n=36); W, h = 2.9, .55
    for i in range(4):
        s.push(turn=i * pi / 2); y = -W / 2 + .11; s.box(0, y, .03, W - .44 * (i % 2), .22, h, 'ruin', top='roof'); s.merlons((-W / 2, y - .09, 0), (W / 2, y - .09, 0), .03 + h, .075, .055, .04, 'brick2', steps=2); m = 9
        for j in range(m - 1): s.cyl((j / (m - 1) - .5) * W, y - .1, .03, .12 if j else .19, h * 1.05, 'old', 12, .105 if j else .17, top='roof')
        for j in range(m - 1):
            if i == 0 and j in (3, 4): continue
            niches(s, (j / (m - 1) - .5) * W + .12, ((j + 1) / (m - 1) - .5) * W - .12, y - .11, .05, 2, h * .72, 'shade', 'brick2', .74)
        s.pop()
    s.push(0, -W / 2 - .06, .03); s.wall(-.3, .3, 0, .82, -.06, .4, 'brick2', [(0, .13, .33, .17)], inner='shade'); s.rows(0, .14, .82, .6, .4, .055, 'brick2', mw=.07, mt=.04, steps=2); niche(s, 0, -.066, 0, .48, .74, 'old', 'plaster2'); niche(s, 0, -.07, 0, .26, .52, 'shade'); [s.cyl(q * .33, -.02, 0, .12, .86, 'old', 12, .11, top='roof') for q in (-1, 1)]; s.pop()
    s.box(0, .05, .03, W - .45, W - .45, .02, 'pave'); s.push(0, .22, .05)  # the palace: a tall gate block, a court of honour with an open hall, long vaulted rooms each side
    s.box(0, -.72, 0, 1.5, .5, .72, 'brick', .99, top='roof'); s.rows(0, -.72, .72, 1.48, .49, .05, 'brick2', mw=.07, mt=.04, steps=2); niches(s, -.73, .73, -.97, .02, 7, .3, 'shade', 'brick2'); niches(s, -.73, .73, -.97, .4, 9, .22, 'shade', 'brick2')
    for q in (-1, 1):
        s.box(q * .58, .12, 0, .36, 1.2, .34, 'brick', top='roof'); [s.turn(q * .58, -.36 + k * .16, .33, [(.155, 0), (.13, .05), (.07, .09), (.004, .1)], 'old', 12) for k in range(7)]
    s.box(0, .66, 0, .8, .4, .6, 'brick2', top='roof'); niche(s, 0, .455, .0, .32, .5, 'shade', 'turq'); [niche(s, q * .28, .455, 0, .13, .3, 'shade', 'plaster2') for q in (-1, 1)]; s.box(0, .12, .0, .74, .66, .01, 'white'); s.pop()
    s.push(-.98, .1, .05); s.box(0, 0, 0, .32, .7, .22, 'brick', top='roof'); [s.turn(0, -.26 + k * .175, .22, [(.09, 0), (.08, .05), (.04, .08), (.003, .09)], 'old', 12) for k in range(4)]; s.pop()
    for x, y in ((1.02, .7), (1.05, -.6), (-1.0, -.85), (1.0, .1), (-1.95, -1.0), (2.0, -.5)): s.palm(x, y, .04, R.uniform(.45, .6), R, .8, leaves=12)
    people(s, R, 9, -.6, .6, -2.0, -1.65, .05, .95); return s

@model(1024)
def urziggurat():  # the ziggurat of Ur (about 2100 BC): 64 by 46 m, three great stairs of a hundred steps that meet at one gate
    s = Shape(); R = random.Random(21); ground(s, 3.1, 'tell', .95, n=40); W, D, H = 3.1, 2.2, 1.05; s.box(0, -.1, .02, 4.4, 4.0, .05, 'pave', .985)
    ribbed(s, 0, .35, .07, W, D, H, 'brick', .93, 13, top='pave', proud=.06); s.box(0, .35, .07 + H - .03, W * .93 + .06, D * .93 + .06, .05, 'brick2', top='pave')
    ribbed(s, .0, .42, .09 + H, 1.95, 1.35, .52, 'old', .94, 9, top='pave'); s.box(0, .42, .09 + H + .5, 1.9, 1.3, .035, 'brick2', top='pave'); s.box(0, .5, .12 + H + .52, .86, .66, .4, 'cobalt', .97, top='roof'); s.rows(0, .5, .52 + H + .12, .84, .64, .08, 'cobalt', mw=.09, mt=.045, cap='gold'); niche(s, 0, .5 - .335, .64 + H, .18, .28, 'dark', 'gold')
    [s.box((k - 2) * .17, .5 - .335, .64 + H, .06, .03, .38, 'cobalt') for k in (0, 4)]
    y = .35 - D / 2; L = 1.55; flight(s, 0, y - L, .07, .46, L + .03, H, 'pave', 22, rail='brick2')
    for q in (-1, 1): s.push(q * (W / 2 + .02), y - .24, .07, q * pi / 2); flight(s, 0, 0, 0, .4, W / 2 - .34, H, 'pave', 20, rail='brick2'); s.pop()
    s.push(0, y - .1, .07 + H - .02); [s.box(a * .25, b * .2, 0, .12, .12, .34, 'brick2') for a in (-1, 1) for b in (-1, 1)]; s.box(0, 0, .34, .66, .56, .05, 'brick2'); onion(s, 0, 0, .37, .2, .16, 'plaster2', 16, .2, 'brick2', False); s.pop(); [s.box(q * .46, y - .24, .07, .34, .44, H * .98, 'brick', .97, top='pave') for q in (-1, 1)]
    for q in (-1, 1): flight(s, q * .3, .35 - D / 2 * .93 + .0, .07 + H, .2, .42, .5, 'pave', 9)
    for x0, y0, x1, y1 in ((-2.2, -2.1, -.4, -2.1), (.4, -2.1, 2.2, -2.1), (2.2, -2.1, 2.2, 1.9), (-2.2, 1.9, -2.2, -2.1), (2.2, 1.9, -2.2, 1.9)): L2 = math.hypot(x1 - x0, y1 - y0); s.push((x0 + x1) / 2, (y0 + y1) / 2, .05, math.atan2(y1 - y0, x1 - x0)); s.box(0, 0, 0, L2 + .1, .15, .26 + .004 * (y0 == y1), 'ruin', .98); [s.box((i + .5) / 9 * L2 - L2 / 2, -.08, 0, L2 / 20, .03, .26, 'brick') for i in range(9)]; s.pop()
    [ribbed(s, x, yy, .06, .75, .5, .32, 'ruin', .98, 5, top='roof') for x, yy in ((-1.6, 1.45),)]; people(s, R, 8, -1.2, 1.2, -1.95, -1.6, .08, 1); people(s, R, 5, -.15, .15, -1.5, -1.3, .15, .9)
    for x, yy in ((-2.6, -1.3), (2.65, -1.5), (2.55, .6), (-2.65, .7)): s.palm(x, yy, .02, R.uniform(.5, .7), R, .9, leaves=12)
    return s

@model(1024)
def uruk():  # Uruk about 3200 BC: the White Temple on its terrace, a hall of coloured clay cones, and the first big city around them
    s = Shape(); R = random.Random(27); ground(s, 2.7, 'tell', .92, n=40); s.push(-.55, .45, .03); s.box(0, 0, 0, 2.0, 1.7, .78, 'plaster3', .8, top='pave')
    for g, (L, e) in enumerate(((2.0, 1.7), (1.7, 2.0), (2.0, 1.7), (1.7, 2.0))):
        s.push(turn=g * pi / 2); m = 13; [s.poly([(x - .035, -e / 2 - .012, 0), (x + .035, -e / 2 - .012, 0), (x * .8 + .03, -e / 2 * .8 - .012, .78), (x * .8 - .03, -e / 2 * .8 - .012, .78)], 'plaster') for x in [(i + .5) / m * L * .96 - L * .48 for i in range(m)]]; s.pop()
    s.box(0, .02, .78, 1.12, .84, .05, 'white', top='white'); s.box(0, .02, .82, 1.02, .74, .4, 'white', .99, top='roof'); [[s.push(0, .02, .82, g * pi / 2), [s.box((i + .5) / m * L - L / 2, -e / 2 - .012, 0, L / m * .5, .03, .395, 'white') for i in range(m)], s.pop()] for g, (L, e, m) in enumerate(((1.02, .74, 9), (.74, 1.02, 7), (1.02, .74, 9), (.74, 1.02, 7)))]
    s.box(0, .02, 1.12, .3, .76, .22, 'white', top='roof'); niche(s, 0, -.37, .82, .12, .24, 'dark'); s.pop(); flight(s, -.2, -1.35, .04, .32, .98, .79, 'plaster2', 16, rail='white')
    # the pillared hall of Eanna: round columns covered in red, white and black cones
    s.push(1.35, -.1, .04); s.box(0, 0, 0, 1.15, 1.5, .16, 'brick2', top='pave'); kit.PAINT.setdefault('cones', ('weave', '#c8563a', '#efe2c4', 42)); kit.PAINT.setdefault('cones2', ('weave', '#efe2c4', '#2f2a27', 42)); s.box(0, .5, .16, 1.0, .36, .5, 'plaster2', top='roof')
    for i in range(4):
        for j in range(2): s.cyl(-.39 + i * .26, -.5 + j * .36, .16, .085, .42, ('cones', 'cones2')[(i + j) % 2], 16, cap=False)
    s.box(0, -.32, .58, 1.04, .62, .06, 'reed', top='reed'); s.rows(0, .5, .66, .98, .34, .05, 'plaster2', mw=.07, mt=.04); niches(s, -.48, .48, .32, .16, 5, .3, 'shade', 'cones'); s.pop()
    for x, y, t in ((-1.9, -.75, .1), (-1.45, -1.15, -.05), (-2.05, .2, 1.5), (-.95, -1.5, .1), (.45, -1.45, 0), (.95, -1.6, .08), (1.5, -1.35, -.1), (.5, 1.75, .1), (1.2, 1.45, -.1), (-.3, 1.85, 0), (2.05, 1.05, 1.5)): plain(s, x, y, .035, R.uniform(.34, .44), R.uniform(.28, .34), R.uniform(.2, .27), R, t, R.choice(['plaster', 'plaster3']))
    for x, y in ((-2.3, -.3), (2.2, -.9), (2.35, .4), (-1.1, -1.9), (0, -1.85)): s.palm(x, y, .02, R.uniform(.5, .7), R, .85, leaves=12)
    people(s, R, 12, -.6, .9, -1.9, -1.1, .05, 1); s.jars(.75, -1.1, .05, 6, R); return s

@model(768)
def hadba():  # Mosul: the leaning brick minaret of the Nuri mosque, called the Hunchback (1172, fallen 2017, raised again brick by brick)
    s = Shape(); R = random.Random(31); ground(s, 1.7, 'earth', .85, n=32); s.box(0, 0, .03, 2.5, 1.7, .05, 'pave', .99); s.push(-.72, -.1, .08); s.box(0, 0, 0, .58, .58, .72, 'brick', .97, top='brick2'); [[s.push(turn=g * pi / 2), niches(s, -.26, .26, -.288, .1, 2, .42, 'old', 'turq'), s.pop()] for g in range(4)]; s.box(0, 0, .72, .6, .6, .04, 'brick2'); s.push(0, 0, .76).tilt(.055, 'Y'); n = 20
    P = [(.235, 0)] + [(.235 - .012 * i + (.012 if i % 2 else 0), .2 * i) for i in range(1, 9)]
    for i in range(8): r = .235 - .009 * i; s.cyl(0, 0, i * .2, r, .16, 'brick', n, r - .007, cap=False); s.cyl(0, 0, i * .2 + .155, r + .008, .05, ('turq2', 'brick2')[i % 2], n)
    for i in range(3): s.cyl(0, 0, 1.6 + i * .035, .175 + i * .035, .036, 'brick2', n, .2 + i * .035)
    s.cyl(0, 0, 1.705, .27, .08, 'brick', n, cap=False); s.cyl(0, 0, 1.71, .25, .01, 'pave', n); s.cyl(0, 0, 1.71, .125, .24, 'brick2', 12); s.turn(0, 0, 1.95, [(.14, 0), (.145, .03), (.12, .1), (.06, .15), (.004, .17)], 'white', 14); s.turn(0, 0, 2.11, [(.012, 0), (.022, .025), (.004, .1)], 'gold', 6); s.pop(); s.pop()
    s.push(.42, .3, .08); s.box(0, 0, 0, 1.35, .75, .4, 'marble', .995, top='roof'); niches(s, -.64, .64, -.375, .02, 7, .3, 'shade', 'lime2'); s.box(0, 0, .4, 1.36, .76, .03, 'lime2', top='roof'); s.cyl(0, 0, .42, .26, .1, 'brick2', 8, a0=pi / 8, sm=False); s.turn(0, 0, .52, [(.25, 0), (.255, .06), (.2, .2), (.1, .36), (.004, .5)], 'lime2', 16); s.turn(0, 0, 1.0, [(.012, 0), (.024, .03), (.004, .12)], 'gold', 6); s.pop()
    s.box(.2, -.8, .08, 2.0, .08, .2, 'brick'); niches(s, -.75, 1.15, -.84, .09, 14, .14, 'shade', 'brick2'); [plain(s, x, y, .04, .34, .3, .3, R, t, 'brick') for x, y, t in ((1.45, -.5, .05), (1.5, .1, -.1), (-1.4, .55, .1), (-1.45, -.5, 0))]; people(s, R, 8, -.3, 1.0, -.7, -.2, .09, 1); oak(s, 1.05, -.45, .08, .42, R); oak(s, -.2, .95, .03, .5, R); return s

@model(1024)
def hilltown():  # a Kurdish hill town such as Akre or Palangan: stone houses so steep that each roof is the yard of the house above
    s = Shape(); R = random.Random(35); n = 26; m = 12; hz = lambda x, y: .02 + 1.25 * max(0, min(1, (y + .85) / 1.75)) ** 1.05 * (1 - .28 * (x / 1.9) ** 2) * (1 + .06 * math.sin(x * 4 + y * 3))
    P = [];
    for j in range(m + 1):
        for i in range(n + 1): x = (i / n - .5) * 4.0; y = -1.15 + 2.7 * j / m; e = max(0, abs(i / n - .5) * 2 - .82) / .18; b = max(0, (j / m - .8) / .2); P.append((x, y, hz(x, y) * (1 - e ** 2) * (1 - b ** 1.6) - .02 + R.uniform(-.012, .012)))
    s.mesh(P, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], 'grass')
    for r in range(6):  # six streets of houses, one above the other
        y = -.72 + r * .24; k = 8 - abs(r - 2) // 2
        for i in range(k):
            x = (i - (k - 1) / 2) * .36 + R.uniform(-.05, .05) + (r % 2) * .12
            if R.random() < .07: continue
            hut(s, x, y, hz(x, y - .12) - .06, R.uniform(.28, .35), .24, R.uniform(.24, .31), R, R.uniform(-.06, .06), R.choice(['field stone', 'field stone2', 'field stone2', 'lime']))
    z = hz(1.45, .62); s.push(-1.2, .72, hz(-1.2, .72) - .05); s.box(0, 0, 0, .36, .3, .26, 'field stone2', top='turf roof'); onion(s, 0, 0, .26, .13, .15, 'turq', 16); minaret_(s, .27, -.05, 0, .038, .62, 'turq'); s.pop()
    for k in range(16):  # crags along the crest
        x = R.uniform(-1.5, 1.5); y = R.uniform(.78, 1.05); a = R.uniform(0, T); q = R.uniform(.09, .2); s.cyl(x, y, hz(x, y) * .92, q, q * R.uniform(1.0, 2.2), 'rock', 6, q * .35, a0=a, sm=False)
    for k in range(22): x, y = R.uniform(-1.8, 1.8), R.choice([R.uniform(-1.05, -.88), R.uniform(-.6, .8)]); x = x if y < -.8 else math.copysign(R.uniform(1.45, 1.75), x); oak(s, x, y, max(0, hz(x, y) * (1 - (max(0, abs(x) / 2 - .82) / .18) ** 2) - .03), R.uniform(.2, .34), R)
    people(s, R, 5, -1, 1, -1.02, -.9, .03, .9); return s

@model(768)
def zakho():  # the Delal bridge at Zakho: a long stone bridge over the Khabur, one great arch in the middle and small ones beside it
    s = Shape(); R = random.Random(38); L = 3.4; N = 34; deck = lambda x: .2 + .55 * max(0, 1 - (abs(x) / 1.55) ** 1.5); A = [(0, .52, .13), (-.86, .2, .1), (.88, .2, .1), (-1.32, .1, .06), (1.34, .1, .06)]
    under = lambda x: max([0] + [b + r * (1 - ((x - c) / r) ** 2) ** .5 for c, r, b in A if abs(x - c) < r])
    X = sorted(set([-L / 2 + L * i / N for i in range(N + 1)] + [c + r * math.cos(pi * k / 12) for c, r, b in A for k in range(13)]))
    for a, b in zip(X, X[1:]):
        m = (a + b) / 2; ua, ub = (under(a + 1e-6), under(b - 1e-6)); d0, d1 = deck(a), deck(b)
        for y, f in ((-.17, 1), (.17, -1)):
            p = [(a, y, ua - .02), (b, y, ub - .02), (b, y, d1 + .07), (a, y, d0 + .07)]; s.poly(p if f > 0 else p[::-1], 'lime')
        s.poly([(a, -.13, d0), (b, -.13, d1), (b, .13, d1), (a, .13, d0)], 'pave'); s.poly([(a, .17, ua - .02), (b, .17, ub - .02), (b, -.17, ub - .02), (a, -.17, ua - .02)], 'lime2') if under(m) else None
        for y0, y1 in ((-.17, -.13), (.13, .17)): s.poly([(a, y0, d0 + .07), (b, y0, d1 + .07), (b, y1, d1 + .07), (a, y1, d0 + .07)], 'lime2')
    for c, r, b in A[:3]:
        for k in range(12): a0, a1 = pi * k / 12, pi * (k + 1) / 12; f = lambda q, t: (c - q * math.cos(t), -.178, b + q * math.sin(t) - .02); s.poly([f(r, a0), f(r, a1), f(r + .05, a1), f(r + .05, a0)][::-1], 'slab')
    for x in (-.6, .6): s.cyl(x, -.2, -.02, .1, .2, 'lime2', 8, .06)
    ground(s, 1.98, 'grass', .6, n=40, h=.012); s.poly([(1.08 * math.cos(T * i / 40) * (1 + .03 * math.sin(i * 2.3)), 1.08 * math.sin(T * i / 40), .045) for i in range(40)], 'river')
    for k in range(64):
        a = T * k / 64 + R.uniform(-.04, .04); r = R.uniform(.04, .1); s.turn(1.12 * math.cos(a) * R.uniform(.98, 1.05), 1.12 * math.sin(a) * R.uniform(.98, 1.05), 0, [(r, -.03), (r * .85, r * .45), (r * .35, r * .75), (.004, r * .8)], 'rock', 6, sm=False)
    [oak(s, q * R.uniform(1.4, 1.75), y, .02, R.uniform(.32, .5), R) for q in (-1, 1) for y in (-.55, .5, .78)]
    hut(s, 1.55, -.5, .06, .34, .26, .24, R, -.1); hut(s, -1.6, .5, .06, .34, .26, .24, R, .1); [s.person(x, R.uniform(-.06, .06), deck(x) + .01, R, .9) for x in (-.7, -.3, .15, .5, .9)]; return s

@model(768)
def gurgur():  # Baba Gurgur near Kirkuk, where gas has burned out of the ground for thousands of years, beside the wells drilled in 1927
    s = Shape(); R = random.Random(42); ground(s, 1.75, 'tell', .85, n=34); s.turn(-.45, -.3, .03, [(.72, .015), (.6, .05), (.5, .035), (.01, .02)], 'scorch', 24)
    for k in range(26):
        a, r = R.uniform(0, T), .42 * R.random() ** .5; x, y = -.45 + r * math.cos(a), -.3 + r * .8 * math.sin(a); h = R.uniform(.09, .26) * (1.25 - r); s.turn(x, y, .045, [(.004, 0), (h * .2, h * .16), (h * .15, h * .45), (h * .05, h * .8), (.002, h)], 'fire', 6)
        if k % 2: q = R.uniform(.03, .06); s.turn(x + .05, y - .03, .03, [(q, 0), (q * .8, q * .6), (.004, q * .8)], 'tar', 6, sm=False)
    s.push(.72, .3, .03); H = 1.35  # an old timber and iron derrick over its well
    leg = lambda q, z: (q[0] * (.24 - .19 * z / H), q[1] * (.24 - .19 * z / H), z)
    for q in ((-1, -1), (1, -1), (1, 1), (-1, 1)): s.tube([leg(q, 0), leg(q, H)], .017, 'iron', 5)
    for i in range(6):
        z0, z1 = i * H / 6, (i + 1) * H / 6; Q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
        for a, b in zip(Q, Q[1:] + Q[:1]): s.tube([leg(a, z1), leg(b, z1)], .009, 'iron', 4); s.tube([leg(a, z0), leg(b, z1)], .007, 'rust', 4); s.tube([leg(b, z0), leg(a, z1)], .007, 'rust', 4)
    s.box(0, 0, H, .16, .16, .05, 'iron'); s.box(0, 0, 0, .62, .62, .05, 'wood'); s.tube([(0, 0, .05), (0, 0, H)], .012, 'rust', 6); s.pop()
    for x, y, r in ((-.75, .68, .24), (-.18, .78, .24), (1.32, -.2, .18)): s.cyl(x, y, .03, r, .27, 'tank', 22); s.turn(x, y, .3, [(r, 0), (r * .5, .035), (.004, .045)], 'tank', 22); s.cyl(x, y, .27, r + .012, .02, 'iron', 22, cap=False); [s.box(x + r * math.cos(-1.2) - .0, y + r * math.sin(-1.2) - .01, .03 + k * .04, .06, .012, .01, 'iron') for k in range(6)]
    s.tube([(.72, .0, .09), (.72, -.62, .09), (.3, -.95, .09), (-.3, -1.05, .09)], .022, 'rust', 6); s.tube([(.45, .4, .09), (.1, .5, .09), (-.18, .56, .09)], .022, 'rust', 6); [s.box(x, y, .03, .03, .06, .05, 'wood') for x, y in ((.72, -.3), (.55, -.76), (0, -1.0), (.2, .47))]
    plain(s, 1.1, -.68, .03, .42, .3, .24, R, -.15, 'plaster2'); people(s, R, 6, .1, 1.0, -.9, -.4, .05, 1); return s

@model(512)
def oil():  # an oil works, for wherever the land gives oil: tanks, pipes and a flare
    s = Shape(); R = random.Random(45); ground(s, 1.05, 'tell', .85)
    for x, y, r, h in ((-.5, .35, .23, .3), (.02, .45, .23, .3), (-.62, -.18, .15, .22)): s.cyl(x, y, .03, r, h, 'tank', 22); s.turn(x, y, .03 + h, [(r, 0), (r * .5, .03), (.004, .04)], 'tank', 22); s.cyl(x, y, h * .97, r + .01, .018, 'iron', 22, cap=False); s.cyl(x, y, .03, r + .012, .025, 'iron', 22)
    s.tube([(.55, .2, .03), (.55, .2, .95)], .022, 'iron', 8); [s.tube([(.55 + a * .2, .2 + b * .2, .03), (.55, .2, .55)], .006, 'iron', 4) for a, b in ((-1, -1), (1, -1), (0, 1))]; s.turn(.55, .2, .95, [(.01, 0), (.05, .05), (.04, .13), (.012, .22), (.002, .28)], 'fire', 8)
    s.push(.3, -.3, .03); [s.box(a * .14, b * .09, 0, .02, .02, .3, 'iron') for a in (-1, 1) for b in (-1, 1)]; s.box(0, 0, .3, .34, .24, .02, 'iron'); [s.cyl(-.09 + i * .09, 0, .32, .035, .24 + .08 * (i == 1), 'tank', 10) for i in range(3)]; s.pop()
    for a, b in (((-.27, .3, .1), (.3, -.18, .1)), ((-.47, -.2, .1), (.16, -.32, .1)), ((.44, -.24, .1), (.55, .2, .1)), ((-.7, .12, .07), (-.62, -.03, .07))): s.tube([a, b], .017, 'rust', 6)
    plain(s, -.05, -.55, .03, .32, .22, .19, R, .05, 'plaster2'); people(s, R, 4, -.5, .6, -.7, -.45, .04, 1); s.palm(.85, -.45, .02, .5, R, .75, leaves=11); return s

@model(768)
def wasit():  # the gate of Wasit, beside the old bed of the Tigris: a tall brick portal between two broken towers (13th century), and grain by the river
    s = Shape(); R = random.Random(48); ground(s, 1.8, 'earth', .85, n=34); s.box(.0, -.1, .03, 2.2, 1.7, .03, 'pave', .98); s.push(-.35, .15, .06)
    s.wall(-.42, .42, 0, 1.18, -.16, .34, 'brick', [(0, .2, .5, .3)], inner='old'); niche(s, 0, -.164, 0, .66, 1.08, 'brick2', 'turq'); niche(s, 0, -.17, 0, .46, .9, 'shade', 'brick'); s.box(0, 0, 1.18, .9, .4, .05, 'brick2'); s.merlons((-.42, -.14, 0), (.42, -.14, 0), 1.23, .08, .07, .05, 'brick2')
    for q in (-1, 1):
        s.cyl(q * .52, .0, 0, .19, .5, 'brick', 8, .185, a0=pi / 8, sm=False); s.cyl(q * .52, 0, .5, .16, .72 if q < 0 else .52, 'brick', 18, .15, top='roof'); [s.cyl(q * .52, 0, .5 + k * .16, .168, .05, 'turq2' if k % 2 else 'brick2', 18, cap=False) for k in range(4 if q < 0 else 3)]
        s.box(q * 1.02, .02, 0, .7, .24, .42, 'old', top='roof'); niches(s, q * 1.02 - .33, q * 1.02 + .33, -.1, .02, 3, .32, 'shade', 'brick2'); s.box(q * 1.02, .02, .42, .7, .24, .03, 'brick2', top='roof')
    s.pop(); [s.turn(x, y, .05, [(.17, 0), (.2, .12), (.18, .28), (.1, .42), (.005, .48)], 'plaster2', 16) for x, y in ((1.05, .55), (1.38, .3), (1.38, .75))]; [niche(s, x, y - .195, .08, .07, .13, 'teak') for x, y in ((1.05, .55), (1.38, .3))]
    for i in range(9): x, y = .75 + (i % 3) * .19, -.55 - (i // 3) * .17; s.turn(x, y, .05, [(.055, 0), (.075, .05), (.05, .1), (.075, .15), (.004, .17)], 'wheat', 8)
    s.box(-.95, -.75, .05, .5, .34, .03, 'wheat'); people(s, R, 9, -1.1, .5, -.85, -.3, .06, 1); [s.palm(x, y, .03, R.uniform(.5, .75), R, .9, leaves=12) for x, y in ((-1.5, .3), (-1.35, -.5), (.45, .95), (-.6, 1.1), (1.55, -.6))]; return s

@model(1024)
def mudhif():  # a mudhif: the great guest house of the marsh people, all of reed. Bundled columns bent into arches, matting between, lattice at each end
    s = Shape(); R = random.Random(52); ground(s, 1.75, 'grass', .85, n=36, h=.05); W, H, L, N = .52, .78, 2.1, 9; ax = 0; n = 14; prof = lambda k: [(W * k * math.cos(pi * i / n), H * k * math.sin(pi * i / n) ** .82) for i in range(n + 1)]
    s.push(0, .1, .05, .22); P = prof(1); 
    for a, b in zip(P, P[1:]): s.poly([(a[0], -L / 2, a[1]), (a[0], L / 2, a[1]), (b[0], L / 2, b[1]), (b[0], -L / 2, b[1])][::-1], 'reed', smooth=True)
    for j in range(N): y = -L / 2 + L * j / (N - 1); s.tube([(a, y, b) for a, b in prof(1.03)], .043, 'reed bound', 8)
    for z in (.18, .36, .54, .7): c = math.asin((z / H / 1.03) ** (1 / .82)); [s.tube([(q * W * 1.045 * math.cos(c), -L / 2, z), (q * W * 1.045 * math.cos(c), L / 2, z)], .011, 'reed bound', 5) for q in (-1, 1)]
    for f in (-1, 1):
        y = f * L / 2; Q = [(a, y - .0, b) for a, b in P]; s.poly(Q if f < 0 else Q[::-1], 'lattice'); [s.tube([(x, y + f * .02, 0), (x, y + f * .02, h)], .05, 'reed bound', 8, .036, ends=True) for x, h in ((-.3, .98), (-.13, 1.12), (.13, 1.12), (.3, .98))]; s.box(0, y + f * .012, 0, .18, .02, .32, 'dark'); s.box(0, y + f * .02, .32, .24, .03, .02, 'reed bound')
        for z in (.36, .5, .62): s.tube([(-W * .8, y + f * .015, z), (W * .8, y + f * .015, z)], .012, 'reed bound', 5) if z < .6 else None
    s.pop()
    for x, y, t in ((1.12, .5, .5), (-1.15, -.35, -.3), (1.05, -.5, -.2)):  # smaller reed houses
        s.push(x, y, .05, t); Q = [(.2 * math.cos(pi * i / 8), .3 * math.sin(pi * i / 8) ** .85) for i in range(9)]; [s.poly([(a[0], -.3, a[1]), (a[0], .3, a[1]), (b[0], .3, b[1]), (b[0], -.3, b[1])][::-1], 'reed', smooth=True) for a, b in zip(Q, Q[1:])]; [s.tube([(a * 1.03, y2, b * 1.03) for a, b in Q], .02, 'reed bound', 6) for y2 in (-.3, 0, .3)]; s.poly([(a, -.3, b) for a, b in Q], 'lattice'); s.poly([(a, .3, b) for a, b in Q[::-1]], 'lattice'); s.box(0, -.31, 0, .1, .02, .2, 'dark'); s.pop()
    for x, y, t in ((.3, -1.32, .1), (-.55, -1.36, -.1), (-1.6, .35, 1.4)): boat(s, x, y, .02, .62, R, t, mat='tar')
    people(s, R, 8, -.5, .7, -1.18, -.95, .05, 1.05); [s.turn(-.9 + k * .13, .85 + (k % 2) * .1, .03, [(.05, 0), (.045, .2), (.075, .34), (.004, .36)], 'reed', 7) for k in range(6)]; s.palm(1.45, .1, .02, .7, R, .9, leaves=13); s.palm(-1.35, .75, .02, .8, R, .95, leaves=13); return s

@model(1024)
def basra():  # old Basra: merchants' houses leaning their carved timber balconies over a canal, with slender balam boats below
    s = Shape(); R = random.Random(55); ground(s, 2.1, 'earth', .85, n=38); s.box(0, -.28, .0, 3.4, .56, .068, 'river', skip='b'); [s.box(0, y, .0, 3.4, .06, .105, 'brick2') for y in (-.02, -.55)]; s.box(0, .11, .03, 3.4, .24, .07, 'pave'); s.box(0, -.72, .03, 3.4, .3, .07, 'pave')
    def tall(x, y, w, d, h, turn=0, m='brick'):
        s.push(x, y, .1, turn); s.box(0, 0, 0, w, d, h, m, .995, top='roof'); s.box(0, 0, h, w + .03, d + .03, .035, 'brick2', top='roof'); [s.box(q * (w / 2 - .03), 0, h + .035, .025, d, .05, 'brick2') for q in (-1, 1)]; s.box(0, -d / 2 + .02, h + .035, w, .025, .05, 'brick2'); niche(s, 0, -d / 2, 0, .13, .25, 'teak2', 'turq'); [niche(s, q * w * .32, -d / 2, .03, .09, .18, 'pane', 'plaster2') for q in (-1, 1)]
        bay(s, 0, -d / 2, h * .46, w * .9, h * .42); [bay(s, q * w / 2, 0, h * .48, d * .5, h * .36, q * pi / 2) for q in (-1, 1)]; s.box(w * .15, d * .15, h + .03, w * .4, d * .4, .2, 'plaster2', top='roof'); s.pop()
    for i, (x, w, h, m) in enumerate(((-1.35, .56, .68, 'brick'), (-.72, .6, .78, 'plaster2'), (-.08, .56, .66, 'brick2'), (.56, .6, .8, 'brick'), (1.24, .62, .7, 'plaster2'))): tall(x, .5, w, .5, h, 0, m)
    for x, w, h, m in ((-1.45, .4, .2, 'brick2'), (1.5, .4, .22, 'plaster2')): plain(s, x, -1.05, .05, w, .32, h, R, R.uniform(-.08, .08), m)
    n = 12; B = [(-.62 + .5 * -math.cos(pi * i / n), .1 + .24 * math.sin(pi * i / n)) for i in range(n + 1)]  # a small humped bridge
    for a, b in zip(B, B[1:]): pass
    s.push(-.45, -.28, 0, pi / 2); [s.poly([(u0, -.12, z0), (u1, -.12, z1), (u1, .12, z1), (u0, .12, z0)], 'pave') for (u0, z0), (u1, z1) in zip(*[[( -.42 + .84 * i / 10, .1 + .17 * math.sin(pi * i / 10)) for i in r] for r in (range(10), range(1, 11))])]
    for y in (-.12, .12):
        for i in range(10):
            f = lambda i: (-.42 + .84 * i / 10); a, b = f(i), f(i + 1); za, zb = .1 + .17 * math.sin(pi * i / 10), .1 + .17 * math.sin(pi * (i + 1) / 10); u = lambda x: .2 * max(0, 1 - (x / .26) ** 2) ** .5; q = [(a, y, u(a)), (b, y, u(b)), (b, y, zb + .06), (a, y, za + .06)]; s.poly(q if y < 0 else q[::-1], 'brick2'); s.poly(q[::-1] if y < 0 else q, 'brick2')
    s.pop(); [boat(s, x, y, .055, .7, R, t, mat='teak') for x, y, t in ((.35, -.3, .05), (1.2, -.22, -.05), (-1.15, -.3, .04))]; people(s, R, 9, -1.5, 1.5, .02, .16, .1, 1); people(s, R, 6, -1.5, 1.5, -.8, -.66, .1, 1)
    for x, y in ((-1.75, .2), (1.78, .2), (-.95, -.98), (1.02, -1.0), (-.4, 1.15), (.9, 1.2), (-1.1, 1.1)): s.palm(x, y, .05, R.uniform(.75, 1.05), R, 1.0, leaves=14)
    return s

# ---------------------------------------------------------------- the pieces every town is made of
@model(512)
def house():
    s = Shape(); R = random.Random(61); ground(s, .62, 'earth', .85); court(s, -.06, .06, .04, .74, .62, .38, R, 0, 'brick', 'bay'); s.palm(.48, -.2, .03, .68, R, .85, leaves=13); s.box(-.42, -.36, .04, .1, .1, .09, 'plaster3', .8); s.jars(.28, -.36, .04, 3, R); return s
@model(512)
def house2():
    s = Shape(); R = random.Random(64); ground(s, .6, 'earth', .85); plain(s, -.18, .1, .04, .42, .44, .44, R, 0, 'brick2', True); plain(s, .27, .04, .04, .36, .42, .3, R, 0, 'plaster'); s.box(.05, -.32, .04, .7, .03, .11, 'brick2'); s.palm(-.48, -.22, .03, .56, R, .78, leaves=12); s.palm(.45, -.3, .03, .42, R, .62, leaves=11); return s
@model(512)
def hillhouse():
    s = Shape(); R = random.Random(66); ground(s, .6, 'grass', .85); hut(s, -.1, .12, .04, .58, .38, .32, R); hut(s, .3, -.08, .04, .32, .3, .22, R, .06, 'field stone2'); oak(s, -.44, -.2, .03, .5, R); [s.turn(.1 + k * .1, -.36, .03, [(.05, 0), (.06, .05), (.004, .1)], 'wheat', 7) for k in range(3)]; s.box(-.2, -.34, .03, .36, .04, .08, 'field stone'); return s
@model(768)
def hillvillage():
    s = Shape(); R = random.Random(68); ground(s, 1.15, 'grass', .85, h=.05)
    for x, y, t in ((-.6, .42, .15), (-.12, .55, 0), (.42, .45, -.12), (.78, .05, -.5), (-.82, -.05, .5), (-.4, -.38, .1), (.15, -.42, -.05), (.58, -.45, -.2)): hut(s, x, y, .045, R.uniform(.36, .46), R.uniform(.3, .36), R.uniform(.24, .34), R, t, R.choice(['field stone', 'field stone2', 'lime']))
    for x, y in ((-1.0, .35), (1.0, -.25), (.1, .85), (-.75, -.7), (.95, .5), (.2, .08), (-.3, .1)): oak(s, x, y, .03, R.uniform(.36, .52), R)
    people(s, R, 5, -.3, .4, -.15, .2, .045, .95); [sheep(s, .35 + R.uniform(-.2, .3), -.78 + R.uniform(-.06, .06), .04, R, 1.05) for _ in range(6)]; return s
@model(768)
def village():
    s = Shape(); R = random.Random(71); ground(s, 1.15, 'earth', .85)
    for x, y, w, d, h, t, m in ((-.6, .42, .44, .36, .28, .15, 'plaster'), (-.1, .55, .46, .34, .3, 0, 'plaster2'), (.42, .45, .42, .36, .36, -.1, 'brick'), (.75, .02, .36, .38, .27, -.4, 'plaster'), (-.82, -.05, .36, .34, .26, .35, 'plaster3'), (-.4, -.42, .42, .32, .28, .08, 'plaster2'), (.22, -.48, .44, .34, .26, -.1, 'plaster')): plain(s, x, y, .045, w, d, h, R, t, m)
    s.push(.62, -.52, .045); s.box(0, 0, 0, .24, .24, .18, 'brick2', top='roof'); onion(s, 0, 0, .18, .1, .13, 'turq', 16); s.pop(); s.turn(0, .02, .04, [(.1, 0), (.1, .08), (.075, .08), (.075, .02)], 'brick2', 12, sm=False); s.cyl(0, .02, .05, .075, .02, 'river', 12)
    for x, y in ((-.98, .3), (1.0, -.25), (.12, .85), (-.68, -.72), (.95, .42), (-.35, .85), (.28, .12)): s.palm(x, y, .03, R.uniform(.5, .78), R, .88, leaves=12)
    people(s, R, 5, -.35, .3, -.2, .2, .045, .95); return s
@model(1024)
def town():  # a quarter of old Baghdad: court houses with timber bays, a domed bazaar street, and a mosque with one minaret
    s = Shape(); R = random.Random(74); ground(s, 1.5, 'earth', .92, n=36)
    for x, y, w, d, h, t in ((-1.0, .55, .56, .5, .38, .1), (-.4, .86, .54, .46, .42, -.04), (.95, .62, .52, .48, .4, -.08), (-1.08, -.05, .48, .5, .34, .03), (1.12, -.05, .46, .5, .38, -.03), (-.9, -.62, .52, .46, .36, -.08), (.95, -.66, .5, .44, .36, .1)): court(s, x, y, .045, w, d, h, R, t, R.choice(['brick', 'brick2', 'plaster2']), 'bay')
    s.push(.28, .52, .045); s.box(0, 0, 0, .72, .56, .32, 'brick', .995, top='roof'); s.box(0, 0, .32, .74, .58, .03, 'brick2', top='roof'); niches(s, -.34, -.14, -.28, .02, 2, .22, 'shade', 'turq'); niches(s, .14, .34, -.28, .02, 2, .22, 'shade', 'turq'); s.box(0, -.28, 0, .26, .06, .4, 'brick2'); niche(s, 0, -.31, 0, .17, .33, 'shade', 'cobalt'); s.cyl(0, .02, .34, .23, .07, 'brick2', 8, a0=pi / 8, sm=False); onion(s, 0, .02, .39, .205, .28, 'turq', 24); minaret_(s, .43, -.2, 0, .052, .98, 'turq'); s.pop()
    s.push(0, -.42, .045); s.box(0, 0, 0, 1.12, .3, .2, 'brick2', top='roof'); niches(s, -.54, .54, -.15, 0, 8, .16, 'shade', 'plaster2'); [s.turn(-.48 + k * .16, 0, .2, [(.075, 0), (.07, .035), (.04, .062), (.003, .07)], 'plaster2', 12) for k in range(7)]; s.pop()
    for k in range(5): x = -.44 + k * .22; s.box(x, -.66, .045, .15, .1, .05, 'wood'); s.box(x, -.67, .22, .19, .16, .012, ('awning1', 'awning2')[k % 2]); [s.box(x + a * .085, -.74, .045, .009, .009, .18, 'wood') for a in (-1, 1)]
    for x, y in ((-1.36, .35), (1.42, .3), (-.66, .32), (-1.36, -.42), (1.4, -.42), (-.1, 1.22), (-.5, -1.12), (.45, -1.15), (.66, 1.12)): s.palm(x, y, .03, R.uniform(.5, .85), R, .9, leaves=12)
    people(s, R, 12, -.6, .6, -.92, -.76, .045, .9); return s
@model(768)
def farm():  # wheat in long strips with the reapers in it, sheaves, a threshing floor, a mud house and its palms
    s = Shape(); R = random.Random(77); ground(s, 1.25, 'earth2', .8, h=.035)
    for i, (x, m) in enumerate(((-.98, 'green wheat'), (-.72, 'wheat'), (-.46, 'wheat'), (-.2, 'plough'), (.06, 'wheat'), (.32, 'green wheat'))): s.push(x, -.25, .03); s.box(0, 0, 0, .235, .95 - .12 * abs(i - 2.2) * .5, .06 if m == 'wheat' else .035, m, .98); s.pop()
    plain(s, .72, .42, .03, .46, .36, .28, R, -.06, 'plaster', False); plain(s, .28, .52, .03, .28, .3, .22, R, .05, 'plaster3'); s.cyl(-.42, .55, .03, .27, .03, 'plaster2', 22); s.turn(-.46, .57, .06, [(.12, 0), (.1, .06), (.004, .14)], 'wheat', 12)
    for k in range(9): s.turn(.66 + (k % 3) * .14, -.12 - (k // 3) * .15, .035, [(.042, 0), (.03, .05), (.055, .11), (.004, .13)], 'wheat', 8)
    people(s, R, 5, -.8, .1, -.5, .1, .06, 1.05); [sheep(s, .85 + R.uniform(-.2, .15), -.62 + R.uniform(-.1, .08), .035, R, 1.1, k == 0) for k in range(6)]
    for x, y in ((1.05, .2), (-.9, .5), (.05, .8), (1.0, -.32), (-1.12, .32), (.52, .78)): s.palm(x, y, .02, R.uniform(.55, .82), R, .92, leaves=12)
    return s
@model(1024)
def castle():  # the walled heart of a capital: round brick towers, a tall gate, and a palace with a turquoise dome in its garden
    s = Shape(); R = random.Random(80); ground(s, 1.32, 'earth', .95, n=32); fort(s, 1.9, 1.7, .52, .04, .14, 'brick', 5, .36, .12)
    s.push(0, -.85, .04); s.wall(-.18, .18, 0, .82, -.08, .3, 'brick2', [(0, .1, .3, .13)], inner='shade'); niche(s, 0, -.084, 0, .3, .7, 'turq', 'cobalt'); niche(s, 0, -.09, 0, .2, .45, 'shade', 'gold'); s.rows(0, .07, .82, .36, .3, .055, 'brick2', mw=.07, mt=.04); [s.cyl(q * .24, -.02, 0, .11, .86, 'brick2', 14, .1, top='roof') for q in (-1, 1)]; [s.cyl(q * .24, -.02, .78, .108, .04, 'turq', 14) for q in (-1, 1)]; s.pop()
    s.box(0, .05, .035, 1.6, 1.4, .02, 'pave'); s.push(0, .3, .05); s.box(0, 0, 0, 1.15, .62, .4, 'plaster2', .995, top='roof'); s.rows(0, 0, .4, 1.13, .6, .05, 'brick2', mw=.07, mt=.04); niches(s, -.55, -.2, -.31, .03, 3, .28, 'shade', 'turq'); niches(s, .2, .55, -.31, .03, 3, .28, 'shade', 'turq'); s.box(0, -.3, 0, .36, .1, .6, 'brick2'); niche(s, 0, -.35, 0, .25, .5, 'shade', 'cobalt'); s.box(0, .02, .38, .44, .44, .2, 'brick', top='roof'); niches(s, -.2, .2, -.2, .42, 4, .13, 'pane', 'plaster2'); onion(s, 0, .02, .58, .19, .28, 'turq', 24, .35, 'gold'); s.pop()
    s.box(0, -.32, .055, .16, .5, .012, 'river'); [s.palm(x, y, .05, R.uniform(.42, .58), R, .75, leaves=12) for x, y in ((-.36, -.3), (.36, -.3), (-.66, -.42), (.66, -.42), (-.7, .0), (.7, .0))]; people(s, R, 5, -.15, .15, -1.15, -.95, .045, .95); return s
@model(256)
def stall():
    s = Shape(); R = random.Random(83)
    for x, m in ((-.27, 'awning2'), (.27, 'awning1')):
        [s.box(x + a * .21, b * .16, 0, .02, .02, .33 if b < 0 else .42, 'wood') for a in (-1, 1) for b in (-1, 1)]; Q = [(x - .25, -.24, .32), (x + .25, -.24, .32), (x + .25, .2, .45), (x - .25, .2, .45)]; s.poly(Q, m); s.poly(Q[::-1], m); s.box(x, -.06, 0, .4, .18, .13, 'teak')
        [s.turn(x - .15 + k * .1, -.06, .13, [(.04, 0), (.045, .02), (.02, .05), (.003, .06)], R.choice(['gold', 'dates', 'leaf', 'rust']), 8) for k in range(4)]
    s.jars(0, -.28, 0, 5, R, 1.1); [s.person(x, y, 0, R, 1.6) for x, y in ((-.3, .1), (.3, .1), (.08, -.42))]; s.box(-.46, -.3, 0, .12, .12, .1, 'reed'); return s
@model(768)
def shrine():  # a tomb under a honeycomb cone, as at Zumurrud Khatun in Baghdad and Imam Dur by the Tigris: a dome of small cells stacked nine rows high
    s = Shape(); R = random.Random(86); ground(s, .72, 'earth', .9); s.box(0, .1, .04, 1.05, .9, .03, 'pave'); s.cyl(0, .12, .06, .37, .46, 'brick', 8, .355, a0=pi / 8, sm=False)
    for k in range(8): a = k * pi / 4 - pi / 2; s.push(0, .12, .06, a + pi / 2); niche(s, 0, -.338, .05, .17, .33, 'old' if k else 'shade', 'turq' if k in (0, 1, 7) else 'brick2'); s.pop()
    s.cyl(0, .12, .52, .375, .04, 'brick2', 8, a0=pi / 8, sm=False); z = .56; n = 8
    for i in range(9):  # each row is a ring of little half domes, set over the joints of the row below
        r = .335 * (1 - (i / 9.6) ** 1.25); h = .098 - i * .003; w = 2 * r * math.tan(pi / (n * 2)); s.cyl(0, .12, z, r * .93, h, 'plaster2', 16, r * .85, sm=False)
        for k in range(n * 2 if i < 6 else n): m = n * 2 if i < 6 else n; a = T * (k + (i % 2) * .5) / m; q = r * math.sin(pi / m) * 1.03; s.turn(r * .9 * math.cos(a), .12 + r * .9 * math.sin(a), z, [(q * .9, 0), (q * .97, h * .35), (q * .8, h * .72), (.003, h * 1.1)], 'plaster2', 7)
        z += h * .93
    s.turn(0, .12, z, [(.06, 0), (.055, .05), (.004, .09)], 'plaster2', 10); s.turn(0, .12, z + .08, [(.012, 0), (.026, .03), (.01, .06), (.02, .08), (.003, .15)], 'gold', 7)
    s.push(0, -.24, .06); s.box(0, 0, 0, .4, .26, .3, 'brick2', top='roof'); niche(s, 0, -.13, 0, .17, .25, 'teak', 'turq'); s.pop(); [s.palm(x, y, .03, h, R, .8, leaves=12) for x, y, h in ((.5, -.18, .7), (-.52, .05, .6), (.52, .42, .55))]; people(s, R, 3, -.35, .4, -.52, -.42, .05, 1); return s
@model(512)
def sign():  # a lone brick minaret, with its bands of blue and honeycomb gallery
    s = Shape(); R = random.Random(89); ground(s, .55, 'earth', .9); minaret_(s, 0, .05, .04, .105, 1.75, 'turq'); s.box(.32, .1, .04, .3, .3, .2, 'plaster2', top='roof'); s.box(.32, .1, .24, .31, .31, .02, 'brick2', top='roof'); niche(s, .32, -.05, .04, .09, .15, 'teak'); s.palm(-.34, -.1, .03, .6, R, .8, leaves=12); people(s, R, 2, -.1, .3, -.35, -.25, .05, 1); return s

def look(out, name, turn=-24, high=24, size=900):
    import bpy
    from mathutils import Vector
    sh = MODELS[name][0](); s = kit.reset(); kit.to_object(sh); P = [Vector(v) for v in sh.v]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; c = (lo + hi) / 2; r = max((p - c).length for p in P)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -.03)); bpy.context.object.data.materials.append(kit.material('tell'))
    for m in bpy.data.materials: m.use_backface_culling = True
    L = bpy.data.lights.new('sun', 'SUN'); L.energy = 4; L.angle = .02; L.color = (1, .9, .74); o = bpy.data.objects.new('sun', L); o.rotation_euler = (.75, .1, -.7); bpy.context.collection.objects.link(o)
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.42, .6, .9, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .75
    cam = bpy.data.cameras.new('c'); cam.lens = 60; co = bpy.data.objects.new('c', cam); bpy.context.collection.objects.link(co); a, e = math.radians(turn), math.radians(high); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); co.location = c + d * r * 2.5; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); s.camera = co
    s.render.resolution_x = s.render.resolution_y = int(size); s.cycles.samples = 24; s.cycles.use_denoising = True; s.render.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True); print(name, kit.tris(sh), 'triangles')
def main():
    if sys.argv[1] == '--look': return look(sys.argv[2], sys.argv[3], *[float(v) for v in sys.argv[4:]])
    out, *names = sys.argv[1:]; os.makedirs(out, exist_ok=True)
    for n in names or MODELS: f, size, k = MODELS[n]; kit.bake(f(), f'{out}/irq-{n}.glb', size, **k)
if __name__ == '__main__': main()
