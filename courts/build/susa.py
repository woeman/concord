"""Saga IV at Susa (Shush, south-west Iran), about 1150 BC, a little after sunrise: the court before Inshushinak's temple, where the kings of Elam
stood the stone of Hammurabi's law after they had carried it off from Babylonia.
    AGORA=../../../Agora python3 susa.py <desk|phone> <height> <samples> <out.exr> [crop]

The builders and the camera are Agora's own (blender/saga-film in woeman/agora), read from a copy beside this repo and never changed. Walls are
fine reliefs of glazed and moulded brick, laid course by course; the carvings on them are in susa_relief.py. What is true and what is ours: ../NOTES.md.
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = os.environ.get('AGORA', os.path.join(HERE, '../../../Agora')); sys.path[:0] = [HERE, os.path.join(AGORA, 'blender/saga-film')]
from stage import *
import saltroad as camp, susa_relief as carve
from lastpool import smooth, quick
from scipy.ndimage import gaussian_filter
ARENA = 'sun-court'                # Agora's own camera for this match
SUN = (.52, -.55, .655)            # towards the sun: from the right and in front. susa.js must use the same
DRAFT = float(os.environ.get('DRAFT', 1)); F32 = np.float32
Z1, Z2, Z3 = 2.70, 4.66, 6.72      # the tops of the temple's two stages and of the shrine
CLAY, TURQ, WHITE, DARK, GOLD = range(5)


# ------------------------------------------------------------------ brick and glaze
def brick(name='brick', plainer=False):
    """Fired brick, honey to rose, and the glazes of Elam over it: copper turquoise, milk white, manganese black, yellow. The glaze has flaked and the clay shows."""
    k = Nodes(name); P = k.P; tone = k.attr('tone'); joint = k.attr('joint'); a = k.noise(.9, 6, .6); b = k.noise(6, 8, .68); c = k.noise(38, 5, .72)
    clay = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .45), k.math('MULTIPLY', b, .55)), .34, .66), (.430, .262, .150), (.655, .462, .290)); clay = k.mix(k.math('MULTIPLY', k.ramp(tone, .55, 1.), .50), clay, (.720, .545, .365)); clay = k.mix(k.math('MULTIPLY', k.ramp(tone, .38, .0), .50), clay, (.330, .155, .085))
    turq = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', tone, .6), k.math('MULTIPLY', b, .4)), .25, .75), (.008, .165, .185), (.030, .390, .370)); turq = k.mix(k.math('MULTIPLY', k.ramp(k.noise(1.7, 6, .6), .48, .70), .55), turq, (.110, .430, .330)); turq = k.mix(k.math('MULTIPLY', k.ramp(c, .58, .74), .30), turq, (.34, .60, .54))
    glaze = turq; bare = k.attr('glazed')
    for n_, col in (('white', (.74, .70, .58)), ('dark', (.030, .028, .034)), ('gold', (.72, .42, .075))): glaze = k.mix(k.attr(n_), glaze, k.mix(b, tuple(x * .72 for x in col), col))
    chip = k.ramp(k.math('ADD', k.math('ADD', k.math('MULTIPLY', k.noise(1.9, 9, .74), .60), k.math('MULTIPLY', tone, .11)), k.math('MULTIPLY', k.attr('wear'), .16)), .505, .522); on = k.math('MULTIPLY', bare, k.math('SUBTRACT', 1, chip)); col = k.mix(on, clay, glaze)
    col = k.mix(k.math('MULTIPLY', joint, .72), col, (.30, .215, .135))
    run = k.ramp(k.noise(2.0, 7, .66, stretch=(1, 1, .10)), .52, .80, 0, .42); col = k.mix(run, col, (.205, .130, .078))
    if not plainer: ao = k.n('AmbientOcclusion', samples=6); ao.inputs['Distance'].default_value = .16; col = k.mix(k.ramp(ao.outputs['AO'], .84, .30, 0, .70), col, (.085, .050, .032))
    up = k.sep(k.geo.outputs['Normal'])[2]; col = k.mix(k.math('MULTIPLY', k.ramp(up, .55, .95), k.ramp(k.noise(1.6, 6, .65), .38, .66, .05, .60)), col, (.60, .44, .28))
    r = k.math('ADD', k.mixv(on, .90, .24), k.math('MULTIPLY', k.math('SUBTRACT', b, .5), .30)); n = k.bump(k.math('MULTIPLY', joint, -1), .45, .010); n = k.bump(k.math('MULTIPLY', k.math('MULTIPLY', chip, bare), -1), .5, .010, n); n = k.bump(b, .28, .020, n); n = k.bump(c, .30, .006, n)
    return quick(k, k.principled(**{'Base Color': col, 'Roughness': r, 'Specular IOR Level': k.mixv(on, .22, .55), 'Normal': n}), (.46, .34, .21, 1) if not plainer else (.50, .33, .19, 1))


def paved(name='paved'):
    """Square fired bricks underfoot, polished by feet, each from its own kiln day."""
    k = Nodes(name); isl = k.geo.outputs['Random Per Island']; a = k.noise(.7, 6, .6); b = k.noise(7, 8, .68); c = k.noise(40, 5, .72)
    col = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .4), k.math('MULTIPLY', b, .6)), .34, .66), (.395, .285, .195), (.610, .475, .335)); col = k.mix(k.math('MULTIPLY', k.ramp(isl, .60, 1.), .34), col, (.70, .575, .425)); col = k.mix(k.math('MULTIPLY', k.ramp(isl, .36, .0), .34), col, (.42, .265, .180))
    col = k.mix(k.math('MULTIPLY', k.ramp(k.noise(.45, 6, .62), .50, .72), .42), col, (.66, .54, .40)); ao = k.n('AmbientOcclusion', samples=5); ao.inputs['Distance'].default_value = .12; col = k.mix(k.ramp(ao.outputs['AO'], .82, .30, 0, .6), col, (.12, .072, .044))
    n = k.bump(b, .40, .022); n = k.bump(c, .45, .007, n); n = k.bump(k.noise(1.4, 4), .25, .06, n)
    return quick(k, k.principled(**{'Base Color': col, 'Roughness': k.ramp(b, .3, .7, .72, .92), 'Specular IOR Level': .28, 'Normal': n}), (.52, .40, .275, 1))


def basalt(name='basalt', light=(.105, .108, .112), dark=(.030, .031, .035), polish=.30):
    """The black stone of the law: hard, close-grained, still with its polish."""
    k = Nodes(name); o = k.n('TexCoord').outputs['Object']; a = k.noise(3.2, 7, .6, vec=o); c = k.noise(70, 3, .7, vec=o); col = k.mix(k.ramp(a, .3, .7), dark, light); col = k.mix(k.math('MULTIPLY', k.ramp(c, .58, .74), .35), col, tuple(x * 2.2 for x in light)); col = k.mix(k.math('MULTIPLY', k.attr('sunk'), .80), col, tuple(min(1, x * 2.6) for x in light))      # dust in the cut signs
    up = k.sep(k.geo.outputs['Normal'])[2]; col = k.mix(k.math('MULTIPLY', k.ramp(up, .55, .95), .35), col, (.46, .34, .22))
    return k.finish(k.principled(**{'Base Color': col, 'Roughness': k.ramp(a, .3, .7, polish, polish + .20), 'Normal': k.bump(c, .16, .005)}))


# ------------------------------------------------------------------ a wall, course by course
def hashed(i, j, seed): return (np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453) % 1

def wallface(name, a, b, h, paint, mat, z0=0., out=1, px=.0125, seed=1, course=.092, length=.31, wear=.35, keep=None, batter=0.):
    """A brick face from a to b (x, y), h high. paint(U, Z, w) gives the relief and which glaze each point carries. It looks to the right of the way it runs (out=1)."""
    px = px * DRAFT; a, b = np.array(a, float), np.array(b, float); w = np.linalg.norm(b - a); t = (b - a) / w; n = np.array([t[1], -t[0]]) * out
    nu, nz = max(4, int(w / px)), max(4, int(h / px)); u, z = np.linspace(0, w, nu), np.linspace(0, h, nz); U, Z = np.meshgrid(u.astype(F32), z.astype(F32)); D, ink = paint(U, Z, w)
    row = np.floor((Z + z0) / course); q = U / length + .5 * (row % 2); col = np.floor(q); tone = hashed(row, col, seed); fz = np.abs(((Z + z0) / course) % 1 - .5) * 2; fu = np.abs(q % 1 - .5) * 2; jw = max(.008, px * .9); joint = np.maximum(S01((fz - 1) * course / 2 / jw + 1), S01((fu - 1) * length / 2 / jw + 1)) * .9
    ragged = fbm(U * 1.3 + seed, Z * 1.3, octaves=4, seed=seed); W = np.clip(wear + .8 * ragged + .35 * np.exp(-Z / .35) * (z0 < .3), 0, 1); D = D * (1 - W * .30) + gaussian_filter(D, .035 / px) * W * .30; D = D + (tone - .5) * .009 - joint * .006 - .018 * np.clip((fbm(U * 3 + seed, Z * 3, octaves=4, seed=seed + 9) - .42) * 5, 0, 1)
    D = D - Z * batter
    P = [a[i] + U * t[i] + D * n[i] for i in (0, 1)]; at = dict(tone=tone, joint=joint, wear=W, glazed=ink > 0, white=ink == WHITE, dark=ink == DARK, gold=ink == GOLD); at = {k: gaussian_filter(v.astype(F32), .45) if k in ('glazed', 'white', 'dark', 'gold') else v for k, v in at.items()}
    o = camp.sheet(name, P[0], P[1], Z + z0, mat, attrs=at, keep=None if keep is None else keep(U, Z, w)); 
    if out < 0: o.data.flip_normals()
    return o

S01 = lambda t: np.clip(t, 0, 1)
def plate(D, on, d): np.copyto(D, np.maximum(D, d), where=on)

def pegs(D, ink, U, Z, z, pitch=.62, size=.50, d=.05, start=0.):
    """A row of glazed wall plaques with a great knob in each, as at Chogha Zanbil: turquoise on white on black."""
    f = ((U - start) / pitch) % 1 * pitch - pitch / 2; g = Z - z; m = np.maximum(np.abs(f), np.abs(g)); s = size / 2; plate(D, m < s, d); r = np.hypot(f, g)
    ink[m < s] = DARK; ink[m < s * .88] = WHITE; ink[m < s * .76] = TURQ; ring = (r < s * .62); ink[ring] = WHITE; ink[r < s * .50] = TURQ; D[:] = np.where(r < s * .50, d + .095 * np.sqrt(np.clip(1 - (r / (s * .50)) ** 2, 0, 1)), D); ink[r < s * .13] = GOLD

def strip(D, ink, U, Z, z, h=.20, d=.035, kind='zig'):
    """A band of small glazed bricks: black and white teeth on turquoise, ruled in yellow."""
    on = (Z >= z) & (Z < z + h); v = (Z - z) / h; plate(D, on, d); ink[on] = GOLD; m = on & (v > .16) & (v < .84); vv = (v - .16) / .68
    if kind == 'zig': f = np.abs((U / .22) % 1 - .5) * 2; ink[m] = np.where(f[m] > vv[m], WHITE, DARK)
    elif kind == 'eyes':
        f = ((U / .27) % 1 - .5) * .27; r = np.hypot(f, (vv - .5) * h * .68); ink[m] = TURQ; ink[m & (r < .055)] = WHITE; ink[m & (r < .026)] = DARK
    else: ink[m] = TURQ

def plain_face(U, Z, w): return np.zeros_like(U), np.zeros(U.shape, np.int8)


def moulded(U, Z, w):
    """The temple's front: bull-men guarding palms and goddesses praying for the king, one after another, in moulded brick; a line of the king's words through them; pegs and teeth of glaze above."""
    D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); plate(D, np.minimum(U, w - U) < .10, .12); plate(D, Z < .20, .13); plate(D, (Z >= .20) & (Z < .25), .06); foot, high = .27, 1.66; flip = moulded.flip; V = w - U if flip else U
    man, lady = .92 * high, .40 * high; n = max(1, int(round((w - .15) / (man + lady)))); gap = (w - n * (man + lady)) / (n + 1)
    for i in range(n):
        x = gap + i * (man + lady + gap); m = (V > x - .1) & (V < x + man + lady + .1); j = np.nonzero(m.any(0))[0]; s = np.s_[:, j[0]:j[-1] + 1]; u, z = V[s], (Z[s] - foot) / high
        q = np.maximum(np.maximum(carve.bullman((u - x) / high - .22, z), carve.palm((u - x) / high - .55, z)), carve.goddess((u - x - man) / high - .20, z)) * high * 2.3; D[s] = np.maximum(D[s], q)
    band = (Z > foot + .475 * high) & (Z < foot + .520 * high); j = np.nonzero(band.any(1))[0]; s = np.s_[j[0]:j[-1] + 1, :]; D[s] = np.maximum(D[s], .012) - .016 * carve.wedges(U[s], Z[s], .075, .052, 5) * (D[s] < .05)
    y = foot + high * 1.02; strip(D, ink, U, Z, y + .02, .15, .06, 'zig'); pegs(D, ink, U, Z, y + .02 + .15 + .25, .60, .46, .05, start=(w % .60) / 2); strip(D, ink, U, Z, 2.42, .17, .10, 'eyes'); plate(D, Z >= 2.59, .15); return D, ink
moulded.flip = False

def buttressed(U, Z, w):
    """The second stage: tall niches in turquoise between plain piers."""
    D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); n = max(1, round(w / 1.02)); f = np.abs((U / w * n) % 1 - .5) * 2; top = Z2 - Z1
    plate(D, f > .52, .16); plate(D, (f > .40) & (f <= .52), .08); ink[(f < .40) & (Z > .16) & (Z < top - .52)] = TURQ; edge = (np.abs(f - .40) < .035) & (Z > .16) & (Z < top - .52); ink[edge] = WHITE; plate(D, Z > top - .52, .17); plate(D, Z < .16, .20)
    strip(D, ink, U, Z, top - .47, .17, .21, 'zig'); strip(D, ink, U, Z, top - .27, .15, .20, 'plain'); plate(D, Z > top - .11, .26); return D, ink

def shrine(U, Z, w):
    """The house on top, glazed from sill to roof."""
    D = np.zeros_like(U); ink = np.full(U.shape, TURQ, np.int8); h = Z3 - Z2; A = np.abs(U - w / 2); f = np.abs((A / .74) % 1 - .5) * 2; plate(D, f > .5, .10); ink[np.abs(f - .5) < .05] = WHITE; plate(D, Z < .18, .16); ink[Z < .18] = DARK
    pegs(D, ink, U, Z, h - .62, .52, .42, .12, start=(w % .52) / 2); strip(D, ink, U, Z, h - .36, .18, .14, 'zig'); on = Z > h - .16; plate(D, on, .20); ink[on] = GOLD
    dw = .52; way = (A < dw) & (Z < 1.18); fr = (A < dw + .17) & (Z < 1.35) & ~way; plate(D, fr, .18); ink[fr] = GOLD; ink[fr & (A > dw + .05) & (A < dw + .12)] = TURQ; D[way] = -.5; ink[way] = CLAY; return D, ink

def side_wall(U, Z, w):
    """The court's long wall: honey piers, turquoise fields, a row of pegs at the height of a man's eyes, and one door."""
    D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); p = 2.36; f = np.abs((U / p) % 1 - .5) * 2; pier = f > .74; field = ~pier & (Z > .42) & (Z < 2.12); plate(D, pier, .20); plate(D, Z < .34, .26); plate(D, (Z >= .34) & (Z < .42), .23); ink[field] = TURQ
    m = np.minimum((.74 - f) * p / 2, np.minimum(Z - .42, 2.12 - Z)); ink[field & (m < .10)] = WHITE; ink[field & (m < .055)] = DARK
    P = np.zeros_like(D); I = np.zeros_like(ink); L = ((U / p) % 1 - .5) * p; pegs(P, I, L, Z, 1.27, .54, .43, .05, start=-.27); on = field & (np.abs(L) < .80) & (P > 0); D[on] = P[on]; ink[on] = I[on]
    strip(D, ink, U, Z, 2.20, .20, .27, 'zig'); strip(D, ink, U, Z, 2.43, .16, .26, 'eyes'); plate(D, Z > 2.61, .32)
    if side_wall.door is not None:
        c = side_wall.door; A = np.abs(U - c); dw, dh = .62, 1.62; arch = np.where(Z < dh, A, np.hypot(A, Z - dh)); way = arch < dw; fr = (arch < dw + .24) & ~way; plate(D, fr, .30); ink[fr] = CLAY; q = fr & (arch > dw + .06) & (arch < dw + .18); ink[q] = TURQ; bead = fr & (np.abs(arch - dw - .12) < .035) & ((Z * 5) % 1 < .5); ink[bead] = WHITE
        # the door leaf: at Chogha Zanbil these were set with rods of black and white glass, slantwise
        D[way] = -.30; ink[way] = CLAY; leaf = way & (A > .02) & (A < dw - .05) & (Z > .10); r = ((Z + (A - .3) * np.sign(.5)) / .085) % 1; D[leaf] = -.27 + .02 * np.sqrt(np.clip(1 - (2 * r[leaf] - 1) ** 2, 0, 1)); ink[leaf] = np.where((((Z + (A - .3)) / .17) % 1 < .5)[leaf], WHITE, DARK); fr2 = leaf & ((np.abs(Z - .95) < .06) | (A > dw - .12) | (A < .07)); ink[fr2] = GOLD; D[fr2] = -.235
    return D, ink
side_wall.door = None


# ------------------------------------------------------------------ stones
def standing(name, w, d, h, mat, front, taper=.80, round_=.36, seed=1, lean=.5, nu=300, lit=None):
    """A stone standing by itself: w wide and d deep at the foot, its corners rounded, its top a rough half circle. front(u, v) gives the carving (metres) and what is sunk, for u -1..1 across the face and v 0..1 up it."""
    nt, nz = int(nu * 2.6 / DRAFT ** .5), int(nu * h / w * 1.0 / DRAFT ** .5); f = np.linspace(-np.pi, np.pi, 40001); e = 2 / 3.6; xs, ys = np.sign(np.sin(f)) * np.abs(np.sin(f)) ** e * w, np.sign(np.cos(f)) * np.abs(np.cos(f)) ** e * d; al = np.r_[0, np.cumsum(np.hypot(np.diff(xs), np.diff(ys)))]; th = np.interp(np.linspace(0, al[-1], nt + 1)[:-1], al, f); v = np.linspace(0, 1, nz); T, V = np.meshgrid(th, v)     # points evenly spaced round it
    tp = np.clip((V * h - (h - w * round_ * 1.5)) / (w * round_ * 1.5), 0, 1); W = w / 2 * (1 + (taper - 1) * V) * np.sqrt(np.clip(1 - tp ** 2.6, 0, 1)) + 1e-4; E = d / 2 * (1 + (taper - 1) * V * .6) * np.clip(1 - tp ** 5, 0, 1) ** .5 + 1e-4
    p = 3.6; cs, sn = np.sin(T), -np.cos(T); X = np.sign(cs) * np.abs(cs) ** (2 / p) * W; Y = np.sign(sn) * np.abs(sn) ** (2 / p) * E; u = X / (w / 2); H, sunk = front(u, V, X, V * h); face_ = S01((-sn - .30) / .25) * S01((W / (w / 2) - .15) * 5); rough = .016 * fbm(X * 2.2 + seed, V * h * 2.2, Y * 2.2, 5, seed) * (1 - face_ * .75)
    L = np.hypot(X / (W + .02) ** 2, Y / (E + .02) ** 2) + 1e-9; Y = Y - H * face_ + rough * (Y / (E + .02) ** 2) / L; X = X + rough * (X / (W + .02) ** 2) / L; X = X + .03 * lean * V * V; q = np.r_[0:nt, 0]; o = camp.sheet(name, X[:, q], Y[:, q], (V * h)[:, q], mat, attrs={'sunk': (sunk * face_)[:, q]}); return o

def written(u, z, line, size, seed, share=.95):
    """Rows of signs drawn flat, then wrapped round the stone."""
    from scipy.ndimage import map_coordinates
    st = .0045; hi = float(z.max()); a, b = np.meshgrid(np.arange(-1.02, 1.02, st, F32), np.arange(0, hi, st, F32)); g = gaussian_filter(carve.wedges(a, b, line, size, seed, share), .6); return map_coordinates(g, [z / st, (u + 1.02) / st], order=1)

def law_front(u, v, x, z):
    h = z.max(); pic = z > h * .70; q = (z - h * .705) / (h * .27); a = carve.judge(u / 1.60 * .95 + .0, q) * .62 * (q > -.04); a = np.where(q > -.05, a, 0); line = .0
    s = written(u, z, .062, .080, 8, .97); t = z < h * .685; rule = (np.abs(((u + 1) * 9) % 1 - .5) > .46) & t; return a - .010 * s * t - .004 * rule, np.where(t, np.maximum(s, rule * .5), 0)

def victory_front(u, v, x, z): h = z.max(); return carve.victory(u * .52, np.clip(z / h * 1.02, 0, 1)) * .95 - .006, np.zeros_like(u)

def boundary_front(u, v, x, z):
    """A Kassite boundary stone: the moon, the sun and the star over a ruled line, then writing."""
    h = z.max(); r = carve.Relief(u * .25, z / h * .9); y = .745
    m = np.hypot(r.u, r.z - y); th = np.arctan2(r.z - y, r.u); r.top(.016 * carve.S((.040 * (.6 + .4 * np.cos(th * 4)) - m) / .01)); q = np.hypot(r.u + .115, r.z - y + .02); q2 = np.hypot(r.u + .115, r.z - y - .010); r.top(.016 * ((q < .042) & (q2 > .034)))
    m = np.hypot(r.u - .115, r.z - y + .02); th = np.arctan2(r.z - y + .02, r.u - .115); r.top(.016 * carve.S((.042 * (.5 + .5 * np.cos(th * 8)) - m) / .01)); r.path([(-.22, .635), (.22, .635)], [.010, .010], .014)
    s = written(u, z, .070, .16, 4); t = z < h * .58; return r.h * 1.1 - .009 * s * t, s * t


# ------------------------------------------------------------------ the beasts at the stair
def make_bull(mat, seed=1):
    """A glazed bull like the one that stood at Chogha Zanbil's gate: foursquare, heavy in the neck, curls on its brow and down its chest. About 2 long, facing -y; its feet at z 0."""
    C = camp.capsule; parts = [C((0, .62, .98), (0, -.36, 1.02), .335, .375, (.92, 1, 1.02)), (C((0, -.40, 1.16), (0, -.62, 1.34), .31, .235, (.88, 1, 1)), .14), (C((0, -.30, 1.32), (0, -.42, 1.38), .16, .15), .14), (C((0, -.62, 1.00), (0, -.66, .72), .20, .10, (.8, 1, 1)), .12), (C((0, .74, 1.02), (0, .82, .92), .26, .22), .10),
        (C((0, -.72, 1.46), (0, -.92, 1.38), .165, .135, (.98, 1, 1)), .08), (C((0, -.92, 1.36), (0, -1.10, 1.22), .125, .092, (.98, 1, .95)), .05), (C((0, -1.10, 1.20), (0, -1.13, 1.18), .098, .090, (1.05, .8, .8)), .03)]
    for s in (-1, 1):
        parts += [(C((s * .19, -.44, .86), (s * .20, -.46, .46), .150, .092), .08), (C((s * .20, -.46, .46), (s * .20, -.45, .16), .088, .072), .03), (C((s * .20, -.46, .13), (s * .20, -.49, .03), .080, .100), .03), (C((s * .20, -.46, .46), (s * .20, -.47, .44), .096, .096), .03),
                  (C((s * .19, .66, .86), (s * .20, .56, .50), .200, .105), .09), (C((s * .20, .56, .50), (s * .20, .70, .40), .100, .082), .04), (C((s * .20, .70, .40), (s * .20, .68, .14), .078, .068), .03), (C((s * .20, .67, .13), (s * .20, .63, .03), .078, .098), .03),
                  (C((s * .155, -.70, 1.50), (s * .30, -.68, 1.47), .055, .042, (1, .6, 1)), .03), (C((s * .30, -.68, 1.47), (s * .37, -.69, 1.42), .044, .012, (1, .6, 1)), .02),
                  (C((s * .10, -.76, 1.60), (s * .24, -.80, 1.68), .055, .047), .03), (C((s * .24, -.80, 1.68), (s * .27, -.86, 1.84), .046, .032), .02), (C((s * .27, -.86, 1.84), (s * .205, -.90, 1.97), .031, .010), .02),
                  (C((s * .122, -.880, 1.475), (s * .128, -.895, 1.470), .042, .038), .010), (C((s * .105, -.84, 1.525), (s * .150, -.90, 1.505), .026, .018), .02), (C((s * .055, -1.155, 1.235), (s * .060, -1.160, 1.235), .026, .022), .015)]
    parts += [(C((0, .98, 1.10), (0, 1.06, .86), .045, .034), .05), (C((0, 1.06, .86), (0, 1.03, .42), .032, .030), .03), (C((0, 1.03, .42), (0, 1.02, .26), .055, .035), .03)]
    f = camp.blend(parts, .06)
    def g(x, y, z):
        d = f(x, y, z); cur = lambda a, b, r: (np.hypot((a / r) % 1 - .5, (b / r) % 1 - .5)); brow = S01((-.66 - y) / .05) * S01((z - 1.49) / .04) * S01((1.64 - z) / .03) * (np.abs(x) < .12); chest = S01((-.56 - y) / .06) * S01((1.26 - z) / .06) * S01((z - .66) / .08); mane = S01((.02 - y) / .12) * S01((z - 1.18) / .08) * S01((y + .66) / .06)
        d = d - .020 * brow * np.clip(1 - 2.2 * cur(x + .03, z, .062), 0, 1) - .024 * chest * np.clip(1 - 2.1 * cur(x + .045, z + .045 * (np.floor(x / .09 + .5) % 2), .09), 0, 1) - .018 * mane * np.clip(1 - 2.1 * cur(y, z, .10), 0, 1); rib = S01((.36 - np.abs(y - .12)) / .1) * S01(1 - np.abs(z - 1.0) / .22) * (np.abs(x) > .2); return d + .006 * rib * np.cos(y * 34) + .003 * fbm(x * 9, y * 9, z * 9, 3, seed)
    V, Q = camp.nets(g, (-.46, -1.28, -.04), (.46, 1.16, 2.02), .0165 if DRAFT < 1.5 else .026); V[:, 2] = np.maximum(V[:, 2], 0); x, y, z = V.T; e = np.hypot(y + .895, z - 1.472); eye = (np.hypot(y + .895, (z - 1.474) * 1.5) < .043) & (np.abs(x) > .112); horn = z > 1.655; hoof = (z < .115); line = S01((np.abs(z - 1.02) < .010) + 0.)
    ink = np.where(eye, WHITE, np.where(horn | hoof, GOLD, TURQ)); ink = np.where((np.hypot(y + .897, (z - 1.474) * 1.35) < .033) & (np.abs(x) > .112), DARK, ink); o = mesh('bull', V, Q, mat, smooth=True, attrs={'tone': np.full(len(V), .30, F32), 'joint': np.zeros(len(V), F32), 'wear': np.full(len(V), .05, F32), 'glazed': np.ones(len(V), F32), 'white': ink == WHITE, 'dark': ink == DARK, 'gold': ink == GOLD}); o.location = (0, 0, -600); return o


