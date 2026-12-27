"""Pictures for the Babylon map: scenes staged with the map's own models, lit and rendered in Blender's Cycles, then graded here.
python3 scenes.py <walls folder> <out folder> <scale 0..1> [names]      needs: pip install bpy pillow numpy"""
import math, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'models'))
import bpy, kit, models, numpy as np
from PIL import Image, ImageFilter
from mathutils import Vector
R = random.Random
BIG, CARD, COVER = (1920, 1080), (960, 640), (1200, 675)
# light: sky top, sky low, haze, sun colour, sun strength, sun (turn, height) in degrees, fill strength, haze start and end, exposure
LIGHT = {
    'dusk': ('#141a4e', '#f0a468', '#c98a6c', (1, .58, .3), 5.2, (-62, 13), .75, 9, 60, 1.12), 'dawn': ('#5f8fd0', '#ffe2b0', '#eccfa6', (1, .86, .62), 5.0, (-48, 27), 1.0, 12, 80, 1.05),
    'day': ('#3c79c8', '#cfe2ee', '#d3d6cf', (1, .93, .8), 5.2, (-40, 50), 1.0, 16, 110, 1.0), 'noon': ('#2f6fc4', '#e6e6d6', '#dcd2b8', (1, .95, .84), 5.6, (28, 62), 1.0, 16, 100, 1.0),
    'dust': ('#7a5232', '#c8965a', '#b88650', (1, .7, .42), 1.9, (-50, 30), .9, 3, 26, .92), 'storm': ('#3a4658', '#b3ab9a', '#98907f', (.95, .92, .9), 2.6, (-30, 45), 1.5, 8, 60, 1.15),
    'night': ('#050a22', '#1d3466', '#182b55', (.55, .7, 1), 1.7, (40, 38), .5, 10, 70, 1.25), 'gold': ('#c4803e', '#ffd890', '#f0b468', (1, .72, .38), 5.5, (-66, 17), .8, 8, 56, 1.05),
}
class Stage:
    def __init__(st, light): st.s = kit.reset(); st.light = LIGHT[light]; st.sh = kit.Shape(); st.obs = {}
    def put(st, name, x, y, turn=0, k=1, z=0):
        if name not in st.obs: st.obs[name] = kit.to_object(models.MODELS[name][0](), name); o = st.obs[name]
        else: o = st.obs[name].copy(); bpy.context.collection.objects.link(o)
        o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(turn)); o.scale = (k,) * 3; return st
    def palms(st, seed, n, x0, x1, y0, y1, h=(.9, 1.4), k=1.25, clear=()):
        r = R(seed)
        for _ in range(n):
            x, y = r.uniform(x0, x1), r.uniform(y0, y1)
            if not any(math.hypot(x - a, y - b) < c for a, b, c in clear): st.sh.palm(x, y, 0, r.uniform(*h), r, k)
        return st
    def houses(st, seed, n, x0, x1, y0, y1, clear=()):
        r = R(seed); done = []
        for _ in range(n * 6):
            x, y = r.uniform(x0, x1), r.uniform(y0, y1)
            if len(done) >= n or any(math.hypot(x - a, y - b) < .85 for a, b in done) or any(math.hypot(x - a, y - b) < c for a, b, c in clear): continue
            done.append((x, y)); st.sh.house(x, y, 0, r.uniform(.5, .75), r.uniform(.5, .7), r.uniform(.4, .6), r, r.choice([0, .1, -.12, 1.57]), r.choice(['plaster', 'plaster2', 'plaster3']))
        return st
    def fields(st, x0, x1, y0, y1, seed, w=.8):
        r = R(seed); x = x0
        while x < x1: v = r.uniform(.6, 1.2) * w; st.sh.box(x + v / 2, (y0 + y1) / 2, 0, v * .92, y1 - y0, .05, r.choice(['crop', 'gold crop', 'crop', 'gold crop', 'sesame', 'earth2'])); x += v
        return st
    def people(st, seed, n, x0, x1, y0, y1, z=0, k=1.3):
        r = R(seed); [st.sh.person(r.uniform(x0, x1), r.uniform(y0, y1), z, r, k) for _ in range(n)]; return st
    def ground(st, mat='earth', z=-.005): st.plane(0, 60, 400, 260, z, kit.material(mat)); return st
    def plane(st, x, y, w, d, z, m): bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (w, d, 1); bpy.ops.object.transform_apply(location=True, scale=True, rotation=False); o.data.materials.append(m); return o
    def water(st, x, y, w, d, z=.012, col='#123f86', rough=.06, bump=.16):
        m = bpy.data.materials.new('water'); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = kit.lin(col); b.inputs['Roughness'].default_value = rough
        n, u, c, p = (t.nodes.new(q) for q in ('ShaderNodeTexNoise', 'ShaderNodeBump', 'ShaderNodeTexCoord', 'ShaderNodeMapping')); p.inputs['Scale'].default_value = (1.2, 4.5, 1); n.inputs['Scale'].default_value = 1.6; n.inputs['Detail'].default_value = 5
        t.links.new(c.outputs['Object'], p.inputs[0]); t.links.new(p.outputs[0], n.inputs['Vector']); t.links.new(n.outputs[0], u.inputs['Height']); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .12; t.links.new(u.outputs[0], b.inputs['Normal']); st.plane(x, y, w, d, z, m); return st
    def lamp(st, x, y, z, e=30, col=(1, .5, .18), r=.1): L = bpy.data.lights.new('l', 'POINT'); L.energy = e; L.color = col; L.shadow_soft_size = r; o = bpy.data.objects.new('l', L); o.location = (x, y, z); bpy.context.collection.objects.link(o); return st
    def shoot(st, out, size, eye, at, lens=35, scale=1, sky=None, samples=40):
        s = st.s; top, low, haze, sc, se, (sa, sh), fill, h0, h1, ex = st.light
        if st.sh.v: kit.to_object(st.sh, 'extra')
        L = bpy.data.lights.new('sun', 'SUN'); L.energy = se; L.angle = .02; L.color = sc; o = bpy.data.objects.new('sun', L); a, e = math.radians(sa), math.radians(sh); d = Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
        w = bpy.data.worlds.new('sky'); s.world = w; w.use_nodes = True; t = w.node_tree; g, x, ramp = t.nodes.new('ShaderNodeTexCoord'), t.nodes.new('ShaderNodeSeparateXYZ'), t.nodes.new('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'], x.inputs[0]); t.links.new(x.outputs[2], ramp.inputs[0]); ramp.color_ramp.elements[0].color = kit.lin(low); ramp.color_ramp.elements[1].color = kit.lin(top); ramp.color_ramp.elements[1].position = .55; t.links.new(ramp.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = fill
        cam = bpy.data.cameras.new('c'); cam.lens = lens; co = bpy.data.objects.new('c', cam); co.location = eye; co.rotation_euler = (Vector(at) - Vector(eye)).to_track_quat('-Z', 'Y').to_euler(); cam.clip_end = 500; bpy.context.collection.objects.link(co); s.camera = co
        r = s.render; r.resolution_x, r.resolution_y = [int(v * scale) for v in size]; r.film_transparent = True; r.image_settings.color_mode = 'RGBA'; s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.max_bounces = 4
        tmp = out + '.tmp.png'; r.filepath = os.path.abspath(tmp); bpy.ops.render.render(write_still=True); im = np.asarray(Image.open(tmp).convert('RGBA'), 'f4') / 255
        # how far away each part is, for the haze
        m = bpy.data.materials.new('far'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); cd, mp, em, ou = (t.nodes.new(q) for q in ('ShaderNodeCameraData', 'ShaderNodeMapRange', 'ShaderNodeEmission', 'ShaderNodeOutputMaterial')); mp.inputs['From Min'].default_value = h0; mp.inputs['From Max'].default_value = h1; t.links.new(cd.outputs['View Distance'], mp.inputs[0]); t.links.new(mp.outputs[0], em.inputs[0]); t.links.new(em.outputs[0], ou.inputs[0])
        s.view_layers[0].material_override = m; s.cycles.samples = 4; s.cycles.use_denoising = False; s.view_settings.view_transform = 'Raw'; bpy.ops.render.render(write_still=True); far = np.asarray(Image.open(tmp).convert('RGB'), 'f4')[..., :1] / 255; os.remove(tmp)
        H, W = im.shape[:2]; c = lambda h: np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], 'f4')
        eyeline = .5 * H - math.tan(math.asin(max(-.9, min(.9, (at[2] - eye[2]) / (Vector(at) - Vector(eye)).length)))) * lens / 36 * W * -1; v = np.clip((np.arange(H)[:, None, None] + .5) / max(1, eyeline), 0, 1) ** 1.5; back = c(top) * (1 - v) + c(low) * v; back = np.repeat(back, W, 1)
        n = cloud(W, H, 7); band = np.clip(1 - abs(np.arange(H)[:, None] / max(1, eyeline) - .62) / .5, 0, 1); q = (np.clip((n - .52) * 4, 0, 1) * band * .5)[..., None]; back = back * (1 - q) + (c(low) * .55 + np.array(sc, 'f4') * .45) * q
        if sky: back = sky(back, W, H)
        rgb, al = im[..., :3], im[..., 3:]; f = far ** .75 * .92; rgb = rgb * (1 - f) + c(haze) * f; pic = rgb * al + back * (1 - al)
        pic = np.clip(pic * ex, 0, 1); lum = pic.mean(2, keepdims=True); pic = np.clip(lum + (pic - lum) * 1.14, 0, 1); pic = pic * pic * (3 - 2 * pic) * .35 + pic * .65
        X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); pic *= (1 - .34 * np.clip((X * X + Y * Y) / 2, 0, 1) ** 1.4)[..., None]; pic += np.random.default_rng(1).normal(0, .007, (H, W, 1))
        Image.fromarray((np.clip(pic, 0, 1) * 255 + .5).astype('u1')).save(out, quality=86, method=6); print(os.path.basename(out), os.path.getsize(out) // 1024, 'KB', flush=True)
def cloud(W, H, seed):
    g = np.random.default_rng(seed); o = np.zeros((H, W), 'f4'); a, t = 1, 0
    for k in range(5): n = Image.fromarray((g.random((3 * 2 ** k + 2, 3 * 2 ** k + 2)) * 255).astype('u1')).resize((W, H), Image.BICUBIC); o += np.asarray(n, 'f4') / 255 * a; t += a; a *= .5
    return o / t
def disc(x, y, r, col, glow=5):
    def f(b, W, H): X, Y = np.meshgrid(np.arange(W), np.arange(H)); d = np.hypot(X - x * W, Y - y * H) / (r * W); q = np.clip((1.04 - d) * 14, 0, 1)[..., None]; h = (np.clip(1 - d / glow, 0, 1) ** 2.4 * .55)[..., None]; c = np.array(col, 'f4'); return b * (1 - q) * (1 - h) + c * h * (1 - q) + c * q
    return f
def stars(x, y, r):
    m = disc(x, y, r, (.95, .95, .88), 7)
    def f(b, W, H):
        g = np.random.default_rng(4); n = 420; X, Y, a = g.integers(0, W - 1, n), g.integers(0, int(H * .7), n), g.random(n) ** 3 * .9; b = b.copy(); b[Y, X] = b[Y, X] + a[:, None]; return m(b, W, H)
    return f
# leaves are painted lighter for the small models on the board; close up they are their own grey green
kit.PAINT.update({'brass': ('wash', '#b98f45', '#8a6528', 3), 'frond': ('wash', '#5f7d3c', '#43602c', 5), 'frond2': ('wash', '#84904c', '#5f7338', 5), 'frondback': ('wash', '#4c6832', '#385226', 5), 'leaf': ('wash', '#58783e', '#3d5a2c', 7), 'canal': ('wash', '#1d5a88', '#174a76', 2.2)})
S = {}
def scene(f): S[f.__name__] = f; return f
def city(light, seed=3):  # the gate, the street and the tower behind, across a canal
    st = Stage(light); st.ground().put('ishtar', 0, 0, 0, 1.35).put('etemenanki', 6.2, 8.2, 8, 1.75).put('gardens', -6.6, 6.2, -12, 1.35); C = [(0, 0, 4.2), (6.2, 7.6, 5.4), (-6.6, 6.2, 3.4)]
    st.houses(seed, 34, -15, 15, 1.5, 17, C); st.palms(seed + 1, 42, -16, 16, 1, 16, clear=C); return st
@scene
def title(o, k): st = city('dusk'); st.water(0, -7.6, 80, 4.6).palms(5, 13, -13, -4.4, -4.9, -3.3, (1.2, 1.8), 1.5).palms(6, 11, 4.4, 13, -4.9, -3.3, (1.2, 1.8), 1.5).put('boats', 3.6, -7.2, 20, .8).lamp(0, -2.9, .5, 40).people(8, 14, -1, 1, -4.6, -2.6); st.shoot(o, BIG, (-3.4, -16, 2.0), (1.1, 0, 2.55), 32, k, disc(.13, .5, .022, (1, .86, .6), 9))
@scene
def cover(o, k): st = city('dusk'); st.water(0, -7.2, 80, 4.2).palms(5, 9, -9, -3.8, -4.7, -3.3, (1.2, 1.7), 1.5).palms(6, 9, 3.8, 9, -4.7, -3.3, (1.2, 1.7), 1.5).lamp(0, -2.9, .5, 40).people(8, 12, -1, 1, -4.6, -2.6); st.shoot(o, COVER, (-2.0, -14.6, 2.0), (1.5, 0, 2.5), 32, k)
@scene
def victory(o, k): st = city('dawn', 9); st.palms(5, 8, -9, -4, -7, -4, (1.2, 1.7), 1.4).palms(6, 8, 4, 9, -7, -4, (1.2, 1.7), 1.4).people(8, 60, -.9, .9, -8.5, -2.4, k=1.45).people(18, 18, -3.6, 3.6, -7, -4, k=1.4).put('flock', -5.6, -7.6, 10, .7).put('stall', 3.3, -5.4, -20, .9).put('stall', -3.2, -5.2, 24, .9); st.shoot(o, BIG, (1.5, -15, 2.7), (1.1, 0, 2.5), 32, k)
@scene
def defeat(o, k): st = city('dust', 12); st.people(8, 4, -1.4, 2, -5.6, -4); st.shoot(o, BIG, (-4.4, -15.4, 2.0), (1.1, 0, 2.5), 32, k)
@scene
def flood(o, k): Stage('storm').ground().water(0, 0, 120, 160, .16, '#6b5232', .12, .3).put('village', -1.9, 1.4, 10, 1.2).put('village', 3.1, 3.4, -30, 1.3).put('house', .9, -.9, 14, .8).palms(3, 34, -9, 9, -.5, 13).put('boats', -.6, -2.4, 30, .6, .16).shoot(o, CARD, (-2.4, -6.4, 2.3), (.3, 1, .5), 32, k)
@scene
def raiders(o, k): st = Stage('night'); st.ground().put('castle', 0, 2.4, -14, 1.7).palms(3, 14, -8, 8, 3.5, 9, clear=[(0, 2.4, 3)]).people(4, 16, -2.4, -.6, -3.6, -2.4, k=1.5).lamp(-1.5, -2.9, .3, 60).lamp(-.5, -.6, .35, 9); st.sh.cone(-1.5, -2.9, 0, .1, .22, 'fire') if hasattr(st.sh, 'cone') else st.sh.cyl(-1.5, -2.9, 0, .09, .2, 'fire', 7, .01); st.shoot(o, CARD, (-3.2, -7.4, 1.7), (-.3, 0, 1.0), 34, k, stars(.78, .2, .018))
@scene
def harvest(o, k): st = Stage('gold'); st.ground('earth2').water(.2, 6, 1.5, 40).fields(-11, -.9, -4, 3, 1).fields(1.3, 12, -4, 3, 2).fields(-11, -.9, 3.6, 10, 3).fields(1.3, 12, 3.6, 10, 4); [st.sh.palm(x, -4 + i * 1.05, 0, R(i).uniform(1, 1.5), R(i + 50), 1.35) for i in range(16) for x in (-.8, 1.2)]; st.put('village', 4.6, 12.5, 20, 1.4).put('farm', -5, 12, 0, 1.2).people(4, 16, -4.4, -1.4, -3.4, 2, .05, 1.35); st.shoot(o, CARD, (-2.6, -7.6, 2.5), (.1, 2, .5), 30, k)
@scene
def boats(o, k): st = Stage('dawn'); st.ground().water(0, -3.4, 90, 6.6).put('boats', -.8, -2.2, 0, 1.15).put('boats', 3.6, -4.4, 200, 1.0); st.sh.box(0, .55, 0, 30, 1.2, .22, 'brick', top='pave'); st.people(3, 26, -4, 4, .2, .9, .22, 1.35); [st.sh.jars(x, .3, .22, 5, R(int(x * 7) + 90), 1.6) for x in (-2.6, -1.3, .4, 1.9, 3.1)]; st.put('khan', -1.8, 3.4, 0, 1.15).put('town', 4.2, 4.6, 10, 1.4).palms(5, 16, -9, 10, 5, 10).shoot(o, CARD, (-2.8, -7.4, 1.7), (.2, 0, .55), 32, k)
@scene
def wall(o, k): Stage('day').ground().put('ishtar', 0, 0, 0, 1.6).people(3, 24, -.9, .9, -6.6, -2.4, k=1.35).shoot(o, CARD, (-1.5, -6.0, .8), (.35, 0, 2.3), 26, k)
@scene
def isin(o, k): Stage('dawn').ground().put('isin', 0, 0, 0, 1.6).palms(3, 18, -9, 9, 3.4, 9).houses(4, 9, -9, 9, 4, 9).shoot(o, CARD, (-2.2, -5.6, 1.7), (.1, 0, .7), 30, k)
@scene
def wheel(o, k): Stage('day').ground('earth2', .055).put('noria', 0, 0, -8, 1.7).water(0, -3.6, 60, 5.9, .11, '#1d5a86').fields(-10, 10, 4, 10, 5).palms(3, 22, -10, 10, 3, 11).shoot(o, CARD, (-2.6, -5.8, 1.6), (0, 0, .85), 31, k)
@scene
def gates(o, k): st = city('dawn', 21); st.palms(5, 7, -8, -4, -8, -4, (1.2, 1.7), 1.4).palms(6, 7, 4, 8, -8, -4, (1.2, 1.7), 1.4); r = R(2); [st.sh.person(x * .34 - 2.2, -8.6 - y * .42, 0, r, 1.7, r.choice(['cloth1', 'cloth3'])) for x in range(14) for y in range(4) if not 5 < x < 8]; [st.sh.box(x * .34 - 2.12, -8.6 - y * .42, 0, .012, .012, .5, 'wood') for x in range(14) for y in range(4) if not 5 < x < 8]; st.shoot(o, CARD, (-.4, -14.6, 1.6), (.9, 0, 2.2), 32, k)
@scene
def moon(o, k): kit.PAINT['canal'] = ('flat', '#0d2450'); st = Stage('night'); st.ground().put('seleucia', 0, .8, 0, 1.5).water(0, -4.2, 90, 5.6, .03, '#0d2450').put('town', -5.5, 5.8, 0, 1.4).put('town', 4.6, 6.4, 30, 1.4).palms(3, 16, -9, 9, 4, 9); [st.lamp(x, 1.1, .5, 14) for x in (-1.9, -.4, 1.4, 2.2)]; st.shoot(o, CARD, (-2.4, -6.8, 2.0), (.1, 0, .7), 31, k, stars(.73, .2, .032))
@scene
def monastery(o, k): Stage('gold').ground('earth2').put('monastery', 0, 0, 14, 1.7).palms(3, 14, -9, 9, 3.4, 10).fields(-10, 10, 5, 11, 7).shoot(o, CARD, (-2.6, -5.8, 1.7), (.1, 0, .7), 31, k)
@scene
def arch(o, k): Stage('dusk').ground().put('taqkasra', 0, 0, 0, 1.6).palms(3, 14, -10, 10, 5, 11).people(4, 14, -1.6, 1.6, -3.4, -1.8, k=1.9).shoot(o, CARD, (-2.9, -6.2, 1.1), (.1, 0, 1.25), 30, k, disc(.12, .53, .024, (1, .86, .6), 8))
@scene
def barrage(o, k): st = Stage('day'); st.ground().water(0, 0, 11.2, 200, .06, '#2a5d86', .07, .25); [st.put('barrage', x, 0, 0, 1.2, .2) for x in (-6.14, 0, 6.14)]; st.palms(3, 26, -14, -6.4, -5, 12).palms(5, 26, 6.4, 14, -5, 12).put('boats', 1.4, -4.2, 40, .6, .06).shoot(o, CARD, (-4.4, -7.8, 3.0), (.3, .5, .4), 30, k)
@scene
def nippur(o, k): Stage('noon').ground(z=.03).put('nippur', 0, 0, 0, 1.7).houses(5, 16, -10, 10, 4.6, 11).palms(3, 14, -10, 10, 4, 10).shoot(o, CARD, (-2.8, -6.6, 2.5), (.1, 0, .8), 30, k)
def statue(o, k):  # one glazed tower of the gate on a brass plinth: the figure that stands on the shelf in the game's own panels
    st = Stage('day'); q = st.sh; g = 'gold'
    for r, z, h in ((.98, 0, .16), (.92, .16, .05), (.82, .21, .16), (.76, .37, .05)): q.cyl(0, 0, z, r, h, 'brass', 64)
    w, h, z = .84, 2.3, .42; q.box(0, 0, z, w + .1, w + .1, .07, g)
    for i in range(4): a = i * math.pi / 2; f = lambda u, v: (u * math.cos(a) + w / 2 * math.sin(a), u * math.sin(a) - w / 2 * math.cos(a), z + .07 + v); q.poly([f(-w / 2, 0), f(w / 2, 0), f(w / 2, h), f(-w / 2, h)], 'tower', [(0, 0), (1, 0), (1, 1), (0, 1)])
    q.box(0, 0, z + h + .05, w + .09, w + .09, .07, g, top='roof', skip=''); q.rows(0, 0, z + h + .12, w + .04, w + .04, .26, 'lapis2', mw=.21, mt=.1, cap=g); q.box(0, 0, z + h + .12, .4, .4, .2, 'lapis', top='roof'); q.rows(0, 0, z + h + .32, .4, .4, .13, 'lapis2', mw=.11, mt=.06, cap=g)
    kit.to_object(q); s = st.s
    for e, c, rot in ((4.2, (1, .86, .66), (.8, .1, -.75)), (1.2, (.55, .7, 1), (1.0, 0, 1.3))): L = bpy.data.lights.new('l', 'SUN'); L.energy = e; L.color = c; b = bpy.data.objects.new('l', L); b.rotation_euler = rot; bpy.context.collection.objects.link(b)
    y = bpy.data.worlds.new('y'); s.world = y; y.use_nodes = True; y.node_tree.nodes['Background'].inputs[0].default_value = (.5, .55, .7, 1); y.node_tree.nodes['Background'].inputs[1].default_value = .55
    c = bpy.data.cameras.new('c'); c.type = 'ORTHO'; c.ortho_scale = 3.95; b = bpy.data.objects.new('c', c); b.location = (-4, -7, 3.6); b.rotation_euler = (Vector((0, 0, 1.56)) - b.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(b); s.camera = b
    r = s.render; r.resolution_x, r.resolution_y = 632, 1200; r.film_transparent = True; r.image_settings.color_mode = 'RGBA'; s.cycles.samples = 64; s.cycles.use_denoising = True; r.filepath = os.path.abspath(o + '.png'); bpy.ops.render.render(write_still=True)
    im = Image.open(o + '.png'); os.remove(o + '.png'); im = im.crop(im.getbbox()); im.thumbnail((158, 300), Image.LANCZOS); f = Image.new('RGBA', (158, 300)); f.paste(im, ((158 - im.width) // 2, 300 - im.height)); f.save(o, quality=92, method=6); print('statue', im.size)
if __name__ == '__main__':
    walls, out, k, *names = sys.argv[1:]; os.makedirs(out, exist_ok=True)
    for f in ('tower', 'front', 'street', 'inner'): kit.PIC[f] = Image.open(f'{walls}/{f}.png').convert('RGB')
    for n in names or S: (statue if n == 'w-statue' else S[n])(f'{out}/{n}.webp', float(k))
