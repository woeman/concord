"""Draws the blows heard in Agora's fights, and the battles on Vassalia's map:  python3 sounds/build/blows.py [--reel out.wav]
Writes sounds/blows.mp3, sounds/field.mp3 and sounds/index.js (where each sound begins, how long it lasts, and where it lands).
Nothing here is a recording: it is all drawn from numbers with Agora's own workshop (Agora/tools/audio/creatures/kit.py), which must
lie beside this folder. Needs numpy, scipy and ffmpeg. The same run always gives the same sounds."""
import sys, os, subprocess, wave, zlib, json
HERE = os.path.dirname(os.path.abspath(__file__)); HOME = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HOME, '../../Agora/tools/audio/creatures'))
import numpy as np
from kit import *
u = lambda r, a, b: r.uniform(a, b)


# ---------- the parts blows are made of
def punch(r, f=58, d=.34, k=3.2):      # the weight: a drop that is driven hard, so a laptop can speak it as well
    return norm(drive(thump(r, f, d, 3.4, .55, 1500), k))
def crunch(r, d=.16, n=9, lo=500, hi=2600):
    return norm(scatter(r, d, n, lambda q: crack(q, np.exp(q.uniform(np.log(lo), np.log(hi))), q.uniform(.01, .035), .5)))
def rip(r, d=.17, f0=2200, f1=5200):   # something torn
    return norm(tremble(sweep(noise(r, d), curve(d, (0, f1), (.3, f0), (1, f1 * .6)), 1.1), 95, .8, r, .6) * env(d, .002, d * .35, 1.8))
def slap(r, f=900, d=.07): return norm(bp(noise(r, d), f * .4, f * 2.2) * env(d, .0006, 0, 3))
def chips(r, d=.45, n=16, lo=350, hi=1700):
    return norm(scatter(r, d, n, lambda q: modal(q, 'stone', np.exp(q.uniform(np.log(lo), np.log(hi))), q.uniform(.02, .07)), lambda x: (1 - x) ** 1.4))
def splash(r, d=.5): return norm(mix((0, 1, wash(r, d, 1500, 3800, 500, .08)), (.03, .5, bubbles(r, d * .8, 22))))
def crowd(r, d, n=9, lo=110, hi=210):  # many men shouting
    return norm(sum(np.roll(voice(r, d, curve(d, (0, u(r, lo, hi) * .8), (.3, u(r, lo, hi) * 1.35), (1, u(r, lo, hi) * .8)), (('o', 0), ('a', .35), ('o', 1)), u(r, .85, 1.2), .75, .3, .3), n_(u(r, 0, .1))) for _ in range(n)) * swell(d, .3, .8, 1.3))
def drum(r, f=62, d=.7): return norm(mix((0, 1, drive(thump(r, f, d, 2.1, .5, 700), 3)), (0, .35, modal(r, 'wood', f * 3.1, .16)), (0, .2, slap(r, 1400, .05))))


# ---------- how a champion strikes. Every one starts on the moment it lands
def claw(r, v): return mix((0, .8, rip(r, u(r, .13, .2), u(r, 1700, 2500), u(r, 4200, 6000))), (.045, .55, rip(r, .11, 2600, 6400)), (0, .9, punch(r, u(r, 70, 88), .26)), (.01, .5, slap(r, 1200)))
def bite(r, v): return mix((0, .9, modal(r, 'bone', u(r, 260, 400), .06)), (.028, .8, modal(r, 'bone', u(r, 420, 620), .05)), (.01, 1., crunch(r, u(r, .13, .2), 12)), (0, .85, punch(r, u(r, 62, 78), .27)))
def maul(r, v): return mix((0, 1.1, punch(r, u(r, 46, 60), u(r, .36, .46), 4)), (0, .7, slap(r, u(r, 480, 760), .11)), (.012, .6, crunch(r, .15, 8, 260, 1300)))
def blade(r, v): return mix((0, .5, modal(r, 'blade', u(r, 720, 1150), u(r, .28, .42))), (0, .7, norm(sweep(noise(r, .13), curve(.13, (0, 3200), (1, 8800)), 1.3) * env(.13, .001, .02, 2))), (.012, .7, rip(r, .1, 1500, 3600)), (0, .8, punch(r, u(r, 74, 92), .24)))
def pierce(r, v): return mix((0, .9, crack(r, u(r, 2600, 4200), .035, .7)), (.008, .6, modal(r, 'wood', u(r, 240, 360), .07)), (.004, .7, slap(r, 1500, .06)), (0, .8, punch(r, u(r, 84, 104), .2)), (.02, .25, norm(tremble(sine(u(r, 140, 190), .24), 26, .7) * env(.24, .003, 0, 2.4))))
def lash(r, v): return mix((0, 1., crack(r, u(r, 3200, 5200), .03)), (.004, .8, norm(sweep(noise(r, .1), curve(.1, (0, 7000), (1, 900)), 1) * env(.1, .0006, 0, 2.4))), (.01, .9, slap(r, 1000, .09)), (0, .7, punch(r, u(r, 78, 96), .22)))
def stone(r, v): return mix((0, .9, modal(r, 'stone', u(r, 120, 190), .13)), (0, 1., punch(r, u(r, 44, 56), .42, 4)), (.01, .6, crunch(r, .14, 9, 300, 1600)), (.04, .45, chips(r, u(r, .35, .5), 14)))
def force(r, v):
    d = .3; return mix((0, .7, norm(sine(curve(d, (0, u(r, 900, 1300)), (.25, 260), (1, 90))) * env(d, .001, .02, 2.2))), (0, .7, norm(sweep(noise(r, d), curve(d, (0, 5200), (.4, 900), (1, 300)), 1.2) * env(d, .001, .03, 2.2))), (0, .8, punch(r, u(r, 60, 76), .3)), (.02, .3, shimmer(r, .3, [880, 1175, 1568], .22, 7)))


