// The country round the Israel board: Gilead, Ammon and Moab over the Jordan, Hermon under snow, the Arabah, the Negev and the dunes of Sinai.
// Scenery only: nothing here can be taken, clicked or counted. Made by build/beyond.py. A plain script for Vassalia's page; look.js calls it.
const ISR_BEYOND = (() => {
  const FILES = { far: 'beyond.webp', lie: 'beyond-lie.webp', sea: 'beyond-sea.webp', grain: 'beyond-grain.webp', shape: 'beyond.bin', life: 'beyond-life.json' };
  const SX = -160, SZ = -140, S = 512, MX = 96, MZ = 116; // the sheet, and the middle of it
  // image(name) and bytes(name) are look.js's own loaders
  async function load(image, bytes) {
    const [far, lie, sea, grain, shape, life] = await Promise.all([image(FILES.far), image(FILES.lie), image(FILES.sea), image(FILES.grain), bytes(FILES.shape), bytes(FILES.life)]);
    return { far, lie, sea, grain, shape: unfold(shape), life: JSON.parse(new TextDecoder().decode(life)) };
  }
  // The land is one big square cut corner to corner, and each triangle is halved again wherever the file says so. So the file holds only
  // a yes or no for each triangle and a height for each corner.
  function unfold(b) {
    const d = new DataView(b.buffer, b.byteOffset), M = d.getUint32(4, true), nv = d.getUint32(8, true), nb = d.getUint32(12, true), at = 16 + nv * 2; if (d.getUint32(0, true) !== 0x49535242) throw new Error('the far country is not as expected');
    const n = M + 1, ids = new Int32Array(n * n).fill(-1), P = [], hid = [], ix = [], rim = []; let used = 0, bit = 0;
    const v = (x, y) => { const k = y * n + x; if (ids[k] >= 0) return ids[k]; const c = d.getUint16(16 + used * 2, true); P.push(SX + x * S / M, (c & 0x7fff) / 1000 - 1, SZ + y * S / M); hid.push(c >> 15); if (x === 0 || y === 0 || x === M || y === M) rim.push(used); return ids[k] = used++; };
    v(0, 0); v(M, M); v(M, 0); v(0, M); const st = [[M, M, 0, 0, 0, M], [0, 0, M, M, M, 0]];
    while (st.length) {
      const [ax, ay, bx, by, cx, cy] = st.pop();
      if (Math.abs(ax - cx) + Math.abs(ay - cy) > 1 && bit < nb) { const s = b[at + (bit >> 3)] >> (bit & 7) & 1; bit++; if (s) { const mx = (ax + bx) >> 1, my = (ay + by) >> 1; v(mx, my); st.push([bx, by, cx, cy, mx, my], [cx, cy, ax, ay, mx, my]); continue; } }
      const i = v(ax, ay), j = v(bx, by), k = v(cx, cy); if (!(hid[i] && hid[j] && hid[k])) ix.push(i, j, k); // what the board or deep water covers is left out
    }
    // past the sheet the desert runs on to the edge of sight
    const turn = i => Math.atan2(P[i * 3 + 2] - MZ, P[i * 3] - MX); rim.sort((a, c) => turn(a) - turn(c)); const first = used; for (const i of rim) { P.push(MX + (P[i * 3] - MX) * 7, P[i * 3 + 1], MZ + (P[i * 3 + 2] - MZ) * 7); used++; }
    rim.forEach((i, q) => { const r = (q + 1) % rim.length, j = rim[r]; if (P[i * 3 + 1] < -0.2 && P[j * 3 + 1] < -0.2) return; ix.push(i, first + r, first + q, i, j, first + r); });
    const pos = new Float32Array(P); for (let t = 0; t < ix.length; t += 3) { const [a, c, e] = [ix[t] * 3, ix[t + 1] * 3, ix[t + 2] * 3]; if ((pos[c + 2] - pos[a + 2]) * (pos[e] - pos[a]) - (pos[c] - pos[a]) * (pos[e + 2] - pos[a + 2]) < 0) { const q = ix[t + 1]; ix[t + 1] = ix[t + 2]; ix[t + 2] = q; } } // every face looks up
    return { pos, ix: used > 65535 ? new Uint32Array(ix) : new Uint16Array(ix) };
  }

  // what is laid over the board's own ground shader: our paint, the lean of the land, and beds of rock where it is too steep for a picture laid flat
  const swap = (s, from, to) => { if (!s.includes(from)) { console.warn('Israel, far country: not found', from.slice(0, 50)); return s; } return s.replace(from, () => to); };
  function paint(s) {
    s = s.split('vDetW.xz').join('bP');
    s = swap(s, '#include <map_fragment>', `vec2 bU = vec2(3.0 * (vDetW.x + 160.0) + 5.0 * clamp(vDetW.x + 12.0, 0.0, 178.0), 3.0 * (vDetW.z + 140.0) + 5.0 * clamp(vDetW.z + 34.0, 0.0, 296.0)) / vec2(2426.0, 3016.0);
      vec4 bA = texture2D(uFar, bU); if (bA.a < 0.65) discard; vec3 bC = bA.rgb, bL = texture2D(uLie, bU).rgb * 2.0 - 1.004; vec2 bO = max(abs(vec2(vDetW.x - 96.0, vDetW.z - 116.0)) - 226.0, 0.0); float bE = smoothstep(0.0, 70.0, length(bO)); vec2 bQ = vec2(116.0 - vDetW.z, 96.0 - vDetW.x) / 256.0; // past the sheet: the coasts run on, and not as ruled lines
      if (bQ.x > 1.0 && vDetW.x < 96.0 + 27.0 * bQ.x + (bQ.x - 1.0) * 90.0 * texture2D(uNoise, vec2(vDetW.z * 0.0035, 0.3)).b) discard; if (bQ.y > 1.0 && vDetW.z < 116.0 + 33.0 * bQ.y + (bQ.y - 1.0) * 70.0 * texture2D(uNoise, vec2(vDetW.x * 0.0035, 0.7)).b) discard;
      bC = mix(bC, mix(vec3(0.27, 0.165, 0.085), vec3(0.40, 0.28, 0.17), texture2D(uNoise, vec2(vDetW.x, vDetW.z) * 0.004).b * 0.5 + texture2D(uNoise, vec2(vDetW.x, vDetW.z) * 0.017).b * 0.5) * mix(vec3(1.0), vec3(0.62, 0.80, 0.58), smoothstep(-120.0, -200.0, vDetW.z)), bE); bL *= 1.0 - bE; bL.xy += (texture2D(uNoise, vec2(vDetW.x, vDetW.z) * 0.011).rg - 0.502) * 0.8 * bE;
      vec3 bN = normalize(vec3(bL.x, sqrt(max(0.03, 1.0 - dot(bL.xy, bL.xy))), bL.y)); float bS = smoothstep(0.11, 0.36, 1.0 - bN.y), bW = bN.z * bN.z / max(0.001, bN.x * bN.x + bN.z * bN.z);
      vec2 bP = bS < 0.5 ? vec2(vDetW.x, vDetW.z) : bW > 0.5 ? vDetW.xy : vDetW.zy;
      float bR = mix(texture2D(uRock, vDetW.zy * 0.13).r, texture2D(uRock, vDetW.xy * 0.13).r, smoothstep(0.3, 0.7, bW)) * 0.6 + mix(texture2D(uRock, vDetW.zy * 0.41 + 0.3).r, texture2D(uRock, vDetW.xy * 0.41 + 0.3).r, smoothstep(0.3, 0.7, bW)) * 0.4 - 0.5;
      float bG = smoothstep(0.95, 1.10, bC.g / max(bC.r, 0.001)), bI = smoothstep(0.38, 0.50, bC.b);
      // low bushes where it is green and stones where it is bare, with clean edges however near the eye comes
      { float f = length(fwidth(vDetW.xz)) , k = 1.0 - smoothstep(0.05, 0.22, f); vec4 a = texture2D(uNoise, vDetW.xz * 0.31 + 0.2), b = texture2D(uNoise, vDetW.xz * 0.93); float h = a.b * 0.45 + b.b * 0.55, e = 0.015 + f * 0.25, n = smoothstep(0.60 - e, 0.60 + e, h);
        bC *= mix(vec3(1.0), mix(vec3(1.28, 1.24, 1.16), vec3(0.62, 0.74, 0.55), bG), n * k * (1.0 - bI) * (1.0 - bE)); }
      diffuseColor.rgb *= mix(vec3(1.10, 0.965, 1.0), vec3(1.0), bG);   // the game's ground leans to green; bare earth is held back from it
      diffuseColor.rgb *= bC * (1.0 + bR * bS * (2.1 - 1.1 * bG)) * (1.0 + 0.30 * bL.z);`);
    s = swap(s, '#include <alphamap_fragment>', 'diffuseColor.rgb = mix(diffuseColor.rgb, bC * (1.0 + 0.25 * bL.z), bI);\n#include <alphamap_fragment>'); // snow stays white
    s = swap(s, '#include <normal_fragment_begin>', '#include <normal_fragment_begin>\n normal = normalize((viewMatrix * vec4(bN, 0.0)).xyz);\n { float h = bR * bS * 0.10 * (1.0 - smoothstep(0.04, 0.14, length(fwidth(vDetW)))); vec3 sx = dFdx(-vViewPosition), sy = dFdy(-vViewPosition), a = cross(sy, normal), b = cross(normal, sx); float e = dot(sx, a); vec3 t = sign(e) * (dFdx(h) * a + dFdy(h) * b); normal = normalize(max(abs(e), 1e-6) * normal - t); }'); // the beds of rock stand out
    return 'uniform sampler2D uFar, uLie, uRock;\n' + (/uniform sampler2D uNoise/.test(s) || /,\s*uNoise\b[^;]*;/.test(s) ? '' : 'uniform sampler2D uNoise;\n') + s;
  }

  // c: { land, plantShape, sizes, geo, skin, top } from look.js; top is a tile's ground material, whose shader this one starts from
  function build(c) {
    const T = THREE, B = c.land.beyond, pic = (im, srgb, turn) => { const t = new T.Texture(im); t.flipY = false; if (srgb) t.encoding = T.sRGBEncoding; if (turn) t.wrapS = t.wrapT = T.RepeatWrapping; t.anisotropy = 8; t.needsUpdate = true; return t; };
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.BufferAttribute(B.shape.pos, 3)); const up = new Float32Array(B.shape.pos.length); for (let i = 1; i < up.length; i += 3) up[i] = 1; g.setAttribute('normal', new T.BufferAttribute(up, 3)); g.setIndex(new T.BufferAttribute(B.shape.ix, 1)); g.computeBoundingSphere();
    const far = pic(B.far, true), lie = pic(B.lie), rock = pic(B.grain, false, true), mat = new T.MeshStandardMaterial({ roughness: 0.95, metalness: 0, color: new T.Color(0.945, 0.969, 1) });
    mat.onBeforeCompile = (sh, r) => { c.top.onBeforeCompile(sh, r); Object.assign(sh.uniforms, { uFar: { value: far }, uLie: { value: lie }, uRock: { value: rock }, uNoise: sh.uniforms.uNoise || BOARDFX.U.uNoise }); sh.fragmentShader = paint(sh.fragmentShader); };
    mat.customProgramCacheKey = () => 'isr-beyond-' + (c.top.customProgramCacheKey ? c.top.customProgramCacheKey() : ''); mat.addEventListener('dispose', () => { far.dispose(); lie.dispose(); rock.dispose(); });
    const m = new T.Mesh(g, mat); m.receiveShadow = true; m.frustumCulled = false; m.renderOrder = 1; still(m);
    life(m, c, B.life); return m;
  }
  const still = m => { m.raycast = () => {}; m.userData.p = -1; return m; };
  const rnd = (i, s) => { const v = Math.sin(i * 127.1 + s * 311.7) * 43758.5453; return v - Math.floor(v); };
  // many copies of one shape: list of [x, z, y, size, turn], tint [r, g, b], squat (how tall for its width)
  function many(key, geometry, material, rows) {
    const T = THREE, m = new T.InstancedMesh(geometry, material, rows.length), q = new T.Quaternion(), up = new T.Vector3(0, 1, 0), tint = new T.Color();
    rows.forEach(([x, z, y, s, turn, t, squat = 1], i) => { q.setFromAxisAngle(up, turn === undefined ? rnd(i, 2) * 6.283 : turn); m.setMatrixAt(i, new T.Matrix4().compose(new T.Vector3(x, y - 0.02, z), q, new T.Vector3(s, s * squat, s))); const f = 0.88 + rnd(i, 7) * 0.22; m.setColorAt(i, tint.setRGB(t[0] * f, t[1] * f, t[2] * f)); });
    m.userData.key = key; m.receiveShadow = true; m.frustumCulled = false; return still(m);
  }
  function life(root, c, L) {
    const T = THREE, thin = (kind, g) => { const key = 'isr-far-' + kind; if (LOOK3D.shapes[key]) return LOOK3D.shapes[key]; if (typeof MAPFAR === 'undefined' || !MAPFAR) return g; const s = MAPFAR.sparse(g, kind === 'palm' ? 0.65 : kind === 'oak' ? 0.5 : 0.6).toNonIndexed(); s.userData = {}; s.computeBoundingBox(); s.computeBoundingSphere(); return LOOK3D.shapes[key] = s; }; // plainer copies to begin with; far.js thins them further with distance
    // far.js leaves out what is not in the picture, but only for shapes of 120 faces or more: a smaller one is given a few faces of no size
    const listed = (kind, g) => { const n = g.attributes.position.count, key = 'isr-far-listed-' + kind; if (n >= 360) return g; if (LOOK3D.shapes[key]) return LOOK3D.shapes[key]; const o = new T.BufferGeometry(); for (const a in g.attributes) { const q = g.attributes[a], z = q.itemSize, b = new Float32Array(366 * z); b.set(q.array.subarray(0, n * z)); for (let i = n; i < 366; i++) b.set(q.array.subarray(0, z), i * z); o.setAttribute(a, new T.BufferAttribute(b, z)); } o.computeBoundingBox(); o.computeBoundingSphere(); return LOOK3D.shapes[key] = o; };
    const tree = (kind, rows, plain) => { if (rows.length) root.add(many('tree-isrfar' + kind + (plain ? 'far' : ''), plain ? thin(kind, c.plantShape(kind)) : listed(kind, c.plantShape(kind)), new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, metalness: 0, side: T.DoubleSide }), rows)); }, k = n => c.sizes[n][2], of = (l, size, tint, squat) => l.map(([x, z, y, s]) => [x, z, y, s * size, undefined, tint, squat]);
    const oak = [k('oak') * 0.9, [0.82, 0.86, 0.84]]; const by = ([x, z]) => x < 114 && z > -6; // close to the board, where the eye can come near: only these get the full shape
    tree('oak', [...of(L.oak.filter(by), ...oak), ...of(L.acacia, k('oak') * 0.85, [1.45, 1.15, 0.95], 0.72)]); tree('oak', of([...L.oak.filter(r => !by(r)), ...L.oakfar], ...oak), true);
    tree('cypress', of(L.cypress, k('cypress') * 0.85, [0.95, 1.02, 1]), true); tree('olive', of(L.olive, k('olive') * 0.85, [0.58, 0.68, 0.50])); tree('palm', of(L.palm, k('palm') * 0.85, [1, 1, 1]), true); tree('vine', of(L.tamarisk, k('vine') * 1.1, [0.66, 0.64, 0.86]));
    if (c.geo.house1) { const g = c.geo.house1; if (!g.boundingBox) g.computeBoundingBox(); const B = g.boundingBox, w = Math.max(B.max.x - B.min.x, B.max.z - B.min.z);
      root.add(many('isr-far-house', house(w * 0.82), new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.95 }), L.house.map(([x, z, y, k, t]) => [x, z, y, k, t, [0.84, 0.80, 0.76]]))); }
    root.add(many('isr-far-tent', tent(), new T.MeshStandardMaterial({ color: new T.Color('#4a382c').convertSRGBToLinear(), roughness: 1, side: T.DoubleSide }), L.tent.map(([x, z, y, k, t]) => [x, z, y, k, t, [1, 1, 1]])));
  }
  // a plain house of mud brick: a flat roof with a low wall round it, a room on the roof, steps up to it and a walled yard. w is how wide it is, yard and all
  function house(w) {
    const T = THREE, P = [], N = [], C = [], lin = h => { const c = new T.Color(h).convertSRGBToLinear(); return [c.r, c.g, c.b]; }, wall = lin('#c2a57c'), pale = lin('#d3bb95'), roof = lin('#a98c66'), yard = lin('#ab8f69'), dark = lin('#3a2a1e');
    const quad = (a, b, c, d, n, t) => { for (const v of [a, b, c, a, c, d]) { P.push(v[0] * w, v[1] * w, v[2] * w); N.push(...n); C.push(...t); } };
    const box = (x0, x1, y0, y1, z0, z1, t, top = t) => {
      quad([x0, y1, z1], [x1, y1, z1], [x1, y1, z0], [x0, y1, z0], [0, 1, 0], top); quad([x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], [0, 0, 1], t); quad([x1, y0, z0], [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [0, 0, -1], t);
      quad([x1, y0, z1], [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [1, 0, 0], t); quad([x0, y0, z0], [x0, y0, z1], [x0, y1, z1], [x0, y1, z0], [-1, 0, 0], t); };
    const a = -0.5, b = 0.16, f = -0.34, k = 0.30, h = 0.34, r = 0.035; box(a, b, -0.1, h, f, k, wall, roof); // the house, its foot sunk a little for a slope
    box(a, b, h, h + 0.05, f, f + r, pale); box(a, b, h, h + 0.05, k - r, k, pale); box(a, a + r, h, h + 0.05, f + r, k - r, pale); box(b - r, b, h, h + 0.05, f + r, k - r, pale);
    box(a + r, -0.16, h, h + 0.2, f + r, 0.02, pale, roof); box(b, 0.5, -0.1, 0.14, k - r, k, yard); box(b, 0.5, -0.1, 0.14, f, f + r, yard); box(0.5 - r, 0.5, -0.1, 0.14, f + r, 0.06, yard);
    for (let i = 0; i < 3; i++) box(b, b + 0.09, -0.1, 0.085 * (i + 1), 0.14 - i * 0.12, 0.26 - i * 0.12, wall, pale);
    const e = 0.004; quad([-0.22, 0, k + e], [-0.1, 0, k + e], [-0.1, 0.2, k + e], [-0.22, 0.2, k + e], [0, 0, 1], dark); quad([-0.4, 0.2, k + e], [-0.34, 0.2, k + e], [-0.34, 0.26, k + e], [-0.4, 0.26, k + e], [0, 0, 1], dark);
    quad([-0.34, h, 0.02 + e], [-0.26, h, 0.02 + e], [-0.26, h + 0.14, 0.02 + e], [-0.34, h + 0.14, 0.02 + e], [0, 0, 1], dark); quad([b + e, 0, -0.14], [b + e, 0, -0.24], [b + e, 0.2, -0.24], [b + e, 0.2, -0.14], [1, 0, 0], dark);
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(N, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
  }
  // a long black tent of goat hair: three pairs of poles, the cloth sagging between them
  function tent() {
    const T = THREE, P = [], ix = [], NX = 8, NZ = 5; for (let j = 0; j <= NZ; j++) for (let i = 0; i <= NX; i++) { const u = i / NX * 2 - 1, v = j / NZ * 2 - 1, pole = 0.5 + 0.5 * Math.cos(u * Math.PI * 2), end = 1 - Math.pow(Math.abs(u), 6), y = 0.34 * (1 - Math.pow(Math.abs(v), 1.5)) * (0.80 + 0.20 * pole) * (0.35 + 0.65 * end) + (Math.abs(v) > 0.99 ? -0.02 : 0.04); P.push(u * 0.62, y, v * 0.30 * (1 + 0.08 * pole)); }
    for (let j = 0; j < NZ; j++) for (let i = 0; i < NX; i++) { const a = j * (NX + 1) + i, b = a + 1, c = a + NX + 1, d = c + 1; ix.push(a, c, b, b, c, d); }
    const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setIndex(ix); g.computeVertexNormals(); g.computeBoundingBox(); g.computeBoundingSphere(); return g;
  }
  return { load, build };
})();
