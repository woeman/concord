// What a figure costs before it is ever drawn: faces, separate pieces, bones, and the graphics memory its pictures take once unpacked.
//   node tests/speed/weigh.mjs a.glb b.glb ...     A .glb only; nothing is opened in a browser.
import fs from 'node:fs'; import path from 'node:path';
const size = b => { // width and height from the first bytes of a png, jpeg or webp
  if (b.readUInt32BE(0) === 0x89504e47) return [b.readUInt32BE(16), b.readUInt32BE(20)];
  if (b.toString('latin1', 8, 12) === 'WEBP') { const k = b.toString('latin1', 12, 16); return k === 'VP8X' ? [1 + b.readUIntLE(24, 3), 1 + b.readUIntLE(27, 3)] : k === 'VP8L' ? [1 + (b.readUInt32LE(21) & 0x3fff), 1 + (b.readUInt32LE(21) >> 14 & 0x3fff)] : [b.readUInt16LE(26) & 0x3fff, b.readUInt16LE(28) & 0x3fff]; }
  if (b[0] === 0xff) for (let i = 2; i < b.length - 9;) { const m = b[i + 1]; if (m >= 0xc0 && m <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(m)) return [b.readUInt16BE(i + 7), b.readUInt16BE(i + 5)]; i += 2 + b.readUInt16BE(i + 2); }
  return [0, 0];
};
export function weigh(f) {
  const b = fs.readFileSync(f), n = b.readUInt32LE(12), j = JSON.parse(b.toString('utf8', 20, 20 + n)), bin = b.subarray(28 + n), prims = (j.meshes || []).flatMap(m => m.primitives);
  const pics = (j.images || []).map(i => { const v = j.bufferViews[i.bufferView]; return v ? size(bin.subarray(v.byteOffset || 0, (v.byteOffset || 0) + v.byteLength)) : [0, 0]; });
  return { file: Math.round(b.length / 1e4) / 100, faces: Math.round(prims.reduce((a, p) => a + (p.indices !== undefined ? j.accessors[p.indices].count : j.accessors[p.attributes.POSITION].count) / 3, 0)), pieces: prims.length, bones: Math.max(0, ...(j.skins || []).map(s => s.joints.length)), clips: (j.animations || []).length, pictures: pics.map(p => p.join('x')).join(' '), MB: Math.round(pics.reduce((a, [w, h]) => a + w * h * 4 * 4 / 3, 0) / 1048576 * 10) / 10 };
}
if (process.argv[1]?.endsWith('weigh.mjs')) console.table(Object.fromEntries(process.argv.slice(2).map(f => [path.basename(f, '.glb'), weigh(f)])));
