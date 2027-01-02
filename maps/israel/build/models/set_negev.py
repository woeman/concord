# The south: Besor, Beersheba, Arad, the Negev forts, the copper road, Avdat and the desert farms.
from parts import *
import kit
from set_judah import critter, tiny, jug, hatch, hatches, hut, washing, ibex, blob, shrub, folk as man
FREE = '/mnt/project-files/meshy-models/'  # CC0 models, listed in SOURCES.md there
_got = {}

def _load(name, tris):
    if (name, tris) in _got: return _got[name, tris]
    was = set(kit.bpy.data.objects); kit.bpy.ops.import_scene.gltf(filepath=FREE + name + '.glb'); new = [o for o in kit.bpy.data.objects if o not in was]; o = next(o for o in new if o.type == 'MESH'); pic = next(i for i in kit.bpy.data.images if i.size[0] > 64 and any(n.type == 'TEX_IMAGE' and n.image == i and n.outputs[0].links and n.outputs[0].links[0].to_socket.name == 'Base Color' for n in o.data.materials[0].node_tree.nodes))
    p = f'{kit.TEX}/free_{name}.png'
    if not os.path.exists(p): a = kit.np.empty(pic.size[0] * pic.size[1] * 4, 'f'); pic.pixels.foreach_get(a); kit.Image.fromarray((a.reshape(pic.size[1], pic.size[0], 4)[::-1, :, :3] * 255).clip(0, 255).astype('uint8')).resize((1024, 1024)).save(p)
    o.data.calc_loop_triangles(); n = len(o.data.loop_triangles)
    if n > tris:  # joined first, so thinning it opens no cracks
        kit.bpy.context.view_layer.objects.active = o; kit.bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); kit.bpy.ops.object.mode_set(mode='EDIT'); kit.bpy.ops.mesh.select_all(action='SELECT'); kit.bpy.ops.mesh.remove_doubles(threshold=1e-4); kit.bpy.ops.object.mode_set(mode='OBJECT'); q = o.modifiers.new('d', 'DECIMATE'); q.ratio = tris / n; kit.bpy.ops.object.modifier_apply(modifier='d')
    me = o.data; me.transform(o.matrix_world); me.calc_loop_triangles(); uv = me.uv_layers.active.data; V = [v.co.copy() for v in me.vertices]; lo = [min(v[i] for v in V) for i in range(3)]; hi = [max(v[i] for v in V) for i in range(3)]; H = hi[2] - lo[2]; c = ((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2)
    V = [(-(v.y - c[1]) / H, (v.x - c[0]) / H, (v.z - lo[2]) / H) for v in V]; r = [([V[i] for i in t.vertices], [tuple(uv[l].uv) for l in t.loops]) for t in me.loop_triangles]
    for q in new: kit.bpy.data.objects.remove(q)
    _got[name, tris] = r; return r
def free(m, name, x, y, z, h, turn=0, tris=1000):
    """one of the free models, h high, its head towards +x"""
    with m.at(x, y, z, turn, h): [m.face(p, 'free_' + name, uv=u) for p, u in _load(name, tris)]

def step(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
def land(m, H, rx, ry, mat, nu=36, nv=30, layers=(), seed=0, wob=.12, edge=.2, k=.6, skip=(), x=0, y=0):
    """ground with a shape of its own: H(x, y) is its height, mat its surface, layers [(surface, field(x, y, z))...] laid over it wherever their field is above nothing, first one first. It runs out to nothing at a ragged rim. skip: plans where it is left out. Gives back the height at a place"""
    def at(a, b):
        r = math.sqrt(a * a + b * b - a * a * b * b * .999); q = math.atan2(b, a); w = 1 + wob * (fbm(cos(q) * 1.6, sin(q) * 1.6, 0, seed) + .3 * noise3(cos(q) * 7, sin(q) * 7, 0, seed)) * r ** 3
        return x + a * math.sqrt(1 - b * b / 2) * rx * w, y + b * math.sqrt(1 - a * a / 2) * ry * w, r
    def G(X, Y):
        q = math.hypot((X - x) / rx, (Y - y) / ry); e = step(0, edge, 1 - q); return (H(X, Y) + .016) * e
    P = {}
    for i in range(nu + 1):
        for j in range(nv + 1): a, b, r = at(i / nu * 2 - 1, j / nv * 2 - 1); rim = i in (0, nu) or j in (0, nv); e = step(0, edge, 1 - math.hypot((a - x) / rx, (b - y) / ry)) if not rim else 0; P[i, j] = (a, b, -.012 if rim else max(.004, (H(a, b) + .016) * e))
    F = {q: [f(*P[q]) for _, f in layers] for q in P}; face = [None]
    def uvs(c, mt):
        """laid flat on level ground; on a slope it runs along the slope and down it, and the beds of a rock stay level"""
        n = face[0]
        if n.z > .80: return [(p[0] / k, (p[1] + p[2] * .8) / k) for p in c]
        q = round(math.atan2(n.y, n.x) / (pi / 4)) * pi / 4; h = (cos(q), sin(q)); rock = mt in ('chalk', 'cliff', 'limecrag', 'redcrag', 'darkrock'); return [((p[1] * h[0] - p[0] * h[1]) / k, (p[2] * 1.35 if rock else p[2] - (p[0] * h[0] + p[1] * h[1]) * .8) / k) for p in c]
    def lay(c, fs, t):
        """one flat piece, cut where a layer ends, so the edge of a colour runs smooth"""
        if t == len(layers): return m.face(c, mat, uv=uvs(c, mat))
        v = [q[t] for q in fs]
        if min(v) >= 0: return m.face(c, layers[t][0], uv=uvs(c, layers[t][0]))
        if max(v) <= 0: return lay(c, fs, t + 1)
        I, IF, O, OF = [], [], [], []
        for i in range(len(c)):
            j = (i + 1) % len(c); (I if v[i] >= 0 else O).append(c[i]); (IF if v[i] >= 0 else OF).append(fs[i])
            if (v[i] >= 0) != (v[j] >= 0): w = min(.94, max(.06, v[i] / (v[i] - v[j]))); p = tuple(c[i][n] + (c[j][n] - c[i][n]) * w for n in range(3)); q = [fs[i][n] + (fs[j][n] - fs[i][n]) * w for n in range(len(layers))]; I.append(p); IF.append(q); O.append(p); OF.append(q)
        m.face(I, layers[t][0], uv=uvs(I, layers[t][0])); lay(O, OF, t + 1)
    for i in range(nu):
        for j in range(nv):
            Q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; c = [P[q] for q in Q]; f = [F[q] for q in Q]
            if any(all(inside(s, p[0], p[1]) for p in c) for s in skip): continue
            n = (Vector(c[2]) - Vector(c[0])).cross(Vector(c[3]) - Vector(c[1])).normalized(); face[0] = n
            if abs((Vector(c[1]) - Vector(c[0])).cross(Vector(c[2]) - Vector(c[0])).normalized().dot(n)) > .997: lay(c, f, 0)
            else:
                for T in (((0, 1, 2), (0, 2, 3)) if (i + j) % 2 else ((0, 1, 3), (1, 2, 3))): lay([c[q] for q in T], [f[q] for q in T], 0)
    return G
def smooth(pts, n=6):
    """a flowing line through a few points"""
    o = []
    for i in range(len(pts) - 1):
        p = [pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]]
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * p[1][a] + (p[2][a] - p[0][a]) * t + (2 * p[0][a] - 5 * p[1][a] + 4 * p[2][a] - p[3][a]) * t * t + (3 * p[1][a] - p[0][a] - 3 * p[2][a] + p[3][a]) * t ** 3) for a in range(2)))
    return o + [tuple(pts[-1])]
def _sides(P, w):
    n = len(P); o = []
    for i in range(n): a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]; l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; u = (-(b[1] - a[1]) / l, (b[0] - a[0]) / l); q = (w(i / (n - 1)) if callable(w) else w) / 2; o.append(((P[i][0] + u[0] * q, P[i][1] + u[1] * q), (P[i][0] - u[0] * q, P[i][1] - u[1] * q)))
    return o
def stand(G, x, y, x0=0, y0=0, far=.99, rx=1.0, ry=1.0):
    """the nearest place further out from the middle where feet would hold: [x, y, height]"""
    best = None
    for i in range(40):
        k = 1 + i * .02; X, Y = x0 + (x - x0) * k, y0 + (y - y0) * k
        if i and math.hypot((X - x0) / rx, (Y - y0) / ry) > far: break
        g = math.hypot(G(X + .03, Y) - G(X - .03, Y), G(X, Y + .03) - G(X, Y - .03)) / .06
        if best is None or g < best[0] - .02: best = (g, X, Y)
        if g < .42: break
    return best[1], best[2], G(best[1], best[2])
def ribbon(m, P, w, G, mat, lift=.01, level=False, k=.5):
    """a road or a stream laid along a line over the ground"""
    S = _sides(P, w); L = 0
    for i in range(len(P) - 1):
        (a, b), (c, d) = S[i], S[i + 1]; z = [G(*P[i])] * 2 + [G(*P[i + 1])] * 2 if level else [G(*b), G(*a), G(*d), G(*c)]; l = math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]); q = (w(i / (len(P) - 1)) if callable(w) else w) / k
        m.face([(*b, z[0] + lift), (*d, z[2] + lift), (*c, z[3] + lift), (*a, z[1] + lift)], mat, uv=[(L, 0), (L + l / k, 0), (L + l / k, q), (L, q)]); L += l / k
def drywall(m, P, w, h, G, mat='terrace', top=None, k=.3, drop=.02):
    """a low wall of field stones that follows a line and the ground"""
    S = _sides(P, w); n = len(P); hh = lambda i: h * (.86 + .28 * rnd(i, n)); Z = lambda p: G(*p) if callable(G) else G
    for i in range(n - 1):
        (a, b), (c, d) = S[i], S[i + 1]; A, B, C, D = (Z(q) for q in (a, b, c, d)); u, v = max(A, B) + hh(i), max(C, D) + hh(i + 1); m.face([(*b, B - drop), (*d, D - drop), (*d, v), (*b, u)], mat, k=k); m.face([(*c, C - drop), (*a, A - drop), (*a, u), (*c, v)], mat, k=k); m.face([(*b, u), (*d, v), (*c, v), (*a, u)], top or mat, k=k)
    for i, f in ((0, 1), (n - 1, 0)): a, b = S[i]; z = max(Z(a), Z(b)) + hh(i); q = [(*a, Z(a) - drop), (*b, Z(b) - drop), (*b, z), (*a, z)]; m.face(q if f else q[::-1], mat, k=k)
def channel(m, P, w, G, mat='sand', wallm='terrace', t=.018, h=.026, lift=.008):
    """a runnel between two lines of stones"""
    S = _sides(P, w + t); ribbon(m, P, w, G, mat, lift, True, .2); [drywall(m, [q[i] for q in S], t, h, G, wallm, k=.2) for i in (0, 1)]
def room(m, plan, z, h, wash='mudwash', roof='roof', foot='field', t=.014, sunk=.02, skip=(), drop=0, k=.3, rim=None, fh=.3, fs=(0, 1, 2, 3)):
    """a walled plan with its roof, or with sunk nearly h its bare floor, set down inside the walls. skip: sides shared with a neighbour"""
    p = plan if area(plan) > 0 else plan[::-1]; q = inset(p, t); n = len(p)
    for i in range(n):
        j = (i + 1) % n; m.face([(*p[i], z + h), (*p[j], z + h), (*q[j], z + h), (*q[i], z + h)], rim or wash, k=k); m.face([(*q[j], z + h - sunk), (*q[i], z + h - sunk), (*q[i], z + h), (*q[j], z + h)], wash, k=k)
        if i in skip: continue
        if foot and foot != wash and i in fs: m.face([(*p[i], z - drop), (*p[j], z - drop), (*p[j], z + h * fh), (*p[i], z + h * fh)], foot, k=k); m.face([(*p[i], z + h * fh), (*p[j], z + h * fh), (*p[j], z + h), (*p[i], z + h)], wash, k=k)
        else: m.face([(*p[i], z - drop), (*p[j], z - drop), (*p[j], z + h), (*p[i], z + h)], wash, k=k)
    deck(m, q, z + h - sunk, roof, k=k)
def opening(m, a, b, t, z, w=.034, h=.05, mat=DARK, lintel='timber', out=.004):
    """a door or window in the side from a to b, t of the way along"""
    with m.at(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z, math.atan2(b[1] - a[1], b[0] - a[0])):
        m.face([(-w / 2, -out, 0), (w / 2, -out, 0), (w / 2, -out, h), (-w / 2, -out, h)], mat); q = w * .75; o = out + .008
        if lintel: m.face([(-q, -o, h), (q, -o, h), (q, -o, h + .009), (-q, -o, h + .009)], lintel, k=.1); m.face([(-q, -o, h + .009), (q, -o, h + .009), (q, 0, h + .009), (-q, 0, h + .009)], lintel, k=.1)
