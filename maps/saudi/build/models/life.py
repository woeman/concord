"""Animals, people, camps, boats, wells and gardens."""
from kit import *
import __main__ as K
from __main__ import MUD, MUD2, MUDL

def beast(sit=False, hide='hide:#c08f58'):
    """a dromedary, facing +x: limbs laid as tubes, fused into one skin, then smoothed"""
    was = set(bpy.data.objects); z = -.33 if sit else 0
    tube(hide, [(-.27, 0, .60 + z), (-.18, 0, .63 + z), (0, 0, .64 + z), (.16, 0, .60 + z), (.26, 0, .58 + z)], [(.05, .06), (.105, .13), (.125, .155), (.11, .14), (.05, .07)], 12)
    tube(hide, [(-.13, 0, .70 + z), (-.05, 0, .84 + z), (.03, 0, .85 + z), (.10, 0, .71 + z)], [.07, .062, .058, .06], 10, up=(0, 1, 0))
    tube(hide, [(.20, 0, .58 + z), (.33, 0, .52 + z), (.44, 0, .60 + z), (.49, 0, .76 + z), (.515, 0, .90 + z)], [(.075, .095), (.06, .075), (.046, .054), (.038, .042), (.042, .042)], 10, up=(0, 1, 0))
    tube(hide, [(.47, 0, .925 + z), (.54, 0, .925 + z), (.62, 0, .895 + z), (.675, 0, .875 + z)], [.042, .046, .034, .026], 10); [tube(hide, [(.49, s * .03, .95 + z), (.47, s * .05, .975 + z)], [.014, .008], 6) for s in (-1, 1)]
    for s in (-1, 1):
        if sit: tube(hide, [(.15, s * .08, .26), (.25, s * .10, .07), (.10, s * .11, .035), (.04, s * .11, .032)], [.05, .035, .028, .026], 8, up=(0, 1, 0)); tube(hide, [(-.19, s * .08, .28), (-.06, s * .13, .09), (-.20, s * .13, .045), (-.29, s * .125, .035)], [.09, .055, .036, .028], 8, up=(0, 1, 0))
        else: tube(hide, [(.17, s * .075, .56), (.18, s * .075, .32), (.175, s * .075, .29), (.17, s * .075, .06), (.18, s * .075, .0)], [.055, .03, .033, .02, .034], 8, up=(0, 1, 0)); tube(hide, [(-.17, s * .075, .60), (-.13, s * .08, .40), (-.20, s * .08, .30), (-.18, s * .075, .06), (-.17, s * .075, .0)], [.085, .05, .034, .02, .034], 8, up=(0, 1, 0))
    tube(hide, [(-.29, 0, .63 + z), (-.345, 0, .55 + z), (-.35, 0, .40 + z)], [.016, .012, .018], 6, up=(0, 1, 0))
    P = [o for o in bpy.data.objects if o not in was]; bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in P]; bpy.context.view_layer.objects.active = P[0]; bpy.ops.object.join(); o = P[0]
    md = o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = .013; apply(o); md = o.modifiers.new('s', 'SMOOTH'); md.factor = .5; md.iterations = 5; apply(o)
    for p in o.data.polygons: p.use_smooth = True
    thin(o, 1500); return o
def saddle(z=0, a='cloth:#a5331f:#e9c069:14', load=True, tassel=True):
    sheet(a, lambda u, v: Vector((-.15 + u * .27, .175 * math.sin((v - .5) * 3.5), .665 + z + .14 * math.cos((v - .5) * 3.5) * (1 + .22 * math.sin(u * PI)) - (.07 if abs(v - .5) > .44 else 0) - .02)), 6, 12, True, True, .012)
    if load:
        for s in (-1, 1): box('cloth:#8a5a34:#c79a5c:22', (-.02, s * .20, .50 + z), (.24, .10, .20), 0, .03, .06, seg=2); rod('plain:#4a3020', (-.02 - .09, s * .254, .49 + z), (-.02 - .09, s * .2, .72 + z), .006, 4); rod('plain:#4a3020', (.07, s * .254, .49 + z), (.07, s * .2, .72 + z), .006, 4)
        tube('cloth:#2b6a72:#d9b45e:16', [(-.17, -.10, .80 + z), (.09, -.10, .80 + z)], .045, 8); tube('cloth:#a5331f:#e9c069:16', [(-.17, .10, .80 + z), (.09, .10, .80 + z)], .045, 8)
