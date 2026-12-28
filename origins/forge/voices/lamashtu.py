CAST['lamashtu'] = .88; EXTRA.append('lamashtu')


class lamashtu:
    """A lioness, close to, at night: hardly any note, mostly air dragged over something wet. A dry hiss of snakes and clay runs under it.
    Her amulets are inscribed with seven names, so the spell is one roar answered by six more, each further off and lower than the last."""

    def roar(s, r, d, *f0, vowel=(('o', 0), ('a', .3), ('a', .7), ('o', 1)), growl=.75): return norm(mix((0, 1, voice(r, d, curve(d, *f0), vowel, 1.45, .8, .7, .42, growl, 27, 1.0, .04)), (0, .5, lp(voice(r, d, curve(d, *[(u, f * .5) for u, f in f0]), vowel, 1.9, .6, .6, .2, .6, 19, 1., .03), 1100)), (0, .30, lp(noise(r, d), 2600))))
    def hiss(s, r, d): return norm(lp(noise(r, d), 5200) - lp(noise(r, d), 1900) * .5) * env(d, .04, d * .3, 1.6)
    def clay(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', q.uniform(480, 1500), q.uniform(.02, .06), .5), lambda u: (1 - u) ** 1.4))

    def strike(s, r, v):
        return hall_(mix((0, 1.2, thump(r, 96 + 12 * v, .16, 2.2, .7, 1100)), (0, .7, crack(r, 1300 + 200 * v, .035, .8)), (0, .45, s.hiss(r, .36)), (.01, 1.0, s.roar(r, .40, (0, 150 + 18 * v), (.25, 196 + 18 * v), (1, 96)) * env(.40, .015, .10, 1.6)), (.0, .75, modal(r, 'stone', 620 + 90 * v, .11, .7)), (.02, .8, s.clay(r, .34, 14))), r, .16, .35)

    def hit(s, r, v):
        return norm(mix((0, .9, thump(r, 74 + 8 * v, .15, 2.2, .7, 1000)), (0, .9, s.clay(r, .26, 12)), (0, .6, modal(r, 'stone', 760 - 90 * v, .07, .6)), (0, .35, s.hiss(r, .26)), (.02, 1.1, s.roar(r, .34, (0, 118 - 12 * v), (.22, 176 - 14 * v), (1, 70), vowel=(('u', 0), ('a', .35), ('o', 1)), growl=.95) * env(.34, .02, .10, 1.5))))

    def cast(s, r):
        L = CAST['lamashtu']; up = np.linspace(.05, 1, n_(L)) ** 1.8
        names = mix(*[(L + .10 + .15 * i, .80 * .80 ** i, lp(s.roar(r, .62, (0, 168 * .925 ** i), (.2, 214 * .925 ** i), (1, 98 * .925 ** i)), 3600 - 400 * i) * env(.62, .05, .22, 1.5)) for i in range(6)])
        return hall_(mix((0, .55, s.hiss(r, L)), (0, .8, s.roar(r, L, (0, 62), (.7, 84), (1, 120), vowel=(('m', 0), ('o', .8), ('a', 1)), growl=.9) * up), (L, 1.7, s.roar(r, 1.0, (0, 176), (.14, 252), (.5, 224), (1, 104), growl=.8) * env(1.0, .02, .5, 1.4)), (L, 1., thump(r, 52, .5, 2.6, .8, 900)), (0, 1., names)), r, .34, .8)

    def death(s, r):
        out = s.roar(r, 1.1, (0, 214), (.18, 238), (.5, 150), (1, 58), vowel=(('a', 0), ('a', .4), ('o', .7), ('u', 1)), growl=.7) * env(1.1, .02, .45, 1.4)
        return hall_(mix((0, .7, crack(r, 1200, .05, .8)), (0, 1.1, out), (1.18, 1.1, thump(r, 64, .35, 2.4, .8, 900)), (1.20, .7, s.clay(r, .75, 30)), (.9, .35, s.hiss(r, .8))), r, .3, .6)
