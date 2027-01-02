"""What a player builds: two kinds of house, two citadels, a market stall; and the ships at sea."""
from parts import *

def house1():
    """a flat-roofed village house of stone and plaster with an upper room, an outside stair, jars and a vine over the door"""
    m = Model('house1'); apron(m, .56, .46, 'court', 20, 2)
    house(m, -.06, .06, .01, .62, .44, .30, 'mudwash', 0, 3, upper=False, things=False); house(m, -.20, .12, .305, .32, .30, .22, 'lime', 0, 8, foot='lime', upper=False, things=False)
    for i in range(7): m.box(.30, -.17 + i * .05, .01, .10, .05, .045 * (i + 1), 'field', k=.2)
    awning(m, .11, .02, .31, .22, .26, .13, 'red'); m.box(.11, .02, .312, .18, .2, .012, 'figs', k=.2); [jar(m, -.27 + i * .075, -.215, .012, .11, mat=['clay', 'claypale', 'clay'][i]) for i in range(3)]
    fig(m, -.43, -.16, .0, .30, 3); person(m, .05, -.27, .014, 1, .17, .3, 'jar'); m.lathe(.37, -.24, .012, [(.07, 0), (.06, .05), (.03, .08), (.024, .066), (0, .06)], 10, 'clay', k=.1); return m, 768
def house2():
    """a four-room house of the hill country: pillared yard in front, broad room behind, with an oven, jars and a goat"""
    m = Model('house2'); apron(m, .56, .50, 'court', 20, 5); w, d, h = .74, .60, .22; m.box(0, .19, .01, w, .22, .30, 'field', 'roof', k=.3)
    with m.at(0, .19, .31): parapet(m, w, .22, 0, 'mudwarm', .026, .045)
    m.box(-.17, .20, .31, .28, .17, .17, 'mudwarm', 'roof', k=.3); m.box(-.17, .112, .31, .07, .008, .12, DARK, k=.1); m.box(0, .076, .012, .09, .01, .16, DARK, k=.1); m.box(0, .07, .172, .13, .03, .02, 'timber', k=.1); windows(m, -.32, -.1, .078, .17, 2, .04, .05); windows(m, .1, .32, .078, .17, 2, .04, .05)
    for s in (-1, 1):
        m.box(s * (w / 2 - .025), -.11, .01, .05, .38, h, 'field', 'mudwarm', k=.25); m.box(s * .235, -.271, .01, .25, .05, h * .9, 'field', 'mudwarm', k=.25); [m.box(s * .17, -.21 + i * .11, .01, .045, .045, h * .86, 'honey', k=.15) for i in range(3)]; m.box(s * .26, -.09, h * .88 + .01, .23, .34 if s < 0 else .2, .03, 'roof', k=.3)
    for i in range(3): jar(m, .24 + i * .055, -.215, .012, .11, mat=['clay', 'claypale', 'clay'][i])
    m.lathe(.06, -.08, .012, [(.06, 0), (.052, .05), (.028, .08), (.02, .064), (0, .05)], 10, 'clay', k=.1); beast(m, -.06, -.17, .014, 'goat', .6, 1.7, 1); person(m, -.02, -.36, .012, 0, .17, -.3); m.box(.16, .2, .313, .24, .12, .012, 'flour', k=.2); return m, 768
def castle1():
    """a citadel of honey stone: four towers, a chambered gate and a hall with curling capitals"""
    m = Model('castle1'); m.smooth = 30; top = oval(.56, .50, 14, .2, wob=.05, seed=6); tell(m, top, .10, .15, 'tell', 'court', seed=3, n=40, rows=4); z = .10
    P = [(-.42, -.34), (.42, -.34), (.44, .36), (-.44, .36)]; wall(m, P, z, .20, .07, 'field', 'mudwash', towers=[0, 1, 2, 3], tw=.19, th=1.75, step=.08, gap=[0])
    for s in (-1, 1): m.box(s * .29, -.34, z - .02, .22, .07, .22, 'field', 'roof', k=.3); merlons(m, s * .29 - .1, s * .29 + .1, -.365, z + .199, 3, .045, .03, .02, 'mudwash')
    gate6(m, 0, -.24, z, .36, .22, .25, mat='honey', drop=.1); m.box(.0, .15, z, .48, .27, .36, 'honeybig', 'roofpale', k=.25); m.box(0, .15, z + .33, .50, .29, .022, 'timber', k=.2)
    with m.at(0, .15, z + .36): crown(m, 0, 0, 0, .48, .27, 'lime', .08, .04, .026)
    m.box(-.12, .18, z + .36, .2, .17, .17, 'lime', 'roof', k=.25); m.box(0, .012, z, .09, .012, .17, DARK, k=.1); windows(m, -.22, .22, .013, z + .21, 5, .035, .055)
    for s in (-1, 1): column(m, s * .085, -.02, z, .235, .02, 'honeysmall', 'volute'); m.palm(s * .30, .0, z, .30, 3 + s, 8)
    m.box(0, -.02, z + .235, .27, .07, .022, 'timber', k=.15); m.face([(.10, -.40, z), (-.10, -.40, z), (-.13, -.66, .0), (.13, -.66, .0)], 'pave', k=.3); awning(m, .32, .2, z, .14, .18, .12, 'red'); [person(m, x, y, .11 if y > -.4 else .06, i, .12, i) for i, (x, y) in enumerate(((-.3, -.14), (.27, -.12)))]; return m, 1024
