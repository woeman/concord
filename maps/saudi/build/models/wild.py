"""What the board plants by the hundred: trees, hills and sandstone mountains. Light on triangles, one small picture each."""
from kit import *
import __main__ as K
S = 'rock:#a4502c:#cf8450'

@K.model(256, 48, quality=80)
def palm(): K.palm((0, 0, 0), .62, 3, 17, .27, .05, seg=3)

@K.model(256, 48, quality=80)
def acacia():
    """an umbrella thorn"""
    for a, h in ((.3, .34), (2.4, .31), (4.4, .36)): tube('wood:#75543a', [(0, 0, 0), (.02 * math.cos(a), .02 * math.sin(a), .12), (.10 * math.cos(a), .10 * math.sin(a), .24), (.17 * math.cos(a), .17 * math.sin(a), h)], [.026, .020, .014, .008], 5, closed_ends=False, up=(0, 1, 0))
    for x, y, z, w, h in ((0, .02, .35, .46, .10), (.17, -.04, .32, .32, .08), (-.16, .08, .32, .32, .08), (-.05, -.16, .31, .32, .08), (.08, .18, .33, .28, .07)): rock('leaf:#70773a', (x, y, z), (w, w * .9, h), 2, x * 9 + 2, .45, f=2.2, sink=.3, tris=60)

@K.model(256, 48, quality=80)
def shrub():
    """desert scrub: a few dry, silvery tufts"""
    q = random.Random(4)
    for k in range(3):
        cx, cy = ((0, 0), (.11, .05), (-.08, .09))[k]
        for i in range(11):
            a = i * 2.4 + k; e = .4 + q.random() * .9; l = (.11 + q.random() * .06) * (1 if k == 0 else .7); d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * l; w = Vector((-math.sin(a), math.cos(a), 0)) * .016; b = Vector((cx, cy, 0)); bm = bmesh.new(); v = [bm.verts.new(p) for p in (b - w * .4, b + d * .6 - w, b + d, b + d * .6 + w)]; bm.faces.new(v); u = [bm.verts.new(x.co - Vector((0, 0, .002))) for x in v]; bm.faces.new(u[::-1]); obj(bm, 'leaf:#8d8648' if i % 3 else 'leaf:#a08a55')

@K.model(256, 48, quality=80)
def juniper():
    """the junipers of the Sarawat heights"""
    tube('wood:#6b4c34', [(0, 0, 0), (.01, 0, .16)], [.03, .022], 6, closed_ends=False, up=(0, 1, 0))
    for z, w, h, x in ((.08, .34, .24, 0), (.20, .29, .24, .02), (.34, .21, .22, -.01), (.47, .13, .20, .01)): rock('leaf:#4a6136', (x, 0, z), (w, w * .92, h), 2, z * 20, .5, f=2.6, sink=.15, tris=70)

def jebel(seed, peaks, tris):
    for i, (x, y, w, d, h) in enumerate(peaks):
        r = rock(S, (x, y, -.02), (w, d, h), 5, seed * 5 + i, .24, 0, 1.5, sink=.36)
        for v in r.data.vertices:  # fluted sides, worn ledges
            c = Vector((x, y, 0)); p = v.co - c; a = math.atan2(p.y, p.x); t = max(0, min(1, v.co.z / h)); fl = .06 * math.sin(a * 9 + noise.noise(v.co * 3) * 5) * math.sin(t * PI); s = .028 * math.sin(v.co.z * 26 + noise.noise(v.co * 2) * 3); k = 1 + fl + s + .20 * (1 - t) ** 5; v.co = c + Vector((p.x * k, p.y * k, p.z))
        thin(r, int(tris * w * d / sum(q[2] * q[3] for q in peaks))); K.sharp(r, .9)
    lathe('sand:#c67f4a', [(1.0, 0), (.8, .025), (.55, .06), (0, .08)], (0, 0, -.012), 22, wearby=.03, sc=(1.0, .92, 1), cap=False)
@K.model(512, 40)
def jebel0(): jebel(1, ((0, .05, .92, .82, 1.0), (.42, -.24, .62, .54, .66), (-.46, -.16, .66, .58, .74), (-.12, -.5, .5, .4, .36), (.3, .46, .56, .5, .6)), 1300)
@K.model(512, 40)
def jebel1(): jebel(2, ((-.24, .08, .86, .76, .92), (.34, .12, .72, .66, 1.0), (.08, -.42, .66, .5, .52), (-.6, -.3, .4, .4, .4), (.66, -.3, .4, .36, .34)), 1300)
@K.model(512, 40)
def jebel2(): jebel(3, ((.02, .0, 1.12, .8, .84), (-.5, .3, .5, .46, 1.0), (.56, .28, .5, .44, .66), (.36, -.5, .5, .36, .4), (-.44, -.46, .46, .4, .5)), 1300)
@K.model(256, 40)
def hill0():
    """low outcrops, worn round"""
    for x, y, w, h in ((-.12, .1, 1.1, 1.0), (.5, -.25, .8, .62), (-.55, -.3, .7, .5), (.42, .48, .6, .4), (-.2, -.68, .5, .26), (.82, .2, .4, .22)): thin(rock(S, (x, y, 0), (w, w * .8, h), 3, x * 9 + y, .3, 0, 1.6, sink=.3), 120)
@K.model(128, 40)
def stone():
    """one boulder, for scattering"""
    thin(rock(S, (0, 0, .3), (1, .9, .75), 3, 4, .22, 0, 1.4), 70)
@K.model(256, 40)
def hill1():
    """a crescent dune"""
    def f(u, v):
        a = (u - .5) * 3.6; r = .16 + .84 * v; x, y = math.sin(a) * r * .95, -math.cos(a) * r * .8 + .18; ridge = math.exp(-((r - .55) / .2) ** 2) * math.cos(a * .5) ** 1.5; return Vector((x, y, max(0, (ridge if r > .55 else ridge ** 2.4)) * .95 * min(1, (1 - v) * 4)))
    o = sheet('sand:#b9763a:#d99e5c', f, 26, 16, False); o.data.flip_normals(); sharp(o, .6)
