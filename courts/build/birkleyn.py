"""Saga II at Birkleyn: the cave in the mountains of eastern Turkey where the Tigris comes out of the rock. Snow light, slate and meltwater.
    AGORA=../../../Agora python3 birkleyn.py <desk|phone> <height> <samples> <out.exr> [crop]

We stand in the cave and look out through its mouth. Two streams run past the court and join in the snow outside. By the mouth are a
king's picture and his words, as Tiglath-Pileser I and Shalmaneser III left theirs here; ours are larger than life and say nothing real.
Built with the makers of Agora's own Saga rooms (blender/saga-film), which are read and never changed. DRAFT=2 halves the detail."""
import sys, os, math, time; AG = os.environ.get('AGORA', os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../Agora')); sys.path.insert(0, os.path.join(AG, 'blender/saga-film')); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from stage import *
from stage_cams import fbm
import lastpool as canyon, saltroad as camp
from lastpool import quick, sheet, line_noise
from scipy.ndimage import gaussian_filter
from shrine import wetstone
from sealeddoor import rubble as chips

ARENA = 'drowned-shrine'           # Agora's own camera for this match
SUN = (.34, .66, .43)              # a low winter sun outside, a little to the right, reaching in through the mouth
WATER = -.40                       # the streams
DRAFT = float(os.environ.get('DRAFT', 1)); F32 = np.float32
def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ what the place is made of
def cave(name='cave', obj=False):
    """Dark mountain limestone in tilted beds, blue as slate, veined with white; pale flowstone where water has run, snow where it can lie."""
    k = Nodes(name); P = k.n('TexCoord').outputs['Object'] if obj else k.P; z = k.sep(P)[2]; up = k.sep(k.geo.outputs['Normal'])[2]; tilt = k.n('Mapping'); k.link(k.warp(P, .5, .5), tilt.inputs[0]); tilt.inputs['Rotation'].default_value = (.16, .30, 0); w = tilt.outputs[0]
    a = k.noise(.42, 6, .6, vec=P); b = k.noise(2.6, 8, .66, vec=P); c = k.noise(26, 6, .72, vec=P); l1 = k.noise(2.8, 6, .7, vec=w, stretch=(.12, .12, 1.)); l2 = k.noise(13, 4, .7, vec=w, stretch=(.07, .07, 1.))
    col = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .55), k.math('MULTIPLY', b, .45)), .34, .66), (.085, .105, .128), (.225, .250, .272)); col = k.mix(k.math('MULTIPLY', k.ramp(l1, .50, .66), .55), col, (.345, .355, .355)); col = k.mix(k.math('MULTIPLY', k.ramp(l1, .47, .34), .60), col, (.045, .056, .072)); col = k.mix(k.math('MULTIPLY', k.ramp(l2, .54, .70), .28), col, (.40, .41, .40))
    v = k.voronoi(.55, 'DISTANCE_TO_EDGE', vec=k.warp(P, 1.6, .55)); vein = k.math('MULTIPLY', k.ramp(v, .022, .004), k.ramp(k.noise(.8, 4, vec=P), .48, .60)); col = k.mix(k.math('MULTIPLY', vein, .30), col, (.42, .43, .43))
    s1 = k.noise(1.2, 6, .62, vec=P, stretch=(1, 1, .07), distort=.12); s2 = k.noise(6, 5, .66, vec=P, stretch=(1, 1, .05), distort=.10); run = k.math('ADD', k.math('MULTIPLY', s1, .6), k.math('MULTIPLY', s2, .4))
    flow = k.math('MULTIPLY', k.ramp(run, .50, .66), k.attr('flow')); col = k.mix(k.math('MULTIPLY', flow, .85), col, k.mix(k.ramp(s2, .40, .62), (.34, .285, .205), (.60, .56, .47))); col = k.mix(k.math('MULTIPLY', k.ramp(run, .47, .36), .50), col, (.030, .038, .045))
    ao = k.n('AmbientOcclusion', samples=5); ao.inputs['Distance'].default_value = .45; col = k.mix(k.ramp(ao.outputs['AO'], .75, .20, 0, .75), col, (.018, .024, .032))
    wet = k.math('MAXIMUM', k.ramp(k.math('ADD', z, k.math('MULTIPLY', k.math('SUBTRACT', b, .5), .5)), .25, -.10), k.math('MULTIPLY', k.ramp(run, .50, .40), .8)); col = k.mix(k.math('MULTIPLY', wet, .45), col, (.030, .040, .050))
    n = k.bump(k.math('ADD', l1, k.math('MULTIPLY', b, .7)), .55, .11); n = k.bump(l2, .5, .03, n); n = k.bump(c, .5, .014, n); n = k.bump(k.math('MULTIPLY', flow, s2), .6, .06, n)
    sn = k.ramp(k.math('ADD', up, k.math('ADD', k.math('MULTIPLY', k.math('SUBTRACT', b, .5), .55), k.math('SUBTRACT', k.attr('snow'), 1.))), .52, .66); r = k.math('ADD', k.math('SUBTRACT', .74, k.math('MULTIPLY', wet, .48)), k.math('MULTIPLY', k.math('SUBTRACT', c, .5), .25), clamp=True)
    rock_ = k.principled(**{'Base Color': col, 'Roughness': r, 'Specular IOR Level': .5, 'Normal': n}); m = k.n('MixShader'); k.link(sn, m.inputs[0]); k.t.links.new(rock_.outputs[0], m.inputs[1]); k.t.links.new(snowy(k, P).outputs[0], m.inputs[2]); return k.finish(m)

