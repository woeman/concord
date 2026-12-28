# Two-legged champions of the headwaters, keyed by hand. rig.mjs adds this file to the end of Agora's rig-people.py, so it shares every
# name there, and the head of that file explains the keys. "giant" is Tepegoz, "stone" is Ullikummi, "prowler" is the Karakoncolos.
_z = (0, 0, 0)

class Giant(Mummy):   # a hungry shepherd the size of a hill: rolls from foot to foot, breathes from the belly, and leads with the one eye
    STAND = dict(body=(-3, 0, 0), spine=(-6, 0, 0), neck=(-4, 0, 0), head=(4, 0, 0), move=(0, 0, -.006), L=(.20, .34, -.88), R=(.20, .34, -.88), Lp=(-1, .5, 0), Rp=(-1, .5, 0), Lc=(12,), Rc=(12,), Lh=(-6, 0, 0, 0), Rh=(-6, 0, 0, 0))
    def idle(s, t):
        w = TAU * t; b = math.sin(2 * w); c = math.sin(w); look = flow(t, [(0, (0,)), (.12, (0,)), (.22, (1,)), (.44, (.9,)), (.58, (-.8,)), (.78, (-.7,)), (.90, (0,)), (1, (0,))])[0]
        return s.build(t, s.val(move=(0, .013 * c, -.006 + .003 * b), body=(-3, 0, 1.3 * c), spine=(-6 + 2.4 * b, 4 * look, -1.4 * c), neck=(-4 - 1.4 * b, 7 * look, 0), head=(4 - 1.2 * b, 12 * look, 3 * look), L=(.20 + .02 * b, .34 + .02 * b, -.88), R=(.20 + .02 * b, .34 + .02 * b, -.88), Lc=(12 + 6 * c,), Rc=(12 - 6 * c,)))
    def walk(s, t):   # each step lands with all of him behind it
        w = TAU * t; r = math.sin(w - .35); c = math.cos(w - .3); v = s.val(); s.steps(v, t, (.32, .62, .050, 20, 0), (.32, .62, .050, 20, .5))
        v.update(move=V(.004 * math.cos(2 * w), .028 * r, -.022 + .012 * math.cos(2 * w - 1.8)), body=V(-6, -6 * c, 4.5 * r), spine=V(-9 - 2.5 * math.cos(2 * w - 1), 12 * c, -6 * r), neck=V(0, -3 * c, 0), head=V(6 + 2 * math.cos(2 * w - 2), -3 * c, 2 * r),
            L=V(.22 - .34 * c, .32, -.88 + .06 * abs(c)), R=V(.22 + .34 * c, .32, -.88 + .06 * abs(c)), Lh=V(-8 + 10 * math.cos(w - 1.1), 0, 0, 0), Rh=V(-8 - 10 * math.cos(w - 1.1), 0, 0, 0), Lc=V(22), Rc=V(22), sway=V(1.3))
        return s.build(t, v, 1)
    def watch(s, t):   # a hand up to shade the eye, and a slow sweep along the ridge
        sh = (.62, -.30, .34)
        return s.pose(t, R=[(0, None), (.18, (.6, .3, -.3)), (.30, sh), (.74, sh), (.88, (.6, .3, -.4)), (1, None)], Rp=[(0, None), (.3, (0, 1, -.4)), (.74, (0, 1, -.4)), (1, None)], Rh=[(0, None), (.3, (0, 0, 20, 40)), (.74, (0, 0, 20, 40)), (1, None)], Rc=[(0, None), (.3, (6,)), (.74, (6,)), (1, None)],
            spine=[(0, None), (.3, (-9, 8, 0)), (.5, (-10, 14, 0)), (.72, (-9, -12, 0)), (1, None)], neck=[(0, None), (.32, (0, 8, 0)), (.5, (0, 10, 0)), (.72, (0, -8, 0)), (1, None)], head=[(0, None), (.32, (0, 10, 0)), (.5, (0, 14, 4)), (.72, (0, -14, -4)), (1, None)], move=[(0, None), (.4, (.012, .010, -.012)), (.72, (.012, -.010, -.012)), (1, None)])
    def roar(s, t):    # beats the chest, both arms wide, and bellows for his dinner
        sh = math.sin(TAU * 10 * t) * bump(t, .42, .80); p = {}
        for q in 'LR': p.update({q: [(0, None), (.12, (.56, .20, -.40)), (.24, (.50, -.16, -.10)), (.30, (.62, .24, -.06)), (.36, (.50, -.16, -.10)), (.50, (.18, .90, .22 + .012 * sh)), (.76, (.16, .90, .24 + .012 * sh)), (1, None)], q + 'p': [(0, None), (.24, (-.3, 1, -.4)), (.36, (-.3, 1, -.4)), (.50, (-.7, .2, -1)), (.76, (-.7, .2, -1)), (1, None)], q + 'c': [(0, None), (.24, (55,)), (.36, (55,)), (.50, (24,)), (.76, (24,)), (1, None)], q + 'h': [(0, None), (.24, _z + (0,)), (.50, (36, 0, 0, 40)), (.76, (36, 0, 0, 40)), (1, None)]})
        return s.pose(t, spine=[(0, None), (.24, (-14, 0, 0)), (.36, (-12, 0, 0)), (.50, (13, 0, 0)), (.76, (12, 0, 0)), (1, None)], neck=[(0, None), (.30, (-6, 0, 0)), (.50, (10, 0, 0)), (.76, (10, 0, 0)), (1, None)], head=[(0, None), (.30, (-4, 0, 0)), (.50, (12 + sh, 2 * sh, sh)), (.76, (12 + sh, 2 * sh, sh)), (1, None)], move=[(0, None), (.30, (0, 0, -.034)), (.50, (.012, 0, -.004)), (.76, (.012, 0, -.004)), (1, None)], **p)
    def display(s, t):   # looks at the ring on his finger, which nobody ever managed to take
        up = (.62, -.10, .06)
        return s.pose(t, R=[(0, None), (.16, (.5, .26, -.5)), (.32, up), (.70, up), (1, None)], Rp=[(0, None), (.32, (-.2, 1, -.8)), (.70, (-.2, 1, -.8)), (1, None)], Rh=[(0, None), (.32, (20, 0, 0, -50)), (.50, (24, 10, 0, -20)), (.70, (20, -10, 0, -60)), (1, None)], Rc=[(0, None), (.32, (0,)), (.70, (4,)), (1, None)], spine=[(0, None), (.32, (-7, 8, 0)), (.70, (-7, 8, 0)), (1, None)], neck=[(0, None), (.32, (-6, -4, 0)), (.70, (-6, -4, 0)), (1, None)], head=[(0, None), (.32, (-8, -12, 6)), (.52, (-8, -10, -4)), (.70, (-8, -12, 5)), (1, None)])
    def salute(s, t):   # one fist on the ground
        return s.pose(t, R=[(0, None), (.16, (.5, .3, -.6)), (.32, (.40, -.40, -.22)), (.70, (.40, -.40, -.22)), (.86, (.5, .2, -.6)), (1, None)], Rp=[(0, None), (.32, (-.1, .8, -1)), (.70, (-.1, .8, -1)), (1, None)], Rc=[(0, None), (.32, (60,)), (.70, (60,)), (1, None)], spine=[(0, None), (.32, (0, 0, 0)), (.50, (-20, 0, 0)), (.68, (-20, 0, 0)), (1, None)], body=[(0, None), (.34, None), (.50, (-9, 0, 0)), (.68, (-9, 0, 0)), (1, None)], neck=[(0, None), (.5, (-8, 0, 0)), (.68, (-8, 0, 0)), (1, None)], head=[(0, None), (.5, (-8, 0, 0)), (.68, (-8, 0, 0)), (1, None)], move=[(0, None), (.5, (-.03, 0, -.02)), (.68, (-.03, 0, -.02)), (1, None)])
    def feast(s, t):   # two a day: both hands go down into the flock, and one comes up to the mouth
        lo = (.80, -.06, -.62)
        return s.pose(t, R=[(0, None), (.12, (.50, .34, -.40)), (.27, lo), (.34, lo), (.50, (.62, -.34, .24)), (.70, (.60, -.36, .26)), (.84, (.5, .1, -.4)), (1, None)], L=[(0, None), (.12, (.50, .34, -.40)), (.27, lo), (.34, lo), (.50, (.42, .30, -.40)), (.70, (.40, .32, -.42)), (1, None)], Rp=[(0, None), (.27, (-.2, 1, -.1)), (.34, (-.2, 1, -.1)), (.50, (-.1, 1, -.5)), (.70, (-.1, 1, -.5)), (1, None)], Lp=[(0, None), (.27, (-.2, 1, -.1)), (.5, (-.6, 1, -.4)), (1, None)],
            Rc=[(0, None), (.20, (-12,)), (.27, (-6,)), (.34, (52,)), (.70, (52,)), (.84, (12,)), (1, None)], Lc=[(0, None), (.20, (-12,)), (.27, (-6,)), (.34, (52,)), (.70, (52,)), (1, None)], Rh=[(0, None), (.27, (-6, 0, 0, 0)), (.50, (26, 0, 0, 40)), (.70, (30, 0, 0, 40)), (1, None)],
            spine=[(0, None), (.12, (4, 0, 0)), (.27, (-32, 0, 0)), (.34, (-34, 0, 0)), (.50, (8, 6, 0)), (.70, (10, 6, 0)), (1, None)], body=[(0, None), (.27, (-20, 0, 0)), (.34, (-20, 0, 0)), (.50, (0, 0, 0)), (.70, (0, 0, 0)), (1, None)], neck=[(0, None), (.27, (12, 0, 0)), (.34, (12, 0, 0)), (.50, (8, 0, 0)), (.70, (6, 0, 0)), (1, None)], head=[(0, None), (.27, (16, 0, 0)), (.34, (14, 0, 0)), (.50, (12, -8, 0)), (.58, (0, -8, 0)), (.64, (10, -8, 0)), (.70, (0, -8, 0)), (1, None)],
            move=[(0, None), (.12, (-.02, 0, .0)), (.27, (-.045, 0, -.085)), (.34, (-.045, 0, -.088)), (.50, (.012, 0, -.010)), (.70, (.012, 0, -.010)), (1, None)])
    def death(s, t):   # the eye goes first: both hands to the face, two blind steps, and he comes down on his face like a felled tree
        eye = (.50, -.44, .34); a = flow(t, [(0, (0,)), (.40, (0,)), (1, (0,))])[0]
        a = 0 if t < .40 else -88 * min(1, max(0, (t - .40) / .34)) ** 2.2; k = min(1, -a / 88); f = ease((t - .38) / .1); mv = np.array(s.topple(a, .10)) * f; v = {}
        if t > .74: a = -88 + 3.5 * bump(t, .74, .84); mv = np.array(s.topple(a, .10))
        for q in 'LR': v.update({q: [(0, None), (.12, (.50, .20, -.20)), (.20, eye), (.42, eye), (.62, (.66, .40, .20)), (.76, (.10, .80, .44)), (1, (.10, .82, .44))], q + 'p': [(0, None), (.20, (.1, 1, -.4)), (.42, (.1, 1, -.4)), (.62, (0, 1, -.2)), (.76, (-.2, .6, -1)), (1, (-.2, .6, -1))], q + 'c': [(0, None), (.20, (30,)), (.42, (34,)), (.7, (6,)), (1, (14,))], q + 'h': [(0, None), (.20, (20, 0, 0, 0)), (.42, (20, 0, 0, 0)), (.62, (30, 0, 0, 0)), (.76, _z + (0,)), (1, _z + (0,))]})
        return s.pose(t, move=[(0, tuple(mv + (1 - f) * np.array(flow(t, [(0, (0, 0, -.006)), (.12, (-.03, 0, -.02)), (.26, (.01, .025, -.022)), (.38, (.02, -.012, -.024)), (1, (.02, 0, -.024))]))))], body=[(0, (a - 3 * (1 - f), 0, 6 * math.sin(TAU * 2.2 * t) * (1 - f) * ease(t / .15)))], spine=[(0, None), (.12, (12, 0, 0)), (.30, (-10, 8, 0)), (.42, (-14, -4, 0)), (.60, (6, 0, 0)), (.76, (2, 0, 0)), (1, (2, 0, 0))], neck=[(0, None), (.12, (10, 0, 0)), (.40, (-10, 0, 0)), (.60, (8, 0, 0)), (.76, (10, 10, 0)), (1, (8, 14, 0))], head=[(0, None), (.12, (12, 0, 0)), (.40, (-8, 8, 6)), (.60, (8, 0, 0)), (.76, (8, 24, 0)), (1, (6, 34, 0))],
            free=[(0, (f,))], rest=[(0, (f,))], fL=[(0, None), (.14, None), (.20, (.05, .02, .04, 6)), (.26, (.10, .03, 0, 0)), (1, (.10, .03, 0, 0))] if f < 1 else [(0, _z + (0,))], sway=[(0, (1,)), (.7, (1.5,)), (.85, (0,)), (1, (0,))], **v)
    CLIPS = {**Mummy.CLIPS, 'idle': ('idle', 4.6), 'walk': ('walk', 1.15), 'watch': ('watch', 3.2), 'taunt': ('roar', 2.0), 'display': ('display', 2.6), 'salute': ('salute', 2.1), 'cast': ('feast', 1.6), 'death': ('death', 1.9)}
