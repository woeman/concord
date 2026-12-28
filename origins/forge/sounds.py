"""The voices of Concord's champions, drawn with Agora's own workshop (tools/audio/creatures/kit.py): no recordings, no models.
    python3 origins/forge/sounds.py [the Agora folder] [id ...]
Writes sounds/<id>.mp3 and prints the line for champions/<id>.js that says where each part begins."""
import sys, os, json, subprocess; sys.dont_write_bytecode = True     # Agora's folder is only read
HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = os.path.abspath(sys.argv.pop(1) if len(sys.argv) > 1 and os.path.isdir(sys.argv[1]) else os.path.join(HERE, '../../../Agora')); WHO = sys.argv[1:]
TOOL = os.path.join(AGORA, 'tools/audio/creatures'); sys.path.insert(0, TOOL)
from kit import *
from beasts import slips, scales, hollow, gulp, draw_in, creak, splash, slap
text = open(os.path.join(TOOL, 'build.py')).read(); assert text.rstrip().endswith('main()')
sys.argv = [sys.argv[0]]; exec(compile(text.rstrip()[:-len('main()')].replace('__file__', repr(os.path.join(TOOL, 'build.py'))), 'build.py', 'exec'))   # its levels, checks and file format, without running it


class shahmaran:
    """Queen of the snakes. A low, unhurried woman's voice, two small snakes that answer before she does, and the dry slide of a
    great many scales. Nothing she does is loud. She dies on a held note, and every snake in the hill goes quiet after it."""

    def sip(s, r, d, f=3000, hz=46): return hiss(r, d, curve(d, (0, f * .8), (.25, f * 1.1), (1, f * .7)), 1.3, .45, hz)
    def hum(s, r, d, *f0, vowel=(('m', 0), ('u', .3), ('a', .6), ('m', 1))): return voice(r, d, curve(d, *f0), vowel, .82, .06, 0, .22, tone=1.55, wobble=.012)
    def slide(s, r, d, a, b): return scales(r, d, curve(d, (0, a), (1, b)), 520, 1700)

    def strike(s, r, v):
        bite = mix((0, 1, modal(r, 'bone', 640 + 110 * v, .035, .4)), (.028, .8, modal(r, 'bone', 790 - 60 * v, .03, .4)), (0, .8, crack(r, 1300, .035, .7)))
        return hall_(mix((0, 1.7, bite), (.01, .9, s.sip(r, .30, 2900 + 300 * v) * env(.30, .008, .03, 2)), (.03, .6, s.slide(r, .30, 150, 50) * env(.30, .01, .03, 1.8)), (.03, .35, modal(r, 'coin', 1050 + 160 * v, .16, 0))), r, .16)

    def hit(s, r, v):
        breath = s.hum(r, .26, (0, 330 - 40 * v), (.2, 370 - 40 * v), (1, 235), vowel=(('a', 0), ('o', 1))) * env(.26, .01, .03, 1.8)
        return mix((0, 1.1, crack(r, 850 + 150 * v, .045, .9)), (0, .6, modal(r, 'coin', 830 + 120 * v, .12, 0)), (.015, .8, breath), (.05, .6, s.sip(r, .24, 3300 - 300 * v, 60) * env(.24, .02, .02, 1.8)), (.02, .4, s.slide(r, .22, 120, 60) * env(.22, .01)))

    def cast(s, r):
        L = CAST['shahmaran']; d = L - .02; up = np.linspace(.08, 1, n_(d)) ** 1.5
        reach = mix((0, .8, s.sip(r, d, 2500, 34) * up), (0, .6, s.slide(r, d, 40, 190) * up), (.08, .55, s.hum(r, d - .08, (0, 196), (1, 233)) * np.linspace(.1, 1, n_(d - .08))))
        life = choir(r, .72, (233, 294, 349), 'a', .86, .22) * np.linspace(.15, 1, n_(.72)) ** 1.3          # it comes to her, and swells as it does
        heart = mix(*[(t, g, thump(r, 86, .16, 1.9, .5, 1100)) for t, g in ((0, 1.), (.13, .7), (.40, .8), (.53, .55))])
        return hall_(mix((0, .8, reach), (L - .004, 1.9, crack(r, 1200, .05, .9)), (L, 1.5, modal(r, 'bone', 560, .05)), (L, .9, thump(r, 96, .22, 2, .7, 1300)), (L + .03, .55, life * env(.72, .02, .5, 1)),
                         (L + .06, .6, heart), (L + .70, .55, modal(r, 'bronze', 466, .55, 0)), (L + .72, .5, s.hum(r, .55, (0, 262), (.3, 247), (1, 196)) * env(.55, .03, .1, 1.7)), (L + .1, .3, s.sip(r, .8, 2300, 20) * swell(.8, .2, 1, 1.6))), r, .3, .4)

    def death(s, r):
        note = s.hum(r, 1.15, (0, 311), (.12, 330), (.55, 294), (1, 220), vowel=(('a', 0), ('a', .4), ('o', .7), ('m', 1))) * env(1.15, .02, .35, 1.5)
        under = choir(r, 1.3, (147, 220, 294), 'o', .95, .25) * swell(1.3, .35, 1.2, 1.5)
        coils = mix(*[(t, g, mix((0, 1, thump(r, 92, .18, 1.9, .6, 1200)), (0, .7, s.slide(r, .22, 190, 60) * env(.22, .01)))) for t, g in ((.42, .7), (.60, 1.), (.76, .7), (.90, .45))])
        gone = mix(*[(t, .7 - .4 * t, s.sip(r, .34, r.uniform(2300, 3700), r.uniform(30, 60)) * swell(.34, .2, 1, 1.8)) for t in (.50, .66, .80, .96, 1.14, 1.34, 1.58)])     # the small ones leave, one by one
        crown = mix((.70, 1, modal(r, 'coin', 1175, .30)), (.83, .6, modal(r, 'coin', 1240, .24)), (.92, .4, modal(r, 'coin', 1190, .2)))
        return hall_(mix((0, .8, crack(r, 900, .05, .9)), (0, .9, note), (.1, .45, under), coils, (0, .75, gone), (0, .45, crown)), r, .3, .4)