def snowy(k, P):
    n = k.bump(k.noise(1.6, 6, .55, vec=P, stretch=(1, .45, 1)), .55, .12); n = k.bump(k.noise(38, 4, .7, vec=P), .35, .010, n)
    return k.principled(**{'Base Color': k.mix(k.noise(.8, 5, vec=P), (.80, .85, .91), (.90, .92, .94)), 'Roughness': .62, 'Specular IOR Level': .3, 'Normal': n})

def snow(name='snow'): k = Nodes(name); return k.finish(snowy(k, k.P))

def ice(name='ice', clear=.35):
    k = Nodes(name); P = k.n('TexCoord').outputs['Object']; a = k.noise(3.2, 6, .62, vec=P, stretch=(1, 1, .3)); col = k.mix(k.ramp(a, .35, .65), (.62, .80, .88), (.92, .96, .98)); n = k.bump(k.noise(5, 5, .6, vec=P, stretch=(1, 1, .4)), .6, .05); n = k.bump(k.noise(24, 4, .6, vec=P), .3, .008, n)
    d = k.principled(**{'Base Color': col, 'Roughness': .16, 'Specular IOR Level': .7, 'Normal': n}); t = k.n('BsdfTranslucent'); k.link(k.mix(.5, col, (.55, .85, 1.)), t.inputs[0]); m = k.n('MixShader'); m.inputs[0].default_value = clear; k.t.links.new(d.outputs[0], m.inputs[1]); k.t.links.new(t.outputs[0], m.inputs[2]); return k.finish(m)


# ------------------------------------------------------------------ the shape of the ground
def stream(x, y):
    """How deep inside a stream a point is (more than nought: in the water). Two in the cave, one river outside."""
    s = np.abs(x); mid = 7.15 + .35 * np.sin(y * .55 + 1.2 * np.sign(x)) + .25 * np.sin(y * 1.3 + np.sign(x)); half = 1.28 + .22 * np.sin(y * .8 + 2 * np.sign(x)); inner = half - np.abs(s - mid)
    t = smooth((y - 9.5) / 6.5); a = half - np.abs(s - (mid * (1 - t) + .9 * t)); bend = 2.6 * np.sin((y - 14) * .115) * smooth((y - 14) / 10) + .8 * np.sin(y * .31); out = 1.9 + .045 * (y - 14) - np.abs(x - bend)
    return np.where(y < 9.5, inner, np.maximum(np.where(y < 18, a, -9), np.where(y > 13, out - 3 * smooth((17 - y) / 4), -9))) + .22 * fbm(x * .9, y * .9, octaves=4, seed=8)

def ground(x, y):
    """The cave's floor of worn rock and gravel, then the snow outside, climbing on both sides of the river."""
    base = -.10 + .13 * fbm(x * .35, y * .35, octaves=5, seed=2) + .05 * fbm(x * 1.6, y * 1.6, octaves=4, seed=3) + .30 * np.maximum(0, np.abs(x) - 8.6) ** 1.1
    s = np.maximum(0, np.abs(x) - 3.2 - .05 * np.maximum(0, y - 14)); hill = .20 * s ** 1.18 * (1 + .35 * fbm(x * .09, y * .09, octaves=5, seed=4)) + .8 * fbm(x * .13, y * .13, octaves=5, seed=5) + .16 * fbm(x * .7, y * .7, octaves=4, seed=6) + .10 * np.maximum(0, y - 40) ** 1.12
    z = base * (1 - smooth((y - 11) / 6)) + (hill + .25) * smooth((y - 11) / 6); court = smooth(1 - (np.maximum(np.abs(x) - 5.0, np.maximum(-y - 5.9, y - 9.6))) / .7); z = z * (1 - court) - .13 * court
    d = stream(x, y); bank = smooth((d + .55) / .75); return np.where(court > .98, z, z * (1 - bank) + bank * (WATER - .12 - .38 * smooth(d / .9)))


