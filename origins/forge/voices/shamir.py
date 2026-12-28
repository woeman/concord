CAST['shamir'] = .86; EXTRA.append('shamir')


class shamir:
    """A wet finger on the rim of a glass, and stone giving way. It has no throat: it sings by running along an edge. Every bite is a
    clean crack with a clear note left hanging in it. It dies as the note stops and the stones come down."""

    def sing(s, r, d, *f0, k=.5):      # a rubbed glass: a pure tone, its two bent partners, and the finger dragging
        t = np.linspace(0, d, n_(d)); f = curve(d, *f0); p = 2 * np.pi * np.cumsum(f) * d / n_(d); w = 1 + .22 * np.sin(2 * np.pi * 6.1 * t + r.random() * 6)
        return (np.sin(p) + .42 * np.sin(2.32 * p + .6) + .20 * np.sin(4.25 * p) + .5 * np.sin(p * .5) * .5) * w * k + .10 * hiss(r, d, f * 2.6, .5, .5, 40)
    def chip(s, r, v=0): return mix((0, 1.1, crack(r, 2100 + 260 * v, .05, 1.)), (.004, .9, modal(r, 'stone', 210 - 12 * v, .22, .9)), (.030, .5, crack(r, 1300 + 160 * v, .05, .7)))
    def ring(s, r, f, d=.5): t = np.linspace(0, d, n_(d)); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.32 * t) + .25 * np.sin(2 * np.pi * f * 4.25 * t)) * np.exp(-t * 7 / d * .8) * .5
    def fallen(s, r, n, a, b, f=170): return mix(*[(a + (b - a) * (i / n) ** .8 + .03 * r.random(), .5 + .6 * r.random(), mix((0, 1, modal(r, 'stone', f * (.7 + .8 * r.random()), .22, .8)), (0, .5, thump(r, 90 + 40 * r.random(), .12, 1.8, .5, 1400)))) for i in range(n)])

    def strike(s, r, v):
        return hall_(mix((0, .45, s.sing(r, .20, (0, 420 + 40 * v), (1, 980 + 90 * v)) * np.linspace(.05, 1, n_(.20)) ** 1.5), (.18, 1.5, s.chip(r, v)), (.18, .8, thump(r, 118 - 6 * v, .14, 1.8, .5, 1300)), (.185, .55, s.ring(r, 1240 + 150 * v, .45))), r, .16)

    def hit(s, r, v):
        return mix((0, .9, thump(r, 150 - 16 * v, .10, 1.6, .5, 1700)), (0, 1.0, s.chip(r, v)), (.01, .8, s.ring(r, 890 - 130 * v, .36)), (.02, .45, s.sing(r, .22, (0, 760 - 90 * v), (1, 480)) * env(.22, .01, .04, 1.7)))

    def cast(s, r):
        L = CAST['shamir']; up = np.linspace(.06, 1, n_(L)) ** 1.7
        return hall_(mix((0, .55, s.sing(r, L, (0, 310), (.6, 470), (1, 1180)) * up), (0, .4, s.sing(r, L, (0, 207), (.6, 313), (1, 790)) * up), (L, 3.0, s.chip(r, 0)), (L, 1.6, thump(r, 74, .34, 2.3, .7, 1300)), (L + .01, .8, s.sing(r, .34, (0, 1900), (1, 640)) * env(.34, .005, .05, 1.6)), (L + .02, .9, s.ring(r, 1320, 1.0)), (L, .9, s.fallen(r, 9, .08, .62, 190))), r, .24, .5)

    def death(s, r):
        note = s.sing(r, 1.0, (0, 860), (.25, 930), (.7, 520), (1, 190)) * env(1.0, .02, .4, 1.3)
        return hall_(mix((0, .8, s.chip(r, 2)), (0, .75, note), (0, 1.5, s.fallen(r, 16, .55, 1.45, 150)), (1.16, 1.5, thump(r, 58, .4, 2.4, .9, 900)), (1.35, .30, s.ring(r, 610, .7))), r, .28, .5)
