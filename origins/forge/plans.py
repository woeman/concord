# Body plans for Concord's champions. rig.mjs adds this file to the end of Agora's rig_plans_special.py, so it shares every name there.
#   "queen"   a woman above and a serpent below, resting on a closed coil: Shahmaran. The coil was sculpted as one ring, so it is never
#             unrolled: it breathes, ripples and glides, and everything above it moves.
if PLAN == 'queen':
    COIL = []
    _c = V(*SET['coil']['centre'])
    for i_, a_ in enumerate(SET['coil']['at']):      # one bone a stretch of the ring, turning about the middle of it
        COIL.append(bone(f'coil_{i_ + 1:02d}', 'root', _c, _c + V(math.cos(math.radians(a_)), math.sin(math.radians(a_)), 0) * SET['coil']['radius']))

def queen_plan():
    global solve, LIMB, LIMB_ROOT
    solve, LIMB, LIMB_ROOT = special_solve, {}, {}
    TAILB, HAIR = CHAINS['tail'][0], CHAINS['hair'][0]
    COLUMN, TORSO = SPINE[1:4], SPINE[4:]            # the serpent part that stands, and the woman's waist and chest
    N = len(COIL)
    class Queen:
        def base(s, t, turns=1, ripple=1., tail=1., hair=1., snakes=1.):
            p = SPose()
            for i, b in enumerate(COIL): p.extra[b] = (.016 * ripple * max(0, math.sin(TAU * (turns * t - i / N))), .020 * ripple * math.sin(TAU * (turns * t - i / N) + 1), 0)
            for i, b in enumerate(TAILB): k = (i + 1) / len(TAILB); p.extra[b] = (.05 * tail * k * math.sin(TAU * turns * t - .7 * i + .8), .15 * tail * k * math.sin(TAU * turns * t - .7 * i), 0)
            for i, b in enumerate(HAIR): k = i / len(HAIR); p.extra[b] = (.035 * hair * k * math.sin(TAU * turns * t - .8 * i), 0, .045 * hair * k * math.sin(TAU * turns * t - .8 * i + .9))
            s.snakes(p, t, 0, snakes, max(1, round(turns * 2))); return p
        def bend(s, p, bones, up=0., side=0., lean=0.):
            for b in bones: p.extra[b] = add(p.extra.get(b, (0, 0, 0)), mul((up, side, lean), 1 / len(bones)))
            return p
        def body(s, p, up=0., side=0., lean=0.): return s.bend(p, COLUMN, up, side, lean)
        def chest(s, p, up=0., side=0., lean=0.): return s.bend(p, TORSO, up, side, lean)
        def skull(s, p, up=0., side=0., lean=0.): s.bend(p, NECK, up * .4, side * .4, lean * .4); return s.bend(p, ['head'], up * .6, side * .6, lean * .6)
        def arm(s, p, side, lift=0., fwd=0., elbow=0., inward=0., wrist=0., roll_=0.):      # lift raises it out to the side, fwd swings it to the front; the elbow folds up and in
            m = 1 if side == 'L' else -1; a, b, c = ARMS['arm_' + side]
            p.extra[a] = add(p.extra.get(a, (0, 0, 0)), (roll_, -m * fwd, -m * lift)); p.extra[b] = add(p.extra.get(b, (0, 0, 0)), (0, -m * inward, -m * elbow)); p.extra[c] = add(p.extra.get(c, (0, 0, 0)), (0, 0, -m * wrist)); return p
        def arms(s, p, *a, **k): s.arm(p, 'L', *a, **k); return s.arm(p, 'R', *a, **k)
        def snakes(s, p, t, strike=0., sway=1., n=2, wide=0.):       # the two on her shoulders sway out of step; strike throws them forward
            for side, m, off in (('L', 1, 0.), ('R', -1, .37)):
                B_ = CHAINS['snake_' + side][0]
                for i, b in enumerate(B_): k = (i + 1) / len(B_); p.extra[b] = add(p.extra.get(b, (0, 0, 0)), (-.55 * strike * (.4 + k) + .04 * sway * math.sin(TAU * (n * t + off) - .9 * i), m * (-.35 * strike * k - .20 * wide * k) + .13 * sway * k * math.sin(TAU * (n * t + off) - .8 * i), -m * .15 * wide * (1 - k) + .06 * sway * math.sin(TAU * (t + off) - .6 * i)))
            return p
        def idle(s, t):       # weight passes slowly from one side of the coil to the other; the head answers it late
            w = TAU * t; p = s.base(t, 1); br = math.sin(2 * w); p.move = (0, .006 * S_ * math.sin(w), 0)
            for i, b in enumerate(COLUMN): p.extra[b] = (.014 * math.sin(2 * w - .5 * i), .022 * math.sin(w - .5 * i), .026 * math.sin(w - .7 * i))
            s.chest(p, .022 * br, -.03 * math.sin(w - 1.4), -.05 * math.sin(w - 1.6)); s.skull(p, .03 * math.sin(2 * w - 1.6), .10 * math.sin(w - 2.2), .02 * math.sin(w - 1.2))
            s.arm(p, 'L', .05 * math.sin(2 * w - .6), .05 * math.sin(w), .06 * math.sin(2 * w - 1.3), 0, .10 * math.sin(2 * w - 2.)); return s.arm(p, 'R', .05 * math.sin(2 * w - .9), .05 * math.sin(w + 1), .06 * math.sin(2 * w - 1.7), 0, .10 * math.sin(2 * w - 2.5))
        def walk(s, t):       # leaning into it, the standing part weaving, a ripple running round the coil
            w = TAU * t; p = s.base(t, 1, 2.6, 1.7, 1.6, 1.); p.move = (.012 * S_ * math.sin(2 * w), .022 * S_ * math.sin(w), 0); p.body = (0, .10 * math.cos(w), 0)
            for i, b in enumerate(COLUMN): p.extra[b] = (-.085, .07 * math.sin(w - .8 * i), .13 * math.sin(w - .8 * i))
            s.chest(p, .06, -.14 * math.cos(w - .5), -.24 * math.sin(w - 1.5)); s.skull(p, .12, -.02 * math.cos(w), .04 * math.sin(w - 1.8))
            for i, b in enumerate(HAIR): p.extra[b] = add(p.extra[b], (-.07, 0, 0))
            s.arm(p, 'L', -.28 + .06 * math.sin(w), -.25 + .12 * math.sin(w), -.10, 0, .12 * math.sin(w - 1)); return s.arm(p, 'R', -.28 - .06 * math.sin(w), -.25 - .12 * math.sin(w), -.10, 0, -.12 * math.sin(w - 1))
        def watch(s, t):
            y = keys(t, (0, 0), (.18, 1), (.4, 1), (.6, -1), (.82, -1), (1, 0)); p = s.base(t, 1); s.body(p, 0, .10 * y, -.05 * y); s.chest(p, .02, .22 * y, 0); s.skull(p, .03 * abs(y), .42 * y, -.05 * y); return s.arms(p, -.10 * abs(y), .06)
        def taunt(s, t):      # rises, arms wide, and the snakes flare with her
            c = bump(t, 0, .3); r = keys(t, (0, 0), (.16, 0), (.40, 1), (.76, 1), (1, 0)); sh = math.sin(TAU * 5 * t) * r; p = s.base(t, 2, 1.6, 1.8, 1.4, .6 + r); p.move = (-.02 * S_ * c, 0, 0)
            s.body(p, -.14 * c + .13 * r, 0, .03 * sh); s.chest(p, -.12 * c + .12 * r, 0, 0); s.skull(p, -.14 * c + .06 * r, .03 * sh, 0); s.snakes(p, t, -.35 * r, 0, 1, r); return s.arms(p, -.20 * c + .50 * r, .10 * c - .10 * r, .10 * c + .25 * r, 0, .10 * r + .04 * sh)
        def display(s, t):    # one hand lifted high, a snake rising with it, her eyes on both
            r = keys(t, (0, 0), (.28, 1), (.70, 1), (1, 0)); w = math.sin(TAU * 2 * t) * r; p = s.base(t, 2); s.body(p, .06 * r, .03 * w, -.05 * r); s.chest(p, .06 * r, .16 * r, -.06 * r + .02 * w); s.skull(p, .10 * r, .22 * r, 0)
            s.arm(p, 'L', .95 * r, .12 * r, .35 * r, 0, -.10 * r + .08 * w); s.arm(p, 'R', -.30 * r, -.05 * r, -.10 * r)
            for i, b in enumerate(CHAINS['snake_L'][0]): p.extra[b] = add(p.extra[b], (0, .10 * r, -.12 * r))
            return p
        def salute(s, t):     # a queen's bow: the hands come in, the head goes down a little
            r = keys(t, (0, 0), (.36, 1), (.62, 1), (1, 0)); p = s.base(t, 1); s.body(p, -.12 * r); s.chest(p, -.20 * r, 0, 0); s.skull(p, -.20 * r); return s.arms(p, -.22 * r, .70 * r, .10 * r, .75 * r, .05 * r)
        def fling(s, t, side):       # one hand drawn back over the shoulder, then thrown forward; that shoulder's snake strikes with it
            u = keys(t, (0, 0), (.24, 1), (.38, 0), (1, 0)); g = keys(t, (0, 0), (.24, 0), (.39, 1), (.56, .9), (1, 0)); m = 1 if side == 'L' else -1; o = 'R' if side == 'L' else 'L'; p = s.base(t, 1, 1.4, 1.6, 1.5, .5); p.move = ((-.03 * u + .05 * g) * S_, 0, 0)
            s.body(p, .14 * u - .24 * g, m * (.12 * u - .14 * g), 0); s.chest(p, .06 * u - .14 * g, m * (.34 * u - .42 * g), 0); s.skull(p, .02 * u + .22 * g, m * (-.26 * u + .30 * g), 0)
            s.arm(p, side, .55 * u + .22 * g, -.40 * u + 1.02 * g, .75 * u - .10 * g, .15 * u + .05 * g, .30 * u - .25 * g, .62 * g); s.arm(p, o, -.10 * u - .15 * g, .10 * u - .40 * g, .05)
            for i, b in enumerate(CHAINS['snake_' + side][0]): k = (i + 1) / 4; p.extra[b] = add(p.extra[b], ((.16 * u - .38 * g) * k, 0, 0))
            return p
        def fling_r(s, t): return s.fling(t, 'R')
        def fling_l(s, t): return s.fling(t, 'L')
        def both(s, t):       # both hands up and out, then down together, and both snakes with them
            u = keys(t, (0, 0), (.28, 1), (.42, 0), (1, 0)); g = keys(t, (0, 0), (.28, 0), (.43, 1), (.60, .9), (1, 0)); p = s.base(t, 1, 1.6, 1.8, 1.6, .4); p.move = ((-.04 * u + .06 * g) * S_, 0, 0)
            s.body(p, .17 * u - .30 * g); s.chest(p, .10 * u - .20 * g); s.skull(p, -.02 * u + .30 * g); s.snakes(p, t, -.30 * u + .75 * g, 0); return s.arms(p, .75 * u + .05 * g, -.25 * u + .95 * g, .55 * u - .05 * g, .20 * g, .20 * u - .20 * g, .55 * g)
        def lash(s, t):       # she turns from the hips and the tail comes round
            u = keys(t, (0, 0), (.26, 1), (.42, 0), (1, 0)); g = keys(t, (0, 0), (.26, 0), (.44, 1), (.60, .85), (1, 0)); p = s.base(t, 1, 1.5, .4, 1.6, .8); p.body = (0, .20 * u - .42 * g, 0); s.body(p, .06 * u - .10 * g, .10 * u + .14 * g, -.06 * g); s.chest(p, 0, .18 * u + .10 * g, 0); s.skull(p, .04 * g, -.10 * u + .16 * g, 0)
            for i, b in enumerate(TAILB): k = (i + 1) / len(TAILB); d = .035 * i; uu = keys(t - d, (0, 0), (.26, 1), (.42, 0), (1, 0)); gg = keys(t - d, (0, 0), (.26, 0), (.44, 1), (.60, .85), (.97, 0)); p.extra[b] = add(p.extra[b], (0, .16 * uu - .30 * gg * (1.1 - .4 * k), 0))
            s.arm(p, 'L', .20 * u + .10 * g, -.20 * u + .35 * g, .15 * u); return s.arm(p, 'R', .15 * u + .25 * g, .25 * u - .35 * g, .1)
        def cast(s, t):       # Queen of Snakes: she reaches out, takes hold, and draws the life in to her breast
            c = bump(t, 0, .24); g = keys(t, (0, 0), (.10, 0), (.34, 1), (.52, 1), (.74, 0), (1, 0)); h = keys(t, (0, 0), (.52, 0), (.74, 1), (.84, 1), (1, 0)); sh = math.sin(TAU * 8 * t) * bump(t, .32, .84); p = s.base(t, 2, 2.2, 1.8, 1.6, .5); p.move = ((-.03 * c + .05 * g - .02 * h) * S_, 0, 0)
            s.body(p, .10 * c - .20 * g + .14 * h, .01 * sh, 0); s.chest(p, .06 * c - .14 * g + .12 * h); s.skull(p, .18 * g + .14 * h, .015 * sh, 0); s.snakes(p, t, .80 * g - .30 * h, .4, 3, .6 * h)
            return s.arms(p, .35 * c + .26 * g - .10 * h, -.20 * c + .95 * g + .62 * h, .30 * c + .05 * g + .30 * h, .10 * g + 1.05 * h, .10 * c - .15 * g + .10 * h + .03 * sh)
        def flinch(s, t, side=0.):
            k = keys(t, (0, 0), (.25, 1), (1, 0)); p = s.base(t, 1, 1, 1.6, 1.5, .4); p.move = (-.03 * S_ * k, 0, 0); s.body(p, .16 * k, side * .08 * k, side * .06 * k); s.chest(p, .10 * k, side * .16 * k, 0); s.skull(p, .12 * k, side * .20 * k, side * -.10 * k); s.snakes(p, t, -.35 * k, 0, 1, .4 * k); return s.arms(p, .10 * k, .30 * k, .30 * k, .25 * k)
        def hit(s, t): return s.flinch(t, .4)
        def hit2(s, t): return s.flinch(t, -1.4)
        CLIPS = {'idle': ('idle', 5.), 'walk': ('walk', 1.2), 'watch': ('watch', 2.7), 'taunt': ('taunt', 1.9), 'display': ('display', 3.2), 'salute': ('salute', 1.9), 'attack': ('fling_r', .9), 'attack2': ('fling_l', .9), 'attack3': ('both', 1.0), 'attack4': ('lash', 1.1), 'cast': ('cast', 1.6), 'hit': ('hit', .4), 'hit2': ('hit2', .53)}
    return Queen()
