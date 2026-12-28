// The last match remembers the first: the note match 1 leaves, what the page before match 6 says, and how the Other You begins.
//   node tools/serve.mjs &  then  node tests/link/remember.mjs [folder for pictures]     under a minute
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const B = process.env.BASE || 'http://127.0.0.1:8100', out = process.argv[2], bad = [], ok = (t, v, more = '') => { console.log(v ? 'ok  ' : 'NO  ', t, v ? '' : more); if (!v) bad.push(t); };
const b = await chromium.launch({ args: ['--mute-audio'] });
async function land(n, note) { // the land alone, in a match of its own
  const c = await b.newContext({ viewport: { width: 1000, height: 860 } }), p = await c.newPage(), s = 'remember' + n; p.on('pageerror', e => bad.push('page: ' + e.message));
  await p.goto(B + '/concord/README.md');
  const map = await p.evaluate(async ([n, s, note]) => { const { PLACES } = await import('/concord/shell/places.js'), q = PLACES[n - 1]; localStorage.setItem('anatolia81.view', 'flat'); if (note) localStorage.setItem('concord.remembers.south', JSON.stringify(note)); localStorage.setItem('concord.' + s, JSON.stringify({ id: s, n, games: ['vassalia'], flat: true, map: q.map, house: q.house, head: q.head })); return q.map; }, [n, s, note]);
  await p.goto(`${B}/concord/play/?game=vassalia&map=${map}&s=${s}`); await p.waitForFunction(() => typeof S !== 'undefined' && S?.easy && S.hi >= 0, null, { timeout: 60000 }); return p;
}
await Promise.all([
  (async () => { const p = await land(1); // the end of match 1
    const n = await p.evaluate(() => { const at = g => P.findIndex(q => q.n === g); S.pv[at('Dhi Qar')].o = S.hi; S.pv[at('Maysan')].o = S.hi; S.pv[at('Basra')].o = (S.hi + 1) % S.f.length; (S.concord ||= { seen: {}, renown: 0, sight: 1, lost: [] }).said = 'grain'; finish(); return JSON.parse(localStorage.getItem('concord.remembers.south')); });
    ok('match 1 keeps what you let go, what you carried and how it went', n.lost.join() === 'Basra' && n.said === 'grain' && typeof n.won === 'boolean', JSON.stringify(n)); })(),
  (async () => { const p = await land(6, { lost: ['Basra'], said: 'grain', won: true });
    const o = await p.evaluate(() => ({ ...S.otherYou, name: S.f[S.otherYou.j].name, in: S.otherYou.got.map(q => P[q].a), men: S.pv[S.f[S.otherYou.j].cap].a, usual: S.pv[S.f[(S.otherYou.j + 1) % S.f.length].cap].a, told: OTHER_YOU.told(), stand: CONCORD.standing('vassalia')?.you }));
    ok('let Basra go, and the Other You has land in Basra and more men', o.name === 'The Other You' && o.in.length === 1 && /Basra$/.test(o.in[0]) && o.men === o.usual + 2 && /you let Basra go/.test(o.told[1]), JSON.stringify(o)); const heard = await p.waitForFunction(() => CONCORD.standing('vassalia')?.you?.known, null, { timeout: 15000 }).catch(() => 0); ok('the last page will hear of it', heard);
    await p.mouse.click(500, 300); await p.waitForTimeout(2000); ok('it says so at your first touch', await p.evaluate(() => /The Other You holds/.test(document.getElementById('concordSlip')?.innerText || ''))); if (out) await p.screenshot({ path: out + '/remember-start.png' });
    const back = await p.evaluate(async () => { const o = S.otherYou, q = o.got[0], a = P[q].adj[0]; Object.assign(S.pv[a], { o: S.hi, a: 40 }); S.pv[q].a = 1; for (let i = 0; i < 12 && S.pv[q].o !== S.hi; i++) { S.pv[a].a = 40; S.pv[a].un = 0; doAttack(S.hi, a, q); } return { mine: S.pv[q].o === S.hi, back: OTHER_YOU.stand().back }; });
    ok('taking it back is remembered', back.mine && back.back.join() === 'Basra', JSON.stringify(back)); })(),
  (async () => { const p = await land(6, { lost: [], said: 'people', won: true });
    const o = await p.evaluate(() => ({ got: S.otherYou.got.length, men: S.pv[S.f[S.otherYou.j].cap].a - S.pv[S.f[(S.otherYou.j + 1) % S.f.length].cap].a, why: OTHER_YOU.told()[1] })); ok('hold the whole south, and they begin elsewhere, with more men', o.got === 1 && o.men === 3 && /kept the south/.test(o.why), JSON.stringify(o)); })(),
  (async () => { const p = await land(6);
    const o = await p.evaluate(() => ({ got: S.otherYou.got.length, why: OTHER_YOU.told()[1], known: S.otherYou.known })); ok('with no first match, it claims nothing about you', o.got === 2 && !o.known && !/first time/.test(o.why), JSON.stringify(o)); })(),
]);
await b.close(); console.log(bad.length ? bad.length + ' wrong: ' + bad.join('; ') : 'All well.'); process.exit(bad.length ? 1 : 0);
