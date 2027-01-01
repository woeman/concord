"""Palmyra itself: the Great Colonnade, the temple of Bel, the tower tombs and the spring of Efqa. Four models that stand side by side as one city.
One board cell is the common measure: a street column is 1.53 cells tall, a grown person half a cell, whatever the model (see CELL).
Mouldings, capitals, shop fronts and windows are painted on surfaces made here (names begin with 'hero'), so the triangles go on outline and life.
Liberties: the temple of Bel is turned a quarter so that its famous side door faces the player; the south portico of the street has no roof, so its columns show."""
from stone import *
from mathutils import Matrix
from PIL import ImageDraw, ImageFilter
CELL = dict(colonnade=1 / 10.2, bel=1 / 5.8, tombs=1 / 3.5, oasis=1 / 5.4)

# ---------------------------------------------------------------- surfaces
def _rgb(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
def _mul(h, f): return tuple(int(max(0, min(255, c * f))) for c in _rgb(h))
def _carved(w, h, draw, seed, amount=.16):
    """draw at twice the size, shrink, and weather it a little"""
    im = Image.new('RGB', (w * 2, h * 2)); draw(ImageDraw.Draw(im), w * 2, h * 2); im = im.resize((w, h), Image.LANCZOS); a = np.asarray(im, 'f'); r = np.random.default_rng(seed); g = np.zeros((h, w), 'f')
    for q, f in ((8, .4), (24, .3), (96, .3)): n = r.random((q * h // w + 1, q)); n = np.concatenate([n, n[:, :1]], 1); g += f * (np.asarray(Image.fromarray((n * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f') / 255 - .5)
    return Image.fromarray((a * (1 + g[..., None] * amount * 2)).clip(0, 255).astype('uint8'))
def _t_ent(base, ground, hi):
    """a whole entablature, bottom to top: three fasciae with bead lines, vine frieze, dentils, egg and dart, palmette gutter"""
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_rgb(base)); Y = lambda v: (1 - v) * H
        D.rectangle([0, Y(1), W, Y(.84)], fill=_mul(hi, 1.0)); n = 16
        for i in range(n): x = (i + .5) * W / n; q = W / n; D.ellipse([x - q * .34, Y(.985), x + q * .34, Y(.86)], fill=_mul(base, .93)); D.polygon([(x, Y(.99)), (x - q * .16, Y(.87)), (x + q * .16, Y(.87))], fill=_rgb(hi))
        D.rectangle([0, Y(.84), W, Y(.825)], fill=_mul(ground, .62)); n = 26; D.rectangle([0, Y(.825), W, Y(.75)], fill=_mul(ground, .8))
        for i in range(n): x = (i + .5) * W / n; q = W / n; D.ellipse([x - q * .38, Y(.825), x + q * .38, Y(.755)], fill=_mul(hi, 1.02))
        D.rectangle([0, Y(.75), W, Y(.66)], fill=_mul(ground, .5)); n = 22
        for i in range(n): x = i * W / n; D.rectangle([x, Y(.745), x + W / n * .62, Y(.665)], fill=_mul(hi, .98))
        D.rectangle([0, Y(.66), W, Y(.36)], fill=_mul(ground, .86)); n = 5; q = W / n; lw = int(H * .018)
        pts = [(x, Y(.51 + .085 * sin(x / W * n * pi * 2 / 2 * 2))) for x in range(0, W + 8, 8)]; D.line(pts, fill=_rgb(hi), width=lw)
        for i in range(n * 2):
            x = (i + .5) * q / 2; s = 1 if i % 2 else -1; y = Y(.51 + s * .012); R = H * .095
            D.ellipse([x - R, y - R, x + R, y + R], outline=_rgb(hi), width=lw); D.ellipse([x - R * .5, y - R * .5, x + R * .5, y + R * .5], fill=_rgb(hi)); D.ellipse([x - R * .2, y - R * .2, x + R * .2, y + R * .2], fill=_mul(ground, .7))
            for k in range(3): a = k * 2.1 + i; D.ellipse([x + cos(a) * R * 1.25 - R * .25, y + sin(a) * R * 1.1 - R * .2, x + cos(a) * R * 1.25 + R * .25, y + sin(a) * R * 1.1 + R * .2], fill=_mul(hi, .96))
        D.rectangle([0, Y(.37), W, Y(.345)], fill=_rgb(hi)); D.rectangle([0, Y(.345), W, Y(.33)], fill=_mul(ground, .6))
        for v, f in ((.33, 1.05), (.21, .99), (.10, .93)): D.rectangle([0, Y(v), W, Y(v - .12)], fill=_mul(base, f))
        for v in (.215, .105):
            D.rectangle([0, Y(v), W, Y(v - .012)], fill=_mul(ground, .62)); n = 44
            for i in range(n): x = (i + .5) * W / n; D.ellipse([x - W / n * .36, Y(v + .022), x + W / n * .36, Y(v)], fill=_rgb(hi))
    return lambda: _carved(1024, 512, d, 301)
def _t_cap(base, dark, hi, seed):
    """two rows of curling acanthus under volutes; four leaves to the repeat"""
    def leaf(D, x, y0, y1, w, H):
        n = 7; h = y0 - y1
        for s in (-1, 1): D.polygon([(x, y0)] + [(x + s * w * (.5 + .5 * sin(pi * min(1, (k / n) * .85 + .2))) * (1 if k % 2 else .78), y0 - h * k / n * .92) for k in range(n + 1)] + [(x, y1)], fill=_mul(base, 1.0 if s < 0 else .9))
        D.line([(x, y0), (x, y1 + h * .1)], fill=_mul(dark, .9), width=int(w * .12)); D.ellipse([x - w * .62, y1 - h * .04, x + w * .62, y1 + h * .2], fill=_rgb(hi))
        for s in (-1, 1): [D.line([(x, y0 - h * q), (x + s * w * .7, y0 - h * (q + .16))], fill=_mul(dark, 1.15), width=int(w * .07)) for q in (.15, .36, .57)]
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_mul(dark, .62)); q = W / 4
        for i in range(5): x = i * q; leaf(D, x, H * .8, H * .24, q * .40, H)
        for i in range(4): leaf(D, (i + .5) * q, H, H * .56, q * .46, H)
        D.rectangle([0, 0, W, H * .1], fill=_rgb(hi))
        for i in range(5):
            for s in (-.24, .24): x = (i + s) * q; R = q * .17; D.ellipse([x - R, H * .07, x + R, H * .07 + 2 * R], fill=_rgb(hi)); D.ellipse([x - R * .6, H * .07 + R * .4, x + R * .6, H * .07 + R * 1.6], fill=_mul(dark, .9)); D.ellipse([x - R * .3, H * .07 + R * .7, x + R * .3, H * .07 + R * 1.3], fill=_rgb(hi))
    return lambda: _carved(512, 512, d, seed)
def _t_shaft(base, flutes, seed, joints=3, f0=.74):
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_rgb(base)); r = np.random.default_rng(seed)
        for j in range(joints): D.rectangle([0, H * j / joints, W, H * (j + 1) / joints], fill=_mul(base, .95 + .1 * r.random()))
        for i in range(flutes): x = i * W / flutes; q = W / flutes; D.rectangle([x + q * .2, 0, x + q * .78, H], fill=_mul(base, f0 + .1)); D.rectangle([x + q * .2, 0, x + q * .42, H], fill=_mul(base, f0 - .12)); D.rectangle([x, 0, x + q * .14, H], fill=_mul(base, 1.1))
        for j in range(joints): D.rectangle([0, H * j / joints, W, H * j / joints + H * .006], fill=_mul(base, .68))
    return lambda: _carved(512, 512, d, seed, .13)
def _t_wall(base, joint, trim, seed, rows=9, blocks=True, floors=1, door=True):
    """four bays of a house front: coursed stone or plaster, deep little windows with lintels and sills, a door in one bay"""
    def d(D, W, H):
        r = np.random.default_rng(seed); D.rectangle([0, 0, W, H], fill=_rgb(base)); c = H / rows
        for j in range(rows):
            n = 12 if blocks else 1; o = (j % 2) * .5
            for i in range(-1, n + 1): x = (i + o) * W / n; D.rectangle([x, j * c, x + W / n, (j + 1) * c], fill=_mul(base, .88 + .2 * np.random.default_rng(seed * 99 + j * 20 + i % n).random() if blocks else .97 + .05 * r.random())); D.rectangle([x, j * c, x + W * .0016, (j + 1) * c], fill=_rgb(joint)) if blocks else None
            if blocks: D.rectangle([0, j * c, W, j * c + H * .009], fill=_rgb(joint))
        D.rectangle([0, H * .88, W, H], fill=_mul(base, .76)); D.rectangle([0, 0, W, H * .07], fill=_rgb(trim)); D.rectangle([0, H * .07, W, H * .09], fill=_mul(joint, .7)); b = W / 4
        def hole(x, y0, y1, w, wood):
            D.rectangle([x - w * .8, y0 - H * .05, x + w * .8, y0], fill=_rgb(trim)); D.rectangle([x - w * .64, y0, x + w * .64, y1], fill=_mul(trim, .92)); D.rectangle([x - w * .5, y0, x + w * .5, y1], fill=_rgb('#2c1c17'))
            if wood: D.rectangle([x - w * .5, y0 + (y1 - y0) * .1, x + w * .5, y1], fill=_rgb(wood)); D.rectangle([x - w * .03, y0, x + w * .03, y1], fill=_rgb('#2c1c17')); [D.rectangle([x - w * .5, y0 + (y1 - y0) * q, x + w * .5, y0 + (y1 - y0) * (q + .05)], fill=_mul(wood, .7)) for q in (.1, .5)]
            if y1 < H * .86: D.rectangle([x - w * .78, y1, x + w * .78, y1 + H * .035], fill=_rgb(trim)); D.rectangle([x - w * .6, y1 + H * .035, x + w * .6, y1 + H * .1], fill=_mul(base, .84))
        for f in range(floors):
            t, u = f / floors * H, H / floors
            for i in range(4):
                x = (i + .5) * b; k = r.random()
                if f == floors - 1 and i == 1 and door: hole(x, t + u * .42, H, b * .40, ('#7c4a2e', '#2f6f78')[seed % 2])
                elif k > .22: hole(x, t + u * .30, t + u * (.58 if k < .7 else .50), b * (.2 if k < .7 else .15), '#85502f' if k > .84 else None)
    return lambda: _carved(1024, 384 if floors == 1 else 640, d, seed, .2)
def _t_arcade(base, trim, dark, seed, back='#5a3a2b', n=4, arched=False, glow=None):
    """a little portico seen from across a court: pale columns against its shade"""
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_rgb(dark)); D.rectangle([0, H * .34, W, H], fill=_rgb(back)); D.rectangle([0, H * .9, W, H], fill=_mul(trim, .8)); q = W / n
        for i in range(n):
            x = (i + .5) * q; D.rectangle([x - q * .17, H * .48, x + q * .17, H * .92], fill=_rgb(glow or dark))
            if arched: D.pieslice([x - q * .4, H * .12, x + q * .4, H * .6], 180, 360, fill=_rgb(dark))
        D.rectangle([0, 0, W, H * .18], fill=_rgb(trim)); D.rectangle([0, H * .15, W, H * .18], fill=_mul(trim, .72))
        for i in range(n + 1): x = i * q; w = q * (.13 if not arched else .17); D.rectangle([x - w, H * .2, x + w, H], fill=_mul(trim, .98)); D.rectangle([x + w * .35, H * .2, x + w, H], fill=_mul(trim, .8)); D.rectangle([x - w * 1.6, H * .18, x + w * 1.6, H * .25], fill=_mul(trim, 1.06)); D.rectangle([x - w * 1.4, H * .93, x + w * 1.4, H], fill=_rgb(trim))
    return lambda: _carved(512, 256, d, seed, .14)
def _t_shops(seed):
    """shop fronts: wide openings with shelves of goods in silk colours, a counter, a fringe of awning"""
    def d(D, W, H):
        r = np.random.default_rng(seed); D.rectangle([0, 0, W, H], fill=_rgb('#e0b273')); n = 5; q = W / n
        for i in range(n):
            x = i * q; D.rectangle([x + q * .1, H * .26, x + q * .9, H], fill=_rgb('#3a241b')); D.rectangle([x + q * .06, H * .2, x + q * .94, H * .27], fill=_rgb('#f3d8a4'))
            for s in range(3):
                y = H * (.44 + .17 * s); D.rectangle([x + q * .12, y, x + q * .88, y + H * .025], fill=_rgb('#8a5a35')); k = 7
                for g in range(k): a = x + q * (.13 + .75 * g / k); D.rectangle([a, y - H * (.05 + .07 * r.random()), a + q * .09, y], fill=_rgb((SILK + ['#c96f35', '#f0e2c4'])[int(r.random() * 8)]))
            D.rectangle([x + q * .1, H * .86, x + q * .62, H], fill=_rgb('#9c6a42'))
    return lambda: _carved(768, 384, d, seed, .12)
def _t_door(base, line, stud, seed):
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_mul(base, .7))
        for s in (0, 1):
            a = s * W / 2; D.rectangle([a + W * .02, H * .01, a + W * .48, H], fill=_rgb(base))
            for j in range(4):
                y = H * (.03 + .24 * j); D.rectangle([a + W * .07, y, a + W * .43, y + H * .2], outline=_rgb(line), width=int(W * .022), fill=_mul(base, .84)); c = (a + W * .25, y + H * .1); R = W * .075; D.ellipse([c[0] - R, c[1] - R, c[0] + R, c[1] + R], fill=_rgb(line)); D.ellipse([c[0] - R * .5, c[1] - R * .5, c[0] + R * .5, c[1] + R * .5], fill=_mul(base, .7))
                for p in range(4): X = a + W * (.05 + .133 * p); D.ellipse([X - W * .014, y - H * .024, X + W * .014, y - H * .008], fill=_rgb(stud))
    return lambda: _carved(256, 512, d, seed, .14)
def _t_coffer(base, line, blue, red, seed):
    def d(D, W, H):
        n = 4; q = W / n; D.rectangle([0, 0, W, H], fill=_rgb(base))
        for j in range(n):
            for i in range(n):
                x, y = i * q, j * q; D.rectangle([x + q * .09, y + q * .09, x + q * .91, y + q * .91], fill=_rgb(line)); D.rectangle([x + q * .15, y + q * .15, x + q * .85, y + q * .85], fill=_rgb(blue if (i + j) % 2 else red)); tx._star(D, x + q / 2, y + q / 2, q * .29, 8, .5, _rgb(line)); D.ellipse([x + q * .42, y + q * .42, x + q * .58, y + q * .58], fill=_rgb(red))
    return lambda: _carved(512, 512, d, seed, .12)
def _t_pave(base, band, seed, star='#a9543a'):
    """a laid court: big slabs with darker guide bands"""
    def d(D, W, H):
        r = np.random.default_rng(seed); n = 8; q = W / n
        for j in range(n):
            for i in range(n): D.rectangle([i * q, j * q, i * q + q, j * q + q], fill=_mul(base, .9 + .16 * r.random())); D.rectangle([i * q, j * q, i * q + q, j * q + q * .045], fill=_mul(base, .7)); D.rectangle([i * q, j * q, i * q + q * .045, j * q + q], fill=_mul(base, .72))
        D.rectangle([0, 0, W, q * .5], fill=_rgb(band)); D.rectangle([0, 0, q * .5, H], fill=_rgb(band)); D.rectangle([0, 0, q * .5, q * .5], fill=_mul(star, 1))
    return lambda: _carved(512, 512, d, seed, .2)
def _t_loculi(seed):
    """the long wall of a tomb: niches closed by carved portrait slabs, as rows of small busts"""
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_rgb('#d9ac6e')); nx, ny = 6, 4; q, p = W / nx, H / ny
        for j in range(ny):
            for i in range(nx): x, y = i * q, j * p; D.rectangle([x + q * .1, y + p * .1, x + q * .9, y + p * .9], fill=_rgb('#8b3a2c' if (i + j) % 2 else '#35606c')); c = x + q / 2; D.pieslice([c - q * .32, y + p * .48, c + q * .32, y + p * 1.3], 180, 360, fill=_rgb('#f2dcb2')); D.ellipse([c - q * .13, y + p * .2, c + q * .13, y + p * .54], fill=_rgb('#f6e4c0')); D.rectangle([x, y + p * .9, x + q, y + p], fill=_rgb('#f0cf97'))
    return lambda: _carved(512, 512, d, seed, .1)
_HERO = {
    'heroEnt': _t_ent('#ebc284', '#b07c42', '#fbe2b2'), 'heroCap': _t_cap('#f0cb8e', '#9a6836', '#fde8bd', 302), 'heroGilt': _t_cap('#f4bd3e', '#9c5f16', '#ffe890', 303),
    'heroShaft': _t_shaft('#f2cd92', 0, 304), 'heroFlute': _t_shaft('#f3d29b', 20, 305, 4), 'heroPink': _t_shaft('#d18c78', 0, 306, 1),
    'heroW1': _t_wall('#e4b878', '#a8763f', '#f7dcaa', 311), 'heroW2': _t_wall('#f0d6a8', '#c9a46c', '#fbeccb', 312, blocks=False), 'heroW3': _t_wall('#dca06f', '#a86c44', '#f3d1a0', 313, blocks=False), 'heroW4': _t_wall('#dcae6c', '#9c6c3a', '#f4d8a4', 314, 14, floors=2),
    'heroCourt': _t_arcade('#e4b878', '#f8dfae', '#2e1c16', 321), 'heroArches': _t_arcade('#e0b06e', '#efc78a', '#2e1c16', 322, '#3a241b', 4, True), 'heroShops': _t_shops(323), 'heroGold': _t_door('#d99a2c', '#ffe08a', '#fff2b8', 326), 'heroBronze': _t_door('#8a5a26', '#f0b84a', '#ffe08a', 324), 'heroCedar': _t_door('#7d4629', '#b9793f', '#f0c05a', 325),
    'heroCoffer': _t_coffer('#f0d29a', '#f8cf63', '#24607a', '#a5352a', 331), 'heroPave': _t_pave('#ecd2a4', '#cf9a68', 332), 'heroLoculi': _t_loculi(333), 'heroRoof': lambda: tx.plaster(512, '#e2bb86', 334, .3, 260), 'heroRoof2': lambda: tx.plaster(512, '#d3a06e', 335, .34, 260),
    'heroDress': lambda: tx.plaster(512, '#f3d6a3', 342, .17, 60), 'heroSeat': lambda: tx.ashlar(512, '#f0d6a6', '#b98d5b', 4, .14, 336), 'heroGarden': lambda: tx.leaves(512, '#55833a', '#9dba55', '#33592a', 337), 'heroEarth': lambda: tx.plaster(512, '#a8694a', 338, .46), 'heroWet': lambda: tx.plaster(512, '#6d4431', 339, .4), 'heroWater': lambda: tx.water(512, '#0f8f95', '#8ff0df', 340), 'heroDeep': lambda: tx.water(512, '#08606e', '#2fb0ac', 341),
}
def _ready():
    for k, f in _HERO.items():
        p = os.path.join(TEX, k + '.png')
        if not os.path.exists(p): os.makedirs(TEX, exist_ok=True); q = p + f'.{os.getpid()}.png'; f().save(q); os.replace(q, p)
    _closebake()

