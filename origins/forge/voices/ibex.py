CAST['ibex'] = .72; EXTRA.append('ibex')


class ibex:
    """A mountain ibex: a hard sneeze of a whistle for a warning, a deep broken bleat, and the crack of two sets of horns that carries across a valley.
    Under it, stone: every blow is alabaster on rock, and it rings for a moment as cut stone does."""

    def bleat(s, r, d, *f0, vowel=(('o', 0), ('e', .4), ('o', 1)), hz=7.4, breath=.24): return tremble(voice(r, d, curve(d, *f0), vowel, .78, .42, .22, breath, .16, 26, 1.7, .04), hz, .55, r, .22)
    def snort(s, r, d=.16, lo=900, hi=2600): return whoosh(r, d, hi, lo, 1500, 2.2, .1) * env(d, .004, .05, 1.8)
    def clash(s, r, f=520): return mix((0, 1.1, crack(r, 1150, .030, .75)), (0, .9, modal(r, 'bone', f, .09, .4)), (0, .5, modal(r, 'bone', f * 1.52, .06, .4)), (.004, .35, modal(r, 'stone', f * 2.1, .16, .2)), (0, .55, thump(r, 105, .10, 1.9, .5, 900)))

    def strike(s, r, v): return hall_(mix((0, .55, s.snort(r, .14, 800 + 150 * v)), (.03, 1.0, s.clash(r, 690 + 130 * v)), (.05, .4, whoosh(r, .20, 500, 1700, 700, 1.4, .3))), r, .22)
    def hit(s, r, v): return mix((0, .9, crack(r, 1300 + 200 * v, .03, .8)), (0, .5, modal(r, 'stone', 760 + 140 * v, .10, .2)), (.012, 1.0, s.bleat(r, .25, (0, 270 - 30 * v), (.2, 300 - 30 * v), (1, 205), hz=12) * env(.25, .01, .07, 1.5)))

    def cast(s, r):
        L = CAST['ibex']
        rise = mix((0, .8, s.bleat(r, L * .72, (0, 170), (.5, 215), (1, 275), hz=8.5) * env(L * .72, .03, L * .5, 1.3)), (.10, .5, fit(whoosh(r, L - .1, 260, 1500, 1900, 1.2, .9), L - .1) * np.linspace(.1, 1, n_(L - .1)) ** 1.8), (.02, .5, s.snort(r, .18)), (.05, .35, scatter(r, .30, 6, lambda q: modal(q, 'stone', q.uniform(700, 1500), .05, .3), lambda u: 1 - u)))
        land = mix((0, 1.4, s.clash(r, 360)), (0, 1.2, thump(r, 58, .34, 2.3, .8, 900)), (.01, .8, crack(r, 700, .09, .9)), (.05, .7, scatter(r, .55, 14, lambda q: modal(q, 'stone', q.uniform(380, 1300), .08, .4), lambda u: (1 - u) ** 1.5)), (.02, .45, choir(r, .9, (220, 330, 440), 'o', .8, .2) * env(.9, .02, .35, 1.5)), (.02, .4, modal(r, 'bronze', 440, .7, .1)))
        return hall_(mix((0, .85, rise), (L, 1.0, land)), r, .34, .5)

    def death(s, r):
        cry = s.bleat(r, 1.0, (0, 285), (.15, 310), (.6, 200), (1, 120), hz=6.2) * env(1.0, .015, .5, 1.5)
        fall = mix(*[(t, g, mix((0, 1, thump(r, 66, .24, 2.2, .7, 1000)), (0, .7, modal(r, 'stone', 420, .10, .3)), (.01, .7, scatter(r, .3, 7, lambda q: modal(q, 'stone', q.uniform(500, 1400), .06, .3), lambda u: 1 - u)))) for t, g in ((1.05, 1.0), (1.36, 1.4), (1.52, .5))])
        return hall_(mix((0, .8, s.clash(r, 560)), (.02, 1.0, cry), fall), r, .30, .5)