# ------------------------------------------------------------------ the grove
def cypress(seed, leaf, bark, tall=6.5, wide=.85, leaves=26000):
    """A cypress: one dark flame of close sprays, all pointing up."""
    R = rng(seed); n = leaves; h = R.random(n) ** .85; a = R.uniform(0, 6.283, n); prof = np.interp(h, [0, .06, .22, .5, .8, 1.], [.45, .78, 1., .84, .42, .03]) * wide; lump = 1 + .20 * np.sin(a * 3 + h * 14 + seed) * np.sin(a * 2 - h * 23) + .10 * R.normal(0, 1, n); r = prof * lump * (1 - .30 * R.random(n) ** 2.2)
    c = np.stack([np.cos(a) * r, np.sin(a) * r, .45 + h * (tall - .45)], -1); out = np.stack([np.cos(a), np.sin(a), a * 0], -1); u = out * R.uniform(.10, .45, n)[:, None] + np.array([0, 0, 1.]) + R.normal(0, .16, (n, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(out + R.normal(0, .35, (n, 3)), u); w /= np.linalg.norm(w, axis=1, keepdims=True); l = R.uniform(.12, .26, n)[:, None]; b = l * .20
    V = np.stack([c - u * l * .5, c + w * b, c + u * l * .6, c - w * b], 1).reshape(-1, 3); o = mesh('cypress', V, np.arange(n * 4).reshape(-1, 4), leaf, index=2); core = lathe('core', [(.02, .5), (wide * .62, 1.2), (wide * .72, tall * .3), (wide * .5, tall * .6), (.03, tall * .93)], leaf, 20, .2, seed); t = tube('bole', [(0, 0, -.2), (0, 0, .6), (0, 0, 1.2)], [.13, .11, .10], bark, 10); o = join([o, core, t], 'cypress'); o.pass_index = 2; o.location = (0, 0, -850); return o


# ------------------------------------------------------------------ the land below the high city
def land(x, y):
    """The high city stands on a mound; below it are fields, a town and the river going down to the marshes."""
    e = np.maximum(np.maximum(np.abs(x) - 17.5, y - 24), 0) + 1.6 * fbm(x * .12, y * .12, octaves=4, seed=31); s = smooth(e / 13.); z = -.14 + .05 * fbm(x * .5, y * .5, octaves=4, seed=32) - 6.2 * s + s * .25 * fbm(x * .07, y * .07, octaves=3, seed=33); return np.where(river(x, y) < 1, z - 1.1 * smooth((1 - river(x, y)) * 2.2), z)

def river(x, y): return np.abs(y - (47 + 9 * np.sin(x * .045 + .8) + 3 * np.sin(x * .11))) / 5.2

def fields(name='fields'):
    k = Nodes(name); P = k.P; z = k.sep(P)[2]; w = k.warp(P, .10, 2.2); v = k.n('TexVoronoi', feature='F1'); k.link(w, v.inputs['Vector']); v.inputs['Scale'].default_value = .16; ident = v.outputs['Color']; q = k.sep(ident); edge = k.ramp(k.voronoi(.16, 'DISTANCE_TO_EDGE', vec=w), .010, .035); a = k.noise(.9, 6, .65); g = k.noise(9, 5, .7)
    col = k.mix(k.ramp(q[0], .25, .75), (.085, .150, .040), (.200, .245, .070)); col = k.mix(k.ramp(q[1], .58, .66), col, (.520, .390, .150)); col = k.mix(k.ramp(q[2], .80, .84), col, (.300, .190, .110)); col = k.mix(k.math('MULTIPLY', a, .35), col, (.30, .24, .11)); col = k.mix(k.math('SUBTRACT', 1, edge), col, (.145, .150, .070))
    row = k.n('TexWave', wave_type='BANDS'); row.inputs['Scale'].default_value = 1.1; row.inputs['Distortion'].default_value = 1.5; k.link(P, row.inputs['Vector']); col = k.mix(k.math('MULTIPLY', row.outputs[1], .18), col, (.06, .07, .025)); high = k.ramp(k.math('ADD', z, k.math('MULTIPLY', a, 1.4)), -4.9, -3.2); earth = k.mix(k.ramp(g, .35, .65), (.360, .240, .140), (.560, .400, .245)); col = k.mix(high, col, earth); grass = k.math('MULTIPLY', k.ramp(k.noise(.6, 6, .7), .50, .66), k.ramp(z, .05, -2.5, .30, .75)); col = k.mix(grass, col, k.mix(g, (.115, .150, .045), (.225, .235, .085)))
    n = k.bump(g, .5, .03); n = k.bump(k.noise(40, 4, .7), .4, .008, n); return quick(k, k.principled(**{'Base Color': col, 'Roughness': .95, 'Specular IOR Level': .12, 'Normal': n}), (.34, .27, .14, 1))


FIRES = ((-6.1, 7.55, 0, 1.), (6.1, 7.55, 0, 1.), (-7.35, -5.0, 0, .95), (7.35, -5.0, 0, .95))      # x, y, foot, size; susa.js burns the same
BASIN = (-8.15, -6.75, -3.0, 3.9)       # x0, x1, y0, y1

def build():
    s = start(); s.cycles.max_bounces = 7; s.cycles.diffuse_bounces = 4; light_groups('day', 'fire')
    sky(SUN, strength=.72, sun=5.4, size=.012, colour=(1., .87, .68), zenith=(.13, .30, .64), horizon=(.76, .74, .70), power=.45)
    R = rng(5); m = dict(R=R, brick=brick(), paved=paved(), fields=fields(), basalt=basalt())
    m['pale'] = stone('pale', (.80, .735, .62), (.64, .565, .455), stain=(.33, .25, .17), rough=.80, dust=.16, pits=.45, island=.40, crack=.30, edge=.3); m['kerb'] = stone('kerb', (.050, .245, .235), (.014, .110, .125), stain=(.22, .15, .095), scale=1.7, rough=.36, dust=.42, pits=.9, island=.60, crack=.5, edge=.12)
    m['trim'] = stone('trim', (.68, .51, .335), (.48, .33, .20), stain=(.24, .14, .08), scale=1.3, dust=.30, pits=.6, island=.55, crack=.3); m['bed'] = stone('bed', (.42, .30, .19), (.27, .185, .115), dust=.0, pits=.3, island=0, crack=0, edge=0); m['dark'] = plain('dark', (.05, .030, .020), .95)
    bk, pv, trim = m['brick'], m['paved'], m['trim']

    # ---- the court: pale slabs in a kerb of glazed brick, and square fired bricks to the walls
    court_floor(m['pale'], m['kerb']); C, S = [], []; g = .455
    for j in range(int(-12.4 / g), int(9.6 / g) + 1):
        for i in range(-19, 20):
            x, y = (i + .5 * (j % 2)) * g, (j + .5) * g + .02
            if abs(x) > 8.75 or (abs(x) < 3.94 + g / 2 - .06 and abs(y) < 4.69 + g / 2 - .06) or (abs(x) < 4.9 and y > 7.5): continue
            if BASIN[0] - .52 < x < BASIN[1] + .52 and BASIN[2] - .52 < y < BASIN[3] + .52: continue
            C.append((x, y, -.115 + R.normal(0, .0035) )); S.append((g - .010, g - .010, .15))
    blocks('paving', C, S, pv, wear=.013, bump=.004, cuts=(5, 5, 3), seed=3, chip=.35)
    # bricks cut to fit against the kerb
    C, S = [], []
    for sg in (-1, 1):
        for y in np.arange(-4.9, 4.9, .40): C.append((sg * 4.03, y + .2, -.112)); S.append((.20, .385, .15))
        for x in np.arange(-3.9, 3.9, .40): C.append((x + .2, sg * 4.80, -.112)); S.append((.385, .24, .15))
    blocks('soldier', C, S, trim, wear=.018, bump=.005, cuts=(4, 4, 3), seed=4, chip=.4)
    for q in ((BASIN[1], 8.9, -12.6, 9.8), (-8.9, BASIN[0], -12.6, 9.8), (BASIN[0], BASIN[1], -12.6, BASIN[2]), (BASIN[0], BASIN[1], BASIN[3], 9.8)): joint_bed(*q, m['bed'], z=-.066, amp=.010)

    # ---- the steps up to the temple's sill
    C, S = [], []
    for i in range(4):
        y0 = 5.80 + i * .40; w = 3.1; cu = np.linspace(-w, w, 15) if i % 2 else np.r_[-w, np.linspace(-w, w, 15)[:-1] + w / 14, w]
        for a, b in zip(cu[:-1], cu[1:]): C.append(((a + b) / 2, y0 + .95 - .06 * i, .17 * (i + 1) - .20 + R.normal(0, .003))); S.append((b - a - .010, 1.9 - .12 * i, .36))
    blocks('sill-steps', C, S, trim, wear=.022, bump=.006, cuts=(6, 9, 5), seed=6, chip=.55); T0 = .66
    C, S = [], []
    for x in np.arange(-4.7, 4.8, .47):
        for y in np.arange(7.25, 9.8, .47): C.append((x, y, T0 - .08 + R.normal(0, .004))); S.append((.452, .452, .16))
    blocks('sill', C, S, pv, wear=.018, bump=.005, cuts=(5, 5, 3), seed=7, chip=.5)
    def low(U, Z, w): D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); strip(D, ink, U, Z, .22, .20, .03, 'eyes'); plate(D, Z > .52, .05); return D, ink
    for sg in (-1, 1): wallface('sill-face', (3.1 * sg, 7.02) if sg > 0 else (-4.93, 7.02), (4.93, 7.02) if sg > 0 else (-3.1, 7.02), T0 - .02, low, bk, -.04, seed=8 + sg); wallface('sill-end', (sg * 4.93, 7.02), (sg * 4.93, 9.7), T0 - .02, low, bk, -.04, out=sg, seed=11 + sg)

    # ---- the temple: two stages and a glazed house on top, with one stair through the middle
    X1, X2, X3, GAP = 7.35, 5.45, 2.95, 1.55; Y1, Y2, Y3 = 9.60, 13.10, 16.40
    for sg in (-1, 1):
        a, b = (GAP, X1) if sg > 0 else (-X1, -GAP); moulded.flip = sg > 0; wallface('front', (a, Y1), (b, Y1), Z1, moulded, bk, 0, px=.0085, seed=21 + sg, wear=.12); wallface('front-end', (sg * X1, Y1 - .13), (sg * X1, Y2 + .3), Z1, plain_face, bk, 0, out=sg, seed=23 + sg); wallface('well', (sg * GAP, Y1 - .13), (sg * GAP, Y2), Z1, plain_face, bk, 0, out=-sg, seed=25 + sg)
        a, b = (GAP - .2, X2) if sg > 0 else (-X2, -GAP + .2); wallface('second', (a, Y2), (b, Y2), Z2 - Z1, buttressed, bk, Z1, seed=27 + sg); wallface('second-end', (sg * X2, Y2 - .20), (sg * X2, Y3 + 3), Z2 - Z1, buttressed, bk, Z1, out=sg, seed=29 + sg, px=.02); wallface('well2', (sg * (GAP - .2), Y2 - .20), (sg * (GAP - .2), Y3), Z2 - Z1, plain_face, bk, Z1, out=-sg, seed=31 + sg)
        blocks('core', [(sg * (GAP + X1) / 2, (Y1 + Y2) / 2 + 2.1, Z1 / 2 - .10), (sg * (GAP - .2 + X2) / 2, Y2 + 3.2, (Z1 + Z2) / 2 - .10)], [(X1 - GAP - .30, Y2 - Y1 + 3.9, Z1), (X2 - GAP - .1, 6.1, Z2 - Z1)], trim, wear=.02, bump=0, cuts=(3, 3, 3))
        wallface('house-end', (sg * X3, Y3 - .11), (sg * X3, Y3 + 4), Z3 - Z2, buttressed, bk, Z2, out=sg, seed=35 + sg, px=.02)
    wallface('house', (-X3, Y3), (X3, Y3), Z3 - Z2, shrine, bk, Z2, seed=33, px=.011, wear=.05); blocks('house-core', [(0, Y3 + 2.9, (Z2 + Z3) / 2 - .06)], [(2 * X3 - .3, 4, Z3 - Z2)], m['dark'], bump=0)
    def floor(name, x0, x1, y0, y1, z, seed, hole=None):
        C, S = [], []
        xs = np.arange(x0 + .235, x1, .47) if not hole else np.concatenate([sg * np.arange(hole + .235, x1, .47) for sg in (-1, 1)])
        for x in xs:
            for y in np.arange(y0 + .235, y1, .47):
                C.append((x, y, z - .07 + R.normal(0, .004))); S.append((.455, .455, .15))
        blocks(name, C, S, pv, wear=.018, bump=.005, cuts=(4, 4, 3), seed=seed, chip=.5)
    floor('walk1', -X1 - .14, X1 + .1, Y1 - .16, Y2 + .3, Z1, 41, GAP - .03); floor('walk2', -X2 - .2, X2 + .2, Y2 - .2, Y3 + 3.2, Z2, 42, GAP - .23); floor('roof', -X3 - .2, X3 + .2, Y3 - .2, Y3 + 4, Z3, 43)
    def flight(y0, z0, z1, w, run, seed):
        n = int(round((z1 - z0) / .184)); C, S = [], []; rise = (z1 - z0) / n
        for i in range(n):
            nb = int(2 * w / .47); cu = np.linspace(-w, w, nb + 1) if i % 2 else np.r_[-w, np.linspace(-w, w, nb + 1)[:-1] + w / nb, w]     # joints broken from step to step
            for a, b in zip(cu[:-1], cu[1:]): C.append(((a + b) / 2, y0 + i * run + .55, z0 + rise * (i + 1) - .17 + R.normal(0, .003))); S.append((b - a - .008, 1.1, .34))
        blocks('flight', C, S, trim, wear=.022, bump=.006, cuts=(5, 6, 5), seed=seed, chip=.55)
    flight(9.55, T0, Z1, GAP, .30, 51); flight(13.0, Z1, Z2, GAP - .2, .30, 52)
    # low walls beside the upper flight, and the bronze horns of the house: Ashurbanipal's men boasted of breaking such horns from it
    bronze = metal('bronze', (.66, .40, .15), (.13, .19, .14), .30, .45); m['bronze'] = bronze
    def horn(x, y, z, k_, way, turn=0.):
        t = np.linspace(0, 1, 26); a = -.20 + 2.05 * t; px_ = way * .62 * (np.cos(-.20) - np.cos(a) * 1.0) * 0 + way * (.10 + .52 * np.sin(np.pi * t * .72) - .10 * t); pz = 1.18 * t; o = tube('horn', np.stack([x + px_ * k_, y + 0 * t, z + pz * k_], -1), (.145 * (1 - t) ** .75 + .008) * k_, bronze, 22); return o
    for x, y in ((X3 - .15, Y3 + .1), (X3 - .15, Y3 + 3.2)):
        for sg in (-1, 1): horn(sg * x, y, Z3 - .02, 1.10, sg); blocks('socket', [(sg * (x + .10), y, Z3 + .04)], (.46, .46, .16), bronze, wear=.03, bump=.002)
    # stepped battlements along the stages
    def merlons(xs, y, z, k_, seed, along='x'):
        C, S = [], []
        for q in xs:
            for i, (w, h) in enumerate(((.62, .17), (.40, .16), (.19, .15))): p = (q, y) if along == 'x' else (y, q); C.append((*p, z + (.085, .25, .405)[i] * k_)); S.append((w * k_, .40 * k_, h * k_) if along == 'x' else (.42 * k_, w * k_, h * k_))
        return blocks('merlon', C, S, trim, wear=.016, bump=.004, cuts=(5, 4, 4), seed=seed, chip=.55)
    for sg in (-1, 1): merlons([sg * x for x in np.arange(GAP + .40, X1 + .1, .80)], Y1 - .02, Z1, .92, 61 + sg); merlons([sg * x for x in np.arange(GAP + .25, X2 + .1, .74)], Y2 - .06, Z2, .82, 63 + sg)

    # ---- the long wall on the left, with its door, and the low one on the right with the grove behind it
    YW = (-12.4, 9.7); side_wall.door = 9.7 - 6.55; WL = 2.86
    wallface('long', (-8.98, YW[1]), (-8.98, YW[0]), WL, side_wall, bk, -.05, seed=71, px=.0105, out=-1, wear=.10); blocks('long-core', [(-9.62, -1.35, WL / 2 - .1)], (.55, 22.2, WL - .02), trim, bump=0); blocks('long-back', [(-10.0, y, WL / 2 - .1) for y in np.arange(-12, 10, 1.)], (.3, .99, WL), trim, wear=.03, bump=.01)
    blocks('long-top', [(x, y, WL - .02 + R.normal(0, .004)) for y in np.arange(-12.3, 9.9, .47) for x in (-8.92, -9.37, -9.82)], (.44, .455, .13), pv, wear=.02, bump=.005, cuts=(4, 4, 3), seed=72, chip=.5); merlons(np.arange(-12.0, 9.8, .84), -8.98, WL + .04, .98, 73, 'y')
    blocks('threshold', [(-9.05, 6.55, -.03)], (.75, 1.22, .12), trim, wear=.03, bump=.006, cuts=(6, 8, 3), seed=74)
    # the wall turns and meets the temple
    for sg in (-1, 1): side_wall.door = None; wallface('return', (-9.0, 11.3) if sg < 0 else (7.2, 11.3), (-7.2, 11.3) if sg < 0 else (9.4, 11.3), 2.25, buttressed_low, bk, -.05, seed=75 + sg); blocks('return-top', [(sg * x, 11.45, 2.24) for x in np.arange(7.4, 9.6, .47)], (.455, .62, .13), pv, wear=.02, bump=.005, cuts=(4, 4, 3), seed=76)
    def parapet(U, Z, w): D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); f = np.abs((U / 1.9) % 1 - .5) * 2; plate(D, Z < .16, .08); plate(D, f > .84, .07); strip(D, ink, U, Z, .38, .22, .05, 'zig'); plate(D, Z > .72, .09); return D, ink
    wallface('low', (8.95, YW[0]), (8.95, 9.7), .86, parapet, bk, -.05, seed=81, px=.0115, out=-1); blocks('low-core', [(9.32, -1.35, .36)], (.56, 22.2, .84), trim, bump=0); blocks('low-top', [(x, y, .86 + R.normal(0, .004)) for y in np.arange(-12.3, 9.9, .47) for x in (8.98, 9.44)], (.455, .455, .12), pv, wear=.022, bump=.005, cuts=(4, 4, 3), seed=82, chip=.55)
    return s, m

