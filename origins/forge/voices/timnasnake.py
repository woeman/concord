CAST['timnasnake'] = .80; EXTRA.append('timnasnake')


class timnasnake:
    """Beaten metal that has learned to hiss. The breath comes thin, as through a pipe, with a rattle of small plates behind it; every bite
    is a hammer on a copper bowl. It dies like a dropped cauldron rolling to a stop."""

    def breath(s, r, d, a, b, q=2.2): return hiss(r, d, curve(d, (0, a), (1, b)), q, .5, 30)
    def plates(s, r, d, n, f=2600): return mix(*[(d * i / n + .008 * r.random(), .3 + .5 * r.random(), modal(r, 'bronze', f * (.8 + .5 * r.random()), .05, .5)) for i in range(n)])
    def bowl(s, r, f, d=.6): t = np.linspace(0, d, n_(d)); return sum(a * np.sin(2 * np.pi * f * k * t + p) * np.exp(-t * (3.2 + 1.8 * k) / d * .9) for k, a, p in ((1., 1., 0), (1.007, .6, 1), (2.41, .6, .5), (3.93, .42, .2), (5.7, .25, .8))) * .4
    def growl(s, r, d, *f0): return hollow(voice(r, d, curve(d, *f0), (('i', 0), ('a', .5), ('e', 1)), 1.4, .6, .5, .5, .35, 27, 1.1, .05), (520, 1400, 2600), .02, .6)

    def strike(s, r, v):
        return hall_(mix((0, .8, s.breath(r, .20, 1800 + 200 * v, 5200) * np.linspace(.05, 1, n_(.20)) ** 1.6), (.05, .35, s.plates(r, .13, 6)), (.18, 1.3, modal(r, 'bronze', 560 + 60 * v, .16, 1.)), (.18, .9, s.bowl(r, 430 + 50 * v, .5)), (.185, .8, thump(r, 130 - 6 * v, .12, 1.7, .5, 1500)), (.20, .5, crack(r, 2600 + 200 * v, .04, .7))), r, .15)

    def hit(s, r, v):
        return mix((0, .8, thump(r, 168 - 16 * v, .10, 1.6, .5, 1700)), (0, 1.0, s.bowl(r, 700 - 110 * v, .34)), (0, .5, crack(r, 2100, .04, .6)), (.03, .55, s.breath(r, .24, 4200 - 500 * v, 2100) * env(.24, .01, .05, 1.7)))

    def cast(s, r):
        L = CAST['timnasnake']; up = np.linspace(.06, 1, n_(L)) ** 1.8
        return hall_(mix((0, .8, s.breath(r, L, 1300, 6000) * up), (0, .55, s.plates(r, L * .97, 34) * 1.), (0, .5, s.growl(r, L, (0, 110), (1, 240)) * up), (L, 2.4, modal(r, 'bronze', 470, .3, 1.2)), (L, 1.7, s.bowl(r, 262, 1.2)), (L, 1.6, thump(r, 84, .28, 2.2, .7, 1400)), (L + .01, .9, s.breath(r, .32, 6200, 2400) * env(.32, .005, .05, 1.5)), (L + .20, 1.1, s.bowl(r, 392, .9)), (L + .20, .7, crack(r, 2500, .05, .8)), (L + .34, .30, s.breath(r, .7, 1500, 900, 1.2) * swell(.7, .25, 1, 1.6))), r, .22, .5)

    def death(s, r):
        out = s.breath(r, 1.0, 4200, 900) * env(1.0, .02, .4, 1.3); roll = mix(*[(1.18 + .16 * (1 - .82 ** i) / .18, .9 * .74 ** i, s.bowl(r, 300 + 9 * i, .30)) for i in range(9)])
        return hall_(mix((0, .8, s.growl(r, .9, (0, 330), (.25, 380), (1, 80)) * env(.9, .02, .4, 1.4)), (0, .7, out), (0, .4, s.plates(r, 1.1, 20, 2100)), (1.16, 1.9, s.bowl(r, 196, 1.1)), (1.16, 1.5, thump(r, 70, .32, 2.3, .8, 1000)), (0, .8, roll)), r, .26, .5)
