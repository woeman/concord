"""A small court that uses every part of the kit. For testing the kit; not a place in the game."""
from place import *
s = Place('sample', sun=(.72, .58, .36), sky=dict(top='#4f92d6', low='#dbe8ee', ground='#8a7a58', light=.75, cloud=.5))
s.mat.update(wall=mats.stone('wall', '#dcc79c'), fine=mats.stone('fine', '#e6d7b4', blocks=(1.2, .6), vary=.14), lime=mats.plaster('lime', '#e6d9bd', chips='#b98a5c'), floor=mats.paving('floor', '#d8c49a', dusty=.4), flags=mats.paving('flags', '#c4b088', size=(.9, .9), wild=True), soil=mats.earth('soil', '#c2a06a', '#9a7a4c', grass='#93a865', grow=.55), cliff=mats.rock('cliff', ['#e3cda0', '#c79f6e', '#d8bb8a', '#b3623f'], dust='#a8a468'), beam=mats.wood('beam', '#8a6a44', along='x'), red=mats.cloth('red', ['#a8322a', '#c9a566', '#a8322a', '#2c2030']), roof=mats.tiles('roof', '#b5603a'))
with s.on('floor'): s.prism([(-8, -8), (8, -8), (8, 8), (-8, 8)], -.5, .5, 'flags', top='floor')
for a in range(0, 360, 45):
    t = a * pi / 180; x, y = sin(t) * 13, cos(t) * 13
    s.lathe(x, y, 0, [(.75, 0), (.75, .25), (.55, .35), (.5, .5), (.44, 4.2), (.55, 4.3), (.7, 4.6), (.7, 4.8)], 20, 'fine'); s.fire(x * .75, y * .75, 1.25, .6); s.box(x * .75, y * .75, 0, .5, .5, 1.1, 'wall', bev=.05)
with s.at(0, 15, 0): s.slab(rect(-9, 0, 9, 5), [arch(2.4, 2, 3.4)], 1.2, 'wall'); s.box(0, .6, 5, 18.4, 1.5, .4, 'fine', bev=.08); s.banner((-3.6, -.1, 4.4), (-2.2, -.1, 4.4), 3, ['#a8322a'], mark='bull', shape='tail'); s.banner((2.2, -.1, 4.4), (3.6, -.1, 4.4), 3, ['#a8322a', '#2c2030'], mark='star')
s.box(-15, 4, 0, 5, 6, 3.4, 'lime', top='lime'); s.box(-15, 4, 3.4, 5.4, 6.4, .3, 'beam'); 
def h(x, y): r = math.hypot(x, y); k = min(1, max(0, (r - 22) / 60)); return -.06 - .25 * min(1, max(0, (r - 12) / 10)) + k * k * 26 * (.5 + fbm(x * .02, y * .02, 0, 3)) + .25 * fbm(x * .15, y * .15) * min(1, r / 20)
s.land(h, lambda x, y, z: (1, 1, 1) if z < 6 else (.9, .85, .8), 'soil', r0=7.6)
for i in range(14): a = i * .45; r = 17 + 6 * rnd(i); s.plant(['olive', 'almond', 'palm', 'cypress', 'acacia', 'oak', 'fig'][i % 7], sin(a) * r, cos(a) * r, -.3)
for i in range(160): a = i * 2.4; r = 9 + 12 * rnd(i, 2); s.plant(['grass', 'flowers', 'wheat', 'shrub'][i % 4], sin(a) * r, cos(a) * r, -.15)
def man(m): m.lathe(0, 0, 0, [(.2, 0), (.19, .3), (.15, .62), (.19, .78), (.09, .84), (.06, .88)], 10, '#ffffff'); m.lathe(0, 0, .86, [(.05, 0), (.09, .06), (.09, .13), (.05, .19), (0, .2)], 8, '#9a6a48')
s.live('man', man); [s.put('man', 9 + .5 * (i % 2), -4 + i * 1.1, 0, pi / 2, 1, ['#a8322a', '#2f5d8a', '#e2d0a8'][i % 3], sway=1) for i in range(8)]
s.water([(-12, -12), (-9, -12), (-9, -9), (-12, -9)], .1); s.smoke(14, 9, 0); s.birds(0, 10, 12); s.motes()
s.view('From the wall', (0, 0, 1), 2.4, .3, 16); s.view('Low', (0, 2, 1.5), .5, .12, 14); s.finish()
