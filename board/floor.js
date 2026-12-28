// The painted courts have a 7 by 8 floor in the picture itself. This lays a bigger one over it out of the same painted stone: every
// square, the border and the band in the middle are taken from the picture, each from the nearest place that has one like it, so
// the light on them is the picture's own. For the trial only; a floor that stayed would be painted properly.
const HALF_W = 3.5, HALF_D = 4.25, EDGE = .42; // today's floor, and the border round it, in squares
// pairs of [here, there]: which strip of the picture each strip of the new floor shows
function strips(n, half, mid) {
  const add = (n - (mid ? 8 : 7)) / 2, out = [], lim = half + add, cells = mid ? n / 2 : n;
  if (!mid) for (let i = 0; i < cells; i++) { const x = -n / 2 + i, k = i - Math.round(add), from = k < 0 ? 2 : k > 6 ? 4 : k; out.push([x, x + 1, -HALF_W + from, -HALF_W + from + 1]); }
  else { out.push([-.25, .25, -.25, .25]); for (let i = 0; i < cells; i++) { const from = i < 4 ? i : 2; out.push([.25 + i, 1.25 + i, .25 + from, 1.25 + from], [-1.25 - i, -.25 - i, -1.25 - from, -.25 - from]); } }
  out.push([lim, lim + EDGE, half, half + EDGE], [-lim - EDGE, -lim, -half - EDGE, -half]);
  return out;
}
export function layFloor(T, root, shots, C, R) {
  const at = [], from = [], index = [], xs = strips(C, HALF_W, false), zs = strips(R, HALF_D, true), Y = .042;
  for (const [x0, x1, u0, u1] of xs) for (const [z0, z1, v0, v1] of zs) { const n = at.length / 3;
    for (const [x, z, u, v] of [[x0, z0, u0, v0], [x0, z1, u0, v1], [x1, z1, u1, v1], [x1, z0, u1, v0]]) { at.push(x, Y, z); from.push(u, Y, v); } index.push(n, n + 1, n + 2, n, n + 2, n + 3); }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(at, 3)); g.setAttribute('from', new T.Float32BufferAttribute(from, 3)); g.setIndex(index);
  const laid = {};
  const lay = which => {
    const film = shots[which];
    if (film && !laid[which]) {
      const m = film.material.clone(); m.uniforms = film.material.uniforms; m.name = 'bigger floor'; m.depthWrite = false; film.renderOrder = -3; // straight after the picture, before anybody stands on it
      // the relief is uneven by a few hundredths and must not poke through, so this is judged as if it lay a little higher
      m.vertexShader = m.vertexShader.replace('uniform mat4 lens;', 'uniform mat4 lens; attribute vec3 from;').replace('at=lens*w', 'at=lens*vec4(from,1.)')
        .replace(/\}\s*$/, 'vec4 up=projectionMatrix*viewMatrix*(w+vec4(0.,.2,0.,0.)); gl_Position.z=up.z/up.w*gl_Position.w; }');
      const mesh = new T.Mesh(g, m); mesh.frustumCulled = false; mesh.renderOrder = -2; root.add(mesh); laid[which] = mesh;
    }
    for (const [k, m] of Object.entries(laid)) m.visible = k === which;
  };
  root.userData.floor = lay; for (const k of Object.keys(shots)) lay(k);
}
