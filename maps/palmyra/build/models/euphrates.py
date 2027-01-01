"""The Euphrates and the siege: the Roman camp, Dura-Europos under attack, Zenobia's fortress, Sergiopolis, Mari, Nicephorium, Circesium and a silk caravan.
Plans follow the excavated ones in outline (Halabiye's crooked triangle with the barracks halfway up; Dura's straight desert wall, ramp at its south end;
Resafa's four-sided circuit; Raqqa's horseshoe). Heights, houses, paint and people are our own."""
import os
from stone import *
from PIL import ImageDraw

# ---------- surfaces of this module ----------
def _rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def _mix(a, b, t): return tuple(int(x + (y - x) * t) for x, y in zip(_rgb(a), _rgb(b)))
def _hide(size, base, seam, seed, band=None):
    """goat and calf skins sewn in panels, darker along each seam, with a few patches"""
    S = size * 2; im = Image.new('RGB', (S, S), seam); d = ImageDraw.Draw(im); r = np.random.default_rng(seed); n = 4; u = S / n
    for i in range(n):
        for j in range(n):
            c = tuple(np.clip(np.array(_rgb(base)) * (.88 + .2 * r.random()), 0, 255).astype(int)); x, y = i * u, j * u; d.rectangle([x + 5, y + 5, x + u - 5, y + u - 5], fill=c)
            for q in range(9): z = y + (q + .5) * u / 9; d.line([x - 9, z, x + 9, z], fill=seam, width=4)
            if r.random() > .7: a, b = x + u * (.2 + .4 * r.random()), y + u * (.2 + .4 * r.random()); d.rectangle([a, b, a + u * .26, b + u * .22], fill=tuple(int(v * .86) for v in c), outline=seam, width=4)
    return tx._tint(im.resize((size, size), Image.LANCZOS), seed, .34)
def _stripes(size, cols, seed, n=8):
    im = Image.new('RGB', (size, size)); d = ImageDraw.Draw(im); w = size / n
    for i in range(n): d.rectangle([i * w, 0, (i + 1) * w, size], fill=cols[i % len(cols)])
    for i in range(n): d.line([i * w, 0, i * w, size], fill=_mix(cols[i % len(cols)], '#2a1a10', .5), width=3)
    return tx._tint(im, seed, .22)
def _planks(size, base, dark, n, seed, across=False):
    S = size * 2; im = Image.new('RGB', (S, S), dark); d = ImageDraw.Draw(im); r = np.random.default_rng(seed); w = S / n
    for i in range(n):
        c = np.array(_rgb(base)) * (.8 + .34 * r.random()); d.rectangle([i * w + 4, 0, (i + 1) * w - 4, S], fill=tuple(np.clip(c, 0, 255).astype(int)))
        for _ in range(7): x = i * w + 6 + r.random() * (w - 12); y = r.random() * S; d.line([x, y, x + r.normal() * 4, y + S * .3 * r.random()], fill=tuple(np.clip(c * .78, 0, 255).astype(int)), width=3)
        for y in (S * .1, S * .6): d.ellipse([(i + .5) * w - 6, y - 6, (i + .5) * w + 6, y + 6], fill=dark)
    im = im.rotate(90) if across else im; return tx._tint(im.resize((size, size), Image.LANCZOS), seed, .3)
def _mural(size, field, dado, trim, robes, seed, sky=None):
    """a painted wall: a marbled dado, a border, and a procession of robed people standing side by side (our own design, no portrait)"""
    S = size * 2; im = Image.new('RGB', (S, S), field); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    if sky: d.rectangle([0, 0, S, S * .3], fill=sky)
    d.rectangle([0, S * .74, S, S], fill=dado); n = 6; u = S / n
    for i in range(n): x = i * u; d.rectangle([x + 12, S * .79, x + u - 12, S * .96], outline=trim, width=9); d.polygon([(x + u / 2, S * .81), (x + u * .8, S * .875), (x + u / 2, S * .94), (x + u * .2, S * .875)], fill=field)
    for y in (S * .72, S * .05): d.rectangle([0, y, S, y + 26], fill=trim); [d.ellipse([q * 40 + 8, y + 4, q * 40 + 28, y + 22], fill=dado) for q in range(S // 40 + 1)]
    for i in range(n):
        x = (i + .5) * u; c = robes[i % len(robes)]; t = S * (.2 + .02 * r.random()); d.rectangle([x - u * .05, t + u * .2, x + u * .05, t + S * .07], fill='#b57d53'); d.polygon([(x - u * .2, t + S * .060), (x + u * .2, t + S * .060), (x + u * .32, S * .70), (x - u * .32, S * .70)], fill=c)
        for q in (-.12, .02, .15): d.line([x + u * q, t + S * .16, x + u * q * 1.7, S * .69], fill=tuple(int(v * .7) for v in _rgb(c)), width=7)
        d.ellipse([x - u * .15, t - u * .1, x + u * .15, t + u * .26], fill='#c98f63'); d.pieslice([x - u * .17, t - u * .16, x + u * .17, t + u * .22], 180, 360, fill='#33211c'); d.line([x + u * .2, t + S * .14, x + u * .34, t + S * .22], fill='#c98f63', width=14)
    return tx._tint(im.resize((size, size), Image.LANCZOS), seed, .26)
def _ember(size, seed):
    a = tx._noise(size, 1.1, seed)[..., None]; lo, hi = np.array(_rgb('#f84a00'), float), np.array(_rgb('#ffd650'), float); return Image.fromarray(np.clip(lo + (hi - lo) * a ** 1.5 * 1.3, 0, 255).astype('uint8'))
def _rainwall(size, base, dark, seed, courses=9):
    """mud plaster or mud brick with faint courses and rain streaks running down"""
    a = np.zeros((size, size, 3)) + np.array(_rgb(base), float); r = np.random.default_rng(seed); k = tx._noise(size, 1.4, seed); s = np.repeat(r.random(size // 4), 4)[None, :]; s = (s + np.roll(s, 3, 1) + np.roll(s, 7, 1)) / 3; y = np.arange(size)[:, None] / size
    f = 1 + (k - .5) * .34 - .13 * (s > .58) * np.clip(1 - y * .8, 0, 1) - .12 * (((y * courses + k * .25) % 1) < .09); return Image.fromarray(np.clip(a * f[..., None], 0, 255).astype('uint8'))
def _eu_surfaces(out=TEX):
    n = 512; S = {
        'eu_hide': lambda: _hide(n, '#ecca96', '#94693f', 301), 'eu_hidedark': lambda: _hide(n, '#a8764a', '#553621', 302), 'eu_hidered': lambda: _hide(n, '#b3262b', '#6d1219', 303),
        'eu_redgold': lambda: _stripes(n, ['#a91f27', '#a91f27', '#edb645'], 304, 9), 'eu_bluecream': lambda: _stripes(n, ['#2b4a9b', '#f0e2c4'], 305), 'eu_saffcream': lambda: _stripes(n, ['#e8a21c', '#f6ead0'], 306), 'eu_turqcream': lambda: _stripes(n, ['#1f8f92', '#f0e2c4'], 307), 'eu_purpgold': lambda: _stripes(n, ['#6a2383', '#6a2383', '#e8b03c'], 308, 9), 'eu_redcream': lambda: _stripes(n, ['#b3163c', '#f4e6ca'], 309),
        'eu_plank': lambda: _planks(n, '#9a6e44', '#3f2818', 8, 310), 'eu_plankpale': lambda: _planks(n, '#c29a66', '#6a482b', 8, 311, True), 'eu_rawhide': lambda: _hide(n, '#8d5a3c', '#3f241a', 312),
        'eu_mural': lambda: _mural(n, '#e8cf9a', '#a3352a', '#f3e6c8', ['#f1e7d0', '#b0342c', '#2f6f78', '#d99a34', '#6b3a6e', '#f1e7d0'], 313), 'eu_mural2': lambda: _mural(n, '#a63a2c', '#3a2c33', '#eec56a', ['#f1e7d0', '#e0a63a', '#2f7f83', '#f1e7d0', '#7aa0a8', '#d9773a'], 314),
        'eu_marimural': lambda: _mural(n, '#efe2c2', '#27476b', '#c8862f', ['#b5532d', '#f8f0da', '#2f6c94', '#8a3320', '#f8f0da', '#d39a3a'], 315, '#e2c489'), 'eu_ember': lambda: _ember(n, 316),
        'eu_mud': lambda: _rainwall(n, '#c8915c', '#8d6038', 317), 'eu_mudpale': lambda: _rainwall(n, '#dcb07a', '#a87b4c', 318), 'eu_sparkle': lambda: tx.ashlar(n, '#fbf5e6', '#cdb994', 7, .09, 319), 'eu_sparkplain': lambda: tx.plaster(n, '#fbf3e0', 320, .14, 200), 'eu_silt': lambda: tx.plaster(n, '#8d7a4e', 321, .45), 'eu_bankgreen': lambda: tx.leaves(n, '#7d8f47', '#a7ad5f', '#566a31', 322),
        'eu_crag': lambda: tx.rock(n, '#8d7767', '#bda389', '#5a4a48', 330, .16), 'eu_cragdark': lambda: tx.rock(n, '#5d5155', '#85747a', '#37303a', 331, .1), 'eu_lace': lambda: tx.arabesque(n, '#d8c49c', '#fffaec', '#fffaec', '#b08e5c', 332, 2), 'eu_brickwork': lambda: tx.hazarbaf(n, '#c98350', '#7d4b2c', '#e0a873', '#9a5a36', 333), 'eu_vault': lambda: tx.ashlar(n, '#f1e6cf', '#c0a983', 10, .12, 334),
        'eu_steppe': lambda: tx.plaster(n, '#cf9468', 323, .42), 'eu_gravel': lambda: tx.plaster(n, '#efd2a4', 324, .3, 2200), 'eu_street': lambda: tx.plaster(n, '#d9b27c', 325, .3, 1600),
    }
    os.makedirs(out, exist_ok=True)
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): q = p + f'.{os.getpid()}.png'; f().save(q); os.replace(q, p)
_eu_surfaces()

# ---------- helpers ----------
def _loft(m, rings, mat, seg=8, k=.12, a0=0, a1=2 * pi, grow=1.0, ends=True, pinch=0):
    """a body drawn through rings along the x-z plane: (x, z, half width, half height[, y]). pinch narrows its upper side. a0..a1 draws only part of the way round (a cloth on a back)"""
    full = a1 - a0 > 2 * pi - 1e-6; P = []; N = len(rings); n = seg if full else seg + 1
    for i, q in enumerate(rings):
        a, b = rings[max(0, i - 1)], rings[min(N - 1, i + 1)]; dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1; nx, nz = -dz / L, dx / L; y0 = q[4] if len(q) > 4 else 0; R = []
        for j in range(n): t = a0 + (a1 - a0) * j / seg; s, c = sin(t), cos(t); w = q[2] * grow * (1 - pinch * max(0, s)); R.append((q[0] + nx * q[3] * grow * s, y0 + w * c, q[1] + nz * q[3] * grow * s))
        P.append(R)
    for i in range(N - 1):
        for j in range(seg if full else seg): b = (j + 1) % n if full else j + 1; m.face([P[i][j], P[i][b], P[i + 1][b], P[i + 1][j]], mat, k=k)
    if ends and full: m.face(P[0][::-1], mat, k=k); m.face(P[-1], mat, k=k)
class _Model(Model):
    """the kit's Model, but a thin sheet keeps both its sides: the baker welds equal points and throws away a second face on the same corners, so the back stands a hair behind"""
    def both(s, pts, mat, k=.3, gap=.0012):
        if len(pts) == 4:  # a bent piece must be cut the same way front and back, or the two would cross
            for w in ((0, 1, 2), (0, 2, 3)): s.both([pts[q] for q in w], mat, k, gap)
            return
        P = [Vector(p) for p in pts]; n = Vector((0, 0, 0))
        for i in range(len(P)): n += P[i].cross(P[(i + 1) % len(P)])
        n = n.normalized() * gap / max(1e-6, s.M[-1].to_scale()[0]) if n.length else n; s.face(pts, mat, k=k); s.face([tuple(p - n) for p in P[::-1]], mat, k=k)
def _sheet(m, p, mat, k=.1):
    """a bent piece of cloth seen from both sides; cut the same way front and back, or the two would cross"""
    for w in ((0, 1, 2), (0, 2, 3)): m.both([p[q] for q in w], mat, k=k)
def _limb(m, pts, mat, seg=5, k=.1, cap=False):
    """a round bar whose thickness changes: (x, y, z, r) from one end to the other, open at hidden ends"""
    P = [Vector(p[:3]) for p in pts]; R = []
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))).normalized(); w = t.cross(u); R.append([p + (u * cos(a * 2 * pi / seg) + w * sin(a * 2 * pi / seg)) * pts[i][3] for a in range(seg)])
    for i in range(len(P) - 1):
        for a in range(seg): b = (a + 1) % seg; m.face([R[i][a], R[i][b], R[i + 1][b], R[i + 1][a]], mat, k=k)
    if cap: m.face(R[-1], mat, k=k)
def _bar(m, a, b, r, mat, k=.1, r1=None): _limb(m, [(*a, r), (*b, r if r1 is None else r1)], mat, 4, k)
def _leg(m, pts, mat, seg=5): _limb(m, pts, mat, seg)

def _camel(m, x, y, z, turn=0, k=1, coat='#c8955f', cloth='silkred', bale='silkblue', rest=False, load=True, rider=None, graze=False):
    """a dromedary facing +x, .25 from tail to nose: hump, deep chest, S of the neck, a long-lipped head; saddle cloth and two roped bales. rest: kneeling"""
    dk = '#7d5533'; d = -.064 if rest else 0
    with m.at(x, y, z, turn, k):
        B = [(-.082, .112 + d, .007, .011), (-.070, .110 + d, .021, .024), (-.044, .111 + d, .027, .029), (-.016, .119 + d, .028, .038), (.002, .125 + d, .026, .045), (.020, .118 + d, .027, .037), (.044, .109 + d, .025, .031), (.064, .110 + d, .018, .024), (.077, .113 + d, .009, .012)]
        _loft(m, B, coat, 8, pinch=.34)
        up = -.03 if graze else 0
        _loft(m, [(.056, .108 + d, .017, .020), (.082, .099 + d, .0135, .015), (.104, .110 + d + up * .4, .011, .0125), (.115, .140 + d + up, .0095, .011), (.118, .172 + d + up, .009, .011)], coat, 7, ends=False)
        h = d + up; _loft(m, [(.104, .176 + h, .007, .009), (.116, .182 + h, .0115, .0125), (.132, .179 + h, .0105, .0105), (.149, .171 + h, .0085, .008), (.162, .166 + h, .0065, .0055)], coat, 7)
        for q in (-1, 1): m.tube([(.110, q * .009, .190 + h), (.105, q * .013, .203 + h)], .0035, dk, 4, r1=.0015)
        m.tube([(-.082, 0, .117 + d), (-.094, 0, .095 + d), (-.094, 0, .072 + d)], .0035, dk, 4)
        for q in (-1, 1):
            if rest: _leg(m, [(-.052, q * .024, .045, .019), (-.020, q * .030, .014, .010), (-.070, q * .031, .007, .006)], coat); _leg(m, [(.052, q * .019, .040, .014), (.074, q * .022, .009, .009), (.030, q * .024, .007, .006)], coat)
            else: s = .010 * q; _leg(m, [(-.054, q * .014, .108, .018), (-.050 + s, q * .016, .058, .0085), (-.060 + s * 1.5, q * .016, .010, .0058), (-.058 + s * 1.5, q * .016, 0, .0095)], coat); _leg(m, [(.050, q * .012, .104, .014), (.050 - s, q * .015, .052, .0082), (.049 - s * 1.5, q * .015, .010, .0058), (.051 - s * 1.5, q * .015, 0, .0095)], coat)
        if cloth: _loft(m, [(-.050, .112 + d, .027, .032), B[3], B[4], B[5], (.040, .110 + d, .026, .032)], cloth, 8, .15, -.55, pi + .55, 1.10, pinch=.3); m.tube([(.104, -.011, .160 + h), (.066, -.027, .118 + d), (-.040, -.031, .118 + d)], .0026, '#8f1e33', 4)
        if load:
            for q in (-1, 1):
                with m.at(-.004, q * .046, .088 + d + (.012 if rest else 0), 0, 1, q * .16): _loft(m, [(-.047, .020, .010, .016), (-.040, .020, .018, .023), (.040, .020, .018, .023), (.047, .020, .010, .016)], bale, 8, .15); [_loft(m, [(a - .003, .020, .0195, .0245), (a + .003, .020, .0195, .0245)], '#5d4028', 8, .1, ends=False) for a in (-.022, .022)]
            m.tube([(.030, -.036, .136 + d), (.030, 0, .158 + d), (.030, .036, .136 + d)], .004, 'timber', 4); m.tube([(-.030, -.036, .136 + d), (-.030, 0, .158 + d), (-.030, .036, .136 + d)], .004, 'timber', 4)
        if rider is not None: _rider(m, 0, .168 + d, rider)
def _rider(m, x, z, c, bow=True, k=1.0):
    """someone astride, facing +x, drawing a bow to one side"""
    r = CLOTHES[c % 6]; t = ['#f0e2c4', '#b3163c', '#e8a21c'][c % 3]
    with m.at(x, 0, z, 0, k):
        for q in (-1, 1): _leg(m, [(0, q * .010, .006, .010), (.020, q * .029, -.016, .0075), (.012, q * .032, -.044, .0055)], t, 5)
        m.lathe(0, 0, -.002, [(.015, 0), (.0135, .020), (.016, .038), (.006, .049)], 8, r, k=.1); m.lathe(0, 0, .046, [(.006, 0), (.0105, .009), (.010, .017)], 7, '#b9805a', k=.1); m.lathe(0, 0, .060, [(.0108, 0), (.0118, .004), (.006, .019), (0, .022)], 7, '#8e1f3a' if c % 2 else '#e8a21c', k=.1)
        if bow:
            m.tube([(0, -.014, .038), (.020, -.026, .040)], .0045, r, 5); m.tube([(0, .014, .038), (-.004, .026, .034), (.014, .006, .041)], .0045, r, 5); m.tube([(.022 - abs(a) * .5 if abs(a) > .02 else .026, -.030, .040 + a * 1.2) for a in (-.034, -.018, 0, .018, .034)], .0030, '#5b2f1c', 4); m.box(-.016, .008, .006, .008, .010, .034, 'silkred', k=.05)
        else: m.tube([(0, -.014, .038), (.020, -.012, .020)], .0045, r, 5); m.tube([(0, .014, .038), (.020, .012, .020)], .0045, r, 5)

def _horse(m, x, y, z, turn=0, k=1, coat='#6e4429', mane='#2b1a14', cloth='legionred', graze=False, lod=0, walk=False, rider=None):
    """a light riding horse facing +x, .2 long"""
    s = 6 if lod else 8
    with m.at(x, y, z, turn, k):
        B = [(-.072, .092, .010, .014), (-.060, .092, .023, .024), (-.034, .091, .025, .025), (0, .087, .0235, .0225), (.034, .090, .024, .025), (.056, .096, .017, .023)]; _loft(m, B if not lod else [B[0], B[1], B[3], B[4], B[5]], coat, s)
        N = [(.044, .100, .014, .022), (.066, .112, .011, .017), (.083, .134, .0085, .012)] if not graze else [(.044, .096, .014, .020), (.070, .086, .011, .015), (.088, .062, .0085, .011)]; H = [(.080, .140, .006, .010), (.092, .141, .0095, .0125), (.108, .128, .0075, .0085), (.120, .118, .0065, .0065)] if not graze else [(.084, .066, .006, .010), (.096, .056, .0095, .012), (.104, .038, .0075, .0085), (.108, .022, .0065, .0065)]
        _loft(m, N, coat, s, ends=False); _loft(m, H, coat, s if not lod else 5)
        for q in (-1, 1):
            w = .016 * q if walk else .003 * q
            _leg(m, [(-.056, q * .012, .090, .018), (-.060 + w, q * .014, .046, .0075), (-.056 + w * 1.4, q * .014, 0, .0062)], coat, 4 if lod else 5); _leg(m, [(.042, q * .012, .084, .013), (.044 - w, q * .014, .042, .0070), (.042 - w * 1.3, q * .014, 0, .0062)], coat, 4 if lod else 5)
            if not lod: m.tube([(.086 if not graze else .088, q * .005, .150 if not graze else .070), (.084 if not graze else .086, q * .006, .163 if not graze else .082)], .0035, coat, 4, r1=.001)
        m.tube([(.040, 0, .118), (.062, 0, .130), (.080, 0, .152)] if not graze else [(.040, 0, .116), (.068, 0, .102), (.090, 0, .074)], .0055, mane, 4); m.tube([(-.072, 0, .100), (-.088, 0, .080), (-.088, 0, .040)], .0075, mane, 4, r1=.003)
        if cloth: _loft(m, [(-.030, .091, .025, .025), (0, .088, .0235, .0235), (.026, .089, .024, .0245)], cloth, 4 if lod else 6, .09, -.5, pi + .5, 1.09)
        if rider is not None: _rider(m, -.002, .112, rider)