class karakoncolos:
    """The midwinter stranger. A goat's throat that has learned to sound like a man asking something: it always goes up at
    the end. Sheep bells at the belt, frost in the fur. He dies on the one question nobody answered."""

    def ask(s, r, d, *f0, shake=9., vowel=(('u', 0), ('e', .45), ('a', 1))): return tremble(voice(r, d, curve(d, *f0), vowel, .92, .42, .15, .3, .15, 34, 1.25, .03), curve(d, (0, shake * .7), (1, shake * 1.3)), .5, r, .2)
    def bell(s, r, f=900, ring=.22): return mix((0, 1, modal(r, 'bronze', f, ring, .2, .03)), (.004, .35, modal(r, 'coin', f * 1.31, ring * .5, .1)))
    def bells(s, r, d, n, shape=lambda u: 1 - u): return norm(scatter(r, d, n, lambda q: s.bell(q, q.choice([690, 820, 905, 1080]), q.uniform(.10, .24)), shape))
    def frost(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'glass', q.uniform(1500, 3600), q.uniform(.02, .05), .3), lambda u: (1 - u) ** 1.5))

    def strike(s, r, v):
        claw = scales(r, .11, curve(.11, (0, 160), (1, 330)), 900 + 200 * v, 3000) * env(.11, .002, .03, 1.6)
        return hall_(mix((0, 1.5, crack(r, 1500 + 200 * v, .03, .6)), (0, .5, thump(r, 135, .10, 1.8, .7, 1700)), (0, 1.1, claw), (.03, .8, s.ask(r, .24, (0, 175 + 40 * v), (1, 265 + 40 * v), shake=14) * env(.24, .015, .06, 1.6)), (.02, .45, s.bells(r, .22, 4))), r, .12)

    def hit(s, r, v):
        return mix((0, 1, norm(bp(noise(r, .08), 300, 1400) * env(.08, .001, .004, 3))), (0, .4, thump(r, 125, .11, 1.8, .5, 1400)), (0, .5, s.frost(r, .22, 9)), (.02, .9, s.ask(r, .26, (0, 300 - 50 * v), (.3, 330 - 50 * v), (1, 190), shake=17, vowel=(('e', 0), ('a', 1))) * env(.26, .01, .03, 1.7)), (.03, .4, s.bells(r, .2, 3)))

    def cast(s, r):
        L = CAST['karakoncolos']
        what = s.ask(r, L + .02, (0, 150), (.45, 165), (.75, 205), (1, 330), shake=7) * env(L + .02, .05, L * .8, 1.2)
        snow = wind(r, 1.2, 900, 2600, 4) * swell(1.2, .42, 1.5, 1.4); knots = creak(r, .34, curve(.34, (0, 70), (1, 190)), (640, 1180, 2100), .012) * env(.34, .004, .12, 1.6)
        jingle = mix(*[(t, g, s.bell(r, f, .3)) for t, g, f in ((L, 1., 690), (L + .11, .6, 905), (L + .22, .75, 690), (L + .40, .4, 820))])
        return hall_(mix((0, .95, what), (.05, .55, snow), (L, 1.5, crack(r, 1700, .05, .9)), (L, .8, thump(r, 105, .2, 2, .7, 1500)), (L + .01, .9, knots), (L, .9, jingle), (L + .05, .5, s.frost(r, .6, 22)), (L + .46, .5, s.ask(r, .42, (0, 160), (.4, 150), (1, 235), shake=6) * env(.42, .05, .1, 1.5))), r, .26, .35)

    def death(s, r):
        last = s.ask(r, .95, (0, 290), (.15, 310), (.6, 190), (.8, 175), (1, 260), shake=11) * env(.95, .015, .4, 1.4)
        return hall_(mix((0, .8, crack(r, 1300, .04, .8)), (0, 1., last), (.42, .8, thump(r, 95, .22, 2, .8, 1200)), (.42, .9, s.bells(r, .5, 9)), (.62, .5, thump(r, 82, .2, 1.8, .6, 1000)), (.6, .55, wind(r, 1.1, 700, 1700, 4) * swell(1.1, .35, 1.4, 1.5)), (.66, .5, s.frost(r, .9, 26)), (1.15, .5, s.bell(r, 690, .55))), r, .3, .4)


