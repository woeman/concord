"""The great buildings of Iran, from their real plans and proportions. Each function fills a Model; see make.py."""
from kit import *

def crenels(m, x0, x1, y, z, n, w, h, d, mat, k=.4):
    for i in range(n): m.box(x0 + (x1 - x0) * (i + .5) / n, y, z, w, d, h, mat, k=k)
def minaret(m, x, y, z, h, r, mat='star', cap='turq'):
    m.lathe(x, y, z, [(r, 0), (r * .86, h * .74)], 14, mat, around=3)
    m.lathe(x, y, z + h * .74, [(r * .86, 0), (r * 1.1, h * .02), (r * 1.2, h * .045), (r * 1.5, h * .06), (r * 1.5, h * .075), (r * 1.4, h * .075), (r * 1.4, h * .12), (r * 1.3, h * .12), (r * 1.3, h * .08), (r * .7, h * .08)], 14, 'cobalt', around=3)
    m.lathe(x, y, z + h * .82, [(r * .7, 0), (r * .66, h * .1), (r * .95, h * .115), (r * .95, h * .13)], 12, mat, around=2); m.dome(x, y, z + h * .945, r * .8, h * .06, cap, 12, 5, around=2)
def pishtaq(m, x, y, z, w, h, d, face='star', inner='cobalt', border='glaze', half=True, brick='brickpale'):
    """the great portal: a tall frame, a deep half domed arch and tiers of hanging niches"""
    with m.at(x, y, z):
        a = arch(w * .62, h * .5, h * .82, 9, base=0); e = w * .5
        m.slab(rect(-e, 0, e, h), [a], .02, face, k=.32, edge=False, jamb=border); 
        with m.at(0, -.009, 0): m.slab(rect(-e * .8, 0, e * .8, h * .9), [arch(w * .64, h * .505, h * .83, 9)], .012, inner, k=.3, edge=True)
        with m.at(0, -.012, 0):
            for q in (-1, 1): m.box(q * w * .345, .006, 0, w * .035, .02, h * .56, 'glaze', k=.12)
            for q, ww in ((h * .915, w * .84), (h * .985, w * 1.03)): m.box(0, .01, q, ww, .035, h * .022, 'glaze', k=.12)
        for q in (-1, 1): m.box(q * (w * .5 - w * .095), d / 2 + .02, 0, w * .19, d, h * .999, brick, k=.4)
        m.box(0, d / 2 + .02, h * .83, w * .62, d, h * .169, brick, k=.4)
        # the recess: five walls, then a half dome of niches
        n = 7; R = w * .315; P = [(-R * cos(pi * i / n), min(d * .92, R * 1.25 * sin(pi * i / n)) + .02) for i in range(n + 1)]
        for i in range(n):
            (p, q), (r, t) = P[i], P[i + 1]; c = i == n // 2; m.face([(p, q, 0), (r, t, 0), (r, t, h * .5), (p, q, h * .5)], 'star' if not c else inner, k=.26)
            if c:
                with m.at((p + r) / 2, (q + t) / 2 - .012, 0): m.slab(rect(-abs(r - p) * .5, 0, abs(r - p) * .5, h * .34), [arch(abs(r - p) * .62, h * .17, h * .27, 5)], .02, 'turq', k=.2, back='#2a1c12')
        tiers = 4
        for t in range(tiers):
            f0, f1 = 1 - (t / tiers) ** 1.5, 1 - ((t + 1) / tiers) ** 1.5; z0, z1 = h * (.5 + .3 * t / tiers), h * (.5 + .3 * (t + 1) / tiers); f1 = max(f1, .0)
            for i in range(n):
                (p, q), (r, u) = P[i], P[i + 1]; sh = lambda a, b, f: (a * f, (d * .92 + .02) * (1 - f) * .15 + b * f if f < 1 else b); a0, b0 = sh(p, q, f0), sh(r, u, f0); a1, b1 = sh(p, q, f1), sh(r, u, f1); mx = ((a0[0] + b0[0]) / 2 * 1.06, (a0[1] + b0[1]) / 2 * 1.08 + .006)
                m.face([(*a0, z0), (*mx, z0 + (z1 - z0) * .35), (*a1, z1)], 'cobalt' if t % 2 else 'white', k=.2); m.face([(*mx, z0 + (z1 - z0) * .35), (*b0, z0), (*b1, z1)], 'turq' if t % 2 else 'white', k=.2); m.face([(*a1, z1), (*mx, z0 + (z1 - z0) * .35), (*b1, z1)], 'star', k=.2)

def arcade(m, x0, x1, y, z, h, n, d, wall='brickpale', trim='star', tiers=2, back='#3a2a1c', turn=0, k=.4):
    """a wall of pointed niches in one or two storeys"""
    w = (x1 - x0) / n; th = h / tiers
    with m.at((x0 + x1) / 2, y, z, turn):
        L = x1 - x0; holes = [arch(w * .66, t * th + th * .5, t * th + th * .8, 5, base=t * th + th * .1, x=-L / 2 + w * (i + .5)) for t in range(tiers) for i in range(n)]
        m.slab(rect(-L / 2, 0, L / 2, h), holes, d, wall, k=k, back=back, edge=False, jamb=wall)
        for t in range(tiers + 1): m.box(0, d * .1, t * th - (.012 if t else 0), L, d * .3 + .012, .018, trim, k=.16)
        m.face([(-L / 2, 0, h), (L / 2, 0, h), (L / 2, d, h), (-L / 2, d, h)], wall, k=k)

def isfahan():
    """The Shah Mosque: portal and twin minarets, court with four halls, and the great turquoise dome turned towards Makkah"""
    m = Model('isfahan'); m.box(0, .1, 0, 2.02, 1.7, .03, 'stone', k=.5, bev=.008)
    arcade(m, -.92, -.27, -.5, .03, .27, 5, .05); arcade(m, .27, .92, -.5, .03, .27, 5, .05)
    pishtaq(m, 0, -.6, .03, .54, .62, .2)
    for q in (-1, 1): m.box(q * .235, -.47, .03, .09, .09, .6, 'brickpale', k=.4); minaret(m, q * .235, -.5, .62, .5, .038)
    # the court: a pool, four walls of niches, and rows of small domes on the roofs
    m.box(0, .1, .03, .34, .28, .018, 'marble', k=.3); m.box(0, .1, .046, .29, .23, .004, 'water', k=.6)
    for q in (-1, 1):
        m.box(q * .69, .2, .03, .5, 1.3, .24, 'brickpale', 'mudpale', k=.3)
        with m.at(q * .435, .1, .03, q * pi / 2 * -1): arcade(m, -.42, .42, 0, 0, .25, 6, .03, tiers=1); pishtaq(m, 0, -.03, 0, .26, .36, .08)
        for i in range(6):
            for j in range(2): m.lathe(q * (.6 + j * .2), -.28 + i * .19, .27, [(.08, 0), (.076, .02), (.056, .048), (.024, .066), (0, .071)], 12, 'mudpale', k=.3)
    with m.at(0, -.2, .03, pi): arcade(m, -.4, .4, 0, 0, .25, 6, .03, tiers=1)
    m.box(0, -.3, .03, .82, .16, .24, 'brickpale', 'mudpale', k=.3)
    # the prayer hall behind: its own portal, drum and dome
    pishtaq(m, 0, .5, .03, .5, .58, .18)
    for q in (-1, 1): minaret(m, q * .215, .6, .6, .4, .032)
    m.box(0, .86, .03, .78, .52, .4, 'brickpale', k=.4); m.prism([(cos(pi / 8 + i * pi / 4) * .36, .86 + sin(pi / 8 + i * pi / 4) * .36) for i in range(8)], .43, .07, 'hazarbaf', k=.3)
    m.lathe(0, .86, .5, [(.29, 0), (.285, .13)], 32, 'cobalt', around=8); m.ring(0, .86, .5, .285, .014, .018, 32, 'glaze', .2); m.ring(0, .86, .615, .28, .016, .022, 32, 'glaze', .2)
    for i in range(16):
        a = i * pi / 8
        with m.at(cos(a) * .2885, .86 + sin(a) * .2885, .53, a + pi / 2): m.slab(rect(-.03, 0, .03, .08), [arch(.036, .04, .066, 4, .008)], .006, 'turq', k=.12, back='#20303c', edge=False)
    m.dome(0, .86, .635, .285, .4, 'turq', 40, 14, .1, .12, around=6); return m, 1024

