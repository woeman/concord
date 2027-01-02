"""Roman Syria's building kit: the surfaces and the pieces every Palmyra model shares, so that one hand seems to have built them all.
Blender's axes: x right, y AWAY from the viewer (the board is seen from -y, the south, from about 45 degrees up), z up. A model fills about -1..1.
Animals, people, fields and rocks come from the Lebanon and Turkey maps (branch claude/project-thread-jerx67)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../iran/build/models'))
from kit import *
import textures as tx

_box = Model.box
def _uneven(s, x, y, z, w, d, h, *a, **k): s.boxes = getattr(s, 'boxes', 0) + 1; return _box(s, x, y, z, w, d, h + .0004 * (s.boxes % 6), *a, **k)  # no two tops at one height: faces that share a plane bake black
Model.box = _uneven
DARK = '#2b1f1c'
SILK = ['#b3163c', '#e8a21c', '#1f9d9c', '#6a2383', '#2b4a9b', '#f0e2c4']   # crimson, saffron, turquoise, purple, indigo, undyed
CLOTHES = ['#b3163c', '#f0e2c4', '#1f8f92', '#6a2383', '#c9973a', '#2f4f93']

def _paint(size, base, seed, amount=.16): return tx.plaster(size, base, seed, amount, 120)
def rooftiles(size, base, dark, n, seed):
    """Roman roofing: flat tegulae with a round imbrex over every joint"""
    from PIL import ImageDraw
    S = size * 2; im = Image.new('RGB', (S, S), dark); d = ImageDraw.Draw(im); w = S / n; r = np.random.default_rng(seed)
    for j in range(n):
        for i in range(n):
            c = tx._rgb(base) * (.82 + .32 * r.random()); x, y = i * w, j * w; d.rectangle([x, y + 3, x + w, y + w - w * .07], fill=tuple(np.clip(c * .8, 0, 255).astype(int)))
            for q in range(4): f = .74 + .5 * math.sin((q + .7) / 4.4 * math.pi); d.rectangle([x + w * (.0 + q * .11), y + 1, x + w * ((q + 1) * .11), y + w - w * .05], fill=tuple(np.clip(c * f, 0, 255).astype(int)))
    return tx._tint(im.resize((size, size), Image.LANCZOS), seed, .28)
def silk(size, a, b, gold, seed):
    """patterned silk: roundels in rows, as on the Chinese damask and Persian weaves found in Palmyra's tombs (a pattern of our own)"""
    from PIL import ImageDraw
    S = size * 2; im = Image.new('RGB', (S, S), a); d = ImageDraw.Draw(im); n = 4; u = S / n
    for j in range(-1, n + 1):
        for i in range(-1, n + 1):
            x, y = (i + (.5 if j % 2 else 0)) * u, (j + .5) * u; d.ellipse([x - u * .36, y - u * .36, x + u * .36, y + u * .36], fill=gold); d.ellipse([x - u * .3, y - u * .3, x + u * .3, y + u * .3], fill=b); tx._star(d, x, y, u * .24, 8, .55, gold)
    return tx._tint(im.resize((size, size), Image.LANCZOS), seed, .2)
