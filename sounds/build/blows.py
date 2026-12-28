"""Cuts and layers the sounds of the fights out of real recordings:  python3 sounds/build/blows.py <folder of recordings> [--parts folder]
Nothing here is drawn by a computer. Every sound is two to five recordings laid on one another so that they strike on the same moment, as film
sound is made: a crack, the flesh or the metal, and a weight under it. The recordings, who made them and their licences are in sounds/SOURCES.md.
Writes sounds/blows.mp3, field.mp3 and index.js. Needs numpy, scipy and ffmpeg."""
import sys, os, subprocess, functools
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
SR = 44100
REC = sys.argv[1]; HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = sys.argv[sys.argv.index('--parts') + 1] if '--parts' in sys.argv else None
n_ = lambda s: int(round(s * SR))

@functools.lru_cache(None)
def rec(name):
    f = next(os.path.join(REC, x) for x in sorted(os.listdir(REC)) if x.split('.')[0] == name or x.startswith(name + '_'))
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
    return np.concatenate([np.zeros(n_(.03)), hp(x, 28), np.zeros(n_(.05))])

def _f(x, f, kind, order): return sosfilt(butter(order, np.array(f) / (SR / 2), kind, output='sos'), x)
def hp(x, f, o=2): return _f(x, f, 'high', o)
def lp(x, f, o=2): return _f(x, f, 'low', o)

@functools.lru_cache(None)
def onsets(name, n, apart=.25):
    """The n clearest blows in a recording, in order: moments that rise fast out of near silence."""
    x = rec(name); w = n_(.004); m = len(x) // w; e = np.sqrt(np.mean(x[:m * w].reshape(m, w) ** 2, 1)) + 1e-7
    before = np.array([np.sqrt(np.mean(e[max(0, i - 15):max(1, i - 1)] ** 2)) for i in range(m)]); peak = np.array([e[i:i + 5].max() for i in range(m)])
    score = np.log(peak / before + 1) * peak ** .7; out = []
    for i in np.argsort(-score):
        t = i * .004
        if all(abs(t - u) > apart for u in out): out.append(t)
        if len(out) == n: break
    return sorted(out)

def start(x, t):  # the very first moment of the blow near t
    a = max(0, n_(t - .012)); s = np.abs(x[a:a + n_(.06)]); return max(0, a + int(np.argmax(s > s.max() * .25)) - n_(.0015))

def cut(name, at, long, gain=0, rate=1., low=None, high=None, lead=0., soft=.0015, tail=.6, when=0.):
    """A piece of a recording from a moment (a number of seconds, or 'k/n': the k-th of its n clearest blows). gain in dB against its own loudest 60 ms.
    rate below 1 is slower and deeper. lead keeps that much of what comes before. when lays it that much later."""
    x = rec(name)
    if isinstance(at, str): k, n = map(int, at.split('/')); o = onsets(name, n); at = o[k % len(o)]; s = start(x, at)
    else: s = n_(at + .03)
    s = max(0, s - n_(lead)); y = x[s:s + n_(long * rate)].copy()
    if rate != 1: y = resample_poly(y, 100, int(round(100 * rate)))
    if low: y = lp(y, low)
    if high: y = hp(y, high)
    f = n_(len(y) / SR * tail); y[-f:] *= np.cos(np.linspace(0, np.pi / 2, f)) ** 2; a = max(2, n_(soft)); y[:a] *= np.linspace(0, 1, a)
    w = n_(.06); c = np.cumsum(np.concatenate([[0], y ** 2])); y = y / (np.sqrt(max((c[w:] - c[:-w]).max() if len(y) > w else c[-1], 1e-9) / w)) * 10 ** (gain / 20)
    return np.concatenate([np.zeros(n_(when)), y])

def lay(*ys):
    out = np.zeros(max(map(len, ys)))
    for y in ys: out[:len(y)] += y
    return out

