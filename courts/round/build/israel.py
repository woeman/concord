"""The ISRAEL match: the royal court on the mound of Megiddo, about 850 BC, spring after rain.
The palace stands away and left, the Jezreel valley opens beside it, the six-chambered gate is on the right, the pillared halls and the grain
pit on the left, and behind the player lie an almond orchard, a walled garden, the water shaft and the houses. See GUIDE.md.
Order below: surfaces, the land, small shapes, big parts, then the place itself. x right, y away from the player, z up."""
from place import *
import place
from mathutils.geometry import tessellate_polygon
place.SHEETS.update(ground=2048)   # the top of the mound and its paths: too near the board for the land's own picture
s = Place('israel', sun=(.72, .58, .36), sunlight=('#fff0d6', 3.1), sky=dict(top='#4f92d6', low='#d2e4f1', ground='#8a7a58', light=.8, cloud=.68), haze=dict(near=130, far=440, colour='#cfdde6', high='#9fc0e0', most=.55))
M, rad = mats, math.radians
WINE, CREAM, GOLD = '#74294a', '#ece0c4', '#c9a050'
def box(x, y, z, w, d, h, mat, top=None, k=.5, turn=0, taper=1.0, bev=0):
    """the kit's box has no underside; one that stands clear of the ground needs it, for it is seen from below"""
    Model.box(s, x, y, z, w, d, h, mat, top, k, turn, taper, bev)
    if (s.M[-1] @ Vector((x, y, z))).z > .85:
        with s.at(x, y, z, turn): s.face([(-w / 2, d / 2, 0), (w / 2, d / 2, 0), (w / 2, -d / 2, 0), (-w / 2, -d / 2, 0)], mat)
s.box = box
# a distant tree: nine leafy squares, for the fields and hills; and no plant in more shapes than it needs
def copse(k=0, h=3.0): p = plants.Plant(k + 300); p.puff((0, 0, h * .48), h * .36, 9, 'broad', h * .78, .72, (0, 0, -h * .2), .42); p.top = h; return p
plants.MAKE['copse'] = copse; SHAPES = dict(copse=2, grass=2, flowers=2, shrub=2, drygrass=1, fern=1, oleander=1, vine=2, fig=1, palm=2, cypress=1, oak=2, olive=3, almond=3, wheat=1, reed=1)
import importlib.util
if importlib.util.find_spec('folk'): SHAPES.update(olive=2, almond=2, vine=1, palm=1, oak=1)   # the people bring about fifteen kinds of their own: stay under forty
def plant(kind, x, y, z=0, h=None, turn=None, tint=(1, 1, 1), lean=0, seed=None): Place.plant(s, kind, x, y, z, h, turn, tint, lean, (int(rnd(len(s.copies) + x * 3.1 + y, 3) * 9) if seed is None else seed) % SHAPES[kind])
s.plant = plant

# ================================================================ surfaces
def ashlar(name, base, h=.42, long=1.0, short=.46, gap=.032, vary=.40, stain=.45, foot='#a98a62', warm='#c98f55', footz=None):
    """fine cut stone, a course of long faces and then a course of ends, as Megiddo's masons laid it; each block with a drawn margin"""
    g = M.G(name, 'plaster'); d = tuple(x * .6 for x in lin(base)); big, mid, fine = g.noise(.35, 5), g.noise(2.4, 6, .62), g.noise(16, 5, .7); odd = ((g.z / h).floor() * .5).fract() * 2; W = odd * (short - long) + long
    c = g.mix(big.step(.38, .64), base, g.mix(.4, base, warm)); c = g.mix(mid.step(.54, .8) * .6, c, d); j, a, b = g.blocks(W, h, gap); mj, ma, mb = g.blocks(W, h, gap * 3.4)
    fj, fa, fb = g.blocks(long, long * .7, gap, u=g.x, v=g.y); j = j * (1 - g.flat) + fj * g.flat; a = a * (1 - g.flat) + fa * g.flat; b = b * (1 - g.flat) + fb * g.flat; mj = mj * (1 - g.flat)
    c = g.times(c, 1 - vary * .55 + a * vary); c = g.mix(b.step(.62, 1) * .5, c, warm); c = g.mix((b < .16) * .5, c, '#f6ead0'); c = g.mix(mj * .10, c, '#fff2d8'); c = g.mix(j * .72, c, tuple(x * .26 for x in lin(base)))
    run = g.noise(1.5, 4, .6, stretch=(1, 1, .09)).step(.52, .74) * (1 - g.flat); c = g.mix(run * stain * .55, c, d); c = g.mix((1 - g.crevice(.4)).step(.25, .8) * .5, c, tuple(x * .4 for x in lin(base)))
    if footz is not None: c = g.mix((g.z - footz).step(.9, 0) * g.noise(1.8, 4).step(.3, .6) * .5 * (1 - g.flat), c, foot)
    return g.done(c, mid * .3 + fine * .3 + (1 - j) * 1.5 - mj * .35 + a * .5, .5, .03)
PUDDLES = [(-8.9, 3.7, .95, .48, .3), (8.9, -5.3, 1.1, .5, -.4), (9.4, 4.5, .6, .36, .7), (-8.5, -6.4, .7, .46, 1.0), (3.1, -8.8, .95, .32, .12), (-3.9, -8.95, .5, .27, -.2), (12.5, 1.0, .62, .34, .3), (6.4, 8.5, .66, .34, .15), (-10.1, -2.9, .34, .6, .1), (11.4, -6.4, .36, .22, 1.2), (-9.9, 4.9, .34, .2, 2.0)]
def shore(i, q, n=44):
    """the edge of puddle i, lobed like water lying in worn plaster; q larger is further out"""
    x, y, a, b, t = PUDDLES[i]; o = []
    for k in range(n):
        u = k / n * 2 * pi; e = .88 + .19 * sin(2 * u + i * 1.7) + .15 * sin(3 * u + i * 2.9) + .08 * sin(5 * u + i * 4.1) + .05 * sin(8 * u + i); e = e + (1 - e) * max(0, q - 1) * .5; o.append((x + e * q * (cos(t) * a * cos(u) - sin(t) * b * sin(u)), y + e * q * (sin(t) * a * cos(u) + cos(t) * b * sin(u))))
    return o
def damp(g):
    """1 in the wet round each puddle, going to 0"""
    k = None; wob = (g.noise(1.3, 4) - .5) * .9
    for x, y, a, b, t in PUDDLES:
        u = ((g.x - x) * cos(t) + (g.y - y) * sin(t)) / a; v = ((g.y - y) * cos(t) - (g.x - x) * sin(t)) / b; d = (u * u + v * v).sqrt() + wob; q = d.step(2.9, 1.1); k = q if k is None else k.max(q)
    return k
def courtfloor(name):
    """honey slabs, calm in the middle; a pale band round them; lime plaster beyond, worn through to cobbles, damp round the puddles"""
    g = M.G(name, 'stone'); base = '#e3c898'; mid, big, fine = g.noise(2.1, 6, .62), g.noise(.28, 4), g.noise(14, 4, .7)
    r = g.blocks(1.25, .9, .026, u=g.x, v=g.y); c = g.times(g.mix(mid.step(.42, .78) * .55, base, '#b99a66'), .90 + r[1] * .17); c = g.mix(r[2].step(.66, 1) * .32, c, '#d3a672'); c = g.mix((r[2] < .16) * .4, c, '#efdcb4'); c = g.mix(r[0] * .62, c, '#6f5836'); h = (1 - r[0]) * 1.3 + r[1] * .3 + mid * .3
    ax, ay = g.x.abs(), (g.y - .1).abs(); edge = (ax - 6.55).max(ay - 7.0)   # the band
    bj = g.blocks(.7, .7, .03, u=g.x, v=g.y); band = (edge > -.0) * (edge < .62); c = g.mix(band, c, g.mix(bj[0] * .7, g.times('#cdb07c', .86 + bj[1] * .25), '#6a5432')); line = (edge > .22) * (edge < .40); c = g.mix(line * .62, c, '#8d4a3c'); h = h * (1 - band) + band * ((1 - bj[0]) * 1.2)
    out = edge > .62; rim_ = (15.0 - g.x.abs()).min(10.9 + g.y).min(10.2 - g.y); side_ = rim_.step(2.6, .3); mend = g.noise(.33, 5, .6); wear = (g.noise(.7, 6, .7) + side_ * .10).step(.60, .69)
    lime = g.times(g.mix(big.step(.38, .64) * .75, '#e3c490', '#c99c66'), .84 + mid * .30); lime = g.mix(mend.step(.56, .58) * .38, lime, '#ecd6ac'); lime = g.mix((g.noise(.9, 5, .7) - .5).abs().step(.03, 0) * .16, lime, '#a27a4c')   # old patches, a lighter skim over them
    _, ca = g.cells(4.1, g.vec(g.x + mid * .5, g.y + fine * .3, 0)); stones = g.times(g.mix(mid.step(.4, .7), '#c9a673', '#a9824f'), .84 + ca * .26); c = g.mix(out, c, g.mix(wear * .75, lime, stones)); h = h * (1 - out) + out * (mid * .5 - wear * .5 + wear * ca * .5)
    seam = ((g.noise(.62, 3, .5) - .5).abs().step(.024, .004)).max((g.noise(1.1, 3, .5, ) - .47).abs().step(.014, .002) * .7) * (side_ * .85 + .2) * g.noise(1.9, 4, .7).step(.42, .56) * out; c = g.mix(seam * .8, c, g.mix(fine.step(.4, .6), '#6f8238', '#9aa04e')); h = h - seam * .4
    moss = side_ * g.noise(1.4, 5, .7).step(.52, .68) * out; c = g.mix(moss * .5, c, '#8f9750')
    w = damp(g); c = g.mix(w * .62, c, g.times('#8d6c42', .8 + mid * .4)); c = g.mix((1 - g.crevice(.5)).step(.3, .9) * .45, c, '#6a5434'); return g.done(c, h * (1 - w * .6), .45, .025)
def groundtop(name):
    """the top of the mound. Its tint is read as plans: red = turf, green = trodden chalk, blue = dug red earth"""
    g = M.G(name, 'earth'); r, t, b = g.split(g.tint); g.tint = (1, 1, 1); big, mid, fine = g.noise(.16, 6, .6), g.noise(1.2, 6, .65), g.noise(9, 5, .7); c = g.mix((big * .5 + mid * .5).step(.4, .6), '#a98957', '#c9ac78'); c = g.times(c, .82 + fine * .36); h = mid + fine * .4
    e, q = g.cells(5.5); k = e.step(.2, .14) * (q < .3); c = g.mix(k, c, g.times('#dcc89c', .7 + q * .9)); h = h + k * .5; way = (t + (mid - .5) * .9).step(.35, .65); c = g.mix(way * .8, c, g.times(g.mix(big.step(.4, .6) * .5, '#dbc89e', '#c4a877'), .84 + fine * .32))
    dug = (b + (mid - .5) * .5).step(.35, .6); rows = ((g.y * 7.5 + mid * 2).sin() * .5 + .5); c = g.mix(dug, c, g.times(g.mix(rows * .6, '#7a3f28', '#a5613e'), .8 + fine * .4)); h = h * (1 - dug) + dug * (rows * 1.5 + fine * .5)
    turf = (r + (g.noise(.5, 6, .65) - .5) * 1.5 + (mid - .5) * .8).step(.42, .62) * (1 - dug); green = g.mix(g.noise(3.1, 5, .7).step(.35, .65), '#8ea64c', '#5f7d37'); green = g.mix(big.step(.5, .68) * .5, green, '#aeaa58'); c = g.mix(turf * .94, c, g.times(green, .8 + fine * .4)); h = h + turf * g.noise(24, 3) * .9
    e, q = g.cells(7.5); petals = (g.x > 2) * (g.x < 14) * (g.y < -11.5) * (g.y > -21) * g.noise(.5, 4).step(.36, .56); c = g.mix(petals * e.step(.28, .2) * (q < .62), c, '#ffdfe6')   # fallen blossom
    e, q = g.cells(4.2); c = g.mix(turf * e.step(.17, .12) * (q < .14) * g.noise(.3, 3).step(.45, .55), c, '#d8402a'); c = g.mix(turf * e.step(.15, .1) * (q > .9), c, '#f6ecd0'); c = g.mix(turf * e.step(.14, .1) * (q > .5) * (q < .56), c, '#e6c34c'); c = g.mix((1 - g.crevice(.6)).step(.3, .9) * .45, c, '#4a3a20'); return g.done(c, h, .6, .05)
def farland(name):
    """everything beyond the mound. Tint read as plans: red = fields, green = oak woods, blue = bare limestone"""
    g = M.G(name, 'grass'); r, t, b = g.split(g.tint); g.tint = (1, 1, 1); big, mid, fine = g.noise(.03, 5, .6), g.noise(.35, 6, .65), g.noise(2.6, 5, .7)
    c = g.mix(mid.step(.38, .62), '#88a048', '#5c7a34'); c = g.mix(big.step(.45, .62) * .5, c, '#b5aa4e'); c = g.mix((fine * .5 + mid * .5).step(.55, .66) * .5, c, '#b08f5c'); c = g.times(c, .8 + fine * .4)
    wx, wy = (g.noise(.011, 2) - .5) * 60, (g.noise(.013, 2) - .5) * 50; X, Y = g.x + wx, g.y + wy; f = None
    for a, w, h in ((.35, 21, 9), (-.62, 15, 12)):
        q = g.blocks(w, h, 1.5, u=X * cos(a) + Y * sin(a), v=Y * cos(a) - X * sin(a)); k = '#739834'
        for at, col in ((.13, '#a3c03a'), (.24, '#4f7a2c'), (.35, '#8c4a2e'), (.48, '#dcae48'), (.60, '#65902f'), (.68, '#9c5a3a'), (.78, '#c3b84e'), (.86, '#e6c468'), (.93, '#446628')): k = g.mix(q[1] > at, k, col)
        rows = ((Y * cos(a + 1.2) * 2.6).sin() * .5 + .5); k = g.times(k, .84 + q[2] * .22 + rows * .10); k = g.mix(q[0] * .9, k, g.mix(q[2] > .35, '#34501c', '#cdb078')); f = (k, q) if f is None else (g.mix(g.noise(.008, 1).step(.49, .51), f[0], k), q)
    c = g.mix((r + (mid - .5) * .5).step(.4, .6), c, f[0]); woods = (t + (g.noise(.07, 7, .72) - .5) * 2.0).step(.36, .60); c = g.mix(woods * .94, c, g.times(g.mix(g.noise(.25, 6, .75).step(.38, .62), '#23401a', '#587030'), .72 + fine * .5))
    c = g.mix((b + (mid - .5) * 1.1).step(.5, .75) * (1 - woods * .6), c, g.times('#d9c9a2', .75 + fine * .5)); return g.done(c, mid + fine * .5, .5, .2)
s.mat.update(
    ashlar=ashlar('ashlar', '#e8cfa8'), ashlow=ashlar('ashlow', '#dfc39a', footz=0.0), fine=M.stone('fine', '#f0e0c2', blocks=None, vary=.1, stain=.3, foot=None, grain='plaster'), trim=M.stone('trim', '#e9d5b2', blocks=(1.1, .5), vary=.16, stain=.4, foot=None),
    rubble=M.stone('rubble', '#d6bb92', blocks=(.42, .24), gap=.045, vary=.4, stain=.5, lichen='#a9a878'), terrace=M.stone('terrace', '#d2b78c', blocks=(.72, .38), gap=.07, vary=.5, stain=.5, lichen='#9aa06a'), wallout=M.stone('wallout', '#dcc198', blocks=(1.15, .56), gap=.06, vary=.5, stain=.6, lichen='#a8a676'),
    lime=M.plaster('lime', '#f0e3cc', vary=.12, stain=.35, chips='#cbb083'), limein=M.plaster('limein', '#efe2c6', vary=.1, stain=.1), mud=M.plaster('mud', '#e2c8a0', chips='#b9956a'), mudwarm=M.plaster('mudwarm', '#d6ae84', chips='#ad855c'), roof=M.plaster('roof', '#dfc8a2', vary=.3, stain=0, foot=None), roofb=M.plaster('roofb', '#c6a877', vary=.34, stain=0, foot=None),
    court=courtfloor('court'), flags=M.paving('flags', '#dcc49a', size=(.9, .7), dusty=.3), cobble=M.paving('cobble', '#cdb188', size=(.34, .3), wild=True, dusty=.3, gap=.05), ground=groundtop('ground'), far=farland('far'), chalk=M.rock('chalk', ['#e6d6ae', '#d3b98a', '#dfcb9e', '#bf9a68'], dust='#a2ad68', thick=.7),
    cedarx=M.wood('cedarx', '#9c6542', along='x'), cedary=M.wood('cedary', '#9c6542', along='y'), cedarz=M.wood('cedarz', '#96603e', along='z'), reedmat=M.cloth('reedmat', ['#cdb377', '#b99c5e', '#d6c08a'], each=.1, along='x'), hay=M.plain('hay', '#d9b65e', 'grass', .5), grain=M.plain('grain', '#dfbb66', 'earth', .25),
    sea=M.plain('sea', '#2380ab', 'metal', .1), flame=M.plain('flame', '#ffb45a', 'metal', .1, emit=('#ffb050', 140)), bronze=M.plain('bronze', '#a8742e', 'metal', .4), clay=M.plain('clay', '#b8693f', 'plaster', .3), dark=M.plain('dark', '#2a1d14', 'plaster', .2), basalt=M.plain('basalt', '#57514c', 'stone', .4), linen=M.cloth('linen', [CREAM]), wine=M.cloth('wine', [WINE]),
    awnx=M.cloth('awnx', [WINE, CREAM, WINE, '#b98a4a'], each=.42, along='x'), awny=M.cloth('awny', [CREAM, WINE, CREAM, '#8c6a3c'], each=.36, along='y'), rug=M.cloth('rug', [WINE, '#c9a050', '#8b3a30', '#33405c', '#c9a050'], each=.17, along='x'), warp=M.cloth('warp', [CREAM, WINE, CREAM, '#5d7f8f', CREAM], each=.09, along='z'))

