CAST['ramthicket'] = .60; EXTRA.append('ramthicket')


class ramthicket:
    """A goat of gold and shell with his feet in a tree. A real goat's bleat, broken nine times a second, with a small bell in his chest; every
    leaf of the tree is thin beaten gold and rings when it is shaken. When he heals, the whole crown sounds at once, and slowly."""

    def bleat(s, r, d, *f0, vowel=(('e', 0), ('a', .35), ('e', 1)), hz=9.2, breath=.28): return tremble(voice(r, d, curve(d, *f0), vowel, .92, .28, .12, breath, .10, 34, 1.5, .035), hz, .62, r, .25)
    def leaves(s, r, d, n=12, f=1500, shape=lambda u: 1 - u): return scatter(r, d, n, lambda q: modal(q, 'coin', f * q.uniform(.75, 1.7), q.uniform(.10, .24), .1), shape)
    def wood(s, r, f=300): return modal(r, 'bone', f, .06, .5)

    def strike(s, r, v):
        return hall_(mix((0, 1.0, s.wood(r, 330 + 60 * v)), (0, .5, thump(r, 125, .10, 1.8, .5, 1400)), (.01, .9, whoosh(r, .26, 700, 2400 + 300 * v, 900, 1.3, .3)), (.02, .85, fit(s.leaves(r, .34, 11, 1500 + 250 * v), .40) * env(.40, .005, .08, 1.6))), r, .2)

    def hit(s, r, v):
        return mix((0, 1.0, crack(r, 1500 + 250 * v, .035, .8)), (0, .6, modal(r, 'coin', 980 + 160 * v, .12, .2)), (.015, 1.0, s.bleat(r, .26, (0, 420 - 40 * v), (.2, 455 - 40 * v), (1, 330), hz=13) * env(.26, .01, .08, 1.5)))

    def cast(s, r):
        L = CAST['ramthicket']; up = np.linspace(.08, 1, n_(L)) ** 1.6
        rise = mix((0, .7, fit(s.leaves(r, L, 20, 1200, lambda u: .2 + u), L) * up), (0, .4, fit(whoosh(r, L, 300, 1500, 1900, 1.2, .9), L) * up), (.05, .5, s.bleat(r, L - .05, (0, 250), (1, 330), hz=8) * np.linspace(.2, 1, n_(L - .05))))
        crown = mix((0, .8, choir(r, .95, (293.7, 440, 587.3), 'a', .8, .2) * env(.95, .03, .4, 1.4)), (0, .9, modal(r, 'bronze', 587.3, .8, .1)), (.10, .6, modal(r, 'bronze', 880, .7, .1)), (.22, .45, modal(r, 'bronze', 1174.7, .6, .1)), (0, .6, shimmer(r, 1.0, (1174.7, 1760, 2349.3), .35, 16, 'coin')))
        return hall_(mix((0, .8, rise), (L, 1.1, s.wood(r, 260)), (L, 1.0, crown), (L + .02, .95, s.bleat(r, .62, (0, 360), (.25, 400), (1, 300)) * env(.62, .02, .28, 1.5))), r, .34, .5)

    def death(s, r):
        cry = s.bleat(r, .95, (0, 430), (.15, 460), (.6, 300), (1, 190), hz=7.5) * env(.95, .015, .45, 1.5)
        tree = mix(*[(t, g, mix((0, 1, thump(r, 82, .20, 2.1, .7, 1200)), (0, .8, s.wood(r, 210)), (0, .8, s.leaves(r, .35, 12, 1300)))) for t, g in ((1.0, 1.4), (1.16, .8), (1.34, .5))])
        return hall_(mix((0, .7, crack(r, 1400, .04, .8)), (0, 1.0, cry), (.35, .4, creak(r, .6, 60, (210, 430, 760))), tree, (1.25, .5, modal(r, 'bronze', 293.7, .7, 0))), r, .32, .5)
