// Can a player read what each class does? Opens a match the way Concord does, lights a few classes, and reads Agora's own panels.
//   node tools/serve.mjs, then node origins/ten/trial/words.mjs [folder for pictures]
import { createRequire } from 'node:module'; import fs from 'node:fs'; const { chromium } = createRequire(import.meta.url)('playwright');
import { CLASSES, STEPS, words } from '../classes.js';
const AT = process.env.AT || 'http://127.0.0.1:8100', out = process.argv[2], bad = []; if (out) fs.mkdirSync(out, { recursive: true });
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const [name, size] of [['wide', { width: 1440, height: 820 }], ['small', { width: 390, height: 844 }]]) {
  const p = await b.newPage({ viewport: size, deviceScaleFactor: out ? 2 : 1 }); p.setDefaultTimeout(60000); p.on('pageerror', e => bad.push(name + ': ' + e.stack.split('\n').slice(0, 3).join(' ')));
  await p.addInitScript(() => { for (const f of ['drawElements', 'drawArrays', 'drawElementsInstanced', 'drawArraysInstanced']) WebGL2RenderingContext.prototype[f] = () => {}; }); // the 3D floor is left out: this is about the words
  await p.goto(AT + '/concord/README.md'); await p.evaluate(() => localStorage.setItem('concord.tenwords', JSON.stringify({ id: 'tenwords', n: 1, games: ['vassalia', 'agora'], map: 'irq', battle: 'sundering', mode: 'sundering', made: Date.now() })));
  await p.goto(`${AT}/concord/play/?game=agora&mode=sundering&s=tenwords&seed=11&tut=0&story=0`); await p.waitForFunction(() => window.CONCORD?.match?.());
  await p.evaluate(async () => {
    const R = await import(new URL('js/agora/rules.js', document.baseURI)), G = CONCORD.match(); window.T = await import(new URL('js/agora/traits.js', document.baseURI)); window.G = G;
    while (G.pending.length) { const q = G.pending[0], o = q.options?.[0]; R.answer(G, o?.id ?? o?.cid ?? o ?? 0); if (G.pending[0] === q) G.pending.shift(); }
    const me = R.you(G); me.gold = 90; me.lvl = me.level = 7; R.autoTurn(G); ['kusarikku', 'lamassu', 'humbaba', 'bahamut', 'girtablilu', 'roc', 'manticore'].forEach((cid, i) => { if (me.board[i]) me.board[i].cid = cid; });
    document.querySelector('#tale.on .begin')?.click(); dispatchEvent(new Event('resize'));
  });
  await p.waitForTimeout(2500); if (out) await p.screenshot({ path: `${out}/${name}-board.png` });
  const box = p.locator('.trait-book'); // the panel, by the button a player presses
  await p.evaluate(() => [...document.querySelectorAll('[data-catalogue], [data-bonds]')].find(b => b.offsetParent)?.click()); await p.waitForTimeout(600);
  if (!await box.count()) { bad.push(name + ': the panel did not open'); console.log(await p.evaluate(() => [...document.querySelectorAll('button')].filter(b => b.offsetParent).map(b => (b.id || '') + '.' + b.className + ' ' + Object.keys(b.dataset) + ' ' + b.textContent.trim().slice(0, 20)).join('\n'))); await p.close(); continue; }
  await p.locator('[data-filter="All"]').first().click();
  for (const k in CLASSES) {
    if (name === 'small') await p.evaluate(() => { document.querySelector('.trait-book').dataset.page = 'list'; });
    await p.locator(`[data-pick="${k}"]`).click(); await p.waitForTimeout(120);
    const r = await p.evaluate(() => { const d = document.querySelector('.trait-detail'), a = d.querySelector('.trait-head .trait-art'); return { head: d.querySelector('h3').textContent, kind: d.querySelector('.trait-head small').textContent, mark: a.dataset.crest, pic: getComputedStyle(a).backgroundImage, steps: [...d.querySelectorAll('.trait-steps > div')].map(s => [s.querySelector('b').textContent, s.querySelector('div').textContent]), wide: d.scrollWidth > d.clientWidth + 1 }; });
    const want = STEPS.map((n, i) => [String(n), words(k, i + 1)]);
    if (JSON.stringify(r.steps) !== JSON.stringify(want)) bad.push(`${name} ${k}: says ${JSON.stringify(r.steps)}`); if (r.head !== CLASSES[k].tag) bad.push(k + ' is headed ' + r.head); if (+r.mark < 0 || r.pic === 'none') bad.push(k + ' has no mark'); if (r.wide) bad.push(`${name} ${k}: wider than its panel`);
    if (out && ['guardian', 'brawler', 'hexer'].includes(k)) await p.screenshot({ path: `${out}/${name}-${k}.png` });
  }
  await p.close();
}
await b.close(); console.log(bad.length ? 'BAD ' + [...new Set(bad)].slice(0, 12).join('\n') : 'every class can be read, wide and small'); process.exit(bad.length ? 1 : 0);
