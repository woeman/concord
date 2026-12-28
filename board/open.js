// The bigger floor in the real page, for the trial. play/door.js calls this only when its address says &board=9x8 (or another size in
// size.js). The changed files are handed to the page through its own import map; everything else is Agora as it is.
import { SIZES, changes, change } from './size.js';
export async function bigger(html, size, page) {
  if (!SIZES[size]) throw Error('There is no such board.');
  const root = new URL('../', page), [C, R] = SIZES[size], edits = changes(size), own = f => new URL(f, import.meta.url).href, imports = {};
  if (size !== '7x8') {
    // the cameras fit the floor by its corners, which they keep as numbers; the painted floor is laid again at the new size
    edits['js/camera-views.js'] = [['for (const x of [-3.6,3.6]) for (const z of [whole ? -4.3 : .2,4.3])', `for (const x of [${-C / 2 - .1},${C / 2 + .1}]) for (const z of [whole ? ${-R / 2 - .3} : .2,${R / 2 + .3}])`]];
    edits['js/framing.js'] = [['[-3.5,3.5]) for (const z of [-4.25,4.25])', `[${-C / 2},${C / 2}]) for (const z of [${-R / 2 - .25},${R / 2 + .25}])`]];
    edits['modes/js/agora/fight3d.js'] = [['(8 / 2 + 1.35)', `(${R} / 2 + 1.35)`]]; // the 3D bench these pages leave out
    edits['js/saga/film.js'] = [['    let crops = null, asked', `    layFloor(T, root, shots, ${C}, ${R});\n    let crops = null, asked`], ["import {graphics} from '../display.js';", `import {graphics} from '../display.js';\nimport {layFloor} from '${own('floor.js')}';`],
      ['for (const [k, m] of Object.entries(shots)) m.visible = k === use; showing = use;', 'for (const [k, m] of Object.entries(shots)) m.visible = k === use; showing = use; root.userData.floor?.(use);']];
  }
  for (const [f, list] of Object.entries(edits)) {
    const url = new URL(f, root).href, r = await fetch(url); if (!r.ok) throw Error(r.status + ' ' + url);
    // a changed file lives at a made-up address, so what it asks for is written out in full
    const text = change(await r.text(), list, f).replace(/'(\.{1,2}\/[^'\s]+\.js)'/g, (m, p) => `'${new URL(p, url).href}'`);
    imports[url] = URL.createObjectURL(new Blob([text], { type: 'text/javascript' }));
  }
  return html.replace(/(<script type="importmap">)([\s\S]*?)(<\/script>)/, (m, a, json, z) => { const map = JSON.parse(json); Object.assign(map.imports, imports); return a + JSON.stringify(map) + z; });
}
