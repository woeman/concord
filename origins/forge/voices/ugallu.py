CAST['ugallu'] = .86; EXTRA.append('ugallu')


class ugallu:
    """A lion's roar with weather inside it. Bronze that rings short and hard, claws on a threshold, and thunder that comes when he lands and not before.
    When he dies the roar runs out like rain, and the thunder goes off somewhere else."""

    def roar(s, r, d, *f0, vowel=(('o', 0), ('a', .25), ('a', .6), ('o', 1)), rough=.85): return mix((0, 1, voice(r, d, curve(d, *f0), vowel, .74, rough, .30, .34, .20, 27, 1.8, .06)), (0, .5, voice(r, d, curve(d, *[(t, f * .5) for t, f in f0]), vowel, .66, rough, .3, .2, .2, 22, 1.4, .05)))
    def bronze(s, r, f): return mix((0, 1, modal(r, 'coin', f, .12)), (.002, .6, modal(r, 'coin', f * 1.47, .08)), (0, .5, crack(r, 2100, .02, .8)))
    def claws(s, r, d=.2, n=5): return norm(scatter(r, d, n, lambda q: crack(q, q.uniform(1300, 2300), .02, .8), lambda u: 1 - .5 * u))

    def strike(s, r, v):
        return hall_(mix((0, .9, whoosh(r, .16, 700, 2600, 1500, 1.4, .5) * env(.16, .02, .05, 1.6)), (.02, 1.0, s.bronze(r, 760 + 170 * v)), (.02, 1.0, thump(r, 104 - 10 * v, .17, 2.1, .7, 1300)), (.03, .6, zap(r, .18, 110 + 25 * v, .7)), (.02, .9, s.roar(r, .30, (0, 128 + 22 * v), (.25, 150 + 22 * v), (1, 92)) * env(.30, .015, .09, 1.7))), r, .20)

    def hit(s, r, v):
        return mix((0, .9, thump(r, 112 + 12 * v, .12, 1.9, .6, 1100)), (0, .5, crack(r, 900 + 170 * v, .03, .8)), (.012, .95, s.roar(r, .23, (0, 176 - 18 * v), (.2, 190 - 18 * v), (1, 112), rough=.7) * env(.23, .010, .06, 1.6)))

    def cast(s, r):
        L = CAST['ugallu']; up = np.linspace(.06, 1, n_(L)) ** 1.6
        return hall_(mix((0, .6, s.claws(r, .24, 6)), (0, .55, s.roar(r, .40, (0, 70), (1, 96), vowel=(('u', 0), ('o', 1)), rough=.95) * env(.40, .08, .2, 1.2)), (0, .8, whoosh(r, L, 200, 1500, 1300, 1.5, .95) * up), (.42, .7, whoosh(r, .34, 500, 1900, 1200, 1.3, .5) * env(.34, .06, .12, 1.4)),
                         (L, 1.7, crack(r, 1500, .06, .9)), (L, 1.2, thump(r, 66, .36, 2.4, .8, 1300)), (L, .9, zap(r, .24, 105, .8)), (L + .01, .8, s.bronze(r, 640)), (L + .02, 1.1, fit(thunder(r, 1.0, 1.), 1.0) * env(1.0, .005, .3, 1.5)), (L + .06, 1.2, s.roar(r, .82, (0, 104), (.18, 158), (.6, 140), (1, 78)) * env(.82, .03, .34, 1.4))), r, .30, .55)

    def death(s, r):
        cry = s.roar(r, 1.0, (0, 168), (.12, 182), (.5, 118), (1, 54)) * env(1.0, .02, .45, 1.5)
        return hall_(mix((0, .8, crack(r, 1000, .05, .9)), (0, 1.0, cry), (.58, .5, thump(r, 88, .16, 2., .6, 1000)), (.66, .5, fit(whoosh(r, .9, 1400, 260, 700, 1.1, .3), .9) * env(.9, .05, .35, 1.4)), (1.34, 1.5, thump(r, 58, .36, 2.4, .8, 1000)), (1.35, .6, s.claws(r, .3, 7)), (1.36, .7, s.bronze(r, 520)), (1.40, .7, fit(thunder(r, .7, .3), .7) * env(.7, .04, .25, 1.4))), r, .34, .6)