def _man(m, x, y, z, c=0, h=.06, turn=0, kind='robe', n=7):
    """a person about 2.5 times life, facing -y. kinds: robe, soldier (shield and spear), carry (jar on the head), work (bent forward), lead (one arm out), archer"""
    robe = CLOTHES[c % 6]; sk = '#b9805a'
    with m.at(x, y, z, turn, h):
        if kind == 'soldier':
            m.lathe(0, 0, 0, [(.10, 0), (.12, .28), (.19, .30), (.16, .46)], n, '#a81f26', k=1); m.lathe(0, 0, .44, [(.165, 0), (.19, .24), (.08, .34)], n, '#a9a29a', k=1); m.lathe(0, 0, .76, [(.06, 0), (.095, .07), (.125, .09), (.115, .18), (0, .26)], n, '#d9a441', k=1); m.box(0, 0, .97, .05, .26, .09, '#b81f2a', k=1)
            S = [(-.17, -.20), (-.06, -.255), (.06, -.255), (.17, -.20)]
            for (a, b), (e, f) in zip(S, S[1:]): m.both([(a - .10, b, .14), (e - .10, f, .14), (e - .10, f, .70), (a - .10, b, .70)], 'legionred', k=2)
            m.box(-.10, -.262, .36, .12, .03, .12, 'gilt', k=1); _bar(m, (.24, -.10, 0), (.24, -.10, 1.36), .034, 'timber', 1); _bar(m, (.24, -.10, 1.35), (.24, -.10, 1.54), .05, '#c9c4b8', 1, .006); _bar(m, (.17, 0, .68), (.24, -.10, .52), .05, sk, 1); return
        lean = .5 if kind == 'work' else 0
        m.lathe(0, 0, 0, [(.20, 0), (.155, .30), (.145, .48)], n, robe, k=1); n > 5 and m.box(0, 0, .46, .27, .22, .05, '#5d3a24', k=1)
        with m.at(0, 0, .50, 0, 1, lean):
            m.lathe(0, 0, 0, [(.13, 0), (.175, .20), (.07, .30)], n, robe, k=1); m.lathe(0, 0, .28, [(.055, 0), (.10, .08), (.095, .17)], n, sk, k=1); m.lathe(0, .01, .40, [(.108, 0), (.115, .05), (.06, .14), (0, .155)], n, ['#2a1c18', '#8e1f3a', '#ece2cc', '#2a1c18', '#e0a63a'][(c * 3 + int(h * 900)) % 5], k=1)
            for q in (-1, 1):
                e = {'carry': (q * .24, -.02, .36, q * .10, 0, .58), 'work': (q * .20, -.20, .02, q * .10, -.34, -.10), 'lead': (q * .24, -.06 if q < 0 else -.22, .06, q * .22 if q < 0 else .26, -.10 if q < 0 else -.42, -.10 if q < 0 else .12)}.get(kind, (q * .23, -.05, .02, q * .17, -.20, -.10)); _limb(m, [(q * .16, 0, .21, .048), (*e[:3], .044), (*e[3:], .036)], robe if kind != 'work' else sk, 4, 1, True)
            if kind == 'carry': m.lathe(0, 0, .54, [(.07, 0), (.17, .14), (.16, .26), (.07, .36), (.09, .42), (0, .41)], n, 'adobered', k=1)

def _pot(m, x, y, z, h=.05, mat='adobered', seg=8):
    """a big-bellied water jar with a dark mouth"""
    m.lathe(x, y, z, [(h * .16, 0), (h * .36, h * .32), (h * .38, h * .56), (h * .19, h * .84), (h * .25, h), (h * .16, h)], seg, mat, k=.1); m.lathe(x, y, z + h * .97, [(h * .19, 0), (0, .0004)], seg, DARK, k=.1)
def _skin(m, x, y, z, r, turn=0, mat='leatherdark'):
    with m.at(x, y, z, turn): _loft(m, [(-r * 1.5, r * .42, r * .3, r * .3), (-r * .9, r * .68, r * .8, r * .7), (r * .4, r * .74, r * .9, r * .76), (r * 1.2, r * .6, r * .45, r * .42), (r * 1.7, r * .95, r * .16, r * .16)], mat, 7, .1)
def _wheel(m, x, y, z, r, w=.014, turn=0, spokes=6, mat='timber'):
    """a spoked cart wheel standing in the x-z plane"""
    with m.at(x, y, z, turn):
        n = 10
        for i in range(n):
            a, b = i * 2 * pi / n, (i + 1) * 2 * pi / n; o = lambda t, q, s: (cos(t) * q, s * w / 2, sin(t) * q)
            m.face([o(a, r, -1), o(a, r * .8, -1), o(b, r * .8, -1), o(b, r, -1)][::-1], mat, k=.1); m.face([o(a, r, 1), o(a, r * .8, 1), o(b, r * .8, 1), o(b, r, 1)], mat, k=.1); m.face([o(a, r, 1), o(b, r, 1), o(b, r, -1), o(a, r, -1)], '#4a3a30', k=.1); m.face([o(a, r * .8, -1), o(b, r * .8, -1), o(b, r * .8, 1), o(a, r * .8, 1)], mat, k=.1)
        for i in range(spokes // 2): a = i * 2 * pi / spokes; _bar(m, (cos(a) * r * .84, 0, sin(a) * r * .84), (-cos(a) * r * .84, 0, -sin(a) * r * .84), .0045, mat)
        m.tube([(0, -w, 0), (0, w, 0)], r * .2, 'bronze', 6)
def _disc(m, x, y, z, r, w=.016, turn=0, mat='eu_plank'):
    """a solid wheel of planks"""
    with m.at(x, y, z, turn, 1, pi / 2): m.lathe(0, 0, -w / 2, [(0, 0), (r, 0), (r, w), (0, w)], 12, mat, k=.1); m.lathe(0, 0, -w * .9, [(0, 0), (r * .25, 0), (r * .25, w * 1.8), (0, w * 1.8)], 6, 'bronze', k=.1)
def _watercart(m, x, y, z, turn=0, k=1):
    """a two-wheeled cart with a great barrel, its pole toward +x"""
    with m.at(x, y, z, turn, k):
        R = .042; [_wheel(m, 0, q * .046, R, R) for q in (-1, 1)]; m.tube([(0, -.05, R), (0, .05, R)], .005, 'timber', 4); m.box(0, 0, R + .002, .15, .066, .01, 'eu_plankpale', k=.1); _bar(m, (.07, 0, R + .006), (.19, 0, R - .008), .005, 'timber')
        _loft(m, [(-.068, R + .042, .025, .025), (-.030, R + .042, .032, .032), (.030, R + .042, .032, .032), (.068, R + .042, .025, .025)], 'eu_plank', 10, .09)
        for a in (-.05, 0, .05): _loft(m, [(a - .004, R + .042, .0335 - abs(a) * .09, .0335 - abs(a) * .09), (a + .004, R + .042, .0335 - abs(a) * .09, .0335 - abs(a) * .09)], 'bronze', 10, .1, ends=False)
        m.lathe(.0, 0, R + .072, [(.011, 0), (.011, .012), (0, .012)], 6, 'timber', k=.1)
def _tent(m, x, y, z, w=.084, d=.11, h=.078, mat='eu_hide', turn=0, trim=None, open=True, seed=0):
    """a legion's leather tent: the roof sags a little between its poles and hangs over low walls; doorway with a folded flap to -y"""
    with m.at(x, y, z, turn):
        a, b, s = w / 2, d / 2, h * .34; sag = h * .07
        for q in (-1, 1):
            for y0, y1, z0, z1 in ((-b, 0, h, h - sag), (0, b, h - sag, h)):
                f = [(q * a * 1.12, y0 * 1.03, s * .86), (q * a * 1.12, y1 * 1.03, s * .86), (0, y1 * 1.03, z1), (0, y0 * 1.03, z0)]; m.face(f if q > 0 else f[::-1], mat, k=.16)
            f = [(q * a * 1.02, -b, 0), (q * a * 1.02, b, 0), (q * a, b, s), (q * a, -b, s)]; m.face(f if q > 0 else f[::-1], mat, k=.16)
        for e in (-1, 1): f = [(-a, e * b, 0), (a, e * b, 0), (a, e * b, s), (0, e * b, h), (-a, e * b, s)]; m.face(f if e < 0 else f[::-1], mat, k=.16)
        if open: m.face([(-a * .42, -b - .004, 0), (a * .30, -b - .004, 0), (a * .02, -b - .004, h * .74)], DARK); m.both([(a * .30, -b - .004, 0), (a * .74, -b - .018, 0), (a * .05, -b - .006, h * .76)], trim or mat, k=.16)
        m.tube([(0, -b * 1.05, h + .002), (0, 0, h - sag + .002), (0, b * 1.05, h + .002)], .0042, trim or 'leatherdark', 4)
def _ring(a, b, r, cuts=None, step=.07, arc=6):
    """a rounded rectangle, anticlockwise from the lower left: (x, y, outward nx, ny, side). cuts[side]: places along that side that must have a point"""
    O = []; cuts = cuts or {}
    for s, (x0, y0, x1, y1, nx, ny) in enumerate(((-a + r, -b, a - r, -b, 0, -1), (a, -b + r, a, b - r, 1, 0), (a - r, b, -a + r, b, 0, 1), (-a, b - r, -a, -b + r, -1, 0))):
        L = math.hypot(x1 - x0, y1 - y0); T = sorted(set([0., 1.] + [c for c in cuts.get(s, ())])); T2 = []
        for p, q in zip(T, T[1:]): n = max(1, round((q - p) * L / step)); T2 += [p + (q - p) * i / n for i in range(n)]
        O += [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, nx, ny, s) for t in T2 + [1.]]; cx, cy = x1 - nx * r, y1 - ny * r; w = math.atan2(ny, nx); O += [(cx + cos(w + i * pi / 2 / arc) * r, cy + sin(w + i * pi / 2 / arc) * r, cos(w + i * pi / 2 / arc), sin(w + i * pi / 2 / arc), -1) for i in range(1, arc)]
    return O
def _land(m, P, prof, top, mats, k=.5, seed=0, wob=.012):
    """land built of rings round a plan P [(x, y, nx, ny)...]: prof [(outward, height)...] from the toe up; the last ring is closed by a level top"""
    R = [[(p[0] + p[2] * (o + wob * 2 * (rnd(i, seed + j) - .5) * (j < len(prof) - 1)), p[1] + p[3] * (o + wob * 2 * (rnd(i, seed + j) - .5) * (j < len(prof) - 1)), z) for i, p in enumerate(P)] for j, (o, z) in enumerate(prof)]; n = len(P)
    for j in range(len(R) - 1):
        for i in range(n): q = (i + 1) % n; m.face([R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], mats[j % len(mats)], k=k)
    m.water([(x, y) for x, y, _ in R[-1]], prof[-1][1], top)
def _norms(P):
    """outward directions for a plan that runs anticlockwise"""
    n = len(P); O = []
    for i in range(n): a, b = P[i - 1], P[(i + 1) % n]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; O.append((P[i][0], P[i][1], dy / L, -dx / L))
    return O

def _mer(m, x0, x1, y, z, n, h, d, mat, fill=.60):
    """plain battlements: no cut edges, half the triangles"""
    for i in range(n): m.box(x0 + (x1 - x0) * (i + .5) / n, y, z - .001, (x1 - x0) / n * fill, d, h + .001, mat, k=.3)
def _stones(m, pts, r, mats=('rock', 'rockpale'), seed=0):
    """fallen blocks half sunk in the ground: (x, y, z)"""
    for i, (x, y, z) in enumerate(pts):
        q = r * (.5 + 1.1 * rnd(i, seed) ** 2); n = 5; lo = [(x + cos(a * 1.257 + i) * q * (.8 + .5 * rnd(i * 5 + a, seed)), y + sin(a * 1.257 + i) * q * (.7 + .5 * rnd(i * 5 + a, seed + 1)), z - q * .2) for a in range(n)]; hi = [(x + (u - x) * .55 + q * .1, y + (v - y) * .55, z + q * (.5 + .4 * rnd(i * 5 + a, seed + 2))) for a, (u, v, _) in enumerate(lo)]
        for a in range(n): b = (a + 1) % n; m.face([lo[a], lo[b], hi[b], hi[a]], mats[i % len(mats)], k=.2)
        for a in range(1, n - 1): m.face([hi[0], hi[a], hi[a + 1]], mats[i % len(mats)], k=.2)

# ---------- war gear ----------
def _ballista(m, x, y, z, turn=0, k=1):
    """a bolt thrower aimed at +y: tripod, long stock with a winch, two bronze-plated springs, arms, a bolt as long as a man"""
    with m.at(x, y, z, turn, k):
        for a, b in ((-.045, -.05), (.045, -.05), (0, .06)): _bar(m, (0, 0, .062), (a, b, 0), .0052, 'timber')
        with m.at(0, 0, .066, 0, 1, .20):
            m.box(0, -.022, -.006, .018, .21, .015, 'timberpale', k=.1); m.box(0, .066, -.020, .118, .020, .010, 'timber', k=.1); m.box(0, .066, .036, .118, .020, .010, 'timber', k=.1)
            for q in (-1, 1): m.lathe(q * .043, .066, -.010, [(.0115, 0), (.0095, .023), (.0115, .046)], 7, '#e5d2a4', k=.1); m.lathe(q * .043, .066, .046, [(.014, 0), (.014, .008), (0, .010)], 7, 'bronze', k=.1); m.box(q * .061, .066, -.02, .006, .022, .066, 'bronze', k=.1); m.tube([(q * .043, .066, .013), (q * .118, .016, .013)], .0065, 'timber', 5, r1=.004); m.tube([(q * .116, .017, .013), (0, -.062, .013)], .0026, '#efe3c6', 4)
            m.tube([(0, -.062, .015), (0, .112, .015)], .0042, 'cedar', 4); m.tube([(0, .112, .015), (0, .140, .015)], .008, '#4c4a50', 4, r1=.001); m.tube([(-.028, -.115, 0), (.028, -.115, 0)], .0062, 'timber', 5)
def _timbertower(m, x, y, z, w, h, turn=0, levels=2, hides=True, arm=True, flag=True):
    """a field tower of squared trunks: splayed legs, crossed braces, a boarded platform with hide-hung rails, a ladder"""
    with m.at(x, y, z, turn):
        a, b = w * .58, w * .44; at = lambda t: a + (b - a) * t
        for q in (-1, 1):
            for s in (-1, 1): _bar(m, (q * a, s * a, 0), (q * b, s * b, h), .0085, 'timber')
        for l in range(levels):
            t0, t1 = l / levels + .04, (l + 1) / levels
            for i in (0, 1, 3):
                with m.at(0, 0, 0, i * pi / 2): u, v = at(t0), at(t1); _bar(m, (-u, -u, h * t0), (v, -v, h * t1), .005, 'timberpale'); _bar(m, (u, -u, h * t0), (-v, -v, h * t1), .005, 'timberpale'); _bar(m, (-v, -v, h * t1 - .008), (v, -v, h * t1 - .008), .0065, 'timber')
        m.box(0, 0, h, w * 1.16, w * 1.16, .014, 'eu_plankpale', k=.12)
        for i in range(4):
            if i == 0: continue
            with m.at(0, 0, h + .012, i * pi / 2): m.box(0, -w * .56, 0, w * 1.16, .009, .036, 'eu_rawhide' if hides else 'eu_plank', k=.12)
        for q in (-1, 1): _bar(m, (q * .014, -a - .020, 0), (q * .014, -b - w * .14, h + .03), .004, 'timberpale')
        for i in range(6): t = (i + .6) / 6.3; yy = -a - .020 + (a + .020 - b - w * .14) * t; _bar(m, (-.015, yy, (h + .03) * t), (.015, yy, (h + .03) * t), .0035, 'timberpale')
        if arm: _ballista(m, 0, .005, h + .014, 0, 1.0)
        if flag: banner(m, w * .5, w * .5, h, .15, 'legionred', .055)
def _siegetower(m, x, y, z, w, h, turn=0, hide='eu_rawhide', floors=4, flag='legionred', drop=.5, lvl=1, pole=.17):
    """a wheeled tower narrowing upward, clad in hides, its bridge lowered toward +y; open at the back so its floors and ladders are seen"""
    with m.at(x, y, z, turn):
        R = .034; m.box(0, 0, R * .8, w * 1.12, w * 1.22, .022, 'timber', k=.12); fh = (h - R) / floors
        for q in (-1, 1): [_disc(m, q * w * .60, s * w * .42, R, R, .018, pi / 2) for s in (-1, 1)]
        for f in range(floors):
            s0, s1 = 1 - .09 * f, 1 - .09 * (f + 1); z0 = R + .018 + f * fh; u, v = w / 2 * s0, w / 2 * s1; zt = z0 + fh
            for q in (-1, 1):
                f1 = [(q * u, -u, z0), (q * u, u, z0), (q * v, v, zt), (q * v, -v, zt)]; m.face(f1 if q > 0 else f1[::-1], hide, k=.16); m.face([(c[0] - q * .010, c[1], c[2]) for c in (f1[::-1] if q > 0 else f1)], 'eu_plank', k=.14)
                for s in (-1, 1): _bar(m, (q * u, s * u, z0), (q * v, s * v, zt), .0075, 'timber')
            m.face([(u, u, z0), (-u, u, z0), (-v, v, zt), (v, v, zt)], hide, k=.16); m.face([(-u, u - .010, z0), (u, u - .010, z0), (v, v - .010, zt), (-v, v - .010, zt)], 'eu_plank', k=.14)
            m.box(0, 0, zt - .006, v * 2.1, v * 2.1, .010, 'eu_plankpale', k=.12); _bar(m, (-u, -u, z0), (v, -v, zt), .005, 'timberpale') if f % 2 else _bar(m, (u, -u, z0), (-v, -v, zt), .005, 'timberpale')
            X = (-1) ** f * u * .35; [_bar(m, (X + q * .012, -u * .7, z0), (X + q * .012, u * .3, zt), .0035, 'timberpale') for q in (-1, 1)]
            for q in (-1, 1): m.box(q * (u + v) / 2 * 1.002, 0, z0 + fh * .42, .008, .022, .022, DARK)
        t = w / 2 * (1 - .09 * floors); z0 = R + .018 + h - R
        for i in range(4):
            with m.at(0, 0, z0, i * pi / 2): _mer(m, -t, t, -t + .006, 0, 3, .034, .012, hide)
        yb = w / 2 * (1 - .09 * (floors - lvl)); zb = z0 - fh * lvl * .98; L = w * .8
        with m.at(0, yb, zb, 0, 1, drop): m.box(0, L / 2, 0, w * .62, L, .010, 'eu_plankpale', k=.1); [_bar(m, (q * w * .30, L * .96, .008), (q * w * .27, .0, .11), .003, '#3b3236') for q in (-1, 1)]
        m.face([(q, yb + .004, zz) for q, zz in ((w * .27, zb + .006), (-w * .27, zb + .006), (-w * .25, zb + fh * .82), (w * .25, zb + fh * .82))], DARK)
        banner(m, 0, 0, z0, pole, flag, pole * .42)

