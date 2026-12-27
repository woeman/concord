// A newcomer's path: the opening, the place, the table, the guide in play, the ending. Pictures go to the folder given.
//   node tools/serve.mjs &  then  node tests/guide/play.mjs [folder]
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const out = process.argv[2] || '/tmp', B = process.env.BASE || 'http://127.0.0.1:8100', bad = [], ok = (t, v) => { console.log(v ? 'ok  ' : 'NO  ', t); if (!v) bad.push(t); };
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: 1440, height: 900 } });
p.on('pageerror', e => bad.push('page: ' + e.message)); const shot = k => p.screenshot({ path: `${out}/play-${k}.png` });
await p.addInitScript(() => localStorage.setItem('anatolia81.view', 'flat')); // the flat board: this is a test of the guide, not of the 3D
await p.goto(B + '/concord/'); ok('a first visit begins with the question', await p.locator('#scene h2').innerText() === 'What do you carry when the water takes everything else?');
await p.keyboard.press('Tab'); await p.click('[data-say=yew]'); await p.keyboard.press('Enter'); await p.keyboard.press('Enter'); await p.click('[data-on]');
await p.click('[data-send="2"]'); await p.waitForTimeout(900); await shot('falcon'); await p.waitForSelector('.landed'); ok('the lamp lands in Vassalia', /In Vassalia/.test(await p.locator('.landed').innerText()));
await p.click('[data-begin]'); ok('the title follows', await p.locator('#plate').isVisible() && !await p.locator('.landed').count());
await p.reload(); ok('and the opening is not shown twice', await p.locator('#plate').isVisible());
await p.click('#set'); await p.waitForSelector('.aims'); await p.keyboard.press('Escape'); await p.waitForTimeout(900); ok('Escape goes back to the map', await p.locator('#plate').isVisible());
await p.click('#set'); await p.click('#scene [data-begin]'); await p.waitForSelector('.seat iframe');
const frame = async g => { for (let i = 0; i < 90; i++) { const f = await (await p.$(`.seat[data-g=${g}] iframe`)).contentFrame(); if (await f?.evaluate(() => !!window.CONCORD?.slip && document.readyState === 'complete').catch(() => 0)) return f; await p.waitForTimeout(500); } throw Error(g + ' did not open'); };
const V = await frame('vassalia'), A = await frame('agora'); await p.waitForTimeout(2500);
await A.evaluate(() => CONCORD.slip('A caravan from Maysan', '1 gold', 'camel')); await V.evaluate(() => CONCORD.slip('You beat Hana', '1 Food', 'lamp')); await p.waitForTimeout(600); await shot('table');
await V.evaluate(() => document.body.dispatchEvent(new KeyboardEvent('keydown', { code: 'Digit0', altKey: true, bubbles: true }))); await p.waitForSelector('#guide[open]'); ok('Alt and 0 opens the guide from inside a game', true);
await p.click('[data-tab=sofar]'); ok('it lists what crossed', await p.locator('.far li').count() === 2); await p.waitForTimeout(1200); await shot('sofar');
await p.keyboard.press('Escape'); ok('Escape closes it', await p.waitForSelector('#guide:not([open])', { state: 'attached', timeout: 9000 }).then(() => true, () => false));
// The ending, with the games' windows left empty and their last standing written for them.
await p.route('**/concord/play/?*', r => r.fulfill({ contentType: 'text/html', body: '' })); await p.click('#home'); await p.click('#set'); await p.click('#scene [data-begin]'); await p.waitForSelector('.seat');
await p.evaluate(() => { const id = JSON.parse(localStorage['concord.last']), st = (g, v) => { localStorage[`concord.${id}.st.${g}`] = JSON.stringify(v); }; st('agora', { hp: 20, left: 1, over: { won: true, place: 1 } }); st('vassalia', { round: 7, of: 7, score: 21, place: 1, said: 'grain', over: { won: true } }); new BroadcastChannel('concord').postMessage({ s: id, from: 'agora', what: 'standing' }); });
await p.waitForSelector('#ending:not([hidden])', { timeout: 15000 }); await p.waitForTimeout(1500); ok('the ending gives your first answer back', /each other/.test(await p.locator('#ending').innerText())); await shot('ending');
console.log(bad.length ? 'PROBLEMS\n' + bad.join('\n') : 'All well.'); await b.close(); process.exit(bad.length ? 1 : 0);
