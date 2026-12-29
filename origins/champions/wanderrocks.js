// The Wandering Rocks of Tyre. Nonnus (Dionysiaca 40, 400s AD) tells how two rocks drifted on the sea until Tyre was founded on them, with an olive
// between them that burned and was not burned, a serpent round it and an eagle in it. Roman-era coins of Tyre show the rocks and the tree.
import {Vector3,PlaneGeometry,IcosahedronGeometry,Float32BufferAttribute,TextureLoader,SRGBColorSpace,MeshBasicMaterial,MeshStandardMaterial,DoubleSide} from 'three';
import {TAU,on,near,joint,falling,shed,drift,clamp,ease} from './kit.js';
import {toss,lay,bring} from '../solids.js';
const {sin,cos,exp,PI}=Math,C=new Vector3(),D=new Vector3(),H=new Vector3();
const gold=0xffb84a,warm=0xffe2a0,flame=0xff8a2e,sea=0x7fd0d6,foam=0xdff6f6,STONE=[0x8b8578,0x6b665c,0xa39c8c,0x57534c],tone=i=>STONE[((i%4)+4)%4];
// Rocks shouldering up out of the floor in a ring round p: `up` how far they have risen, `gone` 1 to 0 as they sink again
function ring(k,p,r,size,seed,up,gone,n,m0=.15){for(let i=0;i<n;i++){const j=seed+i*5.7,b=(i+.4*k.rand(j))/n*TAU,q=ease(clamp(up*1.6-.6*k.rand(j+2)))*gone,m=(m0+.10*k.rand(j+3))*size;if(q<.03)continue;
  C.set(p.x+cos(b)*r,.03+m*(1.7*q-1.15),p.z+sin(b)*r);toss('chip',C,m,j,j*1.7,j*.6,tone(i))}}
// Its own two pieces: a sea-worn boulder with a wet foot, and the very flame that burns in its tree
bring('searock',()=>{const g=new IcosahedronGeometry(1,3).toNonIndexed(),p=g.attributes.position,c=[],v=new Vector3(),n=[];let s=11;const r=()=>(s=s*16807%2147483647)/2147483647*2-1;for(let i=0;i<15;i++)n.push([new Vector3(r(),r()*.8,r()).normalize(),.60+.17*(r()+1)]);
  for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);let m=1;for(const [d,h] of n){const q=v.dot(d);if(q>0)m=Math.min(m,h/q)}v.multiplyScalar(m);p.setXYZ(i,v.x,v.y*.86,v.z);const k=(.42+.62*clamp((v.y+.35)/.8))*(.84+.16*sin(v.x*11+v.y*23+v.z*5)*cos(v.z*19-v.x*7))*(1+.12*r());c.push(k,k*.99,k*.96)}
  g.setAttribute('color',new Float32BufferAttribute(c,3));g.computeVertexNormals();return[g,new MeshStandardMaterial({vertexColors:true,roughness:.8})]});
const FIRE=i=>()=>{const g=new PlaneGeometry(1,1).translate(0,.5,0),u=g.attributes.uv,map=new TextureLoader().load(new URL('../art/wanderrocks-flame.webp',import.meta.url).href);for(let k=0;k<u.count;k++)u.setX(k,(u.getX(k)+i)/2);map.colorSpace=SRGBColorSpace;return[g,new MeshBasicMaterial({map,alphaTest:.4,side:DoubleSide})]};
bring('wrfire0',FIRE(0));bring('wrfire1',FIRE(1));
// Boulders heaving up out of the floor as a shore round everyone the spell keeps safe, one after another
function reef(k,p,r,size,seed,after,gone,n){for(let i=0;i<n;i++){const j=seed+i*5.7,b=(i+.35*k.rand(j))/n*TAU,u=clamp((after-.10*k.rand(j+2))/.17),q=(1-(1-u)**3)*(1+.10*sin(after*28)*exp(-after*9))*gone,m=(i%2?.17+.06*k.rand(j+3):.27+.09*k.rand(j+3))*size,w=r+(i%2?.10:-.04);if(q<.03)continue;
  C.set(p.x+cos(b)*w,m*(1.35*q-.95),p.z+sin(b)*w);toss('searock',C,m,.5*sin(j*3),j*2.3,.5*cos(j*2),i%3?0x6f6a60:0x8a8478)}}
