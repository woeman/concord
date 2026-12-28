class ghassul:
    """The masked dancer. A hide drum, a string of dried seed pods at the ankle and one voice humming behind plaster, which makes it hollow
    and near. Paint lands wet. When the star is drawn the drum runs, the pods shake, and the hum opens into two notes at once."""

    def drum(s, r, f=96, ring=.22): return mix((0, 1, thump(r, f, ring, 1.7, .55, 1500)), (0, .35, slap(r, .05, 900, 0)))
    def pods(s, r, d, n, shape=lambda u: 1 - u): return norm(scatter(r, d, n, lambda q: modal(q, 'bone', q.uniform(1500, 3400), q.uniform(.010, .025), .5), shape))
    def mask(s, r, d, *f0, vowel=(('m', 0), ('o', .35), ('u', 1))): return hollow(voice(r, d, curve(d, *f0), vowel, 1.0, .12, .05, .25, .1, 26, 1.4, .015), (420, 840, 1500), .02, .55)
    def wet(s, r, d=.16, f=1500): return splash(r, d, f, 9)

    def strike(s, r, v):
        return hall_(mix((0, .4, s.pods(r, .12, 9, lambda u: u)), (.05, 1.2, s.wet(r, .20, 1300 + 350 * v)), (.05, .9, slap(r, .07, 700 + 160 * v, 0)), (.05, .9, s.drum(r, 104 + 18 * v, .16)), (.07, .5, s.mask(r, .2, (0, 236 + 40 * v), (1, 170)) * env(.2, .01, .06, 1.7)), (.12, .4, s.pods(r, .2, 8))), r, .12)

    def hit(s, r, v):
        return mix((0, 1, modal(r, 'stone', 520 + 130 * v, .035, .4)), (0, .5, crack(r, 1900, .025, .3)), (.01, .8, s.mask(r, .19, (0, 262 - 36 * v), (.3, 280 - 36 * v), (1, 176)) * env(.19, .008, .05, 1.7)), (.03, .5, s.pods(r, .18, 9)))

    def cast(s, r):
        L = CAST['ghassul']; beats = [0, .19, .34, .46, .55, .62]; up = np.linspace(.15, 1, n_(L)) ** 1.2
        return hall_(mix(*[(b, .5 + .09 * i, s.drum(r, 88 + 6 * i, .13)) for i, b in enumerate(beats)], (0, .7, s.pods(r, L, 46, lambda u: .3 + u)[:n_(L)] * up), (0, .6, s.mask(r, L + .1, (0, 150), (.7, 188), (1, 220)) * env(L + .1, .1, L * .8, 1.3)), (L, 1.5, s.drum(r, 70, .4)), (L, .8, s.wet(r, .35, 1800)), (L + .02, .9, s.mask(r, 1.05, (0, 220), (.15, 224), (1, 219), vowel=(('o', 0), ('a', .25), ('u', 1))) * env(1.05, .03, .4, 1.4)), (L + .06, .6, s.mask(r, .95, (0, 330), (1, 329), vowel=(('o', 0), ('a', .3), ('o', 1))) * env(.95, .06, .4, 1.4)), (L + .05, .5, s.pods(r, .8, 34))), r, .26, .5)

    def death(s, r):
        return hall_(mix((0, .8, crack(r, 1300, .05, .6)), (.02, .9, s.mask(r, .85, (0, 230), (.25, 212), (1, 108)) * env(.85, .02, .35, 1.4)), *[(.15 + .22 * i + .03 * i * i, .7 - .1 * i, s.drum(r, 92 - 7 * i, .16)) for i in range(4)], (.2, .4, s.pods(r, .7, 18)), (1.12, 1.3, thump(r, 62, .34, 2.2, .7, 1000)), (1.12, .8, modal(r, 'stone', 330, .07, .5)), (1.16, .7, s.pods(r, .6, 26)), (1.2, .4, norm(scatter(r, .5, 14, lambda q: modal(q, 'stone', q.uniform(700, 2000), .03, .3), lambda u: (1 - u) ** 1.4)))), r, .3, .55)


CAST['ghassul'] = .65; EXTRA.append('ghassul')