# ------------------------------------------------------------------ things in it
def drip(name, at, h, r, mat, seed, down=False, n=26, waist=.0):
    """One stalagmite, stalactite or column of flowstone (or ice): built up by drops, so ringed and lobed and never quite straight."""
    m = max(10, int(h / .035 / DRAFT)); t, a = np.meshgrid(np.linspace(0, 1, m), np.arange(n) / n * 2 * np.pi, indexing='ij'); tip = (1 - t) ** .46 * (1 - waist) + waist * (.42 + .58 * (2 * t - 1) ** 2); rad = r * tip * (1 + .30 * fbm(t * 3 * h, a * 0 + seed, octaves=4, seed=seed) + .16 * fbm(np.cos(a) * 1.5 + seed, np.sin(a) * 1.5, t * h * .8, 4, seed + 1)) + .004
    X = rad * np.cos(a) + .10 * h * .4 * fbm(t * 1.3, t * 0 + seed, octaves=3, seed=seed + 2); Y = rad * np.sin(a) + .10 * h * .4 * fbm(t * 1.3 + 9, t * 0 + seed, octaves=3, seed=seed + 3); Z = (-1 if down else 1) * t * h
    i = np.arange(m * n).reshape(m, n); q = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); q = q[:, ::-1] if down else q
    o = mesh(name, np.stack([X, Y, Z], -1).reshape(-1, 3), q, mat, smooth=True, attrs={'flow': np.full(m * n, 1., F32), 'snow': np.zeros(m * n, F32)}); o.location = at; return o