// Its fire, standing on a ring between them and swaying
const UP=new Vector3();
function fires(k,p,r,h,seed,s,a,n){if(a<.05)return;for(let i=0;i<n;i++){const j=seed+i*3.3,b=(i+.55)/n*TAU,l=h*(.65+.5*k.rand(j+1))*(.90+.10*sin(s*11+i*2))*a;UP.set(k.right.x*.14*sin(s*6+i*2.1),1,k.right.z*.14*sin(s*6+i*2.1));
  C.set(p.x+cos(b)*r,.02,p.z+sin(b)*r);lay(i%2?'wrfire1':'wrfire0',C,k.right,UP,k.view,l*.50,l,0xffffff);const m=i%2?.16:-.16;C.addScaledVector(k.right,m*h).addScaledVector(k.view,-.05);C.y=.02;UP.set(-UP.x*.6,1,-UP.z*.6);lay(i%2?'wrfire0':'wrfire1',C,k.right,UP,k.view,l*.40,l*.66,0xffe2b8);k.floor?.(C.setY(.05),.34*h,flame,.5*a,0,0)}}
// The sea breaking: a low ring of foam that runs outward, and drops thrown up from it
function surf(k,p,r,q,seed,a,size){if(a<.03)return;const m=k.lite?20:32;k.curve((at,v)=>{const b=v*TAU,w=r*(.35+.65*q)*(1+.05*sin(b*5+seed));return at.set(p.x+cos(b)*w,.06+.10*sin(q*PI)*(1+.4*sin(b*7+seed)),p.z+sin(b)*w)},.17*size*(1-.6*q),foam,.55*a,m);
  const n=k.lite?6:12;for(let i=0;i<n;i++){const j=seed+i*4.7,b=k.rand(j)*TAU,w=r*(.35+.65*q);C.set(p.x+cos(b)*w,.05+.7*size*(.4+.6*k.rand(j+1))*4*q*(1-q),p.z+sin(b)*w);k.gleam(C,.07*size,i%3?foam:sea,a)}}

