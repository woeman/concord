// The champions as they really are: Agora with Concord's playable.js and its healing spring, as match MAP opens it. No stand-ins.
import {registerHooks} from 'node:module';
const sim=new URL('../../../Agora/bestiary/js/sim.js',import.meta.url).href,ours=new URL('../sim.js',import.meta.url).href;
const three=new URL('../../../Agora/bestiary/js/vendor/three.module.min.js',import.meta.url).href;
registerHooks({resolve(s,c,n){if(s==='three')return n(three,c);const r=n(s,c);return r.url===sim&&c.parentURL!==ours?{...r,url:ours}:r}});
const at=process.argv.indexOf('--map');globalThis.location={search:'?mode=saga'+(process.argv[at+1]==='1'?'':process.argv[at+1])};
if(process.env.LINE!=='old')await import('../playable.js');
