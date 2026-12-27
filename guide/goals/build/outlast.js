// Agora: Outlast. Four creatures in one frieze. One after another the others go back into the stone, and leave only the line
// where they stood. Yours is the gold one, still there at the end.
import { T, ss, stone, model } from './kit.js'; import { makeRelief, SIZE } from './relief.js';
const M = '/Agora/bestiary/models/';
// who, how tall, where they stand, which way they face, when they strike (and with what), when they are struck, when they go
const CAST = [
  { id: 'lamassu', tall: .66, x: .03, y: .20, turn: .55, strikes: [[1.5, 'attack']], hurt: [2.5], gone: 2.7 },
  { id: 'kusarikku', tall: .74, x: -.56, y: -.12, turn: .75, strikes: [[.4, 'attack']], hurt: [1.0], gone: 1.2 },
  { id: 'mushussu', tall: .60, x: .56, y: -.14, turn: -.6, strikes: [[.6, 'attack'], [2.9, 'attack']], hurt: [3.7], gone: 3.9 },
  { id: 'anzu', tall: .92, x: .0, y: -.42, turn: .1, strikes: [[2.0, 'attack'], [3.25, 'attack2']], hurt: [], gone: 99, mine: true },
];
export async function make(canvas) {
  const R = makeRelief(T, { w: SIZE, h: SIZE, canvas, stone: await stone(), layers: 4, cracks: '1.2', shape: `
    { float g=q.y-.285-.004*sin(q.x*9.); H+=5.*(1.-ss(-.004,.004,g))-4.*(1.-ss(.0,.006,abs(g+.012))); float ring=abs(length(q-vec2(.5,.60))-.415); H-=2.6*(1.-ss(.0,.0032,ring))*ss(-.0,.03,g); al=.44; }` });
  for (const c of CAST) {
    const g = c.g = R.group({ tall: 2.05, near: -.13, far: .2 }); g.high = c.mine ? 50 : 34; g.paint = c.mine ? 1.1 : .8; g.base = c.mine ? 8 : 4; g.gold = c.mine ? 1 : 0; g.metal = [.38, .39, .40, .5];
    const m = c.m = await model(`${M}${c.id}.glb`, { tall: c.tall, turn: c.turn, tip: .05, flat: .30, hide: /^(book|tablet)/ }); m.root.position.set(c.x, c.y, 0); g.scene.add(m.root);
  }
  return { seconds: 5.6, frame(t) {
    for (const c of CAST) {
      const list = []; for (const [at, clip] of c.strikes) { const d = c.m.clips[clip]?.duration || 1; list.push([clip, (t - at) * 1.05, ss(at, at + .14, t) * (1 - ss(at + d * .72, at + d * .95, t))]); }
      for (const at of c.hurt) list.push(['hit', t - at, ss(at, at + .08, t) * (1 - ss(at + .6, at + .9, t))]);
      if (c.mine) list.push(['taunt', t - 4.35, ss(4.35, 4.6, t)]);
      c.m.pose([...list, ['idle', t + c.x * 2, 1]]); c.g.sink = ss(c.gone, c.gone + .75, t); if (c.mine) c.g.glow = .02 + .10 * ss(4.3, 5.1, t);
    }
    R.light.uLamp.value.set(.24 + .10 * ss(0, 5.6, t), .93, .36); R.light.uPower.value = .95 * ss(-.3, .6, t) + .12 * ss(4.2, 5.2, t); R.draw(t);
  } };
}
