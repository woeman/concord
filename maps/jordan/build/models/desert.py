"""The desert road (Kharana, Azraq, Lejjun, Bayir, Jafr) and the small pieces that the whole Jordan board shares: houses, towns, strongholds, farms, the caravan, trees."""
from parts import *
import paint

def surface(name, make):
    """a surface that only this file needs, drawn on first use"""
    p = os.path.join(TEX, name + '.png')
    if not os.path.exists(p): make().save(p)
    return name

def two(m, pts, mat, k=.1):
    """a thin sheet seen from both sides. The two sides stand a hair apart, or the bake would weld them into one"""
    P = [Vector(p) for p in pts]; n = (P[1] - P[0]).cross(P[2] - P[0]).normalized() * .0005; m.face([p + n for p in P], mat, k=k); m.face([p - n for p in P][::-1], mat, k=k)

# ---------- bodies ----------
def loft(m, st, mat, seg=8, k=.12, pinch=0):
    """one smooth skin over a row of upright rings [(x, z, half height, half width) or (x, z, hh, hw, y)...] that run forward. mat may be a function (ring, height round the ring from -1 to 1). pinch narrows the back"""
    P = [Vector((s[0], s[4] if len(s) > 4 else 0, s[1])) for s in st]; R = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); S = Vector((-t.y, t.x, 0)); S = S.normalized() if S.length > .05 else Vector((0, 1, 0)); U = t.cross(S).normalized(); h, w = st[i][2], st[i][3]
        R.append([p + S * (w * cos(a) * (1 - pinch * max(0, sin(a)) ** 2)) + U * (h * sin(a)) for a in [2 * pi * (j + .5) / seg for j in range(seg)]])
    f = mat if callable(mat) else lambda i, s: mat
    for i in range(len(R) - 1):
        for j in range(seg): q = (j + 1) % seg; m.face([R[i][j], R[i][q], R[i + 1][q], R[i + 1][j]], f(i, sin(2 * pi * (j + 1) / seg)), k=k)
    m.face(R[0][::-1], f(0, 0), k=k); m.face(R[-1], f(len(R) - 2, 0), k=k)

def limb(m, path, r, mat, seg=5, foot=None, y=0):
    """a leg or an arm: joints [(x, z)...] at y, with a thickness at each joint"""
    P = [Vector((p[0], y + (p[2] if len(p) > 2 else 0), p[1])) for p in path]; R = [[p + Vector((cos(2 * pi * j / seg) * q, sin(2 * pi * j / seg) * q, 0)) for j in range(seg)] for p, q in zip(P, r)]
    for i in range(len(R) - 1):
        for j in range(seg): q = (j + 1) % seg; f = [R[i][j], R[i][q], R[i + 1][q], R[i + 1][j]]; m.face(f[::-1] if P[i].z > P[i + 1].z else f, mat if not foot or i < len(R) - 2 else foot, k=.1)
    if foot: m.face(R[-1] if P[-1].z > P[0].z else R[-1][::-1], foot, k=.1) if P[-1].z > .004 else None

COAT, COAT2, COAT3 = '#c6965a', '#d9b27c', '#9a6d3e'
def dromedary(m, x, y, z, turn=0, k=1, load=None, rider=None, pose='stand', c=0, halter='#a8322a', seg=8):
    """a one-humped camel about .19 tall looking along +x, its body, hump, neck and head one skin. pose: stand, walk, walk2, drink, sit. load: 'bales', 'jars', 'sacks' or 'saddle', with c choosing the cloths"""
    A, B, D = [(COAT, COAT2, COAT3), ('#b5834c', '#cda06a', '#85592f'), ('#dcbd8c', '#ead4ac', '#b08a56')][c % 3]; sit = pose == 'sit'; lift = -.060 if sit else 0
    body = [(-.084, .112, .007, .006), (-.076, .110, .021, .016), (-.058, .108, .029, .024), (-.036, .111, .035, .027), (-.014, .119, .046, .0275), (.003, .120, .047, .027), (.022, .109, .037, .028), (.044, .100, .033, .0265), (.064, .099, .027, .020)]
    neck = [(.082, .097, .0185, .0135), (.099, .104, .0145, .0112), (.110, .121, .0122, .0095), (.115, .143, .0108, .0085), (.1185, .161, .0108, .0085), (.128, .1735, .0112, .0098), (.142, .172, .0094, .0084), (.156, .165, .0080, .0070), (.163, .162, .005, .0045)]
    if pose == 'drink': neck = [(.084, .092, .0185, .0135), (.104, .082, .0145, .0112), (.121, .066, .0122, .0095), (.134, .050, .0108, .0088), (.143, .040, .0112, .0098), (.150, .029, .0094, .0084), (.155, .018, .0080, .0070), (.157, .013, .005, .0045)]
    with m.at(x, y, z + lift * k, turn, k):
        st = body + neck; loft(m, st, lambda i, s: D if s > .8 and i in (3, 4, 5, 9, 10, 11) else B if s < -.5 and i < 9 or i > 14 else A, seg, pinch=.30)
        hx, hz = (.1235, .1745) if pose != 'drink' else (.142, .050)
        for q in (-1, 1): m.face([(hx, q * .0045, hz + .006), (hx - .006, q * .011, hz + .010), (hx - .004, q * .0085, hz + .018)][::q], D, k=.1); m.face([(hx, q * .0045, hz + .006), (hx - .006, q * .011, hz + .010), (hx - .004, q * .0085, hz + .018)][::-q], D, k=.1)
        if sit:
            for q in (-1, 1): loft(m, [(-.080, .069, .007, .006, q * .012), (-.060, .080, .018, .012, q * .020), (-.034, .070, .009, .009, q * .024), (-.018, .066, .005, .006, q * .022)], A, 6); loft(m, [(.026, .067, .006, .006, q * .014), (.048, .073, .012, .009, q * .019), (.072, .068, .007, .007, q * .018)], A, 6)
        else:
            g = {'walk': (.016, -.014, -.016, .014), 'walk2': (-.013, .017, .015, -.015)}.get(pose, (0, .004, 0, -.004))
            for q, f, h in ((-1, g[0], g[2]), (1, g[1], g[3])):
                limb(m, [(.046, .094), (.048 + f * .5, .050), (.046 + f * .95, .012), (.049 + f, .001)], (.0135, .0070, .0052, .0088), A, 5, D, q * .0155); limb(m, [(-.056, .104), (-.055 + h * .4, .072), (-.064 + h * .7, .048), (-.056 + h, .012), (-.053 + h, .001)], (.0185, .0120, .0064, .0052, .0088), A, 5, D, q * .0155)
        limb(m, [(-.082, .114), (-.090, .094), (-.088, .066)], (.0035, .003, .0042), D, 4, D)
        if halter: m.tube([(hx + .010, -.0098, hz - .008), (hx + .012, 0, hz + .0085), (hx + .010, .0098, hz - .008)] if pose != 'drink' else [(.140, -.0098, .034), (.153, 0, .035), (.140, .0098, .034)], .0022, halter, 3)
        cl = [('madder', 'linen', 'indigo'), ('indigo', 'madder', 'saffron'), ('saffron', 'goat', 'madder'), ('goat', 'madder', 'linen')][(c if isinstance(c, int) else 0) % 4]
        if load:
            a0, a1 = -.040, .032; w = .034
            f = lambda u, v: (a0 + (a1 - a0) * u, -w * cos(pi * v) * (1 - .10 * sin(pi * v)), (.082 if load in ('bales', 'sacks') else .100) + (.092 if load in ('bales', 'sacks') else .073) * sin(pi * v) ** .62 * (1 - .10 * (2 * u - 1) ** 2)); m.mesh(f, 2, 6, cl[0], k=.085)
            if load == 'saddle': m.tube([(-.034, 0, .166), (-.036, 0, .182)], .006, 'cedar', 5); m.tube([(.020, 0, .164), (.024, 0, .184)], .006, 'cedar', 5)
            for q in (-1, 1):
                if load == 'bales': loft(m, [(-.046, .104, .012, .009, q * .047), (-.040, .104, .021, .016, q * .047), (.032, .104, .021, .016, q * .047), (.038, .104, .012, .009, q * .047)], lambda i, s: cl[1], 8, .09); [m.box(u, q * .047, .0815, .005, .035, .046, '#5a3a24', k=.1) for u in (-.022, .014)]
                if load == 'sacks': [m.bush(u, q * .046, v, .0165, [cl[1], 'linen', 'mudwash'][i], i, seg=6, sq=.9) for i, (u, v) in enumerate([(-.030, .084), (.020, .086), (-.004, .104)])]
                if load == 'jars': [m.lathe(u, q * .046, .070, [(.004, 0), (.0135, .018), (.0145, .032), (.006, .044), (.0078, .050), (0, .049)], 7, 'terracotta', k=.1) for u in (-.024, .014)]; m.box(-.005, q * .046, .090, .074, .034, .006, 'cedarpale', k=.1)
                if load == 'saddle': two(m, [(-.030, q * .036, .102), (-.010, q * .036, .102), (-.014, q * .040, .068), (-.026, q * .040, .068)], cl[2], .05)
            if load in ('bales', 'sacks'): m.tube([(-.040, 0, .176), (.030, 0, .174)], .0115, cl[2], 7, k=.08)
        if rider is not None: man(m, -.006, 0, .156, rider, .078, pi / 2, sit=True)

def man(m, x, y, z, c=0, h=.085, turn=0, hold=None, sit=False, seg=7, step=0):
    """somebody in a long robe and a head cloth, lighter than person(). faces -y before turning. hold: staff, basket, jar, reins"""
    col = CLOTHES[c % 6]; cap = ['#efe2c4', '#a8322a', '#efe2c4', '#2f4a7a', '#e8dcc0', '#c9852c'][c % 6]
    with m.at(x, y, z, turn, h / .085):
        pr = [(.0205, 0), (.0150, .030), (.0180, .055), (.0075, .066)] if not sit else [(.0200, 0), (.0215, .012), (.0150, .022), (.0170, .045), (.0070, .055)]
        m.lathe(0, 0, 0, pr, seg, col, k=.1); t = pr[-1][1]; m.lathe(0, 0, .030 if not sit else .020, [(.0165, 0), (.0165, .0045)], seg, '#4a3024', k=.1)
        m.lathe(0, -.0035, t - .003, [(.0060, 0), (.0100, .009), (.0085, .018), (0, .021)], 6, '#a06a44', k=.1); m.lathe(0, .0016, t - .007, [(.0150, 0), (.0122, .012), (.0112, .022), (0, .0285)], seg, cap, k=.1, a0=-.75, a1=pi + .75); m.lathe(0, .0010, t + .0125, [(.0125, 0), (.0112, .0034)], seg, '#3a2a22', k=.1, a0=-.75, a1=pi + .75)
        s = -.009 if sit else 0; hand = (.020, -.016, .043 + s)
        m.tube([(.0165, 0, .055 + s), hand if hold in ('staff', 'reins') else (.0205, -.006, .034 + s)], .0052, col, 5, r1=.0040); m.tube([(-.0165, 0, .055 + s), (-.018, -.013, .040 + s)], .0052, col, 5, r1=.0040)
        if hold == 'staff': m.tube([(.021, -.019, .001), (.0205, -.0165, .096)], .0026, 'cedarpale', 5)
        if hold == 'basket': m.lathe(0, 0, .084, [(.010, 0), (.020, .010), (.016, .011), (0, .016)], 7, 'wheat', k=.1)
        if hold == 'jar': m.lathe(0, 0, .085, [(.006, 0), (.0145, .012), (.012, .022), (.006, .028), (0, .027)], 7, 'terracotta', k=.1)

KINDS = {  # (x, z, half height, half width)..., hips, leg length, coat, legs, belly
    'ox': ([(-.057, .066, .006, .006), (-.051, .063, .017, .013), (-.034, .060, .0205, .0185), (-.008, .057, .0210, .0205), (.016, .060, .0225, .0190), (.033, .065, .0205, .0155), (.048, .066, .0150, .0105), (.060, .066, .0120, .0088), (.068, .064, .0118, .0092), (.082, .055, .0085, .0070), (.089, .049, .0058, .0055)], '#8f5a36', '#6a3f26', '#b07a50'),
    'goat': ([(-.047, .060, .005, .004), (-.041, .058, .0125, .010), (-.018, .054, .0155, .013), (.012, .055, .0160, .0125), (.030, .060, .0145, .0095), (.042, .071, .0100, .0068), (.049, .082, .0088, .0062), (.058, .0845, .0078, .0060), (.072, .077, .0048, .0042)], '#3b302b', '#2a211d', '#4d3f38'),
    'sheep': ([(-.047, .060, .008, .008), (-.040, .058, .0175, .0155), (-.018, .057, .0205, .0190), (.012, .058, .0205, .0185), (.029, .062, .0175, .0140), (.040, .068, .0120, .0095), (.046, .073, .0090, .0070), (.056, .0735, .0075, .0060), (.069, .067, .0048, .0042)], '#eadfc8', '#4a3d34', '#d8cab0'),
    'donkey': ([(-.050, .064, .006, .005), (-.044, .062, .0150, .012), (-.022, .058, .0170, .015), (.010, .058, .0170, .0145), (.030, .063, .0160, .0110), (.043, .076, .0118, .0078), (.053, .091, .0100, .0066), (.063, .093, .0088, .0066), (.080, .082, .0060, .0050)], '#8b7d70', '#5f544c', '#b0a395'),
}
def quad(m, x, y, z, turn=0, k=1, kind='goat', c=None, legs=None, horns=None, low=0, load=None, seg=7):
    """a four-legged animal with one skin, looking along +x: ox, goat, sheep or donkey. horns: 'ox', 'goat', 'oryx', 'buffalo'. low: how far the head is let down to graze or drink"""
    st, c0, l0, b0 = KINDS[kind]; own = c is not None; c = c or c0; l = legs or l0; b = c if own else b0; n = 5 if kind != 'ox' else 6
    if low: p = st[n - 1]; st = st[:n] + [(p[0] + (s[0] - p[0]) * (1 - .25 * low) + .004, s[1] - low * (.016 + (i + 1) * .0125), s[2], s[3]) for i, s in enumerate(st[n:])]
    hd = st[-3]
    with m.at(x, y, z, turn, k):
        loft(m, st, lambda i, s: b if s < -.55 and i < 5 else c, seg, pinch=.12); w = .0095 if kind != 'ox' else .0125
        for q in (-1, 1):
            g = .004 * q; limb(m, [(.026, .056), (.028 + g, .027), (.027 + g, .001)], (.0088, .0048, .0046), c, 5, l, q * w * .8); limb(m, [(-.038, .060), (-.045 - g, .030), (-.039 - g, .001)], (.0125, .0052, .0046), c, 5, l, q * w * .8)
            e = [(hd[0] - .003, q * .004, hd[1] + .005), (hd[0] - .009, q * .017, hd[1] + (.005 if kind != 'donkey' else .024)), (hd[0] - .012, q * .006, hd[1] + .006)]; two(m, e, c, .1)
            hx, hz = hd[0] - .002, hd[1] + .007
            if horns == 'ox': m.tube([(hx, q * .005, hz), (hx, q * .019, hz + .006), (hx + .006, q * .023, hz + .020)], .0036, '#eadfc4', 5, r1=.001)
            if horns == 'buffalo': m.tube([(hx, q * .004, hz), (hx - .004, q * .020, hz - .001), (hx - .014, q * .027, hz + .008), (hx - .020, q * .022, hz + .017)], .0044, '#6a625c', 5, r1=.0012)
            if horns == 'goat': m.tube([(hx, q * .004, hz), (hx - .010, q * .009, hz + .014), (hx - .024, q * .014, hz + .012)], .0032, '#cdbfa2', 4, r1=.001)
            if horns == 'oryx': m.tube([(hx, q * .0035, hz - .002), (hx - .012, q * .006, hz + .024), (hx - .030, q * .010, hz + .050)], .0030, '#3a302a', 4, r1=.0008)
        if kind in ('ox', 'donkey'): limb(m, [(-.056, .068), (-.062, .048), (-.060, .022)], (.0028, .0022, .0040), l, 4, l)
        else: limb(m, [(-.046, .062), (-.054, .060)], (.004, .001), c, 4)
        if horns == 'oryx': m.face([(hd[0] + .010, -.0062, hd[1] + .002), (hd[0] + .010, .0062, hd[1] + .002), (hd[0] + .002, 0, hd[1] + .0088)], '#3a302a', k=.1)
        if load:
            for q in (-1, 1): loft(m, [(-.030, .052, .006, .006, q * .024), (-.025, .052, .014, .011, q * .024), (.014, .052, .014, .011, q * .024), (.019, .052, .006, .006, q * .024)], load, 7, .08)
            m.mesh(lambda u, v: (-.026 + .042 * u, -.017 * cos(pi * v), .058 + .021 * sin(pi * v) ** .7), 1, 4, 'madder', k=.07)

