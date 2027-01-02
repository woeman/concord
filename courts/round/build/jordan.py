"""JORDAN: the royal court of the Moabites at Dhiban, about 850 BC, on the lip of the Arnon gorge. Gorge ahead and to the left, the salt sea beyond it;
the king's house to the right; the walled town, fields and the King's Highway behind the player. See GUIDE.md.
The gorge is its own long sheet of ground (`Gorge`), laid out by hand in a picture of its own called 'gorge': land rings are too coarse for upright cliffs."""
import place
from place import *
import random
place.SHEETS['gorge'] = 4096

class Laid(str):
    """the name of a picture whose objects bring their own layout: place.py unwraps everything that is != 'land'"""
    def __ne__(s, o): return False if o == 'land' else str.__ne__(s, o)
    __hash__ = str.__hash__; __eq__ = str.__eq__
GORGE = Laid('gorge')

def sm(a, b, x): t = (x - a) / (b - a); t = 0 if t < 0 else 1 if t > 1 else t; return t * t * (3 - 2 * t)
def mixc(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))

class Dhiban(Place):
    VAR = dict(vine=2, palm=2, fig=1, oak=2, olive=2, acacia=2, reed=1, oleander=2, shrub=2, grass=2, drygrass=1, flowers=1, wheat=2)
    def plant(s, kind, x, y, z=0, h=None, turn=None, tint=(1, 1, 1), lean=0, seed=None): super().plant(kind, x, y, z, h, turn, tint, lean, int(rnd(x * 5.1, y * 3.3) * s.VAR.get(kind, 1)) if seed is None else seed)
    def _objects(s):
        super()._objects(); s.ob[GORGE] = s.gorge.objects(s)

s = Dhiban('jordan', sun=(-.62, .52, .58), sunlight=('#ffe2b8', 3.1), sky=dict(top='#2a72d2', low='#cfe3f0', ground='#a07a58', light=.95, cloud=.22, cloudColour='#fff4e4'),
    haze=dict(near=180, far=900, colour='#f1d9bb', high='#a4b2d6', most=.66), exposure=1.0)

# ------------------------------------------------------------------ surfaces
CREAM, OCHRE, LOWRED, WHEAT, GREEN, ROSE, ROSE2, BASALT, RED, GOLD = '#e3cda0', '#c79f6e', '#b3623f', '#dcbb66', '#9da552', '#bd6c50', '#8f4634', '#4a4544', '#a8322a', '#c9a566'
DARK = '#241a14'
def gorge_rock():
    """level beds seen on every cliff at the same height; slopes of fallen stone and dust between them; green by the water"""
    g = mats.G('gorge', 'rock'); w = (g.noise(.035, 4) - .5) * 3.0 + (g.noise(.5, 4, .6) - .5) * .9; z = g.z + w; f = (z + 64) / 84
    beds = [(-64, '#7c4030'), (-55, '#98492f'), (-50, '#873a28'), (-46, '#b3573a'), (-43.5, '#94462f'), (-40.5, '#c07a4c'), (-38.5, '#a04a30'), (-35, '#bd6a46'), (-31, '#cf9a66'), (-29, '#a84e33'), (-26.5, '#c98a58'), (-24, '#a6533a'), (-21.5, '#d0a06a'), (-18.5, '#dcb982'), (-17, '#b8764a'), (-15.5, '#dcbc88'), (-13, '#c08c58'), (-11, '#e0c594'), (-8.6, '#c4935e'), (-7.4, '#a95f40'), (-6.2, '#e2c996'), (-4.4, '#b8804f'), (-3.2, '#dfc592'), (-1, '#c79a66'), (1.2, '#e3cda0'), (3.2, '#b67448'), (4.6, '#dcbc88'), (6.6, '#c89a66'), (8, '#e3cda0'), (12, '#dcc598')]
    c = g.ramp(f, [(min(1, max(0, (a + 64) / 84)), q) for a, q in beds]); stripe = g.noise(1.0, 5, .72, stretch=(.03, .03, 1.25)); thin = g.noise(1.0, 3, .6, stretch=(.05, .05, 4.2)); c = g.times(c, .34 + stripe * 1.10); c = g.times(c, .66 + thin * .60)
    wall = g.up.step(.78, .5); streak = g.noise(1.0, 5, .65, stretch=(.55, .55, .035)).step(.50, .72) * wall; c = g.mix(streak * .42, c, '#6e4030'); pale = g.noise(1.0, 4, .6, stretch=(.33, .33, .05)).step(.56, .74) * wall; c = g.mix(pale * .18, c, '#f0dfbd')
    cw = g.noise(.6, 4) * 2.2; cr = g.cells(.5, g.vec(g.x + cw, g.y + cw, g.z * .10 + cw * .3), 'DISTANCE_TO_EDGE')[0].step(.035, .0) * wall * g.noise(.3, 3).step(.45, .6); c = g.mix(cr * .28, c, '#4c2c22')
    mid = g.noise(.7, 6, .68); c = g.times(c, .80 + mid * .40)
    dust = g.mix(z.step(-46, -14), '#b9835e', '#d6bb8c'); dust = g.mix(g.noise(.16, 5, .6).step(.42, .62) * .55, dust, '#a9a268'); e, r = g.cells(1.9); dust = g.times(dust, .84 + g.noise(2.2, 5, .7) * .34); dust = g.mix(e.step(.34, .22) * (r < .30) * .7, dust, '#e6d3ab'); sc = g.noise(2.0, 3).step(.60, .66) * g.noise(.3, 4).step(.42, .6); dust = g.mix(sc * .55, dust, '#77753f')
    c = g.mix(1 - wall, c, dust); c = g.mix((1 - g.crevice(1.6, 5)).step(.25, .9) * .45, c, '#5a3426')
    tb = g.split(g.tint)[2]; c = g.mix((tb * -1 + .97).step(0, .45), c, g.mix(g.noise(.35, 5, .7).step(.4, .62), '#b3bd7e', '#76894a')); shore = (g.x + g.noise(.05, 4) * 30).step(-98, -112) * g.z.step(-58.0, -59.6); c = g.mix(shore * g.noise(.12, 5, .6).step(.30, .5), c, '#f3ecdf')
    return g.done(c, stripe * 1.4 + thin * .5 + mid * .8 - cr * 1.5, .9, .28)
def soil():
    """the tableland: pale earth, stubble, turf. The land's tint does the fields"""
    return mats.earth('soil', '#d3b07a', '#a98658', grass='#a3a65a', grow=.5, pebbles=.5, stone='#ddcba4')
def basalt(): g = mats.G('basalt', 'plaster'); return g.done(g.times(g.mix(g.noise(2, 5).step(.35, .7), BASALT, '#35312f'), .85 + g.noise(22, 4, .7) * .4), g.noise(18, 4), .12, .01)
def salt_sea():
    g = mats.G('sea', 'metal'); d = (g.x * -1 - 104 + (g.noise(.02, 4) - .5) * 46 + (g.y * .010).sin() * 7) / 240; c = g.ramp(d, [(0, '#f6efe2'), (.022, '#efe9dc'), (.036, '#c4efe0'), (.07, '#83e0d0'), (.16, '#3fc4c4'), (.32, '#16a0b4'), (.55, '#087a9c'), (.8, '#06658a'), (1, '#0b6286')])
    r = g.noise(1, 4, .6, stretch=(.05, .012, 1)); c = g.times(c, .80 + r * .42); return g.done(g.mix(g.noise(1, 3, .5, stretch=(.016, .006, 1)).step(.55, .72) * .30, c, '#a9dcd6'))
def violet_hills():
    g = mats.G('violet', 'rock'); c = g.ramp((g.z + (g.noise(.03, 4) - .5) * 16 + 62) / 110, [(0, '#e6c8a4'), (.08, '#cb9a7c'), (.25, '#b98874'), (.34, '#d2a88c'), (.42, '#ab8080'), (.65, '#a48488'), (.74, '#c09c96'), (1, '#ae98a0')]); return g.done(g.times(g.mix(.45, c, '#7d5f78'), .30 + g.noise(.09, 7, .68) * .95), g.noise(.1, 6), .8, 2)
s.mat.update(gorge=gorge_rock(), sea=salt_sea(), violet=violet_hills(), soil=soil(), basalt=basalt(),
    ash=mats.stone('ash', '#e3cda0', blocks=(1.15, .56), vary=.26, stain=.45), fine=mats.stone('fine', '#ecdab4', blocks=(1.5, .7), vary=.12, stain=.3, gap=.014, footh=.3), plain=mats.stone('plain', '#ecdab4', blocks=None, stain=.25, foot=None),
    rough=mats.stone('rough', '#cfb384', blocks=(.62, .33), gap=.05, vary=.5, stain=.6, bump=.9), field=mats.stone('field', '#c9ad80', blocks=None, stain=.5, bump=.8, foot=None, lichen='#9a9466'),
    lime=mats.plaster('lime', '#ecdcba', chips='#c29a6c'), mud=mats.plaster('mud', '#c99d68', vary=.24, chips='#a5794c'), pale=mats.plaster('pale', '#dcbf90', vary=.2, chips='#b98a5c'), roofmud=mats.earth('roofmud', '#cfae7c', '#a98557', pebbles=.1, grain='plaster'),
    floor=mats.paving('floor', '#dcc59a', size=(1.5, 1.0), vary=.22, dusty=.35), flags=mats.paving('flags', '#cdb284', size=(.95, .95), wild=True, dusty=.5), trod=mats.earth('trod', '#d6b683', '#b38f60', pebbles=.3),
    beam=mats.wood('beam', '#8f6a42', along='x'), beamy=mats.wood('beamy', '#8f6a42', along='y'), post=mats.wood('post', '#86623e', along='z'), cedar=mats.wood('cedar', '#9a5f38', along='z'),
    red=mats.cloth('red', [RED, RED, RED, GOLD], each=.34, along='y'), madder=mats.cloth('madder', [RED]), goat=mats.cloth('goat', ['#2e2622', '#3a302a', '#2a2220'], each=.5, along='u'), cream=mats.cloth('cream', ['#eadcc0']), indigo=mats.cloth('indigo', ['#34506e', '#34506e', '#d8c49a'], each=.4, along='x'),
    bronze=mats.plain('bronze', '#9a6f3c', 'metal', .35), iron=mats.plain('iron', '#5a4c40', 'metal', .3), gold=mats.plain('gold', '#cfa253', 'metal', .2), coal=mats.plain('coal', '#2a1d16', 'earth', .5), straw=mats.plain('straw', '#dcbb66', 'grass', .4), clay=mats.plain('clay', '#b9744a', 'plaster', .25), ash2=mats.plain('ash2', '#8d8478', 'earth', .4))
DUSTY = dict(goat=1)

# ------------------------------------------------------------------ the lie of the land
# stations down the gorge from the salt sea (left) to the far right: a point on this rim, a point on the other, and how far apart to place the cuts
CUT = [((-200, -340), (-250, 390), 9), ((-172, -225), (-205, 300), 7), ((-142, -135), (-172, 232), 5), ((-108, -78), (-146, 190), 3.2), ((-68, -47), (-122, 168), 2.0), ((-40, -31), (-106, 158), 1.5), ((-25.5, -20), (-94, 151), 1.1), ((-22.5, -9.5), (-84, 147), .9), ((-17.5, -2.8), (-74, 143), .85), ((-11.4, .6), (-64, 139), .85), ((-10.2, 5.3), (-52, 136), .85), ((-9.9, 9.6), (-38, 133), .9), ((-3.0, 10.2), (-22, 131), .95), ((6, 10.8), (-4, 130), 1.0), ((14, 14.4), (14, 130), 1.1), ((24, 16.2), (32, 131), 1.3), ((40, 20), (54, 133), 1.7), ((66, 28), (82, 136), 2.2), ((108, 42), (122, 140), 3.4), ((170, 60), (182, 146), 5), ((270, 84), (280, 154), 8), ((415, 112), (415, 165), 10)]
TOWN = (9.0, -52.0)
def court_dist(x, y):
    """how far outside the paved court and palace yard a point lies"""
    dx = max(-8.3 - x, x - 31, 0); top = 8.3 if x < 9.6 else 12.6; dy = max(y - top, -11 - y, 0); return math.hypot(dx, dy)
def dist_line(P, x, y):
    b = 1e9
    for (x0, y0), (x1, y1) in zip(P, P[1:]): dx, dy = x1 - x0, y1 - y0; t = max(0, min(1, ((x - x0) * dx + (y - y0) * dy) / (dx * dx + dy * dy))); b = min(b, math.hypot(x0 + dx * t - x, y0 + dy * t - y))
    return b
FAR = [c[1] for c in CUT]
def table(x, y):
    """the tableland before any gorge is cut"""
    r = math.hypot(x, y); n = fbm(x * .018, y * .018, 0, 3); h = -.10 - .30 * sm(9, 14, r)
    h += sm(24, 90, r) * (1.1 + 4.2 * n) + .22 * fbm(x * .16, y * .16, 0, 8) * sm(11, 24, r)
    h += sm(70, 118, y) * (9 + 7 * fbm(x * .011 + 4, y * .011, 0, 5))                                # the far side stands higher
    back = sm(140, 400, r); ridge = 1 - abs(fbm(x * .0065 + 9, y * .0065, 0, 7, 5)) * 2.2; h += back * (8 + 26 * max(0, ridge) * (sm(16, 75, dist_line(FAR, x, y)) if y > 60 else 1)) * (1 if y < 60 else 1.15)
    d = math.hypot((x - TOWN[0]) / 31, (y - TOWN[1]) / 25); h += 1.5 * sm(1.15, .7, d)
    if y > 5 or x < -5: k = sm(4.2, .6, court_dist(x, y)) * sm(7.2, 8.8, max(y if x < 9.6 else y - 3.8, -x * sm(-2.6, 2.6, y))); h -= 2.9 * k   # the rock falls away round the terrace
    h -= .30 * sm(-8.7, -9.5, y) * sm(-13.5, -10.8, y) * sm(-9.6, -8.6, x) * sm(15.5, 13.5, x)   # clear of the two long steps
    b = math.hypot((x + 15.3) / 7.2, (y + 10) / 6.6); h += .55 * sm(1.25, .8, b) * sm(-7.6, -9.4, x)    # the high place is a boss of living rock
    return h
