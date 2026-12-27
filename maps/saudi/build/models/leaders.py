"""Fourteen small pictures that stand for the leaders: the things each is remembered for, set in a sandstone niche by lamplight.
No likeness is attempted. python leaders.py <slug>  ->  ../../art/who-<slug>.webp   (Q=1: a quick one in /tmp)"""
import os, sys, math, random, tempfile
import bpy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit as K
from kit import *
QUICK = os.environ.get('Q') == '1'; ART = os.path.normpath(os.path.join(K.HERE, '../../art'))
def metal(a, b, rough):
    def f(name): s = K.Net(name); n = s.noise(9, 5); return s.end(s.mix(s.ramp(n, (.35, 0), (.7, 1)), a, b), s.noise(38), .12, .006, rough, .72)
    return f
from_make = open(os.path.join(K.HERE, 'make.py')).read(); exec(from_make[from_make.index('def merlons'):from_make.index('def ', from_make.index('def merlons') + 5)])   # the parapets of the board's own forts
def rug(name):   # plain weave with two narrow bands along the hanging edge
    _, a, b = name.split(':'); s = K.Net(name); base = s.mix(1, a, s.ramp(s.noise(5), (.3, .7), (.7, 1.1)), 'MULTIPLY'); sp = s.n('ShaderNodeSeparateXYZ', {'Vector': s.co}); band = lambda k, lo, hi: s.math('MULTIPLY', s.math('GREATER_THAN', sp.outputs[k], lo), s.math('LESS_THAN', sp.outputs[k], hi))
    f = s.math('ADD', s.math('ADD', band(2, -.075, -.045), band(2, -.105, -.095)), s.math('MULTIPLY', band(1, -.475, -.455), s.math('GREATER_THAN', sp.outputs[2], -.02))); w = s.n('ShaderNodeTexWave', {'Vector': s.co, 'Scale': 60, 'Distortion': .5}, bands_direction='X').outputs[1]; return s.end(s.mix(f, base, b), w, .25, .004)
K.MAKE.update(rug=rug, gold=metal('#e0a83e', '#b9791f', .24), silver=metal('#cfccc4', '#9a958c', .26), bronze=metal('#b07a3e', '#6f4a26', .34), iron=metal('#8f9196', '#5d6066', .3), parch=lambda n: (lambda s: s.end(s.mix(s.ramp(s.noise(4), (.3, 0), (.7, 1)), '#e6d3a6', '#c9ae78'), s.noise(30), .2, .004))(K.Net(n)), ink=lambda n: K.Net(n).end('#2a1c14', rough=.6), leather=lambda n: (lambda s: s.end(s.mix(s.ramp(s.noise(6), (.3, 0), (.7, 1)), '#6b3f24', '#8f5a34'), s.noise(45), .35, .006, .55))(K.Net(n)), blackstone=lambda n: (lambda s: s.end(s.mix(s.ramp(s.noise(6), (.3, 0), (.7, 1)), '#3a3734', '#57524c'), s.noise(30), .35, .008, .8))(K.Net(n)))
def drape(col, x0, x1, y0=-.5, seed=0, z=.012):   # a cloth lying over the shelf and hanging off its front
    def f(u, v):
        x = x0 + (x1 - x0) * u; w = .02 * math.sin(u * 17 + seed + v * 3) + .012 * math.sin(u * 31 + seed * 2); d = v * 1.15
        if d < .62: return Vector((x, .12 - d + w * .3, z + abs(w) * .55))
        return Vector((x + w * .6, y0 - .012 + w * 1.4 - .01, z - (d - .62) * 1.2))
    return sheet(col, f, 90, 44, True, True, .008)
def coin(x, y, z, r=.034, m='gold', rx=0, ry=0, rz=0):
    lathe(m, [(0, -.004), (r, -.004), (r * 1.06, 0), (r, .005), (r * .82, .0045), (r * .8, .0025), (0, .0025)], (x, y, z), 28, rx=rx, ry=ry, rz=rz)
def coins(x, y, n, spread, seed=1, m='gold'):
    q = random.Random(seed)
    for i in range(n): coin(x + q.gauss(0, spread), y + q.gauss(0, spread * .6), .012 + .009 * (i % 3), .03 + q.random() * .008, m, q.uniform(-.25, .25), q.uniform(-.25, .25))