# ================================================================ the land
def smooth(t): t = min(1, max(0, t)); return t * t * (3 - 2 * t)
def spline(P, n=8):
    """a smooth line through points of any size"""
    P = [np.array(p, float) for p in P]; o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
        for k in range(n): t = k / n; o.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(o + [P[-1]])
def near(L, x, y):
    """(how far from a line, which point of it, as a fraction of the way)"""
    a, b = L[:-1, :2], L[1:, :2]; d = b - a; p = np.array((x, y)) - a; t = np.clip((p * d).sum(1) / np.maximum((d * d).sum(1), 1e-9), 0, 1); q = np.hypot(*(p - d * t[:, None]).T); i = int(q.argmin()); return float(q[i]), i + float(t[i])
def azim(x, y): return math.degrees(math.atan2(x, y)) % 360   # 0 is away from the player, 90 is right
RIM = [(0, 29.5), (14, 29), (22, 23), (30, 18.5), (42, 18.5), (54, 20), (66, 26), (78, 27.5), (105, 27.5), (135, 28), (180, 30), (225, 31), (255, 33), (285, 33), (315, 33), (340, 32), (360, 29.5)]
def rim(a): return float(np.interp(a, [p[0] for p in RIM], [p[1] for p in RIM]))
RAMP = spline([(23.5, 0, 0), (27.5, -.4, -.5), (32, -3, -2.1), (36.2, -8, -4.2), (38.8, -15, -6.3), (38.6, -22.5, -8.3), (35, -30, -9.9), (30, -38, -10.35)], 6)
ROAD = spline([(30, -38), (36, -52), (60, -60), (96, -44), (120, -6), (126, 50), (104, 110), (92, 150), (64, 176), (34, 214), (20, 280)], 10)
STREAM = spline([(205, 352), (150, 356), (84, 338), (26, 292), (8, 240), (22, 196), (46, 160), (62, 132), (64, 112), (40, 92), (14, 98), (-12, 84), (-46, 88), (-74, 70), (-112, 76), (-150, 50), (-196, 52), (-236, 22), (-286, 14), (-345, -18)], 10)
VALLEY = -10.6
def terraces(a): return smooth((a - 84) / 14) * smooth((172 - a) / 16) + .8 * smooth((a - 20) / 8) * smooth((68 - a) / 10)   # where the slope is stepped for olives
def side(a, r):
    """the fall of the mound's side at r, on azimuth a"""
    R = rim(a); d = r - R
    if d <= 0: return 0
    W = 25; t = min(1, d / W); z = VALLEY * (1 - (1 - t) ** 1.75); k = terraces(a)
    if k > 0: q = d / 4.3; n = math.floor(q); f = q - n; zz = -1.95 * (n + smooth((f - .0) / .22)) - .0; zz = max(VALLEY, zz + .35 * (1 - f) * (n > 0)); z = z * (1 - k) + zz * k
    return z
SEA = -13.2
def height(x, y):
    r = math.hypot(x, y); a = azim(x, y); R = rim(a); z = side(a, r); out = smooth((r - R) / 8)
    if out > 0: z += out * .5 * fbm(x * .16, y * .16, 0, 3, 3) * (1 - smooth((r - R - 14) / 14)) * (1 - .8 * terraces(a))
    if r > 45:
        far = smooth((r - 45) / 40); z += far * .8 * fbm(x * .018, y * .018, 0, 5, 3)
        d, i = near(STREAM, x, y); z = z + (VALLEY - .1 - z) * (1 - smooth((d - 7) / 12)) * smooth((r - 50) / 15)
        # Tabor: one even dome, alone on the plain
        u, v = x - 124, y - 250; q = math.hypot(u / 92, v / 80) * (1 + .09 * fbm(x * .02, y * .02, 0, 9, 3))
        if q < 1: w = math.atan2(v, u); e = (1 - q * q) ** 1.05 if q > .42 else (1 - .1764) ** 1.05 + (.1764 - q * q) * .62; cut = (1 - abs(sin(w * 4.5 + 2.2 * fbm(x * .03, y * .03, 0, 4, 2)))) ** 1.6 * smooth((q - .16) / .25) * smooth((1 - q) / .3); z += 40 * e * (1 - .36 * cut) * (1 + .05 * fbm(x * .05, y * .05, 0, 9, 3))   # broad shoulders, cut by ravines
        # the blue hills beyond it, from the right-away round to the left-away, lower toward the sea
        w = np.interp(a, [0, 40, 75, 100, 125, 150, 200, 262, 285, 320, 360], [.50, .42, .55, .85, .8, .55, .4, 0, .22, .40, .50]); k = smooth((r - 262) / 130); n = .62 + .75 * fbm(x * .0085, y * .0085, 0, 11, 5); z += k * w * 62 * max(.1, n)
        w2 = np.interp(a, [0, 60, 84, 98, 112, 140, 360], [0, 0, .5, 1, .75, 0, 0]); q = smooth(1 - abs(r - 215) / 75); z += q * w2 * 27 * (.75 + .6 * fbm(x * .014, y * .014, 0, 21, 4))   # Gilboa, on the right
        # Carmel: a long dark back running down to the sea behind and to the left
        ax, ay, bx, by = 120., -205., -330., -160.; t = min(1, max(0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2))); d = math.hypot(x - ax - (bx - ax) * t, y - ay - (by - ay) * t); hh = np.interp(t, [0, .15, .4, .62, .85, .96, 1], [14, 22, 28, 31, 27, 20, 11]); cut = (1 - abs(sin(t * 29 + d * .012 + 2.4 * fbm(x * .014, y * .014, 0, 31, 3)))) ** 1.4 * smooth((d - 6) / 26) * smooth((88 - d) / 30); z += hh * 1.08 * smooth(1 - d / 88) ** 1.05 * (1 + .30 * fbm(x * .016, y * .016, 0, 15, 4)) * (1 - .46 * cut)
        sea = smooth((r - 300) / 45) * smooth((a - 252) / 7) * smooth((283 - a) / 7); z += (SEA - 2.2 - z) * sea
    d, i = near(RAMP, x, y)
    if d < 8: j = min(len(RAMP) - 2, int(i)); rz = RAMP[j][2] + (RAMP[j + 1][2] - RAMP[j][2]) * (i - j) - .16; z += (rz - z) * (1 - smooth((d - 2.3) / 4.5)) if r > 24 else 0
    return z - .06 if r < 30 else z - .06 * (1 - smooth((r - 30) / 5))
def farplan(x, y, z):
    r = math.hypot(x, y); a = azim(x, y); d = r - rim(a); slope = d < 27; up = smooth((z + 7.5) / 5) if r > 60 else 0; field = 0 if slope else smooth((d - 27) / 5) * (1 - up) * (1 - .9 * (near(STREAM, x, y)[0] < 6.5)); field *= 1 - smooth((r - 300) / 60)
    back = smooth((a - 120) / 30) * smooth((268 - a) / 10); tab = math.hypot(x - 124, y - 250) < 88; woods = up * (.35 + .6 * back + (.42 if tab else 0)) + (.5 if near(STREAM, x, y)[0] < 6.5 and r > 50 else 0); return field, min(1, woods), (.34 if slope else .42 * up)
PLOTS = [(2.2, -20.6, 13.4, -12.4), ]   # the orchard floor
WAYS = [spline(p) for p in ([(13, 0), (27, 0)], [(-11, -1), (-20, -1), (-31, -1)], [(0, -10), (.8, -14), (.6, -20), (-1, -27)], [(-11, -11), (-13, -12.6), (-20, -12), (-28, -12)], [(13, -8), (15, -12), (14.5, -20), (8, -25), (-1, -26.5), (-12, -25), (-20, -20)], [(-15, 9.8), (-22, 10), (-30, 9)], [(9, 8), (10.5, 13), (11.5, 17)], [(14, 7), (17, 9), (22, 11)])]
def topplan(x, y, z):
    r = math.hypot(x, y); a = azim(x, y); way = max(1 - smooth((near(w, x, y)[0] - .7) / 1.3) for w in WAYS); edge = smooth((r - rim(a) + 3) / 3); field = .0
    if 2 < x < 13.5 and -21 < y < -12: way *= .4; field = .85
    if -8.2 < x < .2 and -20.5 < y < -12.3: return .25, 0, .9
    worn = 1 - smooth((r - 12) / 6); turf = .46 + .3 * edge + field - .5 * way - .12 * worn + .25 * fbm(x * .12, y * .12, 0, 2, 2); return min(1, max(0, turf)), min(1, max(way, .0)), 0

# ================================================================ small shapes
def V3(*p): return Vector(p)
def toward(pts, d, mat):
    """a face turned to look along d"""
    P = [Vector(p) for p in pts]; n = Vector((0, 0, 0))
    for i in range(1, len(P) - 1): n += (P[i] - P[0]).cross(P[i + 1] - P[0])
    s.face(pts if n.dot(Vector(d)) > 0 else pts[::-1], mat)
def along(): return 'cedarx' if abs(s.M[-1][0][0]) > .7 else 'cedary'
def across(): return 'cedary' if abs(s.M[-1][0][0]) > .7 else 'cedarx'
def deck(plan, z, mat, holes=(), up=True):
    def ar(p): return sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))
    every = [plan if ar(plan) > 0 else plan[::-1]] + [h if ar(h) < 0 else h[::-1] for h in holes]; flat = [p for q in every for p in q]
    for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]): toward([(flat[i][0], flat[i][1], z) for i in t], (0, 0, 1 if up else -1), mat)
def circle(x, y, r, n=32, a0=0): return [(x + cos(a0 + i * 2 * pi / n) * r, y + sin(a0 + i * 2 * pi / n) * r) for i in range(n)]
def plate(pts, y0, y1, mat, both=True):
    """an outline in (x, z) given thickness from y0 (front) to y1"""
    for i in range(len(pts)): a, b = pts[i], pts[(i + 1) % len(pts)]; cx, cz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts); toward([(a[0], y0, a[1]), (b[0], y0, b[1]), (b[0], y1, b[1]), (a[0], y1, a[1])], ((a[0] + b[0]) / 2 - cx, 0, (a[1] + b[1]) / 2 - cz), mat)
    toward([(p[0], y0, p[1]) for p in pts], (0, -1, 0), mat); both and toward([(p[0], y1, p[1]) for p in pts], (0, 1, 0), mat)
def curl(cx, cz, R, sg, d, mat, n=20):
    """one scroll of a capital: a band that rises beside the triangle, turns over and winds in on itself"""
    P = []
    for i in range(n + 1): t = i / n; a = rad(238 - t * 500); ro = R * (1 - .74 * t ** .9); w = R * (.38 - .22 * t); P.append([(cx + sg * cos(a) * q, cz + sin(a) * q) for q in (ro, ro - w)] + [(sg * cos(a), sin(a))])
    for (o0, i0, e0), (o1, i1, e1) in zip(P, P[1:]):
        toward([(*o0[:1], -d, o0[1]), (o1[0], -d, o1[1]), (i1[0], -d, i1[1]), (i0[0], -d, i0[1])], (0, -1, 0), mat); toward([(o0[0], d, o0[1]), (o1[0], d, o1[1]), (i1[0], d, i1[1]), (i0[0], d, i0[1])], (0, 1, 0), mat)
        toward([(o0[0], -d, o0[1]), (o1[0], -d, o1[1]), (o1[0], d, o1[1]), (o0[0], d, o0[1])], (e0[0], 0, e0[1]), mat); toward([(i0[0], -d, i0[1]), (i1[0], -d, i1[1]), (i1[0], -d * .7, i1[1]), (i0[0], -d * .7, i0[1])], (-e0[0], 0, -e0[1]), mat)
    k = [(cx + cos(a) * R * .8, cz + sin(a) * R * .8) for a in np.arange(0, 6.2, pi / 5)]; toward([(p[0], -d * .72, p[1]) for p in k], (0, -1, 0), mat); toward([(p[0], d * .72, p[1]) for p in k], (0, 1, 0), mat)
    e = [(cx + cos(a) * R * .17, cz + sin(a) * R * .17) for a in np.arange(0, 6.2, pi / 4)]; plate(e, -d * 1.03, -d * .7, mat, False)
def capital(x, y, z, w, d, h, mat='fine', n=20):
    """the curling capital of Israel's palaces: two scrolls springing from a triangle, under a slab"""
    with s.at(x, y, z):
        s.box(0, 0, 0, w * .50, d * .92, h * .10, mat, bev=.02); plate([(-w * .19, h * .10), (w * .19, h * .10), (0, h * .80)], -d * .54, d * .54, mat)
        for sg in (-1, 1): curl(sg * w * .27, h * .50, min(w * .25, h * .50), sg, d * .5, mat, n)
        s.box(0, 0, h * .86, w * 1.02, d * 1.06, h * .14, mat, bev=.02)
def column(x, y, z, h, r, mat='fine', seg=20, w=None, n=20):
    c = r * 2.3; s.box(x, y, z - .05, r * 2.9, r * 2.9, .2, 'trim', bev=.03); s.lathe(x, y, z + .14, [(r * 1.42, -.02), (r * 1.45, .07), (r * 1.36, .15), (r * 1.08, .19), (r, .26), (r * .98, h * .4), (r * .86, h - c - .2), (r * .98, h - c - .17), (r * .98, h - c - .14)], seg, mat); capital(x, y, z + h - c, w or r * 4.5, r * 2.2, c, mat, n)
def colonnette(x, y, z, h, r=.055, mat='fine'):
    """one of the little curling columns of a window's rail"""
    s.lathe(x, y, z, [(r * 1.5, 0), (r * 1.5, h * .08), (r, h * .14), (r * .8, h * .45), (r * 1.15, h * .52), (r * .8, h * .58), (r, h * .8)], 6, mat)
    for sg in (-1, 1):
        k = [(x + sg * r * 1.05 + cos(a) * r * 1.05, z + h * .87 + sin(a) * r * 1.05) for a in np.arange(0, 6.2, pi / 3)]; plate(k, y - r * 1.2, y + r * 1.2, mat, False)
def rail(x0, x1, y, z, h=.62, step=.36, mat='fine'):
    """a balustrade of little curling columns between two bars"""
    L = x1 - x0; s.box((x0 + x1) / 2, y, z, L, .2, .09, mat); s.box((x0 + x1) / 2, y, z + h - .1, L, .24, .1, mat, bev=.02); n = max(1, round(L / step)); [colonnette(x0 + L * (i + .5) / n, y, z + .09, h - .19, mat=mat) for i in range(n)]
def window(x, z, w, h, deep):
    """a window as the ivories show it: three frames, each set back in the last, and a rail of little columns"""
    for i in range(1, 3): a, b = .13 * i, .13 * (i - 1); q = [(x - w / 2 + b, z + b * 0), (x + w / 2 - b, z), (x + w / 2 - b, z + h - b), (x - w / 2 + b, z + h - b)]; p = [(x - w / 2 + a, z + .001), (x + w / 2 - a, z + .001), (x + w / 2 - a, z + h - a), (x - w / 2 + a, z + h - a)]; y = .09 * i; W = [(q[0], p[0], p[3], q[3]), (p[1], q[1], q[2], p[2]), (p[3], p[2], q[2], q[3])]; [toward([(c[0], y, c[1]) for c in f], (0, -1, 0), 'fine') for f in W]; [toward([(p[k][0], y, p[k][1]), (p[k][0], y + .09, p[k][1]), (p[m][0], y + .09, p[m][1]), (p[m][0], y, p[m][1])], d, 'fine') for k, m, d in ((0, 3, (1, 0, 0)), (1, 2, (-1, 0, 0)), (2, 3, (0, 0, -1)))]
    drape(x - w / 2 + .24, x - w / 2 + .24 + w * .30, z + .05, z + h - .22, .34, folds=3, pull=-.12); drape(x + w / 2 - .24 - w * .16, x + w / 2 - .24, z + .05, z + h - .22, .34, folds=2, pull=.05)
    rail(x - w / 2 + .26, x + w / 2 - .26, .2, z, h * .42, .27); s.box(x, -.06, z - .16, w + .24, .26, .16, 'fine', bev=.03); s.box(x, -.02, z + h, w + .3, .2, .16, 'fine', bev=.03)
def doorleaf(x, y, w, h, turn, z=0):
    """one leaf of a great cedar door, banded with bronze"""
    with s.at(x, y, z, turn):
        s.box(w / 2, 0, 0, w, .09, h, 'cedarz')
        for q in (.1, .36, .62, .88): s.box(w / 2, 0, h * q, w * 1.01, .13, .09, 'bronze')
        s.box(0, 0, -.1, .14, .14, h + .25, 'cedarz')
def minus(a, b, cuts):
    o = [(a, b)]
    for c, d in cuts: o = [q for p in o for q in ((p[0], min(p[1], c)), (max(p[0], d), p[1])) if q[1] - q[0] > .05]
    return o
def facade(L, h, mat, holes=(), beams=(), deep=.45, z0=-.3, lift=0, back='dark'):
    """one outside wall, its face on y = 0 from x = 0 to L. holes: (kind, x, z, w, h); kinds: win, slit, door, open. beams: heights where a cedar beam is laid in the wall"""
    H = [rect(x - w / 2, z, x + w / 2, z + k) for _, x, z, w, k in holes]; s.slab(rect(0, z0, L, h), H, deep, mat, edge=False)
    for (kind, *_), q in zip(holes, H): kind == 'thru' or s.face([(x, deep * .98, z) for x, z in q], back)
    for z in beams:
        for a, b in minus(.075 if lift else -.035, L - .075 if lift else L + .035, [(x - w / 2 - (.0 if k in ('open', 'thru') else .1), x + w / 2 + (.0 if k in ('open', 'thru') else .1)) for k, x, q, w, t in holes if q - .3 < z + .15 and z < q + t + .2]): s.box((a + b) / 2, .02, z + lift, b - a, .11, .15 - lift, along())
    for kind, x, z, w, k in holes:
        if kind == 'win': window(x, z, w, k, deep)
        if kind in ('slit', 'door'): s.box(x, .03, z + k, w + .34, .16, .13, along()); kind == 'slit' and s.box(x, -.01, z - .09, w + .16, .14, .09, 'trim')
        if kind == 'door':
            s.box(x, deep * .6, z + .0, w, .07, k, 'cedarz'); [s.box(x, deep * .6, z + k * q, w, .11, .05, 'bronze') for q in (.25, .7)]; s.box(x, -.1, -.1, w + .3, .36, .18, 'trim', bev=.03)
