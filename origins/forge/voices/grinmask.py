class grinmask:
    """An empty clay face that laughs. The mouth is a hole in a pot, so every ha comes out hollow and close; the clay ticks and rattles as the jaw
    claps. It never sounds angry. The big laugh drops lower as it goes on, and by the end there is a roomful of them, none quite in time."""

    def pot(s, r, f=310, ring=.06): return mix((0, 1, modal(r, 'stone', f, ring, .55)), (0, .5, modal(r, 'bone', f * 1.83, ring * .6, .3)))
    def shards(s, r, d, n): return norm(scatter(r, d, n, lambda q: s.pot(q, q.uniform(520, 1700), q.uniform(.012, .04)), lambda u: (1 - u) ** 1.3))
    def ha(s, r, d, f, size=1.25, rough=.4): return hollow(voice(r, d, curve(d, (0, f * 1.18), (.25, f), (1, f * .74)), (('a', 0), ('a', .5), ('o', 1)), size, rough, .25, .4, .2, 19, 1.4, .0) * env(d, .012, d * .55, 1.5), (310, 690, 1180, 2100), .05, .55)
    def laugh(s, r, n, f, step=.19, d=.17, drop=.94, size=1.25, rough=.4): return mix(*[(i * step * (1 + .03 * i), 1 - .05 * i, s.ha(r, d, f * drop ** i, size, rough)) for i in range(n)])
    def breath(s, r, d): return hiss(r, d, curve(d, (0, 500), (1, 2100)), 1.1, .25, 9) * np.linspace(.1, 1, n_(d)) ** 1.6

    def strike(s, r, v):
        return hall_(mix((0, 1.3, s.pot(r, 250 + 60 * v, .07)), (0, 1.7, thump(r, 92, .19, 2.2, .8, 1300)), (.015, 1.2, s.laugh(r, 2, 205 + 40 * v, .13, .12)), (.05, .4, s.shards(r, .24, 9))), r, .14)

    def hit(s, r, v):
        return mix((0, 1.4, s.pot(r, 420 + 90 * v, .08)), (.01, .6, crack(r, 1700, .025, .4)), (.03, .5, s.shards(r, .2, 10)), (.03, .5, s.ha(r, .13, 260 + 40 * v)))

    def cast(s, r):
        L = CAST['grinmask']; more = [(L + .10 + .055 * i, .42, s.laugh(r, 5, f, .185 + .012 * i, .15, .97, z, .3)) for i, (f, z) in enumerate(((262, 1.0), (330, .86), (208, 1.35)))]
        return hall_(mix((0, .8, s.breath(r, L - .06)), (.1, .35, s.shards(r, L - .2, 22)[::-1]), (L - .01, 2.0, thump(r, 60, .36, 2.4, .8, 900)), (L, 1.7, s.laugh(r, 5, 158, .20, .19, .92, 1.6, .55)), *more, (L, .5, s.shards(r, .9, 22))), r, .30, .5)

    def death(s, r):
        return hall_(mix((0, .8, crack(r, 1300, .05, .6)), (.05, 1.0, s.laugh(r, 4, 240, .2, .17, .86)), (1.02, 1.8, s.pot(r, 150, .12)), (1.02, 2.1, thump(r, 74, .25, 2.2, .8, 1500)), (1.05, .9, s.pot(r, 270, .08)), (1.04, 1.1, s.shards(r, .85, 46)), (1.45, .45, s.laugh(r, 3, 300, .17, .13, .9, .9, .2))), r, .30, .5)


CAST['grinmask'] = 1.0; EXTRA.append('grinmask')