_agora_plan = special_plan
def special_plan(): return queen_plan() if PLAN == 'queen' else _agora_plan()

# An eagle with two heads. Agora's "winged" plan knows one neck; the second is a chain called "neck2" that answers the first: it looks the
# other way, and the two take turns to strike.
_winged_plan = winged_plan
def winged_plan():
    P = _winged_plan()
    if 'neck2' not in CHAINS: return P
    TWO = CHAINS['neck2'][0]; E = type(P)
    class TwoHeads(E):
        def second(s, p, look=0., nod=0., tilt=0., follow=1.):      # copies what the first neck does, mirrored, and adds its own
            p.extra = getattr(p, 'extra', {}); n = len(TWO); ex = [e if isinstance(e, tuple) else (0, 0, 0) for e in (p.extra.get(b, (0, 0, 0)) for b in NECK + ['head'])]; h = getattr(p, 'head', (0, 0, 0)); nk = getattr(p, 'neck', (0, 0, 0))
            up = follow * (sum(e[0] for e in ex) + h[0] + nk[0]) + nod; side = -follow * (sum(e[1] for e in ex) + h[1] + nk[1]) + look; lean = -follow * (sum(e[2] for e in ex) + h[2] + nk[2]) + tilt
            for i, b in enumerate(TWO): k = (.25, .30, .45)[min(i, 2)] if n > 2 else 1 / n; p.extra[b] = (up * k, side * k, lean * k)
            return p
        def idle(s, t): return s.second(super().idle(t), .16 * math.sin(TAU * t - 1.), .05 * math.sin(TAU * 2 * t + .6), .08 * math.sin(TAU * t))
        def walk(s, t): return s.second(super().walk(t), .05 * math.sin(TAU * t))
        def watch(s, t): return s.second(super().watch(t))
        def taunt(s, t): r = keys(t, (0, 0), (.22, 1), (.74, 1), (1, 0)); return s.second(super().taunt(t), 0, .22 * r + .08 * spin(t, 5, r))
        def display(s, t): r = keys(t, (0, 0), (.32, 1), (.70, 1), (1, 0)); p = super().display(t); p.head = add(p.head, (.10 * r, .20 * r, 0)); return s.second(p)
        def salute(s, t): return s.second(super().salute(t))
        def stab(s, t): return s.second(super().stab(t), -.10 * bump(t, .1, .8), .15 * bump(t, .1, .8), 0, .3)
        def stab2(s, t):      # the other head's turn
            p = super().stab2(t); return s.second(p, 0, -.25 * bump(t, .28, .6), 0, 1.)
        def buffet(s, t): return s.second(super().buffet(t))
        def talons(s, t): return s.second(super().talons(t))
        def cast(s, t):       # both ways at once: the heads swing apart and scream at either end of the line
            r = keys(t, (0, 0), (.18, 0), (.38, 1), (.76, 1), (1, 0)); p = super().cast(t); p.head = add(p.head, (.10 * r, .42 * r, .05 * r)); return s.second(p)
        def hit(s, t): return s.second(super().hit(t), 0, 0, 0, .8)
        def hit2(s, t): return s.second(super().hit2(t), 0, 0, 0, .8)
        def death(s, t): n = keys(t, (0, 0), (.36, 0), (.82, 1), (1, 1)); return s.second(super().death(t), -.5 * n, -.75 * n, -.35 * n, 1 - n)
    return TwoHeads()
