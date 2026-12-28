CAST['og'] = .95; EXTRA.append('og')


class og:
    """The last of his kind, and very old. A chest like a barn: the note starts under the floor and the breath takes a long time to come.
    What he carries makes more noise than he does. Iron rattles on him; stones roll off him; a mountain, set down, is heard for a while."""

    def chest(s, r, d, *f0, vowel=(('u', 0), ('o', .3), ('a', .7), ('o', 1)), growl=.4): return norm(mix((0, 1, voice(r, d, curve(d, *f0), vowel, 1.95, .65, .6, .30, growl, 21, 1.1, .03)), (0, .35, lp(voice(r, d, curve(d, *[(u, f * .5) for u, f in f0]), vowel, 2.2, .5, .6, .1, .3, 15, 1., .02), 900))))
    def rock(s, r, f=130, ring=.16): return mix((0, 1, modal(r, 'stone', f, ring, .6)), (0, .6, modal(r, 'stone', f * 1.41, ring * .7, .4)), (0, .9, thump(r, f * .42, ring * 2., 2.4, .8, 1100)))
    def iron(s, r, f=310): return mix((0, 1, modal(r, 'bronze', f, .16, .4)), (.03, .6, modal(r, 'coin', f * 1.7, .10, .3)), (.07, .4, modal(r, 'bronze', f * 1.26, .12, .2)))
    def rubble(s, r, d, n, lo=300, hi=1500): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(lo), np.log(hi))), q.uniform(.03, .08), .4), lambda u: (1 - u) ** 1.3))
    def grind(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .6), 2200), (120, 210, 430, 800), .04, .3)

    def strike(s, r, v):
        return hall_(mix((0, 1.6, s.rock(r, 122 + 16 * v)), (0, .7, crack(r, 850, .05, .9)), (0, .45, s.iron(r, 290 + 40 * v)), (.03, .75, s.rubble(r, .38, 13)), (.02, .85, s.chest(r, .40, (0, 92 + 12 * v), (.2, 128 + 14 * v), (1, 66), growl=.5) * env(.40, .02, .08, 1.6))), r, .2, .4)

    def hit(s, r, v):
        return mix((0, .9, thump(r, 86, .16, 2., .6, 1200)), (0, .5, s.iron(r, 360 + 50 * v)), (0, .5, crack(r, 1200, .03, .6)), (.02, 1.0, s.chest(r, .32, (0, 118 - 14 * v), (.2, 126 - 14 * v), (1, 78), vowel=(('o', 0), ('a', .3), ('m', 1)), growl=.25) * env(.32, .012, .07, 1.7)))

    def cast(s, r):
        L = CAST['og']; up = np.linspace(.1, 1, n_(L)) ** 1.5; fly = curve(.42, (0, 900), (1, 260))
        after = mix(*[(L + t, g, s.rock(r, f, .2)) for t, g, f in ((0, 2., 78), (.05, 1.2, 118), (.22, .8, 150), (.40, .7, 104), (.62, .5, 170))])
        return hall_(mix((0, 1.1, s.chest(r, .80, (0, 58), (.45, 78), (.8, 132), (1, 120)) * env(.80, .10, .55, 1.3)), (0, .5, s.grind(r, L, 14, 55) * up), (L - .42, .8, norm(lp(noise(r, .42), 1500)) * np.linspace(0, 1, n_(.42)) ** 2.2), (L, 1.7, thump(r, 40, .8, 2.8, .9, 1100)), (L, 1.0, crack(r, 700, .08, .9)), (0, 1., after), (L + .06, .9, s.rubble(r, 1.05, 44)), (L + .02, .6, rumble(r, 1.2, 120) * env(1.2, .01, .4, 1.5))), r, .32, .7)

    def death(s, r):
        out = s.chest(r, 1.15, (0, 128), (.15, 150), (.5, 104), (1, 44), vowel=(('a', 0), ('o', .55), ('u', 1)), growl=.5) * env(1.15, .02, .5, 1.4)
        fall = mix(*[(t, g, s.rock(r, f, .18)) for t, g, f in ((.55, .7, 160), (1.30, 1.9, 84), (1.42, .9, 128), (1.62, .5, 190))])
        return hall_(mix((0, .8, crack(r, 900, .06, .8)), (0, 1.1, out), (0, 1., fall), (1.30, .9, thump(r, 42, .6, 2.6, .9, 1000)), (1.34, .5, s.iron(r, 250)), (1.32, .8, s.rubble(r, .85, 38))), r, .3, .6)