R = np.random.default_rng(5); _h = R.standard_normal(n_(.9)) * np.exp(-np.arange(n_(.9)) / n_(.17)); _h[:n_(.011)] = 0; HALL = lp(hp(_h, 240), 4200); HALL /= np.sqrt(np.sum(HALL ** 2))
def room(x, wet=.16): return np.concatenate([x, np.zeros(n_(.35))]) + wet * fftconvolve(np.concatenate([x, np.zeros(n_(.35))]), HALL)[:len(x) + n_(.35)]  # the air of a stone court around it

def kweigh(x): return hp(x, 60) + .58 * hp(x, 1700)
def loud(x):
    k = kweigh(np.concatenate([x, np.zeros(n_(.1))])) ** 2; w = n_(.12); c = np.cumsum(np.concatenate([[0], k])); return 10 * np.log10(np.max(c[w:] - c[:-w]) / w + 1e-12)
def master(x, level, long, blow=0, drive=1.15):
    """Trims it and brings it to its loudness. blow: where in it something is struck, or None for a voice. The first instant of a blow stands clear
    of what follows, and what follows dies away: pressed flat, a blow is only a hiss."""
    x = hp(x, 34); x = x / np.abs(x).max(); w = n_(.012); e = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, 'same')) + 1e-4
    x = x * (np.maximum(e, .03) / e.max()) ** (-.14 if blow is None else .12)
    if blow is not None:
        s = np.arange(len(x)) / SR - blow; x = x * np.where(s < 0, .8, (1 + .7 * np.exp(-np.maximum(s, 0) / .014)) * (.3 + .7 * np.exp(-np.maximum(s, 0) / (long * .28))))
    x = np.tanh(drive * x / np.abs(x).max()) / np.tanh(drive)
    x = x[:n_(long)]; live = np.flatnonzero(np.abs(x) > .006); x = x[:live[-1] + 1]; f = n_(min(.12, len(x) / SR * .4)); x[-f:] *= np.linspace(1, 0, f) ** 1.5
    for _ in range(5):
        x = x * 10 ** ((level - loud(x)) / 20)
        if np.abs(x).max() > .89: x = np.tanh(x / .89) * .89
    return x

# ---------- what they are cut from ----------
body = lambda i: f'wet_towel_on_body-{[1, 3, 7, 8, 9, 12, 14, 16, 18, 20, 23, 25, 28, 31, 33, 36, 38, 40][i % 18]:02d}'   # a wet cloth on a bare back: real flesh being struck
slap = lambda i: f'wet_towel_on_floor-{1 + i % 9:02d}'
def meat(i, g=0, long=.24, **k): return cut(body(i), '0/1', long, g, **k)
def weight(i, g=0, long=.3): return [lambda: cut('504626', '0/1', long, g, rate=.9 + .05 * (i % 4), low=900), lambda: cut('346694', '0/1', long, g, rate=1.05 + .06 * (i % 3)), lambda: cut('259542', f'{i}/8', long, g, rate=.95, low=700), lambda: cut('483272', f'{i}/4', long, g, rate=.85, low=600)][i % 4]()
def punch(i, g=0, long=.35, **k): return cut('483272', f'{i}/4', long, g, **k)
def stab(i, g=0, **k): return cut('259542', f'{i}/8', .22, g, **k)
def bone(i, g=0, **k): return cut(['474003', '211606'][i % 2], f'{i}/{[8, 14][i % 2]}', .16, g, **k)
def wet(i, g=0, long=.28, **k): return cut(['504615', '383110', '563491'][i % 3], ['0/1', f'{i}/9', .05][i % 3], long, g, high=[None, None, 90][i % 3], **k)
STEEL = ['axe-norse-sword-blade-on-blade', 'mace-norse-sword-blade', 'sabre-norse-sword-blade-on-blade', 'mace-sabre-blade', 'seax-norse-sword-blade-on-blade', 'mace-axe-blade-and-haft', 'axe-spear-blade-on-blade']
HAFT = ['mace-spear-haft', 'axe-spear-haft-on-haft', 'spear-spear-haft-on-haft']
def steel(i, g=0, long=.5, **k): return cut(STEEL[i % 7], f'{i}/8', long, g, **k)
def haft(i, g=0, long=.25, **k): return cut(HAFT[i % 3], f'{i}/7', long, g, **k)
def film_steel(i, g=0, long=.4, **k): return cut('481962', f'{i}/16', long, g, **k)
def stone(i, g=0, long=.6, **k): return cut('675741', f'{i}/5', long, g, **k)
def chip(i, g=0, long=.35, **k): return cut(f'bfh1_rock_{["breaking_01", "falling_01", "breaking_02", "falling_03", "falling_07", "falling_08"][i % 6]}', '0/1', long, g, **k)
def bang(i, g=0, long=.6, **k): return cut(f'cannon_0{1 + i % 5}', '0/1', long, g, **k)
def deep(i, g=0, long=.8, **k): return cut(['cannon_hit_1', 'cannon_fire_1', 'cannon_hit_ship_short'][i % 3], '0/1', long, g, **k)
def crack(i, g=0, long=.3, **k): return cut(['438637', '479926'][i % 2], f'{i}/6', long, g, **k)
def water(i, g=0, long=.6, **k): return cut(f'splash_{[1, 2, 5, 6, 8, 10, 12][i % 7]:02d}', '0/1', long, g, **k)
def tumble(i, g=0, long=.45, **k): return cut('266346', f'{i}/9', long, g, **k)
def gear(i, g=0, long=.35, at=None, **k): return cut('481932', 2.1 + 3.17 * i if at is None else at, long, g, soft=.02, **k)

