CAST['illuyanka'] = .60; EXTRA.append('illuyanka')


class illuyanka:
    """The serpent who beat the storm. A chest as deep as a cistern, stones dragged under a great weight of scales, and, when he takes
    a heart, somebody else's thunder going down his throat. When he dies the thunder gets out."""

    def deep(s, r, d, *f0, vowel=(('u', 0), ('a', .45), ('o', 1)), growl=.35): return hollow(voice(r, d, curve(d, *f0), vowel, 2.3, .5, .35, .35, growl, 27, 1.15, .03), (260, 540, 980), .02, .85)
    def drag(s, r, d, a, b): return scales(r, d, curve(d, (0, a), (1, b)), 300, 1150)
    def breath(s, r, d, f=2100, hz=30): return hiss(r, d, curve(d, (0, f * .7), (.25, f * 1.15), (1, f * .6)), 1.1, .5, hz)

    def strike(s, r, v):
        jaws = mix((0, 1, modal(r, 'bone', 410 + 70 * v, .05, .5)), (.022, .8, modal(r, 'bone', 520 - 40 * v, .04, .4)), (0, .8, crack(r, 900 + 150 * v, .045, .9)))
        return hall_(mix((0, 1.6, jaws), (0, .7, thump(r, 88 - 6 * v, .20, 2.2, .7, 1300)), (.012, .9, s.breath(r, .34, 1900 + 250 * v) * env(.34, .01, .04, 1.8)), (.02, .6, s.deep(r, .34, (0, 120 + 18 * v), (1, 74)) * env(.34, .015, .07, 1.6))), r, .2)

    def hit(s, r, v):
        return mix((0, 1.1, crack(r, 700 + 130 * v, .05, .9)), (0, .5, thump(r, 100, .13, 1.9, .5, 1200)), (.012, .8, s.deep(r, .28, (0, 190 - 30 * v), (.2, 205 - 30 * v), (1, 104), vowel=(('a', 0), ('o', 1))) * env(.28, .01, .04, 1.7)), (.03, .5, s.drag(r, .24, 110, 50) * env(.24, .01)))

    def cast(s, r):
        L = CAST['illuyanka']; up = np.linspace(.1, 1, n_(L)) ** 1.6
        storm = mix((0, 1, zap(r, .34, 95, .7)), (.02, .8, fit(thunder(r, 1.1, .9), 1.1) * env(1.1, .01, .3, 1.4)))
        beats = mix(*[(t, g, mix((0, 1, thump(r, 78, .17, 2., .5, 1000)), (0, .3, zap(r, .08, 130, .5)))) for t, g in ((.52, 1.), (.66, .7), (.90, .9), (1.04, .6))])
        return hall_(mix((0, .8, fit(draw_in(s.breath(r, L, 2300)), L) * up), (0, .7, fit(s.drag(r, L, 30, 170), L) * up), (L, 1.7, modal(r, 'bone', 430, .06)), (L, 1.3, crack(r, 850, .06, .9)), (L + .01, 1.1, storm), (L + .28, .8, gulp(r, .24, 420)), (L, .8, beats), (L + .5, .55, s.deep(r, .8, (0, 70), (.4, 96), (1, 62)) * swell(.8, .35, 1.2, 1.5))), r, .3, .5)

    def death(s, r):
        roar = s.deep(r, 1.0, (0, 180), (.15, 225), (.6, 120), (1, 58), growl=.5) * env(1.0, .02, .4, 1.5)
        fall = mix(*[(t, g, mix((0, 1, thump(r, 70, .28, 2.3, .8, 1300)), (0, .6, s.drag(r, .3, 170, 40) * env(.3, .01)))) for t, g in ((.86, 1.5), (1.04, .8), (1.24, .5))])
        return hall_(mix((0, .9, crack(r, 800, .05, .9)), (0, .95, roar), fall, (1.12, .7, fit(thunder(r, .95, .5), .95) * env(.95, .03, .3, 1.5)), (1.3, .5, s.breath(r, .6, 1500, 14) * swell(.6, .2, 1, 1.7))), r, .34, .6)