def king(w=1.75, h=2.75, px=.0085, seed=5, picture=True):
    """A king in low relief, facing the river's way out with one hand raised, and rows of wedge writing worn past reading. Returns U, Z, depth."""
    px = px * DRAFT; u = np.arange(-w / 2 - .22, w / 2 + .22, px); z = np.arange(-.22, h + .25, px); U, Z = np.meshgrid(u.astype(F32), z.astype(F32)); D = np.zeros_like(U); R = rng(seed)
    r = w / 2; top = h - r; arch = np.where(Z < top, np.maximum(np.abs(U) - r, -Z), np.hypot(U, Z - top) - r); D = -.17 * smooth(-arch / .035 + .5)                                  # a round-topped slab, sunk in the rock
    def cap(p, q, a, b): p, q = np.array(p), np.array(q); v = q - p; t = np.clip(((U - p[0]) * v[0] + (Z - p[1]) * v[1]) / (v @ v), 0, 1); return np.hypot(U - p[0] - v[0] * t, Z - p[1] - v[1] * t) - (a + (b - a) * t)
    def poly(P):
        P = np.array(P, float); s = np.full_like(U, 1e9); ins = np.zeros(U.shape, bool)
        for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)): s = np.minimum(s, cap((x0, y0), (x1, y1), 0, 0)); ins ^= ((y0 > Z) != (y1 > Z)) & (U < (x1 - x0) * (Z - y0) / (y1 - y0 + 1e-9) + x0)
        return np.where(ins, -s, s)
    F = np.zeros_like(U)
    def add(s, high, soft=.05, cut=None):                                                                       # a rounded form standing `high` out of the slab
        k = 1.75 * high * np.sqrt(np.clip(-s / soft, 0, 1) * (2 - np.clip(-s / soft, 0, 1))); k = k if cut is None else k - 1.9 * cut * (s < -.012); np.maximum(F, k, out=F)
    if picture:
        ox, sc = -.20 * h / 2.75, 1.12 * h / 2.75; Q = lambda P: [(ox + a * sc, .12 + b * sc) for a, b in P]; q1 = lambda a, b: (ox + a * sc, .12 + b * sc); u_, z_ = (U - ox) / sc, (Z - .12) / sc
        add(poly(Q([(-.02, .0), (.30, .0), (.30, .06), (.14, .13), (-.02, .13)])), .035); add(poly(Q([(-.24, .0), (.06, .0), (.06, .05), (-.10, .13), (-.24, .13)])), .035)                               # feet
        fold = .008 * (.5 + .5 * np.cos((u_ * 1. + (1.4 - z_) * .05) * 75)) * (z_ < .22) + .010 * (np.abs(((z_ - .10) + .9 * (u_ + .3)) % .30 - .15) < .018); add(poly(Q([(-.25, 1.40), (.22, 1.40), (.22, 1.05), (.25, .60), (.28, .10), (-.31, .10), (-.27, .60), (-.23, 1.05)])), .062, .09, fold)       # the long fringed robe
        add(cap(q1(-.24, .93), q1(.23, .97), .045, .045), .072, .03, .006 * (np.cos(u_ * 120) > 0))                                                        # belt
        add(poly(Q([(-.28, 1.44), (-.12, 1.53), (.12, 1.53), (.25, 1.42), (.20, 1.20), (-.22, 1.20)])), .070, .08)                              # shoulders
        add(cap(q1(-.15, 1.52), q1(-.17, 1.62), .105, .085), .066, .06, .008 * (np.cos(z_ * 110 + 6 * np.cos(u_ * 60)) > .2))                    # hair, bunched on the neck
        add(cap(q1(.03, 1.60), q1(.03, 1.70), .125, .12), .070, .07); add(poly(Q([(.13, 1.70), (.205, 1.615), (.13, 1.60)])), .050, .03)              # face and nose
        add(poly(Q([(-.04, 1.60), (.16, 1.585), (.175, 1.42), (.155, 1.24), (.02, 1.22), (-.03, 1.42)])), .080, .05, .010 * (np.cos(z_ * 95 + 1.2 * np.cos(u_ * 90)) > .15))                         # the squared beard
        add(poly(Q([(-.125, 1.735), (.155, 1.735), (.085, 1.985), (-.055, 1.985)])), .072, .05, .008 * ((np.abs(z_ - 1.79) < .010) | (np.abs(z_ - 1.93) < .008))); add(cap(q1(.015, 1.99), q1(.015, 2.06), .030, .010), .060, .03)   # the tall cap with its point
        add(cap(q1(.17, 1.36), q1(.40, 1.20), .070, .055), .085, .05); add(cap(q1(.40, 1.20), q1(.50, 1.50), .052, .036), .085, .04); add(cap(q1(.50, 1.50), q1(.545, 1.66), .034, .014), .080, .03)      # one arm raised, pointing
        add(cap(q1(-.20, 1.36), q1(-.12, 1.06), .070, .055), .085, .05); add(cap(q1(-.12, 1.06), q1(.17, 1.07), .052, .042), .092, .04); add(cap(q1(.20, .74), q1(.20, 1.30), .018, .018), .085, .02); add(cap(q1(.20, 1.32), q1(.20, 1.36), .045, .045), .092, .04)                    # the other holding the mace
    D += F; free = (F < .01) & (arch < -.09); s = .118; Wd = np.zeros_like(U)                                      # the writing: wedges in ruled rows, over whatever the figure leaves free
    for i in range(int((h - .1) / s)):
        z0 = .10 + i * s; x = -r + .06
        while x < r - .05:
            a = R.choice([0, 0, 1, 2]); l = R.uniform(.030, .060); cx, cz = x + .02, z0 + R.uniform(.02, .075)
            if a == 0: m = (np.abs(U - cx) < .018 * np.clip((Z - cz + l) / (1.6 * l), 0, 1)) & (Z < cz + l * .6)
            elif a == 1: m = (np.abs(Z - cz) < .018 * np.clip((cx + l - U) / (1.6 * l), 0, 1)) & (U > cx - l * .6)
            else: m = np.abs(U - cx) + np.abs(Z - cz) < .020
            Wd = np.maximum(Wd, m); x += R.uniform(.030, .062)
        Wd = np.maximum(Wd, .6 * (np.abs(Z - z0 + .012) < .005))
    fade = np.clip(.75 + 1.1 * fbm(U * 1.6, Z * 1.6, octaves=4, seed=seed), 0, 1); D -= gaussian_filter((Wd * free * fade).astype(F32), .7) * .050
    wear = np.clip(.12 + 1.0 * fbm(U * 1.3 + 7, Z * 1.3, octaves=5, seed=seed + 1), 0, 1); D = gaussian_filter(D, .006 / px) * (1 - wear) + gaussian_filter(D, .040 / px) * wear; D += .010 * fbm(U * 3, Z * 3, octaves=5, seed=seed + 2) - .05 * np.clip((fbm(U * 1.8, Z * 1.8, octaves=5, seed=seed + 3) - .42) * 5, 0, 1); return U, Z, D, arch < .10 + .05 * fbm(U * 2.5, Z * 2.5, octaves=4, seed=seed + 4)

def panel(name, at, normal, mat, seed, picture, w=1.75, h=2.75):
    U, Z, D, on = king(w, h, seed=seed, picture=picture); n = np.array([*normal, 0.]); n /= np.linalg.norm(n); t = np.array([-n[1], n[0], 0]); P = np.array(at, float) + U[..., None] * t + (D[..., None] + .165) * n + Z[..., None] * np.array([0, 0, 1.])
    camp.sheet(name, P[..., 0], P[..., 1], P[..., 2], mat, keep=on, attrs={'flow': np.full(U.shape, .25), 'snow': np.zeros_like(U)}); return dict(at=np.array(at, float), n=n, t=t, w=w + .40, h=h + .22)


# ------------------------------------------------------------------ the whole
FIRES = ((-1.62, 7.75, .98, .55), (1.62, 7.75, .98, .55), (-5.0, 5.15, .72, .50), (5.0, 5.15, .72, .50), (-5.0, -5.1, .72, .50), (5.0, -5.1, .72, .50))      # x, y, the fire's foot, size; birkleyn.js burns the same
LAMPS = ((-9.0, .55, .30), (9.0, -.9, .30), (-8.95, -4.3, .30), (9.05, -5.2, .30), (-8.7, 4.35, .24), (8.75, 4.55, .24))      # small oil lamps on the stones along the walls: x, y, size of the flame

