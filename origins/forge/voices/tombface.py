class tombface:
    """The face over the door. It is a cliff with a mouth: stone rubs on stone, a very low voice comes up a long passage, and two snakes speak
    where it will not. It never hurries. At the end the door shuts, and the passage behind it goes on ringing."""

    def grind(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .7), 2300) + .03 * pink(r, d), (120, 210, 430, 800), .05, .3)
    def slab(s, r, f=130, ring=.16): return mix((0, 1, modal(r, 'stone', f, ring, .6)), (0, .5, modal(r, 'stone', f * 1.51, ring * .7, .4)), (0, .8, thump(r, f * .42, ring * 2, 2.4, .7, 1000)))
    def deep(s, r, d, *f0, vowel=(('u', 0), ('o', .5), ('u', 1))): return voice(r, d, curve(d, *f0), vowel, 1.75, .45, .4, .4, .4, 15, 1.9, .02)
    def snake(s, r, d, f=3400): return hiss(r, d, curve(d, (0, f * .8), (.3, f * 1.15), (1, f * .7)), 1.2, .4, 41)
    def grit(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(800), np.log(2600))), q.uniform(.02, .05), .4), lambda u: (1 - u) ** 1.3))

    def strike(s, r, v):
        return hall_(mix((0, 1.6, s.slab(r, 118 + 24 * v, .17)), (0, .5, crack(r, 1200, .04, .5)), (.02, .6, s.grind(r, .32, 50, 20) * env(.32, .01, .07, 1.7)), (.0, .6, s.snake(r, .3, 3300 + 500 * v) * env(.3, .01, .08, 1.6)), (.04, .5, s.grit(r, .34, 11))), r, .24, .4)

    def hit(s, r, v):
        return mix((0, 1.3, s.slab(r, 210 + 50 * v, .10)), (0, .5, crack(r, 1400, .03, .4)), (.02, .6, s.grit(r, .28, 9)), (.03, .5, s.snake(r, .22, 4200 - 500 * v) * env(.22, .01, .05, 1.8)))

    def cast(s, r):
        L = CAST['tombface']; up = np.linspace(.1, 1, n_(L)) ** 1.3
        return hall_(mix((0, .9, s.grind(r, L, 14, 48) * up), (0, .9, s.deep(r, L + .2, (0, 52), (.6, 60), (1, 46)) * env(L + .2, .1, L * .7, 1.3)), (L, 1.6, s.slab(r, 92, .26)), (L, 1., thump(r, 44, .55, 2.6, .8, 1000)), (L + .05, .9, s.deep(r, .95, (0, 74), (.3, 66), (1, 41), vowel=(('o', 0), ('a', .25), ('u', 1))) * env(.95, .03, .3, 1.4)), (L + .1, .5, s.snake(r, .7) * env(.7, .05, .2, 1.5)), (L + .05, .6, s.grit(r, .8, 24))), r, .34, .7)

    def death(s, r):
        return hall_(mix((0, .9, crack(r, 700, .07, .9)), (0, .9, s.deep(r, .9, (0, 70), (.3, 60), (1, 33)) * env(.9, .02, .35, 1.4)), (.15, .9, s.grind(r, .8, 60, 14)), (.1, .4, s.snake(r, .6, 3000) * env(.6, .02, .2, 1.6)), (.95, 1.8, s.slab(r, 80, .32)), (.95, 1., thump(r, 40, .6, 2.7, .8, 900)), (1.0, .6, s.grit(r, .8, 22)), (1.25, .6, s.slab(r, 124, .14))), r, .42, .9)


CAST['tombface'] = .65; EXTRA.append('tombface')