# ---------------------------------------------------------------- a tighter unwrap
# The kit leaves wide gaps between the thousands of small islands these models have, so most of the picture was black. The
# same bake runs with the islands packed shoulder to shoulder, and with more paint for carved and far less for plain, hidden or north-facing stone.
_FINE = {'heroEnt': 1.45, 'heroCap': 1.4, 'heroGilt': 1.35, 'heroTemenos': 1.25, 'heroRelief': 1.5, 'heroLoculi': 1.4, 'heroGold': 1.5, 'heroBronze': 1.4, 'heroCedar': 1.3, 'heroW1': 1.25, 'heroW2': 1.25, 'heroW3': 1.25, 'heroW4': 1.25, 'heroCourt': 1.2, 'heroArches': 1.3, 'heroShops': 1.2, 'frieze': 1.3, 'silkred': 1.3, 'silkblue': 1.3, 'silkgold': 1.3, 'silkpurple': 1.3, 'heroWater': 1.2,
    'packed': .6, 'rosesand': .6, 'heroEarth': .7, 'sandfloor': .75, 'rock': .8, 'timber': .7, 'timberpale': .7, 'bronze': .9, 'heroRoof': .85, 'heroWet': .6, 'palmdark': .8, 'frond': .85, 'paving': .9}
def _weigh(me):
    """scale every island by what is painted on it and by how well it is seen"""
    uv = me.uv_layers['bake'].data; co = np.empty(len(uv) * 2, 'f'); uv.foreach_get('uv', co); co = co.reshape(-1, 2); up = list(range(len(me.polygons)))
    def find(a):
        while up[a] != a: up[a] = up[up[a]]; a = up[a]
        return a
    seen = {}; names = [m.name for m in me.materials]; vi = np.empty(len(me.loops), 'i'); me.loops.foreach_get('vertex_index', vi)
    for p in me.polygons:
        for l in p.loop_indices:
            k = (int(vi[l]), round(float(co[l, 0]), 4), round(float(co[l, 1]), 4)); q = seen.setdefault(k, p.index); a, b = find(q), find(p.index)
            if a != b: up[b] = a
    W, loops = {}, {}
    for p in me.polygons:
        n = names[p.material_index].split('.')[0]; w = _FINE.get(n, .72 if n.startswith('#') else 1.0) * (.62 if p.normal.y > .55 else 1); r = find(p.index); W[r] = max(W.get(r, 0), w); loops.setdefault(r, []).extend(p.loop_indices)
    for r, L in loops.items(): c = co[L].mean(0); co[L] = c + (co[L] - c) * W[r]
    uv.foreach_set('uv', co.ravel())
def _closebake():
    import inspect, kit
    if hasattr(kit, '_plainbake'): return
    src = inspect.getsource(kit.bake); a = "bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0025, rotate=True); bpy.ops.object.mode_set(mode='OBJECT')"; b = 'island_margin=.0025'
    if a not in src or b not in src: return print('hero: the kit has changed, so the plain unwrap is used')
    kit._tight = True; kit._weigh = _weigh; kit._plainbake = kit.bake; space = vars(kit)
    src = src.replace(b, 'island_margin=0').replace(a, "bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT'); _weigh(ob.data); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=2.4 / size, margin_method='FRACTION', rotate=True, shape_method='AABB'); bpy.ops.object.mode_set(mode='OBJECT')").replace('def bake(', 'def _herobake('); exec(src, space)
    kit.bake = lambda s, out, *a, **k: kit._herobake(s, out, *a, **{**k, 'quality': 86}) if s.name in CELL or kit._tight else kit._plainbake(s, out, *a, **k)

# ---------------------------------------------------------------- shared pieces
def _quad(m, a, b, c, d, mat, u0=0, u1=1, v0=0, v1=1): m.face([a, b, c, d], mat, uv=[(u0, v0), (u1, v0), (u1, v1), (u0, v1)])
def _mould(m, path, prof, k, closed=False, caps=True, capmat='heroDress'):
    """run a moulding along a path, mitred at the bends. prof: [(out, height, v, surface of the strip up to the next point)], out is to the RIGHT of the way the path runs (outside, for an anticlockwise loop)"""
    n = len(path); D = []; segs = n if closed else n - 1
    for i in range(segs): (a, b), (c, d) = path[i], path[(i + 1) % n]; L = math.hypot(c - a, d - b); D.append(((c - a) / L, (d - b) / L, L))
    R = []
    for i in range(n):
        p = D[i - 1] if (i > 0 or closed) else D[0]; q = D[i % segs] if (i < n - 1 or closed) else D[-1]; x, y = p[1] + q[1], -p[0] - q[0]; l = math.hypot(x, y); x, y = x / l, y / l; g = 1 / max(.3, x * q[1] - y * q[0]); R.append([(path[i][0] + x * g * o[0], path[i][1] + y * g * o[0], o[1]) for o in prof])
    s = 0
    for i in range(segs):
        A, B = R[i], R[(i + 1) % n]; e = s + D[i][2] / k
        for j in range(len(prof) - 1):
            mat = prof[j][3]
            if mat is None: continue
            v0, v1 = prof[j][2], prof[j + 1][2]
            if v0 is None or v1 is None: m.face([A[j], B[j], B[j + 1], A[j + 1]], mat, k=k)
            else: _quad(m, A[j], B[j], B[j + 1], A[j + 1], mat, s, e, v0, v1)
        s = e
    if caps and not closed: m.face(R[0], capmat, k=k); m.face(R[-1][::-1], capmat, k=k)
def _entab(m, path, z, h, t, closed=False, top='heroDress', two=True, mat='heroEnt'):
    """carved entablature. two: both faces are worked, as over a free-standing row"""
    p = [(t, z, 0, mat), (t, z + h * .66, .66, mat), (t * 1.34, z + h * .76, .76, mat), (t * 1.95, z + h * .85, .85, mat), (t * 1.95, z + h, 1, top)]
    _mould(m, path, p + ([(-t * 1.5, z + h, None, mat), (-t * 1.5, z + h * .84, .84, mat), (-t, z + h * .68, .68, mat), (-t, z, 0, None)] if two else [(-t, z + h, None, top)]), h * 2, closed)
def _loft(m, rings, mats, uv=None, k=.3, cap=None):
    """join outlines [(x, y, z)...] of equal count, each anticlockwise from above. uv: {step: (repeat width or None for whole walls, v0, v1)}"""
    for s, (A, B) in enumerate(zip(rings, rings[1:])):
        n = len(A)
        if mats[s] is None: continue
        for i in range(n):
            j = (i + 1) % n; f = [A[i], A[j], B[j], B[i]]; w = uv and uv.get(s)
            if w: L = math.hypot(A[j][0] - A[i][0], A[j][1] - A[i][1]); r = max(1, round(L / w[0] * w[3])) / w[3]; u = (rnd(i * 7 + s, L * 99) * w[3] // 1) / w[3]; _quad(m, *f, mats[s], u, u + r, w[1], w[2])
            else: m.face(f, mats[s], k=k)
    if cap: m.face(rings[-1], cap, k=k)
def _rect(w, d, z, x=0, y=0): return [(x - w / 2, y - d / 2, z), (x + w / 2, y - d / 2, z), (x + w / 2, y + d / 2, z), (x - w / 2, y + d / 2, z)]
def _spin(m, x, y, strips, seg, a0=0):
    """turned stone with the surface fitted to each strip: (r0, z0, r1, z1, surface, v0, v1, times round)"""
    C = [(cos(a0 + 2 * pi * i / seg), sin(a0 + 2 * pi * i / seg)) for i in range(seg + 1)]
    for r0, z0, r1, z1, mat, v0, v1, n in strips:
        for i in range(seg):
            (a, b), (c, d) = C[i], C[i + 1]; u, w = i / seg * n, (i + 1) / seg * n; m.face([(x + a * r0, y + b * r0, z0), (x + c * r0, y + d * r0, z0), (x + c * r1, y + d * r1, z1), (x + a * r1, y + b * r1, z1)], mat, uv=[(u, v0), (w, v0), (w, v1), (u, v1)])
def _col(m, x, y, z, h, r, shaft='heroShaft', cap='heroCap', seg=8, fine=False, con=None, statue=True, base=True, turn=0):
    """a Palmyrene column: moulded base, smooth shaft, leafy capital. con: angle the statue bracket faces"""
    t = r * 2.5; b = r * .95 if base else 0; u = z + h - t; S = []
    if base: S = [(r * 1.55, z, r * 1.04, z + b, 'heroDress', .2, .45, 1)]
    if fine and base: S = [(r * 1.5, z, r * 1.5, z + b * .35, 'heroDress', .2, .3, 1), (r * 1.5, z + b * .35, r * 1.15, z + b * .55, 'heroDress', .3, .4, 1), (r * 1.15, z + b * .55, r * 1.28, z + b * .78, 'heroDress', .4, .5, 1), (r * 1.28, z + b * .78, r, z + b, 'heroDress', .5, .55, 1)]
    S.append((r, z + b, r * .86, u, shaft, 0, 1, 1))
    if fine: S += [(r * .86, u, r * 1.16, u + t * .42, cap, 0, .45, 2), (r * 1.06, u + t * .42, r * 1.3, u + t * .78, cap, .45, .8, 2), (r * 1.3, u + t * .78, r * 1.5, u + t * .9, cap, .8, .95, 2)]
    else: S += [(r * .88, u, r * 1.12, u + t * .5, cap, 0, .5, 2), (r * 1.12, u + t * .5, r * 1.45, u + t * .88, cap, .5, .95, 2)]
    _spin(m, x, y, S, seg, turn + pi / seg); m.box(x, y, z + h - t * .13, r * 2.75, r * 2.75, t * .13, 'gilt' if cap == 'heroGilt' else 'heroDress', k=.2, turn=turn)
    if con is not None:
        with m.at(x, y, z + h * .56, con + pi / 2):
            m.box(0, -r * 1.5, 0, r * 1.5, r * 1.7, r * .7, 'heroDress', k=.2)
            if statue: m.lathe(0, -r * 1.65, r * .7, [(r * .62, 0), (r * .46, r * 1.1), (r * .62, r * 2.1), (r * .2, r * 2.5)], 5, 'bronze', k=.1); m.lathe(0, -r * 1.65, r * 3.1, [(r * .2, 0), (r * .32, r * .35), (0, r * .8)], 5, 'bronze', k=.1)
def _row(m, a, b, z, n, h, r, ent=None, con=None, skip=(), **kw):
    for i in range(n):
        if i in skip: continue
        t = i / (n - 1); _col(m, a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z, h, r, con=con, turn=math.atan2(b[1] - a[1], b[0] - a[0]), **kw)
    if ent: L = math.hypot(b[0] - a[0], b[1] - a[1]); q = ((b[0] - a[0]) / L * r * 1.3, (b[1] - a[1]) / L * r * 1.3); _entab(m, [(a[0] - q[0], a[1] - q[1]), (b[0] + q[0], b[1] + q[1])], z + h, ent, r * 1.05)
def _home(m, x, y, z, w, d, h, turn=0, seed=0, court=True, bay=.042):
    """a courtyard house of the town: parapet, sunk flat roof, a little colonnaded court with a tree or a pool, an upper room"""
    W = ('heroW1', 'heroW2', 'heroW1', 'heroW3', 'heroW1')[int(rnd(seed, 1) * 5)]; R = ('heroRoof', 'heroRoof2', 'heroRoof')[int(rnd(seed, 2) * 3)]; p = .006; g = .008; court = court and min(w, d) > .085
    with m.at(x, y, z, turn):
        O, I = _rect(w, d, 0), _rect(w - 2 * p, d - 2 * p, h); at = lambda ring, q: [(a, b, q) for a, b, _ in ring]; rings = [O, at(O, h), I, at(I, h - g)]; mats = [W, 'heroDress', 'goldworn']; uv = {0: (bay * 4, 0, 1, 4)}; cx, cy = (rnd(seed, 3) - .5) * w * .1, d * (rnd(seed, 4) - .62) * .12
        if court: cw, cd = w * (.46 + .12 * rnd(seed, 5)), d * (.45 + .1 * rnd(seed, 6)); C = _rect(cw, cd, h - g, cx, cy); rings += [C, at(C, .006)]; mats += [R, 'heroCourt']; uv[4] = (.06, 1, 0, 4)
        _loft(m, rings, mats, uv, k=.26, cap=('paving' if rnd(seed, 7) > .3 else 'heroGarden') if court else R)
        if court:
            q = rnd(seed, 8)
            if q > .62: m.bush(cx, cy, .012, min(cw, cd) * .34, 'heroGarden' if q > .8 else 'pomegranate', seed, seg=6, sq=1.5)
            elif q > .42: m.box(cx, cy, .006, cw * .45, cd * .4, .006, 'heroDress', 'heroWater', k=.2)
        s = 1 if rnd(seed, 9) > .5 else -1; q = rnd(seed, 10)
        if q > .3: a, b = w * (.26 + .16 * rnd(seed, 11)), d * .24; a = max(a, .034); hh = min(h * (.5 + .25 * rnd(seed, 12)), .042 * bay / .042); V = _rect(a, b, h - g, s * (w - a) / 2 - s * p * 1.4, (d - b) / 2 - p * 1.4); _loft(m, [V, at(V, h - g + hh)], [W], {0: (bay * 4, .2, 1, 4)}, cap=R, k=.26)
        if court and rnd(seed, 14) > .45: X, Y, c = -s * w * .33, d * (.28 if rnd(seed, 15) > .5 else -.33), ('silkred', 'silkblue', 'silkgold', 'silkred', 'silkpurple')[int(rnd(seed, 16) * 5)]; e, g2 = w * .13, d * .12; m.both([(X - e, Y - g2, h + .012), (X + e, Y - g2, h + .012), (X + e, Y + g2, h + .020), (X - e, Y + g2, h + .020)], c, k=.05); [m.tube([(X + u * e * .9, Y - g2 * .9, h - g), (X + u * e * .9, Y - g2 * .9, h + .012)], .0025, 'timber', 3) for u in (-1, 1)]
        elif court: _folk(m, -s * w * .34, -d * .36, h - g, .044, seed)
        q = rnd(seed, 13)
        if q > .66 and not court: m.both([(-w * .3, -d * .2, h + .022), (w * .1, -d * .22, h + .022), (w * .1, d * .2, h + .026), (-w * .3, d * .2, h + .026)], ['silkred', 'silkblue', 'silkgold', 'silkpurple'][seed % 4], k=.05)
def _folk(m, x, y, z, h, c=0, turn=0, fine=False, load=None):
    """a citizen in a long tunic, with a cloak over one shoulder. load: a jar or bale carried on the head"""
    a = CLOTHES[c % 6]; b = CLOTHES[(c * 5 + 2) % 6]; s = h; skin = ('#b47a55', '#a06844', '#c18a63')[c % 3]; hair = ('#33211b', '#a32340', '#ece2cc', '#4b2f22')[c % 4]
    with m.at(x, y, z, turn):
        if fine: m.lathe(0, 0, 0, [(s * .20, 0), (s * .125, s * .46), (s * .165, s * .68), (s * .125, s * .785), (s * .045, s * .815)], 8, a, k=.1); m.lathe(0, 0, s * .80, [(s * .045, 0), (s * .088, s * .055), (s * .098, s * .115), (s * .07, s * .19), (0, s * .215)], 7, skin, k=.1, mats=[skin, skin, hair, hair])
        else: m.lathe(0, 0, 0, [(s * .2, 0), (s * .13, s * .45), (s * .17, s * .70), (s * .05, s * .81)], 6, a, k=.1); m.lathe(0, 0, s * .79, [(s * .05, 0), (s * .10, s * .1), (0, s * .24)], 6, skin, k=.1, mats=[skin, hair])
        if fine or c % 2:   # the cloak, front and back
            m.face([(-s * .17, -s * .05, s * .72), (-s * .04, -s * .222, s * .06), (s * .15, -s * .185, s * .12), (s * .10, -s * .10, s * .785)], b, k=.1); m.face([(s * .10, s * .10, s * .785), (s * .17, s * .165, s * .10), (-s * .10, s * .215, s * .05), (-s * .15, s * .10, s * .70)], b, k=.1)
        if fine: [_tube(m, [(q * s * .145, 0, s * .735), (q * s * .215, -s * .02, s * .55), (q * s * .13, -s * .18, s * .49)], s * .042, (a if q > 0 else b), 5) for q in (-1, 1)]
        if load: m.lathe(0, 0, s * 1.0, [(s * .06, 0), (s * .115, s * .1), (s * .05, s * .22), (s * .07, s * .26)], 6, load, k=.1)
def _tube(m, path, r, mat, seg=6, k=.2, ref=(0, 1, 0)):
    """a round bar along a bent path that never twists. r: one radius, or one for each point"""
    P = [Vector(p) for p in path]; n = len(P); r = r if isinstance(r, (list, tuple)) else [r] * n; Q = []
    for i, p in enumerate(P): t = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); w = t.cross(Vector(ref)).normalized(); u = w.cross(t); Q.append([p + (u * cos(a * 2 * pi / seg) + w * sin(a * 2 * pi / seg)) * r[i] for a in range(seg)])
    for A, B in zip(Q, Q[1:]):
        for a in range(seg): b = (a + 1) % seg; m.face([A[a], A[b], B[b], B[a]], mat, k=k)
    m.face(Q[0][::-1], mat, k=k); m.face(Q[-1], mat, k=k)