def roofdeck(x0, y0, x1, y1, z, wall, top='roof', drop=.42, t=.26, cap='trim'):
    """a flat roof behind its parapet: z is the top of the parapet"""
    a, b, c, d = x0 + t, y0 + t, x1 - t, y1 - t; O = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; I = [(a, b), (c, b), (c, d), (a, d)]
    for i in range(4): j = (i + 1) % 4; s.face([(*O[i], z), (*O[j], z), (*I[j], z), (*I[i], z)], cap); s.face([(*I[i], z), (*I[j], z), (*I[j], z - drop), (*I[i], z - drop)], wall)
    s.face([(*p, z - drop) for p in I], top)
def block(x0, y0, x1, y1, z, h, mat='ashlar', S=(), E=(), N=(), W=(), beams=(), roof='roof', ends=True, cornice=True, skip='', drop=.42, deep=.45, z0=-.3, cap='trim'):
    """a flat-roofed building; S E N W are the openings in the walls facing the player, right, away and left"""
    for n, (px, py, t, L, H) in enumerate(((x0, y0, 0, x1 - x0, S), (x1, y0, pi / 2, y1 - y0, E), (x1, y1, pi, x1 - x0, N), (x0, y1, -pi / 2, y1 - y0, W))):
        if 'SENW'[n] in skip: continue
        with s.at(px, py, z, t):
            facade(L, h, mat, H, beams, lift=.012 * (n % 2), deep=deep, z0=z0)
            if ends: k = max(2, round(L / .8)); [s.box(L * (i + .5) / k, -.1, h - drop - .24, .13, .26, .13, across()) for i in range(k)]
            if cornice: s.box(L / 2, .02, h - .13 + .008 * (n % 2), L + .2 - .4 * (n % 2), .24, .13 - .008 * (n % 2), cap, bev=.03)
    roofdeck(x0, y0, x1, y1, z + h - .004, mat, roof, drop, cap=cap)
def crest(x0, y0, x1, y1, z, mat='trim', step=.95, k=1.0, sides='SENW'):
    """stepped battlements round a flat top"""
    for n, (px, py, t, L) in enumerate(((x0, y0, 0, x1 - x0), (x1, y0, pi / 2, y1 - y0), (x1, y1, pi, x1 - x0), (x0, y1, -pi / 2, y1 - y0))):
        if 'SENW'[n] not in sides: continue
        with s.at(px, py, z, t): m = max(2, round(L / (step * k))); [(s.box(L * (i + .5) / m, .14, 0, .62 * k, .26, .3 * k, mat, bev=.02), s.box(L * (i + .5) / m, .14, .3 * k, .32 * k, .25, .26 * k, mat, bev=.03)) for i in range(m) if n % 2 == 0 or 0 < i < m - 1]
def bar(a, b, r=.05, mat='cedarz', seg=6, r1=None): s.tube([a, b], r, mat, seg, r1=r1)
def sheetcloth(P, mat, sag=.18, nu=8, nv=5, skirt=0):
    """cloth stretched between four corners (front-left, front-right, back-right, back-left), seen from above and below"""
    A, B, C, D = (Vector(p) for p in P)
    def f(u, v, e=0): p = (A.lerp(B, u)).lerp(D.lerp(C, u), v); return (p.x, p.y, p.z - sag * (1 - (2 * u - 1) ** 2) * (1 - (2 * v - 1) ** 2) - e - .03 * sin(u * 14) * sin(pi * v))
    s.mesh(f, nu, nv, mat); s.mesh(lambda u, v: f(1 - u, v, .02), nu, nv, mat)
    if skirt: E = [A.lerp(B, i / 10) for i in range(11)]; [s.both([(p.x, p.y, p.z), (q.x, q.y, q.z), (q.x, q.y, q.z - skirt * (.8 + .2 * (i % 2))), (p.x, p.y, p.z - skirt * (1 - .2 * (i % 2)))], mat) for i, (p, q) in enumerate(zip(E, E[1:]))]
def awning(x, y, z, w, d, h, mat='awnx', turn=0, fall=.3, skirt=.22):
    with s.at(x, y, z, turn):
        for a in (-1, 1): bar((a * w / 2, -d / 2, -.1), (a * w / 2, -d / 2, h - fall), .05); bar((a * w / 2, d / 2, -.1), (a * w / 2, d / 2, h), .05)
        bar((-w / 2 - .1, -d / 2, h - fall), (w / 2 + .1, -d / 2, h - fall), .035, along()); bar((-w / 2 - .1, d / 2, h), (w / 2 + .1, d / 2, h), .035, along()); sheetcloth([(-w / 2, -d / 2 - .15, h - fall + .02), (w / 2, -d / 2 - .15, h - fall + .02), (w / 2, d / 2 + .1, h + .05), (-w / 2, d / 2 + .1, h + .05)], mat, skirt=skirt)
def brazier(x, y, z=0, k=1.0, fire=True):
    """a bronze bowl on a stone drum"""
    s.box(x, y, z - .1, .74 * k, .74 * k, .28, 'trim', bev=.05); s.lathe(x, y, z + .18, [(.26 * k, 0), (.19 * k, .1), (.17 * k, .5), (.24 * k, .62)], 12, 'fine'); s.lathe(x, y, z + .78, [(.12 * k, 0), (.34 * k, .1), (.46 * k, .26), (.47 * k, .30), (.41 * k, .28), (.2 * k, .2), (0, .19)], 24, 'bronze'); fire and s.fire(x, y, z + .98, .62 * k)
def bench(x, y, L, turn=0, z=0, mat='trim'):
    with s.at(x, y, z, turn): s.box(0, 0, .30, L, .5, .13, mat, bev=.03); [s.box(a * (L / 2 - .3), 0, -.1, .3, .4, .41, 'ashlow') for a in (-1, 1)]
def jarb(x, y, z=0, h=.7, mat='clay', lean=0, turn=0):
    with s.at(x, y, z, turn, h, lean): s.lathe(0, 0, 0, [(.10, 0), (.24, .18), (.31, .48), (.25, .74), (.12, .84), (.11, .9), (.16, 1.0), (.12, 1.0), (.09, .9)], 15, mat)
def heap(x, y, z, r, h, mat='hay', seed=0): s.lathe(x, y, z - .05, [(r, 0), (r * .86, h * .35), (r * .55, h * .78), (r * .2, h), (0, h * 1.02)], 12, mat, plan=lambda a: 1 + .12 * sin(a * 3 + seed) + .07 * sin(a * 5 + seed * 2))
def ladder(x, y, z, h, turn=0, w=.42, lean=.35):
    with s.at(x, y, z, turn): [bar((a * w / 2, -lean * h, -.05), (a * w / 2, 0, h + .3), .032) for a in (-1, 1)]; n = int(h / .28); [bar((-w / 2, -lean * h * (1 - (i + 1) / (n + 1)) - .01, h * (i + 1) / (n + 1)), (w / 2, -lean * h * (1 - (i + 1) / (n + 1)) - .01, h * (i + 1) / (n + 1)), .022, seg=4) for i in range(n)]
def stones(x, y, z, r, n, seed=0, mat='chalk', hi=.5):
    for i in range(n): a = rnd(i, seed) * 6.28; q = r * rnd(i, seed + 1) ** .6; k = (.12 + .3 * rnd(i, seed + 2) ** 2) * hi * 2; s.lathe(x + cos(a) * q, y + sin(a) * q, z - k * .35, [(k * .8, 0), (k, k * .4), (k * .7, k * .85), (0, k * .95)], 6, mat, plan=lambda b: 1 + .2 * sin(b * 2 + i) + .14 * sin(b * 3 + i * 2), a0=i)
def drift(pts, kinds, n, wide=.5, seed=0, z=None, k=(.7, 1.15)):
    """grasses and flowers strewn along a line"""
    L = np.array(pts, float); D = np.r_[0, np.cumsum(np.hypot(*np.diff(L[:, :2], axis=0).T))]
    for i in range(n):
        t = (rnd(i, seed) * .55 + .45 * abs(fbm(i * .07, seed, 0, 4))) % 1 * D[-1]; x, y = (np.interp(t, D, L[:, j]) for j in (0, 1)); x += (rnd(i, seed + 1) - .5) * wide * 2 * rnd(i, seed + 7); y += (rnd(i, seed + 2) - .5) * wide * 2 * rnd(i, seed + 8); kind = kinds[int(rnd(i, seed + 3) * len(kinds))]; s.plant(kind, x, y, height(x, y) - .02 if z is None else z, h={'grass': .36, 'flowers': .38, 'shrub': .7, 'drygrass': .38, 'wheat': .6, 'fern': .5, 'reed': 1.2, 'oleander': 1.1}[kind] * (k[0] + (k[1] - k[0]) * rnd(i, seed + 4)), seed=i)

# ================================================================ the big parts
def drape(x0, x1, z0, z1, y, mat='wine', folds=5, pull=0):
    """a heavy hanging, modelled so that it takes light and shade; pull gathers its foot to one side"""
    w = x1 - x0; f = lambda u, v: (x0 + w * u + pull * (1 - v) ** 1.5 * (u if pull < 0 else 1 - u), y + .05 * sin(u * folds * 2 * pi) * (1.1 - .3 * v), z0 + (z1 - z0) * v); s.mesh(f, folds * 5, 3, mat)