@K.model(512, 48)
def camel(): beast(); saddle()
@K.model(512, 48)
def camel2(): beast(False, 'hide:#a8733f'); saddle(0, 'cloth:#1f5f6b:#e3c98c:14')
@K.model(512, 48)
def camel3(): beast(True, 'hide:#cda371'); saddle(-.33, 'cloth:#a5331f:#e9c069:14', False)

@K.model(256, 48)
def person():
    """a traveller in a long robe and headcloth"""
    lathe('cloth:#efe6d2:#e2d5ba:3', [(.17, 0), (.15, .1), (.125, .5), (.15, .78), (.13, .92), (.05, .98)], n=14, sc=(1, .8, 1)); lathe('plain:#9a6440', [(.03, .94), (.075, 1.0), (.085, 1.07), (.06, 1.15), (0, 1.18)], n=12); lathe('cloth:#b5402c:#f1e6cf:22', [(.125, .93), (.115, 1.02), (.1, 1.12), (.06, 1.2), (0, 1.22)], (0, .018, 0), n=14, arc=2 * PI, sc=(1, .95, 1)); box('plain:#9a6440', (0, -.082, 1.02), (.085, .03, .085), bev=.01); lathe('plain:#1c1512', [(.098, 1.13), (.108, 1.145), (.098, 1.16)], (0, .018, 0), 14, cap=False)
    lathe('cloth:#7a4a28:#94613a:9', [(.185, .1), (.165, .5), (.168, .8), (.12, .93)], (0, .03, 0), n=14, cap=False, sc=(1, .82, 1)); [tube('cloth:#7a4a28:#94613a:9', [(s * .13, 0, .84), (s * .2, -.03, .62), (s * .15, -.12, .5)], [.05, .05, .042], 8, up=(0, 1, 0)) for s in (-1, 1)]; rod('wood:#6b4327', (.17, -.15, 0), (.15, -.13, 1.05), .012, 5)

@K.model(1024, 48)
def tent():
    """a long black tent of woven goat hair, open at the front, with its striped dividing cloth, rugs and coffee hearth"""
    X = [-.62, -.31, 0, .31, .62]; top = lambda u: .27 + .035 * math.cos(u * 4 * 2 * PI) - .03 * (2 * u - 1) ** 2
    def roof(u, v):  # v: 0 the front edge, .4 the ridge, 1 the back edge
        x = -.64 + 1.28 * u; e = 1 if v == .4 else 0
        if v < .4: t = v / .4; return Vector((x, -.30 + .22 * t, .19 + .02 * math.cos(u * 8 * PI) + (top(u) - .20) * t ** .8 - .02 * math.sin(t * PI)))
        t = (v - .4) / .6; return Vector((x * (1 + .04 * t), -.08 + .40 * t, top(u) * (1 - t) ** 1.0 + .06 * t - .03 * math.sin(t * PI)))
    sheet('cloth:#2a2220:#453834:9', roof, 24, 10, True, True, .008)
    sheet('cloth:#2f2724:#5a4840:11', lambda u, v: Vector((-.66 + 1.32 * u, .32 + .012 * math.sin(u * 40), .075 * (1 - v))), 24, 1, True, True, .006)
    for s in (-1, 1): sheet('cloth:#2f2724:#5a4840:11', lambda u, v, s=s: Vector((s * (.645 + .02 * u), -.26 + .58 * u, (.2 * (1 - u) ** .8 + .06) * (1 - v))), 6, 2, True, True, .006)
    sheet('cloth:#8f2a1c:#e6d3a8:8:Z', lambda u, v: Vector((.08 + .012 * math.sin(u * 9), -.24 + .44 * u, .24 * (1 - v) * (1 - .5 * u))), 8, 3, True, True, .008)
    for x in X: rod('wood:#8c6038', (x * .96, -.30, 0), (x * .96, -.28, .2), .009, 6); rod('wood:#8c6038', (x * .96, -.08, 0), (x * .96, -.08, .27), .009, 6)
    for x in X:
        for y, e, z in ((-.29, -.56, .2), (.33, .54, .06)): rod('plain:#b39a6e', (x, y, z), (x * 1.12, e, 0), .0035, 3)
    for x, w, c in ((-.42, .3, 'cloth:#a5331f:#e9c069:12'), (-.12, .26, 'cloth:#1f5f6b:#e3c98c:12'), (.36, .4, 'cloth:#b5662a:#5c1c12:12')): box(c, (x, -.1, .002), (w, .3, .008), bev=0)
    for i in range(5): tube(['cloth:#a5331f:#e9c069:18', 'cloth:#1f5f6b:#e3c98c:18'][i % 2], [(-.55 + i * .12, .12, .035), (-.46 + i * .12, .12, .035)], .028, 8)
    lathe('plain:#6e4a34:.4', [(.06, 0), (.055, .018), (.03, .01), (0, .008)], (-.28, -.42, 0), 12); lathe('plain:#ff8a2a', [(.026, .008), (0, .03)], (-.28, -.42, 0), 8); [lathe('plain:#c79a3e', [(.014, 0), (.02, .016), (.009, .035), (.013, .046), (0, .058)], (-.24 + i * .045, -.36, 0), 10) for i in range(3)]

