// What this battle changes in Yew's own files. Each row is [a piece of the original, what goes in its place, every one?].
// '@/x' is a file of ours in yew-mideast/.

const play = [
  // On a laptop there is no second finger.
  [`null: 'Choose what to place, or drag a company to move it. Two fingers move the camera.',`, `null: 'Choose what to place, or drag a company to move it. ' + (matchMedia('(pointer: fine)').matches ? 'W, A, S and D move the camera. The arrows change the view.' : 'Two fingers move the camera.'),`],
  [`<p>Two fingers move the camera: drag, pinch and twist.</p>`, `<p>\${matchMedia('(pointer: fine)').matches ? 'W, A, S and D move the camera. I, J, K and L turn and tilt it. Z and X zoom. The arrows step through the best views.' : 'Two fingers move the camera: drag, pinch and twist.'}</p>`],
  // ---- where the parts come from
  [`import * as S from './sim/battle.js';`, `import * as S from '@/sim/rules.js';`],
  [`import { LOADING_FACTS, pick } from './data/loading.js';`, `import { FACTS as LOADING_FACTS } from '@/data/facts.js';\nimport { gateLink } from '@/link.js';\nconst pick = list => list[Math.floor(Math.random() * list.length)];`],
  [`from './modes.js';`, `from '@/data/modes.js';`],
  [`import { gunsReady, fireGuns } from './sim/guns.js';\n`, ''],
  // the wave's name is set low, on the paving in front of the men, as in the short battles
  [`  o.textContent = over; t.textContent = title; p.textContent = line; fit(t);`, `  $('banner').classList.remove('low'); o.textContent = over; t.textContent = title; p.textContent = line; fit(t);`],
  [`  cine = { t: 0, for: 3.2, group: null };`, `  cine = { t: 0, for: 3.2, group: null }; $('banner').classList.add('low');`],
  [`import { makeTutor, firstLesson, teachAgain } from './tutor.js';`, `const makeTutor = () => undefined, firstLesson = () => false, teachAgain = () => {};`],
  // ---- there is one battle here, always at the level the game was tuned for
  [`  return location.hash.slice(1) || note || '';`, `  return 'ishtar';`],
  [`mode ? honours.level() : FAIR);`, `FAIR);`],
  [`  const got = honours.record(b, { s, own: stand.state, mode, camp });
  if (camp) C.save(camp);
  $('card-text')[lost ? 'append' : 'prepend'](spoils(got, lost));`, `  /* no medals here: this battle is not in the honours book */`],
  [`if ((e.type === 'wave' || e.type === 'waveOver')) honours.note(b);`, ''],
  [`function quit() { leave(() => { history.replaceState(null, '', location.pathname + location.search); location.reload(); }); }`, `function quit() { gateLink.leave(leave); }`],
  [`['Title', quit]`, `['Leave', quit]`, true],
  [`leave(() => { location.hash = next; location.reload(); });`, `leave(() => location.reload());`],
  [`  for (const n of ['victory', 'defeat']) new Image().src = \`./assets/ui/\${n}.webp\`;`, `  for (const n of ['victory', 'defeat']) new Image().src = \`\${GATE_HERE}art/\${n}.webp\`;`],
  [`startDeploy, soundHorn, openCouncil, callEarly, finish, release: fpRelease };`, `startDeploy, soundHorn, openCouncil, callEarly, finish, release: fpRelease };\n  gateLink.start(b);`],
  // ---- the sluice, in the place of Harfleur's guns
  [`guns: { label: 'Fire the guns', why: 'Once in each wave', hot: true, go: () => { if (!fireGuns(b)) toast('Nothing is close enough for the guns.', 2, null); } },`, `guns: { label: 'Open the sluice', why: 'Once in each wave', hot: true, go: () => sluice() },`],
  [`function autoVolley(want) {`, `// The canal behind the line is let down whichever road has most of them on it.
function sluice() {
  if (screen !== 'battle' || b.phase !== 'battle') return;
  if (!S.sluiceReady(b)) return toast('The canal is still filling. You have it once in each wave.', 2.5, null);
  if (!S.openSluice(b)) return toast('No one is far enough down a road yet.', 2, null);
}
function autoVolley(want) {`],
  [`  if (gunsReady(b) && near < D.guns.range * .75 && near > 25) list.splice(`, `  if (S.sluiceReady(b) && S.worstRoad(b)) list.splice(`],
  [`k === 'guns' ? gunsReady(b) :`, `k === 'guns' ? S.sluiceReady(b) :`],
  [`  $('charge').onclick = charge;`, `  $('charge').onclick = charge;\n  $('sluice').onclick = () => { tray(false); sluice(); };`],
  [`  $('charge').disabled = !S.meleeAvailable(b) && !near?.near;`, `  $('charge').disabled = !S.meleeAvailable(b) && !near?.near;\n  $('sluice').disabled = !S.sluiceReady(b);`],
  [`    if (e.type === 'impale') toast(`, `    if (e.type === 'sluice') { toast(\`The canal runs down the \${{ centre: 'middle', left: 'left', right: 'right' }[e.road]} road.\`, 3, null); sound.hit(0, 0, true); sound.cue(4); field.shake = Math.min(1, field.shake + .5); buzz([60, 40, 160]); if (b.sluices === 1) later(5, () => toast('The sea felt that. It will send more, at the end.', 4, 'owed')); }
    else if (e.type === 'melt') { if (Math.random() < .3) sound.hit(panOf(e.x, e.z), 0); }
    else if (e.type === 'course') newCourse = e;
    if (e.type === 'impale') toast(`],
  // ---- looking up at the gate
  [`function refreshCouncil() {`, `// After each wave the camera goes to the gate, to see how far the bricks have got. At the end the doors are shut.
let rise = null, newCourse = null;
const VIEWS = { rise: [[8.4, 2.1, -108], [5.2, 3.2, -115]], shut: [[-3, 2.0, -104], [0, 4.4, -122]] };
function lookUp(kind, then) {
  leaveBow(); field.overlay.zones = field.overlay.routes = false; $('cmd').hidden = $('tray').hidden = true; select(null);
  document.body.classList.add('cine'); field.fly(1.5); $('toast').hidden = true;
  rise = { t: 0, kind, then, for: kind === 'shut' ? 8.2 : 5 };
  const c = newCourse; newCourse = null;
  later(1.1, () => { if (!rise) return;
    if (kind === 'shut') { field.scenery.shut(); banner('The Ishtar Gate', 'The doors are shut', '', 5.6); later(2.9, () => { field.shake = 1; sound.hit(0, 4, true); buzz(120); }); }
    else if (c) { banner(c.name, c.gift, '', 3.4); sound.cue(2); }
    else banner('Look up', 'The bricks are still going on', '', 3); });
}
function riseFrame(dt) {
  if (!rise) return;
  rise.t += dt;
  const [p, q] = VIEWS[rise.kind], u = Math.min(1, rise.t / rise.for), at = p.map((v, i) => v + (q[i] - v) * u), tall = portrait(), aim = rise.kind === 'shut' ? 8.5 : 9.6;
  const dx = -at[0], dz = -160 - at[2];
  field.shot = { x: at[0], y: at[1], z: at[2], yaw: Math.atan2(-dx, -dz), pitch: Math.atan2(aim - at[1], Math.hypot(dx, dz)), fov: tall ? 58 : 36 };
  if (rise.t > rise.for) { const r = rise; rise = null; field.shot = null; field.fly(1.2); document.body.classList.remove('cine'); r.then(); }
}
function refreshCouncil() {`],
  [`walkFrame(dt); leaderFrame(); }`, `walkFrame(dt); riseFrame(dt); leaderFrame(); }`],
  [`    if (cine) { if (cine.t > .6) endCine(true); return; }`, `    if (rise) { if (rise.t > 1.6) rise.t = 99; return; }\n    if (cine) { if (cine.t > .6) endCine(true); return; }`],
  [`        openCouncil(\`The wave is spent. \${s.men} of \${s.start} men stand, and \${ECONOMY.waveBonus} crowns come in for holding.\${rushed()}\`);`, `        lookUp('rise', () => openCouncil(\`The wave is spent. \${s.men} of \${s.start} men stand. \${ECONOMY.waveBonus} bricks for holding.\`));`],
  [`else if (e.type === 'over') { sound.cue(e.won ? 2 : 3); later(1.5, finish); }
  }
  b.events.length = 0;`, `else if (e.type === 'over') { sound.cue(e.won ? 2 : 3); later(1.5, e.won ? () => lookUp('shut', finish) : finish); }
  }
  b.events.length = 0;`],
  // ---- the camera: I, J, K and L as well as the keys Yew has
  [`    if (stand.state.active) return;
    const v = field.view, k = v.dist * dt;`, `    if (stand.state.active) {
      const n = 460 * dt, X = (keys.has('KeyJ') ? 1 : 0) - (keys.has('KeyL') ? 1 : 0), Y = (keys.has('KeyI') ? 1 : 0) - (keys.has('KeyK') ? 1 : 0);
      if (X || Y) stand.look(X * n, Y * n, canvas.clientHeight || 600);
      return;
    }
    const v = field.view, k = v.dist * dt;
    if (['KeyI', 'KeyJ', 'KeyK', 'KeyL', 'KeyW', 'KeyA', 'KeyS', 'KeyD', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight', 'KeyQ', 'KeyE'].some(c => keys.has(c))) camTouched = tick;`],
  [`keys.has('KeyW') ||`, `keys.has('KeyI') || keys.has('KeyW') ||`], [`keys.has('KeyS') ||`, `keys.has('KeyK') || keys.has('KeyS') ||`],
  [`keys.has('KeyA') ||`, `keys.has('KeyJ') || keys.has('KeyA') ||`], [`keys.has('KeyD') ||`, `keys.has('KeyL') || keys.has('KeyD') ||`],
  // The gate stays in the picture until they are close.
  [`{ x: 0, z: -40, dist: 110, pitch: .8, yaw: 0 }`, `{ x: 0, z: -56, dist: 150, pitch: .5, yaw: 0 }`],
  [`    v.dist += ((tall ? 78 : 85) - v.dist) * q;`, `    v.dist += ((tall ? 78 : 85) - v.dist) * q; v.pitch += (.66 - v.pitch) * q;`],
  [`  v.x += (Math.max(-45, Math.min(45, near.x * (tall ? .62 : .75))) - v.x) * k;`, `  v.x += (Math.max(-45, Math.min(45, near.x * (tall ? .62 : .75))) - v.x) * k;\n  v.pitch += (Math.max(.47, Math.min(.72, .84 + near.z * .0026)) - v.pitch) * k;`],
  // No campaign menu on this page.
  [`  $('play').onclick = () => goTo('road');
  $('again').onclick = () => card('A new campaign', 'Start again at Harfleur?', '<p>The army you have now will be forgotten.</p>', ['Start again', () => { C.forget(); goTo('road'); }], ['Keep my army', () => {}]);
  $('battles-btn').onclick = () => { $('menu').hidden = true; showBattles(m => goTo(m), () => { $('menu').hidden = false; }); };
  $('watch-btn').onclick = () => goTo('watch');
  $('how-btn').onclick = () => { $('menu').hidden = true; howTo(() => { $('menu').hidden = false; }); };
`, ``],
  [`    if (e.code === 'KeyV' && screen === 'battle') $('volley').click();`, `    if (e.code === 'KeyV' && screen === 'battle') $('volley').click();\n    if (e.code === 'KeyG' && !e.repeat) sluice();`],
  // ---- words
  [`cart: 'Tap behind the line to place an arrow cart. Its pages carry sheaves to the companies.',`, `cart: 'Tap behind the line to place an arrow cart.',`],
  [`'Archers on the wings, men-at-arms in the centre. There are no stakes yet.'`, `'Archers on the wings, men-at-arms in the middle, the kiln behind them.'`],
  [`A battle with ground or rules of its own explains them before the army is placed.`, `The card is read first, then the film runs.`],
  [`        if (why) toast(why, 2, null);`, `        if (why) toast(/English end/.test(why) ? 'Keep the companies this side of the brickyards.' : /wood/.test(why) ? 'There is no room there.' : why, 2, null);`],
  [`'Not enough crowns.'`, `'Not enough bricks.'`, true], [`fresh men from the baggage guard fill the ranks.`, `fresh men fill the ranks.`], [`fresh men from the baggage guard.</small>`, `fresh men.</small>`],
  [`crowns, but no council`, `bricks, but no rest`],
  [`toast('A thousand arrows come up from the baggage.', 2, null)`, `toast('A thousand arrows come across the bridge.', 2, null)`],
  [`\`His men lose heart. +\${e.crowns} crowns\``, `\`The rest lose heart. +\${e.crowns} bricks\``],
  [`float(\`Ransom +\${ransom.n}\``, `float(\`Clay for \${ransom.n} brick\${ransom.n > 1 ? 's' : ''}\``],
  [`'On the horsemen'`, `'On the riders'`], [`'Plate turns arrows this far off'`, `'Fired clay turns arrows this far off'`], [`'Points for plate armour'`, `'Points for fired clay'`], [`'For horses and light men'`, `'For riders and raw clay'`],
  [`\`The French are at \${D.standard.guns ? 'the guns' : D.id === 'bethencourt' ? 'the causeway' : 'the banners'}\``, `'They are at the kiln'`],
  [`toast('The French knights are riding down their own crossbowmen.', 4, 'ridden')`, `toast('The riders are going over their own slingers.', 4, 'ridden')`],
  [`e.agent.def.pavise ? 'Turned by the pavise' : e.agent.def.armour === 'plate' ? 'Glanced off his plate' : 'Glanced off'`, `e.agent.def.armour === 'plate' ? 'Skated off fired clay' : 'Glanced off'`],
  [`'Broadheads skate off plate. Switch to bodkins, or loose on the gold ring.'`, `'Broadheads skate off fired clay. Switch to bodkins, or loose on the gold ring.'`],
  [`'The archers drop their bows and go in with mallets and swords.'`, `'The archers drop their bows and go in by hand.'`], [`'Your company has gone in with mallets and swords.'`, `'Your company has gone in by hand.'`],
  [`The archers run out to meet them, and the French still have breath to fight.`, `The archers run out to meet them.`],
  [`<p>The battle waits for you.</p>`, `<p class="keys">W, A, S and D move the camera. I, J, K and L turn it. G opens the sluice. B takes a bow. Space waits.</p>`],
  [`won ? 'The French army is broken' : 'The line is broken',
    \`\${won ? '' : why()}<p>\${won ? \`All \${WAVES} waves beaten.\` : \`You held through \${b.wave} of \${WAVES} waves.\`}
     \${s.frenchLost} of \${s.frenchStart} French killed, routed or captured, \${s.captured} of them held for ransom.
     The English lost \${s.englishLost} men.</p>`, `won ? 'The gate is shut' : b.standard.alive ? 'The line is broken' : 'The kiln is out',
    \`\${won ? \`<p>\${D.won}</p>\` : why()}<p>\${won ? '' : \`You held \${b.wave} of \${WAVES} waves.\`} \${s.frenchLost} of \${s.frenchStart} went back to clay\${b.melted ? \`, \${b.melted} of them in the canal's water\` : ''}. \${s.englishLost} of yours fell.</p>`],
  [`     <p>\${Math.round(s.arrowsUsed).toLocaleString()} arrows loosed. \${PITS ? \`\${s.impaled} horses went down in the pits.\` : \`\${s.impaled} horses impaled on the stakes.\`} \${s.earned} crowns won in ransom and plunder.</p>
     \${won ? \`<p><i>\${D.won}</i></p>\` : ''}\${beside(`, `     \${beside(`],
  [`<p>You loosed \${stand.state.shots} arrows from your own bow and hit with \${stand.state.hits}, bringing down \${stand.state.kills}\${s.leaders ? \` and \${s.leaders} of the men who led the attacks\` : ''}. \${stand.state.perfects} left the string at the perfect moment.</p>`, `<p>With your own bow you loosed \${stand.state.shots} and brought down \${stand.state.kills}.</p>`],
  [`<p>The French reached \${D.standard.label.replace(/^The/, 'the')} and cut the guard down. However many men are left elsewhere, that ends the battle. \${D.shop && !b.stakeTotal ? 'With no stakes to stop them, draw your companies in close around it, with the men-at-arms outermost.' : 'Close the gaps in front of it, and keep a company or two near.'}</p>`, `<p>They reached the kiln. Keep a company close to it, and open the sluice on the jar-bearers.</p>`],
  [`When two of its three parts are gone, the battle is lost. `, ''],
];

