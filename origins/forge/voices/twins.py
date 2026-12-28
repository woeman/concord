class twins:
    """Plaster on reeds, and more than one throat. A blow is a wall being hit: a dull clap, then crumbs. The voices are plain and level, held with no
    tremble at all and never quite together, because they have had nine thousand years to practise and still have not agreed who starts."""

    def wall(s, r, f=150, d=.16): return mix((0, 1, thump(r, f, d, 2.2, .7, 1500)), (0, .8, modal(r, 'stone', f * 2.6, .035, .6)), (0, .5, crack(r, 1500, .03, .4)))
    def crumbs(s, r, d, n=26): x = scatter(r, d, n, lambda q: modal(q, 'stone', q.uniform(700, 2100), q.uniform(.012, .035), .5)); return norm(lp(x, 3800) * np.linspace(1, 0, len(x)) ** .6)
    def reeds(s, r, d, a, b): return norm(hollow(slips(r, d, curve(d, (0, a), (1, b)), .5), (520, 940, 1700, 2600), .04, .3))
    def throats(s, r, d, fs, v=(('u', 0), ('a', 1)), late=.035): return mix(*[(late * i, .8, voice(r, d, curve(d, (0, f), (1, f * .985)), v, 1.12 - .05 * i, .30, .08, .2, .2, 22, 1.2, .0) * env(d, .05, d * .3, 1.2)) for i, f in enumerate(fs)])

    def strike(s, r, v):
        return hall_(mix((0, 1.5, s.wall(r, 118 + 26 * v)), (.03, .5, s.crumbs(r, .34)), (.02, .35, s.reeds(r, .22, 60, 30) * env(.22, .01, .1, 1.6)), (0, .4, s.throats(r, .16, (112 + 14 * v, 149 + 18 * v), (('o', 0), ('a', 1)), .012))), r, .15)

    def hit(s, r, v):
        return mix((0, 1.2, s.wall(r, 210 + 50 * v, .09)), (.02, .6, s.crumbs(r, .16, 14)), (.02, .45, s.throats(r, .14, (168 + 20 * v,), (('u', 0), ('o', 1)))))

    def cast(s, r):
        L = CAST['twins']; hum = s.throats(r, L + .02, (98, 131, 147), (('u', 0), ('u', 1)), .05)
        look = s.throats(r, 1.15, (98, 147, 196, 220, 294), (('a', 0), ('a', 1)), .012)
        return hall_(mix((0, .55, hum * np.linspace(.15, 1, len(hum))), (.05, .35, s.reeds(r, .5, 14, 60) * np.linspace(.2, 1, n_(.5))), (L, 1.6, s.wall(r, 74, .34)), (L + .05, .8, s.wall(r, 120, .16)), (L + .11, .7, s.wall(r, 104, .18)), (L + .02, 1.25, look), (L + .06, .6, s.crumbs(r, .7, 44))), r, .26, .42)

    def death(s, r):
        fall = mix((1.14, 1.9, s.wall(r, 62, .42)), (1.17, 1.2, s.wall(r, 108, .22)), (1.30, .8, s.wall(r, 88, .2)), (1.44, .4, s.wall(r, 130, .1)))
        return hall_(mix((0, .8, crack(r, 1100, .05, .7)), (.04, .6, s.reeds(r, .9, 12, 70) * np.linspace(.3, 1, n_(.9))), (.10, .9, s.throats(r, .95, (147, 110), (('a', 0), ('u', 1)), .06)), (0, 1, fall), (1.16, .9, s.crumbs(r, .8, 60))), r, .30, .5)


CAST['twins'] = .60; EXTRA.append('twins')
