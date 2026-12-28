class tyredog:
    """Melqart's dog. A deep-chested hound with a wet mouth: the bark comes from low down, and there is always a shell cracking in his teeth.
    He is pleased with himself, and pants. He dies on a howl that runs out of breath."""

    def bark(s, r, d, f=170, rough=.5): return norm(voice(r, d, curve(d, (0, f * .8), (.14, f * 1.75), (.4, f * 1.3), (1, f * .75)), (('o', 0), ('a', .22), ('o', .7), ('u', 1)), .98, rough, .25, .3, .3, 38, 1.2, .03) * env(d, .005, d * .16, 1.9))
    def growl(s, r, d, a, b): return voice(r, d, curve(d, (0, a), (1, b)), (('m', 0), ('e', .5), ('a', 1)), 1.1, .8, .4, .25, .8, 27, 1.7, .03)
    def shell(s, r, f=900): return norm(mix((0, 1, crack(r, 2 * f, .03, .5)), (.006, .9, modal(r, 'bone', f, .045, .5)), (.02, .5, modal(r, 'bone', f * 1.4, .03, .4))))
    def pant(s, r, n, gap=.13): return mix(*[(i * gap, 1 - .08 * i, norm(bp(noise(r, .09), 700, 2600) * env(.09, .02, .03, 1.6))) for i in range(n)])
    def wet(s, r, d, n): return norm(scatter(r, d, n, lambda q: bubble(q, q.uniform(500, 1300), .05), lambda u: 1 - u))

    def strike(s, r, v):
        return hall_(mix((0, 1.4, s.shell(r, 760 + 170 * v)), (0, .6, slap(r, .07, 800, .5)), (.03, 1., s.bark(r, .19 + .03 * v, 165 + 35 * v)), (.05, .45, s.wet(r, .25, 7)), (.22, .3, s.growl(r, .16, 80, 66) * env(.16, .02, .05, 1.6))), r, .13)

    def hit(s, r, v):
        yelp = voice(r, .20, curve(.20, (0, 420 - 70 * v), (.25, 700 - 110 * v), (1, 330)), (('e', 0), ('a', .4), ('u', 1)), .72, .3, 0, .25, .1, 40, 1.2) * env(.20, .006, .03, 1.8)
        return mix((0, 1, slap(r, .09, 700 + 120 * v, .4)), (0, .45, thump(r, 118, .11, 1.8, .5, 1300)), (.015, .9, yelp), (.14, .35, s.pant(r, 1)))

    def cast(s, r):
        L = CAST['tyredog']; rise = np.linspace(.15, 1, n_(.42)) ** 1.4
        bites = mix((L, 1.7, s.shell(r, 620)), (L + .13, .7, s.shell(r, 830)), (L + .25, .6, s.shell(r, 740)))
        return hall_(mix((0, .8, s.growl(r, .42, 58, 92) * rise), (.40, .7, whoosh(r, .26, 400, 1900, 900, 1.6, .7)), (L - .05, .9, s.bark(r, .24, 200)), (0, 1, bites), (L, .9, thump(r, 88, .26, 2.2, .7, 1400)), (L, .9, splash(r, .5, 2500, 26)), (L + .06, .8, s.growl(r, .52, 98, 70) * tremble(np.ones(n_(.52)), 9., .7) * env(.52, .02, .15, 1.5)), (L + .3, .5, s.wet(r, .6, 16)), (L + .66, .4, s.pant(r, 3))), r, .22, .35)

    def death(s, r):
        f = curve(1.15, (0, 230), (.12, 430), (.45, 415), (.75, 330), (1, 170)); howl = voice(r, 1.15, f, (('u', 0), ('o', .3), ('u', 1)), .9, .22, .1, .3, .05, 30, 1.7, .015) * env(1.15, .03, .4, 1.4)
        return hall_(mix((0, .8, crack(r, 1000, .05, .8)), (0, .7, s.bark(r, .16, 230)), (.12, 1., howl), (1.02, .9, thump(r, 78, .28, 2.2, .8, 1100)), (1.05, .5, s.shell(r, 520)), (1.2, .4, s.pant(r, 2, .24))), r, .32, .5)


CAST['tyredog'] = .65; EXTRA.append('tyredog')