def surfaces(out):
    """every surface by name. Blocks are large on purpose: they must read when the model is an inch wide"""
    n = 512; A, P, R, B = tx.ashlar, tx.plaster, tx.rock, tx.brick
    S = {
        # Palmyra's own stone: warm gold, paler where it is dressed, rose in the joints
        'gold': lambda: A(n, '#e3b777', '#9a6b43', 8, .2, 201), 'goldbig': lambda: A(n, '#dfae6c', '#8d5f3b', 5, .22, 202), 'goldpale': lambda: A(n, '#f0d3a0', '#b98a5b', 7, .13, 203), 'goldplain': lambda: P(n, '#ecc78e', 204, .2, 160), 'goldworn': lambda: A(n, '#cf9c5f', '#7f5537', 9, .36, 205),
        'paving': lambda: A(n, '#e9cfa2', '#a98258', 6, .17, 206), 'sandfloor': lambda: P(n, '#dfb07c', 207, .4), 'rosesand': lambda: P(n, '#d79a76', 208, .4), 'packed': lambda: P(n, '#c99868', 209, .5),
        # the rest of Syria
        'basalt': lambda: A(n, '#565059', '#26232a', 8, .3, 210), 'basaltbig': lambda: A(n, '#5e5861', '#28252c', 5, .28, 211), 'basaltplain': lambda: P(n, '#4f4a52', 212, .36, 200), 'lava': lambda: R(n, '#3f3b43', '#6b636a', '#1f1d22', 213, .14),
        'gypsum': lambda: A(n, '#f4ead4', '#bda98a', 7, .1, 214), 'limestone': lambda: A(n, '#e6dcc4', '#a1937a', 8, .15, 215), 'greylime': lambda: A(n, '#c3b9a4', '#7c7263', 8, .22, 216), 'banded': lambda: tx.banded(n, ['#ead9b6', '#4d474e'], 8, '#8a7560', 217),
        'adobe': lambda: B(n, '#c9965f', '#9a6c42', 7, 16, .26, 218), 'adobeplain': lambda: P(n, '#cfa06b', 219, .36), 'adobepale': lambda: P(n, '#e6c898', 220, .26), 'adobered': lambda: P(n, '#b9744b', 221, .34), 'bakedbrick': lambda: B(n, '#bd7a4c', '#80502f', 8, 20, .28, 222),
        'limewash': lambda: P(n, '#f3e9d3', 223, .16, 160), 'plasterred': lambda: P(n, '#a63a2c', 224, .24, 100), 'plasterochre': lambda: P(n, '#dca34a', 225, .24, 100),
        'redtile': lambda: rooftiles(n, '#c0653c', '#6e3321', 9, 226), 'palmthatch': lambda: tx.leaves(n, '#b9995c', '#dcc283', '#7d6237', 227),
        # ground and rock
        'rock': lambda: R(n, '#cf9f72', '#edc99a', '#94664a', 230, .14), 'rockrose': lambda: R(n, '#bf7f62', '#e0a98a', '#82503f', 231, .14), 'rockpale': lambda: R(n, '#dcc7a0', '#f3e4c4', '#a48d6b', 232, .12), 'cliff': lambda: R(n, '#c9ae86', '#e8d3ab', '#8f7656', 233, .2), 'scoria': lambda: R(n, '#7c4338', '#a8614b', '#4a2724', 234, .16),
        'greenfield': lambda: tx.leaves(n, '#6f9a3c', '#a3c255', '#466b29', 235), 'barley': lambda: tx.leaves(n, '#d2b258', '#edd588', '#a3823a', 236), 'vine': lambda: tx.leaves(n, '#5d8a38', '#97b84c', '#3a5c26', 237), 'olive': lambda: tx.leaves(n, '#7e8f5c', '#aab889', '#55653c', 238), 'palmdark': lambda: tx.leaves(n, '#3f7036', '#7aa348', '#23471f', 239), 'pomegranate': lambda: tx.leaves(n, '#4f8236', '#b5342c', '#31551f', 240), 'dry': lambda: tx.leaves(n, '#b8a466', '#d8c78e', '#83713f', 241), 'earth': lambda: P(n, '#94633f', 242, .5), 'poplar': lambda: tx.leaves(n, '#8cab4e', '#b9cf72', '#5c7a30', 243),
        'spring': lambda: tx.water(n, '#178a8f', '#8fe0d2', 244), 'euphrates': lambda: tx.water(n, '#3f7480', '#9cc4bd', 245), 'foam': lambda: tx.water(n, '#8fd0c8', '#f3fbf4', 246),
        # made things
        'leather': lambda: P(n, '#c8a678', 250, .26, 500), 'leatherdark': lambda: P(n, '#8e6442', 251, .3, 500), 'goathair': lambda: P(n, '#3b302c', 252, .5), 'timber': lambda: P(n, '#87603d', 253, .5, 1500), 'timberpale': lambda: P(n, '#b38a5a', 254, .4, 1500), 'cedar': lambda: P(n, '#8a4f31', 255, .4, 1200), 'bronze': lambda: P(n, '#c08a3e', 256, .3, 100), 'gilt': lambda: P(n, '#f2bf4a', 257, .22, 60), 'legionred': lambda: P(n, '#a81f26', 258, .2, 200),
        'silkred': lambda: silk(n, '#b3163c', '#7d0f2c', '#f0be55', 260), 'silkblue': lambda: silk(n, '#1f8f92', '#15606e', '#f3dfae', 261), 'silkgold': lambda: silk(n, '#e5a021', '#b3163c', '#fff0c8', 262), 'silkpurple': lambda: silk(n, '#6a2383', '#45145c', '#f0be55', 263),
        'frieze': lambda: tx.arabesque(n, '#dfae6c', '#a87442', '#f8e0b0', '#c08a50', 264, 3),
    }
    os.makedirs(out, exist_ok=True); tx.surfaces(out)
    for k, f in S.items():
        p = os.path.join(out, k + '.png')
        if not os.path.exists(p): q = p + f'.{os.getpid()}.png'; f().save(q); os.replace(q, p)
    return list(S)