def build():
    s = start(); s.cycles.max_bounces = 7; s.cycles.diffuse_bounces = 4; s.cycles.glossy_bounces = 3; light_groups('day', 'fire'); R = rng(9)
    sky(SUN, strength=1.15, sun=7.0, size=.012, colour=(1., .93, .82), zenith=(.20, .40, .78), horizon=(.62, .74, .88), power=.5)
    def area(at, to, size, power, colour):
        l = bpy.data.lights.new('area', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = colour; o = bpy.data.objects.new('area', l); s.collection.objects.link(o); o.location = at; o.rotation_euler = (Vector(to) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); o.lightgroup = 'day'; o.visible_glossy = False; o.visible_camera = False
    area((-2.5, -2.5, 11.6), (0, .2, 0), (7, 6), 1500, (.80, .91, 1.)); area((0, 14.5, 4.2), (0, 0, .8), (13, 6), 900, (.72, .87, 1.))      # what falls through the hole in the roof, and what comes in off the snow
    rockm = cave(); stonem = cave('loose', obj=True); snowm = snow(); icem = ice()
    pale = wetstone('pale', (.56, .60, .62), (.40, .44, .47), moss=0, tide=-.4, rough=.44, island=.30); trim = wetstone('trim', (.135, .160, .185), (.060, .075, .092), moss=.05, tide=-.2, rough=.40, scale=1.3); way = wetstone('way', (.27, .30, .325), (.12, .14, .16), moss=0, tide=-.35, rough=.42, island=.6)
    m = dict(R=R, rock=rockm, stone=stonem, snow=snowm, ice=icem, pale=pale, trim=trim, way=way)

    # ---- the court
    court_floor(pale, trim); C, S = [], []
    def lay(x0, x1, y0, y1, w, z=-.125):
        y = y0
        while y < y1 - .05:
            d = min(R.uniform(.6, 1.15), y1 - y); d = y1 - y if y1 - y - d < .3 else d; x = x0
            while x < x1 - .05:
                e = min(R.uniform(.7, 1.5) * w, x1 - x); e = x1 - x if x1 - x - e < .3 else e; C.append((x + e / 2, y + d / 2, z + R.normal(0, .014))); S.append((e - .03, d - .03, .16)); x += e
            y += d
    lay(3.95, 5.5, -5.6, 5.7, 1.); lay(-5.5, -3.95, -5.6, 5.7, 1.); lay(-3.95, 3.95, 4.72, 5.7, 1.1); lay(-3.95, 3.95, -5.6, -4.72, 1.1); blocks('paving', C, S, way, wear=.034, bump=.014, cuts=(6, 6, 3), seed=3, chip=.9); joint_bed(-5.6, 5.6, -5.7, 5.8, stonem, z=-.085)
    C, S = [], []
    for i in range(3):                                                                       # rough steps to the altar's ledge
        y0 = 5.85 + i * .50; w = 2.75 - .22 * i; cu = np.sort(np.concatenate([[-w, w], np.linspace(-w, w, 5)[1:-1] + R.normal(0, .16, 3)]))
        for a, b in zip(cu[:-1], cu[1:]): C.append(((a + b) / 2, y0 + 1.1, 17 * .01 * (i + 1) - .27)); S.append((b - a - .012, 2.2, .48))
    blocks('steps', C, S, way, wear=.020, bump=.012, cuts=(9, 9, 5), seed=6, chip=1.)

    # ---- the cave: its two walls, the lintel over its mouth, and the roof that keeps the day out
    kw = dict(high=13., ds=.045 * DRAFT, lean=-.20, major=(2.6, 6.0), bulge=1.1, foot=-1.0, flare=.6, top=(.95, 1.), scale=.75)
    L = [(-15, -17), (-13.8, -10), (-12.2, -5), (-11.0, -1), (-10.6, 3.), (-10.0, 6.4), (-9.4, 9.0), (-9.6, 12.), (-11.2, 14.4), (-15, 16.5), (-24, 18)]; Rr = [(15, -17), (13.8, -10), (12.4, -5), (11.2, -1), (10.8, 3.), (10.2, 6.4), (9.5, 9.0), (9.6, 12.), (11.4, 14.4), (15, 16.5), (24, 18)]
    carved = wetstone('carved', (.47, .49, .48), (.27, .295, .31), moss=0, tide=-.4, rough=.62, scale=1.4, island=0); pl = panel('king', (-8.75, 5.9, .55), (.74, -.67), carved, 5, True, 2.25, 3.55); pr = panel('words', (8.95, 6.0, .85), (-.76, -.65), carved, 8, False, 1.8, 2.7)
    import hegra
    for name, path, sd, sg, T in (('left', L, 61, -1, pl), ('right', Rr, 77, 1, pr)):
        w = canyon.wall(name, path, rockm, sd, side=sg, **kw); hegra.carve(w, [T]); v = np.zeros(len(w.data.vertices) * 3, F32); w.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3)
        for k_, a in (('flow', smooth(.45 + 1.5 * fbm(v[:, 0] * .22, v[:, 1] * .22, v[:, 2] * .05, 4, sd))), ('snow', smooth((v[:, 1] - 8.5) / 4))): q = w.data.attributes.new(k_, 'FLOAT', 'POINT'); q.data.foreach_set('value', a.astype(F32))
    g = .07 * DRAFT; x = np.arange(-13, 13, g); prof = np.array([(0, 13.5), (5, 12.2), (9.4, 9.2), (11.6, 7.35), (12.5, 6.75), (13.4, 7.3), (14.4, 9.5), (15, 12.5)]); d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(prof, axis=0).T))]); t = np.arange(0, d[-1], g); X, T = np.meshgrid(x, t, indexing='ij'); Y0, Z0 = np.interp(T, d, prof[:, 0]), np.interp(T, d, prof[:, 1])
    N = .75 * fbm(X * .35, Y0 * .35, Z0 * .35, 6, 91) + .20 * fbm(X * 1.7, Y0 * 1.7, Z0 * 1.7, 5, 92); LY, LZ = Y0 - .5 * N, Z0 - .9 * N - .026 * X ** 2 + .25; edge = np.argmin(LZ, 1); m['lintel'] = x, LY[np.arange(len(x)), edge], LZ[np.arange(len(x)), edge]; sheet('lintel', X, LY, LZ, rockm, {'flow': np.full(X.shape, .7), 'snow': smooth((Y0 - 12.8) / .6)})
    def roof(x0, x1, y0, y1): mesh('roof', [(x0, y0, 13.2), (x1, y0, 13.2), (x1, y1, 13.2), (x0, y1, 13.2)], [(0, 1, 2, 3)], rockm)
    roof(-40, 40, -40, -6.5); roof(-40, -6, -6.5, 15); roof(6, 40, -6.5, 15); roof(-6, 6, 2.5, 15); mesh('behind', [(-40, -18, -2), (40, -18, -2), (40, -18, 14), (-40, -18, 14)], [(0, 1, 2, 3)], rockm)
    for sg in (-1, 1): mesh('side', [(sg * 17, -20, -2), (sg * 17, 16, -2), (sg * 17, 16, 14), (sg * 17, -20, 14)], [(0, 1, 2, 3)], rockm)
    return s, m


