CAST['eagle'] = .99; EXTRA.append('eagle')


class eagle:
    """A carved eagle that remembers the sky. A scream with grit in it, wings as heavy as doors, and lightning that lands on time.
    When he dies the lintel comes down, and it thunders a long way off."""

    def cry(s, r, d, f, *shape, rough=.5): return voice(r, d, f * curve(d, *(shape or ((0, .70), (.12, 1.12), (.45, 1.), (1, .62)))), (('i', 0), ('e', .35), ('a', 1)), .5, rough, .1, .26, .22, 46, 1.2, .025)
    def grit(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'bone', q.uniform(420, 1100), .05, .7), lambda u: 1 - u))

    def strike(s, r, v):
        return hall_(mix((0, 1.1, flap(r, .26, 260 + 40 * v, .9)), (0, .9, zap(r, .22, 105 + 25 * v, .7)), (0, .7, crack(r, 1500 + 200 * v, .05, .8)), (0, .5, thump(r, 96, .2, 2.1, .6, 1300)), (.03, .7, s.cry(r, .30, 760 + 190 * v) * env(.30, .01, .08, 1.7))), r, .18)

    def hit(s, r, v):
        return mix((0, 1, crack(r, 900 + 150 * v, .05, .9)), (0, .5, thump(r, 115, .12, 1.8, .5, 1300)), (.01, .5, s.grit(r, .2, 6)), (.012, .8, s.cry(r, .24, 980 - 160 * v, (0, 1.15), (.2, 1.2), (1, .68), rough=.7) * env(.24, .008, .04, 1.8)))

    def cast(s, r):
        L = CAST['eagle']; up = np.linspace(.08, 1, n_(L)) ** 1.5
        bolts = mix(*[(t, g, zap(r, .16, 120 + 30 * i, .7)) for i, (t, g) in enumerate(((.0, 1.1), (.07, .6), (.14, .55), (.22, .45), (.31, .35)))])
        return hall_(mix((0, .8, flap(r, .30, 250, .9)), (.34, .9, flap(r, .32, 280, .9)), (0, .6, whoosh(r, L, 260, 1200, 1600, 1.6, .95) * up), (.30, 1.0, s.cry(r, .85, 820, (0, .66), (.18, 1.1), (.7, 1.04), (1, .6)) * env(.85, .02, .35, 1.4)), (L, 1.8, crack(r, 1700, .06, .9)), (L, 1.2, bolts), (L, .9, thump(r, 74, .34, 2.4, .8, 1400)), (L + .02, 1.1, fit(thunder(r, 1.1, 1.), 1.1) * env(1.1, .005, .3, 1.5)), (L + .16, .4, s.grit(r, .5, 9))), r, .3, .55)

    def death(s, r):
        scream = s.cry(r, .85, 880, (0, .8), (.12, 1.2), (.5, .9), (1, .42), rough=.8) * env(.85, .01, .3, 1.5)
        fall = mix((0, 1.5, thump(r, 60, .4, 2.5, .9, 1200)), (0, 1.0, s.grit(r, .6, 22)), (.14, .7, thump(r, 82, .2, 2.2, .7, 1200)))
        return hall_(mix((0, .9, crack(r, 1000, .05, .9)), (0, .95, scream), (.30, .6, flap(r, .28, 240, .9)), (.58, .7, flap(r, .3, 220, 1.)), (1.20, 1., fall), (1.24, .6, fit(thunder(r, .8, .3), .8) * env(.8, .02, .25, 1.5))), r, .34, .6)
