"""People, beasts and the small things of a court, lit by the game and drawn many times.   import folk; folk.add(s); s.put('guard', x, y, z, turn, 1, tint='#a8322a', sway=.3)
Turn 0 faces the player (-y). A person is 1.05 tall. '#ffffff' in a model takes the colour given to each copy; everything else keeps its own."""
from math import sin, cos, pi, hypot
SKIN, HAIR, LINEN, LEATHER, BRONZE, WOOD, CLAY = '#9c6a45', '#33251b', '#d9ccb0', '#6b4327', '#b98a3e', '#7a5636', '#b0623c'
T = '#ffffff'

def skin(m, rows, seg, mat, fold=0, n=7, cap=(False, True)):
    """an upright body from rows (z, half width x, half depth y, middle x, middle y); folds deepen toward the first row. mat may be a list, one for each gap"""
    def pt(r, j):
        z, rx, ry, cx, cy = (*r, 0, 0)[:5]; a = 2 * pi * j / seg; k = 1 + fold * max(0, 1 - (z - rows[0][0]) / (abs(rows[-1][0] - rows[0][0]) * .7 + 1e-6)) * sin(n * a + .6); return (cx + cos(a) * rx * k, cy + sin(a) * ry * k, z)
    for i in range(len(rows) - 1):
        c = mat if isinstance(mat, str) else mat[i]
        for j in range(seg):
            q = [pt(rows[i], j), pt(rows[i], j + 1), pt(rows[i + 1], j + 1), pt(rows[i + 1], j)]
            if rows[i + 1][1] < 1e-4: q = q[:3]
            elif rows[i][1] < 1e-4: q = [q[0], q[2], q[3]]
            m.face(q, c)
    for end, r in ((0, rows[0]), (1, rows[-1])):
        if cap[end] and r[1] > 1e-4: p = [pt(r, j) for j in range(seg)]; m.face(p if end else p[::-1], mat if isinstance(mat, str) else mat[-end])

def soft(m, build, mat, tris, voxel=.014, smooth=4):
    """melt simple solids made by build(q) into one smooth skin of about `tris` triangles"""
    import bpy; from kit import Model
    q = Model('soft'); build(q); me = bpy.data.meshes.new('soft'); me.from_pydata(q.v, [], q.f); o = bpy.data.objects.new('soft', me); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.objects.active = o
    w = o.modifiers.new('w', 'WELD'); w.merge_threshold = .0005; r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel; k = o.modifiers.new('s', 'SMOOTH'); k.factor = .5; k.iterations = smooth
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); n = sum(len(p.vertices) - 2 for p in e.data.polygons); d = o.modifiers.new('d', 'DECIMATE'); d.ratio = min(1, tris / max(1, n)); d.use_collapse_triangulate = True; e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    V = [tuple(v.co) for v in e.data.vertices]
    for p in e.data.polygons: m.face([V[j] for j in p.vertices], mat(*[sum(V[j][a] for j in p.vertices) / len(p.vertices) for a in range(3)]) if callable(mat) else mat)
    bpy.data.objects.remove(o)
def chain(m, pts, seg=9):
    """a limb through (x, y, z, radius) points"""
    for a, b in zip(pts, pts[1:]): m.tube([a[:3], b[:3]], a[3], 'x', seg, r1=b[3])
    for x, y, z, r in pts: ball(m, x, y, z, r, r, r, 'x', seg, 6)
def ball(m, x, y, z, rx, ry, rz, mat, seg=8, rows=5): skin(m, [(z - rz * cos(pi * i / rows), max(0, rx * sin(pi * i / rows)), ry * sin(pi * i / rows), x, y) for i in range(rows + 1)], seg, mat, cap=(False, False))
def limb(m, path, r0, r1, mat, seg=6): m.tube(path, r0, mat, seg, r1=r1)

