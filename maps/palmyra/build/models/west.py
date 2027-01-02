"""Western Syria for the Palmyra map: Emesa, Damascus, Beroea (Aleppo), Hama and its wheels, Bostra, Apamea, Laodicea, Antarados.
Every city has its own stone and its own colour. Triangles are kept for outline and life: windows, doors and shutters are painted into the walls (westF_*).
Ornaments that move are listed in ORNAMENTS, in each model's own coordinates."""
from stone import *
from stone import _uneven
from PIL import ImageDraw, ImageFilter

# ---------- surfaces of our own ----------
def _facade(base, joint, seed, rows=9, vary=.16, plaster=False, trim='#f6e6c6', bands=None):
    """a house wall, two storeys high: a pale string course over a line of shade, worn plaster that shows its stones, splashes at the foot. Openings are cut as faces by _open, so that they stay sharp"""
    W = 512; a = tx.plaster(W, base, seed, .26, 160) if plaster else tx.ashlar(W, base, joint, rows, vary, seed); mix = lambda c, k: tuple(int(max(0, min(255, v * k))) for v in tx._rgb(c))
    if bands: a = tx.banded(W, bands, 10, '#8a7560', seed)
    if plaster: n = tx._noise(W, 1.7, seed + 9)[..., None]; q = np.clip((n - .7) * 9, 0, .75); st = np.asarray(tx.ashlar(W, base, joint, 11, .3, seed + 2), 'f') * .84; a = Image.fromarray((np.asarray(a, 'f') * (1 - q) + st * q).clip(0, 255).astype('uint8'))
    d = ImageDraw.Draw(a)
    for y0 in (0, 256): d.rectangle([0, y0, W, y0 + 11], fill=mix(trim, 1)); d.rectangle([0, y0 + 12, W, y0 + 19], fill=mix(base, .6))
    g = np.asarray(a, 'f'); y = np.linspace(0, 1, W)[:, None, None]; foot = 1 - .3 * np.clip((y - .86) / .14, 0, 1); n = tx._noise(W, 1.5, seed + 5)[..., None]; r = np.random.default_rng(seed); s = np.asarray(Image.fromarray((r.random((3, 60)) * 255).astype('uint8')).resize((W, W), Image.BICUBIC), 'f')[..., None] / 255; return Image.fromarray((g * foot * (.84 + .16 * n + .12 * s)).clip(0, 255).astype('uint8'))
def _arcade(base, joint, trim, dark, seed, banded=False):
    """two storeys of round arches, eight bays wide"""
    W = 1024; a = tx.ashlar(512, base, joint, 10, .2, seed); im = Image.new('RGB', (W, W)); [im.paste(a, (x, y)) for x in (0, 512) for y in (0, 512)]; d = ImageDraw.Draw(im); mix = lambda c, k: tuple(int(max(0, min(255, v * k))) for v in tx._rgb(c))
    for b in range(8):
        cx = b * 128 + 64
        for r in (0, 1):
            y = r * 512; h = 215 if r == 0 else 190; q = 41; d.rectangle([b * 128, y, b * 128 + 128, y + 18], fill=mix(trim, 1.02)); d.rectangle([b * 128, y + 19, b * 128 + 128, y + 30], fill=mix(base, .55))
            n = 9
            for i in range(n): d.pieslice([cx - q - 15, y + h - 2 * q - 30, cx + q + 15, y + h + 2 * q + 30], 180 + 180 * i / n, 180 + 180 * (i + 1) / n, fill=mix(trim if i % 2 == 0 or not banded else '#4d474e', .98 if i % 2 else .88))
            d.rectangle([cx - q - 15, y + h, cx + q + 15, y + 512], fill=mix(trim, .86)); d.rectangle([cx - q - 19, y + h - 6, cx + q + 19, y + h + 12], fill=mix(trim, 1.04)); d.pieslice([cx - q, y + h - 2 * q, cx + q, y + h + 2 * q], 180, 360, fill=dark); d.rectangle([cx - q, y + h, cx + q, y + 512], fill=dark)
            if r == 0: d.rectangle([cx - q, y + 425, cx + q, y + 512], fill=mix(trim, .82)); d.rectangle([cx - q - 6, y + 415, cx + q + 6, y + 430], fill=mix(trim, 1.05))
    return im.filter(ImageFilter.GaussianBlur(.7))
def _twist(size, base, dark, seed, n=6):
    """a column shaft with spiral flutes: one repeat goes once round and once up"""
    y, x = np.mgrid[0:size, 0:size] / size; t = (x * n + y * n * .5) % 1; f = np.abs(2 * t - 1); g = np.clip(.52 + .62 * f ** .7, 0, 1.12)[..., None]; c = tx._rgb(base) * g + tx._rgb(dark) * (1 - g.clip(0, 1)) * .5; return tx._tint(Image.fromarray(c.clip(0, 255).astype('uint8')), seed, .14)
def _sea(size, deep, mid, light, seed):
    n = tx._noise(size, 2.0, seed)[..., None]; r = np.asarray(tx.water(size, mid, light, seed + 1), 'f'); return Image.fromarray((r * (.5 + .5 * n) + tx._rgb(deep) * (.5 - .5 * n)).clip(0, 255).astype('uint8'))
def _glacis(size, base, joint, seed):
    """a stone-faced slope: long courses, weather stains running down, grass in some of the joints"""
    a = np.asarray(tx.ashlar(size, base, joint, 8, .14, seed), 'f'); r = np.random.default_rng(seed); s = np.asarray(Image.fromarray((r.random((4, 40)) * 255).astype('uint8')).resize((size, size), Image.BICUBIC), 'f')[..., None] / 255; n = tx._noise(size, 1.6, seed + 2)[..., None]; a = a * (.84 + .2 * s); g = np.clip((n - .74) * 5, 0, .5); return Image.fromarray((a * (1 - g) + tx._rgb('#8d8f55') * g).clip(0, 255).astype('uint8'))
def _meadow(size, a, b, c, seed):
    n = tx._noise(size, 1.5, seed)[..., None]; q = tx._noise(size, .9, seed + 3)[..., None]; t = np.clip(n * 1.5 - .25, 0, 1); col = tx._rgb(a) * (1 - t) + tx._rgb(b) * t; u = np.clip((q - .62) * 4, 0, 1); return Image.fromarray((col * (1 - u) + tx._rgb(c) * u).clip(0, 255).astype('uint8'))
def _stripes(c, seed):
    im = Image.new('RGB', (256, 256), '#f3e3c0'); d = ImageDraw.Draw(im); [d.rectangle([i * 51.2, 0, i * 51.2 + 29, 256], fill=c) for i in range(5)]; return tx._tint(im, seed, .16)
def _rug(a, b, c, seed):
    im = Image.new('RGB', (192, 256), a); d = ImageDraw.Draw(im); d.rectangle([16, 16, 176, 240], fill=b); d.rectangle([34, 34, 158, 222], fill=a); d.polygon([(96, 44), (150, 128), (96, 212), (42, 128)], fill=c); d.polygon([(96, 84), (124, 128), (96, 172), (68, 128)], fill=b); return tx._tint(im.resize((256, 256)), seed, .15)
def _surfaces(out):
    n = 512; A, P = tx.ashlar, tx.plaster
    S = {
        'westF_cream': lambda: _facade('#ecd6a8', '#b08d60', 801, plaster=True), 'westF_honey': lambda: _facade('#dcb273', '#9a7046', 802, rows=10), 'westF_rose': lambda: _facade('#d79c72', '#9a6a48', 803, plaster=True), 'westF_ochre': lambda: _facade('#d8ab5c', '#9a7046', 804, plaster=True),
        'westF_white': lambda: _facade('#f4ecdb', '#c8b898', 805, plaster=True, trim='#fff8ea'), 'westF_lime': lambda: _facade('#e4d9c0', '#a1937a', 806, rows=10), 'westF_grey': lambda: _facade('#cbc0aa', '#857a68', 807, rows=10, trim='#eadfc8'),
        'westF_basalt': lambda: _facade('#5b545c', '#26232a', 808, rows=9, vary=.28, trim='#8b8388'), 'westF_band': lambda: _facade('#e6d5b2', '#4d474e', 809, bands=['#e9d8b4', '#57505a'], trim='#f3e6c8'),
        'westArcade': lambda: _arcade('#ddd0b6', '#9a8c74', '#f2e7cf', '#2b201c', 811), 'westArcadeBand': lambda: _arcade('#ddd0b6', '#9a8c74', '#f2e7cf', '#2b201c', 812, True), 'westArcadeDark': lambda: _arcade('#5e5861', '#28252c', '#8d8489', '#151217', 813), 'westArcadeGold': lambda: _arcade('#e6c48c', '#a67b50', '#f6e2b6', '#2f2019', 814),
        'westBarada': lambda: _sea(n, '#1a7f90', '#38aeb0', '#d2f4e6', 815),
        'westTwist': lambda: _twist(n, '#f2dfb9', '#8d6a45', 820), 'westSea': lambda: _sea(n, '#12486f', '#1f6f92', '#7fc3cc', 821), 'westHarbour': lambda: _sea(n, '#1a6a86', '#2f97a6', '#b5e6dd', 822), 'westRiver': lambda: _sea(n, '#2b5c56', '#4b8577', '#b9d8bd', 823), 'westLake': lambda: _sea(n, '#1f6b84', '#3c93a2', '#b0ded6', 824),
        'westGlacis': lambda: _glacis(n, '#dacfb5', '#8e8068', 825), 'westCyclop': lambda: A(n, '#cdb083', '#7c6142', 5, .3, 826), 'westMarble': lambda: P(n, '#f4ecdc', 827, .14, 90), 'westPave': lambda: A(n, '#d9ccb0', '#a5957a', 9, .2, 828), 'westPaveDark': lambda: A(n, '#6d6568', '#3a353b', 7, .26, 829), 'westGiltTile': lambda: rooftiles(n, '#eeb63e', '#8c5a1c', 8, 830), 'westTile': lambda: rooftiles(n, '#c96f45', '#7a3c26', 7, 831), 'westTilePale': lambda: rooftiles(n, '#d08a5c', '#86492f', 7, 832),
        'westSteppe': lambda: _meadow(n, '#b59a4e', '#d3ba6c', '#8f9148', 833), 'westTurf': lambda: _meadow(n, '#a39a4c', '#c6ae62', '#7f8d42', 834), 'westOasis': lambda: _meadow(n, '#5e8236', '#7f9a45', '#a98a58', 835), 'westCoast': lambda: _meadow(n, '#6b8a48', '#90a562', '#b9a067', 836), 'westRed': lambda: _meadow(n, '#94452f', '#b0593a', '#7a3a2c', 837), 'westLavaSoil': lambda: _meadow(n, '#46414a', '#655b61', '#33303a', 838), 'westGreen': lambda: _meadow(n, '#5f8c38', '#83aa4a', '#a7a457', 839), 'westDust': lambda: _meadow(n, '#cfb27a', '#e0c792', '#b99a62', 840),
        **{'westStripe' + k: (lambda c=c, i=i: _stripes(c, 860 + i)) for i, (k, c) in enumerate({'R': '#b3163c', 'O': '#dd9420', 'T': '#1f8f92', 'P': '#6a2383', 'B': '#2b4a9b'}.items())},
        'westRugA': lambda: _rug('#9e1b36', '#efd9a8', '#2b4a7b', 870), 'westRugB': lambda: _rug('#23527c', '#e9b24a', '#b3163c', 871), 'westRugC': lambda: _rug('#5d2277', '#f0e2c4', '#d98f28', 872),
        'westHide': lambda: P(n, '#857b76', 841, .34, 260), 'westPurple': lambda: P(n, '#6e2390', 842, .34, 60), 'westPlum': lambda: P(n, '#97306f', 843, .3, 60), 'westSail': lambda: P(n, '#efe0bd', 844, .2, 60), 'westHull': lambda: P(n, '#7a4b2e', 845, .5, 1500),
        'westLeafA': lambda: tx.leaves(n, '#5f8f38', '#93b957', '#3a6226', 850), 'westLeafB': lambda: tx.leaves(n, '#789a45', '#aac266', '#4c6e2c', 851), 'westLeafC': lambda: tx.leaves(n, '#4a7a36', '#7ba34c', '#2b4f23', 852), 'westApricot': lambda: tx.leaves(n, '#84a044', '#e39a3a', '#55752f', 853), 'westReed': lambda: tx.leaves(n, '#8da04f', '#bcc277', '#5c7436', 854),
    }
    os.makedirs(out, exist_ok=True)
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): q = p + f'.{os.getpid()}.png'; f().save(q); os.replace(q, p)
_surfaces(TEX)

# ---------- helpers: cheap in triangles, rich in outline ----------
def _ring(rx, ry, n=48, p=1.0, wob=.0, seed=0, x=0, y=0, a0=0):
    """a rounded outline, anticlockwise. p below 1 squares it off"""
    o = []
    for i in range(n):
        a = a0 + 2 * pi * i / n; c, s = cos(a), sin(a); w = 1 + wob * noise3(c * 1.9 + seed, s * 1.9, 0, seed) * 1.6; o.append((x + math.copysign(abs(c) ** p, c) * rx * w, y + math.copysign(abs(s) ** p, s) * ry * w))
    return o
def _loft(m, rings, mat, k=.5, mats=None, cap=None, capk=None):
    """skin over closed rings of points, lowest first, anticlockwise; the picture runs unbroken round it"""
    n = len(rings[0]); R = [[Vector(p) for p in r] for r in rings]; per = max(sum((r[i] - r[i - 1]).length for i in range(n)) for r in R); U = max(1, round(per / k)); v = [0]
    for a, b in zip(R, R[1:]): v.append(v[-1] + sum((a[i] - b[i]).length for i in range(n)) / n / k)
    for j in range(len(R) - 1):
        for i in range(n): q = (i + 1) % n; m.face([R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], mats[j] if mats else mat, uv=[(i / n * U, v[j]), ((i + 1) / n * U, v[j]), ((i + 1) / n * U, v[j + 1]), (i / n * U, v[j + 1])])
    if cap: z = R[-1][0].z; m.prism([(p.x, p.y) for p in R[-1]], z - .002, .002, mats[-1] if mats else mat, cap, k=capk or k)
def _land(m, pts, h, top, side=None, seed=0, k=.6, slope=.1):
    """the earth a model stands on: a low shelf whose edge melts into the board"""
    pts = [(max(-1.045, min(1.045, x)), y) for x, y in pts]
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts); sc = lambda f, z, j: [(cx + (x - cx) * (f - .03 * rnd(i, seed + j)), cy + (y - cy) * (f - .03 * rnd(i, seed + j)), z) for i, (x, y) in enumerate(pts)]
    _loft(m, [[(x, y, -.002) for x, y in pts], sc(1 - slope * .45, h * .62, 1), sc(1 - slope, h, 2)], side or top, k, cap=top)
def _quad(m, a, b, c, d, mat, **k): m.face([a, b, c, d], mat, **k)
def _roofflat(m, w, d, h, rim, floor, t=.011, drop=.013):
    a, b = w / 2, d / 2; o = [(-a, -b), (a, -b), (a, b), (-a, b)]; q = [(-a + t, -b + t), (a - t, -b + t), (a - t, b - t), (-a + t, b - t)]
    for i in range(4): j = (i + 1) % 4; m.face([(*o[i], h), (*o[j], h), (*q[j], h), (*q[i], h)], rim, k=.3); m.face([(*q[j], h - drop), (*q[i], h - drop), (*q[i], h), (*q[j], h)], rim, k=.3)
    m.face([(*p, h - drop) for p in q], floor, k=.3)
def _rooftile(m, w, d, h, rise, tile, trim, along=True, over=.012, k=.15):
    """ridge front to back (along) or side to side, with eaves and a ridge"""
    with m.at(0, 0, h, 0 if along else pi / 2):
        if not along: w, d = d, w
        a, b, e = w / 2 + over, d / 2 + over, .007
        for s in (-1, 1): q = [(s * a, -b, e), (s * a, b, e), (s * .0004, b, rise + e), (s * .0004, -b, rise + e)]; m.face(q if s > 0 else q[::-1], tile, k=k * 1.25); q = [(s * a, -b, 0), (s * a, b, 0), (s * a, b, e), (s * a, -b, e)]; m.face(q if s > 0 else q[::-1], tile, k=k); q = [(-a, s * b, 0), (a, s * b, 0), (a, s * b, e), (0, s * b, rise + e), (-a, s * b, e)]; m.face(q if s < 0 else q[::-1], trim, k=.3)
        m.tube([(0, -b - .003, rise + e), (0, b + .003, rise + e)], .0055, tile, 3, k=.1)
def _fronts(m, w, d, z, h, f, seed, sides=(0, 1, 2, 3), bay=.062):
    """street fronts on four walls: an upper storey over a ground floor if it is tall enough"""
    tall = h > .1
    for i in sides:
        a, b = (w, d) if i % 2 == 0 else (d, w); n = max(1, round(a / bay)); u = int(rnd(seed, i) * 8) / 8; y = -b / 2
        with m.at(0, 0, 0, i * pi / 2): m.face([(-a / 2, y, z), (a / 2, y, z), (a / 2, y, z + h), (-a / 2, y, z + h)], f, uv=[(u, 0), (u + n / 8, 0), (u + n / 8, 1 if tall else .5), (u, 1 if tall else .5)])
def jar(m, x, y, z, h=.05, mat='adobered', turn=0): m.lathe(x, y, z, [(h * .16, 0), (h * .36, h * .48), (h * .13, h * .84), (h * .2, h), (0, h * .96)], 5, mat, k=.1)
WOOD = {'westF_white': ('#2b6ea0', '#2f8f96', '#7a4a2c'), 'westF_basalt': ('#a8763f', '#8a4f31', '#7a5a3c')}
def _open(m, w, d, z, h, f, seed, sides=(0, 1, 3), bay=.06):
    """doors and windows, sharp at any distance: a pale frame and a dark opening, some with shutters"""
    trim = {'westF_basalt': '#a39a9c', 'westF_white': '#fff6e4'}.get(f, '#f3e2bf'); dark = '#17131a' if f == 'westF_basalt' else DARK; wood = WOOD.get(f, ('#2f7f86', '#7a4a2c', '#8f3326')); tall = h > .1; fl = h / 2 if tall else h
    for i in sides:
        a, b = (w, d) if i % 2 == 0 else (d, w); n = max(1, int(a / bay + .25)); dr = int(rnd(seed, 11 + i) * n)
        with m.at(0, 0, z, i * pi / 2):
            Q = lambda x0, z0, x1, z1, o, c: m.face([(x0, -b / 2 - o, z0), (x1, -b / 2 - o, z0), (x1, -b / 2 - o, z1), (x0, -b / 2 - o, z1)], c)
            for j in range(n):
                X = -a / 2 + a * (j + .5) / n
                for st in range(2 if tall else 1):
                    z0 = fl * st; q = rnd(j * 5 + st, seed + i)
                    if st == 0 and j == dr and i in (0, 1):
                        H = min(.056, fl * .8); W = .014; Q(X - W - .006, z0, X + W + .006, z0 + H + .008, .002, trim); c = wood[int(q * 3)]
                        if q > .45: m.face([(X + p, -b / 2 - .0042, z0 + r) for p, r in rarch(W * 2, H - W, 4)[::-1]], dark if q > .7 else c)
                        else: Q(X - W, z0, X + W, z0 + H, .0042, c)
                    elif q > .16:
                        W = .0095 if st or not tall else .007; zb = z0 + fl * (.34 if st or not tall else .5); H = fl * .4 if st or not tall else fl * .24; Q(X - W - .004, zb - .006, X + W + .004, zb + H + .006, .002, trim); Q(X - W, zb, X + W, zb + H, .0042, dark)
                        if q > .7 and st: [Q(X + s * (W + .0055) - .0055, zb - .001, X + s * (W + .0055) + .0055, zb + H + .001, .0062, wood[int(q * 29) % 3]) for s in (-1, 1)]
def _post(m, x, y, z, h, r=.0028, mat='timber', n=3):
    for i in range(n): a, b = (2 * pi * (i + q) / n for q in (0, 1)); m.face([(x + cos(a) * r, y + sin(a) * r, z), (x + cos(b) * r, y + sin(b) * r, z), (x + cos(b) * r, y + sin(b) * r, z + h), (x + cos(a) * r, y + sin(a) * r, z + h)], mat, k=.1)
