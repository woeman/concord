"""Palmyra about AD 260, whole, at first light: the great crossing of the colonnaded street. (The match of Syria.)
North: the Great Colonnade, the arch, the temple of Bel. West: customs porch, caravan court, theatre. East: garden, spring, palms.
South: the lower street, the city wall, tower tombs, two siege camps on the rise. Only the shapes are ours; sizes are bent for play."""
from place import *
import place
W = Vector
s = Place('palmyra', sun=(.80, .50, .34), sunlight=('#FFDDA6', 3.3), sky=dict(top='#7f86cc', low='#ecc4c0', ground='#7c5866', light=.70, cloud=.42, cloudColour='#ffe3cf'),
          haze=dict(near=60, far=420, colour='#f4cdb0', high='#a9a0c6', most=.8))
_world0 = s._world
def _world():
    """the kit lets light through only 12 leaf cards, so the ground under thick palms bakes pure black; let it through more"""
    _world0(); bpy.context.scene.cycles.transparent_max_bounces = 64
s._world = _world
mix3 = lambda a, b, k: tuple(x + (y - x) * k for x, y in zip(a, b))
sm = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, (x - a) / (b - a))))
deg = pi / 180

LAB, TALLY = ['start'], {}
_face = s.face
def _count(pts, mat, *a, **k):
    _face(pts, mat, *a, **k); P = [W(s.v[i]) for i in s.f[-1]]; A = sum(((P[i] - P[0]).cross(P[i + 1] - P[0]) for i in range(1, len(P) - 1)), W((0, 0, 0))).length / 2; t = TALLY.setdefault((LAB[0], s.sheet_now) + ((mat[:9],) if os.environ.get('BYMAT') else ()), [0, 0]); t[0] += len(P) - 2; t[1] += A
s.face = _count
# ------------------------------------------------------------------ surfaces
def granite(name, base, dark, light):
    g = mats.G(name, 'stone'); _, a = g.cells(26); b = g.noise(1.1, 4); c = g.mix(a.step(.55, .9) * .55, base, light); c = g.mix(((a * 7.7).fract()).step(.68, .9) * .6, c, dark); c = g.times(c, .8 + b * .4)
    return g.done(g.mix((1 - g.crevice(.3)).step(.3, .9) * .45, c, tuple(x * .4 for x in lin(base))), None)
def gilded(name, base, deep, glow=.10):
    g = mats.G(name, 'metal'); c = g.mix(g.noise(3, 4).step(.35, .7), base, g.mix(.5, base, '#fff0b8')); c = g.mix((1 - g.crevice(.16, 8)).step(.15, .75) * .85, c, deep)
    return g.done(c, None, emit=(base, glow))
_fr = {}
def frieze(z0, h, ground='#8a3350', fig='#f0d29a'):
    """a running band of rosettes and leaves on a painted ground, drawn for one height only"""
    key = f'frieze {z0:.3f} {h:.3f} {ground}'
    if key in s.mat: return key
    g = mats.G(key, 'stone'); p = h * 1.5; q = g.u / p; x = (q.fract() - .5) * p / h; y = (g.z - z0) / h - .5
    d = (x * x + y * y).sqrt(); a = y._m('ARCTAN2', x); rose = d.step(.33, .29) * (1 - ((a * 4).sin().abs() * .5 + (d * 3).clamp()).step(.55, .42) * (d > .1) * .55)
    x2 = ((q + .5).fract() - .5) * p / h; leaf = ((x2.abs() * 1.5 + (y - (x2 * 9).sin() * .16).abs() * 2.4)).step(.52, .44); edge = (y.abs()).step(.43, .46); k = rose.max(leaf).max(edge).clamp()
    c = g.mix(k, g.times(ground, .75 + g.noise(2, 4) * .5), g.times(fig, .8 + g.noise(5, 4) * .4)); c = g.mix((1 - g.crevice(.2)).step(.3, .9) * .5, c, tuple(x * .35 for x in lin(ground))); s.mat[key] = g.done(c, k, .8, .03); return key
def painted(name, lower, upper, line, at=1.5):
    """a plastered wall with a coloured foot and a line above it, by height"""
    g = mats.G(name, 'plaster'); n = g.noise(2.2, 5); c = g.mix((g.z > at), lower, upper); c = g.mix((g.z > at) * (g.z < at + .09), c, line); c = g.times(c, .78 + n * .44); c = g.mix((1 - g.crevice(.4)).step(.3, .85) * .45, c, tuple(x * .4 for x in lin(upper))); return g.done(c, n, .3, .02)
def courtfloor(name):
    g = mats.G(name, 'stone'); j, a, b = g.blocks(1.25, 1.0, .026, u=g.x, v=g.y); mid = g.noise(2.1, 6, .62); big = g.noise(.25, 4)
    c = g.mix(b.step(.3, .9), '#cda480', '#deba92'); c = g.mix((a * 3.3).fract().step(.8, .95) * .5, c, '#b67861'); c = g.times(c, .86 + a * .16); c = g.mix(mid.step(.5, .8) * .35, c, '#9a6a50'); c = g.mix(big.step(.45, .7) * .4, c, '#d3a57c'); c = g.mix(j * .6, c, '#6b4535')
    return g.done(c, (1 - j) * 1.2 + mid * .4 + a * .3, .4, .02)
def radial(name, roundels=False, tone=('#d9b08a', '#ebcca0', '#c49476')):
    """paving laid in rings about the middle of the crossing, with great roundels let into it"""
    g = mats.G(name, 'stone'); r = (g.x * g.x + g.y * g.y).sqrt(); a = g.y._m('ARCTAN2', g.x) / (2 * pi) + .5; D = .95; k = (r / D).floor(); n = ((k + .5) * D * 2 * pi / 1.45).floor(); q = a * n + k * .37; i = q.floor()
    fu, fv = q.fract(), (r / D).fract(); eu = fu.min(1 - fu) * (r * 2 * pi / n); ev = fv.min(1 - fv) * D; j = eu.min(ev).step(.018, .006); c1 = ((i * 78.233 + k * 37.719).sin() * 43758.5453).fract(); c2 = ((i * 26.651 + k * 91.17).sin() * 24634.6345).fract()
    mid = g.noise(2.1, 6, .62); big = g.noise(.3, 4); c = g.mix(c2.step(.2, .9), tone[0], tone[1]); c = g.mix((c1 > .8) * .7, c, tone[2]); c = g.times(c, .84 + c1 * .2); c = g.mix(mid.step(.5, .8) * .3, c, '#94644c'); c = g.mix(j * .65, c, '#63402f'); c = g.mix(big.step(.48, .72) * .25, c, '#d9ad84')
    if roundels:
        for X, Y, R_, ground, star in ((0, 10.18, 1.3, '#5f2a4a', '#e9cb98'), (0, -10.18, 1.3, '#5f2a4a', '#e9cb98'), (9.93, 0, 1.45, '#2f7470', '#e9cb98'), (-9.93, 0, 1.45, '#2f7470', '#e9cb98')):
            u, v = g.x - X, g.y - Y; d = (u * u + v * v).sqrt() / R_; t = v._m('ARCTAN2', u); sp = ((t * 4).sin().abs()); m = d.step(1.0, .985); s8 = (d + (1 - sp) * .0).step(.24, .22).max(((d - .24) / .44 + sp ** .7).step(1.0, .96) * (d < .72)); ring = d.step(.86, .875).max(d.step(.76, .775) * d.step(.80, .785)); w = (.82 + mid * .36)
            c = g.mix(m, c, g.times(g.mix(s8.max(ring).clamp(), ground, star), w))
    return g.done(c, (1 - j) * 1.1 + mid * .4 + c1 * .3, .4, .02)
def gridded(name, each=3.6):
    g = mats.G(name, 'stone'); j, a, b = g.blocks(1.2, .9, .03, u=g.x, v=g.y); mid = g.noise(2.1, 6, .62); fx, fy = (g.x / each).fract(), (g.y / each).fract(); w = .075; k = (fx < w).max(fy < w); dia = ((fx - .5 - w / 2).abs() + (fy - .5 - w / 2).abs()); par = (((g.x / each).floor() + (g.y / each).floor()) * .5).fract()
    c = g.times(g.mix(b.step(.3, .9), '#d6aa84', '#e8c69c'), .84 + a * .2); c = g.mix(j * .55, c, '#6b4535'); c = g.mix(dia.step(.20, .19), c, g.mix((par > .25), '#5f2a4a', '#2f7470')); c = g.mix(dia.step(.145, .135), c, '#e9cb98'); c = g.mix(k, c, '#ecd2a6'); c = g.mix(mid.step(.45, .8) * .35, c, '#94644c'); return g.done(c, (1 - j) + mid * .4, .4, .02)
def claytile(name):
    g = mats.G(name, 'plaster'); q = g.z / .17; a = ((q.floor() * 12.98 + (g.x * 2.3).floor() * 7.7 + (g.y * 2.3).floor() * 3.1).sin() * 43758.5).fract(); c = g.mix(a.step(.1, .9), '#a9583c', '#d08a62'); c = g.mix(a.step(.9, 1), c, '#e0b088'); return g.done(g.times(c, q.fract().step(0, .25) * .3 + .7), q.fract(), .5, .03)
def mountain(name):
    """bare hills seen from far: broad folded beds that lie nearly level, scree in the hollows; nothing finer than the eye could hold at that distance"""
    g = mats.G(name, 'earth'); w = (g.noise(.022, 3) - .5) * 26 + (g.noise(.11, 3) - .5) * 4; q = ((g.z + g.x * .05 + g.y * .03 + w) / 15).fract()
    c = g.ramp(q, [(0, '#dcb28c'), (.16, '#e8c8a0'), (.24, '#bd8c74'), (.34, '#d2a482'), (.52, '#e2bc94'), (.60, '#b5826e'), (.70, '#cf9f80'), (.88, '#e6c6a2'), (1, '#dcb28c')]); c = g.mix(.35, c, '#d6aa88')
    c = g.mix(g.up.step(.80, .97) * .7, c, '#dfb48c'); c = g.times(c, .84 + g.noise(.16, 5) * .32); return g.done(c, g.noise(.3, 5), .5, .5)
STONE = dict(foot='#9c6a4c', warm='#d2875a')
s.mat.update(
    rose=mats.stone('rose', '#d6a07a', blocks=(1.2, .56), vary=.26, lichen=None, **STONE), gold=mats.stone('gold', '#ecca92', blocks=(1.5, .62), vary=.16, stain=.35, **STONE),
    cream=mats.stone('cream', '#f9e9c8', blocks=None, stain=.3, bump=.35, foot='#a9784f', warm='#e0ab78'), shaft=mats.stone('shaft', '#eed0a2', blocks=(40, 1.75), gap=.03, vary=.12, stain=.42, bump=.35, **STONE),
    bel=mats.stone('bel', '#f2d49c', blocks=(1.9, .8), vary=.16, stain=.35, **STONE), belshaft=mats.stone('belshaft', '#f6dcae', blocks=(40, 1.5), gap=.03, vary=.1, stain=.3, bump=.3, **STONE),
    granite=granite('granite', '#a4685e', '#54333a', '#e6b8a6'), porph=granite('porph', '#6e2f52', '#41192f', '#a86a86'), verd=granite('verd', '#3f8580', '#235552', '#8cc4b4'), ivory=granite('ivory', '#e4c79c', '#c69a70', '#f4e4c4'),
    gilt=gilded('gilt', '#dfa03a', '#6b3a14'), bronze=gilded('bronze', '#8a6238', '#33251c', .02), iron=mats.plain('iron', '#4a3a36', 'metal'),
    court=courtfloor('court'), flags=radial('flags', True), ringway=radial('ringway'), street=mats.paving('street', '#deb890', size=(1.5, .95), gap=.045, dusty=.28, dust='#dcb084'),
    mud=mats.plaster('mud', '#cf9f78', chips='#a0603e', vary=.2), lime=mats.plaster('lime', '#f2dcb8', chips='#c08058', foot='#b58058'), ochre=mats.plaster('ochre', '#dcae62', chips='#b87850', foot='#a8714f'), sage=mats.plaster('sage', '#a9b596', chips='#b88a62', foot='#a8714f'), cliff=mountain('cliff'), pink=mats.plaster('pink', '#dba07c', chips='#b87850', foot='#a8714f'), tile=claytile('tile'), clay=mats.plaster('clay', '#c98f62', vary=.2, foot='#a8714f'),
    plaza=gridded('plaza'), yard=mats.paving('yard', '#cfa17a', size=(1.6, 1.3), wild=True, dusty=.85, dust='#d3a47c', gap=.05), shop=painted('shop', '#8f2f2c', '#ecc99a', '#2f7f7a'), shop2=painted('shop2', '#2f6f70', '#e8c090', '#8c2f86'), dark=mats.plain('dark', '#3a2622'), dusk=mats.plain('dusk', '#5a3a30'),
    beam=mats.wood('beam', '#7c5538', along='x'), plank=mats.wood('plank', '#8a5f3e', along='z'), door=mats.wood('door', '#5d3426', along='z'), roof=mats.tiles('roof', '#ad6446', w=.42, l=.6, vary=.3), pale=mats.plain('pale', '#d8ab80'),
    soil=mats.earth('soil', '#d09a74', '#b67e5e', pebbles=.5, stone='#e6c09a'), bed=mats.earth('bed', '#9a6a4a', '#74503a', grass='#7f9646', grow=.45, pebbles=0), moss=mats.earth('moss', '#8a7a48', '#6b5a38', grass='#7d9440', grow=.9, pebbles=0))
CL = dict(purple=['#8c2f86', '#e8cf9c'], turq=['#2f8f8a', '#f0dcb0'], red=['#b3202c', '#e6b45a'], plum=['#6f2468', '#8c2f86'], sea=['#2f8f8a', '#277470'], saffron=['#d9962e', '#a33a26'], white=['#f0dfc0', '#e0c49a'])
for k, v in CL.items(): s.mat['c' + k] = mats.cloth('c' + k, v, each=.28 if k in ('purple', 'turq', 'red') else .1); s.mat['y' + k] = mats.cloth('y' + k, v, each=.28 if k in ('purple', 'turq', 'red') else .1, along='y'); s.mat['x' + k] = mats.cloth('x' + k, v, each=.28 if k in ('purple', 'turq', 'red') else .1, along='x')

# ------------------------------------------------------------------ shapes
def mould(path, prof, mat, closed=True, cap=None, soffit=None):
    """carry a profile [(out, z)...] along a plan walked anticlockwise; mat: one surface, or one for each band"""
    n = len(path); P = [W((*p, 0)) for p in path]; out = []
    for i in range(n):
        a = (P[i] - P[i - 1]).normalized() if closed or i else None; b = (P[(i + 1) % n] - P[i]).normalized() if closed or i < n - 1 else None; a = a or b; b = b or a
        na, nb = W((a.y, -a.x, 0)), W((b.y, -b.x, 0)); m = (na + nb); out.append(m / max(.2, 1 + na.dot(nb)))
    pt = lambda i, k: (P[i].x + out[i].x * prof[k][0], P[i].y + out[i].y * prof[k][0], prof[k][1])
    for k in range(len(prof) - 1):
        mm = mat[k] if isinstance(mat, (list, tuple)) else mat
        if mm is None: continue
        for i in range(n if closed else n - 1): j = (i + 1) % n; s.face([pt(i, k), pt(j, k), pt(j, k + 1), pt(i, k + 1)], mm)
    if cap: s.face([pt(i, len(prof) - 1) for i in range(n)], cap)
    if soffit: s.face([pt(i, 0) for i in range(n)][::-1], soffit)