def head(m, z, y=0, cloth=None, beard=True, band=None, x=0):
    def face(q): ball(q, x, y, z, .064, .074, .09, 'x', 12, 8); ball(q, x, y - .018, z - .045, .046, .052, .05, 'x', 10, 6); chain(q, [(x, y + .008, z - .15, .04), (x, y, z - .05, .036)]); chain(q, [(x, y - .07, z + .008, .010), (x, y - .088, z - .024, .014)], 6); chain(q, [(x - .03, y - .062, z + .018, .013), (x + .03, y - .062, z + .018, .013)], 6)
    soft(m, face, SKIN, 190, .009, 2); [ball(m, x + sx * .025, y - .0675, z + .002, .011, .007, .006, '#140d09', 5, 3) for sx in (-1, 1)]
    if beard: skin(m, [(z - .135, .022, .02, x, y - .05), (z - .09, .05, .045, x, y - .034), (z - .045, .064, .05, x, y - .028), (z - .02, .068, .045, x, y - .02)], 8, HAIR, cap=(True, True))
    if cloth:
        skin(m, [(z - .17, .1, .07, x, y + .05), (z - .07, .088, .07, x, y + .035), (z + .02, .082, .086, x, y + .016), (z + .07, .07, .078, x, y + .01), (z + .105, .034, .04, x, y + .01), (z + .112, 0, 0, x, y + .01)], 10, cloth, .05, 5)
        skin(m, [(z + .018, .088, .094, x, y + .01), (z + .046, .086, .09, x, y + .01)], 10, band or '#7a4a30', cap=(True, True))
    else: skin(m, [(z - .09, .066, .05, x, y + .034), (z - .01, .078, .068, x, y + .024), (z + .05, .074, .076, x, y + .012), (z + .09, .045, .05, x, y + .01), (z + .104, 0, 0, x, y + .01)], 10, HAIR)

def feet(m): [m.box(x, -.03, 0, .06, .15, .045, LEATHER, taper=.8) for x in (-.06, .06)]
def robe(m, main=T, hem=LINEN, belt=LEATHER, wide=1.0, arms=(), tris=430):
    n = [7, 9]; rows = [(.03, .168 * wide, .142 * wide), (.16, .158 * wide, .132 * wide), (.32, .14 * wide, .116), (.5, .12, .096), (.565, .11, .086), (.62, .124, .096), (.72, .142, .096), (.79, .146, .086), (.835, .1, .068), (.86, .055, .05)]
    def cloth(q):
        def pt(r, j, N=36): z, rx, ry = r; a = 2 * pi * j / N; k = 1 + .085 * max(0, 1 - z / .6) * (sin(n[0] * a + .6) + .6 * sin(n[1] * a + 2.)) + (.02 * sin(11 * a) if .6 < z < .8 else 0); return (cos(a) * rx * k, sin(a) * ry * k, z)
        for u, v in zip(rows, rows[1:]): [q.face([pt(u, j), pt(u, j + 1), pt(v, j + 1), pt(v, j)], 'x') for j in range(36)]
        q.face([pt(rows[0], j) for j in range(36)][::-1], 'x'); q.face([pt(rows[-1], j) for j in range(36)], 'x')
        for a in arms: chain(q, [(*a[0], .052), (*a[1], .058)]) if len(a) < 4 else None; chain(q, [(*a[1], .056), (*[a[1][i] * .6 + a[2][i] * .4 for i in range(3)], .052)])
    soft(m, cloth, main, tris, .0125, 2); skin(m, [(.545, .121, .097), (.585, .123, .099)], 14, belt, cap=(True, True))
def arm(m, side, path, sleeve=T, r=.042, to=2, whole=False):
    p = [(side * x, y, z) for x, y, z in path]
    if sleeve == SKIN or whole: soft(m, lambda q: chain(q, [(*p[0], r * 1.15), (*p[1], r * .82), (*p[2], r * .58), (*[p[2][i] * 1.18 - p[1][i] * .18 for i in range(3)], r * .7)]), SKIN, 90, .011, 2)
    else: soft(m, lambda q: chain(q, [(*p[1], r * .8), (*p[2], r * .58), (*[p[2][i] * 1.18 - p[1][i] * .18 for i in range(3)], r * .7)]), SKIN, 70, .011, 2)
