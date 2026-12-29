CAST['wanderrocks'] = 1.05; EXTRA.append('wanderrocks')


class wanderrocks:
    """Two great stones that grind when they shift, with the sea sucking at their feet. Over them a small dry crackle, fire in green leaves,
    and once in a while a serpent's breath. A blow is a boulder set down hard. They go under the way rocks do, with a long wash after."""

    def rock(s, r, f=120, ring=.16): return mix((0, 1, modal(r, 'stone', f, ring, .7)), (0, .8, modal(r, 'stone', f * 1.62, ring * .7, .6)), (0, .9, thump(r, f * .5, ring * 2.2, 2.3, .7, 1100)), (0, .5, crack(r, 900, .05, .9)))
    def grind(s, r, d, a=60, b=130): return norm(bp(noise(r, d), 90, 700) * (.55 + .45 * np.abs(np.resize(scales(r, d, curve(d, (0, a), (1, b)), 200, 900), n_(d)))))
    def pebbles(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', q.uniform(500, 1900), q.uniform(.02, .06), .5), lambda u: (1 - u) ** 1.3))
    def fire(s, r, d, n): return np.resize(mix((0, .5, norm(bp(noise(r, d), 250, 1400)) * .5), (0, .8, norm(scatter(r, d, n, lambda q: crack(q, q.uniform(1400, 3800), q.uniform(.008, .02), .5), lambda u: 1.)))), n_(d))
    def wash(s, r, d, peak=.3): return norm(bp(noise(r, d), 350, 4200) * swell(d, peak, 1.2, 1.8))
    def breath(s, r, d, a, b): return hiss(r, d, curve(d, (0, a), (1, b)), 1.8, .5, 30)

    def strike(s, r, v):
        return hall_(mix((0, .5, s.grind(r, .16) * np.linspace(.1, 1, n_(.16))), (.10, 1.6, s.rock(r, 132 - 22 * v, .15)), (.12, .6, s.pebbles(r, .34, 12)), (.12, .35, s.wash(r, .36, .2)), (.10, .3, s.fire(r, .3, 7) * env(.3, .01, .06, 1.6))), r, .2)

    def hit(s, r, v):
        return mix((0, 1.2, s.rock(r, 210 - 30 * v, .08)), (.02, .6, s.pebbles(r, .24, 9)), (.03, .4, s.fire(r, .2, 6) * env(.2, .01, .05, 1.6)))

    def cast(s, r):
        L = CAST['wanderrocks']; up = np.linspace(.05, 1, n_(L)) ** 1.5; hum = choir(r, 1.0, (98, 147, 196, 247), 'o', .95, .2) * env(1.0, .04, .5, 1.3)
        return hall_(mix((0, .9, s.grind(r, L, 40, 170) * up), (0, .5, s.fire(r, L, 26) * up), (.1, .4, choir(r, L - .1, (73, 110, 147), 'u', .95, .2) * up[:n_(L - .1)]), (L, 2.4, s.rock(r, 74, .42)), (L + .05, 1.2, s.rock(r, 96, .26)), (L + .02, .9, s.wash(r, .95, .16)), (L, .75, hum), (L + .06, .7, s.fire(r, .8, 22) * env(.8, .05, .3, 1.4)), (L + .10, .5, s.pebbles(r, .6, 16))), r, .32, .6)

    def death(s, r):
        return hall_(mix((0, 1.2, s.rock(r, 150, .14)), (0, .8, s.breath(r, .8, 3600, 900) * env(.8, .02, .3, 1.4)), (.1, .8, s.grind(r, 1.05, 150, 40) * swell(1.05, .3, 1.1, 1.3)), (.1, .5, s.fire(r, 1.0, 20) * env(1.0, .02, .3, 1.7)), (.62, .8, s.rock(r, 118, .2)), (1.22, 2.2, s.rock(r, 62, .5)), (1.24, 1.2, s.wash(r, .86, .2)), (1.30, .5, s.pebbles(r, .6, 18))), r, .3, .6)
