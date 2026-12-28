// Whole Saga matches with the finished new champions in the shop (finished.js), against the same matches without them: LINE=old.
//   node --import ./origins/trial/newcomers.mjs origins/trial/play.mjs --games 100 --map 1 --star 0 --seed 11
import {registerHooks} from 'node:module';
const three=new URL('../../../Agora/bestiary/js/vendor/three.module.min.js',import.meta.url).href;
registerHooks({resolve(s,c,n){return s==='three'?n(three,c):n(s,c)}});
const at=k=>process.argv[process.argv.indexOf(k)+1];globalThis.location={search:'?mode=saga'+(at('--map')==='1'?'':at('--map'))+'&seed='+(process.env.DRAW||at('--seed'))};
if(process.env.LINE!=='old')await import('../newcomers.js');