def oblong(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def entab(x0, x1, y, z, h, t, fine=1, ground='#8a3350', fig='#f0d29a', gaps=None, mat='gold', crown='cream', dent=.24):
    """beam, painted frieze and cornice over a row of columns along local x, carved on all four sides"""
    q = lambda o, k: (o * h, z + k * h); f = frieze(round(s.M[-1].translation.z + z + .39 * h, 3), round(.25 * h, 3), ground, fig); R = oblong(x0, y - t, x1, y + t)
    if fine: pr = [q(0, 0), q(0, .11), q(.025, .12), q(.025, .25), q(.05, .26), q(.06, .33), q(.10, .37), q(.02, .39), q(.02, .64), q(.09, .67), q(.09, .76), q(.25, .78), q(.25, .86), q(.30, .90), q(.36, 1.0), q(-.1, 1.0)]; mt = [mat] * 5 + [crown] * 2 + [f] + [crown] * 7
    else: pr = [q(0, 0), q(.02, .33), q(.08, .37), q(.02, .39), q(.02, .64), q(.24, .76), q(.34, 1.0), q(-.1, 1.0)]; mt = [mat, crown, crown, f] + [crown] * 3
    mould(R, pr, mt, cap=crown, soffit=mat)
    if fine > 1:
        n = int((x1 - x0) / dent)
        for sd in (-1, 1):
            Y = y + sd * (t + .13 * h)
            for i in range(n): X = x0 + (i + .5) * (x1 - x0) / n; w = dent * .28; dh = .085 * h; zz = z + .672 * h; yo, yi = Y + sd * .035 * h, Y - sd * .045 * h; A = [(X - w, yo, zz), (X + w, yo, zz), (X + w, yo, zz + dh), (X - w, yo, zz + dh)]; s.face(A if sd < 0 else A[::-1], crown); B = [(X - w, yi, zz), (X + w, yi, zz), (X + w, yo, zz), (X - w, yo, zz)]; s.face(B if sd < 0 else B[::-1], crown); [s.face(c if (e * sd < 0) else c[::-1], crown) for e, c in ((-1, [(X - w, yo, zz), (X - w, yo, zz + dh), (X - w, yi, zz + dh), (X - w, yi, zz)][::-1]), (1, [(X + w, yo, zz), (X + w, yo, zz + dh), (X + w, yi, zz + dh), (X + w, yi, zz)]))]
def capital(r, hc, mat, fine, leaves=8):
    """a Corinthian capital on a neck of radius r, standing at z = 0: bell, two rows of acanthus that curl over, corner scrolls, a hollow-sided slab"""
    A = r * 1.62   # half the slab, corner to corner is more
    seg = {3: 10, 2: 8, 1: 8, 0: 6}[fine]
    if fine == 0: s.lathe(0, 0, 0, [(r, 0), (r * 1.25, hc * .45), (r * 1.1, hc * .5), (r * 1.6, hc * .88)], seg, mat); s.box(0, 0, hc * .86, A * 1.75, A * 1.75, hc * .14, mat); return
    s.lathe(0, 0, 0, [(r * 1.02, 0), (r * .98, hc * .45), (r * 1.12, hc * .74), (r * 1.38, hc * .87)] if fine > 1 else [(r * 1.1, 0), (r, hc * .07), (r * 1.1, hc * .7), (r * 1.3, hc * .87)], seg, mat)
    def leaf(a, h, w, out, rows):
        ca, sa = cos(a), sin(a); L = []
        for t, rr, zz, ww in rows: o = r * 1.03 + out * rr; z = hc * .05 + h * zz; W2 = w * ww; L.append(((ca * o - -sa * W2, sa * o - ca * W2, z), (ca * (o + w * .24 * (1 if ww > .2 else 0)), sa * (o + w * .24 * (1 if ww > .2 else 0)), z + .0), (ca * o - sa * W2, sa * o + ca * W2, z)))
        for p, q in zip(L, L[1:]): s.face([p[0], p[1], q[1], q[0]], mat); s.face([p[1], p[2], q[2], q[1]], mat)
    L3 = [(0, 0, 0, .6), (0, .08, .26, 1.04), (0, .13, .36, .88), (0, .30, .60, 1.06), (0, .56, .80, .80), (0, 1.0, .96, .52), (0, 1.16, .80, .08)]; U3 = [(0, .06, .40, .62), (0, .22, .60, 1.06), (0, .34, .70, .90), (0, .66, .88, .86), (0, 1.02, .97, .42), (0, 1.14, .85, .08)]
    L2 = [(0, 0, 0, .7), (0, .2, .6, 1.02), (0, .85, .96, .6), (0, 1.1, .82, .1)]; L1 = [(0, 0, 0, .8), (0, .3, .7, 1.0), (0, 1.0, .95, .2)]
    w = pi * r / leaves * 1.0
    for i in range(leaves): leaf(2 * pi * i / leaves, hc * .42, w, r * .40, {3: L3, 2: L2, 1: L1}[fine])
    if fine > 1:
        for i in range(leaves): leaf(2 * pi * (i + .5) / leaves, hc * .70, w * .98, r * .50, U3 if fine > 2 else L2)
    for i in range(4):   # scrolls under the corners, their faces sunk to an eye
        a = pi / 4 + i * pi / 2; d = A * 1.13; rs = hc * (.10 if fine > 1 else .11); n = {3: 9, 2: 6, 1: 5}[fine]; u = W((cos(a), sin(a), 0)); v = W((-sin(a), cos(a), 0)); c = u * d + W((0, 0, hc * .86 - rs)); hw = r * .13
        ring = [(cos(q), sin(q)) for q in (2 * pi * k / n for k in range(n))]; A0 = [c + u * p * rs + W((0, 0, q * rs)) - v * hw for p, q in ring]; B0 = [x + v * hw * 2 for x in A0]
        for k in range(n): j = (k + 1) % n; s.face([A0[k], B0[k], B0[j], A0[j]][::-1], mat); fine > 1 and (s.face([A0[k], A0[j], c - v * hw * .25], mat), s.face([B0[j], B0[k], c + v * hw * .25], mat))
        if fine == 1: s.face(A0, mat); s.face(B0[::-1], mat)
        if fine > 1:   # the stalk that feeds it
            p0, p1, p2 = u * r * 1.12 + W((0, 0, hc * .46)), u * r * 1.5 + W((0, 0, hc * .74)), u * (d - rs * .1) + W((0, 0, hc * .86))
            for a_, b_ in ((p0, p1), (p1, p2)):
                for sg in (1, -1): f = [a_ - v * hw, a_ + v * hw, b_ + v * hw, b_ - v * hw]; s.face(f if sg < 0 else f[::-1], mat)
    if fine > 1:
        pl = []
        for i in range(4):
            a = pi / 2 * i - pi / 4; c0, c1 = W((cos(a), sin(a))) * A * 1.36, W((cos(a + pi / 2), sin(a + pi / 2))) * A * 1.36; n = (c0 + c1).normalized(); t = (c1 - c0).normalized(); e = A * .13; c0, c1 = c0 + t * e, c1 - t * e
            for k in range(4 if fine > 2 else 3): q = k / (3 if fine > 2 else 2); p = c0.lerp(c1, q) - n * sin(pi * q) * A * .17; pl.append((p.x, p.y))
        mould(pl, [(-.10 * A, hc * .86), (0, hc * .90), (0, hc * .94), (.05 * A, hc * .955), (.05 * A, hc)], mat, cap=mat, soffit=mat) if fine > 2 else mould(pl, [(-.06 * A, hc * .86), (.03 * A, hc)], mat, cap=mat, soffit=mat)
        for i in range(4):
            with s.at(0, 0, hc * .90, i * pi / 2): s.box(0, -A * .80, -hc * .05, r * .42, r * .16, hc * .14, mat, bev=r * .05)
    else: s.box(0, 0, hc * .86, A * 1.8, A * 1.8, hc * .14, mat)
def column(x, y, z, h, r, fine=2, shaft='shaft', cap='cream', base='cream', bracket=None, hold=0, flutes=0, turn=0, plinth=True):
    """base, swelling shaft, capital. fine 3: near (about 850 triangles), 2: 330, 1: 110, 0: 40. bracket: the side (an angle) a console stands out on, two thirds up"""
    hc = r * 2.35; hb = r * 1.05; rt = r * .87; seg = {3: 14, 2: 12, 1: 8, 0: 6}[fine]
    with s.at(x, y, z, turn):
        if plinth: s.box(0, 0, -.02, r * 2.75, r * 2.75, hb * .36 + .02, base)
        zb = hb * .36
        if fine == 3: s.lathe(0, 0, zb, [(r * 1.28, 0), (r * 1.36, hb * .10), (r * 1.34, hb * .20), (r * 1.20, hb * .27), (r * 1.10, hb * .36), (r * 1.21, hb * .48), (r * 1.08, hb * .62), (r, hb * .74)], seg, base)
        elif fine == 2: s.lathe(0, 0, zb, [(r * 1.28, 0), (r * 1.36, hb * .12), (r * 1.12, hb * .32), (r * 1.20, hb * .5), (r, hb * .7)], seg, base)
        elif fine == 1: s.lathe(0, 0, zb, [(r * 1.35, 0), (r * 1.2, hb * .4), (r, hb * .6)], seg, base)
        z0, z1 = zb + hb * (.72 if fine > 1 else .6 if fine else 0), h - hc; H = z1 - z0; rr = lambda t: r + (rt - r) * t ** 1.6
        T = {3: (0, .33, .66, .975), 2: (0, .4, .75, 1), 1: (0, .5, 1), 0: (0, 1)}[fine]; pr = [(rr(t), z0 + H * t) for t in T]
        if fine == 3: pr += [(rt * 1.1, z0 + H * .982), (rt * 1.1, z0 + H * .996), (rt, z0 + H)]
        if flutes: s.lathe(0, 0, 0, pr[:len(T)], flutes * 2, shaft, plan=lambda a: 1 - .085 * (round(a / (2 * pi) * flutes * 2) % 2))
        else: s.lathe(0, 0, 0, pr, seg, shaft)
        with s.at(0, 0, z1, 0 if fine == 3 else 0): capital(rt, hc, cap, fine)
        if bracket is not None:
            zc = h * .60
            with s.at(0, 0, zc, bracket):
                w = r * .95; D = r * 2.15; pf = [(-r * .8, 0), (-D * .78, .62 * r), (-D * .92, .66 * r), (-D, .86 * r), (-D, 1.06 * r), (-r * .6, 1.06 * r)]
                for a_, b_ in zip(pf, pf[1:]): s.face([(-w, *a_), (-w, *b_), (w, *b_), (w, *a_)][::-1], base)
                s.face([(-w, *p) for p in pf], base); s.face([(w, *p) for p in pf][::-1], base); top = 1.06 * r
                if hold == 1: s.lathe(0, -D * .66, top, [(.07, 0), (.03, .05), (.11, .16), (.13, .26), (.07, .36), (.05, .42), (.09, .46)], 8, 'bronze')
                elif hold == 2: s.lathe(0, -D * .66, top, [(.09, 0), (.03, .04), (.03, .14), (.13, .2), (.15, .25), (.02, .23)], 8, 'bronze')
def rarch(x, w, spring, n=9, base=0): return [(x - w / 2, base)] + [(x - cos(pi * i / n) * w / 2, spring + sin(pi * i / n) * w / 2) for i in range(n + 1)] + [(x + w / 2, base)]
def archring(x, y, w, spring, t, d, mat, n=9, key=True):
    """the moulded band round an arch standing out by d from the wall face at y (seen from -y)"""
    for i in range(n):
        a, b = pi * i / n, pi * (i + 1) / n; p = lambda q, rr: (x - cos(q) * rr, spring + sin(q) * rr); r0, r1, r2 = w / 2, w / 2 + t * .55, w / 2 + t
        for ra, rb, da, db in ((r0, r0, 0, d * .6), (r0, r1, d * .6, d * .6), (r1, r1, d * .6, d), (r1, r2, d, d), (r2, r2, d, 0)):
            A, B, C, D = p(a, ra), p(b, ra), p(b, rb), p(a, rb); s.face([(A[0], y - da, A[1]), (B[0], y - da, B[1]), (C[0], y - db, C[1]), (D[0], y - db, D[1])], mat)
    if key: s.box(x, y - d * .5, spring + w / 2 - .02, t * .8, d * 1.9, t * 1.5, mat, bev=.02)
def merlon(w, h, t, mat, n=3):
    """a stepped merlon, its foot at z = 0, its face to -y"""
    L = []
    for i in range(n): L += [(-w / 2 + w / 2 * i / n * .92, h * i / n), (-w / 2 + w / 2 * i / n * .92, h * (i + 1) / n)]
    P = L + [(-x, z) for x, z in L[::-1]]
    s.face([(x, -t / 2, z) for x, z in P[::-1]], mat); s.face([(x, t / 2, z) for x, z in P], mat)
    for a, b in zip(P, P[1:]): s.face([(a[0], -t / 2, a[1]), (b[0], -t / 2, b[1]), (b[0], t / 2, b[1]), (a[0], t / 2, a[1])], mat)
def merlons(path, z, w, h, t, mat, gap=.25, closed=True, n=3):
    P = path + [path[0]] if closed else path
    for a, b in zip(P, P[1:]):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); k = max(1, round(L / (w * (1 + gap)))); th = math.atan2(b[1] - a[1], b[0] - a[0])
        for i in range(k):
            q = (i + .5) / k
            with s.at(a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q, z, th): merlon(L / k / (1 + gap), h, t, mat, n)
def drape(a, b, c, d, mat, sag=.12, n=6, hem=.16, post=None):
    """an awning: a b its high edge, d c its low edge; sagging, with a cut hem; seen from both sides"""
    a, b, c, d = (W(p) for p in (a, b, c, d))
    f = lambda u, v: a.lerp(b, u).lerp(d.lerp(c, u), v) - W((0, 0, sag * sin(pi * v) + sag * .5 * sin(pi * u) * (.3 + v) + .03 * abs(sin(u * n * pi * .5))))
    for i in range(n):
        for j in range(3): q = [f(i / n, j / 3), f((i + 1) / n, j / 3), f((i + 1) / n, (j + 1) / 3), f(i / n, (j + 1) / 3)]; s.face(q[::-1], mat); s.face([p - W((0, 0, .02)) for p in q], mat)
        u0, u1, um = i / n, (i + 1) / n, (i + .5) / n; e = W((0, 0, -hem)); q = [f(u0, 1), f(u1, 1), f(u1, 1) + e * .5, f(um, 1) + e, f(u0, 1) + e * .5]; s.face(q[::-1], mat); o = (c - b).normalized() * .02; s.face([p - o for p in q], mat)
    if post: [s.tube([(p.x, p.y, post[0]), (p.x, p.y, p.z + .05)], .035, 'plank', 5) for p in (c, d)]; s.tube([d, c], .025, 'plank', 4)
def bale(x, y, z, l, w, h, mat, turn=0, cord='#d8b070'):
    """a corded bale of silk, its edges rounded"""
    with s.at(x, y, z, turn):
        e = min(w, h) * .2; pr = [(-e, 0), (0, e * .8), (0, h - e), (-e, h)]; R = oblong(-l / 2, -w / 2, l / 2, w / 2); mould(R, pr, mat, cap=mat)
        for q in (-.26, .26): c = .018; X = q * l; mould(oblong(X - c, -w / 2, X + c, w / 2), [(.0, .02), (.014, e * .8), (.014, h - e), (-e + .012, h + .012)], cord)
def bales(x, y, z, n, seed, turn=0, k=1):
    """a stack, lower ones first"""
    C = ('cplum', 'csea', 'csaffron', 'cwhite', 'cplum', '#b3202c', 'cpurple', 'csea')
    with s.at(x, y, z, turn, k):
        for i in range(n): r = i % 3; l = i // 3; bale((r - 1) * .5 + .12 * (l % 2), .05 * rnd(i, seed), l * .36, .46, .7 - .1 * rnd(i, seed + 2), .36, C[int(rnd(i, seed + 5) * 8)], (rnd(i, seed + 1) - .5) * .25)
def brazier(x, y, z=0, h=1.15, f=.6, r=.36):
    """a bronze bowl on three lion-footed legs, burning"""
    with s.at(x, y, z):
        s.lathe(0, 0, 0, [(r * 1.5, 0), (r * 1.5, .08), (r * 1.3, .12), (0, .12)], 14, 'cream')
        for i in range(3): a = i * 2.094 + .5; c, d = cos(a), sin(a); s.tube([(c * r * 1.15, d * r * 1.15, .1), (c * r * .8, d * r * .8, h * .32), (c * r * .55, d * r * .55, h * .62), (c * r * .9, d * r * .9, h * .86)], .035, 'bronze', 5); s.box(c * r * 1.15, d * r * 1.15, .1, .11, .11, .07, 'bronze', turn=a, bev=.02)
        s.lathe(0, 0, h * .40, [(0, 0), (r * .5, .02), (r * .5, .05), (0, .06)], 10, 'bronze')
        s.lathe(0, 0, h * .76, [(.03, 0), (r * .6, .05), (r * .95, .17), (r * 1.12, .27), (r * 1.16, .30), (r * 1.04, .30), (r * .9, .22), (0, .2)], 14, 'bronze'); s.lathe(0, 0, h * .76 + .215, [(r * .92, 0), (r * .5, .06), (0, .09)], 9, s_ember)
    s.fire(x, y, z + h * .76 + .2, f)
s.mat['ember'] = mats.plain('ember', '#c8481c', 'earth', .6, emit=('#ff7a2a', 1.6)); s_ember = 'ember'
def urn(x, y, z, k=1, mat='cream', seg=12): s.lathe(x, y, z, [(.26 * k, 0), (.26 * k, .07 * k), (.10 * k, .14 * k), (.12 * k, .22 * k), (.34 * k, .44 * k), (.40 * k, .62 * k), (.32 * k, .78 * k), (.20 * k, .86 * k), (.27 * k, .96 * k), (.20 * k, .97 * k), (.15 * k, .88 * k), (0, .86 * k)], seg, mat)
def ribs(a, b, c, d, step=.42, mat='tile', k=.07):
    """the rounded cover tiles of a roof, running from the eaves a b up to d c"""
    a, b, c, d = (W(p) for p in (a, b, c, d)); n = max(1, int((b - a).length / step)); up = (b - a).cross(d - a).normalized(); u = (b - a).normalized() * k
    if up.z < 0: a, b, c, d = b, a, d, c; up = -up; u = -u
    for i in range(n): q = (i + .5) / n; p, r = a.lerp(b, q), d.lerp(c, q); e = up * k * .95; o = (p - r).normalized() * .06; (s.face([p - u + o, r - u, r + e, p + e + o][::-1], mat), s.face([p + u + o, p + e + o, r + e, r + u][::-1], mat), s.face([p - u + o, p + u + o, p + e + o], mat))
def endface(x, y, w, hh, kind=0, mat='gold'):
    """the end of a row of buildings where it meets the crossing: dressed, with pilasters, a crown, and a street fountain or a shop"""
    with s.at(x, y, 0):
        q = rarch(0, 1.5, 2.1, 9, .75) if kind == 0 else rarch(0, 1.7, 1.9, 9)
        s.slab(rect(-w / 2, -.3 if kind == 0 else 0, w / 2, hh), [q], .55, mat, jamb='cream', back='turqs' if kind == 0 else 'dusk', edge=True); archring(0, 0, q[-1][0] * 2, 2.1 if kind == 0 else 1.9, .26, .1, 'cream', 9)
        for e in (-1, 1): X = e * (w / 2 - .24); s.box(X, -.06, -.2, .5, .22, .75, 'cream'); s.box(X, -.03, .55, .38, .14, hh - 1.45, 'cream'); s.box(X, -.06, hh - .95, .5, .24, .32, 'cream', taper=1.12)
        mould([(-w / 2, 0), (w / 2, 0)], [(.06, hh - .6), (.06, hh - .5), (.02, hh - .48), (.02, hh - .28), (.12, hh - .22), (.28, hh - .14), (.34, hh), (-.3, hh)], ['cream', 'cream', frieze(hh - .48, .2, '#2c6f72'), 'cream', 'cream', 'cream', 'cream'], closed=False)
        s.box(0, -.05, 3.55, w - .9, .16, .14, 'cream'); m = hh * .5 + 1.9; s.box(0, -.03, m - .75, .95, .12, 1.5, 'cream'); s.face([(-.32, -.1, m - .6), (.32, -.1, m - .6), (.32, -.1, m + .55), (-.32, -.1, m + .55)], 'dusk'); [s.face([(a, -.13, m - .6), (a + .29, -.13, m - .6), (a + .29, -.13, m + .55), (a, -.13, m + .55)], '#2f7f7a') for a in (-.62, .33)]
        if kind == 0:
            mould([(cos(t) * 1.12, -.12 + sin(t) * .95) for t in (pi + pi * i / 10 for i in range(11))], [(.1, -.2), (.1, .1), (0, .18), (0, .56), (.1, .64), (.1, .74), (-.1, .74), (-.1, .45)], 'cream', closed=False); s.water([(cos(t) * 1.02, -.12 + sin(t) * .86) for t in (pi + pi * i / 10 for i in range(11))], .60, deep='#12484c', shallow='#2f8f8a', wave=.35)
            s.box(0, .3, 1.5, .5, .34, .46, 'bronze', bev=.08); s.tube([(0, .12, 1.68), (0, -.2, 1.64)], .06, 'bronze', 6); s.tube([(0, -.2, 1.6), (0, -.34, 1.3), (0, -.4, .6)], .03, '#bfe6e0', 5)
        else: drape((-1.25, -.12, 3.3), (1.25, -.12, 3.3), (1.25, -1.5, 2.6), (-1.25, -1.5, 2.6), ('cpurple', 'cturq', 'cred')[kind % 3], .1, 6, .18, (0,)); s.box(.1, -.55, 0, 1.6, .55, .8, 'plank', 'beam'); bale(-.35, -.55, .8, .5, .4, .2, 'cplum', .1); bale(.35, -.5, .8, .5, .42, .26, 'csea', -.1)