class Gorge:
    N = [(.18, -3.9, 1), (.55, -4.1, 0), (.20, -5.9, 1), (.85, -6.2, 0), (.22, -7.6, 1), (.3, -7.7, 0), (.22, -9.4, 1), 4.6, -12.6, (.2, -14.6, 1), (.7, -14.9, 0), (.22, -17.6, 1), (3.6, -18.5, 0), 4.6, -22.4, (.22, -24.6, 1), (.7, -24.9, 0), (.22, -27.2, 1), (.7, -27.5, 0), (.25, -31, 1), (3.8, -32, 0), 5.4, -37.2, (.25, -39.8, 1), (.8, -40.1, 0), (.25, -43, 1), (.7, -43.3, 0), (.3, -47.2, 1), 9.0, -55.4, (4, -57.8, 0)]
    F = [(.18, 8.4, 1), (.7, 8.1, 0), (.2, 6.4, 1), (.9, 6.0, 0), (.25, 3.6, 1), 7.0, -1.6, (.2, -3.2, 1), (.9, -3.5, 0), (.2, -5.6, 1), (1.0, -5.9, 0), (.25, -9.2, 1), (2.6, -9.9, 0), 9.0, -17.0, (.22, -19.2, 1), (.9, -19.5, 0), (.25, -23.2, 1), (3.0, -24, 0), 8.6, -31, (.22, -33.4, 1), (1.0, -33.7, 0), (.22, -36.4, 1), (.9, -36.7, 0), (.3, -40.6, 1), 7.0, -45, (.3, -49, 1), 11.0, -56.0, (5, -57.8, 0)]
    def __init__(g):
        g.rows(); g.stations(); g.build()
    def rows(g):
        def open_(L):
            o = []; i = 0; z = None
            while i < len(L):
                if isinstance(L[i], tuple): o.append(L[i]); i += 1
                else:
                    w, z1 = L[i], L[i + 1]; z0 = o[-1][1]; n = 4 if w > 7 else 3
                    for k in range(1, n + 1): t = k / n; o.append((w / n, z0 + (z1 - z0) * (1 - (1 - t) ** 1.35), 2))   # fallen stone: steep above, easing out
                    i += 2
            return o
        g.N, g.F = open_(g.N), open_(g.F)
    def stations(g):
        A = [c[0] for c in CUT]; B = [c[1] for c in CUT]; g.A, g.B = [], []
        cr = lambda P, i, t: tuple(.5 * (2 * q + (r_ - p) * t + (2 * p - 5 * q + 4 * r_ - u) * t * t + (3 * q - p - 3 * r_ + u) * t ** 3) for p, q, r_, u in zip(P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]))
        for i in range(len(CUT) - 1):
            L = max(math.dist(A[i], A[i + 1]), .9 * math.dist(B[i], B[i + 1])); n = max(2, round(L / ((CUT[i][2] + CUT[i + 1][2]) / 2)))
            for k in range(n): g.A.append(cr(A, i, k / n)); g.B.append(cr(B, i, k / n))
        g.A.append(A[-1]); g.B.append(B[-1]); g.n = len(g.A)
    def build(g):
        gully = lambda q, f, sd: math.exp(-abs(noise3(q * f, 3.3, 0, sd)) * 7); P, T, C = [], [], []; sa = sb = 0; g.river = []; g.rim_a, g.rim_b = [], []
        LIP = 5
        for i in range(g.n):
            a, b = Vector(g.A[i]), Vector(g.B[i])
            if i: sa += (a - Vector(g.A[i - 1])).length; sb += (b - Vector(g.B[i - 1])).length
            L = (b - a).length; u = (b - a) / L; near = a.length; m = sm(25, 55, near)
            ga = (7.5 * gully(sa, .045, 1) + 2.2 * gully(sa, .16, 2)) * m; gb = 20 * gully(sb, .019, 3) + 7 * max(0, noise3(sb * .022, 7, 0, 6)) + 5.5 * gully(sb, .07, 4) + 1.5 * gully(sb, .24, 5)
            def out(R, sg):   # square to the smooth line of the rim, away from the drop
                p, q = Vector(R[max(0, i - 4)]), Vector(R[min(g.n - 1, i + 4)]); d = (q - p).normalized(); v = Vector((-d.y, d.x)) * sg; return v if v.dot(u * sg) > .25 else (u * sg + v).normalized()
            na, nb = (out(g.A, -1) if near > 24 else -u), out(g.B, 1)
            def side(rows, q, gl, sd, fine):
                o = []; done_ = 0; w = -gl; slopes = sum(r[0] for r in rows if r[2] == 2); alc = 1.8 * noise3(q * .06, sd, 1.1)
                for j, (dw, z, kind) in enumerate(rows):
                    band = noise3(q * .035, j * .31, 0, sd); k = 1 + (.9 * band if kind != 1 else .6 * band)
                    if kind == 2: done_ += dw; w += dw * max(.35, k) + gl * .95 * (min(1, (done_ / slopes) * 1.9) - min(1, ((done_ - dw) / slopes) * 1.9))
                    else: w += dw * max(.25, k)
                    o.append([w, z + .55 * noise3(q * .05, z * .1, 0, sd + 3) + (.0 if kind != 2 else .5 * noise3(q * .3, j, 0, sd)), kind])
                # flutes: each band of cliff bites in and out on its own
                band = 0
                for j, r in enumerate(o):
                    if r[2] == 2 and (j == 0 or o[j - 1][2] != 2): band += 1
                    f = (.75 * noise3(q * .17, band * 3.7, 0, sd + 9) + .5 * abs(noise3(q * .42, band * 1.9, 0, sd + 4)) - .3) * fine; r[0] += f * (1 if r[2] != 2 else .4)
                for j in range(1, len(o)): o[j][0] = max(o[j][0], o[j - 1][0] + .03)
                return o
            wa, wb = side(g.N, sa, ga, 11, .8 + .45 * m), side(g.F, sb, gb, 23, 1.25); spare = L - wa[-1][0] - wb[-1][0]
            if spare < 13: k = (L - 13) / (wa[-1][0] + wb[-1][0]); [r.__setitem__(0, r[0] * k) for r in wa + wb]; spare = 13
            pa = lambda w: a + u * w; pb = lambda w: b - u * w; row = []; tint = []; cls = []
            def put(p, z, c, t=(1, 1, 1)): row.append((p.x, p.y, z)); cls.append(c); tint.append(t)
            ra = pa(-ga); rz = table(*ra); g.rim_a.append(tuple(ra)); lip = min(5, .5 + near * .2) + near * .035 if near < 24 and a.y > 2 else 5 + near * .035; turf = mixc((1, 1, 1), (.98, 1.0, .82), .5)
            for k in range(LIP): t = 1 - k / LIP; p = pa(-ga) + na * lip * t; put(p, min(table(*p), -1.2 if court_dist(*p) < .6 else 99) - (.45 + near * .018 if k == 0 else 0) + (.10 if k else 0) + .10 * sin(t * 3), 3, landtint(*p, 0))
            put(ra, rz - .05, 3, landtint(*ra, 0))
            for j, (w, z, c) in enumerate(wa): put(pa(w), min(z, rz - .25 - .05 * j), c)
            # the bed of the gorge, and the river, or the floor of the sea
            w0, w1 = wa[-1][0], L - wb[-1][0]; cx = pa((w0 + w1) / 2).x; seen = sm(-24, -40, cx) * sm(-98, -74, cx); mid = w0 + (w1 - w0) * (.5 + .40 * seen + .55 * noise3(sb * .03, 2.2) * (1 if spare > 14 else .2) * (1 - seen)); rw = 1 + 1.3 * seen; mid = min(w1 - 3.6 * rw, max(w0 + 3.6 * rw, mid)); c_ = pa(mid); sea = lambda p: -57.9 - 7.5 * sm(-112, -168, p.x + 5 * noise3(p.y * .03, 1))
            fl = [w0 + (mid - 3.2 * rw - w0) * t for t in (.33, .66, 1)] + [mid - 2.0 * rw, mid - 1.3 * rw, mid + 1.3 * rw, mid + 2.0 * rw] + [mid + 3.2 * rw + (w1 - mid - 3.2 * rw) * t for t in (0, .33, .66)]
            for w in fl: p = pa(w); off = abs(w - mid) / rw; z = sea(p) + (.5 * fbm(p.x * .08, p.y * .08, 0, 2) if off > 3.3 else 0) - 3.4 * sm(2.05, 1.3, off); gr = sm(13, 3, off) * sm(-128, -116, p.x); salt = sm(-61.8, -60.2, z) * sm(-118, -126, p.x); put(p, z, 4, mixc((1, 1, 1), (.72, .90, .48), gr))
            for w, z, c in wb[::-1]: put(pb(w), z if c != 2 and z > -50 else z, c)
            rb = pb(-gb); rz2 = max(9.3, table(*rb)); g.rim_b.append(tuple(rb)); lp = 12 + b.length * .035; put(rb, rz2, 3, landtint(*rb, 9))
            for k in range(LIP): t = (k + 1) / LIP; p = pb(-gb) + nb * lp * t; put(p, max(table(*p), rz2 * (1 - t) + table(*p) * t) - (.45 if k == LIP - 1 else -.12), 3, landtint(*p, 9))
            g.river.append((tuple(pa(mid - 1.9 * rw)), tuple(pa(mid + 1.9 * rw)))); P.append(row); T.append(tint); C.append(cls)
        g.P, g.T, g.C = np.array(P, float), np.array(T, float), np.array(C); g.cut = LIP + 1 + len(g.N) + 5   # the row where the near half of the picture ends
        ring = np.array(g.rim_a + g.rim_b[::-1]); g.ring = ring; g.r0, g.r1 = ring, np.roll(ring, -1, 0)
    def depth(g, x, y):
        """how far inside the rims a point is (negative: outside)"""
        p = np.array((x, y)); d = g.r1 - g.r0; t = np.clip(((p - g.r0) * d).sum(1) / np.maximum((d * d).sum(1), 1e-9), 0, 1); q = g.r0 + d * t[:, None] - p; D = math.sqrt((q * q).sum(1).min()); c = (g.r0[:, 1] > y) != (g.r1[:, 1] > y)
        xs = g.r0[:, 0] + (y - g.r0[:, 1]) * d[:, 0] / np.where(abs(d[:, 1]) < 1e-9, 1e-9, d[:, 1]); return D if (c & (x < xs)).sum() % 2 else -D
    def extra(g):
        "the sea, and the range on its far shore"
        sea = np.array([[(-100 - 250 * (i / 24) ** 1.3, y, -60.5) for i in range(25)][::-1] for y in np.linspace(470, -470, 48)], float); hills = []
        for j in range(230):
            a = math.radians(122 + 116 * j / 229); row = []
            for i in range(30):
                t = i / 29; r = 345 + 95 * t; x, y = cos(a) * r, sin(a) * r; q = a * 345 + 16 * fbm(a * 9, t * 2.2, 0, 41, 3); rg = 1 - abs(fbm(a * 5.2, .4, 0, 31, 5)) * 1.7
                crest = 52 + 17 * max(-.6, rg) + 6 * noise3(a * 31, 2, 0, 9); k = sm(0, .50, t) * .50 + sm(.38, .95, t) * .50   # a wall of broken mountains: a lower shelf, then the height
                s1 = 1 - 2 * min(1, abs(noise3(q * .023, t * .5, 0, 12)) * 2.3); s2 = 1 - 2 * min(1, abs(noise3(q * .058, t * 1.3, 0, 17)) * 2.3)   # spurs running down to the shore, with ravines between, and smaller ones on their sides
                row.append((x, y, -62 + k * crest + (18 * s1 * sm(.02, .35, t) * (1 - .72 * sm(.5, 1, t)) + 5.5 * s2 * sm(.05, .3, t) * (1 - .4 * t))))
            hills.append(row[::-1])
        return [(sea, .16, 1), (np.array(hills, float), .30, 2)]
    def objects(g, s):
        """cut into plates, each laid flat in the picture, the nearer ones larger"""
        n, m = g.P.shape[:2]; cuts = list(range(0, n - 1, 26)) + [n - 1]; cuts = [c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 0]; plates = []
        for a, b in zip(cuts, cuts[1:]):
            for lo, hi in ((0, g.cut), (g.cut, m - 1)):
                Q = g.P[a:b + 1, lo:hi + 1]; du = np.linalg.norm(np.diff(Q, axis=0), axis=2).mean(1); dv = np.linalg.norm(np.diff(Q, axis=1), axis=2).mean(0); U, V = np.r_[0, np.cumsum(du)], np.r_[0, np.cumsum(dv)]; c = Q.mean((0, 1)); far = max(26, min(np.linalg.norm(Q.reshape(-1, 3)[:, :2], axis=1))); k = (26 / far) ** .8; plates.append([a, b, lo, hi, U * k, V * k])
        for G2, k, mt in g.extra():
            du = np.linalg.norm(np.diff(G2, axis=0), axis=2).mean(1); dv = np.linalg.norm(np.diff(G2, axis=1), axis=2).mean(0); plates.append([0, len(G2) - 1, 0, G2.shape[1] - 1, np.r_[0, np.cumsum(du)] * k, np.r_[0, np.cumsum(dv)] * k, G2, mt])
        mi = []
        plates.sort(key=lambda p: -p[5][-1]); k = .004; best = None
        def pack(k):
            x = y = h = 0; at = []
            for p in plates:
                w, v = p[4][-1] * k + .004, p[5][-1] * k + .004
                if x + w > 1: x = 0; y += h; h = 0
                if w > 1: return None
                at.append((x + .002, y + .002)); x += w; h = max(h, v)
            return at if y + h <= 1 else None
        while pack(k) is None: k *= .97
        while pack(k * 1.01): k *= 1.01
        at = pack(k); v, f, uv, tn = [], [], [], []
        for pl, (x, y) in zip(plates, at):
            a, b, lo, hi, U, V = pl[:6]; X = pl[6] if len(pl) > 6 else None; base = len(v); w = hi - lo + 1; M = g.P.shape[1]; mi += [pl[7]] * ((b - a) * (hi - lo) * 2) if X is not None else [(3 if j < 5 or j >= M - 6 else 0) for i in range(b - a) for j in range(lo, hi) for _ in (0, 1)]
            for i in range(a, b + 1):
                for j in range(lo, hi + 1): v.append(tuple(g.P[i, j] if X is None else X[i, j])); uv.append((x + U[i - a] * k, y + V[j - lo] * k)); tn.append((*g.T[i, j], 1) if X is None else (1, 1, 1, 1))
            for i in range(b - a):
                for j in range(hi - lo):
                    q = base + i * w + j; c = (q, q + w, q + w + 1, q + 1); f += [(c[0], c[1], c[2]), (c[0], c[2], c[3])] if (i + j) % 2 else [(c[0], c[1], c[3]), (c[1], c[2], c[3])]
        me = bpy.data.meshes.new('gorge'); me.from_pydata(v, [], f); [me.materials.append(s._surface(q)) for q in ('gorge', 'sea', 'violet', 'soil')]; me.polygons.foreach_set('material_index', mi); L = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', L); q = me.uv_layers.new(name='bake'); q.data.foreach_set('uv', np.array(uv, 'f')[L].ravel()); t = me.attributes.new('tint', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', np.array(tn, 'f').ravel()); a = me.attributes.new('solid', 'INT', 'FACE'); a.data.foreach_set('value', [1] * len(me.polygons))
        o = bpy.data.objects.new('gorge', me); sc = bpy.context.scene; sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=.62); print(f'gorge: {len(f)} triangles, {n} cuts of {m}, {k * 26:.5f} of the picture to a unit near by', flush=True); return [o]
# ------------------------------------------------------------------ fields and ground
ROAD = [(1.2, -10.2), (1.4, -14), (3.2, -19), (6.2, -25), (7.2, -29.5)]
HIGHWAY = [(5.2, -22.8), (14, -22.5), (26, -23.5), (40, -22), (58, -14), (84, -6), (120, 2), (170, 4), (260, -20)]
WESTWAY = [(4.2, -21.6), (-8, -23), (-22, -27), (-40, -40), (-70, -66), (-110, -130), (-150, -230)]
def landtint(x, y, z):
    r = math.hypot(x, y); n = fbm(x * .03, y * .03, 0, 5); c = (1.0, .98, .92)
    if r > 22:   # fields in strips that follow the ground
        q = (x * .8 + y * .35 + 9 * noise3(x * .012, y * .012)) / 15; w = (y * .8 - x * .3 + 9 * noise3(x * .012 + 5, y * .012)) / 9; k = rnd(math.floor(q) * 7 + math.floor(w) * 13, 5); crop = [(1.10, .94, .58), (.72, .88, .52), (1.05, .98, .80), (1.14, 1.0, .62), (.80, .90, .56), (.98, .84, .66)][int(k * 6)]; edge = min(q % 1, 1 - q % 1) * 15; c = mixc(c, crop, .8 * sm(.2, 1.2, edge) * sm(22, 34, r) * sm(300, 170, r))
    if y > 90: c = mixc(c, (1.02, .86, .76), sm(90, 130, y) * .7)
    if r > 150: c = mixc(c, (.98, .74, .66) if x > 30 and y > 30 else (.92, .84, .76), sm(150, 300, r))
    d = dist_line(ROAD, x, y); c = mixc(c, (1.25, 1.14, 1.0), sm(2.6, 1.2, d)); d = min(dist_line(HIGHWAY, x, y), dist_line(WESTWAY, x, y)); c = mixc(c, (1.36, 1.22, 1.06), sm(2.3, .9, d + .5 * n))
    return tuple(q * (1 + .22 * n) for q in c)
s.gorge = G_ = Gorge()
def ground(x, y): return table(x, y)
def landh(x, y):
    d = G_.depth(x, y)
    if y > 70: lp = 12 + math.hypot(x, y) * .035; return table(x, y) - 1.5 * sm(-lp * .75, -lp * .4, d)
    return table(x, y) - .34 * sm(-5.5, -1.5, d)
def CUTX(y):
    """where the line between the two last cuts lies, at this y"""
    (x0, y0), (x1, y1) = CUT[0][0], CUT[0][1]; return x0 + (x1 - x0) * (y - y0) / (y1 - y0)
def hole(x, y):
    if x < CUTX(y) + 7: return True
    r = math.hypot(x, y)
    if -7.6 < x < 27 and -8.6 < y < 7.6 and r > 8.5: return True          # under the court and the king's house
    if abs(x - 11.6) < 3.5 and abs(y + 15.2) < 2.7: return True         # the cistern
    d = G_.depth(x, y)
    if d > 0 and x < CUTX(y) + 30: return True   # nothing across the open sea
    return d > -(.6 + r * (.020 + .014 * sm(40, 110, r)))
s.land(landh, landtint, 'soil', r0=7.0, rings=120, around=230, hole=hole)

