"""The carvings of Susa, drawn as heights: the moulded bricks of Inshushinak's temple, the stone of the law, and the stones the kings of Elam carried home.
Every figure is drawn in its own units, feet at z 0 and crown at z 1, and gives back how far it stands out of the wall. Nothing here needs Blender.
"""
import numpy as np
F32 = np.float32
S = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))


class Relief:
    """Rounded shapes laid one over another; the highest wins."""
    def __init__(k, u, z): k.u, k.z, k.h = u, z, np.zeros_like(u)
    def top(k, h, on=None): k.h = np.maximum(k.h, h if on is None else np.where(on, h, 0)); return k
    def limb(k, a, b, ra, rb, h, base=0., flat=1.):
        """A tapering limb from a to b."""
        dx, dz = b[0] - a[0], b[1] - a[1]; t = np.clip(((k.u - a[0]) * dx + (k.z - a[1]) * dz) / (dx * dx + dz * dz + 1e-9), 0, 1); r = ra + (rb - ra) * t; d = np.hypot(k.u - a[0] - t * dx, k.z - a[1] - t * dz) / r
        return k.top(base + h * np.clip(1 - d ** 2, 0, 1) ** (.5 * flat), d < 1)
    def path(k, pts, radii, h, base=0.):
        for i in range(len(pts) - 1): k.limb(pts[i], pts[i + 1], radii[i], radii[i + 1], h, base)
        return k
    def oval(k, c, rx, rz, h, turn=0., base=0., p=.5):
        x, z = k.u - c[0], k.z - c[1]; ca, sa = np.cos(turn), np.sin(turn); d = np.hypot((x * ca + z * sa) / rx, (-x * sa + z * ca) / rz); return k.top(base + h * np.clip(1 - d * d, 0, 1) ** p, d < 1)
    def shape(k, pts, h, soft=.012, base=0.):
        """A flat shape with a rolled edge. pts run round its outline."""
        P = np.array(pts, float); u, z = k.u, k.z; inside = np.zeros(u.shape, bool); d = np.full(u.shape, 9., F32)
        for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)):
            dx, dy = x1 - x0, y1 - y0; t = np.clip(((u - x0) * dx + (z - y0) * dy) / (dx * dx + dy * dy + 1e-12), 0, 1); d = np.minimum(d, np.hypot(u - x0 - t * dx, z - y0 - t * dy))
            if y0 != y1: inside ^= ((y0 > z) != (y1 > z)) & (u < (x1 - x0) * (z - y0) / (y1 - y0) + x0)
        return k.top(base + h * np.sqrt(np.clip(1 - (1 - np.clip(d / soft, 0, 1)) ** 2, 0, 1)), inside)
    def cut(k, m, d): k.h = np.where(m, np.maximum(k.h - d, 0), k.h); return k
    def groove(k, v, on, d, w=.35):
        """Fine parallel lines: v counts them, on says where."""
        k.h = np.where(on, k.h - d * np.clip(1 - np.abs((v % 1) - .5) / w, 0, 1), k.h); return k


def crown(r, y, w, h=.030):
    """The horned cap that says a god is a god: three pairs of horns one above another, meeting over the brow."""
    r.shape([(-w * .80, y - .004), (w * .80, y - .004), (w * .62, y + .080), (w * .26, y + .102), (-w * .26, y + .102), (-w * .62, y + .080)], h * .85, .010)
    for i in range(3):
        for s in (-1, 1): z = y + .006 + i * .024; q = w * (1.10 - .17 * i); r.path([(s * .006, z + .004), (s * q * .55, z - .003), (s * q * .95, z + .010), (s * q * .92, z + .034)], [.0085, .0085, .0070, .003], .012, h)
    r.oval((0, y + .106), .013, .013, h * 1.1)

def face(r, y, w, beard):
    """A broad face looking straight out, with great eyes."""
    r.shape([(-w, y + .066), (w, y + .066), (w * .96, y + .020), (w * .42, y - .022), (0, y - .036), (-w * .42, y - .022), (-w * .96, y + .020)], .034, .016)
    r.path([(0, y + .050), (0, y + .012)], [.0050, .0088], .014, .033)                                                  # nose
    for s in (-1, 1):
        r.path([(s * .008, y + .054), (s * w * .55, y + .0605), (s * w * .92, y + .050)], [.0045, .0050, .003], .007, .034); r.oval((s * w * .48, y + .039), .0125, .0072, .009, base=.033)
    r.oval((0, y - .006), .013, .0045, .007, base=.033)
    if beard:
        r.shape([(-w * .98, y + .022), (w * .98, y + .022), (w * .86, y - .085), (w * .44, y - .128), (-w * .44, y - .128), (-w * .86, y - .085)], .030, .010); on = (np.abs(r.u) < w * .9) & (r.z < y - .012) & (r.z > y - .13)
        r.groove(r.u / .0125, on, .009); r.groove((r.z + .004 * np.cos(r.u * 500)) / .021, on, .006, .3); r.oval((0, y - .006), .013, .0045, .007, base=.033)