def _plain(f): return {'westF_cream': 'goldplain', 'westF_honey': 'gold', 'westF_rose': '#d79c72', 'westF_ochre': 'plasterochre', 'westF_white': 'limewash', 'westF_lime': 'limestone', 'westF_grey': 'greylime', 'westF_basalt': 'basalt', 'westF_band': 'limestone'}[f]
def _house(m, x, y, z, w, d, h, f='westF_cream', turn=0, seed=0, kind='flat', floor='packed', tile='westTile', extra=True, sink=0, opens=(0, 1, 3), rugs=('westRugA', 'westRugB', 'westRugC')):
    """a house in a street. kind: flat (roof terrace), tile, or court"""
    p = _plain(f); m.hs = getattr(m, 'hs', 0) + 1; h += .0007 * (m.hs % 5)
    with m.at(x, y, z, turn):
        if sink: [m.face([(c * w / 2 - s * d / 2 * 0, 0, 0)] * 0 or q, p, k=.3) for c, s, q in [(0, 0, [(-w / 2, -d / 2, -sink), (w / 2, -d / 2, -sink), (w / 2, -d / 2, 0), (-w / 2, -d / 2, 0)]), (0, 0, [(w / 2, -d / 2, -sink), (w / 2, d / 2, -sink), (w / 2, d / 2, 0), (w / 2, -d / 2, 0)]), (0, 0, [(-w / 2, d / 2, -sink), (-w / 2, -d / 2, -sink), (-w / 2, -d / 2, 0), (-w / 2, d / 2, 0)])]]
        _fronts(m, w, d, 0, h, f, seed); _open(m, w, d, 0, h, f, seed, opens)
        if kind == 'court':
            t = min(w, d) * .26; a, b = w - 2 * t, d - 2 * t; o = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; q = [(-a / 2, -b / 2), (a / 2, -b / 2), (a / 2, b / 2), (-a / 2, b / 2)]; hi = h + .022; lo = h - .004; fl = .006
            for i in range(4): j = (i + 1) % 4; m.face([(*o[i], h), (*o[j], h), (*o[j], hi), (*o[i], hi)], p, k=.3); ux, uy = ((o[j][k] - o[i][k]) / math.hypot(o[j][0] - o[i][0], o[j][1] - o[i][1]) * .0005 for k in (0, 1)); m.face([(o[i][0] + ux, o[i][1] + uy, hi), (o[j][0] - ux, o[j][1] - uy, hi), (q[j][0] - ux, q[j][1] - uy, lo), (q[i][0] + ux, q[i][1] + uy, lo)], tile, k=.18); m.face([(*q[j], fl), (*q[i], fl), (*q[i], lo), (*q[j], lo)], f, uv=[(.25 * i + .25, 0), (.25 * i, 0), (.25 * i, .5), (.25 * i + .25, .5)])
            m.face([(*c, fl) for c in q], 'paving', k=.2)
            if extra:
                r = min(a, b) * .2; m.lathe(-a * .15, -b * .15, fl, [(r, 0), (r, .013), (r * .74, .013)], 6, 'westMarble', k=.1); m.lathe(-a * .15, -b * .15, fl + .0128, [(r * .75, 0), (0, .0)], 6, 'spring', k=.2); _blob(m, a * .2, b * .2, h * .3, min(a, b) * .3, h * .95, ('westLeafB', 'pomegranate', 'westApricot')[seed % 3], seed, 6)
        elif kind == 'tile': _rooftile(m, w, d, h, min(w, d) * .26, tile, p, along=d >= w)
        else:
            _roofflat(m, w, d, h, p, floor); e = rnd(seed, 5); fx = h - .013; g = 1 if rnd(seed, 6) > .5 else -1
            if extra and min(w, d) > .075:
                if e > .62: hh = .034; m.box(g * (w / 2 - w * .2), d / 2 - d * .2, fx, w * .36, d * .36, hh, p, floor, k=.3); m.box(g * (w / 2 - w * .2), d / 2 - d * .38 - .003, fx, .018, .006, hh * .72, DARK)
                elif e > .42: m.face([(-g * w * .28 + sx * w * .17, sy * d * .22, fx + .003) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], rugs[int(rnd(seed, 8) * len(rugs)) % len(rugs)], uv=[(0, 0), (1, 0), (1, 1), (0, 1)])
                elif e > .22: _canopy(m, 0, 0, fx, w * .62, d * .55, .04, STRIPES[int(rnd(seed, 9) * 5)])
                else: jar(m, -g * w * .25, -d * .22, fx, .03); _blob(m, g * w * .24, -d * .2, fx, .016, .03, 'pomegranate', seed)
STRIPES = ('westStripeR', 'westStripeO', 'westStripeT', 'westStripeP', 'wool')
def _canopy(m, x, y, z, w, d, h, cloth, turn=0):
    """a striped cloth on four poles"""
    with m.at(x, y, z, turn):
        a, b = w / 2, d / 2; P = [(-a, -b, h * .9), (a, -b, h * .9), (a, b, h * 1.12), (-a, b, h * 1.12)]; u = [(0, 0), (1, 0), (1, 1), (0, 1)]; m.face(P, cloth, uv=u); m.face(P[::-1], cloth, uv=u[::-1]); [_post(m, px * .97, py * .97, 0, pz) for px, py, pz in P]
def _awning(m, x, y, z, w, out=.05, drop=.022, cloth='westStripeR', turn=0):
    with m.at(x, y, z, turn): A = [(-w / 2, -out, -drop), (w / 2, -out, -drop), (w / 2, 0, 0), (-w / 2, 0, 0)]; B = [(-w / 2, -out - .002, -drop - .012), (w / 2, -out - .002, -drop - .012), (w / 2, -out, -drop), (-w / 2, -out, -drop)]; u = [(0, 0), (1, 0), (1, 1), (0, 1)]; m.face(A, cloth, uv=u); m.face(A[::-1], cloth, uv=u[::-1]); m.face(B, cloth, uv=u)
def _block(m, x, y, w, d, z, h, fs, seed=0, turn=0, lot=.125, tiles=.3, courts=.15, tile='westTile', floor='packed', skip=None, extra=True, awn=STRIPES, rugs=('westRugA', 'westRugB', 'westRugC')):
    """a city block cut into adjoining houses, each its own height, colour and roof"""
    def cut(x0, y0, x1, y1, s, deep=0):
        W, D = x1 - x0, y1 - y0; asp = max(W, D) / min(W, D)
        if (W * D > lot * lot * 1.75 or asp > 2.1) and deep < 7:
            t = .42 + .16 * rnd(s, 1)
            if W > D: c = x0 + W * t; cut(x0, y0, c, y1, s * 2 + 1, deep + 1); cut(c, y0, x1, y1, s * 2 + 2, deep + 1)
            else: c = y0 + D * t; cut(x0, y0, x1, c, s * 2 + 1, deep + 1); cut(x0, c, x1, y1, s * 2 + 2, deep + 1)
            return
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; q = rnd(s, 2)
        if skip and skip(cx, cy): return
        kind = 'court' if q < courts and min(W, D) > lot * .8 else 'tile' if q < courts + tiles else 'flat'
        _house(m, cx, cy, 0, W - .004, D - .004, h * (.72 + .56 * rnd(s, 3)), fs[int(rnd(s, 4) * len(fs)) % len(fs)], 0, s, kind, floor, tile, extra, rugs=rugs, opens=[i for i, e in ((0, y0 + d / 2), (1, x1 - w / 2), (3, x0 + w / 2)) if abs(e) < 1e-6])
        if awn and abs(y0 + d / 2) < 1e-6 and rnd(s, 7) > .45: _awning(m, cx, y0 - .001, h * .42, W * .62, .042, .016, awn[int(rnd(s, 8) * len(awn)) % len(awn)])
    with m.at(x, y, z, turn): cut(-w / 2, -d / 2, w / 2, d / 2, seed * 97 + 1)
# living things
def _blob(m, x, y, z, r, h, mat, seed=0, seg=7, low=None):
    """a crown of leaves: lumpy, never a ball"""
    pr = ((.5, 0), (1.0, .3), (.86, .66), (.4, .93)); R = []
    for j, (q, t) in enumerate(pr): R.append([(x + cos(2 * pi * i / seg + j * .22) * r * q * (.74 + .5 * rnd(i + j * 9, seed)), y + sin(2 * pi * i / seg + j * .22) * r * q * (.74 + .5 * rnd(i + j * 9, seed)), z + h * (t + .07 * (rnd(i * 3 + j, seed) - .5) * (j > 0))) for i in range(seg)])
    for j in range(3):
        for i in range(seg): q = (i + 1) % seg; m.face([R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], (low or mat) if j == 0 else mat, k=.26)
    for i in range(seg): m.face([R[3][i], R[3][(i + 1) % seg], (x, y, z + h)], mat, k=.26)
def _tree(m, x, y, z, h, mat='westLeafA', seed=0, n=1, seg=7):
    _post(m, x, y, z, h * .42, h * .04, 'wood', 4)
    if n == 1: _blob(m, x, y, z + h * .3, h * .36, h * .72, mat, seed, seg, 'westLeafC')
    else:
        for i in range(n): a = i * 2 * pi / n + seed; t = h * .2; _blob(m, x + cos(a) * t, y + sin(a) * t, z + h * (.3 + .13 * (i % 2)), h * .27, h * .5, mat, seed + i * 3, seg, 'westLeafC')
def _poplar(m, x, y, z, h, seed=0, mat='poplar', w=.11):
    _post(m, x, y, z, h * .18, h * .022, 'wood'); R = []; seg = 6
    for j, (q, t) in enumerate(((.45, .1), (1, .36), (.72, .7))): R.append([(x + cos(pi / 3 * i + j * .5) * h * w * q * (.8 + .45 * rnd(i + j * 7, seed)), y + sin(pi / 3 * i + j * .5) * h * w * q * (.8 + .45 * rnd(i + j * 7, seed)), z + h * t) for i in range(seg)])
    for j in range(2):
        for i in range(seg): q = (i + 1) % seg; m.face([R[j][i], R[j][q], R[j + 1][q], R[j + 1][i]], mat, k=.22)
    for i in range(seg): m.face([R[2][i], R[2][(i + 1) % seg], (x, y, z + h)], mat, k=.22)
def _cypress(m, x, y, z, h, seed=0): _poplar(m, x, y, z, h, seed, 'leafdark', .085)
def _palm(m, x, y, z, h, seed=0, n=9):
    a = seed * 2.4; b = h * .09; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * t) for t in (0, .5, 1)]; m.tube(P, h * .034, 'timber', 5, r1=h * .024, k=.07); c = P[-1]
    for i in range(n):
        q = i * 2.399 + seed; up = (.8, .25)[i % 2]; L = h * (.46 + .08 * rnd(i, seed)); W = h * .07; nx, ny = -sin(q) * W, cos(q) * W; o = [(c[0] + cos(q) * L * t * .9, c[1] + sin(q) * L * t * .9, c[2] + L * (up * t - 1.05 * t * t)) for t in (.0, .52, 1)]; mid = o[1]; mt = 'palmdark' if i % 2 else 'frond'
        for s in (-1, 1): w = (mid[0] + nx * s, mid[1] + ny * s, mid[2] - W * .55); m.both([o[0], mid, w], mt, k=.2); m.both([mid, o[2], w], mt, k=.2)
    for i in range(2): q = i * 2.9 + seed; m.lathe(c[0] + cos(q) * h * .06, c[1] + sin(q) * h * .06, c[2] - h * .15, [(h * .012, 0), (h * .045, h * .05), (0, h * .11)], 5, '#c96a1e')
def _hedge(m, x0, y0, x1, y1, z, r, mat='vine', seed=0, step=None, h=1.5):
    """a lumpy row of vines, beans or barley: fat and thin by turns, like bushes that have grown together"""
    L = math.hypot(x1 - x0, y1 - y0); n = max(3, round(L / (step or r * 1.9))); ux, uy = (x1 - x0) / L, (y1 - y0) / L; S = []
    for i in range(n + 1):
        t = i / n; f = (1.12 if i % 2 else .78) * (.85 + .3 * rnd(i, seed)) * (.6 if i in (0, n) else 1); q = r * f; hh = r * h * f; px, py = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t; S.append([(px + uy * q, py - ux * q, z), (px + uy * q * .55, py - ux * q * .55, z + hh), (px - uy * q * .55, py + ux * q * .55, z + hh * .96), (px - uy * q, py + ux * q, z)])
    for a, b in zip(S, S[1:]): [m.face([a[j], b[j], b[j + 1], a[j + 1]], mat, k=.13) for j in range(3)]
    m.face(S[0][::-1], mat, k=.13); m.face(S[-1], mat, k=.13)
def _plot(m, x, y, w, d, z, mat='vine', soil='earth', rows=5, seed=0, turn=0, h=1.5, r=None, step=None):
    """a field of rows running front to back"""
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .007, soil, k=.4)
        for i in range(rows): X = -w / 2 + w * (i + .5) / rows; _hedge(m, X, -d / 2 + .008, X, d / 2 - .008, .0065, r or w / rows * .37, mat, seed + i * 7, h=h, step=step)
def _folk(m, x, y, z, c=0, h=.06, turn=0, arm=False, load=None):
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.021, 0), (.0145, .036), (.0175, .058), (0, .07)], 5, CLOTHES[c % 6], k=.1); m.lathe(0, 0, .064, [(.007, 0), (.0118, .010), (0, .024)], 4, ['#4a2c1e', '#8e1f3a', '#efe4cc', '#5a3520'][c % 4], k=.1)
        if arm: m.tube([(.014, -.004, .054), (.022, -.022, .050)], .0042, CLOTHES[c % 6], 3)
        if load: m.lathe(0, 0, .086, [(.008, 0), (.017, .012), (0, .026)], 5, load, k=.1)
def _limb(m, P, mat, seg=5, k=.1, flat=1.0):
    """a smooth limb through (x, y, z, radius) points: bodies, necks, trunks"""
    Q = [Vector(p[:3]) for p in P]; R = []
    for i, p in enumerate(Q):
        t = (Q[min(i + 1, len(Q) - 1)] - Q[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 0, 1)) if abs(t.z) < .9 else Vector((1, 0, 0))).normalized(); w = t.cross(u); R.append([p + (u * cos((a + .5) * 2 * pi / seg) * flat + w * sin((a + .5) * 2 * pi / seg)) * P[i][3] for a in range(seg)])
    for i in range(len(Q) - 1):
        for a in range(seg): b = (a + 1) % seg; m.face([R[i][a], R[i][b], R[i + 1][b], R[i + 1][a]], mat, k=k)
    m.face(R[0][::-1], mat, k=k); m.face(R[-1], mat, k=k)
def _camel(m, x, y, z, turn=0, k=1, load='silkred', c='#c08d58', rider=None):
    """a loaded dromedary facing +x, about .2 long"""
    with m.at(x, y, z, turn, k):
        _limb(m, [(-.076, 0, .098, .010), (-.06, 0, .100, .025), (-.02, 0, .108, .031), (0, 0, .122, .036), (.025, 0, .106, .030), (.06, 0, .104, .020)], c, 5, flat=.9); _limb(m, [(.05, 0, .104, .019), (.088, 0, .100, .013), (.108, 0, .135, .0105), (.114, 0, .172, .0115), (.13, 0, .176, .0115), (.15, 0, .166, .006)], c, 4); _limb(m, [(-.076, 0, .105, .005), (-.09, 0, .064, .003)], '#8d6038', 3)
        for a in (-.052, .048):
            for q in (-1, 1): _post(m, a, q * .016, 0, .09, .0085, c, 4)
        if load:
            for q in (-1, 1): m.box(0, q * .040, .078, .078, .028, .048, load, k=.12)
            m.box(0, 0, .146, .06, .05, .014, 'silkgold' if load != 'silkgold' else 'silkred', k=.1)
        if rider is not None: _folk(m, 0, 0, .15, rider, .075, pi / 2)
def _quadruped(m, x, y, z, turn=0, k=1, c='#8a6a48', dark='#4a3426', horns=False, load=None, rider=None, mane=True):
    """a horse, donkey or ox facing +x, about .13 long"""
    with m.at(x, y, z, turn, k):
        _limb(m, [(-.052, 0, .066, .010), (-.04, 0, .068, .0195), (-.008, 0, .066, .020), (.026, 0, .068, .0205), (.042, 0, .072, .012)], c, 5, flat=.88); _limb(m, [(.03, 0, .074, .015), (.052, 0, .096 if not horns else .082, .0095), (.063, 0, .1 if not horns else .084, .0095), (.084, 0, .083 if not horns else .07, .0055)], c, 4); _limb(m, [(-.05, 0, .074, .005), (-.064, 0, .03, .003)], dark, 3)
        for a in (-.038, .032):
            for q in (-1, 1): _post(m, a, q * .011, 0, .058, .006, dark, 4)
        if horns: [m.tube([(.06, q * .006, .09), (.066, q * .026, .108)], .0036, '#e8dcc0', 3, r1=.0012) for q in (-1, 1)]
        elif mane: m.both([(.026, 0, .09), (.056, 0, .104), (.058, 0, .116), (.03, 0, .102)], dark)
        if load: [m.box(-.005, q * .026, .05, .05, .018, .032, load, k=.1) for q in (-1, 1)]
        if rider is not None: _folk(m, -.004, 0, .08, rider, .07, pi / 2)
def _crowd(m, pts, z, h=.06, seed=0):
    for i, (x, y) in enumerate(pts): _folk(m, x, y, z, int(rnd(i, seed) * 6), h * (.94 + .12 * rnd(i, seed + 1)), rnd(i, seed + 2) * 6.28, arm=i % 4 == 0, load=('adobered' if i % 7 == 2 else None))
# building
def _col(m, x, y, z, h, r, mat='westMarble', seg=8, cap=None, lean=True):
    """a column for long rows: plinth, flared base, tapering shaft, a leafy capital and its slab"""
    c = cap or mat; m.box(x, y, z, r * 2.9, r * 2.9, r * .5, mat, k=.2); t = r * 2.1
    m.lathe(x, y, z + r * .5, [(r * 1.34, 0), (r * 1.0, r * .55), (r * .86, h - t - r * .5)], seg, mat, around=1, k=.2) if mat != 'westTwist' else m.lathe(x, y, z + r * .5, [(r * 1.3, 0), (r, r * .5), (r * .86, h - t - r * .5)], seg, mat, around=1)
    m.lathe(x, y, z + h - t, [(r * .86, 0), (r * 1.12, r * .9), (r * 1.48, r * 1.66)], seg, c, k=.14); m.box(x, y, z + h - r * .46, r * 2.8, r * 2.8, r * .46, c, k=.2)
def _collite(m, x, y, z, h, r, mat='westMarble', seg=6, cap=None):
    """the same column for long rows seen from further off"""
    c = cap or mat; t = r * 2.1; m.lathe(x, y, z, [(r * 1.55, 0), (r * .99, r * .9), (r * .86, h - t)], seg, mat, around=1, k=.2); m.lathe(x, y, z + h - t, [(r * .86, 0), (r * 1.5, r * 1.7)], seg, c, k=.14); m.box(x, y, z + h - r * .44, r * 2.9, r * 2.9, r * .44, c, k=.2)
def _twistcol(m, x, y, z, h, r, seg=6, turns=.80, rings=6, lit='#fdf0d2', shade='#b08a5c', cap='westMarble', hand=1):
    """a column whose flutes wind up the shaft, light and dark by turns, cut as real faces so that the twist stays sharp"""
    m.box(x, y, z, r * 2.9, r * 2.9, r * .5, cap, k=.2); t = r * 2.1; m.lathe(x, y, z + r * .5, [(r * 1.34, 0), (r * 1.04, r * .6)], seg, cap, k=.2); z0 = z + r * 1.1; H = h - t - r * 1.1
    P = lambda i, j: (x + cos(2 * pi * (i / seg + hand * turns * j / rings)) * r * (1 - .14 * j / rings), y + sin(2 * pi * (i / seg + hand * turns * j / rings)) * r * (1 - .14 * j / rings), z0 + H * j / rings)
    for j in range(rings):
        for i in range(seg): m.face([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], lit if i % 2 else shade)
    m.lathe(x, y, z + h - t, [(r * .86, 0), (r * 1.12, r * .9), (r * 1.48, r * 1.66)], seg, cap, k=.14); m.box(x, y, z + h - r * .46, r * 2.8, r * 2.8, r * .46, cap, k=.2)
def _ent(m, x0, y0, x1, y1, z, h, t, mat='westMarble', band='frieze', top=None):
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)): m.box(0, 0, 0, L, t, h * .36, mat, k=.3); m.box(0, 0, h * .36, L * .998, t * .9, h * .34, band, k=.13); m.box(0, 0, h * .7, L + t * .5, t * 1.5, h * .3, top or mat, k=.3)
def _row(m, x0, y0, x1, y1, z, n, h, r, mat='westMarble', ent=True, band='frieze', skip=(), fine=False, **kw):
    for i in range(n):
        if i not in skip: t = i / (n - 1); (_col if fine else _collite)(m, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z, h, r, mat, **kw)
    if ent: _ent(m, x0, y0, x1, y1, z + h, r * 2.5, r * 2.3, mat if mat != 'westTwist' else 'goldpale', band)
