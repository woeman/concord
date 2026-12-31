// Fresh linked Ur only: optional existing quick-rule ministries. The default start is untouched.
export const OPTIONS=[
 ['Treasurer','treas',[['hammurabi','Hammurabi','2:1 bank swaps','Babylonian king'],['abu-yusuf','Abu Yusuf','1 Gold per 6 lands','Abbasid jurist'],['abu-ubayd','Abu Ubayd','+1 Gold; +2 at 6 Gold','Abbasid scholar']]],
 ['Marshal','marsh',[['castle','Gilgamesh','+2 defence on key lands & capitals','Epic hero'],['alex','Sargon of Akkad','+1 attack roll','Akkadian king'],['alp','Tiglath-Pileser III','Recruit: no Gold cost','Assyrian king']]],
 ['Chancellor','chan',[['al-jazari','Al-Jazari','Markets yield +1 good','Medieval engineer'],['ibn-khaldun','Ibn Khaldun','+1 attack & defence in small realm','Medieval historian'],['al-jahiz','Al-Jahiz','+1 Food; −1 attack roll','Abbasid writer']]]
];
export function eligible(p){return p.n===1&&p.games.includes('vassalia')&&p.games.includes('agora')}
export function makeUrCabinet({pick,start}){
  let appointed=null;
  const btn=document.createElement('button');btn.type='button';btn.id='urCabinetBtn';btn.className='quiet';btn.textContent='Choose ministers';btn.hidden=true;
  document.getElementById('set').after(btn);
  const panel=document.createElement('dialog');panel.id='urCabinet';panel.setAttribute('aria-labelledby','cabinetTitle');
  panel.innerHTML='<header><span>UR · THE SUNDERING</span><h2 id="cabinetTitle">Appoint your council</h2><p>Choose the priorities of your Sumerian court.</p></header><form><div class="cabinetOffices"></div><p class="cabinetNote">Cross-era figures; game abilities, not historical doctrines. Your house and head start stay the same.</p><footer><button type="button" data-default>Keep current council</button><button type="submit">Appoint & set out</button></footer></form>';
  document.body.append(panel);
  const fields=panel.querySelector('.cabinetOffices');
  for(const [role,key,items] of OPTIONS){const fs=document.createElement('fieldset');fs.innerHTML='<legend>'+role+'</legend>';for(const [id,name,effect,era] of items){const label=document.createElement('label');label.innerHTML='<input type="radio" name="'+key+'" value="'+id+'" '+(items[0][0]===id?'checked':'')+'><span><b>'+name+'</b><small>'+effect+'</small><em>'+era+'</em></span>';fs.append(label)}fields.append(fs)}
  btn.onclick=()=>{appointed=null;panel.showModal();};
  panel.querySelector('[data-default]').onclick=()=>{appointed=null;panel.close();start()};
  panel.querySelector('form').onsubmit=e=>{e.preventDefault();if(!eligible(pick))return panel.close();appointed=Object.fromEntries(new FormData(e.currentTarget));panel.close();start()};
  document.addEventListener('click',e=>{if(e.target.closest?.('[data-back]'))appointed=null},true);
  const style=document.createElement('link');style.rel='stylesheet';style.href='shell/ur-cabinet.css';document.head.append(style);
  return {show(){btn.hidden=!eligible(pick);if(btn.hidden)appointed=null},clear(){appointed=null},take(){const r=eligible(pick)?{councilTrial:1,...appointed&&{ministers:appointed}}:{};appointed=null;return r}};
}