# ---------- the camp ----------
def _palisade(m, P, off, z, h, gap=.0258, r=.0128, skip=lambda x, y: False, seed=0):
    """sharpened stakes side by side along a plan"""
    Q = [(p[0] + p[2] * off, p[1] + p[3] * off) for p in P]; Q.append(Q[0]); d = 0; nxt = 0; i = 0
    for (a, b), (c, e) in zip(Q, Q[1:]):
        L = math.hypot(c - a, e - b)
        while nxt <= d + L and L > 0:
            t = (nxt - d) / L; x, y = a + (c - a) * t, b + (e - b) * t; nxt += gap; i += 1
            if skip(x, y): continue
            hh = h * (.86 + .28 * rnd(i, seed)); w = math.atan2(e - b, c - a); R = [(x + cos(w + q) * r, y + sin(w + q) * r) for q in (-pi / 2, pi / 6, pi * 5 / 6)]; mt = 'timberpale' if rnd(i, seed + 2) > .62 else 'timber'
            for j in range(3): u, v = R[j], R[(j + 1) % 3]; m.face([(*u, z), (*v, z), (*v, z + hh), (*u, z + hh)], mt, k=.1); m.face([(*u, z + hh), (*v, z + hh), (x, y, z + hh + r * 2.1)], 'timberpale', k=.1)
        d += L
def _standard(m, x, y, z, h, kind=0):
    """a gilt standard: discs and a wreath up a pole, a spread eagle or an open hand on top"""
    with m.at(x, y, z):
        _bar(m, (0, 0, 0), (0, 0, h), .005, 'timber')
        for i in range(3): m.lathe(0, 0, h * (.48 + .15 * i), [(.004, 0), (.0165, .004), (.0165, .009), (.004, .013)], 6, 'gilt', k=.1)
        if kind == 0:
            _loft(m, [(-.012, h + .008, .004, .005), (0, h + .014, .008, .010), (.010, h + .020, .006, .008), (.020, h + .030, .004, .005)], 'gilt', 6)
            for q in (-1, 1): m.both([(0, q * .004, h + .012), (0, q * .030, h + .030), (0, q * .044, h + .056), (0, q * .016, h + .036)], 'gilt', k=.1)
        else: m.lathe(0, 0, h, [(.012, 0), (.014, .012), (0, .030)], 6, 'gilt', k=.1)
def _campgate(m, x, y, z, turn=0, w=.15, h=.17):
    """a boarded fighting deck over the road, a flag at each post"""
    with m.at(x, y, z, turn):
        for q in (-1, 1):
            for s in (-1, 1): _bar(m, (q * w * .60, s * .045, 0), (q * w * .52, s * .036, h), .0095, 'timber')
            _bar(m, (q * w * .60, -.045, .02), (q * w * .52, .036, h - .01), .005, 'timberpale')
        m.box(0, 0, h, w * 1.30, .11, .013, 'eu_plankpale', k=.12)
        for q in (-1, 1): m.box(0, q * .050, h + .012, w * 1.30, .010, .032, 'eu_plank', k=.14); m.box(q * w * .64, 0, h + .012, .010, .09, .032, 'eu_plank', k=.14)
def camp():
    m = _Model('camp'); m.smooth = 52; A, B, R = .855, .645, .20; z = .045; g = .088; la, lb = (A - R) * 2, (B - R) * 2
    cut = lambda L, c=0: [.5 + (c + q) / L for q in (-g - .035, -g, g, g + .035)]; P = _ring(A, B, R, {0: cut(la), 2: cut(la), 1: cut(lb), 3: cut(lb)}, .11)
    gate = lambda x, y, e=.002: (abs(x) < g + e and abs(y) > B - .09) or (abs(y) < g + e and abs(x) > A - .09)
    prof = [(.185, 0), (.128, .052), (.100, .010), (.076, .010), (.040, .066), (.020, .108), (-.026, .108), (-.072, z)]; flat = [(.185, 0), (.128, .040), (.100, .045), (.076, .045), (.040, .045), (.020, .045), (-.026, .045), (-.072, z)]; mats = ['rosesand', 'eu_steppe', 'earth', 'eu_steppe', 'packed', 'packed', 'rosesand']
    N = len(P); ring = []
    for j in range(8):
        row = []
        for i, p in enumerate(P): o, h = (flat if gate(p[0], p[1]) else prof)[j]; w = .016 * (rnd(i, j) - .5) * (j < 5) * (0 if gate(p[0], p[1]) else 1); row.append((p[0] + p[2] * (o + w), p[1] + p[3] * (o + w), max(0, h + (.3 * w if 0 < j < 5 else 0))))
        ring.append(row)
    for j in range(7):
        for i in range(N): q = (i + 1) % N; m.face([ring[j][i], ring[j][q], ring[j + 1][q], ring[j + 1][i]], 'eu_gravel' if gate(P[i][0], P[i][1]) and gate(P[q][0], P[q][1]) else mats[j], k=.4)
    m.water([(x, y) for x, y, _ in ring[-1]], z, 'eu_steppe')
    _palisade(m, P, .008, .106, .052, skip=lambda x, y: gate(x, y, .022))
    for x, y, w, d in ((0, .40, .105, .46), (0, -.355, .105, .44), (0, -.085, 1.52, .085), (-.49, .195, .62, .05), (.49, .195, .62, .05)): m.box(x, y, z - .02, w, d, .025, 'eu_gravel', k=.35)
    # gates, towers and engines
    _campgate(m, 0, -B, z); _campgate(m, 0, B, z); _campgate(m, A, 0, z, pi / 2); _campgate(m, -A, 0, z, pi / 2)
    for q in (-1, 1): banner(m, q * .098, -B - .035, z + .165, .17, 'legionred', .060)
    for x in (-.66, -.26, .26): _timbertower(m, x, B - .012, .104, .125, .215)
    # the commander's tent in its own yard
    with m.at(0, .10, z):
        m.box(0, -.005, 0, .42, .30, .009, 'goldplain', k=.3)
        for x, y, w, d in ((-.205, 0, .010, .29), (.205, 0, .010, .29), (0, .143, .41, .010), (-.14, -.147, .13, .010), (.14, -.147, .13, .010)): m.box(x, y, .004, w, d, .046, 'eu_hidered', k=.10)
        with m.at(0, .038, .008):
            a, b, w0 = .135, .082, .080
            for i in range(4):
                u, v = (a, b) if i % 2 == 0 else (b, a)
                with m.at(0, 0, 0, i * pi / 2): m.face([(-u, -v, 0), (u, -v, 0), (u, -v, w0), (-u, -v, w0)], 'eu_hidered', k=.15)
            E = 1.12; lo = [(-a * E, -b * E, w0 - .004), (a * E, -b * E, w0 - .004), (a * E, b * E, w0 - .004), (-a * E, b * E, w0 - .004)]; mi = [(-a * .62, -b * .46, .128), (a * .62, -b * .46, .128), (a * .62, b * .46, .128), (-a * .62, b * .46, .128)]; r0, r1 = (-a * .46, 0, .188), (a * .46, 0, .188)
            for i in range(4): j = (i + 1) % 4; m.face([lo[i], lo[j], mi[j], mi[i]], 'eu_hidered', k=.15); m.both([lo[i], (lo[i][0], lo[i][1], w0 - .022), (lo[j][0], lo[j][1], w0 - .022), lo[j]], 'gilt', k=.1); _bar(m, lo[i], mi[i], .0045, 'gilt'); _bar(m, mi[i], r0 if i in (0, 3) else r1, .0045, 'gilt')
            m.face([mi[0], mi[1], r1, r0], 'eu_hidered', k=.15); m.face([mi[2], mi[3], r0, r1], 'eu_hidered', k=.15); m.face([mi[1], mi[2], r1], 'eu_hidered', k=.15); m.face([mi[3], mi[0], r0], 'eu_hidered', k=.15); _bar(m, r0, r1, .007, 'gilt')
            for q in (r0, r1): m.lathe(q[0], 0, q[2] - .004, [(.009, 0), (.016, .014), (.006, .026), (0, .048)], 7, 'gilt', k=.1)
            m.face([(-.036, -b - .003, 0), (.036, -b - .003, 0), (.036, -b - .003, .066), (-.036, -b - .003, .066)], DARK)
            m.both([(-.058, -b + .01, .084), (-.058, -b - .058, .068), (.058, -b - .058, .068), (.058, -b + .01, .084)], 'eu_redgold', k=.1); [_bar(m, (q * .054, -b - .056, 0), (q * .054, -b - .056, .070), .004, 'gilt') for q in (-1, 1)]
        for i, x in enumerate((-.100, .100)): _standard(m, x, -.118, .008, .215, i)
        for x in (-.160, .160): banner(m, x, -.118, .008, .18, 'legionred', .060)
        m.lathe(0, -.150, .008, [(.020, 0), (.016, .008), (.014, .026), (.020, .032), (0, .032)], 8, 'goldpale', k=.1)
        _man(m, -.045, -.122, .008, 3, .062, pi / 2, 'lead', 6); _man(m, .045, -.120, .008, 0, .062, -pi / 2, 'robe', 6)
    # streets of tents
    def row(x0, x1, y, n, turn=0, mat='eu_hide', w=.082, skip=()):
        for i in range(n):
            if i not in skip: _tent(m, x0 + (x1 - x0) * i / (n - 1) + .004 * (rnd(i, int(y * 99)) - .5), y, z, w, .108, .076, mat if i != 0 else mat, turn + .05 * (rnd(i, int(y * 77)) - .5))
    for s in (-1, 1):
        row(s * .115, s * .715, -.195, 7)
        row(s * .285, s * .715, .045, 5); row(s * .285, s * .715, .300, 5, skip=() if s < 0 else (3, 4)); row(s * .115, s * .715, .425, 7, skip=() if s < 0 else (4, 5, 6))
        _tent(m, s * .125, .300, z, .10, .12, .092, 'eu_redgold', trim='gilt')
        for x in (.285, .715): _tent(m, s * x, .145, z, .088, .095, .084, 'eu_hidered', trim='gilt')
    # west front: horse lines under the bank
    coats = ['#7a4a2c', '#3a2822', '#a5713f', '#c9b08c', '#5a3626', '#8e5a33', '#2e2422', '#b58652', '#6a4028', '#dccaa6', '#4a2f24', '#94603a']
    for j, y in enumerate((-.300, -.445)):
        _bar(m, (-.70, y + .064, z + .044), (-.13, y + .064, z + .044), .0045, 'timber'); [_bar(m, (x, y + .064, z), (x, y + .064, z + .052), .006, 'timber') for x in (-.70, -.51, -.32, -.13)]; m.box(-.42, y + .088, z, .50, .022, .016, 'goldthatch', k=.1, taper=.9)
        for i in range(5): _horse(m, -.645 + .115 * i, y, z, pi / 2 + .3 * (rnd(i, 4 + j) - .5), .70, coats[i + 6 * j], '#1f1512', 'legionred' if (i + j) % 3 == 0 else None, graze=(i + j) % 2 == 1, lod=1)
    _man(m, -.115, -.50, z, 2, .06, 1.2, 'lead', 5); _man(m, -.36, -.385, z, 1, .06, 0, 'carry', 5)
    # east front: water, every drop of it carried here
    for j in range(3): [_pot(m, .150 + .049 * i + (.024 if j % 2 else 0), -.300 - .050 * j, z, .058, 'adobered' if (i + j) % 3 else 'bakedbrick', 6) for i in range(6)]
    _watercart(m, .545, -.325, z, .15, 1.05); _watercart(m, .300, -.505, z, 3.0, 1.05)
    for i in range(4): _skin(m, .490 + .050 * i, -.455 + .014 * (i % 2), z, .024, 1.3 + .5 * (rnd(i, 3) - .5), 'leatherdark' if i % 2 else 'leather')
    _man(m, .475, -.385, z, 1, .06, 2.6, 'carry', 5); _man(m, .560, -.505, z, 4, .06, -.9, 'work', 5); _man(m, .145, -.475, z, 3, .06, .6, 'carry', 5)
    # watch fires
    for x, y in ((-.60, -.085), (.60, -.085), (0, .345)):
        m.lathe(x, y, z + .004, [(.026, 0), (.021, .012), (.014, .010), (0, .012)], 7, 'greylime', k=.1); m.lathe(x, y, z + .012, [(.015, 0), (.009, .018), (0, .040)], 6, 'eu_ember', k=.1)
    # a siege tower being finished behind the bank on the right
    _siegetower(m, .625, .385, z, .185, .47, floors=4, drop=1.25)
    for x, y, t in ((-.14, -.60, 0), (.14, -.60, 0), (.25, -.085, 1.57), (-.30, -.085, -1.57), (-.38, -.085, -1.57)): _man(m, x, y, z + (.004 if abs(y) < .3 else 0), 0, .060, t, 'soldier', 5)
    for x, y, t in ((-.42, -B + .016, 0), (.42, -B + .016, 0), (-A + .016, .25, -1.57), (A - .016, .25, 1.57), (0, B - .01, pi)): _man(m, x, y, z + (.184 if x == 0 else .060), 0, .060, t, 'soldier', 5)
    return m, 1536

# ---------- towns ----------
def _q(m, x, y, z, w, h, mat=DARK, k=.1): m.face([(x - w / 2, y, z), (x + w / 2, y, z), (x + w / 2, y, z + h), (x - w / 2, y, z + h)], mat, k=k)
def _tray(m, x, y, z, w, d, h, wall, roof, lip=.012, drop=.016, k=.3):
    """a flat-roofed block whose roof lies behind its parapet"""
    a, b = w / 2, d / 2; u, v = a - lip, b - lip; zz = z + h; C = [(x - a, y - b), (x + a, y - b), (x + a, y + b), (x - a, y + b)]; I = [(x - u, y - v), (x + u, y - v), (x + u, y + v), (x - u, y + v)]
    for i in range(4): j = (i + 1) % 4; m.face([(*C[i], z), (*C[j], z), (*C[j], zz), (*C[i], zz)], wall, k=k); m.face([(*C[i], zz), (*C[j], zz), (*I[j], zz), (*I[i], zz)], wall, k=k); m.face([(*I[i], zz), (*I[j], zz), (*I[j], zz - drop), (*I[i], zz - drop)], wall, k=k)
    m.face([(*p, zz - drop) for p in I], roof, k=k)
def _courthouse(m, x, y, z, w, d, h, wall='eu_mudpale', roof='packed', seed=0, turn=0, awning=None, door='cedar', stair=True):
    """a house round an open yard: four wings of different height, doors and small high windows, a roof room, sometimes a striped awning in the yard"""
    with m.at(x, y, z, turn):
        t = min(w, d) * .33; r = lambda i: rnd(seed * 7 + i, 5); hs = [h * (.82 + .42 * r(i)) for i in range(4)]; m.face([(-w / 2 + t, -d / 2 + t, .006), (w / 2 - t, -d / 2 + t, .006), (w / 2 - t, d / 2 - t, .006), (-w / 2 + t, d / 2 - t, .006)], 'eu_gravel', k=.2)
        W = ((0, d / 2 - t / 2, w, t, hs[0] * 1.1), (0, -d / 2 + t / 2, w, t, hs[1] * .86), (-w / 2 + t / 2, 0, t, d - 2 * t, hs[2]), (w / 2 - t / 2, 0, t, d - 2 * t, hs[3]))
        for (a, b, c, e, hh) in W: _tray(m, a, b, 0, c + .001, e, hh, wall, roof)
        if r(5) > .45: s = 1 if r(6) > .5 else -1; _tray(m, s * (w / 2 - w * .19), d / 2 - t / 2, hs[0] * 1.1 - .016, w * .34, t * .96, h * .48, wall, roof); _q(m, s * (w / 2 - w * .19), d / 2 - t * .98 - .003, hs[0] * 1.1 - .010, .017, .026)
        n = max(2, round(w / .055)); p = int(r(7) * n)
        for i in range(n):
            X = -w / 2 + w * (i + .5) / n
            if i == p: _q(m, X, -d / 2 - .003, 0, .026, .046, door); m.box(X, -d / 2 - .002, .046, .038, .010, .007, 'goldpale', k=.1)
            else: _q(m, X, -d / 2 - .003, hs[1] * .86 * .52, .012, .017)
            if i % 2: _q(m, X, d / 2 - t - .003, hs[0] * .36, .018, .034)
        for s, hh in ((-1, hs[2]), (1, hs[3])):
            with m.at(0, 0, 0, s * pi / 2): _q(m, d * .16, -w / 2 - .003, hh * .55, .012, .017); _q(m, -d * .20, -w / 2 - .003, hh * .55, .012, .017)
        if awning: m.both([(-w / 2 + t, d / 2 - t, hs[0] * .92), (-w / 2 + t, -d * .02, hs[2] * .80), (w / 2 - t, -d * .02, hs[3] * .80), (w / 2 - t, d / 2 - t, hs[0] * .92)], awning, k=.13)
def _room(m, x, y, z, w, d, h, mural, wall='eu_mudpale', turn=0, floor='paving', bench=True):
    """a room with its roof and front left off, so that its painted walls are seen"""
    with m.at(x, y, z, turn):
        t = .014; m.box(0, 0, 0, w, d, .008, floor, k=.16); m.box(0, d / 2 - t / 2, .004, w, t, h, wall, k=.3)
        for q in (-1, 1): m.box(q * (w / 2 - t / 2), -t / 2, .004, t, d - t, h * .96, wall, k=.3)
        a, b = w / 2 - t, d / 2 - t; e = .003; rep = max(1, round(w / h / 1.1 * 2) / 2)
        m.face([(-a + e, b - e, .010), (a - e, b - e, .010), (a - e, b - e, h * .99), (-a + e, b - e, h * .99)], mural, uv=[(0, 0), (rep, 0), (rep, 1), (0, 1)]); rs = max(.5, round(d / h / 1.1 * 2) / 2)
        m.face([(-a + e, -d / 2 + .004, .010), (-a + e, b - e, .010), (-a + e, b - e, h * .95), (-a + e, -d / 2 + .004, h * .95)], mural, uv=[(0, 0), (rs, 0), (rs, 1), (0, 1)]); m.face([(a - e, b - e, .010), (a - e, -d / 2 + .004, .010), (a - e, -d / 2 + .004, h * .95), (a - e, b - e, h * .95)], mural, uv=[(0, 0), (rs, 0), (rs, 1), (0, 1)])
        if bench: m.box(0, b - .012, .006, w - 2 * t - .008, .020, .016, 'limewash', k=.1); [m.box(q * (a - .012), -.01, .006, .020, d - .06, .016, 'limewash', k=.1) for q in (-1, 1)]
def _towerb(m, x, y, z, w, h, mat, d=None, turn=0, merl=3, roof='packed', slits=1, band=True, mh=.030, taper=.95, top=True):
    """a wall tower at a third of the cost of stone.tower: battered body, a string course, slits as shadows, battlements"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h, mat, roof, k=.40, taper=taper)
        if band: m.box(0, 0, h * .80, w * 1.045, d * 1.045, h * .045, mat, k=.4, taper=.99)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2):
                for q in range(slits): yy = -b / 2 * (1 - (1 - taper) * .56) - .003; X = (q - (slits - 1) / 2) * a * .42; _q(m, X, yy, h * .48, .011, h * .13)
                if top:
                    A, B, c = a * taper / 2, b * taper / 2, min(a, b) * taper / (merl * 2 - 1) * 1.15; m.box(-A + c / 2, -B + c / 2, h - .001, c, c, mh * 1.08, mat, k=.3)
                    if merl > 2: _mer(m, -A + c, A - c, -B + .006, h, merl - 2, mh, .013, mat, .50 if merl == 3 else .6)
def _wall(m, x0, y0, x1, y1, z, h, t, mat, mer=.055, mh=.026, walk='packed', k=.42, out=-1):
    """a straight wall with a walk behind its battlements; its outside is on the right hand going from first to second point"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)): m.box(0, 0, 0, L, t, h, mat, walk, k=k); _mer(m, -L / 2, L / 2, out * (t / 2 - .007), h, max(1, round(L / mer)), mh, .014, mat)
def _smooth(P, n=5, wob=0, seed=0):
    """a closed line through points, rounded"""
    O = []; N = len(P)
    for i in range(N):
        a, b, c, d = (P[(i + q) % N] for q in (-1, 0, 1, 2))
        for j in range(n): t = j / n; O.append(tuple(.5 * (2 * b[s] + (c[s] - a[s]) * t + (2 * a[s] - 5 * b[s] + 4 * c[s] - d[s]) * t * t + (3 * b[s] - a[s] - 3 * c[s] + d[s]) * t ** 3) + wob * (rnd(i * n + j, seed + s) - .5) for s in (0, 1)))
    return O