HANG = [(.14, 0, .8), (.185, .01, .6), (.18, -.05, .43)]

def man(m):
    feet(m); robe(m, arms=[[(0.14, 0, 0.8), (0.185, 0.01, 0.6), (0.18, -0.05, 0.43)], [(-0.14, 0, 0.8), (-0.19, 0, 0.62), (-0.09, -0.13, 0.6)]]); head(m, .95, cloth=LINEN); arm(m, 1, HANG); arm(m, -1, [(.14, 0, .8), (.19, 0, .62), (.09, -.13, .6)])
    m.mesh(lambda u, v: (-.155 + .2 * u + .09 * v, -.1 - .012 * sin(u * 9) - .02 * sin(v * pi), .83 - .5 * v + .05 * u), 3, 5, '#c9b58c')   # a fold of the cloak over the shoulder
def woman(m):
    feet(m); robe(m, wide=1.06, hem='#c9a566', arms=[[(0.12, -0.03, 0.78), (0.17, -0.06, 0.62), (0.05, -0.16, 0.6)], [(-0.12, -0.03, 0.78), (-0.17, -0.06, 0.6), (-0.05, -0.16, 0.57)]]); head(m, .93, beard=False)
    skin(m, [(.42, .19, .13, 0, .045), (.62, .175, .12, 0, .04), (.8, .16, .105, 0, .025), (.87, .1, .09, 0, .02), (.93, .092, .096, 0, .02), (.99, .086, .092, 0, .018), (1.035, .05, .055, 0, .018), (1.055, 0, 0, 0, .018)], 12, LINEN, .06, 6)
    ball(m, 0, -.022, .925, .058, .066, .074, SKIN, 10, 6); [ball(m, sx * .024, -.083, .935, .011, .007, .006, '#140d09', 5, 3) for sx in (-1, 1)]; arm(m, 1, [(.12, -.03, .78), (.17, -.06, .62), (.05, -.16, .6)]); arm(m, -1, [(.12, -.03, .78), (.17, -.06, .6), (.05, -.16, .57)])
    m.lathe(0, -.2, .55, [(.03, 0), (.07, .04), (.075, .09), (.035, .13), (.045, .15)], 9, CLAY)
def guard(m):
    [soft(m, lambda q: chain(q, [(x, 0, .46, .06), (x, -.01, .25, .04), (x, .012, .17, .043), (x, .005, .04, .028)]), SKIN, 90, .011, 2) for x in (-.065, .065)]; [m.lathe(x, -.002, .06, [(.045, 0), (.052, .1), (.045, .19)], 7, BRONZE) for x in (-.065, .065)]; feet(m)
    skin(m, [(.34, .15, .12), (.4, .145, .115), (.55, .12, .09), (.585, .122, .092), (.72, .148, .095), (.81, .155, .09), (.85, .1, .07), (.865, .05, .045)], 14, ['#c9a566', T, LEATHER, BRONZE, BRONZE, BRONZE, T], .09); head(m, .95)
    skin(m, [(.92, .083, .09, 0, .01), (.985, .084, .09, 0, .008), (1.03, .066, .07, 0, .008), (1.07, .03, .03, 0, .01), (1.11, .006, .006, 0, .012), (1.12, 0, 0, 0, .012)], 12, BRONZE); skin(m, [(.84, .08, .03, 0, .075), (.95, .084, .05, 0, .055)], 8, BRONZE, cap=(True, True))
    skin(m, [(.16, .17, .04, 0, .12), (.5, .15, .045, 0, .105), (.82, .14, .05, 0, .06), (.85, .1, .04, 0, .045)], 10, T, .1)   # the cloak behind
    arm(m, 1, [(.15, 0, .8), (.2, -.03, .64), (.2, -.16, .66)]); m.tube([(.2, -.17, .0), (.2, -.17, 1.5)], .012, WOOD, 6); m.lathe(.2, -.17, 1.48, [(.014, 0), (.034, .05), (.016, .13), (0, .2)], 6, BRONZE)
    arm(m, -1, [(.15, 0, .8), (.2, -.02, .62), (.13, -.13, .58)])
    with m.at(-.17, -.17, .58, tilt=pi / 2): m.lathe(0, 0, 0, [(.2, -.012), (.205, .006), (.19, .018), (.17, .02)], 18, BRONZE); m.lathe(0, 0, 0, [(.17, .02), (.08, .045), (.05, .05)], 18, T); m.lathe(0, 0, 0, [(.05, .05), (.045, .075), (0, .085)], 10, BRONZE)