def _camel(m, x, y, z, turn=0, k=1, load='silkred', c='#c8965f', skins=False, rider=None):
    """a dromedary about .2 long: deep chest, one hump, curved neck, tasselled load"""
    with m.at(x, y, z, turn, k):
        d = '#94663c'; Z = .108; _tube(m, [(-.078, 0, Z - .012), (-.055, 0, Z - .002), (-.015, 0, Z + .006), (.030, 0, Z - .002), (.062, 0, Z - .004), (.074, 0, Z + .002)], [.014, .025, .029, .029, .024, .013], c, 8); _tube(m, [(-.034, 0, Z + .020), (-.020, 0, Z + .038), (.002, 0, Z + .050), (.022, 0, Z + .034), (.032, 0, Z + .018)], [.010, .017, .015, .016, .010], c, 6)
        _tube(m, [(.060, 0, Z - .004), (.086, 0, Z - .010), (.106, 0, Z + .012), (.112, 0, Z + .046), (.116, 0, Z + .070)], [.019, .0155, .012, .0098, .0095], c, 7); _tube(m, [(.106, 0, Z + .072), (.120, 0, Z + .077), (.138, 0, Z + .070), (.150, 0, Z + .060)], [.0085, .0125, .0095, .0065], c, 7)
        for q in (-1, 1): m.face([(.110, q * .006, Z + .082), (.106, q * .016, Z + .096), (.118, q * .008, Z + .086)][::q], c, k=.1)
        for a, f in ((-.056, .012), (.052, -.010)):
            for q in (-1, 1): g = f * q; _tube(m, [(a, q * .015, Z - .014), (a + g * .5 + .003, q * .016, .056), (a + g, q * .016, .004)], [.0115, .0078, .0062], c, 5)
        _tube(m, [(-.078, 0, Z - .006), (-.090, 0, Z - .022), (-.090, 0, Z - .050)], [.005, .0035, .005], d, 4)
        if load:
            m.box(0, 0, Z + .030, .060, .052, .022, load, k=.1, bev=.006)
            for q in (-1, 1):
                if skins: [_puff(m, e, q * .038, Z - .040, .021, 'leatherdark', e * 99, 1.35, 7) for e in (-.022, .022)]
                else: m.box(0, q * .040, Z - .028, .074, .028, .046, load, k=.1, bev=.007); m.box(0, q * .0545, Z - .008, .078, .003, .006, 'silkgold', k=.05)
def _palm(m, x, y, z, h, seed=0, n=11, teeth=5, both=True, dates=True):
    """a date palm whose fronds are cut into leaflets, so that the crown has a feathery edge"""
    a = seed * 2.4; b = h * .1; P = [(x + cos(a) * b * t * t, y + sin(a) * b * t * t, z + h * t) for t in (0, .5, 1)]; m.tube(P, h * .038, 'timber', 5, r1=h * .027, k=.06); c = P[-1]; F = m.both if both else m.face
    for i in range(n):
        q = i * 2.399 + seed; tier = (i * 3) // n; L = h * (.50 + .1 * rnd(i, seed)); up = (.06, .60, 1.16)[tier]; W = h * .125; mat = ('palmdark', 'frond', 'frond')[tier]
        def sp(t): r = L * t * (.95 - .13 * tier * t); return (c[0] + cos(q) * r, c[1] + sin(q) * r, c[2] + L * (up * t - (.95 + .12 * tier) * t * t))
        for j in range(teeth):
            t0, t1 = .06 + .94 * j / teeth, .06 + .94 * (j + 1) / teeth; A, B = sp(t0), sp(t1); w = W * (.45 + .8 * sin(pi * min(1, (j + .8) / teeth))) * (1 - .55 * (j == teeth - 1)); T = sp(min(1.06, t1 + .42 / teeth))
            for s in (-1, 1): tip = (T[0] - sin(q) * s * w, T[1] + cos(q) * s * w, T[2] - w * .5); f = [A, B, tip] if s > 0 else [B, A, tip]; F(f[::1], mat, k=h * .22)
    if dates: [m.bush(c[0] + cos(k * 2.1 + seed) * h * .07, c[1] + sin(k * 2.1 + seed) * h * .07, c[2] - h * .13, h * .043, '#d2741f', k, seg=5) for k in range(2 if teeth < 5 else 3)]
def _flat(m, pts, z, mat, holes=(), k=.9):
    """level ground with openings where something else covers it, so that no paint is wasted there"""
    ar = lambda p: sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))); every = [pts if ar(pts) > 0 else pts[::-1]] + [list(h) if ar(h) < 0 else list(h)[::-1] for h in holes]; flat = [p for q in every for p in q]
    for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in every]): a = [flat[i] for i in t]; m.face([(p[0], p[1], z) for p in (a if ar(a) > 0 else a[::-1])], mat, k=k)
def _plate(m, pts, h, top, side, out=1.07, seed=0, k=.5, holes=()):
    """the ground a model stands on: a rough bank that slopes away into the board. pts anticlockwise"""
    n = len(pts); f = lambda p, s, i, r: (p[0] * (1 + (s - 1) * r), p[1] * (1 + (s - 1) * r)); A = [(*f(p, out, i, .8 + .5 * rnd(i, seed)), 0) for i, p in enumerate(pts)]; B = [(*f(p, 1 + (out - 1) * .42, i, .6 + .8 * rnd(i, seed + 1)), h * (.5 + .25 * rnd(i, seed + 2))) for i, p in enumerate(pts)]; C = [(p[0], p[1], h) for p in pts]; _loft(m, [A, B, C], [side, side], k=k); _flat(m, [(p[0], p[1]) for p in pts], h, top, holes)
    return pts
def _super(rx, ry, n, p=.6, wob=.02, seed=0): return [(math.copysign(abs(cos(a)) ** p, cos(a)) * rx * (1 - wob * rnd(i, seed)), math.copysign(abs(sin(a)) ** p, sin(a)) * ry * (1 - wob * 1.5 * rnd(i, seed + 5))) for i, a in enumerate(2 * pi * (i + .5) / n for i in range(n))]
def _slabflat(m, pts, z, h, top, side='heroDress', k=.3): m.prism(pts, z, h, side, top, k=k)
def _inside(p, poly):
    r = False
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        if (b > p[1]) != (d > p[1]) and p[0] < (c - a) * (p[1] - b) / (d - b) + a: r = not r
    return r
def _wedge(m, x, y, z, turn, w, d, flare, h, bays, heights, ent, r, gilt=True):
    """a gate with more than one arch whose two faces are not parallel: the trick by which Palmyra's arch hides the bend of the street.
    Local x runs across the street, its narrow end at -w/2; faces look to -y and +y. flare: how much each face swings out per unit"""
    with m.at(x, y, z, turn):
        P = lambda s, q, zz, o=0: (s, q * (d / 2 + (s + w / 2) * flare + o), zz); ang = math.atan(flare); n = len(bays); gap = (w - sum(bays)) / (n + 1); X = -w / 2; holes = []; mids = []
        for b, hh in zip(bays, heights): X += gap; holes.append(rarch(b, hh - b / 2, 8, 0, X + b / 2)); mids.append((X + b / 2, b, hh - b / 2)); X += b
        body = h - ent; shape = rect(-w / 2, 0, w / 2, body); ar = lambda p: sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p))); H = [q if ar(q) < 0 else q[::-1] for q in holes]; flat = shape + [p for q in H for p in q]
        for t in tessellate_polygon([[Vector((p[0], p[1], 0)) for p in q] for q in [shape] + H]):
            a = [flat[i] for i in t]; a = a if ar(a) > 0 else a[::-1]; m.face([P(p[0], -1, p[1]) for p in a], 'gold', k=.24); m.face([P(p[0], 1, p[1]) for p in a[::-1]], 'gold', k=.24)
        for q in H:
            for i in range(len(q)):
                a, b = q[i], q[(i + 1) % len(q)]
                if a[1] < 1e-6 and b[1] < 1e-6: continue
                m.face([P(a[0], 1, a[1]), P(b[0], 1, b[1]), P(b[0], -1, b[1]), P(a[0], -1, a[1])], 'heroDress', k=.24)
        for s in (-w / 2, w / 2): f = [P(s, -1, 0), P(s, 1, 0), P(s, 1, body), P(s, -1, body)]; m.face(f if s > 0 else f[::-1], 'gold', k=.24)
        for q in (-1, 1):
            for cx, b, sp in mids:
                N = 8; e = .0045
                for i in range(N):  # carved bands round the arches
                    a0, a1 = pi * i / N, pi * (i + 1) / N; R0, R1 = b / 2, b / 2 + w * .034; f = [P(cx + cos(a0) * R0, q, sp + sin(a0) * R0, e), P(cx + cos(a0) * R1, q, sp + sin(a0) * R1, e), P(cx + cos(a1) * R1, q, sp + sin(a1) * R1, e), P(cx + cos(a1) * R0, q, sp + sin(a1) * R0, e)]; uv = [(i * .12, .38), (i * .12, .64), (i * .12 + .12, .64), (i * .12 + .12, .38)]; f, uv = (f, uv) if q < 0 else (f[::-1], uv[::-1]); m.face(f, 'heroEnt', uv=uv)
                if sp + b / 2 < body * .75:  # a niche over each side arch
                    zz = sp + b / 2 + w * .07; f = [P(cx - b * .22, q, zz, .002), P(cx + b * .22, q, zz, .002), P(cx + b * .22, q, zz + b * .5, .002), P(cx, q, zz + b * .72, .002), P(cx - b * .22, q, zz + b * .5, .002)]; m.face(f if q < 0 else f[::-1], DARK); g = P(cx, q, zz - .006, .006); m.box(g[0], g[1], g[2], b * .7, .016, .007, 'heroDress', turn=-ang * q * -1)
            for i in range(n + 1): cx = -w / 2 + gap / 2 + i * gap + sum(bays[:i]); g = P(cx, q, 0, r * 1.5); m.box(g[0], g[1], 0, r * 3.1, r * 3.1, r * 2.2, 'heroDress', k=.2, turn=ang * q); _col(m, g[0], g[1], r * 2.2, body - r * 2.2, r, seg=8, turn=ang * q)
        c = lambda o, zz: [P(-w / 2 - o, -1, zz, o)[:2], P(w / 2 + o, -1, zz, o)[:2], P(w / 2 + o, 1, zz, o)[:2], P(-w / 2 - o, 1, zz, o)[:2]]; E = c(r * 1.1, 0); _mould(m, E, [(0, body, 0, 'heroEnt'), (0, body + ent * .66, .66, 'heroEnt'), (r * .9, body + ent * .85, .85, 'heroEnt'), (r * .9, h, 1, 'heroDress'), (-r * 2.2, h, None, 'gold'), (-r * 2.2, h + ent * 1.5, None, 'heroDress'), (-r * 1.4, h + ent * 1.66, None, 'heroDress'), (-r * 1.4, h + ent * 1.9, None, 'heroDress'), (-r * 3.6, h + ent * 1.9, None, 'gold'), (-r * 3.6, h + ent * .5, None, None)], ent * 2, True)
        m.face([(*p, h + ent * .6) for p in c(-r * 1.1, 0)], 'heroPave', k=.2)

def _cull(m, keep=()):
    """leave out every face that nobody above the ground can see from any side: triangles and paint go to the rest. A face seen from behind does not hide anything, just as in the game"""
    from mathutils.bvhtree import BVHTree
    V = [Vector(v) for v in m.v]; tree = BVHTree.FromPolygons(V, m.f, epsilon=0); dirs = [Vector((cos(a + e) * cos(e), sin(a + e) * cos(e), sin(e))) for e, n in ((.85, 9), (.55, 12), (.25, 12), (1.2, 5), (.08, 8)) for a in (i * 2 * pi / n for i in range(n))]; good = []
    for k, f in enumerate(m.f):
        P = [V[i] for i in f]; c = sum(P, Vector()) / len(P); N = Vector()
        for i in range(len(P)): N += (P[i] - c).cross(P[(i + 1) % len(P)] - c)
        if N.length < 1e-12: continue
        N.normalize(); D = [d for d in dirs if d.dot(N) > .03]; L = max((p - c).length for p in P); pts = [c] + [c.lerp(p, .86) for p in P] + ([c.lerp(p, .45) for p in P] + [c.lerp((p + P[i - 1]) / 2, .9) for i, p in enumerate(P)] if L > .05 else []); ok = False
        for p in pts:
            for d in D:
                o = p + N * 2e-4
                for _ in range(8):
                    h, n, ix, dist = tree.ray_cast(o, d)
                    if h is None: ok = True; break
                    if ix != k and n.dot(d) > 0: break
                    o = h + d * 1e-4
                if ok: break
            if ok: break
        if ok: good.append(k)
    area = {}; n0 = len(m.f)
    for k in good: P = [V[i] for i in m.f[k]]; a = sum(((P[i] - P[0]).cross(P[i + 1] - P[0]) for i in range(1, len(P) - 1)), Vector()).length / 2; area[m.mats[m.m[k]]] = area.get(m.mats[m.m[k]], 0) + a
    for t in ('f', 'm', 'uv', 'sheet'): setattr(m, t, [getattr(m, t)[k] for k in good])
    used = sorted({i for f in m.f for i in f}); new = {o: i for i, o in enumerate(used)}; m.v = [m.v[i] for i in used]; m.f = [[new[i] for i in f] for f in m.f]
    if os.environ.get('AREAS'): print('kept', len(good), 'of', n0, 'faces; paint goes to', ', '.join(f'{k} {v:.2f}' for k, v in sorted(area.items(), key=lambda q: -q[1])[:14]), 'all', round(sum(area.values()), 2))
    return m

