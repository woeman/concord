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
import {REALMS} from '../../Agora/bestiary/js/data.js';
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
export function seat(board,id){
  const g=window.CONCORD?.match?.(), me=g?.players?.[0];
  // Only the linked saga with these three native regional counsellors.
  const council=me?.counsel;
  if(g?.setup?.saga && Array.isArray(council) && council.length && council.length<=3 && council.every(c=>FIGURES[c]) && id){
    if(board.terrace && board.terrace!==board.councilDesk?.root){seatIn(board,board,null,0);board.S.remove(board.terrace);board.terrace=null;board.sitter=null;board.desk=null;}
    return seatCouncil(board,council,id);
  }
  if(board.councilDesk?.root.visible){
    board.councilDesk.root.visible=false;board.observe=null;board.observerId=null;board.terrace=null;
    board.sitter=null;board.desk=null;counselLamps(board)[0].intensity=0;
    for(const slot of board.councilDesk.slots){slot.wand?.dispose();slot.wand=null}
  }
  seatIn(board,board,id,0);
}
export function seatRival(board,id){
  const rival=board.rival??={},C=window.CONCORD,g=C?.match?.();
  // The fight supplies the current observer. The roster of real advisers
  // is the actual opponent's council, and never the viewer's or a guess.
  const opp=g?.fight?.opp!=null?g.players?.[g.fight.opp]:null;
  const regional=g?.setup?.saga&&g.on?.scholarly;
  if(regional&&(FIGURES[id]||(!id&&!g.fight&&board.councilDesk?.root.visible))){
    if(rival.terrace&&rival.terrace!==rival.councilDesk?.root){
      seatIn(board,rival,null,1);board.S.remove(rival.terrace);rival.terrace=null;rival.sitter=null;rival.desk=null;
    }
    const ids=id?[...new Set([...(opp?.counsel||[]).filter(c=>FIGURES[c]),id])].slice(-3):[];
    if(!id&&C.crestOf)for(const p of g.players.slice(1))if(C.CAST?.[p.power])loadDeskCrest(C.crestOf(p.power));
    return seatCouncil(board,ids,id||null,1,id&&opp?rivalIdentity(C,opp):null);
  }
  if(rival.councilDesk?.root.visible){
    // Native may clear the battle before the next planning view has opened.
    // Empty its slots, unlight the lamp and remove house identity immediately,
    // even if the furniture will be hidden for the transition.
    seatCouncil(board,[],null,1,null);
    rival.councilDesk.root.visible=false;rival.observe=null;rival.observerId=null;rival.terrace=null;
    rival.sitter=null;rival.desk=null;counselLamps(board)[1].intensity=0;
    for(const slot of rival.councilDesk.slots){slot.wand?.dispose();slot.wand=null;}
  }
  seatIn(board,rival,id,1);
}

