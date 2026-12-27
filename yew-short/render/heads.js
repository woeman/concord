// What people here wore on their heads: a cap with a thick rolled brim, as on the statues of Gudea; hair held by a band; a
// cloth wound round. They ride on Yew's own heads (render/folk.js), so every face still differs.
import { modelOf } from '../../../yew/line.js?v=6';
import { limbs } from './limbs.js';
import { Head, face, on } from '../../../yew/render/helms1346.js';

const { sin, cos, PI } = Math, ONE = [1, 1, 1], DYED = [.2, .9, 0, 0], HAIRY = [.4, .8, 0, 0], LINEN = [0, .92, 0, 0];
const hairOf = (h, low = 1.60) => { const n = h.fine ? 10 : 4; h.sheet(h.round(), n, (t, j) => { const u = j / n, back = .5 + .5 * -cos(t), y = 1.806 - (1.806 - (low * back + 1.735 * (1 - back))) * u ** 1.5, r = sin(Math.min(1, u * 1.35 + .02) * PI / 2) ** .8 * (1 + (h.fine ? .02 * sin(t * 17 + u * 9) : 0)); return on(t, y, .095 * r, .112 * r, .006); }, ONE, HAIRY); return h; };
const band = (h, y, high, rx, rz, puff, tint, what, turns = 0) => h.sheet(h.round(), h.fine ? 6 : 2, (t, j) => { const u = j / (h.fine ? 6 : 2), out = 1 + puff * sin(u * PI) * (turns ? .8 + .25 * sin(t * turns + u * 5) : 1); return on(t, y + high * (.5 - u) + (turns ? .006 * sin(t * 2) : 0), rx * out, rz * out, .004); }, tint, what);
// A cloth wound round the neck, tucked into the tunic. It hides the join, and follows the chest more than the head.
const SHAWL = [[1.578, .056, .068], [1.568, .072, .085], [1.550, .080, .093], [1.534, .076, .090], [1.522, .086, .098], [1.505, .092, .102], [1.488, .100, .100]];
const shawl = h => { const pick = h.fine ? SHAWL : [0, 2, 4, 6].map(k => SHAWL[k]), n = pick.length - 1; return h.sheet(h.round(), n, (t, j) => { const [y, x, z] = pick[j], fold = 1 + (h.fine ? .035 * sin(t * 3 + j * 1.9) + .02 * sin(t * 8 - j * 2.3) : 0); return on(t, y + (h.fine ? .005 * sin(t * 2 + j * .9) : 0), x * fold, z * fold, .010); }, [.20, .150, .100], LINEN, { sag: j => Math.min(1, .25 + j / n) }); };
const KINDS = {
  brim: (h, g) => { hairOf(face(h, g), 1.63); h.sheet(h.round(), h.fine ? 7 : 3, (t, j) => { const u = j / (h.fine ? 7 : 3), r = sin(u * PI / 2) ** .8; return on(t, 1.826 - .075 * u ** 1.7, .098 * r, .115 * r, .006); }, ONE, DYED); return band(h, 1.744, .056, .0965, .1135, .115, [.92, .92, .92], DYED); },
  band: (h, g) => { hairOf(face(h, g)); return band(h, 1.742, .020, .0985, .1155, .05, [1.1, 1.1, 1.1], DYED); },
  wound: (h, g) => { hairOf(face(h, g), 1.62); h.sheet(h.round(), h.fine ? 6 : 3, (t, j) => { const u = j / (h.fine ? 6 : 3), r = sin(u * PI / 2) ** .8; return on(t, 1.815 - .06 * u ** 1.7, .097 * r, .114 * r, .006); }, [.50, .46, .38], LINEN); band(h, 1.768, .040, .097, .114, .10, [.46, .42, .34], LINEN, 5); return band(h, 1.738, .040, .098, .115, .11, [.53, .48, .39], LINEN, 4); },
};
// The same heads on men in the saddle, for Yew's horses. Ask for these after ourHeads.
export async function riderHeads(heads) {
  const { near, far } = await modelOf('Longbow', true), base = heads('Billman')['helm cap'];
  return Object.keys(KINDS).map(k => ({ ...base, helm: k, geometry: KINDS[k](new Head(true), near).build(true), small: KINDS[k](new Head(false), far).build(true) }));
}
export async function ourHeads(heads) {
  const { near, far } = await modelOf('Longbow', true), base = heads('Billman')['helm cap'], joints = null;
  for (const k of Object.keys(KINDS)) { const f = KINDS[k]; KINDS[k] = (h, g) => shawl(f(h, g)); }
  return (arms = 'far') => ({ ...(arms ? { limb: { geometry: limbs(arms === 'near'), held: 'all', arms: true } } : {}), ...Object.fromEntries(Object.keys(KINDS).map(k => ['helm ' + k, { ...base, helm: k, geometry: KINDS[k](new Head(true), near).build(false, joints), small: KINDS[k](new Head(false), far).build(false, joints) }])) });
}
export const wearing = id => ['brim', 'band', 'wound', 'band', 'wound'][Math.abs(id * 31 + 7) % 5];
