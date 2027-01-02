"""Leaves, and the trees hung with them. One picture of 16 squares (leaves.webp) serves every plant in the three arenas.   python3 plants.py <out.webp>"""
import math, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
pi, sin, cos = math.pi, math.sin, math.cos; C, K = 256, 4
CELL = {n: i for i, n in enumerate('olive broad almond acacia palm grass reed cypress wheat poppy vine oleander fig scrub dry fern'.split())}
def col(h, k=1): return tuple(int(max(0, min(255, int(h[i:i + 2], 16) * k))) for i in (1, 3, 5)) + (255,)
def leaf(d, x, y, a, l, w, c, r, vein=True):
    k = .78 + r.random() * .42; n = 7; L = [(x + cos(a) * l * t / n + sg * -sin(a) * w * sin(pi * (t / n) ** .8), y + sin(a) * l * t / n + sg * cos(a) * w * sin(pi * (t / n) ** .8)) for sg, R in ((1, range(n + 1)), (-1, range(n, -1, -1))) for t in R]
    d.polygon(L, fill=col(c, k)); H = L[:n + 1] + [(x + cos(a) * l * t / n, y + sin(a) * l * t / n) for t in range(n, -1, -1)]; d.polygon(H, fill=col(c, k * 1.16))
    if vein: d.line([(x, y), (x + cos(a) * l * .9, y + sin(a) * l * .9)], fill=col(c, k * .72), width=max(1, int(w * .14)))