def _portico(m, x0, y0, x1, y1, z, n, h, r, back, mat='goldpale', tile='westTile', rise=.02, ent=True, **kw):
    """a covered walk: columns from one point to another with a tiled lean-to behind them (on the left hand going along)"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at(x0, y0, z, math.atan2(y1 - y0, x1 - x0)):
        for i in range(n): _collite(m, L * i / (n - 1), 0, 0, h, r, mat, **kw)
        e = r * 2.2; m.box(L / 2, 0, h, L + r * 2, r * 2.3, e, mat, k=.3); Z = h + e; o = r * 2.1
        m.face([(-r, -o, Z), (L + r, -o, Z), (L + r, back, Z + rise), (-r, back, Z + rise)], tile, k=.14); m.face([(-r, -o, Z - .006), (L + r, -o, Z - .006), (L + r, -o, Z), (-r, -o, Z)], tile, k=.14)
        for X, s in ((-r, -1), (L + r, 1)): q = [(X, r, Z - e * .5), (X, back, Z - e * .5), (X, back, Z + rise), (X, -o, Z), (X, -o, Z - .006)]; m.face(q if s > 0 else q[::-1], mat, k=.3)
def _arch(m, x, y, z, w, h, d, mat='goldpale', turn=0, bays=(.5,), tops=None, trim='westMarble', k=.4):
    """a Roman arch to walk through: bays are parts of w, tops the crown of each opening as part of h"""
    with m.at(x, y, z, turn):
        n = len(bays); tops = tops or [.7] * n; gap = (1 - sum(bays)) / (n + 1); X = -w / 2; H = []; body = h * .80
        for b, t in zip(bays, tops): X += gap * w; H.append(rarch(b * w, h * t - b * w / 2, 7, 0, X + b * w / 2)); X += b * w
        with m.at(0, -d / 2, 0): m.slab(rect(-w / 2, 0, w / 2, body), H, d, mat, k=k)
        for s in (-1, 1):
            for q in H: c = (q[0][0] + q[-1][0]) / 2; zc = q[1][1]; m.tube([(c + (p - c) * 1.12, s * (d / 2 + .001), zc + (r - zc) * 1.12) for p, r in q[1:-1]], .0045, trim, 3, k=.2)
            X = -w / 2
            for i in range(n + 1): m.box(X + gap * w / 2, s * (d / 2 + .003), 0, gap * w * .42, .008, body, trim, k=.3); X += (gap + (bays[i] if i < n else 0)) * w
        m.box(0, 0, body, w * 1.07, d * 1.3, h * .045, trim, k=.3); m.box(0, 0, body + h * .045, w * .96, d * .92, h * .12, mat, k=k); m.box(0, 0, h * .965, w * 1.02, d * 1.12, h * .035, trim, k=.3)
def _steps(m, x, y, z, w, d, h, n, mat, turn=0):
    """a flight climbing towards +y from the point x y: n solid steps"""
    with m.at(x, y, z, turn): [m.box(0, d * (i + .5) / n, 0 if i == 0 else h * i / n - .003, w, d / n + .0005, h * (i + 1) / n - (0 if i == 0 else h * i / n - .003), mat, k=.25) if i == 0 else (m.face([(-w / 2, d * i / n, h * i / n), (w / 2, d * i / n, h * i / n), (w / 2, d * i / n, h * (i + 1) / n), (-w / 2, d * i / n, h * (i + 1) / n)], mat, k=.25), m.face([(-w / 2, d * i / n, h * (i + 1) / n), (w / 2, d * i / n, h * (i + 1) / n), (w / 2, d * (i + 1) / n, h * (i + 1) / n), (-w / 2, d * (i + 1) / n, h * (i + 1) / n)], mat, k=.25), [m.face(q if s > 0 else q[::-1], mat, k=.25) for s in (-1, 1) for q in [[(s * w / 2, d * i / n, 0), (s * w / 2, d * (i + 1) / n, 0), (s * w / 2, d * (i + 1) / n, h * (i + 1) / n), (s * w / 2, d * i / n, h * (i + 1) / n)]]]) for i in range(n)]
def merlons(m, x0, x1, y, z, n, h, d, mat, stepped=False, fill=.62):
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; w = (x1 - x0) / n * fill; m.box(x, y, z, w, d, h * (.5 if stepped else 1), mat, k=.3)
        if stepped: m.box(x, y, z + h * .5, w * .5, d, h * .5, mat, k=.3)
def battlement(m, x, y, z, w, d, mat, step=.07, h=.04, t=.022):
    with m.at(x, y, z):
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): merlons(m, -a / 2, a / 2 - t, -b / 2 + t / 2, 0, max(2, round(a / step)), h, t, mat)
def _twr(m, x, y, z, w, h, mat, d=None, turn=0, stepped=False, slit=True, n=3, roof='packed', cap=True, mh=.03, k=.34):
    """a wall tower: battered body, overhanging top, battlements"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, h * .84, mat, k=k, taper=.94); W, D = w * 1.05, d * 1.05; m.box(0, 0, h * .84, W, D, h * .16, mat, roof, k=k)
        if slit:
            for i in (0, 1, 3): b = (d if i % 2 == 0 else w); q = m.at(0, 0, 0, i * pi / 2); q.__enter__(); e = -b / 2 * .985 - .001; g = w * .055; m.face([(-g, e, h * .48), (g, e, h * .48), (g, e, h * .64), (-g, e, h * .64)], DARK); q.__exit__()
        if cap:
            for i in range(4):
                a, b = (W, D) if i % 2 == 0 else (D, W)
                with m.at(0, 0, h, i * pi / 2): merlons(m, -a / 2, a / 2 - a / n * .5, -b / 2 + .009, 0, n, mh, .018, mat, stepped, .6)
def _wall(m, pts, z, h, t, mat, closed=False, step=.07, mh=.026, walk='packed', k=.42, skip=(), stepped=False):
    """a battlemented wall along points (anticlockwise, so the outside is on the right hand)"""
    P = pts + ([pts[0]] if closed else [])
    for i, ((a, b), (c, d)) in enumerate(zip(P, P[1:])):
        if i in skip: continue
        L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, z, math.atan2(d - b, c - a)): m.box(0, 0, 0, L + t * .4, t, h, mat, walk, k=k); merlons(m, -L / 2, L / 2, -t / 2 + .008, h, max(1, round(L / step)), mh, .015, mat, stepped)
def _dome(m, x, y, z, r, h, mat='limewash', seg=12, drum=0, finial=True, drummat=None):
    if drum: m.lathe(x, y, z, [(r * 1.06, 0), (r * 1.06, drum), (r, drum)], seg, drummat or mat, k=.3)
    m.lathe(x, y, z + drum, [(r * cos(a * pi / 2), h * sin(a * pi / 2)) if a < 1 else (0, h) for a in ((0, .28, .55, .8, 1) if seg > 8 else (0, .38, .74, 1))], seg, mat, k=.4)
    if finial: m.lathe(x, y, z + drum + h - .003, [(r * .09, 0), (r * .1, r * .09), (0, r * .3)], 5, 'gilt')
def _temple(m, x, y, z, w, d, h, nf=6, ns=9, mat='westMarble', tile='westTile', tymp='gilt', turn=0, podium=.06, trim=None, steps=True, r=None, full=True, doorlight=False):
    """a temple on its podium, front to -y. w d: the podium; h: column height"""
    trim = trim or mat; r = r or h * .056
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * 1.05, d * 1.04, podium * .2, trim, k=.25); m.box(0, 0, podium * .2, w, d, podium * .66, mat if mat != 'westMarble' else 'goldpale', k=.25); m.box(0, 0, podium * .86, w * 1.03, d * 1.02, podium * .14, trim, 'paving', k=.25)
        if steps: _steps(m, 0, -d / 2 * 1.02 - podium * 1.5, 0, w * .62, podium * 1.5, podium, 5, trim); [m.box(s * w * .36, -d / 2 * 1.02 - podium * .75, 0, w * .09, podium * 1.5, podium * 1.02, trim, k=.25) for s in (-1, 1)]
        a, b = w / 2 - r * 1.7, d / 2 - r * 1.7; P = podium
        for i in range(nf): X = -a + 2 * a * i / (nf - 1); _col(m, X, -b, P, h, r, mat); (_collite(m, X, b, P, h, r, mat) if full else None)
        for j in range(1, ns - 1 if full else ns):
            Y = -b + 2 * b * j / (ns - 1); [(_collite if j > 1 else _col)(m, s * a, Y, P, h, r, mat) for s in (-1, 1)]
        gap = 2 * a / (nf - 1); cw, cd = w - gap * 1.7 - r * 2, d - gap * 2.9; cy = gap * .5; m.box(0, cy, P, cw, cd, h, 'goldpale' if mat == 'westMarble' else mat, k=.22); f = cy - cd / 2
        m.box(0, f - .002, P, cw * .44, .012, h * .8, trim, k=.2); m.box(0, f - .006, P, cw * .3, .012, h * .7, DARK)
        for s in (-1, 1): m.box(s * cw * .085, f - .0095, P, cw * .13, .01, h * .69, 'cedar', k=.1)
        H = P + h; e = r * 2.4; m.box(0, 0, H, w - r * .9, d - r * .9, e * .4, trim, k=.3); m.box(0, 0, H + e * .4, w - r * 1.1, d - r * 1.1, e * .32, 'frieze', k=.12); m.box(0, 0, H + e * .72, w + r * 1.6, d + r * 1.6, e * .28, trim, k=.3)
        z0 = H + e; A, B = w / 2 + r * .9, d / 2 + r * .9; rise = w * .22; ov = .006
        for s in (-1, 1): q = [(s * A, -B + ov, z0 + .004), (s * A, B - ov, z0 + .004), (s * .0004, B - ov, z0 + rise), (s * .0004, -B + ov, z0 + rise)]; m.face(q if s > 0 else q[::-1], tile, k=.14)
        for s in (-1, 1):
            q = [(-A * .92, s * (B - .016), z0), (A * .92, s * (B - .016), z0), (0, s * (B - .016), z0 + rise * .95)]; m.face(q if s < 0 else q[::-1], tymp, k=.1)
            for g in (-1, 1): m.tube([(g * (A + .002), s * (B - .007), z0 + .004), (0, s * (B - .007), z0 + rise + .002)], r * .62, trim, 4, k=.2); m.lathe(g * A * .97, s * (B - .012), z0 + .005, [(r * .6, 0), (r * 1.1, r * 1.8), (0, r * 3.4)], 4, 'gilt')
            m.lathe(0, s * (B - .012), z0 + rise, [(r * .6, 0), (r * 1.4, r * 2.3), (0, r * 4.6)], 5, 'gilt')
        m.tube([(0, -B + .01, z0 + rise), (0, B - .01, z0 + rise)], r * .42, tile, 4, k=.1)
    return podium + h
def _ship(m, x, y, z, L, turn=0, sail='westSail', furled=False, hull='westHull', stripe='#b3163c', oars=0):
    """a round-bellied sea trader with a curled stern; bow to +x"""
    with m.at(x, y, z, turn, L):
        st = [(-.5, .03, .17, .26), (-.4, .1, .05, .19), (-.2, .15, 0, .135), (.1, .155, 0, .125), (.33, .1, .03, .155), (.5, .012, .14, .23)]; S = [[(a, -b, t), (a, -b * .72, k + (t - k) * .3), (a, 0, k), (a, b * .72, k + (t - k) * .3), (a, b, t)] for a, b, k, t in st]
        for p, q in zip(S, S[1:]):
            for j in range(4): m.face([p[j + 1], q[j + 1], q[j], p[j]][::-1] if False else [p[j], p[j + 1], q[j + 1], q[j]], stripe if False else hull, k=.25)
        for (a, b, k, t), (c, d, k2, t2) in zip(st, st[1:]): m.face([(a, -b * .9, t - .03), (c, -d * .9, t2 - .03), (c, d * .9, t2 - .03), (a, b * .9, t - .03)], 'timberpale', k=.2)
        for s in (-1, 1): m.tube([(a, s * b * 1.02, t + .004) for a, b, k, t in st], .014, stripe, 3)
        m.tube([(-.49, 0, .2), (-.54, 0, .33), (-.48, 0, .42), (-.41, 0, .4)], .018, hull, 5, r1=.008); m.box(-.36, 0, .16, .15, .16, .08, hull, 'timberpale', k=.2); m.tube([(.05, 0, .08), (.05, 0, .74)], .013, 'timber', 5, r1=.009); m.tube([(.06, -.3, .7), (.06, .3, .7)], .010, 'timber', 4)
        if furled: m.tube([(.065, -.27, .675), (.07, 0, .655), (.065, .27, .675)], .026, sail, 6, k=.2)
        else:
            g = [[(.065 + .11 * sin(pi * v) * (1 - .35 * abs(u - 1)), -.27 + .27 * u, .69 - .44 * v) for u in range(3)] for v in (0, .5, 1)]
            for j in range(2):
                for i in range(2): m.both([g[j][i], g[j][i + 1], g[j + 1][i + 1], g[j + 1][i]], sail, k=.25)
        for a, b in ((-.5, .3), (.48, .22)): m.tube([(.05, 0, .72), (a, 0, b)], .004, 'timber', 3)
        for i in range(3): m.lathe(-.14 + .1 * i + (.05 if i == 2 else 0), .05 * (-1) ** i, .1, [(.02, 0), (.03, .04), (0, .085)], 5, 'adobered')
def _smokehint(): pass
ORNAMENTS = {}

def _spline(P, n=4):
    """a smooth line through points, n steps to each stretch"""
    o = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(len(a))))
    return o + [tuple(P[-1])]
