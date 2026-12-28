CAST['reem'] = .95; EXTRA.append('reem')


class reem:
    """A wild ox the size of a hill: a bellow that starts in the ground, breath like a bellows in a forge, horn on wood.
    When he will not fit, the ark's timbers groan first; then both forefeet come down, and there is water in it."""

    def bellow(s, r, d, *f0, vowel=(('u', 0), ('o', .3), ('a', .6), ('o', 1)), breath=.22): return mix((0, 1, voice(r, d, curve(d, *f0), vowel, .62, .55, .30, breath, .22, 17, 2.0, .05)), (0, .45, voice(r, d, curve(d, *[(t, f / 2) for t, f in f0]), vowel, .60, .6, .3, .1, .2, 14, 1.4, .05)))
    def blow(s, r, d=.22): return whoosh(r, d, 1500, 420, 700, 1.6, .2) * env(d, .008, .08, 1.6)
    def knock(s, r, f=300): return mix((0, 1, crack(r, 720, .045, .8)), (0, .8, modal(r, 'bone', f, .10, .4)), (.003, .7, modal(r, 'wood', f * .62, .16, .3)), (0, .9, thump(r, 78, .16, 2.0, .6, 700)))
    def splash(s, r, d=.5): return mix((0, .8, whoosh(r, d, 3200, 900, 1700, .8, .15) * env(d, .006, .16, 1.4)), (.03, .5, scatter(r, d, 14, lambda q: whoosh(q, .05, 3800, 1500, 2300, 2., .2), lambda u: (1 - u) ** 1.4)))

    def strike(s, r, v): return hall_(mix((0, .5, s.blow(r, .18)), (.03, 1.0, s.knock(r, 270 + 60 * v)), (.05, .4, whoosh(r, .22, 300, 1100, 480, 1.2, .3))), r, .20)
    def hit(s, r, v): return mix((0, .9, thump(r, 96 + 14 * v, .12, 1.8, .6, 900)), (0, .4, crack(r, 820 + 160 * v, .03, .7)), (.012, .9, s.bellow(r, .24, (0, 150 - 14 * v), (.25, 168 - 14 * v), (1, 104)) * env(.24, .012, .08, 1.5)))

    def cast(s, r):
        L = CAST['reem']
        rise = mix((.02, .7, scatter(r, L * .72, 9, lambda q: modal(q, 'wood', q.uniform(150, 420), .16, .4), lambda u: .4 + .6 * u)), (.05, .6, s.blow(r, .30)), (.42, .7, s.blow(r, .34)), (.1, .4, fit(whoosh(r, L - .1, 180, 900, 900, 1.1, .9), L - .1) * np.linspace(.1, 1, n_(L - .1)) ** 2))
        land = mix((0, 1.5, thump(r, 46, .46, 2.5, .9, 800)), (0, .9, s.knock(r, 210)), (.01, .8, crack(r, 420, .12, .9)), (.03, .8, s.splash(r, .7)), (.04, .5, scatter(r, .5, 9, lambda q: modal(q, 'wood', q.uniform(180, 620), .12, .4), lambda u: (1 - u) ** 1.4)), (.14, 1.25, s.bellow(r, .82, (0, 88), (.18, 128), (.65, 116), (1, 74)) * env(.82, .05, .40, 1.3)))
        return hall_(mix((0, .8, rise), (L, 1.0, land)), r, .34, .5)

    def death(s, r):
        cry = s.bellow(r, 1.1, (0, 150), (.15, 158), (.6, 98), (1, 56)) * env(1.1, .02, .55, 1.5)
        fall = mix(*[(t, g, mix((0, 1, thump(r, 50, .34, 2.3, .8, 900)), (.01, .6, scatter(r, .35, 7, lambda q: modal(q, 'wood', q.uniform(160, 560), .12, .4), lambda u: 1 - u)), (.02, .5, s.splash(r, .4)))) for t, g in ((.95, .8), (1.42, 1.5), (1.60, .5))])
        return hall_(mix((0, 1.0, cry), fall), r, .30, .5)