def porter(m):
    [soft(m, lambda q: chain(q, [(x, y0, .42, .058), (x, y1, .22, .038), (x, (y1 + y2) / 2 + .012, .15, .042), (x, y2, .04, .027)]), SKIN, 90, .011, 2) for x, y0, y1, y2 in ((-.06, 0, -.07, -.08), (.06, 0, .0, .08))]; m.box(-.06, -.11, 0, .06, .14, .045, LEATHER); m.box(.06, .06, .01, .06, .14, .045, LEATHER)
    skin(m, [(.3, .135, .125), (.45, .125, .1), (.54, .112, .085), (.57, .112, .085), (.72, .14, .09), (.8, .145, .085), (.85, .09, .06)], 12, [T, T, LEATHER, SKIN, SKIN, SKIN], .1); head(m, .94); soft(m, lambda q: (skin(q, [(.55, .1, .078), (.68, .125, .084), (.77, .14, .082), (.83, .1, .06), (.86, .05, .04)], 14, 'x', cap=(True, True)), ball(q, .05, -.06, .745, .055, .035, .045, 'x'), ball(q, -.05, -.06, .745, .055, .035, .045, 'x')), SKIN, 150, .012, 2)
    arm(m, 1, [(.13, 0, .8), (.2, -.02, .97), (.13, -.01, 1.12)], SKIN, .038); arm(m, -1, HANG, SKIN, .038)
    m.lathe(0, 0, 1.03, [(.1, 0), (.17, .07), (.19, .16), (.2, .17), (.18, .165)], 12, '#b8935a'); [ball(m, cos(i * 2.4) * .09 * (i > 0), sin(i * 2.4) * .09 * (i > 0), 1.21, .07, .07, .055, '#9a7a3a' if i % 2 else '#7c8a3c', 6, 4) for i in range(5)]
def seated(m):   # sits on something .30 high
    def cloth(q):
        skin(q, [(.28, .15, .13), (.38, .14, .12), (.47, .115, .09), (.6, .14, .095), (.68, .145, .086), (.725, .1, .066), (.75, .055, .05)], 16, 'x', cap=(True, True))
        for x in (-.075, .075): chain(q, [(x, .02, .37, .09), (x, -.25, .375, .075), (x * 1.06, -.27, .1, .088)])
        ball(q, 0, -.2, .36, .07, .12, .05, 'x'); ball(q, 0, -.27, .22, .05, .05, .15, 'x')
        for u in (-1, 1): chain(q, [(u * .13, 0, .67, .052), (u * .18, -.055, .5, .054), (u * .14, -.12, .485, .048)])
    soft(m, cloth, T, 560, .0135, 2); head(m, .84, cloth=LINEN); skin(m, [(.44, .121, .097), (.475, .121, .097)], 14, LEATHER, cap=(True, True)); [m.box(x, -.32, 0, .06, .15, .05, LEATHER) for x in (-.075, .075)]
    arm(m, 1, [(.13, 0, .67), (.18, -.06, .5), (.08, -.22, .47)]); arm(m, -1, [(.13, 0, .67), (.18, -.05, .5), (.09, -.2, .47)])