def _stream(m, P, w, z, mat='westLake', bank='westOasis', rise=.012, bw=.022, n=4, ends=True):
    """running water between low banks. P: (x, y) or (x, y, width) points"""
    Q = _spline([(p[0], p[1], p[2] if len(p) > 2 else w) for p in P], n); S = []
    for i, p in enumerate(Q):
        a, b = Q[max(i - 1, 0)], Q[min(i + 1, len(Q) - 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; h = (p[2] if len(p) > 2 else w) / 2; E = .35 if ends and i in (0, len(Q) - 1) else 1; S.append([(p[0] + nx * o, p[1] + ny * o, zz) for o, zz in ((h + bw, z * E - .002), (h + bw * .35, (z + rise) * E), (h - .002, (z + rise * .5) * E), (-h + .002, (z + rise * .5) * E), (-h - bw * .35, (z + rise) * E), (-h - bw, z * E - .002))])
    v = 0
    for a, b in zip(S, S[1:]):
        l = (Vector(a[2]) - Vector(b[2])).length; g = (Vector(a[2]) - Vector(a[3])).length; [m.face([a[j], b[j], b[j + 1], a[j + 1]], bank, k=.3) for j in (0, 1, 3, 4)]; m.face([a[2], b[2], b[3], a[3]], mat, uv=[(0, v), (0, v + l / .5), (g / .5, v + l / .5), (g / .5, v)]); v += l / .5
    if ends: m.face(S[0], bank, k=.3); m.face(S[-1][::-1], bank, k=.3)
    return [(p[0], p[1]) for p in Q]
def _near(x, y, P): return min(math.hypot(x - a, y - b) for a, b in P)
def _scatter(n, ok, gap, seed, rx=1, ry=1):
    """n places where ok(x, y), none nearer to another than gap"""
    o = []; i = 0
    while len(o) < n and i < n * 60:
        x, y = (rnd(i, seed) * 2 - 1) * rx, (rnd(i, seed + 1) * 2 - 1) * ry; i += 1
        if ok(x, y) and all((x - a) ** 2 + (y - b) ** 2 > gap * gap for a, b in o): o.append((x, y))
    return o
def _khan(m, x, y, z, w, d, h, f='westF_lime', inner='westArcade', turn=0, floor='westPave', fountain=True, portal='banded'):
    """an inn for caravans: a tall gate, and two storeys of arches round a yard"""
    with m.at(x, y, z, turn):
        t = min(w, d) * .185; a, b = w - 2 * t, d - 2 * t; _fronts(m, w, d, 0, h, f, 3); _open(m, w, d, 0, h, f, 3); o = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; q = [(-a / 2, -b / 2), (a / 2, -b / 2), (a / 2, b / 2), (-a / 2, b / 2)]; m.face([(*c, .004) for c in q], floor, k=.2)
        for i in range(4):
            j = (i + 1) % 4; n = max(2, round((a if i % 2 == 0 else b) / .055)); m.face([(*q[j], .004), (*q[i], .004), (*q[i], h), (*q[j], h)], inner, uv=[(n / 8, 0), (0, 0), (0, 1), (n / 8, 1)]); m.face([(*o[i], h), (*o[j], h), (*q[j], h), (*q[i], h)], 'limewash', k=.3)
            L = w if i % 2 == 0 else d
            with m.at(0, 0, h, i * pi / 2): D = (d if i % 2 == 0 else w) / 2; m.box(0, -D + .005, 0, L, .01, .014, _plain(f), k=.3)
        m.box(0, -d / 2 - .004, 0, w * .26, .034, h * 1.28, portal, k=.16); m.slab(rect(-w * .11, 0, w * .11, h * 1.16), [rarch(w * .13, h * .5, 6)], .014, 'westMarble', k=.2, back=DARK, edge=False) if False else None
        g = w * .075; A = rarch(g * 2, h * .62, 6); m.face([(p, -d / 2 - .0225, r) for p, r in A[::-1]], DARK); m.tube([(p * 1.12, -d / 2 - .022, r * 1.02) for p, r in A[1:-1]], .005, 'westMarble', 3); m.box(0, -d / 2 - .006, h * 1.28, w * .29, .042, .012, 'limestone', k=.2)
        if fountain: m.lathe(0, 0, .004, [(.03, 0), (.03, .016), (.022, .016)], 8, 'westMarble', k=.1); m.lathe(0, 0, .0195, [(.0225, 0), (0, 0)], 8, 'spring', k=.2); m.lathe(0, 0, .018, [(.005, 0), (.003, .018), (.011, .024), (0, .026)], 6, 'westMarble', k=.1)
def _vault(m, x0, y0, x1, y1, z, w, h, mat='limewash', wall='westF_lime', n=5, r=5, domes=0, dr=None, seed=0):
    """a covered street: barrel roof on walls, with little domes along it that let in the light"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)):
        _fronts(m, L, w, 0, h, wall, seed); _open(m, L, w, 0, h * .999, wall, seed, bay=.075); P = [(-w / 2 * cos(pi * i / r) * .96, h + w * .3 * sin(pi * i / r)) for i in range(r + 1)]
        for i in range(r): a, b = P[i], P[i + 1]; m.face([(-L / 2, a[0], a[1]), (L / 2, a[0], a[1]), (L / 2, b[0], b[1]), (-L / 2, b[0], b[1])], mat, k=.3)
        for s in (-1, 1): q = [(s * L / 2, a, b) for a, b in P]; m.face(q if s > 0 else q[::-1], mat, k=.3); m.face([(-L / 2, -w / 2 * s, h), (L / 2, -w / 2 * s, h), (L / 2, -w / 2 * s * .96, h + .0005), (-L / 2, -w / 2 * s * .96, h + .0005)][::s], mat)
        for i in range(domes): _dome(m, -L / 2 + L * (i + .5) / domes, 0, h + w * .3 - .012, dr or w * .4, (dr or w * .4) * .8, mat, 8, .018, False)

def emesa():
    """Emesa (Homs): the sun temple on its high mound, a colonnaded market street below, gardens watered from the lake dam in the west"""
    m = Model('emesa'); m.smooth = 80; _land(m, _ring(1.03, .86, 44, .74, .05, 3), .03, 'westSteppe', seed=3); G = .03
    # the mound: earth and turf, belted with stone
    cx, cy = .13, .215; H = .33
    def rim(rx, ry, z, s, w=.02): return [(x, y, z) for x, y in _ring(rx, ry, 40, .86, w, s, cx, cy)]
    _loft(m, [rim(.62, .50, G - .004, 4), rim(.585, .47, G + .07, 5), rim(.525, .415, G + .16, 6)], 'westTurf', .5)
    _loft(m, [rim(.525, .415, G + .16, 6, .02), rim(.515, .405, G + .205, 6), rim(.50, .39, G + .205, 6)], 'goldworn', .4)
    _loft(m, [rim(.50, .39, G + .205, 6), rim(.46, .355, G + .27, 7), rim(.425, .325, G + H, 8, .01)], 'westTurf', .5, cap='paving', capk=.4); T = G + H
    # its great stair in two flights
    for z0, z1, y0, y1, y2, w in ((G, G + .205, -.385, -.235, -.15, .21), (G + .204, T, -.245, -.135, -.09, .17)):
        _steps(m, cx, y0, z0, w, y1 - y0, z1 - z0, 9, 'goldpale'); m.face([(cx - w / 2, y1, z1 - .0005), (cx + w / 2, y1, z1 - .0005), (cx + w / 2, y2, z1 - .0005), (cx - w / 2, y2, z1 - .0005)], 'paving', k=.3)
        for s in (-1, 1):
            X = cx + s * (w / 2 + .012); t = .0115; c = .028; S = [(y0 - .016, z0), (y2, z0), (y2, z1 + c), (y1, z1 + c), (y0 - .016, z0 + c)]
            m.face([(X + t, a, b) for a, b in S], 'gold', k=.25); m.face([(X - t, a, b) for a, b in S[::-1]], 'gold', k=.25)
            for i, j in ((4, 3), (3, 2), (0, 4)): m.face([(X - t, *S[i]), (X + t, *S[i]), (X + t, *S[j]), (X - t, *S[j])], 'goldpale', k=.25)
            m.box(X, y0 - .016, z0, .034, .03, c + .03, 'goldpale', k=.2, bev=.005)
    # the precinct and the temple of the sun
    px, py = .345, .25; c0, c1 = cx, cy + .01
    for s in (-1, 1): m.box(c0 + s * px, c1, T - .07, .03, py * 2, .145, 'gold', 'goldpale', k=.3); _row(m, c0 + s * (px - .05), c1 - py + .09, c0 + s * (px - .05), c1 + py - .03, T, 6, .085, .0066, ent=False); m.face([(c0 + s * (px - .062), c1 - py + .075, T + .086), (c0 + s * (px + .015), c1 - py + .075, T + .106), (c0 + s * (px + .015), c1 + py, T + .106), (c0 + s * (px - .062), c1 + py, T + .086)][::s], 'westTile', k=.14); m.face([(c0 + s * (px - .062), c1 - py + .075, T + .08), (c0 + s * (px - .062), c1 - py + .075, T + .0865), (c0 + s * (px - .062), c1 + py, T + .0865), (c0 + s * (px - .062), c1 + py, T + .08)][::s], 'westMarble', k=.2)
    m.box(c0, c1 + py, T - .07, px * 2, .03, .175, 'gold', 'goldpale', k=.3)
    for s in (-1, 1): m.box(c0 + s * (px / 2 + .07), c1 - py, T - .07, px - .13, .026, .12, 'gold', 'goldpale', k=.3); _twr(m, c0 + s * .115, c1 - py, T - .01, .06, .14, 'goldpale', slit=False, n=2, mh=.022)
    _temple(m, c0, c1 + .055, T, .33, .40, .185, 6, 7, 'westMarble', 'westGiltTile', 'gilt', podium=.055, r=.0112)
    m.lathe(c0, c1 + .055 - .2 - .0165, T + .055 + .185 + .032, [(.026, 0), (.026, .005), (0, .005)], 12, 'gilt') if False else None
    # the sun disc in the pediment
    with m.at(c0, c1 + .055 - .2 - .0035, T + .055 + .185 + .058, 0, 1, pi / 2): m.lathe(0, 0, 0, [(.021, 0), (.018, .006), (0, .008)], 12, '#fff0b0'); [m.box(cos(i * pi / 5) * .029, sin(i * pi / 5) * .029, 0, .012, .004, .004, '#fff0b0', turn=i * pi / 5) for i in range(10)]
    # the great altar with its fire, and worshippers
    with m.at(c0, c1 - .215, T): m.box(0, 0, 0, .10, .055, .012, 'goldpale', k=.2); m.box(0, 0, .012, .08, .042, .042, 'goldpale', k=.2); m.box(0, 0, .054, .092, .052, .008, 'westMarble', k=.2); [m.box(a * .04, b * .02, .062, .012, .012, .012, 'westMarble', taper=.3) for a in (-1, 1) for b in (-1, 1)]; m.lathe(0, 0, .061, [(.018, 0), (.013, .014), (0, .034)], 6, '#ff9c2a')
    _crowd(m, [(c0 - .10, c1 - .2), (c0 + .1, c1 - .215), (c0 + .125, c1 - .18), (c0 - .15, c1 - .16), (c0 - .27, c1 - .1), (c0 + .28, c1 - .02)], T, .05, 2)
    # houses climbing the foot of the mound
    F = ['westF_cream', 'westF_honey', 'westF_rose', 'westF_cream', 'westF_ochre']
    for i in range(19):
        a = pi * (.93 + 1.14 * i / 18); 
        if abs(a - 1.5 * pi) < .2: continue
        x, y = cx + cos(a) * .605, cy + sin(a) * .485; _house(m, x, y, G + .035, .105 + .02 * rnd(i, 3), .085, .085 + .05 * rnd(i, 4), F[i % 5], a + pi / 2, i + 60, 'tile' if rnd(i, 9) > .62 else 'flat', sink=.06)
    # the lower city, and the market street between its porticoes
    sy = -.45; m.box(.16, sy, G - .004, 1.56, .12, .008, 'westPave', k=.24)
    for x0, x1, n in ((-.545, .005, 7), (.255, .88, 8)):
        _portico(m, x0, sy + .06, x1, sy + .06, G, n, .082, .0068, .032); _portico(m, x1, sy - .06, x0, sy - .06, G, n, .082, .0068, .032)
    for i, (x, w) in enumerate(((-.415, .28), (-.125, .24), (.40, .25), (.70, .29))): _block(m, x, sy + .148, w, .11, G, .135, F, 11 + i, lot=.1, tiles=.2, courts=0, awn=None)
    for i, (x, w, y, d) in enumerate(((-.36, .36, -.655, .2), (.02, .26, -.66, .21), (.36, .3, -.655, .2), (.69, .24, -.635, .17))): _block(m, x, y, w, d, G, .12, F, 31 + i, lot=.115, tiles=.24, courts=.2)
    for i, (x, y, w, d, t) in enumerate(((.86, -.16, .17, .26, 0), (.87, .14, .18, .24, 0), (.80, .42, .2, .2, .3), (-.60, .02, .16, .26, 0))): _block(m, x, y, w, d, G, .12, F, 51 + i, t, lot=.11, tiles=.35, courts=.2)
    _arch(m, .955, sy, G, .15, .18, .05, 'gold', pi / 2)
    _crowd(m, [(-.48 + 1.3 * rnd(i, 5), sy + (rnd(i, 6) - .5) * .085) for i in range(10)], G + .004, .055, 7); _camel(m, .05, sy + .016, G + .004, 0, .62, 'silkred'); _camel(m, .31, sy - .012, G + .004, 0, .62, 'silkpurple')
    _canopy(m, .06, sy - .04, G, .07, .045, .06, 'westStripeO'); _canopy(m, .185, sy + .05, G, .07, .045, .06, 'westStripeR')
    # the lake, its dam with stepped buttresses, sluices and the garden canals
    lake = _ring(.112, .44, 20, .8, .06, 5, -.915, .0); m.water(lake, G + .030, 'westLake')
    _loft(m, [[(x, y, .002) for x, y in _ring(.13, .475, 20, .8, .06, 5, -.915, .0)], [(x, y, G + .036) for x, y in _ring(.12, .455, 20, .8, .06, 5, -.915, .0)], [(x, y, G + .028) for x, y in _ring(.105, .43, 20, .8, .06, 5, -.915, .0)]], 'westTurf', .4)
    m.box(-.79, -.03, G, .05, .80, .085, 'goldworn', 'paving', k=.28, taper=1.0); m.box(-.752, -.03, G, .03, .80, .045, 'goldworn', 'goldpale', k=.28)
    for i in range(7): y = -.37 + .115 * i; m.box(-.748, y, G, .05, .04, .07, 'goldbig', 'goldpale', k=.26)
    for y in (-.255, .0): m.box(-.735, y - .058, G + .004, .035, .03, .036, DARK); m.box(-.722, y - .058, G + .004, .03, .024, .030, 'foam', k=.3, taper=.8)
    for x0, y0, w, d in ((-.60, -.313, .22, .022), (-.685, -.45, .022, .29), (-.60, -.058, .2, .02)): m.box(x0, y0, G - .002, w + .016, d + .016, .008, 'goldworn', k=.2); m.box(x0, y0, G, w, d, .0085, 'westLake', k=.4)
    for i, (x, y, w, d, mt) in enumerate(((-.595, -.385, .13, .1, 'greenfield'), (-.60, -.205, .15, .16, 'vine'), (-.60, .22, .17, .1, 'barley'))): _plot(m, x, y, w, d, G, mt, 'earth', 3, i)
    _plot(m, -.655, -.62, .15, .2, G, 'greenfield', 'earth', 4, 8); _plot(m, -.60, .36, .2, .12, G, 'greenfield', 'earth', 5, 9); _plot(m, -.40, .52, .22, .14, G, 'barley', 'earth', 4, 10)
    for i, (x, y) in enumerate(((-.50, -.36), (-.51, -.44), (-.69, -.15), (-.70, .09), (-.70, .2), (-.48, .27), (-.47, .17), (-.72, -.7), (.93, .29), (-.72, .37), (-.56, -.73), (-.2, -.79))): _tree(m, x, y, G, .10 + .035 * rnd(i, 3), ('westLeafA', 'olive', 'westLeafB')[i % 3], i, 2 if i % 4 == 0 else 1)
    for i in range(8): a = pi * (.98 + 1.04 * i / 7) + .1 * rnd(i, 5); _blob(m, cx + cos(a) * .452, cy + sin(a) * .348, G + .262, .02 + .014 * rnd(i, 7), .032, ('olive', 'dry', 'westLeafB')[i % 3], i, 5) if abs(a - 1.5 * pi) > .33 else None
    for i in range(2): _camel(m, .66 - .22 * i, -.815 + .012 * (i % 2), G - .004, .06, .66, ('silkred', 'silkgold', 'silkpurple')[i], rider=3 if i == 0 else None)
    for i, (x, y) in enumerate(((cx - .395, cy + .1), (cx + .395, cy + .1), (cx - .385, cy - .1), (cx + .385, cy - .1), (-.69, .28), (.52, -.27), (-.27, -.26))): _cypress(m, x, y, T - .02 if i < 4 else G, .15 if i < 4 else .19, i)
    for i, (x, y) in enumerate(((-.68, -.02), (-.158, -.60), (.845, -.345))): _palm(m, x, y, G, .2 + .03 * (i % 3), i)
    _crowd(m, [(-.79, -.1), (-.79, .13), (-.67, -.28), (-.52, -.16)], G + .085, .055, 3) if False else [_folk(m, -.79, y, G + .085, i, .055) for i, y in enumerate((-.14, .16))]
    return m, 1536

def beroea():
    """Beroea (Aleppo): the stone-faced citadel mound with its bridge and gate tower over a pale town of khans and covered markets"""
    m = Model('beroea'); m.smooth = 80; _land(m, _ring(1.03, .90, 44, .8, .05, 11), .03, 'westSteppe', seed=5); G = .03; cx, cy = .03, .235; H = .44; T = G + H
    el = lambda rx, ry, z, n=40: [(x, y, z) for x, y in _ring(rx, ry, n, .96, 0, 0, cx, cy)]
    m.box(0, -.2, G - .006, 1.66, 1.22, .008, 'westPave', k=.34)
    _loft(m, [el(.80, .665, G), el(.80, .665, G + .026), el(.775, .64, G + .026), el(.775, .64, G + .003)], 'greylime', .3); _loft(m, [el(.776, .641, G + .008), el(.68, .545, G + .008)], 'westRiver', .6)
    _loft(m, [el(.705, .565, G), el(.685, .548, G + .03), el(.555, .418, G + .235), el(.435, .298, T)], 'westGlacis', .62, cap='westDust')
    # ring wall and towers
    W = [(x, y) for x, y in _ring(.418, .284, 24, .96, 0, 0, cx, cy, pi / 24)]; gate = [i for i in range(24) if abs(W[i][0] - cx) < .12 and W[i][1] < cy]
    _wall(m, W, T - .03, .10, .024, 'limestone', True, .062, .022, k=.5, skip=[i for i in range(24) if W[i][1] < cy and W[(i + 1) % 24][1] < cy and abs((W[i][0] + W[(i + 1) % 24][0]) / 2 - cx) < .1])
    for i in range(0, 24, 2):
        x, y = W[i]; a = math.atan2((y - cy) / .284 ** 2, (x - cx) / .418 ** 2)
        if abs(x - cx) < .13 and y < cy: continue
        _twr(m, x + cos(a) * .012, y + sin(a) * .012, T - .07, .074, .20 if i % 4 else .225, 'limestone', .066, a + pi / 2, n=2, mh=.022, roof='westPave', k=.5)
    for s, hh in ((-1, .30), (1, .26)): X = cx + s * .40; Y = cy - .345; _twr(m, X, Y, G + .05, .10, hh, 'greylime', .09, s * .5, n=3, mh=.022, roof='westPave', k=.5)   # the two outworks on the slope
    # the gate block and the throne hall over it
    gx, gy = cx, -.03; gw, gd = .25, .17; z0 = G + .18; zt = T + .17
    m.box(gx, gy, z0, gw, gd, zt - z0, 'limestone', 'westPave', k=.5, taper=.985)
    for s in (-1, 1): m.box(gx + s * gw * .36, gy - gd / 2 - .006, z0 - .02, gw * .29, .05, zt - z0 + .015, 'limestone', k=.5)
    for z1, hh, mt in ((T + .02, .018, '#4d474e'), (T + .056, .010, '#4d474e'), (T + .078, .010, '#4d474e')): [m.box(gx + s * gw * .36, gy - gd / 2 - .009, z1, gw * .294, .048, hh, mt) for s in (-1, 1)]
    yf = gy - gd / 2 - .0015; A = [(p, r) for p, r in rarch(.062, .085, 8)]; m.face([(gx + p, yf, G + .33 + r) for p, r in A[::-1]], DARK); m.tube([(gx + p * 1.14, yf - .002, G + .33 + r * 1.03) for p, r in A[1:-1]], .006, 'banded', 4, k=.05); m.box(gx, yf - .006, T + .035, gw * .42, .02, .05, 'banded', k=.13); m.box(gx, yf - .008, T + .09, gw * .42, .024, .016, 'westMarble', k=.2)
    for s in (-1, 1):
        for q in (-1, 1): X = gx + s * gw * .36 + q * .019; m.box(X, gy - gd / 2 - .0335, T + .098, .020, .006, .034, 'westMarble'); m.box(X, gy - gd / 2 - .0365, T + .101, .012, .006, .026, '#2b3f57')
        m.box(gx + s * gw * .36, gy - gd / 2 - .038, T - .02, .03, .022, .026, 'limestone', k=.1); m.box(gx + s * gw * .36, gy - gd / 2 - .034, T - .10, .010, .006, .045, DARK)
    for q in (-1, 0, 1): m.box(gx + q * .026, yf - .006, T + .112, .016, .02, .03, '#2b3f57')
    m.box(gx, gy - .004, zt, gw * 1.03, gd * 1.10, .012, 'westMarble', k=.3); battlement(m, gx, gy - .004, zt + .012, gw * 1.03, gd * 1.10, 'limestone', .05, .024, .016)
    with m.at(gx, gy + .01, zt + .012): m.box(0, 0, 0, .13, .09, .035, 'banded', 'limewash', k=.14); _dome(m, 0, 0, .034, .038, .034, 'limewash', 12, .014)
    # the bridge, climbing on its arches
    yb0, yb1 = -.455, gy - gd / 2 - .02; zb0, zb1 = G + .125, G + .335; wb = .088; L = yb1 - yb0; zl = lambda t: zb0 + (zb1 - zb0) * t; n = 6; holes = []
    for i in range(n): c = (i + .5) / n; r = L / n * .36; top = zl(c) - G - .034; holes.append([(L * c - r, 0)] + [(L * c - r * cos(pi * j / 6), top - r * .9 + r * .9 * sin(pi * j / 6) - .012) for j in range(7)] + [(L * c + r, 0)])
    with m.at(cx - wb / 2, yb0, G, pi / 2):
        m.slab([(0, 0), (L, 0), (L, zb1 - G), (0, zb0 - G)], holes, -wb, 'limestone', k=.26) if False else None
    with m.at(cx + wb / 2, yb0, G, pi / 2): m.slab([(0, 0), (L, 0), (L, zb1 - G), (0, zb0 - G)], holes, wb, 'limestone', k=.5, jamb='greylime')
    for s in (-1, 1):
        X = cx + s * (wb / 2 - .005); t = .0055; S = [(yb0, zb0 - .002), (yb1, zb1 - .002), (yb1, zb1 + .022), (yb0, zb0 + .022)]; m.face([(X + t, a, b) for a, b in S], 'westMarble', k=.2); m.face([(X - t, a, b) for a, b in S[::-1]], 'westMarble', k=.2); m.face([(X - t, *S[3]), (X + t, *S[3]), (X + t, *S[2]), (X - t, *S[2])], 'westMarble', k=.2)
    for i in range(11): t = (i + .5) / 11; m.box(cx, yb0 + L * t, zl(t) - .006, wb - .022, .010, .012, 'westMarble', k=.2)
    # the lower gate, with its steps
    m.box(cx, yb0 - .035, G, .15, .10, .245, 'limestone', 'westPave', k=.5, taper=.97); m.box(cx, yb0 - .035, G + .17, .155, .105, .014, '#4d474e'); m.box(cx, yb0 - .035, G + .195, .154, .104, .009, '#4d474e'); battlement(m, cx, yb0 - .035, G + .245, .156, .106, 'limestone', .05, .024, .015)
    A = rarch(.05, .10, 6); m.face([(cx + p, yb0 - .0865, G + .004 + r) for p, r in A[::-1]], DARK); m.tube([(cx + p * 1.18, yb0 - .087, G + .004 + r * 1.03) for p, r in A[1:-1]], .0055, 'westMarble', 4); m.box(cx, yb0 - .086, G + .128, .09, .008, .026, 'banded', k=.1)
    _steps(m, cx, yb0 - .15, G, .11, .06, .022, 3, 'westMarble')
    # the little town on top
    F = ['westF_lime', 'westF_grey', 'westF_band', 'westF_cream']; kw = dict(floor='limewash', rugs=('westRugA', 'westRugB', 'westRugC'))
    _khan(m, cx - .17, cy + .03, T, .22, .20, .085, 'westF_band', turn=0); _house(m, cx + .05, cy + .17, T, .16, .09, .09, 'westF_lime', 0, 4, 'flat', **kw); _vault(m, cx + .13, cy - .02, cx + .30, cy - .02, T, .085, .055, domes=3, n=3); _house(m, cx + .24, cy + .11, T, .12, .10, .075, 'westF_grey', .2, 9, 'flat', **kw); _house(m, cx - .24, cy - .14, T, .11, .08, .06, 'westF_cream', -.25, 7, 'flat', **kw)
    for i, (x, y) in enumerate(((-.03, .07), (.01, .03), (-.02, -.05), (.33, .05), (-.33, .05), (.12, -.13), (-.09, -.13))): (_cypress if i % 2 == 0 else _tree)(m, cx + x, cy + y, T, .15 if i % 2 == 0 else .085, seed=i)
    _crowd(m, [(cx + .03, cy - .10), (cx - .03, cy - .03), (cx + .07, cy - .07)], T, .05, 5)
    # the town: covered markets on the left, a great khan on the right
    for i, (y, x0, x1) in enumerate(((-.535, -.86, -.20), (-.70, -.80, -.16))): _vault(m, x0, y, x1, y, G, .082, .085 + .008 * i, domes=8, seed=i, n=7)
    _vault(m, -.50, -.655, -.50, -.58, G, .07, .08, seed=4); _dome(m, -.50, -.617, G + .085, .052, .046, 'limewash', 12, .024)
    _khan(m, .48, -.60, G, .36, .29, .12); [_camel(m, .48 + a, -.60 + b, G + .004, t, .62, l) for a, b, t, l in ((-.06, -.03, .4, 'silkred'), (.06, .03, 2.6, 'silkgold'))]
    _khan(m, -.84, -.20, G, .22, .26, .12, 'westF_grey', turn=0)
    for i, (x, y, w, d, t) in enumerate(((-.53, -.43, .3, .10, 0), (.82, -.50, .2, .22, 0), (.83, -.22, .2, .22, 0), (.47, -.395, .32, .08, .0), (-.305, -.82, .41, .1, 0), (.215, -.80, .17, .13, 0), (.52, -.82, .34, .1, 0), (-.69, -.82, .2, .09, 0), (.90, .06, .16, .22, 0), (-.90, .10, .15, .24, 0), (.215, -.62, .12, .16, 0), (.84, -.73, .18, .12, 0))): _block(m, x, y, w, d, G, .115, F, 71 + i, t, lot=.112, tiles=0, courts=.2, tile='westTilePale', floor='limewash', rugs=('westRugA', 'westRugB', 'westRugC'))
    for i, (x, y) in enumerate(((-.80, .40), (-.66, .58), (-.45, .76), (.52, .75), (.72, .58), (.84, .36), (-.95, -.40), (-.93, -.50), (.31, -.44), (.66, -.40), (-.10, -.52), (.96, -.36), (-.94, -.66), (.68, -.44), (.97, -.60), (-.52, -.88))): _tree(m, x, y, G, .11 + .04 * rnd(i, 3), ('westLeafA', 'olive', 'westLeafB', 'pomegranate')[i % 4], i, 2 if i % 5 == 0 else 1)
    for i, x in enumerate((-.055, .115)): _cypress(m, cx + x - .03, -.57, G, .19, i)
    _crowd(m, [(-.07 + .2 * rnd(i, 5), -.63 - .24 * rnd(i, 6)) for i in range(12)] + [(-.35, -.475), (-.62, -.48), (-.3, -.62), (-.66, -.62), (.47, -.77), (.3, -.77), (.62, -.765)], G + .002, .055, 4); _camel(m, .03, -.70, G, 1.5, .62, 'silkpurple', rider=2); _camel(m, .09, -.76, G, 1.5, .62, 'silkblue')
    for x, y, c in ((-.06, -.60, 'westStripeR'), (.10, -.64, 'westStripeO'), (-.07, -.72, 'westStripeT')): _canopy(m, x, y, G, .06, .045, .06, c)
    return m, 1536

def damascus():
    """Damascus: a walled garden city. The Barada splits into channels among orchards; inside, Straight Street between its columns, the court of the great temple, and houses round green yards"""
    m = Model('damascus'); m.smooth = 80; _land(m, _ring(1.03, .90, 44, .78, .05, 21), .028, 'westOasis', seed=9, k=.8); G = .028
    # water
    S = [_stream(m, P, w, G, 'westBarada', 'westOasis', n=3, bw=.016, rise=.009) for P, w in (
        ([(-.975, .30, .075), (-.86, .42, .075), (-.60, .565), (-.1, .60), (.45, .575), (.82, .50), (.975, .38)], .062),
        ([(-.95, .25), (-.90, .12), (-.845, -.12), (-.80, -.42), (-.58, -.565), (-.15, -.585), (.35, -.575), (.72, -.50), (.86, -.28), (.965, -.16)], .042),
        ([(-.875, .02), (-.935, -.24), (-.90, -.52), (-.62, -.735), (-.1, -.765), (.42, -.755), (.80, -.64), (.955, -.42)], .034))]
    wet = [p for s in S for p in s]
    # the walled city
    C = [(x, y + .005) for x, y in _ring(.70, .455, 20, .5, 0, 0, 0, 0, pi / 20)]; m.prism([(x * .99, y * .99) for x, y in C], G - .006, .011, 'westPave', 'westPave', k=.34)
    inside = lambda x, y, g=.0: abs(x / (.70 + g)) ** 3.4 + abs(y / (.455 + g)) ** 3.4 < 1
    gates = [i for i in range(20) if (abs((C[i][1] + C[(i + 1) % 20][1]) / 2 + .09) < .06 and abs(C[i][0]) > .6) or (C[i][1] < 0 and C[(i + 1) % 20][1] < 0 and C[i][0] * C[(i + 1) % 20][0] < 0)]
    _wall(m, C, G, .085, .024, 'limestone', True, .1, .018, k=.45, skip=gates)
    for i in range(0, 20, 1):
        if i % 2 == 0: a = math.atan2(C[i][1] / .2, C[i][0] / .49); _twr(m, C[i][0], C[i][1], G, .066, .125, 'limestone', turn=math.atan2(C[(i + 1) % 20][1] - C[i - 1][1], C[(i + 1) % 20][0] - C[i - 1][0]), n=3, mh=.018, k=.45, roof='westPave')
    # Straight Street from gate to gate
    sy = -.115; m.box(0, sy, G, 1.36, .115, .009, 'paving', k=.3)
    for x0, x1, n in ((-.63, .03, 7), (.15, .63, 5)): _portico(m, x0, sy + .058, x1, sy + .058, G + .004, n, .072, .0062, .03, 'goldpale', 'westTilePale'); _portico(m, x1, sy - .058, x0, sy - .058, G + .004, n, .072, .0062, .03, 'goldpale', 'westTilePale')
    _arch(m, .09, sy, G + .005, .15, .165, .06, 'goldpale', pi / 2, (.56,), [.70]); _arch(m, .70, sy, G, .22, .15, .06, 'goldpale', pi / 2, (.18, .30, .18), [.45, .72, .45]); _arch(m, -.70, sy, G, .18, .15, .06, 'goldpale', pi / 2, (.42,), [.72])
    with m.at(0, -.452, 0): _arch(m, 0, 0, G, .13, .14, .05, 'goldpale', 0, (.44,), [.72])
    _crowd(m, [(-.55 + 1.1 * rnd(i, 5), sy + (rnd(i, 6) - .5) * .08) for i in range(9)], G + .009, .052, 7); _camel(m, -.22, sy + .005, G + .009, 0, .55, 'silkred'); _camel(m, .33, sy - .01, G + .009, pi, .55, 'silkblue')
    # the great temple in its court
    tx0, ty, tw, td = -.07, .205, .56, .36; m.box(tx0, ty, G, tw, td, .03, 'goldpale', 'paving', k=.3); Z = G + .03
    for s in (-1, 1):
        m.box(tx0 + s * tw / 2, ty, Z, .016, td, .085, "goldpale", k=.3); x = tx0 + s * (tw / 2 - .05)
        y0, y1 = ty - td / 2 + .03, ty + td / 2 - .02
        if s > 0: _portico(m, x, y1, x, y0, Z, 6, .068, .0058, .045, 'westMarble', 'westTilePale')
        else: _portico(m, x, y0, x, y1, Z, 6, .068, .0058, .045, 'westMarble', 'westTilePale')
        m.box(tx0 + s * (tw / 4 + .03), ty - td / 2, Z, tw / 2 - .075, .016, .05, 'goldpale', k=.3)
        for t in (-1, 1): _twr(m, tx0 + s * tw / 2, ty + t * td / 2, G, .066, .20, 'goldpale', n=2, mh=.022, k=.34)
    m.box(tx0, ty + td / 2, Z, tw, .016, .10, 'goldpale', k=.3); _arch(m, tx0, ty - td / 2, Z, .13, .125, .03, 'westMarble', 0, (.46,), [.70]); _steps(m, tx0, ty - td / 2 - .055, G + .004, .12, .04, .026, 3, 'westMarble')
    _temple(m, tx0, ty + .045, Z, .19, .225, .115, 6, 7, 'westMarble', 'westTilePale', 'plasterred', podium=.032, r=.0075, full=False)
    with m.at(tx0 - .125, ty - .09, Z): m.lathe(0, 0, 0, [(.03, 0), (.03, .012), (.023, .012)], 8, 'westMarble'); m.lathe(0, 0, .0118, [(.0235, 0), (0, 0)], 8, 'spring', k=.2)
    with m.at(tx0 + .125, ty - .09, Z): m.box(0, 0, 0, .045, .035, .035, 'goldpale', k=.2); m.box(0, 0, .035, .05, .04, .006, 'westMarble'); m.lathe(0, 0, .041, [(.011, 0), (.008, .008), (0, .02)], 5, '#ff9c2a')
    _crowd(m, [(tx0 - .06, ty - .12), (tx0 + .08, ty - .135), (tx0 + .16, ty - .05), (tx0 - .17, ty - .02)], Z, .05, 3)
    # streets of court houses
    F = ['westF_white', 'westF_cream', 'westF_honey', 'westF_cream', 'westF_rose', 'westF_band']; B = dict(lot=.125, tiles=.18, courts=.5, tile='westTilePale', awn=None)
    for i, (x, y, w, d) in enumerate(((-.50, -.29, .25, .20), (-.205, -.295, .27, .215), (.20, -.295, .27, .215), (.50, -.29, .25, .20), (-.52, .045, .24, .15), (-.515, .24, .24, .17), (.36, .05, .23, .16), (.365, .255, .23, .18), (.575, .05, .14, .15), (.565, .23, .12, .15))): _block(m, x, y, w, d, G, .105, F, 101 + i, **B)
    for i, (x, y) in enumerate(((-.355, .02), (-.04, -.25), (-.045, -.37), (.04, -.32), (.24, .36), (-.36, .36), (.64, -.2), (-.64, -.2), (-.355, -.25), (.355, -.33))): (_palm(m, x, y, G, .17, i) if i in (0, 9) else _tree(m, x, y, G, .11, 'westLeafB', i))
    # orchards, poplars along the water, garden plots
    ok = lambda x, y: abs(x / .965) ** 2.7 + abs(y / .875) ** 2.7 < 1 and not inside(x, y, .075) and _near(x, y, wet) > .047 and not (abs(x) < .05 and y < -.4) and not (abs(y - sy) < .045)
    plots = [(-.34, -.67, .22, .085, 'greenfield'), (.20, -.665, .2, .08, 'barley'), (.585, -.625, .14, .07, 'vine'), (-.69, -.60, .1, .08, 'barley'), (.42, .72, .3, .09, 'barley'), (.90, .12, .11, .2, 'vine')]
    for i, (x, y, w, d, c) in enumerate(plots): _plot(m, x, y, w, d, G, c, 'earth', max(3, round(w / .05)), i)
    free = lambda x, y: ok(x, y) and all(abs(x - a) > w / 2 + .022 or abs(y - b) > d / 2 + .022 for a, b, w, d, _ in plots)
    for i, (x, y) in enumerate(_scatter(60, free, .084, 4)): _tree(m, x, y, G, .085 + .04 * rnd(i, 3), ('westLeafA', 'westApricot', 'westLeafB', 'westLeafA', 'pomegranate', 'westLeafC')[i % 6], i, seg=6)
    k = 0
    for j, s in enumerate(S):
        for i, ((x0, y0), (x1, y1)) in enumerate(zip(s, s[1:])):
            L = math.hypot(x1 - x0, y1 - y0); q = (1 if (i // 3) % 2 else -1) * (.050 if j == 0 else .036); x, y = (x0 + x1) / 2 + (y1 - y0) / L * q, (y0 + y1) / 2 - (x1 - x0) / L * q
            if (i + j) % 3 != 2 and i % 5 < 3 and not inside(x, y, .045) and abs(x) < .95 and abs(x) > .06 and abs(y - sy) > .04: _poplar(m, x, y, G, .17 + .07 * rnd(i, j), i + j * 9); k += 1
    # roads and little bridges out of the gates
    for x, y, w, d, t in ((0, -.66, .05, .36, 0),): m.box(x, y, G - .004, w, d, .007, 'packed', k=.3)
    for y in (-.584, -.764): m.prism([(-.036, y - .05), (.036, y - .05), (.036, y + .05), (-.036, y + .05)], G + .004, .016, 'goldpale', 'paving', k=.2); [m.box(s * .034, y, G + .004, .008, .104, .028, 'goldpale', k=.2) for s in (-1, 1)]
    _camel(m, .0, -.67, G + .003, pi / 2, .6, 'silkgold', rider=0); _folk(m, .012, -.56, G + .02, 2); _quadruped(m, -.005, -.84, G + .003, pi / 2, .8, '#8b7d70', load='wool'); [_folk(m, x, y, G + .008, i, .052) for i, (x, y) in enumerate(((-.30, -.675), (.24, -.66), (-.41, -.655), (.88, .08)))]
    return m, 1536

# ---------- Hama ----------
def _fbox(m, x, y, z, w, d, h, mat, k=.3): m.box(x, y, z, w, d, h, mat, k=k); m.face([(x - w / 2, y + d / 2, z), (x + w / 2, y + d / 2, z), (x + w / 2, y - d / 2, z), (x - w / 2, y - d / 2, z)], mat, k=k)
def wheel():
    """one great water wheel of the Orontes, radius 1, its axle along x through the origin. Spokes lie as chords beside the hub, as the carpenters of Hama set them"""
    m = Model('wheel'); m.smooth = 40
    def ring(x, r0, r1, t, n, mat):
        for i in range(n):
            a, b = 2 * pi * i / n, 2 * pi * (i + 1) / n; P = lambda X, r, q: (x + X, cos(q) * r, sin(q) * r); f = t / 2
            m.face([P(f, r0, a), P(f, r1, a), P(f, r1, b), P(f, r0, b)], mat, k=.4); m.face([P(-f, r0, b), P(-f, r1, b), P(-f, r1, a), P(-f, r0, a)], mat, k=.4); m.face([P(f, r1, a), P(-f, r1, a), P(-f, r1, b), P(f, r1, b)], mat, k=.4); m.face([P(-f, r0, a), P(f, r0, a), P(f, r0, b), P(-f, r0, b)], mat, k=.4)
    for s in (-1, 1):
        ring(s * .088, .80, .862, .03, 32, 'timberpale'); ring(s * .088, .545, .59, .026, 24, 'timber')
        for i in range(8):
            with m.at(tilt=i * pi / 4): _fbox(m, s * (.086 if i % 2 else .060), .105, -.80, .026, .046, 1.60, 'timber' if i % 2 else 'cedar', k=.5)
        for i in range(16):
            with m.at(tilt=i * pi / 8 + pi / 16): _fbox(m, s * .066, 0, .57, .018, .026, .25, 'timberpale', k=.4)
    for i in range(24):
        with m.at(tilt=i * pi / 12):
            _fbox(m, 0, 0, .78, .255, .018, .22, 'timberpale', k=.4); m.box(0, .104, .775, .15, .125, .115, 'cedar', 'timber', k=.4, taper=.94); m.face([(.0745, .06, .80), (.0745, .15, .80), (.0735, .15, .868), (.0735, .06, .868)], DARK)
    for i in range(8):
        with m.at(tilt=i * pi / 4 + .2): _fbox(m, 0, 0, .555, .18, .028, .028, 'cedar')
    for x0, x1, r in ((-.26, .26, .052), (-.12, .12, .098)):
        m.tube([(x0, 0, 0), (x1, 0, 0)], r, 'timber' if r < .06 else 'cedar', 8, k=.3)
    for x in (-.135, .135): m.tube([(x - .012, 0, 0), (x + .012, 0, 0)], .108, 'bronze', 8)
    return m, 512
HAMA_YAW = math.atan2(.79, .61)   # the axles point across the stream, 52.3 degrees from x towards y
HAMA_WHEELS = [(-.005, -.405, .415, .41), (-.575, .020, .295, .29), (-.475, -.545, .195, .19)]   # axle x, y, z and radius
def _aqueduct(m, x0, y0, x1, y1, z, h, t, n, mat='stone', end=None):
    """water carried on tall narrow arches; the channel on top is open"""
    L = math.hypot(x1 - x0, y1 - y0); H = []
    for i in range(n): w = L / n; H.append(rarch(w * .62, h * .80 - w * .31, 6, 0, w * (i + .5)))
    with m.at(x0, y0, z, math.atan2(y1 - y0, x1 - x0)):
        with m.at(0, -t / 2, 0): m.slab(rect(0, 0, L, h), H, t, mat, k=.5, jamb='rubble')
        for s, mt in ((0, '#57505a'), (1, '#57505a')): [m.box(L / 2, q * (t / 2 - .001), h * (.865 + .07 * s), L * .998, .007, h * .025, mt) for q in (-1, 1)]
        for i in range(n + 1): m.box(min(L - .012, max(.012, L * i / n)), 0, 0, .05, t * 1.45, h * .46, mat, k=.5, taper=.86)
        for s in (-1, 1): m.box(L / 2, s * (t / 2 - .004), h, L, .016, .034, 'limestone', 'westMarble', k=.4); m.box(L / 2, s * (t / 2 + .004), h - .012, L, .012, .012, 'westMarble', k=.3)
        m.face([(0, -t / 2, h + .018), (L, -t / 2, h + .018), (L, t / 2, h + .018), (0, t / 2, h + .018)], 'westBarada', k=.4)
def hama():
    """Hama: the stone triangles, weir, towers and aqueducts of three great wheels, a bend of the Orontes, banded houses and riverside gardens. The wheels stand in their own model"""
    m = Model('hama'); m.smooth = 80; _land(m, _ring(1.03, .93, 44, .8, .03, 31), .028, 'westSteppe', seed=12); G = .028
    up = _stream(m, [(.84, -.76, .05), (.62, -.81, .18), (.38, -.765, .30), (.155, -.655, .36)], .33, G + .012, 'westRiver', 'westGreen', n=3, bw=.07, rise=.014); dn = _stream(m, [(.175, -.67, .36), (-.14, -.43, .37), (-.42, -.215, .37), (-.70, .03, .34), (-.90, .19, .24)], .35, G - .004, 'westRiver', 'westGreen', n=3, bw=.07, rise=.014); wet = up + dn
    ux, uy = -.79, .61; ax, ay = .61, .79; Q = lambda x, y, a, b: (x + ux * a + ax * b, y + uy * a + ay * b)
    # the weir, white water under it, and the sluice walls
    wx, wy = .165, -.66
    with m.at(wx, wy, 0, HAMA_YAW): m.box(-.0, .0, G - .01, .40, .045, .042, 'greylime', 'limestone', k=.3, taper=.9); [m.box(-.17 + .057 * i, 0, G + .03, .028, .05, .012, 'limestone', k=.2) for i in range(7)]; m.face([(-.17, .10, G + .006), (-.17, .0225, G + .028), (.17, .0225, G + .028), (.17, .10, G + .006)], 'foam', k=.35)
    def tank(x, y, H, w):
        """where the water is shared out at the end of an aqueduct"""
        with m.at(x, y, 0, HAMA_YAW): m.box(0, 0, G - .01, w, w, H - G + .03, 'stone', 'limewash', k=.5, taper=.96); m.box(0, 0, H * .72, w * 1.02, w * 1.02, H * .03, '#57505a'); m.box(0, 0, H * .86, w * 1.0, w * 1.0, H * .03, '#57505a'); m.box(0, 0, H + .02, w * 1.06, w * 1.06, .012, 'westMarble', k=.3); _dome(m, 0, 0, H + .032, w * .40, w * .26, 'limewash', 10, .012, False); [m.face([(p, -w * .5 - .002, G + .0 + r) for p, r in rarch(w * .3, .05, 5)[::-1]], DARK)]
    spray = lambda x, y, a, b, t, sd, mt='foam': m.water([(x + cos(t) * p - sin(t) * r, y + sin(t) * p + cos(t) * r) for p, r in oval(a, b, 12, wob=.34, seed=sd)], G + .0055 + .0004 * (sd % 5), mt)
    spray(wx - .07, wy + .10, .15, .05, HAMA_YAW + .2, 7)
    for n, (x, y, z, R) in enumerate(HAMA_WHEELS):
        side = -1 if n == 2 else 1   # the third wheel stands on the near bank
        off = R * .22
        # the stone triangle that carries the river end of the axle
        c = Q(x, y, 0, -side * off); t = R * .15; N = 9
        with m.at(c[0], c[1], 0, HAMA_YAW + pi / 2):
            for i in range(N):
                a = i / N; w = R * (1.0 * (1 - a) + .20 * a); z0 = (z + R * .03) * a; h = (z + R * .03) / N; m.box(0, 0, z0, w, t * (1.15 - .2 * a), h, 'stone' if i % 3 else '#6a626a', 'limestone', k=.4)
            m.box(0, 0, z + R * .03, R * .20, t * 1.2, R * .05, 'timber', k=.2); m.face([(R * .07, -side * 0 - t * .5 - .0045, z * .28), (R * .07 * -1, -t * .5 - .0045, z * .28), (-R * .07, -t * .5 - .0045, z * .5), (R * .07, -t * .5 - .0045, z * .5)][::-1], DARK) if False else None
        # the water tower on the bank, with its arch and trough
        c = Q(x, y, 0, side * (off + R * .03)); tw = R * .24; H = z + R * .80
        with m.at(c[0], c[1], 0, HAMA_YAW + pi / 2):
            with m.at(0, -tw / 2, 0): m.slab(rect(-R * .46, 0, R * .46, H), [rarch(R * .30, z * .62, 7)], tw, 'stone', k=.5, jamb='rubble')
            for s in (-1, 1): m.box(s * R * .40, 0, 0, R * .16, tw * 1.25, H * .62, 'stone', k=.5, taper=.9)
            m.box(0, 0, H * .70, R * .935, tw * 1.05, H * .03, '#57505a', k=.3); m.box(0, 0, H * .84, R * .935, tw * 1.05, H * .03, '#57505a', k=.3)
            m.box(0, 0, z - R * .05, R * .16, tw * 1.35, R * .06, 'timber', k=.2)
            for s in (-1, 1): m.box(0, s * (tw / 2 - .006), H, R * .92, .014, .03, 'westMarble', k=.3); m.box(s * (R * .46 - .007), 0, H, .014, tw, .03, 'westMarble', k=.3)
            m.face([(-R * .45, -tw * .45, H + .017), (R * .45, -tw * .45, H + .017), (R * .45, tw * .45, H + .017), (-R * .45, tw * .45, H + .017)], 'westBarada', k=.3)
        if n < 2: a = Q(c[0], c[1], 0, tw * .5); b = Q(c[0], c[1], 0, (.86, .55)[n]); _aqueduct(m, *a, *b, G - .01, H - G + .01, R * .17, (6, 5)[n]); tank(*b, H, (.15, .12)[n])
        else: a = Q(c[0], c[1], 0, -tw * .5); b = Q(c[0], c[1], 0, -.20); _aqueduct(m, *b, *a, G - .01, H - G + .01, R * .2, 2); tank(*b, H, .085)
        f = Q(x, y, R * .95, 0); spray(*f, R * .42, R * .13, HAMA_YAW + pi / 2, n); f = Q(x, y, -R * .55, 0); spray(*f, R * .24, R * .10, HAMA_YAW + pi / 2, n + 3)
    # the town: striped black and white, as Hama builds
    F = ['westF_band', 'westF_lime', 'westF_band', 'westF_cream']; kw = dict(tiles=.12, courts=.25, floor='limewash', tile='westTilePale', lot=.13, awn=STRIPES)
    for i, (x, y, w, d, t) in enumerate(((.47, -.235, .34, .22, 0), (.82, -.20, .24, .26, 0), (.83, .13, .25, .24, 0), (.80, .44, .26, .24, 0), (.44, .66, .30, .18, 0), (.10, .70, .28, .16, 0), (-.03, .22, .2, .22, .0), (.20, .44, .16, .18, 0))): _block(m, x, y, w, d, G, .135, F, 131 + i, t, **kw)
    _vault(m, .60, .24, .60, .50, G, .10, .10, 'limewash', 'westF_band', domes=4, n=3); _khan(m, .44, .09, G, .24, .22, .13, 'westF_band', 'westArcadeBand')
    for x, y, w, d, c, r in ((.20, -.14, .16, .15, 'greenfield', 4), (-.36, .36, .22, .2, 'vine', 5), (-.66, .50, .22, .18, 'greenfield', 5), (-.34, .68, .26, .14, 'barley', 5), (-.80, -.48, .16, .2, 'barley', 4), (-.30, -.82, .26, .12, 'greenfield', 5), (.78, -.50, .2, .14, 'vine', 4)): _plot(m, x, y, w, d, G, c, 'earth', r, r)
    ok = lambda x, y: abs(x / .95) ** 2.5 + abs(y / .88) ** 2.5 < 1 and _near(x, y, wet) > .245 and not (x > .25 and y > -.38) and not (x > -.1 and y > .58) and all(math.hypot(x - a - ax * q, y - b - ay * q) > .10 for a, b, k in ((.05, -.33, 1), (-.53, .08, .6)) for q in (0, .15, .3, .45, .6, .75, .9) if q <= k) and math.hypot(x + .55, y + .66) > .14 and not (abs(x + .30) < .17 and abs(y + .82) < .10) and not (abs(x + .80) < .12 and abs(y + .48) < .14)
    for i, (x, y) in enumerate(_scatter(26, ok, .105, 8)): _tree(m, x, y, G, .11 + .05 * rnd(i, 3), ('westLeafA', 'pomegranate', 'westLeafB', 'westApricot', 'westLeafC')[i % 5], i, 2 if i % 6 == 0 else 1)
    for i, (x, y) in enumerate(((.33, -.50), (-.86, .48), (-.77, -.28), (-.90, .40), (-.52, -.80), (.60, -.58), (.68, -.70), (.75, -.64), (.95, -.42), (.30, -.03), (-.18, .55))): _poplar(m, x, y, G, .25 + .05 * rnd(i, 1), i)
    for i in range(16):   # reeds at the water's edge
        p = wet[int(rnd(i, 4) * (len(wet) - 1))]; s = 1 if i % 3 == 0 else -1; x, y = p[0] + ax * s * .205, p[1] + ay * s * .205
        if all(math.hypot(x - a, y - b) > c * .75 for a, b, _, c in HAMA_WHEELS): _blob(m, x, y, G, .026, .05 + .03 * rnd(i, 6), 'westReed', i, 5)
    for i, (x, y, c) in enumerate(((.245, -.445, 1), (.28, -.42, 0), (-.25, -.05, 2), (-.20, -.02, 3), (.33, -.38, 4), (-.62, -.74, 1), (.62, -.36, 0), (.66, -.385, 5), (.64, .03, 2), (.28, .22, 3))): _folk(m, x, y, G, c, .062, i, arm=i % 2 == 0, load='adobered' if i % 3 == 0 else None)
    _quadruped(m, .36, -.43, G, 2.6, 1, '#8b7d70', load='silkred'); _quadruped(m, .70, -.385, G, .2, 1, '#8f5a3a', horns=True); _quadruped(m, .62, .00, G, 1.4, .95, '#8b7d70', load='wool')
    return m, 1024

# ---------- Bostra ----------
def bostra():
    """Bostra: the black theatre whole, with its pale three-storey stage front; a colonnaded street, arch and nymphaeum in basalt; vineyards on red earth"""
    m = Model('bostra'); m.smooth = 80; _land(m, _ring(1.03, .90, 44, .8, .03, 41), .028, 'westLavaSoil', seed=14); G = .028
    tx0, ty = -.29, .13; N = 24; A = lambda i: pi + pi * i / N; P = lambda r, i, z: (tx0 + cos(A(i)) * r, ty + sin(A(i)) * r, z)
    def band(r0, z0, r1, z1, mat, k=.4, inward=True):
        for i in range(N): q = [P(r0, i, z0), P(r0, i + 1, z0), P(r1, i + 1, z1), P(r1, i, z1)]; m.face(q[::-1] if inward else q, mat, k=k)
    # seats: three tiers with walks between
    r, z = .175, G + .012; m.water([P(.176, i, 0)[:2] for i in range(N + 1)], G + .010, 'westPave')
    for n, dr, dz, walk, stairs in ((4, .034, .0195, .036, (3, 7.5, 12, 16.5, 21)), (5, .033, .0225, .034, (1, 4.5, 8, 12, 16, 19.5, 23)), (2, .028, .024, .0, (2, 7, 12, 17, 22))):
        for j in range(n):
            band(r, z, r, z + dz, 'basaltplain')
            for i in stairs:
                with m.at(*P(r, i, z), A(i) - pi / 2): w = .0105; m.face([(-w, dr * .55, dz), (w, dr * .55, dz), (w, dr * .55, dz + .0075), (-w, dr * .55, dz + .0075)][::-1] if False else [(w, -.0045, 0), (-w, -.0045, 0), (-w, -.0045, dz + .0045), (w, -.0045, dz + .0045)][::-1], '#a89d98'); m.face([(-w, -.0045, dz + .0045), (w, -.0045, dz + .0045), (w, dr - .0045, dz + .0045), (-w, dr - .0045, dz + .0045)], '#cbbfb4')
            z += dz; band(r, z, r + dr, z, 'basalt' if j % 2 else 'basaltplain', .3); r += dr
        if walk: band(r, z, r + walk, z, 'westPaveDark', .3); r += walk; band(r, z, r, z + .022, 'greylime', .3); z += .022
    R1, Z1 = r, z; R2 = R1 + .060; top = Z1 + .012
    # doors that empty the walks
    for i in (2, 7, 11, 16, 21):
        a = A(i + .5) + pi / 2
        with m.at(*P(.3455, i + .5, G + .090), a): m.box(0, 0, 0, .034, .008, .03, 'westMarble'); m.face([(.011, .0045, .0), (-.011, .0045, .0), (-.011, .0045, .024), (.011, .0045, .024)], DARK)
    # the open walk round the top, its ring of pale columns standing against the sky
    band(R1, Z1, R2, Z1, 'westPave', .3)
    for i in range(N + 1): _collite(m, *P(R2 - .016, i, Z1), .088, .0074, 'westMarble', 5)
    e0, e1, zc = R2 - .026, R2 - .006, Z1 + .088; band(e0, zc, e0, zc + .018, 'westMarble', .2); band(e0, zc + .018, e1, zc + .018, 'goldpale', .2); band(e1, zc, e1, zc + .018, 'westMarble', .2, False); band(e1, zc, e0, zc, 'westMarble', .2)
    # the outer wall: two rows of open arches, a row of windows
    band(R2, G - .004, R2, top, 'basalt', .42, False); band(R2, top, R2 - .004, top, 'greylime', .3)
    for zz in (G + .125, G + .225): band(R2, zz, R2 + .007, zz + .002, 'greylime', .3, False); band(R2 + .007, zz + .002, R2 + .007, zz + .010, 'greylime', .3, False); band(R2 + .007, zz + .010, R2, zz + .011, 'greylime', .3, False)
    for i in range(N):
        with m.at(*P(R2, i + .5, G), A(i + .5) + pi / 2):
            e = -.0026 - R2 * (1 - cos(pi / N / 2)) * 0
            for zb, w, h in ((0, .036, .098), (.140, .032, .070)): O = rarch(w * 1.38, h - w / 2, 4); m.face([(p, e, zb + q) for p, q in O[::-1]], '#8d8489'); O = rarch(w, h - w / 2, 4); m.face([(p, e - .0025, zb + q) for p, q in O[::-1]], '#131016')
            m.face([(-.007, e, .252), (.007, e, .252), (.007, e, .278), (-.007, e, .278)], '#131016')
        if i % 2 == 0: 
            with m.at(*P(R2 + .006, i, G), A(i) + pi / 2): m.box(0, 0, 0, .017, .018, .222, 'basaltplain', 'greylime', k=.3)
    # the crowd
    K = ['#b3163c', '#f0e2c4', '#1f8f92', '#e0a63a', '#6a2383', '#f0e2c4', '#c96a3a']; seats = [(.19 + .034 * j, G + .0315 + .0195 * j) for j in range(4)] + [(.362 + .033 * j, G + .1345 + .0225 * j + .002) for j in range(5)]
    for i in range(18):
        q, h = seats[int(rnd(i, 3) * 9)]; a = A(1 + 22 * rnd(i, 7)); X, Y = tx0 + cos(a) * (q + .004), ty + sin(a) * (q + .004); m.lathe(X, Y, h, [(.0102, 0), (.0078, .019), (0, .024)], 4, K[int(rnd(i, 9) * 7)], k=.1); m.lathe(X, Y, h + .019, [(.0062, 0), (.0056, .007), (0, .011)], 4, ('#5a3520', '#3a241a', '#efe4cc')[i % 3])
    # the stage and its front of pale columns in three storeys
    sw = .80; ys = ty + .135; m.box(tx0, ty + .075, G, .66, .12, .036, 'goldpale', 'timberpale', k=.3)
    for i in range(9): X = tx0 - .28 + .07 * i; m.face([(X - .018, ty + .0145, G + .004), (X + .018, ty + .0145, G + .004), (X + .018, ty + .0145, G + .029), (X - .018, ty + .0145, G + .029)], '#6b2a25')
    m.box(tx0, ys + .085, G, sw + .02, .15, .415, 'basalt', 'westPaveDark', k=.45); m.box(tx0, ys + .085, G + .415, sw + .04, .17, .014, 'greylime', k=.3)
    for s in (-1, 1): m.box(tx0 + s * .495, ty + .075, G, .19, .31, .345, 'basalt', 'westPaveDark', k=.45); m.box(tx0 + s * .495, ty + .075, G + .345, .205, .325, .014, 'greylime', k=.3); m.box(tx0 + s * .495, ty - .082, G + .006, .06, .012, .095, 'westMarble', k=.2); m.box(tx0 + s * .495, ty - .086, G + .006, .036, .012, .08, DARK); [m.box(tx0 + s * .495 + q * .045, ty - .081, G + .20, .024, .012, .05, 'greylime', k=.2) for q in (-1, 1)]; [m.box(tx0 + s * .495 + q * .045, ty - .085, G + .206, .014, .012, .036, DARK) for q in (-1, 1)]
    z = G + .036; groups = ((-.315, 2), (-.20, 2), (-.095, 2), (.095, 2), (.20, 2), (.315, 2))
    for st, (hc, rr) in enumerate(((.108, .0078), (.088, .0068), (.068, .0058))):
        m.box(tx0, ys + .004, z, sw - .012, .022, .016, 'westMarble', k=.3)
        for gx, n in groups:
            g = .052; m.box(tx0 + gx, ys - .014, z, g + .026, .034, .0165, 'goldpale', k=.2)
            for q in ((-1, 1) if st < 2 else (0,)): _collite(m, tx0 + gx + q * g / 2, ys - .018, z + .0165, hc, rr, ('#e2a48c', 'westMarble', '#e2a48c')[st], 5, 'westMarble')
            m.box(tx0 + gx, ys - .012, z + .0165 + hc, g + .030, .040, .012, 'westMarble', k=.2)
            if st < 2: k = .9 if st == 0 else .75; m.lathe(tx0 + gx, ys - .010, z + .0165, [(.0105 * k, 0), (.0075 * k, .032 * k), (.0105 * k, .056 * k), (0, .066 * k)], 5, 'bronze', k=.1); m.lathe(tx0 + gx, ys - .010, z + .0165 + .063 * k, [(.005 * k, 0), (.0062 * k, .008 * k), (0, .018 * k)], 5, 'bronze', k=.1)
        m.box(tx0, ys + .004, z + .0165 + hc, sw - .012, .020, .013, 'frieze', 'westMarble', k=.1)
        if st == 0:
            for X, w in ((0, .062), (-.258, .036), (.258, .036)): O = rarch(w * 1.3, .088 if X == 0 else .066, 6); m.face([(tx0 + X + p, ys - .0025, z + .0 + q) for p, q in O[::-1]], 'westMarble', k=.2); O = rarch(w, .084 if X == 0 else .062, 6); m.face([(tx0 + X + p, ys - .0105, z + q) for p, q in O[::-1]], DARK)
        else:
            for X in (0, -.258, .258, -.1475, .1475): O = rarch(.03, .048, 5, .012); m.face([(tx0 + X + p, ys - .0025, z + .012 + q) for p, q in O[::-1]], DARK)
        z += .0295 + hc
    for gx in (-.258, 0, .258): w = .075 if gx else .12; [m.face([(tx0 + gx - w, ys - .034, z), (tx0 + gx + w, ys - .034, z), (tx0 + gx, ys - .034, z + w * .5)], 'westMarble', k=.2), m.face([(tx0 + gx + w, ys + .01, z), (tx0 + gx, ys + .01, z + w * .5), (tx0 + gx, ys - .034, z + w * .5), (tx0 + gx + w, ys - .034, z)], 'goldpale', k=.2), m.face([(tx0 + gx - w, ys - .034, z), (tx0 + gx, ys - .034, z + w * .5), (tx0 + gx, ys + .01, z + w * .5), (tx0 + gx - w, ys + .01, z)], 'goldpale', k=.2), m.face([(tx0 + gx - w * .6, ys - .037, z + .004), (tx0 + gx + w * .6, ys - .037, z + .004), (tx0 + gx, ys - .037, z + w * .36)], 'plasterred', k=.2)]
    for i, (x, y, c) in enumerate(((-.06, .07, 0), (.03, .06, 3), (.09, .085, 1), (-.14, .09, 4))): _folk(m, tx0 + x, ty + y, G + .036, c, .05, i, arm=True)
    [_folk(m, tx0 + cos(a) * .10, ty - .02 + sin(a) * .09, G + .010, c, .046, a) for a, c in ((3.6, 1), (4.2, 1), (4.8, 1), (5.4, 1))]
    # the street, its arch and its fountain house
    sx = .60; m.box(sx, -.06, G - .003, .135, 1.42, .008, 'westPaveDark', k=.3)
    for s in (-1, 1):
        for y0, y1, n in ((-.50, -.10, 5), (.12, .58, 5)): (_portico(m, sx + .07, y1, sx + .07, y0, G, n, .10, .0078, .036, 'westMarble', 'basaltbig', .012) if s > 0 else _portico(m, sx - .07, y0, sx - .07, y1, G, n, .10, .0078, .036, 'westMarble', 'basaltbig', .012))
    _arch(m, sx, -.66, G, .27, .235, .07, 'basalt', 0, (.20, .32, .20), [.44, .72, .44], 'westMarble', .4)
    for s in (-1, 1): [_collite(m, sx + s * .085, .01 + t * .045, G, .215, .0125, 'westMarble', 7) for t in (-1, 1)]; m.box(sx + s * .085, .01, G + .215, .038, .135, .012, 'westMarble', k=.2); m.box(sx + s * .085, .01, G + .227, .034, .131, .012, 'frieze', k=.1); m.box(sx + s * .085, .01, G + .239, .05, .147, .012, 'westMarble', k=.2)
    # nymphaeum: a half-round of columns over a basin
    nx, ny = .865, -.44; m.box(nx, ny - .02, G, .27, .20, .022, 'greylime', 'westPave', k=.3); M = 6; B = lambda r, i: (nx + cos(pi * i / M) * r, ny + sin(pi * i / M) * r * .8)
    for i in range(M): a, b = B(.118, i), B(.118, i + 1); c, d = B(.136, i), B(.136, i + 1); m.face([(*b, G + .022), (*a, G + .022), (*a, G + .20), (*b, G + .20)], 'goldpale', k=.3); m.face([(*c, G), (*d, G), (*d, G + .20), (*c, G + .20)], 'basalt', k=.4); m.face([(*a, G + .20), (*c, G + .20), (*d, G + .20), (*b, G + .20)], 'westMarble', k=.3)
    for s in (-1, 1): m.box(nx + s * .127, ny - .004, G, .03, .016, .20, 'goldpale', k=.3)
    for i in range(0, M + 1): a = B(.104, i); _collite(m, a[0], a[1] - .004, G + .022, .078, .0062, 'westMarble', 5); _collite(m, a[0], a[1] - .004, G + .112, .068, .0055, '#e2a48c', 5, 'westMarble')
    for i in range(M): a, b = B(.108, i), B(.108, i + 1); _ent(m, b[0], b[1] - .004, a[0], a[1] - .004, G + .10, .012, .014, 'westMarble', 'westMarble') if False else m.face([(*B(.094, i + 1), G + .1115), (*B(.094, i), G + .1115), (*B(.12, i), G + .1115), (*B(.12, i + 1), G + .1115)][::-1], 'westMarble', k=.2); m.face([(*B(.094, i + 1), G + .100), (*B(.094, i), G + .100), (*B(.094, i), G + .1115), (*B(.094, i + 1), G + .1115)], 'westMarble', k=.2)
    pool(m, [B(.088, i) for i in range(M + 1)] + [(nx - .088, ny - .05), (nx + .088, ny - .05)][::1], G + .022, 'westMarble', 'spring', .012, .02)
    for i in (1.5, 3, 4.5): a = B(.10, i); b = B(.07, i); m.face([(a[0] - .006, a[1], G + .075), (a[0] + .006, a[1], G + .075), (b[0] + .007, b[1], G + .036), (b[0] - .007, b[1], G + .036)][::-1], 'foam', k=.1); m.face([(a[0] - .006, a[1], G + .075), (a[0] + .006, a[1], G + .075), (b[0] + .007, b[1], G + .036), (b[0] - .007, b[1], G + .036)], 'foam', k=.1)
    # black houses with pale window frames, and vineyards on red soil
    F = ['westF_basalt']; kw = dict(tiles=.0, courts=.22, floor='westPaveDark', tile='basaltbig', lot=.14, rugs=('westRugA', 'westRugB', 'westRugC'))
    for i, (x, y, w, d) in enumerate(((.86, -.14, .24, .24), (.86, .16, .24, .25), (.84, .44, .24, .22), (.42, .32, .15, .22), (.43, .58, .15, .20), (.44, -.62, .12, .18), (.845, -.68, .20, .13))): _block(m, x, y, w, d, G, .125, F, 151 + i, 0, **kw)
    m.water(oval(.70, .205, 22, wob=.10, seed=3, x=-.27, y=-.685), G + .0045, 'westRed'); m.water(oval(.46, .16, 18, wob=.2, seed=5, x=-.52, y=.60), G + .0045, 'westRed'); m.water(oval(.10, .2, 12, wob=.2, seed=6, x=-.89, y=-.28), G + .0047, 'westRed')
    for i, (x, y, w, d, r, c) in enumerate(((-.78, -.62, .28, .24, 5, 'vine'), (-.46, -.73, .26, .20, 6, 'vine'), (-.14, -.755, .28, .17, 6, 'vine'), (.20, -.72, .26, .22, 5, 'vine'), (-.91, -.30, .12, .24, 3, 'vine'), (-.72, .58, .3, .2, 5, 'vine'), (-.34, .62, .32, .2, 5, 'vine'), (.17, .33, .16, .22, 3, 'vine'))): _plot(m, x, y, w, d, G, c, 'westRed', r, i, h=1.35, step=.048)
    for i, (x, y) in enumerate(((-.60, -.52), (.06, -.60), (-.95, -.12), (-.94, .12), (-.93, .36), (-.14, .47), (.98, .30), (.05, -.84))): _tree(m, x, y, G, .11 + .04 * rnd(i, 3), ('olive', 'westLeafA', 'pomegranate')[i % 3], i, 2 if i % 5 == 0 else 1)
    for i in range(5): a = 2 * pi * rnd(i, 1); _blob(m, cos(a) * .95, sin(a) * .83, G - .012, .026 + .02 * rnd(i, 2), .034, 'lava', i, 5) if i % 2 == 0 else _blob(m, cos(a) * .95, sin(a) * .82, G - .01, .03, .028, 'dry', i, 5)
    _crowd(m, [(sx + (rnd(i, 4) - .5) * .09, -.55 + 1.05 * rnd(i, 5)) for i in range(6)] + [(nx - .07, ny - .10), (nx + .04, ny - .105), (sx - .03, -.80)], G + .005, .056, 6); _camel(m, sx + .01, -.77, G, pi / 2, .66, 'silkred', rider=1)
    [_folk(m, x, y, G + .008, c, .056, c, load='pomegranate' if c == 1 else None) for x, y, c in ((-.68, -.56, 1), (-.36, -.70, 3), (.10, -.67, 4))]
    return m, 1536

# ---------- Apamea ----------
def _elephant(m, x, y, z, turn=0, k=1, tower=True, cloth='#b3163c', trunk=0, rider=1):
    """a war elephant facing +x, about .2 long: crimson cloth, gilt forehead, and a wooden tower for its archers"""
    with m.at(x, y, z, turn, k):
        g = 'westHide'; _limb(m, [(-.092, 0, .088, .016), (-.078, 0, .098, .040), (-.03, 0, .100, .052), (.02, 0, .104, .050), (.052, 0, .112, .034)], g, 7, .2, .92); _limb(m, [(.045, 0, .124, .026), (.072, 0, .138, .034), (.098, 0, .128, .026)], g, 6, .2)
        tr = [(.096, 0, .120, .0165), (.118, 0, .092, .0125), (.120, 0, .055, .009), (.132, 0, .030, .0065)] if trunk == 0 else [(.096, 0, .122, .0165), (.126, 0, .112, .0125), (.144, 0, .140, .009), (.138, 0, .172, .0065)]; _limb(m, tr, g, 5, .2)
        for s in (-1, 1):
            E = [(.062, s * .028, .160), (.040, s * .062, .156), (.030, s * .066, .120), (.050, s * .040, .092), (.072, s * .030, .116)]; m.both(E, g, k=.2); _limb(m, [(.098, s * .016, .112, .005), (.122, s * .020, .096, .004), (.138, s * .018, .104, .0015)], '#f4ead2', 3)
            for a in (-.064, .036): m.lathe(a, s * .026, 0, [(.0175, 0), (.019, .085)], 6, g, k=.2)
        m.tube([(-.10, 0, .10), (-.112, 0, .045)], .004, g, 3)
        C = [(.0475, .058), (.0545, .070), (.0575, .100), (.0500, .132), (.030, .1545), (-.030, .1545), (-.0500, .132), (-.0575, .100), (-.0545, .070), (-.0475, .058)]   # the cloth, hung clear of the hide
        for i in range(9):
            (y0, z0), (y1, z1) = C[i], C[i + 1]; m.face([(-.062, y0, z0), (.030, y0, z0), (.030, y1, z1), (-.062, y1, z1)][::-1], 'gilt' if i in (0, 8) else cloth) if cloth else None
        m.face([(.1000, -.014, .156), (.1180, -.010, .118), (.1180, .010, .118), (.1000, .014, .156)][::1], 'gilt') if cloth else None
        if tower: m.box(-.018, 0, .1540, .060, .062, .046, 'timberpale', 'timber', k=.1); m.box(-.018, 0, .172, .064, .066, .009, cloth); merlons(m, -.048, .012, -.027, .200, 3, .010, .008, 'timberpale'); merlons(m, -.048, .012, .027, .200, 3, .010, .008, 'timberpale'); [_folk(m, -.018 + q * .015, q * .008, .192, rider + q, .062, 0) for q in (-1, 1)]
        _folk(m, .060, 0, .158, 1, .050, 1.5)
def apamea():
    """Apamea: twisted columns marching across the plateau past a votive pillar, a towered gate, and the Seleucid army's elephants at drill above the green Orontes valley"""
    m = Model('apamea'); m.smooth = 80; _land(m, _ring(1.03, .92, 44, .78, .03, 51), .024, 'westGreen', 'westSteppe', seed=17); G = .024; T = .175
    edge = lambda k, j: [(x * (1 + (.085 * noise3(i * 1.7, j * 1.1, 0, 5))), y + .085 * noise3(i * 1.6, j * 1.2, 3, 6)) for i, (x, y) in enumerate(_ring(.96 * k, .625 * k, 48, .62, 0, 0, .0, .20))]
    R = [[(x, y, z) for x, y in edge(k, j)] for j, (k, z) in enumerate(((1.03, G - .004), (1.0, G + .05), (.985, G + .075), (.955, G + .13), (.935, T)))]; _loft(m, R, 'cliff', .5, mats=['westSteppe', 'cliff', 'cliff', 'westSteppe'], cap='westSteppe', capk=.8)
    for i in range(17):   # the scarp breaks into standing blocks
        x = -.80 + .1 * i + .03 * rnd(i, 8); y = -.392 - .03 * rnd(i, 2) + max(0, abs(x) - .55) * .22
        if .45 < x < .71: continue
        w = .055 + .04 * rnd(i, 3); m.prism([(x + cos(j * pi / 3 + i) * w * (.75 + .5 * rnd(j, i)), y + sin(j * pi / 3 + i) * w * .62 * (.75 + .5 * rnd(j, i + 9))) for j in range(6)], G - .004, (.060, .115, .085, .130)[i % 4] + .02 * rnd(i, 5), 'cliff', 'westSteppe' if i % 2 else 'cliff', k=.45, taper=.80)
    yaw = .055; X = lambda a, b: (a * cos(yaw) - (b) * sin(yaw), .10 + a * sin(yaw) + b * cos(yaw))
    # the street and its twisted columns
    with m.at(0, .10, T, yaw):
        m.box(.03, 0, -.004, 1.62, .20, .010, 'westPave', k=.3); m.box(.03, -.125, -.004, 1.62, .05, .016, 'goldpale', k=.3); m.box(.03, .155, -.004, 1.62, .11, .016, 'goldpale', k=.3)
        xs = [-.70 + .098 * i for i in range(16)]; gap = (7, 8)
        for s, y in ((-1, -.122), (1, .122)):
            for i, x in enumerate(xs):
                if i in gap: continue
                _twistcol(m, x, y, .012, .235, .0160, hand=1 if i < 8 else -1)
                if s < 0 and i % 2: m.box(x, y - .021, .15, .018, .018, .009, 'westMarble', k=.1)
            for a, b in ((xs[0], xs[6]), (xs[9], xs[15])): _ent(m, a, y, b, y, .247, .042, .036, 'goldpale', 'frieze', 'westMarble')
        for a, b in ((xs[0], xs[6]), (xs[9], xs[15])):
            L = b - a + .03; c = (a + b) / 2; m.face([(c - L / 2, .145, .285), (c + L / 2, .145, .285), (c + L / 2, .222, .31), (c - L / 2, .222, .31)], 'westTile', k=.18)
            with m.at(c, .24, 0): m.box(0, 0, 0, L, .035, .30, 'gold', 'goldpale', k=.5)
            n = 7
            for i in range(n): O = rarch(.05, .085, 5); xx = c - L / 2 + L * (i + .5) / n; m.face([(xx + p * 1.3, .2195, .012 + q * 1.08) for p, q in O[::-1]], 'westMarble', k=.2); m.face([(xx + p, .2150, .012 + q) for p, q in O[::-1]], DARK)
        # the votive pillar where the streets cross
        cx = (xs[7] + xs[8]) / 2; m.box(cx, 0, .004, .11, .11, .018, 'westMarble', k=.2); m.box(cx, 0, .022, .078, .078, .062, 'goldpale', k=.2, taper=.94); m.box(cx, 0, .084, .086, .086, .010, 'westMarble', k=.2); _col(m, cx, 0, .094, .31, .021, 'westMarble', 10); m.lathe(cx, 0, .404, [(.016, 0), (.011, .03), (.0155, .052), (0, .066)], 7, 'gilt', k=.1); m.lathe(cx, 0, .464, [(.007, 0), (.009, .010), (0, .022)], 6, 'gilt')
        # the north gate: two towers and an arch across the street
        gx = -.815; _arch(m, gx, 0, .0, .24, .26, .07, 'gold', pi / 2, (.52,), [.72]); [_twr(m, gx, s * .18, -.03, .13, .40, 'goldbig', n=3, mh=.032, k=.5) for s in (-1, 1)]
        _crowd(m, [(-.62 + 1.3 * rnd(i, 5), (rnd(i, 6) - .5) * .15) for i in range(6)], .007, .066, 7); _camel(m, .30, .01, .007, 0, .8, 'silkred', rider=2); _camel(m, .48, -.01, .007, 0, .8, 'silkgold'); _quadruped(m, -.45, .02, .007, pi, 1.15, '#7a4a2e', rider=4)
    # the city wall, from the gate along the brink
    a = X(-.815, .24); b = X(-.815, -.24); _wall(m, [(-.66, .735), (-.80, .62), (-.86, .46), a], T - .02, .15, .032, 'gold', step=.075, mh=.026); _wall(m, [b, (-.80, -.24)], T - .02, .15, .032, 'gold', step=.075, mh=.026); [_twr(m, x, y, T - .03, .10, .25, 'goldbig', turn=.3, n=2, mh=.03, k=.5) for x, y in ((-.835, .56), (-.795, -.27))]
    # the city behind
    F = ['westF_honey', 'westF_cream', 'westF_lime', 'westF_rose']
    for i, (x, y, w, d) in enumerate(((-.52, .47, .30, .17), (-.20, .49, .24, .18), (.46, .535, .24, .15), (.76, .545, .22, .15), (-.38, .66, .36, .12))): _block(m, x, y, w, d, T, .12, F, 171 + i, yaw, lot=.12, tiles=.45, courts=.25, awn=None)
    _temple(m, .14, .575, T, .21, .25, .15, 4, 5, 'westMarble', 'westTilePale', 'plasterred', podium=.045, full=False, r=.0095)
    # elephants: drill ground, stable, and a bath in the valley
    for i, (x, y, t) in enumerate(((-.36, -.20, .05), (-.08, -.185, .05), (.20, -.17, .05))): _elephant(m, x, y, T, t, .92, True, ('#b3163c', '#6a2383', '#b3163c')[i], i == 1, 1 + i)
    with m.at(.68, -.155, T, yaw):
        m.box(0, .075, 0, .40, .02, .15, 'adobe', k=.3); [m.box(-.19 + .095 * i, .0, 0, .016, .15, .135, 'adobeplain', k=.3) for i in range(5)]; q = [(-.22, -.09, .138), (.22, -.09, .138), (.22, .10, .178), (-.22, .10, .178)]; m.face(q, 'palmthatch', k=.3); m.face([(a, b, c - .008) for a, b, c in q[::-1]], 'timber'); m.face([(-.22, -.09, .130), (.22, -.09, .130), (.22, -.09, .138), (-.22, -.09, .138)], 'palmthatch'); [m.face(z[::1] if s > 0 else z[::-1], 'palmthatch') for s in (-1, 1) for z in [[(s * .22, -.09, .130), (s * .22, .10, .170), (s * .22, .10, .178), (s * .22, -.09, .138)]]]
        for i, x in enumerate((-.142, .048)): _elephant(m, x, .01, 0, -pi / 2, .74, False, '#c9973a', 0)
        m.box(.13, -.13, 0, .07, .03, .018, 'timber', 'barley', k=.1); m.box(-.05, -.13, 0, .07, .03, .018, 'timber', 'greenfield', k=.1)
    [_folk(m, x, y, T, c, .066, 0, arm=True) for x, y, c in ((-.22, -.27, 4), (.05, -.27, 1), (.42, -.20, 0), (.46, -.25, 3))]; banner(m, -.215, -.215, T, .15, 'legionred', .05); banner(m, .06, -.205, T, .15, 'silkgold', .05)
    # a ramp down, and the green valley with its river
    _loft(m, [[(x, y, z) for x, y, z in ((.52, -.60, G - .002), (.66, -.60, G - .002), (.64, -.36, G), (.50, -.36, G))], [(.535, -.585, G + .002), (.645, -.585, G + .002), (.625, -.34, T + .002), (.515, -.34, T + .002)]], 'packed', .3, cap=None); m.face([(.535, -.585, G + .002), (.645, -.585, G + .002), (.625, -.34, T + .002), (.515, -.34, T + .002)], 'packed', k=.3)
    wet = _stream(m, [(-.97, -.45, .07), (-.80, -.585, .085), (-.45, -.635, .09), (-.12, -.625, .13), (.16, -.675, .14), (.45, -.735, .085), (.80, -.70, .07), (.95, -.60, .06)], .09, G, 'westLake', 'westGreen', n=3, bw=.022)
    _elephant(m, .03, -.645, G - .012, 2.7, .80, False, None, 1); _elephant(m, .22, -.70, G - .02, .5, .66, False, None, 1)
    for i, (x, y, w, d, c, r) in enumerate(((-.60, -.79, .26, .12, 'greenfield', 5), (-.24, -.80, .28, .12, 'barley', 5), (.14, -.84, .24, .09, 'greenfield', 4), (.56, -.84, .22, .08, 'vine', 4))): _plot(m, x, y, w, d, G, c, 'earth', r, i)
    for i, (x, y) in enumerate(((-.88, -.66), (-.72, -.48), (-.28, -.50), (.40, -.60), (.78, -.55), (.88, -.48), (-.42, -.87), (.80, -.80), (-.05, -.87))): _tree(m, x, y, G, .12 + .04 * rnd(i, 3), ('westLeafA', 'westLeafB', 'olive')[i % 3], i, 2 if i % 4 == 0 else 1)
    for i, (x, y) in enumerate(((.33, .40), (-.03, .42), (.30, .66), (-.64, .62), (.90, .36), (.89, .08))): _cypress(m, x, y, T, .17 + .03 * (i % 2), i)
    for i in range(7): p = wet[2 + i * 2]; _blob(m, p[0], p[1] + (.065 if i % 2 else -.07), G, .022, .05, 'westReed', i, 5)
    for i, (x, y) in enumerate(((-.70, -.345), (-.5, -.375), (-.15, -.385), (.34, -.34), (.88, -.20), (.93, .2))): _blob(m, x, y, T - .035, .035, .045, ('dry', 'cliff', 'olive')[i % 3], i, 5)
    [_folk(m, x, y, G + .006, c, .062, c, load='barley' if c == 1 else None) for x, y, c in ((-.47, -.735, 1), (-.10, -.745, 3), (-.02, -.72, 0))]; _quadruped(m, .585, -.50, G + .055, pi / 2, .9, '#8f5a3a', horns=True)
    return m, 1024

# ---------- the coast ----------
def _seaplate(m, pts, z=.011, mat='westSea', k=.9):
    """open water round a harbour: a low sheet that slips down to the board at its rim"""
    cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts); _loft(m, [[(x, y, -.002) for x, y in pts], [(cx + (x - cx) * .965, cy + (y - cy) * .965, z) for x, y in pts]], mat, k, cap=mat, capk=k)
def _shore(m, pts, z0, z1, top, side='limestone', out=.012, k=.5, capk=.6, seed=0):
    """land with a cut or rocky edge, any outline (also hollow ones)"""
    n = len(pts); ar = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)); pts = pts if ar > 0 else pts[::-1]; lo = []
    for i in range(n): a, b = pts[i - 1], pts[(i + 1) % n]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; o = out(*pts[i]) if callable(out) else out; lo.append((pts[i][0] + (b[1] - a[1]) / L * o, pts[i][1] - (b[0] - a[0]) / L * o))
    for i in range(n): j = (i + 1) % n; m.face([(*lo[i], z0), (*lo[j], z0), (*pts[j], z1), (*pts[i], z1)], side(*pts[i]) if callable(side) else side, k=k)
    m.prism(pts, z1 - .002, .002, top, top, k=capk)