class twineagle:
    """One bird, two throats a fifth apart, never quite together. Heavy wings with silver along the edge, which rings. She dies
    one voice at a time: the second calls after the first has gone, and nothing answers."""

    def cry(s, r, d, f, *shape, size=.42, rough=.35): return voice(r, d, f * curve(d, *(shape or ((0, .82), (.18, 1.1), (.7, 1), (1, .72)))), (('i', 0), ('e', .3), ('a', 1)), size, rough, 0, .22, .12, 58, 1.15, .02)
    def silver(s, r, d, n, hi=1.): return norm(scatter(r, d, n, lambda q: modal(q, 'blade', q.uniform(620, 1150) * hi, q.uniform(.08, .2), .25, .04), lambda u: (1 - u) ** 1.2))

    def strike(s, r, v):
        f = (930, 1390)[v]
        return hall_(mix((0, 1.3, crack(r, 1400, .035, .8)), (0, .5, thump(r, 120, .13, 2, .6, 1500)), (0, .7, flap(r, .22, 420, .4)), (.004, .5, modal(r, 'blade', 700 + 160 * v, .2, .4)), (.02, .8, s.cry(r, .30, f) * env(.30, .01, .08, 1.7))), r, .15)

    def hit(s, r, v):
        f = (1250, 860)[v]
        return mix((0, 1, norm(bp(noise(r, .09), 350, 1700) * env(.09, .001, .005, 3))), (0, .5, thump(r, 125, .12, 1.8, .5, 1300)), (.012, .8, s.cry(r, .22, f, (0, 1.15), (.2, 1.2), (1, .7), rough=.6) * env(.22, .008, .03, 1.8)), (.01, .45, s.silver(r, .2, 4)))

    def cast(s, r):
        L = CAST['twineagle']; rise = np.linspace(.1, 1, n_(L)) ** 1.3
        a = s.cry(r, .82, 880, (0, .7), (.2, 1.08), (.7, 1), (1, .66)) * env(.82, .02, .3, 1.5); b = s.cry(r, .82, 1318, (0, .7), (.2, 1.08), (.7, 1), (1, .66)) * env(.82, .02, .3, 1.5)
        return hall_(mix((0, .8, flap(r, .30, 300, .8)), (.28, .9, flap(r, .30, 330, .8)), (0, .5, whoosh(r, L, 350, 1300, 1500, 1.6, .95) * rise), (L - .05, .9, a), (L - .02, .75, b), (L, 1.6, crack(r, 1500, .05, .8)), (L, .8, thump(r, 95, .26, 2.2, .7, 1500)), (L + .02, .75, s.silver(r, .5, 13)), (L + .09, .4, modal(r, 'blade', 523, .6, 0)), (L + .10, .35, modal(r, 'blade', 784, .55, 0))), r, .28, .4)

    def death(s, r):
        a = s.cry(r, .55, 1318, (0, 1.1), (.15, 1.2), (.6, .9), (1, .5), rough=.6) * env(.55, .01, .15, 1.5); b = s.cry(r, .62, 880, (0, .85), (.25, 1.05), (.6, .95), (1, .6), rough=.3) * env(.62, .06, .15, 1.5)
        return hall_(mix((0, .9, crack(r, 1200, .045, .8)), (0, .95, a), (.12, .7, flap(r, .26, 280, .8)), (.36, .7, flap(r, .3, 240, .9)), (.62, 1.1, thump(r, 84, .3, 2.2, .8, 1200)), (.64, .7, s.silver(r, .7, 15, .9)), (.86, .75, b), (1.35, .4, modal(r, 'blade', 523, .5, 0))), r, .32, .5)


