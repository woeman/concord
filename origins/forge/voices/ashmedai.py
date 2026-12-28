CAST['ashmedai'] = .70; EXTRA.append('ashmedai')


class ashmedai:
    """A guest with beautiful manners. A warm man's voice, close to the ear, that is always about to laugh. Heavy silk, a gold cuff, and under it all
    the dry rush of wings much too large for the room. When he dies the laugh stops first, then the silk comes down."""

    def silk(s, r, d, a=700, b=2600): return norm(bp(noise(r, d), a, b)) * (.45 + .55 * np.abs(np.sin(np.linspace(0, d * 21, n_(d)) + 1.2 * np.sin(np.linspace(0, d * 9, n_(d))))))
    def wing(s, r, d=.34): return norm(bp(noise(r, d), 90, 900)) * env(d, .05, .10, 1.7)
    def say(s, r, d, *f0, vowel=(('m', 0), ('a', .3), ('o', .7), ('m', 1))): return voice(r, d, curve(d, *f0), vowel, 1.12, .16, .02, .12, .05, 12, 1.0, .02)
    def laugh(s, r, n, f=150, gap=.13): return mix(*[(i * gap, 1 - .10 * i, s.say(r, .12, (0, f * (1.16 - .05 * i)), (1, f * (.92 - .05 * i)), vowel=(('a', 0), ('o', 1))) * env(.12, .012, .03, 1.8)) for i in range(n)])
    def cuff(s, r, f): return mix((0, 1, modal(r, 'coin', f, .14)), (.05, .5, modal(r, 'coin', f * 1.12, .10)))

    def strike(s, r, v):
        return hall_(mix((0, 1.1, s.wing(r, .22)), (0, .9, crack(r, 1700 + 250 * v, .035, .8)), (0, .8, thump(r, 128 - 14 * v, .14, 1.9, .6, 1500)), (.0, .7, s.silk(r, .26) * env(.26, .01, .05, 1.7)), (.03, .35, s.cuff(r, 1180 + 170 * v)), (.05, .55, s.say(r, .20, (0, 178 + 26 * v), (1, 134)) * env(.20, .015, .04, 1.8))), r, .20, .4)

    def hit(s, r, v):
        return mix((0, .9, thump(r, 142, .11, 1.8, .6, 1500)), (0, .6, crack(r, 1100 + 150 * v, .03, .8)), (.01, .6, s.silk(r, .20) * env(.20, .01, .04, 1.8)), (.02, .9, s.say(r, .22, (0, 214 - 24 * v), (1, 150), vowel=(('a', 0), ('u', 1))) * env(.22, .01, .03, 1.8)))

    def cast(s, r):
        L = CAST['ashmedai']; up = np.linspace(.08, 1, n_(L)) ** 1.4
        return hall_(mix((0, .7, s.silk(r, L, 500, 2100) * up), (.04, .9, s.say(r, .52, (0, 116), (.5, 150), (1, 132)) * env(.52, .05, .25, 1.3)), (0, .5, choir(r, L, (147, 208, 294), 'u', 1., .2) * up), (L, 1.3, crack(r, 1300, .05, .9)), (L, 1.0, thump(r, 82, .26, 2.1, .7, 1200)), (L + .02, .5, s.cuff(r, 940)),
                         (L + .47, 1.5, s.wing(r, .46)), (L + .47, .6, s.silk(r, .34) * env(.34, .02, .1, 1.6)), (L + .60, .8, s.laugh(r, 4, 158)), (L + .90, .7, modal(r, 'glass', 1320, .5)), (L + .92, .4, choir(r, .5, (294, 415), 'a', .9, .2) * env(.5, .01, .2, 1.4))), r, .32, .6)

    def death(s, r):
        fall = norm(scatter(r, .8, 16, lambda q: modal(q, 'glass' if q.random() < .4 else 'bone', q.uniform(420, 1500), q.uniform(.04, .10), .6), lambda u: 1 - .6 * u))
        return hall_(mix((0, .9, crack(r, 900, .05, .9)), (0, 1.0, s.say(r, .85, (0, 206), (.3, 168), (1, 88), vowel=(('a', 0), ('o', .5), ('u', 1))) * env(.85, .02, .35, 1.4)), (.30, .6, s.silk(r, .9, 400, 1900) * swell(.9, .5, 1, 1.5)), (.85, .8, fall), (1.38, 1.5, thump(r, 60, .4, 2.4, .8, 1000)), (1.38, 1.1, s.silk(r, .5, 260, 1500) * env(.5, .01, .16, 1.5)), (1.40, 1.0, s.wing(r, .5)), (1.62, .35, s.laugh(r, 1, 120))), r, .36, .6)