def persepolis():
    """The terrace: double stair, Gate of All Nations, the hall of columns and the tall doorways of Darius's palace"""
    m = Model('persepolis'); T = .2; m.box(.05, .1, 0, 2.3, 1.5, T, 'greystone', 'marble', k=.42, bev=.012)
    # the double reversing stair on the front
    for q in (-1, 1):
        for i in range(12): m.box(-.62 + q * (.04 + (11 - i) * .032), -.72, 0, .032, .12, T * (i + 1) / 12, 'marble', k=.3)
    m.box(-.62, -.72, 0, .046, .12, T, 'marble', k=.3)
    for i in range(20): m.box(-1.02 + i * .108, -.632, T, .05, .028, .03, 'marble', k=.3); m.box(-1.02 + i * .108, -.632, T + .03, .026, .028, .018, 'marble', k=.3)
    def column(x, y, h, whole=True, r=.026):
        m.lathe(x, y, T, [(r * 2.1, 0), (r * 2.1, .012), (r * 1.8, .02), (r * 1.55, .05), (r * 1.25, .056), (r * 1.25, .066), (r, .07)], 14, 'marble', k=.2)
        m.lathe(x, y, T + .07, [(r, 0), (r * .86, h)], 20, 'marble', k=.3, plan=lambda a: 1 - .07 * (round(a / (2 * pi) * 20) % 2)); z = T + .07 + h
        if not whole: m.lathe(x, y, z, [(r * .86, 0), (r * .5, .008), (0, .012)], 8, 'marble', k=.2); return
        m.lathe(x, y, z, [(r * .9, 0), (r * 1.4, .014), (r * 1.1, .028), (r * 1.1, .05), (r * 1.5, .06), (r * 1.5, .07)], 12, 'marble', k=.2)
        # two kneeling bulls, back to back
        with m.at(x, y, z + .068, 0, 1.45):
            m.box(0, 0, 0, .075, .034, .03, 'marble', k=.2)
            for q in (-1, 1):
                m.tube([(0, 0, .024), (q * .036, 0, .026), (q * .052, 0, .034)], .02, 'marble', 8); m.tube([(q * .046, 0, .034), (q * .058, 0, .062), (q * .062, 0, .07)], .016, 'marble', 7, r1=.013); m.tube([(q * .056, 0, .07), (q * .084, 0, .054)], .0125, 'marble', 7, r1=.008)
                for p in (-1, 1): m.tube([(q * .058, p * .008, .076), (q * .062, p * .019, .086), (q * .068, p * .014, .098)], .004, 'marble', 5, r1=.0015); m.tube([(q * .044, p * .014, .012), (q * .064, p * .014, .006)], .008, 'marble', 5)
            m.box(0, 0, .046, .05, .05, .014, 'marble', k=.2)
    # the hall of a hundred feet: thirteen columns still stand; the rest are stumps and bases
    m.box(.32, .2, T, 1.12, .92, .045, 'marble', k=.4, bev=.006); stand = {(0, 0), (1, 0), (3, 0), (5, 0), (0, 1), (2, 1), (4, 1), (1, 2), (5, 2), (0, 3), (3, 3), (4, 3), (2, 4), (5, 4), (1, 4)}
    with m.at(0, 0, .045):
        for i in range(6):
            for j in range(5): s = (i, j) in stand; column(-.1 + i * .168, -.13 + j * .168, .56 if s else .02 + .12 * rnd(i * 7 + j) ** 2, s)
    # Gate of All Nations: two bulls in front, two winged men behind
    for y, wing in ((-.42, 0), (-.12, 1)):
        for q in (-1, 1):
            x = -.62 + q * .115; m.box(x, y, T, .085, .2, .43, 'stone', k=.25)
            for p in (-1,):
                m.tube([(x, y - .1, T + .17), (x, y - .13, T + .2)], .04, 'marble', 8); m.tube([(x, y - .125, T + .2), (x, y - .15, T + .27)], .029, 'marble', 8, r1=.024); m.tube([(x, y - .145, T + .285), (x, y - .185, T + .265)], .021, 'marble', 7, r1=.013)
                for r in (-1, 1): m.tube([(x + r * .022, y - .125, T), (x + r * .022, y - .125, T + .17)], .012, 'marble', 6)
                if wing:
                    m.lathe(x, y - .15, T + .295, [(.021, 0), (.024, .03), (.02, .034)], 8, 'marble', k=.2)
                    for r in (-1, 1):
                        for f in range(5): m.box(x + r * .0445, y - .06 + f * .026, T + .15 + f * .012, .008, .024, .15 + f * .016, 'marble', k=.2)
        m.box(-.62, y, T + .43, .34, .21, .035, 'stone', k=.25); m.box(-.62, y - .004, T + .465, .38, .24, .026, 'marble', k=.25, bev=.006)
    for q in (-.7, -.54): column(q, -.27, .4)
    # the palace of Darius: door and window frames of polished stone standing without their walls
    for i in range(6):
        for y in (.44, .68):
            x = -.92 + i * .1
            if rnd(i, y) > .86: continue
            for q in (-1, 1): m.box(x + q * .026, y, T, .018, .045, .2, 'greystone', k=.2)
            m.box(x, y, T + .2, .078, .05, .02, 'greystone', k=.2); m.box(x, y, T + .22, .09, .06, .018, 'greystone', k=.2, bev=.005)
    for i in range(16): m.box(-.95 + rnd(i) * 1.9, -.5 + rnd(i, 1) * .3, T, .03 + rnd(i, 2) * .05, .03 + rnd(i, 3) * .03, .02 + rnd(i, 4) * .02, 'marble', k=.2, turn=rnd(i, 5) * 3) if not (-.85 < -.95 + rnd(i) * 1.9 < -.4) else None
    return m, 1024