// Only use the existing, current opponent's in-game heraldry. A court-only
// rival without a linked house gets its real realm's colour and no invented crest.
function rivalIdentity(C,opp){
  const house=C.CAST?.[opp.power],realm=REALMS[opp.realm],col=house?.col||realm?.col;
  if(!col)return null;
  const accent=new T.Color(col).lerp(new T.Color(0x685646),.28);
  const cloth=accent.clone().multiplyScalar(1/Math.max(accent.r,accent.g,accent.b,.01));
  return {key:house?'house:'+opp.power:'realm:'+opp.realm,name:house?.name||realm?.name,accent,cloth,crest:house&&C.crestOf?C.crestOf(opp.power):null};
}
const deskCrests=new Map();
function loadDeskCrest(url){
  let promised=deskCrests.get(url);
  if(!promised){
    promised=new Promise(resolve=>new T.TextureLoader().load(url,t=>{
      t.colorSpace=T.SRGBColorSpace;t.anisotropy=2;resolve(t);
    },undefined,()=>{deskCrests.delete(url);resolve(null)}));
    deskCrests.set(url,promised);
  }
  return promised;
}
function dressDesk(desk,identity){
  if(desk.identity?.key===identity?.key&&desk.identity!==undefined)return;
  desk.identity=identity;desk.root.userData.rivalHouse=identity?.key||null;
  const accent=identity?.accent||new T.Color(0x665a4b);
  desk.materials.stone.color.setHex(0x61584b).lerp(accent,.16);
  desk.materials.trim.color.setHex(0x8c7047).lerp(accent,.14);
  desk.materials.inlay.color.copy(accent).multiplyScalar(.68);
  desk.crest.visible=false;desk.materials.sigil.map=null;desk.materials.sigil.needsUpdate=true;
  const url=identity?.crest;if(!url)return;
  loadDeskCrest(url).then(t=>{
    if(!t||desk.identity?.key!==identity.key)return;
    desk.materials.sigil.map=t;desk.materials.sigil.needsUpdate=true;desk.crest.visible=true;
  });
}
// The authored rival atlas has skin, gold, black wool and crimson silk in
// one map. Alter only the very red/dark silk texels in the existing shader,
// preserving face, embroidery, cloth grain, folds and roughness. One cached
// shader across all houses, no recoloured texture copies or extra geometry.
function dyeRivalCloth(slot,guest,identity){
  const dye=slot.dye={colour:{value:identity?.cloth.clone()||new T.Color(1,0,0)},strength:{value:identity?1:0},materials:[]};
  const set=m=>{
    if(m.name!=='cloth'||!m.map)return m;
    const copy=m.clone();dye.materials.push(copy);
    const prior=m.onBeforeCompile;
    copy.onBeforeCompile=(shader,renderer)=>{
      prior?.call(copy,shader,renderer);
      shader.uniforms.rivalClothDye=dye.colour;shader.uniforms.rivalClothStrength=dye.strength;
      shader.fragmentShader='uniform vec3 rivalClothDye;\nuniform float rivalClothStrength;\n'+shader.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
      #ifdef USE_MAP
        vec3 clothRGB=diffuseColor.rgb;
        float darkRed=smoothstep(6.0,12.0,clothRGB.r/max(.0003,clothRGB.g))*smoothstep(6.0,12.0,clothRGB.r/max(.0003,clothRGB.b));
        float silk=darkRed*smoothstep(.007,.021,clothRGB.r)*(1.-smoothstep(.12,.24,clothRGB.r));
        diffuseColor.rgb=mix(clothRGB,rivalClothDye*clothRGB.r*.96,silk*rivalClothStrength);
      #endif`);
    };
    copy.customProgramCacheKey=()=> 'concord-rival-silk-v1';
    return copy;
  };
  guest.traverse(o=>{if(o.isMesh){if(Array.isArray(o.material))o.material=o.material.map(set);else if(o.material)o.material=set(o.material);}});
}
function tintSlot(slot,identity){
  if(!slot.dye)return;
  slot.dye.strength.value=identity?1:0;if(identity)slot.dye.colour.value.copy(identity.cloth);
}



// Aged vellum with hand-ruled lines, dry brush marks and a restrained illuminated
// marginal frame. Decorative abstract marks only: not invented historical text.
// One tiny shared texture, no extra network asset or font, no per-book canvas.
let vellum;
function manuscriptLeaf(){
  if(vellum)return vellum;
  const n=128,data=new Uint8Array(n*n*4);
  let seed=73; const rnd=()=> (seed=seed*16807%2147483647)/2147483647;
  for(let y=0;y<n;y++)for(let x=0;x<n;x++){
    const rim=Math.min(x,y,n-1-x,n-1-y);
    const wear=3*rnd()+8*Math.sin(x*.071+y*.043)+4*Math.sin(x*.23-y*.31)-Math.max(0,8-rim)*2;
    const frame=(x>=9&&x<=118&&y>=10&&y<=117)&&(x===9||x===118||y===10||y===117||x===12||x===115||y===13||y===114);
    const line=(y-23)%8;
    const script=x>20&&x<107&&y>=23&&y<=105&&line<2&&((x+Math.floor((y-23)/8)*7)%11)<8&&rnd()>.22;
    const rubric=x>20&&x<43&&y>17&&y<21;
    const gold=(x>=15&&x<=18&&y>=17&&y<=20)||(x>=109&&x<=112&&y>=107&&y<=110);
    const c=frame?[119,85,43]:rubric?[113,49,32]:script?[86,66,45]:gold?[166,119,50]:[199+wear,174+wear,128+wear];
    let i=(y*n+x)*4; for(let k=0;k<3;k++)data[i+k]=Math.max(0,Math.min(255,c[k]));data[i+3]=255;
  }
  vellum=new T.DataTexture(data,n,n);vellum.colorSpace=T.SRGBColorSpace;
  vellum.magFilter=T.LinearFilter;vellum.minFilter=T.LinearMipmapLinearFilter;vellum.generateMipmaps=true;vellum.anisotropy=2;vellum.needsUpdate=true;
  return vellum;
}

