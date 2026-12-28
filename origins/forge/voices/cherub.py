CAST['cherub'] = .90; EXTRA.append('cherub')


class cherub:
    """Carved, and patient. The sound is ivory and stone, great stiff wings, and a low chord hummed by two voices that never need to
    breathe. A blow is one beat of a wing and a small bell of gold. When they fall it is furniture and stone, and the hum stops halfway."""

    def beat(s, r, d=.30, f=230, k=.7): return mix((0, 1, flap(r, d, f, k)), (.01, .45, norm(scatter(r, d, 9, lambda q: modal(q, 'bone', q.uniform(520, 1200), q.uniform(.02, .05), .3), lambda u: (1 - u) ** 1.2))))
    def bell(s, r, f=784, ring=.35): return mix((0, 1, modal(r, 'bronze', f, ring, .1)), (.004, .4, modal(r, 'coin', f * 2.01, ring * .5, 0)))
    def tap(s, r, f=310, ring=.08): return mix((0, 1, modal(r, 'stone', f, ring, .5)), (0, .5, modal(r, 'bone', f * 2.1, ring * .6, .3)), (0, .5, thump(r, f * .36, ring * 1.6, 2., .6, 1000)))
    def hum(s, r, d, *f): return choir(r, d, f, 'o', .92, .2)

    def strike(s, r, v):
        return hall_(mix((0, 1.1, s.beat(r, .28, 210 + 40 * v)), (.03, .5, norm(bp(noise(r, .2), 500, 2600) * swell(.2, .3, 1.3, 2.))), (.05, 1.2, crack(r, 1150 + 200 * v, .04, .7)), (.05, .6, s.tap(r, 290 - 40 * v)), (.055, .55, s.bell(r, 784 + 196 * v, .26))), r, .2)

    def hit(s, r, v):
        return mix((0, 1.2, s.tap(r, 420 - 90 * v, .07)), (0, .6, crack(r, 1300 + 200 * v, .035, .6)), (.02, .5, norm(scatter(r, .24, 9, lambda q: modal(q, 'stone', q.uniform(900, 2400), q.uniform(.015, .04), .4), lambda u: (1 - u) ** 1.4))), (.01, .3, s.bell(r, 660 - 90 * v, .14)))

    def cast(s, r):
        L = CAST['cherub']; up = np.linspace(.05, 1, n_(L)) ** 1.5
        rise = s.hum(r, L, 131, 196, 262) * up; open_ = s.hum(r, .95, 196, 262, 330, 392) * env(.95, .03, .5, 1.3)
        ring = mix((0, 1, s.bell(r, 523, .9)), (.10, .7, s.bell(r, 659, .8)), (.20, .6, s.bell(r, 784, .8)))
        fold = mix((L + .10, .8, s.beat(r, .32, 190, .8)), (L + .34, .7, s.beat(r, .26, 250, .6)), (L + .44, .8, s.tap(r, 230, .12)))
        return hall_(mix((0, .75, rise), (.08, .6, s.beat(r, .34, 170, .9)), (.46, .8, s.beat(r, .36, 190, .9)), (L, 1.4, crack(r, 900, .05, .8)), (L, 1., thump(r, 84, .32, 2.3, .8, 1200)), (L, .8, open_), (L, .7, ring), (0, 1., fold)), r, .34, .6)

    def death(s, r):
        last = s.hum(r, 1.0, 131, 196, 233) * env(1.0, .03, .25, 1.4)
        fall = mix(*[(t, g, s.tap(r, f, .15)) for t, g, f in ((.34, .6, 300), (.72, .8, 230), (1.36, 1.7, 118), (1.45, .9, 190), (1.62, .5, 270))])
        return hall_(mix((0, 1., crack(r, 1000, .05, .9)), (0, .7, last), (.12, .7, s.beat(r, .34, 170, .9)), (.62, .8, s.beat(r, .4, 150, 1.)), (0, 1., fall), (1.36, .8, thump(r, 50, .5, 2.5, .8, 900)), (1.38, .6, norm(scatter(r, .7, 34, lambda q: modal(q, 'stone', q.uniform(800, 2600), q.uniform(.02, .05), .4), lambda u: (1 - u) ** 1.3))), (1.72, .4, s.bell(r, 392, .5))), r, .3, .6)
