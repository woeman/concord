CAST['haftvad'] = .82; EXTRA.append('haftvad')


class haftvad:
    """A worm that has done nothing but eat. Everything about it is soft and wet: a crunch into an apple, a long suck of juice, a fat
    grunt with its mouth full. The silk it spins creaks like a wheel. It dies like a great wet sack let go."""

    def grunt(s, r, d, *f0, vowel=(('u', 0), ('o', .5), ('u', 1)), growl=.22): return hollow(voice(r, d, curve(d, *f0), vowel, 1.9, .35, .3, .5, growl, 19, 1.35, .04), (310, 700, 1250), .02, .7)
    def crunch(s, r, v=0): return mix((0, 1, crack(r, 1300 + 170 * v, .05, .9)), (.018, .8, crack(r, 950 + 120 * v, .06, .8)), (.045, .6, crack(r, 1700 - 150 * v, .05, .7)), (.0, .5, modal(r, 'bone', 330 + 40 * v, .05, .6)))
    def squelch(s, r, d, f): return mix(*[(t * d, g, gulp(r, .11 + .05 * t, f * k)) for t, g, k in ((0, 1, 1.), (.28, .8, 1.3), (.55, .7, .85))])
    def slurp(s, r, d, a, b): return hiss(r, d, curve(d, (0, a), (1, b)), .8, .75, 38)
    def creak(s, r, d, a, b):      # a spinning wheel on a dry axle
        t = np.linspace(0, d, n_(d)); p = np.cumsum(np.linspace(a, b, n_(d))) * d / n_(d); return np.sin(2 * np.pi * 420 * t + 3 * np.sin(2 * np.pi * p)) * (np.sin(2 * np.pi * p) > .55) * .5 + .25 * np.sin(2 * np.pi * 633 * t) * (np.sin(2 * np.pi * p + .5) > .8)

    def strike(s, r, v):
        return hall_(mix((0, .55, s.grunt(r, .22, (0, 128 + 14 * v), (1, 176 + 14 * v)) * np.linspace(.1, 1, n_(.22)) ** 1.3), (.17, 1.5, s.crunch(r, v)), (.19, .55, thump(r, 104 - 6 * v, .16, 1.9, .5, 1100)), (.24, .8, s.squelch(r, .26, 470 + 60 * v))), r, .14)

    def hit(s, r, v):
        return mix((0, .9, thump(r, 132 - 14 * v, .12, 1.7, .6, 1500)), (0, .9, s.squelch(r, .20, 640 - 90 * v)), (.015, .9, s.grunt(r, .27, (0, 250 - 40 * v), (.2, 280 - 40 * v), (1, 150), vowel=(('a', 0), ('u', 1))) * env(.27, .01, .04, 1.7)))

    def cast(s, r):
        L = CAST['haftvad']; up = np.linspace(.08, 1, n_(L)) ** 1.6
        swallow = mix(*[(t, g, mix((0, 1, gulp(r, .24, f)), (0, .5, thump(r, f * .22, .16, 2., .4, 800)))) for t, g, f in ((.22, 1., 430), (.45, .95, 370), (.68, 1., 300))])
        return hall_(mix((0, .8, fit(draw_in(s.slurp(r, L, 900, 2600)), L) * up), (0, .5, s.grunt(r, L, (0, 84), (1, 150)) * up), (L, 3.2, s.crunch(r, 0)), (L, 1.5, thump(r, 78, .3, 2.2, .7, 1200)), (L + .05, .6, s.slurp(r, .22, 2400, 1100) * env(.22, .01, .05, 1.5)), (L, 1.2, swallow), (L + .55, .16, s.creak(r, .6, 3, 13) * swell(.6, .3, 1, 1.5)), (L + .62, .5, s.grunt(r, .62, (0, 92), (.35, 138), (1, 70), vowel=(('u', 0), ('a', .4), ('o', 1)), growl=.4) * swell(.62, .3, 1.1, 1.6))), r, .2, .4)

    def death(s, r):
        moan = s.grunt(r, 1.05, (0, 220), (.18, 262), (.55, 150), (1, 62), vowel=(('a', 0), ('o', .4), ('u', 1)), growl=.35) * env(1.05, .02, .42, 1.4)
        flop = mix(*[(t, g, mix((0, 1, thump(r, 82, .26, 2.2, .8, 1100)), (0, .9, s.squelch(r, .26, 380)))) for t, g in ((.92, 1.4), (1.12, .7), (1.30, .45))])
        return hall_(mix((0, .8, s.squelch(r, .3, 620)), (0, 1., moan), flop, (.35, .13, s.creak(r, .9, 12, 2) * env(.9, .02, .5, 1.3)), (1.22, .6, s.slurp(r, .75, 1500, 480) * swell(.75, .15, 1, 1.8))), r, .26, .5)
