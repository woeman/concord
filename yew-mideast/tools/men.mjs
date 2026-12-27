// The men of the gate, drawn the way the short battles draw theirs: whole arms and hands, heads that sit on their necks,
// cast bronze in their fists. The list is the short battles' own, with what is particular to the gate put back.
import { CHANGES } from '../../yew-short/tools/changes.mjs';

const own = [
  [`Promise.resolve([theirCloth(), null, ourCloth()])`, `Promise.resolve([tabletFace(), null, kilnCloth()])`],
  [`import { ourHeads, wearing } from '@/render/heads.js';`, `import { ourHeads, riderHeads, wearing } from '@/render/heads.js';\nimport { clay, kilnCloth, tabletFace } from '#/render/clay.js';`],
  [`skin(english.mesh, 'guard');\n  for`, `skin(english.mesh, 'guard'); clay(horses.root, 'horse');\n  for`],
  [`(a.type === 'banner' ? 1.5 : 1)`, `(a.type === 'banner' ? 1.42 : 1)`],
  [`dry: { flats: .15, gorge: .3, hegra: 1, court: .95, marsh: .2 }[look.name]`, `dry: .9`],
  [`} else if (e.type === 'lampOut') {`, `} else if (e.type === 'melt') {\n        fx.burst('slop', e.x, .4, e.z, 3, 1.2); fx.burst('water', e.x, .5, e.z, 2, .9);\n      } else if (e.type === 'lampOut') {`],
  [`fx.burst('drop', w.x + .3 * big, 1.5 * big, w.z + .2, 1, .5);`, `{ fx.burst('drop', w.x + .3 * big, 1.5 * big, w.z + .2, 1, .5); if (Math.random() < .5) fx.mark(3, w.x, w.z, .35 * big, .5, 0, 0); }`],
], found = new Set();
const turn = rows => rows.map(([from, to, all]) => { for (const [a, b] of own) if (to.includes(a)) { found.add(a); to = to.replace(a, () => b); } return [from, to.replaceAll(`'@/`, `'@/../yew-short/`).replaceAll(`'#/`, `'@/`).replaceAll('../yew-short/render/land.js', 'render/land.js'), all]; });
// The riders sit bareheaded on plain horses: no visors, and no knights' cloth.
const riders = [
  [`MAXH, old, helms?.rider()),`, `MAXH, old, await riderHeads(heads)),`],
  [`m.dist = 0; m.dead = 0; m.dress(m.house = house, squire);`, `m.dist = 0; m.dead = 0; m.dress(m.house = house, true); m.helm = wearing(id);`],
];
export const MEN = { 'render/battle3d.js': [...turn(CHANGES['render/battle3d.js']), ...riders], 'render/arms.js': turn(CHANGES['render/arms.js']) };
for (const [a] of own) if (!found.has(a)) throw Error('yew-short/tools/changes.mjs no longer has: ' + a);