def palm(u, z):
    """The date palm the figures guard: a scaled trunk, a fan of combed leaves, two hanging bunches."""
    r = Relief(u, z); t = np.clip(z / .66, 0, 1); w = .030 - .008 * t + .012 * np.exp(-z * 22); r.top(.034 * np.sqrt(np.clip(1 - (u / w) ** 2, 0, 1)), (np.abs(u) < w) & (z > 0) & (z < .67))
    q = z / .036 + np.abs(u) * 14; r.groove(q, (np.abs(u) < w) & (z < .66), .012, .30)
    for i, (a, l) in enumerate(((1.45, .27), (1.12, .30), (.76, .31), (.40, .30), (.05, .27), (-.32, .22))):
        for s in (-1, 1):
            P = []; x, y = 0., .655; b = a
            for j in range(9): P.append((s * x, y)); x += np.cos(b) * l / 8; y += np.sin(b) * l / 8; b -= .19 + .03 * i
            f = Relief(u, z); f.path(P, [.012, .022, .027, .029, .029, .027, .022, .015, .006], .020, .004 + .002 * (i % 2)); on = f.h > .003; f.groove((s * u * .4 + z * np.sign(.2 + 0 * z)) / .0145, on, .009, .4); f.path(P, [.0045] * 9, .011, .018); r.top(np.maximum(f.h, 0))
    for s in (-1, 1):
        r.path([(s * .02, .63), (s * .075, .610)], [.006, .005], .02, .01); c = (s * .078, .560); r.oval(c, .030, .058, .034); on = np.hypot((u - c[0]) / .030, (z - c[1]) / .058) < 1; r.groove(u / .014, on, .008, .4); r.groove((z + u * s * .4) / .015, on, .008, .4)
    r.shape([(-.075, 0), (.075, 0), (.050, .030), (-.050, .030)], .034, .012); return np.maximum(r.h, 0)

def bullman(u, z):
    """A man to the waist, a bull below, his hands on the tree at his side (towards +u)."""
    r = Relief(u, z)
    # the bull's legs, walking towards the tree
    for x, dx in ((-.050, -.030), (.040, .045)):
        r.path([(x, .440), (x + dx * .4, .330)], [.066, .050], .034); r.path([(x + dx * .4, .330), (x + dx * .4 - .032, .185)], [.046, .026], .032); r.path([(x + dx * .4 - .032, .185), (x + dx, .055)], [.025, .019], .030); r.shape([(x + dx - .026, .0), (x + dx + .044, .0), (x + dx + .026, .050), (x + dx - .020, .056)], .036, .010); r.oval((x + dx * .4 - .036, .190), .022, .022, .032)
    r.path([(-.105, .455), (-.155, .400), (-.160, .250), (-.150, .190)], [.012, .010, .009, .010], .020); r.oval((-.150, .165), .018, .036, .026); on = np.hypot((u + .150) / .018, (z - .165) / .036) < 1; r.groove(u / .010, on, .008)
    # a man's chest and arms
    r.shape([(-.078, .425), (.078, .425), (.092, .52), (.118, .650), (.130, .705), (.060, .735), (-.060, .735), (-.130, .705), (-.118, .650), (-.092, .52)], .038, .034); r.oval((0, .535), .012, .008, -.006, base=.036)
    for s in (-1, 1): r.oval((s * .052, .655), .046, .030, .010, base=.034)
    r.shape([(-.088, .425), (.088, .425), (.086, .458), (-.086, .458)], .046, .008); r.groove(z / .011, (np.abs(u) < .086) & (z > .425) & (z < .458), .006)                                   # belt
    r.path([(.122, .690), (.180, .600), (.245, .655)], [.033, .026, .019], .038, .006); r.oval((.262, .668), .024, .017, .032, .5, .010)                                                 # the near hand, high on the trunk
    r.path([(-.122, .690), (-.160, .585), (-.060, .545)], [.033, .027, .022], .038, .014); r.path([(-.060, .545), (.120, .520), (.240, .505)], [.022, .019, .017], .034, .018); r.oval((.258, .503), .024, .016, .032, 0, .012)
    # the head: bull's ears, curls on the shoulders
    for s in (-1, 1):
        r.path([(s * .052, .835), (s * .092, .842), (s * .112, .830)], [.013, .016, .004], .026)
        for a in (0, 1): r.oval((s * (.070 + .010 * a), .775 - .036 * a), .026, .024, .030); m = np.hypot(u - s * (.070 + .010 * a), z - .775 + .036 * a); r.groove(m / .011, m < .024, .009)
    face(r, .815, .050, True); crown(r, .880, .068); return np.maximum(r.h, 0)