# ---------- what the blow lands on
def flesh(r, v): return mix((0, 1, slap(r, u(r, 380, 620), .1)), (0, .8, punch(r, u(r, 88, 110), .16)))
def rock(r, v): return mix((0, .9, modal(r, 'stone', u(r, 260, 420), .09)), (.015, .7, chips(r, .32, 10, 600, 2400)))
def bronze(r, v): return mix((0, 1, modal(r, 'bronze', u(r, 280, 470), u(r, .3, .45))), (0, .5, slap(r, 1800, .04)))
def scale(r, v): return mix((0, .9, norm(scatter(r, .16, 14, lambda q: modal(q, 'bone', q.uniform(900, 2100), .02)))), (0, .7, slap(r, 700, .08)))
def spirit(r, v): return mix((0, .9, whoosh(r, .34, 2400, 900, 400, 2.2, .1)), (0, .4, shimmer(r, .3, [660, 990, 1485], .3, 6)), (0, .4, punch(r, 120, .12)))
def clay(r, v): return mix((0, .9, modal(r, 'wood', u(r, 170, 260), .09)), (.004, .7, crack(r, u(r, 1200, 2000), .05, .4)), (.03, .4, chips(r, .25, 8, 300, 900)))
def water(r, v): return splash(r, u(r, .34, .46))


# ---------- weight on top of a great blow, and the edge on a critical one
def big(r, v): return mix((0, 1.1, punch(r, u(r, 38, 48), .62, 5)), (0, .7, slap(r, u(r, 260, 420), .16)), (.02, .5, norm(rumble(r, .6, 150) * env(.6, .01, .05, 2))), (.015, .5, crunch(r, .2, 10, 220, 1200)))
def crit(r, v): return mix((0, 1., crack(r, u(r, 1800, 2600), .06, .8)), (.018, .8, crack(r, u(r, 3000, 5000), .05)), (0, .5, modal(r, 'blade', u(r, 1150, 1700), .55)), (0, 1.1, punch(r, u(r, 40, 50), .5, 5)), (.03, .35, rip(r, .2, 1300, 4800)))
def fall(r, v): return mix((0, 1, punch(r, u(r, 52, 66), .4)), (.13 + .03 * v, .7, punch(r, u(r, 60, 80), .3)), (.02, .5, norm(rumble(r, .7, 240) * env(.7, .02, .05, 2))), (.1, .35, crunch(r, .3, 9, 200, 900)))
def crash(r, v): return mix((0, 1.2, punch(r, u(r, 34, 42), .8, 5)), (.05, .7, norm(rumble(r, 1.2, 170) * env(1.2, .02, .1, 1.8))), (.03, .7, crunch(r, .4, 18, 180, 1300)), (.12, .5, chips(r, .8, 26, 200, 1200)), (.2, .7, punch(r, u(r, 44, 54), .5)))


# ---------- spells. Each gathers, lands at LAND seconds, and rings out
LAND = .42
def spell(r, rise, hit, tail, weight=52):
    pull = norm(fit(rise, LAND) * swell(LAND, .97, 2.4, 1)); return mix((0, .5, pull), (LAND, 1.15, punch(r, weight, .6, 5)), (LAND, .95, hit), (LAND + .03, .6, tail))