# ---------- plants ----------
def cloud(m, x, y, z, r, mat, low=None, seed=0, sq=.8, seg=7, sprigs=5, sr=.42):
    """one clump of leaves: an uneven ball, darker below, with sprigs standing out of it so that its edge is ragged"""
    T = (-.62, -.05, .55); R = [[((lambda a, t, w: (x + cos(a) * sqrt_(1 - t * t) * r * w, y + sin(a) * sqrt_(1 - t * t) * r * w, z + t * r * sq * w))((j + (i % 2) * .5 + .3 * rnd(i * 9 + j, seed)) * 2 * pi / seg, t, .86 + .30 * rnd(i * 17 + j, seed + 5))) for j in range(seg)] for i, t in enumerate(T)]
    top = (x + r * .1 * (rnd(1, seed) - .5), y, z + r * sq * 1.0); bot = (x, y, z - r * sq * .8); low = low or mat
    for j in range(seg):
        q = (j + 1) % seg; m.face([R[0][q], R[0][j], bot], low, k=r * 2)
        for i in (0, 1): m.face([R[i][j], R[i][q], R[i + 1][q], R[i + 1][j]], low if i == 0 else mat, k=r * 2)
        m.face([R[2][j], R[2][q], top], mat, k=r * 2)
    for i in range(sprigs):  # small leafy shingles, each pointing away over the edge
        t = -.35 + 1.25 * (i + .5) / sprigs; a = i * 2.4 + seed * 1.3; c = sqrt_(1 - t * t); d = Vector((cos(a) * c, sin(a) * c, t)); b = rnd(i, seed + 8) * 2 * pi; u = Vector((-sin(a), cos(a), 0)); v = d.cross(u); g = u * cos(b) + v * sin(b); w = d.cross(g); p = Vector((x + d.x * r * .80, y + d.y * r * .80, z + d.z * r * sq * .80)); q = r * sr * (.8 + .5 * rnd(i, seed + 2)); e = p + g * q * .80 + Vector((d.x, d.y, d.z * sq)) * q * .85
        m.face([p + w * q * .62 - g * q * .2, p - w * q * .62 - g * q * .2, e], mat, k=r * 2)
def sqrt_(v): return math.sqrt(max(0, v))

def olive2(m, x, y, z, h, seed=0, n=8, sprigs=16):
    """an old olive: a thick split trunk, silver-green clumps with sky between them"""
    m.tube([(x - h * .02, y, z - .002), (x - h * .06, y, z + h * .16), (x + h * .02, y + h * .01, z + h * .30), (x - h * .12, y, z + h * .56)], h * .080, '#8a7458', 6, k=.1, r1=h * .03); m.tube([(x + h * .05, y - h * .02, z - .002), (x + h * .06, y, z + h * .20), (x + h * .20, y + h * .02, z + h * .52)], h * .055, '#7c674d', 5, k=.1, r1=h * .025)
    for i in range(n): a = i * 2.4 + seed; t = i / (n - 1); q = h * (.34 * (1 - t ** 2.2) + .02); cloud(m, x + cos(a) * q, y + sin(a) * q * .9, z + h * (.52 + .28 * t + .10 * (rnd(i, seed) - .5)), h * (.125 + .05 * rnd(i, seed + 1)), 'olive', 'scrub', seed + i, .80, 7, sprigs, .36)
def oak2(m, x, y, z, h, seed=0, n=8, sprigs=16):
    """an evergreen oak: stout trunk, broad dark rounded head"""
    m.tube([(x, y, z - .002), (x + h * .02, y, z + h * .20), (x - h * .02, y, z + h * .46)], h * .070, '#5f4a38', 7, k=.1, r1=h * .045); m.tube([(x + h * .01, y, z + h * .20), (x + h * .20, y - h * .04, z + h * .45)], h * .035, '#5f4a38', 5, k=.1, r1=h * .02)
    for i in range(n): a = i * 2.4 + seed; t = i / (n - 1); q = h * (.33 * (1 - t ** 1.8) + .01); cloud(m, x + cos(a) * q, y + sin(a) * q * .9, z + h * (.44 + .36 * t + .06 * (rnd(i, seed) - .5)), h * (.150 + .05 * rnd(i, seed + 1)), 'oak', 'leafdark', seed + i, .84, 7, sprigs, .33)
def acacia2(m, x, y, z, h, seed=0, n=7, sprigs=14):
    """an umbrella thorn: bare leaning stems under wide flat shelves of leaf"""
    for i in range(3): a = seed + i * 2.1; R = h * (.40, .34, .30)[i]; m.tube([(x + cos(a) * h * .02, y + sin(a) * h * .02, z - .002), (x + cos(a) * h * .09, y + sin(a) * h * .09, z + h * .34), (x + cos(a) * R, y + sin(a) * R * .9, z + h * .80)], h * .038, '#6a5140', 5, k=.1, r1=h * .014)
    for i in range(n): a = seed + i * 2.1 + .35 * (i > 2); q = h * (.40 if i < 3 else .44 if i < 6 else .20 if i < n - 1 else .03) * (1 - .15 * rnd(i, seed)); cloud(m, x + cos(a) * q, y + sin(a) * q * .9, z + h * (.84 + .07 * rnd(i, seed) - .14 * (q / h) ** 2 + (.06 if i == n - 1 else 0)), h * (.20 + .05 * rnd(i, seed + 2)), 'acacia', 'scrub', i + seed, .34, 7, sprigs, .30)
def datepalm(m, x, y, z, h, seed=0, n=13, leaflets=5, fruit=3):
    """a date palm: ringed trunk, feathered fronds that arch and droop, bunches of dates"""
    a = seed * 2.4; b = h * .09; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z - .002 + h * .80 * t) for t in (0, .12, .5, 1)]; m.tube(P, h * .040, 'cedarpale', 6, k=.06, r1=h * .027); c = P[-1]; c = (c[0], c[1], c[2] + h * .01); cloud(m, c[0], c[1], c[2] - h * .02, h * .05, 'reed', 'cedarpale', seed, 1.2, 6, 0)
    for i in range(n):
        q = i * 2.399 + seed; up = (1.45, .95, .45)[i % 3]; L = h * (.40, .47, .45)[i % 3]; W = h * .115; d = Vector((cos(q), sin(q), 0)); s = Vector((-sin(q), cos(q), 0)); pt = lambda t: Vector(c) + d * L * (t - .18 * t * t * (up > .5)) + Vector((0, 0, L * (up * t - (up * .55 + .62) * t * t)))
        for j in range(leaflets):
            t0, t1 = .06 + .94 * j / leaflets, .06 + .94 * (j + 1.25) / leaflets; A, B = pt(t0), pt(min(1, t1)); w = W * (sin(pi * min(1, .25 + .72 * (j + .5) / leaflets)) ** .7)
            for g in (-1, 1): e = pt(min(1.06, t1 + .10)) + s * g * w - Vector((0, 0, w * .42)); two(m, [A, B, e] if g < 0 else [B, A, e], 'frond' if i % 3 else 'reed', h * .3)
    for i in range(fruit): q = i * 2.1 + seed - 1.2; m.lathe(c[0] + cos(q) * h * .065, c[1] + sin(q) * h * .065, c[2] - h * .15, [(0, 0), (h * .034, h * .04), (h * .020, h * .11), (0, h * .13)], 5, '#b5621f', k=.1)
def shrub(m, x, y, z, r, seed=0, mat='scrub', n=16, core=True, w=.13, L=.48):
    """a dry desert bush: a low clump with leafy twigs standing out all round"""
    if core: cloud(m, x, y, z + r * .22, r * .66, mat, '#6f5f42', seed, .62, 7, 7, .5)
    for i in range(n): a = i * 2.4 + seed; t = ((i + .5) / n) ** .9; e = .15 + 1.2 * t; d = Vector((cos(a) * cos(e), sin(a) * cos(e), sin(e) * .85)); s = Vector((-sin(a), cos(a), .5 * (-1) ** i)) * r * w; p = Vector((x, y, z + r * .15)) + d * r * .45; two(m, [p - s, p + s, p + d * r * (L + .25 * rnd(i, seed + 4))], mat if i % 3 else 'stubble', r * 2)
def rushes(m, x, y, z, h, n=12, seed=0, r=.03):
    """a clump of reeds: broad blades that lean out, some with brown heads"""
    for i in range(n):
        a = i * 2.4 + seed; q = r * ((i + .5) / n) ** .5; H = h * (.65 + .45 * rnd(i, seed)); X, Y = x + cos(a) * q, y + sin(a) * q; o = H * .22; f = rnd(i, seed + 3) * .7 - .35; s = Vector((cos(f), sin(f), 0)) * .0055; A = Vector((X, Y, z - .002)); B = Vector((X + cos(a) * o * .35, Y + sin(a) * o * .35, z + H * .6)); C = Vector((X + cos(a) * o, Y + sin(a) * o, z + H)); two(m, [A - s, A + s, B + s, B - s], 'reed', .1); two(m, [B - s, B + s, C], 'reed', .1)
        if i % 3 == 0: m.tube([(X, Y, z + H * .2), (X, Y, z + H * 1.02)], .0016, 'reed', 3); m.tube([(X, Y, z + H * 1.0), (X, Y, z + H * 1.0 + .020)], .0045, '#7a4a28', 5)

# ---------- building ----------
def shell(m, w, d, h, mat, top='roofclay', rim=.016, sink=.016, k=.3, taper=.985, cope=None):
    """four walls and a flat roof sunk behind a low parapet, all one piece"""
    a, b = w / 2, d / 2; A, B = a * taper, b * taper; o = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; lo = [(p * a, q * b, 0) for p, q in o]; hi = [(p * A, q * B, h) for p, q in o]; u = [(p * (A - rim), q * (B - rim), h) for p, q in o]; v = [(p * (A - rim), q * (B - rim), h - sink) for p, q in o]
    for i in range(4): j = (i + 1) % 4; m.face([lo[i], lo[j], hi[j], hi[i]], mat, k=k); m.face([hi[i], hi[j], u[j], u[i]], cope or mat, k=k); m.face([v[i], v[j], u[j], u[i]][::-1], mat, k=k)
    m.face(v, top, k=k)

def hut(m, x, y, z, w, d, h, turn=0, mat='limesmall', seed=0, trim='dressed', foot=None, floors=1, beam=True, door=0, wins=1, back=False, rich=True, sink=.016, k=.22):
    """a flat-roofed house for the distance: one-piece walls, real door recess, deep little windows, beam ends. door: where it stands, from -1 to 1, or None"""
    with m.at(x, y, z, turn):
        shell(m, w, d, h, mat, sink=sink, k=k)
        if foot: m.box(0, 0, 0, w * 1.05, d * 1.05, h * .14, foot, k=.2, taper=.97)
        for i in range(4):
            if i == 2 and not back: continue
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                if beam and (i == 0 or rich): beams(m, -a * .42, a * .42, -b / 2 * .987 - .003, h - .0195, max(3, int(a / .040)), .0044, .016)
                for f in range(floors):
                    for q in ((-1, 1) if a > .12 else (0,)):
                        if i == 0 and f == 0 and door is not None and abs(q * .27 - door * .27) < .2: continue
                        if not wins: continue
                        zz = h * (f + .36) / floors; hh = min(.030, h * .26 / (1 if floors == 1 else .80 * floors)); m.box(q * a * .27, -b / 2 * .992, zz, .019, .007, hh, DARK, k=.1)
                        if rich: m.box(q * a * .27, -b / 2 * .992 - .001, zz + hh, .031, .011, .006, trim, k=.1)
        if door is not None: portal(m, door * w * .27, -d / 2 + .003, 0, .034, min(.060, h * .60), trim)

def portal(m, x, y, z, w, h, frame='dressed', leaf='#4a2c1c', arch=False, t=.009, turn=0, deep=.011):
    """a door: two jambs and a lintel (or an arch) standing out of the wall, the leaf set back between them"""
    with m.at(x, y, z, turn):
        if arch: archdoor(m, w, h, frame, leaf, t, deep)
        else: [m.box(q * (w / 2 + t / 2), -deep / 2, 0, t, deep, h, frame, k=.15) for q in (-1, 1)]; m.box(0, -deep * .55, h, w + t * 2.6, deep * 1.2, t * 1.1, frame, k=.15); m.face([(-w / 2, -.0032, 0), (w / 2, -.0032, 0), (w / 2, -.0032, h), (-w / 2, -.0032, h)], leaf, k=.1)
def archdoor(m, w, h, frame, leaf, t, deep, n=6):
    """a round-headed doorway standing out of a wall at y = 0"""
    r = w / 2; s = h - r; inn = [(-r, 0)] + [(-r * cos(pi * i / n), s + r * sin(pi * i / n)) for i in range(n + 1)] + [(r, 0)]; R = r + t; out = [(-R, 0)] + [(-R * cos(pi * i / n), s + R * sin(pi * i / n)) for i in range(n + 1)] + [(R, 0)]
    for (a, b), (c, d) in zip(zip(inn, out), zip(inn[1:], out[1:])):
        m.face([(b[0], -deep, b[1]), (a[0], -deep, a[1]), (c[0], -deep, c[1]), (d[0], -deep, d[1])], frame, k=.15); m.face([(b[0], .002, b[1]), (b[0], -deep, b[1]), (d[0], -deep, d[1]), (d[0], .002, d[1])], frame, k=.15); m.face([(a[0], -deep, a[1]), (a[0], .002, a[1]), (c[0], .002, c[1]), (c[0], -deep, c[1])], frame, k=.15)
    m.face([(p[0], -.0032, p[1]) for p in inn[::-1]], leaf, k=.1)

def teeth(m, w, d, z, h, mat, n=3, t=.016, style='block', k=.25, x=0, y=0, e=None, ny=None):
    """battlements round a flat top, one on every corner. e: size of a tooth"""
    for s in range(4):
        a, b, c = (w, d, n) if s % 2 == 0 else (d, w, ny or n); e_ = e or a / (2 * c - 1)
        with m.at(x, y, z, s * pi / 2):
            for i in range(c - 1):
                X = -a / 2 + e_ / 2 + (a - e_) * i / (c - 1); cor = i == 0
                if style == 'step': m.box(X, -b / 2 + (e_ if cor else t) / 2, 0, e_, e_ if cor else t, h * .5, mat, k=k); m.box(X, -b / 2 + (e_ if cor else t) / 2, h * .5, e_ * .52, e_ * .52 if cor else t, h * .5, mat, k=k)
                else: m.box(X, -b / 2 + (e_ if cor else t) / 2, 0, e_, e_ if cor else t, h, mat, k=k)

