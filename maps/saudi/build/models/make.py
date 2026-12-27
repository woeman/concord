"""Build the map's models: python make.py all | name name ...   (needs: pip install bpy numpy pillow)"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit

# ---------- parts used again and again ----------
MUD, MUD2, MUDL = 'mud:#c68b57', 'mud:#b87a4a', 'mud:#d9a570'
def merlons(m, x0, y0, x1, y1, z, w=.07, h=.06, d=.035, stepped=True, gap=.35):
    """a row of stepped battlements, the Najdi way"""
    L = math.hypot(x1 - x0, y1 - y0); n = max(1, round(L / (w * (1 + gap)))); a = math.atan2(y1 - y0, x1 - x0); P = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .45), (w * .2, h * .45), (w * .2, h), (-w * .2, h), (-w * .2, h * .45), (-w / 2, h * .45)]
    bm = bmesh.new()
    for i in range(n):
        t = (i + .5) / n; M = Matrix.Translation((x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, z)) @ Matrix.Rotation(a, 4, 'Z'); F, B = ([bm.verts.new(M @ Vector((x, e, y))) for x, y in P] for e in (-d / 2, d / 2))
        for q in ((0, 1, 2, 7), (3, 4, 5, 6)): bm.faces.new([F[k] for k in q]); bm.faces.new([B[k] for k in q][::-1])
        for k in range(1, 8): bm.faces.new((F[k], B[k], B[(k + 1) % 8], F[(k + 1) % 8]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return obj(bm, m)
def hall(m, at, size, rz=0, taper=.05, crown=True, t=.03, mw=.07, mh=.055, floor=True, rough=.006):
    """a flat-roofed block with leaning walls and a parapet round the roof"""
    x, y, z = at; w, d, h = size; o = box(m, (0, 0, 0), (w, d, h), 0, .014, taper, rough, 3, tapery=taper); u, v = w * (1 - taper), d * (1 - taper); parts = [o]; was = set(bpy.data.objects)
    cut(o, box(MUDL, (0, 0, h - .035), (u - t * 2, v - t * 2, .2), bev=0))
    if crown:
        for x0, y0, x1, y1 in ((-u / 2, -v / 2, u / 2, -v / 2), (-u / 2, v / 2, u / 2, v / 2), (-u / 2, -v / 2, -u / 2, v / 2), (u / 2, -v / 2, u / 2, v / 2)):
            k = t / 2; merlons(m, x0 + (k if x0 < 0 else -k), y0 + (k if y0 < 0 else -k), x1 + (k if x1 < 0 else -k), y1 + (k if y1 < 0 else -k), h - .004, mw, mh, t * .8)
    for q in [o] + [q for q in bpy.data.objects if q not in was]: place(q, at, rz)
def slots(at, w, z, n, rz=0, size=.018, col='plain:#2a1710', d=.012):
    """a line of small triangular openings, for light and air"""
    x, y, _ = at
    for i in range(n):
        u = (i - (n - 1) / 2) * w / max(1, n); o = prism(col, [(-size * .6, 0), (size * .6, 0), (0, size * 1.2)], d); place(o, (u, -d * .5, z)); place(o, (x, y, 0), rz)
def door(at, w, h, rz=0, wood='wood:#7d4a28', frame='mud:#e6bd8a', painted=True):
    was = set(bpy.data.objects); box(frame, (0, 0, 0), (w * 1.5, .024, h * 1.18), bev=.006); box(wood, (0, -.012, .004), (w, .016, h), bev=.003)
    for k in (-1, 0, 1): box('wood:#5a3118', (k * w * .3, -.019, .004), (w * .06, .012, h * .98), bev=0)
    if painted:
        for k in (.25, .5, .75): box('plain:#c8a24e', (0, -.02, h * k), (w * .9, .01, h * .05), bev=0)
    for o in [o for o in bpy.data.objects if o not in was]: place(o, at, rz)
def tower(m, at, r, h, taper=.72, crown=True, n=22, bulge=.02):
    x, y, z = at; prof = [(r * 1.04, 0), (r, h * .04)] + [(r * (1 - (1 - taper) * t) + bulge * math.sin(t * PI) * r, h * t) for t in (.2, .4, .6, .8, 1)]
    q = r * taper; lathe(m, prof + [(q * .74, h), (q * .74, h - .03), (0, h - .03)], at, n, wearby=.004)
    lathe(m, [(q * 1.12, h * .86), (q * 1.16, h * .875), (q * 1.1, h * .9)], at, n, cap=False)
    if crown:
        k = max(6, round(2 * PI * q / .08))
        for i in range(k):
            a = i / k * 2 * PI; was = set(bpy.data.objects); merlons(m, -.03, 0, .03, 0, 0, .058, .055, .026, gap=.03)
            for o in [o for o in bpy.data.objects if o not in was]: place(o, (x + math.cos(a) * q * .87, y + math.sin(a) * q * .87, z + h - .004), a + PI / 2)
    for i in range(7): a = i / 7 * 2 * PI + .3; rr = r * (1 - (1 - taper) * .62) + bulge * r; slots((x + math.cos(a) * rr, y + math.sin(a) * rr, 0), .02, z + h * .62, 1, a + PI / 2, .02)
FR = ['leaf:#66763a', 'leaf:#7a8540', 'leaf:#59692f']
def palm(at, h=.5, seed=0, n=17, L=.25, lean=.06, dates=True, rz=0, seg=4):
    """a date palm: a leaning, ringed trunk and arching fronds folded along the rib"""
    q = random.Random(seed); a0 = q.random() * 6.3; x, y, z = at; P = lambda t: (x + math.cos(a0) * lean * t * t, y + math.sin(a0) * lean * t * t, z + h * t)
    ks = 7; tube('wood:#8f6a42', [P(t / ks) for t in range(ks + 1)], [.030 * h ** .5 * (1.25 if t == 0 else 1.0 if t % 2 else .88) for t in range(ks + 1)], 7, up=(0, 1, 0)); X, Y, Z = P(1)
    lathe('wood:#a5824f', [(.012, -.045), (.034, -.012), (.02, .02)], (X, Y, Z), 7)
    for i in range(n):
        a = a0 + i / n * 2 * PI * 2.38 + q.random() * .3; up = [1.25, .95, .6, .25, -.2][i * 5 // n]; l = L * (.88 + q.random() * .22) * (.8 if up > 1 else 1); c, s = math.cos(a), math.sin(a); pts = []
        for k in range(seg + 1): t = k / seg; e = up - 1.55 * t * t; pts.append((pts[-1][0] + math.cos(e) * l / seg, pts[-1][1] + math.sin(e) * l / seg) if pts else (0, 0))
        bm = bmesh.new(); rows = []
        for k, (r, zz) in enumerate(pts): t = k / seg; w = .029 * math.sin(PI * min(1, .14 + t * .85)) ** .6 * (L / .24); rows.append([bm.verts.new((X + c * r - s * w * e, Y + s * r + c * w * e, Z + zz - abs(e) * w * .42)) for e in (-1, 0, 1)])
        for A, B in zip(rows, rows[1:]):
            for e in (0, 1): bm.faces.new((A[e], B[e], B[e + 1], A[e + 1]))
        back = [f.verts[:] for f in bm.faces]; up = {v: bm.verts.new(v.co - Vector((0, 0, .002))) for v in bm.verts[:]}
        for f in back: bm.faces.new([up[v] for v in f[::-1]])
        obj(bm, FR[i % 3], True)
    if dates:
        for i in range(3): a = a0 + i * 2.1; lathe('plain:#b5651d:.4', [(.006, -.055), (.017, -.03), (.014, 0), (.004, .02)], (X + math.cos(a) * .042, Y + math.sin(a) * .042, Z - .03), 6)

MODEL = {}
def model(size=768, samples=40, **k):
    def w(f): MODEL[f.__name__.strip('_')] = (f, size, samples, k); return f
    return w

import land, places, life, wild   # noqa: each adds its models to MODEL

if __name__ == '__main__':
    want = list(MODEL) if sys.argv[1:] == ['all'] else sys.argv[1:]
    for n in want: f, size, samples, k = MODEL[n]; reset(len(n) * 7); f(); q = os.environ.get('Q'); bake('sau-' + n, size // 2 if q else size, 10 if q else samples, **k)  # Q=1: a quick rough look