def lines(x, z, w, h, n, y, seed, m='ink', lean=0):   # rows of made-up marks: they are not letters and say nothing
    q = random.Random(seed)
    for j in range(n):
        zz = z + h * (1 - (j + .5) / n); t = -w / 2
        while t < w / 2: l = q.uniform(.018, .05); a = q.uniform(-.7, .7); rod(m, (x + t, y, zz + math.sin(a) * .011), (x + min(t + l, w / 2), y, zz - math.sin(a) * .011), .0032, 5); t += l + q.uniform(.012, .026)
def ball(m, at, r, sc=(1, 1, 1), n=28): return lathe(m, [(math.sin(t / 14 * PI) * r, -math.cos(t / 14 * PI) * r) for t in range(15)], at, n, sc=sc)
def lamp(x, y, s=1.0):   # a clay oil lamp, lit
    lathe('mud:#b0713f', [(.05 * s, 0), (.085 * s, .02 * s), (.09 * s, .045 * s), (.06 * s, .065 * s), (.028 * s, .062 * s)], (x, y, .0), 28); tube('mud:#b0713f', [(x + .06 * s, y, .038 * s), (x + .12 * s, y - .01, .048 * s), (x + .15 * s, y - .012, .062 * s)], [.03 * s, .022 * s, .02 * s], 12)
    m = bpy.data.materials.new('fl'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = K.rgb('#ffa23a'); b.inputs['Emission Strength'].default_value = 9; b.inputs['Base Color'].default_value = K.rgb('#ffa23a')
    o = lathe('plain:#ffffff', [(.0, 0), (.012 * s, .012 * s), (.013 * s, .024 * s), (.006 * s, .05 * s), (0, .07 * s)], (x + .155 * s, y - .012, .066 * s), 12); o.data.materials[0] = m; o.visible_shadow = False
    l = bpy.data.lights.new('l', 'POINT'); l.energy = 2.4; l.color = (1, .5, .18); l.shadow_soft_size = .03; q = bpy.data.objects.new('l', l); q.location = (x + .155 * s, y - .05, .15 * s); bpy.context.collection.objects.link(q)
def spear(x, y, h, lean=0, m='iron'):
    a = Vector((x, y, 0)); d = Vector((lean, .0, 1)).normalized(); top = a + d * h; rod('wood:#7a5030', a, top, .014, 10); 
    for sx, sy in ((.036, .008),): prism(m, [(0, -.03), (sx, .06), (0, .24), (-sx, .06)], .014, (top.x, top.y - .007, top.z), 0, .004)
    cyl('gold', top - d * .03, .02, .05)
def shield(x, y, z, r, m, rim='bronze', boss='gold', rx=PI / 2 - .22):
    lathe(m, [(r, 0), (r * .9, .03), (r * .6, .065), (r * .25, .085), (0, .088)], (x, y, z), 56, rx=rx); lathe(rim, [(r * .97, -.006), (r * 1.03, 0), (r * 1.02, .018), (r * .95, .024)], (x, y, z), 56, rx=rx, cap=False); lathe(boss, [(r * .3, .075), (r * .27, .1), (r * .14, .135), (0, .145)], (x, y, z), 32, rx=rx)
    for i in range(14): a = i / 14 * 2 * PI; p = Matrix.Rotation(rx, 3, 'X') @ Vector((math.cos(a) * r * .84, math.sin(a) * r * .84, .042)); ball(rim, (x + p.x, y + p.y, z + p.z), .014)
def blade(x, y, z, l, curve, rz=0, rx=0, ry=0, m='iron'):   # a sword, straight or curved, hilt at the bottom, standing
    def f():
        n = 24; L = []; Rr = []
        for i in range(n + 1): t = i / n; c = curve * t * t * l; w = .03 * (1 - .25 * t) * (1 if t < .86 else max(.02, (1 - t) / .14)); L.append((c - w, t * l)); Rr.append((c + w, t * l))
        prism(m, L + Rr[::-1], .012, (0, -.006, 0), 0, .003); rod('gold', (-.085, 0, -.005), (.085, 0, -.005), .014, 10); [ball('gold', (s * .09, 0, -.005), .018) for s in (-1, 1)]; tube('leather', [(0, 0, -.01), (-.004, 0, -.08), (0, 0, -.15)], [.019, .022, .018], 12); ball('gold', (0, 0, -.165), .03)
    was = set(bpy.data.objects); f()
    for o in [o for o in bpy.data.objects if o not in was]: place(o, (x, y, z), rz, rx, ry)
def crown(x, y, z, r, points=9, m='gold', gem='#1f6f74'):
    n = 96; f = lambda u, v: Vector((x + math.cos(u * 2 * PI) * r * (1 + .1 * v), y + math.sin(u * 2 * PI) * r * (1 + .1 * v), z + v * (.085 + .05 * abs(math.cos(u * PI * points)) ** 1.6))); sheet(m, f, n, 8, True, True, .008)
    for zz in (.012, .085): lathe(m, [(r * 1.02, -.01), (r * 1.06, 0), (r * 1.02, .01)], (x, y, z + zz), 72, cap=False)
    for i in range(points * 2): a = (i + .5) / points * PI; ball('plain:%s:.2' % (gem if i % 2 else '#a02a22'), (x + math.cos(a) * r * 1.06, y + math.sin(a) * r * 1.06, z + .048), .015)
    for i in range(points): a = i / points * 2 * PI; ball('plain:#efe6d6:.3', (x + math.cos(a) * r * 1.1, y + math.sin(a) * r * 1.1, z + .147), .011)
def scroll(x, y, z, l, r, rz=0, m='parch'):
    lathe(m, [(r * .3, 0), (r, 0), (r, l), (r * .3, l)], (x, y, z + r), 28, ry=PI / 2, rz=rz); [lathe('wood:#6b4327', [(r * .28, 0), (r * .28, .05), (r * .5, .055), (r * .5, .085), (0, .09)], (x + math.cos(rz) * (l if s else 0), y + math.sin(rz) * (l if s else 0), z + r), 14, ry=PI / 2 if s else -PI / 2, rz=rz) for s in (0, 1)]

# ---------- fourteen people ----------
def nabonidus():   # a king's stone with moon, sun and star, as on the reliefs he left; dates from Tayma
    drape('rug:#24425c:#c9a24e', -.5, .5); prism('basalt:#4a4540', [(-.24, 0), (.24, 0), (.24, .52)] + [(math.cos(t / 12 * PI) * .24, .52 + math.sin(t / 12 * PI) * .24) for t in range(1, 12)] + [(-.24, .52)], .1, (0, .1, .02), 0, .012)
    prism('gold', [(math.cos(PI + t / 16 * PI) * .085, math.sin(PI + t / 16 * PI) * .085) for t in range(17)] + [(math.cos(-t / 16 * PI) * .085 * .92, .032 + math.sin(-t / 16 * PI) * .078) for t in range(17)], .02, (-.1, .085, .66), 0, 0)
    lathe('gold', [(0, 0), (.05, 0), (.05, .014), (0, .02)], (.02, .1, .55), 32, rx=PI / 2); [prism('gold', [(math.cos(a) * r, math.sin(a) * r) for a, r in [(k / 8 * PI + PI / 2, .055 if k % 2 == 0 else .022) for k in range(16)]], .018, (.13, .085, .62), 0)]
    lines(0, .1, .36, .34, 7, .088, 3, 'gold'); lamp(-.4, -.18, 1.15); lathe('bronze', [(.05, 0), (.1, .012), (.14, .05), (.15, .062), (.13, .055), (.08, .02), (0, .016)], (.34, -.2, .02), 40)
    for i in range(16): q = random.Random(i); a = q.random() * 6.3; r = q.random() * .085; ball('plain:#6b2f14:.3', (.34 + math.cos(a) * r, -.2 + math.sin(a) * r, .07 + .022 * (i % 3)), .022, (1.5, 1, 1))
def ghaliyya():   # a mud wall held against an army: curved sword, key of the gate, coffee pot of an open house
    drape('rug:#7c2430:#d8b46a', -.5, .5); 
    for i, (x, h) in enumerate(((-.2, .5), (.0, .36), (.2, .5))): box('mud:#c08650', (x, .14, .01), (.21, .15, h), bev=.01, wearby=.006, cuts=3, taper=.1); merlons('mud:#cc945c', x - .09, .08, x + .09, .08, .01 + h, .055, .05, .035)
    prism('wood:#5b3820', [(-.05, 0), (.05, 0), (.05, .13), (0, .18), (-.05, .13)], .02, (0, .05, .02)); blade(-.24, -.1, .2, .62, .32, 0, -.12, .5); shield(.27, -.08, .2, .17, 'leather')
    lamp(-.42, -.24, 1.0)
def samsi():   # a queen's crown on a cushion, and one of her camels in gold
    drape('rug:#5a2a5c:#d9a94e', -.5, .5); f = lambda u, v: Vector(((u - .5) * .56, (v - .5) * .42 + .02, .02 + .13 * (max(0, 1 - (2 * u - 1) ** 6) * max(0, 1 - (2 * v - 1) ** 6)) ** .5)); sheet('cloth:#9a2f35:#b8464a:26', f, 40, 30, False); [ball('gold', (sx * .27, .02 + sy * .2, .03), .024) for sx in (-1, 1) for sy in (-1, 1)]
    crown(0, .03, .135, .165); lamp(-.41, -.2, 1.1); beast(.36, -.2, .36)
def beast(x, y, s):   # a little gold camel
    from look import read; P, N, U, I, pic = read(os.path.join(K.OUT, 'sau-camel2.glb')); me = bpy.data.meshes.new('c'); me.from_pydata([(p[0] * s, -p[2] * s, p[1] * s) for p in P.tolist()], [], I.tolist()); o = bpy.data.objects.new('c', me); bpy.context.collection.objects.link(o); me.materials.append(mat('gold')); [setattr(p, 'use_smooth', True) for p in me.polygons]; place(o, (x, y, .02), 2.6)
def imru():   # the black stone lintel that carried his epitaph, a crown over it
    drape('rug:#2d4a3a:#cfa658', -.5, .5); box('blackstone', (0, .12, .02), (.74, .14, .38), bev=.016, wearby=.008, cuts=5); lines(0, .07, .6, .28, 5, .043, 12, 'parch'); crown(.0, .1, .405, .135, 7, 'gold', '#2d5a8a'); lamp(-.4, -.2, 1.1); blade(.24, -.2, .045, .5, 0, .35, -PI / 2, 0)
def mavia():   # spears of several fronts, a round shield, a queen's circlet
    drape('rug:#8a3b1f:#e0b765', -.5, .5); [spear(x, .16, h, l) for x, h, l in ((-.27, .66, -.1), (-.13, .74, -.04), (.13, .74, .04), (.27, .66, .1))]; shield(0, .06, .32, .27, 'plain:#a5311f:.4'); lamp(-.4, -.24, 1.0); crown(.33, -.2, .02, .095, 6)
def antarah():   # sword, cloak and a poet's scroll
    drape('rug:#20242c:#6b7078', -.5, .5); blade(-.04, .08, .2, .62, .0, 0, -.1, .0); blade(-.04, .08, .2, .0001, 0) if 0 else None; rock('basalt:#4a4540', (-.04, .1, .0), (.34, .26, .16), 5, 3, .2); scroll(-.02, -.22, .02, .3, .042, .25); spear(.27, .16, .68, .06); lamp(-.4, -.18, 1.1); coins(.34, -.22, 0, .03)
def hujr():   # a bow, arrows from many quivers tied into one sheaf
    drape('rug:#7a5a1f:#e8cd86', -.5, .5); tube('wood:#7d4a26', [(-.25 + .2 * math.sin(t / 20 * PI) ** 1.1 - (.05 if t in (0, 20) else 0), .08, .06 + t / 20 * .8) for t in range(21)], [.011 + .009 * math.sin(t / 20 * PI) for t in range(21)], 12); rod('parch', (-.3, .08, .065), (-.3, .08, .855), .0028); tube('leather', [(-.055, .08, .4), (-.05, .08, .46), (-.055, .08, .52)], .024, 14)
    q = random.Random(4)
    for i in range(17): a = i * 2.4; r = .009 * i ** .5 * 2.2; b = Vector((.18 + math.cos(a) * r, .06 + math.sin(a) * r, .03)); t = Vector((.18 + math.cos(a) * r * 2.2, .06 + math.sin(a) * r * 1.8, .74 + q.uniform(-.03, .03))); rod('wood:#a9793f', b, t, .0055, 6); [prism('cloth:%s:#efe3c8:30' % ('#a5311f', '#24556b', '#d9a441')[i % 3], [(0, 0), (.02, .025), (.02, .1), (0, .12), (-.02, .1), (-.02, .025)], .002, (t.x, t.y, t.z - .13), k) for k in (0, PI / 2)]
    lathe('gold', [(.062, 0), (.068, .02), (.062, .04)], (.18, .06, .3), 30, cap=False); lathe('cloth:#a5311f:#e0b765:30', [(.06, 0), (.066, .03), (.06, .06)], (.18, .06, .34), 30, cap=False); lamp(-.42, -.2, 1.05); coins(.36, -.2, 12, .05, 3)
def gallus():   # a Roman helmet left in the sand beside an empty water skin
    drape('rug:#3b4a2c:#c9a24e', -.5, .5); was = set(bpy.data.objects); lathe('bronze', [(.185, 0), (.2, .05), (.2, .13), (.172, .22), (.11, .29), (.04, .32), (0, .325)], (0, 0, .16), 64, cap=False); lathe('gold', [(.204, 0), (.213, .012), (.204, .024)], (0, 0, .215), 64, cap=False)
    sheet('bronze', lambda u, v: Vector((math.cos(PI * (.08 + u * .84)) * (.19 + .12 * v), math.sin(PI * (.08 + u * .84)) * (.19 + .15 * v), .175 - .055 * v)), 40, 6, True, True, .008); sheet('bronze', lambda u, v: Vector((math.cos(PI * (1.15 + u * .7)) * (.2 + .05 * v), math.sin(PI * (1.15 + u * .7)) * (.2 + .06 * v), .245 - .02 * v)), 30, 4, True, True, .008)
    [sheet('bronze', lambda u, v: Vector((s * (.198 - .03 * v ** 2), -.02 - .15 * (u - .1) * (1 - .35 * v), .19 - .17 * v)), 10, 10, True, True, .01) for s in (-1, 1)]
    for i in range(90): a = i / 89 * PI; b = Vector((0, -math.cos(a) * .2, .2 + math.sin(a) * .285)); d = Vector((0, -math.cos(a) * .9, math.sin(a) + .15)).normalized(); [rod('cloth:#a8201c:#c43a2a:40', b + Vector((x, 0, 0)), b + d * .11 + Vector((x * 1.8, 0, 0)), .009, 5, .005) for x in (-.016, 0, .016)]
    [place(o, (-.04, .06, .02), 1.0) for o in [o for o in bpy.data.objects if o not in was]]
    f = lambda u, v: Vector((.33 + math.cos(v * 2 * PI) * .09 * math.sin(PI * min(1, u * .9 + .1)) ** .7, -.2 + (u - .5) * .3, .03 + (1 + math.sin(v * 2 * PI)) * .035 * math.sin(PI * min(1, u * .9 + .1)) ** .7)); sheet('leather', f, 26, 24, False); lamp(-.42, -.22, 1.0)
def muqaddasi():   # the book of roads: a map unrolled, pen and dividers
    drape('rug:#1f5558:#d9b45e', -.5, .5); g = lambda u, v: Vector(((u - .5) * .7, .2 - .1 * v + .02 * math.sin(u * 5), .06 + v * .58 + .012 * math.sin(u * 7 + v * 3))); sheet('parch', g, 40, 24, True, True, .005); lathe('parch', [(.03, 0), (.03, .74)], (-.37, .105, .655), 20, ry=PI / 2); P = lambda u, v: g(u, v) + Vector((0, -.012, 0)) 
    tube('ink', [P(.2 + .02 * math.sin(i), .9 - i * .062) for i in range(9)] + [P(.3 + i * .09, .36 - .12 * math.sin(i)) for i in range(5)] + [P(.8 + .03 * math.sin(i * 2), .4 + i * .1) for i in range(6)], .0036, 6)
    R2 = random.Random(5); S = [(.3, .72), (.38, .5), (.5, .62), (.62, .74), (.6, .44), (.72, .56), (.44, .32)]
    for u, v in S: ball('plain:#a5311f:.4', P(u, v), .012)
    for a, b in ((0, 1), (1, 2), (2, 3), (2, 4), (4, 5), (1, 6), (3, 5)): n = 7; [rod('plain:#8a2f1c', P(S[a][0] + (S[b][0] - S[a][0]) * (i + .15) / n, S[a][1] + (S[b][1] - S[a][1]) * (i + .15) / n), P(S[a][0] + (S[b][0] - S[a][0]) * (i + .65) / n, S[a][1] + (S[b][1] - S[a][1]) * (i + .65) / n), .0028, 5) for i in range(n)]
    scroll(.12, -.2, .02, .26, .038, .3); lathe('bronze', [(.04, 0), (.05, .01), (.05, .06), (.03, .075), (.026, .09)], (-.1, -.24, .02), 26); rod('wood:#c49a5c', (-.1, -.24, .06), (-.03, -.2, .3), .006, 8, .003); lamp(-.42, -.2, 1.05)
def zubaydah():   # a stone pool on the desert road, a jug pouring into it
    drape('rug:#24606a:#e3cf9a', -.5, .5); lathe('cut:#d2a673', [(.27, 0), (.3, .02), (.3, .06), (.27, .08), (.27, .15), (.3, .17), (.3, .2), (.25, .2), (.25, .11), (0, .11)], (.08, -.06, .015), 72); m = lathe('water', [(0, 0), (.25, 0)], (.08, -.06, .185), 64, cap=False)
    was = set(bpy.data.objects); lathe('silver', [(.05, 0), (.06, .01), (.04, .025), (.09, .08), (.105, .14), (.08, .2), (.04, .24), (.036, .29), (.055, .32), (.045, .32), (.03, .29)], (0, 0, 0), 44); tube('silver', [(.09, 0, .1), (.15, 0, .15), (.17, 0, .22), (.2, 0, .27)], [.02, .015, .012, .01], 14); tube('silver', [(-.05, 0, .28), (-.13, 0, .28), (-.15, 0, .2), (-.1, 0, .11)], .01, 12)
    [place(o, (-.2, .2, .27), 0, 0, 0, (1.15,) * 3) for o in [o for o in bpy.data.objects if o not in was]]; box('cut:#c98a57', (-.2, .2, .0), (.3, .22, .27), bev=.014, wearby=.004, cuts=3); lamp(-.42, -.22, 1.0); coins(.4, -.26, 9, .04, 6)
def hamdani():   # the two metals, weighed
    drape('rug:#3a2a4c:#caa04a', -.5, .5); rod('bronze', (0, .08, .02), (0, .08, .74), .014, 14); lathe('bronze', [(.12, 0), (.12, .02), (.05, .04), (.02, .07)], (0, .08, .015), 36); ball('bronze', (0, .08, .76), .026); tube('bronze', [(-.29, .08, .62), (-.15, .08, .68), (0, .08, .7), (.15, .08, .66), (.29, .08, .58)], [.008, .011, .014, .011, .008], 12)
    for s, z, me in ((-1, .62, 'gold'), (1, .58, 'silver')):
        x = s * .29; pz = z - .3; [rod('bronze', (x, .08, z), (x + math.cos(a) * .12, .08 + math.sin(a) * .12, pz), .0028, 5) for a in (.5, 2.6, 4.7)]; lathe('bronze', [(0, -.03), (.07, -.022), (.125, .004), (.12, .006), (.07, -.014), (0, -.022)], (x, .08, pz), 40); [ball(me, (x + math.cos(i * 2.4) * .045 * (i > 0), .08 + math.sin(i * 2.4) * .045 * (i > 0), pz + .004 + .018 * (i == 0)), .03, (1, .9, .75)) for i in range(5)]
    [box(m, (x, y, z), (.17, .07, .042), r, .01, .16) for m, x, y, z, r in (('gold', -.1, -.22, .02, .2), ('gold', -.09, -.13, .02, .1), ('gold', -.1, -.175, .064, .5), ('silver', .16, -.22, .02, -.2), ('silver', .17, -.13, .02, -.05), ('silver', .16, -.18, .064, -.5))]; lamp(-.42, -.24, 1.0); coins(.4, -.24, 8, .03, 5, 'silver')
def hatim():   # the pot that was never taken off the fire
    for i in range(6): a = i / 6 * PI; rod('wood:#4a2f1c', (math.cos(a) * -.24, -.02 + math.sin(a) * -.2, .035), (math.cos(a) * .24, -.02 + math.sin(a) * .2, .06), .026, 9)
    for i in range(3): a = i * 2.1 + .5; rock('basalt:#4a4540', (math.cos(a) * .2, -.0 + math.sin(a) * .17, 0), (.14, .13, .15), 4, i, .2)
    lathe('iron', [(.05, 0), (.17, .03), (.25, .1), (.265, .19), (.24, .27), (.215, .3), (.245, .33), (.23, .335), (.2, .3)], (0, 0, .12), 60); lathe('plain:#8a5a2c:.5', [(0, 0), (.21, 0)], (0, 0, .4), 40, cap=False); [tube('iron', [(s * .25, 0, .36), (s * .33, 0, .37), (s * .335, 0, .3), (s * .26, 0, .27)], .014, 10) for s in (-1, 1)]; rod('wood:#a9793f', (.06, -.02, .38), (.2, .06, .74), .013, 10)
    l = bpy.data.lights.new('l', 'POINT'); l.energy = 5; l.color = (1, .38, .1); l.shadow_soft_size = .06; q = bpy.data.objects.new('l', l); q.location = (0, -.16, .1); bpy.context.collection.objects.link(q)
    m = bpy.data.materials.new('em'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = K.rgb('#ff6a1a'); b.inputs['Emission Strength'].default_value = 6
    q = random.Random(3)
    for i in range(24): o = ball('plain:#ffffff', (q.gauss(0, .1), -.06 + q.gauss(0, .06), .03), .02, (1, 1, .6), 10); o.data.materials[0] = m
    [lathe('mud:#b0713f', [(.05, 0), (.06, .012), (.1, .05), (.105, .062), (.09, .055), (.05, .018), (0, .015)], (x, y, .0), 36) for x, y in ((-.36, -.2), (.36, -.22), (.42, -.05))]
def zuhayr():   # an olive branch laid over two sheathed swords
    drape('rug:#dccfae:#a98c50', -.5, .5); [blade(s * -.2, .1, .12, .64, .0, 0, -.12, s * .5) for s in (-1, 1)]
    q = random.Random(7); st = [Vector((-.36 + t * .062, -.12 + .03 * math.sin(t * .8), .07 + .17 * math.sin(t / 12 * PI))) for t in range(13)]; tube('wood:#7a6a42', st, [.012 - t * .0007 for t in range(13)], 9)
    for t in range(1, 13):
        for k in range(4): a = q.random() * 6.3; d = Vector((.6, math.cos(a) * .8, math.sin(a) * .8)).normalized(); e = d.cross(Vector((0, .3, 1))).normalized(); p = st[t]; L = .105 * q.uniform(.75, 1.1); sheet('leaf:#6f8050', lambda u, v: p + d * L * u + e * (v - .5) * .034 * math.sin(PI * min(1, u * .96 + .04)) + Vector((0, 0, -.02 * u * u)), 8, 3, True, True, .002)
        if t % 3 == 0: ball('plain:#39402a:.3', st[t] + Vector((0, -.03, -.03)), .017, (1, 1, 1.3))
    coins(.34, -.22, 16, .05, 2, 'silver'); lamp(-.42, -.26, .95)
def asmai():   # a word list open on its stand, reed pen, a camel to be named part by part
    drape('rug:#6b2a1c:#dcb468', -.5, .5)
    was = set(bpy.data.objects)
    for s in (-1, 1): sheet('parch', lambda u, v: Vector((s * u * .3, -v * .4 + .2, .012 + .05 * math.sin(PI * min(1, u * 1.1 + .02)) * (1 - u * .35))), 20, 8, True, True, .02); box('leather', (s * .155, 0, -.012), (.32, .43, .012), bev=.004)
    for s in (-1, 1):
        for j in range(8):
            t = .05; q = random.Random(j * 3 + s)
            while t < .84: l = q.uniform(.05, .13); z = lambda u: .012 + .05 * math.sin(PI * min(1, u * 1.1 + .02)) * (1 - u * .35) + (.013 if s < 0 else .024); rod('plain:#a5311f' if j == 0 else 'ink', (s * t * .3, .15 - j * .043, z(t)), (s * min(t + l, .88) * .3, .15 - j * .043 + q.uniform(-.006, .006), z(min(t + l, .88))), .0036, 5); t += l + .04
    [place(o, (-.03, .03, .2), 0, .95) for o in [o for o in bpy.data.objects if o not in was]]; [box('wood:#6b4327', (s * .16 - .03, .1, .015), (.03, .2, .22), 0, .006, 0, 0, 0, -.35) for s in (-1, 1)]; beast(.35, -.16, .32); lathe('bronze', [(.045, 0), (.055, .01), (.055, .05), (.03, .068), (.026, .08)], (-.2, -.26, .02), 26); rod('wood:#c49a5c', (-.2, -.26, .05), (-.12, -.22, .27), .006, 8, .003); lamp(-.42, -.18, 1.05)

WHO = {'nabonidus': nabonidus, 'ghaliyya-al-baqmiyya': ghaliyya, 'samsi': samsi, 'imru-al-qays-ibn-amr': imru, 'mavia': mavia, 'antarah-ibn-shaddad': antarah, 'hujr-akil-al-murar': hujr, 'aelius-gallus': gallus, 'al-muqaddasi': muqaddasi, 'zubaydah': zubaydah, 'al-hamdani': hamdani, 'hatim-al-tai': hatim, 'zuhayr-ibn-abi-sulma': zuhayr, 'al-asma-i': asmai}
def niche():
    w = box('rock:#a8582f:#cf8a54', (0, .62, -.5), (3.4, .8, 3.4), bev=0); arch = prism('rock:#a8582f:#cf8a54', [(-.5, 0), (.5, 0), (.5, .56)] + [(math.cos(t / 20 * PI) * .5, .56 + math.sin(t / 20 * PI) * .5) for t in range(1, 20)] + [(-.5, .56)], .55, (0, .1, 0)); cut(w, arch)
    box('cut:#c98a57', (0, -.1, -.16), (1.5, .66, .16), bev=.014, wearby=.004, cuts=4); box('cut:#b87848', (0, -.05, -.3), (1.36, .5, .14), bev=.014, wearby=.004, cuts=4)
    for k, r in enumerate((.545, .6)): tube('cut:#d29a66', [(-r, .215 - k * .012, 0), (-r, .215 - k * .012, .3)] + [(math.cos(PI - t / 24 * PI) * r, .215 - k * .012, .56 + math.sin(t / 24 * PI) * r) for t in range(25)] + [(r, .215 - k * .012, .3), (r, .215 - k * .012, 0)], .02, 10, up=(0, 1, 0))
if __name__ == '__main__':
    n = sys.argv[1]; K.reset(1); niche(); WHO[n]()
    s = bpy.context.scene; s.render.engine = 'CYCLES'; s.cycles.samples = 24 if QUICK else 160; s.cycles.use_denoising = True; s.render.resolution_x = s.render.resolution_y = 384 if QUICK else 768; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .65
    a = bpy.data.lights.new('k', 'AREA'); a.energy = 62; a.size = .7; a.color = (1, .84, .62); o = bpy.data.objects.new('k', a); o.location = (-1.6, -2.0, 1.9); o.rotation_euler = (Vector((0, .1, .3)) - o.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
    a = bpy.data.lights.new('r', 'AREA'); a.energy = 16; a.size = 1.2; a.color = (.55, .72, 1); o = bpy.data.objects.new('r', a); o.location = (1.9, -1.4, 1.0); o.rotation_euler = (Vector((0, .1, .3)) - o.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.9, .75, .6, 1); w.node_tree.nodes['Background'].inputs[1].default_value = .3
    c = bpy.data.objects.new('c', bpy.data.cameras.new('c')); c.data.lens = 74; c.location = (.0, -2.55, .8); c.rotation_euler = (Vector((0, .05, .39)) - c.location).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(c); s.camera = c
    t = tempfile.mktemp('.png'); s.render.filepath = t; bpy.ops.render.render(write_still=True); im = K.Image.open(t).convert('RGB'); os.remove(t); d = '/tmp/w-%s.png' % n if QUICK else os.path.join(ART, 'who-%s.webp' % n); (im if QUICK else im.resize((512, 512), K.Image.LANCZOS)).save(d, **({} if QUICK else dict(quality=86, method=6))); print(d, os.path.getsize(d) // 1024, 'KB')
