// Girtablilu, the scorpion-man who guards the gate of the sun. Agora's own champion: numbers, clips and moves are Agora's.
// Concord gives him a new body on the same bones (forge/girtablilu/), drawn from his three cards. He is broader from the waist up,
// so at three stars the glow Agora hangs on the eclipse behind him has to follow it.
export default {id:'girtablilu',moves:{},stance:{size:[1.12,1.12,1.14]},dress(f){
  if(f.star!==3)return;
  const glow=f.body.getObjectByName('chest')?.children.find(o=>o.isMesh&&o.geometry.type==='PlaneGeometry');
  if(glow){glow.position.set(-.18785,.85865,-.18274);glow.scale.setScalar(1.24)}
}};