def rarch(w, spring, n=8, base=0, x=0):
    """a round arch, as an outline from its left foot"""
    r = w / 2; return [(x - r, base)] + [(x - r * cos(pi * i / n), spring + r * sin(pi * i / n)) for i in range(n + 1)] + [(x + r, base)]

def person(m, x, y, z, c=0, h=.085, turn=0):
    """someone at work, seen from a long way up"""
    with m.at(x, y, z, turn, h / .085):
        m.lathe(0, 0, 0, [(.02, 0), (.015, .035), (.018, .058), (.007, .066)], 8, CLOTHES[c % 6], k=.1); m.lathe(0, 0, .064, [(.006, 0), (.0105, .009), (.009, .019), (0, .024)], 8, ['#2a1c18', '#8e1f3a', '#2a1c18', '#ece2cc'][c % 4], k=.1); m.box(0, -.0085, .07, .011, .005, .011, '#b9805a')
        for q in (-1, 1): m.tube([(q * .015, 0, .057), (q * .021, -.012, .034)], .0045, CLOTHES[c % 6], 5)

def poplar(m, x, y, z, h, seed=0):
    m.tube([(x, y, z), (x, y, z + h * .3)], h * .022, 'wood', 5); [m.lathe(x + h * .022 * cos(i * 2.4 + seed), y + h * .022 * sin(i * 2.4 + seed), z + h * (.1 + .2 * i), [(h * .03, 0), (h * .09, h * .1), (h * .085, h * .22), (h * .04, h * .33), (0, h * (.36 if i < 3 else .3))], 9, 'poplar', k=h * .4, plan=lambda a, i=i: 1 + .16 * sin(a * 4 + i + seed)) for i in range(4)]

def tuft(m, x, y, z, r, seed=0, mat='dry'): m.bush(x, y, z, r, mat, seed, sq=.55, seg=7)

def beast(m, x, y, z, turn=0, k=1, c='#8a6a48', legs='#5e452e', ears=True, horns=None, mane=None, load=None, tail=True, neck=1.0, fleece=None):
    """a four-legged animal about .1 long: donkey, ox, horse, sheep or goat by its parts"""
    with m.at(x, y, z, turn, k):
        r = .017 if not fleece else .022; m.tube([(-.036, 0, .05), (-.02, 0, .053), (.012, 0, .052), (.034, 0, .054)], r, fleece or c, 9, k=.15)
        for a in (-.036, .032): m.bush(a, 0, .053 - r * .72, r * .98, fleece or c, 1, seg=8)
        for a in (-.03, .028):
            for q in (-1, 1): m.tube([(a, q * .009, .045), (a + .002, q * .010, .022), (a, q * .010, 0)], .0044, legs, 5, k=.1)
        m.tube([(.032, 0, .058), (.046, 0, .072 + .008 * neck)], .0095, fleece or c, 7, k=.1, r1=.008); m.tube([(.044, 0, .076 + .008 * neck), (.068, 0, .064 + .008 * neck)], .0082, c, 7, k=.1, r1=.0052)
        if ears: [m.tube([(.043, q * .004, .083 + .008 * neck), (.040, q * .008, .098 + .008 * neck)], .003, c, 5, r1=.001) for q in (-1, 1)]
        if horns: [m.tube([(.046, q * .005, .083 + .008 * neck), (.046, q * .018, .090 + .008 * neck), (.052, q * .022, .104 + .008 * neck)] if horns == 'ox' else [(.044, q * .004, .083 + .008 * neck), (.034, q * .012, .098 + .008 * neck), (.022, q * .02, .092 + .008 * neck)], .0032, '#e8dcc0', 5, r1=.001) for q in (-1, 1)]
        if mane: m.tube([(.026, 0, .070), (.040, 0, .090 + .008 * neck)], .005, mane, 5)
        if tail: m.tube([(-.042, 0, .056), (-.052, 0, .040), (-.052, 0, .024)], .0026, legs, 4)
        if load:
            for q in (-1, 1): m.tube([(-.026, q * .026, .050), (.020, q * .026, .050)], .014, load, 8, k=.12)
            m.box(-.003, 0, .066, .042, .04, .012, load if not load.startswith('#') else 'kilim', k=.1)

def donkey(m, x, y, z, turn=0, k=1, load=None): beast(m, x, y, z, turn, k, '#8b7d70', '#5f544c', load=load, mane='#3c342f')