def palace():
    x0, x1, py = -15.7, 7.4, 10.2; B = [1.5, 3.18, 4.86, 6.54, 8.22, 9.9, 11.58]
    [s.face([(a, py, -.3), (b, py, -.3), (b, py, 1.2), (a, py, 1.2)], 'ashlow') for a, b in ((x0, -7.6), (-.4, x1))]; s.face([(x1, py, -.3), (x1, 26, -.3), (x1, 26, 1.2), (x1, py, 1.2)], 'ashlow'); s.face([(x1, 26, -2), (x0, 26, -2), (x0, 26, 1.2), (x1, 26, 1.2)], 'ashlow'); s.face([(x0, 26, -.3), (x0, py, -.3), (x0, py, 1.2), (x0, 26, 1.2)], 'ashlow')
    gx, gy = np.linspace(x0, x1, 24), np.linspace(py, 26, 17); [s.face([(a, c, 1.2), (b, c, 1.2), (b, d, 1.2), (a, d, 1.2)], 'flags') for a, b in zip(gx, gx[1:]) for c, d in zip(gy, gy[1:])]
    s.box((x0 + x1) / 2, py, 1.04, x1 - x0 + .2, .2, .18, 'trim', bev=.04); s.box(x0, 18, 1.04, .2, 15.9, .17, 'trim'); s.box(x1, 18, 1.04, .2, 15.9, .17, 'trim'); s.box((x0 + x1) / 2, py - .06, -.1, x1 - x0 + .1, .24, .3, 'trim', bev=.05)
    for i in range(6): s.box(-4, 7.92 + .38 * i + .25, -.3, 7.0, .52, .3 + .2 * (i + 1), 'trim', bev=.025)
    for a in (-1, 1):
        x = -4 + a * 3.95; s.box(x, 9.05, -.3, .86, 2.7, 1.62, 'ashlow'); s.box(x, 9.05, 1.3, 1.0, 2.84, .16, 'trim', bev=.03); brazier(x, 8.3, 1.46, .95)
    # the great tower on the left
    block(-15.2, 11, -10.8, 16.2, 1.2, 12.9, S=[('win', 2.2, 5.3, 1.7, 2.1), ('win', 1.2, 9.6, 1.25, 1.75), ('win', 3.2, 9.6, 1.25, 1.75), ('slit', 2.2, 1.1, .5, 1.1)], E=[('win', 1.5, 9.6, 1.25, 1.75), ('win', 3.7, 9.6, 1.25, 1.75)], W=[('win', 1.5, 9.6, 1.25, 1.75), ('win', 3.7, 9.6, 1.25, 1.75), ('slit', 1.4, 5.4, .55, 1.2), ('slit', 3.8, 5.4, .55, 1.2), ('slit', 2.6, 1.4, .5, 1.1)], N=[('win', 2.2, 9.6, 1.25, 1.75), ('slit', 2.2, 5.6, .5, 1.1)], beams=B)
    crest(-15.2, 11, -10.8, 16.2, 14.09)
    s.box(-13, 10.98, 10.35, 4.5, .12, .16, 'fine', bev=.03)
    # the porch between two wings
    for i in range(6): column(-9 + 2 * i, 11.55, 1.2, 5.3, .37, w=1.72)
    for x, a in ((-10.72, 1), (2.92, -1)): s.box(x + a * .12, 11.55, 1.2, .4, .74, 4.5, 'fine', bev=.02); capital(x + a * .12, 11.55, 5.65, 1.05, .8, .85)
    cx, L = -3.9, 13.8; s.box(cx, 11.55, 6.5, L, .62, .2, 'cedarx'); s.box(cx, 11.55, 6.7, L, .74, .22, 'cedarx'); deck(rect(-10.8, 11.24, 3, 11.86), 6.5, 'cedarx', up=False)
    for i in range(23): s.box(-10.5 + i * .6, 11.1, 6.92, .2, .34, .2, 'cedary')
    s.box(cx, 11.5, 6.92, L, .64, .5, 'fine'); s.box(cx, 11.42, 7.42, L, .9, .2, 'trim', bev=.05); deck(rect(-10.8, 11.2, 3, 15), 6.93, 'cedary', up=False); s.face([(-10.8, 11.3, 7.5), (3, 11.3, 7.5), (3, 15, 7.5), (-10.8, 15, 7.5)], 'flags')
    for i in range(12): bar((-10.2 + i * 1.145, 11.8, 6.82), (-10.2 + i * 1.145, 15.02, 6.82), .11, 'cedary', 6)
    rail(-10.7, 2.9, 11.25, 7.6, .78, .44)
    wins = [('win', x, 7.5, 1.5, 1.95) for x in (1.6, 4.2, 9.4, 12.0)] + [('door', 6.8, 6.35, 1.3, 2.6)]
    block(-10.8, 15, 3, 19.6, 1.2, 10.5, S=[('thru', 6.8, -.25, 2.3, 3.95), ('win', 2.5, 1.4, 1.6, 2.1), ('win', 11.1, 1.4, 1.6, 2.1)] + wins, N=[('win', x, 7.5, 1.4, 1.9) for x in (1.8, 4.6, 9.2, 12)] + [('thru', 6.9, -.1, 1.5, 2.9), ('win', 2.4, 2.6, 1.3, 1.8), ('win', 11.4, 2.6, 1.3, 1.8)], E=[('slit', 2.4, 8, .6, 1.3)], W=[('slit', 2.3, 8, .6, 1.3)], beams=[1.5 - .0, 4.3, 7.0, 9.66])
    crest(-10.8, 15, 3, 19.6, 11.69, k=.9)
    # the hall behind the door, open through to the inner court, with lamps burning
    a, b, c, d, f, g = -7.4, -.6, 15.44, 19.14, 1.215, 5.9
    toward([(a, c, f), (b, c, f), (b, d, f), (a, d, f)], (0, 0, 1), 'rug'); toward([(a, c, g), (b, c, g), (b, d, g), (a, d, g)], (0, 0, -1), 'cedary')
    for x, n in ((a, 1), (b, -1)): toward([(x, c, f + .9), (x, d, f + .9), (x, d, g), (x, c, g)], (n, 0, 0), 'limein'); toward([(x, c, f), (x, d, f), (x, d, f + .9), (x, c, f + .9)], (n, 0, 0), '#8c3b30')
    for x0, x1, y, n, z0 in ((a, -4.65, d, -1, f), (-3.15, b, d, -1, f), (-4.65, -3.15, d, -1, 4.0), (a, -5.15, c, 1, f), (-2.85, b, c, 1, f), (-5.15, -2.85, c, 1, 4.9)): toward([(x0, y, z0), (x1, y, z0), (x1, y, g), (x0, y, g)], (0, n, 0), 'limein')
    for x in (-6.2, -1.8):
        for y in (16.3, 18.2): s.lathe(x, y, f, [(.3, 0), (.3, .12), (.2, .2), (.17, 3.9), (.3, 4.2), (.34, 4.68)], 10, 'cedarz')
        s.lathe(x, 17.2, f, [(.2, 0), (.06, .1), (.05, 1.0), (.2, 1.1), (.24, 1.18), (0, 1.14)], 9, 'bronze'); s.lathe(x, 17.2, f + 1.16, [(.07, 0), (.05, .12), (0, .2)], 6, 'flame')
    for a in (-1, 1): doorleaf(-4 + a * 1.12, 14.96, 1.05, 3.6, -pi / 2 - a * .30, 1.2); s.box(-4 + a * 1.34, 14.96, 1.1, .3, .2, 4.0, 'fine', bev=.02)
    s.box(-4, 14.93, 5.1, 3.1, .3, .34, 'fine', bev=.05); capital(-5.34, 14.9, 4.62, .8, .3, .5, n=12); capital(-2.66, 14.9, 4.62, .8, .3, .5, n=12); drape(-5.1, -4.35, 1.25, 4.9, 15.2, folds=3, pull=-.25); drape(-3.65, -2.9, 1.25, 4.9, 15.2, folds=3, pull=.25)
    for z, h, m in ((1.22, .72, '#8c3b30'), (1.96, .1, '#d8b25e'), (2.08, .09, '#33405c')):
        for a, b in minus(-10.74, 2.94, [(-5.75, -2.25), (-9.3, -7.3), (-.7, 1.3)] if z > 1.9 else [(-5.75, -2.25)]): s.box((a + b) / 2, 15, z, b - a, .07, h, m)
    for x in (-8.9, -6.7, -1.3, .9): bench(x, 14.3, 1.5, z=1.2) if x in (-8.9, .9) else brazier(x, 13.6, 1.2, .8, True)
    for x in (-10.2, 2.4): [jarb(x + .1 * i, 14.4 - .6 * i, 1.2, .95 - .12 * i) for i in range(3)]
    # the right wing, lower, with a garden roof looking over the valley
    block(3, 11, 7.2, 18.2, 1.2, 7.3, S=[('win', 2.1, 3.5, 2.3, 2.2), ('slit', 1.1, .9, .5, 1.1), ('slit', 3.1, .9, .5, 1.1)], E=[('win', 1.7, 3.5, 1.6, 2.1), ('win', 4.0, 3.5, 1.6, 2.1), ('win', 6.2, 3.5, 1.2, 2.1), ('slit', 2.8, .9, .5, 1.1), ('slit', 5.2, .9, .5, 1.1)], N=[('slit', 2, 5, .6, 1.2)], beams=[1.5, 3.05, 6.0], drop=.5)
    awning(5.1, 13.3, 8.0, 3.3, 2.9, 2.5, 'awnx'); s.box(5.1, 13.6, 8.0, 2.6, 1.6, .05, 'rug'); [s.box(4.2 + .6 * i, 14.3, 8.05, .5, .3, .2, WINE if i % 2 else '#c9a050', bev=.06) for i in range(4)]; [s.lathe(x, y, 8.0, [(.2, 0), (.3, .25), (.26, .42), (.2, .42), (.0, .36)], 9, 'clay') for x, y in ((3.6, 11.6), (6.6, 11.6), (6.6, 16.2), (3.6, 17.2), (6.6, 17.4))]
    for x, y in ((3.6, 11.6), (6.6, 11.6), (6.6, 16.2), (3.6, 17.2), (6.6, 17.4)): s.plant('shrub' if x < 4 else 'oleander', x, y, 8.34, h=.75, seed=0)
    # the ranges round the inner court
    block(-15.2, 16.2, -11.6, 22, 1.2, 7.6, 'ashlar', W=[('win', 1.5, 4.2, 1.4, 1.8), ('win', 4.2, 4.2, 1.4, 1.8), ('slit', 2.8, 1.0, .5, 1.1)], E=[('door', 4.6, -.1, 1.1, 2.2)], beams=[1.5, 3.3, 6.2])
    block(-15.2, 22, 3.6, 25.6, 1.2, 5.9, 'trim', N=[('win', 1.9 + 3.0 * i, 3.1, 1.3, 1.7) for i in range(6)] + [('slit', 3.6 + 4 * i, 1.0, .45, .9) for i in range(4)] + [('door', 10.55, -.02, 1.15, 2.05)], W=[('slit', 1.8, 3.4, .6, 1.2)], S=[('door', x, -.1, 1.1, 2.1) for x in (5.4, 9.5, 13.5)] + [('slit', x, 3.4, .6, 1.1) for x in (5.4, 7.5, 9.5, 11.5, 13.5)], beams=[1.5, 4.9], roof='roofb')
    block(3.6, 18.2, 7.2, 25.6, 1.2, 5.0, 'lime', E=[('slit', 1.4, 2.4, .7, 1.3), ('slit', 3.6, 2.4, .7, 1.3), ('slit', 5.8, 2.4, .7, 1.3)], N=[('slit', 1.8, 2.4, .7, 1.3)], W=[('door', 4.0, -.1, 1.1, 2.1)], beams=[1.5])
    for i in range(5): s.box(-13.6 + i * 4.2, 25.8, -.6, 1.3, .7, 4.8, 'trim', taper=.92)   # buttresses over the drop
    block(-9.9, 16.2, -5.9, 18.9, 11.28, 2.5, 'lime', S=[('door', 2.9, .02, .9, 1.7), ('slit', 1.1, .8, .6, .9)], E=[('slit', 1.3, .8, .6, .9)], W=[('slit', 1.3, .8, .6, .9)], N=[('slit', 2, .8, .6, .9)], z0=-.1); awning(-1.6, 17.3, 11.28, 4.6, 2.6, 2.3, 'awnx'); s.box(-1.6, 17.3, 11.28, 3.8, 1.9, .05, 'rug')
    ladder(-6.6, 16.1, 11.28, 2.5); [jarb(x, y, 7.5 if y < 15 else 6.78, .7) for x, y in ((-10.3, 14.5), (-9.8, 14.7), (2.5, 14.6), (-8, 23.4), (-7.4, 23.6), (-7.7, 24.2), (-1, 23.2))]
    s.plant('palm', -8.4, 20.8, 1.2, h=7.6, seed=0); s.plant('palm', 1.2, 20.9, 1.2, h=6.4, seed=1); s.plant('fig', -3, 20.8, 1.2, h=2.6, seed=0)
    for x in (-10.8, -7.6, -4.0, -.4, 3.0): s.box(x, 19.68, 1.0, .5, .34, 9.0, 'trim', bev=.05)   # ribs up the back wall
    for x in (-11.5, -3.1): s.banner((x + .7, 25.86, 3.9), (x - .7, 25.86, 3.9), 2.6, [WINE, '#8a3c58'], each=.45, shape='tail', sway=.6)
    awning(-8.6, 23.6, 6.66, 3.6, 2.3, 2.2, 'awny'); s.box(-8.6, 23.6, 6.66, 2.6, 1.5, .05, 'rug'); s.box(.2, 23.8, 6.66, 2.6, 2.0, .03, 'reedmat'); [s.box(-.8 + 2.0 * rnd(i), 23.1 + 1.4 * rnd(i, 2), 6.69, .14, .14, .08, ['#7d3a3a', '#a8692e', '#c9a050'][i % 3], bev=.03) for i in range(26)]
    # behind the palace: a postern, a yard for bread and firewood, spouts, a trained vine
    for i in range(5): s.box(-6.95, 26.0 + .17 + .34 * i, -.4, 1.9, .36, .4 + 1.18 - .236 * i, 'trim', bev=.025)
    for a in (-1, 1): s.box(-6.95 + a * 1.06, 26.75, -.4, .24, 1.7, 1.25, 'rubble', bev=.03)
    def logs(x, y, z, w, n, m, turn=0):   # split wood, its cut ends toward whoever looks
        with s.at(x, y, z, turn): [s.tube([(-w / 2 + .1 + (i + .5 * (k % 2)) * .2, -.38 + .07 * rnd(i, k), .1 + k * .175), (-w / 2 + .1 + (i + .5 * (k % 2)) * .2, .38 + .07 * rnd(i, k + 4), .1 + k * .175)], .096, ('cedary', 'hay', 'cedary', 'cedarx')[int(rnd(i, k + 9) * 4)], 6) for k in range(m) for i in range(n - k % 2)]
    for x in (-12.9, -11.4, -9.9): bar((x, 27.6, -.1), (x, 27.6, 1.75), .07)
    s.box(-11.4, 26.85, 1.78, 3.5, 1.9, .09, 'reedmat', turn=0); s.box(-11.4, 27.6, 1.68, 3.4, .13, .12, 'cedarx'); logs(-12.1, 26.75, 0, 1.5, 7, 7); logs(-10.6, 26.75, 0, 1.4, 6, 4); logs(-9.0, 27.0, 0, 1.0, 4, 2, .5)
    oven(-3.3, 27.5, 0); oven(-2.1, 27.9, 0, False); s.box(-.6, 26.6, -.1, 1.7, .6, .62, 'rubble', top='trim'); [s.lathe(-1.1 + .35 * i, 26.6, .52, [(.12, 0), (.13, .05), (.05, .09), (0, .1)], 8, 'grain') for i in range(4)]
    for i, x in enumerate((1.5, 2.1, 2.75)): jarb(x, 26.5 + .1 * (i % 2), 0, .9 - .1 * i, turn=i)
    gardenwall([(4.3, 26.3), (4.4, 28.4), (1.2, 28.9)], h=.8); gardenwall([(-14.9, 26.3), (-14.9, 28.9), (-8.6, 29.1)], h=.8)
    for x in (-9.0, -5.6, -2.2, 1.2): s.box(x, 19.95, 11.0, .2, .8, .16, 'trim', bev=.03)
    for x in (-12.4, -7.9, -2.4, 2.2): s.box(x, 25.95, 6.38, .18, .8, .15, 'trim', bev=.03)
    for z in (7.45, 8.4, 9.35): bar((-5.4, 19.9, z), (-2.5, 19.9, z), .03, 'cedarx', 4)
    for i in range(13): s.plant('vine', -3.95 + (rnd(i, 3) - .5) * (1.1 + .12 * i), 19.95, 6.5 + .27 * i, h=1.0 + .6 * rnd(i, 4), seed=0, tint=(.62, .74, .48))
    for i in range(13): s.plant('vine', .3 + (rnd(i, 3) - .5) * (.7 + .19 * i), 26.12, .0 + .27 * i, h=1.0 + .7 * rnd(i, 4), seed=0, tint=(.66, .78, .5))
    s.box((-10.8 + 3) / 2, 19.64, 7.9, 13.7, .12, .14, 'cedarx'); s.box(-3.9, 19.66, 11.25, 13.9, .2, .14, 'fine', bev=.03)
    loom(-12.9, 23.2, 6.68, pi); logs(-5.0, 22.75, 6.68, 1.6, 7, 4); [jarb(x, 24.9, 6.68, .7) for x in (-5.4, -4.8, -4.25)]; s.lathe(2.9, 24.8, 6.68, [(.3, 0), (.36, .3), (.32, .36), (0, .3)], 10, 'clay'); s.plant('shrub', 2.9, 24.8, 6.95, h=.7, seed=0)
    awning(-13.4, 18.6, 8.38, 2.6, 2.4, 2.0, 'awnx'); s.box(-13.4, 18.6, 8.38, 2.2, 1.6, .05, 'rug'); [jarb(-14.5 + .5 * i, 21.3, 8.38, .75) for i in range(3)]; logs(-12.5, 21.2, 8.38, 1.1, 5, 3)
    # hangings of the house
    P = dict(each=.5, sway=.5); s.banner((-14.0, 10.78, 6.1), (-12.0, 10.78, 6.1), 3.5, [WINE], shape='tail', **P)
    for a, b in ((-10.35, -9.5), (1.5, 2.35)): s.banner((a, 11.5, 6.48), (b, 11.5, 6.48), 3.1, [WINE, WINE, '#8a3c58'], each=.9, sway=.8)
    s.banner((4.3, 10.78, 4.45), (5.9, 10.78, 4.45), 2.5, [WINE], mark='tower', shape='tail', **P)
def gate():
    """the six-chambered gate: three rooms on each side of a passage, two towers outside"""
    P = (15.4, 18.0, 20.6, 23.2)
    s.prism(rect(14.7, -1.45, 27.2, 1.45), -.3, .34, 'flags'); [s.box(21, a * 1.2, -.1, 12.6, .16, .2, 'trim') for a in (-1, 1)]
    for a in (-1, 1):
        for i, x in enumerate(P): s.box(x, a * 3.3, -.3, .95, 3.9, 4.245, 'ashlow'); s.box(x, a * 1.42, -.1, 1.05, .2, .5, 'trim', bev=.04); s.box(x, a * 1.45, 3.34, 1.08, .5, .2, 'fine', bev=.04)
        s.box(19, a * 5.5, -.3, 8.2, .55, 5.0, 'ashlow'); s.prism(rect(14.9, min(a * 1.4, a * 5.3), 23.4, max(a * 1.4, a * 5.3)), -.3, .36, 'cobble')
        for x in (16.7, 19.3, 21.9): bench(x, a * 4.85, 1.5, z=.05); deck(rect(x - .9, min(a * 1.4, a * 5.3), x + .9, max(a * 1.4, a * 5.3)), 3.95, 'cedary', up=False); [bar((x - .9 + .6 * k, a * 1.3, 3.86), (x - .9 + .6 * k, a * 5.3, 3.86), .1, 'cedary') for k in range(4)]; s.box(x, a * 1.42, 3.55, 1.7, .3, .4, 'cedarx')
        s.box(19, a * 3.4, 3.95, 8.15, 4.1, .28, 'trim', top='roof'); s.box(14.98, a * 3.45, 4.2, .28, 4.45, .55, 'trim', bev=.03); s.box(19, a * 1.45, 4.2, 7.9, .24, .4, 'trim', bev=.03); s.box(19, a * 5.62, 4.6, 8.3, .3, .2, 'trim', bev=.03)
        for k in range(5): s.box(14.98, a * (1.75 + k * .85), 4.74, .28, .5, .34, 'trim', bev=.03)
        for k in range(9): s.box(15.4 + k * .9, a * 5.62, 4.8, .5, .28, .34, 'trim', bev=.03)
        for q in (1.62, 5.5): s.box(14.86, a * q, -.1, .3, .46, 3.0, 'fine', bev=.02); s.box(14.84, a * q, -.1, .42, .6, .3, 'trim', bev=.04)
        for q in (1.62, 5.5):
            with s.at(14.86, a * q, 2.9, -pi / 2): capital(0, 0, 0, 1.0, .34, .62, n=14)
        s.box(14.9, a * 3.6, 3.52, .3, 4.5, .18, 'fine', bev=.03); s.box(14.94, a * 3.6, 1.3, .1, 3.5, .14, 'cedary'); s.box(14.94, a * 3.6, 3.28, .1, 3.5, .16, 'cedary'); [s.box(14.8, a * (1.7 + k * .55), 3.74, .34, .15, .16, 'cedarx') for k in range(8)]
        for q in (4.35,): s.box(14.93, a * q, 1.75, .05, .5, 1.0, 'dark'); s.box(14.86, a * q, 2.75, .2, .8, .14, 'fine', bev=.02); s.box(14.84, a * q, 1.62, .22, .7, .13, 'fine', bev=.02)
        # the outer towers
        y0, y1 = (1.45, 6.3) if a > 0 else (-6.3, -1.45)
        block(23.0, y0, 27.0, y1, 0, 7.6, 'ashlar', E=[('slit', 1.5, 4.9, .55, 1.3), ('slit', 3.3, 4.9, .55, 1.3)], W=[('slit', 1.5, 5.5, .55, 1.1), ('slit', 3.3, 5.5, .55, 1.1)], S=[('slit', 1.2, 4.9, .55, 1.3), ('slit', 2.8, 4.9, .55, 1.3)], N=[('slit', 1.2, 4.9, .55, 1.3), ('slit', 2.8, 4.9, .55, 1.3)], beams=[1.5, 3.2, 4.45, 6.5], z0=-2.4); crest(23.0, y0, 27.0, y1, 7.59)
        doorleaf(23.4, a * 1.34, 1.3, 3.2, pi if a > 0 else pi, 0.04)
        for x in (15.9,): s.banner((14.78, a * 2.6 + .75, 3.5), (14.78, a * 2.6 - .75, 3.5), 2.5, [WINE], mark='tower', shape='tail', sway=.5)
        s.banner((27.2, a * 3.9 - .8, 4.5), (27.2, a * 3.9 + .8, 4.5), 3.0, [WINE, '#8a3c58'], each=.5, mark='tower', shape='tail', sway=.7)
    for x in P: s.box(x, 0, 3.54, .8, 2.9, .3, 'cedary'); deck(rect(x - .4, -1.4, x + .4, 1.4), 3.54, 'cedary', up=False); s.box(x, 0, 3.84, 1.0, 2.9, .36, 'trim', top='roof'); deck(rect(x - .5, -1.4, x + .5, 1.4), 3.84, 'cedary', up=False)
    s.box(25, 0, 3.9, 3.9, 2.95, .4, 'cedarx'); deck(rect(23.05, -1.45, 26.95, 1.45), 3.9, 'cedary', up=False); s.box(25, 0, 4.3, 3.9, 2.95, 1.9, 'ashlar', top='roof'); s.box(26.9, 0, 5.1, .3, 2.9, .16, 'trim')
    [s.box(26.8, -1.0 + k, 6.2, .3, .55, .4, 'trim', bev=.03) for k in range(3)]
    ladder(17, -6.0, 0, 4.7, pi, lean=.3)
def ramp():
    """the road climbing the side of the mound through the outer gate"""
    L = np.array([p for p in RAMP]); T = np.gradient(L[:, :2], axis=0); T /= np.hypot(*T.T)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); w = 1.9
    with s.on('mid'):
        for i in range(2, len(L) - 1):
            a, b = L[i], L[i + 1]; na, nb = N[i], N[i + 1]; q = lambda p, n, k, z: (p[0] + n[0] * k, p[1] + n[1] * k, p[2] + z); toward([q(a, na, w, 0), q(a, na, -w, 0), q(b, nb, -w, 0), q(b, nb, w, 0)], (0, 0, 1), 'flags')
            for k in (-1, 1):   # the side walls, low
                o, c = k * (w + .0), k * (w + .45); h = .55; toward([q(a, na, o, -.3), q(b, nb, o, -.3), q(b, nb, o, h), q(a, na, o, h)], (-na[0] * k, -na[1] * k, 0), 'rubble'); toward([q(a, na, o, h), q(b, nb, o, h), q(b, nb, c, h), q(a, na, c, h)], (0, 0, 1), 'trim'); toward([q(a, na, c, -2.6), q(b, nb, c, -2.6), q(b, nb, c, h), q(a, na, c, h)], (na[0] * k, na[1] * k, 0), 'rubble')
        i = 15; p = L[i]; ang = math.atan2(T[i][1], T[i][0])
    with s.at(p[0], p[1], p[2], ang - pi / 2 + pi):   # the outer gate: local -y looks down the ramp
        for a in (-1, 1):
            block(*((1.5, -1.5, 4.7, 1.7) if a > 0 else (-4.7, -1.5, -1.5, 1.7)), 0, 5.4, 'ashlar', S=[('slit', 1.6, 3.3, .5, 1.1)], N=[('slit', 1.6, 3.3, .5, 1.1)], E=[('slit', 1.6, 3.3, .5, 1.1)] if a > 0 else (), W=[('slit', 1.6, 3.3, .5, 1.1)] if a < 0 else (), beams=[1.5, 3.0], z0=-3.2, ends=False); crest(*((1.5, -1.5, 4.7, 1.7) if a > 0 else (-4.7, -1.5, -1.5, 1.7)), 5.39)
        s.box(0, 0, 3.0, 3.1, 2.2, .3, along()); deck(rect(-1.5, -1.1, 1.5, 1.1), 3.0, 'cedarx', up=False); s.box(0, 0, 3.3, 3.1, 2.2, .9, 'ashlar', top='roof'); [s.box(-1 + k, -1.0, 4.2, .55, .26, .36, 'trim', bev=.03) for k in range(3)]
        s.banner((-.9, -1.7, 4.0), (.9, -1.7, 4.0), 1.6, [WINE], mark='tower')