PLANS['giant'] = Giant

class Stone(Mummy):   # blind, deaf and growing: he hardly stirs, and when he does the hill goes with him
    STAND = dict(body=(0, 0, 0), spine=(0, 0, 0), neck=(0, 0, 0), head=(0, 0, 0), move=(0, 0, .004), L=(.10, .42, -.86), R=(.10, .42, -.86), Lp=(-1, .5, 0), Rp=(-1, .5, 0), Lc=(6,), Rc=(6,), Lh=(-2, 0, 0, 0), Rh=(-2, 0, 0, 0))
    def idle(s, t):
        w = TAU * t; b = math.sin(w); g = bump(t, .55, .75)
        return s.build(t, s.val(move=(0, 0, .003 + .003 * b), spine=(1.2 * b, 0, 0), neck=(-.8 * b, 0, 0), head=(-.6 * b + 2 * g, 3 * g, 0), L=(.10 + .01 * b, .42 + .012 * b, -.86), R=(.10 + .01 * b, .42 + .012 * b, -.86), Lc=(6 + 14 * g,), Rc=(6 + 14 * g,)))
    def walk(s, t):   # a pillar walked across a floor: swung round on one corner, then the other
        w = TAU * t; c = math.cos(w - .2); r = math.sin(w - .2); v = s.val(); s.steps(v, t, (.26, .66, .034, 6, 0), (.26, .66, .034, 6, .5))
        v.update(move=V(0, .034 * r, -.010 + .007 * math.cos(2 * w - 1.6)), body=V(-2, -9 * c, 4.5 * r), spine=V(-1, 5 * c, -2.5 * r), neck=V(0, 1 * c, 0), head=V(1, 2 * c, -1.4 * r), L=V(.10 - .10 * c, .42, -.86), R=V(.10 + .10 * c, .42, -.86), Lc=V(30), Rc=V(30))
        return s.build(t, v, 1)
    def watch(s, t):   # he cannot see; he feels you through the ground
        return s.pose(t, head=[(0, None), (.20, (-8, 0, 0)), (.50, (-8, 0, 0)), (.72, (3, 0, 0)), (1, None)], neck=[(0, None), (.20, (-4, 0, 0)), (.50, (-4, 0, 0)), (1, None)], spine=[(0, None), (.34, (-3, 8, 0)), (.55, (-3, 8, 0)), (.78, (0, -6, 0)), (1, None)], Lc=[(0, None), (.3, (-8,)), (.6, (40,)), (1, None)], Rc=[(0, None), (.3, (-8,)), (.6, (40,)), (1, None)], L=[(0, None), (.3, (.22, .44, -.84)), (.6, (.22, .44, -.84)), (1, None)], R=[(0, None), (.3, (.22, .44, -.84)), (.6, (.22, .44, -.84)), (1, None)])
    def grow(s, t):    # an acre a month: sinks, then stands up taller than he was, arms like two gateposts
        sh = math.sin(TAU * 13 * t) * bump(t, .22, .62); p = {}
        for q in 'LR': p.update({q: [(0, None), (.20, (.34, .34, -.74)), (.46, (.30, .74, .10)), (.54, (.28, .76, .16)), (.74, (.28, .76, .16)), (1, None)], q + 'p': [(0, None), (.46, (-.4, .5, -1)), (.74, (-.4, .5, -1)), (1, None)], q + 'c': [(0, None), (.20, (40,)), (.46, (54,)), (.74, (54,)), (1, None)], q + 'h': [(0, None), (.46, (44, 0, 0, 0)), (.74, (44, 0, 0, 0)), (1, None)]})
        return s.pose(t, move=[(0, None), (.20, (0, .003 * sh, -.060)), (.50, (0, .002 * sh, .010)), (.74, (0, 0, .010)), (1, None)], spine=[(0, None), (.20, (-12, 0, 0)), (.50, (8, 0, 0)), (.74, (7, 0, 0)), (1, None)], neck=[(0, None), (.20, (-6, 0, 0)), (.50, (5, 0, 0)), (.74, (5, 0, 0)), (1, None)], head=[(0, None), (.20, (-8, 0, 0)), (.50, (5, .6 * sh, 0)), (.74, (5, 0, 0)), (1, None)], **p)
    def display(s, t):   # raises one open palm: this is as far as the sea came
        return s.pose(t, L=[(0, None), (.16, (.5, .4, -.5)), (.36, (.92, .14, .08)), (.68, (.92, .14, .08)), (1, None)], Lp=[(0, None), (.36, (-.2, .6, -1)), (.68, (-.2, .6, -1)), (1, None)], Lh=[(0, None), (.36, (62, 0, 0, 0)), (.68, (62, 0, 0, 0)), (1, None)], Lc=[(0, None), (.36, (-8,)), (.68, (-8,)), (1, None)], spine=[(0, None), (.36, (0, -10, 0)), (.68, (0, -10, 0)), (1, None)], head=[(0, None), (.36, (0, 6, 0)), (.68, (0, 6, 0)), (1, None)])
    def salute(s, t):
        return s.pose(t, head=[(0, None), (.36, (-16, 0, 0)), (.66, (-16, 0, 0)), (1, None)], neck=[(0, None), (.36, (-8, 0, 0)), (.66, (-8, 0, 0)), (1, None)], spine=[(0, None), (.40, (-8, 0, 0)), (.66, (-8, 0, 0)), (1, None)], Lc=[(0, None), (.36, (50,)), (.66, (50,)), (1, None)], Rc=[(0, None), (.36, (50,)), (.66, (50,)), (1, None)])
    def jolt(s, t, m=1):   # like hitting a cliff
        return s.pose(t, move=[(0, None), (.2, (-.010, -.004 * m, -.004)), (1, None)], body=[(0, None), (.2, (1.5, 2 * m, .8 * m)), (1, None)], spine=[(0, None), (.2, (1, 5 * m, 1 * m)), (1, None)], head=[(0, None), (.2, (3, 4 * m, 0)), (1, None)], Lc=[(0, None), (.3, (40,)), (1, None)], Rc=[(0, None), (.3, (40,)), (1, None)])
    def death(s, t):   # cut from the shoulder he stood on: the feet go, he rocks once, and he falls whole
        a = flow(t, [(0, (0,)), (.12, (3,)), (.24, (-5,)), (.34, (2,)), (1, (2,))])[0]
        if t > .34: a = 2 + 88 * min(1, (t - .34) / .36) ** 2.3
        if t > .70: a = 90 - 2.5 * bump(t, .70, .79)
        f = ease((t - .30) / .08); mv = np.array(s.topple(max(a, 0), -.17)) * (1 if a > 0 else 0); v = {}
        for q in 'LR': v.update({q: [(0, None), (.2, (.20, .50, -.80)), (.5, (.30, .50, -.70)), (.72, (.02, .52, -.80)), (1, (.02, .52, -.80))], q + 'c': [(0, None), (.2, (50,)), (.8, (10,)), (1, (10,))]})
        return s.pose(t, move=[(0, tuple(mv + V(0, 0, .004) * (1 - f)))], body=[(0, (a, 0, 0))], head=[(0, None), (.24, (-6, 0, 0)), (.55, (-6, 0, 0)), (.72, (0, 0, 0)), (1, (0, 0, 0))], free=[(0, (f,))], rest=[(0, (f,))], **v)
    CLIPS = {**Mummy.CLIPS, 'idle': ('idle', 6.), 'walk': ('walk', 1.35), 'watch': ('watch', 3.4), 'taunt': ('grow', 2.2), 'display': ('display', 2.6), 'salute': ('salute', 2.2), 'cast': ('grow', 1.8), 'death': ('death', 1.7), 'attack': ('club', 1.2), 'attack2': ('backhand', 1.2), 'attack3': ('hammer', 1.25), 'attack4': ('hammer', 1.3)}