def sheep(m, x, y, z, turn=0, k=.8, c='wool'): beast(m, x, y, z, turn, k, '#4a3d34' if c == 'wool' else '#e8dec8', '#4a3d34', fleece=c, tail=False, neck=.2)

def ox(m, x, y, z, turn=0, k=1.2, c='#8f5a3a'): beast(m, x, y, z, turn, k, c, '#4e3224', horns='ox', neck=0)

def boulder(m, x, y, z, r, mat='rock', seed=0, sq=.8):
    m.lathe(x, y, z - r * .1, [(r * .86, 0), (r * 1.0, r * .3 * sq), (r * .9, r * .75 * sq), (r * .55, r * 1.1 * sq), (0, r * 1.22 * sq)], 9, mat, k=.4, plan=lambda a: 1 + .2 * sin(a * 2 + seed * 1.7) + .13 * sin(a * 5 + seed * 3.1))

def oval(rx, ry, n, a0=0, x=0, y=0, wob=0, seed=0): return [(x + cos(a0 + i * 2 * pi / n) * rx * (1 + wob * (rnd(i, seed) - .5)), y + sin(a0 + i * 2 * pi / n) * ry * (1 + wob * (rnd(i, seed) - .5))) for i in range(n)]

def pool(m, pts, z=.0, edge='goldpale', water='spring', rim=.03, h=.04):
    """still water behind a kerb of cut stones"""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; m.water(pts, z + h * .62, water)
    for i in range(n): (a, b), (c, d) = pts[i], pts[(i + 1) % n]; L = math.hypot(c - a, d - b); m.box((a + c) / 2, (b + d) / 2, z, L + rim * (1.16 if i % 2 else .8), rim, h, edge, k=.2, turn=math.atan2(d - b, c - a))

def field(m, x, y, w, d, crop='greenfield', rows=7, r=.018, seed=0, z=0, sq=1.1, gap=1.6, turn=0):
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w, d, .012, 'earth', k=.4)
        for i in range(rows):
            X = -w / 2 + w * (i + .5) / rows; m.box(X, 0, .010, w / rows * .6, d * .97, .009, crop, k=.3); n = max(2, int(d / (r * gap)))
            for j in range(n): m.bush(X + (rnd(i * 31 + j, seed) - .5) * r * .4, -d / 2 + d * (j + .5) / n, .018, r * (.8 + .4 * rnd(j, i + seed)), crop, i + j, seg=5, sq=sq)

def rockbase(m, pts, h, mat='rock', out=1.12, k=.4, seed=0, top='sandfloor'):
    """a low shelf of sea rock under a plan"""
    n = len(pts); cx = sum(p[0] for p in pts) / n; cy = sum(p[1] for p in pts) / n; P = []
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        for t in (0, .5): P.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    lo = [(cx + (p[0] - cx) * out * (1 + .1 * (rnd(i, seed) - .3)), cy + (p[1] - cy) * out * (1 + .1 * (rnd(i, seed) - .3)), 0) for i, p in enumerate(P)]; up = [(p[0], p[1], h) for p in P]; N = len(P)
    ccw = sum(P[i][0] * P[(i + 1) % N][1] - P[(i + 1) % N][0] * P[i][1] for i in range(N)) > 0
    for i in range(N): j = (i + 1) % N; f = [lo[i], lo[j], up[j], up[i]]; m.face(f if ccw else f[::-1], mat, k=k)
    m.prism([(p[0], p[1]) for p in P], h - .002, .002, mat, top)