def fire_(r, v): return spell(r, sweep(noise(r, LAND), curve(LAND, (0, 300), (1, 2600)), .9), norm(mix((0, 1, norm(lp(noise(r, .5), u(r, 1500, 2400)) * env(.5, .002, .06, 2))), (0, .6, crack(r, 1500, .08)))), norm(fire(r, 1.1, 42) * env(1.1, .01, .25, 1.4)))
def water_(r, v): return spell(r, wash(r, LAND, 300, 1500, 1400, .95), splash(r, .7), norm(mix((0, 1, wash(r, 1.1, 1800, 1400, 250, .06)), (.1, .6, bubbles(r, .9, 40)))), 46)
def storm_(r, v): return spell(r, tremble(hp(noise(r, LAND), 2500), 60, .9, r, .7), norm(mix((0, 1, zap(r, .28, u(r, 90, 140), .9)), (0, 1, crack(r, 2600, .07)), (.04, .7, zap(r, .16, 180)))), thunder(r, 1.3), 42)
def wind_(r, v): return spell(r, sweep(pink(r, LAND), curve(LAND, (0, 250), (1, 1900)), 2.4), whoosh(r, .55, 2800, 1200, 300, 1.1, .06), norm(wind(r, 1.1, 350, 1500, 3.5) * env(1.1, .01, .2, 1.5)), 58)
def earth_(r, v): return spell(r, rumble(r, LAND, 160), norm(mix((0, 1, modal(r, 'stone', u(r, 85, 130), .2)), (0, .9, crunch(r, .3, 20, 180, 1400)))), norm(mix((0, .9, chips(r, 1., 34, 160, 1100)), (0, .8, norm(rumble(r, 1.1, 140) * env(1.1, .01, .1, 1.7))))), 36)
def venom_(r, v): return spell(r, hiss(r, LAND, 4200, 1.4, .5, 38), norm(mix((0, 1, slap(r, 700, .14)), (0, .8, hiss(r, .5, 5200, .9) * env(.5, .002, .08, 2)), (.02, .6, bubbles(r, .3, 16, 250, 900)))), norm(mix((0, .8, hiss(r, .9, 6200, 1.6, .6, 22) * env(.9, .01, .1, 1.6)), (.05, .8, bubbles(r, .8, 34, 200, 800)))), 60)
def light_(r, v): return spell(r, norm(shimmer(r, LAND, [523, 784, 1047], .25, 10, 'glass', lambda x: x)), norm(mix((0, .8, modal(r, 'bell', u(r, 380, 480), .9)), (0, .7, crack(r, 4200, .05)), (0, .5, norm(hp(noise(r, .3), 3500) * env(.3, .001, .02, 2.6))))), norm(mix((0, 1, choir(r, 1.1, [392, 587, 784], 'a') * env(1.1, .03, .3, 1.5)), (0, .5, shimmer(r, 1., [1047, 1568, 2093], .5, 16)))), 54)
def dark_(r, v): return spell(r, backwards(norm(rumble(r, LAND, 320) * env(LAND, .001, 0, 1.4))), norm(mix((0, 1, norm(sine(curve(.6, (0, 340), (.2, 110), (1, 38))) * env(.6, .002, .05, 2))), (0, .7, whoosh(r, .4, 1600, 500, 160, 1.6, .06)))), norm(mix((0, .9, voice(r, 1.1, curve(1.1, (0, 92), (.3, 74), (1, 50)), (('u', 0), ('o', .4), ('u', 1)), 1.9, .7, .8, .4, .5, 19) * env(1.1, .04, .2, 1.5)), (0, .5, norm(rumble(r, 1.1, 120) * env(1.1, .02, .1, 1.6))))), 38)


# ---------- the two sides meet
def meet(r, v): return mix((0, 1.1, drum(r, 50, .8)), (.17, .8, drum(r, 58, .6)), (.34, 1.2, drum(r, 44, 1.)), (.06, .75, crowd(r, 1.35, 9)), (.36, .6, crunch(r, .4, 22, 300, 2400)), (.38, .35, modal(r, 'bronze', u(r, 240, 310), .7)))


# ---------- a battle on the land, seen from above: men, shields, hooves
def melee(r, d, n):
    kinds = (blade, blade, maul, pierce, lash, bronze, bronze); return norm(scatter(r, d, n, lambda q: fit(kinds[q.integers(len(kinds))](q, 0), .4) * q.uniform(.4, 1), lambda x: .35 + .65 * np.sin(np.pi * min(1, x * 1.4 + .15)) if x < .7 else .4))