class vishap:
    """The dragon asleep at the spring. You hear water before you hear her: it runs, it drips, it breathes in. Then the ground
    lets go. Her voice is low and hollow, sung through a cave."""

    def moan(s, r, d, *f0, vowel=(('m', 0), ('o', .3), ('a', .6), ('u', 1))): return hollow(voice(r, d, curve(d, *f0), vowel, 1.9, .35, .3, .3, .2, 21, 1.2, .025), (330, 610, 1150), .02, .8)
    def drip(s, r, n, d): return norm(scatter(r, d, n, lambda q: bubble(q, q.uniform(620, 1500), .06), lambda u: 1 - .6 * u))

    def strike(s, r, v):
        return hall_(mix((0, 1.1, crack(r, 1000 + 150 * v, .04, .9)), (0, .5, thump(r, 105, .15, 2, .6, 1500)), (.006, .9, splash(r, .34, 2300 + 300 * v, 14)), (.02, .8, s.moan(r, .32, (0, 150 + 25 * v), (.3, 200 + 25 * v), (1, 110)) * env(.32, .015, .06, 1.6))), r, .16)

    def hit(s, r, v):
        return mix((0, 1, slap(r, .10, 800 + 120 * v, .6)), (0, .45, thump(r, 112, .12, 1.8, .5, 1300)), (.015, .8, s.moan(r, .28, (0, 230 - 40 * v), (.2, 250 - 40 * v), (1, 140), vowel=(('a', 0), ('o', 1))) * env(.28, .01, .04, 1.7)), (.03, .4, s.drip(r, 6, .22)))

    def cast(s, r):
        L = CAST['vishap']; suck = draw_in(wash(r, L, 500, 2400, 300, .25)); wave = wash(r, 1.15, 1500, 4200, 350, .12)
        low = rumble(r, 1.3, 150) * swell(1.3, .5, 1.4, 1.4)
        return hall_(mix((0, .7, suck), (0, .5, bubbles(r, L, 22, 260, 900, lambda u: .3 + .7 * u)), (.04, .6, s.moan(r, L + .5, (0, 82), (.45, 120), (.6, 165), (1, 88)) * swell(L + .5, .58, 1.4, 1.4)), (L, 1.5, thump(r, 72, .4, 2.6, .8, 1900)), (L, 1.2, splash(r, .55, 3000, 40)), (L + .02, 1.05, wave), (L - .2, .6, low), (L + .5, .5, s.drip(r, 16, .8))), r, .3, .45)

    def death(s, r):
        song = s.moan(r, 1.25, (0, 210), (.15, 235), (.5, 160), (1, 78)) * env(1.25, .02, .45, 1.5)
        return hall_(mix((0, .8, crack(r, 900, .05, .9)), (0, .95, song), (.55, .9, thump(r, 78, .34, 2.2, .7, 1200)), (.57, .9, splash(r, .6, 2100, 30)), (.75, .6, wash(r, .95, 900, 1700, 260, .2)), (1.05, .8, s.drip(r, 9, .75)), (1.7, .6, bubble(r, 720, .1))), r, .36, .6)