def manger(x, y, turn=0, z=.04):
    with s.at(x, y, z, turn): s.box(0, 0, 0, .98, .5, .44, 'trim'); [s.box(0, b * .2, .44, .98, .1, .2, 'trim', bev=.02) for b in (-1, 1)]; [s.box(b * .44, 0, .44, .1, .3, .19, 'trim') for b in (-1, 1)]; s.box(0, 0, .44, .78, .3, .1, 'hay')
def hall(yard, L=14, W=6, bare=.3, seed=0):
    """a long pillared hall: an aisle on each side of a higher middle, stone pillars with mangers between them. local x runs away from the court"""
    half, n = W / 2, 1.08; s.prism(rect(-.1, -half, L, half), -.3, .34, 'cobble'); H, T = 2.7, 3.75
    for end, tx, ty in ((0, 0, half), (1, L, -half)):
        with s.at(tx, ty, 0, -pi / 2 if end == 0 else pi / 2):
            s.slab([(0, -.3), (W, -.3), (W, H), (half + n + .2, H), (half + n + .2, T), (half - n - .2, T), (half - n - .2, H), (0, H)], [rect(half - .85, -.25, half + .85, 2.25), rect(.75, 1.3, 1.2, 2.1), rect(W - 1.2, 1.3, W - .75, 2.1)], .45, 'mud'); s.box(half, .02, 2.25, 2.3, .6, .22, across() if False else along()); s.box(half, -.06, -.1, 2.0, .3, .2, 'trim', bev=.04)
            for a, b in ((0, half - 1.05), (half + 1.05, W)): s.box((a + b) / 2, .02, -.3, b - a - .002, .2, 1.15, 'rubble', bev=.05)
            for a in (.75 + .225, W - .975): s.box(a, .03, 2.1, .8, .2, .1, along())
    out = -yard * (half - .22); s.box(L / 2, out, -.3, L - .9, .45, 1.4, 'rubble'); s.box(L / 2, out, 1.1, L - .9, .42, H - 1.1, 'mud')
    for i in range(6): s.box(1.6 + i * 2.2, out - yard * .22, 1.6, .5, .05, .6, 'dark'); s.box(1.6 + i * 2.2, out - yard * .22, 2.2, .8, .14, .1, along())
    N = 9; X = [.95 + (L - 1.9) * i / (N - 1) for i in range(N)]; gap = X[1] - X[0]
    for q in (-1, 1):
        for i, x in enumerate(X):
            s.box(x, q * n, 0, .36, .40, 2.45 + .1 * rnd(i, seed), 'trim', taper=.94, bev=.03); s.box(x, q * n, 2.72, .2, .2, .86, 'cedarz')
            if i < N - 1: manger(x + gap / 2, q * n)
        s.box(L / 2, q * n, 2.5, L - .5, .26, .24, along()); s.box(L / 2, q * n, 3.5, L - .1, .2, .2, along())
    for i, x in enumerate(X):
        x and s.box(x, yard * (half - .24), 0, .48, .46, H - .24, 'trim', bev=.03); i in ((1, 4) if seed > 9 else (2, 5)) and s.box(x + gap / 2, yard * (half - .24), 0, gap - .48, .36, .74, 'rubble', bev=.04)
    s.box(L / 2, yard * (half - .24), H - .24, L - .5, .4, .26, along())
    for q in (-1, 1):
        y = q * (half + n) / 2 + q * .07; s.box(L / 2, y, H, L + .16, half - n + .36, .2, 'roof', bev=.04); deck(rect(0.1, min(q * n, q * (half + .1)), L - .1, max(q * n, q * (half + .1))), H - .002, 'reedmat', up=False)
        for i in range(int(L / .7)): s.box(.35 + i * .7, q * (half + .12), H - .16, .11, .3, .12, across())
    for i in range(int(L / .55)): x = .3 + i * .55; bar((x, -n - .3, 3.74), (x, n + .3, 3.74), .05, across())
    [jarb(1.2 + .4 * k, -half + .5 + .1 * (k % 2), H + .2, .6) for k in range(3)]; s.box(L * .55, yard * (half - .9), H + .2, 2.2, 1.2, .03, 'reedmat'); [s.box(L * .55 - .9 + 1.8 * rnd(k, seed), yard * (half - .9) - .45 + .9 * rnd(k, seed + 2), H + .23, .13, .13, .07, ['#7d3a3a', '#a8692e', '#c9a050'][k % 3], bev=.03) for k in range(20)]; s.box(L * .8, yard * (half - .9), H + .2, 1.5, 1.1, .1, 'hay', bev=.04); [heap(L * .35 + .5 * k, -yard * (half - .9), H + .2, .3, .34, 'grain', k) for k in range(3)]
    a = L * bare; s.box((a + L) / 2, 0, 3.79, L - a + .2, 2 * n + .8, .13, 'roof', bev=.03); deck(rect(a, -n - .3, L, n + .3), 3.788, 'reedmat', up=False); s.box(a - .25, 0, 3.79, .5, 2 * n + .7, .16, 'reedmat', bev=.06)
def grainpit(cx, cy, R=2.75, D=4.3):
    """the great round pit, lined with stone, with two stairs curling down its sides"""
    n = 40; s.lathe(cx, cy, -D, [(R * .9, 0), (R, D)], n, 'rubble', inside=True); deck(circle(cx, cy, R * .9, n), -D, 'grain'); deck(circle(cx, cy, R + 1.0, n), .025, 'cobble', [circle(cx, cy, R, n)]); s.lathe(cx, cy, 0, [(R + 1.0, -.2), (R + 1.0, .025)], n, 'trim')
    heap(cx - .2, cy + .2, -D, 1.55, 1.15, 'grain', 2); gone = []
    for st in (0, 1):
        a0 = .5 + st * pi; N = 20; da = .158
        for i in range(N):
            a, b = a0 + i * da, a0 + (i + 1) * da + .002; z = -.2 * (i + 1); r0, r1 = R - .82, R - .0; p = lambda r, t, h: (cx + cos(t) * r, cy + sin(t) * r, h)
            toward([p(r0, a, z), p(r1, a, z), p(r1, b, z), p(r0, b, z)], (0, 0, 1), 'trim'); toward([p(r0, a, z), p(r0, b, z), p(r0, b, max(-D, z - 1.4)), p(r0, a, max(-D, z - 1.4))], (-cos(a), -sin(a), 0), 'rubble'); toward([p(r0, a, z + .2), p(r1, a, z + .2), p(r1, a, z), p(r0, a, z)], (-sin(a), cos(a), 0), 'trim')
            z - 1.4 > -D and toward([p(r0, a, z - 1.4), p(r1, a, z - 1.4), p(r1, b, z - 1.4), p(r0, b, z - 1.4)], (0, 0, -1), 'rubble')
        gone.append((a0 - .32, a0 + .2))
    for i in range(36):   # the kerb, open at the head of each stair
        a = i / 36 * 2 * pi
        if any(-.0 < (a - g0) % (2 * pi) < g1 - g0 for g0, g1 in gone): continue
        s.box(cx + cos(a) * (R + .2), cy + sin(a) * (R + .2), -.05, .47, .34, .27 + .05 * rnd(i, 4), 'trim', turn=a + pi / 2, bev=.05)
SHAFT = (-12.6, -17.0, 3.1)
def shaft():
    """the way down to the water: a deep square pit cut in the rock with a stair round its four walls, and the tunnel mouth in the dark"""
    x, y, h = SHAFT; D = 7.7; W = 1.05
    with s.at(x, y, 0):
        for t in range(4):
            with s.at(0, 0, 0, t * pi / 2): s.face([(-h, h, -1.9), (h, h, -1.9), (h, h, .0), (-h, h, .0)], 'ashlow'); s.mesh(lambda u, v: (-h + 2 * h * u, h + .18 * fbm(u * 5 + t * 7, v * 9, 0, 3) * sin(pi * min(1, v * 1.02)), -D + (D - 1.9) * v), 9, 12, 'chalk')
        deck(rect(-h, -h, h, h), -D, 'dark'); O = rect(-h - 1.1, -h - 1.1, h + 1.1, h + 1.1); deck(O, .03, 'flags', [rect(-h, -h, h, h)]); [s.face([(*O[i], -.3), (*O[(i + 1) % 4], -.3), (*O[(i + 1) % 4], .03), (*O[i], .03)], 'trim') for i in range(4)]
        k = 0; run = (2 * h - 2 * W) / 9
        for t in range(1, 4):   # down along the far wall, and round
            with s.at(0, 0, 0, t * pi / 2):
                for i in range(10): z = -.25 * k - .14; x1 = h - W - i * run; (x1, w) = (x1 - run / 2, run + .01) if i < 9 else (-h + W / 2, W); s.box(x1, h - W / 2, max(-D, z - 3.0), w, W + .02, z - max(-D, z - 3.0), 'chalk' if k > 5 else 'ashlow', top='trim'); k += 1
        plate([(-.9, -D), (.9, -D), (.9, -D + 1.3), (.5, -D + 1.9), (-.5, -D + 1.9), (-.9, -D + 1.3)], h - W - .06, h - W, 'dark', False)
        for t in range(4):
            with s.at(0, 0, 0, (t + 1) * pi / 2): s.box(0 if t else -.75, h + .28, -.1, 2 * h + .9 - (0 if t else 1.6), .42, .72, 'rubble', bev=.03); s.box(0 if t else -.75, h + .28, .62, 2 * h + .96 - (0 if t else 1.6) - .06 * (t % 2), .5, .1 + .006 * t, 'trim', bev=.03)
        s.water([(-h + W, -h + W), (h - W, -h + W), (h - W, h - W), (-h + W, h - W)], -D + .42, deep='#1a6478', shallow='#78babb', wave=1.1)
        for a, b, z in ((-h + .4, -h + .4, -2.41), (h - .4, -h + .4, -4.91), (h - .4, h - .4, -7.41)): s.lathe(a, b, z, [(.17, 0), (.06, .08), (.05, .5), (.17, .58), (.2, .66), (0, .6)], 9, 'bronze'); s.lathe(a, b, z + .6, [(.09, 0), (.07, .1), (0, .22)], 6, 'flame'); s.fire(a, b, z + .64, .5)
        for a in (-1, 1): bar((a * 1.5, -h - .3, .0), (a * .15, -h + .9, 3.1), .08); bar((a * 1.5, h + .3, .0), (a * .15, h - .9, 3.1), .08)
        bar((0, -h + .7, 3.05), (0, h - .7, 3.05), .09, 'cedary'); s.lathe(0, .0, 2.84, [(.05, -.1), (.17, -.1), (.17, .1), (.05, .1)], 9, 'cedarz'); bar((.1, 0, 2.9), (.1, 0, -1.5), .018, 'hay', 4); s.lathe(.1, 0, -2.0, [(.14, 0), (.2, .2), (.19, .42), (.15, .42), (0, .3)], 9, 'clay')
def roofstuff(x0, y0, x1, y1, z, seed):
    """what goes on upon a roof: reed mats with figs, jars, a roller, an awning"""
    w, d = x1 - x0, y1 - y0; k = rnd(seed, 4); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if k < .35 and w > 2.4: awning(cx, cy + .1, z, w * .6, d * .5, 1.5, 'awny' if seed % 2 else 'awnx', skirt=.14)
    elif k < .7: s.box(cx - w * .12, cy, z, w * .42, d * .42, .03, 'reedmat'); [s.box(cx - w * .3 + w * .36 * rnd(i, seed), cy - d * .17 + d * .34 * rnd(i, seed + 1), z + .03, .12, .12, .07, ['#7d3a3a', '#a8692e', '#c9a050'][i % 3], bev=.03) for i in range(14)]
    with s.at(x0 + w * .78, y0 + d * .3, z + .14, 1.2, 1, 0, pi / 2): s.lathe(0, 0, -.35, [(0, 0), (.13, 0), (.13, .7), (0, .7)], 9, 'trim')
    [jarb(x0 + .5 + .36 * i, y1 - .55, z, .62 - .06 * i) for i in range(1 + seed % 3)]
def house(x, y, w, d, h, turn=0, wash='mud', seed=0, up=False, sheet=None):
    """a plain town house with a flat roof"""
    with s.at(x, y, 0, turn):
        o = lambda L, door: ([('door', L * (.3 + .4 * rnd(seed, 1)), -.1, .85, 1.55)] if door else []) + [('slit', L * q, h - 1.25, .42, .6) for q in ((.16, .84) if L > 3 else (.5,))]
        block(0, 0, w, d, 0, h, wash, S=o(w, True), E=o(d, False), N=o(w, False), W=o(d, False), roof=['roof', 'roofb'][seed % 2], cornice=False, drop=.34, deep=.25, cap=wash)
        for px, py, L, t in ((0, 0, w, 0), (w, 0, d, pi / 2), (w, d, w, pi), (0, d, d, -pi / 2)):
            with s.at(px, py, 0, t): dx = L * (.3 + .4 * rnd(seed, 1)); [s.box((a + b) / 2, .02, -.3, b - a, .13, .78 + .1 * rnd(seed, t), 'rubble', bev=.04) for a, b in minus(0, L, [(dx - .55, dx + .55)] if t == 0 else [])]
        if up: u = .55; block(w * (1 - u), d * .35, w - .01, d - .01, h - .36, h * .72, 'lime' if seed % 2 else wash, S=[('door', w * u * .3, .02, .75, 1.3)], W=[('slit', d * .3, .8, .4, .5)], E=[('slit', d * .3, .8, .4, .5)], N=[('slit', w * u * .5, .8, .4, .5)], roof='roof', cornice=False, drop=.28, deep=.2, z0=-.05, cap=wash); roofstuff(.2, .2, w * (1 - u), d - .2, h - .34, seed)
        else: roofstuff(.2, .2, w - .2, d - .2, h - .34, seed)
def fourroom(x, y, turn=0, w=5.4, d=6.6, h=2.3, wash='mud', seed=0):
    """the four-room house of the hill country: an open yard between two pillared side rooms and a broad room at the back"""
    with s.at(x, y, 0, turn):
        s.prism(rect(0, 0, w, d - 2), -.3, .33, 'cobble' if seed % 2 else 'flags'); block(0, d - 2.1, w, d, 0, h * 1.16, wash, S=[('door', w * .5, -.0, .9, 1.55)], E=[('slit', 1, 1.5, .4, .6)], W=[('slit', 1, 1.5, .4, .6)], N=[('slit', w * .3, 1.5, .4, .6), ('slit', w * .7, 1.5, .4, .6)], roof='roof', cornice=False, drop=.34, deep=.25, cap=wash); roofstuff(.2, d - 1.9, w - .2, d - .2, h * 1.16 - .34, seed)
        for a in (0, 1):
            X = .18 if a == 0 else w - .18; s.box(X, (d - 2.1) / 2, -.3, .36, d - 2.1, 1.15, 'rubble'); s.box(X, (d - 2.1) / 2, .85, .32, d - 2.1 - .01, h - .85, wash); r = 1.45; xi = r if a == 0 else w - r; L = d - 2.1 if a == 0 else (d - 2.1) * .62
            for i in range(3): s.box(xi, .5 + (d - 3.1) * i / 2, 0, .32, .32, h - .22, 'trim', bev=.03, taper=.95)
            s.box(xi, (d - 2.1) / 2, h - .24, .18, d - 2.1, .16, across()); cy = d - 2.1 - L / 2; s.box(X / 2 + xi / 2 + (-.05 if a == 0 else .05), cy, h - .08, r + .2, L, .18, 'roofb', bev=.04); deck(rect(min(X, xi) - .1, cy - L / 2, max(X, xi) + .1, cy + L / 2), h - .081, 'reedmat', up=False)
            for i in range(6): a and s.box((X + xi) / 2, .2 + i * .3, h - .1, r + .2, .09, .09, along())
        for a, b in ((.36, w / 2 - .55), (w / 2 + .55, w - .36)): s.box((a + b) / 2, .16, -.3, b - a, .32, 1.2, 'rubble'); s.box((a + b) / 2, .16, .9, b - a, .28, h * .8 - .9, wash, bev=.05)
        s.box(w / 2, .16, 1.62, 1.5, .34, .14, along()); oven(w * .5 + .35, 1.7, .03); loom(w * .5 - .45, d - 2.35, .03, 0) if seed % 2 == 0 else [jarb(w * .5 - .8 + .32 * i, d - 2.5 - .1 * i, .03, .8 - .1 * i) for i in range(3)]
        s.box(.75, 1.4, .03, .5, .28, .14, 'basalt', bev=.04); jarb(.7, 2.6, .03, .7); jarb(.8, 3.05, .03, .6); jarb(w - .7, 3.3, .03, .72); ladder(w - 1.0, d - 2.25, .03, h * 1.1, 0)
def oven(x, y, z=0, smoke=True): s.lathe(x, y, z - .05, [(.42, 0), (.40, .22), (.30, .46), (.17, .56), (.15, .50), (0, .2)], 12, 'clay'); s.box(x, y - .36, z, .24, .12, .2, 'dark'); smoke and s.smoke(x, y, z + .6, 1.2, 5, '#d8d0c6', .16)
def loom(x, y, z=0, turn=0):
    with s.at(x, y, z, turn): [bar((a * .62, 0, -.1), (a * .62, .22, 1.62), .045) for a in (-1, 1)]; bar((-.75, .21, 1.52), (.75, .21, 1.52), .05, along()); s.both([(-.5, .11, .75), (.5, .11, .75), (.5, .20, 1.5), (-.5, .20, 1.5)], 'warp'); [bar((-.48 + i * .107, .10, .78), (-.48 + i * .107, .06, .26), .012, 'linen', 3) for i in range(10)]; [s.lathe(-.48 + i * .107, .06, .14, [(.02, 0), (.045, .04), (.045, .09), (.015, .13)], 6, 'clay') for i in range(10)]