# ---------- voices: beasts, cut where they open their mouths ----------
VOICE = {  # name: [(recording, second, how long, how deep)] for a cry; the falls take the same beasts lower and longer
    'lion': [('675437', 3.6, .9, .92), ('675442', .3, 1.0, .9), ('675442', 10.05, 1.0, .85), ('675451', 6.0, .9, .85)],
    'beast': [('479825', .35, 1.0, .8), ('479825', 3.1, 1.0, .75), ('479825', 6.95, 1.0, .7), ('675447', 5., .9, .8)],
    'giant': [('troll-roars_0', 1.86, 1.0, .9), ('troll-roars_0', 5.35, 1.0, .85), ('troll-roars_0', 7.1, 1.2, .9), ('monster_roar', .15, 1.2, 1.2)],
    'dragon': [('675517', 1.0, 1.0, .9), ('675517', 46., 1.0, .85), ('675517', 87.2, 1.0, .9), ('675519', .27, 1.1, .9)],
    'snake': [('437957', 5.2, .9, 1.05), ('437957', 9.2, .9, 1.), ('437957', 20., .9, .95)],
    'bird': [('583615', 2.42, .8, .72), ('583615', 2.42, .9, .6), ('675504', 3., .8, .7), ('675504', 31., .8, .65)],
    'demon': [('675523', 4., 1.0, .75), ('675523', 21., 1.0, .7), ('675504', 12., .9, .55), ('675502', 11.2, 1.1, .8)],
    'bull': [('507467', 1.45, 1.0, .85), ('507467', 3.3, 1.1, .75), ('527845', .1, .9, .62)],
    'spirit': [('438866', 5., 1.2, 1.5), ('438866', 14., 1.2, 1.3), ('438866', 24., 1.2, 1.7)],
}
def cry(v, i, g=0, long=None, deeper=1., **k): f, t, d, r = VOICE[v][i % len(VOICE[v])]; return cut(f, t, long or d, g, rate=r * deeper, soft=.025, tail=.45, **k)

# ---------- the blows. LAND: when a spell strikes, after it begins ----------
LAND = .42
def spell(gather, strike): return lay(*gather, *[np.concatenate([np.zeros(n_(LAND)), y]) for y in strike])
def rise(y):  # what gathers before a spell: the recording run backwards, swelling into the blow
    y = y[:n_(LAND)][::-1].copy(); y = np.concatenate([np.zeros(n_(LAND) - len(y)), y]); y *= np.linspace(0, 1, len(y)) ** 1.6; y[-n_(.01):] *= np.linspace(1, 0, n_(.01)); return y