# ---------------------------------------------------------------- the Great Colonnade
def _along(a, b, t, off=0):
    """a point on the way from a to b, off to the left of it"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); return (a[0] + (b[0] - a[0]) * t - (b[1] - a[1]) / L * off, a[1] + (b[1] - a[1]) * t + (b[0] - a[0]) / L * off)
def _tetrapylon(m, x, y, z, turn, k=1):
    with m.at(x, y, z, turn, k):
        m.box(0, 0, 0, .215, .215, .012, 'heroDress', 'heroPave', k=.1); m.box(0, 0, .012, .192, .192, .010, 'heroDress', 'paving', k=.15)
        for sx in (-1, 1):
            for sy in (-1, 1):
                with m.at(sx * .060, sy * .060, .022):
                    m.box(0, 0, 0, .070, .070, .030, 'goldbig', 'heroDress', k=.2, bev=.003)
                    for a in (-1, 1):
                        for b in (-1, 1): _col(m, a * .0235, b * .0235, .030, .118, .0083, 'heroPink', seg=7)
                    m.lathe(0, 0, .030, [(.013, 0), (.011, .018), (.007, .019), (.010, .040), (.004, .050), (.006, .058), (0, .064)], 6, 'bronze', k=.1)
                    q = .0275; _mould(m, [(-q, -q), (q, -q), (q, q), (-q, q)], [(.004, .148, 0, 'heroEnt'), (.004, .160, .66, 'heroEnt'), (.016, .168, .86, 'heroEnt'), (.016, .174, 1, 'heroDress'), (-.006, .174, None, 'heroDress'), (-.006, .186, None, None)], .05, True); m.box(0, 0, .172, .043, .043, .016, 'heroDress', k=.1, taper=.7)
def _theatre(m, x, y, z, turn, R=.20):
    """half circle of seats looking north (away from the player) at a tall stage front, which therefore faces the player"""
    with m.at(x, y, z, turn):
        r0, N, hh = R * .40, 7, .074; dr = (R - r0) / (N + 1); arc = [pi + pi * i / 20 for i in range(21)]; pt = lambda r, a, q: (cos(a) * r, sin(a) * r, q)
        m.water([pt(r0, a, 0)[:2] for a in arc] + [(r0, .03), (-r0, .03)], .004, 'heroPave')
        prof = [(r0, .002), (r0, .012)]
        for i in range(N): q = .012 + (hh - .012) * i / (N - 1); rr = r0 + dr * (i + 1); prof += [(rr, q), (rr, q + (hh - .012) / (N - 1) if i < N - 1 else q + .012)]
        prof += [(R, prof[-1][1]), (R, prof[-1][1])]
        for s in range(20):
            a, b = arc[s], arc[s + 1]
            if s % 5 == 2:  # stairs between the wedges of seats
                c = (a + b) / 2; w = .006; f = []
                for (p, q), mat in (((a, c - .03), 0), ((c + .03, b), 0)):
                    for (ra, za), (rb, zb) in zip(prof[:-1], prof[1:]): m.face([pt(ra, p, za), pt(ra, q, za), pt(rb, q, zb), pt(rb, p, zb)][::-1], 'heroSeat', k=.12) if (ra, za) != (rb, zb) else None
                m.face([pt(r0, c - .03, .002), pt(r0, c + .03, .002), pt(R - dr, c + .03, hh), pt(R - dr, c - .03, hh)][::-1], 'goldworn', k=.05); m.face([pt(R - dr, c - .03, hh), pt(R - dr, c + .03, hh), pt(R, c + .03, hh + .012), pt(R, c - .03, hh + .012)][::-1], 'goldworn', k=.1); continue
            for (ra, za), (rb, zb) in zip(prof[:-1], prof[1:]): m.face([pt(ra, a, za), pt(ra, b, za), pt(rb, b, zb), pt(rb, a, zb)][::-1], 'heroSeat', k=.12) if (ra, za) != (rb, zb) else None
        top = hh + .012
        for i in range(20): a, b = arc[i], arc[i + 1]; _quad(m, pt(R, a, 0), pt(R, b, 0), pt(R, b, top), pt(R, a, top), 'heroArches', i * .5, i * .5 + .5)
        _mould(m, [pt(R, a, 0)[:2] for a in arc[::2]], [(0, top - .008, None, 'heroDress'), (.005, top - .004, None, 'heroDress'), (.005, top + .004, None, 'heroDress'), (-.006, top + .004, None, 'heroDress'), (-.006, top - .006, None, None)], .2)
        # the stage: a low platform before a facade with one deep round bay and two doors
        W = R * .96; m.box(0, .052, 0, W * 1.72, .046, .016, 'heroArches', 'timberpale', k=.1)
        Y = .078; m.box(0, Y + .034, 0, W * 1.86, .044, .118, 'heroW4', 'heroRoof', k=.2)
        for s in (-1, 1): m.box(s * W * .99, .058, 0, W * .2, .09, .078, 'gold', 'heroRoof', k=.2)
        for sx, w in ((-.62, .13), (0, .17), (.62, .13)): q = W * sx; _quad(m, (q - w * .17, Y + .010, .016), (q + w * .17, Y + .010, .016), (q + w * .17, Y + .010, .078), (q - w * .17, Y + .010, .078), 'heroBronze')
        for i in range(10): X = -W * .84 + W * 1.68 * i / 9; _col(m, X, Y - .006, .016, .070, .0062, seg=7)
        for a, b in ((-.88, -.50), (-.34, .34), (.50, .88)): _entab(m, [(W * a, Y - .004), (W * b, Y - .004)], .086, .016, .008)
        for sx in (-.62, .62): m.lathe(W * sx, Y + .0, .0, [(0, 0)] * 2, 3, 'gold') if 0 else None
        gab = lambda q, w, zz, hh: (m.face([(q - w, Y - .014, zz), (q + w, Y - .014, zz), (q, Y - .014, zz + hh)], 'heroDress', k=.1), m.face([(q - w, Y + .012, zz), (q - w, Y - .014, zz), (q, Y - .014, zz + hh), (q, Y + .012, zz + hh)], 'redtile', k=.1), m.face([(q + w, Y - .014, zz), (q + w, Y + .012, zz), (q, Y + .012, zz + hh), (q, Y - .014, zz + hh)], 'redtile', k=.1))
        gab(0, W * .36, .102, .026); [gab(W * s * .69, W * .2, .102, .018) for s in (-1, 1)]
def _agora(m, x, y, z, turn, w=.40, d=.29):
    """the walled market: double doors, porticoes on four sides, statues, stalls in the open middle"""
    with m.at(x, y, z, turn):
        h, t, p = .088, .010, .046; O, I = _rect(w, d, 0), _rect(w - 2 * t, d - 2 * t, h); q = lambda r, zz: [(a, b, zz) for a, b, _ in r]; C = _rect(w - 2 * (t + p), d - 2 * (t + p), h - .012)
        _loft(m, [O, q(O, h), I, q(I, h - .006), C], ['heroW4', 'heroDress', 'gold', 'redtile'], {0: (.15, 0, 1, 4)}, k=.13); m.water([c[:2] for c in _rect(w - 2 * t, d - 2 * t, 0)], .004, 'heroPave'); _loft(m, [q(I, .07), q(I, .004)], ['heroCourt'], {0: (.1, 1, 0, 4)})
        a, b = w / 2 - t - p, d / 2 - t - p; _mould(m, [(-a, b), (a, b), (a, -b), (-a, -b)], [(-.002, h - .026, 0, 'heroEnt'), (.003, h - .014, .8, 'heroEnt'), (.005, h - .009, 1, 'heroDress'), (-.006, h - .009, None, None)], .03, True)
        for n, (A, B) in ((8, ((-a, b), (a, b))), (5, ((-a, -b), (-a, b))), (5, ((a, b), (a, -b))), (8, ((a, -b), (-a, -b)))):
            for i in range(n - 1):
                if B[1] == -b and A[1] == -b: continue   # behind the south wall
                f = i / (n - 1); _col(m, A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f, .004, h - .030, .0062, seg=6, con=-pi / 2 if A[1] == b and B[1] == b else None)
        for sx in (-.2, .22): m.box(w * sx, -d / 2 - .002, 0, .036, .014, .064, 'heroDress', k=.1); _quad(m, (w * sx - .013, -d / 2 - .012, 0), (w * sx + .013, -d / 2 - .012, 0), (w * sx + .013, -d / 2 - .012, .052), (w * sx - .013, -d / 2 - .012, .052), 'heroCedar')
        for i, (X, Y, s) in enumerate(((-.085, .018, 0), (-.03, .028, 1), (.03, .012, 2), (.088, .026, 3), (-.06, -.045, 2), (.055, -.045, 0))): _stall(m, X, Y, .004, s, .9, .3 * (rnd(i) - .5))
        for i in range(11): _folk(m, (rnd(i, 41) - .5) * a * 1.7, (rnd(i, 42) - .5) * b * 1.5 - .008, .004, .042, i, rnd(i, 43) * 6)
def _stall(m, x, y, z, c=0, k=1, turn=0):
    """a market stall: silk awning on posts over heaps of goods"""
    with m.at(x, y, z, turn, k):
        S = ('silkred', 'silkgold', 'silkblue', 'silkpurple')[c % 4]; m.box(0, .004, 0, .040, .018, .014, 'timber', SILK[(c + 1) % 6], k=.1)
        for i in range(3): m.bush(-.013 + .013 * i, -.002, .015, .0062, ('#d2741f', '#b3163c', '#e8c25a', '#7a8f3a')[(i + c) % 4], i, seg=5)
        for sx in (-1, 1): m.tube([(sx * .022, -.014, 0), (sx * .022, -.014, .036)], .0024, 'timber', 4); m.tube([(sx * .022, .016, 0), (sx * .022, .016, .050)], .0024, 'timber', 4)
        a, b, d, e = (-.026, -.020, .034), (.026, -.020, .034), (.026, .020, .051), (-.026, .020, .051); m.both([a, b, d, e], S, k=.05); m.both([(a[0], a[1], a[2] - .007), (b[0], b[1], b[2] - .007), b, a], S, k=.05)
def _baalshamin(m, x, y, z, turn):
    with m.at(x, y, z, turn):
        m.box(0, .02, 0, .215, .270, .010, 'heroDress', 'heroPave', k=.14)
        for i in range(3): m.box(0, .03 - i * .002, .010 + i * .006, .134 - i * .012, .222 - i * .012, .006, 'heroDress', k=.2)
        Z = .028; w, d, h = .088, .118, .098; m.box(0, .058, Z, w, d, h, 'gold', k=.16)
        for s in (-1, 1):
            for i in range(4): m.box(s * w / 2, .058 - d / 2 + .006 + (d - .012) * i / 3, Z, .006, .010, h, 'heroDress', k=.2)
            m.box(s * w / 2, .058, Z + .034, .008, .022, .034, 'heroDress', k=.2); m.box(s * (w / 2 + .002), .058, Z + .037, .006, .013, .026, DARK)
        _quad(m, (-.016, -.003, Z), (.016, -.003, Z), (.016, -.003, Z + .068), (-.016, -.003, Z + .068), 'heroBronze')
        for X in (-.040, -.0135, .0135, .040): _col(m, X, -.052, Z, h, .0078, con=-pi / 2, statue=False)
        for s in (-1, 1): _col(m, s * .040, -.026, Z, h, .0078)
        a, b0, b1 = .044, -.054, .117; _mould(m, [(-a, b0), (a, b0), (a, b1), (-a, b1)], [(.003, Z + h, 0, 'heroEnt'), (.003, Z + h + .014, .66, 'heroEnt'), (.011, Z + h + .019, .85, 'heroEnt'), (.011, Z + h + .024, 1, 'heroDress'), (-.01, Z + h + .024, None, None)], .04, True)
        zz = Z + h + .0235; R = zz + .036; a += .012; b0 -= .012; b1 += .012
        m.face([(-a, b1, zz), (-a, b0, zz), (0, b0, R), (0, b1, R)], 'redtile', k=.16); m.face([(a, b0, zz), (a, b1, zz), (0, b1, R), (0, b0, R)], 'redtile', k=.16); m.face([(-a * .86, b0 + .008, zz), (a * .86, b0 + .008, zz), (0, b0 + .008, R - .003)], 'frieze', k=.06); m.face([(a * .86, b1 - .008, zz), (-a * .86, b1 - .008, zz), (0, b1 - .008, R - .003)], 'gold', k=.1)
        for e in (b0 + .005,):
            for s in (-1, 1): m.tube([(s * a, e, zz + .002), (0, e, R + .001)], .0038, 'heroDress', 4, k=.1)
        m.box(0, -.100, .010, .026, .020, .020, 'heroDress', k=.1); m.bush(0, -.100, .030, .006, '#ffb84a', 1, seg=5, sq=1.6)
def _wallrun(m, pts, z, h, t, step=.034):
    """city wall with a walk behind stepped battlements; the outside is on the right of its run"""
    k = .2; _mould(m, pts, [(t * .62, z, None, 'goldbig'), (t * .5, z + h * .8, None, 'heroDress'), (t * .62, z + h * .84, None, 'heroDress'), (t * .62, z + h, None, 'heroDress'), (t * .2, z + h, None, 'goldbig'), (t * .2, z + h * .9, None, 'paving'), (-t * .5, z + h * .9, None, 'goldbig'), (-t * .5, z, None, None)], k)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        L = math.hypot(c - a, d - b); n = max(1, round(L / step)); dx, dy = (c - a) / L, (d - b) / L
        for i in range(n): f = (i + .5) / n; m.box(a + (c - a) * f + dy * t * .41, b + (d - b) * f - dx * t * .41, z + h - .0005, L / n * .56, t * .36, h * .17, 'heroDress', k=.15, turn=math.atan2(dy, dx), taper=.72)
def _tower(m, x, y, z, w, h, turn=0):
    with m.at(x, y, z, turn):
        q = lambda r, zz: [(a, b, zz) for a, b, _ in r]; A, B, C, D = _rect(w * 1.1, w * 1.1, 0), _rect(w, w, h * .9), _rect(w * 1.1, w * 1.1, h * .93), _rect(w * .8, w * .8, h)
        _loft(m, [A, B, C, q(C, h), D, q(D, h * .94)], ['goldbig', 'heroDress', 'heroDress', 'heroDress', 'gold'], k=.2, cap='heroRoof')
        for i in range(4):
            with m.at(0, 0, 0, i * pi / 2):
                for s in (-1, 0, 1): m.box(s * w * .41, -w * .475, h - .0005, w * .22, w * .14, w * .2, 'heroDress', k=.15, taper=.74)
                if i != 2: m.box(0, -w * .505, h * .56, w * .11, .010, h * .16, DARK)

def colonnade():
    _ready(); m = Model('colonnade'); m.smooth = 53; G = .030; S = G + .007
    W, T, A, E = (-.945, .045), (-.335, -.02), (.710, .205), (.97, -.02); cw = .092; H, r = .15, .0098   # street corners, half width between the rows, column
    edge = _super(.995, .590, 44, .5, .03, 3); ag, at0 = (-.335, -.338), .06
    strip = [_along(W, T, .03, cw + .09), _along(T, A, 0, cw + .09), _along(T, A, .80, cw + .09), _along(T, A, .80, -cw - .055), _along(T, A, 0, -cw - .055), _along(W, T, .03, -cw - .055)]; yard = [(ag[0] + a * cos(at0) - b * sin(at0), ag[1] + a * sin(at0) + b * cos(at0)) for a, b in ((-.19, -.13), (.19, -.13), (.19, .13), (-.19, .13))]
    _plate(m, edge, G, 'packed', 'rosesand', 1.055, 2, .45, [strip, yard])
    # paving: street, and porticoes a step higher
    L = [(W, T), (T, A), ((.72, .07), (1.03, .02))]; offs = lambda o: [_along(W, T, 0, o), _along(W, T, 1, o * .99), _along(A, E, 0, o * 1.1), _along(A, E, .985, o)]
    a, b = offs(cw - .012), offs(-cw + .012); _mould(m, offs(0)[:3], [(cw - .014, G, None, 'paving'), (cw - .014, S, None, 'paving'), (-cw + .014, S, None, 'paving'), (-cw + .014, G, None, None)], .26)
    _mould(m, offs(cw + .038)[:3], [(.054, G, None, 'heroDress'), (.054, S + .007, None, 'paving'), (-.036, S + .007, None, 'heroDress'), (-.036, G, None, None)], .14); _mould(m, offs(-cw - .026)[:3], [(.036, G, None, 'heroDress'), (.036, S + .007, None, 'paving'), (-.040, S + .007, None, 'heroDress'), (-.040, G, None, None)], .14)
    Z = S + .007
    # the double rows, broken at the tetrapylon and the arch
    runs = [(W, T, .075, .80, 11), (T, A, .135, .885, 18)]; stall = 0
    for k, (p, q, f0, f1, n) in enumerate(runs):
        ang = math.atan2(q[1] - p[1], q[0] - p[0])
        for s in (1, -1):
            a, b = _along(p, q, f0, s * cw), _along(p, q, f1, s * cw); skip = (7, 8) if k == 1 and s == 1 else ()
            if skip:  # the spring house: a taller half-round bay with a fountain
                u = [f0 + (f1 - f0) * i / (n - 1) for i in range(n)]; _row(m, a, _along(p, q, u[6], s * cw), Z, 7, H, r, .030, con=ang - pi / 2); _row(m, _along(p, q, u[9], s * cw), b, Z, 9, H, r, .030, con=ang - pi / 2); c = _along(p, q, (u[7] + u[8]) / 2, s * cw); _fountain(m, c[0], c[1], Z, ang)
            else: _row(m, a, b, Z, n, H, r, .030, con=ang - pi / 2 if s > 0 else None)
        # north: covered walk, shops behind it under a higher wall; south: low shops and silk awnings
        a, b = _along(p, q, f0 - .012, cw + .006), _along(p, q, f1 + .012, cw + .006); D = .074
        with m.at(a[0], a[1], 0, ang):
            l = math.hypot(b[0] - a[0], b[1] - a[1]); cut = [(0, l)] if k != 1 else [(0, l * .385), (l * .525, l)]
            for x0, x1 in cut: _quad(m, (x0, D, Z), (x1, D, Z), (x1, D, Z + .088), (x0, D, Z + .088), 'heroShops', 0, round((x1 - x0) / .046) / 5); m.face([(x0, D, Z + .088), (x1, D, Z + .088), (x1, D, Z + H), (x0, D, Z + H)], 'gold', k=.2); m.face([(x0, .008, Z + H + .027), (x1, .008, Z + H + .027), (x1, D + .012, Z + H + .008), (x0, D + .012, Z + H + .008)], 'redtile', k=.17); N = max(1, round((x1 - x0) / .11)); g = (x1 - x0) / N; [_home(m, x0 + g * (i + .5), D + .040, G, g * .985, .064, Z + H - .022 - .016 * rnd(i, k + 31) - G, 0, i * 5 + k * 17 + int(x0 * 50), False) for i in range(N)]
        if k < 2:
            a, b = _along(p, q, f0 + (.0 if k else .0), -cw - .040), _along(p, q, f1, -cw - .040)
            with m.at(a[0], a[1], G, ang):
                l = math.hypot(b[0] - a[0], b[1] - a[1]); n2 = round(l / .088); n2 = n2 if k != 1 else n2
                for i in range(n2):
                    x = l * (i + .5) / n2; hh = .050 + .016 * rnd(i, k + 20)
                    if k == 1 and i in (4, 5, 6): continue   # the way through to the theatre
                    _home(m, x, -.031, 0, l / n2 * .97, .056, hh, 0, i * 3 + k * 40, court=False); c = ('silkred', 'silkgold', 'silkblue', '#f0e2c4', 'silkpurple')[(i * 2 + k) % 5]
                    if rnd(i, k + 21) > .25: y0, y1 = -.002, .030; w = l / n2 * .40; m.both([(x - w, y1, hh * .98 + .004), (x + w, y1, hh * .98 + .004), (x + w, y0, hh * 1.16), (x - w, y0, hh * 1.16)][::-1], c, k=.05); [m.tube([(x + s * w * .94, y1 - .002, .012), (x + s * w * .94, y1 - .002, hh)], .0025, 'timber', 4) for s in (-1, 1)]
    with m.at(0, 0, 0): _tetrapylon(m, T[0], T[1], S - .002, .06, 1.2)
    am, fl = -.56, math.tan(.41); up = am + pi / 2   # one face looks down the long street, the other over the open place before the temple
    place = [(.615, .045), (.655, -.075), (.80, -.125), (1.035, -.095), (1.04, .10), (.965, .235), (.80, .30)]; m.prism(place, G, S - .0012 - G, 'heroDress', 'heroPave', k=.2)
    _wedge(m, A[0], A[1], S - .001, up, .300, .040, fl, .285, (.056, .104, .056), (.122, .212, .122), .038, .0108)
    for x, y in ((.985, .165), (1.00, .085), (.985, -.075), (.90, -.095), (.815, -.105)):   # citizens honoured on columns of their own
        m.box(x, y, S - .002, .036, .036, .024, 'heroDress', k=.1, bev=.002); _col(m, x, y, S + .022, .128, .0098, 'heroPink' if y > .1 or x < .83 else 'heroShaft'); m.lathe(x, y, S + .150, [(.0085, 0), (.0065, .018), (.0095, .033), (.004, .041), (.006, .049), (0, .056)], 7, 'bronze', k=.1)
    with m.at(A[0], A[1], S - .001, up):   # gilded figures stand on the attic, over the piers of the show face
        for x in (-.095, .005, .105): m.lathe(x, -(.020 + (x + .150) * fl) + .010, .285 + .072, [(.0125, 0), (.0125, .010), (.0085, .011), (.0065, .030), (.010, .046), (.004, .054), (.0065, .062), (0, .070)], 7, 'gilt', k=.1)
    # the west gate between its towers, and the wall running off both ways
    ga = math.atan2(T[1] - W[1], T[0] - W[0])
    with m.at(W[0] - .005, W[1] + .001, G, ga - pi / 2):
        for s in (-1, 1): _tower(m, s * .104, 0, 0, .086, .215)
        archway(m, 0, -.0, 0, .122, .158, .05, 'gold', 0, (.52,), (.78,), .2, orders=False)
    n = lambda o: _along(W, T, -.008, o); wall = .105; P1 = [(-.50, .552), (-.755, .512), (-.905, .385), n(.125)]; P2 = [n(-.125), (-.935, -.30), (-.80, -.470), (-.55, -.545)]
    _wallrun(m, P1, G, wall, .030); _wallrun(m, P2, G, wall, .030)
    for i, (x, y) in enumerate((P1[0], P1[1], P1[2], P2[1], P2[2], P2[3])): _tower(m, x, y, G, .068, .158, (.15, .45, 1.0, 1.1, .5, .12)[i])
    # the quarter south of the street
    th = (.205, -.205); _theatre(m, th[0], th[1], G, .13, .205); _agora(m, ag[0], ag[1], G, .06, .40, .285)
    bs = (.245, .430); _baalshamin(m, bs[0], bs[1], G, -.12)
    plots = ((-.055, -.515, .14, .075, .03), (.10, -.530, .12, .062, 0), (.315, -.525, .14, .070, -.02), (.50, -.530, .15, .062, .02), (.775, -.500, .14, .070, .14), (.925, -.335, .070, .12, .1))
    trees = ((-.685, -.485, .14), (-.145, -.525, .15), (.025, -.515, .17), (.215, -.540, .14), (.405, -.500, .17), (.60, -.545, .14), (.675, -.530, .16), (.88, -.43, .15), (.93, -.235, .14), (.965, .31, .15), (.56, .52, .15), (.085, .525, .15), (-.18, .53, .14), (-.60, .47, .14), (.80, .43, .16))
    # houses wherever there is room, on two slightly turned street grids
    keep = [[_along(W, T, 0, cw + .158), _along(W, T, 1, cw + .158), _along(T, A, .93, cw + .158), _along(T, A, .93, -cw - .105), *offs(-cw - .105)[:2][::-1]], [(a + (.03 if a > .9 else -.01), b + (.02 if b > .1 else -.02)) for a, b in place]]; circ = [(th[0], th[1] - .012, .228), (th[0] - .1, th[1] + .09, .14), (th[0] + .1, th[1] + .09, .15), (A[0], A[1], .17), (T[0], T[1], .17)]; boxes = [(ag, .06, .235, .175), (bs, -.12, .135, .175)] + [((x, y), t, w / 2 + .008, d / 2 + .008) for x, y, w, d, t in plots]; circ += [(x, y, .018) for x, y, _ in trees]; inner = [(p[0] * .965, p[1] * .955) for p in edge]; wl = P1 + P2
    def free(x, y, w, d, t):
        if x < -1.2: return False
        for i in range(12):
            e = [(-.5, -.5), (0, -.5), (.5, -.5), (.5, 0), (.5, .5), (0, .5), (-.5, .5), (-.5, 0), (-.25, -.5), (.25, -.5), (.25, .5), (-.25, .5)][i]; p = (x + e[0] * w * cos(t) - e[1] * d * sin(t), y + e[0] * w * sin(t) + e[1] * d * cos(t))
            if not _inside(p, inner) or any(_inside(p, k) for k in keep) or any(math.hypot(p[0] - c[0], p[1] - c[1]) < c[2] for c in circ): return False
            for (c, tt, a, b) in boxes:
                X, Y = p[0] - c[0], p[1] - c[1]
                if abs(X * cos(tt) + Y * sin(tt)) < a and abs(-X * sin(tt) + Y * cos(tt)) < b: return False
            for q, u in zip(wl, wl[1:]):
                if q == P1[-1]: continue
                l2 = (u[0] - q[0]) ** 2 + (u[1] - q[1]) ** 2; f = max(0, min(1, ((p[0] - q[0]) * (u[0] - q[0]) + (p[1] - q[1]) * (u[1] - q[1])) / l2)); dx, dy = q[0] + (u[0] - q[0]) * f - p[0], q[1] + (u[1] - q[1]) * f - p[1]
                if math.hypot(dx, dy) < .034 or (u[0] - q[0]) * (p[1] - q[1]) - (u[1] - q[1]) * (p[0] - q[0]) < 0: return False
        return True
    done = []; n = 0   # first fit in rows, large houses first, so that they stand wall to wall along narrow lanes
    for (w, d), gap in (((.140, .118), .013), ((.116, .100), .011), ((.094, .084), .010), ((.070, .066), .009)):
        for iy in range(136):
            for ix in range(228):
                x, y = -.98 + ix * .0086, -.57 + iy * .0084; t = .07 if x < -.1 else -.03
                if any(abs(x - a) < (w + c) / 2 + gap and abs(y - b) < (d + e) / 2 + gap for a, b, c, e in done) or not free(x, y, w, d, t): continue
                done.append((x, y, w, d)); k = .88 + .12 * rnd(n, 54); _home(m, x, y, G, w * (k if n % 2 else 1), d * (1 if n % 2 else k), .054 + .030 * rnd(n, 53), t, n); n += 1
    print('houses', n)
    # kitchen gardens under the walls of the south side
    for x, y, w, d, t in plots: _plot(m, x, y, G, w, d, t, int(x * 50) + 60)
    # people and beasts
    def at(k, t, o): p, q = L[k]; return _along(p, q, t, o)
    for k, t, o, load in ((1, .24, -.022, 'silkred'), (1, .30, -.018, 'silkblue'), (1, .36, -.024, 'silkgold'), (0, .42, .02, 'silkpurple'), (2, .33, .018, 'silkred'), (2, .58, -.022, 'silkgold'), (2, .80, .030, 'silkblue')): x, y = at(k, t, o); _camel(m, x, y, S, math.atan2(L[k][1][1] - L[k][0][1], L[k][1][0] - L[k][0][0]) + (pi if k == 0 else 0), .44, load)
    for i in range(30): k = (0, 1, 1, 1, 2)[i % 5]; x, y = at(k, .12 + .78 * rnd(i, 61), (rnd(i, 62) - .5) * .12); _folk(m, x, y, S, .046, i, rnd(i, 63) * 6, load='adobered' if i % 9 == 4 else None)
    for i, (x, y, h) in enumerate(trees): _palm(m, x, y, G, h, i, 10, 4, both=True, dates=i % 2 == 0)
    return _cull(m), 2048
def _plot(m, x, y, z, w, d, turn=0, seed=0):
    """a walled garden: dark earth, rows of green, a pair of fruit trees"""
    with m.at(x, y, z, turn):
        O, I = _rect(w, d, 0), _rect(w - .012, d - .012, .016); q = lambda r, zz: [(a, b, zz) for a, b, _ in r]; _loft(m, [O, q(O, .016), I, q(I, .004)], ['adobepale', 'adobepale', 'adobeplain'], k=.1, cap='heroEarth'); n = max(3, round(w / .024))
        for i in range(n):
            if rnd(i, seed) > .16: m.box(-w / 2 + .010 + (w - .02) * (i + .5) / n, 0, .003, .013, d - .022, .011 + .006 * rnd(i, seed + 1), ('heroGarden', 'vine', 'greenfield', 'heroGarden')[int(rnd(i, seed + 2) * 4)], k=.06, taper=.7)
        for i in range(2): m.bush((rnd(i, seed + 3) - .5) * w * .7, (rnd(i, seed + 4) - .5) * d * .5, .016, .016 + .006 * rnd(i, seed + 5), ('pomegranate', 'olive', 'leaf')[(i + seed) % 3], i + seed, seg=6, sq=1.3)
def _fountain(m, x, y, z, ang):
    """the public fountain on the street: a half dome over a basin, four taller columns before it"""
    with m.at(x, y, z, ang):
        R = .056; h = .165; N = 10
        m.lathe(0, .012, 0, [(R, 0), (R, h * .62)], N, 'heroDress', k=.12, a0=0, a1=pi, inside=True); S = [(cos(pi * i / N), sin(pi * i / N)) for i in range(N + 1)]
        for j in range(4):
            a, b = pi / 2 * j / 4, pi / 2 * (j + 1) / 4
            for i in range(N): f = [(S[i][0] * R * cos(a), .012 + S[i][1] * R * cos(a), h * .62 + R * .9 * sin(a)), (S[i + 1][0] * R * cos(a), .012 + S[i + 1][1] * R * cos(a), h * .62 + R * .9 * sin(a)), (S[i + 1][0] * R * cos(b), .012 + S[i + 1][1] * R * cos(b), h * .62 + R * .9 * sin(b)), (S[i][0] * R * cos(b), .012 + S[i][1] * R * cos(b), h * .62 + R * .9 * sin(b))]; m.face(f[::-1] if j < 3 else f[:3][::-1], 'heroCoffer', k=.06)
        top = h + .034; w = R + .016; q = rarch(R * 2, h * .62, 10); q = [(a, min(b, h * .62 + R * .9)) for a, b in q]
        with m.at(0, .010, 0): m.slab(rect(-w, 0, w, top), [q], .006, 'heroDress', k=.15, edge=False)
        m.box(0, .046, 0, w * 2, .078, .02, 'heroDress', 'paving', k=.2); _loft(m, [_rect(w * 2, .076, 0, 0, .049), _rect(w * 2, .076, top, 0, .049)], ['gold'], cap='heroRoof'); m.box(0, .012, top + .0006, w * 2.08, .014, .012, 'heroDress', k=.1)
        for sx in (-.056, -.020, .020, .056): _col(m, sx, -.010, 0, h, .0092, 'heroPink', con=None)
        _entab(m, [(-.070, -.010), (.070, -.010)], h, .030, .0105); m.face([(-.066, -.022, h + .030), (.066, -.022, h + .030), (0, -.022, h + .062)], 'frieze', k=.06); m.face([(-.066, .010, h + .030), (-.066, -.022, h + .030), (0, -.022, h + .062), (0, .010, h + .062)], 'redtile', k=.1); m.face([(.066, -.022, h + .030), (.066, .010, h + .030), (0, .010, h + .062), (0, -.022, h + .062)], 'redtile', k=.1)
        m.lathe(0, .030, .02, [(.008, 0), (.006, .03), (.012, .052), (.004, .064), (.007, .072), (0, .082)], 7, 'limewash', k=.1)
        m.box(0, -.041, -.004, .128, .036, .018, 'heroDress', k=.1); m.box(0, -.041, .0145, .112, .024, .0015, 'heroWater', k=.1); m.box(0, .020, .0205, .07, .03, .003, 'heroWater', k=.1)

# ---------------------------------------------------------------- the temple of Bel
def _t_temenos(seed):
    """one bay of the court's outer wall: big dressed stone between pilasters, with a pedimented window"""
    def d(D, W, H):
        r = np.random.default_rng(seed); J = _rgb('#9f6f3c'); n = 2; b = W / n
        for j in range(8):
            for i in range(-1, 5): x = (i + (j % 2) * .5) * W / 4; f = .9 + .17 * np.random.default_rng(seed + j * 9 + i % 4).random(); D.rectangle([x, j * H / 8, x + W / 4, (j + 1) * H / 8], fill=_mul('#e2b473', f)); D.rectangle([x, j * H / 8, x + W * .005, (j + 1) * H / 8], fill=J); D.rectangle([x, j * H / 8, x + W / 4, j * H / 8 + H * .008], fill=J)
        D.rectangle([0, H * .9, W, H], fill=_rgb('#c0894c')); D.rectangle([0, H * .88, W, H * .9], fill=_rgb('#f4d7a2'))
        for i in range(n):
            c = (i + .5) * b; w = b * .17; t, u = H * .36, H * .70; D.polygon([(c - w * 1.9, t - H * .03), (c + w * 1.9, t - H * .03), (c, t - H * .15)], fill=_rgb('#f7dcaa')); D.polygon([(c - w * 1.2, t - H * .045), (c + w * 1.2, t - H * .045), (c, t - H * .12)], fill=_rgb('#b98548')); D.rectangle([c - w * 1.9, t - H * .035, c + w * 1.9, t], fill=_rgb('#f7dcaa')); D.rectangle([c - w * 1.5, t, c + w * 1.5, u], fill=_rgb('#efcd94')); D.rectangle([c - w * .9, t + H * .01, c + w * .9, u], fill=_rgb('#2c1c17')); D.rectangle([c - w * 1.8, u, c + w * 1.8, u + H * .035], fill=_rgb('#f7dcaa')); D.rectangle([c - w * 1.6, u + H * .035, c + w * 1.6, u + H * .06], fill=_rgb('#a8763f'))
            for k in (-.3, .3): D.rectangle([c + w * k - W * .003, t, c + w * k + W * .003, u], fill=_rgb('#b98a3e'))
    return lambda: _carved(512, 512, d, seed, .2)