def _slopes(m, P, prof, top, mats, k=.45, seed=0, wob=.010):
    """like _land, but prof(x, y, nx, ny) -> [(outward, height)...] and mats(x, y, nx, ny, ring) may differ from place to place"""
    Q = _norms(P); n = len(Q); R = []
    for i, q in enumerate(Q): pr = prof(*q); R.append([(q[0] + q[2] * (o + wob * (rnd(i, seed + j) - .5) * 2 * (0 < j < len(pr) - 1)), q[1] + q[3] * (o + wob * (rnd(i, seed + j) - .5) * 2 * (0 < j < len(pr) - 1)), h) for j, (o, h) in enumerate(pr)])
    for i in range(n):
        a, b = R[i], R[(i + 1) % n]
        for j in range(len(a) - 1): m.face([a[j], b[j], b[j + 1], a[j + 1]], mats(*Q[i], j), k=k)
    m.water([p[-1][:2] for p in R], R[0][-1][2], top)
def _river(m, W, seed=0, z=.016, lip=.05, mat='euphrates', bank='eu_bankgreen', skip=lambda x, y: False):
    """a reach of river: water inside a low green bank that slopes into the board. On the board the ground itself carries the water (terrain.py paints the same outline), so nothing is built unless RIVER=1"""
    if not os.environ.get("RIVER"): return
    Q = _norms(W); n = len(Q); m.water(W, z, mat)
    for i in range(n):
        a, b = Q[i], Q[(i + 1) % n]
        if skip(a[0], a[1]) and skip(b[0], b[1]): continue
        o = lambda q, d, h: (q[0] + q[2] * d, q[1] + q[3] * d, h); w0, w1 = lip * (.8 + .5 * rnd(i, seed)), lip * (.8 + .5 * rnd((i + 1) % n, seed)); m.face([o(a, w0, 0), o(b, w1, 0), o(b, w1 * .45, .026), o(a, w0 * .45, .026)], bank, k=.3); m.face([o(a, w0 * .45, .026), o(b, w1 * .45, .026), o(b, -.004, z - .002), o(a, -.004, z - .002)], 'eu_silt', k=.3)
def _reeds(m, x, y, z, h=.06, seed=0, n=6):
    for i in range(n): a = i * 2.4 + seed; r = h * .25 * rnd(i, seed); X, Y = x + cos(a) * r, y + sin(a) * r; hh = h * (.7 + .5 * rnd(i, seed + 1)); w = h * .09; m.both([(X - w, Y, z), (X + w, Y, z), (X + cos(a) * h * .22, Y + sin(a) * h * .22, z + hh)], 'greenfield' if i % 3 else 'dry', k=.1)
def _boat(m, x, y, z, turn=0, k=1, sail='eu_redcream', cargo=True, oars=False):
    """a broad river boat, bow to +x: curved planked hull, deck load, one square sail set"""
    S = [(-.120, .004, .030, .066), (-.100, .024, .012, .052), (-.050, .034, .002, .040), (.010, .036, 0, .038), (.066, .029, .004, .044), (.104, .014, .016, .060), (.124, .003, .038, .078)]
    with m.at(x, y, z, turn, k):
        R = [[(a, -w, g), (a, -w * .72, b + (g - b) * .28), (a, 0, b), (a, w * .72, b + (g - b) * .28), (a, w, g)] for a, w, b, g in S]; D = [[(a, -w * .86, g - .012), (a, w * .86, g - .012)] for a, w, b, g in S]
        for i in range(6):
            p, q = R[i], R[i + 1]
            for j in range(4): m.face([p[j], p[j + 1], q[j + 1], q[j]], 'eu_plank', k=.10)
            m.face([D[i][0], D[i + 1][0], D[i + 1][1], D[i][1]], 'eu_plankpale', k=.1)
            for s in (0, 1): a, b = p[4 * s], q[4 * s]; c, d = D[i][s], D[i + 1][s]; m.face([a, b, d, c] if s == 0 else [b, a, c, d], 'timberpale', k=.1)
        if cargo: m.box(-.030, 0, .028, .042, .046, .026, 'silkred', k=.1, bev=.005); m.box(.044, -.008, .030, .026, .030, .022, 'silkgold', k=.1, bev=.005); m.box(-.074, .004, .034, .026, .034, .018, 'silkblue', k=.1, bev=.005)
        if sail:
            _bar(m, (.012, 0, .02), (.012, 0, .195), .0045, 'timber'); _bar(m, (.012, -.070, .178), (.012, .070, .178), .0038, 'timber'); g = lambda u, v: (.014 + .030 * sin(pi * v) * (1 - (2 * u - 1) ** 2 * .6), (u - .5) * (.132 - .018 * v), .178 - .112 * v)
            for i in range(4):
                for j in range(3): _sheet(m, [g(i / 4, j / 3), g((i + 1) / 4, j / 3), g((i + 1) / 4, (j + 1) / 3), g(i / 4, (j + 1) / 3)], sail, .13)
        m.tube([(-.104, .028, .066), (-.140, .046, .006)], .0042, 'timber', 4)
def _ladder(m, a, b, w=.02, n=6, r=.0036, side=(1, 0)):
    for q in (-1, 1): _bar(m, (a[0] + side[0] * q * w / 2, a[1] + side[1] * q * w / 2, a[2]), (b[0] + side[0] * q * w / 2, b[1] + side[1] * q * w / 2, b[2]), r, 'timberpale')
    for i in range(n): t = (i + .6) / n; c = [a[j] + (b[j] - a[j]) * t for j in range(3)]; _bar(m, (c[0] - side[0] * w / 2, c[1] - side[1] * w / 2, c[2]), (c[0] + side[0] * w / 2, c[1] + side[1] * w / 2, c[2]), r * .9, 'timberpale')
def _persian(m, x, y, z, turn=0, c=0, h=.060, bow=False):
    """Shapur's men: long coats, tall felt caps, round shields and long spears, or bows"""
    _man(m, x, y, z, (3, 2, 3, 5)[c % 4], h, turn, 'robe', 5)
    with m.at(x, y, z, turn, h):
        m.lathe(0, 0, .95, [(.11, 0), (.085, .16), (0, .20)], 5, '#e0a63a', k=1)
        if bow: m.tube([(-.10, -.26, .36), (-.06, -.36, .52), (-.04, -.38, .66), (-.06, -.36, .82), (-.10, -.26, .98)], .026, '#5b2f1c', 4, k=1)
        else: _bar(m, (.24, -.10, 0), (.24, -.10, 1.6), .034, 'timber', 1); m.both([(-.12 + .2 * cos(i * pi / 4), -.26, .48 + .2 * sin(i * pi / 4)) for i in range(8)], ['#6a2383', '#1f8f92'][c % 2], k=1); m.box(-.12, -.275, .44, .08, .03, .08, 'gilt', k=1)

# ---------- Dura-Europos ----------
def dura():
    m = _Model('dura'); m.smooth = 52; H = .17; th = .276; C, S = cos(th), sin(th); W = lambda u, v: (u * C - v * S, u * S + v * C)
    P = _smooth([(-.86, .42), (-.84, .18), (-.89, -.06), (-.85, -.36), (-.66, -.56), (-.40, -.60), (-.21, -.655), (.02, -.625), (.20, -.665), (.43, -.585), (.515, -.40), (.525, -.16), (.63, .03), (.655, .33), (.565, .56), (.30, .60), (.10, .66), (-.14, .62), (-.38, .68), (-.66, .60)], 4, .030, 3)
    def prof(x, y, nx, ny):
        e = min(1, max(0, nx * 1.5 + .25)); w = 1 - e; return [(.165 * w + .070 * e, 0), (.115 * w + .046 * e, .055 * w + .060 * e), (.100 * w * .9 + .040 * e, .065 * w + .075 * e), (.050 * w + .018 * e, .125 * w + .135 * e), (.040 * w + .014 * e, .135 * w + .148 * e), (0, H)]
    _slopes(m, P, prof, 'eu_steppe', lambda x, y, nx, ny, j: ('cliff', 'rock', 'cliff', 'rockpale', 'rock')[j] if nx > -.45 else ('rosesand', 'rock', 'eu_steppe', 'rock', 'eu_steppe')[j], k=.26, seed=4, wob=.024)
    _stones(m, [(q[0] + q[2] * (.10 + .05 * rnd(i, 7)) * (1 if q[2] < .3 else .35), q[1] + q[3] * (.10 + .05 * rnd(i, 7)), .030) for i, q in enumerate(_norms(P)) if q[3] < .5 and i % 2 and q[2] < .9], .034, ('cliff', 'rock'), 3)
    _river(m, _smooth([(.56, -.62), (.66, -.74), (.80, -.76), (.94, -.70), (.985, -.44), (.965, -.14), (.985, .18), (.95, .48), (.93, .68), (.80, .75), (.66, .72), (.58, .62), (.66, .40), (.66, .15), (.56, -.1), (.54, -.38)], 4), 5, lip=.050, bank='eu_silt', skip=lambda x, y: x < .675 and -.55 < y < .58)
    for i in range(13): t = i / 12; _reeds(m, .985 - .03 * abs(sin(t * 9)), -.60 + 1.2 * t, .012, .050, i, 5)
    # city floor and circuit
    nw, sw = W(-.42, .70), W(-.42, -.48); se, e1, e2, ne = (.395, -.535), (.485, -.385), (.49, -.17), (.50, .545); city = [sw, se, e1, e2, (.58, .07), (.60, .32), ne, nw]; m.prism(city, H - .004, .010, 'eu_street', 'eu_street', k=.3); z = H + .006; wm = 'goldpale'
    hw = .165
    with m.at(0, 0, 0, th):
        gv = .075; u0 = -.42
        for a, b in ((.70, gv + .085), (gv - .085, -.48)): _wall(m, u0, a, u0, b, z - .004, hw, .046, wm, .042)
        for v in (.66, .535, .41, .285, -.115, -.205 - .03, -.44): _towerb(m, u0 - .020, v, z - .006, .084, .245, wm, slits=1)
        # the great gate: two towers, a deep round arch between them
        for q in (-1, 1): _towerb(m, u0 - .028, gv + q * .084, z - .006, .086, .305, wm, .112, slits=2, merl=3); banner(m, u0 - .02, gv + q * .084, z + .295, .12, 'legionred', .05)
        with m.at(u0 - .050, gv, z, -pi / 2): m.slab(rect(-.045, 0, .045, .205), [rarch(.058, .078, 8)], .062, wm, k=.35, back=None); _mer(m, -.045, .045, .008, .205, 3, .026, .013, wm); m.box(0, -.004, .134, .088, .012, .010, 'goldplain', k=.2)
    _wall(m, *sw, *se, z - .004, .082, .030, wm, .046, .022); _wall(m, *se, *e1, z - .004, .085, .030, wm, .046, .022); _wall(m, *ne, *nw, z - .004, .11, .032, wm, .050, .024); _wall(m, *e1, *e2, z - .004, .082, .028, wm, .046, .022)
    for x, y, a in ((*se, .2), (.118, -.551, .06), (*e1, .7), (*ne, 0), (.20, .552, 0), (-.16, .556, 0)): _towerb(m, x, y, z - .006, .070, .150, wm, turn=a)
    # the street grid and its houses
    inside = lambda x, y, e=.055: -.50 + e < y < .535 - e and x < .47 - e * .6
    aw = ['eu_bluecream', 'eu_redcream', None, 'eu_saffcream', None, 'eu_turqcream', None, None]; n = 0
    with m.at(0, 0, 0, th):
        for j, v in enumerate((-.400, -.283, -.166, -.049, .190, .303, .416, .529, .640)):
            for i, u in enumerate((-.290, -.122, .046, .214, .382, .55)):
                x, y = W(u, v)
                if not inside(x, y) or (i in (2, 3) and j in (3, 4)) or (j == 0 and i < 4) or (x > .36 and y > -.02) or (i == 0 and j == 8): continue
                n += 1; h = .058 + .030 * rnd(n, 3); wl = ('eu_mudpale', 'eu_mud', 'adobepale', 'eu_mudpale', 'limewash')[int(5 * rnd(n, 8))]
                if rnd(n, 2) > .45: _courthouse(m, u, v, z, .140, .092, h, wl, 'packed', n, awning=aw[n % 8])
                else: _tray(m, u - .038, v, z, .064, .092, h * 1.25, wl, 'packed'); _courthouse(m, u + .036, v, z, .076, .092, h, 'eu_mudpale', 'packed', n + 40, awning=aw[(n + 3) % 8]); _q(m, u - .038, v - .049, z, .024, .044, 'cedar'); [_q(m, u - .038 + q * .018, v - .049, z + h * .8, .011, .016) for q in (-1, 1)]
        # painted rooms, their roofs lifted off, along the south side
        for u, w, mu in ((-.275, .165, 'eu_mural'), (-.085, .185, 'eu_mural2'), (.108, .165, 'eu_mural')): _room(m, u, -.390, z, w, .112, .104, mu)
        for u, v, c, k in ((-.27, -.405, 1, 'lead'), (-.10, -.395, 5, 'robe'), (-.04, -.41, 0, 'lead'), (.10, -.40, 3, 'robe')): _man(m, u, v, z + .008, c, .052, .3, k, 5)
        for i, (u, v) in enumerate(((.262, -.43), (.300, -.385), (.262, -.345), (.325, -.445), (.350, -.33))): m.bush(u, v, z, .020 + .006 * (i % 2), 'pomegranate' if i % 2 else 'olive', i, seg=6, sq=1.2)
        # the market square with its columns, on the main street
        m.box(.13, .072, z, .31, .165, .008, 'paving', k=.2)
        for v in (-.004, .148): colonnade(m, -.010, v, .270, v, z + .006, 6, .062, .0075, 'goldpale', console=False, seg=6, cap='plain')
        for i, (u, v) in enumerate(((.03, .07), (.10, .09), (.17, .065), (.235, .085))): m.both([(u - .024, v - .018, z + .038), (u + .024, v - .018, z + .038), (u + .024, v + .018, z + .050), (u - .024, v + .018, z + .050)], ('eu_redcream', 'eu_purpgold', 'eu_saffcream', 'eu_turqcream')[i], k=.07); [_bar(m, (u + q * .022, v - .016, z + .006), (u + q * .022, v - .016, z + .038), .0032, 'timber') for q in (-1, 1)]; m.box(u, v + .004, z + .006, .040, .018, .016, 'silkgold', k=.08)
    # the citadel on the cliff
    T = _smooth([(.395, .03), (.50, -.03), (.60, .07), (.625, .30), (.54, .44), (.41, .40), (.375, .20)], 3); _slopes(m, T, lambda *q: [(.040, H - .03), (.022, H + .028), (0, H + .055)], 'packed', lambda *q: 'rockpale' if q[4] else 'cliff', seed=9, wob=.006); zc = H + .053
    K = [(.415, .045), (.505, .0), (.585, .085), (.605, .295), (.535, .405), (.425, .375)]
    for a, b in zip(K, K[1:] + K[:1]): _wall(m, *a, *b, zc, .088, .026, 'goldpale', .05, .022)
    for i, (x, y) in enumerate(K): _towerb(m, x, y, zc, .066, .135, 'goldpale', turn=.3 * i)
    _towerb(m, .52, .285, zc, .120, .250, 'goldpale', .125, .05, 4, slits=2); _tray(m, .495, .125, zc, .100, .105, .085, 'goldpale', 'packed'); [_q(m, .495 + q * .028, .0695, zc + .045, .014, .024) for q in (-1, 0, 1)]; banner(m, .52, .285, zc + .25, .15, 'legionred', .07)
    # down to the river: a landing, boats, palms
    m.box(.675, -.235, 0, .11, .17, .030, 'goldworn', k=.2); [m.box(.600 - .016 * i, -.235, .016 + .020 * i, .026, .075, .020, 'goldpale', k=.1) for i in range(7)]
    _boat(m, .800, -.215, .012, 1.50, .95, 'eu_redcream'); _boat(m, .835, .260, .012, 1.9, .90, 'eu_saffcream')
    for i, (x, y) in enumerate(((.60, -.485), (.655, -.455), (.700, .470), (.725, .09))): datepalm(m, x, y, .018, .13 + .03 * rnd(i, 1), i, 9)
    # ---- the siege: Shapur's ramp against the south end of the wall
    with m.at(0, 0, 0, th):
        v, top = -.325, .088; L0, L1, L2 = -.445, -.70, -1.02; a, b = .088, .135; z0 = H - .012
        for (u1, h1), (u2, h2) in (((L0, top), (L1, top)), ((L1, top), (L2 + .15, .004))):
            p, q = H + h1, H + h2; w1, w2 = a + (b - a) * h1 / top, a + (b - a) * h2 / top
            m.face([(u2, v - a, q), (u1, v - a, p), (u1, v + a, p), (u2, v + a, q)], 'earth', k=.3); m.face([(u2, v - w2, z0), (u1, v - w1, z0), (u1, v - a, p), (u2, v - a, q)], 'packed', k=.3); m.face([(u1, v + w1, z0), (u2, v + w2, z0), (u2, v + a, q), (u1, v + a, p)], 'packed', k=.3)
            n = 5
            for i in range(n): t = (i + .5) / n; uu, zz = u1 + (u2 - u1) * t, p + (q - p) * t; _bar(m, (uu, v - a * .94, zz + .003), (uu, v + a * .94, zz + .003), .0065, 'timberpale')
            for s in (-1, 1): _bar(m, (u1, v + s * a, p + .002), (u2, v + s * a, q + .002), .009, 'timber')
        for i in range(6): t = i / 5; uu = L0 - .02 - .30 * t; hh = top if uu > L1 else top * max(.1, (uu - (L2 + .15)) / (L1 - L2 - .15)); _bar(m, (uu, v - a - .05 * hh / top - .006, H), (uu, v - a - .006, H + hh + .012), .0075, 'timber')
        _siegetower(m, -.598, v, H + top + .004, .185, .365, -pi / 2, floors=4, flag='eu_purpgold', drop=-.30, lvl=3, pole=.21)
        for i, (u, w) in enumerate(((-.740, .03), (-.765, -.035), (-.795, .035), (-.815, -.03), (-.85, .01))): hh = top * (u - (L2 + .15)) / (L1 - L2 - .15); _persian(m, u, v + w, H + max(0, hh) + .006, pi / 2, i)
        for i, (u, w) in enumerate(((-.60, .18), (-.640, .235), (-.58, .27))): _persian(m, u, v + w, H, pi / 2, i, bow=True)
        for w in (.172,): _ladder(m, (-.530, v + w, H), (-.446, v + w, H + hw - .004), side=(0, 1), w=.024)
        for i, w in enumerate((-.43, -.345, -.29, -.155, -.065)): _man(m, -.412, w, z + hw - .004, 0, .054, -pi / 2, 'soldier', 5)
        # the Persian lines: a royal tent and banners
        for u, w, t in ((-.72, .30, .5), (-.80, .22, .6), (-.66, .40, .4), (-.77, .42, .5)): _tent(m, u, w, H, .088, .112, .080, 'eu_turqcream' if u < -.79 else 'eu_hide', t - th)
        with m.at(-.735, .075, H): m.lathe(0, 0, 0, [(.066, 0), (.064, .062)], 10, 'eu_purpgold', k=.12); m.lathe(0, 0, .060, [(.080, 0), (.040, .046), (0, .088)], 10, 'eu_purpgold', around=3); m.lathe(0, 0, .144, [(.007, 0), (.011, .010), (0, .032)], 6, 'gilt'); m.both([(-.018, -.068, 0), (.018, -.068, 0), (.018, -.068, .050), (-.018, -.068, .050)], DARK); banner(m, .09, -.045, 0, .20, 'eu_purpgold', .065)
        _ballista(m, -.60, .005, H, -pi / 2, .95); _persian(m, -.655, .015, H, pi / 2, 2)
    return m, 1536