class tepegoz:
    """A giant with a shepherd's lungs and an empty stomach. The voice comes from the belly and arrives late. He eats two a day,
    and you hear it. Blinded, he bellows for the one who did it."""

    def bull(s, r, d, *f0, vowel=(('u', 0), ('o', .2), ('a', .55), ('o', 1)), growl=.35): return voice(r, d, curve(d, *f0), vowel, 1.75, .6, .55, .22, growl, 25, 1.15, .025)
    def fist(s, r, v=0): return mix((0, 1, thump(r, 84 - 6 * v, .22, 2.3, .9, 1700)), (0, 1.1, slap(r, .08, 620 + 90 * v, 0)), (0, .6, modal(r, 'wood', 270 + 40 * v, .07)))

    def strike(s, r, v):
        return hall_(mix((0, 1.3, s.fist(r, v)), (0, .7, crack(r, 900, .04, .8)), (.03, .75, s.bull(r, .34, (0, 120 + 18 * v), (.25, 175 + 20 * v), (1, 92), growl=.5) * env(.34, .015, .06, 1.6))), r, .14)

    def hit(s, r, v):
        return mix((0, 1, slap(r, .09, 560 + 80 * v, .1)), (0, .5, thump(r, 98, .14, 1.9, .5, 1200)), (.02, .85, s.bull(r, .30, (0, 165 - 25 * v), (.2, 180 - 25 * v), (1, 105), vowel=(('o', 0), ('a', .3), ('m', 1)), growl=.2) * env(.30, .012, .05, 1.7)))

    def cast(s, r):
        L = CAST['tepegoz']; tummy = hollow(rumble(r, L, 200), (190, 330, 470), .05, .3) * tremble(np.ones(n_(L)), curve(L, (0, 9), (1, 17)), .8)
        chew = mix(*[(t, g, mix((0, 1, crack(r, r.uniform(700, 1300), .045, .9)), (0, .8, slap(r, .09, 520, .7)), (.01, .6, modal(r, 'bone', r.uniform(420, 640), .05)))) for t, g in ((L + .40, 1.), (L + .58, .7), (L + .74, .5))])
        return hall_(mix((0, .6, norm(tummy)), (.05, .55, s.bull(r, L, (0, 85), (1, 130), vowel=(('m', 0), ('o', 1)), growl=.6) * np.linspace(.2, 1, n_(L))), (L, 1.7, s.fist(r)), (L, 1., crack(r, 1000, .06, .9)), (L + .04, .8, s.bull(r, .36, (0, 140), (.3, 210), (1, 120)) * env(.36, .02, .1, 1.5)), (L + .38, .95, chew), (L + .92, .8, gulp(r, .24, 480, .8)), (L + 1.08, .5, s.bull(r, .34, (0, 105), (1, 78), vowel=(('a', 0), ('m', 1)), growl=.5) * env(.34, .03, .1, 1.5))), r, .2, .3)

    def death(s, r):
        roar = s.bull(r, .98, (0, 170), (.12, 250), (.45, 215), (1, 90), growl=.45) * env(.98, .015, .42, 1.4)
        return hall_(mix((0, 1, crack(r, 1500, .05, .7)), (0, 1.05, roar), (.32, .5, s.fist(r)), (.52, .45, s.fist(r, 1)), (1.02, 1.9, thump(r, 58, .5, 2.6, .9, 1300)), (1.02, .9, slap(r, .16, 420, 0)), (1.05, .7, scatter(r, .6, 22, lambda q: modal(q, 'stone', q.uniform(330, 900), .06), lambda u: (1 - u) ** 2)), (1.36, .6, s.bull(r, .5, (0, 92), (1, 66), vowel=(('o', 0), ('m', 1)), growl=.7) * env(.5, .06, .1, 1.6))), r, .24, .35)


