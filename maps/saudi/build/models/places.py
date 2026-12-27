"""Towns and buildings, region by region."""
from kit import *
import __main__ as K
from __main__ import MUD, MUD2, MUDL

@K.model(1024, 40)
def castle():
    """a mud-brick fort of Najd, after Al Masmak in Riyadh: four round towers, a tall inner keep, one studded gate"""
    w, h = .92, .30; t = .055
    for x, y, a, b in ((0, -w / 2, w, 0), (0, w / 2, w, 0), (-w / 2, 0, w, 1), (w / 2, 0, w, 1)):
        rz = PI / 2 * b; box(MUD, (x, y, 0), (a, t * 1.5, h), rz, .01, 0, .006, 6, tapery=.3); K.merlons(MUD, x - (0 if b else a / 2), y - (a / 2 if b else 0), x + (0 if b else a / 2), y + (a / 2 if b else 0), h - .003, .075, .058, .032)
    K.slots((0, -w / 2 - t * .66, 0), .8, .2, 10, 0, .02)
    for x in (-1, 1):
        for y in (-1, 1): K.tower(MUD2, (x * w / 2, y * w / 2, 0), .125, .50)
    K.hall(MUDL, (-.05, .12, 0), (.5, .42, .36), 0, .06); K.hall(MUD, (.02, .17, .33), (.26, .24, .27), 0, .08); K.slots((-.05, -.088, 0), .44, .26, 6); K.slots((.02, .058, 0), .22, .52, 3)
    K.hall(MUD2, (.3, -.1, 0), (.2, .26, .2), 0, .05); K.hall(MUDL, (-.32, -.17, 0), (.17, .2, .17), 0, .05)
    box(MUD2, (0, -w / 2 - .012, 0), (.26, .13, .36), 0, .012, .08, .005, 3); K.merlons(MUD2, -.11, -w / 2 - .045, .11, -w / 2 - .045, .357, .06, .05, .03); K.door((0, -w / 2 - .072, 0), .105, .19)
    box('sand:#cf9a5e', (0, 0, 0), (w, w, .012), bev=0); K.palm((.2, -.3, .01), .34, 4, 11, .15)

def slates(at, r, h, rz=0, bands=6, win=True):
    """a tower house of the Asir highlands: dry stone, a skirt of slates jutting out over every course to throw off rain, bright shutters"""
    was = set(bpy.data.objects); t = .16; box('slate', (0, 0, 0), (r * 2, r * 2, h), 0, .008, t, .004, 2)
    for k in range(1, bands): u = 1 - t * k / bands; z = h * k / bands; box('plain:#5a4638', (0, 0, z), (r * 2 * u + .034, r * 2 * u + .034, .008), 0, 0, -.05)
    u = 1 - t; box('coral:#f2e8d2', (0, 0, h - .004), (r * 2 * u + .012, r * 2 * u + .012, .03), bev=.004); box('mud:#b88a5e', (0, 0, h + .02), (r * 2 * u - .03, r * 2 * u - .03, .008), bev=0)
    for a in (-1, 1):
        for b in (-1, 1): prism('coral:#f2e8d2', [(-.022, 0), (.022, 0), (.008, .05), (-.008, .05)], .03, (a * r * u * .88, b * r * u * .88 - .015, h + .024))
    if win:
        C = ['plain:#2f7fa0', 'plain:#c0452f', 'plain:#3f8a55', 'plain:#dfa22f']
        for k in range(1, bands):
            z = h * (k + .28) / bands; w = r * (1 - t * z / h)
            for s, rr in ((-1, 0), (1, 0), (-1, PI / 2), (1, PI / 2)):
                for o in (box('coral:#f4ead6', (s * r * .4, -w - .001, z), (.05, .012, .062), bev=0), box(C[(k + (s > 0)) % 4], (s * r * .4, -w - .007, z + .008), (.03, .01, .044), bev=0)): place(o, rz=rr)
    K.door((0, -r - .001, 0), .05, .09, 0, 'plain:#2f7fa0', 'coral:#f4ead6', False)
    for o in [o for o in bpy.data.objects if o not in was]: place(o, at, rz)

