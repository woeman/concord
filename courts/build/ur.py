"""Saga I at Ur (Tell el-Muqayyar, southern Iraq), about 2050 BC, at first light: the quay before the ziggurat of Nanna, the moon god, with the full
moon going down behind it and the spring tide coming in over the bricks.
    AGORA=../../../Agora python3 ur.py <desk|phone> <height> <samples> <out.exr> [crop]

The builders are Agora's own (blender/saga-film in woeman/agora), read from a copy beside this repo and never changed; the walls are laid by susa.py.
What is true and what is ours: ../NOTES.md.
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = os.environ.get('AGORA', os.path.join(HERE, '../../../Agora')); sys.path[:0] = [HERE, os.path.join(AGORA, 'blender/saga-film')]
from stage import *
import saltroad as camp, stage_cams
from susa import wallface, plate, strip, brick, S01, CLAY, TURQ, WHITE, DARK, GOLD
from lastpool import smooth, quick, reeds, reed_mat
ARENA = 'ur'; CAMERA = {'desk': ((0, 2.35, -2.1), .405, 18.3, 1.04, .47), 'phone': ((0, 1.9, -2.6), .49, 18.7, .556, .741)}; stage_cams.CAMERAS[ARENA] = CAMERA      # our own, since Agora films no picture here: as near the board as its other courts
SUN = (-.50, -.76, .40)            # first light, low, from behind the near left corner. ur.js must use the same
MOON = {'desk': (23.5, 1.0, 1.25), 'phone': (14.5, 3.8, 1.35)}      # azimuth, height, radius in degrees; bake.py paints it in the same place
DRAFT = float(os.environ.get('DRAFT', 1)); F32 = np.float32
WATER = -.10
DEEP = bool(os.environ.get('DEEP'))          # the second picture: the same place, with the flood closed over it
Z1, Z2, Z3 = 4.6, 6.6, 8.5        # the tops of the ziggurat's three stages
YZ = 26.                           # its front
FIRES = ((-6.0, 7.0, 0, 1.), (6.0, 7.0, 0, 1.), (-7.0, -4.9, 0, .95), (7.0, -4.9, 0, .95))      # x, y, foot, size; ur.js burns the same


# ------------------------------------------------------------------ materials
def paved(name='paved', wet=0.):
    """Ur's square stamped bricks, buff to rose, set in bitumen; near the edge the tide has wetted them dark and glossy."""
    k = Nodes(name); isl = k.geo.outputs['Random Per Island']; a = k.noise(.7, 6, .6); b = k.noise(7, 8, .68); c = k.noise(40, 5, .72)
    col = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', a, .4), k.math('MULTIPLY', b, .6)), .34, .66), (.385, .275, .200), (.600, .465, .345))
    col = k.mix(k.math('MULTIPLY', k.ramp(isl, .60, 1.), .40), col, (.68, .53, .39)); col = k.mix(k.math('MULTIPLY', k.ramp(isl, .36, .0), .40), col, (.40, .235, .165))
    ao = k.n('AmbientOcclusion', samples=5); ao.inputs['Distance'].default_value = .12; col = k.mix(k.ramp(ao.outputs['AO'], .82, .30, 0, .7), col, (.055, .040, .034))
    z = k.sep(k.P)[2]; damp = k.ramp(k.math('ADD', z, k.math('MULTIPLY', k.math('SUBTRACT', a, .5), .10)), -.046, -.078) if not wet else k.ramp(a, .35, .6, wet * .6, wet)
    col = k.mix(k.math('MULTIPLY', damp, .52), col, (.150, .105, .080)); n = k.bump(b, .40, .022); n = k.bump(c, .40, .007, n)
    r = k.mixv(damp, .84, .16); return quick(k, k.principled(**{'Base Color': col, 'Roughness': r, 'Specular IOR Level': k.mixv(damp, .28, .60), 'Normal': n}), (.44, .31, .22, 1))


def precious(name='precious'):
    """Gold leaf, shell and lapis lazuli, as on the pair of goats from the Great Death Pit."""
    k = Nodes(name); o = k.n('TexCoord').outputs['Object']; a = k.noise(6, 6, .6, vec=o); c = k.noise(46, 4, .7, vec=o); sh, la = k.attr('shell'), k.attr('lapis')
    gold = k.mix(k.ramp(a, .35, .7), (.94, .60, .17), (.70, .38, .085)); shell = k.mix(a, (.62, .55, .43), (.86, .81, .70)); lapis = k.mix(k.ramp(c, .35, .65), (.012, .030, .180), (.040, .095, .420))
    col = k.mix(la, k.mix(sh, gold, shell), lapis); ao = k.n('AmbientOcclusion', samples=6); ao.inputs['Distance'].default_value = .07; col = k.mix(k.ramp(ao.outputs['AO'], .8, .3, 0, .75), col, (.07, .042, .025))
    stone_ = k.math('MAXIMUM', sh, la); return k.finish(k.principled(**{'Base Color': col, 'Metallic': k.math('SUBTRACT', 1, stone_), 'Roughness': k.mixv(stone_, .27, .42), 'Normal': k.bump(c, .15, .005)}))


def pitch(name='pitch'):
    """Bitumen over reeds: black-brown, dull on top, shining where it is wet."""
    k = Nodes(name); a = k.noise(3, 7, .65); b = k.noise(16, 5, .7); col = k.mix(k.ramp(a, .35, .7), (.026, .021, .019), (.095, .070, .052)); return k.finish(k.principled(**{'Base Color': col, 'Roughness': k.ramp(b, .3, .7, .38, .62), 'Normal': k.bump(b, .5, .012)}))


def tide(name='tide'):
    """The flood: thin and green-gold over the bricks, deep teal beyond, and the whole of the morning sky lying on it."""
    k = Nodes(name); P = k.P; y = k.sep(P)[1]; far = k.ramp(y, 14, 120); more = lambda near, off: k.mixv(far, near, off)      # rougher towards the skyline, so the moon lies in a long broken path
    n = k.bump(k.math('MULTIPLY', k.noise(.55, 4, .55, stretch=(.55, 1.5, 1)), more(.38, 1.)), .42, .30); n = k.bump(k.math('MULTIPLY', k.noise(2.6, 4, .55, stretch=(.7, 1.5, 1)), more(.35, 1.)), .40, .06, n); n = k.bump(k.noise(11, 3, .5), .07, .012, n)
    g = k.n('BsdfGlossy'); g.inputs['Roughness'].default_value = .045; g.inputs[0].default_value = (1, 1, 1, 1); k.link(n, g.inputs['Normal']); t = k.n('BsdfTransparent'); t.inputs[0].default_value = (.46, .66, .64, 1); d = k.n('BsdfDiffuse'); k.link(k.mix(k.noise(.12, 5), (.040, .150, .165), (.075, .215, .205)), d.inputs[0])
    thin = k.attr('thin'); k.link(k.mix(thin, (.46, .66, .64), (.86, .93, .90)), t.inputs[0]); a = k.n('MixShader'); k.link(k.mixv(thin, .50, .03), a.inputs[0]); k.t.links.new(t.outputs[0], a.inputs[1]); k.t.links.new(d.outputs[0], a.inputs[2]); fr = k.n('Fresnel'); fr.inputs[0].default_value = 1.33; k.link(n, fr.inputs['Normal']); m = k.n('MixShader'); k.link(k.math('ADD', k.math('MULTIPLY', fr.outputs[0], 2.1), .07, clamp=True), m.inputs[0]); k.t.links.new(a.outputs[0], m.inputs[1]); k.t.links.new(g.outputs[0], m.inputs[2]); return k.finish(m)


