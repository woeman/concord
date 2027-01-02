"""The two great mounds: Megiddo and Lachish."""
from parts import *
from set_north import Fine, swapped, either, cot, person, kine, pot, cloth, shade, opening, washing, oven, ladder, logs, rushes, trail, near, on, postern, stone, rocks, clump, tree3, scrub

def megiddo():
    """Megiddo about 2,800 years ago: the mound with its six-chambered gate, a palace with curling stone capitals, the pillared halls called stables, the round grain pit with two stairs, and the shaft and tunnel down to the spring, cut open at the front"""
    m = Fine('megiddo'); m.smooth = 75; m.leaves = 12; T = .30
    top = oval(.80, .60, 22, .1, wob=.07, seed=3); W = inset(top, .035)
    silo = circle(.17, -.02, .105, 22); shaft = quad(-.50, .03, .17, .17, .2)
    S = tell(m, top, T, .27, 'tell', 'court', [silo, shaft], seed=4, n=84, rows=8, steep=1.7)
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
    cot(m, px - .09, py + .08, T + .15, .15, .10, .09, 'lime', 0, 7, 'honey', False, False); windows(m, px - .15, px + .09, py - .016, T + .085, 4, .022, .034)
    for q in (-1, 1): column(m, px + q * .034, py - .142, T, .105, .0135, 'honeysmall', 'volute')
    m.box(px, py - .142, T + .105, .13, .03, .016, 'timber', k=.2); m.box(px + .0, py - .016, T, .05, .01, .075, DARK, k=.1); cloth(m, px + .125, py - .05, T + .01, .10, .10, .060, 'red')
    for q in range(3): m.palm(px - .165 + q * .155, py - .09 - .02 * (q == 1), T + .01, .15, q + 3, 9)
    # the palace from the sides and behind: dressed piers, high windows, a way up to the roof, and what is kept there
    for i in range(5): m.box(px - .165 + i * .0675, py + .1395, T, .022, .014, .142, 'honeysmall', k=.25)
    for i in range(4): opening(m, px - .13 + i * .0675, py + .1355, T + .088, .020, .030, pi)
    for s in (-1, 1):
        for i in range(2): opening(m, px - .03 + s * .1455, py + .03 + i * .065, T + .085, .020, .030, s * pi / 2)
    ladder(m, (px + .135, py + .03, T + .014), (px + .118, py + .03, T + .165), .024, 6); shade(m, px + .06, py + .07, T + .151, .08, .09, .05, 'blue'); [pot(m, px + .005, py + .03 + i * .030, T + .151, .040, ['clay', 'claypale'][i % 2], 6) for i in range(3)]; person(m, px + .065, py + .065, T + .151, 1, .058, .6)
    [person(m, px + x, py + y, T + .014, c, .058, t, l) for x, y, c, t, l in ((-.10, -.10, 3, .5, None), (.03, -.08, 0, 2.5, 'jar'), (-.03, -.165, 4, .2, 'staff'), (.035, -.165, 4, -.2, 'staff'))]
    # the pillared halls, in two blocks round a yard, as they were dug up in the north of the town
    for i in range(3): stables(m, .36, .175 + i * .118, T, .42 - .05 * i, .108, .07, .0, 10)
    for i in range(2): stables(m, -.16, .30 + i * .118, T, .40 - .05 * i, .108, .07, .0, 10)
    m.box(.36, .07, T, .44, .09, .006, 'pave', k=.3); [kine(m, .20 + i * .070, .065 + .024 * (i % 2), T + .006, 'donkey', .036, .2 + i * 2.6, i, 'thatch' if i == 1 else None, False) for i in range(5)]; [person(m, x, y, T + .006, i + 1, .058, i * 2.2, 'staff' if i else None) for i, (x, y) in enumerate(((.235, .095), (.50, .05)))]
    for i in range(3): [opening(m, .36 + (q - 1.5) * .09, .175 + i * .118 + .0545, T + .036, .018, .016, pi) for q in range(4)] if i == 2 else None
    for i in range(2): [opening(m, -.16 + (q - 1.5) * .09, .30 + i * .118 + .0545, T + .036, .018, .016, pi) for q in range(4)] if i else None
    for x, y in ((.20, .415), (-.28, .425)): logs(m, x, y + .075, T, .05, .007, 1.5, (4, 3))
    well(m, .56, .07, T, .022)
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
    swapped('house', either, lambda: packed(m, inset(W, .035), T, .085, .010, 5, (.055, .095), turn=.06, keep=keep, solid=solid, lanes=.45, most=70))
    for i, (x, y) in enumerate(((-.9, .12), (-.84, .36), (-.5, .74), (.05, .84), (.62, .66), (.98, .2), (.96, -.16), (.74, -.58), (-.16, -.80))): (almond if i % 3 == 0 else olive)(m, x, y, .0, .16, i)
    for i in range(9): person(m, [.30, .33, .27, .05, .0, .40, .34, .42, .1][i], [-.72, -.80, -.62, -.18, -.14, -.28, -.9, .06, .09][i], [T * .55, T * .33, T * .86, T, T, T, .03, T, T][i], i, .06, i * 1.3, 'jar' if i % 4 == 1 else None)
    kine(m, .385, -.84, T * .22, 'donkey', .040, 1.7, 1, 'claypale', False)
    # round the back of the mound: a postern in the wall, the path that climbs to it, flocks on the slope, thorn and stone, and plots at the foot
    bx, by = postern(m, W, T, .08, .56); ub = near(S, bx, by); trail(m, S, ub + .10, ub, .0, .96, .006, n=16, bend=-.02)
    for i, (v, l) in enumerate(((.20, 'jar'), (.50, None), (.78, 'staff'))): person(m, *on(S, ub + .10 * (1 - v) - .02 * sin(pi * v), v, .006), i + 1, .060, [-.7, 2.4, 2.2][i], l)
    for i in range(13): kine(m, *on(S, ub - .05 - .013 * i - .005 * rnd(i), .16 + .5 * rnd(i, 2), .002), ['sheep', 'goat', 'sheep'][i % 3], .032, i * 2.1, i)
    person(m, *on(S, ub - .225, .45, .002), 5, .060, 1.6, 'staff'); m.leaves = 9
    for i in range(34):
        u = (i + .5 * rnd(i, 9)) / 34; v = .08 + .62 * rnd(i, 4); p = on(S, u, v, .002)
        if abs(u - ub - .05) < .07 or math.hypot(p[0] - G[0] - .05, p[1] - G[1] + .15) < .20 or (p[0] < -.35 and p[1] < -.32): continue
        clump(m, *p, .024 + .016 * rnd(i, 5), ['olive', 'oak', 'fig'][i % 3], i, .72, 5, 3) if i % 3 else rocks(m, *p, .035, 3, 'limecrag', i)
    for q, (x, y, t) in enumerate(((-.28, .80, .25), (.34, .78, -.32))):  # bean rows and vines at the foot, behind a low stone edge
        with m.at(x, y, .0, t): m.box(0, 0, -.006, .26, .13, .016, 'redearth', k=.3); [m.box((i - 2.5) * .046, .070, 0, .044, .018, .022 + .008 * rnd(i, q), 'terrace', k=.3) for i in range(6)]; [clump(m, -.10 + i * .05, -.038 + r * .038, .018, .017, ['vine', 'fig'][q], i + r * 7, .8, 5, 2, leaves=5) for r in range(3) for i in range(5)]; person(m, .03, .02, .010, 3 + q, .060, 1.0 + q)
    oven(m, .62, -.10, T, .020); washing(m, (-.62, -.13), (-.52, -.16), T, .055, ('linen', 'red', 'blue'), 4)
    return m, 2048
