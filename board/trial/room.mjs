// Is there room? Each court is a picture on a relief, so the relief says how high the ground really is. For each square a bigger
// floor would add round today's 7 by 8, the share of it that is level paving (within .12 of the floor), and what stands or drops there.
// node room.mjs
import { readFileSync } from 'node:fs';
const A = new URL('../../../Agora/bestiary/saga/film/', import.meta.url), C = new URL('../../courts/saga/film/', import.meta.url);
const COURTS = { 'birkleyn (2)': [C, 'birkleyn'], 'hegra (3)': [C, 'hegra'], 'sun court (4)': [A, 'sun-court'], 'ishtar gate (5)': [A, 'ishtar-gate'] };
function ground([dir, id]) {
  const all = JSON.parse(readFileSync(new URL(id + '.json', dir))), m = all.desk, bin = readFileSync(new URL(id + '.bin', dir)), buf = bin.buffer.slice(bin.byteOffset, bin.byteOffset + bin.byteLength);
  const q = new Uint16Array(buf, m.at, m.verts * 3), P = Float32Array.from(q, (v, i) => m.lo[i % 3] + v / 65535 * m.size[i % 3]), at = m.at + Math.ceil(q.byteLength / 4) * 4, I = m.wide ? new Uint32Array(buf, at, m.tris * 3) : new Uint16Array(buf, at, m.tris * 3);
  return (x, z) => { let top = -9; for (let i = 0; i < I.length; i += 3) { const [a, b, c] = [I[i] * 3, I[i + 1] * 3, I[i + 2] * 3], ax = P[a], az = P[a + 2], bx = P[b], bz = P[b + 2], cx = P[c], cz = P[c + 2];
    if (x < Math.min(ax, bx, cx) || x > Math.max(ax, bx, cx) || z < Math.min(az, bz, cz) || z > Math.max(az, bz, cz)) continue;
    const d = (bz - cz) * (ax - cx) + (cx - bx) * (az - cz); if (Math.abs(d) < 1e-9) continue; const u = ((bz - cz) * (x - cx) + (cx - bx) * (z - cz)) / d, v = ((cz - az) * (x - cx) + (ax - cx) * (z - cz)) / d; if (u < -1e-4 || v < -1e-4 || u + v > 1.0001) continue; top = Math.max(top, u * P[a + 1] + v * P[b + 1] + (1 - u - v) * P[c + 1]); } return top; };
}
const span = (a, b, n) => Array.from({ length: n }, (_, i) => a + (b - a) * (i + .5) / n), out = {};
for (const [name, where] of Object.entries(COURTS)) { const h = ground(where), o = out[name] = {};
  for (const [strip, xs, zs] of [['left column', span(-4.5, -3.5, 5), span(-4.25, 4.25, 24)], ['right column', span(3.5, 4.5, 5), span(-4.25, 4.25, 24)], ['far row', span(-3.5, 3.5, 21), span(-5.25, -4.25, 5)], ['near row', span(-3.5, 3.5, 21), span(4.25, 5.25, 5)]]) {
    const y = xs.flatMap(x => zs.map(z => h(x, z))), seen = y.filter(v => v > -8), level = seen.filter(v => Math.abs(v - .02) < .12).length / y.length; o[strip] = `${Math.round(100 * level)}% level, ${Math.min(...seen).toFixed(2)} to ${Math.max(...seen).toFixed(2)}`; } }
console.table(out);