def _t_relief(seed):
    """a painted relief band: a procession of robed figures, a led camel carrying a red tent, palm leaves between"""
    def d(D, W, H):
        D.rectangle([0, 0, W, H], fill=_rgb('#8a3a2c')); D.rectangle([0, 0, W, H * .1], fill=_rgb('#f6d9a2')); D.rectangle([0, H * .9, W, H], fill=_rgb('#f6d9a2')); n = 12
        for i in range(n):
            x = (i + .5) * W / n; q = W / n * .3
            if i % 6 == 3: D.ellipse([x - q * 1.2, H * .45, x + q * 1.2, H * .68], fill=_rgb('#e9be7c')); D.rectangle([x - q, H * .6, x - q * .7, H * .9], fill=_rgb('#e9be7c')); D.rectangle([x + q * .7, H * .6, x + q, H * .9], fill=_rgb('#e9be7c')); D.polygon([(x - q * .9, H * .47), (x + q * .9, H * .47), (x, H * .16)], fill=_rgb('#e0a63a'))
            else: D.polygon([(x - q * .5, H * .36), (x + q * .5, H * .36), (x + q * .8, H * .9), (x - q * .8, H * .9)], fill=_rgb(('#f3dcae', '#d9a04a', '#e9c892')[i % 3])); D.ellipse([x - q * .34, H * .15, x + q * .34, H * .38], fill=_rgb('#f3d3a0'))
    return lambda: _carved(1024, 128, d, seed, .1)
_HERO.update({'heroTemenos': _t_temenos(351), 'heroRelief': _t_relief(352), 'heroShade': _t_shaft('#d9ab70', 0, 353), 'heroCella': lambda: tx.ashlar(512, '#e6ba7a', '#a87a45', 6, .14, 354)})
def _crest(m, x0, y0, x1, y1, z, n, w, h, t, mat='heroDress', steps=2):
    """stepped merlons, two steps and a point, along an edge; they face to the right of the way it runs"""
    L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0)
    for i in range(n):
        f = (i + .5) / n
        with m.at(x0 + (x1 - x0) * f, y0 + (y1 - y0) * f, z, a):
            o = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .36), (w * .31, h * .36), (w * .31, h * .68), (w * .13, h * .68), (w * .13, h), (-w * .13, h), (-w * .13, h * .68), (-w * .31, h * .68), (-w * .31, h * .36), (-w / 2, h * .36)]
            if steps == 1: o = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .5), (w * .22, h * .5), (w * .22, h), (-w * .22, h), (-w * .22, h * .5), (-w / 2, h * .5)]
            m.face([(p, -t / 2, q) for p, q in o], mat, k=.2); m.face([(p, t / 2, q) for p, q in o[::-1]], mat, k=.2)
            for p, q in zip(o[1:], o[2:]): m.face([(p[0], -t / 2, p[1]), (p[0], t / 2, p[1]), (q[0], t / 2, q[1]), (q[0], -t / 2, q[1])], mat, k=.2)
            p, q = o[-1], o[0]; m.face([(p[0], -t / 2, p[1]), (p[0], t / 2, p[1]), (q[0], t / 2, q[1]), (q[0], -t / 2, q[1])], mat, k=.2)
def _steps(m, x, y, z, w, n, rise, tread, mat='heroDress', turn=0):
    """a flight climbing towards +y, its foot at y; solid sides"""
    with m.at(x, y, z, turn):
        for i in range(n): a = -w / 2; b = w / 2; y0, y1 = i * tread, n * tread; z0, z1 = i * rise, (i + 1) * rise; m.face([(a, y0, z0), (b, y0, z0), (b, y0, z1), (a, y0, z1)], mat, k=.3); m.face([(a, y0, z1), (b, y0, z1), (b, y0 + tread, z1), (a, y0 + tread, z1)], mat, k=.3); m.face([(b, y0, z0), (b, y1, z0), (b, y1, z1), (b, y0, z1)], mat, k=.3); m.face([(a, y1, z0), (a, y0, z0), (a, y0, z1), (a, y1, z1)], mat, k=.3)
