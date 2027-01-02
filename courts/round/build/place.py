"""The maker of a round arena: a place modelled whole in Blender, its light worked out once and painted into it, and written small for the game.
    s = Place('jordan', sun=(x, y, z) as on the map, ...);  s.mat['wall'] = mats.stone(...);  s.box(...);  s.plant('olive', x, y, h=3);  s.finish()
Axes while building: x right, y AWAY from the player, z up (the game's x, -z, y). One unit is one board square, about 1.7 m; a person is about 1.05 tall.
See GUIDE.md. Shapes come from maps/iran/build/models/kit.py (box, lathe, slab, prism, tube, dome, mesh, at)."""
import gzip, json, math, os, sys, time
import bpy, numpy as np
from mathutils import Vector, Matrix
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '../../../maps/iran/build/models')]
import kit, mats, plants
from kit import Model, arch, rect, rnd, noise3, fbm, pi, sin, cos
from mats import lin
SHARED = os.path.join(HERE, '../shared'); OUT = os.environ.get('ROUND_OUT') or os.path.join(HERE, '..')
# the painted pictures: name -> (pixels across in the finished thing, furthest from the centre it is meant for)
SHEETS = {'floor': 2048, 'near': 4096, 'mid': 2048, 'land': 2048}

HARD = {'#9c6a45', '#33251b', '#6b4327', '#b98a3e', '#7a5636', '#b0623c', '#8a5a3a', '#8a4a35', '#1a100b', '#140d09', '#2a1d15', '#8d857b', '#b8935a', '#9a7a3a', '#7c8a3c', '#c9a566'}   # skin, hair, leather, bronze, wood: everything on a person that is not cloth
class Live:
    """a small thing lit by the game itself and drawn many times: a person, a camel, a jar, a bird. Colours are plain '#rrggbb'; '#ffffff' takes the colour given to each copy"""
    def __init__(s, model, smooth=35, cloth=False): s.m, s.smooth, s.cloth = model, smooth, cloth
    def arrays(s):
        v, n, c, f, woven = [], [], [], [], []; M = s.m; V = np.array(M.v, float); fn = []
        for q in M.f: a = V[q]; x = np.cross(a[1] - a[0], a[2] - a[0]) + (np.cross(a[2] - a[0], a[3] - a[0]) if len(q) > 3 else 0); fn.append(x)
        fn = np.array(fn); key = np.round(V * 2e3).astype(int); at = {}
        for i, q in enumerate(M.f):
            for j in q: at.setdefault(tuple(key[j]), []).append(i)
        lo, hi = V[:, 2].min(), V[:, 2].max(); cut = cos(s.smooth * pi / 180); U = fn / (np.linalg.norm(fn, axis=1, keepdims=True) + 1e-12)
        shade = s.hollows(V, M.f, U)
        for i, q in enumerate(M.f):
            name = M.mats[M.m[i]]; b = len(v); white = name[:7].lower() == '#ffffff'; col = np.array(lin(name[:7])) * (float(name[8:]) if len(name) > 8 else 1) if name.startswith('#') else np.array((.5, .4, .3))   # '#ffffff*.7' is the copy's colour, darker
            for j in q: near = [k for k in at[tuple(key[j])] if U[k] @ U[i] > cut]; m = fn[near].sum(0); v.append(V[j]); n.append(m / (np.linalg.norm(m) + 1e-12)); c.append((*(col * shade[j]), 1.0 if white else 0.0)); woven.append(1. if s.cloth and name not in HARD and not name.endswith('*1') else 0.)
            f += [(b, b + k, b + k + 1) for k in range(1, len(q) - 1)]
        return np.array(v), np.array(n), np.stack([np.full(len(v), -1.), np.array(woven)], 1), np.array(c), np.array(f)

    def hollows(s, V, F, U):
        """how much sky each corner sees: folds, armpits and the underside of a beard go dark, as they do in life"""
        from mathutils.bvhtree import BVHTree
        tree = BVHTree.FromPolygons([tuple(x) for x in V], [tuple(q) for q in F]); size = V[:, 2].max() - V[:, 2].min(); reach = size * .32; N = np.zeros_like(V); g = [(cos(2.399963 * i) * (1 - ((i + .5) / 28) ** 2) ** .5, sin(2.399963 * i) * (1 - ((i + .5) / 28) ** 2) ** .5, (i + .5) / 28) for i in range(28)]
        for i, q in enumerate(F):
            for j in q: N[j] += U[i]
        out = np.ones(len(V)); lo = V[:, 2].min()
        for j in range(len(V)):
            n = Vector(N[j]); n = n.normalized() if n.length > 1e-6 else Vector((0, 0, 1)); a = n.orthogonal().normalized(); b = n.cross(a); p = Vector(V[j]) + n * size * .006; got = tot = 0
            for x, y, z in g:
                d = a * x + b * y + n * z; w = z * (1.25 + d.z); tot += w; h = tree.ray_cast(p, d, reach)
                if h[0] is None and not (d.z < 0 and p.z + d.z * reach < lo): got += w
                elif h[0] is not None: got += w * (h[3] / reach) ** 1.5 * .7
                else: got += w * .55
            out[j] = .30 + .74 * (got / tot) ** 1.1
        return np.minimum(out, 1)