def herder(m):
    feet(m); robe(m, belt=WOOD, hem=T, arms=[[(0.14, 0, 0.8), (0.2, -0.05, 0.65), (0.2, -0.17, 0.72)], [(-0.14, 0, 0.8), (-0.185, 0.01, 0.6), (-0.18, -0.05, 0.43)]]); head(m, .95, cloth='#8c7a5c'); arm(m, 1, [(.14, 0, .8), (.2, -.05, .65), (.2, -.17, .72)]); m.tube([(.2, -.18, 0), (.2, -.18, 1.18), (.22, -.2, 1.25), (.27, -.22, 1.24), (.28, -.22, 1.19)], .013, WOOD, 5); arm(m, -1, HANG)
    skin(m, [(.25, .17, .05, 0, .1), (.55, .155, .06, 0, .085), (.8, .155, .07, 0, .04), (.86, .1, .05, 0, .03)], 10, '#a08a62', .12)

def beast(m, mat, body, legs, neck, skull, tail=None, ears=(), tris=900, hoof='#2a2019', voxel=.02, more=None):
    """a four-legged creature along y, head toward -y, melted from balls and limbs. body: (y, z, half width, half length, half height); legs: lists of (x, y, z, r) from hip to hoof, mirrored"""
    def flesh(q):
        for y, z, w, l, h in body: ball(q, 0, y, z, w, l, h, 'x', 12, 8)
        for L in legs: [chain(q, [(sx * x, y + .03 * sx * (z < .5 * L[0][2]), z, r) for x, y, z, r in L]) for sx in (-1, 1)]
        chain(q, neck, 10); chain(q, skull, 10)
        for e in ears: [chain(q, [(sx * x, y, z, r) for x, y, z, r in e], 6) for sx in (-1, 1)]
        if tail: chain(q, tail, 6)
        if more: more(q)
    soft(m, flesh, mat, tris, voxel, 3)
    for L in legs: x, y, z, r = L[-1]; [m.lathe(sx * x, y + .03 * sx, 0, [(r * 1.45, 0), (r * 1.1, r * 2.0), (0, r * 2.0)], 8, hoof) for sx in (-1, 1)]
def eyes(m, x, y, z, r): [ball(m, sx * x, y, z, r * .7, r, r, '#120b07', 5, 4) for sx in (-1, 1)]
def camel(m, mat='#b98d5e', tris=1150):
    far = lambda x, y, z: '#8f6840' if z > 1.5 and -.3 < y < .4 or y < -.3 and y > -.72 and z < .98 and z > .8 else mat
    beast(m, far, [(-.3, 1.12, .22, .32, .25), (.05, 1.13, .25, .42, .26), (.34, 1.14, .21, .28, .22), (.03, 1.4, .13, .28, .22), (.03, 1.56, .07, .13, .1)], [[(.13, -.4, 1.05, .11), (.13, -.43, .8, .07), (.13, -.42, .55, .058), (.13, -.43, .3, .036), (.13, -.44, .05, .042)], [(.13, .42, 1.1, .15), (.14, .38, .85, .095), (.14, .5, .58, .05), (.14, .47, .3, .034), (.14, .45, .05, .042)]],
          [(0, -.45, 1.1, .16), (0, -.68, .98, .115), (0, -.88, 1.06, .088), (0, -.98, 1.28, .072), (0, -1.0, 1.52, .066), (0, -1.02, 1.64, .07)], [(0, -1.02, 1.66, .08), (0, -1.14, 1.64, .062), (0, -1.26, 1.58, .05), (0, -1.3, 1.55, .046)], [(0, .58, 1.18, .03), (0, .66, 1.0, .02), (0, .66, .78, .026)], [[(.055, -.97, 1.72, .018), (.07, -.95, 1.79, .01)]], tris, '#5a4630')
    eyes(m, .066, -1.1, 1.685, .016); [ball(m, 0, -.9 - .04 * i, .98 + .07 * i, .03, .05, .06, '#8f6840', 6, 4) for i in range(3)]
