// The scenes at the start of a match, the ribbons, and the philosophers' cards, in a real browser. Needs tools/serve.mjs.
//   node tests/guide/goals.mjs [folder for pictures]      GAMES=vassalia,agora,yew   SIZE=1280x800   ONLY=scenes|cards
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const out = process.argv[2] || '/tmp', games = (process.env.GAMES || 'vassalia,agora').split(','), [w, h] = (process.env.SIZE || '1280x800').split('x').map(Number), B = process.env.BASE || 'http://127.0.0.1:8100/concord/', tag = `${games.length}-${w}`;
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), ctx = await b.newContext({ viewport: { width: w, height: h } }), bad = [], check = (t, ok, more = '') => { console.log(ok ? 'ok  ' : 'BAD ', t, more); if (!ok) bad.push(t); };
await ctx.addInitScript(g => { if (!localStorage['concord.first']) { localStorage['concord.first'] = '"none"'; localStorage['concord.pick'] = JSON.stringify({ games: g, n: 1 }); } }, games);
// this browser draws slowly, so the scenes wait to be told to go on instead of going on by themselves
await ctx.addInitScript(() => { if (window === top) { const was = window.setTimeout; window.setTimeout = (f, ms, ...a) => was(f, [5700, 5400, 5800].includes(ms) ? 1e7 : ms, ...a); } });
const p = await ctx.newPage(); p.setDefaultTimeout(90000); p.on('pageerror', e => bad.push('page: ' + e.message)); const shot = k => p.screenshot({ path: `${out}/goals-${tag}-${k}.png` });
const begin = async () => { await p.waitForSelector('#set:not([disabled])'); await p.click('#set'); await p.click('[data-begin]'); await p.waitForSelector('#goals article.on'); };
await p.goto(B); await begin();
if (process.env.ONLY !== 'cards') {
  const same = await p.evaluate(() => [...document.querySelectorAll('#goals article')].every(a => { const s = document.querySelector(`.seat[data-g=${a.dataset.g}]`), q = e => { const r = e.getBoundingClientRect(); return [r.x, r.y, r.width, r.height].map(Math.round).join(); }; return q(a) === q(s); })); check('each scene stands exactly over its own window', same);
  check('no game can take the keys yet', await p.evaluate(() => [...document.querySelectorAll('.seat')].every(s => s.inert)));
  for (const g of games) { await p.waitForSelector(`#goals[data-now=${g}] article.on[data-g=${g}]`); await p.waitForTimeout(3000); await shot(g); const d = await p.evaluate(g => { const v = document.querySelector(`#goals [data-g=${g}] video`); return v.currentTime; }, g); check(`${g}'s film is playing`, d > .3, d.toFixed(1) + 's'); await p.keyboard.press('ArrowRight'); }
  await p.waitForSelector('#goals.crossing'); await p.waitForTimeout(1800); await shot('flight'); await p.waitForTimeout(1900); await shot('landed');
  await p.keyboard.press('Escape'); await p.waitForFunction(() => !document.getElementById('goals')); check('Escape goes straight to the match, or to the loading picture', true); await p.waitForFunction(() => !document.querySelector('#cover'));
  check('the games have the keys back', await p.evaluate(() => [...document.querySelectorAll('.seat')].every(s => !s.inert)));
  await p.waitForFunction(n => [...document.querySelectorAll('.ribbon .how')].length === n, games.length);
  await p.waitForFunction(gs => gs.every(g => !!CONCORD.standing(g)), games).catch(() => {}); await p.waitForTimeout(1500); await shot('table');
  const r = await p.evaluate(() => [...document.querySelectorAll('.ribbon')].map(e => e.innerText.replace(/\s+/g, ' ')).join(' | ')); check('each ribbon says how you are doing', !/undefined|NaN/.test(r), r);
  // the second time they play together
  await p.click('#home'); await begin(); check('seen before: all at once', await p.evaluate(n => document.querySelectorAll('#goals article.on').length === n, games.length)); await p.waitForTimeout(3000); await shot('together'); await p.click('#goals .skip'); await p.waitForFunction(() => !document.getElementById('goals')); check('Skip works', true);
} else { await p.keyboard.press('Escape'); await p.waitForFunction(() => !document.getElementById('goals')); }
if (games.includes('agora')) {
  const f = await (await p.waitForSelector('.seat[data-g=agora] iframe')).contentFrame(); for (let i = 0; i < 90 && !await f.locator('.sage[data-plain]').count(); i++) { await f.evaluate(() => { const b = document.querySelector('#tale.on .begin'); if (b?.getClientRects().length) b.click(); }).catch(() => {}); await p.waitForTimeout(1000); } await f.waitForSelector('.sage[data-plain]'); await p.waitForTimeout(1500);
  const c = await f.evaluate(() => [...document.querySelectorAll('.sage')].map(e => e.innerText.replace(/\s+/g, ' '))); check('three plain cards', c.length === 3, '\n     ' + c.join('\n     ')); await shot('cards');
  for (const [i, k] of ['alfarabi', 'alghazali', 'ibnsina'].entries()) { const card = f.locator(`.sage[data-plain=${k}]`); if (!await card.count()) continue; await card.hover(); const film = card.locator('video'); for (let n = 0; n < 40 && !await film.evaluate(v => v.currentTime > 0); n++) await p.waitForTimeout(300); const t = await film.evaluate(v => v.currentTime); check(`${k} is acted out`, t > 0, t.toFixed(1) + 's'); if (!i || process.env.ALL) await shot('acts-' + k); }
  await f.locator('.sage summary').first().click(); await p.waitForTimeout(300); check('the full words open without inviting him', await f.evaluate(() => document.querySelectorAll('.sage').length === 3 && /%/.test(document.querySelector('.sage details[open]').innerText))); await shot('full');
}
check('no errors', !bad.filter(x => x.startsWith('page:')).length, bad.join(' / ')); await b.close(); process.exit(bad.length ? 1 : 0);