# ------------------------------------------------------------------ small makers
def chunk(x, y, z, w, d, h, seed=0, mat='field', turn=0, rough=.16, cut=.12):
    """one unhewn stone: a block with its corners knocked off, no two alike"""
    R = lambda k: rnd(seed * 3.17 + k, 4) - .5; c = cut * min(w, d, h) * 1.6
    with s.at(x, y, z, turn + R(99) * .12):
        V = {}
        for i, (sx, sy, sz) in enumerate([(a, b, e) for a in (-1, 1) for b in (-1, 1) for e in (0, 1)]):
            px, py, pz = sx * w / 2 * (1 + R(i) * rough), sy * d / 2 * (1 + R(i + 9) * rough), (h if sz else 0) * (1 + R(i + 20) * rough * .8); k = min(c * (1 + R(i + 40)), .36 * min(w, d, h)); zz = -1 if sz else 1
            V[(sx, sy, sz)] = dict(x=(px, py - sy * k, pz + zz * k), y=(px - sx * k, py, pz + zz * k), z=(px - sx * k, py - sy * k, pz))
        g = lambda a, b, e, k: V[(a, b, e)][k]
        F = [[g(-1, -1, 1, 'z'), g(1, -1, 1, 'z'), g(1, 1, 1, 'z'), g(-1, 1, 1, 'z')]]
        for sx in (-1, 1): q = [g(sx, -1, 0, 'x'), g(sx, 1, 0, 'x'), g(sx, 1, 1, 'x'), g(sx, -1, 1, 'x')]; F.append(q if sx > 0 else q[::-1])
        for sy in (-1, 1): q = [g(-1, sy, 0, 'y'), g(1, sy, 0, 'y'), g(1, sy, 1, 'y'), g(-1, sy, 1, 'y')]; F.append(q if sy < 0 else q[::-1])
        for sy in (-1, 1): q = [g(-1, sy, 1, 'y'), g(1, sy, 1, 'y'), g(1, sy, 1, 'z'), g(-1, sy, 1, 'z')]; F.append(q if sy < 0 else q[::-1])
        for sx in (-1, 1): q = [g(sx, -1, 1, 'x'), g(sx, 1, 1, 'x'), g(sx, 1, 1, 'z'), g(sx, -1, 1, 'z')]; F.append(q if sx > 0 else q[::-1])
        for sx in (-1, 1):
            for sy in (-1, 1): q = [g(sx, sy, 0, 'x'), g(sx, sy, 1, 'x'), g(sx, sy, 1, 'y'), g(sx, sy, 0, 'y')]; F.append(q if sx * sy < 0 else q[::-1]); q = [g(sx, sy, 1, 'x'), g(sx, sy, 1, 'z'), g(sx, sy, 1, 'y')]; F.append(q if sx * sy < 0 else q[::-1])
        for q in F: s.face(q, mat)
def boulder(x, y, z, r, seed=0, mat='field'): chunk(x, y, z - r * .35, r * 2, r * 1.6, r * 1.45, seed, mat, seed * 1.3, .32, .26)
def drum(x, y, z, r, h, mat, seg=12, r1=None): s.lathe(x, y, z, [(r, 0), (r1 or r, h), (0, h)], seg, mat)
def brazier(x, y, z, size=.62, h=.62, r=.34):
    """a bronze bowl on three feet, with coals"""
    for i in range(3): a = i * 2.094 + .5; s.tube([(x + cos(a) * r * .95, y + sin(a) * r * .95, z), (x + cos(a) * r * .55, y + sin(a) * r * .55, z + h * .62)], .032, 'bronze', 4)
    s.lathe(x, y, z + h * .5, [(.06, 0), (r * .75, .07), (r, .24), (r * 1.1, .27), (r * .98, .27), (r * .7, .17), (0, .16)], 14, 'bronze', mats=['bronze'] * 4 + ['coal'] * 2); s.fire(x, y, z + h * .5 + .17, size)
def steps(x, y, z, w, n, run, rise, mat='fine', turn=0):
    """n steps climbing toward local +y from y = 0"""
    with s.at(x, y, z, turn):
        for i in range(n): s.box(0, run * i + run * (n - i) / 2, -.35 if i == 0 else rise * i - .02, w, run * (n - i), rise + (.35 if i == 0 else .02), mat, bev=.025)
def merlons(x0, y0, x1, y1, z, mat='ash', w=.5, h=.45, t=.3, gap=.55):
    L = math.dist((x0, y0), (x1, y1)); n = max(2, round(L / (w + gap))); a = math.atan2(y1 - y0, x1 - x0)
    for i in range(n + 1): k = i / n; s.box(x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, z - .03, w, t, h + .03, mat, turn=a, bev=.05)
def parapet(x0, y0, x1, y1, z, w, d, h=.5, t=.26, mat='ash', cap='fine'):
    """a low wall round a roof, with a worn coping"""
    for q, a in enumerate(((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0))):
        L = math.dist(a[:2], a[2:]) - (2 * t + .1 if q % 2 else 0); an = math.atan2(a[3] - a[1], a[2] - a[0]); s.box((a[0] + a[2]) / 2, (a[1] + a[3]) / 2, z - .04, L + t - .03, t - .03, h + .04, mat, turn=an); s.box((a[0] + a[2]) / 2, (a[1] + a[3]) / 2, z + h - .01, L + t + .1, t + .1, .11, cap, turn=an, bev=.03)
def wheel(x, y, z, r, turn=0, tilt=pi / 2, n=6):
    with s.at(x, y, z, turn, 1, tilt):
        s.lathe(0, 0, -.035, [(r * .88, 0), (r, .005), (r, .065), (r * .88, .07), (r * .88, 0)], 20, 'post'); s.lathe(0, 0, -.1, [(.085, 0), (.085, .2), (0, .2)], 8, 'bronze'); s.lathe(0, 0, .0999, [(0, -.2), (.085, -.2)], 8, 'bronze')
        for i in range(n): a = i * 2 * pi / n; s.tube([(cos(a) * .07, sin(a) * .07, 0), (cos(a) * r * .9, sin(a) * r * .9, 0)], .026, 'post', 4)
def shield(x, y, z, r, mat, turn=0, tilt=1.2):
    with s.at(x, y, z, turn, 1, tilt): s.lathe(0, 0, 0, [(r, 0), (r, .03), (r * .88, .05), (r * .3, .10), (r * .28, .15), (0, .2)], 18, mat, mats=['bronze', 'bronze', mat, 'bronze', 'bronze']); s.lathe(0, 0, 0, [(0, 0), (r, 0)], 18, 'post')
def ladder(x, y, z, h, turn=0, lean=.28):
    with s.at(x, y, z, turn, 1, -lean):
        for q in (-.2, .2): s.tube([(q, 0, 0), (q, 0, h)], .032, 'post', 4)
        for i in range(int(h / .32)): s.tube([(-.24, 0, .2 + i * .32), (.24, 0, .2 + i * .32)], .022, 'post', 4)
def tray(pts, z0, z1, mat): s.prism(pts, z0, z1 - z0, mat)
def oval(cx, cy, rx, ry, n=48, wob=0, seed=0): return [(cx + cos(a) * rx * (1 + wob * noise3(cos(a) * 1.7, sin(a) * 1.7, 0, seed)), cy + sin(a) * ry * (1 + wob * noise3(cos(a) * 1.7, sin(a) * 1.7, 0, seed))) for a in [i * 2 * pi / n for i in range(n)]]
def drystone(P, h=.55, t=.42, mat='field', seed=0, L=.62):
    """a field wall of piled stones along a line"""
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        D = math.dist((x0, y0), (x1, y1)); n = max(1, round(D / L)); a = math.atan2(y1 - y0, x1 - x0)
        for i in range(n):
            k = (i + .5) / n; x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k; z = ground(x, y) - .12; q = seed + i * 2 + x0; hh = h * (.8 + .5 * rnd(q, 2)); chunk(x, y, z, D / n * 1.06, t, hh * .62 + .12, q, mat, a, .22); chunk(x + .1 * rnd(q, 5), y, z + hh * .56 + .1, D / n * .9, t * .8, hh * .46, q + .5, mat, a, .3)


# ------------------------------------------------------------------ water, far and near
def mix_hex(a, b, k): p, q = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b)); return '#%02x%02x%02x' % tuple(round(x + (y - x) * k) for x, y in zip(p, q))
R = [r for r in G_.river if r[0][0] > -116 and r[0][0] < 330]; s.water([r[1] for r in R] + [r[0] for r in R[::-1]], -59.4, 'river', deep='#2f6f5c', shallow='#7cc0a0', wave=.7, flow=(-.5, 0))
#PARTS

# ------------------------------------------------------------------ the court
def frame(x0, y0, x1, y1, w, z, h, mat, top=None):
    """a flat ring of paving round a rectangle"""
    for r in ((x0 - w, y0 - w, x1 + w, y0), (x0 - w, y1, x1 + w, y1 + w), (x0 - w, y0, x0, y1), (x1, y0, x1 + w, y1)): s.prism([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], z, h, mat, top)
WX, W_ = -7.72, 7.84   # the lines of the two low walls over the drop: close in, so that the gorge shows from the player's seat
with s.on('floor'):
    s.prism([(-6.95, -7.9), (7.3, -7.9), (7.3, 7.0), (-6.95, 7.0)], -.6, .6, 'fine', 'floor')
    with s.on(tint=(.80, .52, .42)): frame(-6.95, -7.9, 7.3, 7.0, .24, -.6, .6, 'plain')
    for P in ([(WX - .1, -9.0), (13.4, -9.0), (13.4, -8.14), (WX - .1, -8.14)], [(WX - .1, -8.14), (-7.19, -8.14), (-7.19, W_ + .1), (WX - .1, W_ + .1)], [(-7.19, 7.24), (9.6, 7.24), (9.6, W_ + .1), (-7.19, W_ + .1)], [(7.54, -8.14), (13.4, -8.14), (13.4, 7.24), (7.54, 7.24)], [(9.6, 7.24), (16.5, 7.24), (16.5, 12.2), (9.6, 12.2)]): s.prism(P, -.6, .6, 'fine', 'flags')
    s.prism(oval(-8.72, 8.82, 1.84, 1.84, 28), -.62, .615, 'fine', 'flags')
PIER = .66
def pier(x, y, fire=True, h=.92, w=.72):
    s.box(x, y, -.1, w, w, h + .1, 'ash', bev=.03); s.box(x, y, h - .01, w + .14, w + .14, .15, 'fine', bev=.05)
    if fire: brazier(x, y, h + .12, .62, .56, .30)
def lowwall(x0, y0, x1, y1, h=.38, t=.38, drop=5.2, butt=True, out=None):
    """the edge of the terrace: a low wall above the paving, and the great retaining wall under it standing on the rock"""
    L = math.dist((x0, y0), (x1, y1)); a = math.atan2(y1 - y0, x1 - x0); mx, my = (x0 + x1) / 2, (y0 + y1) / 2; s.box(mx, my, -.05, L, t, h + .05, 'ash', turn=a); s.box(mx, my, h - .01, L, t + .14, .12, 'fine', turn=a, bev=.035)
    if drop:
        with s.at(mx, my, 0, a):   # outward is the right hand of the line: local -y
            with s.at(0, -.34, 0): s.slab(rect(-L / 2 - .2, -drop, L / 2 + .2, -.02), [], .7, 'ash')
            s.box(0, -.22, -.36, L + .3, .56, .2, 'fine', bev=.04); s.box(0, -.45, -drop - 1, L + .4, 1.0, drop * .42 + 1, 'ash', bev=.10)
            if butt:
                n = max(2, round(L / 3.1))
                for i in range(n + 1): s.box(-L / 2 + L * i / n, -.55, -drop - 2.5, .95, 1.0, drop + 1.7, 'ash', bev=.14)
lowwall(9.35, W_, -7.0, W_); lowwall(WX, 7.1, WX, -3.4); lowwall(16.4, 12.0, 9.6, 12.0); lowwall(9.55, 11.9, 9.55, 8.3, butt=False)
for x, f in ((-4.6, 1), (0, 0), (4.6, 1), (9.5, 0)): pier(x, W_, f, .62, .62)
for y, f in ((3.9, 0), (.4, 1), (-3.4, 1)): pier(WX, y, f, .62, .62)
pier(9.55, 12.0, 0); pier(14.9, 12.0, 1)
# the round look-out at the corner
with s.at(-8.72, 8.82, 0, 0, .78):
    C8 = (0, 0); a0, a1 = -.50, pi + 1.0 + .07
    s.lathe(*C8, -7.2, [(2.95, 0), (2.62, 6.8), (2.62, 7.15), (2.78, 7.2), (2.78, 7.4), (2.5, 7.45), (2.42, 7.76)], 36, 'ash', mats=['ash', 'ash', 'fine', 'fine', 'fine', 'ash']); s.lathe(*C8, -19, [(3.5, 0), (2.9, 11.0)], 24, 'field')
    s.lathe(*C8, .5, [(2.44, -.1), (2.46, 0), (2.55, .02), (2.55, .1), (2.50, .13), (2.05, .13), (2.00, .1), (2.00, .02), (2.06, 0), (2.06, -.55)], 30, 'ash', a0=a0, a1=a1, mats=['ash'] + ['fine'] * 7 + ['ash'])
    for a in (a0, a1): pier(C8[0] + cos(a) * 2.26, C8[1] + sin(a) * 2.26, 0, .84, .6)
    s.lathe(*C8, 0, [(.95, 0), (.95, .16), (.72, .18), (.66, .34), (.60, .36)], 20, 'fine'); s.lathe(*C8, .36, [(.60, 0), (.34, .06), (.27, .3), (.32, .44), (.62, .62), (.98, .76), (1.04, .86), (.92, .86), (.6, .7), (0, .66)], 24, 'bronze', mats=['bronze'] * 7 + ['coal'] * 2); s.fire(*C8, 1.05, 1.15); [s.fire(C8[0] + cos(a) * .42, C8[1] + sin(a) * .42, 1.03, .7) for a in (0, 2.1, 4.2)]
# the side toward the player: two long steps down, and a kerb
for i in range(2): s.box(2.7, -9.22 - .42 * i, -.9, 21.4, .46 + .0 * i, .88 - .17 * i, 'fine', bev=.03)
for x, f in ((-8.0, 1), (9.2, 1)): s.box(x, -9.35, -.5, 1.0, 1.3, .92, 'ash', bev=.04); s.box(x, -9.35, .41, 1.14, 1.44, .13, 'fine', bev=.05); brazier(x, -9.35, .53, .66, .6, .34)
# stone benches and jars along the walls
for x, y, w, t in ((9.15, 10.2, 1.9, -pi / 2), (8.9, 5.4, 1.9, -pi / 2), (-4.6, -8.62, 1.9, pi), (4.8, -8.62, 1.9, pi)):
    with s.at(x, y, 0, t): s.box(0, .02, .30, w, .42, .11, 'fine', bev=.03); [s.box(q * w * .34, .04, -.02, .2, .34, .33, 'ash') for q in (-1, 1)]

# ------------------------------------------------------------------ the black stone: smooth, rounded at the top, nothing on it
with s.at(12.0, 10.1, 0, -.55):
    s.box(0, 0, -.2, 2.9, 2.2, .42, 'ash', bev=.05); s.box(0, 0, .21, 2.25, 1.55, .26, 'fine', bev=.05); s.box(0, 0, .46, 1.75, 1.05, .30, 'ash', bev=.06)
    shape = [(-.60, 0), (.60, 0), (.57, 1.5)] + [(cos(a) * .57, 1.5 + sin(a) * .56) for a in [pi * i / 16 for i in range(1, 16)]] + [(-.57, 1.5)]
    with s.at(0, -.21, .74):
        inner = [(x * .91, .05 + (z - .05) * .955 if z else 0) for x, z in shape]; s.slab(shape, [], .42, 'basalt'); n = len(inner)
        for i in range(n):
            j = (i + 1) % n; a, b, c, d = shape[i], shape[j], inner[j], inner[i]
            if i: s.face([(a[0], -.001, a[1]), (b[0], -.001, b[1]), (c[0], -.05, c[1]), (d[0], -.05, d[1])][::1], 'basalt')
        s.face([(x, -.05, z) for x, z in inner], 'basalt')

# ------------------------------------------------------------------ the high place: a great altar of unhewn stones
AX, AY = -15.2, -10.2
def altar():
    z0 = ground(AX, AY) - .25; W = 3.7; n = 0
    s.box(AX, AY, z0, W - .7, W - .7, 2.35, 'field')
    for c in range(5):
        z = z0 + .44 * c; w = W - .06 * c
        for side in range(4):
            x = -w / 2 + .02
            while x < w / 2 - .25:
                L = min(.55 + .55 * rnd(n, 1), w / 2 - x); L = w / 2 - x if w / 2 - x - L < .3 else L; a = side * pi / 2; lx, ly = x + L / 2, -w / 2 + .28; chunk(AX + lx * cos(a) - ly * sin(a), AY + lx * sin(a) + ly * cos(a), z, L * .985, .62, .47, n, 'field', a, .13, .16); x += L; n += 1
    z = z0 + 2.2
    for i in range(5):
        for j in range(5): chunk(AX + (i - 2) * .62, AY + (j - 2) * .62, z - .2, .66, .66, .33 + .05 * rnd(i, j), i * 7 + j, 'field', 0, .1)
    for a in (-1, 1):
        for b in (-1, 1): chunk(AX + a * (W / 2 - .36), AY + b * (W / 2 - .36), z - .12, .54, .54, .82, a * 3 + b, 'field', .1, .1, .22)
    for i in range(9): a = i * 1.1; r = .5 + .25 * rnd(i, 3); s.tube([(AX + cos(a) * r, AY + sin(a) * r, z + .16 + .07 * (i % 3)), (AX - cos(a) * r, AY - sin(a) * r, z + .24 + .07 * (i % 3))], .075, 'coal' if i % 3 else 'post', 5)
    for dx, dy, q in ((0, 0, 1.25), (.42, .2, .95), (-.4, .25, 1.0), (.1, -.42, .9), (-.28, -.3, .8)): s.fire(AX + dx, AY + dy, z + .22, q)
    s.smoke(AX, AY, z + 1.1, 1.5, 10, '#cfc2b6', .34)
    # a ramp of stones and earth on the court's side
    x1 = AX + W / 2; L = 3.9; top = 1.62
    s.mesh(lambda u, v: (x1 + L * u - .1, AY + (v - .5) * 1.9, z0 + .25 + top * (1 - u) + .05 * fbm(u * 5, v * 4, 0, 2)), 10, 4, 'trod')
    for q in (-1, 1):
        for c in range(5):   # its sides are built like the altar, course on course
            e = L * (1 - (c + .35) / 5.0) + .25; x = 0
            while x < e - .1:
                ln = min(.5 + .4 * rnd(n, 1), e - x); ln = e - x if e - x - ln < .3 else ln; chunk(x1 + x + ln / 2, AY + q * 1.02, z0 + .40 * c, ln * .98, .46, .43, n, 'field', 0, .14, .15); x += ln; n += 1
    # a ring of low stones about the holy ground, open to the court
    for i in range(30):
        a = .55 + i * (2 * pi - 1.1) / 29; r = 5.1 + .25 * rnd(i, 8); x, y = AX + cos(a) * r * 1.04, AY + sin(a) * r * .98; boulder(x, y, ground(x, y) + .05, .28 + .2 * rnd(i, 2), i + 9)