def halo(name='moonlight'):
    """What the water sees of the moon: a disc with a soft edge, so its path has one too."""
    k = Nodes(name); o = k.sep(k.n('TexCoord').outputs['Object']); r = k.math('SQRT', k.math('ADD', k.math('MULTIPLY', o[0], o[0]), k.math('MULTIPLY', o[1], o[1]))); r = k.math('DIVIDE', r, 1800 * math.tan(math.radians(1.25)) * 2.6); e = k.n('Emission'); e.inputs[0].default_value = (1., .90, .76, 1); k.link(k.math('MULTIPLY', k.math('POWER', k.ramp(r, 1., .12), 2.2), 2.2), e.inputs[1]); t = k.n('BsdfTransparent'); a = k.n('AddShader'); k.t.links.new(e.outputs[0], a.inputs[0]); k.t.links.new(t.outputs[0], a.inputs[1]); return k.finish(a)


def surface():
    """The top of the flood, far above the drowned quay: it is never seen, only the net of light it throws."""
    k = Nodes('surface'); P = k.P; w = k.warp(P, .55, .5); a = k.voronoi(.62, 'DISTANCE_TO_EDGE', vec=w); w2 = k.warp(P, .7, .35); b = k.voronoi(.37, 'DISTANCE_TO_EDGE', vec=w2); web = k.math('ADD', k.math('POWER', k.ramp(a, .22, .0), 2.6), k.math('MULTIPLY', k.math('POWER', k.ramp(b, .26, .0), 2.2), .7)); v = k.math('ADD', .20, k.math('MULTIPLY', web, .80), clamp=True)
    t = k.n('BsdfTransparent'); k.link(k.mix(v, (0, 0, 0), (1, 1, 1)), t.inputs[0]); o = mesh('surface', [(-300, -300, 13), (300, -300, 13), (300, 400, 13), (-300, 400, 13)], [(0, 1, 2, 3)], k.finish(t)); o.visible_camera = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False


def silt(name='silt'):
    k = Nodes(name); z = k.sep(k.P)[2]; a = k.noise(.4, 7, .65); g = k.noise(6, 6, .7); col = k.mix(k.ramp(g, .35, .65), (.300, .215, .145), (.480, .365, .250)); col = k.mix(k.math('MULTIPLY', k.ramp(a, .48, .62), .8), col, k.mix(g, (.075, .115, .035), (.190, .215, .080)))
    col = k.mix(k.ramp(z, WATER + .10, WATER, 0, .7), col, (.10, .075, .055)); n = k.bump(g, .5, .04); return quick(k, k.principled(**{'Base Color': col, 'Roughness': .92, 'Specular IOR Level': .15, 'Normal': n}), (.32, .25, .16, 1))


# ------------------------------------------------------------------ the quay
def top(x, y):
    """How high the bricks lie: level round the board, sinking under the tide towards the three edges, dry along the causeway."""
    d = np.maximum((np.abs(x) - 7.0) / 1.7, np.minimum((y - 7.7) / 1.3, (np.abs(x) - 2.3) / .5)); return -.042 - .125 * smooth(d)

def paving(m):
    R = m['R']; g = .50; C, S = [], []
    for j in range(int(-13 / g), int(9. / g)):
        for i in range(-19, 20):
            x, y = (i + .5 * (j % 2)) * g, (j + .5) * g + .02
            if abs(x) > 8.95 or (abs(x) < 4.0 and abs(y) < 4.72): continue
            a, b = max(x - g / 2, -8.72), min(x + g / 2, 8.72); x = (a + b) / 2                       # cut at the edge, so the quay ends in a line
            if b - a > .12: C.append((x, y, -.117 + R.normal(0, .0035))); S.append((b - a - .018, g - .018, .15))
    o = blocks('paving', C, S, m['paved'], wear=.016, bump=.005, cuts=(5, 5, 3), seed=3, chip=.4); camp.edit(o, lambda x, y, z: (x, y, z + top(x, y) + .042)); C, S = [], []      # the whole quay dips under the tide in one smooth fall
    for sg in (-1, 1):
        for y in np.arange(-4.9, 4.9, .40): C.append((sg * 4.05, y + .2, -.102)); S.append((.22, .385, .15))
        for x in np.arange(-4.2, 4.1, .40): C.append((x + .2, sg * 4.82, -.102)); S.append((.385, .26, .15))
    blocks('soldier', C, S, m['trim'], wear=.018, bump=.005, cuts=(4, 4, 3), seed=4, chip=.4)
    X, Y = np.meshgrid(np.arange(-8.95, 9., .1), np.arange(-13, 9.1, .1)); camp.sheet('mastic', X, Y, top(X, Y) - .022 + .008 * fbm(X * 3, Y * 3, octaves=3, seed=5), m['pitch'], keep=(np.abs(X) > 3.9) | (np.abs(Y) > 4.65))
    C, S = [], []
    for sg in (-1, 1): C += [(sg * 8.86, y + .3, -.245) for y in np.arange(-13, 9., .60)]; S += [(.30, .585, .15)] * len(np.arange(-13, 9., .60)); q = np.arange(2.6, 8.8, .60); C += [(sg * (x + .3), 9.02, -.245) for x in q]; S += [(.585, .30, .15)] * len(q)
    blocks('edge', C, S, m['damp'], wear=.03, bump=.008, cuts=(4, 5, 3), seed=9, chip=.5)
    # steps going down into the water, round the three sides
    C, S = [], []
    for q in range(4):
        z = -.30 - .20 * q; e = 8.98 + .42 * q
        for sg in (-1, 1):
            for y in np.arange(-13, 9.2 + .42 * q, .50): C.append((sg * (e + .19), y + .25, z)); S.append((.44, .485, .34))
        for x in np.arange(-e, e, .50):
            if abs(x + .25) > 2.5: C.append((x + .25, 9.0 + .42 * q + .19, z)); S.append((.485, .44, .34))
    blocks('quay-steps', C, S, m['paved'], wear=.03, bump=.008, cuts=(5, 5, 4), seed=6, chip=.6)
    # the causeway to the temple's gate
    C, S = [], []
    for j in range(int(8.9 / g), int(17.6 / g)):
        for i in range(-5, 6):
            x = (i + .5 * (j % 2)) * g
            if abs(x) < 2.42: C.append((x, (j + .5) * g + .02, -.045 - .075 - .030 * float(S01((abs(x) - 1.2) / 1.)) + R.normal(0, .005))); S.append((g - .018, g - .018, .15))
    blocks('causeway', C, S, m['damp'], wear=.018, bump=.006, cuts=(5, 5, 3), seed=7, chip=.5); C, S = [], []
    for sg in (-1, 1):
        for y in np.arange(9.0, 17.4, .62): C.append((sg * 2.52, y + .3, -.10 + R.normal(0, .01))); S.append((.34, .60, .46))
    blocks('causeway-kerb', C, S, m['trim'], wear=.04, bump=.012, cuts=(4, 6, 4), seed=8, chip=.7); blocks('causeway-core', [(0, 13.2, -.75)], (4.9, 9., 1.18), m['pitch'], bump=0)