def jar(m, x, y, z, h=.05, lean=0, mat='clay', turn=0):
    """a storage jar, drawn with few faces; the big ones have handles"""
    with m.at(x, y, z, turn, h / .05, lean): m.lathe(0, 0, 0, [(.006, 0), (.017, .028), (.006, .044), (.008, .050), (0, .047)], 7, mat, k=.1); h > .08 and [m.tube([(q * .014, 0, .034), (q * .021, 0, .043), (q * .006, 0, .046)], .0025, mat, 3) for q in (-1, 1)]
def awning(m, x, y, z, w, d, h, cloth='red', turn=0):
    """a cloth on four poles"""
    with m.at(x, y, z, turn):
        for a in (-1, 1):
            for b in (-1, 1): X, Y = a * w * .46, b * d * .46; r = .0045; P = [(X + r * cos(i * 2.094), Y + r * sin(i * 2.094)) for i in range(3)]; [m.face([(*P[i], 0), (*P[(i + 1) % 3], 0), (*P[(i + 1) % 3], h), (*P[i], h)], 'timber', k=.1) for i in range(3)]
        f = lambda u, v: ((u - .5) * w, (v - .5) * d, h + .004 - .022 * sin(pi * u) * (.5 + .5 * sin(pi * v)) * min(1, w / .12))
        for i in range(3): u, v = i / 3, (i + 1) / 3; p = [f(u, 0), f(v, 0), f(v, 1), f(u, 1)]; U = [(u, 0), (v, 0), (v, .7), (u, .7)]; m.face(p, cloth, uv=U); m.face([(a, b, c - .003) for a, b, c in p[::-1]], cloth, uv=U[::-1])

def folk(m, x, y, z, c=0, h=.19, turn=0, load=None, sit=False):
    """someone seen from closer: bare legs, a belted tunic, a cloth on the head, arms that do something. Faces -y before turning"""
    skin = ['#a06a44', '#b57b50', '#8d5a38'][c % 3]; col = CLOTHES[c % 7]; wrap = ['#ece2cc', '#9b3b32', '#33231b', '#c08a3e', '#3f6186'][(c * 2 + 1) % 5]
    with m.at(x, y, z, turn, h):
        if sit: m.lathe(0, -.04, 0, [(.26, 0), (.25, .12), (.14, .20), (.15, .36), (.06, .50)], 8, col, k=.3, plan=lambda a: 1 + .12 * cos(a * 2)); o = -.36
        else:
            [m.tube([(q * .055, .02 * q, 0), (q * .05, 0, .34)], .030, skin, 4, r1=.04) for q in (-1, 1)]
            m.lathe(0, 0, .24, [(.155, 0), (.105, .27), (.13, .50), (.05, .60)], 8, col, k=.3, plan=lambda a: 1 - .18 * abs(sin(a))); m.lathe(0, 0, .49, [(.118, 0), (.118, .035)], 8, '#5c3a22', plan=lambda a: 1 - .18 * abs(sin(a))); o = 0
        m.lathe(0, -.005, .83 + o, [(.035, 0), (.072, .05), (.062, .12), (0, .165)], 7, skin); m.lathe(0, .018, .86 + o, [(.078, 0), (.083, .07), (.05, .14), (0, .155)], 7, wrap, k=.2); m.both([(-.07, .05, .90 + o), (.07, .05, .90 + o), (.09, .10, .68 + o), (-.09, .10, .68 + o)], wrap, k=.2)
        for q in (-1, 1):
            hand = (q * .17, -.20, .60) if load == 'staff' and q > 0 else (q * .07, -.04, 1.06) if load == 'jar' and q > 0 else (q * .12, -.20, .50); hand = (hand[0], hand[1], hand[2] + o); e = (q * .19, -.05, (.62 if hand[2] < .9 + o else .86) + o); m.tube([(q * .105, 0, .78 + o), e], .038, col, 4, r1=.032); m.tube([e, hand], .024, skin, 4)
        if load == 'staff': m.tube([(.18, -.22, 0), (.165, -.20, 1.12)], .014, 'timber', 4)
        if load == 'jar': jar(m, 0, 0, 1.0, .30)

def longtent(m, x, y, z, w, d, h, turn=0, cloth='goathair', lining='red', poles=4, seed=0):
    """the black tent of the herders: strips of goat hair drawn over a row of poles, the front held up, the back let down, ropes out on every side"""
    with m.at(x, y, z, turn):
        nu = (poles - 1) * 3; E = .05 / w
        def f(u, v):
            s = abs(sin(u * (poles - 1) * pi)); g = [(0, .60), (.42, 1), (.80, .46), (1, .05)]; i = 0 if v < .42 else 1 if v < .8 else 2; (a, p), (b, q) = g[i], g[i + 1]; t = (v - a) / (b - a); e = min(1, min(u, 1 - u) / .09); return ((u - .5) * w * (1 - .05 * sin(pi * v) * (e < 1)), (v - .5) * d - (1 - v) * .02 * s, h * (p + (q - p) * t - .10 * sin(pi * t)) * (1 - .17 * s) * (.80 + .20 * e))
        V = (0, .2, .42, .6, .8, 1)
        for i in range(nu):
            for j in range(5):
                c = [(i / nu, V[j]), ((i + 1) / nu, V[j]), ((i + 1) / nu, V[j + 1]), (i / nu, V[j + 1])]; p = [f(*q) for q in c]; U = [(q[0] * w / .5, q[1]) for q in c]; m.face(p, cloth, uv=U); m.face([(a, b, e - .005) for a, b, e in p[::-1]], cloth, uv=U[::-1])
        for s in (0, 1): X = (s - .5) * w; q = [(X, -d * .30, 0), (X, d / 2, 0), f(s, 1), f(s, .8), f(s, .42), (X, -d * .30, h * .66)]; m.both(q, cloth, k=.3)
        for i in range(poles):
            u = i / (poles - 1); X = (u - .5) * w * .97; a = f(u, 0); m.tube([(X, -d / 2, -.01), (X, -d / 2, a[2] - .004)], .0045, 'timber', 4); m.tube([(X, -d / 2, a[2]), (X * 1.06, -d / 2 - h * .9, 0)], .0022, '#d8c49a', 3); m.tube([(X, -.08 * d, 0), (X, -.08 * d, h * .90)], .005, 'timber', 4); b = f(u, .8); m.tube([(X, b[1], b[2] + .004), (X * 1.06, d / 2 + h * .55, 0)], .0022, '#d8c49a', 3)
        for s in (-1, 1): m.tube([(s * w / 2, -.08 * d, h * .78), (s * (w / 2 + h * .8), -.08 * d, 0)], .0022, '#d8c49a', 3)
        m.box(-w * .24, -d * .18, 0, w * .42, d * .56, .008, lining, k=w * .42); m.box(w * .25, -d * .18, 0, w * .4, d * .56, .007, 'ochre', k=.2); D = w * (.02 if seed % 2 else -.02); m.both([(D, -d * .46, .0), (D, d * .1, 0), (D, d * .1, h * .8), (D, -d * .46, h * .56)], ['blue', 'ochre', 'red'][seed % 3], k=.16)
        for i in range(3): m.box(-w * .38 + i * .05, d * .12, .006, .045, .035, .03, ['red', 'blue', 'linen'][(i + seed) % 3], k=.08, bev=.008)
        for i in range(3): jar(m, w * .16 + i * .035, -d * .05 - .01 * (i % 2), .006, .055, mat=['clay', 'claypale'][i % 2])
def fire(m, x, y, z, r=.05):
    for i in range(8): a = i * pi / 4; m.box(x + cos(a) * r, y + sin(a) * r, z, r * .5, r * .36, r * .36, '#8a7c6a', k=.1, turn=a + 1.57, taper=.7)
    m.lathe(x, y, z, [(r * .85, .002), (0, r * .14)], 9, '#2a211d')
    for i in range(4): a = i * 1.57 + .4; m.tube([(x + cos(a) * r * .95, y + sin(a) * r * .95, z + r * .12), (x, y, z + r * .45)], r * .1, '#4a2f1e', 5)
    for i in range(5): a = i * 2.4; q = r * .3 * (i > 0); m.lathe(x + cos(a) * q, y + sin(a) * q, z + r * .1, [(r * .24, 0), (r * .3, r * .35), (r * .12, r * (.8 + .25 * (i < 1))), (0, r * (1.1 + .5 * (i < 1)))], 5, ['#ffd35a', '#f08a24', '#e8641c'][i % 3])
def flower(m, x, y, z, r, c='#d42a1a', a=0):
    m.face([(x + cos(a + i * 1.2566) * r, y + sin(a + i * 1.2566) * r, z + r * .6 * cos(i * 1.2566 + a * 3)) for i in range(5)], c)
def puff(m, x, y, z, r, mat, seed=0, sq=.8, seg=7):
    """a light bunch of leaves, cheaper than a bush"""
    m.lathe(x, y, z - r * .3 * sq, [(r * .5, 0), (r, r * .6 * sq), (r * .7, r * 1.25 * sq), (0, r * 1.6 * sq)], seg, mat, k=r * 2.2, plan=lambda a: 1 + .17 * sin(a * 3 + seed * 1.7) + .1 * sin(a * 2 + seed * 3.1))
def tamarisk(m, x, y, z, h, seed=0, n=8):
    """several leaning stems under a soft ragged crown of grey green, a few tufts of it in pink flower"""
    for i in range(3): t = i * 2.1 + seed; m.tube([(x, y, z - .01), (x + cos(t) * h * .08, y + sin(t) * h * .08, z + h * .2), (x + cos(t) * h * .2, y + sin(t) * h * .2, z + h * .5)], h * .035, '#6b5040', 4, r1=h * .012)
    for i in range(n): t = i * 2.4 + seed; q = h * .27 * math.sqrt(i / n) * (.8 + .4 * rnd(i, seed)); puff(m, x + cos(t) * q, y + sin(t) * q, z + h * (.58 - .24 * i / n + .1 * rnd(i, seed + 4)), h * (.17 + .05 * rnd(i, seed + 1)), 'olive', seed + i, 1.15, 7)
    for i in range(3): t = i * 2.2 + seed + 4.2; puff(m, x + cos(t) * h * .20, y + sin(t) * h * .20, z + h * (.60 + .06 * i), h * .075, 'almond', i, 1.2, 5)
def acacia(m, x, y, z, h, seed=0):
    """the umbrella thorn of the dry valleys: a forked trunk and flat layers of leaf"""
    for i in range(4): t = i * 1.6 + seed; q = h * .3; X, Y, Z = x + cos(t) * q, y + sin(t) * q, z + h * (.68 + .12 * rnd(i, seed)); m.tube([(x, y, z - .01), (x + cos(t) * h * .06, y + sin(t) * h * .06, z + h * .35), (X, Y, Z)], h * .035, '#5c4030', 4, r1=h * .012); puff(m, X, Y, Z, h * (.27 + .05 * rnd(i, seed + 1)), 'oak', seed + i, .36, 9)
    puff(m, x, y, z + h * .86, h * .28, 'oak', seed, .36, 9)
def fruit(m, x, y, z, h, leaf='fig', seed=0, n=6):
    """a small orchard tree"""
    m.tube([(x, y, z - .01), (x + h * .03, y, z + h * .38)], h * .045, '#6a4c38', 4, r1=h * .03)
    for i in range(n): t = i * 2.4 + seed; q = h * (.24 if i else 0) * (.8 + .4 * rnd(i, seed)); puff(m, x + cos(t) * q, y + sin(t) * q, z + h * (.46 + .2 * (i == 0) + .12 * rnd(i, seed)), h * (.20 + .05 * rnd(i, seed + 1)), leaf, seed + i, .85)
def pebbles(m, pts, G, r=.02, mats=('#cbb894', '#a8977a', '#e2d6bc'), seed=0):
    for i, (x, y) in enumerate(pts): q = r * (.5 + .9 * rnd(i, seed)); m.lathe(x, y, G(x, y) - q * .2, [(q, 0), (q * .8, q * .55), (0, q * .8)], 5, mats[i % len(mats)], plan=lambda a, i=i: 1 + .25 * sin(a * 2 + i))

