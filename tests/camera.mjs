// Does the camera do what the keys say, softly, in each game?   node tools/serve.mjs &  then  node tests/camera.mjs [vassalia|agora|yew]
// Real key presses and wheel turns are sent to the page, and the camera is read back. About a minute a game; run them side by side.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const only = process.argv[2], B = process.env.BASE || 'http://127.0.0.1:8100', MAP = process.env.MAP || 'irq', OUT = process.env.OUT;
let bad = 0; const say = (ok, what, got) => { if (!ok) bad++; console.log(ok ? '  ok  ' : ' FAIL ', what, got === undefined ? '' : JSON.stringify(got)); };
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
const open = async (q, size = { width: 900, height: 640 }) => { const p = await (await b.newContext({ viewport: size })).newPage(); p.on('pageerror', e => /reading 'state'/.test(e.message) && /three\.module/.test(e.stack) || say(false, 'page error', (e.stack || e.message).split('\n').slice(0, 4).join(' | '))); await p.goto(`${B}/concord/play/?s=camtest1&game=${q}`); return p; };
// (three.js complains once when drawing is switched off while it is still preparing: that is this test's doing)
const hold = async (p, k, ms = 600) => { await p.keyboard.down(k); await p.waitForTimeout(ms); await p.keyboard.up(k); await p.waitForTimeout(700); };
const r2 = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, +(+v).toFixed(2)]));