def azadi():
    """The Azadi Tower: four sweeping legs that rise and close into a fluted tower, white marble with turquoise in the vaults"""
    m = Model('azadi'); m.lathe(0, 0, 0, [(1.0, 0), (1.0, .02), (0, .02)], 48, 'marble', k=.5); m.lathe(0, 0, .02, [(.82, 0), (.82, .012), (0, .012)], 48, '#8fae5c'); m.lathe(0, 0, .032, [(.62, 0), (.62, .01), (0, .01)], 48, 'marble', k=.4)
    H = 1.62; W0, D0 = .62, .4; W1, D1 = .2, .165
    def half(z):  # half width and half depth of the outside at height z
        t = z / H; e = (1 - min(1, t / .62)) ** 2.3; return W1 + (W0 - W1) * e, D1 + (D0 - D1) * e
    N = 26; arch_top = .72
    def inner(z): t = min(1, z / arch_top); return .36 * math.sqrt(max(0, 1 - t ** 1.75)), .25 * math.sqrt(max(0, 1 - t ** 2.6))
    Z = [H * .92 * (i / N) for i in range(N + 1)]
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        for i in range(N):
            z0, z1 = Z[i], Z[i + 1]; (w0, d0), (w1, d1), (a0, b0), (a1, b1) = half(z0), half(z1), inner(min(z0, arch_top)), inner(min(z1, arch_top))
            def f(p, mat, k=.4): q = [(sx * x, sy * y, z + .042) for x, y, z in p]; m.face(q if sx * sy > 0 else q[::-1], mat, k=k)
            # outer faces in vertical ribs that catch the light
            for c in range(4):
                u0, u1 = c / 4, (c + 1) / 4; r = .010 * (1 if c % 2 else 0); fx = lambda a, w, u: a + (w - a) * u
                f([(fx(a0, w0, u1), d0 + r, z0), (fx(a0, w0, u0), d0 + r, z0), (fx(a1, w1, u0), d1 + r, z1), (fx(a1, w1, u1), d1 + r, z1)], 'marble')
                f([(w0 + r, fx(b0, d0, u0), z0), (w0 + r, fx(b0, d0, u1), z0), (w1 + r, fx(b1, d1, u1), z1), (w1 + r, fx(b1, d1, u0), z1)], 'marble')
            if z0 < arch_top - .001:  # inside of the vault
                f([(a0, d0, z0), (a0, b0 * .4, z0), (a1, b1 * .4, z1), (a1, d1, z1)], 'plainturq' if z0 > .42 else 'marble', .3); f([(w0, b0, z0), (a0 * .5, b0, z0), (a1 * .5, b1, z1), (w1, b1, z1)][::-1], 'plainturq' if z0 > .42 else 'marble', .3)
    # crown: stepped slabs and slit windows
    top = H * .92 + .042; m.box(0, 0, top, W1 * 2.06, D1 * 2.1, .035, 'marble', k=.3, bev=.008); m.box(0, 0, top + .035, W1 * 1.86, D1 * 1.84, .05, 'marble', k=.3); m.box(0, 0, top + .085, W1 * 2.0, D1 * 2.0, .03, 'marble', k=.3, bev=.008)
    for q in (-1, 1):
        for i in range(5):
            for j in range(3): m.box((i - 2) * .06, q * (D1 + .006), top - .5 + j * .15, .016, .02, .11, 'plainturq' if i % 2 == 0 else '#33475a', k=.1)
        for i in range(3): m.box(q * (W1 + .006), (i - 1) * .08, top - .5, .02, .018, .4, 'plainturq', k=.1)
    # lattice bracing over the arch, front and back
    for q in (-1, 1):
        for i in range(7): a = (i - 3) * .042; m.tube([(a, q * (half(.72)[1] + .012), .78 + abs(i - 3) * -.02), (a * .6, q * (half(1.0)[1] + .012), 1.04)], .006, 'marble', 4)
    for i in range(24):
        a = i * pi / 12 + .13
        if abs(cos(a)) > .3 and abs(sin(a)) > .3: m.lathe(cos(a) * .72, sin(a) * .72, .03, [(.03, 0), (.036, .03), (.02, .06), (0, .075)], 7, '#5f8a3e')
    return m, 1024

def soltaniyeh():
    """The mausoleum of Oljaitu: an octagon of brick, a gallery under the roof, eight small minarets and a turquoise double dome"""
    m = Model('soltaniyeh'); c8 = lambda r, o=pi / 8: [(cos(o + i * pi / 4) * r, sin(o + i * pi / 4) * r) for i in range(8)]
    m.prism(c8(.74), 0, .035, 'stone', k=.3); R = .54; ap = R * cos(pi / 8); w = 2 * R * sin(pi / 8); H = .62; m.prism(c8(R - .035), .03, H, 'hazarbaf', 'brickpale', k=.4)
    for i in range(8):
        with m.at(0, 0, .035, i * pi / 4):
            with m.at(0, -ap, 0):
                big = i % 2 == 0; m.slab(rect(-w / 2, 0, w / 2, H), [arch(w * .52, H * .36, H * .58, 8, .0)] + [arch(w * .19, H * .76, H * .9, 5, H * .68, x) for x in (-w * .29, 0, w * .29)], .06, 'hazarbaf', k=.36, back='#3b2a1c', edge=False, jamb='cobalt'); 
                with m.at(0, -.006, 0): m.slab(rect(-w * .34, 0, w * .34, H * .64), [arch(w * .53, H * .365, H * .585, 8)], .01, 'star' if big else 'cobalt', k=.18)
                for z in (H * .655, H * .945): m.box(0, 0, z, w * 1.0, .03, .02, 'glaze', k=.1)
                for t in range(3): m.box(0, -.004 - t * .008, H + t * .012 - .02, w * (1 + t * .02), .05, .013, 'turq' if t % 2 else 'brickpale', k=.12)
    for x, y in c8(R * .985): m.lathe(x, y, H - .02, [(.052, 0), (.05, .17), (.062, .18), (.062, .195)], 12, 'plainturq', around=3); m.dome(x, y, H + .175, .046, .05, 'plainturq', 10, 4, around=3)
    m.lathe(0, 0, H + .03, [(.45, 0), (.44, .1)], 40, 'cobalt', around=10); m.ring(0, 0, H + .12, .435, .018, .022, 40, 'glaze', .2); m.dome(0, 0, H + .14, .425, .56, 'plainturq', 44, 14, .03, .1, around=9); return m, 1024

def qabus():
    """The Gonbad-e Qabus: ten sharp flanges of brick rising to a cone, on its green mound"""
    m = Model('qabus'); m.hill(0, 0, .82, .15, 'grass', 3, 30, 6, 1.1, .1, .46); f = lambda a: 1 + .19 * (1 - 2 * abs((a / (2 * pi) * 10) % 1 - .5)) * 1.6 - .1
    m.lathe(0, 0, .14, [(.3, 0), (.3, .05), (.262, .055), (.25, 1.12)], 60, 'brick', k=.28, plan=f); m.lathe(0, 0, 1.245, [(.262, 0), (.262, .02)], 60, 'brickpale', k=.2, plan=f); m.lathe(0, 0, 1.262, [(.2, 0), (.288, .004), (.3, .012), (.3, .05), (.285, .056)], 40, 'brickpale', k=.2)
    for z in (.62, 1.2): m.lathe(0, 0, z, [(.262, 0), (.264, .03)], 60, 'brickpale', k=.14, plan=f)
    m.lathe(0, 0, 1.316, [(.288, 0), (.0, .56)], 40, 'brickpale', k=.22)
    with m.at(0, -.275, .14): m.slab(rect(-.075, 0, .075, .26), [arch(.09, .13, .2, 6)], .06, 'brickpale', k=.16, back='#2a1c12')
    for i in range(9): a = 3.6 + i * .74; m.cypress(cos(a) * .66, sin(a) * .62, .03, .3 + .1 * rnd(i), i) if abs(cos(a)) > .35 or sin(a) > 0 else None
    return m, 1024

