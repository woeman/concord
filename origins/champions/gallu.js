// The Gallu: officers of the underworld. In Inana's Descent (ETCSL 1.4.1) they come up with her when she leaves the land of the dead
// and hem her in like a reed fence. They eat nothing, drink nothing and take no gifts, so nobody can buy them off.
import * as T from 'three';
import {Vector3} from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
import {bump} from '../../../Agora/bestiary/js/signatures/moves.js';
import {TAU,on,near,bend,falling,shed,clamp,ease} from './kit.js';
import {bring,toss} from '../solids.js';
const {sin,cos,PI}=Math,C=new Vector3(),H=new Vector3(),ember=0xff7a34,coal=0xff4a1c,clay=0x8d8274,ash=0x5b5450,reed=0x9a7d4c;
const SPINE=['spine_01','spine_02','spine_03'];
// Three scratches drawn across, the way fingers go through wet clay
function drag(k,p,size,turn,t,col){const f=(1-t)**1.5,q=ease(t*7);for(let i=0;i<3;i++)k.curve((at,v)=>{const x=(v-.5)*1.15*size*q,y=((i-1)*.20-.16*cos((v-.5)*PI)+.08)*size;return on(k,at,p,x*cos(turn)-y*sin(turn),x*sin(turn)+y*cos(turn))},.085*size,i===1?ember:col,1.25*f,12)}
// Binding seal: a shallow, fired-clay collar with pressed wedge relief and a
// dark bronze seam. Patterns are invented geometric impressions, not text or
// claims about an actual ancient seal. Terrain lighting, not emissive neon.
let sealMap;
function pressedClay(){
  if(sealMap)return sealMap;
  const c=document.createElement('canvas');c.width=512;c.height=96;const x=c.getContext('2d');
  x.fillStyle='#b5a69b';x.fillRect(0,0,512,96);let st=671;
  const rand=()=>((st=st*16807%2147483647)/2147483647);
  for(let i=0;i<4200;i++){
    const v=90+Math.floor(rand()*100);
    x.fillStyle='rgba('+v+','+(v-8)+','+(v-15)+',.21)';
    x.fillRect(rand()*512,rand()*96,1+rand()*2.1,1+rand()*1.4);
  }
  // One band of regular pressed relief. Alternating shallow impressions and
  // darker burnished edges give a readable silhouette at battle distance.
  for(let i=0;i<16;i++){
    const u=32*i+16,flip=i%2?-1:1;
    for(let j=0;j<3;j++){
      const v=33+j*11;
      x.beginPath();x.moveTo(u-9,v-3);x.lineTo(u+8,v);x.lineTo(u-9,v+3);x.closePath();
      x.fillStyle='#6a5143';x.fill();
      x.beginPath();x.moveTo(u-8,v+3);x.lineTo(u+8,v);x.lineTo(u-7,v+5);x.closePath();x.fillStyle='#d1b7a0';x.fill();
    }
    x.strokeStyle='rgba(77,51,38,.62)';x.lineWidth=1.7;x.beginPath();x.moveTo(u+flip*10,25);x.lineTo(u+flip*10,70);x.stroke();
  }
  for(const y of [17,77]){x.fillStyle='#5d493d';x.fillRect(0,y,512,3);x.fillStyle='#d1b79a';x.fillRect(0,y+3,512,1)}
  sealMap=new T.CanvasTexture(c);sealMap.colorSpace=T.SRGBColorSpace;sealMap.wrapS=T.RepeatWrapping;return sealMap;
}
function collar(){
  const outline=[[.74,.015],[.79,0],[.98,0],[1.015,.035],[1.012,.115],[.96,.16],[.80,.16],[.755,.125],[.74,.015]];
  const ring=new T.LatheGeometry(outline.map(p=>new T.Vector2(...p)),56).toNonIndexed();
  ring.setAttribute('color',new T.Float32BufferAttribute(new Float32Array(ring.attributes.position.count*3).fill(1),3));
  // Small paired wedges on the flat upper face: darker recessed-looking
  // impressions with warm glints from their worn lips. One merged mesh, no
  // floating text or neon, and no extra draw call per relief fragment.
  const vertices=[],colors=[],uv=[],normals=[];
  const tri=(a,pts,col,h)=>{
    for(const [r,d] of pts){vertices.push(cos(a+d)*r,h,sin(a+d)*r);normals.push(0,1,0);uv.push(.012,.06);colors.push(...col);}
  };
  for(let i=0;i<12;i++){
    const a=i/12*TAU;
    tri(a,[[.818,-.065],[.948,0],[.818,.065]],[.39,.31,.24],.1625);
    tri(a,[[.821,.065],[.948,0],[.942,.022]],[1.18,1.05,.85],.163);
    tri(a+.14,[[.84,-.025],[.927,0],[.84,.025]],[.48,.37,.28],.1625);
  }
  const relief=new T.BufferGeometry();for(const [key,data,n] of [['position',vertices,3],['color',colors,3],['uv',uv,2],['normal',normals,3]])relief.setAttribute(key,new T.Float32BufferAttribute(data,n));
  const g=mergeGeometries([ring,relief]);
  return [g,new T.MeshStandardMaterial({color:0xffffff,map:pressedClay(),bumpMap:pressedClay(),bumpScale:.023,vertexColors:true,roughness:.82,metalness:.12,side:T.DoubleSide})];
}
function bronzeEdge(){
  const g=new T.TorusGeometry(.975,.023,6,56);g.rotateX(-PI/2);g.translate(0,.126,0);
  return [g,new T.MeshStandardMaterial({roughness:.49,metalness:.57})];
}
function sealToken(){
  const g=new T.CylinderGeometry(.68,.76,.21,7,1);g.translate(0,.10,0);
  return [g,new T.MeshStandardMaterial({map:pressedClay(),bumpMap:pressedClay(),bumpScale:.028,roughness:.88,metalness:.07})];
}
bring('gallu2-clay-collar',collar);bring('gallu2-bronze-seam',bronzeEdge);bring('gallu2-pressed-token',sealToken);
const fired=0xc89061,aged=0x9b5b3c,bronze=0xd3b47b,soot=0x766252;
function claySeal(k,p,size,seed,rise,fall,s,windup=false){
  const r=Math.min(.80,Math.max(.42,.68*size))*(windup?.55+.44*rise:1.09-.13*rise);
  const shrink=1-.84*fall;
  if(r*shrink<.075)return;
  const y=.078+(windup?0:.19*rise)*(1-fall);
  C.set(p.x,y,p.z);toss('gallu2-clay-collar',C,r*shrink,0,seed*.07,0,windup?aged:fired);
  toss('gallu2-bronze-seam',C,r*shrink,0,seed*.07,0,bronze);
  if(windup)return;
  // Four seal stones arrive after the single impact, each set on the ring.
  // Keep them below the shins so adjacent champions and bars remain visible.
  const lock=ease(clamp((s-.075)/.12))*(1-fall),n=k.lite?3:4;
  for(let i=0;i<n;i++){
    const a=i/n*TAU+seed*.13,v=.15*Math.min(1,size)*lock;
    if(v<.015)continue;C.set(p.x+cos(a)*r*.87*shrink,y+.045,p.z+sin(a)*r*.87*shrink);
    toss('gallu2-pressed-token',C,v,0,a+.24,0,i%2?aged:fired);
  }
}
const signature={
  col:ember,
  strike:{
    recover:.62,life:.5,lands:{attack:.46,attack2:.55,attack3:.40,attack4:.53},
    pose(){},
    mark(k,e,t){
      const p=near(k,e.p),{size,seed}=e,f=(1-t)**1.4,way=[.1,2.7,-.5,-1.4][(e.blow||0)%4];
      drag(k,p,size,way,t,e.crit?0xffd08a:coal);k.gleam(p,.36*size,ember,f*.7);k.sparks(p,t*.5,seed,ember,.75,k.lite?5:9);shed(k,e.p,t*.5,seed,clay,.045,5,1.3,4.6,{a:1-ease((t-.65)/.35)});
    }
  },
  cast:{ // Take Her Away: he opens his arms, and when they close the fence is already round you
    recover:1.0,after:.55,life:1.15,lands:{cast:.77},
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{size,seed,p}=e,pre=clamp(s/Math.max(.01,e.contact)),after=s-e.contact;
      // A seal is pressed briefly at the caster's feet, dark and solid; the
      // circle transfers to each real affected target at the existing impact.
      if(after<0){
        const ins=ease(clamp((pre-.13)/.70));
        if(ins>.03)claySeal(k,p,size,seed,ins,1-ins,s,true);
        C.copy(p).setY(.08);k.floor(C,.47*size*ins,soot,.14*ins,6,s);
        return;
      }
      if(after<.35){C.copy(p).setY(.08);k.haze(C,clamp(after/.35),seed,.63*size,soot,.18*(1-after/.35),k.lite?2:3)}
    },
    mark(k,e,t){
      const {size,seed,p}=e,s=t*1.15,rise=ease(clamp(s/.17)),decay=ease(clamp((s-.78)/.35));
      // The native target marker is called exactly once per affected target.
      // One heavy collar settles and contracts, then sinks into its own clay.
      claySeal(k,p,size,seed,rise,decay,s);
      C.copy(p).setY(.083);
      if(s<.32)k.cracks(C.clone(),s/.32,seed,.66*size,0xa66d44,k.lite?3:5);
      if(s<.48)k.haze(C,clamp(s/.48),seed,.61*size,soot,.24*(1-s/.48),k.lite?2:4);
      if(s<.28)k.gleam(near(k,p,.18),.19*size,0xe3ae75,.48*(1-s/.28)**2);
      if(s>.74&&s<1.1)shed(k,C,s-.74,seed+17,aged,.025,4,.3,4.6,{a:1-decay});
    }
  },
  hit:{T:.42,give:.4,life:.55, // dry clay flakes off, and for a moment you can see what is burning inside
    pose(t,o,h){const s=bump(t,.18)*h.power;bend(o,SPINE,'z',.04*s*h.side)},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.55,e.seed,clay,.05,7,1.3,4.6,{a:f});k.gleam(e.p,.30*(e.size||1),coal,(1-t)**2*.6);k.sparks(e.p,t*.45,e.seed,ember,.5,5)}
  },
  death:{ // he goes back to what he was made from
    T:1.9,gate:1.3,sink:1.5,drop:1.6,lands:1.25,
    pose(){},
    draw(k,e,t){const s=falling(e,t,1.9),{p,size,seed}=e;
      if(s<.6)shed(k,p,s,seed,clay,.055,7,1.3,4.6,{a:1-ease(s/.6)});
      const d=s-1.2;if(d<0)return;const g=1-ease((d-.36)/.28);C.copy(p).setY(.10);k.haze(C,clamp(d/.7),seed,1.1*size,ash,.75*g,k.lite?5:8);shed(k,p,d,seed+9,clay,.075,k.lite?7:12,1.6,4.6,{a:g});k.floor(p,(.4+.8*ease(d/.4))*size,coal,(1-clamp(d/.6))*.5,6,d)}
  }
};
export default {
  id:'gallu',model:'models/gallu.glb',sound:'sounds/gallu.mp3',card:'art/gallu-1.jpg',icon:'art/gallu-spell.webp',focus:[50,26],stance:{size:[1.20,1.24,1.22],light:1.35},
  forms:[['The Gallu',50,26],['The Gallu, Bailiff',50,24],['The Four Gallu',50,34]],
  data:{name:'The Gallu',cost:1,realm:'sumer',kinds:['deathless'],role:'trapper',range:1,hpMul:1.2,atkMul:1.2,vellum:'',look:['#8d8274','#ff7a34'],
    myth:'Officers of the underworld. In a Sumerian poem they follow Inana up from the land of the dead and hem her in like a reed fence, until somebody is given to them in her place. They eat nothing, drink nothing and accept no gifts.',
    ab:{name:'Take Her Away',type:'web',p:120,stun:1.2,txt:'Seizes its target and one beside it: {p} damage, and neither can move for 1.2 seconds.'}},
  lore:['Notice of removal','They called at supper. We offered water, and they did not drink. We offered bread, and they did not eat. We asked whom they had come for, and they looked round the table as if it made no difference.'],
  spell:[coal,null,null,.5],signature,
  sounds:{strike0:[0.05,0.3671],strike1:[0.5071,0.4532],hit0:[1.0503,0.2394],hit1:[1.3797,0.2887],cast:[1.7583,1.8483],death:[3.6966,2.099],lands:0.75},
};
