"""Surfaces for the round arenas, as Blender shader nodes. Everything is worked out from where a point is in the world, so a wall needs no
picture laid on it, and any length of wall keeps level courses. One unit is one board square, about 1.7 metres.
Each maker returns a material and remembers which fine grain the game lays over it up close (`GRAIN`, courts/round/build/grain.py)."""
import bpy
GRAIN = ['stone', 'plaster', 'earth', 'rock', 'wood', 'cloth', 'grass', 'metal']
def lin(h):
    if not isinstance(h, str): return tuple(h)[:3]
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)

class S:
    """a number or a colour inside a material, with ordinary arithmetic"""
    def __init__(s, g, k): s.g, s.k = g, k
    def _m(s, op, *o, clamp=False):
        n = s.g.n('ShaderNodeMath', operation=op, use_clamp=clamp)
        for i, x in enumerate((s,) + o): s.g.put(x, n.inputs[i])
        return S(s.g, n.outputs[0])
    def __add__(s, o): return s._m('ADD', o)
    def __sub__(s, o): return s._m('SUBTRACT', o)
    def __mul__(s, o): return s._m('MULTIPLY', o)
    def __truediv__(s, o): return s._m('DIVIDE', o)
    def __rmul__(s, o): return s * o
    def __radd__(s, o): return s + o
    def __rsub__(s, o): return (s * -1) + o
    def __pow__(s, o): return s._m('POWER', o)
    def __gt__(s, o): return s._m('GREATER_THAN', o)
    def __lt__(s, o): return s._m('LESS_THAN', o)
    def abs(s): return s._m('ABSOLUTE')
    def floor(s): return s._m('FLOOR')
    def fract(s): return s._m('FRACT')
    def sin(s): return s._m('SINE')
    def sqrt(s): return s._m('SQRT')
    def min(s, o): return s._m('MINIMUM', o)
    def max(s, o): return s._m('MAXIMUM', o)
    def clamp(s): return s._m('ADD', 0, clamp=True)
    def step(s, a, b):
        """0 at a, 1 at b, smooth between (a may be the larger)"""
        n = s.g.n('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); s.g.put(s, n.inputs[0]); f = a > b
        for i, v in zip((1, 2, 3, 4), (b, a, 1, 0) if f else (a, b, 0, 1)): n.inputs[i].default_value = v
        return S(s.g, n.outputs[0])

class G:
    """one material being made. g.P position, g.N normal, g.x g.y g.z, g.u along a wall, g.up how much it faces the sky"""
    def __init__(g, name, grain):
        g.m = bpy.data.materials.new(name); g.m.use_nodes = True; g.t = g.m.node_tree; g.m['grain'] = GRAIN.index(grain); g.b = g.t.nodes['Principled BSDF']; g.b.inputs['Roughness'].default_value = .95
        g.b.inputs['Specular IOR Level'].default_value = 0
        geo = g.n('ShaderNodeNewGeometry'); g.P, g.N = geo.outputs['Position'], geo.outputs['True Normal']; g.x, g.y, g.z = g.split(g.P); g.nx, g.ny, g.up = g.split(g.N)
        l = (g.nx * g.nx + g.ny * g.ny).sqrt().max(1e-4); g.u = (g.x * (g.ny * -1) + g.y * g.nx) / l; g.flat = g.up.abs() > .7   # a wall's own sideways measure
        a = g.n('ShaderNodeAttribute', attribute_name='tint'); g.tint = a.outputs['Color']
    def n(g, kind, **k):
        n = g.t.nodes.new(kind)
        for a, v in k.items(): setattr(n, a, v)
        return n
    def put(g, v, sock):
        if isinstance(v, S): g.t.links.new(v.k, sock)
        elif hasattr(v, 'links'): g.t.links.new(v, sock)
        elif isinstance(v, str) or isinstance(v, (tuple, list)) and len(v) == 3 and sock.type == 'RGBA': sock.default_value = (*lin(v), 1)
        else: sock.default_value = v
    def split(g, v): n = g.n('ShaderNodeSeparateXYZ'); g.put(v, n.inputs[0]); return [S(g, o) for o in n.outputs]
    def vec(g, x, y, z=0): n = g.n('ShaderNodeCombineXYZ'); [g.put(v, n.inputs[i]) for i, v in enumerate((x, y, z))]; return n.outputs[0]
    def noise(g, scale, detail=4, rough=.55, v=None, warp=0, stretch=None):
        """cloudy noise, about .25 to .75. stretch=(x,y,z) multiplies the place first: (1,1,.1) makes runs down a wall"""
        if stretch: v = g.vec(g.x * stretch[0], g.y * stretch[1], g.z * stretch[2])
        n = g.n('ShaderNodeTexNoise'); g.put(v or g.P, n.inputs['Vector']); g.put(scale, n.inputs['Scale']); n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; n.inputs['Distortion'].default_value = warp; return S(g, n.outputs[0])
    def cells(g, scale, v=None, kind='F1', rand=1):
        """(distance, a random number for each cell); kind 'DISTANCE_TO_EDGE' gives the gaps between cells"""
        n = g.n('ShaderNodeTexVoronoi', feature=kind); g.put(v or g.P, n.inputs['Vector']); n.inputs['Scale'].default_value = scale; n.inputs['Randomness'].default_value = rand
        r = None
        if 'Color' in n.outputs and n.outputs['Color'].enabled: r = g.split(n.outputs['Color'])[0]
        return S(g, n.outputs['Distance']), r
    def mix(g, k, a, b, how='MIX'):
        n = g.n('ShaderNodeMix', data_type='RGBA', blend_type=how, clamp_factor=True); i = [x for x in n.inputs if x.enabled]; g.put(k, i[0]); g.put(a, i[1]); g.put(b, i[2]); return [o for o in n.outputs if o.enabled][0]
    def times(g, c, k): return g.mix(1.0, c, g.vec(k, k, k), 'MULTIPLY')
    def ramp(g, k, stops):
        n = g.n('ShaderNodeValToRGB'); g.put(k, n.inputs[0]); e = n.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = (*lin(c), 1)
        return n.outputs[0]
    def crevice(g, reach=.35, samples=6):
        """1 in the open, 0 deep in a corner: where dirt gathers"""
        n = g.n('ShaderNodeAmbientOcclusion', samples=samples); n.inputs['Distance'].default_value = reach; return S(g, n.outputs['AO'])
    def blocks(g, w, h, gap=.02, jitter=.35, u=None, v=None):
        """courses of cut stone: (joint 0..1, a random number for each block, another)"""
        u = u or g.u; v = v or g.z; r = (v / h).floor(); k = ((r * 12.9898).sin() * 43758.5453).fract(); W = w * 1.0
        q = u / W + k * .9 + .5 * r; i = q.floor(); cut = ((i * 78.233 + r * 37.719).sin() * 43758.5453).fract()
        fu, fv = q.fract(), (v / h).fract(); wob = (g.noise(3.0 / h, 2) - .5) * gap * .7
        eu = (fu.min(1 - fu)) * W + wob; ev = (fv.min(1 - fv)) * h + wob; j = eu.min(ev).step(gap * .5, gap * .5 * .25)
        two = ((i * 26.651 + r * 91.17).sin() * 24634.6345).fract(); return j, cut, two
    def done(g, col, bump=None, strength=.5, far=.03, emit=None, rough=None):
        c = g.mix(1.0, col, g.tint, 'MULTIPLY'); g.put(c, g.b.inputs['Base Color'])
        if bump is not None: n = g.n('ShaderNodeBump'); n.inputs['Strength'].default_value = strength; n.inputs['Distance'].default_value = far; g.put(bump, n.inputs['Height']); g.t.links.new(n.outputs[0], g.b.inputs['Normal'])
        if emit: g.b.inputs['Emission Color'].default_value = (*lin(emit[0]), 1); g.b.inputs['Emission Strength'].default_value = emit[1]
        return g.m

def stone(name, base, dark=None, blocks=(.9, .45), gap=.022, vary=.22, stain=.5, foot='#8d7454', bump=.55, lichen=None, grain='stone', warm='#c98f55', footh=.9):
    """cut stone in level courses, each block a little different, pitted, stained by rain from above and by the ground below"""
    g = G(name, grain); d = dark or tuple(x * .62 for x in lin(base)); big = g.noise(.35, 5); mid = g.noise(2.4, 6, .62); fine = g.noise(16, 5, .7); pits = g.cells(11)[0].step(.22, .05) * g.noise(1.3, 3).step(.45, .62)
    c = g.mix(big.step(.38, .64), base, g.mix(.45, base, warm)); c = g.mix(mid.step(.52, .78) * .7, c, d); h = mid * .5 + fine * .35 - pits * .5
    if blocks:
        j, a, b = g.blocks(blocks[0], blocks[1], gap); fj, fa, fb = g.blocks(blocks[0] * 1.15, blocks[0] * .9, gap, u=g.x, v=g.y); j = j * (1 - g.flat) + fj * g.flat; a = a * (1 - g.flat) + fa * g.flat; b = b * (1 - g.flat) + fb * g.flat
        c = g.times(c, 1 - vary * .55 + a * vary); c = g.mix(b.step(.72, 1) * .35, c, warm); c = g.mix(j * .62, c, tuple(x * .30 for x in lin(base))); h = h + (1 - j) * 1.6 + a * .5
    run = g.noise(1.5, 4, .6, stretch=(1, 1, .09)).step(.52, .74) * (1 - g.flat); c = g.mix(run * stain * .55, c, d); ao = g.crevice(.4); c = g.mix((1 - ao).step(.25, .8) * .5, c, tuple(x * .4 for x in lin(base)))
    if foot: c = g.mix(g.z.step(footh, 0) * g.noise(1.8, 4).step(.3, .6) * .5 * (1 - g.flat), c, foot)
    if lichen: c = g.mix(g.noise(3.1, 6, .7).step(.58, .68) * .4, c, lichen)
    return g.done(c, h, bump, .03)
def plaster(name, base, vary=.16, stain=.55, chips=None, foot='#94764f', bump=.45, footh=.9):
    """mud or lime plaster put on by hand, washed thin by rain; chips: the brick or stone that shows where it has fallen"""
    g = G(name, 'plaster'); big = g.noise(.5, 4); mid = g.noise(2.2, 6, .6, warp=.5); fine = g.noise(20, 4, .7); c = g.times(g.mix(big.step(.35, .65), base, g.mix(.35, base, '#b98a58')), 1 - vary + mid * vary * 2); h = mid * .8 + fine * .25
    run = g.noise(1.9, 4, .6, stretch=(1, 1, .07)).step(.5, .72) * (1 - g.flat); c = g.mix(run * stain * .5, c, tuple(x * .55 for x in lin(base)))
    if chips: k = g.noise(.9, 6, .68).step(.625, .645) * (1 - g.flat); j, a, b = g.blocks(.34, .15, .02); c = g.mix(k, c, g.mix(j, g.times(chips, .8 + a * .4), tuple(x * .4 for x in lin(chips)))); h = h * (1 - k) + k * (-.8 + (1 - j) * .5)
    if foot: c = g.mix(g.z.step(footh, 0) * g.noise(2.1, 5).step(.28, .6) * .6 * (1 - g.flat), c, foot)
    c = g.mix((1 - g.crevice(.35)).step(.3, .85) * .45, c, tuple(x * .4 for x in lin(base))); return g.done(c, h, bump, .03)
def paving(name, base, size=(1.1, .8), gap=.03, vary=.3, dust='#c9a877', dusty=.5, bump=.5, wild=False, dark=None):
    """a floor of flagstones, rows of cut slabs or (wild) any shape, with dust lying in the joints and worn smooth between"""
    g = G(name, 'stone'); mid = g.noise(2.1, 6, .62); big = g.noise(.28, 4); d = dark or tuple(x * .6 for x in lin(base))
    if wild: v = g.vec(g.x + (g.noise(.8, 2) - .5) * .4, g.y, 0); e, _ = g.cells(1 / size[0], v, 'DISTANCE_TO_EDGE'); _, a = g.cells(1 / size[0], v); j = (e * size[0]).step(gap, gap * .3); b = (a * 57.3).fract()
    else: j, a, b = g.blocks(size[0], size[1], gap, u=g.x, v=g.y)
    c = g.times(g.mix(mid.step(.42, .75), base, d), 1 - vary * .55 + a * vary); c = g.mix(b.step(.7, 1) * .3, c, '#b98e62'); c = g.mix(j * .8, c, tuple(x * .28 for x in lin(base))); c = g.mix(big.step(.44, .68) * dusty + j * dusty * .4, c, dust); h = mid * .35 + (1 - j) * 1.3 + a * .3 + g.noise(13, 4) * .25
    return g.done(c, h, bump, .025)
def earth(name, base, dark, grass=None, grow=.5, pebbles=.4, stone='#d2bd92', bump=.6, grain='earth', bed=None):
    """bare ground: two soils, pebbles, tracks and (grass) turf that thins out. Painted further by the land's own tint"""
    g = G(name, grain); big = g.noise(.13, 6, .6); mid = g.noise(1.1, 6, .65); fine = g.noise(9, 5, .7); c = g.mix((big * .6 + mid * .4).step(.4, .6), dark, base); c = g.times(c, .82 + fine * .36); h = mid + fine * .4
    if pebbles: e, r = g.cells(5.5); k = e.step(.20, .14) * (r < pebbles * .5) * (1 - 0); c = g.mix(k, c, g.times(stone, .7 + r * .9)); h = h + k * .5
    if grass: k = (g.noise(.22, 6, .62) * .55 + g.noise(2.6, 5, .7) * .45).step(.62 - grow * .28, .68 - grow * .22); c = g.mix(k * .92, c, g.mix(g.noise(5, 5, .7).step(.35, .65), grass, tuple(x * .5 for x in lin(grass)))); h = h + k * g.noise(24, 3) * .8
    return g.done(c, h, bump, .05)
def rock(name, beds, thick=1.1, tilt=(.05, .02), bump=.9, grain='rock', dust=None, warp=.6, crack=.5):
    """living rock in beds: beds is a list of colours from the lowest up, repeated. Ledges catch dust or turf"""
    g = G(name, grain); w = (g.noise(.22, 5) - .5) * warp * 3 + (g.noise(1.6, 5, .65) - .5) * warp * .5; q = (g.z + g.x * tilt[0] + g.y * tilt[1] + w) / (thick * len(beds)); f = q.fract(); n = len(beds)
    c = g.ramp(f, [((i + e) / n + (.0 if e else .0), c) for i, c in enumerate(beds) for e in (.08, .92)]); fine = g.noise(1.3, 7, .7, stretch=(.35, .35, 3.2)); mid = g.noise(2.6, 6, .65); c = g.times(c, .70 + fine * .6); c = g.times(c, .8 + mid * .4)
    cr = g.cells(.9, g.vec(g.x + w, g.y + w, g.z * .45), 'DISTANCE_TO_EDGE')[0].step(.05, .0) * crack; c = g.mix(cr * .6, c, tuple(x * .25 for x in lin(beds[0])))
    if dust: c = g.mix(g.up.step(.55, .85) * g.noise(.9, 5).step(.34, .56), c, dust)
    c = g.mix((1 - g.crevice(.9)).step(.3, .9) * .5, c, tuple(x * .35 for x in lin(beds[0]))); return g.done(c, fine * 1.2 + mid * .7 - cr * 1.2, bump, .10)
def wood(name, base, dark=None, along='z', bump=.4):
    g = G(name, 'wood'); k = {'x': (.12, 1, 1), 'y': (1, .12, 1), 'z': (1, 1, .12)}[along]; a = g.noise(9, 5, .65, stretch=k); b = g.noise(1.4, 3); return g.done(g.times(g.mix(a.step(.38, .66), dark or tuple(x * .45 for x in lin(base)), base), .8 + b * .4), a, bump, .015)
def cloth(name, cols, each=.16, along='u', fringe=None):
    """woven cloth; several colours make stripes as wide as `each`. along: 'u' across a wall, 'z' up it, 'x' or 'y' over the ground"""
    g = G(name, 'cloth'); q = {'u': g.u, 'z': g.z, 'x': g.x, 'y': g.y}[along]; n = len(cols); c = cols[0]
    if n > 1:
        f = (q / (each * n)).fract()
        for i in range(1, n): c = g.mix((f > i / n), c, cols[i])
    return g.done(g.times(c if not isinstance(c, str) else g.mix(0.0, c, c), .84 + g.noise(3, 4) * .32), g.noise(30, 2), .15, .01)
def plain(name, base, grain='plaster', vary=.2, emit=None):
    g = G(name, grain); return g.done(g.times(g.mix(0.0, base, base), 1 - vary / 2 + (g.noise(3.5, 5, .65) - .5) * vary * 2), g.noise(8, 4), .2, .02, emit)
def tiles(name, base, w=.24, l=.34, vary=.35):
    """a clay roof: rounded tiles in rows down the slope"""
    g = G(name, 'plaster'); u = g.u; r = g.z / (l * .42); q = (u / w).fract(); k = (q - .5).abs() * 2; a = (((u / w).floor() * 12.99 + r.floor() * 78.2).sin() * 43758.5).fract(); c = g.times(g.mix(a.step(.6, 1) * .5, base, '#d98f5c'), 1 - vary / 2 + a * vary); c = g.times(c, k.step(1, .45) * .55 + .45); c = g.times(c, r.fract().step(0, .16) * .4 + .6); return g.done(c, (1 - k * k) * 1.5 + r.fract(), .8, .05)