def inlay(m):
    """The board's border, cut like the mosaics of Ur's royal graves: shell lozenges between triangles of lapis and red limestone, set in bitumen."""
    R = rng(12); V = {k: [] for k in ('lapis', 'shell', 'red')}
    def put(kind, pts, o, ax, z=.0445): c = np.mean(pts, 0); j = R.normal(0, .0018); V[kind].append([(*(o + ax @ (c + (np.array(p) - c) * .90)), z + j) for p in pts])
    def run(o, ax, length, w, n):
        s = length / n; h = w / 2
        for i in range(n):
            a, c, b = i * s, (i + .5) * s, (i + 1) * s; put('shell', [(a, 0), (c, -h), (b, 0), (c, h)], o, ax); up, dn = ('lapis', 'red') if i % 2 else ('red', 'lapis')
            put(up, [(a, h), (a, 0.), (c, h)], o, ax); put(up, [(b, h), (c, h), (b, 0.)], o, ax); put(dn, [(a, -h), (c, -h), (a, 0.)], o, ax); put(dn, [(b, -h), (b, 0.), (c, -h)], o, ax)
        for sg in (-1, 1):                                                                                         # a line of lapis on each side
            for i in range(n): put('lapis', [(i * s, sg * (h + .018)), ((i + 1) * s, sg * (h + .018)), ((i + 1) * s, sg * (h + .042)), (i * s, sg * (h + .042))], o, ax)
    E, N = np.eye(2), np.array([[0, -1], [1, 0]])
    for sg in (-1, 1): run(np.array([sg * 3.72, -4.62]), N, 9.24, .22, 42); run(np.array([-3.48, sg * 4.47]), E, 6.96, .22, 32)
    run(np.array([-3.46, 0.]), E, 6.92, .28, 28)
    for k_, q in V.items():
        P, F, c = [], [], 0
        for poly in q: P += poly; F.append(tuple(range(c, c + len(poly)))); c += len(poly)
        o = mesh('inlay-' + k_, P, F, m[k_])
        import bmesh
        b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); [f.normal_flip() for f in b.faces if f.normal.z < 0]; b.to_mesh(o.data); b.free()


# ------------------------------------------------------------------ the ziggurat
def facing(bay, holes=True):
    """Burnt brick in shallow piers, with the slits that let the mud core dry."""
    def paint(U, Z, w):
        n = max(1, round(w / bay)); f = np.abs((U / w * n) % 1 - .5) * 2; D = np.where(f < .56, .30, 0.) + .0; ink = np.zeros(U.shape, np.int8)
        if holes: g = (np.abs((U / (bay / 2) + .5 * np.floor(Z / .95)) % 1 - .5) * bay / 2 < .045) & (np.abs((Z / .95) % 1 - .5) * .95 < .15) & (Z > .5); D[g] -= .22
        plate(D, Z < .22, .42); return D, ink
    return paint

def glazed(U, Z, w):
    D = np.zeros_like(U); ink = np.full(U.shape, TURQ, np.int8); n = round(w / .9); f = np.abs((U / w * n) % 1 - .5) * 2; h = Z3 - Z2; plate(D, f < .5, .14); A = np.abs(U - w / 2); way = (A < .62) & (Z < 1.5); fr = (A < .95) & (Z < 1.8) & ~way
    ink[Z < .2] = CLAY; ink[Z > h - .22] = GOLD; plate(D, Z > h - .22, .22); D[fr] = .24; ink[fr] = GOLD; D[way] = -.6; ink[way] = CLAY; return D, ink

def portal(U, Z, w):
    D = np.zeros_like(U); ink = np.zeros(U.shape, np.int8); A = np.abs(U - w / 2); r = np.where(Z < 1.45, A, np.hypot(A, Z - 1.45)); plate(D, r < 1.08, .12); plate(D, A > w / 2 - .5, .14); D[r < .80] = -1.2; plate(D, Z > 2.65, .20); return D, ink

