// Runs Agora's own match in Node the way play/door.js opens it for one of Concord's matches: its swaps, the new champions, the numbers, the peoples and the rivals.
//   MODE=saga3 DRAW=7 node --import ./tests/origins/hook.mjs tests/origins/play.mjs --games 15
// MODE: saga, saga2 ... saga6, marib, dhiban, palmyra or megiddo, or all (every people at once, for bonus.mjs). DRAW: the shop's lot. OLD=1: as it was before the ten peoples (at Ur, with Sumer and Babylon apart). CAST=1: Ur's shared rivals
import {registerHooks} from 'node:module';
import fs from 'node:fs';
const A = p => new URL('../../../Agora/bestiary/' + p, import.meta.url).href, T = p => new URL('../../' + p, import.meta.url).href;
export const mode = process.env.MODE || 'saga', marib = ['marib', 'dhiban', 'palmyra', 'megiddo'].includes(mode), map = marib ? 7 : +(/\d/.exec(mode) || 1), draw = +process.env.DRAW || 7;
const C = globalThis.CONCORD = {session: 'trial', lands: process.env.LANDS ? process.env.LANDS : process.env.OLD ? '' : mode === 'all' ? 'sumer:9,hittites:9,persians:9,nabataeans:9,phoenicia:9,sheba:9,moab:9,palmyra:9,israel:9,babylon:9' : '?' + mode, iraqOrigins: !!process.env.OLD && mode === 'saga', marib};
globalThis.location = {search: process.env.SAVED ? '?mode=resume' + (marib ? '&yemen=1' : '') : marib ? `?mode=shallows&yemen=1&arena=sapphire-nocturne&layers=scholarly,fields&rivals=3&seed=${draw}` : `?mode=${mode}&seed=${draw}`};
class Storage { o = {}; get length() { return Object.keys(this.o).length; } key(i) { return Object.keys(this.o)[i] ?? null; } getItem(k) { return this.o[k] ?? null; } setItem(k, v) { this.o[k] = String(v); } removeItem(k) { delete this.o[k]; } }
globalThis.Storage = Storage; globalThis.localStorage = new Storage();
if (process.env.SAVED) for (const [k, v] of Object.entries(JSON.parse(fs.readFileSync(process.env.SAVED)))) localStorage.setItem(k, v);
// the swaps are read out of the door itself, so the trial can't fall behind it
const door = fs.readFileSync(new URL('../../play/door.js', import.meta.url), 'utf8'), swap = {};
for (const [, theirs, ours] of door.matchAll(/'((?:\.\.?\/)+js\/[\w/-]+\.js)': (?:ships \? '[^']+' : )?'((?:origins|link)\/[\w/-]+\.m?js)'/g)) if (!/music|rank-forms/.test(theirs)) swap[new URL('modes/' + theirs, A('')).href] = T(ours);
registerHooks({
  resolve(s, c, n) { if (s === 'three') return n(A('js/vendor/three.module.min.js'), c); if (s.startsWith('three/addons/')) return n(A('js/vendor/' + s.slice(6)), c); const r = n(s, c); return swap[r.url] ? {...r, url: swap[r.url]} : r; },
});
// link/agora.js seats the rivals the moment a match is made. The same line here, since that file needs a page
const cast = {}; globalThis.window = {CONCORD: cast}; new Function('window', fs.readFileSync(new URL('../../link/cast.js', import.meta.url), 'utf8'))(globalThis.window); delete globalThis.window;
Object.defineProperty(Object.prototype, 'foes', {configurable: true, set(v) {
  Object.defineProperty(this, 'foes', {value: v, writable: true, enumerable: true, configurable: true}); if (!Array.isArray(this.players) || !this.setup) return; const g = this;
  if (C.iraqOrigins) g.players.forEach((p, i) => { if (i && p.realm === 'mesopotamia') p.realm = i % 2 ? 'babylon' : 'sumer'; });
  if (C.open) g.players.forEach((p, i) => { if (i && !p.boss) p.realm = C.open[(g.seed + i) % C.open.length]; });
  if (process.env.CAST && mode === 'saga') { let r = g.seed >>> 0; const c = cast.pickCast(() => (r = (r * 48271 + 11) % 2147483647) / 2147483647); [...c.land, c.table].forEach((id, i) => { const x = cast.CAST[id], p = g.players[i + 1]; Object.assign(p, {realm: C.open && (x.people || x.origin) || C.iraqOrigins && x.people || x.realm, kind: x.kind}); if (i < 2) p.hp -= 10; }); }
}});
await import(T('origins/newcomers.js')); await import(T('origins/fair.mjs'));
if (process.env.FOES) (await import(A('modes/js/agora/layers.js'))).SAGA_FOES[map].drops = +process.env.FOES; // try another number of parts for the rivals