BLOWS = {  # name: (how many, how long, loudness, the recordings laid together for the i-th)
    'claw': (6, 0.54, -15, lambda i: room(lay(meat(i, -4), wet(i, 0, .4), punch(i, -1, .35), weight(i, 0, .4), wet(i + 1, -6, .3, when=.03)), .09)),
    'bite': (6, 0.54, -15, lambda i: room(lay(bone(i, -3), bone(i + 3, -6, when=.05), bone(i + 5, -9, when=.1), wet(i + 1, 0, .4), punch(i + 1, -2, .3), weight(i + 1, -1, .4)), .09)),
    'maul': (6, 0.62, -14, lambda i: room(lay(punch(i, 0, .45), weight(i, 3, .5), meat(i + 2, -10), tumble(i, -3), bang(i, -8, .4, low=700)), .09)),
    'blade': (7, 0.72, -15, lambda i: room(lay(steel(i, -2, .5), film_steel(i, -5), wet(i, -3), meat(i + 7, -4), weight(i + 2, -6)), .09)),
    'pierce': (6, 0.52, -15, lambda i: room(lay(stab(i, 0), cut(['411122', '395373', '385966'][i % 3], '0/1', .3, 0), wet(i + 1, -4), haft(i, -10, .1), weight(i + 3, -5)), .09)),
    'lash': (6, 0.54, -15, lambda i: room(lay(crack(i, 0, .5), meat(i + 9, -11), weight(i, -12)), .09)),
    'stone': (6, 0.72, -14, lambda i: room(lay(stone(i, 0), chip(i, -9), punch(i, -6), weight(i + 1, 1, .5)), .09)),
    'force': (5, 0.72, -15, lambda i: room(lay(bang(i, 0, .6, low=2600), deep(i, -3, .5), cut('479300', 1.2 + 3 * i, .5, -5, soft=.02), weight(i, 1, .5)), .09)),
    'flesh': (6, .28, -20, lambda i: lay(meat(i + 3, 0, .2), tumble(i + 2, -5, .25))),
    'rock': (6, .36, -20, lambda i: lay(chip(i + 1, 0), stone(i + 2, -4, .3))),
    'bronze': (7, .5, -20, lambda i: lay(steel(i + 3, 0, .45, rate=.82), haft(i, -4), weight(i, -9))),
    'scale': (6, .32, -20, lambda i: lay(haft(i, 0, .2, rate=.7), punch(i, -3, .3), weight(i, -3), gear(i, -14, .25))),
    'spirit': (5, .5, -21, lambda i: lay(cut('675835', f'{i}/9', .45, 0), cut('479300', 2.3 + 3 * i, .45, -5, soft=.03, tail=.9), punch(i + 1, -6, .3))),
    'clay': (5, .36, -20, lambda i: lay(cut('438321', f'{i}/7', .35, 0), chip(i, -7), meat(i, -8))),
    'water': (6, .5, -20, lambda i: lay(water(i, 0, .45), cut(slap(i), '0/1', .2, -4))),
    'guard': (6, .7, -16, lambda i: room(lay(steel(i + 2, 0, .6), film_steel(i + 5, -4), haft(i, -4), weight(i, -6)), .12)),  # a blow turned aside
    'big': (6, .8, -12, lambda i: room(lay(punch(i, 0, .4), weight(i, 1, .5), meat(i, -3), bone(i, -8), deep(i, -4, .7), bang(i + 1, -7, .4)))),
    'crit': (6, .95, -11, lambda i: room(lay(steel(i + 1, -4, .6), crack(i, -6, .15), bone(i + 2, -2), bone(i + 5, -6, when=.05), wet(i, -3), punch(i + 1, 0, .4), weight(i + 1, 1, .5), deep(i + 1, -3, .8)), .2)),
    'fall': (6, 1.1, -15, lambda i: room(lay(tumble(i, -2), cut('504626', '0/1', .9, 0, rate=.92 + .04 * (i % 4), when=.03), gear(i, -13, .6), cut(slap(i + 2), '0/1', .3, -6, when=.17 + .02 * (i % 3))), .1)),
    'crash': (4, 1.9, -13, lambda i: room(lay(stone(i, 0, .8), deep(i, 1, 1.4), cut('438321', f'{i}/7', .9, -3, when=.09), cut('438685', [21.4, 25., 29., 33.][i], 1.5, -8, soft=.1, when=.12), weight(i, 0, .5)), .14)),
    'fire_': (4, 1.9, -13, lambda i: room(spell([rise(cut('675519', 3.9 + 5.2 * i, .42, -7))], [cut('675520', [.57, 5.81, 11.45, 16.28][i], 1.35, 0, soft=.004), cut('483323', 9. + 11 * i, 1.4, -5, soft=.02), cut('675519', 14.5 + 5.4 * i, 1.4, -4, soft=.02), bang(i, -5, .4), deep(i, -9, .7)]), .1)),
    'water_': (4, 1.9, -13, lambda i: room(spell([rise(water(i + 3, -9))], [water(i, 1, .8), cut('cannon_miss_1', '0/1', 1.2, 0, rate=.9 + .08 * i), cut('482852', 1. + 2 * i, 1.4, 0, soft=.01), water(i + 2, -3, .7, when=.12), cut(slap(i), '0/1', .3, -4), deep(i, -12, .6)]), .1)),
    'storm_': (4, 2., -12, lambda i: room(spell([rise(cut('486275', 1.6, .42, -9))], [cut('675994', '0/1', 1.3, 0, rate=1. + .09 * i, high=70), cut('486275', '0/1', 1.3, 0, rate=.95 + .1 * i), crack(i, -5, .12), bang(i + 1, -8, .3)]), .08)),
    'wind_': (4, 1.9, -14, lambda i: room(spell([rise(cut('479300', 1. + 4 * i, .42, -4))], [cut('479300', 2.8 + 4 * i, 1.0, 0, soft=.01), cut('675835', f'{i}/9', .4, -3), cut('438866', 4. + 7 * i, 1.4, -2, rate=1.5, soft=.02), bang(i, -5, .4)]), .14)),
    'earth_': (4, 1.9, -12, lambda i: room(spell([rise(cut('438685', 22. + 3 * i, .42, -8))], [stone(i, 0, .8), stone(i + 2, -5, .7, when=.13, rate=.8), cut('438685', 24. + 4 * i, 1.4, -5, soft=.03), chip(i, -5), deep(i, 0, 1.1), weight(i, 0, .5)]), .12)),
    'venom_': (4, 1.7, -14, lambda i: room(spell([rise(cut('437957', 1. + 6 * i, .42, -5))], [cut('437957', 10. + 7 * i, 1.0, -4, soft=.01), wet(i, 0), cut(f'slime_0{2 + i}', '0/1', .5, -2), meat(i, -1), weight(i, -2)]), .08)),
    'light_': (4, 2., -13, lambda i: room(spell([rise(steel(i, -10, .5, high=900))], [cut(['gong_01', 'gong_02'][i % 2], '0/1', 1.1, -1, rate=[1., .9, 1.12, 1.05][i]), steel(i + 2, -3, .7), cut('486275', .8, 1.3, -1, rate=1.1 + .1 * i), bang(i, -4, .4)]), .26)),
    'dark_': (4, 1.9, -13, lambda i: room(spell([rise(cry('demon', i, -6))], [cry('demon', i + 1, -5, 1.2, .8), deep(i, 1, 1.3), bone(i, -5), punch(i, -2), wet(i, -4)]), .2)),
    'meet': (3, 2.6, -13, lambda i: room(lay(cut('675091', [3., 9.5, 16.][i], 2.4, -1, soft=.05), cut('675093', [2., 8., 14.][i], 2.4, -5, soft=.05), *[steel(i + k, -6 - k % 3, .5, when=.35 + .21 * k + .03 * (i + k) % .1) for k in range(7)], punch(i, -3, when=.36), weight(i, 0, .5), deep(i, 0, 1.2, when=.34)), .1)),
}
for v in VOICE:
    BLOWS[v + '_cry'] = (len(VOICE[v]), 1.15, -16, lambda i, v=v: room(cry(v, i), .1))
    BLOWS[v + '_die'] = (3 if len(VOICE[v]) > 2 else 2, 1.5, -16, lambda i, v=v: room(cry(v, i + 1, long=1.4, deeper=.82), .12))