class ullikummi:
    """Basalt that does not know it is alive. He has no voice, because he cannot hear one. He grinds, he groans as he grows, and he
    rings like an anvil when struck. At the end the old copper blade that once cut heaven from earth goes through his feet."""

    def grind(s, r, d, a, b, notes=(260, 430, 760, 1300)): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .5), 3800) + .02 * pink(r, d), notes, .03, .25)
    def block(s, r, f=300, ring=.10): return mix((0, 1, modal(r, 'stone', f, ring, .5)), (0, .5, modal(r, 'stone', f * 1.48, ring * .8, .2)))
    def chips(s, r, d, n, lo=500, hi=1900): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(lo), np.log(hi))), q.uniform(.03, .07), .3), lambda u: (1 - u) ** 1.6))

    def strike(s, r, v):
        return hall_(mix((0, 1.2, thump(r, 72 - 5 * v, .28, 2.5, .8, 1500)), (0, 1.3, s.block(r, 330 + 60 * v, .14)), (0, .8, crack(r, 1100, .045, .5)), (.03, .6, s.chips(r, .34, 10)), (.05, .5, s.grind(r, .32, 70, 26) * env(.32, .02, .08, 1.6))), r, .2)

    def hit(s, r, v):
        return mix((0, 1.2, s.block(r, 460 + 90 * v, .12)), (0, .6, crack(r, 1900 - 300 * v, .03, 0)), (0, .4, thump(r, 108, .12, 1.8, .4, 1200)), (.02, .7, s.chips(r, .32, 9, 800, 2600)))

    def cast(s, r):
        L = CAST['ullikummi']; up = np.linspace(.15, 1, n_(L)) ** 1.4
        rise = mix(*[(t, g, mix((0, 1, s.block(r, f, .16)), (0, .6, thump(r, 80, .2, 2.2, .7, 1300)))) for t, g, f in ((L, 1.5, 262), (L + .17, 1., 311), (L + .33, .85, 370), (L + .50, .7, 415))])
        return hall_(mix((0, .8, s.grind(r, L, 18, 60) * up), (0, .7, rumble(r, 1.6, 170) * swell(1.6, .4, 1.2, 1.5)), (L, 1.3, thump(r, 60, .5, 2.6, .8, 1600)), (L, 1., crack(r, 900, .06, .8)), rise, (L + .04, .7, s.grind(r, .85, 58, 20) * env(.85, .03, .4, 1.4)), (L + .05, .55, s.chips(r, .8, 24)), (L + .1, .35, choir(r, .95, (98, 147), 'u', 1.7, .3) * swell(.95, .45, 1.3, 1.5))), r, .3, .5)

    def death(s, r):
        blade = mix((0, 1, modal(r, 'blade', 392, .75, .6, .01)), (0, .7, modal(r, 'bronze', 587, .5, .2, .01)))
        fall = mix(*[(t, g, mix((0, 1, thump(r, 64, .3, 2.4, .9, 1300)), (0, .8, s.block(r, r.uniform(230, 420), .13)))) for t, g in ((.88, 1.7), (1.0, .7), (1.13, .55), (1.31, .4))])
        return hall_(mix((0, 1.2, blade), (0, 1, crack(r, 2200, .04, 0)), (.14, .75, s.grind(r, .72, 24, 95) * np.linspace(.2, 1, n_(.72))), (.3, .5, rumble(r, 1.4, 160) * swell(1.4, .42, 1.3, 1.5)), fall, (.9, .9, s.chips(r, .95, 34, 380, 1600))), r, .3, .55)


