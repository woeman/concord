class fountaincat:
    """A cat carved to pour water. Under everything there is water running; over it a big cat's breath, dry and close, and pink stone clicking.
    He gives no warning. He dies the way a fountain is turned off: the run thins, gurgles, and drips."""

    def run(s, r, d, a=1., b=1.):
        n = n_(d); return mix((0, .35, bp(noise(r, d), 500, 2400)), (0, .9, scatter(r, d, int(d * 34), lambda q: bubble(q, q.uniform(420, 1500), .05))))[:n] * np.linspace(a, b, n)
    def snarl(s, r, d, f, g): return voice(r, d, curve(d, (0, f), (.25, g), (1, f * .7)), (('e', 0), ('a', .35), ('o', 1)), 1.05, .85, .35, .35, .7, 31, 1.6, .03)
    def stone(s, r, f=620, k=.05): return norm(mix((0, 1, crack(r, 1.8 * f, .035, .6)), (.005, .8, modal(r, 'stone', f, k, .5))))

    def strike(s, r, v):
        return hall_(mix((0, .7, whoosh(r, .12, 700, 2600, 1300, 1.5, .7)), (.05, 1.2, slap(r, .08, 720 + 120 * v, .5)), (.05, .7, s.stone(r, 560 + 130 * v)), (.03, .95, norm(s.snarl(r, .26, 110 + 14 * v, 190 + 20 * v) * env(.26, .01, .08, 1.7))), (.07, .8, splash(r, .3, 2400, 14))), r, .14)

    def hit(s, r, v):
        return mix((0, 1.1, s.stone(r, 480 + 90 * v, .06)), (0, .5, thump(r, 110, .11, 1.8, .5, 1200)), (.012, .7, norm(s.snarl(r, .18, 210 - 20 * v, 290 - 30 * v) * env(.18, .006, .04, 1.9))), (.03, .5, splash(r, .22, 2100, 9)))

    def cast(s, r):
        L = CAST['fountaincat']; still = s.run(r, L * .55, .9, .05)
        drip = mix(*[(t, g, bubble(r, f, .07)) for t, g, f in ((L * .52, 1., 820), (L * .60, .9, 640), (L * .66, .7, 960))])
        return hall_(mix((0, .8, norm(still)), (0, .8, drip), (L * .70, .9, splash(r, .3, 1900, 16)), (L * .72, .7, whoosh(r, L * .30, 300, 1700, 800, 1.5, .7)), (L - .16, 1.1, norm(s.snarl(r, .46, 96, 215) * env(.46, .05, .2, 1.4))), (L, 1.2, thump(r, 74, .34, 2.2, .8, 1300)), (L, 1.5, splash(r, .75, 2600, 44)), (L + .01, .8, s.stone(r, 430, .07)), (L + .15, .6, norm(s.run(r, .9, 1., .05)))), r, .26, .4)

    def death(s, r):
        out = norm(voice(r, .9, curve(.9, (0, 190), (.2, 240), (1, 84)), (('a', 0), ('o', .5), ('u', 1)), 1.05, .7, .3, .35, .5, 29, 1.6, .03) * env(.9, .03, .35, 1.4))
        drip = mix(*[(1.2 + .19 * i + .03 * i * i, .9 - .13 * i, bubble(r, 980 - 90 * i, .07)) for i in range(5)])
        return hall_(mix((0, .9, norm(s.run(r, 1.1, 1., .02))), (.02, 1., out), (.92, 1., thump(r, 72, .32, 2.2, .8, 1000)), (.94, .9, s.stone(r, 360, .09)), (.96, .7, splash(r, .5, 1700, 18)), (0, .9, drip)), r, .32, .5)


CAST['fountaincat'] = 1.07; EXTRA.append('fountaincat')