def besor():
    """A herders' camp beside the Besor stream in February: long tents of black goat hair, camels and goats, and the ground red with anemones"""
    m = Model('besor'); m.smooth = 50
    S = smooth([(-1.12, -.16), (-.72, -.30), (-.36, -.56), (.05, -.50), (.42, -.36), (.72, -.50), (.98, -.78)], 7)
    near = lambda x, y: min(math.hypot(x - a, y - b) for a, b in S)
    def H(x, y): d = near(x, y); return .085 + .05 * fbm(x * 1.3, y * 1.3, 0, 4) + .10 * step(.25, .95, y) - .075 * (1 - step(.05, .17, d))
    red = lambda x, y, z=0: min(noise3(x * 2.6, y * 2.6, 0, 9) + .45 * noise3(x * 8, y * 8, 0, 2) - .06, (near(x, y) - .15) * 3, 9 if y < -.06 else max(abs(x) - .78, y - .58) * 3)
    trod = lambda x, y, z=0: 1 - math.hypot((x - .03) / .50, (y - .11) / .20) + .5 * noise3(x * 5, y * 5, 0, 3)
    G = land(m, H, 1.06, .96, 'turf', 29, 25, [('dust', lambda x, y, z: .135 + .03 * noise3(x * 6, y * 6) - near(x, y)), ('anemone', red), ('dust', trod)], 3, .10, .34)
    W = [p for p in S if math.hypot(p[0] / 1.06, p[1] / .96) < .95]; ribbon(m, W, lambda t: (.135 + .03 * sin(t * 19)) * min(1, .35 + min(t, 1 - t) * 9), G, 'pool', .02, True, .35)
    longtent(m, -.50, .24, G(-.50, .24) - .004, .58, .27, .17, .22, 'goathair', 'rug2', 4, 0); longtent(m, .18, .46, G(.18, .46) - .006, .66, .28, .18, -.05, 'goathair', 'rug1', 4, 1); longtent(m, .67, .12, G(.67, .12) - .004, .44, .25, .155, -.42, 'goathair', 'rug3', 3, 2)
    fx, fy = .03, .05; fire(m, fx, fy, G(fx, fy), .045)
    for i, (x, y, t, r) in enumerate(((-.17, .04, .3, 'rug4'), (.20, .10, -.3, 'rug2'), (.06, .22, .05, 'rug1'))): m.box(x, y, G(x, y) - .004, .19, .13, .012, '#7a1828', r, k=.19, turn=t)
    for i, (x, y, t, h) in enumerate(((-.17, .05, 1.4, .10), (.20, .11, -1.3, .10), (.07, .21, .1, .10), (-.03, -.08, 3.0, .12), (-.44, .02, .4, .12), (.50, -.13, 2.2, .12), (-.70, -.06, 2.4, .12))): folk(m, x, y, G(x, y) + (.006 if i < 3 else -.003), i, .145, t, 'staff' if i == 5 else 'jar' if i == 6 else None, i < 3)
    free(m, 'caravan-camel-far', -.34, -.26, G(-.34, -.26) - .006, .30, -2.5, 1400); free(m, 'camel-far', .30, -.17, G(.30, -.17) - .006, .27, -.7, 1350); free(m, 'camel-far', -.80, .04, G(-.80, .04) - .006, .26, -1.2, 1100)
    for i, (x, y, t) in enumerate(((.50, -.26, -2.0), (.60, -.20, -1.4), (.70, -.27, -2.3), (.82, -.19, .4), (.62, -.68, 1.2), (.30, -.66, 1.5), (.42, -.78, 2.6), (-.62, -.66, .9), (-.50, -.76, 2.9))): (beast if i < 3 else critter)(m, x, y, G(x, y) - .002, 'goat' if i % 3 else 'sheep', t, 1.6, i)
    n = 0
    for i in range(2600):
        x, y = rnd(i, 1.37) * 2 - 1, rnd(i, 2.71) * 1.8 - .9
        if n > 300 or math.hypot(x / 1.0, y / .9) > .9 or red(x, y) < -.10 or near(x, y) < .15 or trod(x, y) > .1: continue
        flower(m, x, y, G(x, y) + .011, .008 + .005 * rnd(i, 3), ['#e5402a', '#d42a1a', '#f0523a', '#b81d1d'][i % 4] if i % 11 else '#f6eef0', i); n += 1
    for i, (x, y) in enumerate(((-.93, -.33), (-.60, -.47), (-.16, -.66), (.24, -.55), (.56, -.33))): reeds(m, x, y, G(x, y) - .005, .11, 9, i, .05)
    tamarisk(m, -.82, .46, G(-.82, .46), .34, 1); tamarisk(m, .78, .52, G(.78, .52), .38, 4); acacia(m, -.30, .72, G(-.30, .72), .36, 2)
    pebbles(m, [(S[i][0] + .09 * (1 if i % 2 else -1) * .8, S[i][1] + .085 * (1 if i % 2 else -1)) for i in range(6, len(S) - 7, 2)], G, .017)
    # behind the tents: a goatskin of milk swung from three poles, washing, brushwood, kids at play by their mothers
    X, Y = .50, .66; z = G(X, Y); [m.tube([(X + cos(a) * .06, Y + sin(a) * .06, z - .01), (X, Y, z + .15)], .004, 'timber', 3) for a in (0, 2.1, 4.2)]; m.tube([(X - .045, Y, z + .075), (X, Y, z + .058), (X + .045, Y, z + .080)], .022, '#4a3226', 6, r1=.010); [m.tube([(X + q * .035, Y, z + .085), (X, Y, z + .145)], .0015, '#d8c49a', 3) for q in (-1, 1)]; folk(m, X - .09, Y + .03, z, 5, .145, 1.9)
    washing(m, (-.62, .52), (-.28, .60), min(G(-.62, .52), G(-.28, .60)) - .004, .13, 5, 2)
    for i in range(12): a = i * .9; x, y = .02 + (i % 4) * .035, .72 + .012 * (i % 3); m.tube([(x - .05, y - .03 + .01 * i, G(x, y) + .006 + .008 * (i // 4)), (x + .06, y + .02 - .006 * i, G(x, y) + .014 + .008 * (i // 4))], .006, '#7a5a40', 3)
    for i, (x, y, t) in enumerate(((-.10, .84, .4), (.16, .80, 2.0), (.24, .86, 1.2), (-.56, .74, 2.6))): critter(m, x, y, G(x, y) - .002, 'goat', t, [1.5, 1.0, .9, 1.4][i], i)
    return m, 1024

def gate4(m, x, y, z, w, d, h, turn=0, mat='field', wallm='mudbrick', drop=.1):
    """a gate with two rooms on each side of its passage, and two towers in front"""
    with m.at(x, y, z, turn):
        p = w * .25; side = (w - p) / 2; m.box(0, 0, 0, w * .97, d, .010, 'pave', k=.2)
        for s in (-1, 1):
            c = s * (p / 2 + side / 2); m.box(s * (w / 2 - .012), 0, 0, .024, d, h * .8, mat, wallm, k=.25)
            for i in range(3): m.box(c, -d / 2 + .014 + (d - .028) * i / 2, 0, side, .026, h * .8, mat, wallm, k=.25)
            tower(m, c, -d / 2 - .035, -drop * .3, side * 1.05, .10, h * 1.3 + drop * .3, mat, wallm, 0, .25)
        m.box(0, -d / 2 - .02, h * .72, p * 1.1, .07, h * .3, wallm, 'roof', k=.25); merlons(m, -p / 2, p / 2, -d / 2 - .046, h * 1.015, 3, p * .2, .024, .014, wallm); m.box(0, -d / 2 - .03, h * .66, p * 1.15, .07, .012, 'timber', k=.2)
        for s in (-1, 1): m.box(s * p * .36, -d / 2 + .02, .008, p * .06, p * .5, h * .5, 'timber', k=.15, turn=s * .3)
def roofs(m, x, y, z, turn, seed, r=.03):
    """what lies about on a roof: an awning, figs drying, jars, a ladder top"""
    q = rnd(seed, 4)
    if q < .22: awning(m, x, y, z, r * 1.9, r * 1.6, .035, ['red', 'linen', 'blue', 'ochre'][int(rnd(seed, 5) * 4)], turn)
    elif q < .42: m.box(x, y, z + .001, r * 1.5, r * 1.1, .006, ['figs', 'grain', 'barley'][int(rnd(seed, 6) * 3)], k=.2, turn=turn)
    elif q < .58: [jar(m, x + (i - .5) * .03, y, z, .038, mat=['clay', 'claypale'][i]) for i in range(2)]
WASH = ['mudwash', 'mudpale', 'mudwarm', 'mudbrick', 'lime', 'mudwash', 'mudred']
def mid(p): return sum(q[0] for q in p) / len(p), sum(q[1] for q in p) / len(p)
def mix(a, b, t): return a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
def wedge(m, a, b, c, d, z, seed, h=(.055, .085)):
    """a house of the planned town. a-b is its front on the street, c-d its back: an open yard with pillars in front, rooms behind, a roof to sit on"""
    w = WASH[int(rnd(seed, 6) * 7)]; q = .36 + .12 * rnd(seed, 1); H = h[0] + (h[1] - h[0]) * rnd(seed, 5); e, f = mix(a, d, q), mix(b, c, q); turn = math.atan2(b[1] - a[1], b[0] - a[0]); M = mid([e, f, c, d])
    if rnd(seed, 2) < .62: room(m, [a, b, f, e], z, H * .66, w, 'court', 'field', .012, H * .6, (2,), fs=(0,)); opening(m, a, b, .5, z, .03, H * .45); [m.box(*mix(mix(a, e, .5), mix(b, f, .5), t), z + .006, .014, .014, H * .62, 'honey', k=.1, turn=turn) for t in (.32, .68)]
    else: room(m, [a, b, f, e], z, H * .8, w, 'roof', 'field', .012, .016, (2,), fs=(0,)); opening(m, a, b, .4 + .2 * rnd(seed, 3), z, .03, H * .5); roofs(m, *mid([a, b, f, e]), z + H * .8 - .016, turn, seed + 9, .024)
    room(m, [e, f, c, d], z, H, w, 'roof', None, .012, .018); roofs(m, *M, z + H - .018, turn, seed)
    if rnd(seed, 7) > .80: m.box(*M, z + H - .02, .05, .045, .045, w, 'roof', k=.3, turn=turn, taper=.97); opening(m, e, f, .5, z + H, .018, .024, out=.001)

def beersheba():
    """Beersheba about 2,750 years ago: an oval town laid out to one plan, with a double wall of rooms, a street running all the way round, houses set like spokes, three pillared storehouses by the gate and a deep well outside it"""
    m = Model('beersheba'); m.smooth = 32; T = .17; N = 36; A0 = -pi / 2 + pi / N
    top = oval(.90, .68, N, A0, wob=.012, seed=3); hill = tell(m, top, T, .25, 'tellbare', 'court', seed=6, n=64, rows=5, steep=1.5); W = inset(top, .028)
    def I(d):
        o = []
        for i in range(N): a, b, c = W[i - 1], W[i], W[(i + 1) % N]; l = math.hypot(c[0] - a[0], c[1] - a[1]); q = d(i) if callable(d) else d; o.append((b[0] - (c[1] - a[1]) / l * q, b[1] + (c[0] - a[0]) / l * q))
        return o
    store = range(1, 5); gate = (34, 35, 0)  # which parts of the ring they take
    wall(m, W, T, .105, .034, 'field', 'mudbrick', gap=(N - 1,), step=.062); deep = lambda i: .10 * step(-.2, 1, i) * (1 - step(4, 6, i))
    a, b, c, d, e = I(.016), I(.078), I(lambda i: .208 + deep(i)), I(lambda i: .276 + deep(i)), I(lambda i: .385 + deep(i) * .6)
    for i in range(N):  # the rooms inside the double wall
        if i in gate: continue
        j = (i + 1) % N; op = rnd(i, 8) < .5; room(m, [a[i], b[i], b[j], a[j]][::-1], T, .07 + .006 * (i % 2), 'mudbrick', 'court' if op else 'roof', 'field', .010, .062 if op else .014, (1, 3)); opening(m, b[j], b[i], .5, T, .028, .045)
        if op and i % 4 == 1: jar(m, *mix(mix(a[i], b[i], .5), mix(a[j], b[j], .5), .4), T + .01, .045)
    for i in range(N):  # the houses between the wall and the street
        j = (i + 1) % N
        if i in gate or i in store or i in (33, 12, 18, 24): continue
        P, Q = mix(b[i], b[j], .02), mix(b[i], b[j], .98); wedge(m, mix(c[j], c[i], .02), mix(c[j], c[i], .98), mix(P, c[i], .03), mix(Q, c[j], .03), T, i)
    for i in range(N): j = (i + 1) % N; m.face([(*c[i], T + .003), (*c[j], T + .003), (*d[j], T + .003), (*d[i], T + .003)], 'pave', k=.25)
    for i in range(0, N, 1):  # the inner row, turned to face the street
        j = (i + 1) % N
        if i in (33, 34, 35, 0, 1, 7, 18, 27): continue
        wedge(m, mix(d[i], d[j], .03), mix(d[i], d[j], .97), mix(e[i], e[j], .93), mix(e[i], e[j], .07), T, i + 60, (.05, .075))
    k = 0
    for r, y in ((0, .125), (1, .025), (2, -.075)):  # the blocks at the heart of it
        for i in range(7):
            x = -.345 + i * .102 + r * .01; q = quad(x, y, .092, .084)
            if any(not inside(inset(e, .012), *p) for p in q): continue
            wedge(m, q[0], q[1], q[2], q[3], T, k + 120, (.05, .09)); k += 1
    gx, gy = 0, W[0][1]; m.prism([(-.14, -.44), (.10, -.44), (.10, -.28), (-.14, -.28)], T - .004, .010, 'pave', k=.25); gate4(m, 0, gy + .070, T, .215, .16, .115, 0)
    for i in range(3): stables(m, .175 + i * .112, -.375 + .012 * i * i, T, .27, .104, .075, pi / 2, 4)
    rise = lambda x, y: T * max(0, 1 - max(0, gy - .03 - y) / .30) ** .72; P = [(.02 * sin(i * .9), gy - .02 - i * .037) for i in range(10)]; ribbon(m, P, .105, rise, 'pave', .012, True, .22); [drywall(m, [(x + q * .057, y) for x, y in P], .014, .024, rise, 'terrace', k=.2, drop=.05) for q in (-1, 1)]
    # the well, deep and stone lined, with its troughs
    apron(m, .36, .20, 'dust', 26, 4, .030, .2, -.34, -.93); wx, wy = -.34, -.93; m.lathe(wx, wy, .028, [(.10, 0), (.10, .012), (.062, .012)], 16, 'pave', k=.2); m.lathe(wx, wy, .038, [(.064, 0), (.062, .036), (.040, .038), (.038, -.03), (0, -.03)], 16, 'honeysmall', k=.15); m.lathe(wx, wy, .038, [(.039, .002), (0, .003)], 14, 'pool', k=.2)
    for q in (-1, 1): m.tube([(wx + q * .055, wy, .05), (wx + q * .045, wy, .15)], .006, 'timber', 5)
    m.tube([(wx - .06, wy, .148), (wx + .06, wy, .148)], .006, 'timber', 5); m.tube([(wx, wy, .146), (wx, wy, .05)], .002, '#d8c49a', 3)
    for x, y, t in ((-.50, -.96, .5), (-.20, -1.0, -.35)):
        with m.at(x, y, .028, t): room(m, quad(0, 0, .11, .045), 0, .026, 'honeysmall', 'pool', None, .010, .010)
    for i, (x, y, kd, t) in enumerate(((-.58, -.93, 'camel', -.3), (-.55, -1.02, 'goat', .6), (-.17, -1.07, 'goat', 1.6), (-.10, -.98, 'donkey', 2.9))): critter(m, x, y, .024, kd, t, .8, i, 'linen' if kd == 'donkey' else None)
    for i, (x, y, z, l) in enumerate(((-.27, -.92, .04, 'jar'), (-.38, -.99, .03, None), (-.24, -.84, .03, 'jar'), (.02, -.84, .09, 'jar'), (-.06, -.38, T + .006, 'jar'), (.02, -.52, T + .008, 'staff'))): man(m, x, y, z, i, .062, i * 1.7, l)
    for i, (x, y, h) in enumerate(((-.68, -.84, .26), (.60, -.82, .24), (1.10, -.20, .22))): h and tamarisk(m, x, y, -.004, h, i, 6)
    # the far side: gardens watered from the town's drains, and a flock coming home along the foot of the wall
    gz = .012; apron(m, .50, .17, 'dust', 30, 8, .014, .2, .16, .99)
    for i, (x, y, t, mt) in enumerate(((-.10, .985, .10, 'barley'), (.14, 1.00, .0, 'vine'), (.38, .965, -.14, 'barley'))): crops(m, x, y, gz, .20, .115, mt, 4, t, .022); [drywall(m, [(x + cos(t) * a - sin(t) * b * .07, y + sin(t) * a + cos(t) * b * .07) for a in (-.11, .0, .11)], .014, .022, gz, 'terrace', k=.2, drop=.02) for b in (-1, 1)]
    tiny(m, .02, 1.0, gz, 1, .062, 2, 'jar'); tiny(m, .26, .97, gz, 4, .062, 3)
    for i in range(4): x, y, z = hill(.555 + .014 * i, .36 + .06 * (i % 3)); critter(m, x, y, z - .004, 'goat' if i % 3 else 'sheep', pi + .15 * (i % 2), .8, i)
    x, y, z = hill(.665, .42); tiny(m, x, y, z, 0, .062, 1.4, 'staff')
    for i, (u, v) in enumerate(((.30, .25), (.37, .12), (.72, .16), (.80, .30), (.46, .10), (.90, .2))): x, y, z = hill(u, v); shrub(m, x, y, z, .034 + .012 * (i % 3), ['olive', 'oak', 'olive'][i % 3], i)
    for i, (u, v) in enumerate(((.33, .5), (.41, .6), (.60, .12), (.76, .5), (.86, .55), (.15, .5))): x, y, z = hill(u, v); rocks(m, x, y, z, .05, 1, 'limecrag', i)
    return m, 1536

def arad():
    """Arad: a square fort of the kingdom of Judah with walls like the teeth of a saw, its storerooms and its great rock-cut cistern, above the low broad houses of a Canaanite town two thousand years older"""
    m = Model('arad'); m.smooth = 34; cx, cy, s = .20, .30, .37; T = .40
    def H0(x, y): d = (abs(x - cx) ** 5 + abs(y - cy) ** 5) ** .2 - s - .07; return .07 + .035 * fbm(x * 1.5, y * 1.5, 0, 3) * step(0, .2, d) + (T - .086) * (1 - step(0, .40, d + .05 * noise3(x * 4, y * 4, 0, 1) * step(0, .1, d)))
    cist = [(.02, -.72), (.40, -.74), (.47, -.58), (.45, -.40), (.02, -.38), (-.03, -.55)]; hole = quad(.21, -.55, .28, .17, -.02); CZ = .150
    def H(x, y): return max(H0(x, y), (CZ - .030) * (1 - step(.24, .46, math.hypot(x - .21, (y + .56) * 1.15))))
    G = land(m, H, 1.04, .98, 'tellbare', 32, 30, [('dust', lambda x, y, z: .045 - abs(x - (.20 + .42 * step(-.12, -.40, y)) - .03 * sin(y * 9)) if y < -.05 else -1), ('turf', lambda x, y, z: (noise3(x * 2.3, y * 2.3, 0, 8) - .12 if z < .2 else -1)), ('cliff', lambda x, y, z: min(z - .17, T - .035 - z) * 3 + .25 * noise3(x * 5, y * 5, 0, 5) - .05)], 7, .10, skip=[inset(cist, .045)])
    # the saw-toothed wall
    P = []; tooth = []; n = 6
    for k in range(4):
        for i in range(n):
            for u, o in ((i / n, .0), ((i + 1) / n, .058)): a, b = -s + 2 * s * u, -s - o; c, e = cos(k * pi / 2), sin(k * pi / 2); P.append((cx + a * c - b * e, cy + a * e + b * c))
            tooth.append((P[-2], P[-1], k, i))
    Q = quad(cx, cy, 2 * s - .10, 2 * s - .10); h = .13; z = T - .002; deck(m, P, z + h, 'roof', [Q], k=.3); L = len(P)
    for i in range(L): a, b = P[i], P[(i + 1) % L]; m.face([(*a, z - .10), (*b, z - .10), (*b, z + h), (*a, z + h)], 'honeysmall' if i % 2 == 0 else 'field', k=.28)
    for i in range(4): a, b = Q[i], Q[(i + 1) % 4]; m.face([(*b, z), (*a, z), (*a, z + h), (*b, z + h)], 'field', k=.3)
    for a, b, k, i in tooth:
        if k == 0 and i in (2, 3): continue
        with m.at(*mix(a, b, .5), z + h - .002, math.atan2(b[1] - a[1], b[0] - a[0])): l = math.hypot(b[0] - a[0], b[1] - a[1]); merlons(m, -l / 2 + .01, l / 2, .011, 0, 3, .026, .026, .018, 'mudpale')
    for k in range(4):
        with m.at(cx, cy, 0, k * pi / 2):
            tower(m, -s - .01, -s - .01, z - .15, .125, .125, .35, 'honeysmall', 'mudwash', 0, .46)
            for q in ((-.078, .078) if k == 0 else ()): tower(m, q, -s - .035, z - .07, .088, .13, .26, 'honeysmall', 'mudwash', 0, .28)
    m.box(cx, cy - s - .036, z - .01, .062, .025, .095, DARK, k=.1); m.box(cx, cy - s - .040, z + .083, .075, .04, .014, 'timber', k=.1); m.box(cx, cy - s - .02, z + .097, .07, .08, .045, 'mudwash', 'roof', k=.2)
    # inside: storerooms with their jars, quarters, a granary and the open court
    deck(m, inset(Q, -.004), z + .006, 'court'); i0 = s - .05
    for i in range(5):
        x = cx - i0 + .038 + i * .074; room(m, quad(x, cy + i0 - .105, .076, .21), z, .085 + .004 * (i % 2), 'mudwash', 'court' if i != 2 else 'roof', 'field', .010, .078 if i != 2 else .016); opening(m, (x - .038, cy + i0 - .21), (x + .038, cy + i0 - .21), .5, z + .004, .030, .055)
        if i != 2: [jar(m, x + (q % 2 - .5) * .030, cy + i0 - .045 - .035 * (q // 2) - .008 * (q % 2), z + .012, .050, mat=['clay', 'claypale', 'clay'][(q + i) % 3]) for q in range(6)]
    for i in range(3): y = cy - i0 + .085 + i * .115; q = quad(cx - i0 + .07, y, .14, .112); room(m, q, z, .075 + .012 * (i % 2), ['mudpale', 'mudwarm', 'mudwash'][i], 'roof', 'field', .012, .018); opening(m, q[1], q[2], .5, z, .03, .05); roofs(m, cx - i0 + .07, y, z + .06 + .012 * (i % 2), 0, [3, 11, 2][i], .03)
    for i in range(3): y = cy - i0 + .075 + i * .135; q = quad(cx + i0 - .065, y, .13, .13); room(m, q, z, .09 - .012 * i, ['lime', 'mudwash', 'mudwarm'][i], 'roof', 'field', .012, .018); opening(m, q[3], q[0], .5, z, .03, .05)
    awning(m, cx + i0 - .065, cy - i0 + .075, z + .072, .09, .08, .05, 'red'); awning(m, cx + i0 - .20, cy + .07, z + .006, .12, .10, .075, 'blue'); m.box(cx + i0 - .065, cy + .07 - .01, z + .050, .09, .07, .006, 'grain', k=.2)
    for i in range(4): X, Y = cx + i0 - .215 + .075 * (i % 2), cy + i0 - .09 + .08 * (i // 2) - .02; 0 if i > 1 else (m.lathe(X + .06, Y + .0, z, [(.040, 0), (.040, .07), (.026, .098), (0, .106)], 12, 'mudpale', k=.2), m.box(X + .06, Y - .040, z + .035, .018, .012, .02, DARK))
    for i, (x, y, l) in enumerate(((.16, .18, 'staff'), (.24, .17, 'staff'), (.20, .32, 'jar'), (.10, .30, None), (.34, .36, None))): man(m, x, y, z + .006, i, .066, i * 1.9, l)
    critter(m, .13, .10, z + .006, 'donkey', .6, .75, 1, 'linen'); [man(m, cx + x, cy + y, z + h + .0, 0, .062, t, 'staff') for x, y, t in ((.22, -s + .012, 0), (-s + .01, .12, -1.57))]
    # the cistern, cut in the rock at the foot of the hill, and the channel that fills it
    c = cist if area(cist) > 0 else cist[::-1]; deck(m, c, CZ, 'chalk', [hole], k=.5)
    for i in range(6): a, b = c[i], c[(i + 1) % 6]; A, B = mix(a, mid(c), -.10), mix(b, mid(c), -.10); m.face([(*A, CZ - .07), (*B, CZ - .07), (*b, CZ), (*a, CZ)], 'limecrag', k=.45)
    pit(m, hole, CZ, .135, 'limecrag', DARK, k=.3, taper=.97); deck(m, [mix(q, mid(hole), .01) for q in hole], CZ - .080, 'pool', k=.3)
    for i in range(7): m.box(.085 + i * .024, -.489, CZ - .13, .025, .045, .125 - i * .0125, 'honeysmall', k=.12)
    for a, b in ((0, 1), (1, 2), (3, 0)): drywall(m, [mix(hole[a], mid(hole), -.16), mix(mix(hole[a], hole[b], .5), mid(hole), -.16), mix(hole[b], mid(hole), -.16)], .022, .020, CZ, 'honeysmall', drop=.004)
    ch = smooth([(.305, -.13), (.315, -.25), (.285, -.36), (.27, -.455)], 4); g2 = lambda x, y: max(G(x, y), CZ if y < -.37 else 0); ribbon(m, ch, .032, g2, 'pool', .014, True, .2)
    for q in (-1, 1): drywall(m, [(x + q * .026, y) for x, y in ch], .018, .022, g2, 'honeysmall', k=.2)
    for i, (x, y, l, t) in enumerate(((.10, -.42, 'jar', 1), (.40, -.60, 'jar', 2.5), (.02, -.50, None, 1.5))): man(m, x, y, CZ, i + 1, .066, t, l)
    critter(m, .47, -.80, G(.47, -.80), 'donkey', 2.2, .8, 2, 'clay'); critter(m, .60, -.62, G(.60, -.62), 'donkey', 1.7, .8, 2, 'linen')
    # the old town below: broad rooms, each with its door in the long side, a bench and a post in the middle, and a yard in front
    tw = smooth([(-1.0, .28), (-.94, -.10), (-.80, -.46), (-.50, -.76), (-.12, -.90), (.24, -.92)], 4); drywall(m, tw, .050, .062, G, 'fieldbig', 'terrace', .35)
    for i in range(2, len(tw) - 1, 4): a, b = tw[i - 1], tw[i + 1]; t = math.atan2(b[1] - a[1], b[0] - a[0]); m.lathe(*tw[i], G(*tw[i]) - .02, [(.062, 0), (.056, .115), (.040, .115), (.038, .07), (0, .07)], 9, 'fieldbig', k=.35, a0=t - pi, a1=t); m.lathe(*tw[i], G(*tw[i]) + .05, [(.05, 0), (0, .001)], 9, 'fieldbig', k=.3)
    for i, (x, y, t, w) in enumerate(((-.68, .46, .1, .20), (-.50, .60, -.1, .18), (-.76, .18, .25, .19), (-.50, .29, .05, .20), (-.74, -.10, .35, .19), (-.50, .02, .15, .18), (-.60, -.36, .5, .20), (-.37, -.22, .3, .19), (-.36, -.53, .35, .20), (-.16, -.42, .1, .16), (-.16, -.68, .2, .17), (-.94, .02, .3, .0))):
        z = G(x, y) + .008; d = .095; roofed = i % 3 == 1; h = .060
        if not w: continue
        with m.at(x, y, z - .004, t):
            q = quad(0, .03, w, d); room(m, q, 0, h, 'field' if i % 2 else 'fieldbig', 'roof' if roofed else 'court', None, .016, .014 if roofed else .050, drop=.11); opening(m, q[0], q[1], .5, .006, .032, h * .72)
            y0 = .03 - d / 2; u = quad(-.012, y0 - .04, w * .86, .082); m.face([(a, b, .008) for a, b in u], 'dust', k=.4); drywall(m, [u[3], u[0], mix(u[0], u[1], .40)], .013, .026, 0, 'field', drop=.11); drywall(m, [mix(u[0], u[1], .62), u[1], u[2]], .013, .026, 0, 'field', drop=.11)
            if roofed: roofs(m, 0, .03, h - .014, 0, [2, 5, 1, 3, 8, 6][i // 3], .032)
            else: m.box(0, .04, .009, .014, .014, .03, 'honey', k=.1); m.box(0, .03 + d / 2 - .024, .009, w - .036, .014, .012, 'honeysmall', k=.1)
            i % 2 and m.lathe(w * .22, y0 - .05, .006, [(.016, 0), (.014, .014), (0, .016)], 7, 'claypale', k=.1); i % 4 == 0 and jar(m, -w * .25, y0 - .03, .008, .042)
    for i, (x, y, kd) in enumerate(((-.62, .08, 'goat'), (-.57, .11, 'sheep'), (-.30, -.38, 'goat'), (-.88, .36, 'sheep'))): critter(m, x, y, G(x, y), kd, i * 2, .9, i)
    for i, (x, y) in enumerate(((-.58, -.17), (-.30, -.06), (-.42, .17), (-.02, -.79))): man(m, x, y, G(x, y), i + 3, .064, i, 'jar' if i == 1 else None)
    tamarisk(m, .80, -.52, G(.80, -.52), .26, 2); acacia(m, .86, -.12, G(.86, -.12), .22, 3); fruit(m, -.28, .76, G(-.28, .76), .18, 'olive', 2); fruit(m, -.80, -.62, G(-.80, -.62) - .0, .16, 'olive', 3)
    # the far side of the hill: a patrol path, goats on the slope, an old field held by a wall
    man(m, cx + .05, cy + s - .012, z + h, 3, .062, pi, 'staff'); man(m, cx + s - .01, cy - .10, z + h, 2, .062, 1.57, 'staff')
    drywall(m, smooth([(.70, .74), (.84, .50), (.88, .24), (.84, .02)], 4), .026, .035, G, 'terrace', k=.3)
    for i, (x, y, t) in enumerate(((.74, .44, 1.2), (.78, .30, 1.9), (.74, .20, .7), (.00, .84, 2.9))): x, y, q = stand(G, x, y, rx=1.04, ry=.98, far=.95); critter(m, x, y, q - .002, 'goat' if i % 2 else 'sheep', t, .9, i)
    fruit(m, .80, .66, G(.80, .66), .17, 'olive', 5, 5); fruit(m, .58, .90, G(.58, .90), .13, 'fig', 1, 5)
    for i, (x, y) in enumerate(((.24, .82), (.52, .80), (-.10, .70), (.76, .06), (-.22, .50), (.66, -.30))): shrub(m, x, y, G(x, y), .034 + .01 * (i % 3), ['olive', 'oak'][i % 2], i)
    return m, 1024

def grade(H, x, y, e=.03): return math.hypot(H(x + e, y) - H(x - e, y), H(x, y + e) - H(x, y - e)) / (2 * e)
def cistern(m, x, y, z, r, turn=0, steps=6):
    """a round cistern sunk in rock: a raised rim, dark sides, water low down, a few steps"""
    with m.at(x, y, z, turn): m.lathe(0, 0, -.03, [(r * 1.5, 0), (r * 1.32, .045), (r * 1.02, .05), (r, .05)], 16, 'chalk', k=.3, plan=lambda a: 1 + .05 * sin(a * 3)); m.lathe(0, 0, .02, [(r, 0), (r * .98, -.01), (r * .96, -.022)], 16, 'limecrag', k=.2); m.lathe(0, 0, .003, [(r * .965, 0), (0, .0005)], 16, 'pool', k=.3); [m.box(cos(.5 + i * .3) * r * .84, sin(.5 + i * .3) * r * .84, -.01, r * .26, r * .24, .058 - i * .009, 'honeysmall', k=.1, turn=.5 + i * .3) for i in range(steps)]

def negevfort():
    """A small fort of the Negev highlands, about 950 BC: a ring of rooms built end to end that is itself the wall, an open court with tents inside, a cistern, and a watchman looking out over bare ridges"""
    m = Model('negevfort'); m.smooth = 34; T = .36
    def H(x, y):
        d = (abs(x / .69) ** 2.6 + abs(y / .53) ** 2.6) ** (1 / 2.6) - 1; k = noise3(x * 2.6, y * 2.6, 0, 4) * .34 + noise3(x * 6, y * 6, 0, 6) * .05; o = step(0, .2, d); low = 1 - step(0, .66, max(0, d + k * step(0, .35, d))); led = low * 3; led = (math.floor(led) + step(.36, .64, led % 1)) / 3
        return .03 + (T - .046) * (.25 * low + .75 * led) + o * (.17 * math.exp(-((x + .74) / .17) ** 2 - ((y - .44) / .20) ** 2) + .13 * math.exp(-((x - .80) / .16) ** 2 - ((y + .30) / .22) ** 2))
    G = land(m, H, 1.08, .94, 'tellbare', 38, 34, [('dust', lambda x, y, z: .045 - abs(x - .02 - .16 * sin((y + .4) * 4)) if y < -.36 else -1), ('court', lambda x, y, z: 1 - math.hypot(x / .46, y / .34)), ('limecrag', lambda x, y, z: (grade(H, x, y) - 1.15 + .5 * noise3(x * 6, y * 6)) if z > .04 else -1), ('chalk', lambda x, y, z: (grade(H, x, y) - .55 + .5 * noise3(x * 5, y * 5, 0, 2)) if z > .04 else -1)], 5, .15)
    N = 20; O = oval(.60, .445, N, -pi / 2 + pi / N, 0, .01, .03, 5); J = [mix(p, (0, .01), .215 if abs(p[0]) > .3 else .25) for p in O]
    for i in range(N):
        if i == N - 1: continue
        j = (i + 1) % N; rf = rnd(i, 3); h = .105 + .018 * rnd(i, 4) - (.03 if i in (7, 12) else 0); op = rf < .58; w = ['field', 'fieldbig'][i % 2]; room(m, [O[i], O[j], J[j], J[i]], T - .004, h, w, ('dust' if op else 'thatch' if i % 2 else 'roof'), None, .020, h - .012 if op else .012, (), .05); opening(m, J[j], J[i], .5, T, .036, .068, out=.005)
        C = mid([O[i], O[j], J[j], J[i]])
        if op: jar(m, *mix(C, O[i], .35), T + .008, .05); i % 3 == 0 and m.box(*mix(C, J[j], .2), T + .009, .05, .035, .008, ['red', 'blue', 'ochre'][i % 9 // 3], k=.1, turn=i * 2 * pi / N)
        elif i % 2 == 0: [m.box(*mix(C, O[j if q else i], .3), T + h - .014, .028, .022, .012, ['grain', 'figs'][q], k=.1, turn=i) for q in (0, 1)]
    a, b = O[N - 1], O[0]; [m.box(p[0], p[1] + .05, T - .05, .05, .13, .19, 'fieldbig', 'terrace', k=.3) for p in (mix(a, b, .06), mix(a, b, .94))]; m.box(0, a[1] + .05, T + .11, abs(a[0] - b[0]) * 1.1, .035, .02, 'timber', k=.2)
    # the court
    for x, y, t, c, w in ((-.22, .14, .35, 'goathair', .26), (.10, .20, -.1, 'goathair', .26), (-.24, -.10, 1.1, 'linen', .17)): parts_tent(m, x, y, T, w, w * .62, .105, t, c)
    awning(m, .28, .08, T, .15, .12, .09, 'red', .3); cistern(m, .20, -.11, T, .062, 1.5, 5); fire(m, -.03, -.04, T, .026)
    for i, (x, y, l) in enumerate(((-.07, -.09, None), (.03, .00, None), (-.09, .0, None), (.13, -.19, 'jar'), (.02, -.28, 'staff'), (.29, .05, None))): man(m, x, y, T, i, .078, i * 1.5 + 1, l)
    for i, (x, y, kd) in enumerate(((.33, -.05, 'donkey'), (.02, .09, 'goat'), (-.12, -.20, 'goat'), (-.07, -.23, 'sheep'))): critter(m, x, y, T, kd, 1.9 * i + .4, .9, i, 'ochre' if kd == 'donkey' else None)
    # the watchman on his tower
    tx, ty = mix(O[4], J[4], .4); m.box(tx, ty, T - .05, .15, .15, .25, 'fieldbig', 'roof', k=.3, taper=.94)
    with m.at(tx, ty, T): parapet(m, .14, .14, .199, 'field', .016, .022)
    man(m, tx + .01, ty - .02, T + .20, 0, .10, .3, 'staff'); m.tube([(tx - .045, ty + .04, T + .2), (tx - .045, ty + .04, T + .31)], .004, 'timber', 4); awning(m, tx, ty + .01, T + .2, .12, .11, .115, 'ochre')
    # outside: the track up, a loaded string coming in, thorn trees
    for i, (x, y, kd) in enumerate(((.11, -.60, 'donkey'), (.16, -.72, 'camel'))): critter(m, x, y, G(x, y) - .002, kd, 1.9, .95, i, ['clay', 'blue'][i])
    man(m, .03, -.52, G(.03, -.52), 1, .078, 2.9, 'staff'); acacia(m, -.66, -.56, G(-.66, -.56), .27, 2); acacia(m, .84, .28, G(.84, .28) - .01, .24, 5); tamarisk(m, .62, -.62, G(.62, -.62), .20, 2)
    pebbles(m, [(cos(i * 2.4) * (.66 + .2 * rnd(i, 2)), sin(i * 2.4) * (.56 + .2 * rnd(i, 3))) for i in range(34)], G, .030, ('#d8ccb0', '#b9a888', '#e8deca', '#9d8a6c'), 2)
    # the far side: a herd on the ledges, wild goats, and a wall across the gully that holds a strip of green
    for i, (x, y, k) in enumerate(((.28, .66, 1.2), (.40, .70, 1.0))): m.prism(oval(.085, .055, 9, 0, x, y + .01, .3, i), G(x, y) - .10, .10, 'chalk', 'tellbare', k=.5, taper=1.35); ibex(m, x, y + .012, G(x, y) - .001, [2.9, .2][i], k)
    for i, (x, y, t) in enumerate(((-.10, .72, 2.9), (.02, .76, 3.3), (-.20, .76, 2.6), (-.06, .82, 3.0), (-.68, .10, 1.2), (-.72, -.02, 1.7))): x, y, z = stand(G, x, y, rx=1.08, ry=.94, far=.93); critter(m, x, y, z - .003, 'goat' if i % 3 else 'sheep', t, 1.0, i)
    man(m, *stand(G, .14, .74, rx=1.08, ry=.94, far=.94), 3, .078, 1.5, 'staff'); drywall(m, smooth([(-.62, .68), (-.44, .76), (-.28, .86)], 4), .026, .04, G, 'terrace', k=.3)
    for i, (x, y) in enumerate(((-.50, .68), (-.40, .72), (.60, .62), (.86, .06), (.20, .84), (-.84, -.20), (-.90, .16), (.50, .76), (.78, -.46), (.34, .58))): shrub(m, x, y, G(x, y) - .004, .036 + .012 * (i % 3), ['olive', 'oak', 'olive'][i % 3], i)
    acacia(m, .32, .84, G(.32, .84) - .01, .19, 7)
    return m, 1024
parts_tent = tent

def ingot(m, x, y, z, r=.024, turn=0):
    """a round bun of copper, as it set in the bottom of the furnace"""
    m.lathe(x, y, z, [(r * .7, 0), (r, r * .3), (r * .8, r * .55), (0, r * .6)], 8, 'copper' if int(r * 1e5) % 2 else '#a04f2c', k=.1, a0=turn, a1=turn + 2 * pi)
def basket(m, x, y, z, r, load='ingot', seed=0):
    m.lathe(x, y, z, [(r * .7, 0), (r, r * .8), (r * .98, r * 1.2), (r * .8, r * .9), (0, r * .9)], 7, 'thatch', k=r * 2); [ingot(m, x + cos(i * 2.1) * r * .4, y + sin(i * 2.1) * r * .4, z + r * (.9 + .16 * i), r * .46, i) for i in range(3)] if load == 'ingot' else [m.lathe(x + cos(i * 1.6) * r * .4, y + sin(i * 1.6) * r * .4, z + r * .85, [(r * .36, 0), (r * .3, r * .3), (0, r * .5)], 5, ['#3f9d7c', '#2f7f69', '#58b592', '#8a6a4a'][(i + seed) % 4]) for i in range(4)]
def heap(m, x, y, z, r, h, mats, n=14, seed=0, base=None):
    """a pile of broken lumps"""
    m.hill(x, y, r, h, base or mats[0], seed, seg=12, rows=3, rough=.3, shape=1.1, z=z - .006)
    for i in range(n): a = i * 2.4 + seed; q = r * math.sqrt((i + .5) / n) * .95; l = r * (.13 + .10 * rnd(i, seed)); m.lathe(x + cos(a) * q, y + sin(a) * q, z + h * (1 - q / r) * .9 - l * .1, [(l, 0), (l * .8, l * .7), (0, l)], 5, mats[i % len(mats)], a0=a, a1=a + 2 * pi)

def drape(m, x, h, cloth='blue'):
    """a saddle cloth over a camel's hump, hanging down on both sides. h: how high the camel is"""
    S = [(-.076, .52), (-.078, .64), (-.056, .80), (-.022, .905), (.022, .905), (.056, .80), (.078, .64), (.076, .52)]; U = (-.085, -.045, 0, .045, .085); f = lambda u, q: (x + u, q[0] * (1 - abs(u) * 1.2), h * (q[1] - (abs(u) / .085) ** 2 * .10 * max(0, q[1] - .55) / .35) + .012)
    for a, b in zip(U, U[1:]):
        for i, (p, q) in enumerate(zip(S, S[1:])): c = [f(a, q), f(a, p), f(b, p), f(b, q)]; uv = [((i + 1) / 3.5, a / .17), (i / 3.5, a / .17), (i / 3.5, b / .17), ((i + 1) / 3.5, b / .17)]; m.face(c, cloth, uv=uv); i in (0, 6) and m.face(c[::-1], cloth, uv=uv[::-1])

def copper():
    """The copper road from the Arabah: camels and donkeys loaded with round copper ingots setting out along a dry wadi, past a small clay furnace with its bellows, black slag and green ore"""
    m = Model('copper'); m.smooth = 46
    B = smooth([(-1.1, -.52), (-.66, -.66), (-.20, -.58), (.26, -.72), (.66, -.62), (1.1, -.42)], 6); near = lambda x, y: min(math.hypot(x - a, y - b) for a, b in B)
    def H(x, y): return .125 + .03 * fbm(x * 1.6, y * 1.6, 0, 2) - .105 * (1 - step(.08, .21, near(x, y))) + .22 * step(.42, 1.0, y + .25 * abs(x) + .12 * noise3(x * 3, y * 3, 0, 4))
    G = land(m, H, 1.06, .96, 'tellbare', 30, 26, [('dust', lambda x, y, z: .135 + .02 * noise3(x * 6, y * 6) - near(x, y)), ('#3a302b', lambda x, y, z: .25 + .09 * noise3(x * 7, y * 7) - math.hypot(x + .34, (y - .30) * 1.2)), ('redcrag', lambda x, y, z: z - .165 + .03 * noise3(x * 6, y * 6, 0, 3)), ('earth', lambda x, y, z: noise3(x * 2.4, y * 2.4, 0, 6) - .12)], 8, .11)
    for x, y, r, h, sd in ((-.62, .70, .30, .34, 2), (-.18, .84, .28, .26, 5), (.66, .72, .30, .30, 8)): m.hill(x, y, r, h, 'redcrag', sd, seg=22, rows=6, rough=.34, shape=.62, flat=.07, z=G(x, y) - .09)
    # the string of animals
    row = ((.70, -.26, 'caravan-camel-far', .36, .12), (.28, -.33, 'donkey-far', .235, .0), (-.06, -.31, 'camel-far', .33, -.02), (-.46, -.34, 'donkey-far', .235, .08))
    for i, (x, y, n, h, t) in enumerate(row):
        z = G(x, y) - .006; free(m, n, x, y, z, h, t, 1150 if 'donkey' not in n else 950)
        with m.at(x, y, z, t):
            dk = 'donkey' in n; w, top = (.060, h * .60) if dk else (.070, h * .68)
            if not dk and i == 2: drape(m, -.02, h)
            for q in (-1, 1): basket(m, -.02, q * (w + .028), top - .075, .046, 'ingot' if i != 1 else 'ore', i); m.tube([(-.02, q * (w + .03), top - .02), (-.02, q * w * .6, top + .055), (-.02, 0, top + .068)], .004, '#d8c49a', 4)
    for (x, y, n, h, t), (x2, y2, n2, h2, t2) in zip(row[1:], row): a = (x + h * .42, y, G(x, y) + h * .72); b = (x2 - h2 * .42, y2, G(x2, y2) + h2 * .6); m.tube([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, min(a[2], b[2]) - .03), b], .0035, '#d8c49a', 3)
    for i, (x, y, t, l) in enumerate(((.93, -.20, 1.4, 'staff'), (.47, -.20, 1.2, None), (-.24, -.44, 1.6, 'staff'))): folk(m, x, y, G(x, y) - .004, [0, 2, 3][i], .21, t, l)
    # the smelter's yard
    fx, fy = -.34, .30; fz = G(fx, fy) - .004; m.lathe(fx, fy, fz, [(.095, 0), (.085, .06), (.062, .13), (.058, .165), (.042, .165), (.040, .12), (0, .12)], 14, 'mudred', k=.18, plan=lambda a: 1 + .05 * sin(a * 3)); m.lathe(fx, fy, fz, [(.0405, .135), (0, .14)], 10, '#ff9a2e'); m.box(fx, fy - .085, fz, .05, .03, .055, '#2a1a14', k=.1); m.box(fx, fy - .094, fz + .004, .034, .02, .034, '#ff8a24', k=.1)
    for i in range(4): a = i * 1.7; m.lathe(fx + cos(a) * .018, fy + sin(a) * .018, fz + .14, [(.014, 0), (.016, .02), (0, .07 + .03 * (i % 2))], 5, ['#ffd35a', '#f08a24'][i % 2])
    m.tube([(fx, fy - .10, fz + .012), (fx + .02, fy - .17, fz + .008), (fx + .05, fy - .21, fz + .006)], .014, '#f0702a', 5, r1=.008)
    for q in (-1, 1): bx, by = fx + .20, fy + q * .05; m.lathe(bx, by, fz, [(.042, 0), (.044, .035), (.040, .038)], 10, 'clay', k=.1); m.lathe(bx, by, fz + .037, [(.041, 0), (.036, .022 + .014 * q), (.018, .034 + .02 * q), (0, .036 + .02 * q)], 10, '#7a4a30', k=.1); m.tube([(bx - .035, by, fz + .02), (fx + .075, fy + q * .012, fz + .035)], .009, 'claypale', 5)
    folk(m, fx + .29, fy, fz + .003, 3, .20, -1.5); folk(m, fx - .18, fy - .10, fz + .003, 4, .19, 1.7, 'staff'); heap(m, -.72, .22, G(-.72, .22), .17, .13, ['#2a2422', '#3a322e', '#1e1a19', '#4d423b'], 19, 1); heap(m, -.64, -.06, G(-.64, -.06), .11, .07, ['#332b28', '#221d1c', '#4a3f39'], 12, 4); heap(m, -.06, .42, G(-.06, .42), .10, .07, ['#1a1716', '#2b2523'], 9, 6)
    heap(m, .20, .28, G(.20, .28), .13, .10, ['#3f9d7c', '#2f7f69', '#58b592', '#9a7a56', '#3b8f86'], 20, 2, '#4a8a70'); folk(m, .33, .17, G(.33, .17), 5, .19, 1.0); m.lathe(.25, .11, G(.25, .11), [(.05, 0), (.045, .03), (.02, .032), (0, .02)], 9, 'basalt', k=.1)
    # ingots waiting on a mat, and the smiths' shade
    X, Y = .56, .10; z = G(X, Y); m.box(X, Y, z - .004, .24, .17, .010, 'ochre', k=.24, turn=.2)
    for i in range(14): ingot(m, X - .075 + .048 * (i % 4) + .024 * (i > 7), Y - .04 + .046 * (i // 4 % 3 if i < 8 else i // 4 - 2) + .02 * (i > 7), z + .006 + .018 * (i > 7), .0265 + .001 * (i % 2), i)
    for i, (x, y) in enumerate(((.74, .06), (.72, .17), (-.14, .06))): basket(m, x, y, G(x, y), .05, 'ore' if i == 2 else 'ingot', i)
    awning(m, .72, .28, G(.72, .28), .34, .24, .20, 'red', -.15); jar(m, .64, .26, G(.64, .26), .10); jar(m, .71, .30, G(.71, .30), .09, 0, 'claypale'); m.box(.82, .27, G(.82, .27), .10, .13, .012, 'blue', k=.1)
    acacia(m, -.88, .36, G(-.88, .36), .42, 1); acacia(m, .34, .72, G(.34, .72) - .01, .36, 4); pebbles(m, [(-.80 + i * .066, B[min(len(B) - 1, int((i * .066 + .30) / 2.2 * len(B)))][1] + .17 * (rnd(i, 7) - .5) * 1.25) for i in range(25)], G, .024, ('#cbb08a', '#9c8468', '#b58a68', '#7d6b5c'), 3)
    for i, (x, y) in enumerate(((-.50, -.49), (.84, -.38), (-.86, -.36))): puff(m, x, y, G(x, y) + .01, .038, 'reeds', i, .8, 6)
    # the red rocks behind: blocks fallen from them, wild goats, thorn bushes
    for i, (x, y, k, t) in enumerate(((-.60, .66, 1.5, 2.4), (.64, .70, 1.4, .6))): ibex(m, x, y, G(x, y) + .16, t, k)
    for i, (x, y) in enumerate(((-.40, .90), (.20, .92), (.42, .88), (.90, .50), (-.92, .58), (-.02, .88))): rocks(m, x, y, G(x, y), .08, 1, 'redcrag', i)
    for i, (x, y) in enumerate(((.06, .86), (-.44, .80), (.92, .36), (-.96, .10), (.50, -.84), (-.40, -.84))): puff(m, x, y, G(x, y) + .006, .040, ['oak', 'reeds', 'olive'][i % 3], i, .7, 7)
    return m, 1024

def horned(m, x, y, z, h, r, mat='lime', seg=10):
    """a column with the plain capital of the Nabataeans: a block that spreads, and a horn at each corner"""
    m.box(x, y, z, r * 3, r * 3, r * .7, mat, k=.2); m.lathe(x, y, z + r * .7, [(r * 1.3, 0), (r * 1.3, r * .4), (r, r * .7), (r * .88, h - r * 4.2), (r * 1.1, h - r * 4.0), (r * .95, h - r * 3.7)], seg, mat, k=.2); t = z + h - r * 3.0; a, b = r * .95, r * 1.45
    q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for i in range(4): (c, d), (e, f) = q[i], q[(i + 1) % 4]; m.face([(x + c * a, y + d * a, t), (x + e * a, y + f * a, t), (x + e * b * 1.28, y + f * b * 1.28, t + r * 2), (x + (c + e) / 2 * b * .9, y + (d + f) / 2 * b * .9, t + r * 1.5), (x + c * b * 1.28, y + d * b * 1.28, t + r * 2)], mat, k=.2)
    m.box(x, y, t + r * 1.9, r * 3.5, r * 3.5, r * 1.1, mat, k=.2)
def archhouse(m, x, y, z, w, d, h, turn=0, seed=0, roofed=.6, drop=.10, wash='honey'):
    """a Nabataean house: cut stone, and a roof of slabs laid over a row of round arches. roofed: how much of the roof is on, from the back"""
    with m.at(x, y, z, turn):
        hatches(m, 0, 0, 0, w, d, h * .5, (1, 2, 3), 2, .020, .026)
        q = quad(0, 0, w, d); n = max(3, round(w / .05)); t = .016; room(m, q, 0, h, wash, 'pave', None, t, h - .01, drop=drop, k=.28); iw, idp = w - 2 * t, d - 2 * t; opening(m, q[0], q[1], .3 + .3 * rnd(seed, 1), .0, .034, h * .55, out=.005, lintel='lime'); opening(m, q[0], q[1], .82, h * .5, .020, .026, out=.005, lintel='lime')
        for i in range(n):  # the arches run front to back; the slabs lie across them
            X = -iw / 2 + iw * (i + .5) / n
            with m.at(X + .008, 0, .004, pi / 2): m.slab([(-idp / 2, 0), (idp / 2, 0), (idp / 2, h * .90), (-idp / 2, h * .90)], [rarch(idp * .82, h * .84 - idp * .41 if h * .84 > idp * .45 else .01, 7)], .016, 'lime', k=.2)
        if roofed > 0: e = w * roofed; s = 1 if rnd(seed, 2) > .5 else -1; m.box(s * (w - e) / 2 * .97, 0, h * .93, e - t * 1.2, d - t * 1.9, .012, 'roofpale', k=.3); roofs(m, s * (w - e) / 2, 0, h * .93 + .013, 0, seed, .03)

def archhall(m, x, y, z, w, d, h, turn=0, seed=0, drop=.10, wash='honey'):
    """the same house seen before its roof is finished: a wide arched front, the row of arches standing behind it, slabs laid over the back ones"""
    with m.at(x, y, z, turn):
        hatches(m, 0, 0, 0, w, d, h * .5, (1, 2, 3), 2, .020, .026)
        t = .018; q = quad(0, 0, w, d); m.face([(*q[i], .004) for i in range(4)], 'pave', k=.25); m.box(0, d / 2 - t / 2, -drop, w, t, h + drop, wash, k=.28); [m.box(s * (w / 2 - t / 2), -t / 2, -drop, t, d - t, h + drop, wash, k=.28) for s in (-1, 1)]; sp = w - 2 * t - .006; r = sp * .44; m.face([(-w / 2, -d / 2 - .001, -drop), (w / 2, -d / 2 - .001, -drop), (w / 2, -d / 2 - .001, .004), (-w / 2, -d / 2 - .001, .004)], wash, k=.28); n = 4
        for i in range(n):
            with m.at(0, -d / 2 + .002 + (d - t - .02) * i / n, .003): m.slab([(-sp / 2, 0), (sp / 2, 0), (sp / 2, h * .97), (-sp / 2, h * .97)], [rarch(2 * r, max(.006, h * .88 - r), 8)], .017, 'lime' if i else 'honeysmall', k=.25)
        m.box(0, d * .17, h * .985, w * .99, d * .62, .012, 'roofpale', k=.3); roofs(m, 0, d * .17, h * .985 + .012, 0, seed, .034); jar(m, -w * .2, -d * .3, .005, .04); jar(m, w * .22, -d * .05, .005, .045, mat='claypale')

def gable(m, x, y, z, w, d, h, mat='redtile', wall='honeysmall'):
    """a low pitched roof, its ridge running left to right"""
    a, b, e = w / 2, d / 2, .012; A = lambda s, t, q: (x + s * a, y + t * b, z + q)
    for t in (-1, 1):
        f = [A(-t, t, 0), A(t, t, 0), A(t, 0, h), A(-t, 0, h)]; f = f[::-1] if t > 0 else f; l = math.hypot(b, h); U = [(0, 0), (w / .22, 0), (w / .22, l / .22), (0, l / .22)]; f = [A(-1, -1, e), A(1, -1, e), A(1, 0, h), A(-1, 0, h)] if t < 0 else [A(1, 1, e), A(-1, 1, e), A(-1, 0, h), A(1, 0, h)]; m.face(f, mat, uv=U); g = [A(-1, -1, 0), A(1, -1, 0), A(1, -1, e), A(-1, -1, e)] if t < 0 else [A(1, 1, 0), A(-1, 1, 0), A(-1, 1, e), A(1, 1, e)]; m.face(g, 'timber', k=.2)
        m.face([A(t, -t, 0), A(t, t, 0), A(t, t, e), A(t, 0, h), A(t, -t, e)], wall, k=.2)
    m.face([A(-1, 1, 0), A(1, 1, 0), A(1, -1, 0), A(-1, -1, 0)], 'timber', k=.2); m.tube([A(-1.01, 0, h), A(1.01, 0, h)], .009, mat, 5)

def avdat():
    """Avdat, the Nabataeans' caravan town on the incense road: a walled terrace with a colonnade on the hilltop, stone houses roofed over arches down the slope, rooms cut in the chalk below, a wine press, and camels coming in"""
    m = Model('avdat'); m.smooth = 34; A = .46; B = .245
    cl = smooth([(-1.0, -.10), (-.78, -.34), (-.45, -.46), (0, -.50), (.42, -.45), (.74, -.30), (1.0, .0)], 5)
    def line(x): i = max(0, min(len(cl) - 2, next((j for j in range(len(cl) - 1) if cl[j + 1][0] >= x), len(cl) - 2))); (a, b), (c, d) = cl[i], cl[i + 1]; return b + (d - b) * (x - a) / (c - a)
    def H(x, y):
        v = y - line(max(-1, min(1, x))); k = .018 * fbm(x * 3, y * 3, 0, 3)
        if v < 0: return .05 + k + .03 * step(-.3, 0, v)
        return .08 + (B - .08) * step(0, .05, v) + (A - B - .01) * step(.05, .62, v) + k
    top = [(-.62, .16), (-.24, .13), (.20, .13), (.64, .18), (.72, .44), (.58, .74), (.10, .84), (-.44, .78), (-.70, .48)]; T = .60
    plot = [(.44, -.70), (.80, -.58), (.86, -.42), (.70, -.38), (.44, -.50)]
    G = land(m, H, 1.06, 1.09, 'tellbare', 34, 32, [('chalk', lambda x, y, z: max(.10 - abs(y - line(max(-1, min(1, x))) - .03) * 1.6, .035 - abs(z - .27 + .05 * noise3(x * 3, y * 3, 0, 4)) + .03 * noise3(x * 9, y * 9, 0, 4) if y > .55 else -1)), ('dust', lambda x, y, z: .045 - abs(x - (-.56 + .34 * (y + .3))) if -.42 < y < .16 else -1), ('earth', lambda x, y, z: -.10 - (y - line(max(-1, min(1, x)))) + .05 * noise3(x * 5, y * 5)), ('turf', lambda x, y, z: noise3(x * 2.6, y * 2.6, 0, 12) - .27 - .5 * max(0, y - .45))], 9, .10, skip=[inset(top, .03)], y=.08)
    # the hilltop: a retaining wall with piers, a paved court, a colonnade along its edge
    p = top; n = len(p); deck(m, p, T, 'pave', k=.45)
    for i in range(n):
        a, b = p[i], p[(i + 1) % n]; l = math.hypot(b[0] - a[0], b[1] - a[1]); m.face([(*a, A - .12), (*b, A - .12), (*b, T), (*a, T)], 'honeybig', k=.34); q = max(1, round(l / .11))
        with m.at(*mix(a, b, .5), 0, math.atan2(b[1] - a[1], b[0] - a[0])):
            [m.box(-l / 2 + l * (j + .5) / q, -.008, A - .12, .032, .030, T - A + .11, 'honey', k=.25, taper=.95) for j in range(q)]; m.box(0, .012, T - .004, l + .01, .030, .030, 'lime', k=.3)
    for i in range(10): x = -.40 + i * .088; horned(m, x, .21, T, .20, .0135)
    m.box(-.004, .21, T + .199, .86, .046, .024, 'honeysmall', 'lime', k=.25); m.box(-.004, .345, T, .88, .03, .205, 'honey', k=.3); gable(m, -.004, .276, T + .222, .92, .20, .060)
    [opening(m, (-.44, .33), (.43, .33), t, T, .044, .10, lintel=None) for t in (.2, .5, .8)]
    m.box(.52, .34, T - .01, .17, .17, .34, 'honeybig', 'roofpale', k=.3, taper=.95); crown(m, .52, .34, T + .328, .16, .16, 'honey', .05, .026, .018); [m.box(.52 + q * .035, .256, T + .19, .022, .012, .045, DARK, k=.1) for q in (-1, 1)]; opening(m, (.44, .255), (.60, .255), .5, T, .040, .085, lintel='lime')
    archhouse(m, -.24, .58, T, .26, .15, .11, .05, 4, .6, 0); archhouse(m, .12, .62, T, .26, .15, .11, -.05, 7, .5, 0); hut(m, -.50, .52, T, .13, .17, .10, 'honey', .1, 3, 'roofpale'); hatches(m, -.004, .345, T, .88, .03, .13, (2,), 6, .022, .034); hatches(m, .52, .34, T, .165, .165, .20, (1, 2), 2, .022, .036); hatch(m, .52, .426, T, .04, .07, pi, 'lime'); [m.box(-.40 + i * .158, .365, T, .030, .014, .20, 'honeysmall', k=.2) for i in range(6)]; [hatches(m, x, .0 + y, T, .26, .15, .05, (2,), 3) for x, y in ((-.24, .581), (.12, .621))]
    for i, (x, y, l) in enumerate(((-.30, .165, None), (.06, .168, 'staff'), (-.52, .25, 'jar'))): man(m, x, y, T, i + 1, .066, i * 2, l)
    # the stair up to it
    for i in range(9): m.box(-.50, .145 - .020 * i, A - .13, .10, .021, T - A + .125 - i * .019, 'honeysmall', k=.15)
    # houses down the slope
    for i, (x, y, w, d, t, rf) in enumerate(((-.26, -.01, .20, .13, .06, .62), (.02, .00, .22, .13, -.04, .40), (.31, .00, .20, .13, -.10, 1), (.58, .03, .19, .13, -.22, .5), (-.18, -.25, .21, .13, .08, .45), (.10, -.27, .20, .13, .0, 1), (.38, -.23, .22, .13, -.12, .55), (-.76, .05, .19, .13, .35, .5), (-.78, .32, .17, .12, .5, 1), (.66, -.14, .15, .11, -.3, 1))): (archhall(m, x, y, G(x, y - .03) + .006, w, d + .015, .115, t, i + 11, .12, 'honey') if rf < .6 else archhouse(m, x, y, G(x, y - .03) + .006, w, d, .100 + .035 * rnd(i, 4), t, i + 11, min(rf, .97), .12, ['honey', 'honeysmall', 'honeybig'][i % 3]))
    for i, (x, y, c, t) in enumerate(((-.04, -.15, 'red', .1), (.24, -.15, 'blue', -.1), (-.40, -.33, 'ochre', .2))): awning(m, x, y, G(x, y) + .0, .11, .085, .07, c, t)
    # the rooms cut in the chalk
    for x0, x1, hs in ((-.74, -.40, ((-.085, .075, .105), (.075, .060, .085))), (-.40, -.02, ((-.115, .060, .085), (.045, .115, .128))), (-.02, .36, ((-.115, .062, .088), (.005, .062, .088), (.120, .062, .088)))):
        a, b = (x0, line(x0) - .052), (x1, line(x1) - .052); l = math.hypot(b[0] - a[0], b[1] - a[1]); z = .094
        with m.at(*mix(a, b, .5), z, math.atan2(b[1] - a[1], b[0] - a[0])):
            m.slab([(-l / 2 - .01, 0), (l / 2 + .01, 0), (l / 2, .158), (l * .2, .176), (-l * .15, .168), (-l / 2, .160)], [rarch(w, hh - w / 2, 7, .004, c) for c, w, hh in hs], .135, 'chalk', k=.4, back='#1f1611', jamb='honeysmall')
            for c, w, hh in hs: [m.box(c + q * (w / 2 + .008), -.006, .0, .013, .016, hh - w / 2 + .006, 'lime', k=.1) for q in (-1, 1)]; m.box(c, -.02, -.002, w * 1.3, .04, .008, 'pave', k=.2)
    # the wine press: a paved treading floor, little bins round it, two deep vats for the juice, and its vines
    px, py = -.30, -.72; pz = G(px, py) + .03
    with m.at(px, py, pz, .12):
        m.box(0, 0, -.05, .25, .21, .056, 'honeysmall', 'pave', k=.25); parapet(m, .25, .21, .004, 'honey', .016, .022); m.lathe(0, 0, .007, [(.085, 0), (0, .003)], 16, '#8a2747'); m.lathe(0, 0, .007, [(.012, 0), (.012, .05), (0, .05)], 6, 'timber', k=.1)
        for i in range(3): room(m, quad(-.165, -.065 + i * .066, .07, .062), -.03, .046, 'honeysmall', '#6b3350' if i != 1 else 'vine', None, .010, .014)
        for q in (-1, 1): m.lathe(.045 * q + .0, -.155, -.05, [(.046, 0), (.046, .045), (.034, .047), (.033, .025)], 12, 'honey', k=.15); m.lathe(.045 * q, -.155, -.026, [(.034, 0), (0, .002)], 12, 'wine', k=.1)
    for i, (dx, dy, t) in enumerate(((-.05, .02, 1), (.04, .04, 3), (.05, -.04, 5))): man(m, px + dx, py + dy, pz + .008, [0, 1, 3][i], .068, t)
    [jar(m, px + .15 + i * .030, py - .10 + .02 * (i % 2), G(px + .2, py - .1), .05, mat=['clay', 'claypale'][i % 2]) for i in range(4)]
    vines(m, .60, -.60, G(.60, -.60) + .002, .34, .17, 3, .28, 3, 5)
    # the caravan on the road below
    for i, (x, y, t) in enumerate(((.36, -.66, pi + .1), (.18, -.67, pi - .05), (.0, -.66, pi - .1))): critter(m, x, y, G(x, y), 'camel', t, .86, i, ['red', 'linen', 'blue'][i])
    for i, (x, y, l) in enumerate(((-.10, -.63, 'staff'), (-.52, -.56, 'jar'), (.10, -.14, None), (-.46, -.16, 'jar'), (.44, -.11, None))): man(m, x, y, G(x, y), i, .068, i * 1.3, l)
    for i, (x, y, h) in enumerate(((-.84, -.62, .20), (.90, -.32, .18))): (acacia if i == 0 else fruit)(m, x, y, G(x, y) - .005, h, *(() if i == 0 else ('fig',)), i)
    for i, (x, y, l, t) in enumerate(((-.06, .72, 'jar', 2.5), (.34, .62, None, 1), (.42, .52, 'staff', 3.5))): man(m, x, y, T, i + 2, .066, t, l)
    washing(m, (.34, .74), (.54, .66), T, .09, 4, 1); [jar(m, -.04 + .03 * i, .735, T, .05, mat=['clay', 'claypale'][i % 2]) for i in range(3)]; critter(m, .28, .72, T, 'donkey', 2.2, .85, 1, 'linen')
    for i, (x, y) in enumerate(((.88, .30), (.84, .62), (.44, 1.0), (.04, 1.04), (-.34, 1.0), (-.74, .72), (.92, .06))): shrub(m, x, y, G(x, y) - .006, .040 + .012 * (i % 3), ['olive', 'oak', 'fig'][i % 3], i)
    for i, (x, y, t) in enumerate(((.60, .87, 2.6), (.70, .80, 2.3))): x, y, z = stand(G, x, y, 0, .08, .93, 1.06, 1.09); critter(m, x, y, z - .003, 'goat', t, 1.0, i)
    return m, 1536

def desertfarm():
    """A farm in the desert hills: stone dams across a dry valley catch the winter floods and hold the soil in green steps, and lines of stones on the slopes lead the rain down to them"""
    m = Model('desertfarm'); m.smooth = 36
    ax = lambda y: .05 * sin(y * 3.2 + .6); hw = lambda y: .30 + .05 * sin(y * 4 + 1)
    fl = lambda y: .05 + .24 * step(-1.1, 1.1, y)
    def H(x, y): d = abs(x - ax(y)) - hw(y); return fl(y) + .34 * step(-.02, .62, d) * (.86 + .25 * noise3(x * 2, y * 2, 0, 2)) + .03 * fbm(x * 3, y * 3, 0, 5) * step(0, .2, d) - .03 * (d < 0)
    Y = [-.88, -.63, -.38, -.13, .12, .37, .61, .82]; plots = []
    for i in range(7): a, b = Y[i], Y[i + 1]; plots.append([(ax(a) - hw(a) - .03, a), (ax(a), a - .035), (ax(a) + hw(a) + .03, a), (ax((a + b) / 2) + hw((a + b) / 2) + .03, (a + b) / 2), (ax(b) + hw(b) + .03, b), (ax(b), b - .035), (ax(b) - hw(b) - .03, b), (ax((a + b) / 2) - hw((a + b) / 2) - .03, (a + b) / 2)])
    G = land(m, H, 1.0, 1.04, 'tellbare', 30, 34, [('chalk', lambda x, y, z: .16 * noise3(x * 4, y * 4, 0, 7) + (z - fl(y) - .24) * 1.1), ('earth', lambda x, y, z: .12 + noise3(x * 2.4, y * 2.4, 0, 3) - .15)], 4, .09, .33)
    crop = ['turf', 'barley', 'redearth', 'barley', 'redearth', 'turf', 'barley']; Z = []
    for i, P in enumerate(plots):
        z = fl((Y[i] + Y[i + 1]) / 2) + .030; Z.append(z); c = mid(P); m.prism(P, z - (.09 if i < 6 else .26), .09 if i < 6 else .26, 'terrace', 'turf' if crop[i] == 'turf' else 'earth', k=.3); lo = Z[i - 1] if i else .0
        for s in (-1, 1):  # the dam, two courses, with a gap in the middle where the flood spills over steps
            a, b = P[1], P[0 if s < 0 else 2]; A0, B0 = mix(a, b, .13), mix(a, b, 1.10); drywall(m, [(q[0], q[1] - .004) for q in (A0, mix(A0, B0, .33), mix(A0, B0, .66), B0)], .042, .022, lambda x, y, z=z: z, 'fieldbig', 'terrace', .3, drop=.11)
        for q in range(3): m.box(P[1][0], P[1][1] - .012 - q * .020, lo - .01 if i else .0, .070, .022, (z - lo + .008) * (1 - .30 * q) + .01, 'honeysmall', k=.15)
        w = 2 * hw(c[1]) - .05; d = Y[i + 1] - Y[i] - .075; t = math.atan2(ax(Y[i] + .2) - ax(Y[i]), 1) * 0
        if crop[i] == 'barley': crops(m, c[0], c[1] + .005, z, w, d, ['barley', 'rice', 'barley'][i // 2 % 3] if i != 3 else 'vine', 6, t, .034)
        elif i == 2: vines(m, c[0], c[1] + .005, z, w, d, 4, t, 3, 8)
        elif i == 4: [fruit(m, c[0] + w * (q / 3 - .5) * .84, c[1] + .05 * (q % 2 - .5), z, .18, 'fig', q, 5) for q in range(4)]; 
        else: [almond_light(m, c[0] + w * (q / 3 - .5) * .86, c[1] + .05 * (q % 2 - .5), z, .19 if i else .17, q + i) for q in range(4)]
    # lines of stones that lead the rain off the slopes, and the little heaps the slopes were cleared into
    for s, y0, y1, x1 in ((-1, -.02, -.34, .84), (-1, .30, .02, .88), (-1, .62, .34, .78), (1, -.24, -.56, .80), (1, .74, .48, .74)):
        P = smooth([(s * x1, y0 + .05), (s * .62, mix((0, y0), (0, y1), .45)[1]), (ax(y1) + s * (hw(y1) + .03), y1)], 5)
        channel(m, P, .030, G)
    for i in range(30):
        x, y = (-.52 - .085 * (i % 5) - .02 * (i // 5 % 2), -.52 + .20 * (i // 5)) if i < 25 else (.60 + .09 * (i - 25), .30); y += .03 * (i % 5)
        if math.hypot(x, y / 1.04) > .9: continue
        r = .020 + .008 * rnd(i, 2); m.lathe(x, y, G(x, y) - .006, [(r, 0), (r * .7, r * .7), (0, r * .95)], 6, 'limecrag' if i % 2 else 'fieldbig', k=.12)
    # the farmhouse on its shoulder of the hill
    hx, hy = .66, -.02; z = G(hx, hy) + .012
    with m.at(hx, hy, z, -.10):
        m.prism(quad(-.02, -.01, .42, .36), -.34, .344, 'fieldbig', 'court', k=.35); room(m, quad(.02, .09, .30, .13), 0, .12, 'mudpale', 'roof', 'field', .014, .020); q = quad(.02, .09, .30, .13); opening(m, q[0], q[1], .3, .004, .042, .075); opening(m, q[0], q[1], .62, .055, .024, .03); opening(m, q[0], q[1], .84, .055, .024, .03); roofs(m, .08, .09, .10, 0, 2, .045); hatches(m, .02, .09, 0, .30, .13, .055, (1, 2), 2, .024, .03); hatches(m, .12, -.07, 0, .11, .15, .05, (1,), 2, .022, .028); hatches(m, -.155, .09, 0, .088, .098, .12, (2, 3), 1, .022, .03); m.box(-.06, .09, .10, .10, .09, .004, 'figs', k=.2)
        room(m, quad(.12, -.07, .11, .15), 0, .095, 'mudwash', 'roof', 'field', .014, .018); opening(m, (.065, .005), (.065, -.145), .5, .004, .036, .065); m.box(-.155, .09, 0, .09, .10, .20, 'field', 'roof', k=.3, taper=.95); opening(m, (-.20, .042), (-.11, .042), .5, .12, .022, .030)
        with m.at(-.155, .09, 0): parapet(m, .085, .095, .199, 'field', .012, .018)
        drywall(m, [(.055, -.165), (-.06, -.165)], .020, .050, .004, 'field', k=.2); drywall(m, [(-.12, -.165), (-.205, -.165), (-.205, .03)], .020, .050, .004, 'field', k=.2); awning(m, -.05, -.02, .004, .14, .09, .085, 'red'); [jar(m, -.01 + i * .032, .012, .004, .05, mat=['clay', 'claypale'][i % 2]) for i in range(3)]
        man(m, -.06, -.09, .004, 1, .085, .4); man(m, .02, -.11, .004, 2, .085, 2, 'jar'); critter(m, -.14, -.10, .004, 'donkey', 1.2, 1.0, 1, 'linen')
    # the cistern, filled by its own channel
    cx, cy = -.56, -.66; cz = G(cx, cy) + .004; cistern(m, cx, cy, cz - .012, .098, .6, 5); ch = smooth([(-.90, -.44), (-.78, -.53), (-.665, -.60)], 4); channel(m, ch, .034, G, 'pool', 'honeysmall', .018, .024, .012)
    man(m, cx + .15, cy + .03, G(cx + .15, cy + .03), 0, .088, 1.6, 'jar'); critter(m, cx - .06, cy - .15, G(cx - .06, cy - .15), 'goat', 1.1, 1.2, 1); critter(m, cx + .05, cy - .16, G(cx + .05, cy - .16), 'sheep', 1.9, 1.2, 1)
    c = mid(plots[1]); [man(m, ax(y) + x, y, Z[i] + .006, k, .088, t, l) for x, y, i, k, t, l in ((.10, -.285, 2, 3, 1, None), (-.14, -.53, 1, 4, 2, 'staff'), (.0, .215, 4, 0, .5, 'jar'), (-.2, .02, 3, 1, 2.6, None))]; fruit(m, .48, -.74, G(.48, -.74), .20, 'olive', 3); fruit(m, .88, .20, G(.88, .20), .18, 'fig', 2)
    for i, (x, y, t) in enumerate(((-.66, .74, 2.6), (-.56, .80, 2.9), (-.74, .66, 2.2), (-.60, .68, .4), (.60, .84, 1.1), (.70, .78, .7))): x, y, z = stand(G, x, y, far=.93); critter(m, x, y, z - .003, 'goat' if i % 3 else 'sheep', t, 1.0, i)
    man(m, *stand(G, -.46, .78, far=.94), 3, .088, 1.8, 'staff'); washing(m, (.82, .05), (.84, -.16), min(G(.82, .05), G(.84, -.16)) - .004, .10, 4, 1)
    for i, (x, y) in enumerate(((.90, -.30), (.86, -.50), (-.90, .10), (-.84, .44), (-.40, .95), (.52, .94), (.84, .56), (-.92, -.22), (-.74, -.64), (.70, -.66))): shrub(m, x, y, G(x, y) - .005, .038 + .012 * (i % 3), ['olive', 'oak', 'olive'][i % 3], i)
    return m, 1024
def almond_light(m, x, y, z, h, seed=0):
    """an almond in flower, with fewer faces"""
    m.tube([(x, y, z - .01), (x + h * .02, y, z + h * .36)], h * .04, '#4a332a', 4, r1=h * .028)
    for i in range(6): t = i * 2.4 + seed; q = h * (.23 if i else 0); X, Y, Zz = x + cos(t) * q, y + sin(t) * q, z + h * (.50 + .22 * (i == 0) + .12 * rnd(i, seed)); m.tube([(x + h * .02, y, z + h * .32), (X, Y, Zz + h * .04)], h * .014, '#4a332a', 3, r1=h * .007); puff(m, X, Y, Zz, h * (.165 + .04 * rnd(i, seed + 2)), 'almond', seed + i, .85)