def _foamline(m, pts, z, w=.014):
    for a, b in zip(pts, pts[1:]): L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = (b[1] - a[1]) / L * w, -(b[0] - a[0]) / L * w; m.face([(a[0], a[1], z), (a[0] + nx, a[1] + ny, z), (b[0] + nx, b[1] + ny, z), (b[0], b[1], z)][::1], 'foam', k=.2)
def _mole(m, pts, z, h, w, mat='limestone', top='westPave', parapet=True):
    """a breakwater of cut stone following a line; the parapet stands on its right-hand side"""
    S = []
    for i, (x, y) in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; prof = [(w * .62, z), (w / 2, z + h)] + ([(w / 2, z + h + .026), (w / 2 - .016, z + h + .026), (w / 2 - .016, z + h)] if parapet else []) + [(-w / 2, z + h), (-w * .56, z)]; S.append([(x + nx * o, y + ny * o, q) for o, q in prof])
    for a, b in zip(S, S[1:]):
        for j in range(len(a) - 1): m.face([a[j], b[j], b[j + 1], a[j + 1]], top if (j == 4 and parapet) or (j == 1 and not parapet) else mat, k=.34)
    m.face(S[0], mat, k=.34); m.face(S[-1][::-1], mat, k=.34)
def _lighthouse(m, x, y, z, h, mat='limewash', trim='westMarble'):
    """a stepped light tower with its fire"""
    w = h * .30; m.box(x, y, z, w * 1.3, w * 1.3, h * .06, 'limestone', k=.3); m.box(x, y, z + h * .06, w, w, h * .42, mat, k=.3, taper=.9); m.box(x, y, z + h * .48, w * 1.0, w * 1.0, h * .025, trim); m.lathe(x, y, z + h * .505, [(w * .40, 0), (w * .35, h * .24)], 8, mat, k=.3, a0=pi / 8, a1=2 * pi + pi / 8); m.lathe(x, y, z + h * .745, [(w * .42, 0), (w * .42, h * .02), (0, h * .02)], 8, trim, k=.2, a0=pi / 8, a1=2 * pi + pi / 8); m.lathe(x, y, z + h * .765, [(w * .24, 0), (w * .21, h * .13)], 8, mat, k=.3); m.lathe(x, y, z + h * .895, [(w * .2, 0), (w * .30, h * .03), (w * .24, h * .03), (w * .2, h * .02)], 8, 'bronze'); m.lathe(x, y, z + h * .91, [(w * .17, 0), (w * .15, h * .04), (0, h * .11)], 6, '#ff9c2a')
    for s, t in ((0, 0), (1, pi / 2), (3, -pi / 2)):
        with m.at(x, y, z + h * .06, t): [m.face([(-w * .07, -w * .5 * (1 - .1 * q) - .003, h * .42 * q), (w * .07, -w * .5 * (1 - .1 * q) - .003, h * .42 * q), (w * .07, -w * .5 * (1 - .1 * q) - .001, h * .42 * q + h * .075), (-w * .07, -w * .5 * (1 - .1 * q) - .001, h * .42 * q + h * .075)], DARK) for q in ((.05, .36, .68) if s == 0 else (.36, .68))]
