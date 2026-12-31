// Presentation-only profiles, in board-space units and seconds.
// Rank 1 damaged/closed wings never lift by default.
export function profileFor(f){
  const star=f.star || f.unit?.star || 1;
  const defaults={omega:.70,minRadius:.80,radiusScale:.56,height:0,hover:0,speed:3.6,bank:0,dart:0,faceRate:7,period:2.8,duty:.38,rangedAnchor:false,air:false};
  if(f.cid==='scorpionbird')return {...defaults,air:star>=3,height:star>=3?.40:0,bank:star>=3?.22:0,omega:.75};
  if(f.cid==='ashmedai')return {...defaults,air:star===2,height:star===2?.24:0,bank:star===2?.18:0,rangedAnchor:true,minRadius:.28,radiusScale:.16,omega:.52,speed:2.8};
  if(f.cid==='seahorse')return {...defaults,air:star>1,height:star>1?.44:.10,bank:star>1?.26:.08,omega:.82,period:2.4,duty:.46};
  return null;
}
