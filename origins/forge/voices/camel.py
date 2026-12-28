CAST['camel'] = .95; EXTRA.append('camel')


class camel:
    """A camel that complains: a wet groan rolled at the back of a long throat, bells on a strap, soft feet on sand.
    When it smells water the bells hurry; then a foot comes down, and there is a spring under it."""

    def groan(s, r, d, *f0, vowel=(('o', 0), ('a', .35), ('o', .7), ('u', 1)), wet=.4): return fit(mix((0, 1, voice(r, d, curve(d, *f0), vowel, .72, .60, .42, .20, .30, 24, 2.6, .07)), (0, .42, voice(r, d, curve(d, *[(t, f / 2) for t, f in f0]), vowel, .66, .6, .35, .1, .2, 19, 2.0, .06)), (0, wet, scatter(r, d, int(26 * d) + 3, lambda q: modal(q, 'wood', q.uniform(260, 520), .035, .3), lambda u: .5 + .5 * np.sin(u * 3.1)))), d)
    def bell(s, r, f): return mix((0, 1, modal(r, 'bronze', f, .55, .22)), (.004, .35, modal(r, 'bronze', f * 2.41, .22, .3)))
    def jingle(s, r, d, n, lift=lambda u: 1): return scatter(r, d, n, lambda q: s.bell(q, q.choice([620, 760, 930, 1120])), lift)
    def foot(s, r, g=1.): return mix((0, 1.2 * g, thump(r, 64, .20, 2.2, .7, 600)), (.004, .7, whoosh(r, .26, 2400, 700, 1300, .8, .1) * env(.26, .004, .10, 1.5)))
    def sand(s, r, d=.45): return whoosh(r, d, 900, 2600, 1700, .7, .35) * env(d, .06, .22, 1.3)

    def strike(s, r, v): return hall_(mix((.02, 1.0, s.foot(r)), (.04, .30, s.jingle(r, .2, 3)), (.05, .75, s.sand(r, .36))), r, .20)
    def hit(s, r, v): return mix((0, .9, thump(r, 104 + 14 * v, .11, 1.8, .6, 900)), (.012, .9, s.groan(r, .26, (0, 188 - 18 * v), (.3, 224 - 18 * v), (1, 132)) * env(.26, .012, .09, 1.5)))

    def cast(s, r):
        L = CAST['camel']
        rise = mix((.02, .55, s.groan(r, .42, (0, 128), (.4, 170), (1, 150)) * env(.42, .04, .2, 1.4)), (.08, .50, s.jingle(r, L - .12, 11, lambda u: .25 + .75 * u)), (.50, .5, whoosh(r, .3, 900, 2400, 1600, 1.4, .3) * env(.3, .05, .12, 1.4)))
        drip = lambda q: modal(q, 'glass', q.uniform(520, 1500), .07, .15)
        land = mix((0, 1.4, s.foot(r, 1.3)), (.03, .9, whoosh(r, .9, 500, 3000, 1500, .7, .3) * env(.9, .03, .45, 1.3)), (.06, .60, scatter(r, .9, 26, drip, lambda u: (1 - u) ** .8)), (.05, .45, s.jingle(r, .7, 8, lambda u: 1 - .6 * u)), (.20, 1.05, s.groan(r, .72, (0, 150), (.2, 214), (.6, 196), (1, 118)) * env(.72, .05, .36, 1.3)))
        return hall_(mix((0, .8, rise), (L, 1.0, land)), r, .34, .5)

    def death(s, r):
        cry = s.groan(r, 1.0, (0, 206), (.15, 190), (.6, 128), (1, 74)) * env(1.0, .02, .5, 1.5)
        fall = mix(*[(t, g, mix((0, 1, s.foot(r)), (.01, .35, s.jingle(r, .3, 4, lambda u: 1 - u)), (.02, .6, s.sand(r, .4)))) for t, g in ((.60, .7), (1.28, 1.3), (1.80, .5))])
        return hall_(mix((0, 1.0, cry), fall), r, .30, .5)