const battle3d = [
  [`import { weapon, bannerCloth, chargeAtlas, coatFor, woolFor, kitFor, paviseMesh, trapperSheet, ENGLISH } from './arms.js';`, `import { weapon, bannerCloth, chargeAtlas, coatFor, woolFor, kitFor, paviseMesh, trapperSheet, ENGLISH } from './arms.js';\nimport { clay, kilnCloth, tabletFace, wallShield } from '@/render/clay.js';`],
  [`const shields = Promise.all(['france-shield', 'albret-surcoat', 'royal-shield'].map(heraldry));`, `const shields = Promise.resolve([tabletFace(), null, kilnCloth()]);`],
  // Yew's archers without the red cross of 1415
  [`folk: folk('Longbow', true)`, `folk: folk('Longbow', false)`], [`folk: folk('Bill', true)`, `folk: folk('Bill', false)`],
  // The heavy men are men of fired clay behind tall shields, on the plain man's body, not men in plate.
  [`const heavyKit = close => ({ ...headgear(close), lance: weapon('lance'), axe: weapon('axe'), sword: weapon('sword'), banner: weapon('banner'), ...(arms.france ? { flag } : {}), ...(old ? { shield: { geometry: heater(), arms: true, held: 'all' } } : {}) });`,
    `const heavyKit = () => ({ ...heads('Billman'), lance: weapon('lance'), axe: weapon('axe'), sword: weapon('sword'), banner: weapon('banner'), flag, shield: { geometry: wallShield(), held: 'all' } });`],
  [`    loadCrowd('ManAtArms', false, 420, { palette: true, coat: lords, mail, kit: heavyKit() }),`, `    loadCrowd('Billman', false, 420, { palette: true, normal: true, bare: true, folk: folk(), kit: heavyKit() }),`],
  [`    loadCrowd('ManAtArms', false, 300, { palette: true, coat: lords, mail, still: true, kit: headgear() }),`, `    loadCrowd('Bill', false, 300, { still: true, folk: folk('Bill', false), kit: heads('Bill') }),`],
  [`  for (const c of [archers, english, french, frenchLight, fallen, fallenEnglish]) scene.add(c.mesh);`, `  clay(french.mesh, 'fired'); clay(frenchLight.mesh, 'raw'); clay(fallen.mesh, 'spent'); clay(horses.root, 'horse');\n  for (const c of [archers, english, french, frenchLight, fallen, fallenEnglish]) scene.add(c.mesh);`],
  [`      loadCrowd('ManAtArms', false, NEAR, { near: true, normal: true, coat: lords, mail, kit: heavyKit(true) }),`, `      loadCrowd('Billman', false, NEAR, { near: true, normal: true, bare: true, folk: folk(), kit: heavyKit(true) }),`],
  [`    const wings = new T.Group();`, `    clay(pair[0].mesh, 'fired'); clay(pair[1].mesh, 'raw');\n    const wings = new T.Group();`],
  [`if (heavy) crowd.dress(k, dressOf(a)); else { crowd.is(k, a.id); crowd.colour(k, a.type === 'genoese' ? genoeseCoat(a) : woolFor(a)); }`, `crowd.is(k, a.id); crowd.colour(k, woolFor(a));`],
  [`if (old) crowd.cap(k, helmOf(a)); else if (!heavy) crowd.cap(k, headOf(a.id, 'foot'));`, `crowd.cap(k, a.id % 7 ? 'coif' : 'cap');`],
  [`const size = (.97 + .07 * off) * big, close3 =`, `const size = (heavy ? 1.1 + .06 * off : .95 + .09 * off) * (a.type === 'banner' ? 1.42 : 1) * big, close3 =`],
  [`if (a.type === 'torch' && a.state !== 'rout' && Math.random() < dt * 16) fx.burst('fire', w.x + .4 * big, 1.75 * big, w.z + .3, 1, .55);`, `if (a.type === 'torch' && a.state !== 'rout' && Math.random() < dt * 5) { fx.burst('drop', w.x + .3 * big, 1.5 * big, w.z + .2, 1, .5); if (Math.random() < .5) fx.mark(3, w.x, w.z, .35 * big, .5, 0, 0); }`],
  // They go back to being ground: a while after they fall they slump, and are gone.
  [`crowd.dress(i, man[5]); if (old) crowd.cap(i, man[8]); }`, `const id = abs(floor(x * 97 + z * 31)); crowd.is(i, id); crowd.cap(i, 'coif'); }`],
  [`      crowd.place(i, x, .15 * over * big - knees * big, z, yaw, big, way * (over - rock));`, `      const slump = fr ? .55 * smooth(sat((man[4] - 7) / 16)) : 0; if (slump > .54) continue;\n      crowd.place(i, x, .15 * over * big - knees * big - slump, z, yaw, big, way * (over - rock));`],
  [`crowd.colour(i, soiled.setRGB(1, 1, 1).lerp(MUDDY, min(1, max(0, man[4] - .7) / 2.5)));`, `if (!fr) crowd.colour(i, soiled.setRGB(1, 1, 1).lerp(MUDDY, min(1, max(0, man[4] - .7) / 2.5)));`],
  [`fx.fallen(x + sin(yaw) * way * .8, z + cos(yaw) * way * .8, .3)`, `fx.fallen(x + sin(yaw) * way * .8, z + cos(yaw) * way * .8, fr ? 0 : .3)`],
  [`dry: { agincourt: .1, river: .35, fields: .6, siege: .85, ridge: .75 }[look.name] ?? .5`, `dry: .9`],
  [`      } else if (e.type === 'impale') {`, `      } else if (e.type === 'melt') {\n        fx.burst('slop', e.x, .4, e.z, 3, 1.2); fx.burst('water', e.x, .5, e.z, 2, .9);\n      } else if (e.type === 'impale') {`],
];