# ---------- Roman and Palmyrene building ----------
def column(m, x, y, z, h, r, mat='goldplain', cap='corinth', seg=10, console=False, base=True, statue=True, capmat=None):
    """smooth shaft, moulded base, leafy capital. console: the bracket for a citizen's statue that sticks out of Palmyra's columns two thirds up (towards -y)"""
    t = r * 2.5 if cap == 'corinth' else r * 1.3; b = r * .9 if base else 0
    if base: m.lathe(x, y, z, [(r * 1.42, 0), (r * 1.42, r * .34), (r * 1.14, r * .5), (r * 1.26, r * .76), (r, b)], seg, mat, k=.2)
    m.lathe(x, y, z + b, [(r, 0), (r * .98, (h - b - t) * .4), (r * .86, h - b - t)], seg, mat, k=.3); c = capmat or mat; u = z + h - t
    if cap == 'corinth': m.lathe(x, y, u, [(r * .86, 0), (r * 1.0, r * .12), (r * .9, r * .3), (r * 1.16, r * .95), (r * 1.02, r * 1.05), (r * 1.42, r * 1.95), (r * 1.2, r * 2.05)], seg + seg % 2, c, k=.16, plan=lambda a: 1 + .09 * cos(a * (seg // 2))); m.box(x, y, z + h - r * .5, r * 2.7, r * 2.7, r * .5, c, k=.2)
    else: m.lathe(x, y, u, [(r * .86, 0), (r * 1.3, r * .7)], seg, c, k=.2); m.box(x, y, z + h - r * .6, r * 2.7, r * 2.7, r * .6, c, k=.2)
    if console:
        q = z + h * .60; m.box(x, y - r * 1.35, q, r * 1.25, r * 1.7, r * .62, mat, k=.2); m.box(x, y - r * 1.1, q - r * .5, r * .9, r * .9, r * .5, mat, k=.2)
        if statue: m.lathe(x, y - r * 1.55, q + r * .62, [(r * .5, 0), (r * .42, r * 1.0), (r * .52, r * 1.9), (r * .18, r * 2.25), (r * .26, r * 2.55), (0, r * 2.85)], 6, 'bronze', k=.1)
def entablature(m, x0, y0, x1, y1, z, h, t, mat='goldplain', band='frieze', cornice='goldpale'):
    """architrave, carved frieze and jutting cornice, from one point to another"""
    L = math.hypot(x1 - x0, y1 - y0)
    with m.at((x0 + x1) / 2, (y0 + y1) / 2, z, math.atan2(y1 - y0, x1 - x0)): m.box(0, 0, 0, L, t, h * .4, mat, k=.4); m.box(0, 0, h * .4, L * .999, t * .94, h * .32, band, k=.16); m.box(0, 0, h * .72, L + t * .5, t * 1.5, h * .28, cornice, k=.4, bev=h * .06)
def colonnade(m, x0, y0, x1, y1, z, n, h, r, mat='goldplain', console=True, top=True, skip=(), **kw):
    """n columns in a row with what they carry"""
    for i in range(n):
        if i in skip: continue
        t = i / (n - 1); column(m, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z, h, r, mat, console=console, **kw)
    if top: entablature(m, x0, y0, x1, y1, z + h, r * 2.6, r * 2.3, mat)
def gable(m, x, y, z, w, d, h, tile='redtile', mat='goldpale', turn=0, over=.02, k=.2):
    """pitched roof with its ridge front to back, a pediment with a raked cornice at each end"""
    with m.at(x, y, z, turn):
        a, b = w / 2 + over, d / 2 + over; m.box(0, 0, 0, w + over * 2, d + over * 2, h * .1, mat, k=.3); z0 = h * .1
        m.face([(-a, b, z0), (-a, -b, z0), (0, -b, h), (0, b, h)], tile, k=k); m.face([(a, -b, z0), (a, b, z0), (0, b, h), (0, -b, h)], tile, k=k)
        for s in (-1, 1):
            e = s * (b - .022); f = [(-a * .9, e, z0), (a * .9, e, z0), (0, e, h * .93)]; m.face(f if s < 0 else f[::-1], 'frieze', k=.2); m.box(0, s * b * .0 + e + s * .004, h * .28, w * .1, .012, h * .26, mat, k=.1)
            for q in (-1, 1): p = [(q * a, e + s * .018, z0 - .001), (0, e + s * .018, h)]; m.tube([(p[0][0], p[0][1], p[0][2] + .004), p[1]], h * .055, mat, 4, k=.2)
        m.tube([(0, -b, h), (0, b, h)], h * .05, tile, 5, k=.1)
def wallbit(m, x0, y0, x1, y1, z, h, t, mat, holes=(), back=DARK, k=.45):
    """a straight wall with openings. holes: outlines in (distance along, height)"""
    L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0);
    with m.at(x0, y0, z, a): m.slab(rect(0, 0, L, h), list(holes), t, mat, k=k, back=back); m.box(L / 2, t / 2, h, L, t * 1.25, h * .05, mat, k=k)
def merlons(m, x0, x1, y, z, n, h, d, mat, stepped=False, fill=.62):
    """battlements along a wall top; stepped ones are the crow-steps of the Near East"""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; w = (x1 - x0) / n * fill
        if stepped: m.box(x, y, z, w, d, h * .42, mat, k=.3); m.box(x, y, z + h * .42, w * .62, d, h * .3, mat, k=.3); m.box(x, y, z + h * .72, w * .28, d, h * .28, mat, k=.3)
        else: m.box(x, y, z, w, d, h, mat, k=.3, bev=h * .12)
def battlement(m, x, y, z, w, d, mat, step=.07, h=.04, t=.022, turn=0, stepped=False):
    """merlons all round a flat top"""
    with m.at(x, y, z, turn):
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): merlons(m, -a / 2, a / 2, -b / 2 + t / 2, 0, max(2, round(a / step)), h, t, mat, stepped)
def tower(m, x, y, z, w, h, mat, d=None, turn=0, stepped=False, windows=1, roof=None, taper=.97):
    """a wall tower with a string course, slits and battlements"""
    d = d or w
    with m.at(x, y, z, turn):
        m.box(0, 0, 0, w * 1.08, d * 1.08, h * .1, mat, k=.4, bev=.008); m.box(0, 0, h * .1, w, d, h * .9, mat, roof or 'packed', k=.4, taper=taper); m.box(0, 0, h * .8, w * 1.05, d * 1.05, h * .05, mat, k=.4)
        for i in range(4):
            a, b = (w, d) if i % 2 == 0 else (d, w)
            with m.at(0, 0, 0, i * pi / 2): [m.box(a * (q - (windows - 1) / 2) * .36, -b / 2 * (1 - (1 - taper) * .6) - .001, h * .55, w * .09, .012, h * .15, DARK) for q in range(windows)]
        battlement(m, 0, 0, h, w * taper, d * taper, mat, step=max(.045, w / 3.2), h=h * .1 if h < .5 else .05, stepped=stepped)
def circuit(m, pts, z, h, t, mat, tw=.13, th=1.4, closed=True, skip=(), stepped=False, towers=None, rounds=()):
    """a city wall along points with battlements outside and towers at the corners. skip: stretches left open for a gate. points run ANTICLOCKWISE seen from above"""
    P = pts + ([pts[0]] if closed else [])
    for i, ((a, b), (c, d)) in enumerate(zip(P, P[1:])):
        if i in skip: continue
        L = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, (b + d) / 2, z, math.atan2(d - b, c - a)): m.box(0, 0, 0, L + t * .5, t, h, mat, 'packed', k=.45); merlons(m, -L / 2, L / 2, -t / 2 + .012, h, max(1, round(L / .066)), .034, .02, mat, stepped)
    for i in (range(len(pts)) if towers is None else towers):
        a, b = pts[i]; c, d = pts[(i + 1) % len(pts)]
        if i in rounds: m.lathe(a, b, z, [(tw * .6, 0), (tw * .56, h * th), (tw * .62, h * th), (tw * .62, h * th + .03), (tw * .5, h * th + .03), (tw * .5, h * th), (0, h * th)], 14, mat, k=.4)
        else: tower(m, a, b, z, tw, h * th, mat, turn=math.atan2(d - b, c - a), stepped=stepped)
