// Ground movement, presentation only. Native battle coordinates remain authoritative.
// A stand, a stalk/pounce, and a straight charge, never a shared circular gait.
const p=(x,y,z)=>({x,y,z});
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
const sm=x=>{x=clamp(x,0,1);return x*x*(3-2*x)};
const wrap=x=>Math.atan2(Math.sin(x),Math.cos(x));
const size=f=>f.size||1;
export const groundSpecialProfile=f=>({
  ziz:{pattern:'stand',air:false,speed:2.6,faceRate:3.2},
  fountaincat:{pattern:'stalk',air:false,speed:5.2,faceRate:10,pounceHeight:.15},
  ibex:{pattern:'charge',air:false,speed:6.2,faceRate:8}
}[f?.cid]||null);
const nativeAction=f=>!!(f.sortie||f.leap||f.pushed>0||f.pulled>0||f.unit?.stun>0||f.acts?.cast?.isRunning?.());
export function cueSpecial(s,actor,target,event={}){
  if(!s?.profile?.pattern||s.closing||actor!==s.roamer||target!==s.melee||s.profile.pattern==='stand'||event.ranged||event.ruby||event.clash)return;
  // Use an ordinary attack's existing native .4-of-lunge contact clock.
  // Authored attacks/casts are left intact, including the special pounce/charge.
  const clip=actor.active?.getClip?.()?.name;
  const marks=actor.cid==='fountaincat'?{attack:.43,attack2:.43,attack3:.46,attack4:.675}:{attack:.484,attack2:.484,attack3:.47,attack4:.675};
  const mark=marks[clip];
  if(!mark&&!(actor.lunge>0&&actor.lungeT>0&&actor.lungeK>0))return;
  const hit=mark||.4*actor.lungeT,total=mark?mark+.40:actor.lungeT;
  s.specialStrike={at:s.clock,hit,total,start:{...s.position}};
}
export function specialPose(s,dt,{approach,pose}){
  const f=s.roamer,target=s.melee,profile=s.profile,home=f.g.position,c=pose(target);
  // Preserve native movement paths and hit/cast timing; never substitute a
  // synthetic charge when a native authored leap/sortie is already active.
  if(nativeAction(f)){
    s.specialStrike=null;s.position=approach(s.position,pose(f),Math.max(dt,0)*profile.speed);
    s.heading=f.g.rotation.y;return s;
  }
  const dx=c.x-home.x,dz=c.z-home.z,d=Math.max(.001,Math.hypot(dx,dz)),ux=dx/d,uz=dz/d;
  const restY=home.y||0;
  let dest=p(home.x,restY,home.z),heading=Math.atan2(dx,dz);
  if(profile.pattern==='stalk'){
    // A small, bounded low sidestep from the logical stance, not a circle.
    const flank=Math.sin(s.clock*2.2+1.7*(f.side==='A'?1:-1))*.14;
    const crouch=.08*(.5+.5*Math.sin(s.clock*3.4));
    dest=p(home.x+uz*flank-ux*crouch,restY,home.z-ux*flank-uz*crouch);
  }
  const strike=s.specialStrike;
  if(strike){
    const t=s.clock-strike.at,reach=clamp(.46*(size(f)+size(target)),.42,1.1);
    const desired=clamp(d-reach,0,profile.pattern==='charge'?.95:.95);
    const out=sm(t/strike.hit),recover=1-sm((t-strike.hit)/(strike.total-strike.hit));
    const weight=t<=strike.hit?out:recover;
    const travel=desired*weight;
    dest.x+=ux*travel;dest.z+=uz*travel;
    // The cat lifts during approach and returns to the ground AT contact.
    if(profile.pattern==='stalk'&&t<strike.hit)dest.y+=profile.pounceHeight*Math.sin(Math.PI*clamp(t/strike.hit,0,1));
    if(t>=strike.total)s.specialStrike=null;
  }
  if(f.knock>0&&f.knockT>0){
    const t=1-clamp(f.knock/f.knockT,0,1);
    const k=t<.25?sm(t/.25):1-sm((t-.25)/.75);
    const amount=(profile.pattern==='stand'?.045:.085)*k;
    dest.x-=ux*amount;dest.z-=uz*amount;
  }
  // The giant's centre follows its real logical foot position, not opponent.
  // Bounded smoothing applies only to the presentation root.
  s.position=approach(s.position,dest,Math.max(0,dt)*profile.speed);
  s.heading+=wrap(heading-s.heading)*(1-Math.exp(-dt*profile.faceRate));
  return s;
}
