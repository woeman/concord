"""The land itself: Hegra's tomb rock, Elephant Rock, sandstone hills, lava, dunes."""
from kit import *
import __main__ as K

@K.model(1024, 48)
def farid():
    """Qasr al-Farid at Hegra: one tomb cut into a rock that stands alone, left unfinished at the foot"""
    r = rock('rock:#a9552f:#cf8450', (0, .1, 0), (1.42, 1.24, 1.5), 5, 3, .17, 0, 1.1, sink=.34); 
    for v in r.data.vertices:  # soft ledges where the bands weather unevenly
        n = noise.noise(v.co * 1.7); s = math.sin(v.co.z * 23 + n * 3); k = 1 + .018 * s + .02 * noise.noise(v.co * 7); v.co.x *= k; v.co.y = .1 + (v.co.y - .1) * k
    for v in r.data.vertices:  # upright sides, a rounded head leaning a little
        t = v.co.z / 1.4; v.co.x *= 1 + .16 * math.sin(t * PI) - .05 * t; v.co.x += .05 * t * t
        if v.co.y < -.14: v.co.y = -.14 + (v.co.y + .14) * .25
    face = box('cut:#d08a58', (0, -.36, .02), (.74, .22, 1.10), bev=0); cut(r, face); K.sharp(r, .7)
    y = -.262; W = .70; box('cut:#cf8957', (0, y + .02, .0), (W, .05, 1.0), 0, .004, .03, tapery=0)   # the dressed front
    for x in (-.30, -.105, .105, .30):  # four engaged columns with plain horned capitals
        for z0, h, s in ((.16, .44, 1),): box('cut:#dc9b69', (x, y - .012, z0), (.066, .05, h), 0, .008, .06, tapery=0)
        box('cut:#e2a677', (x, y - .02, .60), (.085, .055, .022), bev=.004); prism('cut:#e2a677', [(-.036, 0), (.036, 0), (.062, .045), (-.062, .045)], .055, (x, y - .05, .622), bev=.003)
    for z, w, h, d in ((.667, .70, .03, .055), (.70, .685, .035, .04), (.737, .725, .022, .075), (.80, .69, .02, .05), (.824, .73, .024, .08)): box('cut:#d99663', (0, y - .012, z), (w, d, h), bev=.004)
    for s in (-1, 1):  # the crow-step of five stairs, one each side
        for k in range(5): box('cut:#d48f5d', (s * (.325 - k * .062), y, .848 + k * .044), (.066, .055, .045), bev=.003)
    box('cut:#b06a40', (0, y + .012, .848), (.6, .02, .22), bev=0)
    for s in (-1, 1): box('cut:#dfa273', (s * .078, y - .02, .16), (.028, .05, .27), bev=.004)
    box('cut:#dfa273', (0, y - .02, .425), (.2, .055, .024), bev=.004); prism('cut:#dfa273', [(-.1, 0), (.1, 0), (0, .062)], .05, (0, y - .045, .449), bev=.003); box('plain:#1c0d08', (0, y - .012, .16), (.13, .04, .265), bev=0)
    rock('cut:#c67f4e', (0, -.27, 0), (1.1, .3, .17), 3, 9, .3, sink=.25)
    for i, (x, yy, s) in enumerate([(-.62, -.42, .2), (.6, -.40, .24), (.76, .1, .3), (-.74, .06, .28), (-.36, -.52, .1), (.32, -.5, .08), (.45, -.56, .06)]): rock('rock:#a9552f:#cf8450', (x, yy, 0), (s * 1.5, s * 1.2, s * .7), 3, i + 20, .4, 6, tris=90)
    lathe('sand:#d9a05e', [(.98, 0), (.82, .012), (.5, .03), (0, .035)], (0, .02, -.004), 28, wearby=.01)

