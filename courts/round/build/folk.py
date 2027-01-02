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

EASE = [1.]   # below 1 while the plainer bodies for the distance are made
def soft(m, build, mat, tris, voxel=.014, smooth=4):
    """melt simple solids made by build(q) into one smooth skin of about `tris` triangles"""
    import bpy; from kit import Model; tris = max(24, tris * EASE[0])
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

def head(m, z, y=0, cloth=None, beard=True, band=None, x=0, hair=HAIR):
    """a seventh of the body, chin to crown. z is the middle of the face"""
    with m.at(x, y, z - .028, 0, .84):
        def face(q):
            ball(q, 0, .004, .012, .062, .076, .084, 'x', 14, 10); ball(q, 0, -.02, -.042, .044, .05, .05, 'x', 12, 8); ball(q, 0, -.052, -.072, .022, .02, .018, 'x', 8, 6); chain(q, [(0, .012, -.16, .046), (0, .004, -.05, .038)])
            chain(q, [(0, -.07, .016, .009), (0, -.088, -.018, .0125)], 8); chain(q, [(-.036, -.056, .024, .012), (-.012, -.068, .022, .011)], 7); chain(q, [(.036, -.056, .024, .012), (.012, -.068, .022, .011)], 7); ball(q, .034, -.046, -.018, .018, .018, .016, 'x', 8, 6); ball(q, -.034, -.046, -.018, .018, .018, .016, 'x', 8, 6)
            if not beard: chain(q, [(-.014, -.066, -.046, .007), (.014, -.066, -.046, .007)], 6)
        soft(m, face, lambda X, Y, Z: '#8a4a35' if not beard and abs(Z + .046 - 0) < .007 and Y < -.06 and abs(X) < .018 else '#8a5a3a' if abs(abs(X) - .025) < .014 and abs(Z - .004) < .009 and Y < -.05 else SKIN, 300, .0068, 2)
        for sx in (-1, 1): ball(m, sx * .025, -.0665, .0045, .0095, .005, .0042, '#1a100b', 6, 4)
        if beard: soft(m, lambda q: ([ball(q, sx * .036, -.034, -.046, .022, .03, .038, 'x', 8, 6) for sx in (-1, 1)], ball(q, 0, -.056, -.078, .032, .026, .032, 'x', 8, 6), chain(q, [(-.016, -.05, -.1, .02), (-.006, -.052, -.14, .01)], 7), chain(q, [(.016, -.05, -.1, .02), (.006, -.052, -.145, .01)], 7), chain(q, [(-.03, -.066, -.04, .008), (0, -.08, -.034, .009), (.03, -.066, -.04, .008)], 6)), hair, 130, .0085, 1)
        if cloth:
            def drape(q):
                ball(q, 0, .014, .03, .075, .088, .084, 'x', 16, 10)
                for i in range(9):   # hanging folds, longest behind
                    a = pi * (i - 4) / 4 * .66; r = .078 + .008 * (i % 2); X, Y = sin(a) * r, cos(a) * r * .9 + .018; low = -.17 - .05 * cos(a) - .012 * (i % 3); chain(q, [(X * .98, Y, .05, .017), (X * 1.02, Y + .006, -.05, .019), (X * 1.28, Y * 1.12 + .012, low, .021)], 7)
            soft(m, drape, cloth, 330, .0105, 2); soft(m, lambda q: [m_band(q, r, zz) for r, zz in ((.083, .052), (.083, .066))], band or '#7a4a30', 110, .0085, 1)
        else: soft(m, lambda q: (ball(q, 0, .02, .03, .072, .08, .078, 'x', 12, 8), *[ball(q, sin(i * 2.4) * .058, .03 + .05 * cos(i * 2.4), .065 - .012 * i, .022, .022, .02, 'x', 7, 5) for i in range(12)]), hair, 190, .0095, 1)
