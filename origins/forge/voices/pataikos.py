class pataikos:
    """The little god on the prow. He is oak all through, so every blow is a knock on a hollow log, and he finds it funny: a short thick laugh
    from the belly. Under him there is always a ship: rope creaking, water slapping the bows. He dies like a plank dropped on a quay."""

    def knock(s, r, f=300, ring=.09): return mix((0, 1, modal(r, 'wood', f, ring, .6)), (0, .7, modal(r, 'wood', f * 1.62, ring * .6, .4)), (0, .5, thump(r, f * .42, ring * 1.4, 2., .6, 1300)))
    def ho(s, r, d, f): return voice(r, d, curve(d, (0, f * 1.12), (.25, f * 1.2), (1, f * .82)), (('a', 0), ('o', .4), ('u', 1)), 1.28, .38, .12, .28, .25, 30, 1.6, .02) * env(d, .012, d * .25, 1.7)
    def laugh(s, r, n, f, gap=.15): return mix(*[(i * gap, 1 - .07 * i, s.ho(r, .135, f * (1 - .035 * i))) for i in range(n)])
    def rope(s, r, d, a, b): return norm(hollow(slips(r, d, curve(d, (0, a), (1, b)), .6), (240, 430, 900, 1500), .05, .35))
    def sea(s, r, d): return norm(lp(noise(r, d), 1400) * env(d, d * .3, d * .3, 1.4))

    def strike(s, r, v):
        return hall_(mix((0, 1.5, s.knock(r, 235 + 60 * v, .11)), (.012, .6, s.knock(r, 420 + 70 * v, .05)), (0, .5, thump(r, 78, .2, 2.2, .7, 1200)), (.04, .75, s.ho(r, .17, 122 + 16 * v)), (.06, .3, s.rope(r, .24, 40, 22) * env(.24, .02, .06, 1.7))), r, .13)

    def hit(s, r, v):
        return mix((0, 1.2, s.knock(r, 330 + 90 * v, .08)), (0, .35, crack(r, 1700, .03, .3)), (.03, .8, voice(r, .17, curve(.17, (0, 150 + 20 * v), (1, 104)), (('u', 0), ('o', 1)), 1.28, .5, .1, .3, .2, 30, 1.4) * env(.17, .008, .04, 1.8)))

    def cast(s, r):
        L = CAST['pataikos']; stamp = mix((0, 1, s.knock(r, 170, .14)), (.03, .8, s.knock(r, 210, .12)))
        planks = mix(*[(L + .06 + .085 * i, .75 - .07 * i, s.knock(r, 260 + 45 * i, .07)) for i in range(7)])
        return hall_(mix((0, .55, s.rope(r, .5, 16, 52) * np.linspace(.2, 1, n_(.5))), (.10, .8, s.ho(r, .24, 104)), (L, 1.5, stamp), (L, .9, thump(r, 62, .36, 2.4, .8, 1300)), (L, .9, splash(r, .7, 2100, 34)), (0, 1, planks), (L + .22, 1.05, s.laugh(r, 5, 118)), (L + .3, .35, s.sea(r, .8))), r, .22, .36)

    def death(s, r):
        fall = mix((1.0, 1.7, s.knock(r, 160, .20)), (1.03, 1., s.knock(r, 235, .14)), (1.22, .7, s.knock(r, 190, .12)), (1.36, .35, s.knock(r, 215, .09)))
        return hall_(mix((0, .8, crack(r, 900, .06, .8)), (0, .7, s.knock(r, 280, .1)), (.06, .9, voice(r, .8, curve(.8, (0, 150), (.3, 128), (1, 70)), (('o', 0), ('a', .3), ('u', 1)), 1.28, .4, .15, .35, .2, 26, 1.7, .03) * env(.8, .02, .3, 1.4)), (.2, .7, s.rope(r, .8, 14, 60) * np.linspace(.3, 1, n_(.8))), (0, 1, fall), (1.0, .8, thump(r, 58, .4, 2.4, .8, 1100)), (1.3, .35, s.sea(r, .7))), r, .28, .45)


CAST['pataikos'] = .65; EXTRA.append('pataikos')