def hooves(r, d, rate=13): return norm(mix(*[(k / rate + u(r, -.015, .015), u(r, .5, 1), mix((0, 1, thump(r, u(r, 80, 120), .1, 1.8, .4, 600)), (0, .3, crack(r, u(r, 500, 900), .03)))) for k in range(int(d * rate) - 1)]))
def battle(r, v): return mix((0, .7, hooves(r, .7)), (.0, .5, crowd(r, 1.4, 8)), (.34, 1.1, punch(r, 42, .6, 5)), (.32, 1., melee(r, 1.05, 24)), (.5, .5, punch(r, 52, .4)))
def conquer(r, v): return mix((0, 1.2, crash(r, v)), (.05, .6, clay(r, v)), (.18, .8, crowd(r, 1.6, 11, 130, 240)), (.1, .5, melee(r, .5, 9)), (.62, .9, drum(r, 50, .8)), (.98, 1., drum(r, 44, 1.)))
def lose(r, v): return mix((0, 1.1, crash(r, v)), (.1, .5, melee(r, .6, 10)), (.55, .9, drum(r, 46, .9)), (1.15, .9, drum(r, 40, 1.1)), (.3, .4, norm(wind(r, 1.7, 200, 600, 3) * swell(1.7, .4))))
def revolt(r, v): return mix((0, .9, crowd(r, 1.7, 13, 120, 260)), (.25, .5, norm(fire(r, 1.3, 40) * swell(1.3, .4))), (.12, .7, clay(r, 0)), (.42, .8, clay(r, 1)), (.7, .6, crunch(r, .4, 16)))
def last(r, v): return mix(*[(k * .42, 1.1 if k == 3 else .85, drum(r, 44 if k == 3 else 54, 1.1 if k == 3 else .6)) for k in range(4)], (1.3, .6, crowd(r, 1.1, 8)))


# name: (how to draw it, how many of them, how loud in dB, how long at most)
BLOWS = {**{f.__name__: (f, 4, -16., .62) for f in (claw, bite, maul, blade, pierce, lash, stone, force)},
         **{f.__name__: (f, 3, -19., .5) for f in (flesh, rock, bronze, scale, spirit, clay, water)},
         'big': (big, 4, -14.5, .75), 'crit': (crit, 4, -14.5, .8), 'fall': (fall, 3, -16., .9), 'crash': (crash, 3, -14., 1.4),
         **{f.__name__: (f, 2, -14.5, 1.75) for f in (fire_, water_, storm_, wind_, earth_, venom_, light_, dark_)}, 'meet': (meet, 2, -14., 1.7)}
FIELD = {'battle': (battle, 4, -16., 1.7), 'conquer': (conquer, 2, -15., 2.2), 'lose': (lose, 2, -15., 2.3), 'revolt': (revolt, 2, -16., 1.9), 'last': (last, 1, -15., 2.6)}
GAP = .09


def loud(x):                             # the loudest fifth of a second, weighted for the ear
    k = (hp(x, 60) + .58 * hp(x, 1700)) ** 2; w = min(len(k), n_(.2)); c = np.cumsum(np.concatenate([[0], k])); return 10 * np.log10(np.max(c[w:] - c[:-w]) / n_(.2) + 1e-12)
def finish(x, db, most, r):
    x = np.nan_to_num(x)[:n_(most)]; x = drive(norm(x), 1.6)
    x = hp(x, 48); x = x - .62 * lp(x, 85, 1) + .75 * hp(x, 1700, 1); x = norm(x)      # what a laptop cannot play only eats the room; the crack is what cuts through
    x = fit(room(x, r, .1, .22, 3800), min(most, len(x) / SR + .12))
    f = min(len(x) // 3, n_(.14)); x[-f:] *= np.linspace(1, 0, f) ** 1.5; a = n_(.0008); x[:a] *= np.linspace(0, 1, a)
    for _ in range(5):
        x = x * 10 ** ((db - loud(x)) / 20)
        if np.max(np.abs(x)) > .92: x = np.tanh(x / .92) * .92
    return x


def bank(name, book):
    index, parts, at = {}, [np.zeros(n_(.05))], .05
    for k, (make, count, db, most) in book.items():
        index[k] = []
        for v in range(count):
            r = np.random.default_rng(zlib.crc32(f'{k}{v}'.encode())); x = finish(make(r, v), db, most, r)
            index[k].append([round(at, 4), round(len(x) / SR, 4)]); parts += [x, np.zeros(n_(GAP))]; at += (len(x) + n_(GAP)) / SR
    x = np.concatenate(parts); w = os.path.join('/tmp', name + '.wav')
    with wave.open(w, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
    out = os.path.join(HOME, name + '.mp3'); subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', w, '-c:a', 'libmp3lame', '-b:a', '80k', '-ac', '1', out], check=True)
    print(name, round(len(x) / SR, 1), 's', os.path.getsize(out) // 1024, 'KB', 'peak', round(float(np.max(np.abs(x))), 2)); return index


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as p: a, b = p.map(bank, ('blows', 'field'), (BLOWS, FIELD))
    row = lambda o: '{\n' + ''.join(f"  {k}: {json.dumps(v, separators=(',', ':'))},\n" for k, v in o.items()) + '}'
    open(os.path.join(HOME, 'index.js'), 'w').write(f"// Written by build/blows.py: where each sound begins in its file, and how long it lasts, in seconds. LAND is when a spell lands.\nexport const LAND = {LAND};\nexport const BLOWS = {row(a)};\nexport const FIELD = {row(b)};\n")