def _bel_temple(m, x, y, z):
    """long side to the player: fluted columns with gilded capitals, a great door set off centre between them"""
    with m.at(x, y, z):
        w, d, H, r = .98, .50, .405, .0205; P = .070; B = []   # outer line of columns, their height, podium
        for i in range(3): q = .165 - .046 * i; B += [_rect(w + q, d + q, P * i / 3), _rect(w + q, d + q, P * (i + 1) / 3)]
        _loft(m, B + [_rect(w - .19, d - .19, P)], ['heroDress', 'paving'] * 3, k=.3)
        Z = P; nx, ny = 15, 8; X = [-w / 2 + w * i / (nx - 1) for i in range(nx)]; Y = [-d / 2 + d * i / (ny - 1) for i in range(ny)]; dx = X[5]; X[4] -= .018; X[6] += .018   # the door stands in the sixth gap from the left
        for i, a in enumerate(X):
            if i != 5: _col(m, a, Y[0], Z, H, r, 'heroFlute', 'heroGilt', 9, True)
            _col(m, a, Y[-1], Z, H, r, 'heroFlute', 'heroGilt', 6)
        for b in Y[1:-1]: [_col(m, a, b, Z, H, r, 'heroFlute', 'heroGilt', 8, True) for a in (X[0], X[-1])]
        cw, cd = w - .20, d - .20; rr = [_rect(cw, cd, Z), _rect(cw, cd, Z + H - .09), _rect(cw, cd, Z + H - .035), _rect(cw, cd, Z + H)]; _loft(m, rr, ['heroInner'] * 3, k=.3)
        for s, yy in ((-1, -cd / 2 - .003),): _quad(m, (-cw / 2, yy, Z + H - .088), (cw / 2, yy, Z + H - .088), (cw / 2, yy, Z + H - .030), (-cw / 2, yy, Z + H - .030), 'heroRelief', 0, 2)
        for a in (-.33, .10, .30):
            m.box(a, -cd / 2, Z + .17, .062, .014, .012, 'heroDress', k=.1); m.box(a, -cd / 2, Z + .18, .044, .008, .085, DARK); m.box(a, -cd / 2, Z + .262, .066, .016, .012, 'heroDress', k=.1)
        for sx in (-1, 1):   # half columns at the two ends of the cella
            for b in (-.10, .10): _col(m, sx * (cw / 2 + .004), b, Z, H, .021, 'heroFlute', seg=7)
        # the door: a carved frame as tall as the columns, standing in the row, gilded leaves behind it
        fw, fh, yy = .112, .330, Y[0]
        for s in (-1, 1): m.box(dx + s * (fw / 2 - .012), yy - .004, Z, .030, .066, fh - .030, 'frieze', k=.13)
        m.box(dx, yy - .004, Z + fh - .031, fw + .006, .070, .036, 'frieze', k=.09); m.box(dx, yy - .006, Z + fh + .005, fw + .022, .096, .020, 'heroDress', k=.2, bev=.006); m.box(dx, yy + .004, Z + fh + .024, fw + .004, .046, H - fh - .025, 'frieze', k=.09)
        e = -cd / 2 - .005; m.face([(dx - .060, e, Z), (dx + .060, e, Z), (dx + .060, e, Z + .31), (dx - .060, e, Z + .31)], '#2a1610')
        for s in (-1, 1): a, b = (dx + s * .060, e - .002), (dx + s * .007, e - .014); f = [(a[0], a[1], Z + .002), (b[0], b[1], Z + .002), (b[0], b[1], Z + .300), (a[0], a[1], Z + .300)]; f = f if s < 0 else [f[1], f[0], f[3], f[2]]; m.face(f, 'heroGold', uv=[(0, 0), (.5, 0), (.5, 1), (0, 1)])
        # what the columns carry, then the crown of stepped merlons and the terrace roof
        A = .034; E = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; e = .066; U = Z + H
        _mould(m, E, [(A - .010, U, 0, 'heroEnt'), (A - .010, U + e * .66, .66, 'heroEnt'), (A, U + e * .76, .76, 'heroEnt'), (A + .020, U + e * .85, .85, 'heroEnt'), (A + .020, U + e, 1, 'heroDress'), (A - .002, U + e, None, 'heroDress'), (A - .002, U + e + .014, None, 'heroDress'), (A - .030, U + e + .014, None, 'heroDress'), (A - .030, U + e - .010, None, None)], e * 2, True)
        T = U + e - .010; m.face([(*p, T) for p in ((-w / 2 - .01, -d / 2 - .01), (w / 2 + .01, -d / 2 - .01), (w / 2 + .01, d / 2 + .01), (-w / 2 - .01, d / 2 + .01))], 'heroRoof', k=.5)
        o = A - .016; c = U + e + .0135
        for p, q, n in (((-w / 2 - o, -d / 2 - o), (w / 2 + o, -d / 2 - o), 15), ((w / 2 + o, -d / 2), (w / 2 + o, d / 2), 8), ((w / 2 + o, d / 2 + o), (-w / 2 - o, d / 2 + o), 15), ((-w / 2 - o, d / 2), (-w / 2 - o, -d / 2), 8)): _crest(m, *p, *q, c, n, .064, .060, .016)
        # stair turrets and the raised middle of the roof
        _loft(m, [_rect(.54, .20, T, -.01, .01), _rect(.54, .20, T + .034, -.01, .01), _rect(.57, .23, T + .034, -.01, .01), _rect(.57, .23, T + .046, -.01, .01), _rect(.51, .17, T + .046, -.01, .01), _rect(.51, .17, T + .038, -.01, .01)], ['heroCella', 'heroDress', 'heroDress', 'heroDress', 'heroDress'], k=.24, cap='heroPave')
        for i in range(3): m.box(-.17 + .16 * i, .01, T + .038, .075, .075, .018, 'heroDress', 'bronze', k=.1, bev=.004)
        u = (.235, -.155); m.both([(u[0] - .085, u[1] - .05, T + .088), (u[0] + .085, u[1] - .05, T + .088), (u[0] + .085, u[1] + .055, T + .104), (u[0] - .085, u[1] + .055, T + .104)], 'silkred', k=.09); m.both([(u[0] - .085, u[1] - .05, T + .072), (u[0] + .085, u[1] - .05, T + .072), (u[0] + .085, u[1] - .05, T + .088), (u[0] - .085, u[1] - .05, T + .088)], 'silkgold', k=.05); [m.tube([(u[0] + a * .08, u[1] + b * .048, T), (u[0] + a * .08, u[1] + b * .048, T + .09)], .004, 'gilt', 4) for a in (-1, 1) for b in (-1, 1)]
        for a, b in ((-.41, .165), (.41, .165), (.41, -.155)):
            m.box(a, b, T, .105, .105, .085, 'heroCella', 'heroRoof', k=.24); m.box(a, b, T + .085, .122, .122, .012, 'heroDress', 'heroRoof', k=.2); m.box(a, b - .0535, T, .036, .004, .056, 'heroCedar', k=.1); [_crest(m, a + sx * .0 - .05, b + sy * .053, a + .05, b + sy * .053, T + .0965, 2, .046, .034, .012) for sx, sy in ((0, -1),)]
        for a in (-.31,): m.box(a, -.17, T, .05, .05, .045, 'heroDress', k=.1, bev=.005); m.bush(a, -.17, T + .045, .014, '#ffb23a', 1, seg=6, sq=1.7)
        for i, (a, b) in enumerate(((-.37, -.13), (-.25, -.17), (.20, -.17), (.27, -.15))): _folk(m, a, b, T, .080, (1, 4, 3, 1)[i], i, True)
        # the great stair, its foot in the court
        n = 7; sw = .30; _steps(m, dx, -d / 2 - .125 - .032 * n + .032, 0, sw, n, P / n, .032, 'heroDress')
        for s in (-1, 1): m.box(dx + s * (sw / 2 + .024), -d / 2 - .125 - .5 * .032 * n + .038, 0, .048, .032 * n - .01, P + .012, 'goldbig', 'heroDress', k=.2); m.lathe(dx + s * (sw / 2 + .024), -d / 2 - .125 - .032 * n + .068, P + .012, [(.011, 0), (.007, .05), (.024, .066), (.026, .080), (0, .080)], 8, 'gilt', k=.1); m.bush(dx + s * (sw / 2 + .024), -d / 2 - .125 - .032 * n + .068, P + .09, .013, '#ffb23a', 1, seg=6, sq=1.8)
def _portico(m, a, b, z, n, depth, H, r, rows=2, con=None, hidden=False, skip=(), e0=0, e1=0):
    """one side of the court, walking from a to b with the open court on the right: columns, lean-to roof, back wall at depth on the left. e0, e1: how far roof and wall run on at the ends"""
    L = math.hypot(b[0] - a[0], b[1] - a[1]); t = math.atan2(b[1] - a[1], b[0] - a[0])
    with m.at(a[0], a[1], z, t):
        for i in range(n):
            x = L * i / (n - 1)
            if i not in skip: _col(m, x, 0, 0, H, r, seg=6 if hidden else 8, con=con and -pi / 2, base=not hidden)
            if rows > 1 and i % 2 and i not in skip and not hidden: _col(m, x, depth * .52, 0, H, r * .95, 'heroShade', seg=6)
        _mould(m, [(0, 0), (L, 0)], [(r * 1.05, H, 0, 'heroEnt'), (r * 1.05, H + .024, .66, 'heroEnt'), (r * 2, H + .031, .85, 'heroEnt'), (r * 2, H + .037, 1, 'heroDress'), (-r * .6, H + .037, None, None)], .075, caps=False)
        m.face([(0, r * .5, H + .0365), (L, r * .5, H + .0365), (L + e1, depth, H + .040 + depth * .12), (-e0, depth, H + .040 + depth * .12)], 'redtile', k=.22)
        if not hidden: m.face([(-e0, depth, 0), (L + e1, depth, 0), (L + e1, depth, H + .040 + depth * .12), (-e0, depth, H + .040 + depth * .12)], 'heroCella', k=.3)
def bel():
    _ready(); m = Model('bel'); m.smooth = 53; G = .034; C = .098   # ground; floor of the court
    edge = _super(.985, .90, 40, .42, .03, 4)
    x0, x1, y0, y1 = -.80, .945, -.775, .835; h, hi = .300, .385; t = .030; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; w, d = x1 - x0, y1 - y0; q = lambda o: [(x0 - o, y0 - o), (x1 + o, y0 - o), (x1 + o, y1 + o), (x0 - o, y1 + o)]; tx0, ty0 = .065, .225
    _plate(m, edge, G, 'packed', 'rosesand', 1.055, 5, .45, [q(-.02)]); _flat(m, q(-.01), C, 'heroPave', [[(tx0 + a * .50, ty0 + b * .27) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], .4)
    # outer wall: plinth, painted bays between real pilasters, carved crown; lower on the south so that the court is open to view
    for i, (a, b) in enumerate(zip(q(0), q(0)[1:] + q(0)[:1])):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); hh = h if i == 0 else hi
        with m.at(a[0], a[1], 0, math.atan2(b[1] - a[1], b[0] - a[0])):
            g0, g1 = L * .5 - .22, L * .5 + .22; z0 = G + .034
            for u, v in (((0, g0), (g1, L)) if i == 3 else ((0, L),)): k = round((v - u) / .145); _quad(m, (u, 0, z0), (v, 0, z0), (v, 0, hh), (u, 0, hh), 'heroTemenos', 0, k / 2); m.face([(u, -.020, G), (v, -.020, G), (v, -.020, z0), (u, -.020, z0)], 'goldbig', k=.3); m.face([(u, -.020, z0), (v, -.020, z0), (v, 0, z0), (u, 0, z0)], 'heroDress', k=.3); [m.box(u + (v - u) * j / k, -.004, z0 - .002, .026, .020, hh - z0 + .004, 'heroDress', k=.2) for j in range(1, k)]
            _mould(m, [(0, 0), (L, 0)], [(.006, hh, 0, 'heroEnt'), (.006, hh + .026, .66, 'heroEnt'), (.022, hh + .034, .85, 'heroEnt'), (.022, hh + .041, 1, 'heroDress'), (-.022, hh + .041, None, 'heroDress'), (-.022, hh + .012, None, None)], .082, caps=False)
    for a, b in q(-.035):   # raised corners
        u = hi + .060; _loft(m, [_rect(.225, .225, G, a, b), _rect(.225, .225, u, a, b), _rect(.25, .25, u + .006, a, b), _rect(.25, .25, u + .020, a, b)], ['heroCella', 'heroDress', 'heroDress'], k=.3, cap='heroRoof')
        for k in range(4):
            with m.at(a, b, 0, k * pi / 2): _crest(m, -.112, -.110, .112, -.110, u + .0195, 3, .060, .052, .014, steps=1); [m.box(s * .096, -.113, G, .030, .012, u - G, 'heroDress', k=.2) for s in (-1, 1)]; m.box(0, -.1125, G + .20, .046, .006, .075, DARK); m.box(0, -.114, G + .275, .070, .014, .012, 'heroDress', k=.1); m.box(0, -.114, G + .190, .064, .014, .010, 'heroDress', k=.1)
    H, r = .236, .0160; D = .155; a0, a1, b0, b1 = x0 + t + D, x1 - t - D, y0 + .012 + .09, y1 - t - D
    # porticoes: north (seen from the front), west, east, and a single one behind the south wall
    _portico_run(m, (a0, b1), (a1, b1), C, 15, D, H, r, 2, True, tuple(range(5, 11)))
    _portico_run(m, (a0, b0), (a0, b1), C, 13, D, H, r, 2, False, (6,)); _portico_run(m, (a1, b1), (a1, b0), C, 13, D, H, r, 2, False); _portico_run(m, (a1, b0), (a0, b0), C, 14, .09, .168, .0135, 1, False, tuple(range(1, 14, 2)), hidden=True)
    _bel_gate(m, x0, cy, G, C)
    _bel_temple(m, tx0, ty0, C)
    # the court: altar with its fire on the left of the stair, the pool on the right, the feast procession between
    with m.at(-.43, -.33, C): m.box(0, 0, 0, .23, .23, .016, 'heroDress', k=.2); m.box(0, 0, .016, .19, .19, .016, 'heroDress', k=.2); m.box(0, .012, .032, .135, .135, .070, 'heroCella', 'heroDress', k=.14); _mould(m, [(-.0675, -.0555), (.0675, -.0555), (.0675, .0795), (-.0675, .0795)], [(0, .100, 0, 'heroEnt'), (.003, .116, .66, 'heroEnt'), (.014, .124, .86, 'heroEnt'), (.014, .130, 1, 'heroDress'), (-.016, .130, None, 'heroDress'), (-.016, .112, None, None)], .07, True); m.face([(-.055, -.043, .113), (.055, -.043, .113), (.055, .067, .113), (-.055, .067, .113)], '#3a2620'); [m.bush(a, b + .012, .112, s, c, i, seg=6, sq=1.9) for i, (a, b, s, c) in enumerate(((0, 0, .026, '#ff9a2a'), (.018, .012, .018, '#ffc24a'), (-.018, -.01, .017, '#f2701c')))]
    with m.at(.45, -.33, C): m.box(0, 0, 0, .40, .20, .022, 'heroDress', k=.2); _loft(m, [_rect(.40, .20, .022), _rect(.34, .14, .0225)], ['heroDress']); m.box(0, 0, .0222, .34, .14, .0035, 'heroDress', 'heroWater', k=.2)
    with m.at(.45, -.33, C): [_loft(m, [_rect(.40, .20, .022), _rect(.40, .20, .034), _rect(.35, .15, .034), _rect(.35, .15, .024)], ['heroDress'] * 3, k=.2)]
    for i, (a, b, c) in enumerate(((.00, -.455, 1), (.065, -.465, 5), (.13, -.45, 1), (-.30, -.445, 2), (-.36, -.46, 4), (-.43, -.47, 1), (.25, -.455, 3), (.31, -.47, 1), (-.20, -.33, 1), (-.265, -.25, 2), (-.57, -.28, 1), (.69, -.26, 1), (-.10, -.34, 1), (.02, -.22, 2), (-.56, .10, 4), (-.55, .02, 1), (.64, .05, 1), (-.55, .40, 3))): _folk(m, a, b, C + (.01 if i == 12 else .05 if i == 13 else 0), .088, c, (rnd(i, 71) - .5) * 2.5, True, 'gilt' if i in (1, 3, 8) else None)
    _camel(m, -.10, -.455, C, pi, .74, 'silkred'); _camel(m, .50, -.475, C, pi, .74, 'silkpurple'); beast(m, -.285, -.34, C, pi - .5, 1.2, '#efe4cc', '#8b6a4c', horns='ox', neck=0)
    for a, b in ((-.57, -.47), (.71, -.49)): m.box(a, b, C, .06, .06, .04, 'heroDress', k=.1, bev=.004); _col(m, a, b, C + .04, .22, .0165, 'heroPink', 'heroGilt', 8, True); m.lathe(a, b, C + .26, [(.014, 0), (.011, .03), (.017, .056), (.007, .07), (.011, .083), (0, .096)], 7, 'gilt', k=.1)
    # palms and gardens against the outside
    for i, (a, b, k) in enumerate(((-.885, -.72, .27), (-.60, -.865, .20), (-.53, -.855, .25), (.20, -.865, .24), (.28, -.87, .19), (.70, -.865, .22), (-.885, .66, .28), (-.90, .48, .23), (-.88, -.46, .25))): _palm(m, a, b, G, k, i + 20, 11, 5)
    for a, b, W, e in ((-.20, -.855, .42, .085), (.48, -.855, .28, .08)): _plot(m, a, b, G, W, e, 0, int(a * 90) + 50)
    for i, (a, b, c) in enumerate(((-.72, -.865, 0), (-.02, -.90, 1), (.05, -.89, 4), (.74, -.875, 3))): _folk(m, a, b, G, .088, c, i, True, 'adobered' if i % 2 else None)
    return _cull(m), 2048
def _portico_run(m, a, b, z, n, depth, H, r, rows, con, skip=(), hidden=False):
    """like _portico, for a court walked CLOCKWISE (court on the right, wall on the left)"""
    _portico(m, a, b, z, n, depth, H, r, rows, con, hidden, skip, depth, depth)
def _bel_gate(m, x, y, z, C):
    """the entrance on the west: broad stair, eight tall columns under a pediment, three doors, a stair tower on each side"""
    with m.at(x, y, 0, -pi / 2):   # local -y looks west
        w = .46; H = .30; P = C + .012; n = 5
        m.box(0, .0, z, w + .02, .17, P - z, 'heroDress', 'paving', k=.2); _steps(m, 0, -.085 - .021 * n, z, w - .04, n, (P - z) / n, .021, 'heroDress')
        for s in (-1, 1): m.box(s * (w / 2 - .005), -.135, z, .036, .10, P - z + .008, 'goldbig', 'heroDress', k=.2)
        m.box(0, .045, P, w, .060, H, 'gold', 'heroDress', k=.2)
        for s, a, hh in ((0, .11, .235), (-.155, .07, .16), (.155, .07, .16)):
            for e in (-1, 1): Y = .045 + e * .033; f = [(s - a / 2, Y, P), (s + a / 2, Y, P), (s + a / 2, Y, P + hh), (s - a / 2, Y, P + hh)]; u = [(0, 0), (1, 0), (1, 1), (0, 1)]; m.face(f if e < 0 else f[::-1], 'heroBronze', uv=u if e < 0 else u[::-1]); m.box(s, Y, P + hh, a * 1.35, .014, .018, 'heroDress', k=.1)
        for e in (-1, 1): [_col(m, -w / 2 + .03 + (w - .06) * i / 7, -.062 if e < 0 else .150, P, H, .0195, seg=8, fine=e < 0) for i in (range(8) if e < 0 else (0, 2, 5, 7))]
        m.box(0, .145, C, w, .09, P - C, 'heroDress', 'paving', k=.2)
        b0, b1 = -.066, .154; _mould(m, [(-w / 2, b0), (w / 2, b0), (w / 2, b1), (-w / 2, b1)], [(.022, P + H, 0, 'heroEnt'), (.022, P + H + .030, .66, 'heroEnt'), (.030, P + H + .039, .85, 'heroEnt'), (.030, P + H + .047, 1, 'heroDress'), (-.02, P + H + .047, None, None)], .094, True)
        a = w / 2 + .030; b0 -= .030; b1 += .030; zz = P + H + .0465; R = zz + .085
        m.face([(-a, b1, zz), (-a, b0, zz), (0, b0, R), (0, b1, R)], 'redtile', k=.24); m.face([(a, b0, zz), (a, b1, zz), (0, b1, R), (0, b0, R)], 'redtile', k=.24)
        for e in (b0, b1): s = -1 if e == b0 else 1; f = [(-a * .9, e - s * .014, zz), (a * .9, e - s * .014, zz), (0, e - s * .014, R - .006)]; m.face(f if s < 0 else f[::-1], 'frieze', k=.1); [m.tube([(k * a, e - s * .006, zz + .004), (0, e - s * .006, R + .002)], .0075, 'heroDress', 4, k=.1) for k in (-1, 1)]; [m.lathe(k, e - s * .01, v, [(.012, 0), (.016, .014), (0, .05)], 6, 'gilt', k=.1) for k, v in ((0, R), (-a, zz), (a, zz))]

# ---------------------------------------------------------------- the spring of Efqa
def _puff(m, x, y, z, r, mat, seed=0, sq=1.0, seg=7):
    """a round of leaves, a third of the cost of a bush"""
    m.lathe(x, y, z, [(r * .62, 0), (r, r * .5 * sq), (r * .80, r * 1.15 * sq), (0, r * 1.6 * sq)], seg, mat, k=r * 2, plan=lambda a: 1 + .16 * sin(a * 3 + seed * 1.7) + .1 * sin(a * 2 + seed * 3.1))
