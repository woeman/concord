// Yew: Hold. A line of archers in gold, and horsemen who come at it out of the stone. Each wave breaks and sinks back. The
// line is still standing when the last has gone. The men and horses are Yew's own, moved by Yew's own code.
import { T, ss, mix, stone } from './kit.js'; import { makeRelief, SIZE } from './relief.js';
const Y = '/yew/'; const [{ loadCrowd }, { folk, headOf, loadHeads }, G, { makeHorses }, { trapperSheet, weapon }] = await Promise.all(['line.js', 'render/folk.js', 'render/gait.js', 'render/horses.js', 'render/arms.js'].map(f => import(Y + f)));
const MEN = [[-.62, .62], [-1.02, -.35], [-1.42, .55], [-1.80, -.40], [-2.2, .5]], FLOOR = -.945, END = 5.6;
// each wave: when it sets off, where it is stopped, when it goes back into the stone
const WAVES = [{ go: -1.1, stop: [1.15, 2.5], hit: 1.75, gone: 2.05 }, { go: 1.35, stop: [.92, 2.2], hit: 3.65, gone: 4.0 }];
export async function make(canvas) {
  const R = makeRelief(T, { w: SIZE, h: SIZE, canvas, stone: await stone(), layers: 3, cracks: '1.2', shape: `
    { float g=q.y-.285-.006*fbm(vec2(q.x*8.,1.)); H+=5.*(1.-ss(-.004,.004,g))-4.*(1.-ss(.0,.006,abs(g+.012))); al=.44; }` });
  const tall = 4.4, y = -FLOOR, x = -.42, light = g => { const a = new T.AmbientLight(0xffffff, 3.2); g.scene.add(a); return g; };
  const waves = await Promise.all(WAVES.map(async w => { const g = light(R.group({ tall, x, y, near: -1.0, far: 1.0 })); g.high = 34; g.base = 5; g.paint = .8; g.metal = [.50, .52, .54, .6]; const h = await makeHorses(trapperSheet(), 2); g.scene.add(h.root); const list = [0, 1].map(i => { const m = h.makeHorse(i); m.dress(i + 2, false); return m; }); return { ...w, g, h, list }; }));
  const g = light(R.group({ tall, x, y, near: -1.0, far: 1.05 })); g.high = 46; g.base = 7; g.gold = 1; g.paint = 1.1;
  const crowd = await loadCrowd('Longbow', true, MEN.length, { folk: folk('Longbow', true), kit: { ...(await loadHeads())('Longbow'), sidearm: weapon('sidearm') } }); g.scene.add(crowd.mesh);
  const men = MEN.map((_, i) => G.makeMan(i * 7 + 3, 'light')), plain = new T.MeshBasicMaterial({ color: 0xb09a78 });
  for (let i = 0; i < 4; i++) { const s = new T.Mesh(new T.CylinderGeometry(.012, .05, 1.25, 7), plain); s.position.set(-.08 - .13 * (i % 2), .38, -.75 + i * .5); s.rotation.z = -.88; g.scene.add(s); }
  // arrows: loosed by each man in turn, and gone when they land
  const shaft = new T.BoxGeometry(.62, .016, .016), head = new T.ConeGeometry(.03, .1, 5).rotateZ(-Math.PI / 2).translate(.33, 0, 0), flights = [];
  for (const [w, at] of WAVES.map((w, i) => [i, w.hit - .75])) MEN.forEach(([x, z], i) => { for (let k = 0; k < 2; k++) { const a = new T.Group(); a.add(new T.Mesh(shaft, plain), new T.Mesh(head, plain)); a.visible = false; g.scene.add(a); flights.push({ a, t: at + i * .09 + k * .42, x: x + .5, z, to: WAVES[w].stop[i % 2] + .2 + .1 * i }); } });
  let last = -.6;
  const doing = { run: 0, fight: 0, tired: 0, mud: 0, duck: 0, ready: 0 };
  function step(t, dt) {
    const shooting = t < WAVES[1].hit; MEN.forEach(([x, z], i) => { const m = men[i]; crowd.is(i, m.id); crowd.cap(i, headOf(m.id, 'archer')); G.rest(m, dt); G.shoot(m, shooting, t, dt, 1.5); crowd.place(i, x, 0, z, m.yaw, 1.06); G.tread(m, x, z, Math.PI / 2, 1.06, t, 1, doing); crowd.walk(i, m); crowd.animate(i, i % 4, t / 5 + i * .23, m.clip, m.shot, m.act); });
  }
  return { seconds: END, frame(t) {
    if (t < last) last = t - .05; while (last < t - 1e-4) { const n = Math.min(t, last + 1 / 24); step(n, n - last); last = n; } crowd.commit(MEN.length);
    for (const w of waves) {
      w.g.hide = t < w.go || t > w.gone + 1.2 && false; w.list.forEach((m, i) => { const speed = 5.6, slow = Math.max(0, w.hit - i * .15 - t), x = w.stop[i] + Math.min(9, slow * speed), fall = ss(0, .55, t - w.hit + i * .15) * (i ? .0 : .42); m.place(x, i ? -.55 : .5, -Math.PI / 2, 1); m.pose((w.go + 9 - slow) * speed, t, slow > 0 ? speed : 0, slow > 0 ? 0 : ss(0, .3, t - w.hit) * (1 - ss(.3, .9, t - w.hit)), fall); }); w.h.commit(w.list); w.g.sink = ss(w.gone, w.gone + .8, t);
    }
    for (const f of flights) { const u = (t - f.t) / .42; f.a.visible = u > 0 && u < 1; if (!f.a.visible) continue; f.a.position.set(mix(f.x, f.to, u), 1.45 + 1.1 * u * (1 - u) * 1.3 - .2 * u, f.z * (1 - u)); f.a.rotation.z = Math.atan2(1.43 * (1 - 2 * u) - .2, f.to - f.x); }
    g.glow = .02 + .10 * ss(4.4, 5.2, t); R.light.uLamp.value.set(.24 + .10 * ss(0, END, t), .93, .36); R.light.uPower.value = .95 * ss(-.3, .6, t) + .12 * ss(4.3, 5.3, t); R.draw(t);
  } };
}
