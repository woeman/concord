// The philosophers at the side of Agora's court, as Concord stands them. This takes the place of Agora's bestiary/js/counsellor.js in a
// linked window (play/door.js, by the page's own import map); on Agora's own page nothing changes. What is different from Agora's:
//   the figures   robes that hang in folds, real linen and wool, no shine on the beard. The rival's philosopher wears court black (FIGURES)
//   the place     half a square further from the board, on one low worn step instead of the tall podium with its rail (SEAT)
//   the manner    they mostly listen; they speak less often, and with smaller gestures (CALM)
//   the light     a third softer, so white cloth keeps its folds; no ring of light round them each time they take their place
// If a figure of ours is missing or can't be reached, Agora's own stands there instead. How they were made: build/ and NOTES.md.
import * as T from 'three';
import {skinClone} from '../../Agora/bestiary/js/pose.js';
import {RIGGED} from '../../Agora/bestiary/js/roster.js';
import {arm} from '../../Agora/bestiary/js/wand.js';
import {welded} from '../../Agora/bestiary/js/welded.js';
import {wear,shed} from '../../Agora/bestiary/js/detail.js';

const FIGURES={ibnsina:['ours','rival'],alfarabi:['ours','rival'],alghazali:['ours','rival']}; // which sides each has a figure of ours for
const SEAT={x:4.6,z:1.43,step:.1,tall:1.5};
const CALM={talk:['explain','weigh','reason','count','open'],gap:[15,9]};
const HERE=new URL('./',import.meta.url).pathname;
// Agora asks for models/<key>.glb; a key that climbs out of that folder finds ours, and still counts as a philosopher's
const ours=(id,rival)=>FIGURES[id]?.includes(rival?'rival':'ours')?`ph-${id}/..${'/..'.repeat(3)}${HERE.replace(/^.*?(?=\/[^/]+\/philosophers\/$)/,'')}${id}-${rival?'rival':'ours'}`:null;

// Worn stone, worked out here rather than fetched: soft blotches, a fine grain and a few pits. Every podium shares it.
let grain;
function stoneGrain(){
  if(grain)return grain;
  const n=256,data=new Uint8Array(n*n*4);
  let seed=7;const rnd=()=>(seed=seed*16807%2147483647)/2147483647;
  const layer=cells=>{const g=Float32Array.from({length:cells*cells},rnd),k=cells/n,e=t=>t*t*(3-2*t);
    return (x,y)=>{const X=x*k,Y=y*k,i=X|0,j=Y|0,u=e(X-i),v=e(Y-j),at=(a,b)=>g[(b%cells)*cells+a%cells];
      return (at(i,j)*(1-u)+at(i+1,j)*u)*(1-v)+(at(i,j+1)*(1-u)+at(i+1,j+1)*u)*v;};};
  const wide=layer(5),mid=layer(17),fine=layer(61);
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    const pit=fine(x,y)>.86&&mid(x,y)>.55?.3:0,v=.62+.2*wide(x,y)+.14*mid(x,y)+.1*fine(x,y)+.06*rnd()-pit,i=(y*n+x)*4;
    data[i]=data[i+1]=data[i+2]=255*Math.min(1,Math.max(0,v));data[i+3]=255;
  }
  grain=new T.DataTexture(data,n,n);
  grain.wrapS=grain.wrapT=T.RepeatWrapping;grain.magFilter=T.LinearFilter;grain.minFilter=T.LinearMipmapLinearFilter;
  grain.generateMipmaps=true;grain.anisotropy=4;grain.needsUpdate=true;
  return grain;
}

// The podium's plan: round behind the philosopher, drawn out to a narrower round under the lectern. +z is where he faces.
const BACK=-.16,FRONT=.36;
function slab(back,front,y,height,bevel){
  const turn=Math.acos((back-front)/(FRONT-BACK)),plan=new T.Shape(); // where the straight sides leave each round
  plan.absarc(0,-BACK,back,Math.PI/2-(Math.PI-turn),Math.PI/2+(Math.PI-turn),false);
  plan.absarc(0,-FRONT,front,-Math.PI/2-turn,-Math.PI/2+turn,false);
  plan.closePath();
  const g=new T.ExtrudeGeometry(plan,{depth:height-2*bevel,bevelThickness:bevel,bevelSize:bevel,bevelOffset:-bevel,bevelSegments:2,curveSegments:20});
  // extruded along z with the plan's -y forward: stand it up
  return g.rotateX(-Math.PI/2).translate(0,y+bevel,0);
}