@K.model(1024, 40)
def almaa():
    """Rijal Almaa: tower houses of slate and white quartz stepping up a green mountainside"""
    rock('rock:#8d6a4c:#a98a62', (0, .2, 0), (1.5, 1.15, .52), 4, 5, .22, 0, 1.2, sink=.3, tris=1500)
    for x, y, z, r, h, a in ((-.42, -.12, .10, .125, .46, .1), (-.10, .02, .22, .14, .62, -.05), (.24, -.06, .16, .125, .52, .12), (.50, .10, .16, .115, .44, -.1), (-.30, .30, .30, .12, .50, 0), (.16, .32, .32, .13, .54, .08), (-.62, .16, .14, .10, .34, .2)): slates((x, y, z - .06), r, h, a, 6 if h > .5 else 5)
    slates((-.16, -.36, 0), .105, .32, .15, 4); slates((.40, -.38, 0), .10, .28, -.12, 4)
    for i in range(16): a = i * 2.4; q = .5 + .28 * (i % 4) / 3; rock('leaf:#5c7038', (math.cos(a) * q * 1.25, math.sin(a) * q * .8 + .1, .02), (.15, .15, .13), 2, i, .5, tris=40)

@K.model(1024, 40)
def najran():
    """mud tower houses of Najran, raised course on course, white at the head and round the windows"""
    def house(r, h, n):
        for k in range(n): u = 1 - .2 * k / n; hh = h / n; box('mud:#c4905c' if k % 2 else 'mud:#b9834f', (0, 0, k * hh), (r * 2 * u, r * 2 * u, hh * 1.01), 0, .010, -.012, 0)
        u = .8; box('coral:#f5ecd9', (0, 0, h - .006), (r * 2 * u + .006, r * 2 * u + .006, .034), bev=.004); box('mud:#c4905c', (0, 0, h + .025), (r * 2 * u - .03, r * 2 * u - .03, .006), bev=0); K.merlons('coral:#f5ecd9', -r * u, -r * u + .012, r * u, -r * u + .012, h + .026, .05, .04, .024); K.merlons('coral:#f5ecd9', -r * u, r * u - .012, r * u, r * u - .012, h + .026, .05, .04, .024)
        for s in (-1, 1): K.merlons('coral:#f5ecd9', s * (r * u - .012), -r * u, s * (r * u - .012), r * u, h + .026, .05, .04, .024)
        for k in range(1, n - 1, 1):
            z = h * (k + .3) / n; w = r * (1 - .2 * k / n)
            for s in (-1, 1):
                for rr in (0, PI / 2, -PI / 2):
                    for o in (box('coral:#f5ecd9', (s * r * .42, -w - .001, z), (.044, .01, .058), bev=0), box('plain:#2c1a10', (s * r * .42, -w - .006, z + .007), (.026, .008, .04), bev=0)): place(o, rz=rr)
        K.door((0, -r - .001, 0), .05, .085, 0, 'wood:#6b4024', 'coral:#f5ecd9', False)
    for x, y, r, h, n, a in ((-.40, .02, .15, .62, 8, .1), (.02, .22, .17, .78, 9, -.06), (.42, .06, .145, .56, 7, .12), (-.12, -.32, .125, .38, 5, -.1), (.30, -.36, .12, .34, 5, .2)): group(house, r, h, n, at=(x, y, 0), rz=a)
    for x, y, w, d in ((-.42, -.42, .34, .24), (.62, -.2, .22, .34)): box('field:#8a8f46', (x, y, 0), (w, d, .012), bev=0)
    for i, (x, y) in enumerate(((-.62, -.22), (-.62, .28), (.68, .34), (.64, -.46), (-.3, -.52), (.06, -.58), (-.2, .5), (.36, .48))): K.palm((x, y, 0), .34 + (i % 3) * .05, i, 11, .19)

def bay(x, y, z, w, h, d, col):  # a carved wooden window bay (rawshan)
    box(col, (x, y - d / 2, z), (w, d, h), bev=.003); box('wood:#9a6b42', (x, y - d / 2, z - .012), (w * 1.14, d * 1.25, .014), bev=0); box('wood:#9a6b42', (x, y - d / 2, z + h), (w * 1.2, d * 1.35, .014), bev=0)
    for k in (-1, 0, 1): box('wood:#6b4528', (x + k * w * .3, y - d - .002, z + h * .1), (w * .17, .006, h * .35), bev=0); box('wood:#6b4528', (x + k * w * .3, y - d - .002, z + h * .55), (w * .17, .006, h * .35), bev=0)