def archway(m, x, y, z, w, h, d, mat='gold', turn=0, bays=(.5,), heights=None, attic=.2, orders=True, trim='goldpale'):
    """a Roman arch. bays: widths of the openings as parts of w, left to right; the middle one is tallest. You can see through it"""
    with m.at(x, y, z, turn):
        n = len(bays); heights = heights or [.74 if i == n // 2 else .46 for i in range(n)]; gap = (1 - sum(bays)) / (n + 1); holes, X = [], -w / 2; body = h * (1 - attic)
        for b, hh in zip(bays, heights): X += gap * w; bw = b * w; holes.append(rarch(bw, max(.02, h * hh - bw / 2), 10, 0, X + bw / 2)); X += bw
        with m.at(0, -d / 2, 0): m.slab(rect(-w / 2, 0, w / 2, body), holes, d, mat, k=.4)
        for s in (-1, 1):
            for q in holes: top = q[1:-1]; c = (q[0][0] + q[-1][0]) / 2; zc = top[0][1]; m.tube([(c + (p - c) * 1.1, s * (d / 2 + .002), zc + (zz - zc) * 1.1) for p, zz in top], w * .014, trim, 4, k=.2)
            if orders:
                X = -w / 2
                for i in range(n + 1): cx = X + gap * w / 2; column(m, cx, s * (d / 2 + w * .022), 0, body, w * .024, trim, seg=8); X += (gap + (bays[i] if i < n else 0)) * w
        m.box(0, 0, body, w * 1.05, d * 1.32, h * .05, trim, k=.3); m.box(0, 0, body + h * .05, w * .97, d * .96, h * attic * .72, mat, k=.3); m.box(0, 0, body + h * .05 + h * attic * .72, w * 1.03, d * 1.2, h * .04, trim, k=.3)
def house(m, x, y, z, w, d, h, wall='goldplain', roof='packed', turn=0, seed=0, court=False, awning=None, tiled=False, door='cedar'):
    """a town house: flat or tiled roof, low parapet, door and a few deep windows on the front and sides; court: an open yard in the middle"""
    with m.at(x, y, z, turn):
        if court:
            t = min(w, d) * .3; m.box(0, 0, 0, w * .96, d * .96, .012, 'paving', k=.3)
            for cx, cy, a, b, hh in ((0, d / 2 - t / 2, w, t, h * 1.18), (0, -d / 2 + t / 2, w, t, h), (-w / 2 + t / 2, 0, t, d - 2 * t, h * .9), (w / 2 - t / 2, 0, t, d - 2 * t, h * 1.05)): house(m, cx, cy, 0, a, b, hh, wall, roof, 0, seed + int(a * 90), tiled=tiled)
            return
        m.box(0, 0, 0, w, d, h, wall, roof, k=.36)
        if tiled: gable(m, 0, 0, h, w, d, min(w, d) * .3, 'redtile', wall, turn=pi / 2 * (w > d)) if w <= d else gable(m, 0, 0, h, d, w, d * .3, 'redtile', wall, turn=pi / 2)
        else:
            for i in range(4):
                a, b = (w, d) if i % 2 == 0 else (d, w)
                with m.at(0, 0, h, i * pi / 2): m.box(0, -b / 2 + .008, 0, a, .016, .022, wall, k=.3)
            if rnd(seed, 3) > .55: m.box(w * .2 * (1 if rnd(seed, 4) > .5 else -1), d * .16, h, w * .34, d * .42, h * .3, wall, roof, k=.3)
        for i in (0, 1, 3):
            a, b = (w, d) if i == 0 else (d, w); n = max(1, round(a / .09))
            with m.at(0, 0, 0, i * pi / 2):
                for j in range(n):
                    X = -a / 2 + a * (j + .5) / n
                    if i == 0 and j == n // 2: m.box(X, -b / 2, 0, .042, .014, min(.085, h * .6), door, k=.1); m.box(X, -b / 2 - .002, min(.085, h * .6), .06, .016, .012, 'goldpale' if wall.startswith('gold') else wall, k=.1)
                    elif rnd(j + i * 7, seed) > .25: m.box(X, -b / 2, h * .62, .022, .009, .032, DARK)
        if awning: m.both([(-w * .36, -d / 2, h * .7), (w * .36, -d / 2, h * .7), (w * .36, -d / 2 - .075, h * .5), (-w * .36, -d / 2 - .075, h * .5)], awning, k=.1)
def datepalm(m, x, y, z, h, seed=0, n=13):
    """a full date palm: curved trunk, arching fronds with a folded middle, orange dates"""
    a = seed * 2.4; b = h * .09; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * t) for t in (0, .35, .7, 1)]; m.tube(P, h * .034, 'timber', 6, r1=h * .025, k=.07); c = P[-1]
    for i in range(n):
        q = i * 2.399 + seed; tier = i % 3; L = h * (.5 + .07 * rnd(i, seed)); up = (.95, .42, -.02)[tier]; W = h * .062; o = []
        for t in (0, .3, .62, 1): r = L * t * (.92 - .1 * tier * t); o.append((c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (up * t - (1.0 + .1 * tier) * t * t), W * (.25 + .95 * sin(pi * min(1, t * .8 + .1))) * (t < .99)))
        for (x0, y0, z0, w0), (x1, y1, z1, w1) in zip(o, o[1:]):
            for s in (-1, 1): nx, ny = -sin(q) * s, cos(q) * s; m.both([(x0, y0, z0), (x1, y1, z1), (x1 + nx * w1, y1 + ny * w1, z1 - w1 * .6), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .6)] if w1 else [(x0, y0, z0), (x1, y1, z1), (x0 + nx * w0, y0 + ny * w0, z0 - w0 * .6)], 'palmdark' if tier == 2 else 'frond', k=h * .3)
    for i in range(3): q = i * 2.1 + seed; m.bush(c[0] + cos(q) * h * .07, c[1] + sin(q) * h * .07, c[2] - h * .13, h * .042, '#c96a1e', i, seg=5)