altar()
RA = np.array(G_.rim_a); RL = RA[(RA[:, 1] > -12) & (RA[:, 1] < 9.5) & (RA[:, 0] < -9)]; RL = RL[np.argsort(RL[:, 1])]; RF = RA[(RA[:, 0] > -9.5) & (RA[:, 0] < 14) & (RA[:, 1] > 8)]; RF = RF[np.argsort(RF[:, 0])]
def foot_left(u, v):
    y = -3.5 + 11.3 * v; x0 = max(float(np.interp(y, RL[:, 1], RL[:, 0])) - .15, -11.2); x = x0 + (-8.05 - x0) * u; w = sm(.05, .75, u); return x, y, (table(x, y) + .03) * (1 - w) + (-.25 - 1.3 * sm(-2.0, 4.5, y)) * w + .5 * w * (1 - w) * fbm(x * .9, y * .9, 0, 4)
def foot_front(u, v):
    x = -7.4 + 16.9 * u; y1 = float(np.interp(x, RF[:, 0], RF[:, 1])) + .15; y = 8.17 + (y1 - 8.17) * v; w = sm(.95, .2, v); return x, y, (table(x, y) + .03) * (1 - w) + (-1.75 + .3 * fbm(x * .5, 1, 0, 6)) * w + .5 * w * (1 - w) * fbm(x * .9, y * .9, 0, 4)
s.mesh(foot_left, 9, 30, 'field'); s.mesh(foot_front, 48, 7, 'field')
for i, (x, y, r_) in enumerate(((-9.1, -2.4, .62), (-10.1, -1.2, .8), (-8.9, -.4, .55), (-9.6, 1.3, .7), (-8.8, 2.7, .5), (-9.3, 4.4, .6), (-11.0, -.2, .8), (-10.5, .7, .55), (-11.4, -1.6, .6))): boulder(x, y, foot_left(min(1, max(0, (x + 11.2) / 3.2)), (y + 3.5) / 11.3)[2] - .12, r_, i + 140)
_n = 0
for i in range(G_.P.shape[0]):
    for j in range(5, G_.cut):
        x, y, z = G_.P[i, j]
        if G_.C[i, j] in (0, 2) and -24 < x < -4 and y > 2 and 2.6 < math.hypot(x + 8.7, y - 8.8) < 13 and rnd(i * 3.1, j * 1.7) < .11: _n += 1; (boulder(x, y, z + .1, .25 + .5 * rnd(i, j) ** 2, _n + 200), s.plant('shrub', x + .5, y + .3, z - .1, .6 + .6 * rnd(j, i), tint=(.60, .56, .42))) if _n % 3 else s.plant('shrub', x, y, z - .1, .8 + .6 * rnd(j, i), tint=(.62, .60, .42))
P = [(-7.75, -8.6), (-7.75, -3.55), (-10.3, -3.3), (-11.7, -4.6), (-12.9, -7.2), (-12.7, -9.6), (-10.4, -9.8)]; s.prism(P, -2.6, 2.63, 'field', 'flags')
for i in range(13): x, y = [(-9.0, -3.1), (-9.8, -2.9), (-10.8, -3.5), (-11.6, -4.2), (-12.3, -5.2), (-9.3, -10.1), (-10.4, -10.3), (-11.6, -10.4), (-9.4, -2.5), (-10.9, -2.8), (-12.0, -3.6), (-12.6, -4.4), (-13.0, -5.6)][i]; boulder(x, y, [-.1, -.1, -.1, -.1, 0, 0, 0, .1, -.9, -.8, -.6, -.4, -.1][i], .34 + .2 * rnd(i, 3), i + 70)

# ------------------------------------------------------------------ the king's house
def volute_cap(x, y, z, k=1.0, turn=0):
    """a proto-Ionic capital: two stems that rise from a triangle and curl out and down"""
    with s.at(x, y, z, turn, k):
        d = .56; s.slab([(-.34, 0), (.34, 0), (.50, .30), (.46, .64), (-.46, .64), (-.50, .30)], [], .0001 + d, 'plain') if False else None
        with s.at(0, -d / 2, 0): s.slab([(-.33, 0), (.33, 0), (.44, .2), (.44, .64), (-.44, .64), (-.44, .2)], [], d, 'plain')
        for q in (-1, 1):
            with s.at(q * .52, d / 2, .33, 0, 1, pi / 2): s.lathe(0, 0, 0, [(0, 0), (.31, 0), (.31, d), (0, d)], 18, 'plain')
            for f in (-1, 1):
                P = []
                for i in range(23): t = i / 22; a = pi / 2 + .55 - (pi * 2 * 1.45 + .55) * t; r = .30 * (1 - t) ** .8 + .035; P.append((q * (.52 + cos(a) * r), f * (d / 2 + .012), .33 + sin(a) * r))
                s.tube([(q * .12, f * (d / 2 + .012), .06), (q * .2, f * (d / 2 + .012), .38), (q * .30, f * (d / 2 + .012), .58)] + P[1:], .036, 'painted', 5)
        for f in (-1, 1): t = [(-.17, .03), (.17, .03), (0, .40)]; q = [(x, f * (d / 2 + .035), z) for x, z in t]; s.face(q if f < 0 else q[::-1], 'painted')
        s.box(0, 0, .63, 1.72, .78, .17, 'plain', bev=.03); s.lathe(0, 0, -.08, [(.36, 0), (.40, .03), (.40, .07), (.33, .1)], 18, 'plain')
def column(x, y, z, h, r=.34):
    s.box(x, y, z - .05, r * 2.9, r * 2.9, .19, 'plain', bev=.03); s.lathe(x, y, z + .13, [(r * 1.34, 0), (r * 1.40, .07), (r * 1.34, .15), (r * 1.1, .17), (r * 1.06, .22), (r, .26), (r * .97, h * .5), (r * .86, h - 1.02), (r * .92, h - .98), (r * .92, h - .93), (r * .86, h - .9)], 22, 'plain'); volute_cap(x, y, z + h - .80, r / .34)
def cloth_sheet(fn, nu, nv, mat, t=.035):
    s.mesh(fn, nu, nv, mat); s.mesh(lambda u, v: (lambda p: (p[0], p[1], p[2] - t))(fn(1 - u, v)), nu, nv, mat)
s.mat['painted'] = mats.plain('painted', '#a8442f', 'plaster', .3); s.mat['ochrep'] = mats.plain('ochrep', '#c98f45', 'plaster', .3)
def window(x, y, z, w, h, rail=True):
    """a sunk window with its sill, lintel and small turned posts (the front of the wall is y)"""
    s.box(x, y - .05, z - .16, w + .36, .34, .17, 'fine', bev=.03); s.box(x, y - .03, z + h - .01, w + .5, .28, .24, 'beam', bev=.02)
    if rail:
        n = max(3, round(w / .28)); [s.lathe(x - w / 2 + w * (i + .5) / n, y + .2, z, [(.06, 0), (.075, .05), (.045, .12), (.07, h * .26), (.045, h * .40), (.08, h * .47), (.08, h * .5)], 8, 'plain') for i in range(n)]; s.box(x, y + .2, z + h * .5 - .01, w, .2, .10, 'plain')
def hung(x0, x1, y, z, drop, cols=(RED,), mark='bull', shape='tail', sway=.6):
    s.tube([(x0 - .14, y, z + .03), (x1 + .14, y, z + .03)], .045, 'post', 6); [s.box(x, y, z - .03, .11, .11, .12, 'gold') for x in (x0 - .17, x1 + .17)]; s.banner((x0, y - .02, z), (x1, y - .02, z), drop, list(cols), mark=mark, shape=shape, fringe=GOLD, sway=sway)
