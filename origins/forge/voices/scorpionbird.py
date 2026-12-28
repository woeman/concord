CAST['scorpionbird'] = .99; EXTRA.append('scorpionbird')


class scorpionbird:
    """A gatepost with a mind of its own. Dry basalt knocking on basalt, joint after joint up the tail, then one hard click as the sting lands.
    When he speaks it is a low hum inside the stone. When he falls he goes on falling, piece by piece."""

    def rattle(s, r, d, n, lo=300, hi=900, rise=True): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', q.uniform(lo, hi), .035, .8), (lambda u: .3 + .7 * u) if rise else (lambda u: 1 - u)))
    def hum(s, r, d, f): return voice(r, d, f * curve(d, (0, .94), (.3, 1.03), (.7, 1.), (1, .86)), (('u', 0), ('o', .5), ('u', 1)), 1.35, .35, .06, .1, .1, 14, .8, .02)

    def strike(s, r, v):
        return hall_(mix((0, .9, modal(r, 'stone', 620 + 160 * v, .12, .9)), (0, 1.0, crack(r, 2100 + 300 * v, .03, .8)), (0, .8, thump(r, 92, .16, 2.0, .6, 1300)), (.012, .7, modal(r, 'bone', 1350 + 200 * v, .05, .8)), (.03, .5, s.rattle(r, .26, 7, 500, 1500, False))), r, .18)

    def hit(s, r, v):
        return mix((0, 1, modal(r, 'stone', 480 - 60 * v, .10, .9)), (0, .7, crack(r, 1300 + 200 * v, .04, .9)), (0, .5, thump(r, 118, .11, 1.8, .5, 1200)), (.02, .6, s.rattle(r, .20, 6, 600, 1700, False)))

    def cast(s, r):
        L = CAST['scorpionbird']
        return hall_(mix((0, .8, s.rattle(r, L * .92, 26, 280, 1000)), (.10, .9, s.hum(r, .86, 98) * env(.86, .08, .4, 1.3)), (L, 1.6, thump(r, 58, .4, 2.4, .9, 1100)), (L, 1.2, crack(r, 1500, .05, .9)), (L, 1.0, modal(r, 'stone', 260, .4, .9)), (L + .07, .8, modal(r, 'stone', 330, .3, .9)), (L + .13, .8, modal(r, 'stone', 215, .4, .9)), (L + .05, .6, s.rattle(r, .7, 16, 400, 1300, False))), r, .34, .7)

    def death(s, r):
        return hall_(mix((0, 1., crack(r, 1000, .05, .9)), (0, .7, modal(r, 'stone', 300, .3, .9)), (.05, .9, s.hum(r, 1.0, 118) * env(1.0, .03, .4, 1.3) * curve(1.0, (0, 1), (1, .8))), (.35, .5, s.rattle(r, .8, 14, 350, 900)), (1.20, 1.6, thump(r, 54, .45, 2.5, 1., 1000)), (1.20, 1.2, crack(r, 1400, .06, .9)), (1.22, 1.2, s.rattle(r, .85, 40, 220, 1200, False)), (1.36, .7, modal(r, 'stone', 190, .4, .9))), r, .34, .65)