def pack_camel(m):
    camel(m, '#c19a69', 950)
    skin(m, [(1.18, .27, .3, 0, .04), (1.4, .25, .28, 0, .04), (1.56, .17, .2, 0, .04)], 12, T, .05)
    for sx in (-1, 1):
        ball(m, sx * .36, .03, 1.16, .16, .33, .23, '#c9b58c', 9, 6); m.tube([(sx * .3, -.12, 1.42), (sx * .53, -.12, 1.16), (sx * .36, -.12, .92)], .012, LEATHER, 4); m.tube([(sx * .3, .18, 1.42), (sx * .53, .18, 1.16), (sx * .36, .18, .92)], .012, LEATHER, 4)
        for i in range(6): m.box(sx * .265, -.22 + i * .1, 1.06, .02, .03, .12, '#c9a566')
    m.tube([(-.085, -1.1, 1.63), (.085, -1.1, 1.63)], .012, '#a8322a', 4); m.tube([(0, -1.2, 1.56), (0, -1.0, 1.2), (0, -.7, 1.3)], .008, '#a8322a', 4)
def horse(m, mat='#6e4426', mane=HAIR, tris=1000, ear=.08, tack=True):
    beast(m, lambda x, y, z: mane if z < .3 and mane == HAIR else mat, [(-.28, .92, .17, .22, .2), (.0, .9, .19, .34, .2), (.3, .94, .18, .22, .2)], [[(.1, -.36, .86, .1), (.1, -.38, .62, .062), (.1, -.38, .45, .045), (.1, -.38, .25, .03), (.1, -.39, .06, .033)], [(.1, .36, .92, .14), (.11, .32, .7, .088), (.11, .45, .5, .046), (.11, .42, .25, .031), (.11, .4, .06, .034)]],
          [(0, -.38, 1.0, .15), (0, -.52, 1.14, .115), (0, -.64, 1.28, .085), (0, -.7, 1.36, .075)], [(0, -.72, 1.37, .078), (0, -.8, 1.31, .07), (0, -.93, 1.17, .046), (0, -.96, 1.13, .046)], None, [[(.04, -.68, 1.43, .02), (.045, -.67, 1.43 + ear, .009)]], tris)
    soft(m, lambda q: (chain(q, [(0, -.3, 1.15, .03), (0, -.42, 1.24, .038), (0, -.54, 1.37, .035), (0, -.63, 1.45, .025), (0, -.74, 1.45, .016)], 7), chain(q, [(.04, -.36, 1.12, .03), (.05, -.5, 1.24, .035), (.05, -.6, 1.33, .025)], 7)), mane, 110, .016, 2); soft(m, lambda q: chain(q, [(0, .5, 1.02, .03), (0, .6, .9, .045), (0, .6, .68, .05), (0, .57, .48, .02)], 7), mane, 70, .016, 2); eyes(m, .058, -.79, 1.35, .014)
    if tack: m.tube([(-.06, -.9, 1.2), (0, -.96, 1.22), (.06, -.9, 1.2)], .008, '#a8322a', 4); [m.tube([(sx * .055, -.9, 1.2), (sx * .08, -.74, 1.42)], .008, '#a8322a', 4) for sx in (-1, 1)]; [m.tube([(sx * .05, -.9, 1.19), (sx * .12, -.5, 1.12), (sx * .06, -.18, 1.13)], .006, '#a8322a', 4) for sx in (-1, 1)]
def donkey(m):
    with m.at(0, 0, 0, 0, .8): horse(m, '#8a7c6b', '#3c342c', 800, .2, False)
    for sx in (-1, 1): soft(m, lambda q: (ball(q, sx * .22, .02, .7, .1, .2, .15, 'x'), ball(q, sx * .24, .08, .64, .09, .14, .1, 'x')), '#a8875a', 90, .02, 2)
    skin(m, [(.7, .185, .19, 0, .02), (.86, .16, .17, 0, .02), (.93, .05, .1, 0, .02)], 12, T)