def ziggurat(m):
    R = m['R']; bk, trim, pv, dark = m['brick'], m['trim'], m['dry'], m['dark']; H1, H2, H3 = 13.6, 8.9, 3.7; G = .35
    b = .11; hold = lambda U, Z, w: (U > Z * b) & (U < w - Z * b)
    wallface('stage1', (-H1, YZ), (H1, YZ), Z1 - G, facing(2.2), bk, G, seed=21, px=.022, wear=.25, course=.13, length=.44, batter=b, keep=hold)
    wallface('stage2', (-H2, YZ + 4.4), (H2, YZ + 4.4), Z2 - Z1, facing(2.0, False), bk, Z1, seed=22, px=.022, wear=.25, course=.13, length=.44, batter=b, keep=hold)
    wallface('house', (-H3, YZ + 8.0), (H3, YZ + 8.0), Z3 - Z2, glazed, m['glaze'], Z2, seed=23, px=.02, wear=.12)
    for h, y, z0, z1 in ((H1 - .7, YZ + 1.0, 0, Z1 - .12), (H2 - .5, YZ + 4.9, Z1 - .2, Z2 - .1), (H3 - .1, YZ + 8.7, Z2 - .2, Z3 - .05)): blocks('core', [(0, y + 6, (z0 + z1) / 2)], (2 * h, 12, z1 - z0), trim, wear=.05, bump=0, cuts=(8, 4, 4))
    def rim(h, y, z, d, seed):                                                    # a lip of brick along each terrace, and its paving
        C, S = [], []
        for x in np.arange(-h, h, .62): C.append((x + .31, y + .22, z + .10 + R.normal(0, .012))); S.append((.60, .42, .42))
        for x in np.arange(-h, h, .8):
            for q in np.arange(.6, d, .8): C.append((x + .4, y + q + .3, z - .10 + R.normal(0, .008))); S.append((.78, .78, .2))
        blocks('terrace', C, S, pv, wear=.05, bump=.015, cuts=(4, 4, 3), seed=seed, chip=.7)
    rim(H1 - Z1 * b, YZ + Z1 * b - .25, Z1, 4.6, 31); rim(H2 - 2.5 * b, YZ + 4.4 + 2.5 * b - .25, Z2, 4., 32); rim(H3 + .2, YZ + 7.85, Z3, 4., 33)
    # the three stairs, a hundred steps each at Ur, meeting at the gate on the first terrace
    ZG = 3.7; n = 34; C, S, P, Q = [], [], [], []
    for i in range(n):
        z = G + (ZG - G) * (i + 1) / n; y = 17.4 + 7.0 * i / n
        cu = np.linspace(-1.55, 1.55, 6) if i % 2 else np.r_[-1.55, np.linspace(-1.55, 1.55, 6)[:-1] + .31, 1.55]      # joints broken from step to step
        for a, c in zip(cu[:-1], cu[1:]): C.append(((a + c) / 2, y + .32, z - .22 + R.normal(0, .004))); S.append((c - a - .01, .62, .44))
        for sg in (-1, 1):
            x = sg * (11.2 - 8.8 * i / n)
            for q in (0, 1): C.append((x, YZ - 1.55 + q * .72, z - .22 + R.normal(0, .004))); S.append((.60, .71, .44))
            if i % 2 == 0: P.append((sg * 1.82, y + .3, z / 2 + .22)); Q.append((.46, .56, z + .50)); P.append((x - sg * .13, YZ - 1.98, z + .06)); Q.append((.54, .30, .34))
    blocks('flight', C, S, pv, wear=.03, bump=.010, cuts=(4, 5, 4), seed=34, chip=.6); blocks('parapet', P, Q, trim, wear=.03, bump=.012, cuts=(4, 4, 12), seed=35, chip=.5)
    for sg in (-1, 1):                                                              # the brick face under each side stair
        a, c = (2.3, 11.6) if sg > 0 else (-11.6, -2.3); slope = lambda U, Z, w, sg=sg: Z < (ZG - G) * np.clip(((w - U if sg > 0 else U) - .1) / 8.8, 0, 1) + .10; wallface('stair-face', (a, YZ - 1.94), (c, YZ - 1.94), ZG + .1, facing(1.6, False), bk, G, seed=27 + sg, px=.02, wear=.25, course=.12, length=.40, keep=slope)
    blocks('podium', [(0, YZ - .5, ZG / 2)], (5.0, 4.2, ZG), trim, wear=.03, bump=.01, cuts=(12, 10, 14)); wallface('gate', (-2.5, YZ - 2.2), (2.5, YZ - 2.2), 3.0, portal, bk, ZG, seed=24, px=.018, wear=.15, course=.11, length=.38); blocks('gate-core', [(-1.7, YZ - .5, ZG + 1.4), (1.7, YZ - .5, ZG + 1.4), (0, YZ - .5, ZG + 2.62)], [(1.5, 3.1, 2.9), (1.5, 3.1, 2.9), (4.9, 3.1, .55)], trim, wear=.03, bump=.01, cuts=(6, 6, 6)); blocks('gate-top', [(x, YZ - 2.15, ZG + 3.12) for x in np.arange(-2.3, 2.4, .66)], (.44, .40, .34), trim, wear=.04, bump=.01, seed=36)
    DEEP or lamp((0, YZ - .9, ZG + 1.4), 160, (1., .58, .24), .2); C, S = [], []
    for i in range(16):
        for a in np.linspace(-1.1, 1.1, 5)[:-1]: C.append((a + .275, YZ + 1.6 + i * .19, Z1 + (Z2 - Z1) * (i + 1) / 16 - .2)); S.append((.54, .5, .40))
    blocks('upper-flight', C, S, pv, wear=.03, bump=.01, cuts=(4, 4, 4), seed=37); DEEP or lamp((0, YZ + 8.2, Z2 + .9), 60, (1., .55, .22), .2)
    # the walled terrace it stands on
    def low(U, Z, w): D = np.zeros_like(U); f = np.abs((U / 1.5) % 1 - .5) * 2; plate(D, f < .5, .16); plate(D, Z > 1.02, .22); plate(D, Z < .5, .22); return D, np.zeros(U.shape, np.int8)
    for sg in (-1, 1):
        a, c = (2.9, 22.) if sg > 0 else (-22., -2.9); wallface('precinct', (a, 16.6), (c, 16.6), 1.75, low, bk, -.45, seed=25 + sg, px=.018, wear=.35, course=.11, length=.38); blocks('precinct-core', [((a + c) / 2, 17.2, .42)], (19.0, .9, 1.62), trim, wear=.03, bump=.01, cuts=(30, 3, 3)); blocks('precinct-top', [(x, 16.95, 1.33 + R.normal(0, .01)) for x in np.arange(a + .3, c, .6)], (.58, .95, .16), pv, wear=.04, bump=.012, seed=38, chip=.7)
        blocks('gatepost', [(sg * 3.0, 16.9, .75), (sg * 3.0, 16.9, 2.02)], [(1.30, 1.5, 2.5), (1.46, 1.66, .16)], trim, wear=.04, bump=.012, cuts=(7, 7, 10), seed=39)
    blocks('platform', [(0, 32, -.35)], (45., 30.8, 1.36), m['silt'], wear=.05, bump=.02, cuts=(60, 40, 3)); C, S = [], []
    for x in np.arange(-2.6, 2.6, .52):
        for y in np.arange(16.3, 20, .52): C.append((x + .26, y, .28 + R.normal(0, .006))); S.append((.50, .50, .16))
    for i in range(3): C += [(x + .26, 15.62 + i * .30, .02 + .11 * i) for x in np.arange(-2.6, 2.6, .52)]; S += [(.50, .5, .22)] * 10
    blocks('forecourt', C, S, pv, wear=.02, bump=.006, seed=40, chip=.5)


# ------------------------------------------------------------------ the goats in the flowering tree
def make_goat(mat, seed=1):
    """One of the pair from the Great Death Pit, grown tall: a he-goat standing up against a golden bush. It looks along +x."""
    C = camp.capsule; parts = [C((-.07, 0, .92), (.10, 0, 1.52), .205, .225, (1, .86, 1)), (C((.12, 0, 1.58), (.23, 0, 1.96), .150, .095, (1, .85, 1)), .10), (C((.22, 0, 2.02), (.35, 0, 1.985), .098, .082, (1, .88, 1)), .05), (C((.35, 0, 1.98), (.53, 0, 1.90), .074, .046, (1, .85, 1)), .05), (C((-.22, 0, .98), (-.31, 0, 1.10), .055, .03), .04)]
    for s in (-1, 1):
        parts += [(C((-.06, s * .10, .88), (.06, s * .13, .62), .150, .082), .07), (C((.06, s * .13, .62), (-.10, s * .13, .34), .075, .046), .03), (C((-.10, s * .13, .34), (-.03, s * .13, .07), .044, .036), .02), (C((-.03, s * .13, .05), (.03, s * .13, .02), .046, .040), .02),
                  (C((.18, s * .12, 1.50), (.44, s * .14, 1.36), .090, .054), .06), (C((.44, s * .14, 1.36), (.60, s * .15, 1.58), .050, .036), .02), (C((.60, s * .15, 1.58), (.645, s * .15, 1.56), .040, .036), .02), (C((.20, s * .08, 2.06), (.12, s * .23, 2.05), .034, .016, (.7, 1, 1)), .02), (C((.335, s * .070, 2.02), (.345, s * .078, 2.02), .024, .020), .006)]
    f = camp.blend(parts, .06); fleece = lambda x, y, z: S01((z - .80 - .25 * S01((x - .02) / .1)) / .05) * S01((1.90 - z) / .05) * S01((.30 - x) / .04)
    def g(x, y, z): q = np.arctan2(y, -(x - .03)) * 3.2; r = z / .085; q = q + .5 * (np.floor(r) % 2); lock = np.clip(1 - 2 * np.hypot((q % 1 - .5) * 1.0, (r % 1 - .35) * .9), 0, 1); return f(x, y, z) - .030 * lock * fleece(x, y, z)
    V, Q = camp.nets(g, (-.42, -.36, -.03), (.72, .36, 2.20), .0125 if DRAFT < 1.5 else .02); x, y, z = V.T; w = fleece(x, y, z) > .5; eye = np.hypot(x - .345, z - 2.02) < .020; mane = w & ((z > 1.44) & (x < .30))
    P = [mesh('goat', V, Q, mat, smooth=True, attrs={'shell': (w & ~mane).astype(F32), 'lapis': (mane | eye).astype(F32)})]; one = lambda v, a, b: dict(shell=np.full(v, a, F32), lapis=np.full(v, b, F32))
    def dress_(o, a, b): n = len(o.data.vertices); [o.data.attributes.new(k_, 'FLOAT', 'POINT').data.foreach_set('value', v) for k_, v in one(n, a, b).items()]; P.append(o); return o
    for s in (-1, 1):                                                               # twisted horns, a beard
        t = np.linspace(0, 1, 70); pts = np.stack([.235 - .16 * t + .028 * np.cos(t * 19) * (1 - t * .4), s * (.045 + .20 * t + .028 * np.sin(t * 19) * (1 - t * .4)), 2.09 + .50 * t], -1); dress_(tube('horn', pts, .034 * (1 - t) ** .7 + .006, mat, 12), 0, 1)
    dress_(tube('beard', [(.41, 0, 1.95), (.425, 0, 1.87), (.43, 0, 1.79), (.405, 0, 1.68)], [.030, .036, .028, .004], mat, 10), 0, 1)
    # the bush: a stem, two boughs, leaves, and flowers of eight petals
    dress_(tube('stem', [(.74, 0, 0), (.75, 0, .5), (.73, 0, 1.0), (.75, 0, 1.7), (.77, 0, 1.85)], [.045, .038, .036, .030, .016], mat, 14), 0, 0)
    def flower(c, face, r=.115):
        c, face = np.array(c), np.array(face, float); face /= np.linalg.norm(face); a_ = np.cross(face, (0, 0, 1.)); a_ /= np.linalg.norm(a_); b_ = np.cross(a_, face)
        for q in range(8): e = math.cos(q * math.pi / 4) * a_ + math.sin(q * math.pi / 4) * b_; h = np.linspace(0, 1, 9); o = tube('petal', c + e * r * (.15 + .85 * h[:, None]) + face * (.015 * np.sin(h * 3))[:, None], .034 * np.sin(np.pi * (.10 + .899 * h)) ** .8 * r / .115, mat, 8); dress_(o, 0, 0)
        o = lathe('eye', [(.001, -.02), (.030, -.012), (.030, .012), (.001, .022)], mat, 14); o.data.transform(__import__('mathutils').Matrix.Translation(c + face * .02) ); dress_(o, 1, 0)
    def leaf(a, b, w): a, b = np.array(a), np.array(b); h = np.linspace(0, 1, 10)[:, None]; dress_(tube('leaf', a + (b - a) * h + np.array([0, 0, .06]) * np.sin(h * 3.1), (w * np.sin(np.pi * np.clip(h[:, 0], .004, .996)) ** .7), mat, 8), 0, 0)
    for s in (-1, 1):
        dress_(tube('bough', [(.74, 0, .82), (.74, s * .17, 1.02), (.70, s * .25, 1.35), (.69, s * .27, 1.80), (.70, s * .31, 2.17)], [.030, .028, .026, .022, .018], mat, 12), 0, 0); flower((.70, s * .31, 2.17), (-.15, s * .5, .3), .135); dress_(tube('twig', [(.70, s * .25, 1.35), (.88, s * .36, 1.66)], [.018, .012], mat, 8), 0, 0); flower((.88, s * .36, 1.66), (.5, s * .7, .2)); leaf((.74, 0, .55), (.90, s * .22, .80), .034); leaf((.70, s * .25, 1.40), (.60, s * .46, 1.62), .034); leaf((.74, 0, 1.25), (.92, s * .10, 1.48), .030)
    flower((.77, 0, 1.84), (.2, 0, .9), .13); o = join(P, 'goat'); o.location = (0, 0, -600); return o


