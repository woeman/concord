// What the short battles change in Yew's own files. Most of it is what the Ishtar Gate already changes, so this starts
// from that list, leaves out what belongs to the gate alone, and adds its own. '@/x' is a file of ours in yew-short/.
import { CHANGES as GATE } from '../../yew-mideast/tools/changes.mjs';

const has = (...bits) => row => bits.some(b => row[0].includes(b));
const without = (file, ...bits) => GATE[file].filter(row => !has(...bits)(row));
const missing = (file, bits) => { for (const b of bits) if (!GATE[file].some(has(b))) throw Error(`yew-mideast/tools/changes.mjs has no row for ${file} with: ${b}`); };

const GATE_PLAY = ['return location.hash.slice(1)', "import { LOADING_FACTS", 'startDeploy, soundHorn, openCouncil', "guns: { label: 'Fire the guns'", 'function autoVolley(want)', 'if (gunsReady(b) && near', "k === 'guns' ? gunsReady(b)",
  "$('charge').onclick", "$('charge').disabled", "if (e.type === 'impale') toast(", 'function refreshCouncil()', 'walkFrame(dt); leaderFrame(); }', 'if (cine) { if (cine.t > .6)', "openCouncil(`The wave is spent.", "else if (e.type === 'over')",
  "for (const n of ['victory', 'defeat'])", "if (e.code === 'KeyV'", 'Archers on the wings, men-at-arms in the centre', 'if (why) toast(why', "'Not enough crowns.'", 'crowns, but no council', 'A thousand arrows', 'His men lose heart', 'Ransom +',
  "'On the horsemen'", "'Plate turns arrows", "'Points for plate", "'For horses and light", '`The French are at', 'e.agent.def.pavise ?', "'Broadheads skate off plate", '<p>The battle waits for you.</p>', "won ? 'The French army is broken'", '<p>The French reached', 'x: 0, z: -40, dist: 110', 'v.dist += ((tall', 'v.x += (Math.max(-45'];
missing('play.js', GATE_PLAY);