def goddess(u, z):
    """Lama, who speaks for people to the god: a long flounced robe, her hands before her breast."""
    r = Relief(u, z); a = np.abs(u); w = np.interp(z, [0, .02, .10, .42, .56, .70, .735], [.118, .116, .104, .078, .074, .100, .060]); body = .040 * np.clip(1 - (a / w) ** 4, 0, 1) ** .5; r.top(body, (a < w) & (z > .035) & (z < .735))
    on = (a < w) & (z > .035) & (z < .47); v = (z + .030 * (u / .1) ** 2) / .062; step = v % 1; r.h = np.where(on, r.h * (1.12 - .34 * step), r.h); r.groove(u / .0115 + .5 * np.floor(v), on, .0055, .4)     # flounces, each pleated
    for s in (-1, 1):
        r.oval((s * .036, .014), .024, .016, .034); r.path([(s * .090, .690), (s * .112, .585), (s * .030, .600)], [.030, .025, .019], .034, .014); r.path([(s * .030, .600), (s * .016, .660)], [.019, .012], .030, .024)
        for q in range(4): r.oval((s * (.058 + .004 * q), .815 - .026 * q), .019, .016, .030)
    for q in range(4): r.path([(-.044 + .006 * q, .728 - .013 * q), (0, .716 - .015 * q), (.044 - .006 * q, .728 - .013 * q)], [.0055] * 3, .008, .040)                                     # her necklaces
    face(r, .815, .043, False); crown(r, .880, .064); return np.maximum(r.h, 0)


def wedges(u, z, line=.11, size=.055, seed=1, share=.94):
    """Rows of cuneiform between ruled lines, cut in: 0 to 1. Marks, not a text."""
    R = np.random.default_rng(seed); out = np.zeros_like(u); lo, hi, z0, z1 = u.min(), u.max(), z.min(), z.max(); du = u[0, 1] - u[0, 0]; dz = z[1, 0] - z[0, 0]
    for i in range(int((z1 - z0) / line)):
        y = z1 - (i + .5) * line; x = lo + size * .3
        while x < hi - size * .5:
            if R.random() < share:
                for _ in range(R.integers(2, 5)):
                    a = (0, -np.pi / 2, -np.pi / 4)[R.integers(3)]; l = size * R.uniform(.55, .95); cx, cy = x + R.uniform(0, size * .5), y + R.uniform(-.25, .28) * line; dx, dy = np.cos(a), np.sin(a); i0, i1 = np.clip([int((cy - l - z0) / dz), int((cy + l - z0) / dz) + 2], 0, u.shape[0]); j0, j1 = np.clip([int((cx - l - lo) / du), int((cx + l - lo) / du) + 2], 0, u.shape[1])
                    if i1 <= i0 or j1 <= j0: continue
                    U, Z = u[i0:i1, j0:j1] - cx, z[i0:i1, j0:j1] - cy; t = (U * dx + Z * dy) / l; d = np.abs(-U * dy + Z * dx); wd = size * (.24 * np.clip(1 - t * 2.6, 0, 1) + .055); out[i0:i1, j0:j1] = np.maximum(out[i0:i1, j0:j1], np.where((t > 0) & (t < 1), np.clip(1 - d / wd, 0, 1), 0))
            x += size * R.uniform(.9, 1.35)
    return out


