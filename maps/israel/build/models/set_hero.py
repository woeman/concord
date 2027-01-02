"""The two great mounds: Megiddo and Lachish."""
from parts import *

def megiddo():
    """Megiddo about 2,800 years ago: the mound with its six-chambered gate, a palace with curling stone capitals, the pillared halls called stables, the round grain pit with two stairs, and the shaft and tunnel down to the spring, cut open at the front"""
    m = Model('megiddo'); m.smooth = 32; T = .30
    top = oval(.80, .60, 22, .1, wob=.07, seed=3); W = inset(top, .035)
    silo = circle(.17, -.02, .105, 22); shaft = quad(-.50, .03, .17, .17, .2)
    tell(m, top, T, .27, 'tell', 'court', [silo, shaft], seed=4, n=84, rows=8, steep=1.7)
    G = (.30, -.545)  # the gate stands in the wall on the side you see it from
    skip = [i for i in range(22) if math.hypot((W[i][0] + W[(i + 1) % 22][0]) / 2 - G[0], (W[i][1] + W[(i + 1) % 22][1]) / 2 - G[1]) < .17]
    wall(m, W, T, .10, .05, towers=[i for i in range(0, 22, 3) if i not in skip and (i - 1) not in skip], tw=.115, gap=skip)
    gate6(m, G[0], G[1] + .10, T, .34, .25, .13, .18, drop=.15)
    # the ramp up to the gate
    with m.at(G[0] + .03, G[1] - .07, 0, .18): R = [(-.075, .0, T), (.085, .0, T), (.12, -.38, .0), (-.03, -.40, .0)]; m.face([R[3], R[2], R[1], R[0]], 'pave', k=.25); m.face([R[0], (R[0][0] - .07, 0, .0), R[3]], 'terrace', k=.3); m.face([R[1], R[2], (R[1][0] + .07, 0, .0)], 'terrace', k=.3)
    # the grain pit: round, stone lined, two stairs winding down opposite sides
    pit(m, silo, T, .15, 'fieldbig', 'grain', k=.22); m.ring(.17, -.02, T - .004, .105, .02, .022, 22, 'honeysmall', .2)
    for s in (0, pi):
        for i in range(11): a = s + .3 + i * .25; m.box(.17 + cos(a) * .088, -.02 + sin(a) * .088, T - .15, .034, .03, .15 - i * .0125, 'honeysmall', k=.15, turn=a)
    # the palace: a walled yard, a gate with curling capitals, a tall house of cut stone
    px, py = -.10, -.34; m.box(px, py, T, .40, .28, .014, 'pave', k=.25)
    for (x, y, w, d) in ((px, py + .14, .42, .024), (px - .2, py, .024, .28), (px + .2, py, .024, .28), (px - .13, py - .14, .16, .024), (px + .13, py - .14, .16, .024)): m.box(x, y, T, w, d, .075, 'honey', 'honeybig', k=.25)
    m.box(px - .03, py + .06, T, .29, .15, .15, 'honeybig', 'roofpale', k=.25); m.box(px - .03, py + .06, T + .142, .30, .16, .012, 'timber', k=.2)
    with m.at(px - .03, py + .06, T): parapet(m, .29, .15, .153, 'honeysmall')
    house(m, px - .09, py + .08, T + .15, .15, .10, .09, 'lime', 0, 7, foot='honey', upper=False, things=False); windows(m, px - .15, px + .09, py - .016, T + .085, 4, .022, .034)
    for q in (-1, 1): column(m, px + q * .034, py - .142, T, .105, .0135, 'honeysmall', 'volute')
    m.box(px, py - .142, T + .105, .13, .03, .016, 'timber', k=.2); m.box(px + .0, py - .016, T, .05, .01, .075, DARK, k=.1); awning(m, px + .12, py - .05, T + .01, .10, .10, .055, 'red')
    for q in range(3): m.palm(px - .165 + q * .155, py - .09 - .02 * (q == 1), T + .01, .15, q + 3, 9)
    # the pillared halls, in two blocks round a yard, as they were dug up in the north of the town
    for i in range(3): stables(m, .36, .175 + i * .118, T, .42 - .05 * i, .108, .07, .0, 10)
    for i in range(2): stables(m, -.16, .30 + i * .118, T, .40 - .05 * i, .108, .07, .0, 10)
    m.box(.36, .07, T, .44, .09, .006, 'pave', k=.3); [beast(m, .20 + i * .075, .07 + .02 * (i % 2), T + .006, 'donkey', .2 + i * 2.6, .62, i) for i in range(4)]; well(m, .56, .07, T, .022)
    # the water shaft, with a stair winding down its four walls
    with m.at(-.50, .03, 0, .2):
        pit(m, quad(0, 0, .17, .17), T, .26, 'limecrag', DARK, k=.25)
        for s in range(4):
            with m.at(0, 0, 0, -s * pi / 2): [m.box(-.085 + .02 + i * .021, .066, T - .26, .022, .036, .26 - (s * 7 + i) * .0088, 'honeysmall', k=.12) for i in range(7)]
        for q in range(4): m.box(*[(0, -.10), (.10, 0), (0, .10), (-.10, 0)][q], T, .22 if q % 2 == 0 else .024, .024 if q % 2 == 0 else .18, .03, 'honeysmall', k=.15)
    # where the hill is cut open: the tunnel running to the spring in its cave
    m.hill(-.615, -.60, .30, .245, 'tell', 5, seg=18, rows=5, rough=.25, z=-.01)
    with m.at(-.68, -.735, 0, -.42, .98):
        m.slab([(-.27, 0), (.25, 0), (.215, .15), (.11, .235), (-.05, .245), (-.19, .17)], [rarch(.135, .055, 9, .012, .10), rarch(.17, .035, 9, .012, -.11)], .07, 'limecrag', k=.35, back='darkrock', jamb='limecrag')
        m.box(.10, .06, .0, .13, .17, .014, 'honeysmall', k=.2); m.box(-.11, .03, 0, .165, .23, .016, 'pool', k=.25); [m.box(.10, -.01 - i * .022, 0, .10, .022, .012 - i * .003, 'honeysmall', k=.15) for i in range(3)]
        m.prism([(-.26, -.07), (-.10, -.16), (.0, -.10), (.0, .02), (-.24, .02)], -.005, .014, 'pool', 'pool', k=.3); rocks(m, -.24, -.06, 0, .07, 5, 'limecrag', 2); rocks(m, .0, -.14, 0, .05, 4, 'limecrag', 6); person(m, .09, -.02, .012, 0, .062, 0, 'jar'); person(m, .17, -.07, .004, 2, .062, 2, 'jar'); reeds(m, -.15, -.15, 0, .08, 10, 3, .05); m.bush(.27, -.01, 0, .05, 'oak', 3)
    # the town between
    solid = [quad(px, py, .46, .34), quad(G[0] - .02, G[1] + .12, .40, .34, .18), quad(.36, .25, .46, .47), quad(-.16, .36, .44, .26), quad(-.50, .03, .25, .25, .2)]; keep = [(.17, -.02, .12), (.56, .07, .03)]
    packed(m, inset(W, .035), T, .085, .010, 5, (.055, .095), turn=.06, keep=keep, solid=solid, lanes=.45, most=70)
    for i, (x, y) in enumerate(((-.9, .12), (-.84, .36), (-.5, .74), (.05, .84), (.62, .66), (.98, .2), (.96, -.16), (.74, -.58), (-.16, -.80))): (almond if i % 3 == 0 else olive)(m, x, y, .0, .17, i)
    for i in range(9): person(m, [.30, .33, .27, .05, .0, .40, .34, .42, .1][i], [-.72, -.80, -.62, -.18, -.14, -.28, -.9, .06, .09][i], [T * .55, T * .33, T * .86, T, T, T, .03, T, T][i], i, .06, i * 1.3, 'jar' if i % 4 == 1 else None)
    return m, 2048