def windcatcher(m, x, y, z, w, h, mat='mudpale', turn=0):
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, w, h * .56, mat, k=.3, taper=.96); m.box(0, 0, h * .54, w * 1.06, w * 1.06, h * .03, mat, k=.3)
        for i in range(4):
            with m.at(0, 0, h * .57, i * pi / 2):
                with m.at(0, -w * .48, 0): n = 4; m.slab(rect(-w * .48, 0, w * .48, h * .37), [arch(w * .15, h * .27, h * .32, 3, h * .03, (j - 1.5) * w * .22) for j in range(n)], w * .16, mat, k=.3, back='#33241a', edge=False)
        m.box(0, 0, h * .94, w * 1.12, w * 1.12, h * .035, mat, k=.3); m.box(0, 0, h * .975, w * .98, w * .98, h * .025, mat, k=.3)

def yazd():
    """The front of Amir Chakhmaq with its twin minarets, a domed cistern with four windcatchers, and the mud roofs of the old town"""
    m = Model('yazd'); m.box(0, .15, 0, 2.3, 1.5, .02, 'mudpale', k=.6, bev=.006)
    for q in (-1, 1):
        for t, (w, h0) in enumerate(((.56, .02), (.56, .2))): arcade(m, q * .4 - .26, q * .4 + .26, -.42, h0, .18, 5, .06, tiers=1, trim='glaze'); m.box(q * .4, -.3, h0, .52, .14, .178, 'brickpale', k=.3)
    pishtaq(m, 0, -.46, .02, .3, .58, .13)
    for q in (-1, 1): m.box(q * .118, -.39, .02, .07, .1, .56, 'brickpale', k=.3); minaret(m, q * .118, -.4, .58, .62, .03)
    for x, y, r in ((-.72, .3, .24),):
        m.lathe(x, y, .02, [(r * 1.08, 0), (r * 1.05, .07), (r * .98, .08)], 26, 'mud', k=.3); m.lathe(x, y, .1, [(r * .98 * cos(a) ** .9 if a < 1.5 else 0, r * .95 * sin(a)) for a in [i * pi / 2 / 8 for i in range(9)]], 26, 'mud', k=.3)
        for i in range(4): a = pi / 4 + i * pi / 2; windcatcher(m, x + cos(a) * r * 1.22, y + sin(a) * r * 1.22, .02, .1, .62, turn=a)
    k = 0
    for i in range(5):
        for j in range(3):
            x, y = -.28 + i * .29 + rnd(k) * .04, .02 + j * .28 + rnd(k, 1) * .04; w, h = .23 + rnd(k, 2) * .04, .13 + rnd(k, 3) * .1; k += 1; m.box(x, y, .02, w, .24, h, 'mud' if k % 3 else 'mudpale', k=.3, bev=.008)
            if k % 2: m.lathe(x, y, h + .018, [(w * .4, 0), (w * .37, .025), (w * .25, .07), (w * .08, .095), (0, .1)], 14, 'mudpale', k=.25)
            else: m.box(x, y, h + .02, w * .9, .21, .02, 'mudpale', '#c9a877', k=.3)
            with m.at(x, y - .122, .02): m.slab(rect(-.045, 0, .045, .1), [arch(.05, .05, .08, 4)], .01, 'mudpale', k=.2, back='#33241a')
            if k in (4, 7, 9, 14): windcatcher(m, x + .03, y + .05, h, .11, .46 + .14 * rnd(k, 5))
    m.prism([(cos(i * pi / 4 + pi / 8) * .115 + .98, sin(i * pi / 4 + pi / 8) * .115 + .5) for i in range(8)], .02, .8, 'mudpale', k=.3, taper=.86)
    for i in range(8):
        with m.at(.98, .5, .56, i * pi / 4):
            with m.at(0, -.1, 0): m.slab(rect(-.036, 0, .036, .22), [arch(.02, .15, .18, 3, .02, q * .017) for q in (-1, 1)], .01, 'mudpale', k=.2, back='#33241a')
    return m, 1024

def bam():
    """Arg-e Bam: a town of mud inside its walls, climbing to the citadel on the rock"""
    m = Model('bam'); m.hill(.1, .42, .62, .36, 'mudred', 5, 34, 8, 1.2, .14, .34); W, D = 1.02, .86
    pts = [(-W, -D * .74), (-W * .5, -D * .8), (0, -D * .82), (W * .5, -D * .8), (W, -D * .74), (W * 1.04, 0), (W, D * .9), (W * .4, D * 1.12), (-W * .4, D * 1.12), (-W, D * .9), (-W * 1.04, 0)]
    for i, (a, b) in enumerate(pts):
        c, d = pts[(i + 1) % len(pts)]; L = math.hypot(c - a, d - b); t = math.atan2(d - b, c - a)
        with m.at((a + c) / 2, (b + d) / 2, 0, t): m.box(0, 0, 0, L, .075, .17, 'mud', k=.35, taper=.96); crenels(m, -L / 2, L / 2, -.022, .165, max(3, int(L / .055)), .03, .026, .02, 'mud')
        m.lathe(a, b, 0, [(.082, 0), (.066, .24), (.072, .25), (.072, .275), (.05, .275)], 14, 'mud', k=.3)
        for j in range(7): q = j * 2 * pi / 7; m.box(a + cos(q) * .058, b + sin(q) * .058, .27, .022, .022, .024, 'mud', turn=q)
    with m.at(0, -.735, 0): m.slab(rect(-.1, 0, .1, .26), [arch(.09, .12, .19, 6)], .09, 'mud', k=.3, back='#33241a'); [m.lathe(q * .13, .02, 0, [(.055, 0), (.046, .28), (.05, .3), (0, .3)], 12, 'mud', k=.3) for q in (-1, 1)]
    k = 0
    for i in range(9):
        for j in range(5):
            x, y = -.84 + i * .21 + (rnd(k) - .5) * .05, -.56 + j * .2 + (rnd(k, 1) - .5) * .05; k += 1
            if math.hypot((x - .1) / .62, (y - .42) / .62) < .93 or (abs(x) < .07 and y < 0): continue
            w, h = .13 + rnd(k, 2) * .05, .07 + rnd(k, 3) * .07; m.box(x, y, 0, w, w * .92, h, 'mud' if k % 2 else 'mudpale', k=.3, bev=.006)
            if k % 3 == 0: m.lathe(x, y, h - .002, [(w * .36, 0), (w * .3, .03), (w * .1, .055), (0, .058)], 10, 'mudpale', k=.2)
            m.face([(x - .014, y - w * .462, 0), (x + .014, y - w * .462, 0), (x + .014, y - w * .462, .045), (x - .014, y - w * .462, .045)], '#33241a')
    with m.at(.1, .44, .34):
        m.box(0, 0, 0, .34, .3, .17, 'mud', k=.35, taper=.95); m.box(-.03, .03, .16, .2, .18, .17, 'mudpale', k=.35, taper=.95); m.box(-.03, .03, .33, .09, .09, .12, 'mudpale', k=.3)
        for x, y, h in ((-.17, -.15, .26), (.17, -.15, .24), (.17, .15, .3), (-.17, .15, .28)): m.lathe(x, y, -.04, [(.056, 0), (.046, h), (.052, h + .01), (.052, h + .035), (.034, h + .035)], 12, 'mud', k=.3)
        crenels(m, -.1, .1, -.2 + .14, .33, 5, .024, .022, .02, 'mudpale'); crenels(m, -.13, .13, -.14, .165, 7, .024, .024, .02, 'mud')
        for q in (-1, 0, 1): m.face([(q * .055 - .014, -.0655, .2), (q * .055 + .014, -.0655, .2), (q * .055 + .014, -.0645, .27), (q * .055 - .014, -.0645, .27)], '#33241a')
    return m, 1024