class gallu:
    """An officer of the dead. Clay that walks: a dry scrape and a dull knock, and behind the pressed eyes several low voices that say
    the same thing at the same time. No breath in it, because he takes none. He is never angry. He goes back to mud."""

    def many(s, r, d, *f0, vowel=(('o', 0), ('u', 1))): return norm(fit(mix(*[(i * .013, g, voice(r, d - .04, curve(d - .04, *[(u, f * k) for u, f in f0]), vowel, 1.12, .34, .30, .05, .10, 26, 1.7, .006)) for i, (k, g) in enumerate(((1, 1.), (.749, .8), (1.189, .5)))]), d))
    def pot(s, r, f=240, ring=.07): return mix((0, 1, modal(r, 'stone', f, ring, .6)), (0, .45, modal(r, 'bone', f * 1.9, ring * .6, .3)))
    def scrape(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .6), 3000), (310, 720, 1500), .02, .3)
    def crumble(s, r, d, n, lo=420, hi=1700): return norm(scatter(r, d, n, lambda q: s.pot(q, np.exp(q.uniform(np.log(lo), np.log(hi))), q.uniform(.02, .05)), lambda u: (1 - u) ** 1.4))
    def rings(s, r, d, n): return norm(scatter(r, d, n, lambda q: s.pot(q, q.choice([610, 700, 815, 930]), .05), lambda u: 1 - u * .5))

    def strike(s, r, v):
        return hall_(mix((0, 1.2, thump(r, 88 + 8 * v, .16, 1.9, .7, 1400)), (0, 1.3, s.pot(r, 230 + 50 * v, .09)), (0, .8, crack(r, 1500, .035, .5)), (.01, .7, s.scrape(r, .24, 170, 60) * env(.24, .004, .05, 1.8)), (.04, .5, s.rings(r, .26, 5))), r, .14)

    def hit(s, r, v):
        return mix((0, 1.2, s.pot(r, 330 + 90 * v, .08)), (0, .7, crack(r, 2100 - 400 * v, .03, .2)), (.015, .8, s.crumble(r, .30, 11)), (.02, .45, s.many(r, .24, (0, 132 - 16 * v), (1, 96)) * env(.24, .01, .04, 1.8)))

    def cast(s, r):
        L = CAST['gallu']; up = np.linspace(.1, 1, n_(L)) ** 1.6
        call = s.many(r, L + .05, (0, 92), (.7, 98), (1, 123), vowel=(('m', 0), ('o', .5), ('a', 1))) * env(L + .05, .08, L * .8, 1.2)
        close = mix(*[(L + t, g, mix((0, 1, crack(r, 1800, .03, .4)), (0, .9, modal(r, 'bone', f, .05, .5)))) for t, g, f in ((0, 1.2, 330), (.035, .8, 410), (.075, .9, 370), (.12, .6, 480), (.17, .5, 440))])   # the reeds, one after another
        return hall_(mix((0, .9, call), (0, .45, s.scrape(r, L, 40, 210) * up), (L, 1.3, thump(r, 70, .32, 2.3, .8, 1500)), (0, 1.2, close), (L + .05, .7, s.rings(r, .55, 13)), (L + .16, .75, s.many(r, .7, (0, 104), (.3, 98), (1, 78), vowel=(('a', 0), ('o', .4), ('m', 1))) * env(.7, .03, .3, 1.5))), r, .3, .5)

    def death(s, r):
        out = s.many(r, 1.05, (0, 118), (.2, 110), (1, 52), vowel=(('a', 0), ('o', .5), ('u', 1))) * env(1.05, .015, .4, 1.4)
        fall = mix(*[(t, g, mix((0, 1, thump(r, 74, .24, 2.1, .8, 1100)), (0, .7, s.pot(r, f, .08)))) for t, g, f in ((.52, .8, 260), (1.16, 1.5, 190), (1.28, .6, 300))])
        return hall_(mix((0, .9, crack(r, 1400, .04, .7)), (0, .9, out), fall, (.55, .5, s.scrape(r, .6, 120, 30)), (1.18, .9, s.crumble(r, .75, 34)), (1.2, .35, rumble(r, .7, 150) * env(.7, .02, .2, 1.6))), r, .28, .5)


class asag:
    """The sickness in the mountain. Boulders grinding on wet boulders, water hissing off them, and a throat as wide as a valley that has
    only ever had other stones to talk to. His children answer him: small quick knocks, all round."""

    def grind(s, r, d, a, b): return hollow(lp(slips(r, d, curve(d, (0, a), (1, b)), .7), 2600) + .03 * pink(r, d), (150, 260, 520, 980), .04, .3)
    def rock(s, r, f=180, ring=.10): return mix((0, 1, modal(r, 'stone', f, ring, .7)), (0, .6, modal(r, 'stone', f * 1.37, ring * .8, .4)), (0, .5, thump(r, f * .45, ring * 1.6, 2., .6, 1100)))
    def steam(s, r, d, f=4200): return hiss(r, d, curve(d, (0, f), (.3, f * 1.15), (1, f * .6)), .8, .2, 23)
    def maw(s, r, d, *f0, vowel=(('u', 0), ('o', .4), ('a', 1))): return voice(r, d, curve(d, *f0), vowel, 1.9, .75, .5, .25, .55, 17, 1.8, .03)
    def small(s, r, d, n): return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(700), np.log(2300))), q.uniform(.025, .06), .4), lambda u: (1 - u) ** 1.2))

    def strike(s, r, v):
        return hall_(mix((0, 1.6, s.rock(r, 150 + 30 * v, .15)), (0, .9, thump(r, 58, .34, 2.5, .8, 1300)), (0, .7, crack(r, 1000, .05, .7)), (.03, .8, s.small(r, .34, 12)), (.02, .45, s.steam(r, .34) * env(.34, .01, .06, 1.8)), (.03, .5, s.grind(r, .30, 60, 24) * env(.30, .01, .06, 1.7))), r, .2, .4)

    def hit(s, r, v):
        return mix((0, 1.3, s.rock(r, 240 + 70 * v, .10)), (0, .5, crack(r, 1500, .03, .3)), (.02, .7, s.small(r, .30, 10)), (.02, .55, s.steam(r, .28, 4800 - 700 * v) * env(.28, .008, .04, 2)), (.02, .5, s.maw(r, .26, (0, 78 - 10 * v), (1, 52)) * env(.26, .01, .05, 1.8)))

    def cast(s, r):
        L = CAST['asag']; up = np.linspace(.1, 1, n_(L)) ** 1.4
        rain = mix(*[(L + t, g, s.rock(r, f, .13)) for t, g, f in ((0, 1.7, 130), (.11, .9, 210), (.19, 1.1, 165), (.31, .7, 250), (.42, .8, 190), (.58, .45, 280))])
        return hall_(mix((0, 1., s.maw(r, L + .1, (0, 48), (.6, 58), (1, 84)) * env(L + .1, .1, L * .8, 1.2)), (0, .6, s.grind(r, L, 16, 70) * up), (0, .5, s.steam(r, L) * up), (L, 1.2, thump(r, 48, .5, 2.7, .8, 1200)), (0, 1., rain), (L + .05, .8, s.small(r, .95, 36)), (L, .5, rumble(r, 1.0, 130) * env(1.0, .01, .3, 1.5))), r, .3, .6)

    def death(s, r):
        fall = mix(*[(t, g, s.rock(r, f, .15)) for t, g, f in ((.34, .7, 220), (.62, .9, 180), (.80, 1.1, 150), (.98, 1.6, 115), (1.12, .8, 200), (1.27, .6, 260), (1.45, .4, 310))])
        return hall_(mix((0, 1., s.maw(r, .95, (0, 88), (.2, 80), (1, 34), vowel=(('a', 0), ('o', .5), ('u', 1))) * env(.95, .015, .35, 1.4)), (0, .8, crack(r, 800, .06, .9)), (.1, .5, s.grind(r, .9, 70, 20)), (0, 1., fall), (.98, .7, thump(r, 46, .5, 2.6, .8, 1000)), (.7, .7, s.steam(r, 1.2, 3800) * swell(1.2, .3, 1.2, 1.6)), (1.0, .8, s.small(r, .9, 40))), r, .3, .6)


