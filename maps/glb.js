// Reads one of Concord's painted models (.glb, or .glbz, which is the same file gzipped) into a shape and its picture, one unit wide.
// Used by the maps that bring pieces of their own. A plain script for the game's page; it needs only three.js.
const CONCORD_GLB = (() => {
  const AR = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, TOP = { 5120: 127, 5121: 255, 5122: 32767, 5123: 65535 }, NC = { SCALAR: 1, VEC2: 2, VEC3: 3 };
  return async url => {
    const T = THREE, r = await fetch(url); if (!r.ok) throw new Error(`${url}: ${r.status}`);
    const buf = await (/z$/.test(url) ? new Response(r.body.pipeThrough(new DecompressionStream('gzip'))) : r).arrayBuffer(), dv = new DataView(buf), jl = dv.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl;
    const read = i => {
      const a = j.accessors[i], v = j.bufferViews[a.bufferView], A = AR[a.componentType], c = NC[a.type], z = A.BYTES_PER_ELEMENT, at = bin + (v.byteOffset || 0) + (a.byteOffset || 0), step = (v.byteStride || c * z) / z, src = new A(buf.slice(at, at + ((a.count - 1) * step + c) * z)); if (a.type === 'SCALAR') return src;
      const out = new Float32Array(a.count * c), k = a.normalized ? 1 / TOP[a.componentType] : 1; for (let q = 0; q < a.count; q++) for (let e = 0; e < c; e++) out[q * c + e] = src[q * step + e] * k; return out;
    };
    const node = j.nodes.find(q => q.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], s = node.scale || [1, 1, 1], t = node.translation || [0, 0, 0], g = new T.BufferGeometry(), pos = read(pr.attributes.POSITION);
    for (let i = 0; i < pos.length; i++) pos[i] = pos[i] * s[i % 3] + t[i % 3];
    g.setAttribute('position', new T.BufferAttribute(pos, 3)); g.setAttribute('normal', new T.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new T.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new T.BufferAttribute(read(pr.indices), 1)); g.computeBoundingBox();
    const b = g.boundingBox, w = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); if (Math.abs(w - 1) > 0.02) { g.scale(1 / w, 1 / w, 1 / w); g.computeBoundingBox(); } g.computeBoundingSphere();
    const im = j.images[0], v = j.bufferViews[im.bufferView], at = bin + (v.byteOffset || 0), src = URL.createObjectURL(new Blob([buf.slice(at, at + v.byteLength)], { type: im.mimeType })), pic = new Image(); pic.src = src;
    try { await pic.decode(); } finally { URL.revokeObjectURL(src); }
    const tx = new T.Texture(pic); tx.flipY = false; tx.encoding = T.sRGBEncoding; tx.anisotropy = 8; tx.needsUpdate = true; return { g, tx };
  };
})();
