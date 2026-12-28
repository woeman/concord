class kulullu:
    """A river with a man's chest behind it. A deep, unhurried voice heard through water; big wet slaps of a tail; a clay jar that knocks
    and glugs. His spell is the only thing here that sounds kind: a jar filling, one held note, then a river let go. He dies as the jar empties."""

    def run(s, r, d, a=1., b=1.):
        n = n_(d); return mix((0, .35, bp(noise(r, d), 350, 1900)), (0, .9, scatter(r, d, int(d * 30), lambda q: bubble(q, q.uniform(260, 1100), .07))))[:n] * np.linspace(a, b, n)
    def hum(s, r, d, *f, vowel=(('u', 0), ('o', .4), ('u', 1)), breath=.2, rough=.25): return voice(r, d, curve(d, *f), vowel, 1.32, rough, .35, breath, .12, 24, 1.3, .015)
    def clay(s, r, f=340, k=.10): return norm(mix((0, 1, modal(r, 'bone', f, k, .3)), (.004, .6, modal(r, 'stone', f * 1.7, k * .5, .3))))
    def glug(s, r, n, f, gap): return mix(*[(i * gap * (1 + .1 * i), 1. - .08 * i, bubble(r, f * (1 + .10 * i), .11)) for i in range(n)])

    def strike(s, r, v):
        return hall_(mix((0, .7, whoosh(r, .16, 260, 1300, 600, 1.4, .7)), (.02, .7, s.glug(r, 2, 330 + 60 * v, .06)), (.09, 1.3, slap(r, .12, 430 + 90 * v, .7)), (.09, .9, thump(r, 82, .2, 2., .5, 900)), (.10, 1.1, splash(r, .36, 1800, 24)), (.05, .55, norm(s.hum(r, .28, (0, 92 + 10 * v), (.3, 118 + 12 * v), (1, 80)) * env(.28, .02, .08, 1.6)))), r, .16)

    def hit(s, r, v):
        return mix((0, 1., slap(r, .09, 520 + 70 * v, .5)), (0, .7, thump(r, 100, .12, 1.8, .5, 1000)), (.004, .6, s.clay(r, 380 + 40 * v, .07)), (.015, .85, norm(s.hum(r, .22, (0, 150 - 12 * v), (.2, 172 - 12 * v), (1, 104), vowel=(('o', 0), ('u', 1)), rough=.4) * env(.22, .008, .05, 1.8))), (.03, .5, splash(r, .22, 1700, 9)))

    def cast(s, r):
        L = CAST['kulullu']; fill = s.glug(r, 6, 240, (L - .25) / 9)
        note = lambda f, d: s.hum(r, d, (0, f * .97), (.15, f), (.8, f), (1, f * .98), vowel=(('u', 0), ('o', .3), ('a', .6), ('u', 1)), breath=.25, rough=.08)
        return hall_(mix((0, .9, norm(fill)), (0, .6, norm(s.run(r, L, .05, .9))), (.10, 1., norm(note(98, L + .75) * env(L + .75, .3, .7, 1.4))), (.30, .55, norm(note(147, L + .55) * env(L + .55, .35, .5, 1.4))), (L - .02, 1., whoosh(r, .5, 240, 1500, 500, 1.4, .4)), (L, .8, thump(r, 66, .32, 2., .5, 900)), (L, 1.3, splash(r, .8, 2100, 40)), (L + .05, .95, norm(s.run(r, 1.1, 1., .03))), (L + .12, .30, shimmer(r, .9, (588, 882, 1176), .5, 12))), r, .3, .5)

    def death(s, r):
        out = norm(s.hum(r, 1.05, (0, 128), (.15, 150), (.5, 104), (1, 58), vowel=(('a', 0), ('o', .4), ('u', 1)), rough=.4, breath=.35) * env(1.05, .03, .4, 1.4))
        return hall_(mix((0, 1., out), (.60, .9, s.clay(r, 300, .14)), (.78, .7, s.clay(r, 350, .10)), (.95, 1.1, thump(r, 60, .36, 2.2, .7, 800)), (.97, .8, slap(r, .14, 340, .6)), (.90, 1., splash(r, .6, 1500, 26)), (1.05, .8, norm(s.run(r, .95, 1., .0))), (1.45, .7, s.glug(r, 4, 300, .13))), r, .32, .5)


CAST['kulullu'] = 1.03; EXTRA.append('kulullu')
