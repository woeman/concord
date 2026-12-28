// With two games side by side Agora's window is a little taller than it is wide, and its bench of round buttons then lies over the
// near edge of a painted court: over your own back row. The painting goes further down than the window shows, and it holds from any
// angle so long as the camera stays where it was painted from. So here the camera tips down until the floor clears the buttons.
const { atan, tan, cos, sin, max, min } = Math, HALF = tan(19 * Math.PI / 180); // half of Agora's 38 degree lens
const MOST = .09; // radians: past this the far wall starts to leave the top

// `pose` is a film's own cameraPose: it sets the zoom and says where to stand and where to look. What comes back does the same, tipped.
export const lift = pose => C => {
  const at = pose(C); if (C.aspect >= 1) return at; // wide windows keep their buttons at the sides
  const seen = aspect => HALF / (c => (pose(c), c.zoom))({ aspect, zoom: 1, updateProjectionMatrix() {} }), tall = seen(.01), wide = seen(.999) * .999; // how far the painting goes, up and across
  if (wide >= .998 * tall) return at;
  // the lowest corner of the window, for a tip of `t` and half a window of `v`: how far down and how far across the painting it falls
  const fits = (t, v) => { const d = cos(t) - v * sin(t); return (v * cos(t) + sin(t)) / d <= tall && v * C.aspect / d <= wide; };
  const whole = HALF / C.zoom, need = t => { let v = whole; while (!fits(t, v) && v > whole * .9) v -= whole * .002; return fits(t, v) ? v : 0; };
  let t = 0, v = whole; for (let next = .005; next <= MOST && need(next); next += .005) { t = next; v = need(next); }
  if (!t) return at;
  C.zoom = HALF / v; C.updateProjectionMatrix();
  const [x, y, z] = at.home, dy = at.look[1] - y, dz = at.look[2] - z; // turned about the camera, never moved
  return { home: at.home, look: [at.look[0], y + dy * cos(t) + dz * sin(t), z + dz * cos(t) - dy * sin(t)] };
};