def _fruit(m, x, y, z, h, mat, seed=0):
    """a small orchard tree: forked trunk and three rounds of leaf"""
    m.tube([(x, y, z), (x + h * .05, y, z + h * .5)], h * .05, 'wood', 4, r1=h * .03)
    for i in range(3): a = i * 2.1 + seed; _puff(m, x + cos(a) * h * .2, y + sin(a) * h * .2, z + h * (.34 + .14 * i), h * (.30 - .03 * i), mat, seed + i)
def _channel(m, path, z, w, kerb='heroDress', water='heroWater', k=.014, h=.016):
    """a stone-edged water channel; water lies .007 under its kerbs"""
    _mould(m, path, [(w + k, z, None, kerb), (w + k, z + h, None, kerb), (w, z + h, None, kerb), (w, z + h - .007, None, water), (-w, z + h - .007, None, kerb), (-w, z + h, None, kerb), (-w - k, z + h, None, kerb), (-w - k, z, None, None)], .22)
def _sluice(m, x, y, z, turn, w):
    with m.at(x, y, z, turn):
        for s in (-1, 1): m.box(s * (w + .012), 0, 0, .014, .018, .062, 'timber', k=.1)
        m.box(0, 0, .006, w * 2 + .012, .008, .036, 'timberpale', k=.1); m.box(0, 0, .056, w * 2 + .05, .016, .010, 'timber', k=.1)
def _bed(m, x, y, z, w, d, crop, seed=0, turn=0, wall=True):
    """a garden plot behind a low mud wall: watered earth and rows of something"""
    with m.at(x, y, z, turn):
        h = .022 if wall else .010; t = .012; q = lambda r, zz: [(a, b, zz) for a, b, _ in r]; O, I = _rect(w, d, 0), _rect(w - 2 * t, d - 2 * t, 0); _loft(m, [O, q(O, h), q(I, h), q(I, .005)], ['adobepale', 'adobepale', 'adobeplain'], k=.16, cap='heroEarth'); a, b = w - 2 * t, d - 2 * t
        if crop in ('barley', 'greenfield', 'heroGarden', 'vine'):
            n = max(3, round(a / (.030 if crop != 'barley' else .024)))
            for i in range(n):
                X = -a / 2 + a * (i + .5) / n; hh = {'barley': .022, 'greenfield': .015, 'heroGarden': .019, 'vine': .044}[crop]; c = a / n * (.40 if crop != 'barley' else .47)
                P = [(X + c * .9 * (rnd(i * 9 + j, seed) * .3 - .15), -b / 2 + .006 + (b - .012) * j / 4, hh * (.8 + .35 * rnd(i * 5 + j, seed + 1))) for j in range(5)]
                for p, p2 in zip(P, P[1:]): m.face([(p[0], p[1], p[2]), (p[0] + c, p[1], .004), (p2[0] + c, p2[1], .004), (p2[0], p2[1], p2[2])], crop, k=.08); m.face([(p[0] - c, p[1], .004), (p[0], p[1], p[2]), (p2[0], p2[1], p2[2]), (p2[0] - c, p2[1], .004)], crop, k=.08)
                m.face([(P[0][0] - c, P[0][1], .004), (P[0][0] + c, P[0][1], .004), P[0]], crop, k=.08)
        else:
            nx, ny = max(1, round(a / .105)), max(1, round(b / .105))
            for i in range(nx):
                for j in range(ny): _fruit(m, -a / 2 + a * (i + .5) / nx + .015 * (rnd(i + j * 5, seed) - .5), -b / 2 + b * (j + .5) / ny, .004, .105 + .025 * rnd(i * 3 + j, seed), crop, seed + i + j * 2)