const play = [
  ...without('play.js', ...GATE_PLAY).map(([from, to, all]) => [from, to.replaceAll('gateLink', 'shortLink'), all]),
  [`import { LOADING_FACTS, pick } from './data/loading.js';`, `import { shortLink } from '@/link.js';\nimport { HERE } from '@/data/index.js';\nconst LOADING_FACTS = HERE.waves.map(w => ({ text: w.history, source: '' })), pick = list => list[Math.floor(Math.random() * list.length)], WORDS = HERE.words;`],
  [`  return location.hash.slice(1) || note || '';`, `  return HERE.id;`],
  [`startDeploy, soundHorn, openCouncil, callEarly, finish, release: fpRelease };`, `startDeploy, soundHorn, openCouncil, callEarly, finish, release: fpRelease, act: doAct };\n  shortLink.start(b);`],
  // ---- the one thing each battle lets you do besides shooting
  [`guns: { label: 'Fire the guns', why: 'Once in each wave', hot: true, go: () => { if (!fireGuns(b)) toast('Nothing is close enough for the guns.', 2, null); } },`, `guns: { label: HERE.act.label, why: HERE.act.key, hot: true, go: () => doAct() },`],
  [`function autoVolley(want) {`, `function doAct() {
  if (screen !== 'battle' || b.phase !== 'battle') return;
  if (HERE.act.id === 'lower' && b.lowered) { b.lowered = false; b.calm = 0; S.setOrder(b, 'all', 'atWill'); toast('The bows come up.', 2, null); return; }
  if (S.act(b)) return;
  const spent = HERE.act.id === 'mirror' ? !S.actReady(b) : b.actWave === b.wave && !S.actReady(b);
  toast(spent ? HERE.act.wait : HERE.act.none, 2.5, null);
}
function autoVolley(want) {`],
  [`  if (gunsReady(b) && near < D.guns.range * .75 && near > 25) list.splice(`, `  if (S.actGood(b)) list.splice(`],
  [`k === 'guns' ? gunsReady(b) :`, `k === 'guns' ? S.actReady(b) :`],
  [`  $('charge').onclick = charge;`, `  $('charge').onclick = charge;\n  $('act').textContent = HERE.act.label; $('act').onclick = () => { tray(false); doAct(); };`],
  [`  $('charge').disabled = !S.meleeAvailable(b) && !near?.near;`, `  $('charge').disabled = !S.meleeAvailable(b) && !near?.near;\n  $('act').disabled = !S.actReady(b); gauge();`],
  [`    if (e.type === 'impale') toast(`, `    if (e.type === 'act') { toast(HERE.act.done, 3.4, null); sound.cue(4); field.shake = Math.min(1, field.shake + .25); buzz([50, 30, 90]); }
    else if (e.type === 'tide') toast(e.in ? 'The tide is coming in.' : 'The tide is going out. They will run.', 2.2, null);
    else if (e.type === 'lampOut') { sound.hit(panOf(e.x, e.z), 0); if (b.lamps.filter(l => !l.lit).length === 1) toast('A lamp is out. They cannot see past it.', 3, 'lampout'); }
    else if (e.type === 'chestTaken') { sound.hit(panOf(e.x, e.z), 1); toast('One of them has a chest.', 1.8, null); }
    else if (e.type === 'chestBack') { float('The chest is back', e.x, e.z); }
    else if (e.type === 'chestGone') { sound.cue(3); toast(\`A chest is gone. \${e.left} left.\`, 2.6, null); }
    else if (e.type === 'voted') { sound.cue(2); banner('The votes are in', 'They put down their shields', '', 3); }
    else if (e.type === 'parted') { sound.cue(2); banner('The mist lifts', 'There is only the river', '', 4); }
    if (e.type === 'impale') toast(`],
  // ---- a small gauge: the tide, the lamps, the chests, the vote, the quiet
  [`function refreshCouncil() {`, `function gauge() {
  const g = $('gauge'); let html = '';
  const bar = (label, u, tone = '') => \`<span>\${label}</span><i class="\${tone}" style="--u:\${Math.max(0, Math.min(1, u)).toFixed(3)}"></i>\`;
  if (b.phase === 'battle') {
    if (b.tide) html = bar(b.tide.want ? b.tide.shut ? 'Tide held in' : 'Tide in' : 'Tide out', b.tide.left / (b.tide.want ? HERE.tide.in + (b.tideMore || 0) + (b.tide.shut ? HERE.tide.hold : 0) : HERE.tide.out), b.tide.want ? 'wet' : 'dry');
    else if (b.lamps) html = '<span>Lamps</span>' + HERE.lamps.rows.map((_, r) => '<em>' + b.lamps.filter(l => l.row === r).sort((p, q) => p.side - q.side).map(l => \`<b class="\${l.lit ? 'lit' : ''}"></b>\`).join('') + '</em>').join('');
    else if (b.chests) html = '<span>Chests</span><em>' + b.chests.map(c => \`<b class="\${c.gone ? 'gone' : c.who ? 'out' : 'lit'}"></b>\`).join('') + '</em>';
    else if (b.vote) html = bar(b.vote.done ? 'Voted' : 'Counting votes', (b.t - b.vote.from) / b.vote.need);
    else if (b.mirror) html = bar(b.t < b.mirror.until ? 'The mirror is turned' : S.actReady(b) ? 'The mirror is ready' : 'The mirror is cooling', b.t < b.mirror.until ? (b.mirror.until - b.t) / HERE.mirror.seconds : 1 - (b.mirror.ready - b.t) / HERE.mirror.rest);
    else if (b.lowered) html = bar('Nobody is shooting', (b.calm || 0) / HERE.mirrorUs.calm);
  }
  if (g.dataset.last !== html) { g.dataset.last = html; g.innerHTML = html; g.hidden = !html; }
}
// At the end the camera takes one last look at what was held.
let closing = null;
function lastLook(then) {
  const C = HERE.close; if (!C) return then();
  leaveBow(); field.overlay.zones = field.overlay.routes = false; $('cmd').hidden = $('tray').hidden = $('gauge').hidden = true; select(null);
  document.body.classList.add('cine'); field.fly(1.5); $('toast').hidden = true; closing = { t: 0, then };
  later(1.1, () => { if (closing) banner(C.name, C.line, '', 4.4); });
}
function lastFrame(dt) {
  if (!closing) return;
  closing.t += dt;
  const C = HERE.close, u = Math.min(1, closing.t / 6.4), at = C.from.map((v, i) => v + (C.to[i] - v) * u), dx = C.look[0] - at[0], dz = C.look[2] - at[2];
  field.shot = { x: at[0], y: at[1], z: at[2], yaw: Math.atan2(-dx, -dz), pitch: Math.atan2(C.look[1] - at[1], Math.hypot(dx, dz)), fov: portrait() ? 60 : 42 };
  if (closing.t > 6.4) { const l = closing; closing = null; field.shot = null; field.fly(1.2); document.body.classList.remove('cine'); l.then(); }
}
function refreshCouncil() {`],
  [`walkFrame(dt); leaderFrame(); }`, `walkFrame(dt); lastFrame(dt); leaderFrame(); }`],
  [`    if (cine) { if (cine.t > .6) endCine(true); return; }`, `    if (closing) { if (closing.t > 1.6) closing.t = 99; return; }\n    if (cine) { if (cine.t > .6) endCine(true); return; }`],
  [`else if (e.type === 'over') { sound.cue(e.won ? 2 : 3); later(1.5, finish); }
  }
  b.events.length = 0;`, `else if (e.type === 'over') { sound.cue(e.won ? 2 : 3); later(e.won && b.parted ? 4 : 1.5, e.won ? () => lastLook(finish) : finish); }
  }
  b.events.length = 0;`],
  [`  for (const n of ['victory', 'defeat']) new Image().src = \`./assets/ui/\${n}.webp\`;`, ``],
  [`    if (e.code === 'KeyV' && screen === 'battle') $('volley').click();`, `    if (e.code === 'KeyV' && screen === 'battle') $('volley').click();\n    if (e.code === 'KeyG' && !e.repeat) doAct();`],
  [`{ x: 0, z: -40, dist: 110, pitch: .8, yaw: 0 }`, `{ x: 0, z: -50, dist: 128, pitch: .54, yaw: 0 }`],
  [`    v.dist += ((tall ? 78 : 85) - v.dist) * q;`, `    v.dist += ((tall ? 78 : 85) - v.dist) * q; v.pitch += (.62 - v.pitch) * q;`],
  [`  v.x += (Math.max(-45, Math.min(45, near.x * (tall ? .62 : .75))) - v.x) * k;`, `  v.x += (Math.max(-45, Math.min(45, near.x * (tall ? .62 : .75))) - v.x) * k;\n  v.pitch += (Math.max(.46, Math.min(.70, .82 + near.z * .0026)) - v.pitch) * k;`],
  // ---- words
  [`menAtArms: 'Men-at-arms', cart: 'Arrow cart' };`, `menAtArms: 'Spears', cart: 'Arrow cart' };`],
  [`Tap the ground to place men-at-arms. They hold the centre against the press.`, `Tap the ground to place spears. They hold where the pressing is worst.`],
  [`'A company of men-at-arms'} is`, `'A company of spears'} is`],
  [`'Archers on the wings, men-at-arms in the centre. There are no stakes yet.'`, `'Archers in a line, spears between them.'`],
  [`        if (why) toast(why, 2, null);`, `        if (why) toast(/English end/.test(why) ? 'Keep the companies at this end.' : /wood/.test(why) ? 'There is no room there.' : why, 2, null);`],
  [`crowns, but no council`, `crowns, but no rest`],
  [`toast('A thousand arrows come up from the baggage.', 2, null)`, `toast('A thousand arrows go into the carts.', 2, null)`],
  [`\`His men lose heart. +\${e.crowns} crowns\``, `\`The rest lose heart. +\${e.crowns} crowns\``],
  [`float(\`Ransom +\${ransom.n}\``, `float(\`+\${ransom.n}\``],
  [`'On the horsemen'`, `'On the riders'`], [`'Plate turns arrows this far off'`, `'Hard ones turn arrows this far off'`], [`'Points for plate armour'`, `'Points for hard ones'`], [`'For horses and light men'`, `'For soft ones'`],
  [`\`The French are at \${D.standard.guns ? 'the guns' : D.id === 'bethencourt' ? 'the causeway' : 'the banners'}\``, `WORDS.at`],
  [`e.agent.def.pavise ? 'Turned by the pavise' : e.agent.def.armour === 'plate' ? 'Glanced off his plate' : 'Glanced off'`, `e.agent.def.pavise || e.agent.def.armour === 'plate' ? WORDS.turned : 'Glanced off'`],
  [`'Broadheads skate off plate. Switch to bodkins, or loose on the gold ring.'`, `WORDS.tip`],
  [`<p>The battle waits for you.</p>`, `<p class="keys">I, J, K and L move the camera. G: \${HERE.act.label.toLowerCase()}. B takes a bow. Space waits.</p>`],
  [`won ? 'The French army is broken' : 'The line is broken',
    \`\${won ? '' : why()}<p>\${won ? \`All \${WAVES} waves beaten.\` : \`You held through \${b.wave} of \${WAVES} waves.\`}
     \${s.frenchLost} of \${s.frenchStart} French killed, routed or captured, \${s.captured} of them held for ransom.
     The English lost \${s.englishLost} men.</p>`, `won ? WORDS.wonHead : b.standard.alive ? 'The line is broken' : WORDS.fellHead,
    \`\${won ? \`<p>\${b.parted ? D.wonCalm : D.won}</p>\` : why()}<p>\${won ? '' : \`You held \${b.wave} of \${WAVES} waves.\`} \${b.parted ? '' : \`\${s.frenchLost} of \${s.frenchStart} \${WORDS.back}.\`} \${s.englishLost} of yours fell.\${b.chests ? \` \${b.chests.filter(c => !c.gone).length} of \${b.chests.length} chests are still here.\` : ''}</p>`],
  [`<p>The French reached \${D.standard.label.replace(/^The/, 'the')} and cut the guard down. However many men are left elsewhere, that ends the battle. \${D.shop && !b.stakeTotal ? 'With no stakes to stop them, draw your companies in close around it, with the men-at-arms outermost.' : 'Close the gaps in front of it, and keep a company or two near.'}</p>`, `<p>\${WORDS.lost}</p>`],
];