@K.model(1024, 48)
def dhow():
    """a sambuk under its lateen sail, bow to +x"""
    L = .95; n = 22
    def hull(u, v):  # u along, v from keel to rail
        x = -.5 + u; bm = max(0, 1 - abs((u - .46) / .56) ** 2.6) ** .75; b = .15 * bm + (.055 if u < .06 else 0) * v; rail = .15 + .11 * max(0, u - .55) ** 1.4 * 2.6 + .09 * max(0, .3 - u) ** 1.2 * 2.6; keel = .10 * max(0, (u - .74) / .26) ** 1.6; w = b * math.sin(min(1, .12 + v * .9) * PI / 2) ** .8 * (0 if v == 0 else 1)
        return x + .10 * v * max(0, (u - .7) / .3), w, keel + (rail - keel) * v
    for s in (-1, 1): sheet('wood:#6d4022', lambda u, v, s=s: Vector((hull(u, v)[0], s * hull(u, v)[1], hull(u, v)[2])), n, 6, True, True, .008)
    sheet('wood:#a87a48', lambda u, v: Vector((hull(.05 + u * .87, .72)[0], (v - .5) * 2 * hull(.05 + u * .87, .72)[1] * .97, hull(.05 + u * .87, .72)[2])), n, 2, True, False, .006)
    for s in (-1, 1):
        tube('plain:#e8dcc0', [Vector((hull(k / n, .93)[0], s * (hull(k / n, .93)[1] + .004), hull(k / n, .93)[2])) for k in range(n + 1)], .007, 5); tube('plain:#1f6f78', [Vector((hull(k / n, .8)[0], s * (hull(k / n, .8)[1] + .004), hull(k / n, .8)[2])) for k in range(n + 1)], .007, 5)
    box('wood:#7d4c2a', (-.42, 0, .19), (.17, .2, .06), bev=.006); box('wood:#a87a48', (-.42, 0, .25), (.19, .22, .012), bev=.003); [rod('wood:#5b3820', (-.5 + i * .055, s * .1, .25), (-.5 + i * .055, s * .1, .3), .004, 4) for i in range(4) for s in (-1, 1)]; [rod('wood:#5b3820', (-.51, s * .1, .3), (-.33, s * .1, .3), .005, 4) for s in (-1, 1)]
    rod('wood:#8c6038', (.04, 0, .08), (.10, 0, .86), .014, 8, .008); a, b = Vector((.50, -.03, .24)), Vector((-.34, -.05, 1.10)); rod('wood:#8c6038', a, b, .010, 6, .006); c = Vector((-.44, .05, .30))
    def sail(u, v): p = a.lerp(b, .02 + .96 * u); q = a.lerp(c, u); r = p.lerp(q, v); r.y -= .13 * math.sin(v * PI * .9) * math.sin(min(1, u * 1.05) * PI) ** .7; return r
    sheet('cloth:#f0e2c2:#e2cfa6:9', sail, 14, 10, True, True, .005); rod('plain:#b39a6e', (.10, 0, .84), (.52, 0, .28), .003, 3); rod('plain:#b39a6e', (.10, 0, .84), (-.46, 0, .28), .003, 3)
    for x, y in ((-.12, .05), (-.05, -.05), (.18, .02), (.24, -.03)): lathe('cloth:#a98a5c:#8f7048:20', [(.03, 0), (.036, .03), (.02, .06), (0, .064)], (x, y, .12), 8)

