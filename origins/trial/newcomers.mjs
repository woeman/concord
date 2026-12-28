// Whole Saga matches with the finished new champions in the shop (finished.js), against the same matches without them: LINE=old.
//   node --import ./origins/trial/newcomers.mjs origins/trial/play.mjs --games 100 --map 1 --star 0 --seed 11
import {registerHooks} from 'node:module';
const three=new URL('../../../Agora/bestiary/js/vendor/three.module.min.js',import.meta.url).href;
// DEEP=/path/to/a copy of main: with the eleven classes on, as in the live game (play/door.js hands out the same two files)
const A=new URL('../../../Agora/bestiary/js/',import.meta.url).href,T=process.env.DEEP&&'file://'+process.env.DEEP+'/origins/ten/',swap=T?{[A+'data.js']:T+'data.js',[A+'sim.js']:T+'battle.js'}:{};
registerHooks({resolve(s,c,n){if(s==='three')return n(three,c);const r=n(s,c);return swap[r.url]&&!s.endsWith('?own')?{...r,url:swap[r.url]}:r}});
const at=k=>process.argv[process.argv.indexOf(k)+1];globalThis.location={search:'?mode=saga'+(at('--map')==='1'?'':at('--map'))+'&seed='+(process.env.DRAW||at('--seed'))};
if(process.env.LINE!=='old')await import('../newcomers.js');
if(process.env.LINE!=='old'&&process.env.DEEP)await import('file://'+process.env.DEEP+'/origins/fair.mjs'); // the difficulty and evening-out the live game has