class Place(Model):
    def __init__(s, name, sun, sunlight=('#fff0d6', 3.1), sky=dict(top='#4f92d6', low='#dbe8ee', ground='#8a7a58', light=1.0), haze=dict(near=60, far=420, colour='#dbe8ee', high='#a9c4de', most=.8), exposure=1.0, size=1.0):
        bpy.ops.wm.read_factory_settings(use_empty=True); super().__init__(name); s.mat, s.g, s.sheet_now, s.hard, s.solid_now, s.so, s.tints, s.tint_now = {}, [], 'near', [], True, [], [], (1, 1, 1)
        s.sun = Vector((sun[0], -sun[2], sun[1])).normalized(); s.sunlight, s.sky, s.haze, s.exposure = sunlight, sky, haze, exposure; s.size = size
        s.lands, s.kinds, s.copies = [], {}, {}; s.extra = dict(fires=[], smoke=[], water=[], cloths=[], motes=None, birds=[], views=[], motion=[]); s.args = sys.argv[1:]; s.t0 = time.time()
    # ---- what a shape belongs to
    def on(s, sheet=None, solid=None, tint=None):
        """with s.on('mid', solid=False, tint=(r,g,b)): which picture the shapes inside are painted in, and whether the camera must go round them"""
        class Ctx:
            def __enter__(c): c.was = s.sheet_now, s.solid_now, s.tint_now; s.sheet_now = sheet or s.sheet_now; s.solid_now = s.solid_now if solid is None else solid; s.tint_now = tint or s.tint_now; return s
            def __exit__(c, *a): s.sheet_now, s.solid_now, s.tint_now = c.was
        return Ctx()
    def face(s, *a, **k): super().face(*a, **k); s.g.append(s.sheet_now); s.so.append(s.solid_now); s.tints.append(s.tint_now)
    def land(s, height, tint, mat, r0=0, r1=420, rings=130, around=220, grow=2.4, hole=None, solid=True):
        """the ground all round: height(x, y) -> z and tint(x, y, z) -> (r, g, b) multiplying the surface. Close rings are fine and far ones wide. hole(x, y) True leaves a gap for what you have modelled there"""
        s.lands.append(dict(h=height, t=tint, m=mat, r0=r0, r1=r1, rings=rings, around=around, grow=grow, hole=hole, solid=solid))
    # ---- living and repeated things
    def plant(s, kind, x, y, z=0, h=None, turn=None, tint=(1, 1, 1), lean=0, seed=None):
        """kinds: olive almond oak fig acacia cypress palm vine shrub oleander fern grass wheat reed flowers drygrass. Each has three shapes"""
        i = len(s.copies); q = sum(len(v) for v in s.copies.values()); k = int(rnd(q, 3) * 3) if seed is None else seed % 3; n = f'{kind}{k}'
        if n not in s.kinds: p = plants.MAKE[kind](k); s.kinds[n] = (*(np.array(a, float) for a in (p.v, p.n, p.uv, [(*c, 0) for c in p.c])), np.array(p.f), p.top, 'leaf')
        top = s.kinds[n][5]; t = rnd(q, 9) * 6.28 if turn is None else turn; f = (h or top) / top * (1 if h else .85 + .3 * rnd(q, 4)); s._copy(n, x, y, z, t, f, tint, lean)
    def live(s, name, build, smooth=35, cloth=False):
        """register a small model made with `build(m)`, lit by the game; then s.put(name, x, y, z, turn, k, tint)"""
        m = Model(name); build(m); v, n, uv, c, f = Live(m, smooth, cloth).arrays(); s.kinds[name] = (v, n, uv, c, f, v[:, 2].max(), 'live')
    def put(s, name, x, y, z=0, turn=0, k=1, tint=(1, 1, 1), lean=0, sway=0):
        more = [name] + [name + str(i) for i in (2, 3) if name + str(i) in s.kinds]; name = more[int(abs(x * 7.31 + y * 3.77) * 10) % len(more)]; at = s.M[-1] @ Vector((x, y, 0)); name += '_far' if name + '_far' in s.kinds and at.x ** 2 + at.y ** 2 > 361 else ''; s._copy(name, x, y, z, turn, k, wool(tint) if isinstance(tint, str) else tint, lean, sway)
    def _copy(s, n, x, y, z, t, k, tint, lean=0, sway=0): M = s.M[-1] @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(t, 4, 'Z') @ Matrix.Rotation(lean, 4, 'X') @ Matrix.Scale(k, 4); s.copies.setdefault(n, []).append((M, tint, sway))
    def _p(s, x, y, z): q = s.M[-1] @ Vector((x, y, z)); return [round(q.x, 3), round(q.z, 3), round(-q.y, 3)]
    def fire(s, x, y, z, size=.7): s.extra['fires'].append([*s._p(x, y, z), size])
    def smoke(s, x, y, z, size=2.0, tall=9, tone='#c9bfb4', k=.35): s.extra['smoke'].append(dict(at=s._p(x, y, z), size=size, tall=tall, tone=tone, k=k))
    def water(s, pts, z, kind='pool', deep='#0d4a5c', shallow='#3fa9a8', wave=1.0, flow=(0, 0)):
        """still or moving water over a plan [(x, y)...]; drawn by the game with the sky in it. kind: pool, river, sea"""
        s.extra['water'].append(dict(kind=kind, pts=[s._p(x, y, z) for x, y in pts], deep=deep, shallow=shallow, wave=wave, flow=[flow[0], -flow[1]]))
    def banner(s, a, b, drop, cols, each=.3, sway=1.0, mark=None, fringe=None, shape='flat'):
        """cloth hung between a and b (x, y, z), falling by `drop`, moving in the air. cols: stripes. mark: a plain shape in its middle ('disc','star','palm','bull','tower')"""
        s.extra['cloths'].append(dict(a=s._p(*a), b=s._p(*b), drop=drop, cols=cols, each=each, sway=sway, mark=mark, fringe=fringe, shape=shape))
    def birds(s, x, y, z, r=14, n=9, size=.35, tone='#2e2a28', speed=.25): s.extra['birds'].append(dict(at=s._p(x, y, z), r=r, n=n, size=size, tone=tone, speed=speed))
    def motes(s, n=120, tone='#ffd9a0', low=(-9, -9, .2), size=(18, 18, 6)): s.extra['motes'] = dict(n=n, tone=tone, low=[low[0], low[2], -low[1] - size[1]], size=[size[0], size[2], size[1]])
    def view(s, name, look, yaw, pitch, dist):
        """a scenic view for the arrow keys. look (x, y, z) in building axes; yaw 0 stands on the player's side, turning to the right; pitch up from level; radians"""
        s.extra['views'].append(dict(name=name, look=s._p(*look), yaw=yaw, pitch=pitch, dist=dist))
    # ---- making it
    def _world(s):
        sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.render.threads_mode = 'FIXED'; sc.render.threads = int(os.environ.get('THREADS', 2)); sc.cycles.max_bounces = 5; sc.cycles.diffuse_bounces = 3; sc.cycles.transparent_max_bounces = 64; sc.view_settings.view_transform = 'Standard'; sc.cycles.sample_clamp_indirect = 4
        L = bpy.data.lights.new('sun', 'SUN'); L.energy = s.sunlight[1]; L.color = lin(s.sunlight[0]); L.angle = .012; o = bpy.data.objects.new('sun', L); o.rotation_euler = s.sun.to_track_quat('Z', 'Y').to_euler(); sc.collection.objects.link(o)
        w = bpy.data.worlds.new('sky'); sc.world = w; w.use_nodes = True; t = w.node_tree; N, K = t.nodes, t.links; g = N.new('ShaderNodeTexCoord'); x = N.new('ShaderNodeSeparateXYZ'); K.new(g.outputs['Generated'], x.inputs[0]); r = N.new('ShaderNodeValToRGB'); m = N.new('ShaderNodeMapRange'); m.inputs[1].default_value, m.inputs[2].default_value = -1, 1; K.new(x.outputs[2], m.inputs[0]); K.new(m.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e.new(.5); e.new(.56)
        for q, p, c in zip(e, (.47, .5, .6, .95), (s.sky['ground'], s.sky['low'], s.sky['low'], s.sky['top'])): q.position, q.color = p, (*lin(c), 1)
        K.new(r.outputs[0], N['Background'].inputs[0]); N['Background'].inputs[1].default_value = s.sky.get('light', 1.0)
    def _objects(s):
        """one Blender object for each sheet, the land in rings, and every plant and live thing as a shadow caster that is not painted"""
        sc = bpy.context.scene; s.ob = {}; V = np.array(s.v, 'f')
        for sh in dict.fromkeys(s.g):
            idx = [i for i, g in enumerate(s.g) if g == sh]; used = sorted({j for i in idx for j in s.f[i]}); re = {j: k for k, j in enumerate(used)}; me = bpy.data.meshes.new(sh); me.from_pydata([s.v[j] for j in used], [], [[re[j] for j in s.f[i]] for i in idx]); ms = sorted({s.m[i] for i in idx}); [me.materials.append(s._surface(s.mats[q])) for q in ms]; me.polygons.foreach_set('material_index', [ms.index(s.m[i]) for i in idx])
            t = me.attributes.new('tint', 'FLOAT_COLOR', 'CORNER'); t.data.foreach_set('color', np.repeat(np.array([(*s.tints[i], 1) for i in idx], 'f'), [len(s.f[i]) for i in idx], 0).ravel()); a = me.attributes.new('solid', 'INT', 'FACE'); a.data.foreach_set('value', [int(s.so[i]) for i in idx])
            o = bpy.data.objects.new(sh, me); sc.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.0004); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=.7); s.ob[sh] = [o]
        for i, l in enumerate(s.lands): o = s._ground(l, i); s.ob.setdefault('land', []).append(o)
        for n, c in s.copies.items():
            v, nn, uv, col, f, top, what = s.kinds[n]; me = bpy.data.meshes.new(n); me.from_pydata(v.tolist(), [], f.tolist()); u = me.uv_layers.new(name='leaf'); u.data.foreach_set('uv', uv[f.ravel()].astype('f').ravel()); t = me.attributes.new('tint', 'FLOAT_COLOR', 'CORNER'); t.data.foreach_set('color', np.concatenate([col[:, :3], np.ones((len(col), 1))], 1)[f.ravel()].astype('f').ravel()); me.materials.append(s._leafy(what)); me.shade_smooth() if hasattr(me, 'shade_smooth') else None
            for M, tint, _ in c: o = bpy.data.objects.new(n, me); o.matrix_world = M; sc.collection.objects.link(o)
        for c in s.extra['cloths']:   # a flat stand-in for each hanging cloth, so that it throws its shadow
            a, b = (Vector((q[0], -q[2], q[1])) for q in (c['a'], c['b'])); d = Vector((0, 0, -c['drop'])); me = bpy.data.meshes.new('cloth'); side = (b - a).cross(d).normalized() * .06; side = side if side.dot(s.sun) > 0 else -side; a, b, d = a + side, b + side, d * {'flat': .93, 'tail': .8, 'point': .8}[c['shape']]; me.from_pydata([a, b, b + d, a + d], [], [(0, 1, 2, 3)]); me.materials.append(s._surface(c['cols'][0])); sc.collection.objects.link(bpy.data.objects.new('cloth', me))
    def _surface(s, n):
        if n in s.mat: return s.mat[n]
        if n.startswith('#'): s.mat[n] = mats.plain(n, n); return s.mat[n]
        raise KeyError(f'no surface called {n}: set s.mat[{n!r}] first')
    def _leafy(s, what):
        m = bpy.data.materials.get(what)
        if m: return m
        g = mats.G(what, 'grass'); u = g.n('ShaderNodeUVMap', uv_map='leaf'); bark = g.split(u.outputs[0])[0] < -.5
        if what == 'leaf': t = g.n('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(SHARED, 'leaves.webp'), check_existing=True); g.put(u.outputs[0], t.inputs[0]); c = g.mix(bark, t.outputs[0], '#ffffff'); g.put((mats.S(g, t.outputs[1]) > .4).max(bark), g.b.inputs['Alpha'])
        else: c = g.mix(0.0, '#ffffff', '#ffffff')
        return g.done(c)
    def _ground(s, l, i):
        A, N = l['around'], l['rings']; v, f, q, grow = [], [], [], l['grow']; rr = [l['r0'] + (l['r1'] - l['r0']) * (j / N) ** grow for j in range(N + 1)]
        for j, r in enumerate(rr):
            for a in range(A): t = (a + .5 * (j % 2)) / A * 2 * pi; x, y = cos(t) * r, sin(t) * r; v.append((x, y, l['h'](x, y)))
        for j in range(N):
            for a in range(A):
                b = (a + 1) % A; p = [j * A + a, j * A + b, (j + 1) * A + b, (j + 1) * A + a]; o = j % 2; T = [(p[0], p[3], p[2]), (p[0], p[2], p[1])] if o == 0 else [(p[0], p[3], p[1]), (p[1], p[3], p[2])]
                for t in T:
                    cx, cy = sum(v[k][0] for k in t) / 3, sum(v[k][1] for k in t) / 3
                    if r0_flat(v, t) or l['hole'] and l['hole'](cx, cy): continue
                    f.append(t)
        me = bpy.data.meshes.new(f'land{i}'); me.from_pydata(v, [], f); me.materials.append(s._surface(l['m'])); R = l['r1']; L = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', L); P = np.array(v); rad = np.hypot(P[:, 0], P[:, 1]); k = (rad / R) ** .5 * .49 / np.maximum(rad, 1e-6); uv = P[:, :2] * k[:, None] + .5; me['n'] = i
        u = me.uv_layers.new(name='bake'); u.data.foreach_set('uv', uv[L].astype('f').ravel()); t = me.attributes.new('tint', 'FLOAT_COLOR', 'POINT'); t.data.foreach_set('color', np.array([(*l['t'](*p), 1) for p in v], 'f').ravel()); a = me.attributes.new('solid', 'INT', 'FACE'); a.data.foreach_set('value', [int(l['solid'])] * len(me.polygons)); me.shade_smooth(); o = bpy.data.objects.new(f'land{i}', me); bpy.context.scene.collection.objects.link(o); return o
    def finish(s):
        """python3 <place>.py shots [name ...]   quick pictures from the views (and any s.shot), no painting
           python3 <place>.py bake draft|half|full [sheet ...]   paint the light in and write the arena (only those sheets if named)"""
        mode = s.args[0] if s.args else 'shots'; s._world(); s._objects(); tri = sum(len(p.vertices) - 2 for os_ in s.ob.values() for o in os_ for p in o.data.polygons); live = sum(len(s.kinds[n][4]) * len(c) for n, c in s.copies.items()); print(f'{s.name}: {tri} triangles standing, {live} in {sum(len(c) for c in s.copies.values())} plants and people, made in {time.time() - s.t0:.0f}s', flush=True)
        if mode == 'shots': return s._shots(s.args[1:])
        s._bake(s.args[1] if len(s.args) > 1 else 'draft', s.args[2:])
    def _shots(s, only):
        sc = bpy.context.scene; px = int(os.environ.get('PX', 960)); sc.render.resolution_x, sc.render.resolution_y = px, px * 9 // 16; sc.cycles.samples = int(os.environ.get('SPP', 12)); sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.clip_end = 2000; c.data.sensor_fit = 'VERTICAL'; c.data.angle_y = 38 * pi / 180; sc.collection.objects.link(c); sc.camera = c; out = os.environ.get('SHOTS', f'/tmp/round/{s.name}'); os.makedirs(out, exist_ok=True)
        board = dict(name='Board', look=[0, .5, .2], yaw=0, pitch=.95, dist=15.5)
        for w in s.extra['water']: me = bpy.data.meshes.new('w'); me.from_pydata([(p[0], -p[2], p[1]) for p in w['pts']], [], [list(range(len(w['pts'])))]); me.materials.append(s._surface(w['shallow'])); sc.collection.objects.link(bpy.data.objects.new('w', me))
        for v in [board] + s.extra['views']:
            if only and v['name'] not in only: continue
            t = Vector((v['look'][0], -v['look'][2], v['look'][1])); c.location = t + Vector((sin(v['yaw']) * cos(v['pitch']), -cos(v['yaw']) * cos(v['pitch']), sin(v['pitch']))) * v['dist']; c.rotation_euler = (t - c.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = f"{out}/{v['name'].replace(' ', '-').lower()}.png"; bpy.ops.render.render(write_still=True); print(sc.render.filepath, f'{time.time() - s.t0:.0f}s', flush=True)
    def _bake(s, how, only):
        sc = bpy.context.scene; full = how == 'full'; half = how == 'half'; out = os.path.join(OUT, s.name); os.makedirs(out, exist_ok=True); sc.cycles.samples = int(os.environ.get('SPP', 32 if full else 20 if half else 12)); sc.cycles.use_denoising = True; sc.render.bake.margin = 8 if full else 3
        for sh, obs in s.ob.items():
            px = SHEETS[sh] if full else max(1024, SHEETS[sh] // 2) if half else 1024
            for o in obs:
                bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True)
                if sh != 'land':
                    o.data.uv_layers.new(name='bake'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0, area_weight=0, correct_aspect=True, scale_to_bounds=False); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=4 / px / (1 if full else 2), rotate=True, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')
        print(f'laid out {time.time() - s.t0:.0f}s', flush=True)
        for sh, obs in s.ob.items():
            if only and sh not in only: continue
            px = SHEETS[sh] if full else max(1024, SHEETS[sh] // 2) if half else 1024; im = bpy.data.images.new(sh, px, px, float_buffer=True); bpy.ops.object.select_all(action='DESELECT')
            for o in obs:
                o.select_set(True); bpy.context.view_layer.objects.active = o
                for m in o.data.materials: n = m.node_tree.nodes.get('bake') or m.node_tree.nodes.new('ShaderNodeTexImage'); n.name = 'bake'; n.image = im; m.node_tree.nodes.active = n
            bpy.ops.object.bake(type='COMBINED', pass_filter={'DIRECT', 'INDIRECT', 'DIFFUSE', 'COLOR', 'EMIT'}, use_clear=True); a = np.empty(px * px * 4, 'f'); im.pixels.foreach_get(a); a = np.clip(a.reshape(px, px, 4)[::-1, :, :3] / 2.0, 0, 1); g = np.where(a <= .0031308, a * 12.92, 1.055 * np.power(a, 1 / 2.4) - .055); print(f'painted {sh} {px} {time.time() - s.t0:.0f}s, brightest 1%: {np.percentile(a.max(-1), 99) * 2:.2f}', flush=True); rng = np.random.default_rng(1)
            I = Image.fromarray(np.clip(g * 255 + rng.random(g.shape[:2] + (1,)), 0, 255).astype('uint8')); I.save(f'{out}/{sh}.webp', quality=90 if full else 80, method=6 if full else 3)
            if full: I.resize((px // 2, px // 2), Image.LANCZOS).save(f'{out}/{sh}-lite.webp', quality=86, method=6)
            elif os.path.exists(f'{out}/{sh}-lite.webp'): os.remove(f'{out}/{sh}-lite.webp')
        s._write(out); print(f'done {time.time() - s.t0:.0f}s', flush=True)
    def _write(s, out):
        blobs, at = [], 0
        def add(a):
            nonlocal at; b = a.tobytes(); b += b'\0' * (-len(b) % 4); o = at; blobs.append(b); at += len(b); return o
        meshes, tall = [], np.full((193, 193), -20, 'f')
        for sh, obs in s.ob.items():
            for o in obs:
                me = o.data; me.calc_loop_triangles(); nt = len(me.loop_triangles); L = np.empty(nt * 3, 'i'); me.loop_triangles.foreach_get('loops', L); pi_ = np.empty(nt, 'i'); me.loop_triangles.foreach_get('polygon_index', pi_); lv = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', lv); co = np.empty(len(me.vertices) * 3, 'f'); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); uv = np.empty(len(me.loops) * 2, 'f'); me.uv_layers['bake'].data.foreach_get('uv', uv); uv = uv.reshape(-1, 2); mi = np.empty(len(me.polygons), 'i'); me.polygons.foreach_get('material_index', mi); gr = np.array([m.get('grain', 0) for m in me.materials]); so = np.empty(len(me.polygons), 'i'); me.attributes['solid'].data.foreach_get('value', so)
                P = co[lv[L]].reshape(-1, 3, 3); P = np.stack([P[..., 0], P[..., 2], -P[..., 1]], -1); U = uv[L].reshape(-1, 3, 2); K = gr[mi[pi_]]; ok = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) > 1e-8; P, U, K, so_ = P[ok], U[ok], K[ok], so[pi_][ok]; raster(tall, P[so_ > 0])
                c = P.mean(1); ring = np.hypot(c[:, 0], c[:, 2]); sec = ((np.arctan2(c[:, 0], c[:, 2]) / (2 * pi) + .5) * 6).astype(int) % 6; sec = np.where(ring < 7, 8, sec) + 9 * (ring > 45)
                for q in np.unique(sec):
                    k = sec == q; p = P[k].reshape(-1, 3); u = U[k].reshape(-1, 2); kk = np.repeat(K[k], 3); lo, hi = p.min(0), p.max(0); rg = np.maximum(hi - lo, 1e-6); qp = np.round((p - lo) / rg * 65535).astype('u2'); qu = np.round(np.clip(u, 0, 1) * 65535).astype('u2'); rows = np.concatenate([qp, qu, kk[:, None].astype('u2')], 1); un, ix = np.unique(rows, axis=0, return_inverse=True); ix = ix.reshape(-1); od = np.full(len(un), -1); first = np.full(len(un), len(ix)); np.minimum.at(first, ix, np.arange(len(ix))); rk = np.argsort(first); od[rk] = np.arange(len(un)); un = un[rk]; ix = od[ix]; wide = len(un) > 65535
                    meshes.append(dict(sheet=sh, v=len(un), i=len(ix), wide=bool(wide), lo=[float(x) for x in lo], range=[float(x) for x in rg], p=add(un[:, :3].copy()), uv=add(un[:, 3:5].copy()), k=add(un[:, 5].astype('u1')), ix=add(ix.astype('u4' if wide else 'u2'))))
        from mathutils.bvhtree import BVHTree
        tree = BVHTree.FromPolygons(s.v, s.f) if s.f else None
        def lit(M, top, k): return sum(tree is None or tree.ray_cast(M @ Vector((0, 0, top * q)) + s.sun * .15, s.sun)[0] is None for q in (.35, .65, .95)) / 3
        kinds = []
        for n, c in s.copies.items():
            v, nn, uv, col, f, top, what = s.kinds[n]; v = np.stack([v[:, 0], v[:, 2], -v[:, 1]], 1).astype('f'); nn = np.stack([nn[:, 0], nn[:, 2], -nn[:, 1]], 1); nn = nn / (np.linalg.norm(nn, axis=1, keepdims=True) + 1e-9); A = Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1))); B = A.inverted(); M = np.array([np.array(A @ m @ B).T.ravel() for m, _, _ in c], 'f'); T = np.array([(*t, w) for _, t, w in c], 'f'); Q = np.array([lit(m, top, 1) for m, _, _ in c], 'f')
            kinds.append(dict(name=n, what=what, v=len(v), i=f.size, n=len(c), top=float(top), p=add(v), nn=add((np.concatenate([nn, np.zeros((len(nn), 1))], 1) * 127).astype('i1')), uv=add(uv.astype('f')), c=add((np.clip(np.concatenate([np.sqrt(np.clip(col[:, :3], 0, 2) / 2), col[:, 3:]], 1), 0, 1) * 255).astype('u1')), ix=add(f.astype('u2').ravel().copy()), m=add(M), t=add(T), l=add(Q)))
        h = add(np.clip(np.round((tall + 20) * 100), 0, 65535).astype('u2')); S = s.sun; head = dict(format='ROUND-1', name=s.name, meshes=meshes, kinds=kinds, tall=dict(at=h, n=193, step=.5, base=-20), sun=[S.x, S.z, -S.y], sunlight=[s.sunlight[0], s.sunlight[1]], sky=s.sky, haze=s.haze, exposure=s.exposure, **s.extra); j = json.dumps(head, separators=(',', ':')).encode(); j += b' ' * (-(4 + len(j)) % 4); raw = len(j).to_bytes(4, 'little') + j + b''.join(blobs); z = gzip.compress(raw, 9); open(f'{out}/world.bin', 'wb').write(z); tri = sum(m['i'] for m in meshes) // 3; print(f"wrote {len(z) / 1e6:.2f} MB, {tri} triangles in {len(meshes)} pieces, plants and people {sum(k['i'] * k['n'] for k in kinds) // 3} in {len(kinds)}")
def wool(h): c = lin(h); g = sum(a * b for a, b in zip(c, (.3, .5, .2))); return tuple((a * .74 + g * .26) * .86 + .012 for a in c)   # plant dyes on wool, never pure
def r0_flat(v, t): a, b, c = (v[k] for k in t); return abs((b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])) < 1e-9
def raster(tall, P):
    """the top of everything the camera must not pass through, on a half-unit grid 96 across"""
    for t in P:
        x, z = t[:, 0] * 2 + 96, t[:, 2] * 2 + 96; x0, x1, z0, z1 = int(max(0, math.floor(x.min()))), int(min(192, math.ceil(x.max()))), int(max(0, math.floor(z.min()))), int(min(192, math.ceil(z.max())))
        if x0 > x1 or z0 > z1 or t[:, 1].max() < .15 and (x1 - x0) * (z1 - z0) < 9: continue
        top = t[:, 1].max()
        if (x1 - x0) * (z1 - z0) > 40:   # a wide face: its own height at each spot
            n = np.cross(t[1] - t[0], t[2] - t[0]); d = (z[1] - z[2]) * (x[0] - x[2]) + (x[2] - x[1]) * (z[0] - z[2])
            if abs(d) < 1e-6: pass
            else:
                for j in range(z0, z1 + 1):
                    i = np.arange(x0, x1 + 1); a = ((z[1] - z[2]) * (i - x[2]) + (x[2] - x[1]) * (j - z[2])) / d; b = ((z[2] - z[0]) * (i - x[2]) + (x[0] - x[2]) * (j - z[2])) / d; c = 1 - a - b; k = (a > -.02) & (b > -.02) & (c > -.02); y = a * t[0, 1] + b * t[1, 1] + c * t[2, 1]; tall[j, i[k]] = np.maximum(tall[j, i[k]], y[k])
                continue
        tall[z0:z1 + 1, x0:x1 + 1] = np.maximum(tall[z0:z1 + 1, x0:x1 + 1], top)