def m_band(q, r, z, n=14):
    p = [(cos(2 * pi * i / n) * r, .014 + sin(2 * pi * i / n) * r * 1.12, z - .012 * sin(2 * pi * i / n)) for i in range(n + 1)]
    for a, b in zip(p, p[1:]): q.tube([a, b], .0085, 'x', 6)

def feet(m, step=.02):
    for x, y in ((-.05, -step), (.05, step)): soft(m, lambda q: (chain(q, [(x, y + .02, .07, .024), (x, y + .025, .026, .025), (x * 1.15, y - .045, .018, .023), (x * 1.25, y - .078, .013, .019)], 8)), lambda X, Y, Z: LEATHER if Z < .012 or abs(Y - y + .035) < .011 else SKIN, 70, .009, 1)
BODY = [(.03, .142, .118), (.16, .134, .112), (.32, .122, .104), (.45, .113, .094), (.535, .103, .083), (.56, .102, .082), (.585, .118, .094), (.64, .121, .092), (.72, .134, .089), (.785, .136, .08), (.825, .105, .066), (.85, .062, .052), (.868, .046, .044)]
def girth(z):
    for (a, *p), (b, *q) in zip(BODY, BODY[1:]):
        if z <= b: t = max(0, (z - a) / (b - a)); return [u + (v - u) * t for u, v in zip(p, q)]
    return BODY[-1][1:]
def fold(a, z, seed=0):
    """cloth falls in narrow ridges and wide hollows, which wander a little on the way down"""
    w = a + .22 * sin(z * 7 + seed); r = lambda n, p: (1 - abs(sin(n * .5 * w + p))) ** 1.6; return .6 * r(9, seed) + .4 * r(14, 1.7 + seed * 2) - .28
def robe(m, main=T, belt=LEATHER, wide=1.0, arms=(), tris=760, seed=0.):
    def cloth(q, N=72):
        zs = [.03 + (.868 - .03) * i / 30 for i in range(31)]
        def pt(z, j): rx, ry = girth(z); a = 2 * pi * j / N; low = max(0, 1 - z / .56); k = 1 + fold(a, z, seed) * (.06 + .17 * low if z < .545 else .085 if z < .8 else .02); w = 1 + (wide - 1) * (z < .8); return (cos(a) * rx * k * w, sin(a) * ry * k * w, z + .012 * sin(3 * a + seed) * (z < .05))
        for u, v in zip(zs, zs[1:]): [q.face([pt(u, j), pt(u, j + 1), pt(v, j + 1), pt(v, j)], 'x') for j in range(N)]
        q.face([pt(zs[0], j) for j in range(N)][::-1], 'x'); q.face([pt(zs[-1], j) for j in range(N)], 'x')
        for a in arms: sleeve(q, a)
    soft(m, cloth, main, tris, .0098, 1)
    if belt: skin(m, [(.542, .108, .089), (.55, .112, .092), (.568, .112, .092), (.576, .107, .088)], 18, belt, cap=(True, True)); m.tube([(.03, -.093, .56), (.036, -.108, .5), (.032, -.11, .43)], .0075, belt, 5)
def sleeve(q, a):
    """a wide sleeve: it clings on top of the arm and hangs below it"""
    s, e, h = a; mid = [e[i] * .5 + h[i] * .5 for i in range(3)]; chain(q, [(*s, .05), (*[(s[i] + e[i]) / 2 for i in range(3)], .046), (*e, .045), (*mid, .042)], 10)
    flat = ((e[0] - h[0]) ** 2 + (e[1] - h[1]) ** 2) ** .5
    if flat > .05: chain(q, [(*e[:2], e[2] - .02, .036), (mid[0], mid[1], mid[2] - .055, .024)], 8); chain(q, [(mid[0], mid[1], mid[2], .036), (mid[0], mid[1], mid[2] - .06, .02)], 8)