def ziggurat():
    """Chogha Zanbil: worn stages of red brick, a vaulted stair in the middle of each side, inside its low wall"""
    m = Model('ziggurat'); m.box(0, 0, 0, 1.94, 1.94, .02, 'tan', k=.7)
    for i in range(4):
        with m.at(0, 0, .02, i * pi / 2):
            for q in (-1, 1): m.box(q * .5075, -.93, 0, .795, .05, .07, 'mudred', k=.3)
    L = [(1.42, .1), (1.26, .2), (.94, .24), (.62, .2)]; z = .02
    for w, h in L:
        m.box(0, 0, z, w, w, h, 'brickred', 'mudred', k=.24, taper=.965, bev=.012)
        for i in range(4):  # shallow buttresses that break up each face
            with m.at(0, 0, z, i * pi / 2): [m.box((j - 3) * w * .135, -w * .492, 0, w * .05, .022, h * .9, 'brickred', k=.24, taper=.95) for j in range(7) if j != 3 or w < .7]
        z += h
    for i in range(4):
        with m.at(0, 0, .02, i * pi / 2):
            n = 16
            for j in range(n): t = j / n; m.box(0, -.9 + .42 * t + .02, 0, .15, .42 / n, .03 + .5 * t, 'brickpale', k=.2)
            for q in (-1, 1): m.box(q * .095, -.66, 0, .035, .46, .12, 'brickred', k=.24)
            with m.at(0, -.49, .3): m.slab(rect(-.13, 0, .13, .26), [arch(.12, .12, .2, 6, .0)], .06, 'brickred', k=.2, back='#2f1c12')
    m.box(0, 0, z, .3, .3, .16, 'brickred', 'mudred', k=.2, taper=.95); crenels(m, -.14, .14, -.13, z + .155, 5, .036, .03, .03, 'brickred')
    with m.at(0, -.152, z): m.slab(rect(-.055, 0, .055, .13), [arch(.055, .06, .1, 5)], .02, 'plainturq', k=.14, back='#2f1c12')
    for i in range(7): m.lathe(-.42 + i * .14, -.86, .02, [(.022, 0), (.02, .05), (0, .05)], 8, 'brickpale')
    return m, 1024

def fortress(m, x, y, z, w, d, h, wall, r, towers, k=.3, roof=None):
    """walls, round towers at the given places, battlements and a gate"""
    m.box(x, y, z, w, d, h, wall, roof or wall, k=k, taper=.97)
    for i in range(4):
        with m.at(x, y, z + h - .004, i * pi / 2): a, b = (w, d) if i % 2 == 0 else (d, w); crenels(m, -a / 2 * .95, a / 2 * .95, -b / 2 * .97 + .014, 0, int(a / .06), .034, .034, .022, wall)
    for px, py, hh in towers:
        X, Y = x + px * w / 2, y + py * d / 2; m.lathe(X, Y, z, [(r * 1.14, 0), (r, hh * .8), (r * .98, hh * .86), (r * 1.13, hh * .9), (r * 1.13, hh), (r * .9, hh), (r * .9, hh * .95), (0, hh * .95)], 18, wall, k=k); m.ring(X, Y, z + hh * .8, r * .99, .006, .018, 18, 'brickpale', .15)
        for j in range(8): q = j * pi / 4; m.box(X + cos(q) * r, Y + sin(q) * r, z + hh, .026, .026, .03, wall, turn=q, k=k)

def falak():
    """Falak ol-Aflak above Khorramabad: eight round towers and two courts on a steep rock"""
    m = Model('falak'); m.hill(0, .05, .95, .42, 'crag', 8, 40, 10, .95, .16, .56); T = [(-1, -1, .4), (0, -1.02, .38), (1, -1, .4), (1.02, 0, .37), (1, 1, .42), (0, 1.02, .4), (-1, 1, .44), (-1.02, 0, .38)]
    fortress(m, 0, .06, .39, .78, .56, .27, 'brick', .088, T, roof='mud'); m.box(-.17, .1, .655, .28, .26, .1, 'brickpale', 'mud', k=.3); m.box(.2, .12, .655, .22, .2, .08, 'brickpale', 'mud', k=.3)
    with m.at(.19, -.226, .39): m.slab(rect(-.07, 0, .07, .21), [arch(.07, .1, .16, 6)], .03, 'brickpale', k=.2, back='#2a1c12')
    for i in range(9): t = i / 8; m.box(.2 + .26 * (1 - t), -.27 - .55 * (1 - t), .36 * t ** .8 - .02, .1, .1, .045, 'stone', k=.3, turn=.35)
    for i in range(11): a = 3.35 + i * .56; m.tree(cos(a) * .9, .05 + sin(a) * .86, .0, .19 + .05 * rnd(i), 'leaf', i) if not (4.6 < a < 5.4) else None
    return m, 1024

def alamut():
    """Alamut: the ruined castle of the Assassins along the top of its rock"""
    m = Model('alamut'); m.hill(0, .05, .84, .98, 'redcrag', 12, 48, 18, .74, .24, .36, freq=3.0)
    with m.at(0, .01, -.36, 0, 1.4):
        m.box(-.02, .06, .93, .36, .17, .12, 'rubble', 'tan', k=.25, taper=.96); m.box(.1, .07, 1.04, .13, .13, .13, 'rubble', k=.25, taper=.94); crenels(m, .045, .155, .012, 1.165, 3, .026, .026, .022, 'rubble'); crenels(m, .045, .155, .122, 1.165, 3, .026, .026, .022, 'rubble')
        for x, y, h in ((-.2, -.02, .2), (-.19, .14, .16), (.17, .13, .2)): m.lathe(x, y, .86, [(.052, 0), (.045, h), (.045, h + .012), (0, h)], 12, 'rubble', k=.25)
        for i in range(5): m.box(-.16 + i * .05, -.032, 1.045, .024, .024, .02 + .03 * rnd(i), 'rubble', k=.2)
        with m.at(-.07, -.03, .93): m.slab(rect(-.045, 0, .045, .1), [arch(.045, .045, .075, 5)], .02, 'stone', k=.2, back='#2a1c12')
    for i in range(12): a = 3.2 + i * .52; m.tree(cos(a) * .82, sin(a) * .8, 0, .2 + .06 * rnd(i), 'leaf', i)
    return m, 1024