def buttressed_low(U, Z, w): D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); f = np.abs((U / .8) % 1 - .5) * 2; plate(D, f > .5, .12); strip(D, ink, U, Z, 1.72, .20, .15, 'zig'); plate(D, Z > 2.0, .16); return D, ink


def dress(s, m):
    R, trim, pv, bk, bronze, basalt_ = (m[k] for k in ('R', 'trim', 'paved', 'brick', 'bronze', 'basalt')); T0 = .66
    # ---- the stone of the law, in the middle of the sill, and the other stones the kings carried home
    law = standing('law', .98, .62, 2.62, basalt_, law_front, .84, .34, 4, .2, 330); law.location = (0, 8.25, T0 + .30); blocks('law-foot', [(0, 8.28, T0 + .08), (0, 8.28, T0 + .24)], [(1.75, 1.30, .20), (1.42, 1.00, .18)], stone('foot', (.70, .62, .50), (.50, .42, .32), dust=.3, pits=.5, island=.2, crack=.4), wear=.03, bump=.006, cuts=(12, 9, 4), seed=3)
    pink = stone('pink', (.66, .44, .34), (.47, .285, .215), stain=(.24, .13, .09), scale=2.2, rough=.82, dust=.12, pits=.5, island=0, crack=.4, edge=.4); v = standing('victory', 1.30, .34, 2.10, pink, victory_front, .52, .42, 7, -1.2, 330); v.location = (-3.45, 8.35, T0 + .16)
    for x, w in ((-3.45, 1.65), (3.45, 1.10)): blocks('foot', [(x, 8.38, T0 + .08)], (w, .85, .20), trim, wear=.03, bump=.006, cuts=(9, 6, 4), seed=int(9 + x))
    ob = standing('obelisk', .56, .52, 2.05, basalt('diorite', (.150, .135, .118), (.055, .050, .046), .34), lambda u, v, x, z: (lambda q: (-.011 * q, q))(written(u, z, .085, .20, 6, .98)), .66, .30, 9, .0, 220); ob.location = (3.45, 8.36, T0 + .17)
    ks = stone('kudurru', (.36, .335, .30), (.20, .185, .165), stain=(.12, .09, .06), scale=2.4, rough=.6, dust=.12, pits=.3, island=0, crack=.3, edge=.4); k1 = standing('kudurru', .56, .34, .98, ks, boundary_front, .78, .40, 12, .6, 200); k1.location = (5.62, 8.95, -.06); k1.scale = (1.15,) * 3; k2 = instance(k1, (-5.62, 8.95, -.06), (0, 0, .12), (1.05, 1.1, 1.0))
    # ---- two posts of cast bronze beside the stair, ringed with the king's words
    for sg in (-1, 1):
        o = lathe('post', [(.21, 0), (.22, .05), (.16, .12), (.105, .18), (.100, .60), (.100, 1.6), (.098, 2.6), (.096, 3.5), (.13, 3.56), (.15, 3.64), (.11, 3.72), (.05, 3.80), (.09, 3.88), (.10, 3.96), (.06, 4.05), (.01, 4.08)], bronze, 36); o.location = (sg * 1.93, 9.05, T0)
        for q in range(9): r = lathe('ring', [(.099, 0), (.112, .012), (.112, .040), (.099, .052)], bronze, 30, cap=False); r.location = (sg * 1.93, 9.05, T0 + .75 + q * .17)
    # ---- the glazed bulls
    b = make_bull(bk)
    for sg in (-1, 1): instance(b, (sg * 4.02, 6.10, .36), (0, 0, sg * -.0 - .30 * sg), (.93 * sg, .93, .93)); blocks('plinth', [(sg * 4.02, 6.10, .02), (sg * 4.02, 6.10, .26)], [(1.12, 2.35, .30), (.92, 2.12, .24)], trim, rot=[-.30 * sg] * 2, wear=.025, bump=.006, cuts=(7, 12, 4), seed=91 + sg)
    # ---- a bronze table with two snakes along its rim, such as was found here
    blocks('table', [(0, 7.28, T0 + .34), (0, 7.28, T0 + .13)], [(1.30, .58, .09), (.95, .36, .32)], bronze, wear=.02, bump=.002, cuts=(9, 6, 4), seed=95)
    for sg in (-1, 1): t = np.linspace(0, 1, 60); tube('snake', np.stack([-.60 + 1.20 * t, 7.28 + sg * (.20 + .022 * np.sin(t * 34)), T0 + .405 + .03 * S01((t - .92) / .08)], -1), .024 * np.minimum(1, .35 + t * 3) * np.where(t > .95, 1.35, 1), bronze, 8)
    # ---- fire in bronze bowls
    coal = glow('coal', (1, .20, .03), 3.2)
    for x, y, z, k_ in FIRES:
        o = lathe('bowl', [(.02, .84), (.12, .86), (.30, .95), (.42, 1.10), (.45, 1.20), (.41, 1.20), (.37, 1.12), (.02, 1.05)], bronze, 44); o.location = (x, y, z); o.scale = (k_,) * 3
        for q in range(3): a = q * 2.094 + .5; tube('leg', [(x + .34 * k_ * math.cos(a), y + .34 * k_ * math.sin(a), z - .05), (x + .17 * k_ * math.cos(a), y + .17 * k_ * math.sin(a), z + .48 * k_), (x + .30 * k_ * math.cos(a), y + .30 * k_ * math.sin(a), z + 1.0 * k_)], [.032, .024, .030], bronze, 8)
        rubble('coals', 90, lambda R: (x + R.normal(0, .14) * k_, y + R.normal(0, .14) * k_), coal, (.03, .085), 3, lambda a, b: z + 1.08 * k_); lamp((x, y, z + 1.6 * k_), 34, (1., .55, .20), .15)
    # ---- the basin under the long wall, for washing at sunrise
    x0, x1, y0, y1 = BASIN; bed = stone('pool-bed', (.10, .34, .33), (.04, .20, .21), dust=0, pits=.2, island=0, edge=0, crack=.2, rough=.4); q = lambda z: [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]; mesh('bed', q(-.62), [(0, 1, 2, 3)], bed); mesh('pool', q(-.10), [(0, 1, 2, 3)], water('pool', (.42, .80, .76), wave=.085, depth=.75), index=1)
    C, S = [], []
    for y in np.arange(y0 - .24, y1 + .2, .47):
        for x in (x0 - .22, x1 + .22): C.append((x, y + .235, -.02)); S.append((.44, .455, .30))
    for x in np.arange(x0, x1 - .1, .4667):
        for y in (y0 - .22, y1 + .22): C.append((x + .233, y, -.02)); S.append((.452, .44, .30))
    blocks('rim', C, S, m['kerb'], wear=.030, bump=.006, cuts=(6, 6, 5), seed=97, chip=.5); blocks('lining', [(x0 - .03, (y0 + y1) / 2, -.36), (x1 + .03, (y0 + y1) / 2, -.36), ((x0 + x1) / 2, y0 - .03, -.36), ((x0 + x1) / 2, y1 + .03, -.36)], [(.08, y1 - y0, .5)] * 2 + [(x1 - x0, .08, .5)] * 2, bed, bump=0)
    clay = stone('clay', (.60, .37, .22), (.41, .225, .125), scale=3, dust=.22, pits=.2, island=0, crack=.12, edge=.1); jar = lathe('jar', [(.05, 0), (.17, .04), (.30, .28), (.33, .52), (.25, .78), (.12, .90), (.11, .98), (.16, 1.04), (.13, 1.04), (.09, .95), (.02, .8)], clay, 44, .03); jug = lathe('jug', [(.10, 0), (.13, .02), (.22, .20), (.23, .34), (.15, .50), (.07, .58), (.07, .68), (.10, .72), (.08, .72), (.05, .66), (.02, .5)], clay, 40, .03); ew = lathe('ewer', [(.10, 0), (.12, .03), (.20, .20), (.17, .36), (.07, .46), (.07, .56), (.11, .60), (.08, .60), (.04, .52), (.01, .4)], bronze, 36)
    for o in (jar, jug, ew): o.location = (0, 0, -700)
    for o, x, y, k_ in ((jar, -8.35, 8.75, 1.05), (jar, -7.75, 9.0, .9), (jug, -7.85, 8.35, 1.0), (jar, 8.25, 8.8, 1.), (jar, 7.7, 9.05, .85), (jug, 8.35, 8.15, .95), (jug, 7.75, 8.45, .8), (ew, -6.52, 4.12, 1.), (jug, -8.4, 4.75, .9), (jug, -8.05, 5.0, .75), (jar, -8.45, -4.3, .95)): instance(o, (x, y, (.13 if o is ew else -.04)), (0, 0, x * 3), k_)

    # ---- the grove. Elam's temples kept sacred groves nobody might enter
    X, Y = np.meshgrid(np.arange(-125, 125, .24 * DRAFT), np.arange(-16, 90, .24 * DRAFT)); Z = land(X, Y); Z = np.where((np.abs(X) < 9.3) & (Y < 12), -1.2, Z); camp.sheet('land', X, Y, Z, m['fields']); terrain('plain', -900, 900, 85, 1500, 60, 40, lambda x, y: -6.3 + 0 * x, m['fields'])
    rx = np.linspace(-128, 128, 160); ry = 47 + 9 * np.sin(rx * .045 + .8) + 3 * np.sin(rx * .11); V = np.concatenate([np.stack([rx, ry - 6, rx * 0 - 6.62], -1), np.stack([rx, ry + 6, rx * 0 - 6.62], -1)]); i = np.arange(159); mesh('river', V, np.stack([i, i + 1, i + 161, i + 160], -1), water('river', (.30, .55, .50), wave=.25, scale=.8, depth=1.6), index=1)
    from housestone import msasa, leaf_mat, bark_mat
    bark = bark_mat('bark', (.110, .078, .055), (.27, .195, .135)); cy = leaf_mat('cypress', (.070, .135, .045), (.170, .250, .080), trans=.35); po = leaf_mat('pomegranate', (.050, .105, .022), (.130, .200, .045), (.185, .205, .050)); C1 = [cypress(3, cy, bark, 6.4, .82), cypress(8, cy, bark, 5.3, .70)]; P1 = [msasa(41, bark, po, 2.7, 1.55, 24000), msasa(67, bark, po, 2.3, 1.35, 20000)]; tree = palm_kit(3)
    gz = lambda x, y: float(land(np.array([x * 1.]), np.array([y * 1.]))[0]); fruit = stone('fruit', (.46, .060, .030), (.27, .022, .018), dust=0, pits=0, island=.6, crack=0, edge=0, rough=.45)
    spot = [(10.9, 6.6, 0), (11.2, 2.4, 1), (10.8, -1.7, 0), (11.3, -5.6, 1), (13.6, 4.4, 1), (13.9, .2, 0), (13.4, -3.8, 1), (12.6, 9.4, 0), (15.6, 7.2, 0)]
    pom = lathe('pom', [(.0, 0), (.055, .02), (.075, .075), (.055, .125), (.02, .142), (.03, .17), (.0, .16)], fruit, 14); pom.location = (0, 0, -700)
    for j, (x, y, i) in enumerate(spot):
        k_ = 1 + .12 * math.sin(j * 2.3); z = gz(x, y); instance(P1[i], (x, y, z), (0, 0, j * 1.7), k_)
        
        me = P1[i].data; v = np.zeros(len(me.vertices) * 3, F32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3)[:20000]; q = v[R.integers(0, len(v), 40)]; ca, sa = math.cos(j * 1.7), math.sin(j * 1.7)
        for f_ in q: instance(pom, (x + (f_[0] * ca - f_[1] * sa) * k_, y + (f_[0] * sa + f_[1] * ca) * k_, z + f_[2] * k_ - .13), (R.normal(0, .4), R.normal(0, .4), 0), .72)
    for j, (x, y, i, k_) in enumerate(((12.3, 5.0, 0, 1.), (12.7, .9, 1, 1.02), (12.4, -3.3, 0, .92), (15.4, 2.6, 0, 1.05), (15.2, -1.9, 1, 1.05), (10.5, 12.6, 0, 1.05), (12.9, 13.6, 1, 1.1), (-10.9, 12.4, 0, 1.0), (-12.8, 10.6, 1, 1.05))): instance(C1[i], (x, y, gz(x, y)), (0, 0, j * 2.1), k_)
    for i, (x, y, h, l) in enumerate(((16.6, 5.0, 6.2, (.6, .2)), (17.4, -.6, 5.8, (.8, -.2)), (15.8, 10.8, 6.6, (.4, .2)), (-12.4, 5.6, 5.8, (-.6, .2)), (-13.6, 1.8, 6.4, (-.8, 0)), (-12.2, -2.6, 5.4, (-.6, -.2)), (-15.8, 7.4, 6.6, (-.5, .2)), (-16.4, -1.2, 5.9, (-.8, 0)), (-9.6, 15.2, 6.4, (-.3, .3)), (9.0, 17.2, 6.4, (.4, .2)))): tree((x, y, gz(x, y) - .05), h, l, 1.0 + .1 * (i % 3), i * 1.3, i)
    # herbs and grass under the trees
    herb = leaf_mat('herb', (.070, .120, .028), (.190, .220, .065), trans=.3); n = 60000; hx = np.where(R.random(n) < .74, R.uniform(9.8, 18, n), R.uniform(-18, -10.3, n)); hy = R.uniform(-13, 13, n); on = fbm(hx * .7, hy * .7, octaves=4, seed=44) > -.05; hx, hy = hx[on], hy[on]; n = len(hx); hz = land(hx, hy); a = R.uniform(0, 6.28, n); l = R.uniform(.07, .26, n); w = .012 + .02 * R.random(n); dx, dy = np.cos(a), np.sin(a); lx, ly = R.normal(0, .07, (2, n))
    V = np.stack([np.stack([hx - dx * w, hy - dy * w, hz - .02], -1), np.stack([hx + dx * w, hy + dy * w, hz - .02], -1), np.stack([hx + dx * w * .8 + lx, hy + dy * w * .8 + ly, hz + l * .7], -1), np.stack([hx + lx * 1.8, hy + ly * 1.8, hz + l], -1)], 1).reshape(-1, 3); mesh('herbs', V, np.arange(n * 4).reshape(-1, 4), herb, index=2)
    # ---- the royal city below, and the mountains of the north-east
    far = plaster('far', (.70, .56, .40), (.55, .41, .275), sandy=-9); hole = plain('windows', (.05, .035, .025)); C, S, D, DS = [], [], [], []
    for _ in range(1500):
        y = R.uniform(16, 118); x = R.uniform(-1.05, 1.05) * (y + 20)
        town = fbm(np.array([x * .035]), np.array([y * .035]), octaves=3, seed=52)[0] + (.16 if x < -8 else -.16)
        if town < .12 or float(river(np.array([x]), np.array([y]))[0]) < 1.5 or max(abs(x) - 17.5, y - 24) < 11.5: continue
        z = gz(x, y); h = R.uniform(1.5, 3.2); w, d = R.uniform(2.4, 5.6, 2); C.append((x, y, z + h / 2 - .2)); S.append((w, d, h + .4))
        if R.random() < .4: C.append((x + R.uniform(-.8, .8), y + .5, z + h + .3)); S.append((w * .45, d * .5, 1.2))
        for q in range(int(w)): D.append((x - w / 2 + .8 + q, y - d / 2 - .01, z + h * R.uniform(.5, .75))); DS.append((.26, .1, .40))
    blocks('town', C, S, far, wear=.05, bump=.03, cuts=(5, 5, 4), seed=12); blocks('holes', D, DS, hole, wear=.01, bump=0, cuts=(1, 1, 1))
    grove = [msasa(91, bark, po, 3.4, 2.2, 9000)]
    for i in range(130):
        y = R.uniform(30, 105); x = R.uniform(-1, 1) * (y + 18)
        if max(abs(x) - 17.5, y - 24) > 12 and river(np.array([x]), np.array([y]))[0] > 1.25: instance(grove[0], (x, y, gz(x, y)), (0, 0, i), R.uniform(.8, 1.4))
    X, Y = np.meshgrid(np.linspace(-1100, 1100, 700), np.linspace(620, 1150, 170)); r_ = np.abs(fbm(X * .0042, Y * .0052, octaves=7, seed=71)); Z = -8 + 58 * smooth((Y - 620) / 330) * (1.05 - 1.35 * r_) * (.80 + .35 * np.sin(X * .004 + 1)); k = Nodes('range'); z = k.sep(k.P)[2]; sl = k.sep(k.geo.outputs['Normal'])[2]; col = k.mix(k.noise(.02, 7), (.24, .17, .125), (.42, .32, .23)); col = k.mix(k.math('MULTIPLY', k.ramp(k.math('ADD', z, k.math('MULTIPLY', k.noise(.02, 5), 14)), 27, 36), k.ramp(sl, .45, .72)), col, (.90, .91, .93)); camp.sheet('range', X, Y, Z, k.finish(k.principled(**{'Base Color': col, 'Roughness': .95})))


if __name__ == '__main__':
    which, height, samples, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    crop = tuple(map(float, sys.argv[5].split(','))) if len(sys.argv) > 5 and sys.argv[5] else None
    import time; t = time.time(); s, m = build(); dress(s, m); print('built', round(time.time() - t, 1), flush=True)
    shoot(ARENA, which, height, out, samples, crop); print('done', round(time.time() - t, 1))