def laodicea():
    """Laodicea by the sea: a round harbour between white moles, a light tower, the four-way arch with its dome, and wine terraces climbing behind"""
    m = Model('laodicea'); m.smooth = 80; hx, hy, hr = -.40, -.12, .335; G = .045; W = .012
    _seaplate(m, _ring(.62, .88, 40, .84, .03, 61, -.42, -.0), W - .001)
    arc = [(hx + cos(a) * hr, hy + sin(a) * hr) for a in [(1.22 - 2.44 * i / 14) for i in range(15)]]
    land = _spline([(-.40, -.52), (-.40, -.66), (-.27, -.80), (-.02, -.865), (.35, -.885), (.72, -.81), (.92, -.58), (.99, -.15), (.985, .30), (.91, .66), (.62, .84), (.22, .88), (-.10, .86), (-.33, .78), (-.40, .60), (-.335, .42), (-.29, .30)], 3)[:-1] + arc
    sea = lambda x, y: x < .0 and y > -.79 and y < .8
    _shore(m, land, -.002, G, 'westCoast', lambda x, y: 'limestone' if math.hypot(x - hx, y - hy) < hr + .03 else 'rockpale' if sea(x, y) else 'westCoast', lambda x, y: .004 if math.hypot(x - hx, y - hy) < hr + .03 else .05 if sea(x, y) else .05, .4, .8)
    m.water([(hx + cos(a) * (hr + .01), hy + sin(a) * (hr + .01)) for a in [2 * pi * i / 28 for i in range(28)]], W + .004, 'westHarbour')
    # moles, light tower, boom tower
    N = [(hx + cos(a) * (hr + .012), hy + sin(a) * (hr + .012)) for a in [1.20 + 1.52 * i / 9 for i in range(10)]]; S = [(hx + cos(a) * (hr + .012), hy + sin(a) * (hr + .012)) for a in [-1.20 - 1.52 * i / 9 for i in range(10)]]
    _mole(m, N[::-1], W - .006, .046, .062); _mole(m, S, W - .006, .046, .062); _lighthouse(m, N[-1][0] - .008, N[-1][1] - .012, W + .02, .46); _twr(m, S[-1][0] - .004, S[-1][1] + .012, W + .01, .088, .17, 'limestone', n=2, mh=.024, k=.4); _dome(m, S[-1][0] - .004, S[-1][1] + .012, W + .178, .028, .022, 'limewash', 8, .012, False) if False else None
    for i in range(16): a = (1.25 + 1.5 * rnd(i, 1)) * (1 if i % 2 else -1); r = hr + .062 + .025 * rnd(i, 2); _blob(m, hx + cos(a) * r, hy + sin(a) * r, 0, .024 + .018 * rnd(i, 3), .038, 'rockpale', i, 5)
    # quay and streets
    q = [(hx + cos(a) * (hr + .09), hy + sin(a) * (hr + .09)) for a in [1.12 - 2.24 * i / 12 for i in range(13)]]
    for (a, b), (c, d) in zip(zip(arc[1:-1], arc[2:-1]), zip(q, q[1:])): m.face([(*a, G + .005), (*b, G + .005), (*d, G + .005), (*c, G + .005)], 'westPave', k=.3)
    sy = -.12; m.box(.48, sy, G - .003, .94, .115, .009, 'westPave', k=.3); m.box(.36, -.12, G - .003, .115, 1.34, .0085, 'westPave', k=.3)
    F = ['westF_white', 'westF_white', 'westF_cream', 'westF_white']; kw = dict(tiles=.13, courts=.24, floor='limewash', lot=.125)
    # the four-way arch
    with m.at(.36, sy, G):
        w = .20; h = .17; m.box(0, 0, 0, w * 1.18, w * 1.18, .012, 'westMarble', 'westPave', k=.3)
        for i in range(4):
            with m.at(0, 0, .012, i * pi / 2): m.slab(rect(-w / 2, 0, w / 2, h), [rarch(w * .50, h * .78 - w * .25, 8)], .034, 'westMarble', k=.3, jamb='goldpale') if False else None
            with m.at(0, 0, .012, i * pi / 2):
                with m.at(0, -w / 2, 0): m.slab(rect(-w / 2 + (.036 if i % 2 else 0), 0, w / 2 - (.036 if i % 2 else 0), h), [rarch(w * .50, h * .78 - w * .25, 8)], .036, 'limewash', k=.3, jamb='goldpale')
                O = rarch(w * .50, h * .78 - w * .25, 8)[1:-1]; m.tube([(p * 1.1, -w / 2 - .002, r * 1.03) for p, r in O], .006, 'westMarble', 4)
                for s in (-1, 1): _collite(m, s * w * .385, -w / 2 - .020, 0, h, .0095, '#e2a48c', 7, 'westMarble'); 
                m.box(0, -w / 2 - .014, h, w * .96, .044, .018, 'westMarble', k=.2); z = h + .018; m.face([(-w * .47, -w / 2 - .034, z), (w * .47, -w / 2 - .034, z), (0, -w / 2 - .034, z + .052)], 'westMarble', k=.2); m.face([(-w * .30, -w / 2 - .0385, z + .007), (w * .30, -w / 2 - .0385, z + .007), (0, -w / 2 - .0385, z + .040)], '#2b6ea0'); [m.face(f if s > 0 else f[::-1], 'westTile', k=.16) for s in (-1, 1) for f in [[(s * w * .49, -w / 2 - .036, z), (s * w * .49, 0, z), (0, 0, z + .054), (0, -w / 2 - .036, z + .054)]]]
        m.box(0, 0, h + .012, w * .78, w * .78, .062, 'limewash', k=.3); m.box(0, 0, h + .074, w * .84, w * .84, .012, 'westMarble', k=.2); _dome(m, 0, 0, h + .086, w * .355, w * .30, 'westTilePale', 14, .020, drummat='westMarble')
    for x0, x1, n in ((.04, .21, 4), (.51, .93, 7)): _portico(m, x0, sy + .060, x1, sy + .060, G, n, .085, .0068, .032, 'westMarble'); _portico(m, x1, sy - .060, x0, sy - .060, G, n, .085, .0068, .032, 'westMarble')
    for i, (x, y, w, d) in enumerate(((.145, .02 + .035, .24, .16), (.145, -.285, .24, .15), (.575, .05, .27, .16), (.845, .05, .21, .16), (.585, -.295, .28, .16), (.855, -.29, .20, .15), (.155, -.47, .25, .16), (.145, -.665, .28, .17), (.56, -.50, .24, .18), (.82, -.475, .22, .17), (.545, -.70, .22, .15), (-.20, -.60, .17, .16), (.15, .22, .25, .12), (.575, .22, .25, .11), (-.115, .27, .2, .13))): _block(m, x, y, w, d, G, .12, F, 191 + i, 0, **kw)
    # warehouses on the quay
    for i, a in enumerate((.86, .50, -.50, -.86)): _vault(m, hx + cos(a - .15) * (hr + .125), hy + sin(a - .15) * (hr + .125), hx + cos(a + .15) * (hr + .125), hy + sin(a + .15) * (hr + .125), G, .075, .06, 'limewash', 'westF_white', n=3, seed=i)
    # wine terraces
    for i in range(4):
        y0 = .335 + .125 * i; z = G + .045 * i; P = [(-.06 + .05 * i + (.0 if i else -.05), y0), (.93 - .05 * i, y0), (.90 - .10 * i, min(.845, y0 + .30)), (.62 - .05 * i, .855), (.10 + .05 * i, .865), (-.20 + .07 * i, .80)]
        m.prism([(x + .0, y) for x, y in P], z - .004, .05, 'rockpale', 'westRed' if False else 'earth', k=.35)
        for j in range(2): y = y0 + .030 + .047 * j; _hedge(m, P[0][0] + .03, y, P[1][0] - .05, y, z + .045, .0150, 'vine', i * 9 + j, step=.036, h=1.7)
    _house(m, .34, .80, G + .18, .17, .09, .10, 'westF_white', 0, 5, 'tile'); _house(m, .50, .79, G + .18, .10, .09, .07, 'westF_cream', 0, 6, 'flat', floor='limewash')
    for i, (x, y, z) in enumerate(((.62, .78, .18), (.22, .80, .18), (-.14, .70, .05), (-.24, .62, 0), (-.28, .48, 0), (.90, .60, .0), (.95, .25, 0), (-.06, -.80, 0), (.345, -.82, 0), (.72, -.74, 0), (.90, -.64, 0), (-.25, -.72, 0), (.34, -.62, 0), (-.20, .74, 0), (.70, .82, 0))): _tree(m, x, y, G + z, .11 + .04 * rnd(i, 3), ('olive', 'westLeafA', 'olive', 'pomegranate')[i % 4], i, 2 if i % 5 == 0 else 1)
    for i, (x, y, z) in enumerate(((.42, .81, .18), (.27, .33, 0), (.455, .33, 0), (-.03, .40, 0), (.45, -.80, 0))): _cypress(m, x, y, G + z, .17, i)
    _plot(m, .53, -.815, .24, .065, G, 'vine', 'earth', 5, 3); _plot(m, .16, -.825, .18, .06, G, 'greenfield', 'earth', 4, 4)
    # ships and life
    _ship(m, -.46, -.05, W - .010, .26, .5); _ship(m, -.34, -.27, W - .010, .22, 2.8, 'silkred', furled=True); _ship(m, -.20, .0, W - .010, .20, 1.75, furled=True, stripe='#2b6ea0'); _ship(m, -.80, -.40, W - .010, .26, .45, 'westStripeB'); _ship(m, -.72, .50, W - .010, .23, -.5)
    _crowd(m, [(hx + cos(a) * (hr + .05), hy + sin(a) * (hr + .05)) for a in (.95, .6, .33, .05, -.2, -.55, -.9)], G + .005, .058, 3); [jar(m, hx + cos(a) * (hr + .035), hy + sin(a) * (hr + .035), G + .005, .034) for a in (.42, .47, .52, -.33, -.38)]; _crowd(m, [(.06, -.13), (.56, -.10), (.70, -.13), (.37, -.33), (.35, .12), (.36, -.56)], G + .006, .058, 8); _camel(m, .62, sy - .01, G + .006, pi, .66, 'silkpurple'); [_folk(m, x, y, z, 1, .055, load='pomegranate') for x, y, z in ((.3, .405, G + .045), (.66, .53, G + .09))]
    return m, 1024