@K.model(1024, 40)
def balad():
    """Al-Balad, old Jeddah: tall houses of white coral stone hung with carved wooden bays"""
    W = ['wood:#b27a48', 'wood:#86a68c', 'wood:#a56c40', 'wood:#7ba3b0']
    def house(w, d, h, c):
        box(['coral:#eedcb8', 'coral:#e6cfa4', 'coral:#f0e0c0'][c % 3], (0, 0, 0), (w, d, h), bev=.008, wearby=.002, cuts=1); box('coral:#e2d0ae', (0, 0, h), (w * 1.03, d * 1.03, .022), bev=.004); box('coral:#d8c39c', (0, 0, h + .02), (w * .9, d * .88, .006), bev=0); K.merlons('coral:#eedcb8', -w / 2, -d / 2 + .01, w / 2, -d / 2 + .01, h + .02, .06, .035, .018)
        n = max(2, round(h / .155)); hh = h / n; col = W[c % 4]; box(['coral:#eedcb8', 'coral:#e6cfa4', 'coral:#f0e0c0'][(c + 1) % 3], (w * .2, d * .15, h), (w * .4, d * .5, .1), bev=.005)
        for k in range(1, n):
            for s in (-1, 1): bay(s * w * .25, -d / 2, k * hh, w * .25, hh * .62, .045, col)
        for q in (-1, 1):
            was = set(bpy.data.objects)
            for k in range(1, n): bay(0, -w / 2, k * hh, d * .28, hh * .62, .04, col)
            for o in [o for o in bpy.data.objects if o not in was]: place(o, rz=q * PI / 2)
        K.door((0, -d / 2 - .001, 0), .07, .11, 0, 'wood:#5b3820', 'coral:#d8c39c', False)
        for s in (-1, 1): box('wood:#5b3820', (s * w * .33, -d / 2 - .004, .04), (.045, .01, .06), bev=0)
    for i, (x, y, w, d, h, a) in enumerate(((-.42, .22, .30, .28, .60, 0), (-.05, .26, .32, .28, .74, .03), (.34, .22, .30, .28, .54, -.04), (-.40, -.18, .26, .26, .42, .05), (-.04, -.16, .28, .26, .50, -.03), (.34, -.18, .28, .26, .40, .04))): group(house, w, d, h, i, at=(x, y, 0), rz=a)
    for i in range(4): x = -.45 + i * .3; box('cloth:#b5432e:#f0e2c4:9' if i % 2 else 'cloth:#2f6f86:#f0e2c4:9', (x, -.42, .075), (.13, .09, .006), bev=0, rx=.2); [rod('wood:#6b4327', (x + a, -.46, 0), (x + a, -.46, .07), .004, 4) for a in (-.06, .06)]; box('wood:#8a5a34', (x, -.42, 0), (.1, .05, .03), bev=0)
    K.palm((.6, -.06, 0), .4, 3, 11, .18); K.palm((-.62, .02, 0), .36, 5, 11, .17)

@K.model(1024, 40)
def turaif():
    """At-Turaif at Diriyah: the mud-brick palaces above Wadi Hanifah"""
    rock('rock:#b9774a:#d6a06a', (0, .05, -.02), (1.62, 1.24, .22), 4, 8, .12, 0, 1.5, .3, sink=.4, tris=700)
    for x, y, w, d, h, a, m in ((-.36, .16, .44, .36, .42, .04, MUD), (.10, .24, .36, .32, .54, -.03, MUDL), (.46, .10, .28, .36, .36, .06, MUD2), (-.20, -.20, .34, .26, .28, .02, MUD2), (.20, -.16, .32, .24, .34, -.05, MUD), (-.54, -.14, .22, .26, .24, .1, MUDL)):
        K.hall(m, (x, y, .12), (w, d, h), a, .05); z = .12
        for r in (.5, .68, .84): K.slots((x + math.sin(a) * d * .48, y - math.cos(a) * d * .482, 0), w * .8, z + h * r, 5, a, .017)
        K.door((x + math.sin(a) * d * .5, y - math.cos(a) * d * .5, z), .05, .1, a)
    K.tower(MUD2, (-.64, .20, .08), .085, .50); K.tower(MUD, (.66, .30, .08), .085, .56); K.tower(MUDL, (.50, -.26, .06), .08, .40)
    for i, (x, y) in enumerate(((-.5, -.46), (-.3, -.52), (-.08, -.5), (.14, -.55), (.34, -.5), (.62, -.44))): K.palm((x, y, .0), .28 + (i % 3) * .04, i + 4, 11, .17)