def camel(m, x, y, z, turn=0, k=1, load='silkred', c='#c08d58', lying=False, rider=None, skins=False):
    """a dromedary facing +x, about .2 long at k=1: hump, curved neck, load in silk bales, or skins: bulging waterskins"""
    with m.at(x, y, z, turn, k):
        dk = '#8d6038'; zz = .05 if lying else .105; m.tube([(-.062, 0, zz - .004), (-.03, 0, zz + .004), (.02, 0, zz + .002), (.06, 0, zz + .002)], .027, c, 8, k=.15, r1=.023); m.bush(-.06, 0, zz - .022, .026, c, 1, seg=7); m.bush(-.004, 0, zz + .012, .024, c, 2, seg=7, sq=1.1)
        if not lying:
            for a in (-.056, .05):
                for q in (-1, 1): m.tube([(a, q * .014, zz - .008), (a + .005, q * .015, .05), (a - .002, q * .015, 0)], .0085, c, 5, k=.1, r1=.006)
        else:
            for a in (-.045, .045): m.box(a, 0, 0, .05, .07, .025, dk, k=.1)
        m.tube([(.058, 0, zz), (.088, 0, zz - .006), (.108, 0, zz + .032), (.112, 0, zz + .068)], .015, c, 6, k=.1, r1=.0095); m.tube([(.106, 0, zz + .072), (.128, 0, zz + .072), (.146, 0, zz + .062)], .0115, c, 6, k=.1, r1=.007); m.tube([(-.082, 0, zz + .004), (-.092, 0, zz - .04)], .004, dk, 4)
        if load:
            for q in (-1, 1):
                if skins: m.bush(-.02, q * .036, zz - .034, .023, 'leatherdark', 1, seg=7, sq=1.2); m.bush(.022, q * .035, zz - .032, .021, 'leatherdark', 2, seg=7, sq=1.2)
                else: m.box(0, q * .037, zz - .024, .072, .026, .04, load, k=.1, bev=.006)
            m.box(0, 0, zz + .034, .062, .05, .018, 'silkgold' if skins else load, k=.1, bev=.005)
        if rider is not None: person(m, -.004, 0, zz + .05, rider, .075, pi / 2)
