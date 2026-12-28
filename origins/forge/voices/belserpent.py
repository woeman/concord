CAST['belserpent'] = .95; EXTRA.append('belserpent')


class belserpent:
    """A statue with something alive under it. Block turns on block, a great weight of scale drags over a stone floor, and beneath both there is one low
    breath that is not quite a voice. His blows are masonry. He falls as a wall falls, and the grit runs down for a long time after."""

    def drag(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .55), 2600) + .05 * pink(r, d), (190, 420, 980), .04, .4)
    def block(s, r, f=130, ring=.14): return mix((0, 1, modal(r, 'stone', f, ring, .6)), (0, .5, modal(r, 'stone', f * 1.5, ring * .7, .4)), (0, .9, thump(r, f * .5, ring * 1.6, 2., .7, 900)))
    def scale(s, r, d, a, b): return hiss(r, d, curve(d, (0, a), (1, b)), 1.5, .5, 30)
    def under(s, r, d, *f0): return hollow(voice(r, d, curve(d, *f0), (('u', 0), ('o', .5), ('u', 1)), 1.8, .8, .5, .7, .34, 20, 1.2, .05), (170, 480, 1200), .04, .7)
    def crumbs(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(700), np.log(2600))), q.uniform(.015, .05), .4), lambda u: (1 - u) ** 1.3))

    def strike(s, r, v):
        return hall_(mix((0, .55, s.scale(r, .22, 900, 2600) * np.linspace(.05, 1, n_(.22)) ** 1.5), (0, .5, s.under(r, .30, (0, 62 + 5 * v), (.6, 88 + 7 * v), (1, 58)) * env(.30, .04, .1, 1.4)), (.18, 1.7, s.block(r, 150 - 14 * v, .11)), (.18, 1., thump(r, 72 - 3 * v, .22, 2.2, .7, 1000)), (.185, .6, crack(r, 1000 + 130 * v, .05, .8)), (.22, .5, s.crumbs(r, .34, 16))), r, .18)

    def hit(s, r, v):
        return mix((0, 1.3, s.block(r, 215 - 26 * v, .08)), (0, .6, crack(r, 1250, .04, .7)), (.03, .7, s.crumbs(r, .26, 13)), (.03, .5, s.under(r, .28, (0, 120 - 12 * v), (1, 66)) * env(.28, .02, .06, 1.6)))

    def cast(s, r):
        L = CAST['belserpent']; up = np.linspace(.06, 1, n_(L)) ** 1.5
        grip = mix(*[(L + .06 + .15 * i, .8 - .12 * i, mix((0, 1, s.block(r, 118 - 9 * i, .12)), (0, .7, s.drag(r, .16, 90, 40) * env(.16, .02, .04, 1.4)))) for i in range(4)])
        return hall_(mix((0, 1., s.drag(r, L, 12, 90) * up), (0, .8, s.under(r, L, (0, 44), (1, 92)) * up), (0, .5, s.scale(r, L, 600, 3200) * up), (L, 1.9, s.block(r, 92, .22)), (L, 1.7, thump(r, 46, .45, 2.4, .8, 800)), (L, .8, crack(r, 850, .07, .9)), (L + .03, .6, s.crumbs(r, .8, 30)), (0, 1., grip), (L + .05, .7, s.scale(r, .8, 3000, 700) * env(.8, .03, .3, 1.4))), r, .28, .55)

    def death(s, r):
        fall = mix(*[(t, g, s.block(r, f, .17)) for t, g, f in ((.28, .6, 210), (.62, .8, 160), (.96, .9, 128), (1.18, 1.9, 82), (1.32, .9, 140), (1.52, .6, 200))])
        return hall_(mix((0, 1., crack(r, 800, .07, .9)), (.02, .9, s.under(r, 1.15, (0, 118), (.2, 138), (1, 40)) * env(1.15, .03, .5, 1.4)), (.1, .6, s.drag(r, 1.05, 24, 110) * swell(1.05, .7, 1, 1.2)), (0, 1., fall), (1.18, 1.3, thump(r, 40, .6, 2.6, .8, 800)), (1.2, .8, s.crumbs(r, .85, 50)), (1.2, .35, norm(lp(pink(r, .85), 1300)) * env(.85, .02, .3, 1.5))), r, .32, .6)