@K.model(1024, 40)
def faw():
    """Qaryat al-Faw: the dug-out streets of Kinda's old capital, walls to the waist and a market with towers at its corners"""
    q = random.Random(4)
    for i in range(6):
        for j in range(4):
            if i > 3 and j < 2: continue
            x, y = -.62 + i * .24, -.38 + j * .26; w, d = .18, .19; h = lambda: .05 + q.random() * .075
            for a, b, c, e in ((0, -d / 2, w, .022), (0, d / 2, w, .022), (-w / 2, 0, .022, d), (w / 2, 0, .022, d * .6)): box('brick:#b8794a', (x + a, y + b, 0), (c, e, h()), 0, 0, .04, .008, 1)
    g = .40
    for a, b, c, e in ((0, -g / 2, g, .05), (0, g / 2, g, .05), (-g / 2, 0, .05, g), (g / 2, 0, .05, g)): box('brick:#c08452', (.5 + a, -.26 + b, 0), (c, e, .15), 0, .008, .02, .006, 2)
    for a in (-1, 1):
        for b in (-1, 1): box('brick:#ad6f43', (.5 + a * g / 2, -.26 + b * g / 2, 0), (.1, .1, .24 + .05 * (a == b)), 0, .008, .06, .008, 3)
    lathe('coral:#d9c39a', [(.05, 0), (.05, .035), (.034, .035), (.034, .01), (0, .01)], (.5, -.26, .015), 14)
    for i in range(5): x = -.5 + i * .13; cyl('cut:#dcae78', (x, .50, 0), .016, .1 + q.random() * .1, 10)