def house_of_the_king():
    P = .92   # the height of the platform
    with s.at(13.0, 0, 0, -pi / 2):   # from here x runs toward the player, y into the house
        s.box(0, 7.9, -1.2, 17.0, 15.8, 1.2 + P - .10, 'ash'); s.box(0, 7.9, P - .12, 17.3, 16.1, .12, 'fine', 'flags', bev=.04)
        for q in (-1, 1):
            steps(q * 4.5, -1.95, 0, 4.6, 5, .36, P / 5)
            s.box(q * 7.25, -.85, -.5, .85, 2.0, P + .5, 'ash', bev=.03); s.box(q * 7.25, -.85, P - .01, 1.0, 2.15, .13, 'fine', bev=.04); brazier(q * 7.25, -1.2, P + .11, .74, .72, .38)
        # the dais and the empty high seat
        s.box(0, -1.0, -.4, 4.3, 2.3, .4 + P, 'ash', bev=.03); s.box(0, -1.0, P - .01, 4.45, 2.45, .13, 'fine', bev=.04); steps(0, -3.44, 0, 3.2, 4, .30, (P + .12) / 4, 'plain'); zz = P + .12
        s.box(0, -.95, zz - .01, 2.1, 1.5, .18, 'plain', bev=.03); s.prism([(-.72, -2.05), (.72, -2.05), (.72, -1.5), (-.72, -1.5)], zz + .0, .03, 'madder')
        with s.at(0, -.85, zz + .16):
            s.box(0, 0, 0, 1.15, .86, .52, 'cedar', bev=.02); s.box(0, .36, .5, 1.15, .16, 1.55, 'cedar', bev=.03); s.box(0, .36, 2.03, 1.35, .22, .14, 'gold', bev=.04); s.box(0, -.06, .51, .92, .66, .13, 'madder', bev=.05); s.box(0, .27, .72, .86, .05, 1.1, 'madder')
            s.lathe(0, 0, 0, [(0, 0), (.01, .01)], 3, 'gold')
            with s.at(0, .24, 1.45, 0, 1, pi / 2): s.lathe(0, 0, 0, [(.24, 0), (.24, .04), (.17, .05), (.15, .035), (0, .06)], 20, 'gold')
            for q in (-1, 1): s.box(q * .60, -.02, 0, .15, .84, .88, 'cedar', bev=.02); s.box(q * .60, -.05, .87, .21, .96, .10, 'gold', bev=.03); s.lathe(q * .60, -.50, .80, [(.07, 0), (.13, .08), (.13, .16), (.07, .24), (0, .26)], 10, 'gold'); s.lathe(q * .58, .36, 2.16, [(.09, 0), (.06, .05), (.11, .14), (.07, .22), (0, .26)], 10, 'gold')
            s.box(0, -.72, 0, .84, .46, .17, 'cedar', bev=.03); s.box(0, -.72, .165, .74, .38, .05, 'madder', bev=.02)
        F, B = 3.55, 4.75   # the awning over it, from two poles to the beam of the porch
        for q in (-1, 1): s.tube([(q * 1.95, -1.95, P), (q * 1.95, -1.95, F + .12)], .065, 'cedar', 8); s.lathe(q * 1.95, -1.95, F + .1, [(.07, 0), (.12, .06), (.10, .16), (0, .24)], 8, 'gold'); s.lathe(q * 1.95, -1.95, P + .1, [(.15, 0), (.15, .1), (.08, .16)], 10, 'bronze')
        s.tube([(-2.05, -1.95, F), (2.05, -1.95, F)], .05, 'cedar', 6)
        cloth_sheet(lambda u, v: ((u - .5) * 4.3, -2.05 + 3.5 * v, F + .06 + (B - F) * v - .26 * sin(pi * v) * (.6 + .4 * sin(pi * u)) + .03 * sin(u * 25)), 16, 9, 'stripes')
        n = 14
        for i in range(n): a, b = -2.15 + 4.3 * i / n, -2.15 + 4.3 * (i + 1) / n; m = (a + b) / 2; q = [(a, -2.07, F + .06), (b, -2.07, F + .06), (b, -2.09, F - .22), (m, -2.10, F - .36), (a, -2.09, F - .22)]; s.face([q[4], q[3], q[2], q[1], q[0]], 'madder' if i % 2 else 'goldcloth'); s.face([(x, y + .03, z) for x, y, z in q], 'madder' if i % 2 else 'goldcloth')
        # the porch
        H = 4.7; top = P + H
        for x in (-7.5, -5.1, -2.7, 2.7, 5.1, 7.5): column(x, 1.25, P, H)
        s.box(0, 1.25, top - .01, 17.1, .74, .46, 'plain', bev=.03); s.box(0, 1.20, top + .44, 17.3, .95, .16, 'fine', bev=.04)
        for i in range(29): s.box(-8.1 + i * .5786, 2.4, top + .30, .22, 3.5, .22, 'beamy')   # the beams' ends
        s.box(0, 2.45, top + .59, 17.7, 4.1, .16, 'fine', bev=.04); s.box(0, 2.45, top + .74, 17.3, 3.8, .16, 'fine', 'roofmud', bev=.04)
        for q in (-1, 1): s.box(q * 8.25, 2.6, P - .2, .62, 3.0, H + .2, 'ash')
        # the front wall behind it
        hole_ = [rect(-1.15, 0, 1.15, 3.35), rect(-6.9, 1.35, -5.5, 3.0), rect(-4.2, 1.35, -2.8, 3.0), rect(2.8, 1.35, 4.2, 3.0), rect(5.5, 1.35, 6.9, 3.0)]
        with s.at(0, 3.85, P): s.slab(rect(-8.2, 0, 8.2, H + .5), hole_, .62, 'ash', back=DARK)
        for x in (-6.2, -3.5, 3.5, 6.2): window(x, 3.85, P + 1.35, 1.4, 1.65)
        s.box(0, 3.78, P + 3.34, 3.1, .5, .36, 'plain', bev=.04); [s.box(q * 1.35, 3.78, P - .02, .40, .42, 3.38, 'plain', bev=.03) for q in (-1, 1)]; s.box(0, 3.86, P - .02, 2.3, .6, .10, 'fine')
        for q in (-1, 1):
            s.box(q * .575, 4.22, P + .02, 1.12, .12, 3.3, 'cedar'); [s.box(q * .575, 4.14, P + z, 1.06, .06, .14, 'bronze') for z in (.35, 1.55, 2.8)]; s.lathe(q * .14, 4.14, P + 1.5, [(.01, 0), (.05, .03), (.05, .07), (0, .1)], 8, 'gold')
        s.box(0, 3.80, P + .0, 16.4, .16, .62, 'painted'); s.box(0, 3.79, P + .61, 16.4, .2, .08, 'ochrep')
        # the body of the house, in three steps
        R1 = top + .9; s.box(0, 10.0, P - .1, 16.7, 11.8, R1 - P - .02, 'ash', 'roofmud'); s.box(0, 10.0, R1 - .5, 17.0, 12.1, .16, 'fine', bev=.05); parapet(-8.2, 4.35, 8.2, 15.7, R1 - .12, 0, 0, .62, .30)
        R2 = R1 + 3.5; X0, X1, Y0, Y1 = -6.6, 4.4, 8.6, 15.2
        with s.at(0, Y0, R1 - .2): s.slab(rect(X0, 0, X1, 3.7), [rect(-1.0 - .55, .2, -1.0 + .55, 2.5), rect(-5.6, 1.1, -4.5, 2.4), rect(-3.7, 1.1, -2.6, 2.4), rect(1.0, 1.1, 2.1, 2.4), rect(2.7, 1.1, 3.8, 2.4)], .5, 'pale', back=DARK)
        for x in (-5.05, -3.15, 1.55, 3.25): window(x, Y0, R1 + .9, 1.1, 1.3)
        s.box(-1.0, Y0 - .02, R1 + 2.28, 1.6, .3, .2, 'beam'); s.box((X0 + X1) / 2, (Y0 + .5 + Y1) / 2, R1 - .2, X1 - X0, Y1 - Y0 - .5, 3.55, 'pale', 'roofmud'); s.box((X0 + X1) / 2, (Y0 + Y1) / 2, R2 - .42, X1 - X0 + .3, Y1 - Y0 + .3, .14, 'fine', bev=.04)
        for i in range(19): s.box(X0 + .4 + i * .567, (Y0 + Y1) / 2, R2 - .70, .17, Y1 - Y0 + .66, .17, 'beamy')
        parapet(X0 + .14, Y0 + .14, X1 - .14, Y1 - .14, R2 - .16, 0, 0, .5, .28, 'pale'); merlons(X0 + .3, Y0 + .14, X1 - .3, Y0 + .14, R2 + .42, 'pale'); merlons(X0 + .3, Y1 - .14, X1 - .3, Y1 - .14, R2 + .42, 'pale'); merlons(X0 + .14, Y0 + 1, X0 + .14, Y1 - 1, R2 + .42, 'pale'); merlons(X1 - .14, Y0 + 1, X1 - .14, Y1 - 1, R2 + .42, 'pale')
        for a, b in ((-4.1, 1.6), ): pass
        # the awning on the roof, and what stands in its shade
        ax0, ax1, ay0, ay1 = 1.6, 6.9, 5.2, 8.2
        for x in (ax0, (ax0 + ax1) / 2, ax1): s.tube([(x, ay0, R1 - .1), (x, ay0, R1 + 2.1)], .05, 'post', 6); s.tube([(x, ay1, R1 - .1), (x, ay1, R1 + 2.5)], .05, 'post', 6)
        cloth_sheet(lambda u, v: (ax0 - .2 + (ax1 - ax0 + .4) * u, ay0 - .25 + (ay1 - ay0 + .3) * v, R1 + 2.12 + .4 * v - .20 * abs(sin(2 * pi * u)) * (.4 + sin(pi * v)) + .02 * sin(u * 40)), 24, 6, 'indigo')
        s.box(4.3, 6.9, R1 - .05, 2.6, 1.0, .34, 'pale', bev=.05); s.box(4.3, 6.9, R1 + .28, 2.5, .9, .10, 'madder', bev=.04)
        # the tower at the gorge's edge
        with s.at(-10.2, 5.2, 0):
            T = 10.6; s.box(0, 0, -4, 5.2, 5.2, 5.1, 'ash', bev=.06); s.box(0, 0, 1.0, 4.9, 4.9, .2, 'fine', bev=.05); s.box(0, 0, 1.1, 4.7, 4.7, T - 1.1, 'ash', 'roofmud', taper=.965)
            s.box(0, 0, 6.35, 4.72, 4.72, .17, 'fine', bev=.04); s.box(0, 0, T - .42, 5.0, 5.0, .20, 'fine', bev=.06); s.box(0, 0, T - .24, 5.2, 5.2, .62, 'ash', 'roofmud', bev=.04)
            for a, b, c, d in ((-2.45, -2.45, 2.45, -2.45), (2.45, -2.45, 2.45, 2.45), (2.45, 2.45, -2.45, 2.45), (-2.45, 2.45, -2.45, -2.45)): merlons(a, b, c, d, T + .36, 'ash', .72, .74, .36, .62)
            for a in range(4):
                with s.at(0, 0, 0, a * pi / 2):
                    for x in (-1.1, 1.1):
                        s.box(x, -2.24, 7.35, .66, .12, 1.35, DARK); s.box(x, -2.28, 7.2, 1.0, .24, .17, 'plain', bev=.03); s.box(x, -2.28, 8.66, 1.06, .24, .22, 'plain', bev=.03); [s.box(x + q * .40, -2.28, 7.35, .17, .2, 1.33, 'plain') for q in (-1, 1)]
            hung(-.85, .85, -2.62, 6.1, 4.0, (RED,), 'bull', 'tail', .5)
            s.tube([(1.6, 1.6, T), (1.6, 1.6, T + 4.2)], .06, 'post', 6)
            s.banner((1.62, 1.6, T + 4.1), (3.5, 1.2, T + 4.0), 1.0, [RED, GOLD], each=.34, shape='tail', sway=1.6)
        # the lower wing toward the player, with a stair to its roof
        with s.at(10.9, 7.4, 0):
            h = 4.1; 
            with s.at(0, -4.0, -.5): s.slab(rect(-2.5, 0, 2.5, h + .5), [rect(-.2, 0, .85, 2.75), rect(1.35, 1.9, 1.95, 2.7)], .5, 'lime', back=DARK)
            s.box(0, .25, -.5, 5.0, 7.5, h + .5, 'lime', 'roofmud'); parapet(-2.36, -3.86, 2.36, 3.86, h - .05, 0, 0, .5, .28, 'lime'); [s.box(-2.1 + i * .6, -3.9, h - .42, .18, .9, .18, 'beamy') for i in range(8)]
            s.box(.32, -3.98, 2.22, 1.5, .24, .2, 'beam'); s.box(.32, -3.72, -.3, 1.0, .08, 2.5, 'cedar')
            for i in range(14): L = 5.6 - i * .36; s.box(2.9 - L / 2 + 0, 0, 0, 0.001, .001, .001, 'lime') if False else None
            with s.at(3.15, 0, 0):   # the stair runs up the outer side wall, away from the court
                n = 15
                for i in range(n): L = 5.4 * (n - i) / n; s.box(0, 3.4 - L / 2, h / n * i - (.6 if i == 0 else .01), 1.25, L, h / n + (.6 if i == 0 else .01), 'lime', 'fine', bev=.02)
        # blind panels and small high windows on the long outer walls
        for q, x in ((-1, -8.35), (1, 8.35)): [s.box(x + q * .0, 6.4 + i * 2.1, P + 3.6, .12, .42, .85, DARK) or s.box(x + q * .05, 6.4 + i * 2.1, P + 4.42, .2, .8, .2, 'plain', bev=.02) for i in range(4) if not (q > 0 and i < 2)]
        for i in range(7):
            x = -7.2 + i * 2.4; s.box(x, 15.92, P - .9, .7, .35, R1 - P - .2, 'ash', bev=.05)
            s.box(x, 16.1, P - 1.3, .98, .7, 2.5, 'ash', bev=.09)   # the buttress is thicker at its foot
            if i < 6:
                X = x + 1.2; z = P + 2.95; s.box(X, 15.93, z, .74, .10, 1.3, DARK); [s.box(X + q * .48, 16.02, z - .02, .22, .36, 1.34, 'fine', bev=.03) for q in (-1, 1)]; s.box(X, 16.04, z + 1.3, 1.5, .42, .24, 'fine', bev=.03); s.box(X, 16.08, z - .2, 1.4, .5, .2, 'fine', bev=.03)
                if i % 2: [s.box(X + q * .19, 16.0, z + .02, .05, .08, 1.26, 'cedar') for q in (-1, 0, 1)]; s.box(X, 16.0, z + .6, .72, .09, .06, 'cedar')
                else: s.box(X + .62, 16.25, z + .02, .68, .07, 1.24, 'cedar', turn=.25)   # a shutter folded back
        for i in range(30): s.box(-8.12 + i * .56, 16.15, R1 - .78, .17, .6, .18, 'beamy')
        # the back door with its landing and stair
        D = -1.2; s.box(D, 15.94, P, 1.3, .12, 2.3, 'cedar'); [s.box(D + q * .84, 16.08, P - .05, .38, .46, 2.4, 'fine', bev=.03) for q in (-1, 1)]; s.box(D, 16.1, P + 2.3, 2.5, .55, .36, 'fine', bev=.04); [s.box(D, 16.03, P + z, 1.2, .06, .10, 'bronze') for z in (.4, 1.75)]
        s.box(D, 16.9, -.9, 2.5, 2.0, P + .88, 'ash', bev=.03); s.box(D, 16.9, P - .04, 2.64, 2.14, .1, 'fine', bev=.03)
        for i in range(5): L = .38 * (5 - i); s.box(D - 1.25 - L / 2, 17.15, -.9, L, 1.35, .9 - .28 + (P + .28) / 6 * (i + 1), 'fine', bev=.02)
        cloth_sheet(lambda u, v: (D - 1.5 + 3.0 * u, 16.3 + 2.1 * v, P + 3.02 - .5 * v - .14 * sin(pi * v) * (.5 + .5 * sin(3 * pi * u))), 14, 5, 'indigo'); [s.tube([(D + q * 1.42, 18.3, -.5), (D + q * 1.42, 18.3, P + 2.6)], .05, 'post', 6) for q in (-1, 1)]
        # the kitchen yard: a low wall, two ovens, the wood pile, the quern, washing on a line
        g0 = -.42
        for q, (x0, y0, x1, y1) in enumerate(((1.1, 20.1, 8.9, 20.1), (8.9, 20.1, 8.9, 17.6), (1.1, 20.1, 1.1, 18.9))): w = math.dist((x0, y0), (x1, y1)); a = math.atan2(y1 - y0, x1 - x0); s.box((x0 + x1) / 2, (y0 + y1) / 2, g0 - .4, w + .4 - .03 * q, .42 - .02 * q, 1.15 - .02 * q, 'rough', turn=a); s.box((x0 + x1) / 2, (y0 + y1) / 2, g0 + .72 - .02 * q, w + .5 - .03 * q, .52 - .02 * q, .13, 'field', turn=a, bev=.04)
        s.prism([(1.2, 15.6), (8.8, 15.6), (8.8, 20.0), (1.2, 20.0)], g0 - .5, .56, 'field', 'trod')
        for x, y, k in ((2.7, 17.1, 1.0), (4.4, 17.0, .82)):
            s.lathe(x, y, g0, [(.84 * k, 0), (.86 * k, .3), (.74 * k, .72 * k), (.5 * k, 1.0 * k), (.27 * k, 1.12 * k), (.24 * k, 1.02 * k), (0, .96 * k)], 18, 'mud', mats=['mud'] * 5 + ['coal']); s.box(x, y + .80 * k, g0 + .1, .5 * k, .16, .42 * k, 'coal'); s.box(x, y + .82 * k, g0 + .5 * k, .72 * k, .24, .14, 'field', bev=.04); s.fire(x, y + .86 * k, g0 + .2, .42)
        s.smoke(2.7, 17.1, g0 + 1.2, .8, 7, '#cfc2b6', .30)
        for r_ in range(5):
            for c in range(8 - r_): s.tube([(5.9 + c * .24 + r_ * .12, 16.6 + .06 * rnd(c, r_), g0 + .16 + r_ * .2), (5.9 + c * .24 + r_ * .12, 17.9 + .12 * rnd(r_, c), g0 + .16 + r_ * .2)], .11 + .02 * rnd(c, r_ + 4), 'beamy', 6)
        s.box(8.2, 18.3, g0, .7, .8, .5, 'field', bev=.08); s.lathe(8.2, 18.3, g0 + .5, [(.30, 0), (.32, .1), (.1, .16), (0, .14)], 12, 'basalt')
        for x in (2.0, 7.9): s.tube([(x, 19.1, g0 - .2), (x, 19.1, g0 + 2.35)], .05, 'post', 6)
        s.tube([(2.0 + 5.9 * q / 8, 19.1, g0 + 2.3 - .16 * sin(pi * q / 8)) for q in range(9)], .014, 'post', 4)
        for x0, w, dr, col in ((2.3, 1.1, 1.3, '#c9b58c'), (3.6, .9, 1.0, '#34506e'), (4.7, 1.2, 1.4, '#a8322a'), (6.1, .7, .9, '#c98f45'), (6.95, .75, 1.2, '#b8a078')): zz = g0 + 2.27 - .16 * sin(pi * (x0 + w / 2 - 2) / 5.9); s.banner((x0 + w, 19.1, zz), (x0, 19.1, zz), dr, [col], sway=.9)
        for i in range(4):
            x = -4.9 + i * 2.5; s.box(x, 15.2, R1 + 1.0, .56, .10, .95, DARK); s.box(x, 15.22, R1 + .84, .95, .26, .17, 'plain', bev=.03); s.box(x, 15.22, R1 + 1.94, 1.1, .24, .18, 'beam'); [s.box(x + q * .36, 15.22, R1 + 1.0, .16, .18, .94, 'plain') for q in (-1, 1)]
        s.box(-3.4, 12.6, R2 - .1, 2.4, 2.0, 1.5, 'pale', 'roofmud', bev=.05); s.box(-3.4, 11.58, R2 - .05, .8, .1, 1.2, DARK); s.box(-3.4, 11.55, R2 + 1.14, 1.2, .2, .15, 'beam'); s.box(1.6, 12.4, R2 - .1, 2.2, 1.5, .06, 'straw'); s.box(2.9, 9.9, R2 - .1, 1.2, .8, .09, 'madder'); [s.lathe(-.9 + .5 * i, 14.2, R2 - .05, [(.10, 0), (.22, .22), (.2, .45), (.09, .58), (.12, .64), (0, .62)], 10, 'clay') for i in range(4)]
        # cloths between the columns
        for x in (-6.3, 6.3): hung(x - .72, x + .72, .74, top - .25, 3.1)
        for x in (-3.9, 3.9): hung(x - .72, x + .72, .74, top - .25, 1.5, (GOLD, RED), None, 'flat')
s.mat['stripes'] = mats.cloth('stripes', [RED, RED, GOLD, RED, RED, '#3a2630'], each=.20, along='y'); s.mat['goldcloth'] = mats.cloth('goldcloth', [GOLD])
house_of_the_king()

# ------------------------------------------------------------------ spoils of the towns, heaped on a low stone stand
with s.at(14.9, -10.55, 0, -pi / 2 + .5):
    s.box(0, .3, -.7, 4.4, 2.4, 1.0, 'ash', bev=.05); z = .28
    for i, (x, r) in enumerate(((-1.7, .62), (-.9, .66), (-.05, .60), (.85, .66))): shield(x, .55 - .1 * (i % 2), z + r * .92, r, ('hide', 'painted', 'bronze', 'hide')[i], .1 * (i - 1), 1.22)
    for i, (x, r) in enumerate(((-1.3, .5), (-.45, .52), (.4, .5))): shield(x, .05, z + r * .9, r, ('bronze', 'hide', 'painted')[i], -.12 * i, 1.05)
    wheel(1.75, .7, z + .78, .80, .25, 1.25); wheel(1.95, .25, z + .76, .78, .1, 1.12); wheel(-2.0, 1.1, z + .78, .78, -.35, 1.3)
    for i in range(7): x = -.6 + i * .2; s.tube([(x, 1.35, z), (x * .6 + .1, 1.0, z + 2.5 + .1 * (i % 3))], .026, 'post', 4); s.tube([(x * .6 + .1, 1.0, z + 2.48 + .1 * (i % 3)), (x * .58 + .1, .98, z + 2.9 + .1 * (i % 3))], .055, 'bronze', 4, r1=.004)
    for i in range(5): s.lathe(-.9 + .42 * i + .1 * (i % 2), -.55, z, [(.19, 0), (.20, .12), (.15, .27), (.05, .36), (0, .42)], 10, 'bronze')
s.mat['hide'] = mats.plain('hide', '#7d4a2c', 'wood', .4)

# ------------------------------------------------------------------ the cistern cut in the rock
def cistern():
    X, Y, w, d, Z = 11.6, -15.2, 5.6, 3.8, -.22
    with s.on('near'):
        frame(X - w / 2, Y - d / 2, X + w / 2, Y + d / 2, 1.15, Z - .5, .5, 'fine', 'flags')
        for a in ((X - w / 2, Y - d / 2, X + w / 2, Y - d / 2), (X + w / 2, Y - d / 2, X + w / 2, Y + d / 2), (X + w / 2, Y + d / 2, X - w / 2, Y + d / 2), (X - w / 2, Y + d / 2, X - w / 2, Y - d / 2)):   # the four walls, seen from within
            L = math.dist(a[:2], a[2:]); n, m = int(L / .5), 7; nx, ny = -(a[3] - a[1]) / L, (a[2] - a[0]) / L
            s.mesh(lambda u, v: (a[0] + (a[2] - a[0]) * u + nx * (.16 * abs(fbm(u * L * .7 + a[0], v * 2.2, a[1], 2)) * min(1, v * 5) * (1 if 0 < u < 1 else 0) + .03), a[1] + (a[3] - a[1]) * u + ny * (.16 * abs(fbm(u * L * .7 + a[0], v * 2.2, a[1], 2)) * min(1, v * 5) * (1 if 0 < u < 1 else 0) + .03), Z - 2.9 * v), n, m, 'wetrock')
        s.prism(rectp(X - w / 2, Y - d / 2, X + w / 2, Y + d / 2), -3.2, .1, 'wetrock')
        for i in range(8): L = .36 * (9 - i); s.box(X - w / 2 + L / 2, Y + d / 2 - .62, Z - .30 * (8 - i) - .9 + .6, L, 1.2, .31, 'field', bev=.03)   # steps down along one side
        for (x, y) in ((X - w / 2 - .9, Y - d / 2 - .9), (X + w / 2 + .9, Y - d / 2 - .9), (X + w / 2 + .9, Y + d / 2 + .9)): s.box(x, y, Z - .05, .5, .5, .55, 'ash', bev=.06)
        for q in (-1, 1): s.box(X + 1.3, Y + q * (d / 2 + .25), Z - .05, .34, .34, 1.9, 'post'); 
        s.tube([(X + 1.3, Y - d / 2 - .35, Z + 1.78), (X + 1.3, Y + d / 2 + .35, Z + 1.78)], .09, 'post', 8); s.tube([(X + 1.3, Y - .1, Z + 1.7), (X + 1.3, Y - .1, Z - 1.5)], .02, 'post', 4); s.lathe(X + 1.3, Y - .1, Z - 1.85, [(.10, 0), (.17, .1), (.18, .34), (.15, .36)], 10, 'hide')
    s.water(rectp(X - w / 2 - .05, Y - d / 2 - .05, X + w / 2 + .05, Y + d / 2 + .05), -1.25, 'pool', deep='#0f3b3a', shallow='#3f8d7c', wave=1.3)
