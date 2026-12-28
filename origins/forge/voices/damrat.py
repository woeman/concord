CAST['damrat'] = .95; EXTRA.append('damrat')


class damrat:
    """A big rat: teeth on stone, quick and dry; a squeal with a rasp in it; claws.
    Its spell is a gnawing that gets faster, then a wall going, then all the water that was behind it."""

    def squeal(s, r, d, *f0): return fit(mix((0, 1, voice(r, d, curve(d, *f0), (('e', 0), ('i', .4), ('e', 1)), .62, .50, .62, .30, .22, 31, 3.0, .09)), (0, .35, voice(r, d, curve(d, *[(t, f * .5) for t, f in f0]), (('e', 0), ('i', .4), ('e', 1)), .6, .5, .5, .3, .2, 27, 2.4, .08))), d)
    def tooth(s, r, f=1.): return mix((0, 1, modal(r, 'stone', r.uniform(900, 1500) * f, .035, .5)), (.001, .7, whoosh(r, .05, 3800, 2200, 2600, .9, .1) * env(.05, .001, .015, 1.4)))
    def gnaw(s, r, d, n, lift=lambda u: 1): return mix(*[(d * (1 - (1 - i / n) ** 1.35) * .96, lift(i / n) * (1 if i % 2 else .7), s.tooth(r, 1 + .12 * (i % 2))) for i in range(n)])
    def claw(s, r, d=.2): return whoosh(r, d, 2600, 1200, 1800, .8, .1) * env(d, .004, .07, 1.5)
    def rubble(s, r, d, n): return scatter(r, d, n, lambda q: mix((0, 1, thump(q, q.uniform(90, 170), .10, 1.8, .7, 1400)), (0, .5, modal(q, 'stone', q.uniform(300, 700), .06, .4))), lambda u: (1 - u) ** 1.2)

    def strike(s, r, v): return hall_(mix((0, .55, s.claw(r)), (.03, 1.0, thump(r, 118, .10, 1.9, .7, 1500)), (.03, .9, s.tooth(r)), (.05, .55, s.squeal(r, .17, (0, 620 + 60 * v), (.4, 760), (1, 480)) * env(.17, .008, .07, 1.5)), (.12, .5, s.gnaw(r, .14, 3))), r, .16)
    def hit(s, r, v): return mix((0, .85, thump(r, 126 + 16 * v, .10, 1.8, .6, 1000)), (.01, .9, s.squeal(r, .22, (0, 880 - 70 * v), (.25, 1080 - 70 * v), (1, 560)) * env(.22, .006, .08, 1.5)))

    def cast(s, r):
        L = CAST['damrat']
        rise = mix((.02, .8, s.gnaw(r, L - .10, 17, lambda u: .35 + .65 * u)), (.10, .35, s.squeal(r, .5, (0, 420), (.6, 640), (1, 720)) * env(.5, .06, .25, 1.3)), (.30, .30, whoosh(r, L - .32, 200, 700, 420, 1.1, .5) * env(L - .32, .4, .15, 1.3)))
        burst = mix((0, 1.5, thump(r, 54, .34, 2.4, .8, 900)), (.0, .9, s.tooth(r, .6)), (.02, 1.0, s.rubble(r, .75, 15)), (.03, 1.1, whoosh(r, 1.1, 260, 1500, 760, .6, .3) * env(1.1, .03, .5, 1.2)), (.06, .5, whoosh(r, .9, 1500, 4200, 2600, .6, .4) * env(.9, .04, .38, 1.3)))
        return hall_(mix((0, .8, rise), (L, 1.0, burst)), r, .30, .5)

    def death(s, r):
        cry = s.squeal(r, .85, (0, 940), (.12, 1120), (.5, 620), (1, 300)) * env(.85, .008, .4, 1.5)
        return hall_(mix((0, 1.0, cry), (.50, .5, s.claw(r, .25)), (1.05, 1.3, thump(r, 66, .24, 2.1, .7, 700)), (1.07, .6, s.rubble(r, .4, 5)), (1.2, .4, s.squeal(r, .3, (0, 420), (1, 250)) * env(.3, .04, .12, 1.5))), r, .26, .4)