@K.model(1024, 40)
def haddaj():
    """Bir Haddaj at Tayma: a great stone-lined well, eighteen metres across, ringed by wooden draw-wheels"""
    lathe('cut:#cf9a68', [(.60, 0), (.60, .055), (.42, .055), (.40, .03), (.385, -.0), (.385, .012), (0, .012)], n=36); lathe('brick:#b8875a', [(.418, .056), (.40, .012)], n=36, cap=False); lathe('water', [(.392, .016), (0, .016)], n=36, smooth=False, cap=False)
    for i in range(18): a = i / 18 * 2 * PI; box('cut:#dcae7c', (math.cos(a) * .435, math.sin(a) * .435, .05), (.10, .05, .018), a + PI / 2, .005)
    for i in range(14):
        a = i / 14 * 2 * PI + .1
        def frame():
            for s in (-1, 1): rod('wood:#8a5a34', (.56, s * .06, 0), (.45, s * .042, .24), .010, 6); rod('wood:#8a5a34', (.42, s * .055, .04), (.46, s * .042, .24), .009, 6)
            rod('wood:#6b4327', (.452, -.07, .225), (.452, .07, .225), .009, 6); lathe('wood:#a87242', [(.034, -.014), (.048, -.014), (.042, 0), (.048, .014), (.034, .014)], (.452, 0, .225), 14, rx=PI / 2, cap=False); [rod('wood:#a87242', (.452 - .04 * math.cos(q), 0, .225 - .04 * math.sin(q)), (.452 + .04 * math.cos(q), 0, .225 + .04 * math.sin(q)), .004, 4) for q in (0, 1.05, 2.1)]
            rod('plain:#c2a674', (.412, 0, .22), (.37, 0, .03), .003, 3); rod('plain:#c2a674', (.452, 0, .268), (.68, 0, .1), .003, 3)
        group(frame, rz=a)
    for i in range(12): a = i / 12 * 2 * PI + .35; K.palm((math.cos(a) * (.80 + .05 * (i % 2)), math.sin(a) * (.78 + .05 * (i % 2)), 0), .40 + .05 * (i % 3), i + 20, 11, .20)

@K.model(768, 40)
def pool():
    """a stepped stone pool on the road from Kufa to Makkah, one of those Zubaydah paid for, with its settling tank and keeper's house"""
    p = [(.56, 0), (.56, .06), (.50, .06)]; r, z = .50, .06
    for k in range(4): z -= .014; p += [(r, z), (r - .035, z)]; r -= .035
    lathe('cut:#cf9e6c', p, n=40, smooth=False, cap=False); lathe('water', [(r + .01, z + .003), (0, z + .003)], n=40, smooth=False, cap=False)
    for i in range(6): a = i / 6 * 2 * PI + .2; box('cut:#d8ab7a', (math.cos(a) * .56, math.sin(a) * .56, 0), (.07, .07, .075), a, .008)
    box('cut:#cf9e6c', (-.72, -.05, 0), (.30, .26, .05), bev=.006); box('water', (-.72, -.05, .045), (.24, .20, .008), bev=0); box('cut:#c08f60', (-.57, -.05, 0), (.08, .07, .055), bev=.004); K.hall(MUD, (.62, .34, 0), (.26, .22, .20), -.3, .04); K.door((.59, .24, 0), .055, .1, -.3, painted=False); K.palm((.8, .16, 0), .4, 1, 11, .2); K.palm((-.62, .3, 0), .36, 4, 11, .19)

