"""The voices of Concord's champions, drawn with Agora's own workshop (tools/audio/creatures/kit.py): no recordings, no models.
    python3 origins/forge/sounds.py [the Agora folder]
Writes sounds/<id>.mp3 and prints the line for champions/<id>.js that says where each part begins."""
import sys, os, json, subprocess; sys.dont_write_bytecode = True     # Agora's folder is only read
HERE = os.path.dirname(os.path.abspath(__file__)); AGORA = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '../../../Agora'))
TOOL = os.path.join(AGORA, 'tools/audio/creatures'); sys.path.insert(0, TOOL)
from kit import *
from beasts import scales, hollow, gulp, draw_in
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


def hall_(x, r, wet=.2, size=.3): return room(x, r, wet, size, 4200)
CAST['shahmaran'] = .56
OURS = {'shahmaran': shahmaran}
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