def profile(r, x, z, s, way, h=.050, beard=.24):
    """A head seen from the side, looking towards way (+1 right, -1 left): brow, nose and lips, a combed square beard on the chest, hair bound at the neck."""
    q = lambda a, b: (x + way * a * s, z + b * s)
    r.shape([q(-.055, .060), q(-.030, .085), q(.030, .085), q(.056, .060), q(.058, .030), q(.086, -.004), q(.062, -.014), q(.066, -.030), q(.056, -.046), q(.030, -.065), q(-.040, -.060), q(-.062, .0)], h, .030 * s)
    r.path([q(-.062, .02), q(-.080, -.030), q(-.062, -.060)], [.034 * s, .038 * s, .026 * s], h * .9); r.oval(q(-.012, .005), .014 * s, .022 * s, .010, base=h * .9); r.path([q(.024, .024), q(.056, .020)], [.008 * s, .006 * s], .010, h * .9)
    b = [q(-.022, -.010), q(.012, -.030), q(.056, -.040), q(.068, -.075), q(.074, -beard), q(-.010, -beard - .012), q(-.034, -.080)]; f = Relief(r.u, r.z); f.shape(b, h * 1.12, .016 * s); on = f.h > .01; f.groove(f.u / (.021 * s), on, .010, .3); f.groove((f.z + .006 * s * np.cos(f.u / s * 300)) / (.034 * s), on & (f.z > z - beard * s * .72), .008, .3); r.top(f.h)


def judge(u, z):
    """The top of the stone of the law: the sun god Shamash on his throne, giving the rod and ring to Hammurabi, who stands with a hand to his mouth. u -.5 to .5, z 0 to 1."""
    r = Relief(u, z)
    # Shamash, seated, facing left
    r.shape([(.10, .06), (.42, .06), (.42, .40), (.10, .40)], .030, .02); r.groove(z / .075, (u > .11) & (u < .41) & (z > .08) & (z < .39), .012, .25); r.shape([(.00, .0), (.44, .0), (.44, .055), (.00, .055)], .034, .015)
    r.shape([(.10, .055), (.20, .055), (.215, .30), (.38, .36), (.36, .50), (.14, .49), (.075, .40)], .052, .03); on = (r.h > .035) & (u > .07) & (u < .37) & (z > .06) & (z < .49); r.groove((z + u * .35) / .058, on, .012, .3)
    r.shape([(.16, .47), (.36, .47), (.37, .70), (.29, .76), (.19, .74)], .055, .035); r.path([(.30, .69), (.20, .57), (.06, .60)], [.045, .036, .024], .040, .030); r.path([(.05, .50), (.05, .72)], [.010, .010], .03, .02)
    m = np.hypot(u - .015, z - .63); r.top(.045 * np.clip(1 - ((m - .042) / .012) ** 2, 0, 1) ** .5, np.abs(m - .042) < .012)
    profile(r, .235, .825, 1., -1)
    for i in range(4): r.path([(.17 + .012 * i, .885 + .026 * i), (.235, .880 + .026 * i), (.300 - .012 * i, .892 + .026 * i)], [.010, .014, .010], .022, .035)
    for s, x in ((-1, .22), (1, .36)):
        for q in range(3): r.path([(x - (.05 if s < 0 else 0), .73 + .01 * q), (x + s * (.10 + .01 * q), .80 + .05 * q)], [.010, .006], .018, .008)
    # the king, standing, facing right
    r.shape([(-.40, .0), (-.17, .0), (-.17, .40), (-.15, .66), (-.22, .745), (-.33, .74), (-.40, .60)], .050, .035); r.groove((u - z * .10) / .050, (u > -.39) & (u < -.17) & (z > .02) & (z < .55), .010, .3); r.path([(-.38, .56), (-.17, .42)], [.016, .016], .018, .046)
    r.path([(-.27, .69), (-.13, .585), (-.105, .755)], [.040, .030, .018], .036, .026); r.path([(-.32, .68), (-.27, .50), (-.13, .49)], [.040, .034, .024], .036, .034); profile(r, -.255, .815, 1., 1); r.shape([(-.318, .870), (-.192, .870), (-.196, .925), (-.225, .950), (-.285, .950), (-.314, .925)], .056, .030); r.shape([(-.328, .848), (-.184, .848), (-.180, .884), (-.328, .884)], .068, .014)
    r.shape([(-.42, -.02), (.46, -.02), (.46, .004), (-.42, .004)], .040, .008); return np.maximum(r.h, 0)


