CAST['litan'] = .90; EXTRA.append('litan')


class litan:
    """Deep water with throats in it. One huge slow growl from under the floor of the sea, and other, smaller heads that answer it a moment late and
    never quite in tune. Every bite is a wet door of bone. He dies as a wave dies, drawn back down the stones."""

    def growl(s, r, d, *f0, tone=1.): return hollow(voice(r, d, curve(d, *f0), (('u', 0), ('a', .45), ('o', 1)), 1.7, .75, .55, .7, .30, 22, 1.25, .05), (260 * tone, 700 * tone, 1700 * tone), .03, .6)
    def heads(s, r, d, f, n=4, lag=.07): return mix(*[(lag * i, .9 ** i, s.growl(r, d - lag * n, (0, f * m * .8), (.4, f * m * 1.15), (1, f * m * .7), tone=1 + .13 * i)) for i, m in zip(range(n), (1., 1.34, .84, 1.61, 1.19, 2.02, 1.47))])
    def breath(s, r, d, a, b, q=1.8): return hiss(r, d, curve(d, (0, a), (1, b)), q, .5, 24)
    def wash(s, r, d, a, b): return norm(bp(noise(r, d), 160, 1900)) * curve(d, (0, a), (.4, 1), (1, b))
    def snap(s, r, v=0): return mix((0, 1., modal(r, 'bone', 300 + 45 * v, .05, .5)), (0, .9, crack(r, 1500 + 160 * v, .045, .9)), (0, 1.1, thump(r, 96 - 5 * v, .16, 2., .7, 1200)), (.012, .7, slap(r, .10)))

    def strike(s, r, v):
        return hall_(mix((0, .7, s.growl(r, .30, (0, 78 + 8 * v), (.6, 120 + 10 * v), (1, 84)) * env(.30, .04, .1, 1.4)), (0, .5, s.breath(r, .20, 1300, 3600) * np.linspace(.05, 1, n_(.20)) ** 1.6), (.18, 1.5, s.snap(r, v)), (.23 + .02 * v, .7, s.snap(r, v + 2)), (.20, .6, splash(r, .35))), r, .18)

    def hit(s, r, v):
        return mix((0, 1.1, thump(r, 110 - 10 * v, .13, 1.9, .6, 1300)), (0, .6, crack(r, 1300, .05, .7)), (.02, 1., s.growl(r, .30, (0, 170 - 20 * v), (.3, 190 - 20 * v), (1, 92)) * env(.30, .01, .06, 1.6)), (.02, .45, splash(r, .25)))

    def cast(s, r):
        L = CAST['litan']; up = np.linspace(.08, 1, n_(L)) ** 1.6
        return hall_(mix((0, 1.1, s.growl(r, L, (0, 52), (1, 118)) * up), (.12, .9, (lambda q: q * np.linspace(.1, 1, len(q)))(s.heads(r, L - .12, 96, 5))), (0, .7, s.wash(r, L, .1, 1.) * up), (0, .4, s.breath(r, L, 900, 3800) * up),
                         *[(L + .085 * i, (1.7, 1.2, 1.35, 1., 1.15, .9)[i], s.snap(r, i % 4)) for i in range(6)], (L, 1.7, thump(r, 52, .42, 2.4, .8, 900)), (L, 1.1, splash(r, .7)), (L + .16, .8, splash(r, .6)), (L + .04, 1., s.growl(r, .8, (0, 128), (.3, 142), (1, 58)) * env(.8, .02, .3, 1.5)), (L + .30, .7, s.wash(r, .9, .8, .02) * env(.9, .05, .2, 1.5))), r, .28, .55)

    def death(s, r):
        call = s.growl(r, 1.25, (0, 150), (.18, 205), (.55, 120), (1, 44)) * env(1.25, .02, .6, 1.4)
        falls = mix(*[(t, g, mix((0, 1, thump(r, f, .26, 2.1, .7, 900)), (0, .6, slap(r, .12)))) for t, g, f in ((1.02, .8, 82), (1.14, .9, 74), (1.26, 1.5, 54), (1.40, .7, 88), (1.52, .5, 92))])
        return hall_(mix((0, 1., call), (.10, .7, s.heads(r, 1.15, 150, 5)), falls, (1.26, 1., splash(r, .7)), (1.25, .9, s.wash(r, 1.1, .9, .01) * env(1.1, .05, .25, 1.5)), (.9, .35, s.breath(r, 1.1, 2200, 500) * env(1.1, .1, .3, 1.4))), r, .32, .55)