def slit(m, x, y, z, w=.010, h=.040, turn=0):
    with m.at(x, y, z, turn): m.box(0, 0, 0, w, .006, h, DARK, k=.1)

def turret(m, x, y, w, h, d=None, z=0, mat='lime', n=3, mh=.032, style='block', talus=.34, spread=1.22, band='dressed', slits=(.50, .72), top='paving', k=.19, t=.016, out=1.08, turn=0, cols=None):
    """a square tower: wide sloping foot, straight shaft, a moulded head with battlements; its top is open"""
    d = d or w
    with m.at(x, y, z, turn):
        for (a0, b0, z0), (a1, b1, z1), q in (((w * spread, d * spread * 1.0, -.002), (w, d, h * talus), mat), ((w, d, h * talus), (w * .97, d * .97, h - .020), mat), ((w * .97, d * .97, h - .020), (w * out, d * out, h - .012), band), ((w * out, d * out, h - .012), (w * out, d * out, h), mat)):
            o = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
            for i in range(4): p, r = o[i], o[(i + 1) % 4]; m.face([(p[0] * a0 / 2, p[1] * b0 / 2, z0), (r[0] * a0 / 2, r[1] * b0 / 2, z0), (r[0] * a1 / 2, r[1] * b1 / 2, z1), (p[0] * a1 / 2, p[1] * b1 / 2, z1)], q, k=k)
        m.face([(p * w * out / 2, q * d * out / 2, h) for p, q in o], top, k=k * .8); teeth(m, w * out, d * out, h - .001, mh, mat, n, t, style, k, ny=max(2, round(n * d / w)))
        for f in slits:
            for i in (0, 1, 3):
                a, b = (w, d) if i % 2 == 0 else (d, w); c = cols or (2 if a > .15 else 1)
                with m.at(0, 0, 0, i * pi / 2): [slit(m, (j - (c - 1) / 2) * a * .42, -b / 2 * .982, h * f) for j in range(c)]

def drum(m, x, y, r, h, z=0, mat='lime', n=8, mh=.032, seg=16, talus=.34, spread=1.22, band='dressed', top='paving', k=.20, slits=(.48, .72), t=.016):
    """a round tower with the same foot and head"""
    R = r * 1.08; m.lathe(x, y, z, [(r * spread, -.002), (r, h * talus), (r * .97, h - .022), (R, h - .013), (R, h), (0, h)], seg, mat, k=k, mats=[mat, mat, band, mat, top])
    for i in range(n):
        a = (i + .5) * 2 * pi / n
        with m.at(x + cos(a) * (R - t / 2 - .001), y + sin(a) * (R - t / 2 - .001), z + h - .001, a + pi / 2): m.box(0, 0, 0, 2 * pi * R / n * .56, t, mh, mat, k=k)
    for f in slits: [slit(m, x + cos(a) * r * .978, y + sin(a) * r * .978, z + h * f, turn=a + pi / 2) for a in (-pi / 2 - .9, -pi / 2, -pi / 2 + .9)]

