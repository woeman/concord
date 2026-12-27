// The real games must be untouched by a Concord session. Puts a save in each game's own slot, plays a little of a linked
// session in separate windows, then checks every key outside Concord's own is exactly as it was, and that each game still opens.
import { chromium } from '/opt/node22/lib/node_modules/playwright/index.mjs';
const B = process.env.BASE || 'http://127.0.0.1:8100', b = await chromium.launch({ args: ['--mute-audio'] }), ctx = await b.newContext({ viewport: { width: 1000, height: 700 } });
const p = await ctx.newPage(), bad = []; p.on('pageerror', e => bad.push(e.message));
await p.goto(B + '/concord/README.md');
await p.evaluate(() => { for (const k of ['vassalia.easy.v1', 'anatolia81.v1', 'agora-court', 'agora-saga', 'yew-campaign', 'yew-honours']) localStorage.setItem(k, '{"mine":"' + k + '"}'); localStorage.setItem('anatolia81.view', 'flat'); localStorage.setItem('concord.pick', '{"games":["vassalia","agora","yew"],"n":1}'); localStorage.setItem('concord.view', '"beside"'); localStorage.setItem('concord.first', '"none"'); });
const snap = () => p.evaluate(() => JSON.stringify(Object.keys(localStorage).filter(k => !/^concord/.test(k)).sort().map(k => [k, localStorage[k]])));
const was = JSON.parse(await snap()); await p.goto(B + '/concord/'); await p.click('#set'); await p.click('#scene [data-begin]'); await p.keyboard.press('Escape'); await p.click('[data-v=apart]'); // Escape ends the scenes of what each game is for
const win = {}; for (const g of ['vassalia', 'agora', 'yew']) { const [o] = await Promise.all([ctx.waitForEvent('page'), p.click(`[data-open=${g}]`)]); o.on('pageerror', e => bad.push(g + ': ' + e.message)); const w = win[g] = await (await o.waitForSelector('iframe')).contentFrame(); await w.waitForFunction(() => window.CONCORD?.ready, null, { timeout: 60000 }); console.log('own window:', g, w.url(), '|', (await o.locator('.ribbon').innerText()).replace(/\s+/g, ' ')); }
await win.vassalia.waitForFunction(() => typeof S !== 'undefined' && S?.easy && myTurn(), null, { timeout: 60000 });
await win.vassalia.evaluate(() => { const q = HINT.pick(S.hi); if (q.p >= 0 && S.pv[q.p].o === -1) doClaim(S.hi, q.p); renderAll(); EASY.save(); endTurnNow(); }); await p.waitForTimeout(5000);
const now = JSON.parse(await snap()), changed = was.filter(([k, v]) => now.find(n => n[0] === k)?.[1] !== v), added = now.filter(n => !was.some(w => w[0] === n[0])).map(n => n[0]);
console.log('changed:', JSON.stringify(changed), 'new, not Concord\'s:', added);
await p.evaluate(() => { for (const k of ['vassalia.easy.v1', 'anatolia81.v1', 'agora-court', 'agora-saga', 'yew-campaign', 'yew-honours']) localStorage.removeItem(k); });
for (const w of Object.values(win)) await w.page().close();
for (const u of ['/Anatolia/play/', '/Agora/', '/yew/play.html']) { const r = await p.goto(B + u); await p.waitForTimeout(1500); console.log('opens on its own:', u, r.status(), await p.title(), 'linked:', await p.evaluate(() => !!window.CONCORD)); }
console.log('errors', bad); await b.close();