def antarados():
    """Antarados and its island: Phoenician sea walls of giant blocks round a crowded town, ships in the strait, and the dyers' vats with purple cloth drying"""
    m = Model('antarados'); m.smooth = 80; G = .045; W = .012
    _seaplate(m, _ring(.80, .90, 44, .84, .03, 71, -.235, 0), W - .001)
    land = _spline([(.16, -.84), (.42, -.89), (.76, -.82), (.94, -.60), (.99, -.1), (.98, .36), (.87, .70), (.60, .86), (.26, .87), (.17, .74), (.25, .54), (.22, .36), (.30, .20), (.29, .02), (.20, -.14), (.24, -.30), (.13, -.48), (.11, -.68), (.16, -.84)], 2)[:-1]
    sea = lambda x, y: x < .33 and y > -.80 and y < .84; _shore(m, land, -.002, G, 'westCoast', lambda x, y: 'rockpale' if sea(x, y) else 'westCoast', lambda x, y: .035 if sea(x, y) else .05, .4, .8)
    for i, (x, y) in enumerate(land[18::2]): _blob(m, x - .03, y + .05, 0, .035 + .02 * rnd(i, 3), .045, 'rock', i, 5)
    # the island: rock, giant walls, a double harbour cut into its east side
    ix, iy = -.44, .10; rx, ry = .43, .40; isl = [(x, y) for x, y in _ring(rx, ry, 26, .9, .04, 7, ix, iy)]
    notch = [(.005, .205), (-.16, .20), (-.17, .125), (-.02, .115), (-.02, .085), (-.17, .075), (-.16, -.005), (.005, -.01)]
    ring = [p for p in isl if not (p[0] > -.15 and -.045 < p[1] < .245)]; k = max(range(len(ring)), key=lambda i: math.hypot(ring[i][0] - ring[i - 1][0], ring[i][1] - ring[i - 1][1])); ring = ring[k:] + ring[:k]; out = [(p[0] - .02, p[1]) for p in notch[::-1]]; full = ring + out
    _shore(m, [(ix + (x - ix) * 1.0, iy + (y - iy) * 1.0) for x, y in full], -.002, G + .012, 'packed', lambda x, y: 'limestone' if x > -.2 and -.03 < y < .22 else 'rock', lambda x, y: .004 if x > -.2 and -.03 < y < .22 else .05, .4, .5); I = G + .012
    for i in range(18): a = 2 * pi * i / 18 + .2; x, y = ix + cos(a) * (rx + .045), iy + sin(a) * (ry + .045); (_blob(m, x, y, 0, .035 + .025 * rnd(i, 3), .05, 'rock', i, 5) if not (x > -.05 and -.05 < y < .25) else None)
    L = [(ix + (x - ix) * .955, iy + (y - iy) * .955) for x, y in ring]; _wall(m, L, I - .03, .205, .046, 'westCyclop', step=.078, mh=.030, k=.62, walk='paving')
    for i in range(0, len(L), 4): a = math.atan2(L[i][1] - iy, L[i][0] - ix); _twr(m, L[i][0], L[i][1], I - .03,   .105, .285, 'westCyclop', turn=a + pi / 2, n=3, mh=.028, k=.62, roof='paving')
    _twr(m, L[-1][0], L[-1][1], I - .03, .105, .285, 'westCyclop', n=3, mh=.028, k=.62, roof='paving')
    F = ['westF_honey', 'westF_rose', 'westF_cream', 'westF_ochre', 'westF_honey']
    inn = lambda x, y: ((x - ix) / (rx - .085)) ** 2 + ((y - iy) / (ry - .085)) ** 2 > 1 or (x > -.235 and -.06 < y < .25)
    for i, (x, y, w, d) in enumerate(((-.66, .10, .20, .34), (-.45, .215, .19, .30), (-.45, -.095, .19, .26), (-.26, .31, .16, .14), (-.27, -.12, .15, .16), (-.45, .0 + .05, .0, .0))): (_block(m, x, y, w, d, I, .185 - .02 * (i % 2), F, 211 + i, 0, lot=.105, tiles=.14, courts=.1, awn=None) if w else None)
    # the island's temple on its crag
    m.box(-.45, .425, I, .17, .10, .09, 'westCyclop', 'paving', k=.4); _house(m, -.45, .425, I + .09, .10, .07, .10, 'westF_cream', 0, 3, 'flat', extra=False); merlons(m, -.50, -.40, .395, I + .19, 4, .028, .016, 'goldpale', True)
    # quays and ships
    _ship(m, -.115, .165, W - .010, .18, pi, 'westPurple', furled=True); _ship(m, -.095, .035, W - .010, .17, 0, furled=True); _ship(m, .085, -.11, W - .010, .28, 1.2, 'westPurple'); _ship(m, .06, .40, W - .010, .24, -2.0, 'westStripeP'); _ship(m, -.62, -.60, W - .010, .27, .35, 'westPurple'); _ship(m, -.18, -.66, W - .010, .20, 2.6)
    _crowd(m, [(-.20, .22), (-.215, .10), (-.08, .10), (-.21, .0)], I, .055, 3); m.box(.155, -.02, W - .004, .22, .05, .035, 'timber', 'timberpale', k=.2); [_post(m, .07 + .05 * i, -.02 + s * .028, 0, .065, .006, 'timber', 4) for i in range(4) for s in (-1, 1)]
    # the dye works on the mainland shore
    dx, dy = .50, -.52; m.box(dx, dy, G - .003, .62, .50, .008, 'paving', k=.3); dye = ('#5a1a86', '#7d1f5e', '#a3205a', '#4a1676', '#8a2a9a', '#5a1a86')
    for j in range(3):
        for i in range(4): x, y = dx - .225 + .088 * i, dy - .17 + .085 * j; m.lathe(x, y, G, [(.036, 0), (.037, .026), (.029, .026), (.029, .018)], 9, 'goldpale', k=.15); m.lathe(x, y, G + .0195, [(.0295, 0), (0, 0)], 9, dye[(i * 2 + j) % 6])
    def line(x0, y, x1, z, n, seed, h=.095):
        """a washing line of dyed cloth"""
        W = (x1 - x0) / n; [_post(m, x, y, z, h + .014, .005, 'timber', 4) for x in (x0, (x0 + x1) / 2, x1)]; m.tube([(x0, y, z + h), (x1, y, z + h)], .003, 'timber', 3)
        for i in range(n):
            a, b = x0 + W * (i + .08), x0 + W * (i + .92); d = h * (.62 + .25 * rnd(i, seed)); mt = ('westPurple', 'westPlum', 'westPurple', '#a3205a', 'westPurple')[int(rnd(i, seed + 2) * 5)]; s = .012 * (rnd(i, seed + 3) - .2); m.both([(a, y - .004, z + h), (b, y - .004, z + h), (b, y - .007 - s, z + h - d * .5), (a, y - .007 - s, z + h - d * .5)][::-1], mt, k=.2); m.both([(a, y - .007 - s, z + h - d * .5), (b, y - .007 - s, z + h - d * .5), (b, y - .004 + s, z + h - d), (a, y - .004 + s, z + h - d)][::-1], mt, k=.2)
    line(.225, -.395, .575, G, 6, 1); line(.225, -.325, .575, G, 6, 4); line(.60, -.72, .80, G, 4, 7); line(.60, -.645, .80, G, 4, 9); line(.28, -.795, .56, G, 5, 12)
    for i, (x, y) in enumerate(((.635, -.52), (.72, -.52))): m.lathe(x, y, G, [(.036, 0), (.030, .05), (.022, .05), (.02, .04)], 8, 'bakedbrick', k=.15); m.lathe(x, y, G + .041, [(.021, 0), (0, 0)], 8, '#5a1a86'); m.face([(x - .010, y - .0365, G), (x + .010, y - .0365, G), (x + .010, y - .0345, G + .02), (x - .010, y - .0345, G + .02)], '#ff8a22')
    for i, (x, y, r) in enumerate(((.170, -.62, .042), (.195, -.55, .034), (.165, -.69, .030))): _blob(m, x, y, G - .006, r, r * .62, '#e8d3d8' if i % 2 else '#d9b8c4', i, 7)   # heaps of murex shells
    _block(m, .84, -.45, .15, .30, G, .12, F, 231, 0, lot=.12, tiles=.5, courts=0)
    [_folk(m, x, y, G + .005, c, .060, c, arm=True, load=l) for x, y, c, l in ((.235, -.64, 1, None), (.41, -.645, 3, None), (.50, -.60, 0, 'adobered'), (.60, -.46, 2, None), (.68, -.59, 3, None), (.30, -.455, 1, 'westPurple'), (.47, -.74, 4, 'westPurple'))]
    # the walled town behind, and the temple that stands in its pool (as at Amrit near by)
    _block(m, .45, .0, .24, .19, G, .13, F, 241, 0, lot=.115, tiles=.35, courts=.2); _block(m, .74, -.09, .26, .26, G, .13, F, 242, 0, lot=.12, tiles=.35, courts=.25); _block(m, .80, .16, .24, .16, G, .12, F, 243, 0, lot=.12, tiles=.35, courts=.2); _block(m, .44, -.20, .22, .10, G, .11, F, 244, 0, lot=.11, tiles=.3, courts=0)
    px, py = .56, .46; w, d = .40, .32; m.box(px, py, G, w + .10, d + .10, .024, 'goldworn', 'paving', k=.3); z = G + .024
    for i in range(4):
        a, b = (w, d) if i % 2 == 0 else (d, w)
        with m.at(px, py, z, i * pi / 2): m.face([(-a / 2 + .02, -b / 2 + .02, .0045), (a / 2 - .02, -b / 2 + .02, .0045), (a / 2 - .02, b / 2 - .02, .0045), (-a / 2 + .02, b / 2 - .02, .0045)], 'westHarbour', k=.5) if i == 0 else None; m.box(0, -b / 2 + .010, 0, a, .020, .014, 'goldpale', k=.2)
        if i in (1, 2, 3):
            with m.at(px, py, z, i * pi / 2): n = 6; [m.box(-a / 2 + .012 + (a - .024) * j / (n - 1), -b / 2 - .012, 0, .018, .018, .088, 'goldpale', k=.2) for j in range(n)]; m.box(0, -b / 2 - .020, .088, a + .075, .050, .014, 'gold', k=.3); merlons(m, -a / 2, a / 2, -b / 2 - .038, .102, 7, .020, .012, 'goldpale', True)
    m.box(px, py, z, .10, .09, .05, 'rock', k=.3, taper=.84); m.box(px, py, z + .05, .088, .080, .012, 'goldpale', k=.2); m.box(px, py, z + .062, .074, .068, .10, 'goldworn', k=.3); m.box(px, py - .0345, z + .066, .042, .006, .072, DARK); m.box(px, py, z + .162, .088, .082, .014, 'goldpale', k=.2); merlons(m, px - .042, px + .042, py - .034, z + .176, 4, .022, .012, 'goldpale', True); merlons(m, px - .042, px + .042, py + .034, z + .176, 4, .022, .012, 'goldpale', True)
    for i, (x, y) in enumerate(((.30, .44), (.27, .62), (.34, .76), (.52, .80), (.70, .77), (.84, .62), (.88, .46), (.92, .33), (.60, .20), (.36, .24), (.94, -.25), (.90, .0), (.90, -.68), (.72, -.80), (.19, -.79), (.45, .73))): _tree(m, x, y, G, .11 + .04 * rnd(i, 3), ('olive', 'westLeafA', 'olive', 'pomegranate', 'westLeafB')[i % 5], i, 2 if i % 5 == 0 else 1)
    for i, (x, y) in enumerate(((.33, .33), (.79, .33), (.62, .07), (-.28, .02))): _palm(m, x, y, G if i < 3 else I, .22 + .03 * (i % 2), i)
    _crowd(m, [(.50, .275), (.60, .27), (.55, -.13), (.59, .05), (.60, -.03)], G, .058, 9); _camel(m, .60, -.26, G, 1.4, .68, 'westPurple'); _quadruped(m, .36, .15, G, .3, 1, '#8b7d70', load='westPurple')
    return m, 1024