def _jarpile(m, x, y, z, n, seed=0, h=.05): [jar(m, x + .030 * (i % 3) + .012 * rnd(i, seed), y + .028 * (i // 3), z, h * (.85 + .3 * rnd(i, seed + 1)), ('adobered', 'adobeplain')[i % 2]) for i in range(n)]
def oasis():
    _ready(); m = Model('oasis'); m.smooth = 53; G = .075
    edge = _super(.985, .815, 44, .62, .05, 9); bc, brx, bry = (-.13, .085), .285, .165
    pool_ = lambda q: [(bc[0] + math.copysign(abs(cos(a)) ** .55, cos(a)) * (brx + q), bc[1] + math.copysign(abs(sin(a)) ** .55, sin(a)) * (bry + q)) for a in (2 * pi * (i + .5) / 20 for i in range(20))]
    _plate(m, edge, G, 'heroEarth', 'rosesand', 1.06, 4, .5, [pool_(.0)])
    # the basin: a broad kerb and steps going down into clear water
    lv = lambda q, z: [(a, b, z) for a, b in pool_(q)]; _loft(m, [lv(.055, G), lv(.050, G + .018), lv(.008, G + .018), lv(.005, G - .004), lv(-.020, G - .004), lv(-.022, G - .026), lv(-.045, G - .026)], ['goldbig', 'heroDress', 'heroDress', 'heroDress', 'heroDress', 'heroWet'], k=.16)
    _loft(m, [lv(-.044, G - .0262), lv(-.10, G - .026)], ['heroWater'], k=.3); _flat(m, pool_(-.10), G - .026, 'heroDeep', k=.5)
    # the hill and the cave
    cx, cw, ch = -.165, .135, .215; nx = 38; rows = ((0, 0), (.40, .006), (.46, .030), (.76, .036), (.82, .062), (1, .070), (1.10, .15), (.94, .26), (.55, .35), (.0, .40)); X0, X1 = -.74, .58; S = []
    for i in range(nx + 1):
        u = i / nx; x = X0 + (X1 - X0) * u; e = min(1, sin(pi * u) * 1.7) ** .8; top = .03 + .31 * e * (1 - .35 * max(0, (x - .05) / .6)) + .05 * fbm(x * 4, 2, 0, 3); yf = .335 + .055 * (abs(x - cx) * 1.1) ** 2 * 4 + .035 * fbm(x * 6, 1, 0, 7); t = (x - cx) / cw; a = ch * math.sqrt(max(0, 1 - t * t)) ** .8 if abs(t) < 1 else 0; col = []
        for j, (f, back) in enumerate(rows):
            zz = a + (top - a) * f if j < 6 else top * f; n = fbm(x * 5, j * 1.7, 0, 11) * .05 * (0 if j in (0, 9) else .55 if j < 6 else 1); ledge = .016 * sin(j * 1.3 + x * 13) * (1 if j < 6 else .5) if 0 < j < 9 else 0; col.append((x, min(yf + back + ledge + n * .5, .735 - .22 * max(0, abs(x + .05) - .25) - (.05 if j < 9 else 0)), G - .004 + max(0, zz + n)))
        S.append((col, a, yf))
    for c, _, _ in S:   # no bed of rock may fold back under the one below
        for j in range(1, 6): c[j] = (c[j][0], max(c[j][1], c[j - 1][1] + .002), max(c[j][2], c[j - 1][2] + .007))
    for (A, a0, y0), (B, a1, y1) in zip(S, S[1:]):
        for j in range(len(rows) - 1): m.face([A[j], B[j], B[j + 1], A[j + 1]], ('rock', 'rockpale', 'rock', 'rockpale', 'rock', 'rock', 'rock', 'rock', 'rock')[j], k=.42)
        if a0 > 0 or a1 > 0: m.face([A[0], (A[0][0], A[0][1] + .15, max(G, A[0][2] - .05)), (B[0][0], B[0][1] + .15, max(G, B[0][2] - .05)), B[0]], 'heroWet', k=.3); m.face([(A[0][0], y0 + .13, G - .01), (B[0][0], y1 + .13, G - .01), (B[0][0], y1 + .13, G + max(a1, .0)), (A[0][0], y0 + .13, G + max(a0, 0))], '#1d1512')
    for i in range(9): a = pi * (i + .5) / 9; X, Z = cx + cos(a) * (cw + .020), G + sin(a) ** .8 * (ch + .012); m.M.append(m.M[-1] @ Matrix.Translation((X, .318, Z - .0)) @ Matrix.Rotation(-(a - pi / 2), 4, 'Y')); m.box(0, 0, -.018, .058, .055, .042, 'goldbig' if i % 2 else 'heroDress', k=.16, bev=.004); m.M.pop()
    # water running from the dark into the basin, over a lip
    _channel(m, [(cx, .46), (cx, .33), (cx, bc[1] + bry + .006)], G - .002, .052, 'heroDress', 'heroWater', .022, .030)
    a = (cx, bc[1] + bry + .006); F = [(a[1] + .030, G + .0225, .050), (a[1] - .004, G + .022, .050), (a[1] - .016, G + .010, .050), (a[1] - .024, G - .012, .054), (a[1] - .030, G - .0235, .060), (a[1] - .050, G - .0238, .078), (a[1] - .090, G - .0242, .098)]
    for (y0, z0, w0), (y1, z1, w1), c in zip(F, F[1:], ('heroWater', 'foam', 'foam', 'foam', 'foam', 'heroWater')): m.face([(a[0] - w1, y1, z1), (a[0] + w1, y1, z1), (a[0] + w0, y0, z0), (a[0] - w0, y0, z0)], c, k=.12)
    # channels: one from the basin, then a long one across, then three between the gardens
    y = -.205; _channel(m, [(-.115, bc[1] - bry - .018), (-.11, y + .030)], G, .030); _channel(m, [(-.86, y - .02), (-.45, y + .005), (.0, y), (.47, y + .004), (.87, y + .035)], G, .024)
    D = ((-.545, .05), (-.115, .0), (.335, -.04))
    for x, b in D: _channel(m, [(x, y - .040), (x + b * .5, -.45), (x + b, -.70)], G, .018)
    for x, yy, t in ((-.112, y + .048, 0), (-.545, y - .044, 0), (-.113, y - .046, 0), (.335, y - .042, 0)): _sluice(m, x, yy, G, t, .03)
    # plots
    for i, (x, yy, w, d, c, t) in enumerate(((-.715, -.345, .25, .20, 'greenfield', .05), (-.655, -.550, .235, .165, 'pomegranate', .03), (-.33, -.335, .29, .19, 'barley', .0), (-.315, -.545, .28, .18, 'heroGarden', .0), (.11, -.335, .33, .19, 'pomegranate', 0), (.10, -.545, .32, .18, 'vine', 0), (.54, -.330, .32, .20, 'heroGarden', .03), (.50, -.545, .28, .17, 'barley', .0), (.80, -.475, .16, .22, 'olive', .1), (.50, .0, .30, .20, 'vine', .06), (.80, .02, .20, .19, 'greenfield', .1), (-.70, .0, .24, .20, 'olive', -.05))): _bed(m, x, yy, G, w, d, c, i, t)
    # mud wall with a gate along the south edge
    for P in ([(-.80, -.655), (-.62, -.715), (-.30, -.745), (-.215, -.748)], [(-.03, -.750), (.30, -.740), (.62, -.700), (.84, -.60)]): _mould(m, P, [(.014, G - .012, None, 'adobeplain'), (.010, G + .050, None, 'adobepale'), (.016, G + .052, None, 'adobepale'), (0, G + .066, None, 'adobepale'), (-.016, G + .052, None, 'adobepale'), (-.010, G + .050, None, 'adobeplain'), (-.014, G, None, None)], .2, capmat='adobeplain')
    for x in (-.215, -.03): m.box(x, -.748, G - .01, .046, .046, .115, 'adobeplain', 'adobepale', k=.14, bev=.008)
    # altars and the little shrine by the cave, steps cut in the rock
    for i, x in enumerate((-.47, -.41, .0, .055)): m.box(x, .305 - .01 * (i % 2), G, .034, .034, .014, 'heroDress', k=.1); m.box(x, .305 - .01 * (i % 2), G + .014, .025, .025, .042, 'goldpale', k=.1); m.box(x, .305 - .01 * (i % 2), G + .056, .034, .034, .012, 'heroDress', k=.1, bev=.003); _puff(m, x, .305 - .01 * (i % 2), G + .066, .008, '#ffae3a', i, 1.6, 5) if i in (0, 3) else None
    with m.at(.215, .315, G):
        m.box(0, .03, 0, .19, .17, .020, 'heroDress', 'paving', k=.2); _steps(m, 0, -.085, 0, .10, 2, .010, .018); m.box(0, .065, .020, .145, .09, .155, 'gold', k=.2); _quad(m, (-.026, .018, .020), (.026, .018, .020), (.026, .018, .125), (-.026, .018, .125), 'heroGold')
        for x in (-.062, .062): _col(m, x, -.030, .020, .155, .0125, 'heroPink', 'heroGilt', 8, True)
        _mould(m, [(-.072, -.040), (.072, -.040), (.072, .11), (-.072, .11)], [(.004, .175, 0, 'heroEnt'), (.004, .195, .66, 'heroEnt'), (.016, .202, .85, 'heroEnt'), (.016, .208, 1, 'heroDress'), (-.01, .208, None, None)], .066, True); z = .2075; r = .262; a = .090
        for s in (-1, 1): f = [(s * a, -.058, z), (s * a, .128, z), (0, .128, r), (0, -.058, r)]; m.face(f if s > 0 else f[::-1], 'redtile', k=.16); m.tube([(s * a, -.052, z + .003), (0, -.052, r + .001)], .006, 'heroDress', 4, k=.1)
        m.face([(-a * .9, -.046, z), (a * .9, -.046, z), (0, -.046, r - .004)], 'frieze', k=.08)
    # the gardener's house and its vine arbour
    with m.at(.79, .235, G, -.12):
        _loft(m, [_rect(.22, .16, 0), _rect(.21, .15, .115), _rect(.19, .13, .115), _rect(.19, .13, .105)], ['heroW3', 'adobepale', 'adobeplain'], {0: (.24, 0, 1, 4)}, cap='heroRoof2', k=.2); m.box(-.05, .03, .1, .09, .07, .07, 'heroW3', 'heroRoof', k=.2)
        for x in (-.095, .0, .095): m.tube([(x, -.165, 0), (x, -.165, .080)], .0055, 'timber', 5)
        for i in range(6): m.box(-.10 + .04 * i, -.120, .080, .007, .115, .007, 'timber', k=.1)
        for i in range(5): _puff(m, -.085 + .043 * i, -.125 + .025 * (i % 2), .080, .030, 'vine', i, .5, 6)
    # people drawing water, loading beasts
    for i, (x, yy, c, t, l) in enumerate(((-.30, -.075, 0, 2.9, None), (-.235, -.080, 2, 3.3, 'adobered'), (.02, -.085, 1, 3.0, None), (.09, -.07, 3, 2.6, 'adobered'), (.195, .05, 4, 1.4, None), (.20, .125, 5, 1.7, 'adobeplain'), (-.455, .13, 3, -1.5, 'adobered'), (-.46, .05, 1, -1.2, None), (-.36, .262, 1, .2, None), (.11, .245, 5, .4, None), (-.045, -.665, 0, .2, 'adobered'), (-.160, -.440, 4, 3, None), (-.165, -.79, 2, .5, 'adobered'), (.28, -.44, 1, 1, None), (-.49, -.43, 3, 2, None), (.60, .17, 2, .4, None), (-.02, -.13, 2, 1, None))): _folk(m, x, yy, G + (.018 if i < 8 and abs(x - bc[0]) < .34 and yy > -.13 else 0), .093, c, t, True, l)
    for x, yy, t, k, skins in ((.33, .215, pi * 1.12, .78, True), (.42, .145, pi * .95, .74, True), (-.60, .255, -.5, .74, True)): _camel(m, x, yy, G, t, k, 'silkred', skins=skins)
    donkey(m, -.03, -.80, G - .002, pi * .5, 1.0, 'adobered'); donkey(m, .08, -.80, G - .002, .3, 1.0, 'adobered')
    _jarpile(m, -.43, -.045, G, 5, 3); _jarpile(m, .17, -.085, G, 4, 5)
    # a lifting pole over the basin edge
    with m.at(.215, -.03, G + .01, 2.7): m.tube([(0, -.02, 0), (0, 0, .13)], .007, 'timber', 5); m.tube([(0, .02, 0), (0, 0, .13)], .007, 'timber', 5); m.tube([(-.10, 0, .085), (.14, 0, .175)], .0055, 'timberpale', 5); m.bush(-.10, 0, .065, .020, 'adobeplain', 1, seg=6); m.tube([(.14, 0, .175), (.14, 0, .06)], .0028, 'goathair', 4); jar(m, .14, 0, .025, .045, 'leatherdark')
    # date palms: near ones in full, those behind lighter, with shrubs at their feet
    near = ((-.47, -.045, .33), (-.56, -.10, .28), (.30, -.10, .32), (-.90, -.20, .31), (.315, -.59, .26), (.70, -.16, .33), (.90, -.28, .29), (-.52, -.655, .25), (.66, -.64, .28))
    far = ((-.86, .10, .33), (-.78, .17, .27), (-.90, .22, .30), (-.70, .30, .34), (-.83, .36, .30), (-.72, .44, .27), (.42, .30, .34), (.52, .25, .28), (.55, .37, .36), (.66, .42, .30), (.47, .46, .31), (.70, .55, .27), (.58, .56, .33), (.92, .12, .31), (.94, .36, .28), (.82, .46, .33), (-.60, .15, .30), (.33, .42, .28), (-.62, .58, .29), (-.45, .66, .27), (.30, .66, .29), (.12, .69, .25))
    for i, (x, yy, h) in enumerate(near): _palm(m, x * .96, yy, G, h * .96, i + 3, 12, 6)
    for i, (x, yy, h) in enumerate(far): _palm(m, x * .93, yy * .93, G, h * .95, i + 30, 10, 5, both=False, dates=i % 3 == 0)
    for i in range(30): a, b, h = far[i % len(far)]; _puff(m, a + .09 * (rnd(i, 81) - .5), b - .03 - .05 * rnd(i, 82), G - .004, .030 + .018 * rnd(i, 83), ('pomegranate', 'olive', 'heroGarden', 'leaf')[i % 4], i, 1.1)
    for i in range(40): a = 2 * pi * i / 40 + .1; p = edge[(i * 44) // 40]; q = .955 + .05 * rnd(i, 93); (_puff(m, p[0] * q, p[1] * q, G - .012, .020 + .018 * rnd(i, 94), ('heroGarden', 'dry', 'olive', 'palmdark')[i % 4], i, .8, 6) if not (abs(p[0] + .1) < .28 and p[1] < 0) else None)
    for i in range(16): a = 2.4 * i; p = pool_(.085 + .02 * rnd(i, 91))[(i * 7) % 20]; (tuft(m, p[0], p[1], G, .018, i, 'heroGarden') if p[1] > .2 or abs(p[0] - bc[0]) > .3 else None)
    return _cull(m), 1536

# ---------------------------------------------------------------- the tower tombs
def _tomb(m, x, y, z, w, h, turn=0, kind=0, seed=0):
    """a tower of great stones on a stepped base, drawn in a little as it rises; over the door a niche with the founder at his feast"""
    with m.at(x, y, z, turn):
        q = lambda a, zz: _rect(a, a, zz); b = h * .12; s = [q(w * 1.34, -.05), q(w * 1.34, b * .34), q(w * 1.24, b * .34), q(w * 1.24, b * .67), q(w * 1.14, b * .67), q(w * 1.14, b), q(w * 1.02, b)]; f = .90; W = lambda t: w * (1 - (1 - f) * t); zt = lambda t: b + (h - b) * t
        mid = .47; rings = s + [q(w, zt(mid)), q(w * 1.06, zt(mid) + .008), q(w * 1.06, zt(mid) + .024), q(w * .965, zt(mid) + .028), q(w * f, zt(.93)), q(w * (f + .05), zt(.945)), q(w * (f + .13), zt(.965)), q(w * (f + .13), zt(.99)), q(w * .80, zt(.99)), q(w * .80, zt(.982))]
        mats = ['goldbig', 'heroDress', 'goldbig', 'heroDress', 'goldbig', 'heroDress', 'heroTower', 'heroDress', 'heroDress', 'heroDress', 'heroTower', 'heroDress', 'heroDress', 'heroDress', 'heroDress', 'heroDress']
        if kind == 1: mats[6] = None
        _loft(m, rings, mats, k=.34, cap='heroRoof')
        fy = lambda zz: -(w * (1 - (zz - b) / (h - b) * (1 - f)) + w * .01) / 2 - .003
        if kind == 1:   # the front is left open from the step to the string course: three other walls, then the painted chamber
            z0, z1, a, e = b, zt(mid), w * 1.02 / 2, w / 2; R = [(-a, -a, z0), (a, -a, z0), (a, a, z0), (-a, a, z0)]; T = [(-e, -e, z1), (e, -e, z1), (e, e, z1), (-e, e, z1)]
            for i in (1, 2, 3): j = (i + 1) % 4; m.face([R[i], R[j], T[j], T[i]], 'heroTower', k=.34)
            o = w * .36; zc = z1 - o - .035; A = [(px, pz) for px, pz in rarch(o * 2, zc - z0, 12)]; n = len(A)
            with m.at(0, -a + .002, z0): m.slab([(-a, 0), (a, 0), (e, z1 - z0), (-e, z1 - z0)], [A], .03, 'heroTower', k=.34, jamb='heroDress', edge=False)
            N = 12; c = zc - z0
            for i in range(N): a0, a1 = pi * i / N, pi * (i + 1) / N; m.face([(cos(t) * rr, -a - .003, z0 + c + sin(t) * rr) for t, rr in ((a0, o * 1.0), (a0, o * 1.17), (a1, o * 1.17), (a1, o * 1.0))], 'heroEnt', uv=[(i * .1, .38), (i * .1, .64), (i * .1 + .1, .64), (i * .1 + .1, .38)])
            d = w * .46; y0, y1 = -a + .03, -a + .03 + d; X = o * 1.0; m.face([(-X, y0, z0 + .002), (X, y0, z0 + .002), (X, y1, z0 + .002), (-X, y1, z0 + .002)], 'heroPave', k=.16); _quad(m, (-X, y1, z0), (X, y1, z0), (X, y1, z1 - .03), (-X, y1, z1 - .03), 'heroLoculi', 0, 1, 0, 1); _quad(m, (-X, y0, z0), (-X, y1, z0), (-X, y1, z1 - .03), (-X, y0, z1 - .03), 'heroLoculi', 0, .8, 0, 1); _quad(m, (X, y1, z0), (X, y0, z0), (X, y0, z1 - .03), (X, y1, z1 - .03), 'heroLoculi', 0, .8, 0, 1)
            H = (z1 - z0) * .70
            for px in (-X * .93, -X * .34, X * .34, X * .93): _col(m, px, y1 - .016, z0, H, .0135, '#b2402f', 'heroGilt', 8)
            _entab(m, [(-X, y1 - .012), (X, y1 - .012)], z0 + H, .034, .014, two=False)
            m.box(0, y1 - .066, z0, X * .86, .060, .055, 'frieze', 'heroDress', k=.07, bev=.004); _feast(m, 0, y1 - .066, z0 + .055, .9)
            for s in (-1, 1): m.box(s * X * .80, y0 + .05, z0, .032, .032, .034, 'heroDress', k=.1); m.lathe(s * X * .80, y0 + .05, z0 + .034, [(.008, 0), (.006, .03), (.018, .044), (.018, .052), (0, .052)], 7, 'gilt', k=.1); _puff(m, s * X * .80, y0 + .05, z0 + .084, .011, '#ffb23a', 1, 1.7, 6)
        else:
            dw, dh = w * .24, (h - b) * .225; yy = fy(b) ; m.box(0, yy, b, dw * 1.7, .026, dh * 1.12, 'heroDress', k=.16); _quad(m, (-dw / 2, yy - .015, b), (dw / 2, yy - .015, b), (dw / 2, yy - .015, b + dh), (-dw / 2, yy - .015, b + dh), 'heroBronze'); m.box(0, yy, b + dh * 1.12, dw * 2.1, .044, .014, 'heroDress', k=.1); m.face([(-dw, yy - .016, b + dh * 1.12 + .014), (dw, yy - .016, b + dh * 1.12 + .014), (0, yy - .016, b + dh * 1.42)], 'frieze', k=.06); [m.tube([(s * dw, yy - .014, b + dh * 1.12 + .016), (0, yy - .014, b + dh * 1.42)], .006, 'heroDress', 4) for s in (-1, 1)]
            _steps(m, 0, -w * .67 - .045, -.02, dw * 1.6, 4, (b + .02) / 4, .040)
        m.box(w * .12, w * .12, zt(.982), w * .40, w * .36, h * .040, 'heroTower', 'heroRoof', k=.3); m.box(w * .12, w * .12, zt(.982) + h * .040, w * .46, w * .42, .012, 'heroDress', k=.2)
        # the niche over it, with its balcony
        zz = zt(.60); nw = w * .44; nh = (h - b) * .18; yy = fy(zz) + .002; r = nw / 2
        with m.at(0, yy - .020, zz): m.slab(rect(-nw * .74, -.02, nw * .74, nh + r * .5), [rarch(nw, nh - r * .55, 8)], .020, 'heroDress', k=.2, edge=False, back=None); pts = [p for p in rarch(nw, nh - r * .55, 8)]; m.face([(px, .018, pz) for px, pz in pts][::-1] if 0 else [(px, .018, pz) for px, pz in [pts[0]] + [pts[-1]] + pts[-2:0:-1]], '#8a3326', k=.1); [_quad(m, *(lambda e: [(s * nw * .74, 0 if s > 0 else .022, -.02), (s * nw * .74, .022 if s > 0 else 0, -.02), (s * nw * .74, .022 if s > 0 else 0, nh + r * .5), (s * nw * .74, 0 if s > 0 else .022, nh + r * .5)])(0), 'heroDress') for s in (-1, 1)]
        m.box(0, yy - .030, zz + nh + r * .5, nw * 1.66, .060, .016, 'heroDress', k=.1, bev=.004); m.box(0, yy - .040, zz - .030, nw * 1.6, .085, .020, 'heroDress', k=.1); m.box(0, yy - .030, zz - .050, nw * 1.3, .060, .020, 'frieze', k=.06); m.box(0, yy - .040, zz - .010, nw * .96, .046, .030, 'frieze', k=.05); _feast(m, 0, yy - .040, zz + .020, nw / .20)
        for k in (0, 1, 3):   # slits that light the stair
            with m.at(0, 0, 0, k * pi / 2):
                for t, px in ((.25, .0), (.76, .28), (.76, -.28), (.25, .34), (.25, -.34)):
                    if (k == 0 and (t < .3 and (kind == 1 or abs(px) < .1))) or (k and px == 0 and t > .5): continue
                    g = fy(zt(t)) + .001; m.box(px * w, g, zt(t) - .012, w * .085, .012, w * .24, 'heroDress', k=.1); m.box(px * w, g - .004, zt(t), w * .042, .009, w * .17, DARK)
def _feast(m, x, y, z, k=1):
    """a citizen lying on a couch with a cup, a wife seated at the foot: the scene the tombs carve over their doors"""
    with m.at(x, y, z, 0, k): m.tube([(-.060, 0, .012), (.0, 0, .016), (.045, 0, .020)], .014, 'heroDress', 6, r1=.015); m.tube([(.045, 0, .020), (.055, -.004, .052)], .015, 'heroDress', 6, r1=.011); _puff(m, .057, -.004, .060, .0095, 'heroDress', 1, 1, 6); m.lathe(-.064, .004, .004, [(.014, 0), (.010, .030), (.004, .040), (.0085, .046), (0, .060)], 6, 'heroDress', k=.1)
_HERO.update({'heroTower': lambda: tx.ashlar(512, '#e3b06a', '#996633', 6, .2, 361), 'heroInner': lambda: tx.ashlar(512, '#d0935a', '#99683a', 6, .14, 362)})
def tombs():
    _ready(); m = Model('tombs'); m.smooth = 53
    e1 = oval(.93, .70, 30, 0, 0, 0, .10, 3); _plate(m, e1, .055, 'sandfloor', 'rock', 1.07, 1, .5)
    with m.at(-.07, .17, .055): e2 = oval(.80, .44, 26, 0, 0, 0, .13, 6); _plate(m, e2, .085, 'sandfloor', 'rock', 1.10, 3, .45)
    with m.at(-.10, .28, .14): e3 = oval(.60, .25, 22, 0, 0, 0, .13, 8); _plate(m, e3, .07, 'sandfloor', 'rock', 1.12, 5, .45)
    _tomb(m, -.17, .24, .215, .315, 1.06, .0, 1, 1)
    _tomb(m, -.66, .20, .145, .245, .70, .10, 0, 2); _tomb(m, .28, .30, .215, .225, .78, -.08, 0, 3); _tomb(m, .575, .415, .050, .19, .60, .06, 0, 4)
    # the low temple-tomb
    with m.at(.62, .06, .060, -.16):
        w, d, h = .38, .40, .215; B = []
        for i in range(3): q = .09 - .03 * i; B += [_rect(w + q, d + q, .018 * i, 0, 0), _rect(w + q, d + q, .018 * (i + 1), 0, 0)]
        _loft(m, B, ['heroDress'] * 5, k=.3, cap='paving'); z = .054; m.box(0, .055, z, w - .02, d - .13, h, 'heroTower', k=.3); _steps(m, 0, -d / 2 - .045 - .070, 0, .17, 3, .018, .035); f = .055 - (d - .13) / 2 - .002
        _quad(m, (-.050, f, z), (.050, f, z), (.050, f, z + .165), (-.050, f, z + .165), 'heroBronze')
        for s in (-1, 1): m.box(s * .060, f - .002, z, .020, .020, .170, 'frieze', k=.06); m.box(s * .128, f, z + .050, .050, .010, .075, DARK); m.box(s * .128, f - .002, z + .128, .068, .016, .010, 'heroDress', k=.1); m.box(s * .128, f - .002, z + .040, .068, .016, .010, 'heroDress', k=.1)
        m.box(0, f - .004, z + .170, .165, .034, .016, 'heroDress', k=.1)
        for px in (-.165, -.062, .062, .165): _col(m, px, -d / 2 + .030, z, h, .0165, 'heroShaft', 'heroCap', 9, True)
        for s in (-1, 1): [m.box(s * (w / 2 - .010), yy, z, .010, .026, h, 'heroDress', k=.2) for yy in (-.06, .055, .17)]
        a, b0, b1 = w / 2 - .008, -d / 2 + .014, d / 2 - .010; _mould(m, [(-a, b0), (a, b0), (a, b1), (-a, b1)], [(.004, z + h, 0, 'heroEnt'), (.004, z + h + .028, .66, 'heroEnt'), (.024, z + h + .037, .85, 'heroEnt'), (.024, z + h + .046, 1, 'heroDress'), (-.02, z + h + .046, None, None)], .09, True); a += .024; b0 -= .024; b1 += .024; zz = z + h + .0455; R = zz + .095
        for s in (-1, 1): g = [(s * a, b0, zz), (s * a, b1, zz), (0, b1, R), (0, b0, R)]; m.face(g if s > 0 else g[::-1], 'redtile', k=.24); [m.tube([(s * a, yy, zz + .004), (0, yy, R + .002)], .0085, 'heroDress', 5, k=.1) for yy in (b0 + .008, b1 - .008)]; g = [(-a * .9, s * (b1 - b0) / 2 + (b0 + b1) / 2 - s * .018, zz), (a * .9, s * (b1 - b0) / 2 + (b0 + b1) / 2 - s * .018, zz), (0, s * (b1 - b0) / 2 + (b0 + b1) / 2 - s * .018, R - .006)]; m.face(g if s < 0 else g[::-1], 'frieze', k=.1); m.lathe(s * a * .97, b0 + .010, zz + .004, [(.013, 0), (.018, .014), (0, .05)], 6, 'heroDress', k=.1)
        m.lathe(0, b0 + .010, R, [(.013, 0), (.020, .016), (0, .06)], 6, 'heroDress', k=.1)
    # a tomb cut into the ground: steps down to a painted door
    with m.at(-.40, -.36, .055, .05):
        for s in (-1, 1): m.box(s * .088, .0, 0, .030, .20, .060, 'goldbig', 'heroDress', k=.2)
        m.box(0, .085, 0, .206, .045, .165, 'heroTower', 'heroDress', k=.2); m.box(0, .078, .165, .24, .070, .020, 'heroDress', k=.1, bev=.005); _quad(m, (-.042, .0615, .004), (.042, .0615, .004), (.042, .0615, .125), (-.042, .0615, .125), 'heroBronze'); m.box(0, .060, .126, .125, .020, .014, 'heroDress', k=.1); [m.box(s * .052, .061, 0, .018, .014, .126, 'frieze', k=.05) for s in (-1, 1)]; m.box(0, -.02, .001, .144, .16, .004, 'paving', k=.2)
    # the way up, people bringing offerings, trees and stones
    for i in range(5): m.box(-.17 + .012 * sin(i * 2), -.345 + .030 * i - .02, .050, .26 - .012 * i, .05, .020 + .018 * i, 'heroDress', k=.2)
    for i in range(5): m.box(-.17, -.02 + .024 * i - .045, .135, .24 - .008 * i, .045, .020 + .014 * i, 'heroDress', k=.2)
    for i, (x, y, z, c, t, l) in enumerate(((-.20, -.13, .140, 1, 3.1, 'gilt'), (-.12, -.16, .140, 0, 3.0, None), (-.15, -.43, .055, 5, 3.3, 'adobered'), (-.08, -.47, .055, 1, 3.0, None), (-.22, -.50, .055, 2, 3.2, 'gilt'), (.40, -.36, .055, 3, 2.4, None), (.47, -.33, .055, 1, 2.6, None), (.53, -.38, .055, 4, 2.2, 'silkred'), (-.44, -.56, .055, 2, 3.0, None), (-.60, -.03, .14, 3, .6, None), (.14, -.02, .14, 1, -.6, None))): _folk(m, x, y, z, .135, c, t, True, l)
    for i in range(15):   # the procession way
        t = i / 14; x, y = -.17 + .10 * (1 - t) ** 2 + .02 * sin(i * 2), -.655 + .29 * t; w = .060 + .012 * rnd(i, 98); [m.face([(x + a * .066 - w * .48, y - .009, .0575), (x + a * .066 + w * .46, y - .010 + .003 * a, .0575), (x + a * .066 + w * .44, y + .009, .0575), (x + a * .066 - w * .46, y + .010, .0575)], ('paving', 'goldworn', 'heroDress')[(i + a) % 3], k=.13) for a in (-1, 0, 1)]
    for i in range(0, 12, 2): a = pi + .25 + (pi - .5) * i / 11; _puff(m, .84 * cos(a), .60 * sin(a), .052, .020 + .016 * rnd(i, 99), ('olive', 'dry', 'heroGarden')[i % 3], i, .8, 6) if abs(cos(a) + .12) > .16 else None
    _camel(m, .10, -.50, .055, .15, 1.15, 'silkpurple'); donkey(m, .36, -.53, .055, .2, 1.4, 'silkgold')
    with m.at(.19, -.26, .055): m.box(0, 0, 0, .085, .085, .018, 'heroDress', k=.1); m.box(0, 0, .018, .060, .060, .075, 'goldpale', k=.14); m.box(0, 0, .093, .080, .080, .020, 'heroDress', k=.1, bev=.006); _puff(m, 0, 0, .112, .020, '#ff9f2e', 1, 1.7)
    for i, (x, y, z, h) in enumerate(((-.82, -.10, .05, .38), (-.74, -.23, .05, .30), (.84, -.20, .05, .33), (.86, .22, .05, .36))): _palm(m, x, y, z, h, i + 50, 11, 5, both=True)
    for i in range(34):
        a = i * 2.399; k = rnd(i, 95); R = .78 + .2 * k; x, y = cos(a) * .95 * R, sin(a) * .70 * R
        if -.35 < x < .6 and y < -.3: continue
        boulder(m, x, y, .045, .022 + .045 * rnd(i, 96) ** 2, ('rock', 'rockpale', 'rock')[i % 3], i) if i % 3 else tuft(m, x, y, .055, .022, i)
    for i in range(26):   # broken ledges along the two shelves of rock
        a = pi + pi * (i % 13 + .5) / 13; up = i >= 13; c, rx, ry, zz = ((-.10, .28), .61, .255, .135) if up else ((-.07, .17), .81, .445, .060); x, y = c[0] + cos(a) * rx, c[1] + sin(a) * ry
        if (abs(x + .17) < .17 and not (up and y > .1)) or (x > .36 and not up) or (-.52 < x < -.28 and not up) or (up and abs(x + .17) < .2): continue
        r = .035 + .035 * rnd(i, 97); m.lathe(x, y, zz - .01, [(r * 1.1, 0), (r * 1.05, r * .7), (r * .7, r * 1.15), (0, r * 1.2)], 7, ('rock', 'rockpale', 'rockrose')[i % 3], k=.3, plan=lambda a, i=i: 1 + .22 * sin(a * 2 + i) + .12 * sin(a * 3 + i * 2))
    return _cull(m), 1536