@K.model(1024, 40)
def elephant():
    """Jabal AlFil near AlUla: a sandstone arch worn into the shape of an elephant with its trunk to the ground"""
    bm = bmesh.new(); prof = [(-.70, 0), (-.72, .30), (-.66, .58), (-.50, .76), (-.24, .82), (-.04, .80), (.08, .86), (.24, .94), (.42, .90), (.56, .76), (.64, .54), (.70, .30), (.76, .12), (.84, 0), (.66, 0), (.60, .14), (.54, .34), (.46, .52), (.34, .60), (.20, .54), (.13, .36), (.12, 0)]
    f = bm.faces.new([bm.verts.new((x, -.2, z)) for x, z in prof]); r = bmesh.ops.extrude_face_region(bm, geom=[f]); bmesh.ops.translate(bm, verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)], vec=(0, .4, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = obj(bm, 'rock:#ad5730:#d58b55', True)
    md = o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = .021; apply(o)
    md = o.modifiers.new('s', 'SMOOTH'); md.factor = .6; md.iterations = 9; apply(o)
    for v in o.data.vertices:
        p = v.co; n = noise.fractal(p * 3.2, .9, 2, 5); s = math.sin(p.z * 34 + n * 4); d = Vector((p.x * .3, p.y, 0)); d = d.normalized() if d.length > 1e-4 else d; w = min(1, p.z * 12)
        v.co = p + d * ((n * .06 + s * .010) * w - .05 * max(0, p.z - .55)) + Vector((n * .03 * w, 0, 0)); v.co.z = max(v.co.z, 0)
    for q in o.data.polygons: q.use_smooth = True
    thin(o, 4200); sharp(o, .8)
    for i in range(9): a = i * 1.7; rock('rock:#ad5730:#d58b55', (math.cos(a) * .74 - .08, math.sin(a) * .42, 0), (.18 + (i % 3) * .08, .17, .09), 2, i, .4)
    lathe('sand:#d9a05e', [(.92, 0), (.7, .014), (.4, .03), (0, .034)], (0, 0, -.004), 28, wearby=.01, sc=(1, .72, 1))

@K.model(1024, 40, ground=.004)
def harrat():
    """Harrat Khaybar: a dark cone with a deep crater, a pale one beside it, and old flows across the plain"""
    N = 78; q = random.Random(2)
    def H(x, y):
        def cone(cx, cy, r, h, rc, dep):
            d = math.hypot(x - cx, y - cy) + .025 * noise.noise(Vector((x * 5, y * 5, cx))); return max(0, h * (1 - d / r) ** 1.0 if d > rc else h * (1 - rc / r) - dep * (1 - (d / rc) ** 2)) if d < r else 0
        base = .035 * max(0, noise.fractal(Vector((x * 4.5, y * 4.5, 1)), .8, 2.2, 5) + .25); edge = max(0, 1 - (math.hypot(x / .74, y / .56)) ** 6); g = .012 * abs(noise.noise(Vector((math.atan2(y, x) * 9, 0, 3)))); return edge * max(base, cone(-.24, .08, .40, .44, .115, .13) , cone(.30, .14, .30, .30, .10, .10), cone(.10, -.24, .20, .13, .055, .05)) + .0
    def f(u, v): x, y = (u - .5) * 1.5, (v - .5) * 1.14; return Vector((x, y, H(x, y)))
    MATS['ash'] = None; s = Net('ash'); n = s.noise(5, 6, .65); z = s.z(); a = s.ramp(n, (.25, '#3a2b27'), (.5, '#543c33'), (.75, '#7a5341')); a = s.mix(s.ramp(z, (.0, .75), (.03, 0)), a, '#c08a58'); a = s.mix(s.ramp(s.math('ADD', z, s.math('MULTIPLY', n, .1)), (.27, 0), (.36, .85)), a, '#a24a2c'); MATS['ash'] = s.end(a, s.noise(20, 7, .7), .6, .02)
    o = sheet('ash', f, N, 60, False); o.data.materials[0] = MATS['ash']; thin(o, 5200); sharp(o, .8)
    for i in range(12): a = i * 2.4; rock('basalt', (math.cos(a) * (.45 + .2 * q.random()), -.12 + math.sin(a) * .34, .0), (.09 + q.random() * .09, .09, .05), 1, i, .5)

@K.model(1024, 32, ground=.004)
def dunes():
    """the great dunes of the Rub al Khali: long crests with a soft windward back and a steep slip face"""
    def H(x, y):
        z = 0
        for k, (cy, h, w, ph) in enumerate(((-.30, .13, .20, .3), (-.02, .20, .26, 1.4), (.28, .15, .22, 2.6))):
            c = cy + .07 * math.sin(x * 4.2 + ph) + .03 * math.sin(x * 9 + ph * 2); d = (y - c) / w; hh = h * (.62 + .38 * math.sin(x * 3.1 + ph * 1.7)); z = max(z, hh * (max(0, 1 + d) ** 1.35 if d < 0 else max(0, 1 - d * 2.3)))
        e = max(0, 1 - (math.hypot(x / .74, y / .54)) ** 5); return z * min(1, e * 1.8)
    o = sheet('sand:#b9763a:#d99e5c', lambda u, v: Vector(((u - .5) * 1.5, (v - .5) * 1.1, H((u - .5) * 1.5, (v - .5) * 1.1))), 92, 70, False); thin(o, 5000); sharp(o, .55)

@K.model(768, 40)
def rajajil():
    """the standing stones of Rajajil near Sakaka, some 6,000 years old"""
    q = random.Random(6); lathe('sand:#d5a063', [(.86, 0), (.6, .014), (0, .03)], (0, 0, -.006), 26, wearby=.012, sc=(1, .72, 1))
    for g in range(9):
        a = g * 2.4; d =   .10 + .07 * g; cx, cy = math.cos(a) * d, math.sin(a) * d * .66
        for k in range(3 + g % 2): h = .16 + q.random() * .28; box('rock:#8d4f33:#c08357', (cx + (k - 1) * .078, cy + (q.random() - .5) * .05, -.01), (.062, .036, h), q.random() * .5, .008,   .16, .008, 1, rx=(q.random() - .5) * .3, ry=(q.random() - .5) * .34)
    for i in range(9): box('rock:#8d4f33:#c08357', ((q.random() - .5) * 1.1, (q.random() - .5) * .7, 0), (.19, .045, .03), q.random() * 6, .008,   .05, .006, 1)