@K.model(768, 40)
def salt():
    """salt pans at Kaf, drying from green water to white crust"""
    q = random.Random(3); C = [('water', 0), ('plain:#a9c4b8', 1), ('plain:#e8e2d4', 1), ('plain:#f6f2e8', 1)]
    box('sand:#c99a62', (0, 0, -.004), (1.3, .92, .014), bev=.008, wearby=.01, cuts=4)
    for i in range(5):
        for j in range(3): x, y = -.50 + i * .25, -.28 + j * .27; box('mud:#b58454', (x, y, 0), (.235, .255, .026), q.random() * .06, .006); box(C[min(3, max(0, (i + j) // 2))][0], (x, y, .02), (.195, .215, .010), 0, 0)
    for i in range(7): lathe('plain:#fbf8f0:.1', [(.075, 0), (.045, .05), (.012, .095), (0, .1)], (-.48 + i * .15, .42 + (i % 2) * .05, 0), 14, wearby=.006)

@K.model(768, 40)
def grove():
    """a date grove, watered by a channel"""
    for i in range(3): [box(['field:#8f8c48', 'field:#a8954e', 'field:#7d8040'][(i + j) % 3], (-.36 + i * .36, -.3 + j * .2, 0), (.3, .17, .010 + .002 * j), .03 * (i - j), .003) for j in range(4)]
    for x in (-.18, .18): box('water', (x, 0, .004), (.024, .84, .012), bev=0)
    for i in range(4):
        for j in range(5): K.palm((-.46 + i * .30 + (j % 2) * .05, -.36 + j * .18, .01), .42 + ((i * 3 + j) % 4) * .05, i * 7 + j, 11, .20, seg=3)

@K.model(768, 40)
def roses():
    """Taif's rose gardens: hedged rows in flower, a stone wall and the still-house"""
    box('sand:#b98a5a', (0, 0, -.002), (1.2, .84, .012), bev=.006)
    for j in range(5):
        for i in range(9): rock('rose', (-.5 + i * .125, -.34 + j * .125, .006), (.15, .085, .07), 2, i + j * 11, .22, tris=44)
    for x, y, w, d in ((0, -.42, 1.2, .03), (-.6, 0, .03, .84), (.6, 0, .03, .84)): box('slate', (x, y, 0), (w, d, .05), bev=.006, wearby=.004, cuts=3)
    K.hall('coral:#e4cda4', (-.22, .36, 0), (.44, .2, .2), 0, .03, mw=.06, mh=.03); K.door((-.22, .255, 0), .06, .11); [box('plain:#3a2416', (-.22 + s * .14, .257, .09), (.04, .01, .055), bev=0) for s in (-1, 1)]; lathe('plain:#b5743a', [(.05, 0), (.055, .05), (.03, .08), (.012, .1), (.012, .13)], (.2, .34, 0), 14); lathe(MUD2, [(.07, 0), (.06, .02)], (.2, .34, 0), 14)

def fuse(parts, tris, vox=.013, it=4):
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in parts]; bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = parts[0]
    md = o.modifiers.new('r', 'REMESH'); md.mode = 'VOXEL'; md.voxel_size = vox; apply(o); md = o.modifiers.new('s', 'SMOOTH'); md.factor = .5; md.iterations = it; apply(o)
    for p in o.data.polygons: p.use_smooth = True
    return thin(o, tris)
def grazer(hide, legs, neck, head, tris=420, body=.115):
    z = legs; P = [tube(hide, [(-.27, 0, z + .13), (-.2, 0, z + .14), (0, 0, z + .13), (.19, 0, z + .15), (.26, 0, z + .16)], [.05, body, body * 1.08, body, .06], 10), tube(hide, neck, [.075, .055, .05], 8, up=(0, 1, 0)), tube(hide, head, [.05, .055, .03], 8, up=(0, 1, 0)), tube(hide, [(-.28, 0, z + .17), (-.33, 0, z + .05)], [.02, .012], 6, up=(0, 1, 0))]
    for s in (-1, 1): P += [tube(hide, [(x, s * .06, z + .1), (x + .01, s * .065, z * .5), (x, s * .065, 0)], [.05, .024, .026], 6, up=(0, 1, 0)) for x in (-.18, .17)]
    return fuse(P, tris)
@K.model(256, 48)
def goat():
    """one of a Najdi flock"""
    grazer('hide:#e9dcc2', .26, [(.2, 0, .42), (.30, 0, .52), (.33, 0, .60)], [(.31, 0, .61), (.38, 0, .60), (.46, 0, .55)]); [tube('plain:#4a3626', [(.32, s * .025, .64), (.27, s * .06, .70), (.22, s * .09, .66)], [.014, .011, .004], 5, up=(0, 1, 0)) for s in (-1, 1)]
@K.model(256, 48)
def oryx():
    """the Arabian oryx: white, with long straight horns"""
    grazer('hide:#f4ead6', .36, [(.2, 0, .54), (.31, 0, .66), (.35, 0, .78)], [(.33, 0, .80), (.40, 0, .78), (.50, 0, .70)], 460); [tube('plain:#2c1f18', [(.33, s * .022, .83), (.25, s * .04, 1.02), (.15, s * .05, 1.20)], [.015, .011, .004], 5, up=(0, 1, 0)) for s in (-1, 1)]
    for x in (-.18, .17): [cyl('plain:#5b3a26', (x, s * .065, 0), .029, .16, 8) for s in (-1, 1)]