# ------------------------------------------------------------------ boats and reed houses
def boat(mat, at, turn, length=4.6, beam=.62, seed=1, reed=None):
    if DEEP: return
    """A reed boat coated with bitumen, both ends curling up, as in the silver model from the royal graves."""
    t = np.linspace(-1, 1, 70); a = np.linspace(-1, 1, 22); T, A = np.meshgrid(t, a); w = beam * np.clip(1 - np.abs(T) ** 2.5, 0, 1) ** .75 + .035; rise_ = 1.10 * np.abs(T) ** 4.5; ca, sa = math.cos(turn), math.sin(turn)
    for k_, d in ((1., 0.), (.90, .045)):
        X = T * length / 2 * (1 - .06 * np.abs(T) ** 8); Y = np.sin(A * np.pi / 2) * w * k_; Z = .24 + rise_ - np.cos(A * np.pi / 2) * (.40 * (1 - .75 * T ** 4)) * k_ + d; Z = np.maximum(Z, .035) if d else Z; camp.sheet('hull', at[0] + X * ca - Y * sa, at[1] + X * sa + Y * ca, WATER + Z, mat)
    for s in (-1, 1): w1 = beam * np.clip(1 - np.abs(t) ** 2.5, 0, 1) ** .75 + .03; X, Y = t * length / 2, s * w1; tube('gunwale', np.stack([at[0] + X * ca - Y * sa, at[1] + X * sa + Y * ca, WATER + .25 + 1.10 * np.abs(t) ** 4.5], -1), .035, reed or mat, 8)
    for q in (-.35, .05, .42): X = q * length / 2; blocks('thwart', [(at[0] + X * ca, at[1] + X * sa, WATER + .19)], (.16, beam * 1.75, .05), reed or mat, rot=[turn], wear=.02)
    tube('pole', [(at[0] - 1.9 * ca - .2 * sa, at[1] - 1.9 * sa + .2 * ca, WATER + .75), (at[0] + 1.7 * ca + .1 * sa, at[1] + 1.7 * sa - .1 * ca, WATER + .30)], .022, reed or mat, 7)


def reed_house(at, turn, m, k_=1., long=5.2):
    """A hall of bundled reeds, as carved on Sumerian seals and troughs and still built in the marshes."""
    r = m['reeds']; ca, sa = math.cos(turn), math.sin(turn); W = lambda p: np.stack([at[0] + k_ * (p[..., 0] * ca - p[..., 1] * sa), at[1] + k_ * (p[..., 0] * sa + p[..., 1] * ca), at[2] + k_ * p[..., 2]], -1); a = np.linspace(0, np.pi, 34); bow = lambda s_: np.stack([np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .72 * 1.45 * s_, a * 0, np.sin(a) ** .80 * 2.05 * s_], -1)
    T, A = np.meshgrid(np.linspace(0, long, 60), a); B = bow(1.)[:, None] + np.stack([0 * T, T, 0 * T], -1); q = W(B); camp.sheet('matting', q[..., 0], q[..., 1], q[..., 2], m['mat'])
    for y in np.arange(0, long + .1, long / 7): tube('rib', W(bow(1.03) + np.array([0, y, 0])), .105 * k_ * (1.15 - .4 * np.sin(a)), r, 10)
    for i in range(3, 31, 4): tube('band', W(bow(1.045)[i] + np.stack([np.zeros(12), np.linspace(-.02, long + .02, 12), np.zeros(12)], -1)), .030 * k_, r, 6)
    u, z = np.meshgrid(np.linspace(-1.46, 1.46, 240), np.linspace(-.2, 2.08, 180)); inside = (np.abs(u) / 1.47) ** 2.78 + (z / 2.08) ** 2.5 < 1; door = (np.abs(u) < .40) & (z < 1.25); q = W(np.stack([u, .10 + .03 * np.sin(u * 40), z], -1)); camp.sheet('gable', q[..., 0], q[..., 1], q[..., 2], m['mat'], keep=inside & ~door)
    for s in (-1, 1):                                                                   # the ring-posts at the door
        h = np.linspace(0, 1, 16); tube('post', W(np.stack([s * (.62 + 0 * h), -.10 + 0 * h, h * 2.45], -1)), .105 * k_ * (1.1 - .35 * h), r, 12); b = np.linspace(3.35, -1.9, 26); tube('loop', W(np.stack([s * (.62 + .20 + .20 * np.cos(b)), -.10 + 0 * b, 2.47 + .20 * np.sin(b)], -1)), .052 * k_, r, 9)
        for z_ in np.arange(.3, 2.5, .32): o = lathe('tie', [(.118, 0), (.124, .02), (.118, .04)], r, 12, cap=False); p = W(np.array([s * .62, -.10, z_])); o.location = p; o.scale = (k_ * (1.05 - .3 * z_ / 2.5),) * 2 + (k_,)
    DEEP or lamp(W(np.array([0, 1.1, 1.0])), 70 * k_ * k_, (1., .52, .20), .15)