def tent(m, x, y, z, w=.16, d=.2, h=.1, mat='leather', turn=0, flap=True):
    """a Roman leather tent: ridge front to back, low walls, dark doorway to -y"""
    with m.at(x, y, z, turn):
        a, b, s = w / 2, d / 2, h * .3
        for q in (-1, 1): f = [(q * a, -b, s), (q * a, b, s), (0, b, h), (0, -b, h)]; m.face(f if q > 0 else f[::-1], mat, k=.14); f = [(q * a * 1.04, -b, 0), (q * a * 1.04, b, 0), (q * a, b, s), (q * a, -b, s)]; m.face(f if q > 0 else f[::-1], mat, k=.14)
        for e in (-1, 1): f = [(-a * 1.04, e * b, 0), (a * 1.04, e * b, 0), (a, e * b, s), (0, e * b, h), (-a, e * b, s)]; m.face(f if e < 0 else f[::-1], mat, k=.14)
        if flap: m.face([(-a * .3, -b - .002, 0), (a * .3, -b - .002, 0), (0, -b - .002, h * .74)], DARK); m.tube([(0, -b - .004, 0), (0, -b - .004, h * 1.08)], .004, 'timber', 4)
def banner(m, x, y, z, h, mat='legionred', w=.05, turn=0):
    """a vexillum: a square of cloth on a cross bar, gilt tip"""
    with m.at(x, y, z, turn): m.tube([(0, 0, 0), (0, 0, h)], .005, 'timber', 5); m.tube([(-w * .6, -.006, h * .9), (w * .6, -.006, h * .9)], .004, 'gilt', 4); m.both([(-w / 2, -.01, h * .9), (-w / 2, -.014, h * .56), (w / 2, -.014, h * .56), (w / 2, -.01, h * .9)], mat, k=.1); m.lathe(0, 0, h, [(.008, 0), (.012, .012), (0, .03)], 6, 'gilt')
def jar(m, x, y, z, h=.05, mat='adobered', turn=0): m.lathe(x, y, z, [(h * .1, 0), (h * .3, h * .3), (h * .34, h * .6), (h * .14, h * .84), (h * .18, h), (0, h * .97)], 8, mat, k=.1)
def ground(m, rx, ry, h, top='sandfloor', side='rock', seed=0, n=40, wob=.08, out=1.09, x=0, y=0):
    """an uneven shelf of earth for the model to stand on: never a square tile. Its edge slopes into the board"""
    P = oval(rx, ry, n, 0, x, y, wob, seed); rockbase(m, P, h, side, out, .4, seed, top); return P
