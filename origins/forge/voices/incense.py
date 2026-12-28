CAST['incense'] = .82; EXTRA.append('incense')


class incense:
    """The snakes that keep the frankincense. Everything about them is small, dry and quick: a hiss through a narrow throat, wings that
    blur like a hornet's, a spit. In the spell all of them draw breath at once. They die like a kettle taken off the fire."""

    def sip(s, r, d, f=4200, hz=58): return hiss(r, d, curve(d, (0, f * .75), (.2, f * 1.12), (1, f * .62)), 1.35, .5, hz)
    def slide(s, r, d, a, b): return scales(r, d, curve(d, (0, a), (1, b)), 760, 2300)

    def wings(s, r, d, a, b):      # a hornet's note, from several pairs not quite together
        t = np.linspace(0, d, n_(d)); f = np.linspace(a, b, n_(d)); out = 0
        for k, g in ((1, 1), (1.032, .8), (.965, .7)): p = 2 * np.pi * np.cumsum(f * k * (1 + .012 * np.sin(2 * np.pi * (6 + 3 * k) * t))) * d / n_(d); out = out + g * np.tanh(2.6 * np.sin(p) + .7 * np.sin(2 * p + 1))
        return out / 3

    def spit(s, r, v=0): return mix((0, 1, crack(r, 1900 + 260 * v, .022, .8)), (.006, 1.1, s.sip(r, .13, 5200 - 300 * v, 90) * env(.13, .003, .02, 2.6)), (.02, .5, gulp(r, .10, 780 + 90 * v)))

    def strike(s, r, v):
        return hall_(mix((0, .55, s.sip(r, .16, 3300 + 250 * v) * np.linspace(.1, 1, n_(.16)) ** 1.5), (.13, 1.5, s.spit(r, v)), (.02, .22, s.wings(r, .34, 150 + 14 * v, 126) * env(.34, .02, .08, 1.6)), (.26, .5, s.slide(r, .2, 130, 60) * env(.2, .01, .02, 2))), r, .15)

    def hit(s, r, v):
        return mix((0, 1., crack(r, 1500 + 250 * v, .035, .8)), (.008, 1., s.sip(r, .22, 4800 - 500 * v, 84) * env(.22, .006, .03, 1.9)), (.0, .30, s.wings(r, .24, 210 - 20 * v, 140) * env(.24, .005, .05, 1.8)), (.03, .4, s.slide(r, .2, 150, 60) * env(.2, .01)))

    def cast(s, r):
        L = CAST['incense']; up = np.linspace(.05, 1, n_(L)) ** 1.7
        rise = mix((0, .9, fit(draw_in(s.sip(r, L, 3600, 40)), L) * up), (0, .45, s.wings(r, L, 96, 205) * up), (0, .4, fit(s.slide(r, L, 50, 190), L) * up))
        volley = mix(*[(t, g, s.spit(r, v)) for t, g, v in ((0, 1.2, 0), (.028, .9, 1), (.055, .8, -1), (.09, .7, 2))])
        burn = mix((0, .9, s.sip(r, .75, 2600, 26) * env(.75, .01, .3, 1.7)), (.02, .5, gulp(r, .2, 560)), (.10, .35, gulp(r, .16, 690)))
        return hall_(mix((0, .9, rise), (L - .01, 2., volley), (L + .02, .28, s.wings(r, .5, 190, 110) * env(.5, .01, .1, 1.7)), (L + .14, .9, burn)), r, .24, .4)

    def death(s, r):
        out = s.sip(r, 1.15, 3900, 44) * env(1.15, .015, .45, 1.5); flut = s.wings(r, .62, 200, 62) * env(.62, .02, .3, 1.4)
        drop = mix(*[(t, g, mix((0, 1, modal(r, 'bone', 300 + 60 * i, .06, .5)), (0, .8, s.slide(r, .2, 190, 50) * env(.2, .01)))) for i, (t, g) in enumerate(((.82, .7), (1.02, 1.), (1.16, .6), (1.30, .4)))])
        return hall_(mix((0, .9, crack(r, 1400, .04, .8)), (.01, 1., out), (.05, .45, flut), (0, 1., drop), (1.05, .5, thump(r, 120, .2, 2, .6, 1300)), (1.25, .5, s.sip(r, .6, 2200, 16) * swell(.6, .15, 1, 1.8))), r, .26, .45)
