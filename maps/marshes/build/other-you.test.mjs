// Is the finale still fair with the Other You in it?   node maps/marshes/build/other-you.test.mjs [games = 800]
import { readFileSync } from 'node:fs'; import { quick } from '../../../tests/iran/game.mjs';
const rd = f => readFileSync(new URL('../' + f, import.meta.url), 'utf8'), N = +process.argv[2] || 800, map = rd('map.js'), look = rd('look.js'), other = rd('other-you.js');
for (const [say, lost] of [['no Other You', null], ['no record: Maysan and Basra', undefined], ['let all three go', ['Dhi Qar', 'Maysan', 'Basra']], ['let Basra go', ['Basra']], ['let Maysan go', ['Maysan']], ['held the whole south', []]]) {
  const play = quick({ map, look: look + (lost === null ? '' : other.replace("read() || ['Maysan', 'Basra']", lost === undefined ? "['Maysan', 'Basra']" : JSON.stringify(lost)) ) });
  let w = 0, m = 0, mirror = 0; for (let i = 0; i < N; i++) { const r = play('ahw', 5000 + i * 7919); w += r.won; m += r.margin; mirror += r.win === r.houses.at(-1); }
  console.log(`${say.padEnd(30)} you win ${(100 * w / N).toFixed(0)}%, the last rival ${(100 * mirror / N).toFixed(0)}%, by ${(m / N).toFixed(1)} points`);
}
// The same on Babylon, when it is the finale
const bab = f => readFileSync(new URL('../../babylon/' + f, import.meta.url), 'utf8');
for (const [say, lost] of [['Babylon, no Other You', null], ['Babylon, let all three go', ['Dhi Qar', 'Maysan', 'Basra']], ['Babylon, let Basra go', ['Basra']], ['Babylon, held the south', []]]) {
  const play = quick({ map: bab('map.js'), look: bab('look.js') + (lost === null ? '' : other.replace("read() || ['Maysan', 'Basra']", JSON.stringify(lost)).replace("S.map === 'bab' && match === 10", "S.map === 'bab'")) });
  let w = 0, m = 0, mirror = 0; for (let i = 0; i < N; i++) { const r = play('bab', 5000 + i * 7919, { head: -1 }); w += r.won; m += r.margin; mirror += r.win === r.houses.at(-1); }
  console.log(`${say.padEnd(30)} you win ${(100 * w / N).toFixed(0)}%, the last rival ${(100 * mirror / N).toFixed(0)}%, by ${(m / N).toFixed(1)} points`);
}