def goat(m):
    c = '#3a2f29'; beast(m, lambda x, y, z: '#cbb994' if y < -.38 and z < .66 else c, [(-.12, .48, .1, .16, .13), (.1, .48, .11, .18, .13)], [[(.055, -.18, .44, .05), (.055, -.19, .25, .024), (.055, -.19, .04, .018)], [(.055, .2, .46, .065), (.06, .24, .25, .025), (.06, .21, .04, .018)]], [(0, -.2, .54, .075), (0, -.32, .68, .045)], [(0, -.33, .69, .05), (0, -.45, .62, .028)], [(0, .26, .54, .025), (0, .31, .6, .014)], [[(.045, -.31, .71, .014), (.1, -.3, .67, .012)]], 520, voxel=.014)
    [m.tube([(sx * .025, -.31, .72), (sx * .04, -.25, .84), (sx * .07, -.15, .87)], .014, '#8c7a5c', 5, r1=.004) for sx in (-1, 1)]; m.tube([(0, -.42, .6), (0, -.4, .5)], .014, c, 4, r1=.003); eyes(m, .043, -.36, .705, .008)
def sheep(m):
    face = '#4a3c31'; beast(m, face, [(0, .42, .08, .2, .08)], [[(.06, -.16, .36, .03), (.06, -.16, .04, .017)], [(.06, .18, .36, .035), (.06, .18, .04, .017)]], [(0, -.2, .48, .06), (0, -.3, .57, .05)], [(0, -.31, .57, .05), (0, -.42, .5, .03)], None, [[(.04, -.31, .59, .014), (.1, -.31, .56, .012)]], 260, voxel=.014)
    soft(m, lambda q: [ball(q, x, y, z, r * .95, r * 1.1, r, 'x', 9, 6) for x, y, z, r in [(0, 0, .44, .16), (0, -.27, .55, .07), (0, .3, .42, .05)] + [(cos(i * 2.4) * .075, -.22 + .44 * i / 15, .44 + sin(i * 2.4) * .07, .085) for i in range(16)]], '#dccfb4', 380, .016, 1); eyes(m, .043, -.34, .585, .008)
def jar(m): m.lathe(0, 0, 0, [(.05, 0), (.13, .12), (.155, .26), (.12, .4), (.055, .47), (.05, .53), (.07, .56), (.045, .555), (.03, .5)], 14, T); [m.tube([(sx * .05, 0, .52), (sx * .13, 0, .5), (sx * .13, 0, .38)], .014, T, 5) for sx in (-1, 1)]; m.lathe(0, 0, .3, [(.151, 0), (.15, .03)], 14, HAIR)
def bigjar(m): m.lathe(0, 0, 0, [(.1, 0), (.24, .2), (.29, .45), (.25, .68), (.14, .8), (.13, .86), (.17, .9), (.12, .89), (.1, .8)], 16, T); [m.lathe(0, 0, z, [(r, 0), (r + .012, .02), (r, .04)], 16, T) for z, r in ((.3, .262), (.55, .277))]
def basket(m): m.lathe(0, 0, 0, [(.14, 0), (.17, .04), (.16, .07), (.19, .11), (.18, .14), (.21, .18), (.2, .2), (.22, .23), (.19, .22)], 14, '#b8935a'); [ball(m, cos(i * 2.4) * .045 * i ** .6, sin(i * 2.4) * .045 * i ** .6, .22, .055, .055, .05, T, 6, 4) for i in range(8)]
def sack(m): skin(m, [(0, .15, .12), (.06, .2, .16), (.2, .19, .15), (.33, .12, .1), (.38, .05, .045), (.43, .085, .07), (.44, .02, .02)], 10, T, .03, 4, cap=(False, True)); m.lathe(0, 0, .37, [(.06, 0), (.065, .012), (.06, .024)], 8, LEATHER)
KINDS = dict(man=man, woman=woman, guard=guard, porter=porter, seated=seated, herder=herder, camel=camel, pack_camel=pack_camel, donkey=donkey, goat=goat, sheep=sheep, horse=horse, jar=jar, bigjar=bigjar, basket=basket, sack=sack)
def add(s):
    for n, f in KINDS.items():
        if n not in s.kinds: s.live(n, f, 62)