def rectp(a, b, c, d): return [(a, b), (c, b), (c, d), (a, d)]
s.mat['wetrock'] = mats.stone('wetrock', '#c9ab7c', blocks=None, stain=.8, foot='#5f6a48', bump=1.0, footh=-.6)
cistern()

# the paved road from the court to the gate
def strip(P, w, mat, step=.8, up=.05):
    L = [0]; [L.append(L[-1] + math.dist(a, b)) for a, b in zip(P, P[1:])]; n = int(L[-1] / step)
    def at(u):
        d = u * L[-1]; i = min(len(P) - 2, max(0, sum(l <= d for l in L) - 1)); k = (d - L[i]) / (L[i + 1] - L[i]); x, y = (P[i][q] + (P[i + 1][q] - P[i][q]) * k for q in (0, 1)); j = min(len(P) - 2, i + 1) if k > .5 else max(0, i - 1); m = abs(k - .5); dx, dy = (((P[i + 1][q] - P[i][q]) / (L[i + 1] - L[i])) * (1 - m) + ((P[j + 1][q] - P[j][q]) / (L[j + 1] - L[j])) * m for q in (0, 1)); h = math.hypot(dx, dy); return x, y, -dy / h, dx / h
    def f(u, v): x, y, nx, ny = at(u); e = (v - .5) * 2; r = w / 2 * (1 + .10 * noise3(u * L[-1] * .8, e * 3, 1)); X, Y = x - nx * e * -r, y - ny * e * -r; return X, Y, table(X, Y) + up - (.16 if abs(e) > .98 else 0)
    s.mesh(f, n, 6, mat)
strip(ROAD, 2.5, 'flags')
# ------------------------------------------------------------------ the oil press
with s.at(-5.4, -14.6, -.42):
    s.lathe(0, 0, -.3, [(1.65, 0), (1.6, .62), (1.5, .80), (1.28, .84), (1.18, .66), (.34, .62), (.30, .95), (0, .97)], 26, 'field'); s.tube([(0, 0, .5), (0, 0, 1.75)], .09, 'post', 8); s.tube([(-.2, 0, 1.15), (2.6, .3, 1.15)], .075, 'post', 7)
    with s.at(.78, .02, 1.12, 0, 1, 0, pi / 2): s.lathe(0, 0, -.2, [(0, 0), (.20, 0), (.60, .02), (.64, .07), (.64, .36), (.60, .41), (.2, .43), (0, .43)], 22, 'field')
with s.at(-5.2, -18.2, -.45, .18):
    for q in (-1, 1): s.box(-2.5, q * .42, -.3, .7, .42, 2.0, 'field', bev=.08)
    s.box(-2.5, 0, 1.45, .8, 1.3, .4, 'field', bev=.08); s.tube([(-2.5, 0, 1.28), (3.2, 0, 1.0)], .17, 'post', 9, r1=.11); s.lathe(-.9, 0, -.2, [(.85, 0), (.85, .5), (.72, .55), (.66, .46), (0, .46)], 20, 'field')
    for i in range(5): s.lathe(-.9, 0, .28 + i * .14, [(.44, 0), (.50, .035), (.50, .10), (.44, .135), (0, .135)], 16, 'straw')
    for x in (1.5, 2.3, 3.0): s.tube([(x, 0, 1.05), (x, 0, .62)], .022, 'post', 4); s.lathe(x, 0, .12, [(.16, 0), (.25, .1), (.24, .4), (.12, .54), (0, .56)], 10, 'field')

# ------------------------------------------------------------------ vines on a trellis beside the road
TX, TY = 6.0, -15.4
for i in range(4):
    for j in range(4): x, y = TX - 1.8 + 1.2 * i, TY - 2.1 + 1.4 * j; z = ground(x, y); s.tube([(x, y, z - .3), (x + .03, y, z + 1.72)], .05, 'post', 5)
for i in range(4): x = TX - 1.8 + 1.2 * i; s.tube([(x, TY - 2.5, 1.33), (x, TY + 2.5, 1.33)], .04, 'post', 5)
for j in range(7): y = TY - 2.3 + .77 * j; s.tube([(TX - 2.2, y, 1.41), (TX + 2.2, y, 1.41)], .03, 'post', 4)
for i in range(4):
    for j in range(8): x, y = TX - 1.8 + 1.2 * i + .1 * rnd(i, j), TY - 2.3 + .66 * j; s.plant('vine', x, y, .70 + .1 * rnd(j, i), .95, tint=(.62, .60, .42))
    for j in range(4): s.plant('vine', TX - 1.8 + 1.2 * i, TY - 2.1 + 1.4 * j, ground(TX, TY), 1.25, tint=(.62, .60, .42))

# ------------------------------------------------------------------ the town of Dhiban on its mound
CX, CY = TOWN; TIER = [(25.0, 20.0, 2.0), (19.6, 15.4, 4.0), (14.0, 10.8, 6.2), (8.6, 6.4, 8.4)]; BASE = -.6
def ell(k, a, out=0): rx, ry, z = TIER[k]; w = 1 + .05 * noise3(cos(a) * 1.7, sin(a) * 1.7, 0, k); return CX + cos(a) * (rx + out) * w, CY + sin(a) * (ry + out) * w
WASH = ['mudm', 'palem', 'limem', 'roughm', 'mudm', 'palem', 'roughm', 'limem', 'mudm']
s.mat.update(mudm=mats.plaster('mudm', '#c8a06c', vary=.28, chips='#a5794c'), palem=mats.plaster('palem', '#dcc093', vary=.22, chips='#b98a5c'), limem=mats.plaster('limem', '#ebdcbc', vary=.18, chips='#c29a6c'), roughm=mats.stone('roughm', '#d6bb8c', blocks=(.62, .34), gap=.05, vary=.45, stain=.5, bump=.8), wallm=mats.stone('wallm', '#dcc294', blocks=(1.0, .5), gap=.04, vary=.34, stain=.55, footh=1.6), roofm=mats.earth('roofm', '#d2b280', '#ab8858', pebbles=.1, grain='plaster'), lane=mats.earth('lane', '#d3b281', '#b08c5e', pebbles=.4))
def dwelling(x, y, z, w, d, h, turn, seed, up=None, goods=True, back=True):
    """a house of stone and mud: thick walls, a real doorway, roof beams, a rim round the roof where people sleep and dry their grain"""
    m = WASH[int(rnd(seed, 1) * 9) % 9]; R = lambda k: rnd(seed * 1.7, k); tn = .90 + .2 * R(30)
    with s.at(x, y, z, turn), s.on(tint=(tn, tn * (.97 + .05 * R(31)), tn * (.94 + .1 * R(32)))):
        dx = (R(2) - .5) * (w - 1.7); dh = 1.45; H = h + .34; holes = [rect(dx - .36, 0, dx + .36, dh)]
        wx = [q for q in (-w * .32, w * .32) if abs(q - dx) > .75]
        for q in wx: holes.append(rect(q - .2, h - .95, q + .2, h - .45))
        s.slab(rect(-w / 2, 0, w / 2, H), holes, .34, m, back=DARK)
        s.box(0, d / 2 + .15, -1.6, w - .05, d - .3, 1.6 + h, m, 'roofm')
        for a in ((-w / 2 + .12, d / 2 + .15, .24, d - .3), (w / 2 - .12, d / 2 + .15, .24, d - .3), (0, d - .12, w, .24)): s.box(a[0], a[1], h - .05, a[2] - .004, a[3], .38 + .05 * R(9), m, bev=.04)
        s.box(dx, .0, dh - .02, 1.1, .24, .15, 'beam'); s.box(dx, -.16, -1.6, 1.1, .5, 1.66, m, bev=.03)
        n = int(w / .5)
        for i in range(n): s.box(-w / 2 + .3 + i * (w - .6) / max(1, n - 1), .1, h - .22, .12, .62, .12, 'beamy')
        for sg in (-1, 1): s.box(sg * w / 2, d * .55, h - .98, .05, .36, .46, DARK) if R(12 + sg) > .35 else None
        for q in (-.28, .25): s.box(w * q, d + .0, h - .95, .34, .05, .44, DARK); s.box(w * q, d + .01, h - .53, .6, .12, .12, 'beam')
        if up:
            uw, ud, uh = w * .56, d * .52, 1.75; ux = (w - uw) / 2 * (1 if R(5) > .5 else -1); dw2 = ux - .1
            with s.at(ux, d - ud, h - .1): s.slab(rect(-uw / 2, 0, uw / 2, uh + .25), [rect(-.32, .1, .32, 1.35)], .28, WASH[int(R(7) * 9) % 9], back=DARK); s.box(0, ud / 2 + .1, 0, uw - .01, ud - .2, uh, m, 'roofm'); s.box(0, 0, 1.34, .95, .2, .12, 'beam'); [s.box(q * (uw / 2 - .1), ud / 2 + .1, uh - .04, .2, ud - .2, .28, m) for q in (-1, 1)]; s.box(0, ud - .1, uh - .04, uw, .2, .28, m)
        if not goods: return
        k = R(14)
        if k < .30: ladder(w / 2 - .5 if dx < 0 else -w / 2 + .5, -.75, 0, h + .9, 0, .24)
        elif k < .52:   # an awning of cloth over the door
            c = ('madder', 'goat', 'cream', 'indigo')[int(R(15) * 4)]
            for q in (-.8, .8): s.tube([(dx + q, -1.3, -.3), (dx + q, -1.3, 1.5)], .035, 'post', 4)
            cloth_sheet(lambda u, v: (dx - .9 + 1.8 * u, -1.4 + 1.42 * v, 1.48 + .42 * v - .1 * sin(pi * u)), 6, 3, c)
        elif k < .7: s.lathe(-dx * .6, -.55, -.05, [(.42, 0), (.44, .2), (.32, .5), (.14, .62), (.12, .56), (0, .5)], 10, 'mud', mats=['mud'] * 3 + ['coal'] * 2)
        if R(16) > .55: s.box(-w * .2, d * .5, h - .01, .9, .7, .05, ('straw', 'madder', 'cream', 'indigo')[int(R(17) * 4)])
        if R(18) > .45: [s.lathe(w * .28 + .0 * i, d * (.35 + .16 * i), h, [(.07, 0), (.17, .16), (.15, .32), (.07, .4), (.09, .44), (0, .44)], 8, 'clay') for i in range(2)]
def town():
    with s.on('mid', solid=True):
        for k, (rx, ry, z) in enumerate(TIER):
            P = [ell(k, i * 2 * pi / 72) for i in range(72)]; s.prism(P, BASE - 1 if k == 0 else TIER[k - 1][2] - .5, z - (BASE - 1 if k == 0 else TIER[k - 1][2] - .5), 'wallm', 'lane')
        # the wall round the first terrace, with towers, and the gate
        gate = math.radians(97); n = 15; A = [gate + .17 + (2 * pi - .34) * i / (n - 1) for i in range(n)]
        for i in range(n - 1):
            a, b = A[i], A[i + 1]; m = 4; z = TIER[0][2]
            for j in range(m):
                p, q = ell(0, a + (b - a) * j / m, -.35), ell(0, a + (b - a) * (j + 1) / m, -.35); L = math.dist(p, q); t = math.atan2(q[1] - p[1], q[0] - p[0]); x, y = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
                s.box(x, y, BASE - 1, L + .25, .95, z + 1.9 - BASE, 'wallm', turn=t, k=.5); s.box(x, y, z + .86, L + .2, 1.05, .10, 'fine', turn=t); s.box(x + sin(t) * .33 * 1, y - cos(t) * .33 * 1, z + .9, L + .2, .28, .34, 'wallm', turn=t)
                for e in (.25, .75): s.box(p[0] + (q[0] - p[0]) * e + sin(t) * .33, p[1] + (q[1] - p[1]) * e - cos(t) * .33, z + 1.2, L * .27, .30, .42, 'wallm', turn=t, bev=.04)
        for i, a in enumerate(A):
            x, y = ell(0, a, .15); t = a + pi / 2; h = 5.9 + .8 * rnd(i, 5) if 0 < i < n - 1 else 7.0
            with s.at(x, y, BASE - 1, t):
                s.box(0, 0, 0, 3.0, 3.0, h, 'wallm', 'roofm', taper=.94); s.box(0, 0, h - .34, 3.1, 3.1, .16, 'fine', bev=.04); s.box(0, 0, h - .2, 3.0, 3.0, .5, 'wallm', 'roofm')
                for u, v, p, q in ((-1.35, -1.35, 1.35, -1.35), (1.35, -1.35, 1.35, 1.35), (1.35, 1.35, -1.35, 1.35), (-1.35, 1.35, -1.35, -1.35)): merlons(u, v, p, q, h + .28, 'wallm', .5, .5, .28, .5)
                for u in range(4):
                    with s.at(0, 0, 0, u * pi / 2): s.box(0, -1.435, h - 1.9, .3, .1, .9, DARK)
        gx, gy = ell(0, gate); z = TIER[0][2]
        with s.at(gx, gy, 0, gate - pi / 2 + pi):   # the gatehouse looks at the court
            with s.at(0, -1.5, BASE - .4): s.slab(rect(-2.6, 0, 2.6, 6.2), [[(-1.0, 0), (1.0, 0), (1.0, 2.7), (.72, 3.1), (-.72, 3.1), (-1.0, 2.7)]], 3.6, 'wallm', back=DARK)
            s.box(0, -1.2, 5.0, 5.3, 4.2, .2, 'fine', bev=.05); s.box(0, -1.2, 5.15, 5.2, 4.1, .5, 'wallm', 'roofm'); merlons(-2.4, -3.1, 2.4, -3.1, 5.6, 'wallm', .55, .55, .3, .5); merlons(-2.4, .7, 2.4, .7, 5.6, 'wallm', .55, .55, .3, .5)
            s.box(0, -1.62, 2.05, 2.9, .4, .34, 'beam'); [s.box(q * .52, -1.2 + .5, BASE - .3, .98, .12, 2.9, 'cedar') for q in (-1, 1)]; [s.box(x, -1.55, 3.6, .3, .12, .9, DARK) for x in (-1.5, 1.5)]
        for q in (-1, 1): a = gate + q * .17; x, y = ell(0, a, 1.75); hx, hy = -sin(a) * .8, cos(a) * .8; s.banner((x + hx, y + hy, 5.2), (x - hx, y - hy, 5.2), 2.9, [RED], mark='bull', shape='tail', sway=.5, fringe=GOLD)
        # a ramp up to the gate
        for i in range(8): x, y = ell(0, gate, .6 + i * .75); s.box(x, y, BASE - 1.2, 3.6, 1.0, 1.6 - BASE * .0 - i * .07, 'lane', turn=gate + pi / 2)
        # houses on every terrace, backs to the next wall
        n = 0
        for k, (count, out, gap) in enumerate(((27, -4.5, .25), (21, -4.1, .23), (14, -3.9, .30))):
            for i in range(count):
                a = gate + gap + (2 * pi - 2 * gap) * (i + .5) / count + .03 * rnd(n, 3); w = 2.9 + 1.2 * rnd(n, 4); d = 2.9 + .7 * rnd(n, 5); h = 2.0 + .8 * rnd(n, 6); x, y = ell(k, a, out + 2.9 - .5 * rnd(n, 8)); n += 1
                dwelling(x, y, TIER[k][2], w, d, h, a + pi / 2 + (rnd(n, 9) - .5) * .22, n, up=rnd(n, 10) > .55, goods=sin(a) > -.3)
        # steps from terrace to terrace, above the gate
        for k in range(3):
            x, y = ell(k + 1, gate, 1.9); hgt = TIER[k + 1][2] - TIER[k][2]; m = 8
            with s.at(x, y, TIER[k][2], gate - pi / 2 + pi):
                for i in range(m): s.box(0, .28 * i + (2.6 - .28 * i) / 2 - .2, hgt / m * i - .05, 1.7, 2.6 - .28 * i, hgt / m + .05, 'fine', bev=.02)
        # the top: the governor's hall and the great tower
        z = TIER[3][2]
        with s.at(CX - 1.2, CY + .6, z, pi + .12):
            s.box(1.2, 1.2, -.3, 8.0, 5.6, 4.1, 'limem', 'roofm'); parapet(-2.7, -1.5, 5.1, 3.9, 3.7, 0, 0, .5, .3, 'limem'); merlons(-2.7, -1.5, 5.1, -1.5, 4.3, 'limem'); s.box(2.6, 2.2, 3.7, 4.2, 3.2, 2.5, 'palem', 'roofm'); parapet(.6, .7, 4.6, 3.7, 6.1, 0, 0, .4, .26, 'palem')
            for x in (-1.5, .1, 1.7, 3.3): s.box(x, -1.64, 1.6, .5, .12, .95, DARK); s.box(x, -1.66, 2.5, .9, .2, .16, 'beam')
            s.box(4.3, -1.64, 0, .95, .12, 1.9, DARK); s.box(4.3, -1.68, 1.9, 1.5, .26, .2, 'beam'); [s.box(x, .7 - .05, 4.6, .45, .12, .9, DARK) for x in (1.4, 2.8, 4.0)]
        with s.at(CX + 4.9, CY - 1.0, z - .5, .2):
            s.box(0, 0, 0, 4.0, 4.0, 9.2, 'wallm', 'roofm', taper=.95); s.box(0, 0, 8.7, 4.15, 4.15, .2, 'fine', bev=.05); s.box(0, 0, 8.85, 4.0, 4.0, .6, 'wallm', 'roofm')
            for u, v, p, q in ((-1.85, -1.85, 1.85, -1.85), (1.85, -1.85, 1.85, 1.85), (1.85, 1.85, -1.85, 1.85), (-1.85, 1.85, -1.85, -1.85)): merlons(u, v, p, q, 9.42, 'wallm', .62, .62, .32, .6)
            for u in range(4):
                with s.at(0, 0, 0, u * pi / 2): [s.box(x, -1.93, 6.2, .42, .12, 1.1, DARK) for x in (-.8, .8)]; s.box(0, -1.97, 3.4, .34, .12, .9, DARK)
            s.tube([(0, 0, 9.3), (0, 0, 13.2)], .06, 'post', 6)
        s.banner((CX + 4.95, CY - 1.0, z + 12.6), (CX + 7.1, CY - 1.3, z + 12.5), 1.2, [RED], mark=None, shape='tail', sway=1.7, fringe=GOLD)
        # a few houses outside the wall, by the road
        for i, (x, y, t) in enumerate(((-5.6, -27.2, 2.6), (-10.5, -29.5, 2.75), (16.2, -28.6, 3.5), (21.6, -29.4, 3.7), (-13.2, -35.5, 2.2), (-2.4, -30.2, 2.9))): dwelling(x, y, ground(x, y) - .1, 3.4 + .5 * rnd(i, 1), 3.1, 2.2 + .5 * rnd(i, 2), t, 90 + i, up=i % 3 == 0)
    for a, k, q in ((1.2, 0, .3), (2.5, 1, .26), (.6, 1, .3), (1.9, 2, .24), (3.3, 0, .3), (.1, 2, .24)): x, y = ell(k, a, -2.2); s.smoke(x, y, TIER[k][2] + 2.8, 1.1, 9, '#cdbfb2', q)
    for i, (a, k, sp, h) in enumerate(((1.45, 0, 'fig', 2.4), (2.25, 0, 'palm', 5.2), (.95, 1, 'palm', 5.4), (2.9, 1, 'fig', 2.3), (1.95, 2, 'palm', 5.0), (.35, 0, 'olive', 2.6), (3.0, 0, 'olive', 2.6), (1.1, 2, 'fig', 2.2))): x, y = ell(k, a, -.9); s.plant(sp, x, y, TIER[k][2] - .05, h, tint=(.68, .68, .56))
