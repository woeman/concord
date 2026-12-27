// Four trial styles for Iraq (match 1), shown to Will as pictures only. Nothing in the game loads this. The pieces come from
// OUT=<folder> python3 look/build/regalia.py basalt limestone clay manuscript. v, a and t are what each adds to the stylesheets.
const grade=f=>`html[data-look] #arena3d #gl3{filter:${f}}`;
const dark=(ink,line)=>`
html[data-look][data-campaign] .hud .res b,html[data-look][data-campaign] #diceTotal{color:${ink}}`;
// light fields: letters in ink. V is Vassalia, A is Agora
const lightV=(ink,rub,pap)=>`
html[data-look][data-campaign]{--ink:${ink};--parch:${ink};--parch2:${ink};--mut:#6a5a46;--gold2:${rub};--gold:${rub}}
html[data-look][data-campaign] :is(.hud .res b,#diceTotal,#round,#turn,.brand h1,.hud em,#round em){color:${ink};text-shadow:none}
html[data-look][data-campaign] .hud .res .ic{filter:saturate(.7) contrast(1.15) brightness(.72)}
html[data-look][data-campaign] .hud small.up{color:#4c6b34;text-shadow:none}
html[data-look][data-campaign] #stabs button,html[data-look][data-campaign] #stabs button .uic{color:${ink};text-shadow:none;filter:none}
html[data-look][data-campaign] button:not(.ghost):not(.chip):not(.opt):not(.cm):not(.pl):not(.musicbtn):not(.emap):not(.endturn):not(.fr-seatm):not(.fr-add):not(.copt):not(.atk):not(.danger):not([role=tab]):not(.icon):not(#title *){color:${ink};text-shadow:0 1px 0 #fff6}
html[data-look][data-campaign] .icon,html[data-look][data-campaign] .mapctl button.icon,html[data-look][data-campaign] .mapctl *{color:${ink};text-shadow:none;filter:none}
html[data-look][data-campaign] :is(.mapctl,.turnctl){background:radial-gradient(closest-side,${pap} 55%,${pap}00) center/112% 150% no-repeat}
html[data-look][data-campaign] .topbar::before{background:var(--l-frieze) center bottom/160px 30px repeat-x,var(--w-top) 0 0/300px}
html[data-look][data-campaign] .rail{background:var(--l-edge) right 0 top 0/12px 128px repeat-y,var(--w-wall) 0 0/300px}
html[data-look][data-campaign] .musicbtn{color:${ink}!important}
html[data-look][data-campaign] .scenery .ledge{background:var(--l-parapet) center 0/753px 92px repeat-x}
html[data-look][data-campaign] .lb,html[data-look][data-campaign] .lb.cap,html[data-look][data-campaign] .lb.key span{color:${ink};text-shadow:none}
html[data-look][data-campaign] .lb{background:var(--u-cloth) 0 0/200px;box-shadow:0 0 0 1px ${ink}99,0 2px 5px #0006}
html[data-look][data-campaign] .lb.own{box-shadow:inset 0 -2px 0 var(--c),0 0 0 1px ${ink}99,0 2px 5px #0006}`;
const lightA=(ink)=>`
html[data-look] body.court:has(#arena3d.planning) #game button:not([data-a=fight]):not(.card):not(.offer-info):not(#_),html[data-look] body.court:has(#arena3d.planning) #game button:not([data-a=fight]):not(.card):not(.offer-info):not(#_) :is(b,span,small,i,strong,em),html[data-look] body.court:has(#arena3d.planning) #game .card .nm:not(#_),html[data-look] body.court:has(#arena3d.planning) .top *:not(#_),html[data-look] body.court:has(#arena3d.planning) #game :is(#tray,.logbox,#floor .cap,#gold,.gold):not(#_),html[data-look] body.court:has(#arena3d.planning) #game :is(.logbox,#floor .cap) *{color:${ink}!important;text-shadow:0 1px 0 #fff5!important}
html[data-look] body.court:has(#arena3d.planning) #game #shopbar .btn:not([data-a=fight]):not(#_){filter:none!important}
html[data-look] body.court .intaglio svg{color:${ink}!important;stroke:${ink}!important;filter:drop-shadow(0 1px 0 #fff8)!important}
html[data-look] body.court:has(#arena3d.planning) .top{background:var(--l-slab) 0 0/300px!important}
html[data-look] body.court:has(#arena3d.planning) .top::before{background:none!important}
html[data-look] :is(.at-tip,.at-tip p){color:${ink}!important}html[data-look] .at-tip .at-ic{background:${ink};color:#fff}
html[data-look] body.court:has(#arena3d.planning) #game #tray small{color:#f6ecd6!important;text-shadow:0 1px 3px #000!important}
html[data-look] body.court:has(#arena3d.planning) #game .gold i{filter:brightness(.55)}`;
export const S={
 basalt:{place:{dark:'#080807',deep:'#100f0e',mid:'#191715',soft:'#2a2622',pale:'#40392f',light:'#5e5342',metal:'#b08a50',shine:'#e6cc98',worn:'#6a5230',accent:'#c69a58',glaze:'#6b4d26',glaze2:'#33240f',ink:'#f4e2bd',muted:'#b3a68e',agora:{panel:[75,.12],glow:[72,.7],trim:[78,.8]}},
  water:['#121613','#38413a','#8d8c70'],shine:['#7d8076','#dcd2b4',.3],sat:1.0,v:dark('#eedbb4')+`html[data-look][data-campaign] .lb{color:#ecd9b2;background:#11100ff0}`,a:`html[data-look] body.court:has(#arena3d.planning){--ivory:#eedbb4}`+grade('saturate(.4) sepia(.18) brightness(.88)')},
 limestone:{place:{dark:'#cbc0aa',deep:'#d5cbb6',mid:'#ddd4c1',soft:'#c2b69e',pale:'#b0a38a',light:'#978a72',metal:'#7a5e3a',shine:'#4a3420',worn:'#8f7d5e',accent:'#7a4a28',glaze:'#8a5a34',glaze2:'#5a3820',ink:'#f8efdc',muted:'#5f5444',agora:{panel:[80,.1],glow:[72,.6],trim:[80,.5]}},
  water:['#2b3631','#66756a','#bdbb9a'],shine:['#a3a698','#e8e0c8',.34],sat:.94,v:lightV('#2a2219','#5a3a1e','#cfc4ae'),a:lightA('#2a2219')+grade('saturate(.42) sepia(.2) brightness(1.08)')},
 clay:{place:{dark:'#160c08',deep:'#22140d',mid:'#301d13',soft:'#4a2e1f',pale:'#69442f',light:'#8c6146',metal:'#c69468',shine:'#f0d2ac',worn:'#80553a',accent:'#d08c58',glaze:'#7c4626',glaze2:'#40220f',ink:'#fbe9cf',muted:'#c4a68a',agora:{panel:[52,.6],glow:[60,.9],trim:[68,.8]}},
  water:['#1c211a','#4c5442','#a89c72'],shine:['#8a8a74','#e6d2a6',.3],sat:1.02,v:dark('#f7e4c8')+`html[data-look][data-campaign] .lb{color:#f7e4c8;background:#2a180ff0}`,a:`html[data-look] body.court:has(#arena3d.planning){--ivory:#f7e4c8}`+grade('saturate(.55) sepia(.42) brightness(.96)')},
 manuscript:{place:{dark:'#e2d1ac',deep:'#e6d7b6',mid:'#ecdfc2',soft:'#d2bd92',pale:'#bfa777',light:'#a58c5c',metal:'#9a6f2c',shine:'#7a2a1a',worn:'#a88a54',accent:'#8c2c1c',glaze:'#8c2c1c',glaze2:'#5a160e',ink:'#fbeccb',muted:'#6b553a',agora:{panel:[48,.7],glow:[70,1],trim:[82,1]}},
  water:['#7d8a78','#a3a78a','#d6c89c'],shine:['#c8c4a6','#f2e4bf',.25],sat:.9,v:lightV('#33200f','#7a2a1a','#ead9b2')+`html[data-look][data-campaign] canvas:not(.minimap canvas){filter:sepia(.28) saturate(.86) contrast(.98)}
html[data-look][data-campaign] .scenery .ledge{filter:drop-shadow(0 -2px 4px #0007)}`,a:lightA('#33200f')+grade('saturate(.5) sepia(.38) brightness(1.1)')},
};
for(const k of ['limestone','manuscript'])S[k].t=`#table[data-look] #strip,#table[data-look] #strip :is(b,button,a,span,h1,div){color:#2f2417!important;text-shadow:none}#table[data-look] #strip #news *,#table[data-look] #stands{color:#4c3c28!important}#table[data-look] #strip button[aria-pressed=true]{background:#0002!important}`;
