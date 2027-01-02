// Matches that should not be in a round arena: one whose arena can't be fetched falls back to Agora's own court, and the other encounters never ask for one.   node tests/round/others.mjs   (tools/serve.mjs running; about a minute)
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright');
const B = process.env.AT || 'http://127.0.0.1:8100', WHO = { megiddo: [10, 'isr'], marib: [7, 'yem'], saga: [1, 'irq'] }; let bad = 0; const say = (ok, what, got) => { if (!ok) bad++; console.log(ok ? '  ok  ' : ' FAIL ', what, got === undefined ? '' : JSON.stringify(got)); };
const b = await chromium.launch({ args: ['--mute-audio', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const mode of ['megiddo', 'marib', 'saga']) {
  const p = await (await b.newContext({ viewport: { width: 900, height: 600 } })).newPage(), errors = [], asked = []; p.setDefaultTimeout(60000); p.on('pageerror', e => errors.push(e.message)); p.on('request', r => /courts\/round/.test(r.url()) && asked.push(r.url().split('/concord/')[1]));
  await p.route('**/courts/round/israel/**', r => r.abort());
  await p.goto(B + '/concord/README.md'); await p.evaluate(([m, n, map]) => localStorage.setItem('concord.others', JSON.stringify({ id: 'others', n, games: ['vassalia', 'agora'], map, battle: m, mode: m, made: Date.now() })), [mode, ...WHO[mode]]);
  await p.goto(`${B}/concord/play/?game=agora&mode=${mode}&s=others&seed=5&tut=0&story=0`); await p.waitForFunction(() => !!window.CONCORD?.match?.(), null, { polling: 400 });
  const got = await p.evaluate(async () => { const F = await import(new URL('js/agora/fight3d.js', document.baseURI)), B3 = await F.board3d(), { stand } = await import('/concord/courts/framing.js'); return { court: B3.arena?.theme || B3.arena?.name || !!B3.arena, round: !!CONCORD.round, low: stand.low, squares: B3.tiles.length }; });
  say(!got.round && !got.low && got.squares > 0, `${mode}: stands in Agora's own court`, got); if (mode !== 'megiddo') say(!asked.length, `${mode}: asks for nothing of the round arenas`, asked); say(!errors.length, `${mode}: no page errors`, errors.slice(0, 3)); await p.close();
}
await b.close(); process.exit(bad ? 1 : 0);