def dress(s, m):
    R = m['R']; rockm, stonem, icem, trim, way = (m[k] for k in ('rock', 'stone', 'ice', 'trim', 'way')); g = .055 * DRAFT; gz = lambda x, y: float(ground(np.array([x * 1.]), np.array([y * 1.]))[0])
    X, Y = np.meshgrid(np.arange(-15, 15, g), np.arange(-15, 20, g)); Z = ground(X, Y); sheet('floor', X, Y, Z, rockm, {'flow': np.full(X.shape, .15), 'snow': 1.25 * smooth((Y - 8.6 + 1.6 * fbm(X * .5, Y * .5, octaves=4, seed=12)) / 3.2)})
    X, Y = np.meshgrid(np.arange(-70, 70, .20 * DRAFT), np.arange(19.8, 110, .20 * DRAFT)); sheet('valley', X, Y, ground(X, Y), rockm, {'flow': np.zeros(X.shape), 'snow': np.full(X.shape, 1.15)})
    pool = water('pool', (.42, .74, .78), rough=.06, wave=.60, scale=2.4, depth=.85); mesh('water', [(-16, -16, WATER), (16, -16, WATER), (16, 110, WATER), (-16, 110, WATER)], [(0, 1, 2, 3)], pool, index=1)

    # ---- stones: in the streams, along the walls, out in the snow
    def bank(R): y = R.uniform(-8, 12); sg = R.choice((-1, 1)); return sg * (7.15 + R.choice((-1, 1)) * R.uniform(.9, 1.9)), y
    chips('shingle', 900, bank, stonem, (.02, .20), 5, gz); chips('bed', 420, lambda R: (R.choice((-1, 1)) * R.uniform(6.1, 8.3), R.uniform(-9, 13)), stonem, (.05, .30), 6, gz); chips('scree', 260, lambda R: (R.choice((-1, 1)) * (10.4 - R.random() ** 2 * 1.4), R.uniform(-6, 11)), stonem, (.06, .55), 7, gz); chips('swept', 90, lambda R: (R.choice((-1, 1)) * R.uniform(3.95, 5.5), R.uniform(-5.6, 5.6)), stonem, (.010, .05), 8, lambda x, y: -.045)
    kit = [canyon.fallen('boulder', 800 + i, stonem, 30) for i in range(5)]
    for o in kit: q = o.data.attributes.new('snow', 'FLOAT', 'POINT'); q.data.foreach_set('value', np.full(len(q.data), .92, F32))
    cold = [canyon.fallen('dry', 820 + i, stonem, 30) for i in range(4)]
    for i, (x, y, r_) in enumerate(((-7.4, 10.6, .7), (6.4, 11.4, .55), (3.4, 15.2, .9), (-4.6, 16.5, 1.2), (1.2, 18.6, .6), (-2.0, 24, 1.0), (6.5, 21, 1.5), (-8.8, 22, .9), (9.5, 30, 2.2), (-6.0, 34, 1.4), (4.2, 38, 1.2), (-15, 32, 3.), (17, 41, 3.4), (-9.3, 13.5, 1.1), (8.9, 13.0, .9))): instance(kit[i % 5], (x, y, max(gz(x, y), WATER - .2) - r_ * .10), (R.normal(0, .2), R.normal(0, .2), i * 1.9), r_)
    for i, (x, y, r_) in enumerate(((-7.6, 3.4, .42), (-6.8, -1.6, .34), (7.0, 1.2, .40), (7.7, -3.2, .5), (-9.6, -3.4, .8), (9.7, 3.6, .7), (9.9, -1.6, .55), (-9.4, 1.0, .5))): instance(cold[i % 4], (x, y, gz(x, y) + r_ * .25), (R.normal(0, .2), R.normal(0, .2), i * 1.9), r_)

    # ---- flowstone standing by the walls; ice where the cold gets in
    for i, (x, y, h, r_) in enumerate(((-9.2, 2.2, 2.3, .42), (-9.75, 1.5, 1.4, .36), (-8.95, 3.0, .8, .26), (-9.7, -1.4, 1.7, .40), (-9.2, -2.2, .9, .30), (9.35, 1.3, 1.9, .40), (9.9, .5, 2.9, .48), (9.3, .4, .9, .28), (9.6, 4.6, 1.2, .34), (10.2, -3.4, 2.2, .46), (9.6, -4.0, 1.1, .30))): drip('spire', (x, y, gz(x, y) - .15), h * 1.08, r_ * .84, stonem, 200 + i)
    k = 0
    for x in np.arange(-7.6, 7.7, .17):                                                         # a fringe of icicles along the lintel
        if R.random() < .16: continue
        x_ = x + R.normal(0, .05); y, z = (float(np.interp(x_, m['lintel'][0], m['lintel'][i])) for i in (1, 2)); drip('icicle', (x_, y + R.normal(0, .05), z + .14), (.35 + 1.35 * R.random() ** 2.2) * (1 + .5 * (np.abs(x_) > 4)), R.uniform(.035, .085), icem, 300 + k, True, 12); k += 1
    for cx, cy, z0, n_ in ((9.25, 9.6, 4.6, 26), (-9.0, 10.6, 4.0, 18)):                       # two frozen falls by the mouth, down to the stream
        for i in range(n_): u = R.uniform(-1.05, 1.05); drip('fall', (cx - np.sign(cx) * (.15 + .35 * (1 - u * u)) + R.normal(0, .06), cy + u, z0 * (1 - .15 * u * u)), z0 * (1 - .15 * u * u) * R.uniform(.55, 1.) + .45, R.uniform(.10, .24), icem, 500 + k, True, 14, waist=.72); k += 1
    E = []                                                                                       # shelves of ice along the streams, thickest at the mouth
    X, Y = np.meshgrid(np.arange(-10.5, 10.5, .02 * DRAFT), np.arange(1, 19, .02 * DRAFT)); d = stream(X, Y); reach = .10 + .62 * smooth((Y - 2.) / 9) + .22 * fbm(X * 1.1, Y * 1.1, octaves=5, seed=33); on = (d < reach) & (d > -.35); camp.sheet('shelf', X, Y, WATER + .030 + .012 * fbm(X * 2, Y * 2, octaves=3, seed=34) + .05 * smooth(-d / .3), icem, keep=on)

    # ---- the altar and its fires
    blocks('altar', [(0, 8.35, .60), (0, 8.35, 1.02)], [(1.7, .74, .32 + .45), (2.0, .98, .17)], way, wear=.018, bump=.010, cuts=(16, 8, 7), seed=12, chip=.9); bronze = metal('bronze', (.42, .27, .11), (.06, .12, .10), .34, .7); coal = glow('coal', (1., .20, .03), 5); clay = stone('clay', (.44, .32, .23), (.24, .16, .11), scale=3, dust=.1, pits=.2, island=0, crack=.15, edge=.1)
    bowl = lathe('bowl', [(.04, .0), (.17, .02), (.30, .10), (.37, .22), (.40, .24), (.37, .25), (.28, .14), (.10, .08), (.02, .08)], bronze, 48); bowl.location = (0, 0, -700); jar = lathe('jar', [(.05, 0), (.17, .04), (.30, .28), (.33, .52), (.25, .78), (.12, .90), (.11, .98), (.16, 1.04), (.13, 1.04), (.09, .95), (.02, .8)], clay, 44, .03); jar.location = (0, 0, -700)
    for i, (x, y, z, k_) in enumerate(FIRES):
        low = -.045 if abs(y) < 5.9 else .30; top = z - .12 * k_
        blocks('block', [(x, y, (low + top - .02) / 2), (x, y, top - .05)], [(.42 * k_ / .5, .42 * k_ / .5, top - low), (.56 * k_ / .5, .56 * k_ / .5, .11)], way, wear=.04, bump=.012, cuts=(7, 7, 7), seed=20 + i, chip=.8)
        instance(bowl, (x, y, top), (0, 0, i), k_ * 1.25); chips('coals', 26, lambda R: (x + R.normal(0, .10) * k_, y + R.normal(0, .10) * k_), coal, (.03, .075), 3, lambda a, b: top + .17 * k_); lamp((x, y, z + .55 * k_ + .15), 42, (1., .52, .20), .12)
    for x, y, k_ in ((-.62, 8.35, .42), (.05, 8.40, .50), (.60, 8.30, .38)): instance(jar, (x, y, 1.10), (0, 0, x * 9), k_)
    for x, y, k_ in ((-2.35, 7.9, .75), (-2.75, 8.35, .62), (2.6, 8.2, .80)): instance(jar, (x, y, max(gz(x, y), -.13) - .02), (.04, .02, x), k_)
    dish = lathe('dish', [(.03, .0), (.10, .0), (.16, .05), (.17, .085), (.15, .085), (.10, .05), (.02, .04)], clay, 36, .02); dish.location = (0, 0, -700)
    for i, (x, y, k_) in enumerate(LAMPS): z = gz(x, y) - .06; blocks('foot', [(x, y, z + .17), (x + .02, y, z + .40)], [(.46, .42, .38), (.36, .33, .14)], way, wear=.05, bump=.018, cuts=(7, 7, 6), seed=60 + i, chip=1.); instance(dish, (x + .02, y, z + .465), (0, 0, i), 1.2); lamp((x + .02, y, z + .92), 34, (1., .54, .21), .07)

    # ---- winter trees by the river
    from housestone import tubes, bark_mat
    bark = bark_mat('bark', (.050, .046, .044), (.16, .145, .13))
    def poplar(seed):
        Q = rng(seed); P, r_ = [], []; h = 6.5
        def limb(a, d, l, w, depth):
            n = 6; p = np.array(a, float); pts = [p.copy()]
            for i in range(n): d = d + Q.normal(0, .07, 3) + np.array([0, 0, .06]); d = d / np.linalg.norm(d); p = p + d * l / n; pts.append(p.copy())
            P.append(np.array(pts)); r_.append(np.linspace(w, w * .25, n + 1))
            if depth: 
                for _ in range(9 if depth == 2 else 5): t = Q.uniform(.12, .95); q = pts[int(t * n)]; a_ = Q.uniform(0, 6.28); limb(q, d * .82 + np.array([np.cos(a_), np.sin(a_), 0]) * .42, l * (1 - t * .6) * .42, w * .38 * (1 - t * .5), depth - 1)
        limb((0, 0, 0), np.array([0, 0, 1.]), h, .11, 2)
        obs = [tube('p', p.tolist(), r.tolist(), bark, 5) for p, r in zip(P, r_)]; o = join(obs, 'poplar'); o.location = (0, 0, -600); return o
    trees = [poplar(41), poplar(42)]
    for i, (x, y, k_) in enumerate(((-6.4, 27, 1.), (-7.8, 28.5, 1.15), (-5.2, 31.5, .9), (8.0, 25.5, 1.05), (9.6, 27, .9), (11, 33, 1.2), (-10, 37, 1.2), (4.5, 44, 1.1), (6.2, 46, 1.2), (-3.5, 49, 1.2), (-12, 24, .8), (14, 28, .9))): instance(trees[i % 2], (x, y, gz(x, y) - .1), (0, 0, i * 1.3), k_)


if __name__ == '__main__':
    which, height, samples, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; crop = tuple(map(float, sys.argv[5].split(','))) if len(sys.argv) > 5 and sys.argv[5] else None
    t = time.time(); s, m = build(); dress(s, m); print('built', round(time.time() - t, 1)); shoot(ARENA, which, height, out, samples, crop); print('done', round(time.time() - t, 1))