# ------------------------------------------------------------------ the flooded land
def land(x, y):
    """Water to the skyline: the city's mound on the left, dykes and islands of silt on the right."""
    town = np.hypot((x + 40) / 25., (y - 30) / 30.) + .16 * fbm(x * .09, y * .09, octaves=4, seed=31); isle = lambda cx, cy, r: 1.15 * np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / r ** 2) ** 1.6)
    z = -1.25 + 2.6 * smooth((1.06 - town) / .30) + isle(17.8, 15.2, 4.6) * 1.18 + isle(28, 29, 6.) * 1.16 + isle(14.2, 1.6, 2.1) * .95 + isle(39.5, 19, 5.5) * 1.16 + isle(33, 46, 8)
    for a, b, c in ((.10, 38, 1.0), (-.06, 58, 1.1), (.04, 82, 1.2), (.0, 120, 1.4)): d = np.abs(y - b - a * x - 2.5 * np.sin(x * .07 + b)); z = np.maximum(z, -1.25 + 1.55 * c * np.exp(-(d / (1.1 + b * .012)) ** 2) * (fbm(x * .05, y * 0 + b, octaves=3, seed=35) > -.28))
    return z + .13 * fbm(x * .55, y * .55, octaves=5, seed=32)


def build():
    s = start(); s.cycles.max_bounces = 7; s.cycles.diffuse_bounces = 4; light_groups('day', 'fire')
    if DEEP: sky((.18, -.42, .89), strength=.42, sun=13., size=.010, colour=(.62, .95, .92), zenith=(.10, .42, .50), horizon=(.02, .12, .17), power=.7)
    else: sky(SUN, strength=.70, sun=5.8, size=.014, colour=(1., .71, .46), zenith=(.17, .25, .60), horizon=(.86, .58, .58), power=.50)
    m = dict(R=rng(5), brick=brick(), paved=paved(), damp=paved('damp', .85), dry=stone('dry', (.60, .44, .31), (.42, .285, .195), stain=(.22, .13, .085), scale=1.2, dust=.25, pits=.6, island=.5, crack=.3), pitch=pitch(), silt=silt(), precious=precious())
    m['trim'] = stone('trim', (.60, .425, .295), (.42, .27, .185), stain=(.20, .12, .08), scale=1.3, dust=.22, pits=.6, island=.5, crack=.3); m['pale'] = stone('pale', (.84, .76, .63), (.67, .58, .46), stain=(.34, .24, .18), rough=.74, dust=.12, pits=.5, island=.42, crack=.35, edge=.3); m['dark'] = plain('dark', (.05, .03, .02), .95)
    m['lapis'] = stone('lapis', (.040, .095, .400), (.012, .030, .165), stain=(.02, .025, .06), scale=5, rough=.30, dust=.05, pits=.2, island=.7, crack=.2, edge=.1); m['shell'] = stone('shell', (.87, .82, .72), (.70, .64, .53), stain=(.45, .36, .26), scale=4, rough=.38, dust=.05, pits=.15, island=.4, crack=.2, edge=.1); m['red'] = stone('red', (.56, .120, .065), (.32, .055, .035), stain=(.16, .04, .03), scale=4, rough=.48, dust=.05, pits=.2, island=.6, crack=.2, edge=.1)
    m['reeds'] = stone('bundle', (.62, .47, .27), (.36, .255, .135), stain=(.16, .11, .06), scale=3, rough=.8, dust=0, pits=.3, island=.3, crack=0, edge=.2)
    k = Nodes('mat'); w = k.n('TexWave', wave_type='BANDS', bands_direction='DIAGONAL'); w.inputs['Scale'].default_value = 7; k.link(k.P, w.inputs['Vector']); col = k.mix(k.noise(3, 6, .65), (.30, .205, .105), (.60, .46, .27)); col = k.mix(k.math('MULTIPLY', w.outputs[1], .35), col, (.18, .12, .065)); m['mat'] = k.finish(k.principled(**{'Base Color': col, 'Roughness': .85, 'Normal': k.bump(w.outputs[1], .5, .02)}))
    # glaze for the house of the god: deep blue, not Elam's turquoise
    k = Nodes('blue'); t = k.attr('tone'); j = k.attr('joint'); g = k.attr('glazed'); b = k.noise(5, 7, .66); blue = k.mix(k.ramp(k.math('ADD', k.math('MULTIPLY', t, .6), k.math('MULTIPLY', b, .4)), .25, .75), (.012, .045, .210), (.045, .150, .440)); chip = k.ramp(k.noise(1.6, 8, .74), .60, .63); on = k.math('MULTIPLY', g, k.math('SUBTRACT', 1, chip)); col = k.mix(on, k.mix(b, (.42, .27, .185), (.60, .425, .295)), k.mix(k.attr('gold'), blue, (.80, .50, .14))); col = k.mix(k.math('MULTIPLY', j, .6), col, (.10, .075, .06)); m['glaze'] = k.finish(k.principled(**{'Base Color': col, 'Roughness': k.mixv(on, .88, .24), 'Normal': k.bump(b, .25, .02)}))
    court_floor(m['pale'], m['pitch']); inlay(m); paving(m); ziggurat(m); return s, m