town()

# ------------------------------------------------------------------ black tents, the threshing floor, garden walls
def tent(x, y, turn, w=5.4, d=3.0, h=1.55, seed=0):
    """a long black tent of goat hair: three rows of poles, a sagging roof, the front open"""
    z = ground(x, y)
    with s.at(x, y, z, turn):
        nx = 4; px = [-w / 2 + w * i / (nx - 1) for i in range(nx)]; zf = lambda v: (1.22 if v < 0 else 1.22 - .55) + (h - 1.22 if v < 0 else h - .67) * (1 - abs(v)); 
        roof = lambda u, v: (-w / 2 - .25 + (w + .5) * u, d * (v - .5) * 1.04, zf(2 * v - 1) - .22 * abs(sin(pi * u * (nx - 1))) * (.6 + .3 * v)); cloth_sheet(roof, 18, 8, 'goat', .04)
        for X in px: [s.tube([(X, Y, -.3), (X, Y, Z + .06)], .035, 'post', 4) for Y, Z in ((-d / 2, 1.22), (0, h), (d / 2, .67))]
        s.mesh(lambda u, v: (-w / 2 - .2 + (w + .4) * (1 - u), d / 2 + .1 + .05 * sin(u * 30), -.2 + .86 * v), 20, 2, 'goat'); s.mesh(lambda u, v: (-w / 2 - .2 + (w + .4) * u, d / 2 + .06 + .05 * sin(u * 30), -.2 + .84 * v), 20, 2, 'goat')
        for q in (-1, 1):
            s.mesh(lambda u, v: (q * (w / 2 + .18), d * ((u if q > 0 else 1 - u) - .5), -.2 + v * (zf(2 * (u if q > 0 else 1 - u) - 1) + .14)), 6, 3, 'goat'); s.mesh(lambda u, v: (q * (w / 2 + .13), d * ((u if q < 0 else 1 - u) - .5), -.2 + v * (zf(2 * (u if q < 0 else 1 - u) - 1) + .14)), 6, 3, 'goat')
        s.box(-w * .2, d * .22, -.05, w * .45, d * .4, .12, 'madder'); s.box(w * .1, .1, -.1, .06, d * .9, 1.3, 'indigo'); s.box(-w * .25, d * .3, .05, 1.4, .5, .3, 'cream', bev=.08)
        for X in px: s.tube([(X, -d / 2, 1.22), (X * 1.05, -d / 2 - 1.3, -.05)], .012, 'post', 3); s.tube([(X, d / 2, .67), (X * 1.05, d / 2 + 1.1, -.05)], .012, 'post', 3)
with s.on('mid', solid=True):
    for i, (x, y, t) in enumerate(((40.5, -33, 2.6), (47.5, -30.5, 3.0), (54, -33.5, 3.3), (44, -40, 2.5), (52, -41.5, 3.1), (47, 3, 4.5), (53, 9, 4.3), (50.5, -4, 4.9), (-37, -49, 2.2), (-44, -53, 2.6))): tent(x, y, t, 5 + 1.5 * rnd(i, 1), 3 + .4 * rnd(i, 2), 1.55 + .2 * rnd(i, 3), i)
    HX, HY = 25.5, -18.6; hz = ground(HX, HY); s.lathe(HX, HY, hz - .5, [(3.55, 0), (3.5, .56), (0, .57)], 36, 'flags2'); [boulder(HX + cos(i * .2618) * 3.75, HY + sin(i * .2618) * 3.75, hz + .05, .26 + .12 * rnd(i, 4), i, 'field') for i in range(24)]
    s.lathe(HX + .2, HY + .3, hz + .04, [(2.3, 0), (1.9, .14), (.9, .24), (0, .3)], 24, 'straw', plan=lambda a: 1 + .12 * sin(a * 3) + .07 * sin(a * 7)); s.lathe(HX + 5.2, HY - .6, hz - .1, [(1.5, 0), (1.35, .8), (.8, 1.6), (.2, 2.15), (0, 2.2)], 14, 'straw', plan=lambda a: 1 + .08 * sin(a * 4)); s.lathe(HX + 5.6, HY + 2.6, hz - .1, [(1.1, 0), (1.0, .6), (.5, 1.2), (0, 1.5)], 12, 'straw', plan=lambda a: 1 + .08 * sin(a * 3))
    for i in range(3): s.tube([(HX + 3.0, HY - 1.6 + .2 * i, hz), (HX + 3.9, HY - 1.2 + .25 * i, hz + 1.5)], .022, 'post', 4)
s.mat['flags2'] = mats.paving('flags2', '#d8c298', size=(.9, .9), wild=True, dusty=.6)
with s.on('mid', solid=True):
    drystone([(31.5, -9.5), (39.5, -9.0), (41, 0), (40, 9.5), (33, 12.2)], .8, .5, seed=3, L=.8); drystone([(-7.4, -19.2), (-9, -21.6), (-15, -22.2), (-21.4, -20.6)], .6, .45, seed=7, L=.75); drystone([(-7.2, -17.0), (-9.5, -16.9), (-12, -17.3)], .55, .4, seed=8, L=.7); drystone([(9.0, -19.4), (14, -19.3), (19.5, -18.9)], .6, .45, seed=11, L=.75); drystone([(-30, -33), (-34, -39), (-31, -46), (-22, -48), (-19, -41), (-22.5, -34.5)], .75, .5, seed=12, L=.9)
# the yard behind the house: a cart, chariots, a shed for horses
def chariot(x, y, turn):
    z = ground(x, y)
    with s.at(x, y, z, turn):
        for q in (-1, 1): wheel(q * .78, 0, .62, .62, pi / 2, pi / 2)
        s.tube([(-.85, 0, .62), (.85, 0, .62)], .05, 'post', 6); s.box(0, .08, .66, 1.15, .95, .07, 'cedar'); s.box(0, -.40, .7, 1.15, .07, .75, 'painted', bev=.02); [s.box(q * .56, .0, .7, .07, .85, .55, 'painted', bev=.02) for q in (-1, 1)]; s.box(0, -.43, 1.43, 1.25, .1, .07, 'gold'); s.tube([(0, -.3, .66), (0, -1.5, .75), (0, -2.7, 1.0)], .045, 'post', 6); s.tube([(-.55, -2.65, 1.02), (.55, -2.65, 1.02)], .04, 'post', 5)
with s.on('near', solid=True):
    chariot(31.8, 4.5, 2.0); chariot(31.4, 7.4, 1.7)
    with s.at(36.6, -11.9, ground(36, -12), 0, .85):
        s.box(0, 1.6, -.5, 7.4, .4, 2.9, 'rough'); [s.box(q * 3.5, .2, -.5, .4, 2.6, 2.8, 'rough') for q in (-1, 1)]; [s.tube([(x, -1.3, -.3), (x, -1.3, 2.15)], .09, 'post', 7) for x in (-3.4, -1.1, 1.1, 3.4)]; s.box(0, -1.3, 2.1, 7.5, .18, .18, 'beam'); [s.box(-3.4 + i * .68, .2, 2.24, .13, 3.5, .13, 'beamy') for i in range(11)]; s.box(0, .2, 2.36, 7.8, 3.7, .18, 'roofmud', bev=.05); s.box(0, 1.1, -.1, 6.4, .55, .7, 'field', bev=.05)

# ------------------------------------------------------------------ trees, drifts of green, the fields
LEAF = dict(vine=(.62, .60, .42), palm=(.66, .68, .56), fig=(.66, .66, .55), oak=(.64, .62, .54), acacia=(.60, .58, .42), grass=(.50, .50, .32), drygrass=(.62, .54, .40), flowers=(.66, .62, .48), shrub=(.58, .54, .42), olive=(.74, .74, .64), wheat=(.80, .60, .36), oleander=(.78, .78, .68))
def grow(kind, x, y, z=None, h=None, tint=None, **k):
    t = tint or LEAF.get(kind, (1, 1, 1)); b = .9 + .2 * rnd(x * 3.3, y); s.plant(kind, x, y, ground(x, y) - .06 if z is None else z, h, tint=tuple(q * b for q in t), **k)
def drift(kinds, x, y, n, rx, ry, turn=0, seed=0, z=None, k=1.0, keep=None):
    """a patch that is thick in the middle and thins outward"""
    for i in range(n):
        a = rnd(i, seed + x) * 6.283; r = (rnd(i, seed + y + 3) ** .75); p, q = cos(a) * r * rx, sin(a) * r * ry; X, Y = x + p * cos(turn) - q * sin(turn), y + p * sin(turn) + q * cos(turn)
        if keep and not keep(X, Y): continue
        kd = kinds[int(rnd(i, seed + 7) * len(kinds)) % len(kinds)]; base = dict(grass=.42, drygrass=.40, flowers=.38, shrub=.7, wheat=.66, fern=.45, oleander=1.3, reed=1.2)[kd]; grow(kd, X, Y, z, base * k * (.7 + .6 * rnd(i, seed + 9)))
free = lambda x, y: G_.depth(x, y) < -.4 and not (-9.2 < x < 30 and -10.3 < y < 13) and dist_line(ROAD, x, y) > 1.1 and dist_line(HIGHWAY, x, y) > 1.0 and not (abs(x - 11.6) < 4.1 and abs(y + 15.2) < 3.2)
# along the wall feet, the steps, the road, the field walls
for x in range(-7, 9, 2): drift(['grass', 'drygrass', 'flowers'], x + .4, -10.6, 7, 1.0, .34, 0, x)
for (x, y, n, rx, ry, t) in ((-9.4, -10.6, 14, .8, .8, 0), (10.8, -10.7, 14, 1.2, .5, 0), (-20, -10, 24, 1.2, 4, 0), (-16, -16.4, 30, 4, 1.2, .2), (-10.4, -12.4, 18, 1, 1.6, 0), (7.9, -19.8, 20, 2.6, .5, 0), (17, -12.6, 18, 1.0, 2.0, 0), (-7.6, -16.4, 16, .8, 1.4, 0), (3.3, -12.6, 14, .6, 1.6, .2), (-1.0, -13.6, 16, .7, 2.2, .2), (22, -13.4, 26, 5, .6, 0), (31.2, 6.5, 22, 1.0, 4, 0), (-2, -21, 20, 2.2, .9, 0), (14.5, -20.4, 22, 3.5, .7, 0)): drift(['grass', 'grass', 'drygrass', 'flowers', 'shrub'], x, y, n, rx, ry, t, 3, keep=free)
for i in range(95):   # clumps over the tableland, each with its own mix
    a = rnd(i, 40) * 6.283; r = 12 + 42 * rnd(i, 41) ** .9; x, y = cos(a) * r, sin(a) * r
    if free(x, y) and y < 12 and math.hypot((x - 9) / 28, (y + 52) / 23) > 1: drift([['grass', 'grass', 'flowers'], ['drygrass', 'shrub', 'grass'], ['drygrass', 'grass'], ['shrub', 'shrub', 'grass']][i % 4], x, y, 16, 1.5 + rnd(i, 3), 1.0 + rnd(i, 4), a, i, keep=free, k=1.1)
for i in range(70):   # the lip of the gorge
    j = int(rnd(i, 50) * G_.n); x, y = G_.rim_a[j]
    if math.hypot(x, y) < 75: drift(['shrub', 'drygrass', 'grass'], x, y - 1.4, 7, 1.4, .8, 0, i, keep=free)
with s.on('mid', solid=False):
    for i in range(120):   # loose stones, thicker by the walls and the road
        a = rnd(i, 90) * 6.283; r = 11 + 20 * rnd(i, 91); x, y = (cos(a) * r, sin(a) * r) if i % 3 else tuple(q + 3.4 * (rnd(i, 92 + k) - .5) for k, q in enumerate(ROAD[i % 4]))
        if free(x, y) and y < 8: boulder(x, y, ground(x, y) + .02, .07 + .16 * rnd(i, 95) ** 2, i)
def field(x, y, w, d, turn, kind='wheat', step=.50, seed=0, h=.66):
    """corn sown in rows"""
    for i in range(int(w / step)):
        for j in range(int(d / (step * .9))):
            p, q = (i + .5) * step - w / 2 + .18 * (rnd(i, j + seed) - .5), (j + .5) * step * .9 - d / 2 + .18 * (rnd(j, i + seed) - .5); X, Y = x + p * cos(turn) - q * sin(turn), y + p * sin(turn) + q * cos(turn)
            if free(X, Y) and fbm(X * .5, Y * .5, 0, 3, 2) > -.42: grow(kind, X, Y, None, h * (.85 + .3 * rnd(i + 3, j)))
field(-14.6, -19.6, 9.5, 3.6, .04, seed=1); field(13.6, -25.9, 9.0, 3.2, 0, seed=2); field(25.5, -27.6, 8, 5, -.1, seed=3); field(-17.5, -29.5, 10, 5, .25, seed=4, step=.6); field(36, -17, 9, 6.5, .1, seed=5, step=.62); field(-26.5, -41, 8.5, 9, .1, 'grass', .62, 6, .5); field(46, -14, 12, 5, .3, seed=8, step=.75, h=.8); field(-40, -62, 14, 8, .4, seed=9, step=.85, h=.85)
for kind, x, y, h in (('oak', -11.9, -16.0, 5.0), ('oak', -20.4, -17.6, 4.2), ('acacia', -21.4, -14.6, 3.2), ('acacia', -29.5, -25.0, 4.2), ('acacia', -36, -31, 3.6), ('acacia', -52, -43, 4.4), ('acacia', 32.5, 15.2, 4.2), ('acacia', 41, 16.5, 3.8), ('acacia', 52, 20, 4.4), ('fig', 16.9, -17.4, 2.9), ('olive', 8.9, -20.6, 2.8), ('oak', 20.6, -21.3, 4.3), ('acacia', -1.6, -19.0, 3.3),
    ('olive', -10.5, -24.5, 3.0), ('olive', -14, -25.3, 3.2), ('olive', -18.5, -24.6, 2.8), ('olive', -22.6, -26.6, 3.1), ('olive', -13, -40, 3.2), ('olive', -17, -43, 3.0), ('oak', -25, -52, 4.6), ('oak', 37, -49, 4.8), ('olive', 30, -37, 3.0), ('olive', 34, -40, 3.2), ('oak', 62, -24, 4.8), ('acacia', 70, -4, 4.6), ('olive', 21, -33.6, 2.9), ('palm', 18.6, -13.2, 4.6), ('palm', 19.4, -14.3, 3.9)): grow(kind, x, y, h=h)
