// Agora's list of champions who have a separate figure at each star, with Concord's added. play/door.js points every part of Agora
// at this file in place of its own js/rank-forms.js.
import * as own from '../../Agora/bestiary/js/rank-forms.js?own';
export {modelFile,promotionStar} from '../../Agora/bestiary/js/rank-forms.js?own';
const ours=new Map(),here=f=>new URL(f,import.meta.url).href;
export function addForms(id,list){ours.set(id,list.map(([title,x,y],i)=>({title,x,y,star:i+1,key:i?`ranks/${id}-${i+1}`:id,image:here(`art/${id}-${i+1}.jpg`)})))}
export const rankForm=(id,star=1)=>ours.has(id)?ours.get(id)[star-1]:own.rankForm(id,star);
