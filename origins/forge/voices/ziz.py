CAST['ziz'] = .99; EXTRA.append('ziz')


class ziz:
    """A bird too big to hear all of at once. The heron's rough croak, dropped until it is felt; wings that move a great deal of air;
    and always water, somewhere far down, round its feet."""

    def croak(s, r, d, f, *shape, rough=.75, size=1.25): return voice(r, d, f * curve(d, *(shape or ((0, .86), (.2, 1.08), (.6, .98), (1, .70)))), (('o', 0), ('a', .35), ('e', .8), ('a', 1)), size, rough, .14, .2, .14, 26, 1.6, .03)
    def tide(s, r, d, g=1.): return g * norm(bp(noise(r, d), 180, 1500)) * swell(d, .35, 1.4, 1.6)

    def strike(s, r, v):
        return hall_(mix((0, 1.0, flap(r, .30, 170 + 30 * v, 1.)), (0, .8, crack(r, 1700 + 300 * v, .03, .7)), (0, .7, thump(r, 84, .2, 2.2, .7, 1200)), (.01, .7, splash(r, .34)), (.02, .6, s.croak(r, .34, 230 + 50 * v) * env(.34, .012, .08, 1.7))), r, .20)

    def hit(s, r, v):
        return mix((0, 1, norm(bp(noise(r, .10), 260, 1500) * env(.10, .001, .005, 3))), (0, .6, thump(r, 104, .13, 1.9, .5, 1200)), (.012, .9, s.croak(r, .26, 330 - 50 * v, (0, 1.15), (.2, 1.2), (1, .7), rough=.9) * env(.26, .008, .04, 1.8)))

    def cast(s, r):
        L = CAST['ziz']; up = np.linspace(.05, 1, n_(L)) ** 1.5; t = np.arange(n_(1.1)) / n_(1.1)
        dark = norm(sum(np.sin(2 * np.pi * np.cumsum(np.full(n_(1.1), f)) / n_(1.0)) for f in (55, 82.4, 110.3, 130.8))) * env(1.1, .02, .5, 1.4)
        return hall_(mix((0, .8, flap(r, .36, 150, 1.)), (.36, 1.0, flap(r, .38, 170, 1.)), (0, .7, whoosh(r, L, 160, 900, 1100, 1.6, .95) * up), (.24, 1.0, s.croak(r, .95, 190, (0, .7), (.3, 1.05), (.75, 1.25), (1, 1.)) * env(.95, .04, .4, 1.4)), (L, 1.4, thump(r, 52, .55, 2.6, .9, 900)), (L, 1.2, flap(r, .5, 130, 1.)), (L, .9, dark), (L + .05, .6, s.tide(r, .95))), r, .36, .7)

    def death(s, r):
        cry = s.croak(r, .95, 260, (0, .9), (.15, 1.2), (.5, .9), (1, .45), rough=.9) * env(.95, .012, .3, 1.5)
        return hall_(mix((0, .9, crack(r, 900, .05, .9)), (0, .95, cry), (.36, .7, flap(r, .34, 170, 1.)), (.70, .8, flap(r, .36, 150, 1.)), (1.20, 1.6, thump(r, 48, .5, 2.6, 1., 1000)), (1.20, 1.2, splash(r, .7)), (1.32, .8, s.tide(r, .7)), (1.26, .5, norm(scatter(r, .6, 12, lambda q: modal(q, 'stone', q.uniform(240, 700), .06, .7), lambda u: 1 - u)))), r, .38, .7)