def hall_(x, r, wet=.2, size=.3): return room(x, r, wet, size, 4200)
CAST.update(shahmaran=.56, karakoncolos=.55, twineagle=.58, vishap=.60, tepegoz=.48, ullikummi=.62, gallu=.75, asag=.80)     # seconds into each spell when it lands
OURS = {c: globals()[c] for c in ('shahmaran', 'karakoncolos', 'twineagle', 'vishap', 'tepegoz', 'ullikummi', 'gallu', 'asag') if not WHO or c in WHO}
CAST.update(shahmaran=.56, karakoncolos=.55, twineagle=.58, vishap=.60, tepegoz=.48, ullikummi=.62)     # seconds into each spell when it lands
EXTRA = []      # a champion made since has a file of its own in voices/, so builders do not meet in this one
for f in sorted(os.listdir(os.path.join(HERE, 'voices'))):
    if f.endswith('.py'): exec(compile(open(os.path.join(HERE, 'voices', f)).read(), f, 'exec'))
OURS = {c: globals()[c] for c in ('shahmaran', 'karakoncolos', 'twineagle', 'vishap', 'tepegoz', 'ullikummi', *EXTRA) if not WHO or c in WHO}
others = {c: {p: print_of(x) for p, x in render(c, k).items()} for c, k in books().items()}
for cid, cls in OURS.items():
    parts = render(cid, cls); at = .05; line = [np.zeros(n_(at))]; entry = {}
    for p, x in parts.items():
        kind = p.rstrip('01'); S = np.abs(np.fft.rfft(x)) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR); top = np.argmax(np.convolve(x ** 2, np.ones(n_(.02)), 'same')) / SR
        near = min((apart(print_of(x), o[q]), c) for c, o in others.items() for q in o if q.rstrip('01') == kind)
        print(f'{cid} {p:8} {len(x) / SR:.2f}s  loudest {top:.2f}  above 300 Hz {S[f > 300].sum() / S.sum():.0%}  nearest {near[1]} {near[0]:.1f} (6 or more is its own)')
        entry[p] = [round(at, 4), round(len(x) / SR, 4)]; line += [x, np.zeros(n_(GAP))]; at = sum(map(len, line)) / SR
    entry['lands'] = CAST[cid]; tmp = f'/tmp/{cid}.wav'; wav(tmp, np.concatenate(line))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-c:a', 'libmp3lame', '-b:a', '64k', '-ac', '1', '-map_metadata', '-1', os.path.join(HERE, f'../sounds/{cid}.mp3')], check=True); os.remove(tmp)
    print(json.dumps(entry, separators=(',', ':')))