FIELD = {
    'battle': (5, 2.4, -13, lambda i: room(lay(cut('479799', [.4, 8.5, 11., 14., 17.][i], .9, -4, soft=.12), cut('675091', 2. + 4 * i, 2.2, -4, soft=.15, when=.2), *[steel(i + k, -5 - k % 3, .5, when=.6 + .19 * k) for k in range(6)], *[punch(i + k, -4, when=.66 + .37 * k) for k in range(3)], weight(i, 0, .5), bang(i, -3, when=.58), deep(i, 0, 1.2, when=.58)), .1)),
    'conquer': (3, 3., -13, lambda i: room(lay(deep(i, 1, 1.6), stone(i, 0), bang(i, -2), cut('438321', [4.4, 8.1, 1.05][i], 1.4, -3, when=.15), cut('438524', 2. + 2 * i, 2.4, -5, soft=.1), cut('675453', 20. + 9 * i, 2.6, -8, soft=.4, when=.3)), .12)),
    'lose': (3, 3., -14, lambda i: room(lay(cut('ship_ram_ship_shortened', .06 + .5 * i, 2.4, 0, soft=.02), stone(i + 1, -1), cut('438321', f'{i}/7', 1., -4, when=.2), cut('675093', 3. + 5 * i, 2.4, -8, soft=.3)), .14)),
    'revolt': (3, 2.4, -14, lambda i: room(lay(cut('675093', 4. + 5 * i, 2.2, -1, soft=.1), *[haft(i + k, -5, when=.2 + .23 * k) for k in range(6)], punch(i, -3, when=.4)), .1)),
    'last': (2, 3.4, -12, lambda i: room(lay(cut('438524', [1.7, 25.3][i], 3.2, 0, soft=.01), deep(i, 1, 1.8), stone(i, -1), cut('675994', '0/1', 2.4, -3, when=.1)), .2)),
}
def build(book, file):
    at, tape, index = .05, [np.zeros(n_(.05))], {}
    for name, (many, long, level, make) in book.items():
        index[name] = []
        for i in range(many):
            x = master(make(i), level, long, None if '_cry' in name or '_die' in name or book is FIELD or name == 'meet' else LAND if name.endswith('_') else 0); index[name].append([round(at, 4), round(len(x) / SR, 4)]); gap = np.zeros(n_(.09)); tape += [x, gap]; at += (len(x) + len(gap)) / SR
            if PARTS: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', f'{PARTS}/{name}{i}.wav'], input=x.astype(np.float32).tobytes(), check=True)
    x = np.concatenate(tape); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '112k', os.path.join(HERE, file)], input=x.astype(np.float32).tobytes(), check=True)
    print(file, f'{len(x) / SR:.0f} s, {os.path.getsize(os.path.join(HERE, file)) / 1e6:.2f} MB, {sum(len(v) for v in index.values())} sounds'); return index
if __name__ == '__main__':
    if PARTS: os.makedirs(PARTS, exist_ok=True)
    say = lambda d: '{\n' + ''.join(f'  {k}: [{",".join(f"[{a},{b}]" for a, b in v)}],\n' for k, v in d.items()) + '}'
    a, b = build(BLOWS, 'blows.mp3'), build(FIELD, 'field.mp3')
    open(os.path.join(HERE, 'index.js'), 'w').write(f'// Written by build/blows.py: where each sound begins in its file, and how long it lasts, in seconds. LAND is when a spell lands.\nexport const LAND = {LAND};\nexport const BLOWS = {say(a)};\nexport const FIELD = {say(b)};\n')