@K.model(768, 40)
def market():
    """a market under awnings beside a mud wall: Buraydah's dates and camels"""
    K.hall(MUD, (0, .34, 0), (.9, .16, .24), 0, .03); K.door((0, .255, 0), .09, .15)
    for i, (x, y, a) in enumerate(((-.36, .06, .06), (0, .02, -.04), (.36, .07, .05), (-.2, -.26, .1), (.2, -.28, -.08))):
        def stall():
            for u in (-.12, .12):
                for v in (-.08, .08): rod('wood:#7a4f2e', (u, v, 0), (u, v, .15 if v > 0 else .125), .006, 5)
            sheet(['cloth:#b23c28:#efdcb6:9', 'cloth:#d79a34:#f3e6c6:9', 'cloth:#1f6a72:#efdcb6:9'][i % 3], lambda p, q: Vector((-.15 + p * .3, -.12 + q * .22, .125 + q * .03 - .02 * math.sin(p * PI) * math.sin(q * PI))), 6, 4)
            box('wood:#8c6038', (0, -.01, 0), (.22, .11, .035), bev=.004)
            for k in range(6): lathe(['plain:#7d3d1c', 'plain:#c98a2e', 'plain:#93301f', 'plain:#5f6b2f'][(k + i) % 4], [(.018, 0), (.022, .012), (.012, .024), (0, .03)], (-.075 + (k % 3) * .075, -.035 + (k // 3) * .05, .035), 8)
        group(stall, at=(x, y, 0), rz=a)
    for i in range(7): lathe('plain:#a5623a:.3', [(.012, 0), (.028, .02), (.026, .042), (.012, .055), (.016, .062)], (-.48 + i * .05 + (i > 3) * .55, .18 - (i % 2) * .03, 0), 10)

def cube(w, d, h, m, a=0, at=(0, 0, 0), front=0, wins=2): K.hall(m, at, (w, d, h), a, .045, mw=.06, mh=.036, t=.02); K.slots((at[0] + math.sin(a) * d * .485, at[1] - math.cos(a) * d * .485, at[2]), w * .7, at[2] + h * .68, wins, a, .016)

@K.model(512, 40)
def house():
    """a courtyard house of Najd"""
    cube(.62, .36, .30, MUD, 0, (0, .2, 0), wins=4); cube(.24, .44, .2, MUD2, 0, (-.24, -.18, 0)); cube(.2, .22, .42, MUDL, 0, (.22, .24, 0)); box(MUD, (.1, -.38, 0), (.46, .035, .13), bev=.006); box(MUD, (.32, -.18, 0), (.035, .42, .13), bev=.006); K.door((.1, -.40, 0), .08, .115); K.door((.02, .015, 0), .07, .13); K.palm((.16, -.2, 0), .38, 2, 9, .17, seg=3)

@K.model(512, 40)
def house2():
    """two small houses and a palm"""
    cube(.44, .34, .26, MUDL, .06, (-.18, .1, 0), wins=3); cube(.3, .3, .2, MUD, -.1, (.26, .02, 0)); cube(.2, .2, .16, MUD2, 0, (-.1, .1, .23), wins=1); K.door((-.17, -.075, 0), .07, .13, .06); K.door((.25, -.135, 0), .06, .11, -.1); K.palm((.12, .32, 0), .46, 7, 9, .18, seg=3); lathe('plain:#a5623a:.3', [(.014, 0), (.03, .03), (.012, .06)], (.05, -.12, 0), 8)

@K.model(512, 40)
def house3():
    """a slate house of the south-west"""
    slates((-.14, .06, 0), .15, .46, 0, 5); slates((.2, .0, 0), .12, .28, .08, 3); box('field:#8a8c48', (.05, -.26, 0), (.6, .16, .012), bev=0); [rock('leaf:#5c7038', (-.2 + i * .11, -.26 + (i % 2) * .05, 0), (.11, .11, .08), 1, i, .3) for i in range(6)]

@K.model(1024, 40)
def town():
    """a walled quarter: flat roofs, a tall house and a tower"""
    for x, y, w, d, h, a, m in ((-.32, .26, .30, .26, .26, .03, MUD), (.02, .28, .28, .24, .34, -.04, MUDL), (.34, .24, .26, .28, .24, .05, MUD2), (-.34, -.04, .24, .24, .20, -.04, MUDL), (-.04, -.02, .26, .22, .28, .02, MUD2), (.30, -.06, .28, .22, .30, -.05, MUD), (-.24, -.30, .28, .18, .18, .05, MUD2), (.14, -.32, .24, .18, .22, -.03, MUDL), (.42, -.32, .18, .2, .16, .06, MUD)): cube(w, d, h, m, a, (x, y, 0), wins=3); K.door((x + math.sin(a) * d * .5, y - math.cos(a) * d * .5, 0), .05, .09, a, painted=False)
    K.tower(MUD, (-.52, .1, 0), .075, .44)
    for i, (x, y) in enumerate(((.54, .05), (-.5, -.22), (0, -.46), (.18, .1))): K.palm((x, y, 0), .34 + .04 * (i % 2), i, 9, .16, seg=3)

@K.model(768, 40)
def village():
    """a hamlet in its palm garden"""
    for x, y, w, d, h, a, m in ((-.28, .16, .26, .2, .18, .1, MUD), (.02, .24, .24, .2, .22, -.05, MUDL), (.3, .1, .22, .2, .16, .12, MUD2)): cube(w, d, h, m, a, (x, y, 0)); K.door((x + math.sin(a) * d * .5, y - math.cos(a) * d * .5, 0), .05, .09, a, painted=False)
    for x, y, c in ((-.26, -.2, '#7d8a42'), (0, -.22, '#93984e'), (.26, -.2, '#6d7c3a')): box('field:' + c, (x, y, 0), (.22, .26, .014), bev=0)
    for i, (x, y) in enumerate(((-.42, -.04), (-.4, -.36), (-.13, -.36), (.13, -.36), (.4, -.34), (.44, -.02), (.14, -.04), (-.14, -.05))): K.palm((x, y, 0), .34 + .05 * (i % 3), i + 2, 9, .17, seg=3)
    box('water', (0, -.075, .004), (.86, .022, .006), bev=0)

@K.model(768, 40)
def farm():
    """an oasis garden: a well with its wheel, beds of grain and clover, palms along the channel"""
    for i in range(3):
        for j in range(2): box(['field:#8a9444', 'field:#c4a24a', 'field:#6f7f3c'][(i + j) % 3], (-.3 + i * .28, -.24 + j * .3, 0), (.24, .25, .016), bev=.004, wearby=.003, cuts=3)
    for i in range(4): box(MUD2, (-.44 + i * .28 + .0, -.1, 0), (.02, .58, .022), bev=0)
    box('water', (-.02, -.09, .006), (.86, .02, .012), bev=0); cube(.26, .2, .17, MUD, .05, (-.3, .32, 0)); K.door((-.295, .22, 0), .05, .09, .05, painted=False)
    lathe('cut:#d3a472', [(.075, 0), (.075, .05), (.055, .05), (.055, .01), (0, .01)], (.22, .3, 0), 14)
    for s in (-1, 1): rod('wood:#7a4f2e', (.22 + s * .075, .3, .04), (.22 + s * .055, .3, .2), .008, 5)
    rod('wood:#7a4f2e', (.14, .3, .185), (.3, .3, .185), .006, 5); lathe('wood:#8c6038', [(.045, -.008), (.05, -.008), (.05, .008), (.045, .008)], (.22, .3, .185), 12, ry=PI / 2)
    for i, (x, y) in enumerate(((-.46, .08), (-.16, .1), (.1, .12), (.44, .1), (.46, -.26), (-.46, -.32), (.42, .36))): K.palm((x, y, 0), .36 + .05 * (i % 3), i + 9, 9, .17, seg=3)

@K.model(768, 40)
def goldmine():
    """Mahd adh-Dhahab, the 'cradle of gold': a cut in the hill, grinding stones and a smelting hearth"""
    r = rock('rock:#94573a:#c98a58', (0, .22, 0), (1.1, .72, .55), 4, 12, .22, 4, 1.3, sink=.3); cut(r, box('plain:#1d100a', (-.05, -.02, -.02), (.17, .3, .19), bev=0)); K.sharp(r, .8); thin(r, 1700)
    for s in (-1, 1): rod('wood:#6b4327', (-.05 + s * .08, -.10, 0), (-.05 + s * .07, -.10, .18), .012, 6)
    rod('wood:#6b4327', (-.16, -.10, .18), (.06, -.10, .18), .013, 6)
    lathe('plain:#8a6148:.4', [(.17, 0), (.1, .05), (0, .1)], (-.42, -.28, 0), 12, wearby=.012); lathe('plain:#a5714c:.4', [(.12, 0), (.07, .04), (0, .075)], (-.26, -.4, 0), 12, wearby=.01)
    lathe(MUD2, [(.075, 0), (.06, .09), (.036, .13), (.024, .13), (.024, .1), (0, .1)], (.34, -.26, 0), 14); box('plain:#ff9a3a', (.34, -.328, .01), (.035, .01, .035), bev=0)
    for x, y in ((.12, -.34), (.2, -.42)): lathe('basalt', [(.05, 0), (.05, .025), (0, .03)], (x, y, 0), 12); lathe('basalt', [(.022, .03), (.022, .05), (0, .055)], (x, y, 0), 10)
    for i in range(4): lathe('cloth:#a98a5c:#8f7048:20', [(.02, 0), (.03, .02), (.016, .05), (.02, .058)], (.44 + (i % 2) * .05, -.36 + (i // 2) * .05, 0), 8)

@K.model(512, 40)
def derrick():
    """Dammam No. 7, where oil was struck in 1938: one timber-and-steel derrick, its engine shed and tanks"""
    H, b = .95, .17; C = 'plain:#7a5a42:.3'; P = lambda sx, sy, t: Vector((sx * b * (1 - .78 * t), .1 + sy * b * (1 - .78 * t), H * t)); k = 6
    for i, (a, c) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        rod(C, P(a, c, 0), P(a, c, 1), .010, 4); d = ((1, -1), (1, 1), (-1, 1), (-1, -1))[i]
        for j in range(k): t0, t1 = j / k, (j + 1) / k; rod(C, P(a, c, t1), P(*d, t1), .0055, 4); rod(C, P(a, c, t0), P(*d, t1), .0045, 3)
    box('plain:#6b4a34', (0, .1, H), (.1, .1, .03), bev=.003); box('wood:#8c6a48', (0, .1, 0), (.42, .4, .025), bev=.004); box('plain:#a8835c', (-.32, .12, 0), (.2, .24, .12), bev=.004); prism('plain:#8a4630', [(-.115, 0), (.115, 0), (0, .06)], .26, (-.32, -.01, .12))
    for i in range(3): lathe('plain:#cfc0a4', [(.075, 0), (.075, .12), (.05, .135), (0, .145)], (-.05 + i * .17, -.28, 0), 18)
    rod('plain:#6b5442', (-.05, -.19, .02), (.0, .0, .02), .008, 6); rod('plain:#6b5442', (-.2, -.19, .02), (.36, -.19, .02), .008, 6)

@K.model(1024, 40)
def terraces():
    """mountain terraces of the south-west, planted with coffee under shade trees"""
    n = 7
    for k in range(n):
        w = 1.2 - k * .1; y = -.42 + k * .13; z = k * .062; f = lambda u, v, K=k, W=w, Y=y: 0
        bm = bmesh.new(); m = 14; T0, T1, B0 = [], [], []
        for i in range(m + 1): u = i / m - .5; bow = .16 * (1 - (2 * u) ** 2) + .012 * math.sin(i * 1.9 + k); T0.append(bm.verts.new((u * w, y - bow, z + .062))); B0.append(bm.verts.new((u * w * 1.01, y - bow - .008, max(0, z - .02)))); T1.append(bm.verts.new((u * (w - .1), y + .2 - bow * .8, z + .062)))
        for i in range(m): bm.faces.new((B0[i], B0[i + 1], T0[i + 1], T0[i]))
        o1 = obj(bm, 'slate', True); bm = bmesh.new(); a = [bm.verts.new(v.co) for v in o1.data.vertices]; g = lambda i, r: a[i * 3 + r]
        for i in range(m): bm.faces.new((g(i, 0), g(i + 1, 0), g(i + 1, 2), g(i, 2)))
        obj(bm, 'leaf:#8b8f46' if k % 2 else 'leaf:#a0944e'); sheet('slate', lambda u, v, w=w, y=y, z=z: Vector(((u - .5) * w, y - .16 * (1 - (2 * u - 1) ** 2) - .012 * math.sin(u * 14 * 1.9 + k) + v * .012, z + .06 + .012)), 14, 1, True, True, .012)
        for i in range(10 - k): u = (i + .5) / (10 - k) - .5; rock('leaf:#48642f' if i % 3 else 'leaf:#5d7a38', (u * w * .92, y - .16 * (1 - (2 * u) ** 2) + .07, z + .058), (.095, .09, .07), 1, i + k * 9, .35)
    group(slates, (0, 0, 0), .085, .24, 0, 3, at=(.1, .46, .42), rz=.1); rock('rock:#8d6a4c:#a98a62', (0, .52, 0), (1.1, .5, .52), 3, 2, .2, 3, tris=500)
    for i, (x, y, z) in enumerate(((-.42, .2, .3), (.44, .1, .25), (-.3, .44, .42), (.34, .4, .4))): rod('wood:#6b4f35', (x, y, z), (x + .01, y, z + .12), .012, 6); [rock('leaf:#5f7136', (x + dx, y + dy, z + .1), (.22, .2, .1), 2, i * 3 + j, .4, tris=60) for j, (dx, dy) in enumerate(((0, 0), (.06, .02), (-.05, .03)))]

@K.model(256, 40)
def beacon():
    """a watchtower on the caravan road"""
    K.tower(MUD, (0, 0, 0), .13, .62, .70)
@K.model(256, 40)
def ruin():
    """a fallen farmstead: stubs of mud brick going back to the ground"""
    q = random.Random(9)
    for x, y, w, d in ((-.3, .2, .4, .05), (-.48, 0, .05, .4), (-.12, -.02, .05, .34), (-.3, -.2, .3, .05), (.2, .1, .5, .05), (.42, -.08, .05, .36), (.2, -.26, .34, .05)): box('brick:#b67a4c', (x, y, 0), (w, d, .07 + q.random() * .17), 0, 0, .06, .022, 2)
    for i in range(6): rock('brick:#b67a4c', (q.random() - .5, (q.random() - .5) * .6, 0), (.12, .1, .06), 1, i, .4)