# ---------- the caravan ----------
def _cloth(m, A, B, C, D, sag, mat, nu=6, nv=3, uv=(1, 1)):
    """an awning hung from four corners (anticlockwise from above), sagging between them"""
    def g(u, v): return tuple((A[i] * (1 - u) + B[i] * u) * (1 - v) + (D[i] * (1 - u) + C[i] * u) * v - (sag * (sin(pi * u) ** 1.0 * .6 + sin(pi * v) * .5 + .12 * cos(u * 4 * pi) * sin(pi * v)) if i == 2 else 0) for i in (0, 1, 2))
    for i in range(nu):
        for j in range(nv):
            c = [(i / nu, j / nv), ((i + 1) / nu, j / nv), ((i + 1) / nu, (j + 1) / nv), (i / nu, (j + 1) / nv)]; p = [g(*q) for q in c]; t = [(q[0] * uv[0], q[1] * uv[1]) for q in c]; [(m.face([p[q] for q in w], mat, uv=[t[q] for q in w]), m.face([(p[q][0], p[q][1], p[q][2] - .0022) for q in w[::-1]], mat, uv=[t[q] for q in w[::-1]])) for w in ((0, 1, 2), (0, 2, 3))]
def _roll(m, x, y, z, L, r, mat, turn=0):
    with m.at(x, y, z + r, turn): _loft(m, [(-L / 2, 0, r, r), (L / 2, 0, r, r)], mat, 8, .15); [_loft(m, [(s * L / 2 - .002, 0, r * .45, r * .45), (s * L / 2 + .002, 0, r * .45, r * .45)], 'gilt', 6) for s in (-1, 1)]