def relief(L, H, seed=0, upper=True):
    """gives a long plain wall (its face at y = 0 towards -y, from x = 0 to L) a rhythm: piers, doors set deep in frames, arched niches with jars, shutters, trellised vines"""
    n = max(1, round(L / 3.1)); b = L / n; lo = min(H * .62, 3.7); mould([(0, 0), (L, 0)], [(0, -.3), (.14, -.3), (.14, .5), (0, .6)], [None, 'rose', 'cream'], closed=False); mould([(0, 0), (L, 0)], [(0, lo), (.1, lo + .05), (.13, lo + .2), (0, lo + .24)], 'cream', closed=False)
    for i in range(n + 1): x = min(L - .22, max(.22, i * b)); s.box(x, -.06, -.3, .44, .26, H + .1, 'cream'); s.box(x, -.09, H - .45, .6, .36, .3, 'cream', taper=1.1)
    for i in range(n):
        x = (i + .5) * b; k = (i * 2 + seed) % 5
        if k in (0, 3):
            for q in (-1, 1): s.box(x + q * .68, -.10, -.3, .26, .42, 2.62, 'cream')
            s.box(x, -.12, 2.32, 1.9, .48, .3, 'cream', bev=.06); s.face([(x - .55, -.02, 0), (x + .55, -.02, 0), (x + .55, -.02, 2.32), (x - .55, -.02, 2.32)], 'door'); s.box(x, -.05, 0, .06, .07, 2.3, 'plank'); [s.box(x, -.045, q, 1.1, .05, .09, 'bronze') for q in (.45, 1.25, 2.0)]; s.box(x, -.3, -.3, 1.5, .5, .40, 'cream')
        elif k in (1, 4):
            A = rarch(x, 1.0, 1.75, 7, .85); s.face([(p, -.015, q) for p, q in ([A[0]] + [A[-1]] + A[-2:0:-1])], ('turqs', 'dusk')[k == 4]); archring(x, 0, 1.0, 1.75, .2, .16, 'cream', 7); [s.box(x + q * .6, -.06, .85, .2, .2, .9, 'cream') for q in (-1, 1)]; s.box(x, -.12, .7, 1.6, .36, .16, 'cream'); urn(x, -.17, .86, .8, ('bronze', 'cream')[k == 4], 8)
        else:
            for q in (-.8, -.27, .27, .8): s.box(x + q, -.07, .1, .05, .05, lo - .4, 'plank')
            for q in (.6, 1.4, 2.2, 3.0): s.box(x, -.1, q, 1.8, .05, .05, 'plank')
            for q in range(9): s.plant('vine', x + (rnd(q, seed + i) - .5) * 1.5, -.22, .1 + (lo - .9) * (q / 9) - .25, h=.95, seed=q % 2, tint=(.62, .70, .46))
        if upper:
            zz = lo + (H - .5 - lo) * .5 - .5; s.box(x, -.06, zz - .12, 1.2, .24, .12, 'cream'); [s.box(x + q * .46, -.05, zz, .16, .18, 1.1, 'cream') for q in (-1, 1)]; s.box(x, -.08, zz + 1.1, 1.3, .3, .15, 'cream'); s.face([(x - .38, -.015, zz), (x + .38, -.015, zz), (x + .38, -.015, zz + 1.1), (x - .38, -.015, zz + 1.1)], 'dark' if k == 2 else ('#2f7f7a', '#7a3a4a')[k % 2])
def planter(x, y, z=0, w=1.1, kind='oleander', turn=0, h=1.1):
    with s.at(x, y, z, turn): mould(oblong(-w / 2, -w / 2, w / 2, w / 2), [(.05, -.05), (.05, .1), (0, .14), (0, .42), (.06, .47), (.06, .55), (-.1, .55), (-.1, .47)], 'cream', cap='bed')
    s.plant(kind, x, y, z + .42, h=h, seed=int(x * 7 + y * 3) % 2)
def steps(x, y, z, w, n, rise, tread, mat, turn=0):
    """a flight going up towards +y from y = 0"""
    with s.at(x, y, z, turn):
        for i in range(n): a = i * tread; zt = (i + 1) * rise; s.face([(-w / 2, a, zt - rise - (.3 if i == 0 else 0)), (w / 2, a, zt - rise - (.3 if i == 0 else 0)), (w / 2, a, zt), (-w / 2, a, zt)], mat); s.face([(-w / 2, a, zt), (w / 2, a, zt), (w / 2, a + tread, zt), (-w / 2, a + tread, zt)], mat)
        for sd in (-1, 1): P = [(0, -.3)] + [q for i in range(n) for q in ((i * tread, (i + 1) * rise), ((i + 1) * tread, (i + 1) * rise))] + [(n * tread, -.3)]; F = [(sd * w / 2, a, b) for a, b in P]; s.face(F if sd < 0 else F[::-1], mat)
def house(x, y, z, w, d, h, turn=0, mat='lime', seed=0, door=True, trim='cream'):
    """a flat-roofed house with a parapet, a real door and shuttered windows"""
    with s.at(x, y, z, turn):
        a, b = w / 2, d / 2; R = oblong(-a, -b, a, b); mould(R, [(0, -.6), (0, h), (-.16, h), (-.16, h - .35)], [mat, trim, mat], cap='pale')
        if door:
            X = (rnd(seed, 1) - .5) * w * .5; s.box(X, -b - .03, -.1, .95, .14, 1.62, trim); s.face([(X - .33, -b - .11, 0), (X + .33, -b - .11, 0), (X + .33, -b - .11, 1.36), (X - .33, -b - .11, 1.36)], 'door')
        for i in range(max(1, int(w / 1.5))):
            if h > 2.4:
                X = -a + (i + .5) * w / max(1, int(w / 1.5)); s.box(X, -b - .02, h - 1.15, .52, .1, .66, trim); s.face([(X - .18, -b - .08, h - 1.06), (X + .18, -b - .08, h - 1.06), (X + .18, -b - .08, h - .58), (X - .18, -b - .08, h - .58)], ('door', '#2f7f7a', 'dark', '#7a2a4a')[int(rnd(i, seed) * 4)])
        for sd in (-1, 1):
            for i in range(max(1, int(d / 1.9))): Y = -b + (i + .5) * d / max(1, int(d / 1.9)); X = sd * (a + .012); f = [(X, Y - .17, h - 1.06), (X, Y + .17, h - 1.06), (X, Y + .17, h - .6), (X, Y - .17, h - .6)]; s.face(f if sd > 0 else f[::-1], 'dark')
        bandc = ('#8c3a34', '#2f7f7a', '#7a2a62', '#c98a2e')[int(rnd(seed, 12) * 4)]
        if rnd(seed, 11) > .35: mould(R, [(.025, h * .30), (.025, h * .30 + .16)], bandc); mould(R, [(.025, h - .34), (.025, h - .2)], bandc)
        for i in range(int(w / .55)): s.box(-a + .3 + i * .55, -b - .1, h - .46, .09, .3, .09, 'beam')
        if door and rnd(seed, 13) > .4: m = ('cpurple', 'cturq', 'cred', 'cwhite')[int(rnd(seed, 14) * 4)]; drape((X - .8, -b - .12, 2.0), (X + .8, -b - .12, 2.0), (X + .8, -b - 1.1, 1.62), (X - .8, -b - 1.1, 1.62), m, .06, 4, .12, (-.1,))
        if rnd(seed, 15) > .6: [s.box(a + .32, -b + .25 + i * .3, -.3, .64, .3, .3 + (i + 1) * h / max(1, int((d - .4) / .3)), mat) for i in range(int((d - .4) / .3))]
        if rnd(seed, 7) > .55: s.box((rnd(seed, 8) - .5) * w * .4, b * .35, h - .36, w * .36, d * .36, 1.25, mat)
        elif rnd(seed, 9) > .6: m = ('xpurple', 'xturq', 'xred')[seed % 3]; z1 = h + .75; drape((-a * .7, b * .7, z1), (a * .5, b * .7, z1), (a * .5, -b * .5, z1 - .12), (-a * .7, -b * .5, z1 - .12), m, .1, 3, .1); [s.tube([(X, Y, h - .4), (X, Y, z1)], .035, 'plank', 4) for X in (-a * .7, a * .5) for Y in (b * .7, -b * .5)]

# ------------------------------------------------------------------ the land
AX = 4 * deg                       # the Great Colonnade runs 4 degrees right of straight away
def pol(az, r): return sin(az * deg) * r, cos(az * deg) * r
def azof(x, y): return math.degrees(math.atan2(x, y)) % 360
def bump(a, c, w): d = abs((a - c + 180) % 360 - 180); return sm(d, w, w * .45)
def h(x, y):
    r = math.hypot(x, y)
    if r < 9: return -.06
    a = azof(x, y); k = sm(r, 9, 20); z = -.06 - .03 * k + .05 * fbm(x * .16, y * .16) * k
    z -= 1.1 * sm(x, 24, 40) * bump(a, 100, 62)                                                    # the oasis lies a little lower
    z += (sm(r, 62, 150) * 13 + 1.6 * fbm(x * .03, y * .03, 2)) * bump(a, 180, 62) * sm(r, 62, 90)   # the plain tilts up to the south, so the camps show
    hill = bump(a, 236, 40) * sm(r, 64, 100)
    if hill: z += hill * (12 + 9 * fbm(x * .02, y * .02, 5) - 5.5 * sm(r, 70, 90) * max(0, 1 - 3.2 * abs(noise3(x * .032 + 4, y * .032, 2))) ** 1.5 + .5 * fbm(x * .1, y * .1, 1)) * (1 - .25 * sm(r, 130, 200))
    far = sm(r, 150, 330)
    hi = .5 + .5 * max(bump(a, 325, 70), .9 * bump(a, 250, 50), .55 * bump(a, 170, 50)) - .42 * bump(a, 95, 52)
    if far:
        mass = max(0, .5 + 1.0 * noise3(x * .0075 + 3, y * .0075, 1) + .35 * noise3(x * .017, y * .017, 5)); rav = max(0, 1 - 2.6 * abs(noise3(x * .020 + 1.5 * noise3(x * .01, y * .01, 8), y * .020, 3))) ** 1.4; rav2 = max(0, 1 - 2.6 * abs(noise3(x * .05, y * .05, 6)))
        H = 66 * min(1.25, mass) ** .85; z += far * max(0, hi) * (H * (1 - .58 * rav - .18 * rav2) + 3 * fbm(x * .04, y * .04, 4, 2))
    return z
SOIL = mix3(lin('#d09a74'), lin('#b67e5e'), .45); to = lambda c, k=1: tuple(k * a / b for a, b in zip(lin(c), SOIL))
def tint(x, y, z):
    r = math.hypot(x, y); a = azof(x, y); n = fbm(x * .05, y * .05, 3); c = mix3(to('#c98d66'), to('#dba97e'), sm(n, -.3, .4))
    c = mix3(c, to('#c4aa62'), .75 * bump(a, 140, 34) * sm(r, 34, 50) * sm(fbm(x * .045, y * .07, 7), -.1, .12) * (1 - sm(r, 120, 150)))
    c = mix3(c, mix3(to('#66702f'), to('#b3a064'), sm(n, -.2, .35)), bump(a, 96, 62) * sm(r, 21, 30) * (1 - sm(r, 125, 190) * .8))
    c = mix3(c, mix3(to('#e2b38c'), to('#b57a62'), sm(fbm(x * .02, y * .02, z * .05), -.25, .3)), sm(r, 110, 220) * (1 - bump(a, 96, 55)))
    c = mix3(c, to('#564e57'), .9 * bump(a, 184, 46) * sm(r + 40 * fbm(x * .012, y * .012, 9), 170, 215)); return c
FAR = 138
def rocky(x, y): r = math.hypot(x, y); return r > FAR or r > 70 and bump(azof(x, y), 236, 40) * sm(r, 64, 100) + .12 * fbm(x * .08, y * .08) > .38
s.land(h, tint, 'soil', r0=7, r1=420, rings=104, around=204, grow=2.3, hole=lambda x, y: rocky(x, y))
def tint2(x, y, z): r = math.hypot(x, y); a = azof(x, y); c = mix3((.66, .60, .80), (1.16, 1.08, .96), sm(z + 9 * fbm(x * .03, y * .03, 11), 4, 40)) if r > 150 else (1.02, .98, .96); return mix3(c, (.34, .33, .42), .85 * bump(a, 184, 46) * sm(r + 40 * fbm(x * .012, y * .012, 9), 170, 215))
s.land(h, tint2, 'cliff', r0=7, r1=420, rings=104, around=204, grow=2.3, hole=lambda x, y: not rocky(x, y))

LAB[0] = 'crossing'
# ------------------------------------------------------------------ the crossing
def band(f0, f1, z, mat, seg=96, extra=[]):
    """a flat ring between two outlines given by angle"""
    A = sorted([2 * pi * i / seg for i in range(seg)] + extra); A.append(2 * pi)
    for a, b in zip(A, A[1:]):
        if b - a < 1e-5: continue
        p, q, u, v = f0(a), f0(b), f1(b), f1(a); s.face([(*p, z), (*v, z), (*u, z), (*q, z)], mat)
def sq(w, d): return lambda a: (lambda k: (cos(a) * k, sin(a) * k))(min(w / max(1e-6, abs(cos(a))), d / max(1e-6, abs(sin(a)))))
def ci(r): return lambda a: (cos(a) * r, sin(a) * r)
FX, FY = 7.25, 7.75
with s.on('floor'): s.prism(oblong(-FX, -FY, FX, FY), -.5, .5, 'court')
def inlay(x0, y0, x1, y1, n, z=0, cols=('porph', 'verd')):
    """a strip of squares, each with a lozenge let in; nothing overlaps"""
    along = abs(x1 - x0) > abs(y1 - y0)
    for i in range(n):
        if along: a, b, c, d = x0 + (x1 - x0) * i / n, y0, x0 + (x1 - x0) * (i + 1) / n, y1
        else: a, b, c, d = x0, y0 + (y1 - y0) * i / n, x1, y0 + (y1 - y0) * (i + 1) / n
        mx, my = (a + c) / 2, (b + d) / 2; L = [(mx, b), (c, my), (mx, d), (a, my)]; K = [(a, b), (c, b), (c, d), (a, d)]; s.face([(*p, z) for p in L], cols[i % 2])
        for p, q, r_ in ((K[0], L[0], L[3]), (K[1], L[1], L[0]), (K[2], L[2], L[1]), (K[3], L[3], L[2])): s.face([(*p, z), (*q, z), (*r_, z)], 'ivory')
BW = .5; X1, Y1 = FX + BW, FY + BW
def rim(x0, y0, x1, y1, w, mat, z=0):
    for q in (oblong(x0 - w, y0 - w, x1 + w, y0), oblong(x0 - w, y1, x1 + w, y1 + w), oblong(x0 - w, y0, x0, y1), oblong(x1, y0, x1 + w, y1)): s.face([(*p, z) for p in q], mat)