def mantle(m, mat, side=1, low=.2, seed=0., tris=420):
    """a long cloak thrown over one shoulder, round the back and under the other arm"""
    def cloak(q, N=60, K=14):
        def edge(a): c = cos(a) * side; front = -sin(a); return (.55 + .30 * sm_(-.75, .8, c) + .03 * (front < 0), low + .05 * sin(2 * a + seed) + .09 * max(0, front) * (1 - c * .6))
        def pt(a, t, out): hi, lo = edge(a); z = lo + (hi - lo) * t; rx, ry = girth(min(z, .8)); k = 1 + fold(a + .9 * side * (1 - t), z, seed + 2) * (.05 + .13 * (1 - t)); g = .027 * out + .006 + .02 * (1 - t); pull = .78 if z > .8 else 1; return (cos(a) * (rx * pull + g) * k, sin(a) * (ry * pull + g) * k, z + .012 * out * (t > .99))
        for j in range(N):
            a, b = 2 * pi * j / N, 2 * pi * (j + 1) / N
            for i in range(K): t, u = i / K, (i + 1) / K; q.face([pt(a, t, 1), pt(b, t, 1), pt(b, u, 1), pt(a, u, 1)], 'x'); q.face([pt(a, t, 0), pt(a, u, 0), pt(b, u, 0), pt(b, t, 0)], 'x')
            q.face([pt(a, 1, 1), pt(b, 1, 1), pt(b, 1, 0), pt(a, 1, 0)], 'x'); q.face([pt(a, 0, 1), pt(a, 0, 0), pt(b, 0, 0), pt(b, 0, 1)], 'x')
        chain(q, [(side * .1, .055, .78, .036), (side * .098, 0, .838, .034), (side * .095, -.07, .78, .034), (side * .08, -.105, .66, .03), (side * .085, -.12, .5, .026), (side * .08, -.125, .36, .02)], 9)   # the end falls in front of the shoulder
    soft(m, cloak, mat, tris, .0105, 1)