def caravan():
    m = _Model('caravan'); m.smooth = 62; H = .030
    P = _smooth([(-.96, .02), (-.90, -.34), (-.62, -.50), (-.2, -.535), (.25, -.50), (.66, -.53), (.93, -.38), (.97, .02), (.88, .36), (.60, .56), (.2, .62), (-.25, .60), (-.66, .58), (-.90, .36)], 3, .02, 2)
    _slopes(m, P, lambda *q: [(.075, 0), (.035, .016), (0, H)], 'rosesand', lambda *q: 'eu_steppe' if q[4] else 'rosesand', seed=2, wob=.014, k=.4)
    # wind-drawn sand, a beaten track for the moving string
    m.prism(_smooth([(-.86, -.33), (-.5, -.43), (0, -.405), (.5, -.435), (.84, -.38), (.86, -.27), (.45, -.285), (0, -.25), (-.5, -.285), (-.88, -.22)], 3), H - .01, .0145, 'eu_gravel', 'eu_gravel', k=.35)
    K = 1.62; z = H + .004
    for i, (x, y, a, c, cl, b) in enumerate(((-.735, -.315, .05, '#c8955f', 'silkred', 'silkblue'), (-.275, -.345, -.03, '#b37e4c', 'silkgold', 'silkpurple'), (.180, -.325, .03, '#d9b88c', 'silkblue', 'silkred'), (.625, -.345, -.05, '#bd8650', 'silkpurple', 'silkgold'))): _camel(m, x, y, z, a, K, c, cl, b)
    for a, b in (((-.545, -.305, .315), (-.405, -.345, .215)), ((-.085, -.350, .315), (.045, -.325, .215)), ((.370, -.320, .315), (.490, -.345, .215)), ((.812, -.355, .315), (.875, -.385, .165))): _limb(m, [(*a, .0036), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, min(a[2], b[2]) - .03, .0036), (*b, .0036)], '#6b2432', 4)
    _man(m, .905, -.375, z, 1, .20, pi / 2 + .1, 'lead'); _man(m, -.50, -.475, z - .004, 4, .20, pi / 2, 'robe')
    # the well, its trough and the people drawing
    wx, wy = .03, .10
    with m.at(wx, wy, H):
        for i in range(11): a = i * 2 * pi / 11; m.box(cos(a) * .098, sin(a) * .098, 0, .060, .036, .060 + .006 * rnd(i, 2), 'goldpale' if i % 3 else 'goldworn', k=.14, turn=a + pi / 2, bev=.006)
        m.water(oval(.084, .084, 11), .030, 'spring'); J = (0, 0, .315)
        for a in (.5, 2.6, 4.7): _bar(m, (cos(a) * .125, sin(a) * .125, 0), (J[0] - cos(a) * .012, J[1] - sin(a) * .012, J[2] + .02), .0085, 'timber')
        _wheel(m, 0, 0, .262, .030, .014, .5, 4); _bar(m, (.026, .014, .262), (.026, .014, .085), .004, '#e2c99a'); m.lathe(.026, .014, .058, [(.014, 0), (.021, .034), (.017, .034), (0, .026)], 7, 'leatherdark', k=.1); _bar(m, (-.026, -.014, .262), (-.150, -.060, .125), .004, '#e2c99a')
    _man(m, wx - .170, wy - .072, H, 2, .20, pi / 2 - .35, 'work'); _man(m, wx + .175, wy - .09, H, 0, .20, .5, 'carry')
    with m.at(.225, .165, H, .30): m.box(0, 0, 0, .215, .078, .046, 'goldworn', k=.16, bev=.005); m.box(0, 0, .046, .190, .054, .003, 'spring', k=.4)
    # merchants in the shade
    X, Y = -.60, .175
    with m.at(X, Y, H, .06):
        m.face([(-.235, -.150, .004), (.235, -.150, .004), (.235, .150, .004), (-.235, .150, .004)], 'rug1', uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
        A = (-.285, -.205, .250), (.285, -.205, .250), (.285, .205, .300), (-.285, .205, .300); _cloth(m, *A, .045, 'eu_redcream', 7, 4, (1.5, 1))
        for (a, b, c) in A: _bar(m, (a, b, 0), (a, b, c + .024), .0075, 'timber'); m.lathe(a, b, c + .020, [(.011, 0), (0, .026)], 6, 'gilt', k=.1)
        for (a, b, c) in A[:2]: _bar(m, (a, b, c), (a * 1.14, b - .085, 0), .0032, '#e2c99a')
        for i, t in enumerate(('silkgold', 'silkblue', 'silkpurple', 'silkred')): _roll(m, -.165 + .082 * i, .085, .004, .15, .026, t, pi / 2 + .05 * i)
        _roll(m, -.125, .085, .056, .15, .024, 'silkred', pi / 2); _roll(m, -.040, .085, .056, .15, .024, 'silkgold', pi / 2)
        m.box(.165, .060, .004, .085, .060, .055, 'cedar', k=.1, bev=.005); m.lathe(.165, .060, .058, [(.030, 0), (.040, .010), (.036, .010), (0, .004)], 8, 'gilt', k=.1)
        _man(m, .085, -.055, .004, 3, .20, -.9, 'lead'); _man(m, -.035, -.115, .004, 5, .20, 2.4, 'lead'); _man(m, -.185, -.075, .004, 1, .19, 1.3)
    for i, (x, y) in enumerate(((-.235, .245), (-.275, .330), (-.305, .175))): _pot(m, x, y, H, .088, 'adobered' if i else 'bakedbrick')
    # silks hung out to be seen
    with m.at(-.085, .415, H, -.05):
        for x in (-.205, .215): _bar(m, (x, 0, 0), (x, 0, .250), .0075, 'timber'); m.lathe(x, 0, .245, [(.010, 0), (0, .024)], 6, 'gilt', k=.1)
        _bar(m, (-.225, 0, .232), (.235, 0, .232), .0058, 'timber')
        for i, t in enumerate(('silkpurple', 'silkgold', 'silkred', 'silkblue')):
            x0 = -.190 + .100 * i; w = .088; L = .185 - .025 * (i % 2)
            for j in range(3):
                for k in range(2): g = lambda u, v: (x0 + w * u, -.010 - .012 * sin(u * 2 * pi + i) * v - .012 * v, .237 - L * v); f = [g(j / 3, (k + 1) / 2), g((j + 1) / 3, (k + 1) / 2), g((j + 1) / 3, k / 2), g(j / 3, k / 2)]; _sheet(m, f, t, .14)
    # the resting half
    _camel(m, .475, .330, H, -2.75, K, '#c8955f', 'silkgold', 'silkred', rest=True); _camel(m, .130, .480, H, -.25, K, '#dcbf95', 'silkred', 'silkgold', rest=True, load=False); _camel(m, .415, .085, H, .50, K * .97, '#a8733f', 'silkpurple', 'silkblue', rest=True)
    for i, (x, y, t) in enumerate(((.315, .395, 'silkblue'), (.290, .330, 'silkpurple'))): m.box(x, y, H, .095, .055, .050, t, k=.14, turn=.5 * i, bev=.008)
    # the guard, a mounted archer on a rise
    m.hill(.735, .185, .235, .050, 'eu_steppe', 3, 18, 4, .9, .30, .42, z=H - .003); _horse(m, .700, .165, H + .046, -.20, 1.72, '#3d2a22', '#17100d', 'silkred', rider=1, walk=True)
    datepalm(m, -.745, .470, H, .46, 1, 11); datepalm(m, .700, .470, H, .42, 4, 10); datepalm(m, -.560, .500, H, .36, 2, 9)
    for i, (x, y) in enumerate(((-.90, .18), (.86, -.14), (.35, .52), (-.44, .50), (-.10, -.12), (-.86, -.06), (.62, -.13))): tuft(m, x, y, H, .030, i)
    _stones(m, [(.90, .09, H), (.86, .28, H), (.60, .06, H), (-.93, -.10, H), (-.38, .55, H), (.42, -.14, H), (-.30, -.10, H), (-.94, .28, H)], .034, ('rock', 'rockpale'), 5)
    return m, 1024

# ---------- Zenobia's fortress ----------
def _terrain(m, cx, cy, bound, h, mat, nu=44, nv=12, k=.3, ease=1.0):
    """ground seen as a web from a centre out to an edge: bound(angle) -> distance, h(x, y, t) -> height with t = 0 at the edge, 1 in the middle"""
    R = [bound(i * 2 * pi / nu) for i in range(nu)]; g = lambda i, j: (lambda a, r, t: (cx + cos(a) * r, cy + sin(a) * r, h(cx + cos(a) * r, cy + sin(a) * r, t)))(i * 2 * pi / nu, R[i % nu] * (1 - j / nv) ** ease, j / nv)
    for i in range(nu):
        for j in range(nv):
            p = [g(i, j), g(i + 1, j), g(i + 1, j + 1), g(i, j + 1)][:3 if j == nv - 1 else 4]; c = [sum(q[s] for q in p) / len(p) for s in range(3)]; n = (Vector(p[1]) - Vector(p[0])).cross(Vector(p[2]) - Vector(p[0])).normalized(); mt = mat(*c, n.z)
            if len(p) == 4 and abs((Vector(p[3]) - Vector(p[0])).normalized().dot(n)) > .08: m.face([p[0], p[1], p[2]], mt, k=k); m.face([p[0], p[2], p[3]], mt, k=k)
            else: m.face(p, mt, k=k)
def _climb(m, a, b, za, zb, h, t, mat, step=.046, mh=.024, k=.40, walk='goldpale'):
    """a wall climbing a slope from a to b, its outside on the right hand; battlements step with it"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); s = (zb - za) / L
    with m.at(a[0], a[1], 0, math.atan2(b[1] - a[1], b[0] - a[0])):
        o, i, lo = -t / 2, t / 2, min(za, zb) - .05; m.face([(0, o, za - .05), (L, o, zb - .05), (L, o, zb + h), (0, o, za + h)], mat, k=k); m.face([(L, i, zb - .05), (0, i, za - .05), (0, i, za + h), (L, i, zb + h)], mat, k=k); m.face([(0, o, za + h), (L, o, zb + h), (L, i, zb + h), (0, i, za + h)], walk, k=k)
        n = max(1, round(L / step)); w = L / n * .60
        for q in range(n):
            x = L * (q + .5) / n; z = za + h + s * x; y0, y1 = o, o + .013; p = [(x - w / 2, y0), (x + w / 2, y0), (x + w / 2, y1), (x - w / 2, y1)]; e = s * w / 2; top = z + mh
            for c in range(4): u, v = p[c], p[(c + 1) % 4]; m.face([(*u, z + s * (u[0] - x) - .001), (*v, z + s * (v[0] - x) - .001), (*v, top), (*u, top)], mat, k=.3)
            m.face([(*c, top) for c in p], mat, k=.3)
def _col(m, x, y, z, h, r, mat='goldpale', seg=6):
    """a small column: base, shaft, flared head"""
    m.lathe(x, y, z, [(r * 1.35, 0), (r * 1.3, h * .07), (r, h * .09), (r * .88, h * .84), (r * 1.45, h * .97)], seg, mat, k=.2); m.box(x, y, z + h * .96, r * 3, r * 3, h * .05, mat, k=.2)
def _rows(m, x, y, z, w, d, mat, n=8, turn=0, h=.016):
    """a planted plot from far off: soft ridges of green with earth between"""
    with m.at(x, y, z, turn):
        m.box(0, 0, -.01, w, d, .014, 'earth', k=.3)
        for i in range(n): X = -w / 2 + w * (i + .5) / n; m.box(X, 0, .002, w / n * .72, d * (.93 - .06 * rnd(i, n)), h * (.8 + .5 * rnd(i, 3)), mat, k=.16, taper=.6)
def _edge(inn=.05, toe=.085, H=.05, low=.45):
    """an edge for _slopes on river land whose green is broad here and narrow there"""
    return lambda x, y, nx, ny: [(toe, 0), (toe * .5, H * low), (-inn * (.1 + 1.1 * abs(noise3(x * 4.5, y * 4.5, 0, 8)) * 1.6), H)]
def _portico(m, x0, y0, x1, y1, z, n, h, r, mat='goldpale', beam=None):
    for i in range(n): t = i / (n - 1); _col(m, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z, h, r, mat)
    L = math.hypot(x1 - x0, y1 - y0); m.box((x0 + x1) / 2, (y0 + y1) / 2, z + h, L + r * 4, r * 3.2, h * .16, beam or mat, k=.25, turn=math.atan2(y1 - y0, x1 - x0))
def halabiye():
    m = _Model('halabiye'); m.smooth = 46; hx, hy = -.50, -.16; base = .050; wl, pl = 'gypsum', 'eu_sparkplain'
    def hz(x, y):
        dx, dy = x - hx, y - hy; r = math.hypot(dx * (1.02 if dx < 0 else .80), dy * (1.45 if dy < 0 else 1.02)); t = max(0, min(1, 1 - (r - .125) / .54)); e = t * t * (3 - 2 * t); return base + .45 * (e * .55 + t ** 1.35 * .45)
    top = (hx + .10, hy - .055); R0, R1 = (.84, .30), (-.34, .455); S0 = [top, (-.215, -.245), (-.01, -.235), (.185, -.185), (.36, -.110), (.52, -.015), (.68, .110), R0]; N0 = [R1, (-.42, .285), (-.475, .120), (hx - .02, hy + .115)]
    def off(x, y):
        d = 9
        for L in (S0, N0):
            for (a, b), (c, e) in zip(L, L[1:]): t = max(0, min(1, ((x - a) * (c - a) + (y - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2))); d = min(d, math.hypot(x - a - t * (c - a), y - b - t * (e - b)))
        return d
    def ground_z(x, y, t):
        if t <= 0: return 0
        z = hz(x, y); r = math.hypot(x - hx, y - hy); town = y > -.25 + .35 * max(0, x) and x > hx and y > hy - .05; up = max(0, min(1, (z - base) / .07)) * max(0, min(1, (r - .16) / .07)) * max(0, min(1, (off(x, y) - .03) / .10)) * (.15 if town else 1)
        rib = 1 - 2 * abs(noise3(x * 4.2, y * 4.2, 0, 3)) * 1.6; return max(0, min(max(base - .004, z + up * (.075 * rib - .055 + .05 * fbm(x * 7, y * 7, 0, 6))), t * 1.25))
    B = _smooth([(-.96, -.06), (-.80, -.48), (-.45, -.64), (.0, -.60), (.42, -.50), (.80, -.30), (.97, .02), (.93, .34), (.70, .50), (.30, .525), (-.10, .515), (-.48, .50), (-.82, .38)], 6, .02, 4)
    ang = sorted((math.atan2(y - hy, x - hx) % (2 * pi), math.hypot(x - hx, y - hy)) for x, y in B)
    def bound(a):
        for (p, r), (q, s) in zip([(ang[-1][0] - 2 * pi, ang[-1][1])] + ang, ang + [(ang[0][0] + 2 * pi, ang[0][1])]):
            if p <= a <= q: return r + (s - r) * (a - p) / max(1e-6, q - p)
        return .5
    def skin(x, y, z, nz): return 'packed' if z > base + .425 else ('eu_cragdark' if nz < .60 else 'eu_crag') if z > base + .050 + .03 * noise3(x * 6, y * 6) else 'rock' if z > base + .018 else ('eu_silt' if z < .03 else 'eu_bankgreen' if y < -.35 or x > .62 else 'eu_street')
    _terrain(m, hx, hy, bound, ground_z, skin, 54, 16, .22, .92)
    _river(m, _smooth([(-.97, .36), (-.74, .42), (-.48, .475), (-.10, .490), (.30, .50), (.70, .475), (.90, .34), (1.00, .40), (.98, .62), (.80, .76), (.40, .80), (-.10, .775), (-.60, .80), (-.90, .70), (-1.0, .52)], 4), 6, lip=.045, bank='eu_silt', skip=lambda x, y: y < .52 and -.84 < x < .88)
    # the circuit: a long wall from the citadel down to the river on the right, a shorter one on the left, a river wall
    E0 = [R0, (.60, .385), (.36, .425), (.12, .440), (-.11, .450), R1]
    Z = lambda p: hz(*p); wh = .098
    for k, (a, b) in enumerate(zip(S0, S0[1:])):
        if k == 5: continue
        _climb(m, a, b, Z(a), Z(b), wh, .034, wl, k=.42)
    for a, b in zip(E0, E0[1:]): _climb(m, a, b, base, base, wh * .92, .034, wl, k=.42)
    for a, b in zip(N0, N0[1:]): _climb(m, a, b, Z(a), Z(b), wh, .034, wl, k=.42)
    for L in (S0[1:5] + [R0], N0[1:3], E0[1:]):
        for i, p in enumerate(L): q = L[i - 1] if i else L[1]; _towerb(m, p[0], p[1], Z(p) - .05, .088, .05 + .172, wl, turn=math.atan2(p[1] - q[1], p[0] - q[0]), merl=3, mh=.026, roof='goldpale', slits=2)
    # the south gate between two towers
    ga, gb = S0[5], S0[6]; t = math.atan2(gb[1] - ga[1], gb[0] - ga[0]); mid = ((ga[0] + gb[0]) / 2, (ga[1] + gb[1]) / 2); u = (cos(t), sin(t))
    _climb(m, ga, (mid[0] - u[0] * .085, mid[1] - u[1] * .085), Z(ga), base, wh, .034, wl); _climb(m, (mid[0] + u[0] * .085, mid[1] + u[1] * .085), gb, base, base, wh, .034, wl); _towerb(m, *ga, Z(ga) - .05, .088, .222, wl, turn=t, mh=.026, slits=2, roof='goldpale')
    with m.at(*mid, base - .004, t):
        for q in (-1, 1): _towerb(m, q * .078, -.012, 0, .078, .205, wl, .105, slits=2, mh=.026, roof='goldpale'); banner(m, q * .078, -.01, .20, .12, 'silkpurple', .05)
        with m.at(0, -.040, 0): m.slab(rect(-.042, 0, .042, .135), [rarch(.056, .060, 8)], .060, pl, k=.3); _mer(m, -.042, .042, .007, .135, 3, .024, .013, wl)
    # the barracks halfway up the left wall: three storeys of arched windows
    bx, by = -.452, .205; bz = Z((bx, by)) - .06
    with m.at(bx + .03, by + .01, bz, .25):
        _tray(m, 0, 0, 0, .185, .150, .285, wl, 'goldpale', .014, .02)
        for s, W in ((0, .185), (pi / 2, .150)):
            with m.at(0, 0, 0, s):
                D = .075 if s == 0 else .0925
                for f in range(3):
                    for q in range(4 if s == 0 else 3): X = -W / 2 + W * (q + .5) / (4 if s == 0 else 3); m.face([(x, -D - .003, zz) for x, zz in rarch(.024, .030, 5, 0, X)][::1] if 0 else [(x, -D - .003, .075 + .070 * f + zz) for x, zz in rarch(.024, .026, 5, 0, X)][::-1], DARK)
                for f in (0, 1, 2): m.box(0, -D, .062 + .070 * f, W * 1.02, .010, .007, pl, k=.2)
    # the citadel on the top
    cz = base + .445; K = [(hx + cos(a) * .138, hy + sin(a) * .115) for a in (.35, 1.75, 2.95, 4.05, 5.35)]; m.prism([(x + (x - hx) * .16, y + (y - hy) * .16) for x, y in K], cz - .07, .075, 'rockpale', 'packed', k=.25, taper=.93); cz += .004
    for a, b in zip(K, K[1:] + K[:1]): _climb(m, a, b, cz, cz, .082, .024, wl, .042)
    for i, p in enumerate(K): _towerb(m, *p, cz, .064, .135, wl, turn=1.3 * i, mh=.022, roof='goldpale')
    _towerb(m, hx + .020, hy + .005, cz, .130, .260, wl, .110, .12, 4, slits=2, roof='goldpale'); banner(m, hx + .02, hy, cz + .255, .19, 'silkpurple', .085)
    # the town: a columned street along the slope's foot, houses on both sides and up the hill
    z = base + .004; m.prism([(-.27, .300), (.62, .215), (.64, .262), (-.26, .352)], base - .01, .016, 'goldpale', 'paving', k=.2)
    for dy in (0, .060): _portico(m, -.24, .296 + dy, .24, .250 + dy, z, 8, .062, .0070, pl)
    n = 0
    for (x, y, w, d, tr) in ((-.20, .395, .11, .066, 0), (-.06, .388, .11, .066, 0), (.08, .376, .11, .066, 0), (.235, .362, .12, .066, 0), (.40, .345, .12, .075, 0), (.535, .320, .10, .075, 0), (-.17, .205, .12, .10, 0), (-.02, .190, .12, .10, 0), (.13, .175, .12, .10, 0), (.285, .160, .12, .10, 0), (.425, .135, .11, .09, 0), (-.16, .065, .115, .095, 0), (-.01, .055, .115, .095, 0), (.14, .045, .115, .095, 0), (.285, .035, .11, .085, 0), (-.10, -.070, .115, .085, 0), (.05, -.080, .11, .085, 0), (.19, -.070, .10, .07, 0)):
        n += 1; zz = hz(x, y); lo = min(hz(x + a * w / 2, y + b * d / 2) for a in (-1, 1) for b in (-1, 1)); hi = max(hz(x + a * w / 2, y + b * d / 2) for a in (-1, 1) for b in (-1, 1)); m.box(x, y, lo - .02, w + .020, d + .020, hi - lo + .024, 'rockpale', 'packed', k=.2, turn=-.09); _courthouse(m, x, y, hi + .003, w, d, .052 + .026 * rnd(n, 4), ('limewash', 'eu_mudpale', 'goldplain', 'adobepale')[n % 4], 'packed', n, -.09, (None, 'eu_purpgold', None, 'eu_turqcream', None, 'eu_redcream')[n % 6])
    # river landing, boats, gardens and people
    m.box(.30, .525, .0, .22, .070, .040, 'goldworn', k=.2); _boat(m, .30, .635, .012, .80, 1.05, 'eu_purpgold'); _boat(m, -.22, .660, .012, 2.35, 1.0, 'eu_redcream'); _boat(m, .76, .62, .012, .85, .85, 'eu_saffcream')
    for i, (x, y, h) in enumerate(((.80, -.10, .19), (.72, -.19, .15), (.58, -.30, .17))): datepalm(m, x, y, base - .01, h, i, 7)
    _rows(m, .44, -.315, base - .004, .22, .10, 'greenfield', 9, .35); _rows(m, .14, -.43, base - .004, .24, .11, 'barley', 10, .08); _rows(m, -.12, -.49, base - .008, .20, .09, 'vine', 8, .05)
    for x, y, c, k in ((.64, -.045, 3, 'robe'), (.69, -.06, 0, 'carry'), (.52, .225, 2, 'lead'), (.30, .512, 1, 'lead')): _man(m, x, y, (.040 if y > .5 else z + .006), c, .055, x * 9, k, 5)
    _stones(m, [(hx + cos(a) * r, hy + sin(a) * r * .8, hz(hx + cos(a) * r, hy + sin(a) * r * .8)) for a, r in ((3.6, .34), (4.1, .38), (4.6, .36), (5.0, .42), (5.3, .36), (3.2, .36))], .040, ('eu_cragdark', 'eu_crag', 'eu_cragdark'), 3)
    return m, 1536

# ---------- Sergiopolis ----------
def _archline(m, pts, y, t, mat, w=.012):
    """a raised moulding that follows an arch: its front and its outer edge"""
    c = (sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts)); o = [(c[0] + (x - c[0]) * (1 + t / max(.02, math.hypot(x - c[0], z - c[1]))), c[1] + (z - c[1]) * (1 + t / max(.02, math.hypot(x - c[0], z - c[1])))) for x, z in pts]
    f = lambda p: (p[0], y - w, p[1]); g = lambda p: (p[0], y, p[1])
    for (a, b), (e, d) in zip(zip(pts, o), list(zip(pts, o))[1:]): m.face([f(e), f(d), f(b), f(a)], mat, k=.06); m.face([f(d), g(d), g(b), f(b)], mat, k=.06); m.face([g(e), f(e), f(a), g(a)], mat, k=.06)
def _niches(m, x0, x1, y, z, n, w, h, mat=DARK, seg=5):
    """a row of round-headed shadows on a wall that faces -y"""
    for i in range(n): X = x0 + (x1 - x0) * (i + .5) / n; m.face([(x, y - .003, z + zz) for x, zz in rarch(w, h - w / 2, seg, 0, X)][::-1], mat, k=.2)
def _vault(m, x, y, z, w, L, h, mat, end, seg=7, thick=True):
    """a long barrel vault, its length along y, with closed ends"""
    r = w / 2; A = [(x - cos(pi * i / seg) * r, z + h + sin(pi * i / seg) * r * .9) for i in range(seg + 1)]
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, y + L / 2, b), (a, y - L / 2, b), (c, y - L / 2, d), (c, y + L / 2, d)], mat, k=.25)
    for s in (-1, 1): f = [(x - r, y + s * L / 2, z), (x + r, y + s * L / 2, z)] + [(a, y + s * L / 2, b) for a, b in A[::-1]]; m.face(f if s < 0 else f[::-1], end, k=.3)
    for s in (-1, 1): f = [(x + s * r, y - L / 2, z), (x + s * r, y + L / 2, z), (x + s * r, y + L / 2, z + h), (x + s * r, y - L / 2, z + h)]; m.face(f if s > 0 else f[::-1], end, k=.3)
def rusafa():
    m = _Model('rusafa'); m.smooth = 50; H = .035; z = H; wl, pl, lace = 'eu_sparkle', 'eu_sparkplain', 'eu_lace'
    P = _smooth([(-.97, -.10), (-.93, -.44), (-.62, -.66), (-.15, -.73), (.30, -.72), (.72, -.64), (.96, -.38), (.97, .12), (.93, .50), (.60, .655), (.05, .68), (-.55, .66), (-.92, .46)], 4, .03, 4)
    _slopes(m, P, lambda *q: [(.060, 0), (.03, .018), (0, H)], 'eu_steppe', lambda *q: 'eu_steppe' if q[4] else 'rosesand', seed=3, wob=.014, k=.4)
    A, B, C, D = (-.80, -.40), (.82, -.36), (.76, .55), (-.74, .50); wh, t = .165, .044; m.prism([A, B, C, D], H - .01, .014, 'eu_street', 'eu_street', k=.3)
    # the walls; their inner sides stand on two storeys of arches, as they still do
    gx, ga = .02, math.atan2(.04, 1.62); gy = -.40 + (gx + .80) * .04 / 1.62; G = .298
    for a, b in ((A, (gx - G, gy - G * .025)), ((gx + G, gy + G * .025), B), (B, C), (C, D), (D, A)): _wall(m, *a, *b, z - .004, wh, t, wl, .046, .028, pl, .45)
    for a, b, n in ((B, C, 13), (C, D, 21), (D, A, 13)):
        L = math.hypot(b[0] - a[0], b[1] - a[1])
        with m.at(a[0], a[1], z, math.atan2(b[1] - a[1], b[0] - a[0]) + pi):
            y = -t / 2; _niches(m, -L + .05, -.05, y, .012, n, .046, .066); _niches(m, -L + .05, -.05, y, .088, n, .040, .050); m.box(-L / 2, y, .079, L - .04, .012, .008, pl, k=.2)
    for (x, y), a in zip((A, B, C, D), (.1, .9, 0, .5)): m.lathe(x, y, z - .006, [(.072, 0), (.064, .215), (.072, .218), (.072, .228), (.056, .228), (.056, .222), (0, .222)], 12, wl, k=.3); [m.box(x + cos(i * pi / 4 + a) * .064, y + sin(i * pi / 4 + a) * .064, z + .221, .028, .014, .028, wl, k=.3, turn=i * pi / 4 + a + pi / 2) for i in range(8)]
    for a, b, ts in ((A, B, (.15, .31, .70, .86)), (B, C, (.34, .67)), (C, D, (.17, .34, .5, .66, .83)), (D, A, (.33, .67))):
        w = math.atan2(b[1] - a[1], b[0] - a[0])
        for q in ts: x, y = a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q; _towerb(m, x + sin(w) * .020, y - cos(w) * .020, z - .006, .096, .225, wl, .092, w, 3, 'goldpale', 2)
    # ---- the great gate, turned to face us
    with m.at(gx, gy, z - .004, ga, 1.14):
        for q in (-1, 1):
            X = q * .268; _towerb(m, X, -.055, 0, .150, .335, wl, .170, merl=4, slits=2, roof='goldpale', mh=.034); m.box(X, -.143, .165, .158, .012, .020, lace, k=.05); banner(m, X, -.05, .33, .17, 'silkgold', .07)
            for i in (-1, 1): m.face([(x, -.1405, .205 + zz) for x, zz in rarch(.030, .035, 6, 0, X + i * .034)][::-1], DARK)
        W, F = .388, -.045; holes = [rarch(.068, .088, 8, 0, -.126), rarch(.092, .112, 10, 0, 0), rarch(.068, .088, 8, 0, .126)]
        with m.at(0, F, 0): m.slab(rect(-W / 2, 0, W / 2, .262), holes, .075, wl, k=.30)
        m.box(0, -.10, 0, W, .125, .010, 'paving', k=.2)
        for h in holes: _archline(m, h[1:-1], F, .016, lace, .010)
        for q in (-.126, .126): m.box(q, F - .005, .140, .088, .014, .016, lace, k=.05)
        m.box(0, F - .006, .178, .120, .018, .018, lace, k=.05)
        xs = [-.182, -.072, .072, .182]; yc = F - .050
        for x in xs: column(m, x, yc, .010, .165, .0125, pl, seg=6, capmat='goldpale')
        for a, b in zip(xs, xs[1:]):   # an arcade carried on the free columns, carved all over
            c, w = (a + b) / 2, b - a; ho = rarch(w * .80, .004, 8, 0, c)
            with m.at(0, yc - .012, .174): m.slab(rect(a, 0, b, .078), [ho], .024, lace, k=.07); _archline(m, ho[1:-1], 0, .010, 'goldpale', .006)
        m.box(0, yc + .012, .250, W + .01, .060, .018, 'goldpale', k=.15, bev=.006); m.box(0, yc + .020, .2665, W * .98, .040, .012, lace, k=.05)
        m.box(0, F + .035, .260, W * .99, .082, .050, wl, pl, k=.3); _niches(m, -W * .46, W * .46, F - .006, .268, 7, .030, .036); _mer(m, -W / 2, W / 2, F + .004, .310, 7, .034, .014, wl)
    # inside: the columned street from the gate, a market hall round a yard, houses
    m.box(gx, .03, z - .002, .095, .76, .010, 'paving', k=.2)
    for q in (-1, 1): _portico(m, gx + q * .056, -.29, gx + q * .056, .40, z + .006, 8, .066, .0080, pl, 'goldpale'); m.box(gx + q * .078, .055, z + .083, .060, .72, .008, 'redtile', k=.10); m.box(gx + q * .100, .055, z + .004, .014, .70, .080, 'limewash', k=.3)
    _tray(m, gx, .455, z, .28, .085, .125, 'goldpale', 'packed'); _niches(m, gx - .12, gx + .12, .4125, z + .004, 5, .034, .075)
    # cisterns: four long vaults, one of them open to its water
    with m.at(-.515, -.035, z):
        m.box(0, 0, -.002, .50, .56, .010, 'goldpale', k=.3); vw, L = .108, .50
        for i in (0, 2, 3): _vault(m, -.166 + .111 * i, 0, .006, vw, L, .060, 'eu_vault', 'goldpale'); _niches(m, -.166 + .111 * i - .05, -.166 + .111 * i + .05, -L / 2, .008, 1, .040, .062); m.box(-.166 + .111 * i, .09, .108, .030, .030, .018, 'goldpale', k=.1)
        x = -.055; r = vw / 2
        for s in (-1, 1): m.box(x + s * (r - .005), 0, .006, .014, L, .062, 'goldpale', k=.25)
        m.box(x, L / 2 - .008, .006, vw, .016, .098, 'goldpale', k=.25); m.box(x, -L / 2 + .008, .006, vw, .016, .020, 'goldpale', k=.25); m.water([(x - r, -L / 2), (x + r, -L / 2), (x + r, L / 2), (x - r, L / 2)], .024, 'spring')
        for j in range(3):
            y = -.14 + .135 * j
            for a, b in zip([pi * i / 7 for i in range(7)], [pi * (i + 1) / 7 for i in range(7)]): p = lambda t, rr, dy: (x - cos(t) * rr, y + dy, .066 + sin(t) * rr * .9); m.face([p(a, r, -.013), p(b, r, -.013), p(b, r * .78, -.013), p(a, r * .78, -.013)][::-1], 'eu_vault', k=.2); m.face([p(a, r, .013), p(b, r, .013), p(b, r, -.013), p(a, r, -.013)][::-1], 'eu_vault', k=.2); m.face([p(a, r * .78, -.013), p(b, r * .78, -.013), p(b, r * .78, .013), p(a, r * .78, .013)][::-1], 'eu_vault', k=.2); m.face([p(a, r, .013), p(a, r * .78, .013), p(b, r * .78, .013), p(b, r, .013)][::-1], 'eu_vault', k=.2)
        for i, (px, py) in enumerate(((-.215, -.262), (.05, -.275))): _man(m, px, py, .008, i * 2 + 1, .062, .3, 'carry', 5)
    n = 0
    for x, y, w, d in ((.225, .36, .16, .14), (.43, .375, .17, .14), (.635, .39, .15, .13), (.225, .16, .16, .15), (.645, .19, .15, .15), (.225, -.045, .16, .15), (.645, -.01, .15, .15), (.44, -.185, .17, .14), (.66, -.195, .14, .13), (-.20, .36, .16, .13), (-.40, .37, .16, .13), (-.60, .375, .15, .12), (-.165, .17, .13, .14), (-.165, -.02, .13, .14)):
        n += 1; _courthouse(m, x, y, z + .003, w, d, .060 + .024 * rnd(n, 2), ('limewash', 'eu_mudpale', 'goldplain', 'limewash', 'eu_mud')[n % 5], 'packed', n, .025, (None, 'eu_bluecream', None, None, 'eu_saffcream')[n % 5])
    with m.at(.435, .10, z):   # the khan
        m.box(0, 0, 0, .15, .20, .008, 'paving', k=.2); [_bar(m, (q * .055, p, .006), (q * .055, p, .058), .006, pl) for q in (-1, 1) for p in (-.07, 0, .07)]; m.box(-.064, 0, .056, .030, .20, .012, 'goldpale', k=.2); m.box(.064, 0, .056, .030, .20, .012, 'goldpale', k=.2)
    # the desert at the gate: riders of the steppe and their camels come to water and trade
    _camel(m, -.34, -.575, z, .12, .78, '#c8955f', 'silkblue', 'silkgold'); _camel(m, .62, -.555, z, 2.6, .78, '#a8733f', 'silkgold', 'silkred', rest=True)
    for x, y, c, k, a in ((-.205, -.585, 2, 'lead', 1.6), (.02, -.60, 1, 'robe', .2), (.075, -.575, 3, 'lead', -.6), ): _man(m, x, y, z, c, .070, a, k, 6)
    _stones(m, [(.74, -.56, z), (-.88, -.36, z), (.91, -.22, z), (-.90, .34, z), (-.46, -.65, z)], .030, ('rockpale', 'rock'), 2)
    return m, 1536

# ---------- Mari ----------
def mari():
    m = _Model('mari'); m.smooth = 46; H = .050; z = H; w1, w2, rf = 'eu_mud', 'eu_mudpale', 'adobeplain'
    P = _smooth([(-.66, .10), (-.70, -.30), (-.60, -.52), (-.20, -.60), (.30, -.585), (.74, -.54), (.95, -.25), (.96, .20), (.84, .52), (.45, .64), (-.10, .655), (-.56, .58), (-.68, .36)], 4, .02, 6)
    _slopes(m, P, _edge(.09), 'packed', lambda *q: 'eu_bankgreen' if q[4] else 'eu_silt', seed=5, wob=.012, k=.35)
    # the harbour canal and its basin on the left
    _river(m, _smooth([(-.60, -.66), (-.54, -.52), (-.62, -.30), (-.655, -.05), (-.63, .20), (-.62, .42), (-.52, .58), (-.56, .68), (-.72, .68), (-.85, .52), (-.92, .28), (-.965, .06), (-.97, -.16), (-.93, -.36), (-.88, -.52), (-.78, -.68)], 4), 3, lip=.040, bank='eu_silt', skip=lambda x, y: x > -.70 and -.52 < y < .60)
    m.box(-.655, -.10, 0, .085, .34, .052, 'bakedbrick', k=.15); _boat(m, -.765, -.14, .012, 1.50, 1.05, 'eu_saffcream'); _boat(m, -.895, .02, .012, 1.9, .85, 'eu_redcream'); _boat(m, -.735, .36, .012, 1.65, .90, 'eu_bluecream')
    for i, y in enumerate((-.22, -.17, -.12, .0, .04)): _pot(m, -.632 + .012 * (i % 2), y, .052, .048, 'adobered' if i % 2 else 'adobepale', 7)
    # the palace: thick outer wall with pilasters, high at the gate
    x0, x1, y0, y1 = -.52, .50, -.44, .46; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; oh = .135; m.box(cx, cy, z - .01, x1 - x0, y1 - y0, .014, 'packed', k=.3)
    for X, Y, w, d in ((cx, y0, x1 - x0 + .03, .034), (cx, y1, x1 - x0 + .03, .034), (x0, cy, .034, y1 - y0 - .03), (x1, cy, .034, y1 - y0 - .03)):
        if Y == y0: [_tray(m, a, Y, z, b, d, oh, w1, rf, .008, .010) for a, b in ((-.315, .44), (.235, .56))]
        else: _tray(m, X, Y, z, w, d, oh, w1, rf, .008, .010)
    for a, b in ((x0 + .01, -.15), (.01, x1 - .01)): _mer(m, a, b, y0 - .012, z + oh, round((b - a) / .034), .016, .010, w1, .5)
    for X in (x0 - .012, x1 + .012):
        with m.at(X, cy, 0, pi / 2): _mer(m, -.43, .43, 0, z + oh, 24, .016, .010, w1, .5)
    for i in range(12): X = x0 + .03 + (x1 - x0 - .06) * i / 11; abs(X + .07) > .05 and m.box(X, y0 - .020, z - .01, .036, .012, oh * .93, w1, k=.3, taper=.97)
    for i in range(9): [m.box(s + (.020 if s > 0 else -.020), y0 + .05 + .098 * i, z - .01, .012, .036, oh * .93, w1, k=.3, taper=.97) for s in (x0, x1)]
    for q in (-1, 1): _tray(m, -.07 + q * .066, y0 - .020, z - .01, .074, .085, .225, w2, rf); m.box(-.07 + q * .066, y0 - .0645, z + .135, .060, .006, .018, 'limewash', k=.1); _mer(m, -.07 + q * .066 - .037, -.07 + q * .066 + .037, y0 - .058, z + .214, 3, .020, .012, w2)
    m.box(-.07, y0 - .008, z + .085, .062, .050, .040, 'cedar', w2, k=.1); _q(m, -.07, y0 + .010, z, .058, .09)
    # rooms round the courts: (x, y, w, d, height); what is left between them is open sky
    R = [(-.405, -.345, .155, .115), (-.405, -.215, .155, .115), (-.245, -.345, .135, .115), (.085, -.345, .125, .115), (.225, -.345, .125, .115), (.390, -.345, .165, .115),
         (-.430, .145, .110, .175), (-.430, -.040, .110, .165), (-.400, .345, .165, .165), (-.225, .385, .155, .085), (-.060, .385, .145, .085), (.100, .385, .145, .085), (.275, .385, .175, .085), (.435, .340, .100, .175),
         (.435, .140, .100, .195), (.435, -.055, .100, .165), (.435, -.215, .100, .120), (.035, .110, .050, .340), (.035, -.205, .050, .120)]
    for i, (X, Y, w, d) in enumerate(R):
        h = .088 + .050 * rnd(i, 4); _tray(m, X, Y, z, w - .004, d - .004, h, w2 if i % 3 else w1, rf, .009, .013)
        if w > .12 and rnd(i, 7) > .35: m.box(X + w * .2, Y, z + h - .016, .030, .030, .022, 'timber', DARK, k=.1)
        _q(m, X - w * .18, Y - d / 2 - .001, z, .024, .050)
    # the court of the palm, painted all round, and the throne hall behind it
    ax, ay, aw, ad = -.180, .055, .370, .270; m.box(ax, ay, z + .002, aw, ad, .010, 'limewash', k=.3)
    for X, Y, w, d, face in ((ax, ay + ad / 2, aw, .022, 0), (ax - aw / 2, ay, .022, ad, 1), (ax + aw / 2, ay, .022, ad, -1)): _tray(m, X, Y, z, w, d, .150, w2, rf, .006, .006)
    b = ay + ad / 2 - .0145; l, r = ax - aw / 2 + .0145, ax + aw / 2 - .0145; zz = z + .012; M = 'eu_marimural'
    for u, v, e in ((l, ax - .035, 0), (ax + .035, r, 0)): m.face([(u, b, zz), (v, b, zz), (v, b, z + .140), (u, b, z + .140)], M, uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
    m.face([(l, ay - ad / 2, zz), (l, b, zz), (l, b, z + .140), (l, ay - ad / 2, z + .140)], M, uv=[(0, 0), (2, 0), (2, 1), (0, 1)]); m.face([(r, b, zz), (r, ay - ad / 2, zz), (r, ay - ad / 2, z + .140), (r, b, z + .140)], M, uv=[(0, 0), (2, 0), (2, 1), (0, 1)])
    _q(m, ax, b - .001, zz, .052, .098); m.box(ax, b - .004, zz + .098, .072, .010, .012, 'cedar', k=.1); m.box(ax, .245, z, .33, .11, .012, 'limewash', k=.3); m.box(ax, .275, z + .010, .075, .040, .026, 'plasterred', k=.1)
    for s in (-1, 1): _tray(m, ax + s * .175, .255, z, .024, .135, .165, w2, rf, .006, .006)
    _tray(m, ax, .325, z, .374, .022, .170, w2, rf, .006, .006); m.face([(ax - .160, .3135, zz), (ax + .160, .3135, zz), (ax + .160, .3135, z + .155), (ax - .160, .3135, z + .155)], 'eu_mural2', uv=[(0, 0), (1.5, 0), (1.5, 1), (0, 1)])
    m.box(ax - .035, ay - .03, z + .010, .090, .090, .014, 'bakedbrick', 'earth', k=.1); datepalm(m, ax - .035, ay - .03, z + .02, .235, 1, 11)
    for a, c, k, t in (((-.29, -.05), 1, 'robe', .4), ((-.10, .0), 0, 'lead', -.5), ((-.245, .245), 4, 'robe', .2)): _man(m, *a, z + .012, c, .058, t, k, 5)
    # the great court, with the king's storehouse jars and weavers at work
    gx, gy, gw, gd = .222, .085, .320, .390; m.box(gx, gy, z + .002, gw, gd, .008, 'limewash', k=.3); _cloth(m, (.075, .150, z + .115), (.165, .150, z + .115), (.165, .270, z + .120), (.075, .270, z + .120), .012, 'eu_bluecream', 3, 2)
    [_bar(m, (.162, q, z), (.162, q, z + .118), .0048, 'timber') for q in (.155, .265)]
    for i in range(10): _pot(m, .285 + .030 * (i % 4) + .014 * (i // 4 % 2), .250 - .034 * (i // 4), z + .010, .046, 'adobered' if i % 3 else 'adobepale', 6)
    for a, c, k, t in (((.14, .02), 2, 'carry', .6), ((.25, .04), 5, 'work', -.4), ((.30, -.03), 3, 'lead', .2), ((.20, -.06), 0, 'robe', 1.2)): _man(m, *a, z + .010, c, .058, t, k, 5)
    # open storerooms at the front: rows of great jars
    m.box(-.07, -.30, z + .002, .18, .22, .008, 'limewash', k=.3); _man(m, -.07, -.33, z + .010, 1, .058, .1, 'robe', 5); m.box(-.345, -.145, z, .01, .01, .01, w1)
    for q in (-1, 1): m.box(-.07 + q * .035, y0 - .075, z - .01, .022, .034, .045, 'goldpale', k=.1, bev=.006); m.bush(-.07 + q * .035, y0 - .082, z + .030, .014, 'goldpale', 1, seg=6)
    # the stepped temple tower
    with m.at(.735, .225, z - .01):
        zz = 0
        for w, d, h, mt in ((.38, .46, .115, w1), (.285, .340, .095, w2), (.195, .225, .085, w1)):
            m.box(0, 0, zz, w, d, h, mt, rf, k=.28, taper=.94)
            for i in range(5): m.box(-w * .40 + w * .80 * i / 4, -d / 2 * .975, zz, w * .075, .016, h * .94, mt, k=.3, taper=.95)
            for i in range(4): m.box(w / 2 * .975, -d * .36 + d * .72 * i / 3, zz, .016, d * .07, h * .94, mt, k=.3, taper=.95)
            zz += h
        _tray(m, 0, .01, zz, .125, .135, .088, 'limewash', rf); _q(m, 0, .01 - .0705, zz, .034, .058, 'cedar'); m.box(0, .01 - .0685, zz + .066, .110, .008, .012, '#2f6c94', k=.1)
        for i in range(12): m.box(0, -.345 + .0185 * i, 0, .070, .020, .0245 * (i + 1) * .98, 'goldpale', k=.15)
        for q in (-1, 1): m.face([(q * .036 + (.010 if q > 0 else 0), -.36, 0), (q * .036 + (.010 if q > 0 else 0), -.12, 0), (q * .036 + (.010 if q > 0 else 0), -.12, .305), (q * .036 + (.010 if q > 0 else 0), -.36, .028)], w1, k=.3) if q > 0 else m.face([(-.046, -.12, 0), (-.046, -.36, 0), (-.046, -.36, .028), (-.046, -.12, .305)], w1, k=.3)
        _man(m, .0, -.20, .215, 1, .056, pi, 'carry', 5); _man(m, .01, -.395, .01, 5, .058, .2, 'robe', 5)
    donkey(m, .70, -.545, z, 2.9, .85, 'goldthatch'); _man(m, .78, -.555, z, 4, .058, 1.2, 'lead', 5); _man(m, -.655, -.05, .052, 2, .058, .5, 'carry', 5); _man(m, -.66, .03, .052, 1, .058, -1, 'lead', 5)
    # town houses, gardens, palms
    for i, (X, Y, w, d) in enumerate(((.60, -.30, .13, .11), (.755, -.285, .13, .11), (.60, -.43, .13, .10), (.755, -.415, .12, .10), (.56, .54, .13, .09), (.40, .555, .12, .08), (-.58, .46, .09, .11))): _courthouse(m, X, Y, z, w, d, .062, (w2, w1, 'adobepale')[i % 3], rf, i + 3, .05 * (i % 3 - 1), ('eu_redcream', None, 'eu_bluecream')[i % 3])
    _rows(m, -.38, -.525, z - .004, .22, .07, 'greenfield', 10, -.05); _rows(m, .10, -.535, z - .004, .26, .07, 'barley', 12, .02); _rows(m, .88, -.08, z - .004, .07, .16, 'greenfield', 4, .1)
    for i, (X, Y, h) in enumerate(((-.575, -.46, .20), (.90, -.27, .19), (.43, -.525, .17), (-.545, -.525, .15), (.875, .46, .19), (.55, -.545, .14))): datepalm(m, X, Y, z - .01, h, i + 2, 7)
    return m, 1024

# ---------- Nicephorium ----------
def _trefoil(w, h, x, z0):
    """a niche with a three-lobed head"""
    r = w * .27; s = z0 + h - r * 2.2; L = [(x - w / 2, z0)]; L += [(x - w / 2 + r - r * cos(a), s + r * sin(a)) for a in (0, .7, 1.4, 1.9)]; L += [(x - r * cos(a), s + r * 1.15 + r * sin(a)) for a in (.35, .95, pi / 2, pi - .95, pi - .35)]; return L + [(2 * x - a, b) for a, b in L[4::-1]]
def _kiln(m, x, y, z, r, h, turn=0, chim=True):
    """a domed brick furnace: glowing mouth, a stoke hole at its foot, a short stack"""
    with m.at(x, y, z, turn):
        m.lathe(0, 0, 0, [(r * 1.12, 0), (r * 1.10, h * .20), (r, h * .22), (r * .98, h * .45), (r * .80, h * .74), (r * .46, h * .93), (r * .30, h * .97)], 10, 'bakedbrick', k=.12)
        if chim: m.lathe(0, 0, h * .95, [(r * .32, 0), (r * .27, h * .30), (r * .33, h * .31), (r * .33, h * .36), (r * .20, h * .36), (r * .20, h * .30), (0, h * .30)], 8, 'bakedbrick', k=.12, mats=['bakedbrick'] * 4 + ['#2a1a14', 'eu_ember'])
        for zz, w, hh, d in ((h * .25, r * .80, h * .34, 1.0), (.002, r * .50, h * .17, 1.09)):
            o = rarch(w, hh - w / 2 if hh > w / 2 else hh * .4, 6, 0, 0); q = -r * d - .016; m.face([(a, q, zz + b) for a, b in o][::-1], 'eu_ember', k=.12)
            e = [(a * 1.34, b * 1.2) for a, b in o]
            for i in range(len(o) - 1): m.face([(o[i][0], q - .006, zz + o[i][1]), (o[i + 1][0], q - .006, zz + o[i + 1][1]), (e[i + 1][0], q - .006, zz + e[i + 1][1]), (e[i][0], q - .006, zz + e[i][1])][::-1][::-1] if 0 else [(e[i][0], q - .006, zz + e[i][1]), (o[i][0], q - .006, zz + o[i][1]), (o[i + 1][0], q - .006, zz + o[i + 1][1]), (e[i + 1][0], q - .006, zz + e[i + 1][1])], 'brickpale', k=.1); m.face([(e[i][0], q - .006, zz + e[i][1]), (e[i + 1][0], q - .006, zz + e[i + 1][1]), (e[i + 1][0], q + .05, zz + e[i + 1][1]), (e[i][0], q + .05, zz + e[i][1])], 'bakedbrick', k=.1); m.face([(o[i + 1][0], q - .006, zz + o[i + 1][1]), (o[i][0], q - .006, zz + o[i][1]), (o[i][0], q, zz + o[i][1]), (o[i + 1][0], q, zz + o[i + 1][1])], '#ff9a2e', k=.1)
GLASS = ['#3fc4b4', '#2f8fd0', '#7fd66a', '#d2f0e4', '#e2a23a', '#9a4fc0']
def _glassheap(m, x, y, z, r, n, c, seed=0):
    for i in range(n):
        a, q = i * 2.4 + seed, r * math.sqrt(i / n); s = .016 + .013 * rnd(i, seed); m.lathe(x + cos(a) * q, y + sin(a) * q, z - .003 + (r - q) * .55, [(s * .8, 0), (s, s * .7), (s * .45, s * 1.5), (0, s * 1.6)], 5, GLASS[(c + (i % 3 == 2)) % 6], k=.1, a0=i, a1=i + 2 * pi)
def raqqa():
    m = _Model('raqqa'); m.smooth = 52; H = .040; z = H; bb, bp = 'bakedbrick', 'brickpale'
    P = _smooth([(-.965, .0), (-.95, -.36), (-.72, -.60), (-.25, -.665), (.25, -.655), (.72, -.62), (.95, -.36), (.97, .05), (.84, .40), (.50, .63), (0, .70), (-.50, .63), (-.84, .38)], 4, .025, 8)
    _slopes(m, P, _edge(.06, .07, H), 'adobeplain', lambda *q: 'eu_bankgreen' if q[4] else 'eu_silt', seed=7, wob=.012, k=.35)
    # the horseshoe: a high inner wall with round towers, a lower wall before it, a ditch of shade between
    ys = -.255; U = [(.76, ys), (.775, -.08), (.765, .08)] + [(.765 * cos(a), .08 + .515 * sin(a)) for a in [pi * i / 20 for i in range(1, 20)]] + [(-.765, .08), (-.775, -.08), (-.76, ys)]; cy = .05
    m.prism(U, H - .01, .014, 'packed', 'packed', k=.3); h, t = .125, .042
    O = [(x * 1.105, cy + (y - cy) * (1.135 if y > cy else 1.02)) for x, y in U]
    for a, b in zip(O, O[1:]): m.box((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, z - .006, math.hypot(b[0] - a[0], b[1] - a[1]) + .008, .024, .056, 'brickred', 'brickpale', k=.25, turn=math.atan2(b[1] - a[1], b[0] - a[0]))
    for i, (a, b) in enumerate(zip(U, U[1:])):
        _wall(m, *a, *b, z - .004, h, t, bb, .048, .022, bp, .22); w = math.atan2(b[1] - a[1], b[0] - a[0])
        for q in (.5,):
            x, y = a[0] + (b[0] - a[0]) * q + sin(w) * .020, a[1] + (b[1] - a[1]) * q - cos(w) * .020; m.lathe(x, y, z - .004, [(.045, 0), (.040, h * 1.22), (.043, h * 1.24), (.043, h * 1.41), (.030, h * 1.415), (0, h * 1.38)], 8, bb, k=.22, mats=[bb, bp, bb, bp, 'earth'])
    gx = .47
    for a, b in (((-.76, ys), (-.07, ys)), ((.07, ys), (gx - .175, ys)), ((gx + .175, ys), (.76, ys))): _wall(m, *a, *b, z - .004, h * .9, t, bb, .048, .022, bp, .22)
    for x in (-.76, -.58, -.41, -.24, .76): m.lathe(x, ys - .016, z - .004, [(.046, 0), (.042, h * 1.18), (.045, h * 1.20), (.045, h * 1.37), (.032, h * 1.375), (0, h * 1.34)], 10, bb, k=.22, mats=[bb, bp, bb, bp, 'earth'])
    for q in (-1, 1): _towerb(m, q * .088, ys - .01, z - .004, .072, .20, bb, turn=0, roof=bp, mh=.024)
    with m.at(0, ys - .035, z - .004): m.slab(rect(-.053, 0, .053, .150), [arch(.064, .056, .100, 6)], .05, bb, k=.2); _mer(m, -.05, .05, .006, .150, 4, .020, .012, bb)
    # ---- the gate of the brick carvers: a great pointed arch, blind arches over and beside it
    with m.at(gx, ys - .030, z - .004):
        W, D, T = .360, .135, .315; c = 'eu_brickwork'
        m.box(-.122, .035, 0, .116, D, .190, bb, k=.2); m.box(.122, .035, 0, .116, D, .190, bb, k=.2); m.box(0, .035, .186, W, D, .114, bb, bp, k=.2)
        y = .035 - D / 2
        with m.at(0, y - .020, 0): m.slab(rect(-W / 2, 0, W / 2, .190), [arch(.130, .085, .160, 8), _trefoil(.050, .105, -.122, .035), _trefoil(.050, .105, .122, .035)], .0185, c, k=.11, edge=True, back=None)
        for q in (-1, 1): m.face([(q * .122 - .030, y - .0035, .030), (q * .122 + .030, y - .0035, .030), (q * .122 + .030, y - .0035, .150), (q * .122 - .030, y - .0035, .150)], 'eu_lace', k=.05)
        _archline(m, arch(.130, .085, .160, 8)[1:-1], y - .020, .016, bp, .007)
        m.box(0, y - .012, .190, W + .016, .030, .012, bp, k=.1); N = 7
        with m.at(0, y - .020, .2015): m.slab(rect(-W / 2, 0, W / 2, .090), [_trefoil(.034, .068, -W / 2 + W * (i + .5) / N, .008) for i in range(N)], .0185, c, k=.11)
        m.face([(-W / 2 + .005, y - .003, .203), (W / 2 - .005, y - .003, .203), (W / 2 - .005, y - .003, .290), (-W / 2 + .005, y - .003, .290)], 'brickred', k=.1)
        for i in range(N + 1): X = -W / 2 + W * i / N; i not in (0, N) and m.lathe(X, y - .022, .2105, [(.0062, 0), (.0050, .006), (.0050, .040), (.0075, .047)], 6, bp, k=.05)
        m.box(0, y - .010, .2915, W + .020, .040, .014, bp, k=.1); _mer(m, -W / 2, W / 2, y - .006, .304, 9, .026, .016, bb); _mer(m, -W / 2, W / 2, .035 + D / 2 - .01, .298, 9, .026, .014, bb)
        for q in (-1, 1): m.lathe(q * (W / 2 + .012), .020, 0, [(.056, 0), (.050, .270), (.057, .276), (.057, .300), (.044, .300), (.044, .284), (0, .284)], 12, bb, k=.2, mats=[bb, bp, bp, bp, bb, 'packed']); banner(m, q * (W / 2 + .012), .02, .28, .14, 'silkblue', .06)
    # ---- the glass quarter before the wall
    _kiln(m, -.66, -.405, z, .078, .150, -.10); _kiln(m, -.455, -.390, z, .092, .180, .06); _kiln(m, -.235, -.405, z, .074, .145, .20)
    with m.at(-.62, -.560, z, .12):  # a tank of molten glass, its roof off
        for X, Y, w, d in ((0, .045, .18, .018), (0, -.045, .18, .018), (-.081, 0, .018, .075), (.081, 0, .018, .075)): m.box(X, Y, 0, w, d, .038, bb, bp, k=.1)
        m.face([(-.074, -.038, .026), (.074, -.038, .026), (.074, .038, .026), (-.074, .038, .026)], 'eu_ember', k=.16)
    _glassheap(m, -.395, -.545, z, .060, 11, 0, 1); _glassheap(m, -.215, -.560, z, .050, 8, 1, 2); _glassheap(m, -.075, -.545, z, .036, 5, 3, 3)
    for i in range(7): _bar(m, (-.845 + .012 * (i % 4), -.47 + .018 * (i % 4), z + .009 + .016 * (i // 4)), (-.755 + .012 * (i % 4), -.49 + .018 * (i % 4), z + .009 + .016 * (i // 4)), .009, 'wood')
    with m.at(.085, -.455, z):  # the seller's table
        m.box(0, 0, .030, .17, .06, .008, 'timberpale', k=.1); [m.box(q * .07, 0, 0, .012, .05, .031, 'timber') for q in (-1, 1)]
        for i in range(7): m.lathe(-.070 + .0235 * i, .006 * (-1) ** i, .037, [(.006, 0), (.0105, .010), (.0085, .018), (.0035, .026), (.0060, .034), (0, .0335)], 5, GLASS[i % 6], k=.1)
        m.both([(-.10, -.045, .088), (.10, -.045, .088), (.10, .045, .112), (-.10, .045, .112)], 'eu_turqcream', k=.1); [_bar(m, (q * .096, s * .042, 0), (q * .096, s * .042, .100 + .012 * s), .0042, 'timber') for q in (-1, 1) for s in (-1, 1)]
    for x, y, c, k, a in ((-.555, -.485, 0, 'work', .2), (-.335, -.480, 4, 'work', -.5), (-.745, -.50, 2, 'carry', .9), (.02, -.535, 3, 'robe', 2.6), (.16, -.54, 5, 'robe', 3.6), (.44, -.47, 1, 'robe', .3), (.52, -.50, 0, 'lead', -.6)): _man(m, x, y, z, c, .066, a, k, 5)
    # ---- inside: a palace with four vaulted halls round a pool, brick houses, gardens
    with m.at(.02, .235, z + .003):
        m.box(0, 0, 0, .42, .36, .008, 'brickpale', k=.15); S = .105
        for i in range(4):
            a, b = (.42, .36) if i % 2 == 0 else (.36, .42)
            with m.at(0, 0, 0, i * pi / 2):
                _tray(m, -a * .33, b / 2 - .035, 0, a * .34 - (.0 if i % 2 == 0 else .07), .07, S, 'adobepale', 'packed'); _tray(m, a * .33 - (.0 if i % 2 == 0 else .0), b / 2 - .035, 0, a * .34 - (.0 if i % 2 == 0 else .07), .07, S, 'adobepale', 'packed')
                with m.at(0, b / 2 - .080, 0): m.slab(rect(-.066, 0, .066, .165), [arch(.090, .070, .135, 8)], .080, bb, k=.16, face='eu_brickwork', back='brickred'); m.box(0, .040, .1645, .136, .086, .008, bp, k=.1)
                _niches(m, -a * .46, -a * .19, b / 2 - .070, .012, 3, .022, .050) if i % 2 == 0 else None; _niches(m, a * .19, a * .46, b / 2 - .070, .012, 3, .022, .050) if i % 2 == 0 else None
        pool(m, oval(.060, .060, 8, pi / 8), .007, 'goldpale', 'spring', .014, .018)
        for q in (-1, 1): m.bush(q * .095, .0, .008, .026, 'pomegranate', q + 2, seg=7); m.bush(q * .10, -.055, .008, .020, 'greenfield', q, seg=6)
    n = 0
    for x, y, w, d in ((-.58, -.125, .15, .12), (-.40, -.125, .15, .12), (-.22, -.125, .14, .12), (.22, -.125, .14, .12), (.40, -.115, .14, .12), (.585, -.115, .15, .12), (-.545, .055, .16, .14), (.545, .065, .16, .14), (-.345, .19, .12, .12), (-.52, .235, .15, .13), (.52, .25, .15, .13), (-.33, .41, .14, .10), (.33, .41, .14, .10)):
        n += 1; _courthouse(m, x, y, z + .003, w, d, .060 + .026 * rnd(n, 6), ('adobepale', bb, 'eu_mudpale', 'brickred')[n % 4], 'packed', n, .0, (None, 'eu_turqcream', None, 'eu_saffcream', None)[n % 5])
    for i, (x, y, hh) in enumerate(((.87, -.28, .20),)): datepalm(m, x, y, z, hh, i, 7)
    _rows(m, .83, -.42, z - .004, .10, .14, 'greenfield', 5, .3)
    return m, 1024

# ---------- Circesium ----------
def _gabled(m, x, y, z, w, d, h, wall='limewash', turn=0, rise=.36, doors=3, seed=0):
    """a long low building under a red tiled roof, its ridge along x"""
    with m.at(x, y, z, turn):
        a, b = w / 2, d / 2; r = h + d * rise; e = .010; C = [(-a, -b), (a, -b), (a, b), (-a, b)]
        for i in range(4): j = (i + 1) % 4; f = [(*C[i], 0), (*C[j], 0), (*C[j], h), (*C[i], h)]; m.face(f if i % 2 == 0 else f[:3] + [(C[i][0], 0, r)] + f[3:], wall, k=.3)
        lo = h - e * rise * 2
        for s in (-1, 1): f = [(-a - e, s * (b + e), lo), (a + e, s * (b + e), lo), (a + e, 0, r + .004), (-a - e, 0, r + .004)]; m.face(f if s < 0 else f[::-1], 'redtile', k=.13); g = [(-a - e, s * (b + e), lo), (a + e, s * (b + e), lo), (a + e, s * b, lo), (-a - e, s * b, lo)]; m.face(g[::-1] if s < 0 else g, 'timber', k=.1)
        _bar(m, (-a - e, 0, r + .004), (a + e, 0, r + .004), .0055, 'redtile')
        for i in range(doors): X = -a + w * (i + .5) / doors; _q(m, X, -b - .003, 0, .020, h * .72, 'cedar'); _q(m, X + w / doors * .36, -b - .003, h * .45, .012, h * .28)
def circesium():
    m = _Model('circesium'); m.smooth = 52; H = .060; z = H; lm = 'limestone'
    P = _smooth([(-.52, .30), (-.54, .0), (-.53, -.28), (-.42, -.46), (-.05, -.50), (.35, -.485), (.72, -.43), (.95, -.28), (.975, .05), (.93, .42), (.62, .62), (.15, .67), (-.30, .645), (-.50, .52)], 4, .02, 5)
    _slopes(m, P, _edge(.07, .075, H, .5), 'eu_street', lambda *q: 'eu_bankgreen' if q[4] else 'eu_silt', seed=9, wob=.014, k=.35)
    # the two rivers join at the left front corner
    _river(m, _smooth([(-.52, .70), (-.66, .75), (-.84, .70), (-.94, .42), (-.975, .05), (-.96, -.32), (-.84, -.60), (-.55, -.735), (-.10, -.755), (.38, -.74), (.80, -.68), (.98, -.56), (.975, -.40), (.80, -.37), (.40, -.44), (.0, -.46), (-.34, -.43), (-.48, -.26), (-.50, .05), (-.47, .40)], 4), 9, lip=.040, bank='eu_silt', skip=lambda x, y: x > -.56 and y > -.52 and x < .90 and y < .62)
    # the fort: a square with great round corner towers, two half-round towers and a gate on each side
    with m.at(.20, .075, z, -.055):
        A = .435; h, t = .150, .046; m.box(0, 0, -.006, A * 2, A * 2, .010, 'eu_gravel', k=.3)
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2):
                for a, b in ((-A, -.088), (.088, A)): _wall(m, a, -A, b, -A, -.004, h, t, lm, .046, .026, 'goldpale', .34)
                m.box(0, -A, h * .84, .11, t * .9, h * .16 + .02, lm, 'goldpale', k=.3)
                for q in (-1, 1):
                    m.lathe(q * .245, -A - .020, -.006, [(.052, 0), (.046, .205), (.052, .209), (.052, .219), (0, .214)], 8, lm, k=.3, mats=[lm, lm, lm, 'goldpale']); [m.box(q * .245 + cos(a) * .046, -A - .020 + sin(a) * .046, .214, .024, .013, .026, lm, k=.3, turn=a + pi / 2) for a in [pi * j / 3 + .3 for j in range(6)]]
                    _towerb(m, q * .088, -A - .022, -.006, .082, .245, lm, .100, slits=2, roof='goldpale', mh=.028)
                with m.at(0, -A - .034, -.004): m.slab(rect(-.048, 0, .048, .165), [rarch(.062, .066, 8)], .070, lm, k=.3); _mer(m, -.048, .048, .007, .165, 3, .024, .013, lm)
                m.lathe(-A, -A, -.006, [(.088, 0), (.078, .262), (.086, .268), (.086, .282), (0, .276)], 12, lm, k=.3, mats=[lm, lm, lm, 'goldpale']); [m.box(-A + cos(a) * .078, -A + sin(a) * .078, .276, .030, .015, .032, lm, k=.3, turn=a + pi / 2) for a in [pi * j / 4.5 for j in range(9)]]
        for q in (-1, 1): banner(m, q * .088, -A - .02, .235, .15, 'legionred', .062); banner(m, q * A, -A, .262, .17, 'legionred', .07)
        for w, d in ((.085, .80), (.80, .075)): m.box(0, 0, .002, w, d, .006 if w < .5 else .0075, 'paving', k=.2)
        # barracks in rows, red roofs; the headquarters with its yard behind the crossing
        for s in (-1, 1):
            for j, y in enumerate((-.335, -.225, -.115)): _gabled(m, s * .215, y, .003, .300, .070, .052, ('limewash', 'goldplain', 'limewash')[j], 0, .40, 5)
            _gabled(m, s * .285, .120, .003, .175, .085, .062, 'goldplain', 0, .40, 3); _gabled(m, s * .285, .320, .003, .175, .085, .062, 'limewash', 0, .40, 3); _gabled(m, s * .290, .222, .003, .165, .070, .052, 'goldplain', 0, .40, 3)
        m.box(0, .215, .002, .300, .330, .012, 'paving', k=.2); _gabled(m, 0, .325, .013, .290, .115, .100, 'goldpale', 0, .42, 5)
        for q in (-1, 1): _portico(m, q * .128, .070, q * .128, .250, .013, 5, .056, .0072, 'goldpale', 'redtile')
        _portico(m, -.128, .058, -.040, .058, .013, 3, .056, .0072, 'goldpale', 'redtile'); _portico(m, .040, .058, .128, .058, .013, 3, .056, .0072, 'goldpale', 'redtile')
        _standard(m, .0, .225, .014, .17, 0)
        for i in range(4): _man(m, -.045 + .030 * i, .150, .014, 0, .058, 0, 'soldier', 5)
        _man(m, .0, .105, .014, 0, .058, pi, 'robe', 5); _horse(m, .005, -.245, .010, -pi / 2, .62, '#6a4028', '#1f1512', rider=0)
        for x, y in ((-.018, -.53), (.10, -.54)): _man(m, x, y, 0, 0, .058, 0, 'soldier', 5)
    # the quay on the left with its crane, goods and boats
    m.box(-.545, .020, 0, .15, .50, H + .004, 'greylime', 'paving', k=.18, bev=.004); [m.box(-.625, -.19 + .105 * i, 0, .022, .030, H + .020, 'greylime', k=.1, bev=.004) for i in range(5)]
    with m.at(-.565, .165, H + .003): _bar(m, (.03, -.03, 0), (.0, 0, .175), .008, 'timber'); _bar(m, (.03, .03, 0), (.0, 0, .175), .008, 'timber'); _bar(m, (.045, 0, .0), (-.110, 0, .215), .008, 'timber'); _bar(m, (-.108, 0, .212), (-.108, 0, .105), .0035, '#e2c99a'); m.box(-.108, 0, .070, .042, .042, .036, 'silkred', k=.1, bev=.005); _disc(m, .020, 0, .055, .028, .05, 0)
    for i, (x, y, t) in enumerate(((-.555, .035, 'timberpale'), (-.510, .045, 'silkblue'), (-.560, -.015, 'silkgold'), (-.525, -.005, 'timberpale'), (-.545, .030, 'silkpurple'))): m.box(x, y, H + .003 + (.032 if i == 4 else 0), .036, .036, .032, t, k=.1, turn=.2 * i, bev=.003)
    for i in range(6): _pot(m, -.575 + .030 * (i % 3), -.120 - .034 * (i // 3), H + .003, .050, 'adobered' if i % 2 else 'adobepale', 7)
    for x, y, c, k, a in ((-.515, -.065, 2, 'carry', -1.2), (-.585, .085, 4, 'lead', -.6), (-.50, .115, 1, 'robe', .8), (-.535, -.205, 5, 'lead', .2)): _man(m, x, y, H + .003, c, .062, a, k, 5)
    _boat(m, -.720, .060, .012, 1.52, 1.25, 'eu_redcream'); _boat(m, -.775, -.290, .012, 1.35, 1.1, 'eu_saffcream'); _boat(m, -.745, .450, .012, 1.75, 1.1, 'eu_bluecream')
    # a bridge of boats over the smaller river
    for i in range(4): _boat(m, .20, -.515 - .062 * i, .006, 0 if i % 2 else pi, .78, None, False)
    bx = .20; m.box(bx, -.615, .046, .070, .30, .008, 'eu_plankpale', k=.08); [_bar(m, (bx + q * .034, -.475, .078), (bx + q * .034, -.755, .078), .0042, 'timber') for q in (-1, 1)]; [_bar(m, (bx + q * .034, -.48 - .055 * i, .050), (bx + q * .034, -.48 - .055 * i, .082), .0042, 'timber') for q in (-1, 1) for i in range(6)]; _man(m, bx, -.60, .054, 3, .060, pi, 'carry', 5)
    for i, (x, y, hh) in enumerate(((.86, -.33, .19), (.77, -.385, .15), (-.40, .55, .19))): datepalm(m, x, y, z - .01, hh, i, 7)
    _rows(m, .25, .59, z - .004, .36, .07, 'greenfield', 12, -.03); _rows(m, .875, -.10, z - .004, .10, .22, 'barley', 5, -.05)
    for i in range(9): _reeds(m, -.95 + .05 * abs(i - 4) ** 1.2 * .4, -.45 + .13 * i, .012, .055, i, 5)
    return m, 1024
def siege():
    """the works of a siege: a hide-clad tower on wheels, a ram under its shed, stone and bolt throwers behind wicker baskets of earth, and the carpenters' yard that feeds them"""
    m = _Model('siege'); m.smooth = 50; z = .030
    P = _norms([(cos(a) * .93 * (1 + .05 * sin(a * 3 + 1)), sin(a) * .80 * (1 + .05 * sin(a * 4))) for a in [2 * pi * i / 40 for i in range(40)]]); _land(m, P, [(.075, 0), (.03, .018), (-.05, z)], 'eu_steppe', ['rosesand', 'packed'], .45, 3, .014)
    # the rollway of planks, and the tower on it
    with m.at(-.34, .05, 0, .16):
        for i in range(13): m.box(.012 * (rnd(i, 1) - .5), -.42 + i * .088, z - .004, .50, .058, .014, 'timberpale' if i % 3 else 'timber', k=.16, turn=.05 * (rnd(i, 2) - .5))
        _siegetower(m, 0, .02, z + .010, .36, .98, 0, floors=5, drop=.95, lvl=1, pole=.26)
        for q in (-1, 1): m.tube([(q * .15, -.20, z + .05), (q * .20, -.44, z + .035), (q * .16, -.60, z + .05)], .007, '#cbb48a', 4)
        for i in range(6): _man(m, (-1) ** i * (.175 + .02 * (i // 2)), -.34 - .11 * (i // 2), z, [4, 0, 3, 1, 0, 4][i], .088, pi, 'work')
        for i, (x, y, f) in enumerate([(-.06, -.02, 2), (.07, -.05, 3), (0, .02, 5), (-.10, .05, 5), (.10, .0, 5)]): _man(m, x, y, z + .062 + .189 * f, i, .085, pi, 'soldier' if i % 2 else 'archer')
    # the ram: a beam with a bronze head, slung under a steep shed of hides
    with m.at(.24, .16, z, -1.86):
        w, L, h = .15, .33, .15
        for s in (-1, 1):
            for v in (-.24, .24): _disc(m, s * (w + .012), v, .042, .042, .020, pi / 2)
            _bar(m, (s * w, -L, .05), (s * w, L, .05), .012, 'timber')
            for v in (-L + .02, 0, L - .02): _bar(m, (s * w, v, .05), (s * w, v, h + .012), .010, 'timber'); _bar(m, (s * w, v, h), (0, v, h + .165), .009, 'timber')
            for i in range(5):
                v0, v1 = -L - .02 + i * .140, -L - .02 + (i + 1) * .140; a, b = (s * (w + .035), h + .004), (0, h + .18); q = [(a[0], v0, a[1]), (a[0], v1, a[1]), (b[0], v1, b[1]), (b[0], v0, b[1])]; q = q if s > 0 else q[::-1]; t = .003 * (i % 2); m.face([(x, y, c + t) for x, y, c in q], 'eu_rawhide' if i % 2 else 'eu_hide', k=.2); m.face([(x * .985, y, c - .008) for x, y, c in q[::-1]], 'leatherdark', k=.2)
        _bar(m, (0, -L - .03, h + .182), (0, L + .03, h + .182), .012, 'timber')
        m.tube([(0, -.38, .105), (0, .52, .105)], .028, 'cedar', 7)
        for v in (-.30, -.1, .1, .30): m.lathe(0, v, .078, [(.001, 0), (.028, .012), (.028, .042), (.001, .054)], 7, '#d8c08c', k=.1); _bar(m, (0, v, .12), (0, v, h + .17), .004, '#d8c08c')
        m.box(0, .55, .070, .070, .11, .068, 'bronze', k=.12, taper=.9); m.box(0, .62, .078, .044, .06, .046, 'bronze', k=.12)
        for s in (-1, 1): m.tube([(s * .026, .53, .142), (s * .066, .51, .150), (s * .084, .55, .112), (s * .062, .585, .088)], .015, 'gilt', 5, r1=.004)
        for i, v in enumerate((-.26, -.05, .16)): _man(m, -.085, v, 0, i, .085, pi / 2, 'work'); _man(m, .085, v + .07, 0, i + 2, .085, -pi / 2, 'work')
    # throwers behind baskets of earth
    def basket(x, y, k=1): m.lathe(x, y, z - .004, [(.046 * k, 0), (.054 * k, .05 * k), (.048 * k, .10 * k), (.030 * k, .112 * k), (0, .118 * k)], 9, 'palmthatch', k=.12, mats=['palmthatch', 'palmthatch', 'packed', 'packed'])
    for x0, y0, n, a in ((-.80, .44, 4, .45), (.50, .60, 5, -.30)):
        for i in range(n): u = (i - (n - 1) / 2) * .108; basket(x0 + cos(a) * u, y0 + sin(a) * u + .01 * (i % 2), .95 + .12 * rnd(i, 5))
    _ballista(m, -.735, .27, z, .2, 1.45); _ballista(m, .37, .455, z, -.2, 1.45); _ballista(m, .58, .41, z, -.3, 1.45)
    for i, (x, y, t, kd) in enumerate([(-.80, .15, 2.9, 'work'), (-.66, .14, 3.3, 'archer'), (.27, .36, 2.6, 'work'), (.47, .31, 3.2, 'soldier'), (.72, .34, 3.9, 'work')]): _man(m, x, y, z, i + 1, .085, t, kd)
    # the carpenters' yard in front: logs, sawn planks, a wheel being fitted, stone shot, a cart, a cook fire under an awning
    for r_, n in ((0, 4), (1, 3), (2, 2)):
        for i in range(n): X = .30 + (i - (n - 1) / 2) * .050; m.tube([(X - .20, -.46 + (i - (n - 1) / 2) * .052 - .16, z + .024 + r_ * .042), (X + .16 - .0, -.46 + (i - (n - 1) / 2) * .052 - .02, z + .024 + r_ * .042)], .024, 'timber' if (i + r_) % 2 else 'cedar', 7, k=.14)
    for i in range(4): m.box(-.02, -.52, z + i * .017, .26 - .01 * i, .085, .013, 'timberpale' if i % 2 else 'eu_plankpale', k=.14, turn=.35 + .06 * (i % 2))
    for a in (-.1, .1): _bar(m, (.02 + a, -.34, z), (.02 + a, -.34, z + .06), .008, 'timber')
    _bar(m, (-.12, -.345, z + .066), (.17, -.335, z + .066), .013, 'timberpale'); _man(m, -.02, -.40, z, 1, .086, pi, 'work'); _man(m, .10, -.29, z, 3, .086, 0, 'work')
    _disc(m, -.18, -.53, z + .058, .058, .02, .5); _man(m, -.25, -.50, z, 2, .086, -1.2, 'work')
    for i, (x, y, h) in enumerate([(.76, -.14, 0), (.82, -.16, 0), (.79, -.10, 0), (.85, -.11, 0), (.795, -.135, .045), (.835, -.13, .045), (.815, -.13, .085)]): m.lathe(x, y, z + h - .003, [(0, 0), (.022, .008), (.029, .027), (.022, .046), (0, .054)], 8, 'limestone' if i % 2 else 'greylime', k=.1)
    _tent(m, .60, -.34, z, .24, .28, .20, 'eu_hide', -.5, 'silkred'); _tent(m, -.66, -.30, z, .22, .27, .19, 'eu_hide', .5, 'silkpurple')
    _watercart(m, -.02, .30, z, .5, 1.3); _horse(m, -.42, -.50, z, 1.3, 1.25, cloth='legionred'); _man(m, -.50, -.57, z, 4, .086, .6, 'lead')
    _standard(m, -.80, -.02, z, .34, 0); _standard(m, .89, .06, z, .32, 1); banner(m, .05, .58, z, .32, 'legionred', .11)
    for i in range(5): _man(m, -.10 + .078 * i, .52 + .012 * (i % 2), z, 0, .088, pi, 'soldier')
    _stones(m, [(.91, -.28, z), (-.90, .16, z), (.15, -.70, z), (-.40, -.70, z), (.80, -.40, z)], .035, seed=4)
    return m, 1536