// One lamp for each philosopher's seat, in the scene from the start and dark while the seat is empty. A lamp that came and
// went with the rival changed the number of lights at the start and end of every fight, and three.js then rebuilt the
// shader of everything on the board: the longest freeze in a match (measured Dec 22).
export function counselLamps(world){
  if(!world.counselLamps){
    world.counselLamps=[0,1].map(i=>{const l=new T.PointLight(0xffffff,0,2.6,1.6);l.name='Philosopher lamp '+i;world.S.add(l);return l;});
  }
  return world.counselLamps;
}
function lightSeat(world,h,rival){
  const lamp=counselLamps(world)[rival];
  lamp.color.setHex(0xffe6c4);lamp.intensity=2.5;lamp.distance=2.45;lamp.decay=1.55;
  h.lampSpot.getWorldPosition(lamp.position);
}

// One low step, its edge worn: dark slate in the Sapphire court, limestone everywhere else.
const STONE={enamel:[0x27323f,0x334252],stone:[0x5d5546,0x746a57]};
// The lectern: how large it stands, how far in front, and where a hand rests on its open book (in the stand's units).
const LECTERN={scale:.96,z:.33,book:[.118,.616,.195]};
const FACING=.86; // each philosopher looks half across the board and half out to you

// In the Sundering Depths each philosopher floats in one slow bubble of air (Will, Dec 23). A plain clear one looked too
// plain (Dec 18), so the skin wavers, its rim shifts between sea-green and rose, and light slides over it.
function airBubble() {
  const skin=new T.Mesh(new T.SphereGeometry(1,48,32),new T.ShaderMaterial({
    transparent:true,depthWrite:false,uniforms:{time:{value:0}},
    vertexShader:`uniform float time;varying vec3 n;varying vec3 v;varying vec3 p;
      void main(){p=position;vec3 q=position*(1.+.014*sin(position.y*4.+time*1.3)+.011*sin(position.x*5.-time*1.7));
        vec4 w=modelViewMatrix*vec4(q,1.);n=normalize(normalMatrix*normal);v=normalize(-w.xyz);gl_Position=projectionMatrix*w;}`,
    fragmentShader:`uniform float time;varying vec3 n;varying vec3 v;varying vec3 p;
      void main(){vec3 N=normalize(n);float rim=pow(1.-max(0.,dot(N,normalize(v))),2.6);
        float film=.5+.5*sin(p.y*5.+2.*sin(p.x*3.+time*.35)+time*.5);
        vec3 tint=mix(vec3(.42,.86,.84),vec3(.86,.66,.86),film*.55);
        float window=smoothstep(.93,.985,dot(N,normalize(vec3(-.5,.66,.56))));
        float low=smoothstep(.95,.995,dot(N,normalize(vec3(.52,-.6,.6))));
        float shine=.6*window+.28*low;
        gl_FragColor=vec4(mix(tint,vec3(.94,1.,1.),min(1.,shine*1.4)),clamp(.035+.62*rim+shine,0.,.8));}`}));
  skin.name='Air bubble';skin.scale.set(.98,1.17,.98);skin.position.y=1.24;skin.renderOrder=3;
  return skin;
}