def sheet():
    S = C * K; out = Image.new('RGBA', (C * 4, C * 4))
    for name, i in CELL.items():
        r = np.random.default_rng(i + 5); im = Image.new('RGBA', (S, S)); d = ImageDraw.Draw(im); c = S / 2; R = lambda a, b: r.uniform(a, b); bg = '#6f7a4c'
        def sprigs(n, ln, wd, cols, count, length, twig='#5d4a33', fan=2 * pi, a0=0, root=(c, c)):
            for q in range(n):
                a = a0 + fan * (q + R(-.3, .3)) / n; L = length * R(.72, 1); P = [(root[0] + cos(a + .25 * sin(t * 2 + q)) * L * t, root[1] + sin(a + .25 * sin(t * 2 + q)) * L * t) for t in np.linspace(0, 1, 12)]; d.line(P, fill=col(twig, R(.8, 1.2)), width=int(S * .007))
                for t in range(count): u = .18 + .82 * t / count; x, y = P[min(11, int(u * 11))]; leaf(d, x, y, a + (1 if t % 2 else -1) * R(.5, 1.0) + R(-.2, .2), ln * R(.7, 1.1), wd * R(.8, 1.1), cols[int(r.random() * len(cols))], r)
        if name == 'olive': bg = '#8f9a78'; sprigs(13, S * .13, S * .016, ['#a3ae8c', '#8c9a70', '#b9c2a6', '#75845a', '#99a67c'], 15, S * .47)
        elif name == 'broad': bg = '#55742f'; sprigs(11, S * .13, S * .038, ['#6c8f3a', '#587a30', '#83a548', '#4a6a2a'], 11, S * .45)
        elif name == 'oleander': bg = '#4f6e3a'; sprigs(10, S * .16, S * .02, ['#5d7f42', '#4a6a35', '#719254'], 11, S * .46); [[d.ellipse([x + cos(a) * S * .02 - S * .018, y + sin(a) * S * .02 - S * .018, x + cos(a) * S * .02 + S * .018, y + sin(a) * S * .02 + S * .018], fill=col('#e884a2', R(.85, 1.1))) for a in np.arange(0, 6.2, 1.25)] for x, y in [(R(.15, .85) * S, R(.15, .85) * S) for _ in range(22)]]
        elif name == 'fig': bg = '#5b7a36'; sprigs(8, S * .17, S * .07, ['#6b8b3e', '#557531', '#84a252'], 7, S * .43)
        elif name == 'vine': bg = '#6d8c35'; sprigs(8, S * .13, S * .06, ['#7fa03c', '#658632', '#98b452', '#b0a048'], 8, S * .44)
        elif name == 'scrub': bg = '#8d8a5a'; sprigs(16, S * .07, S * .012, ['#9c9a68', '#84824e', '#b5ad7c', '#767748'], 16, S * .46)
        elif name == 'dry': bg = '#b09a62'; sprigs(18, S * .08, S * .008, ['#c9b27a', '#a8905a', '#d8c592'], 12, S * .47, '#8a7048')
        elif name == 'acacia': bg = '#7e8d4e'; sprigs(15, S * .05, S * .010, ['#8a9a55', '#728443', '#a0ac6c'], 30, S * .47)
        elif name == 'cypress': bg = '#3f5a35'; sprigs(15, S * .06, S * .013, ['#4a6a3c', '#3a5630', '#5c7c49'], 24, S * .47)
        elif name == 'fern': bg = '#5c7a3a'; sprigs(7, S * .09, S * .02, ['#6e9044', '#58783a', '#86a858'], 24, S * .48)
        elif name == 'almond':
            bg = '#e6bfca'
            for q in range(9):
                a = 2 * pi * q / 9 + R(-.2, .2); L = S * .45 * R(.7, 1); d.line([(c, c), (c + cos(a) * L, c + sin(a) * L)], fill=col('#5b4236'), width=int(S * .012))
                for t in range(11):
                    u = .15 + .85 * t / 11; x, y = c + cos(a) * L * u + R(-1, 1) * S * .05, c + sin(a) * L * u + R(-1, 1) * S * .05; k = R(.9, 1.06); e = S * R(.022, .032); b = R(0, 2)
                    for p in range(5): w = b + p * 2 * pi / 5; d.ellipse([x + cos(w) * e - e * .82, y + sin(w) * e - e * .82, x + cos(w) * e + e * .82, y + sin(w) * e + e * .82], fill=col('#ffdfe7' if r.random() < .7 else '#fff2f3', k))
                    d.ellipse([x - e * .36, y - e * .36, x + e * .36, y + e * .36], fill=col('#c9587c'))
        elif name == 'palm':   # one half-metre of frond: the rib up the middle, leaflets both ways; laid end to end along the leaf
            bg = '#5f7a3a'; d.line([(c, 0), (c, S)], fill=col('#a89a58'), width=int(S * .03))
            for q in range(17):
                y = S * (1.04 - q / 16)
                for sg in (1, -1): leaf(d, c, y + R(-4, 4), -pi / 2 + sg * R(.85, 1.02), S * R(.52, .60), S * .019, ['#6c8a42', '#58763a', '#82a04e', '#94a65a'][int(r.random() * 4)], r)
        elif name in ('grass', 'wheat', 'reed', 'poppy'):
            cols = {'grass': ['#7f9a4a', '#98ab5c', '#6a863c', '#b4b46c'], 'wheat': ['#dcbb66', '#c9a24e', '#ebd28a', '#b8924a'], 'reed': ['#8a9a55', '#a5ab66', '#6f8446'], 'poppy': ['#88a04e', '#6f8a40', '#9cb060']}[name]; bg = cols[0]
            for q in range({'grass': 90, 'wheat': 70, 'reed': 34, 'poppy': 60}[name]):
                x = S * R(.12, .88); h = S * R(.55, .98) * (1 - .5 * abs(x / S - .5)); lean = R(-.2, .2) + (x / S - .5) * .5; k = R(.75, 1.15); w = S * {'grass': .010, 'wheat': .006, 'reed': .014, 'poppy': .007}[name]; P = [(x + lean * h * t * t, S - h * t) for t in np.linspace(0, 1, 9)]; cc = cols[int(r.random() * len(cols))]
                d.polygon([(p[0] - w * (1 - t * .85), p[1]) for p, t in zip(P, np.linspace(0, 1, 9))] + [(p[0] + w * (1 - t * .85), p[1]) for p, t in zip(P[::-1], np.linspace(1, 0, 9))], fill=col(cc, k)); ex, ey = P[-1]
                if name == 'wheat': [leaf(d, ex + R(-3, 3) - lean * 20 * u, ey + u * 22 * K / 4 * 2, -pi / 2 + R(-.5, .5), S * .045, S * .007, '#e8c978', r, False) for u in range(6)]
                if name == 'reed' and q % 3 == 0: [leaf(d, ex, ey + u * 12, -pi / 2 + R(-.7, .7), S * .06, S * .006, '#b9a27a', r, False) for u in range(8)]
                if name == 'poppy' and q % 3 == 0: e = S * R(.022, .034); cc = ['#d8321e', '#e0452a', '#f2e6c8', '#8d5fb0'][int(r.random() * 4)]; d.ellipse([ex - e, ey - e * .8, ex + e, ey + e * .8], fill=col(cc, R(.85, 1.1))); d.ellipse([ex - e * .3, ey - e * .1, ex + e * .3, ey + e * .4], fill=col('#2a1a18'))
        im = im.resize((C, C), Image.LANCZOS); a = np.asarray(im, float); al = a[..., 3:]; b = np.array(col(bg)[:3]); rgb = np.where(al > 8, a[..., :3], b)  # a full ground colour behind, so no dark rim shows at the edges
        out.paste(Image.fromarray(np.concatenate([rgb, np.clip(al * 1.15, 0, 255)], -1).astype('uint8'), 'RGBA'), ((i % 4) * C, (i // 4) * C))
    return out
def uvcell(n, m=.012): i = CELL[n]; x, y = (i % 4) / 4, 1 - (i // 4) / 4; return x + m / 4, y - .25 + m / 4, x + (1 - m) / 4, y - m / 4   # u0 v0 u1 v1, v up

class Plant:
    """points, leaf places and colours of one plant, root at 0 0 0, z up. part 0 is bark, 1 is leaf"""
    def __init__(s, seed=0): s.v, s.n, s.uv, s.c, s.f = [], [], [], [], []; s.r = np.random.default_rng(seed + 77); s.top = 1
    def R(s, a=0, b=1): return s.r.uniform(a, b)
    def limb(s, P, r0, r1, c=(.36, .27, .19), seg=6):
        P = np.array(P, float); b = len(s.v)
        for i, p in enumerate(P):
            t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; t /= np.linalg.norm(t) + 1e-9; u = np.cross(t, (0, 0, 1) if abs(t[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); w = np.cross(t, u); q = r0 + (r1 - r0) * i / (len(P) - 1)
            for a in range(seg): m = u * cos(a * 2 * pi / seg) + w * sin(a * 2 * pi / seg); s.v.append(p + m * q); s.n.append(m); s.uv.append((-1, -1)); k = .8 + .4 * s.R(); s.c.append((c[0] * k, c[1] * k, c[2] * k))
        for i in range(len(P) - 1):
            for a in range(seg): z = (a + 1) % seg; x = b + i * seg; s.f += [(x + a, x + z, x + seg + z), (x + a, x + seg + z, x + seg + a)]
    def card(s, o, u, v, cell, ao=1, normal=None, tint=(1, 1, 1)):
        """a leaf square: o its corner, u and v its sides"""
        o, u, v = (np.array(q, float) for q in (o, u, v)); b = len(s.v); n = np.cross(u, v); n = n / (np.linalg.norm(n) + 1e-9) if normal is None else np.array(normal); u0, v0, u1, v1 = uvcell(cell)
        for p, q in ((o, (u0, v0)), (o + u, (u1, v0)), (o + u + v, (u1, v1)), (o + v, (u0, v1))): s.v.append(p); s.n.append(n); s.uv.append(q); s.c.append(tuple(ao * t for t in tint))
        s.f += [(b, b + 1, b + 2), (b, b + 2, b + 3)]
    def puff(s, c, r, n, cell, size, squash=.8, mid=None, low=.45):
        """a ball of leaves: squares facing about, lit as if it were round"""
        c = np.array(c, float); mid = c if mid is None else np.array(mid)
        for i in range(n):
            z = 1 - 2 * (i + .5) / n; a = i * 2.39996 + s.R(0, .6); q = math.sqrt(1 - z * z); d = np.array((cos(a) * q, sin(a) * q, z)); p = c + d * np.array((r, r, r * squash)) * s.R(.55, 1); e = size * s.R(.8, 1.2); m = d + s.r.normal(size=3) * .55; m /= np.linalg.norm(m); u = np.cross(m, (0, 0, 1) if abs(m[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); w = np.cross(m, u); t = s.R(0, 6.28); u, w = u * cos(t) + w * sin(t), w * cos(t) - u * sin(t)
            out = (p - mid); out = out / (np.linalg.norm(out) + 1e-9); ao = low + (1 - low) * min(1, max(0, .5 + .5 * out[2])) ** .8; s.card(p - (u + w) * e / 2, u * e, w * e, cell, ao * s.R(.88, 1.1), out * .75 + d * .25)
def olive(k=0, h=3.2, cell='olive', bark=(.40, .35, .29), thick=.13, wide=1.0):
    p = Plant(k); a0 = p.R(0, 6); P = [(0, 0, -.1)]; 
    for i in range(1, 5): P.append((P[-1][0] + p.R(-.1, .1), P[-1][1] + p.R(-.1, .1), h * .09 * i))
    p.limb(P, thick * h / 3.2 * 1.5, thick * .8, bark, 7); top = P[-1]; mid = (top[0], top[1], h * .62)
    for i in range(5): a = a0 + i * 1.26 + p.R(-.3, .3); R = h * .26 * wide * p.R(.8, 1.1); e = (top[0] + cos(a) * R, top[1] + sin(a) * R, h * p.R(.58, .76)); p.limb([top, ((top[0] + e[0]) / 2 + p.R(-.1, .1), (top[1] + e[1]) / 2 + p.R(-.1, .1), (top[2] + e[2]) / 2 + .06), e], thick * .6, .025, bark, 5); p.puff(e, h * .2, 13, cell, h * .21, .75, mid)
    p.puff((top[0], top[1], h * .82), h * .22, 15, cell, h * .22, .7, mid); p.top = h; return p
def almond(k=0, h=2.9): return olive(k + 20, h, 'almond', (.30, .21, .18), .10, .9)
def oak(k=0, h=4.0): return olive(k + 40, h, 'broad', (.33, .27, .20), .16, 1.1)
def fig(k=0, h=2.6): return olive(k + 60, h, 'fig', (.48, .43, .36), .11, 1.15)
def acacia(k=0, h=3.6):
    p = Plant(k + 80); b = (.34, .25, .18)
    for i in range(3):
        a = i * 2.1 + k; e = (cos(a) * h * .30, sin(a) * h * .30, h * p.R(.74, .84)); p.limb([(0, 0, -.1), (cos(a) * .12, sin(a) * .12, h * .3), (e[0] * .6, e[1] * .6, h * .6), e], .11, .03, b, 5)
        for q in range(3): w = a + (q - 1) * 1.0; f = (e[0] + cos(w) * h * .17, e[1] + sin(w) * h * .17, e[2] + p.R(-.05, .12)); p.puff(f, h * .2, 11, 'acacia', h * .24, .26, (f[0], f[1], f[2] - h * .5), .6)
    p.top = h; return p
def cypress(k=0, h=6.0):
    p = Plant(k + 100); p.limb([(0, 0, -.1), (0, 0, h * .3)], .10, .08, (.33, .25, .19), 6)
    for i in range(54): t = i / 53; z = h * (.07 + .92 * t); r = h * .085 * min(1, (1 - t) * 1.5 + .05) * min(1, .55 + t * 5); a = i * 2.4; e = h * .13 * (1 - t * .55); d = np.array((cos(a), sin(a), .28)); u = np.array((-sin(a), cos(a), 0)); w = np.array((-cos(a) * .25, -sin(a) * .25, 1.0)); p.card(d * r * .8 + (0, 0, z) - u * e / 2 - w * e * .35, u * e, w * e, 'cypress', (.5 + .5 * t) * p.R(.85, 1.1), d)
    p.top = h; return p
def palm(k=0, h=6.0, n=19):
    p = Plant(k + 120); a = k * 2.1; b = h * .07; P = [(cos(a) * b * t * t, sin(a) * b * t * t, h * t - .1 * (t == 0)) for t in np.linspace(0, 1, 15)]; seg = 7
    for i in range(14): q = P[i], P[i + 1]; r = .17 - .05 * i / 14; p.limb([q[0], q[1]], r * .86, r * 1.18, (.42, .33, .23), seg)   # the cut stubs of old leaves stand out ring by ring
    c = np.array(P[-1])
    for i in range(n):
        q = i * 2.39996 + k; lev = i / n; up = 1.15 - 1.75 * lev; L = h * .40 * p.R(.9, 1.08) if h > 4 else h * .5; d = np.array((cos(q), sin(q), 0)); sd = np.array((-sin(q), cos(q), 0)); M = 5; W = L * .17; pts = [c + d * L * (t * (1 - .12 * t)) + np.array((0, 0, L * (up * t - (.55 + .5 * lev) * t * t))) for t in np.linspace(.02, 1, M + 1)]
        for j in range(M):
            A, B = pts[j], pts[j + 1]; w0, w1 = (W * (.45 + 1.1 * sin(pi * min(1, t * .78 + .2))) for t in (j / M, (j + 1) / M)); u0, v0, u1, v1 = uvcell('palm'); um = (u0 + u1) / 2; drop = np.array((0, 0, -.42)); b0 = len(p.v); nn = np.array((d[0] * .3, d[1] * .3, .9)); ao = (1 - .5 * lev) * (.62 + .38 * (j + 1) / M)
            for s_, ue in ((-1, u0), (1, u1)): 
                b0 = len(p.v)
                for pt, uv in ((A, (um, v0)), (A + (sd * s_ + drop) * w0, (ue, v0)), (B + (sd * s_ + drop) * w1, (ue, v1)), (B, (um, v1))): p.v.append(pt); p.n.append(nn + sd * s_ * .35); p.uv.append(uv); p.c.append((ao, ao * (1 - .08 * lev), ao * (1 - .25 * lev)))
                p.f += [(b0, b0 + 1, b0 + 2), (b0, b0 + 2, b0 + 3)]
    for i in range(3): e = c + np.array((cos(i * 2.1 + k) * .22, sin(i * 2.1 + k) * .22, -.45)); p.limb([c, e, e + (0, 0, -.3)], .05, .11, (.50, .26, .10), 5)
    p.top = h; return p
def tuft(k=0, h=.5, cell='grass', n=5):
    p = Plant(k + 140)
    for i in range(n): a = i * pi / n + p.R(-.2, .2); w = h * 1.15; o = np.array((p.R(-.12, .12), p.R(-.12, .12), -.02)) * h * 2; u = np.array((cos(a), sin(a), 0)) * w; p.card(o - u / 2, u, (p.R(-.1, .1) * h, p.R(-.1, .1) * h, h), cell, p.R(.85, 1.1), (0, 0, 1))
    p.top = h; return p
def shrub(k=0, h=.9, cell='scrub'): p = Plant(k + 160); p.puff((0, 0, h * .42), h * .5, 15, cell, h * .62, .75, (0, 0, 0), .5); p.top = h; return p
def vine(k=0, h=1.1): p = Plant(k + 180); p.limb([(0, 0, -.05), (.05, 0, h * .5), (0, .05, h * .8)], .045, .03, (.33, .24, .17), 5); p.puff((0, 0, h * .78), h * .42, 11, 'vine', h * .55, .6, (0, 0, h * .3)); p.top = h; return p
MAKE = dict(olive=olive, almond=almond, oak=oak, fig=fig, acacia=acacia, cypress=cypress, palm=palm, vine=vine, shrub=shrub, grass=tuft, **{n: (lambda c, h0: lambda k=0, h=h0: tuft(k, h, c))(c, h0) for n, c, h0 in (('wheat', 'wheat', .7), ('reed', 'reed', 1.5), ('flowers', 'poppy', .42), ('drygrass', 'dry', .45))}, oleander=lambda k=0, h=1.3: shrub(k, h, 'oleander'), fern=lambda k=0, h=.6: shrub(k, h, 'fern'))
if __name__ == '__main__': sheet().save(sys.argv[1], quality=88, method=6, alpha_quality=90, exact=True)