def curtain(m, x0, y0, x1, y1, h, t=.045, mat='limesmall', z=0, step=.058, mh=.026, k=.19, style='block', foot=True, walk='paving'):
    """a wall between two towers, battlements on the outer (right-hand) edge, a walk behind them"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        a, b = L / 2, t / 2; f = t * .45 if foot else 0
        m.face([(-a, -b - f, -.002), (a, -b - f, -.002), (a, -b, h * .36), (-a, -b, h * .36)], mat, k=k); m.face([(-a, -b, h * .36), (a, -b, h * .36), (a, -b, h), (-a, -b, h)], mat, k=k); m.face([(a, b, -.002), (-a, b, -.002), (-a, b, h), (a, b, h)], mat, k=k); m.face([(-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h)], walk, k=k * .8)
        m.face([(-a, b, -.002), (-a, -b, -.002), (-a, -b, h), (-a, b, h)], mat, k=k); m.face([(a, -b, -.002), (a, b, -.002), (a, b, h), (a, -b, h)], mat, k=k); n = max(1, round(L / step)); e = L / n
        for i in range(n):
            X = -a + e * (i + .5)
            if style == 'step': m.box(X, -b + .007, h - .001, e * .66, .014, mh * .5, mat, k=k); m.box(X, -b + .007, h + mh * .5, e * .34, .014, mh * .5, mat, k=k)
            else: m.box(X, -b + .007, h - .001, e * .58, .014, mh, mat, k=k)

def ruin(m, x0, y0, x1, y1, h, t=.045, mat='limerough', seed=0, lo=.3, n=9, door=None, k=.22):
    """a broken wall: a thick stretch of stones whose top has fallen in steps. door: (place 0..1, width, height)"""
    L = math.hypot(x1 - x0, y1 - y0); H = [h * (lo + (1 - lo) * max(0, min(1, .5 + 1.1 * fbm(i * .33, seed * 2.1, 0, seed)))) for i in range(n)]; H = [round(v / .018) * .018 + .004 for v in H]
    if door: H = [h * max(v / h, .94) if abs((i + .5) / n - door[0]) < door[1] / L * .5 + .09 else v for i, v in enumerate(H)]
    pts = [(-L / 2, 0), (L / 2, 0)]
    for i in reversed(range(n)): a, b = -L / 2 + L * (i + 1) / n, -L / 2 + L * i / n; pts += [(a, H[i]), (b, H[i])] if i == n - 1 or abs(H[i] - H[i + 1]) > .001 else [(b, H[i])]
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, 0, math.atan2(y1 - y0, x1 - x0)):
        with m.at(0, -t / 2, -.001): m.slab(pts, [rarch(door[1], door[2] - door[1] / 2, 7, 0, -L / 2 + L * door[0])] if door else [], t, mat, k=k)
    for i in range(3): f = rnd(i, seed + 3); boulder(m, x0 + (x1 - x0) * f + .02, y0 + (y1 - y0) * f - t * (1.0 + .6 * rnd(i, seed)), 0, .016 + .010 * rnd(i, seed + 1), 'dressed', i + seed)

def drystone(m, x0, y0, x1, y1, h=.024, t=.018, mat='limerough'):
    """a low field wall"""
    L = math.hypot(x1 - x0, y1 - y0); m.box((x0 + x1) / 2, (y0 + y1) / 2, -.001, L, t * 1.3, h, mat, k=.13, turn=math.atan2(y1 - y0, x1 - x0), taper=.9 if L < .1 else .97)
def heap(m, x, y, z, r, h, mat='wheat', seed=0, seg=10): m.lathe(x, y, z - .002, [(r, 0), (r * .82, h * .4), (r * .42, h * .82), (0, h)], seg, mat, k=.1, plan=lambda a: 1 + .09 * sin(a * 3 + seed) + .06 * sin(a * 5 + seed * 2))
def sheaf(m, x, y, z, h=.045, seed=0):
    """a bound sheaf: spreading foot, tight band, a shock of ears"""
    m.lathe(x, y, z - .001, [(h * .27, 0), (h * .15, h * .42), (h * .17, h * .50), (h * .33, h * .80), (h * .22, h * 1.02), (0, h * 1.10)], 7, 'wheat', k=.07, plan=lambda a: 1 + .13 * sin(a * 3 + seed), mats=['stubble', '#8a5a30', 'wheat', 'wheat', 'wheat'])
def fire(m, x, y, z=0, r=.022):
    for i in range(7): a = i * 2 * pi / 7; m.bush(x + cos(a) * r, y + sin(a) * r, z, r * .34, '#6a5a4c', i, seg=5)
    m.lathe(x, y, z, [(r * .85, .002), (r * .5, .007), (0, .009)], 7, 'ember', k=.05); m.lathe(x, y, z + .005, [(r * .36, 0), (r * .30, .012), (0, .034)], 5, '#f0a030', k=.1)

# ---------- life in camp, field and fort ----------
def shade(m, x, y, z, w, d, h, mat='madder', turn=0, post='cedar', nu=4):
    """a striped cloth on four posts, sagging between them, with a hanging edge in front"""
    with m.at(x, y, z, turn):
        for p in (-1, 1):
            for q in (-1, 1): m.tube([(p * w * .47, q * d * .46, 0), (p * w * .47, q * d * .46, h + (.014 if q > 0 else 0))], .0045, post, 5, k=.1)
        f = lambda u, v: (-w / 2 + w * u, -d / 2 + d * v, h + .003 + .015 * v - .012 * sin(pi * u) * (.4 + .6 * v)); uv = (round(w / .11) or 1, max(.6, d / .11)); m.mesh(f, nu, 2, mat, uv=uv); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .003))(f(1 - u, v)), nu, 2, mat, uv=uv)
        for i in range(nu * 2): a, b = f(i / nu / 2, 0), f((i + 1) / nu / 2, 0); two(m, [(a[0], a[1], a[2]), ((a[0] + b[0]) / 2, a[1] - .002, a[2] - .016), (b[0], b[1], b[2])], mat, .13)

def blacktent(m, x, y, z, w=.34, d=.20, h=.115, turn=0, poles=3, rugs=('madder', 'indigo'), mat='goat', inside=True):
    """a long low goat-hair tent open at the front: its roof peaks over the poles and sags between them, guy ropes before and behind, a bright dividing cloth, rugs and cushions"""
    with m.at(x, y, z, turn):
        n = (poles - 1) * 4; top = lambda u: h * (1 - .24 * (1 - cos(u * (poles - 1) * 2 * pi)) / 2 - .10 * (2 * u - 1) ** 2); wav = lambda u: .5 - .5 * cos(u * (poles - 1) * 2 * pi)
        def f(u, v):
            X = -w / 2 + w * u
            if v < .375: t = v / .375; return (X, -d * .5 + d * .34 * t + d * .05 * wav(u) * (1 - t), h * .66 - h * .10 * wav(u) + (top(u) - h * .66 + h * .10 * wav(u)) * t ** .85)
            t = (v - .375) / .625; return (X * (1 + .05 * t), -d * .16 + d * .66 * t, top(u) * (1 - t) + h * .03 * t - h * .11 * sin(t * pi) * (1 - .3 * wav(u)))
        m.mesh(f, n, 8, mat, k=.3, uv=(w / .26, d / .17)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .004))(f(1 - u, v)), n, 4, mat, k=.3, uv=(w / .26, d / .17))
        for s in (-1, 1): P = [f(0 if s < 0 else 1, v) for v in (0, .375, .6, .8, 1)]; two(m, [(P[0][0], P[0][1] + .01, .001)] + [(p[0], p[1], p[2]) for p in P[:1] + P[1:-1]] + [(P[-1][0], P[-1][1], .001)], mat, .26)
        for i in range(poles):
            X = (-.5 + i / (poles - 1)) * w * .97; m.tube([(X, -d * .5, 0), (X, -d * .497, h * .66)], .0050, 'cedarpale', 5, k=.1)
            m.tube([(X, -d * .5, h * .655), (X * 1.06, -d * .5 - h * .62, .001)], .0019, '#cdb88c', 3); m.tube([(X, d * .32, h * .30), (X * 1.06, d * .5 + h * .36, .001)], .0019, '#cdb88c', 3); m.tube([(X * 1.06, -d * .5 - h * .62, -.002), (X * 1.06, -d * .5 - h * .62 - .006, .013)], .0030, 'cedar', 4)
        if inside:
            two(m, [(w * .10, -d * .40, .001), (w * .10, d * .30, .001), (w * .10, d * .24, h * .34), (w * .10, -d * .15, h * .84), (w * .10, -d * .40, h * .60)], 'saffron', .10)
            m.box(-w * .20, -d * .22, 0, w * .52, d * .62, .005, rugs[0], k=.12); m.box(w * .30, -d * .22, 0, w * .34, d * .62, .005, rugs[1], k=.12)
            for i in range(3): m.box(-w * .36 + i * w * .15, d * .02, .004, w * .12, .026, .020, ('saffron', 'linen', 'madder')[i], k=.09, bev=.005)

def falcon(m, x, y, z, turn=0, k=1, perch=True):
    """a saker falcon upright on a turned wooden block: pale barred breast, dark folded wings, hooked beak"""
    with m.at(x, y, z, turn, k):
        if perch: m.lathe(0, 0, 0, [(.016, -.001), (.014, .006), (.006, .010), (.006, .034), (.0135, .042), (.0135, .048), (0, .048)], 8, 'cedarpale', k=.1); m.ring(0, 0, .038, .0120, .0025, .007, 8, '#a8322a', .1); z0 = .048
        else: z0 = 0
        for q in (-1, 1): m.tube([(.001, q * .0042, z0), (0, q * .0045, z0 + .008)], .0020, '#e0a030', 4)
        loft(m, [(-.016, z0 - .008, .0015, .0035), (-.011, z0 + .006, .0045, .0055), (-.005, z0 + .016, .0095, .0095), (-.001, z0 + .030, .0105, .0105), (.001, z0 + .040, .0068, .0070), (.003, z0 + .046, .0066, .0070), (.0055, z0 + .0525, .0030, .0036)], lambda i, s: '#efe0c0' if s < .1 and i > 1 else '#6b4a32', 8)
        for q in (-1, 1): two(m, [(.003, q * .0108, z0 + .037), (-.007, q * .0118, z0 + .034), (-.019, q * .0045, z0 - .004), (-.004, q * .0112, z0 + .014)], '#4a3222', .1); m.bush(.0068, q * .0052, z0 + .0455, .0015, DARK, 0, seg=4)
        m.tube([(.008, 0, z0 + .046), (.0135, 0, z0 + .0435)], .0024, '#3a3028', 4, r1=.0006)

def legionary(m, x, y, z, turn=0, c='#a8322a', h=.085, officer=False, spear=True):
    """a soldier of about A.D. 300 facing -y: pale tunic, trousers, a ridged helmet, a big oval shield, a thick spear"""
    with m.at(x, y, z, turn, h / .085):
        for q in (-1, 1): m.tube([(q * .0068, -.003 * q, 0), (q * .0068, 0, .026)], .0050, '#5a4434', 5)
        m.lathe(0, 0, .022, [(.0155, 0), (.0115, .018), (.0160, .038), (.0060, .046)], 7, '#efe2c4' if not officer else c, k=.1); m.lathe(0, 0, .038, [(.0128, 0), (.0128, .0045)], 7, '#5a3a24', k=.1)
        m.lathe(0, -.001, .066, [(.0055, 0), (.0088, .007), (.0078, .013)], 6, '#a8734c', k=.1); m.lathe(0, .0008, .0725, [(.0112, 0), (.0104, .007), (.0060, .013), (0, .0145)], 7, '#b9a27a', k=.1); m.box(0, .001, .0815, .0032, .021, .0075, '#8a6a38' if not officer else c, k=.1)
        if officer: m.tube([(.018, 0, .060), (.026, -.012, .050), (.030, -.018, .064)], .0050, c, 5); m.tube([(-.016, 0, .060), (-.020, -.004, .036)], .0050, c, 5); two(m, [(-.013, .010, .062), (.013, .010, .062), (.018, .018, .012), (-.018, .018, .012)], c, .1); m.tube([(.031, -.019, .040), (.030, -.018, .092)], .0026, '#6a4a30', 4); return
        o = [(-.006 + .0155 * cos(a), .040 + .0235 * sin(a)) for a in [2 * pi * i / 10 for i in range(10)]]
        m.face([(p[0], -.0195, p[1]) for p in o], c, k=.1); [m.face([(o[i][0], -.0195, o[i][1]), (o[i][0], -.0155, o[i][1]), (o[(i + 1) % 10][0], -.0155, o[(i + 1) % 10][1]), (o[(i + 1) % 10][0], -.0195, o[(i + 1) % 10][1])], '#e0a030', k=.1) for i in range(10)]; m.face([(p[0], -.0155, p[1]) for p in o[::-1]], '#5a3a24', k=.1)
        m.tube([(-.006, -.019, .040), (-.006, -.0245, .040)], .0050, '#e0b050', 6, r1=.002)
        if spear: m.tube([(.0185, -.006, 0), (.0185, -.006, .118)], .0021, '#8a6238', 4); m.lathe(.0185, -.006, .114, [(.0015, 0), (.0042, .006), (0, .020)], 4, '#c9c0b0', k=.1); m.tube([(.0160, 0, .060), (.0190, -.006, .046)], .0048, '#efe2c4', 5)

def crop(m, x0, y0, x1, y1, h, mat='wheat', nu=8, nv=4, seed=0, ragged=.35):
    """a standing strip of grain: a thick rough-topped block of stalks"""
    f = lambda u, v: (x0 + (x1 - x0) * u + (.006 * (rnd(u * 97, seed) - .5) if 0 < u < 1 else 0), y0 + (y1 - y0) * v, h * (1 - ragged * rnd(round(u * nu) * 13 + round(v * nv), seed)))
    m.mesh(f, nu, nv, mat, k=.10); g = lambda P: [m.face([(a[0], a[1], -.002), (b[0], b[1], -.002), b, a], mat, k=.10) for a, b in zip(P, P[1:])]
    g([f(i / nu, 0) for i in range(nu + 1)]); g([f(1, j / nv) for j in range(nv + 1)]); g([f(1 - i / nu, 1) for i in range(nu + 1)]); g([f(0, 1 - j / nv) for j in range(nv + 1)])
def furrows(m, x0, y0, x1, y1, n=7, h=.010, mat='earth', part=1):
    """ploughed ground: ridges that run along x"""
    for i in range(n):
        a, b = y0 + (y1 - y0) * i / n, y0 + (y1 - y0) * (i + 1) / n; c = (a + b) / 2; X0, X1 = x0 + .012 * rnd(i, 3), x1 - .012 * rnd(i, 5)
        m.face([(X0, a, -.002), (X1, a, -.002), (X1 - .006, c, h), (X0 + .006, c, h)], mat, k=.16); m.face([(X1, b, -.002), (X0, b, -.002), (X0 + .006, c, h), (X1 - .006, c, h)], mat, k=.16); m.face([(X1, a, -.002), (X1, b, -.002), (X1 - .006, c, h)], mat, k=.16); m.face([(X0, b, -.002), (X0, a, -.002), (X0 + .006, c, h)], mat, k=.16)
def plough(m, x, y, z=0, turn=0, k=1):
    """a yoke of oxen and the ploughman behind, going toward +x"""
    with m.at(x, y, z, turn, k):
        for q in (-1, 1): quad(m, .050, q * .030, 0, 0, 1.0, 'ox', None if q < 0 else '#c9a071', horns='ox')
        m.tube([(.098, -.046, .088), (.098, .046, .088)], .0042, 'cedar', 5, k=.1); m.tube([(.098, 0, .086), (-.020, 0, .030), (-.058, 0, .006)], .0038, 'cedar', 5, k=.1); m.tube([(-.040, 0, .004), (-.060, 0, .016), (-.088, 0, .060)], .0042, 'cedar', 5, k=.1); man(m, -.106, 0, 0, 4, .085, pi / 2, 'reins')
def basket(m, x, y, z, r, fill, seed=0): m.lathe(x, y, z, [(r * .72, 0), (r, r * .75), (r * .86, r * .78)], 8, '#b98b4e', k=.1); m.lathe(x, y, z + r * .70, [(r * .88, 0), (r * .5, r * .42), (0, r * .56)], 7, fill, k=.08)
def volute(m, x, y, z, w, h, d=.012):
    """the curling stone capital of the Iron Age kingdoms east of the Jordan: two scrolls springing from a triangle"""
    for q in (-1, 1): m.tube([(x + q * w * .30, y - d, z + h * .5), (x + q * w * .30, y, z + h * .5)], h * .48, 'dressed', 9, k=.1); m.tube([(x + q * w * .30, y - d - .003, z + h * .5), (x + q * w * .30, y - d + .001, z + h * .5)], h * .20, '#a8322a', 7, k=.1)
    m.box(x, y - d / 2, z + h * .9, w, d * 1.3, h * .28, 'dressed', k=.1); m.box(x, y - d / 2, z, w * .34, d, h, 'dressed', k=.1)

# ---------- the small shared pieces ----------
def small(name, smooth=58): m = Model(name); m.smooth = smooth; return m

def olivetree():
    """an old olive tree"""
    m = small('olivetree', 75); olive2(m, 0, 0, 0, .31, 2, 12, 7); return m, 256
def oaktree():
    """an evergreen oak of the northern hills"""
    m = small('oaktree', 75); oak2(m, 0, 0, 0, .30, 4, 12, 7); return m, 256
def acaciatree():
    """an umbrella thorn of the desert valleys"""
    m = small('acaciatree', 75); acacia2(m, 0, 0, 0, .28, 1, 9, 6); return m, 256
def palmtree():
    """a date palm"""
    m = small('palmtree', 50); datepalm(m, 0, 0, 0, .43, 1, 14, 5); return m, 256
def scrubs():
    """dry desert bushes among a few stones"""
    m = small('scrubs', 70)
    for i, (x, y, r) in enumerate([(-.055, .015, .038), (.045, .030, .030), (.018, -.038, .033)]): shrub(m, x, y, 0, r, i, ('scrub', 'acacia', 'scrub')[i], 15, True, .10, .34)
    for x, y, r, s in [(-.012, .012, .014, 1), (.078, -.018, .012, 2), (-.070, -.034, .010, 3)]: m.lathe(x, y, -.003, [(r, 0), (r * .92, r * .6), (0, r * 1.0)], 6, 'flint', k=.1, plan=lambda a: 1 + .2 * sin(a * 2 + s))
    return m, 256

def caravan():
    """five loaded camels roped nose to tail behind a leader with a staff, one rider: it moves along the road, so there is no ground under it"""
    m = small('caravan', 62); k = .80; X = [.285, .105, -.075, -.255, -.435]; L = ['bales', 'saddle', 'jars', 'bales', 'sacks']; C = [0, 1, 2, 4, 3]; P = ['walk', 'walk2', 'walk', 'walk2', 'walk']
    for i in range(5): dromedary(m, X[i], .006 * (-1) ** i, .0005, .03 * (-1) ** i, k, L[i], 1 if i == 1 else None, P[i], C[i])
    man(m, .455, -.006, .0005, 0, .094, pi / 2, 'staff'); m.tube([(.441, .010, .048), (.428, .006, .098), (.285 + .155 * k, 0, .165 * k)], .0019, '#d9c49a', 3)
    for i in range(4): a = X[i] - .078 * k; b = X[i + 1] + .156 * k; m.tube([(a, 0, .108 * k), ((a + b) / 2, 0, .104 * k), (b, 0, .158 * k)], .0019, '#d9c49a', 3)
    return m, 1024

def hut1():
    """a stone farmhouse in few pieces, for the many that gather round the towns"""
    m = small('hut1', 40); hut(m, .035, .03, 0, .145, .125, .140, 0, 'limesmall', 1, door=-1, rich=False); hut(m, -.088, .04, 0, .105, .105, .078, 0, 'dressed', 2, door=1, wins=0, rich=False); return m, 256
def hut2():
    """a plastered house with an upper room and a striped shade, in few pieces"""
    m = small('hut2', 40); hut(m, 0, .01, 0, .185, .140, .092, 0, 'limewash', 3, door=-1, rich=False)
    hut(m, .042, .032, .078, .088, .080, .066, 0, 'limewash', 4, door=-.6, wins=0, rich=False); f = lambda u, v: (-.085 + .078 * u, -.05 + .1 * v, .128 - .008 * sin(pi * u) + .01 * v); m.mesh(f, 2, 1, 'madder', uv=(.8, .9)); return m, 256
def house1():
    """a limestone farmstead: a two-storey house, a low byre with an outside stair, a walled yard with a tree and jars"""
    m = small('house1', 40); hut(m, .035, .045, 0, .145, .115, .150, 0, 'limesmall', 1, floors=2, door=-1, foot='limefield')
    hut(m, -.088, .050, 0, .105, .100, .078, 0, 'limesmall', 2, door=1, wins=0, rich=False); drystone(m, -.138, -.002, -.138, -.085, .034, .014); drystone(m, -.138, -.085, -.050, -.085, .030, .014); drystone(m, .012, -.085, .112, -.085, .030, .014); drystone(m, .112, -.085, .112, -.014, .034, .014)
    for i in range(4): m.box(.118 + .0, -.005 + .024 * i, 0, .022, .024, .020 * (i + 1), 'limesmall', 'paving', k=.2)
    jar(m, -.060, -.018, 0, .036); jar(m, -.036, -.026, 0, .028); cloud(m, .078, -.048, .052, .030, 'olive', 'scrub', 1, .85, 6, 7, .5); m.tube([(.078, -.048, 0), (.080, -.048, .04)], .006, '#7c674d', 5); return m, 512
def house2():
    """a pair of plastered village houses, one with an upper room, one with a striped shade on the roof"""
    m = small('house2', 40); hut(m, -.072, .030, 0, .130, .120, .088, .05, 'limewash', 3, door=-1, foot='limefield')
    with m.at(-.072, .030, 0, .05): hut(m, .020, .022, .070, .072, .070, .066, 0, 'limewash', 4, door=-.6, wins=0, rich=False)
    hut(m, .080, .010, 0, .125, .110, .098, -.10, 'mudwash', 5, door=1, foot='limefield')
    with m.at(.080, .010, .080, -.10):
        for p in (-1, 1):
            for q in (-1, 1): m.tube([(p * .046, q * .034 + .006, 0), (p * .046, q * .034 + .006, .060)], .0036, 'cedar', 4)
        f = lambda u, v: (-.054 + .108 * u, -.036 + .084 * v, .062 - .010 * sin(pi * u) + .004 * v); m.mesh(f, 4, 1, 'madder', uv=(1, .75)); m.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - .003))(f(1 - u, v)), 4, 1, 'madder', uv=(1, .75))
    jar(m, .006, -.050, 0, .034); jar(m, -.016, -.056, 0, .026, mat='terracotta'); m.box(.120, -.060, 0, .046, .018, .014, 'limesmall', k=.2); return m, 512
def house3():
    """a dark basalt house of the north-east: pale lintels, a stair of stones set in the wall, a little court"""
    m = small('house3', 40); hut(m, .010, .050, 0, .170, .105, .112, 0, 'basalt', 7, trim='basaltpale', door=0, foot='basaltrough', beam=False); hut(m, .075, .060, .096, .060, .070, .058, 0, 'basalt', 8, trim='basaltpale', door=None, wins=0, rich=False, beam=False)
    hut(m, -.108, -.010, 0, .075, .130, .070, 0, 'basaltrough', 9, trim='basaltpale', door=0, wins=0, rich=False, beam=False); m.box(.010, -.004, .100, .174, .008, .008, 'basaltpale', k=.2)
    for i in range(5): m.box(.100 + .014, .012 + .0185 * i, .012 + .018 * i, .024, .017, .008, 'basaltpale', k=.2)
    drystone(m, .100, -.010, .100, -.078, .032, .016, 'basaltrough'); drystone(m, .100, -.078, .006, -.078, .028, .016, 'basaltrough'); jar(m, .068, -.030, 0, .034); jar(m, .046, -.024, 0, .026); return m, 512

def village():
    """a cluster of five houses round a lane, an old olive, a threshing floor with an ox drawing the sledge"""
    m = small('village', 40)
    hut(m, -.190, .120, 0, .140, .110, .092, .10, 'limewash', 1, door=-1, foot='limefield', rich=False); hut(m, -.020, .150, 0, .135, .115, .145, -.04, 'limesmall', 2, floors=2, door=1, foot='limefield', rich=False); hut(m, .165, .125, 0, .150, .110, .088, -.12, 'mudwash', 3, door=-1, foot='limefield', rich=False)
    hut(m, -.265, -.025, 0, .110, .120, .078, .25, 'mudwash', 4, door=1, rich=False); hut(m, .275, .000, 0, .115, .120, .096, -.25, 'limewash', 5, door=-1, foot='limefield', rich=False)
    with m.at(.165, .125, .072, -.12): shade(m, .018, .012, 0, .088, .070, .050, 'madder', nu=3)
    with m.at(-.190, .120, .076, .10): hut(m, .030, .018, 0, .068, .066, .058, 0, 'limewash', 6, door=0, wins=0, rich=False, beam=False)
    olive2(m, -.100, .020, 0, .165, 1, 7, 5); m.lathe(.055, -.085, 0, [(.112, -.003), (.108, .006), (0, .0075)], 18, 'stubble', k=.15); heap(m, .088, -.052, .005, .034, .040, 'wheat', 1)
    quad(m, .050, -.118, .007, .25, .80, 'ox', horns='ox'); m.box(-.020, -.134, .008, .040, .026, .005, 'cedar', k=.1, turn=.25); man(m, -.020, -.134, .013, 3, .070, pi / 2 + .25, 'reins'); man(m, -.145, -.065, 0, 0, .075, .4, 'jar'); sheaf(m, .135, -.110, .003, .036, 1); sheaf(m, .150, -.080, .003, .034, 2)
    jar(m, .005, .070, 0, .034); jar(m, .215, .045, 0, .030); return m, 512
def town():
    """a small walled market town: a low front wall with a twin-towered gate to the south, close houses, a shaded market, a tall pillared hall at the back"""
    m = small('town', 42); P = [(-.340, -.200), (-.400, .060), (-.270, .290), (.270, .290), (.400, .060), (.340, -.200)]; M_ = 'limesmall'
    curtain(m, -.340, -.200, -.085, -.235, .078, .034, M_, step=.050, mh=.020); curtain(m, .085, -.235, .340, -.200, .078, .034, M_, step=.050, mh=.020)
    curtain(m, -.400, .060, -.340, -.200, .088, .034, M_, step=.062, mh=.020); curtain(m, .340, -.200, .400, .060, .088, .034, M_, step=.062, mh=.020); curtain(m, -.270, .290, -.400, .060, .100, .034, M_, step=.066, mh=.020); curtain(m, .400, .060, .270, .290, .100, .034, M_, step=.066, mh=.020); curtain(m, .270, .290, -.270, .290, .110, .034, M_, step=.20, mh=.020)
    for q in (-1, 1): turret(m, q * .085, -.235, .078, .140, mat='limebig', n=2, mh=.024, slits=(.62,)); turret(m, q * .340, -.200, .080, .125, mat='limebig', n=2, mh=.022, slits=(.60,), turn=-q * .1); turret(m, q * .400, .060, .078, .135, mat='limebig', n=2, mh=.022, slits=(.60,)); turret(m, q * .270, .290, .084, .160, mat='limebig', n=2, mh=.022, slits=(.60,))
    m.box(0, -.235, .070, .100, .050, .034, M_, 'paving', k=.2); [m.box(u, -.253, .104, .020, .014, .020, M_, k=.2) for u in (-.032, 0, .032)]; [m.box(q * .040, -.235, 0, .018, .050, .072, M_, k=.2) for q in (-1, 1)]
    with m.at(0, -.262, 0): archdoor(m, .050, .066, 'dressed', DARK, .010, .008)
    two(m, [(-.016, -.2635, .103), (.016, -.2635, .103), (.016, -.2635, .078), (0, -.2635, .070), (-.016, -.2635, .078)], 'madder', .06)
    # the hall
    with m.at(0, .185, 0):
        m.box(0, 0, 0, .250, .150, .030, 'limebig', 'paving', k=.2, taper=.98); m.box(0, .020, .028, .220, .104, .165, 'limebig', k=.24); m.box(0, -.052, .140, .232, .040, .016, 'dressed', k=.2); hut(m, 0, .020, .180, .228, .112, .034, 0, 'dressed', 1, door=None, wins=0, beam=False, rich=False, sink=.012)
        for i in range(4): x = -.096 + .064 * i; m.lathe(x, -.056, .028, [(.0125, 0), (.0125, .006), (.0085, .010), (.0078, .094), (.0135, .106), (.0135, .113)], 8, 'dressed', k=.1)
        portal(m, 0, -.0295, .028, .044, .076, 'dressed'); [m.box(0, -.080 - .012 * i, 0, .11, .014, .024 - .008 * i, 'dressed', k=.1) for i in range(3)]; [two(m, [(q * .074 - .014, -.0345, .126), (q * .074 + .014, -.0345, .126), (q * .074 + .014, -.0345, .062), (q * .074 - .014, -.0345, .062)], 'madder', .07) for q in (-1, 1)]
        teeth(m, .228, .112, .213, .018, 'dressed', 6, .012, ny=3)
    for i, (x, y, w, d, h, t, mat, f, s) in enumerate([(-.225, .165, .125, .100, .088, .12, 'limewash', 1, -1), (.225, .165, .120, .105, .130, -.12, 'mudwash', 2, 1), (-.300, .040, .110, .105, .082, .12, 'mudwash', 1, 1), (.300, .035, .112, .105, .086, -.15, 'limewash', 1, -1), (-.168, .040, .105, .095, .128, .0, 'limewash', 2, 1), (.160, .035, .105, .092, .084, .0, 'dressed', 1, -1), (-.262, -.095, .115, .088, .076, -.1, 'limewash', 1, 1), (.262, -.095, .110, .090, .080, .1, 'mudwash', 1, -1)]):
        hut(m, x, y, 0, w, d, h, t, mat, i + 1, floors=f, door=s, rich=False, beam=i % 2 == 0)
    shade(m, -.105, -.090, 0, .080, .056, .056, 'madder', nu=3); shade(m, .105, -.088, 0, .080, .056, .056, 'indigo', nu=3)
    for q in (-1, 1): m.box(q * .105, -.084, 0, .064, .030, .020, 'cedarpale', k=.1); [m.bush(q * .105 - .022 + .022 * i, -.086, .020, .011, ('#c9852c', '#6f8a4a', '#a8322a')[i], i, seg=5) for i in range(3)]
    man(m, -.010, -.060, 0, 0, .070, .5); man(m, .022, -.020, 0, 1, .070, -.6, 'basket'); datepalm(m, .012, .060, 0, .17, 2, 9, 3, 0); return m, 1024

def castle1():
    """the player's stronghold: a Moabite fort of the Iron Age. Square towers with stepped battlements on a sloping stone rampart, scrolled capitals at the gate, a tall square keep with an open top"""
    m = small('castle1', 40); M_ = 'limebig'; st = 'step'
    # the rampart that lifts the inner fort
    o = [(-.255, -.085), (.255, -.085), (.275, .285), (-.275, .285)]; lo = [(-.300, -.135), (.300, -.135), (.325, .330), (-.325, .330)]; H = .070
    for i in range(4): a, b, c, d = lo[i], lo[(i + 1) % 4], o[(i + 1) % 4], o[i]; m.face([(*a, -.002), (*b, -.002), (*c, H), (*d, H)], 'limerough', k=.20)
    m.face([(*p, H) for p in o], 'paving', k=.17)
    # lower court
    for q in (-1, 1):
        curtain(m, *((-.355, -.285, -.090, -.285) if q < 0 else (.090, -.285, .355, -.285)), .100, .040, M_, step=.060, mh=.026, style=st); curtain(m, *((-.335, .130, -.355, -.285) if q < 0 else (.355, -.285, .335, .130)), .100, .040, M_, step=.066, mh=.026, style=st)
        turret(m, q * .355, -.285, .100, .165, mat=M_, n=3, mh=.030, style=st, slits=(.62,)); turret(m, q * .088, -.290, .092, .205, mat=M_, n=3, mh=.030, style=st, slits=(.66,)); turret(m, q * .262, .225, .115, .275, mat=M_, n=3, mh=.032, style=st, slits=(.58, .76), spread=1.3)
        curtain(m, *((-.262, -.085, -.050, -.085) if q < 0 else (.050, -.085, .262, -.085)), .070, .034, M_, H - .006, .056, .024, style=st, foot=False); turret(m, q * .262, -.085, .088, .195, mat=M_, n=3, mh=.028, style=st, slits=(.72,), spread=1.3)
    curtain(m, .262, .262, -.262, .262, .130, .036, M_, H - .006, .30, .020, foot=False); [curtain(m, *a, .085, .034, M_, H - .006, .075, .024, style=st, foot=False) for a in ((-.262, .225, -.262, -.085), (.262, -.085, .262, .225))]
    # gate
    m.box(0, -.285, .100, .100, .060, .042, M_, 'paving', k=.24); [m.box(u, -.308, .142, .022, .014, .024, M_, k=.2) for u in (-.030, .0, .030)]
    with m.at(0, -.312, 0): m.slab(rect(-.046, 0, .046, .102), [rect(-.028, 0, .028, .072)], .022, 'dressed', k=.2, back='#4a2c1c')
    for q in (-1, 1): m.box(q * .037, -.317, 0, .014, .010, .070, 'dressed', k=.1); volute(m, q * .037, -.312, .070, .030, .018)
    # steps up to the inner gate
    for i in range(6): m.box(0, -.150 + .0125 * i, 0, .072, .0135, .0115 * (i + 1), 'dressed', k=.15)
    for q in (-1, 1): m.box(q * .042, -.085, H - .004, .022, .044, .088, M_, k=.2)
    m.box(0, -.085, H + .078, .106, .044, .022, M_, 'paving', k=.2)
    # keep
    turret(m, 0, .105, .205, .480, .190, mat=M_, n=4, mh=.040, style=st, talus=.26, spread=1.24, slits=(.765,), cols=3, t=.018); slit(m, 0, .0075, .262, .016, .042); m.box(0, .105, .418, .207, .192, .022, '#a8322a', k=.2); m.box(0, .105, .330, .212, .197, .009, 'dressed', k=.2); m.box(0, .105, .225, .218, .203, .009, 'dressed', k=.2); portal(m, 0, -.005, H, .046, .078, 'dressed')
    for q in (-1, 1): two(m, [(q * .062 - .018, .0035, .330), (q * .062 + .018, .0035, .330), (q * .062 + .018, .0015, .205), (q * .062, .0010, .190), (q * .062 - .018, .0015, .205)], 'madder', .075)
    shade(m, -.215, -.205, 0, .115, .070, .060, 'madder', nu=3); shade(m, .215, -.205, 0, .115, .070, .060, 'saffron', nu=3); man(m, -.040, -.345, 0, 0, .070, 0, 'staff'); man(m, .046, -.345, 0, 2, .070, 0, 'staff'); return m, 1024

