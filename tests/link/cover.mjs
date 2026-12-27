// Checks the one loading picture (shell/cover/cover.js): nothing of a game is ever seen before it is ready and dressed, all games
// appear together, and nobody is kept waiting by a game that is slow or cannot be reached.
//   node tools/serve.mjs, then node tests/link/cover.mjs two,failed      two three again slow failed apart phone back limestone; all of them if none are named
// The drawing itself is left out, so any machine keeps up. Each is a browser of its own, so they can run side by side.
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const B = (process.env.AT || 'http://127.0.0.1:8100') + '/concord/', want = process.argv[2]?.split(','), bad = [], ok = (name, t, yes, more = '') => { console.log(yes ? 'ok  ' : 'BAD ', name + ':', t, more); if (!yes) bad.push(t); };
const RUNS = {
  two: { games: ['vassalia', 'agora'] }, three: { games: ['vassalia', 'agora', 'yew'] }, limestone: { games: ['agora', 'yew'], theme: 'limestone' }, phone: { games: ['vassalia', 'agora'], size: [390, 780] },
  slow: { games: ['vassalia', 'agora'], block: [/Agora\/bestiary\/modes\/js\/agora\/view\.js/, 'hang'] }, failed: { games: ['vassalia', 'agora'], block: [/Agora\/bestiary\/modes\/agora\.html/, 'abort'] },
  again: { games: ['vassalia', 'agora'] }, apart: { games: ['vassalia', 'agora'] }, back: { games: ['vassalia', 'agora'] },
};
for (const [name, r] of Object.entries(RUNS)) {
  if (want && !want.includes(name)) continue;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] }), ctx = await b.newContext({ viewport: { width: r.size?.[0] || 1280, height: r.size?.[1] || 760 } });
  await ctx.addInitScript(([g, th]) => {
    for (const K of [WebGLRenderingContext, WebGL2RenderingContext]) for (const f of ['drawArrays', 'drawElements', 'drawArraysInstanced', 'drawElementsInstanced', 'blitFramebuffer', 'generateMipmap', 'clear']) if (K.prototype[f]) K.prototype[f] = () => {};
    if (!localStorage['concord.first']) { localStorage['concord.first'] = '"none"'; localStorage['concord.view'] = '"beside"'; localStorage['concord.pick'] = JSON.stringify({ games: g, n: 1 }); if (th) localStorage['concord.theme'] = th; }
    if (window === top) { // looks many times a second for a game that can be seen and is not ready
      window.SEEN = []; let was = ''; setInterval(() => {
        if (document.querySelector(':is(#cover, #goals):not(.out)')) return;
        for (const s of document.querySelectorAll('.seat')) { const v = s.querySelector('.veil,.gone'), f = s.querySelector('iframe'); if (s.hidden || v && !v.classList.contains('out') || !f?.getAttribute('src')) continue; const w = f.contentWindow; if (!w?.CONCORD?.dressed && w?.CONCORD_DOOR !== 'rest') { const t = `${s.dataset.g || 'game'} ${w?.CONCORD?.far ?? 'not begun'}`; if (t !== was) SEEN.push(was = t); } }
      }, 40);
    }
  }, [r.games, r.theme]);
  const p = await ctx.newPage(); p.setDefaultTimeout(70000); const errs = []; const listen = q => q.on('pageerror', e => errs.push(e.message)); listen(p);
  if (r.block) await ctx.route(r.block[0], x => r.block[1] === 'abort' ? x.abort() : undefined);
  const up = (q = p) => q.waitForSelector('#cover'), gone = (q = p) => q.waitForFunction(() => !document.querySelector('#cover:not(.out)')), secs = t => ((Date.now() - t) / 1000).toFixed(1) + 's';
  const early = async (q = p) => ok(name, 'no game is seen before it is dressed', !(await q.evaluate(() => SEEN)).length, (await q.evaluate(() => SEEN)).join(', '));
  const lifted = (q = p) => q.evaluate(() => [...document.querySelectorAll('.seat iframe')].filter(f => f.offsetParent).every(f => f.contentWindow.CONCORD?.dressed && !f.contentWindow.CONCORD.covered() && !f.closest('.seat').inert));
  const begin = async () => { await p.waitForSelector('#set:not([disabled])'); await p.click('#set'); await p.click('[data-begin]'); await up(); await p.waitForSelector('#goals'); if (name !== 'three') await p.click('#goals .skip'); };
  await p.goto(B); await begin(); let t = Date.now();
  if (r.block) {
    await p.waitForSelector('#cover button:not([hidden])'); ok(name, 'a way on is offered', true, secs(t)); if (name === 'failed') ok(name, 'and it says which game', /Agora/.test(await p.evaluate(() => document.querySelector('#cover [data-how=failed]')?.innerText || '')));
    await p.waitForSelector('#cover [data-g=vassalia][data-how=ready]'); await p.click('#cover button'); await gone(); ok(name, 'the other game can be played', await p.evaluate(() => { const f = document.querySelector('.seat[data-g=vassalia] iframe'); return !f.contentWindow.CONCORD.covered() && !f.closest('.seat').inert; }));
    ok(name, 'the late one is covered in its seat', !!await p.$('.seat[data-g=agora] .veil')); await ctx.unroute(r.block[0]); await early();
    if (name === 'failed') { await p.click('.veil button'); await p.waitForFunction(() => !document.querySelector('.veil:not(.out)') && document.querySelector('.seat[data-g=agora] iframe').contentWindow.CONCORD?.dressed); ok(name, 'Try again brings it to the table', await lifted()); await early(); }
  } else {
    await gone(); ok(name, 'the picture goes when every game is ready', await lifted(), secs(t)); await early();
    const v = p.frames().find(f => /Anatolia/.test(f.url())); if (v) ok(name, 'Vassalia opens on its own map, with no menu built', await v.evaluate(() => S.easy === 1 && V3.built === S.map && document.getElementById('title').hidden && !TITLE3D.info()), await v.evaluate(() => V3.built));
  }
  if (name === 'again') { t = Date.now(); await p.reload(); await up(); await gone(); ok(name, 'the same when a saved match is opened again', await lifted(), secs(t)); await early(); await p.click('#home'); await p.click('#back'); await up(); await gone(); ok(name, 'and by the button on the first page', await lifted()); await early(); }
  if (name === 'back') { await p.click('#home'); ok(name, 'leaving takes everything down', !await p.$('#cover')); await begin(); await p.waitForTimeout(700); await p.click('#home'); await p.waitForTimeout(500); ok(name, 'and in the middle of the wait', !await p.$('#cover') && await p.isVisible('#set')); await begin(); await gone(); ok(name, 'the next match opens behind it too', await lifted()); await early(); }
  if (name === 'apart') {
    await p.click('[data-v=apart]'); const ws = []; for (const g of r.games) { const [w] = await Promise.all([ctx.waitForEvent('page'), p.click(`[data-open=${g}]`)]); listen(w); ws.push(w); } t = Date.now();
    for (const [i, w] of ws.entries()) { await gone(w).catch(() => {}); await w.waitForFunction(() => document.querySelector('iframe')?.contentWindow.CONCORD?.dressed); ok(name, `${r.games[i]}'s own window`, await lifted(w), secs(t)); await early(w); }
    await p.click('[data-v=beside]'); await up(); await gone(); ok(name, 'and back at the table', await lifted()); await early();
  }
  ok(name, 'no errors', !errs.length, [...new Set(errs)].join(' / ').slice(0, 300)); await b.close();
}
process.exit(bad.length ? 1 : 0);
