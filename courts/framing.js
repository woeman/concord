// Agora's own js/framing.js, passed on as it is, with one addition: while the first match is held at Ur (ur.js), the camera stands where
// Ur's picture was painted from. Agora aims the first match's camera here, and nowhere else, so this is the one place to say so.
import * as agora from '../../Agora/bestiary/js/framing.js?own';
export * from '../../Agora/bestiary/js/framing.js?own';

export const stand = { at: null, low: 0 }; // ur.js puts its cameraPose here, and takes it away again

export function framing(aspect, fov, whole, guest) {
  if (!stand.at && stand.low && aspect > 1.15) return low(aspect, fov, whole, guest);
  if (!stand.at) return agora.framing(aspect, fov, whole, guest);
  const { look, home } = stand.at({ aspect, zoom: 1, updateProjectionMatrix() {} });
  // Agora moves its lower floor's camera by hand after asking. Ours is where the picture was taken from, so it stays.
  return { get look() { return look.slice(); }, set look(_) {}, get home() { return home.slice(); }, set home(_) {} };
}
export function nocturneZoom(camera, width, height) {
  if (!stand.at) return agora.nocturneZoom(camera, width, height);
  const was = camera.zoom; stand.at(camera); const want = camera.zoom; camera.zoom = was; return want / was;
}
// The round arenas (courts/round/board.mjs sets stand.low): the same fit as Agora's, from lower down and with the board set lower in the picture, so the place is
// in sight while champions are being put out. Every square, head and desk Agora keeps in view is kept in view.
function low(aspect, fov, whole, guest) {
  const angle = stand.low, sn = Math.sin(angle), cs = Math.cos(angle), half = Math.tan(fov * Math.PI / 360), x = guest && aspect < 1.95 ? -.57 : 0, y = .36, z = whole ? -.9 : .8; let distance = 0;
  const fit = (px, py, pz) => { const dy = py - y, dz = pz - z, up = dy * cs - dz * sn; distance = Math.max(distance, dy * sn + dz * cs + Math.max(Math.abs(px - x) / (aspect * .937), up > 0 ? up / .64 : -up / .92) / half); };
  for (const s of [-1, 1]) { for (const pz of [whole ? -4.25 : 0, 4.25]) fit(3.57 * s, 0, pz); for (const pz of [whole ? -3.5 : .5, 3.5]) fit(3.49 * s, 1.66, pz); } if (guest) { fit(-4.92, 2, 1.55); fit(-4.9, .2, 1.97); }
  return { look: [x, y, z], home: [x, y + distance * sn, z + distance * cs] };
}