const signature={
  col:gold,
  strike:{ // a stone comes down in front of them and the ground answers under the one they mean; the third blow is both stones clapped together, the fourth the serpent
    recover:.6,life:.75,lands:{attack:.52,attack2:.52,attack3:.52,attack4:.50},
    pose(){},
    mark(k,e,t){
      const {size,seed,p}=e,n=(e.blow||0)%4,s=t*.75,f=(1-clamp(t*1.7))**1.4,gone=1-ease((s-.40)/.28),q=near(k,p),c=e.crit?warm:gold;
      if(n===3){for(const m of [1,-1])k.curve((at,v)=>on(k,at,q,m*(.10+.03*v)*size,(.34-.62*v*ease(t*6))*size),.075*size*(1-t),warm,f,7);k.gleam(q,.42*size,c,f);k.sparks(q,t*.6,seed,gold,.7,k.lite?4:8);return}
      const big=n===2?1.2:1;ring(k,p,.50*size*big,size,seed,clamp(s/.09),gone,k.lite?4:(e.crit?8:6));H.copy(p).setY(.08);if(s<.5)k.cracks(H,s/.5,seed,.80*size*big,c,k.lite?3:5);
      shed(k,p,s,seed,STONE[0],.075,k.lite?4:7,1.7,4.8,{a:gone});surf(k,p,.75*size*big,1-exp(-5*s),seed,f,size);k.gleam(near(k,p),.38*size*big,c,f*.8);
    }
  },
  cast:{ // Safe Ground: the stones rise and come down together, and round everyone near them the floor becomes a shore, with rocks to stand behind and a fire that does not burn
    recover:1.0,after:1.5,life:.7,lands:{cast:1.05},wards:1,
    pose(){},
    draw(k,e,t){
      const s=t*e.life,{p,size,seed}=e,pre=clamp(s/e.contact),after=s-e.contact,gone=1-ease((after-1.0)/.42);if(gone<=0)return;const top=joint(e,'crown',D,1.6);
      H.copy(p).setY(.07);k.floor(H,(.4+.6*ease(pre))*size,gold,.40*ease(pre*1.4)*gone,8,s*.4);
      if(after<0){const n=k.lite?5:9;for(let i=0;i<n;i++){const j=seed+i*4.3,b=k.rand(j)*TAU+pre*1.2,u=ease(clamp(pre*1.5-.5*k.rand(j+1)));C.set(p.x+cos(b)*1.0*size,.04+u*(.25+.6*k.rand(j+3))*size,p.z+sin(b)*1.0*size);if(u>.02)toss('chip',C,(.05+.05*k.rand(j+4))*size*u,j+pre*3,j,pre*2,tone(i))}
        for(let i=0;i<(k.lite?5:9);i++){const j=seed+i*2.9,u=(k.rand(j)+s*.9)%1,b=k.rand(j+1)*TAU;C.set(top.x+cos(b)*.5*size*(1-u*.4),top.y+u*.9*size,top.z+sin(b)*.5*size*(1-u*.4));k.gleam(C,.08*size,i%3?gold:flame,1.2*sin(u*PI)*pre)}
        k.gleam(top,1.0*size*pre,gold,.40*pre*pre);return}
      const f=(1-clamp(after/.6))**1.3,q=1-exp(-5*after);k.gleam(top,1.2*size,gold,.55*f);k.lamp(top,gold,f);if(after<.6){H.copy(p).setY(.08);k.cracks(H,after/.6,seed,1.15*size,gold,k.lite?4:6)}
      surf(k,p,2.35,q,seed,f,size*1.3);const R=1.30+.42*size;reef(k,p,R,.75+.25*size,seed+20,after,gone,k.lite?9:14);fires(k,p,R-.05,.85,seed,s,ease((after-.06)/.25)*gone,k.lite?7:13);
      H.copy(p).setY(.12);k.haze(H,clamp(after/.9),seed,1.0*size,0xcfe3e2,.45*gone,k.lite?3:5);drift(k,p,after,seed,1.2,1.4,k.lite?6:12,gold,.8*gone,.15);
    },
    mark(k,e,t){const {p,size,seed}=e,f=1-ease((t-.5)/.5),s=t*.7;k.gleam(near(k,p),.42*size,warm,(1-t)**1.6*.8);ring(k,p,.50*size,size*.8,seed,clamp(s/.12),f,k.lite?4:6,.10);fires(k,p,.46*size,.42*size,seed,s,ease(t*5)*f,k.lite?4:6)}
  },
  hit:{T:.42,give:.22,life:.6, // chips, and sparks out of the leaves
    pose(){},
    draw(k,e,t){const f=1-ease((t-.6)/.4);shed(k,e.p,t*.6,e.seed,tone(e.seed*7|0),.055,7,1.4,4.8,{a:f});k.sparks(e.p,t*.6,e.seed,gold,.55,k.lite?2:5)}
  },
  death:{ // the stones part and go down as they would in the sea; the fire goes up without them
    T:2.1,gate:1.4,sink:1.6,drop:1.7,lands:1.22,
    pose(){},
    draw(k,e,t){const s=falling(e,t,2.1),{p,size,seed}=e;if(s<.7)shed(k,p,s,seed,STONE[1],.07,7,1.4,4.8,{a:1-ease(s/.7)});
      const u0=clamp((s-.3)/1.1);if(u0>0&&u0<1)for(let i=0;i<(k.lite?6:12);i++){const j=seed+i*3.3,b=k.rand(j)*TAU,u=clamp(u0*1.4-.4*k.rand(j+2));C.set(p.x+cos(b)*.5*size,1.0*size+1.3*u*(.5+.5*k.rand(j+1)),p.z+sin(b)*.5*size);k.gleam(C,.11*size,i%3?gold:flame,1.3*sin(u*PI))}
      const d=s-1.22;if(d<0)return;const g=1-ease((d-.45)/.38);surf(k,p,1.5*size,1-exp(-3.4*d),seed,g,size);C.copy(p).setY(.12);k.haze(C,clamp(d/.85),seed,1.25*size,0xc4cfcc,.75*g,k.lite?5:8);shed(k,p,d,seed+9,STONE[0],.10,k.lite?6:10,1.8,4.8,{a:g})}
  }
};
export default {
  id:'wanderrocks',model:'models/wanderrocks.glb',sound:'sounds/wanderrocks.mp3',card:'art/wanderrocks-1.jpg',icon:'art/wanderrocks-spell.webp',focus:[50,40],stance:{size:[1.05,1.20,1.24],light:1.05},
  forms:[['The Drifting Stones',50,42],['The Rocks and the Burning Olive',50,40],['The Ambrosial Rocks',50,40]],
  data:{name:'The Wandering Rocks of Tyre',cost:3,realm:'phoenicia',kinds:['guardian'],role:'mystic',range:3,hpMul:1.15,atkMul:1.2,vellum:'',look:['#8b8578','#ffb84a'],
    myth:'Two rocks once drifted on the sea off Lebanon. Between them grew an olive that burned and was never burned, with a serpent round its trunk and an eagle in its branches. When the rocks stood still, Tyre was built on them. The poet Nonnus tells it, and coins of Tyre show it.',
    ab:{name:'Safe Ground',type:'shield',p:170,r:1,txt:'The rocks come to rest. They and every ally beside them gain a shield of {p}.'}},
  lore:['From a fisherman off the coast','They passed us in the night, the two of them, with their tree lit like a lamp. Nobody spoke. By morning the sea was flat where they had been, and I have been homesick ever since for a town that is not built yet.'],
  spell:[gold,'wind',null,.62],signature,
  sounds:{strike0:[0.05,0.5601],strike1:[0.7001,0.5646],hit0:[1.3547,0.2117],hit1:[1.6563,0.2053],cast:[1.9517,2.1],death:[4.1416,2.1],lands:1.05,feel:['stone','rock','fire_','giant']},
};