const arms = [
  [`STEEL = [.27, .29, .32]`, `STEEL = [.42, .25, .10]`], [`HIDE = [.12, .065, .035]`, `HIDE = [.12, .065, .035], JAR = [.34, .17, .085]`],
  // a short bronze spear, a socketed axe and a sickle sword; a sling, and a jar of sea water carried on the shoulder
  [`crossbow: s => s.slab(`, `crossbow: s => { for (const x of [-.012, .012]) s.bar(HEMP, [x, .02, 0], [x * 2.6, -.42, .02], .007); return s.slab(HIDE, .012, [-.05, -.42], [.05, -.42], [.035, -.52], [-.035, -.52]).rod(-.51, -.43, .034, .034, [.5, .42, .32], 6); },\n  crossbowOld: s => s.slab(`],
  [`torch: s => s.rod(-.35, .5, .016, .02, OAK).rod(.42, .68, .034, .05, PITCH, 6),`, `torch: s => [[.16, .045], [.20, .09], [.26, .128], [.33, .154], [.41, .165], [.48, .152], [.54, .122], [.585, .086], [.61, .064], [.64, .062], [.665, .086]].reduce(([y, r], [y2, r2]) => (s.rod(y, y2, r, r2, JAR, 20), [y2, r2])) && s.rod(.63, .631, .06, .001, [.05, .10, .12], 14).rod(.41, .43, .168, .168, HIDE, 20).bar(JAR, [.066, .63, 0], [.15, .5, 0], .014).bar(JAR, [-.066, .63, 0], [-.15, .5, 0], .014),`],
];
const scenery = [
  [`import { makeFarLand, makeLand, makeWater } from './horizon.js';`, `import { makeFarLand, makeLand, makeWater } from './horizon.js';\nimport { babylon, LOOK } from '@/render/babylon.js';\nimport { makeWater as ourWater } from '@/../yew-short/render/water.js';`],
  [`export const lookOf = data =>`, `LOOKS.gate = LOOK;\nexport const lookOf = data =>`],
  [`const land = makeLand(`, `if (look.name === 'gate') return babylon({ scene, b, look, r, ground, fx, clock, noise, makeLand, makeFarLand, makeWater: ourWater });\n  const land = makeLand(`],
];
const ground = [
  // the yard is flat, the canal is cut across it behind the kiln, and beyond the wall the land goes down into the sea
  [`    if (look.name === 'river' && z > 10) {`, `    if (look.name === 'gate') {
      const sea = smooth(sat((-z - depth - 24) / 34)), cut = smooth(sat((z - 34.4) / 1.6)) * smooth(sat((45.6 - z) / 1.6));
      return -4.2 * sea - 2.1 * cut + (1 - sea) * (1 - cut) * smooth(sat((abs(x) - hw - 6) / 22)) * .5 * hill;
    }
    if (look.name === 'river' && z > 10) {`],
  [`look.name === 'river' && z > 20 && z < 66; z += wet`, `look.name === 'gate' && (z > 32 && z < 48 || z < -depth - 20 && z > -depth - 62); z += wet`],
  // the paving of the Processional Way: a middle strip of pale stone, red stone on each side, a curb of brick
  [`uniform float strips,`, `uniform float paved,strips,`], [`      strips: { value: g.strips || 0 },`, `      paved: { value: g.paved || 0 }, strips: { value: g.strips || 0 },`],
  [`    // ---- inside the town: trodden streets`, `    if(paved>0.){
      float ax=abs(p.x+(quick-.5)*.10), on=step(ax,9.4)*step(p.y,150.); vec2 slab=vec2(1.32,1.02), q=vec2(p.x,p.y+step(.5,fract(floor(p.x/slab.x)*.5))*.5); vec2 id=floor(q/slab), f=abs(fract(q/slab)-.5);
      float joint=smoothstep(.40,.47,max(f.x,f.y)+(rough-.5)*.05), tone=h1(id), lost=step(.955,h1(id+31.));
      vec3 lime=mix(vec3(.50,.44,.34),vec3(.66,.60,.48),tone)*(.78+.34*rough), red=mix(vec3(.30,.125,.085),vec3(.42,.20,.135),tone)*(.70+.5*rough); red=mix(red,vec3(.58,.50,.40),.55*smoothstep(.60,.72,vn(o*4.6+tone*40.)));
      vec3 stone=ax<3.5?lime:red; stone=mix(stone,vec3(.44,.31,.18)*(.7+.5*rough),step(8.5,ax)*step(ax,9.4));
      stone*=1.-.55*joint; stone=mix(stone,dirt*1.05,max(lost,smoothstep(.46,.78,mid*.62+quick*.42)*.62));
      col=mix(col,stone,on); grass*=1.-on; high=mix(high,.16-.10*joint-.10*lost+.03*tone,on); hollow=mix(hollow,.36+.25*joint,on);
      // a court of square burnt bricks inside the gate, and the brickmakers' floors
      float court=smoothstep(26.,20.,length((p-vec2(0.,gateZ+6.))*vec2(.55,1.))+(mid-.5)*9.)*(1.-on); vec2 t=fract(p/.62), tid=floor(p/.62); float tj=step(.86,max(t.x,t.y));
      col=mix(col,mix(vec3(.40,.27,.155),vec3(.54,.38,.235),h1(tid))*(.75+.4*rough)*(1.-.4*tj),court*.85); grass*=1.-court;
      // wet reed-green along the canal
      float bankside=smoothstep(7.5,1.,min(abs(p.y-34.4),abs(p.y-45.6))+(mid-.5)*5.)*(1.-on); col=mix(col,vec3(.105,.145,.040)*(.7+.7*quick),bankside*.8); grass=mix(grass,1.,bankside*.8);
      float canal=step(35.4,p.y)*step(p.y,44.6); col=mix(col,soil1*.42,canal*(1.-on)); grass*=1.-canal;
    }
    // ---- inside the town: trodden streets`],
];
const horizon = [
  [`    river: (x, z) => {`, `    // river plain to the south and to each side; to the north, beyond the wall, the sea
    gate: (x, z) => { const inland = step(-178, -120, z); return -4.2 * (1 - inland) + inland * (.7 + 7 * roll(x, z) * step(220, 700, hypot(x, z - 40))); },
    river: (x, z) => {`],
  [`{ tint = [.040, .046, .036], calm = 1, grain = 4 } = {}) {`, `{ tint = [.040, .046, .036], calm = 1, grain = 4, up = { value: 0 } } = {}) {`],
  [`calm: { value: calm } },`, `calm: { value: calm }, up },`],
  [`vertexShader: \`attribute float deep; varying vec3 p; varying float d;`, `vertexShader: \`attribute float deep; uniform float up; varying vec3 p; varying float d;`],
  [`p=vec3(position.x,position.y+ridge(position.z),position.z); d=deep;`, `p=vec3(position.x,position.y+up+ridge(position.z),position.z); d=deep+up;`],
  [`if (max(deep[k], deep[k + 1], deep[k + w], deep[k + w + 1]) < -.05) continue;`, `if (max(deep[k], deep[k + 1], deep[k + w], deep[k + w + 1]) < -2.05) continue;`],
  [`  const m = new T.Mesh(g, mat); m.renderOrder = 1; m.name = 'Water'; scene.add(m);`, `  const m = new T.Mesh(g, mat); m.renderOrder = 1; m.name = 'Water'; m.frustumCulled = false; scene.add(m); return m;`],
];
export const CHANGES = { 'play.js': play, 'render/battle3d.js': battle3d, 'render/arms.js': arms, 'render/scenery.js': scenery, 'render/ground.js': ground, 'render/horizon.js': horizon };