def citywall(a0, a1, h=3.3, inset=1.5, step=4.2, drop=None, towers=5, skip=(), sheet='mid', rooms=True, at=None):
    """the casemate wall round the edge of the mound: two skins with rooms between, a walk on top, set out and in by turns"""
    a = a0; i = 0; rim = at or globals()['rim']
    with s.on(sheet):
        while a < a1:
            r = rim(a) - inset; da = math.degrees(step / r); m = a + da / 2; r = rim(m) - inset; x, y = sin(rad(m)) * r, cos(rad(m)) * r; x0, y0 = (sin(rad(a)) * (rim(a) - inset), cos(rad(a)) * (rim(a) - inset)); x1, y1 = (sin(rad(a + da)) * (rim(a + da) - inset), cos(rad(a + da)) * (rim(a + da) - inset)); t = math.atan2(y0 - y1, x0 - x1) ; L = math.hypot(x1 - x0, y1 - y0) + .25; z = drop(m) if drop else 0
            if not any(b < m < c for b, c in skip):
                with s.at((x0 + x1) / 2, (y0 + y1) / 2, z, t):   # local +y looks into the town
                    o = .3 * (i % 2); T = i % towers == 2; hh = h + .01 * (i % 3)
                    if T: block(-L / 2 - .1, -2.1, L / 2 + .1, 1.3, 0, h + 1.7, 'wallout', S=[('slit', L * .33, h + .1, .45, .9), ('slit', L * .7, h + .1, .45, .9)], N=[('door', L * .5, -.05, .9, 1.6), ('slit', L * .25, h + .2, .4, .7)], E=[('slit', 1.7, h + .2, .4, .7)], W=[('slit', 1.7, h + .2, .4, .7)], beams=[h * .5, h * .98], z0=-3, ends=False); crest(-L / 2 - .1, -2.1, L / 2 + .1, 1.3, h + 1.69, k=.8)
                    else:
                        s.box(0, -.4, -3, L, 2.4 + 0, hh + 3, 'wallout', top='roofb') if not rooms else (facadebox(-L / 2, -1.6 - o, L / 2, 1.0, hh, 'wallout', [('door', L * .5, -.05, .85, 1.5)] if i % 2 else [('slit', L * .5, 1.5, .4, .6)]))
                        s.box(0, -1.46 - o, hh, L, .28, .36, 'trim'); n = 5; [s.box(-L / 2 + L * (k + .5) / n, -1.46 - o, hh + .36, .44, .25, .26, 'trim', bev=.03) for k in range(n)]; s.box(0, .9, hh, L, .2, .18, 'trim')
                    # outside: a sloping foot, mended places, a beam or a course, a buttress here and there
                    f = -2.1 if T else -1.6 - o; w = L / 2 + (.1 if T else 0); b = f - 1.5 - .3 * rnd(i, 5); top = .5 + .35 * rnd(i, 6) + (.5 if T else 0)
                    toward([(-w, f - .01, top), (w, f - .01, top), (w, b, -2.9), (-w, b, -2.9)], (0, -1, .5), 'terrace'); [toward([(a_ * w, f, top), (a_ * w, b, -2.9), (a_ * w, f, -2.9)], (a_, 0, 0), 'terrace') for a_ in (-1, 1)]
                    for n in range(3):
                        ww = .5 + 1.1 * rnd(i, n + 20); hh_ = .3 + .5 * rnd(i, n + 24); xx = (rnd(i, n + 28) - .5) * (L - ww - .3); zz = top + .1 + (h - top - hh_ - .3) * rnd(i, n + 32); s.box(xx, f + .035 - .008 * n, zz, ww * 1.5, .10, hh_, ('ashlow', 'rubble', 'mudwarm')[(i + n) % 3])
                    if i % 2 == 0: s.box(0, f + .01, h * .72, L - .1, .13, .13, along())
                    else: s.box(0, f - .02, h - .28, L - .06, .16, .12, 'trim', bev=.02)
                    if i % 3 == 1 and not T: s.box(-L * .28, f - .2, -2.8, .95, .7, h * .8 + 2.8, 'wallout', top='trim', taper=.9, bev=.04)
                    if i % 4 == 3: s.box(L * .2, f - .3, h - .05, .18, .7, .14, 'trim', bev=.02)
                    for n in range(3): s.plant(('grass', 'flowers', 'grass')[n], (rnd(i, n + 40) - .5) * L * .9, f - .12 - .35 * n * rnd(i, 44), top - .12 - .6 * n * rnd(i, 44), h=.3 + .25 * rnd(i, n + 45), seed=i + n)
            a += da; i += 1
def facadebox(x0, y0, x1, y1, h, mat, N):
    with s.at(x0, y0, 0): s.slab(rect(0, -3, x1 - x0, h), [], .3, mat, edge=False)
    with s.at(x1, y1, 0, pi): facade(x1 - x0, h, 'rubble', N, [h * .62], deep=.5)
    for x, d in ((x0, -1), (x1, 1)): toward([(x, y0, -3), (x, y1, -3), (x, y1, h), (x, y0, h)], (d, 0, 0), mat)
    s.face([(x0, y0, h), (x1, y0, h), (x1, y1, h), (x0, y1, h)], 'roofb')
def gardenwall(pts, h=.95, mat='rubble', t=.34, cap='trim', gaps=()):
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        if i in gaps: continue
        L = math.hypot(b[0] - a[0], b[1] - a[1]); s.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, -.35, L + t * .9, t, h + .35 + .004 * (i % 3), mat, turn=math.atan2(b[1] - a[1], b[0] - a[0])); s.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, h + .003 * (i % 3), L + t, t + .1, .1, cap, turn=math.atan2(b[1] - a[1], b[0] - a[0]), bev=.03)
def wheel(m, x, y, z, R, mat, hub=.07):
    n = 16; P = [(x, y + cos(i * 2 * pi / n) * R, z + sin(i * 2 * pi / n) * R) for i in range(n + 1)]
    for i in range(n): m.tube([P[i], P[i + 1]], .035, mat, 4)
    for i in range(6): a = i * pi / 3; m.tube([(x, y, z), (x, y + cos(a) * R, z + sin(a) * R)], .022, mat, 4)
    m.tube([(x - .09, y, z), (x + .09, y, z)], hub, '#8a5a2c', 7)
def chariot(m):
    """a light two-wheeled chariot, its pole toward -y"""
    w = '#7a4a2c'; wheel(m, -.62, 0, .48, .48, w); wheel(m, .62, 0, .48, .48, w); m.tube([(-.68, 0, .48), (.68, 0, .48)], .035, w, 5); m.box(0, -.05, .5, .96, .84, .07, '#5f3a22')
    for a in (-1, 1): m.face([(a * .47, .30, .57), (a * .47, -.42, .57), (a * .47, -.42, 1.2), (a * .47, .05, 1.1), (a * .47, .30, .82)][::a], '#74294a'); m.face([(a * .44, .30, .57), (a * .44, -.42, .57), (a * .44, -.42, 1.2), (a * .44, .05, 1.1), (a * .44, .30, .82)][::-a], '#caa873'); m.tube([(a * .46, .3, .55), (a * .46, .3, .84), (a * .46, .05, 1.12), (a * .46, -.43, 1.22)], .03, '#c9a050', 5)
    m.face([(-.47, -.43, .57), (.47, -.43, .57), (.47, -.43, 1.2), (-.47, -.43, 1.2)], '#74294a'); m.face([(.47, -.40, .57), (-.47, -.40, .57), (-.47, -.40, 1.2), (.47, -.40, 1.2)], '#caa873'); m.tube([(-.47, -.43, 1.22), (.47, -.43, 1.22)], .032, '#c9a050', 5); m.box(0, -.445, .80, .94, .02, .09, '#c9a050')
    m.tube([(0, .1, .46), (0, -.7, .5), (0, -1.5, .78), (0, -2.1, .92)], .04, w, 5); m.tube([(-.55, -2.05, .90), (-.3, -2.08, 1.0), (0, -2.1, .93), (.3, -2.08, 1.0), (.55, -2.05, .90)], .035, w, 5)
def dove(m): m.lathe(0, 0, 0, [(.0, .0), (.05, .02), (.065, .06), (.045, .1), (.028, .13), (.03, .15), (.0, .18)], 7, '#ffffff'); m.face([(-.04, .02, .06), (.04, .02, .06), (.03, .2, .03), (-.03, .2, .03)], '#ffffff')
def cottage(m): m.box(0, 0, 0, 2.2, 1.7, 1.15, '#ffffff'); m.box(.35, .2, 1.15, 1.2, 1.0, .8, '#ffffff'); m.box(-.3, -.86, 0, .34, .05, .7, '#3a2a1e'); m.box(.5, -.86, .5, .22, .05, .3, '#3a2a1e'); m.box(0, 0, 1.14, 2.3, 1.8, .07, '#c9a877')

# ================================================================ the place
PIT = (-14.6, -.8, 2.75)
AR = lambda a, r: (sin(rad(a)) * r, cos(rad(a)) * r)
k = [(PIT[0] + cos(t) * 3.66, PIT[1] + sin(t) * 3.66) for t in np.linspace(rad(-97), rad(97), 26)]
COURT = [(-15.1, -10.9), (14.7, -10.9), (14.7, 9.7)] + [AR(a, 17.95) for a in range(55, 23, -4)] + [(7.45, 10.15), (-15.1, 10.15)] + k[::-1]
BASIN = [(1.55, 0, .95), (1.34, -.006, .84), (1.18, -.014, .70), (1.06, -.021, .56), (.94, -.029, .46), (.6, -.044, .42)]   # how far out, how deep, how dark
with s.on('floor'):
    deck(COURT, 0, 'court', [shore(i, BASIN[0][0]) for i in range(len(PUDDLES))])
    for i in range(len(PUDDLES)):
        for (q0, z0, _), (q1, z1, k) in zip(BASIN, BASIN[1:]):
            A, B = shore(i, q0), shore(i, q1)
            with s.on(tint=(k, k * .97, k * .93)): [s.face([(*A[j], z0), (*A[(j + 1) % 44], z0), (*B[(j + 1) % 44], z1), (*B[j], z1)], 'court') for j in range(44)]
        with s.on(tint=(.42, .41, .39)): deck(shore(i, BASIN[-1][0]), BASIN[-1][1], 'court')
for a, b in zip(COURT, COURT[1:] + COURT[:1]): toward([(*a, -.4), (*b, -.4), (*b, 0), (*a, 0)], (b[1] - a[1], a[0] - b[0], 0), 'trim')
def mound():
    """the top of the mound out to 35.5, with the pit and the shaft left open; the far land takes over from there"""
    A, rr = 220, [7.0, 9, 11] + list(np.linspace(12, 35.5, 40)); P = [[(cos(a / A * 2 * pi) * r, sin(a / A * 2 * pi) * r) for a in range(A)] for r in rr]; Z = [[height(*p) for p in q] for q in P]
    with s.on('ground'):
        for j in range(len(rr) - 1):
            for a in range(A):
                b = (a + 1) % A; c = [(j, a), (j + 1, a), (j + 1, b), (j, b)]
                for t in ((c[0], c[1], c[2]), (c[0], c[2], c[3])):
                    q = [(*P[i][k], Z[i][k]) for i, k in t]; cx, cy = sum(v[0] for v in q) / 3, sum(v[1] for v in q) / 3
                    if math.hypot(cx - PIT[0], cy - PIT[1]) < PIT[2] + .55 or max(abs(cx - SHAFT[0]), abs(cy - SHAFT[1])) < SHAFT[2] + .6 or abs(cx) < 13.6 and abs(cy) < 9.4 or -14.6 < cx < 6.4 and 11.5 < cy < 24.8: continue
                    s.face(q, 'ground')
mound(); objects = s._objects
def _objects():   # the plan of turf and paths is given corner by corner, so that it has no facets
    objects(); me = s.ob['ground'][0].data; c = np.array([(*topplan(*v.co), 1) for v in me.vertices], 'f'); L = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', L); me.attributes['tint'].data.foreach_set('color', c[L].ravel())
s._objects = _objects
s.land(height, farplan, 'far', r0=35.5, r1=420, rings=128)

palace(); gate(); ramp()
for cy, yard, bare in ((6.3, 1, .34), (-7.9, -1, .62)):
    with s.at(-15.2, cy, 0, pi): hall(yard, bare=bare, seed=int(cy) + 9)
grainpit(*PIT); shaft()
citywall(103.6, 150, 2.5, towers=6); citywall(150, 232, 1.9, towers=7); citywall(232, 262, 2.4, towers=6); citywall(262, 276, 1.3, towers=99); citywall(276, 329, 2.5, towers=6); citywall(67, 77, 2.3, towers=99)
low = lambda a: float(np.interp(a, [0, 14, 24, 60, 70], [29, 29.5, 30.5, 30, 28.5])); citywall(15, 68, 3.0, inset=0, at=low, drop=lambda a: height(*AR(a, low(a) - 1.5)) - .1, towers=6)