// This group never enters board.figs, picking, combat, pathfinding or stats.
function seatIn(world,h,id,rival) {
  if(h.observerId===id)return;
  h.observerId=id;
  h.observe=null;
  h.wand?.dispose();h.wand=null;
  counselLamps(world)[rival].intensity=0;
  if(h.terrace) {
    h.terrace.visible=false;
    if(h.sitter)shed(h.sitter);
    h.guest.traverse(o=>{if(o.isSkinnedMesh)o.skeleton.dispose()});
    h.guest.clear();
  }
  if(!id||!RIGGED.has('ph-'+id))return;
  const kind=world.arenaTheme==='sapphire-night'?'enamel':'stone';
  if(h.terrace&&h.terraceKind!==kind){world.S.remove(h.terrace);h.terrace=null;}
  if(!h.terrace){
    const group=h.terrace=new T.Group(),podium=new T.Group(),tiers=STONE[kind];world.S.add(group);group.add(podium);
    const facing=rival?-FACING:FACING,worn={map:stoneGrain(),bumpMap:stoneGrain(),bumpScale:kind==='stone'?1.8:1.2};
    podium.rotation.y=facing;
    const stack=welded([[.46,.33,-.09,.09+SEAT.step*.45],[.425,.30,SEAT.step*.45,SEAT.step*.55]].map(([back,front,y,h],i)=>
      [slab(back,front,y,h,.014),tiers[i]]),{metalness:0,roughness:.93,...worn});
    stack.castShadow=stack.receiveShadow=true;podium.add(stack);
    const spot=h.lampSpot=new T.Object3D();spot.position.set(rival?-.95:.95,1.96,.97);group.add(spot);
    // the philosopher and his lectern keep together, on the podium or afloat
    const stand=new T.Group();stand.rotation.y=facing;stand.position.y=SEAT.step;group.add(stand);
    const guest=h.guest=new T.Group();guest.position.z=BACK+.02;guest.scale.setScalar(SEAT.tall);stand.add(guest);
    const lectern=new T.Group();lectern.name='Lectern';lectern.position.z=LECTERN.z;lectern.rotation.y=Math.PI;lectern.scale.setScalar(LECTERN.scale);stand.add(lectern);
    world.loadModel('ph-lectern',m=>{
      const wood=m.scene.clone();
      wood.traverse(o=>{if(o.isMesh)o.castShadow=o.receiveShadow=true});
      lectern.add(wood);
      wear(h.desk={g:group,body:lectern},wood,m.detail);
    });
    const {x,z}=SEAT;
    group.position.set(rival?x:-x,.02,rival?-z:z);
    h.terraceKind=kind;
    const bubble=kind==='stone'?airBubble():null;
    if(bubble)group.add(bubble);
    // On the podium, or afloat in the bubble. The Sundering's fall passes `deep` itself, before the level changes.
    h.settle=(t,deep=world.arena?.level==='shrine')=>{
      podium.visible=!deep;
      if(bubble){bubble.visible=deep;bubble.material.uniforms.time.value=t;}
      const p=rival*2.1;
      group.position.y=deep?.3+.08*Math.sin(t*.6+p):.02;
      group.rotation.set(deep?.025*Math.sin(t*.43+p):0,0,deep?.03*Math.sin(t*.37+p):0);
    };
  }
  h.terrace.visible=false; // the seat shows once its philosopher is ready to sit in it, never empty
  h.settle(world.still?0:world.clock?.elapsedTime||0);
  lightSeat(world,h,rival);
  const come=async m=>{
    const {orator,mannerOf}=await import('../../Agora/bestiary/js/oratory.js'); // with its recordings, only once somebody is seated
    if(h.observerId!==id)return;
    const guest=skinClone(m.scene);
    guest.traverse(o=>{if(o.isMesh)o.castShadow=true});
    h.guest.clear();h.guest.add(guest);
    h.terrace.visible=true;
    h.sitter??={g:h.terrace,body:h.guest};
    shed(h.sitter);wear(h.sitter,guest,m.detail);
    // the book's two pages, seen from inside the model
    const [x,y,z]=LECTERN.book,page=side=>guest.worldToLocal(h.guest.parent.localToWorld(new T.Vector3(side*x,y,z)));
    h.terrace.updateWorldMatrix(true,true);
    Object.assign(mannerOf(id),CALM);
    const pose=orator(guest,id,{Left:page(1),Right:page(-1)},()=>!!world.battle&&!world.battle.over);
    if(!pose)return;
    h.wand?.dispose();h.wand=arm(world,h,guest,id,rival);
    const wand=h.wand,to=new T.Vector3();
    if(wand)wand.gesture=(t,f)=>{ // the whole arm goes out as the spell leaves, towards whoever it is for
      guest.worldToLocal(f.g.getWorldPosition(to));pose.react('cast',t,Math.atan2(to.x,to.z));
    };
    h.observe=t=>{pose(t);h.settle(t);lightSeat(world,h,rival);wand?.tick(t);};
    h.observe.react=(event,t)=>{pose.react(event,t);wand?.react(event,t);};
    h.observe.cast=t=>wand?.due(t);h.observe.pose=pose;
    const t=world.still?0:world.clock?.elapsedTime||0;
    h.observe(t);if(!world.still)pose.react('choose',t);
  };
  const key=ours(id,rival);
  if(!key)return world.loadModel('ph-'+id,come);
  world.loadModel(key,come);
  // not to be had: Agora's own figure takes the place
  const wait=setInterval(()=>{const m=world.models[key];if(m?.state==='loading')return;clearInterval(wait);if(m?.state==='none'&&h.observerId===id)world.loadModel('ph-'+id,come);},400);
}

// Your counsel watches from your side of the court; the rival's sits across the water from it (Will, Dec 18:
// "why doesn't the enemy have a philosopher?"). The rival's is seated as each fight opens, and leaves after it.
export function seat(board,id){seatIn(board,board,id,0);}
export function seatRival(board,id){seatIn(board,board.rival??={},id,1);}