const GAMES = {
  async vassalia() {
    const p = await open('vassalia&map=' + MAP);
    await p.waitForFunction(() => window.CONCORD?.camera?.now && typeof S !== 'undefined' && S?.easy && myTurn(), null, { timeout: 120000, polling: 400 });
    // the board is stepped without being drawn, so this measures the camera and not this machine's graphics
    await p.evaluate(() => { const R = __v3().renderer; R.setAnimationLoop(null); R.setAnimationLoop = R.render = () => {}; window.path = []; setInterval(() => { V3.step(performance.now(), true); path.push({ ...CONCORD.camera.now, t: performance.now() }); }, 16); document.querySelectorAll('#concordAsk,#concordMeet').forEach(e => e.remove()); });
    const at = () => p.evaluate(() => CONCORD.camera.now), mid = () => p.evaluate(() => { CONCORD.camera.go(0); CONCORD.camera.jump(); V3.zoomBy(.4); CONCORD.camera.jump(); });
    for (const [k, part, sign] of [['w', 'z', -1], ['s', 'z', 1], ['a', 'x', -1], ['d', 'x', 1], ['j', 'th', 1], ['l', 'th', -1], ['i', 'ph', 1], ['k', 'ph', -1], ['z', 'd', -1], ['x', 'd', 1]]) {
      await mid(); const a = await at(); await hold(p, k); const c = await at(), off = Object.keys(a).filter(q => q !== part && Math.abs(a[q] - c[q]) > .02);
      say(Math.sign(c[part] - a[part]) === sign && Math.abs(c[part] - a[part]) > .1 && !off.length, `${k.toUpperCase()} changes ${part} alone`, [r2(a)[part], r2(c)[part], ...off]);
    }
    await mid(); await p.keyboard.down('Shift'); await p.keyboard.down('W'); await p.waitForTimeout(300); await p.keyboard.up('Shift'); await p.keyboard.up('w'); await p.waitForTimeout(600); const s0 = await at(); await p.waitForTimeout(300); say(Math.abs((await at()).z - s0.z) < .01, 'nothing sticks when Shift is let go first');
    // a trackpad: sixty small ticks. The picture must never lurch, and the place under the pointer must stay there
    await mid(); await p.mouse.move(600, 300); const spot = () => p.evaluate(() => { const v = __v3(), r = v.controls.domElement.getBoundingClientRect(), n = new THREE.Vector2((600 - r.left) / r.width * 2 - 1, 1 - (300 - r.top) / r.height * 2), c = new THREE.Raycaster(), o = new THREE.Vector3(); v.camera.updateMatrixWorld(); c.setFromCamera(n, v.camera); c.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), o); return [o.x, o.z]; });
    const g0 = await spot(), d0 = (await at()).d; await p.evaluate(() => { path.length = 0; }); for (let i = 0; i < 60; i++) await p.mouse.wheel(0, -8); await p.waitForTimeout(900);
    const g1 = await spot(), d1 = (await at()).d, jump = await p.evaluate(() => Math.max(...path.slice(1).map((q, i) => Math.abs(Math.log(q.d / path[i].d)) / Math.max(16, q.t - path[i].t) * 16)));
    say(d1 < d0 * .6 && Math.hypot(g0[0] - g1[0], g0[1] - g1[1]) < 1, 'the wheel zooms to the pointer', [d0, d1, Math.hypot(g0[0] - g1[0], g0[1] - g1[1])].map(v => +v.toFixed(2))); say(jump < .12, 'no lurch: most the zoom changed in one picture', +jump.toFixed(3));
    await mid(); const e0 = await spot(); await p.mouse.move(600, 300); await p.mouse.down(); await p.mouse.move(520, 340, { steps: 8 }); await p.waitForTimeout(500);
    const e1 = await p.evaluate(() => { const v = __v3(), r = v.controls.domElement.getBoundingClientRect(), c = new THREE.Raycaster(), o = new THREE.Vector3(); v.camera.updateMatrixWorld(); c.setFromCamera(new THREE.Vector2((520 - r.left) / r.width * 2 - 1, 1 - (340 - r.top) / r.height * 2), v.camera); c.ray.intersectPlane(new THREE.Plane(new THREE.Vector3(0, 1, 0), 0), o); return [o.x, o.z]; }); await p.mouse.up();
    say(Math.hypot(e0[0] - e1[0], e0[1] - e1[1]) < 2.5, 'dragged land stays under the hand', +Math.hypot(e0[0] - e1[0], e0[1] - e1[1]).toFixed(2));
    // the edge of the land: the board must not tip
    await mid(); const t0 = await at(); await hold(p, 'd', 2500); const t1 = await at(); say(Math.abs(t1.ph - t0.ph) < .01 && Math.abs(t1.th - t0.th) < .01 && Math.abs(t1.d - t0.d) < .1, 'stops at the edge without tipping', r2(t1));
    // clicks still pick
    const n = await p.evaluate(() => { S.sel = -1; CONCORD.camera.go(0); CONCORD.camera.jump(); V3.step(performance.now(), true); const i = S.f[S.hi].cap, q = V3.project(i), r = __v3().controls.domElement.getBoundingClientRect(); return [q[0] + r.left, q[1] + r.top, i]; }); await p.mouse.click(n[0], n[1]); await p.waitForTimeout(200); say(await p.evaluate(() => S.sel) >= 0, 'a click still chooses a province');
    await p.evaluate(() => { S.sel = -1; renderAll(); });
    const names = []; for (let i = 0; i < 4; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250); names.push(await p.locator('#concordView span').textContent()); } await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(250); names.push(await p.locator('#concordView span').textContent());
    say(new Set(names).size === 4 && names[4] === names[2], 'arrows step through the views, and back', names);
    const f0 = await at(); await p.evaluate(() => { const i = document.body.appendChild(document.createElement('input')); i.id = 'typehere'; i.focus(); }); await p.waitForTimeout(2500); Object.assign(f0, await at()); await p.keyboard.press('w'); await p.waitForTimeout(400); say(Math.abs((await at()).z - f0.z) < .01, 'nothing moves while a box has the keys');
    await p.evaluate(() => document.querySelector('#typehere').remove()); await p.waitForTimeout(900); const c0 = await at(); await p.keyboard.press('Control+a'); await p.waitForTimeout(300); say(Math.abs((await at()).x - c0.x) < .01, 'Ctrl or Command with a key is left alone');
    await p.setViewportSize({ width: 720, height: 875 }); await p.waitForTimeout(500); await p.keyboard.press('ArrowRight'); await p.waitForTimeout(200); say(await p.evaluate(() => { const r = document.querySelector('#concordView').getBoundingClientRect(); return r.width > 40 && r.left >= 0 && r.right <= innerWidth; }), 'the name of the view fits half a screen');
  },
  async yew() {
    for (const q of (process.env.BATTLE || 'sundering,ishtar,agincourt').split(',').map(b => 'yew&battle=' + b)) {
      console.log(' ' + q); const p = await open(q, { width: 640, height: 480 }); await p.waitForFunction(() => window.Yew?.field?.view && Yew.b, null, { timeout: 120000, polling: 400 });
      await p.evaluate(() => { Yew.field.renderer.render = () => {}; }); // measured, not drawn
      for (let i = 0; i < 60 && !await p.evaluate(() => { const see = e => e?.checkVisibility({ visibilityProperty: true, opacityProperty: true }); if (see(document.getElementById('ready')) && !see(document.getElementById('card'))) return true; [...document.querySelectorAll('button')].find(e => see(e) && (e.id === 'card-go' || /^skip$/i.test(e.textContent.trim())))?.click(); }); i++) await p.waitForTimeout(400);
      await p.waitForFunction(() => !Yew.field.shot && !Yew.field.fp, null, { timeout: 30000, polling: 300 });
      const at = () => p.evaluate(() => ({ ...Yew.field.view })), mid = () => p.evaluate(() => Object.assign(Yew.field.view, { x: 0, z: -22, yaw: Yew.field.view.base || 0, pitch: .8, dist: 90 }));
      for (const [k, part, sign] of [['w', 'z', -1], ['a', 'x', -1], ['s', 'z', 1], ['d', 'x', 1], ['j', 'yaw', 1], ['l', 'yaw', -1], ['i', 'pitch', -1], ['k', 'pitch', 1], ['z', 'dist', -1], ['x', 'dist', 1]]) {
        await mid(); const a = await at(); await p.keyboard.down(k); await p.waitForTimeout(350); const c = await at(); await p.keyboard.up(k); const off = ['x', 'z', 'yaw', 'pitch', 'dist'].filter(q => q !== part && Math.abs(a[q] - c[q]) > .02);
        say(Math.sign(c[part] - a[part]) === sign && !off.length, `${k.toUpperCase()} changes ${part} alone`, [r2(a)[part], r2(c)[part], ...off]);
      }
      const names = []; for (let i = 0; i < 6; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(150); names.push(await p.locator('#concordView span').textContent()); if (OUT) { await p.waitForTimeout(700); } } say(new Set(names).size === 6, 'arrows step through six views', names);
      await p.close();
    }
  },
  async agora() {
    const p = await open('agora&mode=saga&seed=5', { width: 900, height: 700 }); await p.waitForFunction(() => !!CONCORD.match?.(), null, { timeout: 120000, polling: 400 });
    // through the opening pages and the first counsel to the shop
    const step = () => p.evaluate(async () => { const G = CONCORD.match(), see = e => e?.checkVisibility({ visibilityProperty: true, opacityProperty: true }); const tale = document.querySelector('#tale.on .begin'); if (tale) { tale.click(); return 'tale'; } const b = [...document.querySelectorAll('button')].filter(see), t = b.find(e => /^(begin|skip|later|continue|got it|close)$/i.test(e.textContent.trim())) || b.find(e => 'later' in e.dataset); if (G.pending.length) { document.querySelector('#council [data-invite]')?.click(); [...document.querySelectorAll('.sage .btn')].at(-1)?.click(); return 'counsel'; } if (t) { t.click(); return t.textContent; } return ''; });
    for (let i = 0, quiet = 0; i < 30 && quiet < 3; i++) { quiet = await step() ? 0 : quiet + 1; await p.waitForTimeout(500); }
    await p.evaluate(async () => { window.M3 = await import(new URL('js/agora/fight3d.js', document.baseURI)); window.B3 = await M3.board3d(); for (const v of Object.values(B3)) if (v?.domElement && v.render) v.render = () => {}; const R = await import(new URL('js/agora/rules.js', document.baseURI)); R.autoTurn(CONCORD.match()); CONCORD.match().players[0].gold = 42; dispatchEvent(new Event('resize')); }); await p.keyboard.press('d'); await p.waitForTimeout(500); // one new shop, so the screen has caught up with the board
    const info = () => p.evaluate(() => { const C = B3.C, q = new THREE_V(C); return { ...q, view: M3.cameraViewLabel(), gold: CONCORD.match().players[0].gold, shop: JSON.stringify(CONCORD.match().players[0].shop), looking: M3.cameraLooking(), fight: document.querySelector('#fightView')?.value }; });
    // what the lens shows, in plain numbers: how large the middle of the board is drawn, where it falls, and which way the camera faces
    await p.evaluate(() => { window.THREE_V = function (C) { C.updateMatrixWorld(); const V = C.position.constructor, at = (x, y, z) => new V(x, y, z).project(C), a = at(-1, 0, 0), b = at(1, 0, 0), m = at(0, 0, 0), d = C.getWorldDirection(new V()); this.size = Math.hypot(b.x - a.x, b.y - a.y); this.x = m.x; this.y = m.y; this.face = Math.atan2(d.x, -d.z); this.down = -d.y; }; });
    const show = o => JSON.stringify(Object.fromEntries(Object.entries(o).filter(([k]) => k !== 'shop').map(([k, v]) => [k, typeof v === 'number' ? +v.toFixed(3) : v])));
    await p.waitForTimeout(800); let a = await info(), c; console.log('  shopping', show(a));
    console.log('  open:', await p.evaluate(() => [...document.querySelectorAll('.show,dialog[open],#tale.on,#council:not([hidden])')].map(e => e.id || e.className).join(' ')), await p.evaluate(() => CONCORD.match().pending.length)); if (OUT) await p.screenshot({ path: OUT + '/agora-1.jpg', type: 'jpeg', quality: 80 });
    // match 1 is held in a painted room (courts/ur.js), and a painting has nothing past its edge: X and the moving keys work once Z has brought the board closer
    const nearer = async ms => { await p.keyboard.down('Shift'); await hold(p, 'Z', ms); await p.keyboard.up('Shift'); };
    await nearer(900); c = await info(); say(c.size > a.size && c.gold === a.gold, 'shopping: Shift and Z zoom in', show(c)); a = c; await hold(p, 'x', 500); c = await info(); say(c.size < a.size * .97 && c.gold === a.gold, 'shopping: X zooms', show(c)); await nearer(900); c = await info();
    const g = c.gold, sh = c.shop; await p.keyboard.down('Shift'); await hold(p, 'D', 400); await p.keyboard.up('Shift'); a = await info(); say(a.x < c.x && a.gold === g && a.shop === sh, 'shopping: Shift and D move, and cost nothing', show(a));
    await p.keyboard.press('Escape'); await p.waitForTimeout(400); a = await info(); await p.keyboard.press('d'); await p.waitForTimeout(400); c = await info(); say(c.gold < a.gold, 'shopping: D alone still deals a new shop', [a.gold, c.gold]);
    a = await info(); await hold(p, 'l', 500); c = await info(); say(c.face > a.face + .05, 'shopping: L looks right', show(c)); await hold(p, 'j', 900); a = await info(); say(a.face < c.face - .05, 'shopping: J looks left', show(a)); await hold(p, 'k', 400); c = await info(); say(c.down > a.down, 'shopping: K looks down', show(c)); await hold(p, 'i', 700); a = await info(); say(a.down < c.down, 'shopping: I looks up', show(a));
    a = await info(); await hold(p, 'd', 400); c = await info(); say(a.gold === c.gold, 'while looking round, D moves and buys nothing', show(c)); if (OUT) await p.screenshot({ path: OUT + '/agora-2.jpg', type: 'jpeg', quality: 80 });
    await p.keyboard.press('Escape'); await p.waitForTimeout(500); const names = []; for (let i = 0; i < 3; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(300); names.push((await info()).view); } await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(300); names.push((await info()).view); say(new Set(names).size === 3 && names[3] === names[1], 'shopping: arrows step through the views, and back', names);
    await p.keyboard.press('Escape'); await p.waitForTimeout(400); await p.evaluate(() => document.querySelector('[data-a="fight"]').click()); await p.waitForFunction(() => document.querySelector('#battleCamera:not([hidden])') && M3.b3on, null, { timeout: 40000, polling: 200 }); await p.waitForTimeout(1500);
    if (OUT) await p.screenshot({ path: OUT + '/agora-3.jpg', type: 'jpeg', quality: 80 });
    const on = () => p.evaluate(() => !!document.querySelector('#battleCamera:not([hidden])'));
    await p.evaluate(() => { const s = document.querySelector('#fightView'); s.value = '1'; s.dispatchEvent(new Event('change', { bubbles: true })); }); await p.waitForTimeout(400); // the whole board, which stands still by itself
    for (const [k, test, what] of [['z', (a, c) => c.size > a.size, 'Z zooms in'], ['x', (a, c) => c.size < a.size, 'X zooms out'], ['z', (a, c) => c.size > a.size, 'Z zooms in again'], ['d', (a, c) => c.x < a.x, 'D moves right'], ['a', (a, c) => c.x > a.x, 'A moves left'], ['s', (a, c) => c.y > a.y, 'S moves down'], ['w', (a, c) => c.y < a.y, 'W moves up'], ['l', (a, c) => c.face > a.face, 'L looks right'], ['j', (a, c) => c.face < a.face, 'J looks left'], ['k', (a, c) => c.down > a.down, 'K looks down'], ['i', (a, c) => c.down < a.down, 'I looks up']]) {
      if (!await on()) { console.log('  the fight ended before', what); break; } a = await info(); await p.keyboard.down(k); await p.waitForTimeout(350); await p.keyboard.up(k); await p.waitForTimeout(250); c = await info(); say(test(a, c) && a.gold === c.gold, 'fight: ' + what, show(c));
    }
    if (await on()) { const v = []; for (const k of ['ArrowRight', 'ArrowRight', 'ArrowLeft']) { await p.keyboard.press(k); await p.waitForTimeout(200); v.push(await p.locator('#concordView span').textContent()); } say(new Set(v).size === 2 && v[2] === v[0], 'fight: arrows step through its views, and back', v); if (OUT) await p.screenshot({ path: OUT + '/agora-4.jpg', type: 'jpeg', quality: 80 }); }
  },
};
for (const g of only ? [only] : Object.keys(GAMES)) { console.log(g); await GAMES[g](); }
await b.close(); console.log(bad ? bad + ' failed' : 'all good'); process.exit(bad ? 1 : 0);
