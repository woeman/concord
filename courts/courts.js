// The places where Concord sets Agora's courts. In Agora these matches are held in rooms of its own; in a linked window the same
// match, with the same floor, camera and rules, is held in the real place Concord gives it on the river (shell/places.js).
// Agora loads each court as a module only when a match needs it. play/door.js points that one module at ours, in the page's own
// import map, so no file of Agora's is changed and Agora on its own page keeps its own rooms.
//   Agora's module (from bestiary/js/saga/)  →  Concord's (in this folder)
export const COURTS = {
  '../sundering/arena.js': 'ur.js',     // I, the Sundering: the quay at Ur, at first light and then under the flood
  '../framing.js': 'framing.js',        //    and where its camera stands
  'sanctuary.js': 'birkleyn.js',        // II, the Drowned Shrine: the cave at Birkleyn where the Tigris comes out of the mountain
  'buried-treasury.js': 'hegra.js',     // III, the Buried Treasury: the tombs of Hegra
  'sun-court.js': 'susa.js',            // IV, the Sun Court: the temple court at Susa, where the stone of the law was carried
  'ishtar-gate.js': 'ishtar.js',        // V, the Ishtar Gate: Agora's own room; only the camera is ours
};