const battle3d = [
  [`...(old ? headgear(close) : heads('Billman')), ...Object.fromEntries(['spear'`, `...locals(close ? 'near' : 'far'), ...Object.fromEntries(['spear'`],
  ...without('render/battle3d.js', "import { weapon, bannerCloth", 'const shields = Promise.all', 'const heavyKit = close', 'for (const c of [archers, english, french', 'const wings = new T.Group()', 'if (old) crowd.cap(k, helmOf(a))', "if (a.type === 'torch'", 'if (heavy) crowd.dress(k, dressOf(a))', "} else if (e.type === 'impale') {", 'dry: { agincourt', 'const size = (.97'),
  [`import { weapon, bannerCloth, chargeAtlas, coatFor, woolFor, kitFor, paviseMesh, trapperSheet, ENGLISH } from './arms.js';`, `import { weapon, bannerCloth, chargeAtlas, coatFor, woolFor, kitFor, paviseMesh, trapperSheet, ENGLISH } from './arms.js';\nimport { skin, ourCloth, theirCloth, bigShield, linen, isOther } from '@/render/skin.js';\nimport { HERE } from '@/data/index.js';\nimport { ourHeads, wearing } from '@/render/heads.js';`],
  [`const shields = Promise.all(['france-shield', 'albret-surcoat', 'royal-shield'].map(heraldry));`, `const shields = Promise.resolve([theirCloth(), null, ourCloth()]);`],
  [`const heavyKit = close => ({ ...headgear(close), lance: weapon('lance'), axe: weapon('axe'), sword: weapon('sword'), banner: weapon('banner'), ...(arms.france ? { flag } : {}), ...(old ? { shield: { geometry: heater(), arms: true, held: 'all' } } : {}) });`,
    `const heavyKit = close => ({ ...locals(close ? 'near' : 'far'), lance: weapon('lance'), axe: weapon('axe'), sword: weapon('sword'), banner: weapon('banner'), flag, shield: { geometry: bigShield(HERE.foe.shield), held: 'all' } });`],
  // Yours are the people of the place, in linen, with spears and axes. No plate and no red cross.
  [`    loadCrowd('ManAtArms', false, 60, { palette: true, coat, mail, kit: { ...headgear(), lance: weapon('lance'), axe: weapon('axe') } }),`, `    loadCrowd('Billman', false, 60, { palette: true, normal: true, bare: true, folk: folk(), kit: { ...locals(), lance: weapon('lance'), axe: weapon('axe') } }),`],
  [`english.dress(ke, ENGLISH);`, `crowd.is(at, id); crowd.colour(at, linen(id)); crowd.cap(at, wearing(id));`],
  // Their spearmen too are drawn in full detail when the camera comes down among them.
  [`          if (ke >= english.max) continue;`, `          const shut = guardNear && kg < NEAR && camera.position.y < 12 && hypot(s.x - camera.position.x, s.z - camera.position.z) < 22; if (!shut && ke >= english.max) continue;\n          const crowd = shut ? guardNear : english, at = shut ? kg++ : ke++;`],
  [`english.arm(ke, i % 3 ? 'axe' : 'lance'); if (old) english.cap(ke, i % 4 ? 'bascinet' : 'kettle');`, `crowd.arm(at, i % 4 ? 'lance' : 'axe');`],
  [`if (english.place(ke, x, 0, z, man.yaw, size))`, `if (crowd.place(at, x, 0, z, man.yaw, size))`], [`          fight(english, ke, man, t, off);\n          ke++;`, `          fight(crowd, at, man, t, off);`],
  [`    let ka = 0, ke = 0;`, `    let ka = 0, ke = 0, kg = 0;`], [`archers.commit(ka); english.commit(ke);`, `archers.commit(ka); english.commit(ke); guardNear?.commit(kg);`],
  [`  let knightsNear = null, lightNear = null;`, `  let knightsNear = null, lightNear = null, guardNear = null;`],
  [`    scene.add(...pair.map(c => c.mesh)); [knightsNear, lightNear] = pair;`, `    scene.add(...pair.map(c => c.mesh)); [knightsNear, lightNear, guardNear] = pair;`],
  [`kit: lightKit(true) }),\n    ]);`, `kit: lightKit(true) }),\n      loadCrowd('Billman', false, NEAR, { near: true, normal: true, bare: true, folk: folk(), kit: { ...locals('near'), lance: weapon('lance'), axe: weapon('axe') } }),\n    ]);`],
  [`  const heads = await loadHeads();`, `  const heads = await loadHeads(), locals = await ourHeads(heads);`],
  [`  for (const c of [archers, english, french, frenchLight, fallen, fallenEnglish]) scene.add(c.mesh);`, `  skin(french.mesh, HERE.foe.heavy); skin(frenchLight.mesh, HERE.foe.light); skin(fallen.mesh, HERE.foe.light, true); skin(english.mesh, 'guard');\n  for (const c of [archers, english, french, frenchLight, fallen, fallenEnglish]) scene.add(c.mesh);`],
  [`    const wings = new T.Group();`, `    skin(pair[0].mesh, HERE.foe.heavy); skin(pair[1].mesh, HERE.foe.light); skin(pair[2].mesh, 'guard');\n    const wings = new T.Group();`],
  [`if (heavy) crowd.dress(k, dressOf(a)); else { crowd.is(k, a.id); crowd.colour(k, a.type === 'genoese' ? genoeseCoat(a) : woolFor(a)); }`, `crowd.is(k, a.id); crowd.colour(k, linen(a.id));`],
  [`if (old) crowd.cap(k, helmOf(a)); else if (!heavy) crowd.cap(k, headOf(a.id, 'foot'));`, `crowd.cap(k, wearing(a.id));`],
  [`const size = (.97 + .07 * off) * big, close3 =`, `const size = (heavy ? 1.08 + .06 * off : .95 + .09 * off) * (a.type === 'banner' ? 1.5 : 1) * big, close3 =`],
  [`if (a.type === 'torch' && a.state !== 'rout' && Math.random() < dt * 16) fx.burst('fire', w.x + .4 * big, 1.75 * big, w.z + .3, 1, .55);`, `if (a.type === 'torch' && HERE.foe.carry === 'jar' && a.state !== 'rout' && Math.random() < dt * 5) fx.burst('drop', w.x + .3 * big, 1.5 * big, w.z + .2, 1, .5);`],
  [`dry: { agincourt: .1, river: .35, fields: .6, siege: .85, ridge: .75 }[look.name] ?? .5`, `dry: { flats: .15, gorge: .3, hegra: 1, court: .95, marsh: .2 }[look.name]`],
  [`      } else if (e.type === 'impale') {`, `      } else if (e.type === 'lampOut') {\n        fx.burst('smoke', e.x, 2.6, e.z, 3, .8); fx.burst('steam', e.x, 2.4, e.z, 6, 1.6);\n      } else if (e.type === 'chestBack') {\n        fx.burst('chip', e.x, .5, e.z, 8, .7);\n      } else if (e.type === 'shieldDown') {\n        if (Math.random() < .5) fx.burst('chip', e.x, .8, e.z, 3, .8);\n      } else if (e.type === 'impale') {`],
  // ---- light: our own sky, a sun that stands where the hour wants it, and the last stage of the picture (render/finish.js)
  [`  sky(scene, clock, noise.tex, { eclipse: 0, tone: mood.live });`, `  const land_ = LANDS[look.name], over = heavens(scene, renderer, clock, noise.tex, mood.live, SUN, land_.weather); over.tick(1);`],
  [`corona.position.set(-.25, .54, -1);`, `corona.position.copy(SUN);`],
  [`import { lift, setHill, slope } from './ridge.js';`, `import { lift, setHill, slope } from './ridge.js';\nimport { LANDS } from '@/render/lands.js';\nimport { heavens } from '@/render/heavens.js';\nimport { makeFinish } from '@/render/finish.js';\nimport { SUN } from './ground.js';`],
  [`{ canvas, antialias: true,`, `{ canvas, antialias: false,`],
  [`  await warm(renderer, scene, camera);\n  loadNear()`, `  stage_ = makeFinish(renderer, scene, camera, mood.live, SUN, land_.finish); stage_.begin(); await warm(renderer, scene, camera); stage_.end();\n  loadNear()`],
  [`    await warm(renderer, wings, camera, scene);`, `    stage_.begin(); const ready = warm(renderer, wings, camera, scene); stage_.end(); await ready;`],
  [`  const pacer = makePacer(() => size());`, `  let stage_ = null; const pacer = makePacer(() => size());`],
  [`    renderer.render(scene, camera);\n  }`, `    over.tick(dt); stage_.render(t, pacer.sharpness);\n  }`],
];

