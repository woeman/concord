// Presentation-only close-pursuit profiles. Never register these as formation MOVES.
// Grounded broken-wing eagle and unverified stationary rank-three statue remain native; rank2 is the intact flight study.
const profiles=Object.freeze({
  "peri": {
    "air": true,
    "omega": 1.1,
    "minRadius": 0.78,
    "radiusScale": 0.56,
    "height": 0.48,
    "heightScale": 0.5,
    "hover": 0.14,
    "speed": 5.6,
    "bank": 0,
    "dart": 0,
    "faceRate": 8
  },
  "mushussu": {
    "air": false,
    "omega": 0.78,
    "minRadius": 0.82,
    "radiusScale": 0.58,
    "height": 0.1,
    "heightScale": 0,
    "hover": 0,
    "speed": 4,
    "bank": 0,
    "dart": 0,
    "faceRate": 8
  },
  "phoenix": {
    "air": true,
    "omega": 0.83,
    "minRadius": 1.05,
    "radiusScale": 0.52,
    "height": 0.5,
    "heightScale": 0.32,
    "hover": 0.11,
    "speed": 4.35,
    "bank": 0.2,
    "dart": 0.1,
    "faceRate": 5.5,
    "rangedAnchor": true,
    "engageRadius": 2.15
  },
  "eagle": {
    "air": true,
    "omega": 1,
    "minRadius": 0.9,
    "radiusScale": 0.54,
    "height": 0.45,
    "heightScale": 0.3,
    "hover": 0.1,
    "speed": 4.8,
    "bank": 0.23,
    "dart": 0.09,
    "faceRate": 6,
    "rangedAnchor": true,
    "engageRadius": 2.15
  },
  "bee": {
    "air": true,
    "omega": 2.25,
    "minRadius": 0.65,
    "radiusScale": 0.42,
    "height": 0.43,
    "heightScale": 0.3,
    "hover": 0.12,
    "speed": 6.2,
    "bank": 0.12,
    "dart": 0.24,
    "faceRate": 12,
    "rangedAnchor": true,
    "engageRadius": 2.05
  }
});
export function profileFor(f){
  if(!f)return null;
  if(f.cid==='eagle' && (f.star||1)!==2) return null;
  return profiles[f.cid]||null;
}
export const freeWinged=new Set(['phoenix','eagle','bee']);
