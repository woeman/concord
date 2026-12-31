// Presentation-only close-pursuit profiles. Never register these as formation MOVES.
// Grounded broken-wing eagle and unverified stationary rank-three statue remain native; rank2 is the intact flight study.
const profiles=Object.freeze({
  huma: {air:true,omega:1.04,minRadius:.83,radiusScale:.52,height:.72,heightScale:.42,hover:.13,speed:5.2,bank:.31,dart:.08,faceRate:8.5,rangedAnchor:true,engageRadius:2.35,nativeDive:true,pinFloor:.14},
  simurgh: {air:true,omega:.74,minRadius:1.02,radiusScale:.54,height:.82,heightScale:.43,hover:.12,speed:4.45,bank:.18,dart:.035,faceRate:5.8,rangedAnchor:true,engageRadius:2.45,nativeDive:true,pinFloor:.17},
  roc: {air:true,omega:.64,minRadius:1.19,radiusScale:.58,height:.88,heightScale:.44,hover:.12,speed:4.5,bank:.25,dart:.035,faceRate:5.3,rangedAnchor:true,engageRadius:2.65,nativeDive:false,ownMelee:true,pinFloor:.20},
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
// Native hop/guardian paths and previously approved grounded/partial-rank
// styles are intentional exceptions, never promote to sustained flight.
const notTrueFliers=new Set(['anzu','garuda','pazuzu','lamassu','griffin','pegasus','ziz','incense','seahorse','scorpionbird','ashmedai']);
const generic=Object.freeze({air:true,omega:.88,minRadius:.9,radiusScale:.54,height:.68,heightScale:.4,hover:.10,speed:4.7,bank:.20,dart:.06,faceRate:6.6,rangedAnchor:true,engageRadius:2.4,nativeDive:false,ownMelee:true,pinFloor:.15});
export function profileFor(f){
  if(!f)return null;
  const star=f.star||f.unit?.star||1;
  if(f.cid==='eagle' && star!==2) return null;
  // Rank two is literally perched on a skinned nest (actual GLB nest bone
  // and bark primitive); never make the whole nest levitate.
  if(f.cid==='phoenix' && star===2) return null;
  let p=profiles[f.cid];
  // All genuine native winged fliers can route to the shared contact grammar.
  // Named profiles retain distinct stature and previous guarded rank rules.
  if(!p&&!notTrueFliers.has(f.cid)&&f.unit?.d?.kinds?.includes('winged'))p=generic;
  if(!p)return null;
  return p.air?{...p,wingPin:true,pinFloor:p.pinFloor??(f.cid==='phoenix'?.12:.15)}:p;
}
export const freeWinged=new Set(['huma','simurgh','roc','peri','phoenix','eagle','bee']);