def castle2():
    """the player's greater stronghold: a later castle of bossed blocks. Round towers and a drum gatehouse in front, square towers behind, a great keep with corner turrets and an open top"""
    m = small('castle2', 42); M_ = 'lime'
    for q in (-1, 1):
        drum(m, q * .340, -.240, .060, .205, mat=M_, n=7, mh=.028, seg=14, slits=(.66,)); drum(m, q * .078, -.275, .048, .235, mat=M_, n=6, mh=.028, seg=14, slits=(.70,)); drum(m, q * .365, .060, .056, .250, mat=M_, n=7, mh=.028, seg=14, slits=(.68,))
        curtain(m, *((-.340, -.240, -.078, -.255) if q < 0 else (.078, -.255, .340, -.240)), .120, .042, M_, step=.054, mh=.024); curtain(m, *((-.365, .060, -.340, -.240) if q < 0 else (.340, -.240, .365, .060)), .135, .042, M_, step=.062, mh=.024); curtain(m, *((-.290, .290, -.365, .060) if q < 0 else (.365, .060, .290, .290)), .165, .042, M_, step=.066, mh=.024)
        turret(m, q * .285, .275, .125, .345, mat=M_, n=3, mh=.032, slits=(.58, .76), cols=1)
    curtain(m, .285, .300, -.285, .300, .185, .042, M_, step=.3, mh=.020)
    m.box(0, -.262, .105, .095, .070, .062, M_, 'paving', k=.24); [m.box(u, -.290, .167, .020, .014, .024, M_, k=.2) for u in (-.030, 0, .030)]; [m.box(q * .034, -.262, 0, .026, .070, .106, M_, k=.2) for q in (-1, 1)]
    with m.at(0, -.299, 0): archdoor(m, .054, .088, 'dressed', DARK, .010, .008)
    two(m, [(-.017, -.3005, .160), (.017, -.3005, .160), (.017, -.3005, .122), (0, -.3005, .110), (-.017, -.3005, .122)], 'indigo', .07)
    # great hall beside the keep, a chapel-less court with a shade and a well
    hut(m, -.190, .110, 0, .130, .170, .150, 0, 'limesmall', 1, floors=2, door=0, rich=False); hut(m, .195, .120, 0, .120, .150, .110, 0, 'limewash', 2, door=0, rich=False)
    shade(m, .215, -.110, 0, .110, .060, .058, 'saffron', nu=3); m.box(.215, -.104, 0, .085, .030, .020, 'cedarpale', k=.1); m.ring(-.190, -.110, 0, .022, .012, .026, 10, 'dressed', .1); m.lathe(-.190, -.110, .004, [(.023, .008), (0, .008)], 10, '#26414a', k=.1); man(m, -.145, -.125, 0, 1, .072, -1.2, 'jar')
    # the keep
    K = .245; turret(m, 0, .100, K, .440, .225, mat=M_, n=4, mh=.034, talus=.30, spread=1.20, slits=(.715,), cols=3, k=.20, t=.018); slit(m, 0, -.0125, .310, .016, .046); slit(m, 0, -.0135, .205, .016, .046)
    for p in (-1, 1):
        for r in (-1, 1): turret(m, p * K * .47, .100 + r * .225 * .47, .066, .520 if r > 0 else .490, mat=M_, n=2, mh=.026, talus=.28, spread=1.25, slits=(.90,) if r < 0 else (), t=.014)
    m.box(0, .100, .290, K * 1.03, .232, .009, 'dressed', k=.2); m.box(0, .100, .392, K * 1.0, .228, .018, '#2f4a7a', k=.2)
    m.box(0, -.045, 0, .085, .060, .125, M_, 'paving', k=.24, taper=.96)
    with m.at(0, -.074, 0): archdoor(m, .046, .080, 'dressed', '#4a2c1c', .009, .010)
    for q in (-1, 1): two(m, [(q * .045 - .018, -.0165, .385), (q * .045 + .018, -.0165, .385), (q * .045 + .018, -.0165, .250), (q * .045, -.0165, .232), (q * .045 - .018, -.0165, .250)], 'indigo', .075)
    man(m, -.030, -.345, 0, 2, .072, 0, 'staff'); man(m, .038, -.345, 0, 0, .072, 0, 'staff'); return m, 1024

