CAST['ginnaye'] = 1.0; EXTRA.append('ginnaye')


class ginnaye:
    """Village men, not soldiers, and more of them than you can see. Short words given together from the chest; ash shafts, bronze points,
    a shield knocked with a spear. The spell is two knocks on the ground and one shout. When they fall there is a long breath, and wind."""

    def man(s, r, d, f, size, vowel=(('a', 0), ('a', .6), ('e', 1)), growl=.28): return voice(r, d, curve(d, (0, f * .92), (.18, f * 1.16), (1, f * .74)), vowel, size, .5, .4, .32, growl, 24, 1.05, .02)
    def men(s, r, d, n, f=128, vowel=(('a', 0), ('a', .6), ('e', 1)), late=.035): return norm(mix(*[(r.uniform(0, late), r.uniform(.7, 1), s.man(r, d, f * r.uniform(.84, 1.22), r.uniform(1.12, 1.32), vowel)) for _ in range(n)])[:n_(d)])
    def shaft(s, r, f=240): return mix((0, 1, modal(r, 'wood', f, .07, .5)), (0, .5, modal(r, 'wood', f * 1.7, .04, .4)), (0, .5, thump(r, f * .45, .10, 2., .5, 900)))
    def point(s, r, f=1180): return mix((0, 1, modal(r, 'bronze', f, .10, .3)), (0, .6, crack(r, f * 1.6, .02, .6)))
    def boss(s, r, f=340): return mix((0, 1, modal(r, 'bronze', f, .20, .4)), (0, .5, modal(r, 'bronze', f * 1.47, .13, .2)), (0, .7, thump(r, 120, .12, 2.2, .6, 1000)))
    def rush(s, r, d, a=500, b=2600): return norm(bp(noise(r, d), a, b) * swell(d, .55, 1.4, 1.6))

    def strike(s, r, v):
        return hall_(mix((0, .9, s.men(r, .30, 3, 126 + 14 * v) * env(.30, .015, .05, 1.8)), (.02, .5, s.rush(r, .15)), (.13, 1.2, s.point(r, 1080 + 170 * v)), (.13, .9, s.shaft(r, 220 + 30 * v)), (.15, .55, s.boss(r, 330 + 40 * v))), r, .15)

    def hit(s, r, v):
        return mix((0, 1.1, s.boss(r, 300 - 34 * v)), (0, .5, s.shaft(r, 300)), (.02, .8, s.man(r, .24, 142 - 16 * v, 1.2, (('o', 0), ('a', .4), ('m', 1)), .15) * env(.24, .012, .05, 1.8)))

    def cast(s, r):
        L = CAST['ginnaye']; knock = lambda f: mix(*[(r.uniform(0, .025), .8, s.shaft(r, f * r.uniform(.9, 1.12))) for _ in range(5)], (0, 1.1, thump(r, 58, .28, 2.4, .8, 900)))
        ring = mix((0, 1., modal(r, 'bronze', 294, .9, .2)), (0, .6, modal(r, 'bronze', 441, .8, .1)), (0, .35, modal(r, 'bronze', 588, .6, .1)))
        low = s.men(r, .50, 4, 98, (('m', 0), ('o', .5), ('a', 1)), .05) * np.linspace(.15, 1, n_(.50)) ** 1.4
        return hall_(mix((.20, .7, knock(170)), (.46, 1.5, knock(150)), (.50, .55, low), (L - .16, .9, s.rush(r, .22, 420, 3000)), (L - .06, 1.7, s.men(r, .62, 6, 146, late=.045) * env(.62, .02, .16, 1.5)), (L, 1.2, mix(*[(r.uniform(0, .05), .7, s.point(r, 900 * r.uniform(.9, 1.3))) for _ in range(5)])), (L, 1.2, s.boss(r, 262)), (L, .55, ring), (L, .9, thump(r, 50, .4, 2.5, .8, 900))), r, .28, .5)

    def death(s, r):
        fall = mix(*[(t, g, x) for t, g, x in ((.42, .7, s.shaft(r, 190)), (.80, .9, s.boss(r, 280)), (1.02, .8, s.shaft(r, 230)), (1.24, 1.5, thump(r, 56, .4, 2.5, .8, 900)), (1.26, .9, s.boss(r, 220)), (1.46, .5, s.shaft(r, 260)))])
        out = s.men(r, .95, 4, 124, (('a', 0), ('o', .5), ('u', 1)), .16) * env(.95, .02, .25, 1.6)
        return hall_(mix((0, 1., out), (0, 1., fall), (1.05, .45, norm(bp(pink(r, .95), 240, 1100) * swell(.95, .4, 1.2, 1.4)))), r, .3, .6)
