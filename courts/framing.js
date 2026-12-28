// Agora's own js/framing.js, passed on as it is, with one addition: while the first match is held at Ur (ur.js), the camera stands where
// Ur's picture was painted from. Agora aims the first match's camera here, and nowhere else, so this is the one place to say so.
import * as agora from '../../Agora/bestiary/js/framing.js?own';
export * from '../../Agora/bestiary/js/framing.js?own';

export const stand = { at: null }; // ur.js puts its cameraPose here, and takes it away again

export function framing(aspect, fov, whole, guest) {
  if (!stand.at) return agora.framing(aspect, fov, whole, guest);
  const { look, home } = stand.at({ aspect, zoom: 1, updateProjectionMatrix() {} });
  // Agora moves its lower floor's camera by hand after asking. Ours is where the picture was taken from, so it stays.
  return { get look() { return look.slice(); }, set look(_) {}, get home() { return home.slice(); }, set home(_) {} };
}
export function nocturneZoom(camera, width, height) {
  if (!stand.at) return agora.nocturneZoom(camera, width, height);
  const was = camera.zoom; stand.at(camera); const want = camera.zoom; camera.zoom = was; return want / was;
}