with s.on('floor'):
    rim(-FX, -FY, FX, FY, .10, 'ivory'); a, b = FX + .1, FY + .1; w = .46
    inlay(-a, -b - w, a, -b, 32); inlay(-a, b, a, b + w, 32); inlay(-a - w, -b, -a, b, 34); inlay(a, -b, a + w, b, 34)
    for i in (-1, 1):
        for j in (-1, 1): x, y = i * (a + w / 2), j * (b + w / 2); s.face([(x + p * w / 2, y + q * w / 2, 0) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 'porph')
    rim(-a - w, -b - w, a + w, b + w, .12, 'ivory')
IX, IY = a + w + .12, b + w + .12
with s.on('floor'): CN = math.atan2(IY, IX); band(sq(IX, IY), ci(11.9), 0, 'flags', 96, [CN, pi - CN, pi + CN, 2 * pi - CN]); band(ci(11.9), ci(12.05), 0, 'ivory'); band(ci(12.05), ci(12.5), 0, 'porph'); band(ci(12.5), ci(12.65), 0, 'ivory')
band(ci(12.65), ci(17.2), 0, 'ringway', 72)
s.lathe(0, 0, 0, [(17.95, -.4), (17.75, -.01), (17.68, 0), (17.2, 0)], 72, 'cream')

def tetra(x, y, turn=0, hc=4.35):
    """one of the four: a stepped plinth, four columns of rose granite, a carved canopy; a great bronze lampstand in its middle"""
    H0, r = 1.45, .29; c = 1.18
    with s.at(x, y, 0, turn):
        for w, z0, z1 in ((2.35, -.3, .2), (2.12, .2, .4)): mould(oblong(-w, -w, w, w), [(0, z0), (0, z1 - .04), (-.04, z1), (-.26, z1)], 'cream')
        w = 1.86; mould(oblong(-w, -w, w, w), [(.14, .4), (.14, .52), (.04, .60), (0, .66), (0, H0 - .24), (.05, H0 - .20), (.14, H0 - .10), (.14, H0), (-.1, H0)], ['cream'] * 3 + ['gold'] + ['cream'] * 4, cap='cream')
        for k in range(4):   # sunk panels with a garland of bronze
            with s.at(0, 0, 0, k * pi / 2):
                [s.box(u, -w - .02, .70, 2.9 if v else .1, .05, .09 if v else H0 - .98, 'cream') for u, v in ((-1.45, 0), (1.45, 0))]; [s.box(0, -w - .02, zz, 2.8, .05, .08, 'cream') for zz in (.70, H0 - .37)]
                for g in (-1, 0, 1): s.tube([(g * .85 - .38, -w - .03, 1.02), (g * .85 - .2, -w - .07, .88), (g * .85, -w - .08, .83), (g * .85 + .2, -w - .07, .88), (g * .85 + .38, -w - .03, 1.02)], .035, 'bronze', 4)
        for i in (-1, 1):
            for j in (-1, 1): column(i * c, j * c, H0, hc, r, 3, 'granite', 'cream')
        zt = H0 + hc; e = c + .20; f = frieze(round(zt + .27, 3), .2, '#2c6f72'); i0 = c - .2
        mould(oblong(-e, -e, e, e), [(0, zt), (0, zt + .09), (.02, zt + .10), (.02, zt + .20), (.07, zt + .25), (.015, zt + .27), (.015, zt + .47), (.07, zt + .5), (.07, zt + .57), (.21, zt + .59), (.21, zt + .66), (.27, zt + .74), (.27, zt + .77), (-.05, zt + .80)], ['gold'] * 4 + ['cream'] + [f] + ['cream'] * 7)
        for k in range(4):
            with s.at(0, 0, 0, k * pi / 2):
                for q in range(13): s.box(-e - .04 + (2 * e + .08) * (q + .5) / 13, -e - .115, zt + .505, .10, .085, .07, 'cream')
                s.face([(-e, -e, zt), (-i0, -i0, zt), (i0, -i0, zt), (e, -e, zt)], 'gold'); s.face([(-i0, -i0, zt), (-i0, -i0, zt + .45), (i0, -i0, zt + .45), (i0, -i0, zt)], 'gold')
        s.face([(-i0, -i0, zt + .45), (-i0, i0, zt + .45), (i0, i0, zt + .45), (i0, -i0, zt + .45)], '#2f6f7a')
        for p in (-.5, 0, .5): [s.box(p, 0, zt + .34, .09, 2 * i0, .11, 'gilt'), s.box(0, p, zt + .35, 2 * i0, .09, .10, 'gilt')]
        z = zt + .80; mould(oblong(-e, -e, e, e), [(.05, z), (-.25, z + .18), (-.62, z + .33), (-1.0, z + .42)], 'gold', cap='cream'); urn(0, 0, z + .40, 1.0, 'gilt', 14)
        for i in (-1, 1):
            for j in (-1, 1):
                with s.at(i * (e + .08), j * (e + .08), z - .02, math.atan2(j, i) + pi / 2): s.face([(-.16, 0, 0), (.16, 0, 0), (.13, 0, .24), (0, -.05, .42), (-.13, 0, .24)], 'cream'); s.face([(-.16, .08, 0), (.16, .08, 0), (.13, .08, .24), (0, .03, .42), (-.13, .08, .24)][::-1], 'cream'); s.face([(.16, 0, 0), (.16, .08, 0), (.13, .08, .24), (.13, 0, .24)], 'cream'); s.face([(-.16, 0, 0), (-.16, .08, 0), (-.13, .08, .24), (-.13, 0, .24)][::-1], 'cream'); s.face([(.13, 0, .24), (.13, .08, .24), (0, .03, .42), (0, -.05, .42)], 'cream'); s.face([(-.13, 0, .24), (-.13, .08, .24), (0, .03, .42), (0, -.05, .42)][::-1], 'cream')
        s.lathe(0, 0, H0, [(.42, 0), (.42, .12), (.2, .2), (.1, .3), (.09, 1.2), (.16, 1.28), (.09, 1.36), (.1, 1.62), (.4, 1.8), (.5, 1.95), (.44, 1.96), (.36, 1.86), (0, 1.84)], 12, 'bronze')
    s.fire(x, y, H0 + 1.84, .8)
T4 = ((14.2, 9.6, 0), (-11.4, 11.6, 0), (-13.0, -11.2, 0, 3.75), (14.8, -14.2, 0, 3.75))
for t in T4: tetra(*t)
for x, y in ((9.6, 6.6), (-9.4, 6.6), (-9.6, -6.4), (9.6, -6.6)): brazier(x, y)

def rug(x, y, turn, mat, edge, w=2.0, d=1.3, n=5, seed=0):
    with s.at(x, y, 0, turn):
        s.box(0, 0, -.02, w, d, .045, edge); s.box(0, 0, .0, w - .22, d - .22, .032, mat); s.box(0, 0, .0, w - .62, d - .62, .04, 'cwhite'); s.box(0, 0, .0, w - .74, d - .74, .047, mat)
        for i in range(n):
            a, b = -w / 2 + .3 + (w - .6) * i / max(1, n - 1), (rnd(i, seed) - .5) * (d - .6); q = int(rnd(i, seed + 4) * 4)
            if q == 0: bale(a, b, .04, .34, .26, .2, ('cplum', 'csea', 'csaffron', '#b3202c')[i % 4], rnd(i, 2))
            elif q == 1: s.lathe(a, b, .04, [(.07, 0), (.14, .12), (.13, .24), (.05, .33), (.08, .38)], 9, 'bronze')
            elif q == 2: s.lathe(a, b, .04, [(.0, 0), (.15, .01), (.2, .08), (.18, .08), (0, .03)], 10, 'gilt')
            else: s.lathe(a, b, .04, [(.13, 0), (.17, .1), (.15, .2), (.12, .2), (0, .14)], 9, ('#c9742e', '#8c2f86', '#d6a13c')[i % 3])
for i, (x, y, t, m, e) in enumerate(((6.9, 14.6, -.3, 'cplum', '#2f7f7a'), (-4.9, 15.0, .25, 'csea', '#8c2f86'), (8.6, -14.0, .5, 'cred', '#5a2a4a'), (-7.9, -14.4, -.4, 'cplum', '#c98a2e'), (-13.9, 6.2, 1.5, 'csea', '#a33a26'), (12.9, 4.9, 1.7, 'cred', '#2f7f7a'), (-14.2, -5.6, 1.4, 'cplum', '#2f7f7a'), (-.6, -15.2, 0, 'csea', '#a33a26'))): rug(x, y, t, m, e, seed=i * 3)
def bench(x, y, turn, w=2.4):
    with s.at(x, y, 0, turn): s.box(0, 0, .36, w, .62, .12, 'cream', bev=.03); [(s.box(q * (w / 2 - .28), 0, -.05, .22, .5, .42, 'cream', taper=.8), s.box(q * (w / 2 - .28), 0, -.05, .3, .6, .12, 'cream')) for q in (-1, 1)]
for x, y, t in ((13.1, 2.9, pi / 2), (13.1, -4.3, pi / 2), (-14.9, 9.4, pi / 2 + .2), (4.5, -16.0, .1), (-4.4, -16.1, -.1)): bench(x, y, t)
LAB[0] = 'colonnade'
# ------------------------------------------------------------------ the Great Colonnade
SX, CH, CR, BAY = 5.3, 6.5, .36, 2.3     # half the street, column height, radius, spacing
ENT = 1.15
def detail(r): return 3 if r < 30 else 2
def row(x, y0, n, face, first=0, sheet=None, zb=.3, seedk=0):
    """n columns along the street at x with their beam; face: which way the brackets look"""
    for i in range(n):
        y = y0 + i * BAY; f = detail(y)
        with s.on('near' if y < 40 else 'mid'): column(x, y, zb, CH, CR, f, bracket=face, hold=int(rnd(i, 3 + seedk) * 3) if f > 1 else 0)
    L0, L1 = y0 - .55, y0 + (n - 1) * BAY + .55; cut = [L0] + [c for c in (29.6, 41.0) if L0 + 1 < c < L1 - 1] + [L1]
    for a, b in zip(cut, cut[1:]):
        f = 2 if b < 30 else 1 if b < 45 else 0
        with s.on('near' if b < 42 else 'mid'), s.at(x, 0, 0, pi / 2): entab(a, b - (.0 if b == L1 else 0), 0, zb + CH, ENT, .31, f, dent=.26)
def shopstreet(x0, y0, bays, sgn):
    """the covered walk and the shops behind a row: wall at x0 (street side), rooms going back. sgn -1: on the left of the street"""
    D = 2.7; WH = 7.9; zf = .3
    for i in range(bays):
        y = y0 + i * BAY * 1.5; w = BAY * 1.5; near = y < 42; sh = 'near' if near else 'mid'; cm = ('shop', 'shop2')[i % 2 if i % 5 else 0]
        with s.on(sh), s.at(x0, y + w / 2, 0, pi / 2 if sgn < 0 else -pi / 2):   # local -y looks at the street
            door = rarch(0, 1.9, 1.95, 7) if i % 3 == 1 else rect(-.98, 0, .98, 2.7); win = [rect(-.34, 4.5, .34, 5.5)]
            s.slab(rect(-w / 2, 0, w / 2, WH), [[(a, b + (zf if b else 0)) for a, b in door]] + win, .45, 'gold', jamb='cream', edge=False, face=cm if i % 4 != 2 else 'gold')
            s.box(0, -.06, 2.7 + zf + (.12 if i % 3 == 1 else 0), 2.5, .2, .2, 'cream', bev=.04); [s.box(q * 1.16, -.05, zf, .26, .14, 2.72 if i % 3 != 1 else 2.1, 'cream') for q in (-1, 1)]; s.box(0, -.04, 4.3, 1.0, .14, .14, 'cream'); s.box(w / 2, -.07, zf, .42, .2, 6.2, 'cream' if near else 'gold')
            r_ = .45; s.face([(-w / 2, D, 0), (w / 2, D, 0), (w / 2, D, 3.6), (-w / 2, D, 3.6)], cm); s.face([(-w / 2, r_, zf), (w / 2, r_, zf), (w / 2, D, zf), (-w / 2, D, zf)], 'pale'); s.face([(-w / 2, r_, 3.6), (-w / 2, D, 3.6), (w / 2, D, 3.6), (w / 2, r_, 3.6)], 'beam')
            e_ = w / 2 - .05; s.face([(-e_, r_, 0), (-e_, D, 0), (-e_, D, 3.6), (-e_, r_, 3.6)][::-1], cm); s.face([(e_, r_, 0), (e_, D, 0), (e_, D, 3.6), (e_, r_, 3.6)], cm); s.face([(-.34, .5, 4.5), (.34, .5, 4.5), (.34, .5, 5.5), (-.34, .5, 5.5)], 'dark'); near and [s.box(q, .16, 4.5, .05, .05, 1.0, 'plank') for q in (-.17, 0, .17)] + [s.box(0, .13, 4.5 + q, .68, .04, .05, 'plank') for q in (.25, .5, .75)]; near and (s.box(w / 2, -.1, zf + 5.95, .6, .3, .26, 'cream', taper=1.15), s.box(w / 2, -.1, zf, .56, .28, .4, 'cream', bev=.05))
            if near:
                for q in (.9, 1.7, 2.5): s.box(0, D - .2, zf + q, w - .3, .36, .05, 'plank'); [s.box(-w / 2 + .35 + k * .42, D - .22, zf + q + .05, .36, .28, .16 + .16 * rnd(k, i + q), ('cplum', 'csea', '#b3202c', 'csaffron', 'cwhite', 'bronze')[int(rnd(k + i * 7, q) * 6)]) for k in range(int((w - .5) / .42))]
                s.box(.35, 1.1, zf, 1.3, .5, .85, 'plank', 'beam'); bale(.1, 1.1, zf + .85, .4, .3, .18, 'cplum', .2); bale(.6, 1.05, zf + .85, .4, .34, .22, 'csea', -.2)
                if i % 3 != 2: m = ('cpurple', 'cturq', 'cpurple', 'cred')[i % 4]; drape((-1.5, -.08, 3.55), (1.5, -.08, 3.55), (1.5, -1.5, 2.75), (-1.5, -1.5, 2.75), m, .1, 6, .18, (zf,))
                bales(-.9, -.75, zf, 5 if i % 2 else 7, i * 3 + 1, .1, .8) if i % 2 == 0 else None
    Y0, Y1 = y0, y0 + bays * BAY * 1.5
    for a, b, sh in ((Y0, min(Y1, 41.5), 'near'), (41.5, Y1, 'mid')):
        if b <= a: continue
        with s.on(sh):
            xs = sorted((x0, sgn * (SX + .0))); zc = zf + CH + ENT; xo, xi = sgn * (SX + .25), x0
            up = [(xi, a, zc + .42), (xo, a, zc - .02), (xo, b, zc - .02), (xi, b, zc + .42)]; up = up if sgn < 0 else up[::-1]; s.face(up, 'roof'); sh == 'near' and ribs((xo, a, zc), (xo, b, zc), (xi, b, zc + .44), (xi, a, zc + .44), .36); s.face([(x_, y_, z_ - .14) for x_, y_, z_ in up[::-1]], 'beam')
            for e in (a, b): P = [(xi, e, zc + .42), (xo, e, zc - .02), (xo, e, zc - .16), (xi, e, zc + .28)]; s.face(P if (e == a) == (sgn < 0) else P[::-1], 'cream')
            k = int((b - a) / 1.15)
            if sh == 'near':
                for i in range(k): y = a + (i + .5) * (b - a) / k; s.face([(xi, y - .08, zc + .02), (xo, y - .08, zc - .42), (xo, y + .08, zc - .42), (xi, y + .08, zc + .02)][::-1 if sgn > 0 else 1], 'beam'); [s.face(q, 'beam') for q in ([(xi, y - .08, zc + .28), (xo, y - .08, zc - .16), (xo, y - .08, zc - .42), (xi, y - .08, zc + .02)][::1 if sgn < 0 else -1], [(xi, y + .08, zc + .28), (xo, y + .08, zc - .16), (xo, y + .08, zc - .42), (xi, y + .08, zc + .02)][::-1 if sgn < 0 else 1])]
            # upper storey and flat roof behind, and the floor of the walk
            xb = x0 + sgn * (D + .2); mould(oblong(min(x0 + sgn * .0, xb), a, max(x0, xb), b), [(0, zc - .3), (0, zc + 1.5), (.14, zc + 1.58), (.14, zc + 1.74), (-.2, zc + 1.74), (-.2, zc + 1.4)], ['lime', 'cream', 'cream', 'cream', 'lime'], cap='pale'); s.face([(xb, a, -.3), (xb, b, -.3), (xb, b, zc), (xb, a, zc)][::1 if sgn > 0 else -1], 'lime')
            with s.at(xb, b if sgn < 0 else a, 0, -pi / 2 if sgn < 0 else pi / 2): relief(b - a, zc - .1, int(a))
            s.face([(x0, a, -.3), (xb, a, -.3), (xb, a, zc), (x0, a, zc)][::1 if sgn > 0 else -1], 'gold'); s.face([(x0, b, -.3), (xb, b, -.3), (xb, b, zc), (x0, b, zc)][::-1 if sgn > 0 else 1], 'gold')
            mould(oblong(min(x0, sgn * (SX - .75)), a - .5 * (a == Y0), max(x0, sgn * (SX - .75)), b), [(.18, -.3), (.18, .14), (0, .15), (0, .3), (-.2, .3)], 'cream', cap='street')
NR = 21; NL = 21; Y0 = 18.2
with s.at(0, 0, 0, -AX):
    s.prism(oblong(-SX - .2, 15.2, SX + .2, 42), -.4, .385, 'street'); 
    with s.on('mid'): s.prism(oblong(-SX - .2, 42, SX + .2, 82), -.4, .385, 'street')
    row(-SX, Y0, NL, pi / 2); shopstreet(-SX - 4.3, Y0 - .5, 14, -1); endface(-SX - 4.3 - 1.45, Y0 - .62, 2.96, 9.55, 0)
    for i, m, k in ((1, '#8c2f86', 'star'), (3, '#2f8f8a', 'palm'), (5, '#8c2f86', 'disc'), (8, '#b3202c', 'star'), (11, '#2f8f8a', 'disc')): y = Y0 + (i + .5) * BAY; s.banner((-SX + .05, y + .72, 6.55), (-SX + .05, y - .72, 6.55), 2.7, [m], mark=k, shape='tail', fringe='#e8c060')
    # right: five columns standing free, then the square before the temple, then the row again
    s.prism(oblong(SX - .8, Y0 - 2.3, SX + 2.6, Y0 + 4 * BAY + 2.3), -.3, .6, 'cream', 'street')
    for y in (Y0 - 1.35, Y0 + 4 * BAY + 1.35):     # a square pier closes each end; the beam breaks forward over it and carries an attic and an urn
        zt = .3 + CH; mould(oblong(SX - .55, y - .55, SX + .55, y + .55), [(.22, .2), (.22, .55), (.08, .7), (0, .78), (0, zt - .75), (.05, zt - .70), (.05, zt - .6), (.02, zt - .56), (.14, zt - .12), (.2, zt - .1), (.2, zt + .01)], ['cream'] * 3 + ['gold'] + ['cream'] * 6, cap='cream')
        for k in range(4):
            with s.at(SX, y, 0, k * pi / 2): [s.box(q * .36, -.56, 1.0, .1, .06, zt - 2.1, 'cream') for q in (-1, 1)]; [s.box(0, -.56, q, .82, .06, .1, 'cream') for q in (1.0, zt - 1.2, 3.6)]; s.tube([(0, -.54, 4.6), (0, -.62, 4.6)], .2, 'gilt', 12)
        with s.at(SX, y, 0, pi / 2): entab(-.62, .62, 0, zt + .01, ENT + .03, .62, 1)
        mould(oblong(SX - .56, y - .56, SX + .56, y + .56), [(.1, zt + ENT), (.1, zt + ENT + .2), (0, zt + ENT + .26), (0, zt + ENT + .7), (.12, zt + ENT + .8), (.12, zt + ENT + .92), (-.1, zt + ENT + .92)], ['cream', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='cream'); urn(SX, y, zt + ENT + .9, 1.0, 'gilt')
    row(SX, Y0, 5, -pi / 2, seedk=5)
    for i in range(4): bales(SX + 1.3, Y0 + 1.1 + i * 2.3, .3, 6 + i % 3, 40 + i, pi / 2)
    with s.on('mid'): s.prism(oblong(SX - .8, 41.4, SX + 2.4, 66), -.3, .6, 'cream', 'street'); row(SX, 42.2, 10, -pi / 2, seedk=9)

def bigarch(y):
    """the monumental arch: three ways through, carved all over, half-columns, a stepped crown"""
    w, d, H = 13.2, 2.6, 8.6
    with s.at(0, y, .0):
        for e in (-1, 1):
            with s.at(0, 0, 0, 0 if e < 0 else pi):
                with s.at(0, -d / 2, 0): s.slab(rect(-w / 2, 0, w / 2, H), [rarch(0, 4.2, 4.3, 12), rarch(-4.5, 1.9, 2.9, 8), rarch(4.5, 1.9, 2.9, 8)], d / 2, 'rose', jamb='cream', edge=False)
                archring(0, -d / 2, 4.2, 4.3, .5, .14, 'cream', 12); [archring(x, -d / 2, 1.9, 2.9, .3, .1, 'cream', 8) for x in (-4.5, 4.5)]
                for x in (-6.1, -2.85, 2.85, 6.1): s.box(x, -d / 2 - .25, -.2, .95, .62, 1.2, 'cream', bev=.06); column(x, -d / 2 - .22, 1.0, 5.75, .30, 2)
                for x in (-4.5, 4.5): s.box(x, -d / 2 - .06, 4.55, 1.5, .2, .16, 'cream'); s.box(x, -d / 2 - .01, 4.7, 1.2, .06, 1.25, 'porph'); s.box(x, -d / 2 - .08, 5.95, 1.6, .22, .16, 'cream', bev=.04)
        for x in (-1, 1): s.face([(x * w / 2, -d / 2, -.2), (x * w / 2, d / 2, -.2), (x * w / 2, d / 2, H), (x * w / 2, -d / 2, H)][::x], 'rose')
        entab(-w / 2 - .2, w / 2 + .2, 0, 6.75, 1.25, d / 2 + .42, 1, '#2c6f72'); entab(-w / 2 + .1, w / 2 - .1, 0, H, .8, d / 2 - .02, 1, mat='rose'); merlons(oblong(-w / 2 + .3, -d / 2 + .25, w / 2 - .3, d / 2 - .25), H + .8, .95, .95, .3, 'cream')
with s.on('mid'), s.at(0, 0, 0, -AX): bigarch(66.6)

LAB[0] = 'bel'
# ------------------------------------------------------------------ the temple of Bel in its court
BX, BY, BT = 30.5, 51.5, 12 * deg
def bel():
    PX, PY, PW = 21, 17, 3.9; F = 1.0           # half the court, its wall's height, its floor
    with s.at(BX, BY, 0, BT):
        s.prism(oblong(-PX + .2, -PY + .2, PX - .2, PY - .2), -.6, F + .6, 'street')
        # the outer wall: plinth, panels between pilasters, small framed windows, a crown with merlons
        mould(oblong(-PX, -PY, PX, PY), [(.35, -.6), (.35, .75), (.18, .9), (0, .95), (0, PW), (.1, PW + .08), (.1, PW + .22), (.32, PW + .34), (.38, PW + .55), (-.5, PW + .55), (-.5, F)], ['rose', 'cream', 'cream', 'gold', 'cream', frieze(PW + .08, .14), 'cream', 'cream', 'cream', 'gold'])
        merlons(oblong(-PX + .2, -PY + .2, PX - .2, PY - .2), PW + .55, 1.0, .85, .3, 'cream', .3, n=3)
        for k, L, D in ((0, PX, PY), (1, PY, PX), (2, PX, PY), (3, PY, PX)):
            with s.at(0, 0, 0, k * pi / 2):
                n = int(2 * L / 2.8)
                for i in range(n + 1):
                    x = -L + .35 + (2 * L - .7) * i / n; s.box(x, -D - .05, .9, .5, .22, PW - 1.15, 'cream'); s.box(x, -D - .09, PW - .28, .66, .34, .32, 'cream', taper=1.1)
                    if i < n and k in (0, 3) and not (k == 3 and abs(x) < 6): X = x + L / n * .98; s.box(X, -D - .04, 1.7, 1.0, .14, .12, 'cream'); s.box(X, -D - .03, 1.8, .84, .1, 1.1, 'cream'); s.face([(X - .28, -D - .09, 1.9), (X + .28, -D - .09, 1.9), (X + .28, -D - .09, 2.78), (X - .28, -D - .09, 2.78)], 'dusk'); s.face([(X - .55, -D - .14, 2.9), (X + .55, -D - .14, 2.9), (X, -D - .14, 3.22)], 'cream'); s.box(X, -D - .05, 2.84, 1.12, .2, .07, 'cream')
        for i in range(13): s.box(-PX + 3.6 + i * (2 * PX - 7.2) / 12, -PY + .58, F - .1, .5, .24, PW - .7, 'cream'); s.box(-PX + 3.6 + i * (2 * PX - 7.2) / 12, -PY + .62, PW - .1, .66, .34, .3, 'cream')
        for i in (-1, 1):   # corner towers
            for j in (-1, 1):
                x, y = i * (PX - 1.2), j * (PY - 1.2); mould(oblong(x - 1.9, y - 1.9, x + 1.9, y + 1.9), [(.25, -.6), (.25, .8), (0, .95), (0, 6.0), (.28, 6.3), (.34, 6.5), (-.4, 6.5)], ['rose', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='pale'); merlons(oblong(x - 1.75, y - 1.75, x + 1.75, y + 1.75), 6.5, .95, .9, .3, 'cream', .25)
                for k in range(4):
                    with s.at(x, y, 0, k * pi / 2): [s.box(q * 1.65, -1.95, .9, .45, .2, 5.0, 'cream') for q in (-1, 1)]; s.box(0, -1.93, 3.9, .8, .12, 1.3, 'cream'); k in (0, 3) and ([s.lathe(q * .62, -2.02, 1.0, [(.14, 0), (.11, .1), (.10, 1.75), (.17, 2.0)], 8, 'porph') for q in (-1, 1)], s.face([(-.42, -1.915, 1.0), (.42, -1.915, 1.0), (.42, -1.915, 3.0), (-.42, -1.915, 3.0)], 'dusk'), s.box(0, -2.0, 3.0, 1.7, .34, .16, 'cream'), s.face([(-.85, -2.15, 3.16), (.85, -2.15, 3.16), (0, -2.15, 3.62)], 'cream'), urn(0, -2.05, 1.0, .8, 'gilt', 9)); s.face([(-.26, -2.0, 4.02), (.26, -2.0, 4.02), (.26, -2.0, 5.05), (-.26, -2.0, 5.05)], 'dusk')
        # the porch on the west side, towards the arch
        with s.at(-PX, 0, 0, -pi / 2):
            s.box(0, -1.6, -.4, 11.5, 4.2, 1.4, 'cream', 'street'); steps(0, -3.7 - 5 * .42, 0, 10.6, 5, .2, .42, 'cream')
            s.box(0, .1, 1.0, 11.2, 1.0, 6.2, 'gold'); [s.box(x, -.42, 1.0, a, .1, b, 'bronze') for x, a, b in ((0, 2.1, 4.2), (-3.4, 1.3, 2.9), (3.4, 1.3, 2.9))]; [s.box(x, -.40, 1.0 + b, a + .6, .2, .3, 'cream') for x, a, b in ((0, 2.1, 4.2), (-3.4, 1.3, 2.9), (3.4, 1.3, 2.9))]
            for i in range(8): column(-5.1 + i * 10.2 / 7, -3.1, 1.0, 5.3, .31, 2)
            entab(-5.6, 5.6, -1.6, 6.3, 1.0, 1.85, 1, '#8c2f86'); f = [(-5.95, -3.8, 7.3), (5.95, -3.8, 7.3), (0, -3.8, 9.1)]; s.face(f, 'gold'); s.face([(p[0], .6, p[2]) for p in f[::-1]], 'gold'); s.face([(-6.1, -4.05, 7.26), (-6.1, .7, 7.26), (0, .7, 9.32), (0, -4.05, 9.32)][::-1], 'roof'); s.face([(6.1, -4.05, 7.26), (6.1, .7, 7.26), (0, .7, 9.32), (0, -4.05, 9.32)], 'roof')
            [ribs((q * 6.1, -4.05, 7.28), (q * 6.1, .7, 7.28), (0, .7, 9.34), (0, -4.05, 9.34), .4) for q in (-1, 1)]
            for sg in (-1, 1): a_, b_ = (sg * 6.1, -4.05, 7.14), (0, -4.05, 9.2); P = [a_, b_, (0, -4.05, 9.42), (sg * 6.1, -4.05, 7.36)]; s.face(P if sg < 0 else P[::-1], 'cream')
            s.tube([(0, -3.84, 8.0), (0, -3.9, 8.0)], .42, 'gilt', 14)
        # the double porticoes within
        for k, L, D, sk in ((1, PY, PX, ()), (2, PX, PY, ()), (3, PY, PX, ())):
            with s.at(0, 0, F, k * pi / 2):
                n = int((2 * L - 7) / 2.1)
                for i in range(n): column(-L + 3.5 + (2 * L - 7) * i / (n - 1), -D + 4.1, 0, 4.0, .25, 1)
                entab(-L + 3.1, L - 3.1, -D + 4.1, 4.0, .7, .25, 0); s.face([(-L + .5, -D + .5, 5.15), (L - .5, -D + .5, 5.15), (L - 3.1, -D + 4.3, 4.7), (-L + 3.1, -D + 4.3, 4.7)], 'roof'); ribs((-L + 3.1, -D + 4.3, 4.7), (L - 3.1, -D + 4.3, 4.7), (L - 3.1, -D + .5, 5.15), (-L + 3.1, -D + .5, 5.15), .5); s.face([(-L + .5, -D + .5, 5.0), (L - .5, -D + .5, 5.0), (L - 3.1, -D + 4.3, 4.6), (-L + 3.1, -D + 4.3, 4.6)][::-1], 'beam'); s.face([(-L + .5, -D + .52, F - 1), (L - .5, -D + .52, F - 1), (L - .5, -D + .52, 5.1), (-L + .5, -D + .52, 5.1)][::-1], 'pink')
        with s.on('near'):
            # the temple itself: 13 by 8 columns on a stepped podium
            A, B, Z = 13.0, 7.6, F + 2.6; CHB, RB = 8.2, .47
            for o, z0, z1 in ((1.9, F - .3, F + .35), (1.5, F + .35, F + .7), (1.1, F + .7, F + 1.05)): mould(oblong(-A - o, -B - o, A + o, B + o), [(0, z0), (0, z1), (-.5, z1)], ['cream', 'street'])
            mould(oblong(-A, -B, A, B), [(.62, F + 1.05), (.62, F + 1.25), (.42, F + 1.4), (.32, F + 1.48), (.32, Z - .45), (.42, Z - .38), (.58, Z - .18), (.58, Z), (-2.3, Z)], ['cream', 'cream', 'cream', 'bel', 'cream', 'cream', 'cream', 'street'])
            w = 7.0; steps(-2.2, -B - 5.0, F, w, 13, .2, .345, 'cream'); [s.box(-2.2 + q * (w / 2 + .45), -B - 2.3, F, .9, 5.2, 1.5, 'bel', 'cream', bev=.06) for q in (-1, 1)]
            nx, ny = 13, 7; xs = [-A + .15 + (2 * A - .3) * i / (nx - 1) for i in range(nx)]; ys = [-B + .15 + (2 * B - .3) * i / (ny - 1) for i in range(ny)]; door = (5,)
            for j, y in ((0, ys[0]), (1, ys[-1])):
                for i, x in enumerate(xs): column(x, y, Z, CHB, RB, 2, 'belshaft', 'gilt', flutes=13 if j == 0 else 8, turn=.12)
            for x in (xs[0], xs[-1]): [column(x, y, Z, CHB, RB, 2, 'belshaft', 'gilt', flutes=12, turn=.12) for y in ys[1:-1]]
            zt = Z + CHB; T = 1.75; fz = frieze(round(zt + .62, 3), .52, '#2a666c', '#f6d489'); aa, bb = A + .15, B + .15
            mould(oblong(-aa, -bb, aa, bb), [(-2.4, zt), (0, zt), (0, zt + .2), (.05, zt + .22), (.05, zt + .46), (.10, zt + .48), (.14, zt + .56), (.03, zt + .62), (.03, zt + 1.14), (.14, zt + 1.18), (.14, zt + 1.34), (.46, zt + 1.38), (.46, zt + 1.52), (.60, zt + 1.72), (.60, zt + T), (-2.6, zt + T)], ['#3d5f78', 'bel', 'cream', 'bel', 'cream', 'cream', 'cream', fz] + ['cream'] * 6 + ['pale'])
            mould(oblong(-aa + .62, -bb + .62, aa - .62, bb - .62)[::-1], [(0, zt - .002), (0, zt - .12), (-.1, zt - .12)], 'bel')
            for L, D, t_ in ((aa, bb, 0), (bb, aa, pi / 2), (aa, bb, pi), (bb, aa, -pi / 2)):
                with s.at(0, 0, 0, t_): n = int(2 * L / .5); [s.box(-L + (i + .5) * 2 * L / n, -D - .27, zt + 1.2, .2, .28, .15, 'cream') for i in range(n)]; [s.box(-L + (i + .5) * 2 * L / (nx - 1 if L == aa else ny - 1), -D - .62, zt + 1.5, .2, .16, .3, 'gilt', bev=.05) for i in range(nx - 1 if L == aa else ny - 1)]
            merlons(oblong(-aa - .1, -bb - .1, aa + .1, bb + .1), zt + T, 1.3, 1.45, .36, 'cream', .22, n=4)
            # the holy chamber behind the columns, its door and windows
            ca, cb = A - 2.1, B - 2.0; mould(oblong(-ca, -cb, ca, cb), [(.18, Z), (.18, Z + .6), (0, Z + .72), (0, zt)], ['cream', 'cream', 'rose'])
            for k, L, D in ((0, ca, cb), (1, cb, ca), (2, ca, cb), (3, cb, ca)):
                with s.at(0, 0, 0, k * pi / 2):
                    n = 8 if k % 2 == 0 else 3
                    for i in range(n + 1): x = -L + .3 + (2 * L - .6) * i / n; s.box(x, -D - .06, Z + .7, .55, .2, CHB - 1.4, 'bel'); s.box(x, -D - .1, zt - .72, .74, .34, .62, 'gilt', taper=1.12)
                    for i in range(n):
                        x = -L + .3 + (2 * L - .6) * (i + .5) / n
                        if k == 0 and abs(x + 2.2) < 2.2: continue
                        s.box(x, -D - .05, Z + 3.7, 1.0, .16, 1.9, 'cream'); s.face([(x - .32, -D - .14, Z + 3.85), (x + .32, -D - .14, Z + 3.85), (x + .32, -D - .14, Z + 5.4), (x - .32, -D - .14, Z + 5.4)], 'dusk'); s.box(x, -D - .1, Z + 5.6, 1.24, .3, .16, 'cream')
            with s.at(-2.2, -cb, Z):  s.box(0, -.25, 0, 3.5, .7, 6.3, 'cream'); s.box(0, -.35, 6.3, 4.1, 1.0, .5, 'cream', bev=.12); s.box(0, -.62, 0, 2.9, .08, 5.9, 'gilt'); s.face([(-1.15, -.67, 0), (1.15, -.67, 0), (1.15, -.67, 5.5), (-1.15, -.67, 5.5)], 'porph'); [s.box(q * .57 - .46 * 0, -.69, z_, .9, .05, 1.05, 'bronze') for q in (-1, 1) for z_ in (.3, 1.6, 2.9, 4.2)]
            # raised roof and its four stair towers
            mould(oblong(-ca + .2, -cb + .2, ca - .2, cb - .2), [(0, zt + T - .1), (0, zt + T + 1.1), (.15, zt + T + 1.2), (.15, zt + T + 1.35), (-.2, zt + T + 1.35)], ['bel', 'cream', 'cream', 'cream'], cap='pale')
            for i in (-1, 1):
                for j in (-1, 1):
                    x, y = i * (ca - 1.1), j * (cb - 1.1); z = zt + T; mould(oblong(x - 1.25, y - 1.25, x + 1.25, y + 1.25), [(0, z), (0, z + 2.0), (.18, z + 2.15), (.22, z + 2.35), (-.2, z + 2.35)], ['bel', 'cream', 'cream', 'cream'], cap='pale'); merlons(oblong(x - 1.15, y - 1.15, x + 1.15, y + 1.15), z + 2.35, .8, .75, .25, 'cream', .25)
        # the court: altar with its fire, a pool, poles with long pennants
        mould(oblong(-14, -14.2, -11, -11.6), [(.3, F), (.3, F + .3), (0, F + .35), (0, F + 1.3), (.2, F + 1.45), (.2, F + 1.65), (-.3, F + 1.65)], 'cream', cap='ember')
        s.fire(-12.5, -12.9, F + 1.65, 1.3)
        for x in (-7.5, 3.2): s.box(x, -14.4, F, .9, .9, .8, 'cream', bev=.08); s.tube([(x, -14.4, F + .8), (x, -14.4, F + 9.2)], .09, 'gilt', 8); s.lathe(x, -14.4, F + 9.2, [(.06, 0), (.2, .16), (.2, .28), (0, .5)], 8, 'gilt'); s.banner((x + .12, -14.4, F + 8.9), (x + 1.35, -14.4, F + 8.9), 4.4, ['#8c2f86'], mark='star', shape='tail')
with s.on('mid', solid=True): bel()

LAB[0] = 'square'
# the square before the temple: paving, a row of plinths with urns, silk hangings
s.prism([(8.4, 16.4), (24, 15.6), (33, 18.5), (43, 24), (51, 32), (51.5, 37), (13.5, 33.5), (8.8, 33)], -.4, .375, 'plaza')
PLZ = [(24.4, 15.4), (33, 18.2), (43, 23.7), (51.3, 31.8)]
for a, b in zip(PLZ, PLZ[1:]):     # its garden side: a low balustrade with urns
    L = math.hypot(b[0] - a[0], b[1] - a[1])
    with s.at(a[0], a[1], 0, math.atan2(b[1] - a[1], b[0] - a[0])):
        mould(oblong(0, -.16, L, .16), [(.1, -.3), (.1, .14), (0, .2), (0, .74), (.1, .8), (.1, .94), (-.1, .94)], ['cream', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='cream'); n = int(L / 2.4); [s.box(i * L / n, 0, -.2, .5, .5, 1.3, 'cream', bev=.06) for i in range(n + 1)]; [urn(i * L / n, 0, 1.08, .55, ('cream', 'bronze')[i % 2], 9) for i in range(0, n + 1, 2)]
for i, (x, y) in enumerate(((12.5, 21.5), (16.5, 25.5), (20.5, 29.0), (25.5, 22.5), (30, 26))):
    mould([(x + cos(q) * .62, y + sin(q) * .62) for q in (k * pi / 4 + pi / 8 for k in range(8))], [(.16, -.2), (.16, .16), (0, .24), (0, .92), (.1, 1.0), (.1, 1.12), (-.1, 1.12)], ['cream', 'cream', 'rose', 'cream', 'cream', 'cream'], cap='cream'); urn(x, y, 1.1, .95, 'bronze' if i % 2 else 'cream')

LAB[0] = 'west'
# ------------------------------------------------------------------ west: customs porch, caravan court, theatre
def westside():
    x0 = -17.0; ya, yb = -7.6, 7.0; zf = .35
    mould(oblong(x0 - 4.2, ya - .6, x0 + .7, yb + .6), [(.5, -.4), (.5, .12), (.25, .12), (.25, .24), (0, .24), (0, zf), (-.3, zf)], 'cream', cap='street')
    n = 7
    for i in range(n): column(x0, ya + (yb - ya) * i / (n - 1), zf, 4.5, .29, 3, 'shaft', 'cream', bracket=pi / 2, hold=i % 3)
    for i in (0, 1, 2, 4, 5, 6): column(x0 - 3.6, ya + (yb - ya) * i / (n - 1), zf, 4.5, .29, 2, 'shaft', 'cream')
    with s.at(x0 - 1.8, 0, 0, pi / 2): entab(ya - .45, yb + .45, 0, zf + 4.5, .95, 2.06, 2, '#2c6f72')
    z = zf + 5.45; f = 'roof'; xa, xb = x0 + .55, x0 - 4.15; xm = (xa + xb) / 2
    for sg, X in ((1, xa), (-1, xb)): P = [(X, ya - .8, z - .03), (X, yb + .8, z - .03), (xm, yb + .8, z + 1.25), (xm, ya - .8, z + 1.25)]; s.face(P if sg > 0 else P[::-1], f); ribs(*P, .31)
    for Y, sg in ((ya - .6, -1), (yb + .6, 1)): P = [(xb, Y, z - .03), (xa, Y, z - .03), (xm, Y, z + 1.2)]; s.face(P if sg < 0 else P[::-1], 'gold'); [s.tube([(X, Y + sg * .12, z + .0), (xm, Y + sg * .12, z + 1.28)], .09, 'cream', 6) for X in (xa, xb)]; urn(xm, Y, z + 1.25, .7, 'gilt')
    s.tube([(xm, ya - .8, z + 1.27), (xm, yb + .8, z + 1.27)], .09, 'roof', 6)
    for i, m in ((0, '#8c2f86'), (2, '#2f8f8a'), (3, '#2f8f8a'), (5, '#8c2f86')): y = ya + (yb - ya) * (i + .5) / (n - 1); s.banner((x0 + .02, y - .8, zf + 4.35), (x0 + .02, y + .8, zf + 4.35), 1.5, [m], mark='palm' if i % 2 else 'star', shape='flat', fringe='#e8c060')
    # the customs table, scales, chests
    s.box(x0 - 1.7, -4.4, zf, .8, 2.3, .78, 'plank', 'beam', bev=.03); bales(x0 - 1.9, 2.9, zf, 8, 71, pi / 2); bales(x0 - 1.2, 5.6, zf, 5, 74, .2); s.tube([(x0 - 1.7, -4.9, zf + .78), (x0 - 1.7, -4.9, zf + 1.6)], .025, 'bronze', 5); s.tube([(x0 - 1.7, -5.3, zf + 1.55), (x0 - 1.7, -4.5, zf + 1.55)], .02, 'bronze', 4); [s.lathe(x0 - 1.7, y, zf + 1.12, [(.02, .0), (.15, .06), (.14, .07), (0, .02)], 8, 'gilt') for y in (-5.28, -4.52)]
    # the caravan court
    X0, X1, YA, YB = -46, -22.5, -13, 16; H = 5.0
    with s.on('mid'): s.prism(oblong(X0, YA, x0 - 4.1, YB), -.4, .36, 'yard')
    def wing(a, b, side, n, sh, seen=True):
        """a covered walk along a wall from a to b (court on its left hand)"""
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        with s.on(sh), s.at(a[0], a[1], 0, math.atan2(b[1] - a[1], b[0] - a[0])):
            s.prism(oblong(0, .2, L, 3.3), -.3, .55, 'cream', 'street')
            for i in range(n): column(1.0 + (L - 2) * i / (n - 1), 2.9, .25, 3.7, .24, 1 if sh == 'mid' else 2)
            entab(.6, L - .6, 2.9, 3.95, .75, .24, 1, '#8a3350'); R = [(0, .1, 5.15), (L, .1, 5.15), (L, 3.3, 4.68), (0, 3.3, 4.68)]; s.face(R, 'roof'); ribs(*[R[3], R[2], R[1], R[0]], .46); s.face([(x, y, z - .1) for x, y, z in R[::-1]], 'beam')
            s.face([(0, .3, -.3), (L, .3, -.3), (L, .3, 5.1), (0, .3, 5.1)][::-1], 'shop'); s.face([(0, 0, -.5), (L, 0, -.5), (L, 0, 5.5), (0, 0, 5.5)], 'rose'); s.box(L / 2, .15, 5.15, L, .36, .4, 'cream')
            for i in range(n - 1):
                x = 1.0 + (L - 2) * (i + .5) / (n - 1)
                if i % 2: s.face([(x - .5, .32, .25), (x + .5, .32, .25), (x + .5, .32, 2.3), (x - .5, .32, 2.3)][::-1], 'dusk'); s.box(x, .33, 2.3, 1.3, .1, .2, 'cream')
                else: bales(x, 1.2, .25, 4 + i % 5, i + int(L), pi)
            relief(L, 5.1, n, False)
    wing((X0, YB), (X0, YA), 0, 12, 'mid'); wing((-22.5, YB), (X0, YB), 0, 11, 'mid'); wing((X0, YA), (-36, YA), 0, 5, 'mid')
    # the well, a palm-wood crane, water troughs, awnings over heaps of goods
    s.lathe(-31, 3, -.1, [(1.35, 0), (1.35, .22), (1.1, .25), (1.05, .85), (1.15, .92), (1.15, 1.02), (.85, 1.02), (.85, .1)], 20, 'rose'); s.water([(-31 + cos(q) * .86, 3 + sin(q) * .86) for q in (k * pi / 8 for k in range(16))], .62, shallow='#2f8f8a', deep='#12454c', wave=.4)
    for q in (-1, 1): s.tube([(-31 + q * 1.3, 3, -.1), (-31 + q * 1.1, 3, 2.6)], .09, 'plank', 6)
    s.tube([(-32.5, 3, 2.55), (-29.5, 3, 2.55)], .08, 'plank', 6); s.lathe(-31, 3, 2.42, [(.0, 0), (.16, 0), (.12, .12), (.16, .25), (0, .25)], 8, 'plank'); s.tube([(-31, 3, 2.5), (-31, 3, 1.25)], .018, '#c9a468', 4); s.lathe(-31, 3, 1.0, [(0, 0), (.13, .02), (.17, .28), (.14, .28), (.1, .1)], 8, 'bronze')
    s.box(-27.2, 5.2, -.1, .9, 3.6, .55, 'rose', bev=.05); s.face([(-27.2 + a * .33, 5.2 + b * 1.66, .47) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], '#3a8f8c')
    for i, (x, y, m) in enumerate(((-26, -7.5, 'xpurple'), (-33, -6.5, 'xturq'), (-37, 9.5, 'xred'), (-28, 11, 'xpurple'), (-39.5, -1, 'xturq'), (-31.5, -10.8, 'xred'))):
        with s.at(x, y, 0, (rnd(i, 4) - .5) * .5):
            drape((-1.9, 1.3, 2.55), (1.9, 1.3, 2.55), (1.9, -1.3, 2.05), (-1.9, -1.3, 2.05), m, .2, 8, .2, (-.1,)); [s.tube([(q * 1.9, 1.3, -.1), (q * 1.9, 1.3, 2.6)], .045, 'plank', 5) for q in (-1, 1)]; bales(-.8, .5, -.04, 7, i + 90); bales(.85, .3, -.04, 5, i + 95); s.box(0, -.7, -.03, 3.2, 1.0, .03, ('cred', 'cplum', 'csea')[i % 3])
westside()

LAB[0] = 'theatre'
def theatre(x, y, turn, R=12.5):
    """the curved outer wall in two storeys of arches, the seats within, the stage wall behind"""
    with s.at(x, y, 0, turn):
        n = 23; a0, a1 = -100 * deg, 100 * deg; H1, H2 = 4.3, 7.9     # local -y is the middle of the curve
        P = lambda a, r: (sin(a) * r, -cos(a) * r)
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n; w = 2 * R * sin((a1 - a0) / n / 2)
            with s.at(*P(a, R * cos((a1 - a0) / n / 2)), 0, a):
                s.slab(rect(-w / 2, 0, w / 2, H1), [rarch(0, w * .58, 2.35, 6)], .7, 'rose', jamb='gold', edge=False); s.slab([(-w / 2, H1), (w / 2, H1), (w / 2, H2), (-w / 2, H2)], [[(p, q) for p, q in rarch(0, w * .5, H1 + 2.0, 6, H1 + .35)]], .6, 'gold', jamb='cream', edge=False)
                s.face([(-w / 2, 1.5, -.2), (w / 2, 1.5, -.2), (w / 2, 1.5, H2), (-w / 2, 1.5, H2)], 'dusk'); archring(0, 0, w * .58, 2.35, .18, .07, 'cream', 6, True); archring(0, 0, w * .5, H1 + 2.0, .16, .06, 'cream', 6, False)
            b = a0 + (a1 - a0) * i / n
            with s.at(*P(b, R), 0, b): s.box(0, -.05, -.2, .5, .5, .8, 'cream'); s.lathe(0, -.06, .5, [(.22, 0), (.2, 3.0), (.3, 3.25)], 8, 'shaft'); s.box(0, -.06, H1 + .4, .36, .34, 3.0, 'cream')
        N = 46
        for z0, hh, f in ((H1 - .45, .75, '#2c6f72'), (H2 - .3, .85, '#8a3350')):
            fr = frieze(round(z0 + .22, 3), .24, f); pr = [(.28, z0), (.28, z0 + .2), (.24, z0 + .22), (.24, z0 + .46), (.45, z0 + .55), (.5, z0 + hh), (-.5, z0 + hh)]; mt = ['gold', 'cream', fr, 'cream', 'cream', 'cream']
            mould([P(a0 + (a1 - a0) * i / N, R) for i in range(N + 1)], pr, mt, closed=False)
        for i in range(n * 2 + 1): a = a0 + (a1 - a0) * i / (n * 2); q = P(a, R + .05); s.at(0, 0); M = s.at(*q, H2 + .55, a); M.__enter__(); merlon(.8, .7, .26, 'cream', 3); M.__exit__()
        for k in range(11): r1 = R - 1.4 - k * .82; z1 = 6.7 - k * .58; band(lambda a, r=r1 - .82: P(a0 + (a1 - a0) * a / (2 * pi), r), lambda a, r=r1: P(a0 + (a1 - a0) * a / (2 * pi), r), z1, 'cream', 30); [s.face([(*P(u, r1 - .82), z1 - .58), (*P(v, r1 - .82), z1 - .58), (*P(v, r1 - .82), z1), (*P(u, r1 - .82), z1)][::-1], 'gold') for u, v in ((a0 + (a1 - a0) * i / 30, a0 + (a1 - a0) * (i + 1) / 30) for i in range(30))]
        band(lambda a: P(a0 + (a1 - a0) * a / (2 * pi), R - 1.5), lambda a: P(a0 + (a1 - a0) * a / (2 * pi), R - .2), H2 + .3, 'street', 30)
        s.prism(oblong(-5, -3, 5, 5.5), -.4, .6, 'street'); s.box(0, 4.6, .0, 24, 1.0, 7.0, 'rose', 'pale')
        for i in range(10): column(-10 + i * 20 / 9, 3.5, .5, 4.6, .26, 1, 'granite'); 
        entab(-10.5, 10.5, 3.6, 5.1, .9, .5, 1)
with s.on('mid'): theatre(-43, 33, 52 * deg)

LAB[0] = 'east'
# ------------------------------------------------------------------ east: the garden, the spring, the palms
def wallrun(P, hgt, t, mat, cope='clay', gate=()):
    for i, (a, b) in enumerate(zip(P, P[1:])):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        if i in gate: continue
        with s.at(a[0], a[1], 0, math.atan2(b[1] - a[1], b[0] - a[0])): n = max(1, int(L / 2.2)); [mould(oblong(L * k / n - .02, -t / 2, L * (k + 1) / n + .02, t / 2), [(0, -.5), (-.02, hgt + .06 * rnd(k, i + L)), (.05, hgt + .05), (.05, hgt + .14), (-t * .45, hgt + .24)], [mat, cope, cope, cope], cap=cope) for k in range(n)]
def eastside():
    g0, g1 = -7.5, 6.5
    # a dressed low wall with a gate of two piers and a beam with vines
    for a, b in ((g0, -2.3), (1.3, g1)):
        n = max(1, int((b - a) / 1.8)); mould(oblong(13.9, a, 14.3, b), [(.12, -.3), (.12, .14), (0, .2), (0, .72), (.1, .78), (.1, .9), (-.1, .9)], ['gold', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='cream')
        for i in range(n + 1): y = a + .2 + (b - a - .4) * i / n; s.box(14.1, y, -.2, .55, .55, 1.28, 'cream', bev=.06); (i + int(a)) % 2 or s.lathe(14.1, y, 1.06, [(.12, 0), (.06, .06), (.17, .2), (.14, .34), (0, .44)], 9, 'gold')
    for y in (-2.3, 1.3): mould(oblong(13.75, y - .35, 14.45, y + .35), [(.14, -.3), (.14, .3), (0, .4), (0, 2.5), (.08, 2.56), (.2, 2.72), (.2, 2.84), (-.05, 2.9)], ['cream', 'cream', 'gold', 'cream', 'cream', 'cream', 'cream'], cap='cream'); urn(14.1, y, 2.88, .62, 'gilt')
    # the spring: a basin of cut stone, steps down, a channel to the palms and a runnel to the crossing
    px0, px1, py0, py1 = 17.2, 24.6, -4.6, 3.6
    mould(oblong(px0, py0, px1, py1), [(.55, -.3), (.55, .26), (.5, .34), (0, .34), (0, -.9)], ['cream', 'cream', 'street', 'turqs'], cap='deepf'); s.water(oblong(px0, py0, px1, py1), .10, deep='#0c4a4e', shallow='#218079', wave=.28)
    for k in range(3): s.box(px0 + .25 + k * .5, -.5, -.9, .5, 2.6, .8 + .36 - k * .24 - .04, 'cream')
    # a half-round fountain wall at its far side, water from three bronze spouts
    for q in range(22): yy = -3.9 if q % 2 else 2.9; s.plant('vine', px1 + .22 + .12 * (q % 3), yy + (rnd(q, 81) - .5) * .55, .1 + 3.3 * q / 22, h=1.05, tint=(.6, .68, .44), seed=q % 2)
    with s.at(px1 + .3, -.5, 0, -pi / 2):
        for x in (-2.2, 2.2): s.box(x, -.05, 2.5, 1.15, .12, .66, 'cream', bev=.03); s.box(x, -.08, 2.58, .92, .12, .5, 'verd'); s.tube([(x, -.13, 2.83), (x, -.19, 2.83)], .18, 'gilt', 12)
        for x in (-1.02, 1.02): s.tube([(x, .0, 2.78), (x, -.09, 2.78)], .2, 'cream', 12); s.tube([(x, -.09, 2.78), (x, -.13, 2.78)], .11, 'gilt', 10)
        s.box(0, -.07, .3, 5.6, .1, .14, 'cream'); s.box(0, -.06, .44, 5.6, .06, .16, 'porph')
        s.slab(rect(-3.2, 0, 3.2, 3.5), [rarch(0, 2.2, 1.6, 9, .5), rarch(-2.15, 1.05, 1.5, 7, .6), rarch(2.15, 1.05, 1.5, 7, .6)], .7, 'cream', jamb='cream', back='nymph', edge=True); [archring(x, 0, w_, sp, .2, .1, 'cream', 9) for x, w_, sp in ((0, 2.2, 1.6), (-2.15, 1.05, 1.5), (2.15, 1.05, 1.5))]; entab(-3.35, 3.35, .35, 3.45, .7, .42, 1, '#2c6f72'); merlons([(-3.3, .3), (3.3, .3)], 4.15, .8, .7, .26, 'cream', .25, False)
        for x in (-2.95, -1.45, 1.45, 2.95): column(x, -.25, .3, 3.15, .16, 2, 'granite')
        for x in (-2.15, 0, 2.15): s.lathe(x, .3, .75, [(0, 0), (.3, .02), (.36, .14), (.3, .16), (0, .1)], 10, 'bronze'); s.tube([(x, .4, 1.2), (x, -.12, 1.15)], .07, 'bronze', 6); s.tube([(x, -.12, 1.13), (x, -.3, .95), (x, -.42, .5), (x, -.46, .1)], .035, '#bfe6e0', 5)
    ch = lambda P, w_: [(s.water([(a[0] + n.x * w_ / 2, a[1] + n.y * w_ / 2), (b[0] + n.x * w_ / 2, b[1] + n.y * w_ / 2), (b[0] - n.x * w_ / 2, b[1] - n.y * w_ / 2), (a[0] - n.x * w_ / 2, a[1] - n.y * w_ / 2)], .02, 'pool', '#0f4a4c', '#26857c', .4, (d.x * .5, d.y * .5)), [s.box((a[0] + b[0]) / 2 + n.x * q * (w_ / 2 + .11), (a[1] + b[1]) / 2 + n.y * q * (w_ / 2 + .11), -.4, L + .1, .24, .54, 'cream', turn=math.atan2(d.y, d.x), bev=.03) for q in (-1, 1)]) for a, b in zip(P, P[1:]) for d in [(W(b) - W(a)).normalized()] for n in [W((-d.y, d.x))] for L in [(W(b) - W(a)).length]]
    ch([(21, -5.1), (21, -14)], 1.0); ch([(21, -14), (33, -19)], 1.0); ch([(21, 4.1), (21, 12.5)], .9); ch([(21, 12.5), (34, 17)], .9)
    # paths and beds
    for a in (oblong(14.4, -2.0, 16.6, 1.0), oblong(14.4, 4.4, 20.2, 6.2), oblong(14.4, -7.3, 20.2, -5.4)): s.prism(a, -.4, .38, 'street')
    for x0, y0, x1, y1 in ((14.6, 1.3, 16.5, 4.1), (14.6, -5.1, 16.5, -2.3), (14.6, 6.6, 20.0, 11.5), (14.6, -12.2, 20.0, -7.7), (22.0, 5.0, 29.0, 11.3), (22.2, -13, 29.5, -6.0)): mould(oblong(x0, y0, x1, y1), [(.1, -.3), (.1, .08), (0, .12), (-.12, .12), (-.12, .06)], ['clay'] * 4, cap='bed')
    wallrun([(14.3, 6.6), (14.3, 12.2), (20, 13.4), (31, 13.0), (41, 18)], 1.05, .42, 'mud'); wallrun([(14.3, -7.5), (14.3, -13.4), (20, -15), (22.6, -15.2)], 1.05, .42, 'mud'); wallrun([(31, 13), (32, 2), (31, -6), (34, -14)], 1.25, .45, 'mud', gate=(1,)); wallrun([(32, 2), (46, 5), (60, 3)], 1.3, .45, 'mud'); wallrun([(24, -17), (34, -21), (47, -20), (60, -26)], 1.3, .45, 'mud'); wallrun([(41, 18), (54, 19), (66, 26)], 1.3, .45, 'mud'); wallrun([(46, 5), (47, -8), (47, -20)], 1.2, .45, 'mud')
    # a vine arbour over the walk
    for x in (15.2, 17.4, 19.6):
        for y in (4.5, 6.1): column(x, y, -.05, 2.6, .13, 2, 'shaft')
    for y in (4.5, 6.1): s.box(17.4, y, 2.55, 5.4, .14, .16, 'beam')
    for i in range(10): s.box(14.95 + i * .55, 5.3, 2.7, .09, 2.3, .1, 'plank')
s.mat['nymph'] = mats.stone('nymph', '#86d0bc', blocks=(.34, .34), vary=.4, foot='#4f9a90', warm='#b8e0c4'); s.mat['turqs'] = mats.stone('turqs', '#4fa79c', blocks=(.5, .5), vary=.35, foot='#2c6f6a', warm='#7cc0a8'); s.mat['deepf'] = mats.plain('deepf', '#2a7f7c')
eastside()

LAB[0] = 'south'
# ------------------------------------------------------------------ south: the lower street, houses, the city wall
with s.at(0, 0, 0, pi + 3 * deg):       # local +y runs away to the south
    s.prism(oblong(-4.6, 15.2, 4.6, 52), -.4, .385, 'street')
    for sg in (-1, 1):
        y0 = 22.0; n = 11; b = 2.3
        with s.on('near'):
            s.prism(oblong(*sorted((sg * 4.1, sg * 8.0))[:1], y0 - .8, sorted((sg * 4.1, sg * 8.0))[1], y0 + (n - 1) * b + .8), -.3, .55, 'cream', 'street')
            for i in range(n):
                if i != 5: column(sg * 4.7, y0 + i * b, .25, 4.3, .27, 2 if i < 7 else 1, bracket=(pi / 2) * (1 if sg < 0 else -1), hold=i % 3)
            for a, c in ((0, 4), (6, 10)):
                with s.at(sg * 4.7, 0, 0, pi / 2): entab(y0 + a * b - .5, y0 + c * b + .5, 0, 4.55, .8, .24, 1, ('#2c6f72', '#8a3350')[a > 0])
                X0, X1 = sg * 4.5, sg * 8.0; ya, yb = y0 + a * b - .5, y0 + c * b + .5; R = [(X1, ya, 5.75), (X0, ya, 5.3), (X0, yb, 5.3), (X1, yb, 5.75)]; R = R if sg < 0 else R[::-1]; s.face(R, 'roof'); s.face([(x, y, z - .12) for x, y, z in R[::-1]], 'beam')
                ribs((X0, ya, 5.32), (X0, yb, 5.32), (X1, yb, 5.77), (X1, ya, 5.77), .46); endface(X1 + sg * 1.7, ya - .07, 3.5, 6.75, (1 if sg < 0 else 2) + (a > 0), 'gold')
                with s.at(X1, (ya + yb) / 2, 0, pi / 2 if sg < 0 else -pi / 2):
                    L = yb - ya; s.slab(rect(-L / 2, 0, L / 2, 6.1), [rect(-L * .3 - .7, 0, -L * .3 + .7, 2.6), rarch(0, 1.6, 2.0, 7), rect(L * .3 - .7, 0, L * .3 + .7, 2.6)], 1.2, 'shop2' if (a > 0) == (sg > 0) else 'shop', back='dusk', jamb='cream', edge=False); s.on('mid').__enter__(); s.box(0, 1.75, 0, L, 3.2, 6.5, 'pink', 'pale'); s.sheet_now = 'near'; s.box(0, -.02, 6.05, L + .1, .4, .2, 'cream')
                    for q, m in ((-.3, 'cturq'), (.3, 'cpurple')): drape((q * L - 1.1, -.1, 3.1), (q * L + 1.1, -.1, 3.1), (q * L + 1.1, -1.4, 2.5), (q * L - 1.1, -1.4, 2.5), m, .1, 5, .16, (.25,))
                    bales(-L * .12, -.7, .25, 5, a + 30 + sg, 0); s.box(L * .14, -.5, .25, 1.0, .5, .6, 'plank')
LAB[0] = 'citywall'
def citywall():
    R = 58; A = [(a, R + 3 * sin(a * .05)) for a in range(112, 296, 8)]; P = [pol(a, r) for a, r in A]; gate = None; H = 4.6
    for i, (p, q) in enumerate(zip(P, P[1:])):
        a = A[i][0] + 4; L = math.hypot(q[0] - p[0], q[1] - p[1]); isgate = abs(a - 183) < 4.5
        with s.at(p[0], p[1], 0, math.atan2(q[1] - p[1], q[0] - p[0])):
            # walked from east by south to west, the town lies on the right hand, the desert on the left
            if isgate:
                with s.at(L / 2, -1.0, 0): s.slab(rect(-L / 2, -.5, L / 2, 6.2), [rarch(-1.45, 1.9, 2.5, 8, -.5), rarch(1.45, 1.9, 2.5, 8, -.5)], 2.0, 'gold', jamb='cream', edge=True); [archring(x, y_, 1.9, 2.5, .3, .1, 'cream', 8) for x in (-1.45, 1.45) for y_ in (0,)]
                s.box(L / 2, 0, 6.15, L, 2.3, .3, 'cream'); merlons(oblong(.2, -.95, L - .2, .95), 6.45, .9, .8, .3, 'cream', .3)
            else:
                mould(oblong(-.1, -.55, L + .1, .55), [(.12, -1.2), (.12, .7), (0, .8), (0, H), (.1, H + .06), (.1, H + .2), (-.1, H + .2)], ['rose', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='street'); k = int(L / 1.25); [s.box((j + .5) * L / k, .45, H + .2, .72, .24, .62, 'gold', taper=.96) for j in range(k)]
            if i % 2 == 0 or abs(a - 183) < 13:
                w = 1.75; T = 7.4 if abs(a - 183) < 13 else 6.4 + .5 * rnd(i, 3); mould(oblong(-w, -w, w, w), [(.16, -1.5), (.16, .7), (0, .85), (0, T), (.16, T + .14), (.2, T + .34), (-.3, T + .34)], ['rose', 'cream', 'gold', 'cream', 'cream', 'cream'], cap='street'); merlons(oblong(-w + .05, -w + .05, w - .05, w - .05), T + .34, .85, .75, .28, 'cream', .25)
                for k in range(4):
                    with s.at(0, 0, 0, k * pi / 2): s.box(0, -w - .02, T - 1.7, .6, .1, 1.0, 'cream'); s.face([(-.18, -w - .09, T - 1.6), (.18, -w - .09, T - 1.6), (.18, -w - .09, T - .82), (-.18, -w - .09, T - .82)], 'dark'); s.box(0, -w - .01, T - 2.5, 2 * w, .1, .12, 'cream')
with s.on('mid', solid=False): citywall()

LAB[0] = 'town'
# the town: courtyard houses in lanes
def town():
    taken = []
    def ok(x, y, r):
        a, d = azof(x, y), math.hypot(x, y); xr = x * cos(AX) - y * sin(AX); yr = x * sin(AX) + y * cos(AX)
        if d + r > 55 and 112 < a < 296 or d < 23: return False
        if 14 < yr < 84 and -14.5 - r < xr < 9.5 + r: return False
        if y < 0 and abs(x - .05 * y) < 12.5 + r: return False
        if -47.5 - r < x < -16 + r and -14.5 - r < y < 17.5 + r: return False
        if math.hypot(x + 43, y - 33) < 15 + r or 30 < a < 133: return False
        if math.hypot(x - BX, y - BY) < 30 + r or math.hypot(x + 29, y - 62) < 11 + r: return False
        return all(math.hypot(x - p, y - q) > r + e + .15 for p, q, e in taken)
    k = 0
    for i in range(2600):
        a, d = rnd(i, 1) * 360, 20 + 75 * rnd(i, 2) ** .8; x, y = pol(a, d); w, dd = 3.4 + 2.6 * rnd(i, 3), 3.2 + 2.2 * rnd(i, 4); r = max(w, dd) * .56
        if not ok(x, y, r): continue
        taken.append((x, y, r)); k += 1; z = h(x, y) + .03; hh = (2.3, 2.9, 4.4)[int(rnd(i, 5) * 2.99)] + .3 * rnd(i, 6); t = (-AX if a > 270 or a < 60 else .05) + (rnd(i, 7) - .5) * .12 + (0 if rnd(i, 8) < .5 else pi) * (a < 90 or a > 300)
        t = 0 if a > 270 else pi if 133 < a < 227 else pi / 2; t += (rnd(i, 7) - .5) * .2
        with s.on('mid', solid=d < 48, tint=(.92 + .16 * rnd(i, 9),) * 3): house(x, y, z, w, dd, hh, t, ('lime', 'pink', 'ochre', 'lime', 'clay', 'lime', 'sage', 'pink', 'lime')[int(rnd(i, 17) * 9)], i)
    print(k, 'houses'); return taken
HOUSES = town()
LAB[0] = 'smalltemple'
def smalltemple(x, y, turn):
    """the little temple of the north quarter: six columns, a gable, a garden wall"""
    with s.at(x, y, 0, turn):
        mould(oblong(-4.2, -6.5, 4.2, 6.5), [(.3, -.5), (.3, .2), (.1, .3), (0, .4), (0, 1.1), (.15, 1.2), (.15, 1.35), (-.2, 1.35)], ['cream'] * 3 + ['gold'] + ['cream'] * 3, cap='street'); steps(0, -6.6 - 6 * .36, 0, 6, 6, .22, .36, 'cream')
        mould(oblong(-3.6, -2.4, 3.6, 6), [(.1, 1.35), (.1, 1.8), (0, 1.9), (0, 6.6)], ['cream', 'cream', 'gold']); [column(-3.5 + i * 7 / 3, -6, 1.35, 5.2, .33, 2, flutes=8) for i in range(4)]; [column(q * 3.5, -4.0, 1.35, 5.2, .33, 1) for q in (-1, 1)]; [s.box(q * 3.62, -1.9 + i * 2.5, 1.9, .2, .5, 4.6, 'cream') for q in (-1, 1) for i in range(4)]
        s.face([(-1, -2.42, 1.35), (1, -2.42, 1.35), (1, -2.42, 4.9), (-1, -2.42, 4.9)], 'bronze'); s.box(0, -2.5, 4.9, 2.7, .4, .35, 'cream')
        with s.at(0, 0, 0, pi / 2): entab(-6.4, 6.2, 0, 6.55, 1.0, 3.75, 1, '#8c2f86')
        for Y, sg in ((-6.45, -1), (6.25, 1)): f = [(-4, Y, 7.5), (4, Y, 7.5), (0, Y, 9.3)]; s.face(f if sg < 0 else f[::-1], 'rose'); [s.tube([(q * 4.2, Y + sg * .15, 7.58), (0, Y + sg * .15, 9.42)], .14, 'cream', 6) for q in (-1, 1)]; s.tube([(0, Y, 8.1), (0, Y + sg * .12, 8.1)], .42, 'gilt', 12); urn(0, Y, 9.45, .6, 'gilt')
        for q in (-1, 1): f = [(q * 4.3, -6.8, 7.5), (q * 4.3, 6.6, 7.5), (0, 6.6, 9.45), (0, -6.8, 9.45)]; s.face(f if q > 0 else f[::-1], 'roof')
with s.on('mid', solid=False): smalltemple(-29, 62, 24 * deg)

LAB[0] = 'tombs+camps'
# ------------------------------------------------------------------ tower tombs on their hills, and the two camps
def tomb(x, y, w, floors, turn, mat='gold'):
    z = min(h(x + i * w * .7, y + j * w * .7) for i in (-1, 0, 1) for j in (-1, 0, 1)) - .35; fh = 2.1
    with s.at(x, y, z, turn):
        for i in range(3): mould(oblong(-w / 2, -w / 2, w / 2, w / 2), [(.9 - i * .3, i * .5 - .8 * (i == 0)), (.9 - i * .3, i * .5 + .5), (.5 - i * .3, i * .5 + .5)], 'rose')
        z = 1.5
        for f in range(floors):
            o = -.10 * f; top = f == floors - 1; mould(oblong(-w / 2, -w / 2, w / 2, w / 2), [(o, z), (o, z + fh - .3), (o + .16, z + fh - .2), (o + .2, z + fh), (o - .15, z + fh)], [mat, 'cream', 'cream', 'cream'], cap='pale')
            for k in range(4):
                with s.at(0, -0, z, k * pi / 2):
                    yy = -w / 2 - o
                    if f == 0 and k == 0: s.box(0, yy - .03, 0, 1.3, .16, 1.9, 'cream'); s.face([(-.42, yy - .12, 0), (.42, yy - .12, 0), (.42, yy - .12, 1.55), (-.42, yy - .12, 1.55)], 'dark'); s.face([(-.8, yy - .14, 1.9), (.8, yy - .14, 1.9), (0, yy - .14, 2.35)], 'cream')
                    elif f == 2 and k == 0: s.box(0, yy - .2, .35, 1.9, .5, .2, 'cream'); [s.box(q * .78, yy - .28, .55, .16, .16, 1.0, 'cream') for q in (-1, 1)]; s.box(0, yy - .2, 1.5, 2.0, .5, .2, 'cream'); s.face([(-.6, yy - .012, .55), (.6, yy - .012, .55), (.6, yy - .012, 1.5), (-.6, yy - .012, 1.5)], 'dusk')
                    else: [s.face([(q - .15, yy - .012, .9), (q + .15, yy - .012, .9), (q + .15, yy - .012, 1.55), (q - .15, yy - .012, 1.55)], 'dark') for q in ((-.7, .7) if (f + k) % 2 else (0,))]
            z += fh
        merlons(oblong(-w / 2 + .5, -w / 2 + .5, w / 2 - .5, w / 2 - .5), z, .8, .75, .3, 'cream', .25)
with s.on('mid', solid=False):
    for i, (a, r, w, f) in enumerate(((216, 92, 3.7, 4), (222, 98, 4.2, 5), (232, 88, 3.9, 5), (236, 92, 3.3, 4), (247, 97, 4.0, 5), (228, 118, 4.2, 5), (258, 112, 3.8, 4), (241, 126, 4.2, 4))): x, y = pol(a, r); tomb(x, y, w, f, math.atan2(-x, y) + (rnd(i, 2) - .5) * .9 + pi * 0, ('gold', 'rose')[i % 2])
def tent(x, y, w, l, hh, turn, mat, trim=None):
    z = h(x, y) - .12
    with s.at(x, y, z, turn): a, b = w / 2, l / 2; e = .35 * hh; s.face([(-a, -b, 0), (-a, -b, e), (-a * .0, -b, hh), (a, -b, e), (a, -b, 0)][::-1], mat); s.face([(-a, b, 0), (-a, b, e), (0, b, hh), (a, b, e), (a, b, 0)], mat); [s.face(f if q > 0 else f[::-1], mat) for q in (-1, 1) for f in ([(q * a, -b, 0), (q * a, b, 0), (q * a, b, e), (q * a, -b, e)], [(q * a * 1.06, -b - .1, e * .95), (q * a * 1.06, b + .1, e * .95), (0, b + .1, hh), (0, -b - .1, hh)])]; s.face([(-.22 * a, -b - .03, 0), (.22 * a, -b - .03, 0), (0, -b - .03, hh * .7)], 'dark')
def standard(x, y, H, col, flag=True):
    z = h(x, y); s.tube([(x, y, z - .3), (x, y, z + H)], .11, 'gilt', 5); s.lathe(x, y, z + H, [(0, 0), (.16, .1), (.16, .2), (0, .36)], 6, 'gilt')
    if flag: s.face([(x - .6, y + .05, z + H - .1), (x + .6, y + .05, z + H - .1), (x + .6, y + .05, z + H - 1.5), (x - .6, y + .05, z + H - 1.5)], col); s.face([(x - .6, y - .05, z + H - .1), (x + .6, y - .05, z + H - .1), (x + .6, y - .05, z + H - 1.5), (x - .6, y - .05, z + H - 1.5)][::-1], col)
def roman(a, r):
    cx, cy = pol(a, r); t = -a * deg + pi; u, v = (cos(t), sin(t)), (-sin(t), cos(t)); G = lambda p, q: (cx + u[0] * p + v[0] * q, cy + u[1] * p + v[1] * q); L, D = 25, 19
    for i in range(12):
        for j in range(8):
            if i in (5, 6) and j > 2 or j == 4 or (i in (5, 6) and j < 3): continue
            p, q = (i - 5.5) * 3.7, (j - 3.5) * 4.0; x, y = G(p, q); tent(x, y, 2.3, 2.9, 1.75, t + (rnd(i, j) - .5) * .06, ('#a8302a', '#b23a2c', '#9a2a28', '#b8452f')[int(rnd(i, j + 9) * 4)])
    x, y = G(0, 7.5); tent(x, y, 5.6, 6.5, 3.6, t, '#c23428'); [standard(*G(q * 1.6, 3.2), 4.6, '#b3202c') for q in (-2, -1, 0, 1, 2)]; [standard(*G(q * 3, -D - .5), 6, '#b3202c') for q in (-1, 1)]
    E = [(-L, -D), (-2, -D), None, (2, -D), (L, -D), (L, D), (-L, D), (-L, -D)]
    for e0, e1 in zip(E, E[1:]):
        if e0 is None or e1 is None: continue
        n = int(math.hypot(e1[0] - e0[0], e1[1] - e0[1]) / 1.5)
        for k in range(n):
            A, B = (G(e0[0] + (e1[0] - e0[0]) * q / n, e0[1] + (e1[1] - e0[1]) * q / n) for q in (k, k + 1)); zA, zB = h(*A), h(*B); ox, oy = (B[1] - A[1]) * .5, -(B[0] - A[0]) * .5
            s.face([(A[0] + ox * 2, A[1] + oy * 2, zA - .4), (B[0] + ox * 2, B[1] + oy * 2, zB - .4), (*B, zB + 1.0), (*A, zA + 1.0)], 'pale'); s.face([(A[0] - ox * 2, A[1] - oy * 2, zA - .4), (B[0] - ox * 2, B[1] - oy * 2, zB - .4), (*B, zB + 1.0), (*A, zA + 1.0)][::-1], 'pale')
            mA = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); P = [(*A, zA + .8), (*B, zB + .8), (*B, zB + 2.0), (*mA, (zA + zB) / 2 + 2.35), (*A, zA + 2.0)]; s.face(P, 'plank'); s.face([(p[0] - ox * .1, p[1] - oy * .1, p[2]) for p in P[::-1]], 'plank')
    for p, q in ((-L, -D), (L, -D), (L, D), (-L, D), (-3, -D), (3, -D)): x, y = G(p, q); z = h(x, y); [s.tube([(x + i * .9, y + j * .9, z - .4), (x + i * .75, y + j * .75, z + 4.2)], .1, 'plank', 4) for i in (-1, 1) for j in (-1, 1)]; s.box(x, y, z + 3.0, 2.1, 2.1, .2, 'plank'); s.box(x, y, z + 3.2, 2.1, 2.1, .7, 'plank'); s.box(x, y, z + 4.3, 2.4, 2.4, .6, '#a8302a', taper=.1)
    return G
def persian(a, r):
    cx, cy = pol(a, r); C = ('#e9d2a4', '#8c2f86', '#2f8f8a', '#e0b060', '#d9c8a0', '#6a3a7a', '#c9742e')
    for i in range(46):
        q = i * 2.39996; d = 2.9 * math.sqrt(i + .3); x, y = cx + cos(q) * d * 1.35, cy + sin(q) * d; k = 3.0 if i == 0 else 1.25 + .5 * rnd(i, 3); z = h(x, y) - .15; c, e = C[int(rnd(i, 5) * 7)], C[int(rnd(i, 6) * 7)]
        if i == 0: c, e = '#8c2f86', '#e0b060'
        s.lathe(x, y, z, [(k, 0), (k * .98, k * .62), (k * 1.08, k * .66), (k * .5, k * 1.12), (k * .1, k * 1.45), (0, k * 1.5)], 10, c, mats=[c, e, e if i % 2 else c, c, 'gilt']); t = math.atan2(-y, -x); s.face([(x + cos(t) * k * 1.02 - sin(t) * p * k * .25, y + sin(t) * k * 1.02 + cos(t) * p * k * .25, z + zz) for p, zz in ((-1, 0), (1, 0), (1, k * .5), (-1, k * .5))], 'dark')
        if i % 3 == 0: standard(x + k * 1.2, y, 4.2 + 2.5 * (i == 0), C[(i // 3) % 3 + 1])
with s.on('mid', solid=False): roman(161, 112); persian(199, 118)
for a, r in ((158, 108), (166, 116), (196, 112), (203, 122)): x, y = pol(a, r); s.smoke(x, y, h(x, y) + .5, 2.2, 15, '#d8c4ba', .22)

LAB[0] = 'green'
# ------------------------------------------------------------------ green things
def farpalm(k=0, H=6.0):
    """a palm for a crowd of thousands: 30 triangles"""
    p = plants.Plant(k + 300); a = k * 2.3; top = (cos(a) * .4, sin(a) * .4, H); p.limb([(0, 0, -.2), top], .17, .12, (.42, .33, .23), 3); u0, v0, u1, v1 = plants.uvcell('palm')
    for i in range(7):
        q = i * 2.39996 + k; lev = i / 7; L = H * .42; d = (cos(q), sin(q)); w = L * .34; sd = (-sin(q) * w / 2, cos(q) * w / 2); P = [(0, .05, 0), (.52, .30 - .5 * lev, .62), (1, -.10 - .75 * lev, 1)]; b = len(p.v)
        for j, (t, z, vv) in enumerate(P):
            for sg, uu in ((-1, u0), (1, u1)): p.v.append((top[0] + d[0] * L * t + sg * sd[0] * (.5 if j == 0 else 1), top[1] + d[1] * L * t + sg * sd[1] * (.5 if j == 0 else 1), top[2] + L * z)); p.n.append((d[0] * .4, d[1] * .4, .85)); p.uv.append((uu, v0 + (v1 - v0) * vv)); ao = (.66 + .34 * t) * (1 - .35 * lev); p.c.append((ao, ao, ao * .85))
        p.f += [(b, b + 1, b + 3), (b, b + 3, b + 2), (b + 2, b + 3, b + 5), (b + 2, b + 5, b + 4)]
    p.top = H; return p
def midpalm(k=0, H=6.0):
    """a palm seen from thirty or more away: fourteen fronds of three lengths, about 200 triangles"""
    p = plants.Plant(k + 320); a = k * 2.1; P = [(cos(a) * .4 * t * t, sin(a) * .4 * t * t, H * t - .2 * (t == 0)) for t in (0, .4, .75, 1)]; p.limb(P, .18, .12, (.42, .33, .23), 5); c = np.array(P[-1]); u0, v0, u1, v1 = plants.uvcell('palm'); um = (u0 + u1) / 2
    for i in range(14):
        q = i * 2.39996 + k; lev = i / 14; L = H * .41 * p.R(.9, 1.06); d = np.array((cos(q), sin(q), 0)); sd = np.array((-sin(q), cos(q), 0)); up = 1.1 - 1.7 * lev; Q = [c + d * L * t * (1 - .12 * t) + np.array((0, 0, L * (up * t - (.55 + .5 * lev) * t * t))) for t in (.02, .36, .70, 1)]; wd = [L * .17 * w for w in (.75, 1.5, 1.3, .5)]
        for j in range(3):
            ao = (1 - .5 * lev) * (.66 + .34 * (j + 1) / 3)
            for sg, ue in ((-1, u0), (1, u1)):
                b = len(p.v)
                for pt, uv in ((Q[j], (um, v0)), (Q[j] + (sd * sg + (0, 0, -.42)) * wd[j], (ue, v0)), (Q[j + 1] + (sd * sg + (0, 0, -.42)) * wd[j + 1], (ue, v1)), (Q[j + 1], (um, v1))): p.v.append(pt); p.n.append(np.array((d[0] * .3, d[1] * .3, .9)) + sd * sg * .35); p.uv.append(uv); p.c.append((ao, ao * (1 - .08 * lev), ao * (1 - .25 * lev)))
                p.f += [(b, b + 1, b + 2), (b, b + 2, b + 3)]
    p.top = H; return p
plants.MAKE['farpalm'] = farpalm; plants.MAKE['midpalm'] = midpalm
_plant = s.plant
def plant(kind, x, y, z=0, h=None, **k):
    """palms: none may shade the court (they are cut shorter until their crown's shadow misses it); beyond 27 the lighter kind stands"""
    if kind == 'palm':
        while h > 3.4 and any(abs(x - 1.6 * q) < 7.6 + .36 * h and abs(y + .68 * q) < 8.1 + .36 * h for q in (h * .8, h, h * 1.12)): h -= .2
        if h <= 3.4: return
        if math.hypot(x, y) > 27: kind = 'midpalm'; k['seed'] = int(rnd(x, y) * 2)
        else: k['seed'] = int(rnd(x, y) * 2)
    if kind == 'grass': k['seed'] = 0
    _plant(kind, x, y, z, h=h, **k)
s.plant = plant
def clear(x, y):
    """not on walls, water, paths or house plots of the east side"""
    if 16.4 < x < 26.4 and -5.8 < y < 4.6 or 13 < x < 20.5 and -7.5 < y < 6.5 or 20 < x < 22 and -15 < y < 13.5 or 8 < x < 60 and y > 15 + .45 * max(0, x - 22): return False
    for a, b in (((21, -14), (33, -19)), ((21, 12.5), (34, 17)), ((31, 13), (41, 18)), ((32, 2), (46, 5)), ((46, 5), (60, 3)), ((24, -17), (34, -21)), ((34, -21), (47, -20)), ((47, -20), (60, -26)), ((31, 13), (32, 2)), ((32, 2), (31, -6)), ((31, -6), (34, -14)), ((46, 5), (47, -20))):
        d = W(b) - W(a); t = min(1, max(0, (W((x, y)) - W(a)).dot(d) / d.length_squared)); 
        if (W(a) + d * t - W((x, y))).length < .9: return False
    return all(math.hypot(x - p, y - q) > r + .3 for p, q, r in HOUSES)
def grow():
    done = []
    for i in range(700):      # near palms, in loose clumps
        x, y = 19 + 42 * rnd(i, 1) ** 1.25, -30 + 52 * rnd(i, 2)
        if len(done) >= 120: break
        if x < 23 and -10 < y < 6: continue
        if x - 14 < 3 and y > -12 or not clear(x, y) or fbm(x * .09, y * .09, 3) < -.22 or any(math.hypot(x - a, y - b) < 2.1 for a, b in done): continue
        done.append((x, y)); k = .8 + .4 * rnd(i, 6); s.plant('palm', x, y, h(x, y) - .05, h=5.2 + 3.0 * rnd(i, 4), lean=(rnd(i, 5) - .5) * .16, tint=(.66 * k, .64 * k, .46 * k))
    for x, y, H in ((20.4, 9.5, 6.6), (18.6, 10.4, 5.4), (19.2, -10.2, 6.2), (27.5, 1.9, 7.2), (28.3, -3.6, 6.6), (27.0, -5.2, 5.6)): s.plant('palm', x, y, 0, h=H, lean=.06, tint=(.70, .68, .48))
    n = 0
    for i in range(9000):      # the palm sea
        a = 36 + 118 * rnd(i, 11); r = 34 + 118 * rnd(i, 12) ** .85; x, y = pol(a, r)
        if n >= 1700: break
        if x < 30 or r < 62 and not clear(x, y) or math.hypot(x - BX, y - BY) < 29 or x < 46 and y > 21 or y > 62 + (x - 62) * .5 or fbm(x * .035, y * .035, 8) < -.12 + .25 * sm(r, 110, 150): continue
        n += 1; k = .8 + .35 * rnd(i, 14); s.plant('farpalm', x, y, h(x, y) - .2, h=(5 + 3.4 * rnd(i, 13)), tint=(k * .68, k * .66, k * .48), seed=i % 2)
    for i in range(26):       # olives, and pomegranate-like shrubs under the palms
        x, y = 15.3 + rnd(i, 20) * 16, (-13 + 6 * rnd(i, 21)) if i % 2 else (6 + 6.6 * rnd(i, 21))
        if clear(x, y) and not (20 < x < 22.4) and x > 15.2: s.plant('olive', x, y, 0, h=2.0 + .9 * rnd(i, 22), seed=i % 2, tint=(.66, .72, .58))
    for i in range(330):
        x, y = 14.9 + rnd(i, 30) * 17, -14 + rnd(i, 31) * 26.5
        if not clear(x, y): continue
        k = ('oleander', 'shrub', 'flowers', 'grass', 'oleander', 'shrub', 'grass')[i % 7]; s.plant(k, x, y, 0 if k != 'grass' else -.03, h={'oleander': 1.0, 'shrub': .7, 'flowers': .5, 'grass': .5}[k] * (.8 + .5 * rnd(i, 33)), seed=i % 2, tint=(.52, .58, .42) if k in ('grass', 'shrub', 'fern') else (.85, .88, .78))
    for x0, y0, x1, y1 in ((14.6, 1.3, 16.5, 4.1), (14.6, -5.1, 16.5, -2.3)):
        for i in range(26): x, y = x0 + .2 + (x1 - x0 - .4) * rnd(i, 41), y0 + .2 + (y1 - y0 - .4) * rnd(i, 42); s.plant('flowers' if i % 3 else 'oleander', x, y, .1, h=.5 if i % 3 else .95, seed=i % 2)
    for i in range(44): t = rnd(i, 51); s.plant('reed', 21 + (.72 if i % 2 else -.72) + .1 * rnd(i, 52), (-13.5 + 8 * t) if i % 4 < 2 else (4.6 + 7.6 * t), 0, h=.8 + .5 * rnd(i, 53), seed=i % 2, tint=(.50, .58, .42))
    for i in range(11): s.plant('vine', 15.1 + i * .47, 4.5 if i % 2 else 6.1, 1.95, h=1.25, seed=0, tint=(.62, .7, .48)); s.plant('vine', 15.1 + i * .47, 5.3, 2.05, h=1.0, seed=1, tint=(.7, .78, .5))
    for i in range(420):      # dry grass where nobody walks: wall feet, the edge of the paving, the plain
        a = rnd(i, 61) * 360; r = 18 + 50 * rnd(i, 62) ** 1.3; x, y = pol(a, r)
        if 62 < a < 118 or abs(x) < 12 and abs(y) < 90 or x > 8 and y > 14 or -47 < x < -16 and -14 < y < 17 or math.hypot(x + 43, y - 33) < 14 or any(math.hypot(x - p, y - q) < e + .1 for p, q, e in HOUSES): continue
        s.plant('drygrass' if i % 3 else 'shrub', x, y, h(x, y), h=.4 + .3 * rnd(i, 63), seed=i % 2)
    for p in ((-16.2, 9.6), (-16.2, -9.9), (-6.9, -16.3), (7.4, -16.2), (-14.4, 15.2), (16.9, 13.2), (10.9, 15.6), (-9.2, 16.0)): planter(*p)
    k = 0
    for i in range(900):      # palms, cypress and figs in the lanes and courts of the town
        a = 130 + 210 * rnd(i, 71); r = 20 + 44 * rnd(i, 72); x, y = pol(a, r); xr, yr = x * cos(AX) - y * sin(AX), x * sin(AX) + y * cos(AX)
        if k > 46: break
        if r > 53 and a < 296 or abs(x - .05 * y) < 13.5 and y < 0 or -48 < x < -15 and -15 < y < 18 or math.hypot(x + 43, y - 33) < 16 or xr > -16 or math.hypot(x + 29, y - 62) < 9 or any(math.hypot(x - p, y - q) < e * .98 for p, q, e in HOUSES): continue
        k += 1; kind = ('palm', 'olive', 'palm', 'olive')[i % 4]; s.plant(kind, x, y, h(x, y) - .05, h={'palm': 5.4, 'cypress': 4.6, 'olive': 2.8}[kind] * (.85 + .35 * rnd(i, 73)), seed=i % 2, tint=(.70, .69, .50))
    for x, y in ((-24.3, -12.2), (-43.5, 14.2), (-23.8, 15.0), (-43.2, -11.4)): s.plant('palm', x, y, -.04, h=5.6 + .1 * (x % 5), tint=(.70, .69, .50))
grow()

# ------------------------------------------------------------------ people and animals, from the shared kit
def people():
    try: import folk
    except ImportError: print('no folk yet'); return
    folk.add(s); P, R_, T_, G_, O_ = '#8c2f86', '#b3202c', '#2f8f8a', '#d6a13c', '#ead8b4'; put = lambda n, x, y, z=0, a=0, t=O_, k=1, sw=.3: s.put(n, x, y, z, a * deg, k, tint=t, sway=sw)
    CLAY = [lin(q) for q in ('#b0623c', '#c98f5c', '#8a5a3c')]
    face = lambda x, y, X=0, Y=0: math.degrees(math.atan2(X - x, -(Y - y)))
    for i, (x, y) in enumerate(((11.0, 2.4), (11.0, -3.4), (-11.0, 2.9), (-11.0, -3.0), (4.2, 11.0), (-4.6, 11.1))): put('guard', x, y, 0, face(x, y), (P, R_)[i % 2], sw=.1)
    crowd = [('man', 9.9, 9.8, P), ('woman', 10.5, 10.4, T_), ('man', -8.3, 9.9, O_), ('woman', -7.6, 10.5, P), ('porter', -12.6, 5.2, G_), ('man', -13.4, 1.0, T_), ('woman', -13.2, -.2, R_), ('man', -12.4, -7.0, O_), ('porter', 3.0, 14.2, R_), ('man', .9, 15.6, T_), ('woman', -.3, 15.1, G_), ('man', 12.9, .2, O_), ('woman', 12.7, -1.2, P), ('seated', 13.55, 3.1, T_), ('seated', 13.55, -4.4, G_), ('man', 1.4, -15.5, P), ('woman', .2, -16.3, O_), ('porter', -3.0, -18, T_), ('man', 9.0, -11.6, G_), ('woman', 8.1, -12.3, R_)]
    for i, (n, x, y, t) in enumerate(crowd): put(n, x, y, 0, face(x, y, *((crowd[i ^ 1][1:3]) if i ^ 1 < len(crowd) else (0, 0))) + 20 * rnd(i, 1), t)
    c, d = cos(AX), sin(AX); st = lambda x, y: (x * c + y * d, -x * d + y * c); K = (P, '#9c4438', '#3d7f7c', '#c08c42', O_, '#6f7a50', '#d9c6a0', '#4a5672', '#7a5440', '#b56a44', '#a893a0', '#cdb48a', '#6b3a5c')
    for i in range(25): x, y = st((rnd(i, 1) - .5) * 8.6, 18.5 + 32 * rnd(i, 2) ** 1.6); put(('man', 'woman', 'porter', 'man')[i % 4], x, y, -.02, (0 if i % 2 else 180) + 50 * (rnd(i, 3) - .5), K[int(rnd(i, 4) * 13)])
    for i in range(12): x, y = st(-8.6 + 1.4 * rnd(i, 5), 18.6 + i * 1.2); put(('man', 'woman', 'seated')[i % 3], x, y, .3, 90 if i % 2 else -80, K[i * 5 % 13])
    for i in range(5): x, y = st(1.6, 24 + i * 3.1); put('pack_camel', x, y, -.02, 4, (P, T_, R_, G_, P)[i], sw=.15); x, y = st(2.6, 23 + i * 3.1); i % 2 or put('herder', x, y, -.02, 4, O_)
    for i, (x, y, a, n) in enumerate(((-25, -3, 40, 'camel'), (-27, 1, 100, 'pack_camel'), (-29, -4, 200, 'camel'), (-33.5, 6.5, 60, 'camel'), (-35.5, 1.5, 300, 'pack_camel'), (-25.5, 8.4, 250, 'camel'), (-29.5, 6.8, 20, 'donkey'), (-37, -7, 80, 'camel'), (-40, 5, 120, 'pack_camel'), (-24.3, 3.2, 10, 'donkey'), (-34, -2.6, 170, 'camel'), (-29, -8.8, 260, 'donkey'), (-42, 11, 200, 'horse'), (-23.8, 12.8, 150, 'horse'))): put(n, x, y, -.04, a, (P, T_, R_, G_)[i % 4], sw=.12)
    for i in range(19): x, y = -23 - 16 * rnd(i, 7), -10 + 23 * rnd(i, 8); math.hypot(x + 31, y - 3) > 1.8 and put(('man', 'herder', 'porter', 'woman', 'seated')[i % 5], x, y, -.04, 360 * rnd(i, 9), K[i * 5 % 13])
    for i, (x, y) in enumerate(((-18.2, -3.4), (-19.4, -4.2), (-18.3, .2), (-19.0, 1.2), (-17.9, 4.5))): put('man' if i != 1 else 'seated', x, y, .35, 90 + 60 * (i % 3), (P, R_, O_, T_, G_)[i])
    for i, (x, y, n) in enumerate(((16.4, .4, 'woman'), (16.3, -1.6, 'woman'), (15.4, -.4, 'porter'), (20.2, 5.2, 'man'), (17.0, 5.3, 'seated'), (18.4, 5.4, 'seated'), (18, -6.3, 'woman'), (15.4, -6.2, 'man'))): put(n, x, y, 0, face(x, y, 21, 0) + 40 * (rnd(i, 2) - .5), K[i * 5 % 13])
    for i in range(17): x, y = (rnd(i, 11) - .5) * 7.6, -19 - 24 * rnd(i, 12); put(('man', 'woman', 'porter', 'guard')[i % 4 if i % 8 else 3], x + y * -.05, y, -.02, (0 if i % 2 else 180) + 40 * (rnd(i, 3) - .5), K[int(rnd(i, 14) * 13)])
    for i in range(3): put('pack_camel', 1.6, -26 - i * 3.2, -.02, 180, (T_, P, R_)[i], sw=.15)
    for i in range(14): a = i * .5; x, y = 24 + 9 * cos(a * 1.7) * rnd(i, 3) + 2, -27 + 5 * sin(a) * rnd(i, 4); clear(x, y) and put('goat' if i % 3 else 'sheep', x, y, h(x, y), 360 * rnd(i, 5), O_)
    for i in range(36):       # jars, baskets and sacks by walls and plinths
        x, y = [(12.6, 8.0), (12.2, 7.6), (-9.3, 9.9), (-9.0, 9.5), (-15.4, -8.6), (-15.7, -9.1), (-15.4, 8.2), (-15.8, 8.7), (13.4, 1.9), (13.4, 2.4), (13.4, -2.9), (11.5, -11.3), (11.2, -11.9), (-10.9, -9.6), (-10.7, -10.2), (-15.0, -4.6), (-15.1, -5.1), (-15.2, 3.4)][i % 18]; put(('bigjar', 'jar', 'basket', 'sack')[(i * 7 + i // 18) % 4], x + .5 * (i // 18) * (1 if x < 0 else -1), y + .3 * rnd(i, 3), .25 if -15.9 < x < -15.3 and abs(y) < 8 else 0, 90 * rnd(i, 4), CLAY[i % 3], .9 + .25 * rnd(i, 6), 0)
    for i in range(18): x, y = st(-8.9, 19 + i * 1.7); put(('bigjar', 'jar', 'basket', 'sack', 'jar')[i % 5], x, y, .3, i * 40, CLAY[i % 3], 1, 0)
people()

# ------------------------------------------------------------------ air
for i, (x, y) in enumerate(((40, -7), (45, 9), (57, -15), (63, 13), (37, -23), (78, -4))): s.smoke(x, y, .3, 9 + i, 2.4, '#ffe2d0', .17)
s.birds(18, 44, 20, r=18, n=13, size=.34, tone='#6a4a4e'); s.birds(34, -6, 12, r=14, n=9, size=.3, tone='#5a4046'); s.birds(-60, -60, 26, r=20, n=7, size=.4, tone='#4a3a40')
s.motes(110, '#ffd2a0', (-11, -11, .2), (22, 22, 6))

s.view('Great Colonnade', (4.5, 15, 3.6), -.10, .15, 27)
s.view('Temple of Bel', (20, 34, 5.0), -.42, .17, 34)
s.view('Caravan court', (-20, 2, 2.2), .95, .26, 22)
s.view('Towards the theatre', (-12, 8, 2.6), .98, .20, 27)
s.view('Garden of the spring', (15, 0, 1.6), -1.15, .25, 19)
s.view('Siege on the plain', (0, -14, 3.4), 3.05, .22, 26)
s.view('Tombs of the towers', (-10, -12, 3.0), 2.32, .20, 27)
s.view('Dawn over the crossing', (0, 2, 1.0), -.75, .48, 38)
def trim():
    """leave out faces that no camera within 48 of the board can ever see (the far sides of far things)"""
    keep = []
    for i, q in enumerate(s.f):
        P = [W(s.v[j]) for j in q]; c = sum(P, W((0, 0, 0))) / len(P)
        if math.hypot(c.x, c.y) > 50:
            n = W((0, 0, 0))
            for a, b in zip(P, P[1:] + P[:1]): n += W(((a.y - b.y) * (a.z + b.z), (a.z - b.z) * (a.x + b.x), (a.x - b.x) * (a.y + b.y)))
            if 50 * math.hypot(n.x, n.y) + max(n.z * 42, n.z * .3) - c.dot(n) <= 0: continue
        keep.append(i)
    print(len(s.f) - len(keep), 'faces never seen, left out')
    for a in ('f', 'uv', 'm', 'sheet', 'g', 'so', 'tints'): setattr(s, a, [getattr(s, a)[i] for i in keep])
trim()
for k, (n, a) in sorted(TALLY.items(), key=lambda q: -q[1][0]): print(f'  {" ".join(k):32} {n:7} triangles {a:8.0f} square')
s.finish()
