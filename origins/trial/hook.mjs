import {registerHooks} from 'node:module';
const sim=new URL('../../../Agora/bestiary/js/sim.js',import.meta.url).href,ours=new URL('./simwrap.js',import.meta.url).href;
registerHooks({resolve(s,c,n){const r=n(s,c);return r.url===sim&&!c.parentURL?.endsWith('simwrap.js')?{...r,url:ours}:r}});
await import('./candidates.js');