const arms = [
  ...without('render/arms.js', 'torch: s =>'),
  [`import * as T from '../three.module.min.js';`, `import * as T from '../three.module.min.js';\nimport { carried } from '@/render/skin.js';\nimport { soften } from '@/render/limbs.js';\nimport { lance, axe, sword, shortSpear } from '@/render/weapons.js';`],
  [`  falchion: s => s.rod(-.10, .1, .015, .014, DARK).slab(STEEL, .011, [-.08, .10], [.08, .10], [.08, .12], [-.08, .12]).slab(STEEL, .006, [-.018, .12], [.02, .12], [.045, .56], [.012, .74], [-.018, .62]),`, `  falchion: s => sword(s),`],
  [`  spear: s => s.rod(-.95, .95, .017, .014, ASH).rod(.9, 1.0, .02, .014, STEEL).slab(STEEL, .007, [0, 1.25], [-.026, 1.07], [0, .98], [.026, 1.07]),`, `  spear: s => shortSpear(s),`],
  [`  lance: s => s.rod(-.95, 1.05, .019, .016, ASH).rod(-1.03, -.95, .006, .021, STEEL, 4).rod(1.0, 1.13, .023, .017, STEEL).slab(STEEL, .008, [-.004, 1.38], [-.032, 1.17], [0, 1.1], [.032, 1.17]),`, `  lance: s => lance(s),`],
  [`  axe: s => s.rod(-.95, .72, .018, .017, OAK).rod(.5, .74, .024, .024, STEEL).slab(STEEL, .011, [-.02, .62], [-.02, .72], [-.15, .79], [-.18, .67], [-.15, .55]).slab(STEEL, .026, [.02, .64], [.11, .635], [.11, .705], [.02, .70]).rod(.74, 1.0, .017, .001, STEEL, 4),`, `  axe: s => axe(s),`],
  [`  sword: s => s.rod(-.10, .12, .015, .014, DARK).rod(-.14, -.10, .024, .024, STEEL).slab(STEEL, .012, [-.11, .12], [.11, .12], [.11, .145], [-.11, .145]).slab(STEEL, .006, [-.027, .14], [.027, .14], [.019, .8], [0, .96], [-.019, .8]),`, `  sword: s => sword(s),`],
  [`g = g.toNonIndexed(); g.computeVertexNormals();`, `g = g.toNonIndexed(); g.computeVertexNormals(); soften(g);`],
  [`rod(y0, y1, r0, r1, col, n = 5,`, `rod(y0, y1, r0, r1, col, n = 8,`],
  [`torch: s => s.rod(-.35, .5, .016, .02, OAK).rod(.42, .68, .034, .05, PITCH, 6),`, `torch: s => carried(s),`],
];
const scenery = [
  [`import { makeFarLand, makeLand, makeWater } from './horizon.js';`, `import { makeFarLand, makeLand, makeWater } from './horizon.js';\nimport { LANDS } from '@/render/lands.js';\nimport { build } from '@/render/places.js';\nimport { makeWater as ourWater } from '@/render/water.js';`],
  [`export const lookOf = data =>`, `for (const k in LANDS) LOOKS[k] = LANDS[k].look;\nexport const lookOf = data =>`],
  [`const land = makeLand(`, `if (LANDS[look.name]) return build({ scene, b, look, r, ground, fx, clock, noise, makeLand, makeFarLand, makeWater: ourWater, camera: null });\n  const land = makeLand(`],
];
const ground = [
  [`import { MOAT } from './harfleur.js';`, `import { MOAT } from './harfleur.js';\nimport { LANDS, PAINTS } from '@/render/lands.js';\nimport { HERE } from '@/data/index.js';\nimport { SKY, SKY_GLSL } from '@/render/heavens.js';\nimport { WATER_GLSL } from '@/render/water.js';`],
  [`    if (look.name === 'river' && z > 10) {`, `    if (LANDS[look.name]) return LANDS[look.name].bank(x, z, { hw, depth, behind, hill, e, n });\n    if (look.name === 'river' && z > 10) {`],
  [`look.name === 'river' && z > 20 && z < 66; z += wet`, `LANDS[look.name]?.fine(z, depth); z += wet`],
  [`uniform float strips,`, `uniform float place,strips,`], [`      strips: { value: g.strips || 0 },`, `      place: { value: LANDS[look.name]?.place || 0 }, strips: { value: g.strips || 0 },`],
  [`    // ---- inside the town: trodden streets`, `\${PAINTS}\n    // ---- inside the town: trodden streets`],
  // A tide is one long edge that runs in from the sea, past the grid on both sides, and finds its own shore against the banks.
  [`  let version = -1;\n`, `  let version = -1;\n  const tide = { value: b.data.tide ? -depth + 1 : -9999 };\n`],
  [`  function upload() {\n`, `  function upload() {\n    if (b.tide) tide.value = -depth + 1 + (b.data.tide.to + depth - 1) * b.tide.level;\n`],
  [`{ value: g.damp || 0 }, sun: { value: SUN },`, `{ value: g.damp || 0 }, sun: { value: SUN }, tide,`],
  [`varying vec3 xyz,N; varying float rise;\n`, `varying vec3 xyz,N; varying float rise; uniform float tide;\n`],
  [`float flooded=smoothstep(.44,.54,deep);`, `float flooded=smoothstep(.44,.54,deep);
        if(tide>-9000.){ float e=tide-xyz.z+3.4*sin(xyz.x*.083+1.)+2.2*sin(xyz.x*.21)+(B.a-.46)*22.+(l1.g-.5)*7.+(l2.g-.5)*3.; flooded=smoothstep(-.4,.9,e)*(1.-smoothstep(.16,.24,rise+(l1.g-.5)*.18)); deep=flooded*(.32+.40*smoothstep(0.,26.,e)); }`],
  // The sun stands where the hour of the place wants it, and pools and wet ground hold the sky that is really there.
  [`export const SUN = v3([-.25, .54, -1]).normalize();`, `const LAND = LANDS[HERE.look];\nexport const SUN = v3(LAND?.sun || [-.25, .54, -1]).normalize();`],
  [`uniform float day,t,fogNear,fogFar,damp;\${AIR}`, `uniform float day,t,fogNear,fogFar,damp;\${AIR}\${SKY_GLSL}\${WATER_GLSL} uniform float sheen,calmer; uniform vec3 wash;`],
  [`      void main(){\n        vec2 p=xyz.xz, uv=`, `      \${LAND?.close || 'void closeUp(vec2 p,float far,inout vec3 colour,inout vec2 slope,inout float wet,float rise_){}'}\n      void main(){\n        vec2 p=xyz.xz, uv=`],
  // Past the edge of the painting only its general colour carries on, or its last line would be drawn out in stripes.
  [`vec4 A=texture2D(paintA,uv), B=texture2D(paintB,uv);`, `vec4 A=texture2D(paintA,uv), B=texture2D(paintB,uv); { float past=smoothstep(-.012,.004,max(-uv.x,uv.x-1.)); A=mix(A,textureLod(paintA,uv,7.),past); B=mix(B,vec4(.5,.5,0.,.25),past); }`],
  [`{ value: g.damp || 0 }, sun:`, `{ value: g.damp || 0 }, ...SKY, sheen: { value: LAND?.sheen || 0 }, calmer: { value: LAND?.calm ?? .5 }, wash: { value: v3(LAND?.wash || [.03, .05, .05]) }, sun:`],
  [`        colour*=1.-.40*wet;\n`, `        colour*=1.-.40*wet; vec2 finer=vec2(0.); closeUp(p,distance(cameraPosition,xyz),colour,finer,wet,rise);\n`],
  [`vec2 slope=(B.rg-.5)*2.*1.7+near_*1.5+far_*1.3;`, `vec2 slope=(B.rg-.5)*2.*1.7+(near_*1.5+far_*1.3)*(finer==vec2(0.)?1.:.35)+finer;`],
  [`        // Standing water: the sky in it,`, `        // A film of water on wet ground: at a low angle it is a mirror, broken by every ripple in the mud.
        { float film=sheen*wet*(1.-pool)*(1.-.8*green), thin_=1.-max(.02,dot(V,U)); vec3 Q=reflect(-V,normalize(vec3(-slope.x*.55,1.,-slope.y*.55))); Q.y=abs(Q.y); colour=mix(colour,skyAt(Q,2.6)*(1.-.45*B.b),clamp(film*(.17+.83*thin_*thin_*thin_*thin_),0.,.9)); }
        // Standing water: the sky in it,`],
  [`        colour=mix(colour,water,pool);\n`, `        water=waterLook(xyz,deep<.2?.55:max(.03,(deep-.30)*1.9),B.b,calmer,tide>-9000.&&deep>.2?wash:mud*.42,mud*(.62+.5*l2.g),key,shade,sun,t,1.);
        colour=mix(colour,water,pool);\n`],
];
const horizon = [
  ...without('render/horizon.js', 'river: (x, z) => {'),
  [`import { AIR } from './wind.js';`, `import { AIR } from './wind.js';\nimport { LANDS } from '@/render/lands.js';`],
  [`uniforms: { ...ground.uniforms, green1: { value: v(p.green1) },`, `uniforms: { ...ground.uniforms, wild: { value: LANDS[look.name]?.wild || 0 }, snowAt: { value: LANDS[look.name]?.snow ?? 999 }, green1: { value: v(p.green1) },`],
  [`uniform float woods,day,fogNear,fogFar,t; uniform sampler2D grainL;`, `uniform float woods,day,fogNear,fogFar,t,wild,snowAt; uniform sampler2D grainL;`],
  [`        col=mix(col,vec3(.13,.12,.08)*(.7+.6*cloth),smoothstep(.6,-.5,p.y));`, `        vec3 N2=normalize(N); if(wild>0.){ float up=smoothstep(14.,60.,p.y); N2=normalize(N2+up*vec3(crag(p.xz)-crag(p.xz+vec2(4.,0.)),0.,crag(p.xz)-crag(p.xz+vec2(0.,4.)))*.11); float a=n(p.xz*.011)*.6+n(p.xz*.05+9.)*.4, st=smoothstep(.93,.74,N2.y); col=mix(mix(green1,green2,smoothstep(.3,.7,a)),straw,smoothstep(.5,.75,n(p.xz*.028+5.)))*(.70+.62*cloth);
          vec3 rock=mix(soil,wood,.5+.5*sin(p.y*.55+a*7.))*(.65+.7*n(p.xz*.12+p.y*.3)); col=mix(col,rock,st); col=mix(col,vec3(.50,.55,.63),smoothstep(snowAt,snowAt+26.,p.y+40.*(a-.5))*smoothstep(.44,.62,N2.y*.55+n(p.xz*.045+p.y*.05)*.26+n(p.xz*.19+7.)*.18+n(p.xz*.63)*.12)); }
        col=mix(col,vec3(.13,.12,.08)*(.7+.6*cloth),smoothstep(.6,-.5,p.y));`],
  [`      void main(){\n        vec2 q=mat2(.94`, `      float crag(vec2 p){ p+=vec2(n(p*.02),n(p*.02+9.))*30.; return (1.-abs(n(p*.017)*2.-1.))*44.+(1.-abs(n(p*.047+5.)*2.-1.))*17.+n(p*.13)*6.; }\n      void main(){\n        vec2 q=mat2(.94`],
  [`float light=max(0.,dot(normalize(N),sun))`, `float light=max(0.,dot(N2,sun))`], [`round = 128, rings = 22,`, `round = 384, rings = 44,`],
  [`  }[look.name];`, `  }[look.name] || ((x, z) => LANDS[look.name].far(x, z, roll(x, z), step));`],
];
const mood = [[`import * as T from '../three.module.min.js';`, `import * as T from '../three.module.min.js';\nimport { LANDS } from '@/render/lands.js';`], [`const RAIN = {`, `for (const k in LANDS) MOODS[k] = LANDS[k].moods;\nconst RAIN = {`]];
const sim = [
  [`function nearestTarget(b, c) {
  let best = null, bd = maxRange(c);
  for (const a of b.agents) {
    if (!isActive(a) || a.state === 'rout') continue;`, `function nearestTarget(b, c) {
  let best = null, bd = maxRange(c);
  for (const a of b.agents) {
    if (!isActive(a) || (a.state === 'rout' && !a.loot) || b.unseen?.(a)) continue;      // a thief with a chest is fair game, a man in the dark is not seen`],
  [`c.target.state === 'rout' || b.r() < dt * .5`, `c.target.state === 'rout' && !c.target.loot || b.unseen?.(c.target) || b.r() < dt * .5`],
  [`a.z < -190 || a.z > -20 || !want(a)) continue;`, `a.z < -190 || a.z > -20 || b.unseen?.(a) || !want(a)) continue;`],
  [`  const active = b.agents.some(a => isActive(a) && a.state !== 'rout');`, `  const active = b.agents.some(a => isActive(a) && (a.state !== 'rout' || a.loot));`],
  [`function loseMen(b, c, n, cause) {`, `export const hurt = (...a) => loseMen(...a), wound = (...a) => woundMan(...a);\nfunction loseMen(b, c, n, cause) {`],
];
// Shadows of men are as long as the sun is low.
const fx = [[`reach = { value: 1.9 };`, `reach = { value: Math.min(4.2, Math.hypot(SUN.x, SUN.z) / SUN.y) };`], [`import { bend } from './ridge.js';`, `import { bend } from './ridge.js';\nimport { SUN } from './ground.js';`]];
export const CHANGES = { 'render/fx.js': fx, 'sim/battle.js': sim, 'play.js': play, 'render/battle3d.js': battle3d, 'render/arms.js': arms, 'render/scenery.js': scenery, 'render/ground.js': ground, 'render/horizon.js': horizon, 'render/mood.js': mood };