def dress(s, m, which='desk'):
    R, trim = m['R'], m['trim']; gold = metal('gold', (.92, .60, .19), (.42, .22, .07), .26, .35); copper = metal('copper', (.72, .36, .19), (.13, .15, .11), .34, .5)
    # ---- the pair of goats at the head of the causeway
    g = make_goat(m['precious'])
    for sg in (-1, 1): instance(g, (sg * 3.80, 7.05, .48), (0, 0, 0 if sg < 0 else math.pi), (1.22,) * 3); blocks('plinth', [(sg * 3.34, 7.05, .02), (sg * 3.34, 7.05, .28)], [(1.62, 1.16, .30), (1.42, .96, .42)], m['pitch'], wear=.02, bump=.003, cuts=(9, 7, 5), seed=91 + sg)
    for sg in (-1, 1):                                                                 # their feet are inlaid like the board
        V, F, c = {k_: [] for k_ in ('lapis', 'shell', 'red')}, None, 0; x0, n, h = sg * 3.34 - .66, 11, .13; st = 1.32 / n
        for i in range(n):
            a, b, z = x0 + i * st, x0 + (i + 1) * st, .285; q = lambda *p: [(px_, 7.05 - .484, pz) for px_, pz in p]; e = .008; V['shell'].append(q((a + e, z), ((a + b) / 2, z - h + e), (b - e, z), ((a + b) / 2, z + h - e))); u, d = ('lapis', 'red') if i % 2 else ('red', 'lapis')
            for kind, zz in ((u, z + h), (d, z - h)): V[kind] += [q((a + e, zz), (a + e, z + (zz - z) * .14), ((a + b) / 2 - e, zz)), q((b - e, zz), (b - e, z + (zz - z) * .14), ((a + b) / 2 + e, zz))]
        for kind, polys in V.items():
            P, F, c = [], [], 0
            for p in polys: p = p if sum((p[i][0] * p[(i + 1) % len(p)][2] - p[(i + 1) % len(p)][0] * p[i][2]) for i in range(len(p))) > 0 else p[::-1]; P += p; F.append(tuple(range(c, c + len(p)))); c += len(p)
            mesh('plinth-inlay', P, F, m[kind])
    # ---- the moon god's sign, on copper poles along the causeway
    for y in (9.7, 12.4, 15.1):
        for sg in (-1, 1):
            x = sg * 2.52; o = lathe('pole', [(.12, 0), (.12, .10), (.06, .16), (.048, .5), (.046, 1.6), (.044, 2.5), (.075, 2.54), (.085, 2.60), (.05, 2.66), (.03, 2.74)], copper, 20); o.location = (x, y, .10); t = np.linspace(-1.25, 1.25, 40); r_ = .36; tube('crescent', np.stack([x + r_ * np.sin(t * 1.12), y + 0 * t, .10 + 2.74 + r_ - r_ * np.cos(t * 1.12)], -1), .062 * np.clip(1 - (np.abs(t) / 1.27) ** 2.2, .02, 1), gold, 14)
    # ---- fire, in copper bowls on tall pierced stands of clay such as stood before the gods
    clay = stone('clay', (.60, .37, .24), (.41, .225, .14), scale=3, dust=.15, pits=.2, island=0, crack=.12, edge=.1); coal = glow('coal', (1, .20, .03), 3.2)
    for x, y, z, k_ in FIRES:
        o = lathe('stand', [(.34, -.05), (.33, .02), (.27, .10), (.215, .30), (.19, .55), (.20, .78), (.26, .92), (.27, .97), (.20, .98)], clay, 44, .01); o.location = (x, y, z); o.scale = (k_,) * 3; o = lathe('bowl', [(.02, .93), (.16, .95), (.32, 1.03), (.43, 1.17), (.44, 1.20), (.40, 1.20), (.34, 1.12), (.02, 1.05)], copper, 44); o.location = (x, y, z); o.scale = (k_,) * 3
        for q in range(9):
            for zz, hh in ((.30, .15), (.56, .13)): a = (q + (zz > .4) * .5) * 2 * math.pi / 9; r_ = np.interp(zz, [.10, .30, .55, .78], [.27, .215, .19, .20]) * k_; blocks('slot', [(x + r_ * math.cos(a), y + r_ * math.sin(a), z + zz * k_)], (.03, .055, hh), m['dark'], rot=[a], wear=.004, bump=0, cuts=(2, 2, 2))
        rubble('coals', 90, lambda R: (x + np.clip(R.normal(0, .14), -.24, .24) * k_, y + np.clip(R.normal(0, .14), -.24, .24) * k_), coal, (.03, .085), 3, lambda a, b: z + 1.08 * k_) if not DEEP else None; None if DEEP else lamp((x, y, z + 1.6 * k_), 58, (1., .55, .20), .15)
    # ---- what the boats have brought: jars, baskets, a coil of rope
    jar = lathe('jar', [(.04, 0), (.13, .05), (.28, .30), (.32, .54), (.25, .80), (.12, .92), (.11, 1.0), (.16, 1.06), (.13, 1.06), (.09, .97), (.02, .8)], clay, 44, .03); jug = lathe('jug', [(.10, 0), (.13, .02), (.22, .20), (.23, .34), (.15, .50), (.07, .58), (.07, .68), (.10, .72), (.08, .72), (.05, .66), (.02, .5)], clay, 40, .03); bask = lathe('basket', [(.22, 0), (.25, .02), (.31, .20), (.34, .36), (.36, .38), (.33, .39), (.30, .36), (.02, .30)], m['mat'], 40, .02); seal = lathe('stopper', [(.001, 1.16), (.10, 1.13), (.15, 1.05), (.14, 1.0)], m['silt'], 24)
    for o in (jar, jug, bask, seal): o.location = (0, 0, -700)
    for o, x, y, k_ in ((jar, -7.7, 6.7, 1.), (jar, -7.95, 5.95, .9), (jar, -7.35, 7.35, .85), (jug, -7.35, 6.15, 1.), (bask, -7.75, 4.9, 1.05), (jar, 7.8, 6.3, 1.), (jug, 7.3, 6.6, .95), (bask, 7.75, 5.4, 1.), (bask, 7.45, 4.7, .85), (jar, -7.9, -2.6, .95), (jug, -7.55, -3.1, .9)):
        z = float(top(x, y)) - .02; instance(o, (x, y, z), (0, 0, x * 3), k_)
        if o is jar and k_ > .88: instance(seal, (x, y, z), (0, 0, 0), k_)
    t = np.linspace(0, 1, 260); tube('rope', np.stack([7.55 + (.12 + .22 * (t * 5 % 1)) * np.cos(t * 5 * 6.283), 3.55 + (.12 + .22 * (t * 5 % 1)) * np.sin(t * 5 * 6.283), top(7.55, 3.55) + .03 + .03 * np.sin(t * 40) ** 2], -1), .026, m['reeds'], 7)
    for sg, ys in ((-1, (2.6, -.9)), (1, (1.6, -2.3))):                                                 # mooring posts
        for y in ys: o = lathe('bollard', [(.15, -.5), (.15, .30), (.13, .46), (.18, .52), (.19, .60), (.12, .68), (.01, .70)], m['reeds'], 24, .02); o.location = (sg * 8.55, y, -.1)
    # ---- boats
    for x, y, a, l in ((-10.6, 1.0, 1.52, 5.0), (-12.3, 5.6, 1.15, 4.4), (10.7, -.4, 1.62, 5.0), (13.2, 9.3, .35, 4.6), (6.4, 13.4, .12, 4.4), (-7.6, 12.6, -.25, 4.8), (22., 21., .5, 4.6), (30, 12, .1, 5), (-14.5, -3.4, 1.7, 4.8), (13.6, -5.4, 1.3, 4.6)): boat(m['pitch'], (x, y), a, l, .56 + .02 * (l - 4), reed=m['reeds'])
    for x, y, r_ in ((-10.6, 1.6, .2), (-10.55, .7, .5), (-10.65, -.1, .9), (10.7, .6, .2), (6.7, 13.4, .3)): DEEP or instance(jar if r_ < .6 else bask, (x, y, WATER + .02), (0, 0, r_), .72)
    # ---- water to the skyline, the moon lying in it, silt under it
    X, Y = np.meshgrid(np.arange(-90, 90, .3 * DRAFT), np.arange(-16, 140, .3 * DRAFT)); Z = land(X, Y); Z = np.where((np.abs(X) < 10.8) & (Y < 11), -1.35, Z); Z = np.where((np.abs(X) < 21.5) & (Y > 16.9) & (Y < 47), -.2, Z); camp.sheet('land', X, Y, Z, m['silt']); terrain('sea-bed', -900, 900, -40, 1500, 30, 30, lambda x, y: -1.6 + 0 * x, m['silt'])
    if DEEP: surface()
    else:
        xs, ys = np.r_[-1500, np.arange(-13, 13.01, .1), 1500], np.r_[-60, np.arange(-15, 18.01, .1), 2600]; X, Y = np.meshgrid(xs, ys); d = np.maximum((np.abs(X) - 8.75) / 1.5, np.minimum((Y - 9.05) / 1.5, (np.abs(X) - 2.5) / .8)); thin = 1 - S01(d + .12 * fbm(X * 1.2, Y * 1.2, octaves=3, seed=41)); thin[[0, -1]] = 0; thin[:, [0, -1]] = 0; camp.sheet('tide', X, Y, X * 0 + WATER, tide(), attrs={'thin': thin ** 1.5}, index=1)
    az, el, rad = map(math.radians, MOON[which]); D = 1800; o = lathe('moon', [(.001, 0), (D * math.tan(rad) * 2.6, 0)], halo(), 60, cap=False); o.location = (D * math.sin(az) * math.cos(el), D * math.cos(az) * math.cos(el), D * math.sin(el)); o.rotation_euler = (math.pi / 2, 0, -az); o.visible_camera = o.visible_diffuse = o.visible_shadow = o.visible_transmission = False; o.lightgroup = 'day'; o.hide_render = DEEP
    # ---- islands, reeds, palms standing in the flood
    zat = lambda x, y: float(land(np.array([x * 1.]), np.array([y * 1.]))[0])
    reed_house((16.6, 13.2, -.06), -.52, m, 1.0); reed_house((26.5, 26.5, -.06), -.35, m, 1.0, 6.5); reed_house((38, 17, -.06), -.7, m, .9)
    rd = reeds(reed_mat(), 3); n = 0
    for i in range(1500):
        side = R.random(); x, y = (R.uniform(9.9, 44), R.uniform(-12, 60)) if side < .72 else (R.uniform(-22, -9.9), R.uniform(-13, 22)) if side < .93 else (R.uniform(-9, 9), R.uniform(10.5, 16)); z = zat(x, y); bedded = fbm(np.array([x * .22]), np.array([y * .22]), octaves=3, seed=44)[0]
        if abs(x) < 3.4 or z > WATER + .35 or (bedded < .24 and not (WATER - .35 < z < WATER + .15 and R.random() < .55)) or (abs(x) < 10.5 and bedded < .36) or any(abs(x - a) < 3 and abs(y - b) < 3 for a, b in ((-10.6, 1), (10.7, -.4), (13.2, 9.3), (16.6, 13.2), (15.2, 11.2), (17.8, 15.6), (26.5, 26.5), (25, 24.2))): continue
        instance(rd[i % 3], (x, y, WATER - .15), (0, 0, i * 1.7), R.uniform(.7, 1.25)); n += 1
    tree = palm_kit(3, greens=((.055, .100, .040), (.150, .205, .085)))
    for i, (x, y, h, l) in enumerate(((11.9, 5.2, 5.6, (.5, .1)), (14.6, 1.8, 6.4, (.7, .1)), (15.4, 3.0, 5.0, (.9, .4)), (13.6, 17.4, 6.0, (-.4, .2)), (20.4, 15.6, 6.6, (.8, .2)), (18.8, 9.4, 5.4, (.7, -.3)), (-12.2, 9.6, 6.0, (-.5, .2)), (-13.4, 2.6, 6.6, (-.9, 0)), (-14.6, 12.6, 5.6, (-.3, .3)), (-12.6, -2.2, 5.4, (-.7, -.2)), (-16.2, 7.0, 6.8, (-.8, .2)), (9.9, 19.4, 4.8, (.3, .1)), (-10.2, 19.2, 5.2, (-.4, .1)), (18.2, 21.5, 5.6, (.3, 0)), (-18.4, 20.8, 6.0, (-.3, 0)))): tree((x, y, max(zat(x, y), -1.0) - .1), h + .4, l, .95 + .1 * (i % 3), i * 1.3, i)
    crown = bpy.data.objects['crown']; bark = bpy.data.materials['bark']
    for i in range(330):
        y = R.uniform(24, 130); x = R.uniform(-1.05, 1.05) * (y + 22)
        if (abs(x) < 23 and y < 50) or zat(x, y) < WATER - .05 and R.random() < .86: continue
        h = R.uniform(4, 7); z = max(zat(x, y), -1.); lx = R.normal(0, .4); tube('far-trunk', [(x, y, z - .1), (x + lx * .4, y, z + h * .5), (x + lx, y, z + h)], [.17, .13, .12], bark, 6); instance(crown, (x + lx, y, z + h), (0, 0, i), R.uniform(.9, 1.2), 2)
    # ---- the city on its mound, lamps still burning
    wall = plaster('house', (.62, .47, .355), (.46, .325, .24), sandy=-9); hole = plain('windows', (.05, .035, .03)); lit = hole if DEEP else glow('lit', (1., .52, .17), 5.); C, S, D, DS, L, LS, B, BS = [], [], [], [], [], [], [], []; put = []
    for _ in range(2600):
        y = R.uniform(4, 66); x = R.uniform(-70, -15.5); w, d = R.uniform(2.6, 5.2, 2); z = zat(x, y)
        if z < .45 or any(abs(x - a) < (w + c) / 2 - .15 and abs(y - b) < (d + e) / 2 - .15 for a, b, c, e in put): continue
        put.append((x, y, w, d)); h = R.uniform(1.7, 3.0) * (1.55 if R.random() < .22 else 1); C.append((x, y, z + h / 2 - .4)); S.append((w, d, h + .8)); t_ = .16
        for q in ((x, y - d / 2 + t_ / 2, w, t_), (x, y + d / 2 - t_ / 2, w, t_), (x - w / 2 + t_ / 2, y, t_, d), (x + w / 2 - t_ / 2, y, t_, d)): B.append((q[0], q[1], z + h + .13)); BS.append((q[2], q[3], .32))
        if R.random() < .35: C.append((x + R.uniform(-.6, .6), y + .6, z + h + .45)); S.append((w * .45, d * .45, 1.1))
        for q in range(int(w)):
            on = R.random() < .16; (L if on else D).append((x - w / 2 + .8 + q, y - d / 2 - .01, z + h * R.uniform(.5, .72))); (LS if on else DS).append((.24, .08, .36)); 
        for q in range(int(d)): on = R.random() < .16; (L if on else D).append((x + w / 2 + .01, y - d / 2 + .8 + q, z + h * R.uniform(.5, .72))); (LS if on else DS).append((.08, .24, .36))
        if R.random() < .6: D.append((x + w / 2 + .01, y + R.uniform(-.3, .3) * d, z + .55)); DS.append((.08, .62, 1.3))
    blocks('town', C, S, wall, wear=.05, bump=.03, cuts=(5, 5, 4), seed=12); blocks('parapets', B, BS, wall, wear=.04, bump=.02, cuts=(6, 6, 2), seed=13); blocks('holes', D, DS, hole, wear=.01, bump=0, cuts=(1, 1, 1)); blocks('lit', L, LS, lit, wear=.01, bump=0, cuts=(1, 1, 1)); print('houses', len(put), 'reeds', n, flush=True)


if __name__ == '__main__':
    which, height, samples, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; crop = tuple(map(float, sys.argv[5].split(','))) if len(sys.argv) > 5 and sys.argv[5] else None
    import time; t = time.time(); s, m = build(); dress(s, m, which); print('built', round(time.time() - t, 1), flush=True)
    shoot(ARENA, which, height, out, samples, crop); print('done', round(time.time() - t, 1))