def takht():
    """Takht-e Soleyman: the deep blue spring lake on its mound, thirty-eight towers of wall and the ruined Ilkhanid arch"""
    m = Model('takht'); r = .8; f = m.hill(0, 0, 1.04, .22, 'tan', 7, 44, 6, .8, .05, .8); m.water([(cos(a) * r * .99, sin(a) * r * .9) for a in [i * pi / 22 for i in range(44)]], .222, 'grass')
    n = 22; W = lambda i: (cos(i * 2 * pi / n + .14) * r * .97, sin(i * 2 * pi / n + .14) * r * .93)
    for i in range(n):
        (a, b), (c, d) = W(i), W(i + 1); L = math.hypot(c - a, d - b)
        if i != 16:
            with m.at((a + c) / 2, (b + d) / 2, .2, math.atan2(d - b, c - a)): m.box(0, 0, 0, L, .045, .1 + .025 * rnd(i), 'stone', k=.25)
        m.lathe(a, b, .19, [(.05, 0), (.045, .14 + .03 * rnd(i, 1)), (0, .145 + .03 * rnd(i, 1))], 12, 'stone', k=.25)
    m.water([(cos(a) * .3 + .02, sin(a) * .23 - .12) for a in [i * pi / 16 for i in range(32)]], .232, 'lake'); m.lathe(.02, -.12, .222, [(.335, 0), (.33, .016), (.3, .016), (.298, .0)], 36, 'marble', k=.2, plan=lambda a: 1 - .2 * abs(sin(a)) ** 1.6)
    with m.at(-.12, .3, .222): m.box(-.115, .06, 0, .1, .13, .44, 'brickred', k=.24, taper=.93); m.box(.115, .06, 0, .1, .13, .33, 'brickred', k=.24, taper=.93); m.slab([(-.165, 0), (.165, 0), (.165, .3), (.09, .31), (.03, .44), (-.165, .45)], [arch(.17, .2, .34, 8)], .035, 'brickred', k=.24)
    for i in range(12): x, y = .1 + (i % 4) * .13, .2 + (i // 4) * .12; m.box(x, y, .222, .1, .02, .03 + .05 * rnd(i), 'rubble', k=.2); m.box(x - .05, y + .05, .222, .02, .1, .03 + .05 * rnd(i, 1), 'rubble', k=.2)
    with m.at(.42, -.08, .222): [m.box(q * .07, 0, 0, .03, .05, .1 + .04 * q, 'stone') for q in (-1, 1)]
    return m, 1024

def bisotun():
    """Bisotun: the cliff with Darius's carved record of his victory, nine bound kings before him, above the spring"""
    m = Model('bisotun')
    def f(u, v):
        x = -1.05 + 2.1 * u; e = 1 - abs(2 * u - 1) ** 2.2; n = fbm(u * 5, v * 2.4, 0, 21); h = (.32 + 1.0 * e * (1 + .3 * noise3(u * 7, 0, 4))) * v; y = .1 + v * .3 + n * .15 - .1 * e; X = x * (1 - .16 * v)
        w = min(1, max(0, (.62 - abs(X + .02)) / .16)) * min(1, max(0, (h - .22) / .12)) * min(1, max(0, (1.02 - h) / .12)); w = w * w * (3 - 2 * w); return (X, y + (-.07 + .03 * n - y) * w, h)  # the masons cut the cliff back to a flat face
    def g(u, v): p = f(1 - u, 1); return (p[0] * (1 - 0 * v), p[1] + v * .55, p[2] * (1 - v) ** 1.1 + fbm(u * 4, v * 3, 0, 5) * .1 * sin(v * pi))
    m.mesh(f, 64, 34, 'crag', uv=(3, 2)); m.mesh(g, 64, 10, 'crag', uv=(3, 1.4))
    with m.at(-.02, -.115, .4):
        m.box(0, .06, 0, .8, .12, .41, 'marble', k=.3); m.box(0, .05, .41, .86, .16, .025, 'stone', k=.2); m.box(0, .05, -.02, .86, .16, .02, 'stone', k=.2)
        for q in (-1, 1): m.box(q * .405, .05, 0, .03, .15, .41, 'stone', k=.2)
        m.face([(-.38, -.002, .2), (.38, -.002, .2), (.38, -.002, .395), (-.38, -.002, .395)], '#9c8c70', k=.3)
        def man(x, h, mat='marble', bow=0): m.lathe(x, -.006, .21, [(.02, 0), (.014, h * .5), (.018, h * .72), (.008, h * .8)], 7, mat, k=.1); m.lathe(x + bow, -.01, .21 + h * .8, [(.008, 0), (.011, h * .09), (.007, h * .17), (0, h * .19)], 7, mat, k=.1)
        man(-.2, .165, 'yellow'); man(-.27, .14); man(-.32, .14)
        for i in range(9): man(-.1 + i * .053, .11, 'marble', -.006)
        m.lathe(.02, -.008, .365, [(.0, -.014), (.02, 0), (0, .014)], 8, 'yellow'); [m.box(.02 + q * .035, -.008, .357, .05, .01, .014, 'yellow') for q in (-1, 1)]
        for i in range(5):
            for j in range(9): m.box(-.3 + i * .15, -.002, .015 + j * .019, .125, .006, .006, '#7d705a', k=.1)
    m.water([(cos(a) * .52, -.74 + sin(a) * .16 * (1 + .2 * sin(3 * a))) for a in [i * pi / 14 for i in range(28)]], .012, 'water')
    for i in range(16): a = i * pi / 8; m.lathe(cos(a) * .56, -.74 + sin(a) * .19, 0, [(.045 + .02 * rnd(i), 0), (.035, .025), (0, .035)], 6, 'crag', k=.2)
    for i, (x, y) in enumerate(((-.82, -.5), (-.68, -.66), (.74, -.58), (.9, -.42), (-.95, -.3), (.62, -.84))): m.tree(x, y, 0, .34 + .1 * rnd(i), 'leaf', i)
    return m, 1024

def ecbatana():
    """Ecbatana as Herodotus told it: seven rings of wall, each with battlements of its own colour, the inmost silver and gold"""
    m = Model('ecbatana'); C = ['#ece6d8', '#3a3638', '#a8322c', '#2f62a8', '#d9812e', '#cdd2d6', '#e3b23c']; R = [.98, .84, .7, .56, .43, .31, .2]
    for i, (r, c) in enumerate(zip(R, C)):
        z = i * .085; m.lathe(0, 0, z - .02 if i else 0, [(r, 0), (r * .985, .13), (r * .985, .15), (r * .94, .15), (r * .94, .11), (0, .11)], 56, 'mudpale' if i < 5 else 'stone', k=.3); n = int(r * 44)
        m.lathe(0, 0, z + .115, [(r * .99, 0), (r * .988, .017)], 56, c)
        for j in range(n): a = j * 2 * pi / n; m.box(cos(a) * r * .965, sin(a) * r * .965, z + .128, .03, r * .055, .034, c, turn=a + pi / 2)
        for j in range(0, 8): a = j * pi / 4 + i * .2; m.lathe(cos(a) * r * .985, sin(a) * r * .985, z - .02 if i else 0, [(.036, 0), (.032, .175), (.037, .18), (.037, .2), (0, .2)], 10, 'mudpale' if i < 5 else 'stone', k=.25, mats=['mudpale' if i < 5 else 'stone', c, c, c]) if r > .3 else None
        if i < 6:
            for j in range(int(r * 13)):
                a = -.4 + j * 2 * pi / int(r * 13) + rnd(j, i); q = r - .07; h = .035 + .02 * rnd(j, i + 9); m.box(cos(a) * q * .97, sin(a) * q * .97, z + .088, .05, .05, h, 'mud', 'mudpale', turn=a, k=.2) if abs(sin(a) + 1) > .1 else None
    z = .59; m.box(0, 0, z, .22, .18, .12, 'stone', 'mudpale', k=.2); m.box(0, .01, z + .12, .25, .2, .015, '#e3b23c'); [m.lathe(-.09 + i * .045, -.105, z, [(.008, 0), (.007, .115), (.012, .12)], 7, '#e3b23c') for i in range(5)]
    for i in range(7):
        with m.at(0, -R[i] * .99, i * .085 - (.02 if i else 0)): m.slab(rect(-.04, 0, .04, .13), [arch(.04, .06, .1, 4)], .012, 'stone', k=.2, back='#33241a')
    return m, 1024

def stepvillage(name, seed, wall, trim, roof, eave=None):
    m = Model(name)
    def slope(x, y): return max(0, (y + .62) * .62)
    def ground(u, v):  # the mountainside: an even slope under the houses, rough and broken round the edges, with a ridge behind
        x, y = -1.1 + 2.2 * u, -.8 + 1.95 * v; half = .92 - .2 * (y + .6); e = min(1, max(0, (half + .22 - abs(x)) / .34)); e = e * e * (3 - 2 * e); n = fbm(x * 2.1, y * 2.1, 0, seed); out = min(1, max(0, (abs(x) - half + .16) / .2)) if y < .56 else 1
        h = slope(x, min(y, .66)) * (1 if y < .66 else max(0, 1 - ((y - .66) / .48) ** 1.6)) + (.2 + .3 * n) * math.exp(-((y - .7) / .17) ** 2); edge = min(1, v * 8, (1 - v) * 6, u * 10, (1 - u) * 10); return (x, y, max(0, (h * e + out * n * .13 * min(1, e * 3 + .3)) * edge) + (.004 if e > .02 else 0))
    m.mesh(ground, 52, 46, 'grass' if eave else 'tan', uv=(2.4, 2.2)); k = 0
    for r in range(6):
        y = -.52 + r * .19; z = slope(0, y - .05) ; n = 8 - (r + 1) // 2; W0 = 1.62 - .17 * r; x0 = -W0 / 2 + .05 * (r % 2) - .02
        for i in range(n):
            w = W0 / n; x = x0 + w * (i + .5); h = .13 + .035 * rnd(k, seed); d = .2; k += 1; m.box(x, y, z - .07, w * .97, d, h + .07, wall, roof, k=.24)
            m.box(x, y, z + h, w * 1.0, d * 1.04, .012, trim if not eave else 'wood', roof, k=.2)
            if eave and k % 2: m.face([(x - w * .55, y - d * .62, z + h + .01), (x + w * .55, y - d * .62, z + h + .01), (x + w * .5, y, z + h + .07), (x - w * .5, y, z + h + .07)], 'brickred', k=.14); m.face([(x + w * .55, y + d * .5, z + h + .01), (x - w * .55, y + d * .5, z + h + .01), (x - w * .5, y, z + h + .07), (x + w * .5, y, z + h + .07)], 'brickred', k=.14); [m.both([(x + q * w * .5, y - d * .55, z + h), (x + q * w * .5, y + d * .45, z + h), (x + q * w * .48, y, z + h + .066)], wall, .24) for q in (-1, 1)]
            for q in (-1, 0, 1):
                if q == 0 and k % 3 == 0: m.box(x, y - d * .5, z, .034, .008, .075, 'wood', k=.1); continue
                m.box(x + q * w * .28, y - d * .5, z + .04, .034, .008, .055, '#efe9da' if eave else '#cfd6d8'); m.box(x + q * w * .28, y - d * .5 - .003, z + .045, .025, .006, .044, '#5a3a24' if eave else '#1f62a8')
            if eave and k % 3 == 0: m.box(x, y - d * .56, z + .036, w * .7, .04, .008, 'wood', k=.1); [m.bush(x + q * .03, y - d * .57, z + .05, .012, '#c8323c' if q else 'leaf', k) for q in (-1, 0, 1)]
    for i in range(12): x, y = -.98 + rnd(i, seed) * 1.96, -.72 + .1 * rnd(i, 3) if i < 8 else .5; m.tree(x, y, 0, .2 + .1 * rnd(i, 2), 'leaf', i) if i < 8 else [m.tree(q * (.78 - .06 * (i - 8)), -.3 + .2 * (i - 8), slope(0, -.34 + .2 * (i - 8)), .17, 'leaf', i) for q in (-1, 1)]
    return m, 1024
def howraman():
    """Howraman: Kurdish stone houses stepping up the valley, each roof the yard of the house above, with blue windows"""
    return stepvillage('howraman', 3, 'rubble', 'stone', 'tan')
def masuleh():
    """Masuleh: ochre houses with carved windows and flower boxes, stacked up a green Caspian hillside"""
    return stepvillage('masuleh', 8, 'yellow', 'wood', 'mud', True)

def asbad():
    """The windmills of Nashtifan: tall mud walls with upright wooden sails that turn about a post, for grinding wheat"""
    m = Model('asbad'); m.hill(0, .1, 1.16, .1, 'tan', 4, 34, 4, 1, .08, .8); n = 6; W = 1.72 / n
    for i in range(n + 1): m.box(-.86 + i * W, .1, .09, .06, .34, .62 + .03 * rnd(i), 'mudpale', k=.35, taper=.94)
    m.box(0, .1, .09, 1.76, .34, .2, 'mud', k=.35, taper=.98); m.box(0, .22, .28, 1.76, .05, .2, 'mud', k=.35)
    for q in (-.02, .22): m.tube([(-.9, q, .7), (.9, q, .71)], .014, 'wood', 6)
    for i in range(n):
        x = -.86 + W * (i + .5); m.tube([(x, .1, .27), (x, .1, .76)], .013, 'wood', 7); a0 = rnd(i) * 1.5; R = W * .4
        for j in range(6):
            a = a0 + j * pi / 3; c, z = cos(a), sin(a)
            for t in (.33, .5, .67): m.tube([(x, .1, t), (x + c * R, .1 + z * R, t)], .005, 'wood', 4)
            for p in range(3): q0, q1 = R * (.34 + p * .23), R * (.34 + p * .23 + .19); m.both([(x + c * q0, .1 + z * q0, .3), (x + c * q1, .1 + z * q1, .3), (x + c * q1, .1 + z * q1, .69), (x + c * q0, .1 + z * q0, .69)], 'wood', .25)
        with m.at(x, -.075, .09): m.slab(rect(-.05, 0, .05, .12), [arch(.055, .055, .09, 4)], .012, 'mudpale', k=.25, back='#33241a')
    for i in range(5):
        x, y = -.76 + i * .38 + .05 * rnd(i), -.52 - .1 * rnd(i, 1); m.box(x, y, 0.02, .19, .17, .12, 'mud', k=.3, bev=.006); m.lathe(x, y, .138, [(.075, 0), (.066, .025), (.04, .055), (0, .066)], 12, 'mudpale', k=.2); m.face([(x - .02, y - .086, .02), (x + .02, y - .086, .02), (x + .02, y - .086, .095), (x - .02, y - .086, .095)], '#33241a')
    for i in range(4): m.lathe(-.3 + i * .16, -.3, .05, [(.028, 0), (.034, .02), (.03, .045), (.012, .06), (0, .06)], 8, 'wool')
    return m, 1024

def camel(m, x, y, z, k=1, turn=0, load='rug1'):
    with m.at(x, y, z, turn, k):
        B = '#b98f58'; m.tube([(-.05, 0, .1), (-.03, 0, .112), (.03, 0, .112), (.052, 0, .102)], .027, B, 8); m.lathe(0, 0, .125, [(.026, 0), (.02, .018), (0, .03)], 8, B)
        m.tube([(.05, 0, .105), (.075, 0, .095), (.092, 0, .125), (.096, 0, .152)], .011, B, 6, r1=.008); m.tube([(.09, 0, .154), (.118, 0, .149)], .0095, B, 6, r1=.006)
        for a in (-.042, .04):
            for q in (-1, 1): m.tube([(a, q * .015, .095), (a + .003, q * .015, .05), (a - .002, q * .015, 0)], .008, B, 5, r1=.0055)
        m.box(0, 0, .118, .05, .064, .028, load, k=.05); [m.box(0, q * .036, .075, .046, .018, .05, load, k=.05) for q in (-1, 1)]

def khan():
    """A Safavid caravanserai: four halls around the court, stables in the corners, and a caravan at the gate"""
    m = Model('khan'); W = 1.5; m.box(0, 0, 0, W + .08, W * .9 + .08, .02, 'stone', k=.4)
    for i in range(4):
        L, D = (W, W * .9) if i % 2 == 0 else (W * .9, W)
        with m.at(0, 0, .02, i * pi / 2):
            m.prism([(-L / 2 + .024, -D / 2 + .024), (L / 2 - .024, -D / 2 + .024), (L / 2 - .26, -D / 2 + .26), (-L / 2 + .26, -D / 2 + .26)], 0, .24, 'brick', 'mudpale', k=.25); arcade(m, -L / 2 + .1, L / 2 - .1, -D / 2 - .006, 0, .24, 10, .03, 'brick', 'brickpale', 1)
            with m.at(0, -D / 2 + .286, 0, pi): arcade(m, -L / 2 + .28, L / 2 - .28, 0, 0, .245, 6, .03, 'brick', 'glaze', 1); pishtaq(m, 0, -.02, 0, .26, .37, .12, 'hazarbaf', 'star', 'glaze')
            for j in range(9): m.lathe(-L / 2 + .14 + j * (L - .28) / 8, -D / 2 + .14, .238, [(.062, 0), (.052, .024), (.028, .042), (0, .047)], 12, 'mudpale', k=.2)
    for x in (-1, 1):
        for y in (-1, 1): m.lathe(x * W / 2, y * W * .45, .0, [(.115, 0), (.1, .29), (.11, .3), (.11, .33), (.09, .33), (0, .32)], 20, 'brick', k=.25); m.ring(x * W / 2, y * W * .45, .24, .1, .008, .03, 20, 'glaze', .12)
    pishtaq(m, 0, -W * .45 - .07, .02, .36, .46, .16, 'hazarbaf', 'star'); m.lathe(0, 0, .02, [(.12, 0), (.12, .035), (.1, .035), (.1, .02)], 8, 'marble', k=.2); m.lathe(0, 0, .036, [(.1, 0), (0, .001)], 8, 'water')
    for i in range(6): camel(m, -.82 + i * .22, -.92 - .03 * rnd(i), 0, 1.15, .1, f'rug{i % 4 + 1}')
    return m, 1024

def damavand():
    """Damavand: the great snow cone over the Caspian forests"""
    m = Model('damavand')
    def f(u, v):
        a = u * 2 * pi; t = 1 - v; q = .11 + .89 * t ** 1.12; n = fbm(cos(a) * q * 2.6, sin(a) * q * 2.6, v * .6, 31, 5); g = 1 - abs(2 * abs(noise3(cos(a) * 2.7, sin(a) * 2.7, v * .5, 7)) - .35) * 1.4; mid = sin(min(1, v * 1.08) * pi) ** .7 if v < .92 else .35
        r = 1.12 * q * (1 + .2 * n * min(1, v * 4 + .25) + .09 * g * mid); return (cos(a) * r, sin(a) * r * .92, 1.42 * v ** 1.04 + .16 * n * mid + (.05 * cos(a - 1) if v == 1 else 0))
    m.mesh(f, 96, 40, 'damavand', uv=(2, 1)); P = [f(i / 96, 1) for i in range(96)]
    for i in range(96): a, b = P[i], P[(i + 1) % 96]; m.face([a, b, (0, 0, 1.38)], '#dfe3e8')
    for i in range(46): a = rnd(i) * 6.28; r = .98 + .2 * rnd(i, 1); m.lathe(cos(a) * r, sin(a) * r * .92, 0, [(.012, 0), (.012, .03), (.062, .035), (.035, .1), (.045, .1), (.02, .165), (.026, .165), (0, .23)], 7, 'leafdark', k=.2)
    m.smooth = 50; return m, 1024

def sabalan():
    """Sabalan above Ardabil, with beehives set out in the summer meadow"""
    m = Model('sabalan')
    def f(u, v):
        x, y = -1.1 + 2.2 * u, -.35 + 1.25 * v; e = min(1, (1 - abs(2 * u - 1)) * 2.4) ** .8 * sin(min(1, v * 1.02) * pi) ** 1.0; pk = math.exp(-((x + .1) ** 2 + (y - .3) ** 2) / .16) * .85 + math.exp(-((x - .5) ** 2 + (y - .34) ** 2) / .09) * .5 + math.exp(-((x + .66) ** 2 + (y - .3) ** 2) / .08) * .42; n = fbm(x * 2.6, y * 2.6, 0, 9); return (x, y, max(0, e * (pk * (1 + .3 * n) + .1 * abs(n))))
    N, M = 56, 34
    for i in range(N):
        for j in range(M):
            c = [(i / N, j / M), ((i + 1) / N, j / M), ((i + 1) / N, (j + 1) / M), (i / N, (j + 1) / M)]; p = [f(*q) for q in c]
            if max(q[2] for q in p) > .012: m.face(p, 'sabalan', uv=[(q[0] * .9, .02 + min(.97, q[2] / .92)) for q in p])
    m.water([(cos(a) * 1.0, -.56 + sin(a) * .34) for a in [i * pi / 20 for i in range(40)]], .008, 'grass')
    for i in range(18):
        x, y = -.62 + (i % 6) * .16, -.72 + (i // 6) * .13; c = ['#e8dcc0', '#4f8fae', '#d9a441', '#e8dcc0', '#7aa56a'][i % 5]; m.box(x, y, .015, .066, .056, .05, c); m.box(x, y, .065, .076, .064, .01, '#d6d3cb'); m.box(x, y - .03, .022, .04, .004, .008, '#33241a')
    for i in range(30): m.bush(-.95 + 1.9 * rnd(i), -.84 + .5 * rnd(i, 1), .01, .012, ['#e3b23c', '#c8506a', '#efe9da'][i % 3], i, seg=5)
    m.smooth = 50; return m, 1024