for i in range(3):
    for j in range(5): grow('olive', 33.4 + i * 2.7 + .5 * rnd(i, j), 9.4 - j * 2.1 - (2.6 if j > 2 else 0) * 0 + .5 * rnd(j, i), h=2.5 + .6 * rnd(i * 5, j)) if not (i == 2 and j > 3) and not (i < 1 and j in (1, 2)) else None
for i in range(34):   # far trees, thinly over the plain
    a = -.1 - 2.6 * rnd(i, 60); r = 62 + 90 * rnd(i, 61); x, y = cos(a) * r, sin(a) * r
    if G_.depth(x, y) < -3: [grow(('olive', 'oak', 'acacia')[i % 3], x + 5 * rnd(i, q) * q, y + 4 * rnd(i, q + 5), h=4 + rnd(i, q)) for q in range(1, 4)]
# the walls of the gorge, and the thread of green by the river
def gorge_plants():
    n, m = G_.P.shape[:2]; cut = G_.cut; river = [((r[0][0] + r[1][0]) / 2, (r[0][1] + r[1][1]) / 2) for r in G_.river]; c = 0
    for i in range(3000):
        a, b = int(rnd(i, 70) * (n - 2)) + 1, int(rnd(i, 71) * (m - 2)) + 1
        if G_.C[a, b] not in (0, 2) or c > 640: continue
        x, y, z = G_.P[a, b]; 
        if abs(x) > 95: continue
        near = b < cut; c += 1; q = .8 + .7 * rnd(i, 72); s.plant(('shrub', 'shrub', 'oleander', 'acacia')[i % 4] if near and i % 9 else 'shrub', x, y, z - .15, q * (1.0 if near else 1.9), tint=(.66, .64, .46) if near else (.62, .58, .42))
    for i, (x, y) in enumerate(river):
        if not -116 < x < 130: continue
        r = G_.river[i]; hw = math.dist(*r) / 2
        for q in range(5):
            sd = 1 if q % 2 or hw > 2.4 else -1; off = hw + .9 + 4.2 * rnd(i, q + 80) ** 1.5; X, Y = x + 1.6 * (rnd(i, q) - .5), y + sd * off
            if noise3(i * .21, sd * 2.0, 0, 3) < -.16: continue   # gaps, so that the water shows
            s.plant(('oleander', 'oleander', 'oak' if i % 4 == 0 else 'shrub', 'reed', 'oleander')[(i + q) % 5], X, Y, -58.1, (1.7, 2.0, 3.2, 1.9, 1.5)[(i + q) % 5] * (.8 + .5 * rnd(i, q + 3)), tint=(.80, .88, .62))
        if i % 9 == 0 and -60 < x < 60: s.plant('palm', x + 1, y + hw + 4.5, -58.1, 6.5, tint=(.7, .74, .56)); s.plant('palm', x + 2.6, y + hw + 5.3, -58.1, 5.4, tint=(.7, .74, .56))
gorge_plants()
for x, y, h in ((-8.0, 12.1, 0), ): pass
for a in (.2, 1.0, 1.8, 2.5): s.plant('oleander', 9.9 + 0 * a, 11.0 - a * .9, -.05, 1.05) if False else None
s.birds(-34, 76, 1.5, 15, 6, 1.35, '#4a3930', .085); s.birds(-54, 58, -14, 24, 7, 1.5, '#4a3930', .07); s.birds(30, 92, 11, 15, 3, 1.3, '#4a3930', .10); s.birds(20, -40, 17, 14, 9, .22, '#4a3f3a', .3)
s.motes(110, '#ffd9a0')

# ------------------------------------------------------------------ the views
s.view('The Arnon', (1, 16, -5), -.30, .33, 34); s.view('Toward the salt sea', (-10, 5, .6), 1.02, .33, 21); s.view('The king’s house', (11.5, .6, 2.6), -1.18, .16, 20); s.view('The high place', (-13.2, -7.6, 1.5), .95, .22, 14)
s.view('Gate of Dhiban', (4.5, -19, 2.6), 2.86, .24, 25); s.view('From over the gorge', (1, -4, -1.0), 2.72, .30, 47); s.view('The black stone', (10.5, 8.6, 1.3), -.62, .15, 11); s.view('Evening fields', (14, -20, 1.0), -2.35, .26, 30)

# ------------------------------------------------------------------ people and beasts (folk.py, shared)
import importlib.util
if importlib.util.find_spec('folk'): import folk; folk.add(s)
WOOL = ['#a8322a', '#8f4634', '#c98f45', '#c9b58c', '#34506e', '#6d7a4a', '#b9744a', '#a98a5c', '#7a3b4a', '#4a6a88']
CLAYS = ['#b0623c', '#c98f5c', '#8a5a3c']
def who(kind, x, y, to=None, z=None, tint=None, k=None, sway=None, turn=None):
    """one person or beast, standing on the ground and looking toward `to`"""
    if kind not in s.kinds: return
    q = len(s.copies.get(kind, [])) * 3 + len(kind); t = turn if turn is not None else math.atan2(to[0] - x, -(to[1] - y)) if to else rnd(q, 21) * 6.28
    beast = kind in ('camel', 'pack_camel', 'donkey', 'goat', 'sheep', 'horse'); thing = kind in ('jar', 'bigjar', 'basket', 'sack')
    tint = tint or (((CLAYS[q % 3] if 'jar' in kind else ['#a8743c', '#7c4a3a', '#8c8a3c'][q % 3] if kind == 'basket' else ['#b8a078', '#9c7a50'][q % 2]) if thing else ['#c9a06a', '#b98a55', '#d8b98a'][q % 3] if 'camel' in kind else ['#efe6d4', '#e2d5bd', '#f3ecdf', '#8a6a4c'][q % 4] if kind == 'sheep' else ['#2e2622', '#4a382c', '#8a6a4c', '#d8c8ac'][q % 4] if kind == 'goat' else ['#8b7d70', '#a08c78'][q % 2] if kind == 'donkey' else ['#7a4a2c', '#4e3020', '#a87448'][q % 3] if kind == 'horse' else WOOL[int(rnd(q, 22) * 10) % 10]))
    s.put(kind, x, y, (ground(x, y) + .0 if z is None else z) - .02, t, k or (1 if thing else .95 + .1 * rnd(q, 23)), tint=tint, sway=(0 if thing else .5 if not beast else .3) if sway is None else sway)
B = (0, 0)
# the court: the guard of the house, the king's people on the steps, watchers along the edges
for q in (-1, 1): who('guard', 10.5, q * 2.75, B, 0, RED); who('guard', 14.5, q * 1.65, B, .92, RED); who('guard', 11.2, q * 6.3, B, 0, '#8f4634')
for x, y, k in ((13.5, -3.6, 'man'), (13.6, -4.5, 'woman'), (13.5, 3.9, 'man'), (13.7, 4.9, 'man'), (14.0, -5.4, 'woman')): who(k, x, y, B, .92)
for x, y, k, to in ((9.5, -6.6, 'man', B), (10.2, -7.1, 'woman', B), (8.9, -7.4, 'man', (10, -7)), (10.6, 7.3, 'man', (12, 10)), (11.1, 8.3, 'woman', (12, 10)), (10.1, 9.9, 'man', (12, 10)), (-7.95, 7.95, 'man', (-20, 40)), (-9.75, 8.15, 'woman', (-30, 20))): who(k, x, y, to, 0)
for x, y in ((8.75, 5.0), (8.75, 5.9)): who('seated', x, y, B, .02)
for x, y, k, to in ((-8.8, -5.0, 'man', B), (-9.3, -6.0, 'man', B), (-9.9, -5.2, 'woman', B), (-10.6, -7.4, 'man', (-15, -10)), (-10.8, -8.3, 'woman', (-15, -10)), (-11.2, -6.6, 'man', (-15, -10))): who(k, x, y, to, .05)
who('man', AX + 2.5, AY + .1, (AX, AY), ground(AX, AY) + 1.28, '#d8c8a4'); who('man', AX + 3.4, AY + 2.1, (AX, AY), None, '#c9b58c'); who('porter', AX + 4.6, AY - .1, (AX, AY), ground(AX, AY) + .35)
for x, y in ((-18.0, -6.2), (-18.6, -7.1)): who('sheep', x, y, (-15, -4))
who('goat', -17.2, -5.6, (-13, -8)); who('herder', -17.9, -5.3, (-15, -9))
# roofs and the tower
who('guard', 17.9, 12.2, (0, 40), 10.55, RED); who('guard', 17.1, 8.7, (0, 0), 10.55, RED); who('seated', 20.0, -4.2, B, 6.8); who('woman', 20.4, -2.6, B, 6.5); who('man', 18.2, 3.0, B, 6.5); who('man', 18.3, -7.0, (5, -20), 6.5); who('woman', 20.5, -10.2, (5, -20), 4.1)
for i, (x, y) in enumerate(((17.9, -4.6), (17.95, -4.0), (18.0, 6.2), (18.05, 5.6), (21.0, -9.3), (21.5, -9.5))): who(('bigjar', 'jar')[i % 2], x, y, None, 6.5 if i < 4 else 4.1)
# jars, baskets and sacks where they are used
for x, y, k, z in ((14.5, 6.6, 'bigjar', .92), (14.6, 7.3, 'bigjar', .92), (14.5, -6.7, 'bigjar', .92), (14.7, -7.4, 'jar', .92), (16.2, -8.9, 'bigjar', None), (15.7, -9.2, 'jar', None), (16.0, -13.0, 'sack', None), (16.6, -12.9, 'sack', None), (16.3, -12.9 + .5, 'sack', None), (-7.3, -14.2, 'bigjar', None), (-7.5, -14.9, 'bigjar', None), (-7.2, -15.5, 'jar', None), (-3.5, -16.3, 'basket', None), (-3.0, -15.9, 'basket', None), (-6.6, -12.9, 'jar', None), (8.3, -13.2, 'jar', -.2), (7.9, -13.0, 'jar', -.2), (3.7, -13.4, 'basket', None), (3.9, -16.4, 'basket', None), (22.8, -15.6, 'sack', None), (23.3, -15.3, 'sack', None), (22.5, -15.0, 'sack', None), (23.9, -14.9, 'basket', None), (29.5, -5.5, 'bigjar', -.36), (32.3, -1.7, 'jar', -.36), (32.3, -2.1, 'jar', -.36), (31.9, -5.6, 'basket', -.36), (32.3, -8.2, 'bigjar', -.36)): who(k, x, y, None, z)
# the cistern, the press, the vines
for x, y, k, to, z in ((9.0, -12.9, 'woman', (11, -15), -.2), (7.95, -15.6, 'woman', (11, -15), -.2), (14.9, -14.4, 'woman', (11, -15), -.2), (12.4, -12.7, 'porter', (8, -10), -.2)): who(k, x, y, to, z)
for x, y, k, to in ((-3.1, -13.5, 'donkey', (-5, -12)), (-2.5, -14.5, 'man', (-5, -14.6)), (-7.1, -12.6, 'woman', (-5, -14.6)), (-4.2, -17.2, 'man', (-6, -18)), (-1.7, -17.3, 'man', (-4, -18)), (3.9, -12.4, 'woman', (6, -14)), (8.4, -17.9, 'man', (6, -16)), (4.1, -18.2, 'woman', (6, -16))): who(k, x, y, to)
# coming and going on the road and before the gate
for x, y, k, to in ((1.0, -11.6, 'porter', (1, -9)), (1.7, -12.5, 'woman', (1, -9)), (2.0, -15.4, 'man', (4, -20)), (2.6, -16.2, 'donkey', (4, -20)), (3.9, -20.0, 'man', (1, -12)), (5.3, -22.4, 'pack_camel', (-8, -23)), (2.9, -22.5, 'man', (-8, -23)), (7.5, -25.6, 'woman', (9, -28)), (5.4, -26.4, 'porter', (8, -30)), (4.9, -28.9, 'guard', (3, -20)), (9.0, -28.9, 'guard', (5, -20)), (9.6, -25.4, 'man', (10.3, -25)), (10.2, -24.8, 'man', (9.5, -25.5)), (-4.0, -25.4, 'woman', (-5, -27)), (-9.0, -27.9, 'seated', (-5, -20)), (14.2, -27.2, 'seated', (10, -20)), (18.2, -26.4, 'woman', (21, -28))): who(k, x, y, to)
# the corn, the threshing floor
for x, y, k, to in ((-10.1, -18.3, 'man', (-14, -19)), (-16.2, -17.7, 'woman', (-15, -19)), (-19.6, -20.6, 'man', (-14, -19)), (18.9, -24.4, 'man', (15, -25)), (12.4, -23.6, 'woman', (13, -25)), (24.6, -19.9, 'donkey', (26.5, -20)), (26.2, -20.2, 'donkey', (28, -19.6)), (27.3, -17.0, 'man', (25, -18)), (23.4, -18.0, 'man', (25, -18)), (29.3, -17.5, 'woman', (31, -19)), (22.0, -25.4, 'woman', (25, -27)), (29.8, -25.3, 'man', (26, -27))): who(k, x, y, to)
# flocks
for cx, cy, n, sp, kind, to in ((-20.5, -33.0 + 0, 9, 3.0, 'sheep', (-28, -40)), (-26.5, -40, 9, 4.0, 'sheep', (-20, -45)), (-14.5, -33.5, 7, 2.2, 'goat', (-8, -30)), (33, -24.0, 9, 3.0, 'goat', (38, -30)), (58, -25, 7, 4.0, 'sheep', (50, -30)), (43, 11, 6, 3.4, 'goat', (52, 4)), (-46, -45, 9, 4.0, 'goat', (-40, -50)), (68, -18, 5, 5, 'sheep', (60, -10))):
    for i in range(n):
        a = i * 2.4; r = sp * ((i + .5) / n) ** .5; x, y = cx + cos(a) * r * 1.3 + .4 * rnd(i, cx), cy + sin(a) * r + .4 * rnd(i, cy)
        if free(x, y): who(kind, x, y, (to[0] + 14 * (rnd(i, 31) - .5), to[1] + 14 * (rnd(i, 32) - .5)))
    who('herder', cx + sp * 1.5, cy + 1.0, (cx, cy))
# the caravan on the King's Highway, and the camels by the tents
def along(P, d):
    for a, b in zip(P, P[1:]):
        L = math.dist(a, b)
        if d <= L: return a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L
        d -= L
    return P[-1]
for i in range(11): x, y = along(HIGHWAY, 11 + i * 3.3); u = along(HIGHWAY, 8 + i * 3.3); who(('pack_camel', 'pack_camel', 'camel')[i % 3], x, y, u); i % 3 == 1 and who('man', x + .3, y + 1.0, u)
for i in range(3): x, y = along(HIGHWAY, 78 + i * 3.6); who('pack_camel', x, y, along(HIGHWAY, 74 + i * 3.6))
for i in range(6): x, y = along(WESTWAY, 34 + i * 3.4); who(('pack_camel', 'camel')[i % 2], x, y, along(WESTWAY, 31 + i * 3.4))
for x, y, k in ((43, -36.5, 'camel'), (50, -36, 'camel'), (56.5, -38, 'camel'), (50, 5.5, 'camel'), (-40, -46.5, 'camel'), (41, -30.4, 'woman'), (47, -27.6, 'seated'), (48.3, -27.4, 'seated'), (52, -37.5, 'woman'), (44.6, 3.6, 'seated'), (44.8, 1.9, 'man'), (-38.5, -46, 'seated')): who(k, x, y)
for x, y, k, to in ((34.9, -12.3, 'horse', (35, -9)), (36.6, -12.2, 'horse', (36.6, -9)), (38.4, -12.4, 'horse', (38.4, -9)), (33.6, -13.9, 'man', (35, -12)), (31.5, -3.3, 'woman', (30.2, -2.7)), (31.3, -4.8, 'woman', (30, -4.4)), (31.7, -6.8, 'man', (30, -7)), (32.6, 6.0, 'man', (31.6, 5)), (31.7, .6, 'porter', (29, 1))): who(k, x, y, to)
# the gate towers and the roofs of the town
for a in (gate_ := math.radians(97),):
    for q in (-1, 1): x, y = ell(0, a + q * .17, .15); who('guard', x, y + .6, B, 7.05 - 1.55, RED)
for i in range(17):
    k = i % 3; a = math.radians(97) + (1.5 * rnd(i, 51) + .35) * (1 if i % 2 else -1); x, y = ell(k, a, -.75 - .3 * rnd(i, 52)); who(('man', 'woman', 'porter', 'woman', 'seated')[i % 5], x, y, (x + cos(a) * 9 + 6 * rnd(i, 53), y + 9 * sin(a)), TIER[k][2])
#END
if __name__ == '__main__': s.finish()
