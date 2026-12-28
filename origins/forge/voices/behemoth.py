CAST['behemoth'] = .95; EXTRA.append('behemoth')


class behemoth:
    """A river beast: a grunt that begins under water, then laughs its way down in heaves; wet breath through a wide nose; bronze under the flesh when he lands.
    Its spell is a long roar with the mouth full open, then his weight, and a row of bronze pipes struck one after another down the line."""

    def grunt(s, r, d, *f0, vowel=(('o', 0), ('a', .35), ('o', 1)), breath=.20): return mix((0, 1, voice(r, d, curve(d, *f0), vowel, .70, .50, .28, breath, .30, 21, 2.4, .06)), (0, .6, voice(r, d, curve(d, *[(t, f / 2) for t, f in f0]), vowel, .66, .6, .28, .1, .25, 15, 1.6, .05)))
    def heaves(s, r, n, f, gap=.17): return mix(*[(i * gap * (1 - .03 * i), (1 - i / (n + 1)) ** .8, s.grunt(r, .15, (0, f * (1 - .05 * i)), (.3, f * 1.12 * (1 - .05 * i)), (1, f * .72)) * env(.15, .012, .06, 1.5)) for i in range(n)])
    def blow(s, r, d=.3): return mix((0, 1, whoosh(r, d, 1300, 380, 620, 1.5, .2) * env(d, .010, .11, 1.6)), (.02, .35, scatter(r, d, 9, lambda q: whoosh(q, .03, 2600, 1300, 1900, 2., .2), lambda u: 1 - u)))
    def pipe(s, r, f, d=.5): return mix((0, .8, modal(r, 'bronze', f, d, .5)), (0, .5, modal(r, 'bone', f * 1.9, .07, .4)), (0, .7, thump(r, 74, .15, 2., .6, 700)))
    def splash(s, r, d=.6): return mix((0, .8, whoosh(r, d, 2800, 700, 1400, .8, .15) * env(d, .006, .18, 1.4)), (.03, .5, scatter(r, d, 14, lambda q: whoosh(q, .05, 3400, 1300, 2000, 2., .2), lambda u: (1 - u) ** 1.4)))

    def strike(s, r, v): return hall_(mix((0, .55, s.blow(r, .2)), (.02, .7, s.grunt(r, .22, (0, 118 + 12 * v), (.4, 132), (1, 84)) * env(.22, .015, .09, 1.5)), (.05, 1.2, thump(r, 66, .20, 2.2, .7, 900)), (.05, .55, modal(r, 'bone', 230 + 40 * v, .10, .4)), (.06, .35, s.pipe(r, 176 + 24 * v, .25))), r, .20)
    def hit(s, r, v): return mix((0, 1.0, thump(r, 78 + 10 * v, .15, 2.0, .6, 800)), (.01, .85, s.grunt(r, .26, (0, 128 - 10 * v), (.3, 146 - 10 * v), (1, 88)) * env(.26, .014, .09, 1.5)))

    def cast(s, r):
        L = CAST['behemoth']
        rise = mix((.0, .5, s.blow(r, .26)), (.16, 1.0, s.grunt(r, L - .20, (0, 78), (.35, 122), (.75, 138), (1, 112), vowel=(('o', 0), ('a', .3), ('a', .85), ('o', 1)), breath=.30) * env(L - .20, .10, .55, 1.1)))
        land = mix((0, 1.6, thump(r, 42, .50, 2.6, .9, 700)), (.01, .8, crack(r, 380, .12, .9)), (.02, .7, s.splash(r, .7)), *[(.055 * i, .75 * .90 ** i, s.pipe(r, f, .55)) for i, f in enumerate((98, 116, 131, 147, 174, 196))], (.42, .6, s.heaves(r, 4, 104)))
        return hall_(mix((0, .85, rise), (L, 1.0, land)), r, .34, .5)

    def death(s, r):
        cry = s.grunt(r, 1.25, (0, 128), (.15, 140), (.6, 88), (1, 48)) * env(1.25, .02, .6, 1.5)
        fall = mix((.60, .8, thump(r, 58, .28, 2.2, .7, 800)), (1.43, 1.6, thump(r, 42, .5, 2.5, .9, 700)), (1.44, .5, s.splash(r, .5)), (1.45, .5, s.pipe(r, 98, .7)), (1.62, .5, s.blow(r, .5)))
        return hall_(mix((0, 1.0, cry), fall), r, .30, .5)
