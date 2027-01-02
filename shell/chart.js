// The small engraved chart on the first page: the real rivers, the real coasts, and where each place is.
// A river is lit when its game is chosen: the Euphrates for Vassalia, the Tigris for Agora, the Karun for Yew.
import { RIVERS, PLACES } from './places.js';
const W = 36.1, E = 52.4, N = 40.3, S = 25.7, K = 1 / Math.cos(33 * Math.PI / 180), at = ([lo, la]) => [(lo - W) * 10, (N - la) * K * 10].map(v => v.toFixed(1));
const COASTS = [
  [[47.7, 30.02], [48.1, 29.95], [48.6, 29.95], [49.1, 30.1], [49.6, 30.05], [50.1, 30.1], [50.4, 29.6], [50.8, 29], [51.1, 28.3], [51.4, 27.85], [52.6, 27.4], [54, 26.7], [54, 24], [51.6, 24.3], [51.55, 25.3], [51.25, 26.1], [50.9, 25.6], [50.75, 24.9], [50.2, 25.7], [50.15, 26.5], [49.65, 27], [48.85, 27.7], [48.4, 28.5], [48.1, 29], [47.95, 29.35], [47.75, 29.6]],
  [[48.9, 38.4], [49.1, 37.6], [50, 37.35], [51.2, 36.75], [52.6, 36.75], [54, 36.9], [54, 42], [49.4, 42], [49.5, 40.3], [49, 39.4]],
  [[36.15, 36.85], [35.85, 36.3], [35.75, 35.6], [35.95, 34.7], [35.5, 33.8], [35, 32.8], [34, 33], [34, 37], [35.5, 36.6]],
  [[34.9, 29.5], [34.6, 28.05], [35.2, 28], [35.7, 27.35], [36.45, 26.23], [37.27, 25.02], [38, 24], [34, 24], [34, 29]],
];
const LAKES = [[43, 38.6, 5, 3.6], [45.45, 37.7, 2.4, 6.4]];
const curve = pts => { const q = pts.map(at).map(p => p.map(Number)); let d = 'M' + q[0]; for (let i = 0; i < q.length - 1; i++) { const a = q[i - 1] || q[i], b = q[i], c = q[i + 1], e = q[i + 2] || c; d += `C${(b[0] + (c[0] - a[0]) / 6).toFixed(1)} ${(b[1] + (c[1] - a[1]) / 6).toFixed(1)} ${(c[0] - (e[0] - b[0]) / 6).toFixed(1)} ${(c[1] - (e[1] - b[1]) / 6).toFixed(1)} ${c[0]} ${c[1]}`; } return d; };
export function chart(n = 1) {
  if (n === 7) return maribChart();
  if (n > 7) return levantChart();
  return `<svg viewBox="0 0 ${((E - W) * 10).toFixed(0)} ${((N - S) * K * 10).toFixed(0)}" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
    <defs><pattern id="sea" width="4" height="3.2" patternUnits="userSpaceOnUse"><path d="M0 1.6h4" stroke="currentColor" stroke-width=".45" opacity=".55"/></pattern></defs>
    ${COASTS.map(c => `<path class="sea" d="${curve([...c, c[0]])}z"/>`).join('')}${LAKES.map(([lo, la, a, b]) => { const [x, y] = at([lo, la]); return `<ellipse class="sea" cx="${x}" cy="${y}" rx="${a}" ry="${b}"/>`; }).join('')}
    ${['vassalia', 'agora', 'yew', 'one'].map(k => `<path class="river" data-r="${k}" d="${curve(RIVERS[k])}"/>`).join('')}
    ${PLACES.slice(0, 7).map(p => { const [x, y] = at(p.at); return `<circle class="town" data-town="${p.n}" cx="${x}" cy="${y}" r="2.1"/>`; }).join('')}<circle class="here" r="5.2"/></svg>`;
}
// Keep the six older charts at their original scale. Marib uses a separate southern-Arabian inset.
const south = ([lo, la]) => [(lo - 39) * 12, (19.2 - la) * 12 / Math.cos(16 * Math.PI / 180)].map(v => v.toFixed(1));
function maribChart() {
  const path = points => 'M' + points.map(south).join('L') + 'Z', [x,y] = south(PLACES[6].at);
  const red = [[39,19.2],[41.2,19.2],[42.1,18.1],[42.6,16.3],[42.7,15.2],[43.3,13.1],[43.4,12.6],[42.6,12.2],[39,12.2]];
  const gulf = [[43.4,12.6],[45,12.7],[46.1,13.2],[48.5,14],[49.4,14.6],[52,15.3],[53.2,16.5],[55,17.5],[55,12.2],[43.4,12.2]];
  return `<svg viewBox="0 0 192 88" aria-hidden="true" preserveAspectRatio="xMidYMid slice"><defs><pattern id="sea" width="4" height="3.2" patternUnits="userSpaceOnUse"><path d="M0 1.6h4" stroke="currentColor" stroke-width=".45" opacity=".55"/></pattern></defs><path class="sea" d="${path(red)}"/><path class="sea" d="${path(gulf)}"/><circle class="town" data-town="7" cx="${x}" cy="${y}" r="2.1"/><circle class="here" r="5.2"/></svg>`;
}
// And the three in the Levant share one: the Mediterranean, the Jordan and its two lakes, the gulf at Aqaba and the Euphrates.
const levant = ([lo, la]) => [(lo - 30.5) * 13, (36.3 - la) * 13 / Math.cos(33 * Math.PI / 180)].map(v => v.toFixed(1));
function levantChart() {
  const line = points => 'M' + points.map(levant).join('L'), dots = PLACES.slice(7).map(p => { const [x, y] = levant(p.at); return `<circle class="town" data-town="${p.n}" cx="${x}" cy="${y}" r="2.1"/>`; }).join('');
  const sea = [[35.95, 36.7], [35.8, 35.9], [35.75, 35.5], [35.9, 34.9], [35.95, 34.5], [35.6, 34.2], [35.45, 33.8], [35.2, 33.2], [35.08, 32.9], [34.97, 32.83], [34.85, 32.3], [34.6, 31.8], [34.25, 31.3], [33.7, 31.1], [32.6, 31.05], [31.9, 31.5], [31, 31.6], [30.2, 31.3], [30.2, 36.7]];
  const gulfs = [[[35, 29.55], [34.85, 29.3], [34.6, 28.6], [34.9, 28.6]], [[32.55, 29.95], [32.3, 29.6], [32.6, 28.9], [33.1, 28.6], [33.5, 28.6], [32.8, 29.3]]], lakes = [[35.5, 31.45, 1.7, 6], [35.59, 32.82, 1.3, 1.9]];
  return `<svg viewBox="0 0 192 104" aria-hidden="true" preserveAspectRatio="xMidYMid slice"><defs><pattern id="sea" width="4" height="3.2" patternUnits="userSpaceOnUse"><path d="M0 1.6h4" stroke="currentColor" stroke-width=".45" opacity=".55"/></pattern></defs>${[sea, ...gulfs].map(c => `<path class="sea" d="${line(c)}Z"/>`).join('')}${lakes.map(([lo, la, a, b]) => { const [x, y] = levant([lo, la]); return `<ellipse class="sea" cx="${x}" cy="${y}" rx="${a}" ry="${b}"/>`; }).join('')}<path class="river" data-r="none" d="${line([[35.6, 32.7], [35.55, 32.3], [35.55, 31.8]])}"/><path class="river" data-r="vassalia" d="${line(RIVERS.vassalia.slice(8, 24))}"/>${dots}<circle class="here" r="5.2"/></svg>`;
}
export const where = n => n > 7 ? levant(PLACES[n - 1].at) : n === 7 ? south(PLACES[6].at) : at(PLACES[n - 1].at);
// Small signs, cut with one line, for the places and for the lamp of each game.
export const SIGNS = [null,
  'M3 37h34M6 37l1.500-9h25l1.500 9M10.500 28l1.200-7.500h16.600l1.200 7.500M15 20.500l.8-6h8.400l.8 6M17 37l1.600-22.500M23 37l-1.600-22.500M17.300 33h5.400M17.700 28h4.600M18.100 23.500h3.800M8 32l9-6M32 32l-9-6',
  'M2 37L14 12l3.500 5L23 6l15 31zM16 37v-6.500c0-4 1.800-6.500 4-8 2.200 1.500 4 4 4 8V37M23 6l-2.500 8 3.500 3.500M14 12l1 7',
  'M7 37V10M33 37V10M7 17h26M8.500 14.500h23M7 10h3v1.600h3v1.500h3.500M33 10h-3v1.600h-3v1.500h-3.500M12 17v20M28 17v20M10.500 19.500h3M26.500 19.500h3M17 37V26.500h6V37M16 26.500l4-3 4 3M4 37h32',
  'M3 37h34M6.500 37l.5-22M11.500 37l-.5-22M9 37V15M17.500 37l.5-22M22.500 37l-.5-22M20 37V15M28.500 37l.5-22M33.500 37l-.5-22M31 37V15M5 15h8M16 15h8M27 15h8M4 11.500c1-3 3-3 5-1.500 2-1.500 4-1.500 5 1.500M15 11.500c1-3 3-3 5-1.500 2-1.500 4-1.500 5 1.500M26 11.500c1-3 3-3 5-1.500 2-1.500 4-1.500 5 1.500',
  'M3 37h34M6 37V10h2.500V7H11v3h2.500v27M34 37V10h-2.500V7H29v3h-2.500v27M13.500 15H17v-2.500h2V15h2v-2.500h2V15h3.500M15.500 37V26c0-3 2-5 4.500-5s4.500 2 4.500 5v11M6 14.500h7.500M26.500 14.500H34M8.300 20h3M8.300 26h3M28.700 20h3M28.700 26h3',
  'M3 37h34M7 37V22C7 12 13 7 20 7s13 5 13 15v15M10.500 37V23c0-8 4.500-12 9.500-12s9.500 4 9.500 12v14M7 37V9M33 37V9M16 37V28h8v9M14 14.500V28M20 11v17M26 14.500V28M11 22h18M12 17h16',
];
SIGNS.push('M3 36h34M4 36V18l11-6h10l11 6v18M15 12v14M25 12v14M4 23h11M25 23h11M15 26h10M14 28l-5 8m17-8l5 8M3 13l10-6m14 0l10 6',
  // Dhiban: the round-topped stone beside the road. Palmyra: columns and a palm. Megiddo: the hill, its gate and the shaft beneath
  'M3 37h34M7 37V17C7 9 11 5 16 5s9 4 9 12v20M10.500 16h11M10.500 20.500h11M10.500 25h11M10.500 29.500h11M28 37c0-5 5-6 5-10s-3-5-3-9M35 37c0-4 3-6 3-10',
  'M3 37h34M5 11h19M6 14h17M7.500 14v23M11 14v23M13.500 14v23M17 14v23M19.500 14v23M23 14v23M31 37c-.5-7-.5-12 .5-18M31.500 19c-4-3-6-1-7 2M31.500 19c4-3 6-1 7 2M31.500 19c-2-5-5-5-7-4M31.500 19c2-5 5-5 7-4M31.500 19v-6',
  'M2 37L9 20h22l7 17zM9 20v-8h3v2.500h3V12h10v2.500h3V12h3v8M17 20v-3.500c0-2 1.300-3 3-3s3 1 3 3V20M20 24v9h9M17.500 24h5');
export const LAMP = '<svg class="lamp" viewBox="0 0 40 40" aria-hidden="true"><path class="fl" d="M20.500 6c1.800 4.200 5 6.500 5 10.700 0 3.300-2.200 5.300-5.300 5.300s-5.200-2-5.200-4.900c0-3.600 3.600-6 5.500-11.100z"/><path class="fl in" d="M20.600 13c.8 2 2.400 3.200 2.400 5.200a2.700 2.700 0 0 1-5.500 0c0-1.900 2-3 3.100-5.200z"/><path class="bw" d="M6 24.500h28c-.6 6-5.200 9.500-9.500 10v1.500h-9v-1.500C11.200 34 6.600 30.500 6 24.500zM17.500 24.500l1-2.500h3l1 2.500"/></svg>';
