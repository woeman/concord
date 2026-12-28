CAST['shihan'] = .78; EXTRA.append('shihan')


class shihan:
    """He is carved, and he does not speak. Everything heard is stone and spear: grit turning under a heavy foot, a shaft leaving the hand,
    a chisel's ring where it lands. When he falls the slab comes down after him, and then there is only dust."""

    def grit(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .6), 3400) + .02 * pink(r, d), (420, 760, 1500), .03, .3)
    def block(s, r, f=150, ring=.12): return mix((0, 1, modal(r, 'stone', f, ring, .6)), (0, .5, modal(r, 'stone', f * 1.52, ring * .7, .4)), (0, .6, thump(r, f * .5, ring * 1.5, 2., .6, 1000)))
    def chisel(s, r, f=1900, ring=.09): return mix((0, 1, modal(r, 'stone', f, ring, .5)), (0, .35, modal(r, 'coin', f * 1.4, ring * 1.6, .1)), (0, .5, crack(r, f * 1.1, .02, .5)))
    def flight(s, r, d, a, b): return norm(bp(noise(r, d), a, b) * swell(d, .35, 1.4, 2.))
    def crumbs(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(900), np.log(3000))), q.uniform(.015, .045), .4), lambda u: (1 - u) ** 1.3))

    def strike(s, r, v):
        return hall_(mix((0, .7, s.grit(r, .16, 40, 130) * np.linspace(.2, 1, n_(.16))), (.05, .5, s.flight(r, .14, 700, 3200)), (.15, 1.5, s.chisel(r, 1750 + 260 * v)), (.15, 1., s.block(r, 205 - 20 * v, .09)), (.19, .55, s.crumbs(r, .32, 14))), r, .16)

    def hit(s, r, v):
        return mix((0, 1.2, s.chisel(r, 1350 + 230 * v, .06)), (0, .9, s.block(r, 235 - 30 * v, .07)), (.03, .6, s.crumbs(r, .24, 11)), (.02, .35, s.grit(r, .2, 90, 30) * env(.2, .01)))

    def cast(s, r):
        L = CAST['shihan']; up = np.linspace(.05, 1, n_(L - .14)) ** 1.6
        ring = mix((0, 1., modal(r, 'bronze', 392, .9, .2)), (0, .5, modal(r, 'bronze', 587, .7, .1)), (0, .35, modal(r, 'coin', 1568, .5, 0)))
        rise = mix(*[(L + .42 + t, g, s.block(r, f, .08)) for t, g, f in ((0, .5, 240), (.13, .45, 262), (.26, .5, 290), (.40, .75, 170))])
        return hall_(mix((0, .8, s.grit(r, L - .14, 14, 120) * up), (0, .6, s.block(r, 120, .16)), (L - .16, 1.1, s.flight(r, .20, 420, 2600)), (L, 2.1, s.chisel(r, 1500, .12)), (L, 1.5, s.block(r, 112, .2)), (L, .55, ring), (L + .04, .6, s.crumbs(r, .7, 26)), (L + .34, .45, s.grit(r, .62, 80, 30) * swell(.62, .3, 1, 1.4)), (0, 1., rise)), r, .3, .5)

    def death(s, r):
        fall = mix(*[(t, g, s.block(r, f, .16)) for t, g, f in ((.30, .6, 230), (.66, .8, 170), (1.18, 1.7, 98), (1.30, .9, 145), (1.52, .5, 220))])
        return hall_(mix((0, 1.1, crack(r, 900, .06, .9)), (0, .9, s.chisel(r, 1100, .1)), (.1, .6, s.grit(r, 1.0, 30, 110) * swell(1.0, .7, 1, 1.2)), (0, 1., fall), (1.18, .8, thump(r, 44, .55, 2.6, .8, 900)), (1.2, .7, s.crumbs(r, .8, 44)), (1.2, .3, norm(lp(pink(r, .8), 1400)) * env(.8, .02, .3, 1.5))), r, .3, .6)