# the lookout over the valley: a balustrade along the edge, and a stair down to the garden terraces
R = 17.8
for a in range(25, 56, 6):
    p, q = AR(a, R), AR(a + 6, R); t = math.atan2(p[1] - q[1], p[0] - q[0]); L = math.hypot(p[0] - q[0], p[1] - q[1])
    for e in (p, q)[0 if a == 25 else 1:]: s.box(*e, -.4, .42, .42, 1.28, 'trim', turn=t, bev=.04); s.box(*e, .88, .54, .54, .12, 'fine', turn=t, bev=.04)
    if a == 37: continue
    with s.at((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 0, t): s.box(0, 0, -.4, L - .4, .3, .46, 'ashlow'); rail(-L / 2 + .2, L / 2 - .2, 0, .06, .78, .34)
with s.at(*AR(40, R), 0, rad(-40)): [s.box(0, .2 + .36 * i, -2.6, 1.5, .38, 2.6 - .24 * (i + 1) + .2, 'trim', bev=.02) for i in range(9)]
for a in (27.5, 52): x, y = AR(a, 16.9); s.lathe(x, y, 0, [(.24, 0), (.36, .3), (.32, .52), (.36, .6), (.28, .6), (0, .52)], 12, 'clay'); s.plant('oleander', x, y, .5, h=1.0, seed=0)

# walls of the olive terraces
for lo, hi in ((86, 172), (18, 68)):
    for n in range(0 if lo < 50 else 1, 5):
        a = lo
        while a < hi:
            r = rim(a) + 4.3 * n + .42; da = math.degrees(1.9 / r); m = a + da / 2; x, y = AR(m, rim(m) + 4.3 * n + .42); a += da
            if terraces(m) < .55 or near(RAMP, x, y)[0] < 4.2 or n == 0 and (36 < m < 44) or lo < 50 and abs(math.hypot(x, y) - 29.6) < 2.4: continue
            z = -1.95 * n + .12 - .7 * (1 - min(1, terraces(m) * 1.15))
            with s.on('mid'): s.box(x, y, z - 2.3, 2.0, .5, 2.3 + .14 * rnd(a), 'terrace', turn=-rad(m), bev=.012)

# ---------------------------------------------------------------- the court and its people's things
for x, y in ((-7.5, 7.9), (7.9, 7.9), (-7.7, -7.9), (7.7, -7.9)): brazier(x, y, 0, 1.0)
for x in (-14.2, -13.4, -12.6, -11.7): jarb(x, 9.75, 0, .95 + .12 * rnd(x), turn=x)
for x in (1.6, 2.5, 3.4, 5.4, 6.3): jarb(x, 9.72, 0, .85 + .2 * rnd(x), 'clay', turn=x)
bench(-10.3, 9.5, 2.2); bench(13.9, 7.2, 2.4, pi / 2); bench(14.0, -7.0, 2.4, pi / 2); bench(4.5, -10.4, 2.4); bench(-4.6, -10.4, 2.4)
awning(12.3, -8.6, 0, 3.4, 2.5, 2.3, 'awnx', turn=pi / 2); s.box(12.2, -8.6, 0, 2.2, 3.0, .03, 'rug'); awning(12.9, 7.2, 0, 2.8, 2.2, 2.4, 'awny', turn=pi / 2); s.box(12.8, 7.2, 0, 1.9, 2.5, .03, 'reedmat')
gardenwall([(14.4, -11.3), (11.6, -11.3), (1.5, -11.3)], .8); gardenwall([(-1.1, -11.3), (-8.0, -11.3)], .8); gardenwall([(-8.1, -11.6), (-8.1, -18.9), (-1.0, -18.9), (-1.0, -11.6)], .85, gaps=()) ; gardenwall([(13.6, -11.6), (13.6, -20.4), (6.0, -21.0)], .8)
s.box(-10.1, -7.6, -.1, 1.0, 3.0, .28, 'trim'); [s.box(-10.1 + a * .42, -7.6, .18, .16, 3.0, .44 + .004 * a, 'trim', bev=.03) for a in (-1, 1)]; [s.box(-10.1, -7.6 + a * 1.42, .18, .68, .16, .43, 'trim', bev=.03) for a in (-1, 1)]; s.water(rect(-10.45, -9.0, -9.75, -6.2), .5, deep='#3f6468', shallow='#6f9a92', wave=.25)   # the watering trough
def press(x, y, turn=0):
    """an olive press: a round stone that rolls in its basin, and a long beam weighted over the baskets"""
    with s.at(x, y, 0, turn):
        s.lathe(-1.2, 0, -.1, [(.85, 0), (.85, .62), (.72, .66), (.68, .52), (0, .52)], 20, 'trim'); bar((-1.2, 0, .4), (-1.2, 0, 1.5), .07)
        with s.at(-.78, 0, .98, 0, 1, 0, pi / 2): s.lathe(0, 0, -.14, [(0, 0), (.44, 0), (.46, .03), (.46, .25), (.44, .28), (0, .28)], 18, 'basalt')
        bar((-2.3, 0, .98), (.5, 0, .98), .05); s.box(1.0, .9, -.1, .5, .5, 1.9, 'ashlow', bev=.05); bar((1.0, .9, 1.35), (1.7, -2.0, 1.0), .11, r1=.08); s.lathe(1.2, .1, -.05, [(.42, 0), (.42, .2), (.36, .22)], 14, 'trim'); [s.lathe(1.2, .1, .14 + .13 * i, [(0, 0), (.3, 0), (.33, .06), (.3, .12), (0, .12)], 12, 'reedmat') for i in range(6)]
        for q in (-1.2, -1.8): bar((1.45 + (q + 1.2) * -.25, q, 1.0), (1.45 + (q + 1.2) * -.25, q, .6), .02, 'hay', 4); s.lathe(1.45 + (q + 1.2) * -.25, q, .2, [(.16, 0), (.2, .1), (.18, .36), (.08, .42), (0, .42)], 9, 'trim')
        jarb(.3, -.9, 0, .8); jarb(.7, -1.3, 0, .7)
press(-12.2, -11.9, .15)
def cart(x, y, turn):
    with s.at(x, y, 0, turn):
        s.box(0, 0, .5, 1.1, 1.9, .1, 'cedary'); [s.box(a * .52, 0, .6, .06, 1.9, .34, 'cedary') for a in (-1, 1)]; s.box(0, .95, .6, 1.1, .06, .34, 'cedarx'); bar((0, -.9, .52), (0, -2.7, .34), .05, 'cedary'); bar((-.5, -2.6, .38), (.5, -2.6, .38), .045, 'cedarx'); bar((-.75, .1, .44), (.75, .1, .44), .05, 'cedarx')
        for a in (-1, 1):
            with s.at(a * .68, .1, .44, 0, 1, 0, pi / 2): s.lathe(0, 0, -.05, [(0, 0), (.42, 0), (.44, .02), (.44, .08), (.42, .1), (0, .1)], 18, 'cedarz'); s.lathe(0, 0, -.11, [(.09, 0), (.09, .22), (0, .22)], 8, 'bronze')
        [heap(-.22 + .44 * (i % 2), -.55 + .5 * (i // 2), .62, .3, .42, 'linen', i) for i in range(4)]; jarb(-.2, .65, .58, .6); jarb(.24, .68, .58, .55)
cart(11.9, 3.7, 1.9); cart(-10.9, -9.4, -2.2)
def rack(x, y, turn):
    """spears and shields at the guardroom"""
    with s.at(x, y, 0, turn):
        for a in (-.9, .9): bar((a, 0, -.1), (a, 0, 1.1), .05)
        bar((-1, 0, 1.0), (1, 0, 1.0), .04, along()); [(bar((-.7 + .28 * i, -.25, 0), (-.7 + .28 * i, .05, 2.0), .02), s.lathe(-.7 + .28 * i, .05, 1.98, [(.02, 0), (.05, .06), (0, .26)], 5, 'bronze')) for i in range(6)]
        for q in (-.55, .1, .7):
            with s.at(q, -.3, .42, 0, 1, pi / 2 - .18): s.lathe(0, 0, 0, [(.38, 0), (.36, .05), (.2, .1), (.08, .11), (.07, .16), (0, .17)], 14, 'bronze', mats=['bronze', 'wine', 'wine', 'bronze', 'bronze'])
rack(14.35, 4.9, -pi / 2); rack(14.35, -3.9, -pi / 2)
# the walled garden: vines on a trellis, a fig, beds of green
for i in range(4):
    for j in range(3): x, y = -7.2 + i * 1.45, -17.9 + j * 1.5; bar((x, y, -.2), (x, y, 1.75), .05); s.plant('vine', x + .1, y + .05, -.03, h=1.5, seed=i + j)
for j in range(3): bar((-7.5, -17.9 + j * 1.5, 1.75), (-2.5, -17.9 + j * 1.5, 1.75), .04, 'cedarx')
for i in range(8): bar((-7.35 + i * .66, -18.2, 1.8), (-7.35 + i * .66, -14.6, 1.8), .025, 'cedary', 4); s.plant('vine', -7.2 + i * .62, -16.4 + 1.3 * sin(i * 2), 1.15, h=1.0, seed=i, tint=(1.05, 1.1, .9))
s.plant('fig', -2.9, -13.3, -.05, h=2.7, seed=1); s.plant('fig', -6.6, -12.6, -.05, h=2.1, seed=2)
for i in range(22): s.plant(['fern', 'grass', 'fern', 'flowers'][i // 6 % 4], -5.9 + (i % 6) * .55, -12.4 - (i // 6) * .45, -.04, h=.34 + .1 * rnd(i), seed=i)
# the almond orchard, in flower, with clay beehives under it
ALM = [(3.4, -13.0), (6.2, -12.8), (9.1, -13.2), (11.9, -12.9), (4.6, -15.3), (7.6, -15.5), (10.6, -15.4), (12.6, -17.0), (3.2, -17.6), (6.1, -17.9), (9.2, -17.8), (11.6, -19.3), (4.6, -19.9), (1.9, -15.4)]
for i, (x, y) in enumerate(ALM): s.plant('almond', x + .3 * rnd(i), y, -.06, h=2.45 + .55 * rnd(i, 2), seed=i, tint=(1.06, .90, .95))
with s.at(8.3, -19.7, 0, pi):
    for j in range(3):
        for i in range(6 - j):
            with s.at(-1.1 + .44 * i + .22 * j, 0, .2 + .38 * j, 0, 1, pi / 2): s.lathe(0, 0, -.5, [(.0, 0), (.06, 0), (.06, .03), (.2, .03), (.2, 1.0), (0, 1.0)], 10, 'clay')
# houses
with s.on('mid'):
    fourroom(-2.2, -19.8, pi, seed=0); fourroom(15.2, -8.2, -pi / 2, seed=1, wash='lime'); fourroom(-23.6, 11.6, 0, seed=2, wash='mudwarm')
    for i, (x, y, w, d, h, t, m, up) in enumerate(((3.9, -21.6, 4.6, 4.5, 2.7, pi, 'lime', True), (10.2, -21.9, 4.8, 4.0, 2.4, pi + .12, 'mudwarm', False), (-9.1, -21.9, 3.3, 3.1, 2.5, pi, 'mud', False), (14.6, -14.5, 3.8, 3.3, 2.6, -pi / 2, 'mud', True), (-23.3, -16.9, 4.4, 4.4, 2.6, 0, 'lime', True), (-28.2, -15.2, 3.4, 3.2, 2.3, .2, 'mud', False), (-27.9, 10.9, 3.7, 3.5, 2.5, 0, 'mud', True), (-20.9, 18.9, 3.9, 3.2, 2.5, 0, 'lime', False))): house(x, y, w, d, h, t, m, i + 3, up)
# the yard between the halls
s.live('chariot', chariot); [s.put('chariot', x, y, height(x, y) + .01, t, 1) for x, y, t in ((-20.6, 1.5, -.5), (-22.8, .9, -.3), (-24.9, 1.6, -.6), (-21.8, -3.3, 2.4))]
heap(-27.6, -3.6, -.06, 1.3, 1.5, seed=1); heap(-26.0, -4.1, -.06, .9, .9, seed=4); heap(-28.2, 2.0, -.06, 1.1, 1.3, seed=3); s.box(-19.6, 2.6, -.1, 2.4, .7, .6, 'trim', bev=.05)

# ---------------------------------------------------------------- what grows
GF, GG = ['grass', 'grass', 'flowers'], ['grass', 'grass', 'grass', 'flowers', 'shrub']
for i, (p, kk, n, w) in enumerate(((((14.4, -11.0), (1.6, -11.05)), GF, 36, .16), (((-1.2, -11.05), (-15, -11.0)), GF, 34, .16), (((1.6, -11.7), (13.3, -11.7)), GG, 40, .4), (((-15.3, 9.95), (-8.3, 9.98)), GF, 16, .1), (((-.2, 9.98), (7.4, 9.98)), GF, 18, .1), (((8, 16.3), (11, 14.2), (14.2, 10.6)), GF, 22, .3), (((14.6, 5.9), (14.6, 10)), GF, 12, .2), (((14.6, -6), (14.6, -10.8)), GF, 14, .2), (((-15, 3.0), (-15, 9.6)), GF, 12, .2), (((-15, -10.8), (-15, -5)), GF, 12, .2), (((-11.0, -3.8), (-10.6, -.8), (-11.0, 2.4)), GF, 9, .3),
    (((-29.5, 2.9), (-16, 2.9)), GF, 26, .25), (((-29.5, -4.5), (-18, -4.5)), GF, 24, .25), (((-8.4, -12), (-8.4, -18.5)), GF, 20, .3), (((1.3, -12), (1.9, -20.5)), GG, 30, .8), (((-.7, -12), (-.7, -18.6)), GF, 20, .25), (((3, -14.2), (13, -14.2)), GF, 44, 1.5), (((3, -18.8), (13, -18.6)), GF, 44, 1.5), (((-17.2, -13), (-17.2, -21.5), (-9, -21.6)), GG, 26, .4), (((14.3, -11.8), (14.3, -20), (11, -21.5)), GG, 26, .5), (((15.2, 6.4), (23, 6.8)), GG, 26, .5), (((-16.2, 10.2), (-17, 25)), GG, 30, .8))): drift(p, kk, n, w, i * 7)
for a0, a1, n, d0, d1 in ((104, 330, 720, .8, 16), (0, 80, 260, .8, 14), (110, 330, 200, -3.9, -3.1), (106, 330, 260, 1.4, 2.6), (86, 172, 260, 3, 18)):
    for i in range(n): a = a0 + (a1 - a0) * rnd(i, a0); r = rim(a) + d0 + (d1 - d0) * rnd(i, 4) ** 1.4; x, y = AR(a, r); near(RAMP, x, y)[0] > 3.2 and s.plant(['grass', 'flowers', 'shrub', 'grass', 'drygrass'][i % 5], x, y, height(x, y) - .05, h=[.45, .45, .8, .5, .45][i % 5] * (.8 + .5 * rnd(i, 5)), seed=i, tint=(.74, .84, .56))
for i in range(330):   # the orchard's floor, thick with grass and flowers after the rain
    x, y = 1.5 + 12 * rnd(i, 41), -20.6 + 9 * rnd(i, 42); abs(x - .8) > .9 and s.plant(['grass', 'flowers', 'grass'][i % 3], x, y, height(x, y) - .03, h=.22 + .22 * rnd(i, 43), seed=i, tint=(.72, .86, .62))
for i in range(74):   # olives on the terraces
    n = i % 4; a = (89 + 82 * rnd(i, 6)) if i < 52 else (21 + 46 * rnd(i, 6)); r = rim(a) + 4.3 * n + 2.7; x, y = AR(a, r)
    if near(RAMP, x, y)[0] < 4.0 or terraces(a) < .5 or i >= 52 and abs(r - 30) < 2.6: continue
    s.plant('olive', x, y, height(x, y) - .08, h=2.2 + .8 * rnd(i, 8), seed=i, tint=(.80, .86, .68))
for i, (a, d) in enumerate(((118, 26), (140, 25), (158, 24), (176, 9), (188, 15), (199, 8), (212, 14), (226, 9), (236, 18), (248, 9), (259, 16), (279, 11), (292, 18), (304, 9), (316, 15), (334, 12), (350, 10), (2, 15), (183, 24), (222, 24), (270, 25), (300, 26), (345, 25))): x, y = AR(a, rim(a) + d); s.plant('oak' if i % 3 else 'almond', x, y, height(x, y) - .15, h=3.4 + 1.2 * rnd(i) if i % 3 else 2.8, seed=i)
for x, y, h in ((16.2, 17.6, 5.4), (17.6, 15.9, 4.6)): s.plant('cypress', x, y, height(x, y) - .1, h=h, seed=0)
s.plant('palm', -16.9, 10.6, -.1, h=5.6, seed=0); s.plant('palm', 16.6, 8.4, -.1, h=5.0, seed=1); s.plant('palm', -17.6, -20.6, -.1, h=4.8, seed=1)

for i in range(150):   # weeds in the cracks of the outer court, thickest at its edges
    x, y = -14.6 + 29 * rnd(i, 31), -10.8 + 20.6 * rnd(i, 32); e = max(abs(x) - 7.6, abs(y) - 7.9)
    if e < .5 or fbm(x * .45, y * .45, 0, 6, 3) < .06 or -8.6 < x < .6 and y > 7.5 or x > 13 and abs(y) < 2 or math.hypot(x - PIT[0], y - PIT[1]) < 3.9: continue
    s.plant('flowers' if i % 5 == 0 else 'grass', x, y, -.02, h=.13 + .14 * rnd(i, 33), seed=i)
# ---------------------------------------------------------------- the valley
def ribbon(L, w): d = np.gradient(L[:, :2], axis=0); d /= np.hypot(*d.T)[:, None]; w = np.broadcast_to(w, len(L))[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1) * w; return [tuple(p) for p in L[:, :2] + n] + [tuple(p) for p in (L[:, :2] - n)[::-1]]
W = np.interp(np.arange(len(STREAM)), [0, 60, 120, len(STREAM)], [2.2, 2.1, 2.6, 4.2]) * (1 + .25 * np.sin(np.arange(len(STREAM)) * .9))
for a, b in ((0, 62), (61, 122), (121, len(STREAM))): s.water(ribbon(STREAM[a:b], W[a:b]), VALLEY + .1, 'river', deep='#1a7d9c', shallow='#63c9c6', wave=.5, flow=(.4, 0))
with s.on('mid', solid=False): toward([(-262, 34, SEA), (-262, -64, SEA), (-840, -360, SEA), (-880, 300, SEA)], (0, 0, 1), 'sea')   # so far off that only its colour tells
with s.on('mid', solid=False):
    for i in range(len(ROAD) - 1): a, b = ROAD[i], ROAD[i + 1]; d = np.array(b) - a; n = np.array((-d[1], d[0])) / np.hypot(*d) * 1.3; toward([(*p, height(*p) + .16) for p in (a + n, a - n, b - n, b + n)], (0, 0, 1), 'roofb')
s.live('cottage', cottage); G0 = [(.50, .60, .27), (.38, .50, .23), (.68, .68, .36), (.56, .60, .36)]
for i in range(150): j = int(rnd(i, 1) * (len(STREAM) - 1)); p = STREAM[j]; x, y = p[0] + (rnd(i, 2) - .5) * 13, p[1] + (rnd(i, 3) - .5) * 13; near(STREAM, x, y)[0] > 3.4 and s.plant('copse', x, y, height(x, y) - .25, h=2.2 + 2.2 * rnd(i, 4), tint=G0[i % 4], seed=i)
for i in range(900):
    a, r = rnd(i, 11) * 360, 62 + 230 * rnd(i, 12) ** .8; x, y = AR(a, r); x0, y0 = round(x / 9) * 9 + (rnd(i, 13) - .5) * 2, y
    if height(x0, y0) > -7 or near(STREAM, x0, y0)[0] < 5 or near(ROAD, x0, y0)[0] < 3 or 250 < a < 286 and r > 250: continue
    s.plant('copse', x0, y0, height(x0, y0) - .25, h=(1.8 + 1.8 * rnd(i, 14)) * (1 + r / 300), tint=G0[i % 4], seed=i)
for i in range(420):   # oak woods on Tabor and on Carmel's flanks, thickest in the ravines
    if i < 170: w = rnd(i, 61) * 6.283; q = .25 + .7 * rnd(i, 62); x, y = 124 + cos(w) * 92 * q, 250 + sin(w) * 80 * q
    else: f = rnd(i, 61); k = -80 + 72 * rnd(i, 62); x, y = 120 - 450 * f, -205 + 45 * f - k
    if fbm(x * .03, y * .03, 0, 4, 2) < -.12: continue
    s.plant('copse', x, y, height(x, y) - .5, h=2.7 + 2.2 * rnd(i, 63), tint=[(.34, .44, .20), (.42, .50, .24), (.29, .40, .19)][i % 3], seed=i)
def spire(m): m.lathe(0, 0, 0, [(.05, 0), (.05, .12), (.15, .2), (.17, .42), (.10, .78), (0, 1)], 6, '#ffffff')
s.live('spire', spire)   # far cypresses, in rows along the field banks and the road
for x, y, dx, dy, n in ((38, 50, 2.3, 1.1, 9), (72, 58, -.9, 2.4, 10), (26, 72, 2.5, -.5, 10), (-34, 62, 2.4, .7, 11), (-70, 40, 1.0, 2.5, 9), (96, 20, -.5, 2.6, 12), (66, -14, 2.4, 1.0, 9), (78, -62, 2.5, .8, 10), (22, -74, 2.6, .3, 10), (-40, -62, 2.3, -1.0, 10), (-78, -18, 1.2, 2.3, 9), (-90, 20, 2.5, .6, 9), (120, 92, 2.6, 1.2, 12), (52, 118, 2.7, -.4, 11), (-20, 128, 2.7, .9, 12)):
    for i in range(n): p, q = x + dx * i, y + dy * i; near(STREAM, p, q)[0] > 4 and near(ROAD, p, q)[0] > 2 and s.put('spire', p, q, height(p, q) - .1, i, 3.4 + 1.6 * rnd(i, x), (.07, .12, .045))
for v, (x, y, n) in enumerate(((52, 64, 9), (128, 120, 12), (-58, 118, 10), (-140, 92, 8), (66, -86, 8), (150, 20, 9), (-96, -40, 7), (40, 190, 9), (-30, -78, 7))):
    for i in range(n): a = i * 2.4; r = 2.4 * i ** .62; p, q = x + cos(a) * r * 1.3, y + sin(a) * r; s.put('cottage', p, q, height(p, q) - .1, rnd(i, v) * .8, 1 + .35 * rnd(i, v + 3), ['#e6d3ab', '#dcc294', '#efe3c8'][i % 3])

# ---------------------------------------------------------------- birds, air, people
s.live('dove', dove)
for i, (x, y, z) in enumerate(((-9.2, 11.05, 8.38), (-8.8, 11.05, 8.38), (-7.9, 11.06, 8.38), (-.4, 11.05, 8.38), (.2, 11.06, 8.38), (3.3, 11.1, 8.5), (3.8, 11.12, 8.5), (-15.0, 6.9, 3.93), (-15.2, 5.9, 3.93), (-15.3, -8.3, 3.93), (-15.4, 8.0, 2.92), (14.9, 3.0, 4.75), (14.95, -3.3, 4.75), (-4.2, 7.6, .0), (-3.5, 7.7, 0), (9.8, 5.3, 0), (10.1, 5.0, 0), (8.0, -6.3, 0), (-9.4, 2.6, 0), (-9.8, 2.9, 0), (8.6, 15.2, 1.02), (12.3, 12.95, 1.02))): s.put('dove', x, y, z, i * 2.3, 1.0, ['#f4efe6', '#c9c4bd', '#e8dcc8', '#a8a4a2'][i % 4])
s.birds(-2, 6, 11, r=13, n=12, size=.26, tone='#26262e', speed=.42); s.birds(16, 34, 22, r=26, n=9, size=1.15, tone='#f2efe8', speed=.12); s.birds(-24, -18, 13, r=12, n=7, size=.24, tone='#26262e', speed=.5)
s.motes(90, '#fff0d0'); s.smoke(-21, 19.5, 2.4, 1.3, 7, '#dcd6ce', .18)
try: import folk
except ImportError: folk = None
if folk:
    folk.add(s); HUES = ['#b8321e', '#e0962c', '#34568c', '#f0e4ca', '#c4472a', '#4a6f9c', '#e6b054', '#7f2a52', '#f0e4ca', '#a83a26', '#5d7a34', '#d08238']; PURE = [lin(h) for h in ('#c4261a', '#26509c', '#e6a41c')]; GUARDS = '#98204f'; who = [0]
    from mathutils.bvhtree import BVHTree
    BT = BVHTree.FromPolygons([Vector(v) for v in s.v], s.f)
    def floor(x, y, z): h = BT.ray_cast(Vector((x, y, z + .45)), Vector((0, 0, -1)), .9)[0]; return z if h is None else h.z   # what is really underfoot
    def put(kind, x, y, tx, ty, z=None, tint=None, k=1.0, sway=.3):   # someone at x y looking toward tx ty
        who[0] += 1; i = who[0]; z = floor(x, y, height(x, y) if z is None else z); s.put(kind, x, y, z, math.atan2(tx - x, y - ty) + (rnd(i) - .5) * .3, k * (.95 + .1 * rnd(i, 2)), tint or (PURE[i // 9 % 3] if i % 9 == 4 else HUES[(i * 5 + int(rnd(i, 3) * 3)) % 12]), sway=sway)
    # the king's men: wine red
    for x, y, tx, ty, z in ((-8.55, 10.75, -8.5, 0, 1.2), (.55, 10.75, .5, 0, 1.2), (14.2, 2.05, 0, 2, 0), (14.2, -2.05, 0, -2, 0), (15.9, 3.6, 0, 3, 4.23), (16.2, -4.2, 0, -6, 4.23), (26.2, 2.6, 40, 0, 7.18), (25.8, -4.6, 40, -12, 7.18), (-13.9, 11.9, -6, -20, 13.68), (-11.7, 14.9, 20, 40, 13.68), (-5.6, 14.5, -5, 0, 1.2), (-2.4, 14.5, -3, 0, 1.2)): put('guard', x, y, tx, ty, z, GUARDS)
    for a, h in ((110, 2.5), (128, 2.5), (163, 1.9), (196, 1.9), (222, 1.9), (252, 2.4), (292, 2.5), (318, 2.5)): 
        for q in range(40):   # a free spot on the walk, clear of towers and steps in the wall
            x, y = AR(a + q * .25, rim(a + q * .25) - 1.75)
            if abs(floor(x, y, h) - h) < .05 and abs(h - floor(x, y, h)) > 1e-6 and not any(BT.ray_cast(Vector((x, y, h + .5)), Vector((cos(w), sin(w), 0)), .35)[0] for w in range(7)): put('guard', x, y, *AR(a + 8, 60 if a % 2 else 20), h, GUARDS); break
    x, y, z = RAMP[13]; put('guard', x + 1.1, y + .3, 60, 0, z, GUARDS); put('guard', x - 1.2, y - .5, 60, -30, z, GUARDS)
    # in the court
    for k, x, y, tx, ty in (('man', 10.0, 1.5, 11, .6), ('man', 10.9, .7, 10, 1.5), ('woman', 9.9, .5, 10.8, 1.2), ('man', -9.4, 6.0, -10.4, 6.5), ('woman', -10.3, 6.5, -9.4, 6.0), ('porter', 8.9, -1.3, 0, 8), ('porter', 12.6, -.4, 0, 0), ('porter', 18.5, .3, 0, 0), ('woman', -9.5, -4.4, 0, -4), ('woman', -9.0, -10.3, -4, -8), ('man', -11.2, -7.9, -10, -7), ('man', 2.6, 8.7, 3.4, 9.7), ('woman', -9.8, 8.7, -12, 9.7), ('porter', -11.2, 8.4, -4, 6), ('man', 12.9, 3.1, 11.9, 3.7), ('man', 10.3, 4.7, 12, 3.7), ('woman', 1.6, -10.6, 2, -14), ('man', .2, -9.6, 0, 0), ('woman', -12.0, 3.7, -14, 0), ('man', -11.3, 3.2, -14, -1), ('man', -11.0, -4.2, -14, -1)): put(k, x, y, tx, ty, .0)
    for x, y, tx, ty in ((12.0, -8.0, 11, -8.5), (11.9, -9.3, 12.8, -8.6), (13.0, -8.4, 12, -8.8), (12.6, 7.7, 11, 7), (13.2, 6.6, 12, 7.2), (-10.9, 9.15, -10, 0), (4.2, -10.05, 4, 0), (-4.4, -10.05, -4, 0), (-18.7, -1.3, -14, -1)): put('seated', x, y, tx, ty, .03)
    for k, x, y, tx, ty, z in (('woman', 4.5, 11.9, 0, -4, 8.0), ('seated', 4.7, 13.7, 5, 10, 8.05), ('seated', 5.6, 14.0, 5, 10, 8.05), ('man', 6.5, 12.4, 30, 30, 8.0), ('woman', -7.6, 11.95, -6, 0, 7.5), ('woman', -6.9, 12.0, -7.4, 4, 7.5), ('man', -1.0, 11.9, 0, 0, 7.5), ('man', -4.1, 13.1, -4, 0, 1.2), ('woman', .4, 12.7, -1, 10, 1.2), ('man', -8.1, 12.8, -6, 10, 1.2), ('man', -5.0, 9.4, -4, 0, .8), ('porter', -2.2, 8.9, -4, 12, .6), ('woman', -1.0, 17.2, 2, 10, 11.3), ('woman', -8.7, 23.4, -5, 30, 6.7), ('man', .9, 23.0, .5, 24, 6.7), ('man', -5.4, 17.6, -4, 30, 1.22)): put(k, x, y, tx, ty, z)
    # the halls: horses at their mangers, grooms, and a team being harnessed
    for i, b in enumerate((0, 2, 3, 5, 6, 7)): x = -15.2 - .95 - 1.5125 * (b + .5); put('horse', x, 4.15, x, -9, .04, ['#8a5a3a', '#b98a5a', '#5a3c2a', '#d9c7a6'][i % 4], .96, .1); i % 2 == 0 and put('horse', x - 1.5, 8.24, x - 9, 8.24, .04, ['#6a4630', '#c9a070'][i // 2 % 2], .96, .1)
    for i, b in enumerate((0, 1, 3, 4, 6, 7)): x = -15.2 - .95 - 1.5125 * (b + .5); put('horse', x, -5.75, x, 9, .04, ['#a8754a', '#4a3226', '#c9a882', '#8a5a3a'][i % 4], .96, .1); i % 2 and put('horse', x + .4, -9.84, x + 9, -9.84, .04, ['#8a5a3a', '#d9c7a6'][i // 2 % 2], .96, .1)
    for k, x, y, tx, ty, h in (('horse', -19.4, -.55, -18, -3, '#b98a5a'), ('horse', -20.4, -.2, -19, -3, '#5a3c2a'), ('man', -19.0, -1.6, -19.6, -.5, None), ('herder', -23.4, -1.8, -22, -3, None), ('man', -26.2, -2.4, -27.6, -3.6, None), ('porter', -25.0, -.6, -15, -1, None), ('horse', -26.8, .5, -20, .4, '#8a5a3a'), ('man', -25.5, .7, -26.8, .5, None)): put(k, x, y, tx, ty, None, h)
    for k, x, y, tx, ty, h in (('donkey', 11.3, -3.3, 9, -6, '#a3948a'), ('donkey', 12.5, -4.1, 10, -7, '#8d7d70'), ('donkey', 9.6, 10.8, 12, 9, '#9a8a7c'), ('pack_camel', 10.4, 12.9, 13, 10, '#cda26c'), ('man', 11.4, 11.6, 10, 12.6, None), ('herder', 10.8, -2.5, 11, -3.3, None), ('goat', -18.8, -11.7, -20, -12, '#3a2c26'), ('goat', -17.9, -12.2, -19, -12.6, '#d9c7a6'), ('goat', -17.3, -11.6, -16, -12, '#6b4a34'), ('herder', -18.2, -13.1, -18, -12, None)): put(k, x, y, tx, ty, None if k in ('goat', 'herder') and x < 0 else 0, h)
    # water carriers, the garden, the orchard, the houses
    for k, x, y, tx, ty in (('woman', -11.2, -12.7, -12, -14), ('woman', -14.4, -12.7, -14.6, -14.2), ('porter', -8.9, -12.9, -9, -9), ('man', -12.9, -11.0, -12.9, -11.9), ('man', -4.0, -12.6, -5, -13), ('woman', -5.2, -14.0, -5, -13), ('man', -1.7, -16.0, -3, -16), ('woman', 5.3, -13.9, 6.2, -12.8), ('woman', 9.9, -14.2, 9.1, -13.2), ('man', 8.9, -18.9, 8.3, -19.7), ('seated', 6.9, -16.8, 8, -14), ('seated', 7.7, -17.1, 7, -15), ('woman', .4, -15.3, 0, -8), ('man', .2, -19.4, 0, -12), ('woman', -4.6, -22.0, -4.5, -21.5), ('seated', -4.4, -23.0, -4.5, -24), ('man', 17.6, -11.4, 16, -11), ('woman', 16.3, -10.2, 17, -10.9), ('herder', 14.2, -13.6, 14, -10), ('man', 16.8, 8.9, 14, 8), ('woman', -21.4, 12.8, -20.5, 13.3), ('man', -18.0, 10.6, -14, 10)): put(k, x, y, tx, ty)
    for k, x, y, tx, ty, z in (('woman', 3.1, -22.9, 0, -10, 2.37), ('man', -22.3, -14.6, -10, -10, 2.27)): put(k, x, y, tx, ty, z)
    for k, x, y, tx, ty, z in (('woman', -3.9, 28.3, -3.3, 27.5, 0), ('woman', -1.2, 27.3, -.9, 26.6, 0), ('man', -9.6, 27.9, -10.6, 27, 0), ('porter', -7.6, 28.4, -7, 26, 0), ('seated', .6, 27.9, -2, 28, .0), ('woman', -12.9, 24.1, -12.9, 23.2, 6.68), ('man', -13.2, 20.5, -14, 21.3, 8.38)): put(k, x, y, tx, ty, z)
    # down the walls of the shaft
    for n in (4, 9, 15): t = n // 10 + 1; i = n % 10; h = SHAFT[2]; lx, ly = h - 1.02 - i * .4622, h - .5; c, d = cos(t * pi / 2), sin(t * pi / 2); x, y = SHAFT[0] + lx * c - ly * d, SHAFT[1] + lx * d + ly * c; put('porter' if n == 9 else 'woman', x, y, x + c * 3, y + d * 3, -.25 * n - .12)
    # up the ramp, the road, the slopes
    for i, k, o in ((7, 'porter', .6), (9, 'donkey', -.3), (10, 'man', .6), (18, 'pack_camel', -.2), (20, 'pack_camel', .2), (21, 'herder', -1.0), (25, 'donkey', .2), (26, 'woman', .9), (29, 'donkey', 0), (30, 'man', .8), (36, 'pack_camel', 0), (38, 'pack_camel', .2)): p, q = RAMP[i], RAMP[i - 1]; n = np.array((-(q - p)[1], (q - p)[0])) / np.hypot(*(q - p)[:2]); put(k, p[0] + n[0] * o, p[1] + n[1] * o, q[0] + n[0] * o, q[1] + n[1] * o, p[2] + .02, {'donkey': '#9a8a7c', 'pack_camel': '#cda26c'}.get(k))
    for i in range(26): a = (190 + 36 * rnd(i, 51)) if i < 15 else (352 + 20 * rnd(i, 51)) % 360; r = rim(a) + 7 + 7 * rnd(i, 52); x, y = AR(a, r); put('sheep' if i % 4 else 'goat', x, y, x + rnd(i, 53) - .5, y + rnd(i, 54) - .5, height(x, y), ['#efe6d2', '#e2d4b8', '#d9c7a6'][i % 3], .95, 0)
    for a, d in ((208, 15), (3, 15), (120, 8), (143, 12), (48, 6)): x, y = AR(a, rim(a) + d); put('herder' if d == 15 else 'woman', x, y, 0, 0)
    # goods
    for k, x, y, z, n in (('sack', 13.5, 8.2, .03, 3), ('basket', 12.2, 6.3, .03, 3), ('basket', 12.9, -9.8, .03, 3), ('jar', 11.2, -7.6, .03, 2), ('sack', 12.3, 2.3, 0, 3), ('bigjar', -15.0 + .5, 9.0, 0, 1), ('bigjar', 7.0, 9.6, 0, 1), ('sack', -11.9, -4.6, 0, 4), ('basket', 6.5, -16.3, -.02, 2), ('jar', -10.0, -12.6, 0, 3), ('bigjar', -15.6, 2.6, 0, 2), ('basket', -2.9, 9.55 - 1.9, 0, 0)):
        for i in range(n): s.put(k, x + .42 * (i % 2) - .1, y - .4 * (i // 2) - .1 * (i % 2), z, i * 1.7 + x, .95 + .1 * rnd(i, 9), {'sack': '#d6c297', 'basket': '#c69c58', 'jar': '#b8693f', 'bigjar': '#b06a42'}[k])
for i in range(len(PUDDLES)): s.water(shore(i, 1.07), -.0205, 'pool', deep='#55604f', shallow='#8d8a72', wave=.15)

s.view('The palace', (-3.2, 9, 3.2), .30, .16, 21); s.view('The valley', (6.5, 12, 1.5), -.42, .17, 21); s.view('Through the gate', (12, 0, 1.6), -1.25, .2, 19); s.view('The stables and the grain pit', (-12, 0, .6), 1.15, .30, 18)
s.view('Almond blossom', (2, -7, .8), 2.75, .24, 17); s.view('The way down to the water', (-12.2, -16.6, -1.6), 2.42, .86, 13.5); s.view('From the palace stair', (-1, -2, .8), 3.393, .172, 12.2); s.view('The mound', (0, 0, 2), .95, .30, 46)
def cull():
    """leave out every face that lies inside something solid, so that the pictures are spent on what can be seen"""
    from mathutils.bvhtree import BVHTree
    V = [Vector(v) for v in s.v]; tree = BVHTree.FromPolygons(V, s.f); keep = []; D = [(math.sqrt(1 - z * z) * cos(i * 2.4), math.sqrt(1 - z * z) * sin(i * 2.4), z) for i, z in enumerate(np.linspace(.97, .08, 15))]
    for i, f in enumerate(s.f):
        P = [V[j] for j in f]; n = Vector((0, 0, 0))
        for a in range(1, len(P) - 1): n += (P[a] - P[0]).cross(P[a + 1] - P[0])
        if n.length < 1e-9: continue
        area = n.length / 2; n.normalize(); t = n.cross(Vector((0, 0, 1)) if abs(n.z) < .9 else Vector((1, 0, 0))).normalized(); u = n.cross(t); mid = sum(P, Vector((0, 0, 0))) / len(P); W = [mid] + [mid.lerp(p, .9) for p in P] + [mid.lerp(p.lerp(P[(k + 1) % len(P)], .5), .88) for k, p in enumerate(P)]
        for k in range(min(40, int(area * 2.5))): a, b = rnd(k, i), rnd(k, i + .5); q = int(rnd(k, i + .3) * (len(P) - 2)) + 1; a, b = (1 - a, 1 - b) if a + b > 1 else (a, b); W.append(P[0] + (P[q] - P[0]) * a + (P[q + 1] - P[0]) * b)
        def seen():
            for w in W:
                o = w + n * .012
                for x, y, z in D:
                    d = t * x + u * y + n * z; h, m, _, _ = tree.ray_cast(o, d)
                    if h is None or m.dot(d) < 0: return True
            return False
        if seen(): keep.append(i)
    print(f'{len(s.f) - len(keep)} hidden faces left out of {len(s.f)}', flush=True)
    for k in ('f', 'uv', 'm', 'sheet', 'g', 'so', 'tints'): setattr(s, k, [getattr(s, k)[i] for i in keep])
FINE = dict(sea=.008, dark=.2, flame=.3, roof=.55, roofb=.5, reedmat=.5, chalk=.5, cedarx=.72, cedary=.62, cedarz=.85, cobble=.7, rubble=.75, hay=.5, wallout=.9, terrace=.8, limein=.7, mud=.85, ashlar=1.35, ashlow=1.25, fine=1.3, trim=1.0, wine=.7, flags=.9)
def weigh():
    """before the pieces of a picture are laid out: what is fine and near the court gets more of it, dull and hidden things less"""
    from bpy_extras.mesh_utils import mesh_linked_uv_islands
    o = bpy.context.object; bpy.ops.object.mode_set(mode='OBJECT'); me = o.data
    if o.name in ('near', 'mid'):
        names = [m.name for m in me.materials]; u = me.uv_layers['bake'].data; a = np.empty(len(u) * 2, 'f'); u.foreach_get('uv', a); a = a.reshape(-1, 2)
        for isl in mesh_linked_uv_islands(me):
            A = W = 0
            for i in isl:
                f = me.polygons[i]; c, n = f.center, f.normal; w = FINE.get(names[f.material_index], .9); court = (-c.x * n.x - c.y * n.y) / (math.hypot(c.x, c.y) + 1e-6)   # 1 when it looks at the court
                w *= 1.0 + .30 * max(0, court) - .25 * max(0, -court); w *= .62 if c.y > 15.3 and c.z < 13 and n.y > -.5 and c.x < 7 and False or c.z < -2.5 and math.hypot(c.x - SHAFT[0], c.y - SHAFT[1]) > 5 else 1; W += w * f.area; A += f.area
            k = [l for i in isl for l in me.polygons[i].loop_indices]; a[k] *= W / max(A, 1e-9)
        u.foreach_set('uv', a.ravel())
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT')
class Through:   # stands in for a part of bpy, with one thing done first
    def __init__(s, real, **own): s.__dict__.update(own, real=real)
    def __getattr__(s, k): return getattr(s.real, k)
def pack(**k): weigh(); return bpy.ops.uv.pack_islands(**k)
place.bpy = Through(bpy, ops=Through(bpy.ops, uv=Through(bpy.ops.uv, pack_islands=pack)))
cull(); s.finish()