PLANS['stone'] = Stone

class Prowler(Warden):   # a midwinter thing in a stolen coat: crouched, quick, never still, the head always asking a question
    STAND = dict(body=(-10, 0, 0), spine=(-14, 0, 0), neck=(6, 0, 0), head=(14, 0, 0), move=(-.02, 0, -.040), L=(.42, .38, -.62), R=(.42, .38, -.62), Lp=(-1, .8, 0), Rp=(-1, .8, 0), Lc=(20,), Rc=(20,), Lh=(8, 0, 0, 0), Rh=(8, 0, 0, 0))
    def still_ears(s, p): return p
    def ears(s, p, t, *at): return p
    def idle(s, t):   # sways, fidgets with his claws, and tips his head: where are you going?
        w = TAU * t; b = math.sin(3 * w); c = math.sin(w); tip = flow(t, [(0, (0,)), (.10, (0,)), (.16, (1,)), (.40, (1,)), (.46, (-1,)), (.70, (-.9,)), (.78, (0,)), (1, (0,))])[0]
        return s.build(t, s.val(move=(-.02, .018 * c, -.040 + .004 * b), body=(-10, 0, 1.5 * c), spine=(-14 + 1.8 * b, 5 * tip, -2 * c), neck=(6, 8 * tip, 0), head=(14 - b, 6 * tip, 16 * tip), L=(.42 + .02 * b, .38, -.62 + .03 * math.sin(2 * w)), R=(.42 + .02 * b, .38, -.62 - .03 * math.sin(2 * w)), Lc=(20 + 16 * math.sin(5 * w),), Rc=(20 + 16 * math.sin(5 * w + 1.6),)))
    def walk(s, t):   # a goat's trot on two legs
        w = TAU * t; c = math.cos(w - .2); v = s.val(); s.steps(v, t, (.38, .50, .085, 30, 0), (.38, .50, .085, 30, .5))
        v.update(move=V(-.01, .012 * math.sin(w - .3), -.046 + .022 * math.cos(2 * w - 2.6)), body=V(-15, -8 * c, 3 * math.sin(w)), spine=V(-15 + 3 * math.cos(2 * w - 1), 14 * c, -3 * math.sin(w)), neck=V(10, -3 * c, 0), head=V(18 - 3 * math.cos(2 * w - 2), -3 * c, 0), L=V(.44 - .22 * c, .40, -.52 + .05 * c), R=V(.44 + .22 * c, .40, -.52 - .05 * c), Lh=V(14 + 8 * math.cos(w - 1), 0, 0, 0), Rh=V(14 - 8 * math.cos(w - 1), 0, 0, 0), sway=V(1.8))
        return s.build(t, v, 1)
    def ask(s, t):    # one claw beckons, the head tips right over
        k = math.sin(TAU * 6 * t) * bump(t, .28, .74)
        return s.pose(t, R=[(0, None), (.18, (.6, .4, -.3)), (.32, (.84, .06, .10)), (.72, (.84, .06, .10)), (1, None)], Rp=[(0, None), (.32, (-.3, 1, -.7)), (.72, (-.3, 1, -.7)), (1, None)], Rh=[(0, None), (.32, (30 + 14 * k, 0, 0, 80)), (.72, (30 + 14 * k, 0, 0, 80)), (1, None)], Rc=[(0, None), (.32, (30 + 30 * k,)), (.72, (30 + 30 * k,)), (1, None)], head=[(0, None), (.30, (12, 0, 24)), (.70, (12, 0, 24)), (1, None)], neck=[(0, None), (.30, (8, -6, 8)), (.70, (8, -6, 8)), (1, None)], spine=[(0, None), (.32, (-18, 8, 4)), (.70, (-18, 8, 4)), (1, None)], move=[(0, None), (.32, (.01, .012, -.055)), (.70, (.01, .012, -.055)), (1, None)])
    def question(s, t):    # rises to his full height with both claws up, then throws the riddle down like a net
        p = {}
        for q in 'LR': p.update({q: [(0, None), (.12, (.30, .44, -.50)), (.28, (.20, .50, .78)), (.34, (.18, .52, .80)), (.44, (.92, .20, -.04)), (.66, (.88, .34, -.10)), (.84, (.5, .4, -.5)), (1, None)], q + 'p': [(0, None), (.28, (-.2, 1, -.4)), (.44, (-.3, 1, -.4)), (.66, (-.3, 1, -.4)), (1, None)], q + 'c': [(0, None), (.28, (50,)), (.34, (50,)), (.42, (-14,)), (.66, (-10,)), (1, None)], q + 'h': [(0, None), (.28, (26, 0, 0, 0)), (.44, (-12, 0, 0, 0)), (.66, (10, 0, 0, 0)), (1, None)]})
        return s.pose(t, move=[(0, None), (.12, (-.03, 0, -.080)), (.28, (-.01, 0, .004)), (.34, (-.01, 0, .004)), (.46, (.06, 0, -.070)), (.66, (.06, 0, -.070)), (1, None)], spine=[(0, None), (.12, (-22, 0, 0)), (.30, (8, 0, 0)), (.46, (-26, 0, 0)), (.66, (-24, 0, 0)), (1, None)], body=[(0, None), (.30, (0, 0, 0)), (.46, (-16, 0, 0)), (.66, (-16, 0, 0)), (1, None)], head=[(0, None), (.30, (8, 0, 0)), (.46, (26, 0, 0)), (.58, (24, 0, 18)), (.68, (24, 0, 18)), (1, None)], neck=[(0, None), (.30, (4, 0, 0)), (.46, (12, 0, 0)), (.66, (12, 0, 0)), (1, None)], sway=[(0, (1,)), (.45, (2.6,)), (1, (1,))], **p)
    CLIPS = {**Warden.CLIPS, 'idle': ('idle', 4.2), 'walk': ('walk', .72), 'taunt': ('ask', 1.9), 'cast': ('question', 1.4)}
PLANS['prowler'] = Prowler