def castle2():
    """a governor's keep: a tall plastered tower house on a stone terrace inside a ring of low wall, with storerooms and a cistern"""
    m = Model('castle2'); m.smooth = 30; top = oval(.56, .48, 16, .1, wob=.06, seed=9); tell(m, top, .09, .15, 'tell', 'court', seed=8, n=40, rows=4); z = .09; W = oval(.49, .41, 8, pi / 8)
    wall(m, W, z, .15, .06, 'field', 'mudwarm', towers=[1, 3, 4, 7], tw=.15, th=1.5, step=.075, gap=[5]); tower(m, -.085, -.39, z - .05, .12, .12, .30, 'honey', 'mudwarm'); tower(m, .085, -.39, z - .05, .12, .12, .30, 'honey', 'mudwarm'); m.box(0, -.38, z + .15, .09, .07, .06, 'timber', k=.2)
    m.box(-.07, .10, z, .50, .36, .09, 'honeybig', 'pave', k=.3, taper=.96); tower(m, -.10, .13, z + .09, .34, .27, .44, 'honey', 'lime'); m.box(-.10, -.006, z + .09, .07, .012, .13, DARK, k=.1); windows(m, -.23, .03, -.003, z + .33, 3, .035, .06); m.box(-.10, .16, z + .52, .17, .13, .11, 'mudred', 'roof', k=.2); stair(m, -.10, -.24, z, .12, .17, .09, 5, 'honeysmall')
    for i in range(3): house(m, .30, -.13 + i * .145, z, .17, .12, .13, ['mudwash', 'mudpale', 'mudred'][i], .03 * i, 11 + i, upper=False)
    m.ring(-.31, -.17, z, .07, .018, .03, 16, 'honeysmall', .2); m.lathe(-.31, -.17, z, [(.06, .006), (0, .007)], 16, 'pool', k=.3); olive(m, -.40, .12, z, .22, 2); m.face([(.06, -.45, z), (-.06, -.45, z), (-.10, -.65, .0), (.10, -.65, .0)], 'pave', k=.3); person(m, .1, -.22, z, 2, .12, 0, 'staff'); return m, 1024
def stall():
    """a market stall: jars, baskets of figs, grain and olives under a striped shade, a donkey waiting"""
    m = Model('stall'); apron(m, .46, .38, 'court', 18, 4); [m.tube([(a * .24 - .06, b * .15, 0), (a * .24 - .06, b * .15, .31 + .03 * b)], .01, 'timber', 5) for a in (-1, 1) for b in (-1, 1)]; m.both([(-.34, -.20, .27), (.22, -.20, .27), (.22, .18, .345), (-.34, .18, .345)], 'red', .3)
    m.box(-.06, -.05, .01, .44, .14, .12, 'timberpale', k=.2)
    for i, c in enumerate(('figs', 'grain', 'olive', 'flour', 'anemone')): X = -.235 + i * .087; m.lathe(X, -.05, .128, [(.03, 0), (.04, .03), (.036, .032), (.02, .042), (0, .046)], 9, c, k=.1)
    for i in range(4): jar(m, -.27 + i * .07, -.18, .012, .12, mat=['clay', 'claypale'][i % 2])
    person(m, -.06, .07, .012, 2, .20); person(m, .07, -.24, .012, 0, .19, pi); beast(m, .31, .0, .012, 'donkey', 1.9, 2.2, 0, 'thatch'); return m, 768
def trader():
    """a round merchant ship of the eastern sea, oars stowed, its brown and cream sail full, jars and timber on deck"""
    m = Model('trader'); L, B, H = 1.25, .19, .24; h, d = ship(m, L, B, H, side=('timber', 'timberpale', 'timber'), n=28, w=7); m.tube([(.02, 0, .1), (.02, 0, 1.12)], .017, 'timber', 8, r1=.01); sail(m, .05, .4, 1.02, .82, 'ochre', .17)
    for q in (-1, 1): m.tube([(.02, 0, 1.08), (-.12, q * .17, .24)], .003, '#efe6d2', 3)
    for e in (-.6, .6): m.tube([(.02, 0, 1.10), (e, 0, .42)], .003, '#efe6d2', 3)
    for i in range(20): jar(m, [-.3, .22][i // 10] + (i % 10 // 3) * .055 - .06, -.075 + (i % 3) * .072, .15, .09, .0, ['clay', 'claypale'][i % 2])
    for q in (-1, 1): m.tube([(-.5, q * .15, .36), (-.6, q * .27, .02)], .009, 'timberpale', 5)
    for i in range(5): person(m, [-.52, -.14, .1, .4, .46][i], [.02, .1, -.12, .03, -.05][i], [.3, .165, .165, .21, .22][i], i, .1, i)
    return m, 1024