def farm():
    """ploughland and harvest: a strip of standing wheat, a strip of stubble with sheaves, a strip being ploughed by an ox team, a farmhouse behind low walls"""
    m = small('farm', 40)
    crop(m, -.335, -.060, -.095, .215, .042, 'wheat', 6, 5, 1); m.box(.055, .075, -.002, .250, .270, .008, 'stubble', k=.14)
    for i in range(6): sheaf(m, -.025 + .074 * (i % 3) + .012 * (i // 3), .000 + .105 * (i // 3) + .012 * (i % 2), .005, .044, i)
    furrows(m, -.120, -.235, .200, -.080, 8, .010, 'earth'); [crop(m, -.325, -.232 + .030 * i, -.140, -.212 + .030 * i, .020, 'spring', 9, 1, i) for i in range(5)]; plough(m, .050, -.155, .006, 0, .82)
    hut(m, .270, .115, 0, .125, .135, .092, -.08, 'limewash', 3, door=-1, foot='limefield', rich=False); hut(m, .275, .010, 0, .085, .070, .060, -.08, 'mudwash', 4, door=0, wins=0, rich=False, beam=False)
    for a in ((-.350, -.075, -.350, .230), (-.350, .230, .185, .230), (-.082, .225, -.082, -.060), (.205, -.245, .330, -.160), (.330, -.160, .345, -.050), (-.345, -.250, -.345, -.080), (-.345, -.250, .190, -.250)): drystone(m, *a)
    man(m, -.110, -.082, 0, 0, .075, .4, 'basket'); heap(m, .190, -.030, 0, .030, .036, 'wheat', 2); olive2(m, .255, -.110, 0, .150, 3, 5, 3); return m, 512

def orecliff(m, w=.60, d=.34, H=.25, nu=18, seed=3, cut=.0):
    """a hillside whose south face has been quarried in two benches: level beds of brown stone with green ore breaking out, sand lying on the ledges"""
    V = [(0, 0), (.02, .30), (.10, .44), (.20, .48), (.23, .74), (.32, .86), (.42, .93), (.60, 1.0), (.80, .62), (1, 0)]
    def P(i, j):
        u = i / nu; a = 2 * u - 1; v, z = V[j]; hh = H * (1 - abs(a) ** 2.6) * (.80 + .45 * fbm(u * 3.1, seed, 0, seed)); n = fbm(u * 5 + j * .7, j * .6, 0, seed + 1)
        y = -d * .42 + d * v * 1.0 + d * .30 * abs(a) ** 2.2 * (1 - v) + d * .09 * n * (1 if 0 < j < 9 else .6) + d * .07 * cos(a * 7) * (1 - v); return (w * a / 2 * (1 - .10 * v) + .010 * n, y, hh * z + (.010 * n if 0 < j < 9 and 0 < i < nu else 0) - (.006 if j in (0, 9) or i in (0, nu) else 0))
    for i in range(nu):
        for j in range(9):
            q = [P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]; a, b = Vector(q[2]) - Vector(q[0]), Vector(q[3]) - Vector(q[1]); n = a.cross(b); n = n.normalized() if n.length else n; steep = n.z < .72
            mat = 'gorge' if steep else 'sand'
            for t in ((0, 1, 2), (0, 2, 3)): m.face([q[c] for c in t], mat, uv=[(q[c][0] / .30 + (q[c][1] / .30), q[c][2] / .17) for c in t] if steep else None, k=.3)
    for j, t, i0, i1, wd in ((0, .62, 1, 6, .019), (3, .45, 4, 10, .021), (1, .30, 10, 15, .017)):  # the seams: thick green veins lying proud of the face
        pt = [tuple(Vector(P(i, j)).lerp(Vector(P(i, j + 1)), t + .25 * fbm(i * .6, j, 0, seed))) for i in range(i0, i1 + 1)]
        m.tube(pt, wd * .80, 'verdigris', 6, k=.10, r1=wd * .45)
def mine():
    """a copper mine: a timbered mouth in a quarried hillside streaked green with ore, a clay furnace glowing beside its slag, bars of copper stacked for the donkey"""
    m = small('mine', 42)
    with m.at(0, .120, 0): orecliff(m)
    with m.at(.030, -.028, 0):
        m.box(0, .050, -.002, .120, .110, .098, 'limerough', 'cedarpale', k=.14, taper=.90); m.face([(-.030, -.0062, 0), (.030, -.0062, 0), (.028, -.0015, .074), (-.028, -.0015, .074)], '#1d1613', k=.1); [m.tube([(q * .036, -.012, 0), (q * .032, -.006, .080)], .0068, 'cedar', 6, k=.1) for q in (-1, 1)]; m.tube([(-.052, -.007, .084), (.052, -.007, .084)], .0080, 'cedar', 6, k=.1)
    for i in range(6): boulder(m, .092 + .018 * (i % 3), -.040 - .016 * (i // 3) + .004 * (i % 2), 0, .013 + .004 * (i % 2), 'verdigris' if i % 2 else 'greenore', i)
    with m.at(-.160, -.095, 0):
        m.lathe(0, 0, 0, [(.050, -.002), (.044, .036), (.032, .078), (.034, .086), (.024, .086), (.022, .066), (0, .064)], 12, 'redearth', k=.14, mats=['redearth'] * 4 + ['slag', 'ember']); m.face([(-.018, -.0490, .002), (.018, -.0490, .002), (.015, -.0462, .026), (0, -.0446, .034), (-.015, -.0462, .026)], 'ember', k=.05); m.lathe(0, -.070, 0, [(.032, -.002), (.020, .007), (0, .008)], 9, 'slag', k=.1, plan=lambda a: 1 + .2 * sin(a * 3)); m.tube([(.088, .004, .013), (.038, .002, .018)], .0065, '#6b4a34', 5, r1=.004); m.lathe(.100, .004, 0, [(.019, 0), (.021, .014), (.010, .026), (0, .028)], 8, '#8a5a38', k=.1)
    heap(m, -.240, -.055, 0, .046, .042, 'slag', 2, 9); man(m, -.038, -.105, 0, 4, .082, -1.4); man(m, .020, -.072, 0, 3, .082, .5, 'basket')
    for j in range(4):
        for i in range(4 - j):
            o = (i - (3 - j) / 2) * .021; m.box(.150 + .004 * (-1) ** (i + j), -.125 + o, .0140 * j, .056, .0170, .0135, 'copper', k=.08, taper=.80)
    quad(m, .215, -.055, 0, pi + .25, 1.0, 'donkey', load='linen'); return m, 512

def stall():
    """a market stand: a bright striped shade, a counter of fruit, spice and cloth standing out in front of it, a seller and a buyer"""
    m = small('stall', 45); shade(m, 0, .045, 0, .235, .110, .104, 'madder', nu=5); m.box(0, -.030, 0, .205, .060, .032, 'cedarpale', k=.11); m.box(0, -.030, .032, .214, .068, .004, 'linen', k=.1)
    for i, f in enumerate(('#d98a2a', '#a8322a', '#e6b23a', '#7a9448')): basket(m, -.080 + .042 * i, -.036 + .006 * (i % 2), .036, .021, f, i)
    for i in range(3): m.tube([(.066, -.040 + .013 * i - .0065 * (i // 2) * 3, .0425 + .0105 * (i // 2)), (.102, -.040 + .013 * i - .0065 * (i // 2) * 3, .0425 + .0105 * (i // 2))], .0066, ('indigo', 'saffron', 'madder')[i], 7, k=.05)
    man(m, .135, -.005, 0, 1, .092, -.9); man(m, -.050, -.100, 0, 2, .090, pi - .5); jar(m, .100, -.092, 0, .050); jar(m, .132, -.074, 0, .038); basket(m, -.132, -.034, 0, .028, 'wheat'); sacks(m, -.140, .030, 0, 3, 1)
    two(m, [(-.112, .098, .104), (-.010, .098, .108), (-.010, .100, .020), (-.112, .100, .020)], 'indigo', .09); two(m, [(.006, .098, .108), (.112, .098, .104), (.112, .100, .020), (.006, .100, .020)], 'saffron', .09); return m, 512

def milestone():
    """a cluster of three round Roman milestones, one leaning, weathered and chipped"""
    m = small('milestone', 50)
    def stone(x, y, r, h, tilt, lean, seed, mat='limewash', base=True):
        if base: m.box(x, y, -.004, r * 2.5, r * 2.5, .024, 'limebig', k=.10, turn=.5 * seed - .3, bev=.005)
        with m.at(x, y, .016, seed, 1, tilt, lean): m.lathe(0, 0, 0, [(r * 1.10, 0), (r * 1.10, .012), (r, .018), (r * .98, h * .5), (r * .95, h - .012), (r * .80, h - .002), (0, h)], 12, mat, k=.14, plan=lambda a: 1 + .03 * sin(a * 2 + seed) + .02 * sin(a * 5 + seed * 2) - .09 * max(0, cos(a - seed * 1.3)) ** 9)
    stone(-.044, .014, .024, .158, 0, .03, 1, 'dressed'); stone(.040, .030, .022, .132, -.05, .24, 2, 'dressed'); stone(.010, -.044, .020, .066, .05, -.08, 3, 'dressed', False)
    boulder(m, -.072, -.026, 0, .012, 'dressed', 1); boulder(m, .070, -.022, 0, .014, 'dressed', 4)
    shrub(m, -.020, -.030, 0, .018, 2, 'scrub', 9, False)
    return m, 512

def tent1():
    """one black goat-hair tent with its hearth, a woman at the fire and two goats"""
    m = small('tent1', 50); blacktent(m, 0, .050, 0, .330, .190, .120); fire(m, -.030, -.108, 0, .022); man(m, -.085, -.095, 0, 2, .080, 1.2, sit=True); quad(m, .070, -.100, 0, .35, .80, 'goat', horns='goat'); quad(m, .165, -.125, 0, 2.2, .76, 'goat', '#d9ccb4', horns='goat', low=1); jar(m, -.135, -.060, 0, .036); return m, 512

# ---------- the five places ----------
def egret(m, x, y, z, turn=0, k=1, c='#f4efe4', low=False):
    """a tall white wading bird"""
    with m.at(x, y, z, turn, k):
        loft(m, [(-.030, .036, .002, .004), (-.018, .040, .008, .008), (0, .043, .0115, .0105), (.014, .047, .008, .0075), (.019, .051, .0045, .0045)], c, 7); [m.tube([(.001, q * .005, 0), (-.001, q * .005, .036)], .0019, '#3a342e', 4) for q in (-1, 1)]
        P = [(.016, 0, .050), (.024, 0, .062), (.017, 0, .076), (.022, 0, .086)] if not low else [(.016, 0, .050), (.030, 0, .056), (.038, 0, .044), (.042, 0, .030)]; m.tube(P, .0038, c, 5, r1=.0032); h = P[-1]; m.tube([(h[0] - .004, 0, h[2] + .001), (h[0] + .006, 0, h[2])], .0046, c, 5, r1=.003); m.tube([(h[0] + .005, 0, h[2]), (h[0] + (.022 if not low else .010), 0, h[2] - (.003 if not low else .018))], .0022, '#e0a030', 4, r1=.0006)

def kharana():
    """Qasr Kharana: a square hall of two storeys alone on the gravel plain. Round corner towers, half-round buttresses, a band of slanting bricks round the top, small slits, one arched door between two quarter-rounds, a court open to the sky; camels rest outside"""
    m = Model('kharana'); m.smooth = 50; W = surface('kharanawall', lambda: paint.ashlar(512, '#dbbd8c', '#a58456', 15, .26, 311)); A = .385; cy = .130; H = .355; C = .165; k = .29
    with m.at(0, cy, 0):
        # four ranges of rooms round the court; the roof lies behind a low parapet
        for i in range(4):
            a = A if i % 2 == 0 else A
            with m.at(0, 0, 0, i * pi / 2):
                B = [(-A, -A), (A, -A), (C, -C), (-C, -C)]; m.face([(-A, -A, 0), (A, -A, 0), (A, -A, H), (-A, -A, H)], W, k=k); r = .026
                m.face([(-A, -A, H), (A, -A, H), (A - r, -A + r, H), (-A + r, -A + r, H)], W, k=k); m.face([(A - r, -A + r, H - .022), (-A + r, -A + r, H - .022), (-A + r, -A + r, H), (A - r, -A + r, H)], W, k=k)
                m.face([(-A + r, -A + r, H - .022), (A - r, -A + r, H - .022), (C + .012, -C - .012, H - .022), (-C - .012, -C - .012, H - .022)], 'roofclay', k=.5); m.face([(-C - .012, -C - .012, H - .022), (C + .012, -C - .012, H - .022), (C + .012, -C - .012, H - .006), (-C - .012, -C - .012, H - .006)], W, k=k); m.face([(-C - .012, -C - .012, H - .006), (C + .012, -C - .012, H - .006), (C, -C, H - .006), (-C, -C, H - .006)], W, k=k)
                m.face([(C, -C, .010), (-C, -C, .010), (-C, -C, H - .006), (C, -C, H - .006)], W, k=k)
                # arches of the two storeys looking into the court
                with m.at(0, -C, .010, pi):
                    for q in (-1, 0, 1):
                        with m.at(q * .104, 0, 0): archdoor(m, .066, .118, 'dressed', '#3a281c', .011, .010)
                        with m.at(q * .104, 0, .186): archdoor(m, .046, .078, 'dressed', '#3a281c', .009, .008)
                    m.box(0, -.005, .154, C * 2 - .004, .012, .010, 'dressed', k=.2)
        flat(m, [(-C, -C), (C, -C), (C, C), (-C, C)], .0105, 'paving', k=.3); m.ring(.0, -.01, .010, .020, .012, .026, 12, 'dressed', .1); m.lathe(0, -.01, .012, [(.021, .010), (0, .010)], 12, '#26414a', k=.1); man(m, -.060, .040, .0105, 2, .078, .4, 'jar')
        # towers and buttresses
        rc, rb = .066, .052; S = 20; arcs = []
        def half(x, y, r, a0, a1, n, h=H + .006): m.lathe(x, y, 0, [(r * 1.06, -.002), (r * 1.01, .05), (r * .985, h - .006), (r * .985, h), (0, h)], n, W, k=k, a0=a0, a1=a1, mats=[W, W, W, 'roofclay'])
        for i, (p, q) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): a0 = pi + i * pi / 2 - pi / 2; half(p * A, q * A, rc, a0, a0 + 1.5 * pi, S)
        for i, (x, y) in enumerate(((A, 0), (0, A), (-A, 0))): a0 = -pi / 2 + i * pi / 2; half(x, y, rb, a0, a0 + pi, 14)
        g = .060; half(-g, -A, rc, pi, 1.5 * pi, 8); half(g, -A, rc, 1.5 * pi, 2 * pi, 8); m.face([(-g, -A - rc, 0), (-g, -A, 0), (-g, -A, H + .006), (-g, -A - rc * .985, H + .006)], W, k=k); m.face([(g, -A, 0), (g, -A - rc, 0), (g, -A - rc * .985, H + .006), (g, -A, H + .006)], W, k=k)
        # the grooved band: two rows of bricks set on the slant, between flat courses, all the way round
        z0 = H * .800; zh = .020; run = []
        for i in range(4):
            a = i * pi / 2; c, s_ = cos(a), sin(a); T = lambda x, y: (x * c - y * s_, x * s_ + y * c)
            gaps = [(-A + rc, -rb), (rb, A - rc)] if i else [(-A + rc, -g - rc), (-g, g), (g + rc, A - rc)]
            for x0, x1 in gaps: run.append(('l', T(x0, -A), T(x1, -A), a))
            if i: run.append(('a', T(0, -A), rb, pi + a, 2 * pi + a))
            run.append(('a', T(A, -A), rc, 1.5 * pi - pi / 2 + a, 1.5 * pi + pi + a))
        run += [('a', (-g, -A), rc, pi, 1.5 * pi), ('a', (g, -A), rc, 1.5 * pi, 2 * pi)]
        for e in run:
            if e[0] == 'l':
                (x0, y0), (x1, y1), t = e[1:]; L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / .0165)); pos = [(x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (i + .5) / n, t) for i in range(n)]; cx, cy_ = (x0 + x1) / 2, (y0 + y1) / 2
                with m.at(cx, cy_, 0, t): m.face([(-L / 2, -.0015, z0), (L / 2, -.0015, z0), (L / 2, -.0015, z0 + zh * 2), (-L / 2, -.0015, z0 + zh * 2)], '#8a6438', k=.2); [m.box(0, -.003, zz, L, .012, .0065, 'dressed', k=.2) for zz in (z0 - .006, z0 + zh * 2)]
            else:
                (x, y), r, a0, a1 = e[1:]; n = max(2, round((a1 - a0) * r / .0165)); r *= .99; pos = [(x + cos(a) * r, y + sin(a) * r, a + pi / 2) for a in [a0 + (a1 - a0) * (i + .5) / n for i in range(n)]]; sg = max(4, round((a1 - a0) / .32))
                m.lathe(x, y, 0, [(r + .0015, z0), (r + .0015, z0 + zh * 2)], sg, '#8a6438', k=.2, a0=a0, a1=a1); [m.lathe(x, y, zz, [(r, 0), (r + .009, .0005), (r + .009, .006), (r, .0065)], sg, 'dressed', k=.2, a0=a0, a1=a1) for zz in (z0 - .006, z0 + zh * 2)]
            for x, y, t in pos:
                for w_ in (0, 1):
                    with m.at(x, y, z0 + zh * (w_ + .5), t, 1, 0, .72 if w_ else -.72): a, b, c, d = -.0052, -.0026, .0026, .0052; e, g_ = -.0010, -.0070; q_ = .0122; m.face([(b, g_, -q_), (c, g_, -q_), (c, g_, q_), (b, g_, q_)], 'dressed', k=.1); m.face([(a, e, -q_), (b, g_, -q_), (b, g_, q_), (a, e, q_)], 'dressed', k=.1); m.face([(c, g_, -q_), (d, e, -q_), (d, e, q_), (c, g_, q_)], 'dressed', k=.1)
        # slits in two rows, and the door with the window over it
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2):
                for x in ((-.275, -.205, .205, .275) if i == 0 else (-.265, -.185, -.110, .110, .185, .265)):
                    for z in (.120, .225): slit(m, x, -A, z, .011, .030)
        with m.at(0, -A, 0): m.box(0, -.004, 0, g * 2 - .002, .020, .160, 'dressed', k=.24)
        with m.at(0, -A - .014, 0): archdoor(m, .060, .100, 'dressed', '#4a2c1c', .012, .012)
        with m.at(0, -A, .186): archdoor(m, .040, .056, 'dressed', DARK, .009, .010); [m.tube([(q * .033, -.006, .0), (q * .033, -.006, .050)], .0042, 'dressed', 6) for q in (-1, 1)]
    dromedary(m, -.330, -.420, .006, .25, .95, 'saddle', None, 'sit', 1); dromedary(m, -.130, -.480, .006, -.20, .95, None, None, 'sit', 2); dromedary(m, .375, -.430, .006, pi + .22, .95, None, None, 'sit', 0, '#2f4a7a'); dromedary(m, .530, -.290, .006, pi * 1.30, .95, 'bales', None, 'stand', 3)
    fire(m, .120, -.480, .006, .020); man(m, .165, -.455, .006, 2, .084, -1.1, sit=True); man(m, .085, -.440, .006, 0, .084, .5, sit=True); man(m, -.480, -.345, .006, 3, .086, .6, 'staff'); man(m, .025, -.330, .006, 5, .086, -.2)
    for i, (x, y, r) in enumerate(((-.52, -.16, .034), (.55, -.05, .030), (-.47, .36, .030), (.53, .36, .034), (-.02, -.56, .024))): shrub(m, x, y, .004, r, i, 'scrub', 12)
    jar(m, .060, -.505, .006, .036); sacks(m, .300, -.520, .006, 4, 1); return m, 1024

def meadow(m, rx, ry, x, y, h, mat, seed=0, n=64, rough=.3, rag=.05, k=.16):
    """low green growth whose edge breaks up into tongues and tufts and sinks into the ground"""
    R = [1 + rough * fbm(cos(i * 2 * pi / n) * 1.9, sin(i * 2 * pi / n) * 1.9, 0, seed) + rag * (1 if i % 2 else -1) * (.4 + rnd(i, seed)) for i in range(n)]; f = lambda i, q: (x + cos(i * 2 * pi / n) * rx * R[i % n] * q, y + sin(i * 2 * pi / n) * ry * R[i % n] * q)
    for i in range(n): a, b, c, d = f(i, 1.05), f(i + 1, 1.05), f(i + 1, .93), f(i, .93); m.face([(*a, -.006), (*b, -.006), (*c, h), (*d, h)], mat, k=k)
    flat(m, [f(i, .93) for i in range(n)], h, mat, k)

def azraq():
    """the black fort of Azraq beside its oasis: a square of basalt with square corner towers and a heavy stone door, blue pools in front with reeds, palms, white wading birds, a water buffalo and oryx"""
    m = Model('azraq'); m.smooth = 48; B = 'basalt'; cx, cy = -.060, .240; A = .320; H = .165; k = .26
    with m.at(cx, cy, 0):
        for i in range(4): a = i * pi / 2; c, s_ = cos(a), sin(a); T = lambda x, y: (x * c - y * s_, x * s_ + y * c); curtain(m, *T(-A, -A), *T(A, -A), H if i != 2 else H + .045, .050, B, step=.080, mh=.022, k=k, walk='basaltpale')
        for p, q, h in ((-1, -1, .235), (1, -1, .225), (1, 1, .285), (-1, 1, .330)): turret(m, p * A, q * A, .150, h, mat=B, n=3, mh=.026, band='basaltpale', top='basaltpale', slits=(.48, .72), spread=1.14, k=k)
        for p, h in ((-1, .205), (1, .205)): turret(m, p * A, 0, .095, h, .120, mat=B, n=2, mh=.024, band='basaltpale', top='basaltpale', slits=(.60,), spread=1.14, k=k)
        # gate tower with its door of stone
        turret(m, 0, -A, .165, .245, .110, mat=B, n=3, mh=.026, band='basaltpale', top='basaltpale', slits=(), spread=1.08, k=k)
        with m.at(0, -A - .0585, 0):
            m.box(0, .004, 0, .112, .022, .116, 'basaltpale', k=.2); m.face([(-.033, -.0082, .002), (.033, -.0082, .002), (.033, -.0082, .088), (-.033, -.0082, .088)], '#6f6a62', k=.1); [m.box(q * .039, -.010, 0, .013, .012, .090, 'basaltpale', k=.1) for q in (-1, 1)]; m.box(0, -.011, .090, .100, .014, .016, 'basaltpale', k=.1); m.box(0, -.0088, .002, .003, .003, .086, '#232226', k=.1)
            for u in (-.024, -.010, .010, .024): [m.tube([(u, -.007, z), (u, -.0115, z)], .0034, '#c9a25a', 5, r1=.0015) for z in (.016, .034, .052, .070)]
            m.box(0, .004, .168, .062, .030, .036, 'basaltpale', k=.15); slit(m, 0, -.0115, .172, .020, .018)
        # inside: paved court, ranges of rooms, a small arched hall, a well
        flat(m, [(-A, -A), (A, -A), (A, A), (-A, A)], .009, 'basaltpale', k=.4); hut(m, 0, A - .075, 0, A * 2 - .16, .100, .120, 0, B, 1, trim='basaltpale', door=None, wins=0, beam=False, rich=False); [portal(m, u, A - .125, .0, .040, .070, 'basaltpale') for u in (-.17, -.085, 0, .085, .17)]
        hut(m, -A + .072, .02, 0, .095, .30, .100, 0, B, 2, trim='basaltpale', door=None, beam=False, rich=False, wins=0); hut(m, A - .072, .02, 0, .095, .30, .100, 0, B, 3, trim='basaltpale', door=None, beam=False, rich=False, wins=0)
        for q in (-1, 1): [portal(m, q * (A - .121), u, 0, .036, .062, 'basaltpale', turn=-q * pi / 2) for u in (-.06, .04, .13)]
        m.ring(.0, .03, .008, .024, .014, .028, 12, 'basaltpale', .1); m.lathe(0, .03, .012, [(.025, .012), (0, .012)], 12, '#2f7f90', k=.1); man(m, .060, .000, .009, 1, .078, .6, 'jar'); man(m, -.085, -.120, .009, 0, .078, -.5)
        shade(m, .120, -.160, .008, .110, .070, .062, 'saffron', nu=3)
    # the oasis
    meadow(m, .640, .255, .100, -.392, .005, 'scrub', 3, rough=.26, rag=.055); meadow(m, .570, .215, .090, -.392, .0085, 'spring', 3, rough=.26, rag=.05); patch(m, .440, .160, 'springwater', .0110, .020, -.390, seed=5, rough=.30, edge='#b79c68'); patch(m, .360, .108, 'pool', .0125, .020, -.388, seed=5, rough=.30, edge='springwater'); patch(m, .145, .090, 'springwater', .0110, .570, -.270, seed=8, rough=.24, edge='#b79c68'); patch(m, .105, .055, 'pool', .0125, .570, -.270, seed=8, rough=.24, edge='springwater')
    for i, (x, y, h, n, r) in enumerate(((-.420, -.330, .105, 16, .050), (-.345, -.265, .090, 12, .038), (-.300, -.525, .085, 12, .040), (.330, -.255, .105, 15, .045), (.455, -.350, .110, 16, .048), (.420, -.480, .085, 12, .040), (.050, -.560, .075, 10, .036), (.600, -.345, .085, 11, .034), (.690, -.220, .085, 10, .030))): rushes(m, x, y, .006, h, n, i, r)
    for i, (x, y, h) in enumerate(((.500, .040, .46), (.600, .160, .40), (.680, -.040, .42), (.470, .230, .36), (-.640, -.130, .42), (-.580, .020, .34))): datepalm(m, x, y, .003, h, i + 1, 14, 5)
    quad(m, -.150, -.375, -.012, .35, 1.35, 'ox', '#3a3532', '#2b2725', horns='buffalo'); quad(m, -.255, -.450, -.014, -.3, 1.30, 'ox', '#454039', '#2b2725', horns='buffalo', low=1)
    quad(m, .340, -.490, .007, 2.75, 1.18, 'goat', '#f2ead9', '#5a4636', horns='oryx', low=1); quad(m, .190, -.585, .006, .25, 1.18, 'goat', '#f2ead9', '#5a4636', horns='oryx')
    for x, y, t, l in ((.040, -.330, .3, 0), (.110, -.385, 2.7, 1), (.190, -.335, -.4, 0), (.560, -.275, 2.9, 0)): egret(m, x, y, .012, t, .95, low=l)
    for i in range(26): a = i * 2 * pi / 26 + .1; q = 1.0 + .10 * rnd(i, 3); shrub(m, .100 + cos(a) * .590 * q, -.392 + sin(a) * .225 * q, .002, .018 + .010 * rnd(i, 1), i, ('reed', 'spring', 'scrub')[i % 3], 6, False)
    man(m, -.190, -.200, .006, 2, .086, .5, 'staff'); man(m, .080, -.215, .006, 0, .086, -.3, 'jar')
    for i, (x, y, r) in enumerate(((-.60, .10, .032), (.44, .42, .032), (-.55, .40, .028), (.66, .16, .026))): shrub(m, x, y, .002, r, i, 'scrub', 12)
    for x, y, r, s_ in ((-.45, -.18, .020, 1), (.36, -.10, .018, 2), (-.60, .26, .022, 3), (.50, .30, .020, 4)): boulder(m, x, y, .002, r, 'basaltrough', s_)
    return m, 1024

def barrack(m, x, y, L, w, turn=0, h=.050, n=7, rise=.016, roofing='mudwash', wall_='limesmall'):
    """a long low block of soldiers' rooms under a shallow earth roof, a door to every room"""
    with m.at(x, y, 0, turn):
        a, b = L / 2, w / 2; e = .006; m.face([(-a, -b, 0), (a, -b, 0), (a, -b, h), (-a, -b, h)], wall_, k=.2); m.face([(a, b, 0), (-a, b, 0), (-a, b, h), (a, b, h)], wall_, k=.2); m.face([(a, -b, 0), (a, b, 0), (a, b, h), (a, 0, h + rise), (a, -b, h)], wall_, k=.2); m.face([(-a, b, 0), (-a, -b, 0), (-a, -b, h), (-a, 0, h + rise), (-a, b, h)], wall_, k=.2)
        p, q = a + e, b + e; z = h - .003; t = .005; m.face([(-p, -q, z + t), (p, -q, z + t), (p, 0, z + t + rise + .003), (-p, 0, z + t + rise + .003)], roofing, k=.2); m.face([(p, q, z + t), (-p, q, z + t), (-p, 0, z + t + rise + .003), (p, 0, z + t + rise + .003)], roofing, k=.2); m.face([(-p, -q, z), (p, -q, z), (p, -q, z + t), (-p, -q, z + t)], roofing, k=.2); m.face([(p, q, z), (-p, q, z), (-p, q, z + t), (p, q, z + t)], roofing, k=.2)
        for s in (-1, 1): c = [(s * p, -s * q, z), (s * p, s * q, z), (s * p, s * q, z + t), (s * p, 0, z + t + rise + .003), (s * p, -s * q, z + t)]; m.face(c, roofing, k=.2)
        for i in range(n): X = -a + L * (i + .5) / n; m.box(X, -b, 0, .016, .006, h * .66, '#3a281c', k=.1)
def utower(m, x, y, turn, r, h, mat='limesmall', corner=False):
    """a half-round tower standing out from the wall toward -y before turning; corner: a fan shape on the angle of the fort"""
    with m.at(x, y, 0, turn):
        a0, a1, n = (pi, 2 * pi, 9) if not corner else (pi * .80, pi * 2.20, 13); R = r * 1.05
        m.lathe(0, 0, 0, [(r * 1.14, -.002), (r, h * .34), (r * .98, h - .014), (R, h - .009), (R, h), (0, h)], n, mat, k=.26, a0=a0, a1=a1, mats=[mat, mat, 'dressed', mat, 'paving']); b = r * .70
        if not corner: m.box(0, b / 2 - .001, 0, R * 2, b, h + .0005, mat, 'paving', k=.26)
        else: m.box(0, r * .16, 0, R * 1.62, r * 1.1, h + .0005, mat, 'paving', k=.26)
        c = 4 if not corner else 7
        for i in range(c):
            a = a0 + (a1 - a0) * (i + .5) / c
            with m.at(cos(a) * (R - .008), sin(a) * (R - .008), h - .001, a + pi / 2): m.box(0, 0, 0, (a1 - a0) * R / c * .56, .014, .020, mat, k=.2)
        for a in ((1.5 * pi,) if not corner else (1.25 * pi, 1.75 * pi)): slit(m, cos(a) * r * .985, sin(a) * r * .985, h * .55, .009, .028, a + pi / 2)

def lejjun():
    """the fortress of the legion at Lejjun: a playing-card wall with fan-shaped corner towers and twenty half-round ones, four gates, crossing streets, rows of barracks, the headquarters hall in the middle, a company drilling outside the gate"""
    m = Model('lejjun'); m.smooth = 48; X = .640; Y0, Y1 = -.330, .590; cy = (Y0 + Y1) / 2; H = .088; T = .145; W = 'limesmall'
    flat(m, [(-X, Y0), (X, Y0), (X, Y1), (-X, Y1)], .008, 'roofclay', k=.5)
    for x0, y0, x1, y1 in ((-X, Y0, X, Y0), (X, Y0, X, Y1), (X, Y1, -X, Y1), (-X, Y1, -X, Y0)): curtain(m, x0, y0, x1, y1, H, .036, W, step=.046, mh=.018, k=.24)
    for i, (x, y) in enumerate(((-X, Y0), (X, Y0), (X, Y1), (-X, Y1))): utower(m, x, y, -pi / 4 + i * pi / 2, .066, T + .008, W, True)
    for f in (.19, .46, .74):
        for q in (-1, 1): utower(m, q * X * f * 1.10 + q * .012, Y0 - .012, 0, .034, T, W); utower(m, q * X * f * 1.10 + q * .012, Y1 + .012, pi, .034, T, W)
    for y in (cy - .270, cy - .095, cy + .095, cy + .270): utower(m, X + .012, y, pi / 2, .034, T, W); utower(m, -X - .012, y, -pi / 2, .034, T, W)
    # gates: a broad arch in each side
    for x, y, t in ((0, Y0, 0), (X, cy, pi / 2), (0, Y1, pi), (-X, cy, -pi / 2)):
        with m.at(x, y, 0, t):
            m.box(0, 0, 0, .104, .052, H + .030, W, 'paving', k=.2); [m.box(u, -.019, H + .029, .018, .013, .018, W, k=.2) for u in (-.042, -.014, .014, .042)]
            with m.at(0, -.026, 0): archdoor(m, .052, .078, 'dressed', DARK, .010, .009)
    two(m, [(-.016, Y0 - .0275, .112), (.016, Y0 - .0275, .112), (.016, Y0 - .0275, .092), (-.016, Y0 - .0275, .092)], '#a8322a', .1)
    # streets
    for a, b, w, d in ((0, (Y0 + .0) / 2 + .0, .070, .30), (0, -.010, 1.20, .062), (0, .535, 1.20, .040)): m.box(a, b, .0, w, d, .0115, 'paving', k=.15)
    # barracks: double rows in the front half, more behind
    for q in (-1, 1):
        for i, y in enumerate((-.262, -.180, -.098)): barrack(m, q * .320, y, .500, .050, n=9)
    for i, y in enumerate((.070, .155, .240, .325, .410, .490)): barrack(m, -.400, y, .370, .048, n=7)
    for i, y in enumerate((.070, .155)): barrack(m, .400, y, .370, .048, n=7)
    # granaries with buttresses, and the bath house with its vaults
    for y in (.265, .365):
        with m.at(.330, y, 0): m.box(0, 0, 0, .230, .070, .066, 'limebig', k=.22); [m.box(-.10 + .040 * i, -.038, 0, .012, .012, .056, 'limebig', k=.2) for i in range(6)]; roof(m, 0, 0, .066, .070, .230, .030, 'redtile', 'limebig', pi / 2, over=.008)
    m.box(.330, .470, 0, .210, .075, .048, 'limewash', 'roofclay', k=.3); m.dome(.275, .470, .047, .032, .030, 'limewash', 12, 4, bulge=0, k=.2); m.tube([(.320, .470, .047), (.425, .470, .047)], .030, 'limewash', 10, k=.3)
    barrack(m, .525, .265, .110, .060, 0, .056, 3, .018); barrack(m, .525, .370, .110, .060, 0, .056, 3, .018); hut(m, .520, .470, 0, .095, .070, .060, 0, 'limewash', 3, door=0, wins=0, beam=False, rich=False)
    # headquarters: a pillared court, then the cross hall rising over everything, and the shrine of the standards behind
    with m.at(0, .250, 0):
        m.box(0, 0, 0, .330, .400, .018, 'limebig', 'paving', k=.15, taper=.985)
        for q in (-1, 1): m.box(q * .150, -.075, .016, .022, .230, .062, 'limebig', k=.2); m.box(q * .128, -.075, .078, .060, .232, .008, 'redtile', k=.14); [m.lathe(q * .103, -.170 + .048 * i, .017, [(.0095, 0), (.0070, .006), (.0064, .052), (.0100, .062)], 7, 'dressed', k=.1) for i in range(5)]
        m.box(0, -.188, .016, .310, .020, .072, 'limebig', k=.2); [m.box(q * .044, -.200, .016, .016, .018, .080, 'dressed', k=.1) for q in (-1, 1)]; m.box(0, -.199, .094, .120, .024, .012, 'dressed', k=.1)
        with m.at(0, -.199, .017): archdoor(m, .052, .070, 'dressed', DARK, .010, .008)
        m.box(0, .110, .016, .300, .120, .128, 'limebig', k=.24); roof(m, 0, .110, .144, .120, .300, .052, 'redtile', 'dressed', pi / 2, over=.014); [m.box(u, .0490, .104, .020, .008, .024, DARK, k=.1) for u in (-.115, -.070, .070, .115)]
        with m.at(0, .0500, .017): archdoor(m, .056, .096, 'dressed', DARK, .011, .010)
        [two(m, [(q * .070 - .015, .0480, .098), (q * .070 + .015, .0480, .098), (q * .070 + .015, .0480, .042), (q * .070 - .015, .0480, .042)], '#a8322a', .1) for q in (-1, 1)]
        m.box(0, .188, .016, .090, .050, .100, 'limebig', k=.2); m.box(.0, -.060, .016, .026, .026, .026, 'dressed', k=.1); m.lathe(0, -.060, .040, [(.009, 0), (.011, .018), (.006, .030), (.007, .040), (0, .042)], 7, 'bronze', k=.1)
    # the company outside
    for r in range(2): [legionary(m, -.310 + .056 * i + .014 * r, -.505 - .062 * r, .003, .0) for i in range(5)]
    legionary(m, .030, -.535, .003, -pi / 2 + .2, '#a8322a', .092, True)
    with m.at(.085, -.500, .003): man(m, 0, 0, 0, 1, .086, -pi / 2); m.tube([(-.018, -.006, 0), (-.018, -.006, .150)], .0030, 'cedar', 5); m.tube([(-.045, -.006, .142), (.009, -.006, .142)], .0026, 'cedar', 4); two(m, [(-.043, -.0075, .140), (.007, -.0075, .140), (.007, -.0075, .096), (-.018, -.0075, .088), (-.043, -.0075, .096)], '#a8322a', .1); m.lathe(-.018, -.006, .148, [(.003, 0), (.007, .008), (0, .020)], 6, 'gold', k=.1)
    for i in range(3): m.tube([(.250 + .055 * i, -.520, .002), (.250 + .055 * i, -.520, .078)], .0065, 'cedarpale', 6, k=.1); m.bush(.250 + .055 * i, -.520, .066, .012, 'stubble', i, seg=6)
    legionary(m, .275, -.575, .003, pi - .2, '#a8322a'); shrub(m, .520, -.500, .002, .034, 1); shrub(m, -.560, -.480, .002, .030, 2); man(m, .050, -.420, .003, 4, .080, .3); return m, 1024

def trough(m, x, y, L, w=.046, h=.034, turn=0, mat='limebig'):
    with m.at(x, y, 0, turn): shell(m, L, w, h, mat, 'springwater', .009, .008, k=.14, taper=1.04)
def bayir():
    """the wells of Bayir: a great round well head of worn stone with rope grooves, a pulley on a timber fork, troughs where camels and goats drink, broken walls of a desert fort behind, an umbrella thorn"""
    m = Model('bayir'); m.smooth = 50; wx, wy = .0, -.110
    patch(m, .300, .225, 'paving', .009, wx, wy, seed=3, rough=.2, edge='paving')
    # the well head: the rim is worn down in a groove wherever the ropes ran
    G = [(.30, .7), (.62, 1), (2.45, 1), (2.75, .6), (3.9, .8), (4.25, 1.1), (4.55, .7), (5.5, 1)]; PR = [(.136, .000), (.128, .050), (.126, .066), (.118, .074), (.088, .074), (.079, .066), (.078, .010)]; N = 64
    def rim(u, v):
        a = u * 2 * pi; j = min(5, int(v * 6 + 1e-6)); t = v * 6 - j; r = PR[j][0] + (PR[j + 1][0] - PR[j][0]) * t; z = PR[j][1] + (PR[j + 1][1] - PR[j][1]) * t; g = max(e * max(0, 1 - abs((a - b + pi) % (2 * pi) - pi) / .11) for b, e in G); return (wx + r * cos(a), wy + r * sin(a), .008 + z - (.022 * g if 2 <= round(v * 6) <= 5 else 0))
    m.mesh(rim, N, 6, 'limebig', uv=(4, .9)); m.lathe(wx, wy, .016, [(.079, 0), (0, 0)], 24, '#16323a', k=.2); m.lathe(wx, wy, .024, [(.0785, 0), (0, 0)], 24, 'pool', k=.12)
    m.lathe(wx, wy, 0, [(.172, .006), (.168, .024), (.130, .025)], 32, 'limerough', k=.16)
    for q in (-1, 1): m.tube([(wx + q * .150, wy + .010, .020), (wx + q * .138, wy + .010, .130), (wx + q * .134, wy + .010, .215)], .0110, 'cedarpale', 7, k=.1, r1=.0085); m.tube([(wx + q * .136, wy + .010, .175), (wx + q * .158, wy + .010, .222)], .0075, 'cedarpale', 5, k=.1)
    m.tube([(wx - .165, wy + .010, .204), (wx + .165, wy + .010, .204)], .0095, 'cedar', 7, k=.1)
    with m.at(wx, wy + .010, .190, 0, 1, pi / 2): m.lathe(0, 0, -.008, [(.0, 0), (.026, 0), (.021, .004), (.021, .012), (.026, .016), (0, .016)], 14, 'cedarpale', k=.08)
    m.tube([(wx, wy - .014, .186), (wx, wy - .014, .078)], .0032, '#cdb88c', 5); m.lathe(wx, wy - .014, .052, [(.010, 0), (.0165, .024), (.013, .025), (0, .018)], 9, '#6b4a34', k=.1); m.tube([(wx, wy + .010, .212), (wx + .085, wy - .110, .120), (wx + .150, wy - .185, .062)], .0032, '#cdb88c', 5)
    man(m, wx + .158, wy - .190, .008, 2, .090, -pi / 2 - .9, 'reins')
    trough(m, -.265, -.190, .270, turn=pi / 2 + .18); trough(m, .285, -.140, .250, turn=pi / 2 - .20); trough(m, .060, -.395, .190, turn=.05)
    dromedary(m, -.460, -.095, .004, .06, .98, None, None, 'drink', 0); dromedary(m, -.420, -.245, .004, -.06, .98, 'saddle', None, 'drink', 1); dromedary(m, .495, -.050, .004, pi + .05, .98, None, None, 'drink', 2); dromedary(m, .470, -.215, .004, pi - .08, .98, 'sacks', None, 'drink', 3, '#2f4a7a'); dromedary(m, -.400, -.420, .004, .25, .98, None, None, 'sit', 1)
    for x, y, t, c, l in ((.020, -.460, 1.3, None, 1), (.100, -.470, 1.7, '#d9ccb4', 1), (-.060, -.450, .9, '#8a5a3a', 0), (.190, -.400, 2.9, None, 1), (.245, -.465, 2.4, '#d9ccb4', 0)): quad(m, x, y, .004, t, .86, 'goat', c, horns='goat', low=l)
    man(m, -.170, -.340, .004, 0, .088, 2.4, 'jar'); man(m, .300, -.400, .004, 3, .088, -1.0, 'staff'); man(m, .145, -.010, .006, 1, .088, -.9, 'jar')
    # what is left of the fort
    R = 'limerough'; ruin(m, -.420, .440, .380, .440, .235, .050, R, 3, .34, 15); ruin(m, -.430, .160, -.425, .440, .200, .050, R, 5, .30, 8); ruin(m, -.440, .165, -.040, .165, .150, .050, R, 8, .40, 10, (.62, .078, .125)); ruin(m, .130, .300, .135, .440, .170, .044, R, 12, .3, 5); ruin(m, .385, .440, .390, .250, .150, .050, R, 14, .25, 6)
    m.lathe(-.430, .440, 0, [(.066, -.002), (.058, .10), (.056, .235), (.040, .235), (.040, .190), (0, .190)], 14, R, k=.22); m.lathe(.385, .440, 0, [(.060, -.002), (.054, .08), (.052, .140), (.036, .135), (.036, .10), (0, .10)], 14, R, k=.22)
    for i in range(7): boulder(m, -.200 + .075 * i + .03 * rnd(i, 4), .265 + .09 * rnd(i, 2), .002, .015 + .011 * rnd(i, 6), 'limebig', i)
    acacia2(m, .540, .190, .002, .400, 2, 10, 7); acacia2(m, -.610, .070, .002, .270, 4, 8, 6)
    for i, (x, y, r) in enumerate(((.62, -.22, .034), (-.64, -.16, .030), (.27, .17, .028), (-.30, .32, .030), (.43, -.33, .026))): shrub(m, x, y, .002, r, i, ('scrub', 'acacia')[i % 2], 12)
    return m, 1024

def mudcracks(n=512, seed=312):
    """pale dried mud: wide plates with dark cracks, each split again by hair cracks"""
    np = paint.np; r = np.random.default_rng(seed); y, x = np.mgrid[0:n, 0:n] / n; w1, w2 = (paint._noise(n, 1.1, seed + q) - .5 for q in (1, 2)); a = np.ones((n, n, 3)) * paint._rgb('#e6d8bb')
    for c, deep, wide in ((9, .46, .055), (21, .17, .060)):
        P = [((i + r.random() * .95) / c, (j + r.random() * .95) / c) for i in range(c) for j in range(c)]; d1 = np.full((n, n), 9.); d2 = d1.copy(); own = np.zeros((n, n), int)
        for k, (p, q) in enumerate(P): dx = np.abs(x + w1 * .05 - p); dx = np.minimum(dx, 1 - dx); dy = np.abs(y + w2 * .05 - q); dy = np.minimum(dy, 1 - dy); e = np.hypot(dx, dy); t = e < d1; d2 = np.where(t, d1, np.minimum(d2, e)); d1 = np.where(t, e, d1); own = np.where(t, k, own)
        g = np.clip((d2 - d1) * c / (wide * (1 + 1.2 * w1 * 2)), 0, 1)[..., None]; lip = np.clip((d2 - d1) * c / .22, 0, 1)[..., None]; a *= (1 + (r.random(len(P)) - .5) * .09)[own][..., None]; a = a * (1 - deep * (1 - g) * np.array([.85, 1, 1.15])) * (1.05 - .05 * lip)
    return paint._tint(paint.Image.fromarray(a.clip(0, 255).astype('uint8')), seed, .2)

def jafr():
    """the pan of Jafr after rain: a floor of cracked pale mud, a thin sheet of water with a white salt edge, black tents, hunting falcons on their blocks, a line of camels going by"""
    m = Model('jafr'); m.smooth = 50; P = surface('mudpan', mudcracks); S = surface('thinsheet', lambda: paint.water(512, '#a9d3ce', '#e6f4ec', 313))
    patch(m, .78, .610, P, .006, 0, -.01, seed=2, n=64, rough=.26); patch(m, .500, .250, 'salt', .0095, .075, -.120, seed=16, n=64, rough=.60, edge='salt'); patch(m, .430, .180, S, .0125, .080, -.118, seed=16, n=64, rough=.70, edge='salt'); patch(m, .085, .032, 'salt', .0150, .160, -.090, seed=4, n=24, rough=.5, edge='salt'); patch(m, .060, .022, 'salt', .0150, -.080, -.150, seed=5, n=20, rough=.5, edge='salt')
    for i in range(16): a = i * 2.4; boulder(m, .060 + cos(a) * .50 * (1 + .1 * rnd(i, 3)), -.120 + sin(a) * .262 * (1 + .1 * rnd(i, 5)), .004, .008 + .007 * rnd(i, 1), 'salt', i, .6)
    blacktent(m, -.330, .330, .005, .400, .220, .150, .10, 4, ('madder', 'indigo')); blacktent(m, .130, .400, .005, .380, .210, .145, -.05, 4, ('indigo', 'saffron')); blacktent(m, .500, .250, .005, .290, .190, .130, -.30, 3, ('madder', 'linen'))
    # the camel line skirts the water
    for i, (x, y, t, l, c, p, r) in enumerate(((.440, -.420, .12, 'bales', 0, 'walk', None), (.235, -.445, .10, 'saddle', 1, 'walk2', 1), (.030, -.462, .06, 'sacks', 2, 'walk', None), (-.175, -.470, .02, 'bales', 3, 'walk2', None))): dromedary(m, x, y, .007, t, .98, l, r, p, c)
    man(m, .635, -.395, .006, 0, .092, pi / 2 + .1, 'staff'); m.tube([(.632, -.378, .052), (.596, -.398, .158)], .0020, '#d9c49a', 3)
    for (x0, y0), (x1, y1) in (((.363, -.428), (.388, -.428)), ((.158, -.452), (.184, -.452)), ((-.048, -.465), (-.020, -.466))): m.tube([(x0, y0, .106), (x1, y1, .158)], .0020, '#d9c49a', 3)
    # the falcons, with the man who flies them
    for i, (x, y, t) in enumerate(((-.640, -.070, -1.0), (-.550, -.125, -1.2), (-.450, -.165, -1.4))): falcon(m, x, y, .006, t, 1.55)
    man(m, -.500, -.010, .006, 2, .092, .1); m.tube([(-.484, -.012, .058), (-.470, -.034, .064)], .0050, '#5a3a24', 5); falcon(m, -.468, -.040, .068, -1.3, 1.1, False)
    fire(m, -.120, .165, .006, .024); man(m, -.065, .180, .006, 3, .086, -1.2, sit=True); man(m, -.165, .195, .006, 4, .086, 1.0, sit=True); man(m, .320, .185, .006, 1, .086, -.2, 'jar'); jar(m, .085, .235, .006, .042); jar(m, .125, .225, .006, .034)
    dromedary(m, .560, .060, .006, pi - .35, .92, None, None, 'sit', 2); [quad(m, x, y, .006, t, .82, 'goat', c, horns='goat', low=l) for x, y, t, c, l in ((-.290, .110, .4, None, 0), (-.220, .075, 2.8, '#d9ccb4', 1), (-.350, .060, -.5, None, 1))]
    for i, (x, y, r) in enumerate(((-.68, .16, .030), (.70, .10, .028), (-.62, .46, .030), (.36, .52, .026))): shrub(m, x, y, .002, r, i, 'scrub', 12)
    return m, 1024