def climber(r, x, z, s, face_=1, king=False, spear=True):
    """A soldier (or the king) going up the mountain."""
    q = lambda a, b: (x + face_ * a * s, z + b * s)
    r.path([q(.0, .50), q(.16, .30), q(.10, .02)], [.075 * s, .055 * s, .032 * s], .035); r.path([q(-.02, .50), q(-.10, .25), q(-.18, .0)], [.075 * s, .052 * s, .032 * s], .030); r.path([q(.09, .01), q(.19, .015)], [.026 * s, .02 * s], .03); r.path([q(-.19, .0), q(-.09, .0)], [.026 * s, .02 * s], .03)
    r.shape([q(-.13, .30), q(.17, .27), q(.12, .54), q(.17, .76), q(.05, .84), q(-.12, .80), q(-.09, .56)], .042, .06 * s); r.path([q(-.09, .54), q(.12, .54)], [.022 * s] * 2, .012, .034); r.path([q(.13, .74), q(.24, .60), q(.32, .70)], [.045 * s, .035 * s, .026 * s], .036, .01); r.path([q(-.10, .75), q(-.20, .58), q(-.06, .50)], [.045 * s, .035 * s, .026 * s], .036, .01); r.oval(q(.045, .885), .062 * s, .075 * s, .045); r.oval(q(.070, .825), .040 * s, .050 * s, .042); r.oval(q(.03, .945), .075 * s, .045 * s, .045)
    if king:
        for e in (-1, 1): r.path([q(.03 + e * .03, .955), q(.03 + e * .11, .97), q(.03 + e * .13, 1.07)], [.022 * s, .018 * s, .006 * s], .03, .02)
        r.path([q(.08, .84), q(.10, .70)], [.045 * s, .02 * s], .03, .02); r.path([q(.30, .52), q(.38, .92)], [.012 * s, .012 * s], .022, .01)
    elif spear: r.path([q(.33, .30), q(.36, 1.22)], [.013 * s, .010 * s], .022, .004)

def victory(u, z):
    """Naram-Sin's stone, carved in Akkad and carried to Susa with the other: the king climbs, his men climb behind him, and the stars stand over a mountain. u -.5 to .5, z 0 to 1."""
    r = Relief(u, z); r.shape([(.20, .40), (.43, .40), (.335, .80)], .050, .03); r.groove((z + np.abs(u - .335) * 1.7) / .055, r.h > .02, .010, .3)
    for i in range(3): r.path([(-.50, .10 + .17 * i), (-.10, .20 + .17 * i), (.18, .24 + .17 * i)] if i < 2 else [(-.36, .455), (-.06, .505), (.20, .52)], [.012] * 3, .020)
    climber(r, -.02, .515, .25, king=True); r.path([(.14, .56), (.22, .515)], [.035, .026], .03); r.path([(.22, .52), (.29, .60)], [.02, .012], .03)
    for x, z0 in ((-.36, .15), (-.16, .20), (-.34, .315), (-.13, .37)): climber(r, x, z0, .155)
    climber(r, .10, .265, .16, spear=False); climber(r, .08, .055, .155); climber(r, -.14, .03, .155); climber(r, .33, .23, .15, -1, spear=False); climber(r, .30, .045, .15, -1, spear=False)
    for x, y in ((-.03, .895), (.08, .900)):
        m = np.hypot(u - x, z - y); th = np.arctan2(z - y, u - x); r.top(.035 * S((.034 * (.62 + .38 * np.cos(th * 8)) - m) / .010))
    return np.maximum(r.h, 0)


if __name__ == '__main__':      # a quick look at all of them, lit from the upper right
    import sys, cv2
    def show(f, x0, x1, z0, z1, n): u, z = np.meshgrid(np.linspace(x0, x1, int(n * (x1 - x0) / (z1 - z0))), np.linspace(z0, z1, n)); h = f(u, z) * n / (z1 - z0); gx, gz = np.gradient(cv2.GaussianBlur(h.astype(F32), (0, 0), 1.2)); L = (gz * -.62 + gx * -.5 + .62) / np.sqrt(1 + gx ** 2 + gz ** 2); return (np.clip(L, 0, 1) * 255)[::-1].astype(np.uint8)
    pair = lambda u, z: np.maximum(bullman(u, z), palm(u - .31, z)); im = [show(pair, -.22, .62, -.02, 1.02, 900), show(goddess, -.18, .18, -.02, 1.02, 900), show(judge, -.52, .52, -.05, 1.02, 900), show(victory, -.55, .55, 0, 1.05, 900)]
    cv2.imwrite(sys.argv[1], np.hstack(im))