def sm_(a, b, x): t = max(0, min(1, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def arm(m, side, path, sleeve=T, r=.036, to=2, whole=False):
    p = [(side * x, y, z) for x, y, z in path]; d = [p[2][i] - p[1][i] for i in range(3)]; L = sum(x * x for x in d) ** .5 or 1; d = [x / L for x in d]; W = p[2]; at = lambda k, o=(0, 0, 0): tuple(W[i] + d[i] * k + o[i] for i in range(3))
    def hand(q): chain(q, [(*at(.0), .0165), (*at(.022), .0215), (*at(.045), .0185), (*at(.068), .0115)], 8); chain(q, [(*at(.012), .012), (*at(.042, (-side * .018, -.008, .012)), .0085)], 6)
    if sleeve == SKIN or whole: soft(m, lambda q: (chain(q, [(*p[0], r * 1.25), (*[(p[0][i] * .55 + p[1][i] * .45) for i in range(3)], r * 1.05), (*p[1], r * .82), (*[(p[1][i] * .7 + W[i] * .3) for i in range(3)], r * .86), (*W, r * .5)], 9), hand(q)), SKIN, 170, .009, 1)
    else: soft(m, lambda q: (chain(q, [(*[(p[1][i] * .5 + W[i] * .5) for i in range(3)], r * .78), (*W, r * .5)], 8), hand(q)), SKIN, 110, .0085, 1)
HANG = [(.13, 0, .785), (.168, .012, .6), (.172, -.045, .44)]; FOLD = [(.13, 0, .785), (.172, -.01, .6), (.05, -.135, .595)]; SPEAK = [(.13, 0, .785), (.175, -.04, .62), (.15, -.185, .7)]; HOLD = [(.13, 0, .785), (.178, -.04, .62), (.17, -.165, .66)]; HIP = [(.13, 0, .785), (.2, .03, .63), (.112, -.055, .57)]
def flip(a): return [(-x, y, z) for x, y, z in a]

def man(m):    # a townsman, his cloak over one shoulder, a hand out as he talks
    feet(m); robe(m, arms=[SPEAK, flip(FOLD)]); mantle(m, '#c8b792', -1, .22); head(m, .95, cloth=LINEN); arm(m, 1, SPEAK); arm(m, -1, FOLD)
def man2(m):   # an elder in undyed wool under a dyed cloak, leaning on a stick
    feet(m, .01); robe(m, '#cdbd9c', arms=[HOLD, flip(HANG)], seed=1.3, belt='#7a4a30'); mantle(m, T, -1, .14, 1.); head(m, .942, cloth='#e4dac4', hair='#8d857b', band='#4a3a30'); arm(m, 1, HOLD); arm(m, -1, HANG); m.tube([(.19, -.2, 0), (.184, -.19, .4), (.186, -.188, .74)], .011, WOOD, 6); ball(m, .186, -.188, .75, .017, .017, .015, WOOD, 7, 5)
def man3(m):   # a younger man, bareheaded, a hand on his belt
    feet(m, .03); robe(m, arms=[HIP, flip(HANG)], seed=2.6, wide=.96, belt='#c9a566'); head(m, .955, hair='#2a1d15'); arm(m, 1, HIP); arm(m, -1, HANG)
    soft(m, lambda q: (chain(q, [(-.115, .04, .8, .026), (-.05, -.088, .73, .026), (.05, -.1, .63, .026), (.108, -.03, .57, .026)], 8), chain(q, [(-.1, .05, .8, .026), (0, .098, .7, .028), (.1, .05, .58, .026)], 8)), '#d6c7a5', 190, .0105, 1)   # a folded scarf across the chest
def veil(m, mat, low=.34, seed=0., tris=520):
    """a shawl from the crown of the head over the shoulders, open in front"""
    def shawl(q, N=44, K=22):
        def pt(a, t, out):
            z = low + .03 * sin(3 * a) + (1.03 - low) * t; rx, ry, cy = (.0, .0, .018) if t >= 1 else (.128 + .05 * (1 - z / .8), .1 + .035 * (1 - z / .8), .02) if z < .76 else ((.128 + (.071 - .128) * sm_(.76, .875, z)), (.1 + (.08 - .1) * sm_(.76, .875, z)), .02) if z < .9 else (.071 * (1 - ((z - .9) / .132) ** 2.4) ** .5 if z < 1.03 else .01, .08 * (1 - ((z - .9) / .132) ** 2.4) ** .5 if z < 1.03 else .01, .018)
            k = 1 + fold(a, z, seed) * (.16 if z < .78 else .05) * (1 - t * .4); g = .014 * out; return (cos(a) * (rx + g) * k, cy + sin(a) * (ry + g) * k, z + g * (t > .95))
        A = [-pi / 2 + .62 + (2 * pi - 1.24) * j / N for j in range(N + 1)]
        for a, b in zip(A, A[1:]):
            for i in range(K): t, u = i / K, (i + 1) / K; q.face([pt(a, t, 1), pt(b, t, 1), pt(b, u, 1), pt(a, u, 1)], 'x'); q.face([pt(a, t, 0), pt(a, u, 0), pt(b, u, 0), pt(b, t, 0)], 'x')
            q.face([pt(a, 0, 1), pt(a, 0, 0), pt(b, 0, 0), pt(b, 0, 1)], 'x'); q.face([pt(a, 1, 1), pt(b, 1, 1), pt(b, 1, 0), pt(a, 1, 0)], 'x')
        for a, w in ((A[0], 0), (A[-1], 1)):
            for i in range(K): t, u = i / K, (i + 1) / K; f = [pt(a, t, 0), pt(a, t, 1), pt(a, u, 1), pt(a, u, 0)]; q.face(f[::-1] if w else f, 'x')
    soft(m, shawl, mat, tris, .0105, 1)
def woman(m):   # she holds a water jar before her
    A = [(.12, -.01, .78), (.158, -.06, .62), (.066, -.15, .6)]; feet(m); robe(m, wide=1.04, arms=[A, flip(A)], seed=.7); head(m, .935, beard=False); veil(m, '#ddd0b2', .36, .4); arm(m, 1, A); arm(m, -1, A)
    m.lathe(0, -.185, .545, [(.03, 0), (.06, .035), (.066, .08), (.05, .115), (.028, .135), (.027, .155), (.04, .172)], 12, CLAY)
def woman2(m):  # a dyed shawl over undyed linen, one hand at her breast
    A = [(.12, -.01, .78), (.165, -.03, .61), (.035, -.125, .69)]; feet(m, .01); robe(m, '#d8cbb0', wide=1.03, arms=[A, flip(HANG)], seed=2.1, belt='#a8744a'); head(m, .935, beard=False); veil(m, T, .24, 1.8); arm(m, 1, A); arm(m, -1, HANG)
def guard(m):
    [soft(m, lambda q: chain(q, [(x, 0, .46, .06), (x, -.01, .25, .04), (x, .012, .17, .043), (x, .005, .04, .028)]), SKIN, 90, .011, 2) for x in (-.065, .065)]; [m.lathe(x, -.002, .06, [(.045, 0), (.052, .1), (.045, .19)], 7, BRONZE) for x in (-.065, .065)]; feet(m)
    skin(m, [(.34, .15, .12), (.4, .145, .115), (.55, .12, .09), (.585, .122, .092), (.72, .148, .095), (.81, .155, .09), (.85, .1, .07), (.865, .05, .045)], 14, ['#c9a566', T, LEATHER, BRONZE, BRONZE, BRONZE, T], .09); head(m, .95)
    skin(m, [(.92, .083, .09, 0, .01), (.985, .084, .09, 0, .008), (1.03, .066, .07, 0, .008), (1.07, .03, .03, 0, .01), (1.11, .006, .006, 0, .012), (1.12, 0, 0, 0, .012)], 12, BRONZE); skin(m, [(.84, .08, .03, 0, .075), (.95, .084, .05, 0, .055)], 8, BRONZE, cap=(True, True))
    skin(m, [(.16, .17, .04, 0, .12), (.5, .15, .045, 0, .105), (.82, .14, .05, 0, .06), (.85, .1, .04, 0, .045)], 10, T, .1)   # the cloak behind
    arm(m, 1, [(.15, 0, .8), (.2, -.03, .64), (.2, -.16, .66)]); m.tube([(.2, -.17, .0), (.2, -.17, 1.5)], .012, WOOD, 6); m.lathe(.2, -.17, 1.48, [(.014, 0), (.034, .05), (.016, .13), (0, .2)], 6, BRONZE)
    arm(m, -1, [(.15, 0, .8), (.2, -.02, .62), (.13, -.13, .58)])
    with m.at(-.17, -.17, .58, tilt=pi / 2): m.lathe(0, 0, 0, [(.2, -.012), (.205, .006), (.19, .018), (.17, .02)], 18, BRONZE); m.lathe(0, 0, 0, [(.17, .02), (.08, .045), (.05, .05)], 18, '#ffffff*1'); m.lathe(0, 0, 0, [(.05, .05), (.045, .075), (0, .085)], 10, BRONZE)
def porter(m):
    [soft(m, lambda q: chain(q, [(x, y0, .42, .058), (x, y1, .22, .038), (x, (y1 + y2) / 2 + .012, .15, .042), (x, y2, .04, .027)]), SKIN, 90, .011, 2) for x, y0, y1, y2 in ((-.06, 0, -.07, -.08), (.06, 0, .0, .08))]; m.box(-.06, -.11, 0, .06, .14, .045, LEATHER); m.box(.06, .06, .01, .06, .14, .045, LEATHER)
    skin(m, [(.3, .135, .125), (.45, .125, .1), (.54, .112, .085), (.57, .112, .085), (.72, .14, .09), (.8, .145, .085), (.85, .09, .06)], 12, [T, T, LEATHER, SKIN, SKIN, SKIN], .1); head(m, .94); soft(m, lambda q: (skin(q, [(.55, .1, .078), (.68, .125, .084), (.77, .14, .082), (.83, .1, .06), (.86, .05, .04)], 14, 'x', cap=(True, True)), ball(q, .05, -.06, .745, .055, .035, .045, 'x'), ball(q, -.05, -.06, .745, .055, .035, .045, 'x')), SKIN, 150, .012, 2)
    arm(m, 1, [(.13, 0, .8), (.2, -.02, .97), (.13, -.01, 1.12)], SKIN, .038); arm(m, -1, HANG, SKIN, .038)
    m.lathe(0, 0, 1.03, [(.1, 0), (.17, .07), (.19, .16), (.2, .17), (.18, .165)], 12, '#b8935a'); [ball(m, cos(i * 2.4) * .09 * (i > 0), sin(i * 2.4) * .09 * (i > 0), 1.21, .07, .07, .055, '#9a7a3a' if i % 2 else '#7c8a3c', 6, 4) for i in range(5)]
def seated(m):   # sits on something .30 high
    def cloth(q):
        skin(q, [(.28, .15, .13), (.38, .14, .12), (.47, .115, .09), (.6, .14, .095), (.68, .145, .086), (.725, .1, .066), (.75, .055, .05)], 16, 'x', cap=(True, True))
        for x in (-.075, .075): chain(q, [(x, .02, .37, .09), (x, -.25, .375, .075), (x * 1.06, -.27, .1, .088)])
        ball(q, 0, -.17, .375, .1, .15, .062, 'x'); chain(q, [(0, -.24, .36, .06), (0, -.262, .22, .066), (0, -.258, .1, .074)])
        for u in (-1, 1): chain(q, [(u * .13, 0, .67, .052), (u * .18, -.055, .5, .054), (u * .14, -.12, .485, .048)])
    soft(m, cloth, T, 560, .0135, 2); head(m, .84, cloth=LINEN); skin(m, [(.44, .121, .097), (.475, .121, .097)], 14, LEATHER, cap=(True, True)); [m.box(x, -.32, 0, .06, .15, .05, LEATHER) for x in (-.075, .075)]
    arm(m, 1, [(.13, 0, .67), (.18, -.06, .5), (.08, -.22, .47)]); arm(m, -1, [(.13, 0, .67), (.18, -.05, .5), (.09, -.2, .47)])
def herder(m):
    feet(m); robe(m, belt=WOOD, arms=[[(0.14, 0, 0.8), (0.2, -0.05, 0.65), (0.2, -0.17, 0.72)], [(-0.14, 0, 0.8), (-0.185, 0.01, 0.6), (-0.18, -0.05, 0.43)]]); head(m, .95, cloth='#8c7a5c'); arm(m, 1, [(.14, 0, .8), (.2, -.05, .65), (.2, -.17, .72)]); m.tube([(.2, -.18, 0), (.2, -.18, 1.18), (.22, -.2, 1.25), (.27, -.22, 1.24), (.28, -.22, 1.19)], .013, WOOD, 5); arm(m, -1, HANG)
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
WEARERS = ('man', 'man2', 'man3', 'woman', 'woman2', 'guard', 'porter', 'seated', 'herder')
KINDS = dict(man=man, man2=man2, man3=man3, woman=woman, woman2=woman2, guard=guard, porter=porter, seated=seated, herder=herder, camel=camel, pack_camel=pack_camel, donkey=donkey, goat=goat, sheep=sheep, horse=horse, jar=jar, bigjar=bigjar, basket=basket, sack=sack)
BEASTS = ('camel', 'pack_camel', 'donkey', 'goat', 'sheep', 'horse')
def add(s):
    for n, f in KINDS.items():
        if n not in s.kinds: s.live(n, f, 62, cloth=n in WEARERS)
        if n in WEARERS + BEASTS:   # place.py puts these out beyond 19 from the middle
            EASE[0] = .3; s.live(n + '_far', f, 75, cloth=n in WEARERS); EASE[0] = 1.
