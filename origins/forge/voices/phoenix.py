CAST['phoenix'] = .99; EXTRA.append('phoenix')


class phoenix:
    """A bird that is on fire and has done this before. A clear rising call with a warm throat, wings that roar like a hearth when they
    open, and resin that cracks as it burns. When he dies the fire goes up, and right at the end a small voice answers."""

    def call(s, r, d, f, *shape, rough=.18, size=.62): return voice(r, d, f * curve(d, *(shape or ((0, .72), (.25, 1.0), (.6, 1.22), (1, .95)))), (('u', 0), ('o', .3), ('a', .7), ('e', 1)), size, rough, .05, .16, .06, 38, 1.1, .03)
    def crackle(s, r, d, n): return norm(scatter(r, d, n, lambda q: crack(q, q.uniform(1200, 3600), .02, .4), lambda u: 1 - .5 * u))
    def roar(s, r, d, k=34): return fire(r, d, k, 1.1)

    def strike(s, r, v):
        return hall_(mix((0, 1.0, flap(r, .26, 240 + 40 * v, .8)), (0, 1.0, s.roar(r, .42) * env(.42, .008, .06, 1.7)), (0, .7, crack(r, 1100 + 250 * v, .05, .8)), (0, .5, thump(r, 98, .18, 2.1, .6, 1300)), (.02, .6, s.call(r, .32, 560 + 130 * v) * env(.32, .015, .08, 1.7))), r, .17)

    def hit(s, r, v):
        return mix((0, 1, norm(bp(noise(r, .09), 320, 1600) * env(.09, .001, .005, 3))), (0, .5, thump(r, 118, .12, 1.8, .5, 1300)), (.01, .5, s.crackle(r, .22, 6)), (.012, .8, s.call(r, .26, 720 - 120 * v, (0, 1.2), (.2, 1.25), (1, .75), rough=.45) * env(.26, .008, .04, 1.8)))

    def cast(s, r):
        L = CAST['phoenix']; up = np.linspace(.06, 1, n_(L)) ** 1.6
        return hall_(mix((0, .8, flap(r, .30, 230, .9)), (.32, .9, flap(r, .32, 260, .9)), (0, .7, fit(s.roar(r, L, 26), L) * up), (.22, 1.0, s.call(r, .95, 520, (0, .6), (.3, 1.0), (.75, 1.5), (1, 1.3)) * env(.95, .03, .45, 1.4)), (L, 1.5, crack(r, 700, .07, .9)), (L, 1.2, thump(r, 70, .36, 2.4, .8, 1300)), (L, 1.5, s.roar(r, 1.15, 60) * env(1.15, .012, .3, 1.5)), (L + .03, .7, s.crackle(r, .8, 20)), (L + .02, .45, modal(r, 'wood', 210, .12))), r, .28, .5)

    def death(s, r):
        cry = s.call(r, .85, 640, (0, .9), (.15, 1.25), (.5, .9), (1, .42), rough=.5) * env(.85, .01, .3, 1.5)
        chick = s.call(r, .22, 1250, (0, .8), (.4, 1.15), (1, 1.0), rough=.05, size=.3) * env(.22, .02, .08, 1.8)
        return hall_(mix((0, .9, crack(r, 1000, .05, .9)), (0, .95, cry), (.36, .6, flap(r, .28, 230, .9)), (.62, .7, flap(r, .3, 210, 1.)), (1.05, 1.3, s.roar(r, .85, 50) * swell(.85, .3, 1.2, 1.5)), (1.20, 1.3, thump(r, 66, .34, 2.4, .8, 1200)), (1.22, .6, s.crackle(r, .5, 12)), (1.80, .55, chick)), r, .32, .55)