// Presentation-only joined counsel: the three known Concord rigs sit on the same limestone dais.
// Never insert the group into board.figs. The engine still computes every boon from me.counsel.
function councilFurniture(world,rival=0){
  const root=new T.Group();root.name=rival?'Concord rival council desk':'Concord three-seat council';
  root.position.set(rival?4.65:-4.65,.02,0);root.rotation.y=rival?-Math.PI/2:Math.PI/2;world.S.add(root);
  // Both desks are exactly the same three-seat size and face into the court.
  // Empty seats are furniture, not advisers.
  const stone=new T.MeshStandardMaterial({color:rival?0x61584b:0x5f5141,map:stoneGrain(),roughness:.94});
  const trim=new T.MeshStandardMaterial({color:rival?0x8c7047:0x866238,metalness:.55,roughness:.48});
  const wood=new T.MeshStandardMaterial({color:rival?0x372820:0x422a1d,roughness:.75,map:stoneGrain()});
  const leather=new T.MeshStandardMaterial({color:0x423832,roughness:.89});
  const inlay=new T.MeshStandardMaterial({color:rival?0x665a4b:0x273e47,metalness:.12,roughness:.8,map:stoneGrain()});
  const page=new T.MeshStandardMaterial({color:0xfff0d5,map:manuscriptLeaf(),roughness:.96});
  const solids=new Map(),unitBox=new T.BoxGeometry(1,1,1);
  const box=(parent,mat,x,y,z,w,h,d)=>{
    const q=new T.Mesh(unitBox,mat);q.position.set(x,y,z);q.scale.set(w,h,d);
    parent.add(q);if(!solids.has(mat))solids.set(mat,[]);solids.get(mat).push(q);return q;
  };
  // Low stepped plinth, defined dark stone table slab and bronze edging.
  // Same footprint and top level as the previous table, preserving all hand rests.
  box(root,stone,0,.036,0,3.50,.072,1.24);
  box(root,wood,0,.083,0,3.44,.029,1.19);
  box(root,trim,0,.104,0,3.40,.018,1.15);
  box(root,stone,0,.765,.40,3.43,.085,.42);
  box(root,trim,0,.808,.605,3.45,.025,.025);
  box(root,wood,0,.742,.608,3.43,.023,.015);
  box(root,wood,0,.62,.56,3.29,.13,.13);
  box(root,stone,0,.37,.515,3.37,.53,.15);
  box(root,trim,0,.288,.594,3.30,.025,.020);
  box(root,stone,0,.145,.43,3.39,.04,.32);
  box(root,trim,0,.161,.60,3.39,.015,.02);
  // Carved panel bays and thrones; use the same instanced unit box for ornament.
  const slots=[-1.10,0,1.10].map((x,i)=>{
    const group=new T.Group();group.position.set(x,0,0);root.add(group);
    box(group,wood,0,.24,-.34,.50,.40,.45);
    box(group,leather,0,.45,-.32,.51,.06,.49);
    // High-backed stepped throne silhouette; max height 1.425, still below
    // Ur camera-fit envelope 1.47. All sides and back remain inside dais.
    box(group,wood,0,.91,-.58,.53,.91,.075);
    box(group,leather,0,.91,-.531,.405,.66,.023);
    box(group,inlay,0,1.21,-.533,.36,.21,.024);
    // Small incised bronze lozenge at the crown, with a darker inner stone.
    box(group,trim,0,1.218,-.514,.106,.106,.012).rotation.z=Math.PI/4;
    box(group,wood,0,1.218,-.502,.060,.060,.012).rotation.z=Math.PI/4;
    for(const dx of [-.12,.12]){
      box(group,trim,dx,1.214,-.518,.072,.017,.013).rotation.z=dx>0?-.62:.62;
      box(group,trim,dx,.94,-.51,.014,.29,.02);
    }
    for(const dx of [-.245,.245]){
      box(group,trim,dx,.95,-.573,.045,.87,.089);
      box(group,wood,dx,.57,-.305,.060,.36,.47);
      box(group,trim,dx,.744,-.312,.074,.030,.46);
      box(group,stone,dx,1.373,-.576,.067,.104,.087);
      box(group,trim,dx,1.414,-.575,.071,.019,.091);
      box(group,trim,dx,.475,.595,.027,.30,.027);
    }
    box(group,trim,0,1.323,-.58,.55,.051,.087);
    box(group,stone,0,1.361,-.58,.27,.045,.085);
    for(const dx of [-.088,.088])box(group,trim,dx,1.379,-.58,.19,.025,.087).rotation.z=dx>0?-.24:.24;
    box(group,trim,0,1.408,-.58,.042,.027,.087);
    // Recessed lapis panel and dark engraved bronze frame on the front face.
    box(group,wood,0,.46,.599,.83,.274,.025);
    box(group,inlay,0,.46,.616,.73,.198,.015);
    for(const dx of [-.375,.375]){
      box(group,trim,dx,.46,.625,.015,.22,.019);
      box(group,stone,dx,.46,.636,.057,.244,.016);
    }
    for(const dy of [.343,.577])box(group,trim,0,dy,.625,.75,.017,.019);
    for(let k=0;k<5;k++)box(group,trim,(k-2)*.116,.46,.630,.052,.023,.012).rotation.z=k%2?.65:-.65;
    // A proper two-leaf codex with leather boards, central spine and softly
    // raised outer edges. Keep the old page centres (+/- .10, .85, .40)
    // so native orator hand IK still touches actual paper.
    box(group,wood,0,.815,.40,.43,.025,.272);
    for(const side of [-1,1]){
      box(group,page,side*.104,.836,.40,.196,.028,.239).rotation.z=side*.11;
      box(group,trim,side*.198,.827,.40,.014,.009,.266);
    }
    box(group,wood,0,.832,.40,.027,.021,.253);
    box(group,trim,0,.843,.277,.027,.008,.013);
    const glow=new T.MeshStandardMaterial({color:0x8a6636,emissive:0xb97528,emissiveIntensity:.03,metalness:.35,roughness:.53});
    const lamp=new T.Mesh(new T.SphereGeometry(.052,12,8),glow);lamp.position.set(.38,.88,.37);group.add(lamp);
    box(group,trim,.38,.832,.37,.12,.03,.12);
    const guest=new T.Group();guest.position.set(0,.10,-.38);guest.rotation.y=rival?.26:-.26;guest.scale.setScalar(1.36);group.add(guest);
    return {group,guest,glow,id:null,observe:null,lampSpot:lamp};
  });
  let crest=null,sigil=null;
  if(rival){
    // Identical end plates, with the camera-facing side's genuine house emblem.
    // Keep their height below the tabletop and their footprint within the dais.
    crest=new T.Group();crest.name='Actual rival house crest';crest.visible=false;root.add(crest);
    sigil=new T.MeshStandardMaterial({color:0xffffff,transparent:true,alphaTest:.04,roughness:.88,metalness:0});
    for(const side of [-1,1]){
      box(root,wood,side*1.71,.46,.39,.03,.46,.45);
      box(root,trim,side*1.732,.46,.39,.016,.44,.43);
      const medallion=new T.Mesh(new T.PlaneGeometry(.405,.405),sigil);
      medallion.position.set(side*1.746,.46,.39);medallion.rotation.y=side*Math.PI/2;crest.add(medallion);
    }
  }
  // All fixed wood/stone/bronze/page pieces become one instanced draw per material.
  root.updateWorldMatrix(true,true);
  const invert=root.matrixWorld.clone().invert();
  for(const [mat,items] of solids){
    const mesh=new T.InstancedMesh(unitBox,mat,items.length);
    mesh.castShadow=mesh.receiveShadow=true;mesh.name='Joined council furniture';
    items.forEach((q,i)=>{mesh.setMatrixAt(i,invert.clone().multiply(q.matrixWorld));q.removeFromParent();});
    mesh.instanceMatrix.needsUpdate=true;mesh.computeBoundingBox();mesh.computeBoundingSphere();root.add(mesh);
  }
  return {root,slots,crest,materials:{stone,trim,inlay,sigil},identity:undefined};
}
// The existing rig is authored standing. Preserve its actual animation above the hips,
// lower the root to the seat and solve each leg into a thigh-horizontal / shin-down pose.
// No body scaling shortcuts: the head, shoulders, hands, and mesh silhouette keep their proportions.
function seatedRig(guest){
  const b={};guest.traverse(o=>{if(o.isBone)b[o.name]=o});
  if(!['Hips','LeftUpLeg','LeftLeg','LeftFoot','RightUpLeg','RightLeg','RightFoot'].every(n=>b[n]))return null;
  guest.updateWorldMatrix(true,true);
  const modelY=o=>guest.worldToLocal(o.getWorldPosition(new T.Vector3())).y;
  const modelHeight=(modelY(b.LeftUpLeg)+modelY(b.RightUpLeg))*.5;
  const lowering=Math.max(0,modelHeight*guest.parent.getWorldScale(new T.Vector3()).y*guest.scale.y-.48);
  const parentBaseY=guest.position.y;
  const localZ=new T.Vector3(0,0,1), localY=new T.Vector3(0,-1,0);
  function align(a,c,dir){
    guest.updateWorldMatrix(true,true);
    const before=c.getWorldPosition(new T.Vector3()).sub(a.getWorldPosition(new T.Vector3())).normalize();
    const wanted=dir.clone().applyQuaternion(guest.getWorldQuaternion(new T.Quaternion())).normalize();
    const world=a.getWorldQuaternion(new T.Quaternion()).premultiply(new T.Quaternion().setFromUnitVectors(before,wanted));
    a.quaternion.copy(a.parent.getWorldQuaternion(new T.Quaternion()).invert().multiply(world));
    a.updateWorldMatrix(true,true);
  }
  const sit=()=>{
    guest.position.y=parentBaseY-lowering;
    for(const side of ['Left','Right']){
      align(b[side+'UpLeg'],b[side+'Leg'],localZ);
      align(b[side+'Leg'],b[side+'Foot'],localY);
      guest.updateWorldMatrix(true,true);
    }
  };
  sit.lowering=lowering;return sit;
}
function seatCouncil(world,ids,current,rival=0,identity=null){
  const host=rival?world.rival:world,desk=host.councilDesk??=councilFurniture(world,rival);
  desk.root.visible=true;host.terrace=desk.root;host.observerId=current;
  if(rival)dressDesk(desk,identity);
  // Ur's painted film owns the camera position. Only its narrow optical
  // window may widen enough to show this new left-hand furniture, with
  // the camera kept at the exact painting viewpoint.
  if(!rival)world.fitCouncilOptical=()=>{
    const C=world.C;if(!C?.isPerspectiveCamera||!desk.root.visible||world.cv.clientWidth>600||C.view?.enabled)return;
    C.updateMatrixWorld();const box=new T.Box3(new T.Vector3(-5.32,0,-1.77),new T.Vector3(-4.01,1.47,1.77));
    let edge=0;
    for(const x of [box.min.x,box.max.x]) for(const z of [box.min.z,box.max.z]) for(const y of [0,1.47]) edge=Math.max(edge,Math.abs(new T.Vector3(x,y,z).project(C).x));
    for(const x of [-3.57,3.57])for(const z of [-4.25,4.25]) edge=Math.max(edge,Math.abs(new T.Vector3(x,0,z).project(C).x));
    const scale=Math.min(1,.945/edge);
    if(scale<1){C.zoom*=scale;C.updateProjectionMatrix();}
  };
  desk.slots.forEach((h,i)=>{
    const id=ids[i]||null;
    h.glow.emissiveIntensity=id&&id===current?1.25:.03;
    if(h.id===id){if(rival)tintSlot(h,identity);return;}
    h.id=id;h.model=null;h.observe=null;delete h.guest.userData.seated;h.wand?.dispose();h.wand=null;
    for(const m of h.dye?.materials||[])m.dispose();h.dye=null;
    h.guest.traverse(o=>{if(o.isSkinnedMesh)o.skeleton.dispose()});h.guest.clear();
    h.guest.position.y=.10;
    if(!id)return;
    const come=async m=>{
      if(h.id!==id)return;
      const {orator,mannerOf}=await import('../../Agora/bestiary/js/oratory.js');
      if(h.id!==id)return;
      const guest=skinClone(m.scene);guest.traverse(o=>{if(o.isMesh)o.castShadow=true});h.guest.add(guest);
      if(rival)dyeRivalCloth(h,guest,desk.identity);
      const sit=seatedRig(h.guest);if(!sit){h.guest.clear();return}
      // Target pages in the translated guest space. The native orator is still used for its upper body.
      h.guest.updateWorldMatrix(true,true);Object.assign(mannerOf(id),CALM);
      const pages=side=>{
        const v=h.group.localToWorld(new T.Vector3(side*.10,.85+sit.lowering,.40));
        return guest.worldToLocal(v);
      };
      const pose=orator(guest,id,{Left:pages(1),Right:pages(-1)},()=>!!world.battle&&!world.battle.over);
      h.observe=t=>{pose?.(t);sit();};
      h.observe.react=(event,t)=>pose?.react?.(event,t);
      h.observe.pose=pose;h.model=guest;

      h.observe(world.still?0:world.clock?.elapsedTime||0);
      h.guest.userData.seated=true;
    };
    const key=ours(id,rival);
    world.loadModel(key,come);
    const retry=setInterval(()=>{
      const model=world.models[key];if(model?.state==='loading'&&h.id===id)return;
      clearInterval(retry);
      if(model?.state==='none'&&h.id===id)world.loadModel('ph-'+id,come);
    },400);
  });
  if(!current){host.observe=null;counselLamps(world)[rival].intensity=0;return;}
  host.observe=t=>{
    const active=desk.slots.find(h=>h.id===current);
    for(const h of desk.slots)if(h.id){
      h.observe?.(t);
      if(h!==active&&h.wand){h.wand.dispose();h.wand=null;}
    }
    if(active){
      lightSeat(world,active,rival);const l=counselLamps(world)[rival];l.position.y+=.6;l.intensity=1.4;
      if(active.model&&active.observe&&!active.wand){
        active.wand=arm(world,active,active.model,active.id,rival);
        if(active.wand)active.wand.gesture=(t,f)=>{
          const pos=active.model.worldToLocal(f.g.getWorldPosition(new T.Vector3()));
          active.observe?.pose?.react?.('cast',t,Math.atan2(pos.x,pos.z));
        };
      }
      active.wand?.tick(t);
    }
  };
  host.observe.react=(e,t)=>{const active=desk.slots.find(h=>h.id===current);active?.observe?.react?.(e,t);active?.wand?.react(e,t);};
  host.observe.cast=t=>desk.slots.find(h=>h.id===current)?.wand?.due(t);
  host.observe(world.still?0:world.clock?.elapsedTime||0);
}
